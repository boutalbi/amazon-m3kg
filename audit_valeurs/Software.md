# Software — vocabulaire des relations

20 relations, 792280 triplets, 18092 valeurs distinctes au total. **7 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasApplicationPermission` | 257 136 | 165 | — | 5% | 0.00 | F1 ouverte, F6 separateurs 2 |
| `hasMainCategory` | 87 478 | 8 | 11 | 38% | 0.00 | F6 separateurs 2 |
| `hasPriceRange` | 70 982 | 6 | 3 | 0% | 0.00 | — |
| `hasReleaseYear` | 68 935 | 20 | 43 | 5% | 0.00 | — |
| `hasMinimumOS` | 68 674 | 32 | — | 0% | 0.00 | — |
| `hasSize` | 67 556 | 6 624 | 9988 | 61% | 0.10 | F1 ouverte, F3 hapax 61% |
| `hasBrand` | 60 488 | 5 836 | 8507 | 0% | 0.10 | F1 ouverte, F6 separateurs 305, F9 artefacts 4 |
| `hasCategory` | 48 871 | 293 | 94 | 8% | 0.01 | F1 ouverte |
| `hasDeveloper` | 42 947 | 5 001 | — | 0% | 0.12 | F1 ouverte, F6 separateurs 243, F9 artefacts 4 |
| `hasTargetAudience` | 5 432 | 12 | 3 | 0% | 0.00 | — |
| `hasVolumeCategory` | 4 362 | 15 | 2 | 0% | 0.00 | — |
| `hasLanguage` | 3 710 | 45 | 31 | 56% | 0.01 | F3 hapax 56%, F6 separateurs 34 |
| `hasAvailabilityStatus` | 3 337 | 1 | 1 | 0% | 0.00 | — |
| `hasAgeRange` | 1 519 | 8 | 2 | 0% | 0.01 | — |
| `hasWeightCategory` | 645 | 13 | 1 | 8% | 0.02 | — |
| `hasCountryOfOrigin` | 188 | 3 | 3 | 0% | 0.02 | — |
| `hasMaterial` | 8 | 7 | 16 | 86% | 0.88 | — |
| `hasPackSize` | 7 | 1 | 0 | 0% | 0.14 | — |
| `hasItemForm` | 4 | 1 | 5 | 0% | 0.25 | — |
| `hasReusability` | 1 | 1 | 0 | 100% | 1.00 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasApplicationPermission` ↔ `hasCategory` | 1 | `Internet` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasBrand` ↔ `hasDeveloper` | 4 942 | **42 543** | 43 199 | 42 543 | `PlayHOG` 283/283 · `Developer` 264/258 · `Subsplash Inc` 240/240 · `DifferenceGames LLC` 226/225 |
| `hasBrand` ↔ `hasCategory` | 19 | **2 120** | 3 748 | 3 067 | `Corel` 485/494 · `Intuit` 358/519 · `Microsoft` 290/839 · `The Learning Company` 216/332 |

## Le vocabulaire, relation par relation

### `hasApplicationPermission` — 165 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Open Network Sockets` ×62418 · `Access Information About Networks` ×58546 · `Access Information About Wi-Fi Networks` ×28730 · `Read from External Storage` ×24825 · `Write to External Storage` ×20149 · `Read Only Access to Device State` ×16762 · `Access Fine (e.g., GPS) Location` ×9447 · `Access the Vibration Feature` ×7424 · `FOREGROUND_SERVICE` ×4468 · `Record Audio` ×2072

Liste complète : `listes/Software.txt`.

*F6 separateurs* — exemples :

- `Access Fine (e.g., GPS) Location`
- `Monitor, Modify, or Abort Outgoing Calls`

### `hasMainCategory` — 8 valeurs distinctes

**Drapeaux : F6 separateurs 2**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Appstore for Android` ×68676 · `Software` ×18791 · `Gift Cards` ×4 · `Computers` ×2 · `Home Audio & Theater` ×2 · `Books` ×1 · `AMAZON FASHION` ×1 · `Toys & Games` ×1

*F6 separateurs* — exemples :

- `Home Audio & Theater`
- `Toys & Games`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `0-10` ×68080 · `10-25` ×1194 · `25-50` ×924 · `50-100` ×474 · `100-250` ×221 · `250+` ×89

### `hasReleaseYear` — 20 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `2014` ×12083 · `2015` ×10714 · `2013` ×10622 · `2012` ×7451 · `2016` ×6353 · `2017` ×5144 · `2011` ×4463 · `2018` ×4210 · `2019` ×2590 · `2020` ×2077 · `2021` ×1436 · `2022` ×880 · `2010` ×577 · `2009` ×152 · `2023` ×142 · `2008` ×34 · `2007` ×2 · `2003` ×2 · `2004` ×2 · `2006` ×1

### `hasMinimumOS` — 32 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Android 2.2` ×11553 · `Android 2.3` ×10725 · `Android 2.3.3` ×7855 · `Android 4.1` ×5799 · `Android 4.0` ×4861 · `Android 2.1` ×4357 · `Android 4.0.3` ×3989 · `Android 4.4` ×3896 · `Android 5.0` ×3412 · `Android 1.6` ×2602 · `Android 3.0` ×2073 · `Android 1.5` ×1599 · `Android 5.1` ×1145 · `Android 2.0` ×798 · `Android 2.0.1` ×720 · `Android 4.2` ×691 · `Varies by device` ×583 · `Android 4.3` ×352 · `Android 6.0` ×327 · `Android 3.2` ×248 · `Android 3.1` ×228 · `Android 7.0` ×224 · `Compatible with Android SDK level 1.0` ×129 · `Android 1.0` ×106 · `Android 1.1` ×105 · `Android 7.1` ×93 · `Android 9.0` ×76 · `Android 8.0.0` ×59 · `Android 4.4W` ×33 · `Compatible with Android SDK level -1` ×22 · `Android 8.1.0` ×9 · `Android 10.0` ×5

### `hasSize` — 6 624 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 61%**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `2.8mb` ×1156 · `2.9mb` ×885 · `1.3mb` ×489 · `2.1mb` ×478 · `1.5mb` ×472 · `1.4mb` ×470 · `2.6mb` ×466 · `1.1mb` ×463 · `1.7mb` ×463 · `2.5mb` ×447

Liste complète : `listes/Software.txt`.

*F3 hapax* — exemples :

- `106.5kb`
- `564kb`
- `588.1kb`
- `194.8kb`
- `531.3kb`
- `666.1kb`
- `742.9kb`
- `83.1kb`

### `hasBrand` — 5 836 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 305, F9 artefacts 4**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Microsoft Software` ×680 · `Corel` ×485 · `Encore Software` ×474 · `Topics Entertainment` ×471 · `Intuit, Inc` ×453 · `Symantec` ×379 · `Intuit` ×358 · `Microsoft` ×290 · `PlayHOG` ×283 · `Rosetta Stone` ×267

Liste complète : `listes/Software.txt`.

*F6 separateurs* — exemples :

- `Oceanhouse Media, Inc`
- `Mobifusion, Inc`
- `Robert Bruce and Associates, LLC`
- `JAPAN BABYBUS CO., LTD`
- `MX Media & Entertainment Pte. Ltd`
- `Nuance Communications, Inc`
- `Intuit, Inc`
- `mekalabo, Inc`

*F9 artefacts* — exemples :

- `TEACH &amp; DRAW LIMITED`
- `www.handy-games.com GmbH`
- `www.janesworks.co`
- `www.WhatAClick.com`

### `hasCategory` — 293 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Education` ×2840 · `Reference` ×2716 · `Business` ×2347 · `Office` ×2322 · `Utilities` ×1759 · `Hobbies` ×1639 · `Lifestyle` ×1624 · `Photography` ×1452 · `Graphic Design` ×1452 · `Children's` ×1261

Liste complète : `listes/Software.txt`.

### `hasDeveloper` — 5 001 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 243, F9 artefacts 4**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `PlayHOG` ×283 · `Developer` ×258 · `Subsplash Inc` ×240 · `DifferenceGames LLC` ×225 · `Big Fish Games` ×187 · `Tapps Games` ×185 · `Angelo Gizzi` ×167 · `Witch Apps` ×167 · `Agile Fusion Corp` ×162 · `Lightcast.com` ×150

Liste complète : `listes/Software.txt`.

*F6 separateurs* — exemples :

- `Oceanhouse Media, Inc`
- `Mobifusion, Inc`
- `Robert Bruce and Associates, LLC`
- `JAPAN BABYBUS CO., LTD`
- `MX Media & Entertainment Pte. Ltd`
- `mekalabo, Inc`
- `Barron's Educational Series, Inc`
- `AirKast, Inc`

*F9 artefacts* — exemples :

- `TEACH &amp; DRAW LIMITED`
- `www.handy-games.com GmbH`
- `www.janesworks.co`
- `www.WhatAClick.com`

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Kids` ×2373 · `Girls` ×719 · `Baby` ×641 · `Toddler` ×490 · `Pets` ×368 · `Adult` ×202 · `Men` ×179 · `Boys` ×165 · `Women` ×160 · `Unisex` ×78 · `Teen` ×40 · `Seniors` ×17

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S07-Small Medium` ×1203 · `S06-Small Plus` ×893 · `S08-Medium` ×832 · `S05-Small` ×589 · `S09-Medium Plus` ×340 · `S03-Mini` ×130 · `S02-Tiny` ×123 · `S04-Very Small` ×104 · `S10-Medium Large` ×44 · `S11-Large` ×42 · `S01-Micro` ×24 · `S12-Large Plus` ×14 · `S15-Massive` ×13 · `S13-Very Large` ×8 · `S14-Extra Large` ×3

### `hasLanguage` — 45 valeurs distinctes

**Drapeaux : F3 hapax 56%, F6 separateurs 34**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `English` ×3472 · `English, English` ×51 · `German` ×31 · `Spanish` ×30 · `Multilingual` ×17 · `Italian` ×15 · `French, English` ×14 · `French` ×11 · `English, English, English` ×10 · `English, French, German` ×8 · `English, French, Spanish` ×5 · `English, French, German, Multilingual` ×4 · `English, English, English, English` ×3 · `German, English, French` ×2 · `English, German, Multilingual` ×2 · `English, French, Arabic` ×2 · `Japanese` ×2 · `German, Multilingual` ×2 · `English, German` ×2 · `English, French` ×2 · `English, French, Spanish, German` ×1 · `Portuguese, German, French, Italian, Polish, Russian, Spanish, Czech` ×1 · `French, French` ×1 · `German, Spanish, Italian, English, French` ×1 · `Spanish, Spanish` ×1 · `Turkish` ×1 · `Navaho` ×1 · `Japanese, English` ×1 · `English, Malay` ×1 · `Finnish` ×1 · `English, Vietnamese` ×1 · `English, Navaho` ×1 · `English, Spanish` ×1 · `German, French, Italian, Polish, Portuguese, Russian, Spanish, Czech` ×1 · `English, Afrikaans` ×1 · `Spanish, English` ×1 · `English, Multilingual` ×1 · `German, German` ×1 · `English, Scots` ×1 · `English, French, German, Italian, Portuguese, Spanish, Chinese` ×1 · `German, English` ×1 · `English, French, German, Dutch` ×1 · `English, Arabic` ×1 · `Polish` ×1 · `English, Japanese` ×1

*F3 hapax* — exemples :

- `English, French, Spanish, German`
- `Portuguese, German, French, Italian, Polish, Russian, Spanish, Czech`
- `French, French`
- `German, Spanish, Italian, English, French`
- `Spanish, Spanish`
- `Turkish`
- `Navaho`
- `Japanese, English`

*F6 separateurs* — exemples :

- `French, English`
- `English, French, Spanish`
- `English, French, Spanish, German`
- `English, English`
- `Portuguese, German, French, Italian, Polish, Russian, Spanish, Czech`
- `English, English, English`
- `French, French`
- `German, Spanish, Italian, English, French`

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×3337

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `School Age` ×1067 · `Preteen` ×164 · `Toddler` ×117 · `Preschool` ×58 · `Newborn` ×50 · `Infant` ×23 · `Teen` ×22 · `Adult` ×18

### `hasWeightCategory` — 13 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W04-Very Light` ×162 · `W01-Micro` ×129 · `W07-Light Medium` ×105 · `W05-Light` ×96 · `W06-Light Plus` ×46 · `W03-Ultra Light` ×41 · `W02-Feather` ×19 · `W08-Medium` ×16 · `W09-Medium Plus` ×15 · `W10-Medium Heavy` ×9 · `W11-Heavy` ×4 · `W12-Heavy Plus` ×2 · `W13-Very Heavy` ×1

### `hasCountryOfOrigin` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `USA` ×170 · `Germany` ×13 · `Taiwan` ×5

### `hasMaterial` — 7 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Cotton` ×2 · `Iphone` ×1 · `English-willow` ×1 · `Diamond` ×1 · `Canvas` ×1 · `Linen` ×1 · `Plastic` ×1

### `hasPackSize` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×7

### `hasItemForm` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CD-ROM` ×4

### `hasReusability` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×1

