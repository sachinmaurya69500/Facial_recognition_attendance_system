import os
import sys
import time
import wave
import asyncio
import argparse
import subprocess
import edge_tts
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WORKSPACE = '/home/aman-/web_world/face_recognition_attendance_system'
TEMP_DIR = os.path.join(WORKSPACE, 'scripts/video_temp')
os.makedirs(TEMP_DIR, exist_ok=True)

# Font configurations
FONT_DEVA_BOLD = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf', 44)
FONT_DEVA_MED = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf', 20)
FONT_DEVA_SMALL = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf', 14)

FONT_BOLD_HUGE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 38)
FONT_BOLD_TITLE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
FONT_BOLD_LARGE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
FONT_BOLD_MED = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
FONT_BOLD_SMALL = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 13)

FONT_REG_LARGE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
FONT_REG_MED = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
FONT_REG_SMALL = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)

# Colors
BG_COLOR = (10, 15, 28)
CARD_BG = (17, 24, 39)
INNER_BG = (15, 23, 42)
BORDER_COLOR = (30, 41, 59)
BORDER_LIGHT = (51, 65, 85)
TEXT_WHITE = (248, 250, 252)
TEXT_MUTED = (148, 163, 184)
TEXT_LIGHT = (226, 232, 240)
COLOR_GOLD = (245, 158, 11)
COLOR_EMERALD = (16, 185, 129)
COLOR_BLUE = (59, 130, 246)
COLOR_CYAN = (56, 189, 248)
COLOR_PURPLE = (168, 85, 247)
COLOR_ROSE = (244, 63, 94)

def draw_top_bar(draw, w, role_title, scene_num, total_scenes):
    draw.rectangle([(0, 0), (w, 50)], fill=(15, 23, 42))
    draw.line([(0, 50), (w, 50)], fill=(30, 41, 59), width=1)
    draw.text((36, 15), f"DEV SANSKRITI VISHWAVIDYALAYA, HARIDWAR  •  PRATYAKSH ({role_title.upper()})", fill=COLOR_GOLD, font=FONT_BOLD_SMALL)
    draw.text((w - 450, 15), f"● STEP {scene_num:02d}/{total_scenes:02d}  •  LIVE ACTION WALKTHROUGH", fill=COLOR_EMERALD, font=FONT_BOLD_SMALL)

def draw_bottom_bar(draw, w, h, subtitle, progress):
    sub_w, sub_h = 1620, 52
    sub_x = (w - sub_w) // 2
    sub_y = h - 72
    draw.rounded_rectangle([(sub_x, sub_y), (sub_x + sub_w, sub_y + sub_h)], radius=14, fill=INNER_BG, outline=BORDER_LIGHT, width=1)
    bbox = draw.textbbox((0, 0), subtitle, font=FONT_REG_MED)
    text_w = bbox[2] - bbox[0]
    draw.text((sub_x + (sub_w - text_w) // 2, sub_y + 16), subtitle, fill=TEXT_LIGHT, font=FONT_REG_MED)
    
    draw.rectangle([(0, h - 6), (w, h)], fill=BORDER_COLOR)
    prog_w = int(w * max(0.0, min(1.0, progress)))
    if prog_w > 0:
        draw.rectangle([(0, h - 6), (prog_w, h)], fill=COLOR_BLUE)

def draw_touch_pointer(draw, x, y, pulse=0.5):
    r_outer = int(22 + 6 * pulse)
    draw.ellipse([(x - r_outer, y - r_outer), (x + r_outer, y + r_outer)], outline=(59, 130, 246), width=2)
    r_inner = 12
    draw.ellipse([(x - r_inner, y - r_inner), (x + r_inner, y + r_inner)], fill=(59, 130, 246))
    draw.ellipse([(x - 4, y - 4), (x + 4, y + 4)], fill=(255, 255, 255))

def render_login_screen(active_role, username, password):
    w, h = 400, 869
    im = Image.new('RGB', (w, h), color=(248, 250, 252))
    draw = ImageDraw.Draw(im)
    
    draw.text((24, 12), "9:41", fill=(15, 23, 42), font=FONT_BOLD_SMALL)
    draw.text((w - 75, 12), "5G  100%", fill=(15, 23, 42), font=FONT_BOLD_SMALL)
    
    draw.rounded_rectangle([(w//2 - 28, 55), (w//2 + 28, 111)], radius=14, fill=(30, 58, 138))
    draw.text((w//2 - 12, 68), "प्र", fill=(255, 255, 255), font=FONT_DEVA_MED)
    
    draw.text((w//2 - 80, 125), "प्रत्यक्ष  PRATYAKSH", fill=(15, 23, 42), font=FONT_BOLD_LARGE)
    draw.text((w//2 - 110, 160), "Dev Sanskriti Vishwavidyalaya, Haridwar", fill=(100, 116, 139), font=FONT_REG_SMALL)
    
    roles = [("Admin", "admin"), ("Faculty", "teacher"), ("Student", "student"), ("Visitor", "others")]
    tab_y = 195
    tab_w = 82
    tab_start = (w - (4 * tab_w + 3 * 8)) // 2
    for i, (label, r_key) in enumerate(roles):
        tx = tab_start + i * (tab_w + 8)
        is_sel = (r_key == active_role)
        bg = (59, 130, 246) if is_sel else (241, 245, 249)
        fg = (255, 255, 255) if is_sel else (100, 116, 139)
        draw.rounded_rectangle([(tx, tab_y), (tx + tab_w, tab_y + 36)], radius=10, fill=bg)
        bbox = draw.textbbox((0, 0), label, font=FONT_BOLD_SMALL)
        tw = bbox[2] - bbox[0]
        draw.text((tx + (tab_w - tw)//2, tab_y + 10), label, fill=fg, font=FONT_BOLD_SMALL)
        
    input_y = 260
    lbl1 = "EMAIL OR EMPLOYEE ID" if active_role == "teacher" else "ADMIN USERNAME" if active_role == "admin" else "UNIVERSITY ROLL NO / ENROLLMENT" if active_role == "student" else "REGISTERED GUEST EMAIL"
    draw.text((24, input_y), lbl1, fill=(71, 85, 105), font=FONT_BOLD_SMALL)
    draw.rounded_rectangle([(24, input_y + 22), (w - 24, input_y + 68)], radius=10, fill=(255, 255, 255), outline=(203, 213, 225), width=1)
    draw.text((38, input_y + 36), username, fill=(15, 23, 42), font=FONT_REG_MED)
    
    input2_y = input_y + 85
    draw.text((24, input2_y), "SECURITY PASSWORD", fill=(71, 85, 105), font=FONT_BOLD_SMALL)
    draw.rounded_rectangle([(24, input2_y + 22), (w - 24, input2_y + 68)], radius=10, fill=(255, 255, 255), outline=(203, 213, 225), width=1)
    draw.text((38, input2_y + 36), password, fill=(15, 23, 42), font=FONT_REG_MED)
    draw.text((w - 55, input2_y + 36), "👁", fill=(148, 163, 184), font=FONT_REG_MED)
    
    draw.rounded_rectangle([(24, input2_y + 85), (w - 24, input2_y + 120)], radius=8, fill=(240, 253, 244), outline=(187, 247, 208), width=1)
    draw.text((38, input2_y + 94), "● Campus AI Server Connected (Latency 14ms)", fill=(22, 101, 52), font=FONT_BOLD_SMALL)
    
    btn_y = input2_y + 140
    draw.rounded_rectangle([(24, btn_y), (w - 24, btn_y + 50)], radius=12, fill=(37, 99, 235))
    role_display = "Administrator" if active_role == "admin" else "Faculty" if active_role == "teacher" else "Student" if active_role == "student" else "Visitor"
    cta_text = f"Sign In as {role_display}"
    bbox = draw.textbbox((0, 0), cta_text, font=FONT_BOLD_MED)
    tw = bbox[2] - bbox[0]
    draw.text(((w - tw)//2, btn_y + 15), cta_text, fill=(255, 255, 255), font=FONT_BOLD_MED)
    
    if active_role == "others":
        reg_y = btn_y + 65
        draw.text((35, reg_y), "Don't have a visitor pass?", fill=(100, 116, 139), font=FONT_REG_SMALL)
        draw.text((215, reg_y), "Pre-Register Here", fill=(37, 99, 235), font=FONT_BOLD_SMALL)
    elif active_role == "student":
        hint_y = btn_y + 65
        draw.rounded_rectangle([(24, hint_y), (w - 24, hint_y + 40)], radius=8, fill=(238, 242, 255))
        draw.text((35, hint_y + 12), "Default Password: dsvv@123# (Reset on login)", fill=(67, 56, 202), font=FONT_BOLD_SMALL)
    else:
        draw.text((w//2 - 95, h - 35), "Protected by DSVV Institutional Security", fill=(148, 163, 184), font=FONT_REG_SMALL)
        
    return im

def render_modified_marking(step=1):
    base_img_path = '/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794980161152_df53e85a.jpg'
    im = Image.open(base_img_path).convert('RGB')
    draw = ImageDraw.Draw(im)
    font_bold = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
    font_huge = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
    
    # Rows
    rows = [(329, 361), (408, 440), (487, 519)]
    for i in range(step):
        y1, y2 = rows[i]
        draw.rounded_rectangle([(295, y1), (364, y2)], radius=8, fill=(16, 185, 129))
        bbox = draw.textbbox((0, 0), "Present", font=font_bold)
        tw = bbox[2] - bbox[0]
        draw.text((295 + (69 - tw)//2, y1 + 6), "Present", fill=(255, 255, 255), font=font_bold)
        
        draw.rounded_rectangle([(368, y1), (430, y2)], radius=8, fill=(241, 245, 249), outline=(203, 213, 225), width=1)
        bbox = draw.textbbox((0, 0), "Absent", font=font_bold)
        tw = bbox[2] - bbox[0]
        draw.text((368 + (62 - tw)//2, y1 + 6), "Absent", fill=(148, 163, 184), font=font_bold)
        
    draw.rectangle([(140, 153), (180, 178)], fill=(255, 255, 255))
    draw.text((152, 154), str(step), fill=(16, 185, 129), font=font_huge)
    
    draw.rectangle([(280, 153), (320, 178)], fill=(255, 255, 255))
    draw.text((292, 154), str(10 - step), fill=(220, 38, 38), font=font_huge)
    
    draw.rectangle([(370, 153), (420, 178)], fill=(255, 255, 255))
    draw.text((375, 154), f"{step * 10}%", fill=(37, 99, 235), font=font_huge)
    
    return im

def render_title_frame(role_name, role_title, w=1920, h=1080):
    im = Image.new('RGB', (w, h), color=BG_COLOR)
    draw = ImageDraw.Draw(im)
    draw_top_bar(draw, w, role_title, 1, 8)
    
    card_x, card_y, card_w, card_h = 160, 85, 1600, 890
    draw.rounded_rectangle([(card_x, card_y), (card_x + card_w, card_y + card_h)], radius=24, fill=CARD_BG, outline=BORDER_COLOR, width=2)
    
    pill_w = 640
    draw.rounded_rectangle([(w//2 - pill_w//2, card_y + 50), (w//2 + pill_w//2, card_y + 90)], radius=20, fill=(30, 58, 138), outline=COLOR_BLUE, width=1)
    inst_text = "DEV SANSKRITI VISHWAVIDYALAYA • SHANTIKUNJ, HARIDWAR"
    bbox = draw.textbbox((0, 0), inst_text, font=FONT_BOLD_SMALL)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 62), inst_text, fill=(191, 219, 254), font=FONT_BOLD_SMALL)
    
    t_text = f"प्रत्यक्ष  PRATYAKSH: {role_title.upper()}"
    bbox = draw.textbbox((0, 0), t_text, font=FONT_BOLD_HUGE)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 130), t_text, fill=TEXT_WHITE, font=FONT_BOLD_HUGE)
    
    sub = f"Dedicated End-to-End Walkthrough & Live Interactive Feature Demonstration"
    bbox = draw.textbbox((0, 0), sub, font=FONT_REG_LARGE)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 205), sub, fill=TEXT_MUTED, font=FONT_REG_LARGE)
    
    tagline = f"Authentication • Comprehensive Workflows • Live UI Action • Zero Proxy Telemetry"
    bbox = draw.textbbox((0, 0), tagline, font=FONT_BOLD_MED)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 250), tagline, fill=COLOR_GOLD, font=FONT_BOLD_MED)
    
    highlights = [
        ("Institutional Role", role_title, "Dev Sanskriti Vishwavidyalaya", COLOR_EMERALD),
        ("Authentication", "Enterprise JWT", "Role-Based Access Control", COLOR_BLUE),
        ("Live Operation", "Interactive Telemetry", "Touch-Driven Step-by-Step", COLOR_PURPLE),
        ("Production Verified", "100% Tested", "145 Automated Checks Passing", COLOR_GOLD)
    ]
    
    grid_y = card_y + 325
    col_w = 340
    gap = 40
    start_x = card_x + (card_w - (4 * col_w + 3 * gap)) // 2
    for i, (val, label, desc, color) in enumerate(highlights):
        cx = start_x + i * (col_w + gap)
        draw.rounded_rectangle([(cx, grid_y), (cx + col_w, grid_y + 220)], radius=16, fill=INNER_BG, outline=BORDER_COLOR, width=2)
        draw.rounded_rectangle([(cx, grid_y), (cx + col_w, grid_y + 6)], radius=3, fill=color)
        
        bbox = draw.textbbox((0, 0), val, font=FONT_BOLD_LARGE)
        draw.text((cx + (col_w - (bbox[2]-bbox[0]))//2, grid_y + 40), val, fill=color, font=FONT_BOLD_LARGE)
        
        bbox = draw.textbbox((0, 0), label, font=FONT_BOLD_MED)
        draw.text((cx + (col_w - (bbox[2]-bbox[0]))//2, grid_y + 115), label, fill=TEXT_LIGHT, font=FONT_BOLD_MED)
        
        bbox = draw.textbbox((0, 0), desc, font=FONT_REG_SMALL)
        draw.text((cx + (col_w - (bbox[2]-bbox[0]))//2, grid_y + 160), desc, fill=TEXT_MUTED, font=FONT_REG_SMALL)
        
    callout = f"STARTING COMPLETE {role_title.upper()} ROLE DEMONSTRATION..."
    bbox = draw.textbbox((0, 0), callout, font=FONT_BOLD_MED)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 680), callout, fill=COLOR_CYAN, font=FONT_BOLD_MED)
    
    return im

def render_role_frame(scene, scene_num, total_scenes, role_title, w=1920, h=1080):
    im = Image.new('RGB', (w, h), color=BG_COLOR)
    draw = ImageDraw.Draw(im)
    draw_top_bar(draw, w, role_title, scene_num, total_scenes)
    
    phone_x, phone_y, phone_w, phone_h = 75, 80, 420, 895
    draw.rounded_rectangle([(phone_x, phone_y), (phone_x + phone_w, phone_y + phone_h)], radius=36, fill=(30, 41, 59), outline=(71, 85, 105), width=3)
    draw.rounded_rectangle([(phone_x + 8, phone_y + 10), (phone_x + phone_w - 8, phone_y + phone_h - 10)], radius=28, fill=INNER_BG)
    
    screen_im = scene["screen_img"]
    scr_w = phone_w - 20
    scr_h = phone_h - 26
    screen_resized = screen_im.resize((scr_w, scr_h), Image.Resampling.LANCZOS)
    im.paste(screen_resized, (phone_x + 10, phone_y + 13))
    
    if "touch_pos" in scene and scene["touch_pos"]:
        tx, ty = scene["touch_pos"]
        touch_canvas_x = phone_x + 10 + int(tx * scr_w)
        touch_canvas_y = phone_y + 13 + int(ty * scr_h)
        draw_touch_pointer(draw, touch_canvas_x, touch_canvas_y, pulse=scene.get("pulse", 0.5))
        
    card_x, card_y, card_w, card_h = 535, 80, 1310, 895
    draw.rounded_rectangle([(card_x, card_y), (card_x + card_w, card_y + card_h)], radius=24, fill=CARD_BG, outline=BORDER_COLOR, width=2)
    
    draw.rounded_rectangle([(card_x + 45, card_y + 35), (card_x + 360, card_y + 70)], radius=8, fill=(30, 58, 138), outline=COLOR_BLUE, width=1)
    draw.text((card_x + 60, card_y + 44), scene["module"], fill=COLOR_CYAN, font=FONT_BOLD_SMALL)
    
    draw.rounded_rectangle([(card_x + card_w - 420, card_y + 35), (card_x + card_w - 45, card_y + 70)], radius=8, fill=(6, 78, 59), outline=COLOR_EMERALD, width=1)
    draw.text((card_x + card_w - 400, card_y + 44), f"● {scene['action_badge']}", fill=(167, 243, 208), font=FONT_BOLD_SMALL)
    
    draw.text((card_x + 45, card_y + 90), scene["title"], fill=TEXT_WHITE, font=FONT_BOLD_LARGE)
    draw.text((card_x + 45, card_y + 135), scene["sub"], fill=TEXT_MUTED, font=FONT_REG_LARGE)
    
    fy = card_y + 195
    for idx, (ft_title, ft_desc, color) in enumerate(scene["features"]):
        box_h = 105
        draw.rounded_rectangle([(card_x + 45, fy), (card_x + card_w - 45, fy + box_h)], radius=14, fill=INNER_BG, outline=BORDER_COLOR, width=1)
        draw.rounded_rectangle([(card_x + 45, fy), (card_x + 51, fy + box_h)], radius=3, fill=color)
        
        draw.rounded_rectangle([(card_x + 65, fy + 16), (card_x + 105, fy + 56)], radius=8, fill=(30, 41, 59))
        draw.text((card_x + 76, fy + 24), f"0{idx+1}", fill=color, font=FONT_BOLD_MED)
        
        draw.text((card_x + 120, fy + 16), ft_title, fill=TEXT_LIGHT, font=FONT_BOLD_MED)
        
        words = ft_desc.split()
        l1, l2 = [], []
        curr = l1
        curr_len = 0
        for w_item in words:
            if curr_len + len(w_item) + 1 > 105 and curr is l1:
                curr = l2
                curr_len = 0
            curr.append(w_item)
            curr_len += len(w_item) + 1
            
        draw.text((card_x + 120, fy + 48), " ".join(l1), fill=TEXT_MUTED, font=FONT_REG_MED)
        if l2:
            draw.text((card_x + 120, fy + 72), " ".join(l2), fill=TEXT_MUTED, font=FONT_REG_MED)
            
        fy += box_h + 20
        
    tech_y = card_y + card_h - 120
    draw.line([(card_x + 45, tech_y), (card_x + card_w - 45, tech_y)], fill=BORDER_COLOR, width=1)
    
    specs = scene["specs"]
    sp_w = (card_w - 90) // len(specs)
    for i, (k, v) in enumerate(specs):
        sx = card_x + 45 + i * sp_w
        draw.text((sx, tech_y + 18), k, fill=COLOR_CYAN, font=FONT_BOLD_SMALL)
        draw.text((sx, tech_y + 40), v, fill=TEXT_LIGHT, font=FONT_REG_SMALL)
        
    return im

async def build_single_role_video(role_key):
    print("=" * 70)
    print(f"  BUILDING DEDICATED WALKTHROUGH FOR ROLE: {role_key.upper()}")
    print("=" * 70)
    
    role_dir = os.path.join(TEMP_DIR, f"role_{role_key}")
    os.makedirs(role_dir, exist_ok=True)
    
    # Define role scenes based on role_key
    if role_key == "teacher":
        role_title = "Faculty / Teacher"
        output_filename = "Pratyaksh_Faculty_Role_Walkthrough.mp4"
        scenes = [
            {
                "type": "intro",
                "speech": "Welcome to the Pratyaksh Faculty Role demonstration for Dev Sanskriti Vishwavidyalaya. We will now walk through faculty authentication, session scheduling, live classroom attendance marking, and historical report generation.",
                "caption": "Pratyaksh Faculty Role: Complete End-to-End Walkthrough & Live Interactive Demonstration."
            },
            {
                "type": "mockup",
                "module": "FACULTY // AUTHENTICATION",
                "action_badge": "LIVE ACTION: Sign In as Faculty",
                "title": "Faculty Login & Credential Authorization",
                "sub": "Secure access gate with university employee ID and JWT bearer token authorization.",
                "screen_img": render_login_screen("teacher", "faculty.cs@dsvv.ac.in", "••••••••••••"),
                "touch_pos": (0.5, 0.56),
                "features": [
                    ("Role Selection", "Selecting the dedicated Faculty pill tab automatically configures instructor authentication routes.", COLOR_BLUE),
                    ("Credential Validation", "Verifies faculty email and security password against institutional PostgreSQL credentials.", COLOR_EMERALD),
                    ("Live Server Health", "Real-time latency check confirming 14ms connection to the campus AI FastAPI backend.", COLOR_CYAN),
                    ("Session Token Issuance", "Issues encrypted JWT with instructor roles for secure attendance marking permissions.", COLOR_GOLD)
                ],
                "specs": [("ROUTE", "/auth/login"), ("AUTH", "OAuth2 Bearer JWT"), ("LATENCY", "14ms Server Response")],
                "speech": "The instructor selects the Faculty tab on the login screen, enters their university credentials, and signs in securely to access the instructor dashboard.",
                "caption": "Step 01: Faculty Authentication — Secure institutional sign-in with role-based JWT authorization."
            },
            {
                "type": "mockup",
                "module": "FACULTY // SCHEDULING",
                "action_badge": "LIVE ACTION: Create Attendance Session",
                "title": "Dynamic Lecture Creation & Lab Allocation",
                "sub": "Interactive classroom configuration linked directly to campus departments and computer facilities.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794916194571_33ac72a6.png').convert('RGB'),
                "touch_pos": (0.5, 0.86),
                "features": [
                    ("Academic Scope", "Configures single-program lectures or cross-departmental combined assemblies.", COLOR_PURPLE),
                    ("Department Mapping", "Tied directly to School of Technology and Department of Computer Sciences.", COLOR_BLUE),
                    ("Venue Selection", "Allocates Ramanujan Computer Lab (BIT Lab) with automated equipment checks.", COLOR_EMERALD),
                    ("Timetable Sync", "Synchronizes lecture start time (09:00 AM) and end time (10:00 AM) with student timetables.", COLOR_GOLD)
                ],
                "specs": [("VENUE", "Ramanujan Computer Lab"), ("TIME", "09:00 AM - 10:00 AM"), ("SCOPE", "Single & Multi-Batch")],
                "speech": "To initiate class attendance, the instructor selects academic scope, specifies their department, allocates the Ramanujan Computer Lab, sets the lecture time, and creates the session.",
                "caption": "Step 02: Dynamic Lecture Creation — Academic scope, department hierarchy, and lab allocation."
            },
            {
                "type": "mockup",
                "module": "FACULTY // LIVE ATTENDANCE",
                "action_badge": "LIVE ACTION: Toggling Present State",
                "title": "Interactive Attendance Marking & Real-Time Roster",
                "sub": "Dual-toggle manual verification with instant headcount increments and biometric sync.",
                "screen_img": render_modified_marking(step=1),
                "touch_pos": (0.76, 0.34),
                "features": [
                    ("Instant Turnout KPI", "Live header updates instantly: Present turns to 1, Absent turns to 9, Rate rises to 10%.", COLOR_EMERALD),
                    ("Dual-Toggle Controls", "Instructors can click Present or Absent independently to override or confirm scholars.", COLOR_ROSE),
                    ("Scholar Verification", "Student card displays full name (Aditya Kumar), roll number (2626388), and reference photo.", COLOR_BLUE),
                    ("Zero Proxy Guarantee", "Every mark is stamped with instructor ID, GPS node, and millisecond timestamp.", COLOR_GOLD)
                ],
                "specs": [("VERIFICATION", "Sub-180ms Biometric Match"), ("KPI SYNC", "Real-Time Counter Update"), ("ROSTER", "Dual Present/Absent Toggles")],
                "speech": "In the live attendance room, the teacher verifies students either via facial recognition cameras or the dual-toggle controls. Tapping Present immediately marks the scholar and updates the turnout rate in real time.",
                "caption": "Step 03: Live Attendance Marking — Sub-second biometric matching with instant dual-toggle manual override."
            },
            {
                "type": "mockup",
                "module": "FACULTY // SESSION FINALIZE",
                "action_badge": "LIVE ACTION: Export Official PDF",
                "title": "Session Finalization & Cryptographic PDF Report",
                "sub": "Locks verified attendance rosters and generates tamper-proof institutional attendance documents.",
                "screen_img": render_modified_marking(step=3),
                "touch_pos": (0.20, 0.22),
                "features": [
                    ("Roster Finalization", "Finalizes the class session, sealing attendance records against further unauthorized changes.", COLOR_BLUE),
                    ("Automated PDF Engine", "Generates official university PDF sheet with course title, room name, date, and verified list.", COLOR_EMERALD),
                    ("Cryptographic Seal", "Digital signature hash stamped on the report for external examination and university audits.", COLOR_PURPLE),
                    ("Instant Cloud Sync", "Syncs finalized attendance records with the central PostgreSQL database and student portals.", COLOR_GOLD)
                ],
                "specs": [("REPORT", "ReportLab Automated PDF"), ("INTEGRITY", "Tamper-Proof Audit Hash"), ("STATUS", "Session Finalized")],
                "speech": "Once all students are verified, the instructor finalizes the session and generates an official university-stamped attendance PDF report with course code, venue, and audit timestamps.",
                "caption": "Step 04: Session Finalization & PDF Archival — Cryptographic audit trail and automated report export."
            },
            {
                "type": "mockup",
                "module": "FACULTY // HISTORY & ARCHIVES",
                "action_badge": "LIVE ACTION: Inspecting Past Rosters",
                "title": "Faculty Attendance Archive & Historical Roster",
                "sub": "Transparent repository of all previous lectures, verification rates, and student submissions.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794916194573_7f9d610f.png').convert('RGB'),
                "touch_pos": (0.40, 0.75),
                "features": [
                    ("Historical Lecture Log", "Chronological archive displaying course title (Major Project), date (Thu, Nov 12), and room.", COLOR_BLUE),
                    ("Compliance Metrics", "Displays verified scholars (5/10 scholars, 50% rate) with visual progress bar indicator.", COLOR_EMERALD),
                    ("View Full Roster", "One-tap button to inspect the complete attendee roster and individual student timestamps.", COLOR_PURPLE),
                    ("Historical PDF Re-download", "Allows faculty to re-export past attendance sheets at any time for departmental audits.", COLOR_GOLD)
                ],
                "specs": [("ARCHIVE", "Historical Lecture Logs"), ("ROSTER", "Full Attendee Inspection"), ("COMPLIANCE", "50% Compliance Verified")],
                "speech": "Instructors have complete visibility over past sessions in the archive, reviewing student rosters, percentage turnouts, and historical compliance records.",
                "caption": "Step 05: Session History & Roster Inspection — Review historical class attendance, rosters, and compliance."
            },
            {
                "type": "mockup",
                "module": "FACULTY // DIGITAL CREDENTIALS",
                "action_badge": "LIVE ACTION: Viewing Faculty QR Pass",
                "title": "Official DSVV Faculty Digital Identity & QR Pass",
                "sub": "Tamper-proof digital badge with authenticated QR code and mutual campus networking.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794916194575_c158b054.png').convert('RGB'),
                "touch_pos": (0.72, 0.18),
                "features": [
                    ("Official University Seal", "Features Dev Sanskriti Vishwavidyalaya seal, motto 'Gyanam Brahma', and employee ID (DSVV/FAC/0913).", COLOR_GOLD),
                    ("Dynamic QR Code", "High-entropy scannable QR pass for campus turnstiles, library entry, and faculty lounge access.", COLOR_BLUE),
                    ("Campus QR Network", "Mutual connection tool allowing teachers to establish verified connections with students and admins.", COLOR_PURPLE),
                    ("Offline Availability", "Secure local caching ensures identity verification is accessible without active internet.", COLOR_EMERALD)
                ],
                "specs": [("FACULTY ID", "DSVV/FAC/0913"), ("RANK", "Assistant Professor"), ("MOTTO", "ज्ञानं ब्रह्म")],
                "speech": "The Faculty QR section provides an official digital identity pass with the university seal, designation, and scannable code for campus turnstiles and cross-role mutual connections.",
                "caption": "Step 06: Faculty Digital ID & QR Pass — Official institutional identity card with mutual campus QR connections."
            },
            {
                "type": "mockup",
                "module": "FACULTY // PROFILE & CONTROLS",
                "action_badge": "LIVE ACTION: Inspecting Faculty Profile",
                "title": "Faculty Profile & Account Controls",
                "sub": "Management of institutional contact records, security credentials, and department status.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794916194576_4adf0c82.png').convert('RGB'),
                "touch_pos": (0.5, 0.78),
                "features": [
                    ("Institutional Records", "Verified display of university email (e1234@dsvv.ac.in) and department placement.", COLOR_BLUE),
                    ("Security Password & PIN", "Allows faculty to update their institutional password and four-digit transaction PIN.", COLOR_PURPLE),
                    ("Push Notification Alerts", "Configures instant scan alerts when facial attendance is recorded at campus turnstiles.", COLOR_EMERALD),
                    ("Secure Sign Out", "Session invalidation terminating active JWT tokens across all mobile devices.", COLOR_ROSE)
                ],
                "specs": [("EMAIL", "e1234@dsvv.ac.in"), ("SECURITY", "PIN & Password Update"), ("LOGOUT", "Full JWT Invalidation")],
                "speech": "Finally, the faculty profile allows instructors to verify contact records, update security passwords, and manage institutional credentials with enterprise security.",
                "caption": "Step 07: Faculty Profile & Credentials — Institutional contact records, security credentials, and account controls."
            }
        ]
    elif role_key == "admin":
        role_title = "Administrator"
        output_filename = "Pratyaksh_Admin_Role_Walkthrough.mp4"
        scenes = [
            {
                "type": "intro",
                "speech": "Welcome to the Pratyaksh Administrator Role demonstration. We will now explore the university command center, live compliance monitoring, faculty supervision, role broadcast alerts, and biometric audit controls.",
                "caption": "Pratyaksh Admin Role: Institutional Command Center & Compliance Telemetry Walkthrough."
            },
            {
                "type": "mockup",
                "module": "ADMIN // AUTHENTICATION",
                "action_badge": "LIVE ACTION: Sign In as Administrator",
                "title": "Administrator Login & Elevated Access Gate",
                "sub": "System admin sign-in unlocking university-wide audit, compliance, and command tools.",
                "screen_img": render_login_screen("admin", "admin", "••••••••••••"),
                "touch_pos": (0.5, 0.56),
                "features": [
                    ("Elevated Role Gate", "Selecting Admin initializes institutional governance privileges across all university entities.", COLOR_BLUE),
                    ("Master Key Validation", "Authenticates system administrator credentials with high-security hash verification.", COLOR_EMERALD),
                    ("Unified Management Scope", "Grants administrative command over all four campus roles: Faculty, Students, Visitors, and Staff.", COLOR_PURPLE),
                    ("Encrypted Audit Trail", "Logs admin login timestamp, IP address, and device fingerprint into the institutional audit ledger.", COLOR_GOLD)
                ],
                "specs": [("ROLE", "System Administrator"), ("GATEWAY", "FastAPI Admin Router"), ("SCOPES", "Campus-Wide Master Access")],
                "speech": "The administrator logs in through the dedicated Admin portal, gaining elevated privileges for university-wide monitoring, broadcast dispatching, and security audits.",
                "caption": "Step 01: Administrator Authentication — Enterprise access gate with elevated institutional privileges."
            },
            {
                "type": "mockup",
                "module": "ADMIN // COMMAND CENTER",
                "action_badge": "LIVE ACTION: Monitoring Live Compliance",
                "title": "Campus Command Center & Compliance Telemetry",
                "sub": "Real-time institutional oversight across departments, faculty submissions, and active sessions.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794916194560_f9f82a2e.png').convert('RGB'),
                "touch_pos": (0.5, 0.23),
                "features": [
                    ("Live Compliance Meter", "Tracks real-time faculty compliance (83% status, 15/18 classes submitted), highlighting pending lectures.", COLOR_EMERALD),
                    ("Institutional Metric Cards", "Instant breakdown of active instructors (3), classes today (18), and pending review sessions (3).", COLOR_BLUE),
                    ("Central Hub Navigation", "Immediate shortcuts to Faculty Feed, Faculty Roster, Overdue Alerts, and Biometric Logs.", COLOR_PURPLE),
                    ("Real-Time Telemetry", "Live WebSocket connection continuously refreshing compliance data as sessions are finalized.", COLOR_GOLD)
                ],
                "specs": [("COMPLIANCE", "83% Faculty Compliance"), ("CLASSES", "15/18 Classes Marked"), ("STATUS", "Faculty Audit Active")],
                "speech": "The admin dashboard tracks real-time faculty compliance across the university, highlighting active instructors, scheduled sessions, and pending lecture reviews.",
                "caption": "Step 02: Admin Command Center — Real-time compliance tracking, instructor stats, and session audits."
            },
            {
                "type": "mockup",
                "module": "ADMIN // SUPERVISION",
                "action_badge": "LIVE ACTION: Inspecting Concurrent Sessions",
                "title": "Faculty Live Feed & Classroom Monitoring",
                "sub": "Live headcount tracking across auditoriums, interdisciplinary assemblies, and campus laboratories.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794916194562_90652bb0.png').convert('RGB'),
                "touch_pos": (0.5, 0.45),
                "features": [
                    ("Concurrent Lecture Supervision", "Monitors 18 simultaneous university lectures with live auto-incrementing headcounts.", COLOR_CYAN),
                    ("Grand University Assemblies", "344 scholars verified in Mahakal Central Auditorium Universal Human Values assembly.", COLOR_EMERALD),
                    ("Dynamic Session State", "Visual state chips differentiating active 'In Progress' sessions from completed 'Marked' classes.", COLOR_BLUE),
                    ("Direct Drill-Down", "Single tap allows administrators to view session details or open historical attendance records.", COLOR_PURPLE)
                ],
                "specs": [("HEADCOUNT", "344 Scholars Verified"), ("CONCURRENCY", "18 Live Sessions"), ("VENUE", "Mahakal Auditorium")],
                "speech": "Administrators supervise concurrent classes in real time, inspecting live headcount counters for grand auditorium assemblies and departmental laboratory sessions.",
                "caption": "Step 03: Faculty Live Feed — Concurrent lecture oversight and auditorium headcount verification."
            },
            {
                "type": "mockup",
                "module": "ADMIN // BROADCAST ALERTS",
                "action_badge": "LIVE ACTION: Dispatch Alert to ALL",
                "title": "Role Broadcast Center & Campus Commands Hub",
                "sub": "Multi-tier targeted messaging engine dispatching instant push notifications to any campus role.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794980133502_4bfb2586.jpg').convert('RGB'),
                "touch_pos": (0.5, 0.63),
                "features": [
                    ("Multi-Audience Targeting", "Dispatch alerts to All Users, Students, Teachers, or Campus Visitors with one tap.", COLOR_PURPLE),
                    ("Granular Channels", "Categories for Alert, Academic announcements, Campus updates, Security notices, and Attendance.", COLOR_BLUE),
                    ("Real-Time Push Relay", "Delivers notifications instantly to mobile status bars via high-speed WebSocket push relays.", COLOR_EMERALD),
                    ("Campus Commands Hub", "Quick shortcuts to Add Faculty, Add Student, Academic Tree, and institutional audit reports.", COLOR_GOLD)
                ],
                "specs": [("DISPATCH", "Sub-50ms Push Delivery"), ("AUDIENCE", "All Roles / Targeted"), ("CHANNELS", "Academic, Security, System")],
                "speech": "The broadcast alert hub enables administrators to dispatch targeted push notifications to specific roles or the entire campus across academic, campus, security, and attendance channels.",
                "caption": "Step 04: Role Broadcast Center — Multi-tier targeted announcements, emergency alerts, and push dispatching."
            },
            {
                "type": "mockup",
                "module": "ADMIN // VISITOR CLEARANCE",
                "action_badge": "LIVE ACTION: Reviewing Guest Directory",
                "title": "Campus Visitors Directory & Turnstile Clearance",
                "sub": "Institutional visitor management, pass approval pipeline, and perimeter gate turnstile permissions.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794979312275_cdff49e4.jpg').convert('RGB'),
                "touch_pos": (0.85, 0.11),
                "features": [
                    ("Verified Guest Directory", "Listing of campus visitors with serialized pass numbers (#VIS-20261115-0002) and photos.", COLOR_EMERALD),
                    ("Visit Categorization", "Tracks visit slots for Academic Visits, Faculty Interviews, and Institutional Delegations.", COLOR_BLUE),
                    ("Approval Status Pipeline", "Real-time filters for Registered, Approved, and Checked-In guests with gate permissions.", COLOR_PURPLE),
                    ("Pre-Registration Action", "Dedicated shortcut (+ PRE-REG) to enroll incoming institutional dignitaries and guest lecturers.", COLOR_GOLD)
                ],
                "specs": [("PASS ID", "#VIS-20261115-0002"), ("STATUS", "APPROVED"), ("GATE ACCESS", "Perimeter Turnstile Cleared")],
                "speech": "The visitor management directory lets administrators inspect guest passes, verify arrival slots, and approve facial turnstile clearances for campus perimeter gates.",
                "caption": "Step 05: Visitors Directory — Campus guest management, pass approvals, and physical turnstile clearances."
            },
            {
                "type": "mockup",
                "module": "ADMIN // ARCHIVE AUDIT",
                "action_badge": "LIVE ACTION: Opening Session Archive",
                "title": "Institutional Attendance Archive & Roster Audit",
                "sub": "University-wide verified session logs, attendance compliance rates, and audit reports.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794911167512_81f4c79b.jpg').convert('RGB'),
                "touch_pos": (0.40, 0.76),
                "features": [
                    ("Comprehensive Session History", "Monthly breakdown of verified class sessions with 89% institutional compliance.", COLOR_BLUE),
                    ("Session Details & Headcounts", "Detailed logs for Universal Human Values (344/383, 90%) and Major Project sessions.", COLOR_EMERALD),
                    ("Full Roster Inspection", "Inspects verified student lists with timestamps, camera node IDs, and attendance states.", COLOR_PURPLE),
                    ("PDF Report Verification", "Direct button to review and verify official stamped PDF attendance documents.", COLOR_GOLD)
                ],
                "specs": [("AVG RATE", "89% Compliance"), ("PRESENT", "349 Scholars"), ("FINALIZED", "100% Completed")],
                "speech": "The admin attendance archive provides institutional transparency, allowing university officers to audit student attendance rosters and export certified reports.",
                "caption": "Step 06: Attendance Archive — University-wide attendance audit logs, rosters, and compliance reports."
            },
            {
                "type": "mockup",
                "module": "ADMIN // PRIVACY & AUDIT LOGS",
                "action_badge": "LIVE ACTION: Inspecting Biometric Audit Log",
                "title": "Biometric Consent & Audit Log Privacy Controls",
                "sub": "Regulatory compliance controls restricted strictly to the administrator role.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794911186088_fffccd8d.jpg').convert('RGB'),
                "touch_pos": (0.5, 0.85),
                "features": [
                    ("Biometric Audit Log", "Inspects live facial verification timestamps, match confidence percentages, and gate node logs.", COLOR_PURPLE),
                    ("Biometric Data Consent", "Admin-level toggle regulating AI edge camera processing and privacy compliance.", COLOR_BLUE),
                    ("Instant Scan Push Alerts", "Configures real-time push notification broadcasts when attendance scans occur.", COLOR_EMERALD),
                    ("Restricted RBAC Access", "Hidden from Student, Teacher, and Visitor roles; accessible exclusively by administrators.", COLOR_GOLD)
                ],
                "specs": [("PRIVACY", "Strict Role-Restricted RBAC"), ("AUDIT LOGS", "AI Facial Verification Logs"), ("CONSENT", "Edge Camera Processing")],
                "speech": "Strict privacy safeguards are enforced: biometric consent toggles and facial recognition audit logs are restricted exclusively to administrators for compliance and governance.",
                "caption": "Step 07: Privacy & Biometric Controls — Edge camera consent, biometric audit logs, and security controls."
            }
        ]
    elif role_key == "student":
        role_title = "Student"
        output_filename = "Pratyaksh_Student_Role_Walkthrough.mp4"
        scenes = [
            {
                "type": "intro",
                "speech": "Welcome to the Pratyaksh Student Role demonstration for Dev Sanskriti Vishwavidyalaya. We will now explore scholar login, class timetables, biometric attendance verification, and digital campus credentials.",
                "caption": "Pratyaksh Student Role: Personalized Timetable, Attendance Records & Smart Campus Pass."
            },
            {
                "type": "mockup",
                "module": "STUDENT // AUTHENTICATION",
                "action_badge": "LIVE ACTION: Sign In as Student",
                "title": "Scholar Login & Enrollment Authentication",
                "sub": "Secure student sign-in using university enrollment roll numbers and institutional credentials.",
                "screen_img": render_login_screen("student", "2525200", "••••••••••••"),
                "touch_pos": (0.5, 0.56),
                "features": [
                    ("Scholar Roll Identifier", "Students log in directly using their official DSVV enrollment roll number (2525200).", COLOR_BLUE),
                    ("Default Scholar Security", "Institutional default password (dsvv@123#) with mandatory prompt for password reset.", COLOR_PURPLE),
                    ("Role Validation", "Locks student view to scholar-specific views: Timetable, Attendance Logs, and ID Pass.", COLOR_EMERALD),
                    ("Instant Session Token", "Authorizes student mobile devices for push alerts and encrypted timetable synchronization.", COLOR_GOLD)
                ],
                "specs": [("ROLL NO", "2525200"), ("AUTH", "University Roll Credentials"), ("DEFAULT PASS", "dsvv@123#")],
                "speech": "Scholars log in using their university enrollment roll number and default institutional password, with immediate guidance for password reset and biometric enrollment.",
                "caption": "Step 01: Student Authentication — Secure scholar sign-in using university enrollment roll numbers."
            },
            {
                "type": "mockup",
                "module": "STUDENT // TIMETABLE",
                "action_badge": "LIVE ACTION: Inspecting Class Schedule",
                "title": "Personalized Class Timetable & Room Routing",
                "sub": "Structured chronological schedule displaying lecture timings, assigned labs, and faculty rooms.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794916194583_ecf3b419.png').convert('RGB'),
                "touch_pos": (0.5, 0.23),
                "features": [
                    ("Chronological Daily Schedule", "Classes ordered by start time: 15:00-16:00 Class Attendance, 09:00-10:00 Lab 204.", COLOR_BLUE),
                    ("Facility Location Tags", "Distinct location chips: Narendra Computing Lab (MCA Lab), Lab 204, Pragyeshwar Mahakal.", COLOR_EMERALD),
                    ("Program Details", "Curriculum breakdown displaying MCA semester - 3 and Department of Computer Sciences.", COLOR_PURPLE),
                    ("Live Sync", "Real-time updates dynamically reflecting lecture time changes or room reassignments.", COLOR_GOLD)
                ],
                "specs": [("TIMETABLE", "Chronological Class Order"), ("FACILITIES", "Narendra MCA Lab / Lab 204"), ("PROGRAM", "MCA Semester 3")],
                "speech": "The student class schedule provides a chronological daily timetable with precise start and end times, guiding scholars to assigned computer labs and lecture halls across campus.",
                "caption": "Step 02: Class Timetable & Schedule — Chronological daily lectures, lab routing, and instructor timing."
            },
            {
                "type": "mockup",
                "module": "STUDENT // ATTENDANCE LOG",
                "action_badge": "LIVE ACTION: Verifying Attendance Record",
                "title": "Transparent Biometric Attendance Records",
                "sub": "Personal verified session history with timestamps, verified present badges, and zero proxy.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794916194578_e49f6201.png').convert('RGB'),
                "touch_pos": (0.85, 0.24),
                "features": [
                    ("Verified Record Log", "Transparent log of personal sessions: MCA semester - 3 (Prabhat Pheri, Academic Dept).", COLOR_BLUE),
                    ("Verified Status Badge", "Green 'Present' verification badge confirming biometric face recognition match.", COLOR_EMERALD),
                    ("Exact Clock Timestamp", "Stamped with exact date and time (2026-10-11 • 05:30 - 07:30) for dispute-free auditing.", COLOR_PURPLE),
                    ("Zero Manual Proxy", "Anti-spoofing liveness ensures students are physically present before attendance is logged.", COLOR_GOLD)
                ],
                "specs": [("STATUS", "PRESENT Verified"), ("TIME", "05:30 - 07:30"), ("DISPUTES", "Zero Manual Proxy")],
                "speech": "In My Attendance, students have full transparency into their verified biometric records, confirming when their attendance was recorded with official Present timestamps.",
                "caption": "Step 03: Verified Attendance History — Personal attendance records, verified status badges, and zero proxy."
            },
            {
                "type": "mockup",
                "module": "STUDENT // DIGITAL ID",
                "action_badge": "LIVE ACTION: Viewing Student Identity Card",
                "title": "Official DSVV Student Digital Identity Card",
                "sub": "Official institutional student credential with verified roll number, photograph, and motto.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794911234247_3be10030.jpg').convert('RGB'),
                "touch_pos": (0.78, 0.58),
                "features": [
                    ("Official Identity Card", "Displays Dev Sanskriti Vishwavidyalaya seal, student name (Abhishek Maurya), and photo.", COLOR_GOLD),
                    ("Academic Credentials", "Lists Course: Master of Computer Application (Data Science), Roll No: 2525200, Validity 2025-2027.", COLOR_BLUE),
                    ("Institutional Motto", "Embossed university motto 'ज्ञानं ब्रह्म' (Knowledge is Supreme) with active credential status.", COLOR_PURPLE),
                    ("Dynamic QR Pass", "Tap 'QR Pass' to reveal scannable encrypted barcode for campus turnstiles and library checkouts.", COLOR_EMERALD)
                ],
                "specs": [("SCHOLAR", "Abhishek Maurya"), ("PROGRAM", "MCA (Data Science)"), ("ROLL NO", "2525200")],
                "speech": "Each scholar is issued an official Dev Sanskriti Vishwavidyalaya digital student card with course details, roll number, university seal, and an encrypted QR pass.",
                "caption": "Step 04: Official Student Identity Card — Institutional student credential with authenticated QR pass."
            },
            {
                "type": "mockup",
                "module": "STUDENT // CAMPUS QR",
                "action_badge": "LIVE ACTION: Tapping Scan QR",
                "title": "Campus QR Network & Mutual Peer Connections",
                "sub": "Interactive turnstile access and mutual campus networking tool connecting scholars and faculty.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794911176990_ec4015ee.jpg').convert('RGB'),
                "touch_pos": (0.28, 0.18),
                "features": [
                    ("Dual QR Operations", "Option A: SCAN QR to check in at gates; Option B: VIEW MY QR to display credentials.", COLOR_BLUE),
                    ("Mutual Connections", "Tap 'Connections' to view verified classmates, instructors, and campus administrators.", COLOR_PURPLE),
                    ("Perimeter Clearance", "Instant cryptographic token verification at campus turnstiles and departmental checkpoints.", COLOR_EMERALD),
                    ("High-Precision Scanner", "Hardware camera scanner with autofocus and instant visual feedback on verified match.", COLOR_GOLD)
                ],
                "specs": [("NETWORK", "Campus-Wide QR Mesh"), ("ACTIONS", "Scan QR & View My QR"), ("CLEARANCE", "Turnstile & Peer Verified")],
                "speech": "The campus QR network allows students to scan turnstiles, check in at dining halls, and establish verified mutual connections with fellow classmates and faculty.",
                "caption": "Step 05: Campus QR Network — Scan gate turnstiles, dining halls, and establish mutual connections."
            },
            {
                "type": "mockup",
                "module": "STUDENT // PROFILE",
                "action_badge": "LIVE ACTION: Configuring Push Alerts",
                "title": "Student Profile & Push Notification Preferences",
                "sub": "Comprehensive scholar records, primary facial enrollment status, and push alerts.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794911237343_2bf1f63a.jpg').convert('RGB'),
                "touch_pos": (0.85, 0.61),
                "features": [
                    ("Institutional Records", "Verified university email (abhishekbreeza@gmail.com) and Department of Computer Sciences.", COLOR_BLUE),
                    ("Instant Scan Push Alerts", "Toggle push notifications to receive real-time alerts whenever a campus camera logs attendance.", COLOR_EMERALD),
                    ("Security Password & PIN", "Allows students to reset their default password and maintain secure personal credentials.", COLOR_PURPLE),
                    ("Biometric Status", "Confirms master face vector enrollment status for automated hands-free gate entry.", COLOR_GOLD)
                ],
                "specs": [("EMAIL", "abhishekbreeza@gmail.com"), ("ALERTS", "Instant Scan Push Active"), ("ENROLLMENT", "Master Key Enrolled")],
                "speech": "In their profile, students can inspect academic enrollment details, configure instant push alerts for camera scans, and manage account security.",
                "caption": "Step 06: Student Profile & Notifications — Academic records, instant scan push alerts, and security settings."
            }
        ]
    elif role_key == "visitor":
        role_title = "Visitor / Guest"
        output_filename = "Pratyaksh_Visitor_Role_Walkthrough.mp4"
        scenes = [
            {
                "type": "intro",
                "speech": "Welcome to the Pratyaksh Visitor and Guest Role demonstration. We will now walk through self-service gate pass pre-registration, facial turnstile enrollment, digital pass issuance, and campus access.",
                "caption": "Pratyaksh Visitor Role: Self-Service Pre-Registration, Facial Turnstile Pass & Guest Access."
            },
            {
                "type": "mockup",
                "module": "VISITOR // PRE-REGISTRATION",
                "action_badge": "LIVE ACTION: Tapping Pre-Register Here",
                "title": "Visitor Portal & Self-Service Gate Pass Launch",
                "sub": "Frictionless guest onboarding portal for campus visitors, interview candidates, and dignitaries.",
                "screen_img": render_login_screen("others", "visitor@example.com", "••••••••••••"),
                "touch_pos": (0.65, 0.65),
                "features": [
                    ("Guest Role Tab", "Selecting the Visitor tab enables specialized guest authentication and pre-registration links.", COLOR_BLUE),
                    ("Pre-Registration CTA", "New visitors tap 'Pre-Register Here' to launch the 3-step digital gate pass application.", COLOR_PURPLE),
                    ("Server Connectivity", "Ensures sub-15ms connection to the campus perimeter security server before enrollment.", COLOR_CYAN),
                    ("Seamless Self-Service", "Enables guests to complete clearance before arriving on campus, avoiding physical lines.", COLOR_GOLD)
                ],
                "specs": [("GATE ACCESS", "Pre-Arrival Registration"), ("ONBOARDING", "3-Step Wizard"), ("WAIT TIME", "Zero Physical Queue")],
                "speech": "Guests visiting the campus select the Visitor tab on the login screen and tap the Pre-Registration link to begin the three-step digital pass application.",
                "caption": "Step 01: Visitor Portal Landing — Self-service gate pass pre-registration launch for campus visitors."
            },
            {
                "type": "mockup",
                "module": "VISITOR // BIOMETRIC CAPTURE",
                "action_badge": "LIVE ACTION: Tapping Take Selfie",
                "title": "3-Step Pre-Registration: Personal Info & Biometrics",
                "sub": "In-app selfie photo capture extracting deep 1536-D face vectors for automated turnstiles.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794916194585_f4ef00fe.png').convert('RGB'),
                "touch_pos": (0.32, 0.50),
                "features": [
                    ("3-Step Guided Wizard", "Step 1: Profile personal info -> Step 2: Visit Slot -> Step 3: Security Clearance.", COLOR_CYAN),
                    ("Facial Photo Capture", "Take Selfie or Upload Photo enables hands-free facial verification at campus perimeter gates.", COLOR_EMERALD),
                    ("Contact Records", "Collects visitor full name (Dr. Rajesh Sharma), email identifier, and mobile number.", COLOR_BLUE),
                    ("Edge AI Processing", "Extracts L2-normalized 1536-dimensional face embedding for turnstile matching.", COLOR_GOLD)
                ],
                "specs": [("STEP", "1 of 3: Profile & Photo"), ("BIOMETRICS", "In-App Selfie Extraction"), ("VECTORS", "1536-D Face Embedding")],
                "speech": "In Step One, visitors provide personal information and capture a live selfie, extracting a deep facial vector to enable hands-free entry at campus turnstiles.",
                "caption": "Step 02: Facial Photo Capture — Self-service biometric selfie enrollment for automated gate turnstiles."
            },
            {
                "type": "mockup",
                "module": "VISITOR // PASS APPROVAL",
                "action_badge": "LIVE ACTION: Pass Verified & Approved",
                "title": "Visit Slot, Purpose & Pass Approval Status",
                "sub": "Security verification approving guest pass with unique serialized identification badge.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794979312275_cdff49e4.jpg').convert('RGB'),
                "touch_pos": (0.5, 0.34),
                "features": [
                    ("Serialized Pass Number", "Issues unique official pass ID: #VIS-20261115-0002 linked to visitor biometrics.", COLOR_EMERALD),
                    ("Visit Categorization", "Specifies visit reason (Faculty Interview, Academic Visit) and scheduled arrival slot.", COLOR_BLUE),
                    ("Security Approval State", "Green 'APPROVED' badge indicates pass has been authenticated by campus security officers.", COLOR_PURPLE),
                    ("Turnstile Permission", "Transfers cryptographic clearance token to turnstile edge cameras for hands-free entry.", COLOR_GOLD)
                ],
                "specs": [("PASS NO", "#VIS-20261115-0002"), ("STATUS", "APPROVED"), ("PURPOSE", "Faculty Interview / Nov 15")],
                "speech": "After selecting the visit purpose and scheduled arrival slot, security approves the request, generating a unique serialized digital visitor pass with verified turnstile clearance.",
                "caption": "Step 03: Visit Slot & Pass Approval — Serialized pass generation with authorized turnstile entry clearance."
            },
            {
                "type": "mockup",
                "module": "VISITOR // TURNSTILE QR PASS",
                "action_badge": "LIVE ACTION: Viewing Visitor QR Pass",
                "title": "Digital Turnstile QR Pass & Mutual Networking",
                "sub": "Scannable gate QR code for physical turnstiles, dining facilities, and host networking.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794911176990_ec4015ee.jpg').convert('RGB'),
                "touch_pos": (0.72, 0.18),
                "features": [
                    ("Verified Campus Pass", "Displays authenticated visitor QR pass ready for turnstile scanners and security guards.", COLOR_BLUE),
                    ("Cross-Role Mutual Networking", "Enables guests to scan and connect with host professors, faculty departments, or students.", COLOR_PURPLE),
                    ("Instant Turnstile Unlock", "Triggering the turnstile QR scan activates motorized gates in under 200 milliseconds.", COLOR_EMERALD),
                    ("Encrypted Offline Display", "Pass barcode is cached securely on the device, ensuring display even without cellular signal.", COLOR_GOLD)
                ],
                "specs": [("TURNSTILE", "Sub-200ms Gate Response"), ("BARCODE", "Dynamic Encrypted QR"), ("NETWORKING", "Host & Visitor Connect")],
                "speech": "Visitors access an authenticated digital QR pass, granting seamless entry through campus security turnstiles and enabling mutual connection with their host.",
                "caption": "Step 04: Digital Turnstile QR Pass — Seamless perimeter gate clearance and authenticated host networking."
            },
            {
                "type": "mockup",
                "module": "VISITOR // PROFILE & LOGISTICS",
                "action_badge": "LIVE ACTION: Inspecting Visitor Profile",
                "title": "Visitor Profile & Campus Access Logistics",
                "sub": "Guest profile management, emergency contact details, and institutional Wi-Fi access.",
                "screen_img": Image.open('/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794911210179_1c211db2.jpg').convert('RGB'),
                "touch_pos": (0.5, 0.86),
                "features": [
                    ("Guest Contact Records", "Displays registered email, contact phone number, and official host department.", COLOR_BLUE),
                    ("Campus Amenities", "Provides temporary access to campus guest Wi-Fi and directional navigation maps.", COLOR_EMERALD),
                    ("Emergency Contacts", "One-tap direct dial to university campus security control center in case of assistance.", COLOR_PURPLE),
                    ("Sign Out & Deactivation", "Safely invalidates visitor credentials upon conclusion of the scheduled campus visit.", COLOR_ROSE)
                ],
                "specs": [("WI-FI ACCESS", "DSVV-Guest Secure"), ("SECURITY", "24/7 Control Room Direct"), ("PASS EXPIRY", "End of Visit Slot")],
                "speech": "The visitor portal delivers institutional security, frictionless turnstile access, and transparent guest tracking across Dev Sanskriti Vishwavidyalaya.",
                "caption": "Step 05: Visitor Profile & Security Controls — Verified guest records, emergency contacts, and safe campus access."
            }
        ]
        
    # Audio Synthesis with edge_tts (en-IN-PrabhatNeural)
    print(f">>> Synthesizing neural voice narration for {role_title}...")
    scene_durations = []
    wav_files = []
    
    for s_idx, scene in enumerate(scenes):
        s_wav = os.path.join(role_dir, f"s_{s_idx:02d}.wav")
        s_mp3 = os.path.join(role_dir, f"s_{s_idx:02d}.mp3")
        
        comm = edge_tts.Communicate(scene["speech"], 'en-IN-PrabhatNeural', rate='+2%')
        await comm.save(s_mp3)
        
        subprocess.run([
            'ffmpeg', '-y', '-i', s_mp3,
            '-af', 'highpass=f=60, acompressor=threshold=-15dB:ratio=2.5:attack=15:release=200, volume=1.15',
            s_wav
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        
        res = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=noprint_wrappers=1:nokey=1', s_wav], stdout=subprocess.PIPE, text=True)
        dur = float(res.stdout.strip())
        scene_dur = dur + 1.2
        scene_durations.append(scene_dur)
        wav_files.append((s_wav, dur, scene_dur))
        print(f"  Scene {s_idx + 1:02d}: speech = {dur:.2f}s, scene = {scene_dur:.2f}s")
        
    total_dur = sum(scene_durations)
    print(f"Total {role_title} Video Duration: {total_dur:.2f}s ({total_dur/60:.2f} min)")
    
    # Concatenate voiceover track with silence padding
    concat_list = os.path.join(role_dir, "concat.txt")
    padded_wavs = []
    for idx, (s_wav, sp_dur, sc_dur) in enumerate(wav_files):
        pad_wav = os.path.join(role_dir, f"pad_{idx:02d}.wav")
        silence_dur = max(0.1, sc_dur - sp_dur)
        subprocess.run([
            'ffmpeg', '-y', '-i', s_wav,
            '-af', f'apad=pad_dur={silence_dur}',
            pad_wav
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        padded_wavs.append(pad_wav)
        
    with open(concat_list, 'w') as f:
        for p in padded_wavs:
            f.write(f"file '{p}'\n")
            
    narration_full = os.path.join(role_dir, "narration_full.wav")
    subprocess.run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', concat_list, '-c', 'copy', narration_full], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    # Ambient Music Generation
    sr = 44100
    t = np.linspace(0, total_dur + 5.0, int(sr * (total_dur + 5.0)), endpoint=False)
    c_tones = np.sin(2 * np.pi * 130.81 * t) * 0.12 + np.sin(2 * np.pi * 196.00 * t) * 0.10 + np.sin(2 * np.pi * 261.63 * t) * 0.08 + np.sin(2 * np.pi * 329.63 * t) * 0.06
    a_tones = np.sin(2 * np.pi * 110.00 * t) * 0.12 + np.sin(2 * np.pi * 164.81 * t) * 0.10 + np.sin(2 * np.pi * 220.00 * t) * 0.08 + np.sin(2 * np.pi * 261.63 * t) * 0.06
    lfo = 0.5 + 0.5 * np.sin(2 * np.pi * 0.15 * t)
    ambient_signal = (c_tones * lfo + a_tones * (1.0 - lfo)) * 0.18
    fade_len = int(sr * 2.0)
    ambient_signal[:fade_len] *= np.linspace(0, 1, fade_len)
    ambient_signal[-fade_len:] *= np.linspace(1, 0, fade_len)
    
    ambient_wav = os.path.join(role_dir, "ambient.wav")
    audio_int16 = (ambient_signal * 32767).astype(np.int16)
    with wave.open(ambient_wav, 'w') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(audio_int16.tobytes())
        
    master_audio = os.path.join(role_dir, "master_audio.wav")
    subprocess.run([
        'ffmpeg', '-y', '-i', narration_full, '-i', ambient_wav,
        '-filter_complex', '[0:a]volume=1.0[v];[1:a]volume=0.10[m];[v][m]amix=inputs=2:duration=first:dropout_transition=2',
        '-c:a', 'pcm_s16le', master_audio
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    # Pre-render base frames
    print(">>> Pre-rendering base slide frames...")
    base_images = []
    total_scenes = len(scenes)
    for idx, sc in enumerate(scenes):
        if sc["type"] == "intro":
            base_im = render_title_frame(role_key, role_title)
        else:
            base_im = render_role_frame(sc, idx + 1, total_scenes, role_title)
        base_images.append(base_im)
        
    # Launch FFmpeg Encoder
    final_output_path = os.path.join(WORKSPACE, output_filename)
    total_frames = int(round(total_dur * 30))
    print(f"\n>>> Streaming {total_frames} frames to FFmpeg encoder...")
    
    ffmpeg_cmd = [
        'ffmpeg', '-y',
        '-f', 'rawvideo',
        '-vcodec', 'rawvideo',
        '-s', '1920x1080',
        '-pix_fmt', 'rgb24',
        '-r', '30',
        '-i', '-',
        '-i', master_audio,
        '-c:v', 'libx264',
        '-preset', 'fast',
        '-crf', '18',
        '-pix_fmt', 'yuv420p',
        '-c:a', 'aac',
        '-b:a', '192k',
        '-shortest',
        '-movflags', '+faststart',
        final_output_path
    ]
    
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    global_frame = 0
    w, h = 1920, 1080
    
    for s_idx, (sc, s_dur, base_im) in enumerate(zip(scenes, scene_durations, base_images)):
        num_scene_frames = int(round(s_dur * 30))
        sub_text = sc["caption"]
        
        for f_idx in range(num_scene_frames):
            frame_im = base_im.copy()
            draw = ImageDraw.Draw(frame_im)
            progress = (global_frame + f_idx) / float(total_frames)
            draw_bottom_bar(draw, w, h, sub_text, progress)
            proc.stdin.write(frame_im.tobytes())
            
        global_frame += num_scene_frames
        print(f"  Streamed {s_idx + 1:02d}/{total_scenes:02d} ({num_scene_frames} frames) | Total: {global_frame}/{total_frames}")
        
    proc.stdin.close()
    proc.wait()
    
    if proc.returncode != 0:
        err = proc.stderr.read().decode('utf-8')
        print(f"FFmpeg Error: {err}")
        sys.exit(1)
        
    print(f"SUCCESS: Created {final_output_path} ({total_dur:.2f}s)")
    return final_output_path

async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--role', default='all', choices=['admin', 'teacher', 'student', 'visitor', 'all'])
    args = parser.parse_args()
    
    roles = ['teacher', 'admin', 'student', 'visitor'] if args.role == 'all' else [args.role]
    for r in roles:
        await build_single_role_video(r)
        
    print("\n" + "=" * 70)
    print("ALL DEDICATED ROLE VIDEOS GENERATED SUCCESSFULLY!")
    print("=" * 70)

if __name__ == '__main__':
    asyncio.run(main())
