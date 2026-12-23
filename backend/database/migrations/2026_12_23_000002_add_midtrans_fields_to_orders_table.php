<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Kolom pembayaran Midtrans pada pesanan + izin metode pembayaran "midtrans".
     */
    public function up(): void
    {
        Schema::table('orders', function (Blueprint $table) {
            $table->string('midtrans_order_id', 50)->nullable()->after('payment_reference');
            $table->string('midtrans_snap_token')->nullable()->after('midtrans_order_id');
            $table->text('midtrans_redirect_url')->nullable()->after('midtrans_snap_token');
            $table->string('midtrans_transaction_id')->nullable()->after('midtrans_redirect_url');
            $table->string('midtrans_payment_type', 50)->nullable()->after('midtrans_transaction_id');
            $table->string('midtrans_transaction_status', 50)->nullable()->after('midtrans_payment_type');
            $table->timestamp('paid_at')->nullable()->after('midtrans_transaction_status');
        });

        Schema::table('orders', function (Blueprint $table) {
            $table->unique('midtrans_order_id');
        });

        if (DB::getDriverName() === 'pgsql') {
            DB::statement('ALTER TABLE orders DROP CONSTRAINT IF EXISTS orders_payment_method_check');
            DB::statement("ALTER TABLE orders ADD CONSTRAINT orders_payment_method_check CHECK (payment_method IN ('transfer', 'cod', 'e-wallet', 'midtrans'))");
        } else {
            Schema::table('orders', function (Blueprint $table) {
                $table->enum('payment_method', ['transfer', 'cod', 'e-wallet', 'midtrans'])->default('transfer')->change();
            });
        }
    }

    public function down(): void
    {
        DB::table('orders')->where('payment_method', 'midtrans')->update(['payment_method' => 'transfer']);

        if (DB::getDriverName() === 'pgsql') {
            DB::statement('ALTER TABLE orders DROP CONSTRAINT IF EXISTS orders_payment_method_check');
            DB::statement("ALTER TABLE orders ADD CONSTRAINT orders_payment_method_check CHECK (payment_method IN ('transfer', 'cod', 'e-wallet'))");
        } else {
            Schema::table('orders', function (Blueprint $table) {
                $table->enum('payment_method', ['transfer', 'cod', 'e-wallet'])->default('transfer')->change();
            });
        }

        Schema::table('orders', function (Blueprint $table) {
            $table->dropUnique(['midtrans_order_id']);
            $table->dropColumn([
                'midtrans_order_id',
                'midtrans_snap_token',
                'midtrans_redirect_url',
                'midtrans_transaction_id',
                'midtrans_payment_type',
                'midtrans_transaction_status',
                'paid_at',
            ]);
        });
    }
};
