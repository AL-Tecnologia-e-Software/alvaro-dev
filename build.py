#!/usr/bin/env python3
"""Gera o site estático (PT, EN, ES) a partir de src/. Rode: python3 build.py"""
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
SITE = "https://al-software.com"
NAME = "AL Software"
LANGS = ["pt", "en", "es"]
DEFAULT = "pt"
PAGES = {"home": "/", "alvaro": "/alvaro/"}
OG_IMAGES = {"pt": "/assets/og.png", "en": "/assets/og-en.png", "es": "/assets/og-es.png"}

CONTACTS = [
    ("E-mail", "alvinho.leal@live.com", "mailto:alvinho.leal@live.com"),
    ("WhatsApp", "(81) 99372-7854", "https://wa.me/5581993727854"),
    ("LinkedIn", "/in/alvaro-leal", "https://linkedin.com/in/alvaro-leal"),
    ("GitHub", "@alvarolealdel", "https://github.com/alvarolealdel"),
]

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Black'
    '&family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap">'
)

# Quem escolheu EN/ES no switcher e cai numa URL em PT (sem prefixo) vai para o seu idioma.
# Sem preferência salva, ninguém é redirecionado (evita atrapalhar o Google).
LANG_REDIRECT = (
    "<script>(function(){try{var l=localStorage.getItem('alLang'),p=location.pathname;"
    "if((l==='en'||l==='es')&&!/^\\/(en|es)(\\/|$)/.test(p))location.replace('/'+l+p+location.hash);}catch(e){}})();</script>"
)

T = {lang: json.loads((SRC / "i18n" / f"{lang}.json").read_text(encoding="utf-8")) for lang in LANGS}


def url(lang, page):
    return T[lang]["lang"]["prefix"] + PAGES[page]


def lookup(d, path):
    for k in path.split("."):
        d = d[k]
    return d


def e(s):
    return escape(str(s))


# ---------- blocos renderizados no build (conteúdo já vem no HTML) ----------

def r_pillars(t):
    return "".join(f'<div class="pillar"><h3>{e(x["h"])}</h3><p>{e(x["p"])}</p></div>' for x in t["home"]["about"]["pillars"])


def r_services(t):
    return "".join(
        f'<div class="svc"><span class="i">{i:02d}</span><h3>{e(x["h"])}</h3><p>{e(x["p"])}</p></div>'
        for i, x in enumerate(t["home"]["services"]["items"], 1))


def r_products(t):
    out = []
    for x in t["home"]["products"]["items"]:
        more = f'<a class="more" href="{e(x["href"])}" target="_blank" rel="noopener">{e(t["home"]["products"]["more"])}</a>' if x.get("href") else ""
        out.append(
            f'<div class="prod"><div class="prod__h"><h3>{e(x["n"])}</h3><span class="tag{" live" if x.get("live") else ""}">{e(x["tag"])}</span></div>'
            f'<p>{e(x["p"])}</p><div class="stack">{e(x["stack"])}</div>{more}</div>')
    return "".join(out)


def r_steps(t):
    return "".join(
        f'<li class="step"><div class="k">{i}</div><h3>{e(x["h"])}</h3><p>{e(x["p"])}</p></li>'
        for i, x in enumerate(t["home"]["process"]["steps"], 1))


def r_skills(t):
    return "".join(
        f'<div class="skill"><h3>{e(g["h"])}</h3><div class="tags">' + "".join(f"<span>{e(s)}</span>" for s in g["t"]) + "</div></div>"
        for g in t["alvaro"]["skills"]["groups"])


def r_jobs(t):
    return "".join(
        f'<div class="job"><div class="job__top"><h3>{e(j["role"])}</h3><span class="dt">{e(j["dt"])}</span></div>'
        f'<div class="co">{e(j["co"])}</div><ul>' + "".join(f"<li>{e(b)}</li>" for b in j["bullets"]) + "</ul></div>"
        for j in t["alvaro"]["exp"]["jobs"])


def r_projects(t):
    return "".join(
        f'<div class="proj"><div class="proj__h"><h3>{e(p["n"])}</h3><span class="kind">{e(p["kind"])}</span></div>'
        f'<p>{e(p["p"])}</p><div class="stack">{e(p["stack"])}</div></div>'
        for p in t["alvaro"]["projects"]["items"])


def r_langs(t):
    return "".join(f'<li class="lang"><span>{e(a)}</span><b>{e(b)}</b></li>' for a, b in t["alvaro"]["facts"]["langs"])


def r_certs(t):
    return "".join(f'<li class="cert">{e(a)} <em>· {e(b)}</em></li>' for a, b in t["alvaro"]["facts"]["certs"])


def r_contacts():
    return "".join(
        f'<a class="crow" href="{e(h)}" target="_blank" rel="noopener"><span><span class="k">{e(k)}</span><br>'
        f'<span class="v">{e(v)}</span></span><span class="arr">↗</span></a>'
        for k, v, h in CONTACTS)


def r_langswitch(lang, page):
    links = []
    for l in LANGS:
        m = T[l]["lang"]
        cur = ' aria-current="true"' if l == lang else ""
        links.append(f'<a href="{url(l, page)}" hreflang="{m["html"]}" lang="{m["html"]}" data-lang="{l}" title="{e(m["name"])}"{cur}>{m["label"]}</a>')
    return f'<span class="lang" role="group" aria-label="{e(T[lang]["common"]["lang_aria"])}">' + "".join(links) + "</span>"


# ---------- metadados ----------

def jsonld(lang, page):
    t = T[lang]
    org = {
        "@type": "Organization", "@id": SITE + "/#org", "name": NAME, "url": SITE + url(lang, "home"),
        "logo": SITE + "/assets/icon-512.png", "image": SITE + OG_IMAGES[lang],
        "description": t["meta"]["org_description"], "email": "alvinho.leal@live.com", "telephone": "+55-81-99372-7854",
        "address": {"@type": "PostalAddress", "addressLocality": "Recife", "addressRegion": "PE", "addressCountry": "BR"},
        "areaServed": "Worldwide", "founder": {"@id": SITE + "/alvaro/#person"},
        "sameAs": ["https://github.com/AL-Tecnologia-e-Software"],
    }
    person = {
        "@type": "Person", "@id": SITE + "/alvaro/#person", "name": "Álvaro Leal de Lima", "alternateName": "Álvaro Leal",
        "url": SITE + url(lang, "alvaro"), "jobTitle": t["meta"]["job_title"], "worksFor": {"@id": SITE + "/#org"},
        "address": {"@type": "PostalAddress", "addressLocality": "Recife", "addressRegion": "PE", "addressCountry": "BR"},
        "knowsLanguage": ["pt", "en", "es"],
        "knowsAbout": ["React", "TypeScript", "Angular", "React Native", "Java", "Spring Boot", "Node.js", "Liferay DXP", "Jest", "Playwright"],
        "sameAs": ["https://linkedin.com/in/alvaro-leal", "https://github.com/alvarolealdel"],
    }
    if page == "home":
        extra = {"@type": "WebSite", "@id": SITE + "/#site", "name": NAME, "url": SITE + "/", "inLanguage": [T[l]["lang"]["html"] for l in LANGS], "publisher": {"@id": SITE + "/#org"}}
    else:
        extra = {"@type": "ProfilePage", "url": SITE + url(lang, "alvaro"), "inLanguage": t["lang"]["html"], "mainEntity": {"@id": SITE + "/alvaro/#person"}}
    return json.dumps({"@context": "https://schema.org", "@graph": [org, person, extra]}, ensure_ascii=False)


def meta_head(lang, page):
    t, m = T[lang], T[lang]["meta"][page]
    full = SITE + url(lang, page)
    title, desc = e(m["title"]), e(m["description"])
    img = SITE + OG_IMAGES[lang]
    tags = [
        f"<title>{title}</title>",
        f'<meta name="description" content="{desc}">',
        f'<meta name="keywords" content="{e(m["keywords"])}">',
        '<meta name="author" content="Álvaro Leal">',
        '<meta name="robots" content="index, follow">',
        f'<link rel="canonical" href="{full}">',
    ]
    tags += [f'<link rel="alternate" hreflang="{T[l]["lang"]["html"]}" href="{SITE + url(l, page)}">' for l in LANGS]
    tags += [
        f'<link rel="alternate" hreflang="x-default" href="{SITE + url(DEFAULT, page)}">',
        '<meta name="theme-color" content="#f1efe6" media="(prefers-color-scheme: light)">',
        '<meta name="theme-color" content="#140f11" media="(prefers-color-scheme: dark)">',
        '<link rel="icon" href="/favicon.ico" sizes="any">',
        '<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">',
        '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">',
        '<link rel="manifest" href="/site.webmanifest">',
        f'<meta property="og:type" content="{"website" if page == "home" else "profile"}">',
        f'<meta property="og:site_name" content="{NAME}">',
        f'<meta property="og:locale" content="{t["lang"]["og"]}">',
    ]
    tags += [f'<meta property="og:locale:alternate" content="{T[l]["lang"]["og"]}">' for l in LANGS if l != lang]
    tags += [
        f'<meta property="og:url" content="{full}">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{desc}">',
        f'<meta property="og:image" content="{img}">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{e(t["meta"]["og_alt"])}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{title}">',
        f'<meta name="twitter:description" content="{desc}">',
        f'<meta name="twitter:image" content="{img}">',
        f'<script type="application/ld+json">{jsonld(lang, page)}</script>',
    ]
    if lang == DEFAULT:
        tags.append(LANG_REDIRECT)
    return "\n".join(tags)


# ---------- template ----------

def render(tpl, lang, page):
    t = T[lang]
    blocks = {
        "home_url": url(lang, "home"), "alvaro_url": url(lang, "alvaro"),
        "langswitch": r_langswitch(lang, page), "contacts": r_contacts(),
        "pillars": r_pillars(t), "services": r_services(t), "products": r_products(t), "steps": r_steps(t),
        "skills": r_skills(t), "jobs": r_jobs(t), "projects": r_projects(t), "langs": r_langs(t), "certs": r_certs(t),
    }

    def sub(mt):
        key = mt.group(1)
        if key.startswith("!"):
            return blocks[key[1:]]
        val = lookup(t, key)
        return val if key.endswith("_html") else e(val)

    return re.sub(r"\{\{\s*([!\w.]+)\s*\}\}", sub, tpl)


base_css = (SRC / "base.css").read_text(encoding="utf-8")
base_js = (SRC / "base.js").read_text(encoding="utf-8")

for page in PAGES:
    frag = (SRC / f"{page}.html").read_text(encoding="utf-8")
    for lang in LANGS:
        head, body = render(frag, lang, page).split("</style>", 1)
        head = head.replace("<!-- BASE -->", meta_head(lang, page) + "\n" + FONTS + "\n<style>\n" + base_css + "</style>")
        body = body.replace("<!-- BASE_JS -->", "<script>\n" + base_js + "</script>")
        html = (
            f'<!doctype html>\n<html lang="{T[lang]["lang"]["html"]}">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            + head + "</style>\n</head>\n<body>\n" + body.strip() + "\n</body>\n</html>\n"
        )
        out = url(lang, page).strip("/")
        dest = ROOT / out / "index.html" if out else ROOT / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html, encoding="utf-8")
        print(f"{page}.html [{lang}] -> {dest.relative_to(ROOT)} ({len(html)} bytes)")

urls = []
for page in PAGES:
    for lang in LANGS:
        alts = "".join(
            f'    <xhtml:link rel="alternate" hreflang="{T[l]["lang"]["html"]}" href="{SITE + url(l, page)}"/>\n' for l in LANGS)
        urls.append(f"  <url>\n    <loc>{SITE + url(lang, page)}</loc>\n{alts}  </url>\n")
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "".join(urls) + "</urlset>\n", encoding="utf-8")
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
