<?php

namespace App\Http\Requests\Admin;

use App\Enums\PaymentMethod;
use App\Enums\UserRole;
use App\Http\Requests\QuoteRequest;
use Illuminate\Validation\Rule;

class StoreOrderRequest extends QuoteRequest
{
    public function rules(): array
    {
        return [
            ...parent::rules(),
            'user_id' => ['required', 'integer', Rule::exists('users', 'id')->where('role', UserRole::Customer->value)],
            'payment_method' => ['required', Rule::enum(PaymentMethod::class)],
            'shipping_address' => ['nullable', 'string', 'max:500'],
            'notes' => ['nullable', 'string', 'max:500'],
            'shipping_cost' => ['nullable', 'integer', 'min:0', 'max:10000000'],
            'discount' => ['nullable', 'integer', 'min:0'],
        ];
    }

    public function messages(): array
    {
        return ['user_id.exists' => 'Pelanggan tidak ditemukan.'];
    }
}
