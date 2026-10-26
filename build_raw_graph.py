#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Builds the un-normalised comparison graphs for the normalisation ablation.

The question a resource paper owes an answer to is whether normalising the
seller attributes changes anything downstream. Answering it needs the graph one
gets without normalising, on the same items, so that only the treatment of the
values differs. Two such graphs are produced, because "without normalising" can
mean two different things and conflating them would measure two effects at once:

  raw    every key of the product's ``details`` becomes a relation and every
         value is taken verbatim. This is the graph a group gets by dumping the
         field, boilerplate and quasi-identifiers included.
  keys   only the ``details`` keys our configuration selects for that category,
         values still verbatim. Compared with raw this isolates key selection;
         compared with the released graph it isolates value normalisation.

The released graph is the third arm and needs no building.

Items come from the released ``.link`` of the category, so the three arms carry
exactly the same items under exactly the same subject strings and the RecBole
item ids line up.

    python build_raw_graph.py --category Video_Games \
        -i /path/to/meta_Video_Games.jsonl.gz --arm raw --arm keys \
        --archives archives/zenodo -o out_ablation/

Writes <out>/<arm>/<CAT>.kg and <CAT>.link.
"""
import argparse
import collections
import gzip
import io
import json
import os
import re
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)

ESPACES = re.compile(r"\s+")
# Les deux agregats de notation sont exclus des trois bras : ils sont la cible
# de l'evaluation, pas une description du produit. Les garder serait une fuite,
# dans le bras brut comme dans le graphe publie.
FUITES = {"average_rating", "rating_number"}
MAX_VAL = 200          # une valeur plus longue est de la prose, pas un attribut


def plat(valeur, prefixe=""):
    """Aplatit une valeur de ``details`` en couples (relation, valeur).

    Les dictionnaires imbriques -- Best Sellers Rank en est un -- deviennent
    une relation par sous-cle, ce qui est ce qu'un lecteur naif en ferait.
    """
    if valeur is None:
        return
    if isinstance(valeur, dict):
        for cle, v in valeur.items():
            for p in plat(v, "%s > %s" % (prefixe, cle) if prefixe else str(cle)):
                yield p
    elif isinstance(valeur, (list, tuple)):
        for v in valeur:
            for p in plat(v, prefixe):
                yield p
    else:
        t = ESPACES.sub(" ", str(valeur)).strip()
        if t and len(t) <= MAX_VAL:
            yield prefixe, t


def cles_retenues(categorie):
    """Les cles de ``details`` que la configuration selectionne pour cette
    categorie, heritage compris."""
    from build_trimodal_kg import make_plan, load_config
    cfg = load_config(os.path.join(RACINE, "configs", "categories.yaml"))
    plan = make_plan(cfg, categorie)
    cles = set()
    for spec in plan.relations.values():
        for src in spec.get("sources", []):
            if isinstance(src, str) and src.startswith("details/"):
                cles.add(src.split("/", 1)[1])
    return cles


def items_publies(categorie, archives):
    """subject -> product_id, lu dans le .link publie."""
    from archive_reader import set_output_dir, open_file
    set_output_dir(None, archive=archives)
    fh = open_file(categorie, ".link")
    if fh is None:
        sys.exit("%s : .link introuvable dans %s" % (categorie, archives))
    sujet_de = {}
    premier = True
    for ligne in fh:
        if premier:
            premier = False
            continue
        p = ligne.rstrip("\n").split("\t")
        if len(p) >= 2:
            sujet_de[p[1]] = p[0]
    return sujet_de


def construire(categorie, source, sujet_de, cles, sortie):
    """Ecrit le .kg d'un bras. ``cles`` a None signifie : toutes les cles."""
    os.makedirs(sortie, exist_ok=True)
    chemin = os.path.join(sortie, categorie + ".kg")
    ouvrir = gzip.open if source.endswith(".gz") else io.open
    n_prod = n_trip = 0
    par_relation = collections.Counter()
    vus = set()
    with io.open(chemin, "w", encoding="utf-8") as out:
        out.write("# subject\trelation\tobject\n")
        with ouvrir(source, "rt", encoding="utf-8") as fh:
            for ligne in fh:
                try:
                    d = json.loads(ligne)
                except ValueError:
                    continue
                pid = d.get("parent_asin")
                sujet = sujet_de.get(pid)
                if sujet is None or pid in vus:
                    continue
                vus.add(pid)
                n_prod += 1
                for rel, val in plat(d.get("details") or {}):
                    racine = rel.split(" > ")[0]
                    if racine in FUITES:
                        continue
                    if cles is not None and racine not in cles:
                        continue
                    out.write("%s\t%s\t%s\n"
                              % (sujet, rel.replace("\t", " "), val.replace("\t", " ")))
                    par_relation[rel] += 1
                    n_trip += 1
    return {"categorie": categorie, "produits": n_prod, "triplets": n_trip,
            "relations": len(par_relation),
            "triplets_par_produit": round(n_trip / float(n_prod), 2) if n_prod else 0.0,
            "plus_grosses_relations": dict(par_relation.most_common(10))}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--category", required=True)
    ap.add_argument("-i", "--input", required=True, help="meta_<CAT>.jsonl(.gz)")
    ap.add_argument("--arm", action="append", default=[], choices=["raw", "keys"],
                    help="repetable ; par defaut les deux")
    ap.add_argument("--archives", default=os.path.join(RACINE, "archives", "zenodo"))
    ap.add_argument("-o", "--out", default=os.path.join(RACINE, "out_ablation"))
    args = ap.parse_args()
    bras = args.arm or ["raw", "keys"]

    sujet_de = items_publies(args.category, args.archives)
    print("%s : %d items publies" % (args.category, len(sujet_de)), flush=True)
    retenues = cles_retenues(args.category)
    print("  cles details selectionnees par la configuration : %d" % len(retenues),
          flush=True)

    resume = []
    for bras_nom in bras:
        dossier = os.path.join(args.out, bras_nom)
        r = construire(args.category, args.input, sujet_de,
                       None if bras_nom == "raw" else retenues, dossier)
        r["bras"] = bras_nom
        resume.append(r)
        # Le .link est commun aux trois bras : meme items, memes sujets.
        lien = os.path.join(dossier, args.category + ".link")
        with io.open(lien, "w", encoding="utf-8") as fh:
            fh.write("# subject\tproduct_id\tn_homonyms\tproduct_name\n")
            for pid, sujet in sorted(sujet_de.items()):
                nom = sujet.rsplit(" ##", 1)[0]
                fh.write("%s\t%s\t1\t%s\n" % (sujet, pid, nom))
        print("  %-5s : %d produits, %d triplets sous %d relations (%.2f/produit)"
              % (bras_nom, r["produits"], r["triplets"], r["relations"],
                 r["triplets_par_produit"]), flush=True)

    chemin = os.path.join(args.out, "%s.summary.json" % args.category)
    with io.open(chemin, "w", encoding="utf-8") as fh:
        json.dump(resume, fh, ensure_ascii=False, indent=1)
    print("resume : %s" % chemin)
    return 0


if __name__ == "__main__":
    sys.exit(main())
