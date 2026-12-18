"""assemble.py com legendas pelos tempos reais de cada palavra (cenas.json com 'words')."""
import sys, re
sys.path.insert(0, "/home/claude/fe-em-fatos/pipeline")
import captions, assemble

def build(scenes, starts, out, max_chars=48):
    lines = [captions.HEADER]
    for s, t0 in zip(scenes, starts):
        ws = s.get("words") or []
        cur = []
        def flush():
            if cur:
                txt = " ".join(w["t"] for w in cur)
                a, b = t0 + cur[0]["s"], t0 + cur[-1]["e"] + 0.15
                lines.append(f"Dialogue: 0,{captions._ts(a)},{captions._ts(b)},Leg,,0,0,0,,{txt}\n")
                cur.clear()
        for w in ws:
            if cur and len(" ".join(x["t"] for x in cur)) + len(w["t"]) + 1 > max_chars: flush()
            cur.append(w)
            if re.search(r"[.!?…:]$", w["t"]): flush()
        flush()
    open(out, "w").write("".join(lines))

captions.build = build
assemble.captions = captions
assemble.main(sys.argv[1])
