# Ruang Mode — Toko Online Fashion

Aplikasi e-commerce fashion untuk Proyek Akhir **Web Programming III** (RTM 0688). Arsitekturnya memisahkan **backend** (Laravel 13, REST API) dan **frontend** (Vue 3 SPA); keduanya berkomunikasi lewat JSON. Database: **PostgreSQL**.

```
┌──────────────────────┐   HTTP + JSON    ┌──────────────────────────┐      ┌────────────┐
│  frontend/ (Vue 3)   │ ───────────────▶ │  backend/ (Laravel 13)   │ ───▶ │ PostgreSQL │
│  localhost:5173      │ ◀─────────────── │  localhost:8000/api/v1   │      └────────────┘
│  token di localStorage│  Bearer token   │  Sanctum, MVC + Service  │
└──────────────────────┘                  └──────────────────────────┘
```

## Daftar isi

- [Fitur](#fitur)
- [Struktur folder](#struktur-folder)
- [Menjalankan aplikasi](#menjalankan-aplikasi)
- [Kontrak REST API](#kontrak-rest-api)
- [Aturan bisnis](#aturan-bisnis)
- [Pengujian](#pengujian)
- [Akun demo](#akun-demo)

## Fitur

**Pelanggan**: beranda & katalog tanpa login (cari, filter kategori, urutkan harga), detail produk dengan pilihan ukuran/warna, keranjang di browser yang selalu dihitung ulang oleh server, checkout (transfer bank / e-wallet / COD), riwayat & detail pesanan dengan timeline status, edit profil, ganti password.

**Admin**: dashboard, CRUD kategori & produk (dengan unggah gambar), CRUD pelanggan, daftar pesanan dengan filter, buat pesanan manual, ubah status pesanan & pembayaran, laporan penjualan per periode + ekspor Excel.

## Struktur folder

```
Ruang-Mode/
├── backend/                     Laravel 13 — hanya REST API, tanpa view
│   ├── app/
│   │   ├── Enums/               OrderStatus, PaymentStatus, PaymentMethod, UserRole, ReportPeriod
│   │   │                        (label + aturan transisi status ada di sini)
│   │   ├── Exceptions/          BusinessRuleViolation → HTTP 409
│   │   ├── Exports/             SalesReportSpreadsheet (PhpSpreadsheet)
│   │   ├── Http/
│   │   │   ├── Controllers/Api/ Auth, katalog, keranjang, Account/*, Admin/*
│   │   │   ├── Middleware/      EnsureUserHasRole (role:admin / role:customer)
│   │   │   ├── Requests/        Validasi input (Form Request)
│   │   │   └── Resources/       Bentuk JSON keluaran (API Resource)
│   │   ├── Models/              Eloquent + Concerns (HasUniqueSlug, HasImage)
│   │   └── Services/            OrderService (checkout, stok, status), SalesReport
│   ├── database/                migrations, seeders, factories
│   ├── routes/api.php           Semua endpoint /api/v1
│   └── tests/Feature/           Tes API dan regresi transaksi
├── frontend/                    Vue 3 + Vue Router + Tailwind CSS 4 (Vite)
│   └── src/
│       ├── api/                 http.js (fetch + token + ApiError), index.js (daftar endpoint)
│       ├── stores/              auth, cart (localStorage), toast
│       ├── composables/         useAsync, useForm, useCartQuote, useQueryFilters
│       ├── components/          Komponen UI yang dipakai ulang
│       ├── layouts/             StoreLayout, AdminLayout
│       ├── views/               store/, account/, admin/
│       └── router.js            Rute + guard login/role
├── compose.yaml                 PostgreSQL 16 untuk pengembangan
└── docs/, *.drawio, *.pdf       Laporan, diagram, dan dokumen proyek
```

Lapisan backend: **Route → Middleware → Form Request (validasi) → Controller (tipis) → Service (aturan bisnis) → Model (Eloquent) → API Resource (JSON)**.

## Menjalankan aplikasi

### Prasyarat

- PHP **8.3–8.5** dengan ekstensi `pdo_pgsql` dan `zip`, Composer
- Node.js 20.19+ (seri 20) atau 22.12+ dan npm
- PostgreSQL 14+ (atau Docker/Podman untuk `compose.yaml`)

### 1. Database

```bash
docker compose up -d          # PostgreSQL di localhost:55432 (db/user: ruang_mode, password: secret)
```

Port host sengaja **55432** (bukan 5432) agar tidak bentrok dengan PostgreSQL lain yang sudah berjalan. Bila memakai PostgreSQL yang terpasang langsung, buat database dan user lalu sesuaikan `DB_*` di `backend/.env`.

### 2. Backend (http://localhost:8000)

```bash
cd backend
composer install
cp .env.example .env
php artisan key:generate
php artisan migrate --seed    # skema + data demo
php artisan storage:link      # agar gambar hasil upload bisa diakses
php artisan serve
```

> Database lama (SQLite/MySQL versi Blade) tidak kompatibel karena foreign key diubah. Pilih database kosong dan jalankan `php artisan migrate --seed`.

### 3. Frontend (http://localhost:5173)

```bash
cd frontend
npm ci
cp .env.example .env          # VITE_API_URL=http://localhost:8000/api/v1
npm run dev
```

Untuk produksi: `npm run build`, lalu sajikan `frontend/dist/` sebagai situs statis dengan fallback ke `index.html` (SPA). Isi `FRONTEND_URL` di `backend/.env` dengan origin frontend agar lolos CORS.

### Variabel lingkungan penting (`backend/.env`)

| Variabel | Default | Fungsi |
|---|---|---|
| `DB_CONNECTION` | `pgsql` | Driver database |
| `FRONTEND_URL` | `http://localhost:5173` | Origin yang diizinkan CORS (pisahkan dengan koma) |
| `APP_TIMEZONE` | `Asia/Jakarta` | Dipakai untuk periode laporan "Hari Ini" |
| `SANCTUM_EXPIRATION` | `10080` | Masa berlaku token (menit) |
| `SHOP_SHIPPING_COST` | `15000` | Ongkir flat per pesanan |
| `SHOP_LOW_STOCK_THRESHOLD` | `10` | Batas peringatan stok menipis |

## Kontrak REST API

Base URL: `/api/v1`. Klien mengirim `Accept: application/json`. Payload biasa dan respons data memakai JSON. Unggah gambar memakai multipart, ekspor menghasilkan XLSX, dan respons 204 tidak memiliki body. Endpoint terproteksi butuh header `Authorization: Bearer <token>`.

### Format respons

| Kasus | Status | Body |
|---|---|---|
| Sukses (satu data) | 200 / 201 | `{ "data": { … } }` |
| Sukses (daftar berhalaman) | 200 | `{ "data": [ … ], "links": { … }, "meta": { "current_page", "last_page", "per_page", "total", … } }` |
| Sukses tanpa isi | 204 | — |
| Validasi gagal | 422 | `{ "message": "…", "errors": { "field": ["pesan"] } }` |
| Belum login / token tidak valid | 401 | `{ "message": "…" }` |
| Bukan haknya (role salah) | 403 | `{ "message": "…" }` |
| Data tidak ditemukan | 404 | `{ "message": "Data atau endpoint tidak ditemukan." }` |
| Melanggar aturan bisnis | 409 | `{ "message": "Batalkan pesanan terlebih dahulu…" }` |
| Terlalu banyak percobaan | 429 | `{ "message": "…" }` |

### Tipe data

| Data | Tipe di JSON | Kolom PostgreSQL |
|---|---|---|
| `id`, `*_id` | integer | `bigint` |
| Uang (`price`, `sale_price`, `subtotal`, `shipping_cost`, `discount`, `total`, `total_revenue`) | integer, Rupiah utuh (tanpa sen) | `bigint` + `CHECK >= 0` |
| `stock`, `quantity` | integer | `integer` + `CHECK` (stok ≥ 0, qty > 0) |
| Pilihan varian produk (`sizes`, `colors`) | array string, `[]` bila tidak ada | `json` (NULL bila kosong) |
| Varian yang dipilih di item pesanan (`size`, `color`) | string atau `null` | `varchar(30)` |
| `payment_reference` | string atau `null`, unik | `varchar` + `UNIQUE` |
| Tanggal (`created_at`) | string ISO 8601 | `timestamp` |

### Publik

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/categories` | Kategori aktif + jumlah produk |
| GET | `/products` | Query: `search`, `category` (slug), `featured`, `sort` (`newest`, `price_asc`, `price_desc`), `page`, `per_page` (≤48) |
| GET | `/products/{slug}` | Detail produk + `related` (4 produk sekategori) |
| POST | `/cart/quote` | Body `{ items: [{ product_id, quantity, size, color }] }` → harga terkini, `error` per baris, `subtotal`, `shipping_cost`, `total`, `valid` |
| POST | `/auth/register` | 201 `{ data: user, token }`. Dibatasi 10 kali/menit |
| POST | `/auth/login` | 200 `{ data: user, token }`; 422 bila salah. Dibatasi 10 kali/menit |

### Login (semua peran)

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/auth/me` | Profil user dari token |
| POST | `/auth/logout` | Mencabut token saat ini (204) |
| PUT | `/account/profile` | `name`, `phone`, `address` |
| PUT | `/account/password` | `current_password`, `password`, `password_confirmation`; token di perangkat lain dicabut |

### Pelanggan (`role:customer`)

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/account/orders` | Pesanan milik sendiri (10/halaman) |
| GET | `/account/orders/{id}` | Detail; pesanan orang lain → 404 |
| POST | `/account/orders` | Checkout: `items[]`, `shipping_address`, `payment_method` (`transfer`/`e-wallet`/`cod`), `notes` → 201 |

### Admin (`role:admin`, prefix `/admin`)

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/dashboard` | Statistik, pesanan terbaru, kategori, stok menipis |
| GET, POST | `/categories` | Daftar (`search`) / buat (multipart, `image` opsional) |
| GET, PUT, DELETE | `/categories/{id}` | Update dengan file: kirim `POST` + `_method=PUT`. Hapus → 409 bila masih berisi produk |
| GET, POST | `/products` | Daftar (`search` nama/SKU, `category_id`, `status`) / buat. `price`/`sale_price`/`stock` integer; `sizes`/`colors` array (multipart: `sizes[]=M&sizes[]=L`, kosongkan dengan `sizes=`) |
| GET, PUT, DELETE | `/products/{id}` | Hapus → 409 bila sudah pernah dipesan (nonaktifkan saja) |
| GET, POST | `/customers` | Hanya user ber-role customer |
| GET, PUT, DELETE | `/customers/{id}` | ID admin → 404. Hapus → 409 bila punya pesanan |
| GET, POST | `/orders` | Daftar (`search`, `status`, `payment_status`) / pesanan manual |
| GET, DELETE | `/orders/{id}` | Respons memuat `allowed_statuses` & `allowed_payment_statuses`. Hapus hanya untuk pesanan dibatalkan |
| PATCH | `/orders/{id}/status` | `{ status }`, harus transisi yang sah (lihat bawah) |
| PATCH | `/orders/{id}/payment` | `{ payment_status }` |
| GET | `/reports` | `period` = `today` / `monthly` / `yearly` |
| GET | `/reports/export` | Unduh `.xlsx` |

Contoh checkout:

```bash
curl -X POST http://localhost:8000/api/v1/account/orders \
  -H "Accept: application/json" -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"items":[{"product_id":1,"quantity":2,"size":"M","color":"Floral Pink"}],
       "shipping_address":"Jl. Sudirman No. 15, Jakarta","payment_method":"e-wallet"}'
```

## Aturan bisnis

- **Harga & stok selalu dari server.** Keranjang browser menyimpan pilihan dan salinan nama, gambar serta harga untuk tampilan awal. Checkout menghitung ulang harga (memakai harga diskon bila ada), memeriksa varian, dan mengunci baris produk (`SELECT … FOR UPDATE`) di dalam transaksi.
- **Stok berkurang saat pesanan dibuat** (checkout maupun pesanan manual) dan **kembali saat pesanan dibatalkan**. Varian berbeda dari produk yang sama memakai satu stok.
- **Alur status pesanan** (hanya maju; Selesai & Dibatalkan adalah status akhir):

  ```
  Menunggu ──▶ Diproses ──▶ Dikirim ──▶ Selesai
      │            │
      └────────────┴──▶ Dibatalkan (stok dikembalikan)
  ```

  Menyelesaikan pesanan COD otomatis menandainya lunas. Pesanan non-COD yang belum lunas tidak bisa diselesaikan.
- **Pembayaran**: Belum Bayar → Sudah Bayar → Dikembalikan. Pesanan batal tidak bisa dilunasi, dan refund hanya untuk pesanan batal.
- **Checkout online** (transfer/e-wallet) disimulasikan langsung lunas dengan nomor referensi `VA-…`/`TRX-…`, status *Diproses*. COD mulai dari *Menunggu / Belum Bayar*. Pesanan manual admin selalu mulai dari *Menunggu / Belum Bayar*.
- **Integritas riwayat**: produk yang pernah dipesan, kategori yang berisi produk, dan pelanggan yang punya pesanan tidak bisa dihapus (FK `RESTRICT` + respons 409). `order_items` menyimpan snapshot nama, harga, dan varian.
- **Laporan** hanya menghitung pesanan berstatus lunas dalam rentang waktu periode (zona `Asia/Jakarta`).

## Pengujian

```bash
cd backend
php artisan test                       # SQLite in-memory (cepat)

# Uji terhadap PostgreSQL (buat database ruang_mode_test lebih dulu)
DB_CONNECTION=pgsql DB_DATABASE=ruang_mode_test php artisan test
```

Ke-41 tes mencakup auth & token, katalog (produk nonaktif tersembunyi, pencarian case-insensitive), checkout (harga server, pengurangan stok, overselling, varian), transisi status & pembayaran, otorisasi role, aturan hapus (409), unggah gambar, serta laporan & ekspor Excel.

> PHP 8.6 belum didukung oleh dependensi yang terkunci di `composer.lock`. Gunakan PHP 8.3–8.5.

## Akun demo

| Peran | Email | Password |
|---|---|---|
| Super admin | `superadmin@ruangmode.id` | `SuperAdmin123` |
| Pembeli | `pembeli@ruangmode.id` | `Pembeli123` |
| Admin | `admin@fashionstore.id` | `password` |
| Pelanggan | `rina@email.com`, `ahmad@email.com`, `siti@email.com`, `budi@email.com`, `dewi@email.com`, `raka@email.com` | `password` |

Seeder membuat 5 kategori, 13 produk, dan 8 pesanan contoh (status beragam, tanggal tersebar 2 minggu terakhir).

Diagram aktivitas UML ada di `activity-diagram-toko-online.drawio` (buka di [diagrams.net](https://app.diagrams.net)). Diagram tersebut menggambarkan alur versi Blade, jadi sesuaikan bagian keranjang, checkout, dan status pesanan dengan aturan di atas.

## Luaran Web Programming III

Dokumen RTM 0688 menetapkan evaluasi pada pertemuan ke-16. Bahan demo memakai implementasi Vue dan Laravel pada direktori ini.

| Luaran | Isi |
|---|---|
| [Laporan implementasi](docs/RTM-Laporan-Implementasi.pdf) | Tujuan, arsitektur MVC, relasi data, kontrak dan verifikasi |
| [Portofolio](docs/RTM-Portofolio.pdf) | Tangkapan layar dari demo pelanggan dan admin dengan data seeder |
| [PowerPoint beranimasi](docs/RTM-Presentasi.pptx) · [Slide PDF](docs/RTM-Presentasi.pdf) | Alur demo, keputusan arsitektur dan bahan tanya jawab |

Pengujian revisi mencatat 41 tes dan 155 assertion pada SQLite serta PostgreSQL. Uji browser memakai database terpisah dan mencakup katalog, pilihan varian, checkout setelah login, pemulihan quote yang gagal, konfirmasi COD dan laporan admin. Pada lebar 360 px, beranda, katalog, dashboard, daftar pesanan admin dan laporan harian dapat dibuka tanpa gulir horizontal pada halaman.
