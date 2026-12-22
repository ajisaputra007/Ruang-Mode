"""Tabel jejak diagram -> elemen -> file:baris (commit dd925ba).

Setiap baris dicari dengan pola teks di file sumber, sehingga nomor baris
selalu dihitung ulang dari kode, bukan diketik tangan. Pola yang tidak
ditemukan membuat skrip gagal.

Keluaran: TRACE.md dan trace.json (dipakai build_docx.js untuk LAMPIRAN).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

B = "backend/"
F = "frontend/src/"
API = B + "routes/api.php"
APP = B + "bootstrap/app.php"
ASP = B + "app/Providers/AppServiceProvider.php"
OS = B + "app/Services/OrderService.php"
SR = B + "app/Services/SalesReport.php"
SRS = B + "app/Exports/SalesReportSpreadsheet.php"
AC = B + "app/Http/Controllers/Api/AuthController.php"
CC = B + "app/Http/Controllers/Api/CartController.php"
PCAT = B + "app/Http/Controllers/Api/CategoryController.php"
PPRD = B + "app/Http/Controllers/Api/ProductController.php"
AOC = B + "app/Http/Controllers/Api/Account/OrderController.php"
APC = B + "app/Http/Controllers/Api/Account/ProfileController.php"
ADC = B + "app/Http/Controllers/Api/Admin/DashboardController.php"
AKC = B + "app/Http/Controllers/Api/Admin/CategoryController.php"
APD = B + "app/Http/Controllers/Api/Admin/ProductController.php"
ACU = B + "app/Http/Controllers/Api/Admin/CustomerController.php"
AOR = B + "app/Http/Controllers/Api/Admin/OrderController.php"
ARC = B + "app/Http/Controllers/Api/Admin/ReportController.php"
MW = B + "app/Http/Middleware/EnsureUserHasRole.php"
M = B + "app/Models/"
E = B + "app/Enums/"
MIG = B + "database/migrations/"
ROUTER = F + "router.js"
AUTH = F + "stores/auth.js"
CART = F + "stores/cart.js"
HTTP = F + "api/http.js"
APIJS = F + "api/index.js"

# (diagram, elemen, file, pola regex[, pola jangkar sebelum])
T = [
    # ---------- Use case ----------
    ("uc_all, uc_tamu", "Melihat katalog / detail produk (publik)", API, r"Route::get\('products', "),
    ("uc_all, uc_tamu", "Mengelola keranjang (localStorage)", CART, r"STORAGE_KEY = "),
    ("uc_tamu", "«include» Memeriksa harga dan stok", API, r"Route::post\('cart/quote'"),
    ("uc_tamu", "«extend» Mencari, memfilter, mengurutkan", PPRD, r"\$request->validate\(\["),
    ("uc_all, uc_tamu", "Mendaftar akun", API, r"Route::post\('register'"),
    ("uc_all, uc_pelanggan, uc_admin_a", "Masuk (login)", API, r"Route::post\('login'"),
    ("uc_all, uc_pelanggan, uc_admin_a", "Keluar (logout)", API, r"Route::post\('auth/logout'"),
    ("uc_all, uc_pelanggan, uc_admin_a", "Mengubah profil (semua user login)", API, r"Route::put\('account/profile'"),
    ("uc_all, uc_pelanggan, uc_admin_a", "Mengubah password (semua user login)", API, r"Route::put\('account/password'"),
    ("uc_admin_a", "Admin dapat membuka Profil dari tata letak toko", F + "layouts/StoreLayout.vue", r"account\.profile"),
    ("uc_pelanggan", "Checkout pesanan (role:customer)", API, r"Route::post\('orders', \[AccountOrderController"),
    ("uc_pelanggan", "Melihat riwayat pesanan", API, r"Route::get\('orders', \[AccountOrderController"),
    ("uc_pelanggan", "«extend» Melihat detail pesanan", API, r"Route::get\('orders/\{order\}', \[AccountOrderController"),
    ("uc_admin_a", "Melihat dashboard", API, r"Route::get\('dashboard'"),
    ("uc_admin_a", "Mengelola kategori / produk / pelanggan", API, r"Route::apiResource\('categories'"),
    ("uc_admin_b", "Melihat daftar dan detail pesanan; Membuat pesanan manual", API, r"Route::apiResource\('orders'"),
    ("uc_admin_b", "«extend» Mengubah status pesanan", API, r"Route::patch\('orders/\{order\}/status'"),
    ("uc_admin_b", "«extend» Mengubah status pembayaran", API, r"Route::patch\('orders/\{order\}/payment'"),
    ("uc_admin_b", "«extend» Menghapus pesanan (hanya Dibatalkan)", OS, r"public function delete\("),
    ("uc_admin_b", "Melihat laporan penjualan", API, r"Route::get\('reports', "),
    ("uc_admin_b", "«extend» Mengekspor laporan Excel", API, r"Route::get\('reports/export'"),
    ("uc_admin_b", "«include» Memeriksa harga dan stok (pratinjau pesanan manual)", F + "views/admin/OrderCreateView.vue", r"catalogApi\.quote"),
    # ---------- Activity & sequence: Tamu ----------
    ("ad_T1, sd_T1", "GET /categories -> kategori aktif + jumlah produk", PCAT, r"public function index"),
    ("ad_T1, sd_T1", "GET /products (search, category, featured, sort, per_page<=48)", PPRD, r"public function index"),
    ("ad_T1, sd_T1", "Scope available(): produk & kategori aktif", M + "Product.php", r"public function scopeAvailable"),
    ("ad_T1, sd_T1", "Urutkan Terbaru / Harga terendah / Harga tertinggi", F + "views/store/CatalogView.vue", r"useQueryFilters\("),
    ("ad_T1, sd_T1", "Pesan \"Produk tidak ditemukan\"", F + "views/store/CatalogView.vue", r"Produk tidak ditemukan"),
    ("ad_T2, sd_T2", "GET /products/{slug} + maks. 4 produk terkait", PPRD, r"public function show"),
    ("ad_T2, sd_T2", "404 \"Data atau endpoint tidak ditemukan.\"", APP, r"Data atau endpoint tidak ditemukan"),
    ("ad_T2", "\"Produk ini sedang habis...\"", F + "views/store/ProductView.vue", r"Produk ini sedang habis"),
    ("ad_T3a, sd_T3a", "Tambah ke keranjang / Beli sekarang", F + "views/store/ProductView.vue", r"function addToCart"),
    ("ad_T3a, sd_T3a", "cart.add(): gabung jumlah bila varian sama", CART, r"add\("),
    ("ad_T3b, sd_T3b", "Hitung ulang keranjang setiap isi berubah", F + "composables/useCartQuote.js", r"catalogApi\.quote\(cart\.payload\(\)\)"),
    ("ad_T3b, sd_T3b", "CartController::quote", CC, r"public function quote"),
    ("ad_T3b, sd_T3b, sd_P3a, sd_A7a", "OrderService::quote (cek aktif, varian, stok, ongkir)", OS, r"public function quote"),
    ("ad_T3b", "\"Perbaiki item yang bermasalah sebelum checkout.\"", F + "views/store/CartView.vue", r"Perbaiki item yang bermasalah"),
    ("ad_T3b", "Tujuan checkout: login dulu bila belum masuk", F + "views/store/CartView.vue", r"const checkoutTarget"),
    ("ad_T4, sd_T4", "throttle:auth 10/menit -> 429", ASP, r"RateLimiter::for\('auth'"),
    ("ad_T4, sd_T4", "AuthController::register (role Customer, 201)", AC, r"public function register"),
    ("ad_T4", "Validasi No. HP 8-14 digit", B + "app/Http/Requests/Auth/RegisterRequest.php", r"No\. HP harus berupa angka"),
    ("ad_T4, sd_T4, sd_P1, sd_A1", "createToken('spa')", AC, r"createToken\('spa'\)"),
    # ---------- Pelanggan ----------
    ("ad_P1, sd_P1, ad_A1, sd_A1", "AuthController::login, 422 \"Email atau password salah.\"", AC, r"Email atau password salah"),
    ("ad_P1, sd_P1", "setSession(): token di localStorage", AUTH, r"localStorage\.setItem\(TOKEN_KEY"),
    ("ad_P1, sd_P1, ad_A1, sd_A1", "Tujuan setelah login (redirect / peran)", F + "views/store/LoginView.vue", r"function redirectTarget"),
    ("ad_A1, sd_A1", "beforeEach: belum login -> /masuk?redirect", ROUTER, r"if \(to\.meta\.auth && !user\)"),
    ("ad_A1", "beforeEach: peran berbeda -> halaman sesuai peran", ROUTER, r"if \(to\.meta\.role && user\?\.role !== to\.meta\.role\)"),
    ("ad_P2, sd_P2, ad_A2, sd_A2", "AuthController::logout (hapus token aktif, 204)", AC, r"public function logout"),
    ("ad_P2, sd_P2, ad_A2, sd_A2", "logout(): galat API diabaikan, clearSession, cart.clear()", AUTH, r"async logout"),
    ("ad_P2, sd_P2", "Pelanggan diarahkan ke Beranda", F + "layouts/StoreLayout.vue", r"router\.push\(\{ name: 'home' \}\)"),
    ("ad_A2, sd_A2", "Admin diarahkan ke halaman Masuk", F + "layouts/AdminLayout.vue", r"router\.push\(\{ name: 'login' \}\)"),
    ("ad_P3, sd_P3a", "POST /account/orders -> checkout (201)", AOC, r"public function store"),
    ("ad_P3, sd_P3a", "CheckoutRequest (alamat 10-500, metode)", B + "app/Http/Requests/Account/CheckoutRequest.php", r"shipping_address"),
    ("ad_P3, sd_P3a, sm1_order, sm2_payment", "Status awal: online -> Diproses/Sudah Bayar; COD -> Menunggu/Belum Bayar", OS, r"'status' => \$method->isOnline\(\)"),
    ("ad_P3, sd_P3a", "Referensi VA-/TRX-", OS, r"private function paymentReference"),
    ("ad_P3, sd_P3a, sd_A7b", "Kunci baris produk dulu (lockForUpdate), baru cek stok", OS, r"\$quote = \$this->quote\(\$items, lockProducts: true\)"),
    ("ad_P3, sd_P3a, sd_A7b", "ensureOrderable() -> 422 items.N", OS, r"private function ensureOrderable"),
    ("sd_P3b, sd_A7b", "Simpan pesanan, item, kurangi stok", OS, r"\$line\['product'\]->decrement\('stock'"),
    ("sd_P3b", "Nomor pesanan ORD-Ymd-XXXXXX", M + "Order.php", r"order_number \?\?="),
    ("ad_P3, sd_P3a", "cart.clear() dan \"Pesanan berhasil dibuat.\"", F + "views/store/CheckoutView.vue", r"cart\.clear\(\)"),
    ("ad_P4, sd_P4", "Riwayat: paginate(10)", AOC, r"paginate\(10\)"),
    ("ad_P4, sd_P4", "Detail hanya pesanan milik sendiri (404)", AOC, r"public function show"),
    ("ad_P5, sd_P5", "ProfileController::update", APC, r"public function update"),
    ("ad_P5, sd_P5", "\"Profil diperbarui.\"", F + "views/account/ProfileView.vue", r"Profil diperbarui"),
    ("ad_P6, sd_P6", "ProfileController::updatePassword (keluarkan sesi lain)", APC, r"whereKeyNot"),
    ("ad_P6, sd_P6", "PasswordRequest (current_password, confirmed, different)", B + "app/Http/Requests/Account/PasswordRequest.php", r"current_password"),
    ("ad_P6, sd_P6", "Password min. 6, huruf + angka", ASP, r"Password::min\(6\)"),
    # ---------- Admin ----------
    ("ad_A1..A11", "Middleware role:admin -> 403", MW, r"Anda tidak memiliki akses"),
    ("ad_A3, sd_A3", "DashboardController (statistik, 5 pesanan terbaru, stok menipis)", ADC, r"public function __invoke"),
    ("ad_A3, sd_A3", "Ambang stok menipis = 10", B + "config/shop.php", r"low_stock_threshold"),
    ("ad_A4a, sd_A4a", "Simpan kategori + gambar", AKC, r"private function save"),
    ("ad_A4a, sd_A5a", "replaceImage(): simpan file baru, hapus lama", M + "Concerns/HasImage.php", r"public function replaceImage"),
    ("ad_A4a, sd_A4a, sd_A5a", "Slug unik (HasUniqueSlug)", M + "Concerns/HasUniqueSlug.php", r"static::saving"),
    ("ad_A4b, sd_A4b", "Hapus kategori ditolak 409 bila masih berisi produk", AKC, r"Kategori masih memiliki produk"),
    ("ad_A4b, sd_A4b", "Konfirmasi \"Hapus kategori ...?\"", F + "views/admin/CategoryListView.vue", r"confirmAndRun\(`Hapus kategori"),
    ("ad_A5a, sd_A5a", "ProductRequest: harga diskon < harga normal", B + "app/Http/Requests/Admin/ProductRequest.php", r"Harga diskon harus lebih kecil"),
    ("ad_A5b, sd_A5b", "Hapus produk ditolak 409 bila pernah dipesan", APD, r"Produk sudah pernah dipesan"),
    ("ad_A6a, sd_A6a", "Tambah pelanggan (role Customer, 201)", ACU, r"public function store"),
    ("ad_A6a, sd_A6a", "Edit: password kosong tidak diubah", ACU, r"if \(empty\(\$data\['password'\]\)\)"),
    ("ad_A6b, sd_A6b", "Hapus pelanggan ditolak 409 bila punya pesanan", ACU, r"Pelanggan memiliki riwayat pesanan"),
    ("ad_A6b", "Tombol Hapus nonaktif bila orders_count > 0", F + "views/admin/CustomerListView.vue", r"orders_count > 0"),
    ("ad_A7, sd_A7a", "Pratinjau harga lewat /cart/quote", F + "views/admin/OrderCreateView.vue", r"catalogApi\.quote"),
    ("ad_A7, sd_A7b", "Admin OrderController::store (201)", AOR, r"public function store"),
    ("ad_A7, sd_A7b", "createManual(): Menunggu / Belum Bayar, tanpa referensi", OS, r"public function createManual"),
    ("ad_A7, sd_A7b", "Diskon <= subtotal + ongkir", OS, r"Diskon tidak boleh melebihi"),
    ("ad_A7", "\"Pesanan dibuat dan stok dikurangi.\"", F + "views/admin/OrderCreateView.vue", r"Pesanan dibuat dan stok dikurangi"),
    ("ad_A8, sd_A8a, sm1_order", "changeStatus(): kunci pesanan, cek transisi -> 409", OS, r"public function changeStatus"),
    ("ad_A8, sd_A8b, sm1_order", "Dibatalkan -> kembalikan stok", OS, r"private function restoreStock"),
    ("ad_A8, sd_A8b, sm1_order, sm2_payment", "Selesai: non-COD belum lunas ditolak; COD ditandai Sudah Bayar", OS, r"Konfirmasi pembayaran sebelum menyelesaikan"),
    ("ad_A8, sm1_order, cd2_enum", "Transisi status pesanan (nextStatuses)", E + "OrderStatus.php", r"public function nextStatuses"),
    ("ad_A8, ad_A9", "Konfirmasi ubah status/pembayaran; \"Pesanan diperbarui.\"", F + "views/admin/OrderDetailView.vue", r"async function change"),
    ("ad_A9, sd_A9, sm2_payment", "changePaymentStatus() + pesan 409", OS, r"public function changePaymentStatus"),
    ("ad_A9, sd_A9, sm2_payment", "allowedPaymentStatuses(): lunas jika tidak batal, refund jika batal", M + "Order.php", r"public function allowedPaymentStatuses"),
    ("sm2_payment, cd2_enum", "Transisi pembayaran (nextStatuses)", E + "PaymentStatus.php", r"public function nextStatuses"),
    ("ad_A10, sd_A10, sm1_order, sm2_payment", "Hapus hanya pesanan Dibatalkan -> 409", OS, r"Batalkan pesanan terlebih dahulu"),
    ("ad_A10, sd_A10", "Tombol hapus hanya tampil saat Dibatalkan", F + "views/admin/OrderDetailView.vue", r"Hapus pesanan</button>"),
    ("ad_A10, sd_A10, erd1_domain", "order_items ikut terhapus (cascade)", MIG + "2026_06_10_000005_create_order_items_table.php", r"onDelete\('cascade'\)"),
    ("ad_A11, sd_A11", "ReportController::index (default Hari ini)", ARC, r"private function report"),
    ("ad_A11, sd_A11, cd4_report", "Hanya pesanan Sudah Bayar dalam periode", SR, r"private function paidOrders"),
    ("ad_A11, sd_A11", "Ekspor: Laporan_Penjualan_{periode}_{tanggal}.xlsx", SRS, r"Laporan_Penjualan_"),
    ("ad_A11", "Pilihan periode Hari ini / Bulan ini / Tahun ini", F + "views/admin/ReportView.vue", r"const periods"),
    # ---------- Kelas ----------
    ("cd1_domain", "Category 1 - 0..* Product", M + "Category.php", r"public function products"),
    ("cd1_domain", "Product 1 - 0..* OrderItem", M + "Product.php", r"public function orderItems"),
    ("cd1_domain", "Order 1 ◆- 1..* OrderItem", M + "Order.php", r"public function items"),
    ("cd1_domain", "User 1 - 0..* Order", M + "User.php", r"public function orders"),
    ("cd1_domain", "User: password tersembunyi (Hidden)", M + "User.php", r"#\[Hidden"),
    ("cd1_domain, cd2_enum", "Atribut enum pada Order (casts)", M + "Order.php", r"'status' => OrderStatus::class"),
    ("cd2_enum", "PaymentMethod: isOnline, referencePrefix", E + "PaymentMethod.php", r"public function referencePrefix"),
    ("cd2_enum, cd4_report", "ReportPeriod: range()", E + "ReportPeriod.php", r"public function range"),
    ("cd2_enum", "UserRole admin / customer", E + "UserRole.php", r"case Customer"),
    ("cd3_service", "Admin\\OrderController -orders: OrderService", AOR, r"private readonly OrderService \$orders"),
    ("cd3_service", "BusinessRuleViolation -> HTTP 409", APP, r"BusinessRuleViolation \$e"),
    ("cd4_report", "SalesReportSpreadsheet -report: SalesReport", SRS, r"private readonly SalesReport \$report"),
    ("cd4_report", "SalesReport::lowStockProducts (static) dipakai Dashboard", ADC, r"SalesReport::lowStockProducts"),
    ("cd5_ctrl_store", "Controller publik & akun", API, r"// ---------- Publik ----------"),
    ("cd6_ctrl_admin", "EnsureUserHasRole::handle", MW, r"public function handle"),
    ("cd6_ctrl_admin", "Alias middleware role", APP, r"'role' =>"),
    # ---------- ERD ----------
    ("erd1_domain", "users (email UK)", MIG + "0001_01_01_000000_create_users_table.php", r"->unique\(\)"),
    ("erd1_domain", "users.role, phone, address", MIG + "2026_06_13_100000_add_role_to_users_table.php", r"enum\('role'"),
    ("erd1_domain", "categories (slug UK) + image", MIG + "2026_06_10_000001_create_categories_table.php", r"slug'\)->unique"),
    ("erd1_domain", "products.category_id FK restrict", MIG + "2026_06_10_000002_create_products_table.php", r"foreignId\('category_id'\)"),
    ("erd1_domain", "orders.user_id FK restrict", MIG + "2026_06_10_000004_create_orders_table.php", r"foreignId\('user_id'\)"),
    ("erd1_domain", "orders.payment_reference UK", MIG + "2026_06_18_162102_add_payment_reference_to_orders_table.php", r"payment_reference'\)->nullable\(\)->unique"),
    ("erd1_domain", "order_items.product_id FK restrict", MIG + "2026_06_10_000005_create_order_items_table.php", r"foreignId\('product_id'\)"),
    ("erd1_domain, cd1_domain", "Order minimal 1 item (validasi items min:1)", B + "app/Http/Requests/QuoteRequest.php", r"'items' =>"),
    ("erd2_infra", "personal_access_tokens (morphs tokenable, token UK)", MIG + "2026_12_11_125913_create_personal_access_tokens_table.php", r"morphs\('tokenable'\)"),
    ("erd2_infra", "sessions.user_id tanpa FK", MIG + "0001_01_01_000000_create_users_table.php", r"foreignId\('user_id'\)->nullable\(\)->index\(\)"),
    ("erd2_infra", "cache, cache_locks", MIG + "0001_01_01_000001_create_cache_table.php", r"Schema::create\('cache_locks'"),
    ("erd2_infra", "jobs, job_batches, failed_jobs", MIG + "0001_01_01_000002_create_jobs_table.php", r"Schema::create\('failed_jobs'"),
    # ---------- Komponen, deployment, paket ----------
    ("cmp1, cmp3_backend", "REST API /api/v1", API, r"Route::prefix\('v1'\)"),
    ("cmp1, cmp2_frontend", "API Client: BASE_URL & Bearer token", HTTP, r"BASE_URL"),
    ("cmp2_frontend", "Router + guard", ROUTER, r"router\.beforeEach"),
    ("cmp2_frontend", "Store auth: token di localStorage", AUTH, r"TOKEN_KEY"),
    ("cmp1, cmp3_backend", "Berkas gambar di disk public", M + "Concerns/HasImage.php", r"Storage::disk\('public'\)"),
    ("cmp3_backend", "Middleware auth:sanctum, throttle, role", API, r"Route::middleware\('auth:sanctum'\)"),
    ("dp1", "postgres:16, port 55432:5432, volume pgdata", "compose.yaml", r"image: postgres:16"),
    ("dp1", "Port host 55432", "compose.yaml", r"55432:5432"),
    ("dp1", "PHP ^8.3, Laravel ^13.8, Sanctum ^4.5", B + "composer.json", r'"php": '),
    ("dp1", "Vue ^3.5, Vite ^8.4, Tailwind ^4.3", "frontend/package.json", r'"vue": '),
    ("dp1", "php artisan serve :8000, storage:link", "README.md", r"php artisan storage:link"),
    ("dp1", "Vite dev server :5173", "README.md", r"### 3\. Frontend \(http://localhost:5173\)"),
    ("dp1", "VITE_API_URL ke :8000/api/v1", "frontend/.env.example", r"VITE_API_URL"),
    ("pk1_frontend", "views -> api, composables -> api/stores", F + "composables/useCartQuote.js", r"import \{ catalogApi \} from '@/api'"),
    ("pk1_frontend", "stores -> api", AUTH, r"from '@/api'"),
    ("pk2_backend", "Exports -> Services", SRS, r"use App\\Services\\SalesReport"),
    ("pk2_backend", "Services -> Models, Exceptions", OS, r"use App\\Exceptions\\BusinessRuleViolation"),
    ("pk3_database", "seeders -> Models", B + "database/seeders/DatabaseSeeder.php", r"use App\\Models"),
    ("pk3_database", "factories -> Enums", B + "database/factories/UserFactory.php", r"use App\\Enums"),
]


def find(path, pattern):
    text = (ROOT / path).read_text(encoding="utf-8").splitlines()
    rx = re.compile(pattern)
    for i, line in enumerate(text, 1):
        if rx.search(line):
            return i
    return None


def main():
    rows, missing = [], []
    for diag, elem, path, pat in T:
        n = find(path, pat)
        if n is None:
            missing.append((diag, elem, path, pat))
            continue
        rows.append({"diagram": diag, "elemen": elem, "file": path, "baris": n})
    if missing:
        for m in missing:
            print("TIDAK DITEMUKAN:", m)
        sys.exit(1)
    here = Path(__file__).resolve().parent
    (here / "trace.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    md = ["# Tabel Jejak Diagram -> Kode (commit dd925ba)", "",
          "Nomor baris dihitung ulang oleh `trace.py` dari kode sumber.", "",
          "| No | Diagram | Elemen | File:baris |", "|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        md.append(f"| {i} | {r['diagram']} | {r['elemen'].replace('|', '/')} | `{r['file']}:{r['baris']}` |")
    (here / "TRACE.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(len(rows), "baris jejak")


if __name__ == "__main__":
    main()
