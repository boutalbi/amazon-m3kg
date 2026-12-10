# -*- coding: utf-8 -*-
r"""Ce que D7 laisse en place : la mesure, pour que l'article la cite.

D7 retire les marqueurs d'edition de `hasAuthor` dans Books, et seulement la :
le prefixe doit etre une valeur de `hasLanguage` de la categorie, et le motif
est au SINGULIER et sensible a la casse. Trois restes en decoulent, et les
confondre serait une faute :

  (a) SINGULIER, prefixe absent de `hasLanguage` -- le meme artefact, que le
      test de langue ne reconnait pas (« Chinese Edition », « Castilian
      Edition »). C'est la limite vraie de D7, celle que l'article documente.

  (b) PLURIEL « ... Editions » -- hors motif VOLONTAIREMENT, parce que ce sont
      de vrais editeurs (« Insight Editions », « Disney Editions »). Ce n'est
      pas un reste, c'est une exclusion motivee, et la compter avec (a) ferait
      passer des faits exacts pour du bruit non traite.

  (c) les autres relations nommantes et les autres categories, que D7 ne
      touche pas du tout puisqu'il est declare sur le seul couple
      (Books, hasAuthor).

Le script de mesure du 01/12 (`arbitrages/scripts/d7_editions.py`) melange (a)
et (b) : son motif porte `Editions` et `re.I`. Ses 257 valeurs / 876 triplets
ne sont donc PAS le reste de D7. D'ou ce script, qui reprend le motif de
`appliquer_f6.py` -- une seule definition de reference -- et separe les trois.

Lit les .kg de v1.2/zenodo en flux (Books fait 2,35 Go : jamais en memoire).
N'ecrit qu'un petit JSON dans le depot, pour que l'article se regenere depuis
le depot seul, comme audit_valeurs/mesures.csv.

    python mesure_reste_edition.py
    python mesure_reste_edition.py --categories Books Kindle_Store
"""
import argparse
import io
import json
import os
import re
import sys
import time
import zipfile
from collections import Counter, defaultdict

import appliquer_f6 as AF
import corriger_arbitrage as CA

RACINE = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(RACINE, "audit_valeurs", "reste_edition.json")

# Les relations nommantes. R2_NOMMANTES est la liste de record de l'audit ;
# les quatre autres nomment aussi des personnes et peuvent porter le meme
# artefact, donc la mesure les couvre plutot que de supposer qu'elles sont
# propres.
NOMMANTES = tuple(sorted(set(CA.R2_NOMMANTES)
                         | {"hasActor", "hasWriter", "hasDirector",
                            "hasContributor"}))

# Le pluriel, mesure a part. Sensible a la casse comme le motif de D7.
PLURIEL = re.compile(r"^(.+?)\s+Editions$")


def milliers(n):
    return "{:,}".format(n).replace(",", " ")


def par_relation(chemin_zip, cat):
    """{relation: Counter(valeur)} pour les relations nommantes + hasLanguage,
    en flux. Les aretes de taxonomie sont exclues : leur sujet n'est pas un
    produit, et l'audit les tient a part depuis toujours."""
    garde = set(NOMMANTES) | {"hasLanguage"}
    out = defaultdict(Counter)
    with zipfile.ZipFile(chemin_zip) as z:
        dans_taxo = False
        for ligne in AF._flux(z, cat):
            l = ligne.rstrip("\r\n")
            if not l:
                continue
            if l.startswith("#"):
                if l.startswith(AF.TAXO):
                    dans_taxo = True
                continue
            if dans_taxo:
                continue
            p = l.split("\t")
            if len(p) == 3 and p[1] in garde:
                out[p[1]][p[2]] += 1
    return out


def classe(cat, par_rel):
    """Les trois restes, relation par relation."""
    langues = set(par_rel.get("hasLanguage", {}))
    res = {}
    for rel in NOMMANTES:
        compteur = par_rel.get(rel)
        if not compteur:
            continue
        sing_langue = Counter()     # ce que D7 vise
        sing_autre = Counter()      # (a) le reste vrai
        plur = Counter()            # (b) l'exclusion motivee
        for v, n in compteur.items():
            m = AF.D7_EDITION.match(v)
            if m:
                if m.group(1) in langues:
                    sing_langue[v] = n
                else:
                    sing_autre[v] = n
                continue
            if PLURIEL.match(v):
                plur[v] = n
        if not (sing_langue or sing_autre or plur):
            continue
        traite = rel in (AF.D7.get(cat) or ())
        res[rel] = {
            "traite_par_d7": traite,
            "valeurs_relation": len(compteur),
            "triplets_relation": sum(compteur.values()),
            "vise_valeurs": len(sing_langue),
            "vise_triplets": sum(sing_langue.values()),
            "reste_valeurs": len(sing_autre),
            "reste_triplets": sum(sing_autre.values()),
            "reste_tete": [[n, v] for v, n in sing_autre.most_common(12)],
            "pluriel_valeurs": len(plur),
            "pluriel_triplets": sum(plur.values()),
            "pluriel_tete": [[n, v] for v, n in plur.most_common(8)],
        }
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--archives", default=os.path.join(
        "D:", os.sep, "Amazon-M3KG", "v1.2", "zenodo"))
    ap.add_argument("--categories", nargs="+")
    ap.add_argument("--montrer", action="store_true",
                    help="affiche sans ecrire le JSON")
    args = ap.parse_args()

    cats = args.categories
    if not cats:
        cats = sorted(n[:-4] for n in os.listdir(args.archives)
                      if n.endswith(".zip")
                      and n != "head_to_head_subsets.zip")

    tout = {}
    for i, cat in enumerate(cats, 1):
        chemin = os.path.join(args.archives, "%s.zip" % cat)
        t0 = time.time()
        essais = 0
        while True:
            try:
                par_rel = par_relation(chemin, cat)
                break
            except (OSError, zipfile.BadZipFile) as e:
                essais += 1
                if essais >= 3:
                    print("[%2d/%d] %-34s ECHEC %s"
                          % (i, len(cats), cat, type(e).__name__), flush=True)
                    par_rel = None
                    break
                time.sleep(5)
        if par_rel is None:
            tout[cat] = {"_echec": True}
            continue
        r = classe(cat, par_rel)
        tout[cat] = r
        rv = sum(d["reste_valeurs"] for d in r.values())
        rt = sum(d["reste_triplets"] for d in r.values())
        pv = sum(d["pluriel_triplets"] for d in r.values())
        print("[%2d/%d] %-34s reste %4d val. / %6d tri. | pluriel %6d tri."
              "  %4.0f s" % (i, len(cats), cat, rv, rt, pv, time.time() - t0),
              flush=True)

    # Les totaux, dans les trois unites qui comptent.
    def somme(cle, filtre=None):
        n = 0
        for cat, rels in tout.items():
            if rels.get("_echec"):
                continue
            for rel, d in rels.items():
                if filtre and not filtre(cat, rel, d):
                    continue
                n += d[cle]
        return n

    dans_d7 = lambda c, r, d: d["traite_par_d7"]
    hors_d7 = lambda c, r, d: not d["traite_par_d7"]

    tout["_totaux"] = {
        "couple_traite_reste_valeurs": somme("reste_valeurs", dans_d7),
        "couple_traite_reste_triplets": somme("reste_triplets", dans_d7),
        "couple_traite_vise_triplets": somme("vise_triplets", dans_d7),
        "hors_portee_vise_triplets": somme("vise_triplets", hors_d7),
        "hors_portee_reste_triplets": somme("reste_triplets", hors_d7),
        "pluriel_valeurs": somme("pluriel_valeurs"),
        "pluriel_triplets": somme("pluriel_triplets"),
        "categories": len([c for c in tout if not c.startswith("_")]),
    }
    t = tout["_totaux"]
    print("")
    print("(a) RESTE sur le couple traite (Books/hasAuthor) : %s valeurs, "
          "%s triplets" % (milliers(t["couple_traite_reste_valeurs"]),
                           milliers(t["couple_traite_reste_triplets"])))
    print("    pour comparaison, D7 y a retire               : %s triplets"
          % milliers(t["couple_traite_vise_triplets"]))
    print("(b) PLURIEL « ... Editions », exclu volontairement : %s valeurs, "
          "%s triplets" % (milliers(t["pluriel_valeurs"]),
                           milliers(t["pluriel_triplets"])))
    print("(c) HORS PORTEE de D7 (autres couples nommants)   : %s triplets "
          "vises par le test de langue, %s triplets de reste"
          % (milliers(t["hors_portee_vise_triplets"]),
             milliers(t["hors_portee_reste_triplets"])))
    if args.montrer:
        print("\n--montrer : %s n'a pas ete ecrit" % SORTIE)
        return 0
    with io.open(SORTIE, "w", encoding="utf-8") as fh:
        json.dump(tout, fh, ensure_ascii=False, indent=1, sort_keys=True)
    print("\necrit : %s" % SORTIE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
