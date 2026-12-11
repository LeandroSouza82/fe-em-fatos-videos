"""Coloca a abertura do apresentador (clipe do Canva, 15 s) antes do vídeo longo.

O clipe vem do Canva create-video (h3max, 16:9) com o apresentador fixo do canal.
Este módulo só normaliza (1920x1080, 30 fps, som em -16 LUFS) e junta.
Uso: python3 host_intro.py <clipe_apresentador.mp4> <video_longo.mp4> <saida.mp4>
"""
import subprocess, sys
from config import WIDTH, HEIGHT, FPS

def build(host, main, out):
    fc = (f"[0:v]scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase:flags=lanczos,"
          f"crop={WIDTH}:{HEIGHT},fps={FPS},setsar=1,format=yuv420p,fade=t=out:st=14.6:d=0.4[v0];"
          "[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-1.5,afade=t=out:st=14.6:d=0.4[a0];"
          f"[1:v]fps={FPS},setsar=1,format=yuv420p[v1];"
          "[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];"
          "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]")
    part = str(out) + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(host), "-i", str(main),
                    "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", part], check=True)
    subprocess.run(["mv", part, str(out)], check=True)
    print("ok", out)

if __name__ == "__main__":
    build(*sys.argv[1:4])
