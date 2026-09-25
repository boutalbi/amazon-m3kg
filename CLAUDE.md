# Projet — Construction de datasets tri-modaux Amazon pour la recommandation

## 1. Objectif

Produire, pour n'importe quelle catégorie de produits Amazon, un dataset **tri-modal**
destiné à entraîner un système de recommandation multimodal :

- **Image** : URL de l'image produit, extraite des métadonnées.
- **Texte** : titre concaténé à la description, nettoyé.
- **KG** : graphe de connaissances construit à partir des attributs des métadonnées.

Source de données : **Amazon Reviews 2023** (McAuley-Lab), fichiers `meta_<CAT>.jsonl.gz`.

12 catégories targets : `All_Beauty`, `Amazon_Fashion`, `Arts_Crafts_and_Sewing`,
`Automotive`, `Baby_Products`, `Beauty_and_Personal_Care`, `Books`, `CDs_and_Vinyl`,
`Cell_Phones_and_Accessories`, `Clothing_Shoes_and_Jewelry`, `Digital_Music`, `Electronics`.
`Movies_and_TV` sert de patron de référence (un travail de normalisation manuel existait déjà dessus).

## 2. La difficulté centrale : normaliser le KG

Les métadonnées Amazon sont très sales. Trois problèmes à process_category, dans cet ordre :

1. **Sélection des attributs** — ne retenir que ceux susceptibles d'améliorer la
   recommandation. Écarter identifiants, texte libre, dimensions, rangs de vente.
2. **Normalisation des NOMS de relations** — plusieurs attributs désignent la même
   information et doivent fusionner en une relation unique.
   Exemples confirmés : `details/Actors` ≡ `details/Starring` (acteurs) ;
   `details/Hardcover` ≡ `details/Paperback` ≡ `details/Print length` (nombre de pages).
3. **Normalisation des VALEURS** — une même entité s'écrit de N façons.
   Exemples : `Red / red / RED / R / rouge` ; `J. K. Rowling / JK Rowling / J.K.Rowling /
   jkrowling / Rowling` ; `Sony Pictures Home Entertainment / SPHE / Sony / Columbia Pictures`.
   Les valeurs numériques doivent être **catégorisées** (pages, durée de film).

## 3. Format de sortie exigé

Par catégorie, dans le répertoire de sortie :

| Fichier | Format |
|---|---|
| `<CAT>.kg` | `nom_produit ⇥ relation ⇥ valeur` (TSV, une ligne par triplet) |
| `<CAT>.link` | `nom_produit ⇥ product_id ⇥ n_homonymes` — **plusieurs produits peuvent porter le même nom** |
| `<CAT>.text` | `product_id ⇥ titre + description` |
| `<CAT>.image` | `product_id ⇥ variante ⇥ URL` |
| `<CAT>.report.json` | réduction par relation (valeurs brutes → valeurs normalisées) |
| `<CAT>.valuemap.json` | canonicalisation apprise : variante → forme retenue |

`product_id` = `parent_asin`. Le sujet des triplets est le **nom du produit** (choix imposé),
d'où la nécessité du `.link` pour lever les homonymes.

## 4. État actuel — v1.0 livrée le 2026-09-07

### Arborescence

```
build_trimodal_kg.py            script unique, autonome (~1900 lignes)
configs/
  categories.yaml               attributs retenus + pipelines, par catégorie
  rules/common_rules.json       couleurs, tailles, matières, langues, départements, valeurs invalides
  rules/movies_rules.json       studios, genres, runtime, 385 mappings de personnes
  rules/books_rules.json        tranches de pages, éditeurs, formats
tests/
  make_fixtures.py              génère des jeux de test synthétiques réalistes
  test_normalisation.py         tests unitaires des normaliseurs
README.md                       documentation complète
```

Dépendance obligatoire : `pyyaml`. Optionnelle : `zstandard`. Python ≥ 3.9.

### Trois sous-commandes

```bash
# Explorer une catégorie inconnue : scoring des attributs + détection de redondance
python build_trimodal_kg.py discover -i meta_Automotive.jsonl.gz --sample 50000 -o out/

# Construire une catégorie
python build_trimodal_kg.py build -c configs/categories.yaml --category Books \
    -i meta_Books.jsonl.gz -o out/

# Construire les 12 (catégorie déduite du nom de fichier)
python build_trimodal_kg.py build -c configs/categories.yaml --all \
    -i "data/meta_*.jsonl.gz" -o out/ --gzip

# Vérifier la config avant un gros job
python build_trimodal_kg.py validate -c configs/categories.yaml
```

Options : `--limit N`, `--single-pass`, `--gzip`, `--homonyms off`, `--counter-cap`.

### Mécanismes implémentés

**Fusion des noms de relations** — dans `categories.yaml` :

```yaml
hasPageRange:
  sources: ["details/Print length", "details/Hardcover", "details/Paperback"]
  first_source_only: true      # ← une relation, N clés sources, la 1re renseignée gagne
  ops:
    - {op: parse_pages_bin, rules_ref: books.page_bins, raw_relation: hasPageCount}
```

Les `sources` acceptent des jokers (`details/*Color*`).

**Normalisation des valeurs** — pipeline `ops`, 25 opérations disponibles :
`fix_encoding strip_html collapse_ws strip_chars lower upper title_case truncate
strip_parenthetical split_multi max_values drop_values drop_matching keep_matching
drop_long drop_numeric map regex_map prefix_map person_name language_base
parse_pages_bin parse_runtime_bin parse_numeric_bin category_path canon_by_freq
fold_by_prefix fold_partial_names min_support`.

Trois d'entre elles **apprennent sur les données en deux passes** (passe 1 = collecte des
variantes, passe 2 = écriture) :

- `canon_by_freq` — cluster par clé insensible casse/accents/ponctuation, retient la forme
  de surface la plus fréquente. `tight: true` ignore aussi les espaces
  (`J. K. Rowling` = `JK Rowling` = `jkrowling`).
- `fold_by_prefix` — `Bloomsbury Publishing PLC` → `Bloomsbury` (alignement sur mots entiers).
- `fold_partial_names` — `Rowling` → `J.K. Rowling`, **uniquement si le patronyme est non
  ambigu** dans le corpus (`King` reste seul si Stephen King et Tabitha King coexistent).

Les tables explicites (`configs/rules/*.json`) ne couvrent que ce que la statistique ne peut
pas deviner : `R`→`Red`, `rouge`→`Red`, `Columbia Pictures`→`Sony Pictures`,
`Mystery & Thrillers`→`Thriller`.

**Catégorisation numérique** :
- pages : `0-50 / 50-100 / 100-150 / 150-200 / 200+` ; valeur brute conservée en `hasPageCount`
- runtime : `Short Film (1-40) / Medium-Length (41-74) / Feature Film (75-149) / Epic Feature (150+)` ;
  valeur brute en `hasRuntimeMinutes`
- prix, note moyenne, nombre d'avis : bins définis dans `common_rules.json`

**Mode `discover`** — sur un échantillon : couverture, cardinalité, unicité, longueur moyenne
par attribut ; verdict RETENU/écarté avec motif ; détection de redondance par **comparaison
d'ensembles de valeurs** (les champs multivalués sont découpés avant comparaison, ce qui fait
ressortir `Actors ⟷ Starring` avec un Jaccard de 1.0) ; génération d'un squelette YAML à coller.

### Correctif important apporté aux règles héritées

Le `normalisation_rules.json` d'origine contient des **cycles** :
`Chloe Sevigny → Chlo Sevigny` et `Chloë Sevigny → Chloe Sevigny` ; idem Benoît Magimel,
Raffaella Carrà, Isabelle Carré. Appliqué naïvement, cela boucle ou donne un résultat dépendant
de l'ordre d'itération. Le script construit des clusters (union-find) et élit un représentant :
**forme accentuée valide > cible la plus souvent désignée par la table > forme la plus courte**.
Résultat : 385 mappings → 347 formes canoniques, 10 chaînes/cycles résolus.

### Validation réalisée

- `python tests/test_normalisation.py` : 30 assertions, toutes vertes.
- Build de bout en bout sur fixtures Books / Movies_and_TV / Amazon_Fashion.
  Réductions observées : éditeurs −98 %, acteurs −98 %, studios −77 %, couleurs −69 %,
  langues −57 %.

### Passage à l'échelle

Lecture en flux (jamais plus d'un produit en mémoire), `.gz`/`.zst` lus directement.
Compteurs de variantes élagués au-delà de `--counter-cap` (3 M par défaut).
Sur Books (4,4 M produits) et Clothing (7,2 M), prévoir ~1 Go pour le comptage des homonymes,
ou passer `--homonyms off`.

## 5. Ce qui reste à faire

1. **Prioritaire** — les listes d'attributs des 10 catégories autres que Books et Movies_and_TV
   sont des **hypothèses** fondées sur le schéma Amazon 2023, volontairement tolérantes (jokers).
   Il faut lancer `discover` sur chaque fichier `meta_*.jsonl.gz` réel et figer dans
   `categories.yaml` les clés réellement présentes.
2. Décider si `subject.disambiguate: true` (sujet = `Titre ##ASIN` pour les doublons) est
   préférable au sujet ambigu + `.link`. Actuellement `false`, conformément à la spécification.
3. Arbitrer sur les relations `hasPriceRange` / `hasRatingLevel` / `hasPopularity` : utiles en
   recommandation mais absentes des listes d'attributs initiales. Actives dans le socle
   générique, absentes de Books et Movies_and_TV. Se désactivent par `hasPriceRange: null`.
4. Brancher la sortie sur le pipeline d'entraînement (les fichiers `.text` et `.image` sont
   indexés par `product_id`, joignables au `.kg` via le `.link`).

## 6. Conventions de travail

- Documentation, commentaires de code et messages utilisateur **en français**, sans accents
  dans les identifiants Python.
- Le script doit rester **autonome** : un seul fichier `.py`, pas de package, dépendances
  minimales — il est destiné à tourner sur un cluster de calcul.
- Toute nouvelle règle métier va dans `configs/rules/*.json`, jamais en dur dans le code.
- Toute nouvelle opération de normalisation s'enregistre via le décorateur `@op("nom")` et
  doit être documentée dans l'en-tête de `categories.yaml` et dans le README.
