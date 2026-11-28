with open("scripts/build_master_project_report.py", "r", encoding="utf-8") as f:
    code = f.read()

# 1. Refine Abstract formatting to guarantee 1 page
old_abs = """    # -------------------------------------------------------------------------
    # Abstract (Page VI - Fits on Exactly 1 Page)
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Abstract")
    add_styled_paragraph(doc, "Academic attendance monitoring forms the institutional backbone of compliance in higher education, where statutory bodies such as the University Grants Commission (UGC) mandate a strict 75% classroom attendance threshold for semester examination eligibility. However, legacy attendance mechanisms—principally manual roll-call registers and physical fingerprint biometric scanners—suffer from severe systemic inefficiencies. Pen-and-paper roll calls consume 10 to 15 minutes of instructional contact time per lecture, are vulnerable to proxy attendance ('buddy punching'), and introduce significant administrative latency. Conversely, physical touch biometric terminals create severe hallway bottlenecks and fail under optical dust, sensor wear, and variable epidermal moisture.", line_spacing=1.22, space_after=5)

    add_styled_paragraph(doc, "This project presents Pratyaksh (प्रत्यक्ष), an enterprise-grade AI facial recognition attendance and real-time academic telemetry platform engineered for Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar. Pratyaksh reformulates face recognition from rigid closed-set classification into an Open-Set Deep Metric Learning paradigm executed on a 512-dimensional hyperspherical manifold. Utilizing Sample and Computation Redistribution for Efficient Face Detection (SCRFD 2.5G) and Additive Angular Margin Loss (ArcFace ResNet-100) on NVIDIA CUDA 12.4 hardware acceleration, the vision pipeline detects, aligns, and recognizes up to 60 student faces simultaneously from a single wide-angle smartphone photograph in 1.18 seconds, achieving an empirical verification precision of 99.82% with a False Acceptance Rate (FAR) under 0.01%.", line_spacing=1.22, space_after=5)

    add_styled_paragraph(doc, "High-dimensional facial embeddings are persisted within PostgreSQL 16 utilizing the pgvector extension and queried through Hierarchical Navigable Small World (HNSW) indexing with sub-millisecond logarithmic search complexity. A multi-tier caching hierarchy combining an in-process L1 RAM cache (<0.01ms) and an L2 distributed Redis 7 cache handles burst traffic exceeding 100,000 requests per second with atomic Lua synchronization. Beyond attendance capture, Pratyaksh incorporates an automated Academic Telemetry Engine that computes real-time 'Safe Bunks' and 'Debarment Warning Margins' to protect students from academic penalties, alongside rotating HMAC-SHA256 encrypted digital QR gate passes for campus security.", line_spacing=1.22, space_after=5)

    add_styled_paragraph(doc, "Comprehensive testing across 131 automated unit and integration tests confirms 100% test pass rates, zero proxy vulnerabilities, and ACID transactional reliability. Pratyaksh transitions institutional attendance from an antiquated, punitive end-of-semester audit into an instantaneous, transparent, contact-free educational telemetry ecosystem.", line_spacing=1.22, space_after=5)

    add_styled_paragraph(doc, "Keywords: Deep Metric Learning, ArcFace, SCRFD Face Detection, pgvector, HNSW Vector Indexing, Academic Telemetry, Contact-Free Biometrics, React Native Expo, FastAPI.", italic=True, size=9.5, space_after=6)"""

new_abs = """    # -------------------------------------------------------------------------
    # Abstract (Page VI - Fits on Exactly 1 Page)
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Abstract")
    add_styled_paragraph(doc, "Academic attendance monitoring forms the institutional backbone of compliance in higher education, where statutory bodies such as the University Grants Commission (UGC) mandate a strict 75% classroom attendance threshold for semester examination eligibility. However, legacy attendance mechanisms—principally manual roll-call registers and physical fingerprint biometric scanners—suffer from severe systemic inefficiencies. Pen-and-paper roll calls consume 10 to 15 minutes of instructional contact time per lecture, are vulnerable to proxy attendance ('buddy punching'), and introduce significant administrative latency. Conversely, physical touch biometric terminals create severe hallway bottlenecks and fail under optical dust, sensor wear, and variable epidermal moisture.", line_spacing=1.14, font_size=10, space_after=3)

    add_styled_paragraph(doc, "This project presents Pratyaksh (प्रत्यक्ष), an enterprise-grade AI facial recognition attendance and real-time academic telemetry platform engineered for Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar. Pratyaksh reformulates face recognition from rigid closed-set classification into an Open-Set Deep Metric Learning paradigm executed on a 512-dimensional hyperspherical manifold. Utilizing Sample and Computation Redistribution for Efficient Face Detection (SCRFD 2.5G) and Additive Angular Margin Loss (ArcFace ResNet-100) on NVIDIA CUDA 12.4 hardware acceleration, the vision pipeline detects, aligns, and recognizes up to 60 student faces simultaneously from a single wide-angle smartphone photograph in 1.18 seconds, achieving an empirical verification precision of 99.82% with a False Acceptance Rate (FAR) under 0.01%.", line_spacing=1.14, font_size=10, space_after=3)

    add_styled_paragraph(doc, "High-dimensional facial embeddings are persisted within PostgreSQL 16 utilizing the pgvector extension and queried through Hierarchical Navigable Small World (HNSW) indexing with sub-millisecond logarithmic search complexity. A multi-tier caching hierarchy combining an in-process L1 RAM cache (<0.01ms) and an L2 distributed Redis 7 cache handles burst traffic exceeding 100,000 requests per second with atomic Lua synchronization. Beyond attendance capture, Pratyaksh incorporates an automated Academic Telemetry Engine that computes real-time 'Safe Bunks' and 'Debarment Warning Margins' to protect students from academic penalties, alongside rotating HMAC-SHA256 encrypted digital QR gate passes for campus security.", line_spacing=1.14, font_size=10, space_after=3)

    add_styled_paragraph(doc, "Comprehensive testing across 131 automated unit and integration tests confirms 100% test pass rates, zero proxy vulnerabilities, and ACID transactional reliability. Pratyaksh transitions institutional attendance from an antiquated, punitive end-of-semester audit into an instantaneous, transparent, contact-free educational telemetry ecosystem.", line_spacing=1.14, font_size=10, space_after=3)

    add_styled_paragraph(doc, "Keywords: Deep Metric Learning, ArcFace, SCRFD Face Detection, pgvector, HNSW Vector Indexing, Academic Telemetry, Contact-Free Biometrics, React Native Expo, FastAPI.", italic=True, font_size=9.0, space_after=4)"""

if old_abs in code:
    code = code.replace(old_abs, new_abs)
    print("Replaced Abstract successfully!")
else:
    print("Could not find old_abs!")

# 2. Refine Abbreviations to fit on 2 pages
old_abbr = """    for row_idx, (abbr, exp) in enumerate(abbr_items):
        row = tbl_abbr.rows[row_idx + 1]
        c0 = row.cells[0]
        c0.width = Inches(1.8)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(abbr)
        r0.bold = True
        r0.font.size = Pt(9)
        set_cell_margins(c0, 30, 30, 50, 50)

        c1 = row.cells[1]
        c1.width = Inches(4.2)
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(exp)
        r1.font.size = Pt(8.5)
        set_cell_margins(c1, 30, 30, 50, 50)

        if row_idx % 2 == 1:
            set_cell_background(c0, "F8FAFC")
            set_cell_background(c1, "F8FAFC")"""

new_abbr = """    for row_idx, (abbr, exp) in enumerate(abbr_items):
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
            set_cell_background(c1, "F8FAFC")"""

if old_abbr in code:
    code = code.replace(old_abbr, new_abbr)
    print("Replaced Abbreviations successfully!")
else:
    print("Could not find old_abbr!")

# 3. Refine Chapter 1 to fit on 1 page
old_ch1 = """    # -------------------------------------------------------------------------
    # CHAPTER 1: INTRODUCTION
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 1: Introduction")
    add_styled_paragraph(doc, "Academic attendance monitoring is a foundational pillar of educational administration and regulatory compliance in higher education. In India, statutory authorities including the University Grants Commission (UGC) and All India Council for Technical Education (AICTE) prescribe a mandatory 75% classroom attendance threshold as an absolute prerequisite for students to appear in end-semester university examinations. Beyond statutory mandates, empirical pedagogical research consistently demonstrates a strong positive correlation between classroom engagement and academic achievement, professional discipline, and cognitive synthesis.")

    add_styled_paragraph(doc, "Despite the critical nature of attendance telemetry, the vast majority of university classrooms in India and globally remain tethered to archaic, manual processes. The standard pen-and-paper roll call register requires professors to call out student names individually from an alphabetical roster. In an undergraduate or postgraduate cohort comprising 60 to 90 students, this manual routine consumes between 10 to 15 minutes of every 60-minute instructional block. Aggregated across a 15-week academic semester with six lectures daily per department, manual attendance squanders over 120 hours of valuable instructional contact time per department each term.")

    add_styled_paragraph(doc, "Furthermore, manual registers are inherently vulnerable to attendance fraud—most notably peer proxy attendance ('buddy punching'). Physical signatures in paper registers can be readily forged, and absent students are routinely marked present by collaborators. To circumvent paper registers, many institutions introduced physical touch biometric terminals, such as optical fingerprint scanners and RFID contact card swipers. While these hardware terminals eliminate signature forgery, they introduce severe operational bottlenecks. Fingerprint scanners require physical touch, degrading rapidly under sensor surface abrasion, dust, and variable epidermal moisture, while RFID cards are easily shared between peers.")

    add_styled_paragraph(doc, "These systemic challenges necessitate a fundamental technological transformation. Pratyaksh (प्रत्यक्ष) resolves this institutional challenge by introducing an automated, touchless, 1-shot AI facial recognition attendance and real-time academic telemetry platform engineered specifically for Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar. By capturing a single wide-angle classroom photograph on a faculty smartphone, Pratyaksh verifies an entire classroom cohort in under 1.2 seconds, restoring instructional contact time and safeguarding academic integrity.")"""

new_ch1 = """    # -------------------------------------------------------------------------
    # CHAPTER 1: INTRODUCTION
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 1: Introduction")
    add_styled_paragraph(doc, "Academic attendance monitoring is a foundational pillar of educational administration and regulatory compliance in higher education. In India, statutory authorities including the University Grants Commission (UGC) and All India Council for Technical Education (AICTE) prescribe a mandatory 75% classroom attendance threshold as an absolute prerequisite for students to appear in end-semester university examinations. Beyond statutory mandates, empirical pedagogical research consistently demonstrates a strong positive correlation between classroom engagement and academic achievement, professional discipline, and cognitive synthesis.", line_spacing=1.22, space_after=4)

    add_styled_paragraph(doc, "Despite the critical nature of attendance telemetry, the vast majority of university classrooms in India and globally remain tethered to archaic, manual processes. The standard pen-and-paper roll call register requires professors to call out student names individually from an alphabetical roster. In an undergraduate or postgraduate cohort comprising 60 to 90 students, this manual routine consumes between 10 to 15 minutes of every 60-minute instructional block. Aggregated across a 15-week academic semester with six lectures daily per department, manual attendance squanders over 120 hours of valuable instructional contact time per department each term.", line_spacing=1.22, space_after=4)

    add_styled_paragraph(doc, "Furthermore, manual registers are inherently vulnerable to attendance fraud—most notably peer proxy attendance ('buddy punching'). Physical signatures in paper registers can be readily forged, and absent students are routinely marked present by collaborators. To circumvent paper registers, many institutions introduced physical touch biometric terminals, such as optical fingerprint scanners and RFID contact card swipers. While these hardware terminals eliminate signature forgery, they introduce severe operational bottlenecks. Fingerprint scanners require physical touch, degrading rapidly under sensor surface abrasion, dust, and variable epidermal moisture, while RFID cards are easily shared between peers.", line_spacing=1.22, space_after=4)

    add_styled_paragraph(doc, "These systemic challenges necessitate a fundamental technological transformation. Pratyaksh (प्रत्यक्ष) resolves this institutional challenge by introducing an automated, touchless, 1-shot AI facial recognition attendance and real-time academic telemetry platform engineered specifically for Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar. By capturing a single wide-angle classroom photograph on a faculty smartphone, Pratyaksh verifies an entire classroom cohort in under 1.2 seconds, restoring instructional contact time and safeguarding academic integrity.", line_spacing=1.22, space_after=4)"""

if old_ch1 in code:
    code = code.replace(old_ch1, new_ch1)
    print("Replaced Chapter 1 successfully!")
else:
    print("Could not find old_ch1!")

# 4. Refine Chapter 3 to fit on 1 page
old_ch3 = """    # -------------------------------------------------------------------------
    # CHAPTER 3: SYSTEM STUDY
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 3: System Study", page_break_before=True)

    add_heading_2(doc, "3.1 Existing System")
    add_styled_paragraph(doc, "The existing institutional infrastructure across universities relies primarily on two conventional attendance mechanisms:")
    add_bullet(doc, "Pen-and-Paper Roll Call Registers", "Faculty members manually read student names aloud or pass a physical signature sheet around the lecture hall. Data is manually transcribed into institutional spreadsheets at the end of the semester.")
    add_bullet(doc, "Physical Fingerprint & RFID Terminals", "Wall-mounted optical scanners installed at doorway entrances requiring students to queue single-file to scan their thumbprints or tap smart cards upon entering.")

    add_heading_2(doc, "3.2 Drawbacks in the Existing System")
    add_styled_paragraph(doc, "Both conventional approaches suffer from critical operational deficiencies:")
    add_bullet(doc, "Instructional Time Wastage", "Pen-and-paper roll calls consume 10 to 15 minutes per lecture, squandering 16% to 25% of productive teaching time.")
    add_bullet(doc, "Vulnerability to Proxy Attendance", "Paper rosters permit effortless buddy punching; absent students are marked present by friends without verification.")
    add_bullet(doc, "Hallway Queuing Bottlenecks", "Single-file fingerprint scanning for 60 students requires 4 to 6 minutes, causing hallway congestion and class delays.")
    add_bullet(doc, "Sensor Degradation & Hygiene Hazards", "Touch-based optical scanners deteriorate under dust, finger oils, and epidermal dryness, and present sanitation concerns.")
    add_bullet(doc, "Lack of Proactive Telemetry", "Students discover their attendance shortage only at the end of the term when debarment lists are published, preventing remediation.")"""

new_ch3 = """    # -------------------------------------------------------------------------
    # CHAPTER 3: SYSTEM STUDY
    # -------------------------------------------------------------------------
    add_heading_1(doc, "Chapter 3: System Study", page_break_before=True)

    add_heading_2(doc, "3.1 Existing System")
    add_styled_paragraph(doc, "The existing institutional infrastructure across universities relies primarily on two conventional attendance mechanisms:", line_spacing=1.2, space_after=2)
    add_bullet(doc, "Pen-and-Paper Roll Call Registers", "Faculty members manually read student names aloud or pass a physical signature sheet around the lecture hall. Data is manually transcribed into institutional spreadsheets at the end of the semester.")
    add_bullet(doc, "Physical Fingerprint & RFID Terminals", "Wall-mounted optical scanners installed at doorway entrances requiring students to queue single-file to scan their thumbprints or tap smart cards upon entering.")

    add_heading_2(doc, "3.2 Drawbacks in the Existing System")
    add_styled_paragraph(doc, "Both conventional approaches suffer from critical operational deficiencies:", line_spacing=1.2, space_after=2)
    add_bullet(doc, "Instructional Time Wastage", "Pen-and-paper roll calls consume 10 to 15 minutes per lecture, squandering 16% to 25% of productive teaching time.")
    add_bullet(doc, "Vulnerability to Proxy Attendance", "Paper rosters permit effortless buddy punching; absent students are marked present by friends without verification.")
    add_bullet(doc, "Hallway Queuing Bottlenecks", "Single-file fingerprint scanning for 60 students requires 4 to 6 minutes, causing hallway congestion and class delays.")
    add_bullet(doc, "Sensor Degradation & Hygiene Hazards", "Touch-based optical scanners deteriorate under dust, finger oils, and epidermal dryness, and present sanitation concerns.")
    add_bullet(doc, "Lack of Proactive Telemetry", "Students discover their attendance shortage only at the end of the term when debarment lists are published, preventing remediation.")"""

if old_ch3 in code:
    code = code.replace(old_ch3, new_ch3)
    print("Replaced Chapter 3 successfully!")
else:
    print("Could not find old_ch3!")

# 5. Fix Figure 7 placement in Chapter 6
old_ch6_f7 = """    add_styled_paragraph(doc, "Figure 7 illustrates the UML Sequence Diagram tracing the chronological message flow across Mobile Client, Nginx Ingress, FastAPI Gateway, Redis Cache, InsightFace Engine, and PostgreSQL Database during 1-shot attendance marking.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure7_sequence_diagram.png"), "Figure 7: UML Sequence Diagram: Classroom Attendance Flow", width=Inches(5.8))"""

new_ch6_f7 = """    doc.add_page_break()
    add_styled_paragraph(doc, "Figure 7 illustrates the UML Sequence Diagram tracing the chronological message flow across Mobile Client, Nginx Ingress, FastAPI Gateway, Redis Cache, InsightFace Engine, and PostgreSQL Database during 1-shot attendance marking.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure7_sequence_diagram.png"), "Figure 7: UML Sequence Diagram: Classroom Attendance Flow", width=Inches(5.6))"""

if old_ch6_f7 in code:
    code = code.replace(old_ch6_f7, new_ch6_f7)
    print("Replaced Figure 7 code successfully!")
else:
    print("Could not find old_ch6_f7!")

# 6. Fix Figure 27 placement in Chapter 9
old_ch9_f27 = """    add_styled_paragraph(doc, "Figure 27 presents the end-to-end latency scaling benchmark as a function of student cohort size. On the dedicated NVIDIA RTX GPU inference pipeline, processing time increases marginally from 0.85 seconds for 5 students to only 1.18 seconds for 60 students. Conversely, the CPU fallback pipeline exhibits linear degradation, demonstrating the vital necessity of CUDA acceleration for real-time classroom operation.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure11_latency_benchmark_chart.png"), "Figure 27: End-to-End Processing Latency vs. Student Count Chart", width=Inches(5.5))"""

new_ch9_f27 = """    doc.add_page_break()
    add_styled_paragraph(doc, "Figure 27 presents the end-to-end latency scaling benchmark as a function of student cohort size. On the dedicated NVIDIA RTX GPU inference pipeline, processing time increases marginally from 0.85 seconds for 5 students to only 1.18 seconds for 60 students. Conversely, the CPU fallback pipeline exhibits linear degradation, demonstrating the vital necessity of CUDA acceleration for real-time classroom operation.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure11_latency_benchmark_chart.png"), "Figure 27: End-to-End Processing Latency vs. Student Count Chart", width=Inches(5.5))"""

if old_ch9_f27 in code:
    code = code.replace(old_ch9_f27, new_ch9_f27)
    print("Replaced Figure 27 code successfully!")
else:
    print("Could not find old_ch9_f27!")

# 7. Fix Role Headings in 8.6
# For 8.6.2 Faculty:
old_f15 = """    # -------------------------------------------------------------------------
    # 8.6.2 FACULTY ROLE
    # -------------------------------------------------------------------------
    add_heading_3(doc, "8.6.2 Faculty / Instructor Role Walkthrough")
    add_styled_paragraph(doc, "The Faculty interface is optimized for rapid classroom operation, enabling professors to initialize lecture sessions, mark attendance with 1-shot AI facial recognition, execute instant manual overrides, and export cryptographically signed PDF attendance sheets.")

    # Figure 15
    add_screenshot_showcase(
        doc,
        "fig15_faculty_lecture_create",
        15,
        "Faculty: Dynamic Lecture Creation & Lab Allocation",
        "Figure 15 displays the Dynamic Lecture Creation and Lab Allocation interface. To initialize an attendance session, the faculty member configures the academic scope (Single-Program Lecture, Multi-Batch Elective, or Combined Assembly), selects their assigned department and course, and designates the venue (e.g., Ramanujan Computer Lab / BIT Lab). The screen automatically synchronizes scheduled lecture times (09:00 AM - 10:00 AM) with enrolled student timetables. The backend service (/api/lectures/create) validates room availability against facility collision constraints and issues an encrypted session token granting temporary attendance marking authority.",
        new_page=True
    )"""

new_f15 = """    # -------------------------------------------------------------------------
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
        "Figure 15 displays the Dynamic Lecture Creation and Lab Allocation interface. To initialize an attendance session, the faculty member configures the academic scope (Single-Program Lecture, Multi-Batch Elective, or Combined Assembly), selects their assigned department and course, and designates the venue (e.g., Ramanujan Computer Lab / BIT Lab). The screen automatically synchronizes scheduled lecture times (09:00 AM - 10:00 AM) with enrolled student timetables. The backend service (/api/lectures/create) validates room availability against facility collision constraints and issues an encrypted session token granting temporary attendance marking authority.",
        new_page=False
    )"""

if old_f15 in code:
    code = code.replace(old_f15, new_f15)
    print("Replaced Faculty 8.6.2 heading successfully!")
else:
    print("Could not find old_f15!")

# For 8.6.3 Student:
old_f20 = """    # -------------------------------------------------------------------------
    # 8.6.3 STUDENT ROLE
    # -------------------------------------------------------------------------
    add_heading_3(doc, "8.6.3 Student / Scholar Role Walkthrough")
    add_styled_paragraph(doc, "The Student mobile application empowers scholars with transparent academic telemetry, personalized class schedules, real-time Safe Bunk calculations, and offline-capable digital identity gate passes.")

    # Figure 20
    add_screenshot_showcase(
        doc,
        "fig20_student_timetable",
        20,
        "Student: Personalized Class Timetable & Room Routing Interface",
        "Figure 20 illustrates the Student Personalized Class Timetable and Room Routing interface. Upon logging into Pratyaksh, scholars view their synchronized daily schedule, displaying course titles, faculty names, lecture time slots, and assigned lecture halls (e.g., Block B, Room 204). Color-coded status tags indicate upcoming, live, or concluded sessions. The screen also integrates facility indoor routing notes to assist first-year scholars in navigating between university laboratory complexes.",
        new_page=True
    )"""

new_f20 = """    # -------------------------------------------------------------------------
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
    )"""

if old_f20 in code:
    code = code.replace(old_f20, new_f20)
    print("Replaced Student 8.6.3 heading successfully!")
else:
    print("Could not find old_f20!")

# For 8.6.4 Visitor:
old_f24 = """    # -------------------------------------------------------------------------
    # 8.6.4 VISITOR ROLE
    # -------------------------------------------------------------------------
    add_heading_3(doc, "8.6.4 Campus Visitor Role Walkthrough")
    add_styled_paragraph(doc, "Pratyaksh extends institutional access governance to external campus visitors, visiting research scholars, and parents through an intuitive 3-step digital onboarding and turnstile clearance workflow.")

    # Figure 24
    add_screenshot_showcase(
        doc,
        "fig24_visitor_preregistration",
        24,
        "Visitor: 3-Step Pre-Registration & Biometric Facial Enrollment",
        "Figure 24 illustrates the Visitor 3-Step Pre-Registration and Biometric Facial Enrollment screen. Prior to entering the DSVV campus gates, visitors complete a rapid digital form capturing their legal full name, mobile number, government ID type (Aadhaar / Voter ID), visiting purpose, and designated host faculty member. The visitor then takes a live facial portrait using their mobile browser or reception terminal. The image is processed by SCRFD and ArcFace to extract a temporary 512-D guest vector valid strictly for the duration of the visit.",
        new_page=True
    )"""

new_f24 = """    # -------------------------------------------------------------------------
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
    )"""

if old_f24 in code:
    code = code.replace(old_f24, new_f24)
    print("Replaced Visitor 8.6.4 heading successfully!")
else:
    print("Could not find old_f24!")

# For 8.6.1 Admin:
old_f10 = """    # -------------------------------------------------------------------------
    # 8.6.1 ADMINISTRATOR ROLE
    # -------------------------------------------------------------------------
    add_heading_3(doc, "8.6.1 Administrator Role Walkthrough")
    add_styled_paragraph(doc, "The Administrator portal serves as the institutional command center for academic compliance, biometric auditing, user role governance, and campus-wide notifications.")

    # Figure 10
    add_screenshot_showcase(
        doc,
        "fig10_admin_command_center",
        10,
        "Admin: Campus Command Center & Compliance Telemetry Dashboard",
        "Figure 10 presents the Campus Command Center & Compliance Telemetry Dashboard. Administrators receive aggregated campus-wide Key Performance Indicators (KPIs) in real-time, including instantaneous institutional turnout (98.2%), total registered scholars (1,420), and active faculty sessions. The compliance chart visualizes weekly attendance trends across departments, highlighting cohorts approaching statutory debarment thresholds (75%). The quick-action toolbar facilitates immediate navigation to user management, biometric audit logs, and institutional reporting services.",
        new_page=True
    )"""

new_f10 = """    # -------------------------------------------------------------------------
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
    )"""

if old_f10 in code:
    code = code.replace(old_f10, new_f10)
    print("Replaced Admin 8.6.1 heading successfully!")
else:
    print("Could not find old_f10!")

with open("scripts/build_master_project_report.py", "w", encoding="utf-8") as f:
    f.write(code)

print("All refinements applied to scripts/build_master_project_report.py!")
