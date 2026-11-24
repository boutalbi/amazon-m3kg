# All Beauty — vocabulaire des relations

30 relations, 539305 triplets, 9832 valeurs distinctes au total. **9 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasMainCategory` | 112 566 | 2 | 12 | 0% | 0.00 | — |
| `hasBrand` | 74 074 | 7 472 | 9414 | 0% | 0.10 | F1 ouverte, F6 separateurs 83 |
| `hasSkinType` | 45 771 | 456 | 250 | 60% | 0.01 | F1 ouverte, F3 hapax 60% |
| `hasTargetAudience` | 44 212 | 12 | 7 | 0% | 0.00 | — |
| `hasMaterial` | 44 206 | 547 | 1185 | 49% | 0.01 | F1 ouverte |
| `hasItemForm` | 34 269 | 375 | 432 | 53% | 0.01 | F1 ouverte, F3 hapax 53%, F6 separateurs 6 |
| `hasPackSize` | 34 098 | 5 | 3 | 0% | 0.00 | — |
| `hasVolumeCategory` | 23 354 | 15 | 5 | 0% | 0.00 | — |
| `hasAgeRange` | 23 123 | 8 | 8 | 0% | 0.00 | — |
| `hasSpecialFeature` | 18 214 | 328 | 395 | 1% | 0.02 | F1 ouverte |
| `hasPriceRange` | 17 702 | 6 | 2 | 0% | 0.00 | — |
| `hasStyle` | 15 045 | 151 | 267 | 0% | 0.01 | F1 ouverte, F7 numeriques 13 |
| `hasColor` | 11 509 | 50 | 167 | 0% | 0.00 | — |
| `hasCapacityCategory` | 8 496 | 10 | 12 | 0% | 0.00 | — |
| `hasFinish` | 7 270 | 30 | 68 | 0% | 0.00 | — |
| `hasWeightCategory` | 7 214 | 15 | 3 | 0% | 0.00 | — |
| `hasScent` | 6 906 | 266 | 637 | 0% | 0.04 | F1 ouverte, F6 separateurs 46 |
| `hasMountingType` | 6 511 | 22 | 51 | 0% | 0.00 | F6 separateurs 1 |
| `hasPowerSource` | 1 618 | 3 | 11 | 0% | 0.00 | — |
| `hasReusability` | 686 | 3 | 4 | 33% | 0.00 | — |
| `hasCountryOfOrigin` | 653 | 13 | 6 | 0% | 0.02 | F6 separateurs 1 |
| `hasIncludedComponent` | 589 | 12 | 22 | 0% | 0.02 | — |
| `hasAvailabilityStatus` | 445 | 1 | 0 | 0% | 0.00 | — |
| `hasCareInstruction` | 345 | 4 | 4 | 0% | 0.01 | — |
| `hasClosureType` | 314 | 9 | 8 | 0% | 0.03 | — |
| `hasRatingLevel` | 47 | 4 | — | 0% | 0.09 | — |
| `hasPopularity` | 47 | 3 | — | 33% | 0.06 | — |
| `hasLoadCategory` | 11 | 7 | 1 | 43% | 0.64 | — |
| `hasBatteryRequirement` | 8 | 1 | 0 | 0% | 0.12 | — |
| `hasBladeLengthCategory` | 2 | 2 | 1 | 100% | 1.00 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasMaterial` ↔ `hasSpecialFeature` | 25 | `Acne`, `Antibacterial`, `Antioxidant`, `Biodegradable`, `Cruelty Free`, `Disposable` |
| `hasSkinType` ↔ `hasSpecialFeature` | 20 | `Acne`, `Adjustable`, `All Hair Types`, `Body`, `Curling`, `Curly` |
| `hasMaterial` ↔ `hasScent` | 20 | `Aloe Vera`, `Amber`, `Black`, `Cotton`, `Flower`, `Fragrance Free` |
| `hasItemForm` ↔ `hasMaterial` | 17 | `Bulk`, `Clay`, `Elastic`, `Foam`, `Foil`, `Gel` |
| `hasMaterial` ↔ `hasSkinType` | 16 | `Acne`, `All`, `Cork`, `Faux`, `Human`, `Human Hair` |
| `hasItemForm` ↔ `hasSpecialFeature` | 13 | `Cleanser`, `Comb`, `Conditioner`, `Glow`, `Hydrating`, `Lip` |
| `hasMaterial` ↔ `hasStyle` | 13 | `Adhesive`, `Animal`, `Diamond`, `Flower`, `Human Hair Wigs`, `Japanese` |
| `hasSkinType` ↔ `hasStyle` | 12 | `African`, `Braided`, `Cosplay`, `Curly`, `Fashion`, `Flat` |
| `hasSpecialFeature` ↔ `hasStyle` | 11 | `Comb`, `Compact`, `Curly`, `Durable`, `Natural`, `Party` |
| `hasItemForm` ↔ `hasStyle` | 9 | `Bow`, `Butterfly`, `Comb`, `Glove`, `Leaf`, `Oval` |
| `hasItemForm` ↔ `hasSkinType` | 8 | `Hair Removal Cream`, `Loose`, `Oil`, `Shampoo`, `Straight`, `Volume` |
| `hasFinish` ↔ `hasItemForm` | 7 | `Cream`, `Creme`, `Glossy`, `Lustre`, `Matte`, `Oil` |
| `hasFinish` ↔ `hasMaterial` | 7 | `Glitter`, `Matte`, `Natural`, `Opaque`, `Pearl`, `Shimmery` |
| `hasScent` ↔ `hasSpecialFeature` | 7 | `Clean`, `Exfoliating`, `Hydrating`, `Moisturizing`, `Natural`, `Peel Off` |
| `hasColor` ↔ `hasMaterial` | 7 | `Amber`, `Black`, `Gold`, `Natural`, `Pink`, `Silver` |
| `hasColor` ↔ `hasScent` | 7 | `Amber`, `Black`, `Blue`, `Natural`, `Orange`, `Pink` |
| `hasColor` ↔ `hasSkinType` | 5 | `Deep`, `Fair`, `Grey`, `Light`, `Natural` |
| `hasColor` ↔ `hasStyle` | 5 | `3 Bundle`, `Closure`, `Colorful`, `Natural`, `Silver` |
| `hasScent` ↔ `hasStyle` | 5 | `Almond`, `Floral`, `Flower`, `Natural`, `Rustic` |
| `hasFinish` ↔ `hasSpecialFeature` | 4 | `Glitter`, `Matte`, `Natural`, `Radiant` |
| `hasItemForm` ↔ `hasScent` | 4 | `Hydrating`, `Mask`, `Milk`, `Sheet` |
| `hasFinish` ↔ `hasSkinType` | 3 | `Natural`, `Oil`, `Textured` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasSkinType` ↔ `hasTargetAudience` | 3 | `Adult`, `Baby`, `Kids` |
| `hasScent` ↔ `hasSkinType` | 3 | `Natural`, `Regular`, `Sage` |

## Le vocabulaire, relation par relation

### `hasMainCategory` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `All Beauty` ×112111 · `Premium Beauty` ×455

### `hasBrand` — 7 472 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 83**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Bath & Body Works` ×471 · `WILLBOND` ×388 · `Hairro` ×381 · `AVON` ×371 · `S-noilite` ×340 · `KISS` ×245 · `Maitys` ×244 · `Sunny Hair` ×242 · `Boao` ×208 · `Patelai` ×204

Liste complète : `listes/All_Beauty.txt`.

*F6 separateurs* — exemples :

- `Bath & Body Works`
- `J & H VARIETY PERFUME`
- `Asquith & Somerset`
- `Tru Fragrance & Beauty`
- `Saints & Sinners`
- `Tiffany & Co`
- `Soap & Glory`
- `Glam & Glits`

### `hasSkinType` — 456 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 60%**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `All` ×12269 · `Straight` ×7726 · `Curly` ×6496 · `Wavy` ×6375 · `Dry` ×3243 · `Sensitive` ×2093 · `Oily` ×708 · `Kinky` ×599 · `Acne Prone` ×581 · `Normal` ×488

Liste complète : `listes/All_Beauty.txt`.

*F3 hapax* — exemples :

- `Sequedad`
- `Sage`
- `Pineapple Style`
- `正常的`
- `Curled:you`
- `Style`
- `Length`
- `This Is a Peach Wood Waxed Wooden Comb`

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Women` ×22873 · `Girls` ×7399 · `Men` ×5123 · `Baby` ×2925 · `Unisex` ×1734 · `Kids` ×1611 · `Adult` ×1052 · `Pets` ×763 · `Teen` ×286 · `Toddler` ×235 · `Boys` ×167 · `Seniors` ×44

### `hasMaterial` — 547 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Human Hair` ×8817 · `Synthetic` ×5072 · `Plastic` ×5039 · `Natural` ×3454 · `Metal` ×2888 · `Rubber` ×1790 · `Cotton` ×1327 · `Human` ×1171 · `Silk` ×902 · `Faux Mink` ×836

Liste complète : `listes/All_Beauty.txt`.

### `hasItemForm` — 375 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 53%, F6 separateurs 6**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Cream` ×4548 · `Liquid` ×3898 · `Gel` ×3661 · `Powder` ×1953 · `Spray` ×1946 · `Oil` ×1867 · `Pair` ×1820 · `Bar` ×1373 · `Lotion` ×1144 · `Pencil` ×999

Liste complète : `listes/All_Beauty.txt`.

*F3 hapax* — exemples :

- `Wet`
- `Under Eye Patch`
- `Pulverized`
- `Lotion,Cream,Sheets`
- `Pac`
- `Cream,Cream Mask`
- `Tense`
- `Matte`

*F6 separateurs* — exemples :

- `Bar, Oil, Butter, Lotions`
- `Individual, Found in Image`
- `Liquid, Found in Image`
- `Found in Image, Pair`
- `Lotion, Cream`
- `Bar, Soap`

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×19340 · `2-3 Pack` ×4970 · `4-6 Pack` ×3623 · `Bulk (13+)` ×3283 · `7-12 Pack` ×2882

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S06-Small Plus` ×4385 · `S05-Small` ×4145 · `S07-Small Medium` ×3481 · `S08-Medium` ×3246 · `S04-Very Small` ×1970 · `S09-Medium Plus` ×1576 · `S03-Mini` ×1558 · `S02-Tiny` ×918 · `S10-Medium Large` ×763 · `S01-Micro` ×631 · `S11-Large` ×332 · `S12-Large Plus` ×112 · `S13-Very Large` ×103 · `S15-Massive` ×98 · `S14-Extra Large` ×36

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×21310 · `School Age` ×1226 · `Infant` ×407 · `Teen` ×62 · `Toddler` ×48 · `Newborn` ×27 · `Preschool` ×25 · `Preteen` ×18

### `hasSpecialFeature` — 328 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Long Lasting` ×1461 · `Waterproof` ×1033 · `Glueless` ×1033 · `Heat Resistant` ×987 · `Moisturizing` ×967 · `Travel Size` ×752 · `Hydrating` ×746 · `Smoothening` ×471 · `Softening` ×460 · `Matte` ×347

Liste complète : `listes/All_Beauty.txt`.

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×7455 · `0-10` ×4815 · `25-50` ×3692 · `50-100` ×1236 · `100-250` ×410 · `250+` ×94

### `hasStyle` — 151 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 13**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Modern` ×5837 · `French` ×1222 · `Oblong` ×799 · `Wedding` ×514 · `Straight` ×494 · `Solid` ×431 · `Birthday` ×414 · `Round` ×307 · `Floral` ×273 · `Compact` ×254

Liste complète : `listes/All_Beauty.txt`.

*F7 numeriques* — exemples :

- `3 Bundle`
- `1 Bundle`
- `3 Bundles`
- `4 Bundle`
- `12`
- `14`
- `20`
- `22`

### `hasColor` — 50 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Black` ×2752 · `Pink` ×1039 · `Brown` ×1016 · `Blue` ×867 · `White` ×860 · `Gold` ×562 · `Red` ×539 · `Natural` ×496 · `Green` ×456 · `Silver` ×451 · `Multicolor` ×403 · `Clear` ×371 · `Purple` ×359 · `Grey` ×283 · `Yellow` ×270 · `Orange` ×217 · `Colorful` ×74 · `Blonde` ×32 · `Stainless Steel` ×32 · `Honey Blonde` ×30 · `1b` ×28 · `Bleach Blonde` ×28 · `Ash Blonde` ×27 · `Random` ×26 · `All Hair Colors` ×26 · `Sky` ×23 · `Pastel` ×21 · `Tortoise Shell` ×21 · `Classic Colors` ×19 · `3 Bundle` ×17 · `Blond` ×16 · `Light` ×10 · `Brunette` ×10 · `Natural Color` ×10 · `Friends` ×10 · `Dark Blonde` ×9 · `Closure` ×9 · `Fair` ×8 · `Ombre Blonde` ×8 · `Light Blonde` ×8 · `As Shown` ×7 · `Flame` ×7 · `Mixed Colors` ×7 · `Amber` ×7 · `T1b` ×7 · `Bright` ×7 · `Caramel` ×7 · `#4` ×6 · `Deep` ×6 · `Neutral` ×5

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP01-Tiny` ×5377 · `CAP02-Very Small` ×2113 · `CAP03-Small` ×780 · `CAP05-Medium` ×102 · `CAP04-Medium Small` ×60 · `CAP06-Medium Large` ×22 · `CAP08-Very Large` ×20 · `CAP07-Large` ×9 · `CAP09-Extra Large` ×8 · `CAP10-Massive` ×5

### `hasFinish` — 30 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Matte` ×1776 · `Glossy` ×1382 · `Shimmery` ×1265 · `Natural` ×981 · `Metallic` ×358 · `Cream` ×292 · `Sheer` ×233 · `Velvet` ×175 · `Satin` ×160 · `Creme` ×120 · `Radiant` ×79 · `Glitter` ×79 · `Luminous` ×67 · `Semi-matte` ×60 · `Polished` ×39 · `Pearl` ×36 · `High-glossy` ×23 · `Dewy` ×19 · `Frosted` ×18 · `Powder Coated` ×16 · `Holographic` ×14 · `Opaque` ×12 · `Brushed` ×12 · `Textured` ×11 · `Painted` ×11 · `Shimmer,natural` ×8 · `Oil` ×8 · `Lustre` ×6 · `High Shine` ×5 · `Translucent` ×5

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W04-Very Light` ×1288 · `W05-Light` ×1197 · `W01-Micro` ×957 · `W03-Ultra Light` ×955 · `W06-Light Plus` ×848 · `W07-Light Medium` ×637 · `W02-Feather` ×601 · `W08-Medium` ×216 · `W09-Medium Plus` ×203 · `W10-Medium Heavy` ×104 · `W11-Heavy` ×95 · `W12-Heavy Plus` ×50 · `W13-Very Heavy` ×26 · `W14-Ultra Heavy` ×20 · `W15-Extreme` ×17

### `hasScent` — 266 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 46**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Unscented` ×757 · `Coconut` ×493 · `Aloe` ×485 · `Fresh` ×384 · `Lavender` ×320 · `Rose` ×278 · `Aloe Vera` ×250 · `Citrus` ×179 · `Vanilla` ×165 · `Green Tea` ×157

Liste complète : `listes/All_Beauty.txt`.

*F6 separateurs* — exemples :

- `Mint, Rosemary`
- `Citrus, Mint`
- `Mint, Coconut`
- `Lime, Coconut`
- `Coconut, Aloe Vera`
- `Lavender, Almond, Rose`
- `Mint, Tea Tree`
- `Fresh, Unscented`

### `hasMountingType` — 22 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Eyelash Glue` ×1652 · `Sew-in` ×1309 · `Weave` ×1115 · `Clip-in` ×732 · `Tape-in` ×373 · `Clip` ×287 · `Tape` ×204 · `Fusion` ×184 · `Adhesive` ×168 · `Tabletop Mount` ×135 · `Halo` ×93 · `Glue-in` ×64 · `Wall Mount` ×63 · `Microlink` ×43 · `Tweezers` ×27 · `Magnet` ×19 · `Tabletop` ×11 · `Floor Mount` ×8 · `Eyelash Extensions` ×7 · `Stick` ×6 · `Countertop Mount, Tabletop Mount` ×6 · `Water Transfer` ×5

*F6 separateurs* — exemples :

- `Countertop Mount, Tabletop Mount`

### `hasPowerSource` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Corded Electric` ×656 · `Battery Powered` ×612 · `Manual` ×350

### `hasReusability` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×477 · `Reusable` ×208 · `Rechargeable` ×1

### `hasCountryOfOrigin` — 13 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `USA` ×301 · `China` ×171 · `France` ×25 · `Netherlands` ×23 · `Korea, Republic Of` ×22 · `Germany` ×19 · `United Kingdom` ×19 · `South Korea` ×15 · `Canada` ×15 · `United Arab Emirates` ×12 · `Italy` ×12 · `Japan` ×12 · `New Zealand` ×7

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasIncludedComponent` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Charger` ×121 · `Battery` ×91 · `Cleaning Brush` ×87 · `Attachment` ×61 · `Nail File` ×44 · `Glitter` ×32 · `Scissors` ×28 · `Nail Brush` ×28 · `Clipper` ×26 · `Top Coat` ×26 · `Protective Cap` ×23 · `Dip Powder` ×22

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×445

### `hasCareInstruction` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash Only` ×198 · `Wash with Warm Water` ×101 · `Machine Wash` ×28 · `Hand Wash` ×18

### `hasClosureType` — 9 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Ear Loop` ×131 · `Pull On` ×49 · `Zipper` ×46 · `Screw` ×34 · `Buckle` ×22 · `Snap` ×11 · `Claw` ×8 · `Button` ×8 · `Adjustable` ×5

### `hasRatingLevel` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Average (3-3.9)` ×24 · `Low (<3)` ×9 · `Good (4-4.4)` ×8 · `Excellent (4.5+)` ×6

### `hasPopularity` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Niche (<10)` ×29 · `Low (10-99)` ×17 · `Medium (100-999)` ×1

### `hasLoadCategory` — 7 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC09-Heavy Plus` ×2 · `LC02-Very Light` ×2 · `LC01-Ultra Light` ×2 · `LC11-Ultra Heavy` ×2 · `LC06-Medium Plus` ×1 · `LC08-Heavy` ×1 · `LC04-Light Medium` ×1

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×8

### `hasBladeLengthCategory` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL08-Extra Long` ×1 · `BL04-Medium Short` ×1

