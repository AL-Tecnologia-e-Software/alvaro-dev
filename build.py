#!/usr/bin/env python3
"""Gera as páginas estáticas a partir de src/. Rode: python3 build.py"""
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
PAGES = {"home.html": "index.html", "alvaro.html": "alvaro/index.html"}

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Black'
    '&family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap">'
)

base_css = (SRC / "base.css").read_text(encoding="utf-8")
base_js = (SRC / "base.js").read_text(encoding="utf-8")

for src, out in PAGES.items():
    frag = (SRC / src).read_text(encoding="utf-8")
    head, body = frag.split("</style>", 1)
    head = head.replace("<!-- BASE -->", FONTS + "\n<style>\n" + base_css + "</style>")
    body = body.replace("<!-- BASE_JS -->", "<script>\n" + base_js + "</script>")
    html = (
        '<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        + head + "</style>\n</head>\n<body>\n" + body.strip() + "\n</body>\n</html>\n"
    )
    dest = ROOT / out
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    print(f"{src} -> {out} ({len(html)} bytes)")
