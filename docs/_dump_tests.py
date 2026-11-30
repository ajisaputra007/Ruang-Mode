import json, sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
d = json.load(open("docs/test-results.json", encoding="utf-8"))
print(Counter(x["group"] for x in d["results"]))
print()
for i, x in enumerate(d["results"]):
    print(f"{i+1:02d}|{x['group']}|{x['scenario']}|{x['testcase']}|{x['expected']}|{x['actual']}|{x['status']}")
