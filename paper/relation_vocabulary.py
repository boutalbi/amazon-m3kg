#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vocabulaire des relations : le schema du graphe, genere depuis les sorties.

Reponse au point 10 du rapport : 'aucune liste de relations par categorie, on
annonce 11 relations sur Books et 39 sur Electronics, on ne les voit jamais'.

Produit trois choses :

  paper/tables/vocabulary.tex
      table compacte pour l'article : pour chaque relation, les categories qui
      la portent (nombre), le total de triplets, la provenance (cles de la
      fiche) et l'alignement schema.org quand il existe. Trop long pour tenir
      dans les 12 pages en entier ; le papier en montre la tete, le document
      supplementaire le tout.

  paper/supplement/full_vocabulary.md
      la liste exhaustive par categorie, avec provenance et compte, pour le
      supplement Zenodo.

  paper/tables/numbers.tex (ajout)
      \nbRelationsDistinctes, \nbRelationsGlobales

La provenance vient de configs/categories.yaml (les 'sources' de chaque
relation) ; les comptes viennent des .report.json. L'alignement schema.org
est une table ecrite a la main, ci-dessous : elle ne couvre que les relations
dont le sens correspond a une propriete schema.org sans ambiguite.
"""
import io
import csv
import os
import sys
from collections import Counter, defaultdict

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from build_trimodal_kg import make_plan, load_config  # noqa: E402

OUT = os.path.join(RACINE, "out_final", "reports")
TEX = os.path.join(RACINE, "paper", "tables", "vocabulary.tex")
SUPP = os.path.join(RACINE, "paper", "supplement", "full_vocabulary.md")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")

# Les comptes ne viennent plus des .report.json. Ceux-ci donnaient, pour 51
# couples (categorie, relation), un distinct_normalized superieur au nombre de
# valeurs reellement ecrites dans le .kg -- jusqu'a +35 % sur Books/hasAuthor,
# 1 768 101 annonces contre 1 312 433 presents -- parce qu'ils comptent les
# variantes avant la fusion finale. Ils sous-comptaient aussi 313 triplets
# d'All_Beauty et ignoraient deux de ses relations. La source de verite est
# donc le releve fait en relisant les .kg publies.
MESURES = os.path.join(RACINE, "audit_valeurs", "mesures.csv")

# Les signaux d'evaluation n'ont rien a faire dans le graphe : la section 3 de
# l'article l'affirme. Le .kg d'All_Beauty en porte pourtant. Ce generateur les
# signale plutot que de les masquer en silence.
SIGNAUX = ("hasPopularity", "hasRatingLevel")

# Alignement schema.org, ecrit a la main et volontairement partiel : seules
# les correspondances sans ambiguite. hasCategory n'est pas 'category' de
# schema.org (qui est du texte libre) ; hasPopularity n'existe pas ici.
SCHEMA_ORG = {
    "hasBrand": "schema:brand", "hasManufacturer": "schema:manufacturer",
    "hasColor": "schema:color", "hasMaterial": "schema:material",
    "hasSize": "schema:size", "hasPattern": "schema:pattern",
    "hasCountryOfOrigin": "schema:countryOfOrigin",
    "hasAuthor": "schema:author", "hasPublisher": "schema:publisher",
    "hasLanguage": "schema:inLanguage", "hasFormat": "schema:bookFormat",
    "hasEdition": "schema:bookEdition", "hasPublicationYear": "schema:datePublished",
    "hasActor": "schema:actor", "hasDirector": "schema:director",
    "hasProducer": "schema:producer", "hasWriter": "schema:author",
    "hasGenre": "schema:genre", "hasStudio": "schema:productionCompany",
    "hasArtist": "schema:byArtist", "hasRecordLabel": "schema:recordLabel",
    "hasTargetAudience": "schema:audience", "hasAgeRange": "schema:suggestedAge",
    "hasWeightCategory": "schema:weight", "hasProductType": "schema:additionalType",
    "hasMediaFormat": "schema:encodingFormat", "hasReleaseType": "schema:albumReleaseType",
    "hasScreenSize": "schema:size", "hasModel": "schema:model",
}


def comptes_mesures():
    """{categorie: {relation: (triplets, valeurs distinctes)}} relevé dans les .kg.

    Produit par audit_valeurs.py, qui relit chaque .kg publie avec la meme
    convention de commentaire que les exportateurs -- une ligne est un
    commentaire si elle commence par un diese SUIVI D'UNE ESPACE, de sorte
    qu'un titre de produit commencant par un diese reste une donnee.
    """
    if not os.path.exists(MESURES):
        raise SystemExit(
            "introuvable : %s\nLancer d'abord audit_valeurs.py : les comptes de "
            "ce tableau en viennent, et non des .report.json, qui surestiment "
            "51 couples." % MESURES)
    par_cat = {}
    with io.open(MESURES, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh, delimiter=";"):
            n = int(r["triplets"])
            if not n:
                continue
            par_cat.setdefault(r["categorie"], {})[r["relation"]] = (n, int(r["distincts"]))
    return par_cat


def main():
    cfg = load_config(os.path.join(RACINE, "configs", "categories.yaml"))
    mesure = comptes_mesures()
    par_rel_cats = defaultdict(list)      # rel -> [(cat, triples)]
    provenance = {}                        # rel -> sources (premiere vue)
    par_cat = {}
    fuites = []                            # (cat, rel, triplets) : signaux dans le graphe
    for nom in sorted(os.listdir(OUT)):
        if not nom.endswith(".report.json"):
            continue
        cat = nom[:-len(".report.json")]
        if cat not in mesure:
            print("ATTENTION : %s absente du releve, categorie ignoree" % cat)
            continue
        plan = make_plan(cfg, cat)
        lignes = []
        for rel, (n, distinct) in sorted(mesure[cat].items(), key=lambda kv: -kv[1][0]):
            spec = plan.relations.get(rel, {})
            srcs = spec.get("sources") or []
            if rel in SIGNAUX:
                fuites.append((cat, rel, n))
            par_rel_cats[rel].append((cat, n))
            provenance.setdefault(rel, srcs)
            lignes.append((rel, n, srcs, distinct))
        par_cat[cat] = lignes

    if fuites:
        print("")
        print("ATTENTION : des signaux d'evaluation sont presents dans le graphe,")
        print("alors que la section 3 affirme qu'ils en sont exclus :")
        for cat, rel, n in fuites:
            print("  %-28s %-16s %d triplets" % (cat, rel, n))
        print("Ils sont listes ci-dessous comme le reste : le supplement decrit")
        print("la version publiee, defauts compris. A corriger en v1.2.")
        print("")

    rels = sorted(par_rel_cats, key=lambda r: (-len(par_rel_cats[r]), -sum(n for _c, n in par_rel_cats[r])))
    globales = [r for r in rels if len(par_rel_cats[r]) == len(par_cat)]
    print("%d relations distinctes sur %d categories ; %d presentes partout"
          % (len(rels), len(par_cat), len(globales)))

    # --- table article : les relations presentes dans >= 3 categories -------
    t = []
    a = t.append
    a(r"% GENERE PAR paper/relation_vocabulary.py -- NE PAS EDITER A LA MAIN")
    a(r"\begin{table}[t]")
    a(r"\centering")
    a(r"\caption{Relation vocabulary: relations carried by at least three "
      r"categories, with the number of categories, the total number of triples, "
      r"the metadata keys they are read from, and the schema.org property they "
      r"align with when one exists unambiguously. The full vocabulary per "
      r"category (\nbRelationsDistinctes{} relations) is in the supplementary "
      r"material.}")
    a(r"\label{tab:vocabulaire}")
    a(r"\setlength{\tabcolsep}{3pt}")
    a(r"\scriptsize")
    a(r"\begin{tabular}{lrrp{4.6cm}l}")
    a(r"\toprule")
    a(r"Relation & Cat. & Triples & Source keys & schema.org \\")
    a(r"\midrule")
    for r in rels:
        cats = par_rel_cats[r]
        if len(cats) < 3:
            continue
        total = sum(n for _c, n in cats)
        srcs = ", ".join(s.replace("details/", "").replace("_", r"\_") for s in provenance[r][:3])
        if len(provenance[r]) > 3:
            srcs += r", \ldots"
        a(r"\texttt{%s} & %d & %s & %s & %s \\" % (
            r.replace("_", r"\_"), len(cats), "{:,}".format(total).replace(",", r"\,"),
            srcs, SCHEMA_ORG.get(r, "---").replace("_", r"\_")))
    a(r"\bottomrule")
    a(r"\end{tabular}")
    a(r"\end{table}")
    os.makedirs(os.path.dirname(TEX), exist_ok=True)
    io.open(TEX, "w", encoding="utf-8").write("\n".join(t) + "\n")

    # --- supplement : tout, par categorie ----------------------------------
    os.makedirs(os.path.dirname(SUPP), exist_ok=True)
    m = []
    m.append("# Amazon-M3KG -- relation vocabulary per category\n")
    m.append("Generated by `paper/relation_vocabulary.py`. Triple and distinct-value "
             "counts are read back from the released `.kg` files themselves, not from "
             "the build reports: for 51 (category, relation) pairs the reports' "
             "`distinct_normalized` counts variants before the final merge and so "
             "overstates what the graph holds. For each relation: number of triples, "
             "number of distinct values, metadata keys it is read from, schema.org "
             "alignment when unambiguous.\n")
    for cat, lignes in par_cat.items():
        m.append("\n## %s (%d relations)\n" % (cat, len(lignes)))
        m.append("| relation | triples | distinct values | source keys | schema.org |")
        m.append("|---|---:|---:|---|---|")
        for rel, n, srcs, distinct in lignes:
            m.append("| `%s` | %s | %s | %s | %s |" % (
                rel, "{:,}".format(n), "{:,}".format(distinct) if distinct else "",
                ", ".join(s.replace("details/", "") for s in srcs), SCHEMA_ORG.get(rel, "")))
    io.open(SUPP, "w", encoding="utf-8").write("\n".join(m) + "\n")

    # --- macros -------------------------------------------------------------
    if os.path.exists(CHIFFRES):
        s = io.open(CHIFFRES, encoding="utf-8").read()
        s = "\n".join(l for l in s.splitlines() if "nbRelationsDistinctes" not in l
                      and "nbRelationsGlobales" not in l)
        s += "\n\\newcommand{\\nbRelationsDistinctes}{%d}\n\\newcommand{\\nbRelationsGlobales}{%d}\n" % (
            len(rels), len(globales))
        io.open(CHIFFRES, "w", encoding="utf-8").write(s)
    print("ecrit : %s, %s" % (TEX, SUPP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
