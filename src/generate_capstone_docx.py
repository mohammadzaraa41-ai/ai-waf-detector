import os
import re
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Pt, RGBColor


def create_isra_logo(out_path: str):
    """Generate a crisp, high-resolution Isra University (IU) emblem PNG for the cover page."""
    w, h = 520, 320
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    burgundy = (139, 30, 63)
    slate = (90, 98, 106)
    navy = (26, 54, 93)

    # Stylized "I" (burgundy)
    draw.rectangle([175, 35, 235, 52], fill=burgundy)
    draw.rectangle([193, 52, 217, 175], fill=burgundy)
    draw.rectangle([175, 175, 235, 192], fill=burgundy)

    # Stylized "U" (slate)
    draw.rectangle([240, 58, 264, 150], fill=slate)
    draw.rectangle([316, 58, 340, 150], fill=slate)
    draw.arc([240, 105, 340, 195], start=0, end=180, fill=slate, width=24)

    try:
        font_lg = ImageFont.truetype("arialbd.ttf", 34)
        font_sm = ImageFont.truetype("arial.ttf", 22)
    except Exception:
        font_lg = ImageFont.load_default()
        font_sm = ImageFont.load_default()

    text_main = "ISRA UNIVERSITY"
    bbox = draw.textbbox((0, 0), text_main, font=font_lg)
    tw = bbox[2] - bbox[0]
    draw.text(((w - tw) / 2, 215), text_main, fill=navy, font=font_lg)

    text_sub = "Faculty of Information Technology"
    bbox2 = draw.textbbox((0, 0), text_sub, font=font_sm)
    tw2 = bbox2[2] - bbox2[0]
    draw.text(((w - tw2) / 2, 262), text_sub, fill=slate, font=font_sm)

    img.save(out_path, "PNG")


def set_cell_shading(cell, fill_hex: str):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def add_page_number_to_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.font.name = "Times New Roman"
    run.font.size = Pt(10)
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def add_formatted_runs(p, text: str, base_size=12, base_color=None, italic=False):
    """Parse **bold** and `code` inline markdown into proper Word runs."""
    # Clean LaTeX $...$ wrappers for clean Word display
    text = text.replace("$$", "").replace("$", "")
    tokens = re.split(r"(\*\*.*?\*\*|`[^`]+`)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = p.add_run(tok[2:-2])
            r.bold = True
            r.italic = italic
            r.font.name = "Times New Roman"
            r.font.size = Pt(base_size)
            if base_color:
                r.font.color.rgb = base_color
        elif tok.startswith("`") and tok.endswith("`"):
            r = p.add_run(tok[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(max(base_size - 1, 9))
            r.font.color.rgb = RGBColor(30, 58, 138)
        else:
            r = p.add_run(tok)
            r.italic = italic
            r.font.name = "Times New Roman"
            r.font.size = Pt(base_size)
            if base_color:
                r.font.color.rgb = base_color


def add_styled_table(doc, rows_raw):
    if not rows_raw:
        return
    # Filter out separator row | :--- | :--- |
    parsed = []
    for line in rows_raw:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(re.match(r"^:?-{2,}:?$", c) for c in cells):
            continue
        parsed.append(cells)

    if not parsed:
        return

    num_cols = max(len(r) for r in parsed)
    table = doc.add_table(rows=len(parsed), cols=num_cols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for r_idx, row_vals in enumerate(parsed):
        row_cells = table.rows[r_idx].cells
        for c_idx in range(num_cols):
            val = row_vals[c_idx] if c_idx < len(row_vals) else ""
            val = val.replace("<br>", "\n")
            cell = row_cells[c_idx]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            if r_idx == 0:
                set_cell_shading(cell, "1A365D")
                r = p.add_run(val.replace("**", ""))
                r.bold = True
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)
                r.font.color.rgb = RGBColor(255, 255, 255)
            else:
                add_formatted_runs(p, val, base_size=10)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)


def add_code_or_diagram_box(doc, lines, is_mermaid=False):
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.rows[0].cells[0]
    set_cell_shading(cell, "F1F5F9")
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.1
    if is_mermaid:
        hdr = p.add_run("[System Architecture / UML Diagram Specification]\n")
        hdr.bold = True
        hdr.font.name = "Times New Roman"
        hdr.font.size = Pt(10)
        hdr.font.color.rgb = RGBColor(26, 54, 93)
    body_text = "\n".join(lines)
    r = p.add_run(body_text)
    r.font.name = "Consolas"
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(15, 23, 42)
    doc.add_paragraph()


def build_cover_page(doc, logo_path):
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_after = Pt(10)
    run_logo = p_logo.add_run()
    run_logo.add_picture(logo_path, width=Inches(2.4))

    for txt, size, bold, color in [
        ("Faculty of Information Technology", 14, True, RGBColor(26, 54, 93)),
        ("Department of Computer Science", 13, True, RGBColor(71, 85, 105)),
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(txt)
        r.bold = bold
        r.font.name = "Times New Roman"
        r.font.size = Pt(size)
        r.font.color.rgb = color

    doc.add_paragraph()

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(8)
    r_title = p_title.add_run("SENTINELWAF: AI-POWERED WEB VULNERABILITY DISCOVERY, SMART WAF & SAST PLATFORM")
    r_title.bold = True
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(18)
    r_title.font.color.rgb = RGBColor(26, 54, 93)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(16)
    r_sub = p_sub.add_run("An Integrated Hybrid Machine Learning Web Application Firewall, Dynamic URL/Form Scanner, and Static Source Code Auditor")
    r_sub.italic = True
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(12)
    r_sub.font.color.rgb = RGBColor(71, 85, 105)

    p_desc = doc.add_paragraph()
    p_desc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_desc.paragraph_format.space_after = Pt(16)
    r_desc = p_desc.add_run(
        "A Graduation Project Report submitted in partial fulfilment of the requirements for the degree of\n"
        "Bachelor of Science in Computer Science"
    )
    r_desc.font.name = "Times New Roman"
    r_desc.font.size = Pt(12)

    p_prep = doc.add_paragraph()
    p_prep.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_prep = p_prep.add_run("Prepared by")
    r_prep.bold = True
    r_prep.font.name = "Times New Roman"
    r_prep.font.size = Pt(12)

    add_styled_table(doc, [
        "| Student Name | Student ID |",
        "| :--- | :--- |",
        "| Sultan Al-Baseet | ae2726 |",
        "| Hamza Abu Rajab | 202221525 |",
    ])

    for line in [
        "Supervised by: Dr. Ali Al-Ibrahimi",
        "Graduation Project [I / II] – Course No. [_______]",
        "First Semester, Academic Year 2026/2027",
        "Amman – Jordan, December 2026",
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(line)
        r.bold = ("Supervised" in line or "Amman" in line)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    doc.add_page_break()


def convert_md_to_docx(md_path: str, docx_path: str, logo_path: str):
    doc = Document()

    # Configure A4 page & Isra University margins
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.0)
    section.top_margin = Cm(2.3)
    section.bottom_margin = Cm(2.0)
    add_page_number_to_footer(section)

    # Configure base Normal style
    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Times New Roman"
    normal_style.font.size = Pt(12)
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    for level, sz in [(1, 16), (2, 14), (3, 12)]:
        hs = doc.styles[f"Heading {level}"]
        hs.font.name = "Times New Roman"
        hs.font.size = Pt(sz)
        hs.font.bold = True
        hs.font.color.rgb = RGBColor(26, 54, 93)

    build_cover_page(doc, logo_path)

    with open(md_path, "r", encoding="utf-8") as f:
        raw_text = f.read()

    raw_text = (
        raw_text
        .replace("[Dr. Supervisor Name]", "Dr. Ali Al-Ibrahimi")
        .replace("| `[Student 1 Name]` | `[ID]` | | |\n| `[Student 2 Name]` | `[ID]` | | |\n| `[Student 3 Name]` | `[ID]` | | |\n| `[Student 4 Name]` | `[ID]` | | |",
                 "| Sultan Al-Baseet | ae2726 | | |\n| Hamza Abu Rajab | 202221525 | | |")
        .replace("| `[Student 1 Name]` | ML Pipeline, Dataset & Training | `dataset_builder.py`, `preprocess.py`, `train.py`, Ch. 2 & 6 | `[25%]` | |\n"
                 "| `[Student 2 Name]` | WAF Engine & Serverless API | `waf_engine.py`, `waf_server.py`, `api/scan.py`, Ch. 4 & 5 | `[25%]` | |\n"
                 "| `[Student 3 Name]` | DAST & SAST Scanners | `url_scanner.py`, `code_scanner.py`, Ch. 3 & 8 | `[25%]` | |\n"
                 "| `[Student 4 Name]` | Frontend UI/UX, Testing & Docs | `index.html`, `app.py`, `test_*.py`, Ch. 1, 7 & 9 | `[25%]` | |",
                 "| **Sultan Al-Baseet (`ae2726`)** | ML Pipeline, Dataset, WAF Engine & Serverless API | `dataset_builder.py`, `preprocess.py`, `train.py`, `waf_engine.py`, `api/scan.py`, Ch. 2, 4, 5 & 6 | 50% | |\n"
                 "| **Hamza Abu Rajab (`202221525`)** | DAST & SAST Scanners, Frontend UI/UX, Testing & Docs | `url_scanner.py`, `code_scanner.py`, `index.html`, `app.py`, `test_*.py`, Ch. 1, 3, 7, 8 & 9 | 50% | |")
    )
    lines = raw_text.splitlines()

    # Skip the cover section in MD (up to "## Declaration of Originality")
    start_idx = 0
    for idx, ln in enumerate(lines):
        if ln.strip() == "## Declaration of Originality":
            start_idx = idx
            break

    i = start_idx
    table_buf = []
    in_code = False
    code_is_mermaid = False
    code_buf = []

    def flush_table():
        nonlocal table_buf
        if table_buf:
            add_styled_table(doc, table_buf)
            table_buf = []

    front_matter_breaks = {
        "## Supervisor Certification and Committee Approval",
        "## Acknowledgements",
        "## Abstract",
        "## Arabic Abstract",
        "## Student Outcomes Coverage Matrix",
        "## Declaration on the Use of AI Tools",
        "## List of Abbreviations",
    }

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            flush_table()
            if not in_code:
                in_code = True
                code_is_mermaid = "mermaid" in stripped.lower()
                code_buf = []
            else:
                add_code_or_diagram_box(doc, code_buf, is_mermaid=code_is_mermaid)
                in_code = False
                code_buf = []
            i += 1
            continue

        if in_code:
            code_buf.append(line)
            i += 1
            continue

        if stripped.startswith("|") and stripped.endswith("|"):
            table_buf.append(stripped)
            i += 1
            continue
        else:
            flush_table()

        if stripped == "---" or stripped == "":
            i += 1
            continue

        if stripped.startswith("# "):
            # Chapter or major top-level section -> new page
            doc.add_page_break()
            h = doc.add_heading(stripped[2:].strip(), level=1)
            h.paragraph_format.space_before = Pt(0)
            h.paragraph_format.space_after = Pt(8)
        elif stripped.startswith("## "):
            if stripped in front_matter_breaks:
                doc.add_page_break()
            h = doc.add_heading(stripped[3:].strip(), level=2)
            h.paragraph_format.space_before = Pt(10)
            h.paragraph_format.space_after = Pt(4)
        elif stripped.startswith("### "):
            h = doc.add_heading(stripped[4:].strip(), level=3)
            h.paragraph_format.space_before = Pt(8)
            h.paragraph_format.space_after = Pt(3)
        elif stripped.startswith("*Figure "):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(8)
            add_formatted_runs(p, stripped.strip("*"), base_size=10, italic=True)
        elif stripped.startswith("- ") or re.match(r"^\d+\.\s", stripped):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.5
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_formatted_runs(p, stripped, base_size=12)
        else:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.5
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_formatted_runs(p, stripped, base_size=12)

        i += 1

    flush_table()
    doc.save(docx_path)
    print(f"[OK] Saved Capstone DOCX to: {docx_path}")


if __name__ == "__main__":
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    md_file = os.path.join(base, "docs", "Isra_University_Capstone_Report_Filled.md")
    docx_file = os.path.join(base, "docs", "Isra_University_Capstone_Report_Final.docx")
    logo_file = os.path.join(base, "docs", "isra_logo.png")
    create_isra_logo(logo_file)
    convert_md_to_docx(md_file, docx_file, logo_file)
