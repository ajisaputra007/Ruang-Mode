import requests, sys, json
sys.stdout.reconfigure(encoding="utf-8")
queries = [
    ("Rahayu Day e-commerce adoption SMEs Indonesia", "Rahayu Day 2017"),
    ("Subecz e-commerce 2021", "Subecz 2021"),
    ("Nasution Maulana 2024 e-commerce", "Nasution Maulana 2024"),
    ("Puji Engraini 2021 e-commerce", "Puji Engraini 2021"),
    ("Hamzah 2025 e-commerce", "Hamzah 2025"),
    ("Azkia 2025 e-commerce", "Azkia 2025"),
]
for q, label in queries:
    print("=" * 30, label)
    try:
        r = requests.get("https://api.crossref.org/works", params={"query": q, "rows": 5}, timeout=30)
        items = r.json()["message"]["items"]
        for it in items:
            title = (it.get("title") or [""])[0]
            authors = "; ".join((a.get("family", "") + ", " + a.get("given", "")) for a in it.get("author", []))
            year = None
            for k in ("published-print", "published-online", "issued"):
                if it.get(k) and it[k].get("date-parts"):
                    year = it[k]["date-parts"][0][0]
                    break
            print(f"- {title} | {authors} | {year} | {it.get('container-title', [''])[0]} | {it.get('DOI')}")
    except Exception as e:
        print("ERR", e)
