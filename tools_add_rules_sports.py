#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools_add_rules_sports.py -- Tables du document REGLES_NORMALISATION_V5 qui
concernent Sports_and_Outdoors.

Reparties en deux fichiers :
  - common_rules.json  : ce qui sert a plusieurs categories (motif, forme,
                         resistance a l'eau, protection UV, interieur/exterieur,
                         type de sangle)
  - sports_rules.json  : ce qui n'a de sens qu'en sport (type de sport, lateralite,
                         niveau, technique de peche, type de velo, type de frein)

Script a usage unique : les tables sont ensuite versionnees dans les JSON.
"""

import io
import json
import os

RACINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "configs", "rules")
COMMUN = os.path.join(RACINE, "common_rules.json")
SPORTS = os.path.join(RACINE, "sports_rules.json")


def _plat(groupes):
    """{canonique: [variantes]} -> {variante: canonique}"""
    return {v: canon for canon, variantes in groupes.items() for v in variantes}


# =============================== COMMUN =====================================

PATTERN = _plat({
    "Solid": ["solid", "plain", "single color", "solid color"],
    "Striped": ["striped", "stripe", "stripes"],
    "Camo": ["camouflage", "camo", "camoflage", "camouflauge"],
    "Floral": ["floral", "flower", "flowers"],
    "Plaid": ["plaid", "checkered", "check", "checks", "tartan"],
    "Polka Dot": ["polka dot", "polka dots", "dotted", "dots"],
    "Animal Print": ["animal print", "leopard", "zebra", "cheetah"],
    "Geometric": ["geometric", "geometrical"],
    "Graphic": ["graphic", "printed", "print", "logo"],
    "Cartoon": ["cartoon", "character"],
    "Abstract": ["abstract"],
    "Marble": ["marble", "marbled"],
})

SHAPE = _plat({
    "Round": ["round", "circular", "circle"],
    "Rectangular": ["rectangular", "rectangle"],
    "Square": ["square"],
    "Oval": ["oval", "elliptical"],
    "D-Shape": ["d-shape", "d shape", "d-shaped"],
    "L-Shape": ["l-shaped", "l shaped", "l-shape", "l shape"],
    "T-Shape": ["t-shaped", "t shape", "t-shape"],
    "U-Shape": ["u shape", "u-shape", "u-shaped"],
    "Drop Point": ["drop point", "drop"],
    "Spear Point": ["spear point", "spear"],
    "Tanto": ["tanto"],
    "Dome": ["dome", "domed"],
    "Mummy": ["mummy"],
    "Hexagonal": ["hexagonal", "hexagon"],
    "Triangular": ["triangular", "triangle"],
    "Cylindrical": ["cylindrical", "cylinder"],
    "Irregular": ["irregular"],
})

# Le document V5 fusionne Waterproof et Water Resistant en 'Water Resistant',
# et supprime les valeurs techniques (millimetres, mois, 'Self Inflating Pad').
WATER_RESISTANCE = _plat({
    "Water Resistant": ["waterproof", "water resistant", "water-resistant",
                        "water repellent", "water-repellent", "resistant",
                        "waterproof (ipx7)", "splash proof", "splashproof"],
    "Not Water Resistant": ["not water resistant", "none", "not waterproof"],
})

UV_PROTECTION = _plat({
    "Yes": ["true", "yes", "uv protection", "uv", "upf 50+", "upf50+", "uv400"],
    "No": ["no", "false", "none"],
})

INDOOR_OUTDOOR = _plat({
    "Indoor/Outdoor": ["indoor/outdoor", "indoor, outdoor", "outdoor, indoor",
                       "indoor and outdoor", "both"],
    "Outdoor": ["outdoor", "outdoors", "exterior"],
    "Indoor": ["indoor", "indoors", "interior"],
})

STRAP_TYPE = _plat({
    "Shoulder Strap": ["shoulder strap", "shoulder"],
    "Removable": ["removable", "detachable strap"],
    "Adjustable": ["adjustable", "adjustable strap"],
    "Detachable": ["detachable"],
    "Waist": ["waist", "waist strap", "belt"],
    "Wrist": ["wrist", "wrist strap"],
    "Chest": ["chest", "chest strap"],
})

# Valeurs a jeter, listees dans la section SUPPRESSIONS du document V5.
INVALIDES_SPORT = [
    "self inflating pad", "uv protection", "upper limit", "lower limit",
    "archery fletching", "utility box", "boating accessories", "trailer",
    "bike tools", "reloading equipment",
    "1200 millimeters", "800 millimeters", "1000 millimeters", "1500 millimeters",
    "5000 millimeters", "2000 mm", "800 mm", "1200mm", "1200 month", "800 month",
    "1000 month", "100 stopa", "10 foot", "1500 mil", "1800 mil", "200 meters",
    "30 months", "22 months", "44 months",
    "16 teeth", "43 teeth", "45 teeth", "48 teeth",
]

# =============================== SPORTS =====================================

SPORT_TYPE = _plat({
    "Exercise & Fitness": ["exercise & fitness", "exercise and fitness",
                           "excercise & fitness", "exercise_&_fitness",
                           "fitness", "exercise", "gym", "workout",
                           "training", "cross training"],
    "Cycling": ["cycling", "biking", "bike", "bicycling"],
    "Road Cycling": ["road cycling", "road biking"],
    "Mountain Biking": ["mountain biking", "mtb"],
    "Hunting": ["hunting", "hunt"],
    "Fishing": ["fishing", "fish"],
    "Fly Fishing": ["fly fishing"],
    "Golf": ["golf", "golfing"],
    "Archery": ["archery"],
    "Baseball": ["baseball"],
    "Softball": ["softball"],
    "Basketball": ["basketball"],
    "Soccer": ["soccer", "football (soccer)"],
    "Football": ["football", "american football"],
    "Tennis": ["tennis"],
    "Yoga": ["yoga"],
    "Pilates": ["pilates"],
    "Boxing": ["boxing"],
    "Martial Arts": ["martial arts", "mma", "karate", "judo", "taekwondo"],
    "Swimming": ["swimming", "swim"],
    "Diving": ["diving", "scuba", "scuba diving", "snorkeling"],
    "Surfing": ["surfing", "surf"],
    "Hiking": ["hiking", "hike", "trekking", "backpacking"],
    "Camping": ["camping", "camp"],
    "Camping & Hiking": ["camping and hiking", "camping & hiking",
                         "hiking & camping", "hiking and camping"],
    "Running": ["running", "run", "jogging", "trail running"],
    "Walking": ["walking"],
    "Weightlifting": ["weightlifting", "weight lifting", "powerlifting"],
    "Airsoft": ["airsoft"],
    "Paintball": ["paintball"],
    "Shooting": ["shooting", "target shooting", "sport shooting"],
    "Boating": ["boating", "sailing"],
    "Kayaking": ["kayaking", "kayak", "canoeing", "paddling"],
    "Climbing": ["climbing", "rock climbing", "bouldering"],
    "Skateboarding": ["skateboarding", "skateboard", "skating"],
    "Skiing": ["skiing", "ski"],
    "Snowboarding": ["snowboarding", "snowboard"],
    "Hockey": ["hockey", "ice hockey"],
    "Volleyball": ["volleyball"],
    "Equestrian": ["equestrian", "horse riding", "horseback riding"],
    "Outdoors": ["outdoors", "outdoor"],
    "Outdoor Lifestyle": ["outdoor lifestyle"],
    "Multi-Sport": ["multi-sport", "multi sport", "multisport", "all sports"],
})

# Le document V5 range 'Universal', 'Both', 'Left/Right' avec 'Ambidextrous'.
HAND_ORIENTATION = _plat({
    "Right": ["right", "right hand", "right handed", "right-handed", "rh"],
    "Left": ["left", "left hand", "left handed", "left-handed", "lh"],
    "Ambidextrous": ["ambidextrous", "both", "left/right", "right/left",
                     "left and right", "left & right", "right or left",
                     "universal", "either", "both hands"],
})

SKILL_LEVEL = _plat({
    "All Levels": ["all", "all levels", "any level", "all skill levels"],
    "Beginner": ["beginner", "beginners", "entry level", "starter"],
    "Intermediate": ["intermediate"],
    "Advanced": ["advanced"],
    "Expert": ["expert", "professional", "pro"],
    "Competitive": ["competitive", "competition"],
    "Recreational": ["recreational", "casual"],
    "Novice": ["novice"],
})

FISHING_TECHNIQUE = _plat({
    "All": ["all", "any", "multi", "all types", "all purpose", "universal"],
    "Spinning": ["spinning"],
    "Casting": ["casting"],
    "Spinning & Casting": ["spinning, casting", "casting, spinning",
                           "spinning & casting"],
    "Baitcasting": ["baitcasting", "bait casting"],
    "Trolling": ["trolling"],
    "Fly": ["fly", "fly fishing"],
    "Ice Fishing": ["ice fishing", "ice"],
    "Surf Fishing": ["surf fishing", "surf"],
    "Jigging": ["jigging", "jig"],
})

BIKE_TYPE = _plat({
    "Road Bike": ["road bike", "road", "racing bike"],
    "Mountain Bike": ["mountain bike", "mtb", "mountain"],
    "BMX Bike": ["bmx bike", "bmx"],
    "Cruiser Bike": ["cruiser bike", "cruiser"],
    "City Bike": ["city bike", "city", "urban bike", "commuter"],
    "Hybrid Bike": ["hybrid bike", "hybrid"],
    "Multi-Use": ["multi-use", "multi use", "multiuse", "all purpose"],
    "Triathlon Bike": ["triathlon bike", "triathlon", "time trial"],
    "Electric Bike": ["electric bike", "e-bike", "ebike", "electric"],
    "Folding Bike": ["folding bike", "folding"],
    "Kids Bike": ["kids bike", "kid bike", "children bike"],
})

BRAKE_STYLE = _plat({
    "Rim": ["rim", "rim brakes", "rimw", "rim brake", "caliper"],
    "Disc": ["disc", "disc brake", "disc brakes", "disk"],
    "Coaster": ["coaster", "coaster brake"],
    "V-Brake": ["v-brake", "v brake", "linear pull"],
    "Drum": ["drum", "drum brake"],
})


def etendre(cible, ajouts):
    neuf = 0
    for cle, val in ajouts.items():
        if cle not in cible:
            cible[cle] = val
            neuf += 1
    return neuf


def charger(chemin):
    if os.path.exists(chemin):
        with io.open(chemin, encoding="utf-8") as fh:
            return json.load(fh)
    return {}


def ecrire(chemin, contenu):
    with io.open(chemin, "w", encoding="utf-8") as fh:
        json.dump(contenu, fh, ensure_ascii=False, indent=2, sort_keys=True)


def main():
    commun = charger(COMMUN)
    n = 0
    for nom, table in (("pattern_map", PATTERN), ("shape_map", SHAPE),
                       ("water_resistance_map", WATER_RESISTANCE),
                       ("uv_protection_map", UV_PROTECTION),
                       ("indoor_outdoor_map", INDOOR_OUTDOOR),
                       ("strap_type_map", STRAP_TYPE)):
        commun.setdefault(nom, {})
        n += etendre(commun[nom], table)
    commun.setdefault("invalid_values", [])
    deja = {str(x).lower() for x in commun["invalid_values"]}
    for v in INVALIDES_SPORT:
        if v not in deja:
            commun["invalid_values"].append(v)
            n += 1
    ecrire(COMMUN, commun)

    sports = charger(SPORTS)
    sports.setdefault("_comment",
                      "Tables issues de REGLES_NORMALISATION_V5, section Sports & Outdoors.")
    m = 0
    for nom, table in (("sport_type_map", SPORT_TYPE),
                       ("hand_orientation_map", HAND_ORIENTATION),
                       ("skill_level_map", SKILL_LEVEL),
                       ("fishing_technique_map", FISHING_TECHNIQUE),
                       ("bike_type_map", BIKE_TYPE),
                       ("brake_style_map", BRAKE_STYLE)):
        sports.setdefault(nom, {})
        m += etendre(sports[nom], table)
    ecrire(SPORTS, sports)

    print("common_rules.json : +%d entrees" % n)
    for k in sorted(commun):
        if isinstance(commun[k], (dict, list)):
            print("   %-26s %d" % (k, len(commun[k])))
    print("sports_rules.json : +%d entrees" % m)
    for k in sorted(sports):
        if isinstance(sports[k], (dict, list)):
            print("   %-26s %d" % (k, len(sports[k])))


if __name__ == "__main__":
    main()
