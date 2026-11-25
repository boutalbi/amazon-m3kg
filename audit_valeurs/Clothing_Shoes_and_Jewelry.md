# Clothing Shoes and Jewelry — vocabulaire des relations

32 relations, 68367648 triplets, 127573 valeurs distinctes au total. **17 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 24 020 661 | 3 308 | 2079 | 34% | 0.00 | F1 ouverte |
| `hasTargetAudience` | 8 319 992 | 12 | 101 | 0% | 0.00 | — |
| `hasBrand` | 6 974 003 | 117 180 | 80407 | 0% | 0.02 | F1 ouverte, F6 separateurs 1381, F9 artefacts 10 |
| `hasProductType` | 6 395 544 | 56 | 162 | 0% | 0.00 | — |
| `hasMainCategory` | 6 278 021 | 39 | 92 | 8% | 0.00 | F6 separateurs 12 |
| `hasProductSubtype` | 3 859 071 | 131 | 385 | 0% | 0.00 | F1 ouverte |
| `hasColor` | 3 279 157 | 49 | 2818 | 0% | 0.00 | F12 effondrement /58 |
| `hasMaterial` | 2 677 598 | 63 | 9223 | 0% | 0.00 | F1 ouverte, F12 effondrement /146 |
| `hasSize` | 2 008 423 | 1 145 | 54461 | 25% | 0.00 | F1 ouverte, F12 effondrement /48 |
| `hasVolumeCategory` | 1 505 899 | 15 | 45 | 0% | 0.00 | — |
| `hasPriceRange` | 1 459 330 | 6 | 15 | 0% | 0.00 | — |
| `hasWeightCategory` | 496 600 | 15 | 26 | 0% | 0.00 | — |
| `hasStyle` | 301 012 | 2 436 | 1066 | 2% | 0.01 | F1 ouverte |
| `hasAgeRange` | 216 427 | 8 | 26 | 0% | 0.00 | — |
| `hasSpecialFeature` | 112 729 | 860 | 983 | 3% | 0.01 | F1 ouverte |
| `hasCountryOfOrigin` | 106 358 | 92 | 75 | 0% | 0.00 | F1 ouverte, F6 separateurs 2 |
| `hasFitType` | 100 670 | 1 478 | 498 | 49% | 0.01 | F1 ouverte, F6 separateurs 241 |
| `hasPackSize` | 79 422 | 5 | 5 | 0% | 0.00 | — |
| `hasClosureType` | 67 470 | 140 | 123 | 1% | 0.00 | F1 ouverte, F6 separateurs 6 |
| `hasCareInstruction` | 23 480 | 26 | 35 | 0% | 0.00 | F6 separateurs 5 |
| `hasAvailabilityStatus` | 17 702 | 1 | 3 | 0% | 0.00 | — |
| `hasMountingType` | 14 560 | 56 | 76 | 2% | 0.00 | — |
| `hasCapacityCategory` | 14 242 | 10 | 16 | 0% | 0.00 | — |
| `hasFinish` | 14 190 | 120 | 91 | 0% | 0.01 | F1 ouverte |
| `hasIncludedComponent` | 12 702 | 114 | 96 | 0% | 0.01 | F1 ouverte |
| `hasReusability` | 7 184 | 11 | 13 | 55% | 0.00 | F6 separateurs 1 |
| `hasItemForm` | 2 400 | 167 | 112 | 54% | 0.07 | F1 ouverte, F3 hapax 54%, F6 separateurs 11 |
| `hasLoadCategory` | 1 366 | 12 | 7 | 0% | 0.01 | — |
| `hasPowerSource` | 785 | 9 | 7 | 0% | 0.01 | — |
| `hasBatteryRequirement` | 302 | 1 | 1 | 0% | 0.00 | — |
| `hasBatteryInclusion` | 191 | 1 | 1 | 0% | 0.01 | — |
| `hasBladeLengthCategory` | 157 | 7 | 12 | 14% | 0.04 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasClosureType` ↔ `hasSpecialFeature` | 22 | `Adjustable`, `Adjustable Strap`, `Bifold`, `Buckle`, `Button`, `Drawer` |
| `hasIncludedComponent` ↔ `hasProductType` | 18 | `Backpack`, `Bag`, `Belt`, `Dress`, `Gloves`, `Hat` |
| `hasIncludedComponent` ↔ `hasSpecialFeature` | 18 | `Black`, `Boots`, `Bracelet`, `Ceramic`, `Drawers`, `Earrings` |
| `hasFinish` ↔ `hasSpecialFeature` | 17 | `Antique`, `Black`, `Ceramic`, `Enameled`, `Glass`, `Handbag` |
| `hasColor` ↔ `hasFinish` | 13 | `Black`, `Blue`, `Bronze`, `Brown`, `Clear`, `Copper` |
| `hasFinish` ↔ `hasMaterial` | 12 | `Acrylic`, `Alloy`, `Brass`, `Copper`, `Leather`, `Linen` |
| `hasClosureType` ↔ `hasIncludedComponent` | 8 | `Belt`, `Hook`, `Key Ring`, `Keychain`, `Lid`, `Lock` |
| `hasItemForm` ↔ `hasSpecialFeature` | 8 | `Crystal`, `Earring`, `Elastic`, `Heels`, `Organizer`, `Ring` |
| `hasProductSubtype` ↔ `hasSpecialFeature` | 8 | `Bangle`, `Bracelet`, `Earring`, `Heel`, `Necklace`, `Ring` |
| `hasIncludedComponent` ↔ `hasProductSubtype` | 7 | `Bracelet`, `Clutch`, `Messenger Bag`, `Necklace`, `Pendant`, `Shoulder Bag` |
| `hasIncludedComponent` ↔ `hasItemForm` | 6 | `Bag`, `Box`, `Glove`, `Mask`, `Pants`, `Sticker` |
| `hasFinish` ↔ `hasItemForm` | 5 | `Adhesive`, `Oil`, `Powder`, `Rubber`, `Wax` |
| `hasMaterial` ↔ `hasSpecialFeature` | 5 | `Crystal`, `Faux Fur`, `Genuine Leather`, `Leather`, `Stainless Steel` |
| `hasProductType` ↔ `hasSpecialFeature` | 5 | `Hoodie`, `Jewelry`, `Keychain`, `Wallet`, `Watch` |
| `hasClosureType` ↔ `hasItemForm` | 4 | `Band`, `Elastic`, `Lobster Clasp`, `Ring` |
| `hasItemForm` ↔ `hasProductSubtype` | 4 | `Earring`, `Loafer`, `Ring`, `Sandal` |
| `hasReusability` ↔ `hasSpecialFeature` | 4 | `Rechargeable`, `Recycled`, `Reusable`, `Zipper` |
| `hasSpecialFeature` ↔ `hasTargetAudience` | 4 | `Girls`, `Men`, `Unisex`, `Women` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasClosureType` ↔ `hasMountingType` | 3 | `Clip`, `Hook`, `Hook and Loop` |
| `hasClosureType` ↔ `hasProductType` | 3 | `Belt`, `Keychain`, `Tie` |
| `hasFinish` ↔ `hasIncludedComponent` | 3 | `Black`, `Ceramic`, `Handbag` |
| `hasItemForm` ↔ `hasMaterial` | 3 | `Crystal`, `Pearl`, `Rubber` |
| `hasItemForm` ↔ `hasProductType` | 3 | `Bag`, `Mask`, `Pants` |
| `hasCareInstruction` ↔ `hasSpecialFeature` | 2 | `Dishwasher Safe`, `Machine Washable` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasCategory` ↔ `hasTargetAudience` | 6 | **6 278 210** | 6 278 210 | 7 301 818 | `Women` 4027065/4270848 · `Men` 1572426/1854457 · `Girls` 297883/471307 · `Baby` 177533/193739 |
| `hasCategory` ↔ `hasProductType` | 14 | **2 690 073** | 3 260 314 | 3 244 759 | `Shoes` 1749357/1505304 · `Jewelry` 804323/762025 · `Sunglasses` 107262/73313 · `Jeans` 62283/61750 |
| `hasClosureType` ↔ `hasFitType` | 128 | **54 477** | 67 041 | 55 820 | `Pull On` 22186/20952 · `Zipper` 10648/8938 · `Ear Loop` 5174/4920 · `Snap` 3648/2835 |
| `hasProductSubtype` ↔ `hasStyle` | 36 | **25 374** | 2 072 166 | 25 374 | `Bangle` 23892/13013 · `Charm` 70343/8682 · `Sneaker` 345943/1084 · `Brooch` 11764/407 |
| `hasBrand` ↔ `hasStyle` | 271 | **12 092** | 73 479 | 98 485 | `Fashion` 1599/1473 · `Simple` 1473/1594 · `Vintage` 884/4469 · `Halloween` 521/1015 |
| `hasCategory` ↔ `hasStyle` | 94 | **10 676** | 13 828 907 | 24 596 | `Wedding` 13933/2214 · `Fashion` 106936/1473 · `Engagement` 13933/1352 · `Athletic` 331763/828 |
| `hasSpecialFeature` ↔ `hasStyle` | 151 | **7 845** | 69 398 | 57 206 | `Compact` 1618/4303 · `Lightweight` 13778/736 · `Adjustable` 3690/676 · `Thermal` 3542/596 |
| `hasCategory` ↔ `hasMainCategory` | 1 | **6 188** | 177 533 | 6 188 | `Baby` 177533/6188 |
| `hasBrand` ↔ `hasCategory` | 88 | **6 013** | 97 932 | 14 116 999 | `Fashion` 1599/106936 · `Jewelry` 1351/804323 · `Outdoor` 229/104095 · `Men` 203/1572426 |
| `hasFitType` ↔ `hasStyle` | 82 | **5 018** | 46 505 | 68 552 | `Comfortable` 1104/2963 · `Fitted` 889/1020 · `Crew Neck` 780/514 · `Adjustable` 425/676 |
| `hasBrand` ↔ `hasCountryOfOrigin` | 24 | **3 275** | 6 770 | 78 071 | `China` 1894/58967 · `Thailand` 314/2704 · `India` 244/4744 · `Bangladesh` 134/452 |
| `hasBrand` ↔ `hasSize` | 7 | **3 213** | 3 213 | 1 434 578 | `M` 2242/428833 · `L` 443/275402 · `S` 286/247973 · `Plus Size` 192/167619 |
| `hasMaterial` ↔ `hasStyle` | 21 | **3 163** | 1 519 494 | 3 163 | `Gold Plated` 30985/2577 · `Leather` 247613/117 · `Rhinestone` 44092/116 · `Diamond` 55683/100 |
| `hasProductType` ↔ `hasStyle` | 30 | **2 912** | 5 013 824 | 2 912 | `Hoodie` 56098/889 · `Backpack` 28577/554 · `Leggings` 60249/351 · `Top` 224562/252 |
| `hasColor` ↔ `hasStyle` | 27 | **2 405** | 3 051 982 | 2 405 | `Silver` 324336/966 · `Black` 747517/264 · `Clear` 32854/181 · `White` 295365/168 |
| `hasBrand` ↔ `hasProductType` | 23 | **2 044** | 2 044 | 2 720 970 | `Jewelry` 1351/762025 · `Dress` 114/395336 · `Watch` 86/153111 · `Cap` 64/47973 |
| `hasFitType` ↔ `hasSpecialFeature` | 35 | **1 964** | 20 399 | 17 364 | `Elastic` 998/486 · `Adjustable` 425/3690 · `Bifold` 421/2864 · `Magnetic` 918/106 |
| `hasBrand` ↔ `hasMaterial` | 13 | **1 947** | 1 947 | 985 159 | `Leather` 379/247613 · `Tungsten` 332/7277 · `Crystal` 269/78738 · `Diamond` 213/55683 |
| `hasBrand` ↔ `hasColor` | 11 | **1 794** | 1 794 | 1 845 732 | `Black` 758/747517 · `Silver` 517/324336 · `Gold` 197/203297 · `Rose` 109/34263 |
| `hasFinish` ↔ `hasStyle` | 31 | **1 348** | 2 566 | 3 798 | `Black` 263/264 · `Antique` 161/735 · `Glossy` 158/258 · `White` 127/168 |
| `hasStyle` ↔ `hasTargetAudience` | 9 | **1 321** | 1 321 | 8 044 092 | `Unisex` 1186/538939 · `Adult` 45/383037 · `Women` 25/4270848 · `Kids` 22/240344 |
| `hasClosureType` ↔ `hasStyle` | 31 | **1 319** | 24 455 | 6 413 | `Adjustable` 457/676 · `Snap` 3648/211 · `Drawstring` 1601/186 · `Bifold` 630/124 |
| `hasIncludedComponent` ↔ `hasStyle` | 42 | **1 309** | 4 423 | 12 248 | `Bowling Shoes` 408/250 · `Backpack` 231/554 · `Wallet` 125/223 · `Hat` 60/61 |
| `hasBrand` ↔ `hasSpecialFeature` | 57 | **1 173** | 11 153 | 5 486 | `Handmade` 677/209 · `Outdoor` 229/129 · `Premium` 118/120 · `Ultra` 98/214 |
| `hasCategory` ↔ `hasIncludedComponent` | 12 | **1 060** | 5 350 150 | 1 060 | `Boots` 149402/182 · `Shoes` 1749357/151 · `Pants` 57599/114 · `Clothing` 2958000/109 |

## Le vocabulaire, relation par relation

### `hasCategory` — 3 308 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Women` ×4027065 · `Clothing` ×2958000 · `Shoes` ×1749357 · `Men` ×1572426 · `Jewelry` ×804323 · `Accessories` ×632488 · `More` ×494655 · `Novelty` ×494256 · `Tees` ×372995 · `Tops` ×372553

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Women` ×4270848 · `Men` ×1854457 · `Unisex` ×538939 · `Girls` ×471307 · `Adult` ×383037 · `Boys` ×271123 · `Kids` ×240344 · `Baby` ×193739 · `Toddler` ×63783 · `Teen` ×27638 · `Pets` ×3163 · `Seniors` ×1614

### `hasBrand` — 117 180 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 1381, F9 artefacts 10**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Nike` ×79860 · `adidas` ×72377 · `Skechers` ×56347 · `PUMA` ×40314 · `Clarks` ×34329 · `Nine West` ×33230 · `ASICS` ×30933 · `Columbia` ×30053 · `Under Armour` ×29820 · `Calvin Klein` ×29070

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

*F6 separateurs* — exemples :

- `Vista Trade Finance & Services S.A`
- `RYKA (Caleres, Inc)`
- `Bentex Group, Inc`
- `Lark & Ro`
- `Hybrid & Company`
- `Rutledge & King`
- `Weinbrenner Shoe Company, Inc. (Thorogood)`
- `PAJ, Inc`

*F9 artefacts* — exemples :

- `💗 Orcbee 💗 _Jewelry & Watches`
- `FEISI22 ❤️ BLACK FRIDAY SALE`
- `🍒 Spring Color 🍒`
- `💖 sandals Clearance!Hot Sale!Cheap!`
- `💎Galaxy Gold💎`
- `www.indianfashionmart.com`
- `❤️ Mealeaf ❤️ _ Boy Clothing`
- `www.Beadingsupplys.com`

### `hasProductType` — 56 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Shoes` ×1505304 · `Jewelry` ×762025 · `T-Shirt` ×437985 · `Dress` ×395336 · `Pants` ×247532 · `Top` ×224562 · `Shirt` ×219960 · `Bag` ×191378 · `Shorts` ×176069 · `Watch` ×153111 · `Jacket` ×149338 · `Socks` ×119398 · `Swimwear` ×112989 · `Hat` ×110049 · `Sweater` ×109834 · `Sleepwear` ×88457 · `Sunglasses` ×73313 · `Bra` ×69978 · `Underwear` ×69639 · `Jeans` ×61750 · `Skirt` ×61279 · `Leggings` ×60249 · `Costume` ×60222 · `Blouse` ×60086 · `Hoodie` ×56098 · `Sweatshirt` ×54448 · `Wallet` ×54092 · `Coat` ×53961 · `Tank Top` ×53722 · `Belt` ×52265 · `Cap` ×47973 · `Gloves` ×43919 · `Scarf` ×41670 · `Tie` ×38215 · `Suit` ×33724 · `Glasses` ×30909 · `Vest` ×29845 · `Backpack` ×28577 · `Cardigan` ×28293 · `Mask` ×28193 · `Tights` ×27500 · `Jumpsuit` ×23521 · `Hair Accessory` ×21702 · `Romper` ×19994 · `Keychain` ×19377 · `Robe` ×18212 · `Tunic` ×16852 · `Bodysuit` ×16701 · `Watch Band` ×12887 · `Overalls` ×5521 · `Cape` ×4220 · `Lingerie` ×4083 · `Kimono` ×3322 · `Poncho` ×2433 · `Shapewear` ×2226 · `Apron` ×1246

### `hasMainCategory` — 39 valeurs distinctes

**Drapeaux : F6 separateurs 12**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `AMAZON FASHION` ×6037832 · `Sports & Outdoors` ×66377 · `Amazon Home` ×41037 · `Tools & Home Improvement` ×21325 · `All Beauty` ×20288 · `Toys & Games` ×19925 · `Books` ×14701 · `Office Products` ×11490 · `Health & Personal Care` ×11007 · `Arts, Crafts & Sewing` ×8241 · `Baby` ×6188 · `Automotive` ×4976 · `Industrial & Scientific` ×4210 · `Cell Phones & Accessories` ×3078 · `Computers` ×2171 · `All Electronics` ×1345 · `Musical Instruments` ×1220 · `Handmade` ×580 · `Home Audio & Theater` ×539 · `Camera & Photo` ×459 · `Grocery` ×250 · `Digital Music` ×185 · `Video Games` ×182 · `Appliances` ×73 · `Entertainment` ×60 · `Portable Audio & Accessories` ×50 · `Car Electronics` ×46 · `Movies & TV` ×39 · `Collectible Coins` ×29 · `GPS & Navigation` ×28 · `Software` ×26 · `Buy a Kindle` ×16 · `Amazon Devices` ×14 · `Premium Beauty` ×13 · `Sports Collectibles` ×12 · `Unique Finds` ×6 · `Gifts` ×1 · `Gift Cards` ×1 · `Magazine Subscriptions` ×1

*F6 separateurs* — exemples :

- `Tools & Home Improvement`
- `Sports & Outdoors`
- `Arts, Crafts & Sewing`
- `Toys & Games`
- `Health & Personal Care`
- `Cell Phones & Accessories`
- `Industrial & Scientific`
- `Home Audio & Theater`

### `hasProductSubtype` — 131 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Sneaker` ×345943 · `Sandal` ×303019 · `Boot` ×247204 · `Necklace` ×193309 · `Ring` ×159183 · `Bracelet` ×137482 · `Pendant` ×130385 · `Earring` ×122294 · `Slipper` ×92270 · `Flat` ×87409

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

### `hasColor` — 49 valeurs distinctes

**Drapeaux : F12 effondrement /58**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Black` ×747517 · `Silver` ×324336 · `White` ×295365 · `Blue` ×223276 · `Gold` ×203297 · `Grey` ×187427 · `Red` ×175837 · `Green` ×129378 · `Pink` ×129191 · `Brown` ×118915 · `Navy` ×96507 · `Yellow` ×83047 · `Purple` ×62604 · `Multicolour` ×40780 · `Burgundy` ×35357 · `Orange` ×34880 · `Rose` ×34263 · `Clear` ×32854 · `Rose Gold` ×28885 · `Khaki` ×26487 · `Aqua` ×25760 · `Beige` ×25162 · `Tan` ×20887 · `Charcoal` ×19693 · `Light Blue` ×18571 · `Turquoise` ×18462 · `Olive` ×12983 · `Coral` ×10915 · `Dark Blue` ×10311 · `Peach` ×9288 · `Camel` ×9006 · `Teal` ×8823 · `Taupe` ×8507 · `Ivory` ×8096 · `Bronze` ×6557 · `Cream` ×5987 · `Copper` ×5902 · `Mint` ×5879 · `Fuchsia` ×5280 · `Nude` ×4530 · `Maroon` ×4067 · `Blush` ×3934 · `Lavender` ×3825 · `Plum` ×3664 · `Off-White` ×2972 · `Sage` ×2724 · `Lilac` ×2701 · `Mustard` ×2480 · `Magenta` ×1988

### `hasMaterial` — 63 valeurs distinctes

**Drapeaux : F1 ouverte, F12 effondrement /146**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Cotton` ×257529 · `Leather` ×247613 · `Sterling Silver` ×194644 · `Lace` ×185868 · `Knit` ×131543 · `Stainless Steel` ×125311 · `Fleece` ×106623 · `Down` ×97238 · `Mesh` ×86245 · `Crystal` ×78738

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

### `hasSize` — 1 145 valeurs distinctes

**Drapeaux : F1 ouverte, F12 effondrement /48**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `M` ×428833 · `L` ×275402 · `S` ×247973 · `XL` ×177830 · `Plus Size` ×167619 · `XXL` ×112888 · `One Size` ×88974 · `XXXL` ×47994 · `XS` ×24033 · `0.8 cm` ×22961

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×308448 · `S10-Medium Large` ×251759 · `S09-Medium Plus` ×168453 · `S07-Small Medium` ×154378 · `S11-Large` ×150661 · `S06-Small Plus` ×144900 · `S01-Micro` ×79669 · `S05-Small` ×69710 · `S02-Tiny` ×53394 · `S04-Very Small` ×43673 · `S03-Mini` ×29277 · `S12-Large Plus` ×29071 · `S13-Very Large` ×11566 · `S14-Extra Large` ×6775 · `S15-Massive` ×4165

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×653123 · `25-50` ×371328 · `0-10` ×176119 · `50-100` ×150963 · `100-250` ×83690 · `250+` ×24107

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W06-Light Plus` ×86128 · `W05-Light` ×85762 · `W07-Light Medium` ×67772 · `W04-Very Light` ×48741 · `W08-Medium` ×33390 · `W01-Micro` ×31638 · `W03-Ultra Light` ×30661 · `W09-Medium Plus` ×28324 · `W02-Feather` ×24758 · `W10-Medium Heavy` ×22677 · `W11-Heavy` ×15729 · `W12-Heavy Plus` ×8536 · `W13-Very Heavy` ×6837 · `W15-Extreme` ×3123 · `W14-Ultra Heavy` ×2524

### `hasStyle` — 2 436 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Modern` ×23570 · `Classic` ×15013 · `Bangle` ×13013 · `Casual` ×10142 · `Chain` ×9725 · `Charm` ×8682 · `Solid` ×8606 · `Rfid Wallet` ×7879 · `Beads` ×7019 · `Elegant` ×6951

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×167923 · `School Age` ×19076 · `Preschool` ×8348 · `Teen` ×5623 · `Toddler` ×4944 · `Infant` ×4577 · `Newborn` ×3158 · `Preteen` ×2778

### `hasSpecialFeature` — 860 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Lightweight` ×13778 · `Customizable` ×6342 · `Rfid Blocking` ×5641 · `Slim` ×4837 · `Durable` ×4173 · `Jewelry Organizer` ×3995 · `Adjustable` ×3690 · `Waterproof` ×3643 · `Thermal` ×3542 · `Portable` ×3464

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

### `hasCountryOfOrigin` — 92 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `China` ×58967 · `USA` ×22756 · `India` ×4744 · `Thailand` ×2704 · `Vietnam` ×1924 · `Italy` ×1695 · `United Kingdom` ×1352 · `Indonesia` ×1252 · `Japan` ×860 · `Cambodia` ×733

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

*F6 separateurs* — exemples :

- `Korea, Republic Of`
- `Moldova, Republic Of`

### `hasFitType` — 1 478 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 241**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Pull On` ×20952 · `Zipper` ×8938 · `Regular Fit` ×8547 · `Classic Fit` ×6035 · `Ear Loop` ×4920 · `Loose Fit` ×4792 · `Snap` ×2835 · `Short Sleeve` ×2785 · `Slim Fit` ×2507 · `Buckle` ×2227

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

*F6 separateurs* — exemples :

- `C Hook, Loop Closure`
- `Hook & Loop`
- `Button, Snap`
- `Buckle, Zipper`
- `Buckle, Drawstring`
- `Clip, Magnetic`
- `Snap, Zipper`
- `Drawstring, Buckle`

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×66943 · `2-3 Pack` ×5179 · `4-6 Pack` ×3388 · `7-12 Pack` ×1980 · `Bulk (13+)` ×1932

### `hasClosureType` — 140 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 6**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Pull On` ×22186 · `Zipper` ×10648 · `Hook` ×5403 · `Ear Loop` ×5174 · `Snap` ×3648 · `Buckle` ×2993 · `Hook and Loop` ×2681 · `Button` ×2025 · `Drawstring` ×1601 · `Clip` ×1447

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

*F6 separateurs* — exemples :

- `Buckle, Zipper`
- `Hook, Eye`
- `Flap, Zipper`
- `Button, Snap`
- `Snap, Zipper`
- `Hook and Loop, Zipper`

### `hasCareInstruction` — 26 valeurs distinctes

**Drapeaux : F6 separateurs 5**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash` ×9502 · `Machine Wash` ×6403 · `Hand Wash Only` ×3975 · `Wipe with Dry Cloth` ×1348 · `Dry Cloth Clean` ×737 · `Wet Wipe Clean` ×357 · `Dry Clean Only` ×299 · `Do Not Bleach` ×190 · `Tumble Dry` ×127 · `Wash Cold` ×71 · `Machine Washable` ×69 · `Tumble Dry Low` ×65 · `Dishwasher Safe` ×55 · `Wipe with Damp Cloth` ×39 · `Hang to Dry` ×32 · `Spot Clean` ×31 · `Wipe Clean` ×30 · `Dry Clean` ×26 · `Hand Washable` ×19 · `Tumble Dry,Do Not Iron` ×18 · `Line Dry, Hand Wash Only` ×18 · `Do Not Dry Clean, Do Not Bleach` ×17 · `Line Dry, Do Not Bleach` ×16 · `Line Dry, Do Not Bleach, Hand Wash Only` ×14 · `Tumble Dry, Gentle Cycle, Do Not Iron` ×12 · `Wipe Clean with a Soft Dry Cloth` ×10

*F6 separateurs* — exemples :

- `Do Not Dry Clean, Do Not Bleach`
- `Tumble Dry, Gentle Cycle, Do Not Iron`
- `Line Dry, Hand Wash Only`
- `Line Dry, Do Not Bleach`
- `Line Dry, Do Not Bleach, Hand Wash Only`

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×17702

### `hasMountingType` — 56 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Freestanding` ×4096 · `Tabletop` ×2002 · `Sewing` ×1567 · `Insert Mount` ×1314 · `Wall Mount` ×1046 · `Adhesive` ×845 · `Iron-on` ×745 · `Hook` ×590 · `Floor` ×345 · `Loop` ×311 · `Desk Mount` ×272 · `Door Mount` ×176 · `Dovetail Mount` ×175 · `Floor Mount` ×129 · `Insert` ×99 · `Hanging` ×95 · `Installationmethod` ×86 · `Tabletop Mount` ×85 · `Surface` ×67 · `Wrist Mount` ×44 · `Hanging Mount` ×41 · `Countertops` ×31 · `Self Standing` ×28 · `Seat` ×26 · `Foldable` ×24 · `Table Mount` ×22 · `Plate Mount` ×22 · `独立式` ×22 · `Handlebar Mount` ×20 · `Countertop` ×16 · `Weaver Mount` ×16 · `Hats,caps,uniforms,backpacks,jackets,vests` ×16 · `Seat Mount` ×13 · `Inside Mount` ×12 · `Rack Mount` ×12 · `Window Mount` ×11 · `Vertical` ×11 · `Surface Mount` ×10 · `Over the Door,wall Mount` ×9 · `Clip-On` ×9 · `Ceiling Mount` ×9 · `Pole` ×8 · `Table` ×8 · `Eyelash Glue` ×8 · `Harp` ×7 · `Deck` ×7 · `Handlebar` ×7 · `Stem Mount` ×6 · `Detached` ×6 · `Screw-in` ×6 · `Pedestal` ×6 · `Wove` ×6 · `Roof Mount` ×5 · `No Need` ×5 · `Clip` ×5 · `Hook and Loop` ×1

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP10-Massive` ×11321 · `CAP09-Extra Large` ×1583 · `CAP08-Very Large` ×371 · `CAP03-Small` ×205 · `CAP01-Tiny` ×196 · `CAP05-Medium` ×177 · `CAP02-Very Small` ×162 · `CAP07-Large` ×112 · `CAP04-Medium Small` ×75 · `CAP06-Medium Large` ×40

### `hasFinish` — 120 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Polished` ×5538 · `Painted` ×1679 · `Powder Coated` ×1345 · `Metal` ×553 · `Lacquered` ×371 · `Matte` ×367 · `Black` ×263 · `Brushed` ×258 · `Leather` ×176 · `High Gloss` ×175

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

### `hasIncludedComponent` — 114 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Cover` ×3728 · `Messenger Bag` ×547 · `Bowling Shoes` ×408 · `Item` ×358 · `Handbag` ×299 · `1 Item` ×244 · `Backpack` ×231 · `Tote Bag` ×228 · `Cross Body Bag` ×222 · `Bag` ×195

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

### `hasReusability` — 11 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Reusable` ×6577 · `Single Use` ×408 · `Rechargeable` ×98 · `Resuable` ×93 · `Reusable and Washable` ×2 · `Recycled` ×1 · `Zipper` ×1 · `Reusable,zipper` ×1 · `Reusable & Washable` ×1 · `Reusability` ×1 · `可充电` ×1

*F6 separateurs* — exemples :

- `Reusable & Washable`

### `hasItemForm` — 167 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 54%, F6 separateurs 11**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Standard Packaging` ×362 · `Wrap` ×330 · `Liquid` ×236 · `Box` ×218 · `Bag` ×102 · `Gel` ×95 · `Spray` ×90 · `Foam` ×83 · `Cream` ×74 · `Elastic` ×55

Liste complète : `listes/Clothing_Shoes_and_Jewelry.txt`.

*F3 hapax* — exemples :

- `Rings`
- `Engagement Calendar`
- `Sandal`
- `Rub`
- `Individual`
- `Toffee`
- `Flake`
- `Bundles`

*F6 separateurs* — exemples :

- `Organizer, Notebook`
- `Tablet, Lozenges, Chewable`
- `Subtitled, NTSC`
- `Multiple Formats, Color, NTSC`
- `Tube, Balm`
- `Widescreen, NTSC`
- `NTSC, Subtitled`
- `Notebook, Organizer`

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC05-Medium` ×433 · `LC02-Very Light` ×243 · `LC03-Light` ×223 · `LC01-Ultra Light` ×151 · `LC04-Light Medium` ×135 · `LC09-Heavy Plus` ×62 · `LC10-Very Heavy` ×44 · `LC06-Medium Plus` ×25 · `LC07-Medium Heavy` ×24 · `LC08-Heavy` ×18 · `LC11-Ultra Heavy` ×4 · `LC12-Industrial` ×4

### `hasPowerSource` — 9 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Battery Powered` ×446 · `Corded Electric` ×136 · `Powersource` ×81 · `Manual` ×62 · `Solar Powered` ×17 · `AC/DC` ×15 · `Handheld` ×14 · `Unknow` ×7 · `Air-powered` ×7

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×302

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×191

### `hasBladeLengthCategory` — 7 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL08-Extra Long` ×113 · `BL06-Long` ×18 · `BL07-Very Long` ×12 · `BL05-Medium` ×6 · `BL04-Medium Short` ×5 · `BL03-Short` ×2 · `BL01-Micro` ×1

## Arêtes de taxonomie

Leur sujet est un type de produit, pas un produit.

- `hasSubtype` : 131 arêtes, 131 objets distincts

