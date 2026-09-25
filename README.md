# Construction de datasets tri-modaux Amazon (image / texte / KG)

Chaîne de traitement générique qui transforme les métadonnées **Amazon Reviews 2023**
(McAuley-Lab) en un dataset tri-modal exploitable par un système de recommandation :

| Modalité | Fichier | Contenu |
|---|---|---|
| **KG** | `<CAT>.kg` | triplets TSV `nom_produit ⇥ relation ⇥ valeur` |
| — | `<CAT>.link` | `nom_produit ⇥ product_id ⇥ n_homonymes` |
| **Texte** | `<CAT>.text` | `product_id ⇥ titre + description nettoyés` |
| **Image** | `<CAT>.image` | `product_id ⇥ variante ⇥ URL` |
| Audit | `<CAT>.report.json` | réduction par relation, statistiques de rejet |
| Audit | `<CAT>.valuemap.json` | canonicalisation apprise (variante → forme retenue) |

---

## 1. Installation

```bash
pip install pyyaml            # seule dépendance obligatoire
pip install zstandard         # optionnel, pour les fichiers .zst
```

Python ≥ 3.9. Aucune autre bibliothèque : le script est autonome.

## 2. Utilisation en trois temps

### a) Explorer une catégorie (mode `discover`)

```bash
python build_trimodal_kg.py discover -i meta_Automotive.jsonl.gz --sample 50000 -o out/
```

Sur un échantillon, le script :

- liste tous les attributs présents (`details/*`, `categories`, `store`, …) avec
  couverture, cardinalité, unicité, longueur moyenne ;
- **recommande** ceux qui sont utiles à la recommandation et écarte les autres en
  donnant la raison (quasi-identifiant, texte libre, valeur constante, couverture
  trop faible, liste noire) ;
- **détecte les redondances entre attributs** en comparant les *ensembles* de valeurs
  (les champs multivalués sont découpés avant comparaison — c'est ce qui fait
  ressortir `details/Actors` ⟷ `details/Starring` avec un Jaccard de 1.0) ;
- imprime un **squelette YAML prêt à coller** dans `configs/categories.yaml`.

Le détail complet part dans `out/<CAT>.discovery.json`.

### b) Ajuster la configuration

`configs/categories.yaml` décrit, par catégorie, les relations du KG :

```yaml
hasPageRange:
  sources: ["details/Print length", "details/Hardcover", "details/Paperback"]
  first_source_only: true          # ← fusion des attributs redondants
  ops:
    - {op: parse_pages_bin, rules_ref: books.page_bins, raw_relation: hasPageCount}
```

`first_source_only: true` (défaut) est le mécanisme de **normalisation des noms de
relations** : plusieurs clés sources, une seule relation en sortie, la première
clé renseignée gagne. C'est ainsi que `Hardcover` / `Paperback` / `Print length`
deviennent `hasPageRange`, et `Actors` / `Starring` deviennent `hasActor`.

### c) Construire

```bash
# une catégorie
python build_trimodal_kg.py build -c configs/categories.yaml \
    --category Books -i meta_Books.jsonl.gz -o out/

# les 12 catégories d'un coup (la catégorie est déduite du nom de fichier)
python build_trimodal_kg.py build -c configs/categories.yaml --all \
    -i "data/meta_*.jsonl.gz" -o out/ --gzip

# vérifier la config avant de lancer un gros job
python build_trimodal_kg.py validate -c configs/categories.yaml
```

Options utiles : `--limit N` (test rapide), `--gzip`, `--single-pass`
(désactive l'apprentissage des variantes : 2× plus rapide, nettement moins précis),
`--counter-cap` (mémoire allouée aux compteurs de variantes).

---

## 3. Normalisation des valeurs

Le pipeline `ops` s'applique valeur par valeur. Opérations disponibles :

| Opération | Rôle |
|---|---|
| `fix_encoding` `strip_html` `collapse_ws` `strip_chars` | nettoyage (appliqué par défaut) |
| `lower` `upper` `title_case` `truncate` `strip_parenthetical` | mise en forme |
| `split_multi` | découpe `"A, B, C"` en trois valeurs, sans condition |
| **`split_smart`** | **découpe en plusieurs triplets, en décidant si le séparateur sépare vraiment** |
| `map` `regex_map` `prefix_map` | tables explicites (couleurs, studios, genres, éditeurs…) |
| `drop_values` `drop_matching` `drop_long` `drop_numeric` `keep_matching` | filtrage |
| `person_name` | noms de personnes : Mc/Mac/O', initiales, particules, rejet des sociétés |
| `keep_roles` | **sélectionne** une personne par son rôle : `"Nora Roberts (Author), Sal Murdocca (Illustrator)"` → `Nora Roberts` |
| **`strip_roles`** | **nettoie** un nom de sa fonction et des étiquettes de fiche : `"Wayv (Artist) Format: Audio Cd"` → `Wayv` |
| `language_base` | `"English (Dolby Digital 5.1)"` → `English` + relation dérivée `hasAudioFormat` |
| `parse_pages_bin` `parse_runtime_bin` `parse_numeric_bin` | parsing + catégorisation |
| **`normalize_dimensions`** | `48*48` `48cm*48cm` `48"x48"` `12-x-12-inch` → une écriture, une unité |
| `category_path` | profondeur de l'arbre de catégories |
| **`canon_by_freq`** | **apprend les variantes et retient la forme la plus fréquente** |
| **`fold_by_prefix`** | `Bloomsbury Publishing PLC` → `Bloomsbury` |
| **`fold_partial_names`** | `Rowling` → `J.K. Rowling` si le patronyme est non ambigu |
| `min_support` | supprime les valeurs trop rares (bruit) |
| `max_values` | plafonne le nombre de valeurs par produit |

### Découpage multi-valeurs : `split_smart`

Une valeur composée doit produire **plusieurs triplets** :

```
Casablanca   hasCategory   Action & Adventure
        ->   Casablanca    hasCategory   Action
             Casablanca    hasCategory   Adventure
```

Mais le même caractère ne sépare pas toujours : `Bath & Body Works` est **une** marque,
`Johnson & Johnson` **une** société, `Simon & Garfunkel` **un** duo. Aucune règle
syntaxique ne distingue ces cas — la décision se prend sur le **contenu de l'attribut**,
donc par relation dans `categories.yaml` :

| Paramètre | Effet |
|---|---|
| `strong: [";", "|", ","]` | séparateurs toujours coupés |
| `weak: [" & ", " and ", "/"]` | séparateurs ambigus, soumis au mode |
| `mode: always` | coupe aussi les `weak`. **Pour les taxonomies** — `hasCategory`, `hasGenre` — où `&` veut toujours dire « et » |
| `mode: evidence` (défaut) | ne coupe un `weak` que si **chaque fragment existe seul** ailleurs dans la même relation, avec au moins `min_evidence` occurrences |
| `keep_whole_ref` | liste d'exceptions explicites (`common.keep_whole`) |

Le mode `evidence` protège les noms propres sans table à écrire : `Action` et `Adventure`
sont des genres attestés donc on coupe ; `Bath` et `Body Works` ne sont pas des marques
attestées donc on garde. Deux garde-fous s'ajoutent : deux fragments **identiques** ne
sont jamais séparés (`Johnson & Johnson`), et un `&` **sans espaces** n'est pas candidat
(`AT&T`, `H&M`).

Mesuré sur Baby_Products : sur 81 catégories composées, le mode `evidence` n'en coupait
que 10 — trop prudent pour une taxonomie, d'où `mode: always` sur `hasCategory`.
`Blankets & Swaddling` (18 338 produits) donne désormais `Blankets` + `Swaddling`.

### Dimensions : une seule écriture, une seule unité

Une même taille s'écrit de dizaines de façons dans les métadonnées Amazon. Toutes
celles-ci désignent la même chose et donnent désormais **une seule valeur** :

```
48*48   48 * 48   48x48   48 x 48   48×48   48cm*48cm   48 cm x 48 cm
48-x-48-cm   48 by 48 cm                                    ->  48 x 48 cm

12x16 inches   12x16inch   12-x-16-inch   30" x 40"
47x47 inch (pack of 1)   large 46'' x 46''   30x40cm/12x16inch
small 4x1.5 inch   12 x 12 inch - 25 sheets    ->  converties en cm
```

L'opération cherche l'expression dimensionnelle à trois niveaux : la valeur
entière, puis chaque côté d'un `/` (Amazon écrit parfois la même mesure dans les
deux systèmes), puis une portion contiguë de la valeur.

Deux garde-fous évitent d'inventer des mesures :

- une **unité qui n'est pas une longueur** disqualifie la valeur entière —
  `146 x 38 month`, `2 x 3 pack`, `4 x 6 count` sont refusés, pas tronqués ;
- **plus de dimensions que `max_dims`** est refusé : `1 x 2 x 3 x 4 cm` ne donne
  pas silencieusement `2 x 3 x 4 cm`.

Ce qui n'est pas une dimension traverse l'opération intact — indispensable, car
`hasSize` porte aussi `Small`, `One Size`, `XL`.

Un cas vérifié dans la source : Amazon écrit indifféremment `7.5 inches` et
`7 5 inch` pour la même mesure. La seconde forme est lue comme un décimal.

Mesuré sur Arts_Crafts_and_Sewing : `hasSize` passe de 4 854 valeurs brutes à
3 273 (au lieu de 3 558 sans cette opération).

### Les trois mécanismes non supervisés

Ils tournent en **deux passes** (une passe d'apprentissage, une passe d'écriture) et
évitent d'écrire à la main des tables interminables :

1. **`canon_by_freq`** regroupe les valeurs par clé insensible à la casse, aux accents
   et à la ponctuation, puis retient la forme de surface la plus fréquente du groupe.
   `Red / red / RED` → `Red`. Avec `tight: true`, les espaces sont aussi ignorés :
   `J. K. Rowling / JK Rowling / J.K.Rowling / jkrowling` → une seule forme.
2. **`fold_by_prefix`** absorbe une valeur longue dans une valeur plus courte et plus
   fréquente dont elle est le prolongement (alignement sur les mots entiers).
3. **`fold_partial_names`** rattache un nom tronqué au nom complet correspondant,
   **uniquement si le patronyme est non ambigu dans le corpus** — `King` reste seul
   si `Stephen King` et `Tabitha King` coexistent.

Ce qui reste à la charge des tables (`configs/rules/*.json`) : les équivalences que
la statistique ne peut pas deviner — `R` → `Red`, `rouge` → `Red`,
`Columbia Pictures` → `Sony Pictures`, `Mystery & Thrillers` → `Thriller`.

### Correction des tables de mappings existantes

`normalisation_rules.json` (fourni) contient des cycles : `Chloe Sevigny → Chlo Sevigny`
et `Chloë Sevigny → Chloe Sevigny`, `Benoit Magimel → Benoît Magimel` et
`Benoît Magimel → Benot Magimel`, etc. Appliquer une telle table naïvement boucle ou
produit un résultat dépendant de l'ordre d'itération.

Le script construit donc des **clusters** (union-find) et élit un représentant par
cluster : forme accentuée valide d'abord, puis la cible la plus souvent désignée par
la table, puis la forme la plus courte. Sur les règles Movies fournies :
**385 mappings → 347 formes canoniques, 10 chaînes/cycles résolus**.

---

## 4. Fichiers `.kg` et `.link`

Le sujet des triplets est le **nom du produit**, comme demandé. Plusieurs produits
pouvant porter le même nom, `<CAT>.link` fait le lien :

```
# product_name                            product_id     n_homonyms
Harry Potter and the Sorcerer's Stone     B00BK00003     213
```

`n_homonyms` = nombre de produits partageant ce nom exact. Si vous préférez un sujet
non ambigu dans le KG, passez `subject.disambiguate: true` dans la config : le sujet
devient alors `Titre ##B00BK00003` pour les seuls titres en doublon.

Le fichier `.text` et le fichier `.image` sont indexés par **`product_id`**
(`parent_asin`), donc joignables au `.kg` via le `.link`.

---

## 5. Les 12 catégories

| Catégorie | Statut de la config |
|---|---|
| Books | **spécifiée** — attributs et règles fournis par le projet |
| Movies_and_TV | **spécifiée** — reprend le rapport de normalisation existant (sert de patron) |
| All_Beauty, Beauty_and_Personal_Care | socle générique + `hasSkinType`, `hasScent` |
| Amazon_Fashion, Clothing_Shoes_and_Jewelry | socle + `hasFitType`, tailles étendues |
| Arts_Crafts_and_Sewing | socle + `hasCraftType` |
| Automotive | socle + `hasVehicleFitment`, `hasFinishType` |
| Baby_Products | socle + `hasAgeRange`, `hasSafetyFeature` |
| CDs_and_Vinyl, Digital_Music | `hasArtist`, `hasRecordLabel`, `hasGenre`, `hasMediaFormat` |
| Cell_Phones_and_Accessories | socle + `hasCompatibility`, `hasConnectivity`, `hasOperatingSystem` |
| Electronics | idem + `hasScreenSize`, `hasResolution` |

Le **socle générique** (`_generic`) couvre `hasBrand`, `hasColor`, `hasSize`,
`hasMaterial`, `hasDepartment`, `hasStyle`, `hasItemForm`, `hasSpecialFeature`,
`hasAgeRange`, plus trois signaux collaboratifs (`hasPriceRange`, `hasRatingLevel`,
`hasPopularity`) faciles à désactiver (`hasPriceRange: null`).

> Les listes d'attributs des 10 catégories non spécifiées sont des **hypothèses
> raisonnables construites sur le schéma Amazon 2023**, volontairement tolérantes
> (jokers `details/*Color*`). Lancez `discover` sur chaque fichier réel avant de
> produire le dataset final, et ajustez : c'est le rôle du mode découverte.

---

## 6. Passage à l'échelle

- Lecture **en flux** : jamais plus d'un produit en mémoire ; `.gz` et `.zst` lus
  directement, aucune décompression sur disque.
- Deux passes sur le fichier d'entrée quand une opération apprend (`canon_by_freq`,
  `fold_*`, `min_support`). `--single-pass` supprime la première.
- Compteurs de variantes bornés : au-delà de `--counter-cap` (3 M par défaut), les
  hapax sont élagués périodiquement, ce qui plafonne la mémoire sur Books (4,4 M
  produits) et Clothing (7,2 M).
- Le comptage des homonymes conserve un dictionnaire des titres : sur les très
  grosses catégories, comptez ~1 Go et utilisez `--homonyms off` si nécessaire.

---

## 7. Tests

```bash
python tests/make_fixtures.py          # jeux de test synthétiques réalistes
python tests/test_normalisation.py     # tests unitaires des normaliseurs
python build_trimodal_kg.py build -c configs/categories.yaml --all -i tests/fixtures -o /tmp/out
```

Les fixtures reproduisent volontairement le désordre réel (`Red/red/RED/R/rouge`,
`Ian Mckellen/Ian McKellen`, `Sony Pictures Home Entertainment/SPHE/Sony`,
`Hardcover` vs `Print length`, `Harrison Ford` en valeur de studio, titres homonymes).

---

## 8. Arborescence

```
build_trimodal_kg.py            script unique (discover / build / validate)
audit_kg.py                   qualité du .kg produit : couverture, sous- et
                                sur-normalisation, pollution, score par relation
compare_attributes.py           confronte les résultats de `discover` au YAML :
                                attributs ratés, sources déclarées mais absentes
check_images.py              forme et validité HTTP des URL de la modalité image
download_meta.sh             téléchargement des métadonnées (HuggingFace)
configs/
  categories.yaml               attributs retenus et pipelines par catégorie
  rules/common_rules.json       couleurs, tailles, matières, langues, pays,
                                alimentation, fermetures, finitions, valeurs invalides
  rules/movies_rules.json       studios, genres, runtime, 385 mappings de personnes
  rules/books_rules.json        tranches de pages, éditeurs, formats, catégories
tests/
  make_fixtures.py              génération des jeux de test
  test_normalisation.py         tests unitaires des normaliseurs
  test_split_smart.py           tests du découpage multi-valeurs et de keep_roles
```

## 9. Contrôle qualité

```bash
# qualité du graphe
python audit_kg.py -o out/ --all --resume

# la config colle-t-elle aux données réelles ?
python build_trimodal_kg.py discover -i "data/meta_*.jsonl.gz" -o out_discover/
python compare_attributes.py -c configs/categories.yaml -d out_discover/

# les URL d'images sont-elles ouvrables ?
python check_images.py -o out/ --reseau --n 100
```

`check_images.py` contrôle deux choses. **La forme**, sur tout le fichier : une URL
Amazon valide est `.../images/I/<identifiant d'image>[._<transformations>_].jpg`, où
l'identifiant **n'est pas l'ASIN du produit**. Mettre l'ASIN à cette place produit un
**400 Bad Request** — c'est le défaut qu'avaient les fixtures. **Le réseau**, sur un
échantillon : requêtes HEAD et répartition des codes HTTP.
