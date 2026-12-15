<?php

namespace Tests\Feature;

use App\Enums\OrderStatus;
use App\Enums\PaymentStatus;
use App\Exceptions\BusinessRuleViolation;
use App\Services\OrderService;
use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Laravel\Sanctum\Sanctum;
use Tests\TestCase;

class AdminOrderTest extends TestCase
{
    use RefreshDatabase;

    private Product $product;

    protected function setUp(): void
    {
        parent::setUp();
        Sanctum::actingAs(User::factory()->admin()->create());
        $this->product = Product::factory()->create(['stock' => 10]);
    }

    private function manualOrder(string $method = 'cod'): Order
    {
        $id = $this->postJson('/api/v1/admin/orders', [
            'user_id' => User::factory()->create()->id,
            'payment_method' => $method,
            'items' => [['product_id' => $this->product->id, 'quantity' => 4, 'size' => 'S', 'color' => 'Hitam']],
        ])->assertCreated()->json('data.id');

        return Order::findOrFail($id);
    }

    private function setStatus(Order $order, string $status)
    {
        return $this->patchJson("/api/v1/admin/orders/{$order->id}/status", ['status' => $status]);
    }

    public function test_cancel_restores_stock_once_and_is_final(): void
    {
        $order = $this->manualOrder();
        $this->assertSame(6, $this->product->fresh()->stock);

        $this->setStatus($order, 'cancelled')->assertOk()->assertJsonPath('data.allowed_statuses', []);
        $this->assertSame(10, $this->product->fresh()->stock);

        $this->setStatus($order, 'processing')->assertConflict();
        $this->assertSame(10, $this->product->fresh()->stock);
    }

    public function test_stale_order_cannot_restore_stock_twice(): void
    {
        $stale = $this->manualOrder();
        $this->setStatus($stale, 'cancelled')->assertOk();

        try {
            app(OrderService::class)->changeStatus($stale, OrderStatus::Cancelled);
            $this->fail('Pembatalan kedua harus ditolak.');
        } catch (BusinessRuleViolation) {
            $this->assertSame(10, $this->product->fresh()->stock);
        }
    }

    public function test_stale_order_cannot_accept_payment_after_cancellation(): void
    {
        $stale = $this->manualOrder();
        $this->setStatus($stale, 'cancelled')->assertOk();

        $this->expectException(BusinessRuleViolation::class);
        app(OrderService::class)->changePaymentStatus($stale, PaymentStatus::Paid);
    }

    public function test_status_cannot_skip_steps(): void
    {
        $this->setStatus($this->manualOrder(), 'completed')->assertConflict();
    }

    public function test_completing_cod_order_marks_it_paid(): void
    {
        $order = $this->manualOrder('cod');
        foreach (['processing', 'shipped', 'completed'] as $status) {
            $this->setStatus($order, $status)->assertOk();
        }

        $this->assertSame('paid', $order->fresh()->payment_status->value);
    }

    public function test_unpaid_transfer_order_cannot_be_completed(): void
    {
        $order = $this->manualOrder('transfer');
        $this->setStatus($order, 'processing')->assertOk();
        $this->setStatus($order, 'shipped')->assertOk();

        $this->setStatus($order, 'completed')->assertConflict();
    }

    public function test_refund_only_allowed_for_cancelled_orders(): void
    {
        $order = $this->manualOrder('transfer');
        $pay = fn (string $status) => $this->patchJson("/api/v1/admin/orders/{$order->id}/payment", ['payment_status' => $status]);

        $pay('paid')->assertOk();
        $pay('refunded')->assertConflict();

        $this->setStatus($order, 'cancelled')
            ->assertOk()
            ->assertJsonPath('data.allowed_payment_statuses.0.value', 'refunded');
        $pay('refunded')->assertOk();
    }

    public function test_cancelled_unpaid_order_offers_no_payment_actions(): void
    {
        $order = $this->manualOrder('cod');

        $this->setStatus($order, 'cancelled')->assertJsonPath('data.allowed_payment_statuses', []);
        $this->patchJson("/api/v1/admin/orders/{$order->id}/payment", ['payment_status' => 'paid'])->assertConflict();
    }

    public function test_only_cancelled_orders_can_be_deleted(): void
    {
        $order = $this->manualOrder();
        $this->deleteJson("/api/v1/admin/orders/{$order->id}")->assertConflict();

        $this->setStatus($order, 'cancelled');
        $this->deleteJson("/api/v1/admin/orders/{$order->id}")->assertNoContent();
        $this->assertSame(10, $this->product->fresh()->stock);
    }

    public function test_discount_cannot_exceed_order_value(): void
    {
        $this->postJson('/api/v1/admin/orders', [
            'user_id' => User::factory()->create()->id,
            'payment_method' => 'cod',
            'discount' => 999999999,
            'items' => [['product_id' => $this->product->id, 'quantity' => 1, 'size' => 'S', 'color' => 'Hitam']],
        ])->assertUnprocessable()->assertJsonValidationErrors('discount');

        $this->assertSame(10, $this->product->fresh()->stock);
    }

    public function test_manual_order_requires_customer_account(): void
    {
        $this->postJson('/api/v1/admin/orders', [
            'user_id' => User::factory()->admin()->create()->id,
            'payment_method' => 'cod',
            'items' => [['product_id' => $this->product->id, 'quantity' => 1]],
        ])->assertUnprocessable()->assertJsonValidationErrors('user_id');
    }
}
