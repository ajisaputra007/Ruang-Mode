<?php

namespace App\Models;

use App\Enums\OrderStatus;
use App\Enums\PaymentMethod;
use App\Enums\PaymentStatus;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Eloquent\Relations\HasMany;
use Illuminate\Support\Str;

class Order extends Model
{
    protected $fillable = [
        'user_id', 'subtotal', 'shipping_cost', 'discount', 'total', 'status',
        'payment_method', 'payment_status', 'payment_reference', 'shipping_address',
        'shipping_destination_id', 'shipping_destination_label', 'shipping_courier',
        'shipping_service', 'shipping_etd', 'shipping_weight', 'notes',
        'midtrans_order_id', 'midtrans_snap_token', 'midtrans_redirect_url',
        'midtrans_transaction_id', 'midtrans_payment_type', 'midtrans_transaction_status', 'paid_at',
    ];

    protected function casts(): array
    {
        return [
            'subtotal' => 'integer',
            'shipping_cost' => 'integer',
            'discount' => 'integer',
            'total' => 'integer',
            'shipping_weight' => 'integer',
            'status' => OrderStatus::class,
            'payment_method' => PaymentMethod::class,
            'payment_status' => PaymentStatus::class,
            'paid_at' => 'datetime',
        ];
    }

    protected static function booted(): void
    {
        static::creating(function (Order $order) {
            $order->order_number ??= 'ORD-'.now()->format('Ymd').'-'.Str::upper(Str::random(6));
        });
    }

    public function user(): BelongsTo
    {
        return $this->belongsTo(User::class);
    }

    public function items(): HasMany
    {
        return $this->hasMany(OrderItem::class);
    }

    /**
     * Transisi pembayaran yang sah untuk pesanan ini:
     * pesanan batal tidak bisa dilunasi, dan refund hanya untuk pesanan batal.
     *
     * @return list<PaymentStatus>
     */
    public function allowedPaymentStatuses(): array
    {
        $cancelled = $this->status === OrderStatus::Cancelled;

        return array_values(array_filter(
            $this->payment_status->nextStatuses(),
            fn (PaymentStatus $next) => match ($next) {
                PaymentStatus::Paid => ! $cancelled,
                PaymentStatus::Refunded => $cancelled,
                PaymentStatus::Unpaid => false,
            },
        ));
    }
}
