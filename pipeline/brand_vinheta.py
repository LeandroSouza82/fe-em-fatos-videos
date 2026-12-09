"""Gera a vinheta fixa do canal: abertura (4 s) e encerramento (7 s), com som."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from config import WIDTH, HEIGHT, FONT_TITLE, FONT_BODY, BRAND, ENC

GOLD = (222, 170, 80)

def _bg():
    img = Image.new("RGB", (WIDTH, HEIGHT), (6, 4, 3))
    glow = Image.new("L", (WIDTH, HEIGHT), 0); g = ImageDraw.Draw(glow)
    g.ellipse((WIDTH*0.18, HEIGHT*0.05, WIDTH*0.82, HEIGHT*0.95), fill=120)
    glow = glow.filter(ImageFilter.GaussianBlur(220))
    img.paste(Image.new("RGB", img.size, (120, 70, 20)), (0, 0), glow)
    return img

def _title_card(path, big, small):
    img = _bg(); d = ImageDraw.Draw(img)
    f1 = ImageFont.truetype(FONT_TITLE, 190); f2 = ImageFont.truetype(FONT_BODY, 46); f2.set_variation_by_axes([500])
    # cruz estilizada acima do título
    cx, top = WIDTH // 2, HEIGHT // 2 - 300
    d.rectangle((cx - 7, top, cx + 7, top + 120), fill=GOLD); d.rectangle((cx - 40, top + 30, cx + 40, top + 44), fill=GOLD)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.text((cx, HEIGHT // 2 + 20), big, font=f1, fill=(255, 200, 110, 200), anchor="mm")
    img.paste(sh.filter(ImageFilter.GaussianBlur(22)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
    d.text((cx, HEIGHT // 2 + 20), big, font=f1, fill=(250, 228, 180), anchor="mm")
    d.line((cx - 330, HEIGHT // 2 + 140, cx + 330, HEIGHT // 2 + 140), fill=GOLD, width=3)
    d.text((cx, HEIGHT // 2 + 195), small, font=f2, fill=(230, 210, 175), anchor="mm")
    img.save(path, quality=95)

def _render(png, dur, out, audio_expr):
    n = int(dur * 30)
    vf = (f"scale={WIDTH*2}:{HEIGHT*2},zoompan=z='1.08-0.08*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s={WIDTH}x{HEIGHT}:fps=30,"
          f"fade=t=in:st=0:d=0.8,fade=t=out:st={dur-0.7}:d=0.7")
    part = str(out) + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(png), "-f", "lavfi", "-t", str(dur), "-i", audio_expr,
                    "-vf", vf, "-frames:v", str(n), *ENC, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", part], check=True)
    os.replace(part, out)

def build():
    BRAND.mkdir(exist_ok=True)
    _title_card(BRAND / "abertura.png", "FÉ EM FATOS", "HISTÓRIAS DA BÍBLIA QUE QUASE NINGUÉM CONTA")
    _title_card(BRAND / "encerramento.png", "INSCREVA-SE", "E ATIVE O SININHO  •  FÉ EM FATOS")
    boom = ("aevalsrc='0.6*sin(2*PI*(55-25*t)*t)*exp(-1.6*t)+0.25*sin(2*PI*110*t)*exp(-3*t)"
            "+0.08*sin(2*PI*220*t)*exp(-0.9*t)':s=48000:d=4")
    pad = "aevalsrc='0.10*sin(2*PI*110*t)*(1-exp(-t))*exp(-0.35*t)+0.07*sin(2*PI*165*t)*exp(-0.4*t)':s=48000:d=7"
    _render(BRAND / "abertura.png", 4.0, BRAND / "abertura.mp4", boom)
    _render(BRAND / "encerramento.png", 7.0, BRAND / "encerramento.mp4", pad)

if __name__ == "__main__":
    build(); print("ok")
