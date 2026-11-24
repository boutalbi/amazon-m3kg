# Home and Kitchen — vocabulaire des relations

37 relations, 44293262 triplets, 292438 valeurs distinctes au total. **24 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 13 199 202 | 1 490 | 1596 | 20% | 0.00 | F1 ouverte |
| `hasBrand` | 3 380 935 | 139 312 | 55985 | 0% | 0.04 | F1 ouverte, F9 artefacts 4 |
| `hasMainCategory` | 3 371 815 | 38 | 67 | 3% | 0.00 | F6 separateurs 12 |
| `hasWeightCategory` | 3 077 287 | 15 | 66 | 0% | 0.00 | — |
| `hasMaterial` | 2 690 293 | 18 519 | 9209 | 64% | 0.01 | F1 ouverte, F3 hapax 64%, F9 artefacts 19 |
| `hasStyle` | 2 281 594 | 5 427 | 2934 | 1% | 0.00 | F1 ouverte, F6 separateurs 60, F7 numeriques 301 |
| `hasColor` | 2 080 667 | 6 950 | 2104 | 0% | 0.00 | F1 ouverte, F7 numeriques 350, F9 artefacts 2 |
| `hasPackSize` | 1 781 930 | 5 | 23 | 0% | 0.00 | — |
| `hasSpecialFeature` | 1 727 153 | 8 331 | 3715 | 3% | 0.00 | F1 ouverte, F6 separateurs 91, F9 artefacts 52 |
| `hasPriceRange` | 1 278 849 | 6 | 14 | 0% | 0.00 | — |
| `hasCareInstruction` | 1 126 628 | 387 | 242 | 3% | 0.00 | F1 ouverte, F6 separateurs 101 |
| `hasVolumeCategory` | 1 105 948 | 15 | 39 | 0% | 0.00 | — |
| `hasRoomType` | 920 570 | 819 | 320 | 3% | 0.00 | F1 ouverte, F6 separateurs 74 |
| `hasSize` | 782 294 | 105 636 | 32409 | 70% | 0.14 | F1 ouverte, F3 hapax 70%, F6 separateurs 2746, F9 artefacts 14 |
| `hasIncludedComponent` | 734 362 | 2 371 | 732 | 0% | 0.00 | F1 ouverte, F7 numeriques 132, F9 artefacts 18 |
| `hasTargetAudience` | 669 197 | 12 | 29 | 0% | 0.00 | — |
| `hasMountingType` | 593 984 | 460 | 486 | 4% | 0.00 | F1 ouverte, F6 separateurs 31 |
| `hasAgeRange` | 553 329 | 8 | 41 | 0% | 0.00 | — |
| `hasCountryOfOrigin` | 378 748 | 101 | 157 | 0% | 0.00 | F1 ouverte |
| `hasFinish` | 346 078 | 508 | 449 | 0% | 0.00 | F1 ouverte |
| `hasFrameMaterial` | 288 381 | 307 | 608 | 7% | 0.00 | F1 ouverte, F6 separateurs 32 |
| `hasCapacityCategory` | 271 916 | 10 | 68 | 0% | 0.00 | — |
| `hasSeason` | 249 453 | 62 | 806 | 2% | 0.00 | F1 ouverte, F6 separateurs 13, F12 effondrement /13 |
| `hasClosureType` | 228 178 | 257 | 225 | 0% | 0.00 | F1 ouverte, F5 longues 3, F6 separateurs 11 |
| `hasDishwasherSafety` | 164 329 | 1 | — | 0% | 0.00 | — |
| `hasAssemblyRequirement` | 156 837 | 1 | 2 | 0% | 0.00 | — |
| `hasFrameType` | 147 897 | 61 | — | 0% | 0.00 | F1 ouverte, F6 separateurs 19 |
| `hasTopStyle` | 141 500 | 402 | — | 0% | 0.00 | F1 ouverte, F6 separateurs 57 |
| `hasOrientation` | 136 706 | 31 | — | 0% | 0.00 | F6 separateurs 4 |
| `hasPowerSource` | 126 798 | 138 | 95 | 3% | 0.00 | F1 ouverte, F6 separateurs 9, F7 numeriques 7 |
| `hasItemForm` | 96 990 | 655 | 727 | 54% | 0.01 | F1 ouverte, F3 hapax 54%, F6 separateurs 33, F8 casse 2 |
| `hasLoadCategory` | 93 842 | 12 | 90 | 0% | 0.00 | — |
| `hasReusability` | 52 529 | 80 | 31 | 46% | 0.00 | F1 ouverte, F6 separateurs 2 |
| `hasBatteryRequirement` | 22 158 | 1 | 7 | 0% | 0.00 | — |
| `hasAvailabilityStatus` | 15 310 | 1 | 2 | 0% | 0.00 | — |
| `hasBladeLengthCategory` | 12 573 | 8 | 103 | 0% | 0.00 | F12 effondrement /13 |
| `hasBatteryInclusion` | 7 002 | 1 | 5 | 0% | 0.00 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasFinish` ↔ `hasFrameMaterial` | 81 | `Abs`, `Acacia Wood`, `Acrylic`, `Alloy`, `Aluminum`, `Bamboo` |
| `hasFinish` ↔ `hasItemForm` | 34 | `Acrylic`, `Birch`, `Bottle`, `Cedar`, `Ceramic`, `Chocolate` |
| `hasMountingType` ↔ `hasRoomType` | 32 | `Bathroom`, `Cabinet`, `Centerpiece`, `Coffee`, `Coffee Table`, `Counter` |
| `hasFrameMaterial` ↔ `hasItemForm` | 22 | `Acrylic`, `Birch`, `Brick`, `Cedar`, `Ceramic`, `Cloth` |
| `hasClosureType` ↔ `hasItemForm` | 22 | `Bag`, `Ball`, `Band`, `Basket`, `Clip`, `Cover` |
| `hasFinish` ↔ `hasTopStyle` | 21 | `Burgundy`, `Cartoon`, `Fabric`, `Foam`, `Folding`, `Mesh` |
| `hasClosureType` ↔ `hasTopStyle` | 20 | `Adjustable`, `Checkered`, `Flip`, `Foam`, `Foldable`, `Folding` |
| `hasItemForm` ↔ `hasTopStyle` | 20 | `Arm Rest`, `Bar`, `Bird`, `Bun`, `Burlap`, `Cushion` |
| `hasItemForm` ↔ `hasRoomType` | 17 | `Barbecue`, `Cake`, `Cheese`, `Coins`, `Creamy`, `Dispenser` |
| `hasClosureType` ↔ `hasMountingType` | 16 | `Assembly Required`, `Cap`, `Clamp`, `Clip`, `Collapsible`, `Drawer` |
| `hasClosureType` ↔ `hasFinish` | 15 | `Blue`, `Charcoal`, `Cotton`, `Foam`, `Folding`, `Green` |
| `hasCareInstruction` ↔ `hasRoomType` | 14 | `Dishwasher Safe`, `Dry Clean Only`, `Hand`, `Hand Wash`, `Hand Wash Only`, `Hand Washing` |
| `hasFinish` ↔ `hasRoomType` | 13 | `Cappuccino`, `Chair`, `Coat`, `Coffee`, `Decor`, `Foam` |
| `hasMountingType` ↔ `hasTopStyle` | 11 | `Base`, `Cross`, `Fixed`, `Foldable`, `Hook`, `Pedestal` |
| `hasClosureType` ↔ `hasFrameMaterial` | 10 | `Cotton`, `Foam`, `Linen`, `Magnetic`, `Not Relevant for This Product`, `Polyester` |
| `hasFrameMaterial` ↔ `hasTopStyle` | 10 | `Base`, `Fabric`, `Foam`, `Legs`, `Mesh`, `Metal` |
| `hasFinish` ↔ `hasFrameType` | 10 | `Beveled`, `Canvas`, `Embossed`, `Gilded`, `Glass`, `Matted` |
| `hasFrameMaterial` ↔ `hasFrameType` | 10 | `Canvas`, `Frame Not Included`, `Framed`, `Glass`, `Matted`, `Metal` |
| `hasFrameType` ↔ `hasTopStyle` | 10 | `Adjustable`, `Beaded`, `Classic`, `Metal`, `Oval`, `Rectangular` |
| `hasItemForm` ↔ `hasMountingType` | 10 | `Candle`, `Clip`, `Ground`, `Hanging`, `Loop`, `Paste` |
| `hasFinish` ↔ `hasMountingType` | 8 | `Accent`, `Adhesive`, `Clip-in`, `Coffee`, `Decor`, `Diy` |
| `hasRoomType` ↔ `hasTopStyle` | 8 | `Christmas`, `Farmhouse`, `Fish`, `Foam`, `Lodge`, `Memory Foam` |
| `hasFinish` ↔ `hasPowerSource` | 7 | `Charcoal`, `Hand`, `Led`, `Non`, `Oil`, `Wax` |
| `hasFrameType` ↔ `hasItemForm` | 7 | `Glass`, `Oval`, `Rectangle`, `Rectangular`, `Round`, `Square` |
| `hasItemForm` ↔ `hasPowerSource` | 7 | `Candle`, `Oil`, `Pellet`, `Plug`, `Standard`, `Wax` |

## Le vocabulaire, relation par relation

### `hasCategory` — 1 490 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Dining` ×1172582 · `Kitchen` ×1172493 · `Home Décor Products` ×798682 · `Entertaining` ×357507 · `Bedding` ×341357 · `Home Décor Accents` ×321316 · `Furniture` ×270363 · `Storage` ×267455 · `Organization` ×267434 · `Gadgets` ×252645

Liste complète : `listes/Home_and_Kitchen.txt`.

### `hasBrand` — 139 312 valeurs distinctes

**Drapeaux : F1 ouverte, F9 artefacts 4**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `3dRose` ×10445 · `CafePress` ×9474 · `Hallmark` ×9381 · `Enesco` ×7455 · `Disney` ×6259 · `Department 56` ×6104 · `Kurt S. Adler` ×5384 · `Ambesonne` ×5256 · `Home` ×5163 · `mDesign` ×5154

Liste complète : `listes/Home_and_Kitchen.txt`.

*F9 artefacts* — exemples :

- `❤️ Yu2d ❤️_ Home & Kitchen`
- `www.Beadingsupplys.com`
- `Alondra's Imports️`
- `püskül www.puskul.com.tr`

### `hasMainCategory` — 38 valeurs distinctes

**Drapeaux : F6 separateurs 12**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Amazon Home` ×2914193 · `Tools & Home Improvement` ×168385 · `Toys & Games` ×52360 · `Industrial & Scientific` ×36010 · `Health & Personal Care` ×31911 · `AMAZON FASHION` ×28290 · `Office Products` ×27621 · `Sports & Outdoors` ×16631 · `Appliances` ×15530 · `Arts, Crafts & Sewing` ×14677 · `Handmade` ×14597 · `Baby` ×9434 · `All Beauty` ×8856 · `All Electronics` ×7767 · `Automotive` ×4897 · `Cell Phones & Accessories` ×4406 · `Grocery` ×4133 · `Home Audio & Theater` ×3495 · `Pet Supplies` ×2639 · `Musical Instruments` ×2090 · `Camera & Photo` ×1589 · `Computers` ×1414 · `Video Games` ×248 · `Entertainment` ×142 · `Software` ×127 · `Car Electronics` ×118 · `Premium Beauty` ×88 · `Portable Audio & Accessories` ×66 · `Collectible Coins` ×25 · `Sports Collectibles` ×25 · `Books` ×18 · `Amazon Devices` ×12 · `GPS & Navigation` ×8 · `Gift Cards` ×5 · `Movies & TV` ×3 · `SUBSCRIPTION BOXES` ×2 · `Fine Art` ×2 · `Unique Finds` ×1

*F6 separateurs* — exemples :

- `Tools & Home Improvement`
- `Industrial & Scientific`
- `Sports & Outdoors`
- `Health & Personal Care`
- `Toys & Games`
- `Portable Audio & Accessories`
- `Home Audio & Theater`
- `Arts, Crafts & Sewing`

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W06-Light Plus` ×462302 · `W05-Light` ×378871 · `W07-Light Medium` ×358530 · `W08-Medium` ×257592 · `W11-Heavy` ×226737 · `W04-Very Light` ×226679 · `W10-Medium Heavy` ×221901 · `W09-Medium Plus` ×195335 · `W15-Extreme` ×176095 · `W12-Heavy Plus` ×127023 · `W03-Ultra Light` ×119289 · `W13-Very Heavy` ×104230 · `W02-Feather` ×78662 · `W14-Ultra Heavy` ×75620 · `W01-Micro` ×68421

### `hasMaterial` — 18 519 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 64%, F9 artefacts 19**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Metal` ×484350 · `Plastic` ×321291 · `Polyester` ×318278 · `Wood` ×254288 · `Cotton` ×194246 · `Glass` ×138482 · `Ceramic` ×112346 · `Rubber` ×95597 · `Paper` ×89797 · `Microfiber` ×52584

Liste complète : `listes/Home_and_Kitchen.txt`.

*F3 hapax* — exemples :

- `Felt Anf Fur`
- `6pcs M6 Mop`
- `Double Brushed Fabric Shell`
- `After Receiving This Comforter`
- `Papaer Poster Laminated`
- `8 Pcs`
- `6 Inch`
- `Fiber-Tech`

*F9 artefacts* — exemples :

- `👍High-quality Cationic Fabric`
- `💕420 GSM Flannel and Sherpa`
- `🌻 Buy It Now`
- `Get the Biggest Promotion 🌻`
- `🐇🐇🐇Easter Gift for Girls`
- `🥇Best Rug Tape`
- `😊😊 If You Have Any Questions`
- `👍Durable Fabric`

### `hasStyle` — 5 427 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 60, F7 numeriques 301**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Modern` ×566771 · `Solid` ×117598 · `Rectangular` ×108098 · `Classic` ×84364 · `Christmas` ×73388 · `Round` ×68714 · `Wedding` ×62045 · `Contemporary` ×61196 · `Traditional` ×31711 · `Floral` ×29887

Liste complète : `listes/Home_and_Kitchen.txt`.

*F6 separateurs* — exemples :

- `Words & Quotes`
- `Wedding & Engagement`
- `Modern & Contemporary`
- `Grind & Brew Machine`
- `History & Culture`
- `Animals & Sealife`
- `Flowers & Plants`
- `Outdoor & Indoor`

*F7 numeriques* — exemples :

- `14 Inch`
- `12oz`
- `77`
- `20 Oz`
- `2 Pack`
- `40oz`
- `18 Inch`
- `4-Tier`

### `hasColor` — 6 950 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 350, F9 artefacts 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `White` ×326944 · `Black` ×270346 · `Blue` ×184042 · `Brown` ×167447 · `Grey` ×129376 · `Multicolor` ×119950 · `Red` ×113305 · `Silver` ×106197 · `Green` ×100987 · `Gold` ×69860

Liste complète : `listes/Home_and_Kitchen.txt`.

*F7 numeriques* — exemples :

- `1 Photo`
- `5 Colors`
- `20 Inch`
- `3 Colors`
- `40th`
- `8 Photos`
- `2-pack`
- `2 Pieces`

*F9 artefacts* — exemples :

- `M💚`
- `E💍`

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×1099538 · `2-3 Pack` ×282808 · `4-6 Pack` ×208440 · `Bulk (13+)` ×108171 · `7-12 Pack` ×82973

### `hasSpecialFeature` — 8 331 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 91, F9 artefacts 52**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Durable` ×128684 · `Lightweight` ×96186 · `Waterproof` ×56890 · `Microwave Safe` ×54051 · `Portable` ×49099 · `Washable` ×48144 · `Adjustable` ×35983 · `Sturdy` ×34310 · `Dishwasher Safe` ×34067 · `Breathable` ×33961

Liste complète : `listes/Home_and_Kitchen.txt`.

*F6 separateurs* — exemples :

- `Pressure-Relief & Spine Alignment`
- `Super Soft|Super Absorbent|Quick Dry`
- `Soft & Durable PVC Material`
- `Thick & Heavy`
- `Window Treatment Curtains & Drapes`
- `Super Soft|Super Absorbent`
- `Curtains & Drapes`
- `Wreaths & Garlands`

*F9 artefacts* — exemples :

- `❤️Weighted Hem`
- `🌈Induction Cooktop`
- `💡Suction Power: 6 KPA`
- `💡Washable Hepa`
- `🪄Lightweight & Cordless`
- `❤️Runtime: 40mins(Standard Mode)`
- `🎊Runtime: 50mins(Standard Mode)`
- `🔥 24`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×549604 · `25-50` ×269927 · `0-10` ×202150 · `50-100` ×127193 · `100-250` ×88050 · `250+` ×41925

### `hasCareInstruction` — 387 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 101**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Machine Wash` ×488310 · `Hand Wash Only` ×268239 · `Dishwasher Safe` ×64825 · `Wipe with Dry Cloth` ×61656 · `Hand Wash` ×48403 · `Microwave Safe` ×29553 · `Dry Clean Only` ×26596 · `Wipe with Damp Cloth` ×22490 · `Wipe Clean` ×17111 · `Tumble Dry` ×16376

Liste complète : `listes/Home_and_Kitchen.txt`.

*F6 separateurs* — exemples :

- `Wipe with Damp Cloth, Wipered`
- `Spot Treat, Hand Wash Only`
- `Machine Wash, Microwave Safe, Hand Was`
- `Oven Safe Row Safe, Dishwasher Safe`
- `Machine Wash, Tumble Dry Low, Iron Safe`
- `Machine Washable & Dry on Low`
- `Machine Wash, Tumble Dry, Iron If Needed`
- `Do Not Bleach, Tumble Dry Low`

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×203547 · `S07-Small Medium` ×131586 · `S09-Medium Plus` ×121576 · `S10-Medium Large` ×107819 · `S11-Large` ×99362 · `S06-Small Plus` ×87447 · `S05-Small` ×80486 · `S15-Massive` ×48437 · `S12-Large Plus` ×47443 · `S04-Very Small` ×35475 · `S02-Tiny` ×34641 · `S13-Very Large` ×32614 · `S14-Extra Large` ×31199 · `S03-Mini` ×29101 · `S01-Micro` ×15215

### `hasRoomType` — 819 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 74**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Living Room` ×166577 · `Bedroom` ×141020 · `Bathroom` ×110459 · `Office` ×108818 · `Kitchen` ×79655 · `Home` ×30076 · `Dining Room` ×18311 · `Study Room` ×13345 · `Sofa` ×12644 · `Chair` ×11853

Liste complète : `listes/Home_and_Kitchen.txt`.

*F6 separateurs* — exemples :

- `Car, Home`
- `NO, Laundry Room`
- `NO, Kitchen`
- `Car, Outdoors`
- `For Arts & Crafts`
- `NO, Living Room`
- `Cereal, Pasta, Rice`
- `Sleeping, Camping`

### `hasSize` — 105 636 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 70%, F6 separateurs 2746, F9 artefacts 14**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `queen` ×38338 · `L` ×33239 · `king` ×29114 · `twin` ×22425 · `One Size` ×19225 · `S` ×17736 · `full` ×16496 · `M` ×10860 · `182.9 x 182.9 cm` ×8354 · `61 x 91.4 cm` ×8145

Liste complète : `listes/Home_and_Kitchen.txt`.

*F3 hapax* — exemples :

- `rectangle, 55 in x 70 in`
- `16 x 20 x 1 cm`
- `30 centimetres`
- `1079 x 399.3 cm`
- `2-tier, black no hanger`
- `queen - grid`
- `spice label square`
- `space rocket stars`

*F6 separateurs* — exemples :

- `rectangle, 55 in x 70 in`
- `2-tier, black no hanger`
- `medium, large`
- `tiers| 24"l`
- `19 gal, 3 pack`
- `height 8cm, 3`
- `w52 x l84|pair`
- `12x12", 50pcs`

*F9 artefacts* — exemples :

- `54 ✖️70`
- `⭐️ exclusive`
- `🥈50x70 inch(130x180cm)`
- `🔥23.6*78.7 inches🔥`
- `🎁11"x17" noframe`
- `💎38"×46" 1lbs`
- `🔥23.6 x 78.7 inch🔥`
- `🔥51.2 x 59.1 inches`

### `hasIncludedComponent` — 2 371 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 132, F9 artefacts 18**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Handle` ×40447 · `Cord and String` ×40288 · `Lid` ×40100 · `Pillowcase` ×30834 · `Pillow Sham` ×28293 · `Hook` ×22960 · `Flat Sheet` ×21767 · `Duvet Cover` ×20544 · `Comforter` ×16910 · `Fitted Sheet` ×16212

Liste complète : `listes/Home_and_Kitchen.txt`.

*F7 numeriques* — exemples :

- `2 Panels`
- `30x47-Inch`
- `1 Quilt`
- `1 Pillow`
- `1 Panel`
- `1 Spoon`
- `1 Brush`
- `2 Tiebacks`

*F9 artefacts* — exemples :

- `Battery🎁2`
- `Long Crevice🎁3`
- `2-in-1 Brush🎁4`
- `Mini Motorized Brush Head 🎁5`
- `Long Crevice🎁2`
- `2-in-1 Brush🎁3`
- `User Manual🎁4`
- `Power Adapter🎁5`

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×120954 · `Kids` ×115084 · `Unisex` ×101722 · `Women` ×100951 · `Men` ×61614 · `Girls` ×51336 · `Baby` ×40292 · `Boys` ×28454 · `Pets` ×26319 · `Teen` ×12725 · `Toddler` ×5751 · `Seniors` ×3995

### `hasMountingType` — 460 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 31**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Wall Mount` ×295315 · `Tabletop` ×62937 · `Hanging` ×40177 · `Floor Mount` ×38368 · `Freestanding` ×35159 · `Door Mount` ×14279 · `Countertop` ×8594 · `Adhesive` ×8497 · `Tabletop Mount` ×5427 · `Inside Mount` ×5117

Liste complète : `listes/Home_and_Kitchen.txt`.

*F6 separateurs* — exemples :

- `Wall & Talbletop`
- `Tabletop, Wall, or Freestanding`
- `Tabletop, Wall Mount`
- `Pole, Foldable Freestanding`
- `Pre Attached Backing, Wall Mount`
- `Wall & Tabletop`
- `Wall Mount, Tabletop`
- `Outside Mount, Inside Mount`

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×444169 · `School Age` ×60958 · `Infant` ×16883 · `Preschool` ×10246 · `Toddler` ×8919 · `Teen` ×6565 · `Preteen` ×3786 · `Newborn` ×1803

### `hasCountryOfOrigin` — 101 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `China` ×249260 · `USA` ×74280 · `India` ×15129 · `Vietnam` ×6034 · `Turkey` ×4708 · `Taiwan` ×3272 · `Malaysia` ×2291 · `Canada` ×2290 · `Thailand` ×1984 · `United Kingdom` ×1843

Liste complète : `listes/Home_and_Kitchen.txt`.

### `hasFinish` — 508 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Polished` ×44896 · `Painted` ×32355 · `Wood` ×21931 · `Powder Coated` ×17609 · `Brushed` ×14547 · `Stainless Steel` ×13047 · `Black` ×12755 · `Metal` ×12199 · `Glossy` ×10338 · `Matte` ×10015

Liste complète : `listes/Home_and_Kitchen.txt`.

### `hasFrameMaterial` — 307 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 32**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Wood` ×90864 · `Metal` ×50766 · `Plastic` ×26021 · `Engineered Wood` ×21760 · `Glass` ×18871 · `Alloy Steel` ×13807 · `Unframed` ×11996 · `Aluminum` ×6744 · `Acrylonitrile Butadiene Styrene` ×3881 · `Pine Wood` ×3506

Liste complète : `listes/Home_and_Kitchen.txt`.

*F6 separateurs* — exemples :

- `Wood Frame, UV Acrylic, Wall Hardware, Acid Free`
- `Plastic, Metal`
- `PET,MDF, ABS`
- `Glass, Engineered Wood`
- `Print / Poster (No Frame)`
- `Metal, Glass`
- `Resin Inlay & MDF Pine Wood`
- `Plastic, Organic Glass`

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP03-Small` ×124074 · `CAP02-Very Small` ×24500 · `CAP08-Very Large` ×18884 · `CAP01-Tiny` ×17466 · `CAP04-Medium Small` ×17312 · `CAP09-Extra Large` ×16614 · `CAP10-Massive` ×15215 · `CAP07-Large` ×13775 · `CAP05-Medium` ×13453 · `CAP06-Medium Large` ×10623

### `hasSeason` — 62 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 13, F12 effondrement /13**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `All` ×76056 · `All Seasons` ×65574 · `All-Season` ×44078 · `Winter` ×28486 · `Summer` ×12337 · `Spring` ×10049 · `Autumn` ×6663 · `Fall` ×4632 · `Holiday` ×398 · `全季节` ×113

Liste complète : `listes/Home_and_Kitchen.txt`.

*F6 separateurs* — exemples :

- `Christmas, All-Season, Thanksgiving, New Year`
- `Mother's Day, Christmas, Birthday, Halloween`
- `Spring, Summer, Autumn, Winter`
- `Autumn, Winter`
- `New Year, Christmas, All-Season, Thanksgiving`
- `Summer, Fall, Spring`
- `春季, 秋季, 全季节, 冬季, 夏季`
- `Spring, Summer, Fall, Autumn, Winter`

### `hasClosureType` — 257 valeurs distinctes

**Drapeaux : F1 ouverte, F5 longues 3, F6 separateurs 11**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Zipper` ×131828 · `Elastic` ×16126 · `Pull On` ×11138 · `Button` ×8614 · `Drawstring` ×7289 · `Envelope` ×7239 · `Snap` ×4566 · `Open Top` ×4057 · `Hook and Loop` ×3222 · `Lid` ×3119

Liste complète : `listes/Home_and_Kitchen.txt`.

*F5 longues* — exemples :

- `Pinch Pleated Design: Our Duvet Cover Set Is Patterned by Diamond Pintuck Craftsmanship and Based on the Solid Color, Provide a Luxurious and Elegant Look While`
- `Pinch Pleated Design: Exquisite Pintuck Design Features Diamond Pinfold Craft Patterns That Are Based on Solid Colors, Aim to Achieve an Elegant and Complex Sty`
- `Made of 100% Cotton Linen Fabric Burlap, Durable and Machine Washable, 18x18 Inch Fall Pillow Covers`

*F6 separateurs* — exemples :

- `Hook & Eye`
- `Pillowcase, Fitted Sheet`
- `Polyester & Polyester Blend`
- `No Cover, No Zipper`
- `Pinch Pleated Design: Exquisite Pintuck Design Features Diamond Pinfold Craft Patterns That Are Based on Solid Colors, Aim to Achieve an Elegant and Complex Sty`
- `Fitted Sheet, Flat Sheet`
- `Made of 100% Cotton Linen Fabric Burlap, Durable and Machine Washable, 18x18 Inch Fall Pillow Covers`
- `Pinch Pleated Design: Our Duvet Cover Set Is Patterned by Diamond Pintuck Craftsmanship and Based on the Solid Color, Provide a Luxurious and Elegant Look While`

### `hasDishwasherSafety` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Dishwasher Safe` ×164329

### `hasAssemblyRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Assembly Required` ×156837

### `hasFrameType` — 61 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 19**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Unframed` ×55326 · `Framed` ×50454 · `Wrapped Canvas` ×18972 · `Poster Frame` ×11013 · `Single Picture Frame` ×3517 · `Collage Picture Frame` ×1961 · `Document Frame` ×923 · `Beveled` ×852 · `Framed, Unframed` ×764 · `Magnetic Frame` ×648

Liste complète : `listes/Home_and_Kitchen.txt`.

*F6 separateurs* — exemples :

- `Framed, Unframed`
- `Beveled, Mirrored`
- `Framed, Wrapped Canvas`
- `Unframed, Framed`
- `Wrapped Canvas, Framed`
- `Wrapped Canvas, Unframed, Framed`
- `Floater Frame, Single Picture Frame`
- `Wrapped Canvas, Unframed`

### `hasTopStyle` — 402 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 57**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Grommet` ×45937 · `Rod Pocket` ×28394 · `Solid Back` ×12105 · `With-arms` ×9002 · `Armless` ×5049 · `Rod` ×4240 · `Track` ×3030 · `Tight Top` ×2712 · `Grommet, Rod` ×1912 · `Pillow-Top` ×1851

Liste complète : `listes/Home_and_Kitchen.txt`.

*F6 separateurs* — exemples :

- `Back Tab, Grommet, Rod Pocket, Rod, Tab Top`
- `Rod Pocket, Rod, Tab Top`
- `Grommet, Rod`
- `Grommet, Rod Pocket, Rod, Tab Top`
- `Rod Pocket & Button Holes`
- `Rod Pocket, Rod`
- `Rod, Tab Top`
- `Rod Pocket, Hook Belt`

### `hasOrientation` — 31 valeurs distinctes

**Drapeaux : F6 separateurs 4**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Landscape` ×72098 · `Portrait` ×56242 · `Vertical, Horizontal` ×3471 · `Vertical` ×2197 · `Horizontal` ×1459 · `Forward Facing` ×213 · `Landscape, Portrait` ×212 · `Front` ×162 · `Horizontal & Vertical` ×87 · `Level` ×83 · `Horizontal or Vertical` ×53 · `Square` ×45 · `Left Hand Facing` ×44 · `Reversible` ×42 · `Right Hand Facing` ×41 · `Vertical or Horizontal` ×40 · `Symmetrical` ×27 · `Horizontal and Vertical` ×25 · `Drivers Side` ×23 · `Rear` ×23 · `Both` ×21 · `Both Horizontal & Vertical` ×18 · `Vertical and Horizontal` ×12 · `2` ×12 · `Landscape or Portrait` ×11 · `Center` ×11 · `Wall Hanging` ×8 · `Wall` ×8 · `Abstract` ×7 · `Square Canvas` ×6 · `Flowers` ×5

*F6 separateurs* — exemples :

- `Landscape, Portrait`
- `Horizontal & Vertical`
- `Vertical, Horizontal`
- `Both Horizontal & Vertical`

### `hasPowerSource` — 138 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 9, F7 numeriques 7**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Battery Powered` ×69738 · `Corded Electric` ×46402 · `Solar Powered` ×1886 · `Handheld` ×1483 · `Manual` ×1139 · `Gas Powered` ×784 · `Induction` ×583 · `USB` ×489 · `Air Powered` ×384 · `Wind Powered` ×327

Liste complète : `listes/Home_and_Kitchen.txt`.

*F6 separateurs* — exemples :

- `1 Phase 115v, 60hz`
- `Corded Electric, Found in Image`
- `Matches, Lighters`
- `Corded Electric, Battery Powered`
- `Battery-powered, Usb`
- `Clock Mechanism Runs on Battery, Light Runs on Electricity`
- `Battery & Usb Powered`
- `Usb & Battery Powered`

*F7 numeriques* — exemples :

- `110v`
- `110 Ac`
- `110 Outlet`
- `120 Volts`
- `110`
- `120v`
- `120 Volt`

### `hasItemForm` — 655 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 54%, F6 separateurs 33, F8 casse 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Standard Packaging` ×63348 · `Sticks` ×5227 · `Sheet` ×3484 · `Bag` ×3043 · `Liners` ×2118 · `Sheets` ×2035 · `Advent Calendar` ×2006 · `Liner` ×1615 · `Spray` ×1473 · `Box` ×1393

Liste complète : `listes/Home_and_Kitchen.txt`.

*F3 hapax* — exemples :

- `Tin`
- `Printed Open-faced Box`
- `Glass (handmade Not Pressed)`
- `Retail Packaging`
- `White`
- `Save Foam Package`
- `Capsules, Powder`
- `Wallet`

*F6 separateurs* — exemples :

- `Capsules, Powder`
- `Teabags, Bagged`
- `CD, Digital`
- `DVD, Collector's Edition`
- `Live, Color`
- `Bar, Wafer`
- `Custom & Personalized Product`
- `Comb, Stick, Syrup`

*F8 casse* — exemples :

- `LINER / Liner`
- `LINERS / Liners`

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC09-Heavy Plus` ×20747 · `LC08-Heavy` ×17431 · `LC03-Light` ×10869 · `LC01-Ultra Light` ×10494 · `LC10-Very Heavy` ×7941 · `LC07-Medium Heavy` ×5918 · `LC02-Very Light` ×5660 · `LC11-Ultra Heavy` ×4220 · `LC04-Light Medium` ×4035 · `LC05-Medium` ×2896 · `LC12-Industrial` ×1820 · `LC06-Medium Plus` ×1811

### `hasReusability` — 80 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Reusable` ×29315 · `Single Use` ×21319 · `Rechargeable` ×565 · `Resealable` ×521 · `Slider` ×109 · `Reusable,resealable` ×109 · `Zipper` ×89 · `Reusable,disposable` ×87 · `Heat Sealable` ×76 · `Resealable,zipper` ×68

Liste complète : `listes/Home_and_Kitchen.txt`.

*F6 separateurs* — exemples :

- `General Removable Cleaning, Reusable`
- `Reusable & Washable`

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×22158

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×15310

### `hasBladeLengthCategory` — 8 valeurs distinctes

**Drapeaux : F12 effondrement /13**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL06-Long` ×4081 · `BL05-Medium` ×2999 · `BL04-Medium Short` ×2536 · `BL03-Short` ×1547 · `BL07-Very Long` ×636 · `BL08-Extra Long` ×277 · `BL02-Very Short` ×266 · `BL01-Micro` ×231

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×7002

