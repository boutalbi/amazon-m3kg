#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Macros de provenance : quand et avec quelle version chaque categorie a ete
construite, lues dans les .report.json des archives publiees.

Le depot amont sert une branche mouvante et ne publie pas de somme de controle
par fichier, de sorte que les entrees ne peuvent pas etre epinglees ; ce qui
peut l'etre, ce sont les sorties, et c'est ce que ces macros datent.

    python provenance_macros.py --archives ../archives/zenodo
"""
import argparse
import io
import json
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")
MOIS = ["January", "February", "March", "April", "May", "June", "July",
        "August", "September", "October", "November", "December"]


def joli(iso):
    """2026-09-10 13:48:19 -> 10 September 2026"""
    a, m, j = iso.split(" ")[0].split("-")
    return "%d %s %s" % (int(j), MOIS[int(m) - 1], a)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--archives", default=os.path.join(RACINE, "archives", "zenodo"))
    args = ap.parse_args()
    from archive_reader import set_output_dir, open_file, available_categories
    set_output_dir(None, archive=args.archives)

    dates, versions = [], set()
    for cat in sorted(available_categories()):
        fh = open_file(cat, ".report.json")
        if fh is None:
            print("pas de .report.json : %s" % cat)
            continue
        d = json.load(fh)
        dates.append(d["generated"])
        versions.add(d["script_version"])
    if not dates:
        sys.exit("aucun .report.json lu dans %s" % args.archives)

    debut, fin = joli(min(dates)), joli(max(dates))
    # Meme mois : "10--16 September 2026" plutot que de repeter le mois.
    d0, d1 = min(dates).split(" ")[0], max(dates).split(" ")[0]
    if d0[:7] == d1[:7]:
        intervalle = "%d--%s" % (int(d0.split("-")[2]), fin)
    else:
        intervalle = "%s to %s" % (debut, fin)

    macros = [("dateBuild", intervalle),
              ("versionPipeline", ", ".join(sorted(versions))),
              ("nbCatDatees", "%d" % len(dates))]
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

    print("%d categories datees, construites %s, pipeline %s"
          % (len(dates), intervalle, ", ".join(sorted(versions))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
