#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Macros et table des interactions exportees (export_recbole.py).

Lit out_final/recbole/<CAT>/<CAT>.recbole.json (les dossiers *_amazonkg sont
ignores) et ecrit :
  paper/tables/interactions.tex     par categorie : avis lus, part portant
                                    sur un produit retenu, .inter, 5-core
                                    (interactions, utilisateurs, produits)
  paper/tables/numbers.tex (ajout) \nbInteractionsTotal, \nbInteractionsCinqCore,
                                    \partAvisRetenusMin, \catAvisRetenusMin,
                                    \nbCatCinqCoreVide, \catsCinqCoreVide

Le point qui compte pour l'article : la part des avis qui portent sur un
produit RETENU -- le filtre tri-modal coute des interactions, et c'est sur
Movies & TV qu'il coute le plus.
"""
import io
import json
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REC = os.path.join(RACINE, "out_final", "reports")   # <CAT>.recbole.json copies hors archive
TEX = os.path.join(RACINE, "paper", "tables", "interactions.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")


def f(x):
    return "{:,}".format(x).replace(",", r"\,")


def main():
    lignes = []
    for d in sorted(f[:-len(".recbole.json")] for f in os.listdir(REC) if f.endswith(".recbole.json")):
        if d.endswith("_amazonkg"):
            continue
        p = os.path.join(REC, d + ".recbole.json")
        if not os.path.exists(p):
            continue
        r = json.load(io.open(p, encoding="utf-8"))
        lignes.append((d, r["reviews_read"], r["interactions_on_retained_products"],
                       r["inter_file"]["rows"], r["interactions"], r["users"], r["items"]))
    if not lignes:
        sys.exit("aucun export recbole")

    t = []
    a = t.append
    a(r"% GENERE PAR paper/interaction_macros.py -- NE PAS EDITER A LA MAIN")
    a(r"\begin{table}[t]")
    a(r"\centering")
    a(r"\caption{Interactions per category: reviews in Amazon Reviews 2023, share "
      r"whose product is a released (tri-modal) product, resulting interaction file "
      r"(one row per user--product pair), and the frozen 5-core used for the "
      r"reference experiments.}")
    a(r"\label{tab:interactions}")
    a(r"\setlength{\tabcolsep}{3pt}")
    a(r"\scriptsize")
    a(r"\begin{tabular}{lrrrrrr}")
    a(r"\toprule")
    a(r"Category & Reviews & On released & \texttt{.inter} & 5-core inter. & Users & Items \\")
    a(r"\midrule")
    for c, lus, ret, rows, k, u, i in lignes:
        nom = c.replace("_and_", " \\& ").replace("_", " ")
        a(r"%s & %s & %.1f\,\%% & %s & %s & %s & %s \\" % (
            nom, f(lus), 100 * ret / max(1, lus), f(rows), f(k) if k else "---", f(u) if u else "---", f(i) if i else "---"))
    a(r"\bottomrule")
    a(r"\end{tabular}")
    a(r"\end{table}")
    io.open(TEX, "w", encoding="utf-8").write("\n".join(t) + "\n")

    pire = min(lignes, key=lambda x: x[2] / max(1, x[1]))
    vides = [c for c, *_r, k, _u, _i in lignes if k == 0]
    tot_inter = sum(x[3] for x in lignes)
    tot_core = sum(x[4] for x in lignes)
    if os.path.exists(CHIFFRES):
        s = io.open(CHIFFRES, encoding="utf-8").read()
        s = "\n".join(l for l in s.splitlines() if "Interactions" not in l and "AvisRetenus" not in l
                      and "CinqCore" not in l)
        s += ("\n\\newcommand{\\nbInteractionsTotal}{%s}\n\\newcommand{\\nbInteractionsCinqCore}{%s}\n"
              "\\newcommand{\\partAvisRetenusMin}{%.0f}\n\\newcommand{\\catAvisRetenusMin}{%s}\n"
              "\\newcommand{\\nbCatCinqCoreVide}{%d}\n\\newcommand{\\catsCinqCoreVide}{%s}\n"
              "\\newcommand{\\nbCatInteractions}{%d}\n"
              % ("{:,}".format(tot_inter).replace(",", "{,}"), "{:,}".format(tot_core).replace(",", "{,}"),
                 100 * pire[2] / max(1, pire[1]), pire[0].replace("_and_", " \\& ").replace("_", " "),
                 len(vides), " and ".join(v.replace("_and_", " \\& ").replace("_", " ") for v in vides),
                 len(lignes)))
        io.open(CHIFFRES, "w", encoding="utf-8").write(s)
    print("%d categories, %s interactions, %s en 5-core ; avis retenus min %.1f %% (%s) ; 5-core vide : %s"
          % (len(lignes), format(tot_inter, ","), format(tot_core, ","), 100 * pire[2] / pire[1], pire[0], vides))
    return 0


if __name__ == "__main__":
    sys.exit(main())
