<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Jalankan migration - Membuat tabel item pesanan
     */
    public function up(): void
    {
        Schema::create('order_items', function (Blueprint $table) {
            $table->id(); // Primary key
            $table->foreignId('order_id')->constrained()->onDelete('cascade'); // Relasi ke pesanan (induk)
            $table->foreignId('product_id')->constrained()->restrictOnDelete(); // Produk yang pernah dipesan tidak boleh dihapus (nonaktifkan saja)
            $table->string('product_name'); // Nama produk (snapshot untuk histori)
            $table->unsignedBigInteger('price'); // Harga per unit saat checkout (Rupiah)
            $table->unsignedInteger('quantity'); // Jumlah dibeli
            $table->unsignedBigInteger('subtotal'); // Subtotal (price * quantity)
            $table->string('size', 30)->nullable(); // Satu ukuran yang dipilih
            $table->string('color', 30)->nullable(); // Satu warna yang dipilih
            $table->timestamps(); // created_at & updated_at
        });

        if (DB::getDriverName() === 'pgsql') {
            DB::statement('ALTER TABLE order_items ADD CONSTRAINT order_items_amounts_check
                CHECK (price >= 0 AND quantity > 0 AND subtotal >= 0)');
        }
    }

    /**
     * Balikkan migration - Hapus tabel order_items
     */
    public function down(): void
    {
        Schema::dropIfExists('order_items');
    }
};
