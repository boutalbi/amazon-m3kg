#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Table du face-a-face Amazon-KG v2.0 / Amazon-M3KG (memes produits, memes
interactions, seul le graphe change) pour la section 6.

Sources :
  M3KG      : <M3KG_EXP>/results/*.json   (voir chemins.py)
              (run_all.py, 3 graines)
  Amazon-KG : idem (relance dans le meme environnement, memes graines)

Ecrit paper/tables/head_to_head.tex : Recall@20 et NDCG@20, moyenne +- ecart-type
sur les graines, une colonne par graphe, le meilleur des deux en gras ; et
les macros \nbGrainesFace, \nbAlgosFace dans numbers.tex.
"""
import glob
import io
import json
import os
import re
import statistics
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RACINE not in sys.path:
    sys.path.insert(0, RACINE)
import chemins  # noqa: E402
EXP = chemins.experiences()
LOGS_TR = chemins.tensorrec_log()
TEX = os.path.join(RACINE, "paper", "tables", "head_to_head.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")
ALGOS = ["CKE", "CFKG", "KGCN", "RippleNet"]   # KGNNLS = KGCN (notes binaires) ; KTUP, MKR retires
# Ces deux-la ne lisent aucun graphe. Le .inter etant identique dans les deux
# dossiers, une seule valeur par categorie, etalee sur les deux colonnes : elle
# dit ce que valent ces items sans graphe du tout.
SANS_GRAPHE = ["BPR", "LightGCN"]
_TEST = re.compile(r"test result: OrderedDict\(\[(.*)\]\)")
_KV = re.compile(r"\('([a-z]+@\d+)', ([0-9.]+)\)")

# Les macros que ce script possede, et les seules qu'il ait le droit de retirer
# de numbers.tex avant de les reecrire. Les suffixes sont ceux des deux boucles
# de main() : les metriques d'abord, les deux categories ensuite.
MIENNES = (["nbGrainesFace", "nbAlgosFace", "nbAlgosSansGrapheFace"]
           + ["nb%s%s" % (p, s)
              for p in ("Compar", "Signif", "NonSignif", "SignifAkg")
              for s in ("Recall", "Ndcg")]
           + ["%s%s" % (p, s)
              for p in ("plancherSansGraphe", "plancherModele",
                        "nbBattentPlancher", "meilleurKg", "meilleurKgValeur",
                        "avancePlancher", "avancePlancherRel")
              for s in ("Books", "Movies")])


def runs_experience():
    """Les enregistrements d'execution RecBole du dossier de resultats.

    Le dossier accueille aussi des resultats qui ne sont pas des executions --
    le cold-start y depose les scores de ses signaux -- donc on ne retient que
    les fichiers qui portent bien les clefs d'une execution, au lieu de
    supposer que tout JSON du dossier en est une.
    """
    out = {}
    for f in glob.glob(os.path.join(EXP, "results", "*.json")):
        r = json.load(io.open(f, encoding="utf-8"))
        if not isinstance(r, dict) or "algo" not in r or "test_result" not in r:
            continue
        out.setdefault((r["algo"], r["dataset"]), []).append(r["test_result"])
    return out


def tests_apparies():
    """(modele, categorie, metrique) -> p corrige de Holm, et significativite.

    Produit par M3KG_vs_AmazonKG/paired_tests.py : Wilcoxon apparie sur les
    utilisateurs, les deux graphes servant les memes, avec correction de Holm
    sur les huit comparaisons de chaque metrique."""
    chemin = os.path.join(EXP, "paired_tests.json")
    if not os.path.exists(chemin):
        return {}
    out = {}
    for r in json.load(io.open(chemin, encoding="utf-8")):
        out[(r["model"], r["category"], r["metric"])] = (r["p_holm"],
                                                         r["significant_holm_5pct"])
    return out


def format_p(p):
    """Un p lisible dans une cellule etroite."""
    if p is None:
        return ""
    if p >= 0.1:
        return "%.2f" % p
    if p >= 0.001:
        return "%.3f" % p
    expo = 0
    while p < 1:
        p *= 10
        expo += 1
    return "$10^{-%d}$" % expo


def runs_journaux():
    out = {}
    for f in sorted(glob.glob(os.path.join(LOGS_TR, "*", "*Amazon-KG-5core*.log")), key=os.path.getmtime):
        algo = os.path.basename(os.path.dirname(f))
        m = re.search(r"Amazon-KG-5core-(Books|Movies_and_TV)", os.path.basename(f))
        if not m:
            continue
        t = _TEST.findall(io.open(f, encoding="utf-8", errors="replace").read())
        if not t:
            continue
        res = {k: float(v) for k, v in _KV.findall(t[-1])}
        if "recall@20" in res:
            out[(algo, "Amazon-KG-5core-" + m.group(1))] = [res]   # le plus recent gagne
    return out


def cellule(rs, m):
    """(moyenne, ecart-type, texte moyenne, texte ecart-type) -- l'ecart-type
    va sur une seconde ligne sous la valeur, pour tenir dans la largeur."""
    vals = [r[m] for r in rs if m in r]
    if not vals:
        return None, 0.0, "", ""
    if len(vals) == 1:
        return vals[0], 0.0, "%.4f" % vals[0], ""
    return (statistics.mean(vals), statistics.stdev(vals), "%.4f" % statistics.mean(vals),
            "{\\tiny$\\pm$%.4f}" % statistics.stdev(vals))


def main():
    # Uniquement les JSON de l'experience : les journaux TensorRec melangent
    # plusieurs modeles dans un meme fichier (attribution fausse, cf. 14/09).
    runs = runs_experience()
    tests = tests_apparies()
    t = []
    a = t.append
    a(r"% GENERE PAR paper/generate_head_to_head.py -- NE PAS EDITER A LA MAIN")
    a(r"\begin{table}[t]")
    a(r"\centering")
    a(r"\caption{Head-to-head on the exact items and interactions of Amazon-KG v2.0: "
      r"same model, same splits, either graph. Mean$\pm$std over \nbGrainesFace{} "
      r"seeds on the test split. Each block's third line gives $p$ from a Wilcoxon "
      r"signed-rank test paired on users --- both graphs serve the same ones --- "
      r"Holm-corrected over the eight comparisons of each metric; bold marks the "
      r"better graph where that test is significant at 5\,\%. The two models above "
      r"the rule read no graph, so one value spans both columns. "
      r"KGNNLS~\cite{wang2019kgnnls} coincides with KGCN on binarised "
      r"interactions and is not listed.}")
    a(r"\label{tab:faceaface}")
    a(r"\setlength{\tabcolsep}{3pt}")
    a(r"\scriptsize")
    a(r"\begin{tabular}{l" + "rrrr" * 2 + "}")
    a(r"\toprule")
    a(r" & \multicolumn{4}{c}{Books} & \multicolumn{4}{c}{Movies \& TV} \\")
    a(r"\cmidrule(lr){2-5} \cmidrule(lr){6-9}")
    a(r" & \multicolumn{2}{c}{Recall@20} & \multicolumn{2}{c}{NDCG@20} & \multicolumn{2}{c}{Recall@20} & \multicolumn{2}{c}{NDCG@20} \\")
    a(r"Model & A-KG & M3KG & A-KG & M3KG & A-KG & M3KG & A-KG & M3KG \\")
    a(r"\midrule")

    # Sans graphe d'abord : la ligne de base que les modeles a graphe doivent
    # battre pour que le graphe serve a quelque chose.
    n_sans = 0
    plancher = {}          # categorie -> (meilleur recall sans graphe, nom du modele)
    for cat in ("Books", "Movies_and_TV"):
        for algo in SANS_GRAPHE:
            rs = (runs.get((algo, "M3KG-AKGsubset-" + cat), [])
                  or runs.get((algo, "Amazon-KG-5core-" + cat), []))
            v, _e, _s, _d = cellule(rs, "recall@20")
            if v is not None and v > plancher.get(cat, (0.0, ""))[0]:
                plancher[cat] = (v, algo)
    for algo in SANS_GRAPHE:
        cells, stds = [], []
        vu = False
        for cat in ("Books", "Movies_and_TV"):
            for m in ("recall@20", "ndcg@20"):
                rs = (runs.get((algo, "M3KG-AKGsubset-" + cat), [])
                      or runs.get((algo, "Amazon-KG-5core-" + cat), []))
                v, e, s, d = cellule(rs, m)
                if rs:
                    vu = True
                cells.append(r"\multicolumn{2}{c}{%s}" % (s or "---"))
                stds.append(r"\multicolumn{2}{c}{%s}" % d)
        n_sans += 1 if vu else 0
        porte = any("{}" not in x for x in stds)
        a(r"%s & %s \\%s" % (algo, " & ".join(cells), "[-1pt]" if porte else ""))
        if porte:
            a(r" & %s \\" % " & ".join(stds))
    if SANS_GRAPHE:
        a(r"\midrule")

    n_graines = set()
    n_algos = 0
    for i_algo, algo in enumerate(ALGOS):
        cells, stds = [], []
        vu = False
        for cat in ("Books", "Movies_and_TV"):
            for m in ("recall@20", "ndcg@20"):
                ra = runs.get((algo, "Amazon-KG-5core-" + cat), [])
                rm = runs.get((algo, "M3KG-AKGsubset-" + cat), [])
                va, ea, sa, da = cellule(ra, m)
                vm, em, sm, dm = cellule(rm, m)
                if rm:
                    n_graines.add(len(rm))
                    vu = True
                # Le gras suit le test apparie corrige, et non plus l'heuristique
                # « ecart superieur aux deux ecarts-types » : celle-ci declarait
                # gagnantes des differences que le test ne retient pas.
                _p, signif = tests.get((algo, cat, m), (None, False))
                if signif and va is not None and vm is not None:
                    if vm > va:
                        sm = r"\textbf{%s}" % sm
                    else:
                        sa = r"\textbf{%s}" % sa
                cells += [sa or "---", sm or "---"]
                stds += [da, dm]
        n_algos += 1 if vu else 0
        if i_algo:
            a(r"\addlinespace[2pt]")
        a(r"%s & %s \\[-1pt]" % (algo, " & ".join(cells)))
        a(r" & %s \\[-1pt]" % " & ".join(stds))
        # Troisieme ligne : le p corrige, centre sous chaque paire de colonnes.
        ps = []
        for cat in ("Books", "Movies_and_TV"):
            for m in ("recall@20", "ndcg@20"):
                p_h, _sig = tests.get((algo, cat, m), (None, False))
                texte = ("$p=$%s" % format_p(p_h)) if p_h is not None else ""
                ps.append(r"\multicolumn{2}{c}{\tiny %s}" % texte)
        a(r" & %s \\" % " & ".join(ps))
    a(r"\bottomrule")
    a(r"\end{tabular}")
    a(r"\end{table}")
    os.makedirs(os.path.dirname(TEX), exist_ok=True)
    io.open(TEX, "w", encoding="utf-8").write("\n".join(t) + "\n")
    if os.path.exists(CHIFFRES):
        s = io.open(CHIFFRES, encoding="utf-8").read()
        # Retirer les definitions precedentes de ce script : sans quoi elles
        # s'empilent et LaTeX garde la premiere, donc la plus ancienne.
        #
        # La comparaison porte sur le nom entier. Un filtre par sous-chaine,
        # « Ndcg} » par exemple, emportait aussi les macros des autres scripts
        # dont le nom finit pareil : \avalEcartNormNdcg, ecrit par
        # downstream_macros.py, disparaissait sans un mot et l'article ne
        # compilait plus.
        noms = set("\\" + n for n in MIENNES)
        s = "\n".join(l for l in s.splitlines()
                      if not (l.startswith(r"\newcommand")
                              and l.split("{")[1].split("}")[0] in noms))
        s += ("\n\\newcommand{\\nbGrainesFace}{%d}\n\\newcommand{\\nbAlgosFace}{%d}\n"
              "\\newcommand{\\nbAlgosSansGrapheFace}{%d}\n"
              % (max(n_graines) if n_graines else 0, n_algos, n_sans))
        # Combien de comparaisons sont tranchees, metrique par metrique, et
        # dans quel sens. Le texte ne discutait que le rappel, alors que le
        # NDCG departage une comparaison de plus.
        for m, suffixe in (("recall@20", "Recall"), ("ndcg@20", "Ndcg")):
            total = signif = pour_akg = 0
            for (algo, cat, metrique), (_p, sig) in tests.items():
                if metrique != m or algo not in ALGOS:
                    continue
                total += 1
                if not sig:
                    continue
                signif += 1
                va = cellule(runs.get((algo, "Amazon-KG-5core-" + cat), []), m)[0]
                vm = cellule(runs.get((algo, "M3KG-AKGsubset-" + cat), []), m)[0]
                if va is not None and vm is not None and va > vm:
                    pour_akg += 1
            s += ("\\newcommand{\\nbCompar%s}{%d}\n"
                  "\\newcommand{\\nbSignif%s}{%d}\n"
                  "\\newcommand{\\nbNonSignif%s}{%d}\n"
                  "\\newcommand{\\nbSignifAkg%s}{%d}\n"
                  % (suffixe, total, suffixe, signif, suffixe, total - signif,
                     suffixe, pour_akg))
        # Combien de modeles a graphe battent la meilleure ligne de base sans
        # graphe, en leur accordant leur meilleur des deux graphes. Ecrit par
        # categorie : c'est la mesure de ce que le graphe apporte ici.
        for cat, suffixe in (("Books", "Books"), ("Movies_and_TV", "Movies")):
            if cat not in plancher:
                continue
            seuil, nom = plancher[cat]
            battent, meilleur_kg, nom_kg = 0, 0.0, ""
            for algo in ALGOS:
                v_algo = max(
                    (cellule(runs.get((algo, prefixe + cat), []), "recall@20")[0] or 0.0)
                    for prefixe in ("Amazon-KG-5core-", "M3KG-AKGsubset-"))
                if v_algo > seuil:
                    battent += 1
                if v_algo > meilleur_kg:
                    meilleur_kg, nom_kg = v_algo, algo
            # Ecart signe : positif quand le modele sans graphe est devant. Il
            # remplace une simple marge, qui n'aurait aucun sens le jour ou plus
            # aucun modele a graphe ne depasse le plancher.
            ecart = seuil - meilleur_kg
            s += ("\\newcommand{\\plancherSansGraphe%s}{%.4f}\n"
                  "\\newcommand{\\plancherModele%s}{%s}\n"
                  "\\newcommand{\\nbBattentPlancher%s}{%d}\n"
                  "\\newcommand{\\meilleurKg%s}{%s}\n"
                  "\\newcommand{\\meilleurKgValeur%s}{%.4f}\n"
                  "\\newcommand{\\avancePlancher%s}{%.4f}\n"
                  "\\newcommand{\\avancePlancherRel%s}{%.0f}\n"
                  % (suffixe, seuil, suffixe, nom, suffixe, battent,
                     suffixe, nom_kg, suffixe, meilleur_kg, suffixe, ecart,
                     suffixe, 100.0 * ecart / meilleur_kg if meilleur_kg else 0.0))
        io.open(CHIFFRES, "w", encoding="utf-8").write(s)
    print("ecrit %s : %d algos avec resultats M3KG, graines %s" % (TEX, n_algos, sorted(n_graines)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
