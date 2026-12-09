"""Monta o vídeo de cada cena: várias imagens com movimento e transição suave entre elas."""
import subprocess, os
from config import XFADE, ENC
from kenburns import clip, MOTIONS

def build(images, dur, out, seed=0):
    k = len(images)
    if k == 1:
        clip(images[0], dur, out, MOTIONS[seed % len(MOTIONS)]); return
    each = (dur + XFADE * (k - 1)) / k
    parts = []
    for i, im in enumerate(images):
        p = f"{out}.{i}.mp4"; clip(im, each, p, MOTIONS[(seed + i) % len(MOTIONS)]); parts.append(p)
    inputs, fc, last, off = [], [], "[0:v]", 0.0
    for p in parts: inputs += ["-i", p]
    for i in range(1, k):
        off += each - XFADE
        lab = f"[v{i}]"; fc.append(f"{last}[{i}:v]xfade=transition=fade:duration={XFADE}:offset={off:.3f}{lab}"); last = lab
    part = str(out) + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fc),
                    "-map", last, "-t", f"{dur:.3f}", *ENC, part], check=True)
    os.replace(part, out)
    for p in parts: os.remove(p)
