#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Part des triplets dont la valeur passe par une table ecrite a la main, contre
ceux que seule la statistique du corpus a produits.

Reponse au point 9 du rapport de relecture : nous revendiquons une
normalisation apprise, mais le papier cite aussi des tables manuelles, deux
listes fermees, des lexiques, des seuils. Il faut dire combien pese chacun.

La classification se fait par RELATION, a partir du pipeline declare dans la
configuration : une relation est 'manuelle' si l'un de ses operateurs lit une
table ecrite a la main qui determine la valeur finale (map, regex_map,
prefix_map, match_lexicon, match_subtype, parse_*_bin, keep_matching,
strip_roles, extract_sizes) ; 'apprise' si elle n'utilise que des operateurs
qui apprennent sur le corpus (canon_by_freq, fold_by_prefix,
fold_partial_names, fold_plural, split_smart en mode evidence, match_learned,
min_support) ; 'brute' sinon (aucune normalisation de valeur : la valeur du
champ est prise telle quelle, apres nettoyage generique).

Les seuils numeriques des operateurs appris (min_count, min_evidence...) ne
font pas d'une relation une relation manuelle : ils reglent la prudence de
l'apprentissage, pas son resultat.

Ecrit paper/tables/operators.tex (table des operateurs) et ajoute les macros
\partApprise, \partManuelle, \partBrute a paper/tables/numbers.tex.
"""
import io
import json
import os
import sys
from collections import Counter, defaultdict

import yaml

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from build_trimodal_kg import make_plan, load_config, _effective_ops  # noqa: E402

OUT = os.path.join(RACINE, "out_final", "reports")   # rapports copies hors archive
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")
REGLES = os.path.join(RACINE, "configs", "rules")


def _termes(o):
    """Taille d'un lexique ecrit a la main : une chaine listee, ou une cle de
    table de correspondance, compte pour un terme. Les cles de commentaire
    (prefixees d'un souligne) n'en sont pas."""
    n = 0
    if isinstance(o, dict):
        for cle, v in o.items():
            if cle.startswith("_"):
                continue
            n += 1 if isinstance(v, str) else _termes(v)
    elif isinstance(o, list):
        n += sum(1 for x in o if isinstance(x, str))
    return n


def taille_lexiques():
    """(nombre de termes, nombre de fichiers de regles)."""
    import glob
    total, fichiers = 0, sorted(glob.glob(os.path.join(REGLES, "*.json")))
    for p in fichiers:
        total += _termes(json.load(io.open(p, encoding="utf-8")))
    return total, len(fichiers)

APPRIS = {"canon_by_freq", "fold_by_prefix", "fold_partial_names", "fold_plural",
          "match_learned", "min_support"}
# Operateurs dont la sortie EST un vocabulaire ferme ecrit a la main : la
# valeur finale ne peut etre qu'une entree de la table.
MANUEL = {"regex_map", "match_lexicon", "match_subtype",
          "parse_pages_bin", "parse_runtime_bin", "parse_numeric_bin",
          "parse_age_bin", "convert_measure", "dimension_volume",
          "keep_matching", "extract_sizes", "boolean_flag"}
# Operateurs de CORRECTION : une petite table posee sur une valeur apprise
# (R -> Red, Genre Fiction -> Fiction). La relation reste apprise ; on compte
# a part le nombre de relations qui en portent une.
CORRECTION = {"map", "prefix_map", "strip_roles", "keep_roles", "person_name",
              "language_base"}
# Sortis du graphe par finalize_outputs.py ; encore presents dans les
# rapports des categories pas encore finalisees.
EXCLUES = {"hasPopularity", "hasRatingLevel"}


def classe_relation(spec, defaults):
    noms = []
    for o in _effective_ops(spec, defaults):
        nom = o if isinstance(o, str) else o.get("op")
        if nom == "split_smart" and isinstance(o, dict) and o.get("mode", "evidence") != "always":
            noms.append("split_smart_evidence")
        else:
            noms.append(nom)
    if any(n in MANUEL for n in noms):
        return "manuelle"
    if any(n in APPRIS or n == "split_smart_evidence" for n in noms):
        return "apprise+corr" if any(n in CORRECTION for n in noms) else "apprise"
    return "brute"


def main():
    cfg = load_config(os.path.join(RACINE, "configs", "categories.yaml"))
    defaults = cfg.get("defaults") or {}
    par_classe = Counter()
    par_classe_rel = defaultdict(set)
    detail = []
    for nom in sorted(os.listdir(OUT)):
        if not nom.endswith(".report.json"):
            continue
        cat = nom[:-len(".report.json")]
        rapport = json.load(io.open(os.path.join(OUT, nom), encoding="utf-8"))
        plan = make_plan(cfg, cat)
        for rel, stats in rapport.get("relations", {}).items():
            n = stats.get("triples", 0) if isinstance(stats, dict) else 0
            if not n or rel not in plan.relations or rel in EXCLUES:
                continue
            c = classe_relation(plan.relations[rel], defaults)
            par_classe[c] += n
            par_classe_rel[c].add(rel)
            detail.append((cat, rel, c, n))
    total = sum(par_classe.values())
    print("triplets classes : %s" % format(total, ","))
    for c in ("apprise", "apprise+corr", "manuelle", "brute"):
        print("  %-9s %14s  %5.1f %%   (%d relations)"
              % (c, format(par_classe[c], ","), 100.0 * par_classe[c] / total,
                 len(par_classe_rel[c])))
    print("\nrelations manuelles les plus volumineuses :")
    agg = Counter()
    for cat, rel, c, n in detail:
        if c == "manuelle":
            agg[rel] += n
    for rel, n in agg.most_common(10):
        print("  %-24s %12s" % (rel, format(n, ",")))

    # macros
    if os.path.exists(CHIFFRES):
        s = io.open(CHIFFRES, encoding="utf-8").read()
        # Tout nom que l'on va redefinir doit etre retire d'abord : un second
        # \newcommand du meme nom est une erreur LaTeX, pas un remplacement.
        a_nous = ("partApprise", "partAppriseCorr", "partManuelle",
                  "partToucheManuel", "partBrute", "nbRelationsApprises",
                  "nbRelationsManuelles", "nbTermesLexiques", "nbFichiersRegles")
        s = "\n".join(l for l in s.splitlines()
                      if not any(r"\newcommand{\%s}" % n in l for n in a_nous))
        pc = lambda v: r"%.1f\%%" % (100.0 * v / total)
        s += "\n" + "\n".join([
            r"\newcommand{\partApprise}{%s}" % pc(par_classe["apprise"] + par_classe["apprise+corr"]),
            r"\newcommand{\partAppriseCorr}{%s}" % pc(par_classe["apprise+corr"]),
            r"\newcommand{\partManuelle}{%s}" % pc(par_classe["manuelle"]),
            # Tout ce qui passe par une ressource ecrite a la main, lexique
            # ferme ou table de correction : la part a annoncer plutot que de
            # laisser croire que la chaine est entierement apprise.
            r"\newcommand{\partToucheManuel}{%s}"
            % pc(par_classe["manuelle"] + par_classe["apprise+corr"]),
            r"\newcommand{\partBrute}{%s}" % pc(par_classe["brute"]),
            r"\newcommand{\nbRelationsApprises}{%d}" % (len(par_classe_rel["apprise"]) + len(par_classe_rel["apprise+corr"])),
            r"\newcommand{\nbRelationsManuelles}{%d}" % len(par_classe_rel["manuelle"]),
            r"\newcommand{\nbTermesLexiques}{%s}"
            % format(taille_lexiques()[0], ",").replace(",", "\\,"),
            r"\newcommand{\nbFichiersRegles}{%d}" % taille_lexiques()[1],
        ]) + "\n"
        io.open(CHIFFRES, "w", encoding="utf-8").write(s)
        print("\nmacros ajoutees a numbers.tex")
    return 0


if __name__ == "__main__":
    sys.exit(main())
