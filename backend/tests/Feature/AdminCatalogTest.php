<?php

namespace Tests\Feature;

use App\Models\Category;
use App\Models\Product;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Http\UploadedFile;
use Illuminate\Support\Facades\Storage;
use Laravel\Sanctum\Sanctum;
use Tests\TestCase;

class AdminCatalogTest extends TestCase
{
    use RefreshDatabase;

    public function test_customer_cannot_access_admin_endpoints(): void
    {
        Sanctum::actingAs(User::factory()->create());

        $this->getJson('/api/v1/admin/dashboard')->assertForbidden();
    }

    public function test_category_with_products_cannot_be_deleted(): void
    {
        Sanctum::actingAs(User::factory()->admin()->create());
        $product = Product::factory()->create();

        $this->deleteJson("/api/v1/admin/categories/{$product->category_id}")->assertConflict();
        $this->assertModelExists($product);
    }

    public function test_product_with_orders_cannot_be_deleted(): void
    {
        Sanctum::actingAs(User::factory()->admin()->create());
        $product = Product::factory()->create();
        $this->postJson('/api/v1/admin/orders', [
            'user_id' => User::factory()->create()->id,
            'payment_method' => 'cod',
            'items' => [['product_id' => $product->id, 'quantity' => 1, 'size' => 'S', 'color' => 'Hitam']],
        ])->assertCreated();

        $this->deleteJson("/api/v1/admin/products/{$product->id}")->assertConflict();
    }

    public function test_product_can_be_created_and_updated_with_image_via_multipart(): void
    {
        Storage::fake('public');
        Sanctum::actingAs(User::factory()->admin()->create());
        $category = Category::factory()->create();
        $payload = [
            'name' => 'Jaket Bomber', 'category_id' => $category->id, 'sku' => 'JB-01',
            'price' => '300000', 'sale_price' => '250000', 'stock' => '7',
            'sizes' => ['M', ' L '], 'colors' => ['Hitam'],
            'is_active' => '1', 'is_featured' => '0',
        ];

        $id = $this->post('/api/v1/admin/products', [...$payload, 'image' => UploadedFile::fake()->image('a.jpg')], ['Accept' => 'application/json'])
            ->assertCreated()->json('data.id');
        $oldImage = Product::findOrFail($id)->image;

        $this->post("/api/v1/admin/products/{$id}", [...$payload, '_method' => 'PUT', 'image' => UploadedFile::fake()->image('b.jpg')], ['Accept' => 'application/json'])
            ->assertOk();

        Storage::disk('public')->assertMissing($oldImage);
        Storage::disk('public')->assertExists(Product::findOrFail($id)->image);

        $product = Product::findOrFail($id);
        $this->assertSame(300000, $product->price);
        $this->assertSame(['M', 'L'], $product->sizes);
    }

    public function test_product_price_must_be_whole_rupiah_and_variants_unique(): void
    {
        Sanctum::actingAs(User::factory()->admin()->create());

        $this->postJson('/api/v1/admin/products', [
            'name' => 'X', 'category_id' => Category::factory()->create()->id, 'sku' => 'X-2',
            'price' => 99999.5, 'stock' => 1, 'sizes' => ['M', 'm'], 'is_active' => true, 'is_featured' => false,
        ])->assertUnprocessable()->assertJsonValidationErrors(['price', 'sizes.1']);
    }

    public function test_empty_variant_list_is_stored_as_null(): void
    {
        Sanctum::actingAs(User::factory()->admin()->create());
        $product = Product::factory()->create();

        $this->putJson("/api/v1/admin/products/{$product->id}", [
            'name' => $product->name, 'category_id' => $product->category_id, 'sku' => $product->sku,
            'price' => 100000, 'stock' => 3, 'sizes' => [], 'colors' => null, 'is_active' => true, 'is_featured' => false,
        ])->assertOk()->assertJsonPath('data.sizes', [])->assertJsonPath('data.colors', []);

        $this->assertNull($product->fresh()->sizes);
    }

    public function test_sale_price_must_be_lower_than_price(): void
    {
        Sanctum::actingAs(User::factory()->admin()->create());

        $this->postJson('/api/v1/admin/products', [
            'name' => 'X', 'category_id' => Category::factory()->create()->id, 'sku' => 'X-1',
            'price' => 100000, 'sale_price' => 150000, 'stock' => 1, 'is_active' => true, 'is_featured' => false,
        ])->assertUnprocessable()->assertJsonValidationErrors('sale_price');
    }

    public function test_customer_search_never_returns_admins(): void
    {
        Sanctum::actingAs(User::factory()->admin()->create(['name' => 'Admin Rina']));
        User::factory()->create(['name' => 'Rina Wijaya']);

        $this->getJson('/api/v1/admin/customers?search=rina')
            ->assertOk()
            ->assertJsonCount(1, 'data')
            ->assertJsonPath('data.0.name', 'Rina Wijaya');
    }

    public function test_admin_account_cannot_be_deleted_through_customer_endpoint(): void
    {
        $admin = User::factory()->admin()->create();
        Sanctum::actingAs($admin);

        $this->deleteJson("/api/v1/admin/customers/{$admin->id}")->assertNotFound();
        $this->assertModelExists($admin);
    }
}
