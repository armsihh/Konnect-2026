import docx
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

import json, os

BLACK = RGBColor(0, 0, 0)
HERE = os.path.dirname(os.path.abspath(__file__))
# Output folder: env D6_OUT, else <repo>/d6/out (git-ignored, like every .docx in this repo).
OUTDIR = os.environ.get("D6_OUT") or os.path.join(HERE, "..", "out")

# Member names and student IDs are NOT stored in the repo (team rule: no names or IDs in git).
# They come from members.local.json next to this file (git-ignored), e.g.
#   {"MZ": ["Full Name", "23i-xxxx"], "AT": [...], "AF": [...], "WS": [...]}
# Without that file (or with D6_INITIALS=1) the documents use initials.
_INITIALS = ["MZ", "AT", "AF", "WS"]
_local = os.path.join(HERE, "members.local.json")
if os.path.exists(_local) and not os.environ.get("D6_INITIALS"):
    _m = json.load(open(_local, encoding="utf-8"))
    NAMES = {k: _m[k][0] for k in _INITIALS}
    MEMBERS = [tuple(_m[k]) for k in _INITIALS]
else:
    NAMES = {k: k for k in _INITIALS}
    MEMBERS = [(k, "student ID") for k in _INITIALS]


def expand(text):
    """Replace {MZ} {AT} {AF} {WS} tokens with names (or initials)."""
    for k, v in NAMES.items():
        text = text.replace("{" + k + "}", v)
    return text


def new_doc():
    d = docx.Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21.0), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2.2)
    s.top_margin = s.bottom_margin = Cm(2.0)
    st = d.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(11)
    st.font.color.rgb = BLACK
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    st.paragraph_format.space_after = Pt(6)
    for name, size in (("Heading 1", 15), ("Heading 2", 12.5), ("Heading 3", 11.5), ("Title", 22)):
        h = d.styles[name]
        h.font.color.rgb = BLACK
        h.font.name = "Calibri"
        h.font.size = Pt(size)
        h.font.bold = True
        rpr = h.element.get_or_add_rPr()
        rpr.rFonts.set(qn("w:asciiTheme"), "") if False else None
        for att in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            rf = rpr.find(qn("w:rFonts"))
            if rf is not None and rf.get(qn(att)) is not None:
                del rf.attrib[qn(att)]
        rf = rpr.find(qn("w:rFonts"))
        if rf is not None:
            rf.set(qn("w:ascii"), "Calibri"); rf.set(qn("w:hAnsi"), "Calibri")
    return d


def footer(d, text):
    p = d.sections[0].footer.paragraphs[0]
    p.text = text
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in p.runs:
        r.font.size = Pt(9); r.font.color.rgb = BLACK


def cover(d, title, subtitle, date="[TEAM: submission date]"):
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("NATIONAL UNIVERSITY OF COMPUTER AND EMERGING SCIENCES"); r.bold = True; r.font.size = Pt(13)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("CS3014 Applied Human-Computer Interaction"); r.font.size = Pt(12)
    for _ in range(3):
        d.add_paragraph()
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(title); r.bold = True; r.font.size = Pt(20)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(subtitle); r.font.size = Pt(13)
    for _ in range(3):
        d.add_paragraph()
    rows = [("Instructor", "Dr. Javeria Imtiaz"), ("Section", "BSCS-7B"),
            ("Team", "B05 Konnect")]
    rows += [("Member", f"{n} ({i})") for n, i in MEMBERS]
    rows += [("Date", date)]
    t = d.add_table(rows=0, cols=2); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for a, b in rows:
        c = t.add_row().cells
        c[0].text = a; c[1].text = b
        for cell in c:
            for pp in cell.paragraphs:
                for rr in pp.runs:
                    rr.font.size = Pt(11.5)
        c[0].paragraphs[0].runs[0].bold = True
        c[0].width = Cm(4); c[1].width = Cm(9)
    d.add_page_break()


def h(d, text, level=1):
    return d.add_heading(expand(text), level=level)


def para(d, text, bold=False, italic=False, size=None, after=None):
    p = d.add_paragraph()
    _runs(p, text, bold, italic, size)
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    return p


def _runs(p, text, bold=False, italic=False, size=None):
    # **bold** inline markup
    parts = expand(text).split("**")
    for i, part in enumerate(parts):
        if not part:
            continue
        r = p.add_run(part)
        r.bold = bold or (i % 2 == 1)
        r.italic = italic
        r.font.color.rgb = BLACK
        if size:
            r.font.size = Pt(size)


def bullets(d, items, style="List Bullet"):
    for it in items:
        p = d.add_paragraph(style=style)
        _runs(p, it)
        p.paragraph_format.space_after = Pt(3)


def numbered(d, items):
    bullets(d, items, "List Number")


def _shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcol)
    tcPr.append(shd)


def table(d, header, rows, widths=None, size=9.5):
    t = d.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    for i, txt in enumerate(header):
        c = t.rows[0].cells[i]
        c.text = ""
        _runs(c.paragraphs[0], txt, bold=True, size=size)
        _shade(c, "E7E6E6")
    # repeat header row
    trPr = t.rows[0]._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader"); el.set(qn("w:val"), "true"); trPr.append(el)
    for row in rows:
        cells = t.add_row().cells
        for i, txt in enumerate(row):
            cells[i].text = ""
            lines = str(txt).split("\n")
            _runs(cells[i].paragraphs[0], lines[0], size=size)
            for ln in lines[1:]:
                _runs(cells[i].add_paragraph(), ln, size=size)
            for pp in cells[i].paragraphs:
                pp.paragraph_format.space_after = Pt(2)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def boxed(d, text, size=10):
    t = d.add_table(rows=1, cols=1); t.style = "Table Grid"
    c = t.rows[0].cells[0]; c.text = ""
    lines = text.split("\n")
    _runs(c.paragraphs[0], lines[0], size=size)
    for ln in lines[1:]:
        _runs(c.add_paragraph(), ln, size=size)
    _shade(c, "F2F2F2")
    d.add_paragraph().paragraph_format.space_after = Pt(2)
