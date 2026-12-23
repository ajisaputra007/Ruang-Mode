<?php

namespace App\Models;

use App\Models\Concerns\HasImage;
use App\Models\Concerns\HasUniqueSlug;
use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Eloquent\Relations\HasMany;

class Product extends Model
{
    use HasFactory, HasImage, HasUniqueSlug;

    protected $fillable = [
        'category_id', 'name', 'description', 'sku', 'price', 'sale_price',
        'stock', 'weight', 'sizes', 'colors', 'material', 'is_active', 'is_featured',
    ];

    protected $attributes = [
        'weight' => 500,
    ];

    protected function casts(): array
    {
        return [
            'price' => 'integer',
            'sale_price' => 'integer',
            'stock' => 'integer',
            'weight' => 'integer',
            'sizes' => 'array',
            'colors' => 'array',
            'is_active' => 'boolean',
            'is_featured' => 'boolean',
        ];
    }

    public function category(): BelongsTo
    {
        return $this->belongsTo(Category::class);
    }

    public function orderItems(): HasMany
    {
        return $this->hasMany(OrderItem::class);
    }

    /** Produk yang boleh tampil di toko: aktif dan kategorinya juga aktif. */
    public function scopeAvailable(Builder $query): void
    {
        $query->where('is_active', true)
            ->whereHas('category', fn (Builder $q) => $q->where('is_active', true));
    }

    public function isOnSale(): bool
    {
        return $this->sale_price !== null && $this->sale_price < $this->price;
    }

    /** Harga yang dibayar pelanggan, dalam Rupiah utuh. */
    public function effectivePrice(): int
    {
        return $this->isOnSale() ? $this->sale_price : $this->price;
    }

    /** @return list<string> */
    public function sizeOptions(): array
    {
        return $this->sizes ?? [];
    }

    /** @return list<string> */
    public function colorOptions(): array
    {
        return $this->colors ?? [];
    }
}
