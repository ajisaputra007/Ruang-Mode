"""Assemble the final Ruang Mode report document."""

from __future__ import annotations

import sys
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.shared import Cm, Pt

sys.stdout.reconfigure(encoding="utf-8")

import _report_bab2 as bab2_mod
import _report_bab3 as bab3_mod
import _report_build as build
from _report_helpers import add_section, setup_document, set_update_fields, _force_style_font


def setup_toc_styles(doc):
    """Create/format the TOC 1-3 styles before Word expands the TOC field."""
    for name, indent in (("TOC 1", 0.0), ("TOC 2", 0.6), ("TOC 3", 1.2)):
        style = None
        for candidate in doc.styles:
            if candidate.name.lower() == name.lower():
                style = candidate
                break
        if style is None:
            style = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = doc.styles["Normal"]
        _force_style_font(style, "Times New Roman", 10.5)
        pf = style.paragraph_format
        pf.line_spacing = 1.0
        pf.space_before = Pt(0.5)
        pf.space_after = Pt(0.5)
        pf.left_indent = Cm(indent)
        pf.first_line_indent = Cm(0)
        pf.tab_stops.add_tab_stop(Cm(14.5), WD_TAB_ALIGNMENT.RIGHT,
                                 WD_TAB_LEADER.DOTS)


def renumber_numbered_lists(doc):
    """Renumber consecutive 'Daftar' paragraphs that were created with '1.'."""
    counter = 0
    previous_style = None
    for paragraph in doc.paragraphs:
        style_name = paragraph.style.name
        if style_name == "Daftar":
            if previous_style != "Daftar":
                counter = 1
            else:
                counter += 1
            if paragraph.runs and paragraph.runs[0].text.startswith("1.\t"):
                paragraph.runs[0].text = f"{counter}.\t"
            previous_style = "Daftar"
        elif style_name == "Daftar Dalam":
            previous_style = "Daftar Dalam"
        else:
            counter = 0
            previous_style = style_name


def main():
    doc = Document()
    setup_document(doc)
    setup_toc_styles(doc)
    doc.core_properties.title = "Perancangan Sistem Informasi E-Commerce Fashion Store Berbasis Website pada Ruang Mode"
    doc.core_properties.author = "Kelompok 2 - Program Studi Sistem Informasi UBSI"
    doc.core_properties.subject = "Laporan Tugas Akhir Perancangan Sistem Informasi"
    doc.core_properties.comments = "Dokumen laporan tugas akhir Ruang Mode/FashionStore."

    # Cover (no page number)
    build.cover(doc)

    # Front matter (roman numerals)
    add_section(doc, fmt="lowerRoman", start=1)
    build.kata_pengantar(doc)
    build.daftar_isi(doc)

    # Main body (arabic numerals)
    add_section(doc, fmt="decimal", start=1)
    state1 = build.new_state("1", "1")
    build.bab1(doc, state1)

    state2 = build.new_state("2", "2")
    bab2_mod.bab2(doc, state2)

    bab3_mod.bab3(doc, state2)
    bab3_mod.daftar_pustaka(doc)
    bab3_mod.lampiran(doc, state2)

    renumber_numbered_lists(doc)
    set_update_fields(doc)
    doc.save(build.OUTPUT)
    print("saved", build.OUTPUT)
    print("size", Path(build.OUTPUT).stat().st_size)


if __name__ == "__main__":
    main()
