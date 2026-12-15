<?php

namespace App\Services;

use App\Enums\PaymentStatus;
use App\Enums\ReportPeriod;
use App\Models\Order;
use App\Models\OrderItem;
use App\Models\Product;
use Illuminate\Database\Eloquent\Builder;
use Illuminate\Support\Collection;

/**
 * Laporan penjualan per periode. Hanya pesanan berstatus pembayaran "paid"
 * yang dihitung sebagai pendapatan (pesanan refund otomatis tidak terhitung).
 */
class SalesReport
{
    public function __construct(public readonly ReportPeriod $period) {}

    /** @return array{total_revenue: int, total_orders: int, average_order_value: int} */
    public function summary(): array
    {
        $revenue = (int) $this->paidOrders()->sum('total');
        $count = $this->paidOrders()->count();

        return [
            'total_revenue' => $revenue,
            'total_orders' => $count,
            'average_order_value' => $count > 0 ? intdiv($revenue, $count) : 0,
        ];
    }

    public function topProducts(int $limit = 10): Collection
    {
        return $this->paidItems()
            ->selectRaw('order_items.product_id, MAX(order_items.product_name) AS product_name')
            ->selectRaw('SUM(order_items.quantity) AS total_qty, SUM(order_items.subtotal) AS total_revenue')
            ->groupBy('order_items.product_id')
            ->orderByDesc('total_qty')
            ->limit($limit)
            ->get()
            ->map(fn ($row) => [
                'product_id' => (int) $row->product_id,
                'product_name' => $row->product_name,
                'total_qty' => (int) $row->total_qty,
                'total_revenue' => (int) $row->total_revenue,
            ]);
    }

    public function topCategories(): Collection
    {
        return $this->paidItems()
            ->join('products', 'products.id', '=', 'order_items.product_id')
            ->join('categories', 'categories.id', '=', 'products.category_id')
            ->selectRaw('categories.id, categories.name')
            ->selectRaw('SUM(order_items.quantity) AS total_qty, SUM(order_items.subtotal) AS total_revenue')
            ->groupBy('categories.id', 'categories.name')
            ->orderByDesc('total_qty')
            ->get()
            ->map(fn ($row) => [
                'id' => (int) $row->id,
                'name' => $row->name,
                'total_qty' => (int) $row->total_qty,
                'total_revenue' => (int) $row->total_revenue,
            ]);
    }

    /** @return Collection<int, Order> */
    public function orders(?int $limit = null): Collection
    {
        return $this->paidOrders()->with('user')->latest()->limit($limit)->get();
    }

    /** @return Collection<int, Product> */
    public static function lowStockProducts(int $limit): Collection
    {
        return Product::with('category')
            ->where('is_active', true)
            ->where('stock', '<=', config('shop.low_stock_threshold'))
            ->orderBy('stock')
            ->limit($limit)
            ->get();
    }

    private function paidOrders(): Builder
    {
        return Order::query()
            ->where('payment_status', PaymentStatus::Paid)
            ->whereBetween('created_at', $this->period->range());
    }

    private function paidItems(): Builder
    {
        return OrderItem::query()
            ->join('orders', 'orders.id', '=', 'order_items.order_id')
            ->where('orders.payment_status', PaymentStatus::Paid)
            ->whereBetween('orders.created_at', $this->period->range());
    }
}
