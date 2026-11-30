import requests, sys, re
sys.stdout.reconfigure(encoding="utf-8")
dois = [
    "10.1007/s40821-016-0044-6",
    "10.37859/coscitech.v2i1.2196",
    "10.61132/menawan.v3i1.1223",
    "10.51903/pixel.v18i2.3282",
    "10.54914/jit.v10i2.1436",
]
for d in dois:
    r = requests.get("https://api.crossref.org/works/" + d, timeout=30)
    m = r.json()["message"]
    print("=" * 40)
    print(d)
    print(re.sub("<[^>]+>", "", m.get("abstract", "(no abstract)"))[:1800])
