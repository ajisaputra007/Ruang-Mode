// Membangun Makalah_PSI_RuangMode.docx dari gambar di png/ dan trace.json.
// Jalankan: NODE_PATH=<docx node_modules> node build_docx.js [pages.json] [output.docx]
// pages.json (opsional) berisi nomor halaman tiap judul untuk DAFTAR ISI (diisi
// oleh toc_pages.py setelah render pertama).
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell,
  AlignmentType, BorderStyle, WidthType, ShadingType, VerticalAlign, LevelFormat,
  Footer, PageNumber, NumberFormat, HeadingLevel, PositionalTab,
  PositionalTabAlignment, PositionalTabRelativeTo, PositionalTabLeader, PageBreak,
  TableLayoutType, TabStopType,
} = require("docx");

const HERE = __dirname;
const ROOT = path.resolve(HERE, "../../..");
const PNG = path.join(HERE, "png");
const OUT = process.argv[3] || path.join(ROOT, "Makalah_PSI_RuangMode.docx");
const PAGES = process.argv[2] && fs.existsSync(process.argv[2]) ? JSON.parse(fs.readFileSync(process.argv[2], "utf8")) : {};
const TRACE = JSON.parse(fs.readFileSync(path.join(HERE, "trace.json"), "utf8"));

// ---------- ukuran hasil ukur PDF Warkop ----------
const PT = 20;                       // 1 pt = 20 DXA
const TEXT_W = 11906 - 2 * 1440;     // 9026 DXA = 451,3 pt = 15,9 cm
const FONT = "Times New Roman";
const BODY = { line: 360, after: 160, before: 0 };   // 1,5 baris, 8 pt sesudah
const FIRST = 720;                   // inden baris pertama 1,27 cm
const L3_LEFT = 708;                 // isi di bawah judul 2.x.y (x = 107,4 pt)
const BLUE_BANNER = "203864", HDR_DESC = "8EA9DB", HDR_ACT = "B4C6E7", ISI_BG = "FFFF00";

// ---------- teks berformat: **tebal**, *miring*, `kode`, [ISI: ...] disorot ----------
function runs(text, base = {}) {
  const out = [];
  const re = /(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\[ISI:[^\]]*\])/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), font: FONT, ...base }));
    const t = m[0];
    if (t.startsWith("**")) out.push(new TextRun({ text: t.slice(2, -2), bold: true, font: FONT, ...base }));
    else if (t.startsWith("`")) out.push(new TextRun({ text: t.slice(1, -1), font: "Courier New", ...base, size: (base.size || 24) - 2 }));
    else if (t.startsWith("[ISI")) out.push(new TextRun({ text: t, highlight: "yellow", font: FONT, ...base }));
    else out.push(new TextRun({ text: t.slice(1, -1), italics: true, font: FONT, ...base }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), font: FONT, ...base }));
  return out;
}

const P = (text, o = {}) => new Paragraph({
  alignment: o.align || AlignmentType.JUSTIFIED,
  spacing: o.spacing || BODY,
  indent: o.indent || { firstLine: FIRST },
  keepNext: o.keepNext, pageBreakBefore: o.pageBreakBefore,
  children: runs(text, o.run || {}),
});
const P3 = (text, o = {}) => P(text, { ...o, indent: { left: L3_LEFT, firstLine: FIRST } });
const empty = (after = 0) => new Paragraph({ spacing: { after, line: 240 }, children: [] });

// ---------- judul ----------
const TOC = [];   // {level, num, text, key}
let headCounter = 0;
function tocKey(t) { return "h" + (++headCounter); }

function banner(text, key) {
  TOC.push({ level: 1, num: "", text, key });
  return new Paragraph({
    heading: HeadingLevel.HEADING_1, pageBreakBefore: true, alignment: AlignmentType.CENTER,
    indent: { left: -800, right: -800 },
    spacing: { before: 0, after: 480, line: 240 },
    border: ["top", "bottom", "left", "right"].reduce((a, s) => (a[s] = { style: BorderStyle.SINGLE, size: 8, color: BLUE_BANNER, space: 24 }, a), {}),
    children: [new TextRun({ text, bold: true, size: 32, font: FONT })],
  });
}
function plainTitle(text, opts = {}) {   // KATA PENGANTAR, DAFTAR ISI
  if (opts.toc !== false) TOC.push({ level: 1, num: "", text, key: tocKey() });
  return new Paragraph({
    heading: HeadingLevel.HEADING_1, pageBreakBefore: opts.pageBreakBefore !== false, alignment: AlignmentType.CENTER,
    spacing: { before: 0, after: 480, line: 240 },
    children: [new TextRun({ text, bold: true, size: 32, font: FONT })],
  });
}
function h2(num, text) {
  TOC.push({ level: 2, num, text, key: tocKey() });
  return new Paragraph({
    heading: HeadingLevel.HEADING_2, keepNext: true, keepLines: true,
    spacing: { before: 240, after: 160, line: 360 },
    children: [new TextRun({ text: `${num} ${text}`, bold: true, size: 24, font: FONT })],
  });
}
function h3(num, text) {
  TOC.push({ level: 3, num, text, key: tocKey() });
  return new Paragraph({
    heading: HeadingLevel.HEADING_3, keepNext: true, keepLines: true,
    indent: { left: 142 }, spacing: { before: 200, after: 160, line: 360 },
    children: [new TextRun({ text: `${num} ${text}`, bold: true, size: 24, font: FONT })],
  });
}
function h4(num, text) {
  TOC.push({ level: 4, num, text, key: tocKey() });
  return new Paragraph({
    heading: HeadingLevel.HEADING_4, keepNext: true, keepLines: true,
    indent: { left: L3_LEFT }, spacing: { before: 0, after: 60, line: 240 },
    children: [new TextRun({ text: `${num} ${text}`, bold: true, size: 24, font: FONT })],
  });
}
const subBold = (text, left = L3_LEFT) => new Paragraph({   // sub-judul tebal tanpa nomor
  keepNext: true, indent: { left }, spacing: { before: 120, after: 80, line: 360 },
  children: [new TextRun({ text, bold: true, size: 24, font: FONT })],
});

// ---------- daftar ----------
const bullet = (text, ref = "bul") => new Paragraph({
  numbering: { reference: ref, level: 0 }, alignment: AlignmentType.JUSTIFIED,
  spacing: { line: 360, after: 60 }, children: runs(text),
});
const numbered = (text, ref) => new Paragraph({
  numbering: { reference: ref, level: 0 }, alignment: AlignmentType.JUSTIFIED,
  spacing: { line: 360, after: 120 }, children: runs(text),
});

// ---------- gambar ----------
const FIGS = [];          // {name, num, title}
let figNo = 0;
function pngSize(file) {
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}
// huruf terkecil diagram (px di SVG, 200 dpi) untuk menjaga >= 8 pt setelah diskalakan
function minFontPt(name, s) {
  const svg = fs.readFileSync(path.join(HERE, "build", name + ".svg"), "utf8");
  const fsz = Math.min(...[...svg.matchAll(/font-size="([\d.]+)"/g)].map((m) => +m[1]));
  return fsz / 2.0833 * 0.75 * s;
}
const textHeightPt = (t) => Math.ceil(t.length / 82) * 18 + 10;   // TNR 12, spasi 1,5, lebar 14,6 cm
const PAGE_H_PT = 698;     // 29,7 cm - 2 x 2,54 cm
const MIN_PT = 8.0;
const SHRUNK = [];
function figure(name, title, reservePt = 0) {
  const file = path.join(PNG, name + ".png");
  const { w, h } = pngSize(file);
  const w96 = w * 96 / 200, h96 = h * 96 / 200;              // PNG dirender 200 dpi
  let s = Math.min(1, 601 / w96, 880 / h96);                // sama dengan metrik build.py
  if (reservePt > 0) {                                       // beri ruang untuk teks di halaman yang sama
    const avail = (PAGE_H_PT - 40 - reservePt) / 0.75;       // px 96 dpi; 40 pt = keterangan + jarak
    const s2 = Math.min(s, avail / h96);
    if (s2 < s && minFontPt(name, s2) >= MIN_PT) { SHRUNK.push(`${name} ${(s2 / s * 100).toFixed(0)}%`); s = s2; }
  }
  if (minFontPt(name, s) < MIN_PT - 0.005) throw new Error(`${name}: huruf ${minFontPt(name, s).toFixed(2)} pt`);
  figNo++;
  const num = `2.${figNo}`;
  FIGS.push({ name, num, title });
  return [
    new Paragraph({
      alignment: AlignmentType.CENTER, keepNext: true, keepLines: true, spacing: { before: 0, after: 40, line: 240 },
      children: [new ImageRun({ type: "png", data: fs.readFileSync(file), transformation: { width: Math.round(w96 * s), height: Math.round(h96 * s) }, altText: { title, description: title, name } })],
    }),
    new Paragraph({
      alignment: AlignmentType.CENTER, spacing: { before: 0, after: 200, line: 240 },
      children: [new TextRun({ text: `Gambar ${num} `, bold: true, size: 22, font: FONT }), new TextRun({ text: title, size: 22, font: FONT })],
    }),
  ];
}
// paragraf penjelas + gambar
const figRef = (text) => text.replace(/\{fig:(\w+)\}/g, (_, n) => { const f = FIGS.find((x) => x.name === n); if (!f) throw new Error("rujukan gambar belum ada: " + n); return "Gambar " + f.num; });
const fig = (name, title, text) => [...figure(name, title, textHeightPt(text)), P3(figRef(text))];

// ---------- tabel ----------
const thin = { style: BorderStyle.SINGLE, size: 4, color: "000000" };
const borders = { top: thin, bottom: thin, left: thin, right: thin };
function cell(children, width, o = {}) {
  return new TableCell({
    width: { size: width, type: WidthType.DXA }, borders: o.borders || borders,
    verticalAlign: o.v || VerticalAlign.CENTER,
    shading: o.fill ? { type: ShadingType.CLEAR, color: "auto", fill: o.fill } : undefined,
    margins: { top: 40, bottom: 40, left: 90, right: 90 },
    columnSpan: o.span,
    children,
  });
}
const cp = (text, o = {}) => new Paragraph({
  alignment: o.align || AlignmentType.LEFT, spacing: { line: 240, after: o.after || 0 },
  children: runs(text, { size: o.size || 22, bold: o.bold }),
});
const cbul = (text) => new Paragraph({
  numbering: { reference: "tbul", level: 0 }, spacing: { line: 240, after: 20 },
  children: runs(text, { size: 22 }),
});

// =====================================================================
// SAMPUL
// =====================================================================
const TITLE = "PERANCANGAN SISTEM INFORMASI PENJUALAN FASHION BERBASIS WEBSITE PADA RUANG MODE";
const logo = fs.readFileSync(path.join(ROOT, "docs/logo-ubsi.png"));
const noBorder = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const noBorders = { top: noBorder, bottom: noBorder, left: noBorder, right: noBorder };
const memberRows = [1, 2, 3, 4].map((i) => new TableRow({
  children: [
    cell([new Paragraph({ spacing: { line: 276 }, children: runs(`${i}.  [ISI: Nama anggota ${i}]`, { bold: true, size: 24 }) })], 4300, { borders: noBorders }),
    cell([new Paragraph({ spacing: { line: 276 }, children: runs(`[ISI: NIM ${i}]`, { bold: true, size: 24 }) })], 2200, { borders: noBorders }),
  ],
}));
const cover = [
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 600, after: 0, line: 276 }, children: [new TextRun({ text: TITLE, bold: true, size: 32, font: FONT })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 900, after: 900 }, children: [new ImageRun({ type: "png", data: logo, transformation: { width: 238, height: 240 }, altText: { title: "Logo", description: "Logo universitas", name: "logo" } })] }),
  new Paragraph({ indent: { left: 1440 }, spacing: { after: 240 }, children: runs("Disusun Oleh : Kelompok [ISI: nomor] (Kelas [ISI: kelas])", { bold: true, size: 24 }) }),
  new Table({ width: { size: 6500, type: WidthType.DXA }, columnWidths: [4300, 2200], indent: { size: 1440, type: WidthType.DXA }, borders: { ...noBorders, insideHorizontal: noBorder, insideVertical: noBorder }, rows: memberRows }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 1600, line: 276 }, children: runs("FAKULTAS [ISI: fakultas] PROGRAM STUDI [ISI: program studi] [ISI: UNIVERSITAS] - [ISI: KOTA] – [ISI: TAHUN]", { bold: true, size: 32 }) }),
];

// =====================================================================
// KATA PENGANTAR
// =====================================================================
const kp = [
  plainTitle("KATA PENGANTAR", { pageBreakBefore: false }),
  P("Puji dan syukur kami panjatkan ke hadirat Tuhan Yang Maha Esa atas rahmat dan karunia-Nya sehingga kami dapat menyelesaikan makalah yang berjudul \"Perancangan Sistem Informasi Penjualan Fashion Berbasis Website pada Ruang Mode\". Makalah ini disusun untuk memenuhi tugas mata kuliah [ISI: nama mata kuliah].", { indent: { left: 240, firstLine: FIRST } }),
  P("Seluruh diagram dalam makalah ini disusun ulang dari kode sumber aplikasi Ruang Mode. Setiap langkah, pesan, atribut, dan status yang digambar dapat ditelusuri ke berkas dan baris kode yang dicantumkan pada Lampiran. Dalam penyusunannya, kami mendapat dukungan dari banyak pihak. Untuk itu, kami ingin mengucapkan terima kasih kepada:", { indent: { left: 240, firstLine: FIRST } }),
  numbered("[ISI: nama dan gelar Rektor], selaku Rektor [ISI: nama universitas], atas fasilitas dan dukungan yang diberikan bagi kelancaran proses pembelajaran.", "kp"),
  numbered("[ISI: nama dan gelar Kepala Program Studi], selaku Kepala Program Studi [ISI: program studi], yang telah memberikan pengarahan dalam pengembangan keilmuan kami.", "kp"),
  numbered("[ISI: nama dan gelar dosen pengampu], selaku dosen pengampu mata kuliah [ISI: nama mata kuliah], yang telah memberikan bimbingan dan masukan selama penyusunan makalah ini.", "kp"),
  P("Ucapan terima kasih juga kami sampaikan kepada teman-teman dan keluarga yang senantiasa memberikan dukungan moral serta dorongan bagi kami dalam menyelesaikan makalah ini.", { indent: { left: 240, firstLine: 0 } }),
  P("Kami menyadari bahwa makalah ini masih memiliki kekurangan, sehingga kritik dan saran dari pembaca sangat kami harapkan untuk memperbaiki karya ini ke depannya. Semoga makalah ini bermanfaat bagi pembaca dan memperkaya wawasan dalam bidang perancangan sistem informasi berbasis website.", { indent: { left: 240, firstLine: 0 } }),
  P("[ISI: Kota], [ISI: tanggal bulan tahun]", { align: AlignmentType.RIGHT, indent: {}, spacing: { before: 240, after: 720, line: 360 } }),
  P("Penulis", { align: AlignmentType.RIGHT, indent: {} }),
];

// =====================================================================
// BAB I
// =====================================================================
const descRows = [
  ["Nama Produk/Service", ["**Ruang Mode — Toko Online Fashion**"], true],
  ["Tujuan Pengembangan", [
    "Menyediakan toko daring fashion dengan backend REST API (Laravel 13) yang terpisah dari frontend SPA (Vue 3); keduanya berkomunikasi lewat JSON.",
    "Memungkinkan pelanggan memilih produk beserta varian ukuran dan warna, lalu memesan secara mandiri.",
    "Membantu admin mengelola kategori, produk, pelanggan, pesanan, dan laporan penjualan dari satu panel.",
  ]],
  ["Fungsi Utama", [
    "Menampilkan katalog produk aktif dengan pencarian nama, filter kategori, dan urutan terbaru atau harga.",
    "Menghitung ulang harga, stok, varian, dan ongkir keranjang di server (`POST /cart/quote`).",
    "Memproses checkout dalam satu transaksi basis data yang mengunci baris produk lalu mengurangi stok.",
    "Mengelola status pesanan dan status pembayaran menurut aturan transisi yang tertulis di kode.",
    "Menyusun laporan penjualan per periode dan mengekspornya ke Excel (.xlsx).",
  ]],
  ["Target Pengguna", [
    "**Tamu**: pengunjung yang belum masuk; dapat melihat katalog, mengisi keranjang, dan mendaftar.",
    "**Pelanggan** (peran `customer`): dapat checkout, melihat riwayat pesanan, dan mengubah profil serta password.",
    "**Admin** (peran `admin`): mengelola data toko melalui panel admin.",
  ]],
  ["Manfaat Produk", [
    "Ringkasan keranjang selalu memakai harga dan stok terbaru dari server, bukan dari data di browser.",
    "Stok tidak terjual melebihi persediaan karena baris produk dikunci (`lockForUpdate`) sebelum stok diperiksa.",
    "Admin memperoleh ringkasan toko dan laporan berkala tanpa menghitung manual.",
  ]],
  ["Fitur Utama", [
    "Katalog, detail produk dengan produk terkait, dan keranjang di localStorage.",
    "Registrasi, masuk, dan keluar dengan token Laravel Sanctum.",
    "Checkout dengan metode Transfer Bank, E-Wallet, atau COD (Bayar di Tempat).",
    "Riwayat dan detail pesanan, ubah profil, ubah password.",
    "Panel admin: dashboard, kategori, produk (gambar, ukuran, warna, harga diskon), pelanggan, pesanan manual, status pesanan dan pembayaran, laporan dengan ekspor Excel.",
  ]],
  ["Teknologi yang Digunakan", [
    "**Frontend**: Vue 3 (^3.5.47), Vue Router (^5.7.0), Vite (^8.4.2), Tailwind CSS (^4.3.5).",
    "**Backend**: Laravel 13 (`laravel/framework` ^13.8) dengan PHP ^8.3, Laravel Sanctum (^4.5), PhpSpreadsheet (^5.8).",
    "**Basis data**: PostgreSQL 16 (image `postgres:16` di `compose.yaml`).",
  ]],
  ["Keunggulan Produk", [
    "Aturan bisnis pesanan terpusat di `OrderService` sehingga checkout pelanggan dan pesanan manual admin memakai pemeriksaan yang sama.",
    "Transisi status pesanan dibatasi oleh `OrderStatus::nextStatuses()`; permintaan yang tidak sah ditolak dengan HTTP 409.",
    "Percobaan masuk dan registrasi dibatasi 10 kali per menit; seluruh API dibatasi 120 permintaan per menit.",
    "Pesan validasi dan pesan galat ditulis dalam bahasa Indonesia.",
  ]],
  ["Keterbatasan", [
    "Pembayaran online disimulasikan: Transfer Bank dan E-Wallet langsung dianggap lunas saat checkout.",
    "Ongkos kirim berupa tarif tetap dari konfigurasi (`SHOP_SHIPPING_COST`, bawaan Rp15.000).",
    "Pelanggan tidak dapat membatalkan pesanan sendiri; pembatalan hanya oleh admin.",
    "Keranjang disimpan di localStorage sehingga tidak tersinkron antarperangkat.",
    "Tidak ada fitur lupa password pada rute API maupun tampilan.",
  ]],
  ["Masa Depan Pengembangan", [
    "Integrasi gerbang pembayaran sungguhan untuk menggantikan pembayaran simulasi.",
    "Perhitungan ongkos kirim berdasarkan alamat atau jasa kirim.",
    "Pembatalan pesanan oleh pelanggan dan fitur lupa password.",
    "[ISI: rencana pengembangan lain dari kelompok]",
  ]],
];
const DW = [3020, 280, 5540];
const descTable = new Table({
  width: { size: DW[0] + DW[1] + DW[2], type: WidthType.DXA }, columnWidths: DW, alignment: AlignmentType.CENTER,
  rows: [
    new TableRow({ tableHeader: true, children: [
      cell([cp("Elemen", { bold: true, align: AlignmentType.CENTER })], DW[0], { fill: HDR_DESC }),
      cell([cp("")], DW[1], { fill: HDR_DESC }),
      cell([cp("Deskripsi", { bold: true, align: AlignmentType.CENTER })], DW[2], { fill: HDR_DESC }),
    ] }),
    ...descRows.map(([label, items, plain]) => new TableRow({ cantSplit: true, children: [
      cell([cp(label, { bold: true, align: AlignmentType.CENTER })], DW[0]),
      cell([cp(":", { align: AlignmentType.CENTER })], DW[1]),
      cell(plain ? items.map((t) => cp(t, { align: AlignmentType.CENTER })) : items.map(cbul), DW[2]),
    ] })),
  ],
});

const activities = [
  ["Analisis kebutuhan", "Menentukan peran pengguna (Tamu, Pelanggan, Admin) dan fitur yang dibutuhkan setiap peran."],
  ["Perancangan basis data", "Menyusun tabel kategori, produk, pesanan, item pesanan, dan pengguna beserta relasinya dalam bentuk migrasi."],
  ["Pengembangan backend", "Membangun REST API Laravel: autentikasi Sanctum, katalog, keranjang, checkout, dan fitur admin."],
  ["Pengembangan frontend", "Membangun SPA Vue 3 untuk toko, akun pelanggan, dan panel admin."],
  ["Pengujian", "Menjalankan pengujian fitur (`tests/Feature`) dan pengujian manual alur utama."],
  ["Dokumentasi", "Menyusun README, diagram perancangan, dan makalah ini."],
];
const AW = [1100, 4300, 1500, 2126];
const actTable = new Table({
  width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: AW,
  rows: [
    new TableRow({ tableHeader: true, children: ["Nomor", "Deskripsi Aktivitas", "Jumlah Hari", "Estimasi Biaya"].map((t, i) =>
      cell([cp(t, { bold: true, align: AlignmentType.CENTER, size: 24 })], AW[i], { fill: HDR_ACT })) }),
    ...activities.map(([a], i) => new TableRow({ children: [
      cell([cp(String(i + 1), { align: AlignmentType.CENTER, size: 24 })], AW[0]),
      cell([cp(a, { size: 24 })], AW[1]),
      cell([cp("[ISI: hari]", { align: AlignmentType.CENTER, size: 24 })], AW[2]),
      cell([cp("[ISI: Rp]", { align: AlignmentType.RIGHT, size: 24 })], AW[3]),
    ] })),
    new TableRow({ children: [
      cell([cp("TOTAL", { bold: true, align: AlignmentType.CENTER, size: 24 })], AW[0] + AW[1], { span: 2 }),
      cell([cp("[ISI: hari]", { bold: true, align: AlignmentType.CENTER, size: 24 })], AW[2]),
      cell([cp("[ISI: Rp]", { bold: true, align: AlignmentType.RIGHT, size: 24 })], AW[3]),
    ] }),
  ],
});

const keuntungan = [
  ["Harga dan stok yang konsisten", "Setiap kali isi keranjang berubah, sistem menghitung ulang harga, ketersediaan varian, stok, dan ongkir di server, sehingga pelanggan melihat total yang sama dengan yang nanti disimpan."],
  ["Stok tidak terjual melebihi persediaan", "Checkout dan pesanan manual mengunci baris produk di dalam transaksi sebelum memeriksa stok, lalu mengurangi stok pada transaksi yang sama."],
  ["Alur pesanan yang terkendali", "Status pesanan hanya dapat berpindah sesuai aturan Menunggu → Diproses → Dikirim → Selesai, dan pembatalan hanya dari Menunggu atau Diproses. Pembatalan mengembalikan stok secara otomatis."],
  ["Pengelolaan data toko yang terpusat", "Admin mengelola kategori, produk beserta gambar dan varian, pelanggan, serta pesanan dari satu panel. Data yang masih dipakai (kategori berisi produk, produk yang pernah dipesan, pelanggan dengan riwayat pesanan) tidak dapat dihapus."],
  ["Laporan penjualan siap pakai", "Laporan harian, bulanan, dan tahunan berisi pendapatan, jumlah pesanan, rata-rata nilai pesanan, produk dan kategori terlaris, serta dapat diekspor ke Excel."],
  ["Akses yang aman", "Password disimpan dalam bentuk hash, akses API memakai token Sanctum, fitur admin dilindungi middleware peran, dan percobaan masuk dibatasi."],
];

const bab1 = [
  banner("BAB I : PROJECT CHARTER", tocKey()),
  h2("1.1.", "Latar Belakang"),
  P("Perdagangan pakaian dan aksesori fashion semakin banyak dilakukan secara daring. Toko yang hanya mengandalkan pencatatan manual atau percakapan pesan singkat sulit menjaga kecocokan antara stok yang ditawarkan dan pesanan yang masuk, terutama ketika satu produk memiliki beberapa ukuran dan warna."),
  P("Ruang Mode adalah aplikasi toko online fashion yang dikembangkan sebagai Proyek Akhir mata kuliah Web Programming III (RTM 0688). Aplikasi ini memisahkan backend berupa REST API Laravel 13 dan frontend berupa *Single Page Application* Vue 3, dengan basis data PostgreSQL 16. Pelanggan dapat menelusuri katalog, memilih varian, dan melakukan checkout, sedangkan admin mengelola katalog, pesanan, pelanggan, dan laporan penjualan."),
  P("[ISI: latar belakang objek/usaha yang menjadi studi kasus, bila ada. Kode sumber tidak memuat informasi tentang usaha nyata di balik nama Ruang Mode.]"),
  P("Makalah ini menyajikan perancangan sistem tersebut dalam bentuk diagram UML dan ERD. Berbeda dengan rancangan yang dibuat sebelum pengkodean, seluruh diagram di sini disusun dari kode sumber pada commit `dd925ba`, sehingga diagram menggambarkan perilaku aplikasi yang sebenarnya."),
  h2("1.2.", "Deskripsi Produk"),
  P("Ruang Mode bertujuan menyediakan sarana belanja fashion secara daring yang dapat diakses melalui peramban web. Pengunjung dapat melihat produk tanpa harus mendaftar, sedangkan pemesanan hanya dapat dilakukan oleh pelanggan yang sudah masuk. Di sisi pengelola, admin memperoleh panel untuk memantau ringkasan toko, mengelola data, memproses pesanan, dan menyusun laporan."),
  P("Berikut ini adalah deskripsi singkat mengenai produk atau servis:", { keepNext: true }),
  descTable,
  empty(160),
  h2("1.3.", "Keuntungan Yang Diharapkan"),
  P("Penerapan sistem ini diharapkan memberikan keuntungan sebagai berikut:", { keepNext: true }),
  ...keuntungan.flatMap(([t, d]) => [
    new Paragraph({ numbering: { reference: "keu", level: 0 }, keepNext: true, spacing: { line: 360, after: 0 }, children: [new TextRun({ text: t, bold: true, font: FONT, size: 24 })] }),
    new Paragraph({ alignment: AlignmentType.JUSTIFIED, indent: { left: 720 }, spacing: { line: 360, after: 120 }, children: runs(d) }),
  ]),
  h2("1.4.", "Perencanaan Aktivitas Secara Global"),
  P("Aktivitas pengembangan dikelompokkan menjadi enam tahap berikut:", { keepNext: true }),
  ...activities.flatMap(([t, d], i) => [
    new Paragraph({ keepNext: true, spacing: { line: 360, after: 0 }, children: [new TextRun({ text: `${i + 1}. ${t}`, bold: true, font: FONT, size: 24 })] }),
    new Paragraph({ alignment: AlignmentType.JUSTIFIED, indent: { left: 428 }, spacing: { line: 360, after: 120 }, children: runs(d) }),
  ]),
  P("Jumlah hari dan estimasi biaya setiap aktivitas tidak tercatat di kode sumber maupun riwayat repositori, sehingga dikosongkan untuk diisi kelompok.", { keepNext: true }),
  actTable,
];

// =====================================================================
// BAB II
// =====================================================================
const bab2 = [
  banner("BAB II : PROJECT REPORT", tocKey()),
  h2("2.1.", "Analisa Sistem Berjalan"),
  h3("2.1.1.", "Tinjauan Perusahaan"),
  subBold("Profil Perusahaan"),
  P3("[ISI: profil Ruang Mode atau usaha yang menjadi objek studi: sejarah singkat, lokasi, bidang usaha, dan struktur organisasi. Data ini tidak terdapat di kode sumber.]"),
  subBold("Proses Bisnis yang Berjalan"),
  P3("[ISI: cara usaha menjual produk sebelum sistem ini dibuat, misalnya pencatatan pesanan dan stok, serta masalah yang ditemui.]"),
  h2("2.2.", "Analisa Kebutuhan Sistem"),
  h3("2.2.1.", "Analisa Kebutuhan"),
  P3("Kebutuhan sistem diturunkan dari rute API (`backend/routes/api.php`), rute tampilan (`frontend/src/router.js`), dan aturan bisnis di kode. Sistem membedakan tiga aktor: Tamu, Pelanggan, dan Admin."),
  subBold("Kebutuhan Fungsional Tamu", 774),
  bullet("Melihat katalog produk aktif, mencari berdasarkan nama, memfilter kategori, mengurutkan (terbaru, harga termurah, harga termahal), dan berpindah halaman (12 produk per halaman).", "bul2"),
  bullet("Melihat detail produk beserta pilihan ukuran, warna, stok, dan maksimal empat produk terkait dari kategori yang sama.", "bul2"),
  bullet("Menambahkan produk ke keranjang, mengubah jumlah, dan menghapus item; isi keranjang disimpan di localStorage dan dihitung ulang oleh server.", "bul2"),
  bullet("Mendaftar sebagai pelanggan dengan nama lengkap, email, No. HP, alamat, dan password.", "bul2"),
  subBold("Kebutuhan Fungsional Pelanggan", 774),
  bullet("Masuk dan keluar; setelah masuk, pengguna diarahkan ke halaman asal atau ke halaman sesuai peran.", "bul2"),
  bullet("Melakukan checkout dengan alamat pengiriman, catatan, dan metode pembayaran Transfer Bank, E-Wallet, atau COD.", "bul2"),
  bullet("Melihat riwayat pesanan (10 per halaman) dan detail setiap pesanan miliknya.", "bul2"),
  bullet("Mengubah nama lengkap, No. HP, dan alamat; mengubah password dengan memasukkan password saat ini.", "bul2"),
  subBold("Kebutuhan Fungsional Admin", 774),
  bullet("Melihat dashboard: total produk, pesanan, pelanggan, pendapatan lunas, lima pesanan terbaru, kategori dengan produk terbanyak, dan produk dengan stok menipis.", "bul2"),
  bullet("Mengelola kategori, produk, dan pelanggan (tambah, ubah, hapus) dengan aturan penghapusan yang dicek server.", "bul2"),
  bullet("Membuat pesanan manual untuk pelanggan, mengubah status pesanan dan status pembayaran, serta menghapus pesanan yang sudah Dibatalkan.", "bul2"),
  bullet("Melihat laporan penjualan Hari Ini, Bulan Ini, atau Tahun Ini, dan mengekspornya ke Excel.", "bul2"),
  subBold("Kebutuhan Non-Fungsional", 774),
  bullet("**Keamanan**: password di-hash; autentikasi token Bearer Laravel Sanctum dengan masa berlaku bawaan 7 hari; middleware `role` menolak akses lintas peran dengan HTTP 403.", "bul2"),
  bullet("**Ketahanan**: percobaan masuk dan registrasi dibatasi 10 per menit per email dan IP; seluruh API dibatasi 120 permintaan per menit.", "bul2"),
  bullet("**Integritas data**: checkout, pesanan manual, perubahan status, dan perubahan pembayaran berjalan di dalam transaksi dengan penguncian baris.", "bul2"),
  bullet("**Validasi**: setiap masukan divalidasi oleh Form Request; galat dikembalikan per kolom (HTTP 422) dalam bahasa Indonesia.", "bul2"),
  bullet("**Antarmuka**: SPA yang berjalan di peramban web modern; tampilan dibangun dengan Tailwind CSS.", "bul2"),
  empty(120),

  // ---------- 2.2.2 Use Case ----------
  h3("2.2.2.", "Use Case Diagram"),
  P3("Use case diagram menggambarkan fungsi yang dapat dilakukan setiap aktor terhadap sistem Ruang Mode. Garis asosiasi antara aktor dan use case digambar tanpa panah. Hubungan «include» menandai langkah yang selalu dijalankan, sedangkan «extend» menandai langkah opsional. Pelanggan dan Admin adalah pengguna yang sudah masuk; keduanya tidak digambar sebagai turunan Tamu karena di kode Admin tidak dapat checkout."),
  ...fig("uc_all", "Use Case Diagram Ruang Mode (ikhtisar)", "Ikhtisar ini memuat seluruh use case ketiga aktor. Use case yang sejenis dikelompokkan agar diagram tetap terbaca; rinciannya diberikan per aktor pada gambar-gambar sesudahnya."),
  ...fig("uc_tamu", "Use Case Diagram Tamu", "Tamu dapat melihat katalog dan detail produk, dengan pencarian dan filter sebagai «extend». Mengelola keranjang selalu menyertakan pemeriksaan harga dan stok di server («include»). Tamu juga dapat mendaftar."),
  ...fig("uc_pelanggan", "Use Case Diagram Pelanggan", "Pelanggan dapat masuk, keluar, checkout (yang menyertakan pemeriksaan harga dan stok), melihat riwayat pesanan dengan detail pesanan sebagai «extend», serta mengubah profil dan password."),
  ...fig("uc_admin_a", "Use Case Diagram Admin (akun, dashboard, dan data master)", "Use case Admin dibagi menjadi dua gambar. Gambar ini memuat masuk, keluar, dashboard, profil, password, serta pengelolaan kategori, produk, dan pelanggan."),
  ...fig("uc_admin_b", "Use Case Diagram Admin (pesanan dan laporan)", "Gambar ini memuat pengelolaan pesanan. Mengubah status pesanan, mengubah status pembayaran, dan menghapus pesanan merupakan «extend» dari melihat daftar dan detail pesanan. Membuat pesanan manual menyertakan pemeriksaan harga dan stok, dan ekspor Excel merupakan «extend» dari melihat laporan."),
];

// ---------- 2.2.3 Activity ----------
const AD = [
  ["T1 – Melihat Katalog", [["ad_T1", "Activity Diagram Melihat Katalog", "Sistem mengambil kategori aktif dan satu halaman produk tersedia (12 per halaman). Setiap perubahan kata kunci, kategori, urutan, atau halaman disimpan di URL lalu produk diambil ulang; konektor A menandai kembalinya alur ke pengambilan produk."]]],
  ["T2 – Melihat Detail Produk", [["ad_T2", "Activity Diagram Melihat Detail Produk", "Produk dicari berdasarkan slug di antara produk yang tersedia. Jika ditemukan, sistem mengambil maksimal empat produk terkait. Pilihan ukuran, warna, dan jumlah hanya muncul bila stok lebih dari nol; bila tidak, ditampilkan \"Produk ini sedang habis.\""]]],
  ["T3 – Mengelola Keranjang", [
    ["ad_T3a", "Activity Diagram Menambahkan Produk ke Keranjang", "Tombol \"Tambah ke keranjang\" dan \"Beli sekarang\" baru aktif setelah ukuran dan warna yang wajib dipilih. Item dengan varian yang sama digabungkan jumlahnya, lalu keranjang disimpan di localStorage."],
    ["ad_T3b", "Activity Diagram Memeriksa dan Mengubah Keranjang", "Saat halaman Keranjang dibuka, sistem menghitung ulang harga, stok, varian, dan ongkir melalui `POST /cart/quote`. Tombol checkout hanya muncul jika semua item valid. Setiap perubahan jumlah atau penghapusan item memicu perhitungan ulang."],
  ]],
  ["T4 – Registrasi", [["ad_T4", "Activity Diagram Registrasi", "Registrasi dibatasi 10 percobaan per menit. Data yang valid disimpan sebagai akun berperan pelanggan, token akses dibuat dan disimpan di localStorage, kemudian pengguna diarahkan ke Beranda atau halaman asal."]]],
  ["P1 – Masuk", [["ad_P1", "Activity Diagram Masuk (Pelanggan)", "Setelah lolos pembatasan percobaan dan pencocokan email serta password, sistem membuat token akses. Pengguna diarahkan ke halaman asal bila ada redirect internal (misalnya Checkout); jika tidak, pelanggan ke Beranda dan admin ke Dashboard."]]],
  ["P2 – Keluar", [["ad_P2", "Activity Diagram Keluar (Pelanggan)", "Frontend mengirim permintaan logout. Jika server menerimanya, token yang sedang dipakai dihapus. Dalam kedua kemungkinan, token dan data pengguna di browser dihapus, keranjang dikosongkan, dan Beranda dibuka."]]],
  ["P3 – Checkout", [["ad_P3", "Activity Diagram Checkout", "Checkout memeriksa format data lebih dahulu. Sistem kemudian mengunci baris produk, dan baru sesudah itu memeriksa produk, varian, dan stok. Jika ada item yang tidak dapat dipesan, transaksi dibatalkan dan kesalahan ditampilkan per item. Jika semua valid, pesanan dan itemnya disimpan, stok dikurangi, dan keranjang dikosongkan."]]],
  ["P4 – Melihat Riwayat dan Detail Pesanan", [["ad_P4", "Activity Diagram Melihat Riwayat dan Detail Pesanan", "Sistem hanya mengambil pesanan milik pelanggan yang masuk, 10 per halaman dan terbaru lebih dulu. Detail pesanan dicari di antara pesanan milik pelanggan itu sehingga pesanan pelanggan lain tidak dapat dibuka."]]],
  ["P5 – Mengubah Profil", [["ad_P5", "Activity Diagram Mengubah Profil", "Pelanggan dapat mengubah nama lengkap, No. HP, dan alamat; email tidak dapat diubah. Data yang valid disimpan dan data pengguna di aplikasi diperbarui."]]],
  ["P6 – Mengubah Password", [["ad_P6", "Activity Diagram Mengubah Password", "Password baru disimpan dalam bentuk hash jika password saat ini benar dan password baru valid. Token di perangkat lain dihapus, sehingga sesi di perangkat lain berakhir."]]],
  ["A1 – Masuk (Admin)", [["ad_A1", "Activity Diagram Masuk (Admin)", "Admin yang membuka `/admin` tanpa masuk dialihkan ke halaman Masuk dengan parameter redirect. Setelah berhasil masuk, admin dibuka di Dashboard; pengguna berperan selain admin dialihkan ke Beranda."]]],
  ["A2 – Keluar (Admin)", [["ad_A2", "Activity Diagram Keluar (Admin)", "Alurnya sama dengan keluar milik pelanggan, tetapi dimulai dari header panel admin dan berakhir di halaman Masuk."]]],
  ["A3 – Melihat Dashboard", [["ad_A3", "Activity Diagram Melihat Dashboard", "Setelah token dan peran admin diperiksa, sistem menghitung statistik toko dan mengambil lima pesanan terbaru, lima kategori dengan produk terbanyak, dan lima produk aktif dengan stok menipis."]]],
  ["A4 – Mengelola Kategori", [
    ["ad_A4a", "Activity Diagram Menambah atau Mengubah Kategori", "Admin mengisi nama, deskripsi, gambar, dan status aktif. Data yang valid disimpan dengan slug unik; gambar lama diganti bila ada berkas baru."],
    ["ad_A4b", "Activity Diagram Menghapus Kategori", "Penghapusan harus dikonfirmasi. Kategori yang masih berisi produk ditolak dengan HTTP 409; jika tidak, berkas gambar dan data kategori dihapus."],
  ]],
  ["A5 – Mengelola Produk", [
    ["ad_A5a", "Activity Diagram Menambah atau Mengubah Produk", "Admin mengisi data produk, varian ukuran dan warna, serta gambar. Data yang valid disimpan dengan slug unik; gambar lama diganti bila ada berkas baru."],
    ["ad_A5b", "Activity Diagram Menghapus Produk", "Produk yang pernah dipesan tidak dapat dihapus (HTTP 409) dan admin disarankan menonaktifkannya. Produk yang belum pernah dipesan dihapus beserta berkas gambarnya."],
  ]],
  ["A6 – Mengelola Pelanggan", [
    ["ad_A6a", "Activity Diagram Menambah atau Mengubah Pelanggan", "Admin mengisi nama, email, No. HP, alamat, dan password. Data yang valid disimpan sebagai pengguna berperan pelanggan."],
    ["ad_A6b", "Activity Diagram Menghapus Pelanggan", "Pelanggan yang memiliki riwayat pesanan tidak dapat dihapus (HTTP 409). Jika tidak memiliki riwayat, token akses dan data pelanggan dihapus."],
  ]],
  ["A7 – Membuat Pesanan Manual", [["ad_A7", "Activity Diagram Membuat Pesanan Manual", "Pratinjau harga dan stok dihitung melalui `/cart/quote` setiap kali isian berubah. Saat \"Buat pesanan\" ditekan, sistem mengunci baris produk lalu memeriksa stok dan diskon. Pesanan manual selalu disimpan dengan status Menunggu dan Belum Bayar."]]],
  ["A8 – Mengubah Status Pesanan", [["ad_A8", "Activity Diagram Mengubah Status Pesanan", "Baris pesanan dikunci lalu transisi diperiksa. Pembatalan mengembalikan stok semua item. Pesanan yang akan diselesaikan tetapi belum lunas hanya diizinkan untuk COD, yang otomatis ditandai Sudah Bayar; metode lain ditolak dengan HTTP 409."]]],
  ["A9 – Mengubah Status Pembayaran", [["ad_A9", "Activity Diagram Mengubah Status Pembayaran", "Sudah Bayar hanya dapat dipilih jika saat ini Belum Bayar dan pesanan tidak Dibatalkan. Dikembalikan hanya dapat dipilih jika saat ini Sudah Bayar dan pesanan sudah Dibatalkan."]]],
  ["A10 – Menghapus Pesanan", [["ad_A10", "Activity Diagram Menghapus Pesanan", "Tombol \"Hapus pesanan\" hanya tampil untuk pesanan Dibatalkan. Server memeriksa ulang status tersebut sebelum menghapus pesanan beserta itemnya."]]],
  ["A11 – Melihat dan Mengekspor Laporan", [["ad_A11", "Activity Diagram Melihat dan Mengekspor Laporan", "Laporan dihitung dari pesanan lunas pada periode terpilih (bawaan Hari Ini). Admin dapat mengganti periode atau mengekspor laporan menjadi berkas .xlsx."]]],
];
const SD = [
  ["T1 – Melihat Katalog", [["sd_T1", "Sequence Diagram Melihat Katalog", "Katalog mengambil kategori aktif sekali, lalu mengambil produk setiap kali filter di URL berubah. Filter divalidasi di controller sebelum produk dipaginasi 12 per halaman."]]],
  ["T2 – Melihat Detail Produk", [["sd_T2", "Sequence Diagram Melihat Detail Produk", "Produk dicari dengan `firstOrFail()`. Bila tidak ada, API mengembalikan 404 dan tampilan menunjukkan pesan galat beserta tombol \"Coba lagi\"; bila ada, empat produk terkait diambil dari kategori yang sama."]]],
  ["T3 – Mengelola Keranjang", [
    ["sd_T3a", "Sequence Diagram Menambahkan Produk ke Keranjang", "Penambahan ke keranjang terjadi seluruhnya di browser: store `cart` menggabungkan item dengan varian yang sama atau menambah item baru, lalu menyimpannya ke localStorage."],
    ["sd_T3b", "Sequence Diagram Menghitung Ulang Keranjang", "Setiap perubahan isi keranjang mengirim `POST /cart/quote`. `OrderService::quote()` mengambil produk, memeriksa status aktif, varian, dan stok, lalu menghitung total."],
  ]],
  ["T4 – Registrasi", [["sd_T4", "Sequence Diagram Registrasi", "Fragmen break menunjukkan dua jalur keluar: pembatasan percobaan (429) dan kegagalan validasi `RegisterRequest` (422). Pengguna baru diberi peran Customer, lalu token \"spa\" dibuat dan dikembalikan dengan status 201."]]],
  ["P1 – Masuk", [["sd_P1", "Sequence Diagram Masuk (Pelanggan)", "Server mencari pengguna berdasarkan email dan memeriksa password dengan `Hash::check`. Jika gagal, API mengembalikan 422 \"Email atau password salah.\". Jika berhasil, token disimpan dan router membuka halaman asal atau halaman sesuai peran."]]],
  ["P2 – Keluar", [["sd_P2", "Sequence Diagram Keluar (Pelanggan)", "Token yang sedang dipakai dihapus di server. Galat dari permintaan logout diabaikan, sehingga sesi di browser dan keranjang tetap dibersihkan."]]],
  ["P3 – Checkout", [
    ["sd_P3a", "Sequence Diagram Checkout (validasi dan penguncian)", "Di dalam `DB::transaction()`, `OrderService` memanggil `quote()` dengan `lockProducts: true` yang mengunci baris produk (`lockForUpdate`). Pemeriksaan `ensureOrderable()` dilakukan sesudah penguncian; jika ada item yang gagal, transaksi dibatalkan dan API mengembalikan 422 per item."],
    ["sd_P3b", "Sequence Diagram Checkout (penyimpanan pesanan)", "Lanjutan dari gambar sebelumnya: pesanan dibuat dengan nomor ORD-, setiap item disimpan sebagai salinan nama, harga, dan varian, lalu stok setiap produk dikurangi sebelum transaksi di-commit."],
  ]],
  ["P4 – Melihat Riwayat dan Detail Pesanan", [["sd_P4", "Sequence Diagram Melihat Riwayat dan Detail Pesanan", "Kedua permintaan melewati relasi `user->orders()`, sehingga pesanan milik orang lain menghasilkan 404."]]],
  ["P5 – Mengubah Profil", [["sd_P5", "Sequence Diagram Mengubah Profil", "Data divalidasi oleh `ProfileRequest`. Setelah disimpan, `UserResource` dikembalikan dan store autentikasi di frontend diperbarui."]]],
  ["P6 – Mengubah Password", [["sd_P6", "Sequence Diagram Mengubah Password", "Setelah password diperbarui, semua token selain token aktif dihapus dan API mengembalikan 204."]]],
  ["A1 – Masuk (Admin)", [["sd_A1", "Sequence Diagram Masuk (Admin)", "Penjaga rute `beforeEach` mengalihkan admin yang belum masuk ke `/masuk?redirect=/admin`. Setelah masuk berhasil, router membuka `/admin`."]]],
  ["A2 – Keluar (Admin)", [["sd_A2", "Sequence Diagram Keluar (Admin)", "Urutannya sama dengan keluar pelanggan; setelah sesi dibersihkan, AdminLayout membuka halaman Masuk."]]],
  ["A3 – Melihat Dashboard", [["sd_A3", "Sequence Diagram Melihat Dashboard", "`DashboardController` menghitung statistik dari Product, Order, dan User, mengambil kategori dengan jumlah produk terbanyak, lalu memanggil `SalesReport::lowStockProducts(5)` untuk produk dengan stok menipis."]]],
  ["A4 – Mengelola Kategori", [
    ["sd_A4a", "Sequence Diagram Menyimpan Kategori", "Controller mengisi atribut dengan `fill()`, mengganti gambar bila ada berkas baru, lalu memanggil `save()`. Slug unik dibuat saat penyimpanan."],
    ["sd_A4b", "Sequence Diagram Menghapus Kategori", "Setelah dikonfirmasi, kategori yang masih memiliki produk ditolak dengan 409; jika tidak, berkas gambar dihapus lalu data kategori dihapus."],
  ]],
  ["A5 – Mengelola Produk", [
    ["sd_A5a", "Sequence Diagram Menyimpan Produk", "Urutannya sama dengan kategori: validasi `ProductRequest`, `fill()`, penggantian gambar opsional, lalu `save()`."],
    ["sd_A5b", "Sequence Diagram Menghapus Produk", "Produk yang memiliki item pesanan ditolak dengan 409. Produk lain dihapus beserta berkas gambarnya."],
  ]],
  ["A6 – Mengelola Pelanggan", [
    ["sd_A6a", "Sequence Diagram Menyimpan Pelanggan", "Fragmen alt membedakan penambahan pelanggan baru dan pengubahan data pelanggan yang ada."],
    ["sd_A6b", "Sequence Diagram Menghapus Pelanggan", "Tombol Hapus hanya aktif bila pelanggan belum memiliki pesanan; server tetap memeriksa ulang dan menolak dengan 409 bila ada riwayat pesanan."],
  ]],
  ["A7 – Membuat Pesanan Manual", [
    ["sd_A7a", "Sequence Diagram Pratinjau Pesanan Manual", "Pratinjau memakai endpoint yang sama dengan keranjang pelanggan, `POST /cart/quote`. Tombol \"Buat pesanan\" nonaktif sampai hasil pratinjau valid."],
    ["sd_A7b", "Sequence Diagram Menyimpan Pesanan Manual", "Pelanggan dicari dengan `findOrFail`, lalu `OrderService::createManual()` membuat pesanan berstatus Menunggu dan Belum Bayar. Kesalahan item, atau diskon yang melebihi subtotal ditambah ongkir, ditolak dengan 422. Penyimpanan pesanan sama dengan checkout pada {fig:sd_P3b}."],
  ]],
  ["A8 – Mengubah Status Pesanan", [
    ["sd_A8a", "Sequence Diagram Mengubah Status Pesanan (pemeriksaan transisi)", "`changeStatus()` mengunci baris pesanan di dalam transaksi dan memeriksa `canTransitionTo()`. Transisi yang tidak diizinkan ditolak dengan 409."],
    ["sd_A8b", "Sequence Diagram Mengubah Status Pesanan (efek perubahan)", "Jika status baru Dibatalkan, stok setiap item dikembalikan. Jika status baru Selesai dan pesanan belum lunas, metode selain COD ditolak dengan 409 \"Konfirmasi pembayaran...\", sedangkan COD ditandai Sudah Bayar. Terakhir status baru disimpan."],
  ]],
  ["A9 – Mengubah Status Pembayaran", [["sd_A9", "Sequence Diagram Mengubah Status Pembayaran", "Status pembayaran baru harus termasuk dalam `allowedPaymentStatuses()`; jika tidak, `BusinessRuleViolation` diubah menjadi respons 409."]]],
  ["A10 – Menghapus Pesanan", [["sd_A10", "Sequence Diagram Menghapus Pesanan", "Pesanan yang statusnya bukan Dibatalkan ditolak. Item pesanan ikut terhapus melalui *cascade* pada foreign key."]]],
  ["A11 – Melihat dan Mengekspor Laporan", [["sd_A11", "Sequence Diagram Melihat dan Mengekspor Laporan", "`SalesReport` dibuat untuk periode terpilih dan menghitung ringkasan, produk dan kategori terlaris, serta pesanan. Ekspor membuat `SalesReportSpreadsheet` dan mengembalikan `StreamedResponse` berupa berkas Laporan_Penjualan_{periode}_{tgl}.xlsx."]]],
];

function flowSection(num, intro, list) {
  const out = [intro];
  list.forEach(([title, figs], i) => {
    out.push(h4(`${num}.${i + 1}.`, title));
    figs.forEach(([n, t, d]) => out.push(...figure(n, t, 17 + textHeightPt(d)), P3(figRef(d))));
  });
  return out;
}

bab2.push(
  h3("2.2.3.", "Activity Diagram"),
  ...flowSection("2.2.3", P3("Activity diagram menggambarkan alur kerja setiap fungsi. Kolom kiri adalah aktor dan kolom kanan adalah sistem. Setiap percabangan memakai simbol keputusan dengan kondisi pada cabangnya, dan alur yang kembali ke langkah sebelumnya ditandai konektor berhuruf (misalnya A). Alur yang panjang dibagi menjadi dua gambar agar huruf tetap terbaca saat dicetak."), AD),
  h3("2.2.4.", "Sequence Diagram"),
  ...flowSection("2.2.4", P3("Sequence diagram menggambarkan urutan pesan antarobjek untuk setiap fungsi. Objek tampilan digambar sebagai *boundary*, controller dan service sebagai *control*, dan model sebagai *entity*. Panah penuh adalah pemanggilan, panah putus-putus adalah balasan, dan fragmen alt, opt, loop, break, serta ref mengikuti UML 2.5.1. Respons 422 dan 429 sebenarnya dihasilkan oleh Form Request atau middleware, tetapi digambar pada lifeline controller untuk menyederhanakan diagram. Pada beberapa diagram, lifeline PostgreSQL tidak digambar dan akses basis data diwakili oleh objek model."), SD),

  // ---------- 2.2.5 Class ----------
  h3("2.2.5.", "Class Diagram"),
  P3("Class diagram dibagi menjadi beberapa gambar menurut lapisan. Atribut ditulis dengan tipe data PHP, dan setiap asosiasi diberi multiplisitas di kedua ujungnya. Semua controller sebenarnya merupakan turunan kelas abstrak `Controller` yang kosong; generalisasi ini tidak digambar karena tidak menambah informasi."),
  ...fig("cd1_domain", "Class Diagram Model Domain", "Model domain terdiri dari Category, Product, Order, OrderItem, dan User. Order memiliki satu atau lebih OrderItem (komposisi), dan OrderItem menyimpan salinan nama, harga, ukuran, dan warna produk saat dipesan. Atribut password ditandai {hidden} karena disembunyikan dari keluaran JSON."),
  ...fig("cd2_enum", "Class Diagram Enumerasi", "Lima enumerasi menyimpan nilai tetap sistem: OrderStatus, PaymentMethod, PaymentStatus, ReportPeriod, dan UserRole, masing-masing dengan label bahasa Indonesia."),
  ...fig("cd3_service", "Class Diagram OrderService", "OrderService dipakai oleh CartController, controller pesanan pelanggan, dan controller pesanan admin. Kelas ini membuat Order dan OrderItem, memakai Product, serta melempar BusinessRuleViolation atau ValidationException ketika aturan dilanggar."),
  ...fig("cd4_report", "Class Diagram Laporan", "ReportController dan DashboardController memakai SalesReport. SalesReportSpreadsheet menyusun berkas Excel dari SalesReport, dan ReportPeriod menentukan rentang waktu. Operasi statis `lowStockProducts` digarisbawahi."),
  ...fig("cd5_ctrl_store", "Class Diagram Controller Toko dan Akun", "Controller untuk tamu dan pelanggan: autentikasi, katalog produk, kategori, keranjang, pesanan, dan profil."),
  ...fig("cd6_ctrl_admin", "Class Diagram Controller Admin dan Middleware", "Controller admin untuk kategori, produk, dan pelanggan memakai model masing-masing. Middleware EnsureUserHasRole memeriksa peran User sebelum rute admin atau pelanggan dijalankan."),

  // ---------- 2.2.6 ERD ----------
  h3("2.2.6.", "Entity Relationship Diagram"),
  P3("ERD digambar dengan notasi Crow's Foot berdasarkan berkas migrasi di `backend/database/migrations`. PK menandai primary key, FK foreign key, UK kolom unik, dan NULL kolom yang boleh kosong."),
  ...fig("erd1_domain", "ERD Tabel Domain", "Satu kategori memiliki nol atau lebih produk, satu pengguna memiliki nol atau lebih pesanan, dan satu pesanan memiliki satu atau lebih item. Satu produk dapat muncul di nol atau lebih item pesanan."),
  ...fig("erd2_infra", "ERD Tabel Pendukung Laravel", "Tabel pendukung dibuat oleh migrasi bawaan Laravel. Hanya personal_access_tokens yang berelasi dengan users, dan relasi itu bersifat polimorfik sehingga tidak memiliki foreign key (garis putus-putus). Kolom user_id di sessions juga tidak diberi constraint foreign key."),

  // ---------- 2.2.7 State ----------
  h3("2.2.7.", "State Machine Diagram"),
  P3("State machine diagram menggambarkan perubahan status pesanan dan status pembayaran. Transisi diambil dari `OrderStatus::nextStatuses()`, `OrderService`, dan `Order::allowedPaymentStatuses()`."),
  ...fig("sm1_order", "State Machine Diagram Status Pesanan", "Checkout dengan Transfer Bank atau E-Wallet langsung berstatus Diproses, sedangkan checkout COD dan pesanan manual admin dimulai dari Menunggu. Pembatalan mengembalikan stok. Pesanan dapat diselesaikan jika sudah lunas atau metodenya COD. Pelanggan tidak dapat membatalkan pesanan; semua transisi dilakukan oleh admin."),
  ...fig("sm2_payment", "State Machine Diagram Status Pembayaran", "Pembayaran berpindah dari Belum Bayar ke Sudah Bayar, dan dari Sudah Bayar ke Dikembalikan hanya bila pesanan Dibatalkan."),

  // ---------- 2.2.8 Component ----------
  h3("2.2.8.", "Component Diagram"),
  P3("Component diagram memakai notasi UML 2.5.1: antarmuka yang disediakan digambar sebagai lingkaran (*lollipop*) dan ketergantungan sebagai panah putus-putus."),
  ...fig("cmp1", "Component Diagram Sistem", "Frontend SPA memakai antarmuka REST API `/api/v1` yang disediakan Backend API. Backend memakai basis data PostgreSQL melalui SQL dan menyimpan berkas gambar di disk public."),
  ...fig("cmp2_frontend", "Component Diagram Frontend", "Komponen frontend terdiri dari router, tampilan, layout, komponen, composable, store, dan klien API. Store autentikasi dan keranjang memakai localStorage."),
  ...fig("cmp3_backend", "Component Diagram Backend", "Permintaan melewati Routes dan Middleware, divalidasi Form Requests, diproses Controllers dan Services, lalu dikembalikan melalui Resources. Laravel Sanctum digambar sebagai pustaka eksternal."),

  // ---------- 2.2.9 Deployment ----------
  h3("2.2.9.", "Deployment Diagram"),
  P3("Deployment diagram menggambarkan lingkungan pengembangan sebagaimana dijelaskan di README dan `compose.yaml`. Lingkungan produksi tidak digambar karena README hanya menyebut bahwa hasil build frontend (`dist`) disajikan sebagai situs statis."),
  ...fig("dp1", "Deployment Diagram Lingkungan Pengembangan", "Dalam satu komputer pengembang berjalan peramban web, server pengembangan Vite di port 5173, `php artisan serve` di port 8000, dan kontainer Docker `postgres:16` yang dipetakan dari port 55432 ke 5432."),

  // ---------- 2.2.10 Package ----------
  h3("2.2.10.", "Package Diagram"),
  P3("Package diagram menggambarkan pengelompokan folder kode dan ketergantungan antarpaket. Agar diagram terbaca, hanya ketergantungan utama yang digambar."),
  ...fig("pk1_frontend", "Package Diagram Frontend", "Paket views dibagi menjadi store, account, dan admin. Tampilan memakai layouts, components, composables, stores, utils, dan api."),
  ...fig("pk2_backend", "Package Diagram Backend", "Controllers bergantung pada Requests, Resources, Exports, Services, dan Models. Services memakai Models dan Exceptions, sedangkan Models memakai Enums."),
  ...fig("pk3_database", "Package Diagram Database", "Paket migrations, factories, dan seeders di `backend/database` bergantung pada app/Models dan app/Enums."),
);

// =====================================================================
// LAMPIRAN: TABEL JEJAK
// =====================================================================
const figByName = Object.fromEntries(FIGS.map((f) => [f.name, f.num]));
function diagRef(s) {
  return s.split(",").map((x) => x.trim()).map((x) => {
    const m = x.match(/^(ad|sd)_([A-Z])(\d+)\.\.\2?(\d+)$/);
    if (m) {
      const nums = FIGS.filter((f) => { const k = f.name.match(/^(ad|sd)_([A-Z])(\d+)/); return k && k[1] === m[1] && k[2] === m[2] && +k[3] >= +m[3] && +k[3] <= +m[4]; }).map((f) => f.num);
      return `${nums[0]}–${nums[nums.length - 1]}`;
    }
    return figByName[x] || x;
  }).join("; ");
}
const TW = [480, 1250, 3396, 3900];
const traceTable = new Table({
  width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: TW, layout: TableLayoutType.FIXED,
  rows: [
    new TableRow({ tableHeader: true, children: ["No", "Gambar", "Elemen", "Berkas : baris"].map((t, i) => cell([cp(t, { bold: true, align: AlignmentType.CENTER, size: 20 })], TW[i], { fill: HDR_ACT })) }),
    ...TRACE.map((r, i) => new TableRow({ cantSplit: true, children: [
      cell([cp(String(i + 1), { align: AlignmentType.CENTER, size: 18 })], TW[0], { v: VerticalAlign.TOP }),
      cell([cp(diagRef(r.diagram), { size: 18 })], TW[1], { v: VerticalAlign.TOP }),
      cell([cp(r.elemen, { size: 18 })], TW[2], { v: VerticalAlign.TOP }),
      cell([new Paragraph({ spacing: { line: 240, after: 0 }, children: [new TextRun({ text: `${r.file}:${r.baris}`, font: FONT, size: 18 })] })], TW[3], { v: VerticalAlign.TOP }),
    ] })),
  ],
});
const lampiran = [
  banner("LAMPIRAN : TABEL JEJAK", tocKey()),
  P("Tabel berikut memetakan elemen diagram ke berkas dan baris kode pada commit `dd925ba`. Kolom Gambar merujuk nomor gambar di BAB II. Nomor baris dihasilkan otomatis oleh skrip `docs/uml-makalah/psi/trace.py` dengan mencari pola teks di setiap berkas.", { keepNext: true }),
  traceTable,
];

// =====================================================================
// DAFTAR ISI (manual, dengan dot leader; nomor halaman dari pages.json)
// =====================================================================
function tocLine(e) {
  const page = PAGES[e.key] != null ? String(PAGES[e.key]) : "?";
  const right = { type: TabStopType.RIGHT, position: TEXT_W, leader: "dot" };
  if (e.level === 1) return new Paragraph({ indent: { left: 240 }, tabStops: [right], spacing: { before: 60, after: 60, line: 276 }, children: [new TextRun({ text: `${e.text}\t${page}`, bold: true, font: FONT, size: 22 })] });
  if (e.level === 2) return new Paragraph({ indent: { left: 462 }, tabStops: [{ type: TabStopType.LEFT, position: 1122 }, right], spacing: { after: 40, line: 276 }, children: [new TextRun({ text: `${e.num}\t${e.text}\t${page}`, font: "Calibri", size: 22 })] });
  return new Paragraph({ indent: { left: 680 }, tabStops: [right], spacing: { after: 40, line: 276 }, children: [new TextRun({ text: `${e.num} ${e.text}\t${page}`, font: "Calibri", size: 22 })] });
}
// judul KATA PENGANTAR sudah terdaftar; DAFTAR ISI didaftarkan di posisi ke-2
const tocTitle = plainTitle("DAFTAR ISI", { toc: false });
const tocKeyDI = "h_daftar_isi";
const kpEntry = TOC.shift();   // KATA PENGANTAR
const tocEntries = [kpEntry, { level: 1, num: "", text: "DAFTAR ISI", key: tocKeyDI }, ...TOC].filter((e) => e.level <= 3);
const tocBody = [tocTitle, ...tocEntries.map(tocLine)];

// daftar judul untuk toc_pages.py
fs.writeFileSync(path.join(HERE, "build", "headings.json"), JSON.stringify(tocEntries.map((e) => ({ key: e.key, level: e.level, text: e.num ? `${e.num} ${e.text}` : e.text })), null, 1));
fs.writeFileSync(path.join(HERE, "build", "figures.json"), JSON.stringify(FIGS, null, 1));

// =====================================================================
// DOKUMEN
// =====================================================================
const footer = new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ children: [PageNumber.CURRENT], font: "Calibri", size: 22 })] })] });
const page = { size: { width: 11906, height: 16838 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440, footer: 708, header: 708 } };
const bulletLevel = (left, hanging) => [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left, hanging } }, run: { font: "Symbol" } } }];
const doc = new Document({
  creator: "[ISI: Kelompok]", title: TITLE,
  styles: {
    default: { document: { run: { font: FONT, size: 24 }, paragraph: { spacing: BODY } } },
    paragraphStyles: [1, 2, 3, 4].map((n) => ({ id: `Heading${n}`, name: `Heading ${n}`, basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, bold: true, size: n === 1 ? 32 : 24, color: "000000" }, paragraph: { keepNext: true, outlineLevel: n - 1 } })),
  },
  numbering: { config: [
    { reference: "bul", levels: bulletLevel(1418, 360) },
    { reference: "bul2", levels: bulletLevel(1134, 360) },
    { reference: "tbul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 300, hanging: 220 } } } }] },
    { reference: "kp", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 960, hanging: 360 } } } }] },
    { reference: "keu", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 720, hanging: 360 } }, run: { bold: true } } }] },
  ] },
  sections: [
    { properties: { page }, children: cover },
    { properties: { page: { ...page, pageNumbers: { start: 1, formatType: NumberFormat.LOWER_ROMAN } } }, footers: { default: footer }, children: [...kp, ...tocBody] },
    { properties: { page: { ...page, pageNumbers: { start: 1, formatType: NumberFormat.DECIMAL } } }, footers: { default: footer }, children: [...bab1, ...bab2, ...lampiran] },
  ],
});

if (fs.existsSync(OUT) && !process.env.ALLOW_OVERWRITE) {
  console.error(`Berkas sudah ada, tidak ditimpa: ${OUT} (set ALLOW_OVERWRITE=1 untuk hasil build skrip ini)`);
  process.exit(1);
}
Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync(OUT, buf);
  console.log(`diperkecil agar teks muat: ${SHRUNK.join(', ')}`);
  console.log(`OK ${OUT}  (${FIGS.length} gambar, ${TRACE.length} baris jejak, ${tocEntries.length} entri daftar isi)`);
});
