"""Gera um MP3 de narração por cena e salva as durações."""
import json, sys
from pathlib import Path
from script_parser import parse
from tts import synthesize

ep = Path(sys.argv[1])
scenes = parse((ep / "roteiro.md").read_text())
(ep / "audio").mkdir(exist_ok=True)
for i, s in enumerate(scenes, 1):
    out = ep / "audio" / f"cena{i:02d}.mp3"
    if not out.exists():
        s["dur"] = synthesize(s["text"], out, f"{ep.name} cena {i}")
    else:
        from tts import duration; s["dur"] = duration(out)
    print(i, round(s["dur"], 1), s["title"])
(ep / "cenas.json").write_text(json.dumps(scenes, ensure_ascii=False, indent=1))
print("total", round(sum(s["dur"] for s in scenes), 1), "s")
