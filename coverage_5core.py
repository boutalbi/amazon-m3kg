#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Quelle part du graphe une experience de recommandation exerce-t-elle.

Le filtre 5-core ne garde que les items assez vus. Sur Industrial & Scientific,
25 846 items survivent sur les 427 380 que le graphe decrit : l'experience
n'exerce que 6 % de la ressource, ce qui rend tout resultat nul difficile a
interpreter -- on ne sait pas si le graphe n'aide pas, ou s'il n'est pas la.

Ce script classe les categories par cette part, lue dans les manifestes
<CAT>.recbole.json publies, et donne en regard le volume d'entrainement qui en
fait le cout.

    python coverage_5core.py --archives /path/to/zips
"""
import argparse
import io
import json
import os
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)
from archive_reader import set_output_dir, open_file, available_categories  # noqa: E402

# Repere mesure : une execution LightGCN sur 305 000 interactions, carte libre.
REF_INTER, REF_H = 304709, 3.0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--archives", required=True)
    ap.add_argument("--out", default=os.path.join(RACINE, "out_final", "coverage_5core.json"))
    args = ap.parse_args()

    set_output_dir(args.archives, archive=args.archives)
    lignes = []
    for cat in available_categories():
        fh = open_file(cat, "recbole/%s.recbole.json" % cat)
        if fh is None:
            continue
        m = json.load(fh)
        publies = m.get("products_release") or 0
        retenus = m.get("items") or 0
        train = (m.get("split") or {}).get("train") or 0
        if not publies or not retenus:
            continue
        lignes.append({
            "categorie": cat,
            "items_publies": publies,
            "items_5core": retenus,
            "part": retenus / float(publies),
            "interactions_train": train,
            "utilisateurs": m.get("users") or 0,
            "densite": m.get("densite") or m.get("density") or 0,
            "triplets_par_item": m.get("kg_triples_per_item") or 0,
            "heures_par_execution": REF_H * train / float(REF_INTER) if train else 0,
        })

    lignes.sort(key=lambda r: -r["part"])
    print("%-30s %10s %10s %7s %12s %8s %7s"
          % ("categorie", "publies", "5-core", "part", "train", "h/exec", "t/item"))
    for r in lignes:
        print("%-30s %10s %10s %6.1f%% %12s %8.1f %7.1f"
              % (r["categorie"], "{:,}".format(r["items_publies"]),
                 "{:,}".format(r["items_5core"]), 100 * r["part"],
                 "{:,}".format(r["interactions_train"]), r["heures_par_execution"],
                 r["triplets_par_item"]))

    os.makedirs(os.path.dirname(args.out), exexist_ok=True) if False else \
        os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with io.open(args.out, "w", encoding="utf-8") as fh:
        json.dump(lignes, fh, ensure_ascii=False, indent=1)
    print("\nrepere : %s interactions -> %.1f h mesurees, carte libre"
          % ("{:,}".format(REF_INTER), REF_H))
    print("ecrit : %s" % args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
