# Audit des valeurs — synthèse

976 couples (catégorie, relation) examinés sur 33 catégories. **517 portent au moins un drapeau.**

Seuils : vocabulaire fermé ≤ 60 valeurs · explosion ≥ ×10 la médiane des autres catégories · hapax ≥ 50% · quasi-identifiant ≥ 0.50 · valeur longue > 80 caractères.

Référence des densités (colonne **attendu**, drapeaux F2 et F12) : comptes releves dans les .kg (passe precedente : mesures_v1.1.csv).

| drapeau | ce qu'il attrape | relations touchées |
|---|---|---:|
| F1 | vocabulaire ouvert (condition de lecture, pas une faute) | 391 |
| F6 | séparateurs résiduels : découpage manqué | 318 |
| F3 | majorité de valeurs vues une seule fois | 81 |
| F9 | artefacts : URL, entités HTML, emoji, caractères de contrôle | 77 |
| F7 | valeurs numériques dans une relation qualitative | 52 |
| F5 | valeurs trop longues pour être des attributs | 24 |
| F12 | beaucoup moins de valeurs qu'ailleurs : normalisation trop forte | 17 |
| F11 | valeur tronquée par Amazon (« & 3 More ») : incomplète par construction | 12 |
| F8 | doublons de casse ou d'accent : canonicalisation manquée | 9 |
| F4 | une valeur par produit : la relation ne connecte rien | 1 |
| F2 | beaucoup plus de valeurs que la même relation ailleurs | 1 |

## Les explosions de vocabulaire (F2)

La relation est son propre témoin : on compare son nombre de valeurs ici à la médiane des autres catégories qui la portent. C'est le signal qui demande le moins de jugement extérieur.

| catégorie | relation | distincts | attendu | facteur | autres drapeaux |
|---|---|---:|---:|---:|---|
| Sports_and_Outdoors | `hasSeason` | 212 | 16 | **×13** | F5 longues 4, F6 separateurs 104, F7 numeriques 14 |

## Les valeurs tronquées par la source (F11)

La fiche Amazon coupe une liste et écrit « & 3 More ». La valeur retenue est incomplète **par construction** : aucune normalisation ne la répare, il faut la rejeter ou revenir à la source. Total : 23162 triplets sur 20794 valeurs distinctes.

| catégorie | relation | valeurs | triplets touchés |
|---|---|---:|---:|
| CDs_and_Vinyl | `hasArtist` | 19 247 | 21 538 |
| Digital_Music | `hasArtist` | 1 459 | 1 492 |
| Kindle_Store | `hasAuthor` | 58 | 67 |
| Kindle_Store | `hasPublisher` | 8 | 25 |
| Books | `hasPublisher` | 9 | 13 |
| Automotive | `hasSpecialFeature` | 1 | 12 |
| Books | `hasAuthor` | 7 | 7 |
| Cell_Phones_and_Accessories | `hasSpecialFeature` | 1 | 3 |
| Movies_and_TV | `hasDirector` | 1 | 2 |
| Automotive | `hasVehicleFitment` | 1 | 1 |
| Electronics | `hasCompatibility` | 1 | 1 |
| Electronics | `hasConnectivity` | 1 | 1 |

## Les effondrements de vocabulaire (F12)

Le miroir de F2 : beaucoup **moins** de valeurs que la même relation ailleurs, sur un volume suffisant pour que ce ne soit pas de la rareté. Attention à la lecture : pour `hasMainCategory`, une seule valeur par catégorie est le comportement attendu, pas un défaut.

| catégorie | relation | triplets | distincts | médiane ailleurs | facteur |
|---|---|---:|---:|---:|---:|
| Clothing_Shoes_and_Jewelry | `hasMaterial` | 2 677 598 | 63 | 9223 | **/146** |
| Clothing_Shoes_and_Jewelry | `hasColor` | 3 279 157 | 49 | 2818 | **/58** |
| Amazon_Fashion | `hasMaterial` | 355 017 | 63 | 3358 | **/53** |
| Clothing_Shoes_and_Jewelry | `hasSize` | 2 008 423 | 1145 | 54461 | **/48** |
| Amazon_Fashion | `hasSize` | 459 319 | 757 | 26044 | **/34** |
| Amazon_Fashion | `hasMainCategory` | 826 006 | 1 | 33 | **/33** |
| Amazon_Fashion | `hasColor` | 660 815 | 49 | 1265 | **/26** |
| Automotive | `hasFitType` | 166 809 | 69 | 1558 | **/23** |
| Kindle_Store | `hasLanguage` | 1 126 513 | 37 | 784 | **/21** |
| Kindle_Store | `hasMainCategory` | 1 158 151 | 3 | 40 | **/13** |
| Home_and_Kitchen | `hasSeason` | 249 453 | 62 | 806 | **/13** |
| Home_and_Kitchen | `hasBladeLengthCategory` | 12 573 | 8 | 103 | **/13** |
| Tools_and_Home_Improvement | `hasBatteryInclusion` | 51 496 | 1 | 13 | **/13** |
| Tools_and_Home_Improvement | `hasBladeLengthCategory` | 11 694 | 8 | 99 | **/12** |
| Video_Games | `hasConnectivity` | 19 280 | 63 | 731 | **/12** |
| Tools_and_Home_Improvement | `hasBatteryRequirement` | 55 887 | 1 | 11 | **/11** |
| Sports_and_Outdoors | `hasBladeLengthCategory` | 8 186 | 8 | 83 | **/10** |

## Les relations les plus suspectes, tous drapeaux confondus

| catégorie | relation | distincts | hapax | ratio | drapeaux |
|---|---|---:|---:|---:|---|
| Books | `hasPublisher` | 209 278 | 66% | 0.08 | F1 ouverte, F3 hapax 66%, F6 separateurs 20144, F8 casse 1, F9 artefacts 189, F11 troncature 9 |
| Books | `hasAuthor` | 1 312 433 | 65% | 0.37 | F1 ouverte, F3 hapax 65%, F8 casse 21, F9 artefacts 3, F11 troncature 7 |
| CDs_and_Vinyl | `hasArtist` | 208 982 | 69% | 0.33 | F1 ouverte, F3 hapax 69%, F6 separateurs 54350, F8 casse 27, F11 troncature 19247 |
| Kindle_Store | `hasPublisher` | 132 436 | 66% | 0.18 | F1 ouverte, F3 hapax 66%, F6 separateurs 10185, F9 artefacts 549, F11 troncature 8 |
| Electronics | `hasCompatibility` | 37 142 | 69% | 0.05 | F1 ouverte, F3 hapax 69%, F6 separateurs 423, F9 artefacts 16, F11 troncature 1 |
| Digital_Music | `hasArtist` | 30 021 | 82% | 0.60 | F1 ouverte, F3 hapax 82%, F4 quasi-identifiant 0.60, F6 separateurs 5181, F11 troncature 1459 |
| Automotive | `hasSpecialFeature` | 7 582 | 7% | 0.02 | F1 ouverte, F6 separateurs 84, F7 numeriques 530, F9 artefacts 36, F11 troncature 1 |
| Electronics | `hasConnectivity` | 5 323 | 68% | 0.01 | F1 ouverte, F3 hapax 68%, F6 separateurs 114, F9 artefacts 16, F11 troncature 1 |
| Electronics | `hasOperatingSystem` | 3 219 | 66% | 0.04 | F1 ouverte, F3 hapax 66%, F5 longues 559, F6 separateurs 1752, F9 artefacts 1 |
| Sports_and_Outdoors | `hasSeason` | 212 | 47% | 0.01 | F1 ouverte, F2 explosion x13, F5 longues 4, F6 separateurs 104, F7 numeriques 14 |
| Kindle_Store | `hasAuthor` | 501 205 | 67% | 0.38 | F1 ouverte, F3 hapax 67%, F9 artefacts 1, F11 troncature 58 |
| Home_and_Kitchen | `hasSize` | 105 636 | 70% | 0.14 | F1 ouverte, F3 hapax 70%, F6 separateurs 2746, F9 artefacts 14 |
| Tools_and_Home_Improvement | `hasSize` | 64 581 | 77% | 0.20 | F1 ouverte, F3 hapax 77%, F6 separateurs 1884, F9 artefacts 6 |
| Movies_and_TV | `hasDirector` | 57 508 | 57% | 0.25 | F1 ouverte, F3 hapax 57%, F9 artefacts 1, F11 troncature 1 |
| Movies_and_TV | `hasStore` | 34 126 | 86% | 0.19 | F1 ouverte, F3 hapax 86%, F6 separateurs 16511, F9 artefacts 4 |
| Toys_and_Games | `hasBrand` | 34 066 | 0% | 0.04 | F1 ouverte, F6 separateurs 526, F8 casse 1, F9 artefacts 4 |
| Office_Products | `hasSize` | 32 919 | 73% | 0.17 | F1 ouverte, F3 hapax 73%, F6 separateurs 749, F9 artefacts 1 |
| Grocery_and_Gourmet_Food | `hasBrand` | 26 252 | 0% | 0.05 | F1 ouverte, F6 separateurs 866, F8 casse 1, F9 artefacts 2 |
| Automotive | `hasVehicleFitment` | 26 240 | 73% | 0.04 | F1 ouverte, F3 hapax 73%, F9 artefacts 160, F11 troncature 1 |
| Arts_Crafts_and_Sewing | `hasSize` | 18 824 | 73% | 0.18 | F1 ouverte, F3 hapax 73%, F6 separateurs 580, F9 artefacts 2 |
| Patio_Lawn_and_Garden | `hasSize` | 16 829 | 75% | 0.26 | F1 ouverte, F3 hapax 75%, F6 separateurs 249, F9 artefacts 3 |
| Toys_and_Games | `hasSize` | 10 302 | 77% | 0.20 | F1 ouverte, F3 hapax 77%, F6 separateurs 154, F9 artefacts 3 |
| Tools_and_Home_Improvement | `hasMaterial` | 10 155 | 65% | 0.01 | F1 ouverte, F3 hapax 65%, F7 numeriques 832, F9 artefacts 23 |
| Sports_and_Outdoors | `hasMaterial` | 9 073 | 63% | 0.01 | F1 ouverte, F3 hapax 63%, F7 numeriques 803, F9 artefacts 3 |
| Office_Products | `hasMaterial` | 6 459 | 70% | 0.02 | F1 ouverte, F3 hapax 70%, F7 numeriques 1956, F9 artefacts 2 |
| Cell_Phones_and_Accessories | `hasSpecialFeature` | 5 674 | 5% | 0.01 | F1 ouverte, F6 separateurs 130, F9 artefacts 24, F11 troncature 1 |
| Arts_Crafts_and_Sewing | `hasMaterial` | 4 994 | 62% | 0.01 | F1 ouverte, F3 hapax 62%, F7 numeriques 526, F9 artefacts 2 |
| Patio_Lawn_and_Garden | `hasMaterial` | 4 661 | 65% | 0.01 | F1 ouverte, F3 hapax 65%, F7 numeriques 234, F9 artefacts 4 |
| Automotive | `hasMaterial` | 4 346 | 63% | 0.01 | F1 ouverte, F3 hapax 63%, F7 numeriques 473, F9 artefacts 22 |
| Industrial_and_Scientific | `hasMaterial` | 3 833 | 64% | 0.02 | F1 ouverte, F3 hapax 64%, F7 numeriques 520, F9 artefacts 1 |
| Beauty_and_Personal_Care | `hasSkinType` | 3 765 | 64% | 0.01 | F1 ouverte, F3 hapax 64%, F6 separateurs 51, F9 artefacts 2 |
| Electronics | `hasMaterial` | 2 900 | 69% | 0.01 | F1 ouverte, F3 hapax 69%, F7 numeriques 718, F9 artefacts 1 |
| Beauty_and_Personal_Care | `hasItemForm` | 2 179 | 60% | 0.01 | F1 ouverte, F3 hapax 60%, F6 separateurs 91, F8 casse 1 |
| Electronics | `hasResolution` | 980 | 46% | 0.03 | F1 ouverte, F6 separateurs 44, F7 numeriques 753, F9 artefacts 1 |
| Books | `hasLanguage` | 865 | 50% | 0.00 | F1 ouverte, F3 hapax 50%, F5 longues 27, F6 separateurs 673 |
| Cell_Phones_and_Accessories | `hasConnectivity` | 762 | 64% | 0.01 | F1 ouverte, F3 hapax 64%, F6 separateurs 15, F9 artefacts 13 |
| Cell_Phones_and_Accessories | `hasOperatingSystem` | 681 | 65% | 0.03 | F1 ouverte, F3 hapax 65%, F5 longues 40, F6 separateurs 158 |
| Home_and_Kitchen | `hasItemForm` | 655 | 54% | 0.01 | F1 ouverte, F3 hapax 54%, F6 separateurs 33, F8 casse 2 |
| Sports_and_Outdoors | `hasUsage` | 407 | 76% | 0.12 | F1 ouverte, F3 hapax 76%, F5 longues 53, F6 separateurs 191 |
| Patio_Lawn_and_Garden | `hasHardinessZone` | 210 | 0% | 0.01 | F1 ouverte, F5 longues 5, F6 separateurs 71, F7 numeriques 148 |

## F10 — la même valeur sous deux relations

Au moins une des deux extractions se trompe. Les 30 paires qui partagent le plus de valeurs.

| catégorie | relations | communes | exemples |
|---|---|---:|---|
| Baby_Products | `hasColor` ↔ `hasStyle` | 248 | `4oz`, `9 Oz`, `Adventure`, `Airplane`, `Airplanes` |
| Tools_and_Home_Improvement | `hasFinish` ↔ `hasFinishType` | 210 | `Abs`, `Acrylic`, `Aged`, `Aged Brass`, `Aged Bronze` |
| Baby_Products | `hasSafetyFeature` ↔ `hasSpecialFeature` | 167 | `100% BPA Free`, `2-way Switching`, `Adjustable`, `Adjustable Easy Install`, `Adjustable Height` |
| Health_and_Household | `hasColor` ↔ `hasStyle` | 167 | `1.2 Gallon`, `12 Oz`, `2.6 Gallon`, `4 Gallon`, `Adult` |
| Toys_and_Games | `hasCharacter` ↔ `hasColor` | 161 | `Alphabet`, `American Flag`, `Animal`, `Animals`, `Astronaut` |
| Office_Products | `hasSpecialFeature` ↔ `hasStyle` | 146 | `Adjustable`, `Apple`, `Automatic`, `Ballpoint`, `Birthday` |
| Tools_and_Home_Improvement | `hasMountingType` ↔ `hasSwitchType` | 143 | `2-sided-tape`, `3m Sticker`, `Adhesive`, `Aquarium`, `Back-mount` |
| Pet_Supplies | `hasSpecialFeature` ↔ `hasTargetSpecies` | 135 | `Active`, `All Natural`, `All Sizes`, `Allergy`, `Allergy Relief` |
| Pet_Supplies | `hasColor` ↔ `hasStyle` | 105 | `American Flag`, `Bark Collar`, `Basic`, `Beach Party`, `Black` |
| Tools_and_Home_Improvement | `hasHandleMaterial` ↔ `hasShadeMaterial` | 103 | `304 Stainless Steel`, `ABS`, `Acrylic`, `Acrylic, Brass`, `Acrylic, Ceramic` |
| Health_and_Personal_Care | `hasDosageForm` ↔ `hasItemForm` | 96 | `Aerosol`, `Back Strap`, `Bag`, `Balm`, `Band` |
| Sports_and_Outdoors | `hasCategory` ↔ `hasSportType` | 82 | `Airsoft`, `Archery`, `Athletic`, `BMX`, `Badminton` |
| Home_and_Kitchen | `hasFinish` ↔ `hasFrameMaterial` | 81 | `Abs`, `Acacia Wood`, `Acrylic`, `Alloy`, `Aluminum` |
| Industrial_and_Scientific | `hasSpecialFeature` ↔ `hasStyle` | 78 | `Adhesive`, `Adjustable`, `Aluminum`, `Automatic`, `Black` |
| Health_and_Household | `hasColor` ↔ `hasFlavor` | 73 | `Almond`, `Amber`, `Apple`, `Apple Cinnamon`, `Arctic` |
| Grocery_and_Gourmet_Food | `hasMaterial` ↔ `hasSpecialty` | 72 | `Alcohol Free`, `All Natural`, `Antioxidant`, `BPA Free`, `Caffeine Free` |
| Tools_and_Home_Improvement | `hasFinish` ↔ `hasShadeMaterial` | 70 | `304 Stainless Steel`, `Acrylic`, `Alloy`, `Alloy Steel`, `Aluminium` |
| Pet_Supplies | `hasSpecialFeature` ↔ `hasStyle` | 69 | `Active`, `Adjustable`, `Aquarium`, `Aquatic`, `Automatic` |
| Toys_and_Games | `hasCategory` ↔ `hasCharacter` | 65 | `Anatomy`, `Animals`, `Architecture`, `Astronomy`, `Baby` |
| Health_and_Personal_Care | `hasFlavor` ↔ `hasScent` | 58 | `Almond`, `Aloe Vera`, `Apple`, `Banana`, `Beef` |
| Tools_and_Home_Improvement | `hasFinishType` ↔ `hasShadeMaterial` | 58 | `ABS+PC`, `Acrylic`, `Alloy`, `Aluminium`, `Aluminium Alloy` |
| Health_and_Personal_Care | `hasSpecialFeature` ↔ `hasUse` | 54 | `Adult Diapers`, `Anti-Inflammatory`, `Antioxidant`, `Aromatherapy`, `Bathroom` |
| Health_and_Household | `hasStyle` ↔ `hasUse` | 50 | `All Occasion`, `All Occasions`, `Any`, `Aromatherapy`, `Baby` |
| Industrial_and_Scientific | `hasColor` ↔ `hasFinish` | 50 | `304 Stainless Steel`, `Aluminium`, `Aluminum`, `Black`, `Blue` |
| Tools_and_Home_Improvement | `hasFinish` ↔ `hasHandleMaterial` | 50 | `304 Stainless Steel`, `Acrylic`, `Alloy`, `Alloy Steel`, `Aluminium` |
| Toys_and_Games | `hasCharacter` ↔ `hasSpecialFeature` | 46 | `Beach`, `Birthday`, `Blue`, `Camping`, `Candy` |
| Musical_Instruments | `hasBodyMaterial` ↔ `hasFretboardMaterial` | 44 | `ABS`, `Acacia Wood`, `All`, `Alloy`, `Aluminum` |
| Electronics | `hasIncludedComponent` ↔ `hasStyle` | 43 | `Adapter`, `Backpack`, `Bag`, `Battery`, `Black` |
| Industrial_and_Scientific | `hasColor` ↔ `hasStyle` | 41 | `1 Roll`, `2 Inch`, `4 Inch`, `Aluminum`, `Black` |
| Musical_Instruments | `hasBodyMaterial` ↔ `hasColor` | 41 | `Abalone`, `Acacia`, `Acrylic`, `Aluminium`, `Aluminum` |

## F13 — la même valeur sous deux relations, vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes. Cette prudence écartait les relations à personnes et à organisations, c'est-à-dire précisément celles où la confusion coûte le plus cher. On les mesure ici au **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent, **du côté où elle est le moins chez elle**. « Women » est une catégorie 4 027 065 fois et une marque 3 fois : ce sont les 3 arêtes de marque qui sont en cause, et on somme donc le minimum des deux côtés, valeur par valeur.

**498 paires** portent au moins 1 000 arêtes douteuses, pour **15 121 359 arêtes** au total.

| catégorie | relations | valeurs | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---|---:|---:|---:|---:|---|
| Clothing_Shoes_and_Jewelry | `hasCategory` ↔ `hasTargetAudience` | 6 | **6 278 210** | 6 278 210 | 7 301 818 | `Women` 4027065/4270848 · `Men` 1572426/1854457 · `Girls` 297883/471307 |
| Clothing_Shoes_and_Jewelry | `hasCategory` ↔ `hasProductType` | 14 | **2 690 073** | 3 260 314 | 3 244 759 | `Shoes` 1749357/1505304 · `Jewelry` 804323/762025 · `Sunglasses` 107262/73313 |
| CDs_and_Vinyl | `hasBrand` ↔ `hasRecordLabel` | 13 091 | **583 266** | 589 042 | 587 143 | `CD Baby` 34672/34676 · `Sony` 21513/21517 · `Universal` 12249/12253 |
| Home_and_Kitchen | `hasFrameMaterial` ↔ `hasMaterial` | 99 | **199 227** | 211 685 | 2 291 401 | `Wood` 90864/254288 · `Metal` 50766/484350 · `Plastic` 26021/321291 |
| Health_and_Household | `hasDosageForm` ↔ `hasItemForm` | 303 | **191 518** | 193 336 | 209 521 | `Capsule` 40037/38951 · `Powder` 22685/23751 · `Liquid` 21332/22961 |
| Electronics | `hasCategory` ↔ `hasCompatibility` | 96 | **161 425** | 2 262 531 | 164 928 | `Tablets` 57236/40220 · `Television` 113959/34251 · `Laptops` 32943/31696 |
| Automotive | `hasPartPosition` ↔ `hasVehicleFitment` | 63 | **146 257** | 429 256 | 146 257 | `Front` 152944/53403 · `Rear` 125655/44714 · `Right` 51628/16450 |
| Toys_and_Games | `hasCharacter` ↔ `hasStyle` | 539 | **137 357** | 156 964 | 203 680 | `Anime` 18224/18074 · `Animal` 8198/7717 · `Cartoon` 6766/9019 |
| Home_and_Kitchen | `hasRoomType` ↔ `hasSpecialFeature` | 480 | **120 117** | 901 557 | 290 242 | `Home` 30076/18009 · `Office` 108818/9076 · `Kitchen` 79655/5616 |
| Home_and_Kitchen | `hasSpecialFeature` ↔ `hasStyle` | 1 214 | **119 787** | 1 054 169 | 1 925 346 | `Party` 9653/12014 · `Wedding` 9214/62045 · `Durable` 128684/8286 |
| Home_and_Kitchen | `hasCategory` ↔ `hasRoomType` | 54 | **97 575** | 4 187 466 | 257 562 | `Kitchen` 1172493/79655 · `Travel` 37511/7099 · `Storage` 267455/3258 |
| Tools_and_Home_Improvement | `hasMaterial` ↔ `hasShadeMaterial` | 118 | **93 259** | 971 183 | 95 231 | `Glass` 85162/38383 · `Plastic` 161679/20499 · `Metal` 436912/17590 |
| Office_Products | `hasColor` ↔ `hasInkColor` | 48 | **91 800** | 361 586 | 93 685 | `Black` 103453/41772 · `Blue` 42166/15150 · `Yellow` 11033/6836 |
| Home_and_Kitchen | `hasColor` ↔ `hasFinish` | 231 | **89 857** | 1 913 252 | 287 644 | `Stainless Steel` 25000/13047 · `Black` 270346/12755 · `White` 326944/9081 |
| Tools_and_Home_Improvement | `hasColor` ↔ `hasFinish` | 294 | **85 288** | 694 478 | 352 035 | `Black` 154704/15948 · `White` 156917/11887 · `Clear` 20252/9812 |
| Office_Products | `hasCategory` ↔ `hasMaterial` | 15 | **83 027** | 369 345 | 106 484 | `Paper` 81754/103871 · `Card Stock` 40125/402 · `Tape` 15158/337 |
| Home_and_Kitchen | `hasCareInstruction` ↔ `hasSpecialFeature` | 50 | **76 707** | 980 795 | 162 125 | `Dishwasher Safe` 64825/34067 · `Microwave Safe` 29553/54051 · `Oven Safe` 8344/8534 |
| Health_and_Household | `hasCategory` ↔ `hasMaterial` | 29 | **71 054** | 163 496 | 94 975 | `Plastic` 46948/41587 · `Paper` 46948/27316 · `Zinc` 1129/639 |
| Movies_and_TV | `hasActor` ↔ `hasContributor` | 12 689 | **69 412** | 385 422 | 78 231 | `Jim Cummings` 194/129 · `Christopher Lee` 489/92 · `Alec Baldwin` 404/91 |
| Health_and_Household | `hasFlavor` ↔ `hasScent` | 752 | **67 904** | 69 560 | 91 581 | `Unflavored` 26183/26138 · `Mint` 3494/3600 · `Chocolate` 2375/2227 |
| Home_and_Kitchen | `hasFinish` ↔ `hasMaterial` | 184 | **62 900** | 242 163 | 2 296 546 | `Wood` 21931/254288 · `Metal` 12199/484350 · `Silver` 4909/6247 |
| Home_and_Kitchen | `hasCategory` ↔ `hasSpecialFeature` | 163 | **56 468** | 6 995 985 | 150 864 | `Storage` 267455/26325 · `Window Treatments` 74777/6360 · `Kitchen` 1172493/5616 |
| Arts_Crafts_and_Sewing | `hasCraftType` ↔ `hasStyle` | 463 | **56 277** | 70 862 | 117 566 | `Floral` 4581/6612 · `Animal` 5660/4075 · `Christmas` 3075/3515 |
| Automotive | `hasCategory` ↔ `hasVehicleFitment` | 24 | **55 069** | 609 777 | 346 933 | `Motorcycle` 264433/32620 · `Passenger Car` 9451/36410 · `Car` 6507/189522 |
| Clothing_Shoes_and_Jewelry | `hasClosureType` ↔ `hasFitType` | 128 | **54 477** | 67 041 | 55 820 | `Pull On` 22186/20952 · `Zipper` 10648/8938 · `Ear Loop` 5174/4920 |
| Home_and_Kitchen | `hasColor` ↔ `hasStyle` | 1 606 | **53 768** | 1 975 592 | 1 779 054 | `Wood` 4063/3227 · `Silver` 106197/2605 · `Colorful` 4603/1149 |
| Books | `hasAuthor` ↔ `hasPublisher` | 5 869 | **53 547** | 90 364 | 504 125 | `Zondervan` 1521/5747 · `Lonely Planet` 1265/2506 · `Thomas Nelson` 1079/7135 |
| Automotive | `hasColor` ↔ `hasFinish` | 103 | **50 027** | 493 896 | 422 638 | `Black` 202020/24110 · `Silver` 63223/5293 · `Stainless Steel` 2007/10902 |
| Arts_Crafts_and_Sewing | `hasCategory` ↔ `hasMaterial` | 51 | **43 714** | 691 252 | 79 708 | `Paper` 27722/33174 · `Fabric` 38696/7184 · `Canvas` 2796/23860 |
| Home_and_Kitchen | `hasBrand` ↔ `hasStyle` | 759 | **43 160** | 112 004 | 1 386 362 | `Unique` 3858/8161 · `Home` 5163/3553 · `Disney` 6259/2735 |

## F14 — valeur fréquente portée par plusieurs familles d'opérateurs

Le détecteur qui manquait. « German Edition » figure parmi les dix auteurs les plus fréquents de Books, et aucun des douze drapeaux ne le voyait : fréquent donc pas hapax, court donc pas F5, sans séparateur ni chiffre. Ce qui le trahit est qu'un marqueur d'édition se lit normalement par un opérateur de lexique ou de table, jamais par `person_name`.

Comparer des valeurs entières ne suffit pas : « German Edition » n'existe sous aucune autre relation. Ce qui le trahit est un cran plus bas — son jeton « German » est, lui, une valeur entière de `hasLanguage`, qui est une relation de table. On construit donc le vocabulaire des relations non nommantes — lexiques, tables, mesures — parmi leurs 500 valeurs les plus fréquentes, puis on signale les valeurs des relations nommantes dont au moins un jeton s'y trouve. Aucun lexique n'est écrit à la main : ce sont les valeurs du jeu lui-même qui disent ce qui ne va pas ensemble.

**930 valeurs.** Le classement porte sur les **arêtes en cause** : le minimum entre l'usage nommant et le vocabulaire qui le contredit, car ce qui est fautif ne peut pas dépasser le plus petit des deux. « Disney » est une marque 38 993 fois et une couleur 11 fois — le défaut, ce sont les 11 arêtes de couleur. Pour mémoire, ces valeurs totalisent 1 161 292 arêtes sous une relation nommante.

Les deux natures de preuve ne se classent pas ensemble, et prétendre le contraire donnait un tableau faux. Elles sont donc séparées.

### F14a — la valeur entière est du vocabulaire (151)

Preuve forte : la valeur elle-même est une valeur d'une relation non nommante. `Scholastic` est auteur 881 fois et éditeur 16 541 fois — ce n'est pas une coïncidence de noms.

| valeur | preuve | arêtes en cause | arêtes nommantes | portée par | le vocabulaire qui la trahit |
|---|---|---:|---:|---|---|
| `Marvel` | valeur entière | **7 889** | 7 889 | Clothing_Shoes_and_Jewelry/`hasBrand` 5119 · Home_and_Kitchen/`hasBrand` 865 | `Marvel` = Books/`hasPublisher` 9291 |
| `China` | valeur entière | **4 410** | 4 410 | Clothing_Shoes_and_Jewelry/`hasBrand` 1894 · Electronics/`hasBrand` 515 | `China` = Arts_Crafts_and_Sewing/`hasCountryOfOrigin` 43309 |
| `KING` | valeur entière | **3 478** | 3 478 | Home_and_Kitchen/`hasBrand` 1100 · Automotive/`hasBrand` 968 | `KING` = Home_and_Kitchen/`hasSize` 29114 · `KING` = Home_and_Kitchen/`hasColor` 73 |
| `Intel` | valeur entière | **2 974** | 2 974 | Electronics/`hasBrand` 2974 | `Intel` = Electronics/`hasProcessorBrand` 45302 |
| `CD` | valeur entière | **2 056** | 2 056 | CDs_and_Vinyl/`hasBrand` 754 · CDs_and_Vinyl/`hasRecordLabel` 725 | `CD` = CDs_and_Vinyl/`hasMediaFormat` 3805 |
| `Zondervan` | valeur entière | **1 521** | 1 521 | Books/`hasAuthor` 1521 | `Zondervan` = Books/`hasPublisher` 5747 |
| `Scholastic` | valeur entière | **1 437** | 1 437 | Books/`hasAuthor` 881 · Office_Products/`hasBrand` 432 | `Scholastic` = Books/`hasPublisher` 16541 |
| `Charles River Editors` | valeur entière | **1 378** | 2 635 | Kindle_Store/`hasAuthor` 1657 · Books/`hasAuthor` 978 | `Charles River Editors` = Kindle_Store/`hasPublisher` 1378 |
| `Import` | valeur entière | **1 271** | 3 149 | CDs_and_Vinyl/`hasRecordLabel` 1522 · Digital_Music/`hasBrand` 576 | `Import` = CDs_and_Vinyl/`hasReleaseType` 1271 |
| `Lonely Planet` | valeur entière | **1 265** | 1 265 | Books/`hasAuthor` 1265 | `Lonely Planet` = Books/`hasPublisher` 2506 |
| `Hal Leonard` | valeur entière | **1 251** | 1 251 | Books/`hasAuthor` 899 · Musical_Instruments/`hasBrand` 322 | `Hal Leonard` = Books/`hasPublisher` 9096 |
| `NFL` | valeur entière | **1 208** | 1 477 | Sports_and_Outdoors/`hasBrand` 1477 | `NFL` = Sports_and_Outdoors/`hasSeason` 1208 · `NFL` = Sports_and_Outdoors/`hasSportType` 512 |
| `Thomas Nelson` | valeur entière | **1 180** | 1 180 | Books/`hasAuthor` 1079 · Kindle_Store/`hasAuthor` 101 | `Thomas Nelson` = Books/`hasPublisher` 7135 |
| `NCAA` | valeur entière | **964** | 964 | Sports_and_Outdoors/`hasBrand` 964 | `NCAA` = Sports_and_Outdoors/`hasSeason` 1217 · `NCAA` = Sports_and_Outdoors/`hasSportType` 48 |
| `AMD` | valeur entière | **937** | 937 | Electronics/`hasBrand` 937 | `AMD` = Electronics/`hasProcessorBrand` 11055 |
| `Baby` | valeur entière | **907** | 907 | Baby_Products/`hasBrand` 907 | `Baby` = Baby_Products/`hasTargetAudience` 99486 · `Baby` = Baby_Products/`hasSize` 179 |
| `Poster` | valeur entière | **805** | 805 | Home_and_Kitchen/`hasBrand` 805 | `Poster` = Home_and_Kitchen/`hasColor` 1271 · `Poster` = Home_and_Kitchen/`hasMaterial` 50 |
| `Rand McNally` | valeur entière | **716** | 716 | Books/`hasAuthor` 716 | `Rand McNally` = Books/`hasPublisher` 1253 |
| `Fodor's` | valeur entière | **715** | 715 | Books/`hasAuthor` 715 | `Fodor's` = Books/`hasPublisher` 1102 |
| `Michelin` | valeur entière | **656** | 656 | Books/`hasAuthor` 656 | `Michelin` = Books/`hasPublisher` 783 |
| `Green` | valeur entière | **646** | 646 | Home_and_Kitchen/`hasBrand` 646 | `Green` = Home_and_Kitchen/`hasColor` 100987 · `Green` = Home_and_Kitchen/`hasFinish` 424 |
| `Blue` | valeur entière | **632** | 632 | Health_and_Household/`hasBrand` 286 · Pet_Supplies/`hasBrand` 245 | `Blue` = Health_and_Household/`hasColor` 21341 · `Blue` = Health_and_Household/`hasFinish` 21 |
| `Apple` | valeur entière | **594** | 5 558 | Electronics/`hasBrand` 4071 · Cell_Phones_and_Accessories/`hasBrand` 1317 | `Apple` = Electronics/`hasProcessorBrand` 594 · `Apple` = Cell_Phones_and_Accessories/`hasOperatingSystem` 75 |
| `Ford` | valeur entière | **574** | 6 704 | Automotive/`hasBrand` 6388 · Books/`hasAuthor` 316 | `Ford` = Books/`hasPublisher` 574 |
| `Rick Steves` | valeur entière | **570** | 598 | Books/`hasAuthor` 598 | `Rick Steves` = Books/`hasPublisher` 570 |

### F14b — un jeton de la valeur est du vocabulaire (779)

Preuve faible, à lire et non à appliquer. C'est ici que vit « German Edition », dont le jeton `German` est une valeur de `hasLanguage` — mais aussi « Blue Note » et « CD Baby », qui sont de vrais labels dont le nom contient des mots courants. Un nom propre multi-mots ne se juge pas sans le lire.

| valeur | preuve | arêtes en cause | arêtes nommantes | portée par | le vocabulaire qui la trahit |
|---|---|---:|---:|---|---|
| `Trends International` | 1/2 jetons | **5 741** | 5 741 | Home_and_Kitchen/`hasBrand` 3243 · Books/`hasAuthor` 852 | `International` = Books/`hasCategory` 15757 |
| `Buckle-Down` | 2/2 jetons | **5 706** | 5 706 | Clothing_Shoes_and_Jewelry/`hasBrand` 2959 · Pet_Supplies/`hasBrand` 1879 | `Down` = Amazon_Fashion/`hasMaterial` 13868 · `Buckle` = Amazon_Fashion/`hasClosureType` 593 |
| `Dr. Scholl's Shoes` | 1/3 jetons | **5 271** | 5 271 | Clothing_Shoes_and_Jewelry/`hasBrand` 5271 | `Shoes` = Clothing_Shoes_and_Jewelry/`hasProductType` 1505304 |
| `Standard Motor Products` | 1/3 jetons | **4 469** | 7 233 | Automotive/`hasBrand` 7233 | `Standard` = Automotive/`hasFitType` 4469 · `Standard` = Automotive/`hasFinish` 394 |
| `Claddagh Gold` | 1/2 jetons | **4 193** | 4 193 | Clothing_Shoes_and_Jewelry/`hasBrand` 4193 | `Gold` = Clothing_Shoes_and_Jewelry/`hasColor` 203297 · `Gold` = Clothing_Shoes_and_Jewelry/`hasFinish` 104 |
| `PEARL IZUMI` | 1/2 jetons | **4 190** | 4 190 | Clothing_Shoes_and_Jewelry/`hasBrand` 4190 | `PEARL` = Clothing_Shoes_and_Jewelry/`hasMaterial` 42679 |
| `White Mountain` | 1/2 jetons | **3 855** | 3 855 | Clothing_Shoes_and_Jewelry/`hasBrand` 2963 · Toys_and_Games/`hasBrand` 892 | `White` = Clothing_Shoes_and_Jewelry/`hasColor` 295365 · `White` = Clothing_Shoes_and_Jewelry/`hasFinish` 127 |
| `CD Baby` | 2/2 jetons | **3 805** | 70 213 | CDs_and_Vinyl/`hasRecordLabel` 34676 · CDs_and_Vinyl/`hasBrand` 34672 | `CD` = CDs_and_Vinyl/`hasMediaFormat` 3805 · `Baby` = CDs_and_Vinyl/`hasTargetAudience` 1855 |
| `Leggings Depot` | 1/2 jetons | **3 791** | 3 791 | Clothing_Shoes_and_Jewelry/`hasBrand` 3551 · Amazon_Fashion/`hasBrand` 240 | `Leggings` = Amazon_Fashion/`hasProductType` 7610 |
| `Buttoned Down` | 1/2 jetons | **3 760** | 3 760 | Clothing_Shoes_and_Jewelry/`hasBrand` 3760 | `Down` = Clothing_Shoes_and_Jewelry/`hasMaterial` 97238 |
| `BLACK+DECKER` | 1/2 jetons | **3 658** | 3 658 | Tools_and_Home_Improvement/`hasBrand` 1622 · Home_and_Kitchen/`hasBrand` 1459 | `BLACK` = Appliances/`hasColor` 5136 · `BLACK` = Appliances/`hasFinish` 331 |
| `Bling Jewelry` | 1/2 jetons | **3 532** | 3 532 | Clothing_Shoes_and_Jewelry/`hasBrand` 2946 · Amazon_Fashion/`hasBrand` 586 | `Jewelry` = Amazon_Fashion/`hasProductType` 119438 |
| `Sabrina Silver` | 1/2 jetons | **3 422** | 3 422 | Clothing_Shoes_and_Jewelry/`hasBrand` 3422 | `Silver` = Clothing_Shoes_and_Jewelry/`hasColor` 324336 · `Silver` = Clothing_Shoes_and_Jewelry/`hasFinish` 45 |
| `Oxford Diamond Co` | 2/3 jetons | **3 037** | 3 037 | Clothing_Shoes_and_Jewelry/`hasBrand` 3037 | `Diamond` = Clothing_Shoes_and_Jewelry/`hasMaterial` 55683 · `Oxford` = Clothing_Shoes_and_Jewelry/`hasProductSubtype` 49088 |
| `Pink Queen` | 1/2 jetons | **2 941** | 2 941 | Clothing_Shoes_and_Jewelry/`hasBrand` 2623 · Amazon_Fashion/`hasBrand` 318 | `Pink` = Amazon_Fashion/`hasColor` 32124 · `Pink` = Clothing_Shoes_and_Jewelry/`hasFinish` 19 |
| `Yellow Box` | 1/2 jetons | **2 725** | 2 725 | Clothing_Shoes_and_Jewelry/`hasBrand` 2534 · Amazon_Fashion/`hasBrand` 191 | `Yellow` = Amazon_Fashion/`hasColor` 15044 |
| `CAMEL CROWN` | 1/2 jetons | **2 606** | 2 606 | Clothing_Shoes_and_Jewelry/`hasBrand` 2606 | `CAMEL` = Clothing_Shoes_and_Jewelry/`hasColor` 9006 |
| `Siskiyou Sports` | 1/2 jetons | **2 570** | 2 570 | Sports_and_Outdoors/`hasBrand` 2570 | `Sports` = Sports_and_Outdoors/`hasSportType` 2886 · `Sports` = Sports_and_Outdoors/`hasPattern` 411 |
| `Burt's Bees Baby` | 1/3 jetons | **2 472** | 2 472 | Clothing_Shoes_and_Jewelry/`hasBrand` 2290 · Baby_Products/`hasBrand` 182 | `Baby` = Baby_Products/`hasTargetAudience` 99486 · `Baby` = Baby_Products/`hasSize` 179 |
| `Ann Arbor T-shirt Co` | 1/4 jetons | **2 463** | 2 463 | Clothing_Shoes_and_Jewelry/`hasBrand` 2187 · Amazon_Fashion/`hasBrand` 276 | `shirt` = Amazon_Fashion/`hasProductType` 24736 |
| `Music on Vinyl` | 1/3 jetons | **2 425** | 2 425 | CDs_and_Vinyl/`hasBrand` 1213 · CDs_and_Vinyl/`hasRecordLabel` 1212 | `Vinyl` = CDs_and_Vinyl/`hasMediaFormat` 14285 |
| `Kingston Brass` | 1/2 jetons | **2 259** | 2 259 | Tools_and_Home_Improvement/`hasBrand` 2259 | `Brass` = Tools_and_Home_Improvement/`hasFinish` 11694 · `Brass` = Tools_and_Home_Improvement/`hasColor` 7000 |
| `Lee Women's Collection` | 1/3 jetons | **2 199** | 2 199 | Clothing_Shoes_and_Jewelry/`hasBrand` 2199 | `Women` = Clothing_Shoes_and_Jewelry/`hasTargetAudience` 4270848 |
| `SME US LATIN LLC` | 1/4 jetons | **2 100** | 2 100 | CDs_and_Vinyl/`hasBrand` 1050 · CDs_and_Vinyl/`hasRecordLabel` 1050 | `LATIN` = CDs_and_Vinyl/`hasGenre` 2180 |
| `Franklin Sports` | 1/2 jetons | **1 934** | 1 934 | Sports_and_Outdoors/`hasBrand` 1934 | `Sports` = Sports_and_Outdoors/`hasSportType` 2886 · `Sports` = Sports_and_Outdoors/`hasPattern` 411 |



---

Détail par catégorie : un fichier `<CATEGORIE>.md` par catégorie. Vocabulaires complets : `listes/<CATEGORIE>.txt`. Mesures brutes : `mesures.csv`.

