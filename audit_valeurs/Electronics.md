# Electronics — vocabulaire des relations

37 relations, 16647989 triplets, 112604 valeurs distinctes au total. **23 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 6 187 761 | 817 | 1093 | 15% | 0.00 | F1 ouverte |
| `hasMainCategory` | 1 503 103 | 41 | 45 | 5% | 0.00 | F6 separateurs 13 |
| `hasBrand` | 1 486 275 | 51 771 | 37119 | 0% | 0.03 | F1 ouverte |
| `hasWeightCategory` | 1 320 613 | 15 | 43 | 0% | 0.00 | — |
| `hasVolumeCategory` | 767 674 | 15 | 32 | 0% | 0.00 | — |
| `hasCompatibility` | 708 710 | 37 142 | 44741 | 69% | 0.05 | F1 ouverte, F3 hapax 69%, F6 separateurs 423, F9 artefacts 16, F11 troncature 1 |
| `hasSpecialFeature` | 678 643 | 5 582 | 2328 | 7% | 0.01 | F1 ouverte, F6 separateurs 68, F9 artefacts 16 |
| `hasColor` | 612 484 | 1 832 | 1141 | 0% | 0.00 | F1 ouverte, F7 numeriques 255 |
| `hasPriceRange` | 526 343 | 6 | 9 | 0% | 0.00 | — |
| `hasConnectivity` | 483 182 | 5 323 | 1155 | 68% | 0.01 | F1 ouverte, F3 hapax 68%, F6 separateurs 114, F9 artefacts 16, F11 troncature 1 |
| `hasTargetAudience` | 285 457 | 12 | 19 | 0% | 0.00 | — |
| `hasMaterial` | 263 692 | 2 900 | 2883 | 69% | 0.01 | F1 ouverte, F3 hapax 69%, F7 numeriques 718, F9 artefacts 1 |
| `hasPackSize` | 214 362 | 5 | 8 | 0% | 0.00 | — |
| `hasFormFactor` | 213 924 | 149 | 220 | 0% | 0.00 | F1 ouverte, F6 separateurs 2, F7 numeriques 12 |
| `hasStyle` | 170 073 | 877 | 823 | 1% | 0.01 | F1 ouverte |
| `hasCountryOfOrigin` | 143 666 | 66 | 97 | 0% | 0.00 | F1 ouverte, F6 separateurs 1 |
| `hasPlatform` | 139 453 | 176 | 348 | 3% | 0.00 | F1 ouverte, F6 separateurs 12 |
| `hasScreenSize` | 128 945 | 6 | — | 0% | 0.00 | — |
| `hasMountingType` | 124 185 | 340 | 215 | 1% | 0.00 | F1 ouverte, F6 separateurs 8 |
| `hasPowerSource` | 107 697 | 92 | 88 | 4% | 0.00 | F1 ouverte, F6 separateurs 9, F7 numeriques 5 |
| `hasIncludedComponent` | 92 168 | 463 | 259 | 1% | 0.01 | F1 ouverte |
| `hasOperatingSystem` | 91 536 | 3 219 | 828 | 66% | 0.04 | F1 ouverte, F3 hapax 66%, F5 longues 559, F6 separateurs 1752, F9 artefacts 1 |
| `hasMemoryType` | 66 847 | 68 | — | 0% | 0.00 | F1 ouverte, F6 separateurs 9 |
| `hasProcessorBrand` | 63 768 | 80 | — | 0% | 0.00 | F1 ouverte |
| `hasAgeRange` | 62 382 | 8 | 14 | 0% | 0.00 | — |
| `hasResolution` | 37 902 | 980 | — | 46% | 0.03 | F1 ouverte, F6 separateurs 44, F7 numeriques 753, F9 artefacts 1 |
| `hasFinish` | 32 614 | 122 | 144 | 1% | 0.00 | F1 ouverte |
| `hasReusability` | 32 358 | 16 | 28 | 69% | 0.00 | — |
| `hasItemForm` | 25 080 | 361 | 370 | 58% | 0.01 | F1 ouverte, F3 hapax 58%, F6 separateurs 27 |
| `hasAvailabilityStatus` | 19 266 | 1 | 3 | 0% | 0.00 | — |
| `hasClosureType` | 14 964 | 38 | 60 | 3% | 0.00 | F6 separateurs 1 |
| `hasCareInstruction` | 14 602 | 49 | 28 | 0% | 0.00 | F6 separateurs 1 |
| `hasBatteryInclusion` | 8 217 | 1 | 5 | 0% | 0.00 | — |
| `hasLoadCategory` | 8 017 | 12 | 26 | 0% | 0.00 | — |
| `hasBatteryRequirement` | 6 072 | 1 | 4 | 0% | 0.00 | — |
| `hasCapacityCategory` | 5 819 | 10 | 9 | 0% | 0.00 | — |
| `hasBladeLengthCategory` | 135 | 8 | 11 | 0% | 0.06 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasIncludedComponent` ↔ `hasStyle` | 43 | `Adapter`, `Backpack`, `Bag`, `Battery`, `Black`, `Bluetooth` |
| `hasFormFactor` ↔ `hasStyle` | 27 | `1 Pack`, `Adapter`, `Bag`, `Box`, `Built-in`, `Bullet` |
| `hasItemForm` ↔ `hasStyle` | 25 | `1 Pack`, `2 Pack`, `5 Pack`, `Backlit Keyboard`, `Bag`, `Black` |
| `hasFinish` ↔ `hasStyle` | 23 | `Antique`, `Black`, `Blue`, `Brass`, `Clear`, `Coffee` |
| `hasCategory` ↔ `hasStyle` | 21 | `Backpacks`, `Bluetooth`, `Cable Ties`, `Camera`, `Car`, `Cool` |
| `hasMountingType` ↔ `hasStyle` | 19 | `Built-in`, `Car`, `Foldable`, `Handheld`, `Hanging`, `Magnetic` |
| `hasIncludedComponent` ↔ `hasMountingType` | 17 | `Adhesive Mount`, `Car`, `Car Mount`, `Flush Mount`, `Hook`, `Monitor` |
| `hasCategory` ↔ `hasIncludedComponent` | 15 | `Accessories`, `Batteries`, `Binoculars`, `Bluetooth`, `Cable Straps`, `Cable Ties` |
| `hasFormFactor` ↔ `hasIncludedComponent` | 15 | `Adapter`, `Bag`, `Box`, `Case`, `Cover`, `Desktop` |
| `hasIncludedComponent` ↔ `hasItemForm` | 13 | `Amplifier`, `Backdrop`, `Bag`, `Black`, `Blu-ray`, `Box` |
| `hasFormFactor` ↔ `hasMountingType` | 11 | `Built-in`, `Clip-On`, `Foldable`, `Handheld`, `Pocket`, `Portable` |
| `hasFormFactor` ↔ `hasItemForm` | 9 | `1 Pack`, `Bag`, `Bar`, `Box`, `Notebook`, `Plastic` |
| `hasIncludedComponent` ↔ `hasPlatform` | 9 | `Camcorder`, `Camera`, `Desktop`, `Headphones`, `Laptop`, `Speaker` |
| `hasCategory` ↔ `hasMainCategory` | 6 | `Amazon Devices`, `Car Electronics`, `Computers`, `Musical Instruments`, `Office Products`, `Video Games` |
| `hasCategory` ↔ `hasMountingType` | 6 | `Car`, `Car Audio`, `Phone`, `Portable`, `Tabletop`, `Truck` |
| `hasCategory` ↔ `hasPlatform` | 6 | `Camera`, `Headphones`, `Laptops`, `Speakers`, `Television`, `Windows 7 Home Premium` |
| `hasFinish` ↔ `hasItemForm` | 6 | `Black`, `Cream`, `Creme`, `Crystal`, `Oil`, `Plastic` |
| `hasFormFactor` ↔ `hasPlatform` | 6 | `Chromebook`, `Desktop`, `Headphones`, `Laptop`, `Notebook`, `Smartphone` |
| `hasIncludedComponent` ↔ `hasPowerSource` | 6 | `Adapter`, `Battery Powered`, `Manual`, `Power`, `Power Adapter`, `USB` |
| `hasPowerSource` ↔ `hasStyle` | 6 | `10`, `Adapter`, `Handheld`, `Manual`, `Rechargeable`, `Wireless` |
| `hasClosureType` ↔ `hasMountingType` | 5 | `Clip`, `Hook`, `Magnetic`, `Screw`, `Snap` |
| `hasClosureType` ↔ `hasStyle` | 4 | `Elastic`, `Hook and Loop`, `Magnetic`, `Snap` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasCategory` ↔ `hasItemForm` | 3 | `Car Audio`, `Pyle`, `Tablets` |
| `hasFinish` ↔ `hasMountingType` | 3 | `Adhesive`, `Clip`, `Magnetic` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasCategory` ↔ `hasCompatibility` | 96 | **161 425** | 2 262 531 | 164 928 | `Tablets` 57236/40220 · `Television` 113959/34251 · `Laptops` 32943/31696 · `Camera` 252606/26537 |
| `hasCompatibility` ↔ `hasSpecialFeature` | 465 | **39 878** | 503 239 | 206 864 | `Laptop` 49479/11880 · `Camera` 26537/8703 · `Monitor` 14427/2194 · `GPS` 1781/1894 |
| `hasCompatibility` ↔ `hasPlatform` | 61 | **26 979** | 320 789 | 125 631 | `PC` 10918/53435 · `Laptop` 49479/7035 · `Tablet` 24922/2778 · `Smartphone` 36813/854 |
| `hasConnectivity` ↔ `hasSpecialFeature` | 191 | **25 062** | 413 381 | 166 456 | `Wireless` 39422/15699 · `Bluetooth` 43550/4143 · `Plug` 1226/1472 · `Infrared` 22057/827 |
| `hasOperatingSystem` ↔ `hasPlatform` | 59 | **24 327** | 78 510 | 100 984 | `Android` 12858/9894 · `Windows` 58080/8495 · `Chrome OS` 2651/1381 · `Linux` 1151/4166 |
| `hasCategory` ↔ `hasSpecialFeature` | 53 | **22 254** | 2 344 277 | 77 543 | `Camera` 252606/8703 · `Car` 68986/2345 · `GPS` 20957/1894 · `Bluetooth` 1837/4143 |
| `hasSpecialFeature` ↔ `hasStyle` | 213 | **12 443** | 280 153 | 63 544 | `Portable` 35015/2086 · `Travel` 10324/1452 · `Phone` 2437/1135 · `Flat` 7271/1037 |
| `hasPlatform` ↔ `hasSpecialFeature` | 37 | **11 624** | 114 784 | 27 778 | `Laptop` 7035/11880 · `Android` 9894/1531 · `Tablet` 2778/1115 · `Camera` 532/8703 |
| `hasFormFactor` ↔ `hasSpecialFeature` | 42 | **9 688** | 186 613 | 113 547 | `Compact` 9905/5537 · `Portable` 2015/35015 · `Laptop` 986/11880 · `Smartphone` 680/147 |
| `hasCompatibility` ↔ `hasIncludedComponent` | 90 | **9 161** | 225 680 | 43 967 | `Mouse` 1997/4106 · `Keyboard` 7508/1750 · `Monitor` 14427/1289 · `Earphone` 469/456 |
| `hasIncludedComponent` ↔ `hasSpecialFeature` | 127 | **7 860** | 61 603 | 74 097 | `Microphone` 1773/13265 · `Monitor` 1289/2194 · `Stand` 4682/580 · `Camera` 357/8703 |
| `hasColor` ↔ `hasFinish` | 50 | **5 210** | 544 619 | 19 528 | `Clear` 11931/1308 · `Black` 266280/1011 · `Gold` 15037/710 · `Silver` 33204/400 |
| `hasBrand` ↔ `hasProcessorBrand` | 28 | **5 172** | 58 496 | 60 506 | `Intel` 2974/45302 · `AMD` 937/11055 · `Apple` 4071/594 · `NVIDIA` 298/2367 |
| `hasReusability` ↔ `hasSpecialFeature` | 4 | **3 793** | 13 536 | 33 763 | `Rechargeable` 12080/2588 · `Reusable` 1448/1197 · `Removable` 6/782 · `Waterproof` 2/29196 |
| `hasBrand` ↔ `hasCompatibility` | 222 | **3 700** | 140 096 | 154 292 | `GoPro` 635/521 · `Sony` 14866/297 · `Universal` 288/215 · `Dell` 11193/153 |
| `hasCategory` ↔ `hasConnectivity` | 12 | **3 420** | 414 481 | 84 050 | `Bluetooth` 1837/43550 · `Wireless` 665/39422 · `GPS` 20957/477 · `Floppy` 348/508 |
| `hasBrand` ↔ `hasSpecialFeature` | 156 | **3 380** | 93 214 | 62 871 | `Digital` 753/1671 · `Universal` 288/5599 · `Toshiba` 2856/160 · `Sony` 14866/151 |
| `hasColor` ↔ `hasStyle` | 215 | **3 327** | 523 918 | 74 952 | `Colorful` 494/336 · `Marble` 167/263 · `Camouflage` 202/157 · `Black` 266280/84 |
| `hasBrand` ↔ `hasConnectivity` | 49 | **2 859** | 4 680 | 151 114 | `RCA` 1934/10655 · `Ring` 327/181 · `Cable` 197/133 · `DC` 94/85 |
| `hasCompatibility` ↔ `hasOperatingSystem` | 59 | **2 859** | 72 836 | 81 605 | `Mac` 737/668 · `Android` 608/12858 · `PC` 10918/445 · `Windows` 411/58080 |
| `hasMountingType` ↔ `hasSpecialFeature` | 51 | **2 672** | 61 304 | 59 150 | `Foldable` 872/6205 · `Portable` 543/35015 · `Phone` 140/2437 · `Speaker` 108/590 |
| `hasCompatibility` ↔ `hasFormFactor` | 30 | **2 421** | 124 398 | 126 051 | `Laptop` 49479/986 · `Smartphone` 36813/680 · `Notebook` 256/368 · `Watch` 443/92 |
| `hasOperatingSystem` ↔ `hasSpecialFeature` | 38 | **2 380** | 81 282 | 13 825 | `Android` 12858/1531 · `IOS` 3967/398 · `PC` 445/155 · `Mac` 668/86 |
| `hasColor` ↔ `hasMaterial` | 73 | **2 172** | 465 251 | 162 182 | `Silver` 33204/955 · `Wood` 200/3871 · `Nickel` 83/594 · `Carbon Fiber` 69/1482 |
| `hasFinish` ↔ `hasMaterial` | 39 | **2 161** | 15 105 | 187 190 | `Silver` 400/955 · `Nickel` 269/594 · `Plastic` 247/39082 · `Metal` 197/43259 |
| `hasCompatibility` ↔ `hasStyle` | 89 | **1 890** | 122 586 | 7 606 | `Laptop` 49479/460 · `Phone` 331/1135 · `Smart Watch` 204/114 · `Smartwatch` 487/77 |
| `hasColor` ↔ `hasSpecialFeature` | 166 | **1 833** | 475 798 | 160 643 | `Image` 199/740 · `Color` 914/103 · `Iphone` 75/161 · `1080p` 47/54 |
| `hasBrand` ↔ `hasStyle` | 85 | **1 813** | 16 182 | 14 411 | `Digital` 753/356 · `Braided` 85/240 · `Black` 95/84 · `Butterfly` 78/77 |
| `hasBrand` ↔ `hasColor` | 111 | **1 633** | 17 021 | 354 467 | `Blue` 113/47981 · `Cherry` 160/113 · `Black` 95/266280 · `Epson` 780/94 |
| `hasConnectivity` ↔ `hasFormFactor` | 17 | **1 624** | 2 047 | 5 904 | `ATX` 1615/1477 · `Portable` 39/2015 · `Adapter` 138/20 · `Ring` 181/18 |
| `hasCompatibility` ↔ `hasConnectivity` | 144 | **1 585** | 250 299 | 340 824 | `GPS` 1781/477 · `Adapter` 3918/138 · `HDMI` 78/33640 · `Bluetooth` 31/43550 |
| `hasConnectivity` ↔ `hasMountingType` | 19 | **1 574** | 10 085 | 5 665 | `Coaxial` 7115/790 · `Plug In` 469/1381 · `Play` 110/94 · `Plug` 1226/42 |
| `hasFinish` ↔ `hasSpecialFeature` | 33 | **1 283** | 15 357 | 28 954 | `Projector` 668/1633 · `Magnetic` 192/3385 · `Scratch Resistant` 48/13692 · `Clear` 1308/33 |
| `hasBrand` ↔ `hasIncludedComponent` | 34 | **1 282** | 1 449 | 17 747 | `Batteries` 276/473 · `Case` 244/374 · `Cable` 197/927 · `USB` 76/91 |

## Le vocabulaire, relation par relation

### `hasCategory` — 817 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Accessories` ×1025284 · `Computers` ×647490 · `Photo` ×252714 · `Camera` ×252606 · `Cases` ×209524 · `Video` ×186835 · `Bags` ×167655 · `Peripherals` ×166202 · `Computer Accessories` ×166099 · `Laptop Accessories` ×131592

Liste complète : `listes/Electronics.txt`.

### `hasMainCategory` — 41 valeurs distinctes

**Drapeaux : F6 separateurs 13**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Computers` ×418744 · `All Electronics` ×376386 · `Camera & Photo` ×223641 · `Cell Phones & Accessories` ×138207 · `Home Audio & Theater` ×106497 · `Industrial & Scientific` ×50553 · `Car Electronics` ×27330 · `Tools & Home Improvement` ×24041 · `Amazon Home` ×21298 · `Office Products` ×21248 · `AMAZON FASHION` ×18388 · `Sports & Outdoors` ×14577 · `Automotive` ×13956 · `GPS & Navigation` ×9338 · `Amazon Devices` ×8483 · `Portable Audio & Accessories` ×8049 · `Musical Instruments` ×6668 · `Toys & Games` ×3944 · `Health & Personal Care` ×3072 · `All Beauty` ×1848 · `Arts, Crafts & Sewing` ×1496 · `Apple Products` ×1078 · `Video Games` ×1042 · `Baby` ×797 · `Books` ×727 · `Pet Supplies` ×415 · `Software` ×388 · `Amazon Fire TV` ×248 · `Appliances` ×236 · `Grocery` ×195 · `Movies & TV` ×75 · `Buy a Kindle` ×50 · `Handmade` ×34 · `Fire Phone` ×31 · `Premium Beauty` ×6 · `Gift Cards` ×5 · `Collectible Coins` ×5 · `Digital Music` ×3 · `Magazine Subscriptions` ×2 · `Unique Finds` ×1 · `Collectibles & Fine Art` ×1

*F6 separateurs* — exemples :

- `Cell Phones & Accessories`
- `Sports & Outdoors`
- `Industrial & Scientific`
- `Portable Audio & Accessories`
- `Camera & Photo`
- `Home Audio & Theater`
- `GPS & Navigation`
- `Tools & Home Improvement`

### `hasBrand` — 51 771 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `HP` ×21592 · `Sony` ×14866 · `SAMSUNG` ×13070 · `Dell` ×11193 · `Lenovo` ×10599 · `ASUS` ×7620 · `Neewer` ×6831 · `Canon` ×5548 · `Fintie` ×5353 · `Acer` ×5258

Liste complète : `listes/Electronics.txt`.

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W06-Light Plus` ×198928 · `W05-Light` ×192612 · `W04-Very Light` ×155710 · `W03-Ultra Light` ×119528 · `W02-Feather` ×108973 · `W07-Light Medium` ×108298 · `W01-Micro` ×78836 · `W08-Medium` ×70563 · `W11-Heavy` ×63024 · `W10-Medium Heavy` ×54021 · `W09-Medium Plus` ×53540 · `W12-Heavy Plus` ×37990 · `W13-Very Heavy` ×33199 · `W14-Ultra Heavy` ×22967 · `W15-Extreme` ×22424

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×139510 · `S07-Small Medium` ×99963 · `S05-Small` ×90911 · `S06-Small Plus` ×88545 · `S09-Medium Plus` ×67747 · `S11-Large` ×47481 · `S10-Medium Large` ×44280 · `S04-Very Small` ×44206 · `S02-Tiny` ×36019 · `S03-Mini` ×34321 · `S12-Large Plus` ×25844 · `S01-Micro` ×20755 · `S13-Very Large` ×14421 · `S14-Extra Large` ×8169 · `S15-Massive` ×5502

### `hasCompatibility` — 37 142 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 69%, F6 separateurs 423, F9 artefacts 16, F11 troncature 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Laptop` ×49479 · `Tablets` ×40220 · `Personal Computer` ×39271 · `Smartphone` ×36813 · `Television` ×34251 · `Laptops` ×31696 · `Camera` ×26537 · `Desktop` ×26326 · `Tablet` ×24922 · `Cameras` ×14542

Liste complète : `listes/Electronics.txt`.

*F11 troncature* — exemples :

- `For Zen DAC Zen CAN and 4.4mm DAC AMP...`

*F3 hapax* — exemples :

- `Entune`
- `Rexing V1-4K`
- `V1P`
- `V2 Pro`
- `Wacom Cintiq Pro 13`
- `Apps: QooCam Applcable IOS`
- `2015 7.9 Inch`
- `MacBook Pro or Other Type C Devices`

*F6 separateurs* — exemples :

- `32GB & 128GB`
- `IPhone 8|iPhone 7`
- `Apple AirPods (1st & 2nd Generation)`
- `Playstation & More`
- `Compatible with IPhone & Android Phone`
- `Tablet & Phone:iPad Pro(11`
- `X380 Yoga & X390 Yoga Laptop`
- `Airpods 1 & 2`

*F9 artefacts* — exemples :

- `💻2022 IPad Pro 11-inch 12.9 Inch`
- `🔋 Compatible Battery P`
- `A1671💡iPad Pro 10.5" 2017- Model A1701`
- `A1709💡iPad Pro 9.7" 2016- Model A1673`
- `IPad Pro Charger Cable Cord🔥2021`
- `11''🔥2020`
- `✔️Non PoE Device`
- `✔️ for IPad 10.2" 2021 9th Gen. - A2602`

### `hasSpecialFeature` — 5 582 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 68, F9 artefacts 16**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Lightweight` ×37095 · `Portable` ×35015 · `Waterproof` ×29196 · `Ergonomic` ×21613 · `Wireless` ×15699 · `Anti-Slip` ×15078 · `Heavy Duty Protection` ×14938 · `Scratch Resistant` ×13692 · `Microphone` ×13265 · `Laptop` ×11880

Liste complète : `listes/Electronics.txt`.

*F6 separateurs* — exemples :

- `Plug & Play`
- `Outdoor & Indoor`
- `Touch Bar | Touch ID Sensor`
- `Car Audio & Video`
- `BIONZ X Image Processor & Front-End LSI`
- `Free Lifetime Map & Traffic Updates`
- `Approved FCC & CE`
- `Available for Android & Apple IOS`

*F9 artefacts* — exemples :

- `📍Native 1080P&4K Support`
- `📍Shorter Throw Distance`
- `✔️After-sales Email: Support@wimius.com`
- `✔️WiFi 6 Support and 5G`
- `✔️2.4`
- `✔️±50° Zoom Function`
- `🔥Bidirectional 5.1 Bluetooth Connection`
- `💙1200Mbps Dual Band Signal Booster`

### `hasColor` — 1 832 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 255**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Black` ×266280 · `White` ×58362 · `Blue` ×47981 · `Silver` ×33204 · `Grey` ×29885 · `Red` ×28370 · `Pink` ×22995 · `Green` ×19482 · `Gold` ×15037 · `Brown` ×13211

Liste complète : `listes/Electronics.txt`.

*F7 numeriques* — exemples :

- `2p`
- `65w`
- `1-pack`
- `1.5 Feet`
- `90 Degree`
- `1tb`
- `5m`
- `5500 Kelvin`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×178468 · `0-10` ×104376 · `25-50` ×94836 · `50-100` ×58587 · `100-250` ×48298 · `250+` ×41778

### `hasConnectivity` — 5 323 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 68%, F6 separateurs 114, F9 artefacts 16, F11 troncature 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `USB` ×96698 · `Bluetooth` ×43550 · `Wired` ×41031 · `Wireless` ×39422 · `HDMI` ×33640 · `Auxiliary` ×24937 · `Infrared` ×22057 · `Wi-Fi` ×18609 · `USB Type C` ×16227 · `Barrel Connector` ×14479

Liste complète : `listes/Electronics.txt`.

*F11 troncature* — exemples :

- `DC Plug and 10 More Sizes of Tips`

*F3 hapax* — exemples :

- `Displayport to HDMI Displayport`
- `Wi-Fi、HDMI、Ethernet`
- `Simplex Sc`
- `Rca Speaker Connector`
- `DP to VGA Adapter`
- `Dual Bluetooth 5.1`
- `Hdmi to Micro`
- `Bluetooth or Included USB Wireless Adapter`

*F6 separateurs* — exemples :

- `Connectors & Adapter ( 2 )`
- `Plug & Play USB 2.0`
- `HDMI to VGA Adapter with Audio & Power`
- `USB & RCA Output`
- `Smartphone & Tablet`
- `Ethernet & Wireless`
- `Wi-Fi Direct NFC & Bluetooth`
- `Networkable(Wired & Wireless)`

*F9 artefacts* — exemples :

- `🥇Home Mesh Wi-Fi`
- `👍Better Protection of Car Safety`
- `😍WIFI 2.4G`
- `🥇Highly Recommended`
- `👑Type C to Lightning(❌NO USB A PORT)`
- `🍀Higher Definition`
- `🏆 No.1 Home Video Light`
- `🏆 NO.1 Desk Ring Light`

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Women` ×59847 · `Men` ×58818 · `Unisex` ×49047 · `Adult` ×36088 · `Kids` ×35919 · `Girls` ×16323 · `Baby` ×9901 · `Boys` ×7595 · `Teen` ×5228 · `Pets` ×5104 · `Toddler` ×934 · `Seniors` ×653

### `hasMaterial` — 2 900 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 69%, F7 numeriques 718, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Metal` ×43259 · `Plastic` ×39082 · `Rubber` ×36933 · `Leather` ×30042 · `Polyester` ×23988 · `Glass` ×17407 · `Vinyl` ×12336 · `Nylon` ×9462 · `Microfiber` ×5644 · `Neoprene` ×4217

Liste complète : `listes/Electronics.txt`.

*F3 hapax* — exemples :

- `316`
- `Premium Durable Elastomer TPU`
- `2712`
- `1463`
- `Durable Soft Foam`
- `Soft Silicon`
- `Electric Part`
- `3077`

*F7 numeriques* — exemples :

- `2742`
- `316`
- `2712`
- `1463`
- `3077`
- `665`
- `3362`
- `2087`

*F9 artefacts* — exemples :

- `💜 High Clarity Hard PC Back`

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×175379 · `2-3 Pack` ×16926 · `Bulk (13+)` ×13885 · `4-6 Pack` ×5320 · `7-12 Pack` ×2852

### `hasFormFactor` — 149 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 2, F7 numeriques 12**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Case` ×108594 · `In Ear` ×33917 · `Compact` ×9905 · `Over Ear` ×9429 · `On Ear` ×7608 · `Bumper` ×5906 · `Sleeve` ×5465 · `Cover` ×4603 · `DSLR` ×2417 · `Portable` ×2015

Liste complète : `listes/Electronics.txt`.

*F6 separateurs* — exemples :

- `ATX12V / EPS12V`
- `Cover, Case`

*F7 numeriques* — exemples :

- `3.5-inch`
- `2.5 Inches`
- `2.5-inch`
- `2.5`
- `200-Pin`
- `204-Pin`
- `1.8-inch`
- `240-Pin`

### `hasStyle` — 877 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Round` ×31476 · `Modern` ×27432 · `Solid` ×12826 · `Birthday` ×10428 · `Wedding` ×8154 · `Rectangular` ×5810 · `Classic` ×4655 · `Baby Shower` ×3634 · `Christmas` ×2568 · `Cartoon` ×2261

Liste complète : `listes/Electronics.txt`.

### `hasCountryOfOrigin` — 66 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `China` ×118400 · `USA` ×13340 · `Taiwan` ×4110 · `Vietnam` ×1124 · `Japan` ×1071 · `Hong Kong` ×628 · `Thailand` ×611 · `Korea, Republic Of` ×606 · `Mexico` ×500 · `Germany` ×493

Liste complète : `listes/Electronics.txt`.

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasPlatform` — 176 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 12**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `PC` ×53435 · `Mac` ×14800 · `Android` ×9894 · `Windows` ×8495 · `Laptop` ×7035 · `Windows 10` ×5176 · `Linux` ×4166 · `Ios` ×3168 · `Windows 10 Home` ×2822 · `Tablet` ×2778

Liste complète : `listes/Electronics.txt`.

*F6 separateurs* — exemples :

- `Windows, Mac`
- `Windows 10 / 8 / 7`
- `Mac, PC`
- `PC, Mac`
- `PC, Mac, Linux`
- `Linux, Windows XP`
- `Windows, Mac, Linux`
- `Laptop, PC`

### `hasScreenSize` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `<10"` ×58102 · `10-15"` ×44917 · `16-24"` ×14263 · `25-40"` ×6019 · `41-55"` ×3488 · `56"+` ×2156

### `hasMountingType` — 340 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 8**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Wall Mount` ×39389 · `Tabletop` ×8765 · `Adhesive` ×7430 · `Freestanding` ×4510 · `Internal Hard Drive` ×3929 · `Table Mount` ×3269 · `Surface Mount` ×3045 · `External Hard Drive` ×2787 · `Dashboard Mount` ×2781 · `Found in Image` ×2523

Liste complète : `listes/Electronics.txt`.

*F6 separateurs* — exemples :

- `Surface Ceiling Wall, Wall Mount`
- `Seat Rail / Floor Bolt`
- `Belt Mount, Found in Image`
- `Bail, Flat or Flush`
- `Amps / Drill Base`
- `Flush, Bail with Swivel`
- `Tabletop, Wall, or Freestanding`
- `Self-adhesive, Screw In`

### `hasPowerSource` — 92 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 9, F7 numeriques 5**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Corded Electric` ×57027 · `Battery Powered` ×44773 · `Solar Powered` ×1191 · `Adapter` ×604 · `110v` ×472 · `USB` ×447 · `Handheld` ×308 · `Manual` ×269 · `Powersource` ×269 · `Air Powered` ×259

Liste complète : `listes/Electronics.txt`.

*F6 separateurs* — exemples :

- `19v, 90w Power Brick`
- `Dc12v 2a (100-240v, 50/60hz)`
- `Input: 100-240v Ac, 50/60hz`
- `Solar Charging, Charging, Hand Crank, Power Bank`
- `Battery-powered, Solar-powered`
- `Dc & Battery`
- `Dc Input: (100-240v Ac, 50/60hz , Output: 19v 3a 57w)`
- `Ac & Battery`

*F7 numeriques* — exemples :

- `10`
- `110v`
- `220v`
- `240v`
- `12v`

### `hasIncludedComponent` — 463 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Battery` ×9478 · `USB Cable` ×7617 · `Stand` ×4682 · `Mouse` ×4106 · `Keybord` ×3528 · `Tripod` ×3265 · `User Manual` ×3104 · `Remote` ×2541 · `Cord` ×1877 · `Microphone` ×1773

Liste complète : `listes/Electronics.txt`.

### `hasOperatingSystem` — 3 219 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 66%, F5 longues 559, F6 separateurs 1752, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Windows` ×58080 · `Android` ×12858 · `IOS` ×3967 · `Chrome OS` ×2651 · `Linux` ×1151 · `Mac OS` ×869 · `Mac` ×668 · `PC` ×445 · `Linux,Windows` ×396 · `Mac OS X` ×267

Liste complète : `listes/Electronics.txt`.

*F3 hapax* — exemples :

- `Mac OS 9, Mac OS X 10.2 Jaguar, Mac OS X 10.5 Leopard, Windows 2000, Mac OS X 10.1 Puma, Linux, Mac OS X 10.4 Tiger, Windows XP, Windows Vista, Mac OS X 10.0 Ch`
- `Compatibility-Windows, Windows Server, Linux, and Mac OS`
- `Microsoft Windows CE`
- `Mac OS 9, Linux, Windows 8, Windows 10`
- `Linux,Operating,Windows Vista`
- `Chrome OS, Windows, Android`
- `Chrome OS, MacOS, Linux Kernel 2.6`
- `Microsoft Windows XP Home Premium`

*F5 longues* — exemples :

- `CentOS 5.7/6.1 32/64-bit, Windows Server 2008 R2, Windows Server 2008 R2 Enterprise, Windows Server 2008 Enterprise 32/64-bit, Windows 7 32/64-bit, RedHat Enter`
- `Elementary OS, KDE Neon, AntiX Linux, Q4OS, Parrot OS,PureOS, Bodhi, Deepin, Linux Lite, SparkyLinux, Peppermint OS, Devuan, Linux Kernels Up to 6.2, Ubuntu, De`
- `Kids 10 Kindle Case with Stand Fire 5th Generation Case Childs Kindle Amazon Tablet Kids Case Amazon Fire 10 5th Generation Case Cheap Amazon Case for Fire Hd 1`
- `MacOS: MacOS 10.9 - MacOS Monterey 12.x, Windows: Windows 7 & Later, Windows Server 2008 & Later, Microsoft Hyper-V; Only Supports 64-bit Operating System., Mac`
- `MacOS 10.12 Sierra, Unix, Windows NT, Windows 98 SE, Windows 8.1, Mac OS X 10.5 Leopard, Windows 2000, Mac OS X 10.7 Lion, Mac OS X 10.11 El Capitan, Linux, Win`
- `USB 3.0 - XP, Vista, Windows 7 USB 2.0 - Windows 98SE, Me, 2000, XP, Vista, 7, Linux Kernel 2.6, Solaris 10 and Above, Mac OS X 10.4.x ESATA - DOS, Windows 95, `
- `MacOS 10.12 Sierra, Windows Server 2012, Windows 8.1, OS X 10.11 El Capitan, Windows Server 2008 R2, Windows Server 2012 R2, Windows Vista, OS X 10.10 Yosemite,`
- `MacOS 10.12 Sierra, Windows Server 2012, Windows 8.1, OS X 10.11 El Capitan, Windows Server 2008 R2, Windows Server 2012 R2, Windows Vista, OS X 10.10 Yosemite,`

*F6 separateurs* — exemples :

- `Linux, Windows Vista, Windows XP, Windows 8, Windows 7, Windows 10`
- `Microsoft Windows 10 64-bit / 8.1 32-bit / 8.1 64-bit / 8 32-bit / 8 64-bit / 7 32-bit / 7 64-bit / Vista 32-bit / Vista 64-bit / XP 32-bit / XP 64-bit`
- `Mac OS 9, Mac OS X 10.2 Jaguar, Mac OS X 10.5 Leopard, Windows 2000, Mac OS X 10.1 Puma, Linux, Mac OS X 10.4 Tiger, Windows XP, Windows Vista, Mac OS X 10.0 Ch`
- `Compatibility-Windows, Windows Server, Linux, and Mac OS`
- `Not Compatible with Mac OS 11.1 or Newer Version, Linux, TV, Support Mac OS 10.9~10.15, Support Windows 11,Windows10,Windows8.1,Windows8,Windows7,WindowsXP,Vist`
- `Chrome OS, Android`
- `Linux, Windows XP, Windows Vista, Windows 2000`
- `Mac OS 9, Linux, Windows 8, Windows 10`

*F9 artefacts* — exemples :

- `TV OS 😊, Fire OS`

### `hasMemoryType` — 68 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 9**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `DDR4 SDRAM` ×21440 · `DDR3 SDRAM` ×20044 · `DDR SDRAM` ×3853 · `DDR2 SDRAM` ×3759 · `SDRAM` ×3161 · `DDR3` ×2618 · `SODIMM` ×2366 · `DDR4` ×1464 · `DDR2` ×1262 · `DIMM` ×1231

Liste complète : `listes/Electronics.txt`.

*F6 separateurs* — exemples :

- `DDR3 1600;DDR3 1333; DDR3 1066`
- `DDR3 SDRAM, SDRAM`
- `DDR3 1333;DDR3 1066`
- `DDR2_SDRAM, SDRAM`
- `SIMM, DIMM, PC2-5300, SGRAM, SODIMM`
- `DDR2_SDRAM, DDR_SDRAM`
- `SDRAM, DDR4 SDRAM`
- `DDR3 SDRAM, DDR3L-1600 SDRAM`

### `hasProcessorBrand` — 80 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Intel` ×45302 · `AMD` ×11055 · `NVIDIA` ×2367 · `Allwinner` ×726 · `MediaTek` ×647 · `Apple` ×594 · `ARM` ×515 · `Qualcomm` ×475 · `Samsung` ×347 · `VIA` ×334

Liste complète : `listes/Electronics.txt`.

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×46690 · `School Age` ×12209 · `Teen` ×1599 · `Infant` ×655 · `Preschool` ×449 · `Toddler` ×391 · `Preteen` ×301 · `Newborn` ×88

### `hasResolution` — 980 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 44, F7 numeriques 753, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Full HD 1080p` ×13643 · `4K UHD` ×4560 · `HD 720p` ×3841 · `1024 x 600` ×1431 · `480 x 272` ×1045 · `1280 x 800` ×825 · `230,000` ×547 · `800 x 480` ×470 · `WXGA` ×400 · `1280 x 800 Pixels` ×337

Liste complète : `listes/Electronics.txt`.

*F6 separateurs* — exemples :

- `FHD, HD`
- `2736 x 1824, 267 PPI Pixels`
- `XGA, SXGA`
- `SVGA Wide, HD`
- `XGA, SVGA`
- `VGA, HD`
- `XGA Wide, HD`
- `3672, 4898`

*F7 numeriques* — exemples :

- `115,000`
- `2048 x 1536`
- `1 Pixels`
- `3000x2000 Pixels`
- `480 x 272`
- `240 x 240`
- `110,000`
- `1024 x 600`

*F9 artefacts* — exemples :

- `🟣HD 1280*800 Pixels`

### `hasFinish` — 122 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Matte` ×6172 · `Powder Coated` ×4223 · `Glossy` ×2419 · `Polished` ×1944 · `Hdmi` ×1930 · `Laminated` ×1565 · `Clear` ×1308 · `Oil Rubbed` ×1020 · `Black` ×1011 · `Painted` ×959

Liste complète : `listes/Electronics.txt`.

### `hasReusability` — 16 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×18811 · `Rechargeable` ×12080 · `Reusable` ×1448 · `Removable` ×6 · `Waterproof` ×2 · `Reutilizable` ×1 · `8aa Battery Box` ×1 · `True` ×1 · `Water Resistant` ×1 · `Rewriteable` ×1 · `Resealable` ×1 · `Solar Powered` ×1 · `Recycled` ×1 · `Low-vac` ×1 · `On Off` ×1 · `Usb Plug In` ×1

### `hasItemForm` — 361 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 58%, F6 separateurs 27**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Standard Packaging` ×17366 · `MP3 Audio` ×1362 · `WAV` ×1200 · `WMA` ×1069 · `DVD-ROM` ×610 · `Box` ×549 · `Frustration-Free Packaging` ×309 · `Sheet` ×208 · `Blu-ray` ×203 · `VHS` ×190

Liste complète : `listes/Electronics.txt`.

*F3 hapax* — exemples :

- `Address Book`
- `5 Pack`
- `Widescreen, Box Set`
- `Camcorder`
- `PAL, Import`
- `5pack`
- `Instant`
- `Polybage`

*F6 separateurs* — exemples :

- `Widescreen, Box Set`
- `PAL, Import`
- `Flash, Flash`
- `Color, NTSC`
- `Chunks, Gravy, Wet`
- `Closed-captioned, Color, NTSC`
- `Filer, Shaver`
- `Clay, Tablets, Pads`

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×19266

### `hasClosureType` — 38 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Zipper` ×8133 · `Buckle` ×1922 · `Pull On` ×776 · `Hook and Loop` ×739 · `Hook` ×719 · `Button` ×517 · `Snap` ×463 · `Magnetic` ×418 · `Toggle` ×258 · `Flap` ×209 · `Drawstring` ×207 · `Clip` ×205 · `Push Lock` ×74 · `Clasp` ×53 · `Flip Top` ×49 · `Ear Loop` ×21 · `Magnetic Closure` ×20 · `Magnetic Snap` ×18 · `Self-seal` ×15 · `Slide` ×14 · `Hasp` ×13 · `Elastic` ×12 · `Latch` ×11 · `Twist On` ×11 · `No Closure` ×10 · `Gummed` ×9 · `Open Top` ×9 · `Pawl` ×8 · `One-way` ×7 · `Bungee` ×7 · `Safety Latch with Fail Safe` ×6 · `Screw` ×5 · `Magnetic Front Closure` ×5 · `Magnetic Clasp on Front to Keep Front Cover Close` ×5 · `Retractable` ×5 · `Front Magnetic Closure` ×5 · `Slip-On` ×5 · `Buckle, Zipper` ×1

*F6 separateurs* — exemples :

- `Buckle, Zipper`

### `hasCareInstruction` — 49 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Iron` ×3434 · `Water` ×2280 · `Machine Wash` ×1620 · `Hand Wash Only` ×1141 · `Hang It` ×981 · `Iron,Not Dry Iron,Steam Iron` ×813 · `Steam Iron` ×762 · `Dry Cloth,Iron,Water` ×527 · `Iron,Not Dry Iron,Steam Iron,Water` ×522 · `Damp Cloth` ×330 · `Dry Cloth,Iron` ×313 · `Wipe with Dry Cloth` ×234 · `Not Washable` ×193 · `Hand Wash` ×188 · `Iron,Steam` ×187 · `Dry Clean Only` ×165 · `Not Dry Iron,Steam Iron,Iron` ×118 · `Damp Cloth,Iron,Not Dry Iron,Steam Iron` ×73 · `Wipe Clean` ×69 · `Water,Dry Cloth,Iron` ×67 · `Dry Cloth,Iron,Steam Iron` ×62 · `Wipe with Damp Cloth` ×52 · `Dishwasher Safe` ×42 · `Hang to Dry` ×36 · `Not Waterproof` ×32 · `Damp` ×30 · `Water,Not Dry Iron,Steam Iron,Iron` ×28 · `Do Not Machine Wash` ×26 · `Dry Iron` ×23 · `Spot Clean` ×20 · `DO NOT TOUCH WATER` ×18 · `Not Dry Iron,Steam Iron` ×16 · `Wet Wipe Clean` ×15 · `Hang It,Iron,Not Dry Iron,Steam Iron` ×15 · `Iron,Not Dry Iron` ×15 · `No Washing` ×14 · `Iron,Not Dry Iron,Steam,Steam Iron` ×14 · `Damp Cloth,Soap,Water` ×14 · `Damp,Soap,Water` ×13 · `Soap,Water` ×12 · `Not Dry Iron,Steam Iron,Water` ×12 · `Please Use According to the Instructions` ×12 · `Iron,Steam,Steam Iron` ×11 · `Hang` ×11 · `Damp,Soap,Steam Iron,Water` ×10 · `Hang Indoors` ×10 · `No Wash` ×10 · `Damp Cloth,Soap,Steam Iron,Water` ×10 · `Water, Steam Iron` ×2

*F6 separateurs* — exemples :

- `Water, Steam Iron`

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×8217

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC01-Ultra Light` ×5397 · `LC02-Very Light` ×1238 · `LC03-Light` ×751 · `LC04-Light Medium` ×258 · `LC05-Medium` ×106 · `LC12-Industrial` ×57 · `LC06-Medium Plus` ×49 · `LC07-Medium Heavy` ×47 · `LC10-Very Heavy` ×37 · `LC09-Heavy Plus` ×32 · `LC08-Heavy` ×30 · `LC11-Ultra Heavy` ×15

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×6072

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP10-Massive` ×4108 · `CAP01-Tiny` ×537 · `CAP09-Extra Large` ×460 · `CAP03-Small` ×204 · `CAP08-Very Large` ×135 · `CAP02-Very Small` ×130 · `CAP05-Medium` ×94 · `CAP07-Large` ×82 · `CAP04-Medium Small` ×40 · `CAP06-Medium Large` ×29

### `hasBladeLengthCategory` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL02-Very Short` ×29 · `BL04-Medium Short` ×24 · `BL08-Extra Long` ×23 · `BL01-Micro` ×18 · `BL06-Long` ×13 · `BL03-Short` ×11 · `BL05-Medium` ×11 · `BL07-Very Long` ×6

