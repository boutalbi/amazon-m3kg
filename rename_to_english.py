#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Passe les noms de fichiers du projet en anglais, partout ou ils apparaissent.

Deux operations, dans cet ordre, sur chaque racine passee en argument :
  1. renommage des fichiers et dossiers (table CORRESPONDANCES) ;
  2. reecriture des references dans les fichiers texte (.py, .sh, .md, .tex,
     .yaml, .txt, .bib, .gitignore, .gitattributes) : imports Python, appels
     de scripts dans les lanceurs, \\input LaTeX (forme echappee \\_ comprise),
     noms des sorties ecrites par les scripts.

Les remplacements sont faits du nom le plus long au plus court, avec des
bornes de mot, pour que `analyser_utilisateurs_partages.py` soit traite avant
le jeton `utilisateurs_partages`. Les mots seuls qui sont aussi du francais
courant (`rapports`, `chiffres`) ne sont remplaces que dans un contexte de
chemin.

    python renommer_en_anglais.py --essai <racine> [<racine> ...]
    python renommer_en_anglais.py <racine> [<racine> ...]
"""
import argparse
import io
import os
import re
import sys

# --- fichiers et dossiers : ancien nom -> nouveau nom ------------------------
CORRESPONDANCES = [
    # pipeline (racine)
    ("auditer_kg.py", "audit_kg.py"),
    ("finaliser_sorties.py", "finalize_outputs.py"),
    ("exporter_ntriples.py", "export_ntriples.py"),
    ("exporter_recbole.py", "export_recbole.py"),
    ("verifier_images.py", "check_images.py"),
    ("mesurer_liens_morts.py", "measure_dead_links.py"),
    ("recuperer_images.py", "fetch_images.py"),
    ("comparer_attributs.py", "compare_attributes.py"),
    ("analyser_recouvrement.py", "analyze_overlap.py"),
    ("analyser_utilisateurs_partages.py", "analyze_shared_users.py"),
    ("construire_sous_ensemble_amazonkg.py", "build_amazonkg_subset.py"),
    ("archiver_categories.py", "archive_categories.py"),
    ("lecture_archive.py", "archive_reader.py"),
    ("renommer_en_anglais.py", "rename_to_english.py"),
    ("preparer_depot.sh", "prepare_repo.sh"),
    # outils de generation des regles
    ("tools_ajout_bins_v5.py", "tools_add_bins_v5.py"),
    ("tools_ajout_regles_fashion.py", "tools_add_rules_fashion.py"),
    ("tools_ajout_regles_music.py", "tools_add_rules_music.py"),
    ("tools_ajout_regles_sports.py", "tools_add_rules_sports.py"),
    ("tools_ajout_regles_v5.py", "tools_add_rules_v5.py"),
    # lanceurs
    ("lancer_v2_lot.sh", "run_build_batch.sh"),
    ("lancer_v2.sh", "run_build.sh"),
    ("lancer_recbole.sh", "run_recbole_export.sh"),
    ("lancer_discover.sh", "run_discover.sh"),
    ("lancer_final.sh", "run_final.sh"),
    ("lancer_vague2.sh", "run_wave2.sh"),
    ("relancer_deux.sh", "rerun_two.sh"),
    ("telecharger_meta.sh", "download_meta.sh"),
    ("post_vague2.sh", "post_wave2.sh"),
    ("post_vague3.sh", "post_wave3.sh"),
    ("archiver_vague2.sh", "archive_wave2.sh"),
    # generation de l article
    ("generer_tableaux.py", "generate_tables.py"),
    ("part_apprise.py", "learned_share.py"),
    ("vocabulaire_relations.py", "relation_vocabulary.py"),
    ("effet_v2.py", "v2_effect.py"),
    ("macros_interactions.py", "interaction_macros.py"),
    ("figure_recouvrement.py", "overlap_figure.py"),
    ("rendu_origine.py", "original_rendering.py"),
    ("figures_kg.py", "kg_figures.py"),
    ("generer_faceaface.py", "generate_head_to_head.py"),
    ("stats_faceaface.py", "head_to_head_stats.py"),
    ("generer_figures.sh", "generate_figures.sh"),
    ("finaliser.sh", "finalize.sh"),
    ("supplement_vers_readme.py", "supplement_to_readme.py"),
    # tests
    ("test_lexiques.py", "test_lexicons.py"),
    ("test_mesures.py", "test_measures.py"),
    ("test_pluriels.py", "test_plurals.py"),
    # tables LaTeX generees
    ("chiffres.tex", "numbers.tex"),
    ("operateurs.tex", "operators.tex"),
    ("effet_v2.tex", "v2_effect.tex"),
    ("faceaface_stats.tex", "head_to_head_stats.tex"),
    ("faceaface.tex", "head_to_head.tex"),
    ("recouvrement.tex", "overlap.tex"),
    ("utilisateurs_partages.tex", "shared_users.tex"),
    ("titres.tex", "titles.tex"),
    ("vocabulaire.tex", "vocabulary.tex"),
    ("stats_court.tex", "stats_short.tex"),
    # sorties d analyse
    ("recouvrement.json", "overlap.json"),
    ("utilisateurs_partages.json", "shared_users.json"),
    ("utilisateurs_par_categorie.json", "users_per_category.json"),
    ("liens_morts.json", "dead_links.json"),
    ("vocabulaire_complet.md", "full_vocabulary.md"),
    ("resultats_final.md", "final_results.md"),
    ("recouvrement_heatmaps_33.pdf", "overlap_heatmaps_33.pdf"),
    ("recouvrement_heatmaps_33.png", "overlap_heatmaps_33.png"),
    ("recouvrement_heatmaps.pdf", "overlap_heatmaps.pdf"),
    ("recouvrement_heatmaps.png", "overlap_heatmaps.png"),
    # dossiers
    ("rapports_v1", "reports_v1"),
    ("rapports", "reports"),
]

# --- jetons a reecrire dans les textes (en plus des noms complets) ---------
# Les noms sans extension servent aux imports Python, aux \input LaTeX
# (tables/xxx), aux options de ligne de commande (--sortie xxx) et aux noms
# construits par concatenation ("xxx" + ".tex").
JETONS = [
    ("analyser_utilisateurs_partages", "analyze_shared_users"),
    ("analyser_recouvrement", "analyze_overlap"),
    ("mesurer_liens_morts", "measure_dead_links"),
    ("construire_sous_ensemble_amazonkg", "build_amazonkg_subset"),
    ("finaliser_sorties", "finalize_outputs"),
    ("exporter_ntriples", "export_ntriples"),
    ("exporter_recbole", "export_recbole"),
    ("verifier_images", "check_images"),
    ("recuperer_images", "fetch_images"),
    ("comparer_attributs", "compare_attributes"),
    ("archiver_categories", "archive_categories"),
    ("lecture_archive", "archive_reader"),
    ("auditer_kg", "audit_kg"),
    ("generer_tableaux", "generate_tables"),
    ("vocabulaire_relations", "relation_vocabulary"),
    ("vocabulaire_complet", "full_vocabulary"),
    ("macros_interactions", "interaction_macros"),
    ("figure_recouvrement", "overlap_figure"),
    ("recouvrement_heatmaps", "overlap_heatmaps"),
    ("rendu_origine", "original_rendering"),
    ("figures_kg", "kg_figures"),
    ("generer_faceaface", "generate_head_to_head"),
    ("stats_faceaface", "head_to_head_stats"),
    ("part_apprise", "learned_share"),
    ("effet_v2", "v2_effect"),
    ("utilisateurs_partages", "shared_users"),
    ("utilisateurs_par_categorie", "users_per_category"),
    ("liens_morts", "dead_links"),
    ("resultats_final", "final_results"),
    ("stats_court", "stats_short"),
    ("test_lexiques", "test_lexicons"),
    ("test_mesures", "test_measures"),
    ("test_pluriels", "test_plurals"),
    ("echecs.tsv", "failures.tsv"),
    # formes 'tables/xxx' et 'xxx.tex' pour les tables dont le nom seul est
    # un mot courant
    ("tables/faceaface_stats", "tables/head_to_head_stats"),
    ("tables/faceaface", "tables/head_to_head"),
    ("faceaface_stats.tex", "head_to_head_stats.tex"),
    ("faceaface.tex", "head_to_head.tex"),
    ("tables/chiffres", "tables/numbers"),
    ("chiffres.tex", "numbers.tex"),
    ("tables/operateurs", "tables/operators"),
    ("operateurs.tex", "operators.tex"),
    ("tables/recouvrement", "tables/overlap"),
    ("recouvrement.tex", "overlap.tex"),
    ("recouvrement.json", "overlap.json"),
    ("tables/titres", "tables/titles"),
    ("titres.tex", "titles.tex"),
    ("tables/vocabulaire", "tables/vocabulary"),
    ("vocabulaire.tex", "vocabulary.tex"),
]
# 'rapports' seulement en contexte de chemin : "rapports", 'rapports', /rapports, rapports/
MOTIFS_CHEMIN = [
    (re.compile(r"(?<=[\"'/])rapports(?![A-Za-z0-9_])"), "reports"),
    (re.compile(r"(?<![A-Za-z0-9_])rapports(?=[/\"'\\])"), "reports"),
    (re.compile(r"(?<![A-Za-z0-9_])rapports_v1(?![A-Za-z0-9_])"), "reports_v1"),
]

EXTENSIONS_TEXTE = {".py", ".sh", ".md", ".tex", ".yaml", ".yml", ".txt", ".bib", ".cfg", ".toml"}
NOMS_TEXTE = {".gitignore", ".gitattributes"}
EXCLUS = {".git", "__pycache__", "archives", "data", "out_final", "out_discover", "out_amazonkg",
          "logs_final", "logs_v2", "reports_v1", "rapports_v1", "fixtures", "figures", "paper_jet",
          ".venv", "venv", "node_modules", "datasets", "results", "saved", "log"}


def motifs_texte():
    """Liste ordonnee (plus long d abord) de (regex, remplacement)."""
    paires = {}
    for a, b in CORRESPONDANCES + JETONS:
        if a in ("rapports", "rapports_v1"):
            continue
        paires[a] = b
        # forme LaTeX : soulignes echappes
        if "_" in a:
            paires[a.replace("_", "\\_")] = b.replace("_", "\\_")
    ordre = sorted(paires, key=len, reverse=True)
    return [(re.compile(r"(?<![A-Za-z0-9_])" + re.escape(a) + r"(?![A-Za-z0-9_])"), paires[a])
            for a in ordre]


def reecrire(chemin, motifs, essai):
    try:
        brut = io.open(chemin, encoding="utf-8", newline="").read()
    except UnicodeDecodeError:
        return 0
    texte = brut
    for rx, rep in motifs:
        texte = rx.sub(lambda m, rep=rep: rep, texte)
    for rx, rep in MOTIFS_CHEMIN:
        texte = rx.sub(rep, texte)
    if texte == brut:
        return 0
    n = sum(1 for a, b in zip(brut.splitlines(), texte.splitlines()) if a != b)
    if not essai:
        io.open(chemin, "w", encoding="utf-8", newline="").write(texte)
    print("  %s%s : %d ligne(s)" % ("[essai] " if essai else "", chemin, n))
    return n


def renommer(racine, essai):
    """Renomme fichiers puis dossiers (profondeur d abord pour les dossiers)."""
    table = dict(CORRESPONDANCES)
    n = 0
    for dossier, sous, fichiers in os.walk(racine, topdown=False):
        if ".git" in os.path.relpath(dossier, racine).split(os.sep):
            continue
        for f in fichiers:
            # <CAT>.echecs.tsv -> <CAT>.failures.tsv
            nouveau = table.get(f)
            if nouveau is None and f.endswith(".echecs.tsv"):
                nouveau = f[:-len(".echecs.tsv")] + ".failures.tsv"
            if nouveau and nouveau != f:
                src, dst = os.path.join(dossier, f), os.path.join(dossier, nouveau)
                print("  %s%s -> %s" % ("[essai] " if essai else "", src, dst))
                if not essai:
                    os.replace(src, dst)
                n += 1
        for d in sous:
            nouveau = table.get(d)
            if nouveau and nouveau != d and d in ("rapports", "rapports_v1"):
                src, dst = os.path.join(dossier, d), os.path.join(dossier, nouveau)
                print("  %s%s -> %s" % ("[essai] " if essai else "", src, dst))
                if not essai:
                    os.replace(src, dst)
                n += 1
    return n


def fichiers_texte(racine):
    for dossier, sous, fichiers in os.walk(racine):
        sous[:] = [d for d in sous if d not in EXCLUS]
        for f in fichiers:
            if f in ("renommer_en_anglais.py", "rename_to_english.py"):
                continue   # ce script porte la table ancien -> nouveau, il ne se reecrit pas
            if os.path.splitext(f)[1] in EXTENSIONS_TEXTE or f in NOMS_TEXTE:
                yield os.path.join(dossier, f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("racines", nargs="+")
    ap.add_argument("--essai", action="store_true", help="display sans rien modifier")
    args = ap.parse_args()
    motifs = motifs_texte()
    for racine in args.racines:
        print("== %s" % racine)
        print("-- renommages")
        nr = renommer(racine, args.essai)
        print("-- references")
        nt = sum(reecrire(c, motifs, args.essai) for c in fichiers_texte(racine))
        print("-- %d renommage(s), %d ligne(s) reecrite(s)" % (nr, nt))


if __name__ == "__main__":
    sys.exit(main())
