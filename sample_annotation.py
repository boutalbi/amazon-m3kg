#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Tirage stratifie de la feuille d'annotation humaine, un stratum par
operateur de normalisation.

Reponse au point 2 du rapport de relecture, qui demande une evaluation humaine
*par operateur* et non une precision globale : une precision d'ensemble ne dit
pas lequel des operateurs se trompe, et c'est le seul chiffre qui permette de
corriger la chaine plutot que de la decrire.

Deux sortes de lignes, parce que deux sortes d'operateurs :

  - les operateurs *appris* publient leur table dans <CAT>.valuemap.json, et la
    decision a juger est la table elle-meme : telle forme de surface a ete
    fondue dans telle autre. L'annotateur voit la forme brute et la forme
    retenue, et dit si la fusion est juste. C'est le jugement le plus direct
    qui existe : on lui montre exactement ce que l'operateur a decide.
  - les operateurs *deterministes* (lexiques de titre, classes de mesure, noms
    de personnes, roles, tables ecrites a la main, subsomption) n'ont pas de
    table publiee : leur decision ne se lit que dans le triplet produit.
    L'annotateur voit le titre du produit et le triplet, et dit si le triplet
    est vrai de ce produit.

Les deux questions ne sont pas la meme et le tableau final ne doit pas les
additionner sans le dire ; la colonne « question » la porte sur chaque ligne,
et score_annotation.py rend une precision par stratum, jamais un total.

Le tirage est reproductible : graine fixee, categories et cles parcourues dans
l'ordre trie, echantillonnage par reservoir avec un generateur par stratum. La
meme commande rend la meme feuille, ce qui est la condition pour que
l'annotation soit refaite par un tiers.

    python sample_annotation.py                     60 lignes par stratum
    python sample_annotation.py --n 110             pour un IC de Wilson plus serre
    python sample_annotation.py --strates canon,mesures

Ecrit dans annotation/ -- versionne, et non dans out_final/ qui est ignore
par git : la feuille remplie est un travail humain qu'aucun script ne peut
refaire, elle doit etre dans l'historique.
    annotation_sheet.csv        la feuille, verdicts a remplir
    annotation_manifest.json    population et echantillon par stratum, graine
La consigne d'annotation est dans annotation/LISEZ_MOI.md, ecrite une fois et
versionnee avec la feuille.
"""
import argparse
import collections
import csv
import datetime
import io
import json
import os
import random
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)

# Les operateurs appris, tels que les suffixes de valuemap.json les nomment.
# La cle nue est la canonicalisation par frequence ; les suffixes marquent les
# operateurs qui ont leur propre table.
MAPPINGS = {
    "(canon)": ("canon", "Ces deux ecritures designent-elles la meme chose ?"),
    "weaksplit": ("weaksplit",
                  "Ce champ contenait-il bien plusieurs valeurs distinctes,"
                  " et le decoupage est-il correct ?"),
    "plural": ("plural", "Ce singulier et ce pluriel designent-ils la meme"
                         " chose ?"),
}

# Les operateurs deterministes, par la famille a laquelle ils appartiennent.
FAMILLES = {
    "match_lexicon": "lexiques", "match_subtype": "lexiques",
    "match_learned": "lexiques",
    "parse_numeric_bin": "mesures", "parse_age_bin": "mesures",
    "parse_pages_bin": "mesures", "parse_runtime_bin": "mesures",
    "convert_measure": "mesures", "extract_sizes": "mesures",
    "normalize_dimensions": "mesures", "dimension_volume": "mesures",
    "person_name": "personnes", "fold_partial_names": "personnes",
    "strip_roles": "roles", "keep_roles": "roles",
    "map": "tables", "regex_map": "tables", "prefix_map": "tables",
}

# Une relation peut declarer plusieurs operateurs jugeables. Elle est rangee
# dans le plus specifique, du plus specifique au plus general, pour qu'un
# stratum ne soit pas noye par des relations qui appartiennent ailleurs. La
# colonne « pipeline » garde la liste complete, donc rien n'est cache.
PRECEDENCE = ["subsomption", "personnes", "lexiques", "mesures", "roles",
              "tables"]

QUESTIONS = {
    "lexiques": "Ce type/attribut est-il bien celui du produit, d'apres son"
                " titre ?",
    "mesures": "Cette classe de quantite est-elle la bonne pour ce produit ?",
    "personnes": "Ce nom de personne est-il correctement forme et bien celui"
                 " du produit ?",
    "roles": "Le role a-t-il ete correctement retire du nom ?",
    "tables": "Cette valeur normalisee est-elle juste pour ce produit ?",
    "subsomption": "Ce contributeur est-il DEJA donne par une relation plus"
                   " precise du meme produit ? (oui = triplet redondant)",
}

# Derivees d'agregats calcules sur toutes les reviews, sorties du .kg vers
# <CAT>.signal : elles ne sont pas dans le graphe publie, donc pas a juger.
SIGNAL = {"hasPopularity", "hasRatingLevel"}

COLONNES = ["id", "strate", "operateur", "question", "categorie", "relation",
            "pipeline", "produit", "contexte", "propose",
            "verdict_A", "verdict_B", "note"]


def plans(cfg, categories):
    """{categorie: {relation: spec}} resolu par la configuration elle-meme.

    Passe par make_plan plutot que de relire le YAML : l'heritage (_generic),
    les relations globales et les desactivations explicites y sont deja
    appliques, et recopier cette logique ici la ferait divergir au premier
    changement de configuration.
    """
    from build_trimodal_kg import make_plan
    out = {}
    for cat in categories:
        try:
            out[cat] = (make_plan(cfg, cat).relations or {})
        except Exception as e:                      # categorie non configuree
            print("  plan indisponible pour %s : %s" % (cat, e))
    return out


def famille_des_relations(par_cat):
    """{(categorie, relation): (famille, pipeline)} pour les operateurs
    deterministes."""
    out = {}
    for cat, relations in sorted(par_cat.items()):
        for rel, spec in sorted(relations.items()):
            spec = spec or {}
            if rel in SIGNAL:
                continue
            ops = [o if isinstance(o, str) else (o or {}).get("op")
                   for o in (spec.get("ops") or [])]
            trouvees = set(FAMILLES[o] for o in ops if o in FAMILLES)
            if spec.get("subsumed_by"):
                trouvees.add("subsomption")
            if not trouvees:
                continue
            for f in PRECEDENCE:
                if f in trouvees:
                    out[(cat, rel)] = (f, " > ".join(o for o in ops if o))
                    break
    return out


class Reservoir(object):
    """Echantillonnage par reservoir : une passe, memoire bornee, et chaque
    element de la population a la meme probabilite d'etre tire."""

    def __init__(self, n, graine):
        self.n = n
        self.rng = random.Random(graine)
        self.vus = 0
        self.items = []

    def offre(self, item):
        self.vus += 1
        if len(self.items) < self.n:
            self.items.append(item)
        else:
            j = self.rng.randrange(self.vus)
            if j < self.n:
                self.items[j] = item


def titre_et_asin(sujet):
    """« Titre ##ASIN » -> (titre, ASIN). Le sujet du .kg porte les deux."""
    if "##" in sujet:
        titre, asin = sujet.rsplit("##", 1)
        return titre.strip(), asin.strip()
    return sujet, ""


def tire_mappings(ouvrir, categories, n, graine, strates):
    """Les lignes des operateurs appris, lues dans les tables publiees."""
    res = dict((s, Reservoir(n, graine + i))
               for i, (s, _q) in enumerate(sorted(MAPPINGS.values()))
               if s in strates)
    for cat in categories:
        try:
            tables = json.load(ouvrir(cat, ".valuemap.json"))
        except Exception as e:
            print("  valuemap indisponible pour %s : %s" % (cat, e))
            continue
        for cle in sorted(tables):
            rel = cle.split("::")[0]
            suffixe = cle.split("::")[1] if "::" in cle else "(canon)"
            if rel in SIGNAL or suffixe not in MAPPINGS:
                continue
            strate, question = MAPPINGS[suffixe]
            if strate not in res:
                continue
            table = tables[cle] or {}
            for brut in sorted(table):
                retenu = table[brut]
                if isinstance(retenu, list):
                    retenu = " | ".join(retenu)
                if str(retenu) == str(brut):
                    continue              # rien n'a ete decide, rien a juger
                res[strate].offre({
                    "strate": strate, "operateur": suffixe,
                    "question": question, "categorie": cat, "relation": rel,
                    "pipeline": suffixe, "produit": "",
                    "contexte": brut, "propose": retenu})
    return res


def tire_triplets(ouvrir, categories, familles, n, graine, strates):
    """Les lignes des operateurs deterministes, lues dans les .kg publies.

    Une seule passe par categorie alimente tous les strata a la fois : les .kg
    font des centaines de mega-octets et une passe par stratum couterait neuf
    fois le meme dechiffrage.
    """
    voulus = [s for s in PRECEDENCE if s in strates]
    res = dict((s, Reservoir(n, graine + 100 + i))
               for i, s in enumerate(voulus))
    if not res:
        return res
    for cat in categories:
        rel_strate = dict((r, v) for (c, r), v in familles.items()
                          if c == cat and v[0] in res)
        if not rel_strate:
            continue
        try:
            fh = ouvrir(cat, ".kg")
        except Exception as e:
            print("  .kg indisponible pour %s : %s" % (cat, e))
            continue
        for ligne in fh:
            if ligne.startswith("#"):
                continue
            parts = ligne.rstrip("\n").split("\t")
            if len(parts) != 3:
                continue
            sujet, rel, objet = parts
            trouve = rel_strate.get(rel)
            if not trouve:
                continue
            strate, pipeline = trouve
            titre, asin = titre_et_asin(sujet)
            res[strate].offre({
                "strate": strate, "operateur": pipeline.split(" > ")[0],
                "question": QUESTIONS[strate], "categorie": cat,
                "relation": rel, "pipeline": pipeline, "produit": asin,
                "contexte": titre, "propose": objet})
    return res


def contexte_subsomption(ouvrir, lignes, par_cat_relations):
    """Complete les lignes de subsomption avec les valeurs que les relations
    plus precises donnent deja au meme produit.

    Sans cela la question est injugeable : savoir si un contributeur est
    redondant demande de voir ce que le produit declare par ailleurs. Une
    passe de plus, et seulement sur les categories qui ont tire de telles
    lignes.
    """
    cibles = collections.defaultdict(dict)
    for i, l in enumerate(lignes):
        if l["strate"] == "subsomption" and l["produit"]:
            cibles[l["categorie"]].setdefault(l["produit"], []).append(i)
    for cat, par_asin in sorted(cibles.items()):
        # Les relations qui subsument, telles que la configuration les declare
        # pour les relations effectivement tirees dans cette categorie.
        relations = par_cat_relations.get(cat) or {}
        tirees = set(lignes[i]["relation"]
                     for ind in par_asin.values() for i in ind)
        precises = set()
        for rel in tirees:
            precises.update((relations.get(rel) or {}).get("subsumed_by") or [])
        if not precises:
            continue
        vus = collections.defaultdict(list)
        try:
            fh = ouvrir(cat, ".kg")
        except Exception:
            continue
        for ligne in fh:
            if ligne.startswith("#"):
                continue
            parts = ligne.rstrip("\n").split("\t")
            if len(parts) != 3:
                continue
            sujet, rel, objet = parts
            if rel not in precises:
                continue
            _t, asin = titre_et_asin(sujet)
            if asin in par_asin:
                vus[asin].append("%s=%s" % (rel, objet))
        for asin, indices in par_asin.items():
            deja = "; ".join(sorted(vus.get(asin, []))) or "(rien de plus precis)"
            for i in indices:
                lignes[i]["contexte"] = "%s || deja declare : %s" % (
                    lignes[i]["contexte"], deja)


CFG = None


def main():
    global CFG
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--archives", default=os.path.join(RACINE, "archives",
                                                       "zenodo"))
    ap.add_argument("--config", default=os.path.join(RACINE, "configs",
                                                     "categories.yaml"))
    ap.add_argument("--n", type=int, default=60,
                    help="lignes par stratum (defaut 60)")
    ap.add_argument("--seed", type=int, default=13,
                    help="graine du tirage (defaut 13, celle des"
                         " echantillonnages de l'article)")
    ap.add_argument("--strates", default="",
                    help="liste separee par des virgules ; defaut : toutes")
    ap.add_argument("--out", default=os.path.join(RACINE, "annotation"))
    args = ap.parse_args()

    toutes = [s for s, _q in sorted(MAPPINGS.values())] + PRECEDENCE
    strates = set(x.strip() for x in args.strates.split(",") if x.strip()) \
        or set(toutes)
    inconnues = strates - set(toutes)
    if inconnues:
        sys.exit("strate inconnue : %s (connues : %s)"
                 % (", ".join(sorted(inconnues)), ", ".join(toutes)))

    from archive_reader import set_output_dir, open_file, available_categories
    from build_trimodal_kg import load_config
    set_output_dir(None, archive=args.archives)
    CFG = load_config(args.config)
    categories = sorted(available_categories())
    if not categories:
        sys.exit("aucune categorie dans %s" % args.archives)
    print("%d categories publiees, %d lignes par stratum, graine %d"
          % (len(categories), args.n, args.seed))

    par_cat = plans(CFG, categories)
    familles = famille_des_relations(par_cat)
    print("%d paires (categorie, relation) rattachees a un operateur"
          % len(familles))

    print("tirage des operateurs appris (tables publiees)...")
    res = tire_mappings(open_file, categories, args.n, args.seed, strates)
    print("tirage des operateurs deterministes (.kg publies)...")
    res.update(tire_triplets(open_file, categories, familles, args.n,
                             args.seed, strates))

    lignes = []
    for strate in toutes:
        r = res.get(strate)
        if not r:
            continue
        for item in r.items:
            lignes.append(item)
    if "subsomption" in res and res["subsomption"].items:
        print("contexte des lignes de subsomption...")
        contexte_subsomption(open_file, lignes, par_cat)

    for i, l in enumerate(lignes, 1):
        l["id"] = "%04d" % i
        l["verdict_A"] = ""
        l["verdict_B"] = ""
        l["note"] = ""

    os.makedirs(args.out, exist_ok=True)
    feuille = os.path.join(args.out, "annotation_sheet.csv")
    with io.open(feuille, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLONNES, delimiter=";")
        w.writeheader()
        for l in lignes:
            w.writerow(dict((c, l.get(c, "")) for c in COLONNES))

    manifeste = {
        "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "graine": args.seed,
        "lignes_par_strate": args.n,
        "categories": len(categories),
        "strates": dict((s, {"population": res[s].vus,
                             "echantillon": len(res[s].items)})
                        for s in sorted(res)),
        "total": len(lignes),
    }
    with io.open(os.path.join(args.out, "annotation_manifest.json"), "w",
                 encoding="utf-8") as fh:
        fh.write(json.dumps(manifeste, indent=1, ensure_ascii=False) + "\n")

    print()
    print("%-13s %12s %12s" % ("strate", "population", "echantillon"))
    for s in toutes:
        if s in res:
            print("%-13s %12d %12d" % (s, res[s].vus, len(res[s].items)))
    print("%-13s %12s %12d" % ("total", "", len(lignes)))
    print()
    print("ecrit : %s" % feuille)
    vides = [s for s in res if len(res[s].items) < args.n]
    if vides:
        print("strata plus petits que demande (population epuisee) : %s"
              % ", ".join(sorted(vides)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
