# Appliances — vocabulaire des relations

35 relations, 845936 triplets, 7217 valeurs distinctes au total. **20 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 312 273 | 100 | 245 | 8% | 0.00 | F1 ouverte |
| `hasMainCategory` | 89 639 | 30 | 11 | 13% | 0.00 | F6 separateurs 12 |
| `hasBrand` | 80 701 | 3 280 | 9827 | 0% | 0.04 | F1 ouverte |
| `hasWeightCategory` | 71 155 | 15 | 10 | 0% | 0.00 | — |
| `hasPriceRange` | 46 724 | 6 | 3 | 0% | 0.00 | — |
| `hasVolumeCategory` | 36 316 | 15 | 6 | 0% | 0.00 | — |
| `hasPackSize` | 33 588 | 5 | 3 | 0% | 0.00 | — |
| `hasMaterial` | 29 220 | 813 | 963 | 65% | 0.03 | F1 ouverte, F3 hapax 65%, F9 artefacts 1 |
| `hasColor` | 24 663 | 78 | 244 | 0% | 0.00 | F1 ouverte |
| `hasSpecialFeature` | 16 243 | 401 | 360 | 2% | 0.02 | F1 ouverte |
| `hasStyle` | 12 705 | 146 | 246 | 0% | 0.01 | F1 ouverte, F7 numeriques 13 |
| `hasIncludedComponent` | 11 790 | 101 | 93 | 0% | 0.01 | F1 ouverte |
| `hasMountingType` | 9 823 | 70 | 60 | 0% | 0.01 | F1 ouverte, F6 separateurs 1 |
| `hasCertification` | 9 726 | 70 | — | 3% | 0.01 | F1 ouverte, F6 separateurs 15 |
| `hasFinish` | 9 416 | 77 | 74 | 0% | 0.01 | F1 ouverte |
| `hasVoltage` | 8 007 | 44 | 72 | 0% | 0.01 | F6 separateurs 2 |
| `hasCountryOfOrigin` | 7 402 | 17 | 22 | 0% | 0.00 | F6 separateurs 1 |
| `hasFormFactor` | 6 068 | 52 | 24 | 0% | 0.01 | F6 separateurs 6 |
| `hasSize` | 5 042 | 1 676 | 2729 | 78% | 0.33 | F1 ouverte, F3 hapax 78%, F6 separateurs 21 |
| `hasPowerSource` | 4 707 | 11 | 19 | 0% | 0.00 | — |
| `hasControlType` | 4 169 | 25 | 16 | 0% | 0.01 | F5 longues 1 |
| `hasCompatibleDevice` | 4 065 | 42 | 34 | 0% | 0.01 | F6 separateurs 2 |
| `hasFuelType` | 3 669 | 20 | — | 0% | 0.01 | F5 longues 1, F6 separateurs 9 |
| `hasAgeRange` | 1 904 | 7 | 2 | 29% | 0.00 | — |
| `hasCapacityCategory` | 1 627 | 10 | 5 | 0% | 0.01 | — |
| `hasReusability` | 1 336 | 3 | 6 | 0% | 0.00 | — |
| `hasTargetAudience` | 1 307 | 12 | 1 | 8% | 0.01 | — |
| `hasItemForm` | 1 023 | 52 | 75 | 48% | 0.05 | F6 separateurs 3, F7 numeriques 3 |
| `hasCareInstruction` | 756 | 9 | 6 | 0% | 0.01 | F6 separateurs 1 |
| `hasClosureType` | 391 | 9 | 10 | 0% | 0.02 | — |
| `hasBatteryInclusion` | 149 | 1 | 1 | 0% | 0.01 | — |
| `hasBatteryRequirement` | 146 | 1 | 0 | 0% | 0.01 | — |
| `hasAvailabilityStatus` | 99 | 1 | 0 | 0% | 0.01 | — |
| `hasLoadCategory` | 74 | 12 | 2 | 17% | 0.16 | — |
| `hasBladeLengthCategory` | 13 | 6 | 3 | 33% | 0.46 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasColor` ↔ `hasMaterial` | 20 | `Black`, `Blue`, `Glass`, `Gold`, `Green`, `Grey` |
| `hasColor` ↔ `hasFinish` | 19 | `Aluminum`, `Black`, `Blue`, `Brass`, `Brown`, `Clear` |
| `hasFinish` ↔ `hasMaterial` | 19 | `Black`, `Blue`, `Bronze`, `Chrome`, `Copper`, `Glass` |
| `hasMaterial` ↔ `hasSpecialFeature` | 15 | `37 DB Quiet`, `AMC-goods`, `Chlorine`, `Durable`, `Filter`, `Good Water` |
| `hasSpecialFeature` ↔ `hasStyle` | 12 | `60Hz`, `Adjustable`, `Compact`, `Filter`, `Freezer`, `Handle` |
| `hasIncludedComponent` ↔ `hasSpecialFeature` | 11 | `Dishwasher`, `Filter`, `Freezer`, `Grease Filter`, `Lid`, `Lock` |
| `hasIncludedComponent` ↔ `hasStyle` | 11 | `Basket`, `Drain Pump`, `Filter`, `Freezer`, `Grill`, `Hose` |
| `hasIncludedComponent` ↔ `hasMaterial` | 9 | `Case`, `Charcoal Filter`, `Dryer`, `Filter`, `Filters`, `Screw` |
| `hasFormFactor` ↔ `hasSpecialFeature` | 7 | `Compact`, `Dishwasher`, `Door`, `Foldable`, `Magnetic`, `Side by Side` |
| `hasItemForm` ↔ `hasStyle` | 7 | `1 Pack`, `2 Pcs`, `Bag`, `Bar`, `Bottle`, `Disc` |
| `hasMaterial` ↔ `hasStyle` | 6 | `4 Pack`, `Filter`, `Standard`, `Water Filter`, `White`, `Wick` |
| `hasCertification` ↔ `hasSpecialFeature` | 5 | `ADA Compliant`, `AMC-goods`, `Energy Star`, `Maytag`, `UL` |
| `hasMountingType` ↔ `hasSpecialFeature` | 5 | `Built-in`, `Countertop`, `Door`, `Easy to Install`, `Portable` |
| `hasColor` ↔ `hasStyle` | 4 | `Brass`, `Flower`, `Stainless Steel`, `White` |
| `hasCompatibleDevice` ↔ `hasMaterial` | 4 | `All`, `Breville`, `Dryer`, `Furnace` |
| `hasControlType` ↔ `hasSpecialFeature` | 4 | `Full Console`, `Remote Control`, `Touch`, `Touch Control` |
| `hasFinish` ↔ `hasStyle` | 4 | `Brass`, `Rustic`, `Stainless Steel`, `White` |
| `hasFormFactor` ↔ `hasIncludedComponent` | 4 | `Adapter`, `Case`, `Cover`, `Dishwasher` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasCategory` ↔ `hasIncludedComponent` | 3 | `Accessories`, `Filters`, `Handles` |
| `hasCompatibleDevice` ↔ `hasIncludedComponent` | 3 | `Dryer`, `Range Hood`, `Refrigerator` |
| `hasCompatibleDevice` ↔ `hasSpecialFeature` | 3 | `Refrigerator`, `Washer`, `Washing Machine` |
| `hasControlType` ↔ `hasIncludedComponent` | 3 | `Knob`, `Remote`, `Remote Control` |
| `hasFinish` ↔ `hasSpecialFeature` | 3 | `Magnetic`, `Non Stick`, `Stainless Steel` |
| `hasFormFactor` ↔ `hasMountingType` | 3 | `Door`, `Freestanding`, `Under Cabinet` |

## Le vocabulaire, relation par relation

### `hasCategory` — 100 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Accessories` ×76585 · `Parts` ×71312 · `Dryer Parts` ×15352 · `Refrigerator Parts` ×14244 · `Replacement Parts` ×13784 · `Ice Makers` ×6860 · `Range Parts` ×6213 · `Washer Parts` ×6145 · `Water Filters` ×5896 · `Refrigerators` ×5354

Liste complète : `listes/Appliances.txt`.

### `hasMainCategory` — 30 valeurs distinctes

**Drapeaux : F6 separateurs 12**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Tools & Home Improvement` ×42687 · `Appliances` ×25571 · `Amazon Home` ×13912 · `Industrial & Scientific` ×5521 · `Automotive` ×568 · `Health & Personal Care` ×268 · `All Electronics` ×168 · `Sports & Outdoors` ×124 · `Grocery` ×95 · `Cell Phones & Accessories` ×85 · `Musical Instruments` ×83 · `Baby` ×82 · `AMAZON FASHION` ×71 · `All Beauty` ×68 · `Office Products` ×68 · `Computers` ×57 · `Pet Supplies` ×49 · `Camera & Photo` ×39 · `Toys & Games` ×38 · `Arts, Crafts & Sewing` ×33 · `Home Audio & Theater` ×31 · `Portable Audio & Accessories` ×5 · `Books` ×4 · `Car Electronics` ×4 · `Premium Beauty` ×2 · `Digital Music` ×2 · `GPS & Navigation` ×1 · `Video Games` ×1 · `Software` ×1 · `Movies & TV` ×1

*F6 separateurs* — exemples :

- `Industrial & Scientific`
- `Tools & Home Improvement`
- `Sports & Outdoors`
- `Health & Personal Care`
- `Camera & Photo`
- `Arts, Crafts & Sewing`
- `Cell Phones & Accessories`
- `Toys & Games`

### `hasBrand` — 3 280 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Whirlpool` ×8237 · `GE` ×4238 · `Frigidaire` ×3967 · `SAMSUNG` ×2172 · `LG` ×1784 · `UpStart Components` ×1544 · `Upstart Battery` ×1458 · `Supplying Demand` ×1083 · `ForeverPRO` ×1024 · `General Electric` ×890

Liste complète : `listes/Appliances.txt`.

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W06-Light Plus` ×8806 · `W05-Light` ×8429 · `W07-Light Medium` ×7765 · `W04-Very Light` ×6787 · `W15-Extreme` ×6697 · `W01-Micro` ×5244 · `W03-Ultra Light` ×5146 · `W02-Feather` ×5140 · `W08-Medium` ×5112 · `W09-Medium Plus` ×3703 · `W10-Medium Heavy` ×2889 · `W11-Heavy` ×1987 · `W14-Ultra Heavy` ×1295 · `W13-Very Heavy` ×1191 · `W12-Heavy Plus` ×964

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×16402 · `25-50` ×11579 · `50-100` ×6470 · `0-10` ×5632 · `100-250` ×4392 · `250+` ×2249

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×5937 · `S09-Medium Plus` ×4025 · `S05-Small` ×3905 · `S07-Small Medium` ×3119 · `S10-Medium Large` ×3108 · `S11-Large` ×2871 · `S06-Small Plus` ×2555 · `S02-Tiny` ×2481 · `S15-Massive` ×2065 · `S12-Large Plus` ×1582 · `S04-Very Small` ×1341 · `S14-Extra Large` ×1061 · `S13-Very Large` ×824 · `S03-Mini` ×793 · `S01-Micro` ×649

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×27466 · `2-3 Pack` ×2528 · `4-6 Pack` ×1829 · `Bulk (13+)` ×1278 · `7-12 Pack` ×487

### `hasMaterial` — 813 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 65%, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Metal` ×11687 · `Plastic` ×6527 · `Paper` ×1193 · `Rubber` ×1031 · `Polyester` ×969 · `Glass` ×898 · `Carbon` ×654 · `Ceramic` ×520 · `Activated Carbon` ×406 · `Carbon Fiber` ×343

Liste complète : `listes/Appliances.txt`.

*F3 hapax* — exemples :

- `Actviated Carbon`
- `With Non-polluting`
- `Safe`
- `Fabrics`
- `Rectangular - 2pcs`
- `VF-PS-SS-S-A4`
- `Teflon Coated Cloth`
- `Beeper`

*F9 artefacts* — exemples :

- `No Questions Asked!🍁`

### `hasColor` — 78 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `White` ×6622 · `Black` ×5136 · `Stainless Steel` ×3483 · `Silver` ×2229 · `Grey` ×1334 · `Red` ×1310 · `Blue` ×931 · `Multicolor` ×581 · `Clear` ×427 · `Brown` ×352

Liste complète : `listes/Appliances.txt`.

### `hasSpecialFeature` — 401 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Easy to Install` ×2598 · `Portable` ×1208 · `Stainless Steel` ×1075 · `Durable` ×954 · `Compact` ×861 · `Sturdy` ×379 · `Adjustable` ×346 · `Lighting` ×320 · `Lightweight` ×304 · `Led Lights` ×291

Liste complète : `listes/Appliances.txt`.

### `hasStyle` — 146 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 13**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Basket` ×1936 · `Solid` ×1890 · `Modern` ×1530 · `Rectangular` ×1067 · `Cone` ×759 · `Round` ×756 · `Drain Pump` ×631 · `Above Ground` ×609 · `Disk` ×357 · `Compatible` ×342

Liste complète : `listes/Appliances.txt`.

*F7 numeriques* — exemples :

- `2PCS`
- `1pcs`
- `1PC`
- `2 Pack`
- `4 Pack`
- `4PCS`
- `3 Pack`
- `1 Pack`

### `hasIncludedComponent` — 101 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Appliance-replacement-parts` ×2419 · `Knob` ×1229 · `Dishwasher` ×720 · `Appliance Parts` ×701 · `Accessories` ×700 · `LED Lights` ×400 · `Drain Hose` ×255 · `Replacement Part` ×248 · `Manual` ×248 · `Screw` ×245

Liste complète : `listes/Appliances.txt`.

### `hasMountingType` — 70 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Freestanding` ×3046 · `Built-in` ×1343 · `Wall Mount` ×1017 · `Countertop` ×713 · `Drop-in` ×451 · `Tabletop` ×443 · `Door Mount` ×336 · `Under Cabinet Mount` ×246 · `Slide-in` ×200 · `Flange Mount` ×192

Liste complète : `listes/Appliances.txt`.

*F6 separateurs* — exemples :

- `Countertop, Built-in`

### `hasCertification` — 70 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 15**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `NSF` ×2627 · `ANSI` ×1420 · `Energy Star` ×1259 · `Certified frustration-free` ×690 · `WQA` ×642 · `IAPMO` ×543 · `ETL` ×433 · `UL` ×254 · `RoHS` ×200 · `ADA` ×188

Liste complète : `listes/Appliances.txt`.

*F6 separateurs* — exemples :

- `Safe , clean`
- `Certified frustration-free, Not Applicable`
- `ETL Certification for US & CA`
- `NSF 401, 53, 42 &372`
- `NSF/ANSI 42 & 372 CERTIFIED by NSF,WQA&IAMPO`
- `NSF 42, 53, 401 & 372`
- `ETL & CETL`
- `US & Canada CSA Certified`

### `hasFinish` — 77 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Stainless Steel` ×1804 · `Brushed` ×1180 · `Matte` ×1023 · `Polished` ×844 · `Painted` ×710 · `Plastic` ×367 · `Black` ×331 · `Powder Coated` ×329 · `White` ×285 · `Glossy` ×217

Liste complète : `listes/Appliances.txt`.

### `hasVoltage` — 44 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `120 volts` ×3654 · `115 volts` ×1123 · `110 volts` ×1044 · `240 volts` ×671 · `12 volts` ×204 · `220 volts` ×163 · `110 volts (ac)` ×130 · `250 volts` ×115 · `120 volts (ac)` ×109 · `5 volts` ×87 · `230 volts` ×79 · `1.5 volts` ×60 · `125 volts` ×57 · `120` ×54 · `1 volts` ×43 · `115 volts (ac)` ×39 · `24 volts` ×36 · `100 volts` ×31 · `115` ×27 · `13 volts` ×23 · `110` ×21 · `127 volts` ×20 · `240 volts (ac)` ×19 · `12 volts (dc)` ×19 · `130 volts` ×18 · `0.01 volts` ×17 · `9.75 volts` ×14 · `240` ×12 · `9 volts` ×12 · `3 volts` ×12 · `13.6 volts` ×10 · `13 volts (dc)` ×9 · `110 volts, 120 volts` ×9 · `0.1 volts` ×8 · `10 volts` ×8 · `110 volts (dc)` ×7 · `9.75 volts (dc)` ×6 · `208 volts` ×6 · `5 volts (dc)` ×6 · `28` ×5 · `11.3 volts` ×5 · `120 volts, 115 volts` ×5 · `85 volts` ×5 · `12 volts (ac)` ×5

*F6 separateurs* — exemples :

- `110 volts, 120 volts`
- `120 volts, 115 volts`

### `hasCountryOfOrigin` — 17 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `China` ×4790 · `USA` ×2101 · `Mexico` ×169 · `Korea, Republic Of` ×76 · `Taiwan` ×61 · `Italy` ×39 · `India` ×38 · `Canada` ×23 · `Turkey` ×23 · `Singapore` ×15 · `Japan` ×15 · `Germany` ×14 · `Thailand` ×10 · `Switzerland` ×9 · `Latvia` ×7 · `Vietnam` ×7 · `Netherlands` ×5

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasFormFactor` — 52 valeurs distinctes

**Drapeaux : F6 separateurs 6**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Compact` ×1240 · `Freestanding` ×1163 · `Stand Alone` ×609 · `Built-In` ×604 · `French Door` ×442 · `Front Load` ×379 · `Side by Side` ×324 · `Freezer Top` ×217 · `Slide-In` ×142 · `Freezer Bottom` ×114 · `Mini Fridges` ×68 · `Single_oven` ×66 · `Chest` ×64 · `Top Load` ×61 · `Front_loading` ×56 · `Wine Cellar` ×46 · `Double_oven` ×46 · `Top_loading` ×34 · `Tower` ×26 · `Freezer Top, Compact` ×26 · `Personal` ×22 · `Stackable` ×20 · `French Door, Freezer Bottom` ×20 · `Combo` ×19 · `Flip` ×18 · `Free_standing` ×17 · `Cover` ×17 · `French Door Refrigerators` ×13 · `Dishwasher Rack` ×13 · `Slide` ×12 · `Adapter` ×12 · `Bumper` ×11 · `Dedicated` ×10 · `Top Freezer Refrigerators` ×9 · `Under Cabinet` ×9 · `Side-by-Side Refrigerators` ×9 · `Smartphone` ×9 · `Freezer Less` ×8 · `Freestanding, Built-in` ×8 · `Wall Mounted` ×8 · `Door` ×8 · `Bottom Freezer Refrigerators` ×7 · `Drop-In` ×7 · `Handheld` ×7 · `French Door, Side by Side` ×7 · `Magnetic` ×7 · `Convertible` ×6 · `Built-in, Slide-In` ×6 · `Dishwasher` ×6 · `Freestanding, Slide-In` ×6 · `Foldable` ×5 · `Case` ×5

*F6 separateurs* — exemples :

- `Freezer Top, Compact`
- `French Door, Freezer Bottom`
- `Freestanding, Built-in`
- `Built-in, Slide-In`
- `French Door, Side by Side`
- `Freestanding, Slide-In`

### `hasSize` — 1 676 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 78%, F6 separateurs 21**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `1 count (pack of 1)` ×418 · `regular` ×167 · `2 count (pack of 1)` ×147 · `76.2 cm` ×146 · `1 pack` ×140 · `S` ×131 · `3 count (pack of 1)` ×106 · `M` ×101 · `2 pack` ×90 · `91.4 cm` ×85

Liste complète : `listes/Appliances.txt`.

*F3 hapax* — exemples :

- `aez73293801-5pcs`
- `slide-type`
- `na24t4230fs/aa`
- `5221er1003a`
- `0.3 x 0.4 x 0.4 cm`
- `4" diameter x 8' length`
- `one size fits all`
- `10 x 12 cm`

*F6 separateurs* — exemples :

- `4 inch, 2 pcs`
- `round, gas 4 inches`
- `4 wheel & 4 feet`
- `6" round, 7" round`
- `pulley + belt, 2 pack`
- `43-inch h; 12-inch w`
- `one size, large`
- `6 & 8`

### `hasPowerSource` — 11 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Corded Electric` ×2616 · `Battery Powered` ×1396 · `Gas Powered` ×575 · `Induction` ×39 · `Manual` ×33 · `Hardwire` ×13 · `Powersource` ×9 · `Wired Electric` ×8 · `AC/DC` ×7 · `Air Powered` ×6 · `Propane` ×5

### `hasControlType` — 25 valeurs distinctes

**Drapeaux : F5 longues 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Touch` ×1178 · `Push Button` ×1050 · `Knob` ×919 · `Remote` ×220 · `Fully Integrated` ×165 · `Full Panel` ×125 · `Button Control` ×105 · `Full Console` ×74 · `App` ×54 · `Button` ×38 · `Touch Control` ×30 · `Knobs` ×26 · `Hand Control` ×26 · `Remote Control` ×25 · `Digital Temperature Display` ×22 · `Semi-Integrated` ×21 · `Infrared` ×17 · `Push` ×16 · `Electronic` ×14 · `Jog Dial` ×12 · `Mechanical` ×9 · `Push Button Control Panel (4-Speed Fan Control/Lights/3 Minute AutoTimer with Delayed Shutoff)` ×8 · `Mechanical Knob Control` ×5 · `4 Speeds Touch Control LCD Display and Remote Control` ×5 · `Backlit` ×5

*F5 longues* — exemples :

- `Push Button Control Panel (4-Speed Fan Control/Lights/3 Minute AutoTimer with Delayed Shutoff)`

### `hasCompatibleDevice` — 42 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Coffee Maker` ×1313 · `Washing Machine` ×458 · `Range Hood` ×259 · `Keurig 2.0` ×245 · `Keurig K250` ×234 · `Keurig K200` ×169 · `Mr. Coffee` ×148 · `Cuisinart` ×145 · `Vacuum Cleaner` ×115 · `Breville` ×108 · `Delonghi` ×106 · `Refrigerator` ×99 · `Furnace` ×89 · `Krups` ×84 · `AeroPress` ×71 · `Hamilton Beach` ×59 · `Keurig 2` ×49 · `Air Purifier` ×48 · `All` ×38 · `Air Cleaner` ×28 · `Dryer` ×19 · `Keurig K-Duo` ×18 · `Kaffee Maker` ×18 · `AeroPress, AeroPress Go` ×15 · `Gas` ×14 · `Electric Coil` ×12 · `Hario V60` ×11 · `Washer` ×9 · `Dolce Gusto` ×8 · `Espresso Machine` ×8 · `コーヒーメーカー` ×7 · `Nespresso VertuoLine Capsules` ×7 · `Personal Computer` ×6 · `SAMSUNG` ×6 · `Whirlpool` ×6 · `Smartphone` ×6 · `Desktop` ×5 · `Nespresso` ×5 · `Air Conditioner, Furnace` ×5 · `Shop VAC Wet/Dry` ×5 · `Car` ×5 · `CHEMEX Coffee Maker` ×5

*F6 separateurs* — exemples :

- `Air Conditioner, Furnace`
- `AeroPress, AeroPress Go`

### `hasFuelType` — 20 valeurs distinctes

**Drapeaux : F5 longues 1, F6 separateurs 9**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Electric` ×1980 · `Gas` ×1318 · `Dual Fuel` ×136 · `Liquefied Petroleum Gas` ×53 · `Natural Gas` ×48 · `Gas, Electric, Dual Fuel` ×24 · `Gas, Dual Fuel` ×22 · `Gas, Electric` ×21 · `Wood` ×11 · `Electric, Natural Gas` ×9 · `Liquid Propane` ×7 · `Gas, Liquid Propane` ×6 · `Electric, Gas` ×6 · `Gas, Propane` ×6 · `Charcoal` ×5 · `Electric Induction` ×4 · `Propane` ×4 · `Gas, LPG` ×3 · `Electric- Hardwire- 120/240 Volts Amps:50A - Plug Not Included - Residential Use Only` ×3 · `Natural Gas, Propane` ×3

*F5 longues* — exemples :

- `Electric- Hardwire- 120/240 Volts Amps:50A - Plug Not Included - Residential Use Only`

*F6 separateurs* — exemples :

- `Gas, Electric, Dual Fuel`
- `Gas, Electric`
- `Gas, Liquid Propane`
- `Gas, Dual Fuel`
- `Electric, Gas`
- `Gas, LPG`
- `Electric, Natural Gas`
- `Gas, Propane`

### `hasAgeRange` — 7 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×1823 · `School Age` ×38 · `Infant` ×33 · `Preschool` ×5 · `Toddler` ×3 · `Preteen` ×1 · `Teen` ×1

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP03-Small` ×352 · `CAP10-Massive` ×340 · `CAP08-Very Large` ×223 · `CAP09-Extra Large` ×204 · `CAP04-Medium Small` ×120 · `CAP07-Large` ×113 · `CAP05-Medium` ×88 · `CAP01-Tiny` ×81 · `CAP02-Very Small` ×71 · `CAP06-Medium Large` ×35

### `hasReusability` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Reusable` ×950 · `Single Use` ×384 · `Rechargeable` ×2

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Baby` ×280 · `Unisex` ×274 · `Kids` ×253 · `Adult` ×137 · `Women` ×130 · `Men` ×104 · `Pets` ×88 · `Girls` ×19 · `Toddler` ×10 · `Boys` ×9 · `Teen` ×2 · `Seniors` ×1

### `hasItemForm` — 52 valeurs distinctes

**Drapeaux : F6 separateurs 3, F7 numeriques 3**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Standard Packaging` ×731 · `Sheet` ×82 · `Bag` ×53 · `Liquid` ×44 · `Frustration-Free Packaging` ×17 · `Spray` ×7 · `Balm` ×7 · `Capsule` ×7 · `Aerosol` ×5 · `Paste` ×4 · `Gel` ×4 · `Sheets` ×3 · `Plastic` ×3 · `Pods, Capsule` ×3 · `Ground` ×3 · `Powder` ×3 · `DVD-ROM` ×2 · `Stick` ×2 · `Pods` ×2 · `1 Pack` ×2 · `K-cups` ×2 · `Strip` ×2 · `Dispenser` ×2 · `Cut by the Yard` ×2 · `Wipe` ×2 · `Color` ×2 · `Lotion` ×2 · `Disc` ×1 · `Bottle` ×1 · `Tablet` ×1 · `Knob` ×1 · `Organizer, Wall Calendar` ×1 · `Crystal` ×1 · `Pac` ×1 · `2 Pcs` ×1 · `Cap` ×1 · `Baking_sheet` ×1 · `Granule` ×1 · `Mat` ×1 · `Liner` ×1 · `NTSC, Subtitled` ×1 · `Oil` ×1 · `2oz` ×1 · `Whole Bean` ×1 · `Carton Package` ×1 · `Cream` ×1 · `Box` ×1 · `Eggs` ×1 · `ELLIPTICAL` ×1 · `Absorbent Pad` ×1 · `Magnetic Design` ×1 · `Bar` ×1

*F6 separateurs* — exemples :

- `Organizer, Wall Calendar`
- `Pods, Capsule`
- `NTSC, Subtitled`

*F7 numeriques* — exemples :

- `1 Pack`
- `2 Pcs`
- `2oz`

### `hasCareInstruction` — 9 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Wipe Clean` ×302 · `Hand Wash Only` ×107 · `Wipe with Dry Cloth` ×91 · `Hand Wash` ×69 · `Dishwasher Safe` ×54 · `Oven Safe, Wipe Clean` ×50 · `Machine Wash` ×38 · `Freezer Safe` ×34 · `Wipe with Damp Cloth` ×11

*F6 separateurs* — exemples :

- `Oven Safe, Wipe Clean`

### `hasClosureType` — 9 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Open Top` ×229 · `Snap` ×52 · `Zipper` ×38 · `Twist On` ×21 · `Buckle` ×16 · `Drawstring` ×11 · `Lid` ×11 · `Ear Loop` ×8 · `Twist` ×5

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×149

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×146

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×99

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC11-Ultra Heavy` ×13 · `LC10-Very Heavy` ×11 · `LC12-Industrial` ×10 · `LC01-Ultra Light` ×9 · `LC09-Heavy Plus` ×9 · `LC03-Light` ×5 · `LC02-Very Light` ×5 · `LC04-Light Medium` ×5 · `LC08-Heavy` ×3 · `LC07-Medium Heavy` ×2 · `LC05-Medium` ×1 · `LC06-Medium Plus` ×1

### `hasBladeLengthCategory` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL04-Medium Short` ×4 · `BL07-Very Long` ×3 · `BL01-Micro` ×2 · `BL06-Long` ×2 · `BL02-Very Short` ×1 · `BL03-Short` ×1

