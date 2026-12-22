"""Smoke test: is the API usable at all in this environment? Records raw status and JSON validity."""
import json, sys, urllib.request, urllib.error
from datetime import datetime

BASE, OUT, LABEL = sys.argv[1].rstrip("/") + "/api/v1", sys.argv[2], sys.argv[3]


def hit(method, path, body=None, expect=200):
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(BASE + path, data=data, method=method, headers={"Accept": "application/json", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            code, raw = r.status, r.read()
    except urllib.error.HTTPError as e:
        code, raw = e.code, e.read()
    try:
        json.loads(raw); valid = True
    except ValueError:
        valid = False
    starts = raw[:40].decode("utf-8", "replace").replace("\n", " ").strip()
    ok = code == expect and valid
    return {"request": f"{method} {path}", "expected": f"HTTP {expect}, body JSON valid", "actual": f"HTTP {code}, JSON {'valid' if valid else 'tidak valid'}; awal body: {starts!r}", "status": "Lulus" if ok else "Gagal"}


rows = [
    hit("GET", "/categories"),
    hit("GET", "/products"),
    hit("GET", "/products/blouse-floral-premium"),
    hit("POST", "/auth/login", {"email": "rina@email.com", "password": "password"}),
    hit("GET", "/auth/me", expect=401),
    hit("POST", "/cart/quote", {"items": [{"product_id": 1, "quantity": 1}]}),
]
for r in rows:
    print(r["status"], r["request"], "->", r["actual"])
p = sum(r["status"] == "Lulus" for r in rows)
json.dump({"label": LABEL, "timestamp": datetime.now().isoformat(timespec="seconds"), "total": len(rows), "passed": p, "failed": len(rows) - p, "results": rows}, open(OUT, "w"), ensure_ascii=False, indent=2)
print(f"{LABEL}: {p}/{len(rows)} lulus")
