# Prompt: Makalah Perancangan Sistem Ruang Mode (diagram UML dirombak total)

## 1. Tugas

Buat ulang **semua diagram** sistem Ruang Mode dan susun **makalah Word (.docx)** yang formatnya mengikuti
`PEMBUATAN SISTEM INFORMASI PEMESANAN MAKANAN BERBASIS WEBSITE DI WARKOP.pdf` (di folder utama repo).

Jenis diagram mengikuti lampiran `ruang-mode-diagrams.pdf`, tetapi **isi dan tata letaknya dirombak total**.
Garis relasi di lampiran itu bersilangan dan sulit dibaca, dan beberapa isinya tidak sesuai kode (lihat bagian 8).
Prioritas utama: diagram **mudah dibaca** oleh dosen saat dicetak.

## 2. Sumber kebenaran (wajib, untuk mencegah halusinasi)

1. Satu-satunya sumber isi diagram adalah **kode di repo ini**, yaitu commit `dd925ba`:
   - `backend/routes/api.php`
   - `backend/app/` (Models, Enums, Services, Http/Controllers/Api, Http/Requests, Http/Middleware)
   - `backend/database/migrations/`
   - `backend/bootstrap/app.php`
   - `frontend/src/router.js`, `frontend/src/views/`, `frontend/src/stores/`, `frontend/src/api/`
   - `compose.yaml`, `backend/composer.json`, `frontend/package.json`
2. Setiap langkah, pesan, atribut, relasi, status, dan kode HTTP yang digambar **harus bisa ditunjuk ke file dan baris kode**.
   Jika tidak ditemukan di kode, **jangan digambar**.
3. `ruang-mode-diagrams.pdf` dan `Diagram_UML_RuangMode.docx` hanya acuan **jenis diagram**, bukan sumber fakta.
   - Sumber PlantUML di `docs/uml-makalah/src/` sudah memakai notasi bagian 4 dan boleh dipakai sebagai titik awal.
   - Isinya tetap harus dicek ulang ke kode.
4. Data yang **tidak ada di kode jangan dikarang**. Tulis placeholder `[ISI: ...]` dan masukkan ke daftar pertanyaan, yaitu:
   - nama kelompok, anggota, NIM, kelas, dosen, universitas, tahun
   - profil atau tinjauan "perusahaan" Ruang Mode
   - estimasi hari dan biaya proyek
5. Lampirkan **tabel jejak**: diagram → elemen → file:baris sumbernya.

## 3. Diagram yang dibuat

Gunakan 9 jenis diagram sesuai lampiran. Setiap diagram masuk ke makalah dengan nomor gambar, keterangan, dan satu paragraf penjelasan.

| No | Diagram | Isi minimum |
|----|---------|-------------|
| 1 | Use Case | Aktor Tamu, Pelanggan, Admin; semua use case pada bagian 3.1 |
| 2 | Activity | **Satu diagram per flow** pada bagian 3.1 |
| 3 | Sequence | **Satu diagram per flow** pada bagian 3.1 |
| 4 | Class | Dipecah agar terbaca: model domain, enumerasi, layanan pesanan, layanan laporan, controller |
| 5 | ERD | Tabel dari `migrations/` beserta PK, FK, UK, dan kardinalitas (notasi Crow's Foot; ERD bukan diagram UML) |
| 6 | State Machine | Status pesanan dan status pembayaran |
| 7 | Component | Komponen frontend dan backend dengan notasi komponen UML |
| 8 | Deployment | Node, artefak, dan jalur komunikasi dengan notasi deployment UML |
| 9 | Package | Folder `frontend/src`, `backend/app`, dan `database/` |

### 3.1 Daftar flow per role (sudah dicek ke `routes/api.php` dan `router.js`)

**Tamu (belum login)**

| Kode | Flow | Sumber di kode |
|------|------|----------------|
| T1 | Melihat katalog: cari, filter, urutkan | `GET /products`, `GET /categories` |
| T2 | Melihat detail produk | `GET /products/{slug}` |
| T3 | Mengelola keranjang | Disimpan di localStorage; harga dihitung ulang lewat `POST /cart/quote` |
| T4 | Registrasi | `POST /auth/register` (throttle:auth) |

**Pelanggan**

| Kode | Flow | Sumber di kode |
|------|------|----------------|
| P1 | Login, lalu diarahkan menurut peran | `POST /auth/login`, guard di `router.js` |
| P2 | Logout | `POST /auth/logout` |
| P3 | Checkout | `POST /account/orders` |
| P4 | Melihat riwayat dan detail pesanan | `GET /account/orders`, `GET /account/orders/{id}` |
| P5 | Ubah profil | `PUT /account/profile` |
| P6 | Ubah password | `PUT /account/password` |

**Admin**

| Kode | Flow | Aturan dari kode |
|------|------|------------------|
| A1 | Login | — |
| A2 | Logout | — |
| A3 | Melihat dashboard | — |
| A4 | Kelola kategori | Hapus ditolak 409 jika kategori masih berisi produk |
| A5 | Kelola produk | Hapus ditolak 409 jika produk pernah dipesan; aturan upload gambar dan validasi harga |
| A6 | Kelola pelanggan | Hapus ditolak jika pelanggan punya riwayat pesanan |
| A7 | Membuat pesanan manual | `POST /admin/orders` |
| A8 | Mengubah status pesanan | `PATCH .../status`; aturan transisi di `OrderStatus` dan `OrderService` |
| A9 | Mengubah status pembayaran | `PATCH .../payment` |
| A10 | Menghapus pesanan | Hanya pesanan berstatus Dibatalkan |
| A11 | Melihat dan mengekspor laporan | `GET /admin/reports`, `GET /admin/reports/export` |

Catatan:
- Pelanggan **tidak** bisa membatalkan pesanan sendiri; route-nya tidak ada.
- Halaman Profil terbuka untuk semua pengguna yang login (`router.js`), tetapi tautannya hanya ada di `StoreLayout`.
  Cek dulu sebelum memasukkan profil ke flow Admin.

## 4. Aturan notasi (UML 2.5.1, OMG)

### Umum
- Hitam-putih, tanpa warna atau bayangan.
- Hanya simbol resmi UML. **Simbol yang bukan simbol UML dihapus**, bukan diganti bentuk lain.

### Activity diagram
- **Titik awal** berupa lingkaran hitam penuh. **Titik akhir** berupa lingkaran bermata (bullseye).
  Jangan memakai kotak lonjong "Mulai"/"Selesai" (itu simbol flowchart).
- **Aksi** berupa persegi panjang bersudut bulat.
- **Decision dan merge** berupa belah ketupat kosong:
  - Teks pertanyaan ditulis **di luar** belah ketupat, tidak di dalamnya.
  - Setiap cabang keluar diberi guard dalam kurung siku, misalnya `[ya]` / `[tidak]`.
  - Jangan memakai heksagon atau belah ketupat bertakik.
- **Fork/join** berupa batang hitam tebal.
- **Swimlane** satu per aktor ditambah satu lane "Sistem".
- **Perulangan kembali ke langkah sebelumnya** memakai konektor berlabel huruf (Ⓐ), bukan panah balik panjang yang menyeberangi diagram.

### Sequence diagram
- Aktor, lalu lifeline `«boundary»` (view Vue), `«control»` (store, controller, service), `«entity»` (model), dan database.
- Ada activation bar.
- Pesan sinkron memakai panah kepala penuh. Balasan memakai garis putus-putus dengan kepala terbuka.
- Fragmen `alt`/`opt`/`loop` diberi guard. Pesan diberi nomor urut.

### Class diagram
- Kotak 3 bagian, visibilitas `+`/`-`, tipe data, dan multiplisitas **di kedua ujung** asosiasi.
- Order–OrderItem memakai komposisi.
- Dependensi memakai garis putus-putus dengan stereotip `«use»`/`«create»`.

### Use case diagram
- Asosiasi aktor–use case berupa **garis polos tanpa panah**.
- `«include»`/`«extend»` berupa garis putus-putus dengan arah yang benar.
- Ada batas sistem.

### State machine diagram
- State berupa kotak bersudut bulat.
- Transisi ditulis `event [guard] / aksi`.
- Ada titik awal dan titik akhir.

### Component diagram dan deployment diagram
- Component diagram memakai notasi komponen UML (ikon komponen, interface provided/required).
- Deployment diagram memakai node 3D, `«artifact»`, dan jalur komunikasi.
- **Jangan memakai notasi C4** (`«container»`).

## 5. Aturan keterbacaan (prioritas utama)

- **Tidak ada garis yang bersilangan.** Jika tidak bisa dihindari, pecah diagram menjadi beberapa gambar.
- Garis lurus atau siku. Arah alur atas→bawah atau kiri→kanan, konsisten.
- Label tidak menimpa garis, panah, atau simbol lain.
- Batas ukuran:
  - Huruf minimal **8 pt saat dicetak** pada lebar 16 cm (A4, margin 2,5 cm).
  - Sequence diagram maksimal 6–7 lifeline.
  - Activity diagram maksimal sekitar 15 aksi per gambar.
- Nama langkah memakai bahasa Indonesia yang konsisten dan sama dengan label tombol atau halaman di aplikasi.
- Alat yang dipakai: PlantUML. Setelah render, **lihat setiap gambar** dan perbaiki dulu sebelum dimasukkan ke Word.

## 6. Format makalah (mengikuti PDF Warkop)

Struktur PDF Warkop (14 halaman, A4, Times New Roman):

1. **Sampul**
   - Judul kapital tebal, logo kampus, "Disusun Oleh : Kelompok … (Kelas …)".
   - Daftar nama dan NIM.
   - Fakultas, program studi, universitas, kota, dan tahun.
2. **KATA PENGANTAR**, ditutup dengan kota, tanggal, dan "Penulis". Nomor halaman romawi.
3. **DAFTAR ISI** dengan dot leader.
4. **BAB I : PROJECT CHARTER** (judul bab di dalam bingkai banner)
   - 1.1. Latar Belakang
   - 1.2. Deskripsi Produk, berisi tabel 2 kolom "Elemen | Deskripsi" dengan header berwarna dan isi berbutir:
     Nama Produk, Tujuan Pengembangan, Fungsi Utama, Target Pengguna, Manfaat Produk, Fitur Utama,
     Teknologi yang Digunakan, Keunggulan Produk, Keterbatasan, Masa Depan Pengembangan.
   - 1.3. Keuntungan Yang Diharapkan, berupa daftar bernomor dengan subjudul tebal.
   - 1.4. Perencanaan Aktivitas Secara Global, berupa daftar aktivitas dan tabel
     "Nomor | Deskripsi Aktivitas | Jumlah Hari | Estimasi Biaya" dengan baris TOTAL.
5. **BAB II : PROJECT REPORT**
   - 2.1. Analisa Sistem Berjalan
     - 2.1.1. Tinjauan Perusahaan
   - 2.2. Analisa Kebutuhan Sistem
     - 2.2.1. Analisa Kebutuhan
     - 2.2.2. Use Case Diagram

PDF Warkop **berhenti di 2.2.2**. Usulan penempatan diagram lain: lanjutkan sebagai 2.2.3 dan seterusnya
(Activity, Sequence, Class, ERD, State Machine, Component, Deployment, Package).
**Konfirmasi dulu ke saya** sebelum menulis.

Aturan isi:
- Isi BAB I dan BAB II menggambarkan Ruang Mode.
- Teknologi yang ditulis harus sesuai `composer.json`, `package.json`, dan `compose.yaml`:
  Vue 3, Laravel 13, PHP ^8.3, PostgreSQL 16, Sanctum.
- Margin, spasi, dan ukuran huruf **diukur dari PDF Warkop**, jangan ditebak. Laporkan nilai yang dipakai.

## 7. Output

1. `Makalah_PSI_RuangMode.docx` di folder utama repo. Jangan menimpa file yang sudah ada.
2. Sumber PlantUML dan PNG setiap diagram di `docs/uml-makalah/`.
3. Tabel jejak (bagian 2.5) dan daftar asumsi.
4. Daftar pertanyaan untuk saya, berisi semua placeholder `[ISI: ...]`.
5. QA sebelum selesai:
   - Render .docx ke PDF dan lihat setiap halaman.
   - Cek ulang aturan bagian 4 dan 5 per diagram.
   - Laporkan hasilnya apa adanya.

## 8. Kesalahan pada `ruang-mode-diagrams.pdf` yang wajib diperbaiki (contoh hasil cek ke kode)

- **Use case**: garis aktor–use case memakai kepala panah. Yang benar garis polos.
- **Activity checkout**:
  - Memakai kotak "Mulai"/"Selesai" dan teks di dalam belah ketupat.
  - "Kunci baris produk" digambar setelah validasi stok. Di kode, penguncian (`quote(lockProducts: true)`) terjadi **sebelum** stok dicek.
- **State machine**: transisi "pelanggan batal". Di kode tidak ada fitur pelanggan membatalkan pesanan.
- **Deployment dan component**: memakai notasi C4 `«container»`, bukan UML. Deployment menulis "PHP 8.3-8.5", sedangkan `composer.json` menulis `^8.3`.
- **Class diagram**: banyak garis relasi yang bersilangan dan multiplisitas tidak lengkap.
