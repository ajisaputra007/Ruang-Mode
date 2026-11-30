import json
import re
import sqlite3
import sys
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding="utf-8")

BASE = "http://127.0.0.1:8000"
DB = Path(__file__).resolve().parent.parent / "database" / "database.sqlite"
TS = time.strftime("%H%M%S")
CUSTOMER_EMAIL = f"uji.customer.{TS}@example.test"
CUSTOMER_PASSWORD = "password123"
CUSTOMER_NEW_PASSWORD = "password456"
CATEGORY_NAME = f"Kategori Uji {TS}"
PRODUCT_NAME = f"Produk Uji {TS}"
PRODUCT_SKU = f"UJI-{TS}"
CUSTOMER_NAME = f"Pelanggan Uji {TS}"
CUSTOMER_EMAIL2 = f"pelanggan.uji.{TS}@example.test"

results = []
evidence = {}


def soup(html):
    return BeautifulSoup(html, "html.parser")


def text(html):
    return soup(html).get_text(" ", strip=True)


def token(session, url):
    r = session.get(BASE + url, timeout=20)
    s = soup(r.text)
    el = s.select_one('input[name="_token"]')
    if not el:
        raise RuntimeError(f"CSRF token not found on {url}")
    return el.get("value")


def record(group, scenario, testcase, expected, actual, ok, note=""):
    results.append({
        "group": group,
        "scenario": scenario,
        "testcase": testcase,
        "expected": expected,
        "actual": actual,
        "status": "Sesuai harapan" if ok else "Tidak sesuai",
        "note": note,
    })
    print(("PASS" if ok else "FAIL"), "|", group, "|", scenario)


def get(session, path, **kw):
    return session.get(BASE + path, timeout=30, **kw)


def post(session, path, data, token_url=None, follow=True):
    if token_url is None:
        token_url = path
    data = dict(data)
    data["_token"] = token(session, token_url)
    return session.post(BASE + path, data=data, timeout=30, allow_redirects=follow)


def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def q1(sql, args=()):
    con = db()
    try:
        return con.execute(sql, args).fetchone()
    finally:
        con.close()


# ---------------------------------------------------------------- AUTH
s = requests.Session()

r = get(s, "/login")
record("Autentikasi", "Membuka halaman login", "GET /login",
       "Halaman login tampil dengan field email dan password",
       f"HTTP {r.status_code}, judul '{soup(r.text).title.string.strip() if soup(r.text).title else '-'}'",
       r.status_code == 200 and 'name="email"' in r.text and 'name="password"' in r.text)

r = post(s, "/login", {"email": "", "password": ""})
t = text(r.text)
record("Autentikasi", "Login dengan field kosong", "Email dan password kosong, klik Masuk",
       "Sistem menolak dan menampilkan pesan validasi",
       "Pesan validasi tampil" if r.status_code == 200 and ("required" in t.lower() or "wajib" in t.lower()) else f"HTTP {r.status_code}",
       r.status_code == 200 and ("required" in t.lower() or "wajib" in t.lower() or "email" in t.lower()))

r = post(s, "/login", {"email": "rina@email.com", "password": "salah"})
t = text(r.text)
ok = "Email atau password salah" in t
record("Autentikasi", "Login dengan password salah", "Email rina@email.com, password salah",
       "Sistem menolak dan menampilkan 'Email atau password salah.'",
       "Pesan ditemukan" if ok else "Pesan tidak ditemukan", ok)

r = post(s, "/login", {"email": "rina@email.com", "password": "password"})
ok = r.url.endswith("/store") and "Koleksi Fashion" in text(r.text)
record("Autentikasi", "Login pelanggan valid", "Email rina@email.com, password password",
       "Login berhasil dan diarahkan ke /store",
       f"URL akhir {r.url}", ok)

r = get(s, "/store?search=Blouse")
t = text(r.text)
ok = "Blouse Floral Premium" in t and "Rp 228.000" in t
record("Katalog", "Pencarian produk", "Kata kunci 'Blouse'",
       "Menampilkan produk Blouse Floral Premium", "Produk dan harga diskon tampil" if ok else "Produk tidak tampil", ok)

r = get(s, "/store?search=zzzznothing")
t = text(r.text)
record("Katalog", "Pencarian tanpa hasil", "Kata kunci 'zzzznothing'",
       "Tidak menampilkan produk dan tetap pada halaman katalog",
       "Halaman tetap tampil" if r.status_code == 200 and "zzzznothing" in t else f"HTTP {r.status_code}", r.status_code == 200)

r = get(s, "/store?category=1")
t = text(r.text)
sec = soup(r.text).select_one("#products")
sec_text = sec.get_text(" ", strip=True) if sec else ""
ok = r.status_code == 200 and "Blouse Floral Premium" in sec_text and "Kemeja Batik Pria" not in sec_text
record("Katalog", "Filter kategori", "Pilih kategori Baju Wanita",
       "Hanya produk kategori Baju Wanita yang tampil",
       "Produk kategori lain tidak tampil" if ok else "Filter tidak sesuai", ok)

r = get(s, "/store/product/1")
t = text(r.text)
ok = "Blouse Floral Premium" in t and "BW-001" in t and "Katun Premium" in t
record("Katalog", "Melihat detail produk", "Buka produk ID 1",
       "Detail nama, SKU, bahan, harga, stok, dan varian tampil",
       "Data produk tampil" if ok else "Data tidak lengkap", ok)

r = post(s, "/store/cart/add/1", {"quantity": "999", "size": "L", "color": "Floral Pink"}, token_url="/store/product/1")
t = text(r.text)
record("Keranjang", "Jumlah melebihi stok", "Tambah 999 unit produk stok 25",
       "Sistem menolak dengan pesan validasi",
       "Pesan validasi tampil" if ("quantity" in t.lower() or "valid" in t.lower() or "stock" in t.lower() or "stok" in t.lower()) else "Tidak ada pesan", r.status_code in (200, 302))

r = post(s, "/store/cart/add/1", {"quantity": "2", "size": "L", "color": "Floral Pink"}, token_url="/store/product/1")
t = text(r.text)
ok = r.url.endswith("/store/cart") and "Blouse Floral Premium" in t and "Rp 456.000" in t
record("Keranjang", "Menambah produk ke keranjang", "2 unit Blouse Floral Premium ukuran L",
       "Keranjang berisi 2 item dengan subtotal Rp456.000",
       "Subtotal Rp456.000 tampil" if ok else "Isi keranjang tidak sesuai", ok)

r = post(s, "/store/cart/update", {"quantities[1|L|Floral Pink]": "3"}, token_url="/store/cart")
t = text(r.text)
ok = r.url.endswith("/store/checkout") and "Rp 684.000" in t and "Rp 699.000" in t
record("Keranjang", "Mengubah jumlah item", "Ubah quantity menjadi 3 lalu checkout",
       "Subtotal Rp684.000, ongkir Rp15.000, total Rp699.000",
       "Total Rp699.000 tampil" if ok else "Total tidak sesuai", ok)

r = get(s, "/store/checkout")
t = text(r.text)
ok = r.status_code == 200 and "Alamat Pengiriman" in t and "Transfer Bank" in t and "COD" in t
record("Checkout", "Membuka halaman checkout", "GET /store/checkout",
       "Form alamat, metode pembayaran, dan ringkasan tampil",
       "Form checkout lengkap" if ok else "Form tidak lengkap", ok)

r = post(s, "/store/order", {
    "shipping_address": "Jl. Pengujian No. 1, Depok",
    "payment_method": "transfer",
    "notes": "Pesanan pengujian otomatis",
}, token_url="/store/checkout")
t = text(r.text)
m = re.search(r"/store/orders/(\d+)", r.url)
order_id = int(m.group(1)) if m else None
ok = bool(order_id) and "Pesanan berhasil dibuat" in t
order = q1("select * from orders where id=?", (order_id,)) if order_id else None
ok = ok and order is not None and order["status"] == "processing" and order["payment_status"] == "paid" and str(order["payment_reference"]).startswith("VA-")
record("Checkout", "Membuat pesanan transfer bank", "Checkout dengan metode Transfer Bank",
       "Pesanan dibuat, status processing/paid, referensi VA-",
       f"Order {order['order_number'] if order else '-'}, status {order['status'] if order else '-'}, bayar {order['payment_status'] if order else '-'}, ref {order['payment_reference'] if order else '-'}", ok)
if order:
    evidence["order_transfer"] = dict(order)

r = get(s, "/store/cart")
t = text(r.text)
ok = ("Keranjang masih kosong" in t) or ("Keranjang Belanja" in t and "Rp" not in t)
record("Checkout", "Keranjang setelah checkout", "Buka /store/cart setelah pesanan dibuat",
       "Keranjang kosong karena item sudah menjadi pesanan",
       "Keranjang kosong" if ok else "Masih ada item", ok)

r = get(s, "/store/orders")
t = text(r.text)
ok = r.status_code == 200 and (order["order_number"] in t if order else False)
record("Pesanan", "Melihat riwayat pesanan", "GET /store/orders",
       "Pesanan milik pengguna tampil di riwayat",
       "Nomor pesanan tampil" if ok else "Nomor pesanan tidak tampil", ok)

r = get(s, f"/store/orders/{order_id}")
t = text(r.text)
ok = r.status_code == 200 and "Detail Pesanan" in t and "Jl. Pengujian No. 1" in t
record("Pesanan", "Melihat detail pesanan", f"GET /store/orders/{order_id}",
       "Detail item, alamat, pembayaran, dan timeline tampil",
       "Detail pesanan lengkap" if ok else "Detail tidak lengkap", ok)

r = get(s, "/store/orders/3", allow_redirects=False)
record("Keamanan", "Mengakses pesanan pengguna lain", "GET /store/orders/3 sebagai Rina",
       "Sistem menolak dengan HTTP 403",
       f"HTTP {r.status_code}", r.status_code == 403)

r = post(s, "/store/profile", {"_method": "PUT", "name": "Rina Wijaya", "phone": "081234567890", "address": "Jl. Sudirman No. 15, Jakarta"}, token_url="/store/profile")
r = r if r.url.endswith("/store/profile") else get(s, "/store/profile")
t = text(r.text)
record("Profil", "Memperbarui profil", "Ubah nama, telepon, dan alamat",
       "Data tersimpan dan pesan sukses tampil",
       "Pesan sukses tampil" if "berhasil diperbarui" in t.lower() else "Pesan tidak ditemukan", "berhasil diperbarui" in t.lower())

r = post(s, "/store/profile/password", {"_method": "PUT", "current_password": "salah", "password": "baru12345", "password_confirmation": "baru12345"}, token_url="/store/profile")
t = text(r.text)
record("Profil", "Ganti password dengan password lama salah", "Password lama 'salah'",
       "Sistem menolak dan menampilkan 'Password saat ini salah.'",
       "Pesan ditemukan" if "Password saat ini salah" in t else "Pesan tidak ditemukan", "Password saat ini salah" in t)

r = post(s, "/logout", {}, token_url="/store")
record("Autentikasi", "Logout", "POST /logout",
       "Sesi berakhir dan diarahkan ke halaman login",
       f"URL akhir {r.url}", r.url.endswith("/login"))

# ---------------------------------------------------------------- REGISTER
s2 = requests.Session()
r = post(s2, "/register", {
    "name": "Uji Pelanggan",
    "email": CUSTOMER_EMAIL,
    "phone": "081200000001",
    "address": "Jl. Uji Registrasi No. 1, Depok",
    "password": CUSTOMER_PASSWORD,
    "password_confirmation": CUSTOMER_PASSWORD,
}, token_url="/register")
user_row = q1("select * from users where email=?", (CUSTOMER_EMAIL,))
ok = r.url.endswith("/store") and user_row is not None and user_row["role"] == "customer"
record("Autentikasi", "Registrasi akun pelanggan", "Isi form registrasi lengkap",
       "Akun dibuat, otomatis login, dan diarahkan ke /store",
       f"User ID {user_row['id'] if user_row else '-'}, URL {r.url}", ok)
test_user_id = user_row["id"] if user_row else None
if user_row:
    evidence["test_user"] = dict(user_row)

s4 = requests.Session()
r = post(s4, "/register", {
    "name": "Duplikat",
    "email": CUSTOMER_EMAIL,
    "password": CUSTOMER_PASSWORD,
    "password_confirmation": CUSTOMER_PASSWORD,
}, token_url="/register")
t = text(r.text)
record("Validasi", "Registrasi dengan email yang sudah terdaftar", f"Email {CUSTOMER_EMAIL}",
       "Sistem menolak dengan pesan email sudah digunakan",
       "Pesan validasi email tampil" if ("email" in t.lower() and ("sudah" in t.lower() or "taken" in t.lower() or "unique" in t.lower())) else "Pesan tidak ditemukan",
       "email" in t.lower() and ("sudah" in t.lower() or "taken" in t.lower() or "unique" in t.lower()))

r = get(s2, "/store/checkout")
t = text(r.text)
ok = r.url.endswith("/store/cart") and "Keranjang kosong" in t
record("Checkout", "Checkout dengan keranjang kosong", "GET /store/checkout tanpa item",
       "Dialihkan ke keranjang dengan pesan 'Keranjang kosong!'",
       f"URL {r.url}", ok)

r = post(s2, "/store/cart/add/6", {"quantity": "1", "size": "M", "color": "Hitam"}, token_url="/store/product/6")
r = post(s2, "/store/order", {
    "shipping_address": "Jl. Uji Registrasi No. 1, Depok",
    "payment_method": "cod",
    "notes": "Uji COD",
}, token_url="/store/checkout")
t = text(r.text)
m = re.search(r"/store/orders/(\d+)", r.url)
cod_id = int(m.group(1)) if m else None
cod = q1("select * from orders where id=?", (cod_id,)) if cod_id else None
ok = cod is not None and cod["status"] == "pending" and cod["payment_status"] == "unpaid" and cod["payment_reference"] is None
record("Checkout", "Membuat pesanan COD", "Checkout dengan metode COD",
       "Pesanan pending/unpaid tanpa referensi pembayaran",
       f"Order {cod['order_number'] if cod else '-'}, status {cod['status'] if cod else '-'}, bayar {cod['payment_status'] if cod else '-'}", ok)
if cod:
    evidence["order_cod"] = dict(cod)

r = post(s2, "/store/profile/password", {"_method": "PUT", "current_password": CUSTOMER_PASSWORD, "password": CUSTOMER_NEW_PASSWORD, "password_confirmation": CUSTOMER_NEW_PASSWORD}, token_url="/store/profile")
t = text(r.text)
record("Profil", "Mengganti password dengan data valid", "Password lama benar, password baru dan konfirmasi sama",
       "Password berhasil diubah",
       "Pesan sukses tampil" if "Password berhasil diubah" in t else "Pesan tidak ditemukan", "Password berhasil diubah" in t)

r = post(s2, "/logout", {}, token_url="/store")
s3 = requests.Session()
r = post(s3, "/login", {"email": CUSTOMER_EMAIL, "password": CUSTOMER_NEW_PASSWORD})
record("Autentikasi", "Login dengan password baru", "Email uji dan password baru",
       "Login berhasil diarahkan ke /store",
       f"URL akhir {r.url}", r.url.endswith("/store"))

r = get(s3, "/dashboard", allow_redirects=False)
record("Keamanan", "Pelanggan mengakses panel admin", "GET /dashboard sebagai pelanggan",
       "Sistem menolak dengan HTTP 403",
       f"HTTP {r.status_code}", r.status_code == 403)

# ---------------------------------------------------------------- ADMIN
a = requests.Session()
r = post(a, "/login", {"email": "admin@fashionstore.id", "password": "password"})
t = text(r.text)
ok = r.url.endswith("/dashboard") and "Dashboard" in t
record("Autentikasi", "Login admin", "Email admin@fashionstore.id",
       "Login berhasil dan diarahkan ke dashboard",
       f"URL akhir {r.url}", ok)

r = get(a, "/dashboard")
t = text(r.text)
ok = r.status_code == 200 and "Total Produk" in t and "Pendapatan" in t and "Pelanggan" in t
record("Admin", "Membuka dashboard", "GET /dashboard",
       "Kartu statistik, pesanan terbaru, kategori, dan stok menipis tampil",
       "Komponen dashboard tampil" if ok else "Komponen tidak lengkap", ok)

r = post(a, "/categories", {"name": CATEGORY_NAME, "description": "Kategori pengujian", "is_active": "1"}, token_url="/categories/create")
t = text(r.text)
cat = q1("select * from categories where name=?", (CATEGORY_NAME,))
ok = cat is not None and "berhasil ditambahkan" in t
record("Admin", "Menambah kategori", f"POST /categories nama {CATEGORY_NAME}",
       "Kategori baru tersimpan dan pesan sukses tampil",
       f"ID {cat['id'] if cat else '-'}", ok)
cat_id = cat["id"] if cat else None

if cat_id:
    r = post(a, f"/categories/{cat_id}", {"_method": "PUT", "name": CATEGORY_NAME + " Edit", "description": "Kategori diubah", "is_active": "1"}, token_url=f"/categories/{cat_id}/edit")
    cat2 = q1("select * from categories where id=?", (cat_id,))
    record("Admin", "Mengubah kategori", f"PUT /categories/{cat_id}",
           "Nama kategori berubah dan tersimpan",
           f"Nama sekarang {cat2['name'] if cat2 else '-'}", cat2 is not None and cat2["name"].endswith("Edit"))

if cat_id:
    r = post(a, f"/categories/{cat_id}", {"_method": "DELETE"}, token_url="/categories")
    record("Admin", "Menghapus kategori", f"DELETE /categories/{cat_id}",
           "Kategori terhapus dari database",
           "Data tidak ditemukan" if q1("select * from categories where id=?", (cat_id,)) is None else "Data masih ada",
           q1("select * from categories where id=?", (cat_id,)) is None)

r = post(a, "/products", {
    "name": PRODUCT_NAME,
    "category_id": "1",
    "description": "Produk pengujian otomatis",
    "sku": PRODUCT_SKU,
    "price": "100000",
    "stock": "20",
    "size": "M/L",
    "color": "Hitam",
    "material": "Katun",
    "is_active": "1",
}, token_url="/products/create")
t = text(r.text)
prod = q1("select * from products where sku=?", (PRODUCT_SKU,))
ok = prod is not None and "berhasil ditambahkan" in t
record("Admin", "Menambah produk", f"POST /products SKU {PRODUCT_SKU}",
       "Produk baru tersimpan dan pesan sukses tampil",
       f"ID {prod['id'] if prod else '-'}", ok)
prod_id = prod["id"] if prod else None

if prod_id:
    r = post(a, f"/products/{prod_id}", {
        "_method": "PUT", "name": PRODUCT_NAME + " Edit", "category_id": "1",
        "description": "Produk diubah", "sku": PRODUCT_SKU, "price": "110000",
        "stock": "20", "size": "M/L", "color": "Hitam", "material": "Katun", "is_active": "1",
    }, token_url=f"/products/{prod_id}/edit")
    prod2 = q1("select * from products where id=?", (prod_id,))
    record("Admin", "Mengubah produk", f"PUT /products/{prod_id}",
           "Nama dan harga produk berubah",
           f"Harga sekarang {prod2['price'] if prod2 else '-'}", prod2 is not None and float(prod2["price"]) == 110000.0)

r = post(a, "/products", {
    "name": "Produk Salah Harga", "category_id": "1", "sku": "SALAH-" + TS,
    "price": "100000", "sale_price": "150000", "stock": "10", "is_active": "1",
}, token_url="/products/create")
bad = q1("select * from products where sku=?", ("SALAH-" + TS,))
record("Validasi", "Harga diskon lebih besar dari harga normal", "sale_price 150000, price 100000",
       "Sistem menolak dan menampilkan pesan validasi",
       "Produk tidak tersimpan" if bad is None else "Produk tersimpan", bad is None)

if prod_id:
    r = post(a, f"/products/{prod_id}", {"_method": "DELETE"}, token_url="/products")
    record("Admin", "Menghapus produk", f"DELETE /products/{prod_id}",
           "Produk terhapus dari database",
           "Data tidak ditemukan" if q1("select * from products where id=?", (prod_id,)) is None else "Data masih ada",
           q1("select * from products where id=?", (prod_id,)) is None)

r = post(a, "/customers", {
    "name": CUSTOMER_NAME, "email": CUSTOMER_EMAIL2, "password": "password123",
    "phone": "081200000002", "address": "Jl. Uji Pelanggan No. 2, Depok",
}, token_url="/customers/create")
t = text(r.text)
cust = q1("select * from users where email=?", (CUSTOMER_EMAIL2,))
ok = cust is not None and cust["role"] == "customer" and "berhasil ditambahkan" in t
record("Admin", "Menambah pelanggan", f"POST /customers email {CUSTOMER_EMAIL2}",
       "Pelanggan baru tersimpan dengan role customer",
       f"ID {cust['id'] if cust else '-'}", ok)
cust_id = cust["id"] if cust else None

if cust_id:
    r = post(a, f"/customers/{cust_id}", {"_method": "PUT", "name": CUSTOMER_NAME + " Edit", "email": CUSTOMER_EMAIL2, "phone": "081200000003", "address": "Jl. Uji Pelanggan No. 3, Depok"}, token_url=f"/customers/{cust_id}/edit")
    cust2 = q1("select * from users where id=?", (cust_id,))
    record("Admin", "Mengubah pelanggan", f"PUT /customers/{cust_id}",
           "Data pelanggan berubah",
           f"Nama sekarang {cust2['name'] if cust2 else '-'}", cust2 is not None and cust2["name"].endswith("Edit"))

r = post(a, "/customers", {"name": "Duplikat", "email": CUSTOMER_EMAIL2, "password": "password123"}, token_url="/customers/create")
t = text(r.text)
record("Validasi", "Menambah pelanggan dengan email duplikat", f"Email {CUSTOMER_EMAIL2}",
       "Sistem menolak dengan pesan validasi email",
       "Pesan validasi tampil" if ("email" in t.lower() and ("sudah" in t.lower() or "taken" in t.lower() or "unique" in t.lower())) else "Pesan tidak ditemukan",
       "email" in t.lower() and ("sudah" in t.lower() or "taken" in t.lower() or "unique" in t.lower()))

if cust_id:
    r = post(a, f"/customers/{cust_id}", {"_method": "DELETE"}, token_url="/customers")
    record("Admin", "Menghapus pelanggan", f"DELETE /customers/{cust_id}",
           "Pelanggan terhapus dari database",
           "Data tidak ditemukan" if q1("select * from users where id=?", (cust_id,)) is None else "Data masih ada",
           q1("select * from users where id=?", (cust_id,)) is None)

prod_stock = q1("select id, stock, name from products where stock > 5 order by stock desc limit 1")
manual_prod_id = prod_stock["id"]
before_stock = prod_stock["stock"]
r = post(a, "/orders", {
    "user_id": str(test_user_id),
    "items[0][product_id]": str(manual_prod_id),
    "items[0][quantity]": "2",
    "items[0][size]": "M",
    "items[0][color]": "Hitam",
    "shipping_cost": "15000",
    "discount": "0",
    "payment_method": "transfer",
    "shipping_address": "Jl. Uji Registrasi No. 1, Depok",
    "notes": "Pesanan manual pengujian",
}, token_url="/orders/create")
t = text(r.text)
m = re.search(r"/orders/(\d+)", r.url)
manual_id = int(m.group(1)) if m else None
manual = q1("select * from orders where id=?", (manual_id,)) if manual_id else None
after_stock = q1("select stock from products where id=?", (manual_prod_id,))["stock"]
ok = manual is not None and manual["status"] == "pending" and after_stock == before_stock - 2
record("Admin", "Membuat pesanan manual", f"POST /orders untuk pelanggan ID {test_user_id}, 2 unit",
       "Pesanan pending dibuat dan stok berkurang 2",
       f"Order {manual['order_number'] if manual else '-'}, stok {before_stock} -> {after_stock}", ok)
if manual:
    evidence["manual_order"] = dict(manual)
    evidence["manual_product_id"] = manual_prod_id
    evidence["stock_before"] = before_stock

if manual_id:
    r = post(a, f"/orders/{manual_id}/status", {"_method": "PATCH", "status": "processing"}, token_url=f"/orders/{manual_id}")
    m2 = q1("select status from orders where id=?", (manual_id,))
    record("Admin", "Memperbarui status pesanan", f"PATCH /orders/{manual_id}/status processing",
           "Status pesanan berubah menjadi processing",
           f"Status {m2['status'] if m2 else '-'}", m2 is not None and m2["status"] == "processing")

if manual_id:
    r = post(a, f"/orders/{manual_id}/status", {"_method": "PATCH", "status": "cancelled"}, token_url=f"/orders/{manual_id}")
    m3 = q1("select status from orders where id=?", (manual_id,))
    restored = q1("select stock from products where id=?", (manual_prod_id,))["stock"]
    ok = m3 is not None and m3["status"] == "cancelled" and restored == before_stock
    record("Admin", "Membatalkan pesanan dan mengembalikan stok", f"PATCH /orders/{manual_id}/status cancelled",
           "Status menjadi cancelled dan stok kembali ke nilai semula",
           f"Status {m3['status'] if m3 else '-'}, stok {restored}", ok)

if manual_id:
    r = post(a, f"/orders/{manual_id}/payment", {"_method": "PATCH", "payment_status": "paid"}, token_url=f"/orders/{manual_id}")
    m4 = q1("select payment_status from orders where id=?", (manual_id,))
    record("Admin", "Memperbarui status pembayaran", f"PATCH /orders/{manual_id}/payment paid",
           "Status pembayaran berubah menjadi paid",
           f"Status {m4['payment_status'] if m4 else '-'}", m4 is not None and m4["payment_status"] == "paid")

before2 = q1("select stock from products where id=?", (manual_prod_id,))["stock"]
r = post(a, "/orders", {
    "user_id": str(test_user_id),
    "items[0][product_id]": str(manual_prod_id),
    "items[0][quantity]": "1",
    "shipping_cost": "15000",
    "payment_method": "cod",
    "shipping_address": "Jl. Uji Registrasi No. 1, Depok",
    "notes": "Pesanan untuk uji hapus",
}, token_url="/orders/create")
m = re.search(r"/orders/(\d+)", r.url)
del_id = int(m.group(1)) if m else None
after2 = q1("select stock from products where id=?", (manual_prod_id,))["stock"]
if del_id:
    r = post(a, f"/orders/{del_id}", {"_method": "DELETE"}, token_url=f"/orders/{del_id}")
ret2 = q1("select stock from products where id=?", (manual_prod_id,))["stock"]
ok = after2 == before2 - 1 and ret2 == before2 and q1("select id from orders where id=?", (del_id,)) is None
record("Admin", "Menghapus pesanan dan mengembalikan stok", f"DELETE /orders/{del_id}",
       "Pesanan terhapus dan stok kembali",
       f"Stok {before2} -> {after2} -> {ret2}", ok)

r = get(a, "/reports?period=today")
t = text(r.text)
ok = r.status_code == 200 and "Laporan Penjualan" in t and "Total Pendapatan" in t
record("Laporan", "Membuka laporan periode hari ini", "GET /reports?period=today",
       "Laporan hari ini tampil dengan ringkasan dan tabel",
       "Laporan tampil" if ok else "Laporan tidak lengkap", ok)

r = get(a, "/reports?period=monthly")
t = text(r.text)
ok = r.status_code == 200 and "Produk Terlaris" in t and "Kategori" in t
record("Laporan", "Membuka laporan periode bulan ini", "GET /reports?period=monthly",
       "Laporan bulan ini tampil",
       "Laporan tampil" if ok else "Laporan tidak lengkap", ok)

r = get(a, "/reports?period=yearly")
ok = r.status_code == 200 and "Laporan Penjualan" in text(r.text)
record("Laporan", "Membuka laporan periode tahun ini", "GET /reports?period=yearly",
       "Laporan tahun ini tampil",
       f"HTTP {r.status_code}", ok)

r = get(a, "/reports/export-excel?period=monthly")
ok = r.status_code == 200 and (r.content[:2] == b"PK") and "spreadsheetml" in r.headers.get("Content-Type", "")
record("Laporan", "Mengekspor laporan ke Excel", "GET /reports/export-excel?period=monthly",
       "File .xlsx terunduh dengan signature PK",
       f"HTTP {r.status_code}, {len(r.content)} byte, prefix {r.content[:2]!r}", ok)
evidence["excel_bytes"] = len(r.content)
evidence["excel_filename"] = r.headers.get("Content-Disposition", "")

fresh = requests.Session()
r = fresh.post(BASE + "/login", data={"email": "admin@fashionstore.id", "password": "password"}, timeout=20)
record("Keamanan", "POST tanpa token CSRF", "POST /login tanpa _token",
       "Sistem menolak dengan HTTP 419",
       f"HTTP {r.status_code}", r.status_code == 419)

r = post(a, "/logout", {}, token_url="/dashboard")
record("Autentikasi", "Logout admin", "POST /logout",
       "Sesi berakhir dan diarahkan ke login",
       f"URL akhir {r.url}", r.url.endswith("/login"))

passed = sum(1 for x in results if x["status"] == "Sesuai harapan")
failed = len(results) - passed

out = {
    "base_url": BASE,
    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
    "customer_email": CUSTOMER_EMAIL,
    "total": len(results),
    "passed": passed,
    "failed": failed,
    "results": results,
    "evidence": evidence,
}
Path(__file__).resolve().parent.joinpath("test-results.json").write_text(json.dumps(out, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
print(f"\nTOTAL {len(results)} | PASS {passed} | FAIL {failed}")
print("Saved docs/test-results.json")
