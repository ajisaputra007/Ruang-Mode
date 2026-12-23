<?php

namespace Tests\Feature;

use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Http\Client\Request;
use Illuminate\Support\Facades\Http;
use Laravel\Sanctum\Sanctum;
use Tests\TestCase;

class CheckoutTest extends TestCase
{
    use RefreshDatabase;

    private function checkout(array $items, string $method = 'cod')
    {
        return $this->postJson('/api/v1/account/orders', [
            'items' => $items,
            'shipping_address' => 'Jl. Merdeka No. 1, Jakarta',
            'payment_method' => $method,
        ]);
    }

    private function configureMidtrans(): void
    {
        config([
            'services.midtrans.server_key' => 'SB-Mid-server-test',
            'services.midtrans.client_key' => 'SB-Mid-client-test',
            'services.midtrans.signature_secret_key' => 'sig-secret-test',
            'services.midtrans.is_production' => false,
        ]);
    }

    public function test_midtrans_checkout_uses_current_price_decrements_stock_and_starts_unpaid(): void
    {
        $this->configureMidtrans();
        Http::fake([
            'https://app.sandbox.midtrans.com/snap/v1/transactions' => Http::response([
                'token' => 'snap-token-test',
                'redirect_url' => 'https://app.sandbox.midtrans.com/snap/v2/vtweb/snap-token-test',
            ], 201),
        ]);

        Sanctum::actingAs($user = User::factory()->create());
        $product = Product::factory()->create(['name' => 'Blouse Floral Premium', 'price' => 200000, 'sale_price' => 150000, 'stock' => 5]);

        $response = $this->checkout([['product_id' => $product->id, 'quantity' => 2, 'size' => 'M', 'color' => 'Hitam']], 'midtrans')
            ->assertCreated()
            ->assertJsonPath('data.subtotal', 300000)
            ->assertJsonPath('data.total', 315000)
            ->assertJsonPath('data.status', 'pending')
            ->assertJsonPath('data.payment_status', 'unpaid')
            ->assertJsonPath('data.payment_method', 'midtrans')
            ->assertJsonPath('data.midtrans_snap_token', 'snap-token-test')
            ->assertJsonPath('data.items.0.price', 150000);

        $order = Order::firstOrFail();
        $this->assertSame('MTR-'.$order->order_number, $order->midtrans_order_id);
        $this->assertSame($order->midtrans_order_id, $order->payment_reference);
        $this->assertSame($order->midtrans_order_id, $response->json('data.midtrans_order_id'));
        $this->assertSame(3, $product->fresh()->stock);

        Http::assertSent(function (Request $request) use ($order, $user) {
            $data = $request->data();

            return $request->url() === 'https://app.sandbox.midtrans.com/snap/v1/transactions'
                && $request->hasHeader('Authorization', 'Basic '.base64_encode('SB-Mid-server-test:'))
                && ($data['transaction_details']['order_id'] ?? null) === $order->midtrans_order_id
                && ($data['transaction_details']['gross_amount'] ?? null) === 315000
                && ($data['credit_card']['secure'] ?? null) === true
                && collect($data['item_details'])->sum(fn ($item) => $item['price'] * $item['quantity']) === 315000
                && ($data['customer_details']['email'] ?? null) === $user->email;
        });
    }

    public function test_midtrans_checkout_is_rejected_when_not_configured(): void
    {
        Sanctum::actingAs(User::factory()->create());
        $product = Product::factory()->create(['stock' => 4]);

        $this->checkout([['product_id' => $product->id, 'quantity' => 1, 'size' => 'S', 'color' => 'Hitam']], 'midtrans')
            ->assertUnprocessable()
            ->assertJsonValidationErrors('payment_method');

        $this->assertDatabaseCount('orders', 0);
        $this->assertSame(4, $product->fresh()->stock);
    }

    public function test_checkout_rejects_legacy_simulated_payment_methods(): void
    {
        Sanctum::actingAs(User::factory()->create());
        $product = Product::factory()->create();

        foreach (['transfer', 'e-wallet'] as $method) {
            $this->checkout([['product_id' => $product->id, 'quantity' => 1, 'size' => 'S', 'color' => 'Hitam']], $method)
                ->assertUnprocessable()
                ->assertJsonValidationErrors('payment_method');
        }

        $this->assertDatabaseCount('orders', 0);
    }

    public function test_quote_and_checkout_charge_the_same_shipping_for_a_free_product(): void
    {
        Sanctum::actingAs(User::factory()->create());
        $product = Product::factory()->create(['price' => 0, 'sale_price' => null]);
        $items = [['product_id' => $product->id, 'quantity' => 1, 'size' => 'M', 'color' => 'Hitam']];

        $quote = $this->postJson('/api/v1/cart/quote', ['items' => $items])
            ->assertOk()->assertJsonPath('data.shipping_cost', 15000);

        $this->checkout($items)->assertCreated()->assertJsonPath('data.total', $quote->json('data.total'));
    }

    public function test_cod_checkout_starts_pending_and_unpaid(): void
    {
        Sanctum::actingAs(User::factory()->create());
        $product = Product::factory()->create();

        $this->checkout([['product_id' => $product->id, 'quantity' => 1, 'size' => 'S', 'color' => 'Hitam']], 'cod')
            ->assertCreated()
            ->assertJsonPath('data.status', 'pending')
            ->assertJsonPath('data.payment_status', 'unpaid')
            ->assertJsonPath('data.payment_reference', null);
    }

    public function test_stock_is_shared_across_variants_and_overselling_is_rejected(): void
    {
        Sanctum::actingAs(User::factory()->create());
        $product = Product::factory()->create(['stock' => 3]);

        $this->checkout([
            ['product_id' => $product->id, 'quantity' => 2, 'size' => 'S', 'color' => 'Hitam'],
            ['product_id' => $product->id, 'quantity' => 2, 'size' => 'M', 'color' => 'Hitam'],
        ])->assertUnprocessable()->assertJsonValidationErrors('items.1');

        $this->assertSame(3, $product->fresh()->stock);
        $this->assertDatabaseCount('orders', 0);
    }

    public function test_unknown_variant_is_rejected(): void
    {
        Sanctum::actingAs(User::factory()->create());
        $product = Product::factory()->create();

        $this->checkout([['product_id' => $product->id, 'quantity' => 1, 'size' => 'XXL', 'color' => 'Hitam']])
            ->assertUnprocessable()
            ->assertJsonValidationErrors('items.0');
    }

    public function test_quote_reports_per_line_errors_without_failing(): void
    {
        $ok = Product::factory()->create(['price' => 50000]);
        $soldOut = Product::factory()->create(['stock' => 0]);

        $this->postJson('/api/v1/cart/quote', ['items' => [
            ['product_id' => $ok->id, 'quantity' => 2, 'size' => 'L', 'color' => 'Hitam'],
            ['product_id' => $soldOut->id, 'quantity' => 1, 'size' => 'L', 'color' => 'Hitam'],
        ]])
            ->assertOk()
            ->assertJsonPath('data.valid', false)
            ->assertJsonPath('data.subtotal', 100000)
            ->assertJsonPath('data.lines.0.error', null)
            ->assertJsonPath('data.lines.1.error', 'Stok habis.');
    }

    public function test_customer_cannot_view_other_customers_order(): void
    {
        $owner = User::factory()->create();
        Sanctum::actingAs($owner);
        $product = Product::factory()->create();
        $orderId = $this->checkout([['product_id' => $product->id, 'quantity' => 1, 'size' => 'S', 'color' => 'Hitam']])->json('data.id');

        Sanctum::actingAs(User::factory()->create());
        $this->getJson("/api/v1/account/orders/{$orderId}")->assertNotFound();
    }

    public function test_admin_cannot_use_customer_checkout(): void
    {
        Sanctum::actingAs(User::factory()->admin()->create());

        $this->checkout([['product_id' => Product::factory()->create()->id, 'quantity' => 1]])->assertForbidden();
    }
}
