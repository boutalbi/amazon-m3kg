# Pet Supplies — vocabulaire des relations

32 relations, 4479405 triplets, 42929 valeurs distinctes au total. **18 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 1 620 935 | 520 | 559 | 11% | 0.00 | F1 ouverte |
| `hasMainCategory` | 461 884 | 36 | 24 | 6% | 0.00 | F6 separateurs 12 |
| `hasBrand` | 428 427 | 25 293 | 19929 | 0% | 0.06 | F1 ouverte, F6 separateurs 446 |
| `hasTargetAudience` | 248 455 | 12 | 17 | 0% | 0.00 | — |
| `hasMaterial` | 229 839 | 2 706 | 2692 | 60% | 0.01 | F1 ouverte, F3 hapax 60%, F9 artefacts 7 |
| `hasVolumeCategory` | 216 846 | 15 | 17 | 0% | 0.00 | — |
| `hasTargetSpecies` | 190 263 | 256 | 579 | 1% | 0.00 | F1 ouverte, F5 longues 3, F6 separateurs 34 |
| `hasPriceRange` | 161 485 | 6 | 5 | 0% | 0.00 | — |
| `hasStyle` | 134 387 | 595 | 799 | 0% | 0.00 | F1 ouverte |
| `hasSpecialFeature` | 133 056 | 1 018 | 1068 | 2% | 0.01 | F1 ouverte, F9 artefacts 6 |
| `hasColor` | 130 798 | 456 | 563 | 0% | 0.00 | F1 ouverte |
| `hasSize` | 72 735 | 10 364 | 9882 | 74% | 0.14 | F1 ouverte, F3 hapax 74%, F6 separateurs 289 |
| `hasWeightCategory` | 71 947 | 15 | 10 | 0% | 0.00 | — |
| `hasBreedRecommendation` | 70 583 | 96 | — | 6% | 0.00 | F1 ouverte, F5 longues 20, F6 separateurs 42 |
| `hasPackSize` | 54 024 | 5 | 4 | 0% | 0.00 | — |
| `hasItemForm` | 52 222 | 883 | 521 | 53% | 0.02 | F1 ouverte, F3 hapax 53%, F6 separateurs 44 |
| `hasClosureType` | 48 983 | 61 | 108 | 2% | 0.00 | F1 ouverte, F6 separateurs 2 |
| `hasCountryOfOrigin` | 40 967 | 59 | 46 | 0% | 0.00 | F6 separateurs 1 |
| `hasFlavor` | 36 360 | 289 | 555 | 6% | 0.01 | F1 ouverte, F6 separateurs 46 |
| `hasAgeRange` | 19 031 | 8 | 7 | 0% | 0.00 | — |
| `hasCareInstruction` | 17 790 | 22 | 31 | 0% | 0.00 | F6 separateurs 1 |
| `hasCapacityCategory` | 10 577 | 10 | 13 | 0% | 0.00 | — |
| `hasMountingType` | 8 424 | 42 | 58 | 0% | 0.00 | F6 separateurs 3 |
| `hasPowerSource` | 6 952 | 14 | 23 | 0% | 0.00 | F7 numeriques 1 |
| `hasLoadCategory` | 3 786 | 12 | 18 | 0% | 0.00 | — |
| `hasIncludedComponent` | 3 069 | 55 | 47 | 0% | 0.02 | — |
| `hasFinish` | 2 992 | 63 | 42 | 0% | 0.02 | F1 ouverte |
| `hasAvailabilityStatus` | 1 199 | 1 | 1 | 0% | 0.00 | — |
| `hasReusability` | 827 | 8 | 4 | 50% | 0.01 | — |
| `hasBatteryRequirement` | 328 | 1 | 1 | 0% | 0.00 | — |
| `hasBatteryInclusion` | 198 | 1 | 1 | 0% | 0.01 | — |
| `hasBladeLengthCategory` | 36 | 7 | 5 | 14% | 0.19 | — |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasSpecialFeature` ↔ `hasTargetSpecies` | 135 | `Active`, `All Natural`, `All Sizes`, `Allergy`, `Allergy Relief`, `Appetite Stimulation` |
| `hasColor` ↔ `hasStyle` | 105 | `American Flag`, `Bark Collar`, `Basic`, `Beach Party`, `Black`, `Bling Bonz` |
| `hasSpecialFeature` ↔ `hasStyle` | 69 | `Active`, `Adjustable`, `Aquarium`, `Aquatic`, `Automatic`, `Bird` |
| `hasItemForm` ↔ `hasSpecialFeature` | 37 | `Bones`, `Cat Food`, `Cat Treats`, `Chew`, `Chews`, `Chicken` |
| `hasCategory` ↔ `hasSpecialFeature` | 36 | `Amphibians`, `Aquariums`, `Bedding`, `Bells`, `Bird Food`, `Birds` |
| `hasItemForm` ↔ `hasStyle` | 36 | `Bag`, `Bone`, `Box`, `Bulb`, `Can`, `Circle` |
| `hasCategory` ↔ `hasItemForm` | 34 | `Bags`, `Biscuits`, `Bones`, `Cat Food`, `Catnip`, `Collars` |
| `hasColor` ↔ `hasFlavor` | 34 | `Avocado`, `Bacon`, `Banana`, `Berry`, `Bone`, `Cat` |
| `hasFlavor` ↔ `hasTargetSpecies` | 32 | `All Natural`, `Cat`, `Chicken`, `Chinchilla`, `Duck`, `Ferret` |
| `hasColor` ↔ `hasItemForm` | 30 | `Aluminum`, `Bone`, `Bones`, `Brick`, `Chicken`, `Clay` |
| `hasFlavor` ↔ `hasItemForm` | 28 | `Antler`, `Beef`, `Biscuit`, `Bone`, `Butter`, `Catnip` |
| `hasStyle` ↔ `hasTargetSpecies` | 27 | `Active`, `Aquarium`, `Bee`, `Bird`, `Birds`, `Butterfly` |
| `hasFlavor` ↔ `hasSpecialFeature` | 22 | `All Natural`, `Cat`, `Chicken`, `Fish`, `Fish Food`, `Fresh` |
| `hasFlavor` ↔ `hasStyle` | 21 | `Apple`, `Bone`, `Cat`, `Classic`, `Egg`, `Fish` |
| `hasCategory` ↔ `hasTargetSpecies` | 20 | `Bird Food`, `Birds`, `Bones`, `Cat Food`, `Cats`, `Dental Care` |
| `hasColor` ↔ `hasSpecialFeature` | 20 | `Bones`, `Cat`, `Chicken`, `Dog`, `Fish`, `Fountain` |
| `hasItemForm` ↔ `hasTargetSpecies` | 20 | `Bones`, `Cat Food`, `Cat Treats`, `Chew`, `Chews`, `Chicken` |
| `hasColor` ↔ `hasFinish` | 18 | `Aluminum`, `Black`, `Blue`, `Brass`, `Clear`, `Frosted` |
| `hasColor` ↔ `hasTargetSpecies` | 17 | `Bones`, `Butterfly`, `Cat`, `Chicken`, `Dog`, `Duck` |
| `hasBreedRecommendation` ↔ `hasTargetSpecies` | 11 | `Cat`, `Cat, Dog`, `Cats`, `Cats and Small Dogs`, `Dog`, `Dogs` |
| `hasFinish` ↔ `hasStyle` | 10 | `Adhesive`, `Antique`, `Black`, `Blue`, `Clear`, `Natural` |
| `hasIncludedComponent` ↔ `hasStyle` | 10 | `Bag`, `Blanket`, `Bowl`, `Bulb`, `Collar`, `Dog Collar` |
| `hasBreedRecommendation` ↔ `hasSpecialFeature` | 9 | `All Breeds`, `Cat`, `Cats`, `Dog`, `Dogs`, `Large` |
| `hasBreedRecommendation` ↔ `hasStyle` | 8 | `Cat`, `Dog`, `Dogs`, `Jumbo`, `Large`, `Medium` |
| `hasClosureType` ↔ `hasSpecialFeature` | 8 | `Adjustable`, `Breakaway`, `Foldable`, `Folding`, `Lockable`, `Magnetic` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasColor` ↔ `hasMaterial` | 52 | **1 053** | 88 960 | 71 453 | `Natural` 423/1135 · `Wood` 163/11708 · `Silver` 2891/49 · `Stone` 41/216 |

## Le vocabulaire, relation par relation

### `hasCategory` — 520 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Dogs` ×269504 · `Leashes` ×73432 · `Collars` ×73330 · `Harnesses` ×73320 · `Cats` ×69847 · `Toys` ×46859 · `Accessories` ×44616 · `Apparel` ×43247 · `Fish` ×40329 · `Aquatic Pets` ×40321

Liste complète : `listes/Pet_Supplies.txt`.

### `hasMainCategory` — 36 valeurs distinctes

**Drapeaux : F6 separateurs 12**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Pet Supplies` ×406943 · `Amazon Home` ×18894 · `Tools & Home Improvement` ×7418 · `Sports & Outdoors` ×6039 · `All Beauty` ×4518 · `Health & Personal Care` ×3800 · `AMAZON FASHION` ×3480 · `Office Products` ×2205 · `Automotive` ×1489 · `Industrial & Scientific` ×1472 · `Toys & Games` ×1143 · `Grocery` ×1080 · `Baby` ×818 · `Cell Phones & Accessories` ×812 · `All Electronics` ×509 · `Arts, Crafts & Sewing` ×355 · `Computers` ×186 · `Musical Instruments` ×172 · `Camera & Photo` ×169 · `Home Audio & Theater` ×113 · `Books` ×75 · `Appliances` ×45 · `Handmade` ×32 · `Digital Music` ×26 · `Movies & TV` ×22 · `Software` ×20 · `Video Games` ×12 · `Premium Beauty` ×11 · `Car Electronics` ×7 · `Collectible Coins` ×4 · `Buy a Kindle` ×4 · `Portable Audio & Accessories` ×4 · `GPS & Navigation` ×3 · `Sports Collectibles` ×2 · `Magazine Subscriptions` ×1 · `Amazon Devices` ×1

*F6 separateurs* — exemples :

- `Tools & Home Improvement`
- `Health & Personal Care`
- `Cell Phones & Accessories`
- `Arts, Crafts & Sewing`
- `Toys & Games`
- `Sports & Outdoors`
- `Industrial & Scientific`
- `Camera & Photo`

### `hasBrand` — 25 293 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 446**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Buckle-Down` ×1879 · `KONG` ×1756 · `Pet` ×1685 · `Alfie` ×1513 · `Purina` ×1433 · `TopDawg Pet Supply` ×1419 · `Central Garden & Pet` ×1326 · `uxcell` ×1286 · `Coastal` ×1245 · `Mirage Pet Products` ×1202

Liste complète : `listes/Pet_Supplies.txt`.

*F6 separateurs* — exemples :

- `WORLD WIDE IMPORTS ENT., INC`
- `Zeppelin Products, Inc`
- `Dean & Tyler`
- `SLEEK & SASSY NUTRITIONAL DIET`
- `DuckyWorld Products, Inc`
- `E&S Imports, Inc`
- `Inafiction USA, Inc. dba Gooby Pet Fashion`
- `Central Garden & Pet`

### `hasTargetAudience` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Pets` ×207848 · `Unisex` ×9247 · `Adult` ×7852 · `Girls` ×5414 · `Women` ×5029 · `Men` ×3672 · `Boys` ×3474 · `Baby` ×2783 · `Kids` ×1769 · `Seniors` ×1248 · `Teen` ×72 · `Toddler` ×47

### `hasMaterial` — 2 706 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 60%, F9 artefacts 7**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Metal` ×34618 · `Polyester` ×30267 · `Nylon` ×29961 · `Plastic` ×27694 · `Cotton` ×15236 · `Wood` ×11708 · `Rubber` ×10744 · `Leather` ×9516 · `Mesh` ×6837 · `Ceramic` ×3073

Liste complète : `listes/Pet_Supplies.txt`.

*F3 hapax* — exemples :

- `EVOH`
- `High Grade`
- `Easy to Clean`
- `Washable Dog Pee Pads`
- `Blue Gray`
- `Hot Melt Adhensive`
- `190D Soft Oxford Cloth`
- `1 Pack`

*F9 artefacts* — exemples :

- `🌹🌹 Note : the Parameters`
- `💙 Knit`
- `📢High Quality Fabric`
- `📢Soft Faux Plush`
- `❤️19 OZ❤️`
- `🐱100% BPA Free Food Grade🐶`
- `💛 Scratch Resistant`

### `hasVolumeCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `S08-Medium` ×37686 · `S07-Small Medium` ×27512 · `S09-Medium Plus` ×23165 · `S06-Small Plus` ×21331 · `S10-Medium Large` ×18457 · `S05-Small` ×15847 · `S11-Large` ×15737 · `S12-Large Plus` ×11500 · `S13-Very Large` ×8202 · `S15-Massive` ×8001 · `S14-Extra Large` ×7293 · `S04-Very Small` ×7231 · `S02-Tiny` ×6603 · `S03-Mini` ×4438 · `S01-Micro` ×3843

### `hasTargetSpecies` — 256 valeurs distinctes

**Drapeaux : F1 ouverte, F5 longues 3, F6 separateurs 34**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Dog` ×85305 · `Cat` ×45207 · `Fish` ×6307 · `Rabbit` ×4170 · `Bird` ×3814 · `Guinea Pig` ×3247 · `Hamster` ×3056 · `Horse` ×2752 · `Active` ×2431 · `Aquarium` ×2198

Liste complète : `listes/Pet_Supplies.txt`.

*F5 longues* — exemples :

- `Yak Milk Dog Chews, Himalayan Dog Chews, Dog Chews, Natural & Organic Dog Chews, Dog Treats`
- `Betta, Guppies, Angelfish, Turtle, Reptile, Jellyfish, Shrimp, Moss, Crab, and Insects`
- `Planted Aquariums, Feeding Fish, Reef Aquariums, Breeding Fish, Feeding Invertebrates`

*F6 separateurs* — exemples :

- `Dog, Cat`
- `Heating & Drying`
- `Dogs, Cats`
- `Reptiles, Amphibians`
- `Fish, Snake, Plants`
- `Cat, Dog`
- `Cats, Dogs`
- `Aquarium, Office Decor`

### `hasPriceRange` — 6 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `10-25` ×77055 · `25-50` ×33344 · `0-10` ×30849 · `50-100` ×12636 · `100-250` ×6004 · `250+` ×1597

### `hasStyle` — 595 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Dog` ×26009 · `Modern` ×13458 · `New Year` ×12375 · `Birthday` ×11811 · `Solid` ×10318 · `Holiday` ×7065 · `Christmas` ×6600 · `Oblong` ×3222 · `Round` ×2444 · `Rectangular` ×2404

Liste complète : `listes/Pet_Supplies.txt`.

### `hasSpecialFeature` — 1 018 valeurs distinctes

**Drapeaux : F1 ouverte, F9 artefacts 6**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Lightweight` ×12707 · `Comfortable` ×8851 · `Durable` ×7560 · `Adjustable` ×5632 · `Active` ×3319 · `Breathable` ×3035 · `Indoor` ×2855 · `Easy to Clean` ×2595 · `Orthopedic` ×2481 · `Nonslip` ×2375

Liste complète : `listes/Pet_Supplies.txt`.

*F9 artefacts* — exemples :

- `Breathable 😊😊😊carated`
- `Breathable 😊😊😊apple`
- `❤️Removeable&Washable Cover`
- `❤️Orthopedic Support`
- `❤️Faux Plush Liner`
- `Breathable 😊😊😊Warming`

### `hasColor` — 456 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Black` ×24523 · `Blue` ×20430 · `Pink` ×10251 · `Red` ×10107 · `Green` ×9992 · `Grey` ×9214 · `Brown` ×8988 · `White` ×8708 · `Multicolor` ×4722 · `Orange` ×3893

Liste complète : `listes/Pet_Supplies.txt`.

### `hasSize` — 10 364 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 74%, F6 separateurs 289**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `S` ×10789 · `L` ×10633 · `M` ×10215 · `XL` ×4503 · `XS` ×3906 · `One Size` ×1437 · `XXL` ×1235 · `1 count (pack of 1)` ×728 · `XXS` ×522 · `3 cm` ×488

Liste complète : `listes/Pet_Supplies.txt`.

*F3 hapax* — exemples :

- `tie collar girth 18.9`
- `l (36'' x 30'')`
- `xl(chest:18.5")`
- `extender`
- `s: length - 12`
- `xlarge(36"x19.6"x19.6")`
- `large( 2 x 6")`
- `180.1 cm`

*F6 separateurs* — exemples :

- `medium, large`
- `4 ft, 0.6" wide`
- `small, medium, large`
- `blue, 1" x 5`
- `small, large`
- `small, medium`
- `1" wide; 6-ft long`
- `x-small cord, 10-feet`

### `hasWeightCategory` — 15 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `W05-Light` ×10090 · `W06-Light Plus` ×9665 · `W04-Very Light` ×7674 · `W07-Light Medium` ×7564 · `W03-Ultra Light` ×4944 · `W11-Heavy` ×4460 · `W08-Medium` ×4358 · `W09-Medium Plus` ×4131 · `W10-Medium Heavy` ×3967 · `W01-Micro` ×3162 · `W13-Very Heavy` ×2823 · `W02-Feather` ×2708 · `W12-Heavy Plus` ×2424 · `W15-Extreme` ×2114 · `W14-Ultra Heavy` ×1863

### `hasBreedRecommendation` — 96 valeurs distinctes

**Drapeaux : F1 ouverte, F5 longues 20, F6 separateurs 42**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Small Breeds` ×26675 · `Medium Breeds` ×12401 · `All Breed Sizes` ×7278 · `Large Breeds` ×6802 · `Small` ×5701 · `Large` ×3312 · `Medium` ×3247 · `Cat` ×1263 · `Small Breed` ×872 · `Medium Breeds, Small Breeders` ×595

Liste complète : `listes/Pet_Supplies.txt`.

*F5 longues* — exemples :

- `Pomeranian, Boston Terrier, Maltese, French Bulldog, Miniature Schnauzer, Pembroke Welsh Corgi, Cavalier King Charles Spaniel, Havanese, Medium Pets, All Breed `
- `Labrador,Shepherd,Beagle,Collie,Golden Retriever,Corgi,Yorkshire,Terrier,Bulldog,Poodle,Dachshund,Rottweier,Papillon,Pitbull,Chihuahua,Husky,AlaskanLabrador,She`
- `American Shorthair Bobtail Curl, Scottish Fold ,Poodle, Terrier, Chihuahua, Beagle, Pomeranian, Papillon,Maltese Dog, Pug,Miniature Schnauzer PinscherAmerican S`
- `Greyhound, Germanshepherd, Chihuahua, Bulldog, Poodle, Labrador, Youkshire Terrier, Golden Retriever, Beagle, Dachshund, Husky, Weimeraner, Dobermangreyhound, G`
- `Great Dane Labrador German Shepherd Golden Retriever Bulldog Beagle Yorkshire Terrier Poodle Boxer Dog Rottweiler Collie Bichon Frise Samoyed Sheepdoggreat Dane`
- `Chihuahua, Yorkie, Dachshund, Bischon Frise, Shih Tzu, Terrier, Yorkshire Terrier, Boston Terrier, French Bulldog, Pug, Bischon, King CharlesChihuahua, Yorkie, `
- `Ragdoll,British Shorthair,Sphynx,American Shorthair,Siamese,Persian,American Bobtail,Maine Coon,Oriental,American Longhair,Bengal,American CurlRagdoll,British S`
- `Greyhound, Germanshepherd, Chihuahua, Bulldog, Poodle, Labrador, Youkshire Terrier, Golden Retriever, Beagle, Dachshund, Husky, Weimeraner, DobermanGreyhound, G`

*F6 separateurs* — exemples :

- `Medium Breed, Small Breeds`
- `Small Breed, Medium Breeds, Large Bre`
- `Medium Breeds, Small Bre, Large Breed`
- `Medium Breed, Large Bre, Small Breeds`
- `Rottweiler, Mastiff, Newfoundland, Bernese, Weirmaraner`
- `Medium Breeds, Small Breeders`
- `English Bulldog, Bull Terrier, Small Pit Bull Terrier`
- `Schnauzer, Hound, Akita`

### `hasPackSize` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Single` ×33593 · `Bulk (13+)` ×7894 · `2-3 Pack` ×5636 · `4-6 Pack` ×3636 · `7-12 Pack` ×3265

### `hasItemForm` — 883 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 53%, F6 separateurs 44**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Stick` ×6249 · `Pellet` ×3898 · `Liquid` ×3653 · `Dry` ×3568 · `Powder` ×2683 · `Treats` ×2406 · `Bag` ×2236 · `Grain` ×1863 · `Frozen` ×1470 · `Wet` ×1465

Liste complète : `listes/Pet_Supplies.txt`.

*F3 hapax* — exemples :

- `Seeds & Nuts`
- `HARD CANDY`
- `Meaty Strips`
- `Bundle`
- `8 Oz Shampoo`
- `Baked Flower Biscuit`
- `Brine Shrimp Eggs`
- `Pig Ear Chew`

*F6 separateurs* — exemples :

- `Seeds & Nuts`
- `Seed, Veggie, Fruit Blend`
- `Kibble, Crunchy, Hard`
- `Chews, Treats`
- `Liqiud, Shampoo`
- `Tablet, Found in Image`
- `Chew, Hard`
- `Extruded, Seeds, Other`

### `hasClosureType` — 61 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 2**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Buckle` ×24369 · `Snap` ×6584 · `Hook and Loop` ×4048 · `Hook` ×3865 · `Button` ×2852 · `Pull On` ×1686 · `Zipper` ×1448 · `Slip-On` ×722 · `Break Away` ×541 · `Latch` ×491

Liste complète : `listes/Pet_Supplies.txt`.

*F6 separateurs* — exemples :

- `Breakaway, Quick-release Buckle`
- `Snap, Buckle`

### `hasCountryOfOrigin` — 59 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `China` ×23880 · `USA` ×12901 · `Canada` ×375 · `Thailand` ×375 · `Germany` ×349 · `Taiwan` ×303 · `India` ×296 · `Vietnam` ×295 · `United Kingdom` ×230 · `Israel` ×165 · `Hong Kong` ×162 · `Italy` ×152 · `Ecuador` ×133 · `Mexico` ×123 · `Malaysia` ×115 · `Korea, Republic Of` ×98 · `Switzerland` ×80 · `Nepal` ×73 · `Brazil` ×66 · `New Zealand` ×59 · `Pakistan` ×57 · `Colombia` ×54 · `Argentina` ×52 · `Turkey` ×47 · `Japan` ×43 · `France` ×40 · `Georgia` ×38 · `Netherlands` ×30 · `Philippines` ×30 · `Iceland` ×29 · `Cambodia` ×29 · `South Africa` ×27 · `Ukraine` ×22 · `Slovakia` ×19 · `Poland` ×19 · `Myanmar` ×14 · `Belarus` ×13 · `Honduras` ×13 · `Belgium` ×13 · `Hungary` ×12 · `Czech Republic` ×12 · `Australia` ×11 · `Portugal` ×10 · `Bangladesh` ×10 · `Spain` ×9 · `American Samoa` ×7 · `Sri Lanka` ×7 · `Indonesia` ×7 · `Paraguay` ×7 · `Finland` ×7 · `Chile` ×7 · `Guatemala` ×6 · `Austria` ×6 · `Nicaragua` ×5 · `St. Helena` ×5 · `Denmark` ×5 · `Bulgaria` ×5 · `Bahamas` ×5 · `Andorra` ×5

*F6 separateurs* — exemples :

- `Korea, Republic Of`

### `hasFlavor` — 289 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 46**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Chicken` ×7292 · `Beef` ×4328 · `Seafood` ×2322 · `Salmon` ×1674 · `Turkey` ×1426 · `Fish` ×1244 · `Peanut Butter` ×1022 · `Liver` ×1010 · `Lamb` ×980 · `Duck` ×933

Liste complète : `listes/Pet_Supplies.txt`.

*F6 separateurs* — exemples :

- `Strawberry, Banana`
- `Wild Salmon & Whitefish`
- `Chicken & Oatmeal`
- `Chicken, Turkey & Duck`
- `Skin & Coat`
- `Surf & Turf`
- `Bacon & Cheese`
- `Chicken & Cheese`

### `hasAgeRange` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Adult` ×12808 · `Infant` ×2658 · `School Age` ×1040 · `Toddler` ×796 · `Preschool` ×712 · `Teen` ×628 · `Newborn` ×292 · `Preteen` ×97

### `hasCareInstruction` — 22 valeurs distinctes

**Drapeaux : F6 separateurs 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Hand Wash Only` ×11033 · `Machine Wash` ×3824 · `Water` ×1073 · `Wipe Clean` ×531 · `Dishwasher Safe` ×252 · `Hand Wash` ×251 · `Clean After Use` ×176 · `Machine Washable` ×81 · `Tumble Dry` ×77 · `Hand Washable` ×67 · `Dry Clean Only` ×65 · `Keep in a Dry Place` ×62 · `Wipe with Dry Cloth` ×61 · `Do Not Wash` ×38 · `Keep Indoors` ×37 · `Keep Away from Children` ×34 · `Laundry` ×31 · `Do Not Soak` ×23 · `Air Dry` ×22 · `Wipe with Damp Cloth` ×19 · `Machine Wash, Do Not Bleach` ×18 · `Handhold` ×15

*F6 separateurs* — exemples :

- `Machine Wash, Do Not Bleach`

### `hasCapacityCategory` — 10 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `CAP03-Small` ×2605 · `CAP02-Very Small` ×1606 · `CAP08-Very Large` ×1277 · `CAP10-Massive` ×1222 · `CAP01-Tiny` ×1085 · `CAP07-Large` ×1054 · `CAP05-Medium` ×585 · `CAP09-Extra Large` ×524 · `CAP04-Medium Small` ×436 · `CAP06-Medium Large` ×183

### `hasMountingType` — 42 valeurs distinctes

**Drapeaux : F6 separateurs 3**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Floor Mount` ×4142 · `Wall Mount` ×1455 · `Ceiling Mount` ×882 · `Hardware Mount` ×330 · `Fish Tank Mount` ×239 · `Tabletop` ×224 · `Door Mount` ×176 · `Adhesive` ×141 · `Hook and Loop` ×97 · `Hanging` ×86 · `Loop, Hook` ×77 · `Hanging Mount` ×66 · `Freestanding` ×58 · `Pressure Mount` ×55 · `Window Mount` ×39 · `Sewing` ×37 · `Installationmethod` ×29 · `Surface Mount` ×27 · `Hook` ×22 · `Dovetail Mount` ×22 · `Surface` ×20 · `Boat Mount` ×20 · `Fish Tank` ×18 · `Floor` ×17 · `Plug Mount` ×16 · `Tree Mount` ×13 · `Tabletop Mount` ×11 · `Clip-On` ×11 · `Clip` ×11 · `Sewing, Hook and Loop` ×10 · `Screw-in` ×9 · `Floor Mounted` ×8 · `Sink` ×7 · `Pocket` ×6 · `Spoke Clip` ×6 · `Roof` ×6 · `Aquarium` ×6 · `Seat Belt` ×5 · `Latch` ×5 · `Stick` ×5 · `Face Mount` ×5 · `Wall Mount, Ceiling Mount Square` ×5

*F6 separateurs* — exemples :

- `Loop, Hook`
- `Sewing, Hook and Loop`
- `Wall Mount, Ceiling Mount Square`

### `hasPowerSource` — 14 valeurs distinctes

**Drapeaux : F7 numeriques 1**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Corded Electric` ×3860 · `Battery Powered` ×2542 · `Manual` ×352 · `Solar Powered` ×36 · `Powersource` ×31 · `Adapter` ×27 · `Handheld` ×21 · `Air Powered` ×18 · `Electricity` ×17 · `Usb Cable` ×15 · `Crank` ×11 · `Charcoal` ×9 · `110v` ×8 · `AC/DC` ×5

*F7 numeriques* — exemples :

- `110v`

### `hasLoadCategory` — 12 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `LC02-Very Light` ×927 · `LC03-Light` ×890 · `LC04-Light Medium` ×523 · `LC01-Ultra Light` ×508 · `LC05-Medium` ×300 · `LC06-Medium Plus` ×283 · `LC07-Medium Heavy` ×212 · `LC08-Heavy` ×65 · `LC09-Heavy Plus` ×33 · `LC12-Industrial` ×18 · `LC10-Very Heavy` ×17 · `LC11-Ultra Heavy` ×10

### `hasIncludedComponent` — 55 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Removable Tray` ×279 · `Stand` ×164 · `Suction Cups` ×149 · `Remote Control` ×141 · `Filtration` ×136 · `Led Light` ×108 · `Bulb` ×103 · `Bag` ×95 · `Light Kit Inlcuded` ×82 · `Door` ×79 · `Battery` ×77 · `Led Lighting` ×70 · `Cord and String` ×68 · `Bowl` ×68 · `Lockable Caster Wheels` ×68 · `Scissors` ×64 · `Not Null` ×64 · `All` ×63 · `Tweezers` ×57 · `Bulb Included` ×57 · `Water Bottle` ×55 · `Power Cable` ×52 · `Handle` ×51 · `Divider` ×47 · `Hook` ×46 · `Exercise Wheel` ×45 · `Hair Clipper` ×44 · `Lid` ×40 · `Brush` ×36 · `Ramp` ×36 · `Pump` ×35 · `Inc` ×35 · `Water Pump` ×34 · `Batteries Included` ×31 · `Manual` ×30 · `Cover` ×29 · `Filter` ×28 · `Case` ×27 · `Instructions` ×27 · `Scoop` ×25 · `Item` ×24 · `Instruction Manual` ×24 · `Blanket` ×23 · `Remote` ×23 · `Nesting Box` ×23 · `Nozzle` ×22 · `Air Pump` ×22 · `Placemat` ×21 · `Dog Collar` ×21 · `Nozzles` ×21 · `Collar` ×21 · `Lockable Cast` ×21 · `Bandage` ×20 · `Product in Description` ×20 · `Gloves` ×18

### `hasFinish` — 63 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Polished` ×988 · `Brushed` ×301 · `Painted` ×265 · `Metal` ×139 · `Powder Coated` ×120 · `Adhesive` ×79 · `Natural` ×68 · `Stainless Steel` ×64 · `Black` ×63 · `Metallic` ×63

Liste complète : `listes/Pet_Supplies.txt`.

### `hasAvailabilityStatus` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Discontinued` ×1199

### `hasReusability` — 8 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Reusable` ×515 · `Single Use` ×211 · `Rechargeable` ×92 · `Resuable` ×5 · `Battery` ×1 · `Machine Wash` ×1 · `Disposable,recyclable` ×1 · `可重复使用` ×1

### `hasBatteryRequirement` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Required` ×328

### `hasBatteryInclusion` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Batteries Included` ×198

### `hasBladeLengthCategory` — 7 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `BL03-Short` ×16 · `BL04-Medium Short` ×6 · `BL05-Medium` ×6 · `BL02-Very Short` ×3 · `BL08-Extra Long` ×2 · `BL06-Long` ×2 · `BL01-Micro` ×1

