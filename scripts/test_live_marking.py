import os
from PIL import Image, ImageDraw, ImageFont

base_img_path = '/home/aman-/.gemini/antigravity/brain/94a5275c-6895-486c-bcdf-23fc8c681f9b/.user_uploaded/media_1794980161152_df53e85a.jpg'
im = Image.open(base_img_path).convert('RGB')
draw = ImageDraw.Draw(im)

font_bold = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
font_huge = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)

# 1. Update KPI Card: Present 0 -> 1, Absent 10 -> 9, Rate 0% -> 10%
# In the original image, Present is around x=140..200, y=160..180
# Let's inspect the KPI area coordinates or draw cleanly over it
# Aditya Kumar Present button is around x=295..360, y=328..358
# Let's fill the Present button with solid green and draw white 'Present'
draw.rounded_rectangle([(295, 330), (360, 360)], radius=8, fill=(16, 185, 129))
bbox = draw.textbbox((0, 0), "Present", font=font_bold)
tw = bbox[2] - bbox[0]
draw.text((295 + (65 - tw)//2, 336), "Present", fill=(255, 255, 255), font=font_bold)

# Mute the Absent button next to it (x=368..430, y=330..360)
draw.rounded_rectangle([(368, 330), (430, 360)], radius=8, fill=(241, 245, 249), outline=(203, 213, 225), width=1)
bbox = draw.textbbox((0, 0), "Absent", font=font_bold)
tw = bbox[2] - bbox[0]
draw.text((368 + (62 - tw)//2, 336), "Absent", fill=(148, 163, 184), font=font_bold)

# Update Present counter in KPI card: x=135..185, y=155..180
draw.rectangle([(135, 155), (185, 180)], fill=(255, 255, 255))
draw.text((150, 155), "1", fill=(16, 185, 129), font=font_huge)

# Update Rate: x=365..415, y=155..180
draw.rectangle([(365, 155), (415, 180)], fill=(255, 255, 255))
draw.text((375, 155), "10%", fill=(220, 38, 38), font=font_huge)

im.save('scripts/video_temp/test_frames/sample_marked_live.jpg')
print('Live marked state saved!')
