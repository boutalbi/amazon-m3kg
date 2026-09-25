#!/usr/bin/env bash
# =============================================================================
# Finalisation de l'article une fois la reconstruction v2 terminee.
#
# Attend que les 15 categories aient leur rapport, puis :
#   0. post-traite chaque categorie (finalize_outputs.py) : filtre tri-modal
#      et separation des signaux d'evaluation hors du .kg ; export N-Triples ;
#   1. regenere le tableau 4 (statistiques) et les macros de chiffres, qui
#      alimentent aussi la ligne Amazon-M3KG du tableau 1 ;
#   2. regenere les quatre figures depuis les .kg definitifs -- jusqu'ici la
#      figure Books M3KG sortait d'un extrait ;
#   3. recompile l'article et verifie la pagination.
#
# La presence des rapports est la seule verification qui fasse foi : le
# marqueur out_final/.v2/Clothing_Shoes_and_Jewelry a ete pose a l'avance
# (voir NOTE_RECONSTRUCTION.md) et ne prouve rien.
#
#   bash paper/finalize.sh            attend puis finalise
#   bash paper/finalize.sh --now      finalise avec ce qui est present
# =============================================================================
set -u
PY="C:/Users/Bouta/AppData/Local/Programs/Python/Python312/python.exe"
export PATH="/c/texlive/2026/bin/windows:$PATH"
cd "$(dirname "$0")/.."

ATTENDUS=15
horodate() { date "+%H:%M:%S"; }

if [ "${1:-}" != "--now" ]; then
  echo "[$(horodate)] attente des $ATTENDUS rapports..."
  while true; do
    n=$(ls out_final/*.report.json 2>/dev/null | wc -l)
    if [ "$n" -ge "$ATTENDUS" ]; then
      break
    fi
    sleep 120
  done
  echo "[$(horodate)] $n rapports presents"
fi

echo "[$(horodate)] categories presentes :"
ls out_final/*.report.json | sed 's#.*/##;s/\.report\.json//' | tr '\n' ' '; echo

echo "[$(horodate)] 0/3 post-traitement : filtre tri-modal + signaux d'evaluation a part"
"$PY" finalize_outputs.py -o out_final --all 2>&1 | grep -E "tri-modal|finalis|absent"

echo "[$(horodate)] 0b/3 export N-Triples (point 10) de chaque categorie"
for r in out_final/*.report.json; do
  [ -f "$r" ] || continue
  c=$(basename "$r" .report.json)
  # deja exporte depuis le .kg courant : on saute
  if [ -f "out_final/$c.nt.gz" ] && [ "out_final/$c.nt.gz" -nt "out_final/$c.kg" ]; then continue; fi
  "$PY" export_ntriples.py -o out_final --category "$c" 2>&1 | grep -v Warning
done

# les rapports des categories archivees vivent dans out_final/reports/ ;
# ceux des categories encore decompressees y sont recopies
mkdir -p out_final/reports
cp out_final/*.report.json out_final/reports/ 2>/dev/null
for d in out_final/recbole/*/; do c=$(basename "$d"); cp "$d/$c.recbole.json" out_final/reports/ 2>/dev/null; done

echo "[$(horodate)] 1/3 tableau 4 et macros de chiffres"
"$PY" paper/generate_tables.py
# part apprise / manuelle : APRES generate_tables.py, qui reecrit numbers.tex
"$PY" paper/learned_share.py 2>&1 | grep "%"

echo "[$(horodate)] 1b/3 analyses inter-categories (point 7a) et vocabulaire (point 10)"
"$PY" analyze_overlap.py -o out_final 2>&1 | grep -E "liees|ecrit" -A 8 | head -12
"$PY" paper/relation_vocabulary.py 2>&1 | tail -3
# effet v1 -> v2 (point 16) : lit reports_v1/ et les journaux logs_v2/
"$PY" paper/v2_effect.py 2>&1 | tail -1
# utilisateurs partages (point 7b) : lit les .inter exportes, sinon les avis
"$PY" analyze_shared_users.py -o out_final --avis /c/Users/Bouta/Downloads 2>&1 | grep -E "distincts|communs" | head -4

echo "[$(horodate)] 1c/3 taux de liens morts, echantillon stratifie (point 13)"
"$PY" measure_dead_links.py -o out_final --par-categorie 300 2>&1 | grep -E "TOTAL|macros"
# macros d'interactions (exports RecBole presents), et le supplement
"$PY" paper/interaction_macros.py 2>&1 | tail -1
# face-a-face Amazon-KG (resultats RecBole du dossier M3KG_vs_AmazonKG)
"$PY" paper/generate_head_to_head.py 2>&1 | tail -1
"$PY" paper/head_to_head_stats.py > /dev/null 2>&1

echo "[$(horodate)] 2/3 figures depuis les .kg definitifs"
bash paper/generate_figures.sh 2>&1 | grep -E "partagees|Introuv|Error|TERMINE"

echo "[$(horodate)] 3/3 compilation (article + supplement)"
cd paper
latexmk -pdf -interaction=nonstopmode supplement/supplement.tex -outdir=supplement > /dev/null 2>&1
grep -o "Output written on .*supplement.pdf ([0-9]* pages" supplement/supplement.log | tail -1
latexmk -pdf -interaction=nonstopmode main.tex > /dev/null 2>&1
grep -o "Output written on main.pdf ([0-9]* pages" main.log | tail -1
R=$(pdftotext main.pdf - 2>/dev/null | awk '/\x0c/{p++} /^References$/{print p+1}' | head -1)
L=$(pdftotext -f "$R" -l "$R" main.pdf - 2>/dev/null | awk '/^References$/{exit} {n++} END{print n}')
echo "references page $R, $L lignes de contenu avant elles"
if [ "$R" -gt 12 ]; then
  echo "ATTENTION : contenu au-dela de 12 pages"
fi
echo "[$(horodate)] TERMINE"
