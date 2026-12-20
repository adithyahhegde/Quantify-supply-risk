from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import sys

if len(sys.argv) != 2:
    raise SystemExit("Usage: format_manuscript_docx.py PATH_TO_DOCX")
path = Path(sys.argv[1])
doc = Document(path)

# Match the user's PES University Capacity Planning research-paper template.
for section in doc.sections:
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1.0)
    section.header_distance = Inches(0.5)
    section.footer_distance = Inches(0.5)
    sect_pr = section._sectPr
    borders = sect_pr.find(qn("w:pgBorders"))
    if borders is None:
        borders = OxmlElement("w:pgBorders")
        borders.set(qn("w:offsetFrom"), "page")
        sect_pr.append(borders)
    else:
        borders.set(qn("w:offsetFrom"), "page")
    for edge in ("top", "left", "bottom", "right"):
        el = borders.find(qn(f"w:{edge}"))
        if el is None:
            el = OxmlElement(f"w:{edge}")
            borders.append(el)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "8")
        el.set(qn("w:space"), "12")
        el.set(qn("w:color"), "808080")

def set_style_font(style, size=12, bold=None, italic=None):
    style.font.name = "Times New Roman"
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if italic is not None:
        style.font.italic = italic

normal = doc.styles["Normal"]
set_style_font(normal, 12)
normal.paragraph_format.line_spacing = 1.5
normal.paragraph_format.space_after = Pt(8)
normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

for name, size, before in [("Heading 1", 14, 24), ("Heading 2", 13, 10), ("Heading 3", 12, 10)]:
    st = doc.styles[name]
    set_style_font(st, size, bold=True)
    st.paragraph_format.space_before = Pt(before)
    st.paragraph_format.space_after = Pt(0)
    st.paragraph_format.keep_with_next = True

for name in ("Body Text", "First Paragraph"):
    if name in doc.styles:
        st = doc.styles[name]
        set_style_font(st, 12)
        st.paragraph_format.line_spacing = 1.5
        st.paragraph_format.space_after = Pt(8)
        st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

if "Image Caption" in doc.styles:
    st = doc.styles["Image Caption"]
    set_style_font(st, 9, bold=True)
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    st.paragraph_format.line_spacing = 1.0
    st.paragraph_format.space_before = Pt(4)
    st.paragraph_format.space_after = Pt(3)
if "Caption" in doc.styles:
    st = doc.styles["Caption"]
    set_style_font(st, 9, bold=True)
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    st.paragraph_format.line_spacing = 1.0

for p in list(doc.paragraphs):
    if not p.text.strip():
        continue
    style_name = p.style.name if p.style else "Normal"
    if style_name.startswith("Heading"):
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.keep_with_next = True
    elif style_name in ("Image Caption", "Caption"):
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if style_name == "Image Caption" else WD_ALIGN_PARAGRAPH.LEFT
    else:
        if style_name not in ("List Bullet", "List Number"):
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(8)
    for run in p.runs:
        run.font.name = "Times New Roman"
        run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Times New Roman")
        if style_name in ("Image Caption", "Caption") and run.font.size is None:
            run.font.size = Pt(9)

for table in doc.tables:
    table.style = "Table"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    tbl_pr = table._tbl.tblPr
    tbl_borders = tbl_pr.find(qn("w:tblBorders"))
    if tbl_borders is None:
        tbl_borders = OxmlElement("w:tblBorders")
        tbl_pr.append(tbl_borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        edge_el = tbl_borders.find(qn(f"w:{edge}"))
        if edge_el is None:
            edge_el = OxmlElement(f"w:{edge}")
            tbl_borders.append(edge_el)
        edge_el.set(qn("w:val"), "single")
        edge_el.set(qn("w:sz"), "4")
        edge_el.set(qn("w:color"), "B7B7B7")
    for row in table.rows:
        for cell in row.cells:
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for p in cell.paragraphs:
                p.paragraph_format.line_spacing = 1.0
                p.paragraph_format.space_after = Pt(2)
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                for run in p.runs:
                    run.font.name = "Times New Roman"
                    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Times New Roman")
                    if run.font.size is None or run.font.size.pt > 10:
                        run.font.size = Pt(10)

for shape in doc.inline_shapes:
    shape.width = Inches(min(5.9, shape.width.inches))
for p in doc.paragraphs:
    if p._p.xpath(".//w:drawing"):
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_together = True

# The course faculty member is not identified in the project record; use the faculty unit only.
first = doc.paragraphs[0] if doc.paragraphs else None
if first is not None and first.text != "PES UNIVERSITY":
    cover = [
        ("PES UNIVERSITY", 14, True, 8),
        ("100 ft Ring Road, Bengaluru – 560085, Karnataka, India", 11, False, 18),
        ("RESEARCH PROJECT", 12, True, 12),
        ("QUANTIFYING REPLENISHMENT DISRUPTION RISK FOR INDUSTRIAL SPARE PARTS", 14, True, 18),
        ("An Empirical Monte Carlo Study Using B2B Procurement Transactions", 12, True, 20),
        ("Submitted by", 11, False, 4),
        ("ADITHYA H HEGDE", 12, True, 2),
        ("PES1PG25MB432", 12, True, 2),
        ("MBA Trimester III", 12, True, 16),
        ("Submitted to", 11, False, 4),
        ("Faculty of Management & Commerce", 11, False, 2),
        ("PES University, Bengaluru", 11, False, 2),
        ("20 December 2026", 11, False, 10),
    ]
    for text, size, bold, after in cover:
        p = first.insert_paragraph_before(text)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(after)
        p.paragraph_format.line_spacing = 1.15
        for run in p.runs:
            run.font.name = "Times New Roman"
            run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Times New Roman")
            run.font.size = Pt(size)
            run.font.bold = bold
    spacer = first.insert_paragraph_before("")
    spacer.paragraph_format.space_after = Pt(4)


# Apply APA-style 0.5-inch hanging indents to reference entries while retaining
# the PES template's 1.5 line spacing and Times New Roman typography.
in_references = False
reference_count = 0
for p in doc.paragraphs:
    text = p.text.strip()
    style_name = p.style.name if p.style else "Normal"
    if text.lower() in {"references", "7. references", "8. references", "9. references"}:
        in_references = True
        continue
    if in_references and (style_name.startswith("Heading") or text.lower().startswith("appendix")):
        break
    if in_references and text:
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.first_line_indent = Inches(-0.5)
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(8)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        reference_count += 1

if reference_count == 0:
    raise SystemExit("APA formatting QA failed: no reference entries found after References heading")

doc.save(path)
print(f"Formatted {path}: A4, template margins, Times New Roman 12 pt, 1.5 spacing, border, title page and APA hanging-indent references ({reference_count} entries).")
