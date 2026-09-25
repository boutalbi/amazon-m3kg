#!/usr/bin/env bash
# =============================================================================
# Assemble le depot public amazon-m3kg (code seulement, pas de donnees) a
# partir du dossier de travail, en remplacant les chemins absolus de la
# machine par des variables d'environnement avec valeur par defaut :
#   PYTHON          interpreteur (defaut : python)
#   M3KG_DATA       dossier des meta_<CAT>.jsonl.gz et <CAT>.jsonl.gz (defaut : data)
#   M3KG_AMAZONKG   dossier Amazon-KG v2.0 (defaut : data/amazonkg)
#   M3KG_EXP        dossier des experiences RecBole (defaut : experiments/amazonkg_head_to_head)
#
#   bash prepare_repo.sh /c/Users/Bouta/PycharmProjects/amazon-m3kg
# =============================================================================
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
EXP="/c/Users/Bouta/PycharmProjects/M3KG_vs_AmazonKG"
DEST="${1:?destination}"
mkdir -p "$DEST"/{configs/rules,scripts,experiments/amazonkg_head_to_head/{configs,results,datasets},docs/figures}

# --- pipeline (racine) -------------------------------------------------------
for f in build_trimodal_kg.py audit_kg.py finalize_outputs.py check_images.py \
         fetch_images.py measure_dead_links.py compare_attributes.py \
         export_ntriples.py export_recbole.py analyze_overlap.py \
         analyze_shared_users.py build_amazonkg_subset.py \
         archive_reader.py archive_categories.py; do
  cp "$SRC/$f" "$DEST/$f"
done
cp "$SRC"/configs/categories.yaml "$DEST"/configs/
cp "$SRC"/configs/rules/*.json "$DEST"/configs/rules/

# --- lanceurs ------------------------------------------------------------------
for f in run_build.sh run_build_batch.sh run_recbole_export.sh run_discover.sh download_meta.sh \
         post_wave2.sh post_wave3.sh archive_wave2.sh; do
  cp "$SRC/$f" "$DEST/scripts/$f"
done

# --- documents : vocabulaire complet et figures du README (PNG rendus par
#     paper/supplement_to_readme.py, lance depuis le dossier de travail) --------
cp "$SRC"/paper/supplement/full_vocabulary.md "$DEST"/docs/

# --- experiences ---------------------------------------------------------------
cp "$EXP"/run_all.py "$EXP"/collect_results.py "$EXP"/final_results.md "$DEST"/experiments/amazonkg_head_to_head/
for m in CFKG CKE KGCN KGNNLS RippleNet; do cp "$EXP"/configs/${m}_*.yaml "$DEST"/experiments/amazonkg_head_to_head/configs/; done   # les modeles de l article seulement
cp "$EXP"/results/*.json "$DEST"/experiments/amazonkg_head_to_head/results/
for d in M3KG-AKGsubset-Books M3KG-AKGsubset-Movies_and_TV; do
  mkdir -p "$DEST/experiments/amazonkg_head_to_head/datasets/$d"
  cp "$EXP/datasets/$d/"* "$DEST/experiments/amazonkg_head_to_head/datasets/$d/"
done

# --- chemins absolus -> variables d'environnement -------------------------------
cd "$DEST"
PYLINE='PY="${PYTHON:-python}"'
for f in scripts/run_build.sh scripts/run_build_batch.sh scripts/run_recbole_export.sh scripts/run_discover.sh scripts/post_wave2.sh scripts/post_wave3.sh scripts/archive_wave2.sh; do
  sed -i "s#^PY=\"C:/Users/Bouta/AppData/Local/Programs/Python/Python312/python.exe\"#$PYLINE#" "$f"
  sed -i 's#^SRC="C:/Users/Bouta/Downloads"#SRC="${M3KG_DATA:-data}"#; s#^AVIS="/c/Users/Bouta/Downloads"#AVIS="${M3KG_DATA:-data}"#' "$f"
  sed -i 's#^AKG="/c/Users/Bouta/Downloads/grail_project/data_amazonkg"#AKG="${M3KG_AMAZONKG:-data/amazonkg}"#; s#^AKG="C:/Users/Bouta/Downloads/grail_project/data_amazonkg"#AKG="${M3KG_AMAZONKG:-data/amazonkg}"#' "$f"
  sed -i 's#--avis /c/Users/Bouta/Downloads#--avis "${M3KG_DATA:-data}"#' "$f"
  # les lanceurs sont dans scripts/ : se placer a la racine du depot
  sed -i 's#^cd "$(dirname "$0")"$#cd "$(dirname "$0")/.."#; s#^cd "$(dirname "$0")/.."$#cd "$(dirname "$0")/.."#' "$f"
done
sed -i 's#^DL = "C:/Users/Bouta/Downloads"#DL = os.environ.get("M3KG_DATA", "data")#' build_amazonkg_subset.py
sed -i 's#C:/Users/Bouta/Downloads/grail_project/data_amazonkg/Books#data/amazonkg/Books#; s#C:/Users/Bouta/Downloads/All_Beauty#data/All_Beauty#; s#--avis C:/Users/Bouta/Downloads#--avis data#' build_amazonkg_subset.py export_recbole.py analyze_shared_users.py
sed -i 's#^dataloaders_path:.*##' experiments/amazonkg_head_to_head/configs/*.yaml
sed -i "s#^data_path: 'C:/Users/Bouta/PycharmProjects/M3KG_vs_AmazonKG/datasets/'#data_path: 'datasets/'#" experiments/amazonkg_head_to_head/configs/*.yaml
if grep -rl "Users/Bouta" . --include=*.py --include=*.sh --include=*.yaml | grep -q .; then
  echo "ATTENTION, chemins restants :"; grep -rn "Users/Bouta" . --include=*.py --include=*.sh --include=*.yaml | cut -c1-120
fi
find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
echo "depot assemble dans $DEST"
