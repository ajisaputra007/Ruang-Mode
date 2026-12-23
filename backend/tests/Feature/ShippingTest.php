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

class ShippingTest extends TestCase
{
    use RefreshDatabase;

    private function configureRajaOngkir(): void
    {
        config([
            'services.rajaongkir.key' => 'test-key',
            'services.rajaongkir.base_url' => 'https://rajaongkir.komerce.id/api/v1',
            'services.rajaongkir.origin_id' => '1347',
            'services.rajaongkir.origin_label' => 'Gudang Ruang Mode (Tanah Abang, Jakarta Pusat)',
            'services.rajaongkir.couriers' => 'jne:sicepat:jnt:tiki:pos',
            'services.rajaongkir.cache_ttl' => 0,
        ]);
    }

    private function fakeCost(): void
    {
        Http::fake([
            'https://rajaongkir.komerce.id/api/v1/calculate/district/domestic-cost*' => Http::response([
                'meta' => ['message' => 'Calculate Success', 'code' => 200, 'status' => 'success'],
                'data' => [
                    ['name' => 'JNE', 'code' => 'jne', 'service' => 'REG', 'description' => 'Layanan Reguler', 'cost' => 18000, 'etd' => '2 day'],
                    ['name' => 'JNE', 'code' => 'jne', 'service' => 'OKE', 'description' => 'Ongkos Kirim Ekonomis', 'cost' => 14000, 'etd' => '3 day'],
                ],
            ], 200),
        ]);
    }

    public function test_shipping_meta_falls_back_to_flat_when_not_configured(): void
    {
        config(['services.rajaongkir.key' => null, 'services.rajaongkir.origin_id' => null]);

        $this->getJson('/api/v1/shipping/meta')
            ->assertOk()
            ->assertJsonPath('data.enabled', false)
            ->assertJsonPath('data.flat_cost', 15000)
            ->assertJsonPath('data.couriers', []);
    }

    public function test_shipping_meta_lists_origin_and_couriers_when_configured(): void
    {
        $this->configureRajaOngkir();

        $this->getJson('/api/v1/shipping/meta')
            ->assertOk()
            ->assertJsonPath('data.enabled', true)
            ->assertJsonPath('data.origin.id', 1347)
            ->assertJsonPath('data.origin.label', 'Gudang Ruang Mode (Tanah Abang, Jakarta Pusat)')
            ->assertJsonPath('data.couriers.0.code', 'jne')
            ->assertJsonCount(5, 'data.couriers');
    }

    public function test_region_dropdowns_call_rajaongkir_hierarchical_endpoints(): void
    {
        $this->configureRajaOngkir();
        Http::fake([
            'https://rajaongkir.komerce.id/api/v1/destination/province*' => Http::response([
                'meta' => ['message' => 'Success Get Province', 'code' => 200, 'status' => 'success'],
                'data' => [
                    ['id' => 12, 'name' => 'JAWA TENGAH'],
                    ['id' => 10, 'name' => 'DKI JAKARTA'],
                    ['id' => 5, 'name' => 'JAWA BARAT'],
                ],
            ], 200),
            'https://rajaongkir.komerce.id/api/v1/destination/city/12*' => Http::response([
                'meta' => ['message' => 'Success Get City By Province ID', 'code' => 200, 'status' => 'success'],
                'data' => [
                    ['id' => 200, 'name' => 'SEMARANG'],
                    ['id' => 201, 'name' => 'KUDUS'],
                ],
            ], 200),
            'https://rajaongkir.komerce.id/api/v1/destination/district/55*' => Http::response([
                'meta' => ['message' => 'Success Get District By City ID', 'code' => 200, 'status' => 'success'],
                'data' => [
                    ['id' => 436, 'name' => 'COBLONG'],
                    ['id' => 423, 'name' => 'BANDUNG'],
                ],
            ], 200),
        ]);

        // Daftar provinsi diurutkan alfabetis.
        $this->getJson('/api/v1/shipping/provinces')
            ->assertOk()
            ->assertJsonCount(3, 'data')
            ->assertJsonPath('data.0.id', 10)
            ->assertJsonPath('data.0.name', 'DKI JAKARTA');

        $this->getJson('/api/v1/shipping/cities?province_id=12')
            ->assertOk()
            ->assertJsonPath('data.0.name', 'KUDUS')
            ->assertJsonPath('data.1.name', 'SEMARANG');

        $this->getJson('/api/v1/shipping/districts?city_id=55')
            ->assertOk()
            ->assertJsonPath('data.0.id', 423)
            ->assertJsonPath('data.0.name', 'BANDUNG')
            ->assertJsonPath('data.1.id', 436)
            ->assertJsonPath('data.1.name', 'COBLONG');

        $this->getJson('/api/v1/shipping/cities')->assertUnprocessable()->assertJsonValidationErrors('province_id');
        $this->getJson('/api/v1/shipping/districts')->assertUnprocessable()->assertJsonValidationErrors('city_id');

        Http::assertSent(fn (Request $request) => $request->method() === 'GET'
            && $request->hasHeader('key', 'test-key')
            && str_contains($request->url(), 'destination/province'));
        Http::assertSent(fn (Request $request) => str_contains($request->url(), 'destination/city/12'));
        Http::assertSent(fn (Request $request) => str_contains($request->url(), 'destination/district/55'));
    }

    public function test_quote_calculates_weight_and_shipping_options_by_district(): void
    {
        $this->configureRajaOngkir();
        $this->fakeCost();
        $product = Product::factory()->create(['price' => 100000, 'weight' => 700, 'stock' => 10]);
        $payload = [
            'items' => [['product_id' => $product->id, 'quantity' => 2, 'size' => 'M', 'color' => 'Hitam']],
            'destination_id' => 436,
            'destination_label' => 'COBLONG, BANDUNG, JAWA BARAT',
            'courier' => 'jne',
        ];

        // Tanpa pilihan layanan: otomatis memilih yang termurah (OKE).
        $this->postJson('/api/v1/cart/quote', $payload)
            ->assertOk()
            ->assertJsonPath('data.weight', 1400)
            ->assertJsonPath('data.shipping.source', 'rajaongkir')
            ->assertJsonPath('data.shipping.origin.label', 'Gudang Ruang Mode (Tanah Abang, Jakarta Pusat)')
            ->assertJsonPath('data.shipping.options.0.service', 'OKE')
            ->assertJsonPath('data.shipping.selected.service', 'OKE')
            ->assertJsonPath('data.shipping_cost', 14000)
            ->assertJsonPath('data.total', 214000);

        // Memilih layanan REG: ongkir mengikuti layanan tersebut.
        $this->postJson('/api/v1/cart/quote', [...$payload, 'shipping_service' => 'REG'])
            ->assertOk()
            ->assertJsonPath('data.shipping.selected.service', 'REG')
            ->assertJsonPath('data.shipping_cost', 18000)
            ->assertJsonPath('data.total', 218000);

        Http::assertSent(function (Request $request) {
            if ($request->method() !== 'POST' || ! str_contains($request->url(), 'calculate/district/domestic-cost')) {
                return false;
            }
            $data = $request->data();

            return $request->hasHeader('key', 'test-key')
                && $data['origin'] === '1347'
                && (string) $data['destination'] === '436'
                && (int) $data['weight'] === 1400
                && $data['courier'] === 'jne'
                && $data['price'] === 'lowest';
        });
    }

    public function test_shipping_cost_endpoint_returns_options_for_cart(): void
    {
        $this->configureRajaOngkir();
        $this->fakeCost();
        $product = Product::factory()->create(['weight' => 250]);

        $this->postJson('/api/v1/shipping/cost', [
            'items' => [['product_id' => $product->id, 'quantity' => 2, 'size' => 'M', 'color' => 'Hitam']],
            'destination_id' => 436,
            'courier' => 'jne',
        ])
            ->assertOk()
            ->assertJsonPath('data.weight', 500)
            ->assertJsonPath('data.source', 'rajaongkir')
            ->assertJsonPath('data.options.1.service', 'REG')
            ->assertJsonPath('data.selected.cost', 14000);
    }

    public function test_checkout_stores_server_calculated_shipping_and_ignores_client_cost(): void
    {
        Sanctum::actingAs(User::factory()->create());
        $this->configureRajaOngkir();
        $this->fakeCost();
        $product = Product::factory()->create(['price' => 100000, 'weight' => 700, 'stock' => 5]);

        $this->postJson('/api/v1/account/orders', [
            'items' => [['product_id' => $product->id, 'quantity' => 2, 'size' => 'M', 'color' => 'Hitam']],
            'shipping_address' => 'Jl. Merdeka No. 1, Bandung',
            'payment_method' => 'cod',
            'destination_id' => 436,
            'destination_label' => 'COBLONG, BANDUNG, JAWA BARAT',
            'courier' => 'jne',
            'shipping_service' => 'REG',
            'shipping_cost' => 1, // harus diabaikan; server memakai hasil RajaOngkir
        ])
            ->assertCreated()
            ->assertJsonPath('data.subtotal', 200000)
            ->assertJsonPath('data.shipping_cost', 18000)
            ->assertJsonPath('data.total', 218000)
            ->assertJsonPath('data.shipping_destination_id', '436')
            ->assertJsonPath('data.shipping_destination_label', 'COBLONG, BANDUNG, JAWA BARAT')
            ->assertJsonPath('data.shipping_courier', 'jne')
            ->assertJsonPath('data.shipping_service', 'REG')
            ->assertJsonPath('data.shipping_etd', '2 day')
            ->assertJsonPath('data.shipping_weight', 1400);

        $this->assertSame(3, $product->fresh()->stock);
        $this->assertDatabaseHas('orders', [
            'shipping_cost' => 18000,
            'shipping_courier' => 'jne',
            'shipping_service' => 'REG',
            'shipping_etd' => '2 day',
            'shipping_weight' => 1400,
        ]);
    }

    public function test_checkout_requires_destination_courier_and_service_when_rajaongkir_enabled(): void
    {
        Sanctum::actingAs(User::factory()->create());
        $this->configureRajaOngkir();
        $product = Product::factory()->create();

        $this->postJson('/api/v1/account/orders', [
            'items' => [['product_id' => $product->id, 'quantity' => 1, 'size' => 'S', 'color' => 'Hitam']],
            'shipping_address' => 'Jl. Merdeka No. 1, Jakarta',
            'payment_method' => 'cod',
        ])->assertUnprocessable()->assertJsonValidationErrors(['destination_id', 'courier', 'shipping_service']);

        $this->assertDatabaseCount('orders', 0);
        $this->assertSame(10, $product->fresh()->stock);
    }

    public function test_checkout_rejects_unavailable_shipping_service(): void
    {
        Sanctum::actingAs(User::factory()->create());
        $this->configureRajaOngkir();
        $this->fakeCost();
        $product = Product::factory()->create();

        $this->postJson('/api/v1/account/orders', [
            'items' => [['product_id' => $product->id, 'quantity' => 1, 'size' => 'S', 'color' => 'Hitam']],
            'shipping_address' => 'Jl. Merdeka No. 1, Jakarta',
            'payment_method' => 'cod',
            'destination_id' => 436,
            'destination_label' => 'COBLONG, BANDUNG, JAWA BARAT',
            'courier' => 'jne',
            'shipping_service' => 'YES',
        ])->assertUnprocessable()->assertJsonValidationErrors('shipping_service');

        $this->assertDatabaseCount('orders', 0);
        $this->assertNull(Order::first());
    }

    public function test_rajaongkir_failure_returns_bad_gateway_without_creating_order(): void
    {
        Sanctum::actingAs(User::factory()->create());
        $this->configureRajaOngkir();
        Http::fake([
            'https://rajaongkir.komerce.id/api/v1/calculate/district/domestic-cost*' => Http::response([
                'meta' => ['message' => 'Invalid API key', 'code' => 401, 'status' => false],
            ], 401),
        ]);
        $product = Product::factory()->create();

        $this->postJson('/api/v1/account/orders', [
            'items' => [['product_id' => $product->id, 'quantity' => 1, 'size' => 'S', 'color' => 'Hitam']],
            'shipping_address' => 'Jl. Merdeka No. 1, Jakarta',
            'payment_method' => 'cod',
            'destination_id' => 436,
            'courier' => 'jne',
            'shipping_service' => 'REG',
        ])->assertStatus(502)->assertJsonPath('message', 'Layanan RajaOngkir menolak permintaan: Invalid API key');

        $this->assertDatabaseCount('orders', 0);
        $this->assertSame(10, $product->fresh()->stock);
    }

    public function test_product_weight_is_exposed_and_validated_in_admin(): void
    {
        Sanctum::actingAs(User::factory()->admin()->create());
        $product = Product::factory()->create(['weight' => 750]);

        $this->getJson("/api/v1/admin/products/{$product->id}")
            ->assertOk()
            ->assertJsonPath('data.weight', 750);

        $this->putJson("/api/v1/admin/products/{$product->id}", [
            'name' => $product->name, 'category_id' => $product->category_id, 'sku' => $product->sku,
            'price' => 100000, 'stock' => 3, 'weight' => 0, 'is_active' => true, 'is_featured' => false,
        ])->assertUnprocessable()->assertJsonValidationErrors('weight');
    }
}
