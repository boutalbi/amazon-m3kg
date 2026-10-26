#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""What share of the graph's values is not written in Latin script?

The normalisation rules are written against Latin-script text: they lowercase,
split on Latin connectors and compare strings after stripping Latin accents. A
value written in another script passes through them untouched, so the share of
such values bounds how much of the graph the rules never actually normalise.

A value counts as non-Latin when it holds at least one letter whose Unicode
name does not begin with LATIN -- digits, punctuation and spacing are common to
every script and say nothing. Each category's .kg is streamed once and a
reservoir of triples is kept (seed 13), so the cost does not grow with the
largest category; distinct values are counted inside that reservoir.

    python measure_scripts.py --archives archives/zenodo
    python measure_scripts.py --archives archives/zenodo --cat Books --cat Toys_and_Games

Writes out_final/scripts.json.
"""
import argparse
import collections
import io
import json
import math
import os
import random
import sys
import time
import unicodedata

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)
from archive_reader import set_output_dir, open_file, available_categories  # noqa: E402

# hasPopularity et hasRatingLevel sont des classes calculees, pas du texte de
# la fiche produit : elles ne peuvent pas etre non latines et gonfleraient le
# denominateur.
CALCULEES = {"hasPopularity", "hasRatingLevel"}
_cache = {}


def script_de(ch):
    """Le script d'une lettre, par le premier mot de son nom Unicode."""
    if ch in _cache:
        return _cache[ch]
    s = None
    if unicodedata.category(ch).startswith("L"):
        try:
            s = unicodedata.name(ch).split(" ")[0]
        except ValueError:
            s = "INCONNU"
    _cache[ch] = s
    return s


def scripts_valeur(v):
    """Les scripts non latins presents dans la valeur."""
    return set(s for s in (script_de(c) for c in v) if s and s != "LATIN")


def mesurer(cat, taille, alea):
    fh = open_file(cat, ".kg")
    if fh is None:
        return None
    reservoir = []
    vus = 0
    for ligne in fh:
        if ligne.startswith("# taxonomie"):
            break
        if ligne.startswith("#"):
            continue
        p = ligne.rstrip("\n").split("\t")
        if len(p) != 3 or p[1] in CALCULEES:
            continue
        vus += 1
        if len(reservoir) < taille:
            reservoir.append((p[1], p[2]))
        else:
            j = alea.randrange(vus)
            if j < taille:
                reservoir[j] = (p[1], p[2])
    if not reservoir:
        return None

    # Occurrences dans l'echantillon, et valeurs distinctes de cet echantillon.
    occ_non_latines = 0
    distinctes = {}
    par_script = collections.Counter()
    par_relation = collections.Counter()
    for rel, val in reservoir:
        if val not in distinctes:
            distinctes[val] = scripts_valeur(val)
        sc = distinctes[val]
        if sc:
            occ_non_latines += 1
            par_relation[rel] += 1
            for s in sc:
                par_script[s] += 1
    dist_non_latines = sum(1 for v in distinctes.values() if v)
    return {"categorie": cat, "triplets_lus": vus, "echantillon": len(reservoir),
            "occurrences_non_latines": occ_non_latines,
            "part_occurrences": occ_non_latines / float(len(reservoir)),
            "valeurs_distinctes": len(distinctes),
            "distinctes_non_latines": dist_non_latines,
            "part_distinctes": dist_non_latines / float(len(distinctes)),
            "scripts": dict(par_script.most_common(8)),
            "relations": dict(par_relation.most_common(5))}


def wilson(k, n, z=1.96):
    """Intervalle de Wilson, l'echantillon etant un tirage sans biais."""
    if not n:
        return 0.0, 0.0
    p = k / float(n)
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    e = z * math.sqrt(p * (1 - p) / n + z * z / (4.0 * n * n)) / d
    return max(0.0, c - e), min(1.0, c + e)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--archives", default=None)
    ap.add_argument("--cat", action="append", default=[])
    ap.add_argument("--taille", type=int, default=200000,
                    help="taille du reservoir par categorie")
    ap.add_argument("--seed", type=int, default=13)
    ap.add_argument("-o", "--sortie", default=os.path.join(RACINE, "out_final",
                                                           "scripts.json"))
    args = ap.parse_args()
    if args.archives:
        set_output_dir(None, archive=args.archives)

    cats = args.cat or sorted(available_categories())
    alea = random.Random(args.seed)
    lignes = []
    print("%-34s %10s %9s %9s %9s" % ("categorie", "triplets", "occ.n-l",
                                      "dist.n-l", "secondes"))
    for cat in cats:
        t0 = time.time()
        r = mesurer(cat, args.taille, alea)
        if r is None:
            print("%-34s %10s" % (cat, "(pas de .kg)"))
            continue
        r["secondes"] = round(time.time() - t0, 1)
        lignes.append(r)
        print("%-34s %10d %8.3f%% %8.3f%% %9.1f"
              % (cat, r["triplets_lus"], 100 * r["part_occurrences"],
                 100 * r["part_distinctes"], r["secondes"]), flush=True)

    if not lignes:
        sys.exit("aucune categorie lue")

    occ = sum(r["occurrences_non_latines"] for r in lignes)
    ech = sum(r["echantillon"] for r in lignes)
    bas, haut = wilson(occ, ech)
    # Chaque categorie pese autant dans le tirage, quelle que soit sa taille :
    # la part du graphe publie demande de reponderer par le nombre de triplets.
    total_tri = sum(r["triplets_lus"] for r in lignes)
    ponderee = (sum(r["part_occurrences"] * r["triplets_lus"] for r in lignes)
                / float(total_tri)) if total_tri else 0.0
    tous = collections.Counter()
    for r in lignes:
        tous.update(r["scripts"])
    pire = max(lignes, key=lambda r: r["part_occurrences"])
    resume = {"categories": len(lignes), "echantillon_total": ech,
              "triplets_lus": total_tri,
              "part_occurrences": occ / float(ech),
              "part_ponderee": ponderee,
              "wilson": [bas, haut],
              "scripts": dict(tous.most_common(10)),
              "categorie_max": pire["categorie"],
              "part_max": pire["part_occurrences"]}
    with io.open(args.sortie, "w", encoding="utf-8") as fh:
        json.dump({"resume": resume, "categories": lignes}, fh,
                  ensure_ascii=False, indent=1)
    print("\nensemble : %.3f%% des occurrences (IC95 %.3f-%.3f), %d echantillons"
          % (100 * resume["part_occurrences"], 100 * bas, 100 * haut, ech))
    print("ponderee : %.3f%% sur %d triplets lus" % (100 * ponderee, total_tri))
    print("maximum  : %s a %.3f%%" % (pire["categorie"], 100 * pire["part_occurrences"]))
    print("scripts  : %s" % ", ".join("%s %d" % kv for kv in tous.most_common(6)))
    print("ecrit    : %s" % args.sortie)
    return 0


if __name__ == "__main__":
    sys.exit(main())
