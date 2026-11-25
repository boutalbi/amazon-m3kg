# Grocery and Gourmet Food — vocabulaire des relations

36 relations, 4708152 triplets, 35478 valeurs distinctes au total. **14 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 2 230 597 | 996 | 634 | 13% | 0.00 | F1 ouverte |
| `hasMainCategory` | 595 161 | 35 | 28 | 6% | 0.00 | F6 separateurs 12 |
| `hasBrand` | 523 083 | 26 252 | 22021 | 0% | 0.05 | F1 ouverte, F6 separateurs 866, F8 casse 1, F9 artefacts 2 |
| `hasPriceRange` | 224 291 | 6 | 6 | 0% | 0.00 | — |
| `hasPackSize` | 185 676 | 5 | 8 | 0% | 0.00 | — |
| `hasVolumeCategory` | 166 850 | 15 | 13 | 0% | 0.00 | — |
| `hasWeightCategory` | 159 594 | 15 | 14 | 0% | 0.00 | — |
| `hasFlavor` | 146 973 | 1 550 | 581 | 6% | 0.01 | F1 ouverte, F6 separateurs 84 |
| `hasItemForm` | 130 372 | 1 285 | 823 | 56% | 0.01 | F1 ouverte, F3 hapax 56%, F6 separateurs 50 |
| `hasPackaging` | 69 037 | 187 | 122 | 0% | 0.00 | F1 ouverte, F6 separateurs 37 |
| `hasStyle` | 50 023 | 204 | 488 | 1% | 0.00 | F1 ouverte |
| `hasSpecialty` | 47 047 | 220 | 67 | 0% | 0.00 | F1 ouverte, F6 separateurs 8 |
| `hasCountryOfOrigin` | 40 077 | 105 | 46 | 0% | 0.00 | F1 ouverte |
| `hasTargetAudience` | 30 795 | 12 | 6 | 0% | 0.00 | — |
| `hasAgeRange` | 18 942 | 8 | 7 | 0% | 0.00 | — |
| `hasSize` | 14 247 | 3 679 | 4587 | 65% | 0.26 | F1 ouverte, F3 hapax 65%, F6 separateurs 48 |
| `hasTeaVariety` | 12 477 | 40 | — | 0% | 0.00 | — |
| `hasRoastLevel` | 11 093 | 3 | — | 0% | 0.00 | — |
| `hasCapacityCategory` | 9 375 | 10 | 13 | 0% | 0.00 | — |
| `hasColor` | 8 746 | 39 | 146 | 0% | 0.00 | — |
| `hasMaterial` | 8 301 | 482 | 514 | 57% | 0.06 | F1 ouverte, F3 hapax 57% |
| `hasCaffeineContent` | 7 894 | 9 | — | 0% | 0.00 | — |
| `hasSpecialFeature` | 6 514 | 231 | 233 | 0% | 0.04 | F1 ouverte |
| `hasAvailabilityStatus` | 5 345 | 1 | 1 | 0% | 0.00 | — |
| `hasAllergenInformation` | 3 583 | 35 | — | 0% | 0.01 | F6 separateurs 1 |
| `hasCareInstruction` | 1 092 | 12 | 8 | 0% | 0.01 | — |
| `hasReusability` | 423 | 4 | 3 | 25% | 0.01 | — |
| `hasMountingType` | 144 | 9 | 7 | 0% | 0.06 | F6 separateurs 1 |
| `hasClosureType` | 125 | 9 | 5 | 0% | 0.07 | — |
| `hasIncludedComponent` | 104 | 2 | 9 | 0% | 0.02 | — |
| `hasFinish` | 89 | 8 | 7 | 0% | 0.09 | — |
| `hasPowerSource` | 60 | 2 | 2 | 0% | 0.03 | — |
| `hasBatteryRequirement` | 8 | 1 | 0 | 0% | 0.12 | — |
| `hasLoadCategory` | 7 | 5 | 1 | 60% | 0.71 | — |
| `hasBatteryInclusion` | 6 | 1 | 0 | 0% | 0.17 | — |
| `hasBladeLengthCategory` | 1 | 1 | 1 | 100% | 1.00 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasMaterial` ↔ `hasSpecialty` | 72 | `Alcohol Free`, `All Natural`, `Antioxidant`, `BPA Free`, `Caffeine Free`, `Certified Organic` |
| `hasMaterial` ↔ `hasSpecialFeature` | 33 | `All Natural`, `Antioxidant`, `Biodegradable`, `Edible`, `Food`, `GMO Free` |
| `hasSpecialFeature` ↔ `hasSpecialty` | 30 | `All`, `All Natural`, `Antioxidant`, `Antioxidants`, `Diabetic Friendly`, `Edible` |
| `hasCategory` ↔ `hasMaterial` | 27 | `Black`, `Buckwheat`, `Chocolate`, `Corn`, `Cornbread`, `Dairy` |
| `hasCategory` ↔ `hasSpecialty` | 19 | `Cheese`, `Chili`, `Chocolate`, `Cranberry`, `Dairy`, `Frozen` |
| `hasSpecialFeature` ↔ `hasStyle` | 14 | `Adjustable`, `Baking`, `Candy`, `Celebration`, `Food`, `Garden` |
| `hasCategory` ↔ `hasSpecialFeature` | 13 | `Baking`, `Candy`, `Cookies`, `Cooking`, `Food`, `Fresh Flowers` |
| `hasAllergenInformation` ↔ `hasMaterial` | 10 | `Dairy`, `Dairy Free`, `Egg Free`, `Gluten`, `Gluten Free`, `Lactose Free` |
| `hasAllergenInformation` ↔ `hasSpecialty` | 9 | `Dairy`, `Dairy Free`, `Egg Free`, `Gluten Free`, `Lactose Free`, `Nut Free` |
| `hasCategory` ↔ `hasStyle` | 9 | `Asian`, `Baking`, `Basketball`, `Candy`, `Food`, `Fruit` |
| `hasCategory` ↔ `hasTeaVariety` | 9 | `Black`, `Chai`, `Fennel`, `Green`, `Jasmine`, `Lemon Grass` |
| `hasColor` ↔ `hasMaterial` | 9 | `Black`, `Cherry`, `Gold`, `Jade`, `Natural`, `Silver` |
| `hasCategory` ↔ `hasPackaging` | 8 | `Bagels`, `Baguette`, `Bakery`, `Canned`, `Pasta`, `Pods` |
| `hasMaterial` ↔ `hasPackaging` | 7 | `Bag`, `Carton`, `Glass`, `Packaging`, `Plastic`, `Resealable Bag` |
| `hasAllergenInformation` ↔ `hasCategory` | 6 | `Dairy`, `Eggs`, `Fish`, `Gluten Free`, `Milk`, `Non-GMO` |
| `hasCategory` ↔ `hasColor` | 5 | `Black`, `Brown`, `Green`, `Red`, `White` |
| `hasPackaging` ↔ `hasStyle` | 5 | `Basket`, `Box`, `Can`, `Pouch`, `Vase` |
| `hasColor` ↔ `hasTeaVariety` | 4 | `Black`, `Green`, `White`, `Yellow` |
| `hasMaterial` ↔ `hasTeaVariety` | 4 | `Black`, `Ceylon`, `White`, `Yellow` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasColor` ↔ `hasStyle` | 3 | `Mixed`, `With Vase`, `Without Vase` |
| `hasAllergenInformation` ↔ `hasSpecialFeature` | 2 | `Gluten`, `Gluten Free` |
| `hasCaffeineContent` ↔ `hasSpecialty` | 2 | `Caffeine Free`, `Decaffeinated` |
| `hasColor` ↔ `hasFinish` | 2 | `Gold`, `Natural` |
| `hasColor` ↔ `hasSpecialty` | 2 | `Caramel`, `Natural` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasCategory` ↔ `hasFlavor` | 125 | **33 609** | 466 021 | 37 073 | `Chocolate` 46892/10291 · `Fruit` 13197/2542 · `Coffee` 27381/2022 · `Beef` 1952/1784 |
| `hasCategory` ↔ `hasItemForm` | 64 | **9 304** | 508 617 | 9 343 | `Pods` 8985/1789 · `Cream` 2001/1604 · `Beans` 2673/1150 · `Chips` 10224/1040 |
| `hasBrand` ↔ `hasCategory` | 68 | **6 969** | 13 666 | 533 647 | `Produce` 2689/11776 · `Bakery` 941/26571 · `Prepared Foods` 903/7048 · `Seafood` 488/9755 |
| `hasFlavor` ↔ `hasTeaVariety` | 30 | **3 637** | 8 056 | 12 138 | `Ginger` 1408/463 · `Green` 414/3500 · `Chamomile` 337/394 · `Hibiscus` 304/436 |
| `hasItemForm` ↔ `hasPackaging` | 40 | **3 515** | 10 300 | 65 860 | `Bag` 1642/16677 · `Box` 526/10711 · `Pouch` 358/3743 · `Bottle` 255/13668 |
| `hasFlavor` ↔ `hasSpecialty` | 51 | **3 382** | 34 712 | 17 286 | `Smoked` 534/532 · `Garlic` 935/398 · `Herbal` 321/348 · `Pepper` 749/251 |
| `hasFlavor` ↔ `hasItemForm` | 100 | **3 055** | 39 094 | 41 556 | `Roasted` 628/1151 · `Whole Bean` 373/4278 · `Cream` 256/1604 · `Toffee` 248/2322 |
| `hasBrand` ↔ `hasFlavor` | 135 | **2 677** | 8 628 | 27 240 | `Cherry` 276/2561 · `Coffee` 244/2022 · `Chocolate` 197/10291 · `Seafood` 488/92 |
| `hasColor` ↔ `hasFlavor` | 22 | **1 315** | 7 801 | 12 357 | `Green` 930/414 · `Orange` 410/2616 · `White` 1091/105 · `Blue` 792/82 |
| `hasAllergenInformation` ↔ `hasFlavor` | 9 | **1 111** | 1 301 | 1 597 | `Wheat` 402/441 · `Milk` 321/447 · `Soy` 269/158 · `Fish` 109/165 |

## Le vocabulaire, relation par relation

### `hasCategory` — 996 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Pantry Staples` ×210087 · `Snacks` ×109437 · `Sweets` ×109072 · `Baking` ×99159 · `Beverages` ×95781 · `Cooking` ×95183 · `Candy` ×55310 · `Chocolate` ×46892 · `Snack Foods` ×43225 · `Spices` ×36077

Liste complète : `listes/Grocery_and_Gourmet_Food.txt`.

### `hasMainCategory` — 35 valeurs distinctes

**Drapeaux : F6 separateurs 12**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Grocery` ×539873 · `Toys & Games` ×21585 · `Amazon Home` ×13833 · `Health & Personal Care` ×11242 · `Industrial & Scientific` ×2013 · `All Beauty` ×1351 · `Office Products` ×824 · `Sports & Outdoors` ×804 · `AMAZON FASHION` ×761 · `Tools & Home Improvement` ×622 · `Cell Phones & Accessories` ×554 · `Pet Supplies` ×448 · `Arts, Crafts & Sewing` ×397 · `All Electronics` ×173 · `Baby` ×139 · `Computers` ×124 · `Musical Instruments` ×99 · `Digital Music` ×81 · `Home Audio & Theater` ×70 · `Automotive` ×36 · `Handmade` ×30 · `Buy a Kindle` ×22 · `Camera & Photo` ×22 · `Premium Beauty` ×14 · `Movies & TV` ×9 · `Appliances` ×7 · `Collectible Coins` ×6 · `Portable Audio & Accessories` ×5 · `Video Games` ×5 · `Car Electronics` ×4 · `Sports Collectibles` ×2 · `Software` ×2 · `Gift Cards` ×2 · `SUBSCRIPTION BOXES` ×1 · `GPS & Navigation` ×1

*F6 separateurs* — exemples :

- `Industrial & Scientific`
- `Health & Personal Care`
- `Home Audio & Theater`
- `Toys & Games`
- `Tools & Home Improvement`
- `Arts, Crafts & Sewing`
- `Sports & Outdoors`
- `Cell Phones & Accessories`

### `hasBrand` — 26 252 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 866, F8 casse 1, F9 artefacts 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Whole Foods Market` ×5027 · `General Mills` ×2722 · `Produce` ×2689 · `Nestle` ×2430 · `365 by Whole Foods Market` ×2125 · `Sun Maid` ×2072 · `McCormick & Company, Inc` ×1729 · `Conagra` ×1640 · `Hershey's` ×1424 · `MEAT` ×1417

Liste complète : `listes/Grocery_and_Gourmet_Food.txt`.

*F6 separateurs* — exemples :

- `Chef Bobo Brand, Inc`
- `Brown Bag Lunch, LLC`
- `Sable & Rosenfeld`
- `Mavuno, LLC`
- `Harney & Sons`
- `Lesley Elizabeth, Inc`
- `Beantown Tea & Spices`
- `MonMon & Craft`

*F8 casse* — exemples :

- `Messmer / Meßmer`

*F9 artefacts* — exemples :

- `www.Vegky.com`
- `www.peppermints.com`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×96928 · `25-50` ×53281 · `0-10` ×53191 · `50-100` ×16467 · `100-250` ×4023 · `250+` ×401

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×82337 · `Bulk (13+)` ×41375 · `2-3 Pack` ×22374 · `7-12 Pack` ×20580 · `4-6 Pack` ×19010

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×43154 · `S07-Small Medium` ×29933 · `S09-Medium Plus` ×22471 · `S06-Small Plus` ×16368 · `S10-Medium Large` ×14753 · `S05-Small` ×10597 · `S11-Large` ×9667 · `S02-Tiny` ×5180 · `S04-Very Small` ×4718 · `S12-Large Plus` ×2947 · `S01-Micro` ×2851 · `S03-Mini` ×2725 · `S15-Massive` ×735 · `S13-Very Large` ×537 · `S14-Extra Large` ×214

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W06-Light Plus` ×24073 · `W07-Light Medium` ×23464 · `W05-Light` ×22365 · `W04-Very Light` ×14102 · `W03-Ultra Light` ×13144 · `W09-Medium Plus` ×11130 · `W08-Medium` ×10795 · `W11-Heavy` ×8991 · `W10-Medium Heavy` ×8190 · `W02-Feather` ×7724 · `W01-Micro` ×5770 · `W12-Heavy Plus` ×3736 · `W13-Very Heavy` ×3515 · `W14-Ultra Heavy` ×1527 · `W15-Extreme` ×1068

### `hasFlavor` — 1 550 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 84**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Chocolate` ×10291 · `Vanilla` ×3403 · `Original` ×3237 · `Caramel` ×3216 · `Strawberry` ×3149 · `Dark Chocolate` ×2691 · `Lemon` ×2632 · `Orange` ×2616 · `Cherry` ×2561 · `Fruit` ×2542

Liste complète : `listes/Grocery_and_Gourmet_Food.txt`.

*F6 separateurs* — exemples :

- `Dark Chocolate, Coconut`
- `Roasted, Salted`
- `Peanut Butter, Chocolate`
- `Roasted, Unsalted`
- `Strawberry, Lemon`
- `Peppermint, Cinnamon`
- `Chocolate, Mocha`
- `Chili, Garlic`

### `hasItemForm` — 1 285 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 56%, F6 separateurs 50**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Powder` ×13335 · `Liquid` ×11720 · `Bar` ×9536 · `Teabags` ×6670 · `Ground` ×5804 · `Loose Leaves` ×4609 · `Whole Bean` ×4278 · `Whole` ×4097 · `Pastille` ×3854 · `Gummy` ×3794

Liste complète : `listes/Grocery_and_Gourmet_Food.txt`.

*F3 hapax* — exemples :

- `Small Eyes`
- `Paste-based`
- `CANDY MINTS`
- `Burgers`
- `Jawbreaker`
- `Premium Black Teabags`
- `Red Melon Seeds`
- `Powders,Container`

*F6 separateurs* — exemples :

- `Go, Grab`
- `Rubbed, Seasoned`
- `Seasoned, Rubbed`
- `Rhubarb & Custard`
- `Beef, Rub`
- `Dried Beef & Lamb Sticks`
- `Sucker, Lollipops`
- `Spray, Wipe, Gel`

### `hasPackaging` — 187 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 37**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Bag` ×16677 · `Bottle` ×13668 · `Box` ×10711 · `Can` ×6549 · `Jar` ×6235 · `Pouch` ×3743 · `Packet` ×2116 · `Pack` ×2040 · `Tub` ×812 · `Cup` ×675

Liste complète : `listes/Grocery_and_Gourmet_Food.txt`.

*F6 separateurs* — exemples :

- `Bag, Box`
- `Bag, Pouch`
- `Box, Sachet`
- `Box, Bag`
- `Can, Basket`
- `Can, Bottle`
- `Can, Box`
- `Bag, Basket, Box`

### `hasStyle` — 204 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Birthday` ×13737 · `Wedding` ×6026 · `Anniversary` ×4449 · `Christmas` ×4173 · `New Year` ×2737 · `Baby Shower` ×2144 · `Congratulations` ×1917 · `Easter` ×1727 · `Party` ×1574 · `Graduation` ×1401

Liste complète : `listes/Grocery_and_Gourmet_Food.txt`.

### `hasSpecialty` — 220 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 8**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Gluten Free` ×5378 · `Natural` ×4412 · `Organic` ×4064 · `Kosher` ×3478 · `Vegan` ×2984 · `Vegetarian` ×2086 · `Non Toxic` ×1655 · `Sugar Free` ×1446 · `Kosher Certified` ×1369 · `GMO Free` ×1121

Liste complète : `listes/Grocery_and_Gourmet_Food.txt`.

*F6 separateurs* — exemples :

- `Certified Organic, Gluten`
- `Preservatives Free, Additives Free`
- `Low-Fat, Sugar-Conscious`
- `Dairy-Free, Low-Fat, Low-Sodium, Paleo-Friendly`
- `Extra Virgin Oil, Cold Pressed Oil`
- `Dairy-Free, Paleo-Friendly`
- `100 Natural, Non-Irradiated`
- `Certified Organic, Kosher Certified`

### `hasCountryOfOrigin` — 105 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `USA` ×25679 · `China` ×3165 · `Italy` ×1281 · `Canada` ×881 · `India` ×720 · `Mexico` ×626 · `Japan` ×506 · `Thailand` ×430 · `Spain` ×385 · `United Kingdom` ×376

Liste complète : `listes/Grocery_and_Gourmet_Food.txt`.

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Kids` ×6160 · `Baby` ×4635 · `Women` ×4233 · `Men` ×3546 · `Girls` ×3170 · `Boys` ×3058 · `Adult` ×2822 · `Unisex` ×2110 · `Pets` ×600 · `Teen` ×306 · `Seniors` ×91 · `Toddler` ×64

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×7467 · `Toddler` ×2858 · `Preschool` ×2510 · `Infant` ×1726 · `School Age` ×1664 · `Preteen` ×1484 · `Newborn` ×770 · `Teen` ×463

### `hasSize` — 3 679 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 65%, F6 separateurs 48**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `1 pound (pack of 1)` ×622 · `1 count (pack of 1)` ×518 · `1 pound` ×503 · `2 pound (pack of 1)` ×260 · `8 ounce (pack of 1)` ×162 · `16 ounces` ×130 · `5 pound (pack of 1)` ×130 · `16.0 ounce (pack of 1)` ×116 · `One Size` ×116 · `12 ounce (pack of 1)` ×109

Liste complète : `listes/Grocery_and_Gourmet_Food.txt`.

*F3 hapax* — exemples :

- `9 count (pack of 5)`
- `2.8 ounce (pack of 7)`
- `5.8 x 4.8 cm`
- `1 count (pack of 250)`
- `4.25 ounce (pack of 2)`
- `party starter`
- `4.23 ounce (pack of 5)`
- `48 k-cups`

*F6 separateurs* — exemples :

- `12 oz / 340 g`
- `6 cell fruits & nuts`
- `1 pound | 454 grams`
- `2lb, (32 ounces) 896g`
- `1 25 inch, 1 25 pound`
- `475, 475 ml`
- `1 18, 1 18 pound`
- `inside, 6 8lbs`

### `hasTeaVariety` — 40 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Black` ×3587 · `Green` ×3500 · `Rooibos` ×501 · `Oolong` ×493 · `Ginger` ×463 · `Hibiscus` ×436 · `White` ×396 · `Chamomile` ×394 · `Peppermint` ×285 · `Matcha` ×274 · `Ceylon` ×263 · `Earl Grey` ×192 · `Assam` ×185 · `Chai` ×164 · `English Breakfast` ×144 · `Yerba Mata` ×138 · `Chrysanthemum` ×117 · `Ginseng` ×99 · `Fennel` ×87 · `Lavender` ×86 · `Jasmine` ×85 · `Darjeeling` ×70 · `Lemon Grass` ×63 · `Turmeric` ×58 · `Barley` ×51 · `Yellow` ×48 · `Spearmint` ×38 · `Dandelion Root` ×31 · `Irish Breakfast` ×31 · `Elderberry` ×29 · `Rosehip` ×24 · `Honeybush` ×24 · `Lemon Balm` ×22 · `Echinacea` ×21 · `Sencha` ×19 · `Burdock Root` ×18 · `Licorice Root` ×14 · `Nettle Leaf` ×12 · `Genmaicha` ×9 · `Lapsang Souchong` ×6

### `hasRoastLevel` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Medium_roast` ×6526 · `Dark_roast` ×3333 · `Light_roast` ×1234

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP03-Small` ×3132 · `CAP04-Medium Small` ×1934 · `CAP02-Very Small` ×1498 · `CAP01-Tiny` ×1329 · `CAP05-Medium` ×647 · `CAP08-Very Large` ×352 · `CAP07-Large` ×171 · `CAP06-Medium Large` ×136 · `CAP09-Extra Large` ×126 · `CAP10-Massive` ×50

### `hasColor` — 39 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `White` ×1091 · `Red` ×942 · `Green` ×930 · `Blue` ×792 · `Pink` ×756 · `Multicolor` ×739 · `Black` ×544 · `Yellow` ×515 · `Gold` ×475 · `Purple` ×420 · `Orange` ×410 · `Brown` ×362 · `Silver` ×253 · `Clear` ×130 · `Grey` ×100 · `No Color` ×41 · `Original Version` ×40 · `Natural` ×32 · `May Vary` ×20 · `Basic` ×18 · `Pastel` ×13 · `Colorful` ×11 · `Stainless Steel` ×11 · `Wood` ×11 · `Without Vase` ×8 · `Caramel` ×8 · `Crayfish` ×8 · `With Vase` ×8 · `Limited Edition` ×7 · `Mixed Colors` ×7 · `Grape` ×6 · `Mixed` ×6 · `6 Cell` ×6 · `One Color` ×5 · `Muticolor` ×5 · `Cherry` ×5 · `Jade` ×4 · `Raspberry` ×4 · `Random` ×3

### `hasMaterial` — 482 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 57%**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Organic` ×998 · `Natural` ×859 · `Paper` ×846 · `Gluten Free` ×685 · `Plastic` ×685 · `Metal` ×363 · `GMO Free` ×326 · `Glass` ×317 · `Vegan` ×294 · `Wood` ×183

Liste complète : `listes/Grocery_and_Gourmet_Food.txt`.

*F3 hapax* — exemples :

- `Egg Free`
- `Free of Added Sugar`
- `Artificial Colors Free`
- `6-Pack of Capsules`
- `Artificial Sweetener Free`
- `Organic Free`
- `Salsa`
- `GMO Free RAW`

### `hasCaffeineContent` — 9 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Caffeinated` ×6098 · `Decaffeinated` ×1076 · `High_caffeine` ×421 · `Medium_caffeine` ×165 · `Caffeine Free` ×90 · `Low_caffeine` ×15 · `Half Caffeinated` ×11 · `Regular` ×10 · `Caffeinated Ounces` ×8

### `hasSpecialFeature` — 231 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Fresh Flowers` ×736 · `Perfect Gift` ×350 · `Cold Pressed` ×304 · `Gluten Free` ×147 · `Decor` ×147 · `Lightweight` ×132 · `Low Carb` ×119 · `Baking` ×117 · `Cooking` ×114 · `Organic` ×109

Liste complète : `listes/Grocery_and_Gourmet_Food.txt`.

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×5345

### `hasAllergenInformation` — 35 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Gluten Free` ×594 · `Wheat` ×402 · `Milk` ×321 · `Dairy Free` ×277 · `Eggs` ×271 · `Soy` ×269 · `Dairy` ×214 · `Tree Nuts` ×184 · `Gluten` ×146 · `Peanuts` ×126 · `Fish` ×109 · `Non-GMO` ×76 · `Soy Free` ×74 · `Lactose Free` ×67 · `Peanut Free` ×57 · `Egg Free` ×40 · `Sesame Seeds` ×40 · `Almonds` ×39 · `Shellfish` ×35 · `Preservative-Free` ×35 · `Nut Free` ×29 · `Tree Nut Free` ×21 · `Allergen-Free` ×19 · `Abalone Free` ×18 · `Fat-Free` ×17 · `Pistachio Nuts` ×14 · `Walnut` ×14 · `Hazelnuts` ×13 · `Pecan Nuts` ×12 · `Yam Free` ×12 · `Cashews` ×11 · `Nut` ×10 · `Tree Nuts May Contain` ×7 · `Wheat, Oat` ×5 · `Gelatin Free` ×5

*F6 separateurs* — exemples :

- `Wheat, Oat`

### `hasCareInstruction` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Water` ×477 · `Hand Wash Only` ×284 · `Machine Wash` ×82 · `Hand Wash` ×67 · `Wipe with Dry Cloth` ×33 · `Dishwasher Safe` ×29 · `Iron` ×24 · `WATER ONLY` ×23 · `Well-drained` ×22 · `Mild` ×19 · `Keep Evenly Moist` ×18 · `Moist` ×14

### `hasReusability` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×296 · `Reusable` ×124 · `Resealable` ×2 · `Reusable,resealable` ×1

### `hasMountingType` — 9 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Wall Mount` ×37 · `Tabletop` ×34 · `Adhesive` ×20 · `Window Mount, Floor Standing, Tabletop` ×15 · `Hanging` ×13 · `Freestanding` ×8 · `Tree Mount` ×7 · `Tabletop Mount` ×5 · `Floor Mount` ×5

*F6 separateurs* — exemples :

- `Window Mount, Floor Standing, Tabletop`

### `hasClosureType` — 9 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Zipper` ×66 · `Pull On` ×14 · `Snap` ×12 · `Drawstring` ×8 · `Button` ×5 · `Twist Tie` ×5 · `Langria Topper` ×5 · `Screw` ×5 · `Flip Top` ×5

### `hasIncludedComponent` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Banner` ×55 · `Lid` ×49

### `hasFinish` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Polished` ×21 · `Painted` ×21 · `Natural` ×13 · `Matte` ×12 · `Glossy` ×7 · `Gold` ×5 · `Metallic` ×5 · `Powder Coated` ×5

### `hasPowerSource` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Battery Powered` ×37 · `Corded Electric` ×23

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×8

### `hasLoadCategory` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC02-Very Light` ×2 · `LC03-Light` ×2 · `LC08-Heavy` ×1 · `LC01-Ultra Light` ×1 · `LC11-Ultra Heavy` ×1

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×6

### `hasBladeLengthCategory` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL02-Very Short` ×1

