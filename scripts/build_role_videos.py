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

# Workspace and Paths
WORKSPACE = '/home/aman-/web_world/face_recognition_attendance_system'
TEMP_DIR = os.path.join(WORKSPACE, 'scripts/video_temp')
os.makedirs(TEMP_DIR, exist_ok=True)

# Font configurations
FONT_DEVA_BOLD = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf', 44)
FONT_DEVA_MED = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf', 20)
FONT_DEVA_SMALL = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf', 14)

FONT_BOLD_HUGE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 42)
FONT_BOLD_TITLE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32)
FONT_BOLD_LARGE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
FONT_BOLD_MED = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
FONT_BOLD_SMALL = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 13)

FONT_REG_LARGE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
FONT_REG_MED = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
FONT_REG_SMALL = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
FONT_REG_TINY = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 11)

# Color Palette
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
    
    draw.text((36, 15), f"DEV SANSKRITI VISHWAVIDYALAYA  •  PRATYAKSH ({role_title.upper()})", fill=COLOR_GOLD, font=FONT_BOLD_SMALL)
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

def draw_touch_pointer(draw, x, y, pulse=0.0):
    r_outer = int(22 + 6 * pulse)
    draw.ellipse([(x - r_outer, y - r_outer), (x + r_outer, y + r_outer)], outline=(59, 130, 246), width=2)
    r_inner = 12
    draw.ellipse([(x - r_inner, y - r_inner), (x + r_inner, y + r_inner)], fill=(59, 130, 246))
    draw.ellipse([(x - 4, y - 4), (x + 4, y + 4)], fill=(255, 255, 255))

def render_login_screen_for_role(active_role, username, password, hint=""):
    w, h = 400, 869
    im = Image.new('RGB', (w, h), color=(248, 250, 252))
    draw = ImageDraw.Draw(im)
    
    # Status bar
    draw.text((24, 12), "9:41", fill=(15, 23, 42), font=FONT_BOLD_SMALL)
    draw.text((w - 75, 12), "5G  100%", fill=(15, 23, 42), font=FONT_BOLD_SMALL)
    
    # Institution Logo & Header
    draw.rounded_rectangle([(w//2 - 28, 55), (w//2 + 28, 111)], radius=14, fill=(30, 58, 138))
    draw.text((w//2 - 12, 68), "प्र", fill=(255, 255, 255), font=FONT_DEVA_MED)
    
    draw.text((w//2 - 80, 125), "प्रत्यक्ष  PRATYAKSH", fill=(15, 23, 42), font=FONT_BOLD_LARGE)
    draw.text((w//2 - 110, 160), "Dev Sanskriti Vishwavidyalaya, Haridwar", fill=(100, 116, 139), font=FONT_REG_SMALL)
    
    # Role Selection Tabs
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
    
    # Server Connection Status Pill
    draw.rounded_rectangle([(24, input2_y + 85), (w - 24, input2_y + 120)], radius=8, fill=(240, 253, 244), outline=(187, 247, 208), width=1)
    draw.text((38, input2_y + 94), "● Campus AI Server Connected (Latency 14ms)", fill=(22, 101, 52), font=FONT_BOLD_SMALL)
    
    # Sign-In Button
    btn_y = input2_y + 140
    draw.rounded_rectangle([(24, btn_y), (w - 24, btn_y + 50)], radius=12, fill=(37, 99, 235))
    role_display = "Administrator" if active_role == "admin" else "Faculty" if active_role == "teacher" else "Student" if active_role == "student" else "Visitor"
    cta_text = f"Sign In as {role_display}"
    bbox = draw.textbbox((0, 0), cta_text, font=FONT_BOLD_MED)
    tw = bbox[2] - bbox[0]
    draw.text(((w - tw)//2, btn_y + 15), cta_text, fill=(255, 255, 255), font=FONT_BOLD_MED)
    
    # Registration Link for Visitor or Hints
    if active_role == "others":
        reg_y = btn_y + 65
        draw.text((35, reg_y), "Don't have a visitor pass?", fill=(100, 116, 139), font=FONT_REG_SMALL)
        draw.text((210, reg_y), "Pre-Register Here", fill=(37, 99, 235), font=FONT_BOLD_SMALL)
    elif active_role == "student":
        hint_y = btn_y + 65
        draw.rounded_rectangle([(24, hint_y), (w - 24, hint_y + 40)], radius=8, fill=(238, 242, 255))
        draw.text((35, hint_y + 12), "Default Password: dsvv@123# (Reset on login)", fill=(67, 56, 202), font=FONT_BOLD_SMALL)
    else:
        draw.text((w//2 - 95, h - 35), "Protected by DSVV Institutional Security", fill=(148, 163, 184), font=FONT_REG_SMALL)
        
    return im

def render_modified_marking_screen(step=1):
    # Live modification of Class Attendance Session screen
    base_img_path = '/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794980161152_df53e85a.jpg'
    im = Image.open(base_img_path).convert('RGB')
    draw = ImageDraw.Draw(im)
    font_bold = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
    font_huge = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
    
    # Step 1: Student 1 (Aditya Kumar) Present
    if step >= 1:
        # Green Present button
        draw.rounded_rectangle([(295, 329), (364, 361)], radius=8, fill=(16, 185, 129))
        bbox = draw.textbbox((0, 0), "Present", font=font_bold)
        tw = bbox[2] - bbox[0]
        draw.text((295 + (69 - tw)//2, 335), "Present", fill=(255, 255, 255), font=font_bold)
        # Muted Absent button
        draw.rounded_rectangle([(368, 329), (430, 361)], radius=8, fill=(241, 245, 249), outline=(203, 213, 225), width=1)
        bbox = draw.textbbox((0, 0), "Absent", font=font_bold)
        tw = bbox[2] - bbox[0]
        draw.text((368 + (62 - tw)//2, 335), "Absent", fill=(148, 163, 184), font=font_bold)
        
    # Step 2: Student 2 (Anirudh Singh) Present
    if step >= 2:
        draw.rounded_rectangle([(295, 408), (364, 440)], radius=8, fill=(16, 185, 129))
        bbox = draw.textbbox((0, 0), "Present", font=font_bold)
        tw = bbox[2] - bbox[0]
        draw.text((295 + (69 - tw)//2, 414), "Present", fill=(255, 255, 255), font=font_bold)
        draw.rounded_rectangle([(368, 408), (430, 440)], radius=8, fill=(241, 245, 249), outline=(203, 213, 225), width=1)
        bbox = draw.textbbox((0, 0), "Absent", font=font_bold)
        tw = bbox[2] - bbox[0]
        draw.text((368 + (62 - tw)//2, 414), "Absent", fill=(148, 163, 184), font=font_bold)
        
    # Step 3: Student 3 (Ansh Kumar) Present
    if step >= 3:
        draw.rounded_rectangle([(295, 487), (364, 519)], radius=8, fill=(16, 185, 129))
        bbox = draw.textbbox((0, 0), "Present", font=font_bold)
        tw = bbox[2] - bbox[0]
        draw.text((295 + (69 - tw)//2, 493), "Present", fill=(255, 255, 255), font=font_bold)
        draw.rounded_rectangle([(368, 487), (430, 519)], radius=8, fill=(241, 245, 249), outline=(203, 213, 225), width=1)
        bbox = draw.textbbox((0, 0), "Absent", font=font_bold)
        tw = bbox[2] - bbox[0]
        draw.text((368 + (62 - tw)//2, 493), "Absent", fill=(148, 163, 184), font=font_bold)
        
    # Update Present Counter in KPI Box
    present_val = str(step)
    draw.rectangle([(140, 153), (180, 178)], fill=(255, 255, 255))
    draw.text((152, 154), present_val, fill=(16, 185, 129), font=font_huge)
    
    # Update Absent Counter
    absent_val = str(10 - step)
    draw.rectangle([(280, 153), (320, 178)], fill=(255, 255, 255))
    draw.text((292, 154), absent_val, fill=(220, 38, 38), font=font_huge)
    
    # Update Rate
    rate_val = f"{step * 10}%"
    draw.rectangle([(370, 153), (420, 178)], fill=(255, 255, 255))
    draw.text((375, 154), rate_val, fill=(37, 99, 235), font=font_huge)
    
    return im

def render_role_mockup_frame(scene, scene_num, total_scenes, role_title, w=1920, h=1080):
    im = Image.new('RGB', (w, h), color=BG_COLOR)
    draw = ImageDraw.Draw(im)
    draw_top_bar(draw, w, role_title, scene_num, total_scenes)
    
    # Left: Phone Frame
    phone_x, phone_y, phone_w, phone_h = 75, 80, 420, 895
    draw.rounded_rectangle([(phone_x, phone_y), (phone_x + phone_w, phone_y + phone_h)], radius=36, fill=(30, 41, 59), outline=(71, 85, 105), width=3)
    draw.rounded_rectangle([(phone_x + 8, phone_y + 10), (phone_x + phone_w - 8, phone_y + phone_h - 10)], radius=28, fill=INNER_BG)
    
    # Paste mobile screen
    screen_im = scene["screen_img"]
    scr_w = phone_w - 20
    scr_h = phone_h - 26
    screen_resized = screen_im.resize((scr_w, scr_h), Image.Resampling.LANCZOS)
    im.paste(screen_resized, (phone_x + 10, phone_y + 13))
    
    # Draw touch pointer if specified
    if "touch_pos" in scene and scene["touch_pos"]:
        tx, ty = scene["touch_pos"]
        # Map relative touch inside screen to full canvas
        # tx and ty are normalized 0..1 or absolute coords in screen space
        touch_canvas_x = phone_x + 10 + int(tx * scr_w)
        touch_canvas_y = phone_y + 13 + int(ty * scr_h)
        draw_touch_pointer(draw, touch_canvas_x, touch_canvas_y, pulse=scene.get("pulse", 0.5))
        
    # Right: Executive Feature Card
    card_x, card_y, card_w, card_h = 535, 80, 1310, 895
    draw.rounded_rectangle([(card_x, card_y), (card_x + card_w, card_y + card_h)], radius=24, fill=CARD_BG, outline=BORDER_COLOR, width=2)
    
    # Module Tag & Live Action Indicator
    draw.rounded_rectangle([(card_x + 45, card_y + 35), (card_x + 360, card_y + 70)], radius=8, fill=(30, 58, 138), outline=COLOR_BLUE, width=1)
    draw.text((card_x + 60, card_y + 44), scene["module"], fill=COLOR_CYAN, font=FONT_BOLD_SMALL)
    
    draw.rounded_rectangle([(card_x + card_w - 420, card_y + 35), (card_x + card_w - 45, card_y + 70)], radius=8, fill=(6, 78, 59), outline=COLOR_EMERALD, width=1)
    draw.text((card_x + card_w - 400, card_y + 44), f"● {scene['action_badge']}", fill=(167, 243, 208), font=FONT_BOLD_SMALL)
    
    # Title & Subtitle
    draw.text((card_x + 45, card_y + 90), scene["title"], fill=TEXT_WHITE, font=FONT_BOLD_LARGE)
    draw.text((card_x + 45, card_y + 135), scene["sub"], fill=TEXT_MUTED, font=FONT_REG_LARGE)
    
    # 3-4 Structured Feature Highlights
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
        
    # Technical Specs Footer Row inside Card
    tech_y = card_y + card_h - 120
    draw.line([(card_x + 45, tech_y), (card_x + card_w - 45, tech_y)], fill=BORDER_COLOR, width=1)
    
    specs = scene["specs"]
    sp_w = (card_w - 90) // len(specs)
    for i, (k, v) in enumerate(specs):
        sx = card_x + 45 + i * sp_w
        draw.text((sx, tech_y + 18), k, fill=COLOR_CYAN, font=FONT_BOLD_SMALL)
        draw.text((sx, tech_y + 40), v, fill=TEXT_LIGHT, font=FONT_REG_SMALL)
        
    return im

def render_intro_title_card(role_name, role_title, description, icon_text, w=1920, h=1080):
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
    
    # Title
    t_text = f"प्रत्यक्ष  PRATYAKSH: {role_title.upper()}"
    bbox = draw.textbbox((0, 0), t_text, font=FONT_BOLD_HUGE)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 130), t_text, fill=TEXT_WHITE, font=FONT_BOLD_HUGE)
    
    sub = f"Dedicated End-to-End Walkthrough & Live Interactive Feature Demonstration"
    bbox = draw.textbbox((0, 0), sub, font=FONT_REG_LARGE)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 205), sub, fill=TEXT_MUTED, font=FONT_REG_LARGE)
    
    tagline = f"Authentication • Comprehensive Workflows • Live UI Action • Zero Proxy Telemetry"
    bbox = draw.textbbox((0, 0), tagline, font=FONT_BOLD_MED)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 250), tagline, fill=COLOR_GOLD, font=FONT_BOLD_MED)
    
    # 4 Highlights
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

print("Role video builder utilities loaded successfully.")
