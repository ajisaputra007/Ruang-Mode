"""Mencari nomor halaman setiap judul di PDF hasil render, untuk DAFTAR ISI.

Pakai: python3 toc_pages.py makalah.pdf build/headings.json pages.json
Nomor halaman dibaca dari footer (pojok kanan bawah) halaman tempat judul
pertama kali muncul sebagai teks tebal, setelah halaman DAFTAR ISI.
"""
import json
import sys

import pymupdf

pdf, headings, out = sys.argv[1:4]
doc = pymupdf.open(pdf)
heads = json.load(open(headings))


def lines(page):
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"]).strip()
            if t:
                yield t, l


def label(page):
    h = page.rect.height
    nums = [t for t, l in lines(page) if l["bbox"][1] > h - 72 and t.strip().isalnum()]
    return nums[-1] if nums else None


norm = lambda s: " ".join(s.replace("–", "-").split())
toc_page = next(i for i, p in enumerate(doc) if any(norm(t) == "DAFTAR ISI" for t, _ in lines(p)))
result, missing = {}, []
for h in heads:
    want = norm(h["text"])
    if want == "DAFTAR ISI":
        result[h["key"]] = label(doc[toc_page]); continue
    start = 1 if want == "KATA PENGANTAR" else toc_page + 1
    for i in range(start, len(doc)):
        if any(norm(t).startswith(want) and any("Bold" in s["font"] for s in l["spans"]) for t, l in lines(doc[i])):
            result[h["key"]] = label(doc[i]); break
    else:
        missing.append(h["text"])
json.dump(result, open(out, "w"), indent=1)
print(f"{len(result)} judul ditemukan; hilang: {missing}")
