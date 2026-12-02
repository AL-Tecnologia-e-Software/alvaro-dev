#!/usr/bin/env python3
"""Gera as páginas estáticas a partir de src/. Rode: python3 build.py"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
SITE = "https://al-software.com"
NAME = "AL Software"
OG_IMAGE = SITE + "/assets/og.png"

ORG = {
    "@type": "Organization",
    "@id": SITE + "/#org",
    "name": NAME,
    "url": SITE + "/",
    "logo": SITE + "/assets/icon-512.png",
    "image": OG_IMAGE,
    "description": "Estúdio de desenvolvimento de software em Recife: sistemas web, SaaS, aplicativos e sites sob medida.",
    "email": "alvinho.leal@live.com",
    "telephone": "+55-81-99372-7854",
    "address": {"@type": "PostalAddress", "addressLocality": "Recife", "addressRegion": "PE", "addressCountry": "BR"},
    "areaServed": "BR",
    "founder": {"@id": SITE + "/alvaro/#person"},
    "sameAs": ["https://github.com/AL-Tecnologia-e-Software"],
}
PERSON = {
    "@type": "Person",
    "@id": SITE + "/alvaro/#person",
    "name": "Álvaro Leal de Lima",
    "alternateName": "Álvaro Leal",
    "url": SITE + "/alvaro/",
    "jobTitle": "Engenheiro de Software",
    "worksFor": {"@id": SITE + "/#org"},
    "address": {"@type": "PostalAddress", "addressLocality": "Recife", "addressRegion": "PE", "addressCountry": "BR"},
    "knowsAbout": ["React", "TypeScript", "Angular", "React Native", "Java", "Spring Boot", "Node.js", "Liferay DXP", "Jest", "Playwright"],
    "sameAs": ["https://linkedin.com/in/alvaro-leal", "https://github.com/alvarolealdel"],
}

PAGES = [
    {
        "src": "home.html", "out": "index.html", "path": "/", "og_type": "website",
        "title": "AL Software · Desenvolvimento de software sob medida em Recife",
        "description": "AL Software, estúdio de desenvolvimento de software em Recife. Sistemas web, SaaS, aplicativos mobile e sites sob medida, do protótipo à produção.",
        "keywords": "desenvolvimento de software, software sob medida, SaaS, aplicativos, sites, React, Java, Spring Boot, Node.js, Recife, Pernambuco",
        "jsonld": [ORG, PERSON, {"@type": "WebSite", "@id": SITE + "/#site", "name": NAME, "url": SITE + "/", "inLanguage": "pt-BR", "publisher": {"@id": SITE + "/#org"}}],
    },
    {
        "src": "alvaro.html", "out": "alvaro/index.html", "path": "/alvaro/", "og_type": "profile",
        "title": "Álvaro Leal · Fundador da AL Software",
        "description": "Álvaro Leal, fundador da AL Software. Engenheiro de software (React, TypeScript, Java): skills, experiência, projetos e contato.",
        "keywords": "Álvaro Leal, engenheiro de software, desenvolvedor front-end, React, TypeScript, Recife",
        "jsonld": [ORG, PERSON, {"@type": "ProfilePage", "url": SITE + "/alvaro/", "inLanguage": "pt-BR", "mainEntity": {"@id": SITE + "/alvaro/#person"}}],
    },
]

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Black'
    '&family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap">'
)


def meta_head(p):
    url = SITE + p["path"]
    t, d = escape(p["title"]), escape(p["description"])
    tags = [
        f"<title>{t}</title>",
        f'<meta name="description" content="{d}">',
        f'<meta name="keywords" content="{escape(p["keywords"])}">',
        '<meta name="author" content="Álvaro Leal">',
        '<meta name="robots" content="index, follow">',
        f'<link rel="canonical" href="{url}">',
        '<meta name="theme-color" content="#f1efe6" media="(prefers-color-scheme: light)">',
        '<meta name="theme-color" content="#140f11" media="(prefers-color-scheme: dark)">',
        '<link rel="icon" href="/favicon.ico" sizes="any">',
        '<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">',
        '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">',
        '<link rel="manifest" href="/site.webmanifest">',
        f'<meta property="og:type" content="{p["og_type"]}">',
        f'<meta property="og:site_name" content="{NAME}">',
        '<meta property="og:locale" content="pt_BR">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:title" content="{t}">',
        f'<meta property="og:description" content="{d}">',
        f'<meta property="og:image" content="{OG_IMAGE}">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="AL Software: software sob medida, do zero à produção">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{t}">',
        f'<meta name="twitter:description" content="{d}">',
        f'<meta name="twitter:image" content="{OG_IMAGE}">',
        '<script type="application/ld+json">'
        + json.dumps({"@context": "https://schema.org", "@graph": p["jsonld"]}, ensure_ascii=False)
        + "</script>",
    ]
    return "\n".join(tags)


base_css = (SRC / "base.css").read_text(encoding="utf-8")
base_js = (SRC / "base.js").read_text(encoding="utf-8")

for p in PAGES:
    frag = (SRC / p["src"]).read_text(encoding="utf-8")
    head, body = frag.split("</style>", 1)
    head = head.replace("<!-- BASE -->", meta_head(p) + "\n" + FONTS + "\n<style>\n" + base_css + "</style>")
    body = body.replace("<!-- BASE_JS -->", "<script>\n" + base_js + "</script>")
    html = (
        '<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        + head + "</style>\n</head>\n<body>\n" + body.strip() + "\n</body>\n</html>\n"
    )
    dest = ROOT / p["out"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    print(f'{p["src"]} -> {p["out"]} ({len(html)} bytes)')

(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}{p['path']}</loc></url>\n" for p in PAGES)
    + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
(ROOT / "site.webmanifest").write_text(json.dumps({
    "name": NAME, "short_name": NAME, "start_url": "/", "display": "standalone", "lang": "pt-BR",
    "background_color": "#f1efe6", "theme_color": "#ff6a3d",
    "icons": [
        {"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png"},
    ],
}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("sitemap.xml, robots.txt, site.webmanifest")
