import os
import sys
import textwrap
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, '/home/aman-/web_world/face_recognition_attendance_system/scripts')
import build_all_4_role_videos as bld

OUTPUT_DIR = '/home/aman-/web_world/face_recognition_attendance_system/docs/figures/screenshots'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def extract_scenes_for_role(role_key):
    with open('/home/aman-/web_world/face_recognition_attendance_system/scripts/build_all_4_role_videos.py', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    sub_lines = lines[308:800]
    code_block = textwrap.dedent("".join(sub_lines))
    
    local_env = {
        'role_key': role_key,
        'render_login_screen': bld.render_login_screen,
        'render_modified_marking': bld.render_modified_marking,
        'Image': Image,
        'COLOR_BLUE': bld.COLOR_BLUE,
        'COLOR_EMERALD': bld.COLOR_EMERALD,
        'COLOR_CYAN': bld.COLOR_CYAN,
        'COLOR_GOLD': bld.COLOR_GOLD,
        'COLOR_PURPLE': bld.COLOR_PURPLE,
        'COLOR_ROSE': bld.COLOR_ROSE,
    }
    
    exec(code_block, local_env)
    return local_env.get('role_title', role_key), local_env.get('scenes', [])

def build_phone_mockup(screen_img):
    sw, sh = screen_img.size  # 460, 1024
    pw, ph = sw + 28, sh + 32
    pad_x, pad_y = 20, 20
    cw, ch = pw + pad_x * 2, ph + pad_y * 2

    canvas = Image.new('RGBA', (cw, ch), (255, 255, 255, 0))

    # Soft ambient drop shadow
    shadow = Image.new('RGBA', (cw, ch), (255, 255, 255, 0))
    s_draw = ImageDraw.Draw(shadow)
    s_draw.rounded_rectangle([(pad_x + 4, pad_y + 8), (pad_x + pw + 4, pad_y + ph + 8)], radius=36, fill=(0, 0, 0, 45))
    shadow = shadow.filter(ImageFilter.GaussianBlur(12))
    canvas.paste(shadow, (0, 0), shadow)

    draw = ImageDraw.Draw(canvas)
    # Phone outer frame (sleek dark titanium border)
    draw.rounded_rectangle([(pad_x, pad_y), (pad_x + pw, pad_y + ph)], radius=34, fill=(24, 24, 27), outline=(82, 82, 91), width=2)
    # Inner bezel
    draw.rounded_rectangle([(pad_x + 3, pad_y + 3), (pad_x + pw - 3, pad_y + ph - 3)], radius=31, fill=(10, 10, 12))

    # Paste the high-res screen
    canvas.paste(screen_img, (pad_x + 14, pad_y + 16))

    # Dynamic Island / Camera Punch Hole
    pill_w, pill_h = 100, 22
    pill_x = pad_x + (pw - pill_w) // 2
    pill_y = pad_y + 20
    draw.rounded_rectangle([(pill_x, pill_y), (pill_x + pill_w, pill_y + pill_h)], radius=11, fill=(12, 12, 15))
    draw.line([(pill_x + 30, pill_y + 11), (pill_x + 70, pill_y + 11)], fill=(40, 40, 45), width=2)
    draw.ellipse([(pill_x + 78, pill_y + 7), (pill_x + 86, pill_y + 15)], fill=(20, 25, 40))

    # Convert to RGB on clean white
    out_im = Image.new('RGB', (cw, ch), (255, 255, 255))
    out_im.paste(canvas, (0, 0), canvas)
    return out_im

def main():
    roles = ['admin', 'teacher', 'student', 'visitor']
    all_role_scenes = {}
    
    for r in roles:
        title, scenes = extract_scenes_for_role(r)
        mockups = [s for s in scenes if s.get('type') == 'mockup']
        all_role_scenes[r] = (title, mockups)

    selection = [
        # Admin Role
        ('admin', 1, 'fig10_admin_command_center', 'Campus Command Center & Compliance Telemetry Dashboard'),
        ('admin', 2, 'fig11_admin_faculty_monitor', 'Faculty Live Feed & Classroom Monitoring Interface'),
        ('admin', 3, 'fig12_admin_broadcast_hub', 'Role Broadcast Center & Campus Notifications Hub'),
        ('admin', 4, 'fig13_admin_visitor_directory', 'Campus Visitors Directory & Turnstile Clearance'),
        ('admin', 6, 'fig14_admin_audit_privacy', 'Biometric Consent & Audit Log Privacy Controls'),
        
        # Faculty Role
        ('teacher', 1, 'fig15_faculty_lecture_create', 'Dynamic Lecture Creation & Lab Allocation'),
        ('teacher', 2, 'fig16_faculty_live_marking', 'Interactive Live Attendance Marking & Real-Time Roster'),
        ('teacher', 3, 'fig17_faculty_session_finalize', 'Session Finalization & Cryptographic PDF Report Generation'),
        ('teacher', 4, 'fig18_faculty_attendance_archive', 'Faculty Attendance Archive & Historical Lecture Roster'),
        ('teacher', 5, 'fig19_faculty_digital_id', 'Official DSVV Faculty Digital Identity & QR Pass'),
        
        # Student Role
        ('student', 1, 'fig20_student_timetable', 'Personalized Class Timetable & Room Routing Interface'),
        ('student', 2, 'fig21_student_attendance_telemetry', 'Transparent Biometric Attendance Records & Telemetry Analytics'),
        ('student', 3, 'fig22_student_digital_id', 'Official DSVV Student Digital Identity Card & Offline QR Gate Pass'),
        ('student', 4, 'fig23_student_qr_network', 'Campus QR Network & Mutual Peer Connections'),
        
        # Visitor Role
        ('visitor', 1, 'fig24_visitor_preregistration', 'Visitor 3-Step Pre-Registration & Biometric Facial Enrollment'),
        ('visitor', 3, 'fig25_visitor_turnstile_pass', 'Digital Turnstile QR Pass & Approved Campus Entry Credential'),
    ]

    for role_key, scene_idx, file_stem, fig_title in selection:
        r_title, mockups = all_role_scenes[role_key]
        sc = mockups[scene_idx]
        
        # Build the dedicated high-res phone mockup
        mockup_img = build_phone_mockup(sc['screen_img'])
        mockup_path = os.path.join(OUTPUT_DIR, f"{file_stem}.png")
        mockup_img.save(mockup_path, "PNG", dpi=(300, 300))
        
        # Also ensure raw screen is saved
        screen_path = os.path.join(OUTPUT_DIR, f"{file_stem}_screen.png")
        sc['screen_img'].save(screen_path, "PNG", dpi=(300, 300))
        
        print(f"Generated phone mockup for {file_stem}.png (size={mockup_img.size})")

    print(f"\nAll 16 high-resolution phone mockup figures successfully exported to {OUTPUT_DIR}!")

if __name__ == '__main__':
    main()
