#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
generate_tables.py -- Fabrique les tableaux LaTeX a partir des sorties reelles.

Lit out_final/<CAT>.report.json et logs_final/<CAT>.audit.txt, ecrit
paper/tables/stats.tex.

A RELANCER APRES CHAQUE RECONSTRUCTION. Dans un resource paper les chiffres ne
doivent jamais etre recopies a la main : ils decriraient sinon une version du
jeu de donnees qui n'est pas celle deposee sur Zenodo.

Toutes les chaines contenant du LaTeX sont des chaines BRUTES (r"...") : sans
cela Python interprete \b, \t et \r comme des echappements et corrompt le
fichier produit.
"""

import csv
import io
import json
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(RACINE, "out_final", "reports")   # rapports copies hors archive (archive_categories.py)
# Les comptes de triplets viennent du releve fait en relisant les .kg publies,
# pas du champ "triples" des rapports. Celui-ci melange deux grandeurs : il
# ajoute les 131 aretes de taxonomie d'Amazon_Fashion et les 131 de
# Clothing_Shoes_and_Jewelry, qui ne sont pas des triplets produit-valeur, et
# il ignore 313 triplets d'All_Beauty. Le total annonce etait 325 567 495 pour
# 325 567 546 reellement presents. Les aretes de taxonomie restent comptees a
# part, dans bipartite.json.
MESURES = os.path.join(RACINE, "audit_valeurs", "mesures.csv")
# La serie v2 ecrit ses audits dans logs_v2/, la v1 dans logs_final/. La
# recherche se fait fichier par fichier et non repertoire par repertoire :
# pendant une reconstruction les deux series coexistent, et prendre le
# repertoire entier ferait disparaitre du tableau les categories pas encore
# refaites.
LOGS_CANDIDATS = [os.path.join(RACINE, "logs_v2"),
                  os.path.join(RACINE, "logs_final")]
CIBLE = os.path.join(RACINE, "paper", "tables", "stats.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")


def scores_recalcules():
    """categorie -> score pondere sur les SEULES relations publiees.

    Le « score global » imprime dans le journal d'audit a ete calcule sur un
    graphe qui portait encore les deux signaux d'evaluation, que la ressource
    ne publie pas et qui, parfaits par construction, tirent la moyenne vers le
    haut. Le tableau doit decrire ce qui est publie, donc on prend le score
    recalcule par recompute_audit_scores.py.
    """
    chemin = os.path.join(RACINE, "out_final", "audit_scores.json")
    if not os.path.exists(chemin):
        return {}
    d = json.load(io.open(chemin, encoding="utf-8"))
    return dict((l["categorie"], l) for l in d["categories"])


_RECALC = None


def lire_audit(categorie):
    """Score global, couverture tri-modale, texte et image, lus dans l'audit."""
    global _RECALC
    if _RECALC is None:
        _RECALC = scores_recalcules()
    chemin = None
    for dossier in LOGS_CANDIDATS:
        candidat = os.path.join(dossier, categorie + ".audit.txt")
        if os.path.exists(candidat):
            chemin = candidat
            break
    if chemin is None:
        return None, None, None, None
    txt = io.open(chemin, encoding="utf-8", errors="replace").read(4000)
    score = re.search(r"score global (\d+)/100", txt)
    trimod = re.search(r"tri-modal complet ([\d.]+)%", txt)
    texte = re.search(r"texte ([\d.]+)%", txt)
    image = re.search(r"image ([\d.]+)%", txt)
    val = lambda m: float(m.group(1)) if m else None
    recalc = _RECALC.get(categorie, {}).get("publie")
    return (int(round(recalc)) if recalc is not None
            else (int(score.group(1)) if score else None),
            val(trimod), val(texte), val(image))


def nombre(n):
    r"""12345 -> 12\,345 (espace fine LaTeX)."""
    return "{:,}".format(n).replace(",", r"\,")


def comptes_mesures():
    """{categorie: (triplets, nombre de relations)} relevé dans les .kg publies."""
    if not os.path.exists(MESURES):
        sys.exit("introuvable : %s\nLancer d'abord audit_valeurs.py : les comptes "
                 "de triplets en viennent, et non des .report.json." % MESURES)
    trip, rels = {}, {}
    with io.open(MESURES, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh, delimiter=";"):
            n = int(r["triplets"])
            if not n:
                continue
            cat = r["categorie"]
            trip[cat] = trip.get(cat, 0) + n
            rels[cat] = rels.get(cat, 0) + 1
    return dict((c, (trip[c], rels[c])) for c in trip)


def main():
    if not os.path.isdir(OUT):
        sys.exit("Repertoire introuvable : %s" % OUT)

    mesure = comptes_mesures()
    lignes = []
    total_produits = total_triplets = 0
    for nom in sorted(os.listdir(OUT)):
        if not nom.endswith(".report.json"):
            continue
        categorie = nom[: -len(".report.json")]
        with io.open(os.path.join(OUT, nom), encoding="utf-8") as fh:
            rapport = json.load(fh)
        if categorie not in mesure:
            sys.exit("%s absente du releve %s : relancer audit_valeurs.py"
                     % (categorie, MESURES))
        triplets, relations = mesure[categorie]
        score, trimod, p_texte, p_image = lire_audit(categorie)
        # Apres finalize_outputs.py, tout produit publie a les trois
        # modalites : la couverture tri-modale vaut 100 % par construction et
        # ne dit plus rien. Ce qui informe, c'est la RETENTION -- la part des
        # produits construits qui ont passe le filtre.
        filtre = rapport.get("trimodal_filter") or {}
        if filtre:
            trimod = 100.0 * filtre.get("retention", 1.0)
        lignes.append({
            "cat": categorie.replace("_and_", " \\& ").replace("_", " "),
            "produits": rapport["products_kept"],
            "triplets": triplets,
            "relations": relations,
            # Recalcule sur le compte releve, sinon la moyenne ne serait pas
            # celle du nombre de triplets affiche a cote.
            "tpp": round(triplets / float(rapport["products_kept"]), 2),
            "trimod": trimod,
            "filtre": bool(filtre),
            "construits": filtre.get("before", rapport["products_kept"]),
            "texte": p_texte,
            "image": p_image,
            "score": score,
        })
        total_produits += rapport["products_kept"]
        total_triplets += triplets

    if not lignes:
        sys.exit("Aucun fichier .report.json dans %s" % OUT)
    lignes.sort(key=lambda d: -d["produits"])

    t = []
    a = t.append
    a(r"% GENERE PAR paper/generate_tables.py -- NE PAS EDITER A LA MAIN")
    a(r"\begin{table}[t]")
    a(r"\centering")
    a(r"\caption{\resourcename{} statistics per category. Every published "
      r"product carries all three modalities; \textbf{Kept} is the share of "
      r"built products that passed this filter. \textbf{Rel.} is the number of "
      r"relation types carrying at least one triple; \textbf{T/P} the mean "
      r"number of triples per product, evaluation signals excluded "
      r"(Section~\ref{sec:construction}); \textbf{Q} the audit score "
      r"(Section~\ref{sec:norm:audit}).}")
    a(r"\label{tab:stats}")
    a(r"\setlength{\tabcolsep}{4pt}")
    a(r"\small")
    a(r"\begin{tabular}{lrrrrrr}")
    a(r"\toprule")
    a(r"Category & Products & Triples & Rel. & T/P & Kept & Q \\")
    a(r"\midrule")
    for d in lignes:
        a(r"%s & %s & %s & %d & %.2f & %s & %s \\" % (
            d["cat"], nombre(d["produits"]), nombre(d["triplets"]),
            d["relations"], d["tpp"],
            (r"%.1f\%%" % d["trimod"]) if d["trimod"] is not None else "---",
            str(d["score"]) if d["score"] is not None else "---"))
    a(r"\midrule")
    a(r"\textbf{Total} & \textbf{%s} & \textbf{%s} & & & & \\"
      % (nombre(total_produits), nombre(total_triplets)))
    a(r"\bottomrule")
    a(r"\end{tabular}")
    a(r"\end{table}")

    os.makedirs(os.path.dirname(CIBLE), exist_ok=True)
    io.open(CIBLE, "w", encoding="utf-8").write("\n".join(t) + "\n")
    ecrire_table_courte(lignes, total_produits, total_triplets)
    ecrire_chiffres(lignes, total_produits, total_triplets)
    print("ecrit : %s" % CIBLE)
    print("  %d categories | %s produits | %s triplets"
          % (len(lignes), format(total_produits, ","), format(total_triplets, ",")))


N_COURT = 5    # lignes montrees dans l'article ; le reste va au supplement


def ecrire_table_courte(lignes, total_produits, total_triplets):
    r"""Version pour l'article quand les categories ne tiennent plus en page :
    les N_COURT plus grosses, une ligne agregeant les autres, le total. La
    table complete (stats.tex) va au supplement."""
    cible = os.path.join(RACINE, "paper", "tables", "stats_short.tex")
    tete, reste = lignes[:N_COURT], lignes[N_COURT:]
    t = []
    a = t.append
    a(r"% GENERE PAR paper/generate_tables.py -- NE PAS EDITER A LA MAIN")
    a(r"\begin{table}[t]")
    a(r"\centering")
    a(r"\caption{\resourcename{} statistics: the %d largest categories, the "
      r"%d others aggregated, the total; the full table is in the supplement. "
      r"Every published product carries all three modalities, and \textbf{Kept} "
      r"is the share of built products that passed that filter. \textbf{Rel.} "
      r"counts relation types with at least one triple, \textbf{T/P} triples "
      r"per product (evaluation signals excluded), \textbf{Q} the audit score "
      r"(Section~\ref{sec:norm:audit}).}" % (len(tete), len(reste)))
    a(r"\label{tab:stats}")
    # Sept colonnes, des noms de categorie entiers, des nombres a huit chiffres
    # et des intervalles sur la ligne d'agregat : en \small la ligne depasse la
    # justification de 32 pt, en \footnotesize de 19. La table du face-a-face
    # est deja en \scriptsize, donc la mise en page reste homogene.
    a(r"\setlength{\tabcolsep}{3pt}")
    a(r"\scriptsize")
    a(r"\begin{tabular}{lrrrrrr}")
    a(r"\toprule")
    a(r"Category & Products & Triples & Rel. & T/P & Kept & Q \\")
    a(r"\midrule")
    for d in tete:
        a(r"%s & %s & %s & %d & %.2f & %s & %s \\" % (
            d["cat"], nombre(d["produits"]), nombre(d["triplets"]),
            d["relations"], d["tpp"],
            (r"%.1f\%%" % d["trimod"]) if d["trimod"] is not None else "---",
            str(d["score"]) if d["score"] is not None else "---"))
    if reste:
        p = sum(d["produits"] for d in reste)
        tr = sum(d["triplets"] for d in reste)
        rel = (min(d["relations"] for d in reste), max(d["relations"] for d in reste))
        kept = [d["trimod"] for d in reste if d["trimod"] is not None]
        sc = [d["score"] for d in reste if d["score"] is not None]
        a(r"\emph{%d other categories} & %s & %s & %d--%d & %.2f & %s & %s \\" % (
            len(reste), nombre(p), nombre(tr), rel[0], rel[1], tr / float(p),
            (r"%.1f--%.1f\%%" % (min(kept), max(kept))) if kept else "---",
            ("%d--%d" % (min(sc), max(sc))) if sc else "---"))
    a(r"\midrule")
    kept_tous = [d["trimod"] for d in lignes if d["trimod"] is not None]
    sc_tous = [d["score"] for d in lignes if d["score"] is not None]
    construits = sum(d.get("construits", d["produits"]) for d in lignes)
    kept_global = (100.0 * total_produits / construits) if construits else None
    a(r"\textbf{Total (%d)} & \textbf{%s} & \textbf{%s} & & \textbf{%.2f} & \textbf{%s} & \textbf{%s} \\"
      % (len(lignes), nombre(total_produits), nombre(total_triplets),
         total_triplets / float(total_produits),
         (r"%.1f\%%" % kept_global) if kept_global else "---",
         ("%d--%d" % (min(sc_tous), max(sc_tous))) if sc_tous else "---"))
    a(r"\bottomrule")
    a(r"\end{tabular}")
    a(r"\end{table}")
    io.open(cible, "w", encoding="utf-8").write("\n".join(t) + "\n")


def ecrire_chiffres(lignes, total_produits, total_triplets):
    r"""Ecrit les chiffres de tete sous forme de \newcommand.

    Le texte de l'article ne doit citer AUCUN nombre en dur : il decrirait
    sinon une version du jeu de donnees qui n'est pas celle deposee. Toute
    valeur qui apparait dans une phrase passe par une macro definie ici et
    regeneree en meme temps que le tableau.
    """
    avec = lambda cle: [d for d in lignes if d[cle] is not None]
    scores = [d["score"] for d in avec("score")]
    trimod = [d["trimod"] for d in avec("trimod")]
    # retention du filtre tri-modal : la categorie qui perd le plus, et le
    # nombre total de produits construits avant filtre
    filtrees = [d for d in lignes if d.get("filtre")]
    pire_retention = min(filtrees, key=lambda d: d["trimod"]) if filtrees else None
    ordre_retention = sorted(filtrees, key=lambda d: d["trimod"]) if filtrees else []
    seconde_retention = ordre_retention[1] if len(ordre_retention) > 1 else None
    total_construits = sum(d.get("construits", d["produits"]) for d in lignes)
    la_plus_grosse = max(lignes, key=lambda d: d["produits"])
    la_plus_riche = max(lignes, key=lambda d: d["tpp"])
    la_plus_pauvre = min(lignes, key=lambda d: d["tpp"])
    pire_image = min(avec("image") or lignes,
                     key=lambda d: d["image"] if d["image"] is not None else 100)

    def macro(nom, valeur):
        return r"\newcommand{\%s}{%s}" % (nom, valeur)

    c = [r"% GENERE PAR paper/generate_tables.py -- NE PAS EDITER A LA MAIN",
         macro("nbCategories", len(lignes)),
         # categories au-dela des deux couvertes par Amazon-KG (Books, Movies)
         macro("nbCategoriesAutres", len(lignes) - 2),
         macro("nbProduits", nombre(total_produits)),
         macro("nbTriplets", nombre(total_triplets)),
         macro("moyTriplets", "%.1f" % (total_triplets / float(total_produits))),
         macro("scoreMin", min(scores) if scores else "---"),
         macro("scoreMax", max(scores) if scores else "---"),
         macro("scoreMed", sorted(scores)[len(scores) // 2] if scores else "---"),
         macro("triModalMin", (r"%.1f\%%" % min(trimod)) if trimod else "---"),
         macro("nbProduitsConstruits", nombre(total_construits)),
         macro("retentionMin", (r"%.1f\%%" % pire_retention["trimod"])
               if pire_retention else "---"),
         macro("catRetentionMin", pire_retention["cat"] if pire_retention else "---"),
         macro("keptGlobal", (r"%.1f\%%" % (100.0 * total_produits / total_construits))
               if total_construits else "---"),
         macro("retentionSecond", (r"%.1f\%%" % seconde_retention["trimod"])
               if seconde_retention else "---"),
         macro("catRetentionSecond", seconde_retention["cat"] if seconde_retention else "---"),
         macro("itemsInconnus", "13.2M"),
         macro("catPlusGrosse", la_plus_grosse["cat"]),
         macro("catPlusRiche", la_plus_riche["cat"]),
         macro("tppPlusRiche", "%.1f" % la_plus_riche["tpp"]),
         macro("catPlusPauvre", la_plus_pauvre["cat"]),
         macro("tppPlusPauvre", "%.1f" % la_plus_pauvre["tpp"]),
         macro("ratioTpp", "%.1f" % (la_plus_riche["tpp"] / la_plus_pauvre["tpp"])),
         macro("catImageFaible", pire_image["cat"]),
         macro("imageFaible", (r"%.1f\%%" % pire_image["image"])
               if pire_image["image"] is not None else "---"),
         ]
    # Les autres generateurs (learned_share, v2_effect, interaction_macros...)
    # ajoutent leurs macros au meme fichier : on les conserve.
    miennes = {l.split("{")[1].split("}")[0] for l in c if l.startswith(r"\newcommand")}
    if os.path.exists(CHIFFRES):
        for l in io.open(CHIFFRES, encoding="utf-8").read().split("\n"):
            if l.startswith(r"\newcommand") and l.split("{")[1].split("}")[0] not in miennes:
                c.append(l)
    io.open(CHIFFRES, "w", encoding="utf-8").write("\n".join(c) + "\n")
    print("ecrit : %s" % CHIFFRES)


if __name__ == "__main__":
    main()
