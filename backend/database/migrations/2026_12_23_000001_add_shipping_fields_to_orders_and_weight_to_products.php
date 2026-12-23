<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Berat produk (gram) untuk perhitungan ongkir RajaOngkir, dan
     * detail layanan pengiriman yang dipilih pada pesanan.
     */
    public function up(): void
    {
        Schema::table('products', function (Blueprint $table) {
            $table->unsignedInteger('weight')->default(500)->after('stock'); // Berat dalam gram
        });

        if (DB::getDriverName() === 'pgsql') {
            DB::statement('ALTER TABLE products ADD CONSTRAINT products_weight_check CHECK (weight >= 1)');
        }

        Schema::table('orders', function (Blueprint $table) {
            $table->string('shipping_destination_id', 50)->nullable()->after('shipping_address');
            $table->string('shipping_destination_label')->nullable()->after('shipping_destination_id');
            $table->string('shipping_courier', 30)->nullable()->after('shipping_destination_label');
            $table->string('shipping_service', 50)->nullable()->after('shipping_courier');
            $table->string('shipping_etd', 50)->nullable()->after('shipping_service');
            $table->unsignedInteger('shipping_weight')->nullable()->after('shipping_etd');
        });
    }

    public function down(): void
    {
        Schema::table('orders', function (Blueprint $table) {
            $table->dropColumn([
                'shipping_destination_id',
                'shipping_destination_label',
                'shipping_courier',
                'shipping_service',
                'shipping_etd',
                'shipping_weight',
            ]);
        });

        if (DB::getDriverName() === 'pgsql') {
            DB::statement('ALTER TABLE products DROP CONSTRAINT IF EXISTS products_weight_check');
        }

        Schema::table('products', function (Blueprint $table) {
            $table->dropColumn('weight');
        });
    }
};
