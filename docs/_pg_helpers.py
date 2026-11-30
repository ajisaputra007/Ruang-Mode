"""Docx styling helpers for the FashionStore process-group document."""

from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Calibri"
FONT_LIGHT = "Calibri Light"
NAVY = RGBColor(0x1F, 0x2A, 0x44)
NAVY_HEX = "1F2A44"
ORANGE = RGBColor(0xC5, 0x5A, 0x11)
ORANGE_HEX = "C55A11"
ORANGE_LIGHT = RGBColor(0xE8, 0x87, 0x3A)
BLUE = RGBColor(0x2E, 0x75, 0xB6)
INK = RGBColor(0x1F, 0x29, 0x37)
MUTED = RGBColor(0x59, 0x59, 0x59)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY = RGBColor(0x6C, 0x75, 0x7D)
HEADER_FILL = "1F2A44"
ZEBRA_FILL = "F7F9FC"
LIGHT_FILL = "F4F7FB"
BORDER = "D9E2F3"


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


def _force_style_font(style, name=FONT, size=None, bold=None, italic=None, color=None):
    style.font.name = name
    if size is not None:
        style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if italic is not None:
        style.font.italic = italic
    if color is not None:
        style.font.color.rgb = color
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), name)


def _add_style(doc, name, base="Normal", size=10, bold=False, italic=False,
               align=None, line=1.15, before=0, after=0, first_indent=None,
               left_indent=None, hanging=None, keep_next=False, color=None,
               all_caps=False):
    styles = doc.styles
    if name in [s.name for s in styles]:
        style = styles[name]
    else:
        from docx.enum.style import WD_STYLE_TYPE
        style = styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    style.base_style = styles[base]
    _force_style_font(style, FONT, size, bold, italic, color or INK)
    style.font.all_caps = all_caps
    pf = style.paragraph_format
    pf.line_spacing = line
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.keep_with_next = keep_next
    pf.widow_control = True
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
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.0)
    section.header_distance = Cm(1.1)
    section.footer_distance = Cm(1.0)

    normal = doc.styles["Normal"]
    _force_style_font(normal, FONT, 10, False, False, INK)
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.widow_control = True

    h1 = doc.styles["Heading 1"]
    _force_style_font(h1, FONT_LIGHT, 21, False, False, NAVY)
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h1.paragraph_format.line_spacing = 1.0
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(2)
    h1.paragraph_format.keep_with_next = True

    h2 = doc.styles["Heading 2"]
    _force_style_font(h2, FONT, 13.5, True, False, NAVY)
    h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.line_spacing = 1.05
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(4)
    h2.paragraph_format.keep_with_next = True

    h3 = doc.styles["Heading 3"]
    _force_style_font(h3, FONT, 11, True, False, BLUE)
    h3.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h3.paragraph_format.line_spacing = 1.05
    h3.paragraph_format.space_before = Pt(10)
    h3.paragraph_format.space_after = Pt(3)
    h3.paragraph_format.keep_with_next = True

    _add_style(doc, "Kicker", size=8.5, bold=True, color=ORANGE, all_caps=True,
               line=1.0, after=4, keep_next=True)
    _add_style(doc, "Subtitle", size=9.5, italic=True, color=MUTED, line=1.0,
               after=8, keep_next=True)
    _add_style(doc, "Body Text", size=10, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line=1.15,
               after=6)
    _add_style(doc, "Caption Tabel", size=8.5, bold=True, color=NAVY,
               align=WD_ALIGN_PARAGRAPH.LEFT, line=1.0, before=10, after=3,
               keep_next=True)
    _add_style(doc, "Caption Gambar", size=8.5, italic=True, color=MUTED,
               align=WD_ALIGN_PARAGRAPH.CENTER, line=1.0, before=4, after=1,
               keep_next=True)
    _add_style(doc, "Source", size=7.5, italic=True, color=MUTED,
               align=WD_ALIGN_PARAGRAPH.CENTER, line=1.0, after=8)
    _add_style(doc, "Table Text", size=8.5, line=1.0, before=0, after=0)
    _add_style(doc, "Table Header", size=8.5, bold=True, color=WHITE, line=1.0,
               before=0, after=0)
    _add_style(doc, "Callout", size=9.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line=1.2,
               before=0, after=0)
    _add_style(doc, "Small", size=8.5, color=MUTED, line=1.1, after=4)
    _add_style(doc, "Tiny", size=7.5, color=MUTED, line=1.0, after=2)
    _add_style(doc, "Signature", size=10, line=1.2, after=0)


def add_rich_text(paragraph, text, size=10, bold=False, italic=False, color=None,
                  name=FONT):
    parts = re.split(r"(\*\*.+?\*\*)", str(text))
    for part in parts:
        if not part:
            continue
        is_bold = part.startswith("**") and part.endswith("**")
        clean = part[2:-2] if is_bold else part
        run = paragraph.add_run(clean)
        _force_run_font(run, name, size, bold or is_bold, italic, color or INK)


def body(doc, text, indent=False, after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY, keep_next=False):
    p = doc.add_paragraph(style="Body Text")
    p.alignment = align
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.keep_with_next = keep_next
    if indent:
        p.paragraph_format.first_line_indent = Cm(0.75)
    add_rich_text(p, text, size=10)
    return p


def bullet(doc, text, level=0, marker="\u2022"):
    left = 0.55 + level * 0.45
    p = doc.add_paragraph(style="Body Text")
    p.paragraph_format.left_indent = Cm(left)
    p.paragraph_format.first_line_indent = Cm(-0.3)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(left))
    p.paragraph_format.space_after = Pt(3)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(f"{marker}\t")
    _force_run_font(run, FONT, 10, False, False, ORANGE if marker == "\u2022" else INK)
    add_rich_text(p, text, size=10)
    return p


def numbered(doc, items, start=1):
    for i, text in enumerate(items, start=start):
        bullet(doc, text, marker=f"{i}.")


def heading1(doc, kicker, title, subtitle=None, page_break=True):
    p = doc.add_paragraph(style="Kicker")
    p.paragraph_format.page_break_before = page_break
    add_rich_text(p, kicker, size=8.5, bold=True, color=ORANGE)

    h = doc.add_paragraph(style="Heading 1")
    add_rich_text(h, title, size=21, color=NAVY, name=FONT_LIGHT)

    if subtitle:
        s = doc.add_paragraph(style="Subtitle")
        add_rich_text(s, subtitle, size=9.5, italic=True, color=MUTED)

    rule = doc.add_paragraph()
    rule.paragraph_format.space_before = Pt(0)
    rule.paragraph_format.space_after = Pt(10)
    rule.paragraph_format.right_indent = Cm(12.2)
    p_pr = rule._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "18")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), ORANGE_HEX)
    p_bdr.append(bottom)
    p_pr.append(p_bdr)
    return h


def heading2(doc, text, page_break_before=False):
    p = doc.add_paragraph(style="Heading 2")
    if page_break_before:
        p.paragraph_format.page_break_before = True
    add_rich_text(p, text, size=13.5, bold=True, color=NAVY)
    return p


def heading3(doc, text):
    p = doc.add_paragraph(style="Heading 3")
    add_rich_text(p, text, size=11, bold=True, color=BLUE)
    return p


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_borders(cell, color=BORDER, sz="4", edges=("top", "left", "bottom", "right")):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        if edge in edges:
            el.set(qn("w:val"), "single")
            el.set(qn("w:sz"), sz)
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), color)
        else:
            el.set(qn("w:val"), "nil")
        borders.append(el)
    tc_pr.append(borders)


def set_cell_margins(cell, top=40, start=80, bottom=40, end=80):
    tc_pr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for tag, val in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tc_pr.append(mar)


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
    mar = OxmlElement("w:tblCellMar")
    for tag, val in (("top", 40), ("left", 80), ("bottom", 40), ("right", 80)):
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


def _keep_row_with_next(row):
    for cell in row.cells:
        for p in cell.paragraphs:
            p.paragraph_format.keep_with_next = True


def set_cell_text(cell, text, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT,
                  size=8.5, fill=None, color=None, italic=False,
                  valign=WD_ALIGN_VERTICAL.CENTER):
    cell.vertical_alignment = valign
    for extra in list(cell.paragraphs)[1:]:
        extra._element.getparent().remove(extra._element)
    p = cell.paragraphs[0]
    p.style = "Table Text"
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
        parts = re.split(r"(\*\*.+?\*\*)", line)
        for part in parts:
            if not part:
                continue
            is_bold = part.startswith("**") and part.endswith("**")
            clean = part[2:-2] if is_bold else part
            run = p.add_run(clean)
            _force_run_font(run, FONT, size, bold or is_bold, italic, color or INK)
    if fill:
        set_cell_shading(cell, fill)
    set_cell_borders(cell)
    set_cell_margins(cell)


def add_table(doc, headers, rows, widths, font_size=8.5, aligns=None,
              header_fill=HEADER_FILL, zebra=True, first_col_center=False,
              bold_first_col=False, header_color=WHITE):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _set_table_fixed(table, widths)
    if aligns is None:
        aligns = [WD_ALIGN_PARAGRAPH.LEFT] * len(headers)

    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        set_cell_text(cell, h, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
                      size=font_size, fill=header_fill, color=header_color)
        set_cell_borders(cell, color=header_fill, sz="4")
    _repeat_header(table.rows[0])

    for r_idx, row_data in enumerate(rows):
        row = table.add_row()
        tr_pr = row._tr.get_or_add_trPr()
        tr_pr.append(OxmlElement("w:cantSplit"))
        for i, value in enumerate(row_data):
            align = aligns[i]
            if first_col_center and i == 0:
                align = WD_ALIGN_PARAGRAPH.CENTER
            fill = ZEBRA_FILL if zebra and r_idx % 2 == 1 else None
            set_cell_text(row.cells[i], value, size=font_size, align=align,
                          fill=fill, bold=(bold_first_col and i == 0))

    for row in table.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Cm(w)

    # Keep the header with the first data row, and keep small tables on one page.
    _keep_row_with_next(table.rows[0])
    if len(rows) <= 8:
        for row in table.rows[:-1]:
            _keep_row_with_next(row)
    return table


def kv_table(doc, rows, widths=(4.4, 12.1), font_size=9, label_fill=LIGHT_FILL):
    table = doc.add_table(rows=0, cols=2)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _set_table_fixed(table, widths)
    for label, value in rows:
        row = table.add_row()
        tr_pr = row._tr.get_or_add_trPr()
        tr_pr.append(OxmlElement("w:cantSplit"))
        set_cell_text(row.cells[0], label, bold=True, size=font_size,
                      fill=label_fill, color=NAVY)
        set_cell_text(row.cells[1], value, size=font_size)
    for row in table.rows:
        row.cells[0].width = Cm(widths[0])
        row.cells[1].width = Cm(widths[1])
    for row in table.rows[:-1]:
        _keep_row_with_next(row)
    return table


def callout(doc, title, text, kind="info"):
    fills = {
        "info": ("EAF1FB", "2E75B6"),
        "warning": ("FFF4E5", "C55A11"),
        "success": ("E8F5E9", "548235"),
        "danger": ("FDECEA", "C00000"),
    }
    fill, border = fills.get(kind, fills["info"])
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _set_table_fixed(table, [16.5])
    cell = table.rows[0].cells[0]
    cell.width = Cm(16.5)
    set_cell_shading(cell, fill)
    set_cell_borders(cell, color=border, sz="4", edges=("left",))
    set_cell_margins(cell, 110, 150, 110, 150)
    p = cell.paragraphs[0]
    p.style = "Callout"
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.2
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run(title)
    _force_run_font(run, FONT, 9.5, True, False, NAVY)
    run2 = p.add_run(" " + text)
    _force_run_font(run2, FONT, 9.5, False, False, INK)
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(2)
    spacer.paragraph_format.line_spacing = 1.0
    return table


def stat_boxes(doc, items):
    fills = ["EAF1FB", "E6F4F1", "FBE5D6", "EFE9F9"]
    table = doc.add_table(rows=1, cols=len(items))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    widths = [16.5 / len(items)] * len(items)
    _set_table_fixed(table, widths)
    for i, (number, label, sublabel) in enumerate(items):
        cell = table.rows[0].cells[i]
        cell.width = Cm(widths[i])
        set_cell_shading(cell, fills[i % len(fills)])
        set_cell_borders(cell, color=fills[i % len(fills)], sz="4")
        set_cell_margins(cell, 140, 160, 120, 120)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(str(number))
        _force_run_font(r, FONT, 24, True, False, NAVY)
        p2 = cell.add_paragraph()
        p2.paragraph_format.space_before = Pt(2)
        p2.paragraph_format.space_after = Pt(0)
        p2.paragraph_format.line_spacing = 1.0
        r2 = p2.add_run(label)
        _force_run_font(r2, FONT, 8.5, True, False, INK)
        p3 = cell.add_paragraph()
        p3.paragraph_format.space_before = Pt(1)
        p3.paragraph_format.space_after = Pt(0)
        p3.paragraph_format.line_spacing = 1.0
        r3 = p3.add_run(sublabel)
        _force_run_font(r3, FONT, 7.5, False, False, MUTED)
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)
    spacer.paragraph_format.line_spacing = 1.0
    return table


def chips(doc, items):
    table = doc.add_table(rows=1, cols=len(items))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    widths = [16.5 / len(items)] * len(items)
    _set_table_fixed(table, widths)
    for i, (number, label, color) in enumerate(items):
        cell = table.rows[0].cells[i]
        cell.width = Cm(widths[i])
        set_cell_shading(cell, color)
        set_cell_borders(cell, color=color, sz="4")
        set_cell_margins(cell, 120, 120, 120, 100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(str(number))
        _force_run_font(r, FONT, 18, True, False, WHITE)
        p2 = cell.add_paragraph()
        p2.paragraph_format.space_before = Pt(2)
        p2.paragraph_format.space_after = Pt(0)
        p2.paragraph_format.line_spacing = 1.0
        r2 = p2.add_run(label)
        _force_run_font(r2, FONT, 7.0, True, False, WHITE)
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)
    spacer.paragraph_format.line_spacing = 1.0
    return table


def add_figure(doc, state, filename, caption, source_text="Sumber: Dokumentasi penulis (2026)",
               width=16.5, folder=None):
    path = Path(folder or (Path(__file__).resolve().parent / "diagrams" / "process-groups")) / filename
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run()
    run.add_picture(str(path), width=Cm(width))
    state["fig"] += 1
    cap = doc.add_paragraph(style="Caption Gambar")
    add_rich_text(cap, f"Gambar {state['prefix']}.{state['fig']} {caption}", size=8.5,
                  italic=True, color=MUTED)
    if source_text:
        s = doc.add_paragraph(style="Source")
        add_rich_text(s, source_text, size=7.5, italic=True, color=MUTED)
    return p


def add_table_caption(doc, state, text):
    state["tbl"] += 1
    p = doc.add_paragraph(style="Caption Tabel")
    add_rich_text(p, f"Tabel {state['prefix']}.{state['tbl']} {text}", size=8.5,
                  bold=True, color=NAVY)
    return p


def add_source(doc, text="Sumber: Dokumentasi penulis (2026)"):
    p = doc.add_paragraph(style="Source")
    add_rich_text(p, text, size=7.5, italic=True, color=MUTED)
    return p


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
    _force_run_font(run4, FONT, 7.5, False, False, MUTED)
    run5 = paragraph.add_run()
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run5._r.append(end)


def _clear_paragraph(p):
    for r in list(p.runs):
        r._element.getparent().remove(r._element)


def _bottom_border(p, color=BORDER, sz="4"):
    p_pr = p._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), sz)
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def setup_header_footer(section, doc_code):
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False

    header = section.header
    hp = header.paragraphs[0]
    _clear_paragraph(hp)
    hp.paragraph_format.tab_stops.add_tab_stop(Cm(16.5), WD_TAB_ALIGNMENT.RIGHT)
    hp.paragraph_format.space_after = Pt(0)
    r1 = hp.add_run("FASHIONSTORE  \u2022  PROSES GROUP PROYEK")
    _force_run_font(r1, FONT, 7.5, True, False, NAVY)
    hp.add_run("\t")
    r2 = hp.add_run(doc_code)
    _force_run_font(r2, FONT, 7.5, False, False, MUTED)
    _bottom_border(hp)

    footer = section.footer
    fp = footer.paragraphs[0]
    _clear_paragraph(fp)
    fp.paragraph_format.tab_stops.add_tab_stop(Cm(16.5), WD_TAB_ALIGNMENT.RIGHT)
    fp.paragraph_format.space_after = Pt(0)
    r3 = fp.add_run("Kelompok 2  \u2022  Manajemen Proyek Sistem Informasi  \u2022  Universitas Bina Sarana Informatika")
    _force_run_font(r3, FONT, 7.5, False, False, MUTED)
    fp.add_run("\t")
    r4 = fp.add_run("Halaman ")
    _force_run_font(r4, FONT, 7.5, False, False, MUTED)
    add_page_field(fp)


def add_section(doc, fmt="decimal", start=1, doc_code="MPSI-TA-2026-RM-PG"):
    section = doc.add_section(WD_SECTION.NEW_PAGE)
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.0)
    section.header_distance = Cm(1.1)
    section.footer_distance = Cm(1.0)
    setup_header_footer(section, doc_code)
    sect_pr = section._sectPr
    pg_num = sect_pr.find(qn("w:pgNumType"))
    if pg_num is None:
        pg_num = OxmlElement("w:pgNumType")
        sect_pr.append(pg_num)
    pg_num.set(qn("w:fmt"), fmt)
    pg_num.set(qn("w:start"), str(start))
    return section


def clear_header_footer(section):
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    for p in section.header.paragraphs:
        _clear_paragraph(p)
    for p in section.footer.paragraphs:
        _clear_paragraph(p)


def add_toc(doc, instr, placeholder, note=None):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(4)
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
    _force_run_font(run4, FONT, 9.5, False, True, MUTED)
    run5 = p.add_run()
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run5._r.append(end)
    if note:
        n = doc.add_paragraph(style="Tiny")
        add_rich_text(n, note, size=7.5, italic=True, color=MUTED)
    return p


def set_update_fields(doc):
    settings = doc.settings.element
    update = OxmlElement("w:updateFields")
    update.set(qn("w:val"), "true")
    settings.append(update)


def page_break(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run()
    run.add_break(7)  # WD_BREAK.PAGE
    return p


def spacer(doc, points=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(points)
    p.paragraph_format.line_spacing = 1.0
    return p
