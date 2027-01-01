"""Ce que toutes les pages partagent : apps, réseaux sociaux, vidéos, versions, menu et pied de page.

Pour faire évoluer le site, il suffit d'ajouter une ligne ici puis de relancer build.py :
- nouvelle app      → une ligne dans apps.json (accueil, menus, pied de page, politiques, plan du site), sa page source et ses textes
                      "bientot": true tant qu'elle n'est pas sur l'App Store (à retirer à la sortie), "android": "" tant qu'elle n'est pas publique,
                      "premium": false si tout est gratuit, "scene": une scène existante, ou un nouveau nom avec "film" (vidéo en boucle)
- nouveau lieu      → une ligne dans moments.json (page PrismFlow)
- page en quelques langues seulement (ex. un guide) → PAGE_LANGS
- nouveau réseau    → SOCIAL (une adresse vide = réseau prêt mais pas affiché)
- nouvelle vidéo    → videos.json (la première est la plus récente ; image img/videos/<nom>.jpg)
- nouvelle version  → sorties.json (les phrases viennent du catalogue de fonctions, 15 langues)
Textes : i18n/commun.json, fabriqué par vf-tc/site-textes.py.
"""
import html
import json
import os
import re

SRC = os.path.dirname(os.path.abspath(__file__))
esc = html.escape

APPS = json.load(open(os.path.join(SRC, "apps.json"), encoding="utf-8"))
MOMENTS = json.load(open(os.path.join(SRC, "moments.json"), encoding="utf-8"))


def petite(icone):
    """Icône légère (112 px, img/…-petite.webp) si elle existe, sinon l'icône d'origine."""
    f = icone.split("?")[0][:-4] + "-petite.webp"
    return f if os.path.exists(os.path.join(os.path.dirname(SRC), f)) else icone


APPS_LIST = [(a["id"], a["nom"], petite(a["icone"]), a["ios"], a["android"]) for a in APPS]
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
# La seule liste des vidéos du studio : site, YouTube et TikTok (contrôlée par PRISM/equipe/sorties.py)
VIDEOS = [(v["nom"], v["youtube"], v["app"], v["titre"]) for v in json.load(open(os.path.join(SRC, "videos.json"), encoding="utf-8")) if v["youtube"]]
# « "accueil": false » dans videos.json : la vidéo reste sur la page Vidéos, mais pas sur l'accueil
HORS_ACCUEIL = {v["nom"] for v in json.load(open(os.path.join(SRC, "videos.json"), encoding="utf-8")) if not v.get("accueil", True)}

TOOLS = ("tuner", "metronome", "slowdown")  # outils gratuits en ligne : menu, pied de page, données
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
    tools = "".join(f'<a href="{p}.html"{here(p)}><span><b>{e("nav." + p, lang)}</b></span></a>' for p in TOOLS)
    menu = lambda key, inner, on: f'<details class="menu"{" data-on" if on else ""}><summary>{e(key, lang)}</summary><div class="sheet">{inner}</div></details>'
    ici = ' aria-current="page"' if page.startswith(("guide", "visualizers", "glossary")) else ""
    guides = f'<a href="guides.html"{ici}>%s{GUIDE_NOM.get(lang, "Guides")}%s</a>'
    others = [("videos", "nav.videos"), ("news", "nav.news"), ("press", "nav.press")]
    burger = apps + '<hr>' + guides % ("<span><b>", "</b></span>") + tools + "".join(f'<a href="{p}.html"{here(p)}><span><b>{e(k, lang)}</b></span></a>' for p, k in others) + f'<a href="./#contact"><span><b>{e("nav.contact", lang)}</b></span></a>'
    return f'''<header class="top">
    <a class="brand" href="./"><img class="logo" src="img/logo-studio.webp" alt="PrismTune Studio" width="840" height="160"></a>
    <nav class="nav">
      {menu("nav.menu", burger, False).replace('class="menu"', 'class="menu burger"')}
      {menu("nav.apps", apps, page in NAME)}
      {menu("nav.tools", tools, page in TOOLS)}
      {guides % ("", "")}
      <a href="videos.html"{here("videos")}>{e("nav.videos", lang)}</a>
      <a href="news.html"{here("news")}>{e("nav.news", lang)}</a>
      <a href="./#contact">{e("nav.contact", lang)}</a>
      <div class="lang" role="group"></div>
    </nav>
  </header>'''


def footer(page, lang):
    apps = "".join(f'<li><a href="{p}.html">{n}</a></li>' for p, n, *_ in APPS_LIST)
    links = lambda items: "".join(f'<li><a href="{h}">{e(k, lang)}</a></li>' for h, k in items)
    guides = f'<li><a href="guides.html">{GUIDE_NOM.get(lang, "Guides")}</a></li>' if lang in GUIDE_LANGS else ""
    policies = "".join(f'<li><a href="{fiche(p)["politique"]}.html">{n}</a></li>' for p, n, *_ in APPS_LIST)
    adresse = ("press" if page == "press" else "support") + "@prismtunestudio.com"  # journalistes : press@ ; partout ailleurs : l'aide
    return f'''<footer>
    <div class="foot">
      <div class="who">
        <p class="brand"><img class="logo" src="img/logo-studio.webp" alt="PrismTune Studio" width="840" height="160"></p>
        <p>{e("foot.tag", lang)}</p>
        <h2>{e("foot.follow", lang)}</h2>
        {social_links(lang)}
      </div>
      <div><h2>{e("nav.apps", lang)}</h2><ul>{apps}</ul></div>
      <div><h2>{e("nav.tools", lang)}</h2><ul>{links([(p + ".html", "nav." + p) for p in TOOLS])}</ul></div>
      <div><h2>{e("foot.studio", lang)}</h2><ul>{links([("news.html", "nav.news"), ("videos.html", "nav.videos"), ("press.html", "nav.press")])}{guides}{links([("./#contact", "nav.contact")])}</ul></div>
      <div><h2>{e("foot.privacy", lang)}</h2><ul>{policies}</ul></div>
    </div>
    <p class="mentions"><a href="mailto:{adresse}">{adresse}</a><br>{e("foot.hosting", lang)}<br>© 2026 PrismTune Studio. {e("foot.marks", lang)}</p>
  </footer>'''


def videos(lang, n=None):
    """Vignettes ; YouTube n'est chargé qu'au clic (studio.js). Sans JavaScript, le lien ouvre YouTube."""
    items = "".join(f'''<a class="vid" href="https://youtube.com/shorts/{y}" data-yt="{y}" target="_blank" rel="noopener" aria-label="{esc(t("vid.play", lang))} – {esc(title)}">
        <img src="img/videos/{f}.jpg" alt="" width="540" height="960" loading="lazy"><i class="go"></i><span><b lang="zxx">{esc(title)}</b><small>{NAME.get(a, "PrismTune Studio")}</small></span></a>'''
                    for f, y, a, title in ([v for v in VIDEOS if v[0] not in HORS_ACCUEIL][:n] if n else VIDEOS))
    return f'<div class="vids{"" if n else " all"}">{items}</div>'


def news(lang, n=None, live=False):
    cat = {a: {x["id"]: x["texte"] for x in v} for a, v in json.load(open(os.path.join(SRC, "fonctions-site.json"), encoding="utf-8")).items()}
    out, ancres = [], set()
    icon = {p: i for p, _, i, *_ in APPS_LIST}
    rows = json.load(open(os.path.join(SRC, "sorties.json"), encoding="utf-8"))
    if live:  # accueil : seulement ce que l'on peut déjà télécharger
        rows = [{k: v for k, v in r.items() if k not in ("iphone", "android") or v == "live"} for r in rows if "live" in (r.get("iphone"), r.get("android"))]
    for r in rows[:n]:
        y, m, d = r["date"].split("-")
        states = "".join(f'<li class="{r[k]}"><b>{label}</b> {e("news." + r[k], lang)}</li>' for k, label in (("iphone", "iPhone, iPad" if r.get("ipad") else "iPhone"), ("android", "Android")) if r.get(k))
        lines = "".join(f"<li>{esc(cat[r['app']][i][CATALOGUE.get(lang, lang)], quote=False)}</li>" for i in (r["points"][:3] if n else r["points"]))
        ancre = r.get("ancre")  # rang ajouté après coup : ancre propre, celle déjà publiée ne change pas de version
        if not ancre:
            ancre = f'{r["app"]}-{r["version"].replace(".", "-")}'
            ancre += "-bis" if ancre in ancres else ""  # même version sortie à deux dates (iPhone, Android) : une ancre chacune
        ancres.add(ancre)
        out.append(f'''<article class="ver" id="{ancre}">
        <header><a href="prism{r["app"]}.html"><img src="{icon["prism" + r["app"]]}" alt="" width="56" height="56"></a><div><h{3 if n else 2}>{NAME["prism" + r["app"]]} {r["version"]}</h{3 if n else 2}><time datetime="{r["date"]}">{r["date"]}</time><ul class="where">{states}</ul></div></header>
        <ul class="points">{lines}</ul></article>''')
    return f'<div class="vers{" short" if n else ""}">{"".join(out)}</div>'


def tools(lang):
    return f'''<div class="toolpair"><a class="tuner" href="tuner.html"><span class="fan" dir="ltr" aria-hidden="true">{"<i></i>" * 9}</span><b>{e("nav.tuner", lang)}</b></a><a class="metro" href="metronome.html"><span class="bars" dir="ltr" aria-hidden="true"><i></i><i></i><i></i><i></i></span><b>{e("nav.metronome", lang)}</b></a><a class="slow" href="slowdown.html"><span class="etire" dir="ltr" aria-hidden="true">{"<i></i>" * 8}</span><b>{e("nav.slowdown", lang)}</b></a></div>'''


def minuscule(x, lang):
    return x if lang == "de" else x[0].lower() + x[1:]


def entest(lang):
    return minuscule(e("news.test", lang), lang)


def stores(app, lang, scan=False):
    _, n, i, ios, android = next(x for x in APPS_LIST if x[0] == app)
    apple = lang if os.path.exists(os.path.join(os.path.dirname(SRC), "img", "badges", f"white-{lang}.svg")) else "en"
    sorti = not fiche(app).get("bientot")
    out = f'<a class="badge-store" href="https://apps.apple.com/app/{ios}" target="_blank" rel="noopener"><img src="img/badges/white-{apple}.svg" alt="App Store" height="48"></a>' if sorti else f'<span class="bientot">iPhone{": " if lang != "fr" else " : "}{minuscule(e("news.review", lang), lang)}</span>'
    if not android:
        out += f'<span class="bientot">Android{": " if lang != "fr" else " : "}{entest(lang)}</span>'
    if android:
        out += f'<a class="badge-store" href="https://play.google.com/store/apps/details?id={android}" target="_blank" rel="noopener"><img src="img/badges/gplay-{lang}.png" alt="Google Play" height="48"></a>'
    if scan and (sorti or android):  # ordinateur seulement (site.css) ; l'adresse #get ouvre la bonne boutique sur le téléphone (studio.js)
        out += f'<span class="scan"><img src="img/qr-{app}.svg" alt="" width="88" height="88" loading="lazy"><small>{e("get.scan", lang)}</small></span>'
    return f'<div class="stores">{out}</div>'


def screens(app, lang):
    return '<div class="gallery six">' + "".join(f'<figure><img src="img/{app}-ecran{k}-{lang}.jpg" alt="Capture {k}" loading="lazy" width="552" height="1200"></figure>' for k in range(1, 7)) + "</div>"


def files(lang):
    """Dossier de presse : fabriqué par vf-tc/site-presse.py dans presse/."""
    size = lambda f: f"{os.path.getsize(os.path.join(os.path.dirname(SRC), 'presse', f)) / 1e6:.1f}".replace(".", "," if lang == "fr" else ".") + (" Mo" if lang == "fr" else " MB")
    out = f'<a href="presse/PrismTuneStudio-logos.zip"><img src="img/studio-icon.png?v=3" alt="" width="180" height="180" loading="lazy">{e("press.logos", lang)}<small>ZIP, {size("PrismTuneStudio-logos.zip")}</small></a>'
    for p, n, i, *_ in APPS_LIST:
        soon = f'<small>{e("news.review", lang)}</small>' if fiche(p).get("bientot") else ""  # part toute seule à la sortie
        out += f'<a href="presse/{n}-screenshots.zip"><img src="{fiche(p)["icone"]}" alt="" width="180" height="180" loading="lazy">{n}{soon}<small>{e("press.shots", lang)}. ZIP, {size(n + "-screenshots.zip")}</small></a>'
    return f'<div class="files">{out}</div>'


# ---------- Nouveau site (décembre 2026) : une scène, un son, une app par mot ----------
def fiche(app):
    return next(a for a in APPS if a["id"] == app)


def local(name, lang):
    """Image dans la langue si elle existe, sinon en anglais, sinon telle quelle."""
    for f in (f"{name}-{lang}.jpg", f"{name}-en.jpg", f"{name}.jpg"):
        if os.path.exists(os.path.join(os.path.dirname(SRC), f)):
            return f
    raise FileNotFoundError(name)


def data(lang, **keys):
    return " ".join(f'data-{k}="{esc(t(v, lang))}"' for k, v in keys.items())


def largeur(lang):
    """Longueur du verbe le plus long : la taille des grands mots s'y adapte, quelle que soit la langue ou l'app ajoutée."""
    large = 1.6 if lang in ("ja", "ko", "zh") else .9 if lang == "ar" else 1
    return max(5, round(max(len(t("verb." + a["id"], lang)) for a in APPS) * large, 1))


def reglages(scenes, lang):
    out = ""
    if "pistes" in scenes:
        out += f'''<div class="regl" data-s="pistes"><p>{e("speed", lang)}</p><div class="r vit" dir="ltr"><button type="button" data-r="1" aria-pressed="true">100&nbsp;%</button><button type="button" data-r=".75" aria-pressed="false">75&nbsp;%</button><button type="button" data-r=".5" aria-pressed="false">50&nbsp;%</button></div><div class="r voix"><button type="button" class="seule">{e("part.solo", lang)}</button></div></div>'''
    if "corde" in scenes:
        out += f'''<div class="regl" data-s="corde"><p role="status" class="dit">{e("string.low", lang)}</p><input type="range" dir="ltr" min="-45" max="45" value="-34" aria-label="{esc(t("string.label", lang))}"></div>'''
    return out


def scene(scenes, mots, lang, cls=""):
    """La scène : dessins, lueur, grands mots et réglages. Tout le texte est dans la page, même sans JavaScript."""
    plans = {"cristal": '<div class="vue" data-s="cristal"><canvas></canvas></div>', "pistes": '<div class="vue" data-s="pistes"><canvas></canvas></div>', "corde": '<div class="vue" data-s="corde"><canvas></canvas></div>',
             "lieu": '<div class="vue" data-s="lieu"><video data-src="lieux/feu-4k.mp4" data-petit="lieux/feu-4k-petit.mp4" poster="lieux/feu-4k.jpg" style="object-position:50% 12%" muted loop playsinline preload="none"></video></div>'}
    for a in APPS:  # une app peut apporter son propre film
        if a.get("film"):
            petit = ' data-petit="' + a["film"] + '-petit.mp4"' if a.get("petit") else ""  # film plus léger pour les téléphones
            plans[a["scene"]] = f'<div class="vue film" data-s="{a["scene"]}"{" data-empile" if a.get("empile") else ""}><video data-src="{a["film"]}.mp4"{petit} poster="{a["film"]}.jpg" muted loop playsinline preload="none"></video></div>'
    txt = data(lang, on="play.on", off="play.off", bas="string.low", haut="string.high", juste="string.ok", unite="string.unit", note="string.name", stop="anim.off", go="anim.on")
    return f'''<section class="scene {cls}" data-scene="{scenes[0]}" {txt}>
      <div class="vues" aria-hidden="true">{"".join(plans[x] for x in scenes)}<i class="lueur"></i></div>
      {mots}
      <div class="jeu">{reglages(scenes, lang)}<div class="boutons"><button type="button" class="ecoute"><i></i><span>{e("play.on", lang)}</span></button><button type="button" class="pause" aria-label="{esc(t("anim.off", lang))}"><i></i></button></div></div>
    </section>'''


def accueil(lang):
    verbes = "".join(f'<a href="{a["id"]}.html" data-app="{a["id"]}" data-scene="{a["scene"]}" style="--ac:{a["accent"]}"><b>{e("verb." + a["id"], lang)}</b><small>{a["nom"]}</small></a>' for a in APPS)
    fiches = "".join(f'''<div class="fiche" id="f-{a["id"]}"><p class="n">{a["nom"]}</p><p class="f">{e("line." + a["id"], lang)}</p>{stores(a["id"], lang)}<a class="plus" href="{a["id"]}.html">{e("more", lang)} {a["nom"]}</a></div>''' for a in APPS)
    mots = f'''<div class="mots"><h1>{e("home.title", lang)}</h1><p class="aide">{e("home.how", lang)}</p><div class="verbes" style="--n:{largeur(lang)};--c:{len(APPS)}">{verbes}</div><div class="fiches">{fiches}</div></div>'''
    vues = list(dict.fromkeys(a["scene"] for a in APPS))
    return scene(vues, mots, lang) + f'<p class="morceau">{e("home.piece", lang)}</p>'


def heros(page, lang):
    a, k = fiche(page), "hero." + page
    if a["scene"] == "lieu":
        return jour(a, lang)
    if a["scene"] == "corde":
        return tempo(a, lang)
    mots = f'''<div class="mots seul"><h1>{e(k, lang)}</h1><p class="f">{nomme(a, k + ".t", lang)}</p>{stores(page, lang, True)}</div>'''
    return scene([a["scene"]], mots, lang, "app " + a["cle"])


def nomme(a, key, lang):
    """La phrase de présentation, avec le nom de l'app en gras là où il se trouve."""
    return e(key, lang).replace(a["nom"], f'<b>{a["nom"]}</b>', 1)


def jour(a, lang):
    out = ""
    for m in MOMENTS:
        k = "day." + m["lieu"]
        out += f'''<div class="mo" data-h="{m["h"]}" data-lieu="{m["lieu"]}" data-son="{m["son"]}"><button type="button" class="pt"><img src="lieux/{m["lieu"]}-p.jpg" alt="" loading="lazy"><span dir="ltr">{m["h"]}:00</span></button><img class="ph" src="lieux/{m["lieu"]}.jpg" alt="" loading="lazy"><div class="dit"><p class="heure"></p><h2>{e(k, lang)}</h2><p>{e(k + ".t", lang)}</p></div></div>'''
    txt = data(lang, ici="day.now", on="day.listen", off="play.off", nuit="day.dark", lumiere="day.light")
    return f'''<section class="jour" {txt}><div class="lieux">{out}</div><div class="noir"></div>
      <div class="marque"><h1>{nomme(a, "hero.prismflow.t", lang)}</h1><div class="actes">{stores(a["id"], lang)}<button type="button" class="ecoute"><i></i><span>{e("day.listen", lang)}</span></button><button type="button" class="eteint">{e("day.dark", lang)}</button></div></div>
    </section>'''


def tempo(a, lang):
    txt = data(lang, t0="tap.title", t1="tap.3", t2="tap.2", t3="tap.1", res="tap.result", fait="tap.done")
    return f'''<section class="frappe" {txt}><div class="tete"><p class="geant"><span>{e("tap.title", lang)}</span></p><div><h1>{nomme(a, "hero.prismpitch.t", lang)}</h1>{stores(a["id"], lang, True)}</div></div>
      <button type="button" class="zone" aria-label="{esc(t("tap.title", lang))}"><canvas></canvas></button>
      <div class="bas"><p role="status">{e("tap.help", lang)}</p><button type="button" class="rejoue" disabled>{e("tap.replay", lang)}</button></div></section>'''


def mur(page, lang):
    """Mur de films : une ligne [fichier, nom, gratuit] par visualizer dans apps.json ; films faits par vf-tc/site-films.py."""
    out = "".join(f'''<figure><img src="video/scenes/{f}.jpg" alt="" width="540" height="960" loading="lazy"><video data-src="video/scenes/{f}.mp4" muted loop playsinline preload="none" aria-hidden="true"></video><figcaption><b lang="zxx">{n}</b><small{" class=libre" if libre else ""}>{e("wall.free", lang) if libre else "Premium"}</small></figcaption></figure>''' for f, n, libre in fiche(page)["films"])
    return f'''<section class="mur"><div class="tete"><h2>{e("wall.title", lang)}</h2><p>{e("wall.text", lang)}</p><div class="fleches"><button type="button" data-d="-1" aria-label="{esc(t("wall.prev", lang))}"></button><button type="button" data-d="1" aria-label="{esc(t("wall.next", lang))}"></button></div></div><div class="films" tabindex="0" role="region" aria-label="{esc(t("wall.title", lang))}">{out}</div></section>'''


def installer(page, lang):
    """Barre du téléphone, montrée par studio.js quand aucun bouton de boutique n'est à l'écran."""
    if page not in NAME:
        return ""
    a = fiche(page)
    play = f"https://play.google.com/store/apps/details?id={a['android']}" if a["android"] else ""
    return f'''<div class="prendre" hidden data-ios="{"" if a.get("bientot") else "https://apps.apple.com/app/" + a["ios"]}" data-android="{play}" style="--ac:{a["accent"]}"><img src="{petite(a["icone"])}" alt="" width="44" height="44" loading="lazy"><p><b>{a["nom"]}</b><small>{e("get.free", lang)}</small></p><a href="#premium">{e("get.install", lang)}</a></div>'''


def preuves(page, lang):
    """« image#bas » dans apps.json : montre le bas de l'écran (une fenêtre ouverte en bas, par exemple)."""
    a, out = fiche(page), ""
    for i, vues in enumerate(a["preuves"], 1):
        k = f"proof.{a['cle']}.{i}"
        img = "".join(f'<video data-src="{v}" poster="{v[:-4]}.jpg" aria-label="{esc(t(k, lang))}" width="552" height="1200" muted loop playsinline preload="none"></video>' if v.endswith(".mp4")
                      else f'<img{" class=" + chr(34) + "bas" + chr(34) if v.endswith("#bas") else ""} src="{local(v.split("#")[0], lang)}" alt="{esc(t(k, lang))}" width="552" height="1200" loading="lazy">' for v in vues)
        out += f'<div class="preuve n{len(vues)}"><div class="t"><h2>{e(k, lang)}</h2><p>{e(k + ".t", lang)}</p></div><div class="v">{img}</div></div>'
    return f'<section class="preuves" style="--ac:{a["accent"]}">{out}</section>'


def rangs(lang):
    out = "".join(f'<a class="rang" href="{a["id"]}.html" style="--c:{a["accent"]};--e:{a["encre"]}"><h3>{a["nom"]}</h3><p>{e("kind." + a["id"], lang)}</p><img src="{local(a["ecran"], lang)}" alt="" width="552" height="1200" loading="lazy"></a>' for a in APPS)
    return f'<section class="rangs" id="apps" style="--n:{len(APPS)}"><h2 class="cache">{e("home.apps", lang)}</h2>{out}</section>'


def _guide_langs():
    """Langues où au moins un guide existe, dans l'ordre du menu. Chaque guide n'est publié que dans ses propres langues (guides.py)."""
    d = os.path.join(SRC, "guides")
    vues = [set(re.findall(r"^== (\w+)$", open(os.path.join(d, f), encoding="utf-8").read(), re.M)) for f in os.listdir(d) if f.endswith(".md")]
    return [x for x in "en fr es de it pt ar nl pl ru tr id ja ko zh".split() if any(x in v for v in vues)]


GUIDE_LANGS = _guide_langs()
GUIDE_NOM = {"es": "Guías", "de": "Ratgeber", "it": "Guide", "pt": "Guias", "ja": "ガイド", "ar": "الأدلة", "nl": "Gidsen", "pl": "Poradniki", "ru": "Руководства", "tr": "Rehberler", "id": "Panduan", "ko": "가이드", "zh": "指南"}


def guide(slug, lang):
    """Renvoi vers un guide (guides/<slug>.md) : vide dans les langues où ce guide n'est pas traduit."""
    texte = open(os.path.join(SRC, "guides", f"guide-{slug}.md"), encoding="utf-8").read()
    if f"== {lang}\n" not in texte:
        return ""
    import tableaux
    texte = tableaux.developpe(re.split(r"^== \w+$", texte.split(f"== {lang}\n")[1], maxsplit=1, flags=re.M)[0], lang)
    d = dict(re.findall(r"^(title|desc): (.*)$", texte.split("\n# ")[0], re.M))
    return f'<section class="twoq"><div><h2><a href="guide-{slug}.html">{esc(d["title"], quote=False)}</a></h2></div><div><p>{esc(d["desc"], quote=False)}</p></div></section>'


def questions(page, lang):
    """Questions fréquentes d'une app (questions.json, 15 langues), avec leurs données structurées."""
    q = json.load(open(os.path.join(SRC, "questions.json"), encoding="utf-8"))
    app = page.split("/")[-1].removesuffix(".html")
    paires = [(q[k + ".q"][lang], q[k + ".a"][lang]) for k in (f"{app}.1", f"{app}.2", "tous" if fiche(app).get("premium", True) else "gratuite")]
    data = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in paires]}
    return (f'<section class="twoq questions"><div><h2>{esc(q["titre"][lang], quote=False)}</h2></div><div>' + "".join(f"<h3>{esc(a, quote=False)}</h3><p>{esc(b, quote=False)}</p>" for a, b in paires)
            + f'</div></section><script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>')


def politiques():
    return " · ".join(f'<a href="{a["politique"]}.html">{a["nom"]}</a>' for a in APPS)


def fill(s, page, lang):
    """Remplace <!--bloc--> et [[clé]] dans une page source."""
    blocks = {"politiques": politiques, "accueil": lambda: accueil(lang), "rangs": lambda: rangs(lang), "heros": lambda: heros(page, lang), "preuves": lambda: preuves(page, lang), "mur": lambda: mur(page, lang), "entete": lambda: header(page, lang), "pied": lambda: footer(page, lang) + installer(page, lang), "videos": lambda: videos(lang), "videos4": lambda: videos(lang, 4),
              "versions": lambda: news(lang), "versions2": lambda: news(lang, 3, True), "outils": lambda: tools(lang), "questions": lambda: questions(page, lang), "reseaux": lambda: social_links(lang),
              "stores-pitch": lambda: stores("prismpitch", lang), "fichiers": lambda: files(lang), "ecrans-pitch": lambda: screens("pitch", lang), "ecrans-practice": lambda: screens("practice", lang)}
    for k, f in blocks.items():
        mark = f"<!--{k}-->"
        if mark in s:
            s = s.replace(mark, f())
    s = re.sub(r"<!--guide-([\w-]+)-->", lambda m: guide(m[1], lang), s)
    s = re.sub(r"<!--stores:(\w+)-->", lambda m: stores(m[1], lang, True), s)
    for k in set(re.findall(r"\[\[([a-z0-9.]+)\]\]", s)):
        s = s.replace(f"[[{k}]]", esc(t(k, lang)))
    return s


# Pages construites entièrement depuis la table commune : titre et description pour les moteurs de recherche.
SUFFIX = " – PrismTune Studio"
PAGE_META = {"videos": ("nav.videos", "vid.meta"), "news": ("nav.news", "news.sub"), "press": ("nav.press", "press.about"),
             "tuner": ("nav.tuner", "tuner.meta"), "metronome": ("nav.metronome", "metro.meta"), "slowdown": ("nav.slowdown", "slow.meta")}


PAGE_LANGS = {}  # page → langues, quand elle n'existe pas dans les quinze (les guides ont leur propre outil : guides.py)


def meta(page, lang):
    a, b = PAGE_META[page]
    return t(a, lang) + SUFFIX, t(b, lang)
