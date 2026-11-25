# Gift Cards — vocabulaire des relations

16 relations, 4685 triplets, 187 valeurs distinctes au total. **2 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 2 532 | 64 | 21 | 8% | 0.03 | F1 ouverte |
| `hasMainCategory` | 966 | 13 | 1 | 38% | 0.01 | F6 separateurs 4 |
| `hasBrand` | 661 | 50 | 889 | 0% | 0.08 | — |
| `hasPriceRange` | 380 | 6 | 0 | 0% | 0.02 | — |
| `hasVolumeCategory` | 47 | 11 | 0 | 27% | 0.23 | — |
| `hasWeightCategory` | 29 | 10 | 0 | 60% | 0.34 | — |
| `hasTargetAudience` | 20 | 6 | 0 | 17% | 0.30 | — |
| `hasPackSize` | 16 | 4 | 0 | 0% | 0.25 | — |
| `hasMaterial` | 9 | 7 | 17 | 71% | 0.78 | — |
| `hasItemForm` | 6 | 5 | 6 | 80% | 0.83 | — |
| `hasSpecialFeature` | 5 | 1 | 7 | 0% | 0.20 | — |
| `hasStyle` | 5 | 1 | 5 | 0% | 0.20 | — |
| `hasSize` | 4 | 4 | 77 | 100% | 1.00 | — |
| `hasAgeRange` | 3 | 3 | 0 | 100% | 1.00 | — |
| `hasAvailabilityStatus` | 1 | 1 | 0 | 100% | 1.00 | — |
| `hasCapacityCategory` | 1 | 1 | 0 | 100% | 1.00 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasCategory` ↔ `hasMainCategory` | 3 | `Gift Cards`, `Grocery`, `Video Games` |
| `hasCategory` ↔ `hasTargetAudience` | 2 | `Baby`, `Kids` |
| `hasAgeRange` ↔ `hasTargetAudience` | 1 | `Adult` |
| `hasCategory` ↔ `hasStyle` | 1 | `Christmas` |

## Le vocabulaire, relation par relation

### `hasCategory` — 64 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Gift Card Categories` ×689 · `Restaurants` ×297 · `Gift Card Recipients` ×253 · `For Him` ×231 · `Specialty Cards` ×139 · `Clothing` ×93 · `Shoes` ×93 · `Accessories` ×93 · `Occasions` ×67 · `Christmas` ×45

Liste complète : `listes/Gift_Cards.txt`.

### `hasMainCategory` — 13 valeurs distinctes

**Drapeaux : F6 separateurs 4**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Gift Cards` ×926 · `Amazon Home` ×9 · `Health & Personal Care` ×9 · `Office Products` ×8 · `Video Games` ×3 · `Software` ×2 · `Sports & Outdoors` ×2 · `Grocery` ×2 · `Toys & Games` ×1 · `All Beauty` ×1 · `AMAZON FASHION` ×1 · `All Electronics` ×1 · `Arts, Crafts & Sewing` ×1

*F6 separateurs* — exemples :

- `Health & Personal Care`
- `Toys & Games`
- `Sports & Outdoors`
- `Arts, Crafts & Sewing`

### `hasBrand` — 50 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Amazon` ×363 · `GiftCardMall` ×53 · `QuickGifts` ×41 · `Nordstrom` ×12 · `Starbucks` ×10 · `Fandango` ×9 · `Darden Restaurants` ×9 · `Apple` ×9 · `Mastercard` ×8 · `Visa` ×7 · `Sears` ×7 · `AMC Theatres` ×5 · `Aeropostale` ×5 · `GAP` ×5 · `Happy` ×5 · `Applebee's` ×5 · `American Eagle` ×4 · `SUBWAY` ×4 · `Spafinder` ×4 · `Whole Foods Market` ×4 · `Carrabba's Italian Grill` ×4 · `JCPenney` ×4 · `STAPLES` ×3 · `All Holiday` ×3 · `Hotels.com` ×3 · `iTunes` ×3 · `Buffalo Wild Wings` ×3 · `American Greetings` ×3 · `Kohl's` ×3 · `T.G.I. Friday's` ×3 · `Regal Entertainment` ×3 · `IHOP` ×3 · `Domino's Pizza` ×3 · `Massanutten Resort` ×3 · `The Cheesecake Factory` ×3 · `GameStop` ×3 · `California Pizza Kitchen` ×3 · `Texas Roadhouse` ×3 · `Cabela's` ×3 · `Microsoft` ×3 · `SAMERIVER` ×3 · `American Greetings- Toys` ×3 · `Forever 21` ×3 · `Boost Mobile` ×3 · `SEPHORA` ×3 · `Adagio Teas` ×3 · `GCI` ×3 · `Panera` ×3 · `Bloomin' Brands` ×3 · `Steak 'n Shake` ×3

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `25-50` ×155 · `10-25` ×154 · `50-100` ×47 · `100-250` ×13 · `0-10` ×9 · `250+` ×2

### `hasVolumeCategory` — 11 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S06-Small Plus` ×12 · `S02-Tiny` ×9 · `S05-Small` ×6 · `S04-Very Small` ×4 · `S07-Small Medium` ×4 · `S10-Medium Large` ×4 · `S03-Mini` ×3 · `S01-Micro` ×2 · `S09-Medium Plus` ×1 · `S13-Very Large` ×1 · `S08-Medium` ×1

### `hasWeightCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W01-Micro` ×10 · `W05-Light` ×7 · `W03-Ultra Light` ×4 · `W04-Very Light` ×2 · `W09-Medium Plus` ×1 · `W08-Medium` ×1 · `W11-Heavy` ×1 · `W06-Light Plus` ×1 · `W07-Light Medium` ×1 · `W02-Feather` ×1

### `hasTargetAudience` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Unisex` ×5 · `Men` ×4 · `Kids` ×4 · `Adult` ×3 · `Baby` ×3 · `Girls` ×1

### `hasPackSize` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×9 · `7-12 Pack` ×3 · `Bulk (13+)` ×2 · `4-6 Pack` ×2

### `hasMaterial` — 7 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Paper` ×2 · `Metal` ×2 · `Winter Wishes` ×1 · `Vinyl` ×1 · `No Refunds` ×1 · `Rubber` ×1 · `Premium Cover Stock` ×1

### `hasItemForm` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Sheet` ×2 · `Box` ×1 · `Bar` ×1 · `Bag` ×1 · `Tablet` ×1

### `hasSpecialFeature` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Light Weight` ×5

### `hasStyle` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Christmas` ×5

### `hasSize` — 4 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `3.8 cm` ×1 · `2 x 3.5 cm` ×1 · `4.2 x 6 cm` ×1 · `3.5" w x 7" h` ×1

### `hasAgeRange` — 3 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Infant` ×1 · `Preteen` ×1 · `Adult` ×1

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×1

### `hasCapacityCategory` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP02-Very Small` ×1

