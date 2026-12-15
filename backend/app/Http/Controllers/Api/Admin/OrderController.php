<?php

namespace App\Http\Controllers\Api\Admin;

use App\Enums\OrderStatus;
use App\Enums\PaymentStatus;
use App\Http\Controllers\Controller;
use App\Http\Requests\Admin\StoreOrderRequest;
use App\Http\Resources\OrderResource;
use App\Models\Order;
use App\Models\User;
use App\Services\OrderService;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;
use Illuminate\Http\Response;
use Illuminate\Validation\Rule;

class OrderController extends Controller
{
    public function __construct(private readonly OrderService $orders) {}

    public function index(Request $request): AnonymousResourceCollection
    {
        $filters = $request->validate([
            'search' => ['nullable', 'string', 'max:100'],
            'status' => ['nullable', Rule::enum(OrderStatus::class)],
            'payment_status' => ['nullable', Rule::enum(PaymentStatus::class)],
            'per_page' => ['nullable', 'integer', 'min:1', 'max:100'],
        ]);

        $orders = Order::with('user')
            ->withCount('items')
            ->when($filters['search'] ?? null, fn ($q, $search) => $q->where(
                fn ($q) => $q->whereLike('order_number', "%{$search}%")
                    ->orWhereHas('user', fn ($q) => $q->whereLike('name', "%{$search}%"))
            ))
            ->when($filters['status'] ?? null, fn ($q, $status) => $q->where('status', $status))
            ->when($filters['payment_status'] ?? null, fn ($q, $status) => $q->where('payment_status', $status))
            ->latest()
            ->orderByDesc('id')
            ->paginate($filters['per_page'] ?? 10)
            ->withQueryString();

        return OrderResource::collection($orders);
    }

    public function store(StoreOrderRequest $request): JsonResponse
    {
        $customer = User::findOrFail($request->validated('user_id'));
        $order = $this->orders->createManual($customer, $request->validated());

        return (new OrderResource($order))->response()->setStatusCode(201);
    }

    public function show(Order $order): OrderResource
    {
        return new OrderResource($order->load('items', 'user'));
    }

    public function updateStatus(Request $request, Order $order): OrderResource
    {
        $data = $request->validate(['status' => ['required', Rule::enum(OrderStatus::class)]]);
        $order = $this->orders->changeStatus($order, OrderStatus::from($data['status']));

        return new OrderResource($order->load('items', 'user'));
    }

    public function updatePayment(Request $request, Order $order): OrderResource
    {
        $data = $request->validate(['payment_status' => ['required', Rule::enum(PaymentStatus::class)]]);
        $order = $this->orders->changePaymentStatus($order, PaymentStatus::from($data['payment_status']));

        return new OrderResource($order->load('items', 'user'));
    }

    public function destroy(Order $order): Response
    {
        $this->orders->delete($order);

        return response()->noContent();
    }
}
