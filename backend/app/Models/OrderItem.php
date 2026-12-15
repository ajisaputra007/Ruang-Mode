<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;

/**
 * Snapshot nama, harga, dan varian produk saat pesanan dibuat,
 * sehingga riwayat pesanan tetap utuh walau data produk berubah.
 */
class OrderItem extends Model
{
    protected $fillable = ['product_id', 'product_name', 'price', 'quantity', 'subtotal', 'size', 'color'];

    protected function casts(): array
    {
        return [
            'price' => 'integer',
            'quantity' => 'integer',
            'subtotal' => 'integer',
            'quantity' => 'integer',
        ];
    }

    public function order(): BelongsTo
    {
        return $this->belongsTo(Order::class);
    }

    public function product(): BelongsTo
    {
        return $this->belongsTo(Product::class);
    }
}
