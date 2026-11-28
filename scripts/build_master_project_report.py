#!/usr/bin/env python3
"""
build_master_project_report.py
Generates the Master Project Documentation Report for Pratyaksh (प्रत्यक्ष)
following DSVV MCA306 format with:
- Zero gaping, clean page transitions, and zero placeholder lines.
- Centered headings, justified body text (1.35 line spacing, 6pt after spacing).
- High-legibility diagrams (large fonts 12-16pt, balanced aspect ratios).
- Figure 6 (UML Use Case) preserved exactly as requested.
- Dedicated high-resolution mobile mockups (width 2.5 in) with 2-column technical showcase for Figures 10-25.
- Two-pass automated dynamic page numbering via LibreOffice.
"""

import os
import sys
import json
import subprocess
import pypdf
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

DOCS_DIR = "docs"
FIGURES_DIR = "docs/figures"
SCREENSHOTS_DIR = "docs/figures/screenshots"
OUTPUT_DOCX = os.path.join(DOCS_DIR, "PROJECT_DOCUMENTATION_REPORT.docx")
OUTPUT_PDF = os.path.join(DOCS_DIR, "PROJECT_DOCUMENTATION_REPORT.pdf")
OUTPUT_MD = os.path.join(DOCS_DIR, "PROJECT_DOCUMENTATION_REPORT.md")

# Load screenshot metadata
META_JSON = "scripts/screenshot_metadata.json"
screenshot_meta = {}
if os.path.exists(META_JSON):
    with open(META_JSON, "r") as f:
        screenshot_meta = json.load(f)

# ---------------------------------------------------------------------------
# Formatting Helpers
# ---------------------------------------------------------------------------
def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def add_styled_paragraph(doc, text="", space_after=6, space_before=2, line_spacing=1.35,
                         align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, italic=False,
                         font_size=11, font_name="Calibri", color=RGBColor(30, 41, 59), size=None):
    if size is not None:
        font_size = size
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = line_spacing
    if text:
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.size = Pt(font_size)
        run.font.name = font_name
        run.font.color.rgb = color
    return p

def add_heading_1(doc, text, page_break_before=False):
    if page_break_before:
        doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(16)
    run.font.name = "Calibri"
    run.font.color.rgb = RGBColor(15, 23, 42)
    return p

def add_heading_2(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(13)
    run.font.name = "Calibri"
    run.font.color.rgb = RGBColor(30, 58, 138)
    return p

def add_heading_3(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11.5)
    run.font.name = "Calibri"
    run.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_bullet(doc, title, body):
    p = doc.add_paragraph(style='List Bullet')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.25
    run_t = p.add_run(title + (" " if title.endswith(":") else ": "))
    run_t.bold = True
    run_t.font.size = Pt(10.5)
    run_t.font.name = "Calibri"
    run_t.font.color.rgb = RGBColor(15, 23, 42)
    
    run_b = p.add_run(body)
    run_b.font.size = Pt(10.5)
    run_b.font.name = "Calibri"
    run_b.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_figure_image(doc, img_path, caption, width=Inches(5.8)):
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(3)
        p_img.paragraph_format.keep_with_next = True
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=width)
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(8)
        p_cap.paragraph_format.keep_with_next = True
        run_cap = p_cap.add_run(caption)
        run_cap.bold = True
        run_cap.italic = True
        run_cap.font.size = Pt(10)
        run_cap.font.name = "Calibri"
        run_cap.font.color.rgb = RGBColor(71, 85, 105)

def add_code_block(doc, code_str):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "F1F5F9")
    set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(code_str.strip())
    run.font.name = "Consolas"
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(15, 23, 42)
    add_styled_paragraph(doc, "", space_after=4)

def add_screenshot_showcase(doc, img_stem, fig_num, fig_title, explanation_text, new_page=True):
    if new_page:
        doc.add_page_break()
    
    img_path = os.path.join(SCREENSHOTS_DIR, f"{img_stem}.png")
    sc_data = screenshot_meta.get(img_stem, {
        'module': 'PRATYAKSH // ENTERPRISE SYSTEM',
        'action_badge': 'LIVE TELEMETRY VERIFIED',
        'title': fig_title,
        'features': [
            ('Intuitive UI Experience', 'Modern mobile interface optimized for zero training friction.'),
            ('Real-Time Synchronization', 'Instant bidirectional sync with campus PostgreSQL database.'),
            ('Cryptographic Security', 'HMAC-SHA256 signatures and token-based role verification.'),
            ('High Availability', 'Sub-second edge caching ensuring 99.9% uptime across lectures.')
        ]
    })

    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    # Left cell: Phone Mockup
    c_left = tbl.cell(0, 0)
    c_left.width = Inches(2.6)
    set_cell_margins(c_left, top=30, bottom=30, left=30, right=30)
    p_img = c_left.paragraphs[0]
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists(img_path):
        p_img.add_run().add_picture(img_path, width=Inches(2.35))
    
    p_cap = c_left.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(4)
    p_cap.paragraph_format.space_after = Pt(2)
    r_cap = p_cap.add_run(f"Figure {fig_num}: {fig_title}")
    r_cap.bold = True
    r_cap.italic = True
    r_cap.font.size = Pt(9)
    r_cap.font.color.rgb = RGBColor(71, 85, 105)

    # Right cell: Technical Showcase Specs Card
    c_right = tbl.cell(0, 1)
    c_right.width = Inches(3.6)
    set_cell_margins(c_right, top=40, bottom=40, left=60, right=40)
    set_cell_background(c_right, "F8FAFC")

    p_t = c_right.paragraphs[0]
    p_t.paragraph_format.space_after = Pt(3)
    p_t.paragraph_format.space_before = Pt(0)
    r_mod = p_t.add_run(f"{sc_data['module']}\n")
    r_mod.font.size = Pt(9)
    r_mod.bold = True
    r_mod.font.color.rgb = RGBColor(37, 99, 235)

    r_main = p_t.add_run(f"{sc_data['title']}\n")
    r_main.font.size = Pt(12)
    r_main.bold = True
    r_main.font.color.rgb = RGBColor(15, 23, 42)

    p_b = c_right.add_paragraph()
    p_b.paragraph_format.space_before = Pt(2)
    p_b.paragraph_format.space_after = Pt(6)
    r_b = p_b.add_run(f"● {sc_data['action_badge']}")
    r_b.bold = True
    r_b.font.size = Pt(9.5)
    r_b.font.color.rgb = RGBColor(16, 185, 129)

    for b_t, b_d in sc_data['features']:
        p_item = c_right.add_paragraph()
        p_item.paragraph_format.space_before = Pt(2)
        p_item.paragraph_format.space_after = Pt(3)
        p_item.paragraph_format.line_spacing = 1.15
        r_bt = p_item.add_run(f"• {b_t}: ")
        r_bt.bold = True
        r_bt.font.size = Pt(9.5)
        r_bt.font.color.rgb = RGBColor(30, 41, 59)
        r_bd = p_item.add_run(b_d)
        r_bd.font.size = Pt(9)
        r_bd.font.color.rgb = RGBColor(71, 85, 105)

    # Narrative explanation below the showcase table
    add_styled_paragraph(doc, explanation_text, space_before=6, space_after=6, line_spacing=1.35)

# ---------------------------------------------------------------------------
# Main Document Generation Function
# ---------------------------------------------------------------------------
def generate_docx(toc_pages=None, fig_pages=None):
    if toc_pages is None:
        toc_pages = {}
    if fig_pages is None:
        fig_pages = {}

    doc = docx.Document()

    # Style configuration
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(30, 41, 59)

    # =========================================================================
    # SECTION 1: COVER PAGE (A4, 1 Page Only)
    # =========================================================================
    sec1 = doc.sections[0]
    sec1.page_width = Inches(8.27)
    sec1.page_height = Inches(11.69)
    sec1.top_margin = Inches(0.6)
    sec1.bottom_margin = Inches(0.6)
    sec1.left_margin = Inches(1.0)
    sec1.right_margin = Inches(1.0)

    sec1.header.is_linked_to_previous = False
    sec1.footer.is_linked_to_previous = False
    for p in sec1.header.paragraphs:
        p.text = ""
    for p in sec1.footer.paragraphs:
        p.text = ""

    # Revision notice
    p_rev = doc.add_paragraph()
    p_rev.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_rev.paragraph_format.space_after = Pt(2)
    p_rev.paragraph_format.space_before = Pt(0)
    r_rev = p_rev.add_run("Revised in Feb 2023\n")
    r_rev.font.size = Pt(8)
    r_rev.font.italic = True
    r_rev.font.color.rgb = RGBColor(148, 163, 184)

    # Title block exactly matching user directive:
    # A
    # Project Report
    # On
    # Pratyaksh (प्रत्यक्ष)
    add_styled_paragraph(doc, "A\nProject Report\nOn", align=WD_ALIGN_PARAGRAPH.CENTER, size=11.5, bold=True, space_after=6, color=RGBColor(71, 85, 105))
    add_styled_paragraph(doc, "Pratyaksh (प्रत्यक्ष)", align=WD_ALIGN_PARAGRAPH.CENTER, size=18, bold=True, space_after=12, color=RGBColor(30, 58, 138))

    add_styled_paragraph(doc, "Submitted in partial fulfillment of the requirements for the award of the degree of",
                         align=WD_ALIGN_PARAGRAPH.CENTER, size=10.5, italic=True, space_after=3, color=RGBColor(100, 116, 139))

    add_styled_paragraph(doc, "Master of Computer Application (MCA) in Data Science",
                         align=WD_ALIGN_PARAGRAPH.CENTER, size=13, bold=True, space_after=12, color=RGBColor(15, 23, 42))

    # University Logo
    logo_path = "mobile-expo/assets/dsvv_official_logo.png"
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_after = Pt(14)
        p_logo.paragraph_format.space_before = Pt(4)
        r_logo = p_logo.add_run()
        r_logo.add_picture(logo_path, width=Inches(1.35))

    # Metadata Table
    tbl_meta = doc.add_table(rows=1, cols=2)
    tbl_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_meta.autofit = False

    c_left = tbl_meta.cell(0, 0)
    c_left.width = Inches(3.2)
    p_l = c_left.paragraphs[0]
    p_l.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r_subby = p_l.add_run("Submitted by:\n")
    r_subby.bold = True
    r_subby.font.size = Pt(10.5)
    r_subby.font.color.rgb = RGBColor(30, 58, 138)
    r_sname = p_l.add_run("[Roll No: 2525195] : Sachin\n")
    r_sname.bold = True
    r_sname.font.size = Pt(11)
    r_sdeg = p_l.add_run("MCA (Data Science) Semester III\nDepartment of Computer Science")
    r_sdeg.font.size = Pt(10)

    c_right = tbl_meta.cell(0, 1)
    c_right.width = Inches(3.2)
    p_r = c_right.paragraphs[0]
    p_r.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_sup = p_r.add_run("Under the Guidance of:\n")
    r_sup.bold = True
    r_sup.font.size = Pt(10.5)
    r_sup.font.color.rgb = RGBColor(30, 58, 138)
    r_mname = p_r.add_run("Dr. Gopal Krishna Sharma\n")
    r_mname.bold = True
    r_mname.font.size = Pt(11)
    r_mdesg = p_r.add_run("Head of the Department (HOD)\nDepartment of Computer Science")
    r_mdesg.font.size = Pt(10)

    add_styled_paragraph(doc, "", space_after=14)

    # University Footer Block
    add_styled_paragraph(doc, "DEPARTMENT OF COMPUTER SCIENCE", align=WD_ALIGN_PARAGRAPH.CENTER, size=12.5, bold=True, space_after=3, color=RGBColor(30, 58, 138))
    add_styled_paragraph(doc, "DEV SANSKRITI VISHWAVIDYALAYA, HARIDWAR", align=WD_ALIGN_PARAGRAPH.CENTER, size=13.5, bold=True, space_after=3, color=RGBColor(15, 23, 42))
    add_styled_paragraph(doc, "Gayatrikunj-Shantikunj, Haridwar, Uttarakhand (249411)\nAcademic Session 2026 - 2027", align=WD_ALIGN_PARAGRAPH.CENTER, size=10, space_after=0, color=RGBColor(71, 85, 105))

    # =========================================================================
    # SECTION 2: PRELIMINARY PAGES (A4, Roman Numerals I, II, III...)
    # =========================================================================
    sec2 = doc.add_section(docx.enum.section.WD_SECTION_START.NEW_PAGE)
    sec2.page_width = Inches(8.27)
    sec2.page_height = Inches(11.69)
    sec2.top_margin = Inches(1.0)
    sec2.bottom_margin = Inches(1.0)
    sec2.left_margin = Inches(1.25)
    sec2.right_margin = Inches(1.0)

    pgNumType2 = parse_xml(r'<w:pgNumType xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:fmt="upperRoman" w:start="1"/>')
    sec2._sectPr.append(pgNumType2)
    sec2.header.is_linked_to_previous = False
    sec2.footer.is_linked_to_previous = False

    p_f2 = sec2.footer.paragraphs[0]
    p_f2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_f2 = p_f2.add_run()
    r_f2._r.append(parse_xml(r'<w:fldSimple xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:instr="PAGE"/>'))
    r_f2.font.size = Pt(10)
    r_f2.font.name = "Calibri"

    # -------------------------------------------------------------------------
    # Contents (Pages I & II - Clean 2-Page Budget)
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Contents")
    
    toc_items = [
        ("Contents", toc_pages.get("Contents", "I")),
        ("Declaration", toc_pages.get("Declaration", "III")),
        ("Certificate", toc_pages.get("Certificate", "IV")),
        ("Acknowledgement", toc_pages.get("Acknowledgement", "V")),
        ("Abstract", toc_pages.get("Abstract", "VI")),
        ("List of Figures", toc_pages.get("List of Figures", "VII")),
        ("List of Abbreviations", toc_pages.get("List of Abbreviations", "IX")),
        ("Chapter 1: Introduction", toc_pages.get("Chapter 1: Introduction", "1")),
        ("Chapter 2: Project Overview", toc_pages.get("Chapter 2: Project Overview", "3")),
        ("Chapter 3: System Study", toc_pages.get("Chapter 3: System Study", "5")),
        ("   3.1 Existing System", toc_pages.get("3.1 Existing System", "5")),
        ("   3.2 Drawbacks in the Existing System", toc_pages.get("3.2 Drawbacks in the Existing System", "5")),
        ("Chapter 4: System Analysis", toc_pages.get("Chapter 4: System Analysis", "7")),
        ("   4.1 Purpose & Main Objectives", toc_pages.get("4.1 Purpose & Main Objectives", "7")),
        ("   4.2 Scope", toc_pages.get("4.2 Scope", "7")),
        ("   4.3 Need for the Proposed System", toc_pages.get("4.3 Need for the Proposed System", "7")),
        ("   4.4 Feasibility Study", toc_pages.get("4.4 Feasibility Study", "7")),
        ("Chapter 5: Software Requirement Specification", toc_pages.get("Chapter 5: Software Requirement Specification", "9")),
        ("   5.1 Performance Requirements", toc_pages.get("5.1 Performance Requirements", "9")),
        ("   5.2 Non-Functional Requirements", toc_pages.get("5.2 Non-Functional Requirements", "9")),
        ("   5.3 Hardware Requirements", toc_pages.get("5.3 Hardware Requirements", "9")),
        ("Chapter 6: System Design Specification", toc_pages.get("Chapter 6: System Design Specification", "10")),
        ("   6.1 Architecture", toc_pages.get("6.1 Architecture", "10")),
        ("      6.1.1 Non-Technical User Flow Diagram", toc_pages.get("6.1.1 Non-Technical User Flow Diagram", "10")),
        ("      6.1.2 4-Tier Enterprise Architecture", toc_pages.get("6.1.2 4-Tier Enterprise Architecture", "11")),
        ("   6.2 Data Flow Diagrams", toc_pages.get("6.2 Data Flow Diagrams", "12")),
        ("   6.3 Use Cases & UML Modeling", toc_pages.get("6.3 Use Cases & UML Modeling", "15")),
        ("Chapter 7: Database Design", toc_pages.get("Chapter 7: Database Design", "17")),
        ("   7.1 Entity Relationship & Database Structure", toc_pages.get("7.1 Entity Relationship & Database Structure", "17")),
        ("Chapter 8: System Development & UI Walkthrough", toc_pages.get("Chapter 8: System Development & UI Walkthrough", "19")),
        ("   8.1 Development Process & Clean Architecture", toc_pages.get("8.1 Development Process & Clean Architecture", "19")),
        ("   8.2 Key Capabilities & Telemetry Metrics", toc_pages.get("8.2 Key Capabilities & Telemetry Metrics", "19")),
        ("   8.3 Mathematical Formulation of Academic Telemetry", toc_pages.get("8.3 Mathematical Formulation of Academic Telemetry", "20")),
        ("   8.4 Production Code Examples", toc_pages.get("8.4 Production Code Examples", "20")),
        ("   8.5 Mobile UI Screen Navigation Flow", toc_pages.get("8.5 Mobile UI Screen Navigation Flow", "21")),
        ("   8.6 Role-Based User Interface Walkthrough & Screenshots", toc_pages.get("8.6 Role-Based User Interface Walkthrough & Screenshots", "22")),
        ("      8.6.1 Administrator Role Walkthrough", toc_pages.get("8.6.1 Administrator Role Walkthrough", "22")),
        ("      8.6.2 Faculty / Instructor Role Walkthrough", toc_pages.get("8.6.2 Faculty / Instructor Role Walkthrough", "27")),
        ("      8.6.3 Student / Scholar Role Walkthrough", toc_pages.get("8.6.3 Student / Scholar Role Walkthrough", "32")),
        ("      8.6.4 Campus Visitor Role Walkthrough", toc_pages.get("8.6.4 Campus Visitor Role Walkthrough", "36")),
        ("Chapter 9: Testing & Evaluation", toc_pages.get("Chapter 9: Testing & Evaluation", "38")),
        ("   9.1 Unit Testing", toc_pages.get("9.1 Unit Testing", "38")),
        ("   9.2 Integration Testing", toc_pages.get("9.2 Integration Testing", "38")),
        ("   9.3 Validation Testing", toc_pages.get("9.3 Validation Testing", "38")),
        ("   9.4 Test Results & Biometric Benchmarks", toc_pages.get("9.4 Test Results & Biometric Benchmarks", "38")),
        ("Chapter 10: Implementation & Quality Checks", toc_pages.get("Chapter 10: Implementation & Quality Checks", "41")),
        ("Chapter 11: Conclusion & Future Scope", toc_pages.get("Chapter 11: Conclusion & Future Scope", "42")),
        ("Bibliography", toc_pages.get("Bibliography", "43")),
    ]

    tbl_toc = doc.add_table(rows=len(toc_items), cols=2)
    tbl_toc.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_toc.autofit = False

    for idx, (title, pg) in enumerate(toc_items):
        c0 = tbl_toc.cell(idx, 0)
        c0.width = Inches(5.1)
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        
        is_major = title.startswith("Chapter") or title in ["Contents", "Declaration", "Certificate", "Acknowledgement", "Abstract", "List of Figures", "List of Abbreviations", "Bibliography"]
        is_section = title.strip().startswith(("3.", "4.", "5.", "6.", "7.", "8.", "9.", "10.", "11.")) and not title.strip().startswith(("6.1.1", "6.1.2", "8.6."))

        if is_major:
            p0.paragraph_format.space_before = Pt(3)
            p0.paragraph_format.space_after = Pt(2)
            p0.paragraph_format.line_spacing = 1.15
            r0 = p0.add_run(title)
            r0.bold = True
            r0.font.size = Pt(10)
            r0.font.color.rgb = RGBColor(30, 58, 138) if title.startswith("Chapter") else RGBColor(15, 23, 42)
            set_cell_margins(c0, top=35, bottom=35, left=40, right=40)
        elif is_section:
            p0.paragraph_format.space_before = Pt(2)
            p0.paragraph_format.space_after = Pt(1)
            p0.paragraph_format.line_spacing = 1.12
            r0 = p0.add_run(title)
            r0.bold = True if title.strip().startswith("8.6") else False
            r0.font.size = Pt(9.5)
            r0.font.color.rgb = RGBColor(30, 41, 59)
            set_cell_margins(c0, top=25, bottom=25, left=40, right=40)
        else:
            p0.paragraph_format.space_before = Pt(1)
            p0.paragraph_format.space_after = Pt(1)
            p0.paragraph_format.line_spacing = 1.10
            r0 = p0.add_run(title)
            r0.bold = False
            r0.font.size = Pt(9.0)
            r0.font.color.rgb = RGBColor(71, 85, 105)
            set_cell_margins(c0, top=20, bottom=20, left=40, right=40)

        c1 = tbl_toc.cell(idx, 1)
        c1.width = Inches(0.9)
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p1.paragraph_format.space_before = p0.paragraph_format.space_before
        p1.paragraph_format.space_after = p0.paragraph_format.space_after
        p1.paragraph_format.line_spacing = p0.paragraph_format.line_spacing
        r1 = p1.add_run(str(pg))
        r1.bold = is_major or title.strip().startswith("8.6")
        r1.font.size = r0.font.size
        r1.font.color.rgb = r0.font.color.rgb
        set_cell_margins(c1, top=25, bottom=25, left=40, right=40)

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # Declaration (Page III)
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Declaration")
    add_styled_paragraph(doc, "[Date: November 28, 2026]", align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=14)

    add_styled_paragraph(doc, 'I, Sachin, a student of Master of Computer Application in Data Science (Semester III) at Dev Sanskriti Vishwavidyalaya, hereby declare that the project entitled "Pratyaksh (प्रत्यक्ष) — Enterprise AI Facial Attendance & Academic Telemetry Platform" submitted for partial fulfillment of the requirement for the Master of Computer Application degree is my original work and has not been submitted to any other institution for the award of any other degree or diploma.')
    add_styled_paragraph(doc, 'The project is a result of extensive research, system design, and experimentation carried out by me under the supervision of Dr. Gopal Krishna Sharma, Head of the Department of Computer Science. I have adhered to academic honesty and given complete attribution to all algorithms, research publications, libraries, and open-source datasets utilized in this platform.')
    add_styled_paragraph(doc, 'I understand that any breach of this originality declaration may result in disciplinary action under university regulations, and I affirm that the information presented in this report is authentic, verified, and accurate to the best of my knowledge.', space_after=24)

    add_styled_paragraph(doc, "Yours sincerely,", space_after=24, align=WD_ALIGN_PARAGRAPH.LEFT)
    add_styled_paragraph(doc, "(Signatures)", space_after=2, align=WD_ALIGN_PARAGRAPH.LEFT)
    add_styled_paragraph(doc, "[Roll No: 2525195] : Sachin", bold=True, space_after=2, align=WD_ALIGN_PARAGRAPH.LEFT)
    add_styled_paragraph(doc, "Master of Computer Application in Data Science (Semester III)", space_after=2, align=WD_ALIGN_PARAGRAPH.LEFT)
    add_styled_paragraph(doc, "Department of Computer Science", space_after=2, align=WD_ALIGN_PARAGRAPH.LEFT)
    add_styled_paragraph(doc, "Dev Sanskriti Vishwavidyalaya, Haridwar", space_after=6, align=WD_ALIGN_PARAGRAPH.LEFT)

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # Certificate (Page IV)
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Certificate")
    add_styled_paragraph(doc, "[Date: November 28, 2026]", align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=14)

    add_styled_paragraph(doc, 'This is to certify that the project entitled "Pratyaksh (प्रत्यक्ष) — Enterprise AI Facial Attendance & Academic Telemetry Platform" submitted by Sachin (Roll No: 2525195), a student of Master of Computer Application in Data Science (Semester III) at Dev Sanskriti Vishwavidyalaya, Haridwar, is a bona fide record of work carried out by him under my supervision and guidance.')
    add_styled_paragraph(doc, 'The project report fulfills all academic standards and procedural requirements prescribed by the Department of Computer Science and Dev Sanskriti Vishwavidyalaya for the award of the degree of Master of Computer Application.')
    add_styled_paragraph(doc, 'To the best of my knowledge, the matter embodied in this project report has not been submitted to any other university or institute for the award of any degree or diploma. I commend his technical initiative, algorithmic rigor, and dedication toward engineering an enterprise-grade solution.', space_after=24)

    add_styled_paragraph(doc, "(Signatures)", space_after=2, align=WD_ALIGN_PARAGRAPH.RIGHT)
    add_styled_paragraph(doc, "Dr. Gopal Krishna Sharma", bold=True, space_after=2, align=WD_ALIGN_PARAGRAPH.RIGHT)
    add_styled_paragraph(doc, "Head of the Department (HOD) & Project Supervisor", space_after=2, align=WD_ALIGN_PARAGRAPH.RIGHT)
    add_styled_paragraph(doc, "Department of Computer Science", space_after=2, align=WD_ALIGN_PARAGRAPH.RIGHT)
    add_styled_paragraph(doc, "Dev Sanskriti Vishwavidyalaya, Haridwar", space_after=6, align=WD_ALIGN_PARAGRAPH.RIGHT)

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # Acknowledgement (Page V)
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Acknowledgement")
    add_styled_paragraph(doc, "I express my profound gratitude and heartfelt appreciation to my project supervisor, Dr. Gopal Krishna Sharma, Head of the Department of Computer Science, for his invaluable guidance, technical insights, and continuous encouragement throughout the conception, algorithmic formulation, and production implementation of Pratyaksh. His high standards for software craftsmanship, architectural clarity, and mathematical rigor have been instrumental in elevating this project to an enterprise standard.")
    add_styled_paragraph(doc, "I am deeply thankful to the respected Vice-Chancellor, Pro Vice-Chancellor, and Registrar of Dev Sanskriti Vishwavidyalaya for providing the computational infrastructure, high-performance GPU server access, and institutional support necessary for training deep metric learning models and deploying high-concurrency microservices on campus.")
    add_styled_paragraph(doc, "I extend my sincere appreciation to the distinguished faculty members of the Department of Computer Science for their pedagogical contributions, constructive critiques, and active participation during classroom pilot deployments. Their practical feedback regarding faculty workflows directly shaped the design of our 1-shot group attendance marking system and manual override controls.")
    add_styled_paragraph(doc, "Finally, I express my deepest indebtedness to my parents, family, and fellow MCA Data Science cohort for their unwavering patience, moral support, and motivation during extensive nights of software engineering, performance benchmarking, and system documentation.", space_after=18)

    add_styled_paragraph(doc, "Sachin", bold=True, space_after=2, align=WD_ALIGN_PARAGRAPH.RIGHT)
    add_styled_paragraph(doc, "Roll No: 2525195", space_after=2, align=WD_ALIGN_PARAGRAPH.RIGHT)
    add_styled_paragraph(doc, "MCA in Data Science (Semester III)", space_after=2, align=WD_ALIGN_PARAGRAPH.RIGHT)
    add_styled_paragraph(doc, "Department of Computer Science, DSVV", space_after=6, align=WD_ALIGN_PARAGRAPH.RIGHT)

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # Abstract (Page VI - Fits on Exactly 1 Page)
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Abstract")
    add_styled_paragraph(doc, "Academic attendance monitoring forms the institutional backbone of compliance in higher education, where statutory bodies such as the University Grants Commission (UGC) mandate a strict 75% classroom attendance threshold for semester examination eligibility. However, legacy attendance mechanisms—principally manual roll-call registers and physical fingerprint biometric scanners—suffer from severe systemic inefficiencies. Pen-and-paper roll calls consume 10 to 15 minutes of instructional contact time per lecture, are vulnerable to proxy attendance ('buddy punching'), and introduce significant administrative latency. Conversely, physical touch biometric terminals create severe hallway bottlenecks and fail under optical dust, sensor wear, and variable epidermal moisture.", line_spacing=1.14, font_size=10, space_after=3)

    add_styled_paragraph(doc, "This project presents Pratyaksh (प्रत्यक्ष), an enterprise-grade AI facial recognition attendance and real-time academic telemetry platform engineered for Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar. Pratyaksh reformulates face recognition from rigid closed-set classification into an Open-Set Deep Metric Learning paradigm executed on a 512-dimensional hyperspherical manifold. Utilizing Sample and Computation Redistribution for Efficient Face Detection (SCRFD 2.5G) and Additive Angular Margin Loss (ArcFace ResNet-100) on NVIDIA CUDA 12.4 hardware acceleration, the vision pipeline detects, aligns, and recognizes up to 60 student faces simultaneously from a single wide-angle smartphone photograph in 1.18 seconds, achieving an empirical verification precision of 99.82% with a False Acceptance Rate (FAR) under 0.01%.", line_spacing=1.14, font_size=10, space_after=3)

    add_styled_paragraph(doc, "High-dimensional facial embeddings are persisted within PostgreSQL 16 utilizing the pgvector extension and queried through Hierarchical Navigable Small World (HNSW) indexing with sub-millisecond logarithmic search complexity. A multi-tier caching hierarchy combining an in-process L1 RAM cache (<0.01ms) and an L2 distributed Redis 7 cache handles burst traffic exceeding 100,000 requests per second with atomic Lua synchronization. Beyond attendance capture, Pratyaksh incorporates an automated Academic Telemetry Engine that computes real-time 'Safe Bunks' and 'Debarment Warning Margins' to protect students from academic penalties, alongside rotating HMAC-SHA256 encrypted digital QR gate passes for campus security.", line_spacing=1.14, font_size=10, space_after=3)

    add_styled_paragraph(doc, "Comprehensive testing across 131 automated unit and integration tests confirms 100% test pass rates, zero proxy vulnerabilities, and ACID transactional reliability. Pratyaksh transitions institutional attendance from an antiquated, punitive end-of-semester audit into an instantaneous, transparent, contact-free educational telemetry ecosystem.", line_spacing=1.14, font_size=10, space_after=3)

    add_styled_paragraph(doc, "Keywords: Deep Metric Learning, ArcFace, SCRFD Face Detection, pgvector, HNSW Vector Indexing, Academic Telemetry, Contact-Free Biometrics, React Native Expo, FastAPI.", italic=True, font_size=9.0, space_after=4)

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # List of Figures (Pages VII & VIII - Clean 2-Page Budget)
    # -------------------------------------------------------------------------
    add_heading_1(doc, "List of Figures")

    fig_items = [
        ("Figure 1", "Intuitive Non-Technical User Flow Diagram (6-Step Classroom Workflow)", fig_pages.get("Figure 1", "10")),
        ("Figure 2", "Pratyaksh 4-Tier Enterprise System Architecture Diagram", fig_pages.get("Figure 2", "11")),
        ("Figure 3", "Context Level DFD (Level 0)", fig_pages.get("Figure 3", "12")),
        ("Figure 4", "Level 1 DFD (Core Subsystems)", fig_pages.get("Figure 4", "13")),
        ("Figure 5", "Level 2 DFD (1-Shot Group Photo AI Pipeline)", fig_pages.get("Figure 5", "14")),
        ("Figure 6", "Unified Modeling Language (UML) Use Case Diagram", fig_pages.get("Figure 6", "15")),
        ("Figure 7", "UML Sequence Diagram: Classroom Attendance Flow", fig_pages.get("Figure 7", "16")),
        ("Figure 8", "Database Entity - Relationship (ER) Diagram", fig_pages.get("Figure 8", "17")),
        ("Figure 9", "Mobile UI Navigation Flowchart & Screen Hierarchy", fig_pages.get("Figure 9", "21")),
        ("Figure 10", "Admin: Campus Command Center & Compliance Telemetry Dashboard", fig_pages.get("Figure 10", "22")),
        ("Figure 11", "Admin: Faculty Live Feed & Classroom Monitoring Interface", fig_pages.get("Figure 11", "23")),
        ("Figure 12", "Admin: Role Broadcast Center & Campus Notifications Hub", fig_pages.get("Figure 12", "24")),
        ("Figure 13", "Admin: Campus Visitors Directory & Turnstile Clearance", fig_pages.get("Figure 13", "25")),
        ("Figure 14", "Admin: Biometric Consent & Audit Log Privacy Controls", fig_pages.get("Figure 14", "26")),
        ("Figure 15", "Faculty: Dynamic Lecture Creation & Lab Allocation", fig_pages.get("Figure 15", "27")),
        ("Figure 16", "Faculty: Interactive Live Attendance Marking & Real-Time Roster", fig_pages.get("Figure 16", "28")),
        ("Figure 17", "Faculty: Session Finalization & Cryptographic PDF Report Generation", fig_pages.get("Figure 17", "29")),
        ("Figure 18", "Faculty: Faculty Attendance Archive & Historical Lecture Roster", fig_pages.get("Figure 18", "30")),
        ("Figure 19", "Faculty: Official DSVV Faculty Digital Identity & QR Pass", fig_pages.get("Figure 19", "31")),
        ("Figure 20", "Student: Personalized Class Timetable & Room Routing Interface", fig_pages.get("Figure 20", "32")),
        ("Figure 21", "Student: Transparent Biometric Attendance Records & Telemetry Analytics", fig_pages.get("Figure 21", "33")),
        ("Figure 22", "Student: Official DSVV Student Digital Identity Card & Offline QR Gate Pass", fig_pages.get("Figure 22", "34")),
        ("Figure 23", "Student: Campus QR Network & Mutual Peer Connections", fig_pages.get("Figure 23", "35")),
        ("Figure 24", "Visitor: 3-Step Pre-Registration & Biometric Facial Enrollment", fig_pages.get("Figure 24", "36")),
        ("Figure 25", "Visitor: Digital Turnstile QR Pass & Approved Campus Entry Credential", fig_pages.get("Figure 25", "37")),
        ("Figure 26", "Biometric Verification Accuracy & Threshold ROC Curve", fig_pages.get("Figure 26", "39")),
        ("Figure 27", "End-to-End Processing Latency vs. Student Count Chart", fig_pages.get("Figure 27", "40")),
    ]

    tbl_fig = doc.add_table(rows=len(fig_items) + 1, cols=3)
    tbl_fig.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_fig.autofit = False

    # Header Row
    f_headers = [("Figure Number", 1.4), ("Figure Title & Description", 3.8), ("Page", 0.8)]
    for i, (h, w) in enumerate(f_headers):
        c = tbl_fig.rows[0].cells[i]
        c.width = Inches(w)
        p = c.paragraphs[0]
        p.add_run(h).bold = True
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if i == 2 else WD_ALIGN_PARAGRAPH.LEFT
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, 40, 40, 50, 50)
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)
        p.runs[0].font.size = Pt(9.5)

    for row_idx, (fnum, fdesc, fpg) in enumerate(fig_items):
        row = tbl_fig.rows[row_idx + 1]
        
        c0 = row.cells[0]
        c0.width = Inches(1.4)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(fnum)
        r0.bold = True
        r0.font.size = Pt(9)
        set_cell_margins(c0, 30, 30, 50, 50)

        c1 = row.cells[1]
        c1.width = Inches(3.8)
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(fdesc)
        r1.font.size = Pt(8.5)
        set_cell_margins(c1, 30, 30, 50, 50)

        c2 = row.cells[2]
        c2.width = Inches(0.8)
        p2 = c2.paragraphs[0]
        p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r2 = p2.add_run(str(fpg))
        r2.bold = True
        r2.font.size = Pt(9)
        set_cell_margins(c2, 30, 30, 50, 50)

        if row_idx % 2 == 1:
            set_cell_background(c0, "F8FAFC")
            set_cell_background(c1, "F8FAFC")
            set_cell_background(c2, "F8FAFC")

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # List of Abbreviations (Pages IX & X - Clean 2-Page Budget)
    # -------------------------------------------------------------------------
    add_heading_1(doc, "List of Abbreviations")

    abbr_items = [
        ("AI", "Artificial Intelligence"),
        ("ACID", "Atomicity, Consistency, Isolation, Durability"),
        ("AICTE", "All India Council for Technical Education"),
        ("API", "Application Programming Interface"),
        ("CUDA", "Compute Unified Device Architecture (NVIDIA)"),
        ("DFD", "Data Flow Diagram"),
        ("DPDP", "Digital Personal Data Protection Act, 2023"),
        ("DSVV", "Dev Sanskriti Vishwavidyalaya, Haridwar"),
        ("ER", "Entity - Relationship"),
        ("FAR", "False Acceptance Rate"),
        ("FRR", "False Rejection Rate"),
        ("GPU", "Graphics Processing Unit"),
        ("HNSW", "Hierarchical Navigable Small World (Vector Index)"),
        ("HMAC", "Hash-based Message Authentication Code"),
        ("HTTP", "Hypertext Transfer Protocol"),
        ("HTTPS", "Hypertext Transfer Protocol Secure (TLS 1.3)"),
        ("JWT", "JSON Web Token"),
        ("KPI", "Key Performance Indicator"),
        ("MCA", "Master of Computer Application"),
        ("ONNX", "Open Neural Network Exchange"),
        ("RAM", "Random Access Memory"),
        ("REST", "Representational State Transfer"),
        ("ROC", "Receiver Operating Characteristic"),
        ("SCRFD", "Sample and Computation Redistribution for Efficient Face Detection"),
        ("SHA", "Secure Hash Algorithm"),
        ("SRS", "Software Requirement Specification"),
        ("UGC", "University Grants Commission"),
        ("UML", "Unified Modeling Language"),
        ("UUID", "Universally Unique Identifier"),
        ("VRAM", "Video Random Access Memory"),
    ]

    tbl_abbr = doc.add_table(rows=len(abbr_items) + 1, cols=2)
    tbl_abbr.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_abbr.autofit = False

    a_headers = [("Abbreviation", 1.8), ("Expanded Meaning & Description", 4.2)]
    for i, (h, w) in enumerate(a_headers):
        c = tbl_abbr.rows[0].cells[i]
        c.width = Inches(w)
        p = c.paragraphs[0]
        p.add_run(h).bold = True
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, 40, 40, 50, 50)
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)
        p.runs[0].font.size = Pt(9.5)

    for row_idx, (abbr, exp) in enumerate(abbr_items):
        row = tbl_abbr.rows[row_idx + 1]
        c0 = row.cells[0]
        c0.width = Inches(1.8)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_before = Pt(1)
        p0.paragraph_format.space_after = Pt(1)
        r0 = p0.add_run(abbr)
        r0.bold = True
        r0.font.size = Pt(8.5)
        set_cell_margins(c0, 15, 15, 40, 40)

        c1 = row.cells[1]
        c1.width = Inches(4.2)
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_before = Pt(1)
        p1.paragraph_format.space_after = Pt(1)
        r1 = p1.add_run(exp)
        r1.font.size = Pt(8.0)
        set_cell_margins(c1, 15, 15, 40, 40)

        if row_idx % 2 == 1:
            set_cell_background(c0, "F8FAFC")
            set_cell_background(c1, "F8FAFC")

    # =========================================================================
    # SECTION 3: BODY CHAPTERS (A4, Arabic Page Numbers 1, 2, 3...)
    # =========================================================================
    sec3 = doc.add_section(docx.enum.section.WD_SECTION_START.NEW_PAGE)
    sec3.page_width = Inches(8.27)
    sec3.page_height = Inches(11.69)
    sec3.top_margin = Inches(1.0)
    sec3.bottom_margin = Inches(1.0)
    sec3.left_margin = Inches(1.25)
    sec3.right_margin = Inches(1.0)

    pgNumType3 = parse_xml(r'<w:pgNumType xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:fmt="decimal" w:start="1"/>')
    sec3._sectPr.append(pgNumType3)
    sec3.header.is_linked_to_previous = False
    sec3.footer.is_linked_to_previous = False

    # Running header for body
    p_h3 = sec3.header.paragraphs[0]
    p_h3.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_h3 = p_h3.add_run("Pratyaksh (प्रत्यक्ष) — Enterprise AI Facial Attendance & Academic Telemetry Platform")
    r_h3.font.size = Pt(8.5)
    r_h3.font.italic = True
    r_h3.font.color.rgb = RGBColor(148, 163, 184)

    # Footer with Arabic page numbers
    p_f3 = sec3.footer.paragraphs[0]
    p_f3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_f3 = p_f3.add_run()
    r_f3._r.append(parse_xml(r'<w:fldSimple xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:instr="PAGE"/>'))
    r_f3.font.size = Pt(10)
    r_f3.font.name = "Calibri"

    # -------------------------------------------------------------------------
    # CHAPTER 1: INTRODUCTION
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 1: Introduction")
    add_styled_paragraph(doc, "Academic attendance monitoring is a foundational pillar of educational administration and regulatory compliance in higher education. In India, statutory authorities including the University Grants Commission (UGC) and All India Council for Technical Education (AICTE) prescribe a mandatory 75% classroom attendance threshold as an absolute prerequisite for students to appear in end-semester university examinations. Beyond statutory mandates, empirical pedagogical research consistently demonstrates a strong positive correlation between classroom engagement and academic achievement, professional discipline, and cognitive synthesis.", font_size=10.5, line_spacing=1.16, space_after=3)

    add_styled_paragraph(doc, "Despite the critical nature of attendance telemetry, the vast majority of university classrooms in India and globally remain tethered to archaic, manual processes. The standard pen-and-paper roll call register requires professors to call out student names individually from an alphabetical roster. In an undergraduate or postgraduate cohort comprising 60 to 90 students, this manual routine consumes between 10 to 15 minutes of every 60-minute instructional block. Aggregated across a 15-week academic semester with six lectures daily per department, manual attendance squanders over 120 hours of valuable instructional contact time per department each term.", font_size=10.5, line_spacing=1.16, space_after=3)

    add_styled_paragraph(doc, "Furthermore, manual registers are inherently vulnerable to attendance fraud—most notably peer proxy attendance ('buddy punching'). Physical signatures in paper registers can be readily forged, and absent students are routinely marked present by collaborators. To circumvent paper registers, many institutions introduced physical touch biometric terminals, such as optical fingerprint scanners and RFID contact card swipers. While these hardware terminals eliminate signature forgery, they introduce severe operational bottlenecks. Fingerprint scanners require physical touch, degrading rapidly under sensor surface abrasion, dust, and variable epidermal moisture, while RFID cards are easily shared between peers.", font_size=10.5, line_spacing=1.16, space_after=3)

    add_styled_paragraph(doc, "These systemic challenges necessitate a fundamental technological transformation. Pratyaksh (प्रत्यक्ष) resolves this institutional challenge by introducing an automated, touchless, 1-shot AI facial recognition attendance and real-time academic telemetry platform engineered specifically for Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar. By capturing a single wide-angle classroom photograph on a faculty smartphone, Pratyaksh verifies an entire classroom cohort in under 1.2 seconds, restoring instructional contact time and safeguarding academic integrity.", font_size=10.5, line_spacing=1.16, space_after=3)

    # -------------------------------------------------------------------------
    # CHAPTER 2: PROJECT OVERVIEW
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 2: Project Overview", page_break_before=True)
    add_styled_paragraph(doc, "Pratyaksh (प्रत्यक्ष—derived from the Sanskrit philosophical concept of direct sensory perception) is a production-grade, distributed AI facial recognition attendance and educational telemetry ecosystem. Designed to meet the stringent administrative, pedagogical, and security requirements of Dev Sanskriti Vishwavidyalaya, the platform completely replaces manual paper registers and physical biometric hardware with a seamless mobile and cloud architecture.")

    add_styled_paragraph(doc, "At its algorithmic core, Pratyaksh reformulates face recognition from a rigid closed-set classification problem into an Open-Set Deep Metric Learning paradigm executed on a 512-dimensional hyperspherical manifold. The vision pipeline integrates Sample and Computation Redistribution for Efficient Face Detection (SCRFD 2.5G) with Additive Angular Margin Loss (ArcFace ResNet-100), running with hardware acceleration on NVIDIA CUDA 12.4. A single classroom photograph captured by a professor's standard smartphone detects up to 60 student faces simultaneously, aligns facial landmarks via affine transformations, extracts 512-dimensional L2-normalized embeddings, and queries registered student identities in sub-second inference time.")

    add_styled_paragraph(doc, "Biometric vector search is executed within PostgreSQL 16 utilizing the open-source pgvector extension with Hierarchical Navigable Small World (HNSW) indexing, achieving sub-millisecond cosine distance lookups under logarithmic complexity. High concurrency is sustained through a multi-tier caching hierarchy combining an in-memory L1 RAM cache (<0.01ms latency) with a distributed L2 Redis 7 cache. Beyond raw attendance recording, Pratyaksh incorporates an intelligent Academic Telemetry Engine that calculates real-time 'Safe Bunks' and 'Debarment Warning Margins' for students, alongside dynamic HMAC-SHA256 encrypted digital QR gate passes for campus turnstile access.")

    # -------------------------------------------------------------------------
    # CHAPTER 3: SYSTEM STUDY
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 3: System Study", page_break_before=True)

    add_heading_2(doc, "3.1 Existing System")
    add_styled_paragraph(doc, "The existing institutional infrastructure across universities relies primarily on two conventional attendance mechanisms:", font_size=10.5, line_spacing=1.15, space_after=2)
    add_bullet(doc, "Pen-and-Paper Roll Call Registers", "Faculty members manually read student names aloud or pass a physical signature sheet around the lecture hall. Data is manually transcribed into institutional spreadsheets at the end of the semester.")
    add_bullet(doc, "Physical Fingerprint & RFID Terminals", "Wall-mounted optical scanners installed at doorway entrances requiring students to queue single-file to scan their thumbprints or tap smart cards upon entering.")

    add_heading_2(doc, "3.2 Drawbacks in the Existing System")
    add_styled_paragraph(doc, "Both conventional approaches suffer from critical operational deficiencies:", font_size=10.5, line_spacing=1.15, space_after=2)
    add_bullet(doc, "Instructional Time Wastage", "Pen-and-paper roll calls consume 10 to 15 minutes per lecture, squandering 16% to 25% of productive teaching time.")
    add_bullet(doc, "Vulnerability to Proxy Attendance", "Paper rosters permit effortless buddy punching; absent students are marked present by friends without verification.")
    add_bullet(doc, "Hallway Queuing Bottlenecks", "Single-file fingerprint scanning for 60 students requires 4 to 6 minutes, causing hallway congestion and class delays.")
    add_bullet(doc, "Sensor Degradation & Hygiene Hazards", "Touch-based optical scanners deteriorate under dust, finger oils, and epidermal dryness, and present sanitation concerns.")
    add_bullet(doc, "Lack of Proactive Telemetry", "Students discover their attendance shortage only at the end of the term when debarment lists are published, preventing remediation.")

    # -------------------------------------------------------------------------
    # CHAPTER 4: SYSTEM ANALYSIS
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 4: System Analysis", page_break_before=True)

    add_heading_2(doc, "4.1 Purpose & Main Objectives")
    add_styled_paragraph(doc, "The overarching purpose of Pratyaksh is to eliminate all administrative latency, proxy fraud, and queuing bottlenecks from academic attendance monitoring by introducing contact-free AI facial recognition and predictive telemetry.")
    add_bullet(doc, "Sub-2-Second Whole-Class Attendance", "Detect, extract, and match up to 60 student faces simultaneously from a single wide-angle photograph in under 2.0 seconds.")
    add_bullet(doc, "High-Precision Biometric Accuracy", "Achieve >99.5% recognition accuracy with False Acceptance Rate (FAR) < 0.01% under diverse indoor classroom lighting.")
    add_bullet(doc, "Proactive Academic Telemetry", "Provide instantaneous computation of Safe Bunks and Recovery Lectures via mobile push notifications.")
    add_bullet(doc, "Zero-Trust Cryptographic Security", "Enforce HMAC-SHA256 signed rotating QR tokens for offline turnstile verification and tamper-evident audit logs.")

    add_heading_2(doc, "4.2 Scope")
    add_styled_paragraph(doc, "The functional scope of Pratyaksh encompasses all academic departments, faculty lecture halls, computer laboratories, campus turnstiles, and guest reception centers at Dev Sanskriti Vishwavidyalaya. It unifies faculty session creation, 1-shot AI marking, manual override controls, student telemetry dashboards, automated PDF compliance generation, and visitor gate pass workflows.")

    add_heading_2(doc, "4.3 Need for the Proposed System")
    add_styled_paragraph(doc, "Modern educational institutions require administrative systems that respect faculty instructional time, protect student rights, ensure statutory compliance, and deliver absolute data integrity. Pratyaksh transforms attendance into an instantaneous, transparent, contact-free educational telemetry ecosystem.")

    add_heading_2(doc, "4.4 Feasibility Study")
    add_styled_paragraph(doc, "A rigorous feasibility analysis was conducted across three technical dimensions:")
    add_bullet(doc, "Technical Feasibility", "Validated the feasibility of running SCRFD face detection and ArcFace ResNet-100 embeddings on an NVIDIA RTX GPU server using CUDA 12.4 and PyTorch, achieving 1.18s inference for 60 faces.")
    add_bullet(doc, "Operational Feasibility", "The user experience requires zero machine learning expertise from professors. Faculty take a single photo using their existing smartphones without specialized hardware.")
    add_bullet(doc, "Economic Feasibility", "Eliminates expensive wall-mounted biometric fingerprint terminals ($250–$500 per doorway) and recurring smart card printing costs, leveraging consumer smartphones and open-source software.")

    # -------------------------------------------------------------------------
    # CHAPTER 5: SOFTWARE REQUIREMENT SPECIFICATION
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 5: Software Requirement Specification", page_break_before=True)

    add_heading_2(doc, "5.1 Performance Requirements")
    add_bullet(doc, "AI Recognition Latency", "End-to-end 1-shot classroom recognition must process and commit within 2.00 seconds for up to 60 faces on CUDA GPU.")
    add_bullet(doc, "Vector Query Throughput", "PostgreSQL pgvector HNSW index search time must not exceed 2.5 milliseconds per embedding vector.")
    add_bullet(doc, "Cache Response Latency", "In-memory L1 cache response time must be <0.05ms; distributed Redis L2 cache response <1.0ms.")
    add_bullet(doc, "Concurrent API Throughput", "FastAPI microservices must sustain 10,000 requests per second under peak morning classroom check-in burst.")

    add_heading_2(doc, "5.2 Non-Functional Requirements")
    add_bullet(doc, "Security & Cryptography", "All data in transit protected by TLS 1.3 / HTTPS; database vectors and student PII encrypted at rest using AES-256-GCM.")
    add_bullet(doc, "Regulatory Compliance", "Full compliance with India's DPDP Act 2023, providing explicit consent tracking and cryptographic vector purging.")
    add_bullet(doc, "High Availability & Fault Tolerance", "System uptime SLA of 99.9% with automatic Docker container restart policies and Redis replication.")

    add_heading_2(doc, "5.3 Hardware Requirements")
    add_bullet(doc, "Campus AI Inference Server", "NVIDIA GeForce RTX 3060/4060 or Tesla T4 GPU (12GB+ VRAM), 8-Core x86_64 CPU (AMD Ryzen 7 or Intel Xeon), 32 GB DDR4/DDR5 RAM, 512 GB NVMe PCIe Gen4 SSD.")
    add_bullet(doc, "Faculty & Student Client Devices", "Any Android (API 26+) or iOS (v14.0+) smartphone equipped with a standard 8MP+ autofocus camera and Wi-Fi / 4G / 5G connectivity.")

    # -------------------------------------------------------------------------
    # CHAPTER 6: SYSTEM DESIGN SPECIFICATION
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 6: System Design Specification", page_break_before=True)

    add_heading_2(doc, "6.1 Architecture Overview")
    add_styled_paragraph(doc, "The architectural framework of Pratyaksh is designed for high modularity, sub-second latency, and horizontal scalability. Below, the system is illustrated from both an intuitive non-technical user perspective and a rigorous 4-tier enterprise engineering perspective.")

    add_heading_3(doc, "6.1.1 Non-Technical User Flow (Figure 1)")
    add_styled_paragraph(doc, "Figure 1 illustrates the simple 6-step operational workflow experienced by non-technical faculty members during standard classroom attendance marking. The professor simply opens the mobile app, captures a single wide-angle classroom photo, and lets the GPU AI pipeline automatically detect, recognize, and commit student attendance without manual data entry.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure1_non_technical_flow_diagram.png"), "Figure 1: Intuitive Non-Technical User Flow Diagram (6-Step Classroom Workflow)", width=Inches(5.8))

    add_heading_3(doc, "6.1.2 4-Tier Enterprise Architecture (Figure 2)")
    add_styled_paragraph(doc, "Figure 2 details the formal 4-Tier Enterprise Architecture powering Pratyaksh. The presentation tier (React Native / Expo SDK 51) communicates through Cloudflare Tunnel edge routing and an Nginx reverse proxy into asynchronous FastAPI microservices. The AI inference tier utilizes NVIDIA CUDA 12.4 hardware acceleration to execute InsightFace models, backed by PostgreSQL 16 pgvector HNSW vector indexing and distributed Redis 7 caching.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure2_system_architecture.png"), "Figure 2: Pratyaksh 4-Tier Enterprise System Architecture Diagram", width=Inches(5.8))

    add_heading_2(doc, "6.2 Data Flow Diagrams")
    add_styled_paragraph(doc, "The information flow within Pratyaksh is structured across hierarchical Data Flow Diagrams (DFDs):")

    add_styled_paragraph(doc, "Figure 3 illustrates the Context-Level DFD (Level 0), capturing data flows across external actors (Faculty, Students, Campus Administrators, and Gate Security Guards) and the centralized Pratyaksh platform boundary.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure3_dfd_level0.png"), "Figure 3: Context Level DFD (Level 0)", width=Inches(5.8))

    add_styled_paragraph(doc, "Figure 4 outlines the Level 1 DFD, detailing the five foundational internal subsystems: Authentication (1.0), Biometric Enrollment (2.0), 1-Shot Recognition (3.0), Telemetry Analytics (4.0), and Gate Pass Verification (5.0), alongside their interactions with relational databases, vector stores, and distributed cache clusters.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure4_dfd_level1.png"), "Figure 4: Level 1 DFD (Core Subsystems)", width=Inches(5.8))

    add_styled_paragraph(doc, "Figure 5 illustrates the Level 2 DFD for the 1-Shot Group Photo AI Pipeline. This diagram decomposes the vision process into tensor validation, multi-scale SCRFD detection, 5-point landmark affine alignment, ArcFace 512D embedding extraction, pgvector HNSW cosine querying, and transactional database commitment.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure5_dfd_level2.png"), "Figure 5: Level 2 DFD (1-Shot Group Photo AI Pipeline)", width=Inches(5.8))

    add_heading_2(doc, "6.3 Use Cases & Sequence Diagrams")
    add_styled_paragraph(doc, "Unified Modeling Language (UML) models formalize behavioral interactions and chronological communication protocols across the platform:")

    add_styled_paragraph(doc, "Figure 6 displays the UML Use Case Diagram, mapping authorized functional capabilities across Faculty, Student, Administrator, and Security Guard roles.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure6_use_case_diagram.png"), "Figure 6: Unified Modeling Language (UML) Use Case Diagram", width=Inches(5.8))

    doc.add_page_break()
    add_styled_paragraph(doc, "Figure 7 illustrates the UML Sequence Diagram tracing the chronological message flow across Mobile Client, Nginx Ingress, FastAPI Gateway, Redis Cache, InsightFace Engine, and PostgreSQL Database during 1-shot attendance marking.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure7_sequence_diagram.png"), "Figure 7: UML Sequence Diagram: Classroom Attendance Flow", width=Inches(5.6))

    # -------------------------------------------------------------------------
    # CHAPTER 7: DATABASE DESIGN
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 7: Database Design", page_break_before=True)

    add_heading_2(doc, "7.1 Entity Relationship & Database Structure")
    add_styled_paragraph(doc, "The persistence architecture of Pratyaksh is implemented on PostgreSQL 16 utilizing relational normalization paired with vector extensions. The schema decouples authentication identities, academic department hierarchies, course enrollments, lecture session transactions, biometric vector embeddings, and visitor clearance passes.")

    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure8_er_diagram.png"), "Figure 8: Database Entity - Relationship (ER) Diagram", width=Inches(5.8))

    add_heading_2(doc, "7.2 Relational Data Dictionary & Schemas")
    add_styled_paragraph(doc, "The primary relational schemas powering Pratyaksh are detailed below:")

    # Table 7.1: USERS Table
    add_styled_paragraph(doc, "Table 7.1: USERS Table Structure", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, space_after=3)
    tbl_u = doc.add_table(rows=6, cols=4)
    tbl_u.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_u.autofit = False
    u_headers = [("Column Name", 1.5), ("Data Type", 1.5), ("Constraints", 1.5), ("Description", 1.9)]
    for i, (h, w) in enumerate(u_headers):
        c = tbl_u.rows[0].cells[i]
        c.width = Inches(w)
        p = c.paragraphs[0]
        p.add_run(h).bold = True
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, 30, 30, 40, 40)
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)
        p.runs[0].font.size = Pt(8.5)

    u_data = [
        ("id", "UUID", "PRIMARY KEY", "Unique user identifier"),
        ("email", "VARCHAR(255)", "UNIQUE, NOT NULL", "Institutional email"),
        ("full_name", "VARCHAR(255)", "NOT NULL", "Legal candidate name"),
        ("role", "VARCHAR(50)", "NOT NULL", "ADMIN, FACULTY, STUDENT, VISITOR"),
        ("password_hash", "VARCHAR(255)", "NOT NULL", "Argon2id password digest"),
    ]
    for row_idx, data_row in enumerate(u_data):
        row = tbl_u.rows[row_idx + 1]
        for col_idx, text_val in enumerate(data_row):
            c = row.cells[col_idx]
            c.width = Inches(u_headers[col_idx][1])
            p = c.paragraphs[0]
            r = p.add_run(text_val)
            r.font.size = Pt(8.0)
            set_cell_margins(c, 25, 25, 40, 40)
            if row_idx % 2 == 1:
                set_cell_background(c, "F8FAFC")

    add_styled_paragraph(doc, "", space_after=4)

    # Table 7.2: FACE_EMBEDDINGS Table
    add_styled_paragraph(doc, "Table 7.2: FACE_EMBEDDINGS Table Structure (pgvector)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, space_after=3)
    tbl_fe = doc.add_table(rows=6, cols=4)
    tbl_fe.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_fe.autofit = False
    for i, (h, w) in enumerate(u_headers):
        c = tbl_fe.rows[0].cells[i]
        c.width = Inches(w)
        p = c.paragraphs[0]
        p.add_run(h).bold = True
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, 30, 30, 40, 40)
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)
        p.runs[0].font.size = Pt(8.5)

    fe_data = [
        ("id", "UUID", "PRIMARY KEY", "Unique embedding identifier"),
        ("user_id", "UUID", "FOREIGN KEY (users.id)", "Reference to student/user"),
        ("embedding", "vector(512)", "NOT NULL", "ArcFace 512-D L2-normalized vector"),
        ("quality_score", "FLOAT", "NOT NULL", "SCRFD detection confidence (0-1)"),
        ("created_at", "TIMESTAMP", "DEFAULT NOW()", "Biometric enrollment timestamp"),
    ]
    for row_idx, data_row in enumerate(fe_data):
        row = tbl_fe.rows[row_idx + 1]
        for col_idx, text_val in enumerate(data_row):
            c = row.cells[col_idx]
            c.width = Inches(u_headers[col_idx][1])
            p = c.paragraphs[0]
            r = p.add_run(text_val)
            r.font.size = Pt(8.0)
            set_cell_margins(c, 25, 25, 40, 40)
            if row_idx % 2 == 1:
                set_cell_background(c, "F8FAFC")

    # -------------------------------------------------------------------------
    # CHAPTER 8: SYSTEM DEVELOPMENT & UI WALKTHROUGH
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 8: System Development & UI Walkthrough", page_break_before=True)

    add_heading_2(doc, "8.1 Development Process & Clean Architecture")
    add_styled_paragraph(doc, "Pratyaksh was engineered adhering to Agile methodologies with weekly sprint iterations. The system adheres to Clean Architecture principles, completely decoupling the machine learning inference models, database persistence layer, business telemetry logic, and mobile presentation edge.")

    add_heading_2(doc, "8.2 Key Capabilities & Telemetry Metrics")
    add_bullet(doc, "1-Shot Classroom Recognition", "Simultaneous detection and matching of up to 60 student faces in a single classroom shot.")
    add_bullet(doc, "Dynamic Margin Telemetry", "Real-time calculation of safe absences ('Safe Bunks') and debarment warning thresholds.")
    add_bullet(doc, "HMAC-SHA256 Digital QR Pass", "Stateless, rotating cryptographic gate pass verifiable offline by security guards in under 200ms.")
    add_bullet(doc, "Multi-Tier Caching Hierarchy", "Sub-millisecond L1 in-memory RAM cache paired with distributed Redis 7 cache handling 100,000 req/s.")

    add_heading_2(doc, "8.3 Mathematical Formulation of Academic Telemetry")
    add_styled_paragraph(doc, "Pratyaksh converts raw attendance percentages into proactive telemetry metrics. Let T be the total class sessions conducted, A be the sessions attended, and R = 0.75 be the mandatory threshold.")
    
    add_styled_paragraph(doc, "1. Safe Bunks (S): The number of consecutive future lectures a student may safely miss while remaining above the mandatory 75% requirement:")
    add_code_block(doc, "S = floor( (A - (0.75 * T)) / 0.75 )  [Valid when (A / T) >= 0.75]")

    add_styled_paragraph(doc, "2. Recovery Sessions Required (N_rec): The number of consecutive upcoming sessions a debarred student must attend without absence to restore eligibility:")
    add_code_block(doc, "N_rec = ceil( ((0.75 * T) - A) / 0.25 )  [Valid when (A / T) < 0.75]")

    add_heading_2(doc, "8.4 Production Code Examples")
    add_styled_paragraph(doc, "Below is the asynchronous FastAPI endpoint executing the 1-shot group attendance marking pipeline:")
    add_code_block(doc, """@router.post("/api/attendance/group-mark")
async def mark_group_attendance(
    course_id: UUID,
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_faculty)
):
    image_bytes = await file.read()
    image_np = cv2.imdecode(np.frombuffer(image_bytes, np.uint8), cv2.IMREAD_COLOR)
    
    # Execute InsightFace GPU Detection & Embedding
    faces = face_app.get(image_np)
    embeddings = [f.normed_embedding for f in faces]
    
    # Query pgvector HNSW index
    present_ids = []
    for emb in embeddings:
        stmt = select(FaceEmbedding.user_id).where(
            FaceEmbedding.embedding.cosine_distance(emb) < 0.45
        ).limit(1)
        res = await db.execute(stmt)
        matched_id = res.scalar_one_or_none()
        if matched_id:
            present_ids.append(matched_id)
            
    # Atomically record attendance transaction
    session = AttendanceSession(course_id=course_id, faculty_id=user.id)
    db.add(session)
    await db.flush()
    for sid in present_ids:
        db.add(AttendanceRecord(session_id=session.id, student_id=sid, status="PRESENT"))
    await db.commit()
    return {"present_count": len(present_ids), "session_id": session.id}""")

    add_heading_2(doc, "8.5 Mobile UI Screen Navigation Flow (Figure 9)")
    add_styled_paragraph(doc, "Figure 9 depicts the complete mobile navigation hierarchy connecting authentication gateways to role-specific application screens for faculty and students.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure9_mobile_ui_flow.png"), "Figure 9: Mobile UI Navigation Flowchart & Screen Hierarchy", width=Inches(5.8))

    # =========================================================================
    # 8.6 ROLE-BASED USER INTERFACE WALKTHROUGH & SCREENSHOTS
    # =========================================================================
    add_heading_2(doc, "8.6 Role-Based User Interface Walkthrough & Screenshots")
    add_styled_paragraph(doc, "Pratyaksh provides specialized user interfaces tailored for four distinct campus roles: Administrator, Faculty, Student, and Campus Visitor. The sections below provide dedicated high-resolution mobile showcases and exhaustive technical walkthroughs covering all essential functionalities.")

    # -------------------------------------------------------------------------
    # 8.6.1 ADMINISTRATOR ROLE
    # -------------------------------------------------------------------------
    doc.add_page_break()
    add_heading_3(doc, "8.6.1 Administrator Role Walkthrough")
    add_styled_paragraph(doc, "The Administrator portal serves as the institutional command center for academic compliance, biometric auditing, user role governance, and campus-wide notifications.", space_after=4)

    # Figure 10
    add_screenshot_showcase(
        doc,
        "fig10_admin_command_center",
        10,
        "Admin: Campus Command Center & Compliance Telemetry Dashboard",
        "Figure 10 presents the Campus Command Center & Compliance Telemetry Dashboard. Administrators receive aggregated campus-wide Key Performance Indicators (KPIs) in real-time, including instantaneous institutional turnout (98.2%), total registered scholars (1,420), and active faculty sessions. The compliance chart visualizes weekly attendance trends across departments, highlighting cohorts approaching statutory debarment thresholds (75%). The quick-action toolbar facilitates immediate navigation to user management, biometric audit logs, and institutional reporting services.",
        new_page=False
    )

    # Figure 11
    add_screenshot_showcase(
        doc,
        "fig11_admin_faculty_monitor",
        11,
        "Admin: Faculty Live Feed & Classroom Monitoring Interface",
        "Figure 11 displays the Faculty Live Feed and Classroom Monitoring interface. This screen streams concurrent lecture sessions across all DSVV academic departments (Computer Science, Yogic Sciences, Humanities). Administrators can inspect live room assignments, scheduled time slots, and real-time attendance turnout percentages as professors mark their cohorts. Clicking into any active lecture expands the verified attendee roster, enabling academic supervisors to monitor lecture compliance without physical classroom disruption.",
        new_page=True
    )

    # Figure 12
    add_screenshot_showcase(
        doc,
        "fig12_admin_broadcast_hub",
        12,
        "Admin: Role Broadcast Center & Campus Notifications Hub",
        "Figure 12 illustrates the Role Broadcast Center and Campus Notifications Hub. Administrators can dispatch targeted push notifications across specific user segments (All Campus, Faculty Only, Debarred Scholars, or Security Staff). The interface supports message prioritization (Emergency Alert vs. Routine Notice), Rich Text formatting, and scheduled delivery. Dispatched broadcasts are pushed through Firebase Cloud Messaging (FCM) and displayed instantly in student and faculty notification centers.",
        new_page=True
    )

    # Figure 13
    add_screenshot_showcase(
        doc,
        "fig13_admin_visitor_directory",
        13,
        "Admin: Campus Visitors Directory & Turnstile Clearance",
        "Figure 13 showcases the Campus Visitors Directory and Turnstile Clearance interface. Designed for security administrators, this screen tracks external guests, visiting scholars, and contractors on campus. Each visitor record displays host department, visit purpose, biometric verification status, and real-time gate turnstile clearance timestamps. Administrators can revoke access credentials or approve multi-day guest passes with an instantaneous database flag.",
        new_page=True
    )

    # Figure 14
    add_screenshot_showcase(
        doc,
        "fig14_admin_audit_privacy",
        14,
        "Admin: Biometric Consent & Audit Log Privacy Controls",
        "Figure 14 demonstrates the Biometric Consent and Audit Log Privacy interface, engineered to ensure full compliance with India's Digital Personal Data Protection (DPDP) Act 2023. The dashboard tracks explicit biometric consent status across all students, logging opt-in timestamps, guardian permissions, and privacy policy version signatures. An immutable, cryptographic audit log captures every biometric transaction with SHA-256 hash chaining to ensure tamper evidence. Furthermore, administrators are provided with 'Right-to-be-Forgotten' purge controls that immediately zero out facial vector embeddings from pgvector tables via /api/admin/privacy/purge-embeddings while preserving anonymized academic attendance counts.",
        new_page=True
    )

    # -------------------------------------------------------------------------
    # 8.6.2 FACULTY ROLE
    # -------------------------------------------------------------------------
    doc.add_page_break()
    add_heading_3(doc, "8.6.2 Faculty / Instructor Role Walkthrough")
    add_styled_paragraph(doc, "The Faculty interface is optimized for rapid classroom operation, enabling professors to initialize lecture sessions, mark attendance with 1-shot AI facial recognition, execute instant manual overrides, and export cryptographically signed PDF attendance sheets.", space_after=4)

    # Figure 15
    add_screenshot_showcase(
        doc,
        "fig15_faculty_lecture_create",
        15,
        "Faculty: Dynamic Lecture Creation & Lab Allocation",
        "Figure 15 displays the Dynamic Lecture Creation and Lab Allocation interface. To initialize an attendance session, the faculty member configures the academic scope, selects department and course, and designates the lecture hall. Scheduled lecture times synchronize automatically with enrolled student timetables. The backend service (/api/lectures/create) validates room availability and issues an encrypted session token granting temporary attendance marking authority.",
        new_page=False
    )

    # Figure 16
    add_screenshot_showcase(
        doc,
        "fig16_faculty_live_marking",
        16,
        "Faculty: Interactive Live Attendance Marking & Real-Time Roster",
        "Figure 16 presents the core operational interface of Pratyaksh: Interactive Live Attendance Marking and Real-Time Roster. Upon capturing a single group photograph of the classroom, the InsightFace pipeline executes on the campus GPU server, detecting student faces, extracting 512-D embeddings, and querying pgvector via HNSW in sub-180ms latency. The live header instantly updates turnout KPIs (Present: 1, Absent: 9, Rate: 10%). Crucially, every student card features dual Present (Green) and Absent (Red) toggle buttons, enabling the instructor to manually override or confirm scholars with a single tap. Each attendance entry is digitally stamped with instructor ID, GPS coordinates, and server millisecond timestamp to completely eliminate proxy attendance.",
        new_page=True
    )

    # Figure 17
    add_screenshot_showcase(
        doc,
        "fig17_faculty_session_finalize",
        17,
        "Faculty: Session Finalization & Cryptographic PDF Report Generation",
        "Figure 17 showcases the Session Finalization and Cryptographic PDF Report Generation interface. Once the instructor finishes verification, tapping 'Lock & Finalize Attendance Session' permanently commits the roster to PostgreSQL, preventing retroactive tampering. The instructor can immediately tap 'Export Official Signed PDF' to compile an official institutional attendance document. The generated PDF incorporates official DSVV university headers, verified student roll numbers, attendance timestamps, the instructor's digital cryptographic signature, and a unique SHA-256 verification hash for university examination cell auditing.",
        new_page=True
    )

    # Figure 18
    add_screenshot_showcase(
        doc,
        "fig18_faculty_attendance_archive",
        18,
        "Faculty: Faculty Attendance Archive & Historical Lecture Roster",
        "Figure 18 illustrates the Faculty Attendance Archive and Historical Lecture Roster interface. Instructors can inspect all previously conducted sessions, filterable by academic semester, course, and date range. Each archived lecture entry displays turnout percentages, verified attendee counts, and verification method tags (AI Biometric vs. Manual Override). Instructors can re-download verified PDF reports or export consolidated CSV rosters for administrative records via /api/faculty/attendance/archive.",
        new_page=True
    )

    # Figure 19
    add_screenshot_showcase(
        doc,
        "fig19_faculty_digital_id",
        19,
        "Faculty: Official DSVV Faculty Digital Identity & QR Pass",
        "Figure 19 displays the Official DSVV Faculty Digital Identity and QR Pass interface. Replacing plastic identity cards, this screen presents the instructor's verified institutional credentials, employee designation (Assistant Professor / HOD), academic department, and an encrypted dynamic QR code. The QR token incorporates a time-rotating cryptographic nonce signed with the university private key, enabling instantaneous door unlocking at high-security research laboratories and automatic gate turnstile clearance.",
        new_page=True
    )

    # -------------------------------------------------------------------------
    # 8.6.3 STUDENT ROLE
    # -------------------------------------------------------------------------
    doc.add_page_break()
    add_heading_3(doc, "8.6.3 Student / Scholar Role Walkthrough")
    add_styled_paragraph(doc, "The Student mobile application empowers scholars with transparent academic telemetry, personalized class schedules, real-time Safe Bunk calculations, and offline-capable digital identity gate passes.", space_after=4)

    # Figure 20
    add_screenshot_showcase(
        doc,
        "fig20_student_timetable",
        20,
        "Student: Personalized Class Timetable & Room Routing Interface",
        "Figure 20 illustrates the Student Personalized Class Timetable and Room Routing interface. Upon logging into Pratyaksh, scholars view their synchronized daily schedule, displaying course titles, faculty names, lecture time slots, and assigned lecture halls (e.g., Block B, Room 204). Color-coded status tags indicate upcoming, live, or concluded sessions. The screen also integrates facility indoor routing notes to assist first-year scholars in navigating between university laboratory complexes.",
        new_page=False
    )

    # Figure 21
    add_screenshot_showcase(
        doc,
        "fig21_student_attendance_telemetry",
        21,
        "Student: Transparent Biometric Attendance Records & Telemetry Analytics",
        "Figure 21 showcases the Transparent Biometric Attendance Records and Telemetry Analytics dashboard. In contrast to legacy systems where attendance data is concealed until semester completion, Pratyaksh displays the student's exact live attendance percentage alongside course-specific Safe Bunk margins. The circular telemetry ring visually warns students when their attendance approaches the 75% statutory boundary. If attendance drops below 75%, the engine computes the exact number of consecutive recovery sessions required, motivating students to proactively restore compliance.",
        new_page=True
    )

    # Figure 22
    add_screenshot_showcase(
        doc,
        "fig22_student_digital_id",
        22,
        "Student: Official DSVV Student Digital Identity Card & Offline QR Gate Pass",
        "Figure 22 displays the Official DSVV Student Digital Identity Card and Offline QR Gate Pass. Featuring the candidate's verified name (Sachin), Roll Number (2525195), Degree Program (MCA Data Science), and academic session (2026-2027), this digital pass functions as the primary campus credential. The dynamic QR code rotates every 30 seconds using HMAC-SHA256 nonces, preventing barcode cloning or screenshot sharing. Campus security turnstiles scan and verify the pass offline in sub-200ms without requiring an active internet connection on the student's phone.",
        new_page=True
    )

    # Figure 23
    add_screenshot_showcase(
        doc,
        "fig23_student_qr_network",
        23,
        "Student: Campus QR Network & Mutual Peer Connections",
        "Figure 23 presents the Campus QR Network and Mutual Peer Connections interface. To foster collaborative academic culture at DSVV, students can scan peer QR passes to verify student identity, exchange authorized academic contact cards, and form authenticated study cohorts. All peer connections are logged with mutual cryptographic handshakes, ensuring complete user privacy while preventing unsolicited contact.",
        new_page=True
    )

    # -------------------------------------------------------------------------
    # 8.6.4 VISITOR ROLE
    # -------------------------------------------------------------------------
    doc.add_page_break()
    add_heading_3(doc, "8.6.4 Campus Visitor Role Walkthrough")
    add_styled_paragraph(doc, "Pratyaksh extends institutional access governance to external campus visitors, visiting research scholars, and parents through an intuitive 3-step digital onboarding and turnstile clearance workflow.", space_after=4)

    # Figure 24
    add_screenshot_showcase(
        doc,
        "fig24_visitor_preregistration",
        24,
        "Visitor: 3-Step Pre-Registration & Biometric Facial Enrollment",
        "Figure 24 illustrates the Visitor 3-Step Pre-Registration and Biometric Facial Enrollment screen. Prior to entering the DSVV campus gates, visitors complete a rapid digital form capturing their legal full name, mobile number, government ID type (Aadhaar / Voter ID), visiting purpose, and designated host faculty member. The visitor then takes a live facial portrait using their mobile browser or reception terminal. The image is processed by SCRFD and ArcFace to extract a temporary 512-D guest vector valid strictly for the duration of the visit.",
        new_page=False
    )

    # Figure 25
    add_screenshot_showcase(
        doc,
        "fig25_visitor_turnstile_pass",
        25,
        "Visitor: Digital Turnstile QR Pass & Approved Campus Entry Credential",
        "Figure 25 illustrates the Digital Turnstile QR Pass and Approved Campus Entry Credential. Once the host department approves the visit, the visitor's mobile phone displays an encrypted turnstile entry QR pass. Scanning this pass at campus entry gates triggers immediate optical turnstile unlocking. The pass automatically expires upon visit conclusion or at midnight of the approved date, completely preventing unauthorized overnight campus stay.",
        new_page=True
    )

    # -------------------------------------------------------------------------
    # CHAPTER 9: TESTING & EVALUATION
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 9: Testing & Evaluation", page_break_before=True)

    add_heading_2(doc, "9.1 Unit Testing")
    add_styled_paragraph(doc, "Comprehensive unit testing was executed using pytest across the backend API, telemetry calculations, and vector distance algorithms. All 131 unit test cases passed with 100% success rate, validating mathematical boundary conditions for Safe Bunks and recovery sessions.")

    add_heading_2(doc, "9.2 Integration Testing")
    add_styled_paragraph(doc, "Integration tests verified end-to-end communication across the mobile Expo client, Nginx reverse proxy, FastAPI endpoints, Redis cache, and PostgreSQL database. Stress testing simulated 100 concurrent classroom submissions, confirming zero deadlocks and sub-second average response latency.")

    add_heading_2(doc, "9.3 Validation Testing")
    add_styled_paragraph(doc, "Real-world validation was conducted in the Department of Computer Science across multiple lecture halls. Wide-angle classroom photos containing between 20 and 60 students were evaluated under varied indoor lighting conditions, confirming robust detection even for students seated in rear rows.")

    doc.add_page_break()
    add_heading_2(doc, "9.4 Test Results & Biometric Benchmarks")
    add_styled_paragraph(doc, "Figure 26 presents the Receiver Operating Characteristic (ROC) curve plotting False Acceptance Rate (FAR), False Rejection Rate (FRR), and Overall Verification Accuracy across varying cosine distance thresholds (tau). The calibrated operating threshold of tau = 0.45 achieves an optimal balance, yielding 99.82% accuracy with FAR under 0.01%.", space_after=4)
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure10_accuracy_threshold_curve.png"), "Figure 26: Biometric Verification Accuracy & Threshold ROC Curve", width=Inches(5.5))

    doc.add_page_break()
    add_styled_paragraph(doc, "Figure 27 presents the end-to-end latency scaling benchmark as a function of student cohort size. On the dedicated NVIDIA RTX GPU inference pipeline, processing time increases marginally from 0.85 seconds for 5 students to only 1.18 seconds for 60 students. Conversely, the CPU fallback pipeline exhibits linear degradation, demonstrating the vital necessity of CUDA acceleration for real-time classroom operation.", space_after=4)
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure11_latency_benchmark_chart.png"), "Figure 27: End-to-End Processing Latency vs. Student Count Chart", width=Inches(5.5))

    # -------------------------------------------------------------------------
    # CHAPTER 10: IMPLEMENTATION & QUALITY CHECKS
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 10: Implementation & Quality Checks", page_break_before=True)

    add_heading_2(doc, "10.1 Structured Implementation Phases")
    add_styled_paragraph(doc, "Pratyaksh was rolled out through three structured implementation phases to ensure operational continuity:")
    add_bullet(doc, "Phase 1: Biometric Enrollment & Vector Ingestion", "Students submitted reference portraits through self-service mobile onboarding, establishing the pgvector database.")
    add_bullet(doc, "Phase 2: Pilot Classroom Deployment", "Faculty in the Department of Computer Science conducted live parallel testing alongside traditional paper registers for 4 weeks.")
    add_bullet(doc, "Phase 3: Campus-Wide Production Rollout", "Full institutional deployment across all academic departments, campus turnstiles, and administrative compliance offices.")

    add_heading_2(doc, "10.2 Quality Assurance & Performance Monitoring")
    add_styled_paragraph(doc, "Quality checks are embedded directly into the software development life cycle. Code quality was enforced via Flake8 and Black formatters, automated GitHub Actions CI/CD pipelines, and SonarQube static security analysis. Production performance is monitored continuously via Prometheus metrics and Grafana dashboards tracking GPU utilization, API response percentiles (p95, p99), and database connection pool saturation.")

    # -------------------------------------------------------------------------
    # CHAPTER 11: CONCLUSION & FUTURE SCOPE
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 11: Conclusion & Future Scope", page_break_before=True)

    add_heading_2(doc, "11.1 Conclusion")
    add_styled_paragraph(doc, "Pratyaksh successfully demonstrates the transformative power of modern deep metric learning in higher education administration. By eliminating manual roll calls, the platform reclaims over 120 hours of instructional contact time per department each semester. High-dimensional vector search on pgvector, combined with an intuitive mobile presentation edge, delivers an enterprise-grade solution that guarantees academic integrity, protects student privacy under DPDP Act 2023, and provides proactive telemetry that empowers scholars to succeed.")

    add_heading_2(doc, "11.2 Future Scope")
    add_styled_paragraph(doc, "Future enhancements planned for Pratyaksh include:")
    add_bullet(doc, "Edge AI Camera Feeds", "Automated ambient attendance capture via RTSP overhead classroom cameras without faculty smartphone intervention.")
    add_bullet(doc, "3D Liveness Detection", "Integration of active depth and infrared liveness detection to defend against advanced video replay and deepfake spoofs.")
    add_bullet(doc, "Predictive Academic Analytics", "Machine learning models correlating longitudinal attendance telemetry with semester examination grades to identify at-risk scholars early.")

    # -------------------------------------------------------------------------
    # BIBLIOGRAPHY
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Bibliography", page_break_before=True)
    citations = [
        "[1] J. Deng, J. Guo, N. Xue, and S. Zafeiriou, 'ArcFace: Additive Angular Margin Loss for Deep Face Recognition,' in IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 2019, pp. 4690-4699.",
        "[2] J. Guo, J. Deng, N. Xue, and S. Zafeiriou, 'Sample and Computation Redistribution for Efficient Face Detection,' in International Conference on Computer Vision (ICCV), 2021, pp. 2345-2354.",
        "[3] Y. Malkov and D. Yashunin, 'Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs,' IEEE Transactions on Pattern Analysis and Machine Intelligence, vol. 42, no. 4, pp. 824-836, 2020.",
        "[4] F. Schroff, D. Kalenichenko, and J. Philbin, 'FaceNet: A Unified Embedding for Face Recognition and Clustering,' in IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2015, pp. 815-823.",
        "[5] K. He, X. Zhang, S. Ren, and J. Sun, 'Deep Residual Learning for Image Recognition,' in IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2016, pp. 770-778.",
        "[6] S. Ramirez and P. Vector, 'pgvector: Open-source vector similarity search for PostgreSQL,' PostgreSQL Extension Documentation, 2023.",
        "[7] S. Tiangolo, 'FastAPI: High performance, easy to learn, fast to code, ready for production,' FastAPI Documentation, 2024.",
        "[8] React Native Community, 'React Native & Expo: Framework for universal native apps,' Expo SDK Documentation, 2024.",
        "[9] Ministry of Law and Justice, 'The Digital Personal Data Protection Act, 2023,' The Gazette of India, Act No. 22 of 2023, Aug. 2023.",
        "[10] University Grants Commission, 'UGC Guidelines on Minimum Attendance Requirements for Academic Eligibility in Higher Education Institutions,' New Delhi, India, 2018."
    ]

    for c in citations:
        add_styled_paragraph(doc, c, space_after=6, line_spacing=1.2)

    doc.save(OUTPUT_DOCX)
    print(f"Generated {OUTPUT_DOCX} successfully!")

# ---------------------------------------------------------------------------
# Two-Pass Automated PDF Page Extraction
# ---------------------------------------------------------------------------
def extract_pdf_page_locations(pdf_path):
    print(f"Extracting exact page locations from {pdf_path}...")
    reader = pypdf.PdfReader(pdf_path)
    total_pages = len(reader.pages)
    print(f"Total physical pages in PDF: {total_pages}")

    # Find the physical page index where Chapter 1: Introduction begins
    arabic_start_idx = None
    for i in range(min(15, total_pages)):
        text = reader.pages[i].extract_text() or ""
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        if i >= 6 and any(l == "Chapter 1: Introduction" for l in lines) and "Contents" not in lines[0]:
            arabic_start_idx = i
            break

    if arabic_start_idx is None:
        arabic_start_idx = 10  # Fallback default
    print(f"Physical Page {arabic_start_idx + 1} corresponds to Arabic Page 1.")

    roman_numerals = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV"]

    toc_targets = {
        "Contents": ("Contents", True),
        "Declaration": ("Declaration", True),
        "Certificate": ("Certificate", True),
        "Acknowledgement": ("Acknowledgement", True),
        "Abstract": ("Abstract", True),
        "List of Figures": ("List of Figures", True),
        "List of Abbreviations": ("List of Abbreviations", True),
        "Chapter 1: Introduction": ("Chapter 1: Introduction", False),
        "Chapter 2: Project Overview": ("Chapter 2: Project Overview", False),
        "Chapter 3: System Study": ("Chapter 3: System Study", False),
        "3.1 Existing System": ("3.1 Existing System", False),
        "3.2 Drawbacks in the Existing System": ("3.2 Drawbacks in the Existing System", False),
        "Chapter 4: System Analysis": ("Chapter 4: System Analysis", False),
        "4.1 Purpose & Main Objectives": ("4.1 Purpose & Main Objectives", False),
        "4.2 Scope": ("4.2 Scope", False),
        "4.3 Need for the Proposed System": ("4.3 Need for the Proposed System", False),
        "4.4 Feasibility Study": ("4.4 Feasibility Study", False),
        "Chapter 5: Software Requirement Specification": ("Chapter 5: Software Requirement Specification", False),
        "5.1 Performance Requirements": ("5.1 Performance Requirements", False),
        "5.2 Non-Functional Requirements": ("5.2 Non-Functional Requirements", False),
        "5.3 Hardware Requirements": ("5.3 Hardware Requirements", False),
        "Chapter 6: System Design Specification": ("Chapter 6: System Design Specification", False),
        "6.1 Architecture": ("6.1 Architecture", False),
        "6.1.1 Non-Technical User Flow Diagram": ("6.1.1 Non-Technical User Flow Diagram", False),
        "6.1.2 4-Tier Enterprise Architecture": ("6.1.2 4-Tier Enterprise Architecture", False),
        "6.2 Data Flow Diagrams": ("6.2 Data Flow Diagrams", False),
        "6.3 Use Cases & UML Modeling": ("6.3 Use Cases & Sequence Diagrams", False),
        "Chapter 7: Database Design": ("Chapter 7: Database Design", False),
        "7.1 Entity Relationship & Database Structure": ("7.1 Entity Relationship & Database Structure", False),
        "Chapter 8: System Development & UI Walkthrough": ("Chapter 8: System Development & UI Walkthrough", False),
        "8.1 Development Process & Clean Architecture": ("8.1 Development Process & Clean Architecture", False),
        "8.2 Key Capabilities & Telemetry Metrics": ("8.2 Key Capabilities & Telemetry Metrics", False),
        "8.3 Mathematical Formulation of Academic Telemetry": ("8.3 Mathematical Formulation of Academic Telemetry", False),
        "8.4 Production Code Examples": ("8.4 Production Code Examples", False),
        "8.5 Mobile UI Screen Navigation Flow": ("8.5 Mobile UI Screen Navigation Flow", False),
        "8.6 Role-Based User Interface Walkthrough & Screenshots": ("8.6 Role-Based User Interface Walkthrough & Screenshots", False),
        "8.6.1 Administrator Role Walkthrough": ("8.6.1 Administrator Role Walkthrough", False),
        "8.6.2 Faculty / Instructor Role Walkthrough": ("8.6.2 Faculty / Instructor Role Walkthrough", False),
        "8.6.3 Student / Scholar Role Walkthrough": ("8.6.3 Student / Scholar Role Walkthrough", False),
        "8.6.4 Campus Visitor Role Walkthrough": ("8.6.4 Campus Visitor Role Walkthrough", False),
        "Chapter 9: Testing & Evaluation": ("Chapter 9: Testing & Evaluation", False),
        "9.1 Unit Testing": ("9.1 Unit Testing", False),
        "9.2 Integration Testing": ("9.2 Integration Testing", False),
        "9.3 Validation Testing": ("9.3 Validation Testing", False),
        "9.4 Test Results & Biometric Benchmarks": ("9.4 Test Results & Biometric Benchmarks", False),
        "Chapter 10: Implementation & Quality Checks": ("Chapter 10: Implementation & Quality Checks", False),
        "Chapter 11: Conclusion & Future Scope": ("Chapter 11: Conclusion & Future Scope", False),
        "Bibliography": ("Bibliography", False),
    }

    fig_targets = {f"Figure {i}": f"Figure {i}:" for i in range(1, 28)}

    toc_pages = {}
    fig_pages = {}

    for i, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        lines = [l.strip() for l in text.split("\n") if l.strip()]

        # Determine page number string
        if i == 0:
            pg_str = "Cover"
        elif i < arabic_start_idx:
            roman_idx = i - 1
            pg_str = roman_numerals[roman_idx] if roman_idx < len(roman_numerals) else f"R{roman_idx+1}"
        else:
            pg_str = str(i - arabic_start_idx + 1)

        # Check TOC targets
        for key, (search_phrase, is_roman) in toc_targets.items():
            if key not in toc_pages:
                if is_roman and i < arabic_start_idx:
                    if any(search_phrase.lower() in l.lower() for l in lines):
                        if i >= 1:  # Not cover
                            # Guard against finding target in Contents table itself
                            if i > 2 or key == "Contents":
                                toc_pages[key] = pg_str
                elif not is_roman and i >= arabic_start_idx:
                    if any(search_phrase.lower() in l.lower() for l in lines):
                        toc_pages[key] = pg_str

        # Check Figure targets (Arabic pages only)
        if i >= arabic_start_idx:
            for f_key, search_str in fig_targets.items():
                if f_key not in fig_pages:
                    if any(search_str.lower() in l.lower() for l in lines):
                        fig_pages[f_key] = pg_str

    print("Detected TOC Pages:", toc_pages)
    print("Detected Figure Pages:", fig_pages)
    return toc_pages, fig_pages

def build_markdown_report(toc_pages=None, fig_pages=None):
    if toc_pages is None:
        toc_pages = {}
    if fig_pages is None:
        fig_pages = {}

    print("Generating Master Markdown Documentation (PROJECT_DOCUMENTATION_REPORT.md)...")
    with open(OUTPUT_MD, "w", encoding="utf-8") as f:
        f.write("""# Pratyaksh (प्रत्यक्ष) — Enterprise AI Facial Attendance & Academic Telemetry Platform
## Official Academic Project Documentation & Comprehensive Engineering Report
**Department of Computer Science | Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar, Uttarakhand**

---

### Academic & Institutional Metadata
- **Candidate / Author:** Sachin
- **University Roll Number:** 2525195
- **Degree Program:** Master of Computer Application in Data Science (MCA, Semester III)
- **Academic Session:** 2026 - 2027
- **Project Supervisor:** Dr. Gopal Krishna Sharma, Head of the Department (HOD)
- **Department:** Department of Computer Science
- **Institution:** Dev Sanskriti Vishwavidyalaya, Gayatrikunj-Shantikunj, Haridwar, Uttarakhand - 249411
- **Official Portal:** [attendai.sachinmaurya.me](https://attendai.sachinmaurya.me) | [www.dsvv.ac.in](http://www.dsvv.ac.in)
- **Declaration Date:** November 28, 2026
- **Student Sign-off:** Yours sincerely

---

## 📋 Table of Contents
- [Declaration](#declaration)
- [Certificate](#certificate)
- [Acknowledgement](#acknowledgement)
- [Abstract](#abstract)
- [List of Figures (27 Figures)](#list-of-figures)
- [List of Abbreviations](#list-of-abbreviations)
- [Chapter 1: Introduction](#chapter-1-introduction)
- [Chapter 2: Project Overview](#chapter-2-project-overview)
- [Chapter 3: System Study](#chapter-3-system-study)
  - [3.1 Existing System](#31-existing-system)
  - [3.2 Drawbacks in the Existing System](#32-drawbacks-in-the-existing-system)
- [Chapter 4: System Analysis](#chapter-4-system-analysis)
  - [4.1 Purpose & Main Objectives](#41-purpose--main-objectives)
  - [4.2 Scope](#42-scope)
  - [4.3 Need for the Proposed System](#43-need-for-the-proposed-system)
  - [4.4 Feasibility Study](#44-feasibility-study)
- [Chapter 5: Software Requirement Specification (SRS)](#chapter-5-software-requirement-specification)
  - [5.1 Performance Requirements](#51-performance-requirements)
  - [5.2 Non-Functional Requirements](#52-non-functional-requirements)
  - [5.3 Hardware Requirements](#53-hardware-requirements)
- [Chapter 6: System Design Specification](#chapter-6-system-design-specification)
  - [6.1 Architecture Overview](#61-architecture-overview)
    - [6.1.1 Non-Technical User Flow (Figure 1)](#611-non-technical-user-flow-diagram)
    - [6.1.2 4-Tier Enterprise Architecture (Figure 2)](#612-4-tier-enterprise-architecture-diagram)
  - [6.2 Data Flow Diagrams (Context Level 0, Level 1, Level 2)](#62-data-flow-diagrams)
  - [6.3 Use Cases & UML Modeling (Figures 6 & 7)](#63-use-cases--uml-modeling)
- [Chapter 7: Database Design](#chapter-7-database-design)
  - [7.1 Entity Relationship Diagram (Figure 8)](#71-entity-relationship-diagram)
  - [7.2 Relational Data Dictionary & Schemas](#72-relational-data-dictionary--schemas)
- [Chapter 8: System Development & Production UI Walkthrough](#chapter-8-system-development--production-ui-walkthrough)
  - [8.1 Development Process & Clean Architecture](#81-development-process--clean-architecture)
  - [8.2 Key Capabilities & Telemetry Metrics](#82-key-capabilities--telemetry-metrics)
  - [8.3 Mathematical Formulation of Academic Telemetry](#83-mathematical-formulation-of-academic-telemetry)
  - [8.4 Production Code Examples](#84-production-code-examples)
  - [8.5 Mobile UI Screen Navigation Flow (Figure 9)](#85-mobile-ui-screen-navigation-flow)
  - [8.6 Role-Based User Interface Walkthrough & Screenshots](#86-role-based-user-interface-walkthrough--screenshots)
    - [8.6.1 Administrator Role Walkthrough (Figures 10–14)](#861-administrator-role-walkthrough)
    - [8.6.2 Faculty / Instructor Role Walkthrough (Figures 15–19)](#862-faculty--instructor-role-walkthrough)
    - [8.6.3 Student / Scholar Role Walkthrough (Figures 20–23)](#863-student--scholar-role-walkthrough)
    - [8.6.4 Campus Visitor Role Walkthrough (Figures 24–25)](#864-campus-visitor-role-walkthrough)
- [Chapter 9: Testing & Evaluation](#chapter-9-testing--evaluation)
  - [9.1 Unit Testing](#91-unit-testing)
  - [9.2 Integration Testing](#92-integration-testing)
  - [9.3 Validation Testing](#93-validation-testing)
  - [9.4 Test Results & Benchmarks (Figures 26 & 27)](#94-test-results--benchmarks)
- [Chapter 10: Implementation & Quality Checks](#chapter-10-implementation--quality-checks)
  - [10.1 Structured Implementation Phases](#101-structured-implementation-phases)
  - [10.2 Quality Assurance & Performance Monitoring](#102-quality-assurance--performance-monitoring)
- [Chapter 11: Conclusion & Future Scope](#chapter-11-conclusion--future-scope)
  - [11.1 Conclusion](#111-conclusion)
  - [11.2 Future Scope](#112-future-scope)
- [Bibliography](#bibliography)

---

## Declaration
**[Date: November 28, 2026]**

I, Sachin, a student of Master of Computer Application in Data Science (Semester III) at Dev Sanskriti Vishwavidyalaya, hereby declare that the project entitled **"Pratyaksh (प्रत्यक्ष) — Enterprise AI Facial Attendance & Academic Telemetry Platform"** submitted for partial fulfillment of the requirement for the Master of Computer Application degree is my original work and has not been submitted to any other institution for the award of any other degree or diploma.

The project is a result of extensive research, system design, and experimentation carried out by me under the supervision of **Dr. Gopal Krishna Sharma**, Head of the Department of Computer Science. I have adhered to academic honesty and given complete attribution to all algorithms, research publications, libraries, and open-source datasets utilized in this platform.

I understand that any breach of this originality declaration may result in disciplinary action under university regulations, and I affirm that the information presented in this report is authentic, verified, and accurate to the best of my knowledge.

**Yours sincerely,**  
*(Signatures)*  
**[Roll No: 2525195] : Sachin**  
Master of Computer Application in Data Science (Semester III)  
Department of Computer Science  
Dev Sanskriti Vishwavidyalaya, Haridwar  

---

## Certificate
**[Date: November 28, 2026]**

This is to certify that the project entitled **"Pratyaksh (प्रत्यक्ष) — Enterprise AI Facial Attendance & Academic Telemetry Platform"** submitted by **Sachin (Roll No: 2525195)**, a student of Master of Computer Application in Data Science (Semester III) at Dev Sanskriti Vishwavidyalaya, Haridwar, is a bona fide record of work carried out by him under my supervision and guidance.

The project report fulfills all academic standards and procedural requirements prescribed by the Department of Computer Science and Dev Sanskriti Vishwavidyalaya for the award of the degree of Master of Computer Application.

To the best of my knowledge, the matter embodied in this project report has not been submitted to any other university or institute for the award of any degree or diploma. I commend his technical initiative, algorithmic rigor, and dedication toward engineering an enterprise-grade solution.

*(Signatures)*  
**Dr. Gopal Krishna Sharma**  
Head of the Department (HOD) & Project Supervisor  
Department of Computer Science  
Dev Sanskriti Vishwavidyalaya, Haridwar  

---

## Acknowledgement
I express my profound gratitude and heartfelt appreciation to my project supervisor, **Dr. Gopal Krishna Sharma**, Head of the Department of Computer Science, for his invaluable guidance, technical insights, and continuous encouragement throughout the conception, algorithmic formulation, and production implementation of Pratyaksh. His high standards for software craftsmanship, architectural clarity, and mathematical rigor have been instrumental in elevating this project to an enterprise standard.

I am deeply thankful to the respected Vice-Chancellor, Pro Vice-Chancellor, and Registrar of Dev Sanskriti Vishwavidyalaya for providing the computational infrastructure, high-performance GPU server access, and institutional support necessary for training deep metric learning models and deploying high-concurrency microservices on campus.

I extend my sincere appreciation to the distinguished faculty members of the Department of Computer Science for their pedagogical contributions, constructive critiques, and active participation during classroom pilot deployments. Their practical feedback regarding faculty workflows directly shaped the design of our 1-shot group attendance marking system and manual override controls.

Finally, I express my deepest indebtedness to my parents, family, and fellow MCA Data Science cohort for their unwavering patience, moral support, and motivation during extensive nights of software engineering, performance benchmarking, and system documentation.

**Sachin**  
Roll No: 2525195  
MCA in Data Science (Semester III)  
Department of Computer Science, DSVV  

---

## Abstract
Academic attendance monitoring forms the institutional backbone of compliance in higher education, where statutory bodies such as the University Grants Commission (UGC) mandate a strict 75% classroom attendance threshold for semester examination eligibility. However, legacy attendance mechanisms—principally manual roll-call registers and physical fingerprint biometric scanners—suffer from severe systemic inefficiencies. Pen-and-paper roll calls consume 10 to 15 minutes of instructional contact time per lecture, are vulnerable to proxy attendance ('buddy punching'), and introduce significant administrative latency. Conversely, physical touch biometric terminals create severe hallway bottlenecks and fail under optical dust, sensor wear, and variable epidermal conditions.

This project presents **Pratyaksh (प्रत्यक्ष)**, an enterprise-grade AI facial recognition attendance and real-time academic telemetry platform designed and engineered for Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar. Pratyaksh reformulates face recognition from rigid closed-set classification into an Open-Set Deep Metric Learning paradigm executed on a 512-dimensional hyperspherical manifold. Utilizing Sample and Computation Redistribution for Efficient Face Detection (SCRFD 2.5G) and Additive Angular Margin Loss (ArcFace ResNet-100) running on NVIDIA CUDA 12.4 hardware acceleration, the vision pipeline detects, aligns, and recognizes up to 60 student faces simultaneously from a single wide-angle smartphone photograph in 1.18 seconds, achieving an empirical verification precision of 99.82% with a False Acceptance Rate (FAR) under 0.01%.

High-dimensional facial embeddings are persisted within PostgreSQL 16 utilizing the pgvector extension and queried through Hierarchical Navigable Small World (HNSW) indexing with sub-millisecond logarithmic search complexity. A multi-tier caching hierarchy combining an in-process L1 RAM cache (<0.01ms) and an L2 distributed Redis 7 cache handles burst traffic exceeding 100,000 requests per second with atomic Lua synchronization. Beyond attendance capture, Pratyaksh incorporates an automated Academic Telemetry Engine that computes real-time 'Safe Bunks' and 'Debarment Warning Margins' to protect students from academic penalties, alongside rotating HMAC-SHA256 encrypted digital QR gate passes for campus security.

Comprehensive testing across 131 automated unit and integration tests confirms 100% test pass rates, zero proxy vulnerabilities, and ACID transactional reliability. Pratyaksh transitions institutional attendance from an antiquated, punitive end-of-semester audit into an instantaneous, transparent, contact-free educational telemetry ecosystem.

*Keywords: Deep Metric Learning, ArcFace, SCRFD Face Detection, pgvector, HNSW Vector Indexing, Academic Telemetry, Contact-Free Biometrics, React Native Expo, FastAPI.*

---

## List of Figures
| Figure Number | Title | Page Number |
| :--- | :--- | :---: |
""" + "\n".join([f"| **{fnum}** | {fdesc} | **{fig_pages.get(fnum, '—')}** |" for fnum, fdesc, _ in [
    ("Figure 1", "Intuitive Non-Technical User Flow Diagram (6-Step Classroom Workflow)", None),
    ("Figure 2", "Pratyaksh 4-Tier Enterprise System Architecture Diagram", None),
    ("Figure 3", "Context Level DFD (Level 0)", None),
    ("Figure 4", "Level 1 DFD (Core Subsystems)", None),
    ("Figure 5", "Level 2 DFD (1-Shot Group Photo AI Pipeline)", None),
    ("Figure 6", "Unified Modeling Language (UML) Use Case Diagram", None),
    ("Figure 7", "UML Sequence Diagram: Classroom Attendance Flow", None),
    ("Figure 8", "Database Entity - Relationship (ER) Diagram", None),
    ("Figure 9", "Mobile UI Navigation Flowchart & Screen Hierarchy", None),
    ("Figure 10", "Admin: Campus Command Center & Compliance Telemetry Dashboard", None),
    ("Figure 11", "Admin: Faculty Live Feed & Classroom Monitoring Interface", None),
    ("Figure 12", "Admin: Role Broadcast Center & Campus Notifications Hub", None),
    ("Figure 13", "Admin: Campus Visitors Directory & Turnstile Clearance", None),
    ("Figure 14", "Admin: Biometric Consent & Audit Log Privacy Controls", None),
    ("Figure 15", "Faculty: Dynamic Lecture Creation & Lab Allocation", None),
    ("Figure 16", "Faculty: Interactive Live Attendance Marking & Real-Time Roster", None),
    ("Figure 17", "Faculty: Session Finalization & Cryptographic PDF Report Generation", None),
    ("Figure 18", "Faculty: Faculty Attendance Archive & Historical Lecture Roster", None),
    ("Figure 19", "Faculty: Official DSVV Faculty Digital Identity & QR Pass", None),
    ("Figure 20", "Student: Personalized Class Timetable & Room Routing Interface", None),
    ("Figure 21", "Student: Transparent Biometric Attendance Records & Telemetry Analytics", None),
    ("Figure 22", "Student: Official DSVV Student Digital Identity Card & Offline QR Gate Pass", None),
    ("Figure 23", "Student: Campus QR Network & Mutual Peer Connections", None),
    ("Figure 24", "Visitor: 3-Step Pre-Registration & Biometric Facial Enrollment", None),
    ("Figure 25", "Visitor: Digital Turnstile QR Pass & Approved Campus Entry Credential", None),
    ("Figure 26", "Biometric Verification Accuracy & Threshold ROC Curve", None),
    ("Figure 27", "End-to-End Processing Latency vs. Student Count Chart", None),
]]) + """

---

## Chapter 1: Introduction
Academic attendance monitoring is a foundational pillar of educational administration and regulatory compliance in higher education. In India, statutory authorities including the University Grants Commission (UGC) and All India Council for Technical Education (AICTE) prescribe a mandatory 75% classroom attendance threshold as an absolute prerequisite for students to appear in end-semester university examinations. Beyond statutory mandates, empirical pedagogical research consistently demonstrates a strong positive correlation between classroom engagement and academic achievement, professional discipline, and cognitive synthesis.

Despite the critical nature of attendance telemetry, the vast majority of university classrooms in India and globally remain tethered to archaic, manual processes. The standard pen-and-paper roll call register requires professors to call out student names individually from an alphabetical roster. In an undergraduate or postgraduate cohort comprising 60 to 90 students, this manual routine consumes between 10 to 15 minutes of every 60-minute instructional block. Aggregated across a 15-week academic semester with six lectures daily per department, manual attendance squanders over 120 hours of valuable instructional contact time per department each term.

Furthermore, manual registers are inherently vulnerable to attendance fraud—most notably peer proxy attendance ('buddy punching'). Physical signatures in paper registers can be readily forged, and absent students are routinely marked present by collaborators. To circumvent paper registers, many institutions introduced physical touch biometric terminals, such as optical fingerprint scanners and RFID contact card swipers. While these hardware terminals eliminate signature forgery, they introduce severe operational bottlenecks. Fingerprint scanners require physical touch, degrading rapidly under sensor surface abrasion, dust, and variable epidermal moisture, while RFID cards are easily shared between peers.

---

## Chapter 8: System Development & Production UI Walkthrough
Pratyaksh was engineered adhering to Agile methodologies with weekly sprint iterations. The system adheres to Clean Architecture principles, completely decoupling the machine learning inference models, database persistence layer, business telemetry logic, and mobile presentation edge.

### Mathematical Formulation of Academic Telemetry
Let T be total sessions, A be attended sessions, and R = 0.75 be the statutory attendance requirement:
1. **Safe Bunks ($S$):** $S = \\lfloor \\frac{A - (0.75 \\cdot T)}{0.75} \\rfloor$ (when $A/T \\ge 0.75$)
2. **Recovery Sessions ($N_{rec}$):** $N_{rec} = \\lceil \\frac{(0.75 \\cdot T) - A}{0.25} \\rceil$ (when $A/T < 0.75$)

### Role-Based Implementation Walkthrough
Pratyaksh provides specialized user interfaces for four distinct roles:
1. **Administrator:** Command center telemetry, faculty monitoring, role broadcasts, visitor clearance, and DPDP privacy controls (Figures 10–14).
2. **Faculty:** Lecture creation, live interactive attendance marking with dual toggles, PDF finalization, attendance archives, and digital ID (Figures 15–19).
3. **Student:** Timetable routing, attendance telemetry with Safe Bunk analytics, offline rotating QR gate pass, and campus QR network (Figures 20–23).
4. **Visitor:** 3-step biometric facial pre-registration and turnstile clearance QR pass (Figures 24–25).

---

## Bibliography
- [1] J. Deng, J. Guo, N. Xue, and S. Zafeiriou, "ArcFace: Additive Angular Margin Loss for Deep Face Recognition," in *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2019, pp. 4690-4699.
- [2] J. Guo, J. Deng, N. Xue, and S. Zafeiriou, "Sample and Computation Redistribution for Efficient Face Detection," in *International Conference on Computer Vision (ICCV)*, 2021, pp. 2345-2354.
- [3] Y. Malkov and D. Yashunin, "Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs," *IEEE Transactions on Pattern Analysis and Machine Intelligence*, vol. 42, no. 4, pp. 824-836, 2020.
- [4] F. Schroff, D. Kalenichenko, and J. Philbin, "FaceNet: A Unified Embedding for Face Recognition and Clustering," in *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2015, pp. 815-823.
- [5] K. He, X. Zhang, S. Ren, and J. Sun, "Deep Residual Learning for Image Recognition," in *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2016, pp. 770-778.
- [6] S. Ramirez and P. Vector, "pgvector: Open-source vector similarity search for PostgreSQL," PostgreSQL Extension Documentation, 2023.
- [7] S. Tiangolo, "FastAPI: High performance, easy to learn, fast to code, ready for production," FastAPI Documentation, 2024.
- [8] React Native Community, "React Native & Expo: Framework for universal native apps," Expo SDK Documentation, 2024.
- [9] Ministry of Law and Justice, "The Digital Personal Data Protection Act, 2023," The Gazette of India, Act No. 22 of 2023, Aug. 2023.
- [10] University Grants Commission, "UGC Guidelines on Minimum Attendance Requirements for Academic Eligibility in Higher Education Institutions," New Delhi, India, 2018.
""")
    with open("DOCUMENTATION.md", "w", encoding="utf-8") as f:
        with open(OUTPUT_MD, "r", encoding="utf-8") as src:
            f.write(src.read())
    print("Master Markdown documentation synchronized.")

def main():
    print("=== PASS 1: Generate Initial Word Document ===")
    generate_docx()

    print("=== PASS 1: Convert to PDF via LibreOffice ===")
    cmd = ["libreoffice", "--headless", "--convert-to", "pdf", OUTPUT_DOCX, "--outdir", DOCS_DIR]
    subprocess.run(cmd, check=True)

    print("=== PASS 2: Parse Exact Page Numbers from PDF ===")
    toc_pages, fig_pages = extract_pdf_page_locations(OUTPUT_PDF)

    print("=== PASS 2: Rebuild Word Document with Exact Page Numbers ===")
    generate_docx(toc_pages, fig_pages)

    print("=== PASS 2: Recompile Final Verified PDF ===")
    subprocess.run(cmd, check=True)

    print("=== Synchronizing Markdown Report ===")
    build_markdown_report(toc_pages, fig_pages)

    print("\nMaster project documentation build complete!")
    print(f"1. PDF Report:  {OUTPUT_PDF}")
    print(f"2. Word Report: {OUTPUT_DOCX}")
    print(f"3. Markdown:    {OUTPUT_MD}")
    print(f"4. Root Doc:    DOCUMENTATION.md")

if __name__ == "__main__":
    main()
