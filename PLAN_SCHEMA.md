# Schéma d'ontologie Amazon-M3KG — état, littérature, et ce qui reste à faire

Document de travail, 13 novembre 2026. Il résume la question posée (« notre
nomenclature de relations est-elle un schéma d'ontologie ? »), ce que la
littérature offrait déjà, ce qui a été construit en réponse, les défauts du
jeu de données que ce travail a mis au jour, et la liste de tâches qui en
découle.

---

## 1. Le point de départ

La section 10 du supplément s'intitule « Relation Vocabulary ». Elle liste
45 relations (sur **166** distinctes ; les 33 catégories complètes sont dans
`paper/supplement/full_vocabulary.md`) avec, pour chacune, le nombre de
catégories, le nombre de triplets, les clés de métadonnées d'origine, et un
alignement schema.org pour 10 d'entre elles.

**Ce n'était pas un schéma d'ontologie**, et la vérification a été faite, pas
supposée : `find` sur `*.owl`, `*.ttl`, `*.rdf`, `*.jsonld`, `*shacl*` sur
tout le dépôt ne rendait **aucun fichier**. Concrètement, il manquait :

| manquant | conséquence pour un réutilisateur |
|---|---|
| les classes | l'objet d'un `hasColor` est-il une chaîne, un nœud, une instance ? |
| `rdfs:domain` / `rdfs:range` | rien ne dit que `hasBrand` part d'un produit |
| la hiérarchie de propriétés | une seule subsomption existait, et elle était **consommée puis jetée** à la construction |
| les axiomes | aucune cardinalité, aucune disjonction, aucun SHACL |

Le seul élément formel publié était un `owl:equivalentProperty` vers
schema.org dans les `.nt.gz`, sur 29 relations — et il se révélera faux dans
un tiers des cas (§4).

**Point positif à noter d'emblée** : l'article ne surpromettait rien. Le mot
« ontology » n'apparaît nulle part dans les sections, le supplément ou les
tableaux, et le seul « schema » du texte est « schema.org ». Le titre
« Relation Vocabulary » disait exactement ce que la chose était. Aucune
correction de formulation n'est donc nécessaire pour éviter un reproche de
surinterprétation.

---

## 2. Les schémas existants, et ce que nous leur avons pris

Le principe adopté : **réutiliser avant de déclarer**. Inventer un vocabulaire
quand un standard existe est précisément ce qu'un relecteur de papier de
ressource reproche.

### 2.1 schema.org — le socle

La hiérarchie de types e-commerce de référence. **GoodRelations y a été
absorbée en novembre 2012** : les termes de l'ontologie e-commerce de Hepp
sont devenus des termes schema.org, avec un renommage partiel.

Le point décisif pour nous vient d'un exposé d'atelier W3C/GS1 : schema.org
*porte la hiérarchie et refuse les axiomes*. Il donne les termes, mais pas les
contraintes formelles ; le fichier OWL de GoodRelations reste nécessaire pour
celles-ci.

**C'est exactement notre trou complémentaire.** schema.org a les termes, nous
avions besoin des axiomes. Notre ontologie fournit donc domaine, co-domaine et
hiérarchie de propriétés, et aligne sur ses termes plutôt que d'en inventer.

### 2.2 GoodRelations — la source des axiomes

Ontologie légère pour l'échange de données e-commerce (produits, offres,
points de vente, prix, conditions). Dernière version autonome : V1.0,
2011-10-01. Ses concepts continuent d'évoluer dans la gouvernance schema.org.
Citée en `dct:source` dans notre en-tête d'ontologie.

### 2.3 GS1 Web Vocabulary — le précédent industriel

**Première extension externe de schema.org** (2016). Préfixe `gs1:`, version
ratifiée publiée sur `ref.gs1.org/voc`, sous licence Apache 2.0, disponible en
Turtle et JSON-LD, avec un paquet Python `rdflib-gs1`.

Deux choses en font un précédent utile : il couvre les propriétés produit
grand public, et **il déclare des `rdfs:domain`** (par exemple
`gs1:isSeedless` a pour domaine `gs1:FruitsVegetables`). C'est le modèle de ce
que nous faisons. Cité en `skos:closeMatch` sur notre classe produit.

### 2.4 SKOS — le plafond des valeurs

Un objet de `hasColor` n'est pas un littéral : c'est un terme normalisé
portant un `rdfs:label`, dans un vocabulaire contrôlé. C'est la définition
d'un `skos:Concept`. Toutes nos classes de valeur en héritent.

SKOS règle aussi la taxonomie : `hasSubtype` va du type large au type étroit
(« `Bag hasSubtype Clutch` »), ce qui est exactement la direction de
`skos:narrower` et l'inverse de `rdfs:subClassOf`.

### 2.5 OpenBG — le point de comparaison

Graphe de connaissances commercial ouvert d'Alibaba (ICDE 2023,
arXiv:2209.15214) : environ 2,6 milliards de triplets, plus de 88 millions
d'entités, plus d'un million de classes/concepts, 2 681 types de relations.
Son ontologie est **modelée sur les standards W3C** et formalisée avec Apache
Jena.

*Réserve de lecture* : les sources divergent sur sa structure (le PDF annonce
8 types de classes de base, un résumé secondaire parle de 3 classes majeures
et 5 types de concepts). À vérifier dans le papier primaire si nous le citons.

### 2.6 Le motif `additionalProperty` / `PropertyValue` — ce que nous avons refusé

schema.org propose d'attacher les caractéristiques sans propriété dédiée par
des paires `PropertyValue` via `additionalProperty`, et recommande d'employer
une propriété spécifique chaque fois qu'il en existe une.

**Nous ne prenons pas ce chemin**, et c'est délibéré : une paire
clé-valeur générique est illisible pour un modèle d'embedding de graphe, qui
consomme des relations nommées. Nous déclarons donc 166 relations nommées et
n'alignons que lorsque c'est vrai. La mention reste utile dans l'article : un
relecteur peut demander pourquoi nous n'avons pas pris la voie standard.

---

## 3. Ce qui a été construit

Trois fichiers, commit `28ff8e2`.

| fichier | rôle |
|---|---|
| `build_ontology.py` | génère le TTL depuis les sorties publiées |
| `check_ontology.py` | parse, complétude, entailments (rdflib) |
| `ontology/amazon-m3kg.ttl` | le schéma, 118 Ko |
| `ontology/README.md` | les décisions de modélisation |
| `vendor/schemaorg-current-https.jsonld` | dump officiel schema.org, 1,5 Mo, pour que la vérification soit reproductible |

**Rien n'est écrit à la main.** Chaque compte, chaque clé source, chaque
domaine et chaque alignement est lu de `out_final/reports/*.report.json` et de
`configs/categories.yaml`, pour que le fichier ne puisse pas décrire un graphe
autre que celui qui est publié.

### 3.1 Les chiffres

```
2 794 triplets          185 classes          169 propriétés d'objet
  7 classes de produit    8 familles de valeur
166 classes de valeur (une par relation) + 2 pour les signaux
 17 alignements forts    10 faibles    2 morts
  0 propriété sans domaine     0 sans co-domaine     0 IRI non déclarée
```

Familles de valeur : générique 95, tables 32, mesures 13, lexiques 9,
booléen 8, personnes 7, organisations 2.

### 3.2 La hiérarchie de classes sujet

```
cls:Product ⊑ schema:Product                              26 catégories
 └ cls:CreativeWorkProduct ⊑ schema:CreativeWork
    ├ cls:BookProduct ⊑ schema:Book                        Books, Kindle_Store
    ├ cls:MovieProduct ⊑ schema:Movie                      Movies_and_TV
    ├ cls:MusicAlbumProduct ⊑ schema:MusicAlbum            CDs_and_Vinyl, Digital_Music
    └ cls:SoftwareProduct ⊑ schema:SoftwareApplication     Software
       └ cls:VideoGameProduct ⊑ schema:VideoGame           Video_Games
```

**Pourquoi c'est l'apport central.** 18 des 19 alignements d'abord jugés
faibles échouaient sur le *domaine*, pas sur le type : schema.org déclare
`author` sur `CreativeWork`, `actor` sur `Movie`, `byArtist` sur `MusicAlbum`.
Un livre vendu sur Amazon est un produit **et** une œuvre. Ce n'était donc pas
un défaut d'alignement mais un défaut de typage de notre côté. Le typage fin
fait passer les alignements forts de **10 à 17**.

**La retenue est aussi importante que le gain** : `Toys_and_Games` porte
`hasLanguage` sans être une œuvre. Typer les jouets en `CreativeWork` pour
sauver un alignement serait tordre le modèle pour flatter un chiffre.
`hasLanguage` reste donc faiblement aligné, et c'est écrit dans le fichier.

### 3.3 La preuve que ça sert à quelque chose

Les nœuds de valeur des `.nt.gz` **ne portent aucun `rdf:type`**. Une
ontologie qui exigerait de réexporter 34 archives pour être utile ne serait
pas utilisable. `check_ontology.py` injecte *un seul* triplet de données,
`film hasActor "Robert De Niro"`, et ferme en RDFS :

```
le produit est : cls:MovieProduct, cls:CreativeWorkProduct, cls:Product,
                 schema:Movie, schema:CreativeWork, schema:Product
la valeur est  : cls:ActorValue, cls:PersonValue, cls:Value,
                 schema:Person, skos:Concept
rel:hasContributor restitué par la hiérarchie : True
schema:actor restitué par l'alignement        : True
```

Le `hasContributor` **revient**. La subsomption l'avait retiré à la
construction pour ne pas émettre De Niro deux fois sous deux relations ;
l'axiome `rdfs:subPropertyOf` le restitue par inférence. L'information jetée
au build est rendue par le schéma, sans toucher aux données.

---

## 4. Les défauts du jeu de données que ce travail a révélés

Classés par gravité. Chacun est vérifié, avec son emplacement exact.

### D1 — `owl:equivalentProperty` est une surpromesse, fausse 10 fois sur 29

**Gravité : haute.** C'est la seule assertion formelle que les données
publiées contiennent, et elle est largement fausse.

`owl:equivalentProperty` affirme que les deux propriétés ont la **même
extension**. Vérification des 29 contre le dump officiel :

| verdict | nombre | relations |
|---|---|---|
| tenable (`rdfs:subPropertyOf`) | 17 | `hasActor`, `hasArtist`, `hasAuthor`, `hasBrand`, `hasCountryOfOrigin`, `hasDirector`, `hasFormat`, `hasGenre`, `hasPattern`, `hasProducer`, `hasPublisher`, `hasReleaseType`, `hasScreenSize`, `hasSize`, `hasStudio`, `hasTargetAudience`, `hasWriter` |
| **faux** | 10 | `hasAgeRange`, `hasColor`, `hasEdition`, `hasLanguage`, `hasMaterial`, `hasMediaFormat`, `hasProductType`, `hasPublicationYear`, `hasRecordLabel`, `hasWeightCategory` |
| **morts** | 2 | `hasManufacturer`, `hasModel` — déclarés, absents du graphe |

Les deux cas les plus nets :

- `hasWeightCategory → schema:weight`. `schema:weight` attend un `Mass` ou un
  `QuantitativeValue` — un nombre et une unité. Notre objet est une **classe
  ordinale** qui a perdu les deux (15 valeurs distinctes au maximum).
- `hasAgeRange → schema:suggestedAge`. Cette propriété n'est pas déclarée sur
  `Product` du tout, mais sur `PeopleAudience` et `SizeSpecification`.

**Où** : `export_ntriples.py:138-140` écrit les triplets ;
`paper/relation_vocabulary.py:47-63` porte la table `SCHEMA_ORG` ;
`prepare_zenodo.py:191` l'annonce dans le README généré.

**Structure favorable** : les lignes d'alignement sont les **dernières** de
chaque `.nt.gz` (mesuré : lignes 9 417 à 9 422 sur 9 422 pour `Gift_Cards`).
Une correction chirurgicale par flux est donc possible, sans reconstruire les
fichiers depuis les `.kg`.

### D2 — La base d'IRI est un domaine réservé

**Gravité : haute pour la publication, nulle pour la justesse.**

`export_ntriples.py:32` fixe `BASE = "https://m3kg.example/"`. **`.example`
est un TLD réservé par la RFC 2606** : non déréférençable par construction.
Acceptable pour une version 1.0 interne, bloquant pour une ressource citée.

Le remplacement doit se faire **des deux côtés en même temps** — données et
ontologie — sinon l'ontologie décrirait des IRI que les données n'emploient
pas. Le générateur a déjà l'option `--base`.

### D3 — Les produits ne portent qu'une seule classe

**Gravité : moyenne.** `export_ntriples.py:81` type tout produit en
`class/Product`. Le typage fin (§3.2) n'existe que dans l'ontologie, sous
forme de `m3kg:productClass` par catégorie.

Émettre la classe fine **à la place** de `class/Product` coûte **zéro triplet
supplémentaire** — l'ontologie rend `Product` inférable. Concerne les
7 catégories d'œuvres, soit environ 5,6 millions de produits.

### D4 — Entrées mortes dans la configuration

**Gravité : faible, mais c'est de la dette qui trompe le lecteur.**

- `hasManufacturer` et `hasModel` dans `SCHEMA_ORG` : alignements déclarés
  pour des relations qui n'existent dans aucune catégorie.
- `hasCreator` dans `configs/categories.yaml:738`
  (`subsumed_by: [hasActor, hasDirector, hasProducer, hasWriter, hasCreator]`)
  : relation absente du graphe. La hiérarchie réelle ne compte que 4
  sous-propriétés, pas 5.

### D5 — `hasSubtype` est invisible dans les rapports

**Gravité : faible.** Les 262 arêtes de taxonomie (131 par catégorie, dans
`Amazon_Fashion` et `Clothing_Shoes_and_Jewelry`) sont comptées dans
`taxonomy_edges` mais **absentes du dictionnaire `relations`** des
`.report.json`. Tout script qui inventorie les relations depuis les rapports
la rate — c'est arrivé à la première version du générateur, qui a dû la
déclarer en dur.

Accessoirement, cet écart explique exactement les 262 triplets de différence
entre les deux totaux que nous citons (325 567 495 contre 325 567 233).

### D6 — 95 relations sur 166 ont une classe de valeur générique

**Gravité : faible, c'est une limite assumée.** Leur pipeline ne passe que par
les opérateurs génériques (casse, découpage, canonicalisation par fréquence),
donc rien ne permet d'en inférer la nature. Elles reçoivent `cls:FreeValue`.
Affinable, mais seulement par inspection des valeurs.

---

## 5. Tâches — le schéma d'ontologie

> **Légende** — ⬛ décision qui vous revient · ⏱ estimation · ⛓ dépend de

### A1 ⬛ Choisir l'IRI pérenne

Candidats : `https://w3id.org/amazon-m3kg/` (gratuit, via une PR sur le dépôt
w3id, redirection permanente) ou un `purl.org`. Un domaine institutionnel du
laboratoire est aussi possible mais survit moins bien aux changements
d'affectation.

**Bloquant** : rien d'autre ne doit être réécrit avant ce choix, parce que la
réécriture des données (§6) est une passe de 40 Go qu'on ne veut faire
qu'**une seule fois**.

⏱ 10 min de décision, puis 1 h pour la PR w3id si c'est l'option retenue.

### A2 Régénérer l'ontologie sur la base définitive

```bash
python build_ontology.py --base https://w3id.org/amazon-m3kg/
python check_ontology.py --base https://w3id.org/amazon-m3kg/
```

⛓ A1. ⏱ 2 min.

### A3 ⬛ Décider du typage explicite des nœuds de valeur

Faut-il émettre `rdf:type` sur les nœuds de valeur dans les `.nt.gz` ?

**Ma recommandation : non.** L'inférence depuis `rdfs:range` suffit et c'est
prouvé (§3.3). Émettre ces types ajouterait un triplet par couple
(relation, valeur) distinct sans rien apprendre à un raisonneur. Les émettre
n'aurait de sens que pour un consommateur qui refuse de charger l'ontologie.

⏱ 5 min de décision.

### A4 ⬛ Décider du typage fin des produits dans les données

**Ma recommandation : oui**, en remplacement et non en ajout — coût zéro
triplet (D3). Un consommateur qui charge le `.nt.gz` sans l'ontologie voit
alors `MovieProduct` au lieu de `Product`, ce qui est plus informatif ; avec
l'ontologie, il obtient les deux.

⏱ 5 min de décision, 15 min de code.

### A5 Nettoyer les entrées mortes

Retirer `hasManufacturer` et `hasModel` de `SCHEMA_ORG`
(`paper/relation_vocabulary.py:47-63`), ou les commenter avec la raison.
Retirer `hasCreator` de `configs/categories.yaml:738`.

⚠ `relation_vocabulary.py` alimente `paper/tables/vocabulary.tex` et
`full_vocabulary.md`. Vérifier que les deux sont inchangés après coup (ils
devraient l'être : les relations absentes ne sont pas affichées).

⏱ 20 min.

### A6 Faire remonter `hasSubtype` dans les rapports

Dans `build_trimodal_kg.py`, ajouter les arêtes de taxonomie au dictionnaire
`relations` du rapport, ou documenter explicitement l'exclusion. Sinon le
prochain script d'inventaire retombera dans le piège.

⚠ Modifie le format des `.report.json` → à faire **avant** la réécriture des
archives, ou jamais.

⏱ 30 min + vérification sur une catégorie.

### A7 Ajouter l'ontologie à l'archive de publication

Dans `prepare_zenodo.py` : copier `ontology/amazon-m3kg.ttl` dans l'archive
racine (un seul exemplaire, pas par catégorie) et ajouter sa ligne au tableau
du README généré.

⛓ A2. ⏱ 30 min.

### A8 Intégrer `check_ontology.py` à la procédure de publication

L'ontologie ne doit jamais partir sans être passée par son contrôle.
À documenter dans le README du dépôt de code, ou à câbler si une CI existe.

⏱ 15 min.

### A9 (optionnel) Aligner plus finement sur GS1

Aujourd'hui GS1 n'est cité qu'en `skos:closeMatch` sur `cls:Product`. Le
vocabulaire GS1 étant en Turtle sous Apache 2.0, une vérification automatique
des correspondances relation par relation est faisable sur le même modèle que
pour schema.org.

**Valeur** : réelle pour un papier de ressource — deux vocabulaires alignés
plutôt qu'un. **Coût** : une journée. **Mon avis** : à garder pour la version
1.1, pas pour la soumission.

### A10 (optionnel) Affiner les 95 classes de valeur génériques

Par inspection des valeurs les plus fréquentes de chaque relation. Gain
marginal, coût élevé. À ne pas faire maintenant.

---

## 6. Tâches — correction du KG et de tout le jeu de données

> ⚠ **Règle d'or de cette section** : les tâches B1 à B4 touchent les mêmes
> 40 Go. Elles doivent être faites en **une seule passe**, après que A1, A3 et
> A4 sont tranchées. Faire B1 maintenant et B2 la semaine prochaine, c'est
> payer deux fois.

### Ce qu'il y a réellement à réécrire — mesuré

```
34 archives zip            40 Go compressés
contenu décompressé       134,9 Go
dont .nt.gz               11,9 Go compressés
plus grosse archive        6,6 Go  (Clothing_Shoes_and_Jewelry)
espace disque libre       80,0 Go
```

Les `.nt.gz` **n'existent plus dans `out_final/`** (0 fichier) : ils ne vivent
que dans les archives. Toute correction passe donc par une lecture de l'archive
et une réécriture.

**L'espace suffit** si on traite une catégorie à la fois : 6,6 Go pour la plus
grosse, 80 Go libres. Il ne suffirait **pas** pour une copie complète en
parallèle.

### B1 ⬛ Corriger les alignements dans les données

Trois options, par ordre de préférence :

**(a) Retirer entièrement les triplets d'alignement des `.nt.gz`** — mon
choix. Un alignement est une assertion de **schéma**, pas de donnée : sa place
est dans l'ontologie, qui le porte désormais avec la bonne force et la raison
de chaque refus. Les `.nt.gz` rapetissent, et rien n'est perdu puisque
l'ontologie est publiée à côté.

**(b) Les remplacer par `rdfs:subPropertyOf` / `rdfs:seeAlso`** selon le
verdict. Correct aussi, mais duplique dans 34 fichiers une information qui est
déjà dans un seul.

**(c) Ne rien faire et documenter.** À écarter : les données affirmeraient
formellement le contraire de l'ontologie publiée à côté, et un raisonneur
chargeant les deux produirait des entailments faux.

**Mise en œuvre** : écrire `patch_ntriples.py` qui, par catégorie, lit le
`.nt.gz` de l'archive en flux, supprime les lignes dont le prédicat est
`owl#equivalentProperty` (les dernières du fichier), applique au passage B2 et
B3, et réécrit l'archive. Pas de reconstruction depuis les `.kg`.

⛓ A1, A3, A4. ⏱ estimation **3 à 5 h** de traitement, entrées-sorties
dominantes (40 Go lus, 40 Go écrits, 11,9 Go recompressés). À lancer en tâche
de fond, sans GPU : n'interfère pas avec la file d'exécutions.

### B2 Remplacer la base d'IRI dans toutes les données

Substitution de `https://m3kg.example/` par l'IRI retenue, dans les `.nt.gz`
uniquement (les `.kg`, `.link`, `.text`, `.image` sont en TSV et ne portent
pas d'IRI). Puis `export_ntriples.py:32`.

⛓ A1. **À faire dans la même passe que B1.**

### B3 Émettre la classe fine des produits

`export_ntriples.py:81`, en remplacement de `class/Product`.

⛓ A4. **Même passe que B1.**

### B4 Vérifier, puis recalculer les empreintes

1. Sur 3 catégories de tailles différentes : re-parser le `.nt.gz` corrigé
   avec rdflib et vérifier qu'aucune ligne `equivalentProperty` ne subsiste,
   que le compte de triplets a baissé du nombre attendu, et que l'ontologie et
   les données partagent bien la même base d'IRI.
2. Recalculer `SHA256SUMS` sur les 34 archives.

⛓ B1-B3. ⏱ 1 h + le temps de hachage de 40 Go.

### B5 Mettre à jour les textes qui décrivent les données

- `prepare_zenodo.py:191` — la ligne « N-Triples serialisation, schema.org
  alignment via `owl:equivalentProperty` » devient fausse.
- `archives/zenodo/README.md:32` — même phrase, plus une ligne pour le TTL.
- `export_ntriples.py:13-14` — le docstring annonce l'alignement par
  `owl:equivalentProperty`.

⛓ B1. ⏱ 30 min.

### B6 Chercher les autres dépendances à la base d'IRI

```bash
grep -rn "m3kg.example" --include="*.py" --include="*.md" --include="*.tex" .
```

À faire **avant** B2, pour ne rien oublier dans la même passe.

⏱ 15 min.

---

## 7. Tâches — l'article

### C1 ⬛ Décider si l'ontologie entre dans la soumission

**Argument pour** : c'est un apport direct au critère « Fiabilité-Utilité » des
appels de ressources, et il répond par avance à la question « votre graphe
est-il réutilisable ? ». Un demi-paragraphe plus une figure de la hiérarchie
suffisent.

**Argument contre** : le corps fait déjà 18 pages, les annexes 12, pour une
limite de 12 annexes comprises.

**Mon avis** : oui, mais seulement une fois la conférence choisie — le format
décide si les annexes comptent dans le quota, et donc s'il y a de la place.

### C2 Écrire le paragraphe et la figure

⛓ C1 et le choix de conférence. ⏱ 3 h.

### C3 Générer les macros de l'ontologie

`nbClassesOnto`, `nbProprietesOnto`, `nbAlignFort`, `nbAlignFaible`,
`nbClassesProduit`, sur le modèle des autres scripts chaînés par
`paper/regenerate.py`. Aucune valeur écrite à la main dans le `.tex`.

⛓ C2. ⏱ 1 h.

### C4 Relire la mention des alignements partout dans l'article

Chercher toute phrase qui annonce un alignement schema.org sans en qualifier
la force.

⏱ 30 min.

---

## 8. Tâches — publication

### D1 ⬛ Soumettre la redirection w3id.org

Pull request sur le dépôt w3id avec la règle de redirection vers l'endroit où
l'ontologie sera servie.

⛓ A1. ⏱ 1 h, plus le délai de fusion côté w3id (variable, souvent quelques
jours) — **à lancer tôt**, c'est le seul élément dont le délai ne dépend pas
de nous.

### D2 ⬛ Reverser les archives corrigées sur Zenodo

Le dépôt 22898760 est encore un **brouillon** : rien n'est public, donc rien
n'est cassé pour un tiers, et corriger maintenant ne coûte que du temps
machine. C'est précisément la fenêtre où ces corrections sont gratuites.

⛓ B4. ⬛ Votre décision, comme convenu.

---

## 9. Ordre d'exécution

```
A1 (IRI)  ──┬── D1 (PR w3id, délai externe : à lancer en premier)
            │
            ├── A2 (régénérer le TTL)
            │
A3, A4 (décisions) ──┐
                     ├──> B6 (grep) ──> B1+B2+B3 (UNE passe, 3-5 h)
A5, A6 (nettoyage) ──┘                        │
                                              ├──> B4 (vérif + SHA256)
                                              └──> B5 (textes)
                                                      │
A7, A8 (packaging) ───────────────────────────────────┴──> D2 (Zenodo)

C1..C4 (article) : indépendant, bloqué par le choix de conférence.
```

**Le chemin critique est A1.** Tant que l'IRI n'est pas choisie, ni la passe de
réécriture ni la PR w3id ne peuvent partir, et la PR a un délai externe.

---

## 10. Ce qui reste en attente par ailleurs

Sans rapport avec l'ontologie, mais le tableau doit être complet.

| en attente | qui débloque |
|---|---|
| Évaluation humaine : 540 lignes, deux annotateurs, puis arbitrage | vous |
| 5 exécutions GPU (KGIN graines 2024 et 7, MCCLK × 3) — en pause | vous |
| Choix de la conférence (limite de pages, place des annexes) | vous |
| Liste des auteurs, ORCID, adresse de contact — l'en-tête affiche encore `Prenom Nom` | vous |
| 3 commits non poussés (`dd564d4`, `7eada78`, `28ff8e2`) | vous (authentification) |

---

## 11. Engagements tenus

- Aucune ligne du `.tex` n'a été modifiée. Les chiffres vous sont présentés
  d'abord, comme convenu.
- Aucune donnée publiée n'a été réécrite. Les `.nt.gz` et les 34 archives sont
  intacts.
- Rien n'a été poussé, rien n'a été versé sur Zenodo.
- La file GPU est restée en pause.
