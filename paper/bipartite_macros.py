#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Macros sur la forme du graphe, depuis out_final/bipartite.json.

Le graphe relie des produits a des valeurs d'attribut ; il ne relie presque
jamais deux entites entre elles. C'est une propriete a annoncer, pas a laisser
decouvrir : elle borne ce qu'un modele a chemins multi-sauts peut y trouver.

Le fichier source est ecrit par le comptage des aretes posterieures au
marqueur « # taxonomie » de chaque .kg.

    python bipartite_macros.py
"""
import csv
import io
import json
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(RACINE, "out_final", "bipartite.json")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")
# Une grandeur, une source. Les aretes entite-entite viennent de bipartite.json,
# qui les compte apres le marqueur « # taxonomie ». Les aretes produit-valeur
# viennent du releve fait dans les .kg : le champ item_attribut de
# bipartite.json reprenait la somme des relations des .report.json, laquelle
# ignore 313 triplets d'All_Beauty, et annoncait donc 325 567 233 au lieu de
# 325 567 546. Le ratio est recalcule sur le compte releve.
MESURES = os.path.join(RACINE, "audit_valeurs", "mesures.csv")


def milliers(n):
    return "{:,}".format(int(n)).replace(",", "\\,")


def main():
    if not os.path.exists(SRC):
        sys.exit("manquant : %s" % SRC)
    d = json.load(io.open(SRC, encoding="utf-8"))
    avec = [c for c in d["par_categorie"] if c["entite_entite"] > 0]
    if not os.path.exists(MESURES):
        sys.exit("introuvable : %s\nLancer d'abord audit_valeurs.py." % MESURES)
    item_attribut = 0
    with io.open(MESURES, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh, delimiter=";"):
            item_attribut += int(r["triplets"])
    fraction = d["entite_entite"] / float(item_attribut + d["entite_entite"])
    part = 100 * fraction
    print("aretes produit-valeur relevees dans les .kg : %s" % milliers(item_attribut).replace("\\,", " "))
    print("aretes entite-entite (bipartite.json)       : %d" % d["entite_entite"])
    macros = [
        ("aretesEntiteEntite", milliers(d["entite_entite"])),
        ("aretesItemAttribut", milliers(item_attribut)),
        # Un pourcentage a quatre decimales se lit mal : on donne l'ordre de
        # grandeur en plus, qui est ce que le lecteur retiendra.
        ("partEntiteEntite", "%.4f" % part),
        # « une arete sur N » : le total divise par le nombre d'aretes
        # entite-entite, et non l'inverse d'un pourcentage.
        ("unSurEntiteEntite", milliers(round(1.0 / fraction)) if fraction else "0"),
        ("nbCatEntiteEntite", "%d" % len(avec)),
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
    print("%s aretes entite-entite sur %s, soit %.4f%% ; %d categories en ont"
          % (milliers(d["entite_entite"]), milliers(item_attribut),
             part, len(avec)))
    print("%d macros ecrites" % len(macros))
    return 0


if __name__ == "__main__":
    sys.exit(main())
