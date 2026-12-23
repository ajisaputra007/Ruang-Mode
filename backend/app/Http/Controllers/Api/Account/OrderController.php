<?php

namespace App\Http\Controllers\Api\Account;

use App\Exceptions\MidtransException;
use App\Http\Controllers\Controller;
use App\Http\Requests\Account\CheckoutRequest;
use App\Http\Resources\OrderResource;
use App\Services\OrderService;
use App\Services\PaymentService;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;

class OrderController extends Controller
{
    public function index(Request $request): AnonymousResourceCollection
    {
        $orders = $request->user()->orders()->withCount('items')->latest()->paginate(10);

        return OrderResource::collection($orders);
    }

    /** Query dibatasi pada pesanan milik user, sehingga pesanan orang lain -> 404. */
    public function show(Request $request, int $order): OrderResource
    {
        return new OrderResource($request->user()->orders()->with('items')->findOrFail($order));
    }

    public function store(CheckoutRequest $request, OrderService $orders, PaymentService $payments): JsonResponse
    {
        $order = $orders->checkout($request->user(), $request->validated());

        // Bila token Snap gagal dibuat, pesanan dibatalkan (stok kembali) agar tidak ada pesanan yatim.
        if ($order->payment_method->isOnline()) {
            try {
                $order = $payments->startMidtransPayment($order);
            } catch (MidtransException $e) {
                $orders->discardUnpaid($order);
                throw $e;
            }
        }

        return (new OrderResource($order))->response()->setStatusCode(201);
    }

    /** Pastikan pesanan Midtrans memiliki token Snap (dipakai tombol "Bayar sekarang"). */
    public function payment(Request $request, int $order, PaymentService $payments): OrderResource
    {
        $order = $request->user()->orders()->with('items')->findOrFail($order);

        return new OrderResource($payments->ensureSnapToken($order));
    }

    /** Sinkronkan status pembayaran Midtrans langsung ke API Midtrans. */
    public function syncPayment(Request $request, int $order, PaymentService $payments): OrderResource
    {
        $order = $request->user()->orders()->with('items')->findOrFail($order);

        return new OrderResource($payments->syncStatus($order));
    }
}
