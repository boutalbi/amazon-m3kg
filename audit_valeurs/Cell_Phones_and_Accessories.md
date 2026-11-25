# Cell Phones and Accessories — vocabulaire des relations

32 relations, 12549366 triplets, 102811 valeurs distinctes au total. **16 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 3 621 769 | 171 | 836 | 13% | 0.00 | F1 ouverte |
| `hasBrand` | 1 181 472 | 33 095 | 37599 | 0% | 0.03 | F1 ouverte |
| `hasMainCategory` | 1 173 632 | 39 | 39 | 8% | 0.00 | F6 separateurs 13 |
| `hasSpecialFeature` | 1 133 892 | 5 674 | 3010 | 5% | 0.01 | F1 ouverte, F6 separateurs 130, F9 artefacts 24, F11 troncature 1 |
| `hasCompatibility` | 1 066 334 | 54 880 | 45559 | 54% | 0.05 | F1 ouverte, F3 hapax 54%, F9 artefacts 64 |
| `hasWeightCategory` | 1 062 318 | 15 | 39 | 0% | 0.00 | — |
| `hasMaterial` | 907 415 | 1 654 | 5369 | 54% | 0.00 | F1 ouverte, F3 hapax 54%, F9 artefacts 6 |
| `hasColor` | 731 606 | 3 533 | 1247 | 0% | 0.00 | F1 ouverte |
| `hasVolumeCategory` | 546 377 | 15 | 27 | 0% | 0.00 | — |
| `hasTargetAudience` | 257 259 | 12 | 18 | 0% | 0.00 | — |
| `hasPriceRange` | 250 233 | 6 | 6 | 0% | 0.00 | — |
| `hasStyle` | 172 290 | 372 | 905 | 0% | 0.00 | F1 ouverte |
| `hasPackSize` | 84 419 | 5 | 5 | 0% | 0.00 | — |
| `hasConnectivity` | 70 482 | 762 | 1077 | 64% | 0.01 | F1 ouverte, F3 hapax 64%, F6 separateurs 15, F9 artefacts 13 |
| `hasMountingType` | 68 580 | 163 | 162 | 4% | 0.00 | F1 ouverte, F6 separateurs 10, F9 artefacts 2 |
| `hasCountryOfOrigin` | 65 083 | 29 | 65 | 0% | 0.00 | F6 separateurs 1 |
| `hasAvailabilityStatus` | 33 848 | 1 | 4 | 0% | 0.00 | — |
| `hasFinish` | 30 824 | 61 | 140 | 0% | 0.00 | F1 ouverte, F6 separateurs 1 |
| `hasIncludedComponent` | 24 667 | 81 | 140 | 0% | 0.00 | F1 ouverte |
| `hasOperatingSystem` | 22 784 | 681 | 876 | 65% | 0.03 | F1 ouverte, F3 hapax 65%, F5 longues 40, F6 separateurs 158 |
| `hasItemForm` | 20 894 | 150 | 337 | 48% | 0.01 | F1 ouverte, F6 separateurs 12 |
| `hasAgeRange` | 6 528 | 8 | 4 | 0% | 0.00 | — |
| `hasPowerSource` | 4 324 | 11 | 18 | 9% | 0.00 | — |
| `hasSize` | 4 182 | 1 332 | 2485 | 73% | 0.32 | F1 ouverte, F3 hapax 73%, F6 separateurs 35 |
| `hasReusability` | 2 003 | 6 | 7 | 17% | 0.00 | — |
| `hasBatteryInclusion` | 1 668 | 1 | 2 | 0% | 0.00 | — |
| `hasBatteryRequirement` | 1 389 | 1 | 2 | 0% | 0.00 | — |
| `hasLoadCategory` | 1 218 | 12 | 7 | 8% | 0.01 | — |
| `hasClosureType` | 984 | 17 | 15 | 0% | 0.02 | — |
| `hasCareInstruction` | 557 | 9 | 5 | 0% | 0.02 | — |
| `hasCapacityCategory` | 323 | 10 | 2 | 0% | 0.03 | — |
| `hasBladeLengthCategory` | 12 | 5 | 3 | 20% | 0.42 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasConnectivity` ↔ `hasIncludedComponent` | 11 | `Adapter`, `Cable`, `Car Charger`, `Charging Cable`, `Phone`, `Power Cord` |
| `hasFinish` ↔ `hasStyle` | 10 | `Antique`, `Black`, `Blue`, `Clear`, `Glossy`, `Magnetic` |
| `hasConnectivity` ↔ `hasMountingType` | 9 | `Car Charger`, `Magnet`, `Magnetic`, `Phones`, `Plug`, `Plug In` |
| `hasConnectivity` ↔ `hasOperatingSystem` | 7 | `Apple`, `Hotspot`, `IOS`, `IPhone`, `Magsafe Car Charger`, `Not` |
| `hasConnectivity` ↔ `hasStyle` | 7 | `Apple`, `Cable`, `Custom`, `IPhone`, `Magnetic`, `Phone` |
| `hasOperatingSystem` ↔ `hasStyle` | 5 | `Apple`, `IPhone`, `IPhone 8`, `Sparkle`, `Universal` |
| `hasIncludedComponent` ↔ `hasOperatingSystem` | 4 | `Case`, `Cell Phone Case`, `Phone Case`, `Screen Protector` |
| `hasIncludedComponent` ↔ `hasStyle` | 4 | `Battery`, `Cable`, `Holster`, `Phone` |
| `hasItemForm` ↔ `hasStyle` | 4 | `Leaves`, `Pouch`, `Solid`, `Strip` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasClosureType` ↔ `hasMountingType` | 3 | `Clip`, `Hook`, `Magnetic` |
| `hasItemForm` ↔ `hasMountingType` | 3 | `Clip`, `Stick`, `Tripod` |
| `hasMountingType` ↔ `hasStyle` | 3 | `Car`, `Magnetic`, `Portable` |
| `hasCategory` ↔ `hasConnectivity` | 2 | `Cables`, `Verizon Wireless` |
| `hasCategory` ↔ `hasIncludedComponent` | 2 | `Cases`, `Sleeves` |
| `hasConnectivity` ↔ `hasPowerSource` | 2 | `Corded Electric`, `USB` |
| `hasFinish` ↔ `hasMountingType` | 2 | `Adhesive`, `Magnetic` |
| `hasIncludedComponent` ↔ `hasMountingType` | 2 | `Car Charger`, `Stand` |
| `hasIncludedComponent` ↔ `hasPowerSource` | 2 | `Manual`, `USB` |
| `hasItemForm` ↔ `hasOperatingSystem` | 2 | `Pen`, `Screen Protector` |
| `hasMainCategory` ↔ `hasStyle` | 2 | `Baby`, `Video Games` |
| `hasCategory` ↔ `hasMountingType` | 1 | `Wall Chargers` |
| `hasCategory` ↔ `hasOperatingSystem` | 1 | `BlackBerry` |
| `hasClosureType` ↔ `hasConnectivity` | 1 | `Magnetic` |
| `hasClosureType` ↔ `hasFinish` | 1 | `Magnetic` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasIncludedComponent` ↔ `hasSpecialFeature` | 32 | **17 370** | 20 858 | 150 368 | `Kickstand` 13093/91746 · `Card Holder` 3688/1908 · `Belt Clip` 1164/791 · `Screen Protector` 639/22688 |
| `hasCompatibility` ↔ `hasSpecialFeature` | 372 | **9 897** | 433 196 | 120 483 | `Smartphone` 11117/2156 · `Camera` 1492/2063 · `Phone` 486/2305 · `Universal` 450/1772 |
| `hasConnectivity` ↔ `hasSpecialFeature` | 52 | **6 955** | 47 767 | 102 993 | `Wireless` 6326/11536 · `MagSafe` 735/106 · `Bluetooth` 5837/72 · `Wireless Charging` 66/2828 |
| `hasColor` ↔ `hasStyle` | 148 | **6 287** | 572 237 | 114 019 | `Flower` 497/713 · `Leopard` 614/472 · `Marble` 433/3071 · `Flowers` 328/337 |
| `hasColor` ↔ `hasCompatibility` | 262 | **5 421** | 494 464 | 152 101 | `6s` 451/2002 · `6s Plus` 188/1201 · `8 Plus` 151/797 · `Galaxy` 146/393 |
| `hasColor` ↔ `hasSpecialFeature` | 226 | **4 558** | 619 275 | 249 237 | `Clear` 36268/491 · `Crystal Clear` 1329/396 · `Privacy` 304/715 · `Screen Protector` 282/22688 |
| `hasBrand` ↔ `hasCompatibility` | 119 | **3 843** | 24 733 | 32 219 | `Apple` 1317/465 · `LG` 2253/433 · `T-Mobile` 273/324 · `HTC` 1147/228 |
| `hasMaterial` ↔ `hasSpecialFeature` | 133 | **2 304** | 739 664 | 378 093 | `TPU` 88016/356 · `Plastic` 227300/272 · `Leather` 109236/222 · `Rubber` 164940/182 |
| `hasSpecialFeature` ↔ `hasStyle` | 107 | **2 283** | 137 424 | 104 407 | `Glitter` 445/253 · `Phone` 2305/212 · `Square` 124/570 · `Clear` 491/116 |
| `hasColor` ↔ `hasMaterial` | 66 | **1 884** | 450 339 | 238 376 | `Marble` 433/452 · `Silver` 18114/312 · `Carbon Fiber` 264/5128 · `Wood` 159/5391 |
| `hasBrand` ↔ `hasCategory` | 9 | **1 724** | 4 425 | 1 031 871 | `BlackBerry` 2024/758 · `Nokia` 1420/628 · `Cases` 159/580708 · `Plantronics` 230/103 |
| `hasMountingType` ↔ `hasSpecialFeature` | 28 | **1 702** | 29 563 | 87 303 | `Swappable Top` 13670/727 · `Foldable` 342/4731 · `Portable` 179/5087 · `Magnetic` 90/61576 |
| `hasBrand` ↔ `hasColor` | 109 | **1 622** | 6 126 | 97 093 | `Green` 173/31509 · `Cat` 137/146 · `Galaxy` 112/146 · `Neutral` 57/81 |
| `hasBrand` ↔ `hasSpecialFeature` | 91 | **1 587** | 13 549 | 55 568 | `Wireless` 347/11536 · `Pretty` 95/95 · `Universal` 77/1772 · `Cell Phone` 117/75 |
| `hasCompatibility` ↔ `hasMaterial` | 44 | **1 279** | 87 517 | 318 439 | `PC` 1100/2462 · `TPU` 24/88016 · `Camera` 1492/17 · `Plastic` 12/227300 |
| `hasFinish` ↔ `hasSpecialFeature` | 29 | **1 149** | 16 167 | 141 773 | `Scratch Resistant` 407/65944 · `Smooth` 398/118 · `Transparent` 108/409 · `Clear` 78/491 |
| `hasBrand` ↔ `hasStyle` | 41 | **1 089** | 3 683 | 7 460 | `Star` 216/172 · `Retro` 120/249 · `Disney` 707/119 · `Circle` 280/115 |

## Le vocabulaire, relation par relation

### `hasCategory` — 171 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Cases` ×580708 · `Holsters` ×580708 · `Sleeves` ×580708 · `Basic Cases` ×449603 · `Accessories` ×395829 · `Maintenance` ×118008 · `Upkeep` ×118008 · `Repairs` ×118008 · `Screen Protectors` ×87900 · `Flip Cases` ×74025

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

### `hasBrand` — 33 095 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `MYBAT` ×8147 · `CoverON` ×5953 · `SAMSUNG` ×5929 · `Asuwish` ×5570 · `OtterBox` ×5250 · `PopSockets` ×5031 · `BENTOBEN` ×4499 · `Zizo` ×3867 · `Eagle Cell` ×3849 · `Skinomi` ×3821

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

### `hasMainCategory` — 39 valeurs distinctes

**Drapeaux : F6 separateurs 13**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Cell Phones & Accessories` ×1045522 · `All Electronics` ×47804 · `AMAZON FASHION` ×29295 · `Computers` ×8215 · `Camera & Photo` ×5666 · `Sports & Outdoors` ×5642 · `Industrial & Scientific` ×5365 · `Amazon Home` ×5149 · `Books` ×3281 · `Home Audio & Theater` ×2993 · `Portable Audio & Accessories` ×2845 · `Office Products` ×1866 · `Tools & Home Improvement` ×1572 · `Musical Instruments` ×1458 · `Automotive` ×1438 · `All Beauty` ×1096 · `Health & Personal Care` ×803 · `Toys & Games` ×672 · `Arts, Crafts & Sewing` ×592 · `Car Electronics` ×538 · `Video Games` ×459 · `Amazon Devices` ×322 · `Baby` ×257 · `Pet Supplies` ×167 · `GPS & Navigation` ×166 · `Grocery` ×148 · `Fire Phone` ×144 · `Appliances` ×39 · `Handmade` ×28 · `Apple Products` ×27 · `Movies & TV` ×20 · `Digital Music` ×19 · `Software` ×10 · `Amazon Fire TV` ×6 · `Buy a Kindle` ×3 · `Collectible Coins` ×2 · `Entertainment` ×1 · `Collectibles & Fine Art` ×1 · `Sports Collectibles` ×1

*F6 separateurs* — exemples :

- `Cell Phones & Accessories`
- `Sports & Outdoors`
- `Industrial & Scientific`
- `Camera & Photo`
- `Portable Audio & Accessories`
- `Home Audio & Theater`
- `Tools & Home Improvement`
- `Health & Personal Care`

### `hasSpecialFeature` — 5 674 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 130, F9 artefacts 24, F11 troncature 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Shock-Absorbent` ×150391 · `Kickstand` ×91746 · `Lightweight` ×67569 · `Scratch Resistant` ×65944 · `Magnetic` ×61576 · `Card Slot` ×46840 · `Durable` ×37122 · `Waterproof` ×36777 · `Slim Fit` ×33142 · `Anti-shock` ×32398

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

*F11 troncature* — exemples :

- `Key ...`

*F6 separateurs* — exemples :

- `Detachable Case & Wallet 2-in-1`
- `Glossy & Fingerprint-resistant Surface`
- `Slim Fit & Lightweight`
- `Built-in Kickstand & Wireless Charging`
- `TOUGHNESS & DURABILITY`
- `128GB & 256GB`
- `Skin-friendly & Lightweight`
- `For Women & Men`

*F9 artefacts* — exemples :

- `✔️ Soft Non-Slip Bumper & Excellent Grip`
- `🌟 Zipper Design`
- `🌟 Shockproof+Handicraft`
- `✔️ Smooth Touch & Never Yellow`
- `💯Military Shockproof Protection`
- `💯 3-in-1 Protection`
- `✔️Matte Finish Coating`
- `🌟 Wallet Function+Card Slots`

### `hasCompatibility` — 54 880 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 54%, F9 artefacts 64**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Cellphone` ×67236 · `Smartphones` ×22014 · `IPhone 6` ×20900 · `IPhone 7` ×16907 · `IPhone 7 Plus` ×16759 · `IPhone 6S` ×14228 · `IPhone 11` ×14005 · `IPhone 6 Plus` ×13234 · `IPhone XR` ×12980 · `IPhone X` ×12901

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

*F3 hapax* — exemples :

- `IPhone 13 Pro Max Case Men`
- `Duraforce Pro 1`
- `Galaxy Note 8 Cover`
- `Samsung Note 8 Phone Case`
- `N8 Edge`
- `Google Pixel XL 5.5" (1st Gen 2016)`
- `Iphone 4 & 5`
- `Samsung Galaxy 3 & 4`

*F9 artefacts* — exemples :

- `✔️Only for IPhone 13 Pro Max 6.7 Inch`
- `✔️Only for IPhone 14 Pro Max 6.7 Inch`
- `✔️Only for IPhone 14 Pro 6.1 Inch`
- `✔️Only for IPhone 14 Plus 6.7 Inch`
- `👍 for Motorola Moto G Play 2023 Case`
- `✔️For Samsung Galaxy S23 Ultra 6.8 Inch`
- `✔️ONLY for Samsung Galaxy S22 Ultra`
- `Purple 14 Pro Max🎵`

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W04-Very Light` ×297481 · `W03-Ultra Light` ×244757 · `W02-Feather` ×201613 · `W05-Light` ×142118 · `W01-Micro` ×104683 · `W06-Light Plus` ×41407 · `W07-Light Medium` ×14913 · `W08-Medium` ×6082 · `W09-Medium Plus` ×2863 · `W10-Medium Heavy` ×2472 · `W11-Heavy` ×1896 · `W12-Heavy Plus` ×891 · `W13-Very Heavy` ×552 · `W15-Extreme` ×333 · `W14-Ultra Heavy` ×257

### `hasMaterial` — 1 654 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 54%, F9 artefacts 6**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Plastic` ×227300 · `Rubber` ×164940 · `Polyester` ×146962 · `Leather` ×109236 · `TPU` ×88016 · `Glass` ×79182 · `Metal` ×32471 · `Gel` ×11681 · `Wood` ×5391 · `Carbon Fiber` ×5128

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

*F3 hapax* — exemples :

- `Vegan`
- `Full Body Protective Hard PC`
- `Soft Flexible TPU Edge`
- `PC Hard Back`
- `Stretchy Wallet`
- `Recycled Synthetic Material`
- `Carplay`
- `Screen Proctor`

*F9 artefacts* — exemples :

- `♻️ HD PET Logo Display`
- `♻️ Hard PC Frame`
- `♻️ Soft TPE Volume Buttons`
- `💝3*Screen Protector`
- `💝Anti-Yellowing`
- `❤️Ring Holder's Best Choice`

### `hasColor` — 3 533 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Black` ×231111 · `Blue` ×72621 · `Pink` ×53102 · `White` ×43936 · `Red` ×41359 · `Clear` ×36268 · `Gold` ×36002 · `Purple` ×35321 · `Green` ×31509 · `Grey` ×21556

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S05-Small` ×190748 · `S06-Small Plus` ×88888 · `S04-Very Small` ×82439 · `S08-Medium` ×55539 · `S07-Small Medium` ×41398 · `S01-Micro` ×32881 · `S03-Mini` ×23752 · `S02-Tiny` ×21908 · `S09-Medium Plus` ×4008 · `S10-Medium Large` ×1729 · `S11-Large` ×1207 · `S15-Massive` ×551 · `S12-Large Plus` ×499 · `S13-Very Large` ×474 · `S14-Extra Large` ×356

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Women` ×102346 · `Girls` ×62508 · `Men` ×42112 · `Unisex` ×16381 · `Adult` ×10862 · `Boys` ×6077 · `Kids` ×5767 · `Pets` ×4377 · `Baby` ×3855 · `Teen` ×2480 · `Seniors` ×407 · `Toddler` ×87

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×146536 · `0-10` ×77440 · `25-50` ×18990 · `50-100` ×3920 · `100-250` ×2093 · `250+` ×1254

### `hasStyle` — 372 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Solid` ×60077 · `No Theme` ×37746 · `Floral` ×15308 · `Cartoon` ×6240 · `Round` ×4444 · `Animal Print` ×3101 · `Animal` ×3085 · `Marble` ×3071 · `Striped` ×2084 · `Geometric` ×1884

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×39242 · `2-3 Pack` ×38413 · `4-6 Pack` ×5334 · `7-12 Pack` ×873 · `Bulk (13+)` ×557

### `hasConnectivity` — 762 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 64%, F6 separateurs 15, F9 artefacts 13**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `USB` ×23530 · `Wi-Fi` ×9140 · `USB Type C` ×7773 · `Wireless` ×6326 · `Bluetooth` ×5837 · `Micro USB` ×5383 · `Lightning` ×2062 · `USB 2.0` ×1882 · `USB Type A` ×1158 · `MagSafe` ×735

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

*F3 hapax* — exemples :

- `SMAM-NM Cable`
- `Micro USB Male to USB 2.0 Female`
- `USB Type C Micro USB`
- `✅Lightning ✅USB Type C`
- `💪Military Grade Metal💪`
- `3 in 1 Qi-Certified 15W Fast Charging Station`
- `Usb Type a to Micro Usb`
- `USB Type C Male to USB A Female`

*F6 separateurs* — exemples :

- `PD & QC 3.0`
- `Magnetic Wireless & Type-C`
- `N | 2.4GHz + 5GHz | Wi-Fi Hotspot`
- `USB Type C & USB Type A`
- `Powerline & Data Sync Line`
- `USB Type C Female & USB Male`
- `Wireless & USB`
- `Type C & USB A (30W QC&30W PD)`

*F9 artefacts* — exemples :

- `📱MAG SAFE📱⭐HIGHLY RATED⭐`
- `💪Military Grade Metal💪`
- `✔️【Magnetic Wireless Charging】✔️【Magsafe】`
- `USB 🥇Prime Early Access`
- `🏆best Seller Charger`
- `🏆No.1 Super Fast Charge🏆`
- `🏆 No.1 Zoom Light`
- `🏆 NO.1 Overhead Camera Mount`

### `hasMountingType` — 163 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 10, F9 artefacts 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Swappable Top` ×13670 · `Adhesive` ×9746 · `Wall Mount` ×8136 · `Tabletop Mount` ×6218 · `Vent` ×5246 · `Dashboard` ×4774 · `Adhesive Mount` ×4765 · `Tabletop` ×2706 · `Windshield` ×1871 · `Phone Mount` ×1831

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

*F6 separateurs* — exemples :

- `Dashboard, Windshield`
- `Dashboard, Windshield, Vent`
- `Dashboard Mount, Found in Image`
- `Dashboard/windshield/window, Smooth Surface`
- `Dashboard, Vent, Windshield`
- `Dashboard & Desk`
- `Dashboard, Windshield, Desk`
- `Dashboard, Vent`

*F9 artefacts* — exemples :

- `✔️dash✔️vent✔️windshield`
- `🌹✔air Vent 🌹✔ Dashboard`

### `hasCountryOfOrigin` — 29 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `China` ×56732 · `USA` ×5185 · `Korea, Republic Of` ×1509 · `Taiwan` ×338 · `Hong Kong` ×258 · `India` ×187 · `Vietnam` ×121 · `Germany` ×121 · `Turkey` ×92 · `United Kingdom` ×86 · `Australia` ×73 · `Lithuania` ×71 · `Poland` ×60 · `Canada` ×50 · `Ukraine` ×44 · `Japan` ×32 · `Thailand` ×22 · `Switzerland` ×13 · `Italy` ×12 · `Malaysia` ×12 · `France` ×12 · `Netherlands` ×9 · `Mexico` ×9 · `Chile` ×7 · `Andorra` ×6 · `Netherlands Antilles` ×6 · `Spain` ×6 · `Angola` ×5 · `Guatemala` ×5

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×33848

### `hasFinish` — 61 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Matte` ×8757 · `Glossy` ×5810 · `Oil Rubbed` ×5417 · `9h Surface Hardness` ×4645 · `Polished` ×2220 · `Tempered` ×1556 · `Scratch Resistant` ×407 · `Smooth` ×398 · `Brushed` ×173 · `Powder Coated` ×134

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

*F6 separateurs* — exemples :

- `Plastic & Aluminum Alloy`

### `hasIncludedComponent` — 81 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Kickstand` ×13093 · `Card Holder` ×3688 · `Belt Clip` ×1164 · `Screen Protector` ×639 · `Cable` ×468 · `Instruction Manual` ×279 · `USB Cable` ×277 · `User Manual` ×265 · `Headband` ×260 · `Charging Station` ×246

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

### `hasOperatingSystem` — 681 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 65%, F5 longues 40, F6 separateurs 158**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Android` ×13561 · `IOS` ×5286 · `Google_android` ×840 · `Windows` ×484 · `BlackBerry` ×359 · `Rim_blackberry` ×226 · `Microsoft Windows` ×81 · `Apple` ×75 · `Nokia_symbian` ×74 · `Proprietary` ×66

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

*F3 hapax* — exemples :

- `Phone Cases Galaxy S21 Ultra`
- `Symbian OS V9.2, UIQ 3.1`
- `Samsung Galaxy S22`
- `S22 Ultra Phone Case`
- `Mac OS 9.X, Windows 10`
- `Apple IPhone 11 Screen Protector`
- `Phone Cases Galaxy A11`
- `Phone Cases Samsung Galaxy S22 Ultra`

*F5 longues* — exemples :

- `Samsung Galaxy S23/S23+/S23 Ultra/S22/S22+/S22 Ultra/S21/S21+/S21 Ultra/S20/S20+/S20 Ultra/S10+/S10/S10e/S9+/S9/S8+/S8/S7 Edge/Note 20/Note 10/Note 9/Note 8, Go`
- `Samsung: S7, S7 Edge, S6, S6 Edge, S5, S5 Mini, S5 Plus, S4, S4 Mini, A3, A5, Note 3, Note 4, J5, *Nexus: 5, 5X, 6 *HTC: One M8 and M9 *LG: G4 *Sony: Xperia Z3,`
- `LG Stylo 4 Case, LG Stylo 4 Plus Case, LG Stylus Case, LG Stylus 4 Case, LG Q Stylus 2018 Case, 3D Cartoon Silicone Cover, Cute Animal Rainbow Unicorn Soft Rubb`
- `Case for Samsung Galaxy S9 Plus, Cute Silicone Love 3D Cartoon Cool Kawaii Animal Cover, Soft Rubble Skin for Samsung Galaxy S9 Plus, Funny Unique Character Cas`
- `2G GSM:850/900/1800/1900;3G WCDMA:B2(1900)/ B4(1700)/ B5(850);FDD-LTEB2(1900)/ B4(1700)/ B5(850)/ B7(2600)/ B17(700) Compatible with ATT, T-Mobile, Cricket, Met`
- `IPhone XS MAX Cases Cover Housing Animal Soft Rubber Shockproof Protector Kawaii Unique Kids Girls Gifts Cases for Kids Child Girl Girls Daughter Wife Granddaug`
- `LG Aristo, LG Tribute Dynasty,LG Tribute Empire,LG Fortune 2,LG K8 2018, LG K8 Plus+,LG Rebel 3 LTE,LG Aristo 2 Plus,LG Phoenix 4,LG K8 2017,LG K4 2017, LG Rebe`
- `Google Pixel 5/ 4a 5G/ 4a/ 4 XL/ 4/ 3a XL/ 3a/ 3 XL/ 3/ 2/ 2 XL/ XL/ Nexus 6P/ 6/ 7/ 5X,, Samsung Galaxy S21/ S21+/S20/ S20+/ S20 Ultra/ S10+/ S10/ S10e/ S9+/ S`

*F6 separateurs* — exemples :

- `Symbian OS V9.2, UIQ 3.1`
- `Apple, Android`
- `MIUI 13 for POCO, Based on Android 11`
- `Mac OS 9.X, Windows 10`
- `MIUI 13, Based on Android 11`
- `Microsoft Windows Phone 8, Upgradeable to V8.1`
- `6.4 Inch, 2019`
- `Manual, Iphone, Sumsang`

### `hasItemForm` — 150 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 12**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Standard Packaging` ×20265 · `Frustration-Free Packaging` ×65 · `Liquid` ×59 · `Cream` ×41 · `Gel` ×29 · `Strip` ×26 · `Sheet` ×21 · `Powder` ×18 · `Bar` ×17 · `Spray` ×17

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

*F6 separateurs* — exemples :

- `Filer, Shaver`
- `NTSC, Widescreen`
- `Liquid, Softgel`
- `WMA, WAV`
- `Ball, Bar`
- `Dolby, NTSC, Widescreen`
- `Fl / Oz`
- `Liquids, Syrup`

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×4877 · `School Age` ×1262 · `Teen` ×84 · `Infant` ×82 · `Preschool` ×80 · `Preteen` ×79 · `Toddler` ×51 · `Newborn` ×13

### `hasPowerSource` — 11 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Corded Electric` ×2671 · `Battery Powered` ×1244 · `Solar Powered` ×280 · `Alkaline` ×39 · `Lithium` ×34 · `Lithium-ion` ×24 · `Manual` ×12 · `Plug-in Electric` ×8 · `USB` ×6 · `Battery Powered,corded Electric,usb Cable` ×5 · `AC/DC` ×1

### `hasSize` — 1 332 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 73%, F6 separateurs 35**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `One Size` ×436 · `S` ×272 · `3.8 cm` ×221 · `4.2 cm` ×204 · `L` ×161 · `M` ×74 · `iphone xr` ×32 · `galaxy s10 plus` ×27 · `iphone xs max` ×27 · `1 count (pack of 1)` ×26

Liste complète : `listes/Cell_Phones_and_Accessories.txt`.

*F3 hapax* — exemples :

- `medium, x-large`
- `3.5 x 3.5 x 0.1 cm`
- `i5/ i5s`
- `small: 5.8”-8.2”`
- `5 x 1 cm`
- `64 gb`
- `for iphone 13pro max`
- `stylo 3`

*F6 separateurs* — exemples :

- `iphone 4 / 4s`
- `medium, x-large`
- `iphone 6 / 6s`
- `small, large, xlarge`
- `iphone 6 plus / 6s plus`
- `moto g7 power / g7 supra`
- `square & round`
- `iphone 5 / se`

### `hasReusability` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Rechargeable` ×1172 · `Single Use` ×772 · `Reusable` ×54 · `Replacement Part` ×2 · `Repairable` ×2 · `True` ×1

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×1668

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×1389

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC01-Ultra Light` ×1145 · `LC03-Light` ×17 · `LC02-Very Light` ×12 · `LC10-Very Heavy` ×9 · `LC09-Heavy Plus` ×8 · `LC08-Heavy` ×7 · `LC05-Medium` ×6 · `LC12-Industrial` ×5 · `LC04-Light Medium` ×4 · `LC07-Medium Heavy` ×2 · `LC11-Ultra Heavy` ×2 · `LC06-Medium Plus` ×1

### `hasClosureType` — 17 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Zipper` ×348 · `Hook and Loop` ×233 · `Pull On` ×91 · `Snap` ×76 · `Buckle` ×66 · `Magnetic` ×43 · `Button` ×35 · `Clip` ×15 · `Twist` ×12 · `Drawstring` ×11 · `Retractable` ×9 · `Flap` ×9 · `Elastic` ×9 · `Hook` ×8 · `Ear Loop` ×8 · `Envelope` ×6 · `Toggle` ×5

### `hasCareInstruction` — 9 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash Only` ×210 · `Machine Wash` ×167 · `Hand Wash` ×57 · `Wipe with Dry Cloth` ×41 · `Dry Cloth Clean` ×21 · `Dishwasher Safe` ×18 · `Wet Wipe Clean` ×18 · `Wipe Clean` ×15 · `Spot Clean` ×10

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP03-Small` ×82 · `CAP01-Tiny` ×79 · `CAP02-Very Small` ×36 · `CAP10-Massive` ×33 · `CAP05-Medium` ×25 · `CAP09-Extra Large` ×19 · `CAP04-Medium Small` ×18 · `CAP08-Very Large` ×14 · `CAP07-Large` ×9 · `CAP06-Medium Large` ×8

### `hasBladeLengthCategory` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL03-Short` ×3 · `BL04-Medium Short` ×3 · `BL06-Long` ×3 · `BL07-Very Long` ×2 · `BL02-Very Short` ×1

