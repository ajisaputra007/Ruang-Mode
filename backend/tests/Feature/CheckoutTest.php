<?php

namespace Tests\Feature;

use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Laravel\Sanctum\Sanctum;
use Tests\TestCase;

class CheckoutTest extends TestCase
{
    use RefreshDatabase;

    private function checkout(array $items, string $method = 'transfer')
    {
        return $this->postJson('/api/v1/account/orders', [
            'items' => $items,
            'shipping_address' => 'Jl. Merdeka No. 1, Jakarta',
            'payment_method' => $method,
        ]);
    }

    public function test_online_checkout_uses_current_price_decrements_stock_and_is_paid(): void
    {
        Sanctum::actingAs(User::factory()->create());
        $product = Product::factory()->create(['price' => 200000, 'sale_price' => 150000, 'stock' => 5]);

        $this->checkout([['product_id' => $product->id, 'quantity' => 2, 'size' => 'M', 'color' => 'Hitam']])
            ->assertCreated()
            ->assertJsonPath('data.subtotal', 300000)
            ->assertJsonPath('data.total', 315000)
            ->assertJsonPath('data.status', 'processing')
            ->assertJsonPath('data.payment_status', 'paid')
            ->assertJsonPath('data.items.0.price', 150000);

        $this->assertSame(3, $product->fresh()->stock);
        $this->assertStringStartsWith('VA-', Order::first()->payment_reference);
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
