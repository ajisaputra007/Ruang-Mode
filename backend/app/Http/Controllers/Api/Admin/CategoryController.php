<?php

namespace App\Http\Controllers\Api\Admin;

use App\Exceptions\BusinessRuleViolation;
use App\Http\Controllers\Controller;
use App\Http\Requests\Admin\CategoryRequest;
use App\Http\Resources\CategoryResource;
use App\Models\Category;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;
use Illuminate\Http\Response;

class CategoryController extends Controller
{
    public function index(Request $request): AnonymousResourceCollection
    {
        $categories = Category::withCount('products')
            ->when($request->string('search')->trim()->value(), fn ($q, $search) => $q->whereLike('name', "%{$search}%"))
            ->orderBy('name')
            ->paginate(min(max($request->integer('per_page', 10), 1), 100))
            ->withQueryString();

        return CategoryResource::collection($categories);
    }

    public function store(CategoryRequest $request): JsonResponse
    {
        $category = $this->save(new Category, $request);

        return (new CategoryResource($category))->response()->setStatusCode(201);
    }

    public function show(Category $category): CategoryResource
    {
        return new CategoryResource($category->loadCount('products'));
    }

    public function update(CategoryRequest $request, Category $category): CategoryResource
    {
        return new CategoryResource($this->save($category, $request));
    }

    public function destroy(Category $category): Response
    {
        if ($category->products()->exists()) {
            throw new BusinessRuleViolation('Kategori masih memiliki produk. Pindahkan atau hapus produknya terlebih dahulu, atau nonaktifkan kategori.');
        }

        $category->deleteUploadedImage();
        $category->delete();

        return response()->noContent();
    }

    private function save(Category $category, CategoryRequest $request): Category
    {
        $category->fill($request->safe()->except('image'));

        if ($request->hasFile('image')) {
            $category->replaceImage($request->file('image'));
        }

        $category->save();

        return $category->loadCount('products');
    }
}
