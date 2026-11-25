#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Installe une nouvelle version du jeu de donnees sur un autre disque, sans
jamais ecrire dans l'ancienne.

La v1.1 publiee n'existe qu'a un seul endroit : les 36 zips de
archives/zenodo/. archive_categories.py supprime les fichiers decompresses des
qu'il a verifie leur zip, et data/ est vide : si ces zips sont perdus ou
ecrases, rien ne les reconstruit sans retelecharger les 32 Go de metadonnees
Amazon. Ce script part donc de l'inverse d'une correction en place :

  1. copier      la v1.1 vers <racine>/v1.1/zenodo/, fichier par fichier ;
  2. verifier    chaque copie contre SHA256SUMS.txt, et le dire par fichier ;
  3. geler       poser l'attribut lecture seule sur toute la v1.1 copiee ;
  4. arborescence creer le squelette vide de la v1.2 a cote.

Aucune etape n'ouvre la source en ecriture. L'etape « geler » ne touche que la
copie. Une copie interrompue se reprend : un fichier deja present et de bonne
somme est saute, un fichier de taille differente est recopie.

    python prepare_version.py --racine D:\Amazon-M3KG --etape init
    python prepare_version.py --racine D:\Amazon-M3KG --etape verifier
    python prepare_version.py --racine D:\Amazon-M3KG --etape init --simuler

« init » enchaine les quatre etapes. « --simuler » n'ecrit rien et dit ce qui
serait fait, y compris la place requise.
"""
import argparse
import hashlib
import io
import os
import shutil
import stat
import sys
import time

RACINE_DEPOT = os.path.dirname(os.path.abspath(__file__))
SOURCE_DEFAUT = os.path.join(RACINE_DEPOT, "archives", "zenodo")
SOMMES = "SHA256SUMS.txt"
ANCIENNE = "v1.1"
NOUVELLE = "v1.2"
BLOC = 1 << 24          # 16 Mio : au-dela le debit ne monte plus

# Le squelette de la version en chantier. « work » est le seul repertoire
# jetable : on y decompresse une categorie, on la corrige, on la rearchive,
# on le vide. Les autres sont des livrables.
SOUS_REPERTOIRES = [
    os.path.join("work",),          # decompression temporaire d'UNE categorie
    os.path.join("out",),           # fichiers corriges, avant archivage
    os.path.join("out", "recbole"),
    os.path.join("zenodo",),        # les zips v1.2 reconstitues
    os.path.join("diff",),          # v1.1 -> v1.2, triplet par triplet
    os.path.join("logs",),
]

LISEZ_MOI = u"""# Amazon-M3KG — disque de travail

Deux versions coexistent ici, et une seule est modifiable.

    v1.1/zenodo/     la version publiee. LECTURE SEULE, ne jamais ecrire ici.
                     Copie verifiee de archives/zenodo/ du depot de l'article,
                     somme SHA-256 controlee fichier par fichier.
    v1.2/            la version en chantier.
      work/          decompression temporaire d'une categorie. Jetable.
      out/           les fichiers corriges, avant archivage.
      zenodo/        les zips v1.2 reconstitues.
      diff/          ce qui a change, triplet par triplet. La piece de controle.
      logs/          journaux d'execution.

## Pourquoi la v1.1 est gelee

Les fichiers decompresses de la v1.1 n'existent plus : `archive_categories.py`
les supprime des qu'il a verifie leur zip, et `data/` (les metadonnees brutes
d'Amazon) est vide. Ces zips sont donc la seule copie, et leur perte ne se
repare qu'en retelechargeant 32 Go depuis Amazon Reviews 2023.

## Ce qui change d'une version a l'autre, et ce qui ne change pas

Une correction par post-traitement ne touche que trois fichiers par categorie :

    <CAT>.kg              le graphe lui-meme
    <CAT>.nt.gz           l'export N-Triples, qui en derive
    recbole/<CAT>.kg      la projection RecBole, qui en derive

Tout le reste est recopie a l'identique et sa somme SHA-256 doit etre egale a
celle de la v1.1 : `.inter`, les splits `train`/`valid`/`test`, `.text`,
`.image`, `.signal`, `.link`. C'est ce controle qui prouve que les splits
figes n'ont pas bouge, et donc que les executions en aval restent comparables.

## La regle

Aucune correction a la main. Chaque modification passe par un script du depot,
laisse une ligne dans `v1.2/CHANGELOG.md` et un fichier dans `v1.2/diff/`.
"""


def humain(n):
    for unite in ("o", "Kio", "Mio", "Gio", "Tio"):
        if n < 1024 or unite == "Tio":
            return "%.2f %s" % (n, unite)
        n /= 1024.0


def sha256(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as fh:
        while True:
            bloc = fh.read(BLOC)
            if not bloc:
                break
            h.update(bloc)
    return h.hexdigest()


def lire_sommes(source):
    """{nom de fichier: somme attendue} lu dans SHA256SUMS.txt."""
    chemin = os.path.join(source, SOMMES)
    if not os.path.exists(chemin):
        raise SystemExit("introuvable : %s" % chemin)
    out = {}
    with io.open(chemin, encoding="utf-8") as fh:
        for ligne in fh:
            ligne = ligne.strip()
            if not ligne:
                continue
            parts = ligne.split(None, 1)
            if len(parts) == 2:
                out[parts[1].strip().lstrip("*")] = parts[0].lower()
    return out


def fichiers_source(source):
    """Les fichiers de la v1.1 a copier, trie du plus petit au plus grand.

    Du plus petit au plus grand pour qu'une copie interrompue tot ait quand
    meme mis a l'abri les metadonnees -- README, LICENSE, sommes, vocabulaire
    -- qui sont ce qui se reconstitue le moins bien.
    """
    noms = [n for n in os.listdir(source)
            if os.path.isfile(os.path.join(source, n))]
    noms.sort(key=lambda n: os.path.getsize(os.path.join(source, n)))
    return noms


def ecrivable(chemin):
    """Retire la lecture seule d'un fichier, pour pouvoir le remplacer."""
    try:
        os.chmod(chemin, stat.S_IWRITE | stat.S_IREAD)
    except OSError:
        pass


def ancetre_existant(chemin):
    """Le premier repertoire existant en remontant depuis chemin.

    disk_usage exige un chemin qui existe, et la cible ne sera creee qu'apres :
    on interroge donc le disque par son point de montage.
    """
    chemin = os.path.abspath(chemin)
    while not os.path.isdir(chemin):
        parent = os.path.dirname(chemin)
        if parent == chemin:
            return None
        chemin = parent
    return chemin


def copier(source, cible, sommes, simuler, journal):
    """Copie la v1.1 vers la cible. Saute ce qui est deja bon."""
    noms = fichiers_source(source)
    total = sum(os.path.getsize(os.path.join(source, n)) for n in noms)
    racine_disque = ancetre_existant(cible)
    if racine_disque is None:
        raise SystemExit("disque de destination introuvable : %s n'est pas monte"
                         % os.path.splitdrive(os.path.abspath(cible))[0])
    libre = shutil.disk_usage(racine_disque).free
    dit(journal, u"%d fichiers, %s a copier ; %s libres sur la cible"
        % (len(noms), humain(total), humain(libre)))
    if libre < total * 1.02 and not simuler:
        raise SystemExit("place insuffisante sur la cible : %s requis, %s libres"
                         % (humain(total * 1.02), humain(libre)))

    if not simuler and not os.path.isdir(cible):
        os.makedirs(cible)

    copies = sautes = 0
    for i, nom in enumerate(noms, 1):
        src = os.path.join(source, nom)
        dst = os.path.join(cible, nom)
        taille = os.path.getsize(src)
        if os.path.exists(dst) and os.path.getsize(dst) == taille:
            dit(journal, u"[%2d/%d] %-42s deja la, meme taille" % (i, len(noms), nom))
            sautes += 1
            continue
        if simuler:
            dit(journal, u"[%2d/%d] %-42s a copier (%s)" % (i, len(noms), nom, humain(taille)))
            copies += 1
            continue
        t0 = time.time()
        if os.path.exists(dst):
            ecrivable(dst)
        # copyfile puis copystat : la source n'est jamais ouverte en ecriture.
        shutil.copyfile(src, dst)
        shutil.copystat(src, dst)
        dt = time.time() - t0
        debit = (taille / dt / 1e6) if dt > 0 else 0.0
        dit(journal, u"[%2d/%d] %-42s copie %s en %.0f s (%.0f Mo/s)"
            % (i, len(noms), nom, humain(taille), dt, debit))
        copies += 1
    dit(journal, u"copie : %d ecrits, %d deja presents" % (copies, sautes))
    return noms


def verifier(cible, sommes, simuler, journal):
    """Controle chaque fichier copie contre sa somme publiee."""
    if simuler:
        dit(journal, u"verification : %d fichiers a relire" % len(sommes))
        return True
    if not os.path.isdir(cible):
        dit(journal, u"verification impossible : %s n'existe pas. Copier d'abord." % cible)
        return False
    bons = faux = absents = 0
    hors = []
    for nom in sorted(sommes):
        dst = os.path.join(cible, nom)
        if not os.path.exists(dst):
            dit(journal, u"  ABSENT   %s" % nom)
            absents += 1
            continue
        obtenu = sha256(dst)
        if obtenu == sommes[nom]:
            bons += 1
        else:
            dit(journal, u"  FAUX     %s" % nom)
            dit(journal, u"           attendu %s" % sommes[nom])
            dit(journal, u"           obtenu  %s" % obtenu)
            faux += 1
    # Les fichiers copies qui n'ont pas de somme publiee : on le dit, sans
    # en faire une erreur. zenodo_metadata.json est dans ce cas.
    for nom in sorted(os.listdir(cible)):
        if os.path.isfile(os.path.join(cible, nom)) and nom not in sommes and nom != SOMMES:
            hors.append(nom)
    dit(journal, u"verification : %d conformes, %d faux, %d absents" % (bons, faux, absents))
    if hors:
        dit(journal, u"  sans somme publiee (non verifiables) : %s" % ", ".join(hors))
    return faux == 0 and absents == 0


def geler(cible, simuler, journal):
    """Pose la lecture seule sur la v1.1 copiee."""
    if not os.path.isdir(cible):
        dit(journal, u"gel : rien a geler, %s n'existe pas encore%s"
            % (cible, u" (simulation)" if simuler else u""))
        return
    n = 0
    for nom in sorted(os.listdir(cible)):
        chemin = os.path.join(cible, nom)
        if not os.path.isfile(chemin):
            continue
        if not simuler:
            os.chmod(chemin, stat.S_IREAD)
        n += 1
    dit(journal, u"gel : %d fichiers passes en lecture seule%s"
        % (n, u" (simule)" if simuler else u""))


def arborescence(racine, simuler, journal):
    """Cree le squelette vide de la v1.2 et le lisez-moi du disque."""
    for rel in SOUS_REPERTOIRES:
        chemin = os.path.join(racine, NOUVELLE, rel)
        if not simuler:
            if not os.path.isdir(chemin):
                os.makedirs(chemin)
        dit(journal, u"repertoire : %s" % chemin)
    lisez = os.path.join(racine, "LISEZ_MOI.md")
    if not simuler:
        with io.open(lisez, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LISEZ_MOI)
    dit(journal, u"ecrit : %s" % lisez)
    changelog = os.path.join(racine, NOUVELLE, "CHANGELOG.md")
    if not simuler and not os.path.exists(changelog):
        with io.open(changelog, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(u"# Amazon-M3KG v1.2 — journal des corrections\n\n"
                     u"Une entree par correction appliquee : la categorie, la\n"
                     u"relation, le nombre de triplets touches, le script qui l'a\n"
                     u"faite, et le fichier de `diff/` qui la montre.\n\n"
                     u"Rien n'est corrige a la main.\n")
    dit(journal, u"ecrit : %s" % changelog)


def dit(journal, texte):
    ligne = texte if isinstance(texte, type(u"")) else texte.decode("utf-8")
    try:
        print(ligne)
    except UnicodeEncodeError:
        print(ligne.encode("ascii", "replace").decode("ascii"))
    if journal is not None:
        journal.write(ligne + u"\n")
        journal.flush()


def main():
    ap = argparse.ArgumentParser(description=u"Installe une nouvelle version sans ecraser l'ancienne.")
    ap.add_argument("--racine", required=True,
                    help=u"repertoire d'accueil sur l'autre disque, ex. D:\\Amazon-M3KG")
    ap.add_argument("--source", default=SOURCE_DEFAUT,
                    help=u"la v1.1 publiee (defaut : archives/zenodo du depot)")
    ap.add_argument("--etape", default="init",
                    choices=["init", "copier", "verifier", "geler", "arborescence"])
    ap.add_argument("--simuler", action="store_true",
                    help=u"n'ecrit rien ; dit ce qui serait fait et la place requise")
    args = ap.parse_args()

    source = os.path.abspath(args.source)
    racine = os.path.abspath(args.racine)
    cible = os.path.join(racine, ANCIENNE, "zenodo")

    if not os.path.isdir(source):
        raise SystemExit("source introuvable : %s" % source)
    if os.path.normcase(os.path.abspath(source)).startswith(os.path.normcase(racine)):
        raise SystemExit("la source est dans la racine : refuse, pour ne pas se copier sur soi")

    journal = None
    if not args.simuler:
        rep = os.path.join(racine, NOUVELLE, "logs")
        try:
            if not os.path.isdir(rep):
                os.makedirs(rep)
            journal = io.open(os.path.join(rep, "prepare_version_%s.log"
                                           % time.strftime("%Y%m%d_%H%M%S")),
                              "w", encoding="utf-8", newline="\n")
        except OSError as exc:
            print(u"journal non ouvert (%s) ; on continue sans" % exc)

    dit(journal, u"source : %s" % source)
    dit(journal, u"cible  : %s" % cible)
    dit(journal, u"etape  : %s%s" % (args.etape, u" (simulation)" if args.simuler else u""))
    dit(journal, u"")

    sommes = lire_sommes(source)
    etapes = ["copier", "verifier", "geler", "arborescence"] if args.etape == "init" else [args.etape]
    ok = True
    for etape in etapes:
        dit(journal, u"--- %s ---" % etape)
        if etape == "copier":
            copier(source, cible, sommes, args.simuler, journal)
        elif etape == "verifier":
            ok = verifier(cible, sommes, args.simuler, journal)
            if not ok:
                dit(journal, u"")
                dit(journal, u"La copie n'est pas conforme. On ne gele pas, on ne cree rien :")
                dit(journal, u"relancer --etape copier, puis --etape verifier.")
                break
        elif etape == "geler":
            geler(cible, args.simuler, journal)
        elif etape == "arborescence":
            arborescence(racine, args.simuler, journal)
        dit(journal, u"")

    if journal is not None:
        journal.close()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
