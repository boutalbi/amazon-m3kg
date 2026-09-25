#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rendu d'origine, REPRIS TEL QUEL.

Port fidele du bloc de dessin de draw_KG_from_Amazon-KG.py,
draw_KG_from_Amazon_books.py et draw_KG_sports.py :

    rcParams['figure.figsize'] = 14, 10
    pos = nx.spring_layout(G, seed=42, scale=20, k=3/np.sqrt(G.order()))
    d = dict(G.degree)
    nx.draw(G, pos, with_labels=True, node_color=colors, nodelist=d,
            node_size=[d[k]*300 for k in d], font_size=8, font_weight='bold',
            font_family='sans-serif', node_shape="s")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels,
            font_color='black', font_size=6, font_family='sans-serif',
            bbox=dict(boxstyle="round,pad=0.8", facecolor="lightblue",
                      edgecolor="black", linewidth=2))
    plt.tight_layout()
    plt.savefig(..., dpi=50, bbox_inches='tight', transparent=True)

La SOURCE des donnees change -- les triplets sont lus dans les fichiers .kg au
lieu d'etre reconstruits depuis les metadonnees -- de sorte que la comparaison
porte sur le rendu et sur rien d'autre.

Toutes les valeurs d'origine restent les DEFAUTS : sans option, ce script
redonne exactement la figure des scripts cites. Cinq reglages sont ouverts,
chacun pour corriger un defaut precis une fois la figure reduite a la largeur
d'une colonne LNCS :

  --police-noeuds / --police-relations   8 et 6 devenaient 2,7 et 2,1 points
  --largeur / --hauteur                  etire la disposition
  --compenser-police                     compense la reduction due a --largeur
  --ecart                                ancre les deux produits, que le
                                         ressort colle sinon l'un a l'autre
  --replier                              coupe les libelles sur le blanc
                                         souligne, via le wrap_text du projet

Un seul ajout au dessin : les entites reliees a PLUSIEURS produits sont en
jaune. C'est le partage qui porte la demonstration, et sans marque il faut
suivre les aretes une a une pour le voir.

    python original_rendering.py --kg <fichier.kg> --items "A" "B" --out x.png
"""

import argparse
import sys
import textwrap

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt          # noqa: E402
import networkx as nx                    # noqa: E402
from pylab import rcParams               # noqa: E402

from kg_figures import read_kg, _sans_asin, _sans_prefixe  # noqa: E402

rcParams["figure.figsize"] = 14, 10


def wrap_text(text, max_width=15):
    """Repli des libelles, repris de wrap_text() dans draw_KG_from_Amazon-KG.py.

    Les noeuds d'Amazon-KG s'appellent 'American_novels_adapted_into_television
    _shows' et ne contiennent aucun espace : sans coupe sur le blanc souligne
    ils sortent du cadre.
    """
    text = str(text)
    if len(text) <= max_width:
        return text
    if "_" in text:
        parts = text.split("_")
        if max(len(p) for p in parts) <= max_width:
            return "\n".join(parts)
    return "\n".join(textwrap.wrap(text, width=max_width))


COULEUR_PRODUIT = "green"
COULEUR_ENTITE = "lightgrey"
# Entite reliee a PLUSIEURS produits. Seul ajout aux deux couleurs d'origine :
# c'est le partage qui porte la demonstration de l'article, et sans marque il
# faut suivre les aretes une a une pour le voir.
COULEUR_PARTAGEE = "gold"


def construire(triplets_par_item, max_entites=0):
    """Graphe au format des scripts d'origine : produits verts, entites gris
    clair, entites partagees en jaune, relation portee par l'arete."""
    occurrences = {}
    for item, triplets in triplets_par_item.items():
        for _relation, valeur in triplets:
            occurrences.setdefault(valeur, set()).add(item)

    # Troncature eventuelle : on ne coupe QUE dans les entites propres, et
    # jamais dans les partagees. Reduire la largeur imprimee de moitie oblige a
    # reduire le nombre de noeuds de moitie pour garder la meme lisibilite ;
    # autant que ce soit le decor qui parte, pas la demonstration.
    retenus = {}
    for item, triplets in triplets_par_item.items():
        partagees = [(r, v) for r, v in triplets if len(occurrences[v]) > 1]
        propres = [(r, v) for r, v in triplets if len(occurrences[v]) == 1]
        if max_entites:
            vus, garde = set(), []
            for r, v in propres:
                if v in vus:
                    continue
                vus.add(v)
                garde.append((r, v))
                if len(garde) >= max_entites:
                    break
            propres = garde
        retenus[item] = partagees + propres

    G = nx.Graph()
    for item, triplets in retenus.items():
        G.add_node(_sans_asin(item), color=COULEUR_PRODUIT)
        for _relation, valeur in triplets:
            partagee = len(occurrences[valeur]) > 1
            G.add_node(valeur,
                       color=COULEUR_PARTAGEE if partagee else COULEUR_ENTITE)
    for item, triplets in retenus.items():
        for relation, valeur in triplets:
            r = _sans_prefixe(relation)
            G.add_edge(_sans_asin(item), valeur, relation=r)
    n_part = sum(1 for v, s in occurrences.items() if len(s) > 1)
    print("  %d entites partagees par plusieurs produits" % n_part)
    return G


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--kg", required=True)
    ap.add_argument("--items", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--masquer", nargs="*", default=["hasRuntimeMinutes"])
    # SEULS reglages ouverts. La disposition, la taille des noeuds, la boite
    # des etiquettes et le reste demeurent ceux des scripts d'origine.
    ap.add_argument("--police-noeuds", type=float, default=8.0,
                    help="font_size des libelles de noeud (origine : 8)")
    ap.add_argument("--police-relations", type=float, default=6.0,
                    help="font_size des etiquettes de relation (origine : 6)")
    # Elargir la figure SANS toucher a la hauteur etire la disposition a
    # l'horizontale : les deux moyeux, cote a cote, s'ecartent d'autant.
    # networkx ne force pas un rapport d'aspect egal, l'etirement est donc
    # direct. En contrepartie la figure sera plus reduite a l'inclusion : la
    # police doit monter dans le meme rapport pour garder la meme taille sur
    # la page, ce dont s'occupe --compenser-police.
    ap.add_argument("--largeur", type=float, default=14.0,
                    help="largeur de la figure en pouces (origine : 14)")
    ap.add_argument("--hauteur", type=float, default=10.0,
                    help="hauteur de la figure en pouces (origine : 10)")
    ap.add_argument("--compenser-police", action="store_true",
                    help="multiplie les deux polices par largeur/14, de sorte "
                         "qu'elargir la figure ne les rapetisse pas une fois "
                         "celle-ci reduite a la largeur de la colonne.")
    # Ecartement force des deux produits : 0 = disposition d'origine intacte.
    ap.add_argument("--ecart", type=float, default=0.0,
                    help="distance imposee entre les deux noeuds produit. "
                         "0 (defaut) laisse le ressort decider, comme dans "
                         "les scripts d'origine.")
    ap.add_argument("--ressort", type=float, default=0.35,
                    help="k du second ressort, en fraction de --ecart. Plus "
                         "il est grand, plus les entites s'eloignent de leur "
                         "produit.")
    ap.add_argument("--iterations", type=int, default=200)
    ap.add_argument("--max-entites", type=int, default=0,
                    help="nombre maximal d'entites PROPRES par produit. Les "
                         "entites partagees sont toujours conservees : ce sont "
                         "elles qui portent la demonstration. 0 = tout garder.")
    ap.add_argument("--replier", type=int, default=0,
                    help="largeur de repli des libelles de noeud, en "
                         "caracteres. 0 (defaut) = pas de repli, comme dans "
                         "les scripts d'origine.")
    ap.add_argument("--dpi", type=int, default=50,
                    help="origine : 50. Sans effet sur une sortie .pdf, qui "
                         "est vectorielle.")
    args = ap.parse_args(argv)

    rcParams["figure.figsize"] = args.largeur, args.hauteur
    if args.compenser_police:
        facteur = args.largeur / 14.0
        args.police_noeuds *= facteur
        args.police_relations *= facteur
        print("  police compensee x%.2f -> %.1f / %.1f"
              % (facteur, args.police_noeuds, args.police_relations))
    print("  sur la page (colonne LNCS 4,8 po) : %.1f pt / %.1f pt"
          % (args.police_noeuds * 4.8 / args.largeur,
             args.police_relations * 4.8 / args.largeur))

    triplets = read_kg(args.kg, args.items)
    if not triplets:
        sys.exit("Aucun des items demandes n'a ete trouve dans %s" % args.kg)
    masquees = set(args.masquer)
    triplets = {k: [(r, v) for r, v in t if r not in masquees]
                for k, t in triplets.items()}
    for item, t in triplets.items():
        print("  %-34s %d triplets" % (item, len(t)))

    G = construire(triplets, args.max_entites)
    print("  %d noeuds, %d aretes" % (G.number_of_nodes(), G.number_of_edges()))

    plt.figure()
    pos = nx.spring_layout(G, seed=42, scale=20, k=3 / np.sqrt(G.order()))

    # ECARTEMENT DES PRODUITS.
    #
    # Le ressort tire les deux moyeux l'un vers l'autre : ils partagent
    # plusieurs entites, et chaque entite partagee est une arete de plus qui
    # les rapproche. Les entites en question se retrouvent donc ecrasees dans
    # l'intervalle etroit qui reste entre eux -- ce sont pourtant celles qui
    # portent la demonstration.
    #
    # Elargir la figure n'y change rien : la disposition est renormalisee, on
    # etire la peripherie sans ecarter le centre. On fixe donc les deux
    # produits a l'ecart voulu, puis on relance le ressort sur les seules
    # entites, qui vont se repartir autour des deux moyeux immobiles. C'est le
    # meme algorithme, avec deux points d'ancrage.
    produits = [n for n, dd in G.nodes(data=True) if dd.get("color") == "green"]
    if args.ecart and len(produits) == 2:
        depart = {n: np.asarray(p, dtype=float) for n, p in pos.items()}
        depart[produits[0]] = np.array([-args.ecart / 2.0, 0.0])
        depart[produits[1]] = np.array([args.ecart / 2.0, 0.0])
        # scale=None est OBLIGATOIRE avec fixed : sinon networkx renormalise
        # la disposition et deplace les points qu'on vient d'ancrer.
        pos = nx.spring_layout(G, pos=depart, fixed=produits, scale=None,
                               seed=42, iterations=args.iterations,
                               k=args.ecart * args.ressort)
        print("  produits ecartes de %.0f unites (ressort k=%.1f)"
              % (args.ecart, args.ecart * args.ressort))

    d = dict(G.degree)
    colors = [data["color"] for _, data in G.nodes(data=True)]
    labels = {edge: G.edges[edge]["relation"] for edge in G.edges()}
    etiquettes = ({n: wrap_text(n, args.replier) for n in G.nodes()}
                  if args.replier else None)
    nx.draw(G, pos, with_labels=True, labels=etiquettes,
            node_color=colors, nodelist=d,
            node_size=[d[k] * 300 for k in d], font_size=args.police_noeuds,
            font_weight="bold", font_family="sans-serif", node_shape="s")
    nx.draw_networkx_edge_labels(
        G, pos, edge_labels=labels, font_color="black",
        font_size=args.police_relations, font_family="sans-serif",
        bbox=dict(boxstyle="round,pad=0.8", facecolor="lightblue",
                  edgecolor="black", linewidth=2))
    plt.tight_layout()
    plt.savefig(args.out, dpi=args.dpi, bbox_inches="tight", transparent=True)
    plt.close()
    print("  ecrit : %s" % args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
