# Makalah_PSI_RuangMode.docx: asumsi dan pertanyaan

Sumber kebenaran: kode pada commit `dd925ba`. Isian bertanda `[ISI: ...]` disorot kuning di dokumen.

## Pertanyaan (data yang tidak ada di kode)

| No | Bagian di makalah | Isian | Yang dibutuhkan |
|----|-------------------|-------|-----------------|
| 1 | Sampul | `[ISI: nomor]`, `[ISI: kelas]` | Nomor kelompok dan kode kelas |
| 2 | Sampul | `[ISI: Nama anggota 1–4]`, `[ISI: NIM 1–4]` | Nama dan NIM setiap anggota. Ada 4 baris; tambah atau kurangi sesuai jumlah anggota |
| 3 | Sampul | `[ISI: fakultas]`, `[ISI: program studi]`, `[ISI: UNIVERSITAS]`, `[ISI: KOTA]`, `[ISI: TAHUN]` | Baris fakultas di bagian bawah sampul. Logo yang dipakai adalah `docs/logo-ubsi.png` |
| 4 | Sampul (judul) | — | Apakah judul "Perancangan Sistem Informasi Penjualan Fashion Berbasis Website pada Ruang Mode" sudah sesuai? (lihat Asumsi 1) |
| 5 | Kata Pengantar | `[ISI: nama mata kuliah]` (2×) | Nama mata kuliah makalah ini |
| 6 | Kata Pengantar | `[ISI: nama dan gelar Rektor]`, `[ISI: nama universitas]` | Ucapan terima kasih butir 1 |
| 7 | Kata Pengantar | `[ISI: nama dan gelar Kepala Program Studi]`, `[ISI: program studi]` | Ucapan terima kasih butir 2 |
| 8 | Kata Pengantar | `[ISI: nama dan gelar dosen pengampu]` | Ucapan terima kasih butir 3 |
| 9 | Kata Pengantar | `[ISI: Kota]`, `[ISI: tanggal bulan tahun]` | Tempat dan tanggal penulisan |
| 10 | 1.1 Latar Belakang | `[ISI: latar belakang objek/usaha ...]` | Apakah Ruang Mode adalah usaha nyata? Jika ya, jelaskan latar belakangnya. Jika tidak, hapus paragraf ini |
| 11 | 1.2 Deskripsi Produk, baris Masa Depan Pengembangan | `[ISI: rencana pengembangan lain dari kelompok]` | Rencana tambahan. Tiga butir lain adalah usulan penulis (lihat Asumsi 4) |
| 12 | 1.4 tabel aktivitas | `[ISI: hari]` ×7, `[ISI: Rp]` ×7 | Jumlah hari dan estimasi biaya untuk 6 aktivitas, ditambah baris TOTAL |
| 13 | 2.1.1 Profil Perusahaan | `[ISI: profil Ruang Mode ...]` | Sejarah, lokasi, bidang usaha, dan struktur organisasi |
| 14 | 2.1.1 Proses Bisnis yang Berjalan | `[ISI: cara usaha menjual produk ...]` | Proses penjualan sebelum sistem dibuat dan masalah yang ditemui |

## Asumsi

1. **Judul makalah** dibentuk dari README ("Ruang Mode — Toko Online Fashion") mengikuti pola judul Warkop.
2. **Ruang Mode** di makalah diperlakukan sebagai nama aplikasi. Kode tidak menyebut adanya usaha nyata.
3. **Enam aktivitas di 1.4** (Analisis kebutuhan, Perancangan basis data, Pengembangan backend, Pengembangan frontend, Pengujian, Dokumentasi) adalah tahapan umum. Tahapan ini disimpulkan dari isi repositori (migrasi, backend, frontend, `tests/Feature`, README), tidak tercatat sebagai rencana proyek.
4. **"Masa Depan Pengembangan"** berisi usulan yang diturunkan dari keterbatasan di kode: pembayaran simulasi, ongkir tetap, tidak ada pembatalan oleh pelanggan, tidak ada lupa password. Isinya usulan, bukan fakta kode.
5. **Kalimat umum di 1.1** (paragraf pertama) tentang perdagangan fashion daring tidak memuat angka atau klaim faktual. Hapus jika tidak diinginkan.
6. **Penempatan diagram** mengikuti pilihan "semua di BAB II":
   - 2.2.2 Use Case
   - 2.2.3 Activity
   - 2.2.4 Sequence
   - 2.2.5 Class
   - 2.2.6 ERD
   - 2.2.7 State Machine
   - 2.2.8 Component
   - 2.2.9 Deployment
   - 2.2.10 Package
   - Tabel Jejak di LAMPIRAN
7. **DAFTAR ISI** ditulis manual dengan dot leader (tingkat 1–3, seperti Warkop). Nomor halaman diambil dari render LibreOffice. Word dapat memindahkan beberapa halaman; periksa lagi setelah dibuka di Word.
8. **Penomoran gambar** memakai format "Gambar 2.N". Warkop tidak memberi keterangan pada gambar use case-nya.
9. **Ukuran gambar**: lebar maksimal 15,9 cm dan tinggi maksimal 23,3 cm. Huruf terkecil setiap diagram dijaga ≥ 8 pt cetak. Tiga belas gambar diperkecil 2–15% agar penjelasannya muat di halaman yang sama; huruf terkecilnya tetap ≥ 8 pt (diperiksa skrip).

## Catatan penyederhanaan diagram (juga ditulis di makalah)

- Alur panjang dipecah menjadi dua gambar. Activity: T3, A4, A5, A6. Sequence: T3, P3, A4, A5, A6, A7, A8.
- Respons 422/429 dari Form Request/middleware digambar pada lifeline controller.
- Pada beberapa sequence diagram, lifeline PostgreSQL tidak digambar; akses basis data diwakili objek model.
- Generalisasi controller ke kelas abstrak `Controller` (kosong) tidak digambar.
- Package diagram backend hanya memuat ketergantungan utama.
- Deployment diagram hanya untuk lingkungan pengembangan. README tidak merinci lingkungan produksi.
