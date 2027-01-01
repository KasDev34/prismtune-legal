"""Guides du site : un fichier guides/<adresse>.md par guide, une partie « == langue » par langue.
Un guide n'est publié que dans les langues qu'il contient : on peut l'écrire en anglais et français, puis ajouter les autres.
guides.html = centre d'aide rangé par app, avec recherche ; visualizers.html (visualizers.json, 15 langues) et glossary.html (glossaire.md) sont faits ici aussi.
Usage (après build.py) : python3 -I _src/guides.py   → pages guide-*.html, guides.html, fr/…, sitemap.xml et llms.txt.
Outil dans un guide : une ligne « @outil nom » dans une section ; script outils-nom.js, textes dans mots/<langue>.json.
Format : « app: », « related: » (guides à lire ensuite, dans l'ordre ; le premier s'affiche en grand), « tool: » (outil gratuit, facultatif : tuner, metronome ou slowdown), puis « == langue » avec title, seo, desc, short, « # section », « - **mot** texte », « | tableau | », « ? question ».
"""
import datetime, glob, hashlib, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402
import studio  # noqa: E402
import tableaux  # noqa: E402

DATE = "2026-12-25"
LANGS = studio.GUIDE_LANGS
UI = {"en": {"h": "Guides", "sub": "Clear answers about music, practice, tuning and calm sounds.", "short": "The short answer", "faq": "Questions", "get": "Try {}",
             "free": "Free, no account, no ads.", "by": "Written by PrismTune Studio, the makers of {}. Updated {}.", "seo": "Guides: music, practice, tuning, calm sounds – PrismTune Studio"},
      "fr": {"h": "Guides", "sub": "Des réponses claires sur la musique, le travail d'un morceau, l'accordage et les sons calmes.", "short": "La réponse courte", "faq": "Questions", "get": "Essayer {}",
             "free": "Gratuit, sans compte, sans publicité.", "by": "Écrit par PrismTune Studio, qui fabrique {}. Mis à jour le {}.", "seo": "Guides : musique, travail, accordage, sons calmes – PrismTune Studio"},
      "es": {"h": "Guías", "sub": "Respuestas claras sobre música, práctica, afinación y sonidos tranquilos.", "short": "La respuesta corta", "faq": "Preguntas", "get": "Prueba {}",
             "free": "Gratis, sin cuenta y sin anuncios.", "by": "Escrito por PrismTune Studio, creador de {}. Actualizado el {}.", "seo": "Guías: música, práctica, afinación y sonidos – PrismTune Studio"},
      "de": {"h": "Ratgeber", "sub": "Klare Antworten rund um Musik, Üben, Stimmen und ruhige Klänge.", "short": "Kurz gesagt", "faq": "Fragen", "get": "{} ausprobieren",
             "free": "Kostenlos, ohne Konto, ohne Werbung.", "by": "Von PrismTune Studio, den Machern von {}. Aktualisiert am {}.", "seo": "Ratgeber: Musik, Üben, Stimmen, Klänge – PrismTune Studio"},
      "it": {"h": "Guide", "sub": "Risposte chiare su musica, studio, accordatura e suoni rilassanti.", "short": "La risposta breve", "faq": "Domande", "get": "Prova {}",
             "free": "Gratis, senza account, senza pubblicità.", "by": "Scritto da PrismTune Studio, che realizza {}. Aggiornato il {}.", "seo": "Guide: musica, studio, accordatura, suoni – PrismTune Studio"},
      "pt": {"h": "Guias", "sub": "Respostas claras sobre música, estudo, afinação e sons calmos.", "short": "A resposta curta", "faq": "Perguntas", "get": "Experimente o {}",
             "free": "Grátis, sem conta, sem anúncios.", "by": "Escrito pelo PrismTune Studio, criador do {}. Atualizado em {}.", "seo": "Guias: música, estudo, afinação e sons – PrismTune Studio"},
      "ja": {"h": "ガイド", "sub": "音楽、練習、チューニング、静かな音についての、わかりやすい答え。", "short": "結論", "faq": "よくある質問", "get": "{}を試す",
             "free": "無料。アカウントも広告もありません。", "by": "執筆：PrismTune Studio（{}の開発元）。更新日：{}", "seo": "ガイド：音楽・練習・チューニング・静かな音 – PrismTune Studio"},
      "ar": {"h": "الأدلة", "sub": "إجابات واضحة عن الموسيقى والتدريب والدوزان والأصوات الهادئة.", "short": "الإجابة المختصرة", "faq": "أسئلة", "get": "جرّب {}", "free": "مجاني، بلا حساب وبلا إعلانات.", "by": "بقلم PrismTune Studio، مطوّر {}. آخر تحديث: {}.", "seo": "أدلة: الموسيقى والتدريب والدوزان – PrismTune Studio"},
      "nl": {"h": "Gidsen", "sub": "Heldere antwoorden over muziek, oefenen, stemmen en rustige geluiden.", "short": "Het korte antwoord", "faq": "Vragen", "get": "Probeer {}", "free": "Gratis, zonder account, zonder reclame.", "by": "Geschreven door PrismTune Studio, de makers van {}. Bijgewerkt op {}.", "seo": "Gidsen: muziek, oefenen, stemmen – PrismTune Studio"},
      "pl": {"h": "Poradniki", "sub": "Jasne odpowiedzi o muzyce, ćwiczeniu, strojeniu i spokojnych dźwiękach.", "short": "Krótka odpowiedź", "faq": "Pytania", "get": "Wypróbuj {}", "free": "Za darmo, bez konta, bez reklam.", "by": "Autor: PrismTune Studio, twórcy {}. Aktualizacja: {}.", "seo": "Poradniki: muzyka, ćwiczenie, strojenie – PrismTune Studio"},
      "ru": {"h": "Руководства", "sub": "Понятные ответы о музыке, занятиях, настройке и спокойных звуках.", "short": "Коротко", "faq": "Вопросы", "get": "Попробуйте {}", "free": "Бесплатно, без аккаунта и рекламы.", "by": "Автор: PrismTune Studio, разработчик {}. Обновлено {}.", "seo": "Руководства: музыка, занятия, настройка – PrismTune Studio"},
      "tr": {"h": "Rehberler", "sub": "Müzik, çalışma, akort ve sakin sesler hakkında net yanıtlar.", "short": "Kısa yanıt", "faq": "Sorular", "get": "{} uygulamasını deneyin", "free": "Ücretsiz, hesapsız, reklamsız.", "by": "Yazan: PrismTune Studio, {} geliştiricisi. Güncelleme: {}.", "seo": "Rehberler: müzik, çalışma, akort – PrismTune Studio"},
      "id": {"h": "Panduan", "sub": "Jawaban jelas tentang musik, latihan, penyeteman, dan suara tenang.", "short": "Jawaban singkat", "faq": "Pertanyaan", "get": "Coba {}", "free": "Gratis, tanpa akun, tanpa iklan.", "by": "Ditulis oleh PrismTune Studio, pembuat {}. Diperbarui {}.", "seo": "Panduan: musik, latihan, penyeteman – PrismTune Studio"},
      "ko": {"h": "가이드", "sub": "음악, 연습, 조율, 편안한 소리에 관한 명확한 답변입니다.", "short": "짧은 답변", "faq": "자주 묻는 질문", "get": "{} 사용해 보기", "free": "무료이며 계정도 광고도 없습니다.", "by": "작성: PrismTune Studio({} 개발사). 업데이트: {}", "seo": "가이드: 음악, 연습, 조율 – PrismTune Studio"},
      "zh": {"h": "指南", "sub": "关于音乐、练习、调音和舒缓声音的清晰解答。", "short": "简短回答", "faq": "常见问题", "get": "试试 {}", "free": "免费，无需账号，没有广告。", "by": "作者：PrismTune Studio（{} 的开发者）。更新于 {}", "seo": "指南：音乐、练习、调音 – PrismTune Studio"}}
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


# bas des guides : « À lire ensuite », le lien vers tous les guides (pluriels du polonais et du russe selon le nombre), « L'outil gratuit »
SUITE = {
    'en': ('Read next', 'All {n} guides, by topic', 'Free tool'),
    'fr': ('À lire ensuite', 'Les {n} guides, rangés par thème', 'L’outil gratuit'),
    'es': ('Para seguir leyendo', 'Las {n} guías, ordenadas por tema', 'La herramienta gratis'),
    'de': ('Als Nächstes lesen', 'Alle {n} Ratgeber, nach Themen', 'Das Gratis-Tool'),
    'it': ('Da leggere dopo', 'Tutte le {n} guide, per argomento', 'Lo strumento gratuito'),
    'pt': ('Leia em seguida', 'Os {n} guias, organizados por tema', 'A ferramenta grátis'),
    'ar': ('اقرأ بعد ذلك', 'كل الأدلة الـ{n} مرتبة حسب الموضوع', 'الأداة المجانية'),
    'nl': ('Lees hierna', 'Alle {n} gidsen, per onderwerp', 'De gratis tool'),
    'pl': ('Czytaj dalej', {'one': '{n} poradnik według tematów', 'few': 'Wszystkie {n} poradniki według tematów', 'many': 'Wszystkie {n} poradników według tematów'}, 'Darmowe narzędzie'),
    'ru': ('Читайте далее', {'one': 'Все {n} руководство по темам', 'few': 'Все {n} руководства по темам', 'many': 'Все {n} руководств по темам'}, 'Бесплатный инструмент'),
    'tr': ('Sırada okuyun', '{n} rehberin tümü, konuya göre', 'Ücretsiz araç'),
    'id': ('Baca selanjutnya', 'Semua {n} panduan, menurut topik', 'Alat gratis'),
    'ja': ('次に読む', '全{n}本のガイドをテーマ別に', '無料ツール'),
    'ko': ('다음에 읽기', '주제별 가이드 {n}개 모두 보기', '무료 도구'),
    'zh': ('接下来阅读', '全部 {n} 篇指南（按主题）', '免费工具'),
}


def nombre(forme, lang, n):
    if isinstance(forme, str):
        return forme.format(n=n)
    d, c = n % 10, n % 100
    cle = "few" if 2 <= d <= 4 and not 12 <= c <= 14 else "one" if n == 1 or (lang == "ru" and d == 1 and c != 11) else "many"
    return forme[cle].format(n=n)


def jour(d, lang):
    a, m, j = d.split("-")
    if lang == "en":
        return f"{datetime.date(2000, int(m), 1):%B} {int(j)}, {a}"
    if lang == "fr" and int(j) == 1:
        return f"1er {MOIS[lang].split()[int(m) - 1]} {a}"
    return DATES[lang].format(a=a, j=int(j), n=int(m), m=MOIS[lang].split()[int(m) - 1] if lang in MOIS else "")


# Recherche du centre d'aide : libellé, puis texte quand rien ne correspond.
CHERCHE = {"en": ("Search the guides", "Nothing found. Try another word, or write to us."), "fr": ("Chercher dans les guides", "Aucun résultat. Essayez un autre mot, ou écrivez-nous."),
           "es": ("Buscar en las guías", "Sin resultados. Prueba otra palabra o escríbenos."), "de": ("Ratgeber durchsuchen", "Nichts gefunden. Versuche ein anderes Wort oder schreib uns."),
           "it": ("Cerca nelle guide", "Nessun risultato. Prova un’altra parola o scrivici."), "pt": ("Buscar nos guias", "Nada encontrado. Tente outra palavra ou escreva para nós."),
           "ar": ("ابحث في الأدلة", "لا توجد نتائج. جرّب كلمة أخرى أو راسلنا."), "nl": ("Zoeken in de gidsen", "Niets gevonden. Probeer een ander woord of schrijf ons."),
           "pl": ("Szukaj w poradnikach", "Brak wyników. Spróbuj innego słowa lub napisz do nas."), "ru": ("Поиск по руководствам", "Ничего не найдено. Попробуйте другое слово или напишите нам."),
           "tr": ("Rehberlerde ara", "Sonuç yok. Başka bir kelime deneyin veya bize yazın."), "id": ("Cari di panduan", "Tidak ada hasil. Coba kata lain atau hubungi kami."),
           "ja": ("ガイドを検索", "見つかりませんでした。別の言葉で試すか、お問い合わせください。"), "ko": ("가이드 검색", "결과가 없습니다. 다른 단어로 검색하거나 문의해 주세요."), "zh": ("搜索指南", "没有找到结果。请换个词，或联系我们。")}
GLOS = {"en": ("Music and sound glossary", "The words you meet in our apps and guides, explained in two sentences."), "fr": ("Glossaire de la musique et du son", "Les mots que l'on croise dans nos apps et nos guides, expliqués en deux phrases.")}
OUTILS = {"prismpitch": ("tuner", "metronome"), "prismpractice": ("slowdown",)}


def glossaire():
    mots, texte = [], open(os.path.join(B.SRC, "glossaire.md"), encoding="utf-8").read()
    for l in texte.splitlines()[1:]:
        if re.match(r"(en|fr): ", l): mots[-1][l[:2]] = [x.strip() for x in l[4:].split(" | ", 1)]
        elif l.strip(): mots.append(dict(zip(("id", "app", "lien"), (x.strip() for x in l.split("|")))))
    return mots


def nom_page(p, lang, tous):
    g = next((g for g in tous if g["slug"] == p), None)
    if g: return g[lang]["title"]
    return visus(lang)[0] if p == "visualizers" else studio.NAME.get(p) or studio.t("nav." + p, lang)


def page_glossaire(lang, tous):
    t, sous = GLOS[lang]
    mots = sorted(glossaire(), key=lambda m: m[lang][0].lower().replace("é", "e"))
    return (f'<div class="title"><h1>{t}</h1><p class="lead">{ligne(sous)}</p></div><dl class="mots-cles">' + "".join(
        f'<div id="{m["id"]}"><dt>{ligne(m[lang][0])}</dt><dd><p>{ligne(m[lang][1])}</p><a href="{m["lien"]}.html">{ligne(nom_page(m["lien"], lang, tous))}</a></dd></div>' for m in mots) + "</dl>")


VIZ = json.load(open(os.path.join(B.SRC, "visualizers.json"), encoding="utf-8"))


def visus(lang):
    """Titre et phrase de la galerie : les mêmes que sur la page PrismTune (table commune)."""
    return re.split(r"(?<=[.。])", studio.t("wall.title", lang), maxsplit=1)[0].strip().rstrip(".。"), studio.t("wall.text", lang)


def page_visus(lang):
    s = f'<div class="title"><h1>{ligne(studio.t("wall.title", lang))}</h1><p class="lead">{ligne(visus(lang)[1])}</p></div>'
    for f, noms in VIZ["familles"].items():
        s += f'<section class="galerie"><h2>{noms[lang]}</h2><div>'
        for v in (v for v in VIZ["visualizers"] if v["famille"] == f):
            libre = f' <small>{ligne(studio.t("wall.free", lang))}</small>' if v["id"] in VIZ["gratuits"] else ""
            texte = f'<p>{ligne(v["desc"][lang])}</p>' if "desc" in v else ""
            s += f'<figure id="{v["id"]}"><img src="img/viz/{v["id"]}.webp" alt="{html.escape(v["nom"])}" width="360" height="480" loading="lazy"><figcaption><b translate="no">{html.escape(v["nom"])}</b>{libre}{texte}</figcaption></figure>'
        s += "</div></section>"
    icon = next(i for p, _, i, *_ in studio.APPS_LIST if p == "prismtune")
    return s + f'<section class="onphone"><img src="{icon}" alt="" width="96" height="96"><div><h2>{UI[lang]["get"].format("PrismTune")}</h2><p>{UI[lang]["free"]} <a href="prismtune.html">PrismTune</a></p>{stores({"app": "prismtune", "slug": "visualizers"}, lang)}</div></section>'


def centre(lang, tous):
    """guides.html : tout ce qui aide, rangé par app."""
    u, (ch, rien) = UI[lang], CHERCHE[lang]
    s = f'<div class="title"><h1>{u["h"]}</h1><p class="lead">{u["sub"]}</p><input type="search" class="cherche" placeholder="{html.escape(ch)}" aria-label="{html.escape(ch)}" autocomplete="off"></div>'
    s += f'<nav class="rayons">' + "".join(f'<a href="#{p}">{ligne(studio.t("verb." + p, lang))}</a>' for p, *_ in studio.APPS_LIST) + (f'<a href="glossary.html">{ligne(GLOS[lang][0])}</a>' if lang in GLOS else "") + "</nav>"
    for p, n, icon, *_ in studio.APPS_LIST:
        fiches = ""
        for g in (g for g in tous if g["app"] == p and lang in g):
            mots = " ".join([g[lang]["title"], g[lang]["desc"], g["slug"], *(q for q, _ in g[lang]["faq"]), *(t for t, _ in g[lang]["sections"])])
            fiches += f'<a href="{g["slug"]}.html" data-mots="{html.escape(mots)}"><h3>{ligne(g[lang]["title"])}</h3><p>{ligne(g[lang]["desc"])}</p></a>'
        plus = [(o, studio.t("nav." + o, lang)) for o in OUTILS.get(p, ())] + ([("visualizers", visus(lang)[0])] if p == "prismtune" else []) + [(p, n)]
        s += (f'<section class="rayon" id="{p}"><div class="tete"><h2>{ligne(studio.t("verb." + p, lang))}</h2><p>{ligne(studio.t("kind." + p, lang))}</p>'
              + "".join(f'<a href="{a}.html" data-mots="{html.escape(b)}">{ligne(b)}</a>' for a, b in plus) + f'</div><div class="liste">{fiches}</div></section>')
    if lang in GLOS:
        s += f'<section class="rayon termes"><div class="tete"><h2>{ligne(GLOS[lang][0])}</h2></div><div class="puces">' + "".join(f'<a href="glossary.html#{m["id"]}" data-mots="{html.escape(" ".join(m[lang]))}">{ligne(m[lang][0])}</a>' for m in glossaire()) + "</div></section>"
    return s + f'<p class="rien" role="status" hidden>{rien}</p>'


def lire(path):
    head, *parts = re.split(r"^== (\w+)\n", open(path, encoding="utf-8").read(), flags=re.M)
    g = {"slug": os.path.basename(path)[:-3], **dict(re.findall(r"^(\w+): *(.*)$", head, re.M))}
    for lang, body in zip(parts[::2], parts[1::2]):
        body = tableaux.sens(tableaux.developpe(body, lang), lang)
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


OUTILS_APP = {**{n: "practice" for n in ("capo", "transposition", "bourdon", "bpm", "etirement", "centre")}, "aveugle": "tune", "analyse": "tune"}  # couleur du bloc ; les autres sont aux couleurs de PrismPitch


CALCULS = ("ton", "bourdon", "groupes", "bpm")  # ces outils partagent outils-calculs.js (testé par _src/tests/test.js)


def outil(nom, lang):
    """Bloc vide que le script de l'outil remplit ; une langue sans textes arrête la fabrication."""
    t = tableaux.outil(nom, lang)
    return f'<div class="bench outil {OUTILS_APP.get(nom, "")}" data-outil="{nom}" data-textes="{html.escape(json.dumps(t, ensure_ascii=False))}"></div>'


def ligne(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)


def bloc(lines, lang, titre):
    out, i = [], 0
    while i < len(lines):
        k = lines[i][:2]
        if lines[i].startswith("@outil "):
            out.append(outil(lines[i][7:].strip(), lang)); i += 1
            continue
        if k in ("- ", "| "):
            j = i
            while j < len(lines) and lines[j][:2] == k: j += 1
            if k == "- ": out.append("<ul>" + "".join(f"<li>{ligne(x[2:])}</li>" for x in lines[i:j]) + "</ul>")
            else:
                rows = [[ligne(c.strip()) for c in re.sub(r"^\s*\||\|\s*$", "", x).split(" | ")] for x in lines[i:j]]  # une case vide reste une case
                table = ("<table><thead><tr>" + "".join(f'<th scope="col">{c}</th>' if c else "<td></td>" for c in rows[0]) + "</tr></thead><tbody>"
                           + "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows[1:]) + "</tbody></table>")
                # tableau large : il défile, la première colonne reste en place
                out.append(f'<div class="defile" role="region" tabindex="0" aria-label="{html.escape(titre)}">{table}</div>' if len(rows[0]) > 5 else table)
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
    f = f"img/{a}-ecran-%s.jpg" if a == "tune" else f"img/{a}-son-%s.jpg" if vue == "son" else f"img/{a}-hauteur-%s.jpg" if vue == "hauteur" else f"img/{a}-ecran{vue}-%s.jpg"
    return f % (lang if os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), f % lang)) else "en")  # capture anglaise tant que l'app n'en a pas dans cette langue


def introuvable():
    """404.html : GitHub Pages la montre pour toute adresse inconnue, donc chemins depuis la racine."""
    s = open(os.path.join(B.OUTPUT, "press.html"), encoding="utf-8").read()
    s = re.sub(r"<title>.*?</script>\n", '<base href="/">\n<title>Page not found – PrismTune Studio</title>\n<meta name="robots" content="noindex">\n', s, count=1, flags=re.S)
    s = s.replace(' data-root="1"', "", 1)
    apps = "".join(f'<li><a href="{p}.html">{n}</a></li>' for p, n, *_ in studio.APPS_LIST)
    s = s.replace("press@prismtunestudio.com", "support@prismtunestudio.com")  # adresse perdue : l'aide, pas la presse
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


# ce que montre la capture de PrismPractice choisie par « vue: » (texte alternatif)
VUES = {"son": "shot.practice.son", "1": "shot.practice.boucle", "2": "shot.practice.vitesse", "3": "shot.practice.boucle", "4": "shot.practice.accords", "hauteur": "shot.practice.hauteur"}


def suite(g, lang, tous):
    """Bas d'un guide : le guide conseillé en grand, les suivants, l'outil gratuit et le lien vers tous les guides."""
    par = {o["slug"]: o for o in tous if lang in o}
    lies = g.get("related", "").split()
    faux = [x for x in lies if x not in par or x == g["slug"]]
    if len(lies) < 3 or faux:
        raise SystemExit(f"{g['slug']} ({lang}) : « related: » demande au moins 3 guides existants, autres que lui-même ; à corriger : {faux or lies}")
    tete, autres = par[lies[0]][lang], lies[1:]
    outil = g.get("tool")
    s = (f'<section class="suite" aria-labelledby="suite"><h2 id="suite">{SUITE[lang][0]}</h2><a class="tete-lu" href="{lies[0]}.html"><h3>{ligne(tete["title"])}</h3><p>{ligne(tete["desc"])}</p></a><ul>'
         + "".join(f'<li><a href="{x}.html">{ligne(par[x][lang]["title"])}</a></li>' for x in autres) + '</ul><div class="a-cote">')
    if outil:
        s += f'<p>{SUITE[lang][2]}</p><a class="outil-lien" href="{outil}.html">{ligne(studio.t("nav." + outil, lang))}</a>'
    return s + f'<a href="guides.html">{nombre(SUITE[lang][1], lang, len(par))}</a></div></section>'


def corps(g, lang, tous):
    d, u = g[lang], UI[lang]
    name = studio.NAME[g["app"]]
    icon = next(i for p, _, i, *_ in studio.APPS_LIST if p == g["app"])
    s = f'<div class="title"><h1>{ligne(d["title"])}</h1><p class="quiet">{u["by"].format(name, jour(g.get("date", DATE), lang))}</p></div><div class="guide">'
    s += f'<section class="answer"><h2>{u["short"]}</h2><div><p>{ligne(d["short"])}</p></div></section>'
    noms = list(dict.fromkeys(x[7:].strip() for _, lines in d["sections"] for x in lines if x.startswith("@outil ")))
    for k, (t, lines) in enumerate(d["sections"]):
        vue = f'<figure><img src="{ecran(g["app"], lang, g.get("vue", "1"))}" alt="{name} : {html.escape(studio.t(VUES[g.get("vue", "1")], lang) if g["app"] == "prismpractice" else d["title"])}" loading="lazy" width="552" height="1200"></figure>' if k == len(d["sections"]) - 1 and not noms else ""  # pas de capture sous un outil : elle laissait un grand vide
        s += f"<section><h2>{ligne(t)}</h2><div>{vue}{bloc(lines, lang, t)}</div></section>"
    s += f'<section><h2>{u["faq"]}</h2><div>' + "".join(f"<h3>{ligne(q)}</h3><p>{ligne(a)}</p>" for q, a in d["faq"]) + "</div></section></div>"
    titre = studio.t("more", lang) + " " + name if studio.fiche(g["app"]).get("bientot") else u["get"].format(name)  # pas encore sortie : « Découvrir »
    s += f'<section class="onphone"><img src="{icon}" alt="" width="96" height="96"><div><h2>{titre}</h2><p>{u["free"]} <a href="{g["app"]}.html">{name}</a></p>{stores(g, lang)}</div></section>'
    s += suite(g, lang, tous)
    if noms:  # chargés seulement sur les pages qui ont un outil
        s += '<link rel="stylesheet" href="outils-style.css?v=5">' + "".join(f'<script src="outils-{n}.js?v=7" defer></script>' for n in ["compte", "commun", *(["calculs"] if set(noms) & set(CALCULS) else []), *noms])
    return s


def liens(corps, lang, langues):
    """Lien vers une page qui n'existe pas encore dans cette langue (guide, glossaire) : on va à la version anglaise."""
    return re.sub(r'href="((?:guide-[\w-]+|glossary))\.html', lambda m: m[0] if lang == "en" or lang in langues.get(m[1], ()) else f'href="../{m[1]}.html', corps)


def main():
    tous = [lire(p) for p in sorted(glob.glob(os.path.join(B.SRC, "guides", "*.md")))]
    modele = open(os.path.join(B.SRC, "press.html"), encoding="utf-8").read()
    avant, apres = modele.split("<main>")[0], modele.split("</main>")[1]
    avant = avant.replace("p-press", "p-guide")
    pages = {g["slug"]: {l: corps(g, l, tous) for l in LANGS if l in g} for g in tous}
    pages["guides"] = {l: centre(l, tous) for l in LANGS}
    pages["visualizers"] = {l: page_visus(l) for l in LANGS}
    pages["glossary"] = {l: page_glossaire(l, tous) for l in GLOS}
    langues = {p: set(c) for p, c in pages.items()}
    pages = {p: {l: liens(c, l, langues) for l, c in cs.items()} for p, cs in pages.items()}
    studio.PAGE_LANGS.update({p: list(c) for p, c in pages.items()})
    metas = {"guides": lambda l: (UI[l]["seo"], UI[l]["sub"]), "visualizers": lambda l: (f"{visus(l)[0]} – PrismTune", visus(l)[1]), "glossary": lambda l: (GLOS[l][0] + studio.SUFFIX, GLOS[l][1])}
    ancien, toutes = B.schema, B.LANGS
    data = {g["slug"]: g for g in tous}

    def schema(page, lang):
        org = {"@type": "Organization", "name": "PrismTune Studio", "url": B.BASE, "logo": B.BASE + "img/studio-icon.png"}
        if page == "glossary":
            return {"@context": "https://schema.org", "@type": "DefinedTermSet", "name": GLOS[lang][0], "url": B.url(lang, page), "inLanguage": lang, "publisher": org,
                    "hasDefinedTerm": [{"@type": "DefinedTerm", "name": m[lang][0], "description": re.sub(r"\*\*|\[(.+?)\]\(.+?\)", r"\1", m[lang][1]), "url": B.url(lang, page) + "#" + m["id"]} for m in glossaire()]}
        if page in metas:
            return {"@context": "https://schema.org", "@type": "CollectionPage", "name": metas[page](lang)[0], "url": B.url(lang, page), "inLanguage": lang, "publisher": org}
        d = data[page][lang]
        clair = lambda x: re.sub(r"\[(.+?)\]\(.+?\)", r"\1", x)
        return {"@context": "https://schema.org", "@graph": [
            {"@type": "Article", "headline": d["title"], "description": d["desc"], "inLanguage": lang, "datePublished": data[page].get("cree", data[page].get("date", DATE)), "dateModified": data[page].get("date", DATE), "author": org, "publisher": org,
             "mainEntityOfPage": B.url(lang, page), "image": B.BASE + B.APPS[data[page]["app"]]["social"], "about": {"@type": "MobileApplication", "name": studio.NAME[data[page]["app"]], "url": B.url(lang, data[page]["app"])}},
            {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": clair(a)}} for q, a in d["faq"]]}]}
    B.schema, B.LANGS = schema, LANGS
    try:
        for page, corpsl in pages.items():
            B.META[page] = {l: metas[page](l) if page in metas else (data[page][l]["seo"], data[page][l]["desc"]) for l in corpsl}
            tmp = os.path.join(B.SRC, page + ".html")
            for l in corpsl:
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
    s = re.sub(r"  <url><loc>[^<]*/(?:guides?[-\w]*|visualizers|glossary)\.html</loc>.*?</url>\n", "", s, flags=re.S)
    plus = "".join(f"  <url><loc>{B.url(l, p)}</loc>\n" + "".join(f'    <xhtml:link rel="alternate" hreflang="{x}" href="{B.url(x, p)}"/>\n' for x in pages[p]) + f'    <xhtml:link rel="alternate" hreflang="x-default" href="{B.url("en", p)}"/>\n' + "  </url>\n" for p in pages for l in pages[p])
    open(plan, "w", encoding="utf-8").write(s.replace("</urlset>", plus + "</urlset>"))
    txt = ["# PrismTune Studio", "", "> Music and sound apps for iPhone and Android. They work offline, with no account, no ads and no tracking. They are free, some with an optional Premium paid once.", "", "## Apps"]
    for p, n, _, ios, android in studio.APPS_LIST:
        txt.append(f"- [{n}]({B.url('en', p)}): {B.META[p]['en'][1]}" + (" iPhone: coming soon" if studio.fiche(p).get("bientot") else f" App Store: https://apps.apple.com/app/{ios}") + (f" Google Play: https://play.google.com/store/apps/details?id={android}" if android else " Android: in testing"))
    txt += ["", "## Guides"] + [f"- [{g['en']['title']}]({B.url('en', g['slug'])}): {g['en']['desc']}" for g in tous] + [f"- [{metas[p]('en')[0]}]({B.url('en', p)}): {metas[p]('en')[1]}" for p in ("visualizers", "glossary")]
    txt += ["", "## Free tools", *[f"- [{studio.t('nav.' + p, 'en')}]({B.url('en', p)})" for p in studio.TOOLS], "", "## Contact", "- Help and support: support@prismtunestudio.com", "- Press: press@prismtunestudio.com", "- Partnerships: partners@prismtunestudio.com", "- Anything else: contact@prismtunestudio.com"]
    open(os.path.join(B.OUTPUT, "llms.txt"), "w", encoding="utf-8").write("\n".join(txt) + "\n")
    introuvable()
    dates()
    print("ok :", sum(map(len, pages.values())), "pages de guides, 404, sitemap.xml, llms.txt")


main()
