#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Recomputes the audit score on the relations the resource actually releases.

The audit was run on a graph that still carried the two evaluation signals,
``hasRatingLevel`` and ``hasPopularity``. The released graph excludes them, as
Section 3 says it does, but the score reported per category was computed with
them in -- and they are perfect by construction, a handful of classes assigned
to every product, so they score 100 and, the score being a mean weighted by
triples, they pull every category score upward. This script reads the audit
logs, which list triples and score per relation, and recomputes three figures:

  publie     weighted mean over the relations the released graph contains
  avec_signaux  the figure the paper currently reports
  non_pondere   unweighted mean over those same released relations, which is
                what a reader comparing relation scores would compute

No audit is re-run: the per-relation scores are unchanged, only what is
averaged over changes.

    python recompute_audit_scores.py

Writes out_final/audit_scores.json.
"""
import io
import json
import os
import re
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
LOGS = [os.path.join(RACINE, "logs_v2"), os.path.join(RACINE, "logs_final")]
SORTIE = os.path.join(RACINE, "out_final", "audit_scores.json")
# Les relations que la ressource ne publie pas : ce sont les signaux
# d'evaluation, distribues a part dans .signal.
SIGNAUX = {"hasRatingLevel", "hasPopularity"}
# Constante par categorie, donc parfaite par construction elle aussi, mais bien
# presente dans le graphe publie : on la mesure a part plutot que de l'ecarter.
CONSTANTE = {"hasMainCategory"}

LIGNE = re.compile(r"^\s{2}(has\w+)\s+([\d,]+)\s+[\d,]+\s+\d+%\s+(\d+)\s")
GLOBAL = re.compile(r"score global (\d+)/100")


def journal(categorie):
    for dossier in LOGS:
        p = os.path.join(dossier, categorie + ".audit.txt")
        if os.path.exists(p):
            return p
    return None


def lire(chemin):
    """(score annonce, [(relation, triplets, score)])."""
    txt = io.open(chemin, encoding="utf-8", errors="replace").read()
    m = GLOBAL.search(txt)
    rels, vus = [], set()
    for ligne in txt.split("\n"):
        g = LIGNE.match(ligne)
        if not g:
            continue
        nom = g.group(1)
        if nom in vus:            # le journal reprend chaque relation en detail
            continue
        vus.add(nom)
        rels.append((nom, int(g.group(2).replace(",", "")), int(g.group(3))))
    return (int(m.group(1)) if m else None), rels


def moyennes(rels):
    def pondere(sous):
        poids = sum(t for _n, t, _s in sous)
        return (sum(s * t for _n, t, s in sous) / float(poids)) if poids else None
    publiees = [r for r in rels if r[0] not in SIGNAUX]
    sans_constante = [r for r in publiees if r[0] not in CONSTANTE]
    np = ([s for _n, _t, s in publiees])
    return {
        "avec_signaux": pondere(rels),
        "publie": pondere(publiees),
        "publie_sans_constante": pondere(sans_constante),
        "non_pondere": (sum(np) / float(len(np))) if np else None,
        "relations": len(rels), "relations_publiees": len(publiees),
        "poids_signaux": (sum(t for n, t, _s in rels if n in SIGNAUX)
                          / float(sum(t for _n, t, _s in rels))) if rels else 0.0,
    }


def main():
    cats = set()
    for d in LOGS:
        if os.path.isdir(d):
            cats.update(f[:-len(".audit.txt")] for f in os.listdir(d)
                        if f.endswith(".audit.txt"))
    lignes = []
    print("%-30s %7s %7s %7s %7s %7s" % ("categorie", "annonce", "recalc",
                                         "publie", "n.pond", "poids"))
    for cat in sorted(cats):
        p = journal(cat)
        annonce, rels = lire(p)
        if not rels:
            continue
        m = moyennes(rels)
        m.update({"categorie": cat, "annonce": annonce,
                  "journal": os.path.basename(os.path.dirname(p))})
        lignes.append(m)
        print("%-30s %7s %7.1f %7.1f %7.1f %6.1f%%"
              % (cat, annonce, m["avec_signaux"], m["publie"], m["non_pondere"],
                 100 * m["poids_signaux"]))
    if not lignes:
        sys.exit("aucun journal d'audit lisible")

    ecarts = [l["avec_signaux"] - l["publie"] for l in lignes
              if l["avec_signaux"] is not None and l["publie"] is not None]
    pire = max(lignes, key=lambda l: l["avec_signaux"] - l["publie"])
    resume = {
        "categories": len(lignes),
        "moyenne_annoncee": sum(l["avec_signaux"] for l in lignes) / float(len(lignes)),
        "moyenne_publiee": sum(l["publie"] for l in lignes) / float(len(lignes)),
        "moyenne_non_ponderee": sum(l["non_pondere"] for l in lignes) / float(len(lignes)),
        "ecart_max": max(ecarts), "ecart_moyen": sum(ecarts) / float(len(ecarts)),
        "categorie_ecart_max": pire["categorie"],
        "poids_signaux_moyen": sum(l["poids_signaux"] for l in lignes) / float(len(lignes)),
    }
    with io.open(SORTIE, "w", encoding="utf-8") as fh:
        json.dump({"resume": resume, "categories": lignes}, fh,
                  ensure_ascii=False, indent=1)
    print("\nscore moyen annonce %.1f | sur les relations publiees %.1f "
          "| non pondere %.1f"
          % (resume["moyenne_annoncee"], resume["moyenne_publiee"],
             resume["moyenne_non_ponderee"]))
    print("ecart moyen %.1f point, maximum %.1f sur %s ; les signaux pesaient "
          "%.1f%% de la moyenne"
          % (resume["ecart_moyen"], resume["ecart_max"],
             resume["categorie_ecart_max"], 100 * resume["poids_signaux_moyen"]))
    print("ecrit : %s" % SORTIE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
