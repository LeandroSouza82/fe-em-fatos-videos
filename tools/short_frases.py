"""Prepara build/frases.json e build/narracao.wav de um Short a partir da narração ElevenLabs + palavras (Scribe)."""
import json, re, subprocess, sys, difflib, unicodedata
from pathlib import Path
sys.path.insert(0, "/home/claude/fe-em-fatos/pipeline")
from short_captions import split_sentences
def norm(w): return re.sub(r"[^\w]", "", unicodedata.normalize("NFKD", w.lower()).encode("ascii","ignore").decode())
sd, mp3, wj = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
spec = json.loads((sd / "spec.json").read_text()); work = sd / "build"; work.mkdir(exist_ok=True)
tw = [w for w in json.load(open(wj))["words"] if w["type"] == "word"]
sents = split_sentences(spec["text"]); sw, own = [], []
for i, s in enumerate(sents):
    for w in s.split(): sw.append(w); own.append(i)
sm = difflib.SequenceMatcher(a=[norm(w) for w in sw], b=[norm(w["text"]) for w in tw], autojunk=False)
m = {}
for a, b, n in sm.get_matching_blocks():
    for k in range(n): m[a+k] = b+k
t0 = tw[0]["start"]; timing = []
for i, s in enumerate(sents):
    idx = [m[j] for j in range(len(sw)) if own[j] == i and j in m]
    if not idx:   # frase não casada: usa as palavras transcritas entre a frase anterior e a próxima
        prev = max([m[j] for j in range(len(sw)) if own[j] < i and j in m], default=-1)
        nxt = min([m[j] for j in range(len(sw)) if own[j] > i and j in m], default=len(tw))
        idx = list(range(prev + 1, nxt)) or [max(prev, 0)]
    a, b = tw[min(idx)]["start"] - t0, tw[max(idx)]["end"] - t0
    timing.append((s, round(a, 3), round(b - a, 3)))
total = tw[-1]["end"] - t0
subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",f"{t0:.3f}","-t",f"{total+0.05:.3f}","-i",str(mp3),"-ar","48000","-ac","2",str(work/"narracao.wav")],check=True)
(work / "frases.json").write_text(json.dumps({"frases": timing, "total": total}, ensure_ascii=False))
for x in timing: print(x)
print("total", round(total, 2))
