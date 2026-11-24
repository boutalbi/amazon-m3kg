# Audit des valeurs — synthèse

978 couples (catégorie, relation) examinés sur 33 catégories. **517 portent au moins un drapeau.**

Seuils : vocabulaire fermé ≤ 60 valeurs · explosion ≥ ×10 la médiane des autres catégories · hapax ≥ 50% · quasi-identifiant ≥ 0.50 · valeur longue > 80 caractères.

Référence des densités (colonne **attendu**, drapeaux F2 et F12) : comptes releves dans les .kg (passe precedente : mesures_passe1.csv).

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

---

Détail par catégorie : un fichier `<CATEGORIE>.md` par catégorie. Vocabulaires complets : `listes/<CATEGORIE>.txt`. Mesures brutes : `mesures.csv`.

