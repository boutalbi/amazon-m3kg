# Movies and TV — vocabulaire des relations

13 relations, 4200298 triplets, 458688 valeurs distinctes au total. **12 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 987 520 | 823 | 422 | 6% | 0.00 | F1 ouverte |
| `hasActor` | 876 406 | 192 908 | — | 60% | 0.22 | F1 ouverte, F3 hapax 60%, F8 casse 1079 |
| `hasMainCategory` | 383 346 | 29 | 22 | 10% | 0.00 | F6 separateurs 11 |
| `hasLanguage` | 306 669 | 174 | 409 | 20% | 0.00 | F1 ouverte |
| `hasRuntimeCategory` | 272 606 | 5 | — | 0% | 0.00 | — |
| `hasDirector` | 230 993 | 57 508 | — | 57% | 0.25 | F1 ouverte, F3 hapax 57%, F9 artefacts 1, F11 troncature 1 |
| `hasStudio` | 206 979 | 2 874 | — | 5% | 0.01 | F1 ouverte, F6 separateurs 44, F9 artefacts 5 |
| `hasGenre` | 195 297 | 48 | 149 | 4% | 0.00 | F8 casse 18 |
| `hasStore` | 181 820 | 34 126 | — | 86% | 0.19 | F1 ouverte, F3 hapax 86%, F6 separateurs 16511, F9 artefacts 4 |
| `hasContributor` | 169 747 | 76 238 | — | 66% | 0.45 | F1 ouverte, F3 hapax 66% |
| `hasProducer` | 158 239 | 61 635 | — | 66% | 0.39 | F1 ouverte, F3 hapax 66%, F6 separateurs 1381 |
| `hasAudioFormat` | 126 975 | 159 | — | 20% | 0.00 | F1 ouverte |
| `hasWriter` | 103 701 | 32 161 | — | 54% | 0.31 | F1 ouverte, F3 hapax 54%, F9 artefacts 1 |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasCategory` ↔ `hasGenre` | 22 | `Action`, `Adventure`, `Animation`, `Anime`, `Comedy`, `Crime` |
| `hasCategory` ↔ `hasLanguage` | 18 | `Arabic`, `Czech`, `Danish`, `Dutch`, `Finnish`, `French` |
| `hasAudioFormat` ↔ `hasCategory` | 4 | `Canada`, `DTS`, `France`, `India` |
| `hasCategory` ↔ `hasMainCategory` | 2 | `Entertainment`, `Prime Video` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasActor` ↔ `hasContributor` | 12 689 | **69 412** | 385 422 | 78 231 | `Jim Cummings` 194/129 · `Christopher Lee` 489/92 · `Alec Baldwin` 404/91 · `Stephen Tobolowsky` 75/78 |
| `hasDirector` ↔ `hasWriter` | 4 265 | **22 760** | 66 876 | 30 132 | `John Hughes` 112/160 · `Billy Wilder` 158/92 · `Oliver Stone` 153/89 · `George Lucas` 97/83 |
| `hasDirector` ↔ `hasProducer` | 4 350 | **21 664** | 69 678 | 30 709 | `Steven Spielberg` 354/203 · `Roger Corman` 173/121 · `Clint Eastwood` 253/118 · `Ron Howard` 209/103 |
| `hasActor` ↔ `hasDirector` | 4 099 | **21 029** | 99 604 | 50 380 | `Clint Eastwood` 426/253 · `Woody Allen` 158/192 · `Ron Howard` 131/209 · `Orson Welles` 287/118 |
| `hasProducer` ↔ `hasWriter` | 2 995 | **13 474** | 24 118 | 26 346 | `John Hughes` 83/160 · `George Lucas` 65/83 · `Ethan Coen` 64/69 · `Luc Besson` 87/63 |
| `hasActor` ↔ `hasProducer` | 2 386 | **10 441** | 91 652 | 17 998 | `Clint Eastwood` 426/118 · `Ron Howard` 131/103 · `National Geographic` 96/91 · `Vin Diesel` 253/83 |
| `hasContributor` ↔ `hasDirector` | 2 596 | **10 107** | 14 664 | 59 507 | `Frank Oz` 67/84 · `Steven Spielberg` 44/354 · `Richard Attenborough` 43/69 · `Kevin Dunn` 39/59 |
| `hasActor` ↔ `hasWriter` | 2 091 | **9 206** | 53 169 | 15 973 | `Eric Vale` 151/125 · `Rod Serling` 118/81 · `Woody Allen` 158/66 · `Sylvester Stallone` 355/63 |
| `hasContributor` ↔ `hasProducer` | 2 024 | **7 416** | 11 605 | 24 812 | `Steven Spielberg` 44/203 · `Robert de Niro` 65/30 · `John Wayne` 27/26 · `Jerry Bruckheimer` 25/122 |
| `hasCategory` ↔ `hasStudio` | 34 | **6 957** | 169 780 | 15 471 | `BBC` 1969/2180 · `A&E Home Video` 1422/2543 · `HBO` 940/2118 · `PBS` 865/3603 |
| `hasContributor` ↔ `hasWriter` | 1 580 | **5 654** | 8 894 | 16 447 | `Dan Aykroyd` 37/48 · `Stan Lee` 41/30 · `Steve Martin` 29/28 · `Steven Spielberg` 44/25 |
| `hasDirector` ↔ `hasStudio` | 123 | **1 713** | 1 843 | 22 612 | `Sinister Cinema` 350/391 · `The Great Courses` 251/229 · `Paladin Press` 55/154 · `Hal Leonard` 46/492 |

## Le vocabulaire, relation par relation

### `hasCategory` — 823 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Featured Categories` ×119813 · `Genre for Featured Categories` ×104640 · `DVD` ×94976 · `Movies` ×65891 · `Blu-ray` ×51876 · `Drama` ×41884 · `Action` ×32239 · `Studio Specials` ×31738 · `Adventure` ×30688 · `Comedy` ×27348

Liste complète : `listes/Movies_and_TV.txt`.

### `hasActor` — 192 908 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 60%, F8 casse 1079**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `John Wayne` ×912 · `Robert de Niro` ×587 · `Bruce Willis` ×548 · `Michael Caine` ×530 · `Morgan Freeman` ×530 · `Tom Hanks` ×520 · `Nicolas Cage` ×494 · `Christopher Lee` ×489 · `Samuel L. Jackson` ×485 · `Artist Not Provided` ×457

Liste complète : `listes/Movies_and_TV.txt`.

*F3 hapax* — exemples :

- `Marty Wilde`
- `David Alanson`
- `Göran Björkdahl`
- `The Consortium Of Genius`
- `Dimension Thriller Theater`
- `Bridget Megan Clark`
- `John B. Richardson`
- `Dan Peterson`

*F8 casse* — exemples :

- `Patricia Velasquez / Patricia Velásquez`
- `Maria Felix / María Félix`
- `Mitsugoro Bando / Mitsugorô Bandô`
- `Peter Strauss / Peter Strauß`
- `Ximena Sarinana / Ximena Sariñana`
- `Marisa Berenson / Marisa Bérenson`
- `Andy Garcia / Andy García`
- `Rene Pape / René Pape`

### `hasMainCategory` — 29 valeurs distinctes

**Drapeaux : F6 separateurs 11**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Movies & TV` ×359526 · `Prime Video` ×21338 · `Sports & Outdoors` ×1060 · `Books` ×341 · `AMAZON FASHION` ×207 · `Digital Music` ×154 · `Entertainment` ×150 · `Toys & Games` ×115 · `Health & Personal Care` ×78 · `Amazon Home` ×74 · `Video Games` ×60 · `All Electronics` ×59 · `Office Products` ×29 · `Cell Phones & Accessories` ×27 · `Tools & Home Improvement` ×25 · `Computers` ×16 · `Industrial & Scientific` ×15 · `Pet Supplies` ×12 · `Home Audio & Theater` ×11 · `Software` ×9 · `Musical Instruments` ×8 · `Arts, Crafts & Sewing` ×8 · `Grocery` ×7 · `All Beauty` ×6 · `Camera & Photo` ×6 · `GPS & Navigation` ×2 · `Collectible Coins` ×1 · `Baby` ×1 · `Unique Finds` ×1

*F6 separateurs* — exemples :

- `Movies & TV`
- `Sports & Outdoors`
- `Toys & Games`
- `Health & Personal Care`
- `Home Audio & Theater`
- `Tools & Home Improvement`
- `Arts, Crafts & Sewing`
- `Camera & Photo`

### `hasLanguage` — 174 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `English` ×192515 · `French` ×25036 · `Unqualified` ×21599 · `Spanish` ×21214 · `German` ×9554 · `Japanese` ×9329 · `Italian` ×6546 · `None Available` ×3812 · `Mandarin` ×2791 · `Unknown` ×1428

Liste complète : `listes/Movies_and_TV.txt`.

### `hasRuntimeCategory` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Feature Film` ×154656 · `Multi-Part or Season` ×42047 · `Medium-Length` ×41087 · `Extended Feature` ×21509 · `Short Film` ×13307

### `hasDirector` — 57 508 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 57%, F9 artefacts 1, F11 troncature 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Alfred Hitchcock` ×419 · `Steven Spielberg` ×354 · `Sinister Cinema` ×350 · `Michael Curtiz` ×277 · `Ridley Scott` ×271 · `John Ford` ×257 · `Clint Eastwood` ×253 · `The Great Courses` ×251 · `John Huston` ×243 · `Tim Burton` ×220

Liste complète : `listes/Movies_and_TV.txt`.

*F11 troncature* — exemples :

- `And 25 More Credits`

*F3 hapax* — exemples :

- `Aaron Fronk`
- `Kris Roselli`
- `Teo Escamilla`
- `Dylan Wickrama`
- `Michelle Stevenson`
- `Ricky Norris`
- `Eric H. Sheffield`
- `Tricia Lee`

*F9 artefacts* — exemples :

- `Taz Goldstein (www.tazgoldstein.com)`

### `hasStudio` — 2 874 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 44, F9 artefacts 5**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Warner Bros` ×18373 · `20th Century Fox` ×10435 · `Lionsgate` ×10160 · `Walt Disney` ×6819 · `MGM` ×5462 · `Studio Distribution Services` ×3925 · `Shout Factory` ×3774 · `PBS` ×3603 · `Imports` ×3469 · `Anchor Bay` ×2966

Liste complète : `listes/Movies_and_TV.txt`.

*F6 separateurs* — exemples :

- `Alchemy / Millennium`
- `Baker & Taylor (Gn)`
- `Bci / Eclipse`
- `Vidmark / Trimark`
- `TM Books & Video`
- `Unapix / a-Pix Ent`
- `Simon & Schuster`
- `Rounder / Umgd`

*F9 artefacts* — exemples :

- `www.helipress.com`
- `www.celticvideo.com`
- `www.YogaJP.com`
- `www.yumheart.com`
- `www.worldairroutes.com`

### `hasGenre` — 48 valeurs distinctes

**Drapeaux : F8 casse 18**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Drama` ×24737 · `Action` ×20232 · `Comedy` ×18590 · `Adventure` ×17574 · `Family` ×13744 · `Kids` ×12045 · `Thriller` ×10745 · `Horror` ×9740 · `Television` ×8438 · `Special Interests` ×6952 · `Sci-Fi` ×6683 · `Anime` ×6023 · `Romance` ×5855 · `Animation` ×5235 · `Fantasy` ×4920 · `Documentary` ×4162 · `War` ×3638 · `Western` ×3062 · `Musical` ×2816 · `Sports` ×2229 · `Crime` ×2006 · `Music` ×1775 · `Classic` ×1609 · `Foreign` ×1416 · `Faith` ×330 · `Bollywood` ×264 · `ACTION` ×194 · `Historical` ×90 · `Independent` ×54 · `DRAMA` ×35 · `SPORTS` ×17 · `Sci-fi` ×16 · `ADVENTURE` ×14 · `COMEDY` ×13 · `HORROR` ×7 · `ROMANCE` ×5 · `FAMILY` ×5 · `THRILLER` ×4 · `ANIMATION` ×4 · `ANIME` ×3 · `MUSICAL` ×3 · `MUSIC` ×3 · `SCI-FI` ×2 · `CRIME` ×2 · `DOCUMENTARY` ×2 · `WESTERN` ×2 · `FANTASY` ×1 · `LGBT` ×1

*F8 casse* — exemples :

- `MUSIC / Music`
- `ACTION / Action`
- `ADVENTURE / Adventure`
- `HORROR / Horror`
- `COMEDY / Comedy`
- `DRAMA / Drama`
- `THRILLER / Thriller`
- `SCI-FI / Sci-Fi / Sci-fi`

### `hasStore` — 34 126 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 86%, F6 separateurs 16511, F9 artefacts 4**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Format: DVD` ×51290 · `Rated: Unrated Format: DVD` ×17585 · `Rated: NR Format: DVD` ×10837 · `Format: VHS Tape` ×10533 · `Format: Blu-ray` ×6185 · `Rated: Unrated Format: VHS Tape` ×6019 · `Rated: NR Format: VHS Tape` ×4433 · `Rated: Unrated Format: Blu-ray` ×3571 · `Rated: PG Format: DVD` ×2691 · `Various (Actor, Director) Rated: NR Format: DVD` ×1932

Liste complète : `listes/Movies_and_TV.txt`.

*F3 hapax* — exemples :

- `Gurmukh Kaur Khalsa (Actor) Rated: Unrated Format: DVD`
- `Steve Goltz (Director) Format: DVD`
- `Triple H (Actor), Randy Orton (Actor) Rated: NR Format: DVD`
- `Ricky Norris (Director) Rated: Unrated Format: DVD`
- `Barbara Stanwyck (Actor), Robert Ryan (Actor) Format: DVD`
- `Federico Fellini (Actor) Rated: Unrated Format: DVD`
- `Elise Robertson (Director) Rated: NR Format: DVD`
- `Rush Sturges and Tyler Brandt (Actor) Format: DVD`

*F6 separateurs* — exemples :

- `n/a (Actor, Director) Rated: G Format: DVD`
- `Triple H (Actor), Randy Orton (Actor) Rated: NR Format: DVD`
- `(Actor, Director) Rated: NR Format: DVD`
- `Tom Hanks (Actor), David Morse (Actor) Rated: R Format: DVD`
- `Barbara Stanwyck (Actor), Robert Ryan (Actor) Format: DVD`
- `Bill & Gloria Gaither (Actor, Director) Rated: G Format: DVD`
- `Various (Actor, Director) Format: DVD`
- `None (Actor, Director) Rated: NR Format: DVD`

*F9 artefacts* — exemples :

- `www.jitterbal.com (Director) Format: DVD`
- `www.powerhourgame.com (Actor) Rated: Unrated Format: DVD`
- `www.bridgingexpressions.com (Director) Rated: G Format: DVD`
- `www.russiancombat.com`

### `hasContributor` — 76 238 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 66%**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Brian Drummond` ×134 · `Jim Cummings` ×129 · `Christopher Lee` ×92 · `Alec Baldwin` ×91 · `Stephen Tobolowsky` ×78 · `William Shatner` ×75 · `Kent Williams` ×74 · `Jeffrey Tambor` ×72 · `Scott McNeil` ×72 · `Harry Dean Stanton` ×71

Liste complète : `listes/Movies_and_TV.txt`.

*F3 hapax* — exemples :

- `Grant (III)`
- `Michael R. Goldstein`
- `Audrey Gardiner`
- `Beth Phoenix`
- `Evelyn Ellis`
- `Louis Merrill`
- `Demetrius Grosse`
- `Robert Knapp`

### `hasProducer` — 61 635 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 66%, F6 separateurs 1381**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Brian Grazer` ×349 · `Not Specified` ×349 · `Neal Moritz` ×263 · `Eric Fellner` ×262 · `Tim Bevan` ×231 · `Bob Weinstein` ×216 · `Arnon Milchan` ×208 · `Steven Spielberg` ×203 · `Justin Cook` ×203 · `Frank Marshall` ×199

Liste complète : `listes/Movies_and_TV.txt`.

*F3 hapax* — exemples :

- `Graem Luis`
- `Derek Cianfrance`
- `Tracy McGrath`
- `Josh Rothstein`
- `Gaëtan David`
- `André Logie`
- `Bjarte Mørner Tveit`
- `Andreas Rocksén`

*F6 separateurs* — exemples :

- `Solo - Complete Series 1 & 2 - 2-Dvd Set ( Solo - Complete Series One And Two )`
- `Solo - Complete Series 1 & 2 - 2-Dvd Set`
- `Kelsey Doyle & Katie Sugarman`
- `Sight & Sound Theatres`
- `The National Film Board Of Canada & Cbc`
- `Mako Mermaids (Complete Seasons 1 & 2) - 8-Dvd Box Set`
- `Mickybo And Me (UK) ( Jonjo Mickybo ) ( Mickybo & Me )`
- `3 & 4 4-Dvd Set ( Diary Of A. Wimpy Kid / Rodrick Rules / Dog Days / The Lon`

### `hasAudioFormat` — 159 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Dolby Digital 5.1` ×29426 · `Dolby Digital 2.0` ×17457 · `CC` ×17129 · `DTS ES 6.1` ×13125 · `Dolby Digital 2.0 Stereo` ×9069 · `Dolby Digital 2.0 Surround` ×5180 · `DTS 5.1` ×4845 · `Dolby Digital 2.0 Mono` ×4652 · `Dolby Digital 1.0` ×2802 · `DTS-HD Master Audio 5.1` ×2655

Liste complète : `listes/Movies_and_TV.txt`.

### `hasWriter` — 32 161 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 54%, F9 artefacts 1**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Sydney Newman` ×180 · `Ben Hecht` ×164 · `John Hughes` ×160 · `Stephen King` ×140 · `Gene Roddenberry` ×127 · `Andrew Rye` ×126 · `Eric Vale` ×125 · `William Shakespeare` ×117 · `Charles Dickens` ×113 · `David Koepp` ×110

Liste complète : `listes/Movies_and_TV.txt`.

*F3 hapax* — exemples :

- `Steve Goltz`
- `Sionann O'Neill`
- `Andrew Reich`
- `Brian Buckner`
- `Dana Klein`
- `Bruce McDonald`
- `Oscar Schisgall`
- `Marjorie Bowen`

*F9 artefacts* — exemples :

- `Taz Goldstein (www.tazgoldstein.com)`

