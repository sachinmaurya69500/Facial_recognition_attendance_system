import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs('scripts/video_temp/test_frames', exist_ok=True)

font_bold_huge = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 54)
font_bold_large = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32)
font_bold_med = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
font_bold_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 14)
font_regular_large = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22)
font_regular_med = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 17)
font_regular_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)

def draw_top_bar(draw, w, scene_num, total_scenes):
    draw.rectangle([(0, 0), (w, 50)], fill=(15, 23, 42))
    draw.line([(0, 50), (w, 50)], fill=(30, 41, 59), width=1)
    draw.text((36, 15), "DEV SANSKRITI VISHWAVIDYALAYA, HARIDWAR  •  प्रत्यक्ष (PRATYAKSH)", fill=(245, 158, 11), font=font_bold_small)
    draw.text((w - 420, 15), f"● SCENE {scene_num:02d}/{total_scenes:02d}  •  PRODUCTION AI PLATFORM", fill=(16, 185, 129), font=font_bold_small)

def draw_bottom_bar(draw, w, h, subtitle, progress):
    # Subtitle bar
    sub_w, sub_h = 1600, 52
    sub_x = (w - sub_w) // 2
    sub_y = h - 74
    draw.rounded_rectangle([(sub_x, sub_y), (sub_x + sub_w, sub_y + sub_h)], radius=14, fill=(15, 23, 42), outline=(51, 65, 85), width=1)
    
    # Calculate subtitle position centered
    bbox = draw.textbbox((0, 0), subtitle, font=font_regular_med)
    text_w = bbox[2] - bbox[0]
    draw.text((sub_x + (sub_w - text_w) // 2, sub_y + 14), subtitle, fill=(241, 245, 249), font=font_regular_med)
    
    # Bottom progress bar
    draw.rectangle([(0, h - 6), (w, h)], fill=(30, 41, 59))
    prog_w = int(w * progress)
    if prog_w > 0:
        draw.rectangle([(0, h - 6), (prog_w, h)], fill=(59, 130, 246))

def render_intro():
    w, h = 1920, 1080
    im = Image.new('RGB', (w, h), color=(10, 15, 28))
    draw = ImageDraw.Draw(im)
    draw_top_bar(draw, w, 1, 11)
    
    # Center hero card
    card_x, card_y, card_w, card_h = 160, 90, 1600, 880
    draw.rounded_rectangle([(card_x, card_y), (card_x + card_w, card_y + card_h)], radius=24, fill=(17, 24, 39), outline=(30, 41, 59), width=2)
    
    # Institution Pill
    draw.rounded_rectangle([(w//2 - 280, card_y + 50), (w//2 + 280, card_y + 90)], radius=20, fill=(30, 58, 138), outline=(59, 130, 246), width=1)
    inst_text = "DEV SANSKRITI VISHWAVIDYALAYA • SHANTIKUNJ, HARIDWAR"
    bbox = draw.textbbox((0, 0), inst_text, font=font_bold_small)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 62), inst_text, fill=(191, 219, 254), font=font_bold_small)
    
    # Main Title
    title = "प्रत्यक्ष  PRATYAKSH"
    bbox = draw.textbbox((0, 0), title, font=font_bold_huge)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 120), title, fill=(248, 250, 252), font=font_bold_huge)
    
    sub = "Enterprise AI Facial Recognition Attendance & Smart Campus Infrastructure"
    bbox = draw.textbbox((0, 0), sub, font=font_regular_large)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 200), sub, fill=(148, 163, 184), font=font_regular_large)
    
    tagline = "ज्ञानं ब्रह्म  •  Sub-Second Biometric Telemetry  •  4 Seamless Institutional Roles"
    bbox = draw.textbbox((0, 0), tagline, font=font_bold_med)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 245), tagline, fill=(245, 158, 11), font=font_bold_med)
    
    # 4 Metric Cards
    metrics = [
        ("99.78%", "Biometric Accuracy", "FaceNet/InsightFace 1536-D Cosine Metric", (16, 185, 129)),
        ("< 180 ms", "Verification Speed", "GPU/NPU Edge Turnstile Response", (59, 130, 246)),
        ("4 Roles", "Institutional Ecosystem", "Admin, Faculty, Student & Visitor", (168, 85, 247)),
        ("Zero Proxy", "Anti-Spoofing & Liveness", "Passive RGB Liveness & Telemetry", (245, 158, 11))
    ]
    
    grid_y = card_y + 320
    col_w = 340
    gap = 40
    start_x = card_x + (card_w - (4 * col_w + 3 * gap)) // 2
    
    for i, (val, label, desc, color) in enumerate(metrics):
        cx = start_x + i * (col_w + gap)
        draw.rounded_rectangle([(cx, grid_y), (cx + col_w, grid_y + 220)], radius=16, fill=(15, 23, 42), outline=(30, 41, 59), width=2)
        # Top color accent
        draw.rounded_rectangle([(cx, grid_y), (cx + col_w, grid_y + 6)], radius=3, fill=color)
        
        # Value
        bbox = draw.textbbox((0, 0), val, font=font_bold_huge)
        draw.text((cx + (col_w - (bbox[2]-bbox[0]))//2, grid_y + 35), val, fill=color, font=font_bold_huge)
        
        # Label
        bbox = draw.textbbox((0, 0), label, font=font_bold_med)
        draw.text((cx + (col_w - (bbox[2]-bbox[0]))//2, grid_y + 115), label, fill=(241, 245, 249), font=font_bold_med)
        
        # Desc
        bbox = draw.textbbox((0, 0), desc, font=font_regular_small)
        draw.text((cx + (col_w - (bbox[2]-bbox[0]))//2, grid_y + 160), desc, fill=(148, 163, 184), font=font_regular_small)
        
    # Technical Stack Badges
    badges = ["FastAPI Async Backend", "PostgreSQL 16 + pgvector", "Expo React Native 52", "Redis Token Caching", "Docker Containerized", "Role-Based JWT Security"]
    badge_y = card_y + 600
    total_badge_w = sum(len(b) * 11 + 36 for b in badges)
    bx = card_x + (card_w - total_badge_w) // 2
    for b in badges:
        bw = len(b) * 11 + 36
        draw.rounded_rectangle([(bx, badge_y), (bx + bw, badge_y + 42)], radius=10, fill=(30, 41, 59), outline=(51, 65, 85), width=1)
        draw.text((bx + 18, badge_y + 11), b, fill=(226, 232, 240), font=font_bold_small)
        bx += bw + 14
        
    # Bottom callout
    callout = "COMPREHENSIVE END-TO-END APPLICATION WALKTHROUGH & AUDIT DEMONSTRATION"
    bbox = draw.textbbox((0, 0), callout, font=font_bold_small)
    draw.text((w//2 - (bbox[2]-bbox[0])//2, card_y + 700), callout, fill=(148, 163, 184), font=font_bold_small)
    
    draw_bottom_bar(draw, w, h, "Welcome to Pratyaksh: Enterprise AI Facial Recognition Attendance & Smart Campus Platform.", 0.05)
    im.save('scripts/video_temp/test_frames/scene_01_intro.png')
    print('Intro frame generated!')

render_intro()
