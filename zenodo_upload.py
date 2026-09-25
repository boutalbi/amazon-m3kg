#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Envoie le paquet archives/zenodo/ dans un depot Zenodo (brouillon, jamais publie ici).

Le jeton d acces personnel (scopes deposit:write, deposit:actions) est lu dans
la variable d environnement ZENODO_TOKEN ; il ne passe jamais en argument ni
dans un fichier. La publication reste un geste manuel sur le site : ce script
cree ou complete un brouillon, pose les metadonnees et televerse les fichiers,
en sautant ceux deja presents avec la meme taille et la meme somme (reprise
possible apres une coupure).

    set ZENODO_TOKEN=...                       (Windows)   /  export ZENODO_TOKEN=...
    python zenodo_upload.py --sandbox           premier essai sur sandbox.zenodo.org
    python zenodo_upload.py                     depot reel : cree le brouillon, affiche l id et le DOI reserve
    python zenodo_upload.py --deposition 1234   reprend un brouillon existant

Le DOI reserve est affiche des la creation du brouillon : il peut etre mis
dans l article avant la publication.
"""
import argparse
import hashlib
import io
import json
import os
import sys
import time

import requests

ICI = os.path.dirname(os.path.abspath(__file__))
PAQUET = os.path.join(ICI, "archives", "zenodo")


def md5(chemin, bloc=1 << 24):
    h = hashlib.md5()
    with open(chemin, "rb") as f:
        for morceau in iter(lambda: f.read(bloc), b""):
            h.update(morceau)
    return h.hexdigest()


class Lecteur(object):
    """Fichier lu par blocs avec affichage de la progression (requests accepte un iterable)."""
    def __init__(self, chemin):
        self.chemin, self.taille, self.lu = chemin, os.path.getsize(chemin), 0
        self.debut = time.time()

    def __iter__(self):
        with open(self.chemin, "rb") as f:
            for morceau in iter(lambda: f.read(1 << 20), b""):
                self.lu += len(morceau)
                if self.lu % (1 << 28) < (1 << 20) or self.lu == self.taille:
                    debit = self.lu / max(time.time() - self.debut, 1e-3) / 1e6
                    sys.stdout.write("\r    %5.1f%%  %6.1f MB/s" % (100.0 * self.lu / self.taille, debit))
                    sys.stdout.flush()
                yield morceau
        sys.stdout.write("\n")

    def __len__(self):
        return self.taille


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sandbox", action="store_true", help="utiliser sandbox.zenodo.org")
    ap.add_argument("--deposition", type=int, help="id d un brouillon existant a completer")
    ap.add_argument("--paquet", default=PAQUET)
    ap.add_argument("--seulement", nargs="*", help="noms de fichiers a envoyer (defaut : tous)")
    args = ap.parse_args()

    jeton = os.environ.get("ZENODO_TOKEN")
    if not jeton:
        sys.exit("ZENODO_TOKEN absent de l environnement")
    base = "https://sandbox.zenodo.org/api" if args.sandbox else "https://zenodo.org/api"
    s = requests.Session()
    s.headers["Authorization"] = "Bearer " + jeton

    meta = json.load(io.open(os.path.join(args.paquet, "zenodo_metadata.json"), encoding="utf-8"))
    if "LASTNAME" in json.dumps(meta):
        sys.exit("zenodo_metadata.json : completer les auteurs (creators) avant l envoi")

    # 0. le jeton est-il valable sur CE serveur ?
    r = s.get("%s/deposit/depositions" % base, params={"size": 1})
    if r.status_code in (401, 403):
        hote = "sandbox.zenodo.org" if args.sandbox else "zenodo.org"
        sys.exit(
            "jeton refuse par %s (HTTP %d).\n"
            "  - les comptes zenodo.org et sandbox.zenodo.org sont SEPARES :\n"
            "    un jeton cree sur l un ne vaut pas sur l autre ;\n"
            "  - le jeton doit porter les droits deposit:write et deposit:actions ;\n"
            "  - l adresse du compte doit etre confirmee.\n"
            "  Creer le jeton sur https://%s/account/settings/applications/tokens/new/"
            % (hote, r.status_code, hote))
    r.raise_for_status()

    # 1. brouillon
    if args.deposition:
        r = s.get("%s/deposit/depositions/%d" % (base, args.deposition))
    else:
        r = s.post("%s/deposit/depositions" % base, json={})
    if r.status_code >= 400:
        sys.exit("creation du brouillon refusee (HTTP %d) : %s" % (r.status_code, r.text[:400]))
    dep = r.json()
    print("depot %d  DOI reserve : %s" % (dep["id"], dep["metadata"].get("prereserve_doi", {}).get("doi", "?")))

    # 2. metadonnees
    r = s.put("%s/deposit/depositions/%d" % (base, dep["id"]), json=meta)
    if r.status_code >= 400:
        sys.exit("metadonnees refusees : %s" % r.text[:800])
    dep = r.json()
    bucket = dep["links"]["bucket"]

    # 3. fichiers, en sautant ceux deja envoyes (meme taille et meme md5)
    r = s.get("%s/deposit/depositions/%d/files" % (base, dep["id"]))
    r.raise_for_status()
    presents = {f["filename"]: f for f in r.json()}
    noms = args.seulement or sorted(
        (f for f in os.listdir(args.paquet)
         if f != "zenodo_metadata.json" and not f.endswith(".part")),
        key=lambda f: os.path.getsize(os.path.join(args.paquet, f)))
    for nom in noms:
        chemin = os.path.join(args.paquet, nom)
        taille = os.path.getsize(chemin)
        if nom in presents and presents[nom].get("filesize") == taille:
            if presents[nom].get("checksum", "").replace("md5:", "") == md5(chemin):
                print("  deja envoye  %s" % nom)
                continue
            print("  different, renvoi  %s" % nom)
        print("  envoi  %-45s %8.2f GB" % (nom, taille / 1e9))
        somme = md5(chemin)
        rep = None

        def deja_la():
            """Le fichier est-il en place cote Zenodo, avec la bonne somme ?"""
            try:
                q = s.get("%s/deposit/depositions/%d/files" % (base, dep["id"]), timeout=120)
                for f in q.json() if q.status_code < 400 else []:
                    if f["filename"] == nom and f.get("checksum", "").replace("md5:", "") == somme:
                        return True
            except requests.RequestException:
                pass
            return False

        for essai in range(1, 9):
            try:
                envoi = requests.Session()
                envoi.headers["Authorization"] = s.headers["Authorization"]
                envoi.headers["Connection"] = "close"
                r = envoi.put("%s/%s" % (bucket, nom), data=Lecteur(chemin), timeout=(30, 600))
                if r.status_code < 400:
                    rep = r.json()
                    break
                print("    HTTP %d : %s" % (r.status_code, r.text[:160].replace("\n", " ")))
            except requests.RequestException as e:
                print("    coupure : %s" % str(e)[:160])
            # coupure ou erreur HTTP : le fichier est peut-etre arrive quand meme
            # (un 502 apres 100 % vient souvent d un delai cote passerelle)
            print("    verification cote Zenodo...")
            time.sleep(20)
            if deja_la():
                print("    arrive intact, on continue")
                rep = {"checksum": "md5:" + somme}
                break
            attente = min(30 * essai, 300)
            print("    nouvel essai dans %d s (%d/8)" % (attente, essai))
            time.sleep(attente)
        if rep is None:
            sys.exit("abandon sur %s -- relancer avec --deposition %d" % (nom, dep["id"]))
        if rep.get("checksum", "").replace("md5:", "") != somme:
            sys.exit("somme md5 differente apres envoi pour %s" % nom)
    print("termine : brouillon %s (publication manuelle sur le site)" % dep["links"]["html"])


if __name__ == "__main__":
    sys.exit(main())
