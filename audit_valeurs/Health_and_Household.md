# Health and Household — vocabulaire des relations

36 relations, 7909215 triplets, 59913 valeurs distinctes au total. **22 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 2 914 023 | 766 | 724 | 7% | 0.00 | F1 ouverte |
| `hasMainCategory` | 727 441 | 39 | 30 | 3% | 0.00 | F6 separateurs 13 |
| `hasBrand` | 669 981 | 42 736 | 24922 | 0% | 0.06 | F1 ouverte, F6 separateurs 571, F9 artefacts 1 |
| `hasPriceRange` | 331 102 | 6 | 7 | 0% | 0.00 | — |
| `hasSpecialFeature` | 327 454 | 2 837 | 1617 | 2% | 0.01 | F1 ouverte, F9 artefacts 1 |
| `hasMaterial` | 311 123 | 5 118 | 3132 | 63% | 0.02 | F1 ouverte, F3 hapax 63%, F9 artefacts 4 |
| `hasVolumeCategory` | 302 096 | 15 | 20 | 0% | 0.00 | — |
| `hasPackSize` | 291 800 | 5 | 9 | 0% | 0.00 | — |
| `hasTargetAudience` | 279 989 | 12 | 19 | 0% | 0.00 | — |
| `hasWeightCategory` | 274 970 | 15 | 20 | 0% | 0.00 | — |
| `hasItemForm` | 215 962 | 1 525 | 1059 | 57% | 0.01 | F1 ouverte, F3 hapax 57%, F6 separateurs 57 |
| `hasDosageForm` | 199 289 | 550 | 472 | 0% | 0.00 | F1 ouverte, F6 separateurs 90 |
| `hasColor` | 188 914 | 694 | 634 | 0% | 0.00 | F1 ouverte, F7 numeriques 40 |
| `hasAgeRange` | 159 633 | 8 | 22 | 0% | 0.00 | — |
| `hasStyle` | 117 349 | 881 | 665 | 1% | 0.01 | F1 ouverte, F7 numeriques 50 |
| `hasScent` | 106 207 | 2 500 | 1043 | 0% | 0.02 | F1 ouverte, F6 separateurs 193 |
| `hasUse` | 78 245 | 492 | 391 | 1% | 0.01 | F1 ouverte, F5 longues 7, F6 separateurs 32 |
| `hasFlavor` | 69 596 | 768 | 400 | 1% | 0.01 | F1 ouverte, F6 separateurs 12 |
| `hasCountryOfOrigin` | 62 504 | 72 | 57 | 0% | 0.00 | F1 ouverte, F6 separateurs 1 |
| `hasPackaging` | 55 494 | 109 | 139 | 0% | 0.00 | F1 ouverte, F6 separateurs 18 |
| `hasCapacityCategory` | 44 700 | 10 | 28 | 0% | 0.00 | — |
| `hasSpecialty` | 32 199 | 36 | 128 | 0% | 0.00 | F6 separateurs 1 |
| `hasPowerSource` | 29 235 | 47 | 46 | 0% | 0.00 | — |
| `hasSupplementType` | 24 155 | 126 | 87 | 1% | 0.01 | F1 ouverte, F6 separateurs 2 |
| `hasCareInstruction` | 23 574 | 26 | 36 | 4% | 0.00 | F6 separateurs 2 |
| `hasIncludedComponent` | 16 108 | 139 | 108 | 0% | 0.01 | F1 ouverte |
| `hasClosureType` | 15 078 | 76 | 58 | 0% | 0.01 | F1 ouverte |
| `hasReusability` | 12 997 | 64 | 15 | 41% | 0.00 | F1 ouverte, F6 separateurs 4 |
| `hasSkinType` | 8 369 | 94 | 195 | 63% | 0.01 | F1 ouverte, F3 hapax 63%, F6 separateurs 2 |
| `hasFinish` | 5 972 | 79 | 59 | 0% | 0.01 | F1 ouverte, F6 separateurs 1 |
| `hasAvailabilityStatus` | 5 130 | 1 | 1 | 0% | 0.00 | — |
| `hasLoadCategory` | 3 885 | 12 | 18 | 0% | 0.00 | — |
| `hasMountingType` | 2 702 | 45 | 32 | 0% | 0.02 | — |
| `hasBatteryRequirement` | 1 134 | 1 | 2 | 0% | 0.00 | — |
| `hasBatteryInclusion` | 634 | 1 | 1 | 0% | 0.00 | — |
| `hasBladeLengthCategory` | 171 | 8 | 12 | 12% | 0.05 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasColor` ↔ `hasStyle` | 167 | `1.2 Gallon`, `12 Oz`, `2.6 Gallon`, `4 Gallon`, `Adult`, `All` |
| `hasColor` ↔ `hasFlavor` | 73 | `Almond`, `Amber`, `Apple`, `Apple Cinnamon`, `Arctic`, `Avocado` |
| `hasStyle` ↔ `hasUse` | 50 | `All Occasion`, `All Occasions`, `Any`, `Aromatherapy`, `Baby`, `Bathroom` |
| `hasCategory` ↔ `hasSupplementType` | 40 | `5-HTP`, `Acetyl-L-Carnitine`, `Amino Acids`, `Ashwagandha`, `Astaxanthin`, `Biotin` |
| `hasDosageForm` ↔ `hasStyle` | 36 | `100`, `Bag`, `Bags`, `Ball`, `Bandages`, `Bar` |
| `hasCategory` ↔ `hasFlavor` | 32 | `Alfalfa`, `Aloe Vera`, `Ashwagandha`, `Astaxanthin`, `Chamomile`, `Charcoal` |
| `hasIncludedComponent` ↔ `hasStyle` | 27 | `Bag`, `Bags`, `Black`, `Box`, `Bulb`, `Candle` |
| `hasColor` ↔ `hasFinish` | 26 | `Aluminum`, `Antique`, `Black`, `Blue`, `Brass`, `Clear` |
| `hasFlavor` ↔ `hasStyle` | 24 | `Apple`, `Bacon`, `Classic`, `Fish`, `Fruit`, `Fruits` |
| `hasCategory` ↔ `hasDosageForm` | 20 | `Bandages`, `Chews`, `Chips`, `Cough`, `Cushions`, `Gels` |
| `hasCategory` ↔ `hasUse` | 20 | `Aromatherapy`, `Baby`, `Bath`, `Dishwashing`, `Energy`, `Eye Health` |
| `hasDosageForm` ↔ `hasFlavor` | 18 | `100 Mg`, `1000 Mg`, `200 Mg`, `Butter`, `Capsule`, `Capsules` |
| `hasFinish` ↔ `hasStyle` | 18 | `Adhesive`, `Antique`, `Black`, `Blue`, `Brass`, `Chrome` |
| `hasFlavor` ↔ `hasSupplementType` | 18 | `Apple Cider Vinegar`, `Ashwagandha`, `Astaxanthin`, `Caffeine`, `Collagen`, `Elderberry` |
| `hasPackaging` ↔ `hasStyle` | 16 | `Bag`, `Bags`, `Basket`, `Bottle`, `Bowl`, `Box` |
| `hasCategory` ↔ `hasStyle` | 15 | `Aromatherapy`, `Baby`, `Bandages`, `Candy`, `Disposable Plates`, `Electric` |
| `hasColor` ↔ `hasDosageForm` | 15 | `Ball`, `Capsules`, `Clay`, `Creme`, `Crystal`, `Kit` |
| `hasDosageForm` ↔ `hasPackaging` | 15 | `Bag`, `Bags`, `Bottle`, `Box`, `Capsules`, `Jar` |
| `hasColor` ↔ `hasUse` | 12 | `Ankle`, `Aromatherapy`, `Back`, `Car`, `Dinner`, `Fresh` |
| `hasDosageForm` ↔ `hasIncludedComponent` | 10 | `Applicator`, `Bag`, `Bags`, `Box`, `Kit`, `Plastic` |
| `hasClosureType` ↔ `hasStyle` | 9 | `Adjustable`, `Bandages`, `Drawstring`, `Elastic`, `Lid`, `Magnetic` |
| `hasColor` ↔ `hasSkinType` | 9 | `All`, `Color`, `Dark`, `Deep`, `Fair`, `Light` |
| `hasColor` ↔ `hasIncludedComponent` | 8 | `Black`, `Brush`, `Case`, `Forks`, `Kit`, `Spoon` |
| `hasSkinType` ↔ `hasStyle` | 8 | `All`, `Any`, `Fair`, `Fine`, `Light`, `Medium` |
| `hasCategory` ↔ `hasColor` | 7 | `Aromatherapy`, `Candy`, `Chamomile`, `Cinnamon`, `Corn`, `Natural` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasDosageForm` ↔ `hasItemForm` | 303 | **191 518** | 193 336 | 209 521 | `Capsule` 40037/38951 · `Powder` 22685/23751 · `Liquid` 21332/22961 · `Tablet` 13585/15240 |
| `hasCategory` ↔ `hasMaterial` | 29 | **71 054** | 163 496 | 94 975 | `Plastic` 46948/41587 · `Paper` 46948/27316 · `Zinc` 1129/639 · `Natural` 525/16069 |
| `hasFlavor` ↔ `hasScent` | 752 | **67 904** | 69 560 | 91 581 | `Unflavored` 26183/26138 · `Mint` 3494/3600 · `Chocolate` 2375/2227 · `Vanilla` 2122/2412 |
| `hasSpecialFeature` ↔ `hasUse` | 327 | **42 957** | 89 276 | 70 526 | `Noise Protection` 2269/2373 · `Camera` 2552/2183 · `Immune Support` 6485/2126 · `Boost Energy` 2125/2029 |
| `hasMaterial` ↔ `hasSpecialty` | 23 | **18 288** | 50 906 | 32 022 | `Gluten Free` 7971/13108 · `Vegetarian` 3989/4966 · `Vegan` 3975/7717 · `Plant Based` 2089/1415 |
| `hasCategory` ↔ `hasSpecialFeature` | 84 | **11 016** | 1 010 003 | 21 950 | `Aromatherapy` 36206/3853 · `Energy` 3830/1452 · `Weight Loss` 5321/1062 · `Cold` 8021/588 |
| `hasItemForm` ↔ `hasPackaging` | 33 | **10 026** | 41 334 | 51 958 | `Standard Packaging` 3832/3832 · `Box` 2489/4355 · `Bag` 12240/2295 · `Bulk` 283/320 |
| `hasMaterial` ↔ `hasSpecialFeature` | 190 | **9 622** | 191 317 | 98 308 | `Biodegradable` 1712/2852 · `Glass` 6437/1088 · `Reusable` 1071/11339 · `Organic` 7826/526 |
| `hasReusability` ↔ `hasSpecialFeature` | 6 | **9 613** | 9 613 | 23 270 | `Reusable` 6179/11339 · `Rechargeable` 3092/5792 · `Resealable` 318/338 · `Recyclable` 19/73 |
| `hasSpecialFeature` ↔ `hasStyle` | 163 | **6 985** | 86 397 | 29 282 | `Portable` 7547/774 · `Compact` 1800/664 · `Adjustable` 2883/624 · `Reusable` 11339/563 |
| `hasItemForm` ↔ `hasMaterial` | 78 | **6 945** | 128 150 | 125 653 | `Gel` 7106/2939 · `Foam` 2860/3763 · `Wax` 320/704 · `Paper` 90/27316 |
| `hasDosageForm` ↔ `hasMaterial` | 49 | **6 555** | 116 071 | 108 990 | `Gel` 5582/2939 · `Foam` 2628/3763 · `Wax` 273/704 · `Paper` 90/27316 |
| `hasColor` ↔ `hasScent` | 141 | **5 284** | 85 550 | 29 063 | `Orange` 3578/2347 · `Natural` 1061/1338 · `Wood` 415/177 · `Amber` 126/78 |
| `hasMaterial` ↔ `hasScent` | 127 | **3 830** | 65 281 | 32 567 | `Natural` 16069/1338 · `Fragrance Free` 1459/596 · `Unscented` 367/8446 · `Wood` 8455/177 |
| `hasCategory` ↔ `hasScent` | 54 | **3 339** | 170 811 | 4 598 | `Natural` 525/1338 · `Aloe Vera` 573/421 · `Aromatherapy` 36206/390 · `Cinnamon` 375/591 |
| `hasColor` ↔ `hasMaterial` | 93 | **2 759** | 154 890 | 106 415 | `Natural` 1061/16069 · `Silver` 7618/452 · `Wood` 415/8455 · `Gold` 6098/58 |
| `hasMaterial` ↔ `hasStyle` | 83 | **2 677** | 118 187 | 21 159 | `Reusable` 1071/563 · `Silver` 452/427 · `Disposable` 239/320 · `Elastic` 218/887 |
| `hasCategory` ↔ `hasItemForm` | 29 | **2 486** | 298 296 | 3 071 | `Pads` 652/653 · `Lozenges` 369/391 · `Strips` 404/365 · `Sticks` 786/342 |
| `hasScent` ↔ `hasSpecialFeature` | 90 | **2 220** | 17 482 | 31 897 | `Scented` 675/3328 · `Aromatherapy` 390/3853 · `Unscented` 8446/211 · `Natural` 1338/136 |
| `hasItemForm` ↔ `hasStyle` | 53 | **1 665** | 46 913 | 20 481 | `Gauze` 472/1064 · `Gel` 7106/160 · `Box` 2489/155 · `Solid` 153/8682 |
| `hasBrand` ↔ `hasStyle` | 73 | **1 585** | 4 742 | 11 237 | `Unique` 487/418 · `Simple` 170/181 · `Medical` 141/213 · `Silver` 123/427 |
| `hasFlavor` ↔ `hasMaterial` | 64 | **1 548** | 14 999 | 35 721 | `Natural` 753/16069 · `Vegetarian` 147/3989 · `No Artificial Flavors` 117/507 · `Organic` 56/7826 |
| `hasBrand` ↔ `hasSpecialFeature` | 79 | **1 483** | 4 344 | 13 747 | `Premium` 421/2044 · `Health` 728/125 · `Ultra` 179/115 · `Rejuvenate` 112/124 |
| `hasScent` ↔ `hasStyle` | 73 | **1 457** | 24 480 | 16 490 | `Floral` 342/1693 · `Fruit` 760/145 · `Fish` 165/116 · `Regular` 80/116 |
| `hasCareInstruction` ↔ `hasSpecialFeature` | 6 | **1 274** | 1 420 | 10 413 | `Dishwasher Safe` 537/428 · `Microwave Safe` 403/631 · `Disposable` 375/9204 · `Freezer Safe` 26/108 |
| `hasMaterial` ↔ `hasReusability` | 3 | **1 093** | 1 497 | 6 201 | `Reusable` 1071/6179 · `Recyclable` 349/19 · `Recycled` 77/3 |
| `hasBrand` ↔ `hasScent` | 95 | **1 075** | 5 879 | 14 320 | `Fresh` 128/2673 · `Sage` 168/107 · `Original` 81/1191 · `Sundown` 550/66 |

## Le vocabulaire, relation par relation

### `hasCategory` — 766 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Health Care` ×186019 · `Household Supplies` ×174681 · `Supplements` ×126394 · `Equipment` ×125960 · `Vitamins` ×121736 · `Minerals` ×121640 · `Medical Supplies` ×90686 · `Alternative Medicine` ×52723 · `Paper` ×46948 · `Plastic` ×46948

Liste complète : `listes/Health_and_Household.txt`.

### `hasMainCategory` — 39 valeurs distinctes

**Drapeaux : F6 separateurs 13**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Health & Personal Care` ×414066 · `Amazon Home` ×94737 · `All Beauty` ×46094 · `AMAZON FASHION` ×45739 · `Industrial & Scientific` ×37719 · `Tools & Home Improvement` ×18104 · `Sports & Outdoors` ×14925 · `Grocery` ×12051 · `All Electronics` ×11640 · `Office Products` ×8397 · `Arts, Crafts & Sewing` ×3703 · `Automotive` ×3564 · `Toys & Games` ×3546 · `Home Audio & Theater` ×2537 · `Baby` ×2337 · `Computers` ×1852 · `Pet Supplies` ×1705 · `Cell Phones & Accessories` ×1663 · `Musical Instruments` ×837 · `Camera & Photo` ×779 · `Premium Beauty` ×347 · `Digital Music` ×293 · `Appliances` ×232 · `Handmade` ×156 · `Books` ×105 · `Video Games` ×103 · `Car Electronics` ×51 · `Movies & TV` ×48 · `Buy a Kindle` ×35 · `Portable Audio & Accessories` ×24 · `GPS & Navigation` ×18 · `Software` ×12 · `Collectible Coins` ×6 · `Amazon Devices` ×4 · `Entertainment` ×3 · `Collectibles & Fine Art` ×3 · `Amazon Elements` ×3 · `Gift Cards` ×2 · `Magazine Subscriptions` ×1

*F6 separateurs* — exemples :

- `Health & Personal Care`
- `Home Audio & Theater`
- `Industrial & Scientific`
- `Tools & Home Improvement`
- `Sports & Outdoors`
- `Arts, Crafts & Sewing`
- `Toys & Games`
- `Cell Phones & Accessories`

### `hasBrand` — 42 736 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 571, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Mighty Max Battery` ×2159 · `Medline` ×2105 · `Swanson` ×1758 · `Nature's Way` ×1750 · `Now Foods` ×1749 · `Zippo` ×1590 · `Eyekepper` ×1584 · `Boiron` ×1345 · `Source Naturals` ×1343 · `Colgate` ×1251

Liste complète : `listes/Health_and_Household.txt`.

*F6 separateurs* — exemples :

- `Procter & Gamble`
- `Burton & Burton`
- `America Medic & Science`
- `Bath & Body Works`
- `Mood & Mind`
- `Arm & Hammer`
- `BEIERSDORF/JOBST, INC`
- `Organic Bath & Body`

*F9 artefacts* — exemples :

- `www.embellishmentworld.com`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×149757 · `25-50` ×77580 · `0-10` ×63909 · `50-100` ×27965 · `100-250` ×9403 · `250+` ×2488

### `hasSpecialFeature` — 2 837 valeurs distinctes

**Drapeaux : F1 ouverte, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Reusable` ×11339 · `Disposable` ×9204 · `Durable` ×8885 · `Portable` ×7547 · `Immune Support` ×6485 · `Rechargeable` ×5792 · `Heat` ×5376 · `Energy Management` ×5309 · `Lightweight` ×4992 · `Antioxidant` ×4929

Liste complète : `listes/Health_and_Household.txt`.

*F9 artefacts* — exemples :

- `🍀shower Cleaning Brush`

### `hasMaterial` — 5 118 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 63%, F9 artefacts 4**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Plastic` ×41587 · `Paper` ×27316 · `Metal` ×26266 · `Rubber` ×21761 · `Polyester` ×16182 · `Natural` ×16069 · `Cotton` ×11762 · `Wood` ×8455 · `Gluten Free` ×7971 · `Organic` ×7826

Liste complète : `listes/Health_and_Household.txt`.

*F3 hapax* — exemples :

- `👍 👍 👍 $8.99 for Now`
- `Made in China`
- `Abundance - C`
- `Vegan Soy Wax`
- `Premium Fragrance Oil`
- `PUR Foam`
- `Natural Baking Soda`
- `Multispandex`

*F9 artefacts* — exemples :

- `👍 👍 👍 $8.99 for Now`
- `🙌 🙌 $6.99 for Now`
- `👉Clearance Sale! Amazon Prime!`
- `😊100% Velvet`

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×54780 · `S06-Small Plus` ×50923 · `S07-Small Medium` ×48104 · `S05-Small` ×37054 · `S09-Medium Plus` ×25885 · `S10-Medium Large` ×19163 · `S11-Large` ×13952 · `S04-Very Small` ×11649 · `S03-Mini` ×10445 · `S02-Tiny` ×10054 · `S01-Micro` ×5780 · `S12-Large Plus` ×5732 · `S13-Very Large` ×3819 · `S15-Massive` ×2487 · `S14-Extra Large` ×2269

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×148030 · `Bulk (13+)` ×80857 · `2-3 Pack` ×26682 · `4-6 Pack` ×18356 · `7-12 Pack` ×17875

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Women` ×72443 · `Adult` ×56530 · `Men` ×53618 · `Unisex` ×50740 · `Kids` ×21380 · `Baby` ×8321 · `Pets` ×5626 · `Seniors` ×3521 · `Girls` ×3259 · `Boys` ×2271 · `Toddler` ×1249 · `Teen` ×1031

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W05-Light` ×45824 · `W06-Light Plus` ×39362 · `W04-Very Light` ×37482 · `W07-Light Medium` ×26673 · `W03-Ultra Light` ×21518 · `W08-Medium` ×18313 · `W01-Micro` ×15674 · `W09-Medium Plus` ×15106 · `W02-Feather` ×12859 · `W10-Medium Heavy` ×12842 · `W11-Heavy` ×12222 · `W12-Heavy Plus` ×6344 · `W13-Very Heavy` ×5262 · `W14-Ultra Heavy` ×2864 · `W15-Extreme` ×2625

### `hasItemForm` — 1 525 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 57%, F6 separateurs 57**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Capsule` ×38951 · `Powder` ×23751 · `Liquid` ×22961 · `Tablet` ×15240 · `Bag` ×12240 · `Spray` ×7627 · `Oil` ×7349 · `Softgel` ×7326 · `Gel` ×7106 · `Capsules` ×6087

Liste complète : `listes/Health_and_Household.txt`.

*F3 hapax* — exemples :

- `Immediate Release Tablet`
- `Wires`
- `Toothpaste Gel`
- `Hips`
- `In-Wash Fragrance`
- `Smooth and Soft`
- `Spray + Cream`
- `Vegetarian Cap`

*F6 separateurs* — exemples :

- `Multiple Formats, Color, NTSC`
- `Yoni Oil, Feminine Wash`
- `Gauze, Pads`
- `Powder Powder, Powder`
- `Go, Grab`
- `Elastic, Pair, Arch Support`
- `Scrubber, Trimmer, Filer`
- `NTSC, Color, Full Screen`

### `hasDosageForm` — 550 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 90**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Capsule` ×40037 · `Powder` ×22685 · `Liquid` ×21332 · `Tablet` ×13585 · `Bag` ×11780 · `Softgel` ×6753 · `Spray` ×6436 · `Oil` ×6119 · `Capsules` ×6009 · `Gummy` ×5855

Liste complète : `listes/Health_and_Household.txt`.

*F6 separateurs* — exemples :

- `Roller, Filer`
- `Strip, Gel`
- `Bag, Box`
- `Capsule, Tablet, Powder`
- `Tablet, Capsule`
- `Spray, Wipe`
- `Box, Roll`
- `Tablet, Chewable`

### `hasColor` — 694 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 40**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Black` ×34704 · `White` ×28408 · `Blue` ×21341 · `Green` ×10761 · `Red` ×10398 · `Brown` ×9231 · `Pink` ×8864 · `Clear` ×8858 · `Grey` ×8508 · `Multicolor` ×8294

Liste complète : `listes/Health_and_Household.txt`.

*F7 numeriques* — exemples :

- `8 Colors`
- `5 Gallon`
- `1.2 Gallon`
- `7 Chakra`
- `1 Pair`
- `4 Colors`
- `8 Inch`
- `6"`

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×139756 · `School Age` ×12638 · `Infant` ×2805 · `Teen` ×1334 · `Toddler` ×1155 · `Preschool` ×1151 · `Preteen` ×455 · `Newborn` ×339

### `hasStyle` — 881 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 50**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Modern` ×18832 · `Solid` ×8682 · `Rectangular` ×5217 · `Classic` ×4967 · `Christmas` ×3883 · `Round` ×3813 · `Adhesive` ×3756 · `Vibrator` ×3690 · `Wedding` ×2978 · `Birthday` ×1705

Liste complète : `listes/Health_and_Household.txt`.

*F7 numeriques* — exemples :

- `4 Oz`
- `10 Oz`
- `1 Pack`
- `100`
- `9 Oz`
- `10 Ounce`
- `8 Gallon`
- `24 Oz`

### `hasScent` — 2 500 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 193**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Unflavored` ×26138 · `Unscented` ×8446 · `Mint` ×3600 · `Lemon` ×2727 · `Fresh` ×2673 · `Vanilla` ×2412 · `Orange` ×2347 · `Chocolate` ×2227 · `Lavender` ×2096 · `Citrus` ×1983

Liste complète : `listes/Health_and_Household.txt`.

*F6 separateurs* — exemples :

- `Mint, Cinnamon`
- `Vanilla, Coconut`
- `Citrus / Fruity`
- `Citrus, Lavender`
- `Cookies & Cream`
- `Vanilla, Raspberry`
- `Strawberry, Orange`
- `Lime, Pine`

### `hasUse` — 492 valeurs distinctes

**Drapeaux : F1 ouverte, F5 longues 7, F6 separateurs 32**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Back` ×5678 · `Feet` ×4648 · `Foot` ×4212 · `Noise Protection` ×2373 · `Whole Body` ×2247 · `Camera` ×2183 · `Immune Support` ×2126 · `Boost Energy` ×2029 · `Heel` ×1960 · `Knee` ×1808

Liste complète : `listes/Health_and_Household.txt`.

*F5 longues* — exemples :

- `Consumer Electronics, Electric Vehicles, Engine Starters, Golf Carts, Hunting, Lawn and Garden Tools, Medical Mobility, Motorcycles, Power Sports, Portable Tool`
- `Alarm System, Emergency Lighting System, Firefighting Equipment, Standby Power Supply and Telephone Switching System, Uninterrupted Power Supply, Telecommunicat`
- `Alarm System, Emergency Lighting System, Firefighting Equipment, Standby Power Supply and Telephone Switching System, Uninterrupted Power Supply, Telecommunicat`
- `Alarm System, Emergency Lighting System, Firefighting Equipment, Standby Power Supply and Telephone Switching System, Uninterrupted Power Supply, Telecommunicat`
- `Solar Power Storage, Hunting, Fish Finder, Electronics, Medical Mobility, Motorcycles, Portable ToolsSolar Power Storage, Hunting, Fish Finder, Electronics, Med`
- `Ideal for a Variety of Occasions, Including Weddings, BBQ Parties, Picnics, Camping, Birthdays, Holidays, Indoor & Outdoor Events, and Bohemian Theme Parties`
- `Smoke Detectors, Remote Controls, Digital Cameras, Baby Monitors, Flashlights, Clocks, Toys`

*F6 separateurs* — exemples :

- `Protein Shakes, Workouts, Fitness`
- `Alarm System, Emergency Lighting System, Firefighting Equipment, Standby Power Supply and Telephone Switching System, Uninterrupted Power Supply, Telecommunicat`
- `Protein Shakes, Smoothies, Workouts`
- `Baby Waste, Toilet Waste, Food Waste, Animal Waste`
- `Workouts, Sports`
- `Boost Energy, Immune Support, Gut Health`
- `Flashlights, Camera, Clock, Toy`
- `Dusting, Floor Cleaning`

### `hasFlavor` — 768 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 12**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Unflavored` ×26183 · `Mint` ×3494 · `Chocolate` ×2375 · `Vanilla` ×2122 · `Orange` ×2077 · `Strawberry` ×1591 · `Lemon` ×1346 · `Berry` ×1115 · `Cherry` ×988 · `Apple` ×978

Liste complète : `listes/Health_and_Household.txt`.

*F6 separateurs* — exemples :

- `Cookies & Cream`
- `Strawberries & Cream`
- `Peanut Butter, Chocolate`
- `Strawberry, Orange`
- `Vitamins & Supplements:Other`
- `Pineapple, Orange`
- `Strawberry, Raspberry`
- `Fruit, Orange`

### `hasCountryOfOrigin` — 72 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `USA` ×26866 · `China` ×26300 · `India` ×1384 · `Vietnam` ×1084 · `Thailand` ×842 · `France` ×635 · `Taiwan` ×630 · `Canada` ×575 · `Germany` ×486 · `Mexico` ×400

Liste complète : `listes/Health_and_Household.txt`.

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasPackaging` — 109 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 18**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Bottle` ×28996 · `Box` ×4355 · `Standard Packaging` ×3832 · `Canister` ×2548 · `Bag` ×2295 · `Pack` ×2263 · `Can` ×1934 · `Jar` ×1922 · `Packet` ×1154 · `Tub` ×591

Liste complète : `listes/Health_and_Household.txt`.

*F6 separateurs* — exemples :

- `Canister, Bottle`
- `Box, Bottle`
- `Bottle, Jar`
- `Can, Jar`
- `Jar, Bottle`
- `Packet, Box`
- `Box, Stick Pack`
- `Can, Box`

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP01-Tiny` ×15301 · `CAP03-Small` ×9591 · `CAP02-Very Small` ×6539 · `CAP10-Massive` ×4166 · `CAP05-Medium` ×2850 · `CAP04-Medium Small` ×2233 · `CAP08-Very Large` ×1594 · `CAP09-Extra Large` ×1279 · `CAP07-Large` ×688 · `CAP06-Medium Large` ×459

### `hasSpecialty` — 36 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Gluten Free` ×13108 · `Vegan` ×7717 · `Vegetarian` ×4966 · `Plant Based` ×1415 · `Kosher` ×1396 · `Keto` ×1173 · `Paleo` ×1035 · `Halal` ×361 · `Natural` ×246 · `Organic` ×221 · `Certified Organic` ×82 · `Sugar Free` ×71 · `Kosher Certified` ×60 · `Fungus` ×58 · `GMO Free` ×49 · `Antioxidant` ×26 · `Herbal` ×26 · `Preservative Free` ×20 · `High Protein` ×20 · `Healthy` ×18 · `Anti Fungal` ×14 · `Alcohol Free` ×12 · `100 Natural` ×12 · `Low Carb` ×11 · `Carb Free` ×9 · `No Preservatives` ×9 · `Non Toxic` ×9 · `Calorie Free` ×8 · `Low Glycemic` ×7 · `Non-gmo` ×7 · `No Additives` ×6 · `Low Calorie` ×6 · `Aloe Vera` ×6 · `Fat Free, Gluten-Free` ×5 · `Fungus,Growth,Healthy` ×5 · `No Artificial Sweeteners` ×5

*F6 separateurs* — exemples :

- `Fat Free, Gluten-Free`

### `hasPowerSource` — 47 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Battery Powered` ×14840 · `Corded Electric` ×11055 · `Manual` ×939 · `Air Powered` ×665 · `Handheld` ×444 · `Oil` ×306 · `Solar Powered` ×163 · `Charcoal` ×92 · `Adapter` ×78 · `Power Adapter` ×52 · `Powersource` ×49 · `手动` ×42 · `Aa Batteries` ×39 · `Plug` ×33 · `Electricity` ×31 · `USB` ×31 · `Not Powered` ×31 · `Fuel Powered` ×27 · `110v` ×27 · `Adaptor` ×25 · `Hand` ×24 · `Usb Cable` ×23 · `Gas Powered` ×23 · `Manual Toothbrush` ×17 · `Non-electric` ×16 · `燃料动力` ×12 · `No Battery Required` ×12 · `Hand Pump` ×12 · `Candle` ×11 · `Rechargeable` ×11 · `240v` ×10 · `Alkaline` ×9 · `太阳能` ×8 · `No Battery` ×8 · `Healing` ×7 · `Ac Power Adapter` ×6 · `No Power` ×6 · `Ac Adapter` ×6 · `Flame` ×5 · `Manual Back Scratcher` ×5 · `Water Pressure` ×5 · `Not Relevant for This Product` ×5 · `Powered by Usb. Ac/dc Usb Adapter and Micro Usb Cable Included. Aa Batteries` ×5 · `Corded Electric,power` ×5 · `Candle Powered` ×5 · `No Power Required` ×5 · `Corded Electric,usb Adapter` ×5

### `hasSupplementType` — 126 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Multivitamins` ×3631 · `Vitamin C` ×3206 · `Magnesium` ×2463 · `Vitamin-b` ×2351 · `Vitamin-d` ×1936 · `Calcium` ×1828 · `Zinc` ×1091 · `Iron` ×785 · `Vitamin E` ×750 · `Vitamin A` ×681

Liste complète : `listes/Health_and_Household.txt`.

*F6 separateurs* — exemples :

- `Calcium, Magnesium`
- `Probiotic, Prebiotic`

### `hasCareInstruction` — 26 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash Only` ×9920 · `Machine Wash` ×6560 · `Hand Wash` ×2784 · `Wipe Clean` ×693 · `Not Machine Washable` ×671 · `Dishwasher Safe` ×537 · `Not Microwave Safe` ×458 · `Microwave Safe` ×403 · `Disposable` ×375 · `Wipe with Damp Cloth` ×281 · `Tumble Dry` ×264 · `Wipe with Dry Cloth` ×248 · `Dry Clean Only` ×65 · `Machine Washable` ×54 · `Wash with Warm Water` ×47 · `Do Not Bleach` ×30 · `Clean After Use` ×26 · `Freezer Safe` ×26 · `Water` ×25 · `Refrigerator Safe` ×21 · `Dispose After Use` ×20 · `Spot Clean` ×18 · `Machine Wash, Not Microwave Safe, Hand` ×17 · `Spot Wash` ×16 · `Wet Wipe Clean` ×14 · `Machine Wash, Hand Wash` ×1

*F6 separateurs* — exemples :

- `Machine Wash, Not Microwave Safe, Hand`
- `Machine Wash, Hand Wash`

### `hasIncludedComponent` — 139 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Lid` ×2199 · `Ribbon` ×1047 · `Cuff` ×823 · `Tissue Paper` ×627 · `Sticker` ×616 · `Card` ×532 · `Battery` ×505 · `Mop Head` ×486 · `Teeth Whitening Gel` ×428 · `Holder` ×302

Liste complète : `listes/Health_and_Household.txt`.

### `hasClosureType` — 76 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Ear Loop` ×3196 · `Zipper` ×3019 · `Pull On` ×1351 · `Drawstring` ×1152 · `Hook` ×987 · `Hook and Loop` ×723 · `Buckle` ×688 · `Snap` ×669 · `Button` ×414 · `Push Lock` ×329

Liste complète : `listes/Health_and_Household.txt`.

### `hasReusability` — 64 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 4**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Reusable` ×6179 · `Rechargeable` ×3092 · `Single Use` ×2960 · `Resealable` ×318 · `Zipper` ×63 · `Double Zipper` ×53 · `Slider` ×50 · `Resuable` ×45 · `Reusable,resealable` ×40 · `Resealable,zipper` ×30

Liste complète : `listes/Health_and_Household.txt`.

*F6 separateurs* — exemples :

- `Aa to C Size Convertor, No Battery Included`
- `Washable, Reusable, Light-weigh, Odorless`
- `Reusable & Washable`
- `Reusable, Recyclable, Disposable`

### `hasSkinType` — 94 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 63%, F6 separateurs 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `All` ×3031 · `Sensitive` ×1779 · `All Skin` ×1463 · `Dry` ×1118 · `Normal` ×204 · `Oily` ×174 · `Combination` ×156 · `Sensitive Skin` ×56 · `Curly` ×51 · `Acne Prone` ×38

Liste complète : `listes/Health_and_Household.txt`.

*F3 hapax* — exemples :

- `Suitable`
- `See Instructions to Test on Skin Before Use`
- `Al Soft Dry Work`
- `正常的`
- `Oil`
- `Kinky`
- `For All Types of Hair`
- `Damaged Hair`

*F6 separateurs* — exemples :

- `Beard & Facial Hair`
- `Fine Lines & Wrinkles`

### `hasFinish` — 79 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Glossy` ×1044 · `Polished` ×1019 · `Brushed` ×424 · `Painted` ×313 · `Adhesive` ×296 · `Plastic` ×211 · `Powder Coated` ×192 · `Matte` ×188 · `Wood` ×167 · `Stainless Steel` ×140

Liste complète : `listes/Health_and_Household.txt`.

*F6 separateurs* — exemples :

- `Bamboo, Wood Finish`

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×5130

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC10-Very Heavy` ×1423 · `LC09-Heavy Plus` ×1261 · `LC08-Heavy` ×425 · `LC11-Ultra Heavy` ×236 · `LC07-Medium Heavy` ×151 · `LC01-Ultra Light` ×107 · `LC12-Industrial` ×75 · `LC03-Light` ×72 · `LC05-Medium` ×39 · `LC06-Medium Plus` ×33 · `LC04-Light Medium` ×33 · `LC02-Very Light` ×30

### `hasMountingType` — 45 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Wall Mount` ×1078 · `Tabletop` ×480 · `Adhesive` ×208 · `Floor Mount` ×173 · `Freestanding` ×127 · `Hanging` ×80 · `Tabletop Mount` ×68 · `Table Mount` ×41 · `Surface Mount` ×35 · `Installationmethod` ×35 · `Door Mount` ×32 · `Floor` ×25 · `Wrist Mount` ×24 · `Floor Mounted` ×23 · `Sewing` ×20 · `Ceiling Mount` ×19 · `Surface` ×17 · `Countertop` ×16 · `Suction Cup` ×15 · `Screw-in` ×15 · `Handlebar` ×10 · `Built In` ×10 · `Window Mount` ×9 · `Portable` ×9 · `Seat Mount` ×9 · `Deck Mount` ×8 · `Handlebar Mount` ×8 · `Inside Mount` ×8 · `In Wall` ×8 · `Desk Mount` ×8 · `Sink` ×7 · `Tree Mount` ×7 · `Eyelash Glue` ×7 · `Strap` ×6 · `Clip-On` ×6 · `Insert Mount` ×6 · `Gas-welding` ×5 · `Arc-welding` ×5 · `Countertop Mount` ×5 · `Bolt-On` ×5 · `Static Cling` ×5 · `Drop-in` ×5 · `Panel Mount` ×5 · `Recessed` ×5 · `Installation-free` ×5

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×1134

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×634

### `hasBladeLengthCategory` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL06-Long` ×63 · `BL08-Extra Long` ×39 · `BL07-Very Long` ×33 · `BL05-Medium` ×19 · `BL04-Medium Short` ×8 · `BL03-Short` ×5 · `BL01-Micro` ×3 · `BL02-Very Short` ×1

