#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools_add_rules_v5.py -- Injecte dans configs/rules/common_rules.json les
tables de normalisation du document REGLES_NORMALISATION_V5.

Script a usage unique : les tables sont ensuite versionnees dans le JSON.
Les cles sont en minuscules (les pipelines appliquent 'lower' avant 'map').
"""

import io
import json
import os

CHEMIN = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "configs", "rules", "common_rules.json")


def etendre(cible, ajouts):
    """N'ecrase pas ce qui existe deja : le JSON versionne fait foi."""
    neuf = 0
    for cle, val in ajouts.items():
        if cle not in cible:
            cible[cle] = val
            neuf += 1
    return neuf


# --- DEPARTMENT : complements V5 ---------------------------------------------
DEPARTMENT = {
    "unisex-adult": "Unisex Adult", "unisex adult": "Unisex Adult",
    "unisex_adult": "Unisex Adult", "unisex-adults": "Unisex Adult",
    "unisex": "Unisex", "unisex youth": "Unisex Youth",
    "unisex-teen": "Unisex Teen", "teen": "Unisex Teen",
    "teen-boys": "Teen Boys", "teen-girls": "Teen Girls",
    "unisex-child": "Unisex Kids", "unisex kid": "Unisex Kids",
    "unisex kids": "Unisex Kids", "unisex-kids": "Unisex Kids",
    "unisex-baby": "Unisex Baby", "unisex babies": "Unisex Baby",
    "children": "Kids", "child": "Kids", "kids": "Kids", "kid": "Kids",
    "ladies": "Women", "female": "Women", "womens": "Women", "women's": "Women",
    "girls": "Girls", "girl": "Girls", "baby-girls": "Baby Girls",
    "baby-boys": "Baby Boys", "youth": "Youth", "adult": "Adult",
    "adults": "Adult", "infant": "Baby", "baby": "Baby", "newborn": "Baby",
}

# --- AGE RANGE (document V5) --------------------------------------------------
AGE_RANGE = {
    "adult": "Adult", "adults": "Adult", "18+": "Adult", "18+ yrs": "Adult",
    "18 yrs": "Adult", "18 years and up": "Adult", "adults only": "Adult",
    "kid": "Kid", "kids": "Kid", "child": "Kid", "children": "Kid",
    "youth": "Youth", "teen": "Teen", "teenager": "Teen",
    "teens and adults": "Teen & Adult", "teen and adults": "Teen & Adult",
    "teenager to adults": "Teen & Adult", "teenager and adults": "Teen & Adult",
    "teenagers and adults": "Teen & Adult", "teenagers on up": "Teen & Adult",
    "teenagers adults": "Teen & Adult", "teen; adult": "Teen & Adult",
    "teen - adult": "Teen & Adult",
    "baby": "Baby", "infant": "Baby", "newborn": "Baby", "babies": "Baby",
    "toddler": "Toddler", "toddlers": "Toddler", "preschool": "Toddler",
    "any age group": "All Ages", "all ages": "All Ages",
    "all age groups": "All Ages", "any": "All Ages", "any age": "All Ages",
}

# --- COUNTRY OF ORIGIN (document V5) -----------------------------------------
_PAYS = {
    "USA": ["usa", "u.s.a.", "u.s.a", "us", "u.s.", "u.s", "united states",
            "united states of america", "america", "american"],
    "China": ["china", "cn", "prc", "chinese", "p.r.c.", "mainland china"],
    "Japan": ["japan", "jp", "japanese"],
    "South Korea": ["korea", "south korea", "republic of korea", "korean", "kr"],
    "United Kingdom": ["uk", "united kingdom", "great britain", "england",
                       "britain", "british", "gb", "scotland", "wales"],
    "Taiwan": ["taiwan", "tw", "chinese taipei"],
    "Germany": ["germany", "de", "deutschland", "german"],
    "France": ["france", "fr", "french"],
    "Italy": ["italy", "it", "italian"],
    "Spain": ["spain", "es", "spanish"],
    "Switzerland": ["switzerland", "ch", "swiss"],
    "Sweden": ["sweden", "se", "swedish"],
    "Canada": ["canada", "ca", "canadian"],
    "Mexico": ["mexico", "mx", "mexican"],
    "Vietnam": ["vietnam", "vn", "vietnamese", "viet nam"],
    "Thailand": ["thailand", "th", "thai"],
    "Indonesia": ["indonesia", "id", "indonesian"],
    "Philippines": ["philippines", "ph", "filipino"],
    "India": ["india", "in", "indian"],
    "Australia": ["australia", "au", "australian"],
    "Israel": ["israel", "il", "israeli"],
    "Turkey": ["turkey", "tr", "turkish"],
    "Poland": ["poland", "pl", "polish"],
    "Netherlands": ["netherlands", "nl", "holland", "dutch"],
    "Brazil": ["brazil", "br", "brazilian"],
    "Bangladesh": ["bangladesh", "bd"],
    "Pakistan": ["pakistan", "pk"],
    "Malaysia": ["malaysia", "my"],
    "Cambodia": ["cambodia", "kh"],
    "Sri Lanka": ["sri lanka", "lk"],
}
COUNTRY = {v: canon for canon, variantes in _PAYS.items() for v in variantes}

# --- POWER SOURCE (document V5) ----------------------------------------------
POWER_SOURCE = {
    "ac/dc": "AC/DC", "ac dc": "AC/DC", "ac": "Corded Electric",
    "battery powered": "Battery Powered", "battery-powered": "Battery Powered",
    "battery": "Battery Powered", "batteries": "Battery Powered",
    "battery operated": "Battery Powered", "dc": "Battery Powered",
    "rechargeable": "Rechargeable", "rechargeable battery": "Rechargeable",
    "usb": "USB", "usb powered": "USB", "usb-powered": "USB",
    "manual": "Manual", "hand powered": "Manual", "hand-powered": "Manual",
    "hand_powered": "Manual", "manpowered": "Manual", "human": "Manual",
    "hand operated": "Manual", "foot pump": "Manual",
    "corded electric": "Corded Electric", "electric": "Corded Electric",
    "corded": "Corded Electric", "plug-in": "Corded Electric",
    "gas powered": "Gas Powered", "gas": "Gas Powered", "gasoline": "Gas Powered",
    "solar powered": "Solar Powered", "solar": "Solar Powered",
    "handheld": "Handheld", "propane": "Propane", "diesel": "Diesel",
}

# --- CLOSURE TYPE (document V5) ----------------------------------------------
CLOSURE = {
    "hook and loop": "Hook and Loop", "hook & loop": "Hook and Loop",
    "velcro": "Hook and Loop", "velcro closure": "Hook and Loop",
    "hook,loop": "Hook and Loop", "loop": "Hook and Loop", "hook": "Hook",
    "pull on": "Pull On", "pull-on": "Pull On", "pullon": "Pull On",
    "zipper": "Zipper", "zip": "Zipper", "zip-up": "Zipper", "zippered": "Zipper",
    "snap": "Snap", "snaps": "Snap", "snap closure": "Snap",
    "buckle": "Buckle", "buckles": "Buckle", "clip": "Clip", "clips": "Clip",
    "drawstring": "Drawstring", "button": "Button", "buttons": "Button",
    "lace-up": "Lace-Up", "lace up": "Lace-Up", "laceup": "Lace-Up",
    "elastic": "Elastic", "magnetic": "Magnetic", "tie": "Tie",
    "slip-on": "Slip-On", "slip on": "Slip-On", "twist on": "Twist On",
    "screw": "Screw", "latch": "Latch",
}

# --- FINISH (document V5) -----------------------------------------------------
FINISH = {
    "matte": "Matte", "matt": "Matte", "flat": "Matte",
    "powder coated": "Powder Coated", "powder-coated": "Powder Coated",
    "painted": "Painted", "paint": "Painted",
    "polished": "Polished", "polish": "Polished", "mirror polished": "Polished",
    "chrome": "Chrome", "chromed": "Chrome", "chrome plated": "Chrome",
    "vinyl coating": "Vinyl Coated", "vinyl coated": "Vinyl Coated",
    "vinyl": "Vinyl Coated",
    "brushed": "Brushed", "anodized": "Anodized", "glossy": "Glossy",
    "gloss": "Glossy", "satin": "Satin", "natural": "Natural",
    "machined": "Machined", "smooth": "Smooth", "textured": "Textured",
    "galvanized": "Galvanized", "coated": "Coated", "plated": "Plated",
}

# --- SEASONS (document V5) ----------------------------------------------------
SEASONS = {
    "all seasons": "All Seasons", "all season": "All Seasons", "all": "All Seasons",
    "year round": "All Seasons", "year-round": "All Seasons",
    "4 season": "4 Season", "4 seasons": "4 Season", "4": "4 Season",
    "3 season": "3 Season", "3 seasons": "3 Season", "3": "3 Season",
    "winter": "Winter", "summer": "Summer", "fall": "Fall",
    "autumn": "Fall", "spring": "Spring",
}

# --- REUSABILITY --------------------------------------------------------------
REUSABILITY = {
    "reusable": "Reusable", "re-usable": "Reusable", "washable": "Reusable",
    "single use": "Single Use", "single-use": "Single Use",
    "disposable": "Single Use", "one time use": "Single Use",
    "rechargeable": "Rechargeable",
}

# --- MOUNTING / INSTALLATION --------------------------------------------------
MOUNTING = {
    "wall mount": "Wall Mount", "wall-mount": "Wall Mount",
    "wall mounted": "Wall Mount", "wall": "Wall Mount",
    "tabletop": "Tabletop", "table top": "Tabletop", "desktop": "Tabletop",
    "freestanding": "Freestanding", "free standing": "Freestanding",
    "ceiling mount": "Ceiling Mount", "ceiling": "Ceiling Mount",
    "floor": "Floor", "floor standing": "Floor",
    "clamp": "Clamp", "clip-on": "Clip-On", "clip on": "Clip-On",
    "self-adhesive": "Adhesive", "self adhesive": "Adhesive",
    "adhesive": "Adhesive", "magnetic": "Magnetic",
    "screw": "Screw", "bolt-on": "Bolt-On", "bolt on": "Bolt-On",
    "flange mount": "Flange Mount", "panel mount": "Panel Mount",
    "door mount": "Door Mount", "crib mount": "Crib Mount",
    "under cabinet": "Under Cabinet", "pole mount": "Pole Mount",
}

# --- PACK SIZE : tranches sur le nombre d'articles ---------------------------
# format attendu par bin_value() : [label, borne_basse, borne_haute], null = infini
PACK_BINS = [
    ["Single", 1, 1],
    ["2-3 Pack", 2, 3],
    ["4-6 Pack", 4, 6],
    ["7-12 Pack", 7, 12],
    ["Bulk (13+)", 13, None],
]


def main():
    with io.open(CHEMIN, encoding="utf-8") as fh:
        regles = json.load(fh)

    ajouts = 0
    ajouts += etendre(regles.setdefault("department_map", {}), DEPARTMENT)
    regles.setdefault("age_range_map", {})
    ajouts += etendre(regles["age_range_map"], AGE_RANGE)
    for nom, table in (("country_map", COUNTRY), ("power_source_map", POWER_SOURCE),
                       ("closure_map", CLOSURE), ("finish_map", FINISH),
                       ("seasons_map", SEASONS), ("reusability_map", REUSABILITY),
                       ("mounting_map", MOUNTING)):
        regles.setdefault(nom, {})
        ajouts += etendre(regles[nom], table)
    if "pack_bins" not in regles:
        regles["pack_bins"] = PACK_BINS
        ajouts += 1

    with io.open(CHEMIN, "w", encoding="utf-8") as fh:
        json.dump(regles, fh, ensure_ascii=False, indent=2, sort_keys=True)

    print("%d entrees ajoutees dans %s" % (ajouts, CHEMIN))
    for nom in sorted(regles):
        val = regles[nom]
        if isinstance(val, (dict, list)):
            print("  %-26s %d" % (nom, len(val)))


if __name__ == "__main__":
    main()
