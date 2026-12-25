"""Ce que toutes les pages partagent : apps, réseaux sociaux, vidéos, versions, menu et pied de page.

Pour faire évoluer le site, il suffit d'ajouter une ligne ici puis de relancer build.py :
- nouvelle app      → APPS_LIST (et sa page source prism….html, sa fiche dans meta.py)
- nouveau réseau    → SOCIAL (une adresse vide = réseau prêt mais pas affiché)
- nouvelle vidéo    → VIDEOS (la première est la plus récente ; image img/videos/<nom>.jpg)
- nouvelle version  → sorties.json (les phrases viennent du catalogue de fonctions, 15 langues)
Textes : i18n/commun.json, fabriqué par vf-tc/site-textes.py.
"""
import html
import json
import os
import re

SRC = os.path.dirname(os.path.abspath(__file__))
esc = html.escape

APPS_LIST = [
    ("prismtune", "PrismTune", "img/icon.png?v=2", "id6841170456", "com.prismtune.app"),
    ("prismpractice", "PrismPractice", "img/practice-icon.png?v=2", "id6841957527", ""),
    ("prismpitch", "PrismPitch", "img/pitch-icon.png?v=2", "id6841727010", "com.prismtune.pitch"),
    ("prismflow", "PrismFlow", "img/flow-icon.png?v=2", "id6842072084", "com.prismtune.flow"),
]
NAME = {p: n for p, n, *_ in APPS_LIST}

SOCIAL = [
    ("YouTube", "https://www.youtube.com/channel/UCeotnayKEzNgViLocr8URzA",
     '<path d="M23.5 6.19a3.02 3.02 0 0 0-2.12-2.14C19.5 3.55 12 3.55 12 3.55s-7.5 0-9.38.5A3.02 3.02 0 0 0 .5 6.19C0 8.07 0 12 0 12s0 3.93.5 5.81a3.02 3.02 0 0 0 2.12 2.14c1.88.5 9.38.5 9.38.5s7.5 0 9.38-.5a3.02 3.02 0 0 0 2.12-2.14C24 15.93 24 12 24 12s0-3.93-.5-5.81zM9.55 15.57V8.43L15.82 12z"/>'),
    ("TikTok", "https://www.tiktok.com/@prismtune.studio",
     '<path d="M16.6 0h-4.1v16.4a3.45 3.45 0 1 1-2.44-3.3V8.9a7.55 7.55 0 1 0 6.54 7.48V8.02a9.7 9.7 0 0 0 5.68 1.83V5.76A5.7 5.7 0 0 1 16.6 0z"/>'),
    ("Reddit", "",
     '<path d="M24 12.1a2.63 2.63 0 0 0-4.45-1.9 12.9 12.9 0 0 0-6.6-2.07l1.13-4.1 3.4.8a1.9 1.9 0 1 0 .2-1.26l-4.2-.98a.66.66 0 0 0-.78.46l-1.36 4.95a12.9 12.9 0 0 0-6.9 2.1A2.63 2.63 0 1 0 1.5 14.5c-.03.24-.05.48-.05.73 0 4 4.72 7.27 10.55 7.27s10.55-3.26 10.55-7.27c0-.25-.02-.49-.05-.73A2.63 2.63 0 0 0 24 12.1zM6.3 13.9a1.75 1.75 0 1 1 3.5 0 1.75 1.75 0 0 1-3.5 0zm9.86 5.06c-1.1.96-2.6 1.44-4.16 1.44s-3.06-.48-4.16-1.44a.6.6 0 0 1 .8-.9c.87.76 2.1 1.14 3.36 1.14s2.49-.38 3.36-1.14a.6.6 0 1 1 .8.9zm-.2-3.31a1.75 1.75 0 1 1 0-3.5 1.75 1.75 0 0 1 0 3.5z"/>'),
    ("X", "",
     '<path d="M18.9 1.15h3.68l-8.04 9.19L24 22.85h-7.4l-5.8-7.59-6.64 7.59H.47l8.6-9.83L0 1.15h7.6l5.24 6.94zM17.6 20.64h2.04L6.49 3.24H4.3z"/>'),
]

# nom de l'image, YouTube, app, titre (langue neutre : œuvre ou nom)
VIDEOS = [
    ("epoques", "G68KSeje-18", "prismtune", "1978, 1984, 1998, 2026"),
    ("bourdon", "joO2qWkROmA", "prismpractice", "Flight of the Bumblebee"),
    ("options", "IZ3epY5aDpA", "prismtune", "Still got old MP3s?"),
    ("radio", "jYjCSYJiEAE", "prismtune", "Radio Around the World"),
    ("elise", "cK19WxmTAKI", "prismpitch", "Für Elise in Drop D"),
    ("lune", "QyiAK9X47pI", "prismflow", "Clair de lune"),
    ("bach", "sJo2oTGWRIo", "prismpractice", "Bach, Cello Prelude"),
    ("grieg", "4XK_KjyPEDo", "prismtune", "In the Hall of the Mountain King"),
    ("shard", "uSEYaIPNSWw", "prismtune", "Prism Shard"),
]

LANGS = ["en", "fr", "es", "de", "it", "pt", "ar", "nl", "pl", "ru", "tr", "id", "ja", "ko", "zh"]
T = json.load(open(os.path.join(SRC, "i18n", "commun.json"), encoding="utf-8"))
CATALOGUE = {"pt": "pt-BR", "zh": "zh-Hans"}


def t(key, lang):
    return T[key][LANGS.index(lang)]


def e(key, lang):
    return esc(t(key, lang), quote=False)


def social_links(lang, cls="social"):
    links = "".join(f'<a href="{u}" target="_blank" rel="me noopener"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">{p}</svg>{n}</a>'
                    for n, u, p in SOCIAL if u)
    return f'<div class="{cls}">{links}</div>'


def header(page, lang):
    here = lambda p: ' aria-current="page"' if p == page else ""
    apps = "".join(f'<a href="{p}.html"{here(p)}><img src="{i}" alt="" width="40" height="40"><span><b>{n}</b><small>{e("kind." + p, lang)}</small></span></a>'
                   for p, n, i, *_ in APPS_LIST)
    tools = "".join(f'<a href="{p}.html"{here(p)}><span><b>{e("nav." + p, lang)}</b></span></a>' for p in ("tuner", "metronome"))
    menu = lambda key, inner, on: f'<details class="menu"{" data-on" if on else ""}><summary>{e(key, lang)}</summary><div class="sheet">{inner}</div></details>'
    others = [("videos", "nav.videos"), ("news", "nav.news"), ("press", "nav.press")]
    burger = apps + '<hr>' + tools + "".join(f'<a href="{p}.html"{here(p)}><span><b>{e(k, lang)}</b></span></a>' for p, k in others) + f'<a href="./#contact"><span><b>{e("nav.contact", lang)}</b></span></a>'
    return f'''<header class="top">
    <a class="brand" href="./"><img src="img/studio-icon.png?v=2" alt="" width="32" height="32">PrismTune Studio</a>
    <nav class="nav">
      {menu("nav.menu", burger, False).replace('class="menu"', 'class="menu burger"')}
      {menu("nav.apps", apps, page in NAME)}
      {menu("nav.tools", tools, page in ("tuner", "metronome"))}
      <a href="videos.html"{here("videos")}>{e("nav.videos", lang)}</a>
      <a href="news.html"{here("news")}>{e("nav.news", lang)}</a>
      <a href="./#contact">{e("nav.contact", lang)}</a>
      <div class="lang" role="group"></div>
    </nav>
  </header>'''


def footer(page, lang):
    apps = "".join(f'<li><a href="{p}.html">{n}</a></li>' for p, n, *_ in APPS_LIST)
    links = lambda items: "".join(f'<li><a href="{h}">{e(k, lang)}</a></li>' for h, k in items)
    guides = '<li><a href="guides.html">Guides</a></li>' if lang in ("en", "fr") else ""  # pages en anglais et en français seulement (guides.py)
    policies = "".join(f'<li><a href="{"" if p == "prismtune" else p + "-"}privacy-policy.html">{n}</a></li>' for p, n, *_ in APPS_LIST)
    return f'''<footer>
    <div class="foot">
      <div class="who">
        <p class="brand"><img src="img/studio-icon.png?v=2" alt="" width="32" height="32">PrismTune Studio</p>
        <p>{e("foot.tag", lang)}</p>
        <h2>{e("foot.follow", lang)}</h2>
        {social_links(lang)}
      </div>
      <div><h2>{e("nav.apps", lang)}</h2><ul>{apps}</ul></div>
      <div><h2>{e("nav.tools", lang)}</h2><ul>{links([("tuner.html", "nav.tuner"), ("metronome.html", "nav.metronome")])}</ul></div>
      <div><h2>{e("foot.studio", lang)}</h2><ul>{links([("news.html", "nav.news"), ("videos.html", "nav.videos"), ("press.html", "nav.press")])}{guides}{links([("./#contact", "nav.contact")])}</ul></div>
      <div><h2>{e("foot.privacy", lang)}</h2><ul>{policies}</ul></div>
    </div>
    <p class="mentions"><a href="mailto:contact@prismtunestudio.com">contact@prismtunestudio.com</a><br>{e("foot.hosting", lang)}<br>© 2026 PrismTune Studio. {e("foot.marks", lang)}</p>
  </footer>'''


def videos(lang, n=None):
    """Vignettes ; YouTube n'est chargé qu'au clic (studio.js). Sans JavaScript, le lien ouvre YouTube."""
    items = "".join(f'''<a class="vid" href="https://youtube.com/shorts/{y}" data-yt="{y}" target="_blank" rel="noopener" aria-label="{esc(t("vid.play", lang))} – {esc(title)}">
        <img src="img/videos/{f}.jpg" alt="" width="540" height="960" loading="lazy"><i class="go"></i><span><b lang="zxx">{esc(title)}</b><small>{NAME[a]}</small></span></a>'''
                    for f, y, a, title in VIDEOS[:n])
    return f'<div class="vids{"" if n else " all"}">{items}</div>'


def news(lang, n=None):
    cat = {a: {x["id"]: x["texte"] for x in v} for a, v in json.load(open(os.path.join(SRC, "fonctions-site.json"), encoding="utf-8")).items()}
    out = []
    icon = {p: i for p, _, i, *_ in APPS_LIST}
    for r in json.load(open(os.path.join(SRC, "sorties.json"), encoding="utf-8"))[:n]:
        y, m, d = r["date"].split("-")
        states = "".join(f'<li class="{r[k]}"><b>{label}</b> {e("news." + r[k], lang)}</li>' for k, label in (("iphone", "iPhone, iPad" if r.get("ipad") else "iPhone"), ("android", "Android")) if r.get(k))
        lines = "".join(f"<li>{esc(cat[r['app']][i][CATALOGUE.get(lang, lang)], quote=False)}</li>" for i in (r["points"][:3] if n else r["points"]))
        out.append(f'''<article class="ver" id="{r["app"]}-{r["version"].replace(".", "-")}">
        <header><a href="prism{r["app"]}.html"><img src="{icon["prism" + r["app"]]}" alt="" width="56" height="56"></a><div><h{3 if n else 2}>{NAME["prism" + r["app"]]} {r["version"]}</h{3 if n else 2}><time datetime="{r["date"]}">{r["date"]}</time><ul class="where">{states}</ul></div></header>
        <ul class="points">{lines}</ul></article>''')
    return f'<div class="vers{" short" if n else ""}">{"".join(out)}</div>'


def tools(lang):
    return f'''<div class="toolpair"><a class="tuner" href="tuner.html"><span class="fan" dir="ltr" aria-hidden="true">{"<i></i>" * 9}</span><b>{e("nav.tuner", lang)}</b></a><a class="metro" href="metronome.html"><span class="bars" dir="ltr" aria-hidden="true"><i></i><i></i><i></i><i></i></span><b>{e("nav.metronome", lang)}</b></a></div>'''


def stores(app, lang):
    _, n, i, ios, android = next(x for x in APPS_LIST if x[0] == app)
    apple = lang if os.path.exists(os.path.join(os.path.dirname(SRC), "img", "badges", f"white-{lang}.svg")) else "en"
    out = f'<a class="badge-store" href="https://apps.apple.com/app/{ios}" target="_blank" rel="noopener"><img src="img/badges/white-{apple}.svg" alt="App Store" height="48"></a>'
    if android:
        out += f'<a class="badge-store" href="https://play.google.com/store/apps/details?id={android}" target="_blank" rel="noopener"><img src="img/badges/gplay-{lang}.png" alt="Google Play" height="48"></a>'
    return f'<div class="stores">{out}</div>'


def screens(app, lang):
    return '<div class="gallery six">' + "".join(f'<figure><img src="img/{app}-ecran{k}-{lang}.jpg" alt="Capture {k}" loading="lazy" width="552" height="1200"></figure>' for k in range(1, 7)) + "</div>"


def files(lang):
    """Dossier de presse : fabriqué par vf-tc/site-presse.py dans presse/."""
    size = lambda f: f"{os.path.getsize(os.path.join(os.path.dirname(SRC), 'presse', f)) / 1e6:.1f}".replace(".", "," if lang == "fr" else ".") + (" Mo" if lang == "fr" else " MB")
    out = f'<a href="presse/PrismTuneStudio-logos.zip"><img src="img/studio-icon.png?v=2" alt="" width="180" height="180" loading="lazy">{e("press.logos", lang)}<small>ZIP, {size("PrismTuneStudio-logos.zip")}</small></a>'
    for p, n, i, *_ in APPS_LIST:
        out += f'<a href="presse/{n}-screenshots.zip"><img src="{i}" alt="" width="180" height="180" loading="lazy">{n}<small>{e("press.shots", lang)}. ZIP, {size(n + "-screenshots.zip")}</small></a>'
    return f'<div class="files">{out}</div>'


def fill(s, page, lang):
    """Remplace <!--bloc--> et [[clé]] dans une page source."""
    blocks = {"entete": lambda: header(page, lang), "pied": lambda: footer(page, lang), "videos": lambda: videos(lang), "videos4": lambda: videos(lang, 4),
              "versions": lambda: news(lang), "versions2": lambda: news(lang, 2), "outils": lambda: tools(lang), "reseaux": lambda: social_links(lang),
              "stores-pitch": lambda: stores("prismpitch", lang), "fichiers": lambda: files(lang), "ecrans-pitch": lambda: screens("pitch", lang), "ecrans-practice": lambda: screens("practice", lang)}
    for k, f in blocks.items():
        mark = f"<!--{k}-->"
        if mark in s:
            s = s.replace(mark, f())
    for k in set(re.findall(r"\[\[([a-z0-9.]+)\]\]", s)):
        s = s.replace(f"[[{k}]]", esc(t(k, lang)))
    return s


# Pages construites entièrement depuis la table commune : titre et description pour les moteurs de recherche.
SUFFIX = " – PrismTune Studio"
PAGE_META = {"videos": ("nav.videos", "vid.meta"), "news": ("nav.news", "news.sub"), "press": ("nav.press", "press.about"),
             "tuner": ("nav.tuner", "tuner.meta"), "metronome": ("nav.metronome", "metro.meta")}


def meta(page, lang):
    a, b = PAGE_META[page]
    return t(a, lang) + SUFFIX, t(b, lang)
