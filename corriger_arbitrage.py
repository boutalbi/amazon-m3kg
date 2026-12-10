#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""F6 : le decoupage des separateurs residuels, decide par la mesure.

`corriger_mecanique.py` traite les quatre drapeaux qui ne demandent aucun
jugement. F6 en demandait un. Il a d'abord ete rendu sous la forme de cinq
regles (`v1.2/arbitrages/F6_separateurs.md`) dont l'une, R3, s'appuyait sur la
famille d'operateurs de la relation. La simulation a montre que ce critere-la
ne tient pas, et ce fichier porte celui qui le remplace.

CE QUE LA PREMIERE SIMULATION A MONTRE
--------------------------------------
Le cout d'une erreur n'est pas symetrique. Ne pas decouper laisse un attribut
multivalue sous forme de chaine opaque : le defaut se voit et se repare.
Decouper a tort fabrique une entite qui n'existe pas -- un pays « Republic
Of », un studio « Millennium » -- et celle-la ne se distingue plus d'une vraie
valeur. Le bon compteur est donc le nombre de valeurs CREEES par le decoupage.

Mesure sur les 33 categories : R3 par famille decoupait 12 232 valeurs en
creant 10 361 valeurs nouvelles, soit 0,85 entite fabriquee par valeur
decoupee. Et les couples que la famille ne resolvait PAS se decoupaient bien
mieux -- 0,27 -- avec `hasDosageForm` a 0,02, `hasShadeMaterial` a 0,02,
`hasHandleMaterial` a 0,04. La famille etait anti-correlee avec la justesse du
decoupage.

LE CRITERE QUI LA REMPLACE
--------------------------
Un vrai attribut multivalue se decoupe en morceaux QUI EXISTENT DEJA comme
valeur de la relation : « English, Spanish » donne « English » et « Spanish »,
que des milliers de produits portent deja. Un faux se decoupe en morceaux que
personne d'autre ne porte. Le critere est donc, couple par couple :

    ratio = valeurs nouvelles creees / valeurs decoupees  <  seuil

Il ne se calcule qu'APRES avoir simule le decoupage du couple, ce qui est
exactement pourquoi ce script mesure tout avant de retenir quoi que ce soit.
Le seuil par defaut est 0,25 ; le rapport montre de toute facon ce que chaque
seuil retiendrait, pour que le choix reste visible.

LES REGLES QUI RESTENT DES EXCEPTIONS NOMMEES
---------------------------------------------
  R1  ne jamais decouper sur « & ». `hasMainCategory` le prouve seul : « & » y
      declenche 91 % des signalements et chaque valeur est un libelle de la
      taxonomie Amazon -- « Tools & Home Improvement ». Le separateur est donc
      absent du jeu de decoupe, pour toutes les relations.
  R2  les relations nommantes sont exclues : `hasBrand`, `hasPublisher`,
      `hasRecordLabel`, `hasDeveloper`, `hasArtist`, `hasProducer`,
      `hasAuthor`, et -- ajoute apres mesure -- `hasStudio`. La virgule y
      introduit un suffixe juridique dans 75 a 93 % des cas (« Caleres, Inc »,
      « Kessinger Publishing, LLC »). Sur `hasArtist` le suffixe est a 0 %,
      mais la virgule est soit un patronyme inverse (« Presley, Elvis ») soit
      une liste de membres (« Emerson, Lake & Palmer ») : rien ne les
      distingue automatiquement. `hasStudio` a ete ajoute parce que la
      simulation y a trouve « Alchemy / Millennium » (ratio 1,57).
  R4  les libelles de taxonomie sont exclus : `hasCategory`,
      `hasMainCategory`, et `hasCountryOfOrigin`. Ce dernier est un artefact
      d'ISO 3166, present dans 23 categories : « Korea, Republic Of » donnerait
      « Republic Of », qui n'est pas un pays. « Taiwan, Province Of China » et
      « Virgin Islands, U.S. » relevent du meme cas.
  R5  (Movies_and_TV, hasStore) est exclu : ses valeurs sont des blocs de
      generique -- « Various (Actor, Director) Rated: NR Format: DVD ». La
      virgule y est reelle, mais la decouper donnerait « Rated: NR » comme nom
      de magasin. C'est un defaut d'extraction distinct.
  R6  `hasSize` et `hasEdition` sont exclus : la virgule n'y separe pas une
      liste. `hasSize` portait a lui seul 9 019 des 12 232 valeurs et 8 830 des
      10 361 entites creees, pour un ratio de 0,98 -- « small, medium, large »
      est defendable, « mens 7 / ladies 8 » ne l'est pas. `hasEdition` (0,72)
      coupe « 1st Edition, Kindle Edition » en deux faits dont l'un n'existe
      nulle part ailleurs.

Les exceptions nommees l'emportent sur le critere mesure : R1 > R5 > R4 > R6 >
R2 > ratio.

COMPLETER FAMILLES SERAIT UNE AUTRE AFFAIRE
-------------------------------------------
La famille d'operateurs n'est plus un critere ici, seulement une colonne du
rapport. Elle reste non resolue pour 151 des 318 couples signales. La completer
dans `sample_annotation.py` serait plus propre, mais FAMILLES est aussi ce qui
departage les relations nommantes des non nommantes dans F14 : y toucher
deplacerait les comptes d'un autre drapeau. On ne le fait pas.

    python corriger_arbitrage.py --simuler
    python corriger_arbitrage.py --simuler --seuil-ratio 0.10
    python corriger_arbitrage.py --simuler --rapport v1.2/arbitrages/F6_simulation.md

L'ecriture (`--ecrire`) n'est volontairement pas implementee tant que les
compteurs n'ont pas ete lus et le seuil choisi : F6 est le seul drapeau qui
modifie le graphe publie, donc le seul qui impose de reconstruire les archives,
de regenerer les .nt.gz et de relancer les runs aval des categories touchees.
"""
import argparse
import io
import os
import re
import sys
import time
import zipfile
from collections import Counter, defaultdict

RACINE = os.path.dirname(os.path.abspath(__file__))
SOURCE_DEFAUT = os.path.normpath(os.path.join(RACINE, os.pardir, os.pardir,
                                              "v1.2", "zenodo"))
COMMENTAIRE = "# "
SEUIL_RATIO = 0.25
SEUILS_MONTRES = (0.05, 0.10, 0.25, 0.50)

# R1 : « & » est absent de ce jeu, et c'est la regle elle-meme.
DECOUPE = re.compile(r"[;|]|,\s|\s/\s")

# Le suffixe juridique : ce qui distingue « Caleres, Inc » de « Glass, Metal ».
# Il n'est plus un critere de decision, seulement une colonne du rapport : le
# ratio le subsume, et le mesurer reste utile pour relire une exclusion.
SUFFIXE = re.compile(
    r",\s*(?:inc|llc|l\.l\.c|ltd|limited|co|corp|corporation|incorporated|"
    r"company|gmbh|ag|bv|nv|sa|sas|sarl|srl|spa|plc|llp|lp|pty|kk|oy|ab|as)"
    r"\b\.?", re.I)

R2_NOMMANTES = ("hasBrand", "hasPublisher", "hasRecordLabel", "hasDeveloper",
                "hasArtist", "hasProducer", "hasAuthor", "hasStudio")
R4_LIBELLES = ("hasCategory", "hasMainCategory", "hasCountryOfOrigin")
R5_EXCEPTIONS = (("Movies_and_TV", "hasStore"),)
R6_NON_LISTES = ("hasSize", "hasEdition")

# Les signalements de F6, pour ne mesurer que les couples que l'audit designe.
F6 = re.compile(r"F6 separateurs (\d+)")


def milliers(n):
    return "{:,}".format(n).replace(",", " ")


def terminateur(texte):
    """« \\r\\n » ou « \\n », selon ce que le fichier emploie. Les .kg publies
    sont en CRLF : decouper sur « \\n » sans le voir laisse un « \\r » a la fin
    de chaque valeur, et toutes recevraient une decision."""
    return "\r\n" if "\r\n" in texte[:65536] else "\n"


def lis_kg(octets):
    """{relation: Counter(valeur)}, convention de commentaire des exportateurs :
    diese SUIVI D'UNE ESPACE."""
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


def familles_des_relations(cat):
    """Importee d'audit_valeurs.py plutot que recopiee : FAMILLES et PRECEDENCE
    n'ont qu'une source dans le depot, et la resolution par categorie qu'une
    implementation. Informative seulement depuis que le ratio decide."""
    sys.path.insert(0, RACINE)
    from audit_valeurs import familles_des_relations as f
    return f(cat)


def couples_signales(mesures):
    """{(categorie, relation): valeurs signalees} depuis la colonne drapeaux."""
    if not os.path.exists(mesures):
        raise SystemExit("introuvable : %s\nLancer d'abord audit_valeurs.py."
                         % mesures)
    lignes = io.open(mesures, encoding="utf-8-sig").read().split("\n")
    entete = lignes[0].strip("\r").split(";")
    ic, ir, idr = (entete.index("categorie"), entete.index("relation"),
                   entete.index("drapeaux"))
    out = {}
    for l in lignes[1:]:
        l = l.strip("\r")
        if not l:
            continue
        p = l.split(";")
        if len(p) <= idr:
            continue
        for champ in p[idr].split("|"):
            m = F6.search(champ)
            if m:
                out[(p[ic], p[ir])] = int(m.group(1))
    return out


def parts(valeur):
    """Les morceaux d'une valeur, vides et doublons immediats retires."""
    vus, out = set(), []
    for m in DECOUPE.split(valeur):
        m = m.strip().strip(",;|/").strip()
        if not m or m in vus:
            continue
        vus.add(m)
        out.append(m)
    return out


def exclusion(cat, rel):
    """La regle nommee qui exclut le couple, ou None s'il est candidat.

    Ordre : R1 > R5 > R4 > R6 > R2. R1 n'apparait pas, elle est dans DECOUPE.
    """
    if (cat, rel) in R5_EXCEPTIONS:
        return "R5 bloc de generique"
    if rel in R4_LIBELLES:
        return "R4 libelle de taxonomie"
    if rel in R6_NON_LISTES:
        return "R6 la virgule n'est pas une liste"
    if rel in R2_NOMMANTES:
        return "R2 relation nommante"
    return None


def mesure_couple(cat, rel, compteur, famille, signales, seuil):
    """Simule le decoupage d'un couple et le classe. N'ecrit rien."""
    a_virgule = [v for v in compteur if ", " in v]
    n_suffixe = sum(1 for v in a_virgule if SUFFIXE.search(v))

    separables, triplets_av, triplets_ap = [], 0, 0
    neuves, triplets_neufs = set(), 0
    for v, n in compteur.items():
        if not DECOUPE.search(v):
            continue
        p = parts(v)
        if len(p) < 2:
            continue
        separables.append((n, v, p))
        triplets_av += n
        triplets_ap += n * len(p)
        inedits = [x for x in p if x not in compteur]
        neuves.update(inedits)
        # Les aretes que le decoupage FABRIQUE : celles qui pointeraient sur
        # une valeur inexistante. C'est la masse du risque, quand le ratio
        # n'en est que le compte.
        triplets_neufs += n * len(inedits)
    separables.sort(reverse=True)

    ratio = (len(neuves) / float(len(separables))) if separables else None
    excl = exclusion(cat, rel)
    if excl:
        etat = "exclu"
    elif not separables:
        etat = "rien a decouper"
    elif ratio < seuil:
        etat = "retenu"
    else:
        etat = "ecarte par le ratio"

    return {
        "cat": cat, "rel": rel, "famille": famille,
        "signales": signales, "distincts": len(compteur),
        "triplets": sum(compteur.values()),
        "a_virgule": len(a_virgule),
        "taux_suffixe": (n_suffixe / float(len(a_virgule))
                         if a_virgule else 0.0),
        "regle": excl or "ratio", "etat": etat,
        "valeurs_separables": len(separables),
        "triplets_avant": triplets_av, "triplets_apres": triplets_ap,
        "valeurs_neuves": len(neuves), "triplets_neufs": triplets_neufs,
        "ratio": ratio,
        "exemples": separables[:6],
    }


def simule_categorie(cat, source, signales, seuil):
    """Un .kg, lu une fois."""
    src = os.path.join(source, "%s.zip" % cat)
    if not os.path.exists(src):
        raise SystemExit("introuvable : %s" % src)
    with zipfile.ZipFile(src) as z:
        par_rel = lis_kg(z.read("%s.kg" % cat))
    fams = familles_des_relations(cat)
    return [mesure_couple(cat, rel, compteur, fams.get(rel),
                          signales[(cat, rel)], seuil)
            for rel, compteur in par_rel.items() if (cat, rel) in signales]


def categories(source):
    """Les archives qui sont une categorie.

    `v1.2/zenodo` porte 34 zip pour 33 categories : `head_to_head_subsets.zip`
    est un jeu derive et ne contient pas de `<nom>.kg`. On exige donc la
    presence du membre plutot que de se fier a l'extension.
    """
    out = []
    for n in sorted(os.listdir(source)):
        if not n.endswith(".zip"):
            continue
        cat = n[:-4]
        try:
            with zipfile.ZipFile(os.path.join(source, n)) as z:
                z.getinfo("%s.kg" % cat)
        except (KeyError, zipfile.BadZipFile):
            print("ignore : %s ne porte pas de %s.kg" % (n, cat))
            continue
        out.append(cat)
    return out


def totaux(lignes):
    return (len(lignes),
            sum(l["valeurs_separables"] for l in lignes),
            sum(l["triplets_avant"] for l in lignes),
            sum(l["triplets_apres"] for l in lignes),
            sum(l["valeurs_neuves"] for l in lignes),
            sum(l["triplets_neufs"] for l in lignes))


def balaye(lignes, seuils):
    """Ce que chaque seuil retiendrait, parmi les couples candidats."""
    cand = [l for l in lignes if l["regle"] == "ratio" and l["ratio"] is not None]
    return [(s, totaux([l for l in cand if l["ratio"] < s])) for s in seuils]


def ecris_rapport(chemin, lignes, seuil, duree):
    d = os.path.dirname(chemin)
    if d and not os.path.isdir(d):
        os.makedirs(d)
    f = io.open(chemin, "w", encoding="utf-8")
    f.write(u"<!-- Simulation ecrite par corriger_arbitrage.py --simuler. "
            u"Aucune ecriture dans le graphe. -->\n\n")
    f.write(u"# F6 — ce que le découpage ferait, décidé par le ratio\n\n")
    f.write(u"Relevé du %s, %.0f s. Source : les `.kg` de `v1.2/zenodo`, lus "
            u"une fois par catégorie. **Rien n'a été écrit.**\n\n"
            % (time.strftime("%Y-%m-%d %H:%M"), duree))
    f.write(u"Le critère n'est plus la famille d'opérateurs mais la mesure du "
            u"découpage lui-même : **un couple n'est retenu que si les morceaux "
            u"qu'il produit existent déjà**, pour la plupart, comme valeur de "
            u"la relation. Le ratio est `valeurs nouvelles / valeurs "
            u"découpées`, et le seuil retenu ici est **%.2f**.\n\n" % seuil)

    retenus = [l for l in lignes if l["etat"] == "retenu"]
    ecartes = [l for l in lignes if l["etat"] == "ecarte par le ratio"]
    exclus = [l for l in lignes if l["etat"] == "exclu"]
    rien = [l for l in lignes if l["etat"] == "rien a decouper"]

    f.write(u"## Le résultat, en une ligne\n\n")
    f.write(u"| | couples | valeurs découpées | triplets avant → après | "
            u"valeurs nouvelles | arêtes fabriquées | ratio |\n"
            u"|---|---:|---:|---:|---:|---:|---:|\n")
    for nom, sel in ((u"**retenus**", retenus),
                     (u"écartés par le ratio", ecartes),
                     (u"exclus par une règle nommée", exclus),
                     (u"rien à découper", rien)):
        n, v, av, ap, ne, tn = totaux(sel)
        f.write(u"| %s | %d | %s | %s → %s | %s | %s | %s |\n"
                % (nom, n, milliers(v), milliers(av), milliers(ap),
                   milliers(ne), milliers(tn),
                   ("%.2f" % (ne / float(v))) if v else u"—"))
    f.write(u"\n« Arêtes fabriquées » compte les triplets qui pointeraient sur "
            u"une valeur inexistante avant le découpage. Le ratio en est le "
            u"compte, cette colonne en est la masse.\n\n")

    f.write(u"## Ce que chaque seuil retiendrait\n\n")
    f.write(u"| seuil | couples | valeurs découpées | triplets avant → après |"
            u" valeurs nouvelles | arêtes fabriquées |\n"
            u"|---|---:|---:|---:|---:|---:|\n")
    for s, (n, v, av, ap, ne, tn) in balaye(lignes, SEUILS_MONTRES):
        marque = u"**" if abs(s - seuil) < 1e-9 else u""
        f.write(u"| %s%.2f%s | %d | %s | %s → %s | %s | %s |\n"
                % (marque, s, marque, n, milliers(v), milliers(av),
                   milliers(ap), milliers(ne), milliers(tn)))
    f.write(u"\n")

    def table(titre, sel, note=None):
        f.write(u"## %s — %d couples\n\n" % (titre, len(sel)))
        if note:
            f.write(note + u"\n\n")
        if not sel:
            f.write(u"*aucun*\n\n")
            return
        f.write(u"| catégorie | relation | famille | ratio | valeurs "
                u"découpées | valeurs nouvelles | triplets avant → après | "
                u"arêtes fabriquées | exemples |\n"
                u"|---|---|---|---:|---:|---:|---:|---:|---|\n")
        for l in sel:
            ex = u" · ".join(u"`%s` → %s" % (v, u" + ".join(u"`%s`" % x
                                                            for x in p))
                             for _, v, p in l["exemples"][:2])
            f.write(u"| %s | `%s` | %s | %s | %s | %s | %s → %s | %s | %s |\n"
                    % (l["cat"], l["rel"], l["famille"] or u"non résolue",
                       (u"%.2f" % l["ratio"]) if l["ratio"] is not None
                       else u"—",
                       milliers(l["valeurs_separables"]),
                       milliers(l["valeurs_neuves"]),
                       milliers(l["triplets_avant"]),
                       milliers(l["triplets_apres"]),
                       milliers(l["triplets_neufs"]), ex))
        f.write(u"\n")

    table(u"Les couples retenus",
          sorted(retenus, key=lambda l: -l["triplets_avant"]),
          u"Classés par le nombre de triplets concernés. Le découpage y "
          u"réutilise le vocabulaire existant de la relation.")
    table(u"Les couples écartés par le ratio",
          sorted(ecartes, key=lambda l: -l["triplets_avant"]),
          u"Le découpage y fabriquerait trop d'entités. Ce sont les candidats "
          u"à relire si le seuil devait bouger.")

    f.write(u"## Les couples exclus par une règle nommée\n\n")
    f.write(u"| catégorie | relation | règle | valeurs signalées | "
            u"valeurs à virgule | dont suffixe juridique | ratio qu'il aurait "
            u"eu |\n|---|---|---|---:|---:|---:|---:|\n")
    for l in sorted(exclus, key=lambda l: -l["signales"]):
        f.write(u"| %s | `%s` | %s | %s | %s | %.0f %% | %s |\n"
                % (l["cat"], l["rel"], l["regle"], milliers(l["signales"]),
                   milliers(l["a_virgule"]), 100 * l["taux_suffixe"],
                   (u"%.2f" % l["ratio"]) if l["ratio"] is not None
                   else u"—"))
    f.close()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--categorie", action="append", dest="cats")
    ap.add_argument("--source", default=SOURCE_DEFAUT)
    ap.add_argument("--mesures", default=os.path.join(RACINE, "audit_valeurs",
                                                      "mesures.csv"))
    ap.add_argument("--seuil-ratio", type=float, default=SEUIL_RATIO,
                    dest="seuil",
                    help="valeurs nouvelles / valeurs decoupees en dessous de "
                         "quoi un couple est retenu (defaut %.2f)"
                         % SEUIL_RATIO)
    ap.add_argument("--rapport")
    ap.add_argument("--simuler", action="store_true",
                    help="seul mode implemente : mesure et n'ecrit rien")
    args = ap.parse_args(argv)

    if not args.simuler:
        raise SystemExit(
            "REFUS : seul --simuler est implemente.\n"
            "F6 est le seul drapeau qui modifie le graphe publie : il impose\n"
            "de reconstruire les archives, de regenerer les .nt.gz et de\n"
            "relancer les runs aval. L'ecriture n'est ouverte qu'une fois les\n"
            "compteurs de la simulation lus et le seuil choisi.")

    signales = couples_signales(args.mesures)
    cats = args.cats or categories(args.source)
    print("%d categories, %d couples signales par F6, seuil %.2f"
          % (len(cats), len(signales), args.seuil))

    t0 = time.time()
    lignes = []
    for i, cat in enumerate(cats, 1):
        t1 = time.time()
        l = simule_categorie(cat, args.source, signales, args.seuil)
        lignes.extend(l)
        print("[%2d/%d] %-32s %3d couples F6  %6.0f s"
              % (i, len(cats), cat, len(l), time.time() - t1), flush=True)

    print("\n%-28s %8s %10s %13s %13s %10s %12s"
          % ("etat", "couples", "valeurs", "tripl. av.", "tripl. ap.",
             "neuves", "ar. fabr."))
    for etat in ("retenu", "ecarte par le ratio", "exclu", "rien a decouper"):
        n, v, av, ap, ne, tn = totaux([l for l in lignes
                                       if l["etat"] == etat])
        print("%-28s %8d %10s %13s %13s %10s %12s"
              % (etat, n, milliers(v), milliers(av), milliers(ap),
                 milliers(ne), milliers(tn)))

    print("\nce que chaque seuil retiendrait :")
    print("%-8s %8s %10s %13s %13s %10s %12s"
          % ("seuil", "couples", "valeurs", "tripl. av.", "tripl. ap.",
             "neuves", "ar. fabr."))
    for s, (n, v, av, ap, ne, tn) in balaye(lignes, SEUILS_MONTRES):
        print("%-8.2f %8d %10s %13s %13s %10s %12s"
              % (s, n, milliers(v), milliers(av), milliers(ap), milliers(ne),
                 milliers(tn)))

    if args.rapport:
        ecris_rapport(args.rapport, lignes, args.seuil, time.time() - t0)
        print("\nrapport -> %s" % args.rapport)
    print("rien n'a ete ecrit dans le graphe")


if __name__ == "__main__":
    main()
