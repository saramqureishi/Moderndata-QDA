"""Convert the study guide markdown into a Word document (headings, tables, lists, code, bold, italics, inline code)."""
import re
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

INLINE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*\s][^*]*\*)")


def add_inline(par, text, bold=False, size=None):
    for piece in INLINE.split(text):
        if not piece:
            continue
        if piece.startswith("**") and piece.endswith("**"):
            run = par.add_run(piece[2:-2])
            run.bold = True
        elif piece.startswith("`") and piece.endswith("`"):
            run = par.add_run(piece[1:-1])
            run.font.name = "Consolas"
            run.font.color.rgb = RGBColor(0x8B, 0x1A, 0x1A)
        elif piece.startswith("*") and piece.endswith("*") and len(piece) > 2:
            run = par.add_run(piece[1:-1])
            run.italic = True
        else:
            run = par.add_run(piece)
        if bold:
            run.bold = True
        if size:
            run.font.size = size


def shade(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tc_pr.append(shd)


def flush_table(doc, rows):
    rows = [r for r in rows if not re.match(r"^\s*\|?\s*:?-{2,}", r)]
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    width = max(len(r) for r in cells)
    table = doc.add_table(rows=len(cells), cols=width)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(cells):
        for j in range(width):
            cell = table.cell(i, j)
            cell.text = ""
            add_inline(cell.paragraphs[0], row[j] if j < len(row) else "", bold=(i == 0), size=Pt(9.5))
            if i == 0:
                shade(cell, "D9E2F3")
    doc.add_paragraph()


def convert(src, dst):
    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    lines = open(src, encoding="utf-8").read().splitlines()
    table_rows, code, in_code = [], [], False
    for line in lines:
        if line.strip().startswith("```"):
            if in_code:
                par = doc.add_paragraph()
                run = par.add_run("\n".join(code))
                run.font.name = "Consolas"
                run.font.size = Pt(9.5)
                code, in_code = [], False
            else:
                in_code = True
            continue
        if in_code:
            code.append(line)
            continue
        if line.strip().startswith("|"):
            table_rows.append(line)
            continue
        if table_rows:
            flush_table(doc, table_rows)
            table_rows = []
        stripped = line.strip()
        if not stripped:
            continue
        if re.fullmatch(r"-{5,}", stripped):
            doc.add_page_break() if False else None
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", stripped)
        if m:
            level = len(m.group(1))
            doc.add_heading(m.group(2).replace("**", ""), level=min(level, 3) if level > 1 else 0 if line.startswith("# CS5802") else 1)
            continue
        m = re.match(r"^(\s*)[-*]\s+(.*)", line)
        if m:
            style = "List Bullet 2" if len(m.group(1)) >= 2 else "List Bullet"
            add_inline(doc.add_paragraph(style=style), m.group(2))
            continue
        m = re.match(r"^(\s*)(\d+)\.\s+(.*)", line)
        if m:
            par = doc.add_paragraph(style="List Bullet 2" if len(m.group(1)) >= 2 else None)
            add_inline(par, f"{m.group(2)}. {m.group(3)}")
            continue
        if stripped.startswith(">"):
            par = doc.add_paragraph(style="Intense Quote")
            add_inline(par, stripped.lstrip("> "))
            continue
        add_inline(doc.add_paragraph(), stripped)
    if table_rows:
        flush_table(doc, table_rows)
    doc.save(dst)


if __name__ == "__main__":
    convert(sys.argv[1], sys.argv[2])
