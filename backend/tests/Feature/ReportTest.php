<?php

namespace Tests\Feature;

use App\Models\Product;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Laravel\Sanctum\Sanctum;
use Tests\TestCase;

class ReportTest extends TestCase
{
    use RefreshDatabase;

    public function test_report_counts_only_paid_orders(): void
    {
        $product = Product::factory()->create(['price' => 100000, 'stock' => 10]);
        $checkout = fn (string $method) => $this->postJson('/api/v1/account/orders', [
            'items' => [['product_id' => $product->id, 'quantity' => 1, 'size' => 'S', 'color' => 'Hitam']],
            'shipping_address' => 'Jl. Merdeka No. 1, Jakarta',
            'payment_method' => $method,
        ])->assertCreated();

        Sanctum::actingAs(User::factory()->create());
        $checkout('e-wallet');
        $checkout('cod');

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
