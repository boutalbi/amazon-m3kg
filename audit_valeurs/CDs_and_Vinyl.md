# CDs and Vinyl — vocabulaire des relations

29 relations, 5476113 triplets, 239798 valeurs distinctes au total. **10 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 1 608 317 | 550 | 545 | 1% | 0.00 | F1 ouverte |
| `hasMainCategory` | 700 361 | 28 | 31 | 11% | 0.00 | F6 separateurs 10 |
| `hasArtist` | 635 219 | 208 982 | 106854 | 69% | 0.33 | F1 ouverte, F3 hapax 69%, F6 separateurs 54350, F8 casse 27, F11 troncature 19247 |
| `hasBrand` | 616 303 | 16 331 | 27156 | 0% | 0.03 | F1 ouverte, F6 separateurs 411, F9 artefacts 3 |
| `hasRecordLabel` | 591 654 | 13 416 | 6876 | 0% | 0.02 | F1 ouverte, F6 separateurs 315, F9 artefacts 2 |
| `hasPriceRange` | 552 059 | 6 | 9 | 0% | 0.00 | — |
| `hasVolumeCategory` | 431 525 | 15 | 24 | 0% | 0.00 | — |
| `hasCountryOfOrigin` | 104 767 | 29 | 83 | 0% | 0.00 | F6 separateurs 1 |
| `hasGenre` | 92 935 | 49 | 95 | 0% | 0.00 | F6 separateurs 1 |
| `hasReleaseType` | 81 908 | 16 | 43 | 0% | 0.00 | — |
| `hasMediaFormat` | 21 665 | 8 | 9 | 0% | 0.00 | F7 numeriques 1 |
| `hasTargetAudience` | 18 687 | 12 | 5 | 0% | 0.00 | — |
| `hasWeightCategory` | 7 995 | 14 | 3 | 14% | 0.00 | — |
| `hasItemForm` | 5 567 | 276 | 170 | 61% | 0.05 | F1 ouverte, F3 hapax 61%, F6 separateurs 219 |
| `hasEra` | 3 638 | 10 | 19 | 0% | 0.00 | F7 numeriques 10 |
| `hasAvailabilityStatus` | 1 500 | 1 | 1 | 0% | 0.00 | — |
| `hasPackSize` | 706 | 5 | 0 | 0% | 0.01 | — |
| `hasStyle` | 660 | 20 | 56 | 0% | 0.03 | — |
| `hasAgeRange` | 402 | 8 | 1 | 0% | 0.02 | — |
| `hasPowerSource` | 60 | 2 | 2 | 0% | 0.03 | — |
| `hasIncludedComponent` | 53 | 1 | 6 | 0% | 0.02 | — |
| `hasReusability` | 46 | 4 | 1 | 50% | 0.09 | — |
| `hasMountingType` | 27 | 2 | 3 | 0% | 0.07 | — |
| `hasSpecialFeature` | 26 | 3 | 15 | 0% | 0.12 | — |
| `hasCareInstruction` | 13 | 1 | 1 | 0% | 0.08 | — |
| `hasCapacityCategory` | 12 | 5 | 0 | 60% | 0.42 | — |
| `hasClosureType` | 5 | 1 | 1 | 0% | 0.20 | — |
| `hasLoadCategory` | 2 | 2 | 0 | 100% | 1.00 | — |
| `hasBatteryInclusion` | 1 | 1 | 0 | 100% | 1.00 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasCategory` ↔ `hasGenre` | 38 | `Alternative`, `Ambient`, `Bluegrass`, `Blues`, `Celtic`, `Children's Music` |
| `hasCategory` ↔ `hasCountryOfOrigin` | 6 | `Argentina`, `Australia`, `Brazil`, `China`, `Japan`, `Mexico` |
| `hasItemForm` ↔ `hasReleaseType` | 6 | `Box Set`, `Cast Recording`, `Compilation`, `Import`, `Remastered`, `Single` |
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasCategory` ↔ `hasStyle` | 3 | `Christmas`, `Contemporary`, `Religious` |
| `hasCategory` ↔ `hasItemForm` | 2 | `Classical`, `Karaoke` |
| `hasGenre` ↔ `hasItemForm` | 2 | `Classical`, `Karaoke` |
| `hasItemForm` ↔ `hasMediaFormat` | 2 | `Blu-ray`, `DVD` |
| `hasCategory` ↔ `hasMediaFormat` | 1 | `Vinyl` |
| `hasGenre` ↔ `hasReleaseType` | 1 | `Soundtrack` |
| `hasGenre` ↔ `hasStyle` | 1 | `Christmas` |
| `hasItemForm` ↔ `hasPackSize` | 1 | `Single` |
| `hasMainCategory` ↔ `hasTargetAudience` | 1 | `Baby` |
| `hasPackSize` ↔ `hasReleaseType` | 1 | `Single` |
| `hasReusability` ↔ `hasSpecialFeature` | 1 | `Reusable` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasBrand` ↔ `hasRecordLabel` | 13 091 | **583 266** | 589 042 | 587 143 | `CD Baby` 34672/34676 · `Sony` 21513/21517 · `Universal` 12249/12253 · `Imports` 9030/9031 |
| `hasArtist` ↔ `hasBrand` | 3 489 | **25 621** | 161 873 | 105 092 | `Karaoke` 263/192 · `Pink Floyd` 509/146 · `Brainwave Mind Voyages` 143/143 · `100 Hits` 180/131 |
| `hasBrand` ↔ `hasCategory` | 40 | **11 407** | 36 574 | 387 696 | `Imports` 9030/8489 · `Motown` 1339/644 · `Verve` 1758/493 · `Sony` 21513/232 |
| `hasCategory` ↔ `hasRecordLabel` | 35 | **11 001** | 305 589 | 36 170 | `Imports` 8489/9031 · `Motown` 644/1336 · `Verve` 493/1761 · `Sony` 232/21517 |
| `hasArtist` ↔ `hasRecordLabel` | 808 | **5 828** | 12 858 | 85 804 | `100 Hits` 180/129 · `Brainwave Mind Voyages` 143/122 · `Hed Kandi` 125/121 · `Karaoke` 263/103 |
| `hasRecordLabel` ↔ `hasReleaseType` | 2 | **1 274** | 1 525 | 10 906 | `Import` 1522/1271 · `Soundtrack` 3/9635 |

## Le vocabulaire, relation par relation

### `hasCategory` — 550 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Pop` ×122719 · `Classical` ×71355 · `International Music` ×57665 · `Jazz` ×54605 · `Rock` ×52785 · `Alternative` ×48981 · `Indie` ×48760 · `Dance` ×31183 · `Today's Deals in Music` ×29847 · `Country` ×29225

Liste complète : `listes/CDs_and_Vinyl.txt`.

### `hasMainCategory` — 28 valeurs distinctes

**Drapeaux : F6 separateurs 10**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Digital Music` ×690176 · `Movies & TV` ×9049 · `Books` ×593 · `Tools & Home Improvement` ×88 · `Amazon Home` ×78 · `Cell Phones & Accessories` ×51 · `Musical Instruments` ×42 · `All Electronics` ×42 · `Health & Personal Care` ×39 · `Toys & Games` ×35 · `Video Games` ×25 · `Software` ×21 · `Sports & Outdoors` ×21 · `Office Products` ×20 · `All Beauty` ×15 · `Industrial & Scientific` ×13 · `Home Audio & Theater` ×11 · `Grocery` ×10 · `Arts, Crafts & Sewing` ×10 · `Pet Supplies` ×4 · `Baby` ×4 · `Computers` ×4 · `AMAZON FASHION` ×3 · `Camera & Photo` ×2 · `Collectible Coins` ×2 · `Appliances` ×1 · `Entertainment` ×1 · `Automotive` ×1

*F6 separateurs* — exemples :

- `Movies & TV`
- `Cell Phones & Accessories`
- `Tools & Home Improvement`
- `Toys & Games`
- `Health & Personal Care`
- `Home Audio & Theater`
- `Industrial & Scientific`
- `Arts, Crafts & Sewing`

### `hasArtist` — 208 982 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 69%, F6 separateurs 54350, F8 casse 27, F11 troncature 19247**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Elvis Presley` ×1171 · `S.o.u.l` ×1011 · `Original Soundtrack` ×793 · `The Beatles` ×702 · `Made Popular` ×614 · `The Rolling Stones` ×613 · `Miles Davis` ×612 · `Bob Dylan` ×573 · `David Bowie` ×549 · `Frank Sinatra` ×517

Liste complète : `listes/CDs_and_Vinyl.txt`.

*F11 troncature* — exemples :

- `Paul McCartney Wings Paul McCartney's Wings & 0 More`
- `Louis Armstrong & Ella Fitzgerald Ella Fitzgerald Louis Armstrong & 0 More`
- `Bob Dylan The Band Bob Dylan & The Band & 0 More`
- `George Jones George Jones & Tammy Wynette Tammy Wynette & 0 More`
- `Joao Gilberto Stan Getz Astrud Gilberto Stan Getz & Joao Gilberto & 1 More`
- `Eric Burdon Eric Burdon & War War & 0 More`
- `Junior Wells Buddy Guy Buddy Guy & Junior Wells & 0 More`
- `Robert Plant Jimmy Page Page & Plant & 0 More`

*F3 hapax* — exemples :

- `Shrimp City Slim`
- `Groven, Sigmund / Buen, Knut`
- `Toto Bissainthe`
- `John Kander , Fred Ebb , Matt Bogart , Susan Egan & 1 More`
- `McCarty,kathy`
- `Kurt Weill , Center City Brass Quintet`
- `Toni Hustle`
- `Dear Tonight`

*F6 separateurs* — exemples :

- `John Barry , Barry, John`
- `Leonhardt, Gustav`
- `Brooks & Dunn`
- `Groven, Sigmund / Buen, Knut`
- `John Kander , Fred Ebb , Matt Bogart , Susan Egan & 1 More`
- `Kurt Weill , Center City Brass Quintet`
- `Gustav Mahler , Leonard Bernstein , Vienna Philharmonic Orchestra & 0 More`
- `Israel & New Breed`

*F8 casse* — exemples :

- `Saint-Saens / Saint-Saëns`
- `Bela Fleck / Béla Fleck`
- `Royksopp / Röyksopp`
- `Nestor Torres / Néstor Torres`
- `Marcio Faraco / Márcio Faraco`
- `Leon / Léon`
- `Andras Schiff / András Schiff`
- `Shaila Durcal / Shaila Dúrcal`

### `hasBrand` — 16 331 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 411, F9 artefacts 3**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `CD Baby` ×34672 · `Sony` ×21513 · `Universal` ×12249 · `Imports` ×9030 · `EMI` ×8592 · `Sony Legacy` ×7935 · `Warner` ×6516 · `Capitol` ×6393 · `RCA` ×5476 · `Rhino` ×5207

Liste complète : `listes/CDs_and_Vinyl.txt`.

*F6 separateurs* — exemples :

- `LOUD & PROUD RECORDS`
- `Touch & Go Records`
- `Morr Music / M.M`
- `Elektra / Wea`
- `Groovilicious / S.R`
- `Simon & Garfunkel`
- `MOTEMA MUSIC, LLC`
- `Eastgate Music & Art`

*F9 artefacts* — exemples :

- `www.pacificcoastmusic.com`
- `Junkyard Distribution (www.jydist.com)`
- `KMConsolidated, LLC - www.KidMusic.com`

### `hasRecordLabel` — 13 416 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 315, F9 artefacts 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `CD Baby` ×34676 · `Sony` ×21517 · `Universal` ×12253 · `Imports` ×9031 · `EMI` ×8593 · `Sony Legacy` ×7940 · `Warner` ×6512 · `Capitol` ×6402 · `RCA` ×5474 · `Rhino` ×5205

Liste complète : `listes/CDs_and_Vinyl.txt`.

*F6 separateurs* — exemples :

- `LOUD & PROUD RECORDS`
- `Touch & Go Records`
- `Morr Music / M.M`
- `Elektra / Wea`
- `Groovilicious / S.R`
- `MOTEMA MUSIC, LLC`
- `Eastgate Music & Art`
- `Big Stir Records, LLC`

*F9 artefacts* — exemples :

- `www.pacificcoastmusic.com`
- `KMConsolidated, LLC - www.KidMusic.com`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×252116 · `0-10` ×130020 · `25-50` ×100318 · `50-100` ×47207 · `100-250` ×19963 · `250+` ×2435

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S05-Small` ×336886 · `S06-Small Plus` ×34054 · `S07-Small Medium` ×28415 · `S08-Medium` ×15802 · `S04-Very Small` ×9433 · `S09-Medium Plus` ×2356 · `S03-Mini` ×1930 · `S10-Medium Large` ×1559 · `S01-Micro` ×393 · `S02-Tiny` ×253 · `S11-Large` ×198 · `S13-Very Large` ×94 · `S15-Massive` ×92 · `S12-Large Plus` ×58 · `S14-Extra Large` ×2

### `hasCountryOfOrigin` — 29 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `USA` ×72579 · `France` ×11833 · `United Kingdom` ×10508 · `Japan` ×5734 · `Canada` ×1443 · `Germany` ×810 · `Netherlands` ×378 · `Belgium` ×277 · `Spain` ×224 · `Italy` ×217 · `Australia` ×188 · `Austria` ×111 · `Korea, Republic Of` ×82 · `Mexico` ×59 · `Argentina` ×46 · `Switzerland` ×44 · `Czech Republic` ×36 · `Cyprus` ×35 · `Macau` ×34 · `Portugal` ×26 · `Hong Kong` ×22 · `Sweden` ×18 · `Brazil` ×18 · `Grenada` ×15 · `Norway` ×8 · `Hungary` ×7 · `China` ×5 · `Finland` ×5 · `Estonia` ×5

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasGenre` — 49 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Classical` ×17676 · `Christmas` ×11351 · `Soundtrack` ×9799 · `Jazz` ×6695 · `Blues` ×6032 · `Rock` ×5734 · `Soul` ×4778 · `Country` ×3786 · `Musical` ×2739 · `Gospel` ×2632 · `Latin` ×2180 · `Pop` ×1674 · `Opera` ×1559 · `Meditation` ×1215 · `Karaoke` ×1167 · `Folk` ×1143 · `Reggae` ×1141 · `Disco` ×1000 · `Celtic` ×890 · `Metal` ×844 · `Funk` ×814 · `Acoustic` ×814 · `Instrumental` ×804 · `Trance` ×700 · `Bluegrass` ×669 · `Hip-Hop` ×665 · `Children's Music` ×616 · `R&B` ×563 · `Punk` ×470 · `Flamenco` ×333 · `Psychedelic Rock` ×291 · `K-Pop` ×284 · `Electronic` ×231 · `Ska` ×201 · `Ambient` ×188 · `Indie` ×176 · `A Cappella` ×167 · `Techno` ×160 · `Dance` ×143 · `New Age` ×140 · `World` ×131 · `Alternative` ×88 · `House` ×63 · `Drum & Bass` ×55 · `Dubstep` ×48 · `Spoken Word` ×42 · `Synth-Pop` ×24 · `Afrobeat` ×12 · `J-Pop` ×8

*F6 separateurs* — exemples :

- `Drum & Bass`

### `hasReleaseType` — 16 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Compilation` ×34371 · `Live` ×21666 · `Soundtrack` ×9635 · `Tribute` ×2978 · `Single` ×2957 · `Remastered` ×2624 · `EP` ×2272 · `Remix` ×1657 · `Import` ×1271 · `Cast Recording` ×638 · `Box Set` ×567 · `Covers` ×485 · `Bootleg` ×275 · `Deluxe Edition` ×245 · `Special Edition` ×172 · `Demo` ×95

### `hasMediaFormat` — 8 valeurs distinctes

**Drapeaux : F7 numeriques 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Vinyl` ×14285 · `CD` ×3805 · `DVD` ×2869 · `Cassette` ×378 · `Blu-ray` ×222 · `Digital` ×57 · `SACD` ×28 · `8-Track` ×21

*F7 numeriques* — exemples :

- `8-Track`

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Men` ×4618 · `Women` ×3289 · `Kids` ×3264 · `Girls` ×2255 · `Boys` ×2102 · `Baby` ×1855 · `Unisex` ×442 · `Adult` ×293 · `Teen` ×255 · `Pets` ×195 · `Toddler` ×93 · `Seniors` ×26

### `hasWeightCategory` — 14 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W04-Very Light` ×3462 · `W05-Light` ×1908 · `W01-Micro` ×1334 · `W06-Light Plus` ×445 · `W07-Light Medium` ×374 · `W08-Medium` ×196 · `W03-Ultra Light` ×79 · `W09-Medium Plus` ×63 · `W10-Medium Heavy` ×62 · `W02-Feather` ×48 · `W11-Heavy` ×19 · `W12-Heavy Plus` ×3 · `W13-Very Heavy` ×1 · `W14-Ultra Heavy` ×1

### `hasItemForm` — 276 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 61%, F6 separateurs 219**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `NTSC` ×1577 · `Color` ×955 · `DVD` ×853 · `Multiple Formats, Color, NTSC` ×848 · `Import` ×323 · `Color, Dolby, DVD, NTSC` ×104 · `PAL` ×67 · `Multiple Formats, Import, NTSC` ×52 · `Color, NTSC, Multiple Formats` ×48 · `Box Set` ×39

Liste complète : `listes/CDs_and_Vinyl.txt`.

*F3 hapax* — exemples :

- `Dolby, Color, NTSC`
- `Color, Dolby, Digital Sound`
- `Classical, DVD, Import, NTSC`
- `Full Screen, Color, Dolby`
- `Import, Remastered`
- `Import, SACD, Hybrid SACD`
- `Black & White, NTSC, Classical`
- `Full Screen, PAL, Import`

*F6 separateurs* — exemples :

- `Color, NTSC, Dolby, DVD`
- `Dolby, Color, NTSC`
- `Color, Dolby, Digital Sound`
- `NTSC, Multiple Formats, Color`
- `Multiple Formats, Color, NTSC`
- `Classical, DVD, Import, NTSC`
- `Multiple Formats, Import, NTSC`
- `Color, Dolby, NTSC`

### `hasEra` — 10 valeurs distinctes

**Drapeaux : F7 numeriques 10**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `1980s` ×965 · `1960s` ×826 · `1970s` ×817 · `1950s` ×461 · `1990s` ×285 · `1930s` ×102 · `1940s` ×88 · `2020s` ×72 · `2000s` ×17 · `2010s` ×5

*F7 numeriques* — exemples :

- `1970s`
- `1980s`
- `1960s`
- `1930s`
- `1950s`
- `1990s`
- `1940s`
- `2020s`

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×1500

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×590 · `2-3 Pack` ×70 · `4-6 Pack` ×30 · `7-12 Pack` ×8 · `Bulk (13+)` ×8

### `hasStyle` — 20 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Modern` ×292 · `Music` ×110 · `Rectangular` ×90 · `Classic` ×23 · `Religious` ×18 · `Birthday` ×17 · `Round` ×16 · `Love` ×15 · `Vintage` ×14 · `Solid` ×8 · `Letter Print` ×7 · `Christmas` ×7 · `Floral` ×6 · `Irregular` ×6 · `New Year` ×6 · `Square` ×5 · `Oval` ×5 · `Horror` ×5 · `Contemporary` ×5 · `Asian` ×5

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×153 · `School Age` ×84 · `Preschool` ×69 · `Infant` ×50 · `Toddler` ×15 · `Newborn` ×12 · `Teen` ×10 · `Preteen` ×9

### `hasPowerSource` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Battery Powered` ×38 · `Corded Electric` ×22

### `hasIncludedComponent` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Sticker Paper` ×53

### `hasReusability` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single Use` ×42 · `Reusable` ×2 · `Rechargeable` ×1 · `Resuable` ×1

### `hasMountingType` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Wall Mount` ×20 · `Adhesive` ×7

### `hasSpecialFeature` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Lightweight` ×12 · `Portable` ×8 · `Reusable` ×6

### `hasCareInstruction` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash Only` ×13

### `hasCapacityCategory` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP01-Tiny` ×5 · `CAP03-Small` ×4 · `CAP08-Very Large` ×1 · `CAP10-Massive` ×1 · `CAP05-Medium` ×1

### `hasClosureType` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Zipper` ×5

### `hasLoadCategory` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC07-Medium Heavy` ×1 · `LC11-Ultra Heavy` ×1

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×1

