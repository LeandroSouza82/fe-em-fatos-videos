"""Animação 'Inscreva-se' com mãozinha clicando: botão vira 'Inscrito' e o sino é ativado.
Gera brand/inscreva_overlay.mov (com transparência) e brand/clique.wav."""
import math, subprocess
from PIL import Image, ImageDraw, ImageFont
from config import BRAND, FONT_BODY

W, H, FPS, DUR = 760, 340, 30, 4.6
RED, GRAY, WHITE = (204, 0, 0), (60, 60, 60), (255, 255, 255)
BTN = (40, 70, 470, 170)          # botão
BELL_C = (560, 120)               # centro do sino
CLICK1, CLICK2 = 1.5, 2.9         # instantes dos cliques

def ease(t): return 0.5 - 0.5 * math.cos(math.pi * max(0, min(1, t)))
def lerp(a, b, t): return a + (b - a) * t

def font(sz, wght=800):
    f = ImageFont.truetype(FONT_BODY, sz); f.set_variation_by_axes([wght]); return f

def bell(d, cx, cy, s, on, angle):
    # sino simples: corpo + boca + badalo, rotacionado em torno do topo
    pts = [(-0.55, 0.45), (-0.45, -0.1), (-0.3, -0.42), (0, -0.55), (0.3, -0.42), (0.45, -0.1), (0.55, 0.45)]
    a = math.radians(angle)
    rot = lambda x, y: (cx + s * (x * math.cos(a) - (y + 0.55) * math.sin(a)),
                        cy - 0.55 * s + s * (x * math.sin(a) + (y + 0.55) * math.cos(a)))
    poly = [rot(x, y) for x, y in pts]
    fill = WHITE if on else None
    d.polygon(poly, fill=fill, outline=WHITE, width=6)
    d.line([rot(-0.65, 0.45), rot(0.65, 0.45)], fill=WHITE, width=7)
    bx, by = rot(0, 0.62); d.ellipse((bx - 7, by - 7, bx + 7, by + 7), fill=WHITE)

def hand(d, x, y, s):
    """Cursor de mãozinha apontando (ponta do dedo em x,y)."""
    k = 1.0 * s
    P = lambda dx, dy: (x + dx * k, y + dy * k)
    shape = [P(-8, 0), P(8, 0), P(10, 46), P(30, 40), P(48, 46), P(64, 54), P(70, 70), P(66, 110),
             P(52, 134), P(4, 134), P(-22, 100), P(-40, 72), P(-40, 60), P(-28, 56), P(-12, 70), P(-10, 4)]
    d.polygon([(px + 4, py + 5) for px, py in shape], fill=(0, 0, 0, 110))
    d.polygon(shape, fill=WHITE, outline=(20, 20, 20), width=4)
    for fx in (26, 46):
        d.line([P(fx, 44), P(fx, 70)], fill=(20, 20, 20), width=3)

def frame(t):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    alpha = min(1, t / 0.35) * (1 - max(0, (t - (DUR - 0.5)) / 0.5))
    pop = 0.7 + 0.3 * ease(t / 0.35) + (0.06 * math.sin(min(1, max(0, t - 0.35) / 0.25) * math.pi))
    subscribed = t >= CLICK1
    press = 0.94 if (CLICK1 <= t < CLICK1 + 0.12) else 1.0
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); L = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = BTN; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    sc = pop * press; bw, bh = (x1 - x0) * sc / 2, (y1 - y0) * sc / 2
    L.rounded_rectangle((cx - bw, cy - bh, cx + bw, cy + bh), radius=int(18 * sc),
                        fill=GRAY if subscribed else RED)
    txt = "INSCRITO ✓" if subscribed else "INSCREVER-SE"
    L.text((cx, cy), "INSCRITO" if subscribed else txt, font=font(int(46 * sc)), fill=WHITE, anchor="mm")
    # sino num círculo
    on = t >= CLICK2
    shake = 18 * math.sin((t - CLICK2) * 30) * math.exp(-(t - CLICK2) * 3) if on else 0
    r = 50 * pop
    L.ellipse((BELL_C[0] - r, BELL_C[1] - r, BELL_C[0] + r, BELL_C[1] + r), fill=(30, 30, 30) if not on else RED)
    bell(L, BELL_C[0], BELL_C[1] + 6, 48 * pop, on, shake)
    if 0.35 < t < DUR - 0.3:
        # trajeto da mão: entra -> botão -> sino
        if t < CLICK1:
            k = ease((t - 0.5) / (CLICK1 - 0.6)); hx, hy = lerp(740, cx + 60, k), lerp(250, cy + 5, k)
        elif t < CLICK1 + 0.5:
            hx, hy = cx + 60, cy + 5
        else:
            k = ease((t - CLICK1 - 0.5) / (CLICK2 - CLICK1 - 0.6)); hx, hy = lerp(cx + 60, BELL_C[0] + 8, k), lerp(cy + 5, BELL_C[1] + 12, k)
        hs = 0.9 if (CLICK1 <= t < CLICK1 + 0.15 or CLICK2 <= t < CLICK2 + 0.15) else 1.0
        hand(L, hx, hy, hs)
        for ct in (CLICK1, CLICK2):     # anel do clique
            if ct <= t < ct + 0.35:
                rr = 10 + 70 * (t - ct) / 0.35; a = int(220 * (1 - (t - ct) / 0.35))
                px, py = (cx + 60, cy + 5) if ct == CLICK1 else (BELL_C[0] + 8, BELL_C[1] + 12)
                L.ellipse((px - rr, py - rr, px + rr, py + rr), outline=(255, 255, 255, a), width=5)
    layer.putalpha(Image.eval(layer.getchannel("A"), lambda v: int(v * alpha)))
    return layer

def build():
    out = BRAND / "inscreva_overlay.mov"; part = str(out) + ".part.mov"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "qtrle", "-pix_fmt", "argb", part], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    import os; os.replace(part, out)
    click = ("aevalsrc='0.9*exp(-180*t)*sin(2*PI*2200*t)+0.5*exp(-90*t)*sin(2*PI*900*t)':s=48000:d=0.12")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", click, "-ac", "2", str(BRAND / "clique.wav")], check=True)
    frame(0.9).save("/tmp/ov1.png"); frame(2.2).save("/tmp/ov2.png"); frame(3.3).save("/tmp/ov3.png")

if __name__ == "__main__":
    build(); print("ok")
