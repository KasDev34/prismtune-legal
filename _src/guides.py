"""Guides du site : un fichier guides/<adresse>.md par guide, en anglais et en français.
Usage (après build.py) : python3 -I _src/guides.py   → pages guide-*.html, guides.html, fr/…, sitemap.xml et llms.txt.
Format : « app: », « related: », puis « == langue » avec title, seo, desc, short, « # section », « - **mot** texte », « | tableau | », « ? question ».
"""
import datetime, glob, hashlib, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402
import studio  # noqa: E402

DATE = "2026-12-25"
LANGS = ["en", "fr"]
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
UI = {"en": {"h": "Guides", "sub": "Clear answers about music, practice, tuning and calm sounds.", "short": "The short answer", "faq": "Questions", "more": "Other guides", "get": "Try {}",
             "free": "Free, no account, no ads.", "by": "Written by PrismTune Studio, the makers of {}. Updated {}.", "date": "December 25, 2026", "seo": "Guides: music, practice, tuning, calm sounds – PrismTune Studio"},
      "fr": {"h": "Guides", "sub": "Des réponses claires sur la musique, le travail d'un morceau, l'accordage et les sons calmes.", "short": "La réponse courte", "faq": "Questions", "more": "Les autres guides", "get": "Essayer {}",
             "free": "Gratuit, sans compte, sans publicité.", "by": "Écrit par PrismTune Studio, qui fabrique {}. Mis à jour le {}.", "date": "25 décembre 2026", "seo": "Guides : musique, travail, accordage, sons calmes – PrismTune Studio"}}


def jour(d, lang):
    a, m, j = d.split("-")
    return f"{int(j)} {MOIS[int(m) - 1]} {a}" if lang == "fr" else f"{datetime.date(2000, int(m), 1):%B} {int(j)}, {a}"


def lire(path):
    head, *parts = re.split(r"^== (\w+)\n", open(path, encoding="utf-8").read(), flags=re.M)
    g = {"slug": os.path.basename(path)[:-3], **dict(re.findall(r"^(\w+): *(.*)$", head, re.M))}
    for lang, body in zip(parts[::2], parts[1::2]):
        d = {"sections": [], "faq": []}
        for line in body.strip().splitlines():
            m = re.match(r"(title|seo|desc|short): (.*)", line)
            if m and not d["sections"]: d[m[1]] = m[2]
            elif line.startswith("# "): d["sections"].append((line[2:], []))
            elif line.startswith("? "): d["faq"].append([line[2:], ""])
            elif d["faq"]: d["faq"][-1][1] += line
            else: d["sections"][-1][1].append(line)
        g[lang] = d
    return g


def ligne(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)


def bloc(lines):
    out, i = [], 0
    while i < len(lines):
        k = lines[i][:2]
        if k in ("- ", "| "):
            j = i
            while j < len(lines) and lines[j][:2] == k: j += 1
            if k == "- ": out.append("<ul>" + "".join(f"<li>{ligne(x[2:])}</li>" for x in lines[i:j]) + "</ul>")
            else:
                rows = [[ligne(c.strip()) for c in x.strip("| ").split(" | ")] for x in lines[i:j]]
                out.append("<table><thead><tr>" + "".join(f'<th scope="col">{c}</th>' for c in rows[0]) + "</tr></thead><tbody>"
                           + "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows[1:]) + "</tbody></table>")
            i = j
        else:
            out.append(f"<p>{ligne(lines[i])}</p>"); i += 1
    return "".join(out)


def stores(g, lang):
    # « referrer » : Google Play compte les installations venues de ce guide
    suite = f'&amp;referrer=utm_source%3Dsite%26utm_medium%3Dguide%26utm_campaign%3D{g["slug"]}"'
    return re.sub(r'(details\?id=[\w.]+)"', lambda m: m[1] + suite, studio.stores(g["app"], lang))


def ecran(app, lang, vue="1"):
    a = app.removeprefix("prism")
    return f"img/{a}-ecran-{lang}.jpg" if a == "tune" else f"img/{a}-ecran{vue}-{lang}.jpg"


def introuvable():
    """404.html : GitHub Pages la montre pour toute adresse inconnue, donc chemins depuis la racine."""
    s = open(os.path.join(B.OUTPUT, "press.html"), encoding="utf-8").read()
    s = re.sub(r"<title>.*?</script>\n", '<base href="/">\n<title>Page not found – PrismTune Studio</title>\n<meta name="robots" content="noindex">\n', s, count=1, flags=re.S)
    s = s.replace(' data-root="1"', "", 1)
    apps = "".join(f'<li><a href="{p}.html">{n}</a></li>' for p, n, *_ in studio.APPS_LIST)
    s = re.sub(r"<main>.*?</main>", '<main><div class="title"><h1>This page does not exist.</h1><p class="lead">Cette page n’existe pas.</p></div>'
               f'<ul class="points"><li><a href="./">PrismTune Studio</a></li>{apps}<li><a href="guides.html">Guides</a></li></ul></main>', s, flags=re.S)
    open(os.path.join(B.OUTPUT, "404.html"), "w", encoding="utf-8").write(s)


def dates():
    """Vraie date de changement dans le plan du site : elle ne bouge que si le texte de la page change (mémoire : _src/dates.json)."""
    memo, plan = os.path.join(B.SRC, "dates.json"), os.path.join(B.OUTPUT, "sitemap.xml")
    vu = json.load(open(memo, encoding="utf-8")) if os.path.exists(memo) else {}
    jour = datetime.date.today().isoformat()

    def une(m):
        u = m[1]
        f = u.removeprefix(B.BASE) or "index.html"
        t = open(os.path.join(B.OUTPUT, f + "index.html" if f.endswith("/") else f), encoding="utf-8").read()
        t = re.sub(r"<[^>]+>|\s+", " ", t[t.find("<main"):t.find("</main")] if "<main" in t else t)
        h = hashlib.md5(t.encode()).hexdigest()[:12]
        if vu.get(u, [""])[0] != h:
            vu[u] = [h, jour]
        return f"<url><loc>{u}</loc><lastmod>{vu[u][1]}</lastmod>"
    s = re.sub(r"<url><loc>([^<]+)</loc>(?:<lastmod>[^<]*</lastmod>)?", une, open(plan, encoding="utf-8").read())
    open(plan, "w", encoding="utf-8").write(s)
    json.dump(vu, open(memo, "w", encoding="utf-8"), indent=0, sort_keys=True)


def corps(g, lang, tous):
    d, u = g[lang], UI[lang]
    name = studio.NAME[g["app"]]
    icon = next(i for p, _, i, *_ in studio.APPS_LIST if p == g["app"])
    s = f'<div class="title"><h1>{ligne(d["title"])}</h1><p class="quiet">{u["by"].format(name, jour(g.get("date", DATE), lang))}</p></div><div class="guide">'
    s += f'<section class="answer"><h2>{u["short"]}</h2><div><p>{ligne(d["short"])}</p></div></section>'
    for k, (t, lines) in enumerate(d["sections"]):
        vue = f'<figure><img src="{ecran(g["app"], lang, g.get("vue", "1"))}" alt="{name} : {html.escape(d["title"])}" loading="lazy" width="552" height="1200"></figure>' if k == len(d["sections"]) - 1 else ""
        s += f"<section><h2>{ligne(t)}</h2><div>{vue}{bloc(lines)}</div></section>"
    s += f'<section><h2>{u["faq"]}</h2><div>' + "".join(f"<h3>{ligne(q)}</h3><p>{ligne(a)}</p>" for q, a in d["faq"]) + "</div></section></div>"
    s += f'<section class="onphone"><img src="{icon}" alt="" width="96" height="96"><div><h2>{u["get"].format(name)}</h2><p>{u["free"]} <a href="{g["app"]}.html">{name}</a></p>{stores(g, lang)}</div></section>'
    s += f'<section class="others"><h2>{u["more"]}</h2><ul>' + "".join(f'<li><a href="{o["slug"]}.html">{ligne(o[lang]["title"])}</a></li>' for o in tous if o is not g) + "</ul></section>"
    return s


def main():
    tous = [lire(p) for p in sorted(glob.glob(os.path.join(B.SRC, "guides", "*.md")))]
    modele = open(os.path.join(B.SRC, "press.html"), encoding="utf-8").read()
    avant, apres = modele.split("<main>")[0], modele.split("</main>")[1]
    avant = avant.replace("p-press", "p-guide")
    pages = {g["slug"]: {l: corps(g, l, tous) for l in LANGS} for g in tous}
    pages["guides"] = {l: f'<div class="title"><h1>{UI[l]["h"]}</h1><p class="lead">{UI[l]["sub"]}</p></div><div class="guidelist">' + "".join(
        f'<a href="{g["slug"]}.html"><h2>{ligne(g[l]["title"])}</h2><p>{ligne(g[l]["desc"])}</p></a>' for g in tous) + "</div>" for l in LANGS}
    ancien, toutes = B.schema, B.LANGS
    data = {g["slug"]: g for g in tous}

    def schema(page, lang):
        org = {"@type": "Organization", "name": "PrismTune Studio", "url": B.BASE, "logo": B.BASE + "img/studio-icon.png"}
        if page == "guides":
            return {"@context": "https://schema.org", "@type": "CollectionPage", "name": UI[lang]["h"], "url": B.url(lang, page), "inLanguage": lang, "publisher": org}
        d = data[page][lang]
        clair = lambda x: re.sub(r"\[(.+?)\]\(.+?\)", r"\1", x)
        return {"@context": "https://schema.org", "@graph": [
            {"@type": "Article", "headline": d["title"], "description": d["desc"], "inLanguage": lang, "datePublished": data[page].get("cree", data[page].get("date", DATE)), "dateModified": data[page].get("date", DATE), "author": org, "publisher": org,
             "mainEntityOfPage": B.url(lang, page), "image": B.BASE + B.APPS[data[page]["app"]]["social"], "about": {"@type": "MobileApplication", "name": studio.NAME[data[page]["app"]], "url": B.url(lang, data[page]["app"])}},
            {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": clair(a)}} for q, a in d["faq"]]}]}
    B.schema, B.LANGS = schema, LANGS
    try:
        for page, corpsl in pages.items():
            B.META[page] = {l: (UI[l]["seo"], UI[l]["sub"]) if page == "guides" else (data[page][l]["seo"], data[page][l]["desc"]) for l in LANGS}
            tmp = os.path.join(B.SRC, page + ".html")
            open(tmp, "w", encoding="utf-8").write(avant + "<main>" + "".join(f'<div lang="{l}">{corpsl[l]}</div>' for l in LANGS) + "</main>" + apres)
            for l in LANGS:
                B.build(page, l)
                # lang.js enverrait un visiteur allemand vers de/guide-….html, qui n'existe pas : pas de redirection ici
                f = os.path.join(B.OUTPUT, "" if l == "en" else l, page + ".html")
                t = open(f, encoding="utf-8").read().replace(' data-root="1"', "", 1)
                open(f, "w", encoding="utf-8").write(t)
            os.remove(tmp)
    finally:
        B.schema, B.LANGS = ancien, toutes
    plan = os.path.join(B.OUTPUT, "sitemap.xml")
    s = open(plan, encoding="utf-8").read()
    s = re.sub(r"  <url><loc>[^<]*/guides?[-\w]*\.html</loc>.*?</url>\n", "", s, flags=re.S)
    plus = "".join(f"  <url><loc>{B.url(l, p)}</loc>\n" + "".join(f'    <xhtml:link rel="alternate" hreflang="{x}" href="{B.url(x, p)}"/>\n' for x in LANGS) + "  </url>\n" for p in pages for l in LANGS)
    open(plan, "w", encoding="utf-8").write(s.replace("</urlset>", plus + "</urlset>"))
    txt = ["# PrismTune Studio", "", "> Four music and sound apps for iPhone and Android. They work offline, with no account, no ads and no tracking. Each one is free, with an optional Premium paid once.", "", "## Apps"]
    for p, n, _, ios, android in studio.APPS_LIST:
        txt.append(f"- [{n}]({B.url('en', p)}): {B.META[p]['en'][1]} App Store: https://apps.apple.com/app/{ios}" + (f" Google Play: https://play.google.com/store/apps/details?id={android}" if android else " Android: in testing"))
    txt += ["", "## Guides"] + [f"- [{g['en']['title']}]({B.url('en', g['slug'])}): {g['en']['desc']}" for g in tous]
    txt += ["", "## Free tools", *[f"- [{studio.t('nav.' + p, 'en')}]({B.url('en', p)})" for p in studio.TOOLS], "", "## Contact", "- contact@prismtunestudio.com"]
    open(os.path.join(B.OUTPUT, "llms.txt"), "w", encoding="utf-8").write("\n".join(txt) + "\n")
    introuvable()
    dates()
    print("ok :", len(pages) * len(LANGS), "pages de guides, 404, sitemap.xml, llms.txt")


main()
