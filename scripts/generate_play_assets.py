import os
from PIL import Image, ImageDraw, ImageFont

OUT_PLAY = "/home/antigravity/cobacare-b12-android/play-store"
OUT_WEB = "/home/antigravity/public"
os.makedirs(OUT_PLAY, exist_ok=True)
os.makedirs(OUT_WEB, exist_ok=True)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def make_play_icon(size=512):
    S = size * 2
    img = Image.new("RGBA", (S, S), (13, 115, 107, 255))
    d = ImageDraw.Draw(img)
    for y in range(S):
        t = y / S
        d.line([(0, y), (S, y)], fill=(int(16 - 6 * t), int(134 - 36 * t), int(124 - 32 * t), 255))

    overlay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    m = int(S * 0.08)
    od.rounded_rectangle([m, m, S - m, S - m], radius=int(S * 0.16), outline=(255, 255, 255, 65), width=max(4, int(S * 0.012)))
    cx, cy = S // 2, int(S * 0.31)
    cw, ch = int(S * 0.24), int(S * 0.078)
    od.rounded_rectangle([cx - cw // 2, cy - ch // 2, cx + cw // 2, cy + ch // 2], radius=ch // 3, fill=(255, 255, 255, 248))
    od.rounded_rectangle([cx - ch // 2, cy - cw // 2, cx + ch // 2, cy + cw // 2], radius=ch // 3, fill=(255, 255, 255, 248))

    f = ImageFont.truetype(FONT_BOLD, int(S * 0.35))
    txt = "B12"
    bb = od.textbbox((0, 0), txt, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    od.text(((S - tw) // 2 - bb[0], int(S * 0.67) - th // 2 - bb[1]), txt, font=f, fill=(255, 255, 255, 255))

    out = Image.alpha_composite(img, overlay)
    return out.resize((size, size), Image.Resampling.LANCZOS)

def make_feature_graphic():
    W, H = 1024, 500
    base = Image.new("RGBA", (W, H), (11, 31, 51, 255))
    bd = ImageDraw.Draw(base)
    for y in range(H):
        t = y / H
        bd.line([(0, y), (W, y)], fill=(int(9 + 4 * t), int(36 + 52 * t), int(54 + 32 * t), 255))

    # Translucent decorative glow circles on alpha overlay
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([690, -70, 1180, 420], fill=(20, 184, 166, 28), outline=(94, 234, 212, 55), width=2)
    gd.ellipse([750, -5, 1120, 365], fill=(20, 184, 166, 30))
    base = Image.alpha_composite(base, glow)

    # Foreground UI layer
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    # Left icon badge
    bx, by, bs = 60, 68, 76
    d.rounded_rectangle([bx, by, bx + bs, by + bs], radius=20, fill=(13, 148, 136, 255))
    f_mark = ImageFont.truetype(FONT_BOLD, 25)
    bb = d.textbbox((0, 0), "B12", font=f_mark)
    d.text((bx + (bs - (bb[2] - bb[0])) // 2 - bb[0], by + (bs - (bb[3] - bb[1])) // 2 - bb[1]), "B12", font=f_mark, fill=(255, 255, 255, 255))

    # Eyebrow
    d.text((154, 80), "INDIA NURSING & CLINICAL REFERENCE", font=ImageFont.truetype(FONT_BOLD, 16), fill=(94, 234, 212, 255))
    d.text((154, 106), "Offline   |   Ad-Free   |   English + Tamil", font=ImageFont.truetype(FONT_REG, 16), fill=(203, 213, 225, 255))

    # Main Title
    d.text((60, 180), "CobaCare B12", font=ImageFont.truetype(FONT_BOLD, 64), fill=(255, 255, 255, 255))
    d.text((62, 262), "Clean Vitamin B12 dashboard for nurses & clinicians", font=ImageFont.truetype(FONT_REG, 22), fill=(226, 232, 240, 255))

    # Feature pills (2x2 clean grid, zero overlap with right card!)
    pills = [
        ("Lab Interpreter", 60, 326),
        ("Neuro & SCD Triage", 242, 326),
        ("IM Safety Checklist", 60, 376),
        ("Indian Diet RDA", 278, 376),
    ]
    f_pill = ImageFont.truetype(FONT_BOLD, 15)
    for text, px, py in pills:
        bb = d.textbbox((0, 0), text, font=f_pill)
        pw = bb[2] - bb[0] + 32
        d.rounded_rectangle([px, py, px + pw, py + 38], radius=19, fill=(255, 255, 255, 28), outline=(94, 234, 212, 130), width=1)
        d.text((px + 16, py + 10), text, font=f_pill, fill=(240, 253, 250, 255))

    # Bottom citation line
    d.text((60, 444), "ICMR-NIN 2020   |   NICE NG239 (2024)   |   CIMS India   |   USDA FoodData Central", font=ImageFont.truetype(FONT_REG, 14), fill=(148, 163, 184, 255))

    # Right clean card preview graphic
    cx, cy, cw, ch = 768, 88, 196, 324
    d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=24, fill=(255, 255, 255, 252))
    d.rounded_rectangle([cx + 16, cy + 20, cx + cw - 16, cy + 78], radius=13, fill=(230, 244, 242, 255))
    d.text((cx + 28, cy + 30), "2.2 µg/d", font=ImageFont.truetype(FONT_BOLD, 24), fill=(11, 94, 88, 255))
    d.text((cx + 28, cy + 58), "Adult RDA (NIN)", font=ImageFont.truetype(FONT_REG, 11), fill=(82, 98, 117, 255))

    d.rounded_rectangle([cx + 16, cy + 92, cx + cw - 16, cy + 150], radius=13, fill=(253, 236, 236, 255))
    d.text((cx + 28, cy + 102), "<180 pg/mL", font=ImageFont.truetype(FONT_BOLD, 20), fill=(200, 30, 30, 255))
    d.text((cx + 28, cy + 130), "NICE Cutoff", font=ImageFont.truetype(FONT_REG, 11), fill=(155, 28, 28, 255))

    # Mini gauge bar
    d.rounded_rectangle([cx + 16, cy + 168, cx + 68, cy + 180], radius=6, fill=(239, 68, 68, 255))
    d.rounded_rectangle([cx + 71, cy + 168, cx + 120, cy + 180], radius=6, fill=(245, 158, 11, 255))
    d.rounded_rectangle([cx + 123, cy + 168, cx + cw - 16, cy + 180], radius=6, fill=(16, 185, 129, 255))

    # Checklist mock rows
    for i in range(3):
        ry = cy + 202 + i * 34
        d.rounded_rectangle([cx + 16, ry, cx + cw - 16, ry + 26], radius=8, fill=(241, 245, 249, 255))
        d.ellipse([cx + 26, ry + 7, cx + 38, ry + 19], fill=(13, 115, 107, 255))
        d.rounded_rectangle([cx + 46, ry + 10, cx + cw - 28 - i * 18, ry + 16], radius=3, fill=(148, 163, 184, 255))

    return Image.alpha_composite(base, ov).convert("RGB")

icon512 = make_play_icon(512)
icon512.save(os.path.join(OUT_PLAY, "icon-512.png"), "PNG")
icon512.save(os.path.join(OUT_WEB, "icon-512.png"), "PNG")
icon512.resize((192, 192), Image.Resampling.LANCZOS).save(os.path.join(OUT_WEB, "icon-192.png"), "PNG")

banner = make_feature_graphic()
banner.save(os.path.join(OUT_PLAY, "feature-graphic-1024x500.png"), "PNG")
print("Regenerated crisp Play Store assets!")
