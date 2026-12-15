<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Jalankan migration - Membuat tabel produk
     */
    public function up(): void
    {
        Schema::create('products', function (Blueprint $table) {
            $table->id(); // Primary key
            $table->foreignId('category_id')->constrained()->restrictOnDelete(); // Kategori berisi produk tidak boleh dihapus
            $table->string('name'); // Nama produk
            $table->string('slug')->unique(); // Slug untuk URL (unik)
            $table->text('description')->nullable(); // Deskripsi produk (opsional)
            $table->string('sku')->unique(); // Kode SKU (unik)
            $table->unsignedBigInteger('price'); // Harga normal (Rupiah utuh, tanpa sen)
            $table->unsignedBigInteger('sale_price')->nullable(); // Harga diskon (opsional)
            $table->unsignedInteger('stock')->default(0); // Jumlah stok (tidak boleh negatif)
            $table->json('sizes')->nullable(); // Pilihan ukuran, contoh: ["S","M","L"]
            $table->json('colors')->nullable(); // Pilihan warna, contoh: ["Hitam","Putih"]
            $table->string('material')->nullable(); // Bahan (contoh: Katun,Polyester) (opsional)
            $table->string('image')->nullable(); // URL gambar produk (opsional)
            $table->boolean('is_active')->default(true); // Status aktif (bisa dijual/tidak)
            $table->boolean('is_featured')->default(false); // Produk unggulan
            $table->timestamps(); // created_at & updated_at
        });

        // PostgreSQL mengabaikan "unsigned", jadi aturan nilai tidak negatif dijaga dengan CHECK.
        if (DB::getDriverName() === 'pgsql') {
            DB::statement('ALTER TABLE products ADD CONSTRAINT products_amounts_check
                CHECK (price >= 0 AND (sale_price IS NULL OR sale_price >= 0) AND stock >= 0)');
        }
    }

    /**
     * Balikkan migration - Hapus tabel produk
     */
    public function down(): void
    {
        Schema::dropIfExists('products');
    }
};
