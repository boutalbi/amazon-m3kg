#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Macros du score d'audit, depuis out_final/audit_scores.json.

Ce fichier est ecrit par recompute_audit_scores.py, qui relit les journaux
d'audit et refait la moyenne sur les seules relations que la ressource publie :
le « score global » imprime dans les journaux avait ete calcule sur un graphe
portant encore les deux signaux d'evaluation, parfaits par construction.

    python audit_macros.py
"""
import io
import json
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(RACINE, "out_final", "audit_scores.json")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")


def joli(nom):
    return nom.replace("_and_", " \\& ").replace("_", " ")


def main():
    if not os.path.exists(SRC):
        sys.exit("manquant : %s (lancer recompute_audit_scores.py)" % SRC)
    d = json.load(io.open(SRC, encoding="utf-8"))
    r = d["resume"]
    macros = [
        ("qPondereMoyen", "%.1f" % r["moyenne_publiee"]),
        ("qNonPondereMoyen", "%.1f" % r["moyenne_non_ponderee"]),
        ("qAvecSignaux", "%.1f" % r["moyenne_annoncee"]),
        ("ecartSignauxMoyen", "%.1f" % r["ecart_moyen"]),
        ("ecartSignauxMax", "%.1f" % r["ecart_max"]),
        ("catEcartSignauxMax", joli(r["categorie_ecart_max"])),
        ("poidsSignauxMoyen", "%.1f" % (100 * r["poids_signaux_moyen"])),
    ]
    noms = set("\\" + n for n, _ in macros)
    gardees = []
    if os.path.exists(CHIFFRES):
        for l in io.open(CHIFFRES, encoding="utf-8").read().split("\n"):
            if l.strip() and not (l.startswith(r"\newcommand")
                                  and l.split("{")[1].split("}")[0] in noms):
                gardees.append(l)
    for nom, val in macros:
        gardees.append(r"\newcommand{\%s}{%s}" % (nom, val))
    io.open(CHIFFRES, "w", encoding="utf-8").write("\n".join(gardees) + "\n")
    print("score pondere sur les relations publiees %.1f | non pondere %.1f | "
          "annonce %.1f" % (r["moyenne_publiee"], r["moyenne_non_ponderee"],
                            r["moyenne_annoncee"]))
    print("%d macros ecrites" % len(macros))
    return 0


if __name__ == "__main__":
    sys.exit(main())
