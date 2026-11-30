"""Data tables and structured content for the Ruang Mode final report."""

from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
TEST_RESULTS = json.loads((BASE / "docs" / "test-results.json").read_text(encoding="utf-8"))


USE_CASES = [
    {
        "title": "Registrasi Akun",
        "actor": "Calon pelanggan",
        "desc": "Mendaftarkan akun baru sebagai pelanggan agar dapat mengakses katalog dan melakukan pembelian.",
        "pre": "Pengguna belum memiliki akun dan berada pada halaman registrasi.",
        "flow": "1. Pengguna membuka halaman /register.\n"
                "2. Pengguna mengisi nama, email, password, konfirmasi password, nomor telepon, dan alamat.\n"
                "3. Sistem memvalidasi kelengkapan data, format email, keunikan email, serta panjang password minimal 6 karakter.\n"
                "4. Sistem menyimpan pengguna baru dengan role customer dan password yang telah di-hash.\n"
                "5. Sistem melakukan login otomatis dan mengarahkan pengguna ke halaman toko (/store).",
        "alt": "Jika validasi gagal, sistem menampilkan pesan kesalahan pada field terkait. Jika email sudah terdaftar, sistem menolak registrasi dan meminta pengguna menggunakan email lain.",
        "post": "Akun pelanggan tersimpan di tabel users dan sesi login aktif.",
    },
    {
        "title": "Login dan Logout",
        "actor": "Pelanggan dan Admin",
        "desc": "Melakukan autentikasi untuk masuk ke sistem dan mengakhiri sesi dengan aman.",
        "pre": "Akun telah terdaftar dan pengguna belum dalam keadaan login.",
        "flow": "1. Pengguna membuka halaman /login.\n"
                "2. Pengguna mengisi email dan password, serta dapat memilih opsi \u201cIngat saya\u201d.\n"
                "3. Sistem memvalidasi input dan memeriksa kredensial melalui Auth::attempt.\n"
                "4. Jika valid, sistem meregenerasi session untuk mencegah session fixation.\n"
                "5. Admin diarahkan ke /dashboard, sedangkan pelanggan diarahkan ke /store.\n"
                "6. Untuk logout, pengguna mengirim POST /logout; sistem menghapus autentikasi, menginvalidasi session, dan meregenerasi token.",
        "alt": "Jika kredensial salah, sistem menampilkan pesan \u201cEmail atau password salah.\u201d Jika field kosong, sistem menampilkan pesan validasi.",
        "post": "Sesi login aktif atau berakhir, dan pengguna diarahkan ke halaman yang sesuai.",
    },
    {
        "title": "Melihat Katalog dan Mencari Produk",
        "actor": "Pelanggan",
        "desc": "Menelusuri produk aktif, mencari berdasarkan nama, dan memfilter berdasarkan kategori.",
        "pre": "Pelanggan sudah login.",
        "flow": "1. Pelanggan membuka /store.\n"
                "2. Sistem mengambil produk aktif beserta kategori, diurutkan dari yang terbaru, dengan pagination 12 produk per halaman.\n"
                "3. Sistem menampilkan empat produk unggulan (is_featured) dan daftar kategori aktif.\n"
                "4. Pelanggan memasukkan kata kunci pencarian atau memilih kategori.\n"
                "5. Sistem memfilter query dan menampilkan hasil yang sesuai.\n"
                "6. Pelanggan memilih produk untuk melihat detail.",
        "alt": "Jika pencarian tidak menemukan hasil, sistem tetap menampilkan halaman katalog dengan daftar kosong. Jika kategori tidak memiliki produk, daftar kosong ditampilkan.",
        "post": "Pelanggan melihat daftar produk atau halaman detail produk yang dipilih.",
    },
    {
        "title": "Mengelola Keranjang Belanja",
        "actor": "Pelanggan",
        "desc": "Menambahkan produk dengan varian ukuran/warna tertentu ke keranjang, mengubah jumlah, dan menghapus item.",
        "pre": "Pelanggan sudah login, produk aktif, dan stok mencukupi.",
        "flow": "1. Pelanggan membuka detail produk dan memilih ukuran, warna, serta jumlah.\n"
                "2. Pelanggan menekan tombol \u201cTambah ke Keranjang\u201d.\n"
                "3. Sistem memvalidasi jumlah minimal 1 dan maksimal sesuai stok produk.\n"
                "4. Sistem menyimpan item pada session cart dengan key {product_id}|{size}|{color}.\n"
                "5. Jika varian yang sama sudah ada, sistem menambahkan quantity; jika berbeda, sistem membuat item baru.\n"
                "6. Pelanggan dapat mengubah quantity atau menghapus item dari halaman /store/cart.",
        "alt": "Jika jumlah melebihi stok, sistem menampilkan pesan validasi dan item tidak ditambahkan. Jika keranjang kosong, halaman keranjang menampilkan keadaan kosong.",
        "post": "Session cart diperbarui dan subtotal ditampilkan secara real-time.",
    },
    {
        "title": "Melakukan Checkout dan Pembayaran",
        "actor": "Pelanggan",
        "desc": "Mengisi alamat pengiriman, memilih metode pembayaran, dan membuat pesanan dari item keranjang.",
        "pre": "Pelanggan sudah login, keranjang tidak kosong, dan alamat pengiriman tersedia.",
        "flow": "1. Pelanggan membuka /store/checkout.\n"
                "2. Sistem memeriksa keranjang; jika kosong, pelanggan diarahkan ke /store/cart dengan pesan \u201cKeranjang kosong!\u201d.\n"
                "3. Sistem menghitung subtotal, ongkos kirim tetap Rp15.000, dan total.\n"
                "4. Pelanggan mengisi alamat, catatan opsional, dan memilih metode transfer bank, e-wallet, atau COD.\n"
                "5. Sistem memvalidasi alamat (wajib), metode pembayaran, dan panjang catatan maksimal 500 karakter.\n"
                "6. Untuk transfer/e-wallet, sistem membuat referensi VA/TRX dan menetapkan status processing/paid; untuk COD, status pending/unpaid.\n"
                "7. Sistem menyimpan order dan snapshot item ke order_items, mengosongkan keranjang, lalu menampilkan konfirmasi pesanan.",
        "alt": "Jika input tidak valid, sistem kembali ke form dengan pesan kesalahan. Jika keranjang kosong, pesanan tidak dibuat.",
        "post": "Pesanan tersimpan, nomor pesanan dan referensi pembayaran ditampilkan, dan keranjang dikosongkan.",
    },
    {
        "title": "Melihat Riwayat dan Detail Pesanan",
        "actor": "Pelanggan",
        "desc": "Melihat daftar pesanan pribadi dan rincian item, alamat, pembayaran, serta timeline status.",
        "pre": "Pelanggan sudah login dan memiliki pesanan.",
        "flow": "1. Pelanggan membuka /store/orders.\n"
                "2. Sistem mengambil pesanan milik pengguna yang sedang login, diurutkan terbaru, 10 per halaman.\n"
                "3. Pelanggan memilih salah satu pesanan.\n"
                "4. Sistem memeriksa kepemilikan pesanan; jika bukan milik pengguna, sistem mengembalikan HTTP 403.\n"
                "5. Sistem menampilkan detail item, alamat, metode dan status pembayaran, referensi, total, serta timeline status.",
        "alt": "Jika belum ada pesanan, sistem menampilkan keadaan kosong. Jika pesanan bukan milik pengguna, akses ditolak dengan 403 Forbidden.",
        "post": "Informasi pesanan ditampilkan hanya kepada pemiliknya.",
    },
    {
        "title": "Mengelola Profil dan Password",
        "actor": "Pelanggan",
        "desc": "Memperbarui data profil dan mengganti password dengan verifikasi password lama.",
        "pre": "Pelanggan sudah login.",
        "flow": "1. Pelanggan membuka /store/profile.\n"
                "2. Pelanggan mengubah nama, nomor telepon, dan alamat, lalu menyimpan.\n"
                "3. Sistem memvalidasi nama wajib diisi, telepon maksimal 20 karakter, dan alamat maksimal 500 karakter.\n"
                "4. Untuk mengganti password, pelanggan mengisi password lama, password baru minimal 6 karakter, dan konfirmasi.\n"
                "5. Sistem memeriksa password lama dengan Hash::check, lalu menyimpan password baru yang sudah di-hash.",
        "alt": "Jika password lama salah, sistem menampilkan \u201cPassword saat ini salah.\u201d Jika konfirmasi tidak sama, sistem menampilkan pesan validasi.",
        "post": "Data profil atau password diperbarui dan pesan sukses ditampilkan.",
    },
    {
        "title": "Mengelola Dashboard",
        "actor": "Admin",
        "desc": "Memantau ringkasan operasional toko melalui statistik dan daftar pesanan terbaru.",
        "pre": "Admin sudah login dan memiliki role admin.",
        "flow": "1. Admin membuka /dashboard.\n"
                "2. Sistem menghitung total produk, total pesanan, total pendapatan dari pesanan berstatus paid, dan total pelanggan.\n"
                "3. Sistem menampilkan lima pesanan terbaru, lima kategori dengan produk terbanyak, dan empat produk dengan stok \u2264 10.\n"
                "4. Admin menggunakan tautan cepat untuk membuka modul kategori, produk, pesanan, atau laporan.",
        "alt": "Jika belum ada data, sistem menampilkan nilai nol atau daftar kosong tanpa error.",
        "post": "Admin memperoleh gambaran kondisi toko dan dapat melanjutkan ke modul pengelolaan.",
    },
    {
        "title": "Mengelola Kategori",
        "actor": "Admin",
        "desc": "Menambah, melihat, mengubah, mencari, dan menghapus kategori produk.",
        "pre": "Admin sudah login.",
        "flow": "1. Admin membuka /categories.\n"
                "2. Sistem menampilkan daftar kategori beserta jumlah produk, pencarian, dan pagination 10 per halaman.\n"
                "3. Admin membuka form tambah atau ubah kategori.\n"
                "4. Admin mengisi nama, deskripsi, gambar, dan status aktif.\n"
                "5. Sistem memvalidasi input, membuat slug otomatis, dan menyimpan gambar ke storage publik jika diunggah.\n"
                "6. Admin dapat menghapus kategori; relasi produk mengikuti aturan cascade pada migration.",
        "alt": "Jika nama kosong atau gambar tidak valid, sistem menampilkan pesan validasi. Penghapusan kategori memerlukan konfirmasi.",
        "post": "Data kategori tersimpan, diperbarui, atau dihapus.",
    },
    {
        "title": "Mengelola Produk",
        "actor": "Admin",
        "desc": "Mengelola katalog produk, termasuk harga, diskon, stok, varian, gambar, status aktif, dan produk unggulan.",
        "pre": "Admin sudah login dan kategori tersedia.",
        "flow": "1. Admin membuka /products.\n"
                "2. Sistem menampilkan daftar produk dengan pencarian nama/SKU, filter kategori, filter status, dan pagination 12.\n"
                "3. Admin membuka form tambah atau ubah produk.\n"
                "4. Admin mengisi nama, kategori, deskripsi, SKU unik, harga, harga diskon, stok, ukuran, warna, bahan, gambar, status aktif, dan status unggulan.\n"
                "5. Sistem memvalidasi input, termasuk harga diskon harus lebih kecil dari harga normal.\n"
                "6. Sistem membuat slug, menyimpan gambar jika ada, lalu menyimpan produk.\n"
                "7. Admin dapat melihat detail produk beserta item pesanan yang memuat produk tersebut, atau menghapus produk.",
        "alt": "Jika SKU sudah digunakan atau harga diskon tidak valid, sistem menolak penyimpanan dan menampilkan pesan validasi.",
        "post": "Data produk tersimpan, diperbarui, atau dihapus.",
    },
    {
        "title": "Mengelola Pelanggan",
        "actor": "Admin",
        "desc": "Mengelola data pelanggan yang tersimpan pada tabel users dengan role customer.",
        "pre": "Admin sudah login.",
        "flow": "1. Admin membuka /customers.\n"
                "2. Sistem menampilkan pelanggan dengan pencarian nama/email/telepon, jumlah pesanan, dan pagination 10.\n"
                "3. Admin menambah pelanggan dengan nama, email unik, password, telepon, dan alamat.\n"
                "4. Sistem menyimpan pengguna baru dengan role customer dan password yang di-hash.\n"
                "5. Admin dapat mengubah data pelanggan atau menghapusnya.",
        "alt": "Jika email sudah digunakan, sistem menampilkan pesan validasi. Jika data tidak ditemukan, sistem menampilkan halaman 404.",
        "post": "Data pelanggan tersimpan, diperbarui, atau dihapus.",
    },
    {
        "title": "Mengelola Pesanan",
        "actor": "Admin",
        "desc": "Melihat, mencari, membuat, memperbarui status, mengubah status pembayaran, dan menghapus pesanan.",
        "pre": "Admin sudah login.",
        "flow": "1. Admin membuka /orders.\n"
                "2. Sistem menampilkan semua pesanan dengan pencarian nomor pesanan/nama pelanggan, filter status pesanan, filter status pembayaran, dan pagination 10.\n"
                "3. Admin membuka detail pesanan untuk melihat pelanggan, item, alamat, catatan, referensi pembayaran, dan total.\n"
                "4. Admin dapat membuat pesanan manual untuk pelanggan; stok produk berkurang sesuai quantity.\n"
                "5. Admin memperbarui status pesanan melalui PATCH /orders/{order}/status.\n"
                "6. Jika status diubah menjadi cancelled dari status selain cancelled, sistem mengembalikan stok seluruh item.\n"
                "7. Admin memperbarui status pembayaran menjadi unpaid, paid, atau refunded.\n"
                "8. Admin dapat menghapus pesanan; stok item dikembalikan sebelum data dihapus.",
        "alt": "Jika status atau status pembayaran tidak valid, sistem menolak perubahan. Jika pesanan tidak ditemukan, sistem menampilkan 404.",
        "post": "Pesanan, status, pembayaran, dan stok diperbarui sesuai aksi admin.",
    },
    {
        "title": "Melihat Laporan dan Mengekspor Excel",
        "actor": "Admin",
        "desc": "Melihat laporan penjualan per periode dan mengunduh laporan dalam format .xlsx.",
        "pre": "Admin sudah login dan terdapat data pesanan berstatus paid.",
        "flow": "1. Admin membuka /reports dengan periode today, monthly, atau yearly.\n"
                "2. Sistem menghitung total pendapatan, total pesanan, dan rata-rata nilai order dari pesanan paid pada periode tersebut.\n"
                "3. Sistem menampilkan sepuluh produk terlaris, kategori terlaris, sepuluh pesanan terbaru, dan sepuluh produk dengan stok \u2264 10.\n"
                "4. Admin menekan tombol \u201cDownload Excel\u201d.\n"
                "5. Sistem membuat file .xlsx berisi ringkasan, produk terlaris, dan detail pesanan melalui PhpSpreadsheet, lalu mengirimkannya sebagai unduhan.",
        "alt": "Jika tidak ada data pada periode terpilih, laporan menampilkan nilai nol dan tabel kosong. Jika periode tidak dikenal, sistem menggunakan periode today.",
        "post": "Laporan ditampilkan di layar atau file Excel berhasil diunduh.",
    },
]


FUNCTIONAL_REQUIREMENTS = [
    ("FR-01", "Registrasi akun pelanggan dengan validasi email unik dan password minimal 6 karakter.", "Pelanggan", "Tinggi"),
    ("FR-02", "Login, logout, remember me, dan pengarahan otomatis berdasarkan role.", "Pelanggan, Admin", "Tinggi"),
    ("FR-03", "Katalog produk aktif dengan pencarian nama, filter kategori, dan pagination 12 produk.", "Pelanggan", "Tinggi"),
    ("FR-04", "Detail produk dengan harga normal/diskon, stok, SKU, bahan, serta pilihan ukuran dan warna.", "Pelanggan", "Tinggi"),
    ("FR-05", "Keranjang berbasis session dengan tambah, ubah quantity, hapus item, dan badge jumlah item.", "Pelanggan", "Tinggi"),
    ("FR-06", "Checkout dengan alamat, catatan, ongkir tetap, tiga metode pembayaran, dan pembuatan pesanan.", "Pelanggan", "Tinggi"),
    ("FR-07", "Riwayat dan detail pesanan pribadi dengan proteksi kepemilikan (403).", "Pelanggan", "Tinggi"),
    ("FR-08", "Pengelolaan profil dan penggantian password dengan verifikasi password lama.", "Pelanggan", "Sedang"),
    ("FR-09", "Dashboard admin dengan statistik penjualan, pesanan terbaru, kategori terpopuler, dan stok menipis.", "Admin", "Tinggi"),
    ("FR-10", "CRUD kategori dengan slug otomatis, gambar, status aktif, dan pencarian.", "Admin", "Sedang"),
    ("FR-11", "CRUD produk dengan SKU unik, harga diskon, stok, varian, gambar, status aktif, dan unggulan.", "Admin", "Tinggi"),
    ("FR-12", "CRUD pelanggan dengan email unik, password, nomor telepon, alamat, dan jumlah pesanan.", "Admin", "Sedang"),
    ("FR-13", "Pengelolaan pesanan: pencarian, filter, pesanan manual, update status, update pembayaran, hapus, dan otomasi stok.", "Admin", "Tinggi"),
    ("FR-14", "Laporan penjualan per periode dan ekspor Excel berisi ringkasan, produk terlaris, dan detail pesanan.", "Admin", "Tinggi"),
    ("FR-15", "Autentikasi, otorisasi role, validasi input, CSRF protection, dan proteksi data pesanan.", "Sistem", "Tinggi"),
]


NON_FUNCTIONAL_REQUIREMENTS = [
    ("NFR-01", "Performance", "Halaman katalog dan dashboard tampil wajar pada lingkungan demo lokal; katalog dibatasi 12 produk per halaman.", "Uji manual dan pengamatan waktu respons"),
    ("NFR-02", "Security", "Password di-hash, session diregenerasi setelah login, CSRF token aktif, middleware role, dan kepemilikan pesanan diperiksa.", "Pengujian 403, 419, dan pengecekan kode"),
    ("NFR-03", "Usability", "Navigasi konsisten, label berbahasa Indonesia, pesan sukses/error jelas, dan tata letak responsif.", "Telaah antarmuka dan pengujian browser"),
    ("NFR-04", "Compatibility", "Berjalan pada PHP 8.3+ dan browser modern (Chrome, Firefox, Edge).", "Uji pada Chrome dan telaah konfigurasi"),
    ("NFR-05", "Maintainability", "Struktur MVC, model Eloquent, migration, seeder, dan README memudahkan perawatan.", "Telaah kode dan struktur direktori"),
    ("NFR-06", "Portability", "SQLite sebagai default; MySQL/MariaDB dapat digunakan melalui konfigurasi .env.", "Telaah konfigurasi database"),
    ("NFR-07", "Data Integrity", "Email dan SKU unik, foreign key aktif, enum status konsisten, dan snapshot item pesanan.", "Telaah migration dan pengujian CRUD"),
    ("NFR-08", "Documentation", "Tersedia diagram UML, README, dan hasil pengujian yang dapat diikuti pengembang lain.", "Telaah dokumen proyek"),
]


HARDWARE_SOFTWARE = [
    ("1", "Laptop/PC pengembang", "Windows/Linux/macOS, RAM minimal 4 GB, ruang kosong 20 GB", "Pengembangan dan pengujian lokal"),
    ("2", "PHP", "PHP 8.3 atau lebih baru dengan ekstensi zip", "Runtime Laravel dan ekspor Excel"),
    ("3", "Composer", "Versi stabil terbaru", "Manajemen dependensi PHP"),
    ("4", "Node.js dan NPM", "Versi LTS", "Build aset Vite dan Tailwind CSS"),
    ("5", "Database", "SQLite 3 (default) atau MySQL 8/MariaDB", "Penyimpanan data"),
    ("6", "Browser", "Chrome, Firefox, atau Edge versi modern", "Antarmuka pelanggan dan admin"),
    ("7", "Web server", "php artisan serve atau Apache/Nginx", "Menjalankan aplikasi"),
    ("8", "Tools pendukung", "VS Code, Git, draw.io/PlantUML", "Pengembangan dan dokumentasi"),
]


ACTORS = [
    ("1", "Pelanggan", "Pengguna dengan role customer yang berbelanja melalui storefront.", "Registrasi, login, katalog, keranjang, checkout, pesanan, profil"),
    ("2", "Admin", "Pengguna dengan role admin yang mengelola operasional toko.", "Dashboard, kategori, produk, pelanggan, pesanan, laporan"),
]


USE_CASE_LIST = [
    ("UC-01", "Registrasi Akun", "Pelanggan", "Membuat akun baru"),
    ("UC-02", "Login dan Logout", "Pelanggan, Admin", "Masuk dan keluar dari sistem"),
    ("UC-03", "Melihat Katalog dan Mencari Produk", "Pelanggan", "Menelusuri produk aktif"),
    ("UC-04", "Mengelola Keranjang Belanja", "Pelanggan", "Menambah, mengubah, menghapus item"),
    ("UC-05", "Melakukan Checkout dan Pembayaran", "Pelanggan", "Membuat pesanan"),
    ("UC-06", "Melihat Riwayat dan Detail Pesanan", "Pelanggan", "Memantau pesanan"),
    ("UC-07", "Mengelola Profil dan Password", "Pelanggan", "Memperbarui data akun"),
    ("UC-08", "Mengelola Dashboard", "Admin", "Memantau ringkasan toko"),
    ("UC-09", "Mengelola Kategori", "Admin", "CRUD kategori"),
    ("UC-10", "Mengelola Produk", "Admin", "CRUD produk"),
    ("UC-11", "Mengelola Pelanggan", "Admin", "CRUD pelanggan"),
    ("UC-12", "Mengelola Pesanan", "Admin", "Memproses pesanan"),
    ("UC-13", "Melihat Laporan dan Mengekspor Excel", "Admin", "Evaluasi penjualan"),
]


CONTROLLERS = [
    ("1", "LoginController", "showLoginForm(), login(), logout()", "Menampilkan form login, memvalidasi kredensial, meregenerasi session, dan mengakhiri sesi."),
    ("2", "RegisterController", "showRegistrationForm(), register()", "Menampilkan form registrasi, memvalidasi data, membuat user customer, dan login otomatis."),
    ("3", "StoreController", "index(), show(), addToCart(), updateCart(), removeFromCart(), cart(), checkout(), placeOrder(), myOrders(), showOrder(), profile(), updateProfile(), changePassword()", "Mengelola seluruh alur storefront pelanggan dari katalog hingga profil."),
    ("4", "DashboardController", "index()", "Menghitung statistik dan menyiapkan data dashboard admin."),
    ("5", "CategoryController", "index(), create(), store(), edit(), update(), destroy()", "CRUD kategori, slug otomatis, upload gambar, dan pencarian."),
    ("6", "ProductController", "index(), create(), store(), show(), edit(), update(), destroy()", "CRUD produk, validasi harga diskon, filter, dan upload gambar."),
    ("7", "CustomerController", "index(), create(), store(), edit(), update(), destroy()", "CRUD pelanggan pada tabel users dengan role customer."),
    ("8", "OrderController", "index(), create(), store(), show(), updateStatus(), updatePayment(), destroy()", "Pengelolaan pesanan, pesanan manual, perubahan status, dan otomasi stok."),
    ("9", "ReportController", "index(), exportExcel(), applyPeriodFilter()", "Laporan per periode dan ekspor Excel melalui PhpSpreadsheet."),
]


INPUT_DOCUMENTS = [
    ("1", "Form registrasi", "Calon pelanggan", "Nama, email, password, konfirmasi password, nomor telepon, alamat", "Web", "Saat mendaftar"),
    ("2", "Form login", "Pelanggan/Admin", "Email, password, remember me", "Web", "Setiap sesi"),
    ("3", "Data checkout", "Pelanggan", "Alamat pengiriman, catatan, metode pembayaran", "Web", "Setiap pesanan"),
    ("4", "Form kategori", "Admin", "Nama, deskripsi, gambar, status aktif", "Web", "Saat CRUD"),
    ("5", "Form produk", "Admin", "Kategori, nama, SKU, harga, harga diskon, stok, ukuran, warna, bahan, gambar, status", "Web", "Saat CRUD"),
    ("6", "Form pelanggan", "Admin", "Nama, email, password, nomor telepon, alamat", "Web", "Saat CRUD"),
    ("7", "Form pesanan manual", "Admin", "Pelanggan, item, quantity, ukuran/warna, ongkir, diskon, pembayaran, alamat, catatan", "Web", "Saat pesanan manual"),
    ("8", "Filter laporan", "Admin", "Periode today/monthly/yearly", "Web", "Saat membuka laporan"),
]


OUTPUT_DOCUMENTS = [
    ("1", "Halaman konfirmasi pesanan", "Pelanggan", "Nomor pesanan, status, referensi pembayaran, item, alamat, total", "Web", "Setelah checkout"),
    ("2", "Riwayat dan detail pesanan", "Pelanggan", "Daftar pesanan, item, alamat, pembayaran, timeline status", "Web", "Saat membuka pesanan"),
    ("3", "Dashboard admin", "Admin", "Statistik, pesanan terbaru, kategori terpopuler, stok menipis", "Web", "Setiap membuka dashboard"),
    ("4", "Laporan penjualan", "Admin", "Ringkasan pendapatan, produk terlaris, kategori, pesanan terbaru, stok menipis", "Web", "Saat membuka laporan"),
    ("5", "File Excel", "Admin", "Ringkasan, produk terlaris, detail pesanan", "File .xlsx", "Saat menekan Download Excel"),
]


FILE_SPECS = {
    "users": [
        ("1", "id", "BIGINT", "20", "Primary key, auto increment"),
        ("2", "name", "VARCHAR", "255", "Nama lengkap pengguna"),
        ("3", "email", "VARCHAR", "255", "Email unik untuk login"),
        ("4", "role", "ENUM", "-", "admin atau customer; default customer"),
        ("5", "phone", "VARCHAR", "20", "Nomor telepon, nullable"),
        ("6", "address", "TEXT", "-", "Alamat, nullable"),
        ("7", "password", "VARCHAR", "255", "Hash password (bcrypt)"),
        ("8", "remember_token", "VARCHAR", "100", "Token remember me, nullable"),
        ("9", "created_at", "TIMESTAMP", "-", "Waktu data dibuat"),
        ("10", "updated_at", "TIMESTAMP", "-", "Waktu data diubah"),
    ],
    "categories": [
        ("1", "id", "BIGINT", "20", "Primary key, auto increment"),
        ("2", "name", "VARCHAR", "255", "Nama kategori"),
        ("3", "slug", "VARCHAR", "255", "Slug unik untuk URL"),
        ("4", "description", "TEXT", "-", "Deskripsi, nullable"),
        ("5", "image", "VARCHAR", "255", "Path/URL gambar, nullable"),
        ("6", "is_active", "BOOLEAN", "-", "Status aktif, default true"),
        ("7", "created_at", "TIMESTAMP", "-", "Waktu data dibuat"),
        ("8", "updated_at", "TIMESTAMP", "-", "Waktu data diubah"),
    ],
    "products": [
        ("1", "id", "BIGINT", "20", "Primary key, auto increment"),
        ("2", "category_id", "BIGINT", "20", "Foreign key ke categories.id, cascade"),
        ("3", "name", "VARCHAR", "255", "Nama produk"),
        ("4", "slug", "VARCHAR", "255", "Slug unik untuk URL"),
        ("5", "description", "TEXT", "-", "Deskripsi produk, nullable"),
        ("6", "sku", "VARCHAR", "255", "Kode SKU unik"),
        ("7", "price", "DECIMAL", "12,2", "Harga normal"),
        ("8", "sale_price", "DECIMAL", "12,2", "Harga diskon, nullable"),
        ("9", "stock", "INT", "-", "Jumlah stok, default 0"),
        ("10", "size", "VARCHAR", "100", "Daftar ukuran, nullable"),
        ("11", "color", "VARCHAR", "100", "Daftar warna, nullable"),
        ("12", "material", "VARCHAR", "100", "Bahan, nullable"),
        ("13", "image", "VARCHAR", "255", "Path/URL gambar, nullable"),
        ("14", "is_active", "BOOLEAN", "-", "Status jual, default true"),
        ("15", "is_featured", "BOOLEAN", "-", "Produk unggulan, default false"),
        ("16", "created_at", "TIMESTAMP", "-", "Waktu data dibuat"),
        ("17", "updated_at", "TIMESTAMP", "-", "Waktu data diubah"),
    ],
    "orders": [
        ("1", "id", "BIGINT", "20", "Primary key, auto increment"),
        ("2", "order_number", "VARCHAR", "255", "Nomor pesanan unik (ORD-...)"),
        ("3", "user_id", "BIGINT", "20", "Foreign key ke users.id, cascade"),
        ("4", "subtotal", "DECIMAL", "12,2", "Subtotal item sebelum ongkir/diskon"),
        ("5", "shipping_cost", "DECIMAL", "12,2", "Ongkos kirim, default 0"),
        ("6", "discount", "DECIMAL", "12,2", "Diskon, default 0"),
        ("7", "total", "DECIMAL", "12,2", "Total akhir"),
        ("8", "status", "ENUM", "-", "pending, processing, shipped, completed, cancelled"),
        ("9", "payment_method", "ENUM", "-", "transfer, cod, e-wallet"),
        ("10", "payment_status", "ENUM", "-", "unpaid, paid, refunded"),
        ("11", "payment_reference", "VARCHAR", "255", "Referensi VA/TRX, nullable"),
        ("12", "shipping_address", "TEXT", "-", "Alamat pengiriman, nullable"),
        ("13", "notes", "TEXT", "-", "Catatan pesanan, nullable"),
        ("14", "created_at", "TIMESTAMP", "-", "Waktu data dibuat"),
        ("15", "updated_at", "TIMESTAMP", "-", "Waktu data diubah"),
    ],
    "order_items": [
        ("1", "id", "BIGINT", "20", "Primary key, auto increment"),
        ("2", "order_id", "BIGINT", "20", "Foreign key ke orders.id, cascade"),
        ("3", "product_id", "BIGINT", "20", "Foreign key ke products.id, cascade"),
        ("4", "product_name", "VARCHAR", "255", "Snapshot nama produk saat checkout"),
        ("5", "price", "DECIMAL", "12,2", "Harga satuan saat checkout"),
        ("6", "quantity", "INT", "-", "Jumlah dibeli"),
        ("7", "subtotal", "DECIMAL", "12,2", "Harga x quantity"),
        ("8", "size", "VARCHAR", "100", "Ukuran yang dipilih, nullable"),
        ("9", "color", "VARCHAR", "100", "Warna yang dipilih, nullable"),
        ("10", "created_at", "TIMESTAMP", "-", "Waktu data dibuat"),
        ("11", "updated_at", "TIMESTAMP", "-", "Waktu data diubah"),
    ],
}


CODE_STRUCTURES = [
    ("1", "Nomor pesanan", "ORD-{unik}", "ORD-6AEB69259BC6B", "Dibuat otomatis oleh model event Order::creating menggunakan uniqid()."),
    ("2", "SKU produk", "{kode kategori}-{nomor}", "BW-001, BP-001, DR-001, JO-001, AK-001", "Konvensi pada seeder; SKU wajib unik di tabel products."),
    ("3", "Slug kategori/produk", "huruf kecil, tanda hubung", "blouse-floral-premium", "Dibuat dengan Str::slug() dari nama."),
    ("4", "Referensi transfer", "VA-YYYYMMDD-XXXXXXXX", "VA-20261104-B5B3A6CE", "Simulasi Virtual Account untuk metode transfer."),
    ("5", "Referensi e-wallet", "TRX-YYYYMMDD-XXXXXXXX", "TRX-20261104-1A2B3C4D", "Simulasi Transaction ID untuk metode e-wallet."),
    ("6", "Key keranjang", "{product_id}|{size}|{color}", "1|L|Floral Pink", "Membedakan item berdasarkan varian."),
]


TEST_GROUPS = [
    ("Autentikasi dan Registrasi", [1, 2, 3, 4, 20, 21, 22, 26, 28, 51],
     "Pengujian Black Box Modul Autentikasi dan Registrasi"),
    ("Katalog dan Keranjang", [5, 6, 7, 8, 9, 10, 11],
     "Pengujian Black Box Modul Katalog dan Keranjang"),
    ("Checkout dan Pesanan", [12, 13, 14, 23, 24, 15, 16],
     "Pengujian Black Box Modul Checkout dan Pesanan"),
    ("Profil, Validasi, dan Keamanan", [18, 19, 25, 17, 27, 50],
     "Pengujian Black Box Modul Profil, Validasi, dan Keamanan"),
    ("Dashboard dan Kategori", [29, 30, 31, 32],
     "Pengujian Black Box Modul Dashboard dan Kategori"),
    ("Produk", [33, 34, 35, 36],
     "Pengujian Black Box Modul Produk"),
    ("Pelanggan", [37, 38, 39, 40],
     "Pengujian Black Box Modul Pelanggan"),
    ("Pesanan", [41, 42, 43, 44, 45],
     "Pengujian Black Box Modul Pesanan"),
    ("Laporan", [46, 47, 48, 49],
     "Pengujian Black Box Modul Laporan"),
]


MAINTENANCE_PLAN = [
    ("Corrective", "Memperbaiki bug fungsional, error 500, tautan rusak, dan kesalahan validasi yang ditemukan setelah implementasi.", "Insidental", "Developer"),
    ("Adaptive", "Menyesuaikan aplikasi dengan perubahan versi PHP/Laravel, browser, atau kebutuhan integrasi baru.", "3\u20136 bulan", "Developer"),
    ("Perfective", "Menambah fitur baru, meningkatkan tampilan, dan mengoptimalkan query berdasarkan umpan balik pengguna.", "Sesuai backlog", "Tim pengembang"),
    ("Preventive", "Backup database, review log, patch keamanan, dan rekonsiliasi stok/laporan secara berkala.", "Harian/mingguan/bulanan", "Admin dan developer"),
]
