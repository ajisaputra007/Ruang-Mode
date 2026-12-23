<?php

namespace App\Services;

use App\Enums\OrderStatus;
use App\Enums\PaymentMethod;
use App\Enums\PaymentStatus;
use App\Exceptions\BusinessRuleViolation;
use App\Exceptions\MidtransException;
use App\Models\Order;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Log;

/**
 * Alur pembayaran Midtrans:
 * - membuat token Snap saat checkout / saat pelanggan melanjutkan pembayaran,
 * - menyinkronkan status dari API Midtrans (dipanggil frontend setelah popup),
 * - memproses webhook notifikasi Midtrans secara idempoten.
 */
class PaymentService
{
    public function __construct(
        private readonly MidtransService $midtrans,
        private readonly OrderService $orders,
    ) {}

    /** Buat token Snap untuk pesanan Midtrans yang belum dibayar. */
    public function startMidtransPayment(Order $order): Order
    {
        if ($order->payment_method !== PaymentMethod::Midtrans) {
            return $order->load('items', 'user');
        }

        if (! $this->midtrans->isConfigured()) {
            throw new MidtransException(
                'Integrasi Midtrans belum aktif. Isi MIDTRANS_SERVER_KEY dan MIDTRANS_CLIENT_KEY di backend/.env.',
                503
            );
        }

        $order = DB::transaction(function () use ($order) {
            $fresh = Order::lockForUpdate()->findOrFail($order->id);
            $fresh->midtrans_order_id ??= $this->makeMidtransOrderId($fresh);
            $fresh->payment_reference = $fresh->midtrans_order_id;
            $fresh->save();

            return $fresh;
        });

        $result = $this->midtrans->createSnapTransaction($order);

        $order->forceFill([
            'midtrans_snap_token' => $result['token'],
            'midtrans_redirect_url' => $result['redirect_url'],
        ])->save();

        $order->refresh();

        return $order->load('items', 'user');
    }

    /** Kembalikan pesanan apa adanya bila token Snap sudah pernah dibuat. */
    public function ensureSnapToken(Order $order): Order
    {
        if ($order->payment_method !== PaymentMethod::Midtrans) {
            throw new BusinessRuleViolation('Pesanan ini tidak menggunakan pembayaran Midtrans.');
        }

        if ($order->status === OrderStatus::Cancelled) {
            throw new BusinessRuleViolation('Pesanan yang dibatalkan tidak dapat dibayar.');
        }

        if ($order->payment_status !== PaymentStatus::Unpaid) {
            throw new BusinessRuleViolation('Pesanan ini sudah tidak menunggu pembayaran.');
        }

        if ($order->midtrans_snap_token) {
            return $order->load('items', 'user');
        }

        return $this->startMidtransPayment($order);
    }

    /** Cek status langsung ke Midtrans (jalur aman untuk memperbarui status tanpa menunggu webhook). */
    public function syncStatus(Order $order): Order
    {
        if ($order->payment_method !== PaymentMethod::Midtrans || ! $order->midtrans_order_id) {
            return $order->load('items', 'user');
        }

        if ($order->payment_status !== PaymentStatus::Unpaid || $order->status === OrderStatus::Cancelled) {
            return $order->load('items', 'user');
        }

        $status = $this->midtrans->transactionStatus($order->midtrans_order_id);
        if ($status === null) {
            return $order->load('items', 'user');
        }

        $this->ensureAmountMatches($order, $status);

        return $this->applyStatus($order, $status);
    }

    /**
     * Proses notifikasi HTTP Midtrans. Signature & nominal diverifikasi sebelum status diubah.
     *
     * @param  array<string, mixed>  $payload
     */
    public function handleNotification(array $payload): Order
    {
        if (! $this->midtrans->signatureKeyConfigured()) {
            throw new MidtransException('Integrasi Midtrans belum aktif. Isi MIDTRANS_SERVER_KEY di backend/.env.', 503);
        }

        $orderId = trim((string) ($payload['order_id'] ?? ''));
        $statusCode = trim((string) ($payload['status_code'] ?? ''));
        $grossAmount = trim((string) ($payload['gross_amount'] ?? ''));
        $signature = trim((string) ($payload['signature_key'] ?? ''));
        $transactionStatus = trim((string) ($payload['transaction_status'] ?? ''));

        if ($orderId === '' || $statusCode === '' || $grossAmount === '' || $signature === '' || $transactionStatus === '') {
            throw new MidtransException('Payload notifikasi Midtrans tidak lengkap.', 422);
        }

        $expected = hash('sha512', $orderId.$statusCode.$grossAmount.$this->midtrans->signatureKey());
        if (! hash_equals($expected, strtolower($signature))) {
            Log::warning('Midtrans notification signature mismatch', ['order_id' => $orderId]);

            throw new MidtransException('Signature notifikasi Midtrans tidak valid.', 403);
        }

        $order = Order::where('midtrans_order_id', $orderId)->first();
        if (! $order) {
            throw new MidtransException('Pesanan untuk notifikasi Midtrans tidak ditemukan.', 404);
        }

        $this->ensureAmountMatches($order, $payload);

        return $this->applyStatus($order, $payload);
    }

    /**
     * Terapkan status transaksi Midtrans secara idempoten.
     *
     * @param  array<string, mixed>  $data
     */
    private function applyStatus(Order $order, array $data): Order
    {
        return DB::transaction(function () use ($order, $data) {
            $order = Order::lockForUpdate()->findOrFail($order->id);

            $txStatus = strtolower(trim((string) ($data['transaction_status'] ?? '')));
            $fraudStatus = strtolower(trim((string) ($data['fraud_status'] ?? '')));
            $statusCode = trim((string) ($data['status_code'] ?? ''));

            // Notifikasi bisa datang tidak berurutan: jangan biarkan status lama menimpa transaksi lunas.
            if ($order->payment_status === PaymentStatus::Paid && in_array($txStatus, ['pending', 'deny', 'cancel', 'expire', 'failure'], true)) {
                return $order->load('items', 'user');
            }
            if ($order->payment_status === PaymentStatus::Refunded
                && ! in_array($txStatus, ['refund', 'partial_refund', 'chargeback', 'partial_chargeback'], true)) {
                return $order->load('items', 'user');
            }

            if ($txStatus !== '') {
                $order->midtrans_transaction_status = $txStatus;
            }
            if (! empty($data['transaction_id'])) {
                $order->midtrans_transaction_id = (string) $data['transaction_id'];
            }
            if (! empty($data['payment_type'])) {
                $order->midtrans_payment_type = (string) $data['payment_type'];
            }

            $successCode = $statusCode === '' || $statusCode === '200';
            // Capture kartu wajib fraud_status=accept; settlement non-kartu boleh tanpa fraud_status.
            $fraudAccepted = $txStatus === 'capture'
                ? $fraudStatus === 'accept'
                : ($fraudStatus === '' || $fraudStatus === 'accept');
            $isPaid = $successCode && $fraudAccepted && in_array($txStatus, ['capture', 'settlement'], true);

            if ($isPaid) {
                if ($order->payment_status === PaymentStatus::Unpaid) {
                    $order->payment_status = PaymentStatus::Paid;
                    $order->paid_at = $order->paid_at ?? now();
                    if ($order->status === OrderStatus::Pending) {
                        $order->status = OrderStatus::Processing;
                    }
                }
            } elseif ($txStatus === 'pending') {
                // Pembayaran belum selesai: biarkan tetap Belum Bayar / Menunggu.
            } elseif (in_array($txStatus, ['deny', 'cancel', 'expire', 'failure'], true)) {
                // Transaksi gagal/kedaluwarsa: batalkan pesanan yang masih menunggu & kembalikan stok.
                if ($order->payment_status === PaymentStatus::Unpaid && $order->status === OrderStatus::Pending) {
                    $order->status = OrderStatus::Cancelled;
                    $this->orders->restoreStock($order);
                }
            } elseif (in_array($txStatus, ['refund', 'partial_refund', 'chargeback', 'partial_chargeback'], true)) {
                if ($order->payment_status === PaymentStatus::Paid) {
                    $order->payment_status = PaymentStatus::Refunded;
                }
            }

            $order->save();

            return $order->load('items', 'user');
        });
    }

    /** @param array<string, mixed> $data */
    private function ensureAmountMatches(Order $order, array $data): void
    {
        if (! array_key_exists('gross_amount', $data)) {
            return;
        }

        $gross = (string) $data['gross_amount'];
        if (! is_numeric($gross) || (int) round((float) $gross) !== (int) $order->total) {
            Log::warning('Midtrans amount mismatch', [
                'order_id' => $order->midtrans_order_id,
                'expected' => $order->total,
                'received' => $gross,
            ]);

            throw new MidtransException('Nominal notifikasi Midtrans tidak sesuai dengan total pesanan.', 422);
        }
    }

    private function makeMidtransOrderId(Order $order): string
    {
        // order_number unik dan hanya berisi huruf/angka/tanda hubung, maksimal 50 karakter.
        return 'MTR-'.$order->order_number;
    }
}
