<?php

namespace Tests\Feature;

use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Http;
use Laravel\Sanctum\Sanctum;
use Tests\TestCase;

class ReportTest extends TestCase
{
    use RefreshDatabase;

    public function test_report_counts_only_paid_orders(): void
    {
        config([
            'services.midtrans.server_key' => 'SB-Mid-server-test',
            'services.midtrans.client_key' => 'SB-Mid-client-test',
            'services.midtrans.signature_secret_key' => 'sig-secret-test',
            'services.midtrans.is_production' => false,
        ]);
        Http::fake([
            'https://app.sandbox.midtrans.com/snap/v1/transactions' => Http::response([
                'token' => 'snap-token-report',
                'redirect_url' => 'https://app.sandbox.midtrans.com/snap/v2/vtweb/snap-token-report',
            ], 201),
        ]);

        $product = Product::factory()->create(['price' => 100000, 'stock' => 10]);
        $checkout = fn (string $method) => $this->postJson('/api/v1/account/orders', [
            'items' => [['product_id' => $product->id, 'quantity' => 1, 'size' => 'S', 'color' => 'Hitam']],
            'shipping_address' => 'Jl. Merdeka No. 1, Jakarta',
            'payment_method' => $method,
        ])->assertCreated();

        Sanctum::actingAs(User::factory()->create());
        $checkout('midtrans');
        $checkout('cod');

        $order = Order::where('payment_method', 'midtrans')->firstOrFail();
        $grossAmount = number_format($order->total, 2, '.', '');
        $statusCode = '200';
        $signature = hash('sha512', $order->midtrans_order_id.$statusCode.$grossAmount.'sig-secret-test');

        $this->postJson('/api/v1/payments/midtrans/notification', [
            'transaction_status' => 'settlement',
            'transaction_id' => 'txn-report-1',
            'status_code' => $statusCode,
            'payment_type' => 'gopay',
            'order_id' => $order->midtrans_order_id,
            'gross_amount' => $grossAmount,
            'fraud_status' => 'accept',
            'signature_key' => $signature,
        ])->assertOk();

        Sanctum::actingAs(User::factory()->admin()->create());
        $this->getJson('/api/v1/admin/reports?period=today')
            ->assertOk()
            ->assertJsonPath('data.summary.total_orders', 1)
            ->assertJsonPath('data.summary.total_revenue', 115000)
            ->assertJsonPath('data.top_products.0.total_qty', 1);
    }

    public function test_invalid_period_is_rejected(): void
    {
        Sanctum::actingAs(User::factory()->admin()->create());

        $this->getJson('/api/v1/admin/reports?period=weekly')->assertUnprocessable();
    }

    public function test_report_can_be_exported_to_excel(): void
    {
        Sanctum::actingAs(User::factory()->admin()->create());

        $this->get('/api/v1/admin/reports/export?period=monthly')->assertOk()->assertDownload();
    }
}
