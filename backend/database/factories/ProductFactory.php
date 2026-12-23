<?php

namespace Database\Factories;

use App\Models\Category;
use App\Models\Product;
use Illuminate\Database\Eloquent\Factories\Factory;

/**
 * @extends Factory<Product>
 */
class ProductFactory extends Factory
{
    public function definition(): array
    {
        return [
            'category_id' => Category::factory(),
            'name' => fake()->unique()->words(3, true),
            'sku' => fake()->unique()->bothify('SKU-####'),
            'price' => 100000,
            'sale_price' => null,
            'stock' => 10,
            'weight' => 500,
            'sizes' => ['S', 'M', 'L'],
            'colors' => ['Hitam'],
            'is_active' => true,
            'is_featured' => false,
        ];
    }
}
