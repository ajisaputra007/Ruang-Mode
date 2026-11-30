import requests, sys
sys.stdout.reconfigure(encoding="utf-8")
queries = [
    {"query.author": "Azkia", "query.bibliographic": "e-commerce", "filter": "from-pub-date:2025-01-01,until-pub-date:2025-12-31", "rows": 10},
    {"query.author": "Nasution", "query.bibliographic": "e-commerce", "filter": "from-pub-date:2024-01-01,until-pub-date:2024-12-31", "rows": 10},
    {"query.bibliographic": "Azkia e-commerce 2025", "rows": 10},
    {"query.bibliographic": "Nasution Maulana e-commerce 2024", "rows": 10},
]
for q in queries:
    print("=" * 40, q)
    r = requests.get("https://api.crossref.org/works", params=q, timeout=30)
    for it in r.json()["message"]["items"]:
        title = (it.get("title") or [""])[0]
        authors = "; ".join((a.get("family", "") + ", " + a.get("given", "")) for a in it.get("author", []))
        year = None
        for k in ("published-print", "published-online", "issued"):
            if it.get(k) and it[k].get("date-parts"):
                year = it[k]["date-parts"][0][0]
                break
        print(f"- {title} | {authors} | {year} | {it.get('container-title', [''])[0]} | {it.get('DOI')}")
