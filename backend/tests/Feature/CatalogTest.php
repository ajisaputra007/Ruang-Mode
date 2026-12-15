<?php

namespace Tests\Feature;

use App\Models\Category;
use App\Models\Product;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class CatalogTest extends TestCase
{
    use RefreshDatabase;

    public function test_only_available_products_are_listed(): void
    {
        $visible = Product::factory()->create(['name' => 'Kaos Polos']);
        Product::factory()->create(['is_active' => false]);
        Product::factory()->for(Category::factory()->state(['is_active' => false]))->create();

        $this->getJson('/api/v1/products')
            ->assertOk()
            ->assertJsonCount(1, 'data')
            ->assertJsonPath('data.0.id', $visible->id)
            ->assertJsonStructure(['data', 'links', 'meta' => ['current_page', 'last_page', 'total']]);
    }

    public function test_search_is_case_insensitive_and_category_filter_uses_slug(): void
    {
        $category = Category::factory()->create(['name' => 'Baju Pria']);
        Product::factory()->for($category)->create(['name' => 'Kemeja Batik']);
        Product::factory()->create(['name' => 'Kemeja Flanel']);

        $this->getJson('/api/v1/products?search=KEMEJA')->assertJsonCount(2, 'data');
        $this->getJson('/api/v1/products?search=kemeja&category=baju-pria')
            ->assertJsonCount(1, 'data')
            ->assertJsonPath('data.0.name', 'Kemeja Batik');
    }

    public function test_product_detail_by_slug_includes_variants_and_related(): void
    {
        $product = Product::factory()->create(['name' => 'Blouse Floral', 'sizes' => ['S', 'M', 'L'], 'colors' => ['Pink', 'Putih']]);
        Product::factory()->for($product->category)->create();

        $this->getJson('/api/v1/products/blouse-floral')
            ->assertOk()
            ->assertJsonPath('data.sizes', ['S', 'M', 'L'])
            ->assertJsonPath('data.colors', ['Pink', 'Putih'])
            ->assertJsonPath('data.price', 100000)
            ->assertJsonCount(1, 'related');
    }

    public function test_inactive_product_detail_returns_404(): void
    {
        Product::factory()->create(['name' => 'Arsip', 'is_active' => false]);

        $this->getJson('/api/v1/products/arsip')->assertNotFound()->assertJsonStructure(['message']);
    }

    public function test_duplicate_names_get_unique_slugs(): void
    {
        $a = Product::factory()->create(['name' => 'Kaos Polos']);
        $b = Product::factory()->create(['name' => 'Kaos Polos']);

        $this->assertSame('kaos-polos', $a->slug);
        $this->assertSame('kaos-polos-2', $b->slug);
    }
}
