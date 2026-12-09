"""Baixa as imagens listadas em imagens.tsv do episódio."""
import sys, time
from pathlib import Path
from commons_fetch import fetch

ep = Path(sys.argv[1]); d = ep / "img"; d.mkdir(exist_ok=True)
for line in (ep / "imagens.tsv").read_text().splitlines():
    key, title, w, _ = line.split("\t")
    out = d / f"{key}.jpg"
    if out.exists() and out.stat().st_size > 10000: continue
    try: print(key, fetch(title, out, int(w)), flush=True)
    except Exception as e: print(key, "ERRO", e, flush=True)
    time.sleep(20)
