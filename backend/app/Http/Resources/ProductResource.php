<?php

namespace App\Http\Resources;

use App\Models\Product;
use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\JsonResource;

/** @mixin Product */
class ProductResource extends JsonResource
{
    public function toArray(Request $request): array
    {
        return [
            'id' => $this->id,
            'name' => $this->name,
            'slug' => $this->slug,
            'sku' => $this->sku,
            'description' => $this->description,
            'price' => $this->price,
            'sale_price' => $this->sale_price,
            'effective_price' => $this->effectivePrice(),
            'is_on_sale' => $this->isOnSale(),
            'stock' => $this->stock,
            'weight' => (int) ($this->weight ?? 500),
            'sizes' => $this->sizeOptions(),
            'colors' => $this->colorOptions(),
            'material' => $this->material,
            'image_url' => $this->imageUrl(),
            'is_active' => $this->is_active,
            'is_featured' => $this->is_featured,
            'category' => new CategoryResource($this->whenLoaded('category')),
            'order_items_count' => $this->whenCounted('orderItems'),
            'created_at' => $this->created_at?->toIso8601String(),
        ];
    }
}
