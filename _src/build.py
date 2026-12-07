"""Fabrique les pages publiées du site à partir des pages sources multilingues de _src/.

Usage (depuis le dossier du site) : python3 -I _src/build.py
- Anglais : à la racine (index.html, prismtune.html…), c'est aussi la version par défaut (x-default).
- Autres langues : fr/, es/, de/, it/, pt/, ar/ (une adresse par langue, pour Google).
- Chaque page : une seule langue, titre et description traduits (meta.py), liens hreflang, données schema.org,
  aperçu de partage (Open Graph / X), sélecteur de langue en liens.
- Crée aussi sitemap.xml. Le dossier _src n'est pas publié par GitHub Pages (Jekyll ignore les dossiers « _ »).
On modifie les textes dans _src/*.html (une copie par langue, attribut lang) puis on relance ce script.
"""
import html
import json
import os
import re
import sys

SRC = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(SRC)
sys.path.insert(0, SRC)
from meta import META, APPS  # noqa: E402

BASE = "https://prismtunestudio.com/"
LANGS = ["en", "fr", "es", "de", "it", "pt", "ar"]
LOCALE = {"en": "en_US", "fr": "fr_FR", "es": "es_ES", "de": "de_DE", "it": "it_IT", "pt": "pt_BR", "ar": "ar_AR"}
NAMES = {"en": "English", "fr": "Français", "es": "Español", "de": "Deutsch", "it": "Italiano", "pt": "Português", "ar": "العربية"}
SHOT = {"en": "screenshot", "fr": "capture d'écran", "es": "captura de pantalla", "de": "Screenshot", "it": "schermata",
        "pt": "captura de tela", "ar": "لقطة شاشة"}
SCREEN = {"en": "{} screen", "fr": "Écran de {}", "es": "Pantalla de {}", "de": "{}-Bildschirm", "it": "Schermata di {}",
          "pt": "Tela do {}", "ar": "شاشة {}"}
PAGES = ["index", "prismtune", "prismpractice", "prismpitch", "prismflow"]


def url(lang, page):
    """Adresse publique d'une page (index = dossier)."""
    folder = "" if lang == "en" else lang + "/"
    return BASE + folder + ("" if page == "index" else page + ".html")


def strip_other_langs(s, lang):
    """Retire les éléments dont l'attribut lang n'est pas celui de la page (sauf <html>)."""
    out, pos = [], 0
    for m in re.finditer(r'<(\w+)\b[^>]*\blang="(\w+)"[^>]*>', s):
        if m.start() < pos:
            continue
        tag, l = m.group(1), m.group(2)
        if tag == "html" or l == lang:
            continue
        if tag in ("img", "br", "meta", "link", "input"):
            end = m.end()
        else:
            i, depth = m.end(), 1
            pat = re.compile(r"<(/?)" + tag + r"\b[^>]*>")
            while depth:
                n = pat.search(s, i)
                depth += -1 if n.group(1) else 1
                i = n.end()
            end = i
        out.append(s[pos:m.start()])
        pos = end
    out.append(s[pos:])
    return "".join(out)


def head_block(page, lang):
    title, desc = META[page][lang]
    t, d = html.escape(title, quote=True), html.escape(desc, quote=True)
    social = BASE + (APPS[page]["social"] if page in APPS else "img/social-studio.jpg")
    lines = [
        f"<title>{t}</title>",
        f'<meta name="description" content="{d}">',
        f'<link rel="canonical" href="{url(lang, page)}">',
    ]
    lines += [f'<link rel="alternate" hreflang="{l}" href="{url(l, page)}">' for l in LANGS]
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{url("en", page)}">')
    lines += [
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="PrismTune Studio">',
        f'<meta property="og:title" content="{t}">',
        f'<meta property="og:description" content="{d}">',
        f'<meta property="og:url" content="{url(lang, page)}">',
        f'<meta property="og:image" content="{social}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:locale" content="{LOCALE[lang]}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<script type="application/ld+json">{json.dumps(schema(page, lang), ensure_ascii=False)}</script>',
    ]
    return "\n".join(lines) + "\n"


def schema(page, lang):
    org = {"@type": "Organization", "name": "PrismTune Studio", "url": BASE,
           "logo": BASE + "img/studio-icon.png", "email": "contact@prismtunestudio.com"}
    if page == "index":
        apps = [{"@type": "MobileApplication", "name": a["name"], "url": url(lang, p)} for p, a in APPS.items()]
        return {"@context": "https://schema.org", "@graph": [
            dict(org, **{"@id": BASE + "#studio"}),
            {"@type": "WebSite", "name": "PrismTune Studio", "url": url(lang, page), "inLanguage": lang,
             "publisher": {"@id": BASE + "#studio"}},
            {"@type": "ItemList", "itemListElement": [dict(position=i + 1, **{"@type": "ListItem", "item": a})
                                                      for i, a in enumerate(apps)]}]}
    a = APPS[page]
    return {"@context": "https://schema.org", "@type": "MobileApplication", "name": a["name"],
            "description": META[page][lang][1], "url": url(lang, page), "inLanguage": lang,
            "operatingSystem": "iOS, Android", "applicationCategory": a["category"],
            "image": BASE + a["icon"], "screenshot": BASE + a["social"], "installUrl": a["store"],
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            "author": org, "publisher": org}


def lang_switch(page, lang):
    """Sélecteur : un lien par langue (Google suit les liens, pas les boutons)."""
    up = "" if lang == "en" else "../"
    links = []
    for l in LANGS:
        href = up + ("" if l == "en" else l + "/") + ("" if page == "index" else page + ".html")
        href = href or "./"
        cur = ' aria-current="true"' if l == lang else ""
        links.append(f'        <a href="{href}" hreflang="{l}" title="{NAMES[l]}"{cur}>{l.upper()}</a>')
    return ('<div class="lang" role="navigation" aria-label="Langue / Language">\n' + "\n".join(links) + "\n      </div>")


def build(page, lang):
    s = open(os.path.join(SRC, page + ".html"), encoding="utf-8").read()
    s = strip_other_langs(s, lang)
    # en-tête : on remplace titre, description, canonical et Open Graph par le bloc de la langue
    s = re.sub(r"<title>.*?</title>\s*", "", s, flags=re.S)
    s = re.sub(r'\s*<link rel="canonical"[^>]*>', "", s)
    s = re.sub(r'\s*<meta (name="description"|property="og:[^"]*")[^>]*>', "", s)
    s = s.replace('<meta name="viewport" content="width=device-width, initial-scale=1">\n',
                  '<meta name="viewport" content="width=device-width, initial-scale=1">\n' + head_block(page, lang), 1)
    s = re.sub(r'<html lang="\w+">', f'<html lang="{lang}"' + (' data-root="1"' if lang == "en" else "") + ">", s, 1)
    # sélecteur de langue
    s = re.sub(r'<div class="lang" role="group".*?</div>', lang_switch(page, lang), s, count=1, flags=re.S)
    # textes alternatifs des images, dans la langue de la page
    name = APPS[page]["name"] if page in APPS else "PrismTune Studio"
    s = re.sub(r'alt="(Screenshot|Capture|Captura de tela|Captura|Schermata|لقطة شاشة) (\d)"',
               lambda m: f'alt="{name} – {SHOT[lang]} {m.group(2)}"', s)
    s = re.sub(r'alt="(Prism\w+) screen"', lambda m: f'alt="{SCREEN[lang].format(m.group(1))}"', s)
    # chemins : les pages de langue sont un dossier plus bas
    if lang != "en":
        s = re.sub(r'(src|href)="(img/|style\.css|lang\.js|privacy-policy|prism\w+-privacy-policy)',
                   r'\1="../\2', s)
    # pages françaises : ouvrir directement la partie française des politiques de confidentialité
    if lang == "fr":
        s = re.sub(r'href="(\.\./(?:prism\w+-)?privacy-policy\.html)"', r'href="\1#fr"', s)
    # lang.js dans l'en-tête (redirection éventuelle avant l'affichage, page anglaise seulement)
    js = "lang.js?v=2" if lang == "en" else "../lang.js?v=2"
    s = re.sub(r'\s*<script src="(\.\./)?lang\.js[^"]*"></script>', "", s)
    s = s.replace("</head>", f'<script src="{js}"></script>\n</head>', 1)
    if lang == "ar":
        s = s.replace('<main>', '<main dir="rtl">', 1)
    folder = SITE if lang == "en" else os.path.join(SITE, lang)
    os.makedirs(folder, exist_ok=True)
    open(os.path.join(folder, page + ".html"), "w", encoding="utf-8").write(s)


def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for page in PAGES:
        for lang in LANGS:
            out.append(f"  <url><loc>{url(lang, page)}</loc>")
            out += [f'    <xhtml:link rel="alternate" hreflang="{l}" href="{url(l, page)}"/>' for l in LANGS]
            out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url("en", page)}"/>')
            out.append("  </url>")
    for p in ["privacy-policy", "prismpractice-privacy-policy", "prismpitch-privacy-policy", "prismflow-privacy-policy"]:
        out.append(f"  <url><loc>{BASE}{p}.html</loc></url>")
    out.append("</urlset>")
    open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(out) + "\n")


if __name__ == "__main__":
    for p in PAGES:
        for l in LANGS:
            build(p, l)
    sitemap()
    print("ok :", len(PAGES) * len(LANGS), "pages + sitemap.xml")
