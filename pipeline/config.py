"""Configuração central do pipeline Fé em Fatos."""
from pathlib import Path

ROOT = Path("/home/claude/fe-em-fatos")
SECRETS = Path("/home/claude/.secrets/google_tts_key")
LEDGER = ROOT / "uso_voz.json"

VOICE = "pt-BR-Chirp3-HD-Fenrir"
SPEAKING_RATE = 0.95
MONTHLY_CHAR_CAP = 900_000  # trava: 90% do 1 milhão grátis do Chirp 3 HD

WIDTH, HEIGHT, FPS = 1920, 1080, 30

FONT_TITLE = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
FONT_BODY = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
BRAND = ROOT / "brand"
SCENE_PAD = 0.6          # respiro depois de cada cena (s)
XFADE = 1.0              # transição entre imagens dentro da cena (s)
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30"]
