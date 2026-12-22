"""Black-box regression run against the Ruang Mode REST API (/api/v1).

Usage: python run_blackbox.py BASE_URL OUT_JSON LABEL
Every scenario records expected vs. actual; nothing is edited afterwards.
"""
import json
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime

BASE, OUT, LABEL = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]
API = BASE + "/api/v1"
UNIQ = datetime.now().strftime("%H%M%S")
results = []


def call(method, path, body=None, token=None, raw=False):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method)
    req.add_header("Accept", "application/json")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            payload = r.read()
            status = r.status
    except urllib.error.HTTPError as e:
        payload, status = e.read(), e.code
    if raw:
        return status, payload
    try:
        js = json.loads(payload) if payload else None
    except ValueError:
        js = {"_raw": payload[:200].decode("utf-8", "replace")}
    return status, js


def msg(js):
    if not isinstance(js, dict):
        return ""
    if js.get("errors"):
        first = next(iter(js["errors"].values()))
        return first[0] if first else ""
    return js.get("message", "") or ""


def tc(tid, module, scenario, testcase, expected, fn):
    try:
        ok, actual = fn()
    except Exception as e:  # a crash in a step is a failed scenario, recorded as such
        ok, actual = False, f"Exception: {type(e).__name__}: {e}"
    results.append({"id": tid, "module": module, "scenario": scenario, "testcase": testcase,
                    "expected": expected, "actual": actual, "status": "Lulus" if ok else "Gagal"})
    print(f"{'PASS' if ok else 'FAIL'}  {tid:10} {scenario} -> {actual}")


def login(email, pw):
    s, js = call("POST", "/auth/login", {"email": email, "password": pw})
    return js["token"] if s == 200 else None


# ---------- setup ----------
admin = login("admin@fashionstore.id", "password")
rina = login("rina@email.com", "password")
ahmad = login("ahmad@email.com", "password")
_, prods = call("GET", "/products?per_page=48")
products = prods["data"]
blouse = next(p for p in products if p["name"] == "Blouse Floral Premium")


def stock_of(pid):
    s, js = call("GET", f"/admin/products/{pid}", token=admin)
    return js["data"]["stock"]


M = "Autentikasi dan Registrasi"
new_email = f"uji.{UNIQ}@example.test"
state = {}


def t():
    s, js = call("POST", "/auth/register", {"name": "Pelanggan Uji", "email": new_email, "phone": "081234567890",
                                             "address": "Jl. Uji No. 1, Jakarta", "password": "Rahasia123",
                                             "password_confirmation": "Rahasia123"})
    state["new_token"] = (js or {}).get("token")
    role = ((js or {}).get("data") or {}).get("role")
    return s == 201 and role == "customer" and bool(state["new_token"]), f"HTTP {s}, role {role}"
tc("TC-AUT-01", M, "Registrasi akun valid", "Nama, email baru, No. HP, alamat, password", "201, role customer, token terbit", t)


def t():
    s, js = call("POST", "/auth/register", {"name": "X", "email": "rina@email.com", "password": "Rahasia123", "password_confirmation": "Rahasia123"})
    return s == 422 and "email" in (js.get("errors") or {}), f'HTTP {s}, "{msg(js)}"'
tc("TC-AUT-02", M, "Registrasi email terdaftar", "Email rina@email.com", "422, error pada field email", t)


def t():
    s, js = call("POST", "/auth/register", {"name": "X", "email": f"hp.{UNIQ}@example.test", "phone": "08abc", "password": "Rahasia123", "password_confirmation": "Rahasia123"})
    return s == 422 and "phone" in (js.get("errors") or {}), f'HTTP {s}, "{msg(js)}"'
tc("TC-AUT-03", M, "No. HP bukan angka", "phone = 08abc", "422, pesan No. HP 8–14 digit", t)


def t():
    s, js = call("POST", "/auth/login", {"email": "rina@email.com", "password": "salah"})
    return s == 422 and "salah" in msg(js).lower(), f'HTTP {s}, "{msg(js)}"'
tc("TC-AUT-04", M, "Login password salah", "rina@email.com / salah", '422 "Email atau password salah."', t)


def t():
    s, js = call("GET", "/auth/me")
    return s == 401, f"HTTP {s}"
tc("TC-AUT-05", M, "Akses profil tanpa token", "GET /auth/me tanpa Authorization", "401 Unauthenticated", t)


def t():
    tok = login(new_email, "Rahasia123")
    s1, _ = call("POST", "/auth/logout", token=tok)
    s2, _ = call("GET", "/auth/me", token=tok)
    return s1 == 204 and s2 == 401, f"HTTP {s1} lalu HTTP {s2}"
tc("TC-AUT-06", M, "Logout mencabut token", "POST /auth/logout lalu GET /auth/me", "204, lalu 401", t)


def t():
    s, js = call("GET", "/auth/me", token=admin)
    role = ((js or {}).get("data") or {}).get("role")
    return s == 200 and role == "admin", f"HTTP {s}, role {role}"
tc("TC-AUT-07", M, "Login admin", "admin@fashionstore.id", "200, role admin (diarahkan ke panel)", t)

M = "Katalog dan Keranjang"


def t():
    s, js = call("GET", "/products?search=KEMEJA")
    names = [p["name"] for p in js["data"]]
    return s == 200 and names and all("kemeja" in n.lower() for n in names), f"{len(names)} produk: {', '.join(names)}"
tc("TC-CAT-01", M, "Pencarian tidak peka huruf besar", "search = KEMEJA", "Hanya produk bernama kemeja", t)


def t():
    s, js = call("GET", "/products?search=zzzznothing")
    return s == 200 and js["data"] == [], f"HTTP {s}, {len(js['data'])} produk"
tc("TC-CAT-02", M, "Pencarian tanpa hasil", "search = zzzznothing", "200, daftar kosong", t)


def t():
    s, js = call("GET", "/products?category=dress")
    cats = {p["category"]["slug"] for p in js["data"]}
    return s == 200 and cats == {"dress"}, f"{len(js['data'])} produk, kategori {sorted(cats)}"
tc("TC-CAT-03", M, "Filter kategori", "category = dress", "Semua produk berkategori Dress", t)


def t():
    s, js = call("GET", "/products?sort=price_asc&per_page=48")
    prices = [p["effective_price"] for p in js["data"]]
    return s == 200 and prices == sorted(prices), f"Rp{prices[0]:,} … Rp{prices[-1]:,}".replace(",", ".")
tc("TC-CAT-04", M, "Urutkan harga termurah", "sort = price_asc", "Harga efektif naik", t)


def t():
    s, js = call("GET", f"/products/{blouse['slug']}")
    d = js["data"]
    return s == 200 and d["sku"] and d["sizes"], f"HTTP {s}, SKU {d['sku']}, ukuran {', '.join(d['sizes'])}"
tc("TC-CAT-05", M, "Detail produk", f"GET /products/{blouse['slug']}", "Harga, stok, SKU, varian tampil", t)


def t():
    st = blouse["stock"]
    s, js = call("POST", "/cart/quote", {"items": [{"product_id": blouse["id"], "quantity": st + 5, "size": "M", "color": blouse["colors"][0] if blouse["colors"] else None}]})
    js = js.get("data", js)
    err = js["lines"][0].get("error") if s == 200 else msg(js)
    return s == 200 and js.get("valid") is False and err, f'valid={js.get("valid")}, "{err}"'
tc("TC-CAT-06", M, "Jumlah melebihi stok", "qty = stok + 5", "Baris diberi error, valid = false", t)


def t():
    s, js = call("POST", "/cart/quote", {"items": [{"product_id": blouse["id"], "quantity": 1, "size": "XXL"}]})
    js = js.get("data", js)
    err = js["lines"][0].get("error") if s == 200 else msg(js)
    return s == 200 and js.get("valid") is False and err, f'"{err}"'
tc("TC-CAT-07", M, "Varian tidak tersedia", "size = XXL", "Error pilihan ukuran", t)


def t():
    s, js = call("POST", "/cart/quote", {"items": [{"product_id": blouse["id"], "quantity": 3, "size": "M", "color": blouse["colors"][0] if blouse["colors"] else None}]})
    js = js.get("data", js)
    exp = 3 * blouse["effective_price"]
    return s == 200 and js["subtotal"] == exp and js["total"] == exp + js["shipping_cost"], \
        f"Subtotal Rp{js['subtotal']:,}; ongkir Rp{js['shipping_cost']:,}; total Rp{js['total']:,}".replace(",", ".")
tc("TC-CAT-08", M, "Hitung ulang total", "3 × harga efektif", "Subtotal = 3 × harga, ongkir Rp15.000", t)

M = "Checkout dan Pesanan"
item = lambda q=2: [{"product_id": blouse["id"], "quantity": q, "size": "M", "color": blouse["colors"][0] if blouse["colors"] else None}]


def t():
    before = stock_of(blouse["id"])
    s, js = call("POST", "/account/orders", {"items": item(2), "shipping_address": "Jl. Sudirman No. 15, Jakarta", "payment_method": "transfer"}, token=rina)
    after = stock_of(blouse["id"])
    d = (js or {}).get("data") or {}
    state["rina_order"] = d.get("id")
    ok = s == 201 and d.get("status") == "processing" and d.get("payment_status") == "paid" and str(d.get("payment_reference", "")).startswith("VA-") and after == before - 2
    return ok, f"HTTP {s}; {d.get('order_number')}; {d.get('status')}/{d.get('payment_status')}; {d.get('payment_reference')}; stok {before}→{after}"
tc("TC-CHK-01", M, "Checkout transfer bank", "2 item, metode transfer", "201, Diproses/Sudah Bayar, referensi VA-, stok berkurang 2", t)


def t():
    s, js = call("POST", "/account/orders", {"items": item(1), "shipping_address": "Jl. Sudirman No. 15, Jakarta", "payment_method": "cod"}, token=rina)
    d = (js or {}).get("data") or {}
    state["cod_order"] = d.get("id")
    return s == 201 and d.get("status") == "pending" and d.get("payment_status") == "unpaid" and not d.get("payment_reference"), \
        f"HTTP {s}; {d.get('order_number')}; {d.get('status')}/{d.get('payment_status')}"
tc("TC-CHK-02", M, "Checkout COD", "1 item, metode cod", "201, Menunggu/Belum Bayar, tanpa referensi", t)


def t():
    s, js = call("POST", "/account/orders", {"items": item(1), "shipping_address": "pendek", "payment_method": "cod"}, token=rina)
    return s == 422 and "shipping_address" in (js.get("errors") or {}), f'HTTP {s}, "{msg(js)}"'
tc("TC-CHK-03", M, "Alamat terlalu pendek", 'shipping_address = "pendek"', "422 pada field alamat", t)


def t():
    s, js = call("GET", "/account/orders", token=rina)
    ids = [o["id"] for o in js["data"]]
    return s == 200 and state["rina_order"] in ids, f"HTTP {s}, {len(ids)} pesanan, pesanan baru tercantum: {state['rina_order'] in ids}"
tc("TC-CHK-04", M, "Riwayat pesanan", "GET /account/orders", "Pesanan milik sendiri tampil", t)


def t():
    s, js = call("GET", f"/account/orders/{state['rina_order']}", token=rina)
    d = js.get("data") or {}
    return s == 200 and d.get("items"), f"HTTP {s}, {len(d.get('items') or [])} item"
tc("TC-CHK-05", M, "Detail pesanan sendiri", "GET /account/orders/{id}", "200, item dan timeline tampil", t)

M = "Profil, Validasi, dan Keamanan"


def t():
    s, js = call("PUT", "/account/profile", {"name": "Rina Wijaya", "phone": "081234567890", "address": "Jl. Sudirman No. 15, Jakarta"}, token=rina)
    return s == 200, f"HTTP {s}"
tc("TC-PRO-01", M, "Memperbarui profil", "Ubah nama, No. HP, alamat", "200, data tersimpan", t)


def t():
    s, js = call("PUT", "/account/password", {"current_password": "salah", "password": "Baru12345", "password_confirmation": "Baru12345"}, token=rina)
    return s == 422 and "current_password" in (js.get("errors") or {}), f'HTTP {s}, "{msg(js)}"'
tc("TC-PRO-02", M, "Password lama salah", "current_password = salah", "422 pada field password lama", t)


def t():
    s, js = call("GET", f"/account/orders/{state['rina_order']}", token=ahmad)
    return s == 404, f"HTTP {s}"
tc("TC-PRO-03", M, "Membuka pesanan pelanggan lain", "Ahmad membuka pesanan milik Rina", "404 (data tidak bocor)", t)


def t():
    s, js = call("POST", "/account/orders", {"items": item(1), "shipping_address": "Jl. Sudirman No. 15, Jakarta", "payment_method": "cod"}, token=admin)
    return s == 403, f"HTTP {s}"
tc("TC-PRO-04", M, "Admin memakai checkout pelanggan", "POST /account/orders dengan token admin", "403", t)


def t():
    s, js = call("GET", "/admin/dashboard", token=rina)
    return s == 403, f"HTTP {s}"
tc("TC-PRO-05", M, "Pelanggan membuka panel admin", "GET /admin/dashboard dengan token pelanggan", "403", t)

M = "Dashboard dan Kategori"


def t():
    s, js = call("GET", "/admin/dashboard", token=admin)
    keys = sorted((js.get("data") or {}).keys()) if isinstance(js, dict) else []
    return s == 200 and keys, f"HTTP {s}, bagian: {', '.join(keys)}"
tc("TC-DSH-01", M, "Membuka dashboard", "GET /admin/dashboard", "200, statistik, pesanan terbaru, stok menipis", t)


def t():
    s, js = call("POST", "/admin/categories", {"name": f"Kategori Uji {UNIQ}", "is_active": True}, token=admin)
    d = js.get("data") or {}
    state["cat"] = d.get("id")
    return s == 201 and d.get("slug"), f"HTTP {s}, slug {d.get('slug')}"
tc("TC-DSH-02", M, "Menambah kategori", f"Nama Kategori Uji {UNIQ}", "201, slug dibuat otomatis", t)


def t():
    cat = next(p["category"]["id"] for p in products if p["category"]["slug"] == "aksesoris")
    s, js = call("DELETE", f"/admin/categories/{cat}", token=admin)
    return s == 409, f'HTTP {s}, "{msg(js)}"'
tc("TC-DSH-03", M, "Hapus kategori berisi produk", "DELETE kategori Aksesoris", "409", t)


def t():
    s, js = call("DELETE", f"/admin/categories/{state['cat']}", token=admin)
    return s == 204, f"HTTP {s}"
tc("TC-DSH-04", M, "Hapus kategori kosong", "DELETE kategori uji", "204", t)

M = "Produk"
cat_id = blouse["category"]["id"]


def t():
    s, js = call("POST", "/admin/products", {"name": "Produk Uji", "category_id": cat_id, "sku": f"UJI-{UNIQ}", "price": 100000, "sale_price": 90000, "stock": 10, "is_active": True, "is_featured": False}, token=admin)
    d = js.get("data") or {}
    state["prod"] = d.get("id")
    return s == 201 and d.get("slug"), f'HTTP {s}, slug "{d.get("slug")}"'
tc("TC-PRD-01", M, "Tambah produk valid", f"SKU UJI-{UNIQ}, harga 100.000, diskon 90.000", "201, slug dibuat otomatis", t)


def t():
    s, js = call("POST", "/admin/products", {"name": "Produk Salah", "category_id": cat_id, "sku": f"UJI2-{UNIQ}", "price": 100000, "sale_price": 120000, "stock": 1, "is_active": True, "is_featured": False}, token=admin)
    return s == 422 and "sale_price" in (js.get("errors") or {}), f'HTTP {s}, "{msg(js)}"'
tc("TC-PRD-02", M, "Harga diskon ≥ harga normal", "price 100.000, sale_price 120.000", "422 pesan harga diskon", t)


def t():
    s, js = call("PUT", f"/admin/products/{state['prod']}", {"name": "Produk Uji Edit", "category_id": cat_id, "sku": f"UJI-{UNIQ}", "price": 110000, "stock": 10, "is_active": True, "is_featured": False}, token=admin)
    d = js.get("data") or {}
    return s == 200 and d.get("price") == 110000, f"HTTP {s}, harga {d.get('price')}"
tc("TC-PRD-03", M, "Mengubah produk", "Harga menjadi 110.000", "200, harga tersimpan", t)


def t():
    s, js = call("DELETE", f"/admin/products/{blouse['id']}", token=admin)
    return s == 409, f'HTTP {s}, "{msg(js)}"'
tc("TC-PRD-04", M, "Hapus produk yang pernah dipesan", "DELETE Blouse Floral Premium", "409, sarankan nonaktifkan", t)

M = "Pelanggan"


def t():
    s, js = call("POST", "/admin/customers", {"name": "Pelanggan Uji", "email": f"cust.{UNIQ}@example.test", "password": "Rahasia123"}, token=admin)
    d = js.get("data") or {}
    state["cust"] = d.get("id")
    return s == 201, f"HTTP {s}, ID {d.get('id')}"
tc("TC-CUS-01", M, "Tambah pelanggan", f"cust.{UNIQ}@example.test", "201, role customer", t)


def t():
    s, js = call("POST", "/admin/customers", {"name": "Dup", "email": f"cust.{UNIQ}@example.test", "password": "Rahasia123"}, token=admin)
    return s == 422, f'HTTP {s}, "{msg(js)}"'
tc("TC-CUS-02", M, "Email pelanggan duplikat", "email yang sama", "422 pada field email", t)


def t():
    s, js = call("GET", "/admin/customers?search=rina", token=admin)
    rid = js["data"][0]["id"]
    s, js = call("DELETE", f"/admin/customers/{rid}", token=admin)
    return s == 409, f'HTTP {s}, "{msg(js)}"'
tc("TC-CUS-03", M, "Hapus pelanggan yang punya pesanan", "DELETE Rina", "409", t)

M = "Pesanan"


def t():
    s, js = call("GET", "/admin/customers?search=ahmad", token=admin)
    uid = js["data"][0]["id"]
    before = stock_of(blouse["id"])
    s, js = call("POST", "/admin/orders", {"user_id": uid, "items": item(2), "payment_method": "transfer", "shipping_address": "Jl. Gatot Subroto No. 8, Bandung"}, token=admin)
    d = js.get("data") or {}
    state["manual"] = d.get("id")
    after = stock_of(blouse["id"])
    return s == 201 and after == before - 2 and d.get("status") == "pending", f"HTTP {s}; {d.get('order_number')}; {d.get('status')}; stok {before}→{after}"
tc("TC-ORD-01", M, "Pesanan manual", "2 unit untuk Ahmad", "201, Menunggu, stok berkurang 2", t)


def t():
    s, js = call("PATCH", f"/admin/orders/{state['manual']}/status", {"status": "shipped"}, token=admin)
    return s == 409, f'HTTP {s}, "{msg(js)}"'
tc("TC-ORD-02", M, "Status melompati tahapan", "Menunggu → Dikirim", "409", t)


def t():
    before = stock_of(blouse["id"])
    s, js = call("PATCH", f"/admin/orders/{state['manual']}/status", {"status": "cancelled"}, token=admin)
    after = stock_of(blouse["id"])
    return s == 200 and after == before + 2, f"HTTP {s}; stok {before}→{after}"
tc("TC-ORD-03", M, "Membatalkan pesanan", "Menunggu → Dibatalkan", "Stok kembali sebanyak item", t)


def t():
    s, js = call("PATCH", f"/admin/orders/{state['rina_order']}/payment", {"payment_status": "refunded"}, token=admin)
    return s == 409, f'HTTP {s}, "{msg(js)}"'
tc("TC-ORD-04", M, "Refund pesanan yang tidak batal", "Sudah Bayar → Dikembalikan", "409", t)


def t():
    oid = state["cod_order"]
    seq = []
    for st in ["processing", "shipped", "completed"]:
        s, js = call("PATCH", f"/admin/orders/{oid}/status", {"status": st}, token=admin)
        seq.append(s)
    d = js.get("data") or {}
    return seq == [200, 200, 200] and d.get("payment_status") == "paid", f"HTTP {seq}; {d.get('status')}/{d.get('payment_status')}"
tc("TC-ORD-05", M, "Menyelesaikan pesanan COD", "Menunggu → Diproses → Dikirim → Selesai", "Selesai, pembayaran otomatis Sudah Bayar", t)


def t():
    s, js = call("DELETE", f"/admin/orders/{state['rina_order']}", token=admin)
    return s == 409, f'HTTP {s}, "{msg(js)}"'
tc("TC-ORD-06", M, "Hapus pesanan aktif", "DELETE pesanan berstatus Diproses", "409", t)

M = "Laporan"


def t():
    s, js = call("GET", "/admin/reports?period=monthly", token=admin)
    sm = (js.get("data") or {}).get("summary") or {}
    return s == 200 and sm, f"HTTP {s}; " + "; ".join(f"{k} {v}" for k, v in list(sm.items())[:3])
tc("TC-REP-01", M, "Laporan bulan ini", "period = monthly", "200, ringkasan pesanan Sudah Bayar", t)


def t():
    s, js = call("GET", "/admin/reports?period=weekly", token=admin)
    return s == 422, f"HTTP {s}"
tc("TC-REP-02", M, "Periode tidak dikenal", "period = weekly", "422", t)


def t():
    s, body = call("GET", "/admin/reports/export?period=monthly", token=admin, raw=True)
    return s == 200 and body[:2] == b"PK", f"HTTP {s}; {len(body):,} byte; signature {body[:2]!r}".replace(",", ".")
tc("TC-REP-03", M, "Ekspor Excel", "GET /admin/reports/export?period=monthly", "200, file .xlsx (signature PK)", t)

passed = sum(r["status"] == "Lulus" for r in results)
json.dump({"label": LABEL, "base_url": BASE, "timestamp": datetime.now().isoformat(timespec="seconds"),
           "total": len(results), "passed": passed, "failed": len(results) - passed, "results": results},
          open(OUT, "w"), ensure_ascii=False, indent=2)
print(f"\n{LABEL}: {passed}/{len(results)} lulus")
