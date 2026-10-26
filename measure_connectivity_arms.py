#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Compares the two-hop connectivity of the ablation arms on one item set.

Four graphs describe the same category and not the same products: the raw
details dump reaches a product as soon as it carries any key, whereas a
relation built from one key reaches only the products carrying it. Measuring
each arm on the products it happens to describe would compare populations as
much as graphs, so the arms are measured here on the intersection -- the
products every arm describes -- and products are drawn from that set alone.

Arms:
  raw          every details key, values verbatim
  keys         the details keys our configuration selects, values verbatim
  m3kg-details the released graph, restricted to its details-derived relations
  m3kg         the released graph entire (title, store and categories included)

The arm to compare with ``keys`` is ``m3kg-details``: same keys, same source,
only the treatment of the values differs.

    python measure_connectivity_arms.py --category Video_Games

Writes out_final/connectivity_arms.json.
"""
import argparse
import collections
import io
import json
import os
import random
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)
from measure_connectivity import (lire_kg, mesurer,                  # noqa: E402
                                  relations_de_details)

SORTIE = os.path.join(RACINE, "out_final", "connectivity_arms.json")
BRAS = ["raw", "keys", "m3kg-details", "m3kg"]


def ouvrir(bras, categorie, ablation, archives):
    """(flux, relations a garder) pour un bras."""
    if bras.startswith("m3kg"):
        from archive_reader import set_output_dir, open_file
        set_output_dir(None, archive=archives)
        fh = open_file(categorie, ".kg")
        if fh is None:
            sys.exit("%s : .kg publie introuvable" % categorie)
        garder = relations_de_details(categorie) if bras == "m3kg-details" else None
        return fh, garder
    chemin = os.path.join(ablation, bras, categorie + ".kg")
    if not os.path.exists(chemin):
        sys.exit("manquant : %s" % chemin)
    return io.open(chemin, encoding="utf-8"), None


def items_decrits(bras, categorie, ablation, archives):
    """Les items qu'un bras decrit, sans garder les entites : premiere passe,
    pour que l'intersection tienne en memoire quelle que soit la categorie."""
    fh, garder = ouvrir(bras, categorie, ablation, archives)
    vus = set()
    for ligne in fh:
        if ligne.startswith("# taxonomie"):
            break
        if ligne.startswith("#"):
            continue
        p = ligne.rstrip("\n").split("\t")
        if len(p) != 3 or (garder is not None and p[1] not in garder):
            continue
        vus.add(p[0])
    return vus


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--category", required=True)
    ap.add_argument("--ablation", default=os.path.join(RACINE, "out_ablation"))
    ap.add_argument("--archives", default=os.path.join(RACINE, "archives", "zenodo"))
    ap.add_argument("--tirages", type=int, default=2000000)
    ap.add_argument("--hub", type=float, default=0.10)
    ap.add_argument("--seed", type=int, default=13)
    ap.add_argument("-o", "--sortie", default=SORTIE)
    args = ap.parse_args()

    commun = None
    tailles = {}
    for bras in BRAS:
        vus = items_decrits(bras, args.category, args.ablation, args.archives)
        tailles[bras] = len(vus)
        commun = vus if commun is None else (commun & vus)
        print("  %-13s decrit %7d items" % (bras, len(vus)), flush=True)
    print("%s : %d items decrits par les %d bras"
          % (args.category, len(commun), len(BRAS)), flush=True)
    if len(commun) < 2:
        sys.exit("intersection vide : rien a comparer")

    resultats = []
    for bras in BRAS:
        fh, garder = ouvrir(bras, args.category, args.ablation, args.archives)
        par_item = lire_kg(fh, garder, commun)
        r = mesurer(par_item, args.tirages, args.hub, random.Random(args.seed))
        r.update({"bras": bras, "categorie": args.category,
                  "items_decrits_par_le_bras": tailles[bras],
                  "items_communs": len(commun), "hub": args.hub})
        resultats.append(r)
        print("  %-13s %7d entites (%5.2f/item) | 2 sauts %6.2f%% toutes, "
              "%6.2f%% [%.2f, %.2f] apres elagage"
              % (bras, r["entites"], r["entites_par_item"],
                 100 * r["part_tout"], 100 * r["part_elaguee"],
                 100 * r["ic_elaguee"][0], 100 * r["ic_elaguee"][1]), flush=True)

    anciens = []
    if os.path.exists(args.sortie):
        anciens = json.load(io.open(args.sortie, encoding="utf-8"))
    anciens = [x for x in anciens if x.get("categorie") != args.category]
    anciens.extend(resultats)
    with io.open(args.sortie, "w", encoding="utf-8") as f:
        json.dump(anciens, f, ensure_ascii=False, indent=1)

    par_bras = dict((r["bras"], r) for r in resultats)
    if "keys" in par_bras and "m3kg-details" in par_bras:
        a = par_bras["keys"]["part_elaguee"]
        b = par_bras["m3kg-details"]["part_elaguee"]
        print("\nnormalisation seule (keys -> m3kg-details) : %.2f%% -> %.2f%%, "
              "facteur %.1f" % (100 * a, 100 * b, b / a if a else float("inf")))
    print("ecrit : %s" % args.sortie)
    return 0


if __name__ == "__main__":
    sys.exit(main())
