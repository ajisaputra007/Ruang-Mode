# Tabel Jejak Diagram -> Kode (commit dd925ba)

Nomor baris dihitung ulang oleh `trace.py` dari kode sumber.

| No | Diagram | Elemen | File:baris |
|---|---|---|---|
| 1 | uc_all, uc_tamu | Melihat katalog / detail produk (publik) | `backend/routes/api.php:20` |
| 2 | uc_all, uc_tamu | Mengelola keranjang (localStorage) | `frontend/src/stores/cart.js:3` |
| 3 | uc_tamu | «include» Memeriksa harga dan stok | `backend/routes/api.php:22` |
| 4 | uc_tamu | «extend» Mencari, memfilter, mengurutkan | `backend/app/Http/Controllers/Api/ProductController.php:15` |
| 5 | uc_all, uc_tamu | Mendaftar akun | `backend/routes/api.php:25` |
| 6 | uc_all, uc_pelanggan, uc_admin_a | Masuk (login) | `backend/routes/api.php:26` |
| 7 | uc_all, uc_pelanggan, uc_admin_a | Keluar (logout) | `backend/routes/api.php:33` |
| 8 | uc_all, uc_pelanggan, uc_admin_a | Mengubah profil (semua user login) | `backend/routes/api.php:34` |
| 9 | uc_all, uc_pelanggan, uc_admin_a | Mengubah password (semua user login) | `backend/routes/api.php:35` |
| 10 | uc_admin_a | Admin dapat membuka Profil dari tata letak toko | `frontend/src/layouts/StoreLayout.vue:57` |
| 11 | uc_pelanggan | Checkout pesanan (role:customer) | `backend/routes/api.php:40` |
| 12 | uc_pelanggan | Melihat riwayat pesanan | `backend/routes/api.php:39` |
| 13 | uc_pelanggan | «extend» Melihat detail pesanan | `backend/routes/api.php:41` |
| 14 | uc_admin_a | Melihat dashboard | `backend/routes/api.php:46` |
| 15 | uc_admin_a | Mengelola kategori / produk / pelanggan | `backend/routes/api.php:48` |
| 16 | uc_admin_b | Melihat daftar dan detail pesanan; Membuat pesanan manual | `backend/routes/api.php:52` |
| 17 | uc_admin_b | «extend» Mengubah status pesanan | `backend/routes/api.php:53` |
| 18 | uc_admin_b | «extend» Mengubah status pembayaran | `backend/routes/api.php:54` |
| 19 | uc_admin_b | «extend» Menghapus pesanan (hanya Dibatalkan) | `backend/app/Services/OrderService.php:171` |
| 20 | uc_admin_b | Melihat laporan penjualan | `backend/routes/api.php:56` |
| 21 | uc_admin_b | «extend» Mengekspor laporan Excel | `backend/routes/api.php:57` |
| 22 | uc_admin_b | «include» Memeriksa harga dan stok (pratinjau pesanan manual) | `frontend/src/views/admin/OrderCreateView.vue:45` |
| 23 | ad_T1, sd_T1 | GET /categories -> kategori aktif + jumlah produk | `backend/app/Http/Controllers/Api/CategoryController.php:12` |
| 24 | ad_T1, sd_T1 | GET /products (search, category, featured, sort, per_page<=48) | `backend/app/Http/Controllers/Api/ProductController.php:13` |
| 25 | ad_T1, sd_T1 | Scope available(): produk & kategori aktif | `backend/app/Models/Product.php:46` |
| 26 | ad_T1, sd_T1 | Urutkan Terbaru / Harga terendah / Harga tertinggi | `frontend/src/views/store/CatalogView.vue:11` |
| 27 | ad_T1, sd_T1 | Pesan "Produk tidak ditemukan" | `frontend/src/views/store/CatalogView.vue:51` |
| 28 | ad_T2, sd_T2 | GET /products/{slug} + maks. 4 produk terkait | `backend/app/Http/Controllers/Api/ProductController.php:43` |
| 29 | ad_T2, sd_T2 | 404 "Data atau endpoint tidak ditemukan." | `backend/bootstrap/app.php:36` |
| 30 | ad_T2 | "Produk ini sedang habis..." | `frontend/src/views/store/ProductView.vue:128` |
| 31 | ad_T3a, sd_T3a | Tambah ke keranjang / Beli sekarang | `frontend/src/views/store/ProductView.vue:52` |
| 32 | ad_T3a, sd_T3a | cart.add(): gabung jumlah bila varian sama | `frontend/src/stores/cart.js:28` |
| 33 | ad_T3b, sd_T3b | Hitung ulang keranjang setiap isi berubah | `frontend/src/composables/useCartQuote.js:27` |
| 34 | ad_T3b, sd_T3b | CartController::quote | `backend/app/Http/Controllers/Api/CartController.php:17` |
| 35 | ad_T3b, sd_T3b, sd_P3a, sd_A7a | OrderService::quote (cek aktif, varian, stok, ongkir) | `backend/app/Services/OrderService.php:25` |
| 36 | ad_T3b | "Perbaiki item yang bermasalah sebelum checkout." | `frontend/src/views/store/CartView.vue:69` |
| 37 | ad_T3b | Tujuan checkout: login dulu bila belum masuk | `frontend/src/views/store/CartView.vue:27` |
| 38 | ad_T4, sd_T4 | throttle:auth 10/menit -> 429 | `backend/app/Providers/AppServiceProvider.php:21` |
| 39 | ad_T4, sd_T4 | AuthController::register (role Customer, 201) | `backend/app/Http/Controllers/Api/AuthController.php:19` |
| 40 | ad_T4 | Validasi No. HP 8-14 digit | `backend/app/Http/Requests/Auth/RegisterRequest.php:24` |
| 41 | ad_T4, sd_T4, sd_P1, sd_A1 | createToken('spa') | `backend/app/Http/Controllers/Api/AuthController.php:55` |
| 42 | ad_P1, sd_P1, ad_A1, sd_A1 | AuthController::login, 422 "Email atau password salah." | `backend/app/Http/Controllers/Api/AuthController.php:33` |
| 43 | ad_P1, sd_P1 | setSession(): token di localStorage | `frontend/src/stores/auth.js:17` |
| 44 | ad_P1, sd_P1, ad_A1, sd_A1 | Tujuan setelah login (redirect / peran) | `frontend/src/views/store/LoginView.vue:13` |
| 45 | ad_A1, sd_A1 | beforeEach: belum login -> /masuk?redirect | `frontend/src/router.js:67` |
| 46 | ad_A1 | beforeEach: peran berbeda -> halaman sesuai peran | `frontend/src/router.js:68` |
| 47 | ad_P2, sd_P2, ad_A2, sd_A2 | AuthController::logout (hapus token aktif, 204) | `backend/app/Http/Controllers/Api/AuthController.php:44` |
| 48 | ad_P2, sd_P2, ad_A2, sd_A2 | logout(): galat API diabaikan, clearSession, cart.clear() | `frontend/src/stores/auth.js:47` |
| 49 | ad_P2, sd_P2 | Pelanggan diarahkan ke Beranda | `frontend/src/layouts/StoreLayout.vue:24` |
| 50 | ad_A2, sd_A2 | Admin diarahkan ke halaman Masuk | `frontend/src/layouts/AdminLayout.vue:34` |
| 51 | ad_P3, sd_P3a | POST /account/orders -> checkout (201) | `backend/app/Http/Controllers/Api/Account/OrderController.php:28` |
| 52 | ad_P3, sd_P3a | CheckoutRequest (alamat 10-500, metode) | `backend/app/Http/Requests/Account/CheckoutRequest.php:15` |
| 53 | ad_P3, sd_P3a, sm1_order, sm2_payment | Status awal: online -> Diproses/Sudah Bayar; COD -> Menunggu/Belum Bayar | `backend/app/Services/OrderService.php:98` |
| 54 | ad_P3, sd_P3a | Referensi VA-/TRX- | `backend/app/Services/OrderService.php:261` |
| 55 | ad_P3, sd_P3a, sd_A7b | Kunci baris produk dulu (lockForUpdate), baru cek stok | `backend/app/Services/OrderService.php:187` |
| 56 | ad_P3, sd_P3a, sd_A7b | ensureOrderable() -> 422 items.N | `backend/app/Services/OrderService.php:219` |
| 57 | sd_P3b, sd_A7b | Simpan pesanan, item, kurangi stok | `backend/app/Services/OrderService.php:212` |
| 58 | sd_P3b | Nomor pesanan ORD-Ymd-XXXXXX | `backend/app/Models/Order.php:36` |
| 59 | ad_P3, sd_P3a | cart.clear() dan "Pesanan berhasil dibuat." | `frontend/src/views/store/CheckoutView.vue:40` |
| 60 | ad_P4, sd_P4 | Riwayat: paginate(10) | `backend/app/Http/Controllers/Api/Account/OrderController.php:17` |
| 61 | ad_P4, sd_P4 | Detail hanya pesanan milik sendiri (404) | `backend/app/Http/Controllers/Api/Account/OrderController.php:23` |
| 62 | ad_P5, sd_P5 | ProfileController::update | `backend/app/Http/Controllers/Api/Account/ProfileController.php:13` |
| 63 | ad_P5, sd_P5 | "Profil diperbarui." | `frontend/src/views/account/ProfileView.vue:14` |
| 64 | ad_P6, sd_P6 | ProfileController::updatePassword (keluarkan sesi lain) | `backend/app/Http/Controllers/Api/Account/ProfileController.php:27` |
| 65 | ad_P6, sd_P6 | PasswordRequest (current_password, confirmed, different) | `backend/app/Http/Requests/Account/PasswordRequest.php:13` |
| 66 | ad_P6, sd_P6 | Password min. 6, huruf + angka | `backend/app/Providers/AppServiceProvider.php:16` |
| 67 | ad_A1..A11 | Middleware role:admin -> 403 | `backend/app/Http/Middleware/EnsureUserHasRole.php:14` |
| 68 | ad_A3, sd_A3 | DashboardController (statistik, 5 pesanan terbaru, stok menipis) | `backend/app/Http/Controllers/Api/Admin/DashboardController.php:18` |
| 69 | ad_A3, sd_A3 | Ambang stok menipis = 10 | `backend/config/shop.php:9` |
| 70 | ad_A4a, sd_A4a | Simpan kategori + gambar | `backend/app/Http/Controllers/Api/Admin/CategoryController.php:57` |
| 71 | ad_A4a, sd_A5a | replaceImage(): simpan file baru, hapus lama | `backend/app/Models/Concerns/HasImage.php:28` |
| 72 | ad_A4a, sd_A4a, sd_A5a | Slug unik (HasUniqueSlug) | `backend/app/Models/Concerns/HasUniqueSlug.php:15` |
| 73 | ad_A4b, sd_A4b | Hapus kategori ditolak 409 bila masih berisi produk | `backend/app/Http/Controllers/Api/Admin/CategoryController.php:48` |
| 74 | ad_A4b, sd_A4b | Konfirmasi "Hapus kategori ...?" | `frontend/src/views/admin/CategoryListView.vue:18` |
| 75 | ad_A5a, sd_A5a | ProductRequest: harga diskon < harga normal | `backend/app/Http/Requests/Admin/ProductRequest.php:34` |
| 76 | ad_A5b, sd_A5b | Hapus produk ditolak 409 bila pernah dipesan | `backend/app/Http/Controllers/Api/Admin/ProductController.php:60` |
| 77 | ad_A6a, sd_A6a | Tambah pelanggan (role Customer, 201) | `backend/app/Http/Controllers/Api/Admin/CustomerController.php:38` |
| 78 | ad_A6a, sd_A6a | Edit: password kosong tidak diubah | `backend/app/Http/Controllers/Api/Admin/CustomerController.php:55` |
| 79 | ad_A6b, sd_A6b | Hapus pelanggan ditolak 409 bila punya pesanan | `backend/app/Http/Controllers/Api/Admin/CustomerController.php:67` |
| 80 | ad_A6b | Tombol Hapus nonaktif bila orders_count > 0 | `frontend/src/views/admin/CustomerListView.vue:49` |
| 81 | ad_A7, sd_A7a | Pratinjau harga lewat /cart/quote | `frontend/src/views/admin/OrderCreateView.vue:45` |
| 82 | ad_A7, sd_A7b | Admin OrderController::store (201) | `backend/app/Http/Controllers/Api/Admin/OrderController.php:48` |
| 83 | ad_A7, sd_A7b | createManual(): Menunggu / Belum Bayar, tanpa referensi | `backend/app/Services/OrderService.php:109` |
| 84 | ad_A7, sd_A7b | Diskon <= subtotal + ongkir | `backend/app/Services/OrderService.php:192` |
| 85 | ad_A7 | "Pesanan dibuat dan stok dikurangi." | `frontend/src/views/admin/OrderCreateView.vue:61` |
| 86 | ad_A8, sd_A8a, sm1_order | changeStatus(): kunci pesanan, cek transisi -> 409 | `backend/app/Services/OrderService.php:123` |
| 87 | ad_A8, sd_A8b, sm1_order | Dibatalkan -> kembalikan stok | `backend/app/Services/OrderService.php:233` |
| 88 | ad_A8, sd_A8b, sm1_order, sm2_payment | Selesai: non-COD belum lunas ditolak; COD ditandai Sudah Bayar | `backend/app/Services/OrderService.php:139` |
| 89 | ad_A8, sm1_order, cd2_enum | Transisi status pesanan (nextStatuses) | `backend/app/Enums/OrderStatus.php:29` |
| 90 | ad_A8, ad_A9 | Konfirmasi ubah status/pembayaran; "Pesanan diperbarui." | `frontend/src/views/admin/OrderDetailView.vue:21` |
| 91 | ad_A9, sd_A9, sm2_payment | changePaymentStatus() + pesan 409 | `backend/app/Services/OrderService.php:152` |
| 92 | ad_A9, sd_A9, sm2_payment | allowedPaymentStatuses(): lunas jika tidak batal, refund jika batal | `backend/app/Models/Order.php:56` |
| 93 | sm2_payment, cd2_enum | Transisi pembayaran (nextStatuses) | `backend/app/Enums/PaymentStatus.php:21` |
| 94 | ad_A10, sd_A10, sm1_order, sm2_payment | Hapus hanya pesanan Dibatalkan -> 409 | `backend/app/Services/OrderService.php:174` |
| 95 | ad_A10, sd_A10 | Tombol hapus hanya tampil saat Dibatalkan | `frontend/src/views/admin/OrderDetailView.vue:122` |
| 96 | ad_A10, sd_A10, erd1_domain | order_items ikut terhapus (cascade) | `backend/database/migrations/2026_06_10_000005_create_order_items_table.php:17` |
| 97 | ad_A11, sd_A11 | ReportController::index (default Hari ini) | `backend/app/Http/Controllers/Api/Admin/ReportController.php:38` |
| 98 | ad_A11, sd_A11, cd4_report | Hanya pesanan Sudah Bayar dalam periode | `backend/app/Services/SalesReport.php:86` |
| 99 | ad_A11, sd_A11 | Ekspor: Laporan_Penjualan_{periode}_{tanggal}.xlsx | `backend/app/Exports/SalesReportSpreadsheet.php:22` |
| 100 | ad_A11 | Pilihan periode Hari ini / Bulan ini / Tahun ini | `frontend/src/views/admin/ReportView.vue:15` |
| 101 | cd1_domain | Category 1 - 0..* Product | `backend/app/Models/Category.php:23` |
| 102 | cd1_domain | Product 1 - 0..* OrderItem | `backend/app/Models/Product.php:40` |
| 103 | cd1_domain | Order 1 ◆- 1..* OrderItem | `backend/app/Models/Order.php:45` |
| 104 | cd1_domain | User 1 - 0..* Order | `backend/app/Models/User.php:37` |
| 105 | cd1_domain | User: password tersembunyi (Hidden) | `backend/app/Models/User.php:20` |
| 106 | cd1_domain, cd2_enum | Atribut enum pada Order (casts) | `backend/app/Models/Order.php:27` |
| 107 | cd2_enum | PaymentMethod: isOnline, referencePrefix | `backend/app/Enums/PaymentMethod.php:27` |
| 108 | cd2_enum, cd4_report | ReportPeriod: range() | `backend/app/Enums/ReportPeriod.php:25` |
| 109 | cd2_enum | UserRole admin / customer | `backend/app/Enums/UserRole.php:8` |
| 110 | cd3_service | Admin\OrderController -orders: OrderService | `backend/app/Http/Controllers/Api/Admin/OrderController.php:21` |
| 111 | cd3_service | BusinessRuleViolation -> HTTP 409 | `backend/bootstrap/app.php:39` |
| 112 | cd4_report | SalesReportSpreadsheet -report: SalesReport | `backend/app/Exports/SalesReportSpreadsheet.php:15` |
| 113 | cd4_report | SalesReport::lowStockProducts (static) dipakai Dashboard | `backend/app/Http/Controllers/Api/Admin/DashboardController.php:38` |
| 114 | cd5_ctrl_store | Controller publik & akun | `backend/routes/api.php:18` |
| 115 | cd6_ctrl_admin | EnsureUserHasRole::handle | `backend/app/Http/Middleware/EnsureUserHasRole.php:12` |
| 116 | cd6_ctrl_admin | Alias middleware role | `backend/bootstrap/app.php:20` |
| 117 | erd1_domain | users (email UK) | `backend/database/migrations/0001_01_01_000000_create_users_table.php:17` |
| 118 | erd1_domain | users.role, phone, address | `backend/database/migrations/2026_06_13_100000_add_role_to_users_table.php:12` |
| 119 | erd1_domain | categories (slug UK) + image | `backend/database/migrations/2026_06_10_000001_create_categories_table.php:14` |
| 120 | erd1_domain | products.category_id FK restrict | `backend/database/migrations/2026_06_10_000002_create_products_table.php:17` |
| 121 | erd1_domain | orders.user_id FK restrict | `backend/database/migrations/2026_06_10_000004_create_orders_table.php:17` |
| 122 | erd1_domain | orders.payment_reference UK | `backend/database/migrations/2026_06_18_162102_add_payment_reference_to_orders_table.php:20` |
| 123 | erd1_domain | order_items.product_id FK restrict | `backend/database/migrations/2026_06_10_000005_create_order_items_table.php:18` |
| 124 | erd1_domain, cd1_domain | Order minimal 1 item (validasi items min:1) | `backend/app/Http/Requests/QuoteRequest.php:13` |
| 125 | erd2_infra | personal_access_tokens (morphs tokenable, token UK) | `backend/database/migrations/2026_12_11_125913_create_personal_access_tokens_table.php:16` |
| 126 | erd2_infra | sessions.user_id tanpa FK | `backend/database/migrations/0001_01_01_000000_create_users_table.php:32` |
| 127 | erd2_infra | cache, cache_locks | `backend/database/migrations/0001_01_01_000001_create_cache_table.php:20` |
| 128 | erd2_infra | jobs, job_batches, failed_jobs | `backend/database/migrations/0001_01_01_000002_create_jobs_table.php:37` |
| 129 | cmp1, cmp3_backend | REST API /api/v1 | `backend/routes/api.php:16` |
| 130 | cmp1, cmp2_frontend | API Client: BASE_URL & Bearer token | `frontend/src/api/http.js:1` |
| 131 | cmp2_frontend | Router + guard | `frontend/src/router.js:61` |
| 132 | cmp2_frontend | Store auth: token di localStorage | `frontend/src/stores/auth.js:5` |
| 133 | cmp1, cmp3_backend | Berkas gambar di disk public | `backend/app/Models/Concerns/HasImage.php:24` |
| 134 | cmp3_backend | Middleware auth:sanctum, throttle, role | `backend/routes/api.php:29` |
| 135 | dp1 | postgres:16, port 55432:5432, volume pgdata | `compose.yaml:5` |
| 136 | dp1 | Port host 55432 | `compose.yaml:11` |
| 137 | dp1 | PHP ^8.3, Laravel ^13.8, Sanctum ^4.5 | `backend/composer.json:9` |
| 138 | dp1 | Vue ^3.5, Vite ^8.4, Tailwind ^4.3 | `frontend/package.json:11` |
| 139 | dp1 | php artisan serve :8000, storage:link | `README.md:88` |
| 140 | dp1 | Vite dev server :5173 | `README.md:94` |
| 141 | dp1 | VITE_API_URL ke :8000/api/v1 | `frontend/.env.example:2` |
| 142 | pk1_frontend | views -> api, composables -> api/stores | `frontend/src/composables/useCartQuote.js:2` |
| 143 | pk1_frontend | stores -> api | `frontend/src/stores/auth.js:2` |
| 144 | pk2_backend | Exports -> Services | `backend/app/Exports/SalesReportSpreadsheet.php:5` |
| 145 | pk2_backend | Services -> Models, Exceptions | `backend/app/Services/OrderService.php:8` |
| 146 | pk3_database | seeders -> Models | `backend/database/seeders/DatabaseSeeder.php:9` |
| 147 | pk3_database | factories -> Enums | `backend/database/factories/UserFactory.php:5` |
