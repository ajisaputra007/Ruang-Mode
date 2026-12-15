<?php

namespace App\Http\Controllers\Api\Admin;

use App\Exceptions\BusinessRuleViolation;
use App\Http\Controllers\Controller;
use App\Http\Requests\Admin\ProductRequest;
use App\Http\Resources\ProductResource;
use App\Models\Product;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;
use Illuminate\Http\Response;

class ProductController extends Controller
{
    public function index(Request $request): AnonymousResourceCollection
    {
        $filters = $request->validate([
            'search' => ['nullable', 'string', 'max:100'],
            'category_id' => ['nullable', 'integer'],
            'status' => ['nullable', 'in:active,inactive'],
            'per_page' => ['nullable', 'integer', 'min:1', 'max:100'],
        ]);

        $products = Product::with('category')
            ->when($filters['search'] ?? null, fn ($q, $search) => $q->where(
                fn ($q) => $q->whereLike('name', "%{$search}%")->orWhereLike('sku', "%{$search}%")
            ))
            ->when($filters['category_id'] ?? null, fn ($q, $id) => $q->where('category_id', $id))
            ->when($filters['status'] ?? null, fn ($q, $status) => $q->where('is_active', $status === 'active'))
            ->latest()
            ->orderBy('id')
            ->paginate($filters['per_page'] ?? 12)
            ->withQueryString();

        return ProductResource::collection($products);
    }

    public function store(ProductRequest $request): JsonResponse
    {
        $product = $this->save(new Product, $request);

        return (new ProductResource($product))->response()->setStatusCode(201);
    }

    public function show(Product $product): ProductResource
    {
        return new ProductResource($product->load('category')->loadCount('orderItems'));
    }

    public function update(ProductRequest $request, Product $product): ProductResource
    {
        return new ProductResource($this->save($product, $request));
    }

    public function destroy(Product $product): Response
    {
        if ($product->orderItems()->exists()) {
            throw new BusinessRuleViolation('Produk sudah pernah dipesan sehingga tidak dapat dihapus. Nonaktifkan produk agar tidak tampil di toko.');
        }

        $product->deleteUploadedImage();
        $product->delete();

        return response()->noContent();
    }

    private function save(Product $product, ProductRequest $request): Product
    {
        $product->fill($request->safe()->except('image'));

        if ($request->hasFile('image')) {
            $product->replaceImage($request->file('image'));
        }

        $product->save();

        return $product->load('category');
    }
}
