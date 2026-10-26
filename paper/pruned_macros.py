#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Macros de la part informative des triplets, depuis out_final/pruned.json.

Un chiffre de 325 millions de triplets ne dit pas ce qu'il contient : une
valeur portee par presque tous les items d'une categorie ne separe aucun de ses
produits. Ce generateur donne le compte qui subsiste quand on retire les
entites attachees a plus d'un dixieme des items -- la regle de l'analyse des
hubs -- de sorte que le chiffre d'annonce soit lu a cote de celui qui compte.

    python pruned_macros.py
"""
import io
import json
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(RACINE, "out_final", "pruned.json")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")


def joli(nom):
    return nom.replace("_and_", " \\& ").replace("_", " ")


def milliers(n):
    return "{:,}".format(int(n)).replace(",", "\\,")


def main():
    if not os.path.exists(SRC):
        sys.exit("manquant : %s (lancer measure_pruned.py)" % SRC)
    d = json.load(io.open(SRC, encoding="utf-8"))
    r = d["resume"]
    macros = [
        ("tripletsRetenus", milliers(r["retenus"])),
        ("partRetenue", "%.1f" % (100 * r["part_retenue"])),
        ("partElaguee", "%.1f" % (100 * (1 - r["part_retenue"]))),
        ("seuilElagage", "%.0f" % (100 * r["seuil"])),
        ("catRetenueMin", joli(r["cat_min"])),
        ("partRetenueMin", "%.1f" % (100 * r["part_min"])),
        ("catRetenueMax", joli(r["cat_max"])),
        ("partRetenueMax", "%.1f" % (100 * r["part_max"])),
        ("nbCatElaguees", "%d" % r["categories"]),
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
    print("%s triplets retenus sur %s, soit %.1f%% au seuil de %.0f%% des items"
          % (milliers(r["retenus"]), milliers(r["triplets"]),
             100 * r["part_retenue"], 100 * r["seuil"]))
    print("de %.1f%% (%s) a %.1f%% (%s) selon la categorie"
          % (100 * r["part_min"], joli(r["cat_min"]),
             100 * r["part_max"], joli(r["cat_max"])))
    print("%d macros ecrites" % len(macros))
    return 0


if __name__ == "__main__":
    sys.exit(main())
