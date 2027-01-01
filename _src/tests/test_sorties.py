#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Toute version que Google Play affiche doit être annoncée « en ligne » dans sorties.json.
  python3 -I _src/tests/test_sorties.py                        → lit les fiches publiques
  python3 -I _src/tests/test_sorties.py tune=1.8.1 pitch=2.3.2 → versions données (sans réseau)
Une fiche illisible fait aussi échouer le test : on ne sait pas si la page Nouveautés est à jour."""
import json
import os
import re
import subprocess
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def lit(nom):
    with open(os.path.join(SRC, nom), encoding="utf-8") as f:
        return json.load(f)


def sur_google_play(paquet):
    """La version publique ; "" : pas de fiche publique (test fermé) ; None : page illisible."""
    url = f"https://play.google.com/store/apps/details?id={paquet}&hl=fr&gl=FR"
    sortie = subprocess.run(["curl", "-s", "-m", "20", "-w", "\n%{http_code}", url], capture_output=True).stdout.decode("utf-8", "replace")
    page, _, code = sortie.rpartition("\n")
    v = re.search(r'\[\[\["(\d+(?:\.\d+)+)"\]\]', page)
    if code == "200" and v:
        return v.group(1)
    return "" if code == "404" else None


def manquantes(sorties, en_ligne):
    """en_ligne = {app: version publique}. Une phrase par version absente."""
    annoncees = {(r["app"], r["version"]) for r in sorties if r.get("android") == "live"}
    out = []
    for app, version in sorted(en_ligne.items()):
        if version is None:
            out.append(f"{app} : fiche Google Play illisible")
        elif version and (app, version) not in annoncees:
            out.append(f"{app} {version} est sur Google Play mais pas « en ligne » dans sorties.json")
    return out


if __name__ == "__main__":
    if sys.argv[1:]:
        en_ligne = dict(a.split("=", 1) for a in sys.argv[1:])
    else:
        paquets = {a["id"].removeprefix("prism") if a["id"] != "prismtune" else "tune": a["android"] for a in lit("apps.json") if a["android"]}
        en_ligne = {app: sur_google_play(p) for app, p in paquets.items()}
    erreurs = manquantes(lit("sorties.json"), en_ligne)
    for e in erreurs:
        print("✗", e)
    if not erreurs:
        print("✓ Nouveautés à jour avec Google Play :", ", ".join(f"{a} {v}" for a, v in sorted(en_ligne.items()) if v))
    sys.exit(1 if erreurs else 0)
