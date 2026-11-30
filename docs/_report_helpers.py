"""Helper utilities for building the Ruang Mode final report (.docx)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from PIL import Image
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.stdout.reconfigure(encoding="utf-8")

FONT = "Times New Roman"
BLACK = RGBColor(0, 0, 0)
PINK = RGBColor(190, 24, 93)
DARK = RGBColor(17, 24, 39)
HEADER_FILL = "DCE6F1"
NOTE_FILL = "FEF3C7"
NOTE_BORDER = "D97706"


def _force_run_font(run, name=FONT, size=None, bold=None, italic=None, color=None):
    run.font.name = name
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), name)


def _force_style_font(style, name=FONT, size=None, bold=None, color=None):
    style.font.name = name
    if size is not None:
        style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if color is not None:
        style.font.color.rgb = color
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), name)


def _add_style(doc, name, base="Normal", size=12, bold=False, italic=False,
               align=None, line=1.0, before=0, after=0, first_indent=None,
               left_indent=None, hanging=None, keep_next=False, color=None):
    styles = doc.styles
    if name in [s.name for s in styles]:
        style = styles[name]
    else:
        from docx.enum.style import WD_STYLE_TYPE
        style = styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    style.base_style = styles[base]
    _force_style_font(style, FONT, size, bold, color or BLACK)
    style.font.italic = italic
    pf = style.paragraph_format
    pf.line_spacing = line
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.keep_with_next = keep_next
    if align is not None:
        pf.alignment = align
    if first_indent is not None:
        pf.first_line_indent = Cm(first_indent)
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    if hanging is not None:
        pf.first_line_indent = Cm(-hanging)
    return style


def setup_document(doc):
    """Set global fonts, page size, margins and custom paragraph styles."""
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(3)
    section.bottom_margin = Cm(3)
    section.left_margin = Cm(4)
    section.right_margin = Cm(2.5)
    section.header_distance = Cm(1.5)
    section.footer_distance = Cm(1.5)

    normal = doc.styles["Normal"]
    _force_style_font(normal, FONT, 12, False, BLACK)
    normal.paragraph_format.line_spacing = 2.0
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)

    h1 = doc.styles["Heading 1"]
    _force_style_font(h1, FONT, 14, True, BLACK)
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h1.paragraph_format.line_spacing = 1.5
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(18)
    h1.paragraph_format.keep_with_next = True

    h2 = doc.styles["Heading 2"]
    _force_style_font(h2, FONT, 12, True, BLACK)
    h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.line_spacing = 1.5
    h2.paragraph_format.space_before = Pt(12)
    h2.paragraph_format.space_after = Pt(6)
    h2.paragraph_format.keep_with_next = True

    h3 = doc.styles["Heading 3"]
    _force_style_font(h3, FONT, 12, True, BLACK)
    h3.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h3.paragraph_format.line_spacing = 1.5
    h3.paragraph_format.space_before = Pt(10)
    h3.paragraph_format.space_after = Pt(4)
    h3.paragraph_format.keep_with_next = True

    _add_style(doc, "Isi", size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line=2.0,
               first_indent=1.27)
    _add_style(doc, "Daftar", size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line=1.4,
               left_indent=1.27, hanging=0.63)
    _add_style(doc, "Daftar Dalam", size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line=1.4,
               left_indent=1.90, hanging=0.63)
    _add_style(doc, "Tabel Isi", size=9, align=WD_ALIGN_PARAGRAPH.LEFT, line=1.0,
               before=1, after=1)
    _add_style(doc, "Tabel Header", size=9, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
               line=1.0, before=1, after=1)
    _add_style(doc, "Caption Gambar", size=11, align=WD_ALIGN_PARAGRAPH.CENTER, line=1.0,
               before=4, after=2, keep_next=True)
    _add_style(doc, "Caption Tabel", size=11, align=WD_ALIGN_PARAGRAPH.CENTER, line=1.0,
               before=12, after=4, keep_next=True)
    _add_style(doc, "Sumber", size=9, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER,
               line=1.0, before=0, after=12)
    _add_style(doc, "Judul Lampiran", size=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
               line=1.5, before=12, after=6, keep_next=True)
    _add_style(doc, "Caption Lampiran", size=11, align=WD_ALIGN_PARAGRAPH.CENTER, line=1.0,
               before=4, after=2)
    _add_style(doc, "Kode", size=9, align=WD_ALIGN_PARAGRAPH.LEFT, line=1.0)


def add_rich_text(paragraph, text, size=12, bold=False, italic=False, color=None):
    """Add text supporting **bold** segments."""
    parts = re.split(r"(\*\*.+?\*\*)", text)
    for part in parts:
        if not part:
            continue
        is_bold = part.startswith("**") and part.endswith("**")
        clean = part[2:-2] if is_bold else part
        run = paragraph.add_run(clean)
        _force_run_font(run, FONT, size, bold or is_bold, italic, color)


def body(doc, text, indent=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY, after=0):
    p = doc.add_paragraph(style="Isi")
    if not indent:
        p.paragraph_format.first_line_indent = Cm(0)
    p.alignment = align
    p.paragraph_format.space_after = Pt(after)
    add_rich_text(p, text)
    return p


def list_item(doc, text, marker="1.", level=0):
    style = "Daftar" if level == 0 else "Daftar Dalam"
    p = doc.add_paragraph(style=style)
    tab_pos = 1.27 if level == 0 else 1.90
    p.paragraph_format.tab_stops.add_tab_stop(Cm(tab_pos))
    run = p.add_run(f"{marker}\t")
    _force_run_font(run, FONT, 12)
    add_rich_text(p, text)
    return p


def bullet(doc, text, level=0):
    return list_item(doc, text, marker="•", level=level)


def heading1(doc, text, page_break=False):
    p = doc.add_paragraph(style="Heading 1")
    p.paragraph_format.page_break_before = page_break
    lines = text.split("\n")
    for i, line in enumerate(lines):
        run = p.add_run(line)
        _force_run_font(run, FONT, 14, True, False, BLACK)
        if i < len(lines) - 1:
            run.add_break()
    return p


def heading2(doc, text):
    p = doc.add_paragraph(style="Heading 2")
    add_rich_text(p, text, size=12, bold=True)
    return p


def heading3(doc, text):
    p = doc.add_paragraph(style="Heading 3")
    add_rich_text(p, text, size=12, bold=True)
    return p


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_borders(cell, color="808080", sz="4"):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), sz)
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    tc_pr.append(borders)


def set_cell_margins(cell, top=40, start=70, bottom=40, end=70):
    tc_pr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for tag, val in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tc_pr.append(mar)


def set_cell_text(cell, text, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT,
                  size=9, fill=None, color=None, italic=False):
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    # Clear all but first paragraph
    for extra in list(cell.paragraphs)[1:]:
        extra._element.getparent().remove(extra._element)
    p = cell.paragraphs[0]
    p.style = "Tabel Isi"
    p.alignment = align
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.0
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    lines = str(text).split("\n")
    for i, line in enumerate(lines):
        if i > 0:
            p.add_run().add_break()
        add_text = line
        # Support **bold** in cells
        parts = re.split(r"(\*\*.+?\*\*)", add_text)
        for part in parts:
            if not part:
                continue
            is_bold = part.startswith("**") and part.endswith("**")
            clean = part[2:-2] if is_bold else part
            run = p.add_run(clean)
            _force_run_font(run, FONT, size, bold or is_bold, italic, color or BLACK)
    if fill:
        set_cell_shading(cell, fill)
    set_cell_borders(cell)
    set_cell_margins(cell)


def _set_table_fixed(table, widths):
    tbl_pr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tbl_pr.append(layout)
    tbl_w = OxmlElement("w:tblW")
    tbl_w.set(qn("w:w"), str(int(sum(widths) * 567)))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_pr.append(tbl_w)
    for i, width in enumerate(widths):
        table.columns[i].width = Cm(width)
    # Cell margins
    mar = OxmlElement("w:tblCellMar")
    for tag, val in (("top", 40), ("left", 70), ("bottom", 40), ("right", 70)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tbl_pr.append(mar)


def _repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)
    cant_split = OxmlElement("w:cantSplit")
    tr_pr.append(cant_split)


def add_table(doc, headers, rows, widths, font_size=9,
              aligns=None, header_fill=HEADER_FILL, first_col_center=False):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _set_table_fixed(table, widths)
    if aligns is None:
        aligns = [WD_ALIGN_PARAGRAPH.LEFT] * len(headers)

    for i, h in enumerate(headers):
        set_cell_text(table.rows[0].cells[i], h, bold=True,
                      align=WD_ALIGN_PARAGRAPH.CENTER, size=font_size,
                      fill=header_fill)
    _repeat_header(table.rows[0])
    for cell in table.rows[0].cells:
        for paragraph in cell.paragraphs:
            paragraph.paragraph_format.keep_with_next = True

    for row_data in rows:
        row = table.add_row()
        tr_pr = row._tr.get_or_add_trPr()
        tr_pr.append(OxmlElement("w:cantSplit"))
        for i, value in enumerate(row_data):
            align = aligns[i]
            if first_col_center and i == 0:
                align = WD_ALIGN_PARAGRAPH.CENTER
            set_cell_text(row.cells[i], value, size=font_size, align=align)

    for row in table.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Cm(w)
    return table


def add_table_caption(doc, state, text):
    state["tbl"] += 1
    p = doc.add_paragraph(style="Caption Tabel")
    add_rich_text(p, f"Tabel {state['tbl_prefix']}.{state['tbl']} {text}", size=11)
    return p


def add_source(doc, text="Sumber: Dokumentasi penulis (2026)"):
    p = doc.add_paragraph(style="Sumber")
    add_rich_text(p, text, size=9, italic=True)
    return p


def add_figure(doc, state, path, caption, source="Sumber: Dokumentasi penulis (2026)",
               max_w=14.5, max_h=19.5):
    path = Path(path)
    with Image.open(path) as im:
        iw, ih = im.size
    ratio = iw / ih
    if ratio >= max_w / max_h:
        w = max_w
        h = w / ratio
    else:
        h = max_h
        w = h * ratio
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run()
    run.add_picture(str(path), width=Cm(w))
    state["fig"] += 1
    cap = doc.add_paragraph(style="Caption Gambar")
    add_rich_text(cap, f"Gambar {state['fig_prefix']}.{state['fig']} {caption}", size=11)
    if source:
        add_source(doc, source)
    return p


def add_note_box(doc, title, text, fill=NOTE_FILL, border=NOTE_BORDER):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _set_table_fixed(table, [14.5])
    cell = table.rows[0].cells[0]
    cell.width = Cm(14.5)
    set_cell_shading(cell, fill)
    set_cell_borders(cell, color=border, sz="8")
    set_cell_margins(cell, 100, 120, 100, 120)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run(title)
    _force_run_font(run, FONT, 10, True, False, BLACK)
    run2 = p.add_run(" " + text)
    _force_run_font(run2, FONT, 10, False, False, BLACK)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def add_code_block(doc, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _set_table_fixed(table, [14.5])
    cell = table.rows[0].cells[0]
    cell.width = Cm(14.5)
    set_cell_shading(cell, "F3F4F6")
    set_cell_borders(cell, color="9CA3AF", sz="4")
    set_cell_margins(cell, 80, 100, 80, 100)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    for i, line in enumerate(text.split("\n")):
        if i > 0:
            p.add_run().add_break()
        run = p.add_run(line)
        _force_run_font(run, "Consolas", 8.5, False, False, BLACK)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def add_page_field(paragraph):
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    run._r.append(fld_begin)
    run2 = paragraph.add_run()
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    run2._r.append(instr)
    run3 = paragraph.add_run()
    sep = OxmlElement("w:fldChar")
    sep.set(qn("w:fldCharType"), "separate")
    run3._r.append(sep)
    run4 = paragraph.add_run("1")
    _force_run_font(run4, FONT, 10)
    run5 = paragraph.add_run()
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run5._r.append(end)


def add_footer_page_number(section, fmt="decimal", start=1):
    section.footer.is_linked_to_previous = False
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    add_page_field(p)

    sect_pr = section._sectPr
    pg_num = sect_pr.find(qn("w:pgNumType"))
    if pg_num is None:
        pg_num = OxmlElement("w:pgNumType")
        sect_pr.append(pg_num)
    pg_num.set(qn("w:fmt"), fmt)
    pg_num.set(qn("w:start"), str(start))


def clear_footer(section):
    section.footer.is_linked_to_previous = False
    p = section.footer.paragraphs[0]
    for r in list(p.runs):
        r._element.getparent().remove(r._element)


def add_toc_field(doc, instr, placeholder):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    begin.set(qn("w:dirty"), "true")
    run._r.append(begin)
    run2 = p.add_run()
    instr_el = OxmlElement("w:instrText")
    instr_el.set(qn("xml:space"), "preserve")
    instr_el.text = f" {instr} "
    run2._r.append(instr_el)
    run3 = p.add_run()
    sep = OxmlElement("w:fldChar")
    sep.set(qn("w:fldCharType"), "separate")
    run3._r.append(sep)
    run4 = p.add_run(placeholder)
    _force_run_font(run4, FONT, 11, False, True, RGBColor(120, 120, 120))
    run5 = p.add_run()
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run5._r.append(end)
    return p


def add_section(doc, fmt="decimal", start=1, page_numbers=True):
    section = doc.add_section(WD_SECTION.NEW_PAGE)
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(3)
    section.bottom_margin = Cm(3)
    section.left_margin = Cm(4)
    section.right_margin = Cm(2.5)
    section.header_distance = Cm(1.5)
    section.footer_distance = Cm(1.5)
    if page_numbers:
        add_footer_page_number(section, fmt=fmt, start=start)
    else:
        clear_footer(section)
    return section


def set_update_fields(doc):
    settings = doc.settings.element
    update = OxmlElement("w:updateFields")
    update.set(qn("w:val"), "true")
    settings.append(update)
