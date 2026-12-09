"""Lê o roteiro em markdown: '## Cena NN — Título' seguido do texto narrado."""
import re

def parse(md_text):
    scenes = []
    for block in re.split(r"^## ", md_text, flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        scenes.append({"title": head.strip(), "text": " ".join(body.split())})
    return scenes
