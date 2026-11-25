#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Hub entities of the four head-to-head graphs: who connects what.

Two graphs of similar size do not connect items alike. An entity attached to
most items links every item to every other and carries nothing a recommender
can use. Measured here: how many items sit on the largest entity, how much of
the item-to-item connectivity the top 1 % of entities account for, and what a
relation's cardinality has to do with it -- a relation with five values cannot
be specific, one with fifteen thousand can.

Also measures what pruning costs each graph: dropping every entity attached to
more than 10 % of the items, the same rule on both sides.

Writes paper/tables/hubs.tex (supplement), paper/figures/degrees.pdf
(supplement) and macros in numbers.tex.
"""
import io
import math
import os
import sys
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RACINE not in sys.path:
    sys.path.insert(0, RACINE)
import chemins  # noqa: E402
EXP = chemins.jeux_exp()
TEX = os.path.join(RACINE, "paper", "tables", "hubs.tex")
FIG = os.path.join(RACINE, "paper", "figures", "degrees.pdf")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")
SEUIL = 0.10

JEUX = [("Amazon-KG-5core-Books", "akg", "Books", "Amazon-KG v2.0"),
        ("M3KG-AKGsubset-Books", "mkg", "Books", "\\resourcename"),
        ("Amazon-KG-5core-Movies_and_TV", "akg", "Movies", "Amazon-KG v2.0"),
        ("M3KG-AKGsubset-Movies_and_TV", "mkg", "Movies", "\\resourcename")]


def lire(chemin):
    with io.open(chemin, encoding="utf-8") as fh:
        next(fh, None)
        for ligne in fh:
            ligne = ligne.rstrip("\n")
            if ligne:
                yield ligne.split("\t")


def mesurer(nom):
    base = os.path.join(EXP, nom, nom)
    items = set(r[1] for r in lire(base + ".link") if len(r) >= 2)
    par_entite = defaultdict(set)
    par_relation = defaultdict(lambda: {"valeurs": set(), "max": 0})
    for r in lire(base + ".kg"):
        if len(r) < 3:
            continue
        tete, rel, queue = r[0], r[1], r[2]
        autre = queue if tete in items else (tete if queue in items else None)
        item = tete if tete in items else (queue if queue in items else None)
        if autre is None or item is None:
            continue
        par_entite[autre].add(item)
        par_relation[rel]["valeurs"].add(autre)

    tailles = sorted((len(v) for v in par_entite.values()), reverse=True)
    paires = [n * (n - 1) / 2.0 for n in tailles]
    total = sum(paires) or 1.0
    top1 = max(1, int(round(0.01 * len(tailles))))
    hubs = set(e for e, v in par_entite.items() if len(v) > SEUIL * len(items))
    triplets = elagues = 0
    for r in lire(base + ".kg"):
        if len(r) < 3:
            continue
        triplets += 1
        if r[0] in hubs or r[2] in hubs:
            elagues += 1
    for rel in par_relation:
        par_relation[rel]["max"] = max(
            (len(par_entite[v]) for v in par_relation[rel]["valeurs"]), default=0)

    return {"nom": nom, "items": len(items), "tailles": tailles,
            "hub_items": tailles[0] if tailles else 0,
            "hub_part": 100.0 * (tailles[0] if tailles else 0) / max(1, len(items)),
            "top1": 100.0 * sum(paires[:top1]) / total,
            "triplets": triplets, "elagues": elagues,
            "part_elaguee": 100.0 * elagues / max(1, triplets),
            "relations": dict((rel, {"valeurs": len(v["valeurs"]), "max": v["max"]})
                              for rel, v in par_relation.items())}


def figure(mesures):
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.4))
    for ax, cat in zip(axes, ("Books", "Movies")):
        for m, (_, prefixe, c, etiquette) in zip(mesures, JEUX):
            if c != cat:
                continue
            t = m["tailles"]
            rangs = range(1, len(t) + 1)
            ax.plot(list(rangs), t, lw=1.4,
                    label=etiquette.replace("\\resourcename", "Amazon-M3KG"))
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(cat.replace("Movies", "Movies & TV"), fontsize=10)
        ax.set_xlabel("entity rank", fontsize=9)
        ax.set_ylabel("items attached", fontsize=9)
        ax.tick_params(labelsize=8)
        ax.grid(alpha=0.3, lw=0.4)
        ax.legend(fontsize=8, frameon=False)
    fig.tight_layout()
    os.makedirs(os.path.dirname(FIG), exist_ok=True)
    fig.savefig(FIG)
    fig.savefig(FIG.replace(".pdf", ".png"), dpi=150)
    plt.close(fig)


def table(mesures):
    t = [r"% GENERE PAR paper/hub_stats.py -- NE PAS EDITER A LA MAIN",
         r"\begin{table}[t]", r"\centering",
         r"\caption{Hub entities of the four head-to-head graphs. \textbf{Largest}"
         r" is the number of items attached to the single most connected entity;"
         r" \textbf{Top 1\,\%} the share of the item-to-item connectivity the"
         r" highest-degree percentile accounts for; \textbf{Pruned} the share of"
         r" triples lost when every entity attached to more than"
         r" \num{10}\,\% of the items is dropped, the same rule on both sides.}",
         r"\label{tab:hubs}", r"\small",
         r"\begin{tabular}{llrrrr}", r"\toprule",
         r"Category & Graph & Items & Largest & Top 1\,\% & Pruned \\", r"\midrule"]
    for m, (_, _prefixe, cat, etiquette) in zip(mesures, JEUX):
        t.append(r"%s & %s & %s & %s (%.1f\%%) & %.1f\%% & %.1f\%% \\"
                 % (cat.replace("Movies", "Movies \\& TV"), etiquette,
                    "{:,}".format(m["items"]).replace(",", "\\,"),
                    "{:,}".format(m["hub_items"]).replace(",", "\\,"),
                    m["hub_part"], m["top1"], m["part_elaguee"]))
    t += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    os.makedirs(os.path.dirname(TEX), exist_ok=True)
    io.open(TEX, "w", encoding="utf-8").write("\n".join(t) + "\n")


def macros(mesures):
    par_cle = {}
    for m, (_, prefixe, cat, _e) in zip(mesures, JEUX):
        par_cle[prefixe + cat] = m
    valeurs = []
    for cle, m in par_cle.items():
        valeurs.append(("hubItems" + cle.capitalize(),
                        "{:,}".format(m["hub_items"]).replace(",", "\\,")))
        valeurs.append(("hubPart" + cle.capitalize(), "%.1f" % m["hub_part"]))
        valeurs.append(("topPct" + cle.capitalize(), "%.1f" % m["top1"]))
        valeurs.append(("elague" + cle.capitalize(), "%.1f" % m["part_elaguee"]))
    # The relation that carries the connectivity on each side, and its cardinality.
    for cle, m in par_cle.items():
        rel, info = max(m["relations"].items(), key=lambda kv: kv[1]["max"])
        valeurs.append(("relHub" + cle.capitalize(), rel.replace("_", "\\_")))
        valeurs.append(("relHubValeurs" + cle.capitalize(),
                        "{:,}".format(info["valeurs"]).replace(",", "\\,")))
    # Le nom lu dans le fichier porte sa contre-oblique : sans elle la
    # comparaison echoue, les definitions s'empilent, et un second \newcommand
    # du meme nom est une erreur LaTeX et non un remplacement.
    noms = set("\\" + n for n, _ in valeurs)
    lignes = [l for l in io.open(CHIFFRES, encoding="utf-8").read().split("\n")
              if l.strip() and not (l.startswith(r"\newcommand")
                                    and l.split("{")[1].split("}")[0] in noms)]
    for nom, val in valeurs:
        lignes.append(r"\newcommand{\%s}{%s}" % (nom, val))
    io.open(CHIFFRES, "w", encoding="utf-8").write("\n".join(lignes) + "\n")
    return len(valeurs)


def main():
    mesures = []
    for nom, _p, _c, _e in JEUX:
        if not os.path.isdir(os.path.join(EXP, nom)):
            sys.exit("%s absent de %s" % (nom, EXP))
        m = mesurer(nom)
        mesures.append(m)
        print("%-32s %6d items | plus gros hub %6d (%5.1f %%) | top 1 %% %5.1f %% | "
              "elagage %5.1f %% des triplets"
              % (nom, m["items"], m["hub_items"], m["hub_part"], m["top1"],
                 m["part_elaguee"]))
    table(mesures)
    figure(mesures)
    n = macros(mesures)
    print("\necrit : %s, %s et %d macros" % (TEX, FIG, n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
