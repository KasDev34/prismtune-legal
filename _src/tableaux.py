"""Mots des outils et tableaux calculés : une seule source par langue, _src/mots/<langue>.json.
Dans un guide, {{capo}}, {{freq}}, {{hz:C4@442}}… sont remplacés ici ; les outils lisent les mêmes mots (guides.py).
Reprend les calculs de vague1-r1/calcule.py (l'anglais et le français sont écrits en dur dans leurs guides)."""
import functools, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
NOTES = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"]
MAJ = ["C", "D♭", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"]
MIN = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "G♯", "A", "B♭", "B"]
ACC = {"standard": "E2 A2 D3 G3 B3 E4", "half": "E♭2 A♭2 D♭3 G♭3 B♭3 E♭4", "dadgad": "D2 A2 D3 G3 A3 D4",
       "openg": "D2 G2 D3 G3 B3 D4", "opend": "D2 A2 D3 F♯3 A3 D4", "dropc": "C2 G2 C3 F3 A3 D4"}
FORMES = [(0, False), (9, False), (7, False), (4, False), (2, False), (9, True), (4, True), (2, True)]
INSTR = [("trumpet", "D4", "seconde_ton"), ("soprano", "D4", "seconde"), ("alto", "A4", "sixte"), ("clarinet_a", "E♭4", "tierce"),
         ("tenor", "D5", "neuvieme"), ("baritone", "A5", "octave_sixte"), ("horn", "G4", "quinte"), ("guitar", "C5", "octave")]
CORDES = [("guitare_seule", "E2 A2 D3 G3 B3 E4"), ("basse", "E1 A1 D2 G2"), ("violon", "G3 D4 A4 E5"), ("ukulele_sol_aigu", "G4 C4 E4 A4")]


@functools.lru_cache(maxsize=None)
def mots(lang):
    with open(os.path.join(ICI, "mots", lang + ".json"), encoding="utf-8") as f:
        return json.load(f)


def outil(nom, lang):
    """Les mots d'un outil : ceux des tableaux (notes, formats) puis les siens. Une langue incomplète arrête la fabrication."""
    m = mots(lang)
    return {"code": lang, **{k: v for k, v in m["tables"].items() if k.startswith(("notes_", "accords_", "format_", "tonalites_", "acc_", "instr_")) or k in ("decimale", "baisser")}, **m["outils"][nom]}


def sens(texte, lang):
    """Page arabe : sans marque, « D♭ » s'affiche « ♭D » ; U+200E rattache le dièse ou le bémol à sa lettre."""
    return re.sub(r"([A-G][♯♭#])", "\\1\u200e", texte) if lang == "ar" else texte


def developpe(texte, lang):
    if "{{" not in texte:
        return texte
    w = mots(lang)["tables"]
    iso = (lambda s: "\u2068" + s + "\u2069") if lang == "ar" else (lambda s: s)  # page arabe : le nom garde son sens, puis la lettre entre parenthèses

    def midi(n):
        m = re.match(r"([A-G])([♯♭]?)(\d)$", n)
        return (int(m[3]) + 1) * 12 + PC[m[1]] + {"♯": 1, "♭": -1, "": 0}[m[2]]

    def nom(n, quoi):  # « E♭ » → nom du pays (notes) ou lettre des grilles (accords)
        pc = (PC[n[0]] + ("♯" in n) - ("♭" in n)) % 12
        return w[quoi + ("_dieses" if "♯" in n else "_bemols")][pc]

    def accord(pc, mineur):
        n = (MIN if mineur else MAJ)[pc % 12]
        return w["format_accord_mineur" if mineur else "format_accord"].format(nom=nom(n, "notes"), lettre=nom(n, "accords"))

    def note(n, fmt="format_note"):
        return iso(w[fmt].format(nom=nom(n[:-1], "notes"), lettre=nom(n[:-1], "accords"), octave=n[-1]))

    def nb(x, d=2):
        return f"{x:.{d}f}".replace(".", w["decimale"])

    def hz(m, la=440):
        return la * 2 ** ((m - 69) / 12)

    def pluriel(formes, n):
        for k, v in formes.items():
            a, _, b = k.rstrip("+").partition("-")
            if int(a) == n or (b and int(a) <= n <= int(b)) or (k.endswith("+") and n >= int(a)):
                return v.replace("{n}", str(n))
        raise ValueError((lang, n, formes))

    def table(lignes):
        return "\n".join("| " + " | ".join(map(str, r)) + " |" for r in lignes)

    def bloc(quoi, arg):
        if quoi == "freq":
            tete = [w["note"]] + [w["octave_entete" if o == 0 else "octave_entete_court"].format(n=o) for o in range(9)]
            return table([tete] + [[w["format_ligne_frequence"].format(nom=nom(n, "notes"), lettre=nom(n, "accords"))] + [nb(hz((o + 1) * 12 + p)) for o in range(9)] for p, n in enumerate(NOTES)])
        if quoi == "cordes":
            return table([[w["instrument"], w["cordes_a_vide"]]] + [[w[k], w["separateur_liste"].join(iso(w["format_corde_hz"].format(note=note(n), hz=nb(hz(midi(n))))) for n in s.split())] for k, s in CORDES])
        if quoi == "acc":
            std = [midi(n) for n in ACC["standard"].split()]
            return table([[w["corde"], w["note"], w["hertz"], w["ecart_standard"]]] + [
                [6 - i, note(n), nb(hz(midi(n))), w["inchangee"] if midi(n) == std[i] else pluriel(w["baisser"], std[i] - midi(n))] for i, n in enumerate(ACC[arg].split())])
        if quoi == "reperes":
            lignes = [[w["accordage"]] + [f"\u2066{s} → {s - 1}\u2069" if lang == "ar" else f"{s} → {s - 1}" for s in range(6, 1, -1)]]
            for k, s in ACC.items():
                m = [midi(n) for n in s.split()]
                lignes.append([w["acc_" + k]] + [w["case_n"].format(n=m[i + 1] - m[i]) for i in range(5)])
            return table(lignes)
        if quoi == "capo":
            return table([[w["forme_jouee"]] + [w["capo_n"].format(n=c) for c in range(1, 8)]] + [[accord(p, m)] + [accord(p + c, m) for c in range(1, 8)] for p, m in FORMES])
        if quoi == "instr":
            return table([[w["instrument"], w["note_ecrite_do4"], w["ecrit_au_dessus"]]] + [[w["instr_" + i], note(n), w["int_" + x]] for i, n, x in INSTR])
        if quoi == "trans":
            return table([[w["tonalite_reelle"], w["col_si_bemol"], w["col_mi_bemol"], w["col_cor_fa"]]] + [[accord(p + d, arg == "min") for d in (0, 2, 9, 7)] for p in range(12)])
        if quoi == "hz":
            n, _, la = arg.partition("@")
            return nb(hz(midi(n), int(la or 440)))
        if quoi in ("ch", "chm"):
            p, c = map(int, arg.split("@"))
            return accord(p + c, quoi == "chm")
        if quoi == "ch7":  # « A7@2 » ou « Em7@2 »
            f, c = arg.split("@")
            n = MAJ[(PC[f[0]] + int(c)) % 12] if not f.endswith("m7") else MIN[(PC[f[0]] + int(c)) % 12]
            return nom(n, "notes" if "{nom}" in w["format_accord"] else "accords") + ("m" if f.endswith("m7") else "") + "7"
        if quoi == "ratio":
            return nb(2 ** (1 / 12), 5)
        raise ValueError((lang, quoi))

    return re.sub(r"\{\{(\w+)(?::([^}]*))?\}\}", lambda x: bloc(x[1], x[2]), texte)
