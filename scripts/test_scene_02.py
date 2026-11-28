import os
from PIL import Image, ImageDraw, ImageFont

font_deva_bold = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf', 38)
font_bold_huge = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 44)
font_bold_large = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
font_bold_med = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
font_bold_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 13)
font_regular_large = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
font_regular_med = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
font_regular_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)

def draw_top_bar(draw, w, scene_num, total_scenes):
    draw.rectangle([(0, 0), (w, 50)], fill=(15, 23, 42))
    draw.line([(0, 50), (w, 50)], fill=(30, 41, 59), width=1)
    draw.text((36, 15), "DEV SANSKRITI VISHWAVIDYALAYA, HARIDWAR  •  PRATYAKSH (प्रत्यक्ष)", fill=(245, 158, 11), font=font_bold_small)
    draw.text((w - 440, 15), f"● MODULE {scene_num:02d}/{total_scenes:02d}  •  PRODUCTION AI PLATFORM", fill=(16, 185, 129), font=font_bold_small)

def draw_bottom_bar(draw, w, h, subtitle, progress):
    sub_w, sub_h = 1600, 50
    sub_x = (w - sub_w) // 2
    sub_y = h - 70
    draw.rounded_rectangle([(sub_x, sub_y), (sub_x + sub_w, sub_y + sub_h)], radius=14, fill=(15, 23, 42), outline=(51, 65, 85), width=1)
    bbox = draw.textbbox((0, 0), subtitle, font=font_regular_med)
    text_w = bbox[2] - bbox[0]
    draw.text((sub_x + (sub_w - text_w) // 2, sub_y + 15), subtitle, fill=(241, 245, 249), font=font_regular_med)
    
    draw.rectangle([(0, h - 6), (w, h)], fill=(30, 41, 59))
    prog_w = int(w * progress)
    if prog_w > 0:
        draw.rectangle([(0, h - 6), (prog_w, h)], fill=(59, 130, 246))

def render_scene_02():
    w, h = 1920, 1080
    im = Image.new('RGB', (w, h), color=(10, 15, 28))
    draw = ImageDraw.Draw(im)
    draw_top_bar(draw, w, 2, 11)
    
    # Left: Phone Mockup
    phone_x, phone_y, phone_w, phone_h = 75, 80, 420, 895
    # Outer device shell
    draw.rounded_rectangle([(phone_x, phone_y), (phone_x + phone_w, phone_y + phone_h)], radius=40, fill=(30, 41, 59), outline=(71, 85, 105), width=3)
    # Bezel inner background
    draw.rounded_rectangle([(phone_x + 10, phone_y + 12), (phone_x + phone_w - 10, phone_y + phone_h - 12)], radius=32, fill=(15, 23, 42))
    
    # Screen screenshot paste
    screen_path = '/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794916194560_f9f82a2e.png'
    if os.path.exists(screen_path):
        screen_img = Image.open(screen_path).convert('RGB')
        scr_w = phone_w - 24
        scr_h = phone_h - 36
        screen_img = screen_img.resize((scr_w, scr_h), Image.Resampling.LANCZOS)
        im.paste(screen_img, (phone_x + 12, phone_y + 18))
        
    # Dynamic Island notch
    notch_w, notch_h = 100, 22
    notch_x = phone_x + (phone_w - notch_w) // 2
    draw.rounded_rectangle([(notch_x, phone_y + 18), (notch_x + notch_w, phone_y + 18 + notch_h)], radius=11, fill=(15, 23, 42))
    
    # Right: Feature Showcase Card
    card_x, card_y, card_w, card_h = 535, 80, 1310, 895
    draw.rounded_rectangle([(card_x, card_y), (card_x + card_w, card_y + card_h)], radius=24, fill=(17, 24, 39), outline=(30, 41, 59), width=2)
    
    # Header Module Tag
    draw.rounded_rectangle([(card_x + 45, card_y + 40), (card_x + 360, card_y + 75)], radius=8, fill=(30, 58, 138), outline=(59, 130, 246), width=1)
    draw.text((card_x + 60, card_y + 49), "MODULE 01 // ADMINISTRATION", fill=(56, 189, 248), font=font_bold_small)
    
    # Title & Subtitle
    draw.text((card_x + 45, card_y + 95), "Admin Command Center & Compliance Telemetry", fill=(248, 250, 252), font=font_bold_large)
    draw.text((card_x + 45, card_y + 140), "Real-time institutional oversight across departments, faculty submissions, and live sessions.", fill=(148, 163, 184), font=font_regular_large)
    
    # 4 Structured Feature Cards
    features = [
        ("Live Compliance Meter", "Tracks real-time university faculty compliance (83% current status, 15/18 classes submitted), highlighting pending lectures requiring immediate administrative review.", (16, 185, 129)),
        ("Session Analytics & Audits", "Instant breakdown of scheduled, active, and completed sessions across all departments, labs, and auditoriums with live headcount telemetry.", (59, 130, 246)),
        ("Central Campus Navigation", "Direct rapid navigation to Faculty Feed, Full Faculty Roster, Overdue Alerts, and Biometric Audit Logs directly from the primary operational dashboard.", (168, 85, 247)),
        ("Role-Based Privacy Controls", "Strict institutional access controls: biometric audit logs and edge camera consent are restricted strictly to administrators for regulatory compliance.", (245, 158, 11))
    ]
    
    fy = card_y + 200
    for idx, (title, desc, color) in enumerate(features):
        box_h = 105
        draw.rounded_rectangle([(card_x + 45, fy), (card_x + card_w - 45, fy + box_h)], radius=14, fill=(15, 23, 42), outline=(30, 41, 59), width=1)
        # Left color pillar
        draw.rounded_rectangle([(card_x + 45, fy), (card_x + 51, fy + box_h)], radius=3, fill=color)
        
        # Icon / number badge
        draw.rounded_rectangle([(card_x + 65, fy + 16), (card_x + 105, fy + 56)], radius=8, fill=(30, 41, 59))
        draw.text((card_x + 76, fy + 24), f"0{idx+1}", fill=color, font=font_bold_med)
        
        # Text
        draw.text((card_x + 120, fy + 16), title, fill=(241, 245, 249), font=font_bold_med)
        
        # Wrap description text if long
        # Let's break desc into 2 lines
        words = desc.split()
        l1, l2 = [], []
        curr = l1
        curr_len = 0
        for w_item in words:
            if curr_len + len(w_item) + 1 > 105 and curr is l1:
                curr = l2
                curr_len = 0
            curr.append(w_item)
            curr_len += len(w_item) + 1
        
        draw.text((card_x + 120, fy + 48), " ".join(l1), fill=(148, 163, 184), font=font_regular_med)
        if l2:
            draw.text((card_x + 120, fy + 72), " ".join(l2), fill=(148, 163, 184), font=font_regular_med)
            
        fy += box_h + 20
        
    # Technical Specs Footer Row inside Card
    tech_y = card_y + card_h - 120
    draw.line([(card_x + 45, tech_y), (card_x + card_w - 45, tech_y)], fill=(30, 41, 59), width=1)
    
    specs = [
        ("TELEMETRY", "FastAPI Async Polling / WebSockets"),
        ("SECURITY", "JWT Bearer + Strict Role RBAC"),
        ("COMPLIANCE", "Institutional Audit Logging & Encrypted Storage")
    ]
    sp_w = (card_w - 90) // len(specs)
    for i, (k, v) in enumerate(specs):
        sx = card_x + 45 + i * sp_w
        draw.text((sx, tech_y + 18), k, fill=(56, 189, 248), font=font_bold_small)
        draw.text((sx, tech_y + 40), v, fill=(226, 232, 240), font=font_regular_small)
        
    draw_bottom_bar(draw, w, h, "Module 01: Admin Command Center — Real-time compliance monitoring, faculty audit logs, and institutional metrics.", 0.15)
    im.save('scripts/video_temp/test_frames/scene_02_admin.png')
    print('Scene 2 test frame generated!')

render_scene_02()
