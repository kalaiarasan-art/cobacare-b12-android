import os
import shutil
from PIL import Image, ImageDraw, ImageFont

OUT = "/home/antigravity/cobacare-b12-android/samsung-store"
os.makedirs(OUT, exist_ok=True)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# Copy 512x512 icon
shutil.copyfile(
    "/home/antigravity/cobacare-b12-android/play-store/icon-512.png",
    os.path.join(OUT, "icon-512.png"),
)

# Generate exact 1200x675 Hero Image (16:9) required by Samsung Galaxy Store
W, H = 1200, 675
base = Image.new("RGBA", (W, H), (9, 34, 52, 255))
bd = ImageDraw.Draw(base)
for y in range(H):
    t = y / H
    bd.line([(0, y), (W, y)], fill=(int(9 + 4 * t), int(38 + 56 * t), int(58 + 30 * t), 255))

glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([780, -110, 1420, 530], fill=(20, 184, 166, 30), outline=(94, 234, 212, 60), width=3)
gd.ellipse([860, -25, 1340, 455], fill=(20, 184, 166, 32))
base = Image.alpha_composite(base, glow)

ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)

# Top badge
bx, by, bs = 78, 92, 92
d.rounded_rectangle([bx, by, bx + bs, by + bs], radius=24, fill=(13, 148, 136, 255))
fm = ImageFont.truetype(FONT_BOLD, 31)
bb = d.textbbox((0, 0), "B12", font=fm)
d.text((bx + (bs - (bb[2] - bb[0])) // 2 - bb[0], by + (bs - (bb[3] - bb[1])) // 2 - bb[1]), "B12", font=fm, fill=(255, 255, 255, 255))

d.text((192, 108), "GALAXY STORE  |  INDIA NURSING REFERENCE", font=ImageFont.truetype(FONT_BOLD, 19), fill=(94, 234, 212, 255))
d.text((192, 139), "100% Offline   •   Ad-Free   •   English + Tamil", font=ImageFont.truetype(FONT_REG, 19), fill=(203, 213, 225, 255))

# Title & subtitle
d.text((78, 238), "CobaCare B12", font=ImageFont.truetype(FONT_BOLD, 78), fill=(255, 255, 255, 255))
d.text((80, 342), "Clean Vitamin B12 dashboard for nurses & clinicians", font=ImageFont.truetype(FONT_REG, 27), fill=(226, 232, 240, 255))

# 2x2 Feature pills
pills = [
    ("Lab Interpreter", 78, 424),
    ("Neuro & SCD Triage", 296, 424),
    ("IM Safety Checklist", 78, 488),
    ("Indian Diet RDA", 336, 488),
]
fp = ImageFont.truetype(FONT_BOLD, 19)
for text, px, py in pills:
    bb = d.textbbox((0, 0), text, font=fp)
    pw = bb[2] - bb[0] + 38
    d.rounded_rectangle([px, py, px + pw, py + 48], radius=24, fill=(255, 255, 255, 30), outline=(94, 234, 212, 140), width=2)
    d.text((px + 19, py + 13), text, font=fp, fill=(240, 253, 250, 255))

d.text((78, 594), "ICMR-NIN 2020   •   NICE NG239 (2024)   •   CIMS India   •   USDA FoodData Central", font=ImageFont.truetype(FONT_REG, 17), fill=(148, 163, 184, 255))

# Right preview card
cx, cy, cw, ch = 886, 118, 236, 438
d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=28, fill=(255, 255, 255, 252))
d.rounded_rectangle([cx + 20, cy + 28, cx + cw - 20, cy + 106], radius=16, fill=(230, 244, 242, 255))
d.text((cx + 34, cy + 40), "2.2 µg/d", font=ImageFont.truetype(FONT_BOLD, 30), fill=(11, 94, 88, 255))
d.text((cx + 34, cy + 78), "Adult RDA (ICMR-NIN)", font=ImageFont.truetype(FONT_REG, 13), fill=(82, 98, 117, 255))

d.rounded_rectangle([cx + 20, cy + 124, cx + cw - 20, cy + 202], radius=16, fill=(253, 236, 236, 255))
d.text((cx + 34, cy + 136), "<180 pg/mL", font=ImageFont.truetype(FONT_BOLD, 25), fill=(200, 30, 30, 255))
d.text((cx + 34, cy + 174), "NICE NG239 Cutoff", font=ImageFont.truetype(FONT_REG, 13), fill=(155, 28, 28, 255))

d.rounded_rectangle([cx + 20, cy + 226, cx + 82, cy + 242], radius=7, fill=(239, 68, 68, 255))
d.rounded_rectangle([cx + 86, cy + 226, cx + 146, cy + 242], radius=7, fill=(245, 158, 11, 255))
d.rounded_rectangle([cx + 150, cy + 226, cx + cw - 20, cy + 242], radius=7, fill=(16, 185, 129, 255))

for i in range(4):
    ry = cy + 266 + i * 38
    d.rounded_rectangle([cx + 20, ry, cx + cw - 20, ry + 29], radius=9, fill=(241, 245, 249, 255))
    d.ellipse([cx + 31, ry + 8, cx + 44, ry + 21], fill=(13, 115, 107, 255))
    d.rounded_rectangle([cx + 54, ry + 11, cx + cw - 34 - (i % 2) * 24, ry + 18], radius=4, fill=(148, 163, 184, 255))

Image.alpha_composite(base, ov).convert("RGB").save(os.path.join(OUT, "hero-1200x675.png"), "PNG")
print("Generated samsung-store/hero-1200x675.png and icon-512.png!")
