<?php

namespace Tests\Feature;

use App\Models\Category;
use App\Models\Product;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class PublicStorefrontTest extends TestCase
{
    use RefreshDatabase;

    private function makeProduct(array $attributes = []): Product
    {
        $category = Category::create([
            'name' => 'Baju Wanita',
            'is_active' => true,
        ]);

        return Product::create(array_merge([
            'category_id' => $category->id,
            'name' => 'Blouse Floral Premium',
            'sku' => 'TEST-001',
            'price' => 285000,
            'stock' => 10,
            'is_active' => true,
            'is_featured' => true,
        ], $attributes));
    }

    public function test_guest_can_view_the_public_homepage(): void
    {
        $product = $this->makeProduct();

        $this->get('/')
            ->assertOk()
            ->assertSee('FashionStore')
            ->assertSee('Tidak perlu registrasi untuk melihat-lihat')
            ->assertSee($product->name);
    }

    public function test_guest_can_browse_the_catalog_and_product_detail_without_login(): void
    {
        $product = $this->makeProduct();

        $this->get(route('store.index'))
            ->assertOk()
            ->assertSee($product->name);

        $this->get(route('store.show', $product))
            ->assertOk()
            ->assertSee($product->name)
            ->assertSee('Masuk atau daftar gratis untuk menambahkan produk ke keranjang');
    }

    public function test_inactive_products_are_not_publicly_accessible(): void
    {
        $product = $this->makeProduct(['is_active' => false]);

        $this->get(route('store.show', $product))->assertNotFound();
    }

    public function test_guest_is_redirected_to_login_when_adding_a_product_to_cart(): void
    {
        $product = $this->makeProduct();

        $this->post(route('store.add-cart', $product), ['quantity' => 1])
            ->assertRedirect(route('login'));
    }

    public function test_logged_in_customer_is_redirected_to_the_store_from_the_homepage(): void
    {
        User::create([
            'name' => 'Rina Wijaya',
            'email' => 'rina@example.com',
            'password' => 'password',
            'role' => 'customer',
        ]);

        $this->actingAs(User::where('email', 'rina@example.com')->first())
            ->get('/')
            ->assertRedirect(route('store.index'));
    }

    public function test_logged_in_customer_sees_public_navigation_and_store_sections(): void
    {
        $this->makeProduct();

        $user = User::create([
            'name' => 'Rina Wijaya',
            'email' => 'rina@example.com',
            'password' => 'password',
            'role' => 'customer',
        ]);

        $this->actingAs($user)
            ->get(route('store.index'))
            ->assertOk()
            ->assertSee('data-store-nav-section="produk-unggulan"', false)
            ->assertSee('data-store-nav-section="kategori"', false)
            ->assertSee('data-store-nav-section="produk-terbaru"', false)
            ->assertSee('data-store-nav-section="cara-belanja"', false)
            ->assertSee('id="produk-unggulan"', false)
            ->assertSee('id="kategori"', false)
            ->assertSee('id="produk-terbaru"', false)
            ->assertSee('id="cara-belanja"', false)
            ->assertSee('href="' . route('store.orders') . '"', false);
    }
}
