import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

OUT = Path(__file__).resolve().parent / "diagrams"
OUT.mkdir(exist_ok=True)
JAR = Path.home() / "AppData" / "Local" / "Temp" / "plantuml.jar"

COMMON = """
skinparam backgroundColor #FFFFFF
skinparam shadowing false
skinparam defaultFontName "Arial"
skinparam defaultFontSize 12
skinparam ArrowColor #374151
skinparam ArrowThickness 1.1
skinparam Nodesep 28
skinparam Ranksep 32
skinparam Padding 4
"""

DIAGRAMS = {}

DIAGRAMS["usecase-overall"] = COMMON + """
left to right direction
skinparam packageStyle rectangle
skinparam usecase {
  BackgroundColor #FCE7F3
  BorderColor #DB2777
  FontColor #111827
  BorderThickness 1.1
}
skinparam actor {
  BackgroundColor #FFFFFF
  BorderColor #374151
}
actor "Pelanggan" as C
actor "Admin" as A

rectangle "Sistem Informasi E-Commerce Ruang Mode" {
  usecase "Registrasi akun" as UC01
  usecase "Login / Logout" as UC02
  usecase "Melihat katalog\\ndan mencari produk" as UC03
  usecase "Mengelola\\nkeranjang" as UC04
  usecase "Melakukan\\ncheckout" as UC05
  usecase "Melihat riwayat\\ndan detail pesanan" as UC06
  usecase "Mengelola profil\\ndan password" as UC07
  usecase "Mengelola\\ndashboard" as UC08
  usecase "Mengelola\\nkategori" as UC09
  usecase "Mengelola\\nproduk" as UC10
  usecase "Mengelola\\npelanggan" as UC11
  usecase "Mengelola\\npesanan" as UC12
  usecase "Melihat laporan\\ndan ekspor Excel" as UC13
}

C --> UC01
C --> UC02
C --> UC03
C --> UC04
C --> UC05
C --> UC06
C --> UC07
A --> UC02
A --> UC08
A --> UC09
A --> UC10
A --> UC11
A --> UC12
A --> UC13

UC05 ..> UC02 : <<include>>
UC06 ..> UC02 : <<include>>
UC07 ..> UC02 : <<include>>
UC12 ..> UC02 : <<include>>
UC13 ..> UC02 : <<include>>
note bottom of UC02
  Seluruh use case pelanggan dan admin,
  kecuali registrasi, memerlukan login.
end note
"""

DIAGRAMS["usecase-customer"] = COMMON + """
left to right direction
skinparam usecase {
  BackgroundColor #FCE7F3
  BorderColor #DB2777
  FontColor #111827
}
actor "Pelanggan" as C

rectangle "Modul Pelanggan" {
  usecase "Registrasi" as C01
  usecase "Login" as C02
  usecase "Melihat katalog" as C03
  usecase "Mencari / filter\\nproduk" as C04
  usecase "Melihat detail\\nproduk" as C05
  usecase "Menambah ke\\nkeranjang" as C06
  usecase "Mengubah /\\nmenghapus item" as C07
  usecase "Checkout" as C08
  usecase "Memilih metode\\npembayaran" as C09
  usecase "Melihat riwayat\\npesanan" as C10
  usecase "Melihat detail\\npesanan" as C11
  usecase "Mengubah profil" as C12
  usecase "Mengganti password" as C13
  usecase "Logout" as C14
}

C --> C01
C --> C02
C --> C03
C --> C04
C --> C05
C --> C06
C --> C07
C --> C08
C --> C10
C --> C12
C --> C13
C --> C14

C04 ..> C03 : <<extend>>
C05 ..> C03 : <<include>>
C06 ..> C05 : <<include>>
C07 ..> C06 : <<extend>>
C08 ..> C06 : <<include>>
C08 ..> C09 : <<include>>
C11 ..> C10 : <<include>>
C08 ..> C02 : <<include>>
C10 ..> C02 : <<include>>
C12 ..> C02 : <<include>>
C13 ..> C02 : <<include>>
"""

DIAGRAMS["usecase-admin"] = COMMON + """
left to right direction
skinparam usecase {
  BackgroundColor #DBEAFE
  BorderColor #2563EB
  FontColor #111827
}
actor "Admin" as A

rectangle "Modul Admin" {
  usecase "Login" as A01
  usecase "Melihat dashboard" as A02
  usecase "Mengelola kategori" as A03
  usecase "Mengelola produk" as A04
  usecase "Mengelola pelanggan" as A05
  usecase "Melihat daftar\\npesanan" as A06
  usecase "Membuat pesanan\\nmanual" as A07
  usecase "Memperbarui status\\npesanan" as A08
  usecase "Memperbarui status\\npembayaran" as A09
  usecase "Menghapus pesanan" as A10
  usecase "Melihat laporan\\npenjualan" as A11
  usecase "Mengekspor laporan\\nke Excel" as A12
  usecase "Logout" as A13
}

A --> A01
A --> A02
A --> A03
A --> A04
A --> A05
A --> A06
A --> A07
A --> A11
A --> A12
A --> A13

A07 ..> A06 : <<extend>>
A08 ..> A06 : <<include>>
A09 ..> A06 : <<include>>
A10 ..> A06 : <<extend>>
A12 ..> A11 : <<extend>>
A02 ..> A01 : <<include>>
A03 ..> A01 : <<include>>
A04 ..> A01 : <<include>>
A05 ..> A01 : <<include>>
A06 ..> A01 : <<include>>
A11 ..> A01 : <<include>>
"""

DIAGRAMS["activity-as-is"] = COMMON + """
skinparam swimlane {
  BorderColor #9CA3AF
  BackgroundColor #F9FAFB
  TitleFontColor #111827
  TitleBackgroundColor #E5E7EB
}
skinparam activity {
  BackgroundColor #FFFFFF
  BorderColor #6B7280
  FontColor #111827
  DiamondBackgroundColor #FEF3C7
  DiamondBorderColor #D97706
}
title Activity Diagram Proses Bisnis Berjalan (Model As-Is)

|Pelanggan|
start
:Melihat katalog produk\ndi media sosial / katalog;
:Memilih produk dan\nmenanyakan ketersediaan;
:Melakukan pemesanan\nmelalui chat / telepon;
:Melakukan transfer\npembayaran manual;

|Admin|
:Menerima pesanan\nmelalui chat / telepon;
:Cek stok dan harga\nsecara manual;
if (Stok tersedia?) then (Ya)
  :Mengirim informasi\nnomor rekening;
  :Memverifikasi bukti\ntransfer secara manual;
  :Mencatat pesanan di\nbuku / spreadsheet;
  :Menyiapkan dan\nmengirim barang;
else (Tidak)
  :Menginformasikan\nstok habis;
  stop
endif

|Pelanggan|
:Menerima barang;
:Memberikan konfirmasi\npenerimaan;

|Admin|
:Mengubah status catatan\nsecara manual;
:Menyusun laporan\npenjualan manual;
stop
"""

DIAGRAMS["activity-register-login"] = COMMON + """
skinparam swimlane {
  BorderColor #9CA3AF
  BackgroundColor #F9FAFB
  TitleFontColor #111827
  TitleBackgroundColor #E5E7EB
}
skinparam activity {
  BackgroundColor #FDF2F8
  BorderColor #DB2777
  FontColor #111827
  DiamondBackgroundColor #FEF3C7
  DiamondBorderColor #D97706
}
title Activity Diagram Registrasi dan Login

|Pelanggan|
start
:Buka halaman registrasi;
:Isi nama, email, password,\nkonfirmasi password, telepon, alamat;
:Kirim formulir registrasi;

|Sistem|
:Validasi input dan\nkeunikan email;
if (Data valid?) then (Tidak)
  :Tampilkan pesan kesalahan;
  |Pelanggan|
  :Perbaiki data;
  |Sistem|
else (Ya)
  :Simpan user baru\ndengan role customer;
  :Login otomatis;
  :Arahkan ke halaman toko;
endif

|Pelanggan|
:Buka halaman login;
:Masukkan email dan password;
:Kirim formulir login;

|Sistem|
:Validasi kredensial\nmelalui Auth::attempt;
if (Kredensial valid?) then (Tidak)
  :Tampilkan pesan\n"Email atau password salah.";
  |Pelanggan|
  :Perbaiki kredensial;
  |Sistem|
else (Ya)
  :Regenerasi session;
  if (Role admin?) then (Ya)
    :Arahkan ke dashboard;
  else (Tidak)
    :Arahkan ke halaman toko;
  endif
endif
stop
"""

DIAGRAMS["activity-shopping"] = COMMON + """
skinparam swimlane {
  BorderColor #9CA3AF
  BackgroundColor #F9FAFB
  TitleFontColor #111827
  TitleBackgroundColor #E5E7EB
}
skinparam activity {
  BackgroundColor #FDF2F8
  BorderColor #DB2777
  FontColor #111827
  DiamondBackgroundColor #FEF3C7
  DiamondBorderColor #D97706
}
title Activity Diagram Belanja dan Checkout

|Pelanggan|
start
:Buka katalog produk;
:Cari produk / pilih kategori;
:Melihat detail produk;
:Pilih ukuran, warna, dan jumlah;
:Tekan "Tambah ke Keranjang";

|Sistem|
:Validasi quantity terhadap stok;
if (Quantity valid?) then (Tidak)
  :Tampilkan pesan validasi;
  |Pelanggan|
  :Perbaiki quantity;
  |Sistem|
else (Ya)
  :Simpan item ke session cart\ndengan key product|size|color;
endif

|Pelanggan|
:Buka keranjang;
:Ubah quantity atau hapus item;
:Tekan "Perbarui & Checkout";

|Sistem|
if (Keranjang kosong?) then (Ya)
  :Arahkan ke keranjang\ndengan pesan "Keranjang kosong!";
  stop
else (Tidak)
  :Hitung subtotal, ongkir Rp15.000,\ndan total;
  :Tampilkan halaman checkout;
endif

|Pelanggan|
:Isi alamat pengiriman dan catatan;
:Pilih metode pembayaran;
:Tekan "Buat Pesanan";

|Sistem|
:Validasi alamat dan metode bayar;
if (Data valid?) then (Tidak)
  :Tampilkan pesan validasi;
  |Pelanggan|
  :Perbaiki data;
  |Sistem|
else (Ya)
  if (Transfer / e-wallet?) then (Ya)
    :Buat referensi VA / TRX;
    :Status processing + paid;
  else (COD)
    :Status pending + unpaid;
  endif
  :Simpan order dan order_items;
  :Kosongkan session cart;
  :Tampilkan konfirmasi pesanan;
endif
stop
"""

DIAGRAMS["activity-order-history"] = COMMON + """
skinparam swimlane {
  BorderColor #9CA3AF
  BackgroundColor #F9FAFB
  TitleFontColor #111827
  TitleBackgroundColor #E5E7EB
}
skinparam activity {
  BackgroundColor #FDF2F8
  BorderColor #DB2777
  FontColor #111827
  DiamondBackgroundColor #FEF3C7
  DiamondBorderColor #D97706
}
title Activity Diagram Riwayat dan Detail Pesanan

|Pelanggan|
start
:Buka menu "Pesanan";

|Sistem|
:Ambil data order\nmilik user yang login;
:Tampilkan riwayat pesanan\n(10 per halaman);

|Pelanggan|
:Pilih salah satu pesanan;

|Sistem|
:Cek kepemilikan pesanan;
if (Pesanan milik user?) then (Tidak)
  :Tampilkan HTTP 403\nForbidden;
  stop
else (Ya)
  :Tampilkan detail item, alamat,\npembayaran, dan timeline status;
endif
stop
"""

DIAGRAMS["activity-admin-product"] = COMMON + """
skinparam swimlane {
  BorderColor #9CA3AF
  BackgroundColor #F9FAFB
  TitleFontColor #111827
  TitleBackgroundColor #E5E7EB
}
skinparam activity {
  BackgroundColor #DBEAFE
  BorderColor #2563EB
  FontColor #111827
  DiamondBackgroundColor #FEF3C7
  DiamondBorderColor #D97706
}
title Activity Diagram Pengelolaan Produk

|Admin|
start
:Buka menu "Produk";
:Cari produk berdasarkan\nnama / SKU;
:Filter kategori / status;

|Sistem|
:Tampilkan daftar produk\n(12 per halaman);

|Admin|
:Pilih aksi;

if (Aksi?) then (Tambah)
  :Isi formulir produk;
  :Unggah gambar (opsional);
  :Simpan;
  |Sistem|
  :Validasi input dan\nkeunikan SKU;
  if (Valid?) then (Tidak)
    :Tampilkan pesan kesalahan;
    stop
  else (Ya)
    :Simpan produk dan slug;
    :Tampilkan pesan sukses;
  endif
elseif (Ubah)
  :Ubah data produk;
  :Simpan;
  |Sistem|
  :Validasi dan perbarui data;
  :Tampilkan pesan sukses;
else (Hapus)
  |Admin|
  :Konfirmasi hapus;
  |Sistem|
  :Hapus produk;
  :Tampilkan pesan sukses;
endif
stop
"""

DIAGRAMS["activity-admin-order"] = COMMON + """
skinparam swimlane {
  BorderColor #9CA3AF
  BackgroundColor #F9FAFB
  TitleFontColor #111827
  TitleBackgroundColor #E5E7EB
}
skinparam activity {
  BackgroundColor #DBEAFE
  BorderColor #2563EB
  FontColor #111827
  DiamondBackgroundColor #FEF3C7
  DiamondBorderColor #D97706
}
title Activity Diagram Pengelolaan Pesanan

|Admin|
start
:Buka menu "Pesanan";
:Cari nomor pesanan / nama pelanggan;
:Filter status pesanan / pembayaran;
:Pilih pesanan;

|Sistem|
:Tampilkan detail pesanan;

|Admin|
:Pilih aksi;

if (Aksi?) then (Buat manual)
  :Pilih pelanggan dan produk;
  :Isi quantity, ongkir, diskon;
  :Simpan pesanan;
  |Sistem|
  :Hitung subtotal dan total;
  :Kurangi stok produk;
  :Simpan order + order_items;
elseif (Update status)
  |Admin|
  :Pilih status baru;
  |Sistem|
  if (Status baru = cancelled AND\nstatus lama != cancelled?) then (Ya)
    :Kembalikan stok seluruh item;
  endif
  :Perbarui status pesanan;
elseif (Update pembayaran)
  |Admin|
  :Pilih status pembayaran;
  |Sistem|
  :Perbarui payment_status;
else (Hapus)
  |Sistem|
  :Kembalikan stok seluruh item;
  :Hapus order dan order_items;
endif
stop
"""

DIAGRAMS["activity-report"] = COMMON + """
skinparam swimlane {
  BorderColor #9CA3AF
  BackgroundColor #F9FAFB
  TitleFontColor #111827
  TitleBackgroundColor #E5E7EB
}
skinparam activity {
  BackgroundColor #DBEAFE
  BorderColor #2563EB
  FontColor #111827
  DiamondBackgroundColor #FEF3C7
  DiamondBorderColor #D97706
}
title Activity Diagram Laporan Penjualan dan Ekspor Excel

|Admin|
start
:Buka menu "Laporan";
:Pilih periode\n(hari ini / bulan ini / tahun ini);
:Tekan "Filter";

|Sistem|
:Ambil order dengan\npayment_status = paid;
:Filter berdasarkan periode;
:Hitung total pendapatan,\ntotal pesanan, rata-rata order;
:Ambil 10 produk terlaris;
:Ambil kategori terpopuler;
:Ambil 10 pesanan terbaru;
:Ambil produk stok <= 10;
:Tampilkan dashboard laporan;

|Admin|
if (Ekspor Excel?) then (Ya)
  :Klik "Download Excel";
  |Sistem|
  :Susun workbook:\nringkasan, produk terlaris, detail pesanan;
  :Format angka dan auto-size kolom;
  :Stream file .xlsx;
  |Admin|
  :Unduh file laporan;
else (Tidak)
  :Selesai melihat laporan;
endif
stop
"""

DIAGRAMS["sequence-login"] = COMMON + """
skinparam sequence {
  ArrowColor #374151
  LifeLineBorderColor #9CA3AF
  ParticipantBackgroundColor #FCE7F3
  ParticipantBorderColor #DB2777
  ActorBackgroundColor #FFFFFF
  ActorBorderColor #374151
  NoteBackgroundColor #FEF3C7
  NoteBorderColor #D97706
}
title Sequence Diagram Login

actor "Pelanggan / Admin" as U
boundary "Form Login" as V
control "LoginController" as LC
entity "User" as M
database "Database" as DB
participant "Session" as S

U -> V : Buka /login
V --> U : Tampilkan form email & password
U -> V : Input kredensial + klik Masuk
V -> LC : POST /login
LC -> LC : Validasi email & password
alt Kredensial tidak valid
  LC --> V : Redirect back + error
  V --> U : "Email atau password salah."
else Kredensial valid
  LC -> M : Auth::attempt(credentials)
  M -> DB : SELECT user WHERE email
  DB --> M : Data user
  M --> LC : Autentikasi berhasil
  LC -> S : Regenerate session
  alt Role admin
    LC --> U : Redirect /dashboard
  else Role customer
    LC --> U : Redirect /store
  end
end
"""

DIAGRAMS["sequence-checkout"] = COMMON + """
skinparam sequence {
  ArrowColor #374151
  LifeLineBorderColor #9CA3AF
  ParticipantBackgroundColor #FCE7F3
  ParticipantBorderColor #DB2777
  ActorBackgroundColor #FFFFFF
  ActorBorderColor #374151
  NoteBackgroundColor #FEF3C7
  NoteBorderColor #D97706
}
title Sequence Diagram Checkout dan Pembuatan Pesanan

actor "Pelanggan" as U
boundary "Halaman Checkout" as V
control "StoreController" as SC
entity "Session Cart" as CART
entity "Order" as O
entity "OrderItem" as OI
database "Database" as DB

U -> V : GET /store/checkout
V -> SC : checkout()
SC -> CART : session('cart')
alt Keranjang kosong
  SC --> U : Redirect /store/cart + error
else Keranjang berisi item
  SC -> SC : Hitung subtotal, ongkir, total
  SC --> V : Data cart & ringkasan
  V --> U : Tampilkan form checkout
  U -> V : Isi alamat, catatan, metode bayar
  U -> V : Klik "Buat Pesanan"
  V -> SC : POST /store/order
  SC -> SC : Validasi input
  alt Input tidak valid
    SC --> V : Redirect back + error validasi
    V --> U : Tampilkan pesan kesalahan
  else Input valid
    SC -> CART : Ambil cart
    SC -> SC : Tentukan status & referensi VA/TRX
    SC -> O : Order::create(...)
    O -> DB : INSERT orders
    loop Setiap item cart
      SC -> OI : OrderItem::create(...)
      OI -> DB : INSERT order_items
    end
    SC -> CART : forget('cart')
    SC --> U : Redirect /store/orders/{id}\\n+ "Pesanan berhasil dibuat!"
  end
end
"""

DIAGRAMS["sequence-order-status"] = COMMON + """
skinparam sequence {
  ArrowColor #374151
  LifeLineBorderColor #9CA3AF
  ParticipantBackgroundColor #DBEAFE
  ParticipantBorderColor #2563EB
  ActorBackgroundColor #FFFFFF
  ActorBorderColor #374151
  NoteBackgroundColor #FEF3C7
  NoteBorderColor #D97706
}
title Sequence Diagram Update Status Pesanan

actor "Admin" as A
boundary "Detail Pesanan" as V
control "OrderController" as OC
entity "Order" as O
entity "OrderItem" as OI
entity "Product" as P
database "Database" as DB

A -> V : Buka /orders/{id}
V -> OC : show(order)
OC -> O : load('user','items.product')
O -> DB : SELECT order + relasi
DB --> O : Data pesanan
O --> V : Data lengkap
V --> A : Tampilkan detail & form status
A -> V : Pilih status + klik Simpan
V -> OC : PATCH /orders/{id}/status
OC -> OC : Validasi status enum
alt Status = cancelled dan status lama != cancelled
  loop Setiap item pesanan
    OC -> P : increment('stock', quantity)
    P -> DB : UPDATE products.stock
  end
end
OC -> O : update(status)
O -> DB : UPDATE orders.status
OC --> V : Redirect detail + sukses
V --> A : "Status pesanan berhasil diperbarui!"
"""

DIAGRAMS["sequence-report"] = COMMON + """
skinparam sequence {
  ArrowColor #374151
  LifeLineBorderColor #9CA3AF
  ParticipantBackgroundColor #DBEAFE
  ParticipantBorderColor #2563EB
  ActorBackgroundColor #FFFFFF
  ActorBorderColor #374151
  NoteBackgroundColor #FEF3C7
  NoteBorderColor #D97706
}
title Sequence Diagram Laporan Penjualan dan Ekspor Excel

actor "Admin" as A
boundary "Halaman Laporan" as V
control "ReportController" as RC
entity "Order" as O
entity "OrderItem" as OI
entity "Product / Category" as P
participant "PhpSpreadsheet" as PS
participant "Browser" as B

A -> V : GET /reports?period=bulan
V -> RC : index(request)
RC -> O : Query order paid + filter periode
O --> RC : totalRevenue, totalOrders
RC -> OI : Query produk terlaris
RC -> P : Query kategori & stok menipis
RC -> O : Query pesanan terbaru
RC --> V : Data laporan
V --> A : Tampilkan ringkasan & tabel

A -> V : Klik "Download Excel"
V -> RC : GET /reports/export-excel?period=bulan
RC -> O : Query order paid periode
RC -> OI : Query produk terlaris
RC -> PS : Buat Spreadsheet
PS -> PS : Isi ringkasan, produk, detail
PS -> PS : Format angka & auto-size
PS --> RC : File .xlsx
RC --> B : StreamedResponse .xlsx
B --> A : Unduh file laporan
"""

DIAGRAMS["class-model"] = COMMON + """
!pragma layout smetana
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor #FFFFFF
  BorderColor #374151
  ArrowColor #374151
  FontColor #111827
  HeaderBackgroundColor #F3F4F6
}
hide empty members
title Class Diagram Model

package "Model" {
  class User {
    - id : bigint
    - name : string
    - email : string
    - password : string
    - role : enum
    - phone : string
    - address : text
    + isAdmin() : bool
    + isCustomer() : bool
    + orders() : HasMany
  }
  class Category {
    - id : bigint
    - name : string
    - slug : string
    - description : text
    - image : string
    - is_active : bool
    + products() : HasMany
  }
  class Product {
    - id : bigint
    - category_id : bigint
    - name : string
    - slug : string
    - sku : string
    - price : decimal
    - sale_price : decimal
    - stock : int
    - size : string
    - color : string
    - material : string
    - is_active : bool
    - is_featured : bool
    + category() : BelongsTo
    + orderItems() : HasMany
    + getEffectivePriceAttribute()
    + getIsOnSaleAttribute()
  }
  class Order {
    - id : bigint
    - order_number : string
    - user_id : bigint
    - subtotal : decimal
    - shipping_cost : decimal
    - discount : decimal
    - total : decimal
    - status : enum
    - payment_method : enum
    - payment_status : enum
    - payment_reference : string
    + user() : BelongsTo
    + customer() : BelongsTo
    + items() : HasMany
    + getStatusLabelAttribute()
    + getPaymentStatusLabelAttribute()
  }
  class OrderItem {
    - id : bigint
    - order_id : bigint
    - product_id : bigint
    - product_name : string
    - price : decimal
    - quantity : int
    - subtotal : decimal
    - size : string
    - color : string
    + order() : BelongsTo
    + product() : BelongsTo
  }
  class Customer {
    - id : bigint
    - name : string
    - email : string
    - phone : string
    - address : text
    - city : string
    - province : string
    - postal_code : string
    - is_active : bool
  }
}

User "1" --> "0..*" Order : membuat
Category "1" --> "0..*" Product : memiliki
Order "1" --> "1..*" OrderItem : berisi
Product "1" --> "0..*" OrderItem : dipesan
note right of Customer
  Tabel legacy; tidak digunakan
  pada alur utama aplikasi.
end note
"""

DIAGRAMS["class-controller"] = COMMON + """
!pragma layout smetana
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor #FFFFFF
  BorderColor #374151
  ArrowColor #374151
  FontColor #111827
  HeaderBackgroundColor #F3F4F6
}
hide members
title Class Diagram Controller

package "Controller" {
  class Controller <<abstract>>
  class LoginController {
    + showLoginForm()
    + login()
    + logout()
  }
  class RegisterController {
    + showRegistrationForm()
    + register()
  }
  class StoreController {
    + index()
    + show()
    + addToCart()
    + updateCart()
    + removeFromCart()
    + cart()
    + checkout()
    + placeOrder()
    + myOrders()
    + showOrder()
    + profile()
    + updateProfile()
    + changePassword()
  }
  class DashboardController {
    + index()
  }
  class CategoryController {
    + index()
    + create()
    + store()
    + edit()
    + update()
    + destroy()
  }
  class ProductController {
    + index()
    + create()
    + store()
    + show()
    + edit()
    + update()
    + destroy()
  }
  class CustomerController {
    + index()
    + create()
    + store()
    + edit()
    + update()
    + destroy()
  }
  class OrderController {
    + index()
    + create()
    + store()
    + show()
    + updateStatus()
    + updatePayment()
    + destroy()
  }
  class ReportController {
    + index()
    + exportExcel()
    + applyPeriodFilter()
  }
}

Controller <|-- LoginController
Controller <|-- RegisterController
Controller <|-- StoreController
Controller <|-- DashboardController
Controller <|-- CategoryController
Controller <|-- ProductController
Controller <|-- CustomerController
Controller <|-- OrderController
Controller <|-- ReportController
"""

DIAGRAMS["erd"] = COMMON + """
!pragma layout smetana
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor #FFFFFF
  BorderColor #374151
  ArrowColor #374151
  FontColor #111827
  HeaderBackgroundColor #F3F4F6
}
hide methods
hide circle
title Entity Relationship Diagram (ERD)

entity "users" as users {
  * id : bigint <<PK>>
  --
  name : varchar
  email : varchar <<UQ>>
  role : enum
  phone : varchar
  address : text
  password : varchar
  remember_token : varchar
  created_at : timestamp
  updated_at : timestamp
}

entity "categories" as categories {
  * id : bigint <<PK>>
  --
  name : varchar
  slug : varchar <<UQ>>
  description : text
  image : varchar
  is_active : boolean
  created_at : timestamp
  updated_at : timestamp
}

entity "products" as products {
  * id : bigint <<PK>>
  --
  category_id : bigint <<FK>>
  name : varchar
  slug : varchar <<UQ>>
  description : text
  sku : varchar <<UQ>>
  price : decimal(12,2)
  sale_price : decimal(12,2)
  stock : int
  size : varchar
  color : varchar
  material : varchar
  image : varchar
  is_active : boolean
  is_featured : boolean
  created_at : timestamp
  updated_at : timestamp
}

entity "orders" as orders {
  * id : bigint <<PK>>
  --
  order_number : varchar <<UQ>>
  user_id : bigint <<FK>>
  subtotal : decimal(12,2)
  shipping_cost : decimal(12,2)
  discount : decimal(12,2)
  total : decimal(12,2)
  status : enum
  payment_method : enum
  payment_status : enum
  payment_reference : varchar
  shipping_address : text
  notes : text
  created_at : timestamp
  updated_at : timestamp
}

entity "order_items" as order_items {
  * id : bigint <<PK>>
  --
  order_id : bigint <<FK>>
  product_id : bigint <<FK>>
  product_name : varchar
  price : decimal(12,2)
  quantity : int
  subtotal : decimal(12,2)
  size : varchar
  color : varchar
  created_at : timestamp
  updated_at : timestamp
}

entity "customers" as customers {
  * id : bigint <<PK>>
  --
  name : varchar
  email : varchar <<UQ>>
  phone : varchar
  address : text
  city : varchar
  province : varchar
  postal_code : varchar
  is_active : boolean
  created_at : timestamp
  updated_at : timestamp
}

users ||--o{ orders : "1 : N"
categories ||--o{ products : "1 : N"
orders ||--|{ order_items : "1 : N"
products ||--o{ order_items : "1 : N"
note bottom of customers
  Tabel legacy; data pelanggan aktual
  disimpan pada tabel users (role customer).
end note
"""

DIAGRAMS["lrs"] = COMMON + """
!pragma layout smetana
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor #FFFFFF
  BorderColor #374151
  ArrowColor #374151
  FontColor #111827
  HeaderBackgroundColor #F3F4F6
}
hide methods
hide circle
title Logical Record Structure (LRS)

class "users" as users {
  **id** : bigint <<PK>>
  name : varchar
  email : varchar
  role : enum
  phone : varchar
  address : text
  password : varchar
  created_at : timestamp
  updated_at : timestamp
}

class "categories" as categories {
  **id** : bigint <<PK>>
  name : varchar
  slug : varchar
  description : text
  image : varchar
  is_active : boolean
}

class "products" as products {
  **id** : bigint <<PK>>
  category_id : bigint <<FK>>
  name : varchar
  slug : varchar
  sku : varchar
  price : decimal
  sale_price : decimal
  stock : int
  size : varchar
  color : varchar
  material : varchar
  is_active : boolean
  is_featured : boolean
}

class "orders" as orders {
  **id** : bigint <<PK>>
  order_number : varchar
  user_id : bigint <<FK>>
  subtotal : decimal
  shipping_cost : decimal
  discount : decimal
  total : decimal
  status : enum
  payment_method : enum
  payment_status : enum
  payment_reference : varchar
  shipping_address : text
  notes : text
}

class "order_items" as order_items {
  **id** : bigint <<PK>>
  order_id : bigint <<FK>>
  product_id : bigint <<FK>>
  product_name : varchar
  price : decimal
  quantity : int
  subtotal : decimal
  size : varchar
  color : varchar
}

users "1" -- "0..*" orders
categories "1" -- "0..*" products
orders "1" -- "1..*" order_items
products "1" -- "0..*" order_items
"""

DIAGRAMS["navigation"] = COMMON + """
skinparam wbs {
  BackgroundColor #FCE7F3
  BorderColor #DB2777
  FontColor #111827
  ArrowColor #6B7280
}
title Struktur Navigasi Aplikasi Ruang Mode

@startwbs
* Ruang Mode
** Autentikasi
*** Login
*** Registrasi
** Pelanggan
*** Katalog Produk
**** Pencarian
**** Filter Kategori
**** Detail Produk
*** Keranjang
*** Checkout
*** Pesanan
**** Riwayat Pesanan
**** Detail Pesanan
*** Profil
**** Ubah Profil
**** Ganti Password
** Admin
*** Dashboard
*** Kategori
*** Produk
*** Pelanggan
*** Pesanan
**** Daftar Pesanan
**** Buat Pesanan Manual
**** Detail & Status
*** Laporan
**** Filter Periode
**** Ekspor Excel
@endwbs
"""

DIAGRAMS["architecture"] = COMMON + """
skinparam component {
  BackgroundColor #FFFFFF
  BorderColor #374151
  FontColor #111827
  ArrowColor #374151
}
skinparam database {
  BackgroundColor #F3F4F6
  BorderColor #374151
}
title Arsitektur Aplikasi (Pola MVC)

actor "Browser\\n(Pelanggan / Admin)" as B
component "Route\\nroutes/web.php" as R
component "Middleware\\nauth, admin, guest" as MW
component "Controller\\n9 controller" as C
component "Model Eloquent\\nUser, Category, Product,\\nOrder, OrderItem" as M
database "SQLite\\n(database.sqlite)" as DB
component "Blade View\\nTailwind CSS 4" as V
component "PhpSpreadsheet\\nExport .xlsx" as X

B --> R : HTTP request
R --> MW : Filter akses
MW --> C : Request valid
C --> M : Query / simpan data
M --> DB : SQL
DB --> M : Resultset
C --> V : Kirim data
V --> B : HTML response
C --> X : Export laporan
X --> B : File .xlsx
"""


def main():
    for name, content in DIAGRAMS.items():
        p = OUT / f"{name}.puml"
        body = content.strip()
        if "@startuml" not in body and "@startwbs" not in body:
            body = "@startuml\n" + body + "\n@enduml"
        p.write_text(body + "\n", encoding="utf-8")
        print("wrote", p.name)
    cmd = [
        "java", "-jar", str(JAR), "-charset", "UTF-8", "-tpng",
        *[str(OUT / f"{name}.puml") for name in DIAGRAMS],
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout)
    print(r.stderr)
    print("exit", r.returncode)
    for name in DIAGRAMS:
        img = OUT / f"{name}.png"
        print(name, img.stat().st_size if img.exists() else "MISSING")


if __name__ == "__main__":
    main()
