#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Les corrections que l'audit rend evidentes, celles qui ne demandent aucun
arbitrage.

Quatre drapeaux sur quatorze sont corrigeables sans decider valeur par valeur,
parce que le defaut est dans la FORME et non dans le sens :

  F11  valeur coupee par Amazon -- « Nike, Adidas & 3 More ». Elle est fausse
       par construction : on ne sait pas ce que « 3 More » cachait. Le triplet
       part.
  F5   valeur de plus de 80 caracteres. C'est une description, pas un
       attribut. Le triplet part.
  F9   URL, entites HTML, emoji, caracteres de controle. On decode ce qui se
       decode, on retire les caracteres parasites, et on supprime le triplet
       si la valeur n'en survit pas.
  F8   deux valeurs qui ne diffe-rent que par la casse ou les accents. On les
       fusionne sur la forme la plus frequente de la relation.

Les quatre AUTRES familles ne sont pas ici, et c'est deliberе :

  F6   les separateurs residuels demandent de savoir si la virgule separe deux
       valeurs ou si elle est une decimale -- « 10,5 cm » n'est pas « 10 » et
       « 5 cm ». 305 couples, 136 893 valeurs.
  F7   un numerique dans une relation qualitative est parfois legitime : une
       taille, un numero de modele.
  F13  Zondervan est editeur, mais Rick Steves est a la fois auteur et
       editeur. Il faut arbitrer ligne par ligne.
  F14b un nom propre fait de mots courants -- « CD Baby » -- est signale a
       tort.

L'ordre des operations compte : on retire d'abord, on normalise ensuite, on
fusionne en dernier. Normaliser avant de fusionner fait apparaitre des
doublons que la fusion doit voir ; fusionner avant de retirer ferait converger
des valeurs vers une forme qui va disparaitre.

Les trois fichiers d'une categorie restent coherents : le `.kg` et le
`recbole/<CAT>.kg` portent les memes couples (relation, valeur) et recoivent
les memes decisions, et le `.nt.gz` est REGENERE depuis le `.kg` corrige par
export_ntriples.py, plutot que rapiece. Les interactions, les splits figes, le
texte et les images ne sont pas touches, et leur somme SHA-256 le prouve.

    python corriger_mecanique.py --categorie Gift_Cards
    python corriger_mecanique.py --toutes --sauf Video_Games
    python corriger_mecanique.py --categorie Books --simuler
"""
import argparse
import gzip
import hashlib
import html
import io
import os
import re
import shutil
import subprocess
import sys
import time
import unicodedata
import zipfile
from collections import Counter, defaultdict

RACINE = os.path.dirname(os.path.abspath(__file__))
SOURCE_DEFAUT = os.path.normpath(os.path.join(RACINE, os.pardir, os.pardir,
                                              "v1.2", "zenodo"))
V12 = os.path.normpath(os.path.join(RACINE, os.pardir, os.pardir, "v1.2"))
COMMENTAIRE = "# "
SEUIL_LONGUE = 80

TRONCATURE = re.compile(r"&\s*\d+\s*More\b|\band\s+\d+\s+more\b|\.{3}$", re.I)
URL = re.compile(r"https?://|www\.")
ENTITE = re.compile(r"&(?:#\d+|#x[0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]{1,31});")


def est_emoji(c):
    """Les blocs reellement decoratifs. 0x2600-0x27BF est exclu a dessein :
    il contient l'etoile noire, qui appartient a des noms de groupes japonais
    comme 恵比寿★マスカッツ."""
    o = ord(c)
    return (0x1F300 <= o <= 0x1FAFF or 0xFE00 <= o <= 0xFE0F
            or 0x1F1E6 <= o <= 0x1F1FF)


def est_controle(c):
    return unicodedata.category(c) in ("Cc", "Cf") and c not in ("\t", "\n")


def pli(v):
    d = unicodedata.normalize("NFKD", v.casefold())
    return "".join(c for c in d if not unicodedata.combining(c)).strip()


def sha256_octets(b):
    h = hashlib.sha256()
    h.update(b)
    return h.hexdigest()


# --- les decisions -----------------------------------------------------------

def normalise(v):
    """La valeur apres F9 : entites decodees, parasites retires.

    Rend None si la valeur ne survit pas -- une valeur qui n'etait qu'une URL
    ou qu'un emoji n'a rien a dire.
    """
    if URL.search(v):
        return None
    sortie = v
    if ENTITE.search(sortie):
        sortie = html.unescape(sortie)
    if any(est_emoji(c) or est_controle(c) for c in sortie):
        sortie = "".join(c for c in sortie
                         if not est_emoji(c) and not est_controle(c))
    sortie = re.sub(r"\s{2,}", " ", sortie).strip()
    return sortie or None


def decisions(par_rel):
    """{(relation, valeur): None pour retirer, ou la nouvelle valeur}.

    Une entree absente signifie « laisser tel quel ».
    """
    plan, compte = {}, Counter()
    for rel, valeurs in par_rel.items():
        # 1. retraits : troncature et longueur. Avant tout le reste, pour
        #    qu'une fusion ne converge pas vers une forme qui disparait.
        survivants = Counter()
        for v, n in valeurs.items():
            if TRONCATURE.search(v):
                plan[(rel, v)] = None
                compte["F11"] += n
                continue
            if len(v) > SEUIL_LONGUE:
                plan[(rel, v)] = None
                compte["F5"] += n
                continue
            survivants[v] = n

        # 2. normalisation F9.
        apres = Counter()
        for v, n in survivants.items():
            neuf = normalise(v)
            if neuf is None:
                plan[(rel, v)] = None
                compte["F9_retire"] += n
                continue
            if neuf != v:
                plan[(rel, v)] = neuf
                compte["F9_normalise"] += n
            apres[neuf] += n

        # 3. fusion F8 : meme forme repliee, on garde la plus frequente. En
        #    cas d'egalite de frequence, l'ordre alphabetique departage, pour
        #    que deux executions donnent le meme resultat.
        groupes = defaultdict(list)
        for v, n in apres.items():
            groupes[pli(v)].append((v, n))
        for _f, membres in groupes.items():
            if len(membres) < 2:
                continue
            membres.sort(key=lambda t: (-t[1], t[0]))
            garde = membres[0][0]
            for v, n in membres[1:]:
                # La valeur peut deja porter une decision de normalisation :
                # on la fait pointer sur la forme retenue, pas sur l'etape
                # intermediaire.
                for cle, cible in list(plan.items()):
                    if cle[0] == rel and cible == v:
                        plan[cle] = garde
                plan[(rel, v)] = garde
                compte["F8"] += n
    return plan, compte


# --- lecture et reecriture ---------------------------------------------------

def terminateur(texte):
    """« \\r\\n » ou « \\n », selon ce que le fichier emploie.

    Les .kg publies sont en CRLF. Decouper sur « \\n » sans le voir laisse un
    « \\r » a la fin de chaque derniere colonne : le nettoyage des caracteres
    de controle le retirait alors, et TOUTES les valeurs recevaient une
    decision de normalisation -- 4 685 sur les 4 685 triplets de Gift_Cards.
    La reecriture aurait de surcroit converti le fichier entier en LF. On lit
    donc le terminateur et on le rend tel quel.
    """
    return "\r\n" if "\r\n" in texte[:65536] else "\n"


def lis_kg(octets):
    """{relation: Counter(valeur)} du .kg, convention de commentaire des
    exportateurs : diese SUIVI D'UNE ESPACE."""
    texte = octets.decode("utf-8")
    fin = terminateur(texte)
    par_rel = defaultdict(Counter)
    for ligne in texte.split(fin):
        if not ligne or ligne.startswith(COMMENTAIRE):
            continue
        p = ligne.split("\t")
        if len(p) >= 3:
            par_rel[p[1]][p[2]] += 1
    return par_rel


def applique(octets, plan, stats, colonne_valeur=2, colonne_rel=1):
    """Reecrit un TSV en appliquant le plan. Garde les commentaires et les
    fins de ligne d'origine."""
    texte = octets.decode("utf-8")
    fin = terminateur(texte)
    sortie = []
    for ligne in texte.split(fin):
        if not ligne or ligne.startswith(COMMENTAIRE):
            sortie.append(ligne)
            continue
        p = ligne.split("\t")
        if len(p) <= colonne_valeur:
            sortie.append(ligne)
            continue
        cle = (p[colonne_rel], p[colonne_valeur])
        if cle not in plan:
            sortie.append(ligne)
            continue
        cible = plan[cle]
        if cible is None:
            stats["retires"] += 1
            continue
        p[colonne_valeur] = cible
        sortie.append("\t".join(p))
        stats["reecrits"] += 1
    return fin.join(sortie).encode("utf-8")


def corrige_categorie(cat, source, sortie, simuler, journal):
    src = os.path.join(source, "%s.zip" % cat)
    if not os.path.exists(src):
        raise SystemExit("introuvable : %s" % src)

    travail = os.path.join(V12, "work", cat)
    dst = os.path.join(sortie, "%s.zip" % cat)
    t0 = time.time()

    zs = zipfile.ZipFile(src)
    noms = [i.filename for i in zs.infolist() if not i.is_dir()]
    nom_kg = "%s.kg" % cat
    nom_rec = "recbole/%s.kg" % cat
    nom_nt = "%s.nt.gz" % cat

    brut_kg = zs.read(nom_kg)
    par_rel = lis_kg(brut_kg)
    plan, compte = decisions(par_rel)

    dit(journal, u"%-30s %6d relations, %8d valeurs, %6d decisions"
        % (cat, len(par_rel), sum(len(c) for c in par_rel.values()), len(plan)))
    for code in ("F11", "F5", "F9_retire", "F9_normalise", "F8"):
        if compte[code]:
            dit(journal, u"    %-14s %8d triplets" % (code, compte[code]))
    if not plan:
        dit(journal, u"    rien a corriger")
        zs.close()
        return compte, 0, 0

    if simuler:
        zs.close()
        return compte, 0, 0

    # --- reecriture ---------------------------------------------------------
    for rep in (travail, sortie):
        if not os.path.isdir(rep):
            os.makedirs(rep)
    stats_kg = Counter()
    stats_rec = Counter()
    neuf_kg = applique(brut_kg, plan, stats_kg)
    neuf_rec = applique(zs.read(nom_rec), plan, stats_rec)

    # Le .nt.gz est regenere, pas rapiece : export_ntriples.py lit le .kg, le
    # .text, le .image et le .link d'un repertoire et reecrit le tout.
    for nom, donnees in ((nom_kg, neuf_kg),
                         ("%s.text" % cat, zs.read("%s.text" % cat)),
                         ("%s.image" % cat, zs.read("%s.image" % cat)),
                         ("%s.link" % cat, zs.read("%s.link" % cat))):
        with open(os.path.join(travail, os.path.basename(nom)), "wb") as fh:
            fh.write(donnees)
    cmd = [sys.executable, os.path.join(RACINE, "export_ntriples.py"),
           "-o", travail, "--category", cat]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        zs.close()
        raise SystemExit("export_ntriples a echoue sur %s :\n%s"
                         % (cat, r.stderr.decode("utf-8", "replace")[-2000:]))
    with open(os.path.join(travail, nom_nt), "rb") as fh:
        neuf_nt = fh.read()

    remplaces = {nom_kg: neuf_kg, nom_rec: neuf_rec, nom_nt: neuf_nt}
    tmp = dst + ".en_cours"
    intacts, divergents = 0, []
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, allowZip64=True) as zd:
        for info in zs.infolist():
            if info.is_dir():
                continue
            brut = zs.read(info.filename)
            donnees = remplaces.get(info.filename, brut)
            if info.filename not in remplaces:
                if sha256_octets(brut) != sha256_octets(donnees):
                    divergents.append(info.filename)
                intacts += 1
            neuf = zipfile.ZipInfo(info.filename, date_time=info.date_time)
            neuf.compress_type = zipfile.ZIP_DEFLATED
            neuf.external_attr = info.external_attr
            zd.writestr(neuf, donnees)
    zs.close()
    if divergents:
        os.remove(tmp)
        raise SystemExit("%s : %d membres auraient change sans qu'on le demande : %s"
                         % (cat, len(divergents), ", ".join(divergents)))
    # Les archives de la v1.2 ont herite l'attribut lecture seule de la v1.1
    # gelee, completer_v12.py ayant recopie les metadonnees. La v1.2 est le
    # chantier : on leve l'attribut sur la cible, et sur elle seule.
    if os.path.exists(dst):
        import stat as _stat
        try:
            os.chmod(dst, _stat.S_IWRITE | _stat.S_IREAD)
        except OSError:
            pass
    os.replace(tmp, dst)
    shutil.rmtree(travail, ignore_errors=True)

    dit(journal, u"    .kg      %d retires, %d reecrits" % (stats_kg["retires"], stats_kg["reecrits"]))
    dit(journal, u"    recbole  %d retires, %d reecrits" % (stats_rec["retires"], stats_rec["reecrits"]))
    dit(journal, u"    .nt.gz   regenere  |  %d membres intacts  |  %.0f s"
        % (intacts, time.time() - t0))
    return compte, stats_kg["retires"], stats_kg["reecrits"]


def dit(journal, texte):
    try:
        print(texte)
    except UnicodeEncodeError:
        print(texte.encode("ascii", "replace").decode("ascii"))
    if journal is not None:
        journal.write(texte + u"\n")
        journal.flush()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--categorie", action="append", dest="cats")
    ap.add_argument("--toutes", action="store_true")
    ap.add_argument("--sauf", default="",
                    help="categories a laisser intactes, separees par des virgules")
    ap.add_argument("--source", default=SOURCE_DEFAUT)
    ap.add_argument("--sortie", default=SOURCE_DEFAUT,
                    help="par defaut la meme : la version corrigee remplace "
                         "celle en chantier, la v1.1 gelee restant la reference")
    ap.add_argument("--simuler", action="store_true")
    args = ap.parse_args()

    source = os.path.abspath(args.source)
    sortie = os.path.abspath(args.sortie)
    sauf = set(x for x in args.sauf.split(",") if x)
    if args.toutes:
        cats = sorted(n[:-4] for n in os.listdir(source)
                      if n.endswith(".zip") and "head_to_head" not in n)
    else:
        cats = args.cats or []
    cats = [c for c in cats if c not in sauf]
    if not cats:
        raise SystemExit("aucune categorie : donner --categorie ou --toutes")

    journal = None
    if not args.simuler:
        rep = os.path.join(V12, "logs")
        if not os.path.isdir(rep):
            os.makedirs(rep)
        journal = io.open(os.path.join(rep, "corriger_mecanique_%s.log"
                                       % time.strftime("%Y%m%d_%H%M%S")),
                          "w", encoding="utf-8", newline="\n")

    dit(journal, u"source : %s" % source)
    dit(journal, u"sortie : %s" % sortie)
    dit(journal, u"%d categories%s%s" % (len(cats),
                                         u", sauf %s" % ", ".join(sorted(sauf)) if sauf else u"",
                                         u" (simulation)" if args.simuler else u""))
    dit(journal, u"")

    total = Counter()
    t0 = time.time()
    for i, cat in enumerate(cats, 1):
        dit(journal, u"[%2d/%d]" % (i, len(cats)))
        compte, _r, _w = corrige_categorie(cat, source, sortie, args.simuler, journal)
        total.update(compte)
    dit(journal, u"")
    dit(journal, u"--- total sur %d categories, %.0f s ---" % (len(cats), time.time() - t0))
    for code, libelle in (("F11", u"troncature, triplets retires"),
                          ("F5", u"trop longues, triplets retires"),
                          ("F9_retire", u"artefacts, triplets retires"),
                          ("F9_normalise", u"artefacts, triplets normalises"),
                          ("F8", u"doublons de casse, triplets fusionnes")):
        dit(journal, u"  %-34s %s" % (libelle, u"{:,}".format(total[code]).replace(",", " ")))
    if journal is not None:
        journal.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
