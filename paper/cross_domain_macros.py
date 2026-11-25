#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Macros du banc d'essai cross-domain, depuis les resultats du depot.

Lit experiments/cross_domain/<paire>/entity_bridge.json -- la baseline sans
entrainement qui classe les items de la cible par le poids IDF des entites
partagees avec les items du source -- et le recouvrement d'entites mesure dans
out_final/overlap.json, pour ecrire les macros de la section 6.

    python cross_domain_macros.py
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
DEPOT = chemins.cross_domain()
OVERLAP = os.path.join(RACINE, "out_final", "overlap.json")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")


def joli(nom):
    return nom.replace("_and_", " \\& ").replace("_", " ")


def paire(source, cible):
    """« source -> cible », avec de vraies espaces autour de la fleche.

    Un tiret collant les deux noms donnait un bloc de quarante caracteres sans
    point de coupure, qui debordait la justification ; la fleche offre deux
    endroits ou couper et dit mieux le sens d'une paire source-cible.
    """
    return "%s $\\to$ %s" % (joli(source), joli(cible))


def main():
    lignes = []
    for p in sorted(glob.glob(os.path.join(DEPOT, "*", "entity_bridge.json"))):
        d = json.load(io.open(p, encoding="utf-8"))
        pop = d["recall@20_popularite"]
        lignes.append({
            "paire": d["pair"], "source": d["source"], "cible": d["target"],
            "graphe": d["recall@20_graphe"], "popularite": pop,
            "hasard": d["recall@20_hasard"],
            "ratio": d["recall@20_graphe"] / pop if pop else 0.0,
            "items": d["items_cible"],
            "froids": d["utilisateurs_evalues"],
        })
    if not lignes:
        sys.exit("aucun entity_bridge.json : lancer score_entity_bridge.py")

    # Le recouvrement d'entites de chaque paire, pour la comparaison qui compte.
    if os.path.exists(OVERLAP):
        ov = json.load(io.open(OVERLAP, encoding="utf-8"))["paires"]
        for r in lignes:
            cle = "%s|%s" % (r["source"], r["cible"])
            v = ov.get(cle) or ov.get("%s|%s" % (r["cible"], r["source"])) or {}
            r["jaccard"] = v.get("jaccard", 0.0)

    lignes.sort(key=lambda r: -r["ratio"])
    meilleure, pire = lignes[0], lignes[-1]
    # La paire au plus fort recouvrement d'entites, qui n'est pas la meilleure.
    par_recouvrement = max(lignes, key=lambda r: r.get("jaccard", 0.0))

    macros = [
        ("nbPairesCdr", "%d" % len(lignes)),
        ("nbFroidsCdr", "{:,}".format(lignes[0]["froids"]).replace(",", "\\,")),
        ("cdrRatioMin", "%.2f" % pire["ratio"]),
        ("cdrRatioMax", "%.2f" % meilleure["ratio"]),
        ("cdrPaireMax", paire(meilleure["source"], meilleure["cible"])),
        ("cdrPaireMin", paire(pire["source"], pire["cible"])),
        ("cdrPaireRecouvrementMax", paire(par_recouvrement["source"],
                                  par_recouvrement["cible"])),
        ("cdrJaccardRecouvrementMax", "%.1f" % (100 * par_recouvrement.get("jaccard", 0))),
        ("cdrRatioRecouvrementMax", "%.2f" % par_recouvrement["ratio"]),
    ]

    # Rang du ratio contre rang du recouvrement. A cinq points, la valeur de p
    # se compte sur les 120 permutations : l'approximation en t de scipy donne
    # un p quasi nul, ce qui serait faux a rapporter.
    from itertools import permutations
    rangs_ratio = sorted(range(len(lignes)), key=lambda i: lignes[i]["ratio"])
    rangs_jac = sorted(range(len(lignes)), key=lambda i: lignes[i].get("jaccard", 0.0))

    def rho(a, b):
        n = len(a)
        pos_a = {v: i for i, v in enumerate(a)}
        pos_b = {v: i for i, v in enumerate(b)}
        d2 = sum((pos_a[k] - pos_b[k]) ** 2 for k in pos_a)
        return 1 - 6.0 * d2 / (n * (n * n - 1))

    observe = rho(rangs_ratio, rangs_jac)
    base = list(range(len(lignes)))
    total = 0
    extremes = 0
    for perm in permutations(base):
        total += 1
        if abs(rho(base, list(perm))) >= abs(observe) - 1e-12:
            extremes += 1
    macros += [("cdrRho", "%.2f" % observe),
               ("cdrRhoP", "%.3f" % (extremes / float(total)))]

    # Le nom lu dans le fichier porte sa contre-oblique : sans elle la
    # comparaison echoue et les definitions s'empilent, LaTeX gardant la plus
    # ancienne.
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

    print("%-46s %8s %8s %8s %7s %9s" % ("paire", "graphe", "popul.", "hasard",
                                         "ratio", "jaccard"))
    for r in lignes:
        print("%-46s %8.4f %8.4f %8.4f %7.2f %8.1f%%"
              % (r["paire"], r["graphe"], r["popularite"], r["hasard"], r["ratio"],
                 100 * r.get("jaccard", 0)))
    print("\n%d macros ecrites dans %s" % (len(macros), CHIFFRES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
