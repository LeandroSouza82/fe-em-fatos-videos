"""Thumbnails 1280x720: imagem dramática + título curto em letras grandes."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
from config import FONT_TITLE

W, H = 1280, 720

def make(bg, out, lines, colors=None, side="left", tag=None):
    im = Image.open(bg).convert("RGB"); r = W / H; w, h = im.size
    if w / h > r: nw = int(h * r); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = int(w / r); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = ImageEnhance.Contrast(im.resize((W, H), Image.LANCZOS)).enhance(1.25)
    im = ImageEnhance.Color(im).enhance(1.2)
    shade = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(shade)
    for x in range(W):
        f = (1 - x / W) if side == "left" else x / W
        sd.line((x, 0, x, H), fill=int(210 * max(0, f - 0.15) ** 0.9))
    im.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), shade)
    d = ImageDraw.Draw(im); colors = colors or [(255, 255, 255)] * len(lines)
    size = 150 if max(len(l) for l in lines) <= 9 else 118
    font = ImageFont.truetype(FONT_TITLE, size)
    total = len(lines) * (size * 1.05); y = (H - total) / 2
    x = 60 if side == "left" else W - 60
    anchor = "la" if side == "left" else "ra"
    for ln, c in zip(lines, colors):
        d.text((x, y), ln, font=font, fill=c, anchor=anchor, stroke_width=8, stroke_fill=(0, 0, 0)); y += size * 1.05
    if tag:
        f2 = ImageFont.truetype(FONT_TITLE, 44); tw = d.textlength(tag, font=f2)
        bx = 60 if side == "left" else W - 60 - tw - 36
        d.rectangle((bx, 40, bx + tw + 36, 104), fill=(200, 20, 20))
        d.text((bx + 18, 46), tag, font=f2, fill=(255, 255, 255))
    im.save(out, quality=92)
