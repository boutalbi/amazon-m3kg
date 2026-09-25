#!/usr/bin/env bash
# =============================================================================
# Construction definitive de toutes les categories disponibles.
#
# Une categorie deja construite (presence de son .report.json) est IGNOREE :
# le script est donc relancable a volonte, et l'ordre peut etre change en
# cours de route sans refaire ce qui est fait.
#
# Ordre : Books et Sports_and_Outdoors en tete a la demande, le reste par
# taille croissante.
#
# Config en vigueur : subject.disambiguate = always. Le sujet des triplets est
# 'Nom ##ASIN' pour tous les produits, ce qui evite la fusion irreversible des
# homonymes (34,9 % des produits CDs_and_Vinyl, 21,4 % de Movies_and_TV).
# =============================================================================
PY="C:/Users/Bouta/AppData/Local/Programs/Python/Python312/python.exe"
SRC="C:/Users/Bouta/Downloads"
cd "$(dirname "$0")"
mkdir -p out_final logs_final

CATS="Books
      Sports_and_Outdoors
      Arts_Crafts_and_Sewing
      Amazon_Fashion
      Beauty_and_Personal_Care
      Automotive
      Cell_Phones_and_Accessories
      Electronics
      Clothing_Shoes_and_Jewelry
      Toys_and_Games
      Digital_Music
      All_Beauty
      Baby_Products
      Movies_and_TV
      CDs_and_Vinyl"

for cat in $CATS; do
  fichier="$SRC/meta_${cat}.jsonl.gz"
  if [ ! -f "$fichier" ]; then
    echo "$cat : fichier absent, ignore"
    continue
  fi
  if [ -f "out_final/${cat}.report.json" ]; then
    echo "$cat : deja construit, ignore"
    continue
  fi
  debut=$(date +%s)
  "$PY" build_trimodal_kg.py build -c configs/categories.yaml --category "$cat" \
      -i "$fichier" -o out_final/ > "logs_final/${cat}.build.log" 2>&1
  if [ $? -ne 0 ]; then
    echo "$cat : BUILD ECHEC"
    tail -6 "logs_final/${cat}.build.log"
    continue
  fi
  "$PY" audit_kg.py -o out_final/ --category "$cat" \
      > "logs_final/${cat}.audit.txt" 2>&1
  "$PY" check_images.py -o out_final/ --category "$cat" \
      > "logs_final/${cat}.images.txt" 2>&1
  echo "$cat termine en $(( ($(date +%s)-debut)/60 )) min -- $(grep -m1 'score global' "logs_final/${cat}.audit.txt")"
done
echo TERMINE
