<?php

namespace App\Services;

use App\Exceptions\RajaOngkirException;
use Illuminate\Http\Client\ConnectionException;
use Illuminate\Http\Client\PendingRequest;
use Illuminate\Http\Client\Response;
use Illuminate\Support\Facades\Cache;
use Illuminate\Support\Facades\Http;
use Illuminate\Support\Facades\Log;

/**
 * Klien RajaOngkir API V2 (Komerce) — metode bertingkat (form base).
 *
 * - Wilayah : GET  {base_url}/destination/province
 *             GET  {base_url}/destination/city/{province_id}
 *             GET  {base_url}/destination/district/{city_id}
 * - Ongkir  : POST {base_url}/calculate/district/domestic-cost
 * Header autentikasi: key: RAJAONGKIR_API_KEY
 */
class RajaOngkirService
{
    private const COURIER_LABELS = [
        'jne' => 'JNE',
        'sicepat' => 'SiCepat',
        'jnt' => 'J&T Express',
        'tiki' => 'TIKI',
        'pos' => 'POS Indonesia',
        'anteraja' => 'AnterAja',
        'ninja' => 'Ninja Xpress',
        'lion' => 'Lion Parcel',
        'sap' => 'SAP Express',
        'ide' => 'IDExpress',
        'ncs' => 'NCS',
        'rex' => 'REX',
        'rpx' => 'RPX',
        'star' => 'Star Cargo',
        'wahana' => 'Wahana',
        'dse' => 'DSE',
    ];

    /** Integrasi aktif bila API key dan ID kecamatan gudang (origin) sudah diisi. */
    public function isConfigured(): bool
    {
        return $this->keyConfigured() && $this->originId() !== null;
    }

    public function keyConfigured(): bool
    {
        return trim((string) config('services.rajaongkir.key')) !== '';
    }

    /** ID kecamatan (district) lokasi gudang asal. */
    public function originId(): ?string
    {
        $origin = trim((string) config('services.rajaongkir.origin_id'));

        return $origin === '' ? null : $origin;
    }

    public function originLabel(): ?string
    {
        $label = trim((string) config('services.rajaongkir.origin_label'));

        return $label === '' ? null : $label;
    }

    /** @return list<string> */
    public function courierCodes(): array
    {
        $raw = (string) config('services.rajaongkir.couriers', 'jne:sicepat:jnt:tiki:pos:anteraja:ninja:lion');
        $codes = array_values(array_unique(array_filter(
            array_map(fn (string $code) => strtolower(trim($code)), explode(':', $raw)),
        )));

        return $codes === [] ? ['jne', 'sicepat', 'jnt', 'tiki', 'pos'] : $codes;
    }

    /** @return list<array{code: string, label: string}> */
    public function couriers(): array
    {
        return array_map(fn (string $code) => [
            'code' => $code,
            'label' => self::COURIER_LABELS[$code] ?? strtoupper($code),
        ], $this->courierCodes());
    }

    /** @return list<array{id: int, name: string}> */
    public function provinces(): array
    {
        return $this->regionList('/destination/province');
    }

    /** @return list<array{id: int, name: string}> */
    public function cities(int $provinceId): array
    {
        return $this->regionList('/destination/city/'.$provinceId);
    }

    /** @return list<array{id: int, name: string}> */
    public function districts(int $cityId): array
    {
        return $this->regionList('/destination/district/'.$cityId);
    }

    /**
     * Hitung ongkos kirim domestik berdasarkan ID kecamatan (district).
     * Hasil di-cache sebentar agar tidak memanggil API berulang saat keranjang dihitung ulang.
     *
     * @return list<array{code: string, name: string, service: string, description: string, cost: int, etd: ?string}>
     */
    public function cost(int $destinationDistrictId, int $weight, string $courier): array
    {
        if (! $this->isConfigured()) {
            throw new RajaOngkirException('Integrasi RajaOngkir belum aktif. Isi RAJAONGKIR_API_KEY dan RAJAONGKIR_ORIGIN_ID di backend/.env.', 503);
        }

        $origin = (string) $this->originId();
        $courier = strtolower($courier);
        $weight = max(1, $weight);
        $cacheKey = sprintf('rajaongkir:district-cost:%s:%d:%d:%s', $origin, $destinationDistrictId, $weight, $courier);
        $ttl = max(0, (int) config('services.rajaongkir.cache_ttl', 600));

        $callback = function () use ($origin, $destinationDistrictId, $weight, $courier) {
            $response = $this->send(fn (PendingRequest $http) => $http->asForm()->post(
                $this->baseUrl().'/calculate/district/domestic-cost',
                [
                    'origin' => $origin,
                    'destination' => (string) $destinationDistrictId,
                    'weight' => $weight,
                    'courier' => $courier,
                    'price' => 'lowest',
                ],
            ));

            $data = $this->decode($response);
            $rows = is_array($data['data'] ?? null) ? $data['data'] : [];

            return $this->normalizeCosts($rows, $courier);
        };

        return $ttl > 0 ? Cache::remember($cacheKey, $ttl, $callback) : $callback();
    }

    /**
     * @return list<array{id: int, name: string}>
     */
    private function regionList(string $path): array
    {
        if (! $this->keyConfigured()) {
            throw new RajaOngkirException('API key RajaOngkir belum dikonfigurasi. Isi RAJAONGKIR_API_KEY di backend/.env.', 503);
        }

        $response = $this->send(fn (PendingRequest $http) => $http->get($this->baseUrl().$path));
        $data = $this->decode($response);
        $rows = is_array($data['data'] ?? null) ? $data['data'] : [];

        $regions = [];
        foreach ($rows as $row) {
            if (is_array($row) && isset($row['id'], $row['name'])) {
                $regions[] = ['id' => (int) $row['id'], 'name' => trim((string) $row['name'])];
            }
        }

        usort($regions, fn (array $a, array $b) => strcasecmp($a['name'], $b['name']));

        return $regions;
    }

    private function baseUrl(): string
    {
        return rtrim((string) config('services.rajaongkir.base_url', 'https://rajaongkir.komerce.id/api/v1'), '/');
    }

    /**
     * @param  callable(PendingRequest): Response  $call
     */
    private function send(callable $call): Response
    {
        $http = Http::withHeaders(['key' => (string) config('services.rajaongkir.key')])
            ->acceptJson()
            ->timeout((int) config('services.rajaongkir.timeout', 15));

        try {
            return $call($http);
        } catch (ConnectionException $e) {
            Log::warning('RajaOngkir connection failed', ['error' => $e->getMessage()]);

            throw new RajaOngkirException('Tidak dapat terhubung ke layanan RajaOngkir. Coba lagi beberapa saat lagi.');
        }
    }

    /** @return array<string, mixed> */
    private function decode(Response $response): array
    {
        $json = $response->json();
        $message = is_array($json) ? ($json['meta']['message'] ?? $json['message'] ?? null) : null;

        if (! $response->successful()) {
            Log::warning('RajaOngkir responded with error', ['status' => $response->status(), 'message' => $message]);

            throw new RajaOngkirException(
                $message
                    ? 'Layanan RajaOngkir menolak permintaan: '.$message
                    : 'Layanan RajaOngkir sedang bermasalah (HTTP '.$response->status().').'
            );
        }

        if (! is_array($json)) {
            throw new RajaOngkirException('Respons RajaOngkir tidak valid.');
        }

        $metaCode = $json['meta']['code'] ?? null;
        if (($json['meta']['status'] ?? null) === false || (is_numeric($metaCode) && (int) $metaCode >= 400)) {
            throw new RajaOngkirException(
                $message
                    ? 'Layanan RajaOngkir menolak permintaan: '.$message
                    : 'Layanan RajaOngkir mengembalikan status gagal.'
            );
        }

        return $json;
    }

    /**
     * @param  list<mixed>  $rows
     * @return list<array{code: string, name: string, service: string, description: string, cost: int, etd: ?string}>
     */
    private function normalizeCosts(array $rows, string $courier): array
    {
        $options = [];

        foreach ($rows as $row) {
            if (! is_array($row)) {
                continue;
            }

            $name = (string) ($row['name'] ?? strtoupper($courier));
            $code = strtolower((string) ($row['code'] ?? $courier));

            // Sebagian respons lama membungkus layanan di dalam properti `costs`.
            if (isset($row['costs']) && is_array($row['costs'])) {
                foreach ($row['costs'] as $service) {
                    if (is_array($service)) {
                        $options[] = $this->normalizeCostRow($service, $code, $name);
                    }
                }
            } else {
                $options[] = $this->normalizeCostRow($row, $code, $name);
            }
        }

        $options = array_values(array_filter($options, fn (array $option) => $option['service'] !== ''));
        usort($options, fn (array $a, array $b) => [$a['cost'], $a['service']] <=> [$b['cost'], $b['service']]);

        return $options;
    }

    /**
     * @param  array<string, mixed>  $row
     * @return array{code: string, name: string, service: string, description: string, cost: int, etd: ?string}
     */
    private function normalizeCostRow(array $row, string $code, string $name): array
    {
        $etd = $row['etd'] ?? null;
        $etd = $etd === null ? null : trim((string) $etd);

        return [
            'code' => $code,
            'name' => $name,
            'service' => trim((string) ($row['service'] ?? '')),
            'description' => (string) ($row['description'] ?? ''),
            'cost' => max(0, (int) ($row['cost'] ?? 0)),
            'etd' => $etd === '' ? null : $etd,
        ];
    }
}
