# Musical Instruments — vocabulaire des relations

39 relations, 2187334 triplets, 23460 valeurs distinctes au total. **25 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 757 333 | 387 | 369 | 3% | 0.00 | F1 ouverte |
| `hasMainCategory` | 210 074 | 34 | 16 | 0% | 0.00 | F6 separateurs 12 |
| `hasBrand` | 187 415 | 7 915 | 14975 | 0% | 0.04 | F1 ouverte |
| `hasWeightCategory` | 176 669 | 15 | 16 | 0% | 0.00 | — |
| `hasVolumeCategory` | 110 039 | 15 | 11 | 0% | 0.00 | — |
| `hasMaterial` | 109 041 | 2 101 | 1854 | 63% | 0.02 | F1 ouverte, F3 hapax 63%, F7 numeriques 143 |
| `hasColor` | 100 706 | 481 | 476 | 0% | 0.00 | F1 ouverte, F7 numeriques 29 |
| `hasPriceRange` | 84 808 | 6 | 3 | 0% | 0.00 | — |
| `hasBodyMaterial` | 43 854 | 185 | — | 2% | 0.00 | F1 ouverte, F6 separateurs 6, F9 artefacts 1 |
| `hasSize` | 37 704 | 10 549 | 7115 | 78% | 0.28 | F1 ouverte, F3 hapax 78%, F6 separateurs 214 |
| `hasCompatibleDevice` | 35 934 | 139 | 93 | 1% | 0.00 | F1 ouverte, F6 separateurs 11 |
| `hasStyle` | 33 881 | 279 | 401 | 0% | 0.01 | F1 ouverte |
| `hasConnectorType` | 32 101 | 135 | 180 | 3% | 0.00 | F1 ouverte, F6 separateurs 17, F7 numeriques 9 |
| `hasNumberOfStrings` | 31 682 | 27 | — | 0% | 0.00 | F7 numeriques 27 |
| `hasPowerSource` | 31 610 | 54 | 47 | 2% | 0.00 | F5 longues 2, F6 separateurs 1 |
| `hasSpecialFeature` | 24 674 | 383 | 460 | 2% | 0.02 | F1 ouverte |
| `hasTargetAudience` | 21 685 | 12 | 5 | 0% | 0.00 | — |
| `hasCountryOfOrigin` | 18 883 | 42 | 31 | 0% | 0.00 | F6 separateurs 1 |
| `hasIncludedComponent` | 18 651 | 76 | 122 | 0% | 0.00 | F1 ouverte |
| `hasFretboardMaterial` | 15 531 | 101 | — | 0% | 0.01 | F1 ouverte, F6 separateurs 3 |
| `hasPackSize` | 14 996 | 5 | 2 | 0% | 0.00 | — |
| `hasHandOrientation` | 14 246 | 7 | 1 | 0% | 0.00 | F6 separateurs 1 |
| `hasInstrument` | 14 202 | 71 | — | 0% | 0.00 | F1 ouverte, F6 separateurs 36 |
| `hasFinish` | 13 143 | 73 | 91 | 0% | 0.01 | F1 ouverte, F6 separateurs 1 |
| `hasStringMaterial` | 12 671 | 75 | — | 0% | 0.01 | F1 ouverte, F6 separateurs 2 |
| `hasPolarPattern` | 9 694 | 13 | — | 0% | 0.00 | F6 separateurs 6 |
| `hasInstrumentKey` | 8 002 | 48 | — | 0% | 0.01 | F6 separateurs 1 |
| `hasMountingType` | 4 906 | 55 | 43 | 0% | 0.01 | F6 separateurs 2 |
| `hasClosureType` | 3 342 | 19 | 28 | 0% | 0.01 | F6 separateurs 2 |
| `hasAgeRange` | 3 216 | 8 | 3 | 0% | 0.00 | — |
| `hasItemForm` | 2 220 | 110 | 107 | 56% | 0.05 | F1 ouverte, F3 hapax 56%, F6 separateurs 13 |
| `hasAvailabilityStatus` | 1 039 | 1 | 1 | 0% | 0.00 | — |
| `hasLoadCategory` | 980 | 12 | 6 | 0% | 0.01 | — |
| `hasCareInstruction` | 923 | 6 | 7 | 0% | 0.01 | — |
| `hasReusability` | 541 | 4 | 3 | 25% | 0.01 | — |
| `hasBatteryInclusion` | 363 | 1 | 1 | 0% | 0.00 | — |
| `hasCapacityCategory` | 345 | 10 | 2 | 0% | 0.03 | — |
| `hasBatteryRequirement` | 219 | 1 | 1 | 0% | 0.00 | — |
| `hasBladeLengthCategory` | 11 | 5 | 3 | 40% | 0.45 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasBodyMaterial` ↔ `hasFretboardMaterial` | 44 | `ABS`, `Acacia Wood`, `All`, `Alloy`, `Aluminum`, `Any` |
| `hasBodyMaterial` ↔ `hasColor` | 41 | `Abalone`, `Acacia`, `Acrylic`, `Aluminium`, `Aluminum`, `Ash` |
| `hasColor` ↔ `hasStyle` | 38 | `Acoustic`, `Advanced`, `Antique`, `Basic`, `Bass`, `Bb` |
| `hasSpecialFeature` ↔ `hasStyle` | 29 | `Adjustable`, `Brass`, `Car`, `Christmas`, `Colorful`, `Compact` |
| `hasColor` ↔ `hasFinish` | 28 | `Acrylic`, `Aluminium`, `Aluminum`, `Amber`, `Antique`, `Black` |
| `hasBodyMaterial` ↔ `hasFinish` | 19 | `Acrylic`, `Alloy`, `Aluminium`, `Aluminum`, `Brass`, `Bronze` |
| `hasColor` ↔ `hasFretboardMaterial` | 19 | `Aluminum`, `Brass`, `Carbon`, `Carbon Fiber`, `Ebony`, `Ebony Wood` |
| `hasBodyMaterial` ↔ `hasStringMaterial` | 16 | `80/20 Bronze`, `All`, `Alloy`, `Alloy Steel`, `Brass`, `Bronze` |
| `hasColor` ↔ `hasStringMaterial` | 16 | `Brass`, `Carbon`, `Coated`, `Gold`, `Metal`, `Neon` |
| `hasCompatibleDevice` ↔ `hasInstrument` | 15 | `Acoustic Guitar`, `Banjo`, `Bass`, `Bass Guitar`, `Cello`, `Classical Guitar` |
| `hasCompatibleDevice` ↔ `hasSpecialFeature` | 14 | `Amplifier`, `Camera`, `Electric`, `Guitar`, `Home Theater`, `Keyboard` |
| `hasFinish` ↔ `hasStringMaterial` | 13 | `Alloy`, `Brass`, `Bronze`, `Chrome`, `Copper`, `Gold` |
| `hasCategory` ↔ `hasSpecialFeature` | 12 | `Brass`, `Digital`, `Guitar`, `Karaoke`, `Keyboards`, `Live Sound` |
| `hasFinish` ↔ `hasFretboardMaterial` | 10 | `Alloy`, `Aluminum`, `Brass`, `Mahogany`, `Metal`, `Oak` |
| `hasItemForm` ↔ `hasStyle` | 10 | `1 Pack`, `3 Pack`, `Bag`, `Bar`, `Box`, `Digital` |
| `hasCategory` ↔ `hasStyle` | 9 | `Acoustic`, `Brass`, `Cases`, `Classical`, `Delay`, `Digital` |
| `hasColor` ↔ `hasSpecialFeature` | 9 | `1-pack`, `Brass`, `Clear`, `Colorful`, `Electric`, `Guitar` |
| `hasFretboardMaterial` ↔ `hasStringMaterial` | 9 | `All`, `Alloy`, `Brass`, `Carbon`, `Metal`, `Nylon` |
| `hasCategory` ↔ `hasCompatibleDevice` | 8 | `Amplifiers`, `Electric Guitars`, `Guitar`, `Headphone`, `Microphones`, `Monitors` |
| `hasConnectorType` ↔ `hasSpecialFeature` | 8 | `3.5mm Jack`, `Bluetooth`, `Plug and Play`, `RCA`, `Stereo`, `USB` |
| `hasIncludedComponent` ↔ `hasSpecialFeature` | 8 | `Amplifier`, `Handle`, `Manual`, `Microphone`, `Pop Filter`, `Remote Control` |
| `hasIncludedComponent` ↔ `hasStyle` | 8 | `10-Pack`, `Bag`, `Black`, `Bulb`, `Case`, `Guitar Picks` |
| `hasColor` ↔ `hasIncludedComponent` | 7 | `Black`, `Cable`, `Case`, `Microphone`, `Pop Filter`, `Power Supply` |
| `hasFinish` ↔ `hasStyle` | 7 | `Antique`, `Black`, `Brass`, `Gold`, `Rustic`, `Silver` |
| `hasColor` ↔ `hasCompatibleDevice` | 6 | `Bass`, `Electric`, `Guitar`, `Microphone`, `Ukulele`, `Violin` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasBodyMaterial` ↔ `hasMaterial` | 92 | **24 037** | 27 660 | 94 108 | `Wood` 8420/25298 · `Mahogany` 4441/3754 · `Maple` 3048/2802 · `Metal` 1890/25223 |
| `hasMaterial` ↔ `hasStringMaterial` | 32 | **6 174** | 71 515 | 7 435 | `Nylon` 3210/3159 · `Nickel` 1473/2193 · `Bronze` 1220/594 · `Phosphor Bronze` 388/820 |
| `hasColor` ↔ `hasMaterial` | 60 | **3 127** | 61 613 | 82 371 | `Nickel` 970/1473 · `Silver` 8855/868 · `Mahogany` 174/3754 · `Ebony` 169/1012 |
| `hasFretboardMaterial` ↔ `hasMaterial` | 32 | **1 704** | 1 978 | 74 145 | `Ebony` 590/1012 · `Mahogany` 382/3754 · `Maple` 261/2802 · `Wood` 91/25298 |
| `hasFinish` ↔ `hasMaterial` | 19 | **1 609** | 1 835 | 72 715 | `Metal` 557/25223 · `Alloy` 185/404 · `Chrome` 174/594 · `Copper` 157/1808 |

## Le vocabulaire, relation par relation

### `hasCategory` — 387 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Instrument Accessories` ×76260 · `Guitar` ×59509 · `Bass Accessories` ×41664 · `Accessories` ×27001 · `Drums` ×23216 · `Live Sound` ×20171 · `Stage` ×20171 · `Microphones` ×16779 · `Percussion` ×14517 · `Folk` ×13860

Liste complète : `listes/Musical_Instruments.txt`.

### `hasMainCategory` — 34 valeurs distinctes

**Drapeaux : F6 separateurs 12**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Musical Instruments` ×183033 · `All Electronics` ×6003 · `Industrial & Scientific` ×3930 · `Tools & Home Improvement` ×3264 · `Amazon Home` ×2987 · `Home Audio & Theater` ×2099 · `AMAZON FASHION` ×1689 · `Sports & Outdoors` ×1123 · `Toys & Games` ×1061 · `Computers` ×746 · `Cell Phones & Accessories` ×715 · `Software` ×641 · `Camera & Photo` ×527 · `Office Products` ×410 · `Health & Personal Care` ×400 · `Automotive` ×363 · `Books` ×281 · `Arts, Crafts & Sewing` ×195 · `All Beauty` ×174 · `Car Electronics` ×117 · `Pet Supplies` ×100 · `Portable Audio & Accessories` ×56 · `Baby` ×44 · `Video Games` ×43 · `Grocery` ×24 · `Appliances` ×12 · `Buy a Kindle` ×9 · `GPS & Navigation` ×6 · `Handmade` ×6 · `Amazon Devices` ×4 · `Entertainment` ×4 · `Digital Music` ×3 · `Movies & TV` ×3 · `Collectible Coins` ×2

*F6 separateurs* — exemples :

- `Cell Phones & Accessories`
- `Industrial & Scientific`
- `Home Audio & Theater`
- `Toys & Games`
- `Tools & Home Improvement`
- `Camera & Photo`
- `Health & Personal Care`
- `Sports & Outdoors`

### `hasBrand` — 7 915 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Fender` ×3998 · `Yamaha` ×2248 · `Ibanez` ×1199 · `JIM DUNLOP` ×1070 · `Kmise` ×1008 · `D'Addario` ×984 · `Seismic Audio` ×893 · `Behringer` ×892 · `Pyle` ×892 · `Hohner Accordions` ×848

Liste complète : `listes/Musical_Instruments.txt`.

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W05-Light` ×19249 · `W06-Light Plus` ×16328 · `W04-Very Light` ×15197 · `W07-Light Medium` ×14120 · `W13-Very Heavy` ×13607 · `W02-Feather` ×11961 · `W11-Heavy` ×11798 · `W03-Ultra Light` ×11381 · `W12-Heavy Plus` ×11349 · `W01-Micro` ×10313 · `W08-Medium` ×9109 · `W10-Medium Heavy` ×8794 · `W09-Medium Plus` ×8688 · `W14-Ultra Heavy` ×7739 · `W15-Extreme` ×7036

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S13-Very Large` ×11578 · `S08-Medium` ×11559 · `S11-Large` ×11034 · `S12-Large Plus` ×9640 · `S09-Medium Plus` ×9614 · `S07-Small Medium` ×9128 · `S06-Small Plus` ×8764 · `S05-Small` ×8667 · `S10-Medium Large` ×8348 · `S14-Extra Large` ×6439 · `S04-Very Small` ×4716 · `S03-Mini` ×3261 · `S02-Tiny` ×3189 · `S01-Micro` ×2164 · `S15-Massive` ×1938

### `hasMaterial` — 2 101 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 63%, F7 numeriques 143**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Wood` ×25298 · `Metal` ×25223 · `Plastic` ×10487 · `Mahogany` ×3754 · `Rubber` ×3574 · `Nylon` ×3210 · `Maple` ×2802 · `Leather` ×2598 · `Polyester` ×2371 · `Copper` ×1808

Liste complète : `listes/Musical_Instruments.txt`.

*F3 hapax* — exemples :

- `NOT A GUITAR`
- `287`
- `Triple-plated Finish`
- `29`
- `Fiberblass Handle`
- `Cherry Veneer on MDF`
- `Vintage Nickel`
- `Arundo Dona`

*F7 numeriques* — exemples :

- `287`
- `29`
- `142`
- `23 Inch`
- `77`
- `21 Inch`
- `11`
- `148`

### `hasColor` — 481 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 29**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Black` ×35436 · `Silver` ×8855 · `White` ×7035 · `Blue` ×6273 · `Brown` ×6148 · `Red` ×5133 · `Gold` ×4492 · `Natural` ×3619 · `Multicolor` ×3205 · `Green` ×2555

Liste complète : `listes/Musical_Instruments.txt`.

*F7 numeriques* — exemples :

- `5 Way`
- `7a`
- `5a`
- `1 Year`
- `4 Channel`
- `16 Inch`
- `6 In`
- `3c`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×23498 · `25-50` ×14818 · `100-250` ×12792 · `0-10` ×12272 · `50-100` ×11284 · `250+` ×10144

### `hasBodyMaterial` — 185 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 6, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Wood` ×8420 · `Mahogany` ×4441 · `Rosewood` ×3292 · `Maple` ×3048 · `Basswood` ×2902 · `Metal` ×1890 · `Alloy Steel` ×1638 · `Plastic` ×1553 · `Spruce` ×977 · `Ebony` ×921

Liste complète : `listes/Musical_Instruments.txt`.

*F6 separateurs* — exemples :

- `Combined Laminated & Solid Wood`
- `Okoume, Wood`
- `Plastic, Wood`
- `Maple, Rosewood`
- `Acacia, Koa`
- `Mahogany, Sapele`

*F9 artefacts* — exemples :

- `Basswood 🎁【Gifts for Music Lovers】🎁`

### `hasSize` — 10 549 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 78%, F6 separateurs 214**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `inch` ×4038 · `S` ×2167 · `M` ×1332 · `One Size` ×1200 · `4 cm` ×810 · `L` ×680 · `3 cm` ×469 · `1 cm` ×452 · `standard` ×342 · `soprano` ×337

Liste complète : `listes/Musical_Instruments.txt`.

*F3 hapax* — exemples :

- `9 inch - 10 inch`
- `22 x 18 x 7 cm`
- `8 pack 12"x16"x0.4`
- `fa-115`
- `33 x 43.2 cm`
- `12 pack [beveled square]`
- `89.4 x 21.3 x 6.3 cm`
- `1 pack stage light`

*F6 separateurs* — exemples :

- `1x m3.5 & 1x m4`
- `24-bit / 192khz`
- `extra light, 10-47`
- `10", 12"&16`
- `light,92/8, phos bronze`
- `t & m`
- `keyboard & power supply`
- `custom light, 45-105`

### `hasCompatibleDevice` — 139 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 11**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Guitar` ×7218 · `Personal Computer` ×3588 · `Smartphone` ×3302 · `Speaker` ×2924 · `Tablet` ×1807 · `Laptop` ×1618 · `Headphone` ×1553 · `Camera` ×1254 · `Amplifier` ×1108 · `Musical Instrument` ×1034

Liste complète : `listes/Musical_Instruments.txt`.

*F6 separateurs* — exemples :

- `Laptop, PC`
- `Pc, Mac`
- `PC, Smartphone`
- `Drum Kit, Drums`
- `IPhone, IPad`
- `PC, Tablet`
- `PC, Camera`
- `Gibson Guitar, Eletric Guitar`

### `hasStyle` — 279 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Modern` ×12272 · `Round` ×3684 · `Solid` ×2125 · `Compact` ×1439 · `Classic` ×939 · `Distortion` ×690 · `Bass` ×657 · `Overdrive` ×613 · `Professional` ×604 · `Delay` ×489

Liste complète : `listes/Musical_Instruments.txt`.

### `hasConnectorType` — 135 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 17, F7 numeriques 9**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `USB` ×7412 · `XLR` ×6603 · `3.5 Mm Jack` ×2670 · `Auxiliary` ×2541 · `Barrel Connector` ×1480 · `Bluetooth` ×1365 · `XLR Connector` ×1335 · `3.5mm Jack` ×808 · `Wired` ×770 · `RCA` ×736

Liste complète : `listes/Musical_Instruments.txt`.

*F6 separateurs* — exemples :

- `1/4 Inch Right-angled, Ts Connector (Pancake Type)`
- `Bluetooth, USB, Serial Port, WiFi`
- `1/4-Inch Stereo, XLR to XLR, XLR`
- `1/4" Straight, 1/4" Angle`
- `XLR Female, XLR`
- `1/4" TS, XLR`
- `Clip, Screw`
- `Bluetooth, USB, Auxillary`

*F7 numeriques* — exemples :

- `6.35mm`
- `1/4`
- `2-Pin`
- `2.5`
- `3.5 Mm`
- `2.4GHz`
- `3.5mm`
- `2.5mm`

### `hasNumberOfStrings` — 27 valeurs distinctes

**Drapeaux : F7 numeriques 27**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `6` ×17936 · `4` ×10660 · `5` ×1041 · `8` ×435 · `12` ×434 · `7` ×320 · `3` ×193 · `10` ×148 · `2` ×98 · `16` ×47 · `11` ×44 · `21` ×41 · `22` ×37 · `24` ×35 · `19` ×33 · `18` ×31 · `15` ×23 · `36` ×21 · `9` ×20 · `17` ×19 · `20` ×15 · `29` ×11 · `26` ×10 · `88` ×9 · `13` ×9 · `32` ×7 · `30` ×5

*F7 numeriques* — exemples :

- `6`
- `4`
- `12`
- `8`
- `36`
- `5`
- `88`
- `7`

### `hasPowerSource` — 54 valeurs distinctes

**Drapeaux : F5 longues 2, F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Corded Electric` ×19593 · `Battery Powered` ×7669 · `Alkaline` ×867 · `Adapter` ×629 · `Lithium Ion` ×343 · `Usb Microphone` ×320 · `Lithium` ×237 · `Lithium Manganese Dioxide` ×227 · `Lithium Polymer` ×190 · `Rechargeable` ×170 · `USB` ×159 · `Plug` ×158 · `Lithium Metal` ×149 · `Usb Condenser` ×123 · `Usb-c` ×108 · `Zinc Carbon` ×87 · `Phantom Power: All Condenser Microphones Require Phantom Power to Operate. Please Refer to the User Manual for More Details on Power Requirements` ×48 · `Manual` ×44 · `Power Adapter` ×32 · `Nimh` ×32 · `Solar Powered` ×30 · `Handheld` ×28 · `Electrical` ×26 · `Manganese` ×26 · `Adaptor` ×24 · `Powersource` ×22 · `Usb Cable` ×22 · `Phantom Power: All Condenser Microphones Require Phantom Power to Operate. Please Refer to the User Manual for More Details on Power Requirements.phantom Power: All Condenser Microphones Require Phantom Power to Operate. Please Refer to the User Manual for More Details on Power Requirements. See More` ×18 · `Zinc` ×16 · `Polymer` ×15 · `Solid-state` ×14 · `100-watt` ×14 · `Audio` ×13 · `Nicad` ×13 · `120w` ×12 · `Aa Batteries` ×11 · `48v Phantom Power` ×11 · `Jack` ×10 · `Organ` ×10 · `Plug in Electric` ×9 · `Analog` ×8 · `Battery Powered,lithium Battery` ×7 · `Aaa,battery Powered` ×7 · `Lead Acid` ×7 · `Battery Powered,dc Adapter` ×6 · `Wired Electric` ×6 · `Lithium-nickel Manganese Cobalt (nmc)` ×6 · `Silver Oxide` ×6 · `Phantom` ×6 · `Ac Adapter` ×6 · `Ion` ×5 · `Dc Power Cord` ×5 · `Coaxial` ×5 · `Corded Electric, Battery Powered` ×1

*F5 longues* — exemples :

- `Phantom Power: All Condenser Microphones Require Phantom Power to Operate. Please Refer to the User Manual for More Details on Power Requirements.phantom Power:`
- `Phantom Power: All Condenser Microphones Require Phantom Power to Operate. Please Refer to the User Manual for More Details on Power Requirements`

*F6 separateurs* — exemples :

- `Corded Electric, Battery Powered`

### `hasSpecialFeature` — 383 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Portable` ×2859 · `Wireless` ×2283 · `Clip` ×2272 · `Stand` ×1648 · `Braided` ×1071 · `Lightweight` ×977 · `Short Circuit Protection` ×766 · `3.5mm Jack` ×705 · `XLR` ×704 · `Volume Control` ×523

Liste complète : `listes/Musical_Instruments.txt`.

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Kids` ×5299 · `Adult` ×4736 · `Men` ×4190 · `Women` ×3638 · `Unisex` ×2158 · `Girls` ×529 · `Baby` ×388 · `Boys` ×329 · `Teen` ×195 · `Toddler` ×86 · `Pets` ×73 · `Seniors` ×64

### `hasCountryOfOrigin` — 42 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `China` ×11739 · `USA` ×3449 · `Taiwan` ×641 · `Canada` ×516 · `Japan` ×383 · `Germany` ×262 · `France` ×212 · `Thailand` ×208 · `Mexico` ×184 · `United Kingdom` ×181 · `Indonesia` ×171 · `India` ×118 · `Italy` ×84 · `Turkey` ×82 · `Switzerland` ×80 · `Korea, Republic Of` ×74 · `Nepal` ×63 · `Malaysia` ×53 · `Vietnam` ×51 · `Philippines` ×46 · `Austria` ×42 · `Denmark` ×38 · `Spain` ×22 · `Hong Kong` ×20 · `Bulgaria` ×18 · `Australia` ×16 · `Israel` ×15 · `Sweden` ×11 · `Peru` ×11 · `Brazil` ×11 · `Romania` ×11 · `Poland` ×9 · `Slovenia` ×9 · `Netherlands` ×8 · `Russian Federation` ×7 · `Argentina` ×6 · `Egypt` ×6 · `Pakistan` ×6 · `New Zealand` ×5 · `American Samoa` ×5 · `Ghana` ×5 · `Ireland` ×5

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasIncludedComponent` — 76 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Microphone` ×4917 · `Case` ×1620 · `Battery` ×1538 · `Not Included` ×1335 · `Warranty Card` ×1158 · `Mallets` ×753 · `Usb Cable` ×656 · `User Manual` ×639 · `Cymbal` ×631 · `Knob` ×623

Liste complète : `listes/Musical_Instruments.txt`.

### `hasFretboardMaterial` — 101 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 3**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Rosewood` ×8561 · `Maple Wood` ×1909 · `Ebony Wood` ×791 · `Ebony` ×590 · `Mahogany Wood` ×511 · `Mahogany` ×382 · `Maple` ×261 · `Walnut Wood` ×205 · `Laurel Wood` ×197 · `Basswood` ×179

Liste complète : `listes/Musical_Instruments.txt`.

*F6 separateurs* — exemples :

- `Rosewood;Maple`
- `Maple;Rosewood`
- `Rosewood;Ebony`

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×11569 · `2-3 Pack` ×1051 · `4-6 Pack` ×918 · `7-12 Pack` ×799 · `Bulk (13+)` ×659

### `hasHandOrientation` — 7 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Right` ×12619 · `Ambidextrous` ×901 · `Left` ×652 · `Left, Right` ×56 · `Right Handed` ×7 · `Right Hand` ×6 · `R` ×5

*F6 separateurs* — exemples :

- `Left, Right`

### `hasInstrument` — 71 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 36**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Ukulele` ×3106 · `Violin` ×2834 · `Guitar` ×1744 · `Acoustic Guitar` ×917 · `Electric Guitar` ×862 · `Cello` ×691 · `Banjo` ×669 · `Bass Guitar` ×513 · `Mandolin` ×484 · `Guitar, Ukulele` ×458

Liste complète : `listes/Musical_Instruments.txt`.

*F6 separateurs* — exemples :

- `Cello, Violin`
- `Guitar, Ukulele`
- `Guitar, Violin`
- `Guitar, Violin, Ukulele`
- `Acoustic Guitar, Electric Guitar`
- `Guitar, Mandolin`
- `Guitar, Banjo`
- `Acoustic Guitar, Ukulele`

### `hasFinish` — 73 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Polished` ×5451 · `Powder Coated` ×976 · `Painted` ×745 · `Satin` ×656 · `Unfinished` ×570 · `Metal` ×557 · `Varnish` ×528 · `Aluminum` ×328 · `Matte` ×281 · `Lacquered` ×230

Liste complète : `listes/Musical_Instruments.txt`.

*F6 separateurs* — exemples :

- `Vintage Brown / Satin`

### `hasStringMaterial` — 75 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Nylon` ×3159 · `Nickel` ×2193 · `Alloy Steel` ×2104 · `Phosphor Bronze` ×820 · `Stainless Steel` ×701 · `Steel` ×658 · `Bronze` ×594 · `Nickel Steel` ×514 · `Brass` ×416 · `Aquila Super Nylgut®` ×132

Liste complète : `listes/Musical_Instruments.txt`.

*F6 separateurs* — exemples :

- `Silk & Steel`
- `Alloy Steel; Brass; Nickel Plain`

### `hasPolarPattern` — 13 valeurs distinctes

**Drapeaux : F6 separateurs 6**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Unidirectional` ×5773 · `Omnidirectional` ×3327 · `Bidirectional` ×183 · `Multipattern` ×119 · `Unidirectional, Omnidirectional` ×84 · `Super-cardioid` ×74 · `Bidirectional, Unidirectional, Omnidirectional` ×50 · `Unidirectional, Bidirectional, Omnidirectional` ×34 · `Hyper-cardioid` ×25 · `Unidirectional, Bidirectional` ×8 · `Lavalier Microphone` ×6 · `Cardioid, Omnidirectional` ×6 · `Bidirectional, Omnidirectional` ×5

*F6 separateurs* — exemples :

- `Unidirectional, Omnidirectional`
- `Unidirectional, Bidirectional, Omnidirectional`
- `Bidirectional, Unidirectional, Omnidirectional`
- `Unidirectional, Bidirectional`
- `Bidirectional, Omnidirectional`
- `Cardioid, Omnidirectional`

### `hasInstrumentKey` — 48 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `C` ×2503 · `A` ×2121 · `B Flat` ×851 · `G` ×535 · `D` ×440 · `F` ×383 · `Bb` ×228 · `E` ×164 · `E Flat` ×160 · `B` ×156 · `F Sharp` ×48 · `C Major` ×41 · `Eb` ×38 · `A Minor` ×26 · `A Flat` ×23 · `G Major` ×21 · `Tunable` ×20 · `Z` ×18 · `A-440` ×18 · `GCEA` ×13 · `Chromatic` ×11 · `E,g` ×11 · `A Major` ×10 · `C Key` ×10 · `17` ×10 · `D Flat` ×10 · `All` ×10 · `Key of f` ×9 · `C;D` ×8 · `C G A` ×7 · `C Sharp` ×7 · `Bb/F` ×7 · `C Note` ×6 · `Tuning: GDGBD` ×6 · `D Minor` ×6 · `Soprano` ×6 · `D Major` ×6 · `A Note` ×5 · `C/G` ×5 · `G Sharp` ×5 · `Standard` ×5 · `F Major` ×5 · `G Flat` ×5 · `Bb,B flat,B-Flat` ×5 · `Double Holes in Low C-C#` ×5 · `Diatonic C` ×5 · `A Sharp` ×5 · `bb-flat` ×5

*F6 separateurs* — exemples :

- `C;D`

### `hasMountingType` — 55 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Wall Mount` ×1856 · `Tabletop` ×769 · `Floor` ×342 · `Flush Mount` ×295 · `Freestanding` ×168 · `Floor Mount` ×164 · `Plug Mount` ×157 · `Pole Mount` ×153 · `Adhesive` ×143 · `Hanging` ×88 · `Rack Mount` ×70 · `Ceiling Mount` ×60 · `Tripod` ×43 · `Surface Mount` ×39 · `Tabletop Mount` ×34 · `Screw In` ×34 · `Tripod Mount` ×33 · `Clip-On` ×30 · `Panel Mount` ×28 · `Plug-in Mount` ×25 · `Coaxial` ×24 · `Door Mount` ×21 · `Phone Mount` ×20 · `Stick` ×19 · `Wheel Mount` ×19 · `Tilt` ×16 · `Portable` ×15 · `Installationmethod` ×15 · `Peel` ×13 · `Handlebar Mount` ×13 · `Magnetic Mount` ×12 · `Tripod Speaker` ×12 · `Car Mount` ×11 · `Pole` ×11 · `Stem Mount` ×10 · `Bolt-On` ×10 · `Floor Mount/truss Mount` ×10 · `Portable,usb` ×10 · `Wedge` ×9 · `Right Angle` ×9 · `Snap in Mount` ×8 · `Ground Mount` ×7 · `Face Mount` ×7 · `Floor Stand` ×7 · `Clamp Mount` ×7 · `Shelf Mount` ×7 · `Speaker` ×7 · `Handlebar` ×7 · `Freestanding, Found in Image` ×6 · `Sewing` ×6 · `Hook` ×6 · `Surface` ×6 · `Flange Mount` ×5 · `Board Mount` ×5 · `Found in Image, Freestanding` ×5

*F6 separateurs* — exemples :

- `Freestanding, Found in Image`
- `Found in Image, Freestanding`

### `hasClosureType` — 19 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Zipper` ×2202 · `Toggle` ×573 · `Pull On` ×164 · `Buckle` ×66 · `Drawstring` ×46 · `Twist Lock` ×40 · `Push Lock` ×34 · `Button` ×34 · `Snap` ×33 · `Hook and Loop` ×32 · `Clip` ×23 · `Flap` ×21 · `Ear Loop` ×19 · `Magnetic` ×14 · `Elastic` ×12 · `Hook` ×10 · `Hook and Loop, Zipper` ×8 · `Loop, Hook` ×6 · `Self-seal` ×5

*F6 separateurs* — exemples :

- `Loop, Hook`
- `Hook and Loop, Zipper`

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×2131 · `School Age` ×515 · `Preschool` ×223 · `Infant` ×100 · `Teen` ×83 · `Preteen` ×81 · `Toddler` ×71 · `Newborn` ×12

### `hasItemForm` — 110 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 56%, F6 separateurs 13**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Standard Packaging` ×1477 · `WAV` ×115 · `MP3 Audio` ×89 · `Liquid` ×52 · `Coil` ×52 · `Spray` ×44 · `Frustration-Free Packaging` ×39 · `Sheet` ×35 · `Oil` ×35 · `USB Memory Stick` ×20

Liste complète : `listes/Musical_Instruments.txt`.

*F3 hapax* — exemples :

- `Flakes`
- `Sticks, Knots`
- `Butter`
- `Foam`
- `Sheets`
- `Software Key Card, Karaoke`
- `Dust`
- `WMA, WAV`

*F6 separateurs* — exemples :

- `Sticks, Knots`
- `Software Key Card, Karaoke`
- `WMA, WAV`
- `WAV, AVI, MPEG`
- `Oil, Butter`
- `Multiple Formats, Color, NTSC`
- `Address Book, Organizer`
- `WMA, MP3 Audio`

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×1039

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC09-Heavy Plus` ×236 · `LC03-Light` ×122 · `LC10-Very Heavy` ×114 · `LC08-Heavy` ×107 · `LC01-Ultra Light` ×78 · `LC04-Light Medium` ×70 · `LC05-Medium` ×60 · `LC07-Medium Heavy` ×60 · `LC06-Medium Plus` ×59 · `LC02-Very Light` ×51 · `LC11-Ultra Heavy` ×13 · `LC12-Industrial` ×10

### `hasCareInstruction` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Wipe with Dry Cloth` ×415 · `Hand Wash Only` ×154 · `Machine Wash` ×150 · `Wipe with Damp Cloth` ×98 · `Hand Wash` ×58 · `Wipe Clean` ×48

### `hasReusability` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×419 · `Reusable` ×85 · `Rechargeable` ×36 · `Lavalier Microphone` ×1

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×363

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP01-Tiny` ×91 · `CAP02-Very Small` ×74 · `CAP10-Massive` ×57 · `CAP03-Small` ×52 · `CAP08-Very Large` ×23 · `CAP05-Medium` ×18 · `CAP09-Extra Large` ×13 · `CAP07-Large` ×6 · `CAP06-Medium Large` ×6 · `CAP04-Medium Small` ×5

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×219

### `hasBladeLengthCategory` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL06-Long` ×5 · `BL04-Medium Short` ×2 · `BL07-Very Long` ×2 · `BL08-Extra Long` ×1 · `BL03-Short` ×1

