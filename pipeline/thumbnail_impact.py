"""Camada de impacto para thumbnails: círculo e seta vermelhos destacando o detalhe da imagem.

Uso: aplique depois de thumbnail.make():
    thumbnail_impact.apply(thumb, out, circle=(cx, cy, rx, ry), arrow=((x0, y0), (x1, y1)))
Coordenadas em pixels da thumbnail (1280x720). Desenho em 2x para bordas suaves.
"""
import math
from PIL import Image, ImageDraw

RED, BLACK = (235, 20, 20), (0, 0, 0)
S = 2  # supersampling


def _circle(d, cx, cy, rx, ry, w):
    box = [(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S]
    d.ellipse(box, outline=BLACK, width=(w + 8) * S)
    d.ellipse([box[0] + 4 * S, box[1] + 4 * S, box[2] - 4 * S, box[3] - 4 * S], outline=RED, width=w * S)


def _arrow_poly(p0, p1, w, head):
    (x0, y0), (x1, y1) = p0, p1
    a = math.atan2(y1 - y0, x1 - x0); ca, sa = math.cos(a), math.sin(a)
    bx, by = x1 - head * ca, y1 - head * sa
    nx, ny = -sa, ca
    pts = [(x0 + nx * w / 2, y0 + ny * w / 2), (bx + nx * w / 2, by + ny * w / 2),
           (bx + nx * head * 0.7, by + ny * head * 0.7), (x1, y1),
           (bx - nx * head * 0.7, by - ny * head * 0.7), (bx - nx * w / 2, by - ny * w / 2),
           (x0 - nx * w / 2, y0 - ny * w / 2)]
    return [(x * S, y * S) for x, y in pts]


def apply(src, out, circle=None, arrow=None, width=12):
    im = Image.open(src).convert("RGB"); W, H = im.size
    layer = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    if arrow:
        d.polygon(_arrow_poly(*arrow, w=width + 10, head=62), fill=BLACK)
        d.polygon(_arrow_poly(*arrow, w=width, head=52), fill=RED)
    if circle:
        _circle(d, *circle, width)
    layer = layer.resize((W, H), Image.LANCZOS)
    im.paste(layer, (0, 0), layer); im.save(out, quality=92)
