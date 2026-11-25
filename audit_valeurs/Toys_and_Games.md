# Toys and Games — vocabulaire des relations

37 relations, 8605683 triplets, 53626 valeurs distinctes au total. **20 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 2 622 490 | 839 | 687 | 15% | 0.00 | F1 ouverte |
| `hasMainCategory` | 868 914 | 38 | 33 | 5% | 0.00 | F6 separateurs 13 |
| `hasBrand` | 795 909 | 34 066 | 27163 | 0% | 0.04 | F1 ouverte, F6 separateurs 526, F8 casse 1, F9 artefacts 4 |
| `hasWeightCategory` | 769 455 | 15 | 33 | 0% | 0.00 | — |
| `hasAgeRange` | 611 557 | 8 | 43 | 0% | 0.00 | — |
| `hasVolumeCategory` | 492 350 | 15 | 26 | 0% | 0.00 | — |
| `hasTargetAudience` | 480 764 | 12 | 24 | 0% | 0.00 | — |
| `hasPriceRange` | 428 642 | 6 | 8 | 0% | 0.00 | — |
| `hasStyle` | 241 396 | 1 570 | 954 | 1% | 0.01 | F1 ouverte |
| `hasMaterial` | 227 589 | 3 422 | 2678 | 68% | 0.02 | F1 ouverte, F3 hapax 68%, F9 artefacts 7 |
| `hasPackSize` | 170 611 | 5 | 7 | 0% | 0.00 | — |
| `hasCharacter` | 164 743 | 788 | — | 0% | 0.00 | F1 ouverte, F6 separateurs 8 |
| `hasColor` | 142 025 | 528 | 586 | 0% | 0.00 | F1 ouverte, F7 numeriques 34 |
| `hasReleaseYear` | 132 626 | 66 | 41 | 33% | 0.00 | F1 ouverte |
| `hasCountryOfOrigin` | 91 041 | 64 | 77 | 0% | 0.00 | F1 ouverte, F6 separateurs 1 |
| `hasSize` | 50 884 | 10 302 | 8266 | 77% | 0.20 | F1 ouverte, F3 hapax 77%, F6 separateurs 154, F9 artefacts 3 |
| `hasSpecialFeature` | 46 297 | 704 | 608 | 2% | 0.02 | F1 ouverte |
| `hasRoomType` | 38 915 | 44 | 68 | 2% | 0.00 | F6 separateurs 5 |
| `hasIncludedComponent` | 34 386 | 214 | 158 | 0% | 0.01 | F1 ouverte |
| `hasPlayerCount` | 25 706 | 5 | — | 0% | 0.00 | — |
| `hasPuzzleType` | 23 841 | 12 | — | 0% | 0.00 | — |
| `hasSafetyWarning` | 20 428 | 6 | — | 0% | 0.00 | — |
| `hasLanguage` | 17 608 | 319 | 68 | 63% | 0.02 | F1 ouverte, F3 hapax 63%, F6 separateurs 284 |
| `hasAvailabilityStatus` | 16 388 | 1 | 2 | 0% | 0.00 | — |
| `hasEducationalObjective` | 15 869 | 74 | — | 1% | 0.00 | F1 ouverte, F6 separateurs 4 |
| `hasReusability` | 14 581 | 13 | 19 | 69% | 0.00 | — |
| `hasCareInstruction` | 12 950 | 32 | 26 | 0% | 0.00 | F6 separateurs 2 |
| `hasMountingType` | 9 727 | 63 | 60 | 0% | 0.01 | F1 ouverte, F6 separateurs 3 |
| `hasFinish` | 8 642 | 68 | 74 | 0% | 0.01 | F1 ouverte, F6 separateurs 1 |
| `hasItemForm` | 7 630 | 241 | 199 | 48% | 0.03 | F1 ouverte, F6 separateurs 13 |
| `hasClosureType` | 5 730 | 40 | 36 | 0% | 0.01 | F6 separateurs 1 |
| `hasPowerSource` | 4 205 | 15 | 18 | 0% | 0.00 | — |
| `hasLoadCategory` | 3 548 | 12 | 18 | 0% | 0.00 | — |
| `hasCapacityCategory` | 3 175 | 10 | 6 | 0% | 0.00 | — |
| `hasBatteryInclusion` | 3 094 | 1 | 3 | 0% | 0.00 | — |
| `hasBatteryRequirement` | 1 844 | 1 | 2 | 0% | 0.00 | — |
| `hasBladeLengthCategory` | 123 | 7 | 10 | 0% | 0.06 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasCharacter` ↔ `hasColor` | 161 | `Alphabet`, `American Flag`, `Animal`, `Animals`, `Astronaut`, `Aurora` |
| `hasCategory` ↔ `hasCharacter` | 65 | `Anatomy`, `Animals`, `Architecture`, `Astronomy`, `Baby`, `Bakugan` |
| `hasCharacter` ↔ `hasSpecialFeature` | 46 | `Beach`, `Birthday`, `Blue`, `Camping`, `Candy`, `Car` |
| `hasColor` ↔ `hasSpecialFeature` | 35 | `Beach`, `Birthday`, `Blue`, `Candy`, `Car`, `Ceramic` |
| `hasCategory` ↔ `hasSpecialFeature` | 29 | `Activity`, `Arts`, `Card Storage`, `Cards`, `Clothing`, `Crafts` |
| `hasIncludedComponent` ↔ `hasSpecialFeature` | 28 | `1 Instruction Guide`, `Arts`, `Basket`, `Blue`, `Camera`, `Cards` |
| `hasColor` ↔ `hasFinish` | 22 | `Antique`, `Black`, `Blue`, `Brass`, `Clear`, `Glitter` |
| `hasColor` ↔ `hasIncludedComponent` | 21 | `Balloon`, `Balloons`, `Banner`, `Black`, `Blue`, `Box` |
| `hasIncludedComponent` ↔ `hasItemForm` | 20 | `Bag`, `Ball`, `Balloons`, `Banner`, `Battery`, `Box` |
| `hasCategory` ↔ `hasIncludedComponent` | 19 | `Accessories`, `Arts`, `Balloons`, `Cards`, `Crafts`, `Cupcake Toppers` |
| `hasCharacter` ↔ `hasIncludedComponent` | 19 | `Balloon`, `Balloons`, `Blue`, `Card Game`, `Cards`, `Christmas Tree` |
| `hasCategory` ↔ `hasColor` | 18 | `Animals`, `Balloons`, `Basketball`, `Brass`, `Cars`, `Dinosaurs` |
| `hasRoomType` ↔ `hasSpecialFeature` | 13 | `Bathroom`, `Bathtub`, `Bedroom`, `Classroom`, `Garage`, `Garden` |
| `hasCharacter` ↔ `hasEducationalObjective` | 12 | `Adult`, `Collectable Game`, `History`, `Language`, `Learning`, `Movie` |
| `hasCharacter` ↔ `hasItemForm` | 12 | `Action Figure`, `Balloons`, `Butterfly`, `Car`, `Color`, `Frozen` |
| `hasCategory` ↔ `hasItemForm` | 11 | `Bags`, `Balloons`, `Balls`, `Cake`, `Chalk`, `Clay` |
| `hasColor` ↔ `hasItemForm` | 11 | `Balloons`, `Banner`, `Box`, `Butterfly`, `Car`, `Color` |
| `hasItemForm` ↔ `hasSpecialFeature` | 8 | `Car`, `Elastic`, `Flat`, `Paper`, `Pen`, `Pencil` |
| `hasCategory` ↔ `hasEducationalObjective` | 7 | `Creativity`, `Learning`, `Music`, `Play`, `Pretend Play`, `Reading` |
| `hasClosureType` ↔ `hasSpecialFeature` | 6 | `Clip`, `Elastic`, `Flip Top`, `Fold`, `Magnetic`, `Retractable` |
| `hasFinish` ↔ `hasIncludedComponent` | 6 | `Acrylic`, `Black`, `Blue`, `Glitter`, `Green`, `Plastic` |
| `hasFinish` ↔ `hasSpecialFeature` | 6 | `Blue`, `Glitter`, `Metallic`, `Non Stick`, `Plastic`, `Smooth` |
| `hasCharacter` ↔ `hasFinish` | 5 | `Blue`, `Glossy`, `Silver`, `Solid`, `Wood` |
| `hasCharacter` ↔ `hasRoomType` | 5 | `Baby`, `Garden`, `Kids`, `Kitchen`, `Vehicle` |
| `hasCharacter` ↔ `hasTargetAudience` | 5 | `Adult`, `Baby`, `Kids`, `Pets`, `Teen` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasCharacter` ↔ `hasStyle` | 539 | **137 357** | 156 964 | 203 680 | `Anime` 18224/18074 · `Animal` 8198/7717 · `Cartoon` 6766/9019 · `Number` 5309/5495 |
| `hasCategory` ↔ `hasStyle` | 89 | **10 985** | 839 843 | 19 585 | `Novelty` 38070/2232 · `Games` 100260/1839 · `Sports` 45073/1299 · `Animals` 1030/2557 |
| `hasBrand` ↔ `hasCharacter` | 182 | **7 020** | 39 147 | 51 092 | `Disney` 5085/1776 · `Pokemon` 8709/413 · `Marvel` 699/334 · `Dragon` 325/987 |
| `hasBrand` ↔ `hasStyle` | 190 | **6 954** | 55 524 | 60 860 | `Disney` 5085/1629 · `Unique` 1843/1292 · `Dragon` 325/689 · `Pokemon` 8709/289 |
| `hasSpecialFeature` ↔ `hasStyle` | 139 | **4 830** | 28 075 | 49 315 | `Portable` 2212/847 · `Party` 393/1218 · `Adjustable` 359/340 · `Outdoor` 309/281 |
| `hasColor` ↔ `hasStyle` | 238 | **4 469** | 133 299 | 86 617 | `Silver` 2586/606 · `Colorful` 1180/485 · `Wood` 142/222 · `Unicorn` 117/711 |
| `hasCategory` ↔ `hasMaterial` | 28 | **3 718** | 123 474 | 52 810 | `Wood` 1124/17459 · `Chalk` 653/498 · `Cards` 494/759 · `Clay` 689/379 |
| `hasIncludedComponent` ↔ `hasMaterial` | 41 | **2 676** | 16 010 | 99 019 | `Cards` 9950/759 · `Canvas` 434/1007 · `Diamond` 367/353 · `Magnet` 187/258 |
| `hasBrand` ↔ `hasCategory` | 45 | **2 119** | 62 935 | 687 729 | `Toys` 954/21069 · `Play` 407/1176 · `Party Supplies` 90/79971 · `Hasbro` 19881/75 |
| `hasMaterial` ↔ `hasStyle` | 110 | **1 870** | 40 913 | 13 883 | `Sand` 449/365 · `Wood` 17459/222 · `Silver` 188/606 · `Marble` 333/157 |
| `hasBrand` ↔ `hasCountryOfOrigin` | 9 | **1 585** | 1 585 | 84 822 | `USA` 1011/10750 · `China` 470/71266 · `Thailand` 36/266 · `Japan` 29/173 |
| `hasIncludedComponent` ↔ `hasStyle` | 45 | **1 516** | 15 447 | 6 439 | `Game` 145/2572 · `Sand` 115/365 · `Toy` 220/112 · `Magnet` 187/105 |
| `hasCharacter` ↔ `hasMaterial` | 46 | **1 276** | 12 904 | 20 347 | `Sand` 536/449 · `Wood` 227/17459 · `Silver` 415/188 · `Marble` 139/333 |
| `hasFinish` ↔ `hasMaterial` | 25 | **1 096** | 3 409 | 116 913 | `Metal` 420/22175 · `Plastic` 179/56294 · `Silver` 99/188 · `Gold` 98/119 |

## Le vocabulaire, relation par relation

### `hasCategory` — 839 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Accessories` ×139100 · `Preschool` ×136554 · `Pre-Kindergarten Toys` ×124836 · `Games` ×100260 · `Party Supplies` ×79971 · `Playsets` ×71135 · `Toy Figures` ×67947 · `Remote` ×66318 · `Parts` ×59193 · `App Controlled Vehicles` ×55581

Liste complète : `listes/Toys_and_Games.txt`.

### `hasMainCategory` — 38 valeurs distinctes

**Drapeaux : F6 separateurs 13**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Toys & Games` ×712307 · `Amazon Home` ×45461 · `AMAZON FASHION` ×23709 · `Sports & Outdoors` ×17540 · `Office Products` ×11932 · `Arts, Crafts & Sewing` ×9841 · `Industrial & Scientific` ×7034 · `Baby` ×6531 · `All Electronics` ×6100 · `Tools & Home Improvement` ×4888 · `Automotive` ×4737 · `Health & Personal Care` ×4021 · `Camera & Photo` ×3902 · `All Beauty` ×2220 · `Cell Phones & Accessories` ×1729 · `Musical Instruments` ×1597 · `Computers` ×1538 · `Pet Supplies` ×913 · `Video Games` ×735 · `Grocery` ×592 · `Home Audio & Theater` ×503 · `Car Electronics` ×407 · `Software` ×185 · `Collectible Coins` ×146 · `Entertainment` ×90 · `Handmade` ×61 · `Collectibles & Fine Art` ×50 · `Portable Audio & Accessories` ×34 · `Sports Collectibles` ×31 · `GPS & Navigation` ×26 · `Appliances` ×19 · `Buy a Kindle` ×16 · `Premium Beauty` ×5 · `Fine Art` ×5 · `Unique Finds` ×4 · `Movies & TV` ×3 · `Gift Cards` ×1 · `Amazon Devices` ×1

*F6 separateurs* — exemples :

- `Toys & Games`
- `Arts, Crafts & Sewing`
- `Industrial & Scientific`
- `Sports & Outdoors`
- `Camera & Photo`
- `Health & Personal Care`
- `Tools & Home Improvement`
- `Home Audio & Theater`

### `hasBrand` — 34 066 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 526, F8 casse 1, F9 artefacts 4**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Mattel` ×26163 · `Hasbro` ×19881 · `Funko` ×15853 · `LEGO` ×10702 · `Pokemon` ×8709 · `Magic The Gathering` ×7323 · `Yu-Gi-Oh!` ×6918 · `Fisher-Price` ×6229 · `Wizards of the Coast` ×5781 · `Konami` ×5755

Liste complète : `listes/Toys_and_Games.txt`.

*F6 separateurs* — exemples :

- `Aztec Imports, Inc`
- `Royal & Langnickel`
- `Exclusive Toy Products, Inc`
- `Melissa & Doug`
- `Thames & Kosmos`
- `Aurora World, Inc`
- `Mommy & Me Doll Collection`
- `KidsGive, LLC`

*F8 casse* — exemples :

- `Weiss Schwarz / Weiß Schwarz`

*F9 artefacts* — exemples :

- `Identity Games [www.identity games.com]`
- `www.AmericanArtClassics.com`
- `www.embellishmentworld.com`
- `www.RCjo.com`

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W05-Light` ×124516 · `W06-Light Plus` ×122733 · `W04-Very Light` ×86021 · `W07-Light Medium` ×80673 · `W08-Medium` ×66145 · `W01-Micro` ×64806 · `W03-Ultra Light` ×60275 · `W09-Medium Plus` ×43010 · `W02-Feather` ×41772 · `W10-Medium Heavy` ×30928 · `W11-Heavy` ×21058 · `W12-Heavy Plus` ×9634 · `W13-Very Heavy` ×7261 · `W15-Extreme` ×6595 · `W14-Ultra Heavy` ×4028

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `School Age` ×156295 · `Preschool` ×155318 · `Teen` ×99278 · `Preteen` ×64868 · `Toddler` ×50920 · `Adult` ×41873 · `Infant` ×32882 · `Newborn` ×10123

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×92609 · `S09-Medium Plus` ×78003 · `S07-Small Medium` ×59789 · `S10-Medium Large` ×56896 · `S06-Small Plus` ×44354 · `S05-Small` ×39647 · `S11-Large` ×35592 · `S04-Very Small` ×18163 · `S03-Mini` ×14707 · `S02-Tiny` ×14474 · `S12-Large Plus` ×10695 · `S01-Micro` ×8999 · `S15-Massive` ×7838 · `S13-Very Large` ×5993 · `S14-Extra Large` ×4591

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Kids` ×164611 · `Adult` ×59083 · `Girls` ×50709 · `Unisex` ×49549 · `Boys` ×47941 · `Baby` ×33241 · `Toddler` ×25740 · `Men` ×17758 · `Women` ×15657 · `Teen` ×8764 · `Pets` ×7348 · `Seniors` ×363

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×185939 · `0-10` ×95719 · `25-50` ×88166 · `50-100` ×35751 · `100-250` ×17202 · `250+` ×5865

### `hasStyle` — 1 570 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Anime` ×18074 · `Modern` ×15664 · `Birthday` ×15015 · `Cartoon` ×9019 · `Animal` ×7717 · `Christmas` ×5583 · `Number` ×5495 · `Rectangular` ×4673 · `Classic` ×4562 · `Cartoons` ×3706

Liste complète : `listes/Toys_and_Games.txt`.

### `hasMaterial` — 3 422 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 68%, F9 artefacts 7**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Plastic` ×56294 · `Paper` ×32401 · `Metal` ×22175 · `Rubber` ×19472 · `Wood` ×17459 · `Polyester` ×14052 · `Vinyl` ×12555 · `Latex` ×3931 · `Nylon` ×3192 · `Cotton` ×3108

Liste complète : `listes/Toys_and_Games.txt`.

*F3 hapax* — exemples :

- `Pg`
- `Superman Birthday`
- `2557`
- `Degradable`
- `Disney Princess`
- `PennySleeve_100-Pack_FBA`
- `Shipped in Multiple Packages`
- `Marvel Spiderman Party Favors`

*F9 artefacts* — exemples :

- `👠 Brand New`
- `🐿️❤️Premium Quality`
- `🐿️❤️Super Light`
- `Extra Strong String.❤️🐿️`
- `🎅 Christmas 4 Styles`
- `💡1 USB`
- `🏆Amazon's Choice Bubble Gun`

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×73690 · `Bulk (13+)` ×65953 · `7-12 Pack` ×13379 · `2-3 Pack` ×9135 · `4-6 Pack` ×8454

### `hasCharacter` — 788 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 8**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Anime` ×18224 · `Animal` ×8198 · `Cartoon` ×6766 · `Number` ×5309 · `Christmas` ×4056 · `Cartoons` ×3357 · `Gift` ×3056 · `Animals` ×3037 · `Halloween` ×2897 · `Fantasy` ×2782

Liste complète : `listes/Toys_and_Games.txt`.

*F6 separateurs* — exemples :

- `Words & Quotes`
- `Thomas & Friends`
- `Historical & Period`
- `TV & Movies`
- `Gardens & Cottages`
- `Party, Decor`
- `Wedding, Party`
- `Christmas, Party`

### `hasColor` — 528 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 34**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Multicolor` ×32027 · `Blue` ×18306 · `Black` ×14007 · `Red` ×12447 · `White` ×10638 · `Green` ×9462 · `Pink` ×8576 · `Gold` ×4777 · `Yellow` ×4307 · `Orange` ×3493

Liste complète : `listes/Toys_and_Games.txt`.

*F7 numeriques* — exemples :

- `24 Colors`
- `6 Colors`
- `48 Inch`
- `60th`
- `8 Color`
- `16th`
- `10th`
- `50th`

### `hasReleaseYear` — 66 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `2018` ×22779 · `2019` ×17383 · `2020` ×16574 · `2021` ×14731 · `2017` ×13978 · `2022` ×10594 · `2016` ×5860 · `2015` ×4760 · `2014` ×3380 · `2006` ×3233

Liste complète : `listes/Toys_and_Games.txt`.

### `hasCountryOfOrigin` — 64 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `China` ×71266 · `USA` ×10750 · `Vietnam` ×1571 · `Germany` ×1022 · `Taiwan` ×697 · `Mexico` ×613 · `Hong Kong` ×600 · `India` ×556 · `Indonesia` ×433 · `Poland` ×332

Liste complète : `listes/Toys_and_Games.txt`.

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasSize` — 10 302 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 77%, F6 separateurs 154, F9 artefacts 3**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `L` ×4640 · `S` ×4398 · `M` ×4040 · `One Size` ×3923 · `1 count (pack of 1)` ×904 · `1.6 cm` ×735 · `inches` ×644 · `30.5 cm` ×605 · `1000 cm` ×550 · `137.2 x 274.3 cm` ×441

Liste complète : `listes/Toys_and_Games.txt`.

*F3 hapax* — exemples :

- `28.8 x 3.4 x 2.9 cm`
- `100 ft ninja slackline`
- `109 x 90 cm`
- `small feet`
- `24.8 x 21.6 x 10.2 cm`
- `20.8 x 10.9 x 7.6 cm`
- `13 x 21.1 x 2.8 cm`
- `12inch 100pcs`

*F6 separateurs* — exemples :

- `blue, set of 2`
- `bbq & kitchen`
- `24" w/ lights & sound`
- `7.5" & 10.25`
- `l: -, w: -, h`
- `150lb_1000ft | braided`
- `7 inches, 8 inches`
- `large, x-large`

*F9 artefacts* — exemples :

- `🇺🇸 made in usa`
- `💯high rate👍`
- `⭐️ exclusive`

### `hasSpecialFeature` — 704 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Lightweight` ×5894 · `Waterproof` ×4742 · `Portable` ×2212 · `Reusable` ×2123 · `Drone` ×1992 · `Durable` ×1841 · `Non Toxic` ×1434 · `Remote Control Vehicle` ×1396 · `Washable` ×1330 · `Disposable` ×1308

Liste complète : `listes/Toys_and_Games.txt`.

### `hasRoomType` — 44 valeurs distinctes

**Drapeaux : F6 separateurs 5**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Bedroom` ×14118 · `Living Room` ×10915 · `Office` ×9950 · `Classroom` ×1825 · `Office, Living, Bedroom` ×407 · `Kitchen` ×238 · `Garden` ×205 · `Kid's Room` ×197 · `Playroom` ×170 · `Nursery` ×140 · `Bathroom` ×131 · `Baby` ×119 · `Dining Room` ×91 · `Home Office` ×58 · `Room` ×46 · `Kids Room` ×35 · `Scrapbook` ×28 · `Study Room` ×24 · `Porch` ×22 · `Garage` ×20 · `Walls` ×15 · `Tent` ×14 · `Patio Garden` ×13 · `Kids` ×11 · `Home` ×10 · `Outdoor, Indoor` ×10 · `Kid Room` ×9 · `Hold` ×9 · `Game Recreation Room` ×7 · `Left` ×7 · `Any Room` ×7 · `Library` ×7 · `Children's Room` ×6 · `客厅 房间` ×6 · `All Rooms` ×6 · `Gymnasiums` ×6 · `Bathtub` ×5 · `Garden,Patio` ×5 · `Outdoors` ×5 · `Classroom, Daycare` ×5 · `All Room` ×5 · `Vehicle` ×5 · `Living Room, Bedroom` ×2 · `Bedroom, Living Room` ×1

*F6 separateurs* — exemples :

- `Office, Living, Bedroom`
- `Classroom, Daycare`
- `Bedroom, Living Room`
- `Outdoor, Indoor`
- `Living Room, Bedroom`

### `hasIncludedComponent` — 214 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Cards` ×9950 · `Balloon Arch` ×2476 · `Glue` ×1557 · `Tape` ×969 · `Individual Card` ×914 · `Banner` ×806 · `Trading Card` ×754 · `Dice` ×575 · `Curling Ribbon` ×538 · `Tying Tool` ×513

Liste complète : `listes/Toys_and_Games.txt`.

### `hasPlayerCount` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `2 players` ×11584 · `1 player` ×7169 · `3-4 players` ×3723 · `5-8 players` ×2303 · `9+ players` ×927

### `hasPuzzleType` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Jigsaw` ×19912 · `Assembly and Disassembly` ×1439 · `Puzzle Box` ×894 · `Twisty` ×542 · `Lock` ×294 · `Maze` ×194 · `Sequential Movement` ×182 · `Disentanglement` ×154 · `Knob and Pegged` ×95 · `Sudoku` ×52 · `Sliding` ×51 · `Sequential Discovery` ×32

### `hasSafetyWarning` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Choking Hazard - Balloon` ×19454 · `Choking Hazard - Small Parts` ×917 · `Choking Hazard - Contains Small Ball` ×26 · `Contains Small Magnets` ×20 · `No_warning_applicable` ×6 · `Recommended for Ages 3+` ×5

### `hasLanguage` — 319 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 63%, F6 separateurs 284**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `English` ×13960 · `English, English, English, English, English` ×497 · `German` ×447 · `English, English` ×279 · `Italian` ×212 · `English, English, English, English` ×208 · `Spanish` ×203 · `Multilingual` ×165 · `French` ×163 · `English, English, English` ×105

Liste complète : `listes/Toys_and_Games.txt`.

*F3 hapax* — exemples :

- `Esperanto`
- `Spanish, English, Italian, French, Portuguese`
- `Spanish, German, English`
- `German, Chinese, Chechen`
- `Spanish, French, Italian, Portuguese`
- `English, German, Polish, Italian, French`
- `English, Chinese, Japanese`
- `Spanish, French, English, Catalan, Dutch`

*F6 separateurs* — exemples :

- `English, English`
- `English, English, English, English`
- `Dutch, German, English, French, Spanish`
- `English, English, English, English, English`
- `Spanish, English, Italian, French, Portuguese`
- `English, French`
- `English, English, English`
- `Japanese, English`

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×16388

### `hasEducationalObjective` — 74 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 4**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Beginner` ×2672 · `STEM` ×1251 · `Language Skills` ×1143 · `Novice` ×961 · `Color Recognition` ×915 · `Expert` ×636 · `Hand Eye Coordination` ×624 · `Team Building Skills` ×623 · `Play` ×524 · `Creative Thinking` ×494

Liste complète : `listes/Toys_and_Games.txt`.

*F6 separateurs* — exemples :

- `Play, Learn`
- `Play, Game`
- `Beginner, Intermediate, Expert`
- `Exchange, Share`

### `hasReusability` — 13 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×11771 · `Reusable` ×1483 · `Rechargeable` ×1316 · `Resuable` ×2 · `Fireproof` ×1 · `Removable` ×1 · `Single` ×1 · `Durable Plastic` ×1 · `Reusable Static Stickers` ×1 · `Slider` ×1 · `Inches` ×1 · `Recycled` ×1 · `A One-time` ×1

### `hasCareInstruction` — 32 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash Only` ×8005 · `Machine Wash` ×1475 · `Hang It` ×878 · `Wipe with Dry Cloth` ×821 · `Wipe Clean` ×370 · `Hand Wash` ×359 · `Wipe with Damp Cloth` ×122 · `Dry Clean Only` ×117 · `Water` ×100 · `Disposable` ×79 · `Spot Clean` ×64 · `Not Microwave Safe` ×54 · `Dishwasher Safe` ×54 · `Iron` ×51 · `Not Machine Washable, Hand Wash Only` ×46 · `Microwave Safe` ×40 · `Wipe to Clean` ×37 · `Wipe Clean or Dispose After Use` ×36 · `Wet Wipe Clean` ×34 · `Clean After Use` ×21 · `Hang` ×21 · `Dry Cloth Clean` ×20 · `Dispose After Use` ×19 · `Do Not Bleach` ×18 · `Machine Washable` ×18 · `Spot Clean Only` ×17 · `Air Dry` ×16 · `Iron,Steam Iron` ×13 · `Keep Dry` ×13 · `Surface Clean` ×11 · `Machine` ×11 · `Machine Wash, Not Microwave Safe, Hand` ×10

*F6 separateurs* — exemples :

- `Not Machine Washable, Hand Wash Only`
- `Machine Wash, Not Microwave Safe, Hand`

### `hasMountingType` — 63 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 3**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Adhesive` ×4573 · `Wall Mount` ×1322 · `Tabletop` ×629 · `Stick` ×500 · `Peel` ×396 · `Tabletop Mount` ×356 · `Hanging` ×281 · `Floor Mount` ×247 · `Freestanding` ×206 · `Floor` ×169

Liste complète : `listes/Toys_and_Games.txt`.

*F6 separateurs* — exemples :

- `Dashboard Mount, Found in Image`
- `Found in Image, Freestanding`
- `Freestanding, Found in Image`

### `hasFinish` — 68 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Powder Coated` ×2072 · `Glossy` ×882 · `Matte` ×829 · `Polished` ×756 · `Aluminum` ×603 · `Black` ×465 · `Painted` ×455 · `Metal` ×420 · `Unfinished` ×226 · `Plastic` ×179

Liste complète : `listes/Toys_and_Games.txt`.

*F6 separateurs* — exemples :

- `Flatt / Matte`

### `hasItemForm` — 241 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 13**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Sheet` ×2357 · `Bag` ×1314 · `Standard Packaging` ×830 · `Liquid` ×600 · `Solid` ×265 · `Box` ×253 · `Advent Calendar` ×203 · `Powder` ×150 · `Gel` ×138 · `Stick` ×101

Liste complète : `listes/Toys_and_Games.txt`.

*F6 separateurs* — exemples :

- `WMA, WAV`
- `Filer, Shaver`
- `Color, Complete`
- `Color, NTSC`
- `MP3 Audio, WMA`
- `Foam, Pads`
- `MP3 Audio, WAV`
- `Bag, Box, Envelope`

### `hasClosureType` — 40 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Zipper` ×1812 · `Pull On` ×970 · `Snap` ×806 · `Magnetic` ×370 · `Drawstring` ×288 · `Flip Top` ×258 · `Button` ×166 · `Hook and Loop` ×141 · `Clip` ×114 · `Twist` ×111 · `Buckle` ×104 · `Ear Loop` ×101 · `Toggle` ×70 · `Loop, Hook` ×55 · `Latch` ×49 · `Retractable` ×32 · `Twist On` ×26 · `Open Top` ×25 · `Elastic` ×24 · `Push Lock` ×23 · `Click-off Cap` ×19 · `Clasp` ×18 · `Hook` ×16 · `Flap` ×13 · `Lobster Clasp` ×11 · `Lace-Up` ×11 · `Slip-On` ×11 · `Fold` ×10 · `Screw Off Cap` ×9 · `Lid` ×8 · `Self-seal` ×7 · `Tie` ×7 · `Envelope` ×7 · `Screw` ×7 · `Slide` ×6 · `Band` ×5 · `Clip On` ×5 · `Gummed` ×5 · `Split Ring` ×5 · `Fold Top` ×5

*F6 separateurs* — exemples :

- `Loop, Hook`

### `hasPowerSource` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Battery Powered` ×3051 · `Corded Electric` ×708 · `Handheld` ×150 · `Wind Powered` ×101 · `Solar Powered` ×38 · `Manual` ×36 · `Powersource` ×30 · `Adapter` ×20 · `Hand Pump` ×16 · `Alkaline` ×14 · `Lithium Ion` ×13 · `Lithium` ×10 · `Aa Batteries` ×8 · `Lithium Polymer` ×5 · `Gas Powered` ×5

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC05-Medium` ×519 · `LC07-Medium Heavy` ×435 · `LC10-Very Heavy` ×392 · `LC09-Heavy Plus` ×368 · `LC06-Medium Plus` ×330 · `LC11-Ultra Heavy` ×306 · `LC08-Heavy` ×291 · `LC01-Ultra Light` ×260 · `LC04-Light Medium` ×253 · `LC12-Industrial` ×183 · `LC03-Light` ×156 · `LC02-Very Light` ×55

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP03-Small` ×1120 · `CAP01-Tiny` ×819 · `CAP10-Massive` ×434 · `CAP02-Very Small` ×349 · `CAP05-Medium` ×125 · `CAP08-Very Large` ×103 · `CAP09-Extra Large` ×85 · `CAP07-Large` ×66 · `CAP04-Medium Small` ×48 · `CAP06-Medium Large` ×26

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×3094

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×1844

### `hasBladeLengthCategory` — 7 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL08-Extra Long` ×54 · `BL06-Long` ×22 · `BL02-Very Short` ×15 · `BL04-Medium Short` ×10 · `BL07-Very Long` ×9 · `BL03-Short` ×7 · `BL05-Medium` ×6

