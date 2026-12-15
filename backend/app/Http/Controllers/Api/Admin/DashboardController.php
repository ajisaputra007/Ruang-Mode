<?php

namespace App\Http\Controllers\Api\Admin;

use App\Enums\PaymentStatus;
use App\Http\Controllers\Controller;
use App\Http\Resources\OrderResource;
use App\Http\Resources\ProductResource;
use App\Models\Category;
use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use App\Services\SalesReport;
use Illuminate\Http\JsonResponse;

class DashboardController extends Controller
{
    public function __invoke(): JsonResponse
    {
        $topCategories = Category::withCount('products')
            ->orderByDesc('products_count')
            ->limit(5)
            ->get(['id', 'name']);

        return response()->json(['data' => [
            'stats' => [
                'total_products' => Product::count(),
                'total_orders' => Order::count(),
                'total_revenue' => (int) Order::where('payment_status', PaymentStatus::Paid)->sum('total'),
                'total_customers' => User::customers()->count(),
            ],
            'recent_orders' => OrderResource::collection(Order::with('user')->latest()->limit(5)->get()),
            'top_categories' => $topCategories->map(fn (Category $c) => [
                'id' => $c->id,
                'name' => $c->name,
                'products_count' => $c->products_count,
            ]),
            'low_stock_products' => ProductResource::collection(SalesReport::lowStockProducts(5)),
        ]]);
    }
}
