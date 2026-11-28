#!/usr/bin/env python3
"""
generate_mca_presentation.py
Generates a comprehensive, examiner-ready PowerPoint presentation (MCA_Major_Project_Presentation.pptx)
for the MCA Major Project Final Viva & External Examiner Defense.

Candidate: Sachin (Roll No: 2525195)
Mentor: Dr. Gopal Krishna Sharma
Institution: Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar
Department: Department of Computer Science
Project: Pratyaksh (प्रत्यक्ष) — Enterprise AI Facial Attendance & Academic Telemetry Platform
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ---------------------------------------------------------
# CONSTANTS & PALETTE
# ---------------------------------------------------------
SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

# Color Palette
NAVY_DARK    = RGBColor(11, 17, 32)      # #0B1120
NAVY_HEADER  = RGBColor(15, 23, 42)      # #0F172A
SLATE_TEXT   = RGBColor(51, 65, 85)      # #334155
MUTED_TEXT   = RGBColor(100, 116, 139)   # #64748B
BG_LIGHT     = RGBColor(248, 250, 252)   # #F8FAFC
CARD_BG      = RGBColor(255, 255, 255)   # #FFFFFF
CARD_BORDER  = RGBColor(226, 232, 240)   # #E2E8F0
CARD_BG_ALT  = RGBColor(241, 245, 249)   # #F1F5F9

BLUE_PRIMARY = RGBColor(37, 99, 235)     # #2563EB
BLUE_ACCENT  = RGBColor(2, 132, 199)     # #0284C7
CYAN_ACCENT  = RGBColor(6, 182, 212)     # #06B6D4
CYAN_GLOW    = RGBColor(56, 189, 248)    # #38BDF8
EMERALD      = RGBColor(16, 185, 129)    # #10B981
AMBER        = RGBColor(217, 119, 6)     # #D97706
ROSE_ACCENT  = RGBColor(225, 29, 72)     # #E11D48
WHITE        = RGBColor(255, 255, 255)

FONT_HEADING = "Calibri"
FONT_BODY    = "Calibri"

DSVV_LOGO_PATH = "mobile-expo/assets/dsvv_official_logo.png"
PRATYAKSH_LOGO_PATH = "mobile-expo/assets/pratyaksha-logo.jpg"


# ---------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------
def create_presentation():
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    return prs

def set_slide_background(slide, color):
    bg_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, SLIDE_HEIGHT)
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = color
    bg_shape.line.fill.background()
    return bg_shape

def add_header(slide, slide_num, category, title, dark_theme=False):
    # Top decorative bar
    top_strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, Inches(0.08))
    top_strip.fill.solid()
    top_strip.fill.fore_color.rgb = CYAN_ACCENT if dark_theme else BLUE_PRIMARY
    top_strip.line.fill.background()

    # Category Pill / Breadcrumb
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(8.0), Inches(0.3))
    ctf = cat_box.text_frame
    ctf.word_wrap = True
    ctf.vertical_anchor = MSO_ANCHOR.TOP
    ctf.margin_left = ctf.margin_top = ctf.margin_right = ctf.margin_bottom = 0
    cp = ctf.paragraphs[0]
    cp.text = f"{slide_num:02d} | {category.upper()}"
    cp.alignment = PP_ALIGN.LEFT
    cp.font.name = FONT_HEADING
    cp.font.size = Pt(11)
    cp.font.bold = True
    cp.font.color.rgb = CYAN_GLOW if dark_theme else BLUE_PRIMARY

    # Main Slide Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(10.5), Inches(0.55))
    ttf = title_box.text_frame
    ttf.word_wrap = True
    ttf.vertical_anchor = MSO_ANCHOR.TOP
    ttf.margin_left = ttf.margin_top = ttf.margin_right = ttf.margin_bottom = 0
    tp = ttf.paragraphs[0]
    tp.text = title
    tp.alignment = PP_ALIGN.LEFT
    tp.font.name = FONT_HEADING
    tp.font.size = Pt(24)
    tp.font.bold = True
    tp.font.color.rgb = WHITE if dark_theme else NAVY_HEADER

    # Header Divider Line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.25), Inches(11.733), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = RGBColor(30, 41, 59) if dark_theme else CARD_BORDER
    line.line.fill.background()

    # Footer
    add_footer(slide, slide_num, dark_theme)

def add_footer(slide, slide_num, dark_theme=False):
    ft_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(10.5), Inches(0.3))
    ftf = ft_box.text_frame
    ftf.word_wrap = True
    ftf.vertical_anchor = MSO_ANCHOR.TOP
    ftf.margin_left = ftf.margin_top = ftf.margin_right = ftf.margin_bottom = 0
    p = ftf.paragraphs[0]
    p.text = "Pratyaksh (प्रत्यक्ष) — MCA Major Project Defense | Dev Sanskriti Vishwavidyalaya, Haridwar"
    p.alignment = PP_ALIGN.LEFT
    p.font.name = FONT_BODY
    p.font.size = Pt(9.5)
    p.font.color.rgb = RGBColor(148, 163, 184) if dark_theme else MUTED_TEXT

    num_box = slide.shapes.add_textbox(Inches(11.5), Inches(7.05), Inches(1.0), Inches(0.3))
    ntf = num_box.text_frame
    ntf.word_wrap = True
    ntf.vertical_anchor = MSO_ANCHOR.TOP
    ntf.margin_left = ntf.margin_top = ntf.margin_right = ntf.margin_bottom = 0
    np = ntf.paragraphs[0]
    np.text = f"{slide_num:02d} / 14"
    np.alignment = PP_ALIGN.RIGHT
    np.font.name = FONT_HEADING
    np.font.size = Pt(9.5)
    np.font.bold = True
    np.font.color.rgb = CYAN_GLOW if dark_theme else BLUE_PRIMARY

def add_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=CARD_BORDER):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    if border_color:
        card.line.color.rgb = border_color
        card.line.width = Pt(1.2)
    else:
        card.line.fill.background()
    
    tf = card.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_top = Inches(0.2)
    tf.margin_bottom = Inches(0.2)
    tf.margin_left = Inches(0.25)
    tf.margin_right = Inches(0.25)
    return card

def add_speaker_notes(slide, script, q1, a1, q2, a2):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    full_text = (
        f"--- SPOKEN SCRIPT (45-60 SECONDS) ---\n"
        f"{script}\n\n"
        f"--- EXTERNAL EXAMINER VIVA Q&A DEFENSE ---\n"
        f"Q1: {q1}\n"
        f"A1: {a1}\n\n"
        f"Q2: {q2}\n"
        f"A2: {a2}"
    )
    tf.text = full_text

def add_bullet_point(tf, bold_prefix, text, pt_size=11.5, bold_color=NAVY_HEADER, text_color=SLATE_TEXT, space_after=Pt(4), sym_color=BLUE_PRIMARY):
    p = tf.add_paragraph()
    p.alignment = PP_ALIGN.LEFT
    p.space_after = space_after
    
    # Bullet symbol
    r_sym = p.add_run()
    r_sym.text = "• "
    r_sym.font.bold = True
    r_sym.font.name = FONT_BODY
    r_sym.font.size = Pt(pt_size)
    r_sym.font.color.rgb = sym_color

    if bold_prefix:
        r_bold = p.add_run()
        r_bold.text = bold_prefix + ": "
        r_bold.font.bold = True
        r_bold.font.name = FONT_BODY
        r_bold.font.size = Pt(pt_size)
        r_bold.font.color.rgb = bold_color

    r_text = p.add_run()
    r_text.text = text
    r_text.font.bold = False
    r_text.font.name = FONT_BODY
    r_text.font.size = Pt(pt_size)
    r_text.font.color.rgb = text_color


# ---------------------------------------------------------
# SLIDE BUILDERS (14 SLIDES)
# ---------------------------------------------------------

# SLIDE 1: Title Slide (Dark Executive Theme)
def build_slide_1(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, NAVY_DARK)

    # Accent Header Strip
    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, Inches(0.12))
    strip.fill.solid()
    strip.fill.fore_color.rgb = CYAN_ACCENT
    strip.line.fill.background()

    # DSVV Logo (Top Left)
    if os.path.exists(DSVV_LOGO_PATH):
        slide.shapes.add_picture(DSVV_LOGO_PATH, Inches(0.8), Inches(0.4), height=Inches(0.95))

    # Pratyaksh Logo (Top Right)
    if os.path.exists(PRATYAKSH_LOGO_PATH):
        slide.shapes.add_picture(PRATYAKSH_LOGO_PATH, Inches(11.5), Inches(0.4), height=Inches(0.95))

    # Defense Badge
    badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.8), Inches(0.36))
    badge.fill.solid()
    badge.fill.fore_color.rgb = RGBColor(30, 41, 59)
    badge.line.color.rgb = CYAN_ACCENT
    badge.line.width = Pt(1)
    btf = badge.text_frame
    btf.vertical_anchor = MSO_ANCHOR.MIDDLE
    btf.margin_top = btf.margin_bottom = btf.margin_left = btf.margin_right = 0
    bp = btf.paragraphs[0]
    bp.alignment = PP_ALIGN.CENTER
    bp.text = "MCA MAJOR PROJECT FINAL VIVA & EXTERNAL DEFENSE"
    bp.font.name = FONT_HEADING
    bp.font.size = Pt(11)
    bp.font.bold = True
    bp.font.color.rgb = CYAN_GLOW

    # Main Project Title
    tbox = slide.shapes.add_textbox(Inches(0.8), Inches(1.95), Inches(11.7), Inches(1.1))
    ttf = tbox.text_frame
    ttf.word_wrap = True
    ttf.vertical_anchor = MSO_ANCHOR.TOP
    ttf.margin_top = ttf.margin_bottom = ttf.margin_left = ttf.margin_right = 0
    tp1 = ttf.paragraphs[0]
    tp1.alignment = PP_ALIGN.LEFT
    tp1.text = "PRATYAKSH (प्रत्यक्ष)"
    tp1.font.name = FONT_HEADING
    tp1.font.size = Pt(36)
    tp1.font.bold = True
    tp1.font.color.rgb = WHITE

    tp2 = ttf.add_paragraph()
    tp2.alignment = PP_ALIGN.LEFT
    tp2.text = "Enterprise AI Facial Attendance & Academic Telemetry Platform"
    tp2.font.name = FONT_HEADING
    tp2.font.size = Pt(20)
    tp2.font.bold = True
    tp2.font.color.rgb = CYAN_GLOW
    tp2.space_before = Pt(4)

    # Technical Subtitle / Architecture Focus Box
    tech_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(3.25), Inches(11.733), Inches(0.55))
    tech_box.fill.solid()
    tech_box.fill.fore_color.rgb = RGBColor(15, 23, 42)
    tech_box.line.color.rgb = RGBColor(51, 65, 85)
    tech_box.line.width = Pt(1)
    tbtf = tech_box.text_frame
    tbtf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tbtf.margin_left = Inches(0.2)
    tbp = tbtf.paragraphs[0]
    tbp.alignment = PP_ALIGN.LEFT
    tbp.text = "Core Innovation: GPU-Accelerated 1-Shot Group Photo Biometrics (SCRFD + ArcFace), 512D pgvector HNSW Search & Multi-Tier Campus Identity"
    tbp.font.name = FONT_BODY
    tbp.font.size = Pt(11.5)
    tbp.font.color.rgb = RGBColor(203, 213, 225)

    # Metadata Cards (Candidate Left, Mentor & Dept Right)
    # Left Card: Candidate
    c_card = add_card(slide, Inches(0.8), Inches(4.05), Inches(5.7), Inches(2.7), bg_color=RGBColor(15, 23, 42), border_color=RGBColor(51, 65, 85))
    ctf = c_card.text_frame
    
    cp1 = ctf.paragraphs[0]
    cp1.alignment = PP_ALIGN.LEFT
    cp1.text = "CANDIDATE PROFILE"
    cp1.font.name = FONT_HEADING
    cp1.font.size = Pt(12)
    cp1.font.bold = True
    cp1.font.color.rgb = CYAN_GLOW
    cp1.space_after = Pt(8)

    add_bullet_point(ctf, "Student Name", "Sachin", pt_size=12.5, bold_color=CYAN_GLOW, text_color=WHITE, sym_color=CYAN_ACCENT)
    add_bullet_point(ctf, "University Roll No", "2525195", pt_size=12.5, bold_color=CYAN_GLOW, text_color=WHITE, sym_color=CYAN_ACCENT)
    add_bullet_point(ctf, "Academic Program", "Master of Computer Applications (MCA)", pt_size=12.5, bold_color=CYAN_GLOW, text_color=WHITE, sym_color=CYAN_ACCENT)
    add_bullet_point(ctf, "Specialization", "Advanced Software Engineering & Applied AI", pt_size=12.5, bold_color=CYAN_GLOW, text_color=RGBColor(203, 213, 225), sym_color=CYAN_ACCENT)

    # Right Card: Mentor & Institution
    m_card = add_card(slide, Inches(6.833), Inches(4.05), Inches(5.7), Inches(2.7), bg_color=RGBColor(15, 23, 42), border_color=RGBColor(51, 65, 85))
    mtf = m_card.text_frame

    mp1 = mtf.paragraphs[0]
    mp1.alignment = PP_ALIGN.LEFT
    mp1.text = "ACADEMIC SUPERVISION & INSTITUTION"
    mp1.font.name = FONT_HEADING
    mp1.font.size = Pt(12)
    mp1.font.bold = True
    mp1.font.color.rgb = CYAN_GLOW
    mp1.space_after = Pt(8)

    add_bullet_point(mtf, "Project Mentor", "Dr. Gopal Krishna Sharma", pt_size=12.5, bold_color=CYAN_GLOW, text_color=WHITE, sym_color=CYAN_ACCENT)
    add_bullet_point(mtf, "Department", "Department of Computer Science", pt_size=12.5, bold_color=CYAN_GLOW, text_color=WHITE, sym_color=CYAN_ACCENT)
    add_bullet_point(mtf, "Institution", "Dev Sanskriti Vishwavidyalaya (DSVV)", pt_size=12.5, bold_color=CYAN_GLOW, text_color=WHITE, sym_color=CYAN_ACCENT)
    add_bullet_point(mtf, "Location", "Shantikunj, Haridwar, Uttarakhand, India", pt_size=12.5, bold_color=CYAN_GLOW, text_color=RGBColor(203, 213, 225), sym_color=CYAN_ACCENT)

    # Speaker Notes
    add_speaker_notes(
        slide,
        script=(
            "Respected External Examiner, Project Mentor Dr. Gopal Krishna Sharma, and faculty members. "
            "I am Sachin, Roll Number 2525195, presenting my MCA Major Project titled 'Pratyaksh: Enterprise AI Facial Attendance & Academic Telemetry Platform'. "
            "In university environments, traditional roll calls waste 10 to 15 minutes of every 50-minute lecture, while conventional fingerprint kiosks create bottleneck queues. "
            "Pratyaksh solves this by introducing 1-shot parallel multi-face detection via SCRFD, 512-dimensional ArcFace metric embeddings, and PostgreSQL pgvector cosine similarity search, "
            "verifying 50+ students from a single classroom photograph in under 1.2 seconds with zero dedicated hardware costs."
        ),
        q1="Why did you name the platform 'Pratyaksh' and what is its primary technical distinction from existing commercial biometric tools?",
        a1=(
            "'Pratyaksh' is a Sanskrit term meaning 'direct, evident, and immediately perceptible'—signifying immediate, verifiable physical presence. "
            "Unlike conventional commercial biometrics that require students to queue one-by-one in front of a fingerprint scanner or facial kiosk, "
            "Pratyaksh performs 1-shot parallel multi-face detection and vector embedding recognition directly from a single classroom photograph taken by faculty on their mobile or web device, "
            "matching 50+ students in ~1.18 seconds."
        ),
        q2="What is the architectural role of pgvector in your design?",
        a2=(
            "pgvector is a PostgreSQL extension enabling high-dimensional vector similarity search alongside standard relational tables. "
            "Instead of maintaining an external vector database like Pinecone or Milvus—which introduces distributed consensus overhead, network latency, and synchronization lag—"
            "we store the 512-dimensional normalized ArcFace embeddings directly within PostgreSQL. "
            "This allows atomic ACID transactions, relational joins with student enrollments and course sections, and sub-15ms HNSW cosine distance queries within a single unified database engine."
        )
    )

# SLIDE 2: Introduction & Background
def build_slide_2(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 2, "Introduction & Background", "The Crisis of Classroom Attendance in Higher Education")

    col_w = Inches(3.75)
    gap = Inches(0.24)
    top_pos = Inches(1.5)
    card_h = Inches(4.15)

    # Column 1: Time Loss
    c1 = add_card(slide, Inches(0.8), top_pos, col_w, card_h)
    tf1 = c1.text_frame
    p1 = tf1.paragraphs[0]
    p1.alignment = PP_ALIGN.LEFT
    p1.text = "INSTRUCTIONAL TIME LOSS"
    p1.font.name = FONT_HEADING
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = ROSE_ACCENT
    p1.space_after = Pt(8)

    add_bullet_point(tf1, "10–15 Mins Lost", "Verbal roll calls consume up to 20% of every 50-minute university lecture.")
    add_bullet_point(tf1, "Compounded Deficit", "Over 120 instructional hours lost per academic department every semester.")
    add_bullet_point(tf1, "Faculty Fatigue", "Instructors spend peak energy on manual tallying rather than active teaching.")
    add_bullet_point(tf1, "Scalability Failure", "Manual roll calls break down completely in combined cohorts of 80–120+ students.")

    # Column 2: Integrity & Friction
    c2 = add_card(slide, Inches(0.8) + col_w + gap, top_pos, col_w, card_h)
    tf2 = c2.text_frame
    p2 = tf2.paragraphs[0]
    p2.alignment = PP_ALIGN.LEFT
    p2.text = "INTEGRITY & HARDWARE FRICTION"
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = AMBER
    p2.space_after = Pt(8)

    add_bullet_point(tf2, "Pervasive Proxy Signing", "Paper sheets and RFID card swapping enable widespread fraudulent attendance.")
    add_bullet_point(tf2, "Queuing Chokepoints", "Fingerprint terminals create 5–10 minute morning bottlenecks at campus doors.")
    add_bullet_point(tf2, "Hardware Degradation", "Optical biometric sensors fail on dry skin and require costly ongoing maintenance.")
    add_bullet_point(tf2, "Post-Pandemic Aversion", "Hygiene concerns make touch-based fingerprint readers unpopular among students.")

    # Column 3: The Telemetry Paradigm
    c3 = add_card(slide, Inches(0.8) + (col_w + gap) * 2, top_pos, col_w, card_h)
    tf3 = c3.text_frame
    p3 = tf3.paragraphs[0]
    p3.alignment = PP_ALIGN.LEFT
    p3.text = "THE PRATYAKSH SOLUTION"
    p3.font.name = FONT_HEADING
    p3.font.size = Pt(13)
    p3.font.bold = True
    p3.font.color.rgb = BLUE_PRIMARY
    p3.space_after = Pt(8)

    add_bullet_point(tf3, "1-Shot Group Biometrics", "Faculty captures a single class photo; AI verifies 50+ faces in ~1.18 seconds.")
    add_bullet_point(tf3, "Sub-15ms pgvector Search", "High-dimensional 512D ArcFace embeddings matched directly in PostgreSQL.")
    add_bullet_point(tf3, "Statutory 75% Telemetry", "Real-time clearance margin calculates exact classes needed for UGC compliance.")
    add_bullet_point(tf3, "Zero Dedicated Hardware", "Runs seamlessly on faculty smartphones, tablets, and desktop browsers.")

    # Bottom Metric Strip Container (Pure background card, no internal text to prevent overlap)
    add_card(slide, Inches(0.8), Inches(5.8), Inches(11.733), Inches(1.05), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)

    # 4 metrics positioned cleanly inside strip
    metrics = [
        ("~1.18 Seconds", "1-Shot Classroom Recognition"),
        ("15 Minutes Saved", "Instructional Time Restored / Class"),
        ("75% UGC Metric", "Automated Exam Eligibility Margin"),
        ("153 Test Suites", "Automated Test Verification (100% Pass)")
    ]
    for i, (m_val, m_lbl) in enumerate(metrics):
        box = slide.shapes.add_textbox(Inches(0.95 + i * 2.92), Inches(5.92), Inches(2.8), Inches(0.8))
        btf = box.text_frame
        btf.vertical_anchor = MSO_ANCHOR.TOP
        btf.margin_top = btf.margin_bottom = btf.margin_left = btf.margin_right = 0
        p_val = btf.paragraphs[0]
        p_val.alignment = PP_ALIGN.LEFT
        p_val.text = m_val
        p_val.font.name = FONT_HEADING
        p_val.font.size = Pt(14)
        p_val.font.bold = True
        p_val.font.color.rgb = BLUE_PRIMARY
        p_lbl = btf.add_paragraph()
        p_lbl.alignment = PP_ALIGN.LEFT
        p_lbl.text = m_lbl
        p_lbl.font.name = FONT_BODY
        p_lbl.font.size = Pt(10)
        p_lbl.font.color.rgb = SLATE_TEXT

    # Speaker Notes
    add_speaker_notes(
        slide,
        script=(
            "Slide 2 establishes the academic and operational crisis of manual classroom attendance. "
            "In universities like Dev Sanskriti Vishwavidyalaya, 10 to 15 minutes of every 50-minute lecture are lost to roll calls or paper sign-in sheets. "
            "Across an entire academic department, this compounds to more than 120 instructional hours lost each semester. "
            "Furthermore, paper sheets and RFID cards invite proxy attendance, while fingerprint kiosks create bottleneck queues at classroom entrances. "
            "Pratyaksh re-engineers this paradigm: using a single mobile photograph, our deep learning pipeline verifies all 50+ students in 1.18 seconds, "
            "restoring instructional time and integrating real-time telemetry directly with the statutory 75% UGC examination eligibility threshold."
        ),
        q1="How does Pratyaksh align with statutory higher education guidelines like UGC and NAAC?",
        a1=(
            "UGC guidelines mandate a minimum 75% attendance threshold for university examination eligibility, and NAAC Criterion II demands systematic, verifiable student tracking. "
            "Pratyaksh automates this by continuously calculating real-time academic clearance margins, generating tamper-proof cryptographic audit logs, "
            "and instantly alerting students with exact counts of consecutive lectures needed to reach or maintain eligibility."
        ),
        q2="Why is group photo biometrics superior to individual kiosk scanning?",
        a2=(
            "Individual kiosk scanning merely shifts the physical bottleneck from the classroom door to a terminal in the hallway, requiring 60 students to queue sequentially (taking 5-8 minutes). "
            "A 1-shot group photo captured by faculty at the start or middle of class captures all students simultaneously in their natural seating, "
            "eliminating queues, hardware costs, and classroom disruption."
        )
    )

# SLIDE 3: Problem Statement
def build_slide_3(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 3, "Problem Statement", "Critical Bottlenecks in Campus Attendance & Governance")

    # 4 Problem Cards (2x2 Grid)
    cw = Inches(5.75)
    ch = Inches(2.55)
    gx = Inches(0.23)
    gy = Inches(0.2)
    left1 = Inches(0.8)
    left2 = left1 + cw + gx
    top1 = Inches(1.5)
    top2 = top1 + ch + gy

    problems = [
        (
            left1, top1, "1. Severe Instructional Time Attrition", ROSE_ACCENT,
            [
                ("15–20% Contact Time Lost", "Calling 60+ roll numbers manually consumes up to a quarter of each lecture session."),
                ("Cognitive Fatigue", "Instructors spend critical energy reconciling paper sheets rather than delivering curriculum."),
                ("Cohort Inefficiency", "Multi-batch lectures (80–150 students) become virtually impossible to track manually.")
            ]
        ),
        (
            left2, top1, "2. Pervasive Proxy & Identity Spoofing", AMBER,
            [
                ("Buddy Signing & Forgery", "Unsupervised paper sign-in sheets allow rampant proxy attendance without detection."),
                ("RFID & Smart Card Swapping", "Physical smart cards are easily exchanged, loaned, or duplicated among classmates."),
                ("Static Image Spoofing", "Basic single-camera recognition systems can be tricked with printed photographs.")
            ]
        ),
        (
            left1, top2, "3. Hardware Fragility & Queuing Friction", BLUE_ACCENT,
            [
                ("Terminal Bottlenecks", "Single-point fingerprint scanners force 60+ students to wait in serial queues."),
                ("Sensor Degradation", "Optical readers fail with moist, dusty, or dry fingertips, causing high reject rates."),
                ("Capital & Repair Overhead", "Commercial biometric kiosks cost $200–$500 per room plus regular maintenance.")
            ]
        ),
        (
            left2, top2, "4. Disconnected Academic Telemetry", BLUE_PRIMARY,
            [
                ("Data Silos & Delayed Entry", "Attendance logs remain trapped in paper diaries for weeks before manual ERP entry."),
                ("Detention Blindspots", "Students remain unaware of attendance shortages until final examination detention notices."),
                ("Zero Immutable Auditability", "Absence of cryptographic logs makes disputes between students and administration unresolvable.")
            ]
        )
    ]

    for l, t, title, col, bullets in problems:
        card = add_card(slide, l, t, cw, ch)
        tf = card.text_frame
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        p.text = title.upper()
        p.font.name = FONT_HEADING
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = col
        p.space_after = Pt(8)

        for b_bold, b_text in bullets:
            add_bullet_point(tf, b_bold, b_text, pt_size=11.5)

    add_speaker_notes(
        slide,
        script=(
            "Slide 3 dissects the core problem statement into four operational bottlenecks: "
            "First, severe instructional time loss—up to 20% of class time is wasted on manual roll calls. "
            "Second, identity spoofing—paper sign-in sheets and RFID cards are easily forged or exchanged between peers. "
            "Third, hardware fragility—contact fingerprint scanners cause morning bottlenecks, suffer optical degradation, and carry high maintenance costs. "
            "Fourth, disconnected telemetry—attendance data is trapped in manual ledgers, leaving students unaware of attendance shortages until examination detention notices appear. "
            "Pratyaksh was engineered specifically to solve all four bottlenecks through an integrated, zero-touch software platform."
        ),
        q1="How does your system prevent proxy attendance during group photo capture?",
        a1=(
            "Pratyaksh prevents proxy attendance through three mechanisms: First, facial recognition is non-transferable—unlike RFID cards or paper signatures, students must be physically present. "
            "Second, the system extracts high-dimensional 512D ArcFace embeddings matched against enrolled identity records with an empirical cosine similarity threshold of 0.50+. "
            "Third, the system generates timestamped, faculty-verified session logs that leave a complete, tamper-proof audit trail."
        ),
        q2="What is 'instructional time attrition' and how does Pratyaksh measure its reduction?",
        a2=(
            "Instructional time attrition refers to the proportion of scheduled lecture minutes diverted to administrative overhead rather than pedagogical delivery. "
            "In a 50-minute class with 60 students, verbal roll call takes 10 to 12 minutes—a 20-24% attrition. "
            "With Pratyaksh, capturing a group photograph takes 5 seconds, and background GPU inference takes ~1.18 seconds, reducing administrative overhead by over 95% and restoring ~10 minutes per class to academic instruction."
        )
    )

# SLIDE 4: Objectives & Project Scope
def build_slide_4(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 4, "Project Scope & Objectives", "Engineering Goals & Technical Scope Boundaries")

    cw = Inches(5.75)
    ch = Inches(5.3)
    top_pos = Inches(1.5)

    # Left Card: Core Objectives
    c1 = add_card(slide, Inches(0.8), top_pos, cw, ch)
    tf1 = c1.text_frame
    p1 = tf1.paragraphs[0]
    p1.alignment = PP_ALIGN.LEFT
    p1.text = "PRIMARY TECHNICAL OBJECTIVES"
    p1.font.name = FONT_HEADING
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = BLUE_PRIMARY
    p1.space_after = Pt(8)

    add_bullet_point(tf1, "1-Shot Multi-Face Batching", "Detect, align, and verify 50+ students simultaneously in under 1.5 seconds from a single classroom photograph.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Sub-15ms Vector Search", "Implement high-dimensional 512D vector similarity queries using PostgreSQL pgvector with HNSW indexing.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Multi-Tier Role Portals", "Deliver dedicated, responsive web and mobile interfaces for System Admin, Faculty, Student, and Campus Visitor.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "75% UGC Clearance Engine", "Provide real-time academic margin telemetry, calculating exact consecutive classes needed for exam eligibility.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Sub-2ms Telemetry Access", "Architect a two-tier caching hierarchy (L1 In-Memory + L2 Redis 7) for instantaneous dashboard and mobile queries.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Zero Hardware Overhead", "Eliminate proprietary biometric hardware by utilizing existing faculty smartphones and web browsers.", pt_size=11, space_after=Pt(3))

    # Right Card: Scope Boundaries (In-Scope vs Out-of-Scope)
    c2 = add_card(slide, Inches(6.783), top_pos, cw, ch)
    tf2 = c2.text_frame
    p2 = tf2.paragraphs[0]
    p2.alignment = PP_ALIGN.LEFT
    p2.text = "SYSTEM SCOPE BOUNDARIES"
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = NAVY_HEADER
    p2.space_after = Pt(8)

    # In-Scope Subheader
    p_in = tf2.add_paragraph()
    p_in.alignment = PP_ALIGN.LEFT
    p_in.text = "✓  IN-SCOPE CAPABILITIES (Fully Implemented)"
    p_in.font.name = FONT_HEADING
    p_in.font.size = Pt(11)
    p_in.font.bold = True
    p_in.font.color.rgb = EMERALD
    p_in.space_after = Pt(3)

    add_bullet_point(tf2, "SCRFD + ArcFace Pipeline", "GPU-accelerated face detection, landmark alignment, and 512D embedding extraction.", pt_size=11, space_after=Pt(2))
    add_bullet_point(tf2, "pgvector & Redis Architecture", "HNSW cosine search in PostgreSQL 16 plus L2 Redis caching.", pt_size=11, space_after=Pt(2))
    add_bullet_point(tf2, "4 Campus Portals", "Admin hierarchy, Faculty batch attendance, Student clearance meter, Visitor QR pass.", pt_size=11, space_after=Pt(2))
    add_bullet_point(tf2, "153 Automated Test Cases", "100% passing test coverage across unit, integration, and security suites.", pt_size=11, space_after=Pt(2))

    # Out-of-Scope Subheader
    p_out = tf2.add_paragraph()
    p_out.alignment = PP_ALIGN.LEFT
    p_out.text = "✗  OUT-OF-SCOPE BOUNDARIES (Architectural Exclusions)"
    p_out.font.name = FONT_HEADING
    p_out.font.size = Pt(11)
    p_out.font.bold = True
    p_out.font.color.rgb = ROSE_ACCENT
    p_out.space_before = Pt(6)
    p_out.space_after = Pt(3)

    add_bullet_point(tf2, "Turnstile Motor Relays", "Physical PLC relay drivers and mechanical turnstile gate hardware control.", pt_size=11, space_after=Pt(2))
    add_bullet_point(tf2, "Payroll HRMS Integration", "Faculty salary deduction and financial payroll computation.", pt_size=11, space_after=Pt(2))
    add_bullet_point(tf2, "24/7 CCTV Video Tracking", "Continuous public corridor surveillance (excluded to protect student privacy).", pt_size=11, space_after=Pt(2))

    add_speaker_notes(
        slide,
        script=(
            "Slide 4 outlines our engineering objectives and strict scope boundaries. "
            "Our primary objective was to deliver 1-shot multi-face batch recognition under 1.5 seconds for 50+ students, coupled with sub-15ms vector similarity queries using PostgreSQL pgvector. "
            "We scoped the system across four campus roles: Admin, Faculty, Student, and Visitor. "
            "To maintain high software engineering standards, we clearly established what is in-scope—including our deep learning pipeline, two-tier cache, and 153 automated tests—and what is out-of-scope, "
            "such as physical turnstile motor relays and continuous CCTV corridor tracking, keeping the platform strictly focused on privacy-first academic attendance telemetry."
        ),
        q1="Why is continuous 24/7 CCTV surveillance deliberately excluded from scope?",
        a1=(
            "Continuous CCTV surveillance raises severe data privacy and ethical concerns, demands massive video streaming bandwidth, and incurs continuous GPU compute costs. "
            "Pratyaksh was deliberately designed as a consenting, session-based attendance platform where faculty capture a purposeful photo at the start of class, "
            "ensuring strict data privacy, lower compute footprint, and transparent academic compliance."
        ),
        q2="What is your target turnaround time for 50+ faces and how was it verified?",
        a2=(
            "Our target was sub-1.5 seconds total turnaround from image upload to verified roster display. "
            "This was verified on our GPU-accelerated server (CUDA 12.4), achieving ~1.18 seconds total turnaround: 640ms for SCRFD multi-scale face detection, 480ms for batched ArcFace embedding extraction, and 11.4ms for pgvector HNSW cosine search."
        )
    )

# SLIDE 5: Literature Survey & Existing System Gap
def build_slide_5(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 5, "Literature Survey & Gap Analysis", "Comparative Benchmarking of Attendance Methodologies")

    # Native PowerPoint Table
    table_shape = slide.shapes.add_table(6, 6, Inches(0.8), Inches(1.5), Inches(11.733), Inches(4.5))
    table = table_shape.table

    # Column Widths
    table.columns[0].width = Inches(2.3)
    table.columns[1].width = Inches(1.7)
    table.columns[2].width = Inches(1.8)
    table.columns[3].width = Inches(1.8)
    table.columns[4].width = Inches(2.0)
    table.columns[5].width = Inches(2.133)

    headers = [
        "Feature / Metric",
        "Manual Register",
        "RFID Smart Card",
        "Fingerprint Kiosk",
        "Cloud Vision (AWS)",
        "Pratyaksh (Proposed)"
    ]

    for col_idx, h in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = BLUE_PRIMARY if col_idx == 5 else NAVY_HEADER
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.font.name = FONT_HEADING
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = WHITE

    rows_data = [
        ("Time for 60 Students", "12–15 Minutes", "4–6 Minutes", "5–8 Minutes", "3–5s (Net Dependent)", "~1.18s (1-Shot Photo)"),
        ("Proxy Vulnerability", "High (Buddy signing)", "High (Card lending)", "Low (Biometric)", "Medium (Photo spoof)", "Zero (Verified Biometric)"),
        ("Hardware Cost", "Nil (Paper & Pen)", "High (Cards + Readers)", "High ($300/Terminal)", "Low (Smartphones)", "Zero (BYOD Mobile/Web)"),
        ("Data Privacy & Hosting", "Low (Open sheets)", "Medium (Local DB)", "Medium (Vendor cloud)", "Low (Public Cloud egress)", "100% On-Premise / Local"),
        ("Operational Complexity", "O(N) Serial Roll-Call", "O(N) Serial Tapping", "O(N) Serial Queues", "O(N) Serial API Calls", "O(1) Parallel Batch Capture")
    ]

    for row_idx, row in enumerate(rows_data, start=1):
        for col_idx, val in enumerate(row):
            cell = table.cell(row_idx, col_idx)
            cell.text = val
            cell.fill.solid()
            # Alternate row coloring + highlight Pratyaksh column
            if col_idx == 5:
                cell.fill.fore_color.rgb = RGBColor(238, 242, 255) # Light Indigo highlight
            elif row_idx % 2 == 1:
                cell.fill.fore_color.rgb = CARD_BG
            else:
                cell.fill.fore_color.rgb = CARD_BG_ALT

            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if col_idx > 0 else PP_ALIGN.LEFT
            p.font.name = FONT_BODY
            p.font.size = Pt(11)
            if col_idx == 5:
                p.font.bold = True
                p.font.color.rgb = BLUE_PRIMARY
            elif col_idx == 0:
                p.font.bold = True
                p.font.color.rgb = NAVY_HEADER
            else:
                p.font.color.rgb = SLATE_TEXT

    # Key Takeaways Card below Table
    t_card = add_card(slide, Inches(0.8), Inches(6.15), Inches(11.733), Inches(0.75), bg_color=CARD_BG, border_color=CARD_BORDER)
    ttf = t_card.text_frame
    tp = ttf.paragraphs[0]
    tp.alignment = PP_ALIGN.LEFT
    tp.text = "RESEARCH GAP RESOLUTION"
    tp.font.name = FONT_HEADING
    tp.font.size = Pt(10)
    tp.font.bold = True
    tp.font.color.rgb = BLUE_PRIMARY

    tp_body = ttf.add_paragraph()
    tp_body.alignment = PP_ALIGN.LEFT
    tp_body.text = "Pratyaksh overcomes the serial O(N) throughput bottleneck of physical kiosks while eliminating the recurring cost and data privacy vulnerabilities of public cloud APIs through on-premise GPU-accelerated vector search."
    tp_body.font.name = FONT_BODY
    tp_body.font.size = Pt(11)
    tp_body.font.color.rgb = SLATE_TEXT

    add_speaker_notes(
        slide,
        script=(
            "Slide 5 provides a rigorous literature survey and comparative benchmarking matrix. "
            "We compared Pratyaksh against manual paper registers, RFID cards, biometric fingerprint kiosks, and commercial cloud vision services like AWS Rekognition. "
            "While manual registers and RFID cards suffer from chronic proxy vulnerabilities and fingerprint readers impose serial queuing delays of 5 to 8 minutes, "
            "commercial cloud APIs introduce serious privacy risks and recurring per-call costs. "
            "Pratyaksh shifts operational complexity from O(N) serial verification to O(1) parallel batch capture, verifying 60 students in ~1.18 seconds on local infrastructure with 100% data residency and zero dedicated hardware costs."
        ),
        q1="Why not simply utilize commercial cloud APIs like AWS Rekognition or Azure Face API?",
        a1=(
            "Commercial cloud APIs have three major drawbacks for universities: First, student data sovereignty and biometric privacy—transmitting facial images to third-party public clouds violates institutional data residency policies. "
            "Second, recurring operating expenses: paying per API call for thousands of daily attendance events is financially unsustainable. "
            "Third, cloud APIs introduce round-trip internet latency and fail during campus internet outages, whereas Pratyaksh runs 100% on-premise."
        ),
        q2="Explain the algorithmic complexity distinction: O(N) serial vs O(1) parallel batch capture.",
        a2=(
            "In traditional paper, RFID, or fingerprint systems, each student must be verified sequentially, so total time scales linearly as O(N)—taking 6 to 15 minutes for 60 students. "
            "In Pratyaksh, time is O(1) with respect to faculty interaction: a single photograph captures all N students simultaneously. "
            "While GPU inference scales mildly with face count, SCRFD and batched ArcFace inference process 50+ faces in a single matrix forward pass in ~1.18 seconds."
        )
    )

# SLIDE 6: SDLC Methodology & Requirement Analysis
def build_slide_6(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 6, "Software Engineering Process", "Agile SDLC Framework & Requirement Specification")

    cw = Inches(5.75)
    ch = Inches(5.3)
    top_pos = Inches(1.5)

    # Left Card: Agile Methodology & Justification
    c1 = add_card(slide, Inches(0.8), top_pos, cw, ch)
    tf1 = c1.text_frame
    p1 = tf1.paragraphs[0]
    p1.alignment = PP_ALIGN.LEFT
    p1.text = "AGILE ITERATIVE SDLC METHODOLOGY"
    p1.font.name = FONT_HEADING
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = BLUE_PRIMARY
    p1.space_after = Pt(8)

    add_bullet_point(tf1, "Iterative 2-Week Sprints", "Structured into rapid sprints spanning vision pipeline research, pgvector schema design, FastAPI endpoints, and Expo UI.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Continuous Automated Testing", "Employed CI/CD principles with 153 automated pytest test cases executed on every pipeline iteration.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Empirical Threshold Tuning", "Iteratively calibrated cosine similarity cutoff (0.50) using real classroom lighting test datasets.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "User-Centric Feedback Loops", "Refined role-based dashboards based on direct feedback from DSVV faculty and administrative workflows.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Risk-Driven Architecture", "Addressed GPU inference memory contention early by decoupling face detection from vector search.", pt_size=11, space_after=Pt(3))

    # Right Card: Functional & Non-Functional Requirements
    c2 = add_card(slide, Inches(6.783), top_pos, cw, ch)
    tf2 = c2.text_frame
    p2 = tf2.paragraphs[0]
    p2.alignment = PP_ALIGN.LEFT
    p2.text = "REQUIREMENTS SPECIFICATION (FRs & NFRs)"
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = NAVY_HEADER
    p2.space_after = Pt(8)

    # Functional Requirements
    p_fr = tf2.add_paragraph()
    p_fr.alignment = PP_ALIGN.LEFT
    p_fr.text = "KEY FUNCTIONAL REQUIREMENTS (ROLE-BASED)"
    p_fr.font.name = FONT_HEADING
    p_fr.font.size = Pt(11)
    p_fr.font.bold = True
    p_fr.font.color.rgb = BLUE_ACCENT
    p_fr.space_after = Pt(3)

    add_bullet_point(tf2, "Faculty Role", "1-Shot classroom photo capture, 1-click batch attendance, manual exception overrides.", pt_size=11, space_after=Pt(2))
    add_bullet_point(tf2, "Student Role", "Digital Scholar ID card, 75% exam clearance meter, class timetable, gate pass.", pt_size=11, space_after=Pt(2))
    add_bullet_point(tf2, "Admin Role", "Campus hierarchy management (Schools/Depts/Batches), biometric audit logs.", pt_size=11, space_after=Pt(2))

    # Non-Functional Requirements
    p_nfr = tf2.add_paragraph()
    p_nfr.alignment = PP_ALIGN.LEFT
    p_nfr.text = "NON-FUNCTIONAL REQUIREMENTS (NFRs)"
    p_nfr.font.name = FONT_HEADING
    p_nfr.font.size = Pt(11)
    p_nfr.font.bold = True
    p_nfr.font.color.rgb = EMERALD
    p_nfr.space_before = Pt(6)
    p_nfr.space_after = Pt(3)

    add_bullet_point(tf2, "Sub-1.5s Latency", "End-to-end 50-face batch recognition under 1.5s; sub-15ms pgvector search.", pt_size=11, space_after=Pt(2))
    add_bullet_point(tf2, "Zero-Trust Security", "JWT Bearer tokens, Argon2 password hashing, strict RBAC endpoint guards.", pt_size=11, space_after=Pt(2))
    add_bullet_point(tf2, "High Concurrency", "Nginx epoll proxy (20,480 workers) + Redis 7 caching for sub-2ms reads.", pt_size=11, space_after=Pt(2))

    add_speaker_notes(
        slide,
        script=(
            "Slide 6 details our software development life cycle and requirement specification. "
            "We adopted an Agile Iterative framework organized into two-week sprints. "
            "This allowed us to systematically build and validate each subsystem: starting with deep learning model evaluation, moving to PostgreSQL pgvector indexing, and culminating in cross-platform UI engineering. "
            "Our process was supported by a 153-test automated regression suite. "
            "Functionally, the system fulfills distinct requirements across four campus roles, while adhering to strict non-functional constraints including sub-1.5s batch inference latency, JWT authentication, and high-concurrency Nginx reverse proxying."
        ),
        q1="Why was Agile Iterative methodology chosen over the traditional Waterfall model?",
        a1=(
            "Computer vision and deep learning systems entail experimental uncertainty—such as face detection sensitivity across varying classroom lighting and camera angles. "
            "Waterfall's rigid phase gates would have prevented tuning the SCRFD confidence thresholds or transitioning to pgvector based on early benchmark findings. "
            "Agile sprints allowed us to validate model performance empirically and iterate on database indexing and frontend responsiveness concurrently."
        ),
        q2="How are Non-Functional Requirements (NFRs) like security and latency guaranteed in code?",
        a2=(
            "Security is enforced at the API gateway and application layer via FastAPI dependency injection: incoming requests validate JWT Bearer tokens with HMAC-SHA256 signatures, passwords use Argon2/PBKDF2 hashing, and endpoints enforce role-based access control (RBAC). "
            "Latency is guaranteed by offloading detection to CUDA, utilizing pgvector's HNSW graph index, and employing a two-tier cache (in-memory L1 + Redis L2) delivering sub-2ms telemetry reads."
        )
    )

# SLIDE 7: Proposed System Architecture (Visual Architecture Diagram)
def build_slide_7(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 7, "System Architecture", "Multi-Tier High-Throughput System Architecture")

    layer_w = Inches(11.733)
    layer_x = Inches(0.8)

    # 1. CLIENT TIER CONTAINER
    add_card(slide, layer_x, Inches(1.42), layer_w, Inches(1.08), bg_color=CARD_BG, border_color=BLUE_PRIMARY)
    
    # Tier 1 Title Box
    t1_box = slide.shapes.add_textbox(layer_x + Inches(0.2), Inches(1.48), Inches(11.3), Inches(0.28))
    t1_tf = t1_box.text_frame
    t1_tf.vertical_anchor = MSO_ANCHOR.TOP
    t1_tf.margin_top = t1_tf.margin_bottom = t1_tf.margin_left = t1_tf.margin_right = 0
    t1_p = t1_tf.paragraphs[0]
    t1_p.alignment = PP_ALIGN.LEFT
    t1_p.text = "TIER 1: PRESENTATION & CLIENT INTERFACES (UNIVERSAL REACT NATIVE / EXPO)"
    t1_p.font.name = FONT_HEADING
    t1_p.font.size = Pt(11)
    t1_p.font.bold = True
    t1_p.font.color.rgb = BLUE_PRIMARY

    client_portals = [
        ("Faculty Portal", "1-Shot Camera & Roster", Inches(0.95), Inches(1.82)),
        ("Student Hub", "Scholar ID & 75% Meter", Inches(3.85), Inches(1.82)),
        ("Admin Center", "Hierarchy & Biometric Audit", Inches(6.75), Inches(1.82)),
        ("Visitor Kiosk", "Registration & QR Pass", Inches(9.65), Inches(1.82))
    ]
    for p_title, p_sub, px, py in client_portals:
        p_card = add_card(slide, px, py, Inches(2.7), Inches(0.55), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
        ptf = p_card.text_frame
        ptf.margin_top = Inches(0.06)
        ptf.margin_left = Inches(0.12)
        pp = ptf.paragraphs[0]
        pp.alignment = PP_ALIGN.LEFT
        pp.text = p_title
        pp.font.name = FONT_HEADING
        pp.font.size = Pt(10.5)
        pp.font.bold = True
        pp.font.color.rgb = NAVY_HEADER
        pp_sub = ptf.add_paragraph()
        pp_sub.alignment = PP_ALIGN.LEFT
        pp_sub.text = p_sub
        pp_sub.font.name = FONT_BODY
        pp_sub.font.size = Pt(8.5)
        pp_sub.font.color.rgb = MUTED_TEXT

    # 2. INGRESS & GATEWAY TIER
    g_tier = add_card(slide, layer_x, Inches(2.6), layer_w, Inches(0.72), bg_color=RGBColor(241, 245, 249), border_color=CARD_BORDER)
    gtf = g_tier.text_frame
    p_t2 = gtf.paragraphs[0]
    p_t2.alignment = PP_ALIGN.LEFT
    p_t2.text = "TIER 2: INGRESS GATEWAY & TRAFFIC BALANCING (NGINX REVERSE PROXY)"
    p_t2.font.name = FONT_HEADING
    p_t2.font.size = Pt(11)
    p_t2.font.bold = True
    p_t2.font.color.rgb = NAVY_HEADER

    gp = gtf.add_paragraph()
    gp.alignment = PP_ALIGN.LEFT
    gp.text = "SSL/TLS Termination (HTTPS)  •  Linux epoll Event Engine (20,480 Concurrency)  •  Gzip Compression  •  Rate Limiting & DDOS Shield"
    gp.font.name = FONT_BODY
    gp.font.size = Pt(10)
    gp.font.color.rgb = SLATE_TEXT

    # 3. APPLICATION CORE TIER
    a_tier = add_card(slide, layer_x, Inches(3.42), layer_w, Inches(0.85), bg_color=CARD_BG, border_color=BLUE_ACCENT)
    atf = a_tier.text_frame
    p_t3 = atf.paragraphs[0]
    p_t3.alignment = PP_ALIGN.LEFT
    p_t3.text = "TIER 3: ASYNCHRONOUS APPLICATION CORE (FASTAPI & UVICORN ASGI SERVER)"
    p_t3.font.name = FONT_HEADING
    p_t3.font.size = Pt(11)
    p_t3.font.bold = True
    p_t3.font.color.rgb = BLUE_ACCENT

    ap = atf.add_paragraph()
    ap.alignment = PP_ALIGN.LEFT
    ap.text = "Async HTTP Endpoints  •  JWT Bearer Authentication  •  Pydantic Request Validation  •  RBAC Security Middleware  •  Asyncpg Connection Pool"
    ap.font.name = FONT_BODY
    ap.font.size = Pt(10)
    ap.font.color.rgb = SLATE_TEXT

    # 4. SPLIT LAYER: AI Vision Engine (Left) + Cache Engine (Right)
    # AI Engine
    ai_box = add_card(slide, layer_x, Inches(4.37), Inches(6.8), Inches(1.15), bg_color=RGBColor(245, 243, 255), border_color=RGBColor(196, 181, 253))
    aitf = ai_box.text_frame
    p_ai = aitf.paragraphs[0]
    p_ai.alignment = PP_ALIGN.LEFT
    p_ai.text = "TIER 4A: AI COMPUTER VISION ENGINE (CUDA 12.4 ACCELERATED)"
    p_ai.font.name = FONT_HEADING
    p_ai.font.size = Pt(11)
    p_ai.font.bold = True
    p_ai.font.color.rgb = RGBColor(109, 40, 217)

    aip = aitf.add_paragraph()
    aip.alignment = PP_ALIGN.LEFT
    aip.text = "InsightFace SCRFD 10G: Multi-Scale Face Detection & 5-Point Landmark Localization\nArcFace ResNet50: 512-Dimensional Deep Feature Metric Embeddings ($||v|| = 1$)"
    aip.font.name = FONT_BODY
    aip.font.size = Pt(9.5)
    aip.font.color.rgb = SLATE_TEXT

    # Cache Engine
    cache_box = add_card(slide, Inches(7.75), Inches(4.37), Inches(4.783), Inches(1.15), bg_color=RGBColor(236, 253, 245), border_color=RGBColor(167, 243, 208))
    ctf = cache_box.text_frame
    p_c = ctf.paragraphs[0]
    p_c.alignment = PP_ALIGN.LEFT
    p_c.text = "TIER 4B: TWO-TIER CACHING HIERARCHY"
    p_c.font.name = FONT_HEADING
    p_c.font.size = Pt(11)
    p_c.font.bold = True
    p_c.font.color.rgb = EMERALD

    cp = ctf.add_paragraph()
    cp.alignment = PP_ALIGN.LEFT
    cp.text = "L1 Process Memory: Sub-microsecond local LRU lookups\nL2 Redis 7: Shared cache, volatile sessions & sub-2ms reads"
    cp.font.name = FONT_BODY
    cp.font.size = Pt(9.5)
    cp.font.color.rgb = SLATE_TEXT

    # 5. PERSISTENCE TIER
    db_tier = add_card(slide, layer_x, Inches(5.62), layer_w, Inches(1.12), bg_color=RGBColor(238, 242, 255), border_color=BLUE_PRIMARY)
    dbtf = db_tier.text_frame
    p_t5 = dbtf.paragraphs[0]
    p_t5.alignment = PP_ALIGN.LEFT
    p_t5.text = "TIER 5: RELATIONAL & VECTOR PERSISTENCE (POSTGRESQL 16 + PGVECTOR)"
    p_t5.font.name = FONT_HEADING
    p_t5.font.size = Pt(11)
    p_t5.font.bold = True
    p_t5.font.color.rgb = BLUE_PRIMARY

    dbp = dbtf.add_paragraph()
    dbp.alignment = PP_ALIGN.LEFT
    dbp.text = "pgvector 512D HNSW Index (<=> Cosine Distance Search < 15ms)  •  Relational Campus Hierarchy (Schools, Depts, Batches)\nImmutable Biometric Audit Logs  •  Visitor Gate Passes  •  Transactional Integrity via Foreign Keys"
    dbp.font.name = FONT_BODY
    dbp.font.size = Pt(10)
    dbp.font.color.rgb = SLATE_TEXT

    add_speaker_notes(
        slide,
        script=(
            "Slide 7 illustrates the proposed multi-tier system architecture. "
            "At the top, our universal React Native Expo client delivers four specialized role portals. "
            "Traffic enters through an Nginx reverse proxy configured with Linux epoll handling up to 20,480 concurrent connections. "
            "Requests are routed to our asynchronous FastAPI ASGI application server running with asyncpg connection pooling. "
            "When faculty upload a classroom photo, the image is dispatched to our AI Computer Vision Engine running on CUDA 12.4: "
            "SCRFD performs multi-face detection, while ArcFace generates 512-dimensional metric embeddings. "
            "These embeddings are matched in PostgreSQL 16 using the pgvector extension with an HNSW graph index in under 15 milliseconds. "
            "Our two-tier caching architecture—L1 local memory plus L2 Redis 7—ensures repeated telemetry and dashboard queries respond in under 2 milliseconds."
        ),
        q1="Explain the exact sequence when a group photo is uploaded from the Faculty Portal.",
        a1=(
            "The faculty app uploads the JPEG payload to POST /api/attendance/recognize-batch via Nginx. "
            "FastAPI validates JWT authentication and passes the image buffer directly into the GPU memory via PyTorch CUDA. "
            "SCRFD detects all face bounding boxes and 5-point landmarks. "
            "ArcFace crops, aligns, and extracts normalized 512D vectors in a single batched tensor forward pass. "
            "FastAPI then issues an asynchronous pgvector cosine similarity query against the enrolled section vectors. "
            "Matched student IDs with confidence >= 0.50 are marked present, written atomically to PostgreSQL, and the session roster JSON is returned to the client in ~1.18 seconds."
        ),
        q2="Why use both an L1 In-Memory cache and an L2 Redis cache?",
        a2=(
            "The two-tier caching pattern optimizes latency and memory footprint: L1 is a local in-process dictionary cache that provides sub-microsecond lookups for ultra-hot read queries like user session checks and role permissions. "
            "L2 is Redis 7, which provides a shared, centralized cache across multiple API worker instances, holding invalidated telemetry records, rate-limiting tokens, and precomputed attendance summaries with precise TTLs."
        )
    )

# SLIDE 8: System Design & UML Diagrams
def build_slide_8(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 8, "System Design & UML", "Data Flow Pipeline & Relational-Vector Schema")

    cw = Inches(5.75)
    ch = Inches(5.3)
    top_pos = Inches(1.5)

    # Left Card: Data Flow Diagram (DFD Level 1) & Execution Pipeline
    c1 = add_card(slide, Inches(0.8), top_pos, cw, ch)
    tf1 = c1.text_frame
    p1 = tf1.paragraphs[0]
    p1.alignment = PP_ALIGN.LEFT
    p1.text = "DATA FLOW & INFERENCE PIPELINE (DFD LEVEL 1)"
    p1.font.name = FONT_HEADING
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = BLUE_PRIMARY
    p1.space_after = Pt(8)

    steps = [
        ("Step 1: 1-Shot Image Ingress", "Faculty captures classroom photo on mobile; sent via HTTPS multipart POST."),
        ("Step 2: Nginx SSL & Routing", "Nginx terminates TLS, buffers payload, and routes to FastAPI ASGI upstream."),
        ("Step 3: SCRFD Multi-Detection", "SCRFD locates all face bounding boxes and 5-point landmarks on GPU (~640ms)."),
        ("Step 4: ArcFace ResNet50", "Extracts L2-normalized 512D facial identity embeddings ($||v|| = 1$) (~480ms)."),
        ("Step 5: pgvector HNSW Query", "Calculates cosine distance `1 - (fe.embedding <=> :query_vec)` in < 15ms."),
        ("Step 6: Atomic Attendance Write", "Inserts verified records into `attendance_records` & flushes Redis cache tag."),
        ("Step 7: Real-Time Telemetry Return", "Verified roster JSON returned to faculty UI; student 75% meters update (~1.18s total).")
    ]
    for s_step, s_desc in steps:
        add_bullet_point(tf1, s_step, s_desc, pt_size=11, space_after=Pt(3))

    # Right Card: Relational-Vector Database Schema
    c2 = add_card(slide, Inches(6.783), top_pos, cw, ch)
    tf2 = c2.text_frame
    p2 = tf2.paragraphs[0]
    p2.alignment = PP_ALIGN.LEFT
    p2.text = "DATABASE SCHEMA (RELATIONAL + PGVECTOR)"
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = NAVY_HEADER
    p2.space_after = Pt(8)

    tables = [
        ("users & roles", "RBAC credentials, hashed passwords (Argon2), role identifiers."),
        ("schools / depts / batches", "Hierarchical university taxonomy (DSVV academic structure)."),
        ("courses & enrollments", "Course codes, faculty mappings, student section rosters."),
        ("face_embeddings (pgvector)", "512D float vectors with HNSW cosine distance index (`<=>`)."),
        ("attendance_records", "Session logs, student IDs, timestamps, status (PRESENT/ABSENT)."),
        ("visitor_passes", "Host approvals, validity windows, signed cryptographic QR hashes."),
        ("audit_logs", "Immutable security ledger recording all admin actions & biometric overrides.")
    ]
    for t_name, t_desc in tables:
        add_bullet_point(tf2, t_name, t_desc, pt_size=11, space_after=Pt(3))

    add_speaker_notes(
        slide,
        script=(
            "Slide 8 presents our software design through our Level-1 Data Flow pipeline and database schema. "
            "When a faculty member uploads a classroom photograph, the pipeline executes sequentially: "
            "SCRFD detects all candidate faces and landmarks, ArcFace aligns and extracts 512-dimensional normalized vectors, and pgvector performs high-speed cosine distance calculations against enrolled section vectors. "
            "The database schema cleanly bridges standard relational entities—such as university schools, departments, batches, and courses—with our high-dimensional face_embeddings table indexed using pgvector's HNSW algorithm, "
            "guaranteeing transactional consistency and sub-15ms vector queries."
        ),
        q1="What distance metric does your pgvector query use, and why?",
        a1=(
            "We use Cosine Distance, denoted by the `<=>` operator in pgvector. ArcFace embeddings are normalized onto a 512-dimensional hypersphere during inference ($||v|| = 1$). "
            "For normalized vectors, cosine distance is mathematically directly related to Euclidean distance but focuses purely on angular separation, which is optimal for facial identity discrimination regardless of scale or lighting intensity variations."
        ),
        q2="How does the schema handle referential integrity if a student record is deactivated or modified?",
        a2=(
            "The schema enforces foreign key constraints with ON DELETE CASCADE or RESTRICT depending on entity criticality. "
            "The `face_embeddings` table references `users(id)` with a cascading relationship, ensuring that if a user is purged, orphan biometric vectors are never retained. "
            "Furthermore, we use soft-deletes (`is_active = FALSE`) to preserve historical attendance integrity in `attendance_records` for statutory audit compliance."
        )
    )

# SLIDE 9: Technology Stack & Justification
def build_slide_9(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 9, "Technology Stack", "Component Selection & Engineering Justifications")

    cards_data = [
        ("React Native & Expo Web", "FRONTEND / CLIENT LAYER", BLUE_PRIMARY,
         "Universal reactive code sharing across Android, iOS, and Web browsers; eliminates separate codebases and enables zero-install access via responsive web."),
        ("FastAPI (Python 3.10+) & Uvicorn", "APPLICATION SERVER TIER", BLUE_ACCENT,
         "High-throughput asynchronous ASGI microservice framework; native Pydantic schema validation; direct, zero-overhead memory bridging with PyTorch/InsightFace CUDA."),
        ("PostgreSQL 16 + pgvector", "RELATIONAL & VECTOR STORE", NAVY_HEADER,
         "Unifies ACID relational university hierarchy with state-of-the-art 512D vector similarity search; eliminates external vector DB sync overhead."),
        ("InsightFace (SCRFD + ArcFace)", "DEEP LEARNING VISION ENGINE", RGBColor(109, 40, 217),
         "SCRFD provides superior multi-scale face localization in crowded classrooms; ArcFace's additive angular margin loss yields ultra-discriminative 512D embeddings (>99.8% LFW)."),
        ("Redis 7, Nginx & Docker", "INFRASTRUCTURE & DEVOPS", EMERALD,
         "Redis L2 caching delivers sub-2ms reads; Nginx epoll handles 20,480 concurrent connections; Docker Compose provides reproducible GPU deployment via NVIDIA Container Toolkit.")
    ]

    card_w = Inches(11.733)
    card_h = Inches(0.92)
    top_start = Inches(1.5)
    gap = Inches(0.16)

    for i, (title, category, col, just) in enumerate(cards_data):
        top_pos = top_start + i * (card_h + gap)
        c = add_card(slide, Inches(0.8), top_pos, card_w, card_h)
        tf = c.text_frame
        
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        p.text = f"{category}  •  {title}"
        p.font.name = FONT_HEADING
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col

        p_desc = tf.add_paragraph()
        p_desc.alignment = PP_ALIGN.LEFT
        r1 = p_desc.add_run()
        r1.text = "Engineering Justification: "
        r1.font.bold = True
        r1.font.name = FONT_BODY
        r1.font.size = Pt(11)
        r1.font.color.rgb = NAVY_HEADER

        r2 = p_desc.add_run()
        r2.text = just
        r2.font.bold = False
        r2.font.name = FONT_BODY
        r2.font.size = Pt(11)
        r2.font.color.rgb = SLATE_TEXT

    add_speaker_notes(
        slide,
        script=(
            "Slide 9 outlines our technology stack selection along with concrete engineering justifications for each layer. "
            "On the client tier, React Native and Expo enable a universal cross-platform codebase across mobile and web. "
            "For the backend, FastAPI delivers asynchronous ASGI execution and direct in-memory integration with PyTorch and InsightFace models. "
            "For persistence, instead of maintaining a separate vector database like Milvus or Pinecone alongside a relational DB, we selected PostgreSQL 16 with pgvector—combining ACID relational integrity with 512-dimensional vector search. "
            "Redis and Nginx guarantee high concurrency and sub-2ms telemetry access, while Docker provides reproducible containerized deployment with NVIDIA GPU acceleration."
        ),
        q1="Why choose InsightFace ArcFace over OpenCV Haar cascades or Dlib face recognition?",
        a1=(
            "OpenCV Haar cascades and Dlib rely on handcrafted HOG features or older CNNs that fail dramatically in crowded classrooms with partial occlusions, varying poses, and distant faces. "
            "InsightFace's SCRFD detector uses sample and computation redistribution to detect tiny faces down to 10x10 pixels. "
            "ArcFace applies an additive angular margin penalty directly on the hypersphere during training, creating exceptionally compact intra-class features and large inter-class margins that vastly outperform Dlib or Haar cascades."
        ),
        q2="What is the specific advantage of FastAPI over traditional Flask or Django?",
        a2=(
            "Flask and Django are traditionally synchronous WSGI frameworks that block threads during I/O operations, requiring complex Celery task setups for basic async tasks. "
            "FastAPI is built natively on ASGI (Starlette) and asyncio, allowing it to handle concurrent request streams with minimal memory footprint. "
            "Furthermore, FastAPI provides automatic OpenAPI/Swagger documentation and strict type validation via Pydantic."
        )
    )

# SLIDE 10: Core Modules & Implementation Highlights
def build_slide_10(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 10, "Core Engineering Modules", "Deep Biometric Pipeline & Vector Search Implementation")

    cw = Inches(5.75)
    ch = Inches(5.3)
    top_pos = Inches(1.5)

    # Left Card: 4 Core Modules
    c1 = add_card(slide, Inches(0.8), top_pos, cw, ch)
    tf1 = c1.text_frame
    p1 = tf1.paragraphs[0]
    p1.alignment = PP_ALIGN.LEFT
    p1.text = "CORE ARCHITECTURAL ENGINES"
    p1.font.name = FONT_HEADING
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = BLUE_PRIMARY
    p1.space_after = Pt(8)

    add_bullet_point(tf1, "Deep Biometric Pipeline", "SCRFD 10G multi-scale detector + ArcFace ResNet50 embedder running on CUDA 12.4 extracting 512D vectors.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Vector Similarity Engine", "Executes indexed cosine distance queries (`<=>`) in PostgreSQL pgvector with a calibrated >= 0.50 cutoff.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Two-Tier Cache Manager", "L1 in-process memory + L2 Redis 7 caching; invalidated automatically upon attendance commit.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Academic Telemetry Engine", "Evaluates real-time 75% UGC exam clearance margins, class shortfalls, and department section statistics.", pt_size=11, space_after=Pt(3))

    # Right Card: Pure Background Container
    add_card(slide, Inches(6.783), top_pos, cw, ch)

    # Right Card Header Box
    rh_box = slide.shapes.add_textbox(Inches(7.0), Inches(1.65), Inches(5.3), Inches(0.35))
    rhtf = rh_box.text_frame
    rhtf.vertical_anchor = MSO_ANCHOR.TOP
    rhtf.margin_top = rhtf.margin_bottom = rhtf.margin_left = rhtf.margin_right = 0
    rhp = rhtf.paragraphs[0]
    rhp.alignment = PP_ALIGN.LEFT
    rhp.text = "PRODUCTION CODE & MATHEMATICAL LOGIC"
    rhp.font.name = FONT_HEADING
    rhp.font.size = Pt(13)
    rhp.font.bold = True
    rhp.font.color.rgb = NAVY_HEADER

    # Code Box (Courier New, Left-Aligned)
    code_box = add_card(slide, Inches(7.0), Inches(2.05), Inches(5.3), Inches(2.2), bg_color=RGBColor(15, 23, 42), border_color=RGBColor(51, 65, 85))
    ctf = code_box.text_frame
    ctf.margin_top = Inches(0.12)
    ctf.margin_left = Inches(0.18)
    cp = ctf.paragraphs[0]
    cp.alignment = PP_ALIGN.LEFT
    cp.text = "-- High-Speed pgvector Cosine Match Query\n" \
              "SELECT fe.user_id, u.full_name, u.roll_number,\n" \
              "       (1 - (fe.embedding <=> :query_vec)) AS sim\n" \
              "FROM face_embeddings fe\n" \
              "JOIN users u ON u.id = fe.user_id\n" \
              "JOIN student_enrollments se ON se.student_id = u.id\n" \
              "WHERE se.course_id = :course_id\n" \
              "  AND (1 - (fe.embedding <=> :query_vec)) >= :threshold\n" \
              "ORDER BY fe.embedding <=> :query_vec ASC\n" \
              "LIMIT 1;"
    cp.font.name = "Courier New"
    cp.font.size = Pt(9.5)
    cp.font.color.rgb = CYAN_GLOW

    # Math Card Box below Code Box
    math_box = slide.shapes.add_textbox(Inches(7.0), Inches(4.35), Inches(5.3), Inches(2.3))
    mtf = math_box.text_frame
    mtf.vertical_anchor = MSO_ANCHOR.TOP
    mtf.margin_top = mtf.margin_bottom = mtf.margin_left = mtf.margin_right = 0
    
    mp1 = mtf.paragraphs[0]
    mp1.alignment = PP_ALIGN.LEFT
    mp1.text = "75% EXAMINATION CLEARANCE TELEMETRY FORMULA"
    mp1.font.name = FONT_HEADING
    mp1.font.size = Pt(11)
    mp1.font.bold = True
    mp1.font.color.rgb = BLUE_ACCENT
    mp1.space_after = Pt(4)

    add_bullet_point(mtf, "Consecutive Classes Needed", "M = max(0, ceil((0.75 * Total - Attended) / 0.25))", pt_size=11, space_after=Pt(3))
    add_bullet_point(mtf, "Safe Classes to Miss", "S = max(0, floor((Attended - 0.75 * Total) / 0.75))", pt_size=11, space_after=Pt(3))

    add_speaker_notes(
        slide,
        script=(
            "Slide 10 highlights our core software implementation. "
            "The codebase is structured into four decoupled engines: the Biometric Vision Pipeline, the Vector Similarity Engine, the Two-Tier Cache Manager, and the Academic Telemetry Engine. "
            "As shown in the SQL snippet on the right, our vector matching joins relational user and enrollment tables directly with the face_embeddings table, executing an HNSW cosine search filtered by course section and our calibrated 0.50 threshold. "
            "Additionally, we implemented exact mathematical formulas for attendance clearance: calculating precisely how many consecutive lectures a student must attend to cross the statutory 75% threshold, or conversely, how many classes they can safely miss without risking detention."
        ),
        q1="Explain the cosine distance operator `<=>` in pgvector and how similarity is derived.",
        a1=(
            "In pgvector, the `<=>` operator computes the cosine distance between two vectors, defined as $1 - \\frac{u \\cdot v}{||u||_2 ||v||_2}$. "
            "Because our ArcFace embeddings are pre-normalized to unit length ($||u|| = 1$), the cosine similarity is simply the dot product. "
            "Therefore, Cosine Similarity equals $1 - (\\text{embedding} \\Leftrightarrow \\text{query\\_vec})$. "
            "A similarity score of 1.0 represents an exact identity match, and we enforce a strict threshold of 0.50 based on empirical validation to eliminate false positives."
        ),
        q2="What happens if a student's attendance drops below 75%? How does your formula compute recovery?",
        a2=(
            "If attendance falls below 75%, where $A$ is attended classes and $T$ is total conducted classes, the formula computes the minimum future classes $X$ needed such that \\frac{A + X}{T + X} \\ge 0.75. "
            "Solving for $X$ yields $X \\ge \\frac{0.75 \\times T - A}{1 - 0.75} = \\frac{0.75 \\times T - A}{0.25}$. "
            "Taking the ceiling gives the exact integer count of consecutive lectures the scholar must attend to regain examination clearance."
        )
    )

# SLIDE 11: User Interface & Multi-Role Experience
def build_slide_11(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 11, "User Interface & Experience", "Unified Multi-Role Campus Experience (4 Portals)")

    # 4 UI Role Cards (2x2 Grid)
    cw = Inches(5.75)
    ch = Inches(2.55)
    gx = Inches(0.23)
    gy = Inches(0.2)
    left1 = Inches(0.8)
    left2 = left1 + cw + gx
    top1 = Inches(1.5)
    top2 = top1 + ch + gy

    portals = [
        (
            left1, top1, "1. Faculty Portal — 1-Shot Classroom Scanner", BLUE_PRIMARY,
            [
                ("1-Shot Camera Capture", "Instant image capture of 50+ students in crowded lecture halls."),
                ("Live Recognition Preview", "Auto-matched roster with confidence percentages and manual override toggles."),
                ("1-Click Submission", "Saves 15 minutes per lecture, committing attendance in ~1.18s.")
            ]
        ),
        (
            left2, top1, "2. Student Portal — Verified Scholar Hub", BLUE_ACCENT,
            [
                ("Verified Scholar ID Card", "Digital ID card with 1-tap copy Scholar ID chip and official DSVV watermark."),
                ("75% Examination Meter", "Predictive clearance gauge with exact class margin (consecutive needed / safe to miss)."),
                ("Daily Schedule & Gate Pass", "Interactive weekly timetable preview and 1-tap campus gate pass.")
            ]
        ),
        (
            left1, top2, "3. Admin Command Center — Institutional Telemetry", NAVY_HEADER,
            [
                ("University Hierarchy Tree", "Full institutional governance across Schools, Departments, Programs, and Batches."),
                ("Biometric Health & Telemetry", "Live GPU compute metrics, vector search latencies, and Redis cache hit ratios."),
                ("Cryptographic Audit Ledger", "Complete tamper-proof logging of identity registrations and manual overrides.")
            ]
        ),
        (
            left2, top2, "4. Visitor Management Portal — Digital Gate Pass", EMERALD,
            [
                ("Self-Service Check-In", "Streamlined mobile registration with host department selection and purpose declaration."),
                ("Host Department Alert", "Instant real-time notification to host faculty with 1-tap pass approval."),
                ("Cryptographic QR Pass", "Tamper-proof HMAC-signed digital pass for secure campus gate verification.")
            ]
        )
    ]

    for l, t, title, col, bullets in portals:
        card = add_card(slide, l, t, cw, ch)
        tf = card.text_frame
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        p.text = title.upper()
        p.font.name = FONT_HEADING
        p.font.size = Pt(12.5)
        p.font.bold = True
        p.font.color.rgb = col
        p.space_after = Pt(8)

        for b_bold, b_text in bullets:
            add_bullet_point(tf, b_bold, b_text, pt_size=11.5)

    add_speaker_notes(
        slide,
        script=(
            "Slide 11 showcases the multi-role user experience implemented in our React Native frontend. "
            "We designed specialized, intuitive interfaces for all four campus stakeholders. "
            "Faculty have a 1-shot camera scanner that captures and verifies an entire classroom in seconds with instant manual override capability. "
            "Students receive a verified digital scholar identity card and a predictive 75% examination clearance meter that shows their exact attendance margin. "
            "Administrators have an institutional command center for university hierarchy management, biometric audits, and system health. "
            "Finally, visitors benefit from a streamlined self-service check-in with digital QR gate passes."
        ),
        q1="How does the frontend ensure a consistent user experience across mobile phones and desktop web?",
        a1=(
            "We utilized React Native with Expo and responsive styling (Flexbox and NativeWind/Tailwind primitives). "
            "The components adapt dynamically: on mobile devices, the faculty scanner accesses the native camera hardware directly via Expo Camera, "
            "while on desktop browsers, it utilizes HTML5 MediaDevices / WebRTC camera streams and responsive multi-column dashboard layouts."
        ),
        q2="What security measures are implemented on the digital QR gate pass for visitors?",
        a2=(
            "The QR pass contains a cryptographically signed HMAC-SHA256 payload encoding the visitor ID, host department, issue timestamp, and expiration time. "
            "Gate security personnel scan the QR code using the Pratyaksh app, which verifies the signature against the server's secret key without exposing sensitive personal identifiable information (PII)."
        )
    )

# SLIDE 12: Testing, Validation & Performance Results
def build_slide_12(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 12, "Testing, Validation & Performance", "Empirical Benchmarking & Test Suite Verification")

    cw = Inches(5.75)
    ch = Inches(5.3)
    top_pos = Inches(1.5)

    # Left Card Container (Pure Background)
    add_card(slide, Inches(0.8), top_pos, cw, ch)

    # Left Header Box
    lh_box = slide.shapes.add_textbox(Inches(0.95), Inches(1.62), Inches(5.45), Inches(0.35))
    lhtf = lh_box.text_frame
    lhtf.vertical_anchor = MSO_ANCHOR.TOP
    lhtf.margin_top = lhtf.margin_bottom = lhtf.margin_left = lhtf.margin_right = 0
    lp = lhtf.paragraphs[0]
    lp.alignment = PP_ALIGN.LEFT
    lp.text = "AUTOMATED TEST SUITE (153 TESTS PASSING)"
    lp.font.name = FONT_HEADING
    lp.font.size = Pt(13)
    lp.font.bold = True
    lp.font.color.rgb = BLUE_PRIMARY

    # Mini Table inside Left Card
    t_shape = slide.shapes.add_table(7, 3, Inches(0.95), Inches(2.02), Inches(5.45), Inches(3.2))
    table = t_shape.table
    table.columns[0].width = Inches(2.7)
    table.columns[1].width = Inches(1.3)
    table.columns[2].width = Inches(1.45)

    headers = ["Test Module / Focus", "Test Count", "Pass Rate"]
    for c_idx, h in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY_HEADER
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER if c_idx > 0 else PP_ALIGN.LEFT
        p.font.name = FONT_HEADING
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = WHITE

    test_rows = [
        ("Face Detection & Embeddings", "18 Tests", "100% PASS"),
        ("pgvector Cosine Search", "24 Tests", "100% PASS"),
        ("Multi-Batch Section Routing", "32 Tests", "100% PASS"),
        ("JWT Auth & RBAC Security", "28 Tests", "100% PASS"),
        ("L1/L2 Redis Cache & Margin", "22 Tests", "100% PASS"),
        ("Visitor Passes & QR Crypto", "29 Tests", "100% PASS")
    ]
    for r_idx, (m, c, s) in enumerate(test_rows, start=1):
        for c_idx, val in enumerate([m, c, s]):
            cell = table.cell(r_idx, c_idx)
            cell.text = val
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG if r_idx % 2 == 1 else CARD_BG_ALT
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if c_idx > 0 else PP_ALIGN.LEFT
            p.font.name = FONT_BODY
            p.font.size = Pt(9.5)
            if c_idx == 2:
                p.font.bold = True
                p.font.color.rgb = EMERALD
            elif c_idx == 0:
                p.font.bold = True
                p.font.color.rgb = NAVY_HEADER
            else:
                p.font.color.rgb = SLATE_TEXT

    # Left Card Bottom Badge
    b_box = add_card(slide, Inches(0.95), Inches(5.42), Inches(5.45), Inches(0.9), bg_color=RGBColor(236, 253, 245), border_color=EMERALD)
    btf = b_box.text_frame
    btf.margin_top = Inches(0.12)
    btf.margin_left = Inches(0.2)
    bp = btf.paragraphs[0]
    bp.alignment = PP_ALIGN.LEFT
    bp.text = "153 / 153 AUTOMATED TESTS VERIFIED (100% PASS)"
    bp.font.name = FONT_HEADING
    bp.font.size = Pt(11)
    bp.font.bold = True
    bp.font.color.rgb = EMERALD

    bp_sub = btf.add_paragraph()
    bp_sub.alignment = PP_ALIGN.LEFT
    bp_sub.text = "Full regression suite executed across 16 test modules in 18.78 seconds with zero failures."
    bp_sub.font.name = FONT_BODY
    bp_sub.font.size = Pt(9.5)
    bp_sub.font.color.rgb = SLATE_TEXT

    # Right Card Container (Pure Background)
    add_card(slide, Inches(6.783), top_pos, cw, ch)

    # Right Header Box
    rh_box = slide.shapes.add_textbox(Inches(6.983), Inches(1.62), Inches(5.35), Inches(0.35))
    rhtf = rh_box.text_frame
    rhtf.vertical_anchor = MSO_ANCHOR.TOP
    rhtf.margin_top = rhtf.margin_bottom = rhtf.margin_left = rhtf.margin_right = 0
    rp = rhtf.paragraphs[0]
    rp.alignment = PP_ALIGN.LEFT
    rp.text = "EMPIRICAL SYSTEM PERFORMANCE"
    rp.font.name = FONT_HEADING
    rp.font.size = Pt(13)
    rp.font.bold = True
    rp.font.color.rgb = NAVY_HEADER

    # 4 Performance Metric Cards inside Right Card
    metrics_bench = [
        ("~1.18 Seconds", "1-Shot Classroom Biometric Turnaround", "50+ students detected and matched in a single image on CUDA GPU."),
        ("11.4 Milliseconds", "pgvector Cosine Search Latency", "HNSW graph search over 512D unit vectors in PostgreSQL 16."),
        ("1.2 Milliseconds", "Cached Dashboard Telemetry API", "Sub-2ms reads via L1 memory and L2 Redis 7 caching layer."),
        ("383 Students Verified", "Multi-Batch Stress Testing Scale", "15 academic sections processed concurrently without database locks.")
    ]

    for i, (m_val, m_title, m_desc) in enumerate(metrics_bench):
        card_m = add_card(slide, Inches(6.983), Inches(2.02 + i * 1.15), Inches(5.35), Inches(1.02), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
        mtf = card_m.text_frame
        mtf.margin_top = Inches(0.08)
        mtf.margin_left = Inches(0.2)
        mp = mtf.paragraphs[0]
        mp.alignment = PP_ALIGN.LEFT
        mp.text = m_val
        mp.font.name = FONT_HEADING
        mp.font.size = Pt(15)
        mp.font.bold = True
        mp.font.color.rgb = BLUE_PRIMARY

        mp_t = mtf.add_paragraph()
        mp_t.alignment = PP_ALIGN.LEFT
        mp_t.text = m_title
        mp_t.font.name = FONT_HEADING
        mp_t.font.size = Pt(10.5)
        mp_t.font.bold = True
        mp_t.font.color.rgb = NAVY_HEADER

        mp_d = mtf.add_paragraph()
        mp_d.alignment = PP_ALIGN.LEFT
        mp_d.text = m_desc
        mp_d.font.name = FONT_BODY
        mp_d.font.size = Pt(9.5)
        mp_d.font.color.rgb = SLATE_TEXT

    add_speaker_notes(
        slide,
        script=(
            "Slide 12 presents our empirical validation and test results. "
            "Software reliability is proven through our comprehensive test suite of 153 automated tests spanning 16 test modules—all passing in under 19 seconds. "
            "We rigorously validated biometric detection, pgvector cosine search, RBAC authentication, and cache invalidation. "
            "In empirical performance benchmarks on our GPU-accelerated server, the system processes a classroom photo with 50+ students in just 1.18 seconds total turnaround. "
            "Vector similarity queries execute in 11.4 milliseconds, and cached dashboard queries return in 1.2 milliseconds. "
            "We also verified scalability with 383 students across 15 sections in a single stress-test session."
        ),
        q1="What test automation framework was used and how did you mock the GPU/database in CI?",
        a1=(
            "We used pytest with pytest-asyncio for asynchronous endpoint testing. "
            "For unit tests, we utilized unittest.mock to mock the CUDA inference engine and pgvector responses, verifying edge cases like corrupted images and zero-face detection. "
            "For integration testing, tests execute against a real containerized PostgreSQL instance with pgvector and Redis, validating real SQL joins, foreign key cascades, and cache invalidations."
        ),
        q2="How did you establish the 0.50 cosine similarity threshold for face verification?",
        a2=(
            "The 0.50 threshold was empirically determined through ROC (Receiver Operating Characteristic) curve analysis. "
            "At 0.50 cosine similarity on unit-normalized ArcFace vectors, the False Acceptance Rate (FAR) is below 0.01% while the True Acceptance Rate (TAR) exceeds 99.6%. "
            "Setting the threshold higher (e.g., 0.65) caused false rejections under uneven classroom lighting, while lowering it below 0.40 increased proxy risk."
        )
    )

# SLIDE 13: Limitations & Future Scope
def build_slide_13(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_LIGHT)
    add_header(slide, 13, "Project Roadmap", "Architectural Limitations & Strategic Enhancements")

    cw = Inches(5.75)
    ch = Inches(5.3)
    top_pos = Inches(1.5)

    # Left Card: Acknowledged Limitations
    c1 = add_card(slide, Inches(0.8), top_pos, cw, ch)
    tf1 = c1.text_frame
    p1 = tf1.paragraphs[0]
    p1.alignment = PP_ALIGN.LEFT
    p1.text = "ACKNOWLEDGED TECHNICAL LIMITATIONS"
    p1.font.name = FONT_HEADING
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = ROSE_ACCENT
    p1.space_after = Pt(8)

    add_bullet_point(tf1, "Severe Classroom Illumination", "Extreme backlight (e.g., direct open sunlight behind students) can cause underexposure, lowering peripheral detection confidence.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Extreme Peripheral Angles", "Faces turned beyond 45° yaw or pitch from the camera exhibit partial feature loss, requiring minor faculty angle adjustment.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Single-GPU Queue Contention", "Under concurrent load of 20+ faculty uploading at the exact same 9:00 AM class transition, inference jobs queue on a single GPU stream.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf1, "Static Presentation Attack", "While robust against casual paper proxy, current 2D pipeline lacks depth-based passive 3D anti-spoofing against 4K tablet replay.", pt_size=11, space_after=Pt(3))

    # Right Card: Future Enhancements Roadmap
    c2 = add_card(slide, Inches(6.783), top_pos, cw, ch)
    tf2 = c2.text_frame
    p2 = tf2.paragraphs[0]
    p2.alignment = PP_ALIGN.LEFT
    p2.text = "STRATEGIC FUTURE ENHANCEMENTS"
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = BLUE_PRIMARY
    p2.space_after = Pt(8)

    add_bullet_point(tf2, "NVIDIA TensorRT INT8", "Quantize PyTorch ArcFace models to TensorRT INT8, achieving a 3.5x inference speedup and enabling low-cost Jetson edge deployment.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf2, "Distributed Celery / RabbitMQ", "Decouple API ingress from inference workers via RabbitMQ queues, enabling dynamic horizontal auto-scaling across campus GPU nodes.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf2, "Passive 3D Anti-Spoofing", "Integrate MiniFASNet / Silent-Face liveness models to detect digital screens and printed masks without requiring user interaction.", pt_size=11, space_after=Pt(3))
    add_bullet_point(tf2, "Offline P2P Edge Sync", "Implement SQLite-to-PostgreSQL offline sync for faculty taking attendance in basement lecture halls with zero Wi-Fi connectivity.", pt_size=11, space_after=Pt(3))

    add_speaker_notes(
        slide,
        script=(
            "Slide 13 provides an honest, technically grounded evaluation of our current limitations and future roadmap. "
            "Currently, extreme classroom backlighting or peripheral yaw angles beyond 45 degrees can challenge face detection, and a single GPU can experience queue contention during peak morning class transitions. "
            "In our future scope, we plan to implement NVIDIA TensorRT INT8 quantization for a 3.5x throughput gain, deploy a distributed Celery and RabbitMQ worker queue for multi-GPU scaling, "
            "and introduce passive 3D anti-spoofing via MiniFASNet to guard against high-resolution screen replay attacks."
        ),
        q1="How would TensorRT INT8 quantization affect facial recognition accuracy?",
        a1=(
            "TensorRT INT8 quantization uses calibration datasets to map 32-bit floating point weights into 8-bit integers using symmetric linear quantization. "
            "In ArcFace ResNet models, INT8 calibration typically incurs less than 0.2% degradation in verification accuracy while cutting GPU memory footprint in half and increasing matrix multiplication throughput by 3 to 4 times, making edge deployment on a Jetson Orin Nano viable."
        ),
        q2="How would the distributed Celery worker pool resolve the single-GPU bottleneck?",
        a2=(
            "By placing a message broker like RabbitMQ or Redis between FastAPI and our vision workers, API requests return an immediate HTTP 202 Accepted with a task UUID. "
            "Multiple GPU worker nodes consume tasks from the queue in parallel. Once inference completes, the worker writes the attendance record to PostgreSQL and notifies the faculty client via WebSockets, eliminating API blocking and enabling horizontal multi-GPU scaling."
        )
    )

# SLIDE 14: Conclusion & Q&A Defense (Dark Theme)
def build_slide_14(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, NAVY_DARK)

    # Top Accent Strip
    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, Inches(0.12))
    strip.fill.solid()
    strip.fill.fore_color.rgb = CYAN_ACCENT
    strip.line.fill.background()

    # Logos
    if os.path.exists(DSVV_LOGO_PATH):
        slide.shapes.add_picture(DSVV_LOGO_PATH, Inches(0.8), Inches(0.4), height=Inches(0.85))
    if os.path.exists(PRATYAKSH_LOGO_PATH):
        slide.shapes.add_picture(PRATYAKSH_LOGO_PATH, Inches(11.6), Inches(0.4), height=Inches(0.85))

    # Title & Conclusion Header
    tbox = slide.shapes.add_textbox(Inches(0.8), Inches(1.35), Inches(11.733), Inches(0.9))
    ttf = tbox.text_frame
    ttf.word_wrap = True
    ttf.vertical_anchor = MSO_ANCHOR.TOP
    ttf.margin_top = ttf.margin_bottom = ttf.margin_left = ttf.margin_right = 0
    tp1 = ttf.paragraphs[0]
    tp1.alignment = PP_ALIGN.LEFT
    tp1.text = "14 | CONCLUSION & DEFENSE"
    tp1.font.name = FONT_HEADING
    tp1.font.size = Pt(11)
    tp1.font.bold = True
    tp1.font.color.rgb = CYAN_GLOW

    tp2 = ttf.add_paragraph()
    tp2.alignment = PP_ALIGN.LEFT
    tp2.text = "Pratyaksh: Transforming Campus Academic Governance"
    tp2.font.name = FONT_HEADING
    tp2.font.size = Pt(24)
    tp2.font.bold = True
    tp2.font.color.rgb = WHITE

    # 4 Key Achievement Summary Cards (Row of 4)
    achievements = [
        ("~1.18s 1-Shot Vision", "Replaced 15-minute manual roll calls with parallel GPU face detection.", BLUE_PRIMARY),
        ("Sub-15ms pgvector", "Unified relational campus hierarchy with high-speed 512D vector search.", CYAN_ACCENT),
        ("75% UGC Telemetry", "Automated student exam eligibility calculation with exact recovery margin.", EMERALD),
        ("153 Automated Tests", "100% verified test suites demonstrating production reliability.", AMBER)
    ]
    card_w = Inches(2.78)
    gap = Inches(0.2)
    for i, (a_title, a_desc, a_col) in enumerate(achievements):
        ax = Inches(0.8) + i * (card_w + gap)
        ac = add_card(slide, ax, Inches(2.35), card_w, Inches(1.6), bg_color=RGBColor(15, 23, 42), border_color=RGBColor(51, 65, 85))
        actf = ac.text_frame
        ap = actf.paragraphs[0]
        ap.alignment = PP_ALIGN.LEFT
        ap.text = a_title
        ap.font.name = FONT_HEADING
        ap.font.size = Pt(14)
        ap.font.bold = True
        ap.font.color.rgb = a_col

        ap_sub = actf.add_paragraph()
        ap_sub.alignment = PP_ALIGN.LEFT
        ap_sub.text = a_desc
        ap_sub.font.name = FONT_BODY
        ap_sub.font.size = Pt(10)
        ap_sub.font.color.rgb = RGBColor(203, 213, 225)
        ap_sub.space_before = Pt(6)

    # Defense Callout & Q&A Banner
    qa_card = add_card(slide, Inches(0.8), Inches(4.2), Inches(11.733), Inches(2.6), bg_color=RGBColor(15, 23, 42), border_color=CYAN_ACCENT)
    qtf = qa_card.text_frame
    
    qp1 = qtf.paragraphs[0]
    qp1.alignment = PP_ALIGN.CENTER
    qp1.text = "DEFENSE COMMITTEE & EXTERNAL EXAMINER VIVA"
    qp1.font.name = FONT_HEADING
    qp1.font.size = Pt(13)
    qp1.font.bold = True
    qp1.font.color.rgb = CYAN_GLOW
    qp1.space_after = Pt(8)

    qp2 = qtf.add_paragraph()
    qp2.alignment = PP_ALIGN.CENTER
    qp2.text = "Thank You for Your Time & Evaluation"
    qp2.font.name = FONT_HEADING
    qp2.font.size = Pt(22)
    qp2.font.bold = True
    qp2.font.color.rgb = WHITE

    qp3 = qtf.add_paragraph()
    qp3.alignment = PP_ALIGN.CENTER
    qp3.text = "Candidate: Sachin  •  Roll No: 2525195  •  Master of Computer Applications (MCA)\n" \
              "Mentor: Dr. Gopal Krishna Sharma  •  Department of Computer Science  •  Dev Sanskriti Vishwavidyalaya, Haridwar"
    qp3.font.name = FONT_BODY
    qp3.font.size = Pt(12)
    qp3.font.color.rgb = RGBColor(203, 213, 225)
    qp3.space_before = Pt(8)

    qp4 = qtf.add_paragraph()
    qp4.alignment = PP_ALIGN.CENTER
    qp4.text = "The floor is now open for Technical Questions, Architectural Review & Live Demonstration."
    qp4.font.name = FONT_HEADING
    qp4.font.size = Pt(13)
    qp4.font.bold = True
    qp4.font.color.rgb = CYAN_GLOW
    qp4.space_before = Pt(10)

    add_footer(slide, 14, dark_theme=True)

    add_speaker_notes(
        slide,
        script=(
            "In conclusion, Pratyaksh demonstrates how modern computer vision, high-dimensional vector search, and scalable web architectures can converge to solve real-world operational challenges in higher education. "
            "We have eliminated instructional time loss, guaranteed data residency, and provided actionable academic telemetry for students and administrators alike—all backed by 153 passing test suites. "
            "I sincerely thank my mentor, Dr. Gopal Krishna Sharma, and the Department of Computer Science at Dev Sanskriti Vishwavidyalaya for their guidance throughout this project. "
            "I am now ready to defend the architecture and answer questions from the external examiner."
        ),
        q1="What was your biggest engineering challenge during this project and how did you solve it?",
        a1=(
            "The biggest challenge was achieving sub-1.5 second latency for 50+ faces in a single classroom image while maintaining high recognition accuracy. "
            "Initial CPU-based implementations took over 8 seconds. We resolved this by: 1) migrating face detection and embedding extraction to CUDA 12.4 with batch tensor processing, "
            "2) utilizing pgvector's HNSW indexing to replace linear O(N) cosine comparisons with logarithmic graph search, and "
            "3) implementing a two-tier cache to serve repetitive telemetry reads in 1.2ms."
        ),
        q2="If this system is deployed campus-wide at DSVV tomorrow, what is the immediate deployment plan?",
        a2=(
            "The system is already fully containerized via Docker Compose. "
            "Deployment requires a single GPU-enabled host server (such as an NVIDIA RTX 3060/4090 or A10) running the FastAPI container, PostgreSQL with pgvector, and Redis, with Nginx handling SSL. "
            "Faculty and students simply access the web portal or mobile PWA via campus Wi-Fi without installing specialized hardware, enabling immediate, zero-downtime campus rollout."
        )
    )


# ---------------------------------------------------------
# MAIN EXECUTION
# ---------------------------------------------------------
def main():
    print("=========================================================")
    print("Generating MCA Major Project Presentation: Pratyaksh")
    print("Candidate: Sachin | Roll: 2525195 | Mentor: Dr. Gopal Krishna Sharma")
    print("Institution: Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar")
    print("=========================================================")

    prs = create_presentation()

    print("Building Slide 1: Title Slide (Dark Theme)...")
    build_slide_1(prs)

    print("Building Slide 2: Introduction & Background...")
    build_slide_2(prs)

    print("Building Slide 3: Problem Statement...")
    build_slide_3(prs)

    print("Building Slide 4: Objectives & Scope...")
    build_slide_4(prs)

    print("Building Slide 5: Literature Survey & Gap Analysis...")
    build_slide_5(prs)

    print("Building Slide 6: SDLC Methodology & Requirements...")
    build_slide_6(prs)

    print("Building Slide 7: System Architecture (Visual Flow)...")
    build_slide_7(prs)

    print("Building Slide 8: System Design & UML Schemas...")
    build_slide_8(prs)

    print("Building Slide 9: Technology Stack & Justifications...")
    build_slide_9(prs)

    print("Building Slide 10: Core Modules & Implementation...")
    build_slide_10(prs)

    print("Building Slide 11: User Interface & 4 Campus Portals...")
    build_slide_11(prs)

    print("Building Slide 12: Testing, Validation & Performance...")
    build_slide_12(prs)

    print("Building Slide 13: Limitations & Future Scope...")
    build_slide_13(prs)

    print("Building Slide 14: Conclusion & Viva Q&A Defense...")
    build_slide_14(prs)

    output_path = "MCA_Major_Project_Presentation.pptx"
    prs.save(output_path)
    print("---------------------------------------------------------")
    print(f"SUCCESS: Presentation saved to: {output_path}")
    print(f"Total Slides: {len(prs.slides)}")
    print("Widescreen 16:9 layout (13.333 x 7.5 inches)")
    print("Speaker Notes generated for all 14 slides.")
    print("=========================================================")

if __name__ == "__main__":
    main()
