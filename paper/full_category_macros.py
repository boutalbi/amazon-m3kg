#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Macros de l'experience sur categories entieres (action A2).

LightGCN contre LightGCN dont les embeddings d'items partent du graphe --
meme architecture, memes interactions, memes splits chronologiques publies,
seule l'initialisation change. Les ecarts sont apparies par graine, la graine
fixant le modele et non le decoupage puisque les splits sont figes.

Ecrit aussi tables/full_category.tex, le tableau des deux categories.

Refuse d'ecrire si une categorie deja rapportee n'a plus de resultats : un
resultat deplace faisait disparaitre sa ligne du tableau et retomber
\nbCatPleine de 2 a 1, en sortant 0, pendant que le texte continuait
d'annoncer deux categories. Un generateur n'ecrit pas un chiffre partiel dans
l'article (voir paper/regenerate.py et audit_valeurs/LISEZ_MOI.md).

    python full_category_macros.py
    python full_category_macros.py --accepter-perte   # perte voulue, assumee
"""
import argparse
import glob
import io
import json
import os
import statistics as st
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RACINE not in sys.path:
    sys.path.insert(0, RACINE)
import chemins  # noqa: E402
EXP = chemins.resultats_exp()
TEX = os.path.join(RACINE, "paper", "tables", "full_category.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")
COUV = os.path.join(RACINE, "out_final", "coverage_5core.json")
CATEGORIES = [("Industrial_and_Scientific", "Industrial \\& Scientific"),
              ("Video_Games", "Video Games")]
# Le tableau porte en commentaire les categories qu'il rapporte, pour que la
# comparaison avec la generation suivante soit exacte plutot que devinee.
JETON = "% CATEGORIES RAPPORTEES :"


def precedentes():
    """Les categories que le tableau en place rapporte deja, et leur compte.

    Le jeton est la source exacte. Un tableau d'avant le jeton n'en porte pas :
    on relit alors les libelles de ses lignes. Le compte de \\nbCatPleine est
    releve a part, comme controle -- s'il depasse ce qu'on sait nommer, il
    reste une perte, qu'on signale sans pouvoir la nommer.
    """
    noms, compte = set(), None
    if os.path.exists(TEX):
        texte = io.open(TEX, encoding="utf-8").read()
        jeton = [l for l in texte.split("\n") if l.startswith(JETON)]
        if jeton:
            noms = set(x.strip() for x in jeton[0][len(JETON):].split(",")
                       if x.strip())
        else:
            for cat, libelle in CATEGORIES:
                if "\n" + libelle + " &" in "\n" + texte:
                    noms.add(cat)
    if os.path.exists(CHIFFRES):
        for l in io.open(CHIFFRES, encoding="utf-8").read().split("\n"):
            if l.startswith(r"\newcommand{\nbCatPleine}"):
                try:
                    compte = int(l.split("}{")[1].split("}")[0])
                except (IndexError, ValueError):
                    compte = None
    return noms, compte


def couvertures():
    """Part des items du graphe que le 5-core retient, par categorie."""
    d = json.load(io.open(COUV, encoding="utf-8"))
    return dict((r["categorie"], 100 * r["part"]) for r in d)


def lot(prefixe, cat, bloc="test_result"):
    out = {}
    for p in glob.glob(os.path.join(EXP, "%s_%s_*.json" % (prefixe, cat))):
        d = json.load(io.open(p, encoding="utf-8"))
        if bloc in d:
            out[d["seed"]] = d[bloc]
    return out


def milliers(n):
    return "{:,}".format(int(n)).replace(",", "\\,")


def main(accepter_perte=False):
    COUVERTURE = couvertures()
    lignes = []
    for cat, libelle in CATEGORIES:
        ref, ini = lot("LightGCN", cat), lot("LightGCNkg", cat)
        communes = sorted(set(ref) & set(ini))
        if not communes:
            sys.stderr.write("%s : aucune paire LightGCN/LightGCNkg, ignoree\n"
                             % cat)
            continue
        r = {"cat": cat, "libelle": libelle, "graines": communes,
             "couverture": COUVERTURE.get(cat),
             "init": (lot("LightGCNkg", cat, "init") or {}).get(communes[0], {})}
        for m, cle in (("recall@20", "recall"), ("ndcg@20", "ndcg")):
            a = [ref[s][m] for s in communes]
            b = [ini[s][m] for s in communes]
            e = [y - x for x, y in zip(a, b)]
            r[cle] = {"ref": st.mean(a), "ref_sd": st.stdev(a) if len(a) > 1 else 0.0,
                      "ini": st.mean(b), "ini_sd": st.stdev(b) if len(b) > 1 else 0.0,
                      "ecart": st.mean(e), "positifs": sum(1 for x in e if x > 0),
                      "n": len(e)}
        lignes.append(r)
    if not lignes:
        sys.exit("aucun resultat trouve dans %s" % EXP)

    # Rien n'est ecrit avant ce point : une categorie qui perd ses resultats
    # retirerait sa ligne du tableau et redefinirait les macros Haute et Basse
    # sur la seule qui reste, ce que ni la compilation ni la lecture ne
    # signalent.
    trouvees = set(r["cat"] for r in lignes)
    avant, compte_avant = precedentes()
    perdues = sorted(avant - trouvees)
    sous_compte = compte_avant is not None and compte_avant > len(trouvees)
    if perdues or sous_compte:
        e = sys.stderr
        e.write("\n!! RESULTATS DISPARUS -- RIEN N'A ETE ECRIT\n\n")
        e.write("   rapportees avant    : %s\n"
                % (", ".join(sorted(avant)) or "(inconnues)"))
        e.write("   trouvees maintenant : %s\n" % ", ".join(sorted(trouvees)))
        for c in perdues:
            e.write("   PERDUE : %s -- attendu "
                    "%s/{LightGCN,LightGCNkg}_%s_*.json\n" % (c, EXP, c))
        if sous_compte:
            e.write("   \\nbCatPleine valait %d, on n'en trouve que %d\n"
                    % (compte_avant, len(trouvees)))
        e.write("\n   %s et les macros Pleine sont laisses intacts : un\n"
                "   generateur n'ecrit pas un chiffre partiel dans l'article.\n"
                "   Remettre les resultats, ou assumer la perte :\n"
                "       python full_category_macros.py --accepter-perte\n\n"
                % TEX)
        if not accepter_perte:
            sys.exit("REFUS : categorie(s) sans resultats : %s"
                     % (", ".join(perdues) if perdues
                        else "nbCatPleine en baisse"))
        e.write("   --accepter-perte : on ecrit quand meme.\n\n")

    t = [r"% GENERE PAR paper/full_category_macros.py -- NE PAS EDITER A LA MAIN",
         "%s %s" % (JETON, ",".join(sorted(trouvees))),
         r"\begin{table}[tb]", r"\centering",
         r"\caption{Whole categories, on the chronological splits released with the "
         r"resource: LightGCN against the same model whose item embeddings start from "
         r"the graph. Mean$\pm$std over \nbGrainesFace{} seeds, and the difference "
         r"paired by seed, the seed fixing the model and not the split. \textbf{Graph} "
         r"is the share of the graph's items the 5-core keeps.}",
         r"\label{tab:pleine}", r"\small",
         r"\begin{tabular}{lrrrrr}", r"\toprule",
         r"Category & Graph & Metric & LightGCN & +\,graph init & Paired \\",
         r"\midrule"]
    for r in lignes:
        for cle, nom in (("recall", "Recall@20"), ("ndcg", "NDCG@20")):
            d = r[cle]
            debut = (r"%s & %.1f\%% & " % (r["libelle"], r["couverture"])
                     if cle == "recall" else r" & & ")
            t.append(r"%s%s & %.4f\,$\pm$\,%.4f & %.4f\,$\pm$\,%.4f & "
                     r"$%+.4f$ (%d/%d) \\"
                     % (debut, nom, d["ref"], d["ref_sd"], d["ini"], d["ini_sd"],
                        d["ecart"], d["positifs"], d["n"]))
        if r is not lignes[-1]:
            t.append(r"\addlinespace[2pt]")
    t += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    os.makedirs(os.path.dirname(TEX), exist_ok=True)
    io.open(TEX, "w", encoding="utf-8").write("\n".join(t) + "\n")

    basse = min(lignes, key=lambda r: r["couverture"])
    haute = max(lignes, key=lambda r: r["couverture"])
    # L'etendue sur les 27 categories dont le 5-core est mesure, pour dire
    # d'emblee que l'evaluation standard ignore l'essentiel du graphe.
    toutes = sorted(COUVERTURE.values())
    macros = [("nbCatPleine", "%d" % len(lignes)),
              ("catPleineBasse", basse["libelle"]),
              ("catPleineHaute", haute["libelle"]),
              ("couvPleineBasse", "%.1f" % basse["couverture"]),
              ("couvPleineHaute", "%.1f" % haute["couverture"]),
              ("ecartPleineBasse", "%+.4f" % basse["recall"]["ecart"]),
              ("ecartPleineHaute", "%+.4f" % haute["recall"]["ecart"]),
              ("refPleineBasse", "%.4f" % basse["recall"]["ref"]),
              ("refPleineHaute", "%.4f" % haute["recall"]["ref"]),
              ("ecartNdcgPleineBasse", "%+.4f" % basse["ndcg"]["ecart"]),
              ("ecartNdcgPleineHaute", "%+.4f" % haute["ndcg"]["ecart"]),
              ("positifsPleineBasse", "%d/%d" % (basse["recall"]["positifs"],
                                                 basse["recall"]["n"])),
              ("positifsPleineHaute", "%d/%d" % (haute["recall"]["positifs"],
                                                 haute["recall"]["n"])),
              ("couvCoeurMin", "%.1f" % toutes[0]),
              ("couvCoeurMax", "%.1f" % toutes[-1]),
              ("couvCoeurMediane", "%.1f" % toutes[len(toutes) // 2]),
              ("nbCatCoeur", "%d" % len(toutes)),
              ("nbEpoquesPleine", "100"),
              ("dimSvdPleine", "%d" % basse["init"].get("dimensions_utiles", 64)),
              ("itemsInitPleine", milliers(basse["init"].get("items_initialises", 0))),
              ("itemsHorsPleine",
               milliers(basse["init"].get("items_du_graphe_absents_du_jeu", 0)))]
    noms = set("\\" + n for n, _ in macros)
    gardees = []
    if os.path.exists(CHIFFRES):
        for l in io.open(CHIFFRES, encoding="utf-8").read().split("\n"):
            if l.strip() and not (l.startswith(r"\newcommand")
                                  and l.split("{")[1].split("}")[0] in noms):
                gardees.append(l)
    for nom, val in macros:
        gardees.append(r"\newcommand{\%s}{%s}" % (nom, val))
    io.open(CHIFFRES, "w", encoding="utf-8").write("\n".join(gardees) + "\n")

    for r in lignes:
        d = r["recall"]
        print("%-26s couverture %4.1f%% | ref %.4f+-%.4f | init %.4f+-%.4f | "
              "ecart %+.4f (%d/%d)"
              % (r["cat"], r["couverture"], d["ref"], d["ref_sd"], d["ini"],
                 d["ini_sd"], d["ecart"], d["positifs"], d["n"]))
    print("\necrit : %s et %d macros" % (TEX, len(macros)))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    # A n'employer que pour une reduction voulue du perimetre, jamais pour
    # faire passer une execution incomplete.
    ap.add_argument("--accepter-perte", action="store_true",
                    help="ecrire malgre des categories perdues")
    sys.exit(main(ap.parse_args().accepter_perte))
