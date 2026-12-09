"""Busca imagens no Wikimedia Commons com licença e autor."""
import json, sys, time, urllib.parse, urllib.request, urllib.error

UA = {"User-Agent": "FeEmFatosBot/1.0 (canal YouTube Fe em Fatos)"}
API = "https://commons.wikimedia.org/w/api.php"

def search(term, limit=12):
    q = {"action": "query", "generator": "search", "gsrsearch": term, "gsrnamespace": 6,
         "gsrlimit": limit, "prop": "imageinfo", "iiprop": "url|size|extmetadata",
         "format": "json"}
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(q), headers=UA)
    for attempt in range(5):
        try:
            data = json.load(urllib.request.urlopen(req, timeout=30)); break
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(10 * (attempt + 1))
    else:
        raise RuntimeError("Commons rate limit")
    out = []
    for p in (data.get("query", {}).get("pages", {}) or {}).values():
        ii = p["imageinfo"][0]; md = ii.get("extmetadata", {})
        g = lambda k: (md.get(k, {}) or {}).get("value", "")
        out.append({"title": p["title"], "w": ii["width"], "h": ii["height"],
                    "thumb": ii.get("thumburl"), "license": g("LicenseShortName"),
                    "artist": g("Artist")[:120], "date": g("DateTimeOriginal")[:40]})
    return out

if __name__ == "__main__":
    for r in search(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 12):
        if r["w"] >= r["h"] * 0.9:
            print(f'{r["title"]} | {r["w"]}x{r["h"]} | {r["license"]} | {r["date"]}')
