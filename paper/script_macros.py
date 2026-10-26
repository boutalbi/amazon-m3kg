#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Macros de la part de valeurs non latines, depuis out_final/scripts.json
ecrit par measure_scripts.py.

Deux parts repondent a deux questions differentes et on publie les deux : la
part ponderee par la taille des categories dit quelle fraction du graphe
publie echappe aux regles, la part a echantillon egal dit a quel point le
phenomene est present categorie par categorie.

    python script_macros.py
"""
import io
import json
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(RACINE, "out_final", "scripts.json")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")
# Les noms Unicode ne sont pas des noms de systeme d'ecriture lisibles.
LISIBLE = {"CJK": "Chinese, Japanese and Korean ideographs",
           "KATAKANA": "katakana", "HIRAGANA": "hiragana",
           "KATAKANA-HIRAGANA": "katakana", "GREEK": "Greek",
           "CYRILLIC": "Cyrillic", "ARABIC": "Arabic", "HEBREW": "Hebrew",
           "ARMENIAN": "Armenian", "THAI": "Thai", "DEVANAGARI": "Devanagari"}


def joli(nom):
    return nom.replace("_and_", " \\& ").replace("_", " ")


def main():
    if not os.path.exists(SRC):
        sys.exit("manquant : %s (lancer measure_scripts.py)" % SRC)
    d = json.load(io.open(SRC, encoding="utf-8"))
    r = d["resume"]

    # Les deux premiers scripts distincts, katakana et hiragana comptant pour
    # un seul systeme : les lister tous les deux serait redondant.
    vus, tete = set(), []
    for nom in r["scripts"]:
        lib = LISIBLE.get(nom, nom.lower())
        if lib not in vus:
            vus.add(lib)
            tete.append(lib)
        if len(tete) == 2:
            break

    macros = [
        ("partNonLatin", "%.3f" % (100 * r["part_ponderee"])),
        ("partNonLatinEgal", "%.3f" % (100 * r["part_occurrences"])),
        ("partNonLatinIcBas", "%.3f" % (100 * r["wilson"][0])),
        ("partNonLatinIcHaut", "%.3f" % (100 * r["wilson"][1])),
        ("catNonLatinMax", joli(r["categorie_max"])),
        ("partNonLatinMax", "%.2f" % (100 * r["part_max"])),
        ("scriptsNonLatins", " and ".join(tete)),
        ("echNonLatin", "{:,}".format(r["echantillon_total"]).replace(",", "\\,")),
        ("nbCatNonLatin", "%d" % r["categories"]),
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

    print("part ponderee %.3f%% | a echantillon egal %.3f%% [%.3f, %.3f]"
          % (100 * r["part_ponderee"], 100 * r["part_occurrences"],
             100 * r["wilson"][0], 100 * r["wilson"][1]))
    print("maximum %s a %.2f%% | scripts : %s"
          % (joli(r["categorie_max"]), 100 * r["part_max"], ", ".join(tete)))
    print("%d macros ecrites" % len(macros))
    return 0


if __name__ == "__main__":
    sys.exit(main())
