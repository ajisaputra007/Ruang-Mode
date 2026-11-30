"""Generate cover and diagrams for the FashionStore process-group document."""

from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from matplotlib.lines import Line2D
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from _pg_data import (
    GROUP_COUNTS,
    GROUP_META,
    GROUP_ORDER,
    KA_COUNTS,
    KA_ORDER,
    MATRIX,
    TEAM,
)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "diagrams" / "process-groups"
OUT.mkdir(parents=True, exist_ok=True)

NAVY = "#1F2A44"
NAVY_2 = "#16233A"
ORANGE = "#C55A11"
ORANGE_LIGHT = "#E8873A"
BLUE = "#2E75B6"
TEAL = "#2F8F83"
PURPLE = "#6F42C1"
GRAY = "#6C757D"
GREEN = "#548235"
RED = "#C00000"
INK = "#1F2937"
MUTED = "#595959"
GRID = "#D9E2F3"
LIGHT = "#F4F7FB"

plt.rcParams.update({
    "font.family": "Calibri",
    "font.size": 10,
    "axes.edgecolor": GRID,
    "axes.linewidth": 0.8,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
})


def save(fig, name, pad=0.12):
    path = OUT / name
    fig.savefig(path, dpi=220, bbox_inches="tight", pad_inches=pad)
    plt.close(fig)
    return path


def rounded_box(ax, x, y, w, h, text, face, edge=None, text_color="white",
                fontsize=10, weight="bold", radius=0.08, lw=0.8, align="center"):
    box = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.012,rounding_size={radius}",
                         linewidth=lw, edgecolor=edge or face, facecolor=face, zorder=2)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            color=text_color, fontsize=fontsize, fontweight=weight, zorder=3,
            linespacing=1.25)


def arrow(ax, x1, y1, x2, y2, color=NAVY, lw=1.4):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=12, linewidth=lw, color=color,
                                 shrinkA=2, shrinkB=2, zorder=1))


# ---------------------------------------------------------------------------
# Cover (PIL)
# ---------------------------------------------------------------------------

def font(size, bold=False, light=False):
    if light:
        name = "calibril.ttf"
    elif bold:
        name = "calibrib.ttf"
    else:
        name = "calibri.ttf"
    return ImageFont.truetype(str(Path("C:/Windows/Fonts") / name), size)


def cover():
    W, H = 2480, 3508
    img = Image.new("RGB", (W, H), NAVY_2)
    d = ImageDraw.Draw(img)

    # subtle background geometry
    d.ellipse((1420, 260, 2760, 1600), outline="#22334F", width=3)
    d.ellipse((1580, 420, 2600, 1440), outline="#22334F", width=2)
    d.ellipse((1760, 600, 2420, 1260), outline="#22334F", width=2)
    # dotted grid
    for x in range(150, W - 100, 44):
        for y in range(130, H - 130, 44):
            if x > 1200 and y < 1500:
                d.point((x, y), fill="#22334F")
    # watermark 05
    wm = font(1150, bold=True)
    d.text((1300, 250), "05", font=wm, fill="#1D2C45")

    # top and bottom accent
    d.rectangle((0, 0, W, 14), fill=ORANGE_LIGHT)
    d.rectangle((0, H - 16, W, H), fill=ORANGE_LIGHT)
    for x in range(160, W - 160, 26):
        d.rectangle((x, H - 90, x + 12, H - 88), fill="#3A4A66")

    # brand
    d.rounded_rectangle((180, 180, 276, 276), radius=14, fill=ORANGE_LIGHT)
    d.text((228, 228), "FS", font=font(40, bold=True), fill="white", anchor="mm")
    d.text((310, 190), "FASHIONSTORE", font=font(38, bold=True), fill="white")
    d.text((312, 240), "PROJECT MANAGEMENT OFFICE", font=font(19), fill="#AEB9CC")
    d.text((W - 180, 205), "MPSI-TA-2026-RM-PG", font=font(22), fill="#8E9BB3", anchor="ra")

    # kicker
    d.text((180, 690), "TUGAS PERTEMUAN 03   /   MANAJEMEN PROYEK SISTEM INFORMASI",
           font=font(26, bold=True), fill=ORANGE_LIGHT)

    # title
    d.text((180, 760), "5 Kelompok", font=font(126, light=True), fill="white")
    d.text((180, 890), "Proses Proyek", font=font(158, bold=True), fill=ORANGE_LIGHT)
    d.rectangle((184, 1110, 360, 1122), fill=ORANGE_LIGHT)

    # subtitle
    sub = ("Penerapan lima kelompok proses PMBOK Edisi Kelima \u2014 Initiating, Planning, "
           "Executing, Monitoring & Controlling, dan Closing \u2014 pada proyek FashionStore "
           "di Ruang Mode.")
    d.multiline_text((184, 1180), textwrap.fill(sub, 62), font=font(45), fill="#D6DCE5",
                     spacing=18)

    # stats
    stats = [("5", "kelompok proses", "Inisiasi sampai penutupan"),
             ("47", "proses PMBOK", "2 \u2013 24 \u2013 8 \u2013 11 \u2013 2"),
             ("8", "minggu", "40 hari kerja efektif"),
             ("Rp24,34", "juta", "termasuk kontingensi 10%")]
    x0, y0, colw = 184, 1700, 530
    for i, (num, label, sublabel) in enumerate(stats):
        x = x0 + i * colw
        d.text((x, y0), num, font=font(70, bold=True), fill="white")
        d.text((x, y0 + 90), label, font=font(26), fill="#D6DCE5")
        d.text((x, y0 + 130), sublabel, font=font(20), fill="#8E9BB3")
        if i:
            d.rectangle((x - 35, y0 + 5, x - 33, y0 + 150), fill="#3A4A66")

    # process group chips
    chips = [("2", "INISIASI", BLUE, 390),
             ("24", "PERENCANAAN", TEAL, 410),
             ("8", "PELAKSANAAN", ORANGE, 410),
             ("11", "PEMANTAUAN &\nPENGENDALIAN", PURPLE, 500),
             ("2", "PENUTUPAN", GRAY, 390)]
    x = 184
    y = 1970
    for num, label, color, w in chips:
        d.rounded_rectangle((x, y, x + w, y + 170), radius=12, fill=color)
        d.text((x + 26, y + 26), num, font=font(48, bold=True), fill="white")
        lines = label.split("\n")
        for j, line in enumerate(lines):
            d.text((x + 26, y + 92 + j * 26), line, font=font(19, bold=True), fill="white")
        x += w + 22

    # team
    d.text((184, 2300), "DISUSUN OLEH   /   KELOMPOK 2", font=font(24, bold=True), fill=ORANGE_LIGHT)
    col1 = TEAM[:2]
    col2 = TEAM[2:]
    for i, (name, nim, *_rest) in enumerate(col1):
        d.text((184, 2360 + i * 44), f"{name}  \u00b7  {nim}", font=font(27), fill="white")
    for i, (name, nim, *_rest) in enumerate(col2):
        d.text((1240, 2360 + i * 44), f"{name}  \u00b7  {nim}", font=font(27), fill="white")

    # footer
    d.rectangle((184, 3140, W - 184, 3142), fill="#3A4A66")
    d.text((184, 3180), "PROGRAM STUDI SISTEM INFORMASI", font=font(26, bold=True), fill="white")
    d.text((184, 3222), "Universitas Bina Sarana Informatika", font=font(22), fill="#AEB9CC")
    d.text((W - 184, 3180), "28 November 2026", font=font(24), fill="white", anchor="ra")
    d.text((W - 184, 3222), "Versi 1.0  \u00b7  Final", font=font(20), fill="#AEB9CC", anchor="ra")

    path = OUT / "cover.png"
    img.save(path, quality=95)
    return path


# ---------------------------------------------------------------------------
# Project boundaries
# ---------------------------------------------------------------------------

def boundaries():
    fig, ax = plt.subplots(figsize=(14, 6.8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6.8)
    ax.axis("off")

    left = [
        "Storefront pelanggan: katalog, pencarian, varian, keranjang, checkout, riwayat.",
        "Panel admin: dashboard, CRUD, pesanan manual, otomasi stok, laporan.",
        "Keamanan: hash password, CSRF, middleware role, ownership check.",
        "Dokumentasi: UML, ERD/LRS, README, test scenario, laporan.",
        "Manajemen proyek: charter, PMP, WBS, jadwal, RAB, risk register.",
    ]
    right = [
        "Payment gateway nyata dan pemrosesan uang sungguhan.",
        "API kurir, pelacakan resi, ongkos kirim dinamis.",
        "Notifikasi email, SMS, atau WhatsApp otomatis.",
        "Aplikasi mobile native dan desktop.",
        "Marketplace multi-vendor, multi-gudang, multi-toko.",
        "Voucher, loyalty, wishlist, review, live chat, analitik lanjutan.",
        "Integrasi ERP, akuntansi, dan pajak.",
        "Audit keamanan produksi dan SLA produksi.",
    ]

    def panel(x, w, title, color, items, header_fill):
        ax.add_patch(FancyBboxPatch((x, 0.35), w, 6.0, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    facecolor="white", edgecolor="#D9E2F3", linewidth=1.2))
        ax.add_patch(FancyBboxPatch((x, 5.75), w, 0.6, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    facecolor=header_fill, edgecolor=header_fill, linewidth=0))
        ax.text(x + 0.25, 6.05, title, ha="left", va="center", color="white",
                fontsize=12, fontweight="bold")
        y = 5.35
        for item in items:
            wrapped = textwrap.fill(item, 52)
            lines = wrapped.count("\n") + 1
            ax.text(x + 0.28, y, "\u2022", color=color, fontsize=13, fontweight="bold", va="top")
            ax.text(x + 0.55, y, wrapped, color=INK, fontsize=9.8, va="top", linespacing=1.35)
            y -= 0.5 + (lines - 1) * 0.3

    panel(0.25, 6.55, "DI DALAM LINGKUP", GREEN, left, "#548235")
    panel(7.2, 6.55, "DI LUAR LINGKUP", RED, right, "#C00000")
    ax.text(7.0, 0.08, "Batas berubah hanya melalui Change Request Form dan persetujuan sponsor.",
            ha="center", va="center", color=MUTED, fontsize=9, style="italic")
    return save(fig, "boundaries.png")


# ---------------------------------------------------------------------------
# Process group timeline
# ---------------------------------------------------------------------------

def process_groups():
    fig, ax = plt.subplots(figsize=(14, 6.2))
    bars = [
        ("Inisiasi", 1.0, 0.55, BLUE, "2 proses"),
        ("Perencanaan", 1.0, 1.55, TEAL, "24 proses"),
        ("Pelaksanaan", 3.0, 4.55, ORANGE, "8 proses"),
        ("Pemantauan &\nPengendalian", 2.0, 6.0, PURPLE, "11 proses"),
        ("Penutupan", 7.55, 0.5, GRAY, "2 proses"),
    ]
    for i, (label, start, dur, color, count) in enumerate(bars):
        y = 4.6 - i * 0.9
        ax.add_patch(FancyBboxPatch((start, y), dur, 0.48, boxstyle="round,pad=0.01,rounding_size=0.08",
                                    facecolor=color, edgecolor=color, alpha=0.92))
        ax.text(start + dur / 2, y + 0.24, count, ha="center", va="center",
                color="white", fontsize=10, fontweight="bold")
        ax.text(0.55, y + 0.24, label, ha="right", va="center", color=INK,
                fontsize=10.5, fontweight="bold")

    for w in range(1, 9):
        ax.axvline(w, color="#E5E7EB", linewidth=0.8, zorder=0)
    ax.set_xlim(0, 8.8)
    ax.set_ylim(0.2, 5.7)
    ax.set_xticks(range(1, 9))
    ax.set_xticklabels([f"W{i}" for i in range(1, 9)], fontsize=9)
    ax.set_yticks([])
    for spine in ("left", "right", "top"):
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.set_xlabel("Minggu pelaksanaan proyek", fontsize=9, color=MUTED, labelpad=8)
    ax.grid(axis="x", color="#EEF2F8", linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)

    # gates
    gates = [(1, "G1"), (2, "G2"), (3, "G3"), (5, "G4"), (7, "G5"), (8, "G6")]
    for x, label in gates:
        ax.plot(x, 5.35, marker="D", markersize=6, color=ORANGE_LIGHT, zorder=5)
        ax.text(x, 5.48, label, ha="center", va="bottom", fontsize=8.5,
                color=ORANGE, fontweight="bold")
    ax.text(8.6, 5.48, "Gate", ha="right", va="bottom", fontsize=8.5, color=MUTED, style="italic")
    ax.set_title("Kelompok proses berjalan paralel dan berulang, bukan lima fase yang terpisah",
                 loc="left", fontsize=12.5, fontweight="bold", color=NAVY, pad=18)
    return save(fig, "process-groups.png")


# ---------------------------------------------------------------------------
# Distribution
# ---------------------------------------------------------------------------

def distribution():
    fig, ax = plt.subplots(figsize=(12, 5.8))
    counts = [GROUP_COUNTS[g] for g in GROUP_ORDER]
    colors = ["#" + GROUP_META[g]["color"] for g in GROUP_ORDER]
    labels = ["Inisiasi", "Perencanaan", "Pelaksanaan", "Pemantauan &\nPengendalian", "Penutupan"]
    bars = ax.bar(labels, counts, color=colors, width=0.62, zorder=2)
    for bar, count in zip(bars, counts):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.6, str(count),
                ha="center", va="bottom", fontsize=14, fontweight="bold", color=NAVY)
    ax.set_ylim(0, 27)
    ax.set_ylabel("Jumlah proses", fontsize=9.5, color=MUTED)
    ax.set_title("Distribusi 47 proses menurut kelompok proses", loc="left",
                 fontsize=13, fontweight="bold", color=NAVY, pad=14)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GRID)
    ax.tick_params(axis="both", labelsize=9, colors=INK)
    ax.grid(axis="y", color="#EEF2F8", linewidth=0.9, zorder=0)
    ax.set_axisbelow(True)
    ax.text(0.99, 0.95, "Total 47 proses", transform=ax.transAxes, ha="right", va="top",
            fontsize=9, color=MUTED, style="italic")
    return save(fig, "distribution.png")


# ---------------------------------------------------------------------------
# Matrix heatmap
# ---------------------------------------------------------------------------

def matrix():
    data = np.array([[MATRIX[g][k] for k in KA_ORDER] for g in GROUP_ORDER])
    fig, ax = plt.subplots(figsize=(14, 6.4))
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list(
        "pg", ["#F7FAFD", "#D9E2F3", "#8FB3D9", "#2E75B6", "#1F2A44"])
    im = ax.imshow(data, cmap=cmap, aspect="auto", vmin=0, vmax=6)
    ax.set_xticks(range(len(KA_ORDER)))
    xlabels = []
    for j, k in enumerate(KA_ORDER):
        if k == "Pemangku Kepentingan":
            xlabels.append(f"Pemangku\nKepentingan\n({data[:, j].sum()})")
        else:
            xlabels.append(f"{k}\n({data[:, j].sum()})")
    ax.set_xticklabels(xlabels, fontsize=8.0)
    ax.set_yticks(range(len(GROUP_ORDER)))
    ax.set_yticklabels(["Inisiasi", "Perencanaan", "Pelaksanaan", "Pemantauan &\nPengendalian", "Penutupan"],
                       fontsize=9)
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            val = data[i, j]
            ax.text(j, i, "–" if val == 0 else str(val), ha="center", va="center",
                    fontsize=11, fontweight="bold", color="white" if val >= 4 else NAVY)
    ax.set_xlabel("Area pengetahuan", fontsize=9, color=MUTED, labelpad=8)
    ax.set_ylabel("Kelompok proses", fontsize=9, color=MUTED, labelpad=8)
    ax.set_title("Matriks 5 kelompok proses \u00d7 10 area pengetahuan", loc="left",
                 fontsize=13, fontweight="bold", color=NAVY, pad=14)
    ax.set_xticks(np.arange(-0.5, len(KA_ORDER), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(GROUP_ORDER), 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="minor", bottom=False, left=False)
    cbar = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02)
    cbar.set_label("Jumlah proses", fontsize=8.5, color=MUTED)
    cbar.ax.tick_params(labelsize=8, colors=MUTED)
    ax.text(0.99, 1.01, "Total per area pengetahuan di bawah label; total keseluruhan 47 proses",
            transform=ax.transAxes, ha="right", va="bottom", fontsize=8.5, color=MUTED, style="italic")
    return save(fig, "matrix.png")


# ---------------------------------------------------------------------------
# Roadmap / Gantt
# ---------------------------------------------------------------------------

def roadmap():
    phases = [
        ("Analisis & perencanaan", 1, 1, "#2E75B6", "40 jam"),
        ("Desain sistem & UI/UX", 2, 1, "#2F8F83", "60 jam"),
        ("Backend & basis data", 3, 3, "#C55A11", "140 jam"),
        ("Frontend", 4, 2, "#6F42C1", "100 jam"),
        ("Pengujian & perbaikan", 6, 2, "#548235", "50 jam"),
        ("Deployment & dokumentasi", 8, 1, "#6C757D", "30 jam"),
    ]
    fig, ax = plt.subplots(figsize=(14, 6.0))
    for i, (label, start, dur, color, hours) in enumerate(phases):
        y = len(phases) - i - 1
        ax.add_patch(FancyBboxPatch((start - 0.42, y - 0.28), dur, 0.56,
                                    boxstyle="round,pad=0.01,rounding_size=0.08",
                                    facecolor=color, edgecolor=color, alpha=0.92))
        ax.text(start - 0.5, y, label, ha="right", va="center", fontsize=9.5,
                fontweight="bold", color=INK)
        ax.text(start - 0.42 + dur / 2, y, hours, ha="center", va="center",
                fontsize=8.5, color="white", fontweight="bold")
    milestones = [(1, "M1"), (2, "M2"), (3, "M3"), (5, "M4"), (7, "M5"), (8, "M6")]
    for x, label in milestones:
        ax.plot(x, len(phases) - 0.55, marker="D", markersize=7, color=ORANGE_LIGHT, zorder=6)
        ax.text(x, len(phases) - 0.38, label, ha="center", va="bottom", fontsize=8.5,
                color=ORANGE, fontweight="bold")
    ax.set_xlim(0, 9.0)
    ax.set_ylim(-0.8, len(phases) + 0.1)
    ax.set_xticks(range(1, 9))
    ax.set_xticklabels([f"W{i}" for i in range(1, 9)], fontsize=9)
    ax.set_yticks([])
    ax.set_xlabel("Minggu", fontsize=9, color=MUTED, labelpad=8)
    ax.grid(axis="x", color="#EEF2F8", linewidth=0.9)
    ax.set_axisbelow(True)
    for spine in ("left", "right", "top"):
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.set_title("Roadmap enam fase, 420 jam-orang, dan enam milestone", loc="left",
                 fontsize=13, fontweight="bold", color=NAVY, pad=16)
    return save(fig, "roadmap.png")


# ---------------------------------------------------------------------------
# Control cycle
# ---------------------------------------------------------------------------

def control_cycle():
    fig, ax = plt.subplots(figsize=(14, 5.2))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 5.2)
    ax.axis("off")
    steps = [
        ("1", "Rencana &\nbaseline", BLUE),
        ("2", "Eksekusi\nincrement", TEAL),
        ("3", "Ukur\nkinerja", ORANGE),
        ("4", "Analisis\nvarians", PURPLE),
        ("5", "Tindakan\nkorektif", GREEN),
    ]
    w, h, gap = 2.15, 1.25, 0.38
    x = 0.35
    y = 2.35
    centers = []
    for num, label, color in steps:
        rounded_box(ax, x, y, w, h, f"{num}\n{label}", color, fontsize=10)
        centers.append((x + w / 2, y + h / 2))
        x += w + gap
    for i in range(len(centers) - 1):
        arrow(ax, centers[i][0] + w / 2 + 0.02, y + h / 2,
              centers[i + 1][0] - w / 2 - 0.02, y + h / 2, color=NAVY)
    # feedback loop
    arrow(ax, centers[-1][0], y - 0.05, centers[0][0], y - 0.05, color=ORANGE, lw=1.6)
    ax.text(7.0, 1.65, "Umpan balik mingguan: perbarui baseline hanya melalui change control",
            ha="center", va="center", fontsize=9, color=ORANGE, style="italic")
    # weekly cadence
    cadence = [("Senin", "Review & rencana"), ("Selasa\u2013Kamis", "Build & review"),
               ("Jumat", "Demo & laporan"), ("Jumat", "Keputusan")]
    cx = 0.35
    for day, label in cadence:
        ax.add_patch(FancyBboxPatch((cx, 0.35), 3.1, 0.62, boxstyle="round,pad=0.01,rounding_size=0.06",
                                    facecolor="#F4F7FB", edgecolor="#D9E2F3"))
        ax.text(cx + 0.15, 0.66, day, ha="left", va="center", fontsize=8.5,
                color=ORANGE, fontweight="bold")
        ax.text(cx + 1.15, 0.66, label, ha="left", va="center", fontsize=8.5, color=INK)
        cx += 3.35
    ax.set_title("Siklus pengendalian mingguan proyek FashionStore", loc="left",
                 fontsize=13, fontweight="bold", color=NAVY, pad=12)
    return save(fig, "control-cycle.png")


# ---------------------------------------------------------------------------
# Change flow
# ---------------------------------------------------------------------------

def change_flow():
    fig, ax = plt.subplots(figsize=(14, 4.8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 4.8)
    ax.axis("off")
    steps = [
        ("1", "Permintaan\nperubahan", BLUE),
        ("2", "Catat di\nCRF", TEAL),
        ("3", "Analisis\ndampak", ORANGE),
        ("4", "Keputusan\nPM/sponsor", PURPLE),
        ("5", "Perbarui\nbaseline", GREEN),
        ("6", "Implementasi\n& verifikasi", GRAY),
    ]
    w, h, gap = 1.95, 1.15, 0.28
    x, y = 0.35, 2.45
    centers = []
    for num, label, color in steps:
        rounded_box(ax, x, y, w, h, f"{num}\n{label}", color, fontsize=9.2)
        centers.append((x + w / 2, y + h / 2))
        x += w + gap
    for i in range(len(centers) - 1):
        arrow(ax, centers[i][0] + w / 2, y + h / 2, centers[i + 1][0] - w / 2, y + h / 2, color=NAVY)
    ax.text(7.0, 1.75, "Perubahan kecil (\u22644 jam) disetujui PM; perubahan besar (>4 jam atau >5% baseline) disetujui sponsor.",
            ha="center", va="center", fontsize=8.8, color=MUTED, style="italic")
    ax.text(7.0, 0.9, "Setiap keputusan dicatat di Change Request Log dan dikomunikasikan pada laporan mingguan.",
            ha="center", va="center", fontsize=8.8, color=MUTED, style="italic")
    ax.set_title("Alur pengendalian perubahan terpadu", loc="left",
                 fontsize=13, fontweight="bold", color=NAVY, pad=12)
    return save(fig, "change-flow.png")


# ---------------------------------------------------------------------------
# Traceability chain
# ---------------------------------------------------------------------------

def traceability():
    fig, ax = plt.subplots(figsize=(14, 4.6))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 4.6)
    ax.axis("off")
    top = [("Kebutuhan", "15 F + 8 NF", BLUE),
           ("WBS", "6 fase / 18 WP", TEAL),
           ("Jadwal", "54 aktivitas", ORANGE),
           ("Biaya", "Rp24,34 juta", PURPLE)]
    bottom = [("Mutu", "8 metrik", GREEN),
              ("UAT", "\u226595% lulus", ORANGE),
              ("Serah terima", "BAST", GRAY)]
    w, h = 2.7, 1.0
    positions = []
    x = 0.4
    for label, sub, color in top:
        rounded_box(ax, x, 2.7, w, h, f"{label}\n{sub}", color, fontsize=9.2)
        positions.append((x + w / 2, 2.7 + h / 2))
        x += w + 0.45
    for i in range(len(positions) - 1):
        arrow(ax, positions[i][0] + w / 2, 3.2, positions[i + 1][0] - w / 2, 3.2, color=NAVY)
    # down connector
    arrow(ax, positions[-1][0], 2.7, positions[-1][0], 2.0, color=NAVY)
    x = 0.4
    bottom_positions = []
    for label, sub, color in bottom:
        rounded_box(ax, x, 0.9, w, h, f"{label}\n{sub}", color, fontsize=9.2)
        bottom_positions.append((x + w / 2, 0.9 + h / 2))
        x += w + 0.45
    for i in range(len(bottom_positions) - 1):
        arrow(ax, bottom_positions[i][0] + w / 2, 1.4,
              bottom_positions[i + 1][0] - w / 2, 1.4, color=NAVY)
    arrow(ax, positions[-1][0], 2.0, bottom_positions[0][0], 1.4, color=NAVY)
    ax.text(7.0, 0.28, "Setiap kebutuhan dapat dilacak sampai bukti penerimaan.",
            ha="center", va="center", fontsize=9, color=MUTED, style="italic")
    ax.set_title("Rantai ketertelusuran dari kebutuhan sampai serah terima", loc="left",
                 fontsize=13, fontweight="bold", color=NAVY, pad=12)
    return save(fig, "traceability.png")


# ---------------------------------------------------------------------------
# SDLC mapping
# ---------------------------------------------------------------------------

def sdlc():
    fig, ax = plt.subplots(figsize=(14, 5.4))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 5.4)
    ax.axis("off")
    phases = [
        ("PLANNING", BLUE, ["Analisis kebutuhan bisnis", "Pemilihan bahasa & tools", "Database, server, tools"]),
        ("ANALYSIS", TEAL, ["Analisis bisnis", "Identifikasi risiko", "Celah keamanan data", "High availability"]),
        ("DESIGN", ORANGE, ["Database & ERD", "Pseudocode, DFD", "Use case, activity", "HIPO, tema, form"]),
        ("IMPLEMENTATION", PURPLE, ["Kode & pengujian", "Deploy & go-live", "Test scenario", "Manual & technical doc"]),
    ]
    w, gap = 3.2, 0.28
    x = 0.3
    for title, color, items in phases:
        ax.add_patch(FancyBboxPatch((x, 0.6), w, 4.1, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    facecolor="white", edgecolor="#D9E2F3", linewidth=1.1))
        ax.add_patch(FancyBboxPatch((x, 4.1), w, 0.6, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    facecolor=color, edgecolor=color))
        ax.text(x + w / 2, 4.4, title, ha="center", va="center", color="white",
                fontsize=9.5, fontweight="bold")
        y = 3.75
        for item in items:
            ax.text(x + 0.2, y, "\u2022", color=color, fontsize=11, fontweight="bold", va="top")
            ax.text(x + 0.42, y, textwrap.fill(item, 30), color=INK, fontsize=8.8, va="top",
                    linespacing=1.3)
            y -= 0.72
        x += w + gap
    ax.set_title("Project executing \u2013 SDLC waterfall dengan increment mingguan", loc="left",
                 fontsize=13, fontweight="bold", color=NAVY, pad=12)
    return save(fig, "sdlc.png")


def build_all():
    paths = {
        "cover": cover(),
        "boundaries": boundaries(),
        "process_groups": process_groups(),
        "distribution": distribution(),
        "matrix": matrix(),
        "roadmap": roadmap(),
        "control_cycle": control_cycle(),
        "change_flow": change_flow(),
        "traceability": traceability(),
        "sdlc": sdlc(),
    }
    for key, path in paths.items():
        print(f"{key}: {path} ({path.stat().st_size} bytes)")
    return paths


if __name__ == "__main__":
    build_all()
