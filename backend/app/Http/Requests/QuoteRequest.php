<?php

namespace App\Http\Requests;

use App\Services\RajaOngkirService;
use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Validation\Rule;

/** Validasi format item keranjang + konteks pengiriman; ketersediaan stok/varian dicek di OrderService. */
class QuoteRequest extends FormRequest
{
    public function rules(): array
    {
        return [
            'items' => ['required', 'array', 'min:1', 'max:50'],
            'items.*.product_id' => ['required', 'integer'],
            'items.*.quantity' => ['required', 'integer', 'min:1', 'max:999'],
            'items.*.size' => ['nullable', 'string', 'max:30'],
            'items.*.color' => ['nullable', 'string', 'max:30'],
            'destination_id' => ['nullable', 'integer', 'min:1'],
            'destination_label' => ['nullable', 'string', 'max:255'],
            'courier' => ['nullable', 'string', Rule::in(app(RajaOngkirService::class)->courierCodes())],
            'shipping_service' => ['nullable', 'string', 'max:50'],
        ];
    }

    /**
     * Konteks pengiriman yang dipakai OrderService::quote().
     *
     * @return array{destination_id: ?int, destination_label: ?string, courier: ?string, shipping_service: ?string}
     */
    public function shippingContext(): array
    {
        return [
            'destination_id' => $this->validated('destination_id'),
            'destination_label' => $this->validated('destination_label'),
            'courier' => $this->validated('courier'),
            'shipping_service' => $this->validated('shipping_service'),
        ];
    }
}
