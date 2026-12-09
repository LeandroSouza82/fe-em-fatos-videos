"""Cartela de texto (versículo, citação) em PNG 1920x1080."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from config import WIDTH, HEIGHT, FONT_TITLE, FONT_BODY

def _wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]

def make(out, main, sub="", bg=None):
    if bg:
        img = Image.open(bg).convert("RGB").resize((WIDTH, HEIGHT)).filter(ImageFilter.GaussianBlur(18))
        img = Image.blend(img, Image.new("RGB", img.size, (8, 6, 4)), 0.62)
    else:
        img = Image.new("RGB", (WIDTH, HEIGHT), (12, 9, 6))
    d = ImageDraw.Draw(img)
    f1 = ImageFont.truetype(FONT_BODY, 64); f1.set_variation_by_axes([600])
    f2 = ImageFont.truetype(FONT_TITLE, 46)
    lines = _wrap(d, main, f1, WIDTH * 0.72)
    y = HEIGHT / 2 - len(lines) * 44 - (40 if sub else 0)
    for ln in lines:
        d.text((WIDTH / 2, y), ln, font=f1, fill=(245, 232, 205), anchor="mt"); y += 88
    if sub:
        d.text((WIDTH / 2, y + 30), sub.upper(), font=f2, fill=(214, 160, 70), anchor="mt")
    img.save(out, quality=95)
