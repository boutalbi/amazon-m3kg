#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Depouille la feuille d'annotation : accord entre annotateurs et precision
par operateur, avec intervalle de confiance.

Reponse au point 2 du rapport. Deux chiffres, et les deux sont necessaires :

  - le kappa de Cohen mesure l'accord entre les deux annotateurs *au-dela du
    hasard*. Sans lui, une precision annoncee ne vaut rien : deux annotateurs
    qui ne s'entendent pas mesurent leur propre desaccord, pas la chaine.
    Il est calcule sur les lignes que les deux ont jugees, verdicts bruts,
    avant tout arbitrage -- arbitrer d'abord gonflerait l'accord.
  - la precision par operateur, avec un intervalle de Wilson a 95 %. Wilson
    plutot que l'intervalle normal parce que les proportions attendues sont
    proches de 1 : l'approximation normale y sort des bornes au-dessus de 1,
    ce qui se voit et discredite le tableau.

Les lignes « incertain » sont comptees a part et jamais versees dans un camp :
les mettre en correct flatte la chaine, en incorrect la punit, et les deux
sont des decisions que l'annotateur a precisement refuse de prendre. Elles
entrent dans un taux d'indecision publie a cote de la precision.

La precision n'est jamais totalisee sur les strata : les lignes des operateurs
appris et celles des operateurs deterministes ne posent pas la meme question
(cf. sample_annotation.py), et une moyenne des deux ne voudrait rien dire.

    python score_annotation.py                      lit annotation/
    python score_annotation.py --feuille chemin.csv

Ecrit paper/tables/annotation.tex et les macros dans paper/tables/numbers.tex.
"""
import argparse
import collections
import csv
import io
import json
import math
import os
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(RACINE, "paper", "tables", "annotation.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")

CORRECT = ("correct", "c", "1", "oui", "o", "y", "yes")
INCORRECT = ("incorrect", "i", "0", "non", "n", "no")
INCERTAIN = ("incertain", "?", "u", "unsure")

# Intitules anglais pour le tableau, dans l'ordre de lecture : les operateurs
# appris d'abord, puisque c'est la leur decision qui est montree telle quelle.
LIBELLE = collections.OrderedDict([
    ("canon", r"Variant clustering \textit{(learned)}"),
    ("weaksplit", r"Multi-value splitting \textit{(learned)}"),
    ("plural", r"Plural folding \textit{(learned)}"),
    ("lexiques", "Title lexicons"),
    ("mesures", "Quantity classes"),
    ("personnes", "Person names"),
    ("roles", "Role stripping"),
    ("tables", "Hand-written tables"),
    ("subsomption", "Subsumption"),
])


def verdict(x):
    x = (x or "").strip().lower()
    if x in CORRECT:
        return 1
    if x in INCORRECT:
        return 0
    if x in INCERTAIN:
        return None
    return "vide" if not x else "?" + x


def wilson(k, n, z=1.96):
    """Intervalle de Wilson a 95 % pour k succes sur n."""
    if n == 0:
        return 0.0, 0.0, 0.0
    p = k / float(n)
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    demi = z * math.sqrt(p * (1 - p) / n + z * z / (4.0 * n * n)) / d
    return p, max(0.0, centre - demi), min(1.0, centre + demi)


def kappa(paires):
    """Kappa de Cohen sur une liste de (verdict_A, verdict_B) en {0,1}."""
    n = len(paires)
    if n == 0:
        return None
    accord = sum(1 for a, b in paires if a == b) / float(n)
    pa = sum(a for a, _b in paires) / float(n)
    pb = sum(b for _a, b in paires) / float(n)
    hasard = pa * pb + (1 - pa) * (1 - pb)
    if hasard >= 1.0:
        return None                 # un seul verdict partout : kappa indefini
    return (accord - hasard) / (1 - hasard)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--feuille", default=os.path.join(
        RACINE, "annotation", "annotation_sheet.csv"))
    ap.add_argument("--manifeste", default=os.path.join(
        RACINE, "annotation", "annotation_manifest.json"))
    args = ap.parse_args()
    if not os.path.exists(args.feuille):
        sys.exit("feuille introuvable : %s\nTirez-la d'abord avec"
                 " sample_annotation.py." % args.feuille)

    lignes = list(csv.DictReader(io.open(args.feuille, encoding="utf-8-sig"),
                                 delimiter=";"))
    if not lignes:
        sys.exit("feuille vide : %s" % args.feuille)

    par_strate = collections.defaultdict(list)
    anomalies = collections.Counter()
    for l in lignes:
        a, b = verdict(l.get("verdict_A")), verdict(l.get("verdict_B"))
        for v in (a, b):
            if isinstance(v, str):
                anomalies[v] += 1
        par_strate[l["strate"]].append((a, b))

    vides = anomalies.get("vide", 0)
    inconnus = dict((k, v) for k, v in anomalies.items() if k != "vide")
    total_verdicts = 2 * len(lignes)
    print("%d lignes, %d verdicts attendus, %d encore vides"
          % (len(lignes), total_verdicts, vides))
    if inconnus:
        print("verdicts non reconnus (corrigez la feuille) : %s" % inconnus)
    if vides == total_verdicts:
        sys.exit("\nAucun verdict saisi : rien a depouiller. La feuille attend"
                 " les deux annotateurs.")

    # --- kappa, sur les lignes jugees des deux cotes, verdicts bruts --------
    paires = [(a, b) for lst in par_strate.values() for a, b in lst
              if a in (0, 1) and b in (0, 1)]
    k = kappa(paires)
    print("\nkappa de Cohen : %s  (%d lignes jugees par les deux)"
          % ("indefini" if k is None else "%.3f" % k, len(paires)))

    # --- precision par strate ----------------------------------------------
    # Une ligne compte comme correcte si les deux annotateurs la disent
    # correcte ; un desaccord est a arbitrer et ne compte dans aucun camp,
    # comme les incertains. La colonne « pending » le publie.
    print("\n%-13s %5s %5s %7s %17s %8s" % ("strate", "n", "ok", "prec.",
                                            "IC 95 % Wilson", "en att."))
    res = {}
    for s in LIBELLE:
        lst = par_strate.get(s) or []
        if not lst:
            continue
        tranches = [(a, b) for a, b in lst if a in (0, 1) and b in (0, 1)]
        decides = [(a, b) for a, b in tranches if a == b]
        n = len(decides)
        ok = sum(1 for a, _b in decides if a == 1)
        attente = len(lst) - n
        if n == 0:
            res[s] = None
            print("%-13s %5d %5s %7s %17s %8d" % (s, len(lst), "-", "-", "-",
                                                  attente))
            continue
        p, bas, haut = wilson(ok, n)
        res[s] = (n, ok, p, bas, haut, attente)
        print("%-13s %5d %5d %7.3f   [%.3f, %.3f] %8d"
              % (s, n, ok, p, bas, haut, attente))

    if not any(res.values()):
        sys.exit("\nAucune ligne tranchee par les deux annotateurs : pas de"
                 " precision a publier.")

    # --- tableau ------------------------------------------------------------
    manifeste = {}
    if os.path.exists(args.manifeste):
        manifeste = json.load(io.open(args.manifeste, encoding="utf-8"))
    pops = (manifeste.get("strates") or {})
    t = [r"% GENERE PAR score_annotation.py -- NE PAS EDITER A LA MAIN",
         r"\begin{table}[tb]", r"\centering",
         r"\caption{Human evaluation of the normalisation, one row per "
         r"operator. \textbf{Pop.} is how many decisions that operator made "
         r"over the \nbCatAnnot{} released categories, \textbf{n} the "
         r"stratified sample two annotators judged independently "
         r"(seed \grainAnnot{}). The learned operators are judged on their own "
         r"decision --- the surface form they folded and the form they kept "
         r"--- and the deterministic ones on the triple they produced against "
         r"the product title, which are different questions, so the rows are "
         r"not pooled. Precision counts only the lines both annotators "
         r"decided alike; disagreements and \textit{unsure} lines are left "
         r"out of both camps and reported as \textbf{Pend.} for "
         r"adjudication. Intervals are Wilson 95\%. Cohen's "
         r"$\kappa=\kappaAnnot{}$ over the \nbJugeesAnnot{} doubly judged "
         r"lines, computed on raw verdicts before any adjudication.}",
         r"\label{tab:annotation}", r"\footnotesize",
         r"\begin{tabular}{lrrrcr}", r"\toprule",
         r"Operator & Pop. & n & Prec. & 95\% CI & Pend. \\", r"\midrule"]
    for s, libelle in LIBELLE.items():
        if s not in res:
            continue
        pop = (pops.get(s) or {}).get("population")
        pop = "{:,}".format(pop).replace(",", r"\,") if pop else "---"
        if res[s] is None:
            t.append("%s & %s & --- & --- & --- & --- \\\\" % (libelle, pop))
            continue
        n, ok, p, bas, haut, attente = res[s]
        t.append("%s & %s & %d & %.3f & [%.3f, %.3f] & %d \\\\"
                 % (libelle, pop, n, p, bas, haut, attente))
    t += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    os.makedirs(os.path.dirname(TEX), exist_ok=True)
    io.open(TEX, "w", encoding="utf-8").write("\n".join(t) + "\n")

    # --- macros -------------------------------------------------------------
    macros = [("nbLignesAnnot", "%d" % len(lignes)),
              ("nbStratesAnnot", "%d" % len([s for s in res if res[s]])),
              ("grainAnnot", "%s" % manifeste.get("graine", "13")),
              ("nbCatAnnot", "%s" % manifeste.get("categories", "33")),
              ("nbJugeesAnnot", "%d" % len(paires)),
              ("kappaAnnot", "indefini" if k is None else "%.3f" % k)]
    decidees = [(s, v) for s, v in res.items() if v]
    if decidees:
        pire = min(decidees, key=lambda x: x[1][2])
        mieux = max(decidees, key=lambda x: x[1][2])
        macros += [("precAnnotMin", "%.3f" % pire[1][2]),
                   ("opAnnotMin", pire[0]),
                   ("precAnnotMax", "%.3f" % mieux[1][2]),
                   ("opAnnotMax", mieux[0])]

    noms = set("\\" + n for n, _ in macros)
    gardees = []
    if os.path.exists(CHIFFRES):
        for l in io.open(CHIFFRES, encoding="utf-8").read().split("\n"):
            if l.strip() and not (l.startswith(r"\newcommand")
                                  and l.split("{")[1].split("}")[0] in noms):
                gardees.append(l)
    gardees += [r"\newcommand{%s}{%s}" % ("\\" + n, v) for n, v in macros]
    io.open(CHIFFRES, "w", encoding="utf-8").write("\n".join(gardees) + "\n")
    print("\necrit : %s et %d macros" % (TEX, len(macros)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
