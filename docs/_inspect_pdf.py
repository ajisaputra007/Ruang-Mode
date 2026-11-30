import sys
from pathlib import Path

import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
pdf = pymupdf.open("Laporan-Tugas-Akhir-Ruang-Mode.pdf")
print("pages", pdf.page_count)
for i in range(min(12, pdf.page_count)):
    text = pdf[i].get_text()
    print("=" * 30, "PAGE", i + 1)
    print(text[:3000])
