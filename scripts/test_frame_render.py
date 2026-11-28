import os
from PIL import Image, ImageDraw, ImageFont

def render_sample():
    w, h = 1920, 1080
    im = Image.new('RGB', (w, h), color=(11, 15, 25))
    draw = ImageDraw.Draw(im)
    
    # Fonts
    font_title = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
    font_sub = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
    font_tag = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 13)
    
    # Top bar
    draw.rectangle([(0, 0), (w, 54)], fill=(15, 23, 42))
    draw.line([(0, 54), (w, 54)], fill=(30, 41, 59), width=1)
    draw.text((30, 16), "DEV SANSKRITI VISHWAVIDYALAYA, HARIDWAR  •  प्रत्यक्ष (PRATYAKSH)", fill=(217, 119, 6), font=font_tag)
    draw.text((w - 280, 16), "● LIVE PRODUCTION AUDIT", fill=(16, 185, 129), font=font_tag)
    
    # Phone frame on left
    phone_x, phone_y, phone_w, phone_h = 80, 85, 430, 890
    draw.rounded_rectangle([(phone_x, phone_y), (phone_x + phone_w, phone_y + phone_h)], radius=36, fill=(30, 41, 59), outline=(71, 85, 105), width=3)
    
    # Paste sample screenshot
    screen_path = '/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794916194560_f9f82a2e.png'
    if os.path.exists(screen_path):
        screen_img = Image.open(screen_path).convert('RGB')
        screen_img = screen_img.resize((phone_w - 24, phone_h - 40), Image.Resampling.LANCZOS)
        im.paste(screen_img, (phone_x + 12, phone_y + 20))
    
    # Dynamic Island / notch
    notch_w, notch_h = 100, 20
    notch_x = phone_x + (phone_w - notch_w) // 2
    draw.rounded_rectangle([(notch_x, phone_y + 8), (notch_x + notch_w, phone_y + 8 + notch_h)], radius=10, fill=(15, 23, 42))
    
    # Feature Showcase Card on right
    card_x, card_y, card_w, card_h = 560, 85, 1280, 890
    draw.rounded_rectangle([(card_x, card_y), (card_x + card_w, card_y + card_h)], radius=24, fill=(17, 24, 39), outline=(30, 41, 59), width=2)
    
    # Header inside card
    draw.rounded_rectangle([(card_x + 40, card_y + 40), (card_x + 360, card_y + 72)], radius=8, fill=(30, 58, 138))
    draw.text((card_x + 55, card_y + 48), "MODULE 01 // ADMINISTRATION", fill=(56, 189, 248), font=font_tag)
    
    draw.text((card_x + 40, card_y + 90), "Faculty Attendance Monitor & Live Compliance", fill=(248, 250, 252), font=font_title)
    draw.text((card_x + 40, card_y + 140), "Real-time classroom supervision, biometric audits, and instantaneous alert dispatching.", fill=(148, 163, 184), font=font_sub)
    
    im.save('scripts/video_temp/sample_layout.png')
    print('Sample layout saved at scripts/video_temp/sample_layout.png')

render_sample()
