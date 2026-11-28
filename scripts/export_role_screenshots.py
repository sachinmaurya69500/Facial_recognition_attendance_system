import os
import sys
import textwrap
from PIL import Image

sys.path.insert(0, '/home/aman-/web_world/face_recognition_attendance_system/scripts')
import build_all_4_role_videos as bld

OUTPUT_DIR = '/home/aman-/web_world/face_recognition_attendance_system/docs/figures/screenshots'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def extract_scenes_for_role(role_key):
    with open('/home/aman-/web_world/face_recognition_attendance_system/scripts/build_all_4_role_videos.py', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    sub_lines = lines[308:800]
    code_block = textwrap.dedent("".join(sub_lines))
    
    # Create execution context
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

def main():
    roles = ['admin', 'teacher', 'student', 'visitor']
    all_role_scenes = {}
    
    for r in roles:
        title, scenes = extract_scenes_for_role(r)
        mockups = [s for s in scenes if s.get('type') == 'mockup']
        all_role_scenes[r] = (title, mockups)
        print(f"Role: {r} ({title}) -> {len(mockups)} mockup scenes extracted.")

    # Now let's render and export figures
    figure_index = 10  # Starting after Figure 9 (Mobile UI Flow)
    exported_figures = []

    # Map of selected essential screens to export
    # We will export the most essential ones across all 4 roles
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
        
        # Render the full 1920x1080 role card
        card_img = bld.render_role_frame(sc, scene_idx + 1, len(mockups), r_title)
        card_path = os.path.join(OUTPUT_DIR, f"{file_stem}.png")
        card_img.save(card_path, "PNG", dpi=(300, 300))
        
        # Also save the raw screen image in high quality
        screen_path = os.path.join(OUTPUT_DIR, f"{file_stem}_screen.png")
        sc['screen_img'].save(screen_path, "PNG", dpi=(300, 300))
        
        print(f"Exported {file_stem}.png and {file_stem}_screen.png for Figure: {fig_title}")
        exported_figures.append({
            'file_stem': file_stem,
            'card_path': card_path,
            'screen_path': screen_path,
            'fig_title': fig_title,
            'role': r_title,
            'scene': sc
        })

    print(f"\nSuccessfully generated {len(exported_figures)} screenshot figures in {OUTPUT_DIR}!")

if __name__ == '__main__':
    main()
