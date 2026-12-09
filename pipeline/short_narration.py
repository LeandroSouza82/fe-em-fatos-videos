"""Narração dos Shorts frase a frase, para a legenda bater com a fala."""
import json, subprocess
from pathlib import Path
import tts
from short_captions import split_sentences

GAP = 0.12  # respiro entre frases (s)

def build(spec, work: Path, label):
    """Gera narracao.wav e devolve [(frase, início, duração)] e a duração total."""
    cache = work / "frases.json"
    if cache.exists():
        d = json.loads(cache.read_text()); return [tuple(x) for x in d["frases"]], d["total"]
    sents = split_sentences(spec["text"]); files, timing, t = [], [], 0.0
    for i, s in enumerate(sents):
        f = work / f"f{i:02d}.mp3"; d = tts.synthesize(s, f, f"{label}-f{i:02d}")
        files.append(f); timing.append((s, t, d)); t += d + GAP
    inputs = sum((["-i", str(f)] for f in files), [])
    pads = "".join(f"[{i}:a]aresample=48000,apad=pad_dur={GAP}[p{i}];" for i in range(len(files)))
    cat = "".join(f"[p{i}]" for i in range(len(files))) + f"concat=n={len(files)}:v=0:a=1[a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", pads + cat,
                    "-map", "[a]", "-ac", "2", str(work / "narracao.wav")], check=True)
    cache.write_text(json.dumps({"frases": timing, "total": t}, ensure_ascii=False))
    return timing, t
