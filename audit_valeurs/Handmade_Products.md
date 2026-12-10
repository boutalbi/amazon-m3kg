# Handmade Products — vocabulaire des relations

19 relations, 1112360 triplets, 6420 valeurs distinctes au total. **5 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 608 169 | 389 | 343 | 6% | 0.00 | F1 ouverte |
| `hasMainCategory` | 164 791 | 10 | 15 | 20% | 0.00 | F6 separateurs 2 |
| `hasTargetAudience` | 117 547 | 12 | 12 | 0% | 0.00 | — |
| `hasBrand` | 113 037 | 5 926 | 11630 | 0% | 0.05 | F1 ouverte, F6 separateurs 196 |
| `hasPriceRange` | 97 640 | 6 | 4 | 0% | 0.00 | — |
| `hasWeightCategory` | 5 368 | 15 | 3 | 0% | 0.00 | — |
| `hasAgeRange` | 4 940 | 8 | 4 | 0% | 0.00 | — |
| `hasCountryOfOrigin` | 313 | 4 | 5 | 0% | 0.01 | — |
| `hasVolumeCategory` | 234 | 14 | 0 | 7% | 0.06 | — |
| `hasStyle` | 85 | 3 | 20 | 0% | 0.04 | F6 separateurs 1 |
| `hasPackSize` | 83 | 4 | 0 | 25% | 0.05 | — |
| `hasSize` | 79 | 8 | 342 | 62% | 0.10 | — |
| `hasMaterial` | 50 | 12 | 40 | 42% | 0.24 | — |
| `hasColor` | 9 | 1 | 5 | 0% | 0.11 | — |
| `hasMountingType` | 7 | 1 | 2 | 0% | 0.14 | — |
| `hasItemForm` | 4 | 4 | 5 | 100% | 1.00 | F6 separateurs 1 |
| `hasReusability` | 2 | 1 | 0 | 0% | 0.50 | — |
| `hasCapacityCategory` | 1 | 1 | 0 | 100% | 1.00 | — |
| `hasAvailabilityStatus` | 1 | 1 | 0 | 100% | 1.00 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasCategory` ↔ `hasTargetAudience` | 6 | `Baby`, `Boys`, `Girls`, `Kids`, `Men`, `Women` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasCategory` ↔ `hasMainCategory` | 1 | `Pet Supplies` |
| `hasCategory` ↔ `hasMaterial` | 1 | `Paper` |

## Le vocabulaire, relation par relation

### `hasCategory` — 389 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Home` ×65223 · `Kitchen` ×65223 · `Jewelry` ×49952 · `Home Décor` ×25435 · `Artwork` ×24825 · `Prints` ×18311 · `Accessories` ×17789 · `Necklaces` ×16115 · `Clothing` ×15730 · `Shoes` ×15610

Liste complète : `listes/Handmade_Products.txt`.

### `hasMainCategory` — 10 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Handmade` ×164753 · `Amazon Home` ×11 · `AMAZON FASHION` ×9 · `Office Products` ×6 · `Health & Personal Care` ×3 · `Pet Supplies` ×3 · `All Beauty` ×2 · `All Electronics` ×2 · `Arts, Crafts & Sewing` ×1 · `Amazon Devices` ×1

*F6 separateurs* — exemples :

- `Arts, Crafts & Sewing`
- `Health & Personal Care`

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Women` ×43940 · `Unisex` ×22329 · `Adult` ×20925 · `Men` ×8286 · `Girls` ×7633 · `Baby` ×4738 · `Kids` ×4356 · `Boys` ×2483 · `Pets` ×1526 · `Teen` ×876 · `Toddler` ×358 · `Seniors` ×97

### `hasBrand` — 5 926 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 196**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `YELLOWBIRD ART & DESIGN` ×1944 · `Paper Blast` ×1619 · `Lone Star Art` ×1033 · `AMERICAN LUXURY GIFTS` ×933 · `Digibuddha` ×734 · `Buzz Unplugged` ×645 · `Vintbo` ×482 · `STARS BY NATURE` ×470 · `CustomVinylDecor` ×456 · `yinahawaii` ×444

Liste complète : `listes/Handmade_Products.txt`.

*F6 separateurs* — exemples :

- `Fairmont & Grove`
- `Bug & Bear Design`
- `Sankalp Leather & Creation`
- `YELLOWBIRD ART & DESIGN`
- `Bitty & Boho`
- `MOM & THREE DAUGHTERS`
- `S & H Treasures`
- `Handmade in KS, USA by Conquest of Happiness ®`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×49641 · `25-50` ×22668 · `0-10` ×12819 · `50-100` ×8291 · `100-250` ×3371 · `250+` ×850

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W05-Light` ×1068 · `W04-Very Light` ×761 · `W15-Extreme` ×578 · `W06-Light Plus` ×512 · `W03-Ultra Light` ×397 · `W01-Micro` ×363 · `W07-Light Medium` ×342 · `W02-Feather` ×310 · `W13-Very Heavy` ×230 · `W11-Heavy` ×205 · `W12-Heavy Plus` ×184 · `W09-Medium Plus` ×171 · `W10-Medium Heavy` ×151 · `W08-Medium` ×79 · `W14-Ultra Heavy` ×17

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Preschool` ×963 · `School Age` ×840 · `Preteen` ×626 · `Adult` ×621 · `Teen` ×601 · `Toddler` ×488 · `Newborn` ×451 · `Infant` ×350

### `hasCountryOfOrigin` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `USA` ×236 · `India` ×60 · `Vietnam` ×12 · `Israel` ×5

### `hasVolumeCategory` — 14 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S03-Mini` ×72 · `S02-Tiny` ×25 · `S14-Extra Large` ×24 · `S08-Medium` ×20 · `S01-Micro` ×18 · `S04-Very Small` ×13 · `S06-Small Plus` ×12 · `S07-Small Medium` ×12 · `S05-Small` ×10 · `S15-Massive` ×10 · `S10-Medium Large` ×8 · `S11-Large` ×5 · `S09-Medium Plus` ×4 · `S12-Large Plus` ×1

### `hasStyle` — 3 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Rectangular` ×73 · `Retro` ×7 · `Words & Quotes` ×5

*F6 separateurs* — exemples :

- `Words & Quotes`

### `hasPackSize` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `4-6 Pack` ×49 · `Single` ×30 · `2-3 Pack` ×3 · `7-12 Pack` ×1

### `hasSize` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `20.3 x 25.4 cm` ×61 · `27.9 x 35.6 cm` ×10 · `key size s - pvc` ×3 · `7.6 x 5.1 cm` ×1 · `19.1 cm` ×1 · `10.8 x 14 cm` ×1 · `40.6 x 61 cm` ×1 · `8 x 10 cm` ×1

### `hasMaterial` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Paper` ×19 · `Metal` ×8 · `Wood` ×5 · `Vinyl` ×5 · `Biodegradable Warning` ×3 · `Silver` ×3 · `Plastic` ×2 · `Nylon` ×1 · `Glossy` ×1 · `Natural` ×1 · `Glass` ×1 · `Leather` ×1

### `hasColor` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `White` ×9

### `hasMountingType` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Wall Mount` ×7

### `hasItemForm` — 4 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Elastic` ×1 · `Balm` ×1 · `Lotion, Stick, Balm` ×1 · `Print` ×1

*F6 separateurs* — exemples :

- `Lotion, Stick, Balm`

### `hasReusability` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×2

### `hasCapacityCategory` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP01-Tiny` ×1

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×1

