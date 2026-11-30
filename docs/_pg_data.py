"""Data for the FashionStore process-group document (tugas5 template)."""

from __future__ import annotations

META = {
    "title": "Proses Group Project",
    "subtitle": "Kelompok Proses Proyek",
    "product": "FashionStore",
    "case": "Ruang Mode",
    "doc_code": "MPSI-TA-2026-RM-PG",
    "version": "1.0",
    "status": "Final",
    "date": "28 November 2026",
    "period": "Oktober \u2013 November 2026",
    "course": "Manajemen Proyek Sistem Informasi",
    "program": "Program Studi Sistem Informasi",
    "university": "Universitas Bina Sarana Informatika",
    "group": "Kelompok 2",
    "owner": "Dosen Pengampu Manajemen Proyek Sistem Informasi",
    "method": "PMBOK Guide Edisi Kelima (47 proses)",
    "duration": "8 minggu",
    "hours": "420 jam-orang",
    "budget": "Rp24.343.000",
    "team_size": "4 orang",
}

TEAM = [
    ("Muhammad Hafizh Prasetyo", "19245024", "Ketua Tim / Project Manager & Backend Developer",
     "Koordinasi proyek, piagam, PMP, arsitektur Laravel, autentikasi, checkout, integrasi, pengendalian jadwal, dan penutupan.", "130"),
    ("Aji Saputra", "19245043", "Analis Sistem / Database Designer",
     "Analisis kebutuhan, ERD, migrasi, model Eloquent, seeder, validasi data, laporan, risiko, pengadaan, dan anggaran.", "110"),
    ("Rahmat Mubarok", "19245111", "UI/UX Designer / Frontend Developer",
     "Wireframe, design system, implementasi Blade storefront dan panel admin, tampilan responsif, serta dukungan demo.", "100"),
    ("Zalfa Sohibi Anli", "19245068", "QA / Dokumentasi & Deployment",
     "Test plan, pengujian black box, UAT, bug tracking, komunikasi, dokumentasi, deployment, dan serah terima.", "80"),
]

STATS = [
    ("5", "kelompok proses", "Inisiasi sampai penutupan"),
    ("47", "proses PMBOK", "2 \u2013 24 \u2013 8 \u2013 11 \u2013 2"),
    ("8", "minggu", "40 hari kerja efektif"),
    ("Rp24,34", "juta", "termasuk kontingensi 10%"),
]

# ---------------------------------------------------------------------------
# 47 processes (PMBOK 5th edition), tailored to FashionStore
# ---------------------------------------------------------------------------

def P(code, en, id_name, ka, group, output, pic, week, artifact, note):
    return {
        "code": code,
        "en": en,
        "id": id_name,
        "ka": ka,
        "group": group,
        "output": output,
        "pic": pic,
        "week": week,
        "artifact": artifact,
        "note": note,
    }


PROCESSES = [
    # Integration
    P("1.1", "Develop Project Charter", "Mengembangkan Piagam Proyek", "Integrasi", "Inisiasi",
      "Project Charter, surat penugasan tim, kewenangan PM", "Hafiz", "W1", "DOC-INI-01",
      "Menetapkan dasar formal proyek: tujuan, scope, jadwal, biaya, tim, risiko awal, dan persetujuan sponsor."),
    P("1.2", "Develop Project Management Plan", "Mengembangkan Rencana Manajemen Proyek", "Integrasi", "Perencanaan",
      "PMP terpadu dan tiga baseline", "Hafiz", "W1\u20132", "DOC-PLN-08",
      "Mengintegrasikan rencana lingkup, jadwal, biaya, mutu, SDM, komunikasi, risiko, pengadaan, dan stakeholder."),
    P("1.3", "Direct and Manage Project Work", "Mengarahkan dan Mengelola Pekerjaan Proyek", "Integrasi", "Pelaksanaan",
      "Increment aplikasi, work performance data, issue log", "Hafiz", "W3\u20137", "REG-EXE-02",
      "Mengeksekusi PMP melalui increment mingguan yang memenuhi definition of done."),
    P("1.4", "Monitor and Control Project Work", "Memantau dan Mengendalikan Pekerjaan Proyek", "Integrasi", "Pemantauan & Pengendalian",
      "Laporan kinerja, forecast, change request", "Hafiz", "W2\u20138", "REP-CTL-01",
      "Mengukur progres aktual terhadap baseline dan memutuskan tindakan korektif."),
    P("1.5", "Perform Integrated Change Control", "Melakukan Pengendalian Perubahan Terpadu", "Integrasi", "Pemantauan & Pengendalian",
      "Keputusan perubahan, change log, PMP update", "Hafiz", "W2\u20138", "REG-CTL-02",
      "Mengelola seluruh perubahan melalui satu jalur keputusan yang terdokumentasi."),
    P("1.6", "Close Project or Phase", "Menutup Proyek atau Fase", "Integrasi", "Penutupan",
      "Laporan penutupan, BAST, lessons learned, arsip", "Hafiz", "W8", "REP-CLS-02",
      "Menyelesaikan proyek secara formal, menyerahkan hasil, dan membubarkan tim."),
    # Scope
    P("2.1", "Plan Scope Management", "Merencanakan Manajemen Lingkup", "Lingkup", "Perencanaan",
      "Scope management plan, requirements plan", "Aji", "W1", "DOC-PLN-01",
      "Menetapkan cara mengumpulkan, mendefinisikan, memvalidasi, dan mengendalikan lingkup."),
    P("2.2", "Collect Requirements", "Mengumpulkan Persyaratan", "Lingkup", "Perencanaan",
      "Requirements documentation dan RTM", "Aji", "W1", "DOC-PLN-11",
      "Mengumpulkan kebutuhan fungsional dan nonfungsional dari pelanggan, admin, dan sponsor."),
    P("2.3", "Define Scope", "Menentukan Ruang Lingkup", "Lingkup", "Perencanaan",
      "Scope statement, batas in/out, acceptance criteria", "Aji", "W1\u20132", "DOC-PLN-01",
      "Menetapkan batas proyek dan kriteria penerimaan yang disepakati."),
    P("2.4", "Create WBS", "Membuat WBS", "Lingkup", "Perencanaan",
      "WBS dan WBS dictionary 6 fase, 18 work package", "Aji", "W2", "DOC-PLN-02",
      "Menguraikan lingkup menjadi work package yang dapat diestimasi dan dipertanggungjawabkan."),
    P("2.5", "Validate Scope", "Memvalidasi Lingkup", "Lingkup", "Pemantauan & Pengendalian",
      "Deliverable diterima, UAT sign-off", "Zalfa", "W6\u20137", "DOC-CTL-01",
      "Memperoleh penerimaan formal atas deliverable yang telah diverifikasi."),
    P("2.6", "Control Scope", "Mengendalikan Lingkup", "Lingkup", "Pemantauan & Pengendalian",
      "Analisis varians scope, backlog update", "Aji", "W2\u20138", "REG-CTL-03",
      "Mendeteksi scope creep dan memastikan pekerjaan tetap pada baseline."),
    # Time
    P("3.1", "Plan Schedule Management", "Merencanakan Manajemen Jadwal", "Waktu", "Perencanaan",
      "Schedule management plan, aturan pengukuran", "Hafiz", "W1", "DOC-PLN-04",
      "Menetapkan metode, tools, dan aturan pengendalian jadwal 8 minggu."),
    P("3.2", "Define Activities", "Menentukan Aktivitas", "Waktu", "Perencanaan",
      "Activity list, milestone list (54 aktivitas)", "Hafiz", "W2", "DOC-PLN-04",
      "Memecah work package menjadi aktivitas berdurasi \u226440 jam."),
    P("3.3", "Sequence Activities", "Mengurutkan Aktivitas", "Waktu", "Perencanaan",
      "Network diagram, dependency, critical path", "Hafiz", "W2", "DOC-PLN-04",
      "Menentukan urutan logis dan dependency antaraktivitas."),
    P("3.4", "Estimate Activity Resources", "Memperkirakan Sumber Daya Aktivitas", "Waktu", "Perencanaan",
      "Resource requirements, RACI, kalender kapasitas", "Hafiz", "W2", "DOC-PLN-03",
      "Menetapkan kebutuhan orang, perangkat, software, dan infrastruktur."),
    P("3.5", "Estimate Activity Durations", "Memperkirakan Durasi Aktivitas", "Waktu", "Perencanaan",
      "Duration estimates dan basis estimasi", "Hafiz", "W2", "DOC-PLN-04",
      "Mengestimasi durasi dengan three-point/PERT dan buffer."),
    P("3.6", "Develop Schedule", "Menyusun Jadwal", "Waktu", "Perencanaan",
      "Schedule baseline, Gantt, 6 milestone", "Hafiz", "W2", "DOC-PLN-04",
      "Menggabungkan aktivitas, durasi, resource, dan dependency menjadi baseline."),
    P("3.7", "Control Schedule", "Mengendalikan Jadwal", "Waktu", "Pemantauan & Pengendalian",
      "Forecast jadwal, SPI, tindakan korektif", "Hafiz", "W2\u20138", "REP-CTL-01",
      "Membandingkan progres aktual dengan schedule baseline setiap minggu."),
    # Cost
    P("4.1", "Plan Cost Management", "Merencanakan Manajemen Biaya", "Biaya", "Perencanaan",
      "Cost management plan, aturan biaya", "Aji", "W1", "DOC-PLN-05",
      "Menetapkan cara estimasi, anggaran, dan pengendalian biaya proyek."),
    P("4.2", "Estimate Costs", "Memperkirakan Biaya", "Biaya", "Perencanaan",
      "Cost estimates tenaga kerja, infrastruktur, kontingensi", "Aji", "W2", "DOC-PLN-05",
      "Mengestimasi biaya tenaga kerja 420 jam, infrastruktur, dan cadangan."),
    P("4.3", "Determine Budget", "Menentukan Anggaran", "Biaya", "Perencanaan",
      "Cost baseline dan RAB Rp24.343.000", "Aji", "W2", "DOC-PLN-05",
      "Menyusun anggaran proyek dan menetapkan cost baseline."),
    P("4.4", "Control Costs", "Mengendalikan Biaya", "Biaya", "Pemantauan & Pengendalian",
      "CPI, CV, ETC, EAC, VAC, forecast biaya", "Aji", "W2\u20138", "REP-CTL-02",
      "Membandingkan actual expenditure dengan RAB dan memperkirakan biaya penyelesaian."),
    # Quality
    P("5.1", "Plan Quality Management", "Merencanakan Manajemen Mutu", "Mutu", "Perencanaan",
      "Quality management plan, metrics, checklist", "Zalfa", "W2", "DOC-PLN-12",
      "Menetapkan standar mutu, metrik, dan metode verifikasi."),
    P("5.2", "Perform Quality Assurance", "Melakukan Jaminan Mutu", "Mutu", "Pelaksanaan",
      "Hasil audit mutu, perbaikan proses, checklist", "Zalfa", "W3\u20137", "DOC-EXE-03",
      "Memastikan proses pengembangan dan pengujian berjalan sesuai standar."),
    P("5.3", "Control Quality", "Mengendalikan Mutu", "Mutu", "Pemantauan & Pengendalian",
      "Hasil tes, defect log, quality metrics", "Zalfa", "W3\u20137", "REG-CTL-04",
      "Memverifikasi produk terhadap kebutuhan dan standar mutu."),
    # HR
    P("6.1", "Plan Human Resource Management", "Merencanakan Manajemen SDM", "SDM", "Perencanaan",
      "HR plan, RACI, staffing management plan", "Hafiz", "W1", "DOC-PLN-03",
      "Menetapkan peran, tanggung jawab, kapasitas, dan kebutuhan pengembangan tim."),
    P("6.2", "Acquire Project Team", "Mendapatkan Tim Proyek", "SDM", "Pelaksanaan",
      "Team assignment, kalender kapasitas 4 orang", "Hafiz", "W1", "DOC-INI-02",
      "Mengonfirmasi ketersediaan dan penugasan empat anggota tim."),
    P("6.3", "Develop Project Team", "Mengembangkan Tim Proyek", "SDM", "Pelaksanaan",
      "Team charter, skill matrix, cross-training", "Hafiz", "W1\u20132", "DOC-EXE-04",
      "Membangun kerja sama, kompetensi, dan kesiapan tim."),
    P("6.4", "Manage Project Team", "Mengelola Tim Proyek", "SDM", "Pelaksanaan",
      "Feedback kinerja, resolusi konflik, timesheet", "Hafiz", "W1\u20138", "REG-EXE-01",
      "Memantau kinerja individu dan menjaga tim tetap produktif."),
    # Communication
    P("7.1", "Plan Communications Management", "Merencanakan Manajemen Komunikasi", "Komunikasi", "Perencanaan",
      "Communication plan, stakeholder analysis", "Zalfa", "W1", "DOC-PLN-06",
      "Menetapkan siapa menyampaikan apa, kepada siapa, kapan, dan melalui kanal apa."),
    P("7.2", "Manage Communications", "Mengelola Komunikasi", "Komunikasi", "Pelaksanaan",
      "Laporan mingguan, MoM, demo, update repositori", "Zalfa", "W1\u20138", "REG-EXE-03",
      "Melaksanakan rencana komunikasi dan memastikan informasi sampai kepada penerima."),
    P("7.3", "Control Communications", "Mengendalikan Komunikasi", "Komunikasi", "Pemantauan & Pengendalian",
      "Audit komunikasi, umpan balik, arsip laporan", "Zalfa", "W2\u20138", "REP-CTL-01",
      "Memastikan arus informasi efektif dan tidak ada pihak yang tertinggal."),
    # Risk
    P("8.1", "Plan Risk Management", "Merencanakan Manajemen Risiko", "Risiko", "Perencanaan",
      "Risk management plan, risk appetite, roles", "Aji", "W1", "DOC-PLN-13",
      "Menetapkan metodologi, peran, anggaran, dan ambang risiko proyek."),
    P("8.2", "Identify Risks", "Mengidentifikasi Risiko", "Risiko", "Perencanaan",
      "Risk register dan risk breakdown structure", "Aji", "W1\u20132", "REG-PLN-01",
      "Mengidentifikasi risiko teknis, jadwal, biaya, mutu, dan stakeholder."),
    P("8.3", "Perform Qualitative Risk Analysis", "Melakukan Analisis Risiko Kualitatif", "Risiko", "Perencanaan",
      "Peringkat risiko, probability-impact matrix", "Aji", "W2", "REG-PLN-01",
      "Memprioritaskan risiko berdasarkan probabilitas dan dampak."),
    P("8.4", "Perform Quantitative Risk Analysis", "Melakukan Analisis Risiko Kuantitatif", "Risiko", "Perencanaan",
      "Analisis kuantitatif, contingency reserve", "Aji", "W2", "REG-PLN-01",
      "Mengukur eksposur risiko dengan PERT/EMV dan menetapkan cadangan."),
    P("8.5", "Plan Risk Responses", "Merencanakan Tanggapan Risiko", "Risiko", "Perencanaan",
      "Risk response plan, contingency plan, owner", "Aji", "W2", "REG-PLN-01",
      "Menetapkan strategi avoid, mitigate, transfer, atau accept untuk setiap risiko."),
    P("8.6", "Control Risks", "Mengendalikan Risiko", "Risiko", "Pemantauan & Pengendalian",
      "Risk audit, status trigger, update register", "Aji", "W2\u20138", "REG-PLN-01",
      "Memantau risiko residual, trigger, dan efektivitas respons."),
    # Procurement
    P("9.1", "Plan Procurement Management", "Merencanakan Manajemen Pengadaan", "Pengadaan", "Perencanaan",
      "Procurement plan, make-or-buy, SOW", "Aji", "W1", "DOC-PLN-14",
      "Menetapkan kebutuhan pengadaan domain, VPS, tools, dan kontrak."),
    P("9.2", "Conduct Procurements", "Melakukan Pengadaan", "Pengadaan", "Pelaksanaan",
      "Vendor terpilih, kontrak, bukti pembelian", "Aji", "W1\u20132", "DOC-EXE-05",
      "Memilih penyedia domain/hosting dan menetapkan kesepakatan layanan."),
    P("9.3", "Control Procurements", "Mengendalikan Pengadaan", "Pengadaan", "Pemantauan & Pengendalian",
      "Review kinerja vendor, kepatuhan kontrak", "Aji", "W2\u20138", "DOC-EXE-05",
      "Memantau layanan vendor agar sesuai kontrak dan kebutuhan proyek."),
    P("9.4", "Close Procurements", "Menutup Pengadaan", "Pengadaan", "Penutupan",
      "Penutupan kontrak, evaluasi vendor, handover", "Aji", "W8", "DOC-CLS-03",
      "Menutup kontrak domain/hosting dan menyelesaikan administrasi pengadaan."),
    # Stakeholder
    P("10.1", "Identify Stakeholders", "Mengidentifikasi Pemangku Kepentingan", "Pemangku Kepentingan", "Inisiasi",
      "Stakeholder register, power/interest grid", "Zalfa", "W1", "REG-INI-01",
      "Mengidentifikasi pihak yang memengaruhi atau terpengaruh proyek."),
    P("10.2", "Plan Stakeholder Management", "Merencanakan Manajemen Stakeholder", "Pemangku Kepentingan", "Perencanaan",
      "Stakeholder management plan, engagement matrix", "Zalfa", "W1\u20132", "DOC-PLN-15",
      "Menetapkan strategi keterlibatan sesuai kekuatan dan kepentingan."),
    P("10.3", "Manage Stakeholder Engagement", "Mengelola Keterlibatan Pemangku Kepentingan", "Pemangku Kepentingan", "Pelaksanaan",
      "Engagement log, umpan balik, resolusi isu", "Zalfa", "W1\u20138", "REG-EXE-04",
      "Berkomunikasi dan melibatkan stakeholder secara aktif selama proyek."),
    P("10.4", "Control Stakeholder Engagement", "Mengendalikan Keterlibatan Pemangku Kepentingan", "Pemangku Kepentingan", "Pemantauan & Pengendalian",
      "Penilaian keterlibatan, eskalasi isu", "Zalfa", "W2\u20138", "REP-CTL-01",
      "Memantau kepuasan dan keterlibatan stakeholder serta menindaklanjuti isu."),
]

GROUP_ORDER = ["Inisiasi", "Perencanaan", "Pelaksanaan", "Pemantauan & Pengendalian", "Penutupan"]
KA_ORDER = ["Integrasi", "Lingkup", "Waktu", "Biaya", "Mutu", "SDM", "Komunikasi", "Risiko", "Pengadaan", "Pemangku Kepentingan"]

GROUP_COUNTS = {g: sum(1 for p in PROCESSES if p["group"] == g) for g in GROUP_ORDER}
KA_COUNTS = {k: sum(1 for p in PROCESSES if p["ka"] == k) for k in KA_ORDER}

# Matrix: group -> knowledge area -> count
MATRIX = {g: {k: 0 for k in KA_ORDER} for g in GROUP_ORDER}
for _p in PROCESSES:
    MATRIX[_p["group"]][_p["ka"]] += 1

GROUP_META = {
    "Inisiasi": {
        "no": 1,
        "en": "Initiating",
        "label": "Inisiasi Proyek",
        "color": "2E75B6",
        "light": "DDEBF7",
        "count": GROUP_COUNTS["Inisiasi"],
        "definition": (
            "Inisiasi proyek adalah tahap awal untuk memberikan gambaran global proyek dalam bentuk "
            "definisi atau piagam proyek (project charter). Piagam memuat ruang lingkup, tujuan, waktu, "
            "biaya, tim, risiko awal, dan kriteria keberhasilan. Dokumen ini menjadi bahan, pegangan, "
            "dan acuan dalam penyusunan Project Management Plan."
        ),
        "objectives": [
            "Menentukan tujuan proyek secara rinci dan dapat diukur.",
            "Mengidentifikasi faktor penentu keberhasilan pelaksanaan proyek.",
            "Menetapkan scope, jadwal, kebutuhan sumber daya, asumsi, dan batasan secara garis besar.",
            "Menentukan kriteria keberhasilan serta mekanisme persetujuan.",
            "Memberikan kewenangan formal kepada manajer proyek dan tim proyek.",
        ],
        "mechanism": [
            "Pemilik proyek memberikan penugasan (assignment) kepada manajer proyek dan tim proyek.",
            "Manajer proyek dan tim menyusun definisi/piagam proyek secara bersama-sama.",
            "Piagam disetujui oleh pemilik proyek dan dijadikan acuan perencanaan.",
            "Tim mengidentifikasi pemangku kepentingan dan menyusun stakeholder register.",
            "Piagam, surat penugasan, dan register disosialisasikan pada kick-off.",
        ],
        "notes": [
            "Pelaksana inisiasi adalah manajer proyek dan tim proyek.",
            "Project team assignment merupakan input inisiasi dan ditandatangani oleh pemilik proyek.",
            "Assignment dapat berbentuk surat perintah kerja atau surat keterangan lain.",
            "Pada proyek akademik, dosen pengampu berperan sebagai sponsor; pemilik Ruang Mode menjadi sumber kebutuhan.",
        ],
        "application": [
            "Kick-off dilakukan pada Minggu 1 dengan agenda konfirmasi masalah bisnis, penetapan scope MVP, pembagian peran, pemilihan tools, dan penyepakatan ritme kerja. Rapat dihadiri empat anggota tim dan menghasilkan notulen yang dibagikan pada hari yang sama.",
            "Piagam v1.0 disusun tiga hari setelah kick-off. Piagam memuat tujuan, deliverable, batas in/out, estimasi 8 minggu, anggaran Rp24.343.000, tim 4 orang, risiko awal, dan kriteria keberhasilan. Dosen pengampu menyetujui piagam sebagai sponsor akademik, sedangkan pemilik Ruang Mode memvalidasi kebutuhan bisnis.",
            "Stakeholder register mencatat delapan pihak: dosen pengampu, pemilik Ruang Mode, admin toko, pelanggan, tim proyek, program studi, pengembang berikutnya, dan penyedia domain/hosting. Setiap pihak dinilai dari sisi power, interest, kebutuhan informasi, dan strategi keterlibatan.",
            "Inisiasi ditutup dengan gate G1: piagam disetujui, tim ditugaskan, register lengkap, dan notulen kick-off dibagikan. Tanpa gate ini, tim tidak boleh masuk ke perencanaan rinci.",
        ],
        "gate": {
            "entry": "Tema/tugas proyek dari dosen dan komitmen awal tim tersedia.",
            "activities": "Kick-off, penyusunan piagam, penugasan tim, analisis stakeholder, persetujuan sponsor.",
            "exit": "Piagam disetujui, tim ditugaskan, stakeholder register lengkap, notulen kick-off dibagikan.",
            "evidence": "DOC-INI-01, DOC-INI-02, REG-INI-01, REP-INI-01.",
        },
    },
    "Perencanaan": {
        "no": 2,
        "en": "Planning",
        "label": "Perencanaan Proyek",
        "color": "2F8F83",
        "light": "DDF2EF",
        "count": GROUP_COUNTS["Perencanaan"],
        "definition": (
            "Perencanaan proyek adalah proses menyusun Project Management Plan (PMP) yang menerjemahkan "
            "piagam menjadi rencana detail. Perencanaan mencakup ruang lingkup, waktu, biaya, mutu, "
            "sumber daya, risiko, komunikasi, pengadaan, integrasi, dan pemangku kepentingan. Semakin "
            "kompleks proyek, semakin lengkap perencanaan yang dibutuhkan."
        ),
        "objectives": [
            "Menentukan scope, schedule, dan cost baseline proyek.",
            "Menetapkan prosedur pengontrolan proyek.",
            "Menentukan kualifikasi personel, peran, dan tanggung jawab.",
            "Mengidentifikasi risiko proyek dan tindakan penanggulangannya.",
            "Membuat perencanaan komunikasi selama pelaksanaan proyek.",
            "Menyetujui project baseline untuk mengukur kinerja proyek.",
        ],
        "mechanism": [
            "Manajer proyek dan tim mempelajari kembali project charter.",
            "Tim menyusun rencana turunan untuk setiap area pengetahuan.",
            "Rencana turunan diintegrasikan menjadi satu Project Management Plan.",
            "Tim menetapkan baseline lingkup, jadwal, dan biaya.",
            "Pemilik proyek menyetujui PMP dan baseline sebagai acuan pelaksanaan.",
        ],
        "notes": [
            "Pelaksana perencanaan adalah manajer proyek dan tim proyek.",
            "Manajer proyek bertanggung jawab memelihara, merevisi, dan mengomunikasikan PMP secara berkala.",
            "Manajer proyek memonitor dan melaporkan status proyek kepada pemilik proyek.",
            "Usulan perubahan harus melalui Change Control Procedure; perubahan scope, jadwal, dan biaya dilaporkan kepada pemilik dan disetujui manajemen.",
        ],
        "application": [
            "Perencanaan menggunakan pendekatan rolling wave. Minggu 1\u20132 direncanakan secara rinci, sedangkan Minggu 3\u20138 direncanakan pada level work package dan diperdalam menjelang eksekusi. Pendekatan ini menjaga dokumen tetap ringkas tanpa kehilangan kendali.",
            "WBS disusun dalam enam fase: analisis dan perencanaan (40 jam), desain sistem dan UI/UX (60 jam), pengembangan backend dan basis data (140 jam), pengembangan frontend (100 jam), pengujian dan perbaikan (50 jam), serta deployment dan dokumentasi (30 jam). Setiap fase dipecah menjadi 18 work package yang memiliki akuntabel utama.",
            "Tiga baseline disepakati pada akhir Minggu 2. Scope baseline terdiri atas 15 kebutuhan fungsional dan 8 kebutuhan nonfungsional. Schedule baseline berisi 54 aktivitas dan 6 milestone. Cost baseline sebesar Rp24.343.000 mencakup tenaga kerja, infrastruktur, dan kontingensi 10%.",
            "Risiko diidentifikasi melalui brainstorming, checklist proyek perangkat lunak, dan analisis asumsi. Dua belas risiko masuk register, dengan empat risiko tinggi: perubahan kebutuhan setelah scope freeze, keterlambatan integrasi checkout/stok, bug kritis saat UAT, dan estimasi jam yang terlalu optimistis. Setiap risiko memiliki owner, trigger, dan respons.",
            "Perencanaan ditutup dengan gate G2: PMP v1.0 disetujui, tiga baseline ditandatangani, WBS memenuhi 100% rule, RACI lengkap, risk register minimal 10 item, communication plan disepakati, dan formulir perubahan siap digunakan.",
        ],
        "gate": {
            "entry": "Piagam disetujui, tim tersedia, kebutuhan awal terkumpul.",
            "activities": "Perencanaan 10 area pengetahuan, integrasi PMP, baseline review, risk workshop, persetujuan.",
            "exit": "PMP v1.0 disetujui, scope/schedule/cost baseline ditandatangani, WBS 100% rule, RACI lengkap, risk register \u226510, communication plan dan CRF siap.",
            "evidence": "DOC-PLN-01 s.d. DOC-PLN-15, REG-PLN-01, FRM-PLN-01.",
        },
    },
    "Pelaksanaan": {
        "no": 3,
        "en": "Executing",
        "label": "Pelaksanaan Proyek",
        "color": "C55A11",
        "light": "FBE5D6",
        "count": GROUP_COUNTS["Pelaksanaan"],
        "definition": (
            "Pelaksanaan proyek adalah realisasi rencana yang tertuang dalam Project Management Plan. "
            "Fokusnya adalah mengoordinasikan kinerja tim dan sumber daya nonpersonil, menghasilkan "
            "deliverable, merealisasikan perubahan yang disetujui, serta menjaga mutu dan komunikasi."
        ),
        "objectives": [
            "Merealisasikan perencanaan proyek yang tertuang dalam PMP.",
            "Mengoordinasikan kinerja tim proyek dan mengoptimalkan sumber daya nonpersonil.",
            "Merealisasikan perubahan perencanaan proyek yang telah disetujui.",
            "Menghasilkan deliverable yang dapat diuji, didemokan, dan diterima.",
        ],
        "mechanism": [
            "Manajer proyek dan tim membentuk kerja sama tim (team building) selama proyek berlangsung.",
            "Tim melaksanakan semua tugas yang tertuang dalam PMP.",
            "Tim membuat laporan pelaksanaan proyek secara berkala.",
            "Tim mendapatkan persetujuan untuk setiap fase pekerjaan atau deliverable yang telah selesai.",
        ],
        "notes": [
            "Work Result Guideline menjadi pedoman monitoring terhadap proyek yang sedang dilaksanakan.",
            "Pedoman mencakup scope, time, dan cost sebagai tiga ukuran utama hasil pekerjaan.",
            "Setiap increment harus melewati definition of done: kode ter-review, tes kritis lulus, dapat didemokan, dan dokumentasi diperbarui.",
            "Pelaksanaan bukan hanya coding; termasuk quality assurance, team management, communication, procurement, dan stakeholder engagement.",
        ],
        "application": [
            "Eksekusi berjalan dalam increment mingguan. Minggu 3 fokus pada fondasi Laravel, autentikasi, role middleware, migrasi, dan model. Minggu 4\u20135 membangun katalog, keranjang, checkout, panel admin, dan laporan secara paralel antara backend dan frontend. Minggu 6\u20137 digunakan untuk pengujian, UAT, dan perbaikan.",
            "Setiap increment memiliki definition of done yang sama: kode ter-review, tes kritis lulus, fitur dapat didemokan, dan dokumentasi diperbarui. Ketua tim mengelola work in progress melalui GitHub Issues dengan label P0/P1/P2, estimasi jam, PIC, dan milestone. Pekerjaan P0 (auth, katalog, checkout, stok, laporan) didahulukan.",
            "Work Result Guideline memuat tiga checklist. Scope checklist memastikan fitur yang dikerjakan ada di WBS. Time checklist membandingkan jam aktual dengan estimasi. Cost checklist membandingkan pengeluaran aktual dengan RAB. Checklist diisi setiap Jumat dan menjadi bahan laporan mingguan.",
            "Quality assurance dilakukan melalui review kode, checklist pengujian, dan audit kesesuaian proses. Team management dilakukan melalui daily standup 15 menit, weekly demo, dan sesi pair programming. Komunikasi dijalankan melalui WhatsApp untuk koordinasi cepat, GitHub untuk pekerjaan teknis, dan Google Drive untuk dokumen.",
        ],
        "gate": {
            "entry": "PMP dan baseline disetujui, tim tersedia, lingkungan pengembangan siap.",
            "activities": "Pembangunan increment, quality assurance, team management, komunikasi, pengadaan, stakeholder engagement.",
            "exit": "Fitur inti selesai, QA lulus, UAT siap, dokumentasi diperbarui, tidak ada blocker kritis.",
            "evidence": "DOC-EXE-01 s.d. DOC-EXE-05, REG-EXE-01 s.d. REG-EXE-04, REP-EXE-01.",
        },
    },
    "Pemantauan & Pengendalian": {
        "no": 4,
        "en": "Monitoring and Controlling",
        "label": "Pemantauan dan Pengendalian",
        "color": "6F42C1",
        "light": "EAE2F8",
        "count": GROUP_COUNTS["Pemantauan & Pengendalian"],
        "definition": (
            "Pemantauan dan pengendalian adalah proses mengukur kinerja aktual terhadap baseline, "
            "mendeteksi penyimpangan lebih awal, dan mengambil tindakan korektif. Pengendalian "
            "memastikan pekerjaan sesuai dengan PMP serta menilai apakah rencana perlu diperbarui."
        ),
        "objectives": [
            "Memastikan pencapaian tujuan proyek sesuai target yang ditentukan.",
            "Mengontrol pelaksanaan proyek agar sesuai estimasi dan rencana awal.",
            "Menilai apakah Project Management Plan perlu diperbarui.",
            "Memberi peringatan dini atas penyimpangan scope, jadwal, biaya, mutu, dan risiko.",
        ],
        "mechanism": [
            "Kontrol scope, time, dan quality dengan membandingkan rencana terhadap actual progress menggunakan Activity Tracking Table.",
            "Kontrol cost dengan menghitung actual expenditure, membandingkannya dengan RAB, lalu menghitung Estimate to Complete.",
            "Hitung Estimate at Completion (EAC = actual expenditure + ETC) dan gunakan Form Estimate Cost at Completion.",
            "Susun Project Progress Report dari informasi scope, time, quality, dan cost.",
            "Bila pengendalian memerlukan perubahan rencana, lakukan re-planning melalui Project Planning dan PMP Update.",
        ],
        "notes": [
            "Dokumen pengendalian: PMP, Minutes of Meeting, Change Request Form, Change Request Log, Project Progress Report, Activity Tracking Table, dan Estimate Cost at Completion.",
            "Pengendalian bukan hanya menghasilkan laporan; setiap temuan harus memiliki keputusan, PIC, dan tenggat.",
            "Ambang batas dan jalur eskalasi ditetapkan sejak perencanaan agar tidak terjadi perdebatan saat krisis.",
            "Validasi scope berbeda dari kontrol kualitas: kontrol kualitas memeriksa kebenaran produk, validasi memastikan produk diterima pengguna.",
        ],
        "application": [
            "Siklus pengendalian berjalan mingguan. Setiap Senin tim membandingkan progres aktual dengan baseline, menghitung SPI/CPI, dan menetapkan prioritas minggu tersebut. Setiap Jumat tim melakukan demo increment, memperbarui Activity Tracking Table, dan mengirim Project Progress Report kepada sponsor.",
            "Activity Tracking Table memuat 54 aktivitas dengan status, persentase selesai, PV, EV, AC, PIC, dan catatan. Tabel ini menjadi sumber tunggal untuk laporan mingguan sehingga angka pada laporan dapat ditelusuri kembali ke aktivitas.",
            "Contoh simulasi pada akhir Minggu 5: BAC Rp24.343.000, PV 70% (Rp17.040.100), EV 68% (Rp16.553.240), dan AC Rp16.500.000. SPI 0,97 dan CPI 1,00 menunjukkan proyek sedikit tertinggal dari jadwal namun masih dalam anggaran. EAC dihitung Rp24.263.000, sehingga proyek masih memiliki ruang anggaran sekitar Rp80.000.",
            "Jika SPI <0,95 selama dua minggu berturut-turut, tim melakukan rapat korektif. Opsi pemulihan diurutkan berdasarkan dampak: memindahkan anggota dari tugas P2, pair programming pada modul kritis, menunda fitur Should-have, atau memakai buffer Minggu 7. Crashing hanya dipakai jika tidak menambah risiko kualitas.",
            "Semua perubahan melewati Change Request Form. Perubahan kecil (\u22644 jam dan tidak mengubah baseline) dapat disetujui ketua tim; perubahan besar (>4 jam atau berdampak >5% pada jadwal/biaya) memerlukan persetujuan sponsor. Keputusan dicatat di Change Request Log dan dikomunikasikan pada laporan mingguan.",
        ],
        "gate": {
            "entry": "Eksekusi berjalan, baseline dan data progres tersedia.",
            "activities": "Pengukuran kinerja, analisis varians, laporan, change control, re-planning bila perlu.",
            "exit": "Kinerja dalam ambang batas atau rencana korektif disetujui, UAT sign-off, change log tertutup, laporan akhir disetujui.",
            "evidence": "REP-CTL-01, REP-CTL-02, REG-CTL-01 s.d. REG-CTL-04, FRM-CTL-01.",
        },
    },
    "Penutupan": {
        "no": 5,
        "en": "Closing",
        "label": "Penutupan Proyek",
        "color": "6C757D",
        "light": "E9ECEF",
        "count": GROUP_COUNTS["Penutupan"],
        "definition": (
            "Penutupan proyek adalah akhir dari rangkaian kegiatan proyek. Tahap ini memberikan laporan "
            "tentang hasil yang diperoleh, memastikan semua deliverable dipenuhi, mencatat pekerjaan "
            "yang belum selesai, dan membubarkan tim proyek setelah semua pekerjaan dinyatakan selesai."
        ),
        "objectives": [
            "Secara formal mengakhiri proyek dengan semua pihak yang terlibat.",
            "Memastikan seluruh deliverable diterima dan tidak ada pekerjaan tertunda.",
            "Menyerahkan hasil pekerjaan dan dokumentasi kepada pemilik proyek.",
            "Mengakhiri penugasan anggota tim proyek.",
            "Merekam pembelajaran untuk proyek berikutnya.",
        ],
        "mechanism": [
            "Manajer proyek melakukan serah terima hasil pekerjaan berupa laporan pelaksanaan, laporan penyelesaian, berita acara penyelesaian, dan berita acara serah terima.",
            "Tim memverifikasi checklist penutupan dan memastikan tidak ada defect kritis terbuka.",
            "Manajer proyek menutup kontrak pengadaan (domain/hosting) dan mengarsipkan dokumen.",
            "Tim mencatat lessons learned, melakukan knowledge transfer, lalu dibubarkan.",
        ],
        "notes": [
            "Semua deliverable harus dipenuhi; outstanding task dicatat dan diselesaikan sebelum sign-off.",
            "Berita acara serah terima ditandatangani oleh pemilik proyek/sponsor.",
            "Arsip mencakup kode sumber, basis data, dokumentasi, laporan, dan akun demo.",
            "Pembubaran tim dilakukan secara formal melalui memo pelepasan tim.",
        ],
        "application": [
            "Penutupan dilakukan pada Minggu 8 secara bertahap: pembekuan kode, build produksi, deployment, seeding data demo, UAT final, demo kepada dosen, lalu serah terima. Sebelum sign-off, Zalfa memeriksa checklist penutupan yang mencakup 20 item.",
            "Serah terima mencakup source code di repositori, file basis data, README, panduan deployment, akun demo, laporan penjualan Excel, dokumen UML, dan materi presentasi. Pemilik proyek menerima salinan arsip dan berita acara serah terima.",
            "Lessons learned mencatat apa yang berhasil (parallel frontend-backend menghemat waktu), apa yang tidak berhasil (estimasi checkout terlalu optimistis), dan rekomendasi (menambah buffer integrasi dan menguji stok lebih awal). Repositori diberi tag rilis v1.0 dan basis data dibackup.",
            "Penutupan ditutup dengan gate G6: BAST ditandatangani, laporan penutupan disetujui, aset diarsipkan, dan tim dibubarkan. Proyek dinyatakan selesai secara formal.",
        ],
        "gate": {
            "entry": "Seluruh deliverable selesai, UAT ditandatangani, tidak ada defect kritis.",
            "activities": "Verifikasi akhir, serah terima, penutupan kontrak, arsip, lessons learned, pelepasan tim.",
            "exit": "BAST ditandatangani, laporan penutupan disetujui, aset diarsipkan, tim dibubarkan.",
            "evidence": "REP-CLS-01, REP-CLS-02, DOC-CLS-01 s.d. DOC-CLS-04, REG-CLS-01, CHK-CLS-01.",
        },
    },
}

# ---------------------------------------------------------------------------
# Documents per process group
# ---------------------------------------------------------------------------

DOCUMENTS = {
    "Inisiasi": [
        ("DOC-INI-01", "Project Charter", "Tujuan, scope garis besar, deliverable, jadwal, anggaran, tim, risiko awal, kriteria sukses, dan tanda tangan sponsor.", "Hafiz", "W1"),
        ("DOC-INI-02", "Surat Penugasan Tim", "Penugasan resmi manajer proyek dan anggota tim, peran, kapasitas, dan periode penugasan.", "Hafiz", "W1"),
        ("REG-INI-01", "Stakeholder Register", "Daftar pemangku kepentingan, power/interest, kebutuhan informasi, dan strategi keterlibatan.", "Zalfa", "W1"),
        ("REP-INI-01", "Notulen Kick-off", "Agenda, keputusan, action item, PIC, dan tenggat hasil kick-off.", "Zalfa", "W1"),
    ],
    "Perencanaan": [
        ("DOC-PLN-01", "Project Definition & Scope Statement", "Tujuan, batas in/out, asumsi, batasan, acceptance criteria, dan scope baseline.", "Aji", "W1\u20132"),
        ("DOC-PLN-02", "WBS & WBS Dictionary", "Enam fase, 18 work package, deliverable, estimasi jam, dan akuntabel.", "Aji", "W2"),
        ("DOC-PLN-03", "Project Team Assignment & RACI", "Peran, tanggung jawab, kapasitas, dan matriks RACI.", "Hafiz", "W1\u20132"),
        ("DOC-PLN-04", "Project Schedule", "54 aktivitas, dependency, critical path, milestone, dan schedule baseline 8 minggu.", "Hafiz", "W2"),
        ("DOC-PLN-05", "RAB & Cost Baseline", "Estimasi tenaga kerja, infrastruktur, kontingensi, dan cost baseline Rp24.343.000.", "Aji", "W2"),
        ("DOC-PLN-06", "Communication Plan", "Stakeholder, informasi, kanal, frekuensi, format, dan penanggung jawab komunikasi.", "Zalfa", "W1"),
        ("DOC-PLN-07", "Perencanaan Perubahan", "Alur change request, ambang keputusan, kewenangan, dan prosedur update baseline.", "Hafiz", "W2"),
        ("DOC-PLN-08", "Project Management Plan", "Dokumen integratif seluruh rencana turunan dan tiga baseline.", "Hafiz", "W2"),
        ("DOC-PLN-09", "Meeting & Reporting Plan", "Jadwal rapat, format laporan, audiens, dan arsip.", "Zalfa", "W1"),
        ("DOC-PLN-10", "Change Request Form & Log", "Formulir permintaan perubahan dan register keputusan perubahan.", "Hafiz", "W2"),
        ("DOC-PLN-11", "Requirements Documentation & RTM", "15 kebutuhan fungsional, 8 nonfungsional, dan traceability matrix.", "Aji", "W1"),
        ("DOC-PLN-12", "Quality Management Plan", "Standar mutu, metrik, test strategy, UAT, dan kriteria penerimaan.", "Zalfa", "W2"),
        ("DOC-PLN-13", "Risk Management Plan & Register", "Metodologi risiko, risk appetite, 12 risiko, respons, trigger, dan owner.", "Aji", "W1\u20132"),
        ("DOC-PLN-14", "Procurement Plan", "Make-or-buy domain, VPS, tools, kontrak, dan jadwal pengadaan.", "Aji", "W1"),
        ("DOC-PLN-15", "Stakeholder Management Plan", "Strategi keterlibatan, engagement matrix, dan rencana komunikasi per pihak.", "Zalfa", "W1\u20132"),
    ],
    "Pelaksanaan": [
        ("DOC-EXE-01", "Work Result Guideline", "Checklist scope, time, dan cost untuk memonitor hasil pekerjaan.", "Hafiz", "W3"),
        ("REG-EXE-01", "Timesheet & Activity Log", "Jam aktual, aktivitas, PIC, tanggal, dan catatan progres.", "Hafiz", "W1\u20138"),
        ("DOC-EXE-02", "Deliverable Acceptance Form", "Kriteria penerimaan, bukti verifikasi, dan tanda tangan penerima.", "Zalfa", "W6\u20138"),
        ("REG-EXE-02", "Issue Log", "Daftar isu, dampak, prioritas, PIC, status, dan tenggat.", "Hafiz", "W3\u20138"),
        ("DOC-EXE-03", "Quality Audit Checklist", "Kesesuaian proses, review kode, test coverage, dan tindakan perbaikan.", "Zalfa", "W3\u20137"),
        ("DOC-EXE-04", "Team Charter", "Norma kerja, ekspektasi, komunikasi, konflik, dan komitmen tim.", "Hafiz", "W1\u20132"),
        ("REG-EXE-03", "Communication Log & MoM", "Arsip komunikasi, notulen rapat, keputusan, dan action item.", "Zalfa", "W1\u20138"),
        ("DOC-EXE-05", "Procurement Records", "Bukti pembelian domain/VPS, kontrak, SLA, dan evaluasi vendor.", "Aji", "W1\u20132"),
        ("REG-EXE-04", "Stakeholder Engagement Log", "Interaksi, umpan balik, isu, dan tindak lanjut dengan stakeholder.", "Zalfa", "W1\u20138"),
    ],
    "Pemantauan & Pengendalian": [
        ("DOC-PLN-08", "Project Management Plan", "Baseline dan rencana yang menjadi acuan pengukuran kinerja.", "Hafiz", "W1\u20132"),
        ("REG-CTL-01", "Minutes of Meeting (MoM)", "Catatan rapat mingguan, keputusan, action item, PIC, dan tenggat.", "Zalfa", "W2\u20138"),
        ("FRM-CTL-01", "Change Request Form (CRF)", "Deskripsi perubahan, alasan, dampak, opsi, rekomendasi, dan persetujuan.", "Hafiz", "W2\u20138"),
        ("REG-CTL-02", "Change Request Log", "Register seluruh perubahan, status, keputusan, dan dampaknya.", "Hafiz", "W2\u20138"),
        ("REP-CTL-01", "Project Progress Report", "Ringkasan scope, jadwal, biaya, mutu, risiko, dan tindakan korektif.", "Hafiz", "W2\u20138"),
        ("REG-CTL-03", "Activity Tracking Table", "54 aktivitas, status, % selesai, PV, EV, AC, PIC, dan catatan.", "Aji", "W2\u20138"),
        ("REP-CTL-02", "Estimate Cost at Completion", "AC, ETC, EAC, VAC, dan forecast biaya proyek.", "Aji", "W2\u20138"),
        ("DOC-CTL-01", "UAT Sign-off", "Skenario UAT, hasil, defect, dan persetujuan penerimaan.", "Zalfa", "W6\u20137"),
        ("REG-CTL-04", "Defect Log & Quality Metrics", "Daftar defect, severity, status, dan metrik mutu.", "Zalfa", "W3\u20137"),
    ],
    "Penutupan": [
        ("REP-CLS-01", "Laporan Pelaksanaan Pekerjaan", "Kronologi pelaksanaan, aktivitas, kendala, dan hasil per fase.", "Hafiz", "W8"),
        ("REP-CLS-02", "Laporan Penyelesaian Pekerjaan", "Ringkasan deliverable, capaian target, dan pernyataan selesai.", "Hafiz", "W8"),
        ("DOC-CLS-01", "Berita Acara Penyelesaian Pekerjaan", "Konfirmasi seluruh pekerjaan selesai dan memenuhi kriteria.", "Hafiz", "W8"),
        ("DOC-CLS-02", "Berita Acara Serah Terima Pekerjaan", "Daftar aset yang diserahkan dan tanda tangan penerima.", "Hafiz", "W8"),
        ("DOC-CLS-03", "Asset Handover & Contract Closure", "Source code, database, akun, dokumentasi, dan penutupan domain/VPS.", "Aji", "W8"),
        ("DOC-CLS-04", "Team Release Memo", "Pelepasan anggota tim, apresiasi, dan knowledge transfer.", "Hafiz", "W8"),
        ("REG-CLS-01", "Lessons Learned Register", "Apa yang berhasil, tidak berhasil, dan rekomendasi perbaikan.", "Zalfa", "W8"),
        ("CHK-CLS-01", "Closure Checklist", "20 item verifikasi penutupan, arsip, keamanan, dan serah terima.", "Zalfa", "W8"),
    ],
}

# ---------------------------------------------------------------------------
# Project profile
# ---------------------------------------------------------------------------

IDENTITY = [
    ("Nama proyek", "Pengembangan Aplikasi E-Commerce FashionStore pada Ruang Mode"),
    ("Nama produk", "FashionStore (Toko Online Ruang Mode)"),
    ("Jenis proyek", "Pengembangan perangkat lunak akademik berbasis web"),
    ("Sponsor akademik", "Dosen pengampu Manajemen Proyek Sistem Informasi"),
    ("Pemilik studi kasus", "Ruang Mode (usaha fashion)"),
    ("Manajer proyek", "Muhammad Hafizh Prasetyo (19245024)"),
    ("Tim proyek", "4 orang: Hafiz, Aji, Rahmat, Zalfa"),
    ("Durasi", "8 minggu (40 hari kerja efektif), Oktober\u2013November 2026"),
    ("Estimasi usaha", "420 jam-orang"),
    ("Anggaran", "Rp24.343.000 termasuk kontingensi 10%"),
    ("Metodologi", "SDLC waterfall dengan increment mingguan; kerangka PMBOK Edisi Kelima"),
    ("Teknologi", "Laravel 13, PHP 8.x, SQLite/MySQL, Blade, Tailwind CSS, PhpSpreadsheet"),
    ("Repositori", "Git/GitHub dengan branch main dan tag rilis v1.0"),
    ("Status dokumen", "Final, versi 1.0"),
]

PROBLEMS = [
    ("1", "Katalog produk", "Informasi produk tersebar di media sosial, katalog cetak, dan percakapan chat.", "Pelanggan membutuhkan waktu lama untuk menemukan produk.", "Katalog terpusat dengan pencarian dan filter kategori."),
    ("2", "Varian produk", "Ukuran, warna, dan bahan tidak terdokumentasi rapi pada satu tempat.", "Risiko salah pesan, salah kirim, dan komplain pelanggan.", "Pilihan varian eksplisit pada detail produk dan keranjang."),
    ("3", "Transaksi", "Pemesanan dan konfirmasi pembayaran dicatat manual oleh admin.", "Riwayat transaksi tidak konsisten dan sulit diaudit.", "Checkout terstruktur dengan status pesanan dan pembayaran."),
    ("4", "Stok", "Pengurangan dan pengembalian stok dihitung manual.", "Stok tidak akurat dan sulit ditelusuri saat terjadi selisih.", "Otomasi stok pesanan manual dan pengembalian stok saat pembatalan."),
    ("5", "Pesanan", "Status pesanan hanya diketahui dari chat atau catatan pribadi.", "Pelanggan menunggu tanpa kepastian dan admin kewalahan.", "Riwayat, detail, dan timeline status pesanan."),
    ("6", "Laporan", "Rekap penjualan dibuat manual dari buku atau spreadsheet.", "Keputusan restock dan evaluasi penjualan terlambat.", "Laporan per periode dan ekspor Excel."),
    ("7", "Akses data", "Tidak ada pemisahan hak akses antara pengelola dan pembeli.", "Data pesanan dan pelanggan berisiko dilihat pihak tidak berwenang.", "Autentikasi, middleware role, dan pemeriksaan kepemilikan."),
]

SUCCESS_CRITERIA = [
    ("S1", "Fitur inti berjalan", "Semua kebutuhan fungsional prioritas tinggi dapat didemokan.", "15/15 kebutuhan fungsional terverifikasi", "Demo dan checklist UAT"),
    ("S2", "Mutu perangkat lunak", "Tidak ada defect kritis dan skenario kritis lulus.", "\u226595% skenario lulus; 0 defect kritis", "Test report dan defect log"),
    ("S3", "Jadwal", "Proyek selesai dalam 8 minggu.", "Semua milestone tercapai \u00b12 hari", "Schedule baseline dan progress report"),
    ("S4", "Biaya", "Realisasi tidak melebihi anggaran.", "EAC \u2264 Rp24.343.000", "Cost report dan EAC"),
    ("S5", "Dokumentasi", "Dokumentasi lengkap dan dapat diikuti.", "README, UML, ERD, test scenario, laporan", "Review dokumen"),
    ("S6", "Penerimaan", "Sponsor dan pemilik studi kasus menerima hasil.", "BAST ditandatangani", "Berita acara"),
]

DELIVERABLES = [
    ("D1", "Aplikasi FashionStore", "Storefront dan panel admin yang dapat dijalankan pada browser.", "Semua fitur inti berfungsi; login demo tersedia."),
    ("D2", "Basis data", "Skema users, categories, products, orders, order_items, dan data demo.", "Migrasi dan seeder berjalan tanpa error."),
    ("D3", "Dokumen analisis dan desain", "Activity diagram, use case, class diagram, sequence diagram, ERD, LRS.", "Sesuai notasi UML dan direview."),
    ("D4", "Dokumen perencanaan", "Charter, PMP, WBS, jadwal, RAB, risk register, communication plan.", "Disetujui pada gate G2."),
    ("D5", "Dokumen pengujian", "Test plan, test case, hasil black box, UAT, defect log.", "Lulus ambang mutu."),
    ("D6", "Laporan penjualan Excel", "Ekspor laporan per periode.", "File dapat dibuka dan angkanya sesuai basis data."),
    ("D7", "Dokumentasi teknis", "README, panduan deployment, akun demo, struktur proyek.", "Dapat diikuti pengembang berikutnya."),
    ("D8", "Laporan dan presentasi akhir", "Laporan tugas akhir dan materi demo.", "Diserahkan pada penutupan."),
]

GLOBAL_PLAN = [
    ("1", "Analisis dan perencanaan", "Kick-off, analisis kebutuhan, prioritas fitur, proses bisnis, dan baseline.", "Minggu 1", "40", "Rp2.000.000", "M1 Charter & requirements"),
    ("2", "Desain sistem dan UI/UX", "ERD, class diagram, activity diagram, wireframe, design system, arsitektur.", "Minggu 2", "60", "Rp3.000.000", "M2 Desain & baseline"),
    ("3", "Pengembangan backend dan basis data", "Migrasi, model, autentikasi, katalog, keranjang, checkout, admin, laporan.", "Minggu 3\u20135", "140", "Rp7.000.000", "M3 Fondasi backend; M4 core"),
    ("4", "Pengembangan frontend", "Blade storefront, panel admin, komponen Tailwind, responsif, integrasi.", "Minggu 4\u20135", "100", "Rp5.000.000", "M4 Storefront & admin"),
    ("5", "Pengujian dan perbaikan", "Test plan, black box, UAT, bug fixing, rekonsiliasi stok dan laporan.", "Minggu 6\u20137", "50", "Rp2.500.000", "M5 UAT & stabilisasi"),
    ("6", "Deployment dan dokumentasi", "Build produksi, deployment, seeding demo, README, laporan, presentasi.", "Minggu 8", "30", "Rp1.500.000", "M6 Release v1.0 & closure"),
    ("", "**Total**", "**Estimasi usaha proyek**", "**8 minggu**", "**420**", "**Rp21.000.000**", "**6 milestone**"),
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

BOUNDARIES_IN = [
    "Storefront: registrasi, login, katalog, pencarian, filter kategori, detail produk, varian ukuran/warna, keranjang session, checkout, tiga metode pembayaran simulasi, konfirmasi, riwayat, profil, dan ganti password.",
    "Panel admin: dashboard statistik, CRUD kategori, produk, pelanggan, pesanan, pesanan manual, otomasi stok, update status pesanan/pembayaran, laporan penjualan, dan ekspor Excel.",
    "Keamanan: hash password, CSRF token, middleware role, pemeriksaan kepemilikan pesanan, dan validasi input.",
    "Dokumentasi: activity diagram, use case, class diagram, sequence diagram, ERD, LRS, README, test scenario, laporan, dan materi demo.",
    "Pengelolaan proyek: charter, PMP, WBS, jadwal, RAB, risk register, communication plan, change log, dan laporan progres.",
]

BOUNDARIES_OUT = [
    "Payment gateway nyata (Midtrans, Xendit, Stripe) dan pemrosesan uang sungguhan.",
    "Integrasi API kurir, pelacakan resi, dan perhitungan ongkir dinamis.",
    "Notifikasi email, SMS, atau WhatsApp otomatis.",
    "Aplikasi mobile native (Android/iOS) dan aplikasi desktop.",
    "Marketplace multi-vendor, multi-gudang, dan multi-toko.",
    "Voucher, loyalty program, wishlist, review produk, live chat, dan analitik lanjutan.",
    "Integrasi ERP, akuntansi, dan pelaporan pajak.",
    "Audit keamanan produksi, penetration test, dan SLA produksi.",
]

INTERFACES = [
    ("Antarmuka pengguna", "Browser desktop dan mobile", "Pelanggan dan admin mengakses aplikasi melalui browser; tidak ada aplikasi klien terpisah."),
    ("Antarmuka sistem", "Aplikasi Laravel \u2194 SQLite/MySQL", "Satu basis data menjadi sumber data tunggal; tidak ada integrasi transaksional eksternal."),
    ("Antarmuka data", "Data produk, kategori, pelanggan, pesanan, pembayaran", "Pertukaran data melalui form web dan ekspor Excel."),
    ("Antarmuka organisasi", "Tim \u2194 sponsor/dosen \u2194 pemilik toko/admin", "Koordinasi melalui rapat, laporan, dan repositori."),
    ("Batas waktu", "8 minggu", "Tidak ada perpanjangan otomatis; perubahan jadwal melalui change control."),
    ("Batas biaya", "Rp24.343.000", "Kontingensi 10% hanya untuk risiko yang disetujui."),
]

ASSUMPTIONS = [
    ("A1", "Kebutuhan stabil setelah scope freeze akhir Minggu 2.", "Perubahan baru masuk backlog dan melalui change control."),
    ("A2", "Empat anggota tim tersedia rata-rata 13 jam per minggu.", "Kapasitas 420 jam dapat dipenuhi."),
    ("A3", "Perangkat pribadi dan internet tersedia selama proyek.", "Tidak ada biaya pengadaan perangkat baru."),
    ("A4", "Data toko dapat disimulasikan untuk demo.", "Seeder dan data dummy disiapkan."),
    ("A5", "Pembayaran bersifat simulasi.", "Tidak ada data kartu/rekening nyata yang disimpan."),
    ("A6", "Dosen pengampu berperan sebagai sponsor akademik.", "Persetujuan baseline dan perubahan besar dilakukan oleh dosen."),
    ("A7", "Domain dan VPS tersedia pada Minggu 1\u20132.", "Deployment tidak tertunda."),
    ("A8", "Satu bahasa antarmuka, yaitu Bahasa Indonesia.", "Tidak ada kebutuhan lokalisasi."),
]

CONSTRAINTS = [
    ("C1", "Waktu 8 minggu, 40 hari kerja efektif.", "Tidak ada penambahan fase besar."),
    ("C2", "Anggaran Rp24.343.000.", "Tidak ada biaya lisensi berbayar."),
    ("C3", "Tim 4 orang dengan kapasitas terbatas.", "Prioritas P0/P1/P2 dan cross-training."),
    ("C4", "Pembayaran hanya simulasi.", "Tidak ada integrasi payment gateway."),
    ("C5", "Lingkungan demo menggunakan SQLite/MySQL.", "Tidak ada infrastruktur produksi permanen."),
    ("C6", "Tidak ada API kurir dan notifikasi eksternal.", "Status pesanan dikelola manual oleh admin."),
]

TAILORING = [
    ("1", "Project Charter", "Dokumen formal 3\u20135 halaman, bukan puluhan halaman.", "Cukup untuk mengikat scope, biaya, jadwal, dan sponsor."),
    ("2", "WBS", "Dua level: 6 fase dan 18 work package.", "Kedalaman sesuai proyek 8 minggu."),
    ("3", "Schedule", "Gantt mingguan dengan 6 milestone, bukan harian.", "Progres diukur mingguan."),
    ("4", "Cost", "RAB ringkas per fase dan kategori biaya.", "Kontingensi 10% eksplisit."),
    ("5", "Quality", "Black box dan UAT, tanpa audit formal ISO.", "Sesuai skala akademik."),
    ("6", "Risk", "12 risiko dengan skor kualitatif dan 1 analisis kuantitatif contoh.", "Fokus pada risiko tinggi."),
    ("7", "Procurement", "Pembelian domain/VPS dan tools open source.", "Tidak ada tender formal."),
    ("8", "Stakeholder", "Delapan stakeholder dengan engagement matrix ringkas.", "Fokus sponsor, pemilik toko, dan pengguna."),
]

STAKEHOLDERS = [
    ("SH1", "Dosen pengampu", "Sponsor akademik", "Tinggi", "Tinggi", "Kelola secara aktif", "Persetujuan baseline, progres, dan perubahan besar."),
    ("SH2", "Pemilik Ruang Mode", "Pemilik studi kasus", "Tinggi", "Tinggi", "Kelola secara aktif", "Validasi kebutuhan, UAT, dan serah terima."),
    ("SH3", "Admin toko", "Pengguna operasional", "Sedang", "Tinggi", "Libatkan", "Kebutuhan admin, UAT, dan umpan balik."),
    ("SH4", "Pelanggan", "Pengguna akhir", "Rendah", "Tinggi", "Pantau dan libatkan", "Kebutuhan belanja dan umpan balik."),
    ("SH5", "Tim proyek", "Pelaksana", "Tinggi", "Tinggi", "Kelola secara aktif", "Koordinasi harian dan mingguan."),
    ("SH6", "Program studi", "Institusi", "Sedang", "Rendah", "Pantau", "Kepatuhan akademik dan format laporan."),
    ("SH7", "Pengembang berikutnya", "Penerima tidak langsung", "Rendah", "Sedang", "Informasikan", "Dokumentasi dan knowledge transfer."),
    ("SH8", "Penyedia domain/hosting", "Pemasok", "Rendah", "Sedang", "Pantau", "Ketersediaan layanan dan kontrak."),
]

RISKS = [
    ("R01", "Perubahan kebutuhan setelah scope freeze (scope creep)", "Lingkup", "4", "4", "16", "Tinggi", "Change control, backlog, persetujuan sponsor", "Aji", "Permintaan baru >2 item/minggu"),
    ("R02", "Keterlambatan integrasi checkout dan stok", "Jadwal/Teknis", "3", "5", "15", "Tinggi", "Integrasi harian, pair programming, buffer Minggu 7", "Hafiz", "Checkout belum terintegrasi akhir Minggu 4"),
    ("R03", "Bug kritis saat UAT", "Mutu", "3", "4", "12", "Tinggi", "Tes awal, defect triage, buffer, regression test", "Zalfa", "Defect kritis >0 saat gate G4"),
    ("R04", "Estimasi jam terlalu optimistis", "Biaya/Jadwal", "4", "3", "12", "Tinggi", "Three-point/PERT, SPI mingguan, buffer", "Hafiz", "SPI <0,95 dua minggu"),
    ("R05", "Data stok/laporan tidak konsisten", "Mutu/Data", "3", "4", "12", "Sedang", "Rekonsiliasi, single source DB, test laporan", "Aji", "Selisih stok >0 saat UAT"),
    ("R06", "Anggota tim tidak tersedia (ujian/kegiatan)", "SDM", "3", "3", "9", "Sedang", "Kalender kapasitas, cross-training, redistribusi", "Hafiz", "Kapasitas mingguan <80%"),
    ("R07", "Kehilangan data atau kode", "Teknis", "2", "5", "10", "Sedang", "Git, backup harian, cloud storage", "Aji", "Commit >2 hari tidak ada"),
    ("R08", "Kesalahan konfigurasi keamanan/akses", "Keamanan", "2", "5", "10", "Sedang", "Middleware, review, uji 403/CSRF", "Hafiz", "Akses lintas pengguna ditemukan"),
    ("R09", "Domain/hosting tidak siap", "Pengadaan", "2", "3", "6", "Rendah", "Pengadaan Minggu 1\u20132, opsi hosting cadangan", "Aji", "Domain belum aktif akhir Minggu 2"),
    ("R10", "UI tidak konsisten/responsif", "Mutu", "3", "2", "6", "Rendah", "Design system, review UI, uji viewport", "Rahmat", "Temuan UI >5 per review"),
    ("R11", "Pembayaran simulasi disalahpahami", "Stakeholder", "2", "3", "6", "Rendah", "Disclaimer, demo script, dokumentasi", "Zalfa", "Pertanyaan berulang saat demo"),
    ("R12", "Data demo tidak lengkap", "Operasional", "2", "2", "4", "Rendah", "Seeder, checklist demo, verifikasi", "Aji", "Data demo kosong saat demo"),
]

RACI = [
    ("Inisiasi", "R", "C", "I", "C", "A", "C"),
    ("Perencanaan", "A", "R", "C", "C", "C", "I"),
    ("Pelaksanaan", "A", "R", "R", "R", "I", "C"),
    ("Pemantauan & Pengendalian", "A", "R", "C", "R", "I", "I"),
    ("Penutupan", "R", "C", "I", "R", "A", "C"),
]

COMMUNICATION_PLAN = [
    ("K1", "Daily standup", "Harian, 15 menit", "Tim proyek", "WhatsApp/Google Meet", "Hafiz", "Blocker, rencana hari ini"),
    ("K2", "Weekly review", "Senin, 60 menit", "Tim dan PM", "Google Meet", "Hafiz", "SPI/CPI, prioritas, action item"),
    ("K3", "Weekly demo", "Jumat, 30 menit", "Tim dan sponsor", "Google Meet", "Zalfa", "Increment, umpan balik"),
    ("K4", "Project Progress Report", "Mingguan", "Sponsor dan pemilik", "Email/Drive", "Hafiz", "Status RAG, risiko, keputusan"),
    ("K5", "Change request", "Sesuai kebutuhan", "PM, sponsor, peminta", "Form/Drive", "Hafiz", "CRF, analisis dampak, keputusan"),
    ("K6", "UAT session", "Minggu 6\u20137", "Admin, pemilik, QA", "Google Meet", "Zalfa", "Skenario, hasil, defect"),
    ("K7", "Kick-off", "Minggu 1", "Semua stakeholder", "Google Meet", "Hafiz", "Charter, peran, jadwal"),
    ("K8", "Closure & handover", "Minggu 8", "Sponsor, pemilik, tim", "Google Meet", "Hafiz", "BAST, arsip, lessons learned"),
]

QUALITY_METRICS = [
    ("Q1", "Functional test pass rate", "\u226595%", "Test case black box", "Zalfa"),
    ("Q2", "Critical defects", "0", "Defect log", "Zalfa"),
    ("Q3", "UAT scenario pass rate", "\u226595%", "UAT sign-off", "Zalfa"),
    ("Q4", "Page load (koneksi 10 Mbps)", "\u22643 detik", "Pengukuran browser", "Rahmat"),
    ("Q5", "Responsive viewport", "360\u20131440 px", "Uji perangkat", "Rahmat"),
    ("Q6", "Excel export validity", "100% terbuka tanpa error", "Uji file", "Aji"),
    ("Q7", "Access control", "403 untuk akses tidak sah", "Uji keamanan", "Hafiz"),
    ("Q8", "Dokumentasi", "100% deliverable terdokumentasi", "Checklist", "Zalfa"),
]

CONTROL_METRICS = [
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
]

CONTROL_EXAMPLE = [
    ("BAC (Budget at Completion)", "Rp24.343.000", "Anggaran total proyek"),
    ("PV (Planned Value) akhir Minggu 5", "Rp17.040.100", "70% \u00d7 BAC"),
    ("EV (Earned Value) akhir Minggu 5", "Rp16.553.240", "68% \u00d7 BAC"),
    ("AC (Actual Cost) akhir Minggu 5", "Rp16.500.000", "Biaya aktual"),
    ("SV = EV \u2212 PV", "\u2212Rp486.860", "Sedikit tertinggal dari jadwal"),
    ("CV = EV \u2212 AC", "Rp53.240", "Sedikit di bawah anggaran"),
    ("SPI = EV / PV", "0,97", "Dalam ambang batas (\u22650,95)"),
    ("CPI = EV / AC", "1,00", "Efisien terhadap anggaran"),
    ("ETC = (BAC \u2212 EV) / CPI", "Rp7.763.000", "Perkiraan biaya sisa pekerjaan"),
    ("EAC = AC + ETC", "Rp24.263.000", "Perkiraan biaya total"),
    ("VAC = BAC \u2212 EAC", "Rp80.000", "Masih dalam anggaran"),
]

THRESHOLDS = [
    ("Hijau", "SPI/CPI \u2265 0,95; milestone \u22642 hari; 0 defect kritis", "Lanjutkan rencana; pantau mingguan."),
    ("Kuning", "SPI/CPI 0,90\u20130,949; milestone 3\u20135 hari; 1 defect kritis", "Rapat korektif; tindakan pemulihan dalam 3 hari."),
    ("Merah", "SPI/CPI < 0,90; milestone >5 hari; >1 defect kritis", "Eskalasi ke sponsor; re-baseline atau perubahan scope."),
]

GATES = [
    ("G1", "Inisiasi", "Akhir Minggu 1", "Charter disetujui, tim ditugaskan, stakeholder register lengkap.", "Sponsor"),
    ("G2", "Perencanaan", "Akhir Minggu 2", "PMP dan tiga baseline disetujui, WBS/RACI/risk register lengkap.", "Sponsor"),
    ("G3", "Fondasi teknis", "Akhir Minggu 3", "Auth, role, migrasi, model, dan katalog dasar berjalan.", "PM"),
    ("G4", "Core build", "Akhir Minggu 5", "Storefront dan admin core terintegrasi, demo internal lulus.", "PM"),
    ("G5", "UAT", "Akhir Minggu 7", "UAT \u226595%, 0 defect kritis, laporan siap.", "Sponsor/Pemilik"),
    ("G6", "Penutupan", "Akhir Minggu 8", "BAST ditandatangani, arsip lengkap, tim dibubarkan.", "Sponsor/Pemilik"),
]

WEEKLY_CYCLE = [
    ("Senin", "Plan & measure", "Review baseline, hitung SPI/CPI, tetapkan prioritas minggu.", "Hafiz", "Weekly review dan Activity Tracking Table"),
    ("Selasa\u2013Kamis", "Execute", "Implementasi fitur, review kode, pair programming, perbaikan defect.", "Tim", "Increment dan issue log"),
    ("Jumat pagi", "Verify", "Black box test, regression, rekonsiliasi data, review dokumentasi.", "Zalfa", "Test report dan defect log"),
    ("Jumat siang", "Demo & report", "Demo increment, kumpulkan umpan balik, kirim progress report.", "Hafiz/Zalfa", "MoM dan Project Progress Report"),
    ("Jumat sore", "Decide", "Tentukan tindakan korektif, perubahan, atau eskalasi.", "Hafiz", "Change log dan action item"),
]

TRACEABILITY = [
    ("Kebutuhan", "15 fungsional + 8 nonfungsional", "Requirements documentation dan RTM"),
    ("WBS", "6 fase dan 18 work package", "WBS dictionary"),
    ("Jadwal", "54 aktivitas dan 6 milestone", "Schedule baseline"),
    ("Biaya", "420 jam dan Rp24.343.000", "Cost baseline"),
    ("Mutu", "8 metrik dan test scenario", "Quality plan"),
    ("UAT", "Skenario pelanggan dan admin", "UAT sign-off"),
    ("Serah terima", "Aplikasi, data, dokumen, akun", "BAST"),
]

WBS = [
    ("A", "Analisis dan Perencanaan", "40", "A1 Kick-off & charter; A2 Kebutuhan; A3 Proses bisnis; A4 Baseline"),
    ("B", "Desain Sistem dan UI/UX", "60", "B1 ERD & database; B2 UML; B3 UI/UX; B4 Arsitektur"),
    ("C", "Pengembangan Backend dan Basis Data", "140", "C1 Setup/auth/role; C2 Katalog; C3 Keranjang/checkout; C4 Pesanan/stok; C5 Admin CRUD; C6 Laporan"),
    ("D", "Pengembangan Frontend", "100", "D1 Design system; D2 Storefront; D3 Admin UI; D4 Responsif & integrasi"),
    ("E", "Pengujian dan Perbaikan", "50", "E1 Test plan; E2 Black box; E3 UAT; E4 Bug fixing"),
    ("F", "Deployment dan Dokumentasi", "30", "F1 Build/deploy; F2 Dokumentasi teknis; F3 Laporan/presentasi; F4 Closure"),
]

SDLC = [
    ("Planning", "Analisis kebutuhan bisnis, pemilihan bahasa pemrograman, database, server, dan tools."),
    ("Analysis", "Analisis bisnis, identifikasi risiko, celah keamanan data, dan konsep high availability."),
    ("Design", "Perancangan database dan ERD, pseudocode, DFD, use case, activity diagram, HIPO, desain tema, dan form."),
    ("Implementation", "Pembuatan kode, pengujian, deployment, go-live, test scenario, manual guidance, dan technical document."),
]

ASSIGNMENT_DOCS = [
    ("1", "Inisiasi (Initiating)", "2", "Project Charter, Surat Penugasan Tim, Stakeholder Register, Notulen Kick-off."),
    ("2", "Perencanaan (Planning)", "24", "Project Management Plan, Scope Statement, Requirements Documentation, RTM, WBS, WBS Dictionary, Schedule Baseline, Cost Baseline, RAB, Quality Plan, HR Plan, Communication Plan, Risk Register, Procurement Plan, Stakeholder Plan, Change Management Plan, CRF & Log."),
    ("3", "Pelaksanaan (Executing)", "8", "Work Result Guideline, Timesheet, Issue Log, Deliverable Acceptance Form, Quality Audit Checklist, Team Charter, Communication Log, Procurement Records."),
    ("4", "Pemantauan & Pengendalian (Monitoring & Controlling)", "11", "Project Management Plan, Minutes of Meeting, Change Request Form, Change Request Log, Project Progress Report, Activity Tracking Table, Estimate Cost at Completion, UAT Sign-off, Defect Log."),
    ("5", "Penutupan (Closing)", "2", "Laporan Pelaksanaan Pekerjaan, Laporan Penyelesaian Pekerjaan, Berita Acara Penyelesaian, Berita Acara Serah Terima, Closure Checklist, Lessons Learned, Asset Handover, Team Release Memo."),
]

KNOWLEDGE_AREAS = [
    ("1", "Project Integration Management", "Manajemen Integrasi Proyek", "6", "Menyatukan seluruh proses dan rencana menjadi satu kesatuan."),
    ("2", "Project Scope Management", "Manajemen Lingkup Proyek", "6", "Menentukan dan mengendalikan apa yang termasuk dan tidak termasuk."),
    ("3", "Project Time Management", "Manajemen Waktu Proyek", "7", "Mengelola jadwal, durasi, urutan, dan ketepatan waktu."),
    ("4", "Project Cost Management", "Manajemen Biaya Proyek", "4", "Mengestimasi, menganggarkan, dan mengendalikan biaya."),
    ("5", "Project Quality Management", "Manajemen Mutu Proyek", "3", "Menetapkan standar mutu dan memverifikasi kesesuaian."),
    ("6", "Project Human Resource Management", "Manajemen Sumber Daya Manusia Proyek", "4", "Mengelola orang, peran, kapasitas, dan kinerja tim."),
    ("7", "Project Communications Management", "Manajemen Komunikasi Proyek", "3", "Memastikan informasi yang tepat sampai kepada pihak yang tepat."),
    ("8", "Project Risk Management", "Manajemen Risiko Proyek", "6", "Mengidentifikasi, menganalisis, dan merespons risiko."),
    ("9", "Project Procurement Management", "Manajemen Pengadaan Proyek", "4", "Mengelola pembelian, vendor, dan kontrak."),
    ("10", "Project Stakeholder Management", "Manajemen Pemangku Kepentingan Proyek", "4", "Mengidentifikasi dan mengelola keterlibatan stakeholder."),
]

PROCESS_GROUPS_ANSWER = [
    ("1", "Inisiasi", "Initiating", "2", "Mendefinisikan proyek dan mendapatkan kewenangan formal."),
    ("2", "Perencanaan", "Planning", "24", "Menetapkan baseline dan rencana terpadu."),
    ("3", "Pelaksanaan", "Executing", "8", "Merealisasikan rencana dan menghasilkan deliverable."),
    ("4", "Pemantauan dan Pengendalian", "Monitoring and Controlling", "11", "Mengukur kinerja dan mengambil tindakan korektif."),
    ("5", "Penutupan", "Closing", "2", "Menyelesaikan proyek secara formal dan menyerahkan hasil."),
]

GLOSSARY = [
    ("AC", "Actual Cost", "Biaya aktual yang telah dikeluarkan."),
    ("BAC", "Budget at Completion", "Anggaran total proyek."),
    ("BAST", "Berita Acara Serah Terima", "Dokumen resmi penyerahan hasil proyek."),
    ("CPI", "Cost Performance Index", "Rasio EV terhadap AC; ukuran efisiensi biaya."),
    ("CRF", "Change Request Form", "Formulir permintaan perubahan."),
    ("EAC", "Estimate at Completion", "Perkiraan biaya total proyek."),
    ("ETC", "Estimate to Complete", "Perkiraan biaya untuk menyelesaikan sisa pekerjaan."),
    ("EV", "Earned Value", "Nilai pekerjaan yang telah diselesaikan."),
    ("MoM", "Minutes of Meeting", "Notulen rapat."),
    ("PMP", "Project Management Plan", "Rencana manajemen proyek terpadu."),
    ("PV", "Planned Value", "Nilai pekerjaan yang direncanakan."),
    ("RACI", "Responsible, Accountable, Consulted, Informed", "Matriks peran dan tanggung jawab."),
    ("RAB", "Rencana Anggaran Biaya", "Rincian anggaran proyek."),
    ("SPI", "Schedule Performance Index", "Rasio EV terhadap PV; ukuran kinerja jadwal."),
    ("SV", "Schedule Variance", "Selisih EV terhadap PV."),
    ("UAT", "User Acceptance Testing", "Pengujian penerimaan pengguna."),
    ("VAC", "Variance at Completion", "Selisih BAC terhadap EAC."),
    ("WBS", "Work Breakdown Structure", "Struktur rincian pekerjaan."),
]

REFERENCES = [
    ("Project Management Institute. (2013). ", "A guide to the project management body of knowledge (PMBOK guide)", " (5th ed.). Project Management Institute."),
    ("Materi kuliah Manajemen Proyek Sistem Informasi. (2026). ", "Process group project: Kelompok proses proyek", " [Slide]. Program Studi Sistem Informasi, Universitas Bina Sarana Informatika."),
    ("Kelompok 2. (2026). ", "Project Charter & Project Overview Statement FashionStore", " [Dokumen proyek]."),
    ("Kelompok 2. (2026). ", "Laporan Tugas Akhir Perancangan Sistem Informasi E-Commerce Fashion Store pada Ruang Mode", " [Laporan]."),
    ("Kelompok 2. (2026). ", "README repositori Toko-Online", " [Dokumentasi teknis]."),
    ("Laravel. (2026). ", "Laravel 13.x documentation", ". https://laravel.com/docs"),
    ("Pressman, R. S., & Maxim, B. R. (2020). ", "Software engineering: A practitioner's approach", " (9th ed.). McGraw-Hill Education."),
    ("Sommerville, I. (2016). ", "Software engineering", " (10th ed.). Pearson."),
    ("Laudon, K. C., & Laudon, J. P. (2020). ", "Management information systems: Managing the digital firm", " (16th ed.). Pearson."),
    ("Tailwind Labs. (2026). ", "Tailwind CSS documentation", ". https://tailwindcss.com/docs"),
]
