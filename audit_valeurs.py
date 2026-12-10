#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Audit des valeurs du graphe : par categorie, par relation, le vocabulaire
reellement produit, et ce qui y cloche.

Le rapport de relecture demande une validation des triplets. Les comptes
agreges n'y suffisent pas : une relation peut afficher un nombre de triplets
parfaitement normal et porter un vocabulaire absurde. Ce script sort donc, pour
chaque couple (categorie, relation), la LISTE des valeurs distinctes -- entiere
quand le vocabulaire est ferme, echantillonnee sinon -- accompagnee de dix
mesures qui disent si cette liste a l'allure d'un vocabulaire controle ou d'un
champ de texte libre deguise.

Le principe : une anomalie se MESURE, elle ne se decrete pas. Chaque drapeau
ci-dessous est un compte, et le rapport donne toujours les exemples qui l'ont
declenche, pour qu'on puisse contredire le script en regardant les valeurs.

Les dix mesures, et ce que chacune attrape :

  F1  ouverte        le vocabulaire depasse le seuil de cloture. Ce n'est pas
                     une faute en soi -- une marque est ouverte par nature --
                     mais c'est la condition de lecture de tout le reste.
  F2  explosion      cette relation a ici BEAUCOUP plus de valeurs que dans
                     les autres categories qui la portent. C'est le signal le
                     plus fort du lot, parce qu'il se passe de tout jugement
                     exterieur : la relation est son propre temoin. hasColor a
                     12 valeurs quelque part et 6 950 ailleurs ; l'un des deux
                     est faux.
  F3  hapax          part des valeurs vues UNE seule fois. Un vocabulaire
                     controle en a peu ; du texte libre en est fait.
  F4  quasi-id       distincts / triplets proche de 1 : chaque produit a sa
                     propre valeur, donc ce n'est pas un attribut partage,
                     donc la relation ne connecte rien.
  F5  longues        des valeurs de 80 caracteres ne sont pas des attributs,
                     ce sont des descriptions.
  F6  separateurs    des virgules, points-virgules ou barres subsistent dans
                     les valeurs : un decoupage multivalue a ete manque.
  F7  numeriques     des valeurs purement numeriques dans une relation qui
                     n'est pas une mesure : une taille ou un poids s'est
                     egare dans un champ qualitatif.
  F8  casse          deux valeurs qui ne different que par la casse ou les
                     accents : la canonicalisation les a laissees passer.
  F9  artefacts      entites HTML, URL, caracteres de controle, emoji.
  F10 collisions     la meme valeur sous deux relations de la meme categorie
                     (« Queen » en couleur et en taille) : au moins une des
                     deux extractions se trompe.

Sorties, dans audit_valeurs/ :

  SYNTHESE.md            le classement des anomalies, toutes categories
  <CATEGORIE>.md         une page par categorie : le tableau des relations,
                         puis pour chacune sa liste de valeurs et ses exemples
                         fautifs
  mesures.csv            la meme chose pour une feuille de calcul
  listes/<CAT>.txt       le vocabulaire complet, pour relire a la main

    python audit_valeurs.py                  toutes les categories
    python audit_valeurs.py --categorie Books --categorie Gift_Cards
    python audit_valeurs.py --seuil-ferme 80
"""
import argparse
import csv
import io
import json
import os
import re
import sys
import time
import unicodedata
from collections import Counter, defaultdict

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)
import archive_reader as A                                      # noqa: E402

RAPPORTS = os.path.join(RACINE, "out_final", "reports")
SORTIE = os.path.join(RACINE, "audit_valeurs")
ARCHIVES = "archives/zenodo"
TAXO = "# taxonomie"

# --- seuils ----------------------------------------------------------------
# Choisis pour etre explicables, pas pour flatter le resultat. Ils sont tous
# en option de ligne de commande, et le rapport les rappelle en tete.
SEUIL_FERME = 60        # au-dela, le vocabulaire est dit ouvert
SEUIL_EXPLOSION = 10.0  # x fois la mediane des autres categories
SEUIL_HAPAX = 0.50
SEUIL_QUASI_ID = 0.50
SEUIL_LONGUE = 80       # caracteres
PART_LONGUES = 0.01
PART_SEPARATEURS = 0.01
PART_NUMERIQUES = 0.05
# F13 : une paire de relations n'est signalee que si les valeurs qu'elles
# partagent portent au moins ce nombre d'aretes dans l'une des deux. En
# dessous d'un millier d'aretes, un homonyme dans un vocabulaire ouvert n'est
# pas actionnable.
SEUIL_TRAFIC = 1000
# F14 : nombre de valeurs les plus frequentes retenues par relation pour
# l'index entre categories. « Frequente » est la premisse du detecteur, donc
# s'arreter aux 500 premieres n'est pas un compromis : c'est la definition.
TOP_GLOBAL = 500
CAP_LISTE = 1000        # valeurs ecrites au plus par relation dans listes/
EXEMPLES = 8            # exemples fautifs montres par drapeau

# Relations dont la valeur EST une mesure, ou un code numerique legitime : y
# trouver du numerique est normal.
#
# Les cinq derniers mots ont ete ajoutes apres arbitrage de F7 : le motif
# d'origine signalait `hasResolution` (« 1024 x 600 »), `hasHardinessZone`
# (une zone de rusticite USDA EST un nombre), `hasGradeLevel` (« 7 - 9 »),
# `hasNumberOfStrings` (6 cordes) et `hasEra` (« 1980s »), soit 1 033 valeurs
# sur 11 830, alors que le numerique y est la bonne valeur. Mesure faite avant
# la modification : ces cinq mots n'exemptent aucune relation autre que ces
# cinq-la, donc aucun signalement legitime n'est eteint au passage.
MESURE = re.compile(r"(Weight|Volume|Capacity|Size|Range|Count|Age|Load|"
                    r"Length|Year|Pack|Page|Runtime|Player|Voltage|"
                    r"Zone|Number|Resolution|Era|Grade)")

SEPARATEURS = re.compile(r"[;|]|,\s|\s/\s|\s&\s")
# Artefact propre a Amazon : la fiche tronque une liste de contributeurs et
# ecrit « & 3 More » a la fin. La valeur gardee est donc incomplete PAR
# CONSTRUCTION, et aucune normalisation ne la repare.
TRONCATURE = re.compile(r"&\s*\d+\s*More\b|\band\s+\d+\s+more\b|\.{3}$", re.I)
NUMERIQUE = re.compile(r"^[\d][\d\s.,/x×-]*(?:\s*[a-zA-Z\"']{1,8})?$")
URL = re.compile(r"https?://|www\.")
ENTITE = re.compile(r"&(?:amp|lt|gt|quot|nbsp|#\d+);", re.I)
CONTROLE = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")


def est_emoji(c):
    """Vrais emoji seulement. Le bloc 0x2600-0x27BF a ete essaye et retire :
    il contient l'etoile noire ★, qui appartient legitimement a des noms de
    groupes japonais comme 恵比寿★マスカッツ. Signaler ceux-la comme
    artefacts aurait decredibilise les vrais signalements."""
    o = ord(c)
    return (0x1F300 <= o <= 0x1FAFF or 0xFE00 <= o <= 0xFE0F
            or 0x1F1E6 <= o <= 0x1F1FF)


def pli(v):
    """Forme repliee : sans casse, sans accents. Deux valeurs qui donnent la
    meme forme auraient du etre fusionnees par la canonicalisation."""
    d = unicodedata.normalize("NFKD", v.casefold())
    return "".join(c for c in d if not unicodedata.combining(c)).strip()


# ---------------------------------------------------------------------------
def mediane(xs):
    xs = sorted(xs)
    n = len(xs)
    if not n:
        return 0.0
    return float(xs[n // 2]) if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2.0


def densite(distincts, triplets):
    r"""Richesse de vocabulaire corrigee du volume.

    Comparer les nombres bruts de valeurs distinctes d'une categorie a l'autre
    ne mesure que la taille des categories : Digital_Music a forcement moins
    de marques que Home_and_Kitchen, sans que rien n'aille mal. La premiere
    version de ce script s'y est laisse prendre et signalait un
    « effondrement » sur toutes les petites categories.

    On divise donc par la racine du nombre de triplets. C'est la loi de Heaps
    -- le vocabulaire croit comme n^beta avec beta < 1 -- prise a beta = 0,5 :
    une approximation, mais qui retire l'essentiel de l'effet de taille et
    laisse comparables des categories de volumes tres differents."""
    return distincts / (triplets ** 0.5) if triplets else 0.0


def attendus_depuis_csv(chemin):
    r"""Reference tiree d'un mesures.csv produit par une passe precedente,
    donc des comptes releves dans les .kg eux-memes.

    Pourquoi cette option existe : la premiere passe prenait sa reference dans
    les .report.json, et c'est elle qui a montre que ces rapports surestiment
    le nombre de valeurs distinctes sur 51 couples -- 1 768 101 auteurs
    annonces pour Books contre 1 312 433 reellement presents, a triplets
    identiques. Comparer les comptes du graphe a une reference tiree d'une
    autre population biaisait F2 et F12. Une fois les vrais comptes mesures,
    l'audit peut servir de propre temoin, et le calcul devient coherent."""
    par = defaultdict(dict)
    with io.open(chemin, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh, delimiter=";"):
            n = int(r["triplets"])
            if n:
                par[r["relation"]][r["categorie"]] = (int(r["distincts"]), n)
    return par


def attendus_par_relation():
    """Pour chaque relation, sa densite de vocabulaire dans chaque categorie
    qui la porte. Lue des rapports : pas besoin de relire les graphes, et cela
    donne a chaque relation son propre temoin."""
    par = defaultdict(dict)
    for nom in sorted(os.listdir(RAPPORTS)):
        if not nom.endswith(".report.json"):
            continue
        cat = nom[: -len(".report.json")]
        r = json.load(io.open(os.path.join(RAPPORTS, nom), encoding="utf-8"))
        for rel, st in (r.get("relations") or {}).items():
            if isinstance(st, dict) and st.get("triples"):
                par[rel][cat] = (st.get("distinct_normalized") or 0,
                                 st["triples"])
    return par


def categories():
    return sorted(n[: -len(".report.json")]
                  for n in os.listdir(RAPPORTS) if n.endswith(".report.json"))


# ---------------------------------------------------------------------------
def lis_categorie(cat):
    """Un seul passage sur le .kg : les valeurs de chaque relation, avec leur
    frequence. Les aretes de taxonomie sont tenues a part, leur sujet n'etant
    pas un produit."""
    par_rel = defaultdict(Counter)
    taxo = defaultdict(Counter)
    dans_taxo = False
    for ligne in A.open_file(cat, ".kg"):
        if ligne.startswith("# "):
            if ligne.startswith(TAXO):
                dans_taxo = True
            continue
        p = ligne.rstrip("\n").split("\t")
        if len(p) != 3:
            continue
        (taxo if dans_taxo else par_rel)[p[1]][p[2]] += 1
    return par_rel, taxo


def analyse(cat, rel, valeurs, attendus, seuils):
    """Les dix mesures pour une relation d'une categorie."""
    n_trip = sum(valeurs.values())
    n_dist = len(valeurs)
    d = {"categorie": cat, "relation": rel, "triplets": n_trip,
         "distincts": n_dist, "drapeaux": [], "exemples": {}}
    if not n_dist:
        return d

    d["ratio"] = n_dist / float(n_trip)
    hapax = sum(1 for v in valeurs.values() if v == 1)
    d["hapax"] = hapax / float(n_dist)
    longueurs = [len(v) for v in valeurs]
    d["long_max"] = max(longueurs)
    d["long_med"] = mediane(longueurs)
    d["top"] = valeurs.most_common(10)

    # F1 ouverte
    if n_dist > seuils["ferme"]:
        d["drapeaux"].append("F1 ouverte")

    # F2 explosion : la relation comparee a elle-meme ailleurs, a volume
    # corrige. On compare des densites, jamais des comptes bruts.
    d["densite"] = densite(n_dist, n_trip)
    autres = [densite(dd, nn)
              for c, (dd, nn) in (attendus.get(rel) or {}).items()
              if c != cat and nn]
    if autres:
        m = mediane(autres)
        d["densite_ailleurs"] = m
        d["n_autres_cat"] = len(autres)
        # equivalent en nombre de valeurs, pour que le tableau reste lisible
        d["attendu"] = m * (n_trip ** 0.5)
        if m > 0 and d["densite"] >= m * seuils["explosion"] and n_dist > 50:
            d["facteur"] = d["densite"] / m
            d["drapeaux"].append("F2 explosion x%.0f" % d["facteur"])

    # F3 hapax
    if d["hapax"] >= seuils["hapax"] and n_dist > 20:
        d["drapeaux"].append("F3 hapax %.0f%%" % (100 * d["hapax"]))
        d["exemples"]["F3 hapax"] = [v for v, n in valeurs.items()
                                     if n == 1][:EXEMPLES]

    # F4 quasi-identifiant
    if d["ratio"] >= seuils["quasi_id"] and n_trip > 100:
        d["drapeaux"].append("F4 quasi-identifiant %.2f" % d["ratio"])

    # F5 valeurs longues
    longues = [v for v in valeurs if len(v) > seuils["longue"]]
    if longues and len(longues) / float(n_dist) >= PART_LONGUES:
        d["drapeaux"].append("F5 longues %d" % len(longues))
        d["exemples"]["F5 longues"] = sorted(longues, key=len,
                                             reverse=True)[:EXEMPLES]

    # F6 separateurs residuels
    seps = [v for v in valeurs if SEPARATEURS.search(v)]
    if seps and len(seps) / float(n_dist) >= PART_SEPARATEURS:
        d["drapeaux"].append("F6 separateurs %d" % len(seps))
        d["exemples"]["F6 separateurs"] = seps[:EXEMPLES]

    # F7 numeriques hors relation de mesure
    if not MESURE.search(rel):
        nums = [v for v in valeurs if NUMERIQUE.match(v)]
        if nums and len(nums) / float(n_dist) >= PART_NUMERIQUES:
            d["drapeaux"].append("F7 numeriques %d" % len(nums))
            d["exemples"]["F7 numeriques"] = nums[:EXEMPLES]

    # F8 doublons de casse ou d'accent
    plis = defaultdict(list)
    for v in valeurs:
        plis[pli(v)].append(v)
    doublons = [vs for vs in plis.values() if len(vs) > 1]
    if doublons:
        d["drapeaux"].append("F8 casse %d" % len(doublons))
        d["exemples"]["F8 casse"] = [" / ".join(sorted(vs)[:3])
                                     for vs in doublons[:EXEMPLES]]

    # F9 artefacts
    arte = [v for v in valeurs
            if URL.search(v) or ENTITE.search(v) or CONTROLE.search(v)
            or any(est_emoji(c) for c in v)]
    if arte:
        d["drapeaux"].append("F9 artefacts %d" % len(arte))
        d["exemples"]["F9 artefacts"] = arte[:EXEMPLES]

    # F11 troncature : valeurs incompletes par construction
    tronq = [v for v in valeurs if TRONCATURE.search(v)]
    if tronq:
        d["n_tronq"] = len(tronq)
        d["trip_tronq"] = sum(valeurs[v] for v in tronq)
        d["drapeaux"].append("F11 troncature %d" % len(tronq))
        d["exemples"]["F11 troncature"] = sorted(
            tronq, key=lambda v: -valeurs[v])[:EXEMPLES]

    # F12 effondrement : beaucoup MOINS de valeurs que la meme relation
    # ailleurs. Le miroir de F2 : une normalisation trop forte ecrase un
    # vocabulaire au lieu de le ranger. Exige un volume suffisant, sinon on
    # ne mesure que la rarete.
    if d.get("densite_ailleurs") and n_trip >= 1000 and d["densite"] > 0:
        if d["densite"] * seuils["explosion"] <= d["densite_ailleurs"]:
            d["facteur_bas"] = d["densite_ailleurs"] / d["densite"]
            d["drapeaux"].append("F12 effondrement /%.0f" % d["facteur_bas"])

    return d


def collisions(par_rel, seuils):
    """Valeurs portees par plusieurs relations dans la MEME categorie. On
    ignore les vocabulaires tres ouverts : qu'une marque et un studio portent
    le meme nom n'a rien d'anormal, alors qu'une couleur qui est aussi une
    taille l'est."""
    petites = {r: set(v) for r, v in par_rel.items()
               if len(v) <= seuils["ferme"] * 20}
    porteuses = defaultdict(set)
    for r, vs in petites.items():
        for v in vs:
            porteuses[v].add(r)
    par_paire = defaultdict(list)
    for v, rs in porteuses.items():
        if len(rs) > 1:
            for a in sorted(rs):
                for b in sorted(rs):
                    if a < b:
                        par_paire[(a, b)].append(v)
    return par_paire


def collisions_ouvertes(par_rel, seuils):
    """F13 : valeurs partagees quand au moins une relation a un vocabulaire
    ouvert, pesees par le nombre d'aretes qu'elles portent.

    F10 ecarte les relations de plus de 1 200 valeurs, et pour une raison
    valable : qu'une marque et un studio portent le meme nom n'a rien
    d'anormal. Mais cette prudence a entierement rate le cas le plus parlant
    du jeu -- dans Books, des valeurs qui sont a la fois auteur et editeur.

    Ce qui separe l'homonyme de la faute n'est pas le partage lui-meme, c'est
    le trafic : « Scholastic » auteur 881 fois et editeur 16 541 fois n'est pas
    une coincidence de noms, c'est une extraction qui se trompe. On mesure
    donc, pour chaque paire, les aretes que les valeurs partagees portent de
    chaque cote, et on ne retient que les paires qui depassent SEUIL_TRAFIC.

    Les valeurs vues une seule fois dans leur relation sont ignorees : elles
    ne peuvent porter qu'une arete, donc rien de ce qui est mesure ici. C'est
    aussi ce qui borne la memoire sur Books, ou hasAuthor porte 1,3 million de
    valeurs distinctes. Le nombre de valeurs partagees annonce est donc une
    borne basse ; le trafic, lui, est complet a une arete par valeur pres.
    """
    plafond = seuils["ferme"] * 20
    ouvertes = set(r for r, v in par_rel.items() if len(v) > plafond)
    if not ouvertes:
        return {}

    # Deux dictionnaires au lieu d'un : « premiere » garde un simple couple
    # tant qu'une valeur n'a ete vue que dans une relation, et seules celles
    # vues dans deux passent dans « multiples ». Sans cela on allouerait un
    # dictionnaire par valeur pour les centaines de milliers qui n'en ont
    # besoin d'aucun.
    premiere, multiples = {}, {}
    for r, c in par_rel.items():
        for v, n in c.items():
            if n < 2:
                continue
            if v in multiples:
                multiples[v][r] = n
            elif v in premiere:
                r0, n0 = premiere.pop(v)
                multiples[v] = {r0: n0, r: n}
            else:
                premiere[v] = (r, n)
    del premiere

    par_paire = {}
    for v, rs in multiples.items():
        noms = sorted(rs)
        for i, a in enumerate(noms):
            for b in noms[i + 1:]:
                if a not in ouvertes and b not in ouvertes:
                    continue            # du ressort de F10, deja traite
                e = par_paire.get((a, b))
                if e is None:
                    e = par_paire[(a, b)] = {"valeurs": [], "trafic_a": 0,
                                             "trafic_b": 0, "douteux": 0}
                e["valeurs"].append((v, rs[a], rs[b]))
                e["trafic_a"] += rs[a]
                e["trafic_b"] += rs[b]
                # Le cote FAIBLE est celui qui est en cause. « Women » est une
                # categorie 4 027 065 fois et une marque 3 fois : ce sont les
                # 3 aretes de marque qui sont fautives, pas les 4 millions de
                # categorie. Classer sur le maximum rapportait l'inverse, et
                # faisait annoncer plus d'aretes douteuses que le graphe n'en
                # porte. On somme donc le minimum, valeur par valeur.
                e["douteux"] += min(rs[a], rs[b])
    return dict((k, e) for k, e in par_paire.items()
                if e["douteux"] >= seuils["trafic"])


def familles_des_relations(cat):
    """{relation: famille d'operateurs} pour une categorie.

    FAMILLES et PRECEDENCE viennent de sample_annotation.py : une seule source
    dans tout le depot pour la correspondance operateur -> famille. Une
    relation dont le pipeline melange plusieurs familles prend la premiere de
    PRECEDENCE, comme l'echantillonnage d'annotation le fait deja.
    """
    try:
        sys.path.insert(0, RACINE)
        from build_trimodal_kg import make_plan, load_config
        from sample_annotation import FAMILLES, PRECEDENCE
    except Exception:                                        # noqa: BLE001
        return {}
    try:
        cfg = load_config(os.path.join(RACINE, "configs", "categories.yaml"))
        plan = make_plan(cfg, cat)
    except Exception:                                        # noqa: BLE001
        return {}
    out = {}
    for rel, spec in (plan.relations or {}).items():
        # Un operateur s'ecrit soit comme un nom, soit comme un dictionnaire
        # portant ses parametres sous la cle « op ».
        noms = set()
        for o in spec.get("ops") or []:
            noms.add(o if isinstance(o, str) else o.get("op", "?"))
        trouvees = set(FAMILLES[o] for o in noms if o in FAMILLES)
        for f in PRECEDENCE:
            if f in trouvees:
                out[rel] = f
                break
    return out


NOMMANTES = ("personnes", "roles")
NON_NOMMANTES = ("lexiques", "tables", "mesures")
_JETON = re.compile(r"[^\W\d_]+", re.UNICODE)


def valeurs_entre_familles(index, seuil_trafic):
    """F14 : valeur d'une relation nommante dont le vocabulaire trahit l'origine.

    Le detecteur que l'audit n'avait pas. « German Edition » figure parmi les
    dix auteurs les plus frequents de Books, et aucun des douze drapeaux ne le
    voyait : frequent donc pas hapax, court donc pas F5, sans separateur ni
    chiffre.

    Premiere tentative : signaler les valeurs portees par deux familles
    d'operateurs differentes. Elle ne marche pas ici, et il faut le dire --
    « German Edition » n'existe sous AUCUNE autre relation, donc la
    comparaison de valeurs entieres ne peut pas le voir. Ce qui le trahit est
    un cran plus bas : son JETON « German » est, lui, une valeur entiere de
    hasLanguage, qui est une relation de table. Un nom de personne ne se
    compose pas de mots qui sont par ailleurs des valeurs de vocabulaire.

    On construit donc le vocabulaire des relations non nommantes -- lexiques,
    tables, mesures -- puis on signale les valeurs frequentes des relations
    nommantes dont au moins un jeton s'y trouve. Aucun lexique n'est ecrit a
    la main : ce sont les valeurs du jeu lui-meme, et les familles
    d'operateurs de sample_annotation.py, qui disent ce qui ne va pas
    ensemble.

    Le classement se fait sur le trafic NOMMANT, pas sur le trafic total. La
    premiere version classait sur le total et sortait « Kitchen », 1 531 601
    aretes dont 1 950 seulement suspectes : le total est domine par l'usage
    legitime, c'est la part nommante qui est le defaut.
    """
    # Le vocabulaire des relations non nommantes : valeur entiere -> ou on l'a
    # vue. Les valeurs d'un seul caractere sont ecartees : « M » est une taille
    # et se retrouverait dans trop d'initiales.
    vocab = {}
    for v, portages in index.items():
        if len(v) < 2:
            continue
        for cat, rel, fam, n in portages:
            if fam in NON_NOMMANTES:
                vocab.setdefault(v.lower(), []).append((cat, rel, n))

    # Le trafic nommant est le defaut lui-meme, donc le seuil porte sur lui et
    # non sur le total. Un cinquieme du seuil de F13 : 658 aretes de faux
    # auteur comptent, quand 658 aretes partagees dans un vocabulaire ouvert
    # ne disent rien.
    seuil = max(100, seuil_trafic // 5)
    suspectes = []
    for v, portages in index.items():
        nommants = [p for p in portages if p[2] in NOMMANTES]
        nom = sum(p[3] for p in nommants)
        if nom < seuil:
            continue
        jetons = [j for j in _JETON.findall(v) if len(j) > 1]
        if not jetons:
            continue
        # La preuve doit venir de la MEME categorie que l'usage nommant. Un
        # defaut d'extraction est interne au pipeline d'une categorie ; entre
        # categories, c'est de la polysemie ordinaire. « Universal » est un
        # label de disque dans CDs_and_Vinyl et une valeur de montage dans
        # Automotive : les deux sont justes. Sans cette contrainte, F14a
        # sortait « Universal » premier et enterrait « Zondervan », qui est
        # auteur ET editeur dans Books, c'est-a-dire le vrai defaut.
        cats_nommantes = set(p[0] for p in nommants)
        # La valeur entiere reconnue dans la meme categorie est la preuve la
        # plus forte : « Zondervan » est auteur et editeur dans Books.
        entier = any(cat in cats_nommantes
                     for cat, _r, _n in vocab.get(v.lower(), []))
        preuves, vus = [], set()
        for j in ([v] if entier else []) + jetons:
            for cat, rel, n in vocab.get(j.lower(), []):
                if cat not in cats_nommantes or (j.lower(), rel) in vus:
                    continue
                vus.add((j.lower(), rel))
                preuves.append((j, cat, rel, n))
        if not preuves:
            continue
        preuves.sort(key=lambda p: (-p[3], p[0], p[1]))
        suspectes.append({
            "valeur": v,
            "jetons": len(jetons),
            "jetons_vocabulaire": len(set(p[0].lower() for p in preuves)),
            "valeur_entiere": entier,
            "familles": sorted(set(f for _c, _r, f, _n in portages if f)),
            "trafic": sum(n for _c, _r, _f, n in portages),
            "trafic_nommant": nom,
            "preuves": preuves,
            "portages": sorted(nommants, key=lambda p: (-p[3], p[0], p[1])),
        })
    # Le cote faible, encore. « Disney » est une marque 38 993 fois et une
    # couleur 11 fois : le defaut, ce sont les 11 aretes de couleur, pas les
    # 38 993 de marque. Classer sur le trafic nommant sortait « Disney »
    # deuxieme sur l'ensemble du jeu, c'est-a-dire l'inverse de ce qu'il faut
    # lire. Le score est donc le minimum des deux usages : ce qui est en cause
    # ne peut pas depasser le plus petit des deux.
    for d in suspectes:
        preuve = max([p[3] for p in d["preuves"]] or [0])
        d["preuve_max"] = preuve
        d["score"] = min(d["trafic_nommant"], preuve)
    suspectes.sort(key=lambda d: (-d["score"], not d["valeur_entiere"],
                                  d["valeur"]))
    return suspectes


# ---------------------------------------------------------------------------
def ecris_categorie(cat, mesures, par_paire, dossier, seuils, taxo,
                    ouvertes=None):
    lignes = ["# %s — vocabulaire des relations" % cat.replace("_", " "), ""]
    total_dr = sum(1 for m in mesures if m["drapeaux"])
    lignes += ["%d relations, %d triplets, %d valeurs distinctes au total. "
               "**%d relation%s porte%s au moins un drapeau.**"
               % (len(mesures), sum(m["triplets"] for m in mesures),
                  sum(m["distincts"] for m in mesures), total_dr,
                  "s" if total_dr > 1 else "", "nt" if total_dr > 1 else ""),
               ""]

    lignes += ["| relation | triplets | distincts | attendu | hapax |"
               " ratio | drapeaux |", "|---|---:|---:|---:|---:|---:|---|"]
    for m in mesures:
        lignes.append("| `%s` | %s | %s | %s | %s | %s | %s |"
                      % (m["relation"], f"{m['triplets']:,}".replace(",", " "),
                         f"{m['distincts']:,}".replace(",", " "),
                         ("%.0f" % m["attendu"])
                         if m.get("attendu") else "—",
                         ("%.0f%%" % (100 * m["hapax"])) if "hapax" in m else "—",
                         ("%.2f" % m["ratio"]) if "ratio" in m else "—",
                         ", ".join(m["drapeaux"]) or "—"))
    lignes.append("")

    if par_paire:
        lignes += ["## F10 — valeurs partagées entre relations", "",
                   "La même valeur sous deux relations de cette catégorie. "
                   "Au moins une des deux extractions se trompe.", "",
                   "| relations | valeurs en commun | exemples |",
                   "|---|---:|---|"]
        # Le nom de la paire departage les ex aequo. Sans lui l'ordre des
        # paires de meme taille suivait l'ordre d'insertion du dictionnaire,
        # qui depend du parcours d'ensembles : la table etant coupee a 25
        # lignes, deux executions sur des donnees identiques ne retenaient pas
        # les memes paires. Les comptes ne bougeaient pas, mais le rapport
        # n'etait pas reproductible a l'octet.
        for (a, b), vs in sorted(par_paire.items(),
                                 key=lambda kv: (-len(kv[1]), kv[0]))[:25]:
            lignes.append("| `%s` ↔ `%s` | %d | %s |"
                          % (a, b, len(vs),
                             ", ".join("`%s`" % v.replace("|", "\\|")
                                       for v in sorted(vs)[:6])))
        lignes.append("")

    if ouvertes:
        lignes += ["## F13 — valeurs partagées dans un vocabulaire ouvert", "",
                   "F10 s'arrête à %s valeurs distinctes, parce qu'un homonyme "
                   "entre deux vocabulaires ouverts n'est pas une faute. Ce qui "
                   "en est une, c'est le **trafic** : le nombre d'arêtes qui "
                   "pointent sur une valeur que deux relations se partagent. "
                   "Seules les paires dépassant %s arêtes d'un côté sont "
                   "listées." % ("{:,}".format(seuils["ferme"] * 20).replace(",", " "),
                                 "{:,}".format(seuils["trafic"]).replace(",", " ")),
                   "",
                   "Le nombre de valeurs partagées est une borne basse : les "
                   "valeurs vues une seule fois dans leur relation sont "
                   "écartées, ne pouvant porter qu'une arête.", "",
                   "| relations | valeurs partagées | arêtes douteuses | "
                   "arêtes à gauche | arêtes à droite | exemples |",
                   "|---|---:|---:|---:|---:|---|"]
        for (a, b), e in sorted(ouvertes.items(),
                                key=lambda kv: (-kv[1]["douteux"], kv[0])):
            ex = sorted(e["valeurs"], key=lambda t: (-min(t[1], t[2]), t[0]))[:4]
            lignes.append("| `%s` ↔ `%s` | %s | **%s** | %s | %s | %s |"
                          % (a, b,
                             "{:,}".format(len(e["valeurs"])).replace(",", " "),
                             "{:,}".format(e["douteux"]).replace(",", " "),
                             "{:,}".format(e["trafic_a"]).replace(",", " "),
                             "{:,}".format(e["trafic_b"]).replace(",", " "),
                             " · ".join("`%s` %d/%d" % (v.replace("|", "\\|"), na, nb)
                                        for v, na, nb in ex)))
        lignes.append("")

    lignes += ["## Le vocabulaire, relation par relation", ""]
    for m in mesures:
        rel = m["relation"]
        lignes.append("### `%s` — %s valeurs distinctes"
                      % (rel, f"{m['distincts']:,}".replace(",", " ")))
        if m["drapeaux"]:
            lignes.append("")
            lignes.append("**Drapeaux : %s**" % ", ".join(m["drapeaux"]))
        lignes.append("")
        if m["distincts"] <= seuils["ferme"]:
            lignes.append("Vocabulaire fermé, donné en entier "
                          "(valeur ×fréquence) :")
            lignes.append("")
            lignes.append("> " + " · ".join(
                "`%s` ×%d" % (v.replace("`", "'"), n)
                for v, n in m["valeurs_triees"]))
        else:
            lignes.append("Vocabulaire ouvert. Les 10 plus fréquentes :")
            lignes.append("")
            lignes.append("> " + " · ".join(
                "`%s` ×%d" % (v.replace("`", "'"), n) for v, n in m["top"]))
            lignes.append("")
            lignes.append("Liste complète : `listes/%s.txt`." % cat)
        for nom, ex in sorted(m["exemples"].items()):
            lignes.append("")
            lignes.append("*%s* — exemples :" % nom)
            lignes.append("")
            for e in ex:
                lignes.append("- `%s`" % e.replace("`", "'")[:160])
        lignes.append("")

    if taxo:
        lignes += ["## Arêtes de taxonomie", "",
                   "Leur sujet est un type de produit, pas un produit.", ""]
        for rel, c in sorted(taxo.items()):
            lignes.append("- `%s` : %d arêtes, %d objets distincts"
                          % (rel, sum(c.values()), len(c)))
        lignes.append("")

    io.open(os.path.join(dossier, cat + ".md"), "w",
            encoding="utf-8").write("\n".join(lignes) + "\n")


def ecris_listes(cat, par_rel, dossier):
    d = os.path.join(dossier, "listes")
    os.makedirs(d, exist_ok=True)
    out = ["# %s — vocabulaire complet" % cat,
           "# valeur <TAB> frequence, par relation, par frequence decroissante",
           "# au plus %d valeurs par relation" % CAP_LISTE, ""]
    for rel in sorted(par_rel):
        c = par_rel[rel]
        out.append("## %s  (%d distinctes)" % (rel, len(c)))
        for v, n in c.most_common(CAP_LISTE):
            out.append("%s\t%d" % (v, n))
        if len(c) > CAP_LISTE:
            out.append("... (%d valeurs non listees)" % (len(c) - CAP_LISTE))
        out.append("")
    io.open(os.path.join(d, cat + ".txt"), "w",
            encoding="utf-8").write("\n".join(out) + "\n")


# ---------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--categorie", action="append", dest="cats")
    ap.add_argument("--archives", default=ARCHIVES)
    ap.add_argument("-o", "--out", default=SORTIE)
    ap.add_argument("--seuil-ferme", type=int, default=SEUIL_FERME)
    ap.add_argument("--seuil-explosion", type=float, default=SEUIL_EXPLOSION)
    ap.add_argument("--attendus", metavar="mesures.csv",
                    help="reference tiree d'une passe precedente (comptes "
                         "releves dans les .kg) au lieu des .report.json")
    ap.add_argument("--seuil-trafic", type=int, default=SEUIL_TRAFIC,
                    help="F13 : aretes minimales portees par les valeurs "
                         "partagees pour signaler une paire de relations")
    args = ap.parse_args(argv)
    seuils = {"ferme": args.seuil_ferme, "explosion": args.seuil_explosion,
              "hapax": SEUIL_HAPAX, "quasi_id": SEUIL_QUASI_ID,
              "longue": SEUIL_LONGUE, "trafic": args.seuil_trafic}

    A.set_output_dir(None, archive=args.archives)
    os.makedirs(args.out, exist_ok=True)
    if args.attendus:
        # Lu entierement avant la moindre ecriture : le fichier passe en
        # reference peut donc etre celui que cette passe va remplacer.
        attendus = attendus_depuis_csv(args.attendus)
        origine = ("comptes releves dans les .kg (passe precedente : %s)"
                   % os.path.basename(args.attendus))
    else:
        attendus = attendus_par_relation()
        origine = "distinct_normalized des .report.json"
    print("reference des densites : %s" % origine, flush=True)
    cats = args.cats or categories()

    toutes, toutes_collisions, toutes_ouvertes = [], {}, {}
    # Index pour F14 : valeur -> [(categorie, relation, famille, frequence)],
    # borne aux TOP_GLOBAL valeurs les plus frequentes de chaque relation.
    index_global = defaultdict(list)
    t0 = time.time()
    for i, cat in enumerate(cats, 1):
        t1 = time.time()
        par_rel, taxo = lis_categorie(cat)
        familles = familles_des_relations(cat)
        mesures = []
        for rel in sorted(par_rel, key=lambda r: -sum(par_rel[r].values())):
            m = analyse(cat, rel, par_rel[rel], attendus, seuils)
            if m["distincts"] <= seuils["ferme"]:
                m["valeurs_triees"] = par_rel[rel].most_common()
            mesures.append(m)
            fam = familles.get(rel)
            for v, n in par_rel[rel].most_common(TOP_GLOBAL):
                index_global[v].append((cat, rel, fam, n))
        paires = collisions(par_rel, seuils)
        for (a, b), vs in paires.items():
            if len(vs) >= 2:
                toutes_collisions[(cat, a, b)] = vs
        ouvertes = collisions_ouvertes(par_rel, seuils)
        for (a, b), e in ouvertes.items():
            toutes_ouvertes[(cat, a, b)] = e
        ecris_categorie(cat, mesures, paires, args.out, seuils, taxo, ouvertes)
        ecris_listes(cat, par_rel, args.out)
        for m in mesures:
            m.pop("valeurs_triees", None)
            m.pop("top", None)
            m.pop("exemples", None)
        toutes.extend(mesures)
        print("[%2d/%d] %-32s %7d relations  %10d triplets  %6.0f s"
              % (i, len(cats), cat, len(mesures),
                 sum(m["triplets"] for m in mesures), time.time() - t1),
              flush=True)

    # F14 : l'index entre categories n'est exploitable qu'une fois toutes les
    # categories lues -- c'est le seul controle de cet audit qui ne soit pas
    # local a une categorie.
    entre_familles = valeurs_entre_familles(index_global, seuils["trafic"])
    print("F14 : %d valeurs frequentes portees par plusieurs familles "
          "d'operateurs" % len(entre_familles), flush=True)

    ecris_synthese(toutes, toutes_collisions, args.out, seuils, t0, origine,
                   toutes_ouvertes, entre_familles)
    ecris_csv(toutes, args.out)
    print("\ntermine en %.0f s -> %s" % (time.time() - t0, args.out))
    return 0


def ecris_synthese(toutes, cols, dossier, seuils, t0, origine,
                   ouvertes=None, entre_familles=None):
    par_dr = Counter()
    for m in toutes:
        for d in m["drapeaux"]:
            par_dr[d.split()[0]] += 1

    l = ["# Audit des valeurs — synthèse", "",
         "%d couples (catégorie, relation) examinés sur %d catégories. "
         "**%d portent au moins un drapeau.**"
         % (len(toutes), len(set(m["categorie"] for m in toutes)),
            sum(1 for m in toutes if m["drapeaux"])), "",
         "Seuils : vocabulaire fermé ≤ %d valeurs · explosion ≥ ×%.0f la "
         "médiane des autres catégories · hapax ≥ %.0f%% · quasi-identifiant "
         "≥ %.2f · valeur longue > %d caractères."
         % (seuils["ferme"], seuils["explosion"], 100 * seuils["hapax"],
            seuils["quasi_id"], seuils["longue"]), "",
         "Référence des densités (colonne **attendu**, drapeaux F2 et F12) : "
         "%s." % origine, "",
         "| drapeau | ce qu'il attrape | relations touchées |",
         "|---|---|---:|"]
    libelle = {
        "F1": "vocabulaire ouvert (condition de lecture, pas une faute)",
        "F2": "beaucoup plus de valeurs que la même relation ailleurs",
        "F3": "majorité de valeurs vues une seule fois",
        "F4": "une valeur par produit : la relation ne connecte rien",
        "F5": "valeurs trop longues pour être des attributs",
        "F6": "séparateurs résiduels : découpage manqué",
        "F7": "valeurs numériques dans une relation qualitative",
        "F8": "doublons de casse ou d'accent : canonicalisation manquée",
        "F9": "artefacts : URL, entités HTML, emoji, caractères de contrôle",
        "F11": "valeur tronquée par Amazon (« & 3 More ») : incomplète par "
               "construction",
        "F12": "beaucoup moins de valeurs qu'ailleurs : normalisation trop "
               "forte",
    }
    for d in sorted(par_dr, key=lambda x: -par_dr[x]):
        l.append("| %s | %s | %d |" % (d, libelle.get(d, ""), par_dr[d]))
    l.append("")

    # --- F2, le signal le plus fort -----------------------------------------
    explos = sorted([m for m in toutes if m.get("facteur")],
                    key=lambda m: -m["facteur"])
    l += ["## Les explosions de vocabulaire (F2)", "",
          "La relation est son propre témoin : on compare son nombre de "
          "valeurs ici à la médiane des autres catégories qui la portent. "
          "C'est le signal qui demande le moins de jugement extérieur.", "",
          "| catégorie | relation | distincts | attendu | facteur | "
          "autres drapeaux |", "|---|---|---:|---:|---:|---|"]
    for m in explos[:40]:
        l.append("| %s | `%s` | %s | %.0f | **×%.0f** | %s |"
                 % (m["categorie"], m["relation"],
                    f"{m['distincts']:,}".replace(",", " "),
                    m["attendu"], m["facteur"],
                    ", ".join(x for x in m["drapeaux"]
                              if not x.startswith(("F1", "F2"))) or "—"))
    l.append("")

    # --- F11, le defaut qu'aucune normalisation ne repare --------------------
    tronq = sorted([m for m in toutes if m.get("n_tronq")],
                   key=lambda m: -m["trip_tronq"])
    if tronq:
        l += ["## Les valeurs tronquées par la source (F11)", "",
              "La fiche Amazon coupe une liste et écrit « & 3 More ». La "
              "valeur retenue est incomplète **par construction** : aucune "
              "normalisation ne la répare, il faut la rejeter ou revenir à la "
              "source. Total : %d triplets sur %d valeurs distinctes."
              % (sum(m["trip_tronq"] for m in tronq),
                 sum(m["n_tronq"] for m in tronq)), "",
              "| catégorie | relation | valeurs | triplets touchés |",
              "|---|---|---:|---:|"]
        for m in tronq[:25]:
            l.append("| %s | `%s` | %s | %s |"
                     % (m["categorie"], m["relation"],
                        f"{m['n_tronq']:,}".replace(",", " "),
                        f"{m['trip_tronq']:,}".replace(",", " ")))
        l.append("")

    # --- F12, le miroir de F2 -----------------------------------------------
    effond = sorted([m for m in toutes if m.get("facteur_bas")],
                    key=lambda m: -m["facteur_bas"])
    if effond:
        l += ["## Les effondrements de vocabulaire (F12)", "",
              "Le miroir de F2 : beaucoup **moins** de valeurs que la même "
              "relation ailleurs, sur un volume suffisant pour que ce ne soit "
              "pas de la rareté. Attention à la lecture : pour "
              "`hasMainCategory`, une seule valeur par catégorie est le "
              "comportement attendu, pas un défaut.", "",
              "| catégorie | relation | triplets | distincts | médiane "
              "ailleurs | facteur |", "|---|---|---:|---:|---:|---:|"]
        for m in effond[:25]:
            l.append("| %s | `%s` | %s | %d | %.0f | **/%.0f** |"
                     % (m["categorie"], m["relation"],
                        f"{m['triplets']:,}".replace(",", " "),
                        m["distincts"], m["attendu"],
                        m["facteur_bas"]))
        l.append("")

    # --- relations les plus chargees en drapeaux -----------------------------
    charges = sorted(toutes, key=lambda m: (-len(m["drapeaux"]),
                                            -m["distincts"]))
    l += ["## Les relations les plus suspectes, tous drapeaux confondus", "",
          "| catégorie | relation | distincts | hapax | ratio | drapeaux |",
          "|---|---|---:|---:|---:|---|"]
    for m in charges[:40]:
        if len(m["drapeaux"]) < 2:
            break
        l.append("| %s | `%s` | %s | %.0f%% | %.2f | %s |"
                 % (m["categorie"], m["relation"],
                    f"{m['distincts']:,}".replace(",", " "),
                    100 * m.get("hapax", 0), m.get("ratio", 0),
                    ", ".join(m["drapeaux"])))
    l.append("")

    # --- collisions ----------------------------------------------------------
    l += ["## F10 — la même valeur sous deux relations", "",
          "Au moins une des deux extractions se trompe. Les 30 paires qui "
          "partagent le plus de valeurs.", "",
          "| catégorie | relations | communes | exemples |",
          "|---|---|---:|---|"]
    for (cat, a, b), vs in sorted(cols.items(),
                                  key=lambda kv: (-len(kv[1]), kv[0]))[:30]:
        l.append("| %s | `%s` ↔ `%s` | %d | %s |"
                 % (cat, a, b, len(vs),
                    ", ".join("`%s`" % v.replace("|", "\\|")
                              for v in sorted(vs)[:5])))

    if ouvertes:
        tot_t = sum(e["douteux"] for e in ouvertes.values())
        l += ["", "## F13 — la même valeur sous deux relations, vocabulaire ouvert",
              "",
              "F10 s'arrête à %s valeurs distinctes. Cette prudence écartait "
              "les relations à personnes et à organisations, c'est-à-dire "
              "précisément celles où la confusion coûte le plus cher. On les "
              "mesure ici au **trafic** : le nombre d'arêtes qui pointent sur "
              "une valeur que deux relations se partagent, **du côté où elle "
              "est le moins chez elle**. « Women » est une catégorie 4 027 065 "
              "fois et une marque 3 fois : ce sont les 3 arêtes de marque qui "
              "sont en cause, et on somme donc le minimum des deux côtés, "
              "valeur par valeur."
              % "{:,}".format(seuils["ferme"] * 20).replace(",", " "), "",
              "**%d paires** portent au moins %s arêtes douteuses, pour **%s "
              "arêtes** au total." % (len(ouvertes),
                             "{:,}".format(seuils["trafic"]).replace(",", " "),
                             "{:,}".format(tot_t).replace(",", " ")), "",
              "| catégorie | relations | valeurs | arêtes douteuses | "
              "arêtes à gauche | arêtes à droite | exemples |",
              "|---|---|---:|---:|---:|---:|---|"]
        for (cat, a, b), e in sorted(ouvertes.items(),
                                     key=lambda kv: (-kv[1]["douteux"],
                                                     kv[0]))[:30]:
            ex = sorted(e["valeurs"], key=lambda t: (-min(t[1], t[2]), t[0]))[:3]
            l.append("| %s | `%s` ↔ `%s` | %s | **%s** | %s | %s | %s |"
                     % (cat, a, b,
                        "{:,}".format(len(e["valeurs"])).replace(",", " "),
                        "{:,}".format(e["douteux"]).replace(",", " "),
                        "{:,}".format(e["trafic_a"]).replace(",", " "),
                        "{:,}".format(e["trafic_b"]).replace(",", " "),
                        " · ".join("`%s` %d/%d" % (v.replace("|", "\\|"), na, nb)
                                   for v, na, nb in ex)))

    if entre_familles:
        tot_p = sum(d["trafic_nommant"] for d in entre_familles)
        l += ["", "## F14 — valeur fréquente portée par plusieurs familles "
                  "d'opérateurs", "",
              "Le détecteur qui manquait. « German Edition » figure parmi les "
              "dix auteurs les plus fréquents de Books, et aucun des douze "
              "drapeaux ne le voyait : fréquent donc pas hapax, court donc pas "
              "F5, sans séparateur ni chiffre. Ce qui le trahit est qu'un "
              "marqueur d'édition se lit normalement par un opérateur de "
              "lexique ou de table, jamais par `person_name`.", "",
              "Comparer des valeurs entières ne suffit pas : « German Edition » "
              "n'existe sous aucune autre relation. Ce qui le trahit est un "
              "cran plus bas — son jeton « German » est, lui, une valeur "
              "entière de `hasLanguage`, qui est une relation de table. On "
              "construit donc le vocabulaire des relations non nommantes — "
              "lexiques, tables, mesures — parmi leurs %d valeurs les plus "
              "fréquentes, puis on signale les valeurs des relations nommantes "
              "dont au moins un jeton s'y trouve. Aucun lexique n'est écrit à "
              "la main : ce sont les valeurs du jeu lui-même qui disent ce qui "
              "ne va pas ensemble." % TOP_GLOBAL, "",
              ("**%d valeurs.** Le classement porte sur les **arêtes en cause** : "
               "le minimum entre l'usage nommant et le vocabulaire qui le "
               "contredit, car ce qui est fautif ne peut pas dépasser le plus "
               "petit des deux. « Disney » est une marque 38 993 fois et une "
               "couleur 11 fois — le défaut, ce sont les 11 arêtes de couleur. "
               "Pour mémoire, ces valeurs totalisent %s arêtes sous une "
               "relation nommante."
               % (len(entre_familles),
                  "{:,}".format(tot_p).replace(",", " "))), "",
              "Les deux natures de preuve ne se classent pas ensemble, et "
              "prétendre le contraire donnait un tableau faux. Elles sont donc "
              "séparées.", ""]

        entieres = [d for d in entre_familles if d["valeur_entiere"]]
        jetons = [d for d in entre_familles if not d["valeur_entiere"]]

        def table_f14(titre, chapeau, lot, combien):
            l.extend(["### %s" % titre, "", chapeau, "",
                      "| valeur | preuve | arêtes en cause | arêtes nommantes | "
                      "portée par | le vocabulaire qui la trahit |",
                      "|---|---|---:|---:|---|---|"])
            for d in lot[:combien]:
                porte = " · ".join("%s/`%s` %d" % (c, r, n)
                                   for c, r, _f, n in d["portages"][:2])
                preuve = " · ".join("`%s` = %s/`%s` %d" % (j, c, r, n)
                                    for j, c, r, n in d["preuves"][:2])
                l.append("| `%s` | %s | **%s** | %s | %s | %s |"
                         % (d["valeur"].replace("|", "\\|"),
                            ("valeur entière" if d["valeur_entiere"]
                             else "%d/%d jetons" % (d["jetons_vocabulaire"],
                                                    d["jetons"])),
                            "{:,}".format(d["score"]).replace(",", " "),
                            "{:,}".format(d["trafic_nommant"]).replace(",", " "),
                            porte, preuve))
            l.append("")

        table_f14(u"F14a — la valeur entière est du vocabulaire (%d)" % len(entieres),
                  u"Preuve forte : la valeur elle-même est une valeur d'une "
                  u"relation non nommante. `Scholastic` est auteur 881 fois et "
                  u"éditeur 16 541 fois — ce n'est pas une coïncidence de noms.",
                  entieres, 25)
        table_f14(u"F14b — un jeton de la valeur est du vocabulaire (%d)" % len(jetons),
                  u"Preuve faible, à lire et non à appliquer. C'est ici que vit "
                  u"« German Edition », dont le jeton `German` est une valeur de "
                  u"`hasLanguage` — mais aussi « Blue Note » et « CD Baby », qui "
                  u"sont de vrais labels dont le nom contient des mots courants. "
                  u"Un nom propre multi-mots ne se juge pas sans le lire.",
                  jetons, 25)
        l.append("")

    l += ["", "---", "",
          "Détail par catégorie : un fichier `<CATEGORIE>.md` par catégorie. "
          "Vocabulaires complets : `listes/<CATEGORIE>.txt`. "
          "Mesures brutes : `mesures.csv`.", ""]
    io.open(os.path.join(dossier, "SYNTHESE.md"), "w",
            encoding="utf-8").write("\n".join(l) + "\n")


def ecris_csv(toutes, dossier):
    chemin = os.path.join(dossier, "mesures.csv")
    with io.open(chemin, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["categorie", "relation", "triplets", "distincts",
                    "attendu", "densite", "densite_ailleurs", "facteur_haut", "facteur_bas",
                    "hapax", "ratio", "long_max", "long_med",
                    "valeurs_tronquees", "triplets_tronques", "drapeaux"])
        for m in toutes:
            w.writerow([m["categorie"], m["relation"], m["triplets"],
                        m["distincts"],
                        "%.0f" % m.get("attendu", 0),
                        "%.4f" % m.get("densite", 0),
                        "%.4f" % m.get("densite_ailleurs", 0),
                        "%.1f" % m.get("facteur", 0),
                        "%.1f" % m.get("facteur_bas", 0),
                        "%.4f" % m.get("hapax", 0),
                        "%.4f" % m.get("ratio", 0),
                        m.get("long_max", 0), "%.0f" % m.get("long_med", 0),
                        m.get("n_tronq", 0), m.get("trip_tronq", 0),
                        "|".join(m["drapeaux"])])


if __name__ == "__main__":
    sys.exit(main())
