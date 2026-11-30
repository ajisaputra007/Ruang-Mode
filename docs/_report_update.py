"""Update Word fields/TOC, compact TOC styles, and export a PDF for inspection."""

from __future__ import annotations

import sys
from pathlib import Path

import win32com.client as win32
from docx import Document
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.shared import Cm, Pt

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DOCX = ROOT / "Laporan-Tugas-Akhir-Ruang-Mode.docx"
PDF = ROOT / "Laporan-Tugas-Akhir-Ruang-Mode.pdf"


def update_fields():
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    doc = word.Documents.Open(str(DOCX), ReadOnly=False, AddToRecentFiles=False)
    try:
        doc.Fields.Update()
        for i in range(1, doc.TablesOfContents.Count + 1):
            toc = doc.TablesOfContents(i)
            toc.Update()
            print("updated TOC", i)
        for section in doc.Sections:
            for footer in section.Footers:
                try:
                    footer.Range.Fields.Update()
                except Exception as exc:
                    print("footer update skipped", exc)
        doc.Repaginate()
        print("pages", doc.ComputeStatistics(2))  # wdStatisticPages
        print("words", doc.ComputeStatistics(0))
        doc.Save()
    finally:
        doc.Close(SaveChanges=True)
        try:
            word.Quit()
        except Exception:
            pass


def format_toc_styles():
    """Word creates the TOC 1-3 styles during the first field update."""
    doc = Document(DOCX)
    for name, indent in (("toc 1", 0.0), ("toc 2", 0.6), ("toc 3", 1.2)):
        style = None
        for candidate in doc.styles:
            if candidate.name.lower() == name:
                style = candidate
                break
        if style is None:
            print("TOC style not found:", name)
            continue
        style.base_style = doc.styles["Normal"]
        style.font.name = "Times New Roman"
        style.font.size = Pt(10.5)
        rpr = style.element.get_or_add_rPr()
        from docx.oxml.ns import qn
        from docx.oxml import OxmlElement

        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.insert(0, rfonts)
        for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rfonts.set(qn(attr), "Times New Roman")
        pf = style.paragraph_format
        pf.line_spacing = 1.0
        pf.space_before = Pt(0.5)
        pf.space_after = Pt(0.5)
        pf.left_indent = Cm(indent)
        pf.first_line_indent = Cm(0)
        pf.tab_stops.clear_all()
        pf.tab_stops.add_tab_stop(Cm(14.5), WD_TAB_ALIGNMENT.RIGHT,
                                 WD_TAB_LEADER.DOTS)
    doc.save(DOCX)
    print("formatted TOC styles")


def export_pdf():
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    doc = word.Documents.Open(str(DOCX), ReadOnly=False, AddToRecentFiles=False)
    try:
        doc.Repaginate()
        print("final pages", doc.ComputeStatistics(2))
        doc.SaveAs2(str(PDF), FileFormat=17)  # wdFormatPDF
        print("pdf saved", PDF)
    finally:
        doc.Close(SaveChanges=False)
        try:
            word.Quit()
        except Exception:
            pass


def main():
    update_fields()
    format_toc_styles()
    update_fields()
    export_pdf()


if __name__ == "__main__":
    main()
