import os
import re
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
from docx.shared import Cm, Inches, Pt, RGBColor

from generate_capstone_diagrams import generate_all

BURGUNDY = RGBColor(139, 30, 63)
NAVY = RGBColor(26, 54, 93)
SLATE = RGBColor(71, 85, 105)
GREY = RGBColor(100, 116, 139)


def create_isra_logo(out_path: str):
    """Generate a crisp Isra University (IU) emblem PNG."""
    w, h = 520, 320
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    burgundy = (139, 30, 63)
    slate = (90, 98, 106)
    navy = (26, 54, 93)

    draw.rectangle([175, 35, 235, 52], fill=burgundy)
    draw.rectangle([193, 52, 217, 175], fill=burgundy)
    draw.rectangle([175, 175, 235, 192], fill=burgundy)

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
    draw.text(((w - (bbox[2] - bbox[0])) / 2, 215), text_main, fill=navy, font=font_lg)

    text_sub = "Faculty of Information Technology"
    bbox2 = draw.textbbox((0, 0), text_sub, font=font_sm)
    draw.text(((w - (bbox2[2] - bbox2[0])) / 2, 262), text_sub, fill=slate, font=font_sm)
    img.save(out_path, "PNG")


def set_cell_shading(cell, fill_hex: str):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_borders(cell, top=None, bottom=None):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = '<w:tcBorders %s>' % nsdecls("w")
    borders += '<w:left w:val="none"/><w:right w:val="none"/>'
    borders += f'<w:top w:val="single" w:sz="{top[0]}" w:space="0" w:color="{top[1]}"/>' if top else '<w:top w:val="none"/>'
    borders += f'<w:bottom w:val="single" w:sz="{bottom[0]}" w:space="0" w:color="{bottom[1]}"/>' if bottom else '<w:bottom w:val="none"/>'
    borders += '</w:tcBorders>'
    tcPr.append(parse_xml(borders))


def set_section_page_layout(section):
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.0)
    section.top_margin = Cm(2.3)
    section.bottom_margin = Cm(2.0)
    section.header_distance = Cm(1.0)
    section.footer_distance = Cm(1.0)


def set_page_number_format(section, fmt="decimal", start=None):
    sectPr = section._sectPr
    for child in list(sectPr):
        if child.tag.endswith("pgNumType"):
            sectPr.remove(child)
    attrs = f'w:fmt="{fmt}"'
    if start is not None:
        attrs += f' w:start="{start}"'
    sectPr.append(parse_xml(f'<w:pgNumType {nsdecls("w")} {attrs}/>'))


def add_field(run, field_text: str):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> %s </w:instrText>' % (nsdecls("w"), field_text))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def configure_running_header_footer(section, logo_path: str):
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False

    # Running Header (Logo left + University/Faculty/Title right + Burgundy bottom rule)
    hdr = section.header
    for p in list(hdr.paragraphs):
        p._element.getparent().remove(p._element)
    htbl = hdr.add_table(rows=1, cols=2, width=Cm(16.0))
    htbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_left, c_right = htbl.rows[0].cells
    c_left.width = Cm(3.0)
    c_right.width = Cm(13.0)
    set_cell_borders(c_left, bottom=(12, "8B1E3F"))
    set_cell_borders(c_right, bottom=(12, "8B1E3F"))

    p_l = c_left.paragraphs[0]
    p_l.paragraph_format.space_after = Pt(2)
    p_l.add_run().add_picture(logo_path, width=Inches(0.55))

    p_r = c_right.paragraphs[0]
    p_r.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_r.paragraph_format.space_after = Pt(2)
    p_r.paragraph_format.line_spacing = 1.05
    r1 = p_r.add_run("Isra University\n")
    r1.bold = True
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(9)
    r1.font.color.rgb = BURGUNDY
    r2 = p_r.add_run("Faculty of Information Technology – Department of Computer Science\n")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = NAVY
    r3 = p_r.add_run("Graduation Project Report – SentinelWAF")
    r3.italic = True
    r3.font.name = "Times New Roman"
    r3.font.size = Pt(8.5)
    r3.font.color.rgb = GREY

    # Running Footer (Left: Graduation Project Report | Right: Page X)
    ftr = section.footer
    for p in list(ftr.paragraphs):
        p._element.getparent().remove(p._element)
    ftbl = ftr.add_table(rows=1, cols=2, width=Cm(16.0))
    ftbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    f_left, f_right = ftbl.rows[0].cells
    f_left.width = Cm(10.0)
    f_right.width = Cm(6.0)
    set_cell_borders(f_left, top=(6, "CBD5E1"))
    set_cell_borders(f_right, top=(6, "CBD5E1"))

    pf_l = f_left.paragraphs[0]
    pf_l.paragraph_format.space_before = Pt(3)
    rl = pf_l.add_run("Graduation Project Report")
    rl.font.name = "Times New Roman"
    rl.font.size = Pt(9)
    rl.font.color.rgb = GREY

    pf_r = f_right.paragraphs[0]
    pf_r.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pf_r.paragraph_format.space_before = Pt(3)
    rr1 = pf_r.add_run("Page ")
    rr1.font.name = "Times New Roman"
    rr1.font.size = Pt(9)
    rr1.font.color.rgb = GREY
    rr2 = pf_r.add_run()
    rr2.font.name = "Times New Roman"
    rr2.font.size = Pt(9)
    rr2.font.color.rgb = GREY
    add_field(rr2, "PAGE")


def set_rtl_paragraph(p):
    pPr = p._p.get_or_add_pPr()
    pPr.append(parse_xml(f'<w:bidi {nsdecls("w")}/>'))
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT


def clean_markdown_text(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\(file:///[^)]+\)", r"\1", text)
    text = text.replace("$$", "").replace("$", "")
    text = text.replace(r"\sum_{i=1}^{n} p(x_i)\log_2 p(x_i)", "∑ p(xᵢ) log₂ p(xᵢ)")
    text = text.replace(r"\sum_i w_{c,i} x_i", "∑ w_{c,i} xᵢ")
    text = text.replace(r"\in \{2,3,4\}", "∈ {2, 3, 4}")
    text = text.replace(r"\cdot", "·")
    return text


def add_formatted_runs(p, text: str, base_size=12, base_color=None, italic=False, rtl=False):
    text = clean_markdown_text(text)
    tokens = re.split(r"(\*\*.*?\*\*|\*[^*]+\*|`[^`]+`)", text)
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
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            r = p.add_run(tok[1:-1])
            r.italic = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(base_size)
            if base_color:
                r.font.color.rgb = base_color
        elif tok.startswith("`") and tok.endswith("`"):
            r = p.add_run(tok[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(max(base_size - 1, 9))
            r.font.color.rgb = NAVY
        else:
            r = p.add_run(tok)
            r.italic = italic
            r.font.name = "Times New Roman"
            r.font.size = Pt(base_size)
            if base_color:
                r.font.color.rgb = base_color
        if rtl:
            r._r.get_or_add_rPr().append(parse_xml(f'<w:rtl {nsdecls("w")}/>'))


def add_styled_table(doc, rows_raw):
    if not rows_raw:
        return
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
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            if r_idx == 0:
                set_cell_shading(cell, "1A365D")
                r = p.add_run(clean_markdown_text(val).replace("**", "").replace("`", ""))
                r.bold = True
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)
                r.font.color.rgb = RGBColor(255, 255, 255)
            else:
                add_formatted_runs(p, val, base_size=10)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def add_code_box(doc, lines):
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.rows[0].cells[0]
    set_cell_shading(cell, "F1F5F9")
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run("\n".join(lines))
    r.font.name = "Consolas"
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(15, 23, 42)
    doc.add_paragraph()


def add_figure_image(doc, img_path: str, caption: str, width_in=5.8):
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(3)
        p_img.add_run().add_picture(img_path, width=Inches(width_in))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(8)
    add_formatted_runs(p_cap, caption, base_size=10, italic=True, base_color=SLATE)


def build_cover_page(doc, logo_path: str):
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_after = Pt(10)
    p_logo.add_run().add_picture(logo_path, width=Inches(2.3))

    for txt, size, color in [
        ("Faculty of Information Technology", 14, NAVY),
        ("Department of Computer Science", 13, NAVY),
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(txt)
        r.bold = True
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
    r_title.font.size = Pt(17)
    r_title.font.color.rgb = BURGUNDY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("An Integrated Hybrid Machine Learning Web Application Firewall, Dynamic URL/Form Scanner, and Static Source Code Auditor")
    r_sub.italic = True
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(12)
    r_sub.font.color.rgb = SLATE

    p_desc = doc.add_paragraph()
    p_desc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_desc.paragraph_format.space_after = Pt(14)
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


def add_front_matter_lists(doc):
    # Table of Contents
    doc.add_page_break()
    h_toc = doc.add_heading("Table of Contents", level=1)
    h_toc.runs[0].font.color.rgb = BURGUNDY
    p_toc = doc.add_paragraph("[[INSERT_NATIVE_TOC]]")
    p_toc.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # List of Figures
    doc.add_page_break()
    h_lof = doc.add_heading("List of Figures", level=1)
    h_lof.runs[0].font.color.rgb = BURGUNDY
    figs = [
        "Figure 1: Development methodology and project phases",
        "Figure 2: Use case diagram of the system",
        "Figure 3: System architecture",
        "Figure 4: Class diagram",
        "Figure 5: Sequence diagram for HTTP request inspection",
        "Figure 6: Entity–relationship diagram",
        "Figure 7: User interface design of Request Inspector",
        "Figure 8: Main feature execution – multi-layer AI inference and remediation",
        "Figure 9: Gantt chart – planned vs actual schedule",
    ]
    for f in figs:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        add_formatted_runs(p, f, base_size=11)

    # List of Tables
    doc.add_page_break()
    h_lot = doc.add_heading("List of Tables", level=1)
    h_lot.runs[0].font.color.rgb = BURGUNDY
    tables = [
        "Table 1: Mapping of the report to ABET CAC Student Outcomes (Computer Science)",
        "Table 2: Mapping to the programme learning outcomes (national accreditation)",
        "Table 3: AI tools used in the project",
        "Table 4: Project objectives",
        "Table 5: Comparison of related work and existing systems",
        "Table 6: Functional requirements",
        "Table 7: Non-functional requirements (ISO/IEC 25010 quality characteristics)",
        "Table 8: Use case description: UC-01 Inspect HTTP Request",
        "Table 9: Realistic design constraints",
        "Table 10: Evaluation of design alternatives",
        "Table 11: Data dictionary: logs/waf_events.csv",
        "Table 12: Requirements traceability matrix",
        "Table 13: Development tools and technologies",
        "Table 14: System test cases",
        "Table 15: Evaluation of objectives",
        "Table 16: Individual contribution of team members",
        "Table 17: Risk register",
        "Table 18: Professional and ethical judgments made during the project",
    ]
    for t in tables:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        add_formatted_runs(p, t, base_size=11)


def convert_md_to_docx(md_path: str, docx_path: str, logo_path: str, fig_paths: list):
    doc = Document()

    # Section 1: Cover Page (no header/footer)
    sec1 = doc.sections[0]
    set_section_page_layout(sec1)

    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Times New Roman"
    normal_style.font.size = Pt(12)
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    h1 = doc.styles["Heading 1"]
    h1.font.name = "Times New Roman"
    h1.font.size = Pt(16)
    h1.font.bold = True
    h1.font.color.rgb = BURGUNDY

    for lvl, sz in [(2, 13.5), (3, 12)]:
        hs = doc.styles[f"Heading {lvl}"]
        hs.font.name = "Times New Roman"
        hs.font.size = Pt(sz)
        hs.font.bold = True
        hs.font.color.rgb = NAVY

    build_cover_page(doc, logo_path)

    # Section 2: Front Matter (Roman numerals starting at ii)
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    set_section_page_layout(sec2)
    configure_running_header_footer(sec2, logo_path)
    set_page_number_format(sec2, fmt="lowerRoman", start=2)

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
                 "| **Sultan Al-Baseet (ae2726)** | ML Pipeline, Dataset, WAF Engine & Serverless API | `dataset_builder.py`, `preprocess.py`, `train.py`, `waf_engine.py`, `api/scan.py`, Ch. 2, 4, 5 & 6 | 50% | |\n"
                 "| **Hamza Abu Rajab (202221525)** | DAST & SAST Scanners, Frontend UI/UX, Testing & Docs | `url_scanner.py`, `code_scanner.py`, `index.html`, `app.py`, `test_*.py`, Ch. 1, 3, 7, 8 & 9 | 50% | |")
    )
    lines = raw_text.splitlines()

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
    in_arabic_abstract = False
    in_main_body = False
    fig_counter = 0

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
                if not code_is_mermaid:
                    add_code_box(doc, code_buf)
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

        if stripped == "## List of Abbreviations":
            add_front_matter_lists(doc)

        if stripped.startswith("# "):
            in_arabic_abstract = False
            if not in_main_body:
                # Section 3: Main Body (Arabic numerals starting at 1)
                sec3 = doc.add_section(WD_SECTION.NEW_PAGE)
                set_section_page_layout(sec3)
                configure_running_header_footer(sec3, logo_path)
                set_page_number_format(sec3, fmt="decimal", start=1)
                in_main_body = True
            else:
                doc.add_page_break()
            h = doc.add_heading(stripped[2:].strip(), level=1)
            h.paragraph_format.space_before = Pt(0)
            h.paragraph_format.space_after = Pt(8)
        elif stripped.startswith("## "):
            in_arabic_abstract = (stripped == "## Arabic Abstract")
            if stripped in front_matter_breaks and not in_main_body and stripped != "## List of Abbreviations":
                doc.add_page_break()
            elif stripped == "## List of Abbreviations":
                doc.add_page_break()
            h = doc.add_heading(stripped[3:].strip(), level=1 if not in_main_body else 2)
            h.paragraph_format.space_before = Pt(8)
            h.paragraph_format.space_after = Pt(4)
        elif stripped.startswith("### "):
            if in_arabic_abstract:
                p = doc.add_paragraph()
                set_rtl_paragraph(p)
                add_formatted_runs(p, "**" + stripped[4:].strip() + "**", base_size=14, base_color=BURGUNDY, rtl=True)
            elif stripped.startswith("### Table "):
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(8)
                p.paragraph_format.space_after = Pt(3)
                add_formatted_runs(p, "**" + stripped[4:].strip() + "**", base_size=10, base_color=NAVY)
            else:
                h = doc.add_heading(stripped[4:].strip(), level=3)
                h.paragraph_format.space_before = Pt(8)
                h.paragraph_format.space_after = Pt(3)
        elif stripped.startswith("*Figure "):
            fig_counter += 1
            fig_idx = min(fig_counter - 1, len(fig_paths) - 1)
            add_figure_image(doc, fig_paths[fig_idx], stripped.strip("*"))
        else:
            # Inject missing Figures 6, 7, 8, 9 at their exact template locations
            p = doc.add_paragraph()
            if in_arabic_abstract:
                set_rtl_paragraph(p)
                add_formatted_runs(p, stripped, base_size=12, rtl=True)
            elif stripped.startswith("- ") or re.match(r"^\d+\.\s", stripped):
                p.paragraph_format.left_indent = Cm(0.6)
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.line_spacing = 1.5
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                add_formatted_runs(p, stripped, base_size=12)
            else:
                p.paragraph_format.space_after = Pt(6)
                p.paragraph_format.line_spacing = 1.5
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                add_formatted_runs(p, stripped, base_size=12)

            if stripped.startswith("The system stores labeled training/evaluation requests"):
                add_figure_image(doc, fig_paths[5], "Figure 6: Entity–relationship diagram")
            elif stripped.startswith("The primary web console"):
                pass
            elif stripped.startswith("- **Layer 4 (Collapsible Engineering Lab):**"):
                add_figure_image(doc, fig_paths[6], "Figure 7: User interface design of Request Inspector")
            elif stripped.startswith("- **Challenge 3 (UI Complexity):**"):
                add_figure_image(doc, fig_paths[7], "Figure 8: Main feature execution – multi-layer AI inference and remediation")
            elif stripped.startswith("The project was executed over 4 structured milestones"):
                add_figure_image(doc, fig_paths[8], "Figure 9: Gantt chart – planned vs actual schedule")

        i += 1

    flush_table()
    doc.save(docx_path)
    print(f"[OK] Saved Template-Matched Capstone DOCX to: {docx_path}")


if __name__ == "__main__":
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    md_file = os.path.join(base, "docs", "Isra_University_Capstone_Report_Filled.md")
    docx_file = os.path.join(base, "docs", "Isra_University_Capstone_Report_Final.docx")
    logo_file = os.path.join(base, "docs", "isra_logo.png")
    fig_dir = os.path.join(base, "docs", "figures")
    create_isra_logo(logo_file)
    fig_paths = generate_all(fig_dir)
    convert_md_to_docx(md_file, docx_file, logo_file, fig_paths)
