#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""F6 + D6 : appliquer le decoupage decide, sans redefinir la decision.

`corriger_arbitrage.py` mesure et refuse d'ecrire, volontairement. Les
compteurs ont ete lus et le seuil arrete le 01/12 : ratio < 0,25, avec
`hasReadingAge` retire par la masse d'aretes fabriquees (41 408 des 46 415 a
lui seul). Ce fichier porte l'ecriture, et rien d'autre.

AUCUNE REGLE N'EST RECOPIEE ICI. Le jeu de separateurs (R1), les exclusions
nommees (R2, R4, R5, R6), le decoupage lui-meme et la simulation qui calcule
le ratio sont importes de `corriger_arbitrage`. Une regle recopiee est une
regle qui divergera ; la seule chose que ce fichier ajoute est D6, qui est un
verdict et non une mesure.

DEUX MODES, UNE SEULE DECISION
------------------------------
`--recbole <dossier>` reecrit le `.kg` d'un jeu RecBole (en-tete
`head_id:token`, valeur en 3e colonne). Le `.kg` d'experience est une
projection du `.kg` source sur les produits du 5-core : le decoupage etant une
reecriture de la chaine de valeur, l'appliquer avant ou apres la projection
donne le meme fichier. Les `.inter` ne sont jamais ouverts -- les splits sont
figes.

`--source-kg <dossier>` reecrira les `.kg` sources pour la reconstruction des
archives. Pas encore implemente : il impose de refaire les .nt.gz et les
sommes de controle, et se fait en une passe, pas en deux.

    python appliquer_f6.py --recbole <dir> --categorie Video_Games --verifier
    python appliquer_f6.py --recbole <dir> --categorie Video_Games --ecrire
"""
import argparse
import io
import os
import re
import sys
import time

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)
import corriger_arbitrage as CA

# D6, verdict du 01/12. Le ratio ne pese pas les entites qu'il compte :
# `hasReadingAge` passe a 0,21 alors que « 1 - 3 years, from customers » se
# coupe sur un fragment d'interface Amazon portant 41 408 aretes. Le plafond de
# masse serait un mauvais critere general -- sur les 11 couples qu'un plafond a
# 5 % retire, 9 sont de bons decoupages -- donc l'exception est nommee, pas
# generalisee.
D6_EXCLUES = ("hasReadingAge",)

# D7, verdict du 01/12 : retirer les marqueurs d'edition des relations
# nommantes. Mesure du 01/12 sur Books : 98 valeurs, 6 328 triplets, TOUTES au
# singulier. Le pluriel est volontairement hors du motif -- « … Editions » est
# un vrai editeur (665 valeurs, 6 780 triplets de `hasPublisher` : *Insight
# Editions*, *Disney Editions*), et le confondre avec l'artefact detruirait des
# faits exacts. Le prefixe doit en outre etre une valeur de `hasLanguage` de la
# categorie : c'est ce qui distingue « German Edition » de « Smart Edition ».
D7 = {"Books": ("hasAuthor",)}
D7_EDITION = re.compile(r"^(.+?)\s+(?:Edition|Ed\.)$")

# Ce que D7 laisse en place, et qu'il faut dire : 257 valeurs / 876 triplets de
# `hasAuthor` sont le meme artefact avec un prefixe absent de `hasLanguage`
# (« Chinese Edition » 98 triplets, « Mandarin Chinese Edition »,
# « Castilian Edition »). Les etendre serait une decision neuve, pas
# l'application de celle-ci.
D7_RESTE = (257, 876)

ENTETE = "head_id:token"
TAXO = "# taxonomie"


def retenus(cat, source, mesures, seuil):
    """{relation} a decouper pour cette categorie, par simulation.

    On re-simule au lieu de relire F6_simulation.md : le rapport est une trace,
    le code est la decision. Les deux doivent donner le meme ensemble, et c'est
    `--verifier` qui le montre.
    """
    signales = CA.couples_signales(mesures)
    lignes = CA.simule_categorie(cat, source, signales, seuil)
    gardees, ecartees_d6 = set(), set()
    for l in lignes:
        if l["etat"] != "retenu":
            continue
        (ecartees_d6 if l["rel"] in D6_EXCLUES else gardees).add(l["rel"])
    return gardees, ecartees_d6, lignes


def decoupe_ligne(valeur):
    """Les valeurs a emettre a la place de `valeur`, ou None si rien a faire."""
    if not CA.DECOUPE.search(valeur):
        return None
    p = CA.parts(valeur)
    return p if len(p) >= 2 else None


def traite_kg(chemin, rels, dest=None):
    """Reecrit un .kg RecBole. Retourne un bilan ; n'ecrit que si dest."""
    with io.open(chemin, "rb") as fh:
        octets = fh.read()
    texte = octets.decode("utf-8")
    fin = CA.terminateur(texte)
    lignes = texte.split(fin)
    sortie, n_touchees, n_avant, n_apres = [], 0, 0, 0
    doublons = set()
    vus = set()
    exemples = []
    for l in lignes:
        if not l or l.startswith(ENTETE) or l.startswith(CA.COMMENTAIRE):
            sortie.append(l)
            continue
        p = l.split("\t")
        if len(p) != 3 or p[1] not in rels:
            sortie.append(l)
            if len(p) == 3:
                vus.add((p[0], p[1], p[2]))
            continue
        morceaux = decoupe_ligne(p[2])
        if not morceaux:
            sortie.append(l)
            vus.add((p[0], p[1], p[2]))
            continue
        n_touchees += 1
        n_avant += 1
        n_apres += len(morceaux)
        if len(exemples) < 10:
            exemples.append((p[1], p[2], morceaux))
        for m in morceaux:
            cle = (p[0], p[1], m)
            if cle in vus:
                doublons.add(cle)
            vus.add(cle)
            sortie.append("%s\t%s\t%s" % (p[0], p[1], m))
    bilan = {"fichier": chemin, "valeurs_touchees": n_touchees,
             "triplets_avant": n_avant, "triplets_apres": n_apres,
             "doublons": sorted(doublons), "exemples": exemples,
             "lignes_avant": len(lignes), "lignes_apres": len(sortie)}
    if dest:
        with io.open(dest, "w", encoding="utf-8", newline="") as out:
            out.write(fin.join(sortie))
        bilan["ecrit"] = dest
    return bilan


def kg_du_jeu(dossier):
    noms = [f for f in os.listdir(dossier) if f.endswith(".kg")]
    if len(noms) != 1:
        raise SystemExit("il faut un .kg et un seul dans %s (trouve %d)"
                         % (dossier, len(noms)))
    return os.path.join(dossier, noms[0])


# ---------------------------------------------------------------------------
# Le mode source : les .kg des archives, en flux.
# ---------------------------------------------------------------------------

def _flux(z, cat):
    """Les lignes du <CAT>.kg d'une archive, sans la charger en entier.

    `Books.kg` fait 2,35 Go decompresse : le lire d'un coup comme le fait la
    simulation passerait, mais de justesse, et pour rien. On le traverse deux
    fois en flux -- une fois pour compter, une fois pour ecrire -- ce qui coute
    deux decompressions et aucune memoire.
    """
    with z.open("%s.kg" % cat) as brut:
        for ligne in io.TextIOWrapper(brut, encoding="utf-8", newline=""):
            yield ligne.rstrip("\r\n")


def compte(z, cat):
    """{relation: Counter(valeur)} sur la section item-attribut seule.

    Rend aussi les relations du bloc de taxonomie, sans les compter dans les
    valeurs : leurs sujets ne sont pas des produits et la simulation ne les a
    jamais vus. Deux categories en portent -- Amazon_Fashion et
    Clothing_Shoes_and_Jewelry, 131 aretes chacune -- sous la seule relation
    `hasSubtype`, que l'audit ne mesure pas et que F6 ne signale donc pas.
    L'appelant verifie l'intersection plutot que de la supposer vide.
    """
    from collections import Counter, defaultdict
    par_rel = defaultdict(Counter)
    rels_taxo = Counter()
    dans_taxo = False
    for l in _flux(z, cat):
        if not l:
            continue
        if l.startswith(CA.COMMENTAIRE):
            if l.startswith(TAXO):
                dans_taxo = True
            continue
        p = l.split("\t")
        if dans_taxo:
            if len(p) == 3:
                rels_taxo[p[1]] += 1
            continue
        if len(p) == 3:
            par_rel[p[1]][p[2]] += 1
    return par_rel, rels_taxo


def decision(cat, par_rel, signales, seuil):
    """Les relations a decouper, et celles que D6 retire. Decide par le meme
    `mesure_couple` que la simulation : la regle n'a qu'une implementation."""
    gardees, d6, ecartes = set(), set(), set()
    for rel, compteur in par_rel.items():
        if (cat, rel) not in signales:
            continue
        m = CA.mesure_couple(cat, rel, compteur, None,
                             signales[(cat, rel)], seuil)
        if m["etat"] == "retenu":
            (d6 if rel in D6_EXCLUES else gardees).add(rel)
        elif m["etat"] == "ecarte par le ratio":
            ecartes.add(rel)
    return gardees, d6, ecartes


def cibles_d7(cat, par_rel):
    """{relation: set(valeurs a retirer)} pour cette categorie."""
    rels = D7.get(cat)
    if not rels:
        return {}
    langues = set(par_rel.get("hasLanguage", {}))
    out = {}
    for rel in rels:
        compteur = par_rel.get(rel) or {}
        vise = set()
        for v in compteur:
            m = D7_EDITION.match(v)
            if m and m.group(1) in langues:
                vise.add(v)
        if vise:
            out[rel] = vise
    return out


def reecris_source(z, cat, dest, gardees, d7):
    """Ecrit le .kg traite. Retourne le bilan, compte a la ligne."""
    n_lues = n_ecrites = 0
    f6_lig = f6_av = f6_ap = 0
    f6_val = set()
    d7_tri = 0
    d7_val = set()
    exemples = []
    n_taxo = 0
    dans_taxo = False
    with io.open(dest, "w", encoding="utf-8", newline="") as out:
        for l in _flux(z, cat):
            if not l:
                continue
            n_lues += 1
            if l.startswith(CA.COMMENTAIRE):
                if l.startswith(TAXO):
                    dans_taxo = True
                out.write(l + "\r\n")
                n_ecrites += 1
                continue
            # Le bloc de taxonomie passe tel quel : aucune decision ne le
            # concerne, et l'appelant a verifie que ses relations sont hors
            # de `gardees`.
            if dans_taxo:
                n_taxo += 1
                out.write(l + "\r\n")
                n_ecrites += 1
                continue
            p = l.split("\t")
            if len(p) != 3:
                out.write(l + "\r\n")
                n_ecrites += 1
                continue
            rel, val = p[1], p[2]
            if rel in d7 and val in d7[rel]:
                d7_tri += 1
                d7_val.add(val)
                continue                      # le triplet disparait
            if rel in gardees:
                morceaux = decoupe_ligne(val)
                if morceaux:
                    f6_lig += 1
                    f6_val.add((rel, val))
                    f6_av += 1
                    f6_ap += len(morceaux)
                    if len(exemples) < 6:
                        exemples.append((rel, val, morceaux))
                    for m in morceaux:
                        out.write("%s\t%s\t%s\r\n" % (p[0], rel, m))
                        n_ecrites += 1
                    continue
            out.write(l + "\r\n")
            n_ecrites += 1
    return {"lignes_lues": n_lues, "lignes_ecrites": n_ecrites,
            "aretes_taxonomie": n_taxo,
            "f6_lignes": f6_lig, "f6_valeurs": len(f6_val),
            "f6_triplets_avant": f6_av,
            "f6_triplets_apres": f6_ap, "d7_valeurs": len(d7_val),
            "d7_triplets": d7_tri, "exemples": exemples}


def mode_source(args):
    import json
    import zipfile
    signales = CA.couples_signales(args.mesures)
    cats = args.cats or CA.categories(args.source)
    if not os.path.isdir(args.sortie):
        os.makedirs(args.sortie)
    print("%d categories, %d couples signales par F6, seuil %.2f"
          % (len(cats), len(signales), args.seuil))
    print("sortie : %s  (les archives ne sont pas touchees)\n"
          % args.sortie)
    bilans, refusees, echecs = [], [], []
    for i, cat in enumerate(cats, 1):
        t1 = time.time()
        # Le disque externe a decroche trois fois en deux jours. Une coupure
        # ne doit pas couter les 32 autres categories : on reessaie, puis on
        # note l'echec et on continue. Un fichier partiel est efface, jamais
        # garde -- un .kg tronque qui ressemble a un .kg complet est pire que
        # pas de fichier.
        dest = os.path.join(args.sortie, "%s.kg" % cat)
        b = None
        for essai in (1, 2, 3):
            try:
                with zipfile.ZipFile(os.path.join(args.source,
                                                  "%s.zip" % cat)) as z:
                    par_rel, rels_taxo = compte(z, cat)
                    gardees, d6, ecartes = decision(cat, par_rel, signales,
                                                    args.seuil)
                    conflit = sorted(set(rels_taxo) & gardees)
                    if conflit:
                        refusees.append((cat, conflit))
                        print("[%2d/%d] %-32s REFUS : %s est a la fois "
                              "decoupee et relation de taxonomie"
                              % (i, len(cats), cat, ", ".join(conflit)),
                              flush=True)
                        break
                    d7 = cibles_d7(cat, par_rel)
                    b = reecris_source(z, cat, dest, gardees, d7)
                    b["taxonomie_preservee"] = dict(rels_taxo)
                break
            except OSError as e:
                if os.path.exists(dest):
                    os.remove(dest)
                if essai == 3:
                    echecs.append((cat, str(e)))
                    print("[%2d/%d] %-32s ECHEC apres 3 essais : %s"
                          % (i, len(cats), cat, e), flush=True)
                else:
                    print("[%2d/%d] %-32s coupure, nouvel essai (%d/3)"
                          % (i, len(cats), cat, essai), flush=True)
                    time.sleep(5)
        if b is None:
            continue
        b.update({"categorie": cat, "retenues": sorted(gardees),
                  "d6_retirees": sorted(d6), "ecartees_ratio": sorted(ecartes),
                  "d7_relations": sorted(d7), "secondes": round(time.time() - t1, 1)})
        bilans.append(b)
        print("[%2d/%d] %-32s F6 %5d val. dist. %8d->%8d tri. | D7 %3d val. "
              "%5d tri. | %9d->%9d lignes %6.0f s%s"
              % (i, len(cats), cat, b["f6_valeurs"], b["f6_triplets_avant"],
                 b["f6_triplets_apres"], b["d7_valeurs"], b["d7_triplets"],
                 b["lignes_lues"], b["lignes_ecrites"], b["secondes"],
                 ("  [taxo %d preservee]" % b["aretes_taxonomie"])
                 if b["aretes_taxonomie"] else ""),
              flush=True)
    rap = os.path.join(args.sortie, "_bilan_f6_d7.json")
    with io.open(rap, "w", encoding="utf-8") as fh:
        fh.write(json.dumps({"traitees": bilans,
                             "refusees": refusees, "echecs": echecs},
                            indent=1, ensure_ascii=False))
    print("\n%d categories traitees, %d refusees, %d en echec"
          % (len(bilans), len(refusees), len(echecs)))
    for cat, c in refusees:
        print("   REFUS %-30s %s" % (cat, ", ".join(c)))
    for cat, e in echecs:
        print("   ECHEC %-30s %s" % (cat, e))
    tot = lambda k: sum(b[k] for b in bilans)
    print("\n%-32s %s  (%s lignes)"
          % ("TOTAL F6 valeurs distinctes decoupees", tot("f6_valeurs"),
             tot("f6_lignes")))
    print("%-32s %d -> %d" % ("TOTAL F6 triplets", tot("f6_triplets_avant"),
                              tot("f6_triplets_apres")))
    print("%-32s %d valeurs, %d triplets retires"
          % ("TOTAL D7", tot("d7_valeurs"), tot("d7_triplets")))
    print("%-32s %d -> %d" % ("TOTAL lignes", tot("lignes_lues"),
                              tot("lignes_ecrites")))
    # La mesure du 01/12 sur Books fait foi : si le code ne la reproduit pas,
    # c'est le code qui a tort, et on le dit au lieu de publier le fichier.
    for b in bilans:
        if b["categorie"] != "Books":
            continue
        if (b["d7_valeurs"], b["d7_triplets"]) != (98, 6328):
            print("\nALERTE : D7 sur Books donne %d valeurs / %d triplets, "
                  "la mesure du 01/12 en annonce 98 / 6 328."
                  % (b["d7_valeurs"], b["d7_triplets"]))
        else:
            print("\nD7 sur Books : 98 valeurs / 6 328 triplets, conforme a "
                  "la mesure du 01/12.")
    print("\nbilan -> %s" % rap)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--recbole", action="append", dest="jeux", default=[],
                    help="dossier d'un jeu RecBole (repeter pour plusieurs)")
    ap.add_argument("--source-kg", action="store_true", dest="source_kg",
                    help="reecrit les .kg des archives vers --sortie")
    ap.add_argument("--sortie", help="dossier d'attente pour --source-kg")
    ap.add_argument("--categorie", action="append", dest="cats",
                    help="limiter a ces categories (defaut : les 33)")
    ap.add_argument("--source", default=CA.SOURCE_DEFAUT,
                    help="archives v1.2 pour la simulation (defaut %(default)s)")
    ap.add_argument("--mesures", default=os.path.join(RACINE, "audit_valeurs",
                                                      "mesures.csv"))
    ap.add_argument("--seuil-ratio", type=float, default=CA.SEUIL_RATIO,
                    dest="seuil")
    ap.add_argument("--verifier", action="store_true",
                    help="mesure et n'ecrit rien")
    ap.add_argument("--ecrire", action="store_true",
                    help="reecrit les .kg sur place, apres sauvegarde .avant_f6")
    args = ap.parse_args(argv)

    if args.source_kg:
        if not args.sortie:
            raise SystemExit("--source-kg demande --sortie : on n'ecrase pas "
                             "40 Go d'archives sans retour possible.")
        return mode_source(args)
    if not args.cats or len(args.cats) != 1:
        raise SystemExit("le mode --recbole demande exactement une --categorie")
    if not args.jeux:
        raise SystemExit("rien a faire : donner au moins un --recbole")
    if args.ecrire == args.verifier:
        raise SystemExit("choisir --verifier ou --ecrire")

    t0 = time.time()
    gardees, ecartees, lignes = retenus(args.cats[0], args.source,
                                        args.mesures, args.seuil)
    print("%s : %d couples F6 simules, seuil %.2f, %.0f s"
          % (args.cats[0], len(lignes), args.seuil, time.time() - t0))
    print("  retenues  : %s" % (", ".join(sorted(gardees)) or "aucune"))
    print("  D6 retire : %s" % (", ".join(sorted(ecartees)) or "aucune"))
    ecartes = [l["rel"] for l in lignes if l["etat"] == "ecarte par le ratio"]
    print("  ecartees par le ratio : %s" % (", ".join(sorted(ecartes))
                                            or "aucune"))
    if not gardees:
        print("rien a decouper dans cette categorie")
        return 0

    for dossier in args.jeux:
        chemin = kg_du_jeu(dossier)
        dest = None
        if args.ecrire:
            sauve = chemin + ".avant_f6"
            if not os.path.exists(sauve):
                with io.open(chemin, "rb") as a, io.open(sauve, "wb") as b:
                    b.write(a.read())
            dest = chemin
        b = traite_kg(chemin, gardees, dest)
        print("\n%s" % os.path.basename(chemin))
        print("  valeurs decoupees   : %d" % b["valeurs_touchees"])
        print("  triplets            : %d -> %d"
              % (b["triplets_avant"], b["triplets_apres"]))
        print("  lignes du fichier   : %d -> %d"
              % (b["lignes_avant"], b["lignes_apres"]))
        if b["doublons"]:
            print("  ATTENTION %d arete(s) en double creee(s) :"
                  % len(b["doublons"]))
            for d in b["doublons"][:5]:
                print("      %s" % (" | ".join(d)))
        else:
            print("  aretes en double    : aucune")
        for rel, v, m in b["exemples"]:
            print("  ex. %s : [%s] -> %s"
                  % (rel, v, " + ".join("[%s]" % x for x in m)))
        if dest:
            print("  ECRIT (sauvegarde : %s.avant_f6)"
                  % os.path.basename(chemin))
    if args.verifier:
        print("\nrien n'a ete ecrit")
    return 0


if __name__ == "__main__":
    sys.exit(main())
