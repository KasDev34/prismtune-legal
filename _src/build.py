"""Fabrique les pages publiées du site à partir des pages sources multilingues de _src/.

Usage (depuis le dossier du site) : python3 -I _src/build.py
- Anglais : à la racine (index.html, prismtune.html…), c'est aussi la version par défaut (x-default).
- Autres langues : fr/, es/, de/, it/, pt/, ar/ (une adresse par langue, pour Google).
- Chaque page : une seule langue, titre et description traduits (meta.py), liens hreflang, données schema.org,
  aperçu de partage (Open Graph / X), sélecteur de langue en liens.
- Menu, pied de page, réseaux, vidéos, versions : studio.py (une seule liste pour tout le site).
- Crée aussi sitemap.xml, puis lance guides.py (guides, 404, llms.txt). Le dossier _src n'est pas publié par GitHub Pages (Jekyll ignore les dossiers « _ »).
Les nouveaux textes {{clé}} viennent de i18n/<langue>.json. Les blocs lang existants restent pris en charge.
PRISMTUNE_OUTPUT_DIR permet de vérifier les pages dans un dossier distinct, sans remplacer le site.
"""
import html
import json
import os
import re
import sys
from functools import lru_cache

SRC = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(SRC)
OUTPUT = os.environ.get("PRISMTUNE_OUTPUT_DIR") or SITE
sys.path.insert(0, SRC)
from meta import META, APPS  # noqa: E402
import studio  # noqa: E402

BASE = "https://prismtunestudio.com/"
LANGS = ["en", "fr", "es", "de", "it", "pt", "ar", "nl", "pl", "ru", "tr", "id", "ja", "ko", "zh"]
# Langues fabriquées depuis l'anglais avec _src/i18n/<langue>.json (texte anglais → traduction)
I18N = LANGS[7:]
LOCALE = {"en": "en_US", "fr": "fr_FR", "es": "es_ES", "de": "de_DE", "it": "it_IT", "pt": "pt_BR", "ar": "ar_AR", "nl": "nl_NL", "pl": "pl_PL", "ru": "ru_RU",
          "tr": "tr_TR", "id": "id_ID", "ja": "ja_JP", "ko": "ko_KR", "zh": "zh_CN"}
NAMES = {"en": "English", "fr": "Français", "es": "Español", "de": "Deutsch", "it": "Italiano", "pt": "Português", "ar": "العربية", "nl": "Nederlands", "pl": "Polski", "ru": "Русский",
         "tr": "Türkçe", "id": "Indonesia", "ja": "日本語", "ko": "한국어", "zh": "简体中文"}
SHOT = {"en": "screenshot", "fr": "capture d'écran", "es": "captura de pantalla", "de": "Screenshot", "it": "schermata",
        "pt": "captura de tela", "ar": "لقطة شاشة", "nl": "screenshot", "pl": "zrzut ekranu", "ru": "снимок экрана", "tr": "ekran görüntüsü", "id": "tangkapan layar",
        "ja": "スクリーンショット", "ko": "스크린샷", "zh": "截图"}
SCREEN = {"en": "{} screen", "fr": "Écran de {}", "es": "Pantalla de {}", "de": "{}-Bildschirm", "it": "Schermata di {}",
          "pt": "Tela do {}", "ar": "شاشة {}", "nl": "Scherm van {}", "pl": "Ekran {}", "ru": "Экран {}", "tr": "{} ekranı", "id": "Layar {}", "ja": "{}の画面", "ko": "{} 화면", "zh": "{} 界面"}
PAGES = ["index", *studio.NAME, *studio.PAGE_META]


def langs_of(page):
    """Langues d'une page : toutes, sauf si studio.PAGE_LANGS en donne moins (ex. un guide en deux langues)."""
    return studio.PAGE_LANGS.get(page, LANGS)


@lru_cache(maxsize=None)
def translations(lang):
    path = os.path.join(SRC, "i18n", lang + ".json")
    if lang in LANGS[2:7] and not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def localize(s, lang, page):
    """Passe la version anglaise d'une page source dans une autre langue (_src/i18n)."""
    d = translations(lang)
    out, pos = [], 0
    for m in re.finditer(r'<(\w+)\b[^>]*\blang="en"[^>]*>', s):
        tag = m.group(1)
        if m.start() < pos or tag == "html":
            continue
        head = m.group(0).replace('lang="en"', f'lang="{lang}"')
        if tag == "img":  # capture ou badge dans la langue si le fichier existe
            def local(x):
                new = re.sub(r"-en(\.\w+)$", rf"-{lang}\1", x.group(1))
                return f'src="{new if os.path.exists(os.path.join(SITE, new)) else x.group(1)}"'
            out += [s[pos:m.start()], re.sub(r'src="([^"]+)"', local, head)]
            pos = m.end()
            continue
        i, depth = m.end(), 1
        pat = re.compile(r"<(/?)" + tag + r"\b[^>]*>")
        while depth:
            n = pat.search(s, i)
            depth += -1 if n.group(1) else 1
            i = n.end()
        inner = s[m.end():n.start()]
        if re.search(r"<(?:div|ul|li|h\d|p|figure|span|em)\b", inner):
            inner = re.sub(r">([^<>]+)<", lambda x: ">" + x.group(1).replace(x.group(1).strip(), d.get(x.group(1).strip(), x.group(1).strip())) + "<" if x.group(1).strip() else x.group(0), ">" + inner + "<")[1:-1]
            inner = re.sub(r'src="(img/[^"]+)-en(\.\w+)"', lambda x: f'src="{x.group(1)}-{lang}{x.group(2)}"' if os.path.exists(os.path.join(SITE, f"{x.group(1)}-{lang}{x.group(2)}")) else x.group(0), inner)
        else:
            inner = d.get(inner.strip(), inner)
        out += [s[pos:m.start()], head, inner]
        pos = n.start()
    out.append(s[pos:])
    for p in META:
        META[p].setdefault(lang, tuple(d.get(x, x) for x in META[p]["en"]))
    return "".join(out)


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
    title, desc = META[page][lang] if page in META else studio.meta(page, lang)
    t, d = html.escape(title, quote=True), html.escape(desc, quote=True)
    social = BASE + (APPS[page]["social"] if page in APPS else "img/social-studio.jpg")
    lines = [
        f"<title>{t}</title>",
        f'<meta name="description" content="{d}">',
        f'<link rel="canonical" href="{url(lang, page)}">',
    ]
    lines += [f'<link rel="alternate" hreflang="{l}" href="{url(l, page)}">' for l in langs_of(page)]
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
    if page in APPS and APPS[page]["sorti"]:  # bandeau App Store natif de Safari sur iPhone
        lines.append(f'<meta name="apple-itunes-app" content="app-id={APPS[page]["store"].rsplit("/id", 1)[1]}">')
    return "\n".join(lines) + "\n"


def schema(page, lang):
    org = {"@type": "Organization", "name": "PrismTune Studio", "url": BASE,
           "logo": BASE + "img/studio-icon.png", "email": "contact@prismtunestudio.com",  # tout le reste
           "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": "support@prismtunestudio.com"}, "sameAs": [u for _, u, _ in studio.SOCIAL if u]}
    if page == "index":
        apps = [{"@type": "MobileApplication", "name": a["name"], "url": url(lang, p)} for p, a in APPS.items()]
        return {"@context": "https://schema.org", "@graph": [
            dict(org, **{"@id": BASE + "#studio"}),
            {"@type": "WebSite", "name": "PrismTune Studio", "url": url(lang, page), "inLanguage": lang,
             "publisher": {"@id": BASE + "#studio"}},
            {"@type": "ItemList", "itemListElement": [dict(position=i + 1, **{"@type": "ListItem", "item": a})
                                                      for i, a in enumerate(apps)]}]}
    if page not in APPS:
        title, desc = studio.meta(page, lang)
        node = {"@type": "WebPage", "name": title, "description": desc, "url": url(lang, page), "inLanguage": lang, "publisher": org}
        if page in studio.TOOLS:
            node.update({"@type": "WebApplication", "name": studio.t("nav." + page, lang), "applicationCategory": "MultimediaApplication", "operatingSystem": "Any",
                         "browserRequirements": "Web Audio", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}})
        return dict({"@context": "https://schema.org"}, **node)
    a = APPS[page]
    android = next(x[4] for x in studio.APPS_LIST if x[0] == page)  # vide tant que l'app n'est pas publique sur Google Play
    stores = ([a["store"]] if a["sorti"] else []) + ([f"https://play.google.com/store/apps/details?id={android}"] if android else [])
    out = {"@context": "https://schema.org", "@type": "MobileApplication", "name": a["name"],
            "description": META[page][lang][1], "url": url(lang, page), "inLanguage": lang,
            "operatingSystem": "iOS, Android" if android else "iOS", "sameAs": stores, "isAccessibleForFree": True, "applicationCategory": a["category"],
            "image": BASE + a["icon"], "screenshot": BASE + a["social"],
            "offers": [{"@type": "Offer", "price": "0", "priceCurrency": "EUR"}]
                      + ([{"@type": "Offer", "name": a["name"] + " Premium", "price": "4.99", "priceCurrency": "EUR", "description": "One-time purchase"}] if a["premium"] else []),
            "author": org, "publisher": org}
    if stores:
        out["installUrl"] = stores[0]
    return out


def lang_switch(page, lang):
    """Sélecteur : un lien par langue (Google suit les liens, pas les boutons)."""
    up = "" if lang == "en" else "../"
    links = []
    for l in langs_of(page):
        href = up + ("" if l == "en" else l + "/") + ("" if page == "index" else page + ".html")
        href = href or "./"
        cur = ' aria-current="true"' if l == lang else ""
        links.append(f'          <a href="{href}" hreflang="{l}"{cur}>{NAMES[l]}</a>')
    return ('<details class="langs"><summary aria-label="Language"><span class="long">' + NAMES[lang] + '</span><span class="short">' + lang.upper() + '</span></summary><div class="lang">\n' + "\n".join(links) + "\n      </div></details>")


def keep_together(s, lang):
    """Espaces insécables : « 4,99 € », « 100 % » partout, et la ponctuation française, pour ne jamais couper à cet endroit."""
    def text(m):
        x = re.sub(r"(?<=\d) (?=[€%])", "\u00a0", m[0])
        return re.sub(r" (?=[?!:;»])|(?<=«) ", "\u00a0", x) if lang == "fr" else x
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", s, flags=re.S)
    return "".join(p if i % 2 else re.sub(r"(?<=>)[^<>]+(?=<)", text, p) for i, p in enumerate(parts))


def build(page, lang):
    s = open(os.path.join(SRC, page + ".html"), encoding="utf-8").read()
    if lang in I18N:
        s = localize(s, lang, page)
    s = strip_other_langs(s, lang)
    s = studio.fill(s, page, lang)  # menu, pied de page, vidéos, versions… communs à toutes les pages
    # Les clés sont du texte brut. L'anglais sert de repli pendant la traduction.
    strings = translations(lang)
    if lang not in ("fr", "en"):
        strings = {**translations("en"), **strings}
    s = re.sub(r"\{\{([a-z0-9_.]+)\}\}", lambda m: html.escape(strings[m[1]], quote=False), s)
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
        s = re.sub(r'(src|href|poster|data-src|data-petit|data-base|data-demo)="(img/|audio/|video/|presse/|js/|lieux/|polices/|site\.css|app\.js|studio\.js|outils-|lang\.js|privacy-policy|prism\w+-privacy-policy)',
                   r'\1="../\2', s)
    # pages françaises : ouvrir directement la partie française des politiques de confidentialité
    if lang == "fr":
        s = re.sub(r'href="(\.\./(?:prism\w+-)?privacy-policy\.html)"', r'href="\1#fr"', s)
    # lang.js dans l'en-tête (redirection éventuelle avant l'affichage, page anglaise seulement)
    js = "lang.js?v=3" if lang == "en" else "../lang.js?v=3"
    s = re.sub(r'\s*<script src="(\.\./)?lang\.js[^"]*"></script>', "", s)
    s = s.replace("</head>", f'<script src="{js}"></script>\n<script src="{"" if lang == "en" else "../"}mesure.js?v=1"></script>\n<script>document.documentElement.classList.add("js")</script>\n</head>', 1)
    s = keep_together(s, lang)
    if lang == "ar":
        s = s.replace('<html lang="ar"', '<html lang="ar" dir="rtl"', 1)
    folder = OUTPUT if lang == "en" else os.path.join(OUTPUT, lang)
    os.makedirs(folder, exist_ok=True)
    open(os.path.join(folder, page + ".html"), "w", encoding="utf-8").write(s)


def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for page in PAGES:
        for lang in langs_of(page):
            out.append(f"  <url><loc>{url(lang, page)}</loc>")
            out += [f'    <xhtml:link rel="alternate" hreflang="{l}" href="{url(l, page)}"/>' for l in langs_of(page)]
            out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url("en", page)}"/>')
            out.append("  </url>")
    for p in [a["politique"] for a in studio.APPS]:
        out.append(f"  <url><loc>{BASE}{p}.html</loc></url>")
    out.append("</urlset>")
    open(os.path.join(OUTPUT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(out) + "\n")


if __name__ == "__main__":
    for p in PAGES:
        for l in langs_of(p):
            build(p, l)
    sitemap()
    print("ok :", sum(len(langs_of(p)) for p in PAGES), "pages + sitemap.xml")
    # Les guides se refont à la suite : seul, ce script laisserait un plan du site sans eux.
    import subprocess
    subprocess.run([sys.executable, "-I", os.path.join(SRC, "guides.py")], check=True)
