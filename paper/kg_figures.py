#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kg_figures.py -- Regenere les figures de graphe de l'article, en vectoriel et
avec une typographie lisible une fois reduite en colonne LNCS.

Les PNG d'origine faisaient 710x509 px : reduits a la largeur d'une colonne,
leurs etiquettes devenaient illisibles. On produit ici du PDF vectoriel, ou la
taille de police est exprimee en points et reste donc lisible quelle que soit
l'echelle d'inclusion.

Deux sources de donnees :

  - les figures "v3" (notre ressource) sont construites A PARTIR DU .kg
    REELLEMENT PRODUIT par le pipeline. Elles sont donc verifiables et se
    regenerent apres chaque reconstruction.

  - les figures "v2" (Amazon-KG v2.0) sont lues dans le fichier officiel du
    jeu de donnees tiers, au meme format a trois colonnes, avec ses prefixes
    DBpedia ('res:', 'cat:', 'dct:'). Rien n'est transcrit a la main.

Cause du probleme d'origine : le script ayant produit les PNG les enregistrait
avec dpi=50 et font_size=8. En 14x10 pouces cela donne 700x500 px, d'ou des
etiquettes illisibles une fois la figure reduite en colonne.

Usage :
    python kg_figures.py --all
    python kg_figures.py --kg ../out_mv/Movies_and_TV.kg \
        --items "Stone" "Prison Song" --out figures/m3kg_movies.pdf
"""

import argparse
import io
import re
import os
import sys
from collections import defaultdict

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import networkx as nx
except ImportError:
    sys.exit("matplotlib et networkx requis : pip install matplotlib networkx")


# --------------------------------------------------------------- apparence

COULEUR_ITEM = "#1f6f3f"        # produits : vert profond
COULEUR_ITEM_TXT = "white"
COULEUR_ENTITE = "#eef1f4"      # entites : gris tres clair
COULEUR_PARTAGE = "#f6c453"     # entite partagee par PLUSIEURS produits : ambre
COULEUR_ARETE = "#98a2ab"
COULEUR_RELATION = "#cfe8f3"    # etiquette de relation : bleu pale

# Tailles en POINTS. C'est le reglage demande : le defaut d'origine tournait
# autour de 4-5 pt une fois la figure reduite.
TAILLE_ITEM = 13
TAILLE_ENTITE = 11
TAILLE_RELATION = 9
LARGEUR_LIBELLE = 24   # caracteres avant repli d'un libelle d'entite
UNE_LIGNE = False      # figure compacte : tronquer au lieu de replier


def read_kg(chemin, items):
    """Retourne {item: [(relation, valeur)]} pour les items demandes.

    Lit indifferemment nos fichiers .kg et ceux d'Amazon-KG v2.0, dont le
    format est le meme -- trois colonnes separees par une tabulation -- avec
    deux differences : une ligne d'en-tete 'head_id:token ...' et des prefixes
    d'espace de noms DBpedia ('res:', 'cat:', 'dct:', 'dbo:').
    """
    voulus = {_sans_prefixe(i).lower() for i in items}
    trouve = defaultdict(list)
    with io.open(chemin, encoding="utf-8", errors="replace") as fh:
        for ligne in fh:
            if ligne.startswith("#") or ligne.startswith("head_id"):
                continue
            parts = ligne.rstrip("\n").split("\t")
            if len(parts) != 3:
                continue
            sujet, relation, valeur = (p.strip() for p in parts)
            cle = _sans_prefixe(sujet)
            if cle.lower() in voulus:
                trouve[cle].append((relation, _sans_prefixe(valeur)))
    return trouve


_PREFIXES = ("res:", "cat:", "dct:", "dbo:", "dbp:", "owl:", "rdf:", "rdfs:")


def _sans_asin(sujet):
    """'Stone ##B0047T74CM' -> 'Stone'. Affichage uniquement : la selection
    des produits se fait toujours sur le sujet complet, donc sans ambiguite."""
    return sujet.split(" ##", 1)[0].strip() or sujet


def _sans_prefixe(valeur):
    """'res:Stone_(2010_film)' -> 'Stone_(2010_film)'."""
    for p in _PREFIXES:
        if valeur.startswith(p):
            return valeur[len(p):]
    return valeur


def jolie_relation(r):
    """hasActor -> actor ; dct:subject -> subject ; dbo:starring -> starring."""
    r = _sans_prefixe(r)
    if r.startswith("has"):
        r = r[3:]
    out = []
    for i, c in enumerate(r):
        if c.isupper() and i:
            out.append(" ")
        out.append(c.lower() if i == 0 or not out or out[-1] == " " else c)
    return "".join(out).lower()


def _cle_epingle(valeur):
    """Cle d'appariement des entites epinglees : casse et separateurs ignores,
    pour que '--garder \"robert de niro\"' retrouve 'res:Robert_De_Niro'."""
    return "".join(c for c in _sans_prefixe(str(valeur)).lower() if c.isalnum())


def construire(triplets_par_item, masquer_relations=(), max_entites=None,
               entites_epinglees=()):
    """Graphe biparti item -- entite, avec la relation portee par l'arete.

    max_entites limite le nombre d'entites PROPRES a chaque produit. Les
    entites PARTAGEES sont toujours conservees : ce sont elles qui portent la
    demonstration. Cela sert aux figures placees en demi-colonne, ou quinze
    feuilles par etoile rendraient la typographie illisible.

    entites_epinglees echappe a cette limite. C'est necessaire des que la
    legende NOMME une entite : dans la figure Amazon-KG des deux films, la
    demonstration porte sur 'Robert_De_Niro' et
    'Films_produced_by_Robert_De_Niro', deux noeuds propres qu'une troncature
    par ordre d'apparition supprimait -- la figure contredisait alors sa
    propre legende. L'appariement ignore la casse et les separateurs.
    """
    epinglees = {_cle_epingle(e) for e in entites_epinglees}
    G = nx.Graph()
    occurrences = defaultdict(set)
    for item, triplets in triplets_par_item.items():
        for relation, valeur in triplets:
            if relation not in masquer_relations:
                occurrences[valeur].add(item)

    for item, triplets in triplets_par_item.items():
        G.add_node(item, genre="item")
        gardes, propres = [], []
        for relation, valeur in triplets:
            if relation in masquer_relations:
                continue
            (gardes if len(occurrences[valeur]) > 1 else propres).append(
                (relation, valeur))
        if max_entites is not None:
            # on garde les premieres entites propres rencontrees, l'ordre du
            # .kg suivant celui des relations declarees dans la configuration
            vus, retenues = set(), []
            forcees = [(r, v) for r, v in propres if _cle_epingle(v) in epinglees]
            for relation, valeur in forcees + list(propres):
                if valeur in vus:
                    continue
                vus.add(valeur)
                retenues.append((relation, valeur))
                if len(retenues) >= max(max_entites, len(forcees)):
                    break
            propres = retenues
        for relation, valeur in gardes + propres:
            if valeur not in G:
                G.add_node(valeur, genre="entite",
                           partage=len(occurrences[valeur]) > 1)
            G.add_edge(item, valeur, relation=jolie_relation(relation))
    return G


def layout_etoiles(G, items, ecart=8.6, decalage=3.1, pas=1.05,
                   vertical=False, circulaire=False, rayon=2.5,
                   secteur_libre=90.0):
    """
    Disposition dediee a ces figures, qui sont des ETOILES et non des reseaux.

    Trois dispositions ont ete essayees. spring_layout tasse les feuilles
    autour de leur centre et empile les etiquettes. Un arc de cercle ameliore
    beaucoup, mais les libelles proches de la verticale (haut et bas de l'arc)
    se chevauchent encore, car ce sont des chaines longues centrees.

    On retient donc une COLONNE : chaque feuille occupe sa propre ligne, ce
    qui rend le chevauchement structurellement impossible quelle que soit la
    longueur des libelles.

      - les produits sont sur une ligne horizontale, ecartes de `ecart` ;
      - les entites PARTAGEES occupent la colonne centrale, entre les deux
        produits : c'est ce qui rend le chemin visible d'un coup d'oeil ;
      - les entites propres a un produit forment une colonne verticale du
        cote exterieur.
    """
    items = list(items)
    pos = {}
    n_items = len(items)

    partagees, propres = [], {it: [] for it in items}
    for n, d in G.nodes(data=True):
        if d.get("genre") == "item":
            continue
        voisins = [v for v in G.neighbors(n) if v in propres]
        if len(voisins) > 1:
            partagees.append(n)
        elif voisins:
            propres[voisins[0]].append(n)

    def colonne(noeuds, x, centre_y, pas_local):
        """Empile les noeuds sur une colonne verticale : une ligne chacun."""
        for j, n in enumerate(sorted(noeuds)):
            y = centre_y + (j - (len(noeuds) - 1) / 2.0) * pas_local
            pos[n] = (x, y)

    if circulaire:
        # CIRCULAIRE : chaque produit au centre d'un anneau de ses entites
        # propres. Le secteur tourne vers l'autre produit est laisse LIBRE,
        # de sorte que les entites partagees occupent le milieu de la figure
        # et que le chemin entre les deux produits reste lisible.
        #
        # Deux anneaux alternes : une feuille sur deux est repoussee un peu
        # plus loin. Cela double l'espace disponible pour les libelles sans
        # augmenter le rayon, qui doit rester modere.
        import math
        for i, item in enumerate(items):
            pos[item] = ((i - (n_items - 1) / 2.0) * ecart, 0.0)
        if partagees:
            # les boites partagees portent DEUX lignes (valeur + relation) :
            # il leur faut environ le double de pas vertical
            colonne(partagees, 0.0, 0.0, max(pas, 2.7))
        for i, item in enumerate(items):
            feuilles = sorted(propres[item])
            if not feuilles:
                continue
            cx, cy = pos[item]
            # direction opposee a l'autre produit : le secteur libre le vise
            vers_exterieur = math.pi if i == 0 else 0.0
            if n_items > 2:
                vers_exterieur = math.pi / 2 if i % 2 else -math.pi / 2
            # secteur laisse libre autour de la direction de l'autre produit
            couvert = 2 * math.pi - math.radians(secteur_libre)
            for j, n in enumerate(feuilles):
                t = (j / max(1, len(feuilles) - 1)) - 0.5 if len(feuilles) > 1 else 0.0
                angle = vers_exterieur + t * couvert
                # trois anneaux alternes : une feuille sur trois est
                # repoussee plus loin, ce qui degage la zone verticale
                # ou les libelles sont centres et donc les plus larges
                r = rayon * (1.0 + 0.20 * (j % 3))
                pos[n] = (cx + r * math.cos(angle), cy + r * math.sin(angle))
        return pos

    if not vertical:
        # PAYSAGE : produits sur une ligne, entites propres en colonne
        # exterieure, entites partagees en colonne centrale.
        for i, item in enumerate(items):
            pos[item] = ((i - (n_items - 1) / 2.0) * ecart, 0.0)
        if partagees:
            # Une boite partagee porte DEUX lignes -- la valeur puis la
            # relation -- et occupe donc environ trois fois la hauteur d'une
            # entite propre. Un pas de 0,75 les faisait naitre superposees et
            # laissait tout le travail au desserrage, qui ne converge pas
            # quand le point de depart est degenere.
            colonne(partagees, 0.0, 0.0, max(pas, 2.4))
        for i, item in enumerate(items):
            if not propres[item]:
                continue
            sens = -1.0 if (i == 0 if n_items <= 2 else i < n_items / 2) else 1.0
            colonne(propres[item], pos[item][0] + sens * decalage, 0.0, pas)
        return pos

    # PORTRAIT : produits empiles verticalement. Les entites restent en
    # COLONNES -- une par ligne -- car c'est ce qui garantit l'absence de
    # chevauchement quelle que soit la longueur des libelles. Transposer
    # betement la disposition paysage les mettrait en lignes et ferait
    # revenir le probleme.
    # en portrait la boite du produit est large : les colonnes laterales
    # doivent s'ecarter davantage, sinon les libelles passent dessous
    decalage = max(decalage, 7.0)
    # L'ecart vertical entre produits doit contenir la colonne centrale
    # ENTIERE : sinon la premiere entite partagee passe sous la boite du
    # produit du haut.
    # les boites partagees portent deux lignes (valeur + relation) : il leur
    # faut environ le double de pas vertical
    pas_partage = max(pas, 2.4)
    hauteur = max(5.0,
                  0.62 * pas * max(len(v) for v in propres.values()) + 3.4,
                  len(partagees) * pas_partage + 3.0)
    for i, item in enumerate(items):
        pos[item] = (0.0, (((n_items - 1) / 2.0) - i) * hauteur)
    if partagees:
        colonne(partagees, 0.0, 0.0, pas_partage)
    # entites propres : colonne laterale, alternativement a gauche et a droite,
    # centree sur la hauteur de leur produit et decalee vers l'exterieur
    for i, item in enumerate(items):
        feuilles = propres[item]
        if not feuilles:
            continue
        cote = -1.0 if i % 2 == 0 else 1.0
        vers_exterieur = 1.0 if i == 0 else (-1.0 if i == n_items - 1 else 0.0)
        centre = pos[item][1] + vers_exterieur * (0.5 * pas * len(feuilles) * 0.55)
        colonne(feuilles, cote * decalage, centre, pas)
    return pos


def desserrer(fig, ax, textes, pos, fixes, iterations=140, marge=0.07):
    """Ecarte les boites qui se chevauchent, en mesurant leurs vraies tailles.

    La disposition circulaire place les noeuds sans savoir quelle place leur
    libelle occupera : une fois les boites dessinees, certaines se recouvrent.
    On mesure ici l'encombrement reel de chaque boite a l'ecran et on repousse
    les paires en collision le long de leur axe, en laissant les produits
    immobiles pour ne pas deformer la structure en etoile.

    Retourne les positions corrigees, en coordonnees de donnees.
    """
    # La marge est donnee en POUCES et non en pixels : les extents sont
    # mesures dans le repere du canevas, dont la resolution n'est pas celle du
    # fichier enregistre. Exprimee en pixels, la meme valeur donnait un jour un
    # ecart visible et le lendemain des boites jointives.
    marge = marge * fig.dpi
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    noms = list(textes)
    for _ in range(iterations):
        boites = {n: textes[n].get_window_extent(renderer) for n in noms}
        bouge = False
        for i, a in enumerate(noms):
            for b in noms[i + 1:]:
                ba, bb = boites[a], boites[b]
                # recouvrement sur chaque axe, marge comprise
                dx = min(ba.x1, bb.x1) - max(ba.x0, bb.x0) + marge
                dy = min(ba.y1, bb.y1) - max(ba.y0, bb.y0) + marge
                if dx <= 0 or dy <= 0:
                    continue
                bouge = True
                # on ecarte selon l'axe ou le recouvrement est le plus faible
                if dx < dy:
                    sens = 1.0 if (ba.x0 + ba.x1) <= (bb.x0 + bb.x1) else -1.0
                    da, db = (-sens * dx / 2, 0.0), (sens * dx / 2, 0.0)
                else:
                    sens = 1.0 if (ba.y0 + ba.y1) <= (bb.y0 + bb.y1) else -1.0
                    da, db = (0.0, -sens * dy / 2), (0.0, sens * dy / 2)
                for n, (ex, ey) in ((a, da), (b, db)):
                    if n in fixes:
                        continue
                    px, py = ax.transData.transform(pos[n])
                    pos[n] = tuple(ax.transData.inverted().transform(
                        (px + ex, py + ey)))
                    textes[n].set_position(pos[n])
                boites[a] = textes[a].get_window_extent(renderer)
                boites[b] = textes[b].get_window_extent(renderer)
        if not bouge:
            break
    return pos


# Coupe possible APRES un espace ou un blanc souligne, le separateur restant
# attache a la fin de la ligne.
_COUPURE = re.compile(r"(?<=[ _])")


def _replier(texte, largeur=20, une_ligne=False):
    """Coupe un libelle sur plusieurs lignes, sans casser les mots.

    Le blanc souligne est un point de coupe au meme titre que l'espace : les
    noeuds d'Amazon-KG s'appellent 'American_novels_adapted_into_television_
    shows' et ne contiennent aucun espace. Sans cette regle le libelle sort du
    cadre de la figure -- exactement le defaut qu'on cherche a corriger ici.

    une_ligne=True tronque au lieu de replier : dans une figure compacte, une
    etiquette sur deux lignes empiete sur la ligne suivante de la colonne."""
    if une_ligne:
        return texte if len(texte) <= largeur else texte[:largeur - 1] + "…"
    morceaux = [m for m in _COUPURE.split(texte) if m]
    lignes, courante = [], ""
    for m in morceaux:
        essai = courante + m
        if len(essai.rstrip()) <= largeur or not courante:
            courante = essai
        else:
            lignes.append(courante.rstrip())
            courante = m
    if courante.strip():
        lignes.append(courante.rstrip())
    return "\n".join(lignes[:4]) + ("..." if len(lignes) > 4 else "")


# =============================================================================
# Rendu "reseau" : le style des scripts d'origine du projet
# =============================================================================
#
# Reproduit draw_KG_from_Amazon-KG.py, draw_KG_from_Amazon_books.py et
# draw_KG_sports.py : disposition spring (graine 42, scale 20, k = 3/sqrt(n)),
# noeuds carres dont l'aire suit le degre, produits en vert et entites en gris
# clair, etiquettes de relation dans une boite bleu pale a bord noir.
#
# UNE SEULE PROPORTION CHANGE, et il faut dire laquelle. Les figures d'origine
# faisaient 14 pouces de large avec une police 8. Reduites a la largeur d'une
# colonne LNCS -- 4,8 pouces, et 2,35 pour une demi-colonne -- cette police
# tombe a 2,7 puis 1,3 point. C'est la cause de l'illisibilite d'origine, et
# non la police en elle-meme. On produit donc la figure A SA TAILLE FINALE,
# ce qui oblige a agrandir la police RELATIVEMENT a la figure : le dessin est
# le meme, la densite de texte est plus forte.
#
# L'aire des noeuds suit la meme regle : exprimee en points carres, elle ne
# suit pas la taille de la figure, il faut donc la reduire du carre du rapport
# des largeurs pour retrouver l'aspect d'origine.

_LARGEUR_ORIGINE = 14.0        # pouces, rcParams des scripts d'origine
_TAILLE_NOEUD_ORIGINE = 300    # node_size = degre * 300


def _dessiner_reseau(G, chemin_sortie, taille, police=1.0, graine=42,
                     avec_relations=True, titre=None):
    """Rendu spring/carres des scripts d'origine, a la taille finale voulue."""
    import numpy as np

    largeur, hauteur = taille
    fig, ax = plt.subplots(figsize=(largeur, hauteur))
    ax.axis("off")

    pos = nx.spring_layout(G, seed=graine, scale=20,
                           k=3.0 / np.sqrt(max(1, G.order())))
    degres = dict(G.degree)
    facteur_aire = (largeur / _LARGEUR_ORIGINE) ** 2

    def couleur(n, d):
        if d.get("genre") == "item":
            return COULEUR_ITEM
        return COULEUR_PARTAGE if d.get("partage") else "#d9dde1"

    noeuds = list(G.nodes())
    couleurs = [couleur(n, G.nodes[n]) for n in noeuds]
    aires = [max(12.0, degres[n] * _TAILLE_NOEUD_ORIGINE * facteur_aire)
             for n in noeuds]

    # Limites fixees AVANT toute mesure : le desserrage mesure en pixels et
    # convertit en coordonnees de donnees, il porte a faux si le repere change
    # ensuite.
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    marge_x = 0.18 * (max(xs) - min(xs) or 1.0)
    marge_y = 0.18 * (max(ys) - min(ys) or 1.0)
    ax.set_xlim(min(xs) - marge_x, max(xs) + marge_x)
    ax.set_ylim(min(ys) - marge_y, max(ys) + marge_y)

    # spring_layout place des POINTS ; il ignore la place que prendra le
    # libelle. A 14 pouces cela ne se voyait pas -- le texte etait minuscule
    # devant la figure. A 2,35 pouces avec une police lisible, le texte occupe
    # six fois plus de surface relative et les libelles se recouvrent. On
    # deplace donc les noeuds, ETIQUETTE COMPRISE, jusqu'a ce que plus aucune
    # paire ne se chevauche : la disposition spring donne l'arrangement
    # general, la mesure reelle regle le detail.
    # Libelles en TEXTE NU, comme dans les scripts d'origine : un petit carre
    # de couleur marque le noeud, le texte se pose par-dessus sans cadre. La
    # version encadree essayee auparavant alourdissait le dessin au point de
    # masquer la structure -- on ne voyait plus que des pavés.
    textes = {}
    for n in noeuds:
        x, y = pos[n]
        textes[n] = ax.text(
            x, y, _replier(_sans_asin(n), LARGEUR_LIBELLE, UNE_LIGNE),
            ha="center", va="center", fontsize=TAILLE_ENTITE,
            fontweight="bold", family="sans-serif", zorder=6, color="black")
    pos = desserrer(fig, ax, textes, pos, fixes=set(), marge=0.05)

    if avec_relations:
        pass

    # Aretes puis marqueurs, sous les libelles. Traces APRES le desserrage :
    # traces avant, ils rejoindraient les positions d'origine.
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color="black",
                           width=0.5, alpha=0.45)
    nx.draw_networkx_nodes(G, pos, ax=ax, nodelist=noeuds, node_shape="s",
                           node_color=couleurs, node_size=aires,
                           edgecolors="none")
    for t_art in textes.values():
        t_art.set_zorder(t_art.get_zorder() + 10)

    if avec_relations:
        # Etiquettes PIVOTEES le long de l'arete, dans une boite bleu pale a
        # bord noir : c'est networkx qui les place, exactement comme dans les
        # scripts d'origine (rotate=True est son defaut).
        rel = nx.get_edge_attributes(G, "relation")
        nx.draw_networkx_edge_labels(
            G, pos, ax=ax, edge_labels=rel, font_color="black",
            font_size=TAILLE_RELATION, font_family="sans-serif",
            bbox=dict(boxstyle="round,pad=0.25", facecolor="lightblue",
                      edgecolor="black", linewidth=0.5))

    if titre:
        ax.set_title(titre, fontsize=TAILLE_ITEM + 1, pad=6)
    os.makedirs(os.path.dirname(os.path.abspath(chemin_sortie)), exist_ok=True)
    fig.savefig(chemin_sortie, dpi=300, facecolor="white",
                bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    partagees = sum(1 for _n, d in G.nodes(data=True) if d.get("partage"))
    entites = sum(1 for _n, d in G.nodes(data=True) if d.get("genre") != "item")
    print("  %-42s %2d entites dont %d partagee(s)  [style reseau]"
          % (os.path.basename(chemin_sortie), entites, partagees))
    return partagees


def dessiner(G, chemin_sortie, titre=None, graine=7, ecart=None,
             taille=None, avec_relations=True, vertical=False, police=1.0,
             circulaire=False, rayon=2.5, secteur_libre=90.0,
             style="boites"):
    # Les tailles de police sont exprimees en points DANS LA FIGURE. Si la
    # figure est ensuite reduite par LaTeX, elles le sont d'autant. La regle
    # est donc de produire la figure A SA TAILLE FINALE (option --largeur) et
    # de ne pas la redimensionner a l'inclusion.
    global TAILLE_ITEM, TAILLE_ENTITE, TAILLE_RELATION
    _ti, _te, _tr = TAILLE_ITEM, TAILLE_ENTITE, TAILLE_RELATION
    TAILLE_ITEM = max(4.5, TAILLE_ITEM * police)
    TAILLE_ENTITE = max(4.0, TAILLE_ENTITE * police)
    TAILLE_RELATION = max(3.5, TAILLE_RELATION * police)
    global LARGEUR_LIBELLE, UNE_LIGNE
    _lw, _ul = LARGEUR_LIBELLE, UNE_LIGNE
    if police < 0.85:
        # Figure compacte : on REPLIE les libelles au lieu de les tronquer.
        # Tronquer dans une figure dont l'objet est la lisibilite revient a
        # supprimer l'information qu'on veut montrer -- 'Mass Market Pape...'
        # ne dit plus rien. Replier coute de la hauteur, que le desserrage
        # sait gerer.
        LARGEUR_LIBELLE, UNE_LIGNE = 13, False
    try:
        if style == "reseau":
            return _dessiner_reseau(G, chemin_sortie, taille or (4.8, 3.6),
                                    police, 42, avec_relations, titre)
        return _dessiner(G, chemin_sortie, titre, graine, ecart, taille,
                         avec_relations, vertical, circulaire, rayon,
                         secteur_libre)
    finally:
        TAILLE_ITEM, TAILLE_ENTITE, TAILLE_RELATION = _ti, _te, _tr
        LARGEUR_LIBELLE, UNE_LIGNE = _lw, _ul


def _dessiner(G, chemin_sortie, titre=None, graine=7, ecart=None,
              taille=None, avec_relations=True, vertical=False,
              circulaire=False, rayon=2.5, secteur_libre=90.0):
    taille_imposee = taille is not None
    items = [n for n, d in G.nodes(data=True) if d.get("genre") == "item"]
    entites = [n for n, d in G.nodes(data=True) if d.get("genre") != "item"]
    partagees = [n for n in entites if G.nodes[n].get("partage")]
    simples = [n for n in entites if not G.nodes[n].get("partage")]

    # L'ecart entre produits doit suivre la longueur de leur libelle : sans
    # cela, un titre long ('Rose_Madder_(novel)') recouvre la colonne centrale.
    if ecart is None:
        plus_long = max((len(_replier(i, 22).split("\n")[0]) for i in items),
                        default=10)
        ecart = max(8.6, 0.34 * plus_long + 6.0)
    pos = layout_etoiles(G, items, ecart=ecart, vertical=vertical,
                         circulaire=circulaire, rayon=rayon,
                         secteur_libre=secteur_libre)

    if taille is None:
        taille = (7.6, 11.5) if vertical else (13.0, 7.2)

    fig, ax = plt.subplots(figsize=taille)
    ax.axis("off")
    ax.margins(0.22)
    # fixe les limites avant toute mesure : sans cela les boites sont mesurees
    # dans un repere qui changera ensuite, et le desserrage porte a faux
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    ax.set_xlim(min(xs) - 3.0, max(xs) + 3.0)
    ax.set_ylim(min(ys) - 2.0, max(ys) + 2.0)

    # UN NOEUD = UNE BOITE contenant son texte.
    #
    # La version precedente dessinait un marqueur ET une etiquette flottante a
    # cote : deux objets par noeud, une jonction en escalier, un rendu de
    # sortie de debogage. Une seule boite arrondie par noeud donne un graphe
    # regulier et supprime la question du placement relatif de l'etiquette.
    def boite(n, fond, bordure, couleur_texte, gras, taille_police, z, marge,
              largeur=None):
        x, y = pos[n]
        return ax.text(x, y, _replier(n, largeur or LARGEUR_LIBELLE, UNE_LIGNE),
                       ha="center", va="center", fontsize=taille_police,
                       fontweight="bold" if gras else "normal",
                       color=couleur_texte,
                       bbox=dict(boxstyle="round,pad=%.2f" % marge, fc=fond,
                                 ec=bordure, lw=1.1 if gras else 0.8),
                       zorder=z)

    textes = {}
    for n in simples:
        textes[n] = boite(n, COULEUR_ENTITE, "#9aa5ad", "#1d2429", False,
                          TAILLE_ENTITE, 4, 0.30)
    for n in partagees:
        textes[n] = boite(n, COULEUR_PARTAGE, "#b8860b", "#3d2800", True,
                          TAILLE_ENTITE, 5, 0.34)
    for n in items:
        textes[n] = boite(n, COULEUR_ITEM, "#0d3d0d", COULEUR_ITEM_TXT, True,
                          TAILLE_ITEM, 6, 0.42, largeur=22)

    # Les boites occupent bien plus de place que les points de la disposition :
    # on mesure et on desserre avant de tracer les aretes, pour que celles-ci
    # rejoignent les positions definitives.
    # marge genereuse : a 2 px les boites se frolent sans se recouvrir, ce qui
    # se lit comme un empilement. Le desserrage ne sert a rien s'il s'arrete
    # au contact.
    pos = desserrer(fig, ax, textes, pos, fixes=set(items), marge=0.18)

    nx.draw_networkx_edges(G, pos, ax=ax, edge_color=COULEUR_ARETE,
                           width=0.9, alpha=0.55)

    etiquettes = {}
    if avec_relations:
        # Les etiquettes de relation sont posees a la main, et non par
        # networkx, pour pouvoir les inclure dans le desserrage : sinon elles
        # se retrouvent sous les boites de noeuds, tronquees et illisibles.
        rel_par_arete = nx.get_edge_attributes(G, "relation")
        ens_items = set(items)

        # Une entite partagee est atteinte par les DEUX produits, le plus
        # souvent sous le meme nom de relation. L'ecrire deux fois sature la
        # bande centrale sans rien apprendre : on ne l'ecrit qu'une fois, au
        # ras de la boite partagee.
        vues_partagees = {}
        for (a, b), r in rel_par_arete.items():
            entite = b if a in ens_items else a
            if G.nodes[entite].get("partage"):
                vues_partagees.setdefault(entite, set()).add(r)

        # Quand une entite partagee est atteinte par la MEME relation des deux
        # cotes, son nom est ecrit DANS la boite, en seconde ligne. Deux
        # etiquettes flottantes de plus dans la bande centrale, deja etroite,
        # ne tenaient pas : elles finissaient tronquees par les boites voisines.
        for entite, rels in vues_partagees.items():
            if len(rels) == 1 and entite in textes:
                textes[entite].set_text(
                    "%s\n(%s)" % (_replier(entite, LARGEUR_LIBELLE, UNE_LIGNE),
                                  next(iter(rels))))

        for (a, b), r in rel_par_arete.items():
            entite = b if a in ens_items else a
            produit = a if a in ens_items else b
            partage = G.nodes[entite].get("partage")
            if partage and len(vues_partagees[entite]) == 1:
                continue              # deja portee par la boite elle-meme
            # du cote de l'entite : c'est la que l'espace est disponible,
            # toutes les aretes convergeant sur le produit
            # Du cote de l'entite, et d'autant plus loin du produit que
            # l'entite lui est propre : toutes les aretes convergent sur le
            # produit, et c'est la que les etiquettes se marchent dessus.
            t = 0.42 if partage else 0.70
            x = pos[produit][0] + t * (pos[entite][0] - pos[produit][0])
            y = pos[produit][1] + t * (pos[entite][1] - pos[produit][1])
            etiquettes[("rel", a, b)] = ax.text(
                x, y, r, ha="center", va="center", fontsize=TAILLE_RELATION,
                color="#41525e", zorder=8,
                bbox=dict(boxstyle="round,pad=0.12", fc="white",
                          ec="#c8d2d9", lw=0.4, alpha=0.95))
        tout = dict(textes)
        tout.update(etiquettes)
        positions = dict(pos)
        for cle, t in etiquettes.items():
            positions[cle] = t.get_position()
        # noeuds figes : seules les etiquettes de relation se deplacent
        # Marge plus large qu'il n'y parait necessaire : dans une figure
        # compacte, une etiquette qui frole une boite se lit comme si elle
        # etait dessus.
        desserrer(fig, ax, tout, positions, fixes=set(G.nodes()),
                  marge=0.055, iterations=220)

    # les boites repassent au-dessus des aretes fraichement tracees
    for t in textes.values():
        t.set_zorder(t.get_zorder() + 10)

    # NOTE : ne pas recalculer ici les limites des axes sur l'encombrement des
    # boites. Cela a ete essaye : les boites gardent leur taille PHYSIQUE quand
    # l'intervalle de donnees change, si bien que resserrer les limites apres
    # coup defait le desserrage -- les boites voisines se recouvrent a nouveau
    # et celles du bord depassent du cadre. Le recadrage de matplotlib
    # (bbox_inches="tight") suffit : il englobe les artistes eux-memes.

    if titre:
        ax.set_title(titre, fontsize=TAILLE_ITEM + 1, pad=8)
    os.makedirs(os.path.dirname(os.path.abspath(chemin_sortie)), exist_ok=True)
    # Toujours recadrer au plus juste : avec width=\linewidth, LaTeX ramene la
    # figure a la largeur de la colonne, et chaque bande blanche conservee est
    # de la place volee au texte -- donc de la taille de police perdue.
    fig.savefig(chemin_sortie, dpi=300, transparent=False, facecolor="white",
                bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)

    n_part = len(partagees)
    print("  %-42s %2d entites dont %d partagee(s)"
          % (os.path.basename(chemin_sortie), len(entites), n_part))
    return n_part


def main(argv=None):
    ap = argparse.ArgumentParser(description="Figures de graphe pour l'article")
    ap.add_argument("--kg", help="fichier .kg source")
    ap.add_argument("--items", nargs="+", help="noms de produits a tracer")
    ap.add_argument("--out", help="fichier de sortie (.pdf recommande)")
    ap.add_argument("--titre")
    ap.add_argument("--sans-relations", action="store_true",
                    help="masque les etiquettes de relation (graphes denses)")
    ap.add_argument("--masquer", nargs="*", default=["hasRuntimeMinutes"],
                    help="relations a ne pas tracer")
    ap.add_argument("--garder", nargs="*", default=[],
                    help="entites a conserver meme si --max-entites les "
                         "ecarterait. A utiliser des que la legende nomme une "
                         "entite. Casse et separateurs ignores.")
    ap.add_argument("--max-entites", type=int, default=None,
                    help="limite le nombre d'entites PROPRES par produit ; "
                         "les entites partagees sont toujours gardees")
    ap.add_argument("--largeur", type=float, default=None,
                    help="largeur de la figure en pouces. A regler sur la "
                         "largeur FINALE dans le document, pour que LaTeX "
                         "n'ait pas a la reduire et que la police tienne.")
    ap.add_argument("--hauteur", type=float, default=None)
    ap.add_argument("--police", type=float, default=1.0,
                    help="facteur applique aux tailles de police")
    ap.add_argument("--circulaire", action="store_true",
                    help="dispose les entites propres en anneau autour de leur "
                         "produit, secteur libre tourne vers l'autre produit")
    ap.add_argument("--ecart", type=float, default=None,
                    help="distance entre les deux produits")
    ap.add_argument("--rayon", type=float, default=2.5,
                    help="rayon de l'anneau (defaut 2.5, volontairement modere)")
    ap.add_argument("--secteur-libre", type=float, default=90.0,
                    help="angle en degres laisse libre vers l'autre produit")
    ap.add_argument("--style", choices=["boites", "reseau"], default="boites",
                    help="'boites' : une boite arrondie par noeud, disposition "
                         "en colonnes. 'reseau' : le rendu des scripts "
                         "d'origine -- disposition spring, noeuds carres "
                         "dimensionnes par le degre, etiquettes de relation "
                         "en boite bleu pale.")
    ap.add_argument("--vertical", action="store_true",
                    help="format portrait : produits empiles, pour placer deux "
                         "sous-figures cote a cote dans une colonne LNCS")
    ap.add_argument("--avec-asin", action="store_true",
                    help="affiche le suffixe '##ASIN' du sujet. Par defaut il "
                         "est masque A L'AFFICHAGE seulement : il allonge la "
                         "boite au point d'ecraser les etiquettes voisines, "
                         "sans rien apporter a la demonstration.")
    args = ap.parse_args(argv)

    if not (args.kg and args.items and args.out):
        ap.error("--kg, --items et --out sont requis")

    triplets = read_kg(args.kg, args.items)
    manquants = [i for i in args.items
                 if not any(k.lower() == i.lower() for k in triplets)]
    if manquants:
        sys.exit("Introuvable(s) dans %s : %s" % (args.kg, ", ".join(manquants)))
    for item, t in triplets.items():
        print("  %-34s %d triplets" % (item, len(t)))

    if not args.avec_asin:
        triplets = {_sans_asin(k): v for k, v in triplets.items()}

    G = construire(triplets, masquer_relations=set(args.masquer),
                   max_entites=args.max_entites,
                   entites_epinglees=args.garder)
    taille = None
    if args.largeur:
        taille = (args.largeur, args.hauteur or args.largeur * 1.45)
    dessiner(G, args.out, titre=args.titre, vertical=args.vertical,
             taille=taille, police=args.police, circulaire=args.circulaire,
             ecart=args.ecart,
             rayon=args.rayon, secteur_libre=args.secteur_libre,
             avec_relations=not args.sans_relations, style=args.style)
    return 0


if __name__ == "__main__":
    sys.exit(main())
