"""BAB II content for the Ruang Mode final report."""

from __future__ import annotations

import sys

from docx.enum.text import WD_ALIGN_PARAGRAPH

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
)
from _report_data import (
    ACTORS,
    CODE_STRUCTURES,
    CONTROLLERS,
    FILE_SPECS,
    FUNCTIONAL_REQUIREMENTS,
    HARDWARE_SOFTWARE,
    INPUT_DOCUMENTS,
    MAINTENANCE_PLAN,
    NON_FUNCTIONAL_REQUIREMENTS,
    OUTPUT_DOCUMENTS,
    TEST_GROUPS,
    TEST_RESULTS,
    USE_CASES,
    USE_CASE_LIST,
)
from _report_build import (
    PROBLEMS,
    SCREENSHOTS,
    SHOTS,
    UI_LIST,
    figure,
    table,
)


def bab2(doc, state):
    heading1(doc, "BAB II\n\u00a0PROJECT REPORT", page_break=True)

    heading2(doc, "2.1 Analisa Sistem Berjalan")
    heading3(doc, "2.1.1 Tinjauan Perusahaan")
    body(doc, "Ruang Mode merupakan usaha fashion yang menjadi objek studi kasus dalam perancangan sistem ini. Usaha ini bergerak pada penjualan pakaian dan aksesoris dengan lima kategori utama, yaitu Baju Wanita, Baju Pria, Dress, Jaket & Outer, dan Aksesoris. Berdasarkan data demonstrasi aplikasi, terdapat 13 produk dengan rentang harga Rp95.000 sampai Rp520.000, stok yang bervariasi, serta empat produk unggulan yang ditampilkan pada beranda toko. Produk memiliki atribut ukuran, warna, dan bahan yang berbeda sehingga pengelolaan varian menjadi bagian penting dari proses penjualan.")
    body(doc, "Karena profil resmi perusahaan tidak tersedia dalam dokumen proyek, sejarah dan struktur organisasi pada subbab ini disusun sebagai asumsi studi kasus. Asumsi dibangun dari karakteristik data aplikasi, kategori produk yang dijual, serta pembagian fungsi operasional yang lazim pada usaha fashion skala kecil dan menengah. Dengan keterbatasan tersebut, laporan ini tidak mengklaim adanya badan hukum, alamat kantor, atau jumlah karyawan resmi tertentu. Pembaca perlu memperhatikan keterangan ini agar tidak menafsirkan data sebagai profil perusahaan yang terverifikasi.")

    heading3(doc, "1. Sejarah Perusahaan")
    body(doc, "Ruang Mode diposisikan sebagai usaha fashion yang tumbuh dari penjualan produk secara langsung dan melalui media sosial. Seiring meningkatnya permintaan, pengelola mulai menghadapi kesulitan dalam menyampaikan informasi produk, memeriksa ketersediaan stok, mencatat pesanan, dan merekap penjualan. Percakapan dengan pelanggan, foto produk, dan catatan pesanan tersebar pada beberapa kanal sehingga data sulit dicari kembali ketika dibutuhkan.")
    body(doc, "Perkembangan usaha mendorong kebutuhan akan kanal penjualan yang lebih terstruktur. Pelanggan membutuhkan katalog yang dapat diakses kapan saja, informasi harga dan stok yang jelas, serta kepastian status pesanan. Pengelola membutuhkan pusat data untuk mengelola kategori, produk, pelanggan, pesanan, pembayaran, dan laporan. Kebutuhan tersebut menjadi dasar perancangan FashionStore sebagai sistem e-commerce berbasis website yang menyatukan seluruh proses tersebut dalam satu platform.")
    body(doc, "Dalam konteks tugas akhir, Ruang Mode tidak hanya dipandang sebagai tempat penjualan, tetapi juga sebagai kasus untuk menerapkan proses analisis, perancangan, dan pengujian sistem informasi. Data produk dan pesanan digunakan sebagai data demonstrasi, sedangkan kebutuhan fungsional disusun dari proses bisnis yang diamati pada aplikasi dan dokumentasi proyek. Pendekatan ini memungkinkan perancangan sistem dilakukan secara realistis tanpa mengabaikan keterbatasan akses terhadap data internal perusahaan.")

    heading3(doc, "2. Struktur Organisasi")
    body(doc, "Struktur organisasi Ruang Mode pada Gambar 2.1 disusun sebagai asumsi studi kasus. Struktur ini menggambarkan pembagian fungsi operasional yang relevan dengan sistem, bukan struktur formal perusahaan. Pemilik atau manajer toko berada pada posisi tertinggi dan bertanggung jawab terhadap kebijakan produk, harga, serta evaluasi penjualan. Admin operasional dan penjualan online mengelola pesanan, pembayaran, dan koordinasi dengan pelanggan. Staf gudang dan pengemasan menangani persiapan barang, sedangkan customer service menangani pertanyaan, keluhan, dan tindak lanjut pesanan.")
    figure(doc, state, "org-structure.png", "Struktur Organisasi Ruang Mode (Asumsi Studi Kasus)",
           source="Sumber: Asumsi studi kasus, diolah penulis (2026)", max_w=14.0, max_h=7.0)
    body(doc, "Pembagian peran tersebut memengaruhi kebutuhan sistem. Pemilik membutuhkan laporan penjualan dan stok menipis untuk mengambil keputusan restock. Admin operasional membutuhkan pengelolaan pesanan, status pembayaran, dan stok. Staf gudang membutuhkan informasi item dan varian yang jelas agar tidak terjadi kesalahan pengemasan. Customer service membutuhkan riwayat pesanan dan status terkini agar dapat menjawab pertanyaan pelanggan dengan cepat. Oleh karena itu, rancangan antarmuka admin menempatkan informasi pesanan, item, alamat, dan status pada halaman detail yang mudah diakses.")

    heading2(doc, "2.1.2 Proses Bisnis")
    body(doc, "Proses bisnis berjalan pada Ruang Mode dimulai ketika pelanggan melihat katalog produk melalui media sosial atau tautan yang dibagikan. Pelanggan kemudian menanyakan ketersediaan ukuran, warna, dan stok melalui chat atau telepon. Admin memeriksa stok dan harga secara manual, mengirimkan informasi rekening, lalu menunggu bukti transfer. Setelah bukti pembayaran diterima, admin memverifikasi pembayaran, mencatat pesanan pada buku atau spreadsheet, menyiapkan barang, dan mengirimkannya. Pelanggan memberikan konfirmasi penerimaan, sedangkan admin memperbarui catatan dan menyusun laporan penjualan secara berkala.")
    body(doc, "Alur tersebut memiliki ketergantungan yang tinggi pada komunikasi manual. Setiap pertanyaan pelanggan membutuhkan pemeriksaan data, setiap pembayaran membutuhkan verifikasi, dan setiap pesanan membutuhkan pencatatan ganda. Ketika jumlah pesanan bertambah, admin berisiko salah membaca stok, terlambat membalas, atau lupa memperbarui status. Selain itu, laporan penjualan tidak dapat disajikan secara real time karena harus menunggu rekapitulasi. Tabel 2.1 merangkum masalah utama pada proses bisnis berjalan beserta dampak dan kebutuhan solusinya.")
    table(doc, state, "Identifikasi Masalah pada Proses Bisnis Berjalan",
          ["No", "Aspek", "Kondisi Saat Ini", "Dampak", "Kebutuhan Solusi"],
          PROBLEMS, [0.9, 2.4, 4.9, 3.2, 3.1],
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True,
          source="Sumber: Hasil analisis proses bisnis, diolah penulis (2026)")
    body(doc, "Berdasarkan identifikasi tersebut, sistem usulan diarahkan pada penyatuan data dan otomasi alur kerja. Katalog produk, varian, stok, pesanan, pembayaran, dan laporan ditempatkan dalam satu basis data. Pelanggan memperoleh akses mandiri untuk mencari produk, menambahkan item ke keranjang, melakukan checkout, dan memantau pesanan. Admin memperoleh panel untuk mengelola data master, memproses pesanan, memperbarui status, dan mengunduh laporan. Dengan demikian, proses bisnis tidak lagi bergantung pada pencatatan manual yang terpisah-pisah.")
    body(doc, "Proses bisnis usulan juga mempertimbangkan pembatasan akses. Pelanggan hanya dapat melihat katalog dan pesanan miliknya sendiri, sedangkan admin dapat mengakses seluruh data operasional. Pemisahan ini penting karena data pesanan memuat alamat, nomor telepon, dan riwayat pembelian yang bersifat pribadi. Middleware role dan pemeriksaan kepemilikan pesanan menjadi kontrol dasar agar informasi tidak diakses pihak yang tidak berwenang.")

    heading2(doc, "2.1.3 Activity Diagram")
    body(doc, "Activity diagram digunakan untuk menggambarkan alur aktivitas, keputusan, dan perubahan keadaan pada proses bisnis. Diagram disusun menggunakan notasi Unified Modeling Language (UML) dengan swimlane untuk membedakan aktivitas pelanggan, admin, dan sistem (Object Management Group, 2017). Pada subbab ini disajikan satu activity diagram proses bisnis berjalan dan enam activity diagram sistem usulan yang merepresentasikan alur utama aplikasi.")

    heading3(doc, "1. Proses Bisnis Berjalan (As-Is)")
    body(doc, "Activity diagram as-is pada Gambar 2.2 memperlihatkan ketergantungan pada komunikasi manual. Pelanggan melihat katalog, menanyakan ketersediaan, memesan melalui chat atau telepon, dan melakukan transfer. Admin memeriksa stok, mengirim nomor rekening, memverifikasi bukti transfer, mencatat pesanan, menyiapkan barang, serta menyusun laporan secara manual. Percabangan \u201cStok tersedia?\u201d menunjukkan bahwa proses berhenti ketika stok tidak mencukupi, tetapi tidak ada mekanisme otomatis untuk memperbarui katalog atau memberi tahu pelanggan lain.")
    figure(doc, state, "activity-as-is.png", "Activity Diagram Proses Bisnis Berjalan (As-Is)",
           source="Sumber: Hasil analisis proses bisnis, diolah penulis (2026)", max_h=19.0)

    heading3(doc, "2. Registrasi dan Login")
    body(doc, "Activity diagram registrasi dan login pada Gambar 2.3 menggambarkan dua alur yang saling berkaitan. Pada registrasi, pelanggan mengisi nama, email, password, konfirmasi password, nomor telepon, dan alamat. Sistem memvalidasi kelengkapan data serta keunikan email. Jika valid, sistem menyimpan pengguna dengan role customer, melakukan login otomatis, dan mengarahkan pelanggan ke halaman toko. Pada login, sistem memeriksa kredensial melalui Auth::attempt, meregenerasi session, lalu mengarahkan admin ke dashboard dan pelanggan ke halaman toko. Jika kredensial salah, sistem menampilkan pesan \u201cEmail atau password salah.\u201d")
    figure(doc, state, "activity-register-login.png", "Activity Diagram Registrasi dan Login",
           source="Sumber: Dokumentasi penulis (2026)", max_h=19.0)

    heading3(doc, "3. Belanja dan Checkout")
    body(doc, "Activity diagram belanja dan checkout pada Gambar 2.4 menunjukkan alur dari katalog hingga pesanan dibuat. Pelanggan mencari produk, memilih kategori, membuka detail, memilih ukuran dan warna, lalu menambahkan item ke keranjang. Sistem memvalidasi quantity terhadap stok dan menyimpan item pada session cart dengan key product_id, size, dan color. Pada checkout, sistem memeriksa apakah keranjang kosong, menghitung subtotal, ongkos kirim tetap Rp15.000, dan total, kemudian menampilkan form alamat serta metode pembayaran. Jika input valid, sistem membuat referensi VA atau TRX untuk pembayaran online, menetapkan status processing/paid, atau menetapkan pending/unpaid untuk COD, menyimpan order dan order_items, mengosongkan keranjang, dan menampilkan konfirmasi.")
    figure(doc, state, "activity-shopping.png", "Activity Diagram Belanja dan Checkout",
           source="Sumber: Dokumentasi penulis (2026)", max_h=19.0)

    heading3(doc, "4. Riwayat dan Detail Pesanan")
    body(doc, "Activity diagram riwayat dan detail pesanan pada Gambar 2.5 menekankan aspek keamanan data. Sistem mengambil pesanan milik pengguna yang sedang login, menampilkannya dengan pagination 10 pesanan per halaman, lalu memeriksa kepemilikan ketika pelanggan membuka detail. Jika pesanan bukan milik pengguna, sistem mengembalikan HTTP 403 Forbidden. Jika pesanan valid, sistem menampilkan item, alamat, metode dan status pembayaran, referensi, total, serta timeline status.")
    figure(doc, state, "activity-order-history.png", "Activity Diagram Riwayat dan Detail Pesanan",
           source="Sumber: Dokumentasi penulis (2026)", max_w=12.0, max_h=13.0)

    heading3(doc, "5. Pengelolaan Produk")
    body(doc, "Activity diagram pengelolaan produk pada Gambar 2.6 menggambarkan aktivitas admin dalam mencari, memfilter, menambah, mengubah, dan menghapus produk. Sistem memvalidasi input, termasuk keunikan SKU dan harga diskon yang harus lebih kecil dari harga normal. Jika valid, sistem membuat slug, menyimpan gambar bila ada, dan menampilkan pesan sukses. Alur ini juga mencakup konfirmasi sebelum penghapusan agar data tidak hilang akibat kesalahan klik.")
    figure(doc, state, "activity-admin-product.png", "Activity Diagram Pengelolaan Produk",
           source="Sumber: Dokumentasi penulis (2026)", max_h=19.0)

    heading3(doc, "6. Pengelolaan Pesanan")
    body(doc, "Activity diagram pengelolaan pesanan pada Gambar 2.7 memperlihatkan empat aksi utama admin, yaitu membuat pesanan manual, memperbarui status pesanan, memperbarui status pembayaran, dan menghapus pesanan. Pada pembuatan pesanan manual, sistem menghitung subtotal dan total, mengurangi stok produk, lalu menyimpan order dan order_items. Pada perubahan status menjadi cancelled dari status selain cancelled, sistem mengembalikan stok seluruh item. Pada penghapusan pesanan, sistem juga mengembalikan stok sebelum data dihapus. Mekanisme ini menjaga konsistensi stok ketika pesanan dibatalkan atau dihapus.")
    figure(doc, state, "activity-admin-order.png", "Activity Diagram Pengelolaan Pesanan",
           source="Sumber: Dokumentasi penulis (2026)", max_h=19.0)

    heading3(doc, "7. Laporan Penjualan dan Ekspor Excel")
    body(doc, "Activity diagram laporan penjualan pada Gambar 2.8 menunjukkan alur admin memilih periode, sistem mengambil pesanan dengan payment_status paid, memfilter berdasarkan periode, lalu menghitung total pendapatan, jumlah pesanan, dan rata-rata nilai order. Sistem juga menyiapkan sepuluh produk terlaris, kategori terlaris, sepuluh pesanan terbaru, dan produk dengan stok kurang dari atau sama dengan sepuluh. Jika admin memilih ekspor, sistem menyusun workbook berisi ringkasan, produk terlaris, dan detail pesanan, kemudian mengirimkan file .xlsx melalui PhpSpreadsheet.")
    figure(doc, state, "activity-report.png", "Activity Diagram Laporan Penjualan dan Ekspor Excel",
           source="Sumber: Dokumentasi penulis (2026)", max_h=19.0)

    heading2(doc, "2.1.4 Spesifikasi Dokumen Masukan")
    body(doc, "Dokumen masukan merupakan data yang dimasukkan pengguna ke dalam sistem dan menjadi dasar pemrosesan. Pada FashionStore, dokumen masukan utama meliputi form registrasi, login, checkout, kategori, produk, pelanggan, pesanan manual, dan filter laporan. Setiap dokumen memiliki sumber, atribut, media, dan waktu penggunaan yang berbeda. Tabel 2.2 merangkum spesifikasi dokumen masukan tersebut.")
    table(doc, state, "Spesifikasi Dokumen Masukan",
          ["No", "Dokumen", "Sumber", "Data yang Dimasukkan", "Media", "Waktu"],
          INPUT_DOCUMENTS, [0.8, 3.2, 2.2, 5.0, 1.4, 1.9],
          font_size=8.5,
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True)

    heading2(doc, "2.1.5 Spesifikasi Dokumen Keluaran")
    body(doc, "Dokumen keluaran merupakan informasi yang dihasilkan sistem untuk pelanggan atau admin. Keluaran tidak hanya berupa halaman web, tetapi juga file Excel yang dapat diunduh. Tabel 2.3 merangkum dokumen keluaran beserta pengguna, informasi yang disajikan, media, dan waktu penyajiannya.")
    table(doc, state, "Spesifikasi Dokumen Keluaran",
          ["No", "Dokumen", "Pengguna", "Informasi yang Disajikan", "Media", "Waktu"],
          OUTPUT_DOCUMENTS, [0.8, 3.0, 2.0, 6.0, 1.3, 1.4],
          font_size=8.5,
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True)

    heading2(doc, "2.2 Analisa Kebutuhan Sistem")
    heading3(doc, "2.2.1 Analisa Kebutuhan")
    body(doc, "Analisis kebutuhan dilakukan melalui tiga pendekatan. Pertama, observasi terhadap perilaku aplikasi untuk memastikan alur katalog, keranjang, checkout, pesanan, dan panel admin berjalan sesuai rancangan. Kedua, telaah dokumen proyek yang mencakup README, routes/web.php, controller, model, migration, dan seeder. Ketiga, studi literatur mengenai e-commerce, rekayasa perangkat lunak, Laravel, perancangan antarmuka, dan pengujian perangkat lunak. Pendekatan ini digunakan karena akses terhadap wawancara formal dengan pemilik usaha tidak tersedia dalam lingkup tugas akhir.")
    body(doc, "Kebutuhan sistem dibedakan menjadi kebutuhan fungsional dan nonfungsional. Kebutuhan fungsional menjelaskan layanan yang harus disediakan sistem, sedangkan kebutuhan nonfungsional menjelaskan kualitas layanan seperti kinerja, keamanan, kegunaan, kompatibilitas, dan pemeliharaan. Daftar kebutuhan fungsional disajikan pada Tabel 2.4 dan kebutuhan nonfungsional pada Tabel 2.5.")
    table(doc, state, "Kebutuhan Fungsional Sistem",
          ["Kode", "Kebutuhan Fungsional", "Aktor", "Prioritas"],
          FUNCTIONAL_REQUIREMENTS, [1.4, 8.6, 2.6, 1.9],
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER])
    body(doc, "Dari 15 kebutuhan fungsional tersebut, 12 kebutuhan berprioritas tinggi dan 3 kebutuhan berprioritas sedang. Kebutuhan berprioritas tinggi mencakup autentikasi, katalog, keranjang, checkout, riwayat pesanan, dashboard, pengelolaan produk, pengelolaan pesanan, laporan, dan keamanan akses. Kebutuhan berprioritas sedang mencakup pengelolaan profil, kategori, dan pelanggan. Prioritas ini digunakan untuk menentukan urutan implementasi dan pengujian, terutama ketika waktu pengembangan terbatas.")
    table(doc, state, "Kebutuhan Nonfungsional Sistem",
          ["Kode", "Kategori", "Kebutuhan", "Metode Verifikasi"],
          NON_FUNCTIONAL_REQUIREMENTS, [1.4, 2.2, 7.3, 3.6],
          font_size=8.5,
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT])
    body(doc, "Kebutuhan nonfungsional tidak diuji dengan beban produksi penuh, tetapi diverifikasi melalui kombinasi pengujian fungsional, pengecekan kode, dan pengamatan antarmuka. Sebagai contoh, keamanan diverifikasi dengan pengujian akses tanpa login, akses admin oleh pelanggan, akses pesanan milik pengguna lain, dan pengiriman POST tanpa token CSRF. Kebutuhan kinerja diverifikasi secara kualitatif pada lingkungan demo lokal, bukan melalui pengujian beban formal.")
    table(doc, state, "Spesifikasi Perangkat Keras dan Perangkat Lunak",
          ["No", "Komponen", "Spesifikasi", "Fungsi"],
          HARDWARE_SOFTWARE, [0.8, 3.2, 6.5, 4.0],
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True)
    body(doc, "Sistem memiliki dua aktor utama, yaitu pelanggan dan admin. Pelanggan berinteraksi dengan storefront untuk membeli produk, sedangkan admin berinteraksi dengan panel pengelolaan untuk mengatur data master, pesanan, dan laporan. Tabel 2.7 merangkum aktor beserta deskripsi dan hak aksesnya.")
    table(doc, state, "Aktor Sistem",
          ["No", "Aktor", "Deskripsi", "Hak Akses Utama"],
          ACTORS, [0.8, 2.2, 5.5, 6.0],
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True)

    heading3(doc, "2.2.2 Use Case Diagram")
    body(doc, "Use case diagram menggambarkan interaksi antara aktor dan fungsi yang disediakan sistem. Pada aplikasi ini terdapat 13 use case utama yang dikelompokkan menjadi modul pelanggan dan modul admin. Gambar 2.9 menampilkan keseluruhan use case, sedangkan Gambar 2.10 dan Gambar 2.11 memperlihatkan dekomposisi modul pelanggan dan modul admin. Relasi include menunjukkan bahwa suatu use case memerlukan use case lain, sedangkan relasi extend menunjukkan perluasan perilaku pada kondisi tertentu.")
    figure(doc, state, "usecase-overall.png", "Use Case Diagram Keseluruhan Sistem",
           source="Sumber: Dokumentasi penulis (2026)", max_h=19.0)
    figure(doc, state, "usecase-customer.png", "Use Case Diagram Modul Pelanggan",
           source="Sumber: Dokumentasi penulis (2026)", max_w=14.0, max_h=12.0)
    figure(doc, state, "usecase-admin.png", "Use Case Diagram Modul Admin",
           source="Sumber: Dokumentasi penulis (2026)", max_h=17.0)
    body(doc, "Daftar use case beserta aktor dan deskripsi singkatnya disajikan pada Tabel 2.8. Setiap use case kemudian dijelaskan secara rinci pada tabel deskripsi use case yang mencakup aktor, deskripsi, prekondisi, alur utama, alur alternatif, dan postkondisi. Seluruh deskripsi disusun berdasarkan perilaku aplikasi dan kode sumber yang digunakan pada proyek ini.")
    table(doc, state, "Daftar Use Case Sistem",
          ["Kode", "Nama Use Case", "Aktor", "Deskripsi Singkat"],
          USE_CASE_LIST, [1.4, 5.4, 3.4, 4.3],
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT])

    add_note_box(doc, "Cara membaca.", "Tabel 2.9 sampai Tabel 2.21 merupakan deskripsi rinci untuk masing-masing use case. Alur utama ditulis berurutan sesuai interaksi aktor dan sistem, sedangkan alur alternatif menjelaskan penanganan kesalahan atau kondisi khusus. Seluruh tabel bersumber dari hasil analisis dokumen dan kode aplikasi (Dokumentasi penulis, 2026).")

    for i, uc in enumerate(USE_CASES, start=9):
        add_table_caption(doc, state, f"Deskripsi Use Case {uc['title']}")
        add_table(
            doc,
            ["Atribut", "Keterangan"],
            [
                ("Nama Use Case", uc["title"]),
                ("Aktor", uc["actor"]),
                ("Deskripsi", uc["desc"]),
                ("Prekondisi", uc["pre"]),
                ("Alur Utama", uc["flow"]),
                ("Alur Alternatif", uc["alt"]),
                ("Postkondisi", uc["post"]),
            ],
            [3.2, 11.3],
            font_size=8.5,
            aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        )
        add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading3(doc, "2.2.3 Class Diagram")
    body(doc, "Class diagram model pada Gambar 2.12 menggambarkan struktur data dan relasi antarobjek yang digunakan aplikasi. Model utama terdiri dari User, Category, Product, Order, dan OrderItem. User memiliki relasi one-to-many dengan Order, Category memiliki relasi one-to-many dengan Product, Order memiliki relasi one-to-many dengan OrderItem, dan Product memiliki relasi one-to-many dengan OrderItem. Model Customer tetap ada sebagai tabel legacy, tetapi tidak digunakan pada alur utama karena data pelanggan aktual disimpan pada tabel users dengan role customer.")
    figure(doc, state, "class-model.png", "Class Diagram Model",
           source="Sumber: Dokumentasi penulis (2026)", max_h=19.0)
    body(doc, "Model juga menyediakan accessor dan model event yang menyederhanakan logika tampilan. Product memiliki accessor effective_price dan is_on_sale untuk menentukan harga yang digunakan pada katalog dan keranjang. Order memiliki accessor status_label, status_color, payment_status_label, dan payment_method_label untuk menghasilkan label serta warna badge. Order juga memiliki model event creating yang mengisi order_number secara otomatis dengan format ORD-{unik}.")
    body(doc, "Class diagram controller tidak disajikan sebagai gambar terpisah karena jumlah controller dan method menghasilkan diagram yang terlalu lebar untuk ukuran halaman laporan. Sebagai gantinya, tanggung jawab setiap controller dirangkum pada Tabel 2.22. Ringkasan ini tetap memberikan informasi yang dibutuhkan untuk memahami pembagian tugas antara controller, model, dan view.")
    table(doc, state, "Tanggung Jawab Controller",
          ["No", "Controller", "Method Utama", "Tanggung Jawab"],
          CONTROLLERS, [0.7, 3.0, 4.8, 6.0],
          font_size=8,
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True)

    heading3(doc, "2.2.4 Sequence Diagram")
    body(doc, "Sequence diagram menggambarkan urutan pesan antarobjek dalam satu skenario. Pada laporan ini disajikan empat sequence diagram yang mewakili alur paling penting, yaitu login, checkout, perubahan status pesanan, dan laporan penjualan beserta ekspor Excel. Keempat diagram dipilih karena mencakup interaksi autentikasi, transaksi, otomasi stok, dan pelaporan yang menjadi inti aplikasi.")
    body(doc, "Sequence diagram login pada Gambar 2.13 menunjukkan interaksi antara pengguna, form login, LoginController, model User, database, dan session. Controller memvalidasi input, memanggil Auth::attempt, meregenerasi session setelah autentikasi berhasil, lalu mengarahkan pengguna berdasarkan role. Jika kredensial tidak valid, controller mengembalikan pengguna ke form dengan pesan kesalahan.")
    figure(doc, state, "sequence-login.png", "Sequence Diagram Login",
           source="Sumber: Dokumentasi penulis (2026)", max_w=14.0, max_h=14.0)
    body(doc, "Sequence diagram checkout pada Gambar 2.14 menunjukkan alur dari halaman checkout hingga pesanan tersimpan. StoreController mengambil cart dari session, memeriksa apakah keranjang kosong, menghitung subtotal dan total, memvalidasi input, menentukan status serta referensi pembayaran, membuat order, membuat order_items, mengosongkan cart, dan mengarahkan pelanggan ke halaman detail pesanan. Jika keranjang kosong atau input tidak valid, controller mengembalikan pengguna dengan pesan kesalahan.")
    figure(doc, state, "sequence-checkout.png", "Sequence Diagram Checkout dan Pembuatan Pesanan",
           source="Sumber: Dokumentasi penulis (2026)", max_h=19.0)
    body(doc, "Sequence diagram perubahan status pesanan pada Gambar 2.15 menunjukkan peran OrderController dalam memvalidasi status dan mengembalikan stok. Ketika status diubah menjadi cancelled dari status selain cancelled, controller mengiterasi seluruh item pesanan dan menambah stok produk sesuai quantity. Setelah itu, controller memperbarui status pesanan dan mengembalikan admin ke halaman detail dengan pesan sukses.")
    figure(doc, state, "sequence-order-status.png", "Sequence Diagram Perubahan Status Pesanan",
           source="Sumber: Dokumentasi penulis (2026)", max_w=14.0, max_h=14.0)
    body(doc, "Sequence diagram laporan pada Gambar 2.16 menunjukkan alur admin membuka laporan dan mengunduh Excel. ReportController mengambil pesanan berstatus paid, memfilter berdasarkan periode, menghitung ringkasan, mengambil produk terlaris, kategori terlaris, pesanan terbaru, dan stok menipis. Untuk ekspor, controller menyusun spreadsheet melalui PhpSpreadsheet, memformat angka dan kolom, lalu mengirimkan file .xlsx sebagai streamed response.")
    figure(doc, state, "sequence-report.png", "Sequence Diagram Laporan Penjualan dan Ekspor Excel",
           source="Sumber: Dokumentasi penulis (2026)", max_w=14.0, max_h=14.0)

    heading2(doc, "2.3 Desain Sistem")
    heading3(doc, "2.3.1 Desain Database")
    body(doc, "Basis data dirancang untuk mendukung seluruh alur transaksi dan pengelolaan data master. Entitas utama terdiri dari users, categories, products, orders, dan order_items. Tabel users menyimpan data admin dan pelanggan dengan pembeda kolom role. Tabel categories menyimpan kategori produk, tabel products menyimpan katalog beserta harga, stok, dan varian, tabel orders menyimpan header pesanan, sedangkan order_items menyimpan snapshot item pesanan. Snapshot diperlukan agar riwayat pesanan tetap utuh walaupun data produk berubah setelah transaksi.")
    body(doc, "Entity Relationship Diagram (ERD) pada Gambar 2.17 menunjukkan entitas, atribut kunci, dan kardinalitas relasi. Relasi users ke orders bersifat one-to-many, categories ke products one-to-many, orders ke order_items one-to-many, dan products ke order_items one-to-many. Tabel customers tetap tercantum sebagai tabel legacy, tetapi tidak digunakan pada alur utama karena data pelanggan aktual berada pada tabel users dengan role customer.")
    figure(doc, state, "erd.png", "Entity Relationship Diagram (ERD)",
           source="Sumber: Dokumentasi penulis (2026)", max_h=19.0)
    body(doc, "Logical Record Structure (LRS) pada Gambar 2.18 menekankan struktur record dan foreign key yang menghubungkan tabel. LRS membantu memastikan bahwa setiap relasi pada ERD diterjemahkan menjadi kolom penghubung yang tepat. Dengan struktur ini, aplikasi dapat mengambil pesanan beserta item dan produk terkait melalui relasi Eloquent tanpa menyimpan data ganda yang tidak perlu.")
    figure(doc, state, "lrs.png", "Logical Record Structure (LRS)",
           source="Sumber: Dokumentasi penulis (2026)", max_h=19.0)

    heading3(doc, "2.3.2 Spesifikasi File")
    body(doc, "Spesifikasi file menjelaskan struktur setiap tabel, tipe data, panjang, dan keterangan kolom. Tabel 2.23 merangkum lima tabel utama yang digunakan pada alur aplikasi. Rincian kolom masing-masing tabel disajikan pada Tabel 2.24 sampai Tabel 2.28.")
    table(doc, state, "Ringkasan Tabel Basis Data",
          ["No", "Nama Tabel", "Fungsi Utama", "Relasi Kunci"],
          [
              ("1", "users", "Menyimpan admin dan pelanggan beserta profil dasar.", "id \u2192 orders.user_id"),
              ("2", "categories", "Menyimpan kategori produk dan status aktif.", "id \u2192 products.category_id"),
              ("3", "products", "Menyimpan katalog, harga, stok, varian, dan status produk.", "category_id \u2192 categories.id"),
              ("4", "orders", "Menyimpan header pesanan, pembayaran, dan alamat pengiriman.", "user_id \u2192 users.id"),
              ("5", "order_items", "Menyimpan snapshot item pesanan beserta harga dan quantity.", "order_id \u2192 orders.id; product_id \u2192 products.id"),
          ],
          [0.8, 3.0, 6.7, 4.0],
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True)

    for key, caption in [
        ("users", "Spesifikasi File users"),
        ("categories", "Spesifikasi File categories"),
        ("products", "Spesifikasi File products"),
        ("orders", "Spesifikasi File orders"),
        ("order_items", "Spesifikasi File order_items"),
    ]:
        table(doc, state, caption,
              ["No", "Field", "Tipe", "Panjang", "Keterangan"],
              FILE_SPECS[key], [0.8, 3.0, 2.0, 2.0, 6.7],
              font_size=8.5,
              aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                      WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                      WD_ALIGN_PARAGRAPH.LEFT],
              first_col_center=True,
              source="Sumber: Dokumentasi migration dan model aplikasi (2026)")

    body(doc, "Tabel users menyimpan data autentikasi dan profil dasar. Kolom email bersifat unik dan digunakan sebagai identitas login, sedangkan kolom role menentukan hak akses. Tabel categories menyimpan nama, slug, deskripsi, gambar, dan status aktif. Tabel products menyimpan relasi ke kategori, SKU unik, harga normal, harga diskon, stok, ukuran, warna, bahan, gambar, status aktif, dan status unggulan. Tabel orders menyimpan nomor pesanan unik, relasi ke pengguna, subtotal, ongkos kirim, diskon, total, status pesanan, metode pembayaran, status pembayaran, referensi, alamat, dan catatan. Tabel order_items menyimpan snapshot nama produk, harga, quantity, subtotal, ukuran, dan warna.")
    body(doc, "Penggunaan tipe decimal pada kolom harga dan total bertujuan menjaga presisi nilai uang. Kolom status menggunakan enum agar nilai yang tersimpan konsisten dengan aturan aplikasi. Foreign key pada products.category_id, orders.user_id, order_items.order_id, dan order_items.product_id menjaga integritas referensial. Aturan cascade digunakan pada relasi tertentu sehingga penghapusan data induk tidak meninggalkan data anak yang menggantung.")

    heading3(doc, "2.3.3 Struktur Kode")
    body(doc, "Struktur kode digunakan untuk memberikan identitas yang konsisten pada data yang dibuat sistem. Kode yang dirancang meliputi nomor pesanan, SKU produk, slug kategori dan produk, referensi pembayaran transfer, referensi e-wallet, serta key keranjang. Tabel 2.29 merangkum format dan contoh struktur kode yang digunakan.")
    table(doc, state, "Struktur Kode Aplikasi",
          ["No", "Data", "Format", "Contoh", "Keterangan"],
          CODE_STRUCTURES, [0.8, 3.0, 3.5, 3.7, 3.5],
          font_size=8.5,
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True)
    body(doc, "Nomor pesanan dibuat secara otomatis melalui model event pada kelas Order. Format yang digunakan adalah ORD- diikuti string unik. Pendekatan ini memastikan nomor pesanan tidak bergantung pada input admin dan tetap unik ketika beberapa pesanan dibuat dalam waktu berdekatan.")
    add_code_block(doc, "protected static function booted(): void\n{\n    static::creating(function (Order $order) {\n        $order->order_number = $order->order_number\n            ?? 'ORD-' . strtoupper(uniqid());\n    });\n}")
    body(doc, "Keranjang menggunakan key yang menggabungkan product_id, ukuran, dan warna. Dengan cara ini, produk yang sama dengan varian berbeda diperlakukan sebagai item terpisah. Logika tersebut diterapkan pada StoreController@addToCart dan menjadi dasar perhitungan subtotal pada halaman keranjang.")
    add_code_block(doc, "$size = $request->input('size', '');\n$color = $request->input('color', '');\n$cartKey = $product->id . '|' . $size . '|' . $color;")
    body(doc, "Otomasi stok diterapkan pada perubahan status pesanan dan penghapusan pesanan. Ketika status berubah menjadi cancelled dari status selain cancelled, stok setiap item dikembalikan sesuai quantity. Mekanisme yang sama digunakan sebelum pesanan dihapus agar stok tidak hilang.")
    add_code_block(doc, "if ($validated['status'] === 'cancelled'\n    && $order->status !== 'cancelled') {\n    foreach ($order->items as $item) {\n        $item->product->increment('stock', $item->quantity);\n    }\n}")
    body(doc, "Laporan penjualan menggunakan query terpisah untuk pendapatan, produk terlaris, kategori terlaris, pesanan terbaru, dan stok menipis. Filter periode diterapkan melalui method applyPeriodFilter agar logika today, monthly, dan yearly konsisten antara halaman laporan dan ekspor Excel.")
    add_code_block(doc, "$revenueQuery = Order::where('payment_status', 'paid');\n$this->applyPeriodFilter($revenueQuery, $period);\n$totalRevenue = (clone $revenueQuery)->sum('total');\n$totalOrders = (clone $revenueQuery)->count();")

    heading3(doc, "2.3.4 Desain Antarmuka")
    body(doc, "Desain antarmuka disusun dengan prinsip konsistensi, kejelasan hierarki informasi, umpan balik terhadap aksi pengguna, dan responsivitas pada berbagai ukuran layar. Prinsip tersebut sejalan dengan pendekatan perancangan antarmuka e-commerce yang berpusat pada pengguna (Puji & Engraini, 2021). Seluruh label menggunakan Bahasa Indonesia, pesan sukses dan kesalahan ditampilkan pada halaman terkait, serta tombol aksi utama dibedakan dari tombol sekunder. Tailwind CSS digunakan untuk menjaga konsistensi warna, jarak, tipografi, dan komponen responsif (Tailwind Labs, 2026).")
    body(doc, "Tabel 2.30 merangkum 21 halaman antarmuka yang diimplementasikan. Halaman-halaman tersebut dikelompokkan menjadi autentikasi, storefront pelanggan, dan panel admin. Seluruh gambar pada subbab ini merupakan tangkapan layar aplikasi yang dijalankan pada lingkungan demonstrasi, bukan mockup. Data yang tampil berasal dari basis data demonstrasi dan dapat berubah ketika data diperbarui.")
    table(doc, state, "Daftar Halaman Antarmuka",
          ["No", "Halaman", "Aktor", "Fungsi Utama"],
          UI_LIST, [0.8, 4.0, 2.2, 7.5],
          font_size=8.5,
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
          first_col_center=True)

    heading3(doc, "a. Halaman Autentikasi")
    body(doc, "Halaman autentikasi menjadi pintu masuk aplikasi. Login dan registrasi menggunakan formulir sederhana dengan label yang jelas serta pesan validasi di bawah field terkait. Halaman login juga menampilkan umpan balik ketika kredensial tidak sesuai, sehingga pengguna dapat memperbaiki input tanpa menebak penyebab kegagalan.")
    for fname, caption, desc in SCREENSHOTS[0:3]:
        body(doc, desc, indent=False)
        figure(doc, state, fname, caption,
               source="Sumber: Tangkapan layar aplikasi Ruang Mode (2026)",
               folder=SHOTS, max_w=14.5, max_h=9.5)

    heading3(doc, "b. Halaman Pelanggan")
    body(doc, "Halaman pelanggan dirancang untuk mengarahkan pengguna dari pencarian produk hingga penyelesaian pesanan. Beranda menampilkan produk unggulan, katalog menyediakan pencarian dan filter kategori, detail produk menampilkan varian, keranjang menghitung subtotal, dan checkout menampilkan ringkasan biaya sebelum pesanan dibuat. Setelah checkout, pengguna dapat memantau pesanan melalui riwayat dan detail pesanan.")
    for fname, caption, desc in SCREENSHOTS[3:12]:
        body(doc, desc, indent=False)
        figure(doc, state, fname, caption,
               source="Sumber: Tangkapan layar aplikasi Ruang Mode (2026)",
               folder=SHOTS, max_w=14.5, max_h=9.5)

    heading3(doc, "c. Halaman Admin")
    body(doc, "Panel admin menggunakan layout sidebar dengan menu utama Dashboard, Produk, Pesanan, Pelanggan, Kategori, dan Laporan. Halaman daftar menyediakan pencarian, filter, pagination, dan aksi CRUD. Halaman detail pesanan menampilkan informasi pelanggan, item, alamat, pembayaran, catatan, serta form perubahan status. Halaman laporan menyajikan ringkasan periode dan tombol ekspor Excel.")
    for fname, caption, desc in SCREENSHOTS[12:21]:
        body(doc, desc, indent=False)
        figure(doc, state, fname, caption,
               source="Sumber: Tangkapan layar aplikasi Ruang Mode (2026)",
               folder=SHOTS, max_w=14.5, max_h=9.5)

    heading3(doc, "2.3.5 Struktur Navigasi")
    body(doc, "Struktur navigasi pada Gambar 2.40 menggambarkan hubungan antarhalaman berdasarkan peran pengguna. Pelanggan dapat mengakses autentikasi, katalog, keranjang, checkout, pesanan, dan profil. Admin dapat mengakses dashboard, kategori, produk, pelanggan, pesanan, dan laporan. Menu yang tampil disesuaikan dengan role sehingga pengguna tidak melihat tautan yang tidak relevan. Navigasi ini juga didukung middleware agar akses langsung melalui URL tetap diperiksa oleh sistem.")
    figure(doc, state, "navigation.png", "Struktur Navigasi Aplikasi Ruang Mode",
           source="Sumber: Dokumentasi penulis (2026)", max_w=13.5, max_h=14.0)

    heading2(doc, "2.4 Pengujian Sistem")
    body(doc, "Pengujian sistem dilakukan dengan metode black box. Metode ini memeriksa kesesuaian keluaran sistem terhadap kebutuhan tanpa melihat struktur internal kode. Teknik yang digunakan mencakup equivalence partitioning untuk mengelompokkan input valid dan tidak valid, boundary value untuk menguji batas nilai seperti quantity dan stok, serta state transition untuk memeriksa perubahan status pesanan dan pembayaran (Azkia et al., 2025). Pengujian dijalankan pada 5 November 2026 pukul 00.29 menggunakan lingkungan Windows, PHP 8.5.5, Laravel 13.8, basis data SQLite, dan browser Chrome melalui Playwright.")
    body(doc, "Skenario pengujian mencakup autentikasi, katalog, keranjang, checkout, pesanan, keamanan, profil, validasi, panel admin, dan laporan. Setiap skenario memiliki test case, hasil yang diharapkan, dan hasil pengamatan. Hasil pengujian disimpan pada docs/test-results.json, sedangkan skrip pengujian berada pada docs/_run_tests.py. Sebelum pengujian, basis data dicadangkan; setelah pengujian, basis data dipulihkan agar data demonstrasi tetap bersih. Ringkasan hasil pengujian disajikan pada Tabel 2.31.")
    recap_rows = []
    for idx, (group, indexes, caption) in enumerate(TEST_GROUPS, start=1):
        passed = sum(1 for n in indexes if TEST_RESULTS["results"][n - 1]["status"] == "Sesuai harapan")
        recap_rows.append((str(idx), group, str(len(indexes)), str(passed), f"{(passed / len(indexes)) * 100:.0f}%", "Lulus" if passed == len(indexes) else "Perlu perbaikan"))
    recap_rows.append(("", "**Total**", f"**{TEST_RESULTS['total']}**", f"**{TEST_RESULTS['passed']}**", "**100%**", "**Lulus**"))
    table(doc, state, "Ringkasan Hasil Pengujian Black Box",
          ["No", "Modul Pengujian", "Jumlah Skenario", "Lulus", "Persentase", "Status"],
          recap_rows, [0.8, 5.2, 1.8, 1.5, 2.2, 3.0],
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER,
                  WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER],
          first_col_center=True,
          source="Sumber: Hasil pengujian black box, 5 November 2026 (docs/test-results.json)")
    body(doc, "Hasil pengujian menunjukkan 51 dari 51 skenario sesuai harapan. Seluruh modul yang diuji memperoleh status lulus. Rincian setiap skenario disajikan pada Tabel 2.32 sampai Tabel 2.40. Tabel-tabel tersebut memuat skenario, test case, hasil yang diharapkan, hasil pengamatan, dan kesimpulan. Seluruh tabel bersumber dari dokumen hasil pengujian yang sama.")
    for group, indexes, caption in TEST_GROUPS:
        rows = []
        for i, n in enumerate(indexes, start=1):
            item = TEST_RESULTS["results"][n - 1]
            conclusion = "Lulus" if item["status"] == "Sesuai harapan" else "Tidak lulus"
            rows.append((str(i), item["scenario"], item["testcase"], item["expected"],
                         item["actual"], conclusion))
        table(doc, state, caption,
              ["No", "Skenario", "Test Case", "Hasil yang Diharapkan", "Hasil Pengamatan", "Kesimpulan"],
              rows, [0.7, 3.1, 3.2, 3.3, 2.6, 1.6],
              font_size=8,
              aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                      WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                      WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
              first_col_center=True,
              source="Sumber: Hasil pengujian black box, 5 November 2026 (docs/test-results.json)")

    body(doc, "Beberapa bukti pengujian penting perlu dicatat. Login dengan password salah menampilkan pesan \u201cEmail atau password salah.\u201d Pencarian kata kunci \u201cBlouse\u201d menampilkan produk Blouse Floral Premium. Pada pengujian keranjang, tiga unit produk dengan harga diskon Rp228.000 menghasilkan subtotal Rp684.000, ongkir Rp15.000, dan total Rp699.000. Checkout transfer bank menghasilkan pesanan ORD-6AEB6B5B3A930 dengan status processing, pembayaran paid, dan referensi VA-20261104-B5B3A6CE. Checkout COD menghasilkan pesanan ORD-6AEB6B5C99587 dengan status pending dan pembayaran unpaid.")
    body(doc, "Pengujian keamanan menunjukkan akses pelanggan ke pesanan pengguna lain ditolak dengan HTTP 403, akses pelanggan ke panel admin ditolak dengan HTTP 403, dan POST tanpa token CSRF ditolak dengan HTTP 419. Pengujian stok menunjukkan pembuatan pesanan manual mengurangi stok dari 80 menjadi 78, pembatalan pesanan mengembalikan stok menjadi 80, dan penghapusan pesanan juga mengembalikan stok. Pengujian laporan menunjukkan unduhan Excel berhasil dengan ukuran 6.856 byte dan signature PK, yang menandakan file merupakan arsip .xlsx yang valid.")
    add_note_box(doc, "Keterbatasan pengujian.", "Pengujian dilakukan pada lingkungan demo lokal dengan satu basis data SQLite dan browser Chrome. Pengujian belum mencakup pengujian beban, pengujian keamanan penetrasi, matriks lintas browser secara menyeluruh, dan UAT formal bersama pengguna akhir. Hasil pengujian mencerminkan kesesuaian fungsional pada skenario yang diuji, bukan jaminan kualitas produksi secara menyeluruh.")

    heading2(doc, "2.5 Pemeliharaan Sistem")
    body(doc, "Pemeliharaan sistem diperlukan agar aplikasi tetap stabil, aman, dan relevan setelah implementasi. Rencana pemeliharaan mencakup pemeliharaan korektif untuk memperbaiki kesalahan fungsional, adaptif untuk menyesuaikan aplikasi dengan perubahan lingkungan, perfective untuk meningkatkan kualitas dan menambah fitur, serta preventif untuk mencegah masalah melalui backup, pemantauan log, dan pembaruan keamanan. Tabel 2.41 merangkum rencana tersebut.")
    table(doc, state, "Rencana Pemeliharaan Sistem",
          ["Jenis", "Aktivitas", "Frekuensi", "Penanggung Jawab"],
          MAINTENANCE_PLAN, [2.2, 6.3, 2.3, 3.7],
          aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT])
    body(doc, "Pemeliharaan preventif menjadi prioritas karena aplikasi menyimpan data transaksi dan data pribadi pelanggan. Backup basis data perlu dilakukan secara berkala, misalnya harian untuk data transaksi dan mingguan untuk keseluruhan basis data. Log aplikasi perlu dipantau untuk mendeteksi error 500, kegagalan validasi yang berulang, atau percobaan akses tidak sah. Pembaruan dependensi PHP, Laravel, dan library pihak ketiga harus diuji pada lingkungan staging sebelum diterapkan pada lingkungan produksi.")
    body(doc, "Pemeliharaan perfective diarahkan pada peningkatan pengalaman pengguna dan efisiensi operasional. Beberapa kebutuhan yang belum tercakup pada versi ini, seperti integrasi payment gateway nyata, integrasi pengiriman, notifikasi email atau WhatsApp, kupon diskon, wishlist, dan ulasan produk, dapat menjadi backlog pengembangan berikutnya. Setiap penambahan fitur perlu disertai pembaruan dokumentasi, pengujian regresi, dan penyesuaian basis data bila diperlukan.")
    body(doc, "Dokumentasi teknis dan panduan pengguna juga perlu dipelihara. README, diagram UML, spesifikasi file, dan skrip pengujian harus diperbarui ketika terjadi perubahan kode atau struktur data. Dengan dokumentasi yang mutakhir, anggota tim baru atau pengembang berikutnya dapat memahami sistem dengan lebih cepat dan mengurangi risiko kesalahan implementasi.")
