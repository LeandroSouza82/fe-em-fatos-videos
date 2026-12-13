"""Monta um Short vertical: narração, imagens em movimento, título, legendas, trilha e inscreva-se.
Uso: python3 short_assemble.py <pasta_do_short>  (com spec.json)"""
import json, os, subprocess, sys, zlib
from pathlib import Path
from config import BRAND, FONT_TITLE
import music_bed, short_captions, short_clip, short_loop, short_narration
from subscribe_overlay import CLICK1, CLICK2, W as OV_W, H as OV_H

LEAD, TAIL = 0.3, 1.2   # silêncio antes da fala / folga no fim

def run(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)

def main(sd):
    sd = Path(sd); spec = json.loads((sd / "spec.json").read_text()); work = sd / "build"; work.mkdir(exist_ok=True)
    loop = short_loop.enabled(spec)
    lead, tail = (short_loop.LEAD, short_loop.TAIL) if loop else (LEAD, TAIL)
    timing, speech = short_narration.build(spec, work, sd.name)
    total = round(lead + speech + tail, 2)
    # 1) imagens: duração igual para cada entrada, cortes secos
    shots = short_loop.shots(spec) if loop else spec["shots"]; lst = []
    wsum = sum(s.get("w", 1) for s in shots)        # "w": peso do plano (clipes animados costumam ter 2)
    for i, s in enumerate(shots):
        out = work / f"s{i:02d}.mp4"; each = total * s.get("w", 1) / wsum
        if not out.exists():
            short_clip.clip(sd.parent.parent / s["img"], each, out, s.get("motion", "zoom"), s.get("focus", 0.5))
        lst.append(f"file '{out}'\n")
    (work / "lista.txt").write_text("".join(lst))
    run("-f", "concat", "-safe", "0", "-i", str(work / "lista.txt"), "-c", "copy", str(work / "imagens.mp4"))
    # 2) áudio: narração + trilha com ducking + cliques do inscreva-se
    music = work / "trilha.wav"
    seed = zlib.crc32(sd.name.encode()) % 1000
    if not music.exists():
        if loop: short_loop.seamless_music(music_bed.build, total, seed, music)
        else: music_bed.build(total, seed, music)
    cta = next((t0 for s, t0, d in timing if "inscreva" in s.lower()), timing[-1][1]) + lead - 0.4
    ms = int(lead * 1000); c1, c2 = int((cta + CLICK1) * 1000), int((cta + CLICK2) * 1000)
    fades = "" if loop else f",afade=t=in:st=0:d=1,afade=t=out:st={total-2}:d=2"
    fc = (f"[0:a]adelay={ms}|{ms},apad,asplit=2[nar][key];"
          f"[1:a]volume=0.30{fades}[mus];"
          f"[mus][key]sidechaincompress=threshold=0.03:ratio=6:attack=30:release=600[musd];"
          f"[2:a]volume=0.5,adelay={c1}|{c1}[k1];[3:a]volume=0.5,adelay={c2}|{c2}[k2];"
          f"[nar][musd][k1][k2]amix=inputs=4:normalize=0,alimiter=limit=0.95[a]")
    run("-i", str(work / "narracao.wav"), "-i", str(music), "-i", str(BRAND / "clique.wav"), "-i", str(BRAND / "clique.wav"),
        "-filter_complex", fc, "-map", "[a]", "-t", f"{total}", "-c:a", "aac", "-b:a", "192k", str(work / "audio.m4a"))
    # 3) título + legendas + inscreva-se queimados, junção final
    ass = work / "legendas.ass"
    short_captions.build(spec["headline"], [(s, t0 + lead, d) for s, t0, d in timing], ass, total)
    fontdir = os.path.dirname(FONT_TITLE)
    vf = (f"[1:v]scale=iw*1.3:ih*1.3,setpts=PTS-STARTPTS+{cta}/TB[ov];"
          f"[0:v][ov]overlay=({short_clip.SW}-{int(OV_W*1.3)})/2:470:eof_action=pass,"
          f"ass={ass}:fontsdir={fontdir}[v]")
    final = sd / f"{sd.name}.mp4"; part = sd / f"{sd.name}.part.mp4"
    run("-i", str(work / "imagens.mp4"), "-i", str(BRAND / "inscreva_overlay.mov"), "-i", str(work / "audio.m4a"),
        "-filter_complex", vf, "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "copy", "-t", f"{total}", "-movflags", "+faststart", str(part))
    os.replace(part, final); print("ok", final, total, "s")

if __name__ == "__main__":
    main(sys.argv[1])
