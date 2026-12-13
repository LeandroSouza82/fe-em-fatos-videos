"""Clipe vertical 1080x1920 a partir de imagem 16:9: zoom lento ou deslize lateral."""
import os, subprocess
from PIL import Image
from config import FPS, ENC

SW, SH = 1080, 1920

def _big(src, tmp):
    """Imagem inteira com altura 2x a saída (deslize suave e sem serrilhado)."""
    im = Image.open(src).convert("RGB"); w, h = im.size
    k = SH * 2 / h; im.resize((int(w * k) // 2 * 2, SH * 2), Image.LANCZOS).save(tmp, quality=95)

def _window(src, tmp, focus):
    """Recorte 9:16 centrado em `focus` (0 = esquerda, 1 = direita), em 2x."""
    im = Image.open(src).convert("RGB"); w, h = im.size; cw = int(h * SW / SH)
    x = int(max(0, min(w - cw, focus * w - cw / 2)))
    im.crop((x, 0, x + cw, h)).resize((SW * 2, SH * 2), Image.LANCZOS).save(tmp, quality=95)

def video(src, dur, out):
    """Clipe animado (Dreamina/Canva) em 1080x1920: desacelera até 1,5x e faz ida e volta se ainda faltar tempo."""
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)],
                       capture_output=True, text=True); d = float(r.stdout)
    slow = min(1.5, max(1.0, dur / d))
    vf = (f"scale={SW}:{SH}:force_original_aspect_ratio=increase,crop={SW}:{SH},fps={FPS},setpts={slow:.4f}*PTS,"
          f"eq=contrast=1.06:saturation=1.08,vignette=PI/5")
    if d * slow < dur:
        args = ["-filter_complex", f"[0:v]{vf},split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0,loop=loop=-1:size=32767"]
    else:
        args = ["-vf", vf]
    part = str(out) + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-an", *args, "-t", f"{dur:.3f}", *ENC, part], check=True)
    os.replace(part, out)

def clip(src, dur, out, motion="zoom", focus=0.5):
    if str(src).endswith(".mp4"):
        return video(src, dur, out)
    n = max(int(dur * FPS), 2); tmp = str(out) + ".src.jpg"; part = str(out) + ".part.mp4"
    look = "eq=contrast=1.06:saturation=1.08,vignette=PI/5"
    if motion in ("pan_r", "pan_l"):
        _big(src, tmp)
        a, b = (focus - 0.18, focus + 0.18) if motion == "pan_r" else (focus + 0.18, focus - 0.18)
        a, b = max(0, min(1, a)), max(0, min(1, b))
        x = f"(iw-{SW*2})*({a}+({b - a})*n/{n})"
        vf = f"loop=-1:1,crop={SW*2}:{SH*2}:'{x}':0,scale={SW}:{SH},{look}"
        cmd = ["-framerate", str(FPS), "-i", tmp, "-vf", vf]
    else:
        _window(src, tmp, focus)
        z = f"1+0.12*on/{n}" if motion == "zoom" else f"1.12-0.12*on/{n}"
        vf = (f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={SW}x{SH}:fps={FPS},{look}")
        cmd = ["-i", tmp, "-vf", vf]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *cmd, "-frames:v", str(n), *ENC, part], check=True)
    os.replace(part, out); os.remove(tmp)
