#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""How many triples survive dropping the entities that describe almost nothing?

A value carried by nearly every item of a category separates no two of them:
it costs a triple and buys no information. The headline triple count should
therefore be read next to the count that remains once those are gone, and this
measures it on the whole release under the same rule the hub analysis uses --
an entity attached to more than a tenth of a category's items is dropped.

An entity is a ``relation=value`` pair, so that a value meaning two things
under two relations is not merged into one hub by accident.

    python measure_pruned.py --archives archives/zenodo
    python measure_pruned.py --archives archives/zenodo --seuil 0.05

Writes out_final/pruned.json.
"""
import argparse
import collections
import io
import json
import os
import sys
import time

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)


def mesurer(cat, seuil, open_file):
    """(triplets, triplets retenus, items, entites, entites elaguees)."""
    freq = collections.Counter()
    items = set()
    fh = open_file(cat, ".kg")
    if fh is None:
        return None
    for ligne in fh:
        if ligne.startswith("# taxonomie"):
            break
        if ligne.startswith("#"):
            continue
        p = ligne.rstrip("\n").split("\t")
        if len(p) != 3:
            continue
        items.add(p[0])
        freq["%s=%s" % (p[1], p[2])] += 1
    if not items:
        return None
    plafond = seuil * len(items)
    gros = set(e for e, c in freq.items() if c > plafond)
    total = sum(freq.values())
    retenus = sum(c for e, c in freq.items() if e not in gros)
    return {"categorie": cat, "triplets": total, "retenus": retenus,
            "part_retenue": retenus / float(total), "items": len(items),
            "entites": len(freq), "entites_elaguees": len(gros)}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--archives", default=os.path.join(RACINE, "archives", "zenodo"))
    ap.add_argument("--seuil", type=float, default=0.10)
    ap.add_argument("--cat", action="append", default=[])
    ap.add_argument("-o", "--sortie", default=os.path.join(RACINE, "out_final",
                                                           "pruned.json"))
    args = ap.parse_args()
    from archive_reader import set_output_dir, open_file, available_categories
    set_output_dir(None, archive=args.archives)

    cats = args.cat or sorted(available_categories())
    lignes = []
    print("%-30s %12s %12s %7s %9s" % ("categorie", "triplets", "retenus",
                                       "part", "secondes"))
    for cat in cats:
        t0 = time.time()
        r = mesurer(cat, args.seuil, open_file)
        if r is None:
            print("%-30s %s" % (cat, "(pas de .kg)"))
            continue
        lignes.append(r)
        print("%-30s %12d %12d %6.1f%% %9.1f"
              % (cat, r["triplets"], r["retenus"], 100 * r["part_retenue"],
                 time.time() - t0), flush=True)
    if not lignes:
        sys.exit("aucune categorie lue")

    tot = sum(l["triplets"] for l in lignes)
    ret = sum(l["retenus"] for l in lignes)
    pire = min(lignes, key=lambda l: l["part_retenue"])
    mieux = max(lignes, key=lambda l: l["part_retenue"])
    resume = {"seuil": args.seuil, "categories": len(lignes),
              "triplets": tot, "retenus": ret, "part_retenue": ret / float(tot),
              "cat_min": pire["categorie"], "part_min": pire["part_retenue"],
              "cat_max": mieux["categorie"], "part_max": mieux["part_retenue"]}
    with io.open(args.sortie, "w", encoding="utf-8") as fh:
        json.dump({"resume": resume, "categories": lignes}, fh,
                  ensure_ascii=False, indent=1)
    print("\nTOTAL %d triplets, %d retenus (%.1f%%) au seuil de %.0f%% des items"
          % (tot, ret, 100 * resume["part_retenue"], 100 * args.seuil))
    print("de %.1f%% sur %s a %.1f%% sur %s"
          % (100 * pire["part_retenue"], pire["categorie"],
             100 * mieux["part_retenue"], mieux["categorie"]))
    print("ecrit : %s" % args.sortie)
    return 0


if __name__ == "__main__":
    sys.exit(main())
