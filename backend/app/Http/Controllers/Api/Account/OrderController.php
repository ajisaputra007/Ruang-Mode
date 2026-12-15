<?php

namespace App\Http\Controllers\Api\Account;

use App\Http\Controllers\Controller;
use App\Http\Requests\Account\CheckoutRequest;
use App\Http\Resources\OrderResource;
use App\Services\OrderService;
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

    public function store(CheckoutRequest $request, OrderService $orders): JsonResponse
    {
        $order = $orders->checkout($request->user(), $request->validated());

        return (new OrderResource($order))->response()->setStatusCode(201);
    }
}
