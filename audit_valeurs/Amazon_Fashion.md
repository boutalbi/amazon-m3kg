# Amazon Fashion — vocabulaire des relations

31 relations, 5368693 triplets, 37628 valeurs distinctes au total. **12 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasMainCategory` | 826 006 | 1 | 33 | 0% | 0.00 | F12 effondrement /33 |
| `hasTargetAudience` | 778 413 | 12 | 31 | 0% | 0.00 | — |
| `hasProductType` | 759 856 | 56 | 19 | 0% | 0.00 | — |
| `hasBrand` | 734 622 | 35 519 | 26097 | 0% | 0.05 | F1 ouverte, F9 artefacts 4 |
| `hasColor` | 660 815 | 49 | 1265 | 0% | 0.00 | F12 effondrement /26 |
| `hasSize` | 459 319 | 757 | 26044 | 29% | 0.00 | F1 ouverte, F12 effondrement /34 |
| `hasProductSubtype` | 446 213 | 131 | 45 | 0% | 0.00 | F1 ouverte |
| `hasMaterial` | 355 017 | 63 | 3358 | 0% | 0.00 | F1 ouverte, F12 effondrement /53 |
| `hasVolumeCategory` | 160 562 | 15 | 13 | 0% | 0.00 | — |
| `hasPriceRange` | 50 239 | 6 | 3 | 0% | 0.00 | — |
| `hasStyle` | 29 509 | 302 | 375 | 0% | 0.01 | F1 ouverte |
| `hasAgeRange` | 25 352 | 8 | 9 | 0% | 0.00 | — |
| `hasWeightCategory` | 21 514 | 15 | 5 | 0% | 0.00 | — |
| `hasFitType` | 15 928 | 375 | 305 | 48% | 0.02 | F1 ouverte, F6 separateurs 76 |
| `hasClosureType` | 12 434 | 41 | 54 | 0% | 0.00 | — |
| `hasPackSize` | 10 488 | 5 | 2 | 0% | 0.00 | — |
| `hasSpecialFeature` | 8 058 | 130 | 263 | 0% | 0.02 | F1 ouverte |
| `hasReusability` | 5 950 | 4 | 12 | 0% | 0.00 | — |
| `hasCountryOfOrigin` | 3 783 | 31 | 14 | 0% | 0.01 | F6 separateurs 1 |
| `hasAvailabilityStatus` | 1 840 | 1 | 1 | 0% | 0.00 | — |
| `hasCareInstruction` | 1 504 | 8 | 9 | 0% | 0.01 | F6 separateurs 2 |
| `hasIncludedComponent` | 464 | 2 | 19 | 0% | 0.00 | — |
| `hasItemForm` | 238 | 56 | 35 | 54% | 0.24 | F3 hapax 54% |
| `hasMountingType` | 200 | 10 | 9 | 0% | 0.05 | — |
| `hasCapacityCategory` | 159 | 10 | 1 | 10% | 0.06 | — |
| `hasFinish` | 119 | 5 | 9 | 0% | 0.04 | — |
| `hasPowerSource` | 54 | 3 | 2 | 0% | 0.06 | — |
| `hasLoadCategory` | 23 | 9 | 1 | 22% | 0.39 | — |
| `hasBatteryInclusion` | 6 | 1 | 0 | 0% | 0.17 | — |
| `hasBatteryRequirement` | 6 | 1 | 0 | 0% | 0.17 | — |
| `hasBladeLengthCategory` | 2 | 2 | 1 | 100% | 1.00 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasClosureType` ↔ `hasFitType` | 40 | `Adjustable`, `Adjustable Ear Hooks`, `Adjustable Ear Strap`, `Adjustable Ear Straps`, `Adjustable Earhook`, `Adjustable Elastic Buckle` |
| `hasSpecialFeature` ↔ `hasStyle` | 18 | `Adjustable`, `Colorful`, `Comfortable`, `Compact`, `Cycling`, `Disposable` |
| `hasFitType` ↔ `hasStyle` | 16 | `Adjustable`, `Athletic`, `Casual`, `Classic`, `Comfortable`, `Crew Neck` |
| `hasFitType` ↔ `hasSpecialFeature` | 9 | `Adjustable`, `Bifold`, `Comfortable`, `Durable`, `Elastic`, `Elastic Band` |
| `hasProductSubtype` ↔ `hasStyle` | 8 | `Bangle`, `Beanie`, `Bracelet`, `Brooch`, `Charm`, `Crewneck` |
| `hasClosureType` ↔ `hasSpecialFeature` | 5 | `Adjustable`, `Bifold`, `Elastic`, `Elastic Band`, `Magnetic` |
| `hasColor` ↔ `hasStyle` | 5 | `Black`, `Blue`, `Gold`, `Grey`, `Silver` |
| `hasMaterial` ↔ `hasStyle` | 5 | `Brass`, `Cotton`, `Diamond`, `Gold Plated`, `Rhinestone` |
| `hasStyle` ↔ `hasTargetAudience` | 5 | `Adult`, `Kids`, `Men`, `Unisex`, `Women` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasClosureType` ↔ `hasStyle` | 3 | `Adjustable`, `Fitted`, `Snap` |
| `hasFitType` ↔ `hasProductType` | 3 | `Belt`, `Keychain`, `Tie` |
| `hasProductType` ↔ `hasStyle` | 3 | `Backpack`, `Hoodie`, `Top` |
| `hasClosureType` ↔ `hasItemForm` | 2 | `Clip`, `Elastic` |
| `hasColor` ↔ `hasMaterial` | 2 | `Copper`, `Turquoise` |
| `hasFitType` ↔ `hasItemForm` | 2 | `Clip`, `Elastic` |
| `hasFitType` ↔ `hasMaterial` | 2 | `Stainless Steel`, `Velvet` |
| `hasItemForm` ↔ `hasProductType` | 2 | `Bag`, `Mask` |
| `hasItemForm` ↔ `hasSpecialFeature` | 2 | `Elastic`, `Polarized` |
| `hasItemForm` ↔ `hasStyle` | 2 | `Bead`, `Wrap` |
| `hasAgeRange` ↔ `hasStyle` | 1 | `Adult` |
| `hasClosureType` ↔ `hasProductType` | 1 | `Tie` |
| `hasColor` ↔ `hasItemForm` | 1 | `Cream` |
| `hasFitType` ↔ `hasIncludedComponent` | 1 | `Strap` |
| `hasFitType` ↔ `hasProductSubtype` | 1 | `Ring` |

## Le vocabulaire, relation par relation

### `hasMainCategory` — 1 valeurs distinctes

**Drapeaux : F12 effondrement /33**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `AMAZON FASHION` ×826006

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Women` ×433529 · `Men` ×125108 · `Girls` ×59361 · `Unisex` ×36759 · `Kids` ×33126 · `Adult` ×25973 · `Boys` ×24855 · `Baby` ×20170 · `Toddler` ×13909 · `Teen` ×4567 · `Pets` ×811 · `Seniors` ×245

### `hasProductType` — 56 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Jewelry` ×119438 · `Dress` ×96860 · `Shoes` ×48703 · `T-Shirt` ×40001 · `Top` ×31696 · `Pants` ×30315 · `Shirt` ×24736 · `Shorts` ×22595 · `Bag` ×20202 · `Hat` ×18563 · `Sunglasses` ×16457 · `Watch` ×16156 · `Swimwear` ×15696 · `Sleepwear` ×15311 · `Sweater` ×14101 · `Socks` ×13893 · `Jacket` ×13058 · `Glasses` ×12063 · `Bra` ×11789 · `Belt` ×11030 · `Skirt` ×10618 · `Blouse` ×9167 · `Mask` ×9109 · `Cap` ×8528 · `Underwear` ×8066 · `Scarf` ×7978 · `Leggings` ×7610 · `Tank Top` ×7447 · `Watch Band` ×7379 · `Sweatshirt` ×7245 · `Gloves` ×6198 · `Coat` ×6005 · `Hoodie` ×5767 · `Tie` ×5766 · `Costume` ×5706 · `Jeans` ×5309 · `Cardigan` ×4756 · `Keychain` ×4582 · `Suit` ×4555 · `Hair Accessory` ×4340 · `Jumpsuit` ×3878 · `Tights` ×3778 · `Romper` ×3615 · `Vest` ×3473 · `Wallet` ×3353 · `Robe` ×2385 · `Bodysuit` ×2211 · `Tunic` ×1979 · `Apron` ×1706 · `Backpack` ×1223 · `Lingerie` ×839 · `Cape` ×678 · `Overalls` ×651 · `Shapewear` ×461 · `Kimono` ×443 · `Poncho` ×389

### `hasBrand` — 35 519 valeurs distinctes

**Drapeaux : F1 ouverte, F9 artefacts 4**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Nike` ×5187 · `Romwe` ×4156 · `GRACE KARIN` ×3834 · `Verdusa` ×3723 · `Floerns` ×3440 · `SheIn` ×3066 · `Disney` ×2937 · `Ekouaer` ×2763 · `SweatyRocks` ×2661 · `Milumia` ×2186

Liste complète : `listes/Amazon_Fashion.txt`.

*F9 artefacts* — exemples :

- `www.indianfashionmart.com`
- `💗 Orcbee 💗 _Jewelry & Watches`
- `FEISI22 ❤️ BLACK FRIDAY SALE`
- `www.Beadingsupplys.com`

### `hasColor` — 49 valeurs distinctes

**Drapeaux : F12 effondrement /26**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Black` ×148306 · `White` ×54770 · `Blue` ×54200 · `Silver` ×44705 · `Red` ×42841 · `Grey` ×41053 · `Green` ×32532 · `Pink` ×32124 · `Gold` ×29231 · `Navy` ×24038 · `Brown` ×19492 · `Purple` ×15943 · `Yellow` ×15044 · `Burgundy` ×12399 · `Multicolour` ×7816 · `Orange` ×7807 · `Rose` ×6956 · `Clear` ×6912 · `Beige` ×6456 · `Khaki` ×6360 · `Rose Gold` ×6356 · `Light Blue` ×5421 · `Dark Blue` ×3569 · `Charcoal` ×3380 · `Turquoise` ×3245 · `Aqua` ×2488 · `Olive` ×2468 · `Peach` ×2381 · `Tan` ×2236 · `Ivory` ×1998 · `Coral` ×1940 · `Teal` ×1919 · `Mint` ×1425 · `Bronze` ×1313 · `Fuchsia` ×1189 · `Cream` ×1115 · `Camel` ×1053 · `Copper` ×1027 · `Taupe` ×931 · `Lavender` ×849 · `Maroon` ×846 · `Blush` ×823 · `Lilac` ×712 · `Plum` ×666 · `Mustard` ×647 · `Nude` ×625 · `Off-White` ×502 · `Sage` ×357 · `Magenta` ×349

### `hasSize` — 757 valeurs distinctes

**Drapeaux : F1 ouverte, F12 effondrement /34**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `M` ×83676 · `L` ×81318 · `XL` ×60155 · `S` ×59207 · `XXL` ×33398 · `Plus Size` ×20097 · `One Size` ×11334 · `XXXL` ×11321 · `XS` ×6484 · `3.8 cm` ×5578

Liste complète : `listes/Amazon_Fashion.txt`.

### `hasProductSubtype` — 131 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Necklace` ×29391 · `Bracelet` ×24230 · `Pendant` ×21725 · `Ring` ×21184 · `Earring` ×20340 · `Maxi Dress` ×15940 · `Charm` ×14263 · `Midi Dress` ×10999 · `Bodycon Dress` ×10482 · `Mini Dress` ×10207

Liste complète : `listes/Amazon_Fashion.txt`.

### `hasMaterial` — 63 valeurs distinctes

**Drapeaux : F1 ouverte, F12 effondrement /53**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Cotton` ×34635 · `Lace` ×26794 · `Leather` ×24054 · `Sterling Silver` ×21130 · `Knit` ×19620 · `Stainless Steel` ×19393 · `Down` ×13868 · `Crystal` ×13255 · `Fleece` ×11558 · `Chiffon` ×10892

Liste complète : `listes/Amazon_Fashion.txt`.

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×40023 · `S07-Small Medium` ×22529 · `S06-Small Plus` ×17624 · `S09-Medium Plus` ×15790 · `S05-Small` ×11794 · `S01-Micro` ×11150 · `S10-Medium Large` ×11108 · `S02-Tiny` ×8784 · `S04-Very Small` ×7114 · `S11-Large` ×7000 · `S03-Mini` ×4857 · `S12-Large Plus` ×1598 · `S13-Very Large` ×486 · `S15-Massive` ×470 · `S14-Extra Large` ×235

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×20959 · `25-50` ×10937 · `0-10` ×10796 · `50-100` ×4325 · `100-250` ×2413 · `250+` ×809

### `hasStyle` — 302 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Modern` ×3217 · `Earloop` ×3148 · `Round` ×1614 · `Solid` ×1378 · `Casual` ×1142 · `Bangle` ×1097 · `Comfortable` ×784 · `Chain` ×748 · `Charm` ×728 · `Classic` ×666

Liste complète : `listes/Amazon_Fashion.txt`.

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×22499 · `School Age` ×1248 · `Preschool` ×537 · `Infant` ×321 · `Toddler` ×244 · `Teen` ×202 · `Preteen` ×188 · `Newborn` ×113

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W05-Light` ×4390 · `W06-Light Plus` ×3222 · `W04-Very Light` ×2841 · `W07-Light Medium` ×2625 · `W01-Micro` ×2292 · `W03-Ultra Light` ×1924 · `W02-Feather` ×1741 · `W09-Medium Plus` ×700 · `W08-Medium` ×689 · `W10-Medium Heavy` ×500 · `W11-Heavy` ×311 · `W12-Heavy Plus` ×100 · `W13-Very Heavy` ×72 · `W15-Extreme` ×63 · `W14-Ultra Heavy` ×44

### `hasFitType` — 375 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 76**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Pull On` ×3964 · `Ear Loop` ×3631 · `Zipper` ×705 · `Short Sleeve` ×574 · `Loose Fit` ×544 · `Buckle` ×533 · `Long Sleeve` ×414 · `Snap` ×410 · `Hook and Loop` ×333 · `Classic Fit` ×295

Liste complète : `listes/Amazon_Fashion.txt`.

*F6 separateurs* — exemples :

- `Loop, Hook`
- `Hook & Loop`
- `Bifold, Zipper`
- `Lobster Clasp, Clip`
- `Snap, Trifold`
- `Buckle, Drawstring, Zipper`
- `Snap, Tie`
- `Snap, Zipper`

### `hasClosureType` — 41 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Pull On` ×4203 · `Ear Loop` ×3780 · `Zipper` ×788 · `Hook` ×617 · `Buckle` ×593 · `Snap` ×458 · `Hook and Loop` ×406 · `Button` ×317 · `Clip` ×282 · `Elastic` ×269 · `Adjustable` ×98 · `Drawstring` ×83 · `Lobster Clasp` ×76 · `Slip-On` ×67 · `Bifold` ×47 · `Hook and Eye` ×40 · `Magnetic` ×38 · `Elastic Band` ×23 · `Adjustable Ear Straps` ×23 · `Trifold` ×20 · `Tie` ×19 · `Double Ring` ×17 · `No Closure` ×15 · `Adjustable Strap` ×14 · `Fitted` ×13 · `Adjustable Ear Strap` ×12 · `Envelope` ×12 · `Split Ring` ×12 · `Flap` ×11 · `Band` ×10 · `Elastic Strap` ×9 · `Elastic Ear Strap` ×8 · `Screw` ×8 · `Ear Straps` ×7 · `Adjustable Elastic Strap` ×6 · `Adjustable Earhook` ×6 · `Elastic Earrings` ×6 · `C Hook` ×6 · `Adjustable Elastic Buckle` ×5 · `套穿式` ×5 · `Adjustable Ear Hooks` ×5

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×8587 · `2-3 Pack` ×759 · `Bulk (13+)` ×483 · `4-6 Pack` ×344 · `7-12 Pack` ×315

### `hasSpecialFeature` — 130 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Lightweight` ×1408 · `Adjustable` ×611 · `Reusable` ×571 · `Customizable` ×561 · `Anti Fog` ×458 · `Polarized` ×285 · `Abrasion Resistant` ×253 · `Waterproof` ×252 · `Washable` ×251 · `Breathable` ×187

Liste complète : `listes/Amazon_Fashion.txt`.

### `hasReusability` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Reusable` ×5284 · `Single Use` ×655 · `Rechargeable` ×9 · `Reusable and Washable` ×2

### `hasCountryOfOrigin` — 31 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `China` ×2042 · `USA` ×1009 · `Thailand` ×154 · `India` ×119 · `United Kingdom` ×91 · `Italy` ×43 · `Pakistan` ×34 · `Taiwan` ×31 · `Vietnam` ×30 · `Hong Kong` ×22 · `Korea, Republic Of` ×20 · `Canada` ×18 · `Switzerland` ×15 · `Japan` ×15 · `Poland` ×12 · `Bangladesh` ×12 · `Spain` ×11 · `Cambodia` ×11 · `Indonesia` ×11 · `Germany` ×11 · `Mexico` ×10 · `Turkey` ×9 · `Bulgaria` ×8 · `Honduras` ×8 · `Guatemala` ×7 · `Colombia` ×5 · `Israel` ×5 · `Peru` ×5 · `El Salvador` ×5 · `Nepal` ×5 · `Australia` ×5

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×1840

### `hasCareInstruction` — 8 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash` ×542 · `Hand Wash Only` ×410 · `Machine Wash` ×333 · `Dry Cloth Clean` ×88 · `Wipe with Dry Cloth` ×76 · `Wet Wipe Clean` ×31 · `Machine Wash, Tumble Dry` ×12 · `Machine Wash, Wash Cold` ×12

*F6 separateurs* — exemples :

- `Machine Wash, Tumble Dry`
- `Machine Wash, Wash Cold`

### `hasIncludedComponent` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Cover` ×428 · `Strap` ×36

### `hasItemForm` — 56 valeurs distinctes

**Drapeaux : F3 hapax 54%**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Wrap` ×38 · `Foam` ×28 · `Liquid` ×21 · `Gel` ×16 · `Elastic` ×12 · `Bag` ×11 · `Standard Packaging` ×10 · `Ribbon` ×9 · `Cream` ×9 · `Spray` ×7 · `Aerosol` ×5 · `Capsule` ×4 · `Scrunchie` ×4 · `Stick` ×4 · `Wall Calendar` ×4 · `Stripped` ×4 · `Coil` ×3 · `Balm` ×3 · `Gummy` ×2 · `Semi Moist` ×2 · `Bead` ×2 · `Powder` ×2 · `DVD` ×2 · `Sheet` ×2 · `Clip` ×2 · `Wax` ×2 · `Mat` ×1 · `Polarized` ×1 · `Needle` ×1 · `Flakes` ×1 · `Loofah` ×1 · `Clay` ×1 · `Butter` ×1 · `Oil` ×1 · `Stick,Cream,Pencil` ×1 · `Cane` ×1 · `Bar` ×1 · `Lotion` ×1 · `Rubber` ×1 · `Organizer` ×1 · `Bags` ×1 · `Spiral` ×1 · `Bottle` ×1 · `Paste` ×1 · `Ground` ×1 · `Day to Day Calendar` ×1 · `Mask` ×1 · `Tablet` ×1 · `Box` ×1 · `Palette` ×1 · `Pellet` ×1 · `Advent Calendar` ×1 · `Whole` ×1 · `Frustration-Free Packaging` ×1 · `Flaked` ×1 · `CD-ROM` ×1

*F3 hapax* — exemples :

- `Mat`
- `Polarized`
- `Needle`
- `Flakes`
- `Loofah`
- `Clay`
- `Butter`
- `Oil`

### `hasMountingType` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adhesive` ×66 · `Wall Mount` ×50 · `Sewing` ×23 · `Insert Mount` ×14 · `Freestanding` ×14 · `Iron-on` ×9 · `Tabletop` ×7 · `Dovetail Mount` ×7 · `Peel` ×5 · `Clip-in` ×5

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP03-Small` ×61 · `CAP10-Massive` ×31 · `CAP02-Very Small` ×17 · `CAP01-Tiny` ×14 · `CAP09-Extra Large` ×14 · `CAP08-Very Large` ×11 · `CAP07-Large` ×5 · `CAP06-Medium Large` ×3 · `CAP04-Medium Small` ×2 · `CAP05-Medium` ×1

### `hasFinish` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Powder Coated` ×58 · `Polished` ×41 · `Painted` ×9 · `Metal` ×6 · `Matte` ×5

### `hasPowerSource` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Battery Powered` ×35 · `Corded Electric` ×14 · `Solar Powered` ×5

### `hasLoadCategory` — 9 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC01-Ultra Light` ×5 · `LC04-Light Medium` ×4 · `LC10-Very Heavy` ×3 · `LC03-Light` ×3 · `LC02-Very Light` ×2 · `LC05-Medium` ×2 · `LC08-Heavy` ×2 · `LC09-Heavy Plus` ×1 · `LC07-Medium Heavy` ×1

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×6

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×6

### `hasBladeLengthCategory` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL06-Long` ×1 · `BL08-Extra Long` ×1

## Arêtes de taxonomie

Leur sujet est un type de produit, pas un produit.

- `hasSubtype` : 131 arêtes, 131 objets distincts

