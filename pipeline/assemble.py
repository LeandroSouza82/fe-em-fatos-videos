"""Monta o episódio completo: vinheta + cenas + encerramento, narração, trilha, legendas."""
import json, subprocess, os, sys
from pathlib import Path
from config import BRAND, SCENE_PAD, ENC, FONT_BODY, HEIGHT
from subscribe_overlay import CLICK1, CLICK2, H as OV_H

SUB_AT = 6.0   # "Inscreva-se" animado logo após a vinheta (s)

def cta_times(scenes, starts):
    """Momentos em que a narração diz 'inscreva-se' (tempo proporcional ao texto da cena)."""
    out = []
    for s, st in zip(scenes, starts):
        i = s["text"].lower().find("inscreva-se")
        if i >= 0: out.append(max(st, st + s["dur"] * i / len(s["text"]) - 0.4))
    return out
import captions, scene_builder, textcard, music_bed, zlib

def run(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)

def main(ep):
    ep = Path(ep); scenes = json.loads((ep / "cenas.json").read_text())
    plan = json.loads((ep / "plano.json").read_text())      # cena -> imagens / cartelas
    work = ep / "build"; work.mkdir(exist_ok=True)
    intro_d, outro_d = 4.0, 7.0
    # 1) vídeo de cada cena
    vids = []
    for i, s in enumerate(scenes, 1):
        out = work / f"cena{i:02d}.mp4"; dur = s["dur"] + SCENE_PAD
        if not out.exists():
            imgs = []
            for item in plan[str(i)]:
                if isinstance(item, dict):           # cartela de texto
                    p = work / f"card{i:02d}_{len(imgs)}.jpg"
                    textcard.make(p, item["text"], item.get("sub", ""), ep / "img" / f"{item['bg']}.jpg" if item.get("bg") else None)
                    imgs.append(str(p))
                elif item.startswith("clip"):            # clipe animado
                    imgs.append(str(ep / "clips" / f"{item}.mp4"))
                else:
                    imgs.append(str(ep / "img" / f"{item}.jpg"))
            scene_builder.build(imgs, dur, out, seed=i)
        vids.append(out)
    # 2) vinhetas sem áudio, mesmo encoder
    for name in ("abertura", "encerramento"):
        v = work / f"{name}_v.mp4"
        if not v.exists(): run("-i", str(BRAND / f"{name}.mp4"), "-an", "-c:v", "copy", str(v))
    lst = work / "lista.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in [work / "abertura_v.mp4", *vids, work / "encerramento_v.mp4"]))
    run("-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(work / "video.mp4"))
    # 3) linha do tempo da narração
    starts, t = [], intro_d
    for s in scenes: starts.append(t); t += s["dur"] + SCENE_PAD
    total = t + outro_d
    times = [SUB_AT] + cta_times(scenes, starts)
    inputs, fc, labs = [], [], []
    for i, (s, st) in enumerate(zip(scenes, starts)):
        inputs += ["-i", str(ep / "audio" / f"cena{i+1:02d}.mp3")]
        ms = int(st * 1000); fc.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[n{i}]"); labs.append(f"[n{i}]")
    k = len(scenes)
    inputs += ["-i", str(BRAND / "abertura.mp4"), "-i", str(BRAND / "encerramento.mp4")]
    oms = int((total - outro_d) * 1000)
    fc.append(f"[{k}:a]aformat=channel_layouts=stereo[ia]")
    fc.append(f"[{k+1}:a]aformat=channel_layouts=stereo,adelay={oms}|{oms}[oa]")
    music = work / "trilha.wav"
    if not music.exists():
        music_bed.build(total, zlib.crc32(ep.name.encode()) % 1000, music)
    inputs += ["-i", str(music)]
    fc.append(f"[{k+2}:a]aformat=channel_layouts=stereo,volume=0.32,afade=t=in:st=0:d=2,afade=t=out:st={total-4}:d=4[mus]")
    for _ in times:
        for ct in (CLICK1, CLICK2):
            inputs += ["-i", str(BRAND / "clique.wav")]
    clk, j = [], 0
    for t0 in times:
        for ct in (CLICK1, CLICK2):
            ms = int((t0 + ct) * 1000); fc.append(f"[{k+3+j}:a]volume=0.5,adelay={ms}|{ms}[c{j}]"); clk.append(f"[c{j}]"); j += 1
    fc.append("".join(labs) + f"amix=inputs={k}:normalize=0,asplit=2[nar][key]")
    fc.append("[mus][key]sidechaincompress=threshold=0.03:ratio=6:attack=30:release=600[musd]")
    fc.append("[nar][ia][oa][musd]" + "".join(clk) + f"amix=inputs={4+j}:normalize=0,alimiter=limit=0.95[a]")
    run(*inputs, "-filter_complex", ";".join(fc), "-map", "[a]", "-t", f"{total:.2f}", "-c:a", "aac", "-b:a", "192k", str(work / "audio.m4a"))
    # 4) legendas queimadas + junção final
    ass = work / "legendas.ass"; captions.build(scenes, starts, ass)
    fontdir = os.path.dirname(FONT_BODY)
    final = ep / f"{ep.name}.mp4"; part = str(final) + ".part.mp4"
    oy = HEIGHT - OV_H - 150
    ov_in, chain, last = [], [], "[0:v]"
    for n, t0 in enumerate(times):
        ov_in += ["-i", str(BRAND / "inscreva_overlay.mov")]
        chain.append(f"[{n+2}:v]setpts=PTS-STARTPTS+{t0:.2f}/TB[o{n}]")
        chain.append(f"{last}[o{n}]overlay=60:{oy}:eof_action=pass[b{n}]"); last = f"[b{n}]"
    chain.append(f"{last}ass={ass}:fontsdir={fontdir}[v]")
    run("-i", str(work / "video.mp4"), "-i", str(work / "audio.m4a"), *ov_in,
        "-filter_complex", ";".join(chain), "-map", "[v]", "-map", "1:a", *ENC, "-c:a", "copy", "-shortest", "-movflags", "+faststart", part)
    print("inscreva-se em:", [round(x, 1) for x in times])
    os.replace(part, final)
    print("ok", final, round(total, 1), "s")

if __name__ == "__main__":
    main(sys.argv[1])
