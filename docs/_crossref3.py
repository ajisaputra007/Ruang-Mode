import requests, sys, json
sys.stdout.reconfigure(encoding="utf-8")
dois = [
    "10.1007/s40821-016-0044-6",
    "10.47833/2021.1.csc.006",
    "10.37859/coscitech.v2i1.2196",
    "10.61132/menawan.v3i1.1223",
    "10.51903/pixel.v18i2.3282",
    "10.55098/jit.v10i2.1436",
]
for doi in dois:
    try:
        r = requests.get(f"https://api.crossref.org/works/{doi}", timeout=30)
        if r.status_code != 200:
            print("ERR", doi, r.status_code)
            continue
        m = r.json()["message"]
        print("=" * 50)
        print("DOI:", doi)
        print("Title:", (m.get("title") or [""])[0])
        print("Authors:", "; ".join((a.get("family", "") + ", " + a.get("given", "")) for a in m.get("author", [])))
        print("Journal:", (m.get("container-title") or [""])[0])
        print("Volume:", m.get("volume"), "Issue:", m.get("issue"), "Pages:", m.get("page"))
        for k in ("published-print", "published-online", "issued"):
            if m.get(k) and m[k].get("date-parts"):
                print(k, m[k]["date-parts"][0])
        print("URL:", m.get("URL"))
    except Exception as e:
        print("ERR", doi, e)
