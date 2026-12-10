# -*- coding: utf-8 -*-
r"""Ecrase les macros que generate_tables.py a calculees sur la MAUVAISE version.

LE DEFAUT. `generate_tables.py` n'a pas d'option `--archives` : il lit
`archives/zenodo`, qui est une JONCTION GELEE vers `v1.1/zenodo`. Les macros
qu'il produit decrivent donc v1.1. Constate le 10/12/2026 : le papier annonce
325 538 912 triplets quand l'archive v1.2 deposee en annonce 325 567 495, soit
28 583 de moins. Le nombre de produits, lui, coincide : entre v1.1 et v1.2
seule la normalisation a bouge, pas l'ensemble des produits.

CE QUE FAIT CE MODULE. Il lit le README DEPOSE dans v1.2/zenodo, qui est la
piece de reference pour ce qu'on revendique, verifie que la somme de ses 33
lignes de categories redonne bien son propre total annonce -- sinon il refuse
d'ecrire -- et emet des `\renewcommand` pour les seules macros concernees.

OU CA SE CHARGE. `tables/v12_numbers.tex` est appele par `main_reduit.tex`
SEULEMENT, juste apres `tables/numbers.tex`. La version longue `main.tex` n'y
touche pas et reste rigoureusement inchangee, comme l'auteur l'a demande.

CE N'EST QU'UN RELAIS. Le correctif propre est de relancer la chaine complete
sur `D:\Amazon-M3KG\v1.2\zenodo` au lieu de la jonction, ce qui deplacera
peut-etre d'autres nombres et demandera une validation de l'auteur. A faire
avant le 17/12. D'ici la, ce fichier garantit que le resume, l'introduction et
la section 5 annoncent le chiffre de l'archive qu'on depose.

    python v12_numbers.py
"""
import io
import os
import re
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
ARCHIVE = r"D:\Amazon-M3KG\v1.2\zenodo"
README = os.path.join(ARCHIVE, "README.md")
SORTIE = os.path.join(RACINE, "tables", "v12_numbers.tex")

# Les macros a ecraser, et la colonne du tableau du README qui les porte.
# aretesItemAttribut vaut le meme total que nbTriplets dans la chaine
# actuelle : c'est le nombre d'aretes produit-attribut, donc tous les triplets.
A_ECRASER = ("nbTriplets", "aretesItemAttribut")


def espace(n):
    """325567495 -> 325\\,567\\,495, la convention du papier."""
    s = str(n)
    bouts = []
    while len(s) > 3:
        bouts.insert(0, s[-3:])
        s = s[:-3]
    bouts.insert(0, s)
    return "\\,".join(bouts)


def main():
    if not os.path.exists(README):
        sys.exit("introuvable : %s" % README)
    s = io.open(README, encoding="utf-8").read()

    # le total annonce en tete du README
    m = re.search(r"([0-9,]+) products, ([0-9,]+) triples", s)
    if not m:
        sys.exit("le README ne porte pas son total en tete, je n'ecris rien")
    annonce_prod = int(m.group(1).replace(",", ""))
    annonce_trip = int(m.group(2).replace(",", ""))

    # la somme de ses lignes de categories
    lignes = []
    for l in s.split("\n"):
        if l.startswith("|") and l.count("|") >= 5:
            c = [x.strip() for x in l.strip("|").split("|")]
            if (len(c) >= 3 and re.match(r"^[0-9,]+$", c[1] or "")
                    and re.match(r"^[0-9,]+$", c[2] or "")):
                lignes.append((c[0], int(c[1].replace(",", "")),
                               int(c[2].replace(",", ""))))
    somme_prod = sum(r[1] for r in lignes)
    somme_trip = sum(r[2] for r in lignes)

    print("README de %s" % ARCHIVE)
    print("  categories lues          : %d" % len(lignes))
    print("  annonce en tete          : %s produits, %s triplets"
          % (format(annonce_prod, ","), format(annonce_trip, ",")))
    print("  somme des categories     : %s produits, %s triplets"
          % (format(somme_prod, ","), format(somme_trip, ",")))

    # contre-epreuve : on refuse d'ecrire un total qu'on ne sait pas refaire
    if (somme_prod, somme_trip) != (annonce_prod, annonce_trip):
        sys.exit("la somme ne redonne pas le total annonce, je n'ecris rien")
    print("  controle                 : la somme redonne le total, on ecrit")

    t = ["% GENERE PAR paper/v12_numbers.py -- NE PAS EDITER A LA MAIN",
         "%",
         "% Ecrase les macros que generate_tables.py a calculees a travers la",
         "% jonction archives/zenodo, gelee sur v1.1. Valeurs ci-dessous lues",
         "% dans le README DEPOSE de v1.2, somme des {} categories verifiee.".format(len(lignes)),
         "% Charge par main_reduit.tex SEULEMENT : main.tex reste inchange.",
         ""]
    for nom in A_ECRASER:
        t.append("\\renewcommand{\\%s}{%s}" % (nom, espace(somme_trip)))
    io.open(SORTIE, "w", encoding="utf-8").write("\n".join(t) + "\n")
    print()
    print("ecrit %s" % SORTIE)
    for nom in A_ECRASER:
        print("  \\%-22s -> %s" % (nom, espace(somme_trip)))

    # --- le tableau des statistiques porte le total EN DUR dans sa ligne
    # Total, hors de toute macro : un \renewcommand ne l'atteint pas. On en
    # ecrit une copie corrigee, que seule la section 5 de main_reduit appelle.
    # Sans ca, page 14, le tableau annonce v1.1 et la prose v1.2.
    src = os.path.join(RACINE, "tables", "stats_short.tex")
    dst = os.path.join(RACINE, "tables", "stats_short_v12.tex")
    s2 = io.open(src, encoding="utf-8").read()
    ancien = espace(325538912)
    if ancien not in s2:
        print()
        print("stats_short.tex ne porte plus le total de v1.1, rien a corriger")
        return
    s2 = s2.replace(ancien, espace(somme_trip))
    s2 = s2.replace(
        "% GENERE PAR paper/generate_tables.py -- NE PAS EDITER A LA MAIN",
        "% COPIE CORRIGEE, ECRITE PAR paper/v12_numbers.py -- NE PAS EDITER\n"
        "% Identique a tables/stats_short.tex, sauf le total de la ligne Total,\n"
        "% que generate_tables.py avait calcule sur v1.1 a travers la jonction.\n"
        "% Appelee par sections/05_statistics_reduit.tex seulement.")
    io.open(dst, "w", encoding="utf-8").write(s2)
    print()
    print("ecrit %s" % dst)
    print("  ligne Total : %s -> %s" % (ancien, espace(somme_trip)))


if __name__ == "__main__":
    main()
