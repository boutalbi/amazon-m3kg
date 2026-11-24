# Video Games — vocabulaire des relations

38 relations, 1222424 triplets, 7401 valeurs distinctes au total. **18 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 316 215 | 165 | 247 | 14% | 0.00 | F1 ouverte |
| `hasReleaseYear` | 129 200 | 53 | 46 | 11% | 0.00 | — |
| `hasMainCategory` | 126 076 | 34 | 13 | 6% | 0.00 | F6 separateurs 12 |
| `hasBrand` | 116 103 | 5 394 | 11787 | 0% | 0.05 | F1 ouverte, F6 separateurs 63 |
| `hasWeightCategory` | 110 298 | 15 | 12 | 0% | 0.00 | — |
| `hasItemType` | 75 362 | 46 | — | 0% | 0.00 | F6 separateurs 1 |
| `hasPriceRange` | 61 888 | 6 | 3 | 0% | 0.00 | — |
| `hasVolumeCategory` | 59 115 | 15 | 8 | 0% | 0.00 | — |
| `hasContentRating` | 41 405 | 9 | — | 0% | 0.00 | — |
| `hasSpecialFeature` | 28 100 | 294 | 491 | 2% | 0.01 | F1 ouverte |
| `hasPlatform` | 26 936 | 153 | 77 | 2% | 0.01 | F1 ouverte, F6 separateurs 37 |
| `hasColor` | 22 421 | 65 | 233 | 0% | 0.00 | F1 ouverte, F7 numeriques 4 |
| `hasConnectivity` | 19 280 | 63 | 731 | 3% | 0.00 | F1 ouverte, F6 separateurs 12, F12 effondrement /12 |
| `hasAvailabilityStatus` | 11 824 | 1 | 2 | 0% | 0.00 | — |
| `hasMaterial` | 11 440 | 221 | 603 | 59% | 0.02 | F1 ouverte, F3 hapax 59%, F9 artefacts 1 |
| `hasCountryOfOrigin` | 8 308 | 15 | 23 | 0% | 0.00 | F6 separateurs 1 |
| `hasTargetAudience` | 7 176 | 12 | 3 | 0% | 0.00 | — |
| `hasLanguage` | 6 967 | 142 | 43 | 65% | 0.02 | F1 ouverte, F3 hapax 65%, F5 longues 16, F6 separateurs 119 |
| `hasStyle` | 6 897 | 121 | 181 | 1% | 0.02 | F1 ouverte |
| `hasPackSize` | 6 505 | 5 | 1 | 0% | 0.00 | — |
| `hasFormFactor` | 6 075 | 22 | 39 | 0% | 0.00 | F6 separateurs 1 |
| `hasOperatingSystem` | 5 308 | 70 | 552 | 0% | 0.01 | F1 ouverte, F5 longues 3, F6 separateurs 12 |
| `hasAgeRange` | 4 713 | 8 | 4 | 0% | 0.00 | — |
| `hasControlType` | 4 505 | 23 | 18 | 0% | 0.01 | F6 separateurs 1 |
| `hasPowerSource` | 2 692 | 11 | 14 | 0% | 0.00 | F6 separateurs 1 |
| `hasMountingType` | 2 432 | 20 | 31 | 0% | 0.01 | — |
| `hasIncludedComponent` | 1 989 | 21 | 40 | 0% | 0.01 | — |
| `hasItemForm` | 927 | 81 | 69 | 56% | 0.09 | F1 ouverte, F3 hapax 56%, F6 separateurs 20 |
| `hasClosureType` | 742 | 7 | 13 | 0% | 0.01 | — |
| `hasSize` | 587 | 260 | 931 | 83% | 0.44 | F1 ouverte, F3 hapax 83%, F6 separateurs 8 |
| `hasFinish` | 467 | 19 | 16 | 0% | 0.04 | — |
| `hasReusability` | 225 | 3 | 2 | 0% | 0.01 | — |
| `hasCareInstruction` | 87 | 4 | 2 | 0% | 0.05 | — |
| `hasCapacityCategory` | 67 | 9 | 1 | 22% | 0.13 | — |
| `hasLoadCategory` | 51 | 10 | 1 | 40% | 0.20 | — |
| `hasBatteryInclusion` | 19 | 1 | 0 | 0% | 0.05 | — |
| `hasBatteryRequirement` | 18 | 1 | 0 | 0% | 0.06 | — |
| `hasBladeLengthCategory` | 4 | 2 | 2 | 50% | 0.50 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasOperatingSystem` ↔ `hasPlatform` | 21 | `Android`, `Game Boy Advance`, `Linux`, `Mac`, `Meta Quest 2`, `Nintendo` |
| `hasCategory` ↔ `hasPlatform` | 19 | `Atari 2600`, `Cameras`, `Game Boy Advance`, `Mac`, `Nintendo 3DS`, `Nintendo 64` |
| `hasPlatform` ↔ `hasSpecialFeature` | 14 | `Android`, `Camera`, `Game Consoles`, `Gaming Console`, `IOS`, `Laptop` |
| `hasCategory` ↔ `hasOperatingSystem` | 10 | `Game Boy Advance`, `Mac`, `Nintendo DS`, `PlayStation 2`, `PlayStation 3`, `Sony PSP` |
| `hasColor` ↔ `hasStyle` | 10 | `Black`, `Camouflage`, `Classic`, `Colorful`, `Galaxy`, `Game` |
| `hasSpecialFeature` ↔ `hasStyle` | 9 | `Adjustable`, `Compact`, `Durable`, `Game`, `Games`, `Gaming` |
| `hasConnectivity` ↔ `hasSpecialFeature` | 7 | `3.5mm Jack`, `Bluetooth`, `Play`, `Plug`, `USB`, `Wired` |
| `hasOperatingSystem` ↔ `hasSpecialFeature` | 6 | `Android`, `Mac`, `Meta Quest 2`, `Playstation`, `Windows`, `Xbox` |
| `hasItemForm` ↔ `hasItemType` | 5 | `Blu-ray`, `CD-ROM`, `DVD`, `DVD-ROM`, `UMD for PSP` |
| `hasCategory` ↔ `hasSpecialFeature` | 4 | `Games`, `Mac`, `Storage`, `Xbox` |
| `hasColor` ↔ `hasSpecialFeature` | 4 | `Backlit`, `Game`, `Wireless`, `Xbox` |
| `hasItemType` ↔ `hasPlatform` | 4 | `Camera`, `Console`, `PlayStation`, `Video Game` |
| `hasColor` ↔ `hasFinish` | 4 | `Black`, `Green`, `Metallic`, `Silver` |
| `hasColor` ↔ `hasMaterial` | 4 | `Black`, `Gold`, `Red`, `Silver` |
| `hasColor` ↔ `hasPlatform` | 3 | `Keyboard`, `Switch`, `Xbox` |
| `hasItemType` ↔ `hasStyle` | 3 | `Game`, `Sports`, `Video Game` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasFinish` ↔ `hasMaterial` | 3 | `Black`, `Oled`, `Silver` |
| `hasItemType` ↔ `hasMainCategory` | 2 | `Software`, `Tools & Home Improvement` |
| `hasCategory` ↔ `hasStyle` | 2 | `Adventure`, `Games` |
| `hasItemType` ↔ `hasSpecialFeature` | 2 | `Camera`, `Game` |
| `hasPlatform` ↔ `hasStyle` | 2 | `Keyboard`, `Video Game` |
| `hasIncludedComponent` ↔ `hasPlatform` | 2 | `Controller`, `Keyboard` |
| `hasMaterial` ↔ `hasStyle` | 2 | `Black`, `Military` |
| `hasControlType` ↔ `hasPlatform` | 2 | `Remote`, `Windows` |

## Le vocabulaire, relation par relation

### `hasCategory` — 165 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Legacy Systems` ×50887 · `Accessories` ×40440 · `Games` ×25931 · `Nintendo Systems` ×23508 · `PlayStation Systems` ×14984 · `Nintendo Switch` ×12346 · `PlayStation 4` ×10140 · `Xbox Systems` ×8278 · `Controllers` ×7620 · `Headsets` ×7025

Liste complète : `listes/Video_Games.txt`.

### `hasReleaseYear` — 53 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `2021` ×11806 · `2019` ×11440 · `2020` ×11392 · `2022` ×8479 · `2017` ×8386 · `2018` ×8321 · `2016` ×8206 · `2015` ×5917 · `2014` ×5859 · `2012` ×5237 · `2013` ×5228 · `2011` ×5184 · `2010` ×4761 · `2006` ×3989 · `2009` ×3562 · `2008` ×3460 · `2007` ×3292 · `2000` ×2749 · `2005` ×2251 · `2023` ×1989 · `2004` ×1982 · `2001` ×1600 · `2003` ×1471 · `2002` ×1425 · `1999` ×682 · `1996` ×235 · `1998` ×113 · `1997` ×40 · `1995` ×22 · `1990` ×14 · `1991` ×11 · `1994` ×11 · `1988` ×10 · `1982` ×9 · `1993` ×9 · `1973` ×9 · `1981` ×8 · `1989` ×7 · `1992` ×5 · `1987` ×4 · `1985` ×4 · `2099` ×3 · `1983` ×3 · `1986` ×3 · `1979` ×2 · `1977` ×2 · `1980` ×2 · `1965` ×1 · `1978` ×1 · `1970` ×1 · `1919` ×1 · `2025` ×1 · `1900` ×1

### `hasMainCategory` — 34 valeurs distinctes

**Drapeaux : F6 separateurs 12**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Video Games` ×81243 · `Computers` ×17232 · `All Electronics` ×14815 · `Cell Phones & Accessories` ×3884 · `Toys & Games` ×2732 · `Software` ×1511 · `Industrial & Scientific` ×1079 · `Amazon Home` ×737 · `Home Audio & Theater` ×443 · `Tools & Home Improvement` ×369 · `Office Products` ×295 · `Sports & Outdoors` ×244 · `Movies & TV` ×197 · `Musical Instruments` ×154 · `Books` ×143 · `Buy a Kindle` ×136 · `All Beauty` ×126 · `Camera & Photo` ×117 · `Portable Audio & Accessories` ×112 · `Digital Music` ×104 · `Health & Personal Care` ×95 · `Automotive` ×85 · `AMAZON FASHION` ×54 · `Pet Supplies` ×38 · `Grocery` ×36 · `Baby` ×26 · `Arts, Crafts & Sewing` ×22 · `Car Electronics` ×14 · `GPS & Navigation` ×13 · `Appliances` ×11 · `Amazon Devices` ×4 · `Collectible Coins` ×3 · `Gift Cards` ×1 · `Handmade` ×1

*F6 separateurs* — exemples :

- `Cell Phones & Accessories`
- `Sports & Outdoors`
- `Toys & Games`
- `Home Audio & Theater`
- `Tools & Home Improvement`
- `Camera & Photo`
- `Industrial & Scientific`
- `Movies & TV`

### `hasBrand` — 5 394 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 63**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Nintendo` ×4797 · `Sony` ×2943 · `Electronic Arts` ×2554 · `Activision` ×2197 · `Microsoft` ×1937 · `Ubisoft` ×1920 · `Atari` ×1048 · `THQ` ×1028 · `MIGHTY SKINS` ×1012 · `Capcom` ×939

Liste complète : `listes/Video_Games.txt`.

*F6 separateurs* — exemples :

- `Skull & Co`
- `DVG Webzen West, Inc`
- `Jellyvision Games, Inc.-110082-110082`
- `Simon & Schuster Interactive`
- `Digital Leisure, Inc`
- `Sega of America, Inc`
- `Matrix Productions, Inc`
- `ROY GRABOFF & ASSOCIATES-147038-147038`

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W05-Light` ×24045 · `W04-Very Light` ×23253 · `W06-Light Plus` ×14361 · `W03-Ultra Light` ×10127 · `W01-Micro` ×7759 · `W07-Light Medium` ×7650 · `W02-Feather` ×7613 · `W08-Medium` ×5015 · `W09-Medium Plus` ×3560 · `W10-Medium Heavy` ×2977 · `W11-Heavy` ×1726 · `W12-Heavy Plus` ×848 · `W13-Very Heavy` ×788 · `W15-Extreme` ×316 · `W14-Ultra Heavy` ×260

### `hasItemType` — 46 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Video Game` ×52060 · `Software Download` ×9726 · `CD-ROM` ×3932 · `Electronics` ×2738 · `Accessory` ×1708 · `DVD-ROM` ×1210 · `Unknown Binding` ×672 · `Personal Computers` ×575 · `Wireless Phone Accessory` ×438 · `Toy` ×290 · `DVD` ×275 · `Product Bundle` ×216 · `Console` ×166 · `Paperback` ×161 · `Computer Game` ×131 · `Blu-ray` ×117 · `Kitchen` ×113 · `Hardcover` ×110 · `Misc` ×97 · `Game` ×92 · `Audio CD` ×68 · `3.5" Disk` ×63 · `Game Cartridge` ×56 · `Office Product` ×43 · `Luggage` ×41 · `Apparel` ×39 · `Health and Beauty` ×37 · `Spiral-bound` ×21 · `Misc. Supplies` ×20 · `USB Memory Stick` ×17 · `Sports` ×14 · `Comic` ×13 · `5.25" Disk` ×12 · `Tankobon Hardcover` ×11 · `Software` ×9 · `Vinyl` ×9 · `Tools & Home Improvement` ×9 · `App` ×7 · `Camera` ×7 · `VHS Tape` ×7 · `PlayStation` ×6 · `Perfect Paperback` ×6 · `Single Issue Magazine` ×5 · `UMD for PSP` ×5 · `Mass Market Paperback` ×5 · `3.5" and 5.25" Disks` ×5

*F6 separateurs* — exemples :

- `Tools & Home Improvement`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×21067 · `25-50` ×16512 · `0-10` ×11010 · `50-100` ×8064 · `100-250` ×3831 · `250+` ×1404

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S06-Small Plus` ×17314 · `S08-Medium` ×8654 · `S05-Small` ×7775 · `S07-Small Medium` ×7589 · `S09-Medium Plus` ×5066 · `S10-Medium Large` ×3488 · `S04-Very Small` ×2050 · `S11-Large` ×1783 · `S03-Mini` ×1468 · `S01-Micro` ×1352 · `S02-Tiny` ×1352 · `S12-Large Plus` ×583 · `S13-Very Large` ×267 · `S15-Massive` ×244 · `S14-Extra Large` ×130

### `hasContentRating` — 9 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Everyone` ×18199 · `Teen` ×8994 · `Mature` ×5587 · `Rating Pending` ×3898 · `Everyone 10+` ×3459 · `Kids to Adults` ×853 · `Adults Only` ×215 · `Early Childhood` ×164 · `Rating Pending - Mature` ×36

### `hasSpecialFeature` — 294 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Wireless` ×2450 · `Scratch Resistant` ×2088 · `Ergonomic` ×1956 · `Backlit` ×1832 · `Lightweight` ×1547 · `Ergonomic Design` ×1014 · `Waterproof` ×951 · `Fast Charging` ×820 · `Anti-Slip` ×726 · `Noise Cancellation` ×659

Liste complète : `listes/Video_Games.txt`.

### `hasPlatform` — 153 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 37**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Gaming Console` ×3325 · `Nintendo Switch` ×2106 · `Game Console` ×1974 · `Game Consoles` ×1485 · `Controller` ×1121 · `Personal Computer` ×1072 · `Laptop` ×1051 · `Playstation 4` ×1027 · `Xbox One` ×954 · `Windows` ×819

Liste complète : `listes/Video_Games.txt`.

*F6 separateurs* — exemples :

- `PC, Mac`
- `Projector, Monitor, Television`
- `Laptop, PC`
- `PC, Gaming Console`
- `PC, Windows`
- `PC, PC/Mac`
- `Gaming Console, PC`
- `Wii, Wii U`

### `hasColor` — 65 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 4**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Black` ×9424 · `Blue` ×2696 · `White` ×2608 · `Red` ×1695 · `Grey` ×930 · `Pink` ×832 · `Green` ×757 · `Multicolor` ×482 · `Purple` ×415 · `Brown` ×411

Liste complète : `listes/Video_Games.txt`.

*F7 numeriques* — exemples :

- `68 Keys`
- `61 Keys`
- `2-pack`
- `3.5mm`

### `hasConnectivity` — 63 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 12, F12 effondrement /12**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `USB` ×7015 · `Wired` ×4621 · `Wireless` ×2294 · `Bluetooth` ×1396 · `HDMI` ×487 · `USB-C` ×435 · `USB Type C` ×410 · `Auxiliary` ×373 · `RCA` ×226 · `Micro USB` ×225

Liste complète : `listes/Video_Games.txt`.

*F6 separateurs* — exemples :

- `Auxiliary, DVI, HDMI`
- `Bluetooth, 2.4Ghz, USB-C`
- `Bluetooth, 2.4G, USB-C`
- `Bluetooth, USB`
- `Bluetooth, IR`
- `2.4Ghz Wireless, USB-C`
- `VGA, Auxiliary, DVI, HDMI`
- `Wireless, USB`

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×11824

### `hasMaterial` — 221 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 59%, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Rubber` ×2454 · `Vinyl` ×2022 · `Plastic` ×1797 · `Metal` ×1179 · `Polyester` ×1112 · `Glass` ×413 · `Ethylene Vinyl Acetate (EVA)` ×379 · `Nylon` ×282 · `Leather` ×281 · `TPU` ×216

Liste complète : `listes/Video_Games.txt`.

*F3 hapax* — exemples :

- `PBT Pudding Keycaps`
- `Non-dairy`
- `Gold`
- `Stoneware`
- `Platick`
- `TPU Film`
- `丙烯腈-丁二烯-苯乙烯共聚物`
- `Materials:Alloy`

*F9 artefacts* — exemples :

- `🎀Best Steam Deck Case🎀`

### `hasCountryOfOrigin` — 15 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `China` ×6555 · `USA` ×1475 · `Taiwan` ×70 · `Japan` ×49 · `United Kingdom` ×31 · `Hong Kong` ×22 · `Germany` ×22 · `Vietnam` ×17 · `Canada` ×16 · `Israel` ×14 · `Australia` ×11 · `Korea, Republic Of` ×9 · `Switzerland` ×6 · `Poland` ×6 · `Andorra` ×5

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Boys` ×1353 · `Unisex` ×1252 · `Men` ×1174 · `Adult` ×1045 · `Kids` ×822 · `Girls` ×598 · `Women` ×452 · `Pets` ×275 · `Baby` ×105 · `Teen` ×63 · `Toddler` ×26 · `Seniors` ×11

### `hasLanguage` — 142 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 65%, F5 longues 16, F6 separateurs 119**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `English` ×5429 · `German` ×356 · `Italian` ×312 · `English, French` ×158 · `Italian, English` ×120 · `Japanese` ×82 · `English, English, English, English, English` ×39 · `Spanish` ×35 · `English, German` ×28 · `French` ×27

Liste complète : `listes/Video_Games.txt`.

*F3 hapax* — exemples :

- `English, Dutch`
- `German, English, French, Italian, Spanish`
- `English, German, French, Spanish, Italian`
- `English, French, German, Italian, Polish, Spanish`
- `English, French, German, Italian, Polish, Portuguese, Russian, Spanish`
- `German, Italian, English`
- `Hindi`
- `Spanish, Spanish`

*F5 longues* — exemples :

- `English (Dolby Digital 5.1), English (Dolby Digital 2.0 Stereo), French (Dolby Digital 2.0 Stereo), Spanish (Dolby Digital 5.1), English (DTS 5.1), French Canad`
- `Swedish (Dolby Digital 1.0), Italian (Dolby Digital 1.0), German (Dolby Digital 1.0), English (Dolby Digital 1.0), French (Dolby Digital 1.0), Spanish (Dolby Di`
- `Japanese (Dolby Digital 2.0 Stereo), English (Dolby Digital 5.1), English (Dolby TrueHD 5.1), Japanese (Dolby TrueHD 2.0)`
- `Spanish (Dolby Digital 5.1), French (Dolby Digital 5.1), English (DTS-HD High Res Audio), English (Dolby Digital 2.0)`
- `English (Dolby Digital 5.1), Italian (Dolby Digital 5.1), Spanish (Dolby Digital 5.1), French (Dolby Digital 5.1)`
- `English (Dolby Digital 5.1), Danish (Dolby Digital 5.1), French (Dolby Digital 5.1), Spanish (Dolby Digital 5.1)`
- `English (Dolby Digital 2.0 Surround), Spanish (Dolby Digital 2.0 Surround), French (Dolby Digital 2.0 Surround)`
- `English (Dolby Digital 2.0 Surround), French (Dolby Digital 2.0 Surround), Spanish (Dolby Digital 2.0 Surround)`

*F6 separateurs* — exemples :

- `English, French`
- `English, German`
- `Italian, English`
- `English, English, English, English, English`
- `Italian, English, French`
- `English, Dutch`
- `German, English, French, Italian, Spanish`
- `English, French, Spanish`

### `hasStyle` — 121 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Modern` ×2455 · `Round` ×1021 · `Solid` ×426 · `Ocean` ×329 · `Retro` ×259 · `Rectangular` ×242 · `Anime` ×202 · `Classic` ×163 · `Travel` ×85 · `Cartoon` ×82

Liste complète : `listes/Video_Games.txt`.

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×5756 · `2-3 Pack` ×494 · `4-6 Pack` ×102 · `Bulk (13+)` ×93 · `7-12 Pack` ×60

### `hasFormFactor` — 22 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Over Ear` ×2475 · `Case` ×2082 · `On Ear` ×572 · `In Ear` ×394 · `Cover` ×165 · `Bumper` ×101 · `Matte Finish` ×39 · `Basic Case` ×37 · `Flip` ×37 · `Pouch` ×28 · `Closed-back` ×25 · `Portable` ×23 · `Two-Ear` ×20 · `Cover, Case` ×11 · `Compact` ×11 · `Oculus Quest 2` ×10 · `Bag` ×9 · `Gimbal` ×9 · `Sleeve` ×8 · `Robotic` ×7 · `Tripod` ×6 · `Tower` ×6

*F6 separateurs* — exemples :

- `Cover, Case`

### `hasOperatingSystem` — 70 valeurs distinctes

**Drapeaux : F1 ouverte, F5 longues 3, F6 separateurs 12**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Windows` ×1137 · `Mac` ×741 · `Linux` ×381 · `Android` ×346 · `Mac OS` ×310 · `Windows XP` ×307 · `Windows 10` ×276 · `Windows 7` ×189 · `Windows Vista` ×173 · `Windows 8` ×140

Liste complète : `listes/Video_Games.txt`.

*F5 longues* — exemples :

- `Windows NT, DOS, Windows 2000, Linux, Windows Vista, Windows XP, Windows ME, Windows 8, Windows 7, MacOS, Windows 95, Windows 10, Windows 98Windows NT, DOS, Win`
- `Limited Mac OS keyboard support., Windows XP, Windows Vista, Windows 8, Windows 7, Windows 10`
- `Mac OS(special key codes not fully compatible), Windows 8, Windows 11, Windows 10`

*F6 separateurs* — exemples :

- `Windows NT, DOS, Windows 2000, Linux, Windows Vista, Windows XP, Windows ME, Windows 8, Windows 7, MacOS, Windows 95, Windows 10, Windows 98Windows NT, DOS, Win`
- `Limited Mac OS keyboard support., Windows XP, Windows Vista, Windows 8, Windows 7, Windows 10`
- `Windows 8.1, Windows 8, Windows 7, Windows 10`
- `Mac OS X 10.12 Sierra, Windows 10`
- `MacOS, Windows 10/11, Linux`
- `Windows, Mac, Xbox, and Linux. USB port required`
- `Mac OS(special key codes not fully compatible), Windows 8, Windows 11, Windows 10`
- `Windows 7 or later, Mac OS X or later`

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×2395 · `School Age` ×919 · `Preteen` ×468 · `Teen` ×458 · `Preschool` ×224 · `Toddler` ×137 · `Infant` ×97 · `Newborn` ×15

### `hasControlType` — 23 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Gamepad` ×1523 · `Joystick` ×1130 · `Windows` ×459 · `Button Control` ×344 · `Touchpad Control` ×280 · `Remote Controller` ×192 · `Steering Wheel` ×133 · `Remote Control` ×93 · `Pedals` ×77 · `Ring` ×65 · `Knob Control` ×47 · `Touch` ×38 · `Push Button` ×23 · `Remote` ×19 · `Switch Control` ×19 · `Handbrake` ×17 · `Yoke` ×9 · `App Control` ×8 · `Gun` ×8 · `App` ×6 · `Chatpad` ×5 · `Button` ×5 · `Paddle, Pedals, Steering Wheel` ×5

*F6 separateurs* — exemples :

- `Paddle, Pedals, Steering Wheel`

### `hasPowerSource` — 11 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Corded Electric` ×1565 · `Battery Powered` ×952 · `Usb Cable` ×64 · `Aa Batteries` ×46 · `USB` ×19 · `Battery Powered,rechargeable` ×10 · `Powersource` ×9 · `Information Not Available` ×8 · `Ac & Battery` ×7 · `Electric with Cable` ×6 · `Manual` ×6

*F6 separateurs* — exemples :

- `Ac & Battery`

### `hasMountingType` — 20 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Tabletop Mount` ×1130 · `Wall Mount` ×529 · `Tabletop` ×413 · `External Hard Drive` ×92 · `Plug Mount` ×69 · `Plug In` ×40 · `Internal Hard Drive` ×32 · `Adhesive` ×23 · `Freestanding` ×21 · `Deck` ×12 · `Headrest` ×11 · `Installationmethod` ×9 · `Floor Mount` ×8 · `Hanging` ×8 · `Plug and Play` ×7 · `Clip-On` ×7 · `Desk Mount` ×6 · `Floor Stand` ×5 · `Stick` ×5 · `Phone Mount,clamp Mount,clip On` ×5

### `hasIncludedComponent` — 21 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `USB Cable` ×390 · `Cable` ×244 · `Headband` ×205 · `Keycap Puller` ×192 · `Protective Case` ×124 · `Keyboard` ×98 · `Microphone` ×97 · `Cards` ×96 · `Strap` ×87 · `Controller` ×87 · `Not Null` ×50 · `Silicone Cover` ×45 · `Grip` ×43 · `Case` ×42 · `Charging Station` ×38 · `User Manual` ×35 · `Face Cover` ×33 · `Manual` ×26 · `Headstrap` ×20 · `Warranty Card` ×19 · `Charging Cable` ×18

### `hasItemForm` — 81 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 56%, F6 separateurs 20**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Standard Packaging` ×519 · `CD-ROM` ×104 · `DVD-ROM` ×54 · `Box` ×38 · `Frustration-Free Packaging` ×20 · `BD-ROM` ×17 · `Liquid` ×14 · `NTSC` ×11 · `Unknown Format` ×10 · `Nintendo` ×9

Liste complète : `listes/Video_Games.txt`.

*F3 hapax* — exemples :

- `Crystal`
- `Lollipop`
- `Digital`
- `Whole Bean`
- `Dubbed, DTS Surround Sound`
- `Pencil`
- `Pack Size: 1`
- `Download: Registration Code`

*F6 separateurs* — exemples :

- `Dubbed, DTS Surround Sound`
- `Color, Widescreen`
- `NTSC, Subtitled, Widescreen`
- `Multiple Formats, Color, NTSC`
- `NTSC, Widescreen`
- `Closed-captioned, Color`
- `NTSC, Blu-ray`
- `AC-3, Widescreen, NTSC`

### `hasClosureType` — 7 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Zipper` ×582 · `Button` ×46 · `Pull On` ×40 · `Magnetic` ×29 · `Buckle` ×24 · `Snap` ×15 · `Push Lock` ×6

### `hasSize` — 260 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 83%, F6 separateurs 8**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `S` ×67 · `L` ×66 · `1 pack` ×51 · `One Size` ×39 · `M` ×29 · `extended` ×9 · `large, extended` ×9 · `1 count (pack of 1)` ×6 · `XL` ×6 · `3 cm` ×5

Liste complète : `listes/Video_Games.txt`.

*F3 hapax* — exemples :

- `for logitech g903`
- `182.9 cm`
- `playstation 4 pro`
- `41.9 x 11.4 cm`
- `!only bluetooth 2.0`
- `5 cm`
- `80 x 39.9 x 0.4 cm`
- `logitech g602 x2sets`

*F6 separateurs* — exemples :

- `large, extended, x-large`
- `large, xx-large, x-large`
- `large, extended`
- `medium, large, extended`
- `small, large`
- `large, xx-large`
- `small, medium`
- `large, x-large`

### `hasFinish` — 19 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hdmi` ×76 · `Glossy` ×68 · `Matte` ×51 · `Abs` ×48 · `Polished` ×43 · `Oil Rubbed` ×36 · `Powder Coated` ×34 · `9h Surface Hardness` ×25 · `Black` ×21 · `Finish` ×10 · `Painted` ×8 · `Silver` ×7 · `Steel` ×7 · `Brushed` ×6 · `Chrome` ×6 · `Metallic` ×6 · `Smooth` ×5 · `Oled` ×5 · `Green` ×5

### `hasReusability` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Rechargeable` ×108 · `Single Use` ×104 · `Reusable` ×13

### `hasCareInstruction` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash Only` ×38 · `Machine Wash` ×24 · `Hand Wash` ×14 · `Wipe Clean` ×11

### `hasCapacityCategory` — 9 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP01-Tiny` ×20 · `CAP03-Small` ×18 · `CAP02-Very Small` ×10 · `CAP10-Massive` ×9 · `CAP06-Medium Large` ×3 · `CAP09-Extra Large` ×3 · `CAP05-Medium` ×2 · `CAP08-Very Large` ×1 · `CAP04-Medium Small` ×1

### `hasLoadCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC09-Heavy Plus` ×17 · `LC08-Heavy` ×12 · `LC01-Ultra Light` ×10 · `LC02-Very Light` ×4 · `LC03-Light` ×2 · `LC04-Light Medium` ×2 · `LC10-Very Heavy` ×1 · `LC06-Medium Plus` ×1 · `LC07-Medium Heavy` ×1 · `LC11-Ultra Heavy` ×1

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×19

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×18

### `hasBladeLengthCategory` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL08-Extra Long` ×3 · `BL02-Very Short` ×1

