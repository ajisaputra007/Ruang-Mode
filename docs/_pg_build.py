"""Build the FashionStore process-group document (.docx) and export a PDF."""

from __future__ import annotations

import sys
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.shared import Cm, Pt

sys.stdout.reconfigure(encoding="utf-8")

import _pg_back as back
import _pg_front as front
import _pg_groups as groups
from _pg_helpers import (
    _force_style_font,
    add_section,
    set_update_fields,
    setup_document,
)

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUTPUT = DOCS / "Proses-Group-Project-FashionStore.docx"
PDF = DOCS / "Proses-Group-Project-FashionStore.pdf"


def setup_toc_styles(doc):
    """Predefine TOC 1-3 so Word expands the field with the document's typography."""
    specs = (
        ("TOC 1", 0.0, 9.5, 2, 1),
        ("TOC 2", 0.55, 9.0, 0, 0),
        ("TOC 3", 1.1, 9.0, 0, 0),
    )
    for name, indent, size, before, after in specs:
        style = None
        for candidate in doc.styles:
            if candidate.name.lower() == name.lower():
                style = candidate
                break
        if style is None:
            style = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = doc.styles["Normal"]
        _force_style_font(style, "Calibri", size)
        pf = style.paragraph_format
        pf.line_spacing = 1.0
        pf.space_before = Pt(before)
        pf.space_after = Pt(after)
        pf.left_indent = Cm(indent)
        pf.first_line_indent = Cm(0)
        pf.tab_stops.clear_all()
        pf.tab_stops.add_tab_stop(Cm(16.5), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)


def build_docx():
    doc = Document()
    setup_document(doc)
    setup_toc_styles(doc)

    doc.core_properties.title = "Proses Group Project - Kelompok Proses Proyek FashionStore"
    doc.core_properties.subject = "Penerapan lima kelompok proses PMBOK pada proyek FashionStore"
    doc.core_properties.author = "Kelompok 2 - Program Studi Sistem Informasi UBSI"
    doc.core_properties.category = "Dokumen Manajemen Proyek"
    doc.core_properties.comments = "Dokumen process group untuk proyek FashionStore di Ruang Mode."
    doc.core_properties.keywords = "PMBOK, process group, FashionStore, Ruang Mode, manajemen proyek"

    # Cover (no page number)
    front.cover(doc)

    # Front matter (roman numerals)
    add_section(doc, fmt="lowerRoman", start=1)
    front.front_matter(doc)

    # Main body (arabic numerals)
    add_section(doc, fmt="decimal", start=1)
    front.bab1(doc)
    front.bab2(doc)
    front.bab3(doc)
    groups.bab4(doc)
    groups.bab5(doc)
    groups.bab6(doc)
    groups.bab7(doc)
    groups.bab8(doc)
    back.bab9(doc)
    back.bab10(doc)
    back.approval_page(doc)

    # Appendices
    back.lampiran_a(doc)
    back.lampiran_b(doc)
    back.lampiran_c(doc)
    back.lampiran_d(doc)
    back.lampiran_e(doc)
    back.lampiran_f(doc)
    back.lampiran_g(doc)
    back.lampiran_h(doc)

    set_update_fields(doc)
    doc.save(OUTPUT)
    print("saved", OUTPUT)
    print("size", OUTPUT.stat().st_size)
    return OUTPUT


def _format_toc_styles(doc):
    """Apply compact TOC typography through Word so the field result uses it."""
    specs = (
        ("TOC 1", 9.5, 2, 1, 0),
        ("TOC 2", 9.0, 0, 0, 14),
        ("TOC 3", 9.0, 0, 0, 28),
    )
    for name, size, before, after, indent in specs:
        try:
            style = doc.Styles(name)
        except Exception:
            continue
        style.Font.Size = size
        style.ParagraphFormat.SpaceBefore = before
        style.ParagraphFormat.SpaceAfter = after
        style.ParagraphFormat.LeftIndent = indent
        style.ParagraphFormat.FirstLineIndent = 0
        style.ParagraphFormat.LineSpacingRule = 0


def update_fields_and_export():
    try:
        import win32com.client as win32
    except Exception as exc:
        print("Word COM unavailable:", exc)
        return False

    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    doc = word.Documents.Open(str(OUTPUT), ReadOnly=False, AddToRecentFiles=False,
                              ConfirmConversions=False)
    try:
        for pass_no in range(2):
            doc.Fields.Update()
            for i in range(1, doc.TablesOfContents.Count + 1):
                doc.TablesOfContents(i).Update()
                print(f"updated TOC {i} (pass {pass_no + 1})")
            for section in doc.Sections:
                for footer in section.Footers:
                    try:
                        footer.Range.Fields.Update()
                    except Exception as exc:
                        print("footer update skipped", exc)
            doc.Repaginate()
        _format_toc_styles(doc)
        doc.Repaginate()
        for i in range(1, doc.TablesOfContents.Count + 1):
            doc.TablesOfContents(i).Update()
        _format_toc_styles(doc)
        doc.Repaginate()
        print("pages", doc.ComputeStatistics(2))
        print("words", doc.ComputeStatistics(0))
        doc.Save()
        doc.ExportAsFixedFormat(str(PDF), 17)
        print("pdf saved", PDF)
    finally:
        doc.Close(SaveChanges=True)
        try:
            word.Quit()
        except Exception:
            pass
    return True


def main():
    build_docx()
    update_fields_and_export()


if __name__ == "__main__":
    main()
