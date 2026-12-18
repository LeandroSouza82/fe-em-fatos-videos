"""Corta a narração única em cenas usando os tempos de cada palavra (transcrição ElevenLabs Scribe).
Uso: python3 split_by_words.py <pasta_ep> <narracao.mp3> <words.json>
Grava audio/cenaNN.mp3, cenas.json (com 'words' relativos ao início de cada cena)."""
import json, re, subprocess, sys, difflib, unicodedata
from pathlib import Path
sys.path.insert(0, "/home/claude/fe-em-fatos/pipeline")
from script_parser import parse

def norm(w): return re.sub(r"[^\w]", "", unicodedata.normalize("NFKD", w.lower()).encode("ascii", "ignore").decode())
ep, src, wj = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
scenes = parse((ep / "roteiro.md").read_text())
tw = [w for w in json.load(open(wj))["words"] if w["type"] == "word"]
sw, owner = [], []
for i, s in enumerate(scenes):
    for w in s["text"].split(): sw.append(w); owner.append(i)
sm = difflib.SequenceMatcher(a=[norm(w) for w in sw], b=[norm(w["text"]) for w in tw], autojunk=False)
s2t = {}
for a, b, n in sm.get_matching_blocks():
    for k in range(n): s2t[a + k] = b + k
print("palavras roteiro", len(sw), "transcritas", len(tw), "casadas", len(s2t))
dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(src)],capture_output=True,text=True).stdout)
# primeira e última palavra transcrita de cada cena
first, last = {}, {}
for si, ti in sorted(s2t.items()):
    o = owner[si]; first.setdefault(o, ti); last[o] = ti
cuts = [0.0]
for i in range(1, len(scenes)):
    a, b = tw[last[i-1]]["end"], tw[first[i]]["start"]
    cuts.append((a + b) / 2); print(f"cena {i+1}: corte {cuts[-1]:.2f} (pausa {b-a:.2f})  '{tw[first[i]]['text']}'")
cuts.append(dur)
(ep / "audio").mkdir(exist_ok=True)
for i, s in enumerate(scenes):
    a, b = cuts[i], cuts[i+1]
    out = ep / "audio" / f"cena{i+1:02d}.mp3"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",f"{a:.3f}","-to",f"{b:.3f}","-i",str(src),"-ar","48000","-b:a","192k",str(out)],check=True)
    s["dur"] = b - a
    s["words"] = [{"t": tw[k]["text"], "s": round(tw[k]["start"] - a, 3), "e": round(tw[k]["end"] - a, 3)}
                  for k in range(len(tw)) if a <= tw[k]["start"] < b]
    print(i+1, round(s["dur"],1), len(s["words"]), s["title"])
(ep / "cenas.json").write_text(json.dumps(scenes, ensure_ascii=False, indent=1))
