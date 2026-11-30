"""BAB III, daftar pustaka, and lampiran for the Ruang Mode final report."""

from __future__ import annotations

import sys

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

sys.stdout.reconfigure(encoding="utf-8")

from _report_helpers import (
    add_code_block,
    add_note_box,
    add_source,
    add_table,
    add_table_caption,
    body,
    bullet,
    heading1,
    heading2,
    heading3,
    list_item,
    _force_run_font,
)
from _report_data import TEST_RESULTS
from _report_build import REFERENCES, new_state, table


def bab3(doc, state):
    heading1(doc, "BAB III\n\u00a0PENUTUP", page_break=True)
    heading2(doc, "3.1 Kesimpulan")
    body(doc, "Berdasarkan analisis, perancangan, implementasi, dan pengujian yang telah dilakukan, dapat disimpulkan bahwa aplikasi FashionStore berhasil dirancang sebagai sistem informasi e-commerce fashion berbasis website untuk studi kasus Ruang Mode. Aplikasi menyatukan katalog produk, keranjang, checkout, pembayaran simulasi, pesanan, pengelolaan data master, dan laporan penjualan dalam satu basis data. Dengan demikian, permasalahan data yang tersebar dan pencatatan manual dapat dikurangi melalui satu sumber data yang terintegrasi.")
    body(doc, "Aplikasi menyediakan dua antarmuka yang saling melengkapi. Storefront pelanggan mendukung registrasi, login, pencarian dan filter produk, pemilihan varian ukuran dan warna, keranjang berbasis session, checkout dengan ongkir tetap Rp15.000, tiga metode pembayaran simulasi, riwayat pesanan, detail pesanan, serta pengelolaan profil dan password. Panel admin mendukung dashboard statistik, pengelolaan kategori, produk, pelanggan, dan pesanan, pembuatan pesanan manual, pembaruan status pesanan dan pembayaran, otomasi pengurangan serta pengembalian stok, dan ekspor laporan ke Excel.")
    body(doc, "Perancangan sistem dimodelkan menggunakan UML yang mencakup use case diagram, activity diagram, class diagram, sequence diagram, ERD, dan LRS. Terdapat 13 use case utama, lima tabel basis data utama, dan sembilan controller yang membagi tanggung jawab aplikasi secara jelas. Struktur kode seperti nomor pesanan otomatis, SKU unik, slug, referensi VA/TRX, dan key keranjang varian diterapkan untuk menjaga konsistensi data dan memudahkan penelusuran.")
    body(doc, "Pengujian black box terhadap 51 skenario menunjukkan seluruh skenario sesuai harapan. Pengujian mencakup autentikasi, katalog, keranjang, checkout, pesanan, keamanan, profil, validasi, panel admin, dan laporan. Bukti penting meliputi penolakan akses pesanan milik pengguna lain dengan HTTP 403, penolakan POST tanpa token CSRF dengan HTTP 419, pengembalian stok dari 78 menjadi 80 setelah pembatalan, dan keberhasilan ekspor Excel berukuran 6.856 byte dengan signature PK. Hasil ini menunjukkan bahwa fungsi utama aplikasi berjalan sesuai kebutuhan yang telah dirumuskan.")
    body(doc, "Meskipun demikian, aplikasi masih memiliki keterbatasan. Pembayaran online berupa simulasi dan belum terhubung ke payment gateway nyata. Checkout pelanggan memvalidasi stok, tetapi belum mengurangi stok secara otomatis; pengurangan stok baru dilakukan pada pesanan manual admin. Aplikasi juga belum memiliki notifikasi email atau WhatsApp, integrasi pengiriman, kupon diskon, ulasan produk, dan pengujian beban. Keterbatasan tersebut perlu dipahami agar hasil perancangan tidak ditafsirkan sebagai sistem produksi yang lengkap.")
    body(doc, "Dari sisi akademik, proyek ini menunjukkan penerapan proses rekayasa perangkat lunak dari analisis kebutuhan hingga pengujian dalam satu siklus pengembangan. Penggunaan Laravel, Blade, Tailwind CSS, SQLite, PhpSpreadsheet, dan PlantUML memberikan pengalaman praktis dalam membangun aplikasi web terintegrasi. Dokumentasi yang disusun juga dapat menjadi referensi bagi pengembangan sistem serupa pada usaha fashion skala kecil dan menengah.")

    heading2(doc, "3.2 Saran")
    body(doc, "Berdasarkan kesimpulan dan keterbatasan yang telah diuraikan, penulis memberikan beberapa saran untuk pengembangan dan pemanfaatan sistem selanjutnya.")
    list_item(doc, "**Integrasi payment gateway dan pengiriman.** Aplikasi dapat dikembangkan dengan integrasi penyedia pembayaran dan jasa pengiriman agar status pembayaran, nomor resi, dan biaya kirim dapat diproses secara nyata, bukan simulasi.")
    list_item(doc, "**Otomasi stok pada checkout pelanggan.** Stok sebaiknya dikurangi atau direservasi pada saat pesanan pelanggan dibuat, dengan mekanisme transaksi dan penguncian data untuk mencegah overselling ketika beberapa pesanan masuk bersamaan.")
    list_item(doc, "**Notifikasi dan komunikasi pelanggan.** Penambahan notifikasi email atau WhatsApp untuk konfirmasi pesanan, perubahan status, dan pengingat pembayaran akan mengurangi ketergantungan pada komunikasi manual.")
    list_item(doc, "**Pengujian yang lebih menyeluruh.** Pengujian perlu dilanjutkan dengan UAT formal bersama pengguna, pengujian lintas browser, pengujian beban, pengujian keamanan, dan pengujian regresi otomatis menggunakan PHPUnit atau alat serupa.")
    list_item(doc, "**Peningkatan keamanan dan audit.** Untuk penggunaan produksi, disarankan menambahkan verifikasi dua faktor untuk admin, pencatatan audit trail, pembatasan percobaan login, dan pengelolaan hak akses yang lebih granular.")
    list_item(doc, "**Pengembangan fitur pemasaran.** Fitur kupon diskon, wishlist, ulasan produk, rekomendasi produk, dan program loyalitas dapat meningkatkan keterlibatan pelanggan serta nilai transaksi.")
    list_item(doc, "**Infrastruktur produksi.** Penggunaan MySQL atau PostgreSQL, penyimpanan objek untuk gambar, backup otomatis, pemantauan aplikasi, dan pipeline deployment akan meningkatkan keandalan sistem ketika digunakan di luar lingkungan demo.")
    list_item(doc, "**Pelatihan dan dokumentasi pengguna.** Admin dan staf toko perlu memperoleh pelatihan penggunaan panel admin, prosedur perubahan status pesanan, dan rekonsiliasi stok agar sistem dapat dimanfaatkan secara konsisten.")


def daftar_pustaka(doc):
    heading1(doc, "DAFTAR PUSTAKA", page_break=True)
    for prefix, italic, suffix in REFERENCES:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(1.27)
        p.paragraph_format.first_line_indent = Cm(-1.27)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(6)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        _force_run_font(p.add_run(prefix), "Times New Roman", 11.5, False, False)
        _force_run_font(p.add_run(italic), "Times New Roman", 11.5, False, True)
        _force_run_font(p.add_run(suffix), "Times New Roman", 11.5, False, False)


def lampiran(doc, state):
    heading1(doc, "LAMPIRAN", page_break=True)

    # Lampiran A
    p = doc.add_paragraph(style="Judul Lampiran")
    _force_run_font(p.add_run("Lampiran A  Dokumentasi Pengujian"), "Times New Roman", 12, True)
    body(doc, "Lampiran ini merangkum bukti hasil pengujian black box yang dijalankan pada 5 November 2026. Seluruh bukti diambil dari dokumen docs/test-results.json dan log pengujian docs/_test_run.log. Basis data dicadangkan sebelum pengujian dan dipulihkan setelah pengujian sehingga akun serta pesanan uji tidak lagi berada pada basis data demonstrasi saat laporan ini disusun.")
    a_state = new_state("A", "A")
    rows = [
        ("1", "Login dengan password salah", "Email rina@email.com, password salah", "Pesan \u201cEmail atau password salah.\u201d tampil"),
        ("2", "Pencarian produk", "Kata kunci \u201cBlouse\u201d", "Blouse Floral Premium tampil beserta harga diskon"),
        ("3", "Perhitungan keranjang", "3 unit \u00d7 Rp228.000 + ongkir Rp15.000", "Subtotal Rp684.000; total Rp699.000"),
        ("4", "Checkout transfer bank", "Metode Transfer Bank", "ORD-6AEB6B5B3A930; processing/paid; VA-20261104-B5B3A6CE"),
        ("5", "Checkout COD", "Metode COD", "ORD-6AEB6B5C99587; pending/unpaid; tanpa referensi"),
        ("6", "Pesanan manual admin", "Pelanggan ID 9, 2 unit produk", "ORD-6AEB6B5F96796; stok 80 \u2192 78"),
        ("7", "Pembatalan pesanan", "PATCH status cancelled", "Status cancelled; stok kembali 80"),
        ("8", "Akses pesanan pengguna lain", "GET /store/orders/3 sebagai Rina", "HTTP 403 Forbidden"),
        ("9", "Akses panel admin oleh pelanggan", "GET /dashboard sebagai pelanggan", "HTTP 403 Forbidden"),
        ("10", "POST tanpa token CSRF", "POST /login tanpa _token", "HTTP 419"),
        ("11", "Ekspor laporan Excel", "GET /reports/export-excel?period=monthly", "HTTP 200; 6.856 byte; prefix PK"),
    ]
    table(doc, a_state, "Bukti Hasil Pengujian Black Box",
          ["No", "Skenario", "Test Case", "Hasil Pengamatan"],
          rows, [0.8, 3.6, 4.6, 5.5],
          font_size=8.5,
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True,
          source="Sumber: docs/test-results.json dan docs/_test_run.log (2026)")

    # Lampiran B
    p = doc.add_paragraph(style="Judul Lampiran")
    p.paragraph_format.page_break_before = True
    _force_run_font(p.add_run("Lampiran B  Dokumentasi Riset dan Struktur Proyek"), "Times New Roman", 12, True)
    body(doc, "Lampiran ini mendokumentasikan struktur direktori, daftar route, dan langkah menjalankan aplikasi. Informasi disusun dari README, routes/web.php, dan struktur proyek yang digunakan pada saat pengembangan. Dokumentasi ini bertujuan memudahkan pengembang berikutnya memahami letak komponen utama aplikasi.")
    add_code_block(doc, "Ruang-Mode/\n+-- app/\n|   +-- Http/\n|   |   +-- Controllers/\n|   |   |   +-- Auth/LoginController.php\n|   |   |   +-- Auth/RegisterController.php\n|   |   |   +-- CategoryController.php\n|   |   |   +-- CustomerController.php\n|   |   |   +-- DashboardController.php\n|   |   |   +-- OrderController.php\n|   |   |   +-- ProductController.php\n|   |   |   +-- ReportController.php\n|   |   |   +-- StoreController.php\n|   |   +-- Middleware/AdminMiddleware.php\n|   +-- Models/\n|       +-- Category.php, Customer.php, Order.php\n|       +-- OrderItem.php, Product.php, User.php\n+-- database/\n|   +-- migrations/\n|   +-- seeders/DatabaseSeeder.php\n+-- resources/views/\n|   +-- auth/, categories/, customers/, layouts/\n|   +-- orders/, products/, reports/, store/\n+-- routes/web.php\n+-- docs/ (diagram, screenshot, hasil pengujian)")
    b_state = new_state("B", "B")
    route_rows = [
        ("1", "GET", "/login", "Menampilkan form login"),
        ("2", "POST", "/login", "Memproses autentikasi"),
        ("3", "GET", "/register", "Menampilkan form registrasi"),
        ("4", "POST", "/register", "Membuat akun pelanggan"),
        ("5", "POST", "/logout", "Mengakhiri sesi"),
        ("6", "GET", "/", "Mengarahkan pengguna sesuai role"),
        ("7", "GET", "/store", "Menampilkan katalog produk"),
        ("8", "GET", "/store/product/{product}", "Menampilkan detail produk"),
        ("9", "POST", "/store/cart/add/{product}", "Menambah item ke keranjang"),
        ("10", "GET", "/store/cart", "Menampilkan keranjang"),
        ("11", "POST", "/store/cart/update", "Memperbarui quantity item"),
        ("12", "DELETE", "/store/cart/{id}", "Menghapus item keranjang"),
        ("13", "GET", "/store/checkout", "Menampilkan form checkout"),
        ("14", "POST", "/store/order", "Membuat pesanan"),
        ("15", "GET", "/store/orders", "Menampilkan riwayat pesanan"),
        ("16", "GET", "/store/orders/{order}", "Menampilkan detail pesanan"),
        ("17", "GET", "/store/profile", "Menampilkan profil"),
        ("18", "PUT", "/store/profile", "Memperbarui profil"),
        ("19", "PUT", "/store/profile/password", "Mengganti password"),
        ("20", "GET", "/dashboard", "Menampilkan dashboard admin"),
        ("21", "GET/POST/PUT/DELETE", "/categories", "CRUD kategori"),
        ("22", "GET/POST/PUT/DELETE", "/products", "CRUD produk"),
        ("23", "GET/POST/PUT/DELETE", "/customers", "CRUD pelanggan"),
        ("24", "GET/POST/PUT/DELETE", "/orders", "CRUD pesanan"),
        ("25", "PATCH", "/orders/{order}/status", "Memperbarui status pesanan"),
        ("26", "PATCH", "/orders/{order}/payment", "Memperbarui status pembayaran"),
        ("27", "GET", "/reports", "Menampilkan laporan penjualan"),
        ("28", "GET", "/reports/export-excel", "Mengunduh laporan Excel"),
    ]
    table(doc, b_state, "Daftar Route Utama Aplikasi",
          ["No", "Method", "URI", "Aksi"],
          route_rows, [0.8, 3.8, 5.8, 4.1],
          font_size=8.5,
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True,
          source="Sumber: routes/web.php (2026)")
    body(doc, "Langkah menjalankan aplikasi pada lingkungan lokal adalah sebagai berikut.")
    list_item(doc, "Pastikan PHP 8.3 atau lebih baru beserta ekstensi zip, Composer, Node.js, dan NPM telah terpasang.")
    list_item(doc, "Jalankan composer install untuk memasang dependensi PHP.")
    list_item(doc, "Salin .env.example menjadi .env, lalu jalankan php artisan key:generate.")
    list_item(doc, "Buat berkas database/database.sqlite, lalu jalankan php artisan migrate --seed.")
    list_item(doc, "Jalankan npm install dan npm run build untuk membangun aset frontend.")
    list_item(doc, "Jalankan php artisan serve, lalu buka http://127.0.0.1:8000 pada browser.")
    list_item(doc, "Login menggunakan akun demo yang tercantum pada Lampiran C.")

    # Lampiran C
    p = doc.add_paragraph(style="Judul Lampiran")
    p.paragraph_format.page_break_before = True
    _force_run_font(p.add_run("Lampiran C  Data Demo dan Akun Pengujian"), "Times New Roman", 12, True)
    body(doc, "Aplikasi menyediakan akun demo dan data awal melalui seeder. Seluruh akun demo menggunakan password yang sama, yaitu password. Akun admin digunakan untuk mengakses panel pengelolaan, sedangkan akun pelanggan digunakan untuk menguji alur belanja. Tabel C.1 merangkum akun demo, dan Tabel C.2 merangkum data awal yang dihasilkan seeder.")
    c_state = new_state("C", "C")
    accounts = [
        ("1", "Admin", "admin@fashionstore.id", "password", "Akses seluruh panel admin"),
        ("2", "Pelanggan", "rina@email.com", "password", "Uji alur belanja dan pesanan"),
        ("3", "Pelanggan", "ahmad@email.com", "password", "Uji alur belanja"),
        ("4", "Pelanggan", "siti@email.com", "password", "Uji alur belanja"),
        ("5", "Pelanggan", "budi@email.com", "password", "Uji alur belanja"),
        ("6", "Pelanggan", "dewi@email.com", "password", "Uji alur belanja"),
        ("7", "Pelanggan", "raka@email.com", "password", "Uji alur belanja"),
    ]
    table(doc, c_state, "Akun Demo Aplikasi",
          ["No", "Role", "Email", "Password", "Penggunaan"],
          accounts, [0.8, 2.0, 5.0, 2.2, 4.5],
          font_size=8.5,
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True,
          source="Sumber: README.md dan DatabaseSeeder.php (2026)")
    table(doc, c_state, "Ringkasan Data Awal Seeder",
          ["No", "Data", "Jumlah", "Keterangan"],
          [
              ("1", "Pengguna", "7", "1 admin dan 6 pelanggan"),
              ("2", "Kategori", "5", "Baju Wanita, Baju Pria, Dress, Jaket & Outer, Aksesoris"),
              ("3", "Produk", "13", "Mencakup produk unggulan dan produk dengan stok terbatas"),
              ("4", "Pesanan contoh", "8", "Berbagai status pesanan dan pembayaran"),
              ("5", "Item pesanan", "\u2014", "Mengikuti jumlah item pada pesanan contoh"),
          ],
          [0.8, 3.4, 2.0, 8.3],
          font_size=8.5,
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True,
          source="Sumber: README.md dan DatabaseSeeder.php (2026)")
    add_note_box(doc, "Catatan data.", "Jumlah pesanan pada basis data demonstrasi dapat berbeda dari data awal seeder karena aktivitas pengujian dan pengambilan tangkapan layar. Data awal seeder tetap menjadi acuan untuk instalasi baru melalui perintah php artisan migrate --seed.")