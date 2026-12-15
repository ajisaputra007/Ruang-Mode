<?php

namespace App\Http\Controllers\Api\Admin;

use App\Enums\UserRole;
use App\Exceptions\BusinessRuleViolation;
use App\Http\Controllers\Controller;
use App\Http\Requests\Admin\CustomerRequest;
use App\Http\Resources\UserResource;
use App\Models\User;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;
use Illuminate\Http\Response;

/** Route parameter {customer} hanya me-resolve user ber-role customer (lihat routes/api.php). */
class CustomerController extends Controller
{
    public function index(Request $request): AnonymousResourceCollection
    {
        $search = $request->string('search')->trim()->value();

        $customers = User::customers()
            ->withCount('orders')
            ->when($search, fn ($q) => $q->where(
                fn ($q) => $q->whereLike('name', "%{$search}%")
                    ->orWhereLike('email', "%{$search}%")
                    ->orWhereLike('phone', "%{$search}%")
            ))
            ->latest()
            ->orderBy('id')
            ->paginate(min(max($request->integer('per_page', 10), 1), 100))
            ->withQueryString();

        return UserResource::collection($customers);
    }

    public function store(CustomerRequest $request): JsonResponse
    {
        $customer = new User($request->validated());
        $customer->role = UserRole::Customer;
        $customer->save();

        return (new UserResource($customer->loadCount('orders')))->response()->setStatusCode(201);
    }

    public function show(User $customer): UserResource
    {
        return new UserResource($customer->loadCount('orders'));
    }

    public function update(CustomerRequest $request, User $customer): UserResource
    {
        $data = $request->validated();
        if (empty($data['password'])) {
            unset($data['password']);
        }

        $customer->update($data);

        return new UserResource($customer->loadCount('orders'));
    }

    public function destroy(User $customer): Response
    {
        if ($customer->orders()->exists()) {
            throw new BusinessRuleViolation('Pelanggan memiliki riwayat pesanan sehingga tidak dapat dihapus.');
        }

        $customer->tokens()->delete();
        $customer->delete();

        return response()->noContent();
    }
}
