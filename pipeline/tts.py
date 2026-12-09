"""Narração com Google Cloud TTS (Chirp 3 HD), protegida pela trava de uso."""
import base64, json, subprocess, urllib.request
from config import SECRETS, VOICE, SPEAKING_RATE
from usage_guard import reserve

URL = "https://texttospeech.googleapis.com/v1/text:synthesize"

def synthesize(text, out_path, label=""):
    reserve(len(text), label)
    body = {"input": {"text": text},
            "voice": {"languageCode": "pt-BR", "name": VOICE},
            "audioConfig": {"audioEncoding": "MP3", "speakingRate": SPEAKING_RATE,
                            "sampleRateHertz": 48000}}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "X-Goog-Api-Key": SECRETS.read_text().strip()})
    data = json.load(urllib.request.urlopen(req, timeout=120))
    open(out_path, "wb").write(base64.b64decode(data["audioContent"]))
    return duration(out_path)

def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return float(r.stdout.strip())
