#!/usr/bin/env bash
# Vague 2 : attend la fin de l archivage (place disque), puis deux lots en parallele.
cd "$(dirname "$0")"
# Le dossier de travail passe a PowerShell est deduit du depot, pas ecrit en
# dur : sans cela, lance depuis une copie, il repartait sur l'original.
ICI_WIN="$(pwd -W 2>/dev/null || pwd)"
while ! grep -q "terminees" logs_v2/archives.log 2>/dev/null; do sleep 120; done
echo "[$(date +%H:%M)] archivage termine, lancement des lots"
powershell -NoProfile -Command "Start-Process -FilePath bash -ArgumentList 'run_build_batch.sh lotA Home_and_Kitchen' -WorkingDirectory '$ICI_WIN' -RedirectStandardOutput '$ICI_WIN/logs_v2/lotA.log' -WindowStyle Hidden"
sleep 30
powershell -NoProfile -Command "Start-Process -FilePath bash -ArgumentList 'run_build_batch.sh lotB Appliances Handmade_Products Industrial_and_Scientific Grocery_and_Gourmet_Food' -WorkingDirectory '$ICI_WIN' -RedirectStandardOutput '$ICI_WIN/logs_v2/lotB.log' -WindowStyle Hidden"
echo "[$(date +%H:%M)] lots A (Home & Kitchen) et B (4 categories) lances"
