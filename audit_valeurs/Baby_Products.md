# Baby Products — vocabulaire des relations

31 relations, 2415188 triplets, 24134 valeurs distinctes au total. **17 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 649 851 | 396 | 342 | 11% | 0.00 | F1 ouverte |
| `hasTargetAudience` | 238 426 | 12 | 17 | 0% | 0.00 | — |
| `hasMainCategory` | 199 808 | 33 | 16 | 12% | 0.00 | F6 separateurs 11 |
| `hasBrand` | 174 611 | 11 755 | 14454 | 0% | 0.07 | F1 ouverte, F6 separateurs 209 |
| `hasWeightCategory` | 171 918 | 15 | 16 | 0% | 0.00 | — |
| `hasMaterial` | 145 920 | 2 150 | 2148 | 61% | 0.01 | F1 ouverte, F3 hapax 61%, F9 artefacts 2 |
| `hasPackSize` | 95 955 | 5 | 5 | 0% | 0.00 | — |
| `hasVolumeCategory` | 92 165 | 15 | 10 | 0% | 0.00 | — |
| `hasColor` | 89 916 | 912 | 437 | 0% | 0.01 | F1 ouverte |
| `hasStyle` | 85 006 | 969 | 566 | 0% | 0.01 | F1 ouverte |
| `hasAgeRange` | 61 894 | 8 | 14 | 0% | 0.00 | — |
| `hasPriceRange` | 60 253 | 6 | 3 | 0% | 0.00 | — |
| `hasSpecialFeature` | 55 908 | 214 | 692 | 0% | 0.00 | F1 ouverte, F6 separateurs 17 |
| `hasCareInstruction` | 47 895 | 82 | 50 | 2% | 0.00 | F1 ouverte, F6 separateurs 17 |
| `hasSafetyFeature` | 47 068 | 299 | — | 0% | 0.01 | F1 ouverte, F5 longues 7, F6 separateurs 57 |
| `hasSize` | 33 935 | 6 750 | 7079 | 70% | 0.20 | F1 ouverte, F3 hapax 70%, F6 separateurs 168 |
| `hasRoomType` | 26 605 | 37 | 56 | 3% | 0.00 | F6 separateurs 6 |
| `hasItemForm` | 20 127 | 66 | 331 | 0% | 0.00 | F1 ouverte |
| `hasCountryOfOrigin` | 20 100 | 42 | 32 | 0% | 0.00 | F6 separateurs 1 |
| `hasMountingType` | 19 126 | 66 | 87 | 0% | 0.00 | F1 ouverte |
| `hasLoadCategory` | 18 821 | 12 | 40 | 0% | 0.00 | — |
| `hasReusability` | 13 141 | 11 | 18 | 55% | 0.00 | — |
| `hasIncludedComponent` | 12 374 | 95 | 99 | 0% | 0.01 | F1 ouverte |
| `hasFinish` | 10 083 | 100 | 77 | 0% | 0.01 | F1 ouverte |
| `hasCapacityCategory` | 8 025 | 10 | 12 | 0% | 0.00 | — |
| `hasClosureType` | 7 385 | 40 | 42 | 0% | 0.01 | F6 separateurs 2 |
| `hasPowerSource` | 4 725 | 25 | 18 | 0% | 0.01 | — |
| `hasBatteryRequirement` | 2 670 | 1 | 2 | 0% | 0.00 | — |
| `hasAvailabilityStatus` | 1 083 | 1 | 1 | 0% | 0.00 | — |
| `hasBatteryInclusion` | 359 | 1 | 1 | 0% | 0.00 | — |
| `hasBladeLengthCategory` | 35 | 6 | 5 | 0% | 0.17 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasColor` ↔ `hasStyle` | 248 | `4oz`, `9 Oz`, `Adventure`, `Airplane`, `Airplanes`, `Alligator` |
| `hasSafetyFeature` ↔ `hasSpecialFeature` | 167 | `100% BPA Free`, `2-way Switching`, `Adjustable`, `Adjustable Easy Install`, `Adjustable Height`, `Ages 3+` |
| `hasSafetyFeature` ↔ `hasStyle` | 37 | `Adjustable`, `Automatic`, `Comfortable`, `Compact`, `Convertible`, `Disposable` |
| `hasColor` ↔ `hasFinish` | 33 | `Bianca`, `Birch`, `Black`, `Blue`, `Brass`, `Brown` |
| `hasSpecialFeature` ↔ `hasStyle` | 30 | `Adjustable`, `Compact`, `Convertible`, `Disposable`, `Double Sided`, `Durability` |
| `hasFinish` ↔ `hasStyle` | 24 | `Adhesive`, `Antique`, `Beige`, `Black`, `Blue`, `Brown` |
| `hasCategory` ↔ `hasStyle` | 19 | `Baby`, `Baby Bedding`, `Backpacks`, `Convertible`, `Cups`, `Door` |
| `hasIncludedComponent` ↔ `hasStyle` | 18 | `Bag`, `Basket`, `Blanket`, `Bowl`, `Changing Pad Cover`, `Crib` |
| `hasClosureType` ↔ `hasStyle` | 8 | `Elastic`, `Foldable`, `Folding`, `Lid`, `Magnetic`, `Snap` |
| `hasMountingType` ↔ `hasStyle` | 8 | `Adhesive`, `Door`, `Foldable`, `Hanging`, `Hardware Mount`, `Portable` |
| `hasStyle` ↔ `hasTargetAudience` | 7 | `Baby`, `Boys`, `Girls`, `Kids`, `Teen`, `Toddler` |
| `hasCareInstruction` ↔ `hasSafetyFeature` | 6 | `Dishwasher Safe`, `Easy to Clean`, `Freezer Safe`, `Machine Washable`, `Microwave Safe`, `Washable` |
| `hasItemForm` ↔ `hasStyle` | 6 | `Bag`, `Box`, `Elastic`, `Solid`, `Wipes`, `Wrap` |
| `hasCareInstruction` ↔ `hasSpecialFeature` | 5 | `Dishwasher Safe`, `Freezer Safe`, `Machine Washable`, `Microwave Safe`, `Washable` |
| `hasCategory` ↔ `hasSafetyFeature` | 5 | `Aromatherapy`, `Convertible`, `Lightweight`, `Storage`, `Sun Protection` |
| `hasIncludedComponent` ↔ `hasItemForm` | 5 | `Bag`, `Bottle`, `Comforter`, `Quilt`, `Sheet` |
| `hasRoomType` ↔ `hasStyle` | 5 | `Baby`, `Garden`, `Indoor`, `Kitchen`, `Nursery` |
| `hasAgeRange` ↔ `hasStyle` | 4 | `Infant`, `Newborn`, `Teen`, `Toddler` |
| `hasCategory` ↔ `hasSpecialFeature` | 4 | `Convertible`, `Lightweight`, `Storage`, `Sun Protection` |
| `hasClosureType` ↔ `hasIncludedComponent` | 4 | `Cord`, `Hook`, `Lid`, `Screw` |
| `hasClosureType` ↔ `hasSafetyFeature` | 4 | `Foldable`, `Folding`, `Magnetic`, `Waterproof` |
| `hasClosureType` ↔ `hasSpecialFeature` | 4 | `Foldable`, `Folding`, `Magnetic`, `Waterproof` |
| `hasColor` ↔ `hasSafetyFeature` | 4 | `Glow in the Dark`, `Large`, `Light`, `Watercolor` |
| `hasColor` ↔ `hasTargetAudience` | 4 | `Baby`, `Boys`, `Girls`, `Unisex` |
| `hasIncludedComponent` ↔ `hasSafetyFeature` | 4 | `Handle`, `Manual`, `Remote Control`, `Straw` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasBrand` ↔ `hasStyle` | 38 | **1 416** | 6 260 | 2 889 | `Baby` 907/1830 · `Disney` 1551/143 · `Kids` 65/72 · `Unique` 38/169 |
| `hasColor` ↔ `hasMaterial` | 35 | **1 055** | 24 631 | 47 050 | `Natural` 483/618 · `Cherry` 172/407 · `Silver` 1004/105 · `Wood` 38/8171 |

## Le vocabulaire, relation par relation

### `hasCategory` — 396 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Nursery` ×73670 · `Feeding` ×30791 · `Bedding` ×30316 · `Accessories` ×27121 · `Décor` ×25896 · `Diapering` ×25377 · `Baby Care` ×21468 · `Blankets` ×18338 · `Swaddling` ×18338 · `Wall Décor` ×17671

Liste complète : `listes/Baby_Products.txt`.

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Baby` ×99486 · `Unisex` ×40154 · `Kids` ×36570 · `Toddler` ×17868 · `Girls` ×16065 · `Boys` ×12082 · `Women` ×6941 · `Adult` ×3582 · `Men` ×3415 · `Pets` ×1679 · `Teen` ×531 · `Seniors` ×53

### `hasMainCategory` — 33 valeurs distinctes

**Drapeaux : F6 separateurs 11**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Baby` ×120581 · `Amazon Home` ×35502 · `Health & Personal Care` ×9987 · `Tools & Home Improvement` ×8439 · `AMAZON FASHION` ×7600 · `All Beauty` ×5796 · `Toys & Games` ×2276 · `Grocery` ×2083 · `Automotive` ×1391 · `Sports & Outdoors` ×1266 · `Industrial & Scientific` ×1049 · `Arts, Crafts & Sewing` ×752 · `Camera & Photo` ×665 · `Office Products` ×607 · `Cell Phones & Accessories` ×411 · `All Electronics` ×397 · `Pet Supplies` ×369 · `Musical Instruments` ×139 · `Computers` ×136 · `Home Audio & Theater` ×126 · `Premium Beauty` ×113 · `Car Electronics` ×37 · `Handmade` ×25 · `Appliances` ×20 · `Digital Music` ×19 · `Portable Audio & Accessories` ×5 · `Software` ×5 · `Video Games` ×4 · `GPS & Navigation` ×4 · `Entertainment` ×1 · `Buy a Kindle` ×1 · `Collectible Coins` ×1 · `Gift Cards` ×1

*F6 separateurs* — exemples :

- `Health & Personal Care`
- `Arts, Crafts & Sewing`
- `Toys & Games`
- `Tools & Home Improvement`
- `Industrial & Scientific`
- `Sports & Outdoors`
- `Cell Phones & Accessories`
- `Camera & Photo`

### `hasBrand` — 11 755 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 209**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Sweet Jojo Designs` ×1706 · `Graco` ×1588 · `Disney` ×1551 · `Carter's` ×1480 · `Trend Lab` ×1151 · `Summer Infant` ×1151 · `Fisher-Price` ×1111 · `Munchkin` ×1072 · `aden + anais` ×1068 · `Safety 1st` ×1057

Liste complète : `listes/Baby_Products.txt`.

*F6 separateurs* — exemples :

- `TWIG & BALE`
- `Earth & Eden`
- `Ryan & Rose`
- `Mamas & Papas`
- `Lambs & Ivy`
- `MOM & BAB`
- `timi & leslie`
- `Nurture, Inc`

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W06-Light Plus` ×30327 · `W05-Light` ×29139 · `W07-Light Medium` ×19034 · `W04-Very Light` ×17520 · `W08-Medium` ×13036 · `W09-Medium Plus` ×9856 · `W03-Ultra Light` ×9107 · `W10-Medium Heavy` ×7998 · `W11-Heavy` ×6577 · `W02-Feather` ×5664 · `W01-Micro` ×5620 · `W15-Extreme` ×5315 · `W14-Ultra Heavy` ×4941 · `W13-Very Heavy` ×4391 · `W12-Heavy Plus` ×3393

### `hasMaterial` — 2 150 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 61%, F9 artefacts 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Cotton` ×28191 · `Polyester` ×16987 · `Plastic` ×14465 · `Rubber` ×9799 · `Wood` ×8171 · `Metal` ×7648 · `Vinyl` ×5068 · `Fabric` ×3894 · `BPA Free` ×3762 · `Nylon` ×3149

Liste complète : `listes/Baby_Products.txt`.

*F3 hapax* — exemples :

- `Soft Fluff`
- `80% Foam`
- `Jersey Cover`
- `Non-toxic Dye Print`
- `95% Lenzing Modal`
- `Fleece Backing`
- `100% Fabric`
- `Best Fabric`

*F9 artefacts* — exemples :

- `💘💘 Material: Vinyl`
- `🏆 No.1Toddler Plates`

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×69335 · `2-3 Pack` ×11597 · `4-6 Pack` ×6673 · `Bulk (13+)` ×5184 · `7-12 Pack` ×3166

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×15660 · `S11-Large` ×10482 · `S07-Small Medium` ×10077 · `S09-Medium Plus` ×9473 · `S10-Medium Large` ×7946 · `S06-Small Plus` ×6729 · `S15-Massive` ×6584 · `S12-Large Plus` ×5923 · `S05-Small` ×5105 · `S14-Extra Large` ×4503 · `S13-Very Large` ×3142 · `S04-Very Small` ×2038 · `S03-Mini` ×2000 · `S02-Tiny` ×1761 · `S01-Micro` ×742

### `hasColor` — 912 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Blue` ×12573 · `White` ×11851 · `Pink` ×9808 · `Grey` ×9278 · `Black` ×7363 · `Green` ×5355 · `Multicolor` ×4915 · `Brown` ×4245 · `Red` ×2630 · `Yellow` ×2011

Liste complète : `listes/Baby_Products.txt`.

### `hasStyle` — 969 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Modern` ×22669 · `Solid` ×5447 · `Classic` ×2765 · `Rectangular` ×2330 · `Cartoon` ×1921 · `Baby` ×1830 · `Animal` ×1816 · `Floral` ×1526 · `Animals` ×1127 · `Animal Print` ×1066

Liste complète : `listes/Baby_Products.txt`.

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Infant` ×30114 · `School Age` ×14216 · `Adult` ×7201 · `Toddler` ×5541 · `Newborn` ×3224 · `Preschool` ×1304 · `Teen` ×198 · `Preteen` ×96

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×27404 · `25-50` ×12932 · `0-10` ×11883 · `50-100` ×4459 · `100-250` ×2667 · `250+` ×908

### `hasSpecialFeature` — 214 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 17**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Waterproof` ×5873 · `Lightweight` ×5491 · `Portable` ×4039 · `Breathable` ×3182 · `Reusable` ×3170 · `Durable` ×2973 · `Adjustable` ×2706 · `Foldable` ×1688 · `Washable` ×1588 · `Removable` ×1212

Liste complète : `listes/Baby_Products.txt`.

*F6 separateurs* — exemples :

- `Quilted, Water Proof, Washable`
- `Volume Control, Musical`
- `Spill Proof, Leak Pro, Insulated`
- `Portable, Moisture Resistant, Hand`
- `Light Up, Musical`
- `Pad & Strap IncludedDrawers`
- `Volume Control, Light Up, Musical`
- `Pad & Strap IncludedOpen Shelving`

### `hasCareInstruction` — 82 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 17**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Machine Wash` ×27556 · `Hand Wash Only` ×8928 · `Dishwasher Safe` ×1787 · `Machine Washable` ×1268 · `Wipe with Damp Cloth` ×1233 · `Wipe with Dry Cloth` ×1031 · `Clean After Use` ×629 · `Hand Wash` ×629 · `Hand Washable` ×591 · `Wipe Clean` ×473

Liste complète : `listes/Baby_Products.txt`.

*F6 separateurs* — exemples :

- `Not Machine Washable, Not Microwave Safe`
- `SPOT CLEAN OR HAND WASH COLD & DRY FLAT`
- `Hand Wash, Machine Wash`
- `Soap and Hot Water, Dishwasher Safe`
- `Machine Wash & Dry`
- `Machine Wash, Tumble Dry on Low Heat`
- `Machine Wash, Line Dry`
- `Machine Wash Cold, Lay Flat to Dry`

### `hasSafetyFeature` — 299 valeurs distinctes

**Drapeaux : F1 ouverte, F5 longues 7, F6 separateurs 57**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Waterproof` ×4771 · `Lightweight` ×4579 · `Portable` ×3578 · `Reusable` ×3052 · `Breathable` ×2991 · `Durable` ×2773 · `Adjustable` ×2073 · `Washable` ×1476 · `Foldable` ×1443 · `Handle` ×1061

Liste complète : `listes/Baby_Products.txt`.

*F5 longues* — exemples :

- `Swaddling, Burp Cloth, Nursing Cover, Change Pad Cover, Lightweight Blanket, Receiving Blanket, Car Seat Cover, Stroller Covers, Crib SheetsSwaddling, Burp Clot`
- `Traditional Easter Basket with Customizable Name, Personalized Gift for Kids, Spouse or Friends, Basket Liner Custom Made Once an Order Is Placed, Reusable Bask`
- `Promotes a Healthier Hip Position, Quiet Velcro, Breathable Mesh, Escape-proof, Organic Cotton`
- `Quiet Velcro, Promotes a Healthier Hip Position, Breathable Mesh, Escape-proof, Organic Cotton`
- `Machine Washable, Adjustable Swaddle, Reduce Startle Reflex, Easy Use, Organic Cotton`
- `Attached Lovie, Easy-access Diagonal Zipper, Wearable Blanket, Internal Diaper Cover`
- `Removable Wall Decals, Water-resistant, Pre-cut Decals, Translucent, Repositionable`

*F6 separateurs* — exemples :

- `Quilted, Water Proof, Washable`
- `Promotes a Healthier Hip Position, Quiet Velcro, Breathable Mesh, Escape-proof, Organic Cotton`
- `Volume Control, Musical`
- `Wide Mouth, Lightweight, Straw`
- `Spill Proof, Leak Pro, Insulated`
- `Straw, Carrying Loop`
- `Portable, Bladeless, Foldable`
- `Spill Proof, Break Resi, Insulated`

### `hasSize` — 6 750 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 70%, F6 separateurs 168**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `One Size` ×2795 · `L` ×2560 · `crib` ×1964 · `S` ×1599 · `1 count (pack of 1)` ×1569 · `M` ×704 · `76.2 x 101.6 cm` ×540 · `full` ×447 · `toddler` ×443 · `119.4 x 119.4 cm` ×396

Liste complète : `listes/Baby_Products.txt`.

*F3 hapax* — exemples :

- `6 cube`
- `round 22"/ xl`
- `19.5oz powder tub`
- `106.7 x 91.4 cm`
- `47 x 27.9 x 2.5 cm`
- `3'4" x 5'6`
- `16wx12h`
- `12.2 x 12.2 x 9.1 cm`

*F6 separateurs* — exemples :

- `crib, full`
- `size 3, 144 count`
- `1, one size`
- `full, twin`
- `small, 5.8 oz`
- `small, large`
- `medium, large`
- `1, 1 pack - chevron grey`

### `hasRoomType` — 37 valeurs distinctes

**Drapeaux : F6 separateurs 6**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Bedroom` ×9004 · `Nursery` ×4386 · `Living Room` ×3196 · `Bathroom` ×2929 · `Kitchen` ×2037 · `Baby` ×945 · `Playroom` ×843 · `Office` ×748 · `Laundry Room` ×387 · `Kids Room` ×346 · `Classroom` ×332 · `Dorm Room` ×328 · `Nursery Room` ×292 · `Kid's Room` ×202 · `Laundry` ×195 · `Closet` ×83 · `Room` ×73 · `Hallyway` ×47 · `Study Room` ×38 · `Garden` ×38 · `Home Office` ×36 · `Hallway` ×22 · `Baby,Usb` ×17 · `Living Room, Bedroom` ×10 · `Grocery,Nursery,Wardrobe` ×9 · `Indoor & Outdoor` ×9 · `Car Window` ×7 · `Baby Room,Nursery,Room` ×7 · `Indoor` ×7 · `Kitchen, Dining Room` ×5 · `Bedroom,Usb` ×5 · `Babybjorn` ×5 · `Baby,Baby Room,Nursery` ×5 · `Bedroom, Living Room` ×4 · `Baby,Room` ×4 · `Bedroom, Nursery` ×3 · `Bedroom, Playroom` ×1

*F6 separateurs* — exemples :

- `Bedroom, Living Room`
- `Kitchen, Dining Room`
- `Living Room, Bedroom`
- `Indoor & Outdoor`
- `Bedroom, Playroom`
- `Bedroom, Nursery`

### `hasItemForm` — 66 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Swaddle` ×5129 · `Standard Packaging` ×3546 · `Sheet` ×2119 · `Receiving Blanket` ×1042 · `Throw Blanket` ×857 · `Cream` ×761 · `Liquid` ×720 · `Mat` ×651 · `Powder` ×634 · `Lotion` ×567

Liste complète : `listes/Baby_Products.txt`.

### `hasCountryOfOrigin` — 42 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `China` ×14050 · `USA` ×3844 · `India` ×545 · `Vietnam` ×259 · `Taiwan` ×151 · `Korea, Republic Of` ×118 · `Turkey` ×117 · `Canada` ×104 · `Italy` ×95 · `Pakistan` ×92 · `Mexico` ×76 · `France` ×55 · `Switzerland` ×49 · `Thailand` ×48 · `Hong Kong` ×40 · `United Kingdom` ×38 · `Hungary` ×38 · `Malaysia` ×33 · `Germany` ×30 · `Australia` ×29 · `Austria` ×27 · `Indonesia` ×25 · `Spain` ×24 · `Cambodia` ×22 · `Sweden` ×19 · `Denmark` ×17 · `Netherlands` ×17 · `Israel` ×17 · `Philippines` ×16 · `Japan` ×14 · `Egypt` ×14 · `Brazil` ×13 · `Bangladesh` ×9 · `Ireland` ×8 · `Chile` ×8 · `Poland` ×6 · `Lithuania` ×6 · `Portugal` ×6 · `Ukraine` ×6 · `New Zealand` ×5 · `Morocco` ×5 · `Nepal` ×5

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasMountingType` — 66 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Adhesive` ×4726 · `Wall Mount` ×3723 · `Floor Mount` ×1943 · `Latch` ×1214 · `Tabletop` ×1048 · `Crib Mount` ×845 · `Freestanding` ×804 · `Seat Belt` ×468 · `Peel` ×421 · `Stick` ×420

Liste complète : `listes/Baby_Products.txt`.

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC03-Light` ×6603 · `LC04-Light Medium` ×6062 · `LC05-Medium` ×1984 · `LC02-Very Light` ×1889 · `LC01-Ultra Light` ×587 · `LC06-Medium Plus` ×582 · `LC07-Medium Heavy` ×437 · `LC09-Heavy Plus` ×303 · `LC08-Heavy` ×180 · `LC10-Very Heavy` ×89 · `LC11-Ultra Heavy` ×55 · `LC12-Industrial` ×50

### `hasReusability` — 11 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×10171 · `Reusable` ×2623 · `Resuable` ×326 · `Rechargeable` ×13 · `Refillable` ×2 · `Movable` ×1 · `Reusable and Washable` ×1 · `Reutilizable` ×1 · `Self-adhesive` ×1 · `可重复使用` ×1 · `Yes` ×1

### `hasIncludedComponent` — 95 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Lid` ×1119 · `Fitted Sheet` ×894 · `Handle` ×820 · `Comforter` ×744 · `Quilt` ×660 · `Straw` ×599 · `Blanket` ×534 · `Crib Skirt` ×476 · `Battery` ×391 · `Pillow Cover` ×332

Liste complète : `listes/Baby_Products.txt`.

### `hasFinish` — 100 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Polished` ×1886 · `Powder Coated` ×1605 · `Painted` ×1495 · `Matte` ×1082 · `Glossy` ×546 · `White` ×477 · `Unfinished` ×283 · `Brushed` ×233 · `Black` ×185 · `Espresso` ×168

Liste complète : `listes/Baby_Products.txt`.

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP03-Small` ×2701 · `CAP10-Massive` ×2300 · `CAP02-Very Small` ×2201 · `CAP01-Tiny` ×357 · `CAP09-Extra Large` ×178 · `CAP04-Medium Small` ×91 · `CAP08-Very Large` ×74 · `CAP05-Medium` ×54 · `CAP07-Large` ×41 · `CAP06-Medium Large` ×28

### `hasClosureType` — 40 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Zipper` ×2295 · `Snap` ×793 · `Hook and Loop` ×728 · `Pull On` ×600 · `Envelope` ×490 · `Button` ×347 · `Drawstring` ×265 · `Open Top` ×259 · `Flip Top` ×245 · `Buckle` ×181 · `Tie` ×170 · `Loop, Hook` ×153 · `Rope` ×124 · `Foldable` ×121 · `Retractable` ×62 · `Clip` ×58 · `Folded` ×53 · `Elastic` ×47 · `Magnetic` ×47 · `Fold` ×40 · `Roll Up` ×39 · `Straps` ×35 · `Latch` ×31 · `Open` ×22 · `Waterproof` ×21 · `Hook` ×20 · `Flap` ×17 · `Folding` ×16 · `Ear Loop` ×16 · `No Closure` ×13 · `Ties` ×11 · `Lid` ×10 · `Hooks` ×9 · `Snap, Hook and Loop` ×8 · `Clip-on` ×8 · `Clasp` ×7 · `Hook and Eye` ×7 · `Cord` ×6 · `Screw` ×6 · `No Lid` ×5

*F6 separateurs* — exemples :

- `Snap, Hook and Loop`
- `Loop, Hook`

### `hasPowerSource` — 25 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Battery Powered` ×3258 · `Corded Electric` ×759 · `Rechargeable` ×113 · `Rechargable Batteries` ×97 · `Manual` ×73 · `Air Powered` ×56 · `Plug-in_electric` ×54 · `Electric Cord` ×44 · `Rechargeable_batteries` ×43 · `Adaptor` ×29 · `Lithium-ion` ×27 · `Solar Powered` ×23 · `Baby Powered` ×22 · `Usb Cable` ×20 · `Aa Batteries` ×20 · `Rechargable Battery` ×13 · `Power Adapter` ×13 · `USB` ×11 · `No Battery Used` ×10 · `Powersource` ×10 · `Aaa Batteries` ×8 · `Handheld` ×6 · `Aaa` ×6 · `Electricity Cord` ×5 · `Wind Powered` ×5

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×2670

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×1083

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×359

### `hasBladeLengthCategory` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL01-Micro` ×10 · `BL04-Medium Short` ×6 · `BL02-Very Short` ×6 · `BL08-Extra Long` ×5 · `BL05-Medium` ×4 · `BL03-Short` ×4

