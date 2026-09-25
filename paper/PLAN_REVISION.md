# Plan de révision — réponse au rapport de relecture

Verdict reçu : *reject* en l'état, pour une raison principale — aucun résultat
expérimental. Les 19 points sont repris ici un par un, avec ce qu'il faut
faire, qui peut le faire, ce dont ça dépend, et ce que ça coûte en pages.

Légende « qui » : **moi** = faisable sans intervention ; **toi** = demande une
décision, un accès ou un travail humain ; **nous** = je prépare, tu tranches
ou tu exécutes.

## Contrainte transversale : la place

L'article est à 11,5 pages pour une limite de 12, annexes **comprises**. Le
relecteur demande environ trois pages d'ajouts (tableau de résultats,
comparaison frontale, matrice de recouvrement, encadré algorithme, table des
opérateurs, vocabulaire des relations, travaux liés, cadrage IR). Elles ne
tiennent pas. Il faut trancher entre :

- **un document supplémentaire** sur Zenodo/GitHub pour le vocabulaire des
  relations, la table des opérateurs et l'effet des lexiques sur toutes les
  catégories — le papier n'en garde qu'un résumé et un pointeur ;
- **couper** encore dans le texte (état de l'art, normalisation) ;
- **repasser les figures 1–2 en pleine largeur** comme le suggère le point 17,
  ce qui coûte une page de plus.

→ **Décision à prendre par toi avant de commencer les ajouts.**

---

## BLOQUANTS

### 1. Aucun résultat expérimental — qui : nous — le point qui décide du verdict

Ce qu'il faut : Recall@20 / NDCG@20, quatre systèmes, trois catégories,
écart-type sur cinq graines.

Dépendances :
- les **fichiers d'interactions** Amazon Reviews 2023 (`<CAT>.jsonl.gz` des
  reviews, pas les `meta_`) — tu n'as téléchargé que les métadonnées ;
- un environnement d'entraînement avec GPU ;
- ton dossier `TensorRec` contient déjà des configs RecBole pour BPR, CKE,
  KGAT, KGCN, KGNNLS, KTUP, MKR, RippleNet, CFKG sur une version antérieure
  d'Amazon-M3KG (`*_Amazon-M3KG-*.yaml`), et `Generate_kg_and_inter_files.py`
  qui factory les `.kg` / `.inter` RecBole. Ce chemin est déjà tracé.

Ce que je fais : un script `export_recbole.py` qui, à partir des sorties v2
et d'un fichier de reviews, produit les `.inter`, `.kg`, `.link` au format
RecBole avec le filtrage 5-core et le découpage chronologique par utilisateur
figé (voir 8). Les trois catégories : la plus dense, la médiane, la plus
éparse du tableau 4.

Ce que tu fais : télécharger les reviews des trois catégories, lancer les
entraînements, me donner les chiffres. Je mets le tableau dans le papier.

Coût pages : +0,4 (un tableau 3 × 4 × 2).

### 2. Comparaison frontale avec Amazon-KG v2.0 — qui : nous

Même protocole, même modèle, sur Books et Movies, avec le KG d'Amazon-KG v2.0
d'un côté et le nôtre de l'autre. Tu as déjà `CKE_Amazon-KG-5core-Books.yaml`
et `KGAT_Amazon-KG-5core-Movies_and_TV.yaml` dans TensorRec : la moitié du
travail existe.

Point d'attention : Amazon-KG v2.0 ne couvre que 3 672 films et 1 345 livres.
La comparaison doit se faire **sur l'intersection des items**, sinon on compare
des jeux d'interactions différents. Je prépare l'intersection.

Ce que je fais : script d'intersection + export des deux KG au même format.
Ce que tu fais : entraînements.

Coût pages : +0,2 (deux lignes de plus dans le même tableau).

### 3. Correction des triplets par annotation manuelle — qui : nous

Échantillon stratifié de ~1 000 triplets (par catégorie et par relation), deux
annotateurs, κ de Cohen, précision avec intervalle de confiance.

Ce que je fais : `echantillonner_annotation.py` — tirage stratifié
reproductible (graine fixée), feuille d'annotation CSV avec le titre du produit
en contexte, et le script qui calcule κ et la précision par relation avec
intervalle de Wilson à 95 %.

Ce que tu fais : trouver un second annotateur, annoter (~1 000 lignes × 2, une
demi-journée chacun).

Coût pages : +0,25 (un petit tableau précision par famille de relations).

### 4. Fuite `hasPopularity` / `hasRatingLevel` — qui : moi

Ces deux relations sont dérivées de `average_rating` et `rating_number`, des
agrégats calculés par Amazon sur **toutes** les reviews, y compris celles qui
finiront dans le split de test. Le relecteur a raison : c'est une fuite pour
tout modèle KG-aware.

Ce que je fais : les sortir du `.kg` vers un fichier `<CAT>.signal` séparé,
avec avertissement en tête de fichier, sans reconstruction (post-traitement
dans `finalize.sh`) ; corriger les comptes du rapport ; une phrase dans §3
et §8.

Coût pages : +0,05.

### 5. Périmètre des catégories — qui : moi, en cours

Le tableau 4 listait 9 catégories parce que la reconstruction v2 était en
cours au moment de la relecture. Les 15 seront présentes à la fin des
constructions ; `finalize.sh` régénère le tableau automatiquement. Aucune
distinction « traitées / publiées » à faire : tout est publié.

Coût pages : +0,15 (six lignes).

### 6. Artefacts manquants — qui : nous

- Résumé : `\todo{N}` masqués → cellules vides. **Moi**, tout de suite :
  macros `\nbCategories` etc.
- Contribution 4 vide : **moi**, une fois les résultats du point 1 connus.
- Remerciements vides : **toi** (financements).
- DOI Zenodo : **toi** — réserver le DOI (Zenodo le donne avant publication)
  et créer le lien de relecture anonyme. Je fais le dépôt des fichiers si tu
  me donnes le compte.
- Dépôt GitHub : **toi** pour la création, **moi** pour le contenu (README,
  schéma des fichiers, notebook).

---

## MAJEURS

### 7. Matrices de recouvrement cross-domain — qui : moi (entités) / nous (utilisateurs)

- Entités KG partagées entre paires de catégories : calculable dès la fin de
  la reconstruction, depuis les `.kg`. Je l'écris maintenant, il tournera
  après. C'est l'analyse la plus rentable du rapport, le relecteur a raison.
- Utilisateurs partagés : demande les fichiers de reviews (point 1).

Coût pages : +0,4 (une matrice 15 × 15 en demi-page, ou une figure heatmap).

### 8. Splits publiés — qui : moi (script) / toi (données)

Le découpage 5-core chronologique par utilisateur, figé et livré avec la
ressource. Même dépendance que le point 1 : les reviews. Le script
d'export du point 1 les produit.

Coût pages : 0 (une phrase dans §7).

### 9. « Learned from the corpus » vs règles manuelles — qui : moi

Deux livrables :
- une **table des opérateurs** (nom, ce qu'il apprend, ses seuils, où il
  s'applique) — je la génère depuis la config ;
- la **part des triplets issus d'opérateurs appris vs manuels**, calculée
  depuis les `op_stats` des rapports.

Et réécrire §4 autour d'un encadré Algorithme (deux passes : apprentissage,
application), les anecdotes devenant des illustrations — répond aussi au
point 18.

Coût pages : +0,5 dans le papier si la table y va ; 0 si elle va en
supplément.

### 10. Schéma du graphe — qui : moi

- Vocabulaire des relations par catégorie, avec provenance : je le génère
  depuis les rapports (`generate_tables.py`). 15 catégories × 11 à 42
  relations = trop long pour le papier → document supplémentaire, le papier
  en donne le principe et deux exemples.
- Justification du TSV : une phrase (format lu par RecBole et par tout outil,
  aucune dépendance).
- Export N-Triples : j'ajoute `export_ntriples.py` — c'est mécanique, et ça
  ferme l'objection. Alignement schema.org : une table de correspondance des
  relations globales (`hasBrand` → `schema:brand`, etc.) dans le supplément.

Coût pages : +0,15.

### 11. Travaux liés incomplets — qui : moi

À add_edge et à positionner : AutoKnow (Dong et al., KDD 2020), OpenTag
(Zheng et al., KDD 2018), CERES (Lockard et al., VLDB 2018), MMKG (Liu et
al., ESWC 2019), Richpedia (Wang et al., 2020), VisualSem (Alberts et al.,
2021), MMpedia (Wu et al., ISWC 2023), OGB (Hu et al., NeurIPS 2020).

Le positionnement contre AutoKnow est le plus important : AutoKnow construit
un KG produit **à partir du catalogue interne d'Amazon**, avec des données et
des signaux non publics, et n'est pas distribué. Nous : données publiques,
pipeline publié, ressource distribuée. Le contraste est net et à écrire en
trois phrases.

Je rédige les entrées bib ; **tu vérifies** les références (je les écris de
mémoire).

Coût pages : +0,3.

### 12. Crédibilité du score d'audit — qui : moi

Faire tourner `audit_kg.py` sur Amazon-KG v2.0 (Books, Movies) et sur
Amazon-Book de KGAT. Le format diffère (préfixes `res:`/`cat:`), il faut un
petit adaptateur. Si le contraste est net, une ligne dans le tableau 4 ; sinon
il faut le dire et affaiblir la revendication.

Coût pages : +0,1.

### 13. Pérennité des images — qui : moi

- Taux de lien mort observé : `check_images.py` fait déjà des HEAD sur un
  échantillon ; je l'étends à un tirage stratifié par catégorie et je
  rapporte le taux avec la date.
- Script de récupération avec reprise : je l'écris (`fetch_images.py`,
  reprise sur interruption, journal des échecs).
- Checksums : impossible sans télécharger les images ; on livre les checksums
  **des fichiers de la ressource**, pas des images. À dire tel quel.

Coût pages : +0,1.

### 14. Licence amont — qui : toi (vérification) / moi (rédaction)

Amazon Reviews 2023 est distribué par le McAuley Lab ; il faut citer sa
licence exacte et affirmer la compatibilité de la redistribution dérivée. Je
n'invente pas une licence : **tu vérifies la page du jeu de données**, je
rédige la phrase.

Coût pages : +0,05.

---

## MOYENS ET FORME

### 15. Tableau 1 — qui : moi, fait

Doublon 3 846 corrigé : MovieLens-1M a 2 445 items chez RippleNet ; 3 846
est le Last.FM de KGCN (la citation était fausse aussi, KGAT au lieu de KGCN).
Amazon-Book : 2,56 M de triplets, pas 2,24 M. Corrigé de mémoire des articles,
**à vérifier par toi ligne par ligne**, le `\todo` le dit.

### 16. Tableau 3 lu comme du cherry-picking — qui : moi

Donner l'effet des lexiques sur les 15 catégories. Pour la population
(`hasTargetAudience`) il s'applique partout ; pour type/couleur/taille il ne
s'applique qu'à la mode et la musique, par construction — à dire. Je calcule
avant/après depuis `reports_v1/` et les rapports v2.

Coût pages : 0 (supplément) ou +0,3.

### 17. Figures 1–2 illisibles à l'impression — qui : toi

Le rendu actuel est celui que tu as choisi (ton code, police 17/12, deux
panneaux par ligne), et il donne 2,9 pt sur la page. Le relecteur le juge
illisible. Options : pleine largeur (5,8 pt, +1 page), ou moins de nœuds.
**C'est ton arbitrage**, je ne le referai pas seul.

### 18. Style — qui : moi

Retirer les formules aphoristiques répétées, garder une ou deux. Restructurer
§4 autour de l'algorithme (avec le point 9).

Coût pages : 0 ou négatif.

### 19. Cadrage IR — qui : moi

Un paragraphe sur les usages hors recommandation : recherche produit à
facettes, expansion de requête e-commerce, ranking multimodal, évaluation de
l'extraction d'attributs.

Coût pages : +0,25.

---

## Ordre d'exécution proposé

| # | tâche | qui | dépend de | statut |
|---|---|---|---|---|
| 15 | tableau 1 | moi | — | **fait** |
| 6a | macros du résumé | moi | — | à faire, immédiat |
| 4 | fuite popularité/note → `.signal` | moi | — | à faire, immédiat |
| 5 | 15 catégories dans le tableau 4 | moi | fin des builds (~16 h 30) | automatique |
| 11 | travaux liés + AutoKnow | moi | — | à faire |
| 12 | audit sur Amazon-KG v2.0 | moi | — | à faire |
| 9 | table des opérateurs + part appris/manuel | moi | — | à faire |
| 10 | vocabulaire des relations + N-Triples | moi | fin des builds | à faire |
| 7a | matrice d'entités partagées | moi | fin des builds | à faire |
| 13 | liens morts + script de récupération | moi | fin des builds | à faire |
| 16 | lexiques sur 15 catégories | moi | fin des builds | à faire |
| 18, 19 | style, cadrage IR | moi | décision place | à faire |
| 3 | échantillon d'annotation | nous | fin des builds | je prépare |
| 1, 8 | export RecBole + splits | nous | **reviews à télécharger** | je prépare |
| 2 | intersection Amazon-KG | nous | reviews | je prépare |
| 7b | utilisateurs partagés | nous | reviews | après 1 |
| 14 | licence amont | nous | ta vérification | en attente |
| 6b | DOI, GitHub, remerciements | toi | — | en attente |
| 17 | figures | toi | ta décision | en attente |
| — | place : supplément ou coupes | toi | — | **à trancher d'abord** |

## Ce dont j'ai besoin de toi pour débloquer

1. La décision sur la place (supplément Zenodo, coupes, ou figures pleine
   largeur).
2. Les fichiers de reviews des trois catégories retenues pour les
   expériences, plus Books et Movies pour la comparaison frontale.
3. La page de licence d'Amazon Reviews 2023.
4. Un compte Zenodo et un dépôt GitHub.
5. Un second annotateur pour le point 3.

## État au 2026-09-11, 18:00

| Point | État | Où |
|---|---|---|
| 4 fuite signaux | fait | `finalize_outputs.py` -> `.signal` ; §3, §8 réécrits |
| 5 périmètre | automatique | `paper/finalize.sh` attend les 15 rapports (3 en cours : Fashion, Clothing, Cell Phones) |
| 6a tri-modal | fait | `finalize_outputs.py`, colonne *Kept* du tableau 4 |
| 7a recouvrement entités | fait, non inséré | `analyze_overlap.py` -> `tables/overlap.tex` (attend la décision de place) |
| 7b utilisateurs partagés | à faire | dépend des avis (9/15 téléchargés) |
| 8 splits figés | script fait | `export_recbole.py` (filtre produits retenus, 5-core, chrono 80/10/10) ; `run_recbole_export.sh` attend la fin de finaliser puis exporte tout ce qui a des avis ; testé All_Beauty, Baby |
| 9 opérateurs | fait | `tables/operators.tex`, `learned_share.py`, §4 « Procedure » |
| 10 schéma | fait, table non insérée | `relation_vocabulary.py` -> `tables/vocabulary.tex`, `supplement/full_vocabulary.md` ; **N-Triples** : `export_ntriples.py` (schema.org via owl:equivalentProperty), branché dans finaliser |
| 11 travaux liés | fait | §2, 8 entrées bib à vérifier |
| 12 audit sur Amazon-KG | à faire | intersection produits déjà exportée par `run_recbole_export.sh` (`Books_amazonkg`, `Movies_and_TV_amazonkg`) |
| 13 pérennité images | fait | `measure_dead_links.py` (300 URL/cat., Wilson 95 %, date) -> macros `\tauxLiensMorts`… ; `fetch_images.py` (reprise, journal des échecs) ; §8 réécrit sur macros |
| 15 tableau 1 | fait | |
| 16 effet v1->v2 | fait | `paper/v2_effect.py` -> `tables/v2_effect.tex` (non insérée) + macros dans §4 |
| 18 style | fait | aphorismes retirés §4, §5, §6, §8 ; chiffre Movies à l'échelle (456 505) |
| 19 cadrage IR | attend | décision de place |
| 1, 2, 3, 6b, 14, 17 | toi / nous | |

Pages : 13,3 (références en p. 14) avant insertion de toute nouvelle table.

## État au 2026-09-12, 09:00

- 15/15 catégories construites, filtrées, N-Triples, RecBole (Clothing compris) ; finalisation terminée 08:14.
- Article à **12 pages** (références p. 13) : §2 et §4 recoupés, table des fichiers en texte, listing Python condensé, table des opérateurs en scriptsize ; tables titres / effet v2 / recouvrement / utilisateurs / interactions / vocabulaire dans `supplement/supplement.tex` (4 p.), compilé par finalize.sh.
- §5 : paragraphes cross-domain (entités + utilisateurs) et interactions (perte Movies 44,5 %, 5-core vide Fashion/Digital Music), sur macros (`analyze_overlap.py`, `analyze_shared_users.py`, `paper/interaction_macros.py`).
- **Sous-ensemble Amazon-KG identique** : `build_amazonkg_subset.py` -> `out_amazonkg/recbole/{Books,Movies_and_TV}/` : leurs produits (8 696 / 4 896, tous retrouvés : 2023 puis 2014), leur `.inter`, notre `.kg` (74 387 / 65 249 triplets ; 8,56 / 13,62 par produit) et le leur recopié à côté (80 684 / 151 515). Point 2/12 prêt pour les expériences.
- `out_final/recbole/*_amazonkg/` (intersection sur avis 2023) désormais obsolètes : à supprimer.

## État au 2026-09-15, 06:10 — face-à-face terminé

- 48 runs + 6 CFKG Movies refaits à patience 50 (M3KG_vs_AmazonKG/results/, `final_results.md`) ; modèles retenus CKE, CFKG, KGCN, RippleNet (KGNNLS ≡ KGCN sur notes binaires ; MKR et KTUP retirés).
- Table `tables/head_to_head.tex` : 16 cases — 9 égalités, 2 pour M3KG (CFKG Books), 5 pour Amazon-KG (KGCN Books, CFKG Movies recall, RippleNet Movies). Paragraphe §6 « equality with half the entities » écrit ; note de protocole CFKG (patience 30/50).
- Article à 12,75 pages : 39 lignes à retirer (figure 2 en demi-hauteur, §1).
