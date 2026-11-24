# Magazine Subscriptions — vocabulaire des relations

8 relations, 15559 triplets, 372 valeurs distinctes au total. **3 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 10 079 | 170 | 44 | 8% | 0.02 | F1 ouverte |
| `hasMainCategory` | 3 390 | 2 | 2 | 50% | 0.00 | — |
| `hasBrand` | 1 971 | 183 | 1536 | 0% | 0.09 | F1 ouverte, F6 separateurs 23 |
| `hasTargetAudience` | 105 | 7 | 0 | 0% | 0.07 | — |
| `hasWeightCategory` | 7 | 4 | 0 | 75% | 0.57 | — |
| `hasVolumeCategory` | 5 | 4 | 0 | 75% | 0.80 | — |
| `hasAvailabilityStatus` | 1 | 1 | 0 | 100% | 1.00 | — |
| `hasItemForm` | 1 | 1 | 2 | 100% | 1.00 | F6 separateurs 1 |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasCategory` ↔ `hasTargetAudience` | 5 | `Boys`, `Girls`, `Men`, `Teen`, `Women` |

## Le vocabulaire, relation par relation

### `hasCategory` — 170 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Professional` ×747 · `Educational Journals` ×747 · `Trade` ×747 · `Sports` ×317 · `Recreation` ×314 · `Outdoors` ×314 · `Regional` ×296 · `Travel` ×295 · `City` ×295 · `Humanities` ×280

Liste complète : `listes/Magazine_Subscriptions.txt`.

### `hasMainCategory` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Magazine Subscriptions` ×3389 · `Books` ×1

### `hasBrand` — 183 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 23**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Hearst Magazines` ×221 · `Conde Nast` ×196 · `Meredith Corporation` ×99 · `Active Interest Media` ×62 · `Outdoor Sportsman Group - Integrated Media` ×50 · `The Enthusiast Network` ×49 · `Trusted Media Brands, Inc` ×48 · `Bonnier Corporation` ×47 · `Meredith` ×35 · `Future Publishing Ltd` ×30

Liste complète : `listes/Magazine_Subscriptions.txt`.

*F6 separateurs* — exemples :

- `F+W Subscription Services, LLC`
- `Redan, Inc`
- `Belvoir Publications, Inc`
- `Wiesner Media, LLC`
- `Trusted Media Brands, Inc`
- `Grass Roots Publishing Co., Inc`
- `Morris Visitor Publications, LLC`
- `Future US, Inc`

### `hasTargetAudience` — 7 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Women` ×41 · `Men` ×25 · `Kids` ×23 · `Girls` ×10 · `Boys` ×2 · `Baby` ×2 · `Teen` ×2

### `hasWeightCategory` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W01-Micro` ×4 · `W08-Medium` ×1 · `W07-Light Medium` ×1 · `W04-Very Light` ×1

### `hasVolumeCategory` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×2 · `S07-Small Medium` ×1 · `S06-Small Plus` ×1 · `S04-Very Small` ×1

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×1

### `hasItemForm` — 1 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Magazine Subscription, Print` ×1

*F6 separateurs* — exemples :

- `Magazine Subscription, Print`

