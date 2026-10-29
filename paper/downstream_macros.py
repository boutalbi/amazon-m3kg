#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Tableau et macros des executions en aval sur Video Games.

Deux questions dans un seul tableau, separees par un filet, parce qu'elles se
lisent sur les memes items, les memes interactions et les memes splits figes :

  1. la normalisation des valeurs change-t-elle ce qu'un modele en tire ?
     CKE sur les trois bras (raw, keys, m3kg), seul le .kg differant ;
  2. des modeles recents en tirent-ils autre chose ? KGIN (2021) et
     MCCLK (2022, contrastif) sur le bras normalise, contre CKE (2016).

Lit M3KG_vs_AmazonKG/results/<modele>_Video_Games-<bras>_<graine>.json, ecrits
par run_all.py. Les cellules absentes sont dites absentes plutot que devinees :
le script tourne pendant que la file tourne encore.

A trois graines un ecart n'est pas un test ; on publie la moyenne et
l'ecart-type, et le texte le dit.

    python downstream_macros.py
"""
import io
import json
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTATS = r"C:/Users/Bouta/PycharmProjects/M3KG_vs_AmazonKG/results"
TEX = os.path.join(RACINE, "paper", "tables", "downstream.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")

CATEGORIE = "Video_Games"
GRAINES = [42, 2024, 7]
# (modele, bras) dans l'ordre de lecture : l'ablation d'abord, du plus brut au
# plus traite, puis les modeles recents sur le bras normalise.
ABLATION = [("CKE", "raw"), ("CKE", "keys"), ("CKE", "m3kg-details"),
            ("CKE", "m3kg")]
MODERNES = [("KGIN", "m3kg"), ("MCCLK", "m3kg")]
# Memes intitules que le tableau du graphe en section 4, pour que les deux se
# lisent ensemble.
LIBELLE_BRAS = {"raw": "every key, verbatim",
                "keys": "our keys, verbatim",
                "m3kg-details": "our keys, normalised",
                "m3kg": "full pipeline"}
ANNEE = {"CKE": r"CKE~\cite{zhang2016collaborative}",
         "KGIN": r"KGIN~\cite{wang2022kgin}",
         "MCCLK": r"MCCLK~\cite{zou2022mcclk}"}
METRIQUES = [("recall@20", "Recall@20"), ("ndcg@20", "NDCG@20")]


def lire(modele, bras):
    """[(graine, test_result)] des executions presentes pour cette cellule."""
    out = []
    for g in GRAINES:
        chemin = os.path.join(RESULTATS, "%s_%s-%s_%d.json" % (modele, CATEGORIE, bras, g))
        if not os.path.exists(chemin):
            continue
        d = json.load(io.open(chemin, encoding="utf-8"))
        if d.get("test_result"):
            out.append((g, d["test_result"], d.get("duration_s")))
    return out


def moyenne_ecart(valeurs):
    n = len(valeurs)
    m = sum(valeurs) / float(n)
    if n < 2:
        return m, 0.0
    var = sum((v - m) ** 2 for v in valeurs) / float(n - 1)   # ddof=1
    return m, var ** 0.5


def cellule(runs, cle):
    if not runs:
        return "---"
    m, s = moyenne_ecart([r[1][cle] for r in runs])
    if len(runs) < 2:
        return r"%.4f" % m
    return r"%.4f\,$\pm$\,%.4f" % (m, s)


def main():
    if not os.path.isdir(RESULTATS):
        sys.exit("introuvable : %s" % RESULTATS)
    tout = dict(((m, b), lire(m, b)) for m, b in ABLATION + MODERNES)
    presents = [k for k, v in tout.items() if v]
    if not presents:
        sys.exit("aucune execution en aval n'a encore abouti sur %s" % CATEGORIE)
    for (m, b), runs in sorted(tout.items()):
        print("%-6s %-5s %d/%d graines%s" % (
            m, b, len(runs), len(GRAINES),
            "" if len(runs) == len(GRAINES) else "   (incomplet)"))
        for g, r, d in runs:
            print("       graine %-5d recall@20=%.4f ndcg@20=%.4f  %s"
                  % (g, r["recall@20"], r["ndcg@20"],
                     "%.1f h" % (d / 3600.0) if d else "duree inconnue"))

    # --- tableau -----------------------------------------------------------
    t = [r"% GENERE PAR paper/downstream_macros.py -- NE PAS EDITER A LA MAIN",
         r"\begin{table}[tb]", r"\centering",
         r"\caption{What a model gets out of the graph on Video Games, over "
         r"the released chronological splits (5-core, per user, 80/10/10, "
         r"against all non-interacted items), mean and standard deviation over "
         r"\nbGrainesAval{} seeds. \emph{Top}: the same model on four graphs "
         r"built over the same products, with the same interactions and the "
         r"same splits, only the \texttt{.kg} differing. The comparison that "
         r"isolates normalisation is the second row against the third: same "
         r"\texttt{details} keys, same inputs, values verbatim or normalised. "
         r"The fourth row adds what the pipeline reads outside "
         r"\texttt{details} --- the title, the store and the categories --- "
         r"and so answers a different question. \emph{Bottom}: two "
         r"later knowledge-aware models on the released graph. Every run uses "
         r"the same cap of \nbEpoquesAval{} epochs, the same patience and the "
         r"same embedding size; at \nbGrainesAval{} seeds these are not "
         r"significance tests and we do not read them as such.}",
         r"\label{tab:downstream}", r"\footnotesize",
         r"\begin{tabular}{llcc}", r"\toprule",
         r"Model & Graph & " + " & ".join(n for _c, n in METRIQUES) + r" \\",
         r"\midrule"]
    for bloc, lignes in (("ablation", ABLATION), ("modernes", MODERNES)):
        if bloc == "modernes":
            t.append(r"\midrule")
        for m, b in lignes:
            runs = tout[(m, b)]
            libelle = LIBELLE_BRAS[b]
            if b == "m3kg-details":
                libelle = r"\textbf{%s}" % libelle
            t.append("%s & %s & %s \\\\" % (
                ANNEE[m], libelle,
                " & ".join(cellule(runs, c) for c, _n in METRIQUES)))
    t += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    os.makedirs(os.path.dirname(TEX), exist_ok=True)
    io.open(TEX, "w", encoding="utf-8").write("\n".join(t) + "\n")

    # --- macros ------------------------------------------------------------
    macros = [("nbGrainesAval", "%d" % len(GRAINES)),
              ("nbEpoquesAval", "100"),
              ("catAval", CATEGORIE.replace("_", " ")),
              ("nbExecAval", "%d" % sum(len(v) for v in tout.values()))]

    def ajoute(prefixe, modele, bras, cle):
        runs = tout[(modele, bras)]
        if not runs:
            return None
        m, s = moyenne_ecart([r[1][cle] for r in runs])
        macros.append((prefixe, "%.4f" % m))
        macros.append((prefixe + "Ecart", "%.4f" % s))
        return m

    r_raw = ajoute("avalRecallBrut", "CKE", "raw", "recall@20")
    r_cles = ajoute("avalRecallCles", "CKE", "keys", "recall@20")
    r_norm = ajoute("avalRecallNorm", "CKE", "m3kg-details", "recall@20")
    r_plein = ajoute("avalRecallPlein", "CKE", "m3kg", "recall@20")
    ajoute("avalNdcgBrut", "CKE", "raw", "ndcg@20")
    n_cles = ajoute("avalNdcgCles", "CKE", "keys", "ndcg@20")
    n_norm = ajoute("avalNdcgNorm", "CKE", "m3kg-details", "ndcg@20")
    ajoute("avalNdcgPlein", "CKE", "m3kg", "ndcg@20")
    # L'ecart qui isole la normalisation : memes cles, memes entrees, valeurs
    # brutes ou traitees. C'est celui que la section 4 mesure sur le graphe.
    if r_cles and r_norm:
        macros.append(("avalEcartNorm", "%+.4f" % (r_norm - r_cles)))
        macros.append(("avalEcartNormPct", "%+.1f" % (100 * (r_norm / r_cles - 1))))
    if n_cles and n_norm:
        macros.append(("avalEcartNormNdcg", "%+.4f" % (n_norm - n_cles)))
    # Ce que la chaine ajoute en lisant hors details, pour que l'ecart precedent
    # ne soit pas lu comme s'il contenait celui-ci.
    if r_norm and r_plein:
        macros.append(("avalApportSources", "%+.4f" % (r_plein - r_norm)))
    if r_raw and r_cles:
        macros.append(("avalEcartCles", "%+.4f" % (r_cles - r_raw)))
    for m in ("KGIN", "MCCLK"):
        ajoute("avalRecall" + m.title(), m, "m3kg", "recall@20")
        ajoute("avalNdcg" + m.title(), m, "m3kg", "ndcg@20")

    # Le nom lu dans le fichier porte sa contre-oblique : sans elle le filtre
    # ne retire rien, les definitions s'empilent, et un second \newcommand du
    # meme nom est une erreur LaTeX.
    noms = set("\\" + n for n, _ in macros)
    gardees = []
    if os.path.exists(CHIFFRES):
        for l in io.open(CHIFFRES, encoding="utf-8").read().split("\n"):
            if l.strip() and not (l.startswith(r"\newcommand")
                                  and l.split("{")[1].split("}")[0] in noms):
                gardees.append(l)
    gardees += [r"\newcommand{%s}{%s}" % ("\\" + n, v) for n, v in macros]
    io.open(CHIFFRES, "w", encoding="utf-8").write("\n".join(gardees) + "\n")
    print("\necrit : %s et %d macros" % (TEX, len(macros)))
    manquantes = [k for k, v in tout.items() if len(v) < len(GRAINES)]
    if manquantes:
        print("incomplet, a relancer quand la file aura fini : %s"
              % ", ".join("%s/%s" % k for k in sorted(manquantes)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
