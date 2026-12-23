<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Http\Requests\QuoteRequest;
use App\Http\Resources\ProductResource;
use App\Services\OrderService;
use Illuminate\Http\JsonResponse;

/**
 * Keranjang disimpan di sisi klien; endpoint ini menghitung ulang
 * harga, stok, dan ongkir dari data terkini agar total selalu akurat.
 */
class CartController extends Controller
{
    public function quote(QuoteRequest $request, OrderService $orders): JsonResponse
    {
        $quote = $orders->quote($request->validated('items'), false, $request->shippingContext());

        $quote['lines'] = array_map(fn (array $line) => [
            ...$line,
            'product' => $line['product'] ? new ProductResource($line['product']) : null,
        ], $quote['lines']);

        return response()->json(['data' => $quote]);
    }
}
