#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Compare le contenu d un depot Zenodo au paquet local, avant publication.

Pour chaque fichier du paquet : present cote Zenodo ? meme taille ? meme
somme MD5 ? Signale aussi les fichiers presents la-bas et absents ici.

    set ZENODO_TOKEN=...
    python zenodo_verify.py --deposition 22898760
"""
import argparse
import hashlib
import io
import json
import os
import sys

import requests

ICI = os.path.dirname(os.path.abspath(__file__))
PAQUET = os.path.join(ICI, "archives", "zenodo")


def md5(chemin, bloc=1 << 24):
    h = hashlib.md5()
    with open(chemin, "rb") as f:
        for morceau in iter(lambda: f.read(bloc), b""):
            h.update(morceau)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--deposition", type=int, required=True)
    ap.add_argument("--sandbox", action="store_true")
    ap.add_argument("--paquet", default=PAQUET)
    args = ap.parse_args()

    jeton = os.environ.get("ZENODO_TOKEN")
    if not jeton:
        sys.exit("ZENODO_TOKEN absent de l environnement")
    base = "https://sandbox.zenodo.org/api" if args.sandbox else "https://zenodo.org/api"
    s = requests.Session()
    s.headers["Authorization"] = "Bearer " + jeton

    r = s.get("%s/deposit/depositions/%d" % (base, args.deposition))
    if r.status_code >= 400:
        sys.exit("depot inaccessible (HTTP %d) : %s" % (r.status_code, r.text[:300]))
    dep = r.json()
    meta = dep.get("metadata", {})
    print("depot %d  %s" % (dep["id"], "PUBLIE" if dep.get("submitted") else "brouillon"))
    print("  titre    : %s" % meta.get("title", "")[:90])
    print("  auteurs  : %s" % ", ".join(c.get("name", "") for c in meta.get("creators", [])))
    print("  licence  : %s | acces : %s | version : %s"
          % (meta.get("license"), meta.get("access_right"), meta.get("version")))
    print("  DOI      : %s" % (meta.get("prereserve_doi", {}).get("doi") or meta.get("doi") or "?"))

    r = s.get("%s/deposit/depositions/%d/files" % (base, args.deposition))
    r.raise_for_status()
    distants = {f["filename"]: f for f in r.json()}

    locaux = sorted(f for f in os.listdir(args.paquet)
                    if f != "zenodo_metadata.json" and not f.endswith(".part"))
    manquants, differents, total = [], [], 0
    print("\n%-46s %10s  etat" % ("fichier", "taille"))
    for nom in locaux:
        chemin = os.path.join(args.paquet, nom)
        taille = os.path.getsize(chemin)
        total += taille
        d = distants.get(nom)
        if d is None:
            etat = "ABSENT du depot"
            manquants.append(nom)
        elif d.get("filesize") != taille:
            etat = "TAILLE DIFFERENTE (%d la-bas)" % d.get("filesize", -1)
            differents.append(nom)
        elif d.get("checksum", "").replace("md5:", "") != md5(chemin):
            etat = "SOMME MD5 DIFFERENTE"
            differents.append(nom)
        else:
            etat = "ok"
        print("%-46s %7.2f GB  %s" % (nom, taille / 1e9, etat))

    en_trop = sorted(set(distants) - set(locaux))
    if en_trop:
        print("\nfichiers presents cote Zenodo et absents du paquet : %s" % ", ".join(en_trop))
    print("\n%d fichiers, %.1f GB ; %d absents, %d differents"
          % (len(locaux), total / 1e9, len(manquants), len(differents)))
    if not manquants and not differents and not en_trop:
        print("depot conforme au paquet local ; la publication peut se faire sur le site.")
    return 1 if (manquants or differents) else 0


if __name__ == "__main__":
    sys.exit(main())
