import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
import os

doc = docx.Document()
sec = doc.sections[0]
sec.page_width = Inches(8.27)
sec.page_height = Inches(11.69)
sec.top_margin = Inches(1.0)
sec.bottom_margin = Inches(1.0)
sec.left_margin = Inches(1.0)
sec.right_margin = Inches(1.0)

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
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

# Test adding a 2-column showcase
tbl = doc.add_table(rows=1, cols=2)
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl.autofit = False

c_left = tbl.cell(0, 0)
c_left.width = Inches(2.7)
set_cell_margins(c_left, top=40, bottom=40, left=40, right=40)
p_img = c_left.paragraphs[0]
p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
mockup_path = 'docs/figures/screenshots/fig16_faculty_live_marking.png'
p_img.add_run().add_picture(mockup_path, width=Inches(2.5))

p_cap = c_left.add_paragraph()
p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cap.paragraph_format.space_before = Pt(4)
r_cap = p_cap.add_run("Figure 16: Faculty Interactive Live Marking")
r_cap.bold = True
r_cap.italic = True
r_cap.font.size = Pt(9)
r_cap.font.color.rgb = RGBColor(71, 85, 105)

c_right = tbl.cell(0, 1)
c_right.width = Inches(3.5)
set_cell_margins(c_right, top=60, bottom=60, left=80, right=60)
set_cell_background(c_right, "F8FAFC")

p_t = c_right.paragraphs[0]
p_t.paragraph_format.space_after = Pt(4)
r_mod = p_t.add_run("FACULTY • LECTURE MANAGEMENT\n")
r_mod.font.size = Pt(9)
r_mod.bold = True
r_mod.font.color.rgb = RGBColor(37, 99, 235)

r_main = p_t.add_run("Interactive Live Attendance Marking\n")
r_main.font.size = Pt(13)
r_main.bold = True
r_main.font.color.rgb = RGBColor(15, 23, 42)

p_b = c_right.add_paragraph()
p_b.paragraph_format.space_after = Pt(8)
r_b = p_b.add_run("● LIVE ATTENDANCE ROSTER ACTIVE")
r_b.bold = True
r_b.font.size = Pt(9.5)
r_b.font.color.rgb = RGBColor(16, 185, 129)

bullets = [
    ("1-Shot Batch Processing", "InsightFace CUDA 12.4 detects and aligns all classroom faces in 1.18s."),
    ("Dual Verification Toggles", "Instant Present (Green) and Absent (Red) manual override buttons per student."),
    ("Millisecond Telemetry", "Immediate turnout KPIs (10% Present, 9 Absent) updated in real-time."),
    ("Cryptographic Stamp", "GPS coordinate verification and instructor HMAC signature prevent proxy attendance.")
]

for b_t, b_d in bullets:
    p_item = c_right.add_paragraph()
    p_item.paragraph_format.space_before = Pt(2)
    p_item.paragraph_format.space_after = Pt(4)
    p_item.paragraph_format.line_spacing = 1.15
    r_bt = p_item.add_run(f"• {b_t}: ")
    r_bt.bold = True
    r_bt.font.size = Pt(9.5)
    r_bt.font.color.rgb = RGBColor(30, 41, 59)
    r_bd = p_item.add_run(b_d)
    r_bd.font.size = Pt(9)
    r_bd.font.color.rgb = RGBColor(71, 85, 105)

p_api = c_right.add_paragraph()
p_api.paragraph_format.space_before = Pt(8)
r_api = p_api.add_run("REST Endpoint: POST /api/attendance/group-mark\nStorage: pgvector HNSW (<180ms)")
r_api.font.name = "Consolas"
r_api.font.size = Pt(8.5)
r_api.font.color.rgb = RGBColor(15, 118, 110)

doc.save("docs/test_showcase.docx")
print("Saved docs/test_showcase.docx successfully!")
