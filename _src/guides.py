"""Guides du site : un fichier guides/<adresse>.md par guide, une partie « == langue » par langue.
Une langue apparaît sur le site quand elle est présente dans TOUS les guides (studio.GUIDE_LANGS) et que ses mots sont dans UI et DATES.
Usage (après build.py) : python3 -I _src/guides.py   → pages guide-*.html, guides.html, fr/…, sitemap.xml et llms.txt.
Format : « app: », « related: », puis « == langue » avec title, seo, desc, short, « # section », « - **mot** texte », « | tableau | », « ? question ».
"""
import datetime, glob, hashlib, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402
import studio  # noqa: E402

DATE = "2026-12-25"
LANGS = studio.GUIDE_LANGS
UI = {"en": {"h": "Guides", "sub": "Clear answers about music, practice, tuning and calm sounds.", "short": "The short answer", "faq": "Questions", "more": "Other guides", "get": "Try {}",
             "free": "Free, no account, no ads.", "by": "Written by PrismTune Studio, the makers of {}. Updated {}.", "seo": "Guides: music, practice, tuning, calm sounds – PrismTune Studio"},
      "fr": {"h": "Guides", "sub": "Des réponses claires sur la musique, le travail d'un morceau, l'accordage et les sons calmes.", "short": "La réponse courte", "faq": "Questions", "more": "Les autres guides", "get": "Essayer {}",
             "free": "Gratuit, sans compte, sans publicité.", "by": "Écrit par PrismTune Studio, qui fabrique {}. Mis à jour le {}.", "seo": "Guides : musique, travail, accordage, sons calmes – PrismTune Studio"},
      "es": {"h": "Guías", "sub": "Respuestas claras sobre música, práctica, afinación y sonidos tranquilos.", "short": "La respuesta corta", "faq": "Preguntas", "more": "Otras guías", "get": "Prueba {}",
             "free": "Gratis, sin cuenta y sin anuncios.", "by": "Escrito por PrismTune Studio, creador de {}. Actualizado el {}.", "seo": "Guías: música, práctica, afinación y sonidos – PrismTune Studio"},
      "de": {"h": "Ratgeber", "sub": "Klare Antworten rund um Musik, Üben, Stimmen und ruhige Klänge.", "short": "Kurz gesagt", "faq": "Fragen", "more": "Weitere Ratgeber", "get": "{} ausprobieren",
             "free": "Kostenlos, ohne Konto, ohne Werbung.", "by": "Von PrismTune Studio, den Machern von {}. Aktualisiert am {}.", "seo": "Ratgeber: Musik, Üben, Stimmen, Klänge – PrismTune Studio"},
      "it": {"h": "Guide", "sub": "Risposte chiare su musica, studio, accordatura e suoni rilassanti.", "short": "La risposta breve", "faq": "Domande", "more": "Altre guide", "get": "Prova {}",
             "free": "Gratis, senza account, senza pubblicità.", "by": "Scritto da PrismTune Studio, che realizza {}. Aggiornato il {}.", "seo": "Guide: musica, studio, accordatura, suoni – PrismTune Studio"},
      "pt": {"h": "Guias", "sub": "Respostas claras sobre música, estudo, afinação e sons calmos.", "short": "A resposta curta", "faq": "Perguntas", "more": "Outros guias", "get": "Experimente o {}",
             "free": "Grátis, sem conta, sem anúncios.", "by": "Escrito pelo PrismTune Studio, criador do {}. Atualizado em {}.", "seo": "Guias: música, estudo, afinação e sons – PrismTune Studio"},
      "ja": {"h": "ガイド", "sub": "音楽、練習、チューニング、静かな音についての、わかりやすい答え。", "short": "結論", "faq": "よくある質問", "more": "ほかのガイド", "get": "{}を試す",
             "free": "無料。アカウントも広告もありません。", "by": "執筆：PrismTune Studio（{}の開発元）。更新日：{}", "seo": "ガイド：音楽・練習・チューニング・静かな音 – PrismTune Studio"},
      "ar": {"h": "الأدلة", "sub": "إجابات واضحة عن الموسيقى والتدريب والدوزان والأصوات الهادئة.", "short": "الإجابة المختصرة", "faq": "أسئلة", "more": "أدلة أخرى", "get": "جرّب {}", "free": "مجاني، بلا حساب وبلا إعلانات.", "by": "بقلم PrismTune Studio، مطوّر {}. آخر تحديث: {}.", "seo": "أدلة: الموسيقى والتدريب والدوزان – PrismTune Studio"},
      "nl": {"h": "Gidsen", "sub": "Heldere antwoorden over muziek, oefenen, stemmen en rustige geluiden.", "short": "Het korte antwoord", "faq": "Vragen", "more": "Andere gidsen", "get": "Probeer {}", "free": "Gratis, zonder account, zonder reclame.", "by": "Geschreven door PrismTune Studio, de makers van {}. Bijgewerkt op {}.", "seo": "Gidsen: muziek, oefenen, stemmen – PrismTune Studio"},
      "pl": {"h": "Poradniki", "sub": "Jasne odpowiedzi o muzyce, ćwiczeniu, strojeniu i spokojnych dźwiękach.", "short": "Krótka odpowiedź", "faq": "Pytania", "more": "Inne poradniki", "get": "Wypróbuj {}", "free": "Za darmo, bez konta, bez reklam.", "by": "Autor: PrismTune Studio, twórcy {}. Aktualizacja: {}.", "seo": "Poradniki: muzyka, ćwiczenie, strojenie – PrismTune Studio"},
      "ru": {"h": "Руководства", "sub": "Понятные ответы о музыке, занятиях, настройке и спокойных звуках.", "short": "Коротко", "faq": "Вопросы", "more": "Другие руководства", "get": "Попробуйте {}", "free": "Бесплатно, без аккаунта и рекламы.", "by": "Автор: PrismTune Studio, разработчик {}. Обновлено {}.", "seo": "Руководства: музыка, занятия, настройка – PrismTune Studio"},
      "tr": {"h": "Rehberler", "sub": "Müzik, çalışma, akort ve sakin sesler hakkında net yanıtlar.", "short": "Kısa yanıt", "faq": "Sorular", "more": "Diğer rehberler", "get": "{} uygulamasını deneyin", "free": "Ücretsiz, hesapsız, reklamsız.", "by": "Yazan: PrismTune Studio, {} geliştiricisi. Güncelleme: {}.", "seo": "Rehberler: müzik, çalışma, akort – PrismTune Studio"},
      "id": {"h": "Panduan", "sub": "Jawaban jelas tentang musik, latihan, penyeteman, dan suara tenang.", "short": "Jawaban singkat", "faq": "Pertanyaan", "more": "Panduan lainnya", "get": "Coba {}", "free": "Gratis, tanpa akun, tanpa iklan.", "by": "Ditulis oleh PrismTune Studio, pembuat {}. Diperbarui {}.", "seo": "Panduan: musik, latihan, penyeteman – PrismTune Studio"},
      "ko": {"h": "가이드", "sub": "음악, 연습, 조율, 편안한 소리에 관한 명확한 답변입니다.", "short": "짧은 답변", "faq": "자주 묻는 질문", "more": "다른 가이드", "get": "{} 사용해 보기", "free": "무료이며 계정도 광고도 없습니다.", "by": "작성: PrismTune Studio({} 개발사). 업데이트: {}", "seo": "가이드: 음악, 연습, 조율 – PrismTune Studio"},
      "zh": {"h": "指南", "sub": "关于音乐、练习、调音和舒缓声音的清晰解答。", "short": "简短回答", "faq": "常见问题", "more": "其他指南", "get": "试试 {}", "free": "免费，无需账号，没有广告。", "by": "作者：PrismTune Studio（{} 的开发者）。更新于 {}", "seo": "指南：音乐、练习、调音 – PrismTune Studio"}}
MOIS = {"fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre",
        "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre",
        "de": "Januar Februar März April Mai Juni Juli August September Oktober November Dezember",
        "it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre",
        "pt": "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro",
        "ar": "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر",
        "nl": "januari februari maart april mei juni juli augustus september oktober november december",
        "pl": "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia",
        "ru": "января февраля марта апреля мая июня июля августа сентября октября ноября декабря",
        "tr": "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık",
        "id": "Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember"}
DATES = {"fr": "{j} {m} {a}", "es": "{j} de {m} de {a}", "de": "{j}. {m} {a}", "it": "{j} {m} {a}", "pt": "{j} de {m} de {a}", "ja": "{a}年{n}月{j}日", "zh": "{a}年{n}月{j}日", "ko": "{a}년 {n}월 {j}일", **dict.fromkeys(("ar", "nl", "pl", "ru", "tr", "id"), "{j} {m} {a}")}


def jour(d, lang):
    a, m, j = d.split("-")
    if lang == "en":
        return f"{datetime.date(2000, int(m), 1):%B} {int(j)}, {a}"
    return DATES[lang].format(a=a, j=int(j), n=int(m), m=MOIS[lang].split()[int(m) - 1] if lang in MOIS else "")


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
            for l in LANGS:
                open(tmp, "w", encoding="utf-8").write(avant + f'<main><div lang="{l}">{corpsl[l]}</div></main>' + apres)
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
    plus = "".join(f"  <url><loc>{B.url(l, p)}</loc>\n" + "".join(f'    <xhtml:link rel="alternate" hreflang="{x}" href="{B.url(x, p)}"/>\n' for x in LANGS) + f'    <xhtml:link rel="alternate" hreflang="x-default" href="{B.url("en", p)}"/>\n' + "  </url>\n" for p in pages for l in LANGS)
    open(plan, "w", encoding="utf-8").write(s.replace("</urlset>", plus + "</urlset>"))
    txt = ["# PrismTune Studio", "", "> Music and sound apps for iPhone and Android. They work offline, with no account, no ads and no tracking. They are free, some with an optional Premium paid once.", "", "## Apps"]
    for p, n, _, ios, android in studio.APPS_LIST:
        txt.append(f"- [{n}]({B.url('en', p)}): {B.META[p]['en'][1]}" + (" iPhone: coming soon" if studio.fiche(p).get("bientot") else f" App Store: https://apps.apple.com/app/{ios}") + (f" Google Play: https://play.google.com/store/apps/details?id={android}" if android else " Android: in testing"))
    txt += ["", "## Guides"] + [f"- [{g['en']['title']}]({B.url('en', g['slug'])}): {g['en']['desc']}" for g in tous]
    txt += ["", "## Free tools", *[f"- [{studio.t('nav.' + p, 'en')}]({B.url('en', p)})" for p in studio.TOOLS], "", "## Contact", "- contact@prismtunestudio.com"]
    open(os.path.join(B.OUTPUT, "llms.txt"), "w", encoding="utf-8").write("\n".join(txt) + "\n")
    introuvable()
    dates()
    print("ok :", len(pages) * len(LANGS), "pages de guides, 404, sitemap.xml, llms.txt")


main()
