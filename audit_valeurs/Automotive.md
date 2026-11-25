# Automotive — vocabulaire des relations

32 relations, 19548019 triplets, 80735 valeurs distinctes au total. **18 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 7 112 318 | 1 086 | 1171 | 4% | 0.00 | F1 ouverte |
| `hasMainCategory` | 1 968 713 | 37 | 52 | 3% | 0.00 | F6 separateurs 12 |
| `hasBrand` | 1 913 033 | 36 891 | 47844 | 0% | 0.02 | F1 ouverte, F9 artefacts 2 |
| `hasWeightCategory` | 1 561 095 | 15 | 47 | 0% | 0.00 | — |
| `hasPriceRange` | 1 131 903 | 6 | 13 | 0% | 0.00 | — |
| `hasVolumeCategory` | 817 097 | 15 | 33 | 0% | 0.00 | — |
| `hasVehicleFitment` | 667 781 | 26 240 | — | 73% | 0.04 | F1 ouverte, F3 hapax 73%, F9 artefacts 160, F11 troncature 1 |
| `hasMaterial` | 602 224 | 4 346 | 4374 | 63% | 0.01 | F1 ouverte, F3 hapax 63%, F7 numeriques 473, F9 artefacts 22 |
| `hasFinish` | 563 493 | 450 | 598 | 0% | 0.00 | F1 ouverte, F6 separateurs 5, F9 artefacts 1 |
| `hasColor` | 546 919 | 1 215 | 1079 | 0% | 0.00 | F1 ouverte, F7 numeriques 80 |
| `hasPartPosition` | 429 497 | 67 | — | 0% | 0.00 | F1 ouverte, F6 separateurs 3 |
| `hasSpecialFeature` | 402 788 | 7 582 | 1794 | 7% | 0.02 | F1 ouverte, F6 separateurs 84, F7 numeriques 530, F9 artefacts 36, F11 troncature 1 |
| `hasCountryOfOrigin` | 336 105 | 76 | 148 | 0% | 0.00 | F1 ouverte, F6 separateurs 1 |
| `hasStyle` | 292 657 | 1 259 | 1051 | 0% | 0.00 | F1 ouverte, F9 artefacts 2 |
| `hasPackSize` | 282 494 | 5 | 9 | 0% | 0.00 | — |
| `hasMountingType` | 169 688 | 309 | 251 | 0% | 0.00 | F1 ouverte, F6 separateurs 9 |
| `hasFitType` | 166 809 | 69 | 1558 | 1% | 0.00 | F1 ouverte, F5 longues 8, F6 separateurs 5, F12 effondrement /23 |
| `hasTargetAudience` | 123 416 | 12 | 12 | 0% | 0.00 | — |
| `hasAgeRange` | 94 063 | 8 | 17 | 0% | 0.00 | — |
| `hasLightSource` | 73 372 | 205 | — | 0% | 0.00 | F1 ouverte, F7 numeriques 14, F9 artefacts 5 |
| `hasReusability` | 57 947 | 9 | 37 | 56% | 0.00 | F5 longues 1, F6 separateurs 2 |
| `hasClosureType` | 47 253 | 72 | 106 | 3% | 0.00 | F1 ouverte, F6 separateurs 2 |
| `hasIncludedComponent` | 43 367 | 281 | 178 | 0% | 0.01 | F1 ouverte |
| `hasItemForm` | 35 788 | 383 | 442 | 59% | 0.01 | F1 ouverte, F3 hapax 59%, F6 separateurs 8 |
| `hasLoadCategory` | 30 097 | 12 | 51 | 0% | 0.00 | — |
| `hasAvailabilityStatus` | 26 350 | 1 | 3 | 0% | 0.00 | — |
| `hasCapacityCategory` | 22 957 | 10 | 20 | 0% | 0.00 | — |
| `hasPowerSource` | 16 335 | 45 | 34 | 0% | 0.00 | — |
| `hasCareInstruction` | 10 480 | 19 | 24 | 0% | 0.00 | — |
| `hasBatteryInclusion` | 1 034 | 1 | 2 | 0% | 0.00 | — |
| `hasBatteryRequirement` | 855 | 1 | 1 | 0% | 0.00 | — |
| `hasBladeLengthCategory` | 91 | 8 | 8 | 0% | 0.09 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasCategory` ↔ `hasIncludedComponent` | 22 | `Accessories`, `Batteries`, `Bed`, `Body`, `Brackets`, `Brake` |
| `hasFinish` ↔ `hasItemForm` | 16 | `Foam`, `Glass`, `Leather`, `Metal`, `Metallic`, `Oil` |
| `hasIncludedComponent` ↔ `hasItemForm` | 15 | `Aerosol`, `Bag`, `Battery`, `Bottle`, `Brush`, `Clip` |
| `hasFinish` ↔ `hasIncludedComponent` | 11 | `As Shown`, `Black`, `Filter`, `Glass`, `Latch`, `Mirror` |
| `hasClosureType` ↔ `hasMountingType` | 10 | `Clip`, `Foldable`, `Hook`, `Latch`, `Magnets`, `Screw` |
| `hasItemForm` ↔ `hasMountingType` | 10 | `Clip`, `Foldable`, `Glue`, `Holder`, `Spray`, `Stick` |
| `hasIncludedComponent` ↔ `hasMountingType` | 9 | `Bolt`, `Bracket`, `Clip`, `Door`, `Hook`, `Latch` |
| `hasCategory` ↔ `hasItemForm` | 8 | `ABS`, `Car`, `Cartridges`, `Fluids`, `Paint`, `Putty` |
| `hasCategory` ↔ `hasMountingType` | 7 | `Floor`, `Magnets`, `Pinion`, `Rack`, `Straps`, `Truck Bed` |
| `hasClosureType` ↔ `hasIncludedComponent` | 5 | `Clip`, `Hook`, `Latch`, `Lid`, `Screw` |
| `hasCategory` ↔ `hasFinish` | 4 | `Exterior`, `Interior`, `Polishing`, `Valve Cover` |
| `hasFitType` ↔ `hasItemForm` | 4 | `Car`, `Custom`, `Standard`, `Universal` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasClosureType` ↔ `hasItemForm` | 3 | `Clip`, `Foldable`, `Roll` |
| `hasFinish` ↔ `hasFitType` | 3 | `Direct Fit`, `Sleek`, `Standard` |
| `hasFinish` ↔ `hasMountingType` | 3 | `Adhesive`, `Easy Installation`, `Latch` |
| `hasCategory` ↔ `hasClosureType` | 2 | `Magnets`, `Ring` |
| `hasClosureType` ↔ `hasFinish` | 2 | `Latch`, `Magnetic` |
| `hasFinish` ↔ `hasPowerSource` | 2 | `Charcoal`, `Oil` |
| `hasFitType` ↔ `hasMountingType` | 2 | `Direct Replacement`, `Universal` |
| `hasIncludedComponent` ↔ `hasPowerSource` | 2 | `Adapter`, `Manual` |
| `hasLightSource` ↔ `hasMountingType` | 2 | `Universal`, `Universal Fit` |
| `hasMountingType` ↔ `hasPowerSource` | 2 | `Found in Image`, `Plug and Play` |
| `hasBatteryInclusion` ↔ `hasIncludedComponent` | 1 | `Batteries Included` |
| `hasCategory` ↔ `hasFitType` | 1 | `Car` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasPartPosition` ↔ `hasVehicleFitment` | 63 | **146 257** | 429 256 | 146 257 | `Front` 152944/53403 · `Rear` 125655/44714 · `Right` 51628/16450 · `Left` 29213/9147 |
| `hasCategory` ↔ `hasVehicleFitment` | 24 | **55 069** | 609 777 | 346 933 | `Motorcycle` 264433/32620 · `Passenger Car` 9451/36410 · `Car` 6507/189522 · `SUV` 5157/21548 |
| `hasColor` ↔ `hasFinish` | 103 | **50 027** | 493 896 | 422 638 | `Black` 202020/24110 · `Silver` 63223/5293 · `Stainless Steel` 2007/10902 · `Primed` 1925/2391 |
| `hasFinish` ↔ `hasMaterial` | 104 | **41 756** | 437 224 | 516 295 | `Metal` 13866/201583 · `Plastic` 7237/112108 · `Chrome` 28909/5215 · `Zinc` 8807/3633 |
| `hasStyle` ↔ `hasVehicleFitment` | 108 | **18 789** | 57 251 | 503 721 | `Car` 12165/189522 · `Cars` 3057/9130 · `Truck` 687/61029 · `Trucks` 272/5167 |
| `hasCategory` ↔ `hasSpecialFeature` | 106 | **17 392** | 2 978 036 | 20 118 | `Car` 6507/3122 · `Exterior` 5879/2176 · `Motorcycle` 264433/1755 · `Heavy Duty` 4764/1310 |
| `hasSpecialFeature` ↔ `hasVehicleFitment` | 450 | **17 288** | 26 882 | 575 910 | `Car` 3122/189522 · `Motorcycle` 1755/32620 · `Front` 1579/53403 · `Truck` 1411/61029 |
| `hasSpecialFeature` ↔ `hasStyle` | 274 | **15 868** | 72 061 | 210 217 | `Car` 3122/12165 · `Adjustable` 7459/1487 · `Portable` 7051/1318 · `Heavy Duty` 1310/2148 |
| `hasCategory` ↔ `hasStyle` | 30 | **12 623** | 802 030 | 18 584 | `Car` 6507/12165 · `Heavy Duty` 4764/2148 · `Safety` 7449/1251 · `Body` 217624/883 |
| `hasFitType` ↔ `hasStyle` | 14 | **6 511** | 63 829 | 108 561 | `Custom` 11308/5938 · `Universal` 47657/191 · `Standard` 4469/124 · `Classic` 76/9375 |
| `hasColor` ↔ `hasMaterial` | 98 | **4 849** | 448 908 | 464 921 | `Silver` 63223/1361 · `Carbon Fiber` 1073/7134 · `Black` 202020/311 · `Stainless` 267/1367 |
| `hasColor` ↔ `hasSpecialFeature` | 165 | **3 791** | 469 697 | 93 773 | `Clear Lens` 1737/374 · `Steel` 206/170 · `Front` 165/1579 · `Aluminized Steel` 505/153 |
| `hasFinish` ↔ `hasSpecialFeature` | 98 | **3 787** | 372 039 | 94 204 | `Clear Lens` 2287/374 · `Reflective` 366/2715 · `Plastic` 7237/216 · `Steel` 3081/170 |
| `hasColor` ↔ `hasStyle` | 159 | **3 368** | 461 670 | 69 839 | `Colorful` 999/447 · `Silver` 63223/388 · `Regular` 3554/125 · `Custom` 121/5938 |
| `hasClosureType` ↔ `hasSpecialFeature` | 10 | **3 119** | 8 081 | 11 740 | `Foldable` 2499/3698 · `Adjustable` 260/7459 · `Magnetic` 404/189 · `Locking` 909/63 |
| `hasBrand` ↔ `hasSpecialFeature` | 168 | **3 064** | 88 808 | 11 485 | `Car` 291/3122 · `New` 241/771 · `Aftermarket` 3136/183 · `Jeep` 562/131 |
| `hasBrand` ↔ `hasVehicleFitment` | 141 | **2 803** | 71 579 | 233 988 | `Jeep` 562/4036 · `Car` 291/189522 · `Polaris` 3311/287 · `Universal` 120/390 |
| `hasBrand` ↔ `hasCategory` | 30 | **2 611** | 25 334 | 792 971 | `Decals` 1514/87576 · `Fuel` 356/478 · `Car` 291/6507 · `Body Armor` 105/601 |
| `hasBrand` ↔ `hasStyle` | 106 | **2 590** | 13 174 | 32 675 | `Car` 291/12165 · `Stickers` 274/347 · `Universal` 120/191 · `Diamond` 107/424 |
| `hasPartPosition` ↔ `hasSpecialFeature` | 12 | **2 499** | 403 447 | 2 499 | `Front` 152944/1579 · `Rear` 125655/391 · `Inner` 4690/157 · `Outer` 3674/141 |
| `hasMaterial` ↔ `hasSpecialFeature` | 172 | **2 210** | 467 253 | 111 648 | `Plastic` 112108/216 · `Elastic` 146/261 · `Black` 311/131 · `Chrome` 5215/120 |
| `hasFinish` ↔ `hasStyle` | 49 | **2 192** | 182 162 | 13 308 | `Silver` 5293/388 · `Reflective` 366/224 · `Sleek` 198/893 · `Solid` 148/9408 |
| `hasMountingType` ↔ `hasSpecialFeature` | 40 | **1 878** | 31 840 | 15 138 | `Window` 9842/461 · `Foldable` 266/3698 · `Door` 218/1017 · `Engine` 486/155 |
| `hasIncludedComponent` ↔ `hasSpecialFeature` | 68 | **1 781** | 10 190 | 7 803 | `Mirror` 616/205 · `Window Regulator` 227/108 · `Motorcycle` 93/1755 · `Power` 80/448 |
| `hasIncludedComponent` ↔ `hasStyle` | 25 | **1 594** | 5 125 | 2 096 | `Body` 847/883 · `Manual` 198/263 · `Motorcycle` 93/173 · `Auto Part` 82/70 |
| `hasMaterial` ↔ `hasStyle` | 76 | **1 583** | 75 185 | 33 287 | `Silver` 1361/388 · `Diamond` 193/424 · `Magnet` 157/232 · `Leather` 21126/141 |
| `hasItemForm` ↔ `hasMaterial` | 25 | **1 507** | 19 646 | 320 404 | `Foam` 455/3005 · `Gel` 628/281 · `Oil` 1818/222 · `Aerosol` 5925/192 |
| `hasReusability` ↔ `hasSpecialFeature` | 3 | **1 424** | 57 909 | 1 853 | `Reusable` 883/1312 · `Rechargeable` 514/297 · `Single Use` 56512/244 |
| `hasLightSource` ↔ `hasSpecialFeature` | 26 | **1 408** | 63 621 | 6 843 | `Halogen` 11367/886 · `Low Beam` 243/134 · `High` 92/103 · `LED` 50837/68 |

## Le vocabulaire, relation par relation

### `hasCategory` — 1 086 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Replacement Parts` ×851936 · `Parts` ×292952 · `Motorcycle` ×264433 · `Powersports` ×264433 · `Accessories` ×263558 · `Exterior Accessories` ×253790 · `Body` ×217624 · `Interior Accessories` ×186971 · `Trim` ×173163 · `Lights` ×139004

Liste complète : `listes/Automotive.txt`.

### `hasMainCategory` — 37 valeurs distinctes

**Drapeaux : F6 separateurs 12**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Automotive` ×1717732 · `Tools & Home Improvement` ×65136 · `Industrial & Scientific` ×58904 · `Amazon Home` ×42016 · `AMAZON FASHION` ×26590 · `Sports & Outdoors` ×19643 · `Car Electronics` ×7242 · `Health & Personal Care` ×5778 · `All Electronics` ×5676 · `Cell Phones & Accessories` ×4590 · `Toys & Games` ×2508 · `Computers` ×2185 · `Arts, Crafts & Sewing` ×1715 · `Office Products` ×1703 · `Appliances` ×1506 · `Home Audio & Theater` ×1245 · `Baby` ×981 · `All Beauty` ×962 · `Musical Instruments` ×734 · `Pet Supplies` ×597 · `Camera & Photo` ×331 · `Books` ×299 · `GPS & Navigation` ×153 · `Grocery` ×106 · `Portable Audio & Accessories` ×80 · `Software` ×68 · `Video Games` ×62 · `Handmade` ×43 · `Buy a Kindle` ×42 · `Digital Music` ×40 · `Movies & TV` ×17 · `Premium Beauty` ×12 · `Amazon Devices` ×7 · `Entertainment` ×5 · `Collectible Coins` ×2 · `Fine Art` ×2 · `Sports Collectibles` ×1

*F6 separateurs* — exemples :

- `Industrial & Scientific`
- `Tools & Home Improvement`
- `Cell Phones & Accessories`
- `Arts, Crafts & Sewing`
- `Sports & Outdoors`
- `Health & Personal Care`
- `Home Audio & Theater`
- `Portable Audio & Accessories`

### `hasBrand` — 36 891 valeurs distinctes

**Drapeaux : F1 ouverte, F9 artefacts 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Dorman` ×25322 · `ACDelco` ×21288 · `Evan Fischer` ×11258 · `Honda` ×9557 · `Detroit Axle` ×9343 · `WeatherTech` ×8918 · `A-Premium` ×8625 · `Caltric` ×8478 · `ECCPP` ×7786 · `Standard Motor Products` ×7233

Liste complète : `listes/Automotive.txt`.

*F9 artefacts* — exemples :

- `CYK www. CoverYourKey .de`
- `www.FanNut.com`

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W05-Light` ×151766 · `W06-Light Plus` ×150548 · `W07-Light Medium` ×140990 · `W11-Heavy` ×125038 · `W04-Very Light` ×112587 · `W13-Very Heavy` ×110237 · `W15-Extreme` ×95031 · `W12-Heavy Plus` ×92335 · `W10-Medium Heavy` ×92297 · `W03-Ultra Light` ×91510 · `W09-Medium Plus` ×89713 · `W08-Medium` ×89468 · `W01-Micro` ×75971 · `W14-Ultra Heavy` ×75636 · `W02-Feather` ×67968

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×293454 · `25-50` ×252222 · `50-100` ×210508 · `100-250` ×180799 · `0-10` ×124603 · `250+` ×70317

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×119371 · `S11-Large` ×109586 · `S09-Medium Plus` ×85878 · `S10-Medium Large` ×84575 · `S07-Small Medium` ×72935 · `S12-Large Plus` ×70574 · `S06-Small Plus` ×52163 · `S13-Very Large` ×49590 · `S05-Small` ×42032 · `S14-Extra Large` ×33607 · `S04-Very Small` ×25508 · `S02-Tiny` ×23570 · `S03-Mini` ×20631 · `S15-Massive` ×14765 · `S01-Micro` ×12312

### `hasVehicleFitment` — 26 240 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 73%, F9 artefacts 160, F11 troncature 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Car` ×189522 · `Truck` ×61029 · `Front` ×53403 · `Rear` ×44714 · `Passenger Car` ×36410 · `Motorcycle` ×32620 · `SUV` ×21548 · `Right` ×16450 · `ATV` ×15485 · `Left` ×9147

Liste complète : `listes/Automotive.txt`.

*F11 troncature* — exemples :

- `Softail Springer FXSTS: 1988–2006.......`

*F3 hapax* — exemples :

- `TRAIL BLAZER 330`
- `TRAIL BOSS 330`
- `MAGNUM 330 4X4`
- `Do Not Fit Models with Vinyl Flooring`
- `Custom Fit -- Chevrolet Malibu`
- `Compatible for 2007-2016 GMC Acadia`
- `Compatible for 2009-2017 Chevy Traverse`
- `Compatible for 2007-2010 Saturn Outlook`

*F9 artefacts* — exemples :

- `🚘1993-2002 for Chevy Camaro`
- `🚘1982-2002 for Pontiac Firebird`
- `🚙1984-2007 for Dodge Caravan`
- `🚙1989-2007 for Dodge Grand Caravan`
- `🚗2000 2001 2002... See More`
- `🚙1986-1990 for Jeep Comanche`
- `🚘1998-2002 for Mazda 626`
- `🚙2000 2001... See More`

### `hasMaterial` — 4 346 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 63%, F7 numeriques 473, F9 artefacts 22**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Metal` ×201583 · `Plastic` ×112108 · `Polyester` ×51811 · `Rubber` ×41924 · `Vinyl` ×37789 · `Leather` ×21126 · `Glass` ×17216 · `Ceramic` ×11560 · `Nylon` ×11430 · `Copper` ×8027

Liste complète : `listes/Automotive.txt`.

*F3 hapax* — exemples :

- `Vinyl Top W`
- `Thermoplactic Elastomer (TPE)`
- `29858`
- `PV`
- `Frame-TPU Lens-PC`
- `Oxford Waterproof Fabric`
- `Nano Glitter`
- `And Zinc Alloy`

*F7 numeriques* — exemples :

- `29858`
- `15 Flute`
- `1665`
- `316`
- `5.71`
- `119.99`
- `1 Pack`
- `23964`

*F9 artefacts* — exemples :

- `👍High-grade Chip Durable`
- `👍Lightweight`
- `🏆Premium Aviation Alloy`
- `🚘Premium Alloy`
- `🚘 Real-time Monitoring`
- `👍High-quality Materials`
- `🥇Premium Aerospace Alloys🥇`
- `💝Slim Fit&Great Grip`

### `hasFinish` — 450 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 5, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Machined` ×100271 · `Painted` ×92001 · `Powder Coated` ×59269 · `Smooth` ×30481 · `Chrome` ×28909 · `Polished` ×28153 · `Black` ×24110 · `Aluminum` ×18157 · `Metal` ×13866 · `Textured` ×10963

Liste complète : `listes/Automotive.txt`.

*F6 separateurs* — exemples :

- `Ice Black / Red Trim`
- `Ice Black / Blue Trim`
- `No, Chrome`
- `No, Stainless Steel`
- `Weather Proof, Laminated`

*F9 artefacts* — exemples :

- `🍀premium Aviation Alloy`

### `hasColor` — 1 215 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 80**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Black` ×202020 · `Silver` ×63223 · `White` ×44022 · `Red` ×36914 · `Clear` ×23778 · `Blue` ×23168 · `Grey` ×19398 · `Brown` ×12466 · `Multicolor` ×9944 · `Yellow` ×8366

Liste complète : `listes/Automotive.txt`.

*F7 numeriques* — exemples :

- `5-layer`
- `6000k`
- `2500 Kelvin`
- `12v`
- `24v`
- `6000 Kelvin`
- `6500 Kelvin`
- `1 Piece`

### `hasPartPosition` — 67 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 3**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Front` ×152944 · `Rear` ×125655 · `Right` ×51628 · `Left` ×29213 · `Outside` ×14522 · `Inside` ×7744 · `Center` ×7586 · `Bottom` ×4693 · `Inner` ×4690 · `Outer` ×3674

Liste complète : `listes/Automotive.txt`.

*F6 separateurs* — exemples :

- `Rear, Center`
- `Top, Right`
- `Right, Inside`

### `hasSpecialFeature` — 7 582 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 84, F7 numeriques 530, F9 artefacts 36, F11 troncature 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Waterproof` ×72343 · `Easy to Install` ×28648 · `Durable` ×8316 · `Lightweight` ×8025 · `Head Lights` ×7957 · `Adjustable` ×7459 · `Portable` ×7051 · `Rear Lights` ×5791 · `High Beam` ×5093 · `Tread_wear_indicator` ×4828

Liste complète : `listes/Automotive.txt`.

*F11 troncature* — exemples :

- `RAM Trucks & More...`

*F6 separateurs* — exemples :

- `Target Towards Truck & Tow`
- `Plug & Play`
- `Clear & Red Lens`
- `IP68 Waterproof & Dustproof & Shockproof`
- `Dirt & Spills`
- `✅ Stainless Mesh Wrap & Fiber Fill`
- `Manual Telescoping & Folding.`
- `16" & Mm | Hex Size 2: 7`

*F7 numeriques* — exemples :

- `2015 2014`
- `2018 2017 2016 2015 2014 2013 2012 2011`
- `2008 2007 2006 2005 2004`
- `50`
- `2020 2019 2018 2017 2016 2015`
- `2013 2012 2011 2010 2009 2008 2007 2006`
- `150`
- `60`

*F9 artefacts* — exemples :

- `🚘Longer Service Lifetime`
- `🚘Perfect Match with the Original Vehicle`
- `👍Exceed OEM Specification`
- `🚗Better-than-OEM Stopping Power`
- `🚗Great Stopping Power`
- `👉Consistent Performance`
- `👉OE-style Design`
- `🚗Works and Fits Perfectly`

### `hasCountryOfOrigin` — 76 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `China` ×168931 · `USA` ×97175 · `Taiwan` ×32049 · `Mexico` ×11034 · `Japan` ×4980 · `Thailand` ×2848 · `Korea, Republic Of` ×2776 · `India` ×2498 · `Germany` ×2361 · `Canada` ×2227

Liste complète : `listes/Automotive.txt`.

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasStyle` — 1 259 valeurs distinctes

**Drapeaux : F1 ouverte, F9 artefacts 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Modern` ×79384 · `Round` ×17286 · `Car` ×12165 · `Automobile` ×12003 · `Solid` ×9408 · `Classic` ×9375 · `Rectangular` ×8914 · `Custom` ×5938 · `Compatible` ×4826 · `Animal` ×3370

Liste complète : `listes/Automotive.txt`.

*F9 artefacts* — exemples :

- `🎄🚘Shocks Absorbers`
- `👍Pre-programmed`

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×210804 · `2-3 Pack` ×30442 · `4-6 Pack` ×24932 · `7-12 Pack` ×8194 · `Bulk (13+)` ×8122

### `hasMountingType` — 309 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 9**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Adhesive` ×24313 · `Flange Mount` ×19122 · `Door Mount` ×17536 · `Panel Mount` ×14256 · `Bolt-On` ×13029 · `Window` ×9842 · `Screw In` ×6234 · `Pinch Tab` ×6066 · `Windshield Mount` ×4121 · `Handlebar Mount` ×3704

Liste complète : `listes/Automotive.txt`.

*F6 separateurs* — exemples :

- `Mechanical Fasteners / Tape (included)`
- `Handlebar, Rear-view Mirror, Round Rail`
- `Hook, Oe3`
- `Roof / Bolt / Crossbar Mount, Rails`
- `Front & Rear Set`
- `Blade Fuse: Block, Box, Panel or Holder`
- `Screw-in, Bolt-on`
- `Free_standing, Foldable Freestanding`

### `hasFitType` — 69 valeurs distinctes

**Drapeaux : F1 ouverte, F5 longues 8, F6 separateurs 5, F12 effondrement /23**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Vehicle Specific` ×99877 · `Universal` ×47657 · `Custom` ×11308 · `Standard` ×4469 · `Direct Replacement` ×1063 · `Standard Fit` ×855 · `Semi Custom Fit` ×224 · `Semi-fitted` ×159 · `Direct Replacement Accent Purpose LED Bulbs, Please Double Check with Osram Bulb Chart Before Buying` ×135 · `Factory Style` ×130

Liste complète : `listes/Automotive.txt`.

*F5 longues* — exemples :

- `Universal Fits for All Models with 1.25" Engine Guards. Fit for Harley Touring Road King Street Glide Road Glide Electra Glide Softail Standard Softail Springer`
- `Complete Vehicle-specific LED Interior Accent Lighting Kit, Make Sure Your Vehicle Is Listed Before Buying!Complete Vehicle-specific LED Interior Accent Lightin`
- `Fits '09-later Touring Models (except '21-later FLH). Does Not Fit Trike Models. Note: Only Fit for the Motorbike Which Not Modified the Original Fender or Tank`
- `Direct Replacement Accent Purpose LED Bulbs, Please Double Check with Osram Bulb Chart Before Buying`
- `Fog Light Lamp Bulb Headlight Headlamp Xenon White HID Lighting Pair Daytime Running DRL Driving Kit`
- `Please Double Check Your Vehicle Has Enough Clearance/space to Install This Product, Before Buying`
- `Interior Bulb Parking License Plate Back Up Reverse Backup Clearance Position Side Door Map Dome`
- `Please Double Check the Light Application Socket/adapter Shape and Pin Before Buying`

*F6 separateurs* — exemples :

- `Direct Replacement Accent Purpose LED Bulbs, Please Double Check with Osram Bulb Chart Before Buying`
- `Please Double Check Your Vehicle Has Enough Clearance/space to Install This Product, Before Buying`
- `Complete Vehicle-specific LED Interior Accent Lighting Kit, Make Sure Your Vehicle Is Listed Before Buying!Complete Vehicle-specific LED Interior Accent Lightin`
- `Universal Fit, Work W/ Most Aftermarket Off-road LED Light Bar Products`
- `Universal, Vehicle Specific`

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Men` ×30540 · `Unisex` ×27286 · `Adult` ×23583 · `Women` ×22257 · `Kids` ×6881 · `Girls` ×4375 · `Pets` ×2868 · `Baby` ×2752 · `Boys` ×2194 · `Teen` ×354 · `Seniors` ×215 · `Toddler` ×111

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×78408 · `School Age` ×12895 · `Teen` ×1268 · `Infant` ×851 · `Toddler` ×249 · `Preschool` ×204 · `Preteen` ×142 · `Newborn` ×46

### `hasLightSource` — 205 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 14, F9 artefacts 5**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `LED` ×50837 · `Halogen` ×11367 · `Xenon` ×2057 · `Incandescent` ×1910 · `Light Emitting Diode (LED)` ×551 · `Neon` ×390 · `Light Emitting Diode` ×364 · `High Beam 9005` ×342 · `High Beam: H1` ×255 · `Low Beam` ×243

Liste complète : `listes/Automotive.txt`.

*F7 numeriques* — exemples :

- `9003`
- `9008`
- `9007`
- `880`
- `9005 High`
- `9007 High`
- `9004 High`
- `9005`

*F9 artefacts* — exemples :

- `🏆Amazing Choice`
- `🍀Energy saving`
- `👍Enhanced driving comfort`
- `🍀Boost Engine Power`
- `👍Reliable Operation`

### `hasReusability` — 9 valeurs distinctes

**Drapeaux : F5 longues 1, F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×56512 · `Reusable` ×883 · `Rechargeable` ×514 · `Any` ×33 · `Washable But If the Decal Is Removed, It Can Not Be Reused` ×1 · `Long Lasting` ×1 · `Mexico Sticker` ×1 · `Not Aplicable` ×1 · `Laptops, Water Bottles, Mirrors, Macbooks, Snowboards, Motorcycle Helmets, Bicycles, Cars, Bumpers` ×1

*F5 longues* — exemples :

- `Laptops, Water Bottles, Mirrors, Macbooks, Snowboards, Motorcycle Helmets, Bicycles, Cars, Bumpers`

*F6 separateurs* — exemples :

- `Washable But If the Decal Is Removed, It Can Not Be Reused`
- `Laptops, Water Bottles, Mirrors, Macbooks, Snowboards, Motorcycle Helmets, Bicycles, Cars, Bumpers`

### `hasClosureType` — 72 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Twist On` ×8384 · `Hook and Loop` ×7150 · `Hook` ×6772 · `Pull On` ×6556 · `Zipper` ×3293 · `Snap` ×3128 · `Roll Up` ×2637 · `Foldable` ×2499 · `Buckle` ×1006 · `Locking` ×909

Liste complète : `listes/Automotive.txt`.

*F6 separateurs* — exemples :

- `Hook and Loop, Zipper`
- `Buckle, Zipper`

### `hasIncludedComponent` — 281 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Knob` ×5032 · `Screw` ×3257 · `Lock` ×2291 · `LED Headlight Bulbs` ×1687 · `Comes with Housing` ×1516 · `Brush` ×948 · `Key` ×890 · `Paint` ×849 · `Body` ×847 · `Trim` ×833

Liste complète : `listes/Automotive.txt`.

### `hasItemForm` — 383 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 59%, F6 separateurs 8**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Standard Packaging` ×10804 · `Liquid` ×6415 · `Aerosol` ×5925 · `Spray` ×1961 · `Oil` ×1818 · `Sheet` ×1009 · `Strip` ×937 · `Wax` ×892 · `Gel` ×628 · `Grease` ×541

Liste complète : `listes/Automotive.txt`.

*F3 hapax* — exemples :

- `Glass`
- `Vent Stick`
- `Detail Spray`
- `Wax,Tablets`
- `Meal, Rhinestone`
- `Perfume Bottle`
- `Hard Wax`
- `Wall Calendar`

*F6 separateurs* — exemples :

- `Meal, Rhinestone`
- `WMA, MP3 Audio, WAV`
- `WMA, WAV`
- `Multiple Formats, Color, NTSC`
- `High Heel Shoe & Magic Bag`
- `Foaming, Liquid, Spray`
- `Butterfly & Daisy`
- `CD-ROM, DVD-ROM`

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC12-Industrial` ×18723 · `LC10-Very Heavy` ×4000 · `LC06-Medium Plus` ×2139 · `LC09-Heavy Plus` ×1454 · `LC11-Ultra Heavy` ×1238 · `LC01-Ultra Light` ×593 · `LC03-Light` ×416 · `LC07-Medium Heavy` ×350 · `LC08-Heavy` ×335 · `LC05-Medium` ×317 · `LC02-Very Light` ×294 · `LC04-Light Medium` ×238

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×26350

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP03-Small` ×5037 · `CAP01-Tiny` ×4229 · `CAP10-Massive` ×3703 · `CAP05-Medium` ×2714 · `CAP08-Very Large` ×2538 · `CAP09-Extra Large` ×1747 · `CAP02-Very Small` ×1357 · `CAP07-Large` ×743 · `CAP04-Medium Small` ×550 · `CAP06-Medium Large` ×339

### `hasPowerSource` — 45 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Corded Electric` ×6765 · `Battery Powered` ×5787 · `Manual` ×1339 · `Air Powered` ×805 · `Solar Powered` ×226 · `110v` ×225 · `Oil` ×217 · `Gas Powered` ×163 · `Adapter` ×162 · `Powersource` ×149 · `Handheld` ×94 · `Wind Powered` ×30 · `Crank` ×30 · `Natural Gas` ×25 · `Wall 110v` ×22 · `12v Dc` ×21 · `Diesel` ×19 · `Adaptor` ×19 · `Electricity,battery Powered` ×18 · `Dc 12v` ×17 · `Fuel Powered` ×16 · `Obd Ii Port` ×15 · `Non Powered` ×15 · `Charcoal` ×12 · `Car Ventilation` ×10 · `Diesel-powered` ×10 · `Cordless` ×10 · `Plug-in Electric` ×8 · `Plug and Play` ×8 · `Found in Image` ×8 · `Vehicle` ×8 · `Electric-powered` ×7 · `Cordless-electric` ×7 · `Unknow` ×7 · `220v,corded Electric` ×7 · `Gasoline-powered` ×6 · `Propane` ×6 · `Attribute Not Applicable for Product` ×6 · `AC/DC` ×6 · `Battery Cable,battery Powered` ×5 · `Powered by Obd2 Cable Plug Into Car Obd2 Socket` ×5 · `Led` ×5 · `12volt Dc` ×5 · `110v,120w,power` ×5 · `Rechargeable` ×5

### `hasCareInstruction` — 19 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash` ×4039 · `Machine Wash` ×2713 · `Hand Wash Only` ×2215 · `Water` ×393 · `Wipe with Dry Cloth` ×306 · `Wipe Clean` ×177 · `Wipe with Damp Cloth` ×126 · `Tumble Dry` ×112 · `Dry Clean Only` ×94 · `Spot Clean` ×66 · `Brush,Dry It,Water` ×53 · `Soap,Water` ×47 · `Air Dry` ×35 · `Machine Washable` ×30 · `Dry Cloth Clean` ×19 · `Dishwasher Safe` ×16 · `Clean After Use` ×14 · `Brush,Water` ×14 · `Wet Wipe Clean` ×11

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×1034

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×855

### `hasBladeLengthCategory` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL07-Very Long` ×36 · `BL06-Long` ×13 · `BL03-Short` ×10 · `BL08-Extra Long` ×9 · `BL04-Medium Short` ×8 · `BL05-Medium` ×7 · `BL02-Very Short` ×6 · `BL01-Micro` ×2

