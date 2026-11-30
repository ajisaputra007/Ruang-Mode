"""Chapters 4-8: the five PMBOK process groups applied to FashionStore."""

from __future__ import annotations

from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

from _pg_data import (
    CONTROL_EXAMPLE,
    CONTROL_METRICS,
    DOCUMENTS,
    GROUP_META,
    PROCESSES,
    QUALITY_METRICS,
    RISKS,
    SDLC,
    THRESHOLDS,
    WEEKLY_CYCLE,
)
from _pg_helpers import (
    WHITE,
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
    set_cell_shading,
    spacer,
    stat_boxes,
)

FOCUS = {
    "Inisiasi": "mendefinisikan proyek dan kewenangan formal",
    "Perencanaan": "menetapkan baseline dan rencana terpadu",
    "Pelaksanaan": "merealisasikan rencana dan menghasilkan deliverable",
    "Pemantauan & Pengendalian": "mengukur kinerja dan mengendalikan perubahan",
    "Penutupan": "menyelesaikan proyek dan menyerahkan hasil",
}


def new_state(prefix: str) -> dict:
    return {"prefix": prefix, "fig": 0, "tbl": 0}


def group_band(doc, group: str):
    """Full-width coloured band that gives each group chapter a visual identity."""
    meta = GROUP_META[group]
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.rows[0].cells[0]
    cell.width = Cm(16.5)
    set_cell_shading(cell, meta["color"])
    set_cell_borders(cell, color=meta["color"], sz="4")
    set_cell_margins(cell, 150, 220, 150, 200)

    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.0
    add_rich_text(p, f"KELOMPOK PROSES {meta['no']}  \u00b7  {meta['en'].upper()}",
                  size=8, bold=True, color=WHITE)

    p2 = cell.add_paragraph()
    p2.paragraph_format.space_before = Pt(1)
    p2.paragraph_format.space_after = Pt(1)
    p2.paragraph_format.line_spacing = 1.0
    add_rich_text(p2, meta["label"], size=15, bold=True, color=WHITE)

    p3 = cell.add_paragraph()
    p3.paragraph_format.space_before = Pt(1)
    p3.paragraph_format.space_after = Pt(0)
    p3.paragraph_format.line_spacing = 1.0
    add_rich_text(p3, f"{meta['count']} proses  \u00b7  fokus: {FOCUS[group]}",
                  size=8.5, color=WHITE)
    spacer(doc, 6)
    return table


def group_stats(doc, group: str, items):
    stat_boxes(doc, items)


def process_table(doc, state, group: str, caption: str):
    rows = []
    for p in sorted([x for x in PROCESSES if x["group"] == group],
                    key=lambda x: tuple(int(n) for n in x["code"].split("."))):
        rows.append((p["code"], f"**{p['en']}**\n{p['id']}", p["ka"],
                     p["output"], p["pic"], p["week"]))
    add_table_caption(doc, state, caption)
    add_table(
        doc,
        ["Kode", "Proses", "Area", "Output Utama", "PIC", "Minggu"],
        rows,
        [1.0, 6.4, 2.0, 4.2, 1.3, 1.6],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER],
        first_col_center=True, font_size=7.5,
    )
    add_source(doc, "Sumber: PMBOK Guide Edisi Kelima, diolah penulis (2026)")


def document_table(doc, state, group: str, caption: str):
    rows = [(code, name, content, owner, week)
            for code, name, content, owner, week in DOCUMENTS[group]]
    add_table_caption(doc, state, caption)
    add_table(
        doc,
        ["Kode", "Dokumen", "Isi Minimum", "Pemilik", "Waktu"],
        rows,
        [2.2, 4.8, 7.0, 1.3, 1.2],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.CENTER],
        font_size=7.8,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")


def gate_block(doc, state, group: str, caption: str):
    gate = GROUP_META[group]["gate"]
    add_table_caption(doc, state, caption)
    kv_table(
        doc,
        [("Entry", gate["entry"]),
         ("Aktivitas", gate["activities"]),
         ("Exit", gate["exit"]),
         ("Bukti", gate["evidence"])],
        widths=(3.2, 13.3), font_size=8.5,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")


def checklist_table(doc, state, caption, rows, headers=("Item", "Bukti", "Status"),
                    widths=(8.6, 5.4, 2.5)):
    add_table_caption(doc, state, caption)
    add_table(doc, list(headers), rows, list(widths),
              aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                      WD_ALIGN_PARAGRAPH.CENTER],
              font_size=8.0)
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")


# ---------------------------------------------------------------------------
# BAB 4 - INISIASI
# ---------------------------------------------------------------------------

def bab4(doc):
    state = new_state("4")
    heading1(doc, "BAB 4  \u00b7  KELOMPOK PROSES 1",
             "Bab 4  Inisiasi Proyek",
             "Mendefinisikan proyek, menetapkan kewenangan, dan memetakan pemangku kepentingan",
             page_break=True)
    group_band(doc, "Inisiasi")

    body(doc, "Kelompok proses Inisiasi menjawab satu pertanyaan dasar: apakah proyek ini layak, jelas "
              "batasnya, dan memiliki pemilik yang berwenang? Pada FashionStore, jawaban itu tidak cukup berupa "
              "kesepakatan lisan. Tim memerlukan piagam yang disetujui, penugasan yang jelas, dan register "
              "pemangku kepentingan yang menjadi dasar komunikasi. Tanpa ketiganya, pekerjaan teknis dapat "
              "berjalan cepat tetapi salah arah.")
    body(doc, "Inisiasi bukan sekadar upacara pembukaan. Di sinilah lingkup awal dibekukan pada level yang "
              "masih kasar, anggaran disetujui sebagai plafon, dan manajer proyek menerima kewenangan untuk "
              "mengambil keputusan operasional. Bagi proyek akademik delapan minggu, inisiasi yang rapi "
              "menghemat waktu karena tim tidak perlu berdebat ulang tentang prioritas di tengah pengerjaan.")

    group_stats(doc, "Inisiasi", [
        ("2", "proses", "Integrasi dan pemangku kepentingan"),
        ("4", "dokumen", "Charter, assignment, register, notulen"),
        ("1", "gate", "G1 pada akhir Minggu 1"),
        ("1", "minggu", "Minggu 1"),
    ])

    heading2(doc, "4.1  Definisi dan Tujuan")
    body(doc, GROUP_META["Inisiasi"]["definition"])
    body(doc, "Pada konteks FashionStore, inisiasi bertujuan menghasilkan kesepakatan yang dapat dipakai "
              "oleh empat pihak sekaligus: dosen pengampu sebagai sponsor akademik, pemilik Ruang Mode "
              "sebagai sumber kebutuhan, tim sebagai pelaksana, dan pengguna operasional sebagai penerima "
              "manfaat. Kesepakatan itu harus cukup spesifik untuk mencegah salah tafsir, tetapi cukup "
              "ringkas agar tidak menunda pekerjaan.")
    body(doc, "Tujuan inisiasi proyek FashionStore adalah:")
    for item in GROUP_META["Inisiasi"]["objectives"]:
        bullet(doc, item)
    callout(doc, "Prinsip inisiasi.",
            "Kewenangan mendahului eksekusi. Selama piagam belum disetujui, tim boleh melakukan riset, "
            "prototipe, dan diskusi kebutuhan, tetapi belum boleh mengikat komitmen jadwal, biaya, atau "
            "lingkup kepada pemilik proyek. Batas ini melindungi tim dari ekspektasi yang belum disepakati.",
            kind="info")

    heading2(doc, "4.2  Mekanisme Inisiasi")
    body(doc, "Mekanisme inisiasi dijalankan dalam satu minggu dan melibatkan seluruh anggota tim. Urutannya "
              "tidak kaku, tetapi keluarannya harus lengkap sebelum gate G1 dibuka.")
    numbered(doc, GROUP_META["Inisiasi"]["mechanism"])
    body(doc, "Rapat kick-off menjadi titik temu pertama antara pemahaman dosen, kebutuhan pemilik toko, dan "
              "kapasitas tim. Agenda rapat dirancang untuk menghasilkan keputusan, bukan hanya paparan. Setiap "
              "agenda memiliki keluaran yang dicatat dalam notulen dan dibagikan pada hari yang sama. Keputusan "
              "yang tidak tercatat dianggap belum ada, sehingga tidak dapat dijadikan dasar pekerjaan.")
    add_table_caption(doc, state, "Agenda dan keluaran kick-off FashionStore")
    add_table(
        doc,
        ["Sesi", "Agenda", "Keluaran"],
        [
            ("1", "Konfirmasi masalah bisnis, pengguna, dan scope MVP.", "Daftar masalah tervalidasi dan batas lingkup awal."),
            ("2", "Penetapan peran, kapasitas, dan ritme kerja.", "Pembagian peran, kalender kapasitas, jadwal rapat."),
            ("3", "Pemilihan tools, repositori, dan definition of done.", "Repositori, papan tugas, konvensi kode."),
            ("4", "Identifikasi risiko awal, asumsi, dan batasan.", "Daftar risiko awal dan asumsi proyek."),
            ("5", "Persetujuan piagam dan rencana komunikasi.", "Charter v1.0, notulen, action item."),
        ],
        [1.2, 7.8, 7.5],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Notulen kick-off FashionStore (2026)")

    heading2(doc, "4.3  Proses Inisiasi")
    body(doc, "Kelompok Inisiasi terdiri atas dua proses. Proses 1.1 menghasilkan piagam dan kewenangan, "
              "sedangkan proses 10.1 menghasilkan pemetaan pemangku kepentingan. Keduanya berada pada area "
              "pengetahuan yang berbeda, tetapi saling melengkapi pada minggu pertama.")
    process_table(doc, state, "Inisiasi", "Dua proses pada kelompok Inisiasi")
    body(doc, "Proses 1.1 dan 10.1 sengaja berjalan paralel. Piagam membutuhkan daftar pemangku kepentingan "
              "untuk menentukan approver dan penerima informasi; sebaliknya, register membutuhkan piagam untuk "
              "mengetahui tujuan dan batas proyek. Iterasi kecil di antara keduanya normal. Yang penting, "
              "versi akhir kedua dokumen disetujui pada hari yang sama agar tidak ada perbedaan rujukan.")
    body(doc, "Output proses 10.1 bukan sekadar daftar nama. Register memuat power, interest, kebutuhan "
              "informasi, dan strategi keterlibatan. Informasi ini menjadi input communication plan pada "
              "Bab 5 dan menjadi dasar penilaian keterlibatan pada Bab 7. Dengan demikian, satu proses di "
              "Inisiasi memiliki jejak sampai penutupan.")

    heading2(doc, "4.4  Dokumen Inisiasi")
    body(doc, "Inisiasi menghasilkan empat dokumen inti. Dua dokumen bersifat otorisasi, satu dokumen bersifat "
              "pemetaan, dan satu dokumen bersifat pencatatan. Kode dokumen digunakan konsisten pada seluruh "
              "bab dan lampiran.")
    document_table(doc, state, "Inisiasi", "Dokumen dan register kelompok Inisiasi")
    body(doc, "Project Charter bukan ringkasan proposal. Ia adalah dokumen otorisasi yang menyatakan bahwa "
              "proyek boleh dilanjutkan, menetapkan manajer proyek, dan memberi batas kewenangan. Karena itu, "
              "charter harus ditandatangani sponsor. Pada proyek akademik, dosen pengampu berperan sebagai "
              "sponsor, sementara pemilik Ruang Mode memvalidasi kebutuhan bisnis.")
    add_table_caption(doc, state, "Anatomi Project Charter FashionStore")
    add_table(
        doc,
        ["Bagian", "Isi", "Keputusan FashionStore"],
        [
            ("Identitas dan tujuan", "Nama proyek, produk, sponsor, manajer, dan tujuan terukur.", "FashionStore untuk Ruang Mode; tujuan pada Bab 2."),
            ("Ruang lingkup", "Batas in/out dan deliverable utama.", "Storefront, panel admin, checkout simulasi, stok, laporan Excel."),
            ("Jadwal dan milestone", "Durasi, fase, dan gate utama.", "8 minggu, 6 fase, 6 milestone, gate G1\u2013G6."),
            ("Anggaran", "Plafon biaya dan komposisi utama.", "Rp24.343.000 termasuk kontingensi 10%."),
            ("Tim dan kewenangan", "Peran, kapasitas, dan batas keputusan PM.", "4 orang, 420 jam, PM berwenang atas keputusan operasional."),
            ("Risiko dan asumsi", "Risiko awal, asumsi, dan batasan.", "12 risiko awal; pembayaran simulasi; satu toko."),
            ("Persetujuan", "Tanda tangan sponsor dan pemilik.", "Disetujui pada gate G1, Minggu 1."),
        ],
        [3.6, 6.2, 6.7],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Project Charter FashionStore (2026)")

    heading2(doc, "4.5  Penerapan pada FashionStore")
    for paragraph in GROUP_META["Inisiasi"]["application"]:
        body(doc, paragraph)
    body(doc, "Keputusan inisiasi bukan sekadar formalitas karena setiap pilihan menutup alternatif lain. "
              "Tabel berikut mencatat keputusan yang paling memengaruhi jalannya proyek, alternatif yang "
              "ditolak, dan dampaknya terhadap delapan minggu berikutnya.")
    add_table_caption(doc, state, "Keputusan kunci pada inisiasi")
    add_table(
        doc,
        ["Keputusan", "Alternatif yang Ditolak", "Alasan", "Dampak"],
        [
            ("Scope MVP: 15 kebutuhan fungsional dan 8 nonfungsional.",
             "Menambah wishlist, blog, dan multi-vendor.",
             "Kapasitas 420 jam tidak cukup untuk fitur di luar alur belanja inti.",
             "Fokus pada katalog, keranjang, checkout, stok, dan laporan."),
            ("Laravel 13 dengan Blade dan Tailwind CSS.",
             "Framework lain atau arsitektur SPA.",
             "Tim sudah menguasai stack ini; risiko teknis lebih rendah.",
             "Waktu belajar berkurang; integrasi lebih sederhana."),
            ("SQLite untuk pengembangan, MySQL untuk produksi.",
             "Langsung MySQL sejak awal.",
             "Setup lokal cepat, tetapi migrasi tetap diuji.",
             "Perbedaan konfigurasi harus diuji pada Minggu 8."),
            ("Empat peran dengan kapasitas 130/110/100/80 jam.",
             "Pembagian jam secara merata.",
             "Beban mengikuti keahlian dan tanggung jawab.",
             "Ketua tim menjadi bottleneck yang harus dijaga."),
            ("Gate G1 pada akhir Minggu 1.",
             "Langsung masuk coding tanpa gate.",
             "Mencegah scope creep dan salah tafsir kebutuhan.",
             "Perencanaan dimulai dengan baseline yang disepakati."),
        ],
        [4.6, 4.1, 4.5, 3.3],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        font_size=7.8,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Keputusan tentang empat peran perlu penjelasan tambahan. Hafiz memegang koordinasi, arsitektur, "
              "autentikasi, checkout, dan integrasi; Aji memegang analisis, basis data, laporan, risiko, dan "
              "anggaran; Rahmat memegang UI/UX dan frontend; Zalfa memegang mutu, dokumentasi, komunikasi, "
              "deployment, dan serah terima. Pembagian ini tidak berarti bekerja sendiri-sendiri. Setiap "
              "increment tetap melalui review silang agar tidak terjadi silo pengetahuan.")

    heading2(doc, "4.6  Gate Inisiasi")
    body(doc, "Gate G1 adalah titik keputusan pertama. Tim tidak boleh masuk ke perencanaan rinci sebelum "
              "piagam disetujui, tim ditugaskan, register lengkap, dan notulen kick-off dibagikan. Gate ini "
              "sengaja sederhana agar tidak memperlambat proyek, tetapi cukup tegas untuk mencegah pekerjaan "
              "tanpa dasar.")
    gate_block(doc, state, "Inisiasi", "Kriteria gate G1")
    checklist_table(doc, state, "Checklist kelulusan gate G1", [
        ("Piagam proyek ditandatangani sponsor.", "DOC-INI-01", "Lengkap"),
        ("Surat penugasan tim memuat peran dan kapasitas.", "DOC-INI-02", "Lengkap"),
        ("Stakeholder register memuat 8 pihak dan strategi.", "REG-INI-01", "Lengkap"),
        ("Notulen kick-off memuat keputusan dan action item.", "REP-INI-01", "Lengkap"),
        ("Risiko awal, asumsi, dan batasan tercatat.", "DOC-INI-01", "Lengkap"),
    ])
    body(doc, "Bila salah satu item belum lengkap, gate tidak dibuka. Tim boleh memperbaiki dokumen dalam "
              "satu hari kerja tanpa menggeser milestone, karena Minggu 1 masih menyisakan ruang. Jika "
              "keterlambatan melebihi satu hari, manajer proyek melaporkannya sebagai isu pada rapat mingguan "
              "pertama dan menilai dampaknya terhadap jadwal perencanaan.")

    heading2(doc, "4.7  Catatan dan Pelajaran", page_break_before=True)
    body(doc, "Beberapa hal berikut sering terlewat pada inisiasi proyek akademik dan perlu dijaga:")
    bullet(doc, "Pelaksana inisiasi adalah manajer proyek dan tim; project team assignment ditandatangani "
                "pemilik proyek.")
    bullet(doc, "Assignment dapat berbentuk surat perintah kerja atau surat keterangan lain.")
    bullet(doc, "Pada proyek akademik, dosen pengampu berperan sebagai sponsor, sedangkan pemilik Ruang Mode "
                "menjadi sumber kebutuhan.")
    add_table_caption(doc, state, "Pelajaran inisiasi dan tindak lanjutnya")
    add_table(
        doc,
        ["Pelajaran", "Risiko jika diabaikan", "Tindakan"],
        [
            ("Charter terlalu umum", "Tim menebak prioritas dan keputusan tertunda.",
             "Uji charter dengan tiga pertanyaan: apa, mengapa, siapa."),
            ("Register tanpa strategi", "Pihak penting baru dilibatkan saat masalah muncul.",
             "Tambahkan kolom kepentingan, pengaruh, dan strategi."),
            ("Kick-off tanpa action item", "Rapat berakhir tanpa keputusan yang dapat dilacak.",
             "Tutup dengan notulen, pemilik, dan tenggat."),
            ("Sponsor pasif", "Perubahan lingkup tidak terkendali.",
             "Jadwalkan checkpoint sponsor pada gate G1."),
        ],
        [4.4, 6.1, 6.0],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    callout(doc, "Tiga kesalahan yang harus dihindari.",
            "(1) Charter terlalu umum sehingga tidak bisa dipakai mengambil keputusan. "
            "(2) Stakeholder register hanya berisi nama tanpa strategi keterlibatan. "
            "(3) Kick-off berakhir tanpa keputusan, action item, atau tenggat.",
            kind="warning")
    body(doc, "Inisiasi yang sehat berakhir dengan tiga hal: arah yang disepakati, kewenangan yang jelas, dan "
              "daftar pihak yang harus dilibatkan. Ketiganya menjadi modal untuk perencanaan pada Bab 5. "
              "Tanpa itu, perencanaan akan penuh asumsi yang tidak teruji dan eksekusi akan penuh negosiasi "
              "ulang.")
    body(doc, "Sebelum meninggalkan fase ini, pastikan lima kesiapan berikut sudah terpenuhi:")
    for item in [
        "Piagam ditandatangani sponsor dan dapat dipakai menjawab tiga pertanyaan keputusan.",
        "Surat penugasan memuat peran, kapasitas, dan masa berlaku yang jelas.",
        "Stakeholder register memuat delapan pihak beserta strategi keterlibatannya.",
        "Notulen kick-off mencantumkan action item, pemilik, dan tenggat.",
        "Daftar risiko awal memuat minimal lima risiko dengan trigger yang terukur.",
    ]:
        bullet(doc, item, marker="\u25a1")


# ---------------------------------------------------------------------------
# BAB 5 - PERENCANAAN
# ---------------------------------------------------------------------------

def bab5(doc):
    state = new_state("5")
    heading1(doc, "BAB 5  \u00b7  KELOMPOK PROSES 2",
             "Bab 5  Perencanaan Proyek",
             "Menerjemahkan piagam menjadi baseline lingkup, jadwal, biaya, mutu, dan risiko",
             page_break=True)
    group_band(doc, "Perencanaan")

    body(doc, "Perencanaan adalah tempat proyek mengubah ambisi menjadi angka. Piagam menyatakan bahwa "
              "FashionStore harus selesai dalam delapan minggu dengan empat orang dan anggaran terbatas; "
              "perencanaan menjelaskan pekerjaan apa yang masuk ke dalam 420 jam itu, kapan dikerjakan, "
              "siapa yang bertanggung jawab, dan bagaimana hasilnya diukur. Tanpa perencanaan, angka pada "
              "piagam hanya menjadi harapan.")
    body(doc, "Kelompok Perencanaan memuat 24 dari 47 proses, porsi terbesar dalam PMBOK. Banyaknya proses "
              "bukan alasan untuk membuat dokumen tebal. Pada FashionStore, prinsipnya adalah cukup rinci "
              "untuk mengambil keputusan, cukup ringkas untuk dipakai, dan cukup jelas untuk diaudit. "
              "Kedalaman dokumen disesuaikan dengan risiko, bukan dengan keinginan menulis.")

    group_stats(doc, "Perencanaan", [
        ("24", "proses", "Sepuluh area pengetahuan"),
        ("15", "dokumen", "Sepuluh rencana turunan dan register"),
        ("3", "baseline", "Lingkup, jadwal, dan biaya"),
        ("2", "minggu", "Minggu 1\u20132"),
    ])

    heading2(doc, "5.1  Definisi dan Tujuan")
    body(doc, GROUP_META["Perencanaan"]["definition"])
    body(doc, "Pada proyek perangkat lunak, perencanaan menghadapi ketidakpastian yang tinggi: kebutuhan "
              "dapat berubah setelah demo, estimasi jam sering terlalu optimistis, dan integrasi antarmodul "
              "sering lebih lama dari perkiraan. Karena itu, perencanaan tidak ditujukan untuk menghapus "
              "ketidakpastian, melainkan untuk membuat ketidakpastian itu terlihat, terukur, dan memiliki "
              "respons.")
    body(doc, "Tujuan perencanaan proyek FashionStore adalah:")
    for item in GROUP_META["Perencanaan"]["objectives"]:
        bullet(doc, item)
    callout(doc, "Perencanaan yang cukup, bukan sempurna.",
            "Rencana yang sempurna tidak pernah ada. Yang dibutuhkan adalah baseline yang disepakati, "
            "cara mengukur penyimpangan, dan mekanisme perubahan. Bila ketiganya ada, rencana dapat "
            "diperbarui tanpa kehilangan kendali.",
            kind="info")

    heading2(doc, "5.2  Mekanisme Perencanaan")
    body(doc, "Perencanaan dijalankan secara bertahap dan berulang. Tim tidak mencoba menyelesaikan seluruh "
              "dokumen dalam satu hari, tetapi membangun rencana dari yang paling stabil menuju yang paling "
              "dinamis.")
    numbered(doc, GROUP_META["Perencanaan"]["mechanism"])
    body(doc, "Pendekatan yang dipakai adalah rolling wave. Minggu 1\u20132 direncanakan secara rinci karena "
              "pekerjaan sudah dekat; Minggu 3\u20138 direncanakan pada level work package dan diperdalam "
              "menjelang eksekusi. Dengan cara ini, tim tidak menghabiskan waktu merencanakan hal yang masih "
              "akan berubah, tetapi tetap memiliki peta besar yang utuh.")
    add_table_caption(doc, state, "Urutan perencanaan dan keluarannya")
    add_table(
        doc,
        ["Tahap", "Fokus", "Keluaran", "Waktu"],
        [
            ("Fondasi", "Review charter, kebutuhan, dan pemangku kepentingan.", "Scope statement, requirements, RTM.", "W1"),
            ("Struktur", "WBS, WBS dictionary, dan akuntabilitas.", "WBS baseline dan 18 work package.", "W2"),
            ("Jadwal", "Activity list, urutan, durasi, dan critical path.", "Schedule baseline dan 6 milestone.", "W2"),
            ("Biaya dan mutu", "Estimasi biaya, RAB, metrik, dan test strategy.", "Cost baseline dan quality plan.", "W2"),
            ("Risiko dan komunikasi", "Risk workshop, communication plan, procurement.", "Risk register, communication plan.", "W1\u20132"),
            ("Integrasi", "Konsolidasi seluruh rencana dan change control.", "PMP v1.0 dan CRF.", "W2"),
        ],
        [3.2, 6.4, 5.2, 1.7],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "5.3  Proses Perencanaan")
    body(doc, "Dua puluh empat proses berikut mencakup sepuluh area pengetahuan. Setiap proses memiliki "
              "output yang dapat diperiksa, pemilik, dan minggu pelaksanaan. Kolom output sengaja memuat "
              "artefak konkret, bukan pernyataan umum, agar tim tahu apa yang harus diserahkan.")
    process_table(doc, state, "Perencanaan", "Dua puluh empat proses pada kelompok Perencanaan")
    body(doc, "Distribusi proses perencanaan tidak merata. Waktu memuat enam proses, lingkup empat, biaya "
              "tiga, dan risiko lima. Konsentrasi pada waktu dan risiko bukan kebetulan: kedua area itulah "
              "yang paling sering menjadi sumber penyimpangan pada proyek perangkat lunak berdurasi pendek. "
              "Mutu, SDM, komunikasi, pengadaan, dan pemangku kepentingan masing-masing memiliki satu proses "
              "perencanaan, tetapi tetap dijalankan karena output-nya dipakai pada eksekusi dan pengendalian.")
    add_table_caption(doc, state, "Distribusi proses Perencanaan per area pengetahuan")
    add_table(
        doc,
        ["Area Pengetahuan", "Jumlah", "Proses Utama", "Fokus"],
        [
            ("Integrasi", "1", "1.2 Develop Project Management Plan", "Konsolidasi seluruh rencana."),
            ("Lingkup", "4", "2.1\u20132.4", "Requirements, scope statement, WBS."),
            ("Waktu", "6", "3.1\u20133.6", "Aktivitas, durasi, urutan, jadwal."),
            ("Biaya", "3", "4.1\u20134.3", "Estimasi, anggaran, cost baseline."),
            ("Mutu", "1", "5.1 Plan Quality Management", "Standar, metrik, dan test strategy."),
            ("SDM", "1", "6.1 Plan Human Resource Management", "Peran, kapasitas, RACI."),
            ("Komunikasi", "1", "7.1 Plan Communications Management", "Kanal, frekuensi, audiens."),
            ("Risiko", "5", "8.1\u20138.5", "Identifikasi, analisis, respons."),
            ("Pengadaan", "1", "9.1 Plan Procurement Management", "Make-or-buy dan kontrak."),
            ("Pemangku Kepentingan", "1", "10.2 Plan Stakeholder Management", "Strategi keterlibatan."),
        ],
        [3.7, 1.2, 7.2, 4.4],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: PMBOK Guide Edisi Kelima, diolah penulis (2026)")

    heading2(doc, "5.4  Sepuluh Rencana Turunan")
    body(doc, "Setiap area pengetahuan menghasilkan rencana turunan yang kemudian diintegrasikan menjadi "
              "Project Management Plan. Rencana turunan tidak berdiri sendiri; keputusan pada satu rencana "
              "selalu memengaruhi rencana lain. Contohnya, penambahan fitur pada rencana lingkup akan "
              "mengubah jadwal, biaya, risiko, dan kebutuhan komunikasi.")
    add_table_caption(doc, state, "Rencana turunan dan isi minimumnya")
    add_table(
        doc,
        ["Area", "Rencana/Dokumen", "Isi Minimum", "Status"],
        [
            ("Integrasi", "Project Management Plan, change plan", "Seluruh rencana, baseline, tata kelola perubahan.", "Final"),
            ("Lingkup", "Scope statement, requirements, WBS", "Batas in/out, 15 FR, 8 NFR, 18 work package.", "Final"),
            ("Waktu", "Schedule baseline", "54 aktivitas, dependency, critical path, 6 milestone.", "Final"),
            ("Biaya", "RAB dan cost baseline", "420 jam, Rp24.343.000, kontingensi 10%.", "Final"),
            ("Mutu", "Quality management plan", "8 metrik, test strategy, UAT, checklist.", "Final"),
            ("SDM", "Team assignment dan RACI", "Peran, kapasitas, matriks RACI.", "Final"),
            ("Komunikasi", "Communication plan", "8 forum/kanal, audiens, frekuensi, PIC.", "Final"),
            ("Risiko", "Risk management plan dan register", "12 risiko, skor, respons, trigger, owner.", "Aktif"),
            ("Pengadaan", "Procurement plan", "Make-or-buy domain, VPS, tools, kontrak.", "Final"),
            ("Pemangku Kepentingan", "Stakeholder management plan", "Engagement matrix dan rencana per pihak.", "Final"),
        ],
        [2.8, 5.0, 6.9, 1.8],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        bold_first_col=True, font_size=7.9,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "5.5  Baseline dan WBS")
    body(doc, "Tiga baseline disetujui pada gate G2 dan menjadi acuan pengukuran kinerja. Baseline bukan "
              "dokumen statis; ia boleh berubah melalui change control, tetapi perubahan harus tercatat dan "
              "disetujui. Tanpa baseline, laporan mingguan tidak memiliki pembanding dan evaluasi menjadi "
              "subjektif.")
    add_table_caption(doc, state, "Tiga baseline proyek")
    add_table(
        doc,
        ["Baseline", "Komponen", "Angka Kunci", "Persetujuan"],
        [
            ("Scope baseline", "Scope statement, WBS, WBS dictionary", "15 FR, 8 NFR, 18 work package", "Sponsor, G2"),
            ("Schedule baseline", "Activity list, network, Gantt", "54 aktivitas, 6 milestone, 8 minggu", "Sponsor, G2"),
            ("Cost baseline", "RAB dan contingency reserve", "Rp24.343.000 termasuk kontingensi 10%", "Sponsor, G2"),
        ],
        [3.2, 5.6, 5.5, 2.2],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    body(doc, "WBS disusun dengan aturan 100%: seluruh pekerjaan yang diperlukan untuk menghasilkan "
              "deliverable harus tercakup, dan tidak ada pekerjaan di luar WBS yang boleh dikerjakan tanpa "
              "change request. Enam fase pada WBS mengikuti alur SDLC, tetapi sengaja dibuat tumpang tindih "
              "pada Minggu 4\u20135 agar frontend dan backend dapat berjalan paralel setelah kontrak data "
              "disepakati.")
    add_table_caption(doc, state, "Ringkasan WBS dan alokasi jam")
    add_table(
        doc,
        ["No", "Fase", "Work Package Utama", "Jam", "Deliverable"],
        [
            ("1", "Analisis dan perencanaan", "Kick-off, requirements, process analysis, charter/PMP.", "40", "Charter, requirements, PMP awal."),
            ("2", "Desain sistem dan UI/UX", "ERD, UML, wireframe, design system, arsitektur.", "60", "Dokumen desain dan prototipe."),
            ("3", "Backend dan basis data", "Auth/role, katalog, keranjang, checkout, stok, laporan.", "140", "Modul backend teruji."),
            ("4", "Frontend", "Storefront, panel admin, komponen responsif, integrasi.", "100", "Antarmuka Blade."),
            ("5", "Pengujian dan perbaikan", "Test plan, black box, UAT, defect fix.", "50", "Test report dan UAT sign-off."),
            ("6", "Deployment dan dokumentasi", "Build, deploy, seeding, README, laporan.", "30", "Rilis v1.0 dan BAST."),
            ("", "**Total**", "**Enam fase, 18 work package**", "**420**", "**6 milestone**"),
        ],
        [0.9, 3.3, 6.5, 1.3, 4.5],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=7.9,
    )
    add_source(doc, "Sumber: Dokumentasi perencanaan proyek, diolah penulis (2026)")

    heading2(doc, "5.6  Dokumen Perencanaan")
    body(doc, "Lima belas dokumen berikut menjadi keluaran kelompok Perencanaan. Setiap dokumen memiliki "
              "kode, pemilik, dan waktu penyelesaian. Dokumen yang belum selesai pada gate G2 tidak boleh "
              "dianggap sebagai baseline.")
    document_table(doc, state, "Perencanaan", "Dokumen dan register kelompok Perencanaan")

    heading2(doc, "5.7  Penerapan pada FashionStore")
    for paragraph in GROUP_META["Perencanaan"]["application"]:
        body(doc, paragraph)
    body(doc, "Jadwal disusun dari 54 aktivitas yang saling bergantung. Jalur kritis berjalan dari analisis "
              "kebutuhan, desain data dan UI, fondasi backend, katalog dan keranjang, checkout dan stok, "
              "sampai UAT. Frontend storefront memiliki float sekitar dua hari karena dapat dikerjakan "
              "paralel dengan backend setelah desain disepakati.")
    add_table_caption(doc, state, "Jalur kritis dan float aktivitas utama")
    add_table(
        doc,
        ["Aktivitas", "Durasi", "Dependency", "Float", "Catatan"],
        [
            ("Analisis kebutuhan", "5 hari", "Kick-off", "0", "Menentukan scope dan acceptance criteria."),
            ("Desain data dan UI", "7 hari", "Analisis", "0", "ERD, wireframe, design system."),
            ("Fondasi backend", "5 hari", "Desain", "0", "Auth, role, migrasi, model."),
            ("Katalog dan keranjang", "7 hari", "Fondasi", "0", "Produk, varian, cart."),
            ("Frontend storefront", "8 hari", "Desain", "2", "Paralel dengan backend."),
            ("Checkout dan stok", "8 hari", "Katalog", "0", "Integrasi paling berisiko."),
            ("UAT dan stabilisasi", "7 hari", "Checkout", "0", "Termasuk buffer dua hari."),
        ],
        [5.0, 1.7, 4.3, 1.5, 4.0],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT],
        font_size=8.0,
    )
    add_source(doc, "Sumber: Schedule baseline FashionStore (2026)")
    body(doc, "Risiko dianalisis dengan matriks probabilitas \u00d7 dampak. Empat risiko berikut masuk kategori "
              "tinggi dan mendapat perhatian khusus pada rapat mingguan. Respons tidak selalu berupa "
              "penghindaran; sebagian besar risiko diterima dengan trigger yang jelas agar tim tahu kapan "
              "harus bertindak.")
    add_table_caption(doc, state, "Empat risiko tinggi dan responsnya")
    add_table(
        doc,
        ["Kode", "Risiko", "Skor", "Respons", "Trigger"],
        [
            ("R01", "Perubahan kebutuhan setelah scope freeze.", "16", "Change control, backlog, persetujuan sponsor.", "Permintaan baru >2 item/minggu."),
            ("R02", "Keterlambatan integrasi checkout dan stok.", "15", "Integrasi harian, pair programming, buffer Minggu 7.", "Checkout belum terintegrasi akhir Minggu 4."),
            ("R03", "Bug kritis saat UAT.", "12", "Tes awal, defect triage, regression test.", "Defect kritis >0 pada gate G4."),
            ("R04", "Estimasi jam terlalu optimistis.", "12", "Three-point/PERT, SPI mingguan, buffer.", "SPI <0,95 dua minggu."),
        ],
        [0.9, 4.6, 1.0, 5.6, 4.4],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=7.8,
    )
    add_source(doc, "Sumber: Risk register FashionStore (2026)")
    callout(doc, "Risk appetite proyek.",
            "Tim menerima risiko rendah yang tidak mengancam kriteria penerimaan, tetapi tidak menerima "
            "risiko tinggi tanpa respons dan owner. Risiko R01 dan R02 wajib dibahas pada setiap rapat "
            "mingguan sampai statusnya turun menjadi sedang atau rendah.",
            kind="warning")

    heading2(doc, "5.8  Gate Perencanaan")
    body(doc, "Gate G2 adalah gerbang terpenting sebelum eksekusi. Pada titik ini, seluruh rencana harus "
              "konsisten: WBS mencakup seluruh lingkup, jadwal mencakup seluruh WBS, anggaran mencakup "
              "seluruh jadwal, dan risiko mencakup seluruh asumsi. Ketidakcocokan sekecil apa pun akan "
              "terbawa ke eksekusi dan sulit diperbaiki.")
    gate_block(doc, state, "Perencanaan", "Kriteria gate G2")
    checklist_table(doc, state, "Checklist kelulusan gate G2", [
        ("Project Management Plan v1.0 disetujui.", "DOC-PLN-08", "Lengkap"),
        ("Scope baseline dan WBS memenuhi 100% rule.", "DOC-PLN-01/02", "Lengkap"),
        ("Schedule baseline memuat 54 aktivitas dan 6 milestone.", "DOC-PLN-04", "Lengkap"),
        ("Cost baseline Rp24.343.000 disetujui.", "DOC-PLN-05", "Lengkap"),
        ("RACI lengkap untuk seluruh peran.", "DOC-PLN-03", "Lengkap"),
        ("Risk register memuat 12 risiko dan owner.", "DOC-PLN-13", "Lengkap"),
        ("Communication plan dan meeting plan disepakati.", "DOC-PLN-06/09", "Lengkap"),
        ("Change request form dan log siap dipakai.", "DOC-PLN-10", "Lengkap"),
    ])
    body(doc, "Bila gate G2 belum lengkap, eksekusi boleh dimulai hanya untuk pekerjaan yang tidak "
              "bergantung pada baseline, misalnya penyiapan repositori dan lingkungan pengembangan. Pekerjaan "
              "yang mengubah lingkup, jadwal, atau biaya harus menunggu persetujuan. Pengecualian ini dicatat "
              "pada issue log agar tidak menjadi kebiasaan.")

    heading2(doc, "5.9  Catatan dan Pelajaran")
    body(doc, "Beberapa catatan berikut menjadi pengingat agar perencanaan tidak berhenti sebagai dokumen:")
    for item in GROUP_META["Perencanaan"]["notes"]:
        bullet(doc, item)
    callout(doc, "Hindari planning paralysis.",
            "Perencanaan yang terlalu lama juga merupakan risiko. Bila sebuah keputusan belum bisa "
            "diselesaikan dengan data yang ada, catat asumsinya, tetapkan trigger untuk meninjau ulang, "
            "dan lanjutkan pekerjaan. Baseline boleh diperbaiki; waktu tidak bisa dikembalikan.",
            kind="warning")
    body(doc, "Perencanaan yang baik menghasilkan tiga hal: baseline yang disepakati, rencana turunan yang "
              "saling konsisten, dan mekanisme perubahan yang jelas. Ketiganya menjadi dasar bagi eksekusi "
              "pada Bab 6 dan pengendalian pada Bab 7.")


# ---------------------------------------------------------------------------
# BAB 6 - PELAKSANAAN
# ---------------------------------------------------------------------------

def bab6(doc):
    state = new_state("6")
    heading1(doc, "BAB 6  \u00b7  KELOMPOK PROSES 3",
             "Bab 6  Pelaksanaan Proyek",
             "Merealisasikan rencana melalui increment mingguan yang dapat diuji dan didemokan",
             page_break=True)
    group_band(doc, "Pelaksanaan")

    body(doc, "Pelaksanaan adalah ujian bagi perencanaan. Rencana yang rapi tidak bernilai bila tim tidak "
              "mampu mengubahnya menjadi increment yang berjalan. Pada FashionStore, eksekusi berlangsung "
              "dari Minggu 3 sampai Minggu 8 dan mencakup pekerjaan teknis, jaminan mutu, pengelolaan tim, "
              "komunikasi, pengadaan, serta keterlibatan pemangku kepentingan.")
    body(doc, "Kelompok Pelaksanaan memuat delapan proses. Dua di antaranya berkaitan dengan manusia dan "
              "komunikasi, bukan kode. Hal ini penting: proyek empat orang dengan waktu terbatas lebih sering "
              "gagal karena koordinasi daripada karena teknologi. Karena itu, eksekusi dijalankan dengan "
              "ritme yang sama setiap minggu, bukan dengan kerja ad hoc menjelang tenggat.")

    group_stats(doc, "Pelaksanaan", [
        ("8", "proses", "Integrasi, mutu, SDM, komunikasi, pengadaan, stakeholder"),
        ("9", "dokumen", "Guideline, timesheet, issue log, acceptance"),
        ("5", "increment", "Minggu 3\u20137"),
        ("3", "gate", "G3, G4, dan G5"),
    ])

    heading2(doc, "6.1  Definisi dan Tujuan")
    body(doc, GROUP_META["Pelaksanaan"]["definition"])
    body(doc, "Pada FashionStore, pelaksanaan tidak dimulai dari nol. Fondasi Laravel, struktur basis data, "
              "dan desain UI sudah disiapkan pada fase sebelumnya. Eksekusi berfokus pada penambahan fitur "
              "secara bertahap: autentikasi dan role, katalog, keranjang, checkout, stok, panel admin, dan "
              "laporan. Setiap tahap harus dapat dijalankan dan didemokan sebelum tahap berikutnya dimulai.")
    body(doc, "Tujuan pelaksanaan proyek FashionStore adalah:")
    for item in GROUP_META["Pelaksanaan"]["objectives"]:
        bullet(doc, item)
    callout(doc, "Definition of done.",
            "Sebuah fitur dianggap selesai hanya jika kode telah direview, tes kritis lulus, fitur dapat "
            "didemokan, dan dokumentasi diperbarui. Status \u201cselesai 90%\u201d tidak dipakai karena sulit "
            "diukur; yang dipakai adalah daftar kriteria yang terpenuhi.",
            kind="success")

    heading2(doc, "6.2  Mekanisme Pelaksanaan")
    body(doc, "Mekanisme pelaksanaan disusun agar pekerjaan bergerak setiap minggu tanpa menunggu seluruh "
              "fitur selesai. Tim bekerja dalam increment, dan setiap increment melewati pemeriksaan yang "
              "sama.")
    numbered(doc, GROUP_META["Pelaksanaan"]["mechanism"])
    body(doc, "Increment mingguan memberi dua manfaat. Pertama, kesalahan terdeteksi lebih awal karena fitur "
              "langsung diuji dan didemokan. Kedua, progres dapat diukur dengan bukti, bukan dengan persentase "
              "lisan. Bila sebuah increment gagal, tim masih memiliki waktu untuk memperbaiki sebelum gate "
              "berikutnya.")
    add_table_caption(doc, state, "Increment mingguan dan gate-nya")
    add_table(
        doc,
        ["Minggu", "Fokus", "Deliverable", "Gate"],
        [
            ("W3", "Fondasi teknis", "Auth, role, migrasi, model, katalog dasar.", "G3"),
            ("W4", "Katalog dan keranjang", "CRUD produk, storefront katalog, cart.", "Demo internal"),
            ("W5", "Checkout dan admin", "Checkout, stok, pesanan, laporan, panel admin.", "G4"),
            ("W6", "Pengujian", "Black box, regression, defect fix.", "Test report"),
            ("W7", "UAT dan stabilisasi", "UAT, perbaikan, dokumentasi.", "G5"),
            ("W8", "Rilis dan penutupan", "Deploy, demo, BAST, arsip.", "G6"),
        ],
        [1.4, 3.8, 8.6, 2.7],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "6.3  Proses Pelaksanaan")
    body(doc, "Delapan proses berikut mencakup pekerjaan teknis dan pekerjaan pengelolaan. Proses 1.3 menjadi "
              "payung eksekusi, sedangkan proses lain memastikan mutu, tim, komunikasi, pengadaan, dan "
              "stakeholder berjalan bersama.")
    process_table(doc, state, "Pelaksanaan", "Delapan proses pada kelompok Pelaksanaan")

    heading2(doc, "6.4  Dokumen Pelaksanaan")
    body(doc, "Dokumen pelaksanaan bersifat operasional. Sebagian besar berupa register dan log yang diisi "
              "setiap hari atau setiap minggu, bukan dokumen tebal yang disusun sekali. Nilainya terletak "
              "pada konsistensi pengisian.")
    document_table(doc, state, "Pelaksanaan", "Dokumen dan register kelompok Pelaksanaan")

    heading2(doc, "6.5  Penerapan pada FashionStore")
    for paragraph in GROUP_META["Pelaksanaan"]["application"]:
        body(doc, paragraph)
    body(doc, "Alur kerja teknis mengikuti SDLC waterfall dengan increment mingguan. Fase planning, analysis, "
              "design, dan implementation tidak berjalan sekali saja, tetapi diulang pada level fitur. "
              "Contohnya, fitur checkout tetap melewati analisis kebutuhan, desain alur, implementasi, dan "
              "pengujian sebelum dianggap selesai.", keep_next=True)
    add_figure(doc, state, "sdlc.png",
               "Alur SDLC yang dipakai sebagai kerangka eksekusi",
               "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Work Result Guideline menjadi alat kontrol sederhana yang diisi setiap Jumat. Isinya bukan "
              "laporan panjang, melainkan tiga sampai empat pertanyaan yang memaksa tim melihat hasil kerja "
              "secara utuh: apakah lingkupnya sesuai, apakah waktunya sesuai, apakah biayanya sesuai, dan "
              "apakah mutunya memadai.")
    add_table_caption(doc, state, "Work Result Guideline")
    add_table(
        doc,
        ["Dimensi", "Pertanyaan Kunci", "Bukti", "Frekuensi"],
        [
            ("Scope", "Apakah pekerjaan ada di WBS dan memenuhi acceptance criteria?", "Checklist fitur, demo", "Setiap increment"),
            ("Time", "Apakah jam aktual sesuai estimasi dan milestone?", "Timesheet, activity log", "Setiap Jumat"),
            ("Cost", "Apakah pengeluaran sesuai RAB dan tidak melebihi plafon?", "Cost report, bukti pengeluaran", "Setiap Jumat"),
            ("Quality", "Apakah tes lulus dan defect terkendali?", "Test report, defect log", "Setiap increment"),
        ],
        [2.4, 7.3, 4.2, 2.6],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Eksekusi juga mencakup pengelolaan tim dan komunikasi. Daily standup 15 menit dipakai untuk "
              "mengetahui blocker, bukan untuk melaporkan detail teknis. Weekly demo dipakai untuk "
              "menunjukkan increment kepada sponsor dan pemilik, sehingga umpan balik datang sebelum fitur "
              "terlalu jauh dikembangkan. Pair programming dipakai pada modul berisiko tinggi, terutama "
              "checkout dan pengurangan stok.")
    body(doc, "Pengadaan dijalankan pada Minggu 1\u20132 untuk domain dan VPS. Tools pengembangan seperti "
              "GitHub, Google Workspace, dan Figma menggunakan paket gratis atau yang sudah tersedia. "
              "Keterlibatan pemangku kepentingan dikelola melalui demo mingguan, sesi UAT, dan komunikasi "
              "tertulis. Setiap interaksi penting dicatat pada stakeholder engagement log agar tidak "
              "bergantung pada ingatan.")

    heading2(doc, "6.6  Gate Pelaksanaan")
    body(doc, "Dua gate internal menjaga agar eksekusi tidak berjalan terlalu jauh tanpa pemeriksaan. Gate G3 "
              "memastikan fondasi teknis siap; gate G4 memastikan core build terintegrasi. Keduanya bukan "
              "gate formal sponsor, tetapi keputusannya dicatat pada progress report.")
    add_table_caption(doc, state, "Gate internal pelaksanaan")
    add_table(
        doc,
        ["Gate", "Kriteria Keluar", "Bukti", "Keputusan"],
        [
            ("G3", "Auth, role, migrasi, model, dan katalog dasar berjalan.", "Demo, test report, review kode.", "Lanjut ke katalog dan keranjang."),
            ("G4", "Storefront dan admin core terintegrasi; demo internal lulus.", "Demo, checklist integrasi, defect log.", "Lanjut ke pengujian dan UAT."),
        ],
        [1.3, 7.1, 4.8, 3.3],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Bila gate internal gagal, tim tidak otomatis menggeser jadwal. Langkah pertama adalah "
              "menentukan apakah kegagalan bersifat teknis, estimasi, atau koordinasi. Perbaikan teknis "
              "dijadwalkan pada hari berikutnya; kesalahan estimasi dicatat sebagai risiko dan dibahas pada "
              "rapat mingguan; masalah koordinasi diselesaikan dengan redistribusi tugas. Eskalasi ke sponsor "
              "hanya dilakukan bila dampaknya melebihi ambang batas yang disepakati.")

    heading2(doc, "6.7  Catatan dan Pelajaran")
    body(doc, "Beberapa hal berikut perlu dijaga selama eksekusi:")
    for item in GROUP_META["Pelaksanaan"]["notes"]:
        bullet(doc, item)
    callout(doc, "Eksekusi bukan hanya coding.",
            "Proyek dapat gagal karena tim tidak berkomunikasi, bukan karena kode tidak jalan. Karena itu, "
            "daily standup, weekly demo, review kode, dan pencatatan keputusan memiliki bobot yang sama "
            "pentingnya dengan implementasi fitur.",
            kind="info")
    body(doc, "Eksekusi yang sehat menghasilkan increment yang dapat didemokan, data progres yang dapat "
              "diaudit, dan tim yang tetap memiliki kapasitas pada minggu terakhir. Ketiga hal itu menjadi "
              "input bagi pengendalian pada Bab 7, yang membandingkan hasil aktual dengan baseline.")


# ---------------------------------------------------------------------------
# BAB 7 - PEMANTAUAN DAN PENGENDALIAN
# ---------------------------------------------------------------------------

def bab7(doc):
    state = new_state("7")
    heading1(doc, "BAB 7  \u00b7  KELOMPOK PROSES 4",
             "Bab 7  Pemantauan dan Pengendalian",
             "Mengukur kinerja, mendeteksi penyimpangan, dan mengendalikan perubahan",
             page_break=True)
    group_band(doc, "Pemantauan & Pengendalian")

    body(doc, "Pemantauan dan pengendalian adalah sistem peringatan dini proyek. Tanpa pengendalian, tim baru "
              "mengetahui proyek terlambat pada minggu terakhir, ketika ruang perbaikan sudah sangat sempit. "
              "Dengan pengendalian mingguan, penyimpangan kecil terlihat lebih awal dan masih dapat "
              "ditangani tanpa mengorbankan mutu.")
    body(doc, "Kelompok ini memuat sebelas proses dan berjalan paralel dengan pelaksanaan sejak Minggu 2. "
              "Fokusnya bukan mencari kesalahan, melainkan menjaga agar keputusan berikutnya didasarkan pada "
              "data. Angka SPI, CPI, defect, dan milestone bukan tujuan akhir; semuanya dipakai untuk "
              "menentukan prioritas dan tindakan.")

    group_stats(doc, "Pemantauan & Pengendalian", [
        ("11", "proses", "Sepuluh area pengetahuan"),
        ("9", "dokumen", "Laporan, tracking, CRF, UAT"),
        ("7", "metrik", "Lingkup, jadwal, biaya, mutu"),
        ("3", "status RAG", "Hijau, kuning, merah"),
    ])

    heading2(doc, "7.1  Definisi dan Tujuan")
    body(doc, GROUP_META["Pemantauan & Pengendalian"]["definition"])
    body(doc, "Pemantauan dan pengendalian sering dianggap satu aktivitas, padahal keduanya berbeda. "
              "Pemantauan mengumpulkan data dan membandingkannya dengan rencana; pengendalian mengambil "
              "keputusan berdasarkan perbandingan itu. Data tanpa keputusan hanya menjadi laporan, sedangkan "
              "keputusan tanpa data hanya menjadi tebakan.")
    body(doc, "Tujuan pemantauan dan pengendalian proyek FashionStore adalah:")
    for item in GROUP_META["Pemantauan & Pengendalian"]["objectives"]:
        bullet(doc, item)
    callout(doc, "Monitor vs control.",
            "Monitor menjawab \u201capa yang terjadi?\u201d; control menjawab \u201capa yang harus dilakukan?\u201d. "
            "Keduanya harus ada dalam satu siklus. Laporan mingguan yang tidak menghasilkan keputusan "
            "dianggap belum selesai.",
            kind="info")

    heading2(doc, "7.2  Mekanisme Pengendalian")
    body(doc, "Mekanisme pengendalian dijalankan dalam siklus mingguan yang tetap. Setiap langkah memiliki "
              "input, output, dan penanggung jawab yang jelas.")
    numbered(doc, GROUP_META["Pemantauan & Pengendalian"]["mechanism"])
    body(doc, "Siklus dimulai pada Senin dengan review baseline dan berakhir pada Jumat dengan keputusan. "
              "Di antara keduanya, data dikumpulkan setiap hari melalui timesheet dan activity log. Dengan "
              "cara ini, laporan Jumat tidak disusun dari ingatan, tetapi dari catatan yang sudah berjalan "
              "sepanjang minggu.")

    heading2(doc, "7.3  Proses Pemantauan dan Pengendalian")
    body(doc, "Sebelas proses berikut mencakup pengendalian lingkup, jadwal, biaya, mutu, komunikasi, "
              "risiko, pengadaan, stakeholder, dan integrasi. Proses 1.4 dan 1.5 menjadi payung karena "
              "keduanya mengonsolidasikan informasi dari proses lain.")
    process_table(doc, state, "Pemantauan & Pengendalian",
                  "Sebelas proses pada kelompok Pemantauan dan Pengendalian")

    heading2(doc, "7.4  Dokumen Pengendalian")
    body(doc, "Dokumen pengendalian terdiri atas baseline, register, laporan, dan formulir. Baseline menjadi "
              "pembanding; register mencatat kejadian; laporan merangkum kinerja; formulir memastikan "
              "perubahan tidak terjadi secara diam-diam.")
    document_table(doc, state, "Pemantauan & Pengendalian",
                   "Dokumen dan register kelompok Pemantauan dan Pengendalian")

    heading2(doc, "7.5  Siklus Pengendalian Mingguan")
    body(doc, "Siklus pengendalian menghubungkan pengukuran, verifikasi, demo, dan keputusan dalam satu "
              "minggu. Gambar berikut menunjukkan alurnya; tabel setelahnya menjelaskan aktivitas dan bukti "
              "pada setiap tahap.", keep_next=True)
    add_figure(doc, state, "control-cycle.png",
               "Siklus pengendalian mingguan FashionStore",
               "Sumber: Dokumentasi penulis (2026)")
    add_table_caption(doc, state, "Ritme pengendalian mingguan")
    add_table(
        doc,
        ["Hari", "Fokus", "Aktivitas", "PIC", "Bukti"],
        [
            ("Senin", "Plan & measure", "Review baseline, hitung SPI/CPI, tetapkan prioritas minggu.", "Hafiz", "Weekly review dan Activity Tracking Table."),
            ("Selasa\u2013Kamis", "Execute", "Implementasi fitur, review kode, pair programming, perbaikan defect.", "Tim", "Increment dan issue log."),
            ("Jumat pagi", "Verify", "Black box test, regression, rekonsiliasi data, review dokumentasi.", "Zalfa", "Test report dan defect log."),
            ("Jumat siang", "Demo & report", "Demo increment, kumpulkan umpan balik, kirim progress report.", "Hafiz/Zalfa", "MoM dan Project Progress Report."),
            ("Jumat sore", "Decide", "Tentukan tindakan korektif, perubahan, atau eskalasi.", "Hafiz", "Change log dan action item."),
        ],
        [2.2, 3.0, 6.6, 1.8, 2.9],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT],
        font_size=7.8,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "7.6  Metrik dan Ambang Batas")
    body(doc, "Metrik dipilih agar dapat dihitung dari data yang memang tersedia. Tidak ada metrik yang "
              "memerlukan alat baru atau proses pengumpulan data yang rumit. Setiap metrik memiliki target "
              "dan sumber bukti, sehingga perdebatan tentang status proyek dapat diselesaikan dengan data.")
    add_table_caption(doc, state, "Metrik pengendalian dan targetnya")
    add_table(
        doc,
        ["Dimensi", "Metrik", "Target", "Sumber"],
        [
            ("Scope", "Jumlah requirement terverifikasi / total requirement", "\u226595%", "RTM dan UAT"),
            ("Schedule", "SPI = EV / PV", "\u22650,95", "Activity Tracking Table"),
            ("Schedule", "Milestone variance", "\u22642 hari", "Gantt dan progress report"),
            ("Cost", "CPI = EV / AC", "\u22650,95", "Cost report"),
            ("Cost", "CV = EV \u2212 AC", "\u22650", "Cost report"),
            ("Cost", "EAC = AC + ETC", "\u2264 BAC", "Estimate Cost at Completion"),
            ("Quality", "Defect kritis", "0", "Defect log"),
            ("Quality", "Test pass rate", "\u226595%", "Test report"),
            ("Risk", "Risiko tinggi tanpa respons", "0", "Risk register"),
            ("Communication", "Laporan tepat waktu", "100%", "Arsip laporan"),
        ],
        [2.6, 6.6, 2.4, 4.9],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Ambang batas diterjemahkan menjadi status RAG agar keputusan dapat diambil cepat. Status "
              "bukan label permanen; ia harus disertai tindakan dan tenggat. Status kuning yang dibiarkan "
              "selama dua minggu akan menjadi merah.")
    add_table_caption(doc, state, "Ambang batas status RAG")
    add_table(
        doc,
        ["Status", "Kriteria", "Tindakan"],
        [
            ("Hijau", "SPI/CPI \u2265 0,95; milestone \u22642 hari; 0 defect kritis.", "Lanjutkan rencana; pantau mingguan."),
            ("Kuning", "SPI/CPI 0,90\u20130,949; milestone 3\u20135 hari; 1 defect kritis.", "Rapat korektif; tindakan pemulihan dalam 3 hari."),
            ("Merah", "SPI/CPI < 0,90; milestone >5 hari; >1 defect kritis.", "Eskalasi ke sponsor; re-baseline atau perubahan scope."),
        ],
        [1.7, 8.1, 6.7],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    callout(doc, "Aturan eskalasi.",
            "Status kuning ditangani manajer proyek. Status merah wajib dilaporkan kepada sponsor dalam "
            "24 jam, disertai analisis dampak dan dua opsi tindakan. Eskalasi bukan tanda kegagalan; ia "
            "adalah mekanisme agar keputusan diambil pada tingkat yang tepat.",
            kind="warning")

    heading2(doc, "7.7  Contoh Perhitungan Earned Value")
    body(doc, "Earned value dipakai karena mampu menjawab dua pertanyaan sekaligus: apakah proyek sesuai "
              "jadwal, dan apakah proyek sesuai anggaran. Perhitungan berikut merupakan simulasi pada akhir "
              "Minggu 5, bukan angka realisasi final. Tujuannya menunjukkan cara membaca data, bukan "
              "mengklaim hasil.")
    add_table_caption(doc, state, "Simulasi earned value akhir Minggu 5")
    add_table(
        doc,
        ["Indikator", "Nilai", "Interpretasi"],
        [(a, b, c) for a, b, c in CONTROL_EXAMPLE],
        [5.0, 3.5, 8.0],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT,
                WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Simulasi perencanaan, diolah penulis (2026)")
    body(doc, "Pada simulasi tersebut, SPI 0,97 berarti proyek sedikit tertinggal dari jadwal, tetapi masih "
              "di atas ambang 0,95. CPI 1,00 berarti biaya yang dikeluarkan sepadan dengan nilai pekerjaan "
              "yang diperoleh. EAC Rp24.263.000 masih di bawah BAC Rp24.343.000, sehingga proyek memiliki "
              "ruang anggaran sekitar Rp80.000. Angka ini tipis, sehingga pengeluaran berikutnya harus "
              "dijaga.")
    callout(doc, "Rumus yang dipakai.",
            "SV = EV \u2212 PV; CV = EV \u2212 AC; SPI = EV / PV; CPI = EV / AC; "
            "ETC = (BAC \u2212 EV) / CPI; EAC = AC + ETC; VAC = BAC \u2212 EAC. "
            "Gunakan SPI/CPI bersama variance, jangan hanya salah satu.",
            kind="info")
    body(doc, "Bila SPI <0,95 selama dua minggu berturut-turut, tim melakukan rapat korektif. Opsi pemulihan "
              "diurutkan berdasarkan dampak: memindahkan anggota dari tugas P2, pair programming pada modul "
              "kritis, menunda fitur Should-have, atau memakai buffer Minggu 7. Crashing hanya dipakai jika "
              "tidak menambah risiko kualitas.")

    heading2(doc, "7.8  Pengendalian Perubahan")
    body(doc, "Perubahan tidak dilarang, tetapi harus terlihat. Change control memastikan setiap permintaan "
              "dinilai dampaknya terhadap lingkup, jadwal, biaya, mutu, dan risiko sebelum diputuskan. "
              "Tanpa proses ini, perubahan kecil yang tampak murah dapat menumpuk menjadi keterlambatan "
              "besar.", keep_next=True)
    add_figure(doc, state, "change-flow.png",
               "Alur change request sampai keputusan dan pembaruan baseline",
               "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Alur perubahan dijalankan dalam enam langkah:")
    numbered(doc, [
        "Peminta mengisi Change Request Form dengan deskripsi, alasan, dan urgensi.",
        "Manajer proyek mencatat permintaan pada Change Request Log dan memberi nomor unik.",
        "Tim menilai dampak terhadap scope, schedule, cost, quality, dan risk.",
        "Manajer proyek menyusun rekomendasi: disetujui, ditunda, atau ditolak.",
        "Approver sesuai kewenangan mengambil keputusan dan mencatat alasannya.",
        "Bila disetujui, baseline diperbarui, pekerjaan dijadwalkan, dan keputusan dikomunikasikan.",
    ])
    add_table_caption(doc, state, "Kewenangan persetujuan perubahan")
    add_table(
        doc,
        ["Kategori", "Kriteria", "Approver", "Waktu"],
        [
            ("Kecil", "\u22644 jam dan tidak mengubah baseline.", "Ketua tim", "1 hari"),
            ("Sedang", "4\u201316 jam atau dampak <5% pada jadwal/biaya.", "Manajer proyek dan sponsor", "3 hari"),
            ("Besar", ">16 jam atau dampak \u22655% pada baseline.", "Sponsor dan pemilik", "5 hari"),
        ],
        [2.0, 8.2, 4.3, 2.0],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Perencanaan perubahan FashionStore (2026)")
    body(doc, "Contoh berikut menunjukkan bagaimana ambang batas bekerja pada situasi nyata. Ketiganya "
              "memiliki tingkat dampak yang berbeda dan karena itu melewati jalur persetujuan yang berbeda.")
    add_table_caption(doc, state, "Contoh keputusan perubahan")
    add_table(
        doc,
        ["No", "Permintaan", "Dampak", "Keputusan"],
        [
            ("CR-01", "Menambah filter ukuran pada katalog.", "4 jam, tidak mengubah baseline.", "Disetujui ketua tim."),
            ("CR-02", "Mengubah perhitungan ongkir menjadi tarif tetap.", "8 jam, dampak jadwal <2%.", "Disetujui manajer proyek dan sponsor."),
            ("CR-03", "Integrasi payment gateway riil.", ">40 jam, di luar scope simulasi.", "Ditolak; dicatat sebagai backlog."),
        ],
        [1.2, 7.6, 4.2, 3.5],
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        first_col_center=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")

    heading2(doc, "7.9  Gate Pengendalian")
    body(doc, "Gate pengendalian memastikan bahwa proyek tidak masuk ke penutupan dengan penyimpangan yang "
              "belum diselesaikan. Fokusnya adalah kinerja akhir, penerimaan pengguna, dan status perubahan.")
    gate_block(doc, state, "Pemantauan & Pengendalian", "Kriteria gate pengendalian")
    add_table_caption(doc, state, "Kriteria penerimaan UAT")
    add_table(
        doc,
        ["Kriteria", "Target", "Bukti"],
        [
            ("Skenario kritis lulus", "100%", "UAT sign-off"),
            ("Skenario keseluruhan lulus", "\u226595%", "Rekap UAT"),
            ("Defect kritis terbuka", "0", "Defect log"),
            ("Waktu respons halaman", "\u22643 detik pada 10 Mbps", "Hasil pengukuran browser"),
        ],
        [6.4, 5.2, 4.9],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER,
                WD_ALIGN_PARAGRAPH.LEFT],
        font_size=8.0,
    )
    add_source(doc, "Sumber: Quality management plan FashionStore (2026)")
    body(doc, "Bila UAT belum memenuhi target, penutupan ditunda dan tim menjalankan rencana perbaikan. "
              "Penundaan harus disertai tanggal UAT ulang dan dampak terhadap jadwal. Dalam situasi ekstrem, "
              "sponsor dapat menerima sebagian deliverable dengan catatan, tetapi keputusan itu harus "
              "tertulis dan tidak boleh mengurangi kriteria keselamatan atau keamanan data.")

    heading2(doc, "7.10  Catatan dan Pelajaran")
    body(doc, "Beberapa hal berikut perlu dijaga agar pengendalian tetap efektif:")
    for item in GROUP_META["Pemantauan & Pengendalian"]["notes"]:
        bullet(doc, item)
    callout(doc, "Data bukan laporan.",
            "Laporan yang baik menjelaskan apa yang terjadi, mengapa, dan apa yang akan dilakukan. "
            "Laporan yang hanya menampilkan angka tanpa interpretasi dan keputusan belum memenuhi fungsi "
            "pengendalian.",
            kind="info")
    body(doc, "Pengendalian yang sehat menghasilkan keputusan berbasis data, perubahan yang tercatat, dan "
              "penerimaan pengguna yang terdokumentasi. Ketiganya menjadi syarat untuk penutupan pada Bab 8.")


# ---------------------------------------------------------------------------
# BAB 8 - PENUTUPAN
# ---------------------------------------------------------------------------

def bab8(doc):
    state = new_state("8")
    heading1(doc, "BAB 8  \u00b7  KELOMPOK PROSES 5",
             "Bab 8  Penutupan Proyek",
             "Menyelesaikan pekerjaan, menyerahkan hasil, dan merekam pembelajaran",
             page_break=True)
    group_band(doc, "Penutupan")

    body(doc, "Penutupan bukan acara seremonial di akhir proyek. Ini adalah proses memastikan bahwa seluruh "
              "pekerjaan benar-benar selesai, hasilnya diterima, asetnya diserahkan, dan pengetahuannya "
              "terekam. Tanpa penutupan yang rapi, proyek dapat terlihat selesai di layar tetapi masih "
              "menyisakan utang teknis, dokumen yang hilang, atau tanggung jawab yang tidak jelas.")
    body(doc, "Pada FashionStore, penutupan berlangsung pada Minggu 8 dan melibatkan dua proses: menutup "
              "proyek atau fase, serta menutup pengadaan. Keduanya sederhana secara jumlah, tetapi padat "
              "karena harus menyelesaikan verifikasi, serah terima, arsip, dan pelepasan tim dalam waktu "
              "yang singkat.")

    group_stats(doc, "Penutupan", [
        ("2", "proses", "Integrasi dan pengadaan"),
        ("8", "dokumen", "Laporan, BAST, checklist, memo"),
        ("1", "gate", "G6 pada akhir Minggu 8"),
        ("20", "item checklist", "Verifikasi penutupan"),
    ])

    heading2(doc, "8.1  Definisi dan Tujuan")
    body(doc, GROUP_META["Penutupan"]["definition"])
    body(doc, "Penutupan yang baik memberikan tiga kepastian. Pertama, kepastian bagi sponsor bahwa proyek "
              "selesai sesuai kriteria. Kedua, kepastian bagi pemilik bahwa hasil dapat digunakan dan "
              "dipelihara. Ketiga, kepastian bagi tim bahwa tanggung jawabnya berakhir secara formal dan "
              "tidak ada pekerjaan yang menggantung.")
    body(doc, "Tujuan penutupan proyek FashionStore adalah:")
    for item in GROUP_META["Penutupan"]["objectives"]:
        bullet(doc, item)
    callout(doc, "Nilai penutupan.",
            "Penutupan mengubah hasil kerja menjadi aset organisasi. Tanpa arsip, lessons learned, dan "
            "serah terima, pengetahuan proyek hilang bersama tim yang dibubarkan.",
            kind="success")

    heading2(doc, "8.2  Mekanisme Penutupan")
    body(doc, "Mekanisme penutupan dijalankan secara berurutan agar tidak ada pekerjaan yang terlewat. "
              "Verifikasi dilakukan sebelum serah terima, dan serah terima dilakukan sebelum tim dibubarkan.")
    numbered(doc, GROUP_META["Penutupan"]["mechanism"])
    body(doc, "Urutan ini penting karena berita acara tidak boleh ditandatangani sebelum bukti verifikasi "
              "lengkap. Bila ada pekerjaan yang belum selesai, pekerjaan itu dicatat sebagai outstanding item "
              "dengan pemilik dan tenggat, lalu diputuskan apakah masuk ke penutupan atau menjadi backlog "
              "versi berikutnya.")

    heading2(doc, "8.3  Proses Penutupan")
    body(doc, "Dua proses berikut menutup proyek dari sisi integrasi dan pengadaan. Proses 1.6 memastikan "
              "seluruh pekerjaan proyek selesai, sedangkan proses 9.4 memastikan kontrak dengan penyedia "
              "domain dan hosting ditutup dengan benar.")
    process_table(doc, state, "Penutupan", "Dua proses pada kelompok Penutupan")

    heading2(doc, "8.4  Dokumen Penutupan")
    body(doc, "Delapan dokumen penutupan mencakup laporan, berita acara, bukti serah terima, checklist, dan "
              "memo pelepasan tim. Dokumen-dokumen ini menjadi arsip resmi proyek dan dasar audit akademik.")
    document_table(doc, state, "Penutupan", "Dokumen dan register kelompok Penutupan")

    heading2(doc, "8.5  Urutan Penutupan Minggu 8")
    body(doc, "Penutupan dijadwalkan dalam lima hari kerja. Setiap hari memiliki keluaran yang menjadi input "
              "hari berikutnya, sehingga tidak ada pekerjaan yang menumpuk pada hari terakhir.")
    add_table_caption(doc, state, "Agenda penutupan Minggu 8")
    add_table(
        doc,
        ["Hari", "Aktivitas", "Output", "PIC"],
        [
            ("Senin", "Code freeze, build produksi, dan tag rilis.", "Tag v1.0 dan build log.", "Hafiz"),
            ("Selasa", "Deployment, migrasi, seeding data demo.", "Aplikasi live dan data demo.", "Zalfa/Aji"),
            ("Rabu", "UAT final dan perbaikan defect minor.", "UAT sign-off dan defect log.", "Zalfa"),
            ("Kamis", "Demo, finalisasi laporan, dan BAST.", "Laporan penutupan dan BAST.", "Hafiz"),
            ("Jumat", "Arsip, lessons learned, dan pelepasan tim.", "Arsip lengkap dan memo pelepasan.", "Hafiz/Zalfa"),
        ],
        [1.6, 7.1, 5.2, 2.6],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Code freeze pada Senin bukan berarti tidak ada perubahan sama sekali. Perubahan hanya "
              "diizinkan untuk defect kritis yang menghalangi UAT, dan harus melalui persetujuan manajer "
              "proyek. Dengan cara ini, risiko kerusakan build produksi dapat ditekan tanpa mengorbankan "
              "kualitas penerimaan.")

    heading2(doc, "8.6  Checklist Penutupan")
    body(doc, "Checklist berikut memuat dua puluh item yang harus diverifikasi sebelum BAST ditandatangani. "
              "Status \u201cSiap\u201d berarti bukti sudah tersedia dan dapat diperiksa; verifikasi akhir "
              "dilakukan pada gate G6.")
    checklist_table(doc, state, "Checklist penutupan proyek", [
        ("Kode dibekukan dan tag rilis v1.0 dibuat.", "Git tag, release note", "Siap"),
        ("Build produksi berhasil tanpa error.", "Build log", "Siap"),
        ("Aplikasi terpasang dan dapat diakses di hosting.", "URL demo, screenshot", "Siap"),
        ("Migrasi dan seeder berjalan pada basis data produksi.", "Log migrasi", "Siap"),
        ("Akun demo tersedia untuk sponsor dan penguji.", "Daftar akun demo", "Siap"),
        ("UAT sign-off ditandatangani pengguna.", "DOC-CTL-01", "Siap"),
        ("Tidak ada defect kritis; defect minor terdokumentasi.", "Defect log", "Siap"),
        ("Source code diarsipkan di repositori dan salinan ZIP.", "Repositori, arsip", "Siap"),
        ("Basis data dibackup dan disimpan aman.", "File backup", "Siap"),
        ("README dan panduan deployment lengkap.", "DOC-CLS-03", "Siap"),
        ("Dokumen UML, ERD, desain, dan pengujian lengkap.", "Folder dokumentasi", "Siap"),
        ("Laporan penjualan Excel diuji dan dapat dibuka.", "File Excel, test report", "Siap"),
        ("Laporan pelaksanaan pekerjaan disetujui.", "REP-CLS-01", "Siap"),
        ("Laporan penyelesaian pekerjaan disetujui.", "REP-CLS-02", "Siap"),
        ("Berita acara penyelesaian pekerjaan ditandatangani.", "DOC-CLS-01", "Siap"),
        ("Berita acara serah terima pekerjaan ditandatangani.", "DOC-CLS-02", "Siap"),
        ("Aset, akun, dan kredensial diserahkan kepada pemilik.", "Handover list", "Siap"),
        ("Kontrak domain dan hosting ditutup atau dialihkan.", "DOC-CLS-03", "Siap"),
        ("Lessons learned dicatat dan diarsipkan.", "REG-CLS-01", "Siap"),
        ("Memo pelepasan tim dan knowledge transfer selesai.", "DOC-CLS-04", "Siap"),
    ], widths=(7.8, 5.4, 3.3))

    heading2(doc, "8.7  Lessons Learned")
    body(doc, "Lessons learned bukan daftar keluhan. Isinya adalah pembelajaran yang dapat dipakai pada "
              "proyek berikutnya, ditulis spesifik dan disertai rekomendasi. Tim mengumpulkan catatan dari "
              "setiap minggu, lalu merangkumnya pada akhir proyek.")
    add_table_caption(doc, state, "Lessons learned proyek FashionStore")
    add_table(
        doc,
        ["Kategori", "Berhasil", "Tidak Berhasil", "Rekomendasi"],
        [
            ("Perencanaan", "WBS enam fase dan baseline jelas.", "Estimasi checkout terlalu optimistis.", "Tambah buffer integrasi 20%."),
            ("Eksekusi", "Frontend dan backend berjalan paralel.", "Review kode menumpuk di akhir minggu.", "Tetapkan slot review harian."),
            ("Mutu", "UAT menemukan masalah stok lebih awal.", "Data demo belum lengkap saat demo pertama.", "Siapkan seeder dan checklist demo pada W6."),
            ("Komunikasi", "Progress report mingguan konsisten.", "Beberapa keputusan chat tidak masuk MoM.", "Catat keputusan di MoM maksimal 1\u00d724 jam."),
        ],
        [2.6, 4.4, 4.6, 4.9],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=7.9,
    )
    add_source(doc, "Sumber: Lessons learned register FashionStore (2026)")
    body(doc, "Pembelajaran paling penting adalah pentingnya buffer integrasi. Pada proyek perangkat lunak, "
              "modul yang bekerja sendiri-sendiri belum tentu bekerja saat digabungkan. Checkout, stok, dan "
              "laporan adalah titik integrasi yang paling rawan. Untuk proyek berikutnya, buffer integrasi "
              "sebaiknya direncanakan sejak awal, bukan diambil dari sisa waktu.")

    heading2(doc, "8.8  Gate Penutupan")
    body(doc, "Gate G6 adalah gerbang terakhir. Pada titik ini, seluruh deliverable harus diterima, "
              "dokumen administrasi lengkap, tidak ada tagihan terbuka, dan tim telah menyelesaikan knowledge "
              "transfer. Setelah gate ini, proyek dinyatakan selesai secara formal.")
    gate_block(doc, state, "Penutupan", "Kriteria gate G6")
    add_table_caption(doc, state, "Kriteria selesai per aspek")
    add_table(
        doc,
        ["Aspek", "Kriteria", "Bukti"],
        [
            ("Produk", "Aplikasi berjalan dan fitur inti lulus UAT.", "UAT sign-off dan demo"),
            ("Dokumen", "Laporan, BAST, dan arsip lengkap.", "Checklist penutupan"),
            ("Keuangan", "Tidak ada tagihan atau kewajiban terbuka.", "Rekap biaya dan kontrak"),
            ("Tim", "Pelepasan dan knowledge transfer selesai.", "Memo pelepasan tim"),
        ],
        [2.6, 8.4, 5.5],
        aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT,
                WD_ALIGN_PARAGRAPH.LEFT],
        bold_first_col=True, font_size=8.0,
    )
    add_source(doc, "Sumber: Dokumentasi penulis (2026)")
    body(doc, "Bila gate G6 belum terpenuhi, proyek tidak boleh dinyatakan selesai. Item yang kurang dicatat "
              "pada closure checklist, diberi pemilik dan tenggat, lalu diselesaikan sebelum BAST "
              "ditandatangani. Pengecualian hanya dimungkinkan untuk item administratif yang tidak "
              "memengaruhi penerimaan produk, dan harus disetujui sponsor secara tertulis.")

    heading2(doc, "8.9  Catatan dan Pelajaran")
    body(doc, "Beberapa hal berikut perlu dijaga pada penutupan:")
    for item in GROUP_META["Penutupan"]["notes"]:
        bullet(doc, item)
    callout(doc, "Penutupan yang baik meninggalkan jejak.",
            "Setelah tim dibubarkan, hanya dokumen dan arsip yang tersisa. Pastikan seseorang dapat "
            "menjalankan aplikasi, memahami keputusan desain, dan melanjutkan pekerjaan tanpa bertanya "
            "kepada anggota tim yang sudah tidak terlibat.",
            kind="info")
