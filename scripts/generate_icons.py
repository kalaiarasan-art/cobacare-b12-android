import os
from PIL import Image, ImageDraw, ImageFont

BASE = "/home/antigravity/cobacare-b12-android/app/src/main/res"
DENSITIES = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}

def make_icon(size, is_round=False):
    scale = 4
    S = size * scale
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background rounded square or circle
    pad = int(S * 0.04)
    if is_round:
        draw.ellipse([pad, pad, S - pad, S - pad], fill=(13, 115, 107, 255))
        # Subtle inner highlight ring
        draw.ellipse([pad + int(S*0.04), pad + int(S*0.04), S - pad - int(S*0.04), S - pad - int(S*0.04)],
                     outline=(45, 212, 191, 90), width=max(2, int(S * 0.015)))
    else:
        r = int(S * 0.22)
        draw.rounded_rectangle([pad, pad, S - pad, S - pad], radius=r, fill=(13, 115, 107, 255))
        draw.rounded_rectangle([pad + int(S*0.04), pad + int(S*0.04), S - pad - int(S*0.04), S - pad - int(S*0.04)],
                               radius=int(r * 0.85), outline=(45, 212, 191, 90), width=max(2, int(S * 0.015)))

    # Medical cross badge top-center
    cx, cy = S // 2, int(S * 0.30)
    cw, ch = int(S * 0.24), int(S * 0.075)
    rr = max(2, ch // 3)
    draw.rounded_rectangle([cx - cw // 2, cy - ch // 2, cx + cw // 2, cy + ch // 2], radius=rr, fill=(255, 255, 255, 240))
    draw.rounded_rectangle([cx - ch // 2, cy - cw // 2, cx + ch // 2, cy + cw // 2], radius=rr, fill=(255, 255, 255, 240))

    # "B12" bold text centered lower half
    font = None
    for fp in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]:
        if os.path.exists(fp):
            font = ImageFont.truetype(fp, int(S * 0.34))
            break
    if font is None:
        font = ImageFont.load_default()

    txt = "B12"
    bbox = draw.textbbox((0, 0), txt, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (S - tw) // 2 - bbox[0]
    ty = int(S * 0.67) - th // 2 - bbox[1]
    draw.text((tx, ty), txt, font=font, fill=(255, 255, 255, 255))

    return img.resize((size, size), Image.Resampling.LANCZOS)

for folder, px in DENSITIES.items():
    out_dir = os.path.join(BASE, folder)
    os.makedirs(out_dir, exist_ok=True)
    make_icon(px, False).save(os.path.join(out_dir, "ic_launcher.png"), "PNG")
    make_icon(px, True).save(os.path.join(out_dir, "ic_launcher_round.png"), "PNG")
print("Generated launcher icons for all densities.")
