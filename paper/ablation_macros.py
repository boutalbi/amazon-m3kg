#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Macros et tableau de l'ablation de normalisation.

Lit out_final/connectivity_arms.json, ecrit par measure_connectivity_arms.py :
pour chaque categorie, la part de paires d'items reliees a deux sauts sous
quatre graphes batis sur les memes produits, dont deux ne normalisent pas les
valeurs. La comparaison qui porte la conclusion est keys contre m3kg-details --
memes cles de details, memes entrees, seul le traitement des valeurs differe.

    python ablation_macros.py
"""
import io
import json
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(RACINE, "out_final", "connectivity_arms.json")
TEX = os.path.join(RACINE, "paper", "tables", "ablation.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")
# Ordre de lecture : du plus brut au plus traite.
ORDRE = ["raw", "keys", "m3kg-details", "m3kg"]
# Intitules courts : a sept colonnes la ligne deborde, et la legende dit ce
# que chaque bras est.
LIBELLE = {"raw": r"Every key, verbatim",
           "keys": r"Our keys, verbatim",
           "m3kg-details": r"Our keys, normalised",
           "m3kg": r"Full pipeline"}


def joli(nom):
    return nom.replace("_and_", " \\& ").replace("_", " ")


def milliers(n):
    return "{:,}".format(int(n)).replace(",", "\\,")


def main():
    if not os.path.exists(SRC):
        sys.exit("manquant : %s (lancer measure_connectivity_arms.py)" % SRC)
    donnees = json.load(io.open(SRC, encoding="utf-8"))
    par_cat = {}
    for r in donnees:
        par_cat.setdefault(r["categorie"], {})[r["bras"]] = r
    # Les categories completes d'abord, par nombre d'items communs decroissant.
    cats = [c for c, v in par_cat.items() if all(b in v for b in ORDRE)]
    cats.sort(key=lambda c: -par_cat[c][ORDRE[0]]["items_communs"])
    if not cats:
        sys.exit("aucune categorie mesuree sur les quatre bras")

    t = [r"% GENERE PAR paper/ablation_macros.py -- NE PAS EDITER A LA MAIN",
         r"\begin{table}[tb]", r"\centering",
         r"\caption{Does normalising the values connect the catalogue? Share of "
         r"item pairs two hops apart, that is sharing an entity, under four "
         r"graphs over the same products of each category. Entities carried by "
         r"more than a tenth of the items are pruned first, since one attached "
         r"to every item connects everything and measures nothing. The "
         r"comparison that isolates normalisation is the second row against the "
         r"third: same \texttt{details} keys, same inputs, values verbatim or "
         r"normalised. Sampling error is below $\pm0.05$ points everywhere "
         r"(\num{2}M pairs drawn per cell). \emph{Every key} dumps all of "
         r"\texttt{details}, \emph{our keys} keeps the ones the configuration "
         r"selects, and \emph{full pipeline} adds the title, the store and the "
         r"categories to the normalised values. \textbf{Ent.} is the number of "
         r"distinct entities the graph uses.}",
         r"\label{tab:ablation}", r"\footnotesize",
         r"\setlength{\tabcolsep}{3pt}",
         r"\begin{tabular}{l" + "rr" * len(cats) + "}", r"\toprule",
         " & " + " & ".join(r"\multicolumn{2}{c}{%s}" % joli(c) for c in cats) + r" \\"]
    t.append(" ".join(r"\cmidrule(lr){%d-%d}" % (2 + 2 * i, 3 + 2 * i)
                      for i in range(len(cats))))
    t.append("Graph & " + " & ".join(["Ent. & 2 hops"] * len(cats)) + r" \\")
    t.append(r"\midrule")
    for bras in ORDRE:
        cellules = []
        for c in cats:
            r = par_cat[c][bras]
            part = r"%.2f\%%" % (100 * r["part_elaguee"])
            if bras == "m3kg-details":
                part = r"\textbf{%s}" % part
            cellules.append("%s & %s" % (milliers(r["entites"]), part))
        t.append("%s & %s \\\\" % (LIBELLE[bras], " & ".join(cellules)))
    t += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    os.makedirs(os.path.dirname(TEX), exist_ok=True)
    io.open(TEX, "w", encoding="utf-8").write("\n".join(t) + "\n")

    facteurs = []
    for c in cats:
        a = par_cat[c]["keys"]["part_elaguee"]
        b = par_cat[c]["m3kg-details"]["part_elaguee"]
        facteurs.append((c, b / a if a else 0.0, a, b))
    bas = min(facteurs, key=lambda x: x[1])
    haut = max(facteurs, key=lambda x: x[1])
    ref = par_cat[cats[0]]
    macros = [
        ("nbCatAblation", "%d" % len(cats)),
        ("facteurAblationMin", "%.1f" % bas[1]),
        ("facteurAblationMax", "%.1f" % haut[1]),
        ("catAblationMax", joli(haut[0])),
        ("ablationAvant", r"%.2f" % (100 * haut[2])),
        ("ablationApres", r"%.2f" % (100 * haut[3])),
        ("catAblationRef", joli(cats[0])),
        ("entAblationBrut", milliers(ref["keys"]["entites"])),
        ("entAblationNorm", milliers(ref["m3kg-details"]["entites"])),
        ("ratioVocabAblation", "%.0f" % (ref["keys"]["entites"]
                                         / float(ref["m3kg-details"]["entites"]))),
        # La selection des cles seule, pour montrer que le gain n'en vient pas.
        ("ablationCles", r"%.2f" % (100 * ref["keys"]["part_elaguee"])),
        ("ablationToutesCles", r"%.2f" % (100 * ref["raw"]["part_elaguee"])),
        ("itemsAblationRef", milliers(ref["keys"]["items_communs"])),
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

    for c, f, a, b in facteurs:
        print("%-26s %6.2f%% -> %6.2f%%  facteur %.1f  (%s items communs)"
              % (c, 100 * a, 100 * b, f, milliers(par_cat[c]["keys"]["items_communs"])))
    print("\necrit : %s et %d macros" % (TEX, len(macros)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
