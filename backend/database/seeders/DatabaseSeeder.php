<?php

namespace Database\Seeders;

use App\Enums\OrderStatus;
use App\Enums\PaymentMethod;
use App\Enums\PaymentStatus;
use App\Enums\UserRole;
use App\Models\Category;
use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use Illuminate\Database\Seeder;
use Illuminate\Support\Collection;
use Illuminate\Support\Str;

class DatabaseSeeder extends Seeder
{
    public function run(): void
    {
        $this->user('Admin Ruang Mode', 'admin@fashionstore.id', '081111111111', 'Jl. Admin No. 1, Jakarta', UserRole::Admin);
        $this->user('Super Admin', 'superadmin@ruangmode.id', '081200000001', 'Kantor Ruang Mode, Jakarta', UserRole::Admin, 'SuperAdmin123');
        $this->user('Pembeli Ruang Mode', 'pembeli@ruangmode.id', '081200000002', 'Jl. Kenanga No. 7, Bandung', UserRole::Customer, 'Pembeli123');

        $customers = collect([
            ['Rina Wijaya', 'rina@email.com', '081234567890', 'Jl. Sudirman No. 15, Jakarta'],
            ['Ahmad Fauzi', 'ahmad@email.com', '082345678901', 'Jl. Gatot Subroto No. 8, Bandung'],
            ['Siti Nurhaliza', 'siti@email.com', '083456789012', 'Jl. Diponegoro No. 22, Surabaya'],
            ['Budi Santoso', 'budi@email.com', '084567890123', 'Jl. Ahmad Yani No. 5, Semarang'],
            ['Dewi Lestari', 'dewi@email.com', '085678901234', 'Jl. Malioboro No. 30, Yogyakarta'],
            ['Raka Pratama', 'raka@email.com', '086789012345', 'Jl. Merdeka No. 12, Medan'],
        ])->map(fn ($c) => $this->user(...$c));

        $categories = collect([
            ['Baju Wanita', 'Koleksi baju wanita terbaru', 'baju-wanita.jpg'],
            ['Baju Pria', 'Koleksi baju pria modern', 'baju-pria.jpg'],
            ['Dress', 'Dress elegan untuk segala acara', 'dress.jpg'],
            ['Jaket & Outer', 'Jaket dan outerwear trendy', 'jaket-outer.jpg'],
            ['Aksesoris', 'Aksesoris fashion pelengkap', 'aksesoris.jpg'],
        ])->map(function ($c) {
            $category = new Category(['name' => $c[0], 'description' => $c[1], 'is_active' => true]);
            $category->image = 'images/categories/'.$c[2];
            $category->save();

            return $category;
        });

        // [kategori, nama, sku, harga, harga diskon, stok, berat(gram), ukuran, warna, bahan, unggulan]
        $products = collect([
            [0, 'Blouse Floral Premium', 'BW-001', 285000, 228000, 25, 300, ['S', 'M', 'L'], ['Floral Pink'], 'Katun Premium', true],
            [0, 'Kemeja Wanita Casual', 'BW-002', 195000, null, 40, 250, ['S', 'M', 'L', 'XL'], ['Putih'], 'Katun', false],
            [0, 'Rok Plisket Premium', 'BW-003', 175000, null, 4, 350, ['S', 'M', 'L'], ['Navy'], 'Polyester', false],
            [0, 'Atasan Crop Knit', 'BW-004', 155000, null, 30, 200, ['M', 'L'], ['Coklat'], 'Knit', false],
            [1, 'Kemeja Batik Pria', 'BP-001', 350000, null, 5, 300, ['M', 'L', 'XL'], ['Coklat Batik'], 'Katun Sutra', true],
            [1, 'Kaos Polos Premium', 'BP-002', 125000, null, 80, 200, ['S', 'M', 'L', 'XL'], ['Hitam', 'Putih', 'Abu'], 'Cotton Combed 30s', false],
            [1, 'Kemeja Lengan Pendek', 'BP-003', 225000, null, 35, 250, ['M', 'L', 'XL'], ['Biru Muda'], 'Katun Linen', false],
            [2, 'Dress Casual Wanita', 'DR-001', 425000, null, 2, 400, ['S', 'M'], ['Merah Maroon'], 'Chiffon', true],
            [2, 'Maxi Dress Elegant', 'DR-002', 520000, 450000, 15, 450, ['S', 'M', 'L'], ['Hijau Sage'], 'Satin', false],
            [3, 'Jaket Denim Classic', 'JO-001', 520000, null, 18, 900, ['M', 'L', 'XL'], ['Biru Denim'], 'Denim', true],
            [3, 'Cardigan Rajut', 'JO-002', 275000, null, 22, 500, ['M', 'L'], ['Krem'], 'Rajut', false],
            [4, 'Scarf Sutra Premium', 'AK-001', 165000, null, 50, 150, null, ['Motif Abstrak'], 'Sutra', false],
            [4, 'Topi Bucket Hat', 'AK-002', 95000, null, 60, 150, null, ['Khaki'], 'Katun', false],
        ])->map(function ($p) use ($categories) {
            $product = new Product([
                'category_id' => $categories[$p[0]]->id, 'name' => $p[1], 'sku' => $p[2],
                'price' => $p[3], 'sale_price' => $p[4], 'stock' => $p[5], 'weight' => $p[6],
                'sizes' => $p[7], 'colors' => $p[8], 'material' => $p[9], 'is_active' => true,
                'is_featured' => $p[10],
            ]);
            $product->image = 'images/products/'.Str::slug($p[1]).'.jpg';
            $product->save();

            return $product;
        });

        // [pelanggan, [[produk, qty]], metode, status, status bayar, berapa hari lalu]
        $orders = [
            [0, [[0, 2]], PaymentMethod::Transfer, OrderStatus::Completed, PaymentStatus::Paid, 14],
            [1, [[4, 1], [5, 2]], PaymentMethod::EWallet, OrderStatus::Processing, PaymentStatus::Paid, 2],
            [2, [[7, 1]], PaymentMethod::Transfer, OrderStatus::Shipped, PaymentStatus::Paid, 4],
            [3, [[9, 1]], PaymentMethod::Cod, OrderStatus::Completed, PaymentStatus::Paid, 9],
            [4, [[2, 3]], PaymentMethod::Cod, OrderStatus::Pending, PaymentStatus::Unpaid, 0],
            [5, [[8, 1], [11, 2]], PaymentMethod::EWallet, OrderStatus::Completed, PaymentStatus::Paid, 6],
            [0, [[3, 1]], PaymentMethod::Transfer, OrderStatus::Completed, PaymentStatus::Paid, 0],
            [2, [[6, 2]], PaymentMethod::Cod, OrderStatus::Cancelled, PaymentStatus::Unpaid, 3],
        ];

        foreach ($orders as $i => [$customer, $items, $method, $status, $paymentStatus, $daysAgo]) {
            $this->order($i + 1, $customers[$customer], $products, $items, $method, $status, $paymentStatus, $daysAgo);
        }
    }

    private function user(string $name, string $email, string $phone, string $address, UserRole $role = UserRole::Customer, string $password = 'password'): User
    {
        $user = new User(compact('name', 'email', 'phone', 'address', 'password'));
        $user->role = $role;
        $user->save();

        return $user;
    }

    /** Pesanan contoh (riwayat): stok awal di atas sudah merupakan stok setelah penjualan ini. */
    private function order(int $number, User $customer, Collection $products, array $items, PaymentMethod $method, OrderStatus $status, PaymentStatus $paymentStatus, int $daysAgo): void
    {
        $lines = collect($items)->map(function ($item) use ($products) {
            /** @var Product $product */
            $product = $products[$item[0]];

            return [
                'product_id' => $product->id,
                'product_name' => $product->name,
                'price' => $product->effectivePrice(),
                'quantity' => $item[1],
                'subtotal' => $product->effectivePrice() * $item[1],
                'size' => $product->sizeOptions()[0] ?? null,
                'color' => $product->colorOptions()[0] ?? null,
            ];
        });

        $date = now()->subDays($daysAgo)->setTime(rand(8, 20), rand(0, 59));
        $subtotal = $lines->sum('subtotal');
        $shipping = (int) config('shop.shipping_cost');

        $order = new Order([
            'user_id' => $customer->id,
            'subtotal' => $subtotal,
            'shipping_cost' => $shipping,
            'discount' => 0,
            'total' => $subtotal + $shipping,
            'status' => $status,
            'payment_method' => $method,
            'payment_status' => $paymentStatus,
            'payment_reference' => $method->referencePrefix()
                ? $method->referencePrefix().'-'.$date->format('Ymd').'-'.str_pad((string) $number, 8, '0', STR_PAD_LEFT)
                : null,
            'shipping_address' => $customer->address,
        ]);
        $order->order_number = 'ORD-'.$date->format('Ymd').'-'.str_pad((string) $number, 6, '0', STR_PAD_LEFT);
        $order->created_at = $date;
        $order->updated_at = $date;
        $order->save();

        $order->items()->createMany($lines->all());
    }
}
