#!/usr/bin/env bash
# =============================================================================
# Regenere les quatre figures de graphe de l'article, en PDF vectoriel.
#
# Les figures forment deux comparaisons appariees : les MEMES produits vus par
# Amazon-KG v2.0 et par Amazon-M3KG. C'est la seule facon de rendre la critique
# verifiable -- un lecteur peut refaire la figure lui-meme.
#
#   Films  : Stone (2010) et Prison Song, qui partagent Robert De Niro
#   Livres : Rose Madder et Bag of Bones, deux romans de Stephen King
#
# Sources :
#   Amazon-KG v2.0  https://github.com/WangYuhan-0520/Amazon-KG-v2.0-dataset
#   Amazon-M3KG     out_final/, produit par build_trimodal_kg.py
#
# RENDU : original_rendering.py, port fidele des scripts draw_KG_*.py du projet --
# disposition spring, noeuds carres dimensionnes par le degre, produits en
# vert, entites en gris, etiquettes de relation pivotees dans une boite bleu
# pale. Toutes les entites sont affichees, aucune troncature.
#
# Trois reglages seulement s'ecartent des valeurs d'origine, et chacun corrige
# un defaut precis :
#
#   --police-noeuds 17 --police-relations 12 --compenser-police
#       L'origine etait 8 et 6 pour une figure de 14 pouces. Reduite a la
#       largeur d'une colonne LNCS, cela donnait 2,7 et 2,1 points : illisible.
#       Ces valeurs donnent 5,8 et 4,1 points sur la page.
#
#   --largeur 20
#       Etire la disposition a l'horizontale. Effet de bord utile : reduite a
#       la largeur de colonne, la figure ne fait plus que 6 cm de haut.
#
#   --ecart 45
#       LE reglage important. Le ressort tire les deux produits l'un vers
#       l'autre -- chaque entite partagee est une arete de plus qui les
#       rapproche -- et ecrase entre eux les entites partagees, precisement
#       celles qui portent la demonstration. On ancre donc les deux produits a
#       45 unites l'un de l'autre, puis on relance le meme ressort sur les
#       seules entites. Au-dela de 45 les entites partagees s'eloignent des
#       moyeux et les etiquettes de relation, posees au milieu des aretes,
#       reviennent les recouvrir.
# =============================================================================
set -u
PY="C:/Users/Bouta/AppData/Local/Programs/Python/Python312/python.exe"
cd "$(dirname "$0")"

AKG="C:/Users/Bouta/Downloads/grail_project/data_amazonkg"
M3KG="../out_final"
OUT="figures"
REGLAGES="--police-noeuds 17 --police-relations 12 --largeur 20 --hauteur 10 \
          --compenser-police --ecart 45 --ressort 0.9 --replier 16"

# Les quatre figures de graphe ne bougent plus (paires fixes) ; on ne les
# regenere que si les .kg sont encore decompresses dans out_final/.
if [ ! -f "$M3KG/Movies_and_TV.kg" ] || [ ! -f "$M3KG/Books.kg" ]; then
  echo "figures de graphe conservees (.kg archives) ; cartes de chaleur seulement"
  "$PY" overlap_figure.py --annoter --top 12 --sortie overlap_heatmaps 2>&1 | tail -1
  "$PY" overlap_figure.py --top 99 --sortie overlap_heatmaps_33 2>&1 | tail -1
  echo "TERMINE"
  exit 0
fi

echo "--- Films : Amazon-KG v2.0 ---"
"$PY" original_rendering.py --kg "$AKG/Movies/movies.kg" \
  --items "Stone_(2010_film)" "Prison_Song" \
  --out "$OUT/amazon_kg_v2_movies.pdf" $REGLAGES

echo "--- Films : Amazon-M3KG ---"
"$PY" original_rendering.py --kg "$M3KG/Movies_and_TV.kg" \
  --items "Stone ##B0047T74CM" "Prison Song ##B00007BK2S" \
  --out "$OUT/m3kg_movies.pdf" $REGLAGES

echo "--- Livres : Amazon-KG v2.0 ---"
"$PY" original_rendering.py --kg "$AKG/Books/books.kg" \
  --items "Rose_Madder_(novel)" "Bag_of_Bones" \
  --out "$OUT/amazon_kg_v2_books.pdf" $REGLAGES

echo "--- Livres : Amazon-M3KG ---"
# hasEdition est masquee : elle porte la meme valeur que hasFormat
# ('Hardcover') et networkx ne trace qu'une arete entre deux noeuds, si bien
# que l'etiquette affichee dependrait de l'ordre de lecture du fichier.
"$PY" original_rendering.py --kg "$M3KG/Books.kg" \
  --items "Rose Madder ##1501143689" "Bag of Bones ##1982102497" \
  --out "$OUT/m3kg_books.pdf" $REGLAGES \
  --masquer hasRuntimeMinutes hasEdition

# cartes de chaleur du recouvrement (entites, utilisateurs) -- section 5
"$PY" overlap_figure.py --annoter --top 12 --sortie overlap_heatmaps 2>&1 | tail -1
  "$PY" overlap_figure.py --top 99 --sortie overlap_heatmaps_33 2>&1 | tail -1
echo "TERMINE"
