<?php

namespace App\Http\Requests;

use App\Services\RajaOngkirService;
use Illuminate\Validation\Rule;

/** Hitung ongkir untuk isi keranjang ke tujuan & ekspedisi tertentu. */
class ShippingCostRequest extends QuoteRequest
{
    public function rules(): array
    {
        return [
            ...parent::rules(),
            'destination_id' => ['required', 'integer', 'min:1'],
            'destination_label' => ['nullable', 'string', 'max:255'],
            'courier' => ['required', 'string', Rule::in(app(RajaOngkirService::class)->courierCodes())],
        ];
    }
}
