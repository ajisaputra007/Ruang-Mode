<?php

namespace App\Services;

use App\Exceptions\MidtransException;
use App\Models\Order;
use Illuminate\Http\Client\ConnectionException;
use Illuminate\Http\Client\PendingRequest;
use Illuminate\Http\Client\Response;
use Illuminate\Support\Facades\Http;
use Illuminate\Support\Facades\Log;
use Illuminate\Support\Str;

/**
 * Klien Midtrans Snap.
 *
 * - Buat transaksi: POST {snap_base_url}/snap/v1/transactions (Basic Auth server key)
 * - Status transaksi: GET {api_base_url}/v2/{order_id}/status (Basic Auth server key)
 *
 * Server key hanya disimpan di backend. Frontend hanya menerima client key + token Snap.
 */
class MidtransService
{
    private const PAYMENT_TYPE_LABELS = [
        'credit_card' => 'Kartu Kredit/Debit',
        'bank_transfer' => 'Transfer Bank / Virtual Account',
        'echannel' => 'Mandiri Bill',
        'gopay' => 'GoPay',
        'shopeepay' => 'ShopeePay',
        'dana' => 'DANA',
        'qris' => 'QRIS',
        'cstore' => 'Gerai Retail',
        'akulaku' => 'Akulaku',
        'kredivo' => 'Kredivo',
        'bca_klikpay' => 'BCA KlikPay',
        'bri_epay' => 'BRImo',
        'cimb_clicks' => 'CIMB Clicks',
        'danamon_online' => 'Danamon Online',
    ];

    private const TRANSACTION_STATUS_LABELS = [
        'pending' => 'Menunggu Pembayaran',
        'capture' => 'Pembayaran Kartu',
        'settlement' => 'Lunas',
        'authorize' => 'Diotorisasi',
        'deny' => 'Ditolak',
        'cancel' => 'Dibatalkan',
        'expire' => 'Kedaluwarsa',
        'failure' => 'Gagal',
        'refund' => 'Dikembalikan',
        'partial_refund' => 'Dikembalikan Sebagian',
        'chargeback' => 'Chargeback',
        'partial_chargeback' => 'Chargeback Sebagian',
    ];

    /** Integrasi aktif bila server key dan client key sudah diisi. */
    public function isConfigured(): bool
    {
        return $this->serverKey() !== '' && $this->clientKey() !== '';
    }

    public function serverKey(): string
    {
        return trim((string) config('services.midtrans.server_key'));
    }

    public function clientKey(): string
    {
        return trim((string) config('services.midtrans.client_key'));
    }

    /** Signature Secret Key (baru); fallback server key untuk akun Midtrans lama. */
    public function signatureKey(): string
    {
        $secret = trim((string) config('services.midtrans.signature_secret_key'));

        return $secret !== '' ? $secret : $this->serverKey();
    }

    public function signatureKeyConfigured(): bool
    {
        return $this->signatureKey() !== '';
    }

    public function isProduction(): bool
    {
        return (bool) config('services.midtrans.is_production', false);
    }

    public function snapBaseUrl(): string
    {
        return $this->isProduction()
            ? 'https://app.midtrans.com'
            : 'https://app.sandbox.midtrans.com';
    }

    public function apiBaseUrl(): string
    {
        return $this->isProduction()
            ? 'https://api.midtrans.com'
            : 'https://api.sandbox.midtrans.com';
    }

    public function snapJsUrl(): string
    {
        return $this->snapBaseUrl().'/snap/snap.js';
    }

    /** Konfigurasi publik untuk frontend (tanpa server key). */
    public function publicConfig(): array
    {
        $enabled = $this->isConfigured();

        return [
            'enabled' => $enabled,
            'client_key' => $enabled ? $this->clientKey() : null,
            'is_production' => $this->isProduction(),
            'snap_js_url' => $this->snapJsUrl(),
            'message' => $enabled
                ? null
                : 'Integrasi Midtrans belum aktif. Isi MIDTRANS_SERVER_KEY dan MIDTRANS_CLIENT_KEY di backend/.env.',
        ];
    }

    /**
     * Buat token Snap untuk pesanan. Order harus sudah memiliki midtrans_order_id.
     *
     * @return array{token: string, redirect_url: ?string}
     */
    public function createSnapTransaction(Order $order): array
    {
        if (! $this->isConfigured()) {
            throw new MidtransException(
                'Integrasi Midtrans belum aktif. Isi MIDTRANS_SERVER_KEY dan MIDTRANS_CLIENT_KEY di backend/.env.',
                503
            );
        }

        if (! $order->midtrans_order_id) {
            throw new MidtransException('Nomor transaksi Midtrans belum dibuat untuk pesanan ini.', 500);
        }

        $response = $this->send(fn (PendingRequest $http) => $http->post(
            $this->snapBaseUrl().'/snap/v1/transactions',
            $this->snapPayload($order),
        ));

        if (! $response->successful()) {
            throw $this->errorFrom($response);
        }

        $json = $response->json();
        if (! is_array($json) || ! is_string($json['token'] ?? null) || $json['token'] === '') {
            Log::warning('Midtrans Snap returned invalid response', ['status' => $response->status()]);

            throw new MidtransException('Respons Midtrans tidak valid.');
        }

        return [
            'token' => $json['token'],
            'redirect_url' => is_string($json['redirect_url'] ?? null) ? $json['redirect_url'] : null,
        ];
    }

    /**
     * Ambil status transaksi terkini dari Midtrans. Null bila transaksi belum ada di Midtrans.
     *
     * @return ?array<string, mixed>
     */
    public function transactionStatus(string $midtransOrderId): ?array
    {
        if (! $this->isConfigured()) {
            throw new MidtransException(
                'Integrasi Midtrans belum aktif. Isi MIDTRANS_SERVER_KEY dan MIDTRANS_CLIENT_KEY di backend/.env.',
                503
            );
        }

        $response = $this->send(fn (PendingRequest $http) => $http->get(
            $this->apiBaseUrl().'/v2/'.rawurlencode($midtransOrderId).'/status'
        ));

        $json = $response->json();

        if ($response->status() === 404 || (is_array($json) && (string) ($json['status_code'] ?? '') === '404')) {
            return null;
        }

        if (! $response->successful()) {
            throw $this->errorFrom($response);
        }

        if (! is_array($json) || ! isset($json['transaction_status'])) {
            Log::warning('Midtrans status returned invalid response', ['status' => $response->status()]);

            throw new MidtransException('Respons status Midtrans tidak valid.');
        }

        return $json;
    }

    /** Payload Snap: total, item, dan data pelanggan. */
    public function snapPayload(Order $order): array
    {
        $order->loadMissing('items', 'user');

        $customer = $this->customerDetails($order);

        return [
            'transaction_details' => [
                'order_id' => $order->midtrans_order_id,
                'gross_amount' => (int) $order->total,
            ],
            'credit_card' => [
                'secure' => true,
            ],
            'item_details' => $this->itemDetails($order),
            'customer_details' => $customer,
        ];
    }

    /** @return array<string, mixed> */
    private function customerDetails(Order $order): array
    {
        $user = $order->user;
        $name = trim((string) ($user?->name ?? 'Pelanggan'));
        $parts = preg_split('/\s+/', $name, 2) ?: [$name];
        $details = array_filter([
            'first_name' => $parts[0] ?? $name,
            'last_name' => $parts[1] ?? null,
            'email' => $user?->email,
            'phone' => $user?->phone,
        ], fn ($value) => $value !== null && $value !== '');

        $address = trim((string) $order->shipping_address);
        if ($address !== '') {
            $details['shipping_address'] = array_filter([
                'first_name' => $details['first_name'] ?? null,
                'last_name' => $details['last_name'] ?? null,
                'email' => $details['email'] ?? null,
                'phone' => $details['phone'] ?? null,
                'address' => Str::limit($address, 200, ''),
                'country_code' => 'IDN',
            ], fn ($value) => $value !== null && $value !== '');
        }

        return $details;
    }

    /**
     * Rincian item harus berjumlah sama dengan transaction_details.gross_amount.
     *
     * @return list<array{id: string, price: int, quantity: int, name: string}>
     */
    private function itemDetails(Order $order): array
    {
        $items = [];

        foreach ($order->items as $item) {
            $items[] = [
                'id' => 'ITEM-'.$item->id,
                'price' => (int) $item->price,
                'quantity' => (int) $item->quantity,
                'name' => Str::limit((string) $item->product_name, 50, ''),
            ];
        }

        if ((int) $order->shipping_cost > 0) {
            $items[] = [
                'id' => 'SHIPPING',
                'price' => (int) $order->shipping_cost,
                'quantity' => 1,
                'name' => 'Ongkos Kirim',
            ];
        }

        if ((int) $order->discount > 0) {
            $items[] = [
                'id' => 'DISCOUNT',
                'price' => -(int) $order->discount,
                'quantity' => 1,
                'name' => 'Diskon',
            ];
        }

        return $items;
    }

    /**
     * @param  callable(PendingRequest): Response  $call
     */
    private function send(callable $call): Response
    {
        $http = Http::acceptJson()
            ->withBasicAuth($this->serverKey(), '')
            ->timeout((int) config('services.midtrans.timeout', 15));

        try {
            return $call($http);
        } catch (ConnectionException $e) {
            Log::warning('Midtrans connection failed', ['error' => $e->getMessage()]);

            throw new MidtransException('Tidak dapat terhubung ke layanan Midtrans. Coba lagi beberapa saat lagi.');
        }
    }

    private function errorFrom(Response $response): MidtransException
    {
        $json = $response->json();
        $messages = is_array($json) ? ($json['error_messages'] ?? null) : null;
        $message = is_array($messages)
            ? implode(' ', array_map('strval', $messages))
            : (is_array($json) ? ($json['status_message'] ?? $json['message'] ?? null) : null);

        Log::warning('Midtrans responded with error', ['status' => $response->status(), 'message' => $message]);

        return new MidtransException(
            $message
                ? 'Layanan Midtrans menolak permintaan: '.$message
                : 'Layanan Midtrans sedang bermasalah (HTTP '.$response->status().').'
        );
    }

    public static function paymentTypeLabel(?string $type): ?string
    {
        $type = trim((string) $type);
        if ($type === '') {
            return null;
        }

        return self::PAYMENT_TYPE_LABELS[$type] ?? Str::headline($type);
    }

    public static function transactionStatusLabel(?string $status): ?string
    {
        $status = strtolower(trim((string) $status));
        if ($status === '') {
            return null;
        }

        return self::TRANSACTION_STATUS_LABELS[$status] ?? Str::headline($status);
    }
}
