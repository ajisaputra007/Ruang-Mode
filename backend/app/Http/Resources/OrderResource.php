<?php

namespace App\Http\Resources;

use App\Enums\OrderStatus;
use App\Enums\PaymentStatus;
use App\Models\Order;
use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\JsonResource;

/** @mixin Order */
class OrderResource extends JsonResource
{
    public function toArray(Request $request): array
    {
        return [
            'id' => $this->id,
            'order_number' => $this->order_number,
            'status' => $this->status->value,
            'status_label' => $this->status->label(),
            'payment_method' => $this->payment_method->value,
            'payment_method_label' => $this->payment_method->label(),
            'payment_status' => $this->payment_status->value,
            'payment_status_label' => $this->payment_status->label(),
            'payment_reference' => $this->payment_reference,
            'subtotal' => $this->subtotal,
            'shipping_cost' => $this->shipping_cost,
            'discount' => $this->discount,
            'total' => $this->total,
            'shipping_address' => $this->shipping_address,
            'notes' => $this->notes,
            'items_count' => $this->whenCounted('items'),
            'items' => OrderItemResource::collection($this->whenLoaded('items')),
            'customer' => new UserResource($this->whenLoaded('user')),
            // Admin UI hanya menampilkan transisi yang sah menurut aturan backend.
            'allowed_statuses' => $this->when(
                $request->user()?->isAdmin(),
                fn () => array_map(fn (OrderStatus $s) => ['value' => $s->value, 'label' => $s->label()], $this->status->nextStatuses()),
            ),
            'allowed_payment_statuses' => $this->when(
                $request->user()?->isAdmin(),
                fn () => array_map(fn (PaymentStatus $s) => ['value' => $s->value, 'label' => $s->label()], $this->allowedPaymentStatuses()),
            ),
            'created_at' => $this->created_at?->toIso8601String(),
            'updated_at' => $this->updated_at?->toIso8601String(),
        ];
    }
}
