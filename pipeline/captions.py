"""Legendas ASS queimadas no vídeo: frases curtas, tempo proporcional ao texto falado."""
import re
from config import FONT_BODY

HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Leg,Montserrat,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,2,2,160,160,70,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def _ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def _chunks(text, max_chars=62):
    out = []
    for sent in re.split(r"(?<=[.!?…])\s+", text):
        words, cur = sent.split(), ""
        for w in words:
            if len(cur) + len(w) + 1 > max_chars and cur: out.append(cur); cur = w
            else: cur = (cur + " " + w).strip()
        if cur: out.append(cur)
    return out

def build(scenes, starts, out):
    lines = [HEADER]
    for s, t0 in zip(scenes, starts):
        parts = _chunks(s["text"]); total = sum(len(p) for p in parts); t = t0
        for p in parts:
            d = s["dur"] * len(p) / total
            lines.append(f"Dialogue: 0,{_ts(t)},{_ts(t + d - 0.05)},Leg,,0,0,0,,{p}\n"); t += d
    open(out, "w").write("".join(lines))
