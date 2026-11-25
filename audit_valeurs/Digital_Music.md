# Digital Music — vocabulaire des relations

23 relations, 260078 triplets, 33863 valeurs distinctes au total. **8 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasMainCategory` | 70 463 | 1 | 10 | 0% | 0.00 | — |
| `hasArtist` | 50 141 | 30 021 | 58714 | 82% | 0.60 | F1 ouverte, F3 hapax 82%, F4 quasi-identifiant 0.60, F6 separateurs 5181, F11 troncature 1459 |
| `hasPriceRange` | 40 088 | 6 | 2 | 0% | 0.00 | — |
| `hasBrand` | 27 606 | 2 384 | 5747 | 0% | 0.09 | F1 ouverte, F6 separateurs 42 |
| `hasRecordLabel` | 20 151 | 1 269 | 2476 | 0% | 0.06 | F1 ouverte, F6 separateurs 18 |
| `hasMediaFormat` | 15 512 | 8 | 7 | 0% | 0.00 | F7 numeriques 1 |
| `hasReleaseType` | 11 501 | 16 | 6 | 0% | 0.00 | — |
| `hasGenre` | 9 106 | 49 | 13 | 0% | 0.01 | F6 separateurs 1 |
| `hasVolumeCategory` | 7 171 | 14 | 3 | 0% | 0.00 | — |
| `hasTargetAudience` | 2 727 | 12 | 2 | 0% | 0.00 | — |
| `hasCountryOfOrigin` | 2 302 | 17 | 11 | 0% | 0.01 | F6 separateurs 1 |
| `hasWeightCategory` | 1 965 | 14 | 2 | 7% | 0.01 | — |
| `hasEra` | 618 | 8 | 4 | 0% | 0.01 | F7 numeriques 8 |
| `hasStyle` | 232 | 2 | 33 | 0% | 0.01 | — |
| `hasIncludedComponent` | 144 | 2 | 11 | 0% | 0.01 | — |
| `hasPackSize` | 124 | 3 | 0 | 0% | 0.02 | — |
| `hasAvailabilityStatus` | 124 | 1 | 0 | 0% | 0.01 | — |
| `hasAgeRange` | 42 | 8 | 0 | 12% | 0.19 | — |
| `hasItemForm` | 30 | 15 | 12 | 67% | 0.50 | F6 separateurs 5 |
| `hasSpecialFeature` | 15 | 2 | 11 | 0% | 0.13 | — |
| `hasCategory` | 13 | 8 | 2 | 62% | 0.62 | — |
| `hasCapacityCategory` | 2 | 2 | 0 | 100% | 1.00 | — |
| `hasBatteryRequirement` | 1 | 1 | 0 | 100% | 1.00 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasAgeRange` ↔ `hasTargetAudience` | 3 | `Adult`, `Teen`, `Toddler` |
| `hasCategory` ↔ `hasGenre` | 2 | `Country`, `Rock` |
| `hasItemForm` ↔ `hasReleaseType` | 2 | `Box Set`, `Import` |
| `hasGenre` ↔ `hasReleaseType` | 1 | `Soundtrack` |
| `hasItemForm` ↔ `hasMediaFormat` | 1 | `DVD` |
| `hasMediaFormat` ↔ `hasSpecialFeature` | 1 | `CD` |
| `hasPackSize` ↔ `hasReleaseType` | 1 | `Single` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasBrand` ↔ `hasRecordLabel` | 1 221 | **19 410** | 19 845 | 19 484 | `Sony` 594/592 · `Import` 576/576 · `Columbia` 467/467 · `CD Baby` 432/433 |
| `hasArtist` ↔ `hasBrand` | 1 058 | **6 460** | 12 312 | 7 045 | `The Beatles` 301/150 · `Time Life` 114/390 · `Reader's Digest` 113/140 · `Pink Floyd` 136/71 |

## Le vocabulaire, relation par relation

### `hasMainCategory` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Digital Music` ×70463

### `hasArtist` — 30 021 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 82%, F4 quasi-identifiant 0.60, F6 separateurs 5181, F11 troncature 1459**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `The Beatles` ×301 · `Elvis Presley` ×194 · `Pink Floyd` ×136 · `Stray Kids` ×115 · `Time Life` ×114 · `Reader's Digest` ×113 · `Grateful Dead` ×102 · `The Rolling Stones` ×97 · `Twice` ×90 · `Monsta X.` ×85

Liste complète : `listes/Digital_Music.txt`.

*F11 troncature* — exemples :

- `Paul McCartney Wings Paul McCartney's Wings & 0 More`
- `Deepak Chopra , Oprah Winfrey , The Chopra Center & 0 More`
- `Exo Cbx , Cbx , Chen , Xiumin , Baekhyun & 2 More`
- `Bev Bos , Tom Hunter , Michael Leeman & 0 More`
- `Koji Kondo , Akito Nakamura , Kozue Ishikawa , Minako Hamano & 1 More`
- `Bill Martin Jr. , Michael Sampson , Lois Ehlert , John Archambault & 1 More`
- `Robert Plant Jimmy Page Page & Plant & 0 More`
- `Hildegard von Bingen Richard Souther Emily van Evera & 0 More`

*F3 hapax* — exemples :

- `Rob Wasserman`
- `Guitar Escape , Steve Middleton , Chris Spheeris , Paul Voudouris & 1 More`
- `Los Cardenales del Exito`
- `Fastway`
- `Vienna Art Orchestra`
- `Lorrie Morgan`
- `House Red`
- `David Byron`

*F6 separateurs* — exemples :

- `Guitar Escape , Steve Middleton , Chris Spheeris , Paul Voudouris & 1 More`
- `Anton Rubinstein , Dmitri Kabalevsky , Robert Preston, Pianist & 0 More`
- `Praise & Worship`
- `Sinners & Saints The Sinners`
- `Surie Levilev , Morah Music`
- `Rene & Sabor!`
- `Nathan Paul , Heidi Chapman`
- `Banda Zeta, Zeta, Zeta Banda`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×13764 · `25-50` ×10580 · `0-10` ×7933 · `50-100` ×4830 · `100-250` ×2690 · `250+` ×291

### `hasBrand` — 2 384 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 42**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Sony` ×594 · `Import` ×576 · `Columbia` ×467 · `CD Baby` ×432 · `RCA` ×414 · `Universal` ×397 · `EMI` ×393 · `Time Life` ×390 · `Various` ×313 · `International` ×292

Liste complète : `listes/Digital_Music.txt`.

*F6 separateurs* — exemples :

- `Phantom Sound & Vision`
- `Tom Petty Tom Petty & the Heartbreakers`
- `Eastgate Music & Art`
- `Simon & Schuster Audio`
- `Video Music, Inc`
- `Presley, Elvis`
- `Harmony & Melody Studio Inc`
- `Randolf Productions, Inc`

### `hasRecordLabel` — 1 269 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 18**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Sony` ×592 · `Import` ×576 · `Columbia` ×467 · `CD Baby` ×433 · `RCA` ×414 · `Universal` ×397 · `EMI` ×392 · `Time Life` ×385 · `International` ×290 · `AVEX` ×288

Liste complète : `listes/Digital_Music.txt`.

*F6 separateurs* — exemples :

- `Phantom Sound & Vision`
- `Eastgate Music & Art`
- `Simon & Schuster Audio`
- `Video Music, Inc`
- `Presley, Elvis`
- `Harmony & Melody Studio Inc`
- `Randolf Productions, Inc`
- `Laugh.Com, Inc`

### `hasMediaFormat` — 8 valeurs distinctes

**Drapeaux : F7 numeriques 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CD` ×9636 · `Vinyl` ×4031 · `DVD` ×1203 · `Cassette` ×279 · `SACD` ×144 · `Digital` ×131 · `Blu-ray` ×53 · `8-Track` ×35

*F7 numeriques* — exemples :

- `8-Track`

### `hasReleaseType` — 16 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Compilation` ×3877 · `Live` ×2520 · `EP` ×1117 · `Single` ×960 · `Import` ×730 · `Box Set` ×544 · `Remastered` ×483 · `Deluxe Edition` ×323 · `Covers` ×304 · `Tribute` ×208 · `Remix` ×173 · `Special Edition` ×102 · `Cast Recording` ×82 · `Soundtrack` ×32 · `Bootleg` ×26 · `Demo` ×20

### `hasGenre` — 49 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Classical` ×1759 · `K-Pop` ×898 · `Christmas` ×847 · `Rock` ×745 · `Jazz` ×625 · `Soul` ×543 · `Country` ×465 · `Gospel` ×443 · `Blues` ×401 · `Musical` ×311 · `Meditation` ×205 · `Pop` ×202 · `Instrumental` ×157 · `Latin` ×154 · `Opera` ×148 · `Folk` ×132 · `Spoken Word` ×102 · `Celtic` ×98 · `Acoustic` ×97 · `Metal` ×97 · `Disco` ×92 · `Funk` ×65 · `Reggae` ×61 · `R&B` ×47 · `A Cappella` ×39 · `Soundtrack` ×33 · `Trance` ×33 · `Flamenco` ×31 · `Children's Music` ×31 · `Hip-Hop` ×29 · `Bluegrass` ×27 · `Ambient` ×26 · `Indie` ×26 · `Punk` ×23 · `Electronic` ×20 · `Psychedelic Rock` ×19 · `Dance` ×15 · `World` ×11 · `New Age` ×9 · `Ska` ×8 · `J-Pop` ×7 · `Techno` ×6 · `Karaoke` ×4 · `Dubstep` ×3 · `Alternative` ×3 · `House` ×3 · `Afrobeat` ×2 · `Drum & Bass` ×2 · `Synth-Pop` ×2

*F6 separateurs* — exemples :

- `Drum & Bass`

### `hasVolumeCategory` — 14 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S05-Small` ×4794 · `S06-Small Plus` ×760 · `S07-Small Medium` ×602 · `S10-Medium Large` ×422 · `S08-Medium` ×185 · `S04-Very Small` ×180 · `S09-Medium Plus` ×89 · `S03-Mini` ×46 · `S01-Micro` ×36 · `S02-Tiny` ×19 · `S11-Large` ×19 · `S13-Very Large` ×9 · `S15-Massive` ×5 · `S12-Large Plus` ×5

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Kids` ×611 · `Men` ×535 · `Women` ×467 · `Boys` ×357 · `Girls` ×355 · `Baby` ×234 · `Teen` ×50 · `Unisex` ×39 · `Pets` ×32 · `Adult` ×28 · `Seniors` ×10 · `Toddler` ×9

### `hasCountryOfOrigin` — 17 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `United Kingdom` ×586 · `France` ×572 · `Japan` ×475 · `USA` ×346 · `Korea, Republic Of` ×101 · `Cyprus` ×73 · `Germany` ×33 · `Mexico` ×25 · `Australia` ×21 · `Canada` ×14 · `Netherlands` ×13 · `Spain` ×10 · `Italy` ×9 · `Sweden` ×7 · `Hungary` ×6 · `Czech Republic` ×6 · `Argentina` ×5

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasWeightCategory` — 14 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W01-Micro` ×709 · `W04-Very Light` ×518 · `W05-Light` ×336 · `W07-Light Medium` ×153 · `W06-Light Plus` ×143 · `W03-Ultra Light` ×40 · `W08-Medium` ×24 · `W02-Feather` ×17 · `W09-Medium Plus` ×14 · `W13-Very Heavy` ×4 · `W12-Heavy Plus` ×2 · `W11-Heavy` ×2 · `W10-Medium Heavy` ×2 · `W14-Ultra Heavy` ×1

### `hasEra` — 8 valeurs distinctes

**Drapeaux : F7 numeriques 8**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `1970s` ×170 · `1960s` ×158 · `1980s` ×111 · `1950s` ×90 · `1940s` ×32 · `1990s` ×30 · `1930s` ×15 · `2020s` ×12

*F7 numeriques* — exemples :

- `1980s`
- `1960s`
- `1950s`
- `1970s`
- `2020s`
- `1930s`
- `1940s`
- `1990s`

### `hasStyle` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Modern` ×225 · `Rectangular` ×7

### `hasIncludedComponent` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Sticker Paper` ×121 · `Lyric Card` ×23

### `hasPackSize` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×117 · `2-3 Pack` ×4 · `4-6 Pack` ×3

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×124

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×12 · `School Age` ×9 · `Preschool` ×6 · `Infant` ×5 · `Toddler` ×3 · `Teen` ×3 · `Newborn` ×3 · `Preteen` ×1

### `hasItemForm` — 15 valeurs distinctes

**Drapeaux : F6 separateurs 5**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `DVD` ×9 · `Audiobook, CD` ×4 · `Import` ×3 · `PAL` ×2 · `Software Key Card` ×2 · `Live, CD+DVD` ×1 · `Box` ×1 · `Powder` ×1 · `Dolby, Enhanced` ×1 · `Liquid` ×1 · `Whole` ×1 · `Mask` ×1 · `Box Set, Compilation` ×1 · `Box Set` ×1 · `PAL, Dolby` ×1

*F6 separateurs* — exemples :

- `Live, CD+DVD`
- `Dolby, Enhanced`
- `Audiobook, CD`
- `Box Set, Compilation`
- `PAL, Dolby`

### `hasSpecialFeature` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CD` ×10 · `Lightweight` ×5

### `hasCategory` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Music By Price` ×4 · `$5.00 to $5.99` ×2 · `$8.00 to $8.99` ×2 · `International Music` ×1 · `Far East` ×1 · `Asia` ×1 · `Country` ×1 · `Rock` ×1

### `hasCapacityCategory` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP06-Medium Large` ×1 · `CAP01-Tiny` ×1

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×1

