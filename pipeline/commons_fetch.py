"""Baixa arquivos do Wikimedia Commons pelo nome, com caminho calculado (sem chamar a API)."""
import hashlib, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path

UA = {"User-Agent": "FeEmFatosBot/1.0 (canal YouTube Fe em Fatos)"}
BASE = "https://upload.wikimedia.org/wikipedia/commons"

def url_for(title, width=None):
    name = title.removeprefix("File:").replace(" ", "_")
    h = hashlib.md5(name.encode()).hexdigest()
    q = urllib.parse.quote(name)
    if width:
        return f"{BASE}/thumb/{h[0]}/{h[:2]}/{q}/{width}px-{q}"
    return f"{BASE}/{h[0]}/{h[:2]}/{q}"

def fetch(title, out, orig_w):
    url = url_for(title, 1920 if orig_w > 1920 else None)
    for attempt in range(8):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
            Path(out).write_bytes(data); return len(data)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise RuntimeError(f"{e.code} {url}")
            time.sleep(45 * (attempt + 1))
    raise RuntimeError("rate limit " + url)
