"""Finaliza um Reel animado (clipe do Canva): vertical 1080x1920, título fixo no topo,
encerramento com a imagem final desfocada + chamada para o canal + inscreva-se animado.
Uso: python3 reel_finish.py <pasta_do_reel>  (com clip.mp4 e spec.json)"""
import json, os, subprocess, sys
from pathlib import Path
from config import BRAND, FONT_TITLE
import music_bed
from subscribe_overlay import CLICK1, CLICK2, W as OV_W
from short_captions import HEADER, _ts

SW, SH, END = 1080, 1920, 4.6

def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True); return float(r.stdout)

def captions(spec, clip_d, total, out):
    ev = [f"Dialogue: 0,{_ts(0)},{_ts(clip_d)},Top,,0,0,0,,{spec['headline']}\n"]
    for i, line in enumerate(spec["end_lines"]):          # chamada final, centralizada
        ev.append(f"Dialogue: 0,{_ts(clip_d + 0.2 + i * 0.5)},{_ts(total)},End{i},,0,0,0,,{{\\fad(250,0)}}{line}\n")
    styles = ("Style: End0,Anton,120,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,7,3,8,60,60,600,1\n"
              "Style: End1,Anton,104,&H0000D7FF,&H0000D7FF,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,7,3,8,60,60,900,1\n")
    open(out, "w").write(HEADER.replace("\n[Events]", styles + "\n[Events]") + "".join(ev))

def main(rd):
    rd = Path(rd); spec = json.loads((rd / "spec.json").read_text())
    clip = rd / "clip.mp4"; clip_d = probe(clip); total = round(clip_d + END, 2)
    music = rd / "fim.wav"; music_bed.build(END + 1, 7, music)
    ass = rd / "legendas.ass"; captions(spec, clip_d, total, ass)
    c1, c2 = int((clip_d + CLICK1) * 1000), int((clip_d + CLICK2) * 1000); ms = int(clip_d * 1000)
    ov_w = int(OV_W * 1.3)
    fc = (f"[0:v]scale={SW}:{SH}:force_original_aspect_ratio=increase,crop={SW}:{SH},fps=30,setsar=1,"
          f"tpad=stop_mode=clone:stop_duration={END},"
          f"boxblur=20:2:enable='gte(t,{clip_d})',eq=brightness=-0.18:enable='gte(t,{clip_d})'[bg];"
          f"[1:v]scale=iw*1.3:ih*1.3,setpts=PTS-STARTPTS+{clip_d}/TB[ov];"
          f"[bg][ov]overlay=({SW}-{ov_w})/2:1300:eof_action=pass,ass={ass}:fontsdir={os.path.dirname(FONT_TITLE)}[v];"
          f"[0:a]aresample=48000,aformat=channel_layouts=stereo,apad[ca];"
          f"[2:a]volume=0.35,afade=t=in:st=0:d=0.6,afade=t=out:st={END-1.2}:d=1.2,adelay={ms}|{ms}[m];"
          f"[3:a]volume=0.5,adelay={c1}|{c1}[k1];[4:a]volume=0.5,adelay={c2}|{c2}[k2];"
          f"[ca][m][k1][k2]amix=inputs=4:normalize=0,alimiter=limit=0.95[a]")
    final = rd / f"{rd.name}.mp4"; part = rd / f"{rd.name}.part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(clip), "-i", str(BRAND / "inscreva_overlay.mov"),
                    "-i", str(music), "-i", str(BRAND / "clique.wav"), "-i", str(BRAND / "clique.wav"),
                    "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", str(total),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(part)], check=True)
    os.replace(part, final); print("ok", final, total, "s")

if __name__ == "__main__":
    main(sys.argv[1])
