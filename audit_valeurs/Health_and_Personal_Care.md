# Health and Personal Care — vocabulaire des relations

35 relations, 249214 triplets, 6287 valeurs distinctes au total. **12 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasMainCategory` | 60 264 | 1 | 9 | 0% | 0.00 | F6 separateurs 1 |
| `hasBrand` | 28 411 | 4 327 | 5831 | 0% | 0.15 | F1 ouverte, F6 separateurs 53 |
| `hasTargetAudience` | 19 852 | 12 | 5 | 0% | 0.00 | — |
| `hasPackSize` | 19 149 | 5 | 2 | 0% | 0.00 | — |
| `hasMaterial` | 15 497 | 462 | 702 | 51% | 0.03 | F1 ouverte, F3 hapax 51% |
| `hasVolumeCategory` | 13 296 | 15 | 4 | 0% | 0.00 | — |
| `hasItemForm` | 12 830 | 304 | 258 | 45% | 0.02 | F1 ouverte, F6 separateurs 11 |
| `hasDosageForm` | 11 844 | 115 | 134 | 0% | 0.01 | F1 ouverte, F6 separateurs 12 |
| `hasPriceRange` | 10 535 | 6 | 1 | 0% | 0.00 | — |
| `hasSpecialFeature` | 10 310 | 387 | 287 | 1% | 0.04 | F1 ouverte |
| `hasAgeRange` | 7 857 | 8 | 5 | 0% | 0.00 | — |
| `hasWeightCategory` | 6 540 | 15 | 3 | 0% | 0.00 | — |
| `hasStyle` | 5 233 | 113 | 158 | 0% | 0.02 | F1 ouverte |
| `hasColor` | 3 929 | 20 | 98 | 0% | 0.01 | — |
| `hasScent` | 3 831 | 166 | 475 | 0% | 0.04 | F1 ouverte, F6 separateurs 12 |
| `hasPowerSource` | 3 088 | 8 | 15 | 0% | 0.00 | — |
| `hasSkinType` | 2 557 | 59 | 108 | 46% | 0.02 | — |
| `hasUse` | 2 433 | 69 | 87 | 0% | 0.03 | F1 ouverte |
| `hasPackaging` | 2 430 | 23 | 29 | 0% | 0.01 | F6 separateurs 3 |
| `hasFlavor` | 2 141 | 58 | 135 | 0% | 0.03 | — |
| `hasCapacityCategory` | 1 890 | 10 | 5 | 0% | 0.01 | — |
| `hasCareInstruction` | 999 | 6 | 7 | 0% | 0.01 | — |
| `hasIncludedComponent` | 791 | 11 | 25 | 0% | 0.01 | — |
| `hasSpecialty` | 709 | 11 | 16 | 0% | 0.02 | — |
| `hasClosureType` | 704 | 12 | 13 | 0% | 0.02 | F6 separateurs 1 |
| `hasReusability` | 580 | 6 | 3 | 17% | 0.01 | — |
| `hasCountryOfOrigin` | 554 | 10 | 5 | 0% | 0.02 | F6 separateurs 1 |
| `hasSupplementType` | 320 | 10 | 15 | 0% | 0.03 | — |
| `hasAvailabilityStatus` | 175 | 1 | 0 | 0% | 0.01 | — |
| `hasFinish` | 169 | 12 | 10 | 0% | 0.07 | — |
| `hasMountingType` | 120 | 9 | 7 | 0% | 0.07 | — |
| `hasLoadCategory` | 103 | 11 | 2 | 9% | 0.11 | — |
| `hasBatteryRequirement` | 58 | 1 | 0 | 0% | 0.02 | — |
| `hasBladeLengthCategory` | 8 | 3 | 2 | 67% | 0.38 | — |
| `hasBatteryInclusion` | 7 | 1 | 0 | 0% | 0.14 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasDosageForm` ↔ `hasItemForm` | 96 | `Aerosol`, `Back Strap`, `Bag`, `Balm`, `Band`, `Bar` |
| `hasFlavor` ↔ `hasScent` | 58 | `Almond`, `Aloe Vera`, `Apple`, `Banana`, `Beef`, `Berry` |
| `hasSpecialFeature` ↔ `hasUse` | 54 | `Adult Diapers`, `Anti-Inflammatory`, `Antioxidant`, `Aromatherapy`, `Bathroom`, `Beard` |
| `hasMaterial` ↔ `hasSpecialFeature` | 29 | `Antioxidant`, `BPA Free`, `Biodegradable`, `Breathable`, `Compact`, `Concentrated` |
| `hasItemForm` ↔ `hasMaterial` | 17 | `Clay`, `Elastic`, `Foam`, `Foil`, `Gauze`, `Gel` |
| `hasItemForm` ↔ `hasPackaging` | 15 | `Bag`, `Bottle`, `Box`, `Bulk`, `Can`, `Canister` |
| `hasDosageForm` ↔ `hasMaterial` | 12 | `Clay`, `Elastic`, `Foam`, `Gauze`, `Gel`, `Liquid` |
| `hasSpecialFeature` ↔ `hasStyle` | 11 | `Adjustable`, `Car`, `Comb`, `Compact`, `Disposable`, `Ergonomic` |
| `hasMaterial` ↔ `hasSpecialty` | 9 | `Certified Organic`, `Gluten Free`, `Kosher`, `Natural`, `Organic`, `Plant Based` |
| `hasMaterial` ↔ `hasScent` | 8 | `Cedar`, `Fragrance Free`, `Linen`, `Natural`, `Scented`, `Unscented` |
| `hasItemForm` ↔ `hasStyle` | 7 | `Elastic`, `Gauze`, `Glove`, `Pad`, `Solid`, `Traditional` |
| `hasMaterial` ↔ `hasStyle` | 6 | `Compact`, `Disposable`, `Elastic`, `Gauze`, `Lightweight`, `Transparent` |
| `hasDosageForm` ↔ `hasStyle` | 6 | `Elastic`, `Gauze`, `Glove`, `Pad`, `Solid`, `Wrap` |
| `hasItemForm` ↔ `hasSpecialFeature` | 4 | `Resealable`, `Shaver`, `Softening`, `Trash Bag` |
| `hasReusability` ↔ `hasSpecialFeature` | 4 | `Rechargeable`, `Recycled`, `Resealable`, `Reusable` |
| `hasItemForm` ↔ `hasScent` | 4 | `Creamy`, `Gummy`, `Salt`, `Tea` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasMaterial` ↔ `hasReusability` | 3 | `Recycled`, `Resealable`, `Reusable` |
| `hasSkinType` ↔ `hasSpecialFeature` | 3 | `Adjustable`, `Dryness`, `Thin` |
| `hasScent` ↔ `hasSpecialFeature` | 3 | `Clean`, `Natural`, `Scented` |
| `hasColor` ↔ `hasMaterial` | 3 | `Gold`, `Natural`, `Silver` |
| `hasColor` ↔ `hasScent` | 3 | `Green`, `Natural`, `Orange` |
| `hasSkinType` ↔ `hasStyle` | 3 | `Adjustable`, `Flat`, `Straight` |
| `hasDosageForm` ↔ `hasPackaging` | 3 | `Bag`, `Bottle`, `Box` |
| `hasDosageForm` ↔ `hasScent` | 3 | `Creamy`, `Gummy`, `Salt` |

## Le vocabulaire, relation par relation

### `hasMainCategory` — 1 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Health & Personal Care` ×60264

*F6 separateurs* — exemples :

- `Health & Personal Care`

### `hasBrand` — 4 327 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 53**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Eyekepper` ×655 · `HAARBB LLC` ×408 · `Pure Support` ×142 · `Swanson` ×115 · `uxcell` ×102 · `Andaz Press` ×102 · `HAARBB` ×88 · `Glade` ×76 · `Tottenzo` ×76 · `GNC` ×72

Liste complète : `listes/Health_and_Personal_Care.txt`.

*F6 separateurs* — exemples :

- `Procter & Gamble`
- `Bath & Body Works`
- `Boericke & Tafel`
- `Nest & Nook`
- `HOME & HOOPLA`
- `Johnson & Johnson`
- `Majestic Drug Co., Inc`
- `Health & Beauty Natural Oils`

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Women` ×6385 · `Men` ×5188 · `Adult` ×2081 · `Kids` ×1732 · `Unisex` ×1584 · `Baby` ×989 · `Pets` ×669 · `Girls` ×574 · `Boys` ×242 · `Seniors` ×196 · `Toddler` ×140 · `Teen` ×72

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×9586 · `Bulk (13+)` ×4306 · `2-3 Pack` ×2470 · `4-6 Pack` ×1523 · `7-12 Pack` ×1264

### `hasMaterial` — 462 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 51%**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Rubber` ×1855 · `Metal` ×1750 · `Plastic` ×1293 · `Paper` ×772 · `Natural` ×727 · `Ceramic` ×648 · `Polyester` ×616 · `Cotton` ×567 · `Organic` ×452 · `Vegan` ×353

Liste complète : `listes/Health_and_Personal_Care.txt`.

*F3 hapax* — exemples :

- `Travel Size`
- `Xiuyan Jade`
- `Coal`
- `Non Comedogenic`
- `Biodegradable Formula`
- `聚丙烯`
- `Egg Free`
- `Triclosan Free`

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×2358 · `S06-Small Plus` ×2112 · `S07-Small Medium` ×1918 · `S05-Small` ×1683 · `S09-Medium Plus` ×1206 · `S10-Medium Large` ×827 · `S04-Very Small` ×671 · `S03-Mini` ×566 · `S11-Large` ×547 · `S02-Tiny` ×490 · `S01-Micro` ×376 · `S12-Large Plus` ×206 · `S15-Massive` ×162 · `S13-Very Large` ×109 · `S14-Extra Large` ×65

### `hasItemForm` — 304 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 11**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Capsule` ×1723 · `Powder` ×1618 · `Liquid` ×1323 · `Spray` ×785 · `Tablet` ×611 · `Gel` ×595 · `Oil` ×439 · `Bag` ×384 · `Cream` ×381 · `Foam` ×274

Liste complète : `listes/Health_and_Personal_Care.txt`.

*F6 separateurs* — exemples :

- `Liquid, Found in Image`
- `Box, Shred`
- `Teabags, Granules`
- `Teabags, Bagged`
- `Capsules, Solids, Powder`
- `Blister, Box`
- `Powders, Creams`
- `Pouches & Spray`

### `hasDosageForm` — 115 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 12**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Capsule` ×1972 · `Powder` ×1587 · `Liquid` ×1270 · `Spray` ×719 · `Tablet` ×558 · `Gel` ×524 · `Bag` ×375 · `Cream` ×331 · `Oil` ×314 · `Foam` ×252

Liste complète : `listes/Health_and_Personal_Care.txt`.

*F6 separateurs* — exemples :

- `Gauze, Pads`
- `Filer, Shaver`
- `Capsules, Powder`
- `Bag, Box`
- `Scrubber, Filer`
- `Liquid, Oil`
- `Roller, Filer`
- `Spray, Wax`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×4273 · `25-50` ×2517 · `0-10` ×2163 · `50-100` ×1033 · `100-250` ×394 · `250+` ×155

### `hasSpecialFeature` — 387 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Portable` ×441 · `Brushing Timer` ×349 · `Noise Protection` ×270 · `Reusable` ×238 · `Waterproof` ×237 · `Lightweight` ×236 · `Energy Management` ×210 · `Immune Support` ×195 · `Rechargeable` ×193 · `Trimming` ×178

Liste complète : `listes/Health_and_Personal_Care.txt`.

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×6568 · `School Age` ×827 · `Infant` ×239 · `Toddler` ×88 · `Newborn` ×51 · `Preschool` ×43 · `Teen` ×30 · `Preteen` ×11

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W05-Light` ×1106 · `W04-Very Light` ×895 · `W06-Light Plus` ×875 · `W07-Light Medium` ×747 · `W03-Ultra Light` ×538 · `W01-Micro` ×497 · `W09-Medium Plus` ×365 · `W08-Medium` ×356 · `W02-Feather` ×258 · `W11-Heavy` ×256 · `W10-Medium Heavy` ×242 · `W13-Very Heavy` ×129 · `W12-Heavy Plus` ×110 · `W15-Extreme` ×88 · `W14-Ultra Heavy` ×78

### `hasStyle` — 113 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Modern` ×810 · `Birthday` ×305 · `Solid` ×292 · `Vibrator` ×282 · `Adhesive` ×247 · `Wedding` ×235 · `Christmas` ×219 · `Classic` ×206 · `Puff` ×181 · `Rectangular` ×165

Liste complète : `listes/Health_and_Personal_Care.txt`.

### `hasColor` — 20 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Black` ×681 · `White` ×622 · `Blue` ×492 · `Pink` ×356 · `Green` ×247 · `Red` ×221 · `Brown` ×185 · `Gold` ×168 · `Silver` ×165 · `Grey` ×161 · `Purple` ×146 · `Clear` ×137 · `Multicolor` ×135 · `Orange` ×81 · `Yellow` ×78 · `Stainless Steel` ×19 · `Natural` ×18 · `Flesh` ×6 · `As Shown` ×6 · `Wood Color` ×5

### `hasScent` — 166 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 12**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Unflavored` ×791 · `Unscented` ×434 · `Mint` ×177 · `Vanilla` ×149 · `Lemon` ×136 · `Chocolate` ×134 · `Lavender` ×127 · `Orange` ×105 · `Fresh` ×104 · `Citrus` ×93

Liste complète : `listes/Health_and_Personal_Care.txt`.

*F6 separateurs* — exemples :

- `Lavender, Rose`
- `Vanilla, Chocolate`
- `Lavender, Rose, Orange`
- `Apple, Cinnamon`
- `Chocolate, Cocoa`
- `Peanut Butter, Chocolate`
- `Lavender, Vanilla, Rose`
- `Cookies & Cream`

### `hasPowerSource` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Battery Powered` ×1445 · `Corded Electric` ×1385 · `Manual` ×182 · `Air_powered` ×34 · `Oil` ×15 · `Solar Powered` ×12 · `Charcoal` ×8 · `AC/DC` ×7

### `hasSkinType` — 59 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `All` ×1039 · `Dry` ×273 · `Sensitive` ×194 · `Curly` ×188 · `Acne Prone` ×152 · `Straight` ×119 · `Wavy` ×90 · `Thick` ×76 · `All Skin` ×68 · `Oily` ×48 · `Frizzy` ×40 · `Normal` ×38 · `Thin` ×29 · `All Skin Types` ×25 · `Combination` ×25 · `Fine` ×23 · `Acne Prone Skin` ×20 · `Coarse` ×19 · `Damaged` ×15 · `Color Treated` ×14 · `Curls` ×6 · `Frizz` ×4 · `Chemically-treated-hair` ×4 · `Wave` ×3 · `Mature` ×3 · `Wet` ×3 · `Curl` ×2 · `Dryness` ×2 · `Dry Skin` ×2 · `For All Hair Types】` ×2 · `Thin and Medium Hair` ×2 · `Sensitive Skin` ×2 · `Frizz-free` ×1 · `Hair` ×1 · `Natural Curls` ×1 · `Color` ×1 · `Damaged Hair】` ×1 · `Straighten` ×1 · `Curls】want` ×1 · `Color-treated Hair` ×1 · `Adjustable` ×1 · `Any` ×1 · `Coarse Hair` ×1 · `Suitable for All Skin Types and Color Tones` ×1 · `Dandruff` ×1 · `Flat` ×1 · `For` ×1 · `For All` ×1 · `For All Hair Types.hair` ×1 · `Fine to Medium Hair` ×1 · `Textured` ×1 · `Volumized` ×1 · `Rough` ×1 · `Human Hair` ×1 · `Types` ×1 · `Chemically Treated` ×1 · `Simple` ×1 · `Frizzy Hair` ×1 · `All Type` ×1

### `hasUse` — 69 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Back` ×287 · `Noise Protection` ×270 · `Trimming` ×218 · `Clipping` ×154 · `Feet` ×132 · `Grooming` ×113 · `Boost Energy` ×86 · `Immune Support` ×77 · `Professional` ×66 · `Neck` ×64

Liste complète : `listes/Health_and_Personal_Care.txt`.

### `hasPackaging` — 23 valeurs distinctes

**Drapeaux : F6 separateurs 3**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Bottle` ×1415 · `Box` ×184 · `Bag` ×180 · `Canister` ×113 · `Tube` ×86 · `Packet` ×76 · `Jar` ×66 · `Pouch` ×52 · `Can` ×36 · `Pack` ×31 · `Tub` ×24 · `Standard Packaging` ×23 · `Bag,Box` ×23 · `Flip Top Bottle` ×20 · `Bulk` ×20 · `Dropper Top Bottle` ×20 · `Stick Pack` ×13 · `Bag, Bottle` ×12 · `Canister, Bottle` ×9 · `Existing Frustration Free` ×9 · `Bottle,Pack` ×7 · `Pill Box` ×6 · `Jar, Bottle` ×5

*F6 separateurs* — exemples :

- `Bag, Bottle`
- `Canister, Bottle`
- `Jar, Bottle`

### `hasFlavor` — 58 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Unflavored` ×793 · `Mint` ×169 · `Chocolate` ×142 · `Vanilla` ×109 · `Orange` ×63 · `Lemon` ×61 · `Strawberry` ×55 · `Apple` ×52 · `Peppermint` ×48 · `Coconut` ×36 · `Cherry` ×36 · `Berry` ×35 · `Watermelon` ×31 · `Cinnamon` ×31 · `Raspberry` ×30 · `Original` ×30 · `Natural` ×24 · `Mango` ×22 · `Fruit` ×20 · `Herbal` ×20 · `Ginger` ×19 · `Grape` ×19 · `Coffee` ×18 · `Dark Chocolate` ×17 · `Citrus` ×16 · `Peanut Butter` ×15 · `Blueberry` ×14 · `Spearmint` ×14 · `Green Tea` ×13 · `Chicken` ×12 · `Fruit Punch` ×11 · `Honey` ×9 · `Almond` ×8 · `Green Apple` ×8 · `Peach` ×8 · `Peach Mango` ×7 · `French Vanilla` ×7 · `Chocolate Chip` ×7 · `Pineapple` ×7 · `Mixed Berry` ×6 · `Banana` ×6 · `Blue Raspberry` ×6 · `Beef` ×6 · `Cranberry` ×6 · `Mocha` ×6 · `Milk Chocolate` ×6 · `Sour` ×6 · `Pink Lemonade` ×6 · `Caramel` ×6 · `Matcha` ×5 · `Elderberry` ×5 · `Variety Pack` ×5 · `Tangerine` ×5 · `Aloe Vera` ×5 · `Pumpkin` ×5 · `Peanut` ×5 · `Wild Berry Canister` ×5 · `Pomegranate` ×5

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP01-Tiny` ×669 · `CAP03-Small` ×349 · `CAP02-Very Small` ×314 · `CAP05-Medium` ×141 · `CAP04-Medium Small` ×115 · `CAP10-Massive` ×107 · `CAP08-Very Large` ×99 · `CAP07-Large` ×44 · `CAP09-Extra Large` ×34 · `CAP06-Medium Large` ×18

### `hasCareInstruction` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash` ×393 · `Hand Wash Only` ×347 · `Wash with Warm Water` ×151 · `Machine Wash` ×78 · `Wipe with Dry Cloth` ×20 · `Wipe with Damp Cloth` ×10

### `hasIncludedComponent` — 11 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Charger` ×221 · `Battery` ×145 · `Cleaning Brush` ×103 · `Attachment` ×99 · `Cuff` ×49 · `Protective Cap` ×44 · `Teeth Whitening Gel` ×30 · `Scissors` ×28 · `Clipper` ×27 · `Glue` ×23 · `Whitening Strip` ×22

### `hasSpecialty` — 11 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Gluten Free` ×220 · `Vegan` ×177 · `Vegetarian` ×86 · `Keto` ×46 · `Plant Based` ×38 · `Organic` ×37 · `Kosher` ×35 · `Paleo` ×35 · `Certified Organic` ×14 · `Natural` ×12 · `Sugar Free` ×9

### `hasClosureType` — 12 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Buckle` ×205 · `Ear Loop` ×187 · `Zipper` ×86 · `Pull On` ×69 · `Hook and Loop` ×45 · `Drawstring` ×37 · `Button` ×23 · `Hook` ×16 · `Snap` ×12 · `Elastic` ×9 · `Loop, Hook` ×9 · `Magnetic` ×6

*F6 separateurs* — exemples :

- `Loop, Hook`

### `hasReusability` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Reusable` ×331 · `Single Use` ×176 · `Rechargeable` ×39 · `Resuable` ×30 · `Resealable` ×3 · `Recycled` ×1

### `hasCountryOfOrigin` — 10 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `USA` ×278 · `China` ×192 · `India` ×17 · `France` ×14 · `Thailand` ×11 · `Canada` ×10 · `Korea, Republic Of` ×10 · `United Kingdom` ×9 · `Taiwan` ×8 · `Germany` ×5

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasSupplementType` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Multivitamins` ×73 · `Magnesium` ×59 · `Vitamin C` ×51 · `Vitamin-d` ×32 · `Vitamin-b` ×28 · `Iron` ×24 · `Calcium` ×21 · `Zinc` ×17 · `Vitamin A` ×8 · `Vitamin E` ×7

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×175

### `hasFinish` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Polished` ×49 · `Glossy` ×26 · `Matte` ×21 · `Brushed` ×13 · `Painted` ×11 · `Shimmery` ×10 · `Powder Coated` ×9 · `Natural` ×7 · `Wood` ×6 · `Stainless Steel` ×6 · `Cream` ×6 · `Creme` ×5

### `hasMountingType` — 9 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Wall Mount` ×55 · `Tabletop` ×17 · `Adhesive` ×12 · `Door Mount` ×8 · `Hanging` ×7 · `Freestanding` ×6 · `Tabletop Mount` ×5 · `Eyelash Glue` ×5 · `Deck Mount` ×5

### `hasLoadCategory` — 11 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC10-Very Heavy` ×35 · `LC09-Heavy Plus` ×35 · `LC08-Heavy` ×8 · `LC11-Ultra Heavy` ×7 · `LC07-Medium Heavy` ×5 · `LC01-Ultra Light` ×3 · `LC04-Light Medium` ×3 · `LC06-Medium Plus` ×2 · `LC12-Industrial` ×2 · `LC03-Light` ×2 · `LC05-Medium` ×1

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×58

### `hasBladeLengthCategory` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL08-Extra Long` ×6 · `BL06-Long` ×1 · `BL07-Very Long` ×1

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×7

