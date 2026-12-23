<?php

namespace App\Http\Controllers\Api;

use App\Exceptions\RajaOngkirException;
use App\Http\Controllers\Controller;
use App\Http\Requests\ShippingCostRequest;
use App\Services\OrderService;
use App\Services\RajaOngkirService;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;

/**
 * Integrasi RajaOngkir (Komerce API V2) untuk ongkos kirim.
 * API key hanya disimpan di backend; frontend memanggil endpoint ini.
 */
class ShippingController extends Controller
{
    public function __construct(private readonly RajaOngkirService $rajaOngkir) {}

    /** Status integrasi, gudang asal, dan daftar ekspedisi untuk UI checkout. */
    public function meta(): JsonResponse
    {
        $enabled = $this->rajaOngkir->isConfigured();

        return response()->json(['data' => [
            'enabled' => $enabled,
            'origin' => $enabled
                ? ['id' => (int) $this->rajaOngkir->originId(), 'label' => $this->rajaOngkir->originLabel()]
                : null,
            'couriers' => $enabled ? $this->rajaOngkir->couriers() : [],
            'flat_cost' => (int) config('shop.shipping_cost'),
            'message' => $enabled
                ? null
                : 'Integrasi RajaOngkir belum aktif; ongkos kirim dihitung flat per pesanan.',
        ]]);
    }

    /** Daftar provinsi untuk dropdown tujuan. */
    public function provinces(): JsonResponse
    {
        return response()->json(['data' => $this->rajaOngkir->provinces()]);
    }

    /** Daftar kota/kabupaten dalam provinsi. */
    public function cities(Request $request): JsonResponse
    {
        $filters = $request->validate(['province_id' => ['required', 'integer', 'min:1']]);

        return response()->json(['data' => $this->rajaOngkir->cities((int) $filters['province_id'])]);
    }

    /** Daftar kecamatan dalam kota/kabupaten. */
    public function districts(Request $request): JsonResponse
    {
        $filters = $request->validate(['city_id' => ['required', 'integer', 'min:1']]);

        return response()->json(['data' => $this->rajaOngkir->districts((int) $filters['city_id'])]);
    }

    /** Hitung ongkos kirim untuk item keranjang ke kecamatan & ekspedisi terpilih. */
    public function cost(ShippingCostRequest $request, OrderService $orders): JsonResponse
    {
        if (! $this->rajaOngkir->isConfigured()) {
            throw new RajaOngkirException('Integrasi RajaOngkir belum aktif. Isi RAJAONGKIR_API_KEY dan RAJAONGKIR_ORIGIN_ID di backend/.env.', 503);
        }

        $quote = $orders->quote($request->validated('items'), false, $request->shippingContext());

        return response()->json(['data' => [
            'weight' => $quote['weight'],
            ...$quote['shipping'],
        ]]);
    }
}
