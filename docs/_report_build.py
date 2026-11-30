"""Build the complete Ruang Mode final report (.docx)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

sys.stdout.reconfigure(encoding="utf-8")

from _report_helpers import (
    BLACK,
    FONT,
    add_code_block,
    add_figure,
    add_footer_page_number,
    add_note_box,
    add_rich_text,
    add_section,
    add_source,
    add_table,
    add_table_caption,
    add_toc_field,
    body,
    bullet,
    clear_footer,
    heading1,
    heading2,
    heading3,
    list_item,
    set_update_fields,
    setup_document,
    _force_run_font,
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

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DIAGRAMS = DOCS / "diagrams"
SHOTS = DOCS / "screenshots"
OUTPUT = ROOT / "Laporan-Tugas-Akhir-Ruang-Mode.docx"

TEAM = [
    ("Aji Saputra", "19245043"),
    ("Muhammad Hafizh Prasetyo", "19245024"),
    ("Rahmat Mubarok", "19245111"),
    ("Zalfa Sohibi Anli", "19245068"),
]

TEAM_ROLES = [
    ("1", "Muhammad Hafizh Prasetyo", "19245024", "Ketua Tim / Backend Developer",
     "Koordinasi proyek, arsitektur Laravel, autentikasi dan middleware, checkout, integrasi, serta pengendalian jadwal.", "130"),
    ("2", "Aji Saputra", "19245043", "Analis Sistem / Database Designer",
     "Analisis kebutuhan, ERD, migrasi, model Eloquent, seeder, validasi data, dan modul laporan.", "110"),
    ("3", "Rahmat Mubarok", "19245111", "UI/UX Designer / Frontend Developer",
     "Wireframe, design system, implementasi Blade storefront dan panel admin, serta tampilan responsif.", "100"),
    ("4", "Zalfa Sohibi Anli", "19245068", "QA / Dokumentasi dan Deployment",
     "Test plan, UAT, bug tracking, README, deployment, dokumentasi akhir, dan materi presentasi.", "80"),
]

GLOBAL_PLAN = [
    ("1", "Analisis dan perencanaan", "Kick-off, analisis kebutuhan pengguna, prioritas fitur, analisis proses bisnis, dan penyusunan baseline.", "Minggu 1", "40", "Rp2.000.000"),
    ("2", "Desain sistem dan UI/UX", "ERD, class diagram, activity diagram, wireframe, design system, dan arsitektur aplikasi.", "Minggu 2", "60", "Rp3.000.000"),
    ("3", "Pengembangan backend dan basis data", "Migrasi, model, autentikasi, middleware, katalog, keranjang, checkout, panel admin, dan laporan.", "Minggu 3\u20135", "140", "Rp7.000.000"),
    ("4", "Pengembangan frontend", "Blade storefront, panel admin, komponen Tailwind CSS, responsif, dan integrasi data.", "Minggu 4\u20135", "100", "Rp5.000.000"),
    ("5", "Pengujian dan perbaikan", "Test plan, pengujian black box, UAT, bug fixing, serta rekonsiliasi stok dan laporan.", "Minggu 6\u20137", "50", "Rp2.500.000"),
    ("6", "Deployment dan dokumentasi", "Build produksi, deployment, seeding demo, README, laporan akhir, dan presentasi.", "Minggu 8", "30", "Rp1.500.000"),
    ("", "**Total**", "**Estimasi usaha proyek**", "**8 minggu**", "**420**", "**Rp21.000.000**"),
]

BUDGET = [
    ("A", "**Biaya Tenaga Kerja**", "420 jam \u00d7 Rp50.000/jam", "\u2014", "**Rp21.000.000**"),
    ("1", "Analisis dan perencanaan", "40 jam", "Rp50.000/jam", "Rp2.000.000"),
    ("2", "Desain sistem dan UI/UX", "60 jam", "Rp50.000/jam", "Rp3.000.000"),
    ("3", "Pengembangan backend dan basis data", "140 jam", "Rp50.000/jam", "Rp7.000.000"),
    ("4", "Pengembangan frontend", "100 jam", "Rp50.000/jam", "Rp5.000.000"),
    ("5", "Pengujian dan perbaikan", "50 jam", "Rp50.000/jam", "Rp2.500.000"),
    ("6", "Deployment dan dokumentasi", "30 jam", "Rp50.000/jam", "Rp1.500.000"),
    ("B", "**Biaya Infrastruktur dan Tools**", "\u2014", "\u2014", "**Rp1.130.000**"),
    ("B1", "Domain .com", "1 tahun", "Rp180.000", "Rp180.000"),
    ("B2", "VPS/hosting", "3 bulan", "Rp450.000", "Rp450.000"),
    ("B3", "Kuota internet", "4 orang", "Rp400.000", "Rp400.000"),
    ("B4", "Cloud backup/storage", "1 paket", "Rp100.000", "Rp100.000"),
    ("B5", "Lisensi software open source", "1 paket", "Rp0", "Rp0"),
    ("C", "**Subtotal langsung (A + B)**", "\u2014", "\u2014", "**Rp22.130.000**"),
    ("D", "**Kontingensi 10%**", "Estimasi biaya tak terduga", "\u2014", "**Rp2.213.000**"),
    ("E", "**TOTAL ANGGARAN PROYEK**", "\u2014", "\u2014", "**Rp24.343.000**"),
]

PROBLEMS = [
    ("1", "Katalog produk", "Informasi produk tersebar di media sosial, katalog cetak, dan percakapan chat.", "Pelanggan membutuhkan waktu lama untuk menemukan produk yang diinginkan.", "Katalog terpusat dengan pencarian dan filter kategori."),
    ("2", "Varian produk", "Ukuran, warna, dan bahan tidak terdokumentasi rapi pada satu tempat.", "Risiko salah pesan, salah kirim, dan komplain pelanggan.", "Pilihan varian eksplisit pada detail produk dan keranjang."),
    ("3", "Transaksi", "Pemesanan dan konfirmasi pembayaran dicatat manual oleh admin.", "Riwayat transaksi tidak konsisten dan sulit diaudit.", "Checkout terstruktur dengan status pesanan dan pembayaran."),
    ("4", "Stok", "Pengurangan dan pengembalian stok dihitung manual.", "Stok tidak akurat dan sulit ditelusuri saat terjadi selisih.", "Otomasi pengurangan stok pesanan manual dan pengembalian stok saat pembatalan."),
    ("5", "Pesanan", "Status pesanan hanya diketahui dari chat atau catatan pribadi.", "Pelanggan menunggu tanpa kepastian dan admin kewalahan menjawab pertanyaan.", "Riwayat, detail, dan timeline status pesanan yang dapat dipantau."),
    ("6", "Laporan", "Rekap penjualan dibuat manual dari buku atau spreadsheet.", "Keputusan restock dan evaluasi penjualan terlambat.", "Laporan per periode dan ekspor Excel yang siap digunakan."),
    ("7", "Akses data", "Tidak ada pemisahan hak akses antara pengelola dan pembeli.", "Data pesanan dan data pelanggan berisiko dilihat pihak tidak berwenang.", "Autentikasi, middleware role, dan pemeriksaan kepemilikan pesanan."),
]

UI_LIST = [
    ("1", "Halaman Login", "Pelanggan, Admin", "Autentikasi email dan password, remember me, serta tautan registrasi."),
    ("2", "Halaman Registrasi", "Calon pelanggan", "Pendaftaran akun dengan nama, email, password, telepon, dan alamat."),
    ("3", "Halaman Login dengan Kesalahan", "Pelanggan, Admin", "Umpan balik validasi ketika kredensial tidak sesuai."),
    ("4", "Beranda Toko", "Pelanggan", "Hero section, produk unggulan, navigasi katalog, dan badge keranjang."),
    ("5", "Hasil Pencarian Produk", "Pelanggan", "Pencarian nama produk dan filter kategori."),
    ("6", "Detail Produk", "Pelanggan", "Harga normal/diskon, stok, SKU, bahan, varian ukuran/warna, dan produk terkait."),
    ("7", "Keranjang Belanja", "Pelanggan", "Daftar item, ubah quantity, hapus item, subtotal, dan tombol checkout."),
    ("8", "Checkout", "Pelanggan", "Alamat pengiriman, catatan, metode pembayaran, dan ringkasan biaya."),
    ("9", "Ringkasan Checkout", "Pelanggan", "Rincian item, ongkir, total, dan konfirmasi sebelum pesanan dibuat."),
    ("10", "Konfirmasi Pesanan", "Pelanggan", "Nomor pesanan, status, referensi pembayaran, dan timeline."),
    ("11", "Riwayat Pesanan", "Pelanggan", "Daftar pesanan pribadi dengan badge status dan pagination."),
    ("12", "Profil Saya", "Pelanggan", "Ubah nama, telepon, alamat, dan ganti password."),
    ("13", "Dashboard Admin", "Admin", "Statistik toko, pesanan terbaru, kategori terpopuler, dan stok menipis."),
    ("14", "Daftar Produk Admin", "Admin", "Pencarian, filter kategori/status, pagination, dan aksi CRUD."),
    ("15", "Daftar Kategori Admin", "Admin", "CRUD kategori, jumlah produk, dan status aktif."),
    ("16", "Daftar Pelanggan Admin", "Admin", "Pencarian pelanggan, jumlah pesanan, dan aksi CRUD."),
    ("17", "Daftar Pesanan Admin", "Admin", "Pencarian, filter status pesanan/pembayaran, dan detail."),
    ("18", "Detail Pesanan Admin", "Admin", "Item, alamat, pembayaran, catatan, dan form perubahan status."),
    ("19", "Laporan Penjualan", "Admin", "Ringkasan periode, produk terlaris, kategori, pesanan, dan stok menipis."),
    ("20", "Form Tambah Produk", "Admin", "Input data produk, harga, stok, varian, gambar, dan status."),
    ("21", "Form Pesanan Manual", "Admin", "Pemilihan pelanggan, produk, quantity, ongkir, diskon, dan pembayaran."),
]

SCREENSHOTS = [
    ("01-login.png", "Halaman Login", "Halaman login menampilkan field email, password, opsi \u201cIngat saya\u201d, dan tautan menuju registrasi."),
    ("02-register.png", "Halaman Registrasi", "Form registrasi meminta nama, email, password, konfirmasi password, nomor telepon, dan alamat."),
    ("03-login-error.png", "Umpan Balik Login Gagal", "Sistem menampilkan pesan \u201cEmail atau password salah.\u201d ketika kredensial tidak sesuai."),
    ("04-store-home.png", "Beranda Toko", "Beranda menampilkan hero section, empat produk unggulan, navigasi toko, dan badge keranjang."),
    ("05-store-search.png", "Hasil Pencarian Produk", "Pencarian kata kunci \u201cBlouse\u201d menampilkan Blouse Floral Premium beserta harga diskon."),
    ("06-product-detail.png", "Detail Produk", "Detail produk menampilkan harga, stok, SKU, bahan, pilihan ukuran/warna, dan produk terkait."),
    ("07-cart.png", "Keranjang Belanja", "Keranjang menampilkan item, quantity, subtotal, ongkir, dan tombol menuju checkout."),
    ("08-checkout.png", "Halaman Checkout", "Form checkout berisi alamat pengiriman, catatan, metode pembayaran, dan ringkasan pesanan."),
    ("08b-checkout-review.png", "Ringkasan Checkout", "Ringkasan menampilkan rincian item, ongkos kirim tetap, dan total sebelum pesanan dibuat."),
    ("09-order-confirmation.png", "Konfirmasi Pesanan", "Halaman konfirmasi menampilkan nomor pesanan, status, referensi pembayaran, dan timeline."),
    ("10-order-history.png", "Riwayat Pesanan", "Riwayat pesanan menampilkan daftar pesanan milik pelanggan beserta status terbaru."),
    ("11-profile.png", "Profil Saya", "Halaman profil memungkinkan perubahan data pribadi dan penggantian password."),
    ("12-admin-dashboard.png", "Dashboard Admin", "Dashboard menampilkan total produk, pesanan, pendapatan, pelanggan, pesanan terbaru, dan stok menipis."),
    ("13-admin-products.png", "Daftar Produk Admin", "Daftar produk dilengkapi pencarian, filter kategori/status, pagination, dan aksi CRUD."),
    ("14-admin-categories.png", "Daftar Kategori Admin", "Daftar kategori menampilkan nama, jumlah produk, status aktif, dan aksi pengelolaan."),
    ("15-admin-customers.png", "Daftar Pelanggan Admin", "Daftar pelanggan menampilkan data kontak, jumlah pesanan, dan aksi pengelolaan."),
    ("16-admin-orders.png", "Daftar Pesanan Admin", "Daftar pesanan dilengkapi pencarian, filter status pesanan, dan filter status pembayaran."),
    ("17-admin-order-detail.png", "Detail Pesanan Admin", "Detail pesanan menampilkan item, alamat, pembayaran, catatan, dan form perubahan status."),
    ("18-admin-reports.png", "Laporan Penjualan", "Laporan menampilkan ringkasan pendapatan, produk terlaris, kategori terlaris, pesanan, dan stok menipis."),
    ("19-admin-product-create.png", "Form Tambah Produk", "Form produk memuat kategori, nama, SKU, harga, harga diskon, stok, varian, gambar, dan status."),
    ("20-admin-order-create.png", "Form Pesanan Manual", "Form pesanan manual memungkinkan admin memilih pelanggan, produk, quantity, ongkir, dan pembayaran."),
]

USE_CASE_GROUPS = [
    ("A", "Modul Pelanggan", [0, 1, 2, 3, 4, 5, 6]),
    ("B", "Modul Admin", [7, 8, 9, 10, 11, 12]),
]

REFERENCES = [
    ("Azkia, H., Sugiarto, D., & Subhiyakto, E. R. (2025). Pengujian black-box dengan teknik state transition pada sistem appointment klinik berbasis web Citra Medica. ", "Pixel: Jurnal Ilmiah Komputer Grafis, 18", "(2), 148\u2013159. https://doi.org/10.51903/pixel.v18i2.3282"),
    ("Hamzah, M., Azis, A. Y. M., Khairuddin, I., Anam, S., & Qudsi, Z. (2025). Digitalisasi ekonomi: Peranan e-commerce dalam meningkatkan daya saing UMKM. ", "MENAWAN: Jurnal Riset dan Publikasi Ilmu Ekonomi, 3", "(1), 231\u2013239. https://doi.org/10.61132/menawan.v3i1.1223"),
    ("Laudon, K. C., & Laudon, J. P. (2020). ", "Management information systems: Managing the digital firm", " (16th ed.). Pearson."),
    ("Laravel. (2026). ", "Laravel 13.x documentation", ". https://laravel.com/docs"),
    ("Object Management Group. (2017). ", "OMG Unified Modeling Language (OMG UML), version 2.5.1", ". https://www.omg.org/spec/UML/2.5.1"),
    ("PHP Group. (2026). ", "PHP manual", ". https://www.php.net/manual/en/"),
    ("PhpSpreadsheet. (2026). ", "PhpSpreadsheet documentation", ". https://phpspreadsheet.readthedocs.io/"),
    ("Pressman, R. S., & Maxim, B. R. (2020). ", "Software engineering: A practitioner's approach", " (9th ed.). McGraw-Hill Education."),
    ("Puji, A. A., & Engraini, V. (2021). Perancangan user interface website e-commerce pada usaha kuliner menggunakan user centered design. ", "Jurnal CoSciTech (Computer Science and Information Technology), 2", "(1), 1\u20138. https://doi.org/10.37859/coscitech.v2i1.2196"),
    ("Rahayu, R., & Day, J. (2017). E-commerce adoption by SMEs in developing countries: Evidence from Indonesia. ", "Eurasian Business Review, 7", "(1), 25\u201341. https://doi.org/10.1007/s40821-016-0044-6"),
    ("Sommerville, I. (2016). ", "Software engineering", " (10th ed.). Pearson."),
    ("Subecz, Z. (2021). Web-development with Laravel framework. ", "Gradus, 8", "(1), 211\u2013218. https://doi.org/10.47833/2021.1.csc.006"),
    ("Syahputri, N., & Nasution, M. I. P. (2024). E-commerce application development for HNI products sales using the agile method. ", "SISTEMASI, 13", "(2), 643. https://doi.org/10.32520/stmsi.v13i2.4009"),
    ("Tailwind Labs. (2026). ", "Tailwind CSS documentation", ". https://tailwindcss.com/docs"),
]


def new_state(fig_prefix: str, tbl_prefix: str) -> dict:
    return {"fig": 0, "tbl": 0, "fig_prefix": fig_prefix, "tbl_prefix": tbl_prefix}


def table(doc, state, caption, headers, rows, widths, font_size=9, aligns=None,
          first_col_center=False, source="Sumber: Dokumentasi penulis (2026)"):
    add_table_caption(doc, state, caption)
    result = add_table(doc, headers, rows, widths, font_size=font_size,
                       aligns=aligns, first_col_center=first_col_center)
    if source:
        add_source(doc, source)
    return result


def figure(doc, state, filename, caption, source="Sumber: Dokumentasi penulis (2026)",
           max_w=14.5, max_h=19.5, folder=DIAGRAMS):
    add_figure(doc, state, folder / filename, caption, source=source,
               max_w=max_w, max_h=max_h)


def cover(doc):
    section = doc.sections[0]
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(3)
    section.right_margin = Cm(3)
    clear_footer(section)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.add_run().add_picture(str(DOCS / "logo-ubsi.png"), width=Cm(3.2))

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("UNIVERSITAS BINA SARANA INFORMATIKA")
    _force_run_font(r, FONT, 12, True, False, BLACK)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(20)
    r = p.add_run("PROGRAM STUDI SISTEM INFORMASI")
    _force_run_font(r, FONT, 11, False, False, BLACK)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("PERANCANGAN SISTEM INFORMASI\nE-COMMERCE FASHION STORE\nBERBASIS WEBSITE PADA RUANG MODE")
    _force_run_font(r, FONT, 16.5, True, False, BLACK)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("LAPORAN TUGAS AKHIR")
    _force_run_font(r, FONT, 14, True, False, BLACK)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(24)
    r = p.add_run("Disusun sebagai salah satu syarat penilaian mata kuliah\nPerancangan Sistem Informasi")
    _force_run_font(r, FONT, 11, False, False, BLACK)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("Disusun oleh:")
    _force_run_font(r, FONT, 12, False, False, BLACK)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Kelompok 2")
    _force_run_font(r, FONT, 12, True, False, BLACK)

    identity = doc.add_table(rows=len(TEAM), cols=2)
    identity.alignment = WD_TABLE_ALIGNMENT.CENTER
    identity.autofit = False
    for i, (name, nim) in enumerate(TEAM):
        row = identity.rows[i]
        row.cells[0].width = Cm(6.2)
        row.cells[1].width = Cm(2.8)
        left = row.cells[0].paragraphs[0]
        left.alignment = WD_ALIGN_PARAGRAPH.LEFT
        left.paragraph_format.space_after = Pt(0)
        _force_run_font(left.add_run(name), FONT, 11, False, False, BLACK)
        right = row.cells[1].paragraphs[0]
        right.alignment = WD_ALIGN_PARAGRAPH.LEFT
        right.paragraph_format.space_after = Pt(0)
        _force_run_font(right.add_run(nim), FONT, 11, False, False, BLACK)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(30)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("PROGRAM STUDI SISTEM INFORMASI\nUNIVERSITAS BINA SARANA INFORMATIKA\n2026")
    _force_run_font(r, FONT, 12, True, False, BLACK)


def kata_pengantar(doc):
    heading1(doc, "KATA PENGANTAR")
    body(doc, "Dengan mengucapkan puji dan syukur kehadirat Allah SWT yang telah melimpahkan rahmat serta karunia-Nya, penulis dapat menyelesaikan laporan tugas akhir yang berjudul \u201cPerancangan Sistem Informasi E-Commerce Fashion Store Berbasis Website pada Ruang Mode\u201d dengan baik. Laporan ini disusun sebagai salah satu syarat penilaian mata kuliah Perancangan Sistem Informasi pada Program Studi Sistem Informasi Universitas Bina Sarana Informatika.")
    body(doc, "Laporan ini mendokumentasikan proses analisis, perancangan, implementasi, dan pengujian aplikasi e-commerce bernama FashionStore yang digunakan sebagai studi kasus pada Ruang Mode. Pembahasan mencakup latar belakang proyek, ruang lingkup layanan, kebutuhan fungsional dan nonfungsional, pemodelan UML, rancangan basis data, rancangan antarmuka, pengujian black box, serta rencana pemeliharaan sistem.")
    body(doc, "Dalam proses penyusunan laporan, penulis melakukan observasi terhadap aplikasi dan dokumentasi proyek, menelaah kode sumber, serta mempelajari literatur yang relevan mengenai e-commerce, rekayasa perangkat lunak, Laravel, perancangan antarmuka, dan pengujian perangkat lunak. Penulis menyadari bahwa tidak seluruh data internal Ruang Mode tersedia secara resmi sehingga beberapa bagian disusun sebagai asumsi studi kasus dan diberi keterangan secara transparan pada laporan.")
    body(doc, "Ucapan terima kasih penulis sampaikan kepada Rektor Universitas Bina Sarana Informatika, Ketua Program Studi Sistem Informasi, dosen pengampu mata kuliah Perancangan Sistem Informasi, seluruh anggota Kelompok 2, serta keluarga dan pihak yang telah memberikan dukungan moral maupun teknis. Dukungan tersebut sangat berarti dalam menyelesaikan perancangan dan penyusunan laporan ini.")
    body(doc, "Penulis menyadari bahwa laporan ini masih memiliki keterbatasan. Kritik dan saran yang membangun sangat diharapkan untuk perbaikan pada pengembangan berikutnya. Semoga laporan ini bermanfaat bagi pembaca, khususnya bagi pengembangan sistem informasi e-commerce pada usaha fashion.")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(24)
    r = p.add_run("Jakarta, 5 November 2026")
    _force_run_font(r, FONT, 12)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(48)
    r = p.add_run("Penulis")
    _force_run_font(r, FONT, 12, True)


def daftar_isi(doc):
    heading1(doc, "DAFTAR ISI", page_break=True)
    add_toc_field(doc, r'TOC \o "1-3" \h \z \u', "Daftar isi akan diperbarui otomatis oleh Microsoft Word.")

    heading1(doc, "DAFTAR GAMBAR", page_break=True)
    add_toc_field(doc, r'TOC \h \z \t "Caption Gambar,1"', "Daftar gambar akan diperbarui otomatis oleh Microsoft Word.")

    heading1(doc, "DAFTAR TABEL", page_break=True)
    add_toc_field(doc, r'TOC \h \z \t "Caption Tabel,1"', "Daftar tabel akan diperbarui otomatis oleh Microsoft Word.")

    heading1(doc, "DAFTAR LAMPIRAN", page_break=True)
    add_toc_field(doc, r'TOC \h \z \t "Judul Lampiran,1"', "Daftar lampiran akan diperbarui otomatis oleh Microsoft Word.")


def bab1(doc, state):
    heading1(doc, "BAB I\n\u00a0PROJECT CHARTER")
    heading2(doc, "1.1 Latar Belakang")
    body(doc, "Industri fashion merupakan salah satu sektor yang paling dinamis dalam perekonomian digital. Perubahan tren, variasi model, serta kebutuhan pelanggan terhadap informasi yang cepat menuntut pelaku usaha fashion mampu mengelola katalog, pesanan, stok, dan pembayaran secara terintegrasi. Rahayu dan Day (2017) menjelaskan bahwa adopsi e-commerce oleh usaha kecil dan menengah di negara berkembang, termasuk Indonesia, dipengaruhi oleh manfaat yang dirasakan, kesiapan organisasi, serta tekanan eksternal untuk tetap kompetitif. Sejalan dengan itu, Hamzah et al. (2025) menegaskan bahwa digitalisasi ekonomi dan pemanfaatan e-commerce berperan penting dalam meningkatkan daya saing usaha mikro, kecil, dan menengah melalui perluasan pasar dan efisiensi operasional.")
    body(doc, "Ruang Mode merupakan usaha fashion yang dijadikan studi kasus dalam tugas akhir ini. Produk yang ditawarkan mencakup baju wanita, baju pria, dress, jaket dan outer, serta aksesoris. Setiap produk dapat memiliki beberapa ukuran, warna, dan bahan, sehingga informasi produk tidak cukup disampaikan hanya melalui satu foto atau pesan singkat. Pada kondisi berjalan, katalog, ketersediaan stok, pesanan, konfirmasi pembayaran, dan rekap penjualan dikelola secara terpisah melalui media sosial, percakapan chat, catatan, dan spreadsheet. Pola tersebut membuat data mudah tidak sinkron, terutama ketika jumlah pesanan meningkat.")
    body(doc, "Pemisahan data tersebut menimbulkan beberapa masalah operasional. Pelanggan harus menanyakan ketersediaan produk dan varian secara manual, admin harus memeriksa stok berulang kali, konfirmasi pembayaran membutuhkan verifikasi satu per satu, dan laporan penjualan baru dapat disusun setelah data pesanan direkap. Laudon dan Laudon (2020) menekankan bahwa sistem informasi terintegrasi membantu organisasi mengubah data operasional menjadi informasi yang konsisten untuk pengambilan keputusan. Oleh karena itu, diperlukan sebuah sistem yang menyatukan katalog, keranjang, checkout, pembayaran, pesanan, pengelolaan stok, dan pelaporan dalam satu basis data.")
    body(doc, "Sistem yang dirancang dalam tugas akhir ini berbentuk aplikasi web bernama FashionStore. Aplikasi dibangun dengan framework Laravel yang menyediakan pola arsitektur MVC, ORM Eloquent, validasi, autentikasi, middleware, dan templating Blade (Subecz, 2021; Laravel, 2026). Antarmuka dikembangkan dengan Blade dan Tailwind CSS agar tampilan konsisten dan responsif (Tailwind Labs, 2026). Basis data menggunakan SQLite untuk memudahkan demonstrasi akademik, dengan opsi MySQL atau MariaDB melalui konfigurasi environment. Laporan penjualan dapat diekspor ke Excel menggunakan PhpSpreadsheet (PhpSpreadsheet, 2026).")
    body(doc, "Aspek antarmuka menjadi perhatian karena alur belanja yang panjang berpotensi membingungkan pengguna. Puji dan Engraini (2021) menunjukkan bahwa perancangan antarmuka e-commerce yang berpusat pada pengguna dapat meningkatkan kemudahan dan kenyamanan dalam menemukan produk hingga menyelesaikan transaksi. Oleh karena itu, aplikasi ini tidak hanya menekankan kelengkapan fitur, tetapi juga kejelasan navigasi, umpan balik validasi, konsistensi label berbahasa Indonesia, dan tampilan yang dapat digunakan pada berbagai ukuran layar.")
    body(doc, "Berdasarkan uraian tersebut, penulis menyusun laporan tugas akhir dengan judul \u201cPerancangan Sistem Informasi E-Commerce Fashion Store Berbasis Website pada Ruang Mode\u201d. Laporan ini mendokumentasikan analisis sistem berjalan, kebutuhan sistem, perancangan UML dan basis data, rancangan antarmuka, implementasi, pengujian black box, serta rekomendasi pemeliharaan. Hasil perancangan diharapkan menjadi solusi bagi permasalahan operasional Ruang Mode sekaligus menjadi referensi penerapan teknologi web pada usaha fashion sejenis.")

    heading2(doc, "1.2 Deskripsi Service")
    body(doc, "Layanan yang dikembangkan adalah aplikasi web e-commerce bernama FashionStore yang digunakan untuk mendukung operasional Ruang Mode. Aplikasi memiliki dua antarmuka utama, yaitu storefront untuk pelanggan dan panel admin untuk pengelola toko. Keduanya menggunakan satu basis data sehingga perubahan data produk, stok, pesanan, dan pembayaran langsung tercermin pada seluruh bagian sistem. Aplikasi dijalankan pada server PHP dan diakses melalui browser, sehingga pelanggan tidak perlu memasang aplikasi tambahan.")
    body(doc, "Pada sisi pelanggan, layanan mencakup registrasi dan login, katalog produk aktif dengan pencarian dan filter kategori, detail produk beserta harga normal, harga diskon, stok, SKU, bahan, ukuran, dan warna, keranjang belanja berbasis session, checkout dengan alamat pengiriman dan catatan, tiga metode pembayaran simulasi, konfirmasi pesanan, riwayat dan detail pesanan, serta pengelolaan profil dan password. Keranjang membedakan produk berdasarkan kombinasi product_id, ukuran, dan warna sehingga varian yang berbeda diperlakukan sebagai item terpisah.")
    body(doc, "Pada sisi admin, layanan mencakup dashboard statistik, pengelolaan kategori, produk, pelanggan, dan pesanan, pembuatan pesanan manual, pengurangan stok otomatis untuk pesanan manual, pengembalian stok ketika pesanan dibatalkan atau dihapus, pembaruan status pesanan dan status pembayaran, serta laporan penjualan per periode yang dapat diekspor ke Excel. Dashboard menampilkan total produk, total pesanan, pendapatan dari pesanan berstatus paid, jumlah pelanggan, pesanan terbaru, kategori dengan produk terbanyak, dan produk dengan stok menipis.")
    body(doc, "Pembayaran online pada aplikasi ini merupakan simulasi untuk kebutuhan akademik, bukan integrasi payment gateway sesungguhnya. Metode transfer bank dan e-wallet langsung menghasilkan status processing dan paid beserta referensi VA atau TRX, sedangkan metode COD menghasilkan status pending dan unpaid sampai admin memperbarui status pembayaran. Dengan batasan tersebut, aplikasi tetap dapat mendemonstrasikan alur transaksi, status pesanan, dan rekonsiliasi laporan tanpa melibatkan uang nyata.")
    add_note_box(doc, "Catatan studi kasus.", "Profil resmi, alamat, sejarah, dan struktur organisasi Ruang Mode tidak tersedia secara lengkap dalam dokumen proyek. Bagian yang berkaitan dengan identitas perusahaan disusun sebagai asumsi studi kasus berdasarkan data aplikasi, kategori produk, dan pembagian fungsi operasional toko. Asumsi tersebut diberi keterangan pada bagian terkait dan tidak dimaksudkan sebagai pernyataan resmi perusahaan.")
    body(doc, "Ruang lingkup layanan dibatasi pada satu toko, satu basis data, dan satu bahasa antarmuka, yaitu Bahasa Indonesia. Aplikasi belum mencakup integrasi pengiriman, pembayaran nyata, notifikasi email atau WhatsApp, multi-gudang, aplikasi mobile native, dan fitur promosi lanjutan seperti kupon atau program loyalitas. Batasan ini dijelaskan agar pembaca memahami posisi aplikasi sebagai prototipe akademik yang dapat dikembangkan lebih lanjut.")

    heading2(doc, "1.3 Keuntungan yang Diharapkan")
    body(doc, "Perancangan dan implementasi FashionStore diharapkan memberikan keuntungan bagi pengelola toko, pelanggan, dan pengembangan akademik. Keuntungan tersebut diuraikan sebagai berikut.")
    list_item(doc, "**Efisiensi pengelolaan data.** Kategori, produk, pelanggan, pesanan, dan pembayaran berada dalam satu basis data sehingga admin tidak perlu memindahkan data secara manual dari chat ke spreadsheet.")
    list_item(doc, "**Akurasi stok.** Stok berkurang secara otomatis ketika admin membuat pesanan manual dan dikembalikan ketika pesanan dibatalkan atau dihapus. Mekanisme ini mengurangi selisih stok yang sering terjadi pada pencatatan manual.")
    list_item(doc, "**Kontrol pesanan yang lebih baik.** Lima status pesanan dan tiga status pembayaran dapat dipantau dari satu panel. Admin dapat mencari pesanan berdasarkan nomor pesanan atau nama pelanggan serta memfilter status pesanan dan pembayaran.")
    list_item(doc, "**Laporan penjualan yang cepat.** Laporan per periode menyajikan pendapatan, jumlah pesanan, rata-rata nilai order, produk terlaris, kategori terlaris, pesanan terbaru, dan stok menipis. Laporan dapat diunduh dalam format Excel untuk analisis lanjutan.")
    list_item(doc, "**Pengalaman belanja yang lebih jelas.** Pelanggan dapat mencari produk, memfilter kategori, melihat varian, menghitung total, memilih metode pembayaran, dan memantau status pesanan tanpa harus bertanya berulang kali kepada admin.")
    list_item(doc, "**Keamanan akses.** Password disimpan dalam bentuk hash, session diregenerasi setelah login, token CSRF aktif, middleware role memisahkan admin dan pelanggan, serta pesanan hanya dapat dilihat oleh pemiliknya.")
    list_item(doc, "**Nilai akademik dan dokumentasi.** Aplikasi menjadi contoh penerapan Laravel, MVC, UML, ERD, LRS, Tailwind CSS, PhpSpreadsheet, dan pengujian black box dalam satu proyek yang terdokumentasi.")

    heading2(doc, "1.4 Perencanaan Aktivitas Secara Global")
    body(doc, "Perencanaan aktivitas disusun menggunakan model Software Development Life Cycle (SDLC) waterfall. Model ini dipilih karena kebutuhan sistem telah diidentifikasi pada awal proyek, lingkup relatif stabil, dan setiap tahap menghasilkan keluaran yang menjadi masukan bagi tahap berikutnya. Pressman dan Maxim (2020) serta Sommerville (2016) menjelaskan bahwa waterfall menekankan urutan analisis, desain, implementasi, pengujian, dan pemeliharaan secara sistematis sehingga cocok untuk proyek dengan kebutuhan yang telah disepakati. Meskipun pendekatan agile juga banyak digunakan pada pengembangan e-commerce (Syahputri & Nasution, 2024), waterfall dipilih agar kegiatan tugas akhir dapat direncanakan, dipantau, dan didokumentasikan secara terstruktur.")
    body(doc, "Secara global, proyek direncanakan berlangsung selama 8 minggu dengan tim 4 orang dan estimasi usaha 420 jam-orang. Tahap analisis dan perencanaan dilakukan pada Minggu 1, desain sistem dan UI/UX pada Minggu 2, pengembangan backend dan basis data pada Minggu 3 sampai 5, pengembangan frontend pada Minggu 4 sampai 5, pengujian dan perbaikan pada Minggu 6 sampai 7, serta deployment dan dokumentasi pada Minggu 8. Rincian aktivitas, alokasi waktu, dan estimasi biaya disajikan pada Tabel 1.1.")
    table(doc, state, "Perencanaan Aktivitas Secara Global",
          ["No", "Tahap", "Aktivitas Utama", "Minggu", "Jam", "Estimasi Biaya"],
          GLOBAL_PLAN, [1.0, 2.8, 5.3, 1.6, 1.4, 2.4],
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT],
          first_col_center=True,
          source="Sumber: Dokumentasi perencanaan proyek, diolah penulis (2026)")
    body(doc, "Estimasi biaya disusun dari komponen tenaga kerja, infrastruktur, dan kontingensi. Biaya tenaga kerja dihitung dari 420 jam dikalikan Rp50.000 per jam, sedangkan biaya infrastruktur mencakup domain, hosting, kuota internet, dan cloud backup. Kontingensi sebesar 10% disiapkan untuk mengantisipasi kebutuhan tak terduga. Rincian estimasi anggaran disajikan pada Tabel 1.2.")
    table(doc, state, "Rincian Estimasi Anggaran Proyek",
          ["No", "Komponen Biaya", "Volume", "Tarif/Satuan", "Jumlah"],
          BUDGET, [1.0, 5.5, 2.2, 2.6, 3.2],
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                  WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT],
          first_col_center=True,
          source="Sumber: Dokumentasi perencanaan proyek, diolah penulis (2026)")
    add_note_box(doc, "Catatan perencanaan.", "Seluruh angka pada Tabel 1.1 dan Tabel 1.2 merupakan estimasi perencanaan, bukan realisasi pengeluaran proyek. Angka digunakan untuk menunjukkan skala usaha, alokasi waktu, dan komposisi biaya agar perencanaan proyek dapat dievaluasi secara proporsional.")
    body(doc, "Pembagian peran tim disusun agar setiap tahap memiliki penanggung jawab yang jelas. Ketua tim mengoordinasikan jadwal dan integrasi, analis sistem menangani kebutuhan dan basis data, UI/UX designer mengerjakan antarmuka, sedangkan QA dan dokumentasi memastikan pengujian serta keluaran dokumen sesuai rencana. Tabel 1.3 merangkum peran dan tanggung jawab tersebut.")
    table(doc, state, "Peran dan Tanggung Jawab Tim",
          ["No", "Nama", "NIM", "Peran", "Tanggung Jawab Utama", "Jam"],
          TEAM_ROLES, [0.7, 3.0, 1.6, 3.0, 5.2, 1.0],
          font_size=8.5,
          aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                  WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
          first_col_center=True,
          source="Sumber: Dokumentasi perencanaan proyek, diolah penulis (2026)")
