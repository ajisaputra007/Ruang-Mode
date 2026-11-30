"""Chapters 9-10, approval page, and appendices A-H."""

from __future__ import annotations

from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

from _pg_data import (
    ASSIGNMENT_DOCS,
    COMMUNICATION_PLAN,
    DOCUMENTS,
    GATES,
    GLOSSARY,
    GROUP_META,
    GROUP_ORDER,
    KNOWLEDGE_AREAS,
    META,
    PROCESSES,
    PROCESS_GROUPS_ANSWER,
    RACI,
    REFERENCES,
    RISKS,
    TRACEABILITY,
)
from _pg_helpers import (
    FONT,
    _force_run_font,
    add_figure,
    add_rich_text,
    add_source,
    add_table,
    add_table_caption,
    body,
    bullet,
    callout,
    heading1,
    heading2,
    heading3,
    kv_table,
    numbered,
    set_cell_borders,
    set_cell_margins,
    spacer,
)


def new_state(prefix: str) -> dict:
    return {"prefix": prefix, "fig": 0, "tbl": 0}


# ---------------------------------------------------------------------------
# BAB 9 - INTEGRASI
# ---------------------------------------------------------------------------

def bab9(doc):
    state = new_state("9")
    heading1(doc, "BAB 9  \u00b7  SINTESIS",
             "Bab 9  Integrasi Lima Kelompok Proses",
             "Menyatukan 47 proses ke dalam ritme delapan minggu, gate, dan tanggung jawab",
             page_break=True)

    body(doc, "Bab 4 sampai 8 membahas lima kelompok proses secara terpisah agar setiap proses dapat "
              "dijelaskan dengan cukup dalam. Pada kenyataannya, kelimanya tidak berjalan berurutan seperti "
              "lima bab. Inisiasi dan perencanaan memang berada di awal, tetapi pelaksanaan dan pengendalian "
              "berjalan paralel, sementara penutupan sudah disiapkan sejak UAT. Bab ini menyatukan kembali "
              "kelima kelompok tersebut menjadi satu sistem kerja.")
    body(doc, "Integrasi bukan berarti menambahkan proses baru. Integrasi berarti memastikan keputusan pada "
              "satu kelompok konsisten dengan kelompok lain: charter yang disetujui menjadi dasar baseline, "
              "baseline menjadi dasar pengukuran, pengukuran menghasilkan keputusan, dan keputusan "
              "menentukan apa yang diserahkan pada penutupan.")

    heading2(doc, "9.1  Lima Kelompok sebagai Satu Alur")
    body(doc, "Gambar berikut menunjukkan hubungan antar kelompok proses. Panah tidak hanya bergerak maju, "
              "tetapi juga berulang: hasil pengendalian dapat memicu perencanaan ulang, dan perubahan yang "
              "disetujui dapat mengubah pekerjaan yang sedang berjalan.", keep_next=True)
    add_figure(doc, state, "process-groups.png",
               "Hubungan lima kelompok proses dan umpan balik pengendalian",
               "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Pada FashionStore, alur tersebut memiliki tiga sifat penting. Pertama, inisiasi dan "
              "perencanaan bersifat front-loaded: keduanya selesai pada Minggu 2 agar eksekusi memiliki "
              "baseline. Kedua, pelaksanaan dan pengendalian bersifat paralel: keduanya berjalan setiap "
              "minggu, bukan sebagai fase terpisah. Ketiga, penutupan bersifat bertahap: verifikasi dimulai "
              "pada Minggu 6, sementara serah terima dilakukan pada Minggu 8.")

    heading2(doc, "9.2  Peta Delapan Minggu")
    body(doc, "Peta berikut menghubungkan setiap minggu dengan kelompok proses yang dominan, proses kunci, "
              "gate, dan keluaran yang harus ada. Peta ini bukan jadwal detail; jadwal detail berisi 54 "
              "aktivitas pada schedule baseline. Peta ini adalah alat komunikasi untuk melihat posisi proyek "
              "secara cepat.")
    add_table_caption(doc, state, "Peta kelompok proses per minggu")
    add_table(
        doc,
        ["Minggu", "Kelompok Dominan", "Proses dan Aktivitas Kunci", "Gate", "Keluaran"],
        [
            ("W1", "Inisiasi dan awal perencanaan", "Kick-off, charter, stakeholder register, requirements.", "G1", "Charter, register, requirements."),
            ("W2", "Perencanaan", "WBS, jadwal, RAB, risk register, PMP, communication plan.", "G2", "PMP dan tiga baseline."),
            ("W3", "Pelaksanaan", "Fondasi Laravel, auth, role, migrasi, model, katalog dasar.", "G3", "Increment fondasi."),
            ("W4", "Pelaksanaan dan pengendalian", "Katalog, keranjang, frontend storefront, demo internal.", "Demo", "Increment katalog."),
            ("W5", "Pelaksanaan", "Checkout, stok, pesanan, panel admin, laporan, ekspor Excel.", "G4", "Core build terintegrasi."),
            ("W6", "Pengendalian mutu", "Black box, regression, defect triage, perbaikan.", "Test report", "UAT siap."),
            ("W7", "Pengendalian dan validasi", "UAT, stabilisasi, dokumentasi, change log.", "G5", "UAT sign-off."),
            ("W8", "Penutupan", "Deploy, demo, BAST, arsip, lessons learned, pelepasan tim.", "G6", "Rilis v1.0 dan penutupan."),
        ],
        [1.1, 3.5, 7.0, 1.3, 3.6],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=7.8,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "9.3  Phase Gate dan Keputusan")
    body(doc, "Enam gate menjadi titik pemeriksaan formal. Gate bukan sekadar tanggal, tetapi keputusan "
              "untuk melanjutkan, memperbaiki, atau mengeskalasi. Setiap gate memiliki approver yang berbeda "
              "sesuai tingkat dampaknya.")
    add_table_caption(doc, state, "Enam phase gate proyek")
    add_table(
        doc,
        ["Gate", "Kelompok", "Waktu", "Kriteria Keluar", "Approver"],
        [(g[0], g[1], g[2], g[3], g[4]) for g in GATES],
        [1.0, 3.2, 2.5, 7.4, 2.4],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=7.9,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Gate G1 dan G2 disetujui sponsor karena menetapkan kewenangan dan baseline. Gate G3 dan G4 "
              "cukup disetujui manajer proyek karena bersifat teknis dan dapat diperbaiki tanpa mengubah "
              "kontrak proyek. Gate G5 melibatkan sponsor dan pemilik karena berkaitan dengan penerimaan "
              "produk. Gate G6 menutup proyek secara formal dan memerlukan tanda tangan keduanya.")

    heading2(doc, "9.4  Forum Komunikasi Lintas Kelompok")
    body(doc, "Komunikasi menjadi jaringan yang menghubungkan kelima kelompok proses. Forum berikut tidak "
              "semuanya berupa rapat; sebagian berupa laporan tertulis dan arsip. Yang penting, setiap forum "
              "memiliki audiens, PIC, dan keluaran yang jelas.")
    add_table_caption(doc, state, "Forum komunikasi dan keluarannya")
    add_table(
        doc,
        ["Kode", "Forum", "Frekuensi", "Audiens", "Kanal", "PIC", "Keluaran"],
        [(k, forum, freq, aud, ch, pic, out) for k, forum, freq, aud, ch, pic, out in COMMUNICATION_PLAN],
        [0.8, 3.0, 2.5, 3.2, 2.4, 1.2, 3.4],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=7.4,
    )
    add_source(doc, "Sumber: Communication plan FashionStore (2026)")

    heading2(doc, "9.5  RACI Lintas Kelompok")
    body(doc, "Matriks RACI berikut menunjukkan siapa yang bertanggung jawab (R), akuntabel (A), "
              "dikonsultasikan (C), dan diinformasikan (I) pada setiap kelompok proses. Satu kelompok dapat "
              "memiliki beberapa R, tetapi hanya satu A. Pola ini mencegah keputusan tanpa pemilik.")
    add_table_caption(doc, state, "Matriks RACI lima kelompok proses")
    add_table(
        doc,
        ["Kelompok", "Hafiz (PM)", "Aji", "Rahmat", "Zalfa", "Sponsor", "Pemilik"],
        [(r[0], r[1], r[2], r[3], r[4], r[5], r[6]) for r in RACI],
        [3.2, 2.0, 1.9, 1.9, 1.9, 2.5, 2.6],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 6,
        bold_first_col=True, font_size=8.5,
    )
    add_source(doc, "Sumber: Project Team Assignment & RACI FashionStore (2026)")
    body(doc, "Pada Inisiasi, sponsor menjadi A karena piagam memerlukan persetujuan formal. Pada "
              "Perencanaan, Hafiz menjadi A karena PMP adalah tanggung jawab manajer proyek, sementara Aji "
              "menjadi R untuk WBS, jadwal, dan anggaran. Pada Pelaksanaan, Hafiz menjadi A dan tiga anggota "
              "lain menjadi R sesuai bidangnya. Pada Pengendalian, Hafiz dan Zalfa menjadi R karena "
              "pengukuran dan mutu, sedangkan Aji mendukung analisis biaya dan risiko. Pada Penutupan, "
              "sponsor kembali menjadi A karena penerimaan akhir adalah keputusan sponsor.")

    heading2(doc, "9.6  Keterlacakan dari Kebutuhan sampai Serah Terima")
    body(doc, "Keterlacakan adalah kemampuan menjawab pertanyaan: mengapa fitur ini ada, siapa yang "
              "memintanya, di mana diuji, dan kapan diterima. Tanpa keterlacakan, proyek mudah kehilangan "
              "arah ketika terjadi perubahan atau ketika penguji menanyakan dasar sebuah keputusan.",
         keep_next=True)
    add_figure(doc, state, "traceability.png",
               "Rantai keterlacakan kebutuhan sampai serah terima",
               "Sumber: Dokumentasi penulis (2026)")
    add_table_caption(doc, state, "Rantai keterlacakan proyek")
    add_table(
        doc,
        ["Tahap", "Volume/Isi", "Dokumen Bukti"],
        [(a, b, c) for a, b, c in TRACEABILITY],
        [3.2, 7.0, 6.3],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Rantai ini juga menjadi alat audit. Ketika sponsor bertanya apakah fitur checkout sudah "
              "selesai, jawabannya bukan \u201csudah\u201d atau \u201cbelum\u201d, tetapi: requirement mana yang "
              "mencakup fitur itu, work package mana yang mengerjakannya, test case mana yang mengujinya, "
              "dan apakah UAT sudah menandatanganinya. Dengan cara ini, status proyek dapat dibuktikan, "
              "bukan hanya diklaim.")

    heading2(doc, "9.7  Saling Ketergantungan Antar Kelompok")
    body(doc, "Kelima kelompok proses saling memengaruhi. Perubahan pada satu kelompok hampir selalu "
              "berdampak pada kelompok lain. Tabel berikut merangkum hubungan yang paling sering muncul "
              "selama proyek FashionStore.")
    add_table_caption(doc, state, "Dampak perubahan antar kelompok proses")
    add_table(
        doc,
        ["Jika terjadi", "Dampak Langsung", "Respons yang Diperlukan"],
        [
            ("Perubahan scope disetujui.", "Jadwal, biaya, risiko, dan UAT berubah.", "Perbarui baseline, CRF, dan communication plan."),
            ("Jadwal meleset lebih dari 5 hari.", "Biaya dan mutu tertekan.", "Rapat korektif, opsi pemulihan, eskalasi bila perlu."),
            ("Defect kritis ditemukan saat UAT.", "Penutupan tertunda.", "Perbaikan, regression test, UAT ulang."),
            ("Umpan balik pengguna mengubah prioritas.", "Backlog dan increment berubah.", "Nilai dampak, ajukan CRF, perbarui jadwal."),
            ("Risiko tinggi terpicu.", "Rencana kontingensi aktif.", "Jalankan respons, catat pada risk register, laporkan."),
        ],
        [5.0, 5.4, 6.1],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT],
        font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    callout(doc, "Integrasi bukan menambah birokrasi.",
            "Integrasi yang baik mengurangi pekerjaan, bukan menambah. Dengan satu baseline, satu register "
            "perubahan, dan satu laporan mingguan, tim tidak perlu menyusun versi berbeda untuk setiap "
            "pihak. Dokumen yang sama dipakai untuk kerja, evaluasi, dan audit.",
            kind="success")

    heading2(doc, "9.8  Ringkasan Integrasi")
    body(doc, "Secara ringkas, integrasi lima kelompok proses pada FashionStore berjalan sebagai berikut:")
    numbered(doc, [
        "Inisiasi menetapkan tujuan, kewenangan, dan pemangku kepentingan pada Minggu 1.",
        "Perencanaan menetapkan lingkup, jadwal, biaya, mutu, risiko, dan komunikasi pada Minggu 1\u20132.",
        "Pelaksanaan menghasilkan increment mingguan dari Minggu 3 sampai Minggu 7.",
        "Pengendalian mengukur kinerja setiap minggu dan mengambil keputusan korektif.",
        "Penutupan memverifikasi hasil, menyerahkan aset, dan merekam pembelajaran pada Minggu 8.",
        "Gate G1\u2013G6 memastikan perpindahan antar tahap memiliki bukti dan persetujuan.",
    ])
    body(doc, "Dengan pola ini, proyek tidak bergantung pada satu orang atau satu momen. Setiap tahap "
              "memiliki keluaran yang dapat diperiksa, dan setiap keputusan memiliki jejak. Itulah nilai "
              "utama process group: bukan dokumennya, melainkan cara berpikir yang membuat pekerjaan dapat "
              "dipertanggungjawabkan.")


# ---------------------------------------------------------------------------
# BAB 10 - PENUTUP
# ---------------------------------------------------------------------------

def bab10(doc):
    heading1(doc, "BAB 10  \u00b7  PENUTUP",
             "Bab 10  Kesimpulan dan Saran",
             "Ringkasan penerapan dan rekomendasi untuk proyek berikutnya",
             page_break=True)

    body(doc, "Dokumen ini telah memetakan lima kelompok proses PMBOK Edisi Kelima ke dalam proyek "
              "FashionStore. Seluruh 47 proses dibahas, diberi konteks, dan dihubungkan dengan artefak, "
              "peran, waktu, serta gate. Bab ini merangkum kesimpulan utama dan memberikan saran yang dapat "
              "dipakai pada proyek perangkat lunak berikutnya.")

    heading2(doc, "10.1  Kesimpulan")
    body(doc, "Berdasarkan pembahasan pada Bab 1 sampai 9, dapat disimpulkan bahwa:")
    numbered(doc, [
        "Lima kelompok proses memberi struktur waktu yang jelas: inisiasi pada Minggu 1, perencanaan pada "
        "Minggu 1\u20132, pelaksanaan dan pengendalian pada Minggu 3\u20137, serta penutupan pada Minggu 8.",
        "Sebaran 47 proses, yaitu 2 inisiasi, 24 perencanaan, 8 pelaksanaan, 11 pemantauan dan pengendalian, "
        "serta 2 penutupan, sesuai dengan karakter proyek perangkat lunak berdurasi pendek yang menuntut "
        "perencanaan dan pengendalian disiplin.",
        "Inisiasi menghasilkan kewenangan formal melalui charter, penugasan tim, dan stakeholder register. "
        "Tanpa kewenangan ini, keputusan proyek mudah dipengaruhi permintaan yang tidak terprioritaskan.",
        "Perencanaan menghasilkan tiga baseline yang saling terkait: lingkup 15 kebutuhan fungsional dan 8 "
        "nonfungsional, jadwal 54 aktivitas dan 6 milestone, serta biaya Rp24.343.000 termasuk kontingensi.",
        "Pelaksanaan dan pengendalian berjalan paralel melalui increment mingguan, activity tracking, "
        "earned value, dan change control. Pola ini memungkinkan penyimpangan terdeteksi sebelum menjadi "
        "krisis.",
        "Penutupan mengubah hasil kerja menjadi aset melalui BAST, arsip, lessons learned, dan pelepasan tim. "
        "Tanpa penutupan, pengetahuan proyek hilang bersama berakhirnya penugasan.",
    ])

    heading2(doc, "10.2  Saran")
    body(doc, "Beberapa saran berikut dapat diterapkan pada proyek serupa atau pada pengembangan FashionStore "
              "berikutnya:")
    bullet(doc, "**Pertahankan gate yang ringan tetapi tegas.** Gate tidak perlu berisi puluhan dokumen; "
                "cukup kriteria keluar yang dapat diperiksa dan approver yang jelas.")
    bullet(doc, "**Gunakan rolling wave.** Rencanakan dua minggu ke depan secara rinci dan sisanya pada level "
                "work package. Ini menjaga rencana tetap relevan tanpa mengorbankan pandangan jangka panjang.")
    bullet(doc, "**Sediakan buffer integrasi.** Modul yang berjalan sendiri belum tentu berjalan saat "
                "digabungkan. Checkout, stok, dan laporan memerlukan waktu integrasi khusus.")
    bullet(doc, "**Catat keputusan, bukan hanya hasil.** Keputusan yang tidak tercatat akan dipertanyakan "
                "ulang dan berpotensi menimbulkan pekerjaan ganda.")
    bullet(doc, "**Siapkan data demo lebih awal.** Data demo yang lengkap memperlancar UAT dan demo, serta "
                "mengurangi risiko kesan produk belum selesai.")
    bullet(doc, "**Ukur dengan data yang tersedia.** Jangan memilih metrik yang memerlukan alat baru atau "
                "pengumpulan data rumit; pilih metrik yang benar-benar dapat diisi setiap minggu.")

    heading2(doc, "10.3  Langkah Adopsi Ringkas", page_break_before=True)
    body(doc, "Untuk proyek berikutnya, lima langkah berikut dapat dipakai sebagai titik awal penerapan process "
              "group tanpa harus menunggu seluruh dokumen selesai.")
    add_table_caption(doc, new_state("10"), "Langkah adopsi process group")
    add_table(
        doc,
        ["No.", "Aktivitas", "Bukti", "Waktu"],
        [
            ("1", "Tetapkan sponsor, tujuan, dan batas proyek.", "Piagam dan surat penugasan.", "Hari 1\u20133"),
            ("2", "Susun baseline ringkas: lingkup, jadwal, biaya, risiko.", "PMP v1.0 dan tiga baseline.", "Minggu 1\u20132"),
            ("3", "Jalankan increment mingguan dengan definition of done.", "Increment dan demo.", "Minggu 3\u20137"),
            ("4", "Ukur SPI/CPI, defect, dan risiko setiap minggu.", "Progress report dan change log.", "Minggu 2\u20138"),
            ("5", "Tutup dengan verifikasi, BAST, arsip, dan lessons learned.", "BAST dan closure checklist.", "Minggu 8"),
        ],
        [1.2, 7.0, 5.4, 2.9],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "10.4  Penutup")
    body(doc, "Penerapan process group bukan tentang menghafal 47 proses. Yang lebih penting adalah membangun "
              "kebiasaan: menetapkan arah sebelum bekerja, mengukur sebelum memutuskan, mencatat sebelum "
              "melupakan, dan menyerahkan sebelum membubarkan tim. Kebiasaan inilah yang membuat proyek "
              "delapan minggu dengan empat orang dapat berjalan tanpa kehilangan kendali.")
    body(doc, "FashionStore adalah studi kasus kecil, tetapi polanya berlaku umum. Setiap proyek memiliki "
              "batas waktu, kapasitas, dan ketidakpastian. Dengan lima kelompok proses yang dijalankan secara "
              "proporsional, tim tidak hanya menghasilkan aplikasi, tetapi juga cara kerja yang dapat diulang "
              "dan dipertanggungjawabkan.")
    callout(doc, "Pesan akhir.",
            "Mulai dengan arah yang jelas, ukur dengan baseline, putuskan dengan data, dan akhiri dengan "
            "serah terima yang rapi. Itulah inti dari process group project.",
            kind="success")


# ---------------------------------------------------------------------------
# LEMBAR PENGESAHAN
# ---------------------------------------------------------------------------

def _signature_cell(cell, role, name, nim=None, date="28 November 2026"):
    cell.vertical_alignment = 1
    set_cell_borders(cell, edges=())
    set_cell_margins(cell, 120, 160, 120, 160)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    add_rich_text(p, role, size=8.5, color=None)

    p2 = cell.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(0)
    p2.paragraph_format.line_spacing = 1.0
    add_rich_text(p2, "Tanda tangan:", size=8, color=None)

    p3 = cell.add_paragraph()
    p3.paragraph_format.space_before = Pt(26)
    p3.paragraph_format.space_after = Pt(0)
    p3.paragraph_format.line_spacing = 1.0
    add_rich_text(p3, name, size=10, bold=True, color=None)

    p4 = cell.add_paragraph()
    p4.paragraph_format.space_before = Pt(0)
    p4.paragraph_format.space_after = Pt(0)
    p4.paragraph_format.line_spacing = 1.0
    if nim:
        add_rich_text(p4, f"NIM {nim}", size=8.5, color=None)
    else:
        add_rich_text(p4, "NIDN ................................", size=8.5, color=None)

    p5 = cell.add_paragraph()
    p5.paragraph_format.space_before = Pt(2)
    p5.paragraph_format.space_after = Pt(0)
    p5.paragraph_format.line_spacing = 1.0
    add_rich_text(p5, f"Tanggal: {date}", size=8, color=None)


def approval_page(doc):
    heading1(doc, "PENGESAHAN DOKUMEN", "Lembar Pengesahan",
             "Persetujuan penyusun, pemeriksa, dan dosen pengampu", page_break=True)
    body(doc, "Dokumen \u201cProses Group Project \u2014 Kelompok Proses Proyek FashionStore\u201d dengan kode "
              f"{META['doc_code']} versi {META['version']} telah disusun, diperiksa, dan disetujui sebagai "
              "bagian dari tugas mata kuliah Manajemen Proyek Sistem Informasi. Dokumen ini menjadi acuan "
              "penerapan lima kelompok proses PMBOK pada proyek FashionStore di Ruang Mode.")
    spacer(doc, 8)

    table = doc.add_table(rows=3, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    widths = (8.25, 8.25)
    for row in table.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Cm(w)

    _signature_cell(table.cell(0, 0), "Menyusun,\nKetua Tim / Project Manager",
                    "Muhammad Hafizh Prasetyo", "19245024")
    _signature_cell(table.cell(0, 1), "Memeriksa,\nAnalis Sistem",
                    "Aji Saputra", "19245043")
    _signature_cell(table.cell(1, 0), "Memeriksa,\nUI/UX dan Frontend",
                    "Rahmat Mubarok", "19245111")
    _signature_cell(table.cell(1, 1), "Memeriksa,\nQA dan Dokumentasi",
                    "Zalfa Sohibi Anli", "19245068")

    merged = table.cell(2, 0).merge(table.cell(2, 1))
    _signature_cell(merged, "Menyetujui,\nDosen Pengampu Manajemen Proyek Sistem Informasi",
                    ".......................................")

    spacer(doc, 10)
    callout(doc, "Status dokumen.",
            f"Dokumen dinyatakan {META['status'].lower()} pada {META['date']}. Revisi setelah tanggal "
            "tersebut harus melalui change control dan dicatat pada riwayat revisi.",
            kind="info")


# ---------------------------------------------------------------------------
# LAMPIRAN A - JAWABAN PENUGASAN
# ---------------------------------------------------------------------------

def lampiran_a(doc):
    state = new_state("A")
    heading1(doc, "LAMPIRAN A", "Lampiran A  Jawaban Penugasan Pertemuan 03",
             "Dokumen per kelompok, sepuluh area pengetahuan, dan lima kelompok proses",
             page_break=True)
    body(doc, "Lampiran ini menjawab tiga pertanyaan pada Penugasan Pertemuan 03 secara langsung. Jawaban "
              "disusun dalam bentuk tabel agar mudah diperiksa, lalu diikuti penjelasan singkat. Seluruh "
              "istilah mengikuti PMBOK Edisi Kelima dan konteks proyek FashionStore.")

    heading2(doc, "A.1  Dokumen pada Setiap Kelompok Proses")
    body(doc, "Pertanyaan pertama meminta dokumen yang dihasilkan pada setiap kelompok proses. Tabel berikut "
              "merangkum dokumen tersebut; daftar lengkap dengan kode dan pemilik terdapat pada Lampiran C.")
    add_table_caption(doc, state, "Dokumen per kelompok proses")
    add_table(
        doc,
        ["No", "Kelompok Proses", "Jumlah Proses", "Dokumen yang Dihasilkan"],
        [(a, b, c, d) for a, b, c, d in ASSIGNMENT_DOCS],
        [0.9, 4.2, 1.3, 10.1],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=7.9,
    )
    add_source(doc, "Sumber: PMBOK Guide Edisi Kelima dan dokumentasi proyek (2026)")

    heading2(doc, "A.2  Sepuluh Area Pengetahuan")
    body(doc, "Pertanyaan kedua meminta sepuluh area pengetahuan beserta penjelasannya. Area pengetahuan "
              "menjelaskan apa yang dikelola, sedangkan kelompok proses menjelaskan kapan pengelolaan itu "
              "dilakukan.")
    add_table_caption(doc, state, "Sepuluh area pengetahuan dan jumlah prosesnya")
    add_table(
        doc,
        ["No", "Area Pengetahuan", "Terjemahan", "Jumlah", "Fokus"],
        [(a, b, c, d, e) for a, b, c, d, e in KNOWLEDGE_AREAS],
        [0.8, 5.0, 4.5, 1.2, 5.0],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=7.8,
    )
    add_source(doc, "Sumber: PMBOK Guide Edisi Kelima, diolah penulis (2026)")

    heading2(doc, "A.3  Lima Kelompok Proses")
    body(doc, "Pertanyaan ketiga meminta lima kelompok proses. Kelima kelompok berikut membentuk siklus dari "
              "definisi sampai penutupan, dengan jumlah proses yang berbeda sesuai fungsinya.")
    add_table_caption(doc, state, "Lima kelompok proses dan fokusnya")
    add_table(
        doc,
        ["No", "Kelompok Proses", "English", "Jumlah", "Fokus"],
        [(a, b, c, d, e) for a, b, c, d, e in PROCESS_GROUPS_ANSWER],
        [0.8, 4.0, 4.5, 1.2, 6.0],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=7.9,
    )
    add_source(doc, "Sumber: Materi Pertemuan 03 dan PMBOK Guide Edisi Kelima (2026)")

    heading2(doc, "A.4  Jawaban Ringkas")
    body(doc, "**Dokumen per kelompok proses.** Inisiasi menghasilkan charter, surat penugasan tim, "
              "stakeholder register, dan notulen kick-off. Perencanaan menghasilkan PMP beserta rencana "
              "turunan, scope statement, requirements, RTM, WBS, jadwal, RAB, quality plan, HR plan, "
              "communication plan, risk register, procurement plan, stakeholder plan, dan CRF. Pelaksanaan "
              "menghasilkan work result guideline, timesheet, issue log, deliverable acceptance form, "
              "quality audit checklist, team charter, communication log, dan procurement records. "
              "Pemantauan dan pengendalian menghasilkan MoM, CRF dan log, progress report, activity tracking "
              "table, estimate cost at completion, UAT sign-off, serta defect log. Penutupan menghasilkan "
              "laporan pelaksanaan, laporan penyelesaian, berita acara penyelesaian, berita acara serah "
              "terima, closure checklist, lessons learned, asset handover, dan team release memo.")
    body(doc, "**Sepuluh area pengetahuan.** Area pengetahuan terdiri atas integrasi (6 proses), lingkup (6), "
              "waktu (7), biaya (4), mutu (3), SDM (4), komunikasi (3), risiko (6), pengadaan (4), dan "
              "pemangku kepentingan (4). Setiap area memiliki proses yang tersebar pada beberapa kelompok. "
              "Contohnya, area integrasi memiliki proses di Inisiasi (1.1), Perencanaan (1.2), Pelaksanaan "
              "(1.3), Pengendalian (1.4\u20131.5), dan Penutupan (1.6).")
    body(doc, "**Lima kelompok proses.** Kelompok proses terdiri atas Inisiasi (2 proses), Perencanaan (24), "
              "Pelaksanaan (8), Pemantauan dan Pengendalian (11), serta Penutupan (2). Urutannya menunjukkan "
              "siklus hidup proyek, tetapi pelaksanaan dan pengendalian berjalan paralel. Pada proyek "
              "FashionStore, kelima kelompok dipetakan ke delapan minggu dengan enam gate sebagai titik "
              "keputusan.")
    callout(doc, "Jawaban inti.",
            "Dokumen mengikuti kelompok proses; area pengetahuan menentukan jenis pengelolaan; kelompok "
            "proses menentukan kapan pengelolaan dilakukan. Keduanya bertemu pada 47 proses yang membentuk "
            "sistem kerja proyek.",
            kind="success")


# ---------------------------------------------------------------------------
# LAMPIRAN B - MASTER PROCESS REGISTER
# ---------------------------------------------------------------------------

def lampiran_b(doc):
    state = new_state("B")
    heading1(doc, "LAMPIRAN B", "Lampiran B  Master Process Register",
             "Empat puluh tujuh proses, output, pemilik, minggu, dan artefak",
             page_break=True)
    body(doc, "Register ini adalah indeks induk seluruh proses. Gunakan kolom kode untuk mencari proses pada "
              "bab terkait, kolom artefak untuk menemukan bukti, dan kolom minggu untuk mengetahui kapan "
              "proses dijalankan. Urutan mengikuti kode area pengetahuan, bukan urutan bab.")
    rows = []
    for p in sorted(PROCESSES, key=lambda x: tuple(int(n) for n in x["code"].split("."))):
        rows.append((p["code"], f"**{p['en']}**\n{p['id']}", p["ka"], p["group"],
                     p["output"], p["pic"], p["week"], p["artifact"]))
    add_table_caption(doc, state, "Master process register 47 proses")
    add_table(
        doc,
        ["Kode", "Proses", "Area", "Kelompok", "Output Utama", "PIC", "Minggu", "Artefak"],
        rows,
        [0.9, 5.0, 1.9, 2.1, 3.3, 0.9, 1.0, 1.4],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=6.9,
    )
    add_source(doc, "Sumber: PMBOK Guide Edisi Kelima dan dokumentasi proyek (2026)")
    body(doc, "Jumlah baris pada register ini harus tetap 47. Bila ada proses yang ditambahkan atau digabung "
              "karena tailoring, perubahan harus dicatat pada riwayat revisi dan dijelaskan pada Bab 3. "
              "Register ini tidak menggantikan penjelasan proses; ia hanya memastikan tidak ada proses yang "
              "hilang dari pemetaan.")


# ---------------------------------------------------------------------------
# LAMPIRAN C - ARTIFACT REGISTER
# ---------------------------------------------------------------------------

def lampiran_c(doc):
    state = new_state("C")
    heading1(doc, "LAMPIRAN C", "Lampiran C  Artifact Register",
             "Kode, isi, pemilik, dan waktu seluruh artefak proyek",
             page_break=True)
    body(doc, "Artifact register menggabungkan seluruh dokumen, register, laporan, formulir, dan checklist "
              "yang disebut pada Bab 4\u20138. Artefak yang muncul pada lebih dari satu kelompok proses "
              "dicatat sekali pada kelompok pertama yang menghasilkannya, dengan catatan penggunaan ulang.")
    seen = set()
    rows = []
    for group in GROUP_ORDER:
        for code, name, content, owner, week in DOCUMENTS[group]:
            if code in seen:
                continue
            seen.add(code)
            rows.append((code, name, group, content, owner, week))
    add_table_caption(doc, state, "Artifact register proyek FashionStore")
    add_table(
        doc,
        ["Kode", "Artefak", "Kelompok", "Isi Minimum", "Pemilik", "Waktu"],
        rows,
        [2.0, 4.0, 2.5, 5.2, 1.5, 1.3],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER],
        font_size=7.1,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Setiap artefak disimpan pada folder proyek di Google Drive dengan struktur per kelompok "
              "proses. Repositori Git menyimpan kode, README, dan dokumentasi teknis. Salinan final untuk "
              "arsip akademik diserahkan bersama laporan tugas akhir.")


# ---------------------------------------------------------------------------
# LAMPIRAN D - RISK REGISTER
# ---------------------------------------------------------------------------

def lampiran_d(doc):
    state = new_state("D")
    heading1(doc, "LAMPIRAN D", "Lampiran D  Risk Register",
             "Dua belas risiko, skor, respons, owner, dan trigger",
             page_break=True)
    body(doc, "Risk register ini memuat dua belas risiko yang diidentifikasi pada Minggu 1\u20132. Skor "
              "dihitung dari probabilitas \u00d7 dampak dengan skala 1\u20135. Risiko dengan skor \u226512 "
              "dikategorikan tinggi dan wajib memiliki respons serta owner.")
    add_table_caption(doc, state, "Risk register proyek FashionStore")
    add_table(
        doc,
        ["Kode", "Risiko", "Kategori", "P", "I", "Skor", "Level", "Respons", "Owner", "Trigger"],
        [(r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9]) for r in RISKS],
        [0.8, 3.7, 1.5, 0.5, 0.5, 0.7, 1.1, 3.5, 0.9, 3.3],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=6.9,
    )
    add_source(doc, "Sumber: Risk register FashionStore (2026)")
    body(doc, "Register ini ditinjau setiap Senin. Status risiko dapat berubah dari aktif menjadi tertutup, "
              "atau dari rendah menjadi tinggi bila trigger terpicu. Perubahan status dicatat pada kolom "
              "respons dan dilaporkan pada Project Progress Report. Risiko yang tidak lagi relevan tidak "
              "dihapus, tetapi ditandai tertutup agar jejaknya tetap ada.")


# ---------------------------------------------------------------------------
# LAMPIRAN E - FORMULIR PERUBAHAN
# ---------------------------------------------------------------------------

def lampiran_e(doc):
    state = new_state("E")
    heading1(doc, "LAMPIRAN E", "Lampiran E  Formulir Permintaan Perubahan",
             "Template Change Request Form dan alur persetujuannya",
             page_break=True)
    body(doc, "Formulir ini digunakan untuk setiap permintaan perubahan yang memengaruhi lingkup, jadwal, "
              "biaya, mutu, atau risiko. Formulir diisi oleh peminta, dinilai oleh manajer proyek, dan "
              "disetujui sesuai kewenangan pada Bab 7.")
    add_table_caption(doc, state, "Template Change Request Form")
    kv_table(
        doc,
        [
            ("Nomor CR", "CR-____ / FashionStore / 2026"),
            ("Tanggal", "____ / ____ / 2026"),
            ("Peminta", "Nama, peran, dan unit"),
            ("Deskripsi perubahan", "Jelaskan perubahan yang diminta secara spesifik."),
            ("Alasan", "Mengapa perubahan diperlukan? Apa dampaknya bila tidak dilakukan?"),
            ("Dampak lingkup", "Requirement/WBS yang terpengaruh."),
            ("Dampak jadwal", "Aktivitas, durasi, milestone, dan float."),
            ("Dampak biaya", "Estimasi tambahan jam dan biaya."),
            ("Dampak mutu/risiko", "Metrik mutu, risiko baru, dan respons."),
            ("Alternatif", "Opsi lain yang dipertimbangkan."),
            ("Rekomendasi PM", "Disetujui / ditunda / ditolak, disertai alasan."),
            ("Keputusan", "Disetujui / ditunda / ditolak."),
            ("Approver", "Nama, peran, tanggal, dan tanda tangan."),
        ],
        widths=(4.3, 12.2), font_size=8.5,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    heading2(doc, "E.1  Petunjuk Pengisian")
    numbered(doc, [
        "Gunakan satu formulir untuk satu perubahan; jangan menggabungkan beberapa permintaan.",
        "Tuliskan dampak secara kuantitatif bila memungkinkan, misalnya jumlah jam atau persentase jadwal.",
        "Lampirkan bukti pendukung, seperti tangkapan layar, hasil uji, atau permintaan pengguna.",
        "Catat nomor CR pada Change Request Log segera setelah formulir diterima.",
        "Setelah keputusan, perbarui baseline dan komunikasikan kepada pihak yang terdampak.",
    ])
    heading2(doc, "E.2  Lembar Persetujuan")
    add_table(
        doc,
        ["Peran", "Nama", "Keputusan", "Tanggal", "Tanda Tangan"],
        [
            ("Peminta", "", "Mengajukan", "", ""),
            ("Manajer Proyek", "Muhammad Hafizh Prasetyo", "Direkomendasikan", "", ""),
            ("Sponsor", "", "Disetujui / Ditolak", "", ""),
            ("Pemilik", "", "Disetujui / Ditolak", "", ""),
        ],
        [3.0, 5.0, 3.2, 2.0, 3.3],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.CENTER],
        font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")


# ---------------------------------------------------------------------------
# LAMPIRAN F - CHECKLIST PENUTUPAN
# ---------------------------------------------------------------------------

CLOSURE_ITEMS = [
    "Kode dibekukan dan tag rilis v1.0 dibuat.",
    "Build produksi berhasil tanpa error.",
    "Aplikasi terpasang dan dapat diakses di hosting.",
    "Migrasi dan seeder berjalan pada basis data produksi.",
    "Akun demo tersedia untuk sponsor dan penguji.",
    "UAT sign-off ditandatangani pengguna.",
    "Tidak ada defect kritis; defect minor terdokumentasi.",
    "Source code diarsipkan di repositori dan salinan ZIP.",
    "Basis data dibackup dan disimpan aman.",
    "README dan panduan deployment lengkap.",
    "Dokumen UML, ERD, desain, dan pengujian lengkap.",
    "Laporan penjualan Excel diuji dan dapat dibuka.",
    "Laporan pelaksanaan pekerjaan disetujui.",
    "Laporan penyelesaian pekerjaan disetujui.",
    "Berita acara penyelesaian pekerjaan ditandatangani.",
    "Berita acara serah terima pekerjaan ditandatangani.",
    "Aset, akun, dan kredensial diserahkan kepada pemilik.",
    "Kontrak domain dan hosting ditutup atau dialihkan.",
    "Lessons learned dicatat dan diarsipkan.",
    "Memo pelepasan tim dan knowledge transfer selesai.",
]


def lampiran_f(doc):
    state = new_state("F")
    heading1(doc, "LAMPIRAN F", "Lampiran F  Checklist Penutupan",
             "Dua puluh item verifikasi sebelum BAST ditandatangani",
             page_break=True)
    body(doc, "Checklist ini digunakan pada gate G6. Setiap item harus memiliki bukti yang dapat diperiksa. "
              "Kolom status diisi \u201cYa\u201d bila bukti lengkap, \u201cTidak\u201d bila belum, atau "
              "\u201cN/A\u201d bila tidak relevan dengan disertai alasan.")
    rows = []
    half = len(CLOSURE_ITEMS) // 2
    for i in range(half):
        rows.append((str(i + 1), CLOSURE_ITEMS[i], "\u2610",
                     str(i + half + 1), CLOSURE_ITEMS[i + half], "\u2610"))
    add_table_caption(doc, state, "Checklist penutupan 20 item")
    add_table(
        doc,
        ["No", "Item", "Status", "No", "Item", "Status"],
        rows,
        [0.7, 6.3, 1.1, 0.7, 6.3, 1.4],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        first_col_center=True, font_size=7.3,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Bila ada item berstatus \u201cTidak\u201d, proyek belum boleh ditutup. Item tersebut diberi "
              "pemilik dan tenggat, lalu dimasukkan ke daftar outstanding item. Penutupan hanya dapat "
              "dilakukan setelah seluruh item wajib berstatus \u201cYa\u201d atau disetujui sebagai "
              "pengecualian tertulis oleh sponsor.")
    heading2(doc, "F.1  Ringkasan Verifikasi")
    kv_table(
        doc,
        [
            ("Jumlah item", "20"),
            ("Item wajib", "18"),
            ("Item kondisional", "2 (kontrak dan memo pelepasan)"),
            ("Status akhir", "Lengkap / Belum lengkap"),
            ("Diverifikasi oleh", "Zalfa Sohibi Anli (QA)"),
            ("Disetujui oleh", "Muhammad Hafizh Prasetyo (PM)"),
        ],
        widths=(4.3, 12.2), font_size=8.5,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")


# ---------------------------------------------------------------------------
# LAMPIRAN G - GLOSARIUM
# ---------------------------------------------------------------------------

def lampiran_g(doc):
    state = new_state("G")
    heading1(doc, "LAMPIRAN G", "Lampiran G  Glosarium",
             "Istilah dan singkatan yang dipakai dalam dokumen",
             page_break=True)
    body(doc, "Glosarium ini membantu pembaca memahami istilah teknis dan manajerial yang muncul pada "
              "bab-bab sebelumnya. Istilah disusun alfabetis.")
    add_table_caption(doc, state, "Glosarium istilah proyek")
    add_table(
        doc,
        ["Istilah", "Kepanjangan", "Definisi"],
        [(a, b, c) for a, b, c in GLOSSARY],
        [2.2, 5.2, 9.1],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=7.9,
    )
    add_source(doc, "Sumber: PMBOK Guide Edisi Kelima dan dokumentasi proyek (2026)")


# ---------------------------------------------------------------------------
# LAMPIRAN H - REFERENSI
# ---------------------------------------------------------------------------

def _reference_item(doc, number, author, title, rest):
    p = doc.add_paragraph(style="Body Text")
    p.paragraph_format.left_indent = Cm(0.75)
    p.paragraph_format.first_line_indent = Cm(-0.75)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(0.75))
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.1
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    r = p.add_run(f"{number}.\t")
    _force_run_font(r, FONT, 9.5, False, False, None)
    r2 = p.add_run(author)
    _force_run_font(r2, FONT, 9.5, False, False, None)
    r3 = p.add_run(title)
    _force_run_font(r3, FONT, 9.5, False, True, None)
    r4 = p.add_run(rest)
    _force_run_font(r4, FONT, 9.5, False, False, None)
    return p


def lampiran_h(doc):
    heading1(doc, "LAMPIRAN H", "Lampiran H  Referensi",
             "Sumber yang dipakai dalam penyusunan dokumen",
             page_break=True)
    body(doc, "Referensi berikut mencakup standar manajemen proyek, materi perkuliahan, dokumen proyek, "
              "dokumentasi teknis, dan literatur rekayasa perangkat lunak. Format penulisan mengikuti gaya "
              "APA edisi ketujuh secara sederhana.")
    for i, (author, title, rest) in enumerate(REFERENCES, start=1):
        _reference_item(doc, i, author, title, rest)
    spacer(doc, 8)
    callout(doc, "Catatan referensi.",
            "Dokumen proyek internal (charter, PMP, laporan tugas akhir, dan README) diperlakukan sebagai "
            "sumber primer karena memuat fakta yang dipakai dalam analisis. Materi Pertemuan 03 menjadi "
            "rujukan utama untuk struktur lima kelompok proses.",
            kind="info")
