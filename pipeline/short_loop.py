"""Modo loop dos Shorts: o fim emenda no começo sem a pessoa perceber que o vídeo recomeçou.

Ativado com "loop": true no spec.json. Três partes:
- tempos: quase sem silêncio no começo e no fim;
- imagem: o último plano termina exatamente no quadro em que o primeiro começa;
- trilha: o fim da música é misturado no começo, para não haver corte nem fade.
O texto também precisa ajudar: a última frase deve continuar na primeira, e o
"inscreva-se" vai no meio do texto, não no final.
"""
import subprocess
import numpy as np

LEAD, TAIL = 0.08, 0.25   # silêncio antes da fala / folga no fim (s)
XFADE = 1.5               # trecho da trilha misturado na emenda (s)
SR = 48000

INVERSE = {"zoom": "zoom_out", "zoom_out": "zoom", "pan_r": "pan_l", "pan_l": "pan_r"}


def enabled(spec):
    return bool(spec.get("loop"))


def shots(spec):
    """Troca o último plano pelo inverso do primeiro: termina no mesmo quadro em que o vídeo começa."""
    out = list(spec["shots"]); first = out[0]
    if out[-1].get("keep"):   # "keep": o último plano já é o primeiro clipe invertido (termina no 1º quadro)
        return out
    out[-1] = {"img": first["img"], "motion": INVERSE[first.get("motion", "zoom")],
               "focus": first.get("focus", 0.5)}
    return out


def _read(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-f", "f32le", "-ac", "2",
                          "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def _write(data, path):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ac", "2", "-ar", str(SR),
                    "-i", "-", str(path)], input=data.astype(np.float32).tobytes(), check=True)


def seamless_music(build, total, seed, out):
    """Gera a trilha com XFADE a mais e mistura essa sobra no começo (emenda circular)."""
    tmp = out.with_suffix(".longa.wav")
    build(total + XFADE + 0.5, seed, tmp, fade=False)
    m = _read(tmp); n, x = int(total * SR), int(XFADE * SR)
    loop = m[:n].copy()
    ramp = np.linspace(0, 1, x, dtype=np.float32)[:, None]
    loop[:x] = m[:x] * ramp + m[n:n + x] * (1 - ramp)
    _write(loop, out); tmp.unlink()
