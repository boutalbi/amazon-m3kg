#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Tableau et macros des executions en aval sur Video Games.

Deux questions dans un seul tableau, separees par un filet, parce qu'elles se
lisent sur les memes items, les memes interactions et les memes splits figes :

  1. la normalisation des valeurs change-t-elle ce qu'un modele en tire ?
     CKE sur les quatre bras du tableau de la section 4, seul le .kg differant.
     Celui qui isole la normalisation est keys contre m3kg-details : memes
     cles, memes entrees, seules les valeurs changeant ;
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
if RACINE not in sys.path:
    sys.path.insert(0, RACINE)
import chemins  # noqa: E402
RESULTATS = chemins.resultats_exp()
JEUX = chemins.jeux_exp()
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


def triplets(bras):
    """Le nombre de triplets du .kg que ce bras a donne au modele.

    Rend (triplets, relations distinctes). Compte dans le fichier plutot que
    recopie : c'est la seule valeur qui garantisse que le tableau decrit le
    graphe sur lequel les executions ont tourne, et non celui qu'on croit leur
    avoir donne.
    """
    chemin = os.path.join(JEUX, "%s-%s" % (CATEGORIE, bras),
                          "%s-%s.kg" % (CATEGORIE, bras))
    if not os.path.exists(chemin):
        return None
    n = 0
    rels = set()
    with io.open(chemin, encoding="utf-8") as fh:
        next(fh, None)                      # l'entete n'est pas un triplet
        for ligne in fh:
            if not ligne.strip():
                continue
            n += 1
            parts = ligne.rstrip("\n").split("\t")
            if len(parts) == 3:
                rels.add(parts[1])
    return n, len(rels)


def milliers(n):
    return "{:,}".format(n).replace(",", r"\,")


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
    # Le bloc des modeles recents n'est ecrit que s'il a quelque chose a dire :
    # trois cellules « --- » dans un article compile valent une faute.
    avec_modernes = any(tout[(m, b)] for m, b in MODERNES)
    legende = [
        r"What a model gets out of the graph on \catAval{}, over the released "
        r"chronological splits (5-core, per user, 80/10/10, against all "
        r"non-interacted items), mean and standard deviation over "
        r"\nbGrainesAval{} seeds. The same products, the same interactions and "
        r"the same splits throughout; only the \texttt{.kg} differs. "
        r"\textbf{Triples} is its size and \textbf{Rel.} its number of "
        r"distinct relations. The rows are the four graphs of "
        r"Table~\ref{tab:ablation}, so that the two tables read together. The "
        r"comparison that isolates normalisation is the second row against the "
        r"third: same \texttt{details} keys, same inputs, values verbatim or "
        r"normalised, and it is the one set in bold. The fourth row adds what "
        r"the pipeline reads outside \texttt{details} --- the title, the store "
        r"and the categories --- and so answers a different question."]
    if avec_modernes:
        legende.append(
            r"Below the rule, two later knowledge-aware models on the released "
            r"graph.")
    legende.append(
        r"Every run uses the same cap of \nbEpoquesAval{} epochs, the same "
        r"patience, the same embedding size and the same seeds; at "
        r"\nbGrainesAval{} seeds these are not significance tests and we do "
        r"not read them as such.")
    t = [r"% GENERE PAR paper/downstream_macros.py -- NE PAS EDITER A LA MAIN",
         r"\begin{table}[tb]", r"\centering",
         r"\caption{%s}" % " ".join(legende),
         r"\label{tab:downstream}", r"\footnotesize",
         r"\begin{tabular}{llrrcc}", r"\toprule",
         r"Model & Graph & Triples & Rel. & "
         + " & ".join(n for _c, n in METRIQUES) + r" \\",
         r"\midrule"]
    for bloc, lignes in (("ablation", ABLATION), ("modernes", MODERNES)):
        if bloc == "modernes":
            if not avec_modernes:
                continue
            t.append(r"\midrule")
        for m, b in lignes:
            runs = tout[(m, b)]
            compte = triplets(b)
            # Le gras marque le bras qui porte la these, pas le meilleur score,
            # exactement comme dans le tableau de la section 4.
            gras = (b == "m3kg-details")
            cells = []
            for c, _n in METRIQUES:
                v = cellule(runs, c)
                cells.append(r"\textbf{%s}" % v if gras and v != "---" else v)
            t.append("%s & %s & %s & %s & %s \\\\" % (
                ANNEE[m], LIBELLE_BRAS[b],
                milliers(compte[0]) if compte else "---",
                milliers(compte[1]) if compte else "---",
                " & ".join(cells)))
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
    # La selection des cles seule. Au dix-milieme pres l'ecart est nul : on
    # ecrit « 0.0000 » plutot que « -0.0000 », qui ferait lire un sens a du
    # bruit de signe.
    if r_raw and r_cles:
        d = r_cles - r_raw
        macros.append(("avalEcartCles",
                       "0.0000" if abs(d) < 5e-5 else "%+.4f" % d))
    # Les deux extremes de la comparaison qui isole la normalisation. Sans
    # chevauchement c'est le plus fort enonce possible a trois graines, et il
    # cesserait d'etre vrai si une graine future rentrait dans l'intervalle :
    # ces macros se regenerent, la phrase du texte non. A relire si les bornes
    # se croisent.
    for prefixe, bras, fonction in (("avalRecallNormMin", "m3kg-details", min),
                                    ("avalRecallClesMax", "keys", max)):
        runs = tout[("CKE", bras)]
        if runs:
            macros.append((prefixe, "%.4f" % fonction(
                r[1]["recall@20"] for r in runs)))
    # Les tailles de graphe. Le constat central est que le bras normalise gagne
    # en retirant des triplets, ce que les scores seuls ne peuvent pas dire.
    tailles = {}
    for nom, bras in (("Brut", "raw"), ("Cles", "keys"),
                      ("Norm", "m3kg-details"), ("Plein", "m3kg")):
        compte = triplets(bras)
        if compte is not None:
            n, nb_rel = compte
            tailles[bras] = n
            macros.append(("avalTriplets" + nom, milliers(n)))
            macros.append(("avalRelations" + nom, milliers(nb_rel)))
    if "keys" in tailles and "m3kg-details" in tailles:
        macros.append(("avalPartRetireeNorm", "%.0f" % (
            100 * (1 - tailles["m3kg-details"] / float(tailles["keys"])))))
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
