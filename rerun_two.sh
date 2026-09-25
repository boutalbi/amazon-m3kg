#!/usr/bin/env bash
# Attend All_Beauty et Amazon_Fashion (fin de telechargement), attend que le
# run recbole en cours soit termine, puis reexporte les deux avec --refaire.
cd "$(dirname "$0")"
PY="C:/Users/Bouta/AppData/Local/Programs/Python/Python312/python.exe"
AVIS="/c/Users/Bouta/Downloads"
for c in All_Beauty Amazon_Fashion; do
  while [ ! -f "$AVIS/$c.jsonl.gz" ]; do sleep 30; done
done
while ! grep -q "TERMINE recbole" logs_v2/recbole.log 2>/dev/null; do sleep 60; done
for c in All_Beauty Amazon_Fashion; do
  echo "[$(date +%H:%M:%S)] $c (reexport, 4 colonnes)"
  rm -rf "out_final/recbole/$c"
  "$PY" export_recbole.py -o out_final --category "$c" --reviews "$AVIS/$c.jsonl.gz" --delete-source 2>&1 | grep -E "core|graphe|effacee|ATTENTION"
done
echo "[$(date +%H:%M:%S)] TERMINE reexport"
