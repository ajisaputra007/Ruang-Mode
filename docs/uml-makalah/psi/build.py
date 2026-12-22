"""Render semua diagram PlantUML di psi/src menjadi PNG di psi/png.

Alur: PlantUML -> SVG -> pasca-proses -> PNG (cairosvg).

Pasca-proses:
1. Memaksa hitam-putih (isi abu-abu konektor PlantUML dijadikan putih).
2. Konektor huruf kecil, mis. `(a)`, adalah PENANDA titik merge.
   Penanda diganti merge node (belah ketupat kosong) dan diberi konektor
   masuk berhuruf besar sesuai baris `' merge a: A` di file .puml.
   Dengan begitu pasangan konektor sesuai UML 2.5.1: konektor keluar
   hanya punya edge masuk, konektor masuk hanya punya edge keluar menuju
   merge node.
3. Melaporkan ukuran huruf terkecil saat dicetak pada lebar 16 cm.

Pemakaian: python build.py [nama ...]
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import cairosvg

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
PNG = HERE / "png"
BUILD = HERE / "build"
JAR = os.environ.get("PLANTUML_JAR", "/tmp/claude-1000/s/133345379511/scratchpad/uml/plantuml.jar")

DPI_SCALE = 200 / 96          # skinparam dpi 200
TEXT_WIDTH_PX = 601           # 15,9 cm pada 96 dpi (margin 2,54 cm)
MAX_HEIGHT_PX = 880           # 698 pt area teks dikurangi keterangan gambar
MIN_PT = 8.0

NUM = r"-?\d+(?:\.\d+)?"


def run_plantuml(files):
    BUILD.mkdir(exist_ok=True)
    subprocess.run(["java", "-jar", JAR, "-tsvg", "-o", str(BUILD), *map(str, files)], check=True)


# ---------- identifikasi huruf konektor ----------
def glyph_key(path_d, cx, cy):
    nums = [float(n) for n in re.findall(NUM, path_d)]
    out = []
    for i in range(0, len(nums) - 1, 2):
        out.append((round(nums[i] - cx), round(nums[i + 1] - cy)))
    return tuple(out[:12])


_REF = None


def reference_glyphs():
    global _REF
    if _REF is not None:
        return _REF
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    ref = BUILD / "_glyphs.puml"
    BUILD.mkdir(exist_ok=True)
    body = "\n".join(f"({c})\ndetach" for c in letters)
    ref.write_text(f"@startuml _glyphs\n!include {SRC}/style.iuml\nstart\n{body}\n@enduml\n")
    subprocess.run(["java", "-jar", JAR, "-tsvg", str(ref)], check=True)
    svg = (BUILD / "_glyphs.svg").read_text()
    found = connectors(svg)
    assert len(found) == len(letters), (len(found), len(letters))
    _REF = {}
    for (cx, cy, _r, _start, _end, d), c in zip(sorted(found, key=lambda f: f[1]), letters):
        _REF[glyph_key(d, cx, cy)] = c
    return _REF


def connectors(svg):
    """(cx, cy, r, start, end, path_d) setiap konektor PlantUML."""
    out = []
    pat = re.compile(
        r'<ellipse cx="(' + NUM + r')" cy="(' + NUM + r')" rx="(' + NUM + r')" ry="' + NUM
        + r'" fill="#F1F1F1"[^>]*/>(<path d="([^"]+)"[^>]*/>)')
    for m in pat.finditer(svg):
        out.append((float(m.group(1)), float(m.group(2)), float(m.group(3)), m.start(), m.end(), m.group(5)))
    return out


# ---------- kotak pembatas untuk cek ruang kosong ----------
def boxes(svg):
    bx = []
    for m in re.finditer(r'<rect x="(' + NUM + r')" y="(' + NUM + r')" width="(' + NUM + r')" height="(' + NUM + r')"([^>]*)>', svg):
        x, y, w, h = map(float, m.group(1, 2, 3, 4))
        if 'fill="none" style="stroke:none' in m.group(5):
            continue  # area judul swimlane (tak terlihat)
        if w > 2000 or h > 2000:
            continue
        bx.append((x, y, x + w, y + h))
    for m in re.finditer(r'<polygon points="([^"]+)"', svg):
        n = [float(v) for v in re.findall(NUM, m.group(1))]
        xs, ys = n[0::2], n[1::2]
        bx.append((min(xs), min(ys), max(xs), max(ys)))
    for m in re.finditer(r'<ellipse cx="(' + NUM + r')" cy="(' + NUM + r')" rx="(' + NUM + r')" ry="(' + NUM + r')"', svg):
        cx, cy, rx, ry = map(float, m.group(1, 2, 3, 4))
        bx.append((cx - rx, cy - ry, cx + rx, cy + ry))
    for m in re.finditer(r'<text x="(' + NUM + r')" y="(' + NUM + r')"[^>]*font-size="(' + NUM + r')"[^>]*textLength="(' + NUM + r')"', svg):
        x, y, fs, tl = map(float, m.group(1, 2, 3, 4))
        bx.append((x, y - fs, x + tl, y + fs * 0.3))
    for m in re.finditer(r'<text x="(' + NUM + r')" y="(' + NUM + r')"[^>]*textLength="(' + NUM + r')"[^>]*font-size="(' + NUM + r')"', svg):
        x, y, tl, fs = map(float, m.group(1, 2, 3, 4))
        bx.append((x, y - fs, x + tl, y + fs * 0.3))
    lines = []
    for m in re.finditer(r'<line x1="(' + NUM + r')" y1="(' + NUM + r')" x2="(' + NUM + r')" y2="(' + NUM + r')"', svg):
        lines.append(tuple(map(float, m.group(1, 2, 3, 4))))
    return bx, lines


def region_free(region, bx, lines, ignore):
    x0, y0, x1, y1 = region
    for b in bx:
        if b == ignore:
            continue
        if b[0] < x1 and b[2] > x0 and b[1] < y1 and b[3] > y0:
            return False
    for (a, b, c, d) in lines:
        lx0, lx1 = sorted((a, c))
        ly0, ly1 = sorted((b, d))
        if lx0 <= x1 and lx1 >= x0 and ly0 <= y1 and ly1 >= y0:
            return False
    return True


def arrow_head(x, y, direction):
    """Kepala panah gaya PlantUML; ujung di (x, y)."""
    s = 1.0
    if direction == "right":
        pts = [(x - 20.83 * s, y - 8.33), (x, y), (x - 20.83 * s, y + 8.33), (x - 12.5 * s, y)]
    else:
        pts = [(x + 20.83 * s, y - 8.33), (x, y), (x + 20.83 * s, y + 8.33), (x + 12.5 * s, y)]
    p = ",".join(f"{a:.3f},{b:.3f}" for a, b in pts + [pts[0]])
    return f'<polygon points="{p}" fill="#000" style="stroke:#000;stroke-width:2.083;stroke-linejoin:miter;stroke-miterlimit:10;"/>'


def letter_svg(cx, cy, letter):
    return (f'<text x="{cx:.3f}" y="{cy + 9.5:.3f}" fill="#000" font-size="27.083" text-anchor="middle" '
            f"font-family=\"'Liberation Sans'\">{letter}</text>")


def postprocess(name, svg, puml_text):
    merges = {}
    for m in re.finditer(r"^'\s*merge\s+([a-z])\s*:\s*([A-Z ]+)$", puml_text, re.M):
        merges[m.group(1)] = m.group(2).split()
    ref = reference_glyphs()
    found = connectors(svg)
    bx, lines = boxes(svg)
    pieces, last, extra = [], 0, []
    used = set()
    for cx, cy, r, start, end, d in found:
        letter = ref.get(glyph_key(d, cx, cy))
        if letter is None:
            raise SystemExit(f"{name}: huruf konektor tidak dikenali di ({cx},{cy})")
        pieces.append(svg[last:start])
        last = end
        if letter.isupper():
            pieces.append(
                f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r}" fill="#FFFFFF" style="stroke:#000;stroke-width:1.042;"/>'
                + letter_svg(cx, cy, letter))
            continue
        if letter not in merges:
            raise SystemExit(f"{name}: penanda ({letter}) tanpa baris \"' merge {letter}: ...\"")
        used.add(letter)
        h = r  # sudut belah ketupat tepat di ujung panah masuk/keluar
        pieces.append(
            f'<polygon points="{cx},{cy - h},{cx + h},{cy},{cx},{cy + h},{cx - h},{cy},{cx},{cy - h}" fill="#FFF" '
            'style="stroke:#000;stroke-width:1.042;stroke-linejoin:miter;stroke-miterlimit:10;"/>')
        own = (cx - r, cy - r, cx + r, cy + r)
        sides = ["left", "right"]
        for conn in merges[letter]:
            placed = False
            for side in list(sides):
                gap = 62.5
                ccx = cx - h - gap - r if side == "left" else cx + h + gap + r
                region = (min(ccx - r, cx - h) - 4, cy - r - 4, max(ccx + r, cx + h) + 4, cy + r + 4)
                region = (region[0], region[1], cx - h - 1, region[3]) if side == "left" else (cx + h + 1, region[1], region[2], region[3])
                if not region_free(region, bx, lines, own):
                    continue
                sides.remove(side)
                if side == "left":
                    x_from, x_to = ccx + r, cx - h
                    head = arrow_head(x_to, cy, "right")
                else:
                    x_from, x_to = ccx - r, cx + h
                    head = arrow_head(x_to, cy, "left")
                extra.append(
                    f'<ellipse cx="{ccx:.3f}" cy="{cy}" rx="{r}" ry="{r}" fill="#FFFFFF" style="stroke:#000;stroke-width:1.042;"/>'
                    + letter_svg(ccx, cy, conn)
                    + f'<line x1="{x_from:.3f}" y1="{cy}" x2="{x_to:.3f}" y2="{cy}" style="stroke:#000;stroke-width:2.083;"/>'
                    + head)
                placed = True
                break
            if not placed:
                raise SystemExit(f"{name}: tidak ada ruang kosong untuk konektor {conn} di merge ({letter})")
    pieces.append(svg[last:])
    svg = "".join(pieces)
    missing = set(merges) - used
    if missing:
        raise SystemExit(f"{name}: baris merge {sorted(missing)} tanpa penanda di diagram")
    if extra:
        svg = svg.replace("</g></svg>", "".join(extra) + "</g></svg>")
    # hitam-putih
    svg = re.sub(r'#(181818|222222|222|383838)\b', "#000", svg)
    svg = svg.replace("#F1F1F1", "#FFFFFF")
    # cairosvg mengabaikan text-decoration: garis bawah (anggota static) digambar manual
    def _ul(m):
        x, y, fs, tl = map(float, m.group(1, 2, 3, 4))
        return m.group(0) + f'<line x1="{x:.3f}" y1="{y + fs * 0.2:.3f}" x2="{x + tl:.3f}" y2="{y + fs * 0.2:.3f}" style="stroke:#000;stroke-width:1.5;"/>'
    svg = re.sub(r'<text x="(' + NUM + r')" y="(' + NUM + r')"[^>]*?font-size="(' + NUM + r')"[^>]*?textLength="(' + NUM + r')"[^>]*?text-decoration="underline"[^>]*>[^<]*</text>', _ul, svg)
    if 'data-diagram-type="SEQUENCE"' in svg:
        svg = knockout_lifelines(svg)
    else:
        svg = place_boundary_titles(svg)
        svg = place_interface_labels(svg)
    colors = set(re.findall(r'(?:fill|stroke|color)[=:]"?(#[0-9A-Fa-f]{3,8})', svg))
    bad = {c for c in colors if c.upper() not in {"#000", "#000000", "#FFF", "#FFFFFF", "#FFFFFF00"}}
    if bad:
        raise SystemExit(f"{name}: warna non hitam-putih {sorted(bad)}")
    return svg


def knockout_lifelines(svg):
    """Sequence diagram: putuskan garis lifeline putus-putus di bawah label teks.

    Potongan putih disisipkan tepat setelah garis lifeline, sehingga activation
    bar, panah, dan frame yang digambar sesudahnya tetap utuh; hanya garis
    putus-putus yang berhenti sebentar di belakang label.
    """
    texts = []
    for m in re.finditer(r'<text x="(' + NUM + r')" y="(' + NUM + r')"[^>]*?font-size="(' + NUM + r')"[^>]*?textLength="(' + NUM + r')"', svg):
        x, y, fs, tl = map(float, m.group(1, 2, 3, 4))
        texts.append((x - 3, y - fs * 0.85, x + tl + 3, y + fs * 0.25))
    pat = re.compile(r'(<line x1="(' + NUM + r')" y1="(' + NUM + r')" x2="(' + NUM + r')" y2="(' + NUM + r')" '
                     r'style="stroke:#000;stroke-width:1\.042;stroke-dasharray:[^"]*"/>)')

    def cut(m):
        x1, y1, x2, y2 = map(float, m.group(2, 3, 4, 5))
        if abs(x1 - x2) > 0.01:
            return m.group(1)
        out = [m.group(1)]
        for (a, b, c, d) in texts:
            if a < x1 < c and b < y2 and d > y1:
                out.append(f'<rect x="{x1 - 2.5:.3f}" y="{b:.3f}" width="5" height="{d - b:.3f}" fill="#FFF" style="stroke:none;"/>')
        return "".join(out)

    svg = pat.sub(cut, svg)

    # Label (mis. guard fragmen) yang menimpa activation bar: gambar ulang di
    # atas bar dengan latar putih agar teks tidak dicoret garis bar.
    bars = [tuple(map(float, m.group(1, 2, 3, 4))) for m in re.finditer(
        r'<rect x="(' + NUM + r')" y="(' + NUM + r')" width="(' + NUM + r')" height="(' + NUM + r')" '
        r'fill="#FFF" style="stroke:#000;stroke-width:2\.083;"/>', svg) if float(m.group(3)) < 40]
    over = []
    for m in re.finditer(r'<text x="(' + NUM + r')" y="(' + NUM + r')"[^>]*?font-size="(' + NUM + r')"[^>]*?textLength="(' + NUM + r')"[^>]*>[^<]*</text>', svg):
        x, y, fs, tl = map(float, m.group(1, 2, 3, 4))
        a, b, c, d = x - 3, y - fs * 0.85, x + tl + 3, y + fs * 0.25
        if any(bx < c and bx + bw > a and by < d and by + bh > b for bx, by, bw, bh in bars):
            over.append(f'<rect x="{a:.3f}" y="{b:.3f}" width="{c - a:.3f}" height="{d - b:.3f}" fill="#FFF" style="stroke:none;"/>' + m.group(0))
    if over:
        i = svg.rfind("</g>")
        svg = svg[:i] + "".join(over) + svg[i:]
    return svg


def _bez(p0, p1, p2, p3, n=12):
    pts = []
    for i in range(n + 1):
        t = i / n
        a = (1 - t) ** 3; b = 3 * (1 - t) ** 2 * t; c = 3 * (1 - t) * t * t; d = t ** 3
        pts.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return pts


def segments(svg):
    """Semua ruas garis yang tergambar (path M/L/C, line, polyline, polygon)."""
    segs = []
    for m in re.finditer(r'<path d="([^"]*)"([^>]*)>', svg):
        if 'stroke:none' in m.group(2) or 'stroke:#FFF' in m.group(2):
            continue
        toks = re.findall(r'[MLCQZAHV]|' + NUM, m.group(1))
        i, cur, start, cmd = 0, None, None, None
        while i < len(toks):
            if toks[i] in "MLCQZAHV":
                cmd = toks[i]; i += 1
                if cmd == "Z" and cur and start:
                    segs.append((cur, start)); cur = start
                continue
            if cmd == "M":
                cur = start = (float(toks[i]), float(toks[i + 1])); i += 2; cmd = "L"
            elif cmd == "L":
                nxt = (float(toks[i]), float(toks[i + 1])); i += 2
                segs.append((cur, nxt)); cur = nxt
            elif cmd == "C":
                p = [float(t) for t in toks[i:i + 6]]; i += 6
                pts = _bez(cur, (p[0], p[1]), (p[2], p[3]), (p[4], p[5]))
                segs += list(zip(pts, pts[1:])); cur = pts[-1]
            elif cmd == "Q":
                i += 4
            elif cmd == "A":
                nxt = (float(toks[i + 5]), float(toks[i + 6])); i += 7
                mid = ((cur[0] + nxt[0]) / 2, (cur[1] + nxt[1]) / 2)
                segs.append((cur, nxt)); cur = nxt
            elif cmd in "HV":
                v = float(toks[i]); i += 1
                nxt = (v, cur[1]) if cmd == "H" else (cur[0], v)
                segs.append((cur, nxt)); cur = nxt
            else:
                i += 1
    for m in re.finditer(r'<line x1="(' + NUM + r')" y1="(' + NUM + r')" x2="(' + NUM + r')" y2="(' + NUM + r')"', svg):
        a, b, c, d = map(float, m.group(1, 2, 3, 4))
        segs.append(((a, b), (c, d)))
    for m in re.finditer(r'<poly(?:line|gon)[^>]*points="([^"]*)"', svg):
        v = [float(t) for t in re.findall(NUM, m.group(1))]
        pts = list(zip(v[0::2], v[1::2]))
        segs += list(zip(pts, pts[1:]))
    return segs


def _hit(seg, box):
    (x1, y1), (x2, y2) = seg
    a, b, c, d = box
    # Liang-Barsky
    dx, dy = x2 - x1, y2 - y1
    t0, t1 = 0.0, 1.0
    for pp, qq in ((-dx, x1 - a), (dx, c - x1), (-dy, y1 - b), (dy, d - y1)):
        if pp == 0:
            if qq < 0:
                return False
        else:
            t = qq / pp
            if pp < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def _overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def text_boxes(svg):
    out = []
    for m in re.finditer(r'<text x="(' + NUM + r')" y="(' + NUM + r')"[^>]*?font-size="(' + NUM + r')"[^>]*?textLength="(' + NUM + r')"[^>]*>([^<]*)</text>', svg):
        x, y, fs, tl = map(float, m.group(1, 2, 3, 4))
        out.append(((x + 1, y - fs * 0.72, x + tl - 1, y + fs * 0.18), m.group(5), m))
    return out


def collisions(svg):
    segs = segments(svg)
    tb = text_boxes(svg)
    out = [t for box, t, _ in tb if any(_hit(s, box) for s in segs)]
    for i in range(len(tb)):
        for j in range(i + 1, len(tb)):
            if _overlap(tb[i][0], tb[j][0]):
                out.append(tb[i][1] + "/" + tb[j][1])
    return out


def place_boundary_titles(svg):
    """Judul batas sistem (rectangle) dipindah ke posisi kiri/kanan atas bila ditabrak garis."""
    segs = segments(svg)
    for r in re.finditer(r'<rect x="(' + NUM + r')" y="(' + NUM + r')" width="(' + NUM + r')" height="(' + NUM + r')" fill="#FFF" style="stroke:#000;stroke-width:2\.083;" rx=', svg):
        rx, ry, rw, rh = map(float, r.group(1, 2, 3, 4))
        for box, text, m in text_boxes(svg):
            x, y = float(m.group(1)), float(m.group(2))
            tl = float(m.group(4))
            if not (rx < x < rx + rw and ry < y < ry + 45 and 'font-weight="700"' in m.group(0)):
                continue
            if not any(_hit(s, box) for s in segs):
                continue
            done = False
            for nx in [rx + 15 + k * 10 for k in range(int((rw - tl - 30) / 10) + 1)]:
                nb = (nx + 1, box[1], nx + tl - 1, box[3])
                if not any(_hit(s, nb) for s in segs):
                    svg = svg.replace(m.group(0), m.group(0).replace(f'x="{m.group(1)}"', f'x="{nx:.3f}"', 1), 1)
                    done = True
                    break
            if not done:  # cadangan: batas sistem diperpanjang, judul di pojok kiri bawah
                grow = 45.0
                ny = ry + rh + grow - 16
                new = m.group(0).replace(f'x="{m.group(1)}"', f'x="{rx + 18:.3f}"', 1).replace(f'y="{m.group(2)}"', f'y="{ny:.3f}"', 1)
                svg = svg.replace(m.group(0), new, 1)
                svg = svg.replace(r.group(0), r.group(0).replace(f'height="{r.group(4)}"', f'height="{rh + grow:.3f}"', 1), 1)
                hm = re.search(r'height:(\d+)px;', svg); svg = svg.replace(hm.group(0), f'height:{int(hm.group(1)) + int(grow)}px;', 1)
                hm = re.search(r'height="(' + NUM + r')px"', svg); svg = svg.replace(hm.group(0), f'height="{float(hm.group(1)) + grow:.3f}px"', 1)
                hm = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg); svg = svg.replace(hm.group(0), f'viewBox="0 0 {hm.group(1)} {int(hm.group(2)) + int(grow)}"', 1)
    return svg


def widen(svg, need):
    """Perlebar kanvas SVG bila ada teks yang dipindah melewati tepi kanan."""
    w = float(re.search(r'width="(' + NUM + r')px"', svg).group(1))
    if need <= w:
        return svg
    grow = need - w
    hm = re.search(r'width:(\d+)px;', svg); svg = svg.replace(hm.group(0), f'width:{int(int(hm.group(1)) + grow + 1)}px;', 1)
    hm = re.search(r'width="(' + NUM + r')px"', svg); svg = svg.replace(hm.group(0), f'width="{float(hm.group(1)) + grow:.3f}px"', 1)
    hm = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg); svg = svg.replace(hm.group(0), f'viewBox="0 0 {int(int(hm.group(1)) + grow + 1)} {hm.group(2)}"', 1)
    return svg


def place_interface_labels(svg):
    """Label interface (lingkaran 'lollipop') dipindah ke samping lingkaran bila ditabrak garis."""
    segs = segments(svg)
    for e in list(re.finditer(r'<ellipse cx="(' + NUM + r')" cy="(' + NUM + r')" rx="(' + NUM + r')" ry="(' + NUM + r')" fill="#FFF"[^>]*>', svg)):
        cx, cy, rx, ry = map(float, e.group(1, 2, 3, 4))
        if abs(rx - ry) > 0.5 or rx > 25:
            continue
        others = [b for b, _, _ in text_boxes(svg)]
        cands = []
        for box, text, m in text_boxes(svg):
            mx = (box[0] + box[2]) / 2
            if abs(mx - cx) < 6 and cy + rx < box[1] + 2 < cy + rx + 45:
                cands.append((box[1], box, m))
        if not cands:
            continue
        _, box, m = min(cands, key=lambda c: c[0])
        rest = [b for b in others if b != box]
        if not any(_hit(sg, box) for sg in segs) and not any(_overlap(box, b) for b in rest):
            continue
        fs, tl = float(m.group(3)), float(m.group(4))
        ny = cy + fs * 0.35
        for nx in (cx + rx + 10, cx - rx - 10 - tl):
            nb = (nx + 1, ny - fs * 0.72, nx + tl - 1, ny + fs * 0.18)
            if not any(_hit(sg, nb) for sg in segs) and not any(_overlap(nb, b) for b in rest):
                new = m.group(0).replace(f'x="{m.group(1)}"', f'x="{nx:.3f}"', 1).replace(f'y="{m.group(2)}"', f'y="{ny:.3f}"', 1)
                svg = svg.replace(m.group(0), new, 1)
                svg = widen(svg, nx + tl + 10)
                break
    return svg


def crossings(svg):
    """Jumlah persilangan antar-garis relasi (ruas <line> tebal 2,083 yang bersambung = satu relasi)."""
    lines = [tuple(map(float, m.group(1, 2, 3, 4))) for m in re.finditer(
        r'<line x1="(' + NUM + r')" y1="(' + NUM + r')" x2="(' + NUM + r')" y2="(' + NUM + r')" style="stroke:#000;stroke-width:2\.083;', svg)]
    chains, cur = [], []
    for ln in lines:
        if cur and abs(cur[-1][2] - ln[0]) < 0.01 and abs(cur[-1][3] - ln[1]) < 0.01:
            cur.append(ln)
        else:
            if cur:
                chains.append(cur)
            cur = [ln]
    if cur:
        chains.append(cur)
    n = 0
    for i in range(len(chains)):
        for j in range(i + 1, len(chains)):
            for a in chains[i]:
                for b in chains[j]:
                    for h, v in ((a, b), (b, a)):
                        if abs(h[1] - h[3]) < 0.01 and abs(v[0] - v[2]) < 0.01:
                            x0, x1 = sorted((h[0], h[2])); y0, y1 = sorted((v[1], v[3]))
                            if x0 + 1 < v[0] < x1 - 1 and y0 + 1 < h[1] < y1 - 1:
                                n += 1
    return n


def metrics(svg):
    w = float(re.search(r'width="(' + NUM + r')px"', svg).group(1))
    h = float(re.search(r'height="(' + NUM + r')px"', svg).group(1))
    sizes = [float(s) for s in re.findall(r'font-size="(' + NUM + r')"', svg)]
    w96, h96 = w / DPI_SCALE, h / DPI_SCALE
    scale = min(1.0, TEXT_WIDTH_PX / w96, MAX_HEIGHT_PX / h96)
    min_px = min(sizes) / DPI_SCALE
    return w96, h96, scale, min_px * 0.75 * scale


def main(names):
    files = sorted(SRC.glob("*.puml"))
    if names:
        files = [f for f in files if f.stem in names]
    run_plantuml(files)
    PNG.mkdir(exist_ok=True)
    fails = 0
    print(f"{'diagram':28} {'lebar':>6} {'tinggi':>6} {'skala':>6} {'huruf':>6}")
    for f in files:
        svg_path = BUILD / (f.stem + ".svg")
        svg = postprocess(f.stem, svg_path.read_text(), f.read_text())
        svg_path.write_text(svg)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=str(PNG / (f.stem + ".png")), background_color="white")
        w, h, s, pt = metrics(svg)
        flag = "" if pt >= MIN_PT else "  << < 8 pt"
        if 'data-diagram-type="SEQUENCE"' not in svg:
            if "layout elk" in f.read_text() or "uc.iuml" in f.read_text() or "cls.iuml" in f.read_text() or "cmp.iuml" in f.read_text() or "st.iuml" in f.read_text() or "pkg.iuml" in f.read_text():
                nx = crossings(svg)
                if nx:
                    flag += f"  << {nx} persilangan"
            hits = collisions(svg)
            if hits:
                flag += "  << teks kena garis: " + "; ".join(sorted(set(hits)))[:200]
        fails += pt < MIN_PT
        print(f"{f.stem:28} {w:6.0f} {h:6.0f} {s:6.2f} {pt:6.2f}{flag}")
    print(f"{len(files)} diagram, {fails} di bawah {MIN_PT} pt")


if __name__ == "__main__":
    main(sys.argv[1:])
