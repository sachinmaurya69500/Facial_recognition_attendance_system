with open("scripts/build_master_project_report.py", "r", encoding="utf-8") as f:
    code = f.read()

# 1. Update add_screenshot_showcase default image width to Inches(2.35)
code = code.replace(
    "p_img.add_run().add_picture(img_path, width=Inches(2.45))",
    "p_img.add_run().add_picture(img_path, width=Inches(2.35))"
)

# 2. Tighten Chapter 1
old_ch1 = """    add_styled_paragraph(doc, "Academic attendance monitoring is a foundational pillar of educational administration and regulatory compliance in higher education. In India, statutory authorities including the University Grants Commission (UGC) and All India Council for Technical Education (AICTE) prescribe a mandatory 75% classroom attendance threshold as an absolute prerequisite for students to appear in end-semester university examinations. Beyond statutory mandates, empirical pedagogical research consistently demonstrates a strong positive correlation between classroom engagement and academic achievement, professional discipline, and cognitive synthesis.", line_spacing=1.22, space_after=4)

    add_styled_paragraph(doc, "Despite the critical nature of attendance telemetry, the vast majority of university classrooms in India and globally remain tethered to archaic, manual processes. The standard pen-and-paper roll call register requires professors to call out student names individually from an alphabetical roster. In an undergraduate or postgraduate cohort comprising 60 to 90 students, this manual routine consumes between 10 to 15 minutes of every 60-minute instructional block. Aggregated across a 15-week academic semester with six lectures daily per department, manual attendance squanders over 120 hours of valuable instructional contact time per department each term.", line_spacing=1.22, space_after=4)

    add_styled_paragraph(doc, "Furthermore, manual registers are inherently vulnerable to attendance fraud—most notably peer proxy attendance ('buddy punching'). Physical signatures in paper registers can be readily forged, and absent students are routinely marked present by collaborators. To circumvent paper registers, many institutions introduced physical touch biometric terminals, such as optical fingerprint scanners and RFID contact card swipers. While these hardware terminals eliminate signature forgery, they introduce severe operational bottlenecks. Fingerprint scanners require physical touch, degrading rapidly under sensor surface abrasion, dust, and variable epidermal moisture, while RFID cards are easily shared between peers.", line_spacing=1.22, space_after=4)

    add_styled_paragraph(doc, "These systemic challenges necessitate a fundamental technological transformation. Pratyaksh (प्रत्यक्ष) resolves this institutional challenge by introducing an automated, touchless, 1-shot AI facial recognition attendance and real-time academic telemetry platform engineered specifically for Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar. By capturing a single wide-angle classroom photograph on a faculty smartphone, Pratyaksh verifies an entire classroom cohort in under 1.2 seconds, restoring instructional contact time and safeguarding academic integrity.", line_spacing=1.22, space_after=4)"""

new_ch1 = """    add_styled_paragraph(doc, "Academic attendance monitoring is a foundational pillar of educational administration and regulatory compliance in higher education. In India, statutory authorities including the University Grants Commission (UGC) and All India Council for Technical Education (AICTE) prescribe a mandatory 75% classroom attendance threshold as an absolute prerequisite for students to appear in end-semester university examinations. Beyond statutory mandates, empirical pedagogical research consistently demonstrates a strong positive correlation between classroom engagement and academic achievement, professional discipline, and cognitive synthesis.", font_size=10.5, line_spacing=1.16, space_after=3)

    add_styled_paragraph(doc, "Despite the critical nature of attendance telemetry, the vast majority of university classrooms in India and globally remain tethered to archaic, manual processes. The standard pen-and-paper roll call register requires professors to call out student names individually from an alphabetical roster. In an undergraduate or postgraduate cohort comprising 60 to 90 students, this manual routine consumes between 10 to 15 minutes of every 60-minute instructional block. Aggregated across a 15-week academic semester with six lectures daily per department, manual attendance squanders over 120 hours of valuable instructional contact time per department each term.", font_size=10.5, line_spacing=1.16, space_after=3)

    add_styled_paragraph(doc, "Furthermore, manual registers are inherently vulnerable to attendance fraud—most notably peer proxy attendance ('buddy punching'). Physical signatures in paper registers can be readily forged, and absent students are routinely marked present by collaborators. To circumvent paper registers, many institutions introduced physical touch biometric terminals, such as optical fingerprint scanners and RFID contact card swipers. While these hardware terminals eliminate signature forgery, they introduce severe operational bottlenecks. Fingerprint scanners require physical touch, degrading rapidly under sensor surface abrasion, dust, and variable epidermal moisture, while RFID cards are easily shared between peers.", font_size=10.5, line_spacing=1.16, space_after=3)

    add_styled_paragraph(doc, "These systemic challenges necessitate a fundamental technological transformation. Pratyaksh (प्रत्यक्ष) resolves this institutional challenge by introducing an automated, touchless, 1-shot AI facial recognition attendance and real-time academic telemetry platform engineered specifically for Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar. By capturing a single wide-angle classroom photograph on a faculty smartphone, Pratyaksh verifies an entire classroom cohort in under 1.2 seconds, restoring instructional contact time and safeguarding academic integrity.", font_size=10.5, line_spacing=1.16, space_after=3)"""

if old_ch1 in code:
    code = code.replace(old_ch1, new_ch1)
    print("Replaced Chapter 1 with 10.5pt!")

# 3. Tighten Chapter 3
old_ch3 = """    add_heading_2(doc, "3.1 Existing System")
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

new_ch3 = """    add_heading_2(doc, "3.1 Existing System")
    add_styled_paragraph(doc, "The existing institutional infrastructure across universities relies primarily on two conventional attendance mechanisms:", font_size=10.5, line_spacing=1.15, space_after=2)
    add_bullet(doc, "Pen-and-Paper Roll Call Registers", "Faculty members manually read student names aloud or pass a physical signature sheet around the lecture hall. Data is manually transcribed into institutional spreadsheets at the end of the semester.")
    add_bullet(doc, "Physical Fingerprint & RFID Terminals", "Wall-mounted optical scanners installed at doorway entrances requiring students to queue single-file to scan their thumbprints or tap smart cards upon entering.")

    add_heading_2(doc, "3.2 Drawbacks in the Existing System")
    add_styled_paragraph(doc, "Both conventional approaches suffer from critical operational deficiencies:", font_size=10.5, line_spacing=1.15, space_after=2)
    add_bullet(doc, "Instructional Time Wastage", "Pen-and-paper roll calls consume 10 to 15 minutes per lecture, squandering 16% to 25% of productive teaching time.")
    add_bullet(doc, "Vulnerability to Proxy Attendance", "Paper rosters permit effortless buddy punching; absent students are marked present by friends without verification.")
    add_bullet(doc, "Hallway Queuing Bottlenecks", "Single-file fingerprint scanning for 60 students requires 4 to 6 minutes, causing hallway congestion and class delays.")
    add_bullet(doc, "Sensor Degradation & Hygiene Hazards", "Touch-based optical scanners deteriorate under dust, finger oils, and epidermal dryness, and present sanitation concerns.")
    add_bullet(doc, "Lack of Proactive Telemetry", "Students discover their attendance shortage only at the end of the term when debarment lists are published, preventing remediation.")"""

if old_ch3 in code:
    code = code.replace(old_ch3, new_ch3)
    print("Replaced Chapter 3 with 10.5pt!")

# 4. Tighten Figure 15 text
old_f15_txt = '"Figure 15 displays the Dynamic Lecture Creation and Lab Allocation interface. To initialize an attendance session, the faculty member configures the academic scope (Single-Program Lecture, Multi-Batch Elective, or Combined Assembly), selects their assigned department and course, and designates the venue (e.g., Ramanujan Computer Lab / BIT Lab). The screen automatically synchronizes scheduled lecture times (09:00 AM - 10:00 AM) with enrolled student timetables. The backend service (/api/lectures/create) validates room availability against facility collision constraints and issues an encrypted session token granting temporary attendance marking authority."'
new_f15_txt = '"Figure 15 displays the Dynamic Lecture Creation and Lab Allocation interface. To initialize an attendance session, the faculty member configures the academic scope, selects department and course, and designates the lecture hall. Scheduled lecture times synchronize automatically with enrolled student timetables. The backend service (/api/lectures/create) validates room availability and issues an encrypted session token granting temporary attendance marking authority."'

if old_f15_txt in code:
    code = code.replace(old_f15_txt, new_f15_txt)
    print("Tightened Figure 15 text!")

# 5. Chapter 9 layout
old_ch9 = """    add_heading_2(doc, "9.4 Test Results & Biometric Benchmarks")
    add_styled_paragraph(doc, "Figure 26 presents the Receiver Operating Characteristic (ROC) curve plotting False Acceptance Rate (FAR), False Rejection Rate (FRR), and Overall Verification Accuracy across varying cosine distance thresholds (tau). The calibrated operating threshold of tau = 0.45 achieves an optimal balance, yielding 99.82% accuracy with FAR under 0.01%.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure10_accuracy_threshold_curve.png"), "Figure 26: Biometric Verification Accuracy & Threshold ROC Curve", width=Inches(5.5))

    doc.add_page_break()
    add_styled_paragraph(doc, "Figure 27 presents the end-to-end latency scaling benchmark as a function of student cohort size. On the dedicated NVIDIA RTX GPU inference pipeline, processing time increases marginally from 0.85 seconds for 5 students to only 1.18 seconds for 60 students. Conversely, the CPU fallback pipeline exhibits linear degradation, demonstrating the vital necessity of CUDA acceleration for real-time classroom operation.")
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure11_latency_benchmark_chart.png"), "Figure 27: End-to-End Processing Latency vs. Student Count Chart", width=Inches(5.5))"""

new_ch9 = """    doc.add_page_break()
    add_heading_2(doc, "9.4 Test Results & Biometric Benchmarks")
    add_styled_paragraph(doc, "Figure 26 presents the Receiver Operating Characteristic (ROC) curve plotting False Acceptance Rate (FAR), False Rejection Rate (FRR), and Overall Verification Accuracy across varying cosine distance thresholds (tau). The calibrated operating threshold of tau = 0.45 achieves an optimal balance, yielding 99.82% accuracy with FAR under 0.01%.", space_after=4)
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure10_accuracy_threshold_curve.png"), "Figure 26: Biometric Verification Accuracy & Threshold ROC Curve", width=Inches(5.5))

    doc.add_page_break()
    add_styled_paragraph(doc, "Figure 27 presents the end-to-end latency scaling benchmark as a function of student cohort size. On the dedicated NVIDIA RTX GPU inference pipeline, processing time increases marginally from 0.85 seconds for 5 students to only 1.18 seconds for 60 students. Conversely, the CPU fallback pipeline exhibits linear degradation, demonstrating the vital necessity of CUDA acceleration for real-time classroom operation.", space_after=4)
    add_figure_image(doc, os.path.join(FIGURES_DIR, "figure11_latency_benchmark_chart.png"), "Figure 27: End-to-End Processing Latency vs. Student Count Chart", width=Inches(5.5))"""

if old_ch9 in code:
    code = code.replace(old_ch9, new_ch9)
    print("Replaced Chapter 9 layout successfully!")

with open("scripts/build_master_project_report.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Final tweaks applied successfully!")
