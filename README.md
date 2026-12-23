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

**Pelanggan**: beranda & katalog tanpa login (cari, filter kategori, urutkan harga), detail produk dengan pilihan ukuran/warna, keranjang di browser yang selalu dihitung ulang oleh server, checkout dengan **ongkos kirim real-time RajaOngkir** (pilih provinsi, kota/kabupaten, kecamatan, kurir, lalu klik **Cek Ongkir** dan pilih layanan), pembayaran **Midtrans Snap** (Virtual Account, e-wallet, kartu kredit/debit, QRIS, gerai retail) atau COD, riwayat & detail pesanan dengan timeline status, lanjutkan/cek status pembayaran Midtrans, edit profil, ganti password.

**Admin**: dashboard, CRUD kategori & produk (dengan unggah gambar), CRUD pelanggan, daftar pesanan dengan filter, buat pesanan manual, ubah status pesanan & pembayaran, laporan penjualan per periode + ekspor Excel.

## Struktur folder

```
Ruang-Mode/
├── backend/                     Laravel 13 — hanya REST API, tanpa view
│   ├── app/
│   │   ├── Enums/               OrderStatus, PaymentStatus, PaymentMethod, UserRole, ReportPeriod
│   │   │                        (label + aturan transisi status ada di sini)
│   │   ├── Exceptions/          BusinessRuleViolation → HTTP 409, RajaOngkirException, MidtransException
│   │   ├── Exports/             SalesReportSpreadsheet (PhpSpreadsheet)
│   │   ├── Http/
│   │   │   ├── Controllers/Api/ Auth, katalog, keranjang, Shipping, Payment, Account/*, Admin/*
│   │   │   ├── Middleware/      EnsureUserHasRole (role:admin / role:customer)
│   │   │   ├── Requests/        Validasi input (Form Request)
│   │   │   └── Resources/       Bentuk JSON keluaran (API Resource)
│   │   ├── Models/              Eloquent + Concerns (HasUniqueSlug, HasImage)
│   │   └── Services/            OrderService (checkout, stok, ongkir, status), RajaOngkirService, MidtransService, PaymentService, SalesReport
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
│       ├── utils/               format.js, actions.js, midtrans.js (pemuat Snap.js)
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

### 4. Integrasi RajaOngkir (ongkos kirim real-time)

Integrasi memakai **RajaOngkir API V2 (Komerce)**:

- `GET https://rajaongkir.komerce.id/api/v1/destination/province`, `/destination/city/{province_id}`, `/destination/district/{city_id}` — dropdown wilayah bertingkat (provinsi → kota/kabupaten → kecamatan).
- `POST https://rajaongkir.komerce.id/api/v1/calculate/district/domestic-cost` — hitung ongkir berdasarkan ID kecamatan `origin` dan `destination`, `weight` (gram), serta `courier`.

Langkah mengaktifkan:

1. Daftar di [rajaongkir.com](https://rajaongkir.com) / dashboard Komerce, lalu salin **API key**.
2. Isi `backend/.env`:
   ```env
   RAJAONGKIR_API_KEY=isi_api_key_anda
   RAJAONGKIR_ORIGIN_ID=1347        # ID kecamatan (district) gudang asal
   RAJAONGKIR_ORIGIN_LABEL="Gudang Ruang Mode (Tanah Abang, Jakarta Pusat)"
   RAJAONGKIR_COURIERS=jne:sicepat:jnt:tiki:pos:anteraja:ninja:lion
   ```
3. Cari `RAJAONGKIR_ORIGIN_ID` lewat endpoint publik (sudah memakai API key di backend):
   ```bash
   curl "http://localhost:8000/api/v1/shipping/provinces"
   curl "http://localhost:8000/api/v1/shipping/cities?province_id=10"
   curl "http://localhost:8000/api/v1/shipping/districts?city_id=137"
   ```
   Salin `data[].id` kecamatan gudang Anda (contoh: `1347` = Tanah Abang, Jakarta Pusat).
4. Bila `RAJAONGKIR_API_KEY` atau `RAJAONGKIR_ORIGIN_ID` kosong, aplikasi tetap berjalan dengan **ongkir flat** `SHOP_SHIPPING_COST` (mode fallback). Setelah keduanya terisi, checkout otomatis memakai perhitungan RajaOngkir.

Berat setiap produk disimpan di kolom `products.weight` (gram, default 500) dan dapat diubah di form produk admin. Total berat paket = Σ(`weight × quantity`). Di checkout, pelanggan memilih provinsi, kota/kabupaten, kecamatan, dan kurir lalu menekan **Cek Ongkir** untuk menampilkan layanan beserta tarifnya. Ongkir selalu dihitung ulang di server saat checkout; `shipping_cost` kiriman klien diabaikan, dan layanan (`shipping_service`) harus tersedia dari respons RajaOngkir. Hasil kalkulasi di-cache selama `RAJAONGKIR_CACHE_TTL` detik.

### 5. Integrasi Midtrans (Payment Gateway / Snap)

Checkout pelanggan mendukung **Midtrans Snap** dalam mode popup. Alur integrasinya:

```
Checkout (POST /account/orders, payment_method=midtrans)
  → backend membuat pesanan Menunggu / Belum Bayar + memanggil Snap API
  → backend menyimpan token & mengembalikannya ke frontend
  → frontend memuat snap.js lalu window.snap.pay(token, { onSuccess, onPending, onError, onClose })
  → setelah popup selesai frontend memanggil POST /account/orders/{id}/payment/sync
  → backend mengecek Status API Midtrans (GET /v2/{order_id}/status) dan memperbarui pesanan
  → webhook Midtrans (POST /payments/midtrans/notification) juga memperbarui pesanan
```

Langkah mengaktifkan (sandbox):

1. Login ke [dashboard Midtrans Sandbox](https://dashboard.sandbox.midtrans.com) → **Settings → Access Keys**, lalu salin **Server Key** dan **Client Key**. Bila akun menyediakan **Signature Secret Key** (kebijakan akun baru), salin juga; bila kosong, verifikasi webhook memakai Server Key.
2. Isi `backend/.env`:
   ```env
   MIDTRANS_SERVER_KEY=SB-Mid-server-xxxxxxxxxxxxxxxx
   MIDTRANS_CLIENT_KEY=SB-Mid-client-xxxxxxxxxxxxxxxx
   # Opsional; kosong = verifikasi webhook memakai server key
   MIDTRANS_SIGNATURE_SECRET_KEY=
   # false = sandbox, true = production
   MIDTRANS_IS_PRODUCTION=false
   MIDTRANS_TIMEOUT=15
   ```
   Setelah mengubah `.env`, jalankan ulang `php artisan serve` (dan `php artisan config:clear` bila config pernah di-cache). Server key **tidak pernah** dikirim ke frontend; endpoint publik hanya mengembalikan `enabled`, `client_key`, `is_production`, dan `snap_js_url`.
3. Jalankan migration: `php artisan migrate`. Kolom baru pada `orders`: `midtrans_order_id`, `midtrans_snap_token`, `midtrans_redirect_url`, `midtrans_transaction_id`, `midtrans_payment_type`, `midtrans_transaction_status`, `paid_at`.
4. Untuk menerima **webhook notifikasi** di sandbox lokal, daftarkan URL publik (misalnya lewat ngrok/cloudflared) di Dashboard Midtrans → **Settings → Configuration → Payment Notification URL**:
   ```
   https://<url-publik-anda>/api/v1/payments/midtrans/notification
   ```
   Contoh saat backend lokal di port 8001: `https://xxxx.ngrok-free.app/api/v1/payments/midtrans/notification`. Tanpa URL publik, pembayaran tetap dapat diuji karena frontend memanggil endpoint sinkronisasi status setelah popup selesai; tombol **Cek status pembayaran** di detail pesanan juga memanggil endpoint yang sama.
5. Uji di sandbox: login sebagai `pembeli@ruangmode.id` / `Pembeli123`, tambahkan produk ke keranjang, checkout, pilih **Midtrans (Payment Gateway)**, lalu selesaikan pembayaran di popup Snap. Gunakan kartu uji atau simulasi pembayaran dari [dokumentasi pengujian Midtrans](https://docs.midtrans.com/docs/testing-payment-on-sandbox). Setelah pembayaran sukses, pesanan berubah menjadi **Diproses / Sudah Bayar**; transaksi pending tetap **Menunggu / Belum Bayar** dan bisa dilanjutkan lewat tombol **Lanjutkan pembayaran** di detail pesanan.

Keamanan dan perilaku integrasi:

- **Signature webhook** diverifikasi dengan `SHA512(order_id + status_code + gross_amount + signature_key)`; signature salah ditolak `403`, nominal (`gross_amount`) yang tidak sama dengan total pesanan ditolak `422`. Signature memakai `MIDTRANS_SIGNATURE_SECRET_KEY` bila diisi, atau fallback ke `MIDTRANS_SERVER_KEY`.
- Status Midtrans yang dianggap lunas: `settlement`, atau `capture` dengan `fraud_status=accept` (dan `status_code=200`). Status `pending` menyimpan detail transaksi tanpa melunasi. Status `expire`, `cancel`, `deny`, atau `failure` pada pesanan yang masih menunggu akan membatalkan pesanan dan mengembalikan stok (idempoten). `refund`/`chargeback` menandai pembayaran dikembalikan.
- Bila pembuatan token Snap gagal (misalnya server key salah atau jaringan putus), API mengembalikan `502` dan pesanan yang baru dibuat dibatalkan/dihapus serta stok dikembalikan sehingga tidak ada pesanan yatim.
- Bila `MIDTRANS_SERVER_KEY` atau `MIDTRANS_CLIENT_KEY` kosong, opsi Midtrans dinonaktifkan di checkout, pesanan pelanggan hanya bisa memakai COD, dan checkout `payment_method=midtrans` ditolak `422`. Pesanan/manual lama dengan metode `transfer` atau `e-wallet` tetap dapat ditampilkan.
- Token Snap disimpan dan dapat dipakai ulang untuk membuka popup kembali selama masa berlakunya; detail pesanan menyediakan tombol **Lanjutkan pembayaran** dan **Cek status pembayaran**.

### Variabel lingkungan penting (`backend/.env`)

| Variabel | Default | Fungsi |
|---|---|---|
| `DB_CONNECTION` | `pgsql` | Driver database |
| `FRONTEND_URL` | `http://localhost:5173` | Origin yang diizinkan CORS (pisahkan dengan koma) |
| `APP_TIMEZONE` | `Asia/Jakarta` | Dipakai untuk periode laporan "Hari Ini" |
| `SANCTUM_EXPIRATION` | `10080` | Masa berlaku token (menit) |
| `SHOP_SHIPPING_COST` | `15000` | Ongkir flat per pesanan (fallback bila RajaOngkir belum aktif) |
| `SHOP_LOW_STOCK_THRESHOLD` | `10` | Batas peringatan stok menipis |
| `RAJAONGKIR_API_KEY` | _(kosong)_ | API key RajaOngkir/Komerce (disimpan hanya di backend) |
| `RAJAONGKIR_ORIGIN_ID` | _(kosong)_ | ID kecamatan (district) gudang asal |
| `RAJAONGKIR_ORIGIN_LABEL` | `Gudang Ruang Mode` | Nama gudang asal yang tampil di checkout |
| `RAJAONGKIR_COURIERS` | `jne:sicepat:jnt:tiki:pos:anteraja:ninja:lion` | Kode ekspedisi dipisah `:` |
| `RAJAONGKIR_TIMEOUT` | `15` | Batas waktu request ke RajaOngkir (detik) |
| `RAJAONGKIR_CACHE_TTL` | `600` | Lama cache hasil ongkir (detik) |
| `MIDTRANS_SERVER_KEY` | _(kosong)_ | Server key Midtrans (rahasia, hanya backend) |
| `MIDTRANS_CLIENT_KEY` | _(kosong)_ | Client key Midtrans untuk Snap.js di frontend |
| `MIDTRANS_SIGNATURE_SECRET_KEY` | _(kosong)_ | Signature Secret Key webhook (kosong = pakai server key) |
| `MIDTRANS_IS_PRODUCTION` | `false` | `false` = sandbox, `true` = production |
| `MIDTRANS_TIMEOUT` | `15` | Batas waktu request ke Midtrans (detik) |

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
| `payment_reference` | string atau `null`, unik | `varchar` + `UNIQUE` (nomor order Midtrans untuk pesanan Midtrans) |
| `midtrans_*` | string atau `null` | kolom pelacakan Snap/transaksi Midtrans |
| Tanggal (`created_at`, `paid_at`) | string ISO 8601 atau `null` | `timestamp` |

### Publik

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/categories` | Kategori aktif + jumlah produk |
| GET | `/products` | Query: `search`, `category` (slug), `featured`, `sort` (`newest`, `price_asc`, `price_desc`), `page`, `per_page` (≤48) |
| GET | `/products/{slug}` | Detail produk + `related` (4 produk sekategori) |
| POST | `/cart/quote` | Body `{ items: [{ product_id, quantity, size, color }], destination_id?, destination_label?, courier?, shipping_service? }` → harga terkini, `error` per baris, `subtotal`, `weight`, `shipping_cost`, `total`, `valid`, dan objek `shipping` (`source`: `flat`/`pending`/`rajaongkir`, `options`, `selected`, `message`) |
| GET | `/shipping/meta` | Status integrasi RajaOngkir: `enabled`, `origin`, `couriers`, `flat_cost` |
| GET | `/shipping/provinces` | Daftar provinsi untuk dropdown tujuan |
| GET | `/shipping/cities` | Query `province_id` → daftar kota/kabupaten dalam provinsi |
| GET | `/shipping/districts` | Query `city_id` → daftar kecamatan; `id` dipakai sebagai `destination_id` |
| POST | `/shipping/cost` | Body `{ items[], destination_id (ID kecamatan), courier }` → `weight`, `options`, `selected`, `source` |
| GET | `/payments/midtrans/config` | Konfigurasi publik Midtrans: `enabled`, `client_key`, `is_production`, `snap_js_url`, `message` (tanpa server key) |
| POST | `/payments/midtrans/notification` | Webhook Midtrans; body notifikasi dengan `signature_key`, diverifikasi SHA512 lalu status pesanan diperbarui |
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
| GET | `/account/orders/{id}` | Detail; pesanan orang lain → 404. Memuat field Midtrans (`midtrans_order_id`, `midtrans_snap_token`, `midtrans_transaction_status`, `paid_at`, dll.) |
| POST | `/account/orders` | Checkout: `items[]`, `shipping_address`, `payment_method` (`midtrans`/`cod`), `notes`, plus `destination_id`, `destination_label`, `courier`, `shipping_service` saat RajaOngkir aktif → 201. Untuk `midtrans`, respons menyertakan `midtrans_snap_token`; bila Snap gagal → 502 dan pesanan dibatalkan |
| POST | `/account/orders/{id}/payment` | Pastikan pesanan Midtrans punya token Snap (buat ulang bila hilang); menolak 409 untuk pesanan non-Midtrans/batal/sudah dibayar |
| POST | `/account/orders/{id}/payment/sync` | Cek status langsung ke Midtrans Status API lalu perbarui pesanan; dipakai setelah popup Snap dan tombol **Cek status pembayaran** |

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

Contoh checkout Midtrans:

```bash
curl -X POST http://localhost:8000/api/v1/account/orders \
  -H "Accept: application/json" -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"items":[{"product_id":1,"quantity":2,"size":"M","color":"Floral Pink"}],
       "shipping_address":"Jl. Sudirman No. 15, Jakarta","payment_method":"midtrans",
       "destination_id":443,"destination_label":"COBLONG, BANDUNG, JAWA BARAT",
       "courier":"jne","shipping_service":"REG"}'
```

Respons `201` memuat `data.midtrans_snap_token` (dipakai `window.snap.pay(token, …)`), `data.midtrans_order_id`, serta status awal `pending` / `unpaid`. Ganti `payment_method` menjadi `cod` bila ingin membuat pesanan tanpa pembayaran online. Catatan: `transfer` dan `e-wallet` tetap diterima pada endpoint pesanan manual admin untuk kompatibilitas data lama, tetapi tidak tersedia untuk checkout pelanggan.

## Aturan bisnis

- **Harga, stok, & ongkir selalu dari server.** Keranjang browser menyimpan pilihan dan salinan nama, gambar serta harga untuk tampilan awal. Checkout menghitung ulang harga (memakai harga diskon bila ada), memeriksa varian, menghitung berat paket, memanggil RajaOngkir bila aktif, dan mengunci baris produk (`SELECT … FOR UPDATE`) di dalam transaksi. Pesanan menyimpan `shipping_courier`, `shipping_service`, `shipping_etd`, `shipping_weight`, dan `shipping_destination_label`. Bila layanan RajaOngkir gagal dihubungi, API mengembalikan 502 dan pesanan tidak dibuat.
- **Stok berkurang saat pesanan dibuat** (checkout maupun pesanan manual) dan **kembali saat pesanan dibatalkan**. Varian berbeda dari produk yang sama memakai satu stok. Bila token Snap gagal dibuat saat checkout Midtrans, pesanan baru dihapus dan stok langsung dikembalikan. Bila transaksi Midtrans kedaluwarsa/dibatalkan/ditolak, pesanan yang masih menunggu otomatis dibatalkan dan stok dikembalikan (sekali saja).
- **Alur status pesanan** (hanya maju; Selesai & Dibatalkan adalah status akhir):

  ```
  Menunggu ──▶ Diproses ──▶ Dikirim ──▶ Selesai
      │            │
      └────────────┴──▶ Dibatalkan (stok dikembalikan)
  ```

  Menyelesaikan pesanan COD otomatis menandainya lunas. Pesanan non-COD yang belum lunas tidak bisa diselesaikan.
- **Pembayaran**: Belum Bayar → Sudah Bayar → Dikembalikan. Pesanan batal tidak bisa dilunasi secara manual, dan refund manual hanya untuk pesanan batal.
- **Checkout pelanggan**: semua pesanan mulai dari *Menunggu / Belum Bayar*. Pilihan `midtrans` membuat token Snap dan membuka popup pembayaran; pembayaran sukses (`settlement` atau `capture` dengan `fraud_status=accept`) mengubah pesanan menjadi *Diproses / Sudah Bayar* dan mengisi `paid_at`, `midtrans_transaction_id`, serta `midtrans_payment_type`. Pilihan `cod` tetap *Menunggu / Belum Bayar* sampai admin menandai status/pembayaran atau menyelesaikan pesanan. Pesanan manual admin tetap mulai dari *Menunggu / Belum Bayar*.
- **Status Midtrans** disinkronkan lewat dua jalur: webhook bertanda tangan dan cek Status API oleh pelanggan. Keduanya idempoten; pesanan yang sudah lunas tidak kembali menjadi belum bayar oleh notifikasi lama. Notifikasi `refund`/`chargeback` mengubah pembayaran menjadi *Dikembalikan*.
- **Integritas riwayat**: produk yang pernah dipesan, kategori yang berisi produk, dan pelanggan yang punya pesanan tidak bisa dihapus (FK `RESTRICT` + respons 409). `order_items` menyimpan snapshot nama, harga, dan varian.
- **Laporan** hanya menghitung pesanan berstatus lunas dalam rentang waktu periode (zona `Asia/Jakarta`).

## Pengujian

```bash
cd backend
php artisan test                       # SQLite in-memory (cepat)

# Uji terhadap PostgreSQL (buat database ruang_mode_test lebih dulu)
DB_CONNECTION=pgsql DB_DATABASE=ruang_mode_test php artisan test
```

Ke-68 tes (358 assertion) mencakup auth & token, katalog (produk nonaktif tersembunyi, pencarian case-insensitive), checkout (harga server, pengurangan stok, overselling, varian), integrasi RajaOngkir (dropdown wilayah bertingkat, kalkulasi berat & ongkir berbasis kecamatan, validasi layanan, fallback flat, kegagalan API 502), integrasi Midtrans (konfigurasi publik tanpa server key, checkout Snap, payload total/item/pelanggan, kegagalan Snap + rollback stok, verifikasi signature webhook, nominal tidak cocok, `settlement`/`capture` lunas idempoten, `pending`, notifikasi lama tidak menimpa pesanan lunas, `expire` membatalkan & mengembalikan stok, refund, sinkronisasi Status API, serta pembatasan akses pemilik pesanan), transisi status & pembayaran, otorisasi role, aturan hapus (409), unggah gambar, serta laporan & ekspor Excel. Tes RajaOngkir dan Midtrans memakai `Http::fake()` sehingga tidak membutuhkan API key atau kredensial asli, dan `phpunit.xml` mengosongkan variabel lingkungan eksternal agar tidak memakai kredensial dari `.env` lokal.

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

Pengujian otomatis saat ini mencatat 68 tes dan 358 assertion pada SQLite in-memory. Uji browser memakai database terpisah dan mencakup katalog, pilihan varian, checkout setelah login, pemulihan quote yang gagal, konfirmasi COD dan laporan admin. Pengujian transaksi Midtrans nyata membutuhkan Server Key/Client Key sandbox di `backend/.env` dan akses publik untuk webhook (atau cukup lewat tombol sinkronisasi status). Pada lebar 360 px, beranda, katalog, dashboard, daftar pesanan admin dan laporan harian dapat dibuka tanpa gulir horizontal pada halaman.
