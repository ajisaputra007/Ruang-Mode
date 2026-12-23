<?php

use App\Http\Controllers\Api\Account\OrderController as AccountOrderController;
use App\Http\Controllers\Api\Account\ProfileController;
use App\Http\Controllers\Api\Admin;
use App\Http\Controllers\Api\AuthController;
use App\Http\Controllers\Api\CartController;
use App\Http\Controllers\Api\CategoryController;
use App\Http\Controllers\Api\PaymentController;
use App\Http\Controllers\Api\ProductController;
use App\Http\Controllers\Api\ShippingController;
use App\Models\User;
use Illuminate\Support\Facades\Route;

// {customer} pada rute admin hanya boleh me-resolve user ber-role customer.
Route::bind('customer', fn (string $id) => User::customers()->findOrFail($id));

Route::prefix('v1')->group(function () {

    // ---------- Publik ----------
    Route::get('categories', [CategoryController::class, 'index']);
    Route::get('products', [ProductController::class, 'index']);
    Route::get('products/{slug}', [ProductController::class, 'show']);
    Route::post('cart/quote', [CartController::class, 'quote']);
    Route::get('shipping/meta', [ShippingController::class, 'meta']);
    Route::get('shipping/provinces', [ShippingController::class, 'provinces']);
    Route::get('shipping/cities', [ShippingController::class, 'cities']);
    Route::get('shipping/districts', [ShippingController::class, 'districts']);
    Route::post('shipping/cost', [ShippingController::class, 'cost']);
    Route::get('payments/midtrans/config', [PaymentController::class, 'config']);
    Route::post('payments/midtrans/notification', [PaymentController::class, 'notification']);

    Route::middleware('throttle:auth')->prefix('auth')->group(function () {
        Route::post('register', [AuthController::class, 'register']);
        Route::post('login', [AuthController::class, 'login']);
    });

    Route::middleware('auth:sanctum')->group(function () {

        // ---------- Semua user login ----------
        Route::get('auth/me', [AuthController::class, 'me']);
        Route::post('auth/logout', [AuthController::class, 'logout']);
        Route::put('account/profile', [ProfileController::class, 'update']);
        Route::put('account/password', [ProfileController::class, 'updatePassword']);

        // ---------- Pelanggan ----------
        Route::middleware('role:customer')->prefix('account')->group(function () {
            Route::get('orders', [AccountOrderController::class, 'index']);
            Route::post('orders', [AccountOrderController::class, 'store']);
            Route::get('orders/{order}', [AccountOrderController::class, 'show'])->whereNumber('order');
            Route::post('orders/{order}/payment', [AccountOrderController::class, 'payment'])->whereNumber('order');
            Route::post('orders/{order}/payment/sync', [AccountOrderController::class, 'syncPayment'])->whereNumber('order');
        });

        // ---------- Admin ----------
        Route::middleware('role:admin')->prefix('admin')->group(function () {
            Route::get('dashboard', Admin\DashboardController::class);

            Route::apiResource('categories', Admin\CategoryController::class);
            Route::apiResource('products', Admin\ProductController::class);
            Route::apiResource('customers', Admin\CustomerController::class);

            Route::apiResource('orders', Admin\OrderController::class)->except('update');
            Route::patch('orders/{order}/status', [Admin\OrderController::class, 'updateStatus']);
            Route::patch('orders/{order}/payment', [Admin\OrderController::class, 'updatePayment']);

            Route::get('reports', [Admin\ReportController::class, 'index']);
            Route::get('reports/export', [Admin\ReportController::class, 'export']);
        });
    });
});
