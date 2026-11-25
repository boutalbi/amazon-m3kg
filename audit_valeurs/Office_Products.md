# Office Products — vocabulaire des relations

37 relations, 7967374 triplets, 76152 valeurs distinctes au total. **23 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 2 932 684 | 356 | 752 | 11% | 0.00 | F1 ouverte |
| `hasMainCategory` | 683 222 | 37 | 30 | 3% | 0.00 | F6 separateurs 12 |
| `hasBrand` | 613 156 | 29 951 | 23842 | 0% | 0.05 | F1 ouverte, F6 separateurs 375 |
| `hasWeightCategory` | 590 147 | 15 | 29 | 0% | 0.00 | — |
| `hasMaterial` | 423 677 | 6 459 | 3654 | 70% | 0.02 | F1 ouverte, F3 hapax 70%, F7 numeriques 1956, F9 artefacts 2 |
| `hasColor` | 393 414 | 1 713 | 915 | 0% | 0.00 | F1 ouverte, F7 numeriques 217 |
| `hasVolumeCategory` | 329 848 | 15 | 21 | 0% | 0.00 | — |
| `hasPriceRange` | 281 882 | 6 | 7 | 0% | 0.00 | — |
| `hasPackSize` | 279 891 | 5 | 9 | 0% | 0.00 | — |
| `hasStyle` | 208 342 | 1 131 | 887 | 1% | 0.01 | F1 ouverte |
| `hasSize` | 194 781 | 32 919 | 16172 | 73% | 0.17 | F1 ouverte, F3 hapax 73%, F6 separateurs 749, F9 artefacts 1 |
| `hasSpecialFeature` | 156 719 | 1 045 | 1159 | 2% | 0.01 | F1 ouverte, F9 artefacts 1 |
| `hasTargetAudience` | 134 166 | 12 | 13 | 0% | 0.00 | — |
| `hasInkColor` | 107 945 | 216 | — | 7% | 0.00 | F1 ouverte, F6 separateurs 35, F7 numeriques 19 |
| `hasClosureType` | 79 278 | 145 | 133 | 1% | 0.00 | F1 ouverte, F6 separateurs 2 |
| `hasAgeRange` | 70 945 | 8 | 15 | 0% | 0.00 | — |
| `hasSheetSize` | 60 110 | 862 | — | 0% | 0.01 | F1 ouverte, F6 separateurs 60 |
| `hasMountingType` | 49 559 | 94 | 140 | 0% | 0.00 | F1 ouverte, F6 separateurs 2 |
| `hasItemForm` | 46 917 | 292 | 506 | 48% | 0.01 | F1 ouverte, F6 separateurs 52 |
| `hasPointType` | 45 800 | 161 | — | 0% | 0.00 | F1 ouverte, F6 separateurs 4, F7 numeriques 9 |
| `hasCompatibleDevice` | 39 367 | 65 | 138 | 0% | 0.00 | F1 ouverte, F6 separateurs 8 |
| `hasBinding` | 37 241 | 39 | — | 0% | 0.00 | F6 separateurs 1 |
| `hasCoverMaterial` | 30 679 | 118 | — | 0% | 0.00 | F1 ouverte, F6 separateurs 60 |
| `hasFinish` | 30 526 | 154 | 133 | 0% | 0.01 | F1 ouverte |
| `hasCountryOfOrigin` | 29 898 | 39 | 44 | 0% | 0.00 | F6 separateurs 1 |
| `hasIncludedComponent` | 28 560 | 124 | 151 | 0% | 0.00 | F1 ouverte |
| `hasRuling` | 21 281 | 30 | — | 0% | 0.00 | F6 separateurs 1 |
| `hasPaperFinish` | 20 646 | 41 | — | 0% | 0.00 | F6 separateurs 20 |
| `hasCareInstruction` | 11 870 | 24 | 25 | 0% | 0.00 | — |
| `hasPowerSource` | 11 602 | 34 | 29 | 9% | 0.00 | F6 separateurs 2 |
| `hasLoadCategory` | 8 570 | 12 | 27 | 0% | 0.00 | — |
| `hasReusability` | 5 475 | 9 | 11 | 22% | 0.00 | — |
| `hasAvailabilityStatus` | 5 141 | 1 | 1 | 0% | 0.00 | — |
| `hasCapacityCategory` | 3 446 | 10 | 7 | 0% | 0.00 | — |
| `hasBatteryInclusion` | 278 | 1 | 1 | 0% | 0.00 | — |
| `hasBatteryRequirement` | 276 | 1 | 1 | 0% | 0.00 | — |
| `hasBladeLengthCategory` | 35 | 8 | 5 | 25% | 0.23 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasSpecialFeature` ↔ `hasStyle` | 146 | `Adjustable`, `Apple`, `Automatic`, `Ballpoint`, `Birthday`, `Black` |
| `hasPointType` ↔ `hasStyle` | 40 | `Ball`, `Ball Point`, `Ballpoint`, `Blue`, `Chisel`, `Chisel Tip` |
| `hasFinish` ↔ `hasStyle` | 38 | `Adhesive`, `Aluminum`, `Antique`, `Bamboo`, `Black`, `Blue` |
| `hasFinish` ↔ `hasSpecialFeature` | 30 | `Black`, `Ceramic`, `Clear`, `Embossed`, `Ergonomic`, `Fabric` |
| `hasItemForm` ↔ `hasStyle` | 30 | `Ball`, `Book`, `Bottle`, `Box`, `Classical`, `Crystal` |
| `hasIncludedComponent` ↔ `hasSpecialFeature` | 29 | `Armrest`, `Black`, `Cabinet`, `Cable Management Tray`, `Caster`, `Casters` |
| `hasInkColor` ↔ `hasStyle` | 28 | `2 Pack`, `4 Pack`, `Black`, `Blue`, `Brown`, `Clear` |
| `hasFinish` ↔ `hasInkColor` | 23 | `Black`, `Blue`, `Bronze`, `Brown`, `Cherry`, `Chrome` |
| `hasIncludedComponent` ↔ `hasStyle` | 23 | `Battery`, `Black`, `Box`, `Business Card Holder`, `Chair`, `Cushion` |
| `hasCategory` ↔ `hasSpecialFeature` | 22 | `Business`, `Casters`, `Copy`, `Crafts`, `Education`, `Electric` |
| `hasCategory` ↔ `hasStyle` | 21 | `Basic`, `Book`, `Boxes`, `Business`, `Classroom Decorations`, `Education` |
| `hasClosureType` ↔ `hasStyle` | 21 | `Adhesive`, `Adjustable`, `Ball`, `Clip`, `Elastic`, `Envelope` |
| `hasPointType` ↔ `hasSpecialFeature` | 20 | `Ballpoint`, `Brush`, `Brush Tip`, `Clear`, `Cute`, `Fine` |
| `hasRuling` ↔ `hasStyle` | 17 | `Black`, `Blue`, `College`, `College Ruled`, `Dotted`, `Graph Ruled` |
| `hasCoverMaterial` ↔ `hasFinish` | 16 | `Acrylic`, `Aluminum`, `Fabric`, `Faux Leather`, `Glass`, `Laminate` |
| `hasItemForm` ↔ `hasSpecialFeature` | 16 | `Bar`, `Clean`, `Color`, `Digital`, `Elastic`, `Foam` |
| `hasSheetSize` ↔ `hasStyle` | 16 | `1 Pack`, `A4`, `A5`, `A6`, `Executive`, `Large` |
| `hasClosureType` ↔ `hasSpecialFeature` | 15 | `Adjustable`, `Bifold`, `Elastic`, `Flip Top`, `Fold`, `Foldable` |
| `hasCoverMaterial` ↔ `hasStyle` | 15 | `Aluminum`, `Bonded Leather`, `Canvas`, `Fabric`, `Flexible`, `Hard Cover` |
| `hasMountingType` ↔ `hasStyle` | 12 | `Adhesive`, `Cart`, `Desk`, `Foldable`, `Hanging`, `Magnetic` |
| `hasCompatibleDevice` ↔ `hasSpecialFeature` | 11 | `Camera`, `Desktop`, `Laptop`, `Phone`, `Printer`, `Scanner` |
| `hasCoverMaterial` ↔ `hasSpecialFeature` | 11 | `Fabric`, `Flexible`, `Glass`, `Hard Cover`, `Hardcover`, `Leather` |
| `hasBinding` ↔ `hasStyle` | 9 | `Hardcover`, `Home`, `Jewelry`, `Journal`, `Notebook`, `Spiral-bound` |
| `hasFinish` ↔ `hasPaperFinish` | 9 | `Coated`, `Embossed`, `Glossy`, `Matte`, `Metallic`, `Satin` |
| `hasMountingType` ↔ `hasSpecialFeature` | 9 | `Desk`, `Door`, `Foldable`, `Freestanding`, `Magnetic`, `Portable` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasColor` ↔ `hasInkColor` | 48 | **91 800** | 361 586 | 93 685 | `Black` 103453/41772 · `Blue` 42166/15150 · `Yellow` 11033/6836 · `Red` 18709/4344 |
| `hasCategory` ↔ `hasMaterial` | 15 | **83 027** | 369 345 | 106 484 | `Paper` 81754/103871 · `Card Stock` 40125/402 · `Tape` 15158/337 · `Chalk` 443/251 |
| `hasCoverMaterial` ↔ `hasMaterial` | 33 | **21 984** | 22 332 | 374 484 | `Paper` 12715/103871 · `Leather` 5169/20909 · `Plastic` 760/71699 · `Metal` 746/68983 |
| `hasColor` ↔ `hasStyle` | 292 | **5 751** | 365 182 | 109 269 | `Brass` 289/264 · `Floral` 224/1599 · `Gold` 9621/193 · `Colorful` 910/168 |
| `hasColor` ↔ `hasFinish` | 62 | **5 168** | 355 470 | 14 343 | `Black` 103453/1388 · `White` 46129/617 · `Gold` 9621/435 · `Wood` 345/351 |
| `hasFinish` ↔ `hasMaterial` | 71 | **4 437** | 17 239 | 363 784 | `Metal` 1154/68983 · `Wood` 351/21536 · `Nylon` 309/4108 · `Silver` 297/835 |
| `hasColor` ↔ `hasMaterial` | 125 | **3 814** | 346 933 | 305 113 | `Silver` 14253/835 · `Wood` 345/21536 · `Laminated` 287/273 · `Graphite` 201/575 |
| `hasMaterial` ↔ `hasSpecialFeature` | 95 | **3 593** | 332 108 | 42 929 | `Glass` 4824/830 · `Plastic` 71699/590 · `Metal` 68983/501 · `Wood` 21536/158 |
| `hasMaterial` ↔ `hasStyle` | 100 | **2 312** | 305 776 | 71 092 | `Gel` 2240/593 · `Gold` 176/193 · `Silver` 835/152 · `Marble` 141/136 |
| `hasBrand` ↔ `hasStyle` | 76 | **1 409** | 7 339 | 23 588 | `Arrow` 121/128 · `Star` 101/362 · `Durable` 92/1514 · `Unique` 76/995 |
| `hasColor` ↔ `hasSpecialFeature` | 65 | **1 383** | 170 403 | 9 422 | `Metallic` 418/211 · `Wood` 345/158 · `Laminated` 287/133 · `Color` 640/125 |
| `hasInkColor` ↔ `hasMaterial` | 35 | **1 367** | 93 595 | 76 332 | `Silver` 2634/835 · `Gold` 3051/176 · `White` 4206/31 · `Graphite` 30/575 |

## Le vocabulaire, relation par relation

### `hasCategory` — 356 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Office` ×496973 · `School Supplies` ×496973 · `Office Electronics` ×92013 · `Paper` ×81754 · `Accessories` ×78614 · `Writing` ×69921 · `Correction Supplies` ×69916 · `Desk Accessories` ×66229 · `Workspace Organizers` ×66219 · `Printers` ×65921

Liste complète : `listes/Office_Products.txt`.

### `hasMainCategory` — 37 valeurs distinctes

**Drapeaux : F6 separateurs 12**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Office Products` ×495146 · `Amazon Home` ×48474 · `All Electronics` ×47128 · `Tools & Home Improvement` ×18922 · `Industrial & Scientific` ×18829 · `Computers` ×12176 · `Books` ×7071 · `Toys & Games` ×6924 · `Arts, Crafts & Sewing` ×6856 · `AMAZON FASHION` ×6809 · `Health & Personal Care` ×4465 · `Sports & Outdoors` ×2261 · `Cell Phones & Accessories` ×1762 · `All Beauty` ×963 · `Camera & Photo` ×818 · `Automotive` ×807 · `Home Audio & Theater` ×737 · `Baby` ×724 · `Pet Supplies` ×584 · `Musical Instruments` ×482 · `Digital Music` ×220 · `Grocery` ×147 · `Movies & TV` ×137 · `Software` ×136 · `Buy a Kindle` ×123 · `Portable Audio & Accessories` ×111 · `Handmade` ×108 · `Video Games` ×86 · `Collectible Coins` ×60 · `Car Electronics` ×37 · `Gift Cards` ×34 · `Entertainment` ×24 · `GPS & Navigation` ×18 · `Appliances` ×16 · `Premium Beauty` ×14 · `Amazon Devices` ×12 · `Amazon Fire TV` ×1

*F6 separateurs* — exemples :

- `Tools & Home Improvement`
- `Industrial & Scientific`
- `Toys & Games`
- `Arts, Crafts & Sewing`
- `Health & Personal Care`
- `Camera & Photo`
- `Sports & Outdoors`
- `Cell Phones & Accessories`

### `hasBrand` — 29 951 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 375**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `HP` ×4452 · `AT-A-GLANCE` ×4439 · `PILOT` ×4146 · `3dRose` ×3204 · `AVERY` ×3198 · `LD Products` ×3023 · `Hallmark` ×3010 · `Canon` ×2605 · `GRAPHICS & MORE` ×2545 · `Outus` ×2436

Liste complète : `listes/Office_Products.txt`.

*F6 separateurs* — exemples :

- `Accent Printing & Signs`
- `Greg & Steve Productions`
- `Desktop Publishing Supplies, Inc`
- `GRAPHICS & MORE`
- `Crane & Co`
- `G.T. Luscombe Company, Inc`
- `ABC PACK & SUPPLY`
- `Handmade in KS, USA by Conquest of Happiness ®`

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W06-Light Plus` ×95836 · `W05-Light` ×88786 · `W04-Very Light` ×64160 · `W07-Light Medium` ×53819 · `W03-Ultra Light` ×50978 · `W08-Medium` ×39830 · `W02-Feather` ×39652 · `W01-Micro` ×31687 · `W09-Medium Plus` ×25930 · `W10-Medium Heavy` ×25647 · `W11-Heavy` ×23141 · `W15-Extreme` ×16136 · `W12-Heavy Plus` ×15316 · `W13-Very Heavy` ×11233 · `W14-Ultra Heavy` ×7996

### `hasMaterial` — 6 459 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 70%, F7 numeriques 1956, F9 artefacts 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Paper` ×103871 · `Plastic` ×71699 · `Metal` ×68983 · `Rubber` ×28660 · `Polyester` ×25870 · `Wood` ×21536 · `Leather` ×20909 · `Vinyl` ×9058 · `Glass` ×4824 · `Cardstock` ×4339

Liste complète : `listes/Office_Products.txt`.

*F3 hapax* — exemples :

- `Rigid 2 Piece Box`
- `African Mahogany`
- `True Mahogany`
- `769`
- `Cellulose Nanofiber Gel`
- `2248`
- `Hello Kitty`
- `0.24" Width X 108Ft Long`

*F7 numeriques* — exemples :

- `769`
- `2248`
- `227`
- `4303`
- `22006`
- `8336`
- `5244`
- `6156`

*F9 artefacts* — exemples :

- `🔥 7-15 Days Delivery`
- `🐇🐇🐇Easter Gift for Kids`

### `hasColor` — 1 713 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 217**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Black` ×103453 · `White` ×46129 · `Blue` ×42166 · `Multicolor` ×26645 · `Red` ×18709 · `Clear` ×16491 · `Pink` ×16064 · `Brown` ×15237 · `Silver` ×14253 · `Green` ×14026

Liste complète : `listes/Office_Products.txt`.

*F7 numeriques* — exemples :

- `30-pack`
- `6 Cards`
- `6-count`
- `5.2 Ppm`
- `1c`
- `1m`
- `1xcolor`
- `28lb`

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S06-Small Plus` ×51562 · `S05-Small` ×47139 · `S07-Small Medium` ×46930 · `S08-Medium` ×44572 · `S09-Medium Plus` ×21125 · `S04-Very Small` ×20125 · `S02-Tiny` ×19274 · `S03-Mini` ×17526 · `S10-Medium Large` ×17135 · `S11-Large` ×14855 · `S01-Micro` ×9631 · `S12-Large Plus` ×6939 · `S13-Very Large` ×4821 · `S15-Massive` ×4307 · `S14-Extra Large` ×3907

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×115612 · `0-10` ×78636 · `25-50` ×45781 · `50-100` ×20998 · `100-250` ×13550 · `250+` ×7305

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×179384 · `Bulk (13+)` ×45154 · `7-12 Pack` ×18977 · `2-3 Pack` ×18380 · `4-6 Pack` ×17996

### `hasStyle` — 1 131 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Rectangular` ×47072 · `Modern` ×16289 · `Round` ×11875 · `Book` ×6979 · `Solid` ×6638 · `Christmas` ×6504 · `Birthday` ×6338 · `Square` ×6078 · `Classic` ×4690 · `Thank You` ×2896

Liste complète : `listes/Office_Products.txt`.

### `hasSize` — 32 919 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 73%, F6 separateurs 749, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `One Size` ×9606 · `1 count (pack of 1)` ×8300 · `L` ×6932 · `S` ×6850 · `M` ×4720 · `21.6 x 27.9 cm` ×3258 · `30.5 x 30.5 cm` ×3005 · `1 pack` ×2623 · `12 count (pack of 1)` ×2481 · `30.5 x 61 cm` ×1695

Liste complète : `listes/Office_Products.txt`.

*F3 hapax* — exemples :

- `19.8 x 10.2 cm`
- `2 stamps + 3 refills`
- `18"d x 24"w shelves`
- `5.9 x 3.9 x 0.1 cm`
- `10.2 x 45.7 x 27.9 cm`
- `1004 cm`
- `31 x 31 x 45 cm`
- `43.2 x 29.2 x 9.9 cm`

*F6 separateurs* — exemples :

- `1 ream | 500 sheets`
- `letter, a4`
- `small, standard`
- `4"x7"|25pcs`
- `large, 2.00 inch, 6 pack`
- `11 inches & above`
- `extended xx-large, large`
- `vertical, left corner`

*F9 artefacts* — exemples :

- `🌟 improved version 2021`

### `hasSpecialFeature` — 1 045 valeurs distinctes

**Drapeaux : F1 ouverte, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `High Yield` ×10730 · `Portable` ×8310 · `Waterproof` ×7594 · `Non Slip` ×7490 · `Lightweight` ×7318 · `Durable` ×6333 · `Soft Cover` ×5283 · `Adjustable` ×4745 · `Ergonomic` ×4594 · `Retractable` ×4411

Liste complète : `listes/Office_Products.txt`.

*F9 artefacts* — exemples :

- `📞5 Years Warranty`

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×38797 · `Unisex` ×23314 · `Kids` ×21513 · `Women` ×20675 · `Men` ×13107 · `Girls` ×6231 · `Baby` ×2895 · `Boys` ×2704 · `Pets` ×1873 · `Teen` ×1515 · `Toddler` ×1033 · `Seniors` ×509

### `hasInkColor` — 216 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 35, F7 numeriques 19**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Black` ×41772 · `Blue` ×15150 · `Yellow` ×6836 · `Cyan` ×6796 · `Red` ×4344 · `Multicolor` ×4240 · `White` ×4206 · `Pink` ×3393 · `Gold` ×3051 · `Silver` ×2634

Liste complète : `listes/Office_Products.txt`.

*F6 separateurs* — exemples :

- `Black, Cyan, Magenta, Yellow`
- `Cyan, Magenta, Yellow`
- `2 Black, 2 Cyan, 2 Magenta, 2 Yellow`
- `1 Black, 1 Cyan, 1 Magenta, 1 Yellow`
- `2 Black, 1 Cyan, 1 Magenta, 1 Yellow`
- `4Black, 2Cyan, 2Magenta, 2Yellow`
- `Red, Pink, Baby Pink, Orange, Apricot Orange, Green, Light Blue, Blue, Blue-black, Violet, Brown, BlackRed, Pink, Baby Pink, Orange, Apricot Orange, Green, Ligh`
- `PGBK, Black, Cyan, Magenta, Yellow, Gray`

*F7 numeriques* — exemples :

- `1Set`
- `4 Black`
- `1 Black`
- `2 Black`
- `3 Black`
- `3 Color`
- `4 PK`
- `2Black`

### `hasClosureType` — 145 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Snap` ×21428 · `Retractable` ×11308 · `Self-seal` ×9688 · `Clip` ×6335 · `Zipper` ×5265 · `Twist` ×4057 · `Gummed` ×3025 · `Pull On` ×2380 · `Button` ×1811 · `Buckle` ×1435

Liste complète : `listes/Office_Products.txt`.

*F6 separateurs* — exemples :

- `Self-seal, Gummed, Peel and Seal`
- `Button & String`

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×56944 · `School Age` ×8290 · `Preschool` ×1975 · `Teen` ×1417 · `Toddler` ×767 · `Infant` ×740 · `Preteen` ×665 · `Newborn` ×147

### `hasSheetSize` — 862 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 60**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Letter` ×6512 · `A5` ×3884 · `8.5-x-11-inch` ×3640 · `4-x-6-inch` ×3119 · `5-x-7-inch` ×2686 · `A4` ×2575 · `8.5-x-11-inch Inches` ×2518 · `Letter, A4` ×2018 · `A6` ×1955 · `5-x-8-inch inches` ×1699

Liste complète : `listes/Office_Products.txt`.

*F6 separateurs* — exemples :

- `Letter, A4`
- `Letter, Legal`
- `B4, A3, B5, A4, B6, A5, A6`
- `A4, A5`
- `Letter, A4, Legal`
- `A5, A6`
- `8.5 x 11, Letter Size`
- `4.25-x-5.5-inch, 8.5-x-11-inch`

### `hasMountingType` — 94 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Wall Mount` ×18232 · `Tabletop Mount` ×6572 · `Floor Mount` ×5804 · `Tabletop` ×3934 · `Door Mount` ×3096 · `Adhesive` ×2562 · `Freestanding` ×1878 · `Floor` ×1246 · `Stem Mount` ×816 · `Countertop` ×551

Liste complète : `listes/Office_Products.txt`.

*F6 separateurs* — exemples :

- `Wheel, Freestanding`
- `Inside Mount / Outside Mount`

### `hasItemForm` — 292 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 52**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Wall Calendar` ×11938 · `Organizer` ×8796 · `Day to Day Calendar` ×5283 · `Notebook` ×4599 · `Standard Packaging` ×3882 · `Desk Calendar` ×2694 · `Student Calendar` ×1189 · `Sheet` ×958 · `Color` ×923 · `18-month Calendar` ×633

Liste complète : `listes/Office_Products.txt`.

*F6 separateurs* — exemples :

- `DVD-ROM, DVD Region`
- `Blu-ray, Import`
- `Black & White`
- `Coloring Book, Adult`
- `Blu-ray, Import, Widescreen`
- `Blu-ray, Director's Cut`
- `Complete, Ultraviolet`
- `DVD, Blu-ray`

### `hasPointType` — 161 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 4, F7 numeriques 9**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Fine` ×15253 · `Medium` ×14183 · `Chisel` ×2808 · `Broad` ×2569 · `Bold` ×2143 · `Extra Fine` ×1892 · `Metal` ×708 · `Thick` ×604 · `Ultra Fine` ×513 · `Micro` ×442

Liste complète : `listes/Office_Products.txt`.

*F6 separateurs* — exemples :

- `Bullet, Metal`
- `Metal, Bullet`
- `Metal, Chisel`
- `Metal, Needle`

*F7 numeriques* — exemples :

- `5mm`
- `0.38mm`
- `0.7 Mm`
- `0.5mm`
- `7mm`
- `0.7mm`
- `1.0mm`
- `1.0 Mm`

### `hasCompatibleDevice` — 65 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 8**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Printer` ×32882 · `Laptop` ×990 · `Desktop` ×934 · `Printers` ×578 · `Laptops` ×520 · `Smartphones` ×452 · `Smartphone` ×445 · `Tablet` ×341 · `Keyboard` ×319 · `Tablets` ×247

Liste complète : `listes/Office_Products.txt`.

*F6 separateurs* — exemples :

- `Smartphones, PC`
- `PC, Laptops`
- `Laptop, PC`
- `PC, Camera`
- `PIXMA IP100, PIXMA IP110`
- `Laptop, POS, Tablet`
- `HL & MFC Printers`
- `Scanner, PC`

### `hasBinding` — 39 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Office Product` ×22784 · `Unknown Binding` ×6701 · `Hardcover` ×1862 · `Calendar` ×1140 · `Spiral-bound` ×1045 · `Kitchen` ×835 · `Notebook` ×285 · `Organizer` ×264 · `Misc` ×257 · `Hardcover-spiral` ×245 · `Toy` ×238 · `Diary` ×221 · `Paperback` ×207 · `Ring-bound` ×159 · `Accessory` ×157 · `Journal` ×99 · `Leather Bound` ×90 · `Product Bundle` ×70 · `Flexibound` ×66 · `Stationery` ×60 · `Electronics` ×59 · `Apparel` ×55 · `Sports` ×45 · `Health and Beauty` ×44 · `Case` ×38 · `Thread Bound` ×34 · `Loose Leaf` ×31 · `Unbound` ×26 · `Home` ×21 · `Baby Product` ×20 · `Personal Computers` ×12 · `Cards` ×12 · `Misc. Supplies` ×12 · `Staple Bound` ×10 · `Tools & Home Improvement` ×10 · `Jewelry` ×8 · `Poster` ×8 · `Shoes` ×6 · `Imitation Leather` ×5

*F6 separateurs* — exemples :

- `Tools & Home Improvement`

### `hasCoverMaterial` — 118 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 60**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Paper` ×12715 · `Leather` ×5169 · `Faux Leather` ×3283 · `Cardboard` ×767 · `Plastic` ×760 · `Metal` ×746 · `Vinyl` ×697 · `Paper, Leather` ×637 · `Polyester` ×473 · `Poly` ×384

Liste complète : `listes/Office_Products.txt`.

*F6 separateurs* — exemples :

- `Metal, Paper`
- `Paper, Card Board`
- `Paper, Leather, Faux Leather, Polyvinyl Chloride`
- `Cardboard;paper`
- `Paper, Leather`
- `Leather, Cotton`
- `Polyurethane, Paper, Faux Leather`
- `Linen, Leather, Cotton`

### `hasFinish` — 154 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Adhesive` ×7396 · `Powder Coated` ×3582 · `Polished` ×3004 · `Painted` ×1629 · `Black` ×1388 · `Metal` ×1154 · `Laminated` ×1021 · `Brushed` ×960 · `Matte` ×942 · `Glossy` ×724

Liste complète : `listes/Office_Products.txt`.

### `hasCountryOfOrigin` — 39 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `China` ×20203 · `USA` ×6814 · `Taiwan` ×675 · `Japan` ×246 · `India` ×190 · `Brazil` ×180 · `Vietnam` ×179 · `Mexico` ×178 · `United Kingdom` ×161 · `Malaysia` ×128 · `Canada` ×118 · `Germany` ×84 · `Thailand` ×76 · `Korea, Republic Of` ×73 · `Indonesia` ×72 · `Hong Kong` ×70 · `Philippines` ×53 · `Switzerland` ×48 · `Italy` ×47 · `Spain` ×44 · `Turkey` ×31 · `Guatemala` ×24 · `Colombia` ×23 · `Pakistan` ×20 · `Israel` ×17 · `France` ×17 · `El Salvador` ×16 · `Poland` ×15 · `Austria` ×14 · `Ukraine` ×13 · `New Zealand` ×12 · `Singapore` ×11 · `Portugal` ×9 · `Egypt` ×7 · `Denmark` ×7 · `Greece` ×7 · `Netherlands` ×6 · `Belgium` ×5 · `Sweden` ×5

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasIncludedComponent` — 124 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Toner Cartridge` ×11725 · `Envelop` ×2313 · `Marker` ×1777 · `Shelves` ×1714 · `Magnet` ×1587 · `Duster` ×1017 · `Caster` ×934 · `User Manual` ×650 · `Keys` ×426 · `Hardware` ×295

Liste complète : `listes/Office_Products.txt`.

### `hasRuling` — 30 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Plain` ×8743 · `Ruled` ×5961 · `Squared` ×2705 · `Dotted` ×1534 · `College` ×1506 · `Legal` ×418 · `Narrow` ×114 · `Variety Pack` ×37 · `Gregg` ×31 · `Unruled` ×29 · `Wide` ×19 · `Special` ×17 · `Specialized` ×17 · `No Appointment Times` ×16 · `Lined` ×14 · `Blue` ×13 · `Record` ×13 · `Graph Ruled` ×13 · `Graph` ×12 · `Black` ×11 · `Unit` ×8 · `Quadrille` ×7 · `Legal/Wide` ×6 · `Ruled, Dotted` ×6 · `8 AM to 6 PM` ×6 · `Project` ×5 · `Handmade Paper` ×5 · `Purple` ×5 · `Law` ×5 · `College Ruled` ×5

*F6 separateurs* — exemples :

- `Ruled, Dotted`

### `hasPaperFinish` — 41 valeurs distinctes

**Drapeaux : F6 separateurs 20**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Matte` ×5147 · `Smooth` ×4336 · `Glossy` ×4119 · `Coated` ×1800 · `Uncoated` ×1443 · `Satin` ×422 · `Ultra Smooth` ×356 · `Embossed` ×318 · `Wove` ×314 · `Semi-Gloss` ×274 · `Metallic` ×256 · `High Gloss` ×255 · `Premium Matte` ×216 · `Watercolor` ×216 · `Texture Laid` ×190 · `Specially Coated` ×166 · `Translucent` ×149 · `Premium Glossy` ×135 · `Smooth, Matte` ×77 · `Glossy, Smooth` ×67 · `Glossy, Matte` ×62 · `Soft Gloss` ×54 · `Tracing` ×44 · `Coated, Glossy` ×35 · `Satin, Smooth` ×31 · `Coated, Matte` ×28 · `Coated, Smooth` ×19 · `Smooth, Translucent` ×16 · `Glossy, Smooth, Matte` ×13 · `Glossy, High Gloss` ×13 · `Mirror Coated` ×9 · `Coated, Smooth, Matte` ×9 · `Coated, Satin` ×8 · `Coated, Glossy, Smooth` ×7 · `Glossy, Premium Glossy` ×7 · `Glossy, Translucent` ×7 · `Coated, Metallic` ×7 · `Coated, Semi-Gloss` ×6 · `Glossy, Smooth, High Gloss` ×5 · `Ultra Smooth, Smooth` ×5 · `Matte, Translucent` ×5

*F6 separateurs* — exemples :

- `Coated, Glossy`
- `Satin, Smooth`
- `Smooth, Matte`
- `Glossy, Smooth`
- `Coated, Glossy, Smooth`
- `Coated, Matte`
- `Glossy, Smooth, Matte`
- `Glossy, Smooth, High Gloss`

### `hasCareInstruction` — 24 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash` ×2350 · `Wipe with Dry Cloth` ×2267 · `Hand Wash Only` ×2172 · `Machine Wash` ×1816 · `Wipe with Damp Cloth` ×1766 · `Wipe Clean` ×363 · `Wet Wipe Clean` ×230 · `Spot Clean` ×210 · `Dry Cloth Clean` ×133 · `Washable at 30°C` ×115 · `Water` ×114 · `Hang It` ×82 · `Dry Clean` ×44 · `WN-Water and Neutral Detergent` ×41 · `Iron` ×22 · `Dry Clean Only` ×20 · `Dishwasher Safe` ×20 · `W-Water Based Cleaner` ×17 · `Damp Cloth` ×17 · `Wipe with Shelves` ×17 · `DC-Damp Cloth` ×16 · `Polyester` ×15 · `擦拭清洁` ×13 · `Wipe with Dagger` ×10

### `hasPowerSource` — 34 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Corded Electric` ×5030 · `Battery Powered` ×4189 · `Manual` ×1135 · `Solar Powered` ×654 · `Usb Cable` ×187 · `Handheld` ×58 · `Adapter` ×50 · `Powersource` ×34 · `Power Adapter` ×32 · `USB` ×26 · `Telephone Line Powered` ×23 · `Ac Supply` ×20 · `Adaptor` ×15 · `Air-powered` ×14 · `Handset` ×14 · `Hand` ×12 · `Crank` ×10 · `Plug-and-play` ×10 · `Hybrid (solar/battery)` ×10 · `Battery Powered,rechargeable` ×9 · `Poe` ×8 · `Cordless Handset` ×8 · `Phone Line` ×8 · `电池供电` ×7 · `Handset Landline` ×6 · `Battery Powered,corded Electric,rechargeable` ×6 · `Line Powered` ×6 · `Usb Wired` ×6 · `Corded Electric - Us Plug 120v 60hz` ×5 · `Unknow` ×5 · `Solar, Battery` ×2 · `Battery/solar` ×1 · `Solar, Battery Powered` ×1 · `AC/DC` ×1

*F6 separateurs* — exemples :

- `Solar, Battery Powered`
- `Solar, Battery`

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC09-Heavy Plus` ×1696 · `LC08-Heavy` ×1544 · `LC10-Very Heavy` ×923 · `LC04-Light Medium` ×645 · `LC07-Medium Heavy` ×595 · `LC05-Medium` ×589 · `LC01-Ultra Light` ×575 · `LC03-Light` ×544 · `LC06-Medium Plus` ×519 · `LC11-Ultra Heavy` ×459 · `LC12-Industrial` ×245 · `LC02-Very Light` ×236

### `hasReusability` — 9 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×5026 · `Reusable` ×311 · `Rechargeable` ×121 · `Resealable` ×8 · `Zipper` ×3 · `Resealable,zipper` ×2 · `Resuable` ×2 · `Remanufactured` ×1 · `Attribute Value Not in Dropdown` ×1

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×5141

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP01-Tiny` ×1414 · `CAP10-Massive` ×849 · `CAP09-Extra Large` ×358 · `CAP02-Very Small` ×232 · `CAP03-Small` ×217 · `CAP08-Very Large` ×144 · `CAP05-Medium` ×113 · `CAP07-Large` ×50 · `CAP06-Medium Large` ×36 · `CAP04-Medium Small` ×33

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×278

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×276

### `hasBladeLengthCategory` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL08-Extra Long` ×11 · `BL05-Medium` ×6 · `BL06-Long` ×5 · `BL07-Very Long` ×5 · `BL04-Medium Short` ×4 · `BL03-Short` ×2 · `BL02-Very Short` ×1 · `BL01-Micro` ×1

