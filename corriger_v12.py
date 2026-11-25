#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Corrections de classe A : reecrire un fichier publie sans toucher la source.

Une correction de classe A part des fichiers publies, les reecrit, et n'exige
rien d'autre -- ni les 32 Go de metadonnees Amazon, ni une reconstruction. Ce
script lit la v1.1 gelee, ecrit la v1.2 a cote, et prouve que ce qu'il n'a pas
voulu changer n'a pas change : pour chaque membre de l'archive hors correction,
la somme SHA-256 de la v1.2 doit etre egale a celle de la v1.1. C'est ce
controle, et non une relecture du code, qui garantit que les splits figes et
les interactions sont intacts.

Corrections disponibles :

  signaux   Retire du graphe les relations hasPopularity et hasRatingLevel.
            Ce sont des agregats calcules par Amazon sur TOUS les avis, y
            compris ceux qu'une experience placera dans son split de test :
            comme relations du graphe, elles laissent un modele lire le signal
            de test. La section 3 de l'article affirme qu'elles en sont
            exclues, et elles le sont partout sauf dans All_Beauty. Elles
            restent distribuees dans le .signal, qui est leur place.

    python corriger_v12.py --categorie All_Beauty --correction signaux
    python corriger_v12.py --categorie All_Beauty --correction signaux --simuler

Rien n'est ecrit avec --simuler ; le compte des lignes touchees est affiche.
"""
import argparse
import gzip
import hashlib
import io
import os
import shutil
import sys
import time
import zipfile

RACINE = os.path.dirname(os.path.abspath(__file__))
# La v1.1 gelee, vue a travers la jonction archives/zenodo.
SOURCE = os.path.join(RACINE, "archives", "zenodo")
# La v1.2 : deux niveaux au-dessus du depot, a cote de v1.1.
SORTIE_DEFAUT = os.path.normpath(os.path.join(RACINE, os.pardir, os.pardir, "v1.2"))

SIGNAUX = ("hasPopularity", "hasRatingLevel")
# Convention des exportateurs : une ligne est un commentaire si elle commence
# par un diese SUIVI D'UNE ESPACE. Un titre de produit commencant par un diese
# -- « #60 14inch TAPE IN HUMAN HAIR » -- reste donc une donnee.
COMMENTAIRE = "# "


def sha256_octets(donnees, bloc=1 << 20):
    h = hashlib.sha256()
    for i in range(0, len(donnees), bloc):
        h.update(donnees[i:i + bloc])
    return h.hexdigest()


def filtrer_kg(texte, retires):
    """Retire les lignes dont la relation est un signal, commentees ou non.

    Les deux lignes deja commentees -- produits dont le titre commence par
    « # » -- sont invisibles pour tout consommateur, mais elles sont dans le
    fichier : une v1.2 propre ne les garde pas non plus.
    """
    gardees = []
    for ligne in texte.split("\n"):
        corps = ligne[len(COMMENTAIRE):] if ligne.startswith(COMMENTAIRE) else ligne
        parts = corps.split("\t")
        if len(parts) >= 3 and parts[1] in SIGNAUX:
            retires.append(ligne)
            continue
        gardees.append(ligne)
    return "\n".join(gardees)


def filtrer_ntriples(texte, retires):
    """Retire les triplets de signal et les noeuds de valeur qu'ils laissent orphelins.

    Deux familles : les 94 triplets dont le predicat est un signal, et les 7
    declarations rdfs:label des noeuds de valeur -- « Niche (<10) »,
    « Average (3-3.9) » -- qui ne seraient plus relies a rien.
    """
    marques_predicat = tuple("relation/%s>" % s for s in SIGNAUX)
    marques_noeud = tuple("entity/%s/" % s for s in SIGNAUX)
    gardees = []
    for ligne in texte.split("\n"):
        if not ligne:
            gardees.append(ligne)
            continue
        parts = ligne.split(" ", 2)
        predicat = parts[1] if len(parts) >= 2 else ""
        sujet = parts[0] if parts else ""
        if predicat.endswith(marques_predicat) or any(m in sujet for m in marques_noeud):
            retires.append(ligne)
            continue
        gardees.append(ligne)
    return "\n".join(gardees)


def corriger(categorie, sortie, simuler):
    src = os.path.join(SOURCE, "%s.zip" % categorie)
    if not os.path.exists(src):
        raise SystemExit("introuvable : %s" % src)

    rep_zip = os.path.join(sortie, "zenodo")
    rep_diff = os.path.join(sortie, "diff")
    dst = os.path.join(rep_zip, "%s.zip" % categorie)
    journal = os.path.join(rep_diff, "%s_signaux.tsv" % categorie)

    retires_kg, retires_rec, retires_nt = [], [], []
    sommes_src, sommes_dst = {}, {}
    touches = set()

    tmp = dst + ".en_cours"
    if not simuler:
        for rep in (rep_zip, rep_diff):
            if not os.path.isdir(rep):
                os.makedirs(rep)

    zs = zipfile.ZipFile(src)
    zd = None
    if not simuler:
        zd = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, allowZip64=True)
    try:
        for info in zs.infolist():
            if info.is_dir():
                continue
            brut = zs.read(info.filename)
            sommes_src[info.filename] = sha256_octets(brut)
            nom = info.filename
            sortie_brute = brut

            if nom.endswith(".kg") and not nom.startswith("recbole/"):
                texte = brut.decode("utf-8")
                sortie_brute = filtrer_kg(texte, retires_kg).encode("utf-8")
                touches.add(nom)
            elif nom == "recbole/%s.kg" % categorie:
                texte = brut.decode("utf-8")
                sortie_brute = filtrer_kg(texte, retires_rec).encode("utf-8")
                touches.add(nom)
            elif nom.endswith(".nt.gz"):
                texte = gzip.GzipFile(fileobj=io.BytesIO(brut)).read().decode("utf-8")
                filtre = filtrer_ntriples(texte, retires_nt).encode("utf-8")
                tampon = io.BytesIO()
                # mtime=0 : le .gz ne doit pas dependre de l'heure de la
                # correction, pour que deux executions donnent le meme octet.
                g = gzip.GzipFile(fileobj=tampon, mode="wb", compresslevel=6, mtime=0)
                g.write(filtre)
                g.close()
                sortie_brute = tampon.getvalue()
                touches.add(nom)

            sommes_dst[nom] = sha256_octets(sortie_brute)
            if zd is not None:
                neuf = zipfile.ZipInfo(nom, date_time=info.date_time)
                neuf.compress_type = zipfile.ZIP_DEFLATED
                neuf.external_attr = info.external_attr
                zd.writestr(neuf, sortie_brute)
    finally:
        zs.close()
        if zd is not None:
            zd.close()

    # --- le controle qui compte : rien d'autre n'a bouge -------------------
    intacts = [n for n in sommes_src if n not in touches]
    divergents = [n for n in intacts if sommes_src[n] != sommes_dst[n]]

    print(u"categorie : %s" % categorie)
    print(u"")
    print(u"lignes retirees :")
    print(u"  %-28s %d" % (u"%s.kg" % categorie, len(retires_kg)))
    print(u"  %-28s %d" % (u"recbole/%s.kg" % categorie, len(retires_rec)))
    print(u"  %-28s %d" % (u"%s.nt.gz" % categorie, len(retires_nt)))
    print(u"")
    print(u"membres de l'archive : %d au total, %d reecrits, %d inchanges"
          % (len(sommes_src), len(touches), len(intacts)))
    if divergents:
        print(u"")
        print(u"ECHEC : %d membres ont change sans qu'on le demande :" % len(divergents))
        for n in divergents:
            print(u"  %s" % n)
        if not simuler and os.path.exists(tmp):
            os.remove(tmp)
        return 1
    print(u"somme SHA-256 identique a la v1.1 pour les %d membres non corriges : OK"
          % len(intacts))

    if simuler:
        print(u"")
        print(u"(simulation : rien n'a ete ecrit)")
        return 0

    os.replace(tmp, dst)

    with io.open(journal, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(u"# Lignes retirees de %s pour la v1.2 -- correction « signaux ».\n" % categorie)
        fh.write(u"# hasPopularity et hasRatingLevel sont des agregats calcules sur tous\n")
        fh.write(u"# les avis, test inclus : comme relations du graphe ils laissent un\n")
        fh.write(u"# modele lire le signal de test. Ils restent dans le .signal.\n")
        fh.write(u"# Releve du %s.\n" % time.strftime("%Y-%m-%d %H:%M"))
        for titre, lignes in ((u"%s.kg" % categorie, retires_kg),
                              (u"recbole/%s.kg" % categorie, retires_rec),
                              (u"%s.nt.gz" % categorie, retires_nt)):
            fh.write(u"\n# --- %s : %d lignes ---\n" % (titre, len(lignes)))
            for l in lignes:
                fh.write(l + u"\n")

    print(u"")
    print(u"ecrit : %s  (%.1f Mio)" % (dst, os.path.getsize(dst) / 1048576.0))
    print(u"ecrit : %s" % journal)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--categorie", required=True)
    ap.add_argument("--correction", required=True, choices=["signaux"])
    ap.add_argument("--sortie", default=SORTIE_DEFAUT)
    ap.add_argument("--simuler", action="store_true")
    args = ap.parse_args()
    return corriger(args.categorie, os.path.abspath(args.sortie), args.simuler)


if __name__ == "__main__":
    sys.exit(main())
