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
use Illuminate\Support\Str;
use Illuminate\Validation\ValidationException;

class OrderService
{
    /**
     * Hitung ulang keranjang dari data produk terkini (harga, stok, varian).
     * Setiap baris membawa `error` bila item tidak bisa dipesan.
     *
     * @param  list<array{product_id: int, quantity: int, size?: ?string, color?: ?string}>  $items
     * @return array{lines: list<array<string, mixed>>, subtotal: int, shipping_cost: int, total: int, valid: bool}
     */
    public function quote(array $items, bool $lockProducts = false): array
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
        $shipping = $hasOrderableItem ? (int) config('shop.shipping_cost') : 0;

        return [
            'lines' => $lines,
            'subtotal' => $subtotal,
            'shipping_cost' => $shipping,
            'total' => $subtotal + $shipping,
            'valid' => $lines !== [] && collect($lines)->every(fn ($line) => $line['error'] === null),
        ];
    }

    /**
     * Checkout pelanggan. Pembayaran online disimulasikan langsung lunas.
     *
     * @param  array{items: list<array>, shipping_address: string, payment_method: string, notes?: ?string}  $data
     */
    public function checkout(User $customer, array $data): Order
    {
        $method = PaymentMethod::from($data['payment_method']);

        return $this->create($customer, $data['items'], [
            'shipping_address' => $data['shipping_address'],
            'notes' => $data['notes'] ?? null,
            'payment_method' => $method,
            'shipping_cost' => (int) config('shop.shipping_cost'),
            'discount' => 0,
            'status' => $method->isOnline() ? OrderStatus::Processing : OrderStatus::Pending,
            'payment_status' => $method->isOnline() ? PaymentStatus::Paid : PaymentStatus::Unpaid,
            'payment_reference' => $this->paymentReference($method),
        ]);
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
     */
    private function create(User $customer, array $items, array $attributes): Order
    {
        return DB::transaction(function () use ($customer, $items, $attributes) {
            $quote = $this->quote($items, lockProducts: true);
            $this->ensureOrderable($quote);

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

    private function restoreStock(Order $order): void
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

    private function paymentReference(PaymentMethod $method): ?string
    {
        $prefix = $method->referencePrefix();

        return $prefix ? $prefix.'-'.now()->format('Ymd').'-'.Str::upper(Str::random(8)) : null;
    }
}
