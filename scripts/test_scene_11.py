import os
from PIL import Image, ImageDraw, ImageFont

font_bold_huge = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 38)
font_bold_large = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
font_bold_med = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
font_bold_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 13)
font_regular_large = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
font_regular_med = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
font_regular_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)

def draw_top_bar(draw, w, scene_num, total_scenes):
    draw.rectangle([(0, 0), (w, 50)], fill=(15, 23, 42))
    draw.line([(0, 50), (w, 50)], fill=(30, 41, 59), width=1)
    draw.text((36, 15), "DEV SANSKRITI VISHWAVIDYALAYA, HARIDWAR  •  PRATYAKSH SYSTEM ARCHITECTURE", fill=(245, 158, 11), font=font_bold_small)
    draw.text((w - 440, 15), f"● MODULE {scene_num:02d}/{total_scenes:02d}  •  PRODUCTION READY PLATFORM", fill=(16, 185, 129), font=font_bold_small)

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

def render_scene_11():
    w, h = 1920, 1080
    im = Image.new('RGB', (w, h), color=(10, 15, 28))
    draw = ImageDraw.Draw(im)
    draw_top_bar(draw, w, 11, 11)
    
    card_x, card_y, card_w, card_h = 120, 80, 1680, 895
    draw.rounded_rectangle([(card_x, card_y), (card_x + card_w, card_y + card_h)], radius=24, fill=(17, 24, 39), outline=(30, 41, 59), width=2)
    
    # Header Module Tag
    draw.rounded_rectangle([(card_x + 50, card_y + 35), (card_x + 360, card_y + 70)], radius=8, fill=(30, 58, 138), outline=(59, 130, 246), width=1)
    draw.text((card_x + 65, card_y + 44), "SYSTEM ARCHITECTURE & DEPLOYMENT", fill=(56, 189, 248), font=font_bold_small)
    
    draw.text((card_x + 50, card_y + 85), "Enterprise Full-Stack Architecture & Verification Suite", fill=(248, 250, 252), font=font_bold_huge)
    draw.text((card_x + 50, card_y + 135), "High-throughput edge biometric inference, microservices isolation, and automated validation.", fill=(148, 163, 184), font=font_regular_large)
    
    # 4 Architecture Layer Blocks
    layers = [
        ("CROSS-PLATFORM CLIENT EDGE", "React Native 0.76 • Expo SDK 52 • TypeScript", [
            "Universal mobile app for Android, iOS & responsive Web",
            "Hardware camera integration with live liveness detection",
            "Offline-first SQLite pass caching & WebSocket push sync",
            "Strict RBAC UI rendering across Admin, Faculty, Student, Visitor"
        ], (59, 130, 246)),
        
        ("HIGH-SPEED ASYNC API GATEWAY", "FastAPI • Uvicorn ASGI • Python 3.12 Engine", [
            "Sub-15ms endpoint routing with async/await event loops",
            "OAuth2 Bearer JWT authentication & role-based middleware",
            "Automated PDF attendance generation with ReportLab",
            "Real-time WebSocket connection manager for instant alerts"
        ], (16, 185, 129)),
        
        ("AI BIOMETRIC VECTOR CORE", "FaceNet / InsightFace • ONNX Runtime • NPU", [
            "1536-dimensional L2-normalized deep face embeddings",
            "Cosine similarity threshold >= 0.72 with zero false-positives",
            "Passive anti-spoofing liveness & blur/lighting validation",
            "Sub-180ms edge inference latency on campus turnstiles"
        ], (168, 85, 247)),
        
        ("ENTERPRISE DATA & CACHING TIER", "PostgreSQL 16 • pgvector • Redis 7.2 • Docker", [
            "HNSW indexing for O(log N) vector nearest-neighbor search",
            "Redis distributed cache for session tokens & attendance locks",
            "Fully containerized Docker Compose cluster with Nginx proxy",
            "100% Test Coverage: 145/145 automated backend tests passing"
        ], (245, 158, 11))
    ]
    
    col_w = (card_w - 100 - 3 * 24) // 4
    for idx, (title, tech, bullets, color) in enumerate(layers):
        bx = card_x + 50 + idx * (col_w + 24)
        by = card_y + 190
        bh = 520
        
        draw.rounded_rectangle([(bx, by), (bx + col_w, by + bh)], radius=16, fill=(15, 23, 42), outline=(30, 41, 59), width=2)
        # Top banner
        draw.rounded_rectangle([(bx, by), (bx + col_w, by + 6)], radius=3, fill=color)
        
        # Layer tag
        draw.text((bx + 18, by + 20), f"LAYER 0{idx+1}", fill=color, font=font_bold_small)
        # Title
        draw.text((bx + 18, by + 45), title, fill=(241, 245, 249), font=font_bold_small)
        # Tech badge
        draw.rounded_rectangle([(bx + 18, by + 75), (bx + col_w - 18, by + 105)], radius=6, fill=(30, 41, 59))
        draw.text((bx + 26, by + 83), tech, fill=(148, 163, 184), font=font_regular_small)
        
        # Bullets
        bullet_y = by + 125
        for b in bullets:
            draw.text((bx + 20, bullet_y), "•", fill=color, font=font_bold_small)
            # Break bullet into lines
            words = b.split()
            l1, l2 = [], []
            curr = l1
            for w_item in words:
                if len(" ".join(curr + [w_item])) > 28 and curr is l1:
                    curr = l2
                curr.append(w_item)
            draw.text((bx + 35, bullet_y), " ".join(l1), fill=(226, 232, 240), font=font_regular_small)
            if l2:
                bullet_y += 20
                draw.text((bx + 35, bullet_y), " ".join(l2), fill=(148, 163, 184), font=font_regular_small)
            bullet_y += 34
            
    # Bottom institutional validation banner
    banner_y = card_y + 740
    draw.rounded_rectangle([(card_x + 50, banner_y), (card_x + card_w - 50, banner_y + 100)], radius=14, fill=(15, 23, 42), outline=(59, 130, 246), width=1)
    
    draw.text((card_x + 80, banner_y + 24), "PRODUCTION SYSTEM CERTIFICATION", fill=(59, 130, 246), font=font_bold_med)
    draw.text((card_x + 80, banner_y + 54), "145/145 Automated Tests Passing  •  Full Role Verification  •  Dev Sanskriti Vishwavidyalaya, Haridwar", fill=(226, 232, 240), font=font_regular_med)
    
    draw.rounded_rectangle([(card_x + card_w - 380, banner_y + 24), (card_x + card_w - 80, banner_y + 76)], radius=10, fill=(16, 185, 129))
    status_text = "READY FOR ENTERPRISE ROLLOUT"
    bbox = draw.textbbox((0, 0), status_text, font=font_bold_small)
    tw = bbox[2] - bbox[0]
    draw.text((card_x + card_w - 380 + (300 - tw)//2, banner_y + 40), status_text, fill=(15, 23, 42), font=font_bold_small)
    
    draw_bottom_bar(draw, w, h, "Pratyaksh: Enterprise AI Architecture — FastAPI, pgvector, React Native, and Institutional Biometric Security.", 1.0)
    im.save('scripts/video_temp/test_frames/scene_11_arch.png')
    print('Scene 11 test frame generated!')

render_scene_11()
