# Cara Membuka Class Diagram di draw.io

File diagram: `docs/Class-Diagram-Toko-Online.drawio`

## Opsi 1 — draw.io Online (paling mudah)

1. Buka **https://app.diagrams.net/** di browser.
2. Jika muncul halaman awal, pilih **Device** (atau klik **Create New Diagram** terlebih dahulu).
3. Klik menu **File → Open From → Device**.
4. Pilih file `Class-Diagram-Toko-Online.drawio` dari folder `docs`.
5. Klik **Open**.
6. Jika browser meminta izin akses file, klik **Allow**.
7. Diagram akan terbuka dan siap diedit.

Alternatif: **drag & drop** file `.drawio` langsung ke area canvas draw.io.

## Opsi 2 — VS Code

1. Install ekstensi **Draw.io Integration** (oleh Henning Dieterichs) di VS Code.
2. Buka folder proyek ini di VS Code.
3. Klik file `docs/Class-Diagram-Toko-Online.drawio`.
4. Diagram langsung tampil dan bisa diedit di dalam VS Code.

## Opsi 3 — draw.io Desktop

1. Install draw.io Desktop dari https://github.com/jgraph/drawio-desktop/releases
2. Buka aplikasi, lalu **File → Open**.
3. Pilih file `docs/Class-Diagram-Toko-Online.drawio`.

## Cara Export untuk Laporan

- **File → Export as → PNG** — untuk ditempel ke Word/PowerPoint.
- **File → Export as → SVG** — kualitas terbaik, tetap tajam saat diperbesar.
- **File → Export as → PDF** — untuk lampiran laporan.
- Di Word: **Insert → Pictures** lalu pilih hasil export.

## Isi Diagram

- **Package Models**: `User`, `Category`, `Product`, `Order`, `OrderItem`, dan `Customer` (legacy).
- **Relasi utama**:
  - `User 1 — 0..* Order`
  - `Category 1 — 0..* Product`
  - `Order 1 — 1..* OrderItem`
  - `Product 1 — 0..* OrderItem`
- **Package Controllers**: `Controller` (abstract) + 9 controller aplikasi.
- **Package Middleware**: `AdminMiddleware` dan `CustomerMiddleware`.
- Legenda notasi dan catatan ada di sisi kanan diagram.

## Catatan

- `Customer` adalah model **legacy** yang tidak dipakai controller. Data pelanggan sebenarnya disimpan di tabel `users` dengan `role = 'customer'`. Box `Customer` beserta catatannya boleh dihapus jika ingin diagram lebih ringkas.
- Garis dependency `Controller → Model` tidak digambar agar diagram tidak penuh garis silang. Semua controller memakai model melalui Eloquent; hal ini sudah dijelaskan di catatan dalam diagram.
- Untuk mengedit: klik box lalu drag untuk memindahkan, double-click untuk mengubah teks.
- Simpan kembali dengan **File → Save** (format `.drawio`).

## Troubleshooting

- **File terbuka sebagai teks XML?** Berarti file dibuka di text editor, bukan draw.io. Buka lewat draw.io seperti langkah di atas.
- **Diagram kosong?** Pastikan yang dipilih adalah file `.drawio` (bukan file lain), lalu coba **File → Open From → Device**.
- **Karakter `«` dan `»` tidak muncul?** Gunakan browser/draw.io versi terbaru; file sudah disimpan dalam UTF-8.
