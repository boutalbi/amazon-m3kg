#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""How many item pairs does a graph connect within two hops?

Two items are two hops apart when they share an entity, so this measures what
the graph is for: putting products in touch that no interaction connects. It is
the structural half of the normalisation ablation -- normalising merges forms
that denote the same thing, which can only add connections, and the question is
how many and whether they are worth having.

An entity is a ``relation=value`` pair, not a bare value, so that the colour
black and the style black stay apart.

The exact count is quadratic in the number of items and out of reach at this
scale, so pairs are drawn uniformly at random; the interval reported is a
Wilson interval and is narrow enough at the default sample size to compare the
arms. Two figures are produced per graph, because one of them is degenerate:

  all      every entity counts, including ``hasMainCategory``, which every item
           of a category carries and which therefore connects everything;
  pruned   entities attached to more than --hub of the items are dropped, the
           same rule the hub analysis uses. This is the figure to compare.

    python measure_connectivity.py --kg out_ablation/raw/Video_Games.kg --label raw
    python measure_connectivity.py --category Video_Games --archives archives/zenodo

Writes out_final/connectivity.json, appending one record per graph measured.
"""
import argparse
import collections
import io
import json
import math
import os
import random
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)
SORTIE = os.path.join(RACINE, "out_final", "connectivity.json")


def lire_kg(fh, garder=None, items=None):
    """item-sujet -> ensemble d'entites 'relation=valeur'.

    ``garder`` restreint aux relations de cet ensemble, ``items`` aux items de
    celui-la. Restreindre les items est ce qui rend deux bras comparables :
    sans cela chaque bras est mesure sur la population qu'il decrit, et un bras
    qui ne decrit que des produits bien renseignes part avec un avantage qui
    n'a rien a voir avec la normalisation.
    """
    par_item = collections.defaultdict(set)
    for ligne in fh:
        if ligne.startswith("# taxonomie"):
            break
        if ligne.startswith("#"):
            continue
        p = ligne.rstrip("\n").split("\t")
        if len(p) != 3 or (garder is not None and p[1] not in garder):
            continue
        if items is not None and p[0] not in items:
            continue
        par_item[p[0]].add("%s=%s" % (p[1], p[2]))
    if items is not None:
        # Un item commun mais non decrit par ce bras reste dans la population,
        # avec un profil vide : il ne relie rien, ce qui est le fait a mesurer.
        for i in items:
            par_item.setdefault(i, set())
    return par_item


def relations_de_details(categorie):
    """Les relations publiees dont TOUTES les sources sont des cles de
    ``details``.

    Le graphe publie lit aussi le titre, ``store`` et ``categories``, que les
    bras bruts n'ont pas ; se restreindre a ces relations met les deux cotes
    sur les memes entrees, et ce que l'on mesure alors est bien la
    normalisation des valeurs et rien d'autre.
    """
    from build_trimodal_kg import make_plan, load_config
    cfg = load_config(os.path.join(RACINE, "configs", "categories.yaml"))
    plan = make_plan(cfg, categorie)
    garder = set()
    for rel, spec in plan.relations.items():
        srcs = [s for s in spec.get("sources", []) if isinstance(s, str)]
        if srcs and all(s.startswith("details/") for s in srcs):
            garder.add(rel)
    return garder


def wilson(k, n, z=1.96):
    if not n:
        return 0.0, 0.0
    p = k / float(n)
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    e = z * math.sqrt(p * (1 - p) / n + z * z / (4.0 * n * n)) / d
    return max(0.0, c - e), min(1.0, c + e)


def mesurer(par_item, tirages, hub, alea):
    items = sorted(par_item)
    n = len(items)
    if n < 2:
        return None
    # Frequence de chaque entite, pour la regle d'elagage.
    freq = collections.Counter()
    for ents in par_item.values():
        freq.update(ents)
    seuil = hub * n
    gros = set(e for e, c in freq.items() if c > seuil)
    elague = dict((i, par_item[i] - gros) for i in items)

    touche_tout = sum(1 for _ in range(0))   # lisibilite : compteurs ci-dessous
    n_tout = n_elague = 0
    for _ in range(tirages):
        a = items[alea.randrange(n)]
        b = items[alea.randrange(n)]
        if a == b:
            continue
        touche_tout += 1
        if par_item[a] & par_item[b]:
            n_tout += 1
        if elague[a] & elague[b]:
            n_elague += 1
    bas_t, haut_t = wilson(n_tout, touche_tout)
    bas_e, haut_e = wilson(n_elague, touche_tout)
    return {
        "items": n, "paires_tirees": touche_tout,
        "entites": len(freq),
        "entites_par_item": round(sum(len(v) for v in par_item.values()) / float(n), 2),
        "entites_elaguees": len(gros),
        "part_tout": n_tout / float(touche_tout),
        "ic_tout": [bas_t, haut_t],
        "part_elaguee": n_elague / float(touche_tout),
        "ic_elaguee": [bas_e, haut_e],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--kg", help="fichier .kg a mesurer")
    ap.add_argument("--category", help="categorie publiee, lue dans les archives")
    ap.add_argument("--archives", default=os.path.join(RACINE, "archives", "zenodo"))
    ap.add_argument("--label", default=None, help="nom du bras dans le resultat")
    ap.add_argument("--tirages", type=int, default=2000000)
    ap.add_argument("--hub", type=float, default=0.10,
                    help="une entite portee par plus de cette part des items est elaguee")
    ap.add_argument("--seed", type=int, default=13)
    ap.add_argument("--details-only", action="store_true",
                    help="ne garder que les relations issues de details, pour "
                         "comparer le graphe publie aux bras bruts a entrees egales")
    ap.add_argument("-o", "--sortie", default=SORTIE)
    args = ap.parse_args()

    if args.kg:
        fh = io.open(args.kg, encoding="utf-8")
        nom = args.label or os.path.basename(args.kg)
        cat = os.path.basename(args.kg).rsplit(".", 1)[0]
    elif args.category:
        from archive_reader import set_output_dir, open_file
        set_output_dir(None, archive=args.archives)
        fh = open_file(args.category, ".kg")
        if fh is None:
            sys.exit("%s : .kg introuvable" % args.category)
        nom, cat = args.label or "m3kg", args.category
    else:
        sys.exit("donner --kg ou --category")

    garder = relations_de_details(cat) if args.details_only else None
    if garder is not None:
        print("  restreint a %d relations issues de details seul" % len(garder))
    par_item = lire_kg(fh, garder)
    r = mesurer(par_item, args.tirages, args.hub, random.Random(args.seed))
    if r is None:
        sys.exit("pas assez d'items")
    r.update({"bras": nom, "categorie": cat, "hub": args.hub, "seed": args.seed})

    anciens = []
    if os.path.exists(args.sortie):
        anciens = json.load(io.open(args.sortie, encoding="utf-8"))
    anciens = [x for x in anciens
               if not (x.get("categorie") == cat and x.get("bras") == nom)]
    anciens.append(r)
    with io.open(args.sortie, "w", encoding="utf-8") as f:
        json.dump(anciens, f, ensure_ascii=False, indent=1)

    print("%s / %s : %d items, %d entites (%.2f par item), %d elaguees"
          % (cat, nom, r["items"], r["entites"], r["entites_par_item"],
             r["entites_elaguees"]))
    print("  paires reliees a 2 sauts : %.2f%% [%.2f, %.2f] toutes entites"
          % (100 * r["part_tout"], 100 * r["ic_tout"][0], 100 * r["ic_tout"][1]))
    print("                            %.2f%% [%.2f, %.2f] apres elagage des hubs"
          % (100 * r["part_elaguee"], 100 * r["ic_elaguee"][0], 100 * r["ic_elaguee"][1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
