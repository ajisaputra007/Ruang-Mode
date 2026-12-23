<?php

namespace App\Services;

use App\Enums\OrderStatus;
use App\Enums\PaymentMethod;
use App\Enums\PaymentStatus;
use App\Exceptions\BusinessRuleViolation;
use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use Illuminate\Support\Facades\DB;
use Illuminate\Validation\ValidationException;

class OrderService
{
    public function __construct(private readonly RajaOngkirService $rajaOngkir) {}

    /**
     * Hitung ulang keranjang dari data produk terkini (harga, stok, varian, berat)
     * dan ongkos kirim (RajaOngkir bila aktif, atau ongkir flat).
     * Setiap baris membawa `error` bila item tidak bisa dipesan.
     *
     * @param  list<array{product_id: int, quantity: int, size?: ?string, color?: ?string}>  $items
     * @param  array{destination_id?: ?int, destination_label?: ?string, courier?: ?string, shipping_service?: ?string}  $shipping
     * @return array{lines: list<array<string, mixed>>, subtotal: int, weight: int, shipping_cost: int, total: int, valid: bool, shipping: array<string, mixed>}
     */
    public function quote(array $items, bool $lockProducts = false, array $shipping = []): array
    {
        $products = Product::query()
            ->with('category')
            ->whereIn('id', array_column($items, 'product_id'))
            ->orderBy('id')
            ->when($lockProducts, fn ($query) => $query->lockForUpdate())
            ->get()
            ->keyBy('id');

        $reserved = [];
        $lines = [];

        foreach ($items as $item) {
            $product = $products->get($item['product_id']);
            $quantity = (int) $item['quantity'];
            $line = [
                'product' => $product,
                'product_id' => (int) $item['product_id'],
                'quantity' => $quantity,
                'size' => $this->normalizeOption($item['size'] ?? null),
                'color' => $this->normalizeOption($item['color'] ?? null),
                'price' => $product?->effectivePrice() ?? 0,
                'error' => null,
            ];

            if (! $product || ! $product->is_active || ! $product->category?->is_active) {
                $line['error'] = 'Produk sudah tidak tersedia.';
            } elseif ($error = $this->variantError($product, $line['size'], $line['color'])) {
                $line['error'] = $error;
            } else {
                // Varian berbeda dari produk yang sama tetap memakai satu stok.
                $reserved[$product->id] = ($reserved[$product->id] ?? 0) + $quantity;

                if ($reserved[$product->id] > $product->stock) {
                    $line['error'] = $product->stock > 0
                        ? "Stok tersisa {$product->stock}."
                        : 'Stok habis.';
                }
            }

            $line['subtotal'] = $line['error'] ? 0 : $line['price'] * $quantity;
            $lines[] = $line;
        }

        $subtotal = array_sum(array_column($lines, 'subtotal'));
        $hasOrderableItem = in_array(null, array_column($lines, 'error'), true);

        $weight = 0;
        foreach ($lines as $line) {
            if ($line['product'] && $line['error'] === null) {
                $weight += max(1, (int) ($line['product']->weight ?? 500)) * $line['quantity'];
            }
        }

        $resolved = $this->resolveShipping($hasOrderableItem, $weight, $shipping);

        return [
            'lines' => $lines,
            'subtotal' => $subtotal,
            'weight' => $weight,
            'shipping_cost' => $resolved['cost'],
            'total' => $subtotal + $resolved['cost'],
            'valid' => $lines !== [] && collect($lines)->every(fn ($line) => $line['error'] === null),
            'shipping' => $resolved['shipping'],
        ];
    }

    /**
     * Tentukan ongkir dari RajaOngkir (bila aktif & tujuan/ekspedisi dipilih)
     * atau pakai tarif flat sebagai fallback.
     *
     * @param  array{destination_id?: ?int, destination_label?: ?string, courier?: ?string, shipping_service?: ?string}  $context
     * @return array{cost: int, shipping: array<string, mixed>}
     */
    private function resolveShipping(bool $hasOrderableItem, int $weight, array $context): array
    {
        $enabled = $this->rajaOngkir->isConfigured();
        $destinationId = $context['destination_id'] ?? null;
        $destinationLabel = $this->normalizeOption($context['destination_label'] ?? null);
        $courier = $this->normalizeOption($context['courier'] ?? null);
        $requestedService = $this->normalizeOption($context['shipping_service'] ?? null);

        $shipping = [
            'configured' => $enabled,
            'source' => $enabled ? 'pending' : 'flat',
            'origin' => $enabled
                ? ['id' => (int) $this->rajaOngkir->originId(), 'label' => $this->rajaOngkir->originLabel()]
                : null,
            'destination' => $destinationId
                ? ['id' => (int) $destinationId, 'label' => $destinationLabel]
                : null,
            'courier' => $courier,
            'weight' => $weight,
            'options' => [],
            'selected' => null,
            'message' => null,
        ];

        if (! $enabled) {
            $cost = $hasOrderableItem ? (int) config('shop.shipping_cost') : 0;
            $shipping['message'] = 'Integrasi RajaOngkir belum aktif; menggunakan ongkos kirim flat.';

            return ['cost' => $cost, 'shipping' => $shipping];
        }

        if (! $hasOrderableItem) {
            $shipping['message'] = 'Belum ada item yang dapat dikirim.';

            return ['cost' => 0, 'shipping' => $shipping];
        }

        if (! $destinationId || ! $courier) {
            $shipping['message'] = 'Pilih tujuan pengiriman dan ekspedisi untuk menghitung ongkos kirim.';

            return ['cost' => 0, 'shipping' => $shipping];
        }

        $options = $this->rajaOngkir->cost((int) $destinationId, $weight, $courier);
        $shipping['source'] = 'rajaongkir';
        $shipping['options'] = $options;

        if ($options === []) {
            $shipping['message'] = 'Tidak ada layanan pengiriman yang tersedia untuk tujuan tersebut.';

            return ['cost' => 0, 'shipping' => $shipping];
        }

        $selected = collect($options)->first(
            fn (array $option) => $requestedService !== null && strcasecmp($option['service'], $requestedService) === 0
        ) ?? collect($options)->sortBy('cost')->first();

        $shipping['selected'] = $selected;

        return ['cost' => (int) $selected['cost'], 'shipping' => $shipping];
    }

    /**
     * Checkout pelanggan. Semua pesanan mulai dari Menunggu / Belum Bayar;
     * Midtrans Snap dibuat oleh PaymentService setelah pesanan tersimpan.
     *
     * @param  array{items: list<array>, shipping_address: string, payment_method: string, notes?: ?string}  $data
     */
    public function checkout(User $customer, array $data): Order
    {
        $method = PaymentMethod::from($data['payment_method']);

        $shipping = [
            'destination_id' => $data['destination_id'] ?? null,
            'destination_label' => $data['destination_label'] ?? null,
            'courier' => $data['courier'] ?? null,
            'shipping_service' => $data['shipping_service'] ?? null,
        ];

        return $this->create($customer, $data['items'], [
            'shipping_address' => $data['shipping_address'],
            'notes' => $data['notes'] ?? null,
            'payment_method' => $method,
            'discount' => 0,
            'status' => OrderStatus::Pending,
            'payment_status' => PaymentStatus::Unpaid,
            'payment_reference' => null,
        ], $shipping, quotedShipping: true);
    }

    /** Batalkan pesanan baru yang gagal mendapat token Midtrans: kembalikan stok lalu hapus. */
    public function discardUnpaid(Order $order): void
    {
        DB::transaction(function () use ($order) {
            $locked = Order::lockForUpdate()->find($order->id);
            if (! $locked || $locked->payment_status !== PaymentStatus::Unpaid) {
                return;
            }

            $this->restoreStock($locked);
            $locked->delete();
        });
    }

    /**
     * Pesanan manual oleh admin: selalu mulai sebagai Menunggu / Belum Bayar.
     *
     * @param  array{items: list<array>, payment_method: string, shipping_address?: ?string, notes?: ?string, shipping_cost?: ?int, discount?: ?int}  $data
     */
    public function createManual(User $customer, array $data): Order
    {
        return $this->create($customer, $data['items'], [
            'shipping_address' => $data['shipping_address'] ?? $customer->address,
            'notes' => $data['notes'] ?? null,
            'payment_method' => PaymentMethod::from($data['payment_method']),
            'shipping_cost' => (int) ($data['shipping_cost'] ?? 0),
            'discount' => (int) ($data['discount'] ?? 0),
            'status' => OrderStatus::Pending,
            'payment_status' => PaymentStatus::Unpaid,
            'payment_reference' => null,
        ]);
    }

    public function changeStatus(Order $order, OrderStatus $next): Order
    {
        return DB::transaction(function () use ($order, $next) {
            $order = Order::lockForUpdate()->findOrFail($order->id);
            if (! $order->status->canTransitionTo($next)) {
                throw new BusinessRuleViolation(
                    "Status \"{$order->status->label()}\" tidak dapat diubah menjadi \"{$next->label()}\"."
                );
            }

            if ($next === OrderStatus::Cancelled) {
                $this->restoreStock($order);
            }

            if ($next === OrderStatus::Completed && $order->payment_status !== PaymentStatus::Paid) {
                if ($order->payment_method !== PaymentMethod::Cod) {
                    throw new BusinessRuleViolation('Konfirmasi pembayaran sebelum menyelesaikan pesanan.');
                }
                // COD dibayar saat barang diterima.
                $order->payment_status = PaymentStatus::Paid;
            }

            $order->status = $next;
            $order->save();

            return $order;
        });
    }

    public function changePaymentStatus(Order $order, PaymentStatus $next): Order
    {
        return DB::transaction(function () use ($order, $next) {
            $order = Order::lockForUpdate()->findOrFail($order->id);
            if (! in_array($next, $order->allowedPaymentStatuses(), true)) {
                throw new BusinessRuleViolation(match (true) {
                    $next === PaymentStatus::Paid && $order->status === OrderStatus::Cancelled => 'Pesanan yang dibatalkan tidak dapat ditandai lunas.',
                    $next === PaymentStatus::Refunded && $order->status !== OrderStatus::Cancelled => 'Dana hanya dapat dikembalikan untuk pesanan yang dibatalkan.',
                    default => "Pembayaran \"{$order->payment_status->label()}\" tidak dapat diubah menjadi \"{$next->label()}\".",
                });
            }

            $order->update(['payment_status' => $next]);

            return $order;
        });
    }

    /** Hanya pesanan yang sudah dibatalkan (stoknya sudah kembali) yang boleh dihapus. */
    public function delete(Order $order): void
    {
        if ($order->status !== OrderStatus::Cancelled) {
            throw new BusinessRuleViolation('Batalkan pesanan terlebih dahulu sebelum menghapusnya.');
        }

        $order->delete();
    }

    /**
     * @param  list<array>  $items
     * @param  array<string, mixed>  $attributes
     * @param  array{destination_id?: ?int, destination_label?: ?string, courier?: ?string, shipping_service?: ?string}  $shipping
     */
    private function create(User $customer, array $items, array $attributes, array $shipping = [], bool $quotedShipping = false): Order
    {
        return DB::transaction(function () use ($customer, $items, $attributes, $shipping, $quotedShipping) {
            $quote = $this->quote($items, lockProducts: true, shipping: $shipping);
            $this->ensureOrderable($quote);

            if ($quotedShipping) {
                $this->ensureShippingReady($quote, $shipping);

                // Ongkir selalu dari hasil kalkulasi server, bukan angka dari klien.
                $attributes['shipping_cost'] = $quote['shipping_cost'];

                if ($quote['shipping']['source'] === 'rajaongkir') {
                    $selected = $quote['shipping']['selected'];
                    $attributes['shipping_destination_id'] = (string) $quote['shipping']['destination']['id'];
                    $attributes['shipping_destination_label'] = $quote['shipping']['destination']['label'];
                    $attributes['shipping_courier'] = $quote['shipping']['courier'];
                    $attributes['shipping_service'] = $selected['service'];
                    $attributes['shipping_etd'] = $selected['etd'];
                    $attributes['shipping_weight'] = $quote['weight'];
                }
            }

            $gross = $quote['subtotal'] + $attributes['shipping_cost'];
            if ($attributes['discount'] > $gross) {
                throw ValidationException::withMessages(['discount' => 'Diskon tidak boleh melebihi subtotal + ongkir.']);
            }

            $order = $customer->orders()->create([
                ...$attributes,
                'subtotal' => $quote['subtotal'],
                'total' => $gross - $attributes['discount'],
            ]);

            foreach ($quote['lines'] as $line) {
                $order->items()->create([
                    'product_id' => $line['product']->id,
                    'product_name' => $line['product']->name,
                    'price' => $line['price'],
                    'quantity' => $line['quantity'],
                    'subtotal' => $line['subtotal'],
                    'size' => $line['size'],
                    'color' => $line['color'],
                ]);

                $line['product']->decrement('stock', $line['quantity']);
            }

            return $order->load('items', 'user');
        });
    }

    private function ensureOrderable(array $quote): void
    {
        $errors = [];
        foreach ($quote['lines'] as $index => $line) {
            if ($line['error']) {
                $errors["items.{$index}"] = $line['error'];
            }
        }

        if ($errors) {
            throw ValidationException::withMessages($errors);
        }
    }

    /**
     * Saat RajaOngkir aktif, pastikan layanan yang dipilih klien benar-benar
     * tersedia dan ongkirnya sudah dihitung server.
     *
     * @param  array<string, mixed>  $quote
     * @param  array{destination_id?: ?int, destination_label?: ?string, courier?: ?string, shipping_service?: ?string}  $shipping
     */
    private function ensureShippingReady(array $quote, array $shipping): void
    {
        if (! $this->rajaOngkir->isConfigured()) {
            return;
        }

        $info = $quote['shipping'];
        if (($info['source'] ?? null) !== 'rajaongkir' || ! $info['selected']) {
            throw ValidationException::withMessages([
                'shipping_service' => $info['message'] ?? 'Ongkos kirim belum dapat dihitung.',
            ]);
        }

        $requested = $this->normalizeOption($shipping['shipping_service'] ?? null);
        if ($requested === null || strcasecmp($requested, (string) $info['selected']['service']) !== 0) {
            throw ValidationException::withMessages([
                'shipping_service' => 'Layanan pengiriman yang dipilih tidak tersedia untuk rute ini.',
            ]);
        }
    }

    /** Kembalikan stok produk dari pesanan yang dibatalkan/gagal dibayar. */
    public function restoreStock(Order $order): void
    {
        foreach ($order->items()->orderBy('product_id')->get() as $item) {
            Product::whereKey($item->product_id)->increment('stock', $item->quantity);
        }
    }

    private function variantError(Product $product, ?string $size, ?string $color): ?string
    {
        foreach (['ukuran' => [$product->sizeOptions(), $size], 'warna' => [$product->colorOptions(), $color]] as $label => [$options, $chosen]) {
            if ($options === [] && $chosen !== null) {
                return "Produk ini tidak memiliki pilihan {$label}.";
            }
            if ($options !== [] && ! in_array($chosen, $options, true)) {
                return "Pilih {$label} yang tersedia: ".implode(', ', $options).'.';
            }
        }

        return null;
    }

    private function normalizeOption(?string $value): ?string
    {
        $value = trim((string) $value);

        return $value === '' ? null : $value;
    }
}
