"""Cover, front matter, and chapters 1-3 of the process-group document."""

from __future__ import annotations

from pathlib import Path

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

from _pg_data import (
    ASSUMPTIONS,
    BOUNDARIES_IN,
    BOUNDARIES_OUT,
    BUDGET,
    CONSTRAINTS,
    DELIVERABLES,
    GLOBAL_PLAN,
    IDENTITY,
    INTERFACES,
    META,
    PROBLEMS,
    STAKEHOLDERS,
    SUCCESS_CRITERIA,
    TAILORING,
    TEAM,
    MATRIX,
    GROUP_COUNTS,
    GROUP_META,
    GROUP_ORDER,
    KA_COUNTS,
    KA_ORDER,
    PROCESSES,
)
from _pg_helpers import (
    add_figure,
    add_rich_text,
    add_source,
    add_section,
    add_table,
    add_table_caption,
    add_toc,
    body,
    bullet,
    callout,
    chips,
    clear_header_footer,
    heading1,
    heading2,
    heading3,
    kv_table,
    numbered,
    setup_document,
    stat_boxes,
    body as _body,
)

DIAGRAMS = Path(__file__).resolve().parent / "diagrams" / "process-groups"


def new_state(prefix: str) -> dict:
    return {"prefix": prefix, "fig": 0, "tbl": 0}


def cover(doc):
    section = doc.sections[0]
    section.top_margin = Cm(0)
    section.bottom_margin = Cm(0)
    section.left_margin = Cm(0)
    section.right_margin = Cm(0)
    section.header_distance = Cm(0)
    section.footer_distance = Cm(0)
    clear_header_footer(section)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    p.add_run().add_picture(str(DIAGRAMS / "cover.png"), width=Cm(21), height=Cm(29.7))


def front_matter(doc):
    heading1(doc, "DOKUMEN PROYEK", "Kendali Dokumen",
             "Identitas, riwayat revisi, dan dokumen terkait", page_break=False)

    rows = [
        ("Nama dokumen", "Proses Group Project \u2014 Kelompok Proses Proyek FashionStore"),
        ("Kode dokumen", META["doc_code"]),
        ("Versi / status", f"{META['version']} / {META['status']}"),
        ("Tanggal", META["date"]),
        ("Penyusun", "Kelompok 2 \u2014 Muhammad Hafizh Prasetyo, Aji Saputra, Rahmat Mubarok, Zalfa Sohibi Anli"),
        ("Pemilik dokumen", META["owner"]),
        ("Mata kuliah", META["course"]),
        ("Program studi", META["program"]),
        ("Institusi", META["university"]),
        ("Metodologi", META["method"]),
        ("Ruang lingkup", "Lima kelompok proses, 47 proses, dan artefak proyek FashionStore pada Ruang Mode"),
        ("Periode proyek", META["period"]),
    ]
    kv_table(doc, rows)

    heading2(doc, "Riwayat Revisi")
    add_table(
        doc,
        ["Versi", "Tanggal", "Ringkasan Perubahan", "Penyusun", "Status"],
        [
            ("0.1", "20 Nov 2026", "Draft struktur, pengumpulan data proyek, dan pemetaan 47 proses.", "Hafiz", "Draft"),
            ("0.9", "26 Nov 2026", "Review isi, konsistensi angka, tabel proses, dan gambar.", "Aji / Zalfa", "Review"),
            ("1.0", "28 Nov 2026", "Finalisasi, penomoran, pemeriksaan bahasa, dan persetujuan.", "Kelompok 2", "Final"),
        ],
        [1.2, 2.3, 8.2, 2.7, 2.1],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        first_col_center=True,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "Dokumen Terkait")
    add_table(
        doc,
        ["Kode", "Dokumen", "Fungsi dalam Proyek", "Status"],
        [
            ("DOC-INI-01", "Project Charter", "Dasar formal proyek dan kewenangan manajer proyek.", "Final"),
            ("DOC-PLN-08", "Project Management Plan", "Rencana terpadu dan tiga baseline proyek.", "Final"),
            ("DOC-PLN-04", "Project Schedule", "Baseline jadwal 8 minggu dan 6 milestone.", "Final"),
            ("DOC-PLN-05", "RAB & Cost Baseline", "Anggaran Rp24.343.000 dan cost baseline.", "Final"),
            ("REG-PLN-01", "Risk Register", "Dua belas risiko, respons, trigger, dan owner.", "Aktif"),
            ("DOC-PLN-06", "Communication Plan", "Rencana komunikasi dan pelaporan.", "Final"),
            ("DOC-PLN-07", "Perencanaan Perubahan", "Alur dan kewenangan change control.", "Final"),
            ("Laporan TA", "Laporan Tugas Akhir", "Konteks sistem, analisis, desain, dan pengujian.", "Final"),
        ],
        [2.4, 4.6, 7.3, 2.2],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
    )
    add_source(doc, "Sumber: Dokumentasi proyek FashionStore (2026)")

    callout(doc, "Cara menggunakan dokumen.",
            "Dokumen ini adalah narasi integratif process group, bukan pengganti Project Management Plan. "
            "Setiap artefak yang disebut memiliki kode dan dapat ditemukan pada Lampiran C. "
            "Angka yang digunakan adalah baseline perencanaan; realisasi diisi pada Activity Tracking Table dan laporan mingguan.",
            kind="info")

    # TOC
    heading1(doc, "NAVIGASI DOKUMEN", "Daftar Isi",
             "Bab, subbab, dan seluruh kelompok proses", page_break=True)
    add_toc(doc, r'TOC \o "1-3" \h \z \u',
            "Daftar isi akan diperbarui otomatis oleh Microsoft Word.",
            "Nomor halaman menggunakan angka Romawi untuk bagian awal dan angka Arab untuk isi utama.")

    heading1(doc, "DAFTAR TABEL", "Daftar Tabel", "Seluruh tabel pada dokumen", page_break=True)
    add_toc(doc, r'TOC \h \z \t "Caption Tabel,1"',
            "Daftar tabel akan diperbarui otomatis oleh Microsoft Word.")

    heading1(doc, "DAFTAR GAMBAR", "Daftar Gambar", "Seluruh gambar pada dokumen", page_break=True)
    add_toc(doc, r'TOC \h \z \t "Caption Gambar,1"',
            "Daftar gambar akan diperbarui otomatis oleh Microsoft Word.")

    # Executive summary
    heading1(doc, "RINGKASAN", "Ringkasan Eksekutif",
             "Mengapa lima kelompok proses ini penting bagi FashionStore", page_break=True)
    body(doc, "Dokumen ini menerjemahkan lima kelompok proses PMBOK Edisi Kelima \u2014 Initiating, Planning, "
              "Executing, Monitoring and Controlling, dan Closing \u2014 menjadi rencana kerja yang konkret untuk "
              "FashionStore, aplikasi e-commerce fashion berbasis Laravel yang dikembangkan sebagai tugas akhir "
              "mata kuliah Manajemen Proyek Sistem Informasi. Kerangka ini digunakan karena mampu menunjukkan "
              "kapan pekerjaan dilakukan, siapa yang bertanggung jawab, artefak apa yang dihasilkan, dan bagaimana "
              "keberhasilan diukur.")
    body(doc, "FashionStore bukan proyek teoretis. Aplikasi memiliki storefront pelanggan, panel admin, basis data "
              "transaksi, otomasi stok, laporan penjualan, dan ekspor Excel. Dalam 8 minggu, empat anggota tim harus "
              "menghasilkan produk yang dapat dijalankan, diuji, didemokan, dan dipertanggungjawabkan. Karena itu, "
              "setiap proses diberi konteks proyek: pemilik, waktu, output, dan bukti penyelesaian.")
    body(doc, "Dari 47 proses, 24 berada pada kelompok Perencanaan, 11 pada Pemantauan dan Pengendalian, 8 pada "
              "Pelaksanaan, 2 pada Inisiasi, dan 2 pada Penutupan. Komposisi ini mencerminkan karakter proyek: "
              "pekerjaan teknis relatif singkat, tetapi perencanaan dan pengendalian harus disiplin karena waktu "
              "dan kapasitas tim terbatas. Dokumen ini tidak menambah birokrasi; ia menggabungkan artefak yang "
              "sering terpisah menjadi satu sistem kerja yang ringan dan dapat diaudit.")
    body(doc, "Hasil yang diharapkan bukan sekadar daftar proses, melainkan jejak yang dapat ditelusuri dari "
              "kebutuhan \u2192 WBS \u2192 jadwal \u2192 anggaran \u2192 tes \u2192 UAT \u2192 serah terima. "
              "Dengan cara ini, dosen dapat menilai kedalaman penerapan manajemen proyek, sementara tim memperoleh "
              "alat kerja yang benar-benar dipakai setiap minggu.")

    stat_boxes(doc, [
        ("5", "kelompok proses", "Inisiasi sampai penutupan"),
        ("47", "proses PMBOK", "2 \u2013 24 \u2013 8 \u2013 11 \u2013 2"),
        ("8", "minggu", "40 hari kerja efektif"),
        ("Rp24,34", "juta", "termasuk kontingensi 10%"),
    ])

    callout(doc, "Tiga pesan utama.",
            "(1) Kelima kelompok proses dipakai untuk menjaga ketertelusuran, bukan menambah birokrasi. "
            "(2) Baseline lingkup, jadwal, dan biaya harus disetujui sebelum build dimulai. "
            "(3) Setiap minggu harus menghasilkan increment, bukti uji, dan keputusan yang tercatat.",
            kind="success")

    heading2(doc, "Peta Cepat Dokumen")
    add_table(
        doc,
        ["Bagian", "Pembaca akan menemukan"],
        [
            ("Bab 1\u20133", "Konteks, profil proyek, project boundaries, kerangka lima kelompok proses, matriks 47 proses, dan tailoring."),
            ("Bab 4\u20138", "Penerapan setiap kelompok proses: definisi, tujuan, mekanisme, daftar proses, dokumen, gate, dan catatan."),
            ("Bab 9", "Integrasi lima kelompok proses ke dalam ritme 8 minggu, phase gate, siklus pengendalian, RACI, dan traceability."),
            ("Bab 10", "Kesimpulan dan saran penerapan process group pada proyek berikutnya."),
            ("Lampiran A", "Jawaban Penugasan Pertemuan 03: dokumen per kelompok, 10 area pengetahuan, dan 5 kelompok proses."),
            ("Lampiran B\u2013H", "Master process register, artifact register, risk register, formulir perubahan, checklist penutupan, glosarium, dan referensi."),
        ],
        [3.0, 13.5],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")


def bab1(doc):
    state = new_state("1")
    heading1(doc, "BAB 1  \u00b7  KONTEKS DAN TUJUAN DOKUMEN", "Bab 1  Pendahuluan",
             "Mengapa process group perlu dipahami sebagai sistem kerja", page_break=True)

    heading2(doc, "1.1  Latar Belakang")
    body(doc, "Perkembangan kanal penjualan digital membuat toko fashion perlu menghadirkan katalog yang selalu "
              "diperbarui, informasi stok yang akurat, dan proses pemesanan yang dapat dilacak. Ketika aktivitas "
              "tersebut masih dikelola melalui pesan singkat, spreadsheet, atau pencatatan manual, muncul tiga "
              "masalah yang saling terkait: pelanggan sulit menemukan varian yang tersedia, admin berisiko salah "
              "mengurangi stok, dan laporan penjualan membutuhkan waktu lama untuk disusun.")
    body(doc, "FashionStore dirancang sebagai aplikasi e-commerce fashion berbasis Laravel untuk menjawab masalah "
              "tersebut. Aplikasi menyediakan storefront bagi pelanggan, panel admin untuk mengelola kategori, "
              "produk, pelanggan, pesanan, stok, dan laporan, serta ekspor Excel untuk kebutuhan evaluasi penjualan. "
              "Ruang lingkupnya mencakup katalog dengan varian ukuran dan warna, keranjang berbasis sesi, checkout "
              "dengan tiga metode pembayaran simulasi, riwayat pesanan, pengurangan dan pengembalian stok otomatis, "
              "serta dashboard operasional.")
    body(doc, "Proyek ini memiliki batasan yang nyata. Waktu pengerjaan hanya 8 minggu, kapasitas tim 420 jam-orang, "
              "dan anggaran Rp24.343.000. Empat anggota tim harus bekerja paralel pada backend, frontend, basis data, "
              "pengujian, dokumentasi, dan deployment. Dalam kondisi seperti ini, praktik manajemen proyek bukan "
              "pelengkap akademik, melainkan mekanisme untuk menjaga agar pekerjaan tetap terprioritaskan, keputusan "
              "dapat ditelusuri, dan hasil dapat diterima tepat waktu.")
    body(doc, "Materi Pertemuan 03 menempatkan lima kelompok proses sebagai kerangka besar manajemen proyek: "
              "Inisiasi, Perencanaan, Pelaksanaan, Pemantauan dan Pengendalian, serta Penutupan. Dokumen ini "
              "menjawab materi tersebut secara substantif: setiap kelompok proses dijelaskan melalui definisi, "
              "tujuan, mekanisme, daftar proses, dokumen, penerapan pada FashionStore, dan kriteria keluar. "
              "Dengan demikian, pembaca tidak hanya melihat daftar istilah, tetapi memperoleh gambaran tentang "
              "bagaimana proses tersebut menghasilkan artefak dan memengaruhi keputusan proyek.")

    heading2(doc, "1.2  Tujuan dan Manfaat Dokumen")
    body(doc, "Dokumen ini memiliki lima tujuan. Pertama, menyajikan lima kelompok proses PMBOK secara lengkap dan "
              "konsisten. Kedua, memetakan setiap kelompok proses ke konteks FashionStore, termasuk peran, waktu, "
              "dan artefaknya. Ketiga, menghubungkan perencanaan dengan eksekusi, pengendalian, dan penutupan. "
              "Keempat, menyediakan dasar penilaian kinerja melalui baseline, metrik, dan phase gate. Kelima, "
              "menjadi rujukan tunggal bagi tim ketika terjadi perubahan, konflik prioritas, atau kebutuhan audit "
              "akademik.")
    body(doc, "Manfaatnya bersifat praktis. Bagi tim, dokumen ini mengurangi ketergantungan pada ingatan dan pesan "
              "chat karena keputusan penting memiliki tempat penyimpanan yang jelas. Bagi dosen pengampu dan "
              "penguji, dokumen ini menunjukkan jejak penalaran: mengapa suatu fitur dipilih, bagaimana risiko "
              "dinilai, bagaimana perubahan dikendalikan, dan bagaimana hasil diverifikasi. Bagi pengembang "
              "berikutnya, dokumen ini menjadi titik awal untuk memahami arsitektur, batasan, dan keputusan yang "
              "membentuk versi 1.0.")
    body(doc, "Secara lebih spesifik, dokumen ini membantu tim untuk:")
    numbered(doc, [
        "Mengetahui kapan setiap kelompok proses dimulai dan diakhiri.",
        "Mengetahui proses apa saja yang harus dijalankan pada setiap kelompok.",
        "Mengetahui artefak apa yang harus dihasilkan dan siapa pemiliknya.",
        "Mengetahui kriteria keluar (exit criteria) yang harus dipenuhi sebelum berpindah gate.",
        "Menjaga konsistensi antara charter, PMP, jadwal, anggaran, pengujian, dan serah terima.",
    ])

    heading2(doc, "1.3  Ruang Lingkup Dokumen")
    body(doc, "Dokumen berfokus pada manajemen proyek, bukan pada tutorial pemrograman. Detail implementasi teknis "
              "seperti isi controller, sintaks Blade, atau konfigurasi server tetap merujuk pada README dan "
              "repositori. Dokumen ini menjelaskan apa yang harus dikelola, siapa yang bertanggung jawab, kapan "
              "pekerjaan dilakukan, bukti apa yang harus dihasilkan, dan bagaimana keberhasilan diukur.")
    body(doc, "Seluruh 47 proses PMBOK edisi kelima tercakup. Penerapan disesuaikan dengan skala proyek akademik "
              "melalui tailoring yang dijelaskan pada Bab 3. Proses yang biasanya menghasilkan dokumen sangat "
              "formal, seperti pengadaan dan analisis risiko kuantitatif, dijalankan dalam bentuk yang proporsional "
              "tanpa menghilangkan substansinya.")
    add_table_caption(doc, state, "Ruang lingkup dokumen")
    add_table(
        doc,
        ["Cakupan", "Rincian"],
        [
            ("Kelompok proses", "Inisiasi, Perencanaan, Pelaksanaan, Pemantauan dan Pengendalian, Penutupan."),
            ("Proses", "47 proses PMBOK Edisi Kelima, dipetakan ke konteks FashionStore."),
            ("Artefak", "Charter, PMP, WBS, jadwal, RAB, risk register, communication plan, CRF, laporan, BAST."),
            ("Peran", "Manajer proyek, analis, frontend, QA, sponsor/dosen, pemilik toko."),
            ("Waktu", "8 minggu, dari kick-off sampai penutupan."),
            ("Batasan", "Pembayaran simulasi, satu toko, satu bahasa, tanpa integrasi eksternal transaksional."),
        ],
        [3.6, 12.9],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "1.4  Metodologi dan Sumber Data")
    body(doc, "Penyusunan dokumen menggunakan empat lapis sumber. Daftar dan urutan kelompok proses diambil dari "
              "materi Pertemuan 03, Process Group Project. Fakta proyek, tim, anggaran, jadwal, dan risiko diambil "
              "dari Project Charter & Project Overview Statement FashionStore. Fitur, teknologi, struktur data, dan "
              "alur aplikasi diverifikasi melalui README repositori. Terakhir, penerapan tiap proses divalidasi "
              "terhadap struktur repositori dan artefak yang benar-benar dapat dihasilkan tim.")
    body(doc, "Kerangka yang digunakan adalah PMBOK Guide edisi kelima karena edisi tersebut memuat 47 proses, "
              "sesuai jumlah pada materi. Satu kekeliruan penulisan pada slide sumber, yaitu \u201cPlan Risk "
              "Progress\u201d, dikoreksi menjadi \u201cPlan Risk Responses\u201d (proses 8.5). Koreksi ini mengikuti "
              "nama resmi PMBOK dan tidak mengubah jumlah maupun urutan proses.")
    body(doc, "Validasi dilakukan dengan tiga cara. Pertama, pemeriksaan jumlah: 2 proses Inisiasi, 24 Perencanaan, "
              "8 Pelaksanaan, 11 Pemantauan dan Pengendalian, dan 2 Penutupan. Kedua, pemeriksaan area pengetahuan: "
              "6, 6, 7, 4, 3, 4, 3, 6, 4, dan 4 proses. Ketiga, pemeriksaan keterlacakan: setiap proses memiliki "
              "output yang dapat dihubungkan ke artefak, milestone, atau keputusan proyek.")
    add_table_caption(doc, state, "Sumber data dan penggunaannya")
    add_table(
        doc,
        ["Sumber", "Informasi yang Diambil", "Penggunaan"],
        [
            ("Materi Pertemuan 03", "Definisi, tujuan, mekanisme, dan daftar proses per kelompok.", "Kerangka Bab 3\u20138."),
            ("Project Charter", "Tujuan, scope, tim, jadwal, anggaran, risiko awal.", "Bab 2 dan baseline."),
            ("Laporan Tugas Akhir", "Analisis sistem, kebutuhan, desain, pengujian, pemeliharaan.", "Konteks dan bukti."),
            ("README repositori", "Fitur, teknologi, struktur proyek, cara menjalankan.", "Validasi teknis."),
            ("PMBOK Edisi Kelima", "Nama resmi 47 proses dan area pengetahuan.", "Penomoran dan definisi."),
        ],
        [4.2, 8.0, 4.3],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "1.5  Struktur Dokumen")
    body(doc, "Dokumen disusun dalam sepuluh bab dan delapan lampiran. Bab 1 sampai 3 membangun konteks dan kerangka. "
              "Bab 4 sampai 8 membahas lima kelompok proses secara berurutan. Bab 9 menyatukan proses ke dalam ritme "
              "delapan minggu. Bab 10 merangkum kesimpulan dan saran. Lampiran menyediakan jawaban penugasan, "
              "register, formulir, checklist, glosarium, dan referensi yang dapat langsung digunakan.")
    add_table_caption(doc, state, "Struktur dokumen")
    add_table(
        doc,
        ["Bab", "Judul", "Isi Utama"],
        [
            ("1", "Pendahuluan", "Latar belakang, tujuan, ruang lingkup, metodologi, konvensi, batasan."),
            ("2", "Profil Proyek dan Project Boundaries", "Identitas, masalah, sasaran, deliverable, tim, jadwal, anggaran, batas, stakeholder."),
            ("3", "Kerangka Lima Kelompok Proses", "PMBOK, process group vs knowledge area, distribusi, matriks, tailoring, artefak."),
            ("4", "Inisiasi Proyek", "Dua proses, dokumen, penerapan, gate inisiasi."),
            ("5", "Perencanaan Proyek", "Dua puluh empat proses, sepuluh dokumen project plan, baseline, gate perencanaan."),
            ("6", "Pelaksanaan Proyek", "Delapan proses, work result guideline, SDLC, gate pelaksanaan."),
            ("7", "Pemantauan dan Pengendalian", "Sebelas proses, tujuh dokumen kontrol, metrik, change control, gate."),
            ("8", "Penutupan Proyek", "Dua proses, dokumen serah terima, checklist, lessons learned, gate penutupan."),
            ("9", "Integrasi Lima Kelompok Proses", "Peta per minggu, phase gate, siklus mingguan, RACI, traceability."),
            ("10", "Penutup", "Kesimpulan dan saran."),
        ],
        [1.1, 4.8, 10.6],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "1.6  Konvensi Penulisan dan Penamaan")
    body(doc, "Nama resmi proses ditulis dalam bahasa Inggris sesuai PMBOK, diikuti terjemahan Indonesia. Kode "
              "proses menggunakan format area pengetahuan.nomor, misalnya 3.6 untuk Develop Schedule. Kode ini "
              "konsisten digunakan pada tabel, register, dan peta mingguan sehingga pembaca dapat melacak satu "
              "proses dari daftar isi sampai lampiran.")
    body(doc, "Artefak diberi kode agar tidak terjadi duplikasi versi. DOC digunakan untuk dokumen perencanaan, "
              "REG untuk register, REP untuk laporan, FRM untuk formulir, dan CHK untuk checklist. Status RAG "
              "(hijau, kuning, merah) digunakan pada laporan mingguan untuk menunjukkan kesehatan lingkup, jadwal, "
              "biaya, mutu, dan risiko.")
    add_table_caption(doc, state, "Konvensi penulisan dan penamaan")
    add_table(
        doc,
        ["Elemen", "Format", "Contoh"],
        [
            ("Nama proses", "English (Indonesia)", "Develop Schedule (Menyusun Jadwal)"),
            ("Kode proses", "Area.nomor", "3.6, 8.5, 10.1"),
            ("Kode dokumen", "DOC-<kelompok>-<nomor>", "DOC-PLN-08, DOC-INI-01"),
            ("Kode register", "REG-<kelompok>-<nomor>", "REG-PLN-01, REG-CTL-03"),
            ("Kode laporan", "REP-<kelompok>-<nomor>", "REP-CTL-01, REP-CLS-02"),
            ("Kode formulir", "FRM-<kelompok>-<nomor>", "FRM-CTL-01"),
            ("Kode checklist", "CHK-<kelompok>-<nomor>", "CHK-CLS-01"),
            ("Status RAG", "Hijau / Kuning / Merah", "Hijau: SPI/CPI \u2265 0,95"),
        ],
        [3.6, 5.3, 7.6],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "1.7  Batasan dan Asumsi Penyusunan")
    body(doc, "Dokumen ini adalah baseline perencanaan yang juga berfungsi sebagai panduan pelaksanaan. Angka "
              "realisasi, misalnya jam aktual atau biaya aktual, belum tersedia pada saat baseline disusun dan harus "
              "diisi pada laporan mingguan. Oleh karena itu, contoh perhitungan dalam dokumen ini dimaksudkan untuk "
              "menunjukkan cara kerja, bukan menggantikan data aktual. Dokumen juga tidak memuat data keuangan riil "
              "Ruang Mode, data pelanggan nyata, atau kredensial produksi. Nama proyek menggunakan FashionStore "
              "sesuai Project Charter; pada sebagian materi repositori aplikasi disebut Ruang Mode atau Toko Online "
              "Fashion, dan kedua nama tersebut merujuk pada produk yang sama.")


def bab2(doc):
    state = new_state("2")
    heading1(doc, "BAB 2  \u00b7  KONTEKS BISNIS, BASELINE, DAN BATAS PROYEK",
             "Bab 2  Profil Proyek dan Project Boundaries",
             "Apa yang dibangun, mengapa penting, dan di mana batasnya", page_break=True)

    heading2(doc, "2.1  Identitas Proyek")
    body(doc, "Identitas berikut menjadi rujukan tunggal untuk penulisan kode, penamaan artefak, dan penyusunan "
              "laporan. Angka pada tabel diambil dari Project Charter dan telah diselaraskan dengan struktur biaya "
              "pada dokumen ini.")
    add_table_caption(doc, state, "Identitas proyek FashionStore")
    add_table(doc, ["Atribut", "Keterangan"], IDENTITY, [4.4, 12.1],
              aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT], bold_first_col=True)
    add_source(doc, "Sumber: Project Charter FashionStore (2026)")

    heading2(doc, "2.2  Konteks Bisnis dan Masalah")
    body(doc, "FashionStore tidak dibangun untuk menambah kanal digital yang sekadar terlihat modern. Aplikasi ini "
              "menjawab tujuh titik gesek operasional yang muncul ketika katalog, stok, pesanan, laporan, dan akses "
              "data dikelola secara terpisah. Tabel berikut menghubungkan masalah, dampak, dan respons solusi.")
    add_table_caption(doc, state, "Masalah bisnis dan respons solusi")
    add_table(
        doc,
        ["No", "Area", "Masalah Berjalan", "Dampak", "Respons FashionStore"],
        PROBLEMS,
        [0.8, 2.4, 5.3, 4.0, 4.0],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Hasil analisis proses bisnis, diolah penulis (2026)")

    heading2(doc, "2.3  Tujuan, Sasaran, dan Kriteria Keberhasilan")
    body(doc, "Tujuan proyek dinyatakan dalam hasil yang dapat diamati. Setiap sasaran memiliki indikator dan cara "
              "verifikasi agar tidak berhenti sebagai pernyataan normatif. Kriteria berikut menjadi dasar penilaian "
              "pada gate G5 dan G6.")
    add_table_caption(doc, state, "Sasaran proyek dan kriteria keberhasilan")
    add_table(
        doc,
        ["Kode", "Sasaran", "Indikator", "Target", "Verifikasi"],
        SUCCESS_CRITERIA,
        [1.0, 3.4, 5.0, 4.0, 3.1],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Project Charter FashionStore (2026)")

    heading2(doc, "2.4  Deliverable")
    body(doc, "Deliverable dikelompokkan menjadi produk, data, dokumentasi, dan materi presentasi. Setiap butir "
              "memiliki kriteria penerimaan yang dapat diperiksa pada akhir proyek.")
    add_table_caption(doc, state, "Deliverable dan kriteria penerimaan")
    add_table(
        doc,
        ["Kode", "Deliverable", "Deskripsi", "Kriteria Penerimaan"],
        DELIVERABLES,
        [1.0, 4.0, 7.1, 4.4],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "2.5  Tim dan Tanggung Jawab")
    body(doc, "Tim terdiri atas empat anggota dengan peran yang saling melengkapi. Pembagian jam bukan hanya angka "
              "anggaran; ia menjadi dasar alokasi kapasitas pada jadwal dan pengendalian biaya. Setiap work package "
              "memiliki satu akuntabel utama meskipun dikerjakan bersama.")
    add_table_caption(doc, state, "Tim proyek dan alokasi kapasitas")
    add_table(
        doc,
        ["No", "Nama", "NIM", "Peran", "Tanggung Jawab Utama", "Jam"],
        [(str(i + 1), name, nim, role, duty, hours) for i, (name, nim, role, duty, hours) in enumerate(TEAM)],
        [0.7, 3.1, 1.6, 3.2, 6.9, 1.0],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Project Charter FashionStore (2026)")

    heading2(doc, "2.6  Jadwal Makro")
    body(doc, "Jadwal disusun dalam enam fase dengan dependency yang jelas. Fase backend dan frontend sengaja "
              "tumpang tindih pada Minggu 4\u20135, setelah kontrak data dan desain disepakati, agar tim tidak "
              "menunggu satu sama lain tanpa alasan. Enam milestone menjadi titik pemeriksaan formal.",
         keep_next=True)
    add_figure(doc, state, "roadmap.png",
               "Roadmap enam fase dan enam milestone proyek",
               "Sumber: Dokumentasi perencanaan proyek, diolah penulis (2026)")
    add_table_caption(doc, state, "Jadwal makro dan milestone")
    add_table(
        doc,
        ["No", "Fase", "Aktivitas Utama", "Minggu", "Jam", "Biaya", "Milestone"],
        GLOBAL_PLAN,
        [0.7, 3.0, 5.6, 1.5, 0.9, 2.1, 2.7],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT,
                WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=7.5,
    )
    add_source(doc, "Sumber: Dokumentasi perencanaan proyek, diolah penulis (2026)")

    heading2(doc, "2.7  Anggaran")
    body(doc, "Anggaran Rp24.343.000 mencakup tenaga kerja, infrastruktur, tools, dan kontingensi 10%. Kontingensi "
              "tidak digunakan untuk memperluas lingkup; ia disisihkan untuk risiko yang telah diidentifikasi dan "
              "disetujui. Biaya tenaga kerja dihitung dari 420 jam dikalikan Rp50.000 per jam.")
    add_table_caption(doc, state, "Rincian anggaran proyek")
    add_table(
        doc,
        ["No", "Komponen Biaya", "Volume", "Tarif/Satuan", "Jumlah"],
        BUDGET,
        [1.0, 6.0, 3.0, 2.6, 3.9],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi perencanaan proyek, diolah penulis (2026)")
    callout(doc, "Catatan anggaran.",
            "Seluruh angka merupakan estimasi perencanaan, bukan realisasi pengeluaran. Angka digunakan untuk "
            "menunjukkan skala usaha, alokasi waktu, dan komposisi biaya agar perencanaan dapat dievaluasi secara "
            "proporsional. Realisasi dicatat pada Estimate Cost at Completion.",
            kind="info")

    heading2(doc, "2.8  Project Boundaries")
    body(doc, "Project boundaries adalah batas antara apa yang akan dan tidak akan dikerjakan. Pada proyek akademik, "
              "risiko terbesar bukan kekurangan ide, melainkan ide yang terus bertambah setelah jadwal dan anggaran "
              "disetujui. Batas berikut disepakati pada gate G2 dan hanya dapat diubah melalui change control.",
         keep_next=True)
    add_figure(doc, state, "boundaries.png",
               "Batas proyek FashionStore: di dalam dan di luar lingkup",
               "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Selain batas lingkup, terdapat batas antarmuka yang perlu dipahami tim. Batas ini menjelaskan di mana "
              "sistem berinteraksi dengan pengguna, data, organisasi, waktu, dan biaya. Dengan batas yang jelas, "
              "tim dapat menolak permintaan yang berada di luar kendali proyek tanpa terkesan tidak kooperatif.")
    add_table_caption(doc, state, "Batas antarmuka proyek")
    add_table(
        doc,
        ["Bidang", "Batas", "Konsekuensi"],
        INTERFACES,
        [3.4, 4.4, 8.7],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "2.9  Pemangku Kepentingan")
    body(doc, "Stakeholder register mencatat delapan pihak yang memengaruhi atau terpengaruh proyek. Setiap pihak "
              "dinilai dari sisi power, interest, strategi keterlibatan, dan kebutuhan informasi. Penilaian ini "
              "menjadi dasar communication plan pada Bab 5.")
    add_table_caption(doc, state, "Pemangku kepentingan dan strategi keterlibatan")
    add_table(
        doc,
        ["Kode", "Pemangku Kepentingan", "Peran", "Power", "Interest", "Strategi", "Kebutuhan Utama"],
        STAKEHOLDERS,
        [0.9, 3.0, 2.7, 1.2, 1.3, 2.7, 4.7],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=7.8,
    )
    add_source(doc, "Sumber: Analisis stakeholder, diolah penulis (2026)")

    heading2(doc, "2.10  Asumsi dan Batasan")
    body(doc, "Asumsi dan batasan dicatat karena keduanya memengaruhi keputusan. Jika asumsi berubah, tim tidak "
              "boleh diam-diam mengubah rencana; perubahan harus dinilai melalui proses 1.5. Tabel berikut "
              "merangkum asumsi dan batasan yang berlaku sepanjang proyek.")
    add_table_caption(doc, state, "Asumsi proyek")
    add_table(
        doc,
        ["Kode", "Asumsi", "Implikasi"],
        ASSUMPTIONS,
        [1.0, 8.0, 7.5],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Project Charter FashionStore (2026)")
    add_table_caption(doc, state, "Batasan proyek")
    add_table(
        doc,
        ["Kode", "Batasan", "Konsekuensi"],
        CONSTRAINTS,
        [1.0, 8.0, 7.5],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Project Charter FashionStore (2026)")

    heading2(doc, "2.11  Faktor Keberhasilan")
    body(doc, "Faktor keberhasilan berikut menjadi dasar penilaian phase gate dan laporan mingguan. Setiap faktor "
              "memiliki baseline, target, dan pemilik sehingga tidak menunggu evaluasi akhir.")
    add_table_caption(doc, state, "Faktor keberhasilan dan pemiliknya")
    add_table(
        doc,
        ["Faktor", "Baseline", "Target", "Pemilik"],
        [
            ("Scope terkendali", "15 kebutuhan fungsional", "Tidak ada fitur di luar WBS", "Aji"),
            ("Jadwal", "8 minggu, 6 milestone", "Semua milestone tercapai \u00b12 hari", "Hafiz"),
            ("Biaya", "Rp24.343.000", "EAC \u2264 BAC", "Aji"),
            ("Mutu", "8 metrik mutu", "\u226595% test lulus, 0 defect kritis", "Zalfa"),
            ("Tim", "420 jam-orang", "Kapasitas terpakai \u226590%", "Hafiz"),
            ("Stakeholder", "8 stakeholder", "Kepuasan dan sign-off tepat waktu", "Zalfa"),
        ],
        [3.2, 4.4, 6.2, 2.7],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        bold_first_col=True, font_size=7.6,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")


def bab3(doc):
    state = new_state("3")
    heading1(doc, "BAB 3  \u00b7  KERANGKA, MATRIKS, DAN TAILORING",
             "Bab 3  Kerangka Lima Kelompok Proses",
             "Process group, knowledge area, dan penyesuaian untuk proyek 8 minggu", page_break=True)

    heading2(doc, "3.1  Mengapa PMBOK Edisi Kelima")
    body(doc, "Materi Pertemuan 03 menggunakan struktur 47 proses yang khas PMBOK Guide edisi kelima. Struktur ini "
              "dipilih karena tiga alasan: jumlahnya sesuai permintaan tugas, cakupan area pengetahuannya lengkap "
              "untuk proyek aplikasi, dan hubungan input\u2013output-nya cukup eksplisit untuk dijadikan dasar "
              "artefak.")
    body(doc, "PMBOK edisi yang lebih baru memang memperkenalkan pendekatan yang lebih adaptif, tetapi tugas meminta "
              "pemetaan lima kelompok proses dan 47 proses. Dokumen ini tetap menggunakan semangat adaptif melalui "
              "tailoring: proses dijalankan secara proporsional, bukan dijadikan upacara administratif. Proyek "
              "delapan minggu tidak membutuhkan dokumen setebal proyek konstruksi, tetapi tetap membutuhkan "
              "baseline, risiko, dan bukti penerimaan.")

    heading2(doc, "3.2  Process Group vs Knowledge Area")
    body(doc, "Kelompok proses menjelaskan kapan pekerjaan dilakukan, bukan siapa yang melakukannya. Area "
              "pengetahuan menjelaskan apa yang dikelola. Satu proses dapat menghasilkan output yang dipakai oleh "
              "beberapa area pengetahuan. Karena itu, matriks 5 \u00d7 10 pada subbab 3.4 menjadi alat bantu "
              "penting: ia menunjukkan di mana proses terkonsentrasi dan area mana yang perlu dijaga agar tidak "
              "terlupakan.")
    body(doc, "Pada proyek FashionStore, kelompok proses tidak berjalan sebagai lima fase kaku yang saling "
              "terpisah. Inisiasi selesai pada Minggu 1, tetapi prinsip stakeholder management tetap berjalan "
              "sampai penutupan. Perencanaan selesai sebagai baseline pada Minggu 2, tetapi re-planning dapat "
              "terjadi bila change request disetujui. Pemantauan dan pengendalian berjalan paralel dengan "
              "pelaksanaan sejak Minggu 2. Penutupan dimulai pada Minggu 8, tetapi verifikasi deliverable sudah "
              "dimulai pada Minggu 6.")
    add_table_caption(doc, state, "Perbedaan kelompok proses dan area pengetahuan")
    add_table(
        doc,
        ["Aspek", "Kelompok Proses", "Area Pengetahuan"],
        [
            ("Pertanyaan kunci", "Kapan pekerjaan dilakukan?", "Apa yang dikelola?"),
            ("Jumlah", "5 kelompok", "10 area"),
            ("Contoh", "Inisiasi, Perencanaan, Pelaksanaan, Pengendalian, Penutupan", "Lingkup, waktu, biaya, mutu, SDM, komunikasi, risiko, pengadaan, stakeholder, integrasi"),
            ("Sifat", "Siklus dan berulang", "Kategori kompetensi"),
            ("Penggunaan", "Menentukan gate dan ritme proyek", "Menentukan rencana dan artefak"),
        ],
        [3.4, 6.4, 6.7],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: PMBOK Guide Edisi Kelima, diolah penulis (2026)")

    heading2(doc, "3.3  Distribusi 47 Proses")
    body(doc, "Distribusi 2\u201324\u20138\u201311\u20132 menunjukkan bahwa proyek ini berat pada perencanaan, "
              "tetapi tetap memiliki ruang pengendalian yang cukup. Perencanaan yang berat bukan berarti dokumen "
              "harus tebal; yang penting adalah keputusan tentang scope, jadwal, biaya, mutu, risiko, dan komunikasi "
              "tertulis dan disetujui sebelum eksekusi.",
         keep_next=True)
    add_figure(doc, state, "distribution.png",
               "Distribusi 47 proses menurut kelompok proses",
               "Sumber: PMBOK Guide Edisi Kelima, diolah penulis (2026)")
    add_table_caption(doc, state, "Kelompok proses dan fokus utamanya")
    add_table(
        doc,
        ["Kelompok", "Jumlah", "Fokus Utama", "Output Kunci"],
        [
            ("Inisiasi", "2", "Mendefinisikan proyek dan kewenangan.", "Charter, stakeholder register."),
            ("Perencanaan", "24", "Menetapkan baseline dan rencana terpadu.", "PMP, WBS, jadwal, RAB, risk register."),
            ("Pelaksanaan", "8", "Merealisasikan rencana dan menghasilkan deliverable.", "Increment, laporan, tim terkelola."),
            ("Pemantauan dan Pengendalian", "11", "Mengukur kinerja dan mengendalikan perubahan.", "Progress report, EAC, change log."),
            ("Penutupan", "2", "Menyelesaikan proyek dan menyerahkan hasil.", "BAST, laporan penutupan, lessons learned."),
        ],
        [3.8, 1.4, 6.2, 5.1],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, first_col_center=False, font_size=8.0,
    )
    add_source(doc, "Sumber: PMBOK Guide Edisi Kelima, diolah penulis (2026)")

    heading2(doc, "3.4  Matriks 5 \u00d7 10")
    body(doc, "Matriks berikut menunjukkan sebaran seluruh proses. Angka pada setiap sel adalah jumlah proses; total "
              "pada kolom dan baris harus tetap 47. Matriks ini membantu melihat di mana proyek paling padat dan "
              "area mana yang perlu dijaga agar tidak terlupakan. Konsentrasi terbesar berada pada Perencanaan "
              "Waktu (6 proses) dan Perencanaan Risiko (5 proses), sesuai karakter proyek perangkat lunak yang "
              "sarat ketidakpastian teknis.",
         keep_next=True)
    add_figure(doc, state, "matrix.png",
               "Matriks 5 kelompok proses \u00d7 10 area pengetahuan",
               "Sumber: PMBOK Guide Edisi Kelima, diolah penulis (2026)")

    heading2(doc, "3.5  Tailoring untuk Proyek Delapan Minggu")
    body(doc, "Tailoring bukan mengurangi proses, melainkan menyesuaikan kedalaman artefak dengan risiko dan skala "
              "proyek. Tabel berikut menjelaskan delapan keputusan penyesuaian yang digunakan pada FashionStore. "
              "Keputusan ini disetujui pada gate G2 dan menjadi bagian dari PMP.")
    add_table_caption(doc, state, "Tailoring proses untuk FashionStore")
    add_table(
        doc,
        ["No", "Proses/Artefak", "Penyesuaian", "Alasan"],
        TAILORING,
        [0.8, 4.0, 6.4, 5.3],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "3.6  Sistem Artefak dan Register")
    body(doc, "Satu proses baru bernilai jika output-nya dapat ditemukan kembali. Karena itu seluruh artefak diberi "
              "kode, pemilik, dan lokasi penyimpanan. Register utama berikut menjadi indeks induk; daftar lengkap "
              "terdapat pada Lampiran C.")
    add_table_caption(doc, state, "Kode dan fungsi artefak")
    add_table(
        doc,
        ["Prefiks", "Jenis", "Contoh", "Lokasi"],
        [
            ("DOC", "Dokumen perencanaan dan persetujuan", "DOC-INI-01, DOC-PLN-08", "Google Drive/Docs"),
            ("REG", "Register dan log", "REG-PLN-01, REG-CTL-03", "Google Drive/Sheet"),
            ("REP", "Laporan dan progress report", "REP-CTL-01, REP-CLS-02", "Google Drive/Docs"),
            ("FRM", "Formulir", "FRM-CTL-01", "Google Drive/Form"),
            ("CHK", "Checklist", "CHK-CLS-01", "Google Drive/Checklist"),
        ],
        [1.7, 5.4, 5.4, 4.0],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "3.7  Cara Membaca Bab 4\u20138")
    body(doc, "Bab 4 sampai 8 menggunakan struktur yang sama agar pembaca dapat membandingkan kelompok proses. "
              "Setiap bab dimulai dengan definisi, tujuan, dan mekanisme, lalu dilanjutkan dengan tabel proses, "
              "dokumen, penerapan pada FashionStore, gate, dan catatan.")
    bullet(doc, "**Definisi dan tujuan** menjelaskan mengapa kelompok proses itu ada.")
    bullet(doc, "**Mekanisme** menjelaskan urutan kegiatan dan siapa yang melakukannya.")
    bullet(doc, "**Tabel proses** memuat kode, nama proses, output utama, PIC, dan minggu pelaksanaan.")
    bullet(doc, "**Dokumen** memuat artefak yang harus dihasilkan, isi, pemilik, dan waktu.")
    bullet(doc, "**Penerapan pada FashionStore** menjelaskan bagaimana proses dijalankan dengan orang, alat, dan konteks nyata.")
    bullet(doc, "**Gate** memberi kriteria keluar yang harus dipenuhi sebelum kelompok proses berikutnya dimulai.")
    bullet(doc, "**Catatan** merangkum hal yang sering terlewat dan perlu dijaga.")
