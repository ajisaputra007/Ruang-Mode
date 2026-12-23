<?php

namespace App\Http\Requests\Account;

use App\Enums\PaymentMethod;
use App\Http\Requests\QuoteRequest;
use App\Services\MidtransService;
use App\Services\RajaOngkirService;
use Illuminate\Validation\Rule;
use Illuminate\Validation\Validator;

class CheckoutRequest extends QuoteRequest
{
    public function rules(): array
    {
        $rajaOngkir = app(RajaOngkirService::class);
        $needsShipping = $rajaOngkir->isConfigured();

        return [
            ...parent::rules(),
            'shipping_address' => ['required', 'string', 'min:10', 'max:500'],
            // Pelanggan memilih Midtrans (online) atau COD; transfer/e-wallet hanya untuk data lama/manual.
            'payment_method' => ['required', Rule::in([PaymentMethod::Midtrans->value, PaymentMethod::Cod->value])],
            'notes' => ['nullable', 'string', 'max:500'],
            // Saat RajaOngkir aktif, tujuan dan layanan pengiriman wajib dipilih.
            'destination_id' => ['nullable', 'integer', 'min:1', Rule::requiredIf($needsShipping)],
            'destination_label' => ['nullable', 'string', 'max:255'],
            'courier' => ['nullable', 'string', Rule::in($rajaOngkir->courierCodes()), Rule::requiredIf($needsShipping)],
            'shipping_service' => ['nullable', 'string', 'max:50', Rule::requiredIf($needsShipping)],
        ];
    }

    public function after(): array
    {
        return [
            function (Validator $validator) {
                if ($validator->errors()->has('payment_method')) {
                    return;
                }

                if ($this->input('payment_method') === PaymentMethod::Midtrans->value
                    && ! app(MidtransService::class)->isConfigured()) {
                    $validator->errors()->add(
                        'payment_method',
                        'Pembayaran online Midtrans belum dikonfigurasi. Gunakan COD atau hubungi admin.'
                    );
                }
            },
        ];
    }

    public function messages(): array
    {
        return [
            'payment_method.in' => 'Metode pembayaran tidak tersedia.',
            'destination_id.required' => 'Pilih kecamatan tujuan pengiriman.',
            'courier.required' => 'Pilih ekspedisi pengiriman.',
            'shipping_service.required' => 'Pilih layanan pengiriman.',
        ];
    }
}
