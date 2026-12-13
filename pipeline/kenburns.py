"""Clipe de uma imagem parada com movimento (zoom/pan), estilo Ken Burns."""
import subprocess
from PIL import Image
from config import WIDTH, HEIGHT, FPS, ENC

MOTIONS = ["in", "out", "left", "right", "in", "up"]

def _prep(src, tmp):
    """Recorta para 16:9 e aumenta para 2x da saída (movimento suave)."""
    im = Image.open(src).convert("RGB"); w, h = im.size; r = WIDTH / HEIGHT
    if w / h > r: nw = int(h * r); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = int(w / r); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im.resize((WIDTH * 2, HEIGHT * 2), Image.LANCZOS).save(tmp, quality=95)

def video_clip(src, dur, out):
    """Clipe animado (ex.: Dreamina/Canva): 16:9 1920x1080, desacelera até 1,6x e faz ida-e-volta se precisar."""
    import json as _j
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)],
                       capture_output=True, text=True); d = float(r.stdout)
    slow = min(1.6, max(1.0, dur / d)); base = d * slow
    vf = (f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase,crop={WIDTH}:{HEIGHT},fps={FPS},"
          f"setpts={slow:.4f}*PTS,eq=contrast=1.05:saturation=1.05,vignette=PI/5")
    if base < dur:   # ida e volta
        vf = (f"[0:v]{vf},split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0,loop=loop=-1:size=32767")
        args = ["-filter_complex", vf]
    else:
        args = ["-vf", vf]
    part = str(out) + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-an", *args, "-t", f"{dur:.3f}", *ENC, part], check=True)
    import os; os.replace(part, out)

def clip(src, dur, out, motion="in"):
    if str(src).endswith(".mp4"):
        return video_clip(src, dur, out)
    tmp = str(out) + ".src.jpg"; _prep(src, tmp)
    n = max(int(dur * FPS), 2); z0, z1 = 1.0, 1.15
    zexpr = {"in": f"{z0}+({z1}-{z0})*on/{n}", "out": f"{z1}-({z1}-{z0})*on/{n}"}.get(motion, "1.12")
    cx, cy = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    if motion == "left":  cx = f"(iw-iw/zoom)*(1-on/{n})"
    if motion == "right": cx = f"(iw-iw/zoom)*on/{n}"
    if motion == "up":    cy = f"(ih-ih/zoom)*(1-on/{n})"
    vf = (f"zoompan=z='{zexpr}':x='{cx}':y='{cy}':d={n}:s={WIDTH}x{HEIGHT}:fps={FPS},"
          f"eq=contrast=1.05:saturation=1.05,vignette=PI/5")
    part = str(out) + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-vf", vf, "-frames:v", str(n), *ENC, part], check=True)
    import os; os.replace(part, out); os.remove(tmp)
