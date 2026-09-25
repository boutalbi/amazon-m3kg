#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ajoute a common_rules.json les tables de classes de l'etape 2 (conversions
et binning) et de l'etape 4 (ages).

Les bornes de poids, de volume, de charge, de longueur de lame et de capacite
reprennent telles quelles le document REGLES_NORMALISATION_V5. Les bornes
d'age suivent les tranches de developpement de l'American Academy of
Pediatrics, qui est la reference utilisee par les rayons jouets et puericulture
(0-1 mois nouveau-ne, 1-12 nourrisson, 1-3 ans bambin, 3-5 prescolaire,
5-11 enfance moyenne, 11-14 pre-adolescence, 14-18 adolescence).

Format d'une classe : [libelle, borne_basse, borne_haute], bornes incluses,
null = infini. Les tables de grandeurs sont contigues ; la table d'ages est
donnee en ordre decroissant a borne haute ouverte (voir le commentaire sur place).

Idempotent : relancer le script ne duplique rien.
"""
import io
import json
import os

RACINE = os.path.dirname(os.path.abspath(__file__))
CHEMIN = os.path.join(RACINE, "configs", "rules", "common_rules.json")

TABLES = {
    # --- etape 2 : classes de grandeurs -------------------------------------
    "weight_bins": [
        ["W01-Micro", 0, 10], ["W02-Feather", 10, 25],
        ["W03-Ultra Light", 25, 50], ["W04-Very Light", 50, 100],
        ["W05-Light", 100, 200], ["W06-Light Plus", 200, 350],
        ["W07-Light Medium", 350, 500], ["W08-Medium", 500, 750],
        ["W09-Medium Plus", 750, 1000], ["W10-Medium Heavy", 1000, 1500],
        ["W11-Heavy", 1500, 2500], ["W12-Heavy Plus", 2500, 4000],
        ["W13-Very Heavy", 4000, 7000], ["W14-Ultra Heavy", 7000, 12000],
        ["W15-Extreme", 12000, None],
    ],
    "volume_bins": [
        ["S01-Micro", 0, 5], ["S02-Tiny", 5, 20], ["S03-Mini", 20, 50],
        ["S04-Very Small", 50, 100], ["S05-Small", 100, 250],
        ["S06-Small Plus", 250, 500], ["S07-Small Medium", 500, 1000],
        ["S08-Medium", 1000, 2500], ["S09-Medium Plus", 2500, 5000],
        ["S10-Medium Large", 5000, 10000], ["S11-Large", 10000, 25000],
        ["S12-Large Plus", 25000, 50000], ["S13-Very Large", 50000, 100000],
        ["S14-Extra Large", 100000, 250000], ["S15-Massive", 250000, None],
    ],
    "load_bins": [
        ["LC01-Ultra Light", 0, 5000], ["LC02-Very Light", 5000, 10000],
        ["LC03-Light", 10000, 20000], ["LC04-Light Medium", 20000, 35000],
        ["LC05-Medium", 35000, 50000], ["LC06-Medium Plus", 50000, 75000],
        ["LC07-Medium Heavy", 75000, 100000], ["LC08-Heavy", 100000, 135000],
        ["LC09-Heavy Plus", 135000, 175000], ["LC10-Very Heavy", 175000, 250000],
        ["LC11-Ultra Heavy", 250000, 400000], ["LC12-Industrial", 400000, None],
    ],
    "blade_bins": [
        ["BL01-Micro", 0, 3], ["BL02-Very Short", 3, 6],
        ["BL03-Short", 6, 10], ["BL04-Medium Short", 10, 15],
        ["BL05-Medium", 15, 20], ["BL06-Long", 20, 30],
        ["BL07-Very Long", 30, 50], ["BL08-Extra Long", 50, None],
    ],
    "capacity_bins": [
        ["CAP01-Tiny", 0, 100], ["CAP02-Very Small", 100, 250],
        ["CAP03-Small", 250, 500], ["CAP04-Medium Small", 500, 750],
        ["CAP05-Medium", 750, 1000], ["CAP06-Medium Large", 1000, 1500],
        ["CAP07-Large", 1500, 2500], ["CAP08-Very Large", 2500, 5000],
        ["CAP09-Extra Large", 5000, 15000], ["CAP10-Massive", 15000, None],
    ],
    # --- etape 4 : tranches d'age (en MOIS) ---------------------------------
    # Ordre DECROISSANT et borne haute ouverte : bin_value retient la premiere
    # classe qui contient la valeur, donc la plus elevee dont le seuil est
    # atteint. Cette forme n'a ni trou ni recouvrement, et place correctement
    # les valeurs de seuil -- 12 mois est un bambin, pas un nourrisson.
    "age_bins": [
        ["Adult", 216, None],
        ["Teen", 168, None],
        ["Preteen", 132, None],
        ["School Age", 60, None],
        ["Preschool", 36, None],
        ["Toddler", 12, None],
        ["Infant", 1, None],
        ["Newborn", 0, None],
    ],
}


def main():
    with io.open(CHEMIN, encoding="utf-8") as f:
        regles = json.load(f)
    ajoutees, remplacees = [], []
    for cle, table in TABLES.items():
        (remplacees if cle in regles else ajoutees).append(cle)
        regles[cle] = table
    with io.open(CHEMIN, "w", encoding="utf-8") as f:
        json.dump(regles, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")
    print("ajoutees   :", ", ".join(ajoutees) or "-")
    print("remplacees :", ", ".join(remplacees) or "-")
    print("total des cles :", len(regles))


if __name__ == "__main__":
    main()
