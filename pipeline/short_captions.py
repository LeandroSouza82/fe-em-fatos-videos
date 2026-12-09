"""Legendas dos Shorts: título fixo no topo e frases curtas e grandes no centro."""
import re

HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Top,Anton,118,&H0000D7FF,&H0000D7FF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,8,4,8,50,50,190,1
Style: Leg,Anton,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,7,3,2,70,70,620,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def _ts(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"

def _chunks(sentence, max_chars=18):
    out, cur = [], ""
    for w in sentence.split():
        if len(cur) + len(w) + 1 > max_chars and cur: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: out.append(cur)
    return out

def build(headline, sentences, out, total):
    """sentences: lista de (texto, início, duração) já medidos na narração."""
    ev = [f"Dialogue: 0,{_ts(0)},{_ts(total)},Top,,0,0,0,,{headline}\n"]
    for text, t0, dur in sentences:
        parts = _chunks(text); size = sum(len(p) for p in parts); t = t0
        for p in parts:
            d = dur * len(p) / size
            ev.append(f"Dialogue: 0,{_ts(t)},{_ts(t + d - 0.03)},Leg,,0,0,0,,{p.upper()}\n"); t += d
    open(out, "w").write(HEADER + "".join(ev))

def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?…])\s+", text.strip()) if s.strip()]
