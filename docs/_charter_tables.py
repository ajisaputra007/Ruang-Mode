import sys
from docx import Document
sys.stdout.reconfigure(encoding="utf-8")
d = Document("docs/Project-Charter-Ruang-Mode.docx")
for ti, t in enumerate(d.tables):
    print("=" * 20, "TABLE", ti, "rows", len(t.rows), "cols", len(t.columns))
    for row in t.rows[:12]:
        cells = []
        for c in row.cells:
            txt = " ".join(c.text.split())
            cells.append(txt[:80])
        print(" | ".join(cells))
        if len(t.rows) > 12:
            print("...")
