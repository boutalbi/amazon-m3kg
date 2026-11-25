# Beauty and Personal Care — vocabulaire des relations

30 relations, 9883105 triplets, 65406 valeurs distinctes au total. **15 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 3 793 249 | 452 | 855 | 16% | 0.00 | F1 ouverte |
| `hasMainCategory` | 925 854 | 36 | 34 | 8% | 0.00 | F6 separateurs 13 |
| `hasBrand` | 912 847 | 45 093 | 29090 | 0% | 0.05 | F1 ouverte, F6 separateurs 645, F9 artefacts 4 |
| `hasItemForm` | 420 024 | 2 179 | 1477 | 60% | 0.01 | F1 ouverte, F3 hapax 60%, F6 separateurs 91, F8 casse 1 |
| `hasSkinType` | 417 412 | 3 765 | 754 | 64% | 0.01 | F1 ouverte, F3 hapax 64%, F6 separateurs 51, F9 artefacts 2 |
| `hasMaterial` | 412 327 | 4 363 | 3605 | 60% | 0.01 | F1 ouverte, F3 hapax 60%, F9 artefacts 2 |
| `hasPriceRange` | 380 579 | 6 | 8 | 0% | 0.00 | — |
| `hasTargetAudience` | 380 142 | 12 | 22 | 0% | 0.00 | — |
| `hasVolumeCategory` | 365 285 | 15 | 22 | 0% | 0.00 | — |
| `hasSpecialFeature` | 312 695 | 2 329 | 1581 | 2% | 0.01 | F1 ouverte, F9 artefacts 2 |
| `hasPackSize` | 284 715 | 5 | 9 | 0% | 0.00 | — |
| `hasColor` | 262 937 | 1 790 | 748 | 0% | 0.01 | F1 ouverte, F7 numeriques 148 |
| `hasAgeRange` | 200 150 | 8 | 25 | 0% | 0.00 | — |
| `hasStyle` | 155 424 | 881 | 766 | 1% | 0.01 | F1 ouverte, F7 numeriques 47 |
| `hasWeightCategory` | 145 125 | 15 | 14 | 0% | 0.00 | — |
| `hasScent` | 135 401 | 3 956 | 1178 | 0% | 0.03 | F1 ouverte, F6 separateurs 707, F9 artefacts 1 |
| `hasCapacityCategory` | 103 033 | 10 | 42 | 0% | 0.00 | — |
| `hasFinish` | 100 018 | 122 | 252 | 1% | 0.00 | F1 ouverte |
| `hasCountryOfOrigin` | 62 338 | 75 | 57 | 0% | 0.00 | F1 ouverte, F6 separateurs 1 |
| `hasMountingType` | 33 021 | 81 | 115 | 2% | 0.00 | F1 ouverte, F6 separateurs 1 |
| `hasPowerSource` | 22 500 | 40 | 41 | 5% | 0.00 | — |
| `hasIncludedComponent` | 17 192 | 97 | 117 | 1% | 0.01 | F1 ouverte |
| `hasReusability` | 15 045 | 9 | 19 | 33% | 0.00 | F6 separateurs 2 |
| `hasAvailabilityStatus` | 10 349 | 1 | 2 | 0% | 0.00 | — |
| `hasCareInstruction` | 9 237 | 15 | 22 | 0% | 0.00 | — |
| `hasClosureType` | 3 779 | 29 | 30 | 0% | 0.01 | — |
| `hasLoadCategory` | 1 658 | 12 | 8 | 0% | 0.01 | — |
| `hasBatteryRequirement` | 432 | 1 | 1 | 0% | 0.00 | — |
| `hasBladeLengthCategory` | 230 | 8 | 14 | 12% | 0.03 | — |
| `hasBatteryInclusion` | 107 | 1 | 1 | 0% | 0.01 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasFinish` ↔ `hasStyle` | 22 | `Acrylic`, `Adhesive`, `Antique`, `Black`, `Classic`, `Clear` |
| `hasCategory` ↔ `hasStyle` | 14 | `Beauty`, `Bun`, `Compact`, `Essential Oils`, `Hand`, `Laser` |
| `hasIncludedComponent` ↔ `hasStyle` | 8 | `Bag`, `Bottle`, `Box`, `Gel`, `Glitter`, `Handle` |
| `hasMountingType` ↔ `hasStyle` | 8 | `Adhesive`, `Compact`, `Handheld`, `Hanging`, `Magnetic`, `Portable` |
| `hasClosureType` ↔ `hasStyle` | 5 | `Adjustable`, `Claw`, `Elastic`, `Magnetic`, `Zipper` |
| `hasStyle` ↔ `hasTargetAudience` | 5 | `Adult`, `Baby`, `Kids`, `Teen`, `Unisex` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasCategory` ↔ `hasIncludedComponent` | 3 | `Blades`, `Nail Art`, `Tweezers` |
| `hasFinish` ↔ `hasIncludedComponent` | 3 | `Gel`, `Glitter`, `Mirror` |
| `hasPowerSource` ↔ `hasStyle` | 3 | `Hand`, `Handheld`, `Rechargeable` |
| `hasAgeRange` ↔ `hasStyle` | 2 | `Adult`, `Teen` |
| `hasCategory` ↔ `hasMountingType` | 2 | `Compact`, `Tweezers` |
| `hasClosureType` ↔ `hasMountingType` | 2 | `Clip`, `Magnetic` |
| `hasIncludedComponent` ↔ `hasMountingType` | 2 | `Eyelash Glue`, `Tweezers` |
| `hasReusability` ↔ `hasStyle` | 2 | `Rechargeable`, `Reusable` |
| `hasCategory` ↔ `hasFinish` | 1 | `Powder` |
| `hasCategory` ↔ `hasMainCategory` | 1 | `Appliances` |
| `hasCategory` ↔ `hasPowerSource` | 1 | `Hand` |
| `hasFinish` ↔ `hasMainCategory` | 1 | `Handmade` |
| `hasFinish` ↔ `hasMountingType` | 1 | `Adhesive` |
| `hasIncludedComponent` ↔ `hasPowerSource` | 1 | `Manual` |
| `hasMainCategory` ↔ `hasStyle` | 1 | `Baby` |
| `hasMainCategory` ↔ `hasTargetAudience` | 1 | `Baby` |
| `hasMountingType` ↔ `hasPowerSource` | 1 | `Handheld` |
| `hasMountingType` ↔ `hasReusability` | 1 | `Attribute Not Applicable for Product` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasFinish` ↔ `hasMaterial` | 42 | **14 460** | 43 402 | 160 595 | `Natural` 11805/33213 · `Velvet` 1406/963 · `Pearl` 671/1528 · `Metal` 179/39866 |
| `hasCategory` ↔ `hasSpecialFeature` | 43 | **11 118** | 1 870 717 | 11 777 | `Conditioner` 42179/2190 · `Makeup` 120652/1221 · `Beard` 5858/1178 · `Compact` 2885/1171 |
| `hasMaterial` ↔ `hasSpecialFeature` | 224 | **9 534** | 182 656 | 136 595 | `Hypoallergenic` 1711/2888 · `Cruelty Free` 11278/992 · `Organic` 6989/749 · `Reusable` 708/1482 |
| `hasMaterial` ↔ `hasScent` | 134 | **8 936** | 80 661 | 54 334 | `Natural` 33213/4414 · `Fragrance Free` 2615/2255 · `Unscented` 920/15591 · `Wood` 7508/376 |
| `hasSpecialFeature` ↔ `hasStyle` | 133 | **8 312** | 43 777 | 66 258 | `Durable` 1815/3023 · `Professional` 1183/2709 · `Compact` 1171/907 · `Travel` 624/739 |
| `hasItemForm` ↔ `hasMaterial` | 102 | **7 702** | 294 336 | 240 404 | `Gel` 41658/3011 · `Foam` 4188/1236 · `Loofah` 1545/1204 · `Elastic` 4171/1056 |
| `hasFinish` ↔ `hasItemForm` | 35 | **7 237** | 84 836 | 157 701 | `Cream` 5405/64456 · `Creme` 1446/741 · `Oil` 468/24052 · `Glossy` 17835/150 |
| `hasColor` ↔ `hasScent` | 220 | **6 708** | 186 677 | 60 656 | `Natural` 2300/4414 · `Orange` 3891/1653 · `Amber` 656/199 · `Wood` 128/376 |
| `hasCategory` ↔ `hasItemForm` | 32 | **6 157** | 529 400 | 24 126 | `Powder` 4723/22673 · `Conditioner` 42179/372 · `Creams` 25472/189 · `Shampoo` 42298/172 |
| `hasSkinType` ↔ `hasStyle` | 91 | **5 545** | 125 036 | 27 341 | `Straight` 30498/2399 · `Curly` 35767/1211 · `Wavy` 30071/677 · `Flat` 155/1935 |
| `hasColor` ↔ `hasMaterial` | 109 | **4 916** | 181 906 | 171 468 | `Natural` 2300/33213 · `Silver` 11297/1065 · `Gold` 13258/353 · `Wood` 128/7508 |
| `hasFinish` ↔ `hasScent` | 25 | **4 875** | 29 833 | 5 350 | `Natural` 11805/4414 · `Cream` 5405/78 · `Classic` 65/72 · `Gold` 89/46 |
| `hasColor` ↔ `hasFinish` | 49 | **4 328** | 133 126 | 73 717 | `Natural` 2300/11805 · `Stainless Steel` 784/379 · `Metallic` 140/3968 · `Translucent` 126/595 |
| `hasFinish` ↔ `hasSpecialFeature` | 31 | **3 796** | 69 288 | 9 312 | `Matte` 17983/1609 · `Glitter` 1906/493 · `Radiant` 1098/409 · `Shine` 338/3310 |
| `hasItemForm` ↔ `hasStyle` | 75 | **3 768** | 130 601 | 27 688 | `Solid` 1551/5151 · `Pad` 1061/539 · `Glove` 507/299 · `Comb` 294/284 |
| `hasColor` ↔ `hasStyle` | 203 | **3 480** | 200 709 | 56 195 | `Colorful` 1266/341 · `Straight` 167/2399 · `Leopard` 135/182 · `Butterfly` 84/977 |
| `hasSkinType` ↔ `hasSpecialFeature` | 171 | **2 970** | 387 781 | 37 915 | `All Hair Types` 357/211 · `Dry Hair` 398/187 · `Long` 260/157 · `Natural` 138/256 |
| `hasColor` ↔ `hasSkinType` | 124 | **2 896** | 113 473 | 283 390 | `Medium` 458/628 · `Light` 439/554 · `Body Wave` 231/338 · `Straight` 167/30498 |
| `hasScent` ↔ `hasStyle` | 96 | **2 794** | 25 606 | 16 280 | `Floral` 3463/1535 · `Tropical` 100/87 · `Natural` 4414/80 · `Classic` 72/5537 |
| `hasBrand` ↔ `hasCountryOfOrigin` | 9 | **2 770** | 2 797 | 52 422 | `USA` 2393/21671 · `China` 193/27192 · `Thailand` 154/127 · `France` 20/2204 |
| `hasScent` ↔ `hasSpecialFeature` | 163 | **2 464** | 70 155 | 68 350 | `Scented` 391/1436 · `Unscented` 15591/364 · `Natural` 4414/256 · `Hydrating` 152/14189 |
| `hasBrand` ↔ `hasStyle` | 74 | **1 746** | 7 284 | 26 329 | `Unique` 157/1110 · `Star` 138/436 · `Edge` 125/131 · `Diamond` 109/356 |
| `hasBrand` ↔ `hasScent` | 144 | **1 729** | 15 406 | 22 870 | `Fresh` 480/8063 · `Rose` 93/3381 · `Olive` 72/196 · `Sunflower` 60/60 |
| `hasBrand` ↔ `hasColor` | 126 | **1 672** | 13 068 | 71 191 | `Green` 175/9111 · `Clear` 165/9087 · `Crystal` 153/87 · `Satin` 143/85 |
| `hasMaterial` ↔ `hasStyle` | 81 | **1 626** | 167 770 | 29 958 | `Reusable` 708/234 · `Rhinestone` 1212/234 · `Disposable` 477/95 · `Silver` 1065/84 |
| `hasBrand` ↔ `hasSpecialFeature` | 76 | **1 598** | 7 905 | 6 902 | `New` 437/293 · `Pure` 738/230 · `Organic` 132/749 · `Hair` 381/75 |
| `hasReusability` ↔ `hasSpecialFeature` | 4 | **1 547** | 15 033 | 3 688 | `Reusable` 4749/1482 · `Rechargeable` 54/2191 · `Resealable` 6/10 · `Single Use` 10224/5 |
| `hasColor` ↔ `hasSpecialFeature` | 103 | **1 490** | 152 741 | 12 537 | `Natural` 2300/256 · `Matte` 91/1609 · `Color` 95/84 · `Glitter` 82/493 |
| `hasMaterial` ↔ `hasSkinType` | 101 | **1 452** | 155 625 | 298 238 | `Synthetic` 26113/379 · `Human Hair` 36606/255 · `Natural` 33213/138 · `Gel` 3011/56 |
| `hasItemForm` ↔ `hasSpecialFeature` | 93 | **1 306** | 164 094 | 68 209 | `Conditioner` 372/2190 · `Shaver` 226/127 · `Shampoo` 172/123 · `Oil` 24052/52 |
| `hasItemForm` ↔ `hasMountingType` | 8 | **1 101** | 11 639 | 5 628 | `Clip` 1280/558 · `Stick` 10156/345 · `Tape` 159/452 · `Round` 22/17 |

## Le vocabulaire, relation par relation

### `hasCategory` — 452 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Hair Care` ×312267 · `Accessories` ×243657 · `Skin Care` ×199463 · `Tools` ×133699 · `Hand` ×129430 · `Foot` ×129415 · `Nail Care` ×129415 · `Makeup` ×120652 · `Face` ×116358 · `Hair Extensions` ×100919

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

### `hasMainCategory` — 36 valeurs distinctes

**Drapeaux : F6 separateurs 13**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `All Beauty` ×737482 · `Health & Personal Care` ×71794 · `Premium Beauty` ×34896 · `Amazon Home` ×32137 · `Tools & Home Improvement` ×14385 · `AMAZON FASHION` ×13055 · `Industrial & Scientific` ×4900 · `Sports & Outdoors` ×2424 · `Grocery` ×2181 · `Toys & Games` ×2066 · `Arts, Crafts & Sewing` ×2049 · `Office Products` ×1695 · `Cell Phones & Accessories` ×1221 · `All Electronics` ×1002 · `Baby` ×855 · `Pet Supplies` ×763 · `Computers` ×629 · `Musical Instruments` ×599 · `Automotive` ×374 · `Movies & TV` ×322 · `Home Audio & Theater` ×207 · `Books` ×183 · `Digital Music` ×182 · `Handmade` ×148 · `Camera & Photo` ×141 · `Appliances` ×91 · `Buy a Kindle` ×19 · `Car Electronics` ×16 · `Video Games` ×14 · `Portable Audio & Accessories` ×10 · `Software` ×5 · `Collectible Coins` ×4 · `GPS & Navigation` ×2 · `Amazon Devices` ×1 · `Entertainment` ×1 · `Collectibles & Fine Art` ×1

*F6 separateurs* — exemples :

- `Health & Personal Care`
- `Industrial & Scientific`
- `Cell Phones & Accessories`
- `Sports & Outdoors`
- `Tools & Home Improvement`
- `Toys & Games`
- `Movies & TV`
- `Arts, Crafts & Sewing`

### `hasBrand` — 45 093 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 645, F9 artefacts 4**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Bath & Body Works` ×4386 · `L’Oréal Paris` ×3669 · `Beauty` ×3542 · `REVLON` ×3397 · `Clinique` ×2814 · `AVON` ×2765 · `KISS` ×2638 · `Sally Hansen` ×2554 · `MAC` ×2404 · `USA` ×2393

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

*F6 separateurs* — exemples :

- `RAPSI, FRANCOFONTE BARONESSA CALI, SICILY, ITALY`
- `Johnson & Johnson`
- `Truefitt & Hill`
- `Abercrombie & Fitch`
- `Bath & Body Works`
- `Procter & Gamble`
- `Cutting Edge International, LLC`
- `Mainspring America, Inc. DBA Direct Cosmetics`

*F9 artefacts* — exemples :

- `Afazfa_💗Beauty`
- `SPI STYLES www.spistyles.com`
- `❤JPJ(TM)❤️_Hot sale`
- `www.naturalskinshop.com`

### `hasItemForm` — 2 179 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 60%, F6 separateurs 91, F8 casse 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Cream` ×64456 · `Liquid` ×58953 · `Gel` ×41658 · `Spray` ×36961 · `Oil` ×24052 · `Powder` ×22673 · `Lotion` ×20522 · `Bar` ×13697 · `Stick` ×10156 · `Balm` ×9125

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

*F3 hapax* — exemples :

- `MultiChrome Eyeshadow`
- `MEITOUFATU`
- `Single`
- `Professional`
- `Top Up Pack - 6 Pack (22")`
- `Liquid, Powder`
- `Exfoliating Body Wash`
- `Hair Rollers`

*F6 separateurs* — exemples :

- `Pomade, Cleanser, Fragrance`
- `Liquid, Powder`
- `Back Scrubber, Sponge Loofah`
- `Back Scrubber, Net Sponge`
- `Creams & Serums`
- `Lotion, Mist, Shower Gel`
- `Liquid, Oil`
- `Cream, Gel, Lightweight Lotion`

*F8 casse* — exemples :

- `CREAM / Cream`

### `hasSkinType` — 3 765 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 64%, F6 separateurs 51, F9 artefacts 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `All` ×135004 · `Dry` ×45029 · `Curly` ×35767 · `Straight` ×30498 · `Wavy` ×30071 · `Sensitive` ×23338 · `Normal` ×15629 · `Oily` ×15532 · `Combination` ×11140 · `Acne Prone` ×6386

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

*F3 hapax* — exemples :

- `Color and Chemically Treated`
- `Natural Black Color`
- `4x4 Human Hair Wig`
- `Short to Medium`
- `Seamless Clip in Hair Extensions`
- `Hotbanana Seamless Clip in Hair Extensions`
- `Raw Human Hair`
- `Dry Brittle Easily Tangles`

*F6 separateurs* — exemples :

- `Curly & Wavy`
- `Smoothing & Straightening`
- `Serum & Concentrates`
- `All Hair Types & Textures`
- `Color & Chemically Treated`
- `Hair Type: for Normal to Oily Hair & Sensitive Scalps`
- `Congested & Acneic Skin`
- `Dull & Tired Skin. All Skin Types`

*F9 artefacts* — exemples :

- `👑Most Popular Facial Cleansing Brush`
- `👑Most Popular Hair Straightener Brush`

### `hasMaterial` — 4 363 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 60%, F9 artefacts 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Plastic` ×53288 · `Metal` ×39866 · `Human Hair` ×36606 · `Natural` ×33213 · `Synthetic` ×26113 · `Rubber` ×14485 · `Cruelty Free` ×11278 · `Paraben Free` ×10531 · `Glass` ×10141 · `Ceramic` ×8871

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

*F3 hapax* — exemples :

- `Hair Mask`
- `Tape in Hair Extensions`
- `Human Hair Tape in Extensions`
- `Falaise`
- `Eyelash`
- `100% Human Hair Deep Wave Wig`
- `Natural Plant Derived`
- `Cream-to-foam`

*F9 artefacts* — exemples :

- `🌹🌹 Note : the Parameters`
- `👠 Brand New`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×152330 · `0-10` ×115399 · `25-50` ×72159 · `50-100` ×27205 · `100-250` ×11105 · `250+` ×2381

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Women` ×186251 · `Men` ×64698 · `Girls` ×52201 · `Unisex` ×29037 · `Baby` ×15884 · `Adult` ×12937 · `Kids` ×12121 · `Teen` ×2131 · `Pets` ×1583 · `Boys` ×1527 · `Toddler` ×1041 · `Seniors` ×731

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S06-Small Plus` ×65626 · `S05-Small` ×61160 · `S07-Small Medium` ×57930 · `S08-Medium` ×53280 · `S04-Very Small` ×30261 · `S03-Mini` ×23632 · `S09-Medium Plus` ×23374 · `S02-Tiny` ×14400 · `S10-Medium Large` ×14025 · `S01-Micro` ×9044 · `S11-Large` ×5653 · `S15-Massive` ×2222 · `S12-Large Plus` ×1859 · `S13-Very Large` ×1855 · `S14-Extra Large` ×964

### `hasSpecialFeature` — 2 329 valeurs distinctes

**Drapeaux : F1 ouverte, F9 artefacts 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Moisturizing` ×16176 · `Long Lasting` ×14905 · `Hydrating` ×14189 · `Waterproof` ×10750 · `Face Makeup` ×9155 · `Smoothening` ×7730 · `Softening` ×7159 · `Glueless` ×6758 · `Heat Resistant` ×6254 · `Nourishing` ×5957

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

*F9 artefacts* — exemples :

- `🍁Straightening Hair`
- `🔥Quality Guarantee 5 Years🔥`

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×176125 · `2-3 Pack` ×33895 · `Bulk (13+)` ×27624 · `4-6 Pack` ×25167 · `7-12 Pack` ×21904

### `hasColor` — 1 790 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 148**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Black` ×50286 · `Brown` ×23941 · `Pink` ×22496 · `White` ×20715 · `Blue` ×16509 · `Gold` ×13258 · `Silver` ×11297 · `Red` ×11237 · `Multicolor` ×9451 · `Green` ×9111

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

*F7 numeriques* — exemples :

- `1b`
- `5 Colors`
- `3 Bundles`
- `613f`
- `613 Blonde`
- `4 Colors`
- `4x4 Closure`
- `10mm`

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×185016 · `School Age` ×9723 · `Infant` ×2290 · `Toddler` ×1043 · `Preschool` ×868 · `Teen` ×634 · `Newborn` ×381 · `Preteen` ×195

### `hasStyle` — 881 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 47**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Modern` ×40357 · `French` ×7866 · `Round` ×7261 · `Classic` ×5537 · `Solid` ×5151 · `Oblong` ×4540 · `Rectangular` ×3663 · `Durable` ×3023 · `Professional` ×2709 · `Straight` ×2399

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

*F7 numeriques* — exemples :

- `3 Bundle`
- `20`
- `22`
- `13x4 Frontal`
- `18 20 22`
- `10`
- `12`
- `16`

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W04-Very Light` ×24235 · `W05-Light` ×22608 · `W03-Ultra Light` ×18727 · `W06-Light Plus` ×18259 · `W01-Micro` ×14687 · `W07-Light Medium` ×12795 · `W02-Feather` ×11803 · `W08-Medium` ×5634 · `W09-Medium Plus` ×4677 · `W10-Medium Heavy` ×3418 · `W11-Heavy` ×2616 · `W15-Extreme` ×2151 · `W13-Very Heavy` ×1439 · `W12-Heavy Plus` ×1354 · `W14-Ultra Heavy` ×722

### `hasScent` — 3 956 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 707, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Unscented` ×15591 · `Fresh` ×8063 · `Aloe` ×5821 · `Coconut` ×5605 · `Lavender` ×4902 · `Natural` ×4414 · `Floral` ×3463 · `Rose` ×3381 · `Aloe Vera` ×3269 · `Citrus` ×3020

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

*F6 separateurs* — exemples :

- `Honey, Coconut, Rose`
- `Fresh, Jasmine, Coconut`
- `Aloe Vera, Green Tea`
- `Unscented, Aloe Vera`
- `Milk & Honey`
- `Renewing Pear & Green Tea`
- `Fresh, Aloe Vera`
- `Fruity, Oriental`

*F9 artefacts* — exemples :

- `⭐️ Exclusive`

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP01-Tiny` ×64781 · `CAP02-Very Small` ×27513 · `CAP03-Small` ×8337 · `CAP05-Medium` ×1020 · `CAP04-Medium Small` ×710 · `CAP06-Medium Large` ×178 · `CAP08-Very Large` ×164 · `CAP07-Large` ×126 · `CAP10-Massive` ×112 · `CAP09-Extra Large` ×92

### `hasFinish` — 122 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Matte` ×17983 · `Glossy` ×17835 · `Shimmery` ×12702 · `Natural` ×11805 · `Cream` ×5405 · `Sheer` ×4422 · `Metallic` ×3968 · `Polished` ×2628 · `Satin` ×2427 · `Shimmer` ×2113

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

### `hasCountryOfOrigin` — 75 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `China` ×27192 · `USA` ×21671 · `France` ×2204 · `Korea, Republic Of` ×2146 · `Italy` ×1232 · `United Kingdom` ×994 · `Canada` ×840 · `Germany` ×712 · `India` ×525 · `Mexico` ×430

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasMountingType` — 81 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Tabletop Mount` ×7118 · `Eyelash Glue` ×6007 · `Adhesive` ×4051 · `Wall Mount` ×2660 · `Weave` ×2443 · `Sew-in` ×2057 · `Clip-in` ×1879 · `Tape-in` ×918 · `Tabletop` ×717 · `Clip` ×558

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

*F6 separateurs* — exemples :

- `Wall Mount, Tabletop Mount`

### `hasPowerSource` — 40 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Corded Electric` ×10325 · `Battery Powered` ×8412 · `Manual` ×3067 · `Lymphatic` ×94 · `Usb Cable` ×63 · `Rechargeable` ×56 · `Usb Charging` ×42 · `Battery Powered,corded Electric,usb Adapter` ×37 · `Plug` ×31 · `Manual Operation` ×29 · `Aa,battery Powered` ×29 · `Solar Powered` ×24 · `Hand` ×20 · `Air Powered` ×19 · `100-120v Ac` ×19 · `110v` ×18 · `Wood_pellet` ×17 · `Usb Rechargeable` ×17 · `USB` ×16 · `Powersource` ×15 · `Aaa,battery Powered` ×15 · `Corded Electric,usb Adapter` ×12 · `Cordless Rechargeable` ×12 · `Electricity` ×12 · `Cordless` ×11 · `Adapter` ×11 · `Handheld` ×10 · `Lithium Rechargeable` ×9 · `手动` ×7 · `No Power Source Required` ×6 · `Ac 100-240v (automatic International Dual Voltage Conversion)` ×6 · `Water Shock Dust Proof Hard Shell` ×6 · `Led` ×6 · `No Battery` ×5 · `Ac 100-240v` ×5 · `Crank` ×5 · `Manual(no Battery)` ×5 · `Aa,battery Operated,battery Powered` ×5 · `AC/DC` ×1 · `Battery Powered,rechargeable` ×1

### `hasIncludedComponent` — 97 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Battery` ×2075 · `Charger` ×1838 · `Cleaning Brush` ×1529 · `Attachment` ×962 · `Top Coat` ×869 · `Nail File` ×860 · `Nail Brush` ×526 · `Scissors` ×478 · `Glitter` ×475 · `Hair Clipper` ×455

Liste complète : `listes/Beauty_and_Personal_Care.txt`.

### `hasReusability` — 9 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×10224 · `Reusable` ×4749 · `Rechargeable` ×54 · `Attribute Not Applicable for Product` ×7 · `Resealable` ×6 · `Resuable` ×2 · `Reusable, Highly Durable, Easy to Clean and Store` ×1 · `Reusable & Washable` ×1 · `Heat Sealable` ×1

*F6 separateurs* — exemples :

- `Reusable, Highly Durable, Easy to Clean and Store`
- `Reusable & Washable`

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×10349

### `hasCareInstruction` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash Only` ×4690 · `Machine Wash` ×1872 · `Wash with Warm Water` ×914 · `Wipe with Dry Cloth` ×869 · `Wipe with Damp Cloth` ×322 · `Wipe Clean` ×140 · `Hand Wash` ×114 · `Tumble Dry` ×112 · `Dishwasher Safe` ×84 · `Dry Clean Only` ×30 · `Glass Safe` ×29 · `Fridge Safe` ×22 · `Clean After Use` ×16 · `Water` ×13 · `Spot Wash` ×10

### `hasClosureType` — 29 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Zipper` ×983 · `Screw` ×767 · `Ear Loop` ×544 · `Twist Lug` ×400 · `Pull On` ×285 · `Snap` ×172 · `Clip` ×167 · `Buckle` ×92 · `Drawstring` ×69 · `Hook and Loop` ×35 · `Button` ×33 · `Magnetic` ×29 · `Latch` ×23 · `Twist Lock` ×23 · `Adjustable` ×22 · `Elastic` ×19 · `Flip Top` ×15 · `Envelope` ×13 · `Claw` ×12 · `Tie` ×11 · `Clasp` ×10 · `Push Lock` ×9 · `Adjustable Ear Straps` ×8 · `Flip` ×8 · `Hook` ×7 · `Clamp` ×6 · `Self-seal` ×6 · `Open Top` ×6 · `Stretchable` ×5

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC09-Heavy Plus` ×637 · `LC08-Heavy` ×322 · `LC10-Very Heavy` ×288 · `LC07-Medium Heavy` ×93 · `LC01-Ultra Light` ×74 · `LC11-Ultra Heavy` ×54 · `LC05-Medium` ×51 · `LC06-Medium Plus` ×41 · `LC03-Light` ×41 · `LC02-Very Light` ×30 · `LC04-Light Medium` ×15 · `LC12-Industrial` ×12

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×432

### `hasBladeLengthCategory` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL03-Short` ×90 · `BL02-Very Short` ×51 · `BL01-Micro` ×39 · `BL05-Medium` ×22 · `BL04-Medium Short` ×17 · `BL06-Long` ×6 · `BL08-Extra Long` ×4 · `BL07-Very Long` ×1

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×107

