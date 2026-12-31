#!/usr/bin/env python3
"""
Generate the .docx files for MATH 1280 from the Markdown sources, so the .md and
.docx never drift apart. Times New Roman at 1.5 spacing, block paragraphs,
left-aligned headings, real Word tables, hanging-indent references with
clickable links. Discussion posts have no title page; assignments get an APA
title page.

Usage:  python3 build_docx.py
Output: every .docx listed in JOBS
"""

import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

FONT = "Times New Roman"
import os
SPACING = float(os.environ.get("SPACING", "2"))  # MATH 1280 rubric requires double spacing (instructor deducted for 1.5)
MONO = "Courier New"
HERE = Path(__file__).resolve().parent

AUTHOR = "Nicanor Maswili"
AFFIL = "Department of Computer Science, University of the People"
COURSE = "MATH 1280: Introduction to Statistics"
INSTRUCTOR = "Yusuf Babatunde Hammed"

# (source, output, title_page, due date)
JOBS = [
    ("Unit1_Sampling_and_Data/Assignment/Unit1_Assignment_Activity.md",
     "Unit1_Sampling_and_Data/Assignment/Unit1_Assignment_Activity.docx", True, "November 18, 2026"),
    ("Unit2_Descriptive_Statistics/Assignment/Unit2_Assignment_Activity.md",
     "Unit2_Descriptive_Statistics/Assignment/Unit2_Assignment_Activity.docx", True, "November 25, 2026"),
    ("Unit2_Descriptive_Statistics/Discussion/Unit2_Discussion_Post.md",
     "Unit2_Descriptive_Statistics/Discussion/Unit2_Discussion_Post.docx", False, "November 25, 2026"),
    ("Unit3_Probability_Topics/Assignment/Unit3_Assignment_Activity.md",
     "Unit3_Probability_Topics/Assignment/Unit3_Assignment_Activity.docx", True, "December 2, 2026"),
    ("Unit4_Discrete_Random_Variables/Assignment/Unit4_Assignment_Activity.md",
     "Unit4_Discrete_Random_Variables/Assignment/Unit4_Assignment_Activity.docx", True, "December 9, 2026"),
    ("Unit5_Geometric_Hypergeometric_Poisson/Assignment/Unit5_Assignment_Activity.md",
     "Unit5_Geometric_Hypergeometric_Poisson/Assignment/Unit5_Assignment_Activity.docx", True, "December 16, 2026"),
    ("Unit5_Geometric_Hypergeometric_Poisson/Discussion/Unit5_Discussion_Post.md",
     "Unit5_Geometric_Hypergeometric_Poisson/Discussion/Unit5_Discussion_Post.docx", False, "December 16, 2026"),
    ("Unit6_Continuous_Random_Variables/Assignment/Unit6_Assignment_Activity.md",
     "Unit6_Continuous_Random_Variables/Assignment/Unit6_Assignment_Activity.docx", True, "December 23, 2026"),
    ("Unit7_Normal_Distribution/Discussion/Unit7_Discussion_Post.md",
     "Unit7_Normal_Distribution/Discussion/Unit7_Discussion_Post.docx", False, "December 30, 2026"),
    ("Unit7_Normal_Distribution/Assignment/Unit7_Assignment_Activity.md",
     "Unit7_Normal_Distribution/Assignment/Unit7_Assignment_Activity.docx", True, "December 30, 2026"),
    ("Unit8_Central_Limit_Theorem/Assignment/Unit8_Assignment_Activity.md",
     "Unit8_Central_Limit_Theorem/Assignment/Unit8_Assignment_Activity.docx", True, "January 6, 2027"),
]

URL = re.compile(r"(https?://\S+)")


def base(doc):
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(12)
    st.paragraph_format.line_spacing = SPACING
    st.paragraph_format.space_after = Pt(0)
    for h, sz in (("Title", 16), ("Heading 1", 13), ("Heading 2", 12), ("Heading 3", 12)):
        s = doc.styles[h]
        s.font.name = FONT
        s.font.size = Pt(sz)
        s.font.bold = True
        s.font.color.rgb = RGBColor(0, 0, 0)
        s.paragraph_format.line_spacing = SPACING
        s.paragraph_format.space_before = Pt(0)
        s.paragraph_format.space_after = Pt(0)
    for sec in doc.sections:
        sec.top_margin = sec.bottom_margin = Inches(1)
        sec.left_margin = sec.right_margin = Inches(1)


def run(p, text, bold=False, italic=False):
    r = p.add_run(text.replace("\x00", "*"))
    r.bold, r.italic = bold, italic
    r.font.name = FONT
    r.font.size = Pt(12)
    return r


def hyperlink(p, url):
    rid = p.part.relate_to(url, RT.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), rid)
    r = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), FONT)
    fonts.set(qn("w:hAnsi"), FONT)
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), "24")
    for el in (fonts, color, u, sz):
        rpr.append(el)
    r.append(rpr)
    t = OxmlElement("w:t")
    t.text = url
    r.append(t)
    h.append(r)
    p._p.append(h)


def inline(p, text):
    """Write text with **bold**, *italic*, and clickable URLs."""
    text = text.replace("\\*", "\x00")
    for chunk in re.split(r"(\*\*[^*]+\*\*)", text):
        if chunk.startswith("**") and chunk.endswith("**"):
            run(p, chunk[2:-2], bold=True)
            continue
        for i, seg in enumerate(chunk.split("*")):
            for piece in URL.split(seg):
                if URL.fullmatch(piece):
                    hyperlink(p, piece)
                elif piece:
                    # _{...} marks a subscript (used for statistical notation)
                    for j, part in enumerate(re.split(r"_\{([^}]*)\}", piece)):
                        if part:
                            r = run(p, part, italic=(i % 2 == 1))
                            r.font.subscript = j % 2 == 1


def para(doc, text="", align=None, block=False, indent=False, hanging=False):
    """Body text: double spaced; block=True adds space after (block style), indent=True indents."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = SPACING
    pf.space_after = Pt(10) if block else Pt(0)
    if indent:
        pf.first_line_indent = Inches(0.5)
    if hanging:
        pf.left_indent = Inches(0.5)
        pf.first_line_indent = Inches(-0.25)
    if align is not None:
        p.alignment = align
    inline(p, text)
    return p


def page_numbers(doc):
    """APA 7 page number, top right of every page."""
    for sec in doc.sections:
        p = sec.header.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r = p.add_run()
        r.font.name = FONT
        r.font.size = Pt(12)
        for tag, text in (("begin", None), (None, "PAGE"), ("end", None)):
            if tag:
                el = OxmlElement("w:fldChar")
                el.set(qn("w:fldCharType"), tag)
            else:
                el = OxmlElement("w:instrText")
                el.set(qn("xml:space"), "preserve")
                el.text = text
            r._r.append(el)


def head(doc, text, level=2, center=False):
    p = doc.add_heading(level=level)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT  # headings are always flush left
    r = p.add_run(text)
    r.bold = True
    r.font.name = FONT
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(0, 0, 0)


def mono(doc, lines):
    for line in lines:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.left_indent = Inches(0.3)
        r = p.add_run(line if line else " ")
        r.font.name = MONO
        r.font.size = Pt(9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def borders(cell, **edges):
    """Set APA-style horizontal rules on one cell, e.g. borders(c, top=12, bottom=4)."""
    tcpr = cell._tc.get_or_add_tcPr()
    tb = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        size = edges.get(edge)
        el.set(qn("w:val"), "single" if size else "nil")
        if size:
            el.set(qn("w:sz"), str(size))
            el.set(qn("w:color"), "000000")
        tb.append(el)
    tcpr.append(tb)


def table(doc, rows):
    """APA 7 table: rules above and below the header and at the bottom, no vertical lines."""
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [r for r in cells if not all(set(c) <= set("-: ") for c in r)]
    t = doc.add_table(rows=len(cells), cols=len(cells[0]))
    last = len(cells) - 1
    for i, row in enumerate(cells):
        for j, val in enumerate(row):
            cell = t.cell(i, j)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val.replace("**", ""))
            r.font.name = FONT
            r.font.size = Pt(11)
            r.bold = i == 0 or "**" in val
            edges = {}
            if i == 0:
                edges = {"top": 12, "bottom": 6}
            if i == last:
                edges["bottom"] = 12
            borders(cell, **edges)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def figure(doc, rel, folder):
    path = folder / rel
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    if path.exists():
        p.add_run().add_picture(str(path), width=Inches(6))
    else:
        run(p, f"[ Insert Logisim screenshot: {rel} ]", bold=True)


def bullet(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = SPACING
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.25)
    p.paragraph_format.space_after = Pt(0)
    run(p, "\u2022  ")
    inline(p, text)


def reference(doc, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = SPACING
    pf.left_indent = Inches(0.5)
    pf.first_line_indent = Inches(-0.5)
    pf.space_after = Pt(0)
    inline(p, text)


def blocks(lines):
    """Group Markdown lines into (kind, payload) blocks."""
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            yield "code", lines[i + 1:j]
            i = j + 1
        elif line.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            yield "table", lines[i:j]
            i = j
        elif line.startswith("#"):
            yield "head", line
            i += 1
        elif not line.strip():
            i += 1
        elif line.startswith("[CODE "):
            yield "code_file", line[len("[CODE "):].rstrip("]").strip()
            i += 1
        elif line.startswith("[FIGURE "):
            yield "figure", line[len("[FIGURE "):].rstrip("]").strip()
            i += 1
        else:
            j = i
            while (j < len(lines) and lines[j].strip() and lines[j][0] not in "#|`"
                   and not lines[j].startswith(("[FIGURE ", "[CODE "))
                   and not (j > i and re.match(r"(\d+\.|-) ", lines[j]))):
                j += 1
            yield "para", " ".join(l.strip() for l in lines[i:j])
            i = j


def build(src, out, title_page, due):
    lines = (HERE / src).read_text().splitlines()
    title = lines[0].lstrip("# ").strip()
    body = [l for l in lines[1:] if not re.match(r"\*\*(Course|Student|Instructor|Due):\*\*", l)]

    doc = Document()
    base(doc)
    page_numbers(doc)
    if title_page:
        for _ in range(4):
            para(doc, "", block=False)
        p = doc.add_paragraph(style="Title")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(title)
        r.bold = True
        r.font.name = FONT
        r.font.size = Pt(12)
        r.font.color.rgb = RGBColor(0, 0, 0)
        para(doc, "", block=False)
        for line in (AUTHOR, AFFIL, COURSE, INSTRUCTOR, due):
            if line:
                para(doc, line, align=WD_ALIGN_PARAGRAPH.CENTER, block=False)
        doc.add_page_break()
    head(doc, title, level=1)
    folder = (HERE / src).parent

    in_refs = False
    for kind, data in blocks(body):
        if kind == "head":
            level = len(data) - len(data.lstrip("#"))
            text = data.lstrip("# ").strip()
            if text == "References":
                if title_page:
                    doc.add_page_break()
                head(doc, text, level=1)
                in_refs = True
            else:
                head(doc, text, level=1 if level == 2 else 2)
        elif kind == "code":
            mono(doc, data)
        elif kind == "table":
            table(doc, data)
        elif kind == "figure":
            figure(doc, data, folder)
        elif kind == "code_file":
            path = folder / data
            para(doc, "**" + path.name + "**")
            mono(doc, path.read_text().splitlines())
        elif in_refs:
            reference(doc, data)
        elif data.startswith("- "):
            bullet(doc, data[2:])
        elif re.fullmatch(r"\*\*(Table|Figure) \d+\*\*", data) or re.fullmatch(r"\*[^*].*[^*]\*", data):
            para(doc, data)  # APA table/figure number and italic title: no indent
        elif re.match(r"\d+\. ", data):
            para(doc, data, hanging=True)
        elif data.startswith(("Word count", "**Question for the class")):
            para(doc, data)
        else:
            para(doc, data, block=True)  # block paragraphs, as in earlier units

    doc.save(HERE / out)
    print(f"Created {out}")


if __name__ == "__main__":
    for src, out, title_page, due in JOBS:
        if SPACING != 2:  # main file is double spaced; any other SPACING writes a separate copy
            out = out.replace(".docx", "_alt_spacing.docx")
        build(src, out, title_page, due)
