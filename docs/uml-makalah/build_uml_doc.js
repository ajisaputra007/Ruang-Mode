const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell,
  AlignmentType, WidthType, ShadingType, BorderStyle, HeadingLevel, Footer,
  PageNumber, SequentialIdentifier, VerticalAlign,
} = require('docx');

const UML = '/tmp/claude-1000/s/612078137501/scratchpad/uml';
const OUT = process.argv[2];
const FONT = 'Times New Roman';

// ---------- helpers ----------
// *teks* = miring (istilah asing), `kode` = Courier New
function runs(text, base = {}) {
  const out = [];
  const re = /(\*[^*]+\*|`[^`]+`)/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...base }));
    const t = m[0];
    if (t[0] === '*') out.push(new TextRun({ text: t.slice(1, -1), italics: true, ...base }));
    else out.push(new TextRun({ text: t.slice(1, -1), font: 'Courier New', size: (base.size || 24) - 2, ...base, ...(base.font ? {} : {}) }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
  return out;
}
const P = (text) => new Paragraph({ style: 'Body', children: runs(text) });
const H1 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(t)] });
const H2 = (t, brk = false) => new Paragraph({ heading: HeadingLevel.HEADING_2, pageBreakBefore: brk, children: runs(t) });
const H3 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_3, children: runs(t) });

function pngSize(file) {
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20), data: b };
}
function figure(name, caption, maxCm = 22.75) {
  const { w, h, data } = pngSize(path.join(UML, 'out', name + '.png'));
  const w96 = w * 96 / 220, h96 = h * 96 / 220;
  const s = Math.min(604 / w96, (maxCm / 2.54 * 96) / h96, 1);
  return [
    new Paragraph({
      alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 120, after: 60, line: 240 },
      children: [new ImageRun({ type: 'png', data, transformation: { width: Math.round(w96 * s), height: Math.round(h96 * s) },
        altText: { title: caption, description: caption, name } })],
    }),
    new Paragraph({ style: 'Caption', children: [new TextRun('Gambar '), new SequentialIdentifier('Gambar'), ...runs('. ' + caption)] }),
  ];
}
const tableCaption = (caption) => new Paragraph({ style: 'Caption', keepNext: true, spacing: { before: 120, after: 120 },
  children: [new TextRun('Tabel '), new SequentialIdentifier('Tabel'), ...runs('. ' + caption)] });

const border = { style: BorderStyle.SINGLE, size: 4, color: '000000' };
const borders = { top: border, bottom: border, left: border, right: border };
function cell(content, width, opts = {}) {
  const children = Array.isArray(content) ? content : [new Paragraph({ style: 'Cell', alignment: opts.align, children: runs(String(content), opts.bold ? { bold: true } : {}) })];
  return new TableCell({ borders, width: { size: width, type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER,
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    shading: opts.head ? { fill: 'D9D9D9', type: ShadingType.CLEAR, color: 'auto' } : undefined, children });
}
function symImg(key) {
  const data = fs.readFileSync(path.join(UML, 'sym', key + '.png'));
  return [new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 0, after: 0, line: 240 },
    children: [new ImageRun({ type: 'png', data, transformation: { width: 116, height: 51 }, altText: { title: key, description: key, name: key } })] })];
}
const SYMW = [560, 2000, 1900, 4610];
function symbolTable(rows) {
  const head = new TableRow({ tableHeader: true, children: ['No', 'Simbol', 'Nama', 'Keterangan'].map((t, i) => cell(t, SYMW[i], { head: true, bold: true, align: AlignmentType.CENTER })) });
  const body = rows.map((r, i) => new TableRow({ cantSplit: true, children: [
    cell(String(i + 1), SYMW[0], { align: AlignmentType.CENTER }), cell(symImg(r[0]), SYMW[1]), cell(r[1], SYMW[2]), cell(r[2], SYMW[3]),
  ] }));
  return new Table({ width: { size: 9070, type: WidthType.DXA }, columnWidths: SYMW, rows: [head, ...body] });
}
function plainTable(widths, header, rows) {
  const head = new TableRow({ tableHeader: true, children: header.map((t, i) => cell(t, widths[i], { head: true, bold: true, align: AlignmentType.CENTER })) });
  const body = rows.map((r) => new TableRow({ cantSplit: true, children: r.map((t, i) => cell(t, widths[i], { align: i < r.length - 1 ? AlignmentType.CENTER : undefined })) }));
  return new Table({ width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA }, columnWidths: widths, rows: [head, ...body] });
}
const spacer = () => new Paragraph({ style: 'Body', spacing: { before: 0, after: 0 }, children: [] });

// ---------- isi ----------
const c = [];
c.push(H1('PEMODELAN SISTEM DENGAN UML'));
c.push(P('Bagian ini memodelkan aplikasi web toko *fashion* Ruang Mode dengan *Unified Modeling Language* (UML). Model disusun dari kode sumber versi terbaru, yaitu *frontend Single Page Application* berbasis Vue 3 dan *backend REST API* Laravel 13 yang memakai autentikasi *token* Laravel Sanctum serta basis data PostgreSQL. Tiga jenis diagram digunakan: *activity diagram* untuk alur kerja, *class diagram* untuk struktur kelas, dan *sequence diagram* untuk urutan interaksi antarobjek.'));
c.push(P('Notasi mengikuti spesifikasi UML 2.5.1 yang diterbitkan oleh *Object Management Group* (OMG). UML versi 2.4.1 juga telah ditetapkan sebagai standar internasional ISO/IEC 19505-1 dan ISO/IEC 19505-2:2012. Semua diagram digambar dengan PlantUML dalam warna hitam-putih agar tetap jelas saat dicetak.'));

// A. Notasi
c.push(H2('A. Notasi UML yang Digunakan'));
c.push(P('Tabel berikut menjelaskan simbol yang muncul pada diagram di bagian ini, dikelompokkan menurut jenis diagram.'));
c.push(H3('1. Simbol *Activity Diagram*'));
c.push(tableCaption('Simbol *Activity Diagram*'));
c.push(symbolTable([
  ['a_initial', '*Initial node* (titik awal)', 'Menandai awal alur aktivitas. Setiap diagram memiliki satu titik awal.'],
  ['a_final', '*Activity final node* (titik akhir)', 'Menandai akhir alur; seluruh aktivitas berhenti ketika alur mencapai simbol ini.'],
  ['a_action', '*Action* (aksi)', 'Satu langkah kerja yang dilakukan oleh aktor atau oleh sistem.'],
  ['a_flow', '*Control flow* (alur kontrol)', 'Menunjukkan urutan perpindahan dari satu aksi ke aksi berikutnya.'],
  ['a_decision', '*Decision / merge node* (keputusan / penggabungan)', 'Percabangan alur. Setiap cabang diberi kondisi penjaga (*guard*) dalam kurung siku, misalnya [ya] atau [tidak]. Simbol yang sama dipakai untuk menggabungkan kembali cabang-cabang tersebut.'],
  ['a_fork', '*Fork / join node* (percabangan paralel)', 'Membagi alur menjadi beberapa aksi yang tidak saling bergantung (*fork*) lalu menyatukannya kembali (*join*).'],
  ['a_lane', '*Activity partition* (*swimlane*)', 'Kolom yang menunjukkan pihak pelaksana aksi: aktor (Pengunjung, Pengguna, Pelanggan, Admin) atau Sistem.'],
  ['a_connector', '*Connector* (konektor)', 'Penghubung ke titik lain yang berlabel sama. Pada diagram ini konektor A mengembalikan alur ke langkah pengisian formulir setelah validasi gagal, sehingga tidak perlu menggambar garis balik yang panjang.'],
]));
c.push(spacer());
c.push(H3('2. Simbol *Class Diagram*'));
c.push(tableCaption('Simbol *Class Diagram*'));
c.push(symbolTable([
  ['c_class', '*Class* (kelas)', 'Kotak tiga bagian: nama kelas, atribut, dan operasi. Tanda + berarti *public* dan − berarti *private*. Atribut ditulis `nama : tipe [multiplisitas]`; operasi bergaris bawah bersifat statis.'],
  ['c_enum', '*Enumeration* (enumerasi)', 'Tipe data dengan himpunan nilai tetap, ditandai stereotip «enumeration».'],
  ['c_assoc', '*Association* (asosiasi) dan multiplisitas', 'Hubungan struktural antarkelas. Angka di ujung garis adalah multiplisitas: 1 = tepat satu, 0..* = nol atau lebih, 1..* = minimal satu. Segitiga kecil menunjukkan arah membaca nama relasi.'],
  ['c_directed', '*Directed association* (asosiasi berarah)', 'Kelas asal menyimpan referensi ke kelas tujuan (navigasi satu arah).'],
  ['c_comp', '*Composition* (komposisi)', 'Hubungan utuh–bagian yang kuat. Belah ketupat hitam berada di sisi kelas utuh; bagian tidak dapat berdiri sendiri dan ikut terhapus bersama induknya.'],
  ['c_dep', '*Dependency* (dependensi)', 'Kelas asal memakai kelas tujuan tanpa menyimpannya. Stereotip menjelaskan jenis pemakaian: «use» dan «create» berasal dari profil standar UML, sedangkan «throw» dan «update» adalah stereotip tambahan untuk memperjelas maksud.'],
]));
c.push(spacer());
c.push(H3('3. Simbol *Sequence Diagram*'));
c.push(P('Ikon *boundary*, *control*, dan *entity* merupakan stereotip analisis yang lazim dipakai bersama UML (berasal dari metode Jacobson dan RUP) untuk membedakan peran setiap objek dalam interaksi.'));
c.push(tableCaption('Simbol *Sequence Diagram*'));
c.push(symbolTable([
  ['s_actor', '*Actor* (aktor)', 'Pengguna di luar sistem yang memulai interaksi.'],
  ['s_boundary', '*Boundary*', 'Objek antarmuka yang berhadapan langsung dengan aktor, yaitu halaman (*view*) Vue.'],
  ['s_control', '*Control*', 'Objek yang mengatur logika dan alur: *store frontend*, *controller*, dan *service* Laravel.'],
  ['s_entity', '*Entity*', 'Objek data yang disimpan, yaitu model Eloquent.'],
  ['s_db', '*Database* (basis data)', 'Penyimpanan data persisten (PostgreSQL).'],
  ['s_lifeline', '*Lifeline* (garis hidup)', 'Kotak nama objek dengan garis putus-putus vertikal yang menunjukkan keberadaan objek selama interaksi. Penulisan `:Kelas` berarti objek tanpa nama dari kelas tersebut.'],
  ['s_activation', '*Activation* (aktivasi)', 'Batang sempit pada *lifeline* yang menunjukkan rentang waktu objek sedang menjalankan proses.'],
  ['s_sync', '*Synchronous message* (pesan sinkron)', 'Pemanggilan operasi; pengirim menunggu sampai proses selesai.'],
  ['s_return', '*Reply message* (pesan balasan)', 'Nilai atau respons yang dikembalikan kepada pemanggil.'],
  ['s_self', '*Self message* (pesan ke diri sendiri)', 'Objek menjalankan operasinya sendiri, misalnya validasi.'],
  ['s_create', '*Create message* (pesan pembuatan)', 'Membuat objek baru; *lifeline* objek tersebut dimulai pada titik ini.'],
  ['s_fragment', '*Combined fragment* (fragmen gabungan)', 'Kotak berlabel operator: alt (pilihan alternatif berdasarkan kondisi), opt (dijalankan hanya jika kondisi terpenuhi), dan loop (diulang untuk setiap elemen).'],
]));

// B. Activity
c.push(H2('B. *Activity Diagram*', true));
c.push(P('*Activity diagram* menggambarkan alur kerja fitur utama Ruang Mode. Partisi kiri berisi aksi aktor, sedangkan partisi Sistem berisi aksi yang dijalankan aplikasi, yaitu *frontend* Vue dan *REST API* Laravel dengan prefiks `/api/v1`.'));

c.push(H3('1. Registrasi Pelanggan'));
c.push(P('Pengunjung membuka halaman Daftar lalu mengisi nama, email, telepon, alamat, dan *password*; telepon dan alamat boleh dikosongkan. Sistem memvalidasi data dan memastikan email belum terdaftar. Jika tidak valid, sistem menampilkan pesan validasi dan alur kembali ke konektor A, yaitu langkah pengisian formulir. Jika valid, sistem menyimpan akun dengan peran pelanggan, menerbitkan *token* akses, menyimpannya di *browser*, lalu menampilkan Beranda dalam keadaan *login*.'));
c.push(...figure('ad1_register', '*Activity Diagram* Registrasi Pelanggan', 17.6));

c.push(H3('2. *Login*'));
c.push(P('Pengguna, baik pelanggan maupun admin, mengisi email dan *password*. Sistem mencocokkan email dan *hash password*. Jika tidak cocok, sistem menampilkan pesan "Email atau password salah." dan alur kembali ke konektor A. Jika cocok, sistem menerbitkan *token* akses lalu memilih halaman tujuan menurut peran: admin diarahkan ke Dashboard Admin, pelanggan ke Beranda toko. *Endpoint* autentikasi dibatasi jumlah percobaannya (*rate limit*) untuk mencegah tebakan *password* berulang.'));
c.push(...figure('ad2_login', '*Activity Diagram Login*', 17.6));

c.push(H3('3. Belanja dan Keranjang'));
c.push(P('Keranjang disimpan di *browser* (*localStorage*), sehingga pelanggan dapat memilih produk sebelum *login*. Setiap kali isi keranjang dibuka atau diubah, sistem memanggil *endpoint* `POST /cart/quote` untuk menghitung ulang harga, stok, dan ongkos kirim di *server*; harga yang tersimpan di *browser* tidak dipakai. Item yang tidak valid, misalnya stok tidak cukup atau varian tidak tersedia, diberi pesan kesalahan dan tombol *checkout* dinonaktifkan sampai pelanggan memperbaikinya (kembali ke konektor A). Halaman *Checkout* hanya dapat dibuka oleh pelanggan yang sudah *login*; pengunjung yang belum *login* diarahkan ke halaman Masuk terlebih dahulu.'));
c.push(...figure('ad3_cart', '*Activity Diagram* Belanja dan Keranjang'));

c.push(H3('4. *Checkout* Pesanan'));
c.push(P('Pelanggan mengisi alamat pengiriman, catatan, dan metode pembayaran, lalu menekan "Buat pesanan". Dalam satu transaksi basis data, sistem mengunci baris produk dan memvalidasi ulang stok serta varian. Jika ada item yang tidak dapat dipesan, sistem mengembalikan kesalahan per item (HTTP 422) dan pesanan tidak dibuat. Jika semua item valid, sistem menyimpan pesanan beserta itemnya dan mengurangi stok. Pembayaran Transfer Bank dan E-Wallet disimulasikan langsung lunas: status pesanan "Diproses", status pembayaran "Sudah Bayar", dan nomor referensi berawalan VA- atau TRX-. Pesanan COD berstatus "Menunggu" dan "Belum Bayar". Setelah itu keranjang dikosongkan dan detail pesanan ditampilkan.'));
c.push(...figure('ad4_checkout', '*Activity Diagram Checkout* Pesanan'));

c.push(H3('5. Pengelolaan Status Pesanan oleh Admin'));
c.push(P('Admin membuka detail pesanan dan memilih status berikutnya. Sistem mengunci baris pesanan lalu memeriksa aturan transisi: Menunggu menjadi Diproses atau Dibatalkan, Diproses menjadi Dikirim atau Dibatalkan, dan Dikirim menjadi Selesai. Transisi di luar aturan ditolak dengan HTTP 409. Pembatalan mengembalikan stok setiap item. Pesanan yang ditandai Selesai sementara belum lunas otomatis ditandai "Sudah Bayar" bila metodenya COD, karena pembayaran diterima saat barang sampai. Untuk metode lain, perubahan ditolak sampai pembayaran dikonfirmasi.'));
c.push(...figure('ad5_order_status', '*Activity Diagram* Pengelolaan Status Pesanan'));

c.push(H3('6. Pengelolaan Produk oleh Admin'));
c.push(P('Admin dapat menambah, mengubah, atau menghapus produk. Saat menambah atau mengubah, sistem memvalidasi data, antara lain SKU harus unik, harga diskon harus lebih kecil dari harga normal, dan gambar berformat JPEG, PNG, atau WebP dengan ukuran maksimal 2 MB. Data yang tidak valid dikembalikan ke formulir melalui konektor A. Produk yang pernah dipesan tidak dapat dihapus (HTTP 409) agar riwayat pesanan tetap utuh; sistem menyarankan admin untuk menonaktifkannya.'));
c.push(...figure('ad6_product', '*Activity Diagram* Pengelolaan Produk'));

c.push(H3('7. Laporan Penjualan'));
c.push(P('Admin memilih periode laporan: Hari Ini, Bulan Ini, atau Tahun Ini. Sistem hanya menghitung pesanan dengan status pembayaran "Sudah Bayar" dalam periode tersebut. Tiga perhitungan digambar dengan *fork* dan *join* karena tidak saling bergantung: pendapatan dan jumlah pesanan, produk dan kategori terlaris, serta produk dengan stok menipis. Laporan dapat diekspor menjadi berkas Excel (.xlsx).'));
c.push(...figure('ad7_report', '*Activity Diagram* Laporan Penjualan'));

// C. Class
c.push(H2('C. *Class Diagram*', true));
c.push(P('*Class diagram* dibagi menjadi empat bagian agar tetap terbaca: model domain, enumerasi, layanan pesanan, dan layanan laporan. Atribut mengikuti kolom basis data; nilai uang disimpan sebagai bilangan bulat dalam rupiah tanpa sen.'));

c.push(H3('1. Model Domain'));
c.push(P('Model domain terdiri atas lima kelas model Eloquent. OrderItem menyimpan salinan nama produk, harga, ukuran, dan warna pada saat pemesanan, sehingga riwayat pesanan tidak berubah meskipun data produk diubah kemudian. Hubungan antarkelas dirangkum pada tabel setelah gambar.'));
c.push(...figure('cd1_domain', '*Class Diagram* Model Domain'));
c.push(tableCaption('Relasi dan Multiplisitas Model Domain'));
c.push(plainTable([1350, 1500, 1350, 1500, 3370], ['Kelas', 'Relasi', 'Kelas', 'Multiplisitas', 'Arti'], [
  ['User', 'Asosiasi', 'Order', '1 : 0..*', 'Seorang pengguna dapat memiliki nol atau lebih pesanan; setiap pesanan dimiliki satu pengguna.'],
  ['Order', 'Komposisi', 'OrderItem', '1 : 1..*', 'Pesanan berisi minimal satu item. Item ikut terhapus ketika pesanannya dihapus (*cascade*).'],
  ['OrderItem', 'Asosiasi', 'Product', '0..* : 1', 'Setiap item merujuk satu produk. Produk yang sudah dipesan tidak dapat dihapus (*restrict*).'],
  ['Category', 'Asosiasi', 'Product', '1 : 0..*', 'Setiap produk termasuk satu kategori. Kategori yang masih berisi produk tidak dapat dihapus.'],
]));
c.push(spacer());

c.push(H3('2. Enumerasi'));
c.push(P('Status dan pilihan bernilai tetap disimpan sebagai enumerasi PHP. Operasi `canTransitionTo()` pada OrderStatus dan PaymentStatus menjadi dasar aturan transisi status pesanan dan status pembayaran. Operasi `isOnline()` pada PaymentMethod membedakan Transfer Bank dan E-Wallet dari COD, sedangkan `range()` pada ReportPeriod menghasilkan tanggal awal dan akhir periode laporan.'));
c.push(...figure('cd2_enum', '*Class Diagram* Enumerasi'));

c.push(H3('3. Layanan Pesanan'));
c.push(P('Aturan bisnis pesanan dipusatkan di kelas OrderService. CartController dan OrderController milik pelanggan memakai layanan ini secara langsung (dependensi «use»), sedangkan OrderController milik admin menyimpannya sebagai atribut (asosiasi berarah). Ketiga *controller* hanya menerima dan memvalidasi *request*, lalu meneruskannya ke OrderService. Pelanggaran aturan bisnis dilempar sebagai BusinessRuleViolation dan diubah menjadi respons HTTP 409.'));
c.push(...figure('cd3_order_service', '*Class Diagram* Layanan Pesanan'));

c.push(H3('4. Layanan Laporan'));
c.push(P('ReportController membuat objek SalesReport untuk periode yang dipilih. Untuk ekspor, ReportController membuat SalesReportSpreadsheet yang membaca data dari SalesReport. DashboardController memakai operasi statis `lowStockProducts()` untuk menampilkan produk dengan stok menipis di Dashboard Admin.'));
c.push(...figure('cd4_report', '*Class Diagram* Layanan Laporan'));

// D. Sequence
c.push(H2('D. *Sequence Diagram*', true));
c.push(P('*Sequence diagram* menggambarkan urutan pesan antarobjek untuk empat skenario utama. Objek dikelompokkan menurut pola *boundary–control–entity*: halaman Vue sebagai *boundary*, *store frontend* serta *controller* dan *service* Laravel sebagai *control*, dan model Eloquent sebagai *entity*. Setiap pesan diberi nomor urut. Seluruh *endpoint* berada di bawah prefiks `/api/v1`.'));
c.push(P('*Endpoint* admin dan akun pelanggan juga dilindungi *middleware* `auth:sanctum` dan pemeriksaan peran. *Request* tanpa *token* yang sah ditolak dengan HTTP 401, dan *request* dari peran yang tidak sesuai ditolak dengan HTTP 403. Pemeriksaan ini tidak digambar agar diagram tetap ringkas.'));

c.push(H3('1. *Login*'));
c.push(P('LoginView meneruskan email dan *password* ke AuthStore, yang mengirim `POST /auth/login` ke AuthController. AuthController mencari User berdasarkan email lalu memeriksa *hash password*. Fragmen alt memisahkan dua kemungkinan: kredensial salah menghasilkan HTTP 422 dan pesan kesalahan, sedangkan kredensial benar menghasilkan *token* yang disimpan AuthStore di *browser* sebelum pengguna diarahkan ke halaman sesuai perannya.'));
c.push(...figure('sd1_login', '*Sequence Diagram Login*'));

c.push(H3('2. *Checkout* Pesanan'));
c.push(P('CheckoutView mengirim `POST /account/orders`. Setelah validasi, OrderController memanggil `checkout()` pada OrderService. Layanan ini membuka transaksi, mengunci baris produk (FOR UPDATE), dan menghitung ulang keranjang. Jika ada item yang tidak valid, transaksi dibatalkan (*rollback*) dan pelanggan menerima kesalahan per item (HTTP 422). Jika semua valid, OrderService membuat Order, lalu dalam loop menambahkan setiap item pesanan dan mengurangi stok produk, kemudian menyimpan transaksi (*commit*). CheckoutView menerima HTTP 201, mengosongkan keranjang, dan menampilkan detail pesanan.'));
c.push(...figure('sd2_checkout', '*Sequence Diagram Checkout* Pesanan'));

c.push(H3('3. Perubahan Status Pesanan'));
c.push(P('Admin memilih status baru pada OrderDetailView, yang mengirim `PATCH /admin/orders/{id}/status`. OrderService mengunci pesanan lalu memeriksa aturan transisi. Transisi yang melanggar aturan menghasilkan BusinessRuleViolation dan HTTP 409. Jika sesuai aturan, fragmen opt pertama mengembalikan stok setiap item saat pesanan dibatalkan, dan fragmen opt kedua menandai pesanan COD sebagai lunas saat diselesaikan. Status baru kemudian disimpan dan dikembalikan dengan HTTP 200.'));
c.push(...figure('sd3_order_status', '*Sequence Diagram* Perubahan Status Pesanan'));

c.push(H3('4. Laporan Penjualan'));
c.push(P('ReportView mengirim `GET /admin/reports` beserta periode yang dipilih. ReportController membuat objek `r :SalesReport` (pesan «create») lalu meminta ringkasan, produk dan kategori terlaris, daftar pesanan, serta produk stok menipis. SalesReport mengambil datanya dari basis data. Fragmen opt menggambarkan ekspor: ReportController membuat SalesReportSpreadsheet, yang membaca data laporan dan mengirim berkas .xlsx untuk diunduh admin.'));
c.push(...figure('sd4_report', '*Sequence Diagram* Laporan Penjualan'));

// ---------- dokumen ----------
const doc = new Document({
  creator: 'Ruang Mode', title: 'Pemodelan Sistem Ruang Mode dengan UML',
  styles: {
    default: { document: { run: { font: FONT, size: 24 } } },
    paragraphStyles: [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: 28, bold: true, color: '000000' },
        paragraph: { alignment: AlignmentType.CENTER, spacing: { before: 0, after: 360, line: 360 }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: 24, bold: true, color: '000000' },
        paragraph: { spacing: { before: 240, after: 120, line: 360 }, keepNext: true, outlineLevel: 1 } },
      { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: 24, bold: true, color: '000000' },
        paragraph: { spacing: { before: 240, after: 120, line: 360 }, keepNext: true, outlineLevel: 2 } },
      { id: 'Body', name: 'Body Text', basedOn: 'Normal', quickFormat: true,
        run: { font: FONT, size: 24 },
        paragraph: { alignment: AlignmentType.JUSTIFIED, indent: { firstLine: 720 }, keepLines: true, spacing: { before: 0, after: 120, line: 360 } } },
      { id: 'Caption', name: 'caption', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: 24, italics: false, color: '000000' },
        paragraph: { alignment: AlignmentType.CENTER, spacing: { before: 60, after: 240, line: 240 } } },
      { id: 'Cell', name: 'Table Text', basedOn: 'Normal',
        run: { font: FONT, size: 22 },
        paragraph: { spacing: { before: 0, after: 0, line: 240 } } },
    ],
  },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1417, bottom: 1417, left: 1417, right: 1417, header: 709, footer: 709 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT] })] })] }) },
    children: c,
  }],
});
const JSZip = require('jszip');
Packer.toBuffer(doc).then(async (b) => {
  const zip = await JSZip.loadAsync(b);
  let xml = await zip.file('word/document.xml').async('string');
  const n = {};
  xml = xml.replace(/<w:fldChar w:fldCharType="begin" w:dirty="true"\/><w:instrText xml:space="preserve">SEQ (\w+)<\/w:instrText><w:fldChar w:fldCharType="separate"\/><w:fldChar w:fldCharType="end"\/><\/w:r>/g,
    (m, id) => { n[id] = (n[id] || 0) + 1;
      return `<w:fldChar w:fldCharType="begin"/><w:instrText xml:space="preserve"> SEQ ${id} \\* ARABIC </w:instrText><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>${n[id]}</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>`; });
  zip.file('word/document.xml', xml);
  const out = await zip.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' });
  fs.writeFileSync(OUT, out); console.log('ok', OUT, out.length, n);
});
