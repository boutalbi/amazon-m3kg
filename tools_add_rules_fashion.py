#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fabrique configs/rules/fashion_rules.json : les lexiques d'extraction des
titres pour Amazon_Fashion et Clothing_Shoes_and_Jewelry.

Les termes sont tires des frequences REELLES du corpus (150 000 titres
echantillonnes) et non d'une liste imaginee : les cinquante mots les plus
frequents de ces titres sont des noms de vetements, de couleurs et de
matieres, et c'est eux qu'on encode.

Trois principes.

1. TYPE GROSSIER, SOUS-TYPE FIN. 'boots' donne le type Shoes et le sous-type
   Boot, 'necklace' le type Jewelry et le sous-type Necklace. C'est ce qui
   permet a deux produits de se rejoindre par leur rayon sans se confondre.

2. LES SOUS-TYPES SONT CHERCHES DANS LE SEUL SOUS-LEXIQUE DE LEUR TYPE. Sans
   cela 'Boot Cut Jeans' serait une botte et 'Mini Backpack' une mini-robe.

3. LES TERMES AMBIGUS SONT ECARTES, PAS ARBITRES. 'long' n'est pas un
   sous-type de robe : dans ces titres il qualifie neuf fois sur dix la
   manche. 'band', 'cover', 'set' et 'piece' sont ecartes pour la meme raison.
   Un terme ecarte coute une information manquante ; un terme ambigu garde
   coute une information fausse, que plus rien ne signale ensuite.

Idempotent : relancer le script reecrit le fichier a l'identique.
"""
import io
import json
import os

RACINE = os.path.dirname(os.path.abspath(__file__))
CHEMIN = os.path.join(RACINE, "configs", "rules", "fashion_rules.json")


def etendre(base):
    """Ajoute le pluriel regulier de chaque terme d'un dictionnaire.

    Tous les termes sont ecrits au singulier ; le pluriel est derive ici. La
    premiere version sautait les mots finissant par 's', croyant les trouver
    deja au pluriel : 'dress', 'glass' et 'sunglass' n'avaient donc pas de
    pluriel et 'Dresses' comme 'Sunglasses' -- 5 488 et 3 998 occurrences dans
    l'echantillon -- n'etaient jamais reconnus.
    """
    out = {}
    for terme, libelle in base.items():
        out[terme] = libelle
        if terme.endswith(("s", "x", "z", "ch", "sh")):
            pluriel = terme + "es"
        elif terme.endswith("y") and len(terme) > 3 and terme[-2] not in "aeiou":
            pluriel = terme[:-1] + "ies"
        else:
            pluriel = terme + "s"
        out.setdefault(pluriel, libelle)
    return out


# --- 1. types de produit -----------------------------------------------------
# La cle est le terme cherche dans le titre, la valeur le libelle emis.
# Un terme multi-mots l'emporte toujours sur un terme court qu'il contient :
# 'dress shoes' est une chaussure, pas une robe.
TYPES = etendre({
    # hauts
    "t-shirt": "T-Shirt", "tshirt": "T-Shirt", "tee shirt": "T-Shirt",
    "tee": "T-Shirt", "polo shirt": "Shirt", "shirt": "Shirt",
    "blouse": "Blouse", "tunic": "Tunic", "tank top": "Tank Top",
    "camisole": "Tank Top", "crop top": "Top", "tube top": "Top",
    "top": "Top", "sweater": "Sweater", "pullover": "Sweater",
    "cardigan": "Cardigan", "hoodie": "Hoodie", "sweatshirt": "Sweatshirt",
    "jacket": "Jacket", "blazer": "Jacket", "coat": "Coat",
    "vest": "Vest", "waistcoat": "Vest", "poncho": "Poncho",
    "kimono": "Kimono", "suit": "Suit",
    # bas
    "pant": "Pants", "trouser": "Pants", "legging": "Leggings",
    "jean": "Jeans", "denim pant": "Jeans", "short": "Shorts",
    "skirt": "Skirt", "jumpsuit": "Jumpsuit", "romper": "Romper",
    "overall": "Overalls", "jogger": "Pants", "sweatpant": "Pants",
    # robes
    "dress": "Dress", "sundress": "Dress", "gown": "Dress",
    # dessous, nuit, bain
    "bra": "Bra", "bralette": "Bra", "panty": "Underwear",
    "underwear": "Underwear", "brief": "Underwear", "boxer": "Underwear",
    "lingerie": "Lingerie", "shapewear": "Shapewear",
    "sock": "Socks", "tight": "Tights", "stocking": "Tights",
    "pantyhose": "Tights", "pajama": "Sleepwear", "nightgown": "Sleepwear",
    "sleepwear": "Sleepwear", "robe": "Robe",
    "swimsuit": "Swimwear", "bikini": "Swimwear", "swimwear": "Swimwear",
    "swim trunk": "Swimwear", "one piece swimsuit": "Swimwear",
    # chaussures : type grossier commun, le detail passe en sous-type
    "shoe": "Shoes", "dress shoe": "Shoes", "boot": "Shoes",
    "bootie": "Shoes", "sneaker": "Shoes", "trainer": "Shoes",
    "sandal": "Shoes", "flip flop": "Shoes", "slipper": "Shoes",
    "loafer": "Shoes", "oxford": "Shoes", "moccasin": "Shoes",
    "espadrille": "Shoes", "high heel": "Shoes", "clog": "Shoes",
    # maroquinerie
    "handbag": "Bag", "shoulder bag": "Bag", "crossbody bag": "Bag",
    "tote bag": "Bag", "bag": "Bag", "purse": "Bag", "clutch": "Bag",
    "backpack": "Backpack", "wallet": "Wallet", "belt": "Belt",
    # accessoires
    "hat": "Hat", "beanie": "Hat", "cap": "Cap", "scarf": "Scarf",
    "shawl": "Scarf", "glove": "Gloves", "mitten": "Gloves",
    "sunglass": "Sunglasses", "shades": "Sunglasses",
    "eyeglass": "Glasses", "glass": "Glasses",
    "reading glass": "Glasses", "safety glass": "Glasses",
    "blue light glass": "Glasses",
    "apron": "Apron", "bodysuit": "Bodysuit", "jumper": "Sweater",
    "cape": "Cape", "necktie": "Tie",
    "tie": "Tie", "bow tie": "Tie",
    "bolo tie": "Tie", "face mask": "Mask", "mask": "Mask",
    "costume": "Costume", "keychain": "Keychain", "headband": "Hair Accessory",
    "hair clip": "Hair Accessory", "scrunchie": "Hair Accessory",
    # bijoux et montres : type grossier, detail en sous-type
    "jewelry": "Jewelry", "necklace": "Jewelry", "bracelet": "Jewelry",
    "earring": "Jewelry", "ring": "Jewelry", "pendant": "Jewelry",
    "anklet": "Jewelry", "brooch": "Jewelry", "cufflink": "Jewelry",
    "charm": "Jewelry", "watch": "Watch", "watch band": "Watch Band",
    "watch strap": "Watch Band",
})

# --- 2. sous-types, par type -------------------------------------------------
# Cherches UNIQUEMENT dans le sous-lexique du type detecte.
SOUS_TYPES = {
    "Shoes": etendre({
        "boot": "Boot", "bootie": "Ankle Boot", "ankle boot": "Ankle Boot",
        "knee high boot": "Knee-High Boot", "combat boot": "Combat Boot",
        "rain boot": "Rain Boot", "snow boot": "Snow Boot",
        "sneaker": "Sneaker", "trainer": "Sneaker", "running shoe": "Sneaker",
        "sandal": "Sandal", "flip flop": "Flip-Flop", "slide": "Sandal",
        "slipper": "Slipper", "loafer": "Loafer", "oxford": "Oxford",
        "moccasin": "Moccasin", "espadrille": "Espadrille", "clog": "Clog",
        "mule": "Mule", "high heel": "Heel", "stiletto": "Heel",
        "pump": "Pump", "wedge": "Wedge", "ballet flat": "Flat",
        "flat": "Flat", "platform": "Platform",
    }),
    "Jewelry": etendre({
        "necklace": "Necklace", "chain necklace": "Necklace",
        "bracelet": "Bracelet", "bangle": "Bangle",
        "earring": "Earring", "stud earring": "Stud Earring",
        "hoop earring": "Hoop Earring", "dangle earring": "Drop Earring",
        "drop earring": "Drop Earring",
        "ring": "Ring", "engagement ring": "Engagement Ring",
        "wedding ring": "Wedding Ring", "wedding band": "Wedding Ring",
        "pendant": "Pendant", "anklet": "Anklet", "brooch": "Brooch",
        "cufflink": "Cufflink", "charm": "Charm", "jewelry set": "Jewelry Set",
    }),
    "Dress": etendre({
        "maxi": "Maxi Dress", "midi": "Midi Dress", "mini": "Mini Dress",
        "bodycon": "Bodycon Dress", "wedding": "Wedding Dress",
        "bridesmaid": "Bridesmaid Dress", "cocktail": "Cocktail Dress",
        "prom": "Prom Dress", "evening": "Evening Dress",
        "sundress": "Sundress", "shirt dress": "Shirt Dress",
        "sweater dress": "Sweater Dress", "wrap dress": "Wrap Dress",
        "a-line": "A-Line Dress", "shift dress": "Shift Dress",
        "sheath": "Sheath Dress", "swing dress": "Swing Dress",
        "floor length": "Maxi Dress",
    }),
    "Pants": etendre({
        "cargo": "Cargo Pants", "chino": "Chinos", "jogger": "Joggers",
        "sweatpant": "Sweatpants", "yoga pant": "Yoga Pants",
        "dress pant": "Dress Pants", "capri": "Capri Pants",
        "wide leg": "Wide-Leg Pants", "palazzo": "Palazzo Pants",
    }),
    "Jeans": etendre({
        "skinny": "Skinny Jeans", "bootcut": "Bootcut Jeans",
        "boot cut": "Bootcut Jeans", "straight leg": "Straight Jeans",
        "wide leg": "Wide-Leg Jeans", "mom jean": "Mom Jeans",
        "boyfriend": "Boyfriend Jeans", "flare": "Flare Jeans",
        "ripped": "Ripped Jeans", "high waist": "High-Waisted Jeans",
    }),
    "Bag": etendre({
        "tote": "Tote Bag", "crossbody": "Crossbody Bag",
        "shoulder bag": "Shoulder Bag", "clutch": "Clutch",
        "hobo": "Hobo Bag", "satchel": "Satchel", "bucket bag": "Bucket Bag",
        "messenger": "Messenger Bag", "evening bag": "Evening Bag",
    }),
    "Swimwear": etendre({
        "bikini": "Bikini", "one piece": "One-Piece Swimsuit",
        "tankini": "Tankini", "swim trunk": "Swim Trunks",
        "board short": "Board Shorts", "cover up": "Cover-Up",
        "swimdress": "Swimdress", "monokini": "Monokini",
    }),
    "Skirt": etendre({
        "maxi": "Maxi Skirt", "midi": "Midi Skirt", "mini": "Mini Skirt",
        "pencil": "Pencil Skirt", "pleated": "Pleated Skirt",
        "a-line": "A-Line Skirt", "wrap skirt": "Wrap Skirt",
    }),
    "Hat": etendre({
        "beanie": "Beanie", "bucket hat": "Bucket Hat",
        "fedora": "Fedora", "sun hat": "Sun Hat", "straw hat": "Straw Hat",
        "cowboy hat": "Cowboy Hat", "visor": "Visor",
    }),
    "Cap": etendre({
        "baseball cap": "Baseball Cap", "trucker": "Trucker Cap",
        "snapback": "Snapback", "dad hat": "Dad Cap",
    }),
    "Sweater": etendre({
        "turtleneck": "Turtleneck", "crewneck": "Crewneck",
        "v-neck": "V-Neck Sweater", "cable knit": "Cable-Knit Sweater",
        "pullover": "Pullover", "cashmere": "Cashmere Sweater",
    }),
    "Shirt": etendre({
        "polo": "Polo Shirt", "flannel": "Flannel Shirt",
        "oxford shirt": "Oxford Shirt", "denim shirt": "Denim Shirt",
        "henley": "Henley", "button down": "Button-Down Shirt",
        "button-down": "Button-Down Shirt", "dress shirt": "Dress Shirt",
    }),
    "Underwear": etendre({
        "thong": "Thong", "boxer": "Boxers", "brief": "Briefs",
        "bikini brief": "Bikini Briefs", "boyshort": "Boyshorts",
    }),
    "Bra": etendre({
        "sports bra": "Sports Bra", "push up": "Push-Up Bra",
        "bralette": "Bralette", "strapless": "Strapless Bra",
        "nursing bra": "Nursing Bra", "wireless": "Wireless Bra",
    }),
}

# --- 3. matieres -------------------------------------------------------------
# 'silver' et 'gold' seuls ne sont PAS des matieres : dans ces titres ils
# designent le plus souvent la couleur. Seules les formes qualifiees le sont
# ('sterling silver', '14k gold', 'gold plated'), et elles passent avant la
# couleur parce que le lexique essaie les termes les plus longs d'abord.
MATIERES = {
    "cotton": "Cotton", "organic cotton": "Cotton", "jersey": "Jersey",
    "wool": "Wool", "merino wool": "Merino Wool", "cashmere": "Cashmere",
    "silk": "Silk", "satin": "Satin", "chiffon": "Chiffon",
    "linen": "Linen", "denim": "Denim", "corduroy": "Corduroy",
    "velvet": "Velvet", "lace": "Lace", "mesh": "Mesh", "tulle": "Tulle",
    "fleece": "Fleece", "flannel": "Flannel", "knit": "Knit",
    "polyester": "Polyester", "nylon": "Nylon", "spandex": "Spandex",
    "elastane": "Spandex", "rayon": "Rayon", "viscose": "Viscose",
    "modal": "Modal", "bamboo": "Bamboo", "acrylic": "Acrylic",
    "leather": "Leather", "genuine leather": "Genuine Leather",
    "faux leather": "Faux Leather", "pu leather": "Faux Leather",
    "suede": "Suede", "faux fur": "Faux Fur", "fur": "Fur",
    "down": "Down", "canvas": "Canvas", "rubber": "Rubber",
    "silicone": "Silicone", "resin": "Resin",
    "sterling silver": "Sterling Silver", "925 silver": "Sterling Silver",
    "silver plated": "Silver Plated", "gold plated": "Gold Plated",
    "gold filled": "Gold Filled", "rose gold plated": "Gold Plated",
    "10k gold": "10K Gold", "14k gold": "14K Gold", "18k gold": "18K Gold",
    "24k gold": "24K Gold", "14k plated": "14K Gold Plated",
    "18k plated": "18K Gold Plated", "solid gold": "Solid Gold",
    "stainless steel": "Stainless Steel", "titanium": "Titanium",
    "platinum": "Platinum", "tungsten": "Tungsten", "brass": "Brass",
    "copper": "Copper", "alloy": "Alloy", "zinc alloy": "Alloy",
    "cubic zirconia": "Cubic Zirconia", "crystal": "Crystal",
    "rhinestone": "Rhinestone", "pearl": "Pearl", "diamond": "Diamond",
    "jade": "Jade", "turquoise": "Turquoise", "opal": "Opal",
}

# --- 4. couleurs -------------------------------------------------------------
# Les formes composees passent avant les simples : 'navy blue' est une seule
# couleur, 'rose gold' aussi -- sans quoi elles donneraient deux triplets.
COULEURS = {
    "black": "Black", "white": "White", "off white": "Off-White",
    "ivory": "Ivory", "cream": "Cream", "beige": "Beige", "nude": "Nude",
    "grey": "Grey", "gray": "Grey", "charcoal": "Charcoal",
    "silver": "Silver", "gold": "Gold", "rose gold": "Rose Gold",
    "bronze": "Bronze", "copper": "Copper",
    "red": "Red", "burgundy": "Burgundy", "wine": "Burgundy",
    "maroon": "Maroon", "crimson": "Red", "coral": "Coral",
    "pink": "Pink", "hot pink": "Pink", "blush": "Blush", "fuchsia": "Fuchsia",
    "magenta": "Magenta", "rose": "Rose",
    "orange": "Orange", "peach": "Peach", "apricot": "Peach",
    "yellow": "Yellow", "mustard": "Mustard", "khaki": "Khaki",
    "green": "Green", "olive": "Olive", "mint": "Mint", "sage": "Sage",
    "emerald": "Green", "lime": "Green", "teal": "Teal",
    "blue": "Blue", "navy": "Navy", "navy blue": "Navy",
    "royal blue": "Blue", "sky blue": "Light Blue", "light blue": "Light Blue",
    "dark blue": "Dark Blue", "turquoise": "Turquoise", "aqua": "Aqua",
    "purple": "Purple", "violet": "Purple", "lavender": "Lavender",
    "lilac": "Lilac", "plum": "Plum",
    "brown": "Brown", "tan": "Tan", "camel": "Camel", "chocolate": "Brown",
    "coffee": "Brown", "taupe": "Taupe",
    "multicolor": "Multicolour", "multicolour": "Multicolour",
    "rainbow": "Multicolour", "clear": "Clear", "transparent": "Clear",
}


# --- 5. population visee -----------------------------------------------------
# Ce lexique-la n'est PAS propre a la mode : il est ecrit dans common_rules et
# s'applique a toutes les categories, parce que la population visee est une des
# rares proprietes qui traverse tout le catalogue et qui, normalisee de la meme
# facon partout, relie un jouet a un vetement.
#
# Vocabulaire DECOMPOSE. L'ancienne table produisait 'Baby Girls', 'Unisex
# Adult', 'Teen Boys' : autant d'entites qui ne rejoignaient ni 'Baby' ni
# 'Girls'. Les termes composes se resolvent maintenant d'eux-memes, puisque
# 'Baby Girls' contient 'baby' et 'girls' et donne donc deux triplets.
#
# 'men' ne s'allume pas dans 'women' : les bornes du lexique exigent qu'aucune
# lettre ne precede le terme.
POPULATION = {
    "women": "Women", "woman": "Women", "women's": "Women",
    "womens": "Women", "female": "Women", "ladies": "Women", "lady": "Women",
    "her": "Women",
    # 'junior' / 'juniors' ecartes : aux Etats-Unis le rayon Juniors designe
    # une coupe pour jeunes femmes, ailleurs un age. Deux sens incompatibles
    # pour un meme mot, donc aucun triplet.
    "men": "Men", "man": "Men", "men's": "Men", "mens": "Men",
    "male": "Men", "gentlemen": "Men", "him": "Men",
    "girl": "Girls", "girls": "Girls", "girls'": "Girls",
    "boy": "Boys", "boys": "Boys", "boys'": "Boys",
    "unisex": "Unisex", "gender neutral": "Unisex", "for all": "Unisex",
    "adult": "Adult", "adults": "Adult", "grown up": "Adult",
    "kid": "Kids", "kids": "Kids", "child": "Kids", "children": "Kids",
    "children's": "Kids", "childrens": "Kids", "youth": "Kids",
    "teen": "Teen", "teens": "Teen", "teenager": "Teen",
    "teenagers": "Teen", "tween": "Teen",
    "baby": "Baby", "babies": "Baby", "infant": "Baby", "infants": "Baby",
    "newborn": "Baby", "newborns": "Baby",
    "toddler": "Toddler", "toddlers": "Toddler",
    "senior": "Seniors", "seniors": "Seniors", "elderly": "Seniors",
    # 'dog' et 'cat' seuls sont ecartes : dans un titre de mode ils designent
    # neuf fois sur dix un motif imprime ('Cat Print T-Shirt'), pas le
    # destinataire du produit.
    "pet": "Pets", "pets": "Pets",
    "for dogs": "Pets", "for cats": "Pets", "dog costume": "Pets",
}


def fusionner_population():
    """Ajoute POPULATION a common_rules.json sans toucher au reste."""
    chemin = os.path.join(RACINE, "configs", "rules", "common_rules.json")
    with io.open(chemin, encoding="utf-8") as fh:
        commun = json.load(fh)
    commun["population_map"] = POPULATION
    with io.open(chemin, "w", encoding="utf-8") as fh:
        json.dump(commun, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    print("  common_rules.json : population_map, %d termes -> %d libelles"
          % (len(POPULATION), len(set(POPULATION.values()))))


def main():
    regles = {
        "_comment": ("Lexiques d'extraction des titres (mode / habillement). "
                     "Termes en minuscules ; l'appariement ignore la casse et "
                     "les separateurs internes, si bien que 't-shirt', "
                     "'t shirt' et 'tshirt' sont le meme terme. Genere par "
                     "tools_add_rules_fashion.py."),
        "product_type_map": TYPES,
        "product_subtype_map": SOUS_TYPES,
        "material_map": MATIERES,
        "color_map": COULEURS,
    }
    os.makedirs(os.path.dirname(CHEMIN), exist_ok=True)
    with io.open(CHEMIN, "w", encoding="utf-8") as fh:
        json.dump(regles, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    print("ecrit : %s" % CHEMIN)
    print("  %d termes de type -> %d libelles"
          % (len(TYPES), len(set(TYPES.values()))))
    print("  %d types ont des sous-types, %d termes au total"
          % (len(SOUS_TYPES), sum(len(v) for v in SOUS_TYPES.values())))
    print("  %d termes de matiere, %d de couleur" % (len(MATIERES), len(COULEURS)))
    fusionner_population()


if __name__ == "__main__":
    main()
