<?php

namespace App\Http\Requests\Account;

use App\Enums\PaymentMethod;
use App\Http\Requests\QuoteRequest;
use Illuminate\Validation\Rule;

class CheckoutRequest extends QuoteRequest
{
    public function rules(): array
    {
        return [
            ...parent::rules(),
            'shipping_address' => ['required', 'string', 'min:10', 'max:500'],
            'payment_method' => ['required', Rule::enum(PaymentMethod::class)],
            'notes' => ['nullable', 'string', 'max:500'],
        ];
    }
}
