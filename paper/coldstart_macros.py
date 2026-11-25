#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Macros et tableau du cold-start item, depuis results/coldstart_<CAT>.json.

C'est le cadre ou la ressource doit servir : le 5-core ne retient qu'une
fraction des items que le graphe decrit, donc l'essentiel de ce qui est publie
ne vaut que pour des items qu'aucune interaction n'atteint. Un item froid ne
peut etre classe que par son contenu, et la question est de savoir si le
graphe ajoute quelque chose au texte et a l'image plutot que de les repeter.

    python coldstart_macros.py
"""
import glob
import io
import json
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RACINE not in sys.path:
    sys.path.insert(0, RACINE)
import chemins  # noqa: E402
EXP = chemins.resultats_exp()
TEX = os.path.join(RACINE, "paper", "tables", "coldstart.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")
LIBELLE = {"random": "Random order", "graph": "Graph alone",
           "text": "Text alone", "image": "Image alone",
           "graph+text": "Graph $+$ text", "graph+image": "Graph $+$ image",
           "text+image": "Text $+$ image",
           "graph+text+image": "All three"}
# Du plus faible au plus fort, de sorte que la table se lise sans commentaire :
# les signaux seuls, puis les paires, puis les trois.
ORDRE = ["random", "image", "graph", "text", "text+image", "graph+image",
         "graph+text", "graph+text+image"]


def joli(nom):
    return nom.replace("_and_", " \\& ").replace("_", " ")


def milliers(n):
    return "{:,}".format(int(n)).replace(",", "\\,")


def formate_p(p):
    """Le contenu du p, SANS delimiteurs mathematiques : le texte ecrit
    $p=\\froidP{}$, et des dollars ici imbriqueraient le mode mathematique."""
    if p is None:
        return "---"
    if p < 1e-4:
        e, v = 0, p
        while v < 1:
            v *= 10
            e += 1
        return "10^{-%d}" % e
    return "%.3f" % p


def main():
    fichiers = sorted(glob.glob(os.path.join(EXP, "coldstart_*.json")))
    if not fichiers:
        sys.exit("aucun resultat de cold-start dans %s" % EXP)
    jeux = [json.load(io.open(f, encoding="utf-8")) for f in fichiers]
    jeux.sort(key=lambda d: -d["utilisateurs"])

    signaux = [s for s in ORDRE if any(s in d["scores"] for d in jeux)]
    t = [r"% GENERE PAR paper/coldstart_macros.py -- NE PAS EDITER A LA MAIN",
         r"\begin{table}[tb]", r"\centering",
         r"\caption{Item cold-start: items taken out of training entirely, "
         r"ranked for each user from content alone. A user is the mean of the "
         r"warm items they touched, a candidate is scored by cosine with it, "
         r"and the scores of several modalities are standardised per user "
         r"before being summed. Popularity is not a baseline here: a cold item "
         r"has no interaction and popularity assigns it nothing, which is the "
         r"difficulty. Last column: the paired Wilcoxon of the full "
         r"combination against the best single modality, over users, "
         r"Holm-corrected.}",
         r"\label{tab:coldstart}", r"\small",
         r"\begin{tabular}{l" + "rr" * len(jeux) + "}", r"\toprule",
         " & " + " & ".join(r"\multicolumn{2}{c}{%s}" % joli(d["categorie"])
                            for d in jeux) + r" \\"]
    t.append(" ".join(r"\cmidrule(lr){%d-%d}" % (2 + 2 * i, 3 + 2 * i)
                      for i in range(len(jeux))))
    t.append("Signal & " + " & ".join(["R@20 & N@20"] * len(jeux)) + r" \\")
    t.append(r"\midrule")
    meilleur = {}
    for d in jeux:
        seuls = [(s, d["scores"][s]["recall@20"]) for s in ("graph", "text", "image")
                 if s in d["scores"]]
        meilleur[d["categorie"]] = max(seuls, key=lambda x: x[1])[0] if seuls else None
    for s in signaux:
        cellules = []
        for d in jeux:
            v = d["scores"].get(s)
            if v is None:
                cellules.append("--- & ---")
                continue
            r, n = "%.4f" % v["recall@20"], "%.4f" % v["ndcg@20"]
            if s.count("+") >= 1 and len(s.split("+")) == len(d["modalites"]):
                r, n = r"\textbf{%s}" % r, r"\textbf{%s}" % n
            cellules.append("%s & %s" % (r, n))
        t.append("%s & %s \\\\" % (LIBELLE.get(s, s), " & ".join(cellules)))
        if s == "random":
            t.append(r"\midrule")
    t += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    os.makedirs(os.path.dirname(TEX), exist_ok=True)
    io.open(TEX, "w", encoding="utf-8").write("\n".join(t) + "\n")

    ref = jeux[0]
    complet = "+".join(ref["modalites"])
    sc = ref["scores"]
    base = meilleur[ref["categorie"]]
    test = None
    for x in ref.get("tests_apparies", []):
        if x["combinaison"] == complet and x["metrique"] == "recall@20":
            test = x
    macros = [
        ("nbCatFroid", "%d" % len(jeux)),
        ("catFroid", joli(ref["categorie"])),
        ("itemsFroids", milliers(ref["items_froids"])),
        ("usersFroid", milliers(ref["utilisateurs"])),
        ("froidHasard", "%.4f" % sc["random"]["recall@20"]),
        ("froidMeilleurSeul", LIBELLE.get(base, base).lower()),
        ("froidMeilleurSeulVal", "%.4f" % sc[base]["recall@20"]),
        ("froidComplet", "%.4f" % sc[complet]["recall@20"]),
        ("froidGraphe", "%.4f" % sc["graph"]["recall@20"]),
        ("froidTexte", "%.4f" % sc["text"]["recall@20"]),
        ("froidGain", "%+.4f" % (sc[complet]["recall@20"] - sc[base]["recall@20"])),
        ("froidGainPct", "%.0f" % (100 * (sc[complet]["recall@20"]
                                          / sc[base]["recall@20"] - 1))),
        ("froidP", formate_p(test["p_holm"] if test else None)),
        ("froidGagnants", "%s/%s" % (milliers(test["gagnants"]) if test else "0",
                                     milliers(test["gagnants"] + test["perdants"])
                                     if test else "0")),
        ("nbModalitesFroid", "%d" % len(ref["modalites"])),
    ]
    # Ce que chaque modalite ajoute a la MEME base, pour que les deux apports
    # soient comparables : c'est l'asymetrie qui porte l'argument d'une
    # ressource a graphe, et non le total.
    for comb, nom_macro in (("graph+text", "froidApportGraphe"),
                            ("text+image", "froidApportImage")):
        for x in ref.get("tests_apparies", []):
            if x["combinaison"] == comb and x["metrique"] == "recall@20":
                macros.append((nom_macro, "%+.4f" % x["ecart"]))
                macros.append((nom_macro + "P", formate_p(x["p_holm"])))
    if "image" in sc:
        macros.append(("froidImage", "%.4f" % sc["image"]["recall@20"]))
        macros.append(("froidTexteImage", "%.4f" % sc["text+image"]["recall@20"]))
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

    for d in jeux:
        print("%s : %d items froids, %d utilisateurs, modalites %s"
              % (d["categorie"], d["items_froids"], d["utilisateurs"],
                 ", ".join(d["modalites"])))
        for s in signaux:
            v = d["scores"].get(s)
            if v:
                print("    %-18s R@20 %.4f  N@20 %.4f"
                      % (s, v["recall@20"], v["ndcg@20"]))
    print("\necrit : %s et %d macros" % (TEX, len(macros)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
