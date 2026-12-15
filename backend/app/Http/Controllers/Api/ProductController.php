<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Http\Resources\ProductResource;
use App\Models\Product;
use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;

class ProductController extends Controller
{
    public function index(Request $request): AnonymousResourceCollection
    {
        $filters = $request->validate([
            'search' => ['nullable', 'string', 'max:100'],
            'category' => ['nullable', 'string', 'max:255'],
            'featured' => ['nullable', 'boolean'],
            'sort' => ['nullable', 'in:newest,price_asc,price_desc'],
            'per_page' => ['nullable', 'integer', 'min:1', 'max:48'],
        ]);

        $products = Product::available()
            ->with('category')
            ->when($filters['search'] ?? null, fn ($q, $search) => $q->whereLike('name', "%{$search}%"))
            ->when($filters['category'] ?? null, fn ($q, $slug) => $q->whereRelation('category', 'slug', $slug))
            ->when($request->boolean('featured'), fn ($q) => $q->where('is_featured', true))
            ->when(
                $filters['sort'] ?? 'newest',
                fn ($q, $sort) => match ($sort) {
                    'price_asc' => $q->orderByRaw('COALESCE(sale_price, price) ASC'),
                    'price_desc' => $q->orderByRaw('COALESCE(sale_price, price) DESC'),
                    default => $q->latest(),
                },
            )
            ->orderBy('id')
            ->paginate($filters['per_page'] ?? 12)
            ->withQueryString();

        return ProductResource::collection($products);
    }

    public function show(string $slug): ProductResource
    {
        $product = Product::available()->with('category')->where('slug', $slug)->firstOrFail();

        $related = Product::available()
            ->with('category')
            ->where('category_id', $product->category_id)
            ->whereKeyNot($product->id)
            ->latest()
            ->limit(4)
            ->get();

        return (new ProductResource($product))->additional([
            'related' => ProductResource::collection($related),
        ]);
    }
}
