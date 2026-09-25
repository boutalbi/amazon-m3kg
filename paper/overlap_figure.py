#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Deux cartes de chaleur cote a cote : recouvrement d'entites (Jaccard) et
utilisateurs partages (Jaccard) entre les 15 categories.

Lit out_final/overlap.json et out_final/shared_users.json.
Ecrit paper/figures/overlap_heatmaps.{pdf,png}.

    python paper/overlap_figure.py [--annoter] [--echelle log|lin]
"""
import argparse
import io
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LogNorm

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(RACINE, "out_final")
FIG = os.path.join(RACINE, "paper", "figures", "overlap_heatmaps")

COURT = {
    "All_Beauty": "All Beauty", "Amazon_Fashion": "Fashion", "Arts_Crafts_and_Sewing": "Arts & Crafts",
    "Automotive": "Automotive", "Baby_Products": "Baby", "Beauty_and_Personal_Care": "Beauty & PC",
    "Books": "Books", "CDs_and_Vinyl": "CDs & Vinyl", "Cell_Phones_and_Accessories": "Cell Phones",
    "Clothing_Shoes_and_Jewelry": "Clothing", "Digital_Music": "Digital Music", "Electronics": "Electronics",
    "Movies_and_TV": "Movies & TV", "Sports_and_Outdoors": "Sports", "Toys_and_Games": "Toys",
    "Appliances": "Appliances", "Gift_Cards": "Gift Cards", "Grocery_and_Gourmet_Food": "Grocery",
    "Handmade_Products": "Handmade", "Home_and_Kitchen": "Home & Kitchen",
    "Industrial_and_Scientific": "Industrial", "Kindle_Store": "Kindle", "Magazine_Subscriptions": "Magazines",
    "Health_and_Household": "Health & Household", "Health_and_Personal_Care": "Health & PC",
    "Musical_Instruments": "Musical Instr.", "Office_Products": "Office", "Patio_Lawn_and_Garden": "Patio & Garden",
    "Pet_Supplies": "Pet Supplies", "Software": "Software", "Subscription_Boxes": "Subscription Boxes",
    "Tools_and_Home_Improvement": "Tools & Home Impr.", "Video_Games": "Video Games",
}


def court(c):
    """Nom court d affichage ; repli lisible pour une categorie hors table."""
    if c in COURT:
        return COURT[c]
    return c.replace("_and_", " & ").replace("_", " ").replace("Subscriptions", "Subs.").replace("Products", "")


def plus_grosses(n):
    """Les n categories les plus grosses (produits publies), d apres les rapports."""
    rap = os.path.join(OUT, "reports")
    tailles = {}
    for f in os.listdir(rap):
        if f.endswith(".report.json"):
            tailles[f[:-len(".report.json")]] = json.load(io.open(os.path.join(rap, f), encoding="utf-8"))["products_kept"]
    return sorted(sorted(tailles, key=lambda c: -tailles[c])[:n])


def matrice(chemin, cle, garder=None):
    d = json.load(io.open(chemin, encoding="utf-8"))
    cats = [c for c in d["categories"] if garder is None or c in garder]
    n = len(cats)
    M = np.full((n, n), np.nan)
    for k, v in d["paires"].items():
        a, b = k.split("|")
        if a not in cats or b not in cats:
            continue
        i, j = cats.index(a), cats.index(b)
        M[i, j] = M[j, i] = 100.0 * v[cle]
    return cats, M


def carte(ax, cats, M, titre, unite, cmap, annoter, echelle):
    n = len(cats)
    masque = np.ma.masked_invalid(M)
    vmin = np.nanmin(M[M > 0]) if echelle == "log" else 0
    norm = LogNorm(vmin=vmin, vmax=np.nanmax(M)) if echelle == "log" else None
    im = ax.imshow(masque, cmap=cmap, norm=norm, vmin=None if norm else 0)
    ax.set_xticks(range(n))
    ax.set_yticks(range(n))
    ax.set_xticklabels([court(c) for c in cats], rotation=60, ha="right", fontsize=max(7.5, 7 * 15 / n))
    ax.set_yticklabels([court(c) for c in cats], fontsize=max(7.5, 7 * 15 / n))
    ax.set_title(titre, fontsize=11)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    if annoter:
        seuil = np.nanpercentile(M, 75)
        for i in range(n):
            for j in range(n):
                if i != j and not np.isnan(M[i, j]):
                    v = M[i, j]
                    txt = ("%.1f" if v < 10 else "%.0f") % v
                    ax.text(j, i, txt, ha="center", va="center", fontsize=max(2.8, 4.5 * 15 / n),
                            color="white" if v >= seuil else "black")
    cb = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.02)
    cb.set_label(unite, fontsize=9)
    cb.ax.tick_params(labelsize=8)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--annoter", action="store_true")
    ap.add_argument("--echelle", choices=["lin", "log"], default="lin",
                    help="echelle du panneau utilisateurs ; le panneau entites est toujours en log")
    ap.add_argument("--top", type=int, default=0, help="ne garder que les N plus grosses categories")
    ap.add_argument("--sortie", default=None, help="nom de fichier (sans extension) ; defaut overlap_heatmaps[_topN]")
    args = ap.parse_args(argv)
    garder = plus_grosses(args.top) if args.top else None
    cats_e, E = matrice(os.path.join(OUT, "overlap.json"), "jaccard", garder)
    cats_u, U = matrice(os.path.join(OUT, "shared_users.json"), "jaccard", garder)
    assert cats_e == cats_u
    global FIG
    if args.sortie:
        FIG = os.path.join(os.path.dirname(FIG), args.sortie)
    elif args.top:
        FIG = FIG + "_top%d" % args.top
    n = len(cats_e)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6) if n <= 16 else (15, 7.6))
    carte(axes[0], cats_e, E, "Shared entities (Jaccard, %, log scale)", "Jaccard (%)", "Blues", args.annoter, "log")
    carte(axes[1], cats_u, U, "Shared users (Jaccard, %)", "Jaccard (%)", "Oranges", args.annoter, args.echelle)
    fig.tight_layout(w_pad=2.0)
    os.makedirs(os.path.dirname(FIG), exist_ok=True)
    fig.savefig(FIG + ".pdf")
    fig.savefig(FIG + ".png", dpi=200)
    print("ecrit", FIG + ".pdf / .png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
