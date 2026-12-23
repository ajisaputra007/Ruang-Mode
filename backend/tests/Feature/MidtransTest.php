<?php

namespace Tests\Feature;

use App\Enums\OrderStatus;
use App\Enums\PaymentStatus;
use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Http\Client\Request;
use Illuminate\Support\Facades\Http;
use Laravel\Sanctum\Sanctum;
use Tests\TestCase;

class MidtransTest extends TestCase
{
    use RefreshDatabase;

    private const SERVER_KEY = 'SB-Mid-server-test';

    private const SIGNATURE_KEY = 'sig-secret-test';

    protected function setUp(): void
    {
        parent::setUp();
        $this->configureMidtrans();
    }

    private function configureMidtrans(bool $enabled = true, bool $separateSignature = true): void
    {
        config([
            'services.midtrans.server_key' => $enabled ? self::SERVER_KEY : '',
            'services.midtrans.client_key' => $enabled ? 'SB-Mid-client-test' : '',
            'services.midtrans.signature_secret_key' => $enabled && $separateSignature ? self::SIGNATURE_KEY : '',
            'services.midtrans.is_production' => false,
            'services.midtrans.timeout' => 5,
        ]);
    }

    private function fakeSnap(string $token = 'snap-token-123'): void
    {
        Http::fake([
            'https://app.sandbox.midtrans.com/snap/v1/transactions' => Http::response([
                'token' => $token,
                'redirect_url' => 'https://app.sandbox.midtrans.com/snap/v2/vtweb/'.$token,
            ], 201),
        ]);
    }

    private function checkoutMidtrans(?User $user = null, array $productAttributes = [], int $quantity = 1): array
    {
        $user ??= User::factory()->create();
        Sanctum::actingAs($user);
        $product = Product::factory()->create([
            'price' => 100000,
            'sale_price' => null,
            'stock' => 10,
            ...$productAttributes,
        ]);

        $response = $this->postJson('/api/v1/account/orders', [
            'items' => [['product_id' => $product->id, 'quantity' => $quantity, 'size' => 'M', 'color' => 'Hitam']],
            'shipping_address' => 'Jl. Merdeka No. 1, Jakarta',
            'payment_method' => 'midtrans',
        ])->assertCreated();

        return [Order::findOrFail($response->json('data.id')), $product, $user];
    }

    private function notification(Order $order, array $overrides = [], ?string $signatureKey = null, ?string $signature = null)
    {
        $payload = array_merge([
            'transaction_time' => now()->format('Y-m-d H:i:s'),
            'transaction_status' => 'settlement',
            'transaction_id' => 'txn-123',
            'status_message' => 'midtrans payment notification',
            'status_code' => '200',
            'payment_type' => 'gopay',
            'order_id' => $order->midtrans_order_id,
            'gross_amount' => number_format($order->total, 2, '.', ''),
            'fraud_status' => 'accept',
        ], $overrides);

        $signature ??= hash(
            'sha512',
            $payload['order_id'].$payload['status_code'].$payload['gross_amount'].($signatureKey ?? self::SIGNATURE_KEY)
        );

        return $this->postJson('/api/v1/payments/midtrans/notification', [
            ...$payload,
            'signature_key' => $signature,
        ]);
    }

    public function test_public_config_exposes_client_key_but_never_server_key(): void
    {
        $response = $this->getJson('/api/v1/payments/midtrans/config')
            ->assertOk()
            ->assertJsonPath('data.enabled', true)
            ->assertJsonPath('data.client_key', 'SB-Mid-client-test')
            ->assertJsonPath('data.is_production', false)
            ->assertJsonPath('data.snap_js_url', 'https://app.sandbox.midtrans.com/snap/snap.js');

        $this->assertStringNotContainsString(self::SERVER_KEY, $response->getContent());
        $this->assertArrayNotHasKey('server_key', $response->json('data'));

        $this->configureMidtrans(false);
        $this->getJson('/api/v1/payments/midtrans/config')
            ->assertOk()
            ->assertJsonPath('data.enabled', false)
            ->assertJsonPath('data.client_key', null)
            ->assertJsonPath('data.message', 'Integrasi Midtrans belum aktif. Isi MIDTRANS_SERVER_KEY dan MIDTRANS_CLIENT_KEY di backend/.env.');
    }

    public function test_snap_failure_returns_bad_gateway_and_discards_order(): void
    {
        Http::fake([
            'https://app.sandbox.midtrans.com/snap/v1/transactions' => Http::response([
                'error_messages' => ['Invalid server key'],
            ], 401),
        ]);
        Sanctum::actingAs(User::factory()->create());
        $product = Product::factory()->create(['stock' => 5]);

        $this->postJson('/api/v1/account/orders', [
            'items' => [['product_id' => $product->id, 'quantity' => 2, 'size' => 'M', 'color' => 'Hitam']],
            'shipping_address' => 'Jl. Merdeka No. 1, Jakarta',
            'payment_method' => 'midtrans',
        ])->assertStatus(502)->assertJsonPath('message', 'Layanan Midtrans menolak permintaan: Invalid server key');

        $this->assertDatabaseCount('orders', 0);
        $this->assertDatabaseCount('order_items', 0);
        $this->assertSame(5, $product->fresh()->stock);
    }

    public function test_settlement_notification_marks_order_paid_and_is_idempotent(): void
    {
        $this->fakeSnap();
        [$order, $product] = $this->checkoutMidtrans(quantity: 2);
        $this->assertSame(8, $product->fresh()->stock);

        $this->notification($order, [
            'transaction_status' => 'settlement',
            'transaction_id' => 'txn-settle-1',
            'payment_type' => 'bank_transfer',
        ])->assertOk()
            ->assertJsonPath('data.payment_status', 'paid')
            ->assertJsonPath('data.transaction_status', 'settlement');

        $fresh = $order->fresh();
        $this->assertSame(PaymentStatus::Paid, $fresh->payment_status);
        $this->assertSame(OrderStatus::Processing, $fresh->status);
        $this->assertNotNull($fresh->paid_at);
        $this->assertSame('txn-settle-1', $fresh->midtrans_transaction_id);
        $this->assertSame('bank_transfer', $fresh->midtrans_payment_type);
        $this->assertSame('settlement', $fresh->midtrans_transaction_status);
        $this->assertSame(8, $product->fresh()->stock);

        $paidAt = $fresh->paid_at;
        $this->notification($order, ['transaction_status' => 'settlement'])->assertOk();
        $again = $order->fresh();
        $this->assertSame(PaymentStatus::Paid, $again->payment_status);
        $this->assertTrue($again->paid_at->equalTo($paidAt));
        $this->assertSame(8, $product->fresh()->stock);
    }

    public function test_capture_notification_is_paid_only_when_fraud_is_accepted(): void
    {
        $this->fakeSnap();
        [$order] = $this->checkoutMidtrans();

        $this->notification($order, [
            'transaction_status' => 'capture',
            'payment_type' => 'credit_card',
            'fraud_status' => 'challenge',
        ])->assertOk();

        $this->assertSame(PaymentStatus::Unpaid, $order->fresh()->payment_status);
        $this->assertSame(OrderStatus::Pending, $order->fresh()->status);

        $this->notification($order, [
            'transaction_status' => 'capture',
            'payment_type' => 'credit_card',
            'fraud_status' => 'accept',
        ])->assertOk();

        $this->assertSame(PaymentStatus::Paid, $order->fresh()->payment_status);
        $this->assertSame(OrderStatus::Processing, $order->fresh()->status);
    }

    public function test_notification_rejects_invalid_signature(): void
    {
        $this->fakeSnap();
        [$order] = $this->checkoutMidtrans();

        $this->notification($order, [], null, str_repeat('0', 128))
            ->assertForbidden()
            ->assertJsonPath('message', 'Signature notifikasi Midtrans tidak valid.');

        $this->assertSame(PaymentStatus::Unpaid, $order->fresh()->payment_status);
        $this->assertSame(OrderStatus::Pending, $order->fresh()->status);
    }

    public function test_webhook_falls_back_to_server_key_when_signature_secret_is_empty(): void
    {
        $this->configureMidtrans(true, separateSignature: false);
        $this->fakeSnap();
        [$order] = $this->checkoutMidtrans();

        $this->notification($order, [], self::SERVER_KEY)
            ->assertOk()
            ->assertJsonPath('data.payment_status', 'paid');
    }

    public function test_notification_rejects_amount_mismatch(): void
    {
        $this->fakeSnap();
        [$order] = $this->checkoutMidtrans();

        $this->notification($order, ['gross_amount' => '1000.00'])
            ->assertStatus(422)
            ->assertJsonPath('message', 'Nominal notifikasi Midtrans tidak sesuai dengan total pesanan.');

        $this->assertSame(PaymentStatus::Unpaid, $order->fresh()->payment_status);
    }

    public function test_pending_notification_keeps_order_unpaid_and_stores_transaction_details(): void
    {
        $this->fakeSnap();
        [$order] = $this->checkoutMidtrans();

        $this->notification($order, [
            'transaction_status' => 'pending',
            'status_code' => '201',
            'transaction_id' => 'txn-pending-1',
            'payment_type' => 'bca_va',
        ])->assertOk();

        $fresh = $order->fresh();
        $this->assertSame(PaymentStatus::Unpaid, $fresh->payment_status);
        $this->assertSame(OrderStatus::Pending, $fresh->status);
        $this->assertSame('pending', $fresh->midtrans_transaction_status);
        $this->assertSame('txn-pending-1', $fresh->midtrans_transaction_id);
        $this->assertSame('bca_va', $fresh->midtrans_payment_type);
        $this->assertNull($fresh->paid_at);
    }

    public function test_expire_notification_cancels_unpaid_order_and_restores_stock_once(): void
    {
        $this->fakeSnap();
        [$order, $product] = $this->checkoutMidtrans(quantity: 2);
        $this->assertSame(8, $product->fresh()->stock);

        $this->notification($order, [
            'transaction_status' => 'expire',
            'status_code' => '407',
            'transaction_id' => 'txn-expire-1',
        ])->assertOk();

        $fresh = $order->fresh();
        $this->assertSame(OrderStatus::Cancelled, $fresh->status);
        $this->assertSame(PaymentStatus::Unpaid, $fresh->payment_status);
        $this->assertSame('expire', $fresh->midtrans_transaction_status);
        $this->assertSame(10, $product->fresh()->stock);

        $this->notification($order, [
            'transaction_status' => 'expire',
            'status_code' => '407',
        ])->assertOk();
        $this->assertSame(10, $product->fresh()->stock);
        $this->assertSame(OrderStatus::Cancelled, $order->fresh()->status);
    }

    public function test_stale_expire_notification_does_not_cancel_paid_order(): void
    {
        $this->fakeSnap();
        [$order, $product] = $this->checkoutMidtrans(quantity: 2);
        $this->notification($order)->assertOk();

        $this->notification($order, [
            'transaction_status' => 'expire',
            'status_code' => '407',
        ])->assertOk();

        $fresh = $order->fresh();
        $this->assertSame(PaymentStatus::Paid, $fresh->payment_status);
        $this->assertSame(OrderStatus::Processing, $fresh->status);
        $this->assertSame('settlement', $fresh->midtrans_transaction_status);
        $this->assertSame(8, $product->fresh()->stock);
    }

    public function test_refund_notification_marks_paid_order_refunded(): void
    {
        $this->fakeSnap();
        [$order] = $this->checkoutMidtrans();
        $this->notification($order)->assertOk();

        $this->notification($order, [
            'transaction_status' => 'refund',
            'status_code' => '200',
            'transaction_id' => 'txn-refund-1',
        ])->assertOk();

        $this->assertSame(PaymentStatus::Refunded, $order->fresh()->payment_status);
        $this->assertSame('refund', $order->fresh()->midtrans_transaction_status);
    }

    public function test_customer_can_sync_payment_status_from_midtrans(): void
    {
        $this->fakeSnap();
        [$order, , $user] = $this->checkoutMidtrans();

        Http::fake([
            'https://api.sandbox.midtrans.com/v2/'.rawurlencode($order->midtrans_order_id).'/status' => Http::response([
                'status_code' => '200',
                'status_message' => 'Success, Credit Card transaction is successful',
                'transaction_id' => 'txn-sync-1',
                'order_id' => $order->midtrans_order_id,
                'payment_type' => 'gopay',
                'transaction_status' => 'settlement',
                'fraud_status' => 'accept',
                'gross_amount' => number_format($order->total, 2, '.', ''),
            ], 200),
        ]);

        Sanctum::actingAs($user);
        $this->postJson("/api/v1/account/orders/{$order->id}/payment/sync")
            ->assertOk()
            ->assertJsonPath('data.payment_status', 'paid')
            ->assertJsonPath('data.status', 'processing')
            ->assertJsonPath('data.midtrans_transaction_status', 'settlement')
            ->assertJsonPath('data.midtrans_transaction_id', 'txn-sync-1');

        Http::assertSent(fn (Request $request) => $request->url() === 'https://api.sandbox.midtrans.com/v2/'.rawurlencode($order->midtrans_order_id).'/status'
            && $request->method() === 'GET'
            && $request->hasHeader('Authorization', 'Basic '.base64_encode(self::SERVER_KEY.':')));
    }

    public function test_payment_endpoints_are_scoped_to_order_owner(): void
    {
        $this->fakeSnap();
        [$order] = $this->checkoutMidtrans();

        Sanctum::actingAs(User::factory()->create());
        $this->postJson("/api/v1/account/orders/{$order->id}/payment")->assertNotFound();
        $this->postJson("/api/v1/account/orders/{$order->id}/payment/sync")->assertNotFound();
    }

    public function test_payment_endpoint_recreates_missing_snap_token_and_rejects_non_midtrans_order(): void
    {
        $tokens = ['snap-token-123', 'snap-token-recreated'];
        Http::fake(function (Request $request) use (&$tokens) {
            if ($request->url() === 'https://app.sandbox.midtrans.com/snap/v1/transactions') {
                $token = array_shift($tokens) ?? 'snap-token-fallback';

                return Http::response([
                    'token' => $token,
                    'redirect_url' => 'https://app.sandbox.midtrans.com/snap/v2/vtweb/'.$token,
                ], 201);
            }

            return Http::response([], 404);
        });

        [$order, , $user] = $this->checkoutMidtrans();
        $order->forceFill(['midtrans_snap_token' => null, 'midtrans_redirect_url' => null])->save();

        Sanctum::actingAs($user);
        $this->postJson("/api/v1/account/orders/{$order->id}/payment")
            ->assertOk()
            ->assertJsonPath('data.midtrans_snap_token', 'snap-token-recreated')
            ->assertJsonPath('data.midtrans_order_id', $order->midtrans_order_id);

        $this->assertSame(1, Order::count());

        Sanctum::actingAs(User::factory()->create());
        $product = Product::factory()->create();
        $codId = $this->postJson('/api/v1/account/orders', [
            'items' => [['product_id' => $product->id, 'quantity' => 1, 'size' => 'M', 'color' => 'Hitam']],
            'shipping_address' => 'Jl. Merdeka No. 1, Jakarta',
            'payment_method' => 'cod',
        ])->assertCreated()->json('data.id');

        $this->postJson("/api/v1/account/orders/{$codId}/payment")
            ->assertConflict()
            ->assertJsonPath('message', 'Pesanan ini tidak menggunakan pembayaran Midtrans.');
    }

    public function test_sync_returns_bad_gateway_when_midtrans_status_fails(): void
    {
        $this->fakeSnap();
        [$order, , $user] = $this->checkoutMidtrans();

        Http::fake([
            'https://api.sandbox.midtrans.com/v2/*/status' => Http::response([
                'status_code' => '500',
                'status_message' => 'Internal error',
            ], 500),
        ]);

        Sanctum::actingAs($user);
        $this->postJson("/api/v1/account/orders/{$order->id}/payment/sync")
            ->assertStatus(502)
            ->assertJsonPath('message', 'Layanan Midtrans menolak permintaan: Internal error');

        $this->assertSame(PaymentStatus::Unpaid, $order->fresh()->payment_status);
    }
}
