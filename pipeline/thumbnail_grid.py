"""Thumbnail em grade: vários personagens (rosto em destaque) com o nome de cada um,
fundo escuro e um título curto no centro. Para temas de lista ("8 vilões", "12 apóstolos").

Uso:
    thumbnail_grid.make(cells, out, title=["COMO", "MORRERAM?"], cols=4)
    cells = [(caminho_img, "NOME", foco_x 0-1, foco_y 0-1), ...]
"""
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
from config import FONT_TITLE

W, H, GAP = 1280, 720, 6
GOLD, WHITE, BLACK = (255, 215, 0), (255, 255, 255), (0, 0, 0)


def _cell(path, w, h, fx, fy):
    im = Image.open(path).convert("RGB"); iw, ih = im.size
    s = max(w / iw, h / ih) * 1.6                      # aproxima no rosto
    im = im.resize((int(iw * s), int(ih * s)), Image.LANCZOS); iw, ih = im.size
    x = int(min(max(fx * iw - w / 2, 0), iw - w)); y = int(min(max(fy * ih - h / 2, 0), ih - h))
    im = im.crop((x, y, x + w, y + h))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.15)).enhance(1.2)


def make(cells, out, title, cols=4, title_colors=None):
    rows = (len(cells) + cols - 1) // cols
    cw, ch = (W - GAP * (cols - 1)) // cols, (H - GAP * (rows - 1)) // rows
    canvas = Image.new("RGB", (W, H), BLACK); d = ImageDraw.Draw(canvas)
    fname = ImageFont.truetype(FONT_TITLE, 34)
    for i, (path, name, fx, fy) in enumerate(cells):
        r, c = divmod(i, cols); x, y = c * (cw + GAP), r * (ch + GAP)
        canvas.paste(_cell(path, cw, ch, fx, fy), (x, y))
        top = r == 0 and rows > 1                       # 1ª fileira: nome no topo, longe da faixa
        d.text((x + cw / 2, y + 10 if top else y + ch - 12), name, font=fname, fill=WHITE,
               anchor="mt" if top else "mb", stroke_width=4, stroke_fill=BLACK)
    # faixa escura no centro para o título
    band = Image.new("RGBA", (W, 220), (0, 0, 0, 170)); canvas.paste(band, (0, H // 2 - 110), band)
    colors = title_colors or [WHITE, GOLD]
    ftitle = ImageFont.truetype(FONT_TITLE, 120); total = sum(d.textlength(t, font=ftitle) for t in title) + 30 * (len(title) - 1)
    x = (W - total) / 2
    for t, col in zip(title, colors):
        d.text((x, H // 2), t, font=ftitle, fill=col, anchor="lm", stroke_width=8, stroke_fill=BLACK)
        x += d.textlength(t, font=ftitle) + 30
    canvas.save(out, quality=92)
