#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Assemble la version 1.0.0 complete dans v1.2/zenodo, a partir de la v1.1 gelee.

L'article decrit une seule version du jeu. Pour que ce soit verifiable et non
pas affirme, la version decrite doit exister en un seul endroit, complete :
les 34 archives et les fichiers de metadonnees, pas un delta par-dessus la
precedente. Les categories corrigees sont deja dans v1.2/zenodo -- ecrites par
corriger_v12.py -- et ce script ne les touche pas ; il apporte les autres,
telles quelles, et refait les sommes.

Pour chaque fichier repris de la v1.1, la somme SHA-256 de la copie est
comparee a celle publiee dans le SHA256SUMS.txt de la v1.1 : une reprise n'est
acceptee que si elle est identique a l'octet. Le script ecrit ensuite le
SHA256SUMS.txt de la nouvelle version, et dit lesquels de ses fichiers
diffe-rent de la v1.1 -- ce doit etre exactement les fichiers corriges.

    python completer_v12.py
    python completer_v12.py --simuler
"""
import argparse
import hashlib
import io
import os
import shutil
import sys
import time

RACINE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(RACINE, "archives", "zenodo")          # jonction vers v1.1
V12 = os.path.normpath(os.path.join(RACINE, os.pardir, os.pardir, "v1.2"))
SOMMES = "SHA256SUMS.txt"
BLOC = 1 << 24

# Fichiers que la v1.2 prend ailleurs que dans la v1.1, parce qu'ils ont ete
# regeneres : (nom publie, chemin source).
REGENERES = [
    ("full_vocabulary.md", os.path.join(V12, "out", "full_vocabulary.md")),
    ("Amazon-M3KG_supplement.pdf", os.path.join(RACINE, "paper", "Amazon-M3KG_supplement.pdf")),
]


def sha256(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as fh:
        while True:
            b = fh.read(BLOC)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def humain(n):
    for u in ("o", "Kio", "Mio", "Gio", "Tio"):
        if n < 1024 or u == "Tio":
            return "%.2f %s" % (n, u)
        n /= 1024.0


def lire_sommes(rep):
    chemin = os.path.join(rep, SOMMES)
    out = {}
    if not os.path.exists(chemin):
        return out
    with io.open(chemin, encoding="utf-8") as fh:
        for ligne in fh:
            ligne = ligne.strip()
            if not ligne:
                continue
            p = ligne.split(None, 1)
            if len(p) == 2:
                out[p[1].strip().lstrip("*")] = p[0].lower()
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--source", default=SOURCE)
    ap.add_argument("--sortie", default=os.path.join(V12, "zenodo"))
    ap.add_argument("--simuler", action="store_true")
    args = ap.parse_args()

    source = os.path.abspath(args.source)
    sortie = os.path.abspath(args.sortie)
    if not os.path.isdir(source):
        raise SystemExit("source introuvable : %s" % source)
    attendu = lire_sommes(source)
    if not attendu:
        raise SystemExit("pas de %s dans %s : on ne copie pas sans pouvoir verifier"
                         % (SOMMES, source))

    noms = sorted(n for n in os.listdir(source)
                  if os.path.isfile(os.path.join(source, n)) and n != SOMMES)
    deja = set(os.listdir(sortie)) if os.path.isdir(sortie) else set()
    regenere = dict(REGENERES)

    a_reprendre = [n for n in noms if n not in deja and n not in regenere]
    total = sum(os.path.getsize(os.path.join(source, n)) for n in a_reprendre)
    libre = shutil.disk_usage(source if not os.path.isdir(sortie) else sortie).free
    print(u"source : %s" % source)
    print(u"sortie : %s" % sortie)
    print(u"")
    print(u"%d fichiers dans la v1.1" % len(noms))
    print(u"  deja dans la v1.2 (corriges)      : %d  %s"
          % (len([n for n in noms if n in deja]),
             ", ".join(sorted(n for n in noms if n in deja)) or u"-"))
    print(u"  repris des sorties regenerees     : %d  %s"
          % (len(regenere), ", ".join(sorted(regenere))))
    print(u"  a reprendre tels quels            : %d  (%s)"
          % (len(a_reprendre), humain(total)))
    print(u"  place libre                       : %s" % humain(libre))
    print(u"")
    if libre < total * 1.02 and not args.simuler:
        raise SystemExit("place insuffisante : %s requis" % humain(total * 1.02))

    for nom, chemin in REGENERES:
        if not os.path.exists(chemin):
            raise SystemExit("regenere manquant : %s\nIl doit exister avant d'assembler." % chemin)

    if not args.simuler and not os.path.isdir(sortie):
        os.makedirs(sortie)

    # --- reprise verifiee ---------------------------------------------------
    repris, refuses = 0, []
    for i, nom in enumerate(a_reprendre, 1):
        src = os.path.join(source, nom)
        dst = os.path.join(sortie, nom)
        taille = os.path.getsize(src)
        if args.simuler:
            print(u"[%2d/%d] %-42s a reprendre (%s)" % (i, len(a_reprendre), nom, humain(taille)))
            continue
        t0 = time.time()
        shutil.copyfile(src, dst)
        shutil.copystat(src, dst)
        obtenu = sha256(dst)
        ref = attendu.get(nom)
        if ref is None:
            etat = u"sans somme publiee"
        elif obtenu == ref:
            etat = u"somme OK"
        else:
            etat = u"SOMME FAUSSE"
            refuses.append(nom)
        dt = time.time() - t0
        print(u"[%2d/%d] %-42s %10s  %-18s %.0f s"
              % (i, len(a_reprendre), nom, humain(taille), etat, dt))
        repris += 1

    if refuses:
        print(u"")
        print(u"ECHEC : %d fichiers copies ne correspondent pas a la v1.1 :" % len(refuses))
        for n in refuses:
            print(u"  %s" % n)
        return 1

    # --- les regeneres ------------------------------------------------------
    for nom, chemin in REGENERES:
        if args.simuler:
            print(u"       %-42s depuis %s" % (nom, chemin))
            continue
        shutil.copyfile(chemin, os.path.join(sortie, nom))
        print(u"       %-42s depuis %s" % (nom, chemin))

    if args.simuler:
        print(u"")
        print(u"(simulation : rien n'a ete ecrit)")
        return 0

    # --- sommes de la nouvelle version, et ce qui diffe-re de la v1.1 -------
    print(u"")
    print(u"calcul des sommes de la version assemblee...")
    lignes, differents, identiques = [], [], 0
    for nom in sorted(os.listdir(sortie)):
        chemin = os.path.join(sortie, nom)
        if not os.path.isfile(chemin) or nom == SOMMES:
            continue
        s = sha256(chemin)
        lignes.append(u"%s  %s" % (s, nom))
        ref = attendu.get(nom)
        if ref is None:
            continue
        if s == ref:
            identiques += 1
        else:
            differents.append(nom)
    with io.open(os.path.join(sortie, SOMMES), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(u"\n".join(lignes) + u"\n")

    print(u"")
    print(u"%d fichiers dans la version assemblee" % len(lignes))
    print(u"  identiques a la v1.1 : %d" % identiques)
    print(u"  differents           : %d" % len(differents))
    for n in differents:
        print(u"    %s" % n)
    print(u"")
    print(u"ecrit : %s" % os.path.join(sortie, SOMMES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
