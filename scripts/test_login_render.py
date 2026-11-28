import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs('scripts/video_temp/test_frames', exist_ok=True)

font_bold_huge = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
font_bold_title = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
font_bold_med = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
font_bold_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 12)
font_reg_med = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
font_reg_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)

def render_login_screen(active_role="teacher", username="faculty.cs@dsvv.ac.in", password="••••••••••••"):
    # Mobile screen dimensions: 400x869 (aspect ratio inside phone)
    w, h = 400, 869
    im = Image.new('RGB', (w, h), color=(248, 250, 252)) # Clean institutional theme
    draw = ImageDraw.Draw(im)
    
    # Status bar
    draw.text((24, 12), "9:41", fill=(15, 23, 42), font=font_bold_small)
    draw.text((w - 75, 12), "5G  100%", fill=(15, 23, 42), font=font_bold_small)
    
    # Institution Logo & Header
    draw.rounded_rectangle([(w//2 - 28, 55), (w//2 + 28, 111)], radius=14, fill=(30, 58, 138))
    draw.text((w//2 - 12, 68), "प्र", fill=(255, 255, 255), font=font_bold_title)
    
    draw.text((w//2 - 60, 125), "प्रत्यक्ष  PRATYAKSH", fill=(15, 23, 42), font=font_bold_title)
    draw.text((w//2 - 110, 155), "Dev Sanskriti Vishwavidyalaya, Haridwar", fill=(100, 116, 139), font=font_reg_small)
    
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
        bbox = draw.textbbox((0, 0), label, font=font_bold_small)
        tw = bbox[2] - bbox[0]
        draw.text((tx + (tab_w - tw)//2, tab_y + 10), label, fill=fg, font=font_bold_small)
        
    # Input 1: User / ID
    input_y = 260
    draw.text((24, input_y), "FACULTY EMAIL OR EMPLOYEE ID", fill=(71, 85, 105), font=font_bold_small)
    draw.rounded_rectangle([(24, input_y + 22), (w - 24, input_y + 68)], radius=10, fill=(255, 255, 255), outline=(203, 213, 225), width=1)
    draw.text((38, input_y + 36), username, fill=(15, 23, 42), font=font_reg_med)
    
    # Input 2: Password
    input2_y = input_y + 85
    draw.text((24, input2_y), "SECURITY PASSWORD", fill=(71, 85, 105), font=font_bold_small)
    draw.rounded_rectangle([(24, input2_y + 22), (w - 24, input2_y + 68)], radius=10, fill=(255, 255, 255), outline=(203, 213, 225), width=1)
    draw.text((38, input2_y + 36), password, fill=(15, 23, 42), font=font_reg_med)
    draw.text((w - 55, input2_y + 36), "👁", fill=(148, 163, 184), font=font_reg_med)
    
    # Server Connection Status Pill
    draw.rounded_rectangle([(24, input2_y + 85), (w - 24, input2_y + 120)], radius=8, fill=(240, 253, 244), outline=(187, 247, 208), width=1)
    draw.text((38, input2_y + 94), "● Campus AI Server Connected (Latency 14ms)", fill=(22, 101, 52), font=font_bold_small)
    
    # Sign-In Button
    btn_y = input2_y + 145
    draw.rounded_rectangle([(24, btn_y), (w - 24, btn_y + 50)], radius=12, fill=(37, 99, 235))
    cta_text = f"Sign In as {active_role.capitalize()}"
    bbox = draw.textbbox((0, 0), cta_text, font=font_bold_med)
    tw = bbox[2] - bbox[0]
    draw.text(((w - tw)//2, btn_y + 15), cta_text, fill=(255, 255, 255), font=font_bold_med)
    
    # Biometric Face Quick Login Option
    draw.rounded_rectangle([(24, btn_y + 68), (w - 24, btn_y + 118)], radius=12, fill=(255, 255, 255), outline=(37, 99, 235), width=1)
    face_text = "📷 Quick Face Turnstile Login"
    bbox = draw.textbbox((0, 0), face_text, font=font_bold_small)
    tw = bbox[2] - bbox[0]
    draw.text(((w - tw)//2, btn_y + 83), face_text, fill=(37, 99, 235), font=font_bold_small)
    
    # Footer
    draw.text((w//2 - 95, h - 35), "Protected by DSVV Institutional Security", fill=(148, 163, 184), font=font_reg_small)
    
    return im

def draw_touch_pointer(draw, x, y, pulse=0.0):
    # Outer pulse ring
    r_outer = int(22 + 6 * pulse)
    draw.ellipse([(x - r_outer, y - r_outer), (x + r_outer, y + r_outer)], outline=(59, 130, 246), width=2)
    # Inner glowing dot
    r_inner = 12
    draw.ellipse([(x - r_inner, y - r_inner), (x + r_inner, y + r_inner)], fill=(59, 130, 246))
    draw.ellipse([(x - 4, y - 4), (x + 4, y + 4)], fill=(255, 255, 255))

screen = render_login_screen("teacher")
draw = ImageDraw.Draw(screen)
# Simulate live touch pointer on "Sign In as Teacher" button
draw_touch_pointer(draw, 200, 480, pulse=0.5)
screen.save('scripts/video_temp/test_frames/sample_live_login.png')
print('Sample live login screen rendered!')
