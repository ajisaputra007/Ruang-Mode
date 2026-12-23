<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Services\MidtransService;
use App\Services\PaymentService;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;

/**
 * Konfigurasi publik Midtrans (client key + snap.js) dan webhook notifikasi.
 * Server key tetap hanya ada di backend.
 */
class PaymentController extends Controller
{
    public function __construct(
        private readonly MidtransService $midtrans,
        private readonly PaymentService $payments,
    ) {}

    public function config(): JsonResponse
    {
        return response()->json(['data' => $this->midtrans->publicConfig()]);
    }

    /** Endpoint webhook yang dipanggil server Midtrans (tanpa autentikasi Sanctum). */
    public function notification(Request $request): JsonResponse
    {
        $order = $this->payments->handleNotification($request->all());

        return response()->json([
            'message' => 'Notifikasi pembayaran Midtrans diproses.',
            'data' => [
                'order_number' => $order->order_number,
                'payment_status' => $order->payment_status->value,
                'transaction_status' => $order->midtrans_transaction_status,
            ],
        ]);
    }
}
