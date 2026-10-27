#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Regenerates every table and macro of the paper, in order.

Every script of the chain writes into tables/numbers.tex. Each removes its own definitions
before appending them again, so the order does not change the result -- except
for generate_tables.py, which rewrites the file wholesale while keeping the
lines it does not own, and so must run first. Running them by hand in the wrong
order has bitten us twice: a second \newcommand of the same name is a LaTeX
error, not a replacement, and the duplicate is easy to miss in a 200-line file.

This script runs them in the right order and then checks the invariant that
matters: no macro defined twice.

    python regenerate.py            # tout
    python regenerate.py --liste    # dit seulement ce qui serait lance
"""
import argparse
import collections
import io
import os
import re
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
CHIFFRES = os.path.join(ICI, "tables", "numbers.tex")

# generate_tables.py d'abord : il reecrit le fichier. Les autres se contentent
# de retirer puis reajouter leurs propres lignes.
CHAINE = [
    ("generate_tables.py", "statistiques par categorie, et le tableau court"),
    ("learned_share.py", "part apprise contre part manuelle, taille des lexiques"),
    ("interaction_macros.py", "interactions et splits figes"),
    ("head_to_head_stats.py", "statistiques des deux graphes du face-a-face"),
    ("relation_vocabulary.py", "vocabulaire des relations"),
    ("v2_effect.py", "effet des ajouts de normalisation par categorie"),
    ("generate_head_to_head.py", "face-a-face Amazon-KG et tests apparies"),
    ("hub_stats.py", "entites concentrees et distribution des degres"),
    ("full_category_macros.py", "ablation d'initialisation sur categorie entiere"),
    ("cross_domain_macros.py", "banc cross-domain sans entrainement"),
    ("provenance_macros.py", "dates de construction et version de la chaine"),
    ("script_macros.py", "part de valeurs non latines"),
    ("ablation_macros.py", "ablation de normalisation : connectivite a 2 sauts"),
    ("bipartite_macros.py", "forme du graphe : aretes entite-entite"),
    ("audit_macros.py", "score d'audit recalcule sur les relations publiees"),
    ("pruned_macros.py", "part informative des triplets apres elagage"),
    ("coldstart_macros.py", "cold-start item sur les trois modalites"),
    ("downstream_macros.py", "ablation en aval et modeles recents sur Video Games"),
]


def doublons():
    if not os.path.exists(CHIFFRES):
        return []
    noms = re.findall(r"\\newcommand\{(\\[A-Za-z]+)\}",
                      io.open(CHIFFRES, encoding="utf-8").read())
    return [n for n, c in collections.Counter(noms).items() if c > 1]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--liste", action="store_true")
    ap.add_argument("--python", default=sys.executable)
    args = ap.parse_args()

    if args.liste:
        for i, (script, quoi) in enumerate(CHAINE, 1):
            print("%d. %-28s %s" % (i, script, quoi))
        return 0

    echecs = []
    for script, quoi in CHAINE:
        chemin = os.path.join(ICI, script)
        if not os.path.exists(chemin):
            print("absent, ignore : %s" % script)
            continue
        r = subprocess.run([args.python, chemin], cwd=ICI,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        sortie = r.stdout.decode("utf-8", "replace").strip().split("\n")
        etat = "ok" if r.returncode == 0 else "ECHEC %d" % r.returncode
        print("%-28s %-9s %s" % (script, etat, sortie[-1][:70] if sortie else ""))
        if r.returncode != 0:
            echecs.append(script)
            for l in sortie[-6:]:
                print("    %s" % l[:100])

    d = doublons()
    n = len(re.findall(r"\\newcommand",
                       io.open(CHIFFRES, encoding="utf-8").read()))
    print("\n%d macros dans tables/numbers.tex" % n)
    if d:
        print("MACROS DEFINIES DEUX FOIS (erreur LaTeX) : %s" % ", ".join(sorted(d)))
    else:
        print("aucune macro en double")
    if echecs:
        print("scripts en echec : %s" % ", ".join(echecs))
    return 1 if (d or echecs) else 0


if __name__ == "__main__":
    sys.exit(main())
