#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Statistiques des quatre graphes du face-a-face (Amazon-KG v2.0 / M3KG,
Books / Movies), calculees sur les fichiers RecBole de M3KG_vs_AmazonKG.
Ecrit paper/tables/head_to_head_stats.tex (supplement) et des macros dans
numbers.tex (\akgTriplesBooks, \mkgTriplesBooks, ... \akgTppMovies ...)."""
import io
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RACINE not in sys.path:
    sys.path.insert(0, RACINE)
import chemins  # noqa: E402
EXP = chemins.jeux_exp()
TEX = os.path.join(RACINE, "paper", "tables", "head_to_head_stats.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")
JEUX = [("Amazon-KG-5core-Books", "akg", "Books", "Amazon-KG v2.0"),
        ("M3KG-AKGsubset-Books", "mkg", "Books", "\\resourcename"),
        ("Amazon-KG-5core-Movies_and_TV", "akg", "Movies", "Amazon-KG v2.0"),
        ("M3KG-AKGsubset-Movies_and_TV", "mkg", "Movies", "\\resourcename")]


def stats(d):
    H, R, E, n = {}, set(), set(), 0
    for l in io.open("%s/%s/%s.kg" % (EXP, d, d), encoding="utf-8"):
        if l.startswith("head_id"):
            continue
        h, r, t = l.rstrip("\n").split("\t")
        H[h] = H.get(h, 0) + 1
        R.add(r)
        E.add(h)
        E.add(t)
        n += 1
    link = {}
    for l in io.open("%s/%s/%s.link" % (EXP, d, d), encoding="utf-8"):
        if l.startswith("item_id"):
            continue
        i, e = l.rstrip("\n").split("\t")
        link[i] = e
    lies = [i for i, e in link.items() if e in H]
    return {"triples": n, "relations": len(R), "entities": len(E), "items": len(link),
            "linked": len(lies), "tpp": sum(H[link[i]] for i in lies) / max(1, len(lies))}


def f(x):
    return "{:,}".format(x).replace(",", r"\,")


def main():
    S = {d: stats(d) for d, *_ in JEUX}
    t = [r"% GENERE PAR paper/head_to_head_stats.py -- NE PAS EDITER A LA MAIN",
         r"\begin{table}[t]", r"\centering",
         r"\caption{The four graphs of the head-to-head: Amazon-KG v2.0 and \resourcename{} "
         r"rebuilt on the same items. Triples per item count only triples whose head is an "
         r"item; Amazon-KG also carries triples between intermediate entities.}",
         r"\label{tab:faceaface_stats}", r"\small", r"\begin{tabular}{llrrrrr}", r"\toprule",
         r"Category & Graph & Triples & Relations & Entities & Items with $\geq 1$ triple & Triples/item \\", r"\midrule"]
    for d, pref, cat, nom in JEUX:
        s = S[d]
        t.append(r"%s & %s & %s & %d & %s & %s (%.1f\%%) & %.2f \\" % (
            cat.replace("Movies", "Movies \\& TV"), nom, f(s["triples"]), s["relations"], f(s["entities"]),
            f(s["linked"]), 100 * s["linked"] / s["items"], s["tpp"]))
    t += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    io.open(TEX, "w", encoding="utf-8").write("\n".join(t) + "\n")
    if os.path.exists(CHIFFRES):
        s = io.open(CHIFFRES, encoding="utf-8").read()
        s = "\n".join(l for l in s.splitlines() if not any(k in l for k in ("akgT", "mkgT", "akgR", "mkgR", "akgL", "mkgL", "akgE", "mkgE", "ratioEnt", "ratioTri")))
        for d, pref, cat, _ in JEUX:
            v = S[d]
            s += ("\n\\newcommand{\\%sTriples%s}{%s}\n\\newcommand{\\%sTpp%s}{%.1f}\n\\newcommand{\\%sRel%s}{%d}\n\\newcommand{\\%sLinked%s}{%s}\n\\newcommand{\\%sEnt%s}{%s}"
                  % (pref, cat, "{:,}".format(v["triples"]).replace(",", r"\,"), pref, cat, v["tpp"], pref, cat, v["relations"],
                     pref, cat, "{:,}".format(v["linked"]).replace(",", r"\,"), pref, cat, "{:,}".format(v["entities"]).replace(",", r"\,")))
        # rapports Amazon-KG / M3KG, pour le texte
        for cat, da, dm in (("Books", "Amazon-KG-5core-Books", "M3KG-AKGsubset-Books"),
                            ("Movies", "Amazon-KG-5core-Movies_and_TV", "M3KG-AKGsubset-Movies_and_TV")):
            s += "\n\\newcommand{\\ratioEnt%s}{%.1f}\n\\newcommand{\\ratioTri%s}{%.1f}" % (
                cat, S[da]["entities"] / S[dm]["entities"], cat, S[da]["triples"] / S[dm]["triples"])
        io.open(CHIFFRES, "w", encoding="utf-8").write(s + "\n")
    for d in S:
        print(d, S[d])
    return 0


if __name__ == "__main__":
    sys.exit(main())
