# Plan d'action — détecter et corriger les couples (catégorie, relation)

Document de travail, 24 novembre 2026. Il part des résultats de
`audit_valeurs.py` sur les 978 couples (catégorie, relation) des 33
catégories, énumère ce que la détection actuelle attrape et ce qu'elle rate,
puis ce qui est corrigeable et à quel prix.

---

## 1. La contrainte qui décide de tout

**`data/` est vide.** Les métadonnées brutes d'Amazon ne sont plus sur le
disque, et vous aviez écarté leur retéléchargement (« non, pas besoin des
32 Go »). Toute correction se range donc dans l'une de trois classes, et c'est
cette classe — pas la gravité du défaut — qui décide de ce qui est faisable
cette semaine :

| classe | ce qu'elle suppose | coût |
|---|---|---|
| **A — post-traitement** | on réécrit le `.kg` publié : supprimer, découper, fusionner, déplacer des valeurs | quelques heures de calcul, rien à télécharger |
| **B — reconstruction** | on change l'extraction et on rejoue la chaîne depuis les métadonnées | 32 Go à retélécharger **+ 10,7 h de calcul** |
| **C — irréparable** | le défaut est dans la source Amazon elle-même | aucune correction possible : rejeter ou documenter |

Les 10,7 h ne sont pas une estimation : elles sont lues sur les horodatages
des 33 `logs_final/*.build.log` de la construction d'origine. `Books` à lui
seul en représente 3 h 04.

**Conséquence pratique** : tout ce qui peut passer en classe A doit y passer.
La classe B ne se justifie que si un défaut est à la fois grave et
inaccessible au post-traitement.

---

## 2. L'état des lieux, chiffré

978 couples examinés, **517 portent au moins un drapeau**. Par famille :

| code | défaut | couples | valeurs mises en cause |
|---|---|---:|---:|
| F1 | vocabulaire ouvert *(condition de lecture, pas une faute)* | 391 | — |
| F6 | séparateurs résiduels : découpage manqué | **318** | **137 181** |
| F3 | majorité de valeurs vues une seule fois | 81 | — |
| F9 | artefacts : URL, entités HTML, emoji | 77 | 1 465 |
| F7 | numériques dans une relation qualitative | 52 | 11 829 |
| F5 | valeurs trop longues pour être des attributs | 24 | 786 |
| F12 | beaucoup moins de valeurs qu'ailleurs | 17 | 540 |
| F11 | tronquées par Amazon (« & 3 More ») | 12 | 20 794 *(23 162 triplets)* |
| F8 | doublons de casse ou d'accent | 9 | 1 151 |
| F4 | une valeur par produit | 1 | — |
| F2 | explosion de vocabulaire | 1 | — |

**La bonne nouvelle d'abord** : F2 n'a tiré qu'**une seule fois** sur 978
couples. Il n'y a pas d'explosion généralisée du vocabulaire. Les défauts sont
concentrés, pas diffus — ce qui rend un plan de correction réaliste.

**Le défaut dominant est F6**, et de très loin : 318 couples, 137 181 valeurs
qui contiennent encore un séparateur. Les dix pires :

| catégorie | relation | valeurs | sur distinctes |
|---|---|---:|---:|
| CDs_and_Vinyl | `hasArtist` | 54 350 | 208 982 |
| Books | `hasPublisher` | 20 144 | 209 278 |
| Movies_and_TV | `hasStore` | 16 511 | 34 126 |
| Kindle_Store | `hasPublisher` | 10 185 | 132 436 |
| Digital_Music | `hasArtist` | 5 181 | 30 021 |
| Home_and_Kitchen | `hasSize` | 2 746 | 105 636 |
| Sports_and_Outdoors | `hasSize` | 2 526 | 61 994 |
| Tools_and_Home_Improvement | `hasSize` | 1 884 | 64 581 |
| Electronics | `hasOperatingSystem` | 1 752 | 3 219 |
| Clothing_Shoes_and_Jewelry | `hasBrand` | 1 381 | 117 180 |

Trois profils s'y lisent, et ils n'appellent pas le même traitement : les
relations à personnes (`hasArtist`, `hasProducer`), les relations à
organisations (`hasPublisher`, `hasStore`, `hasBrand`) et les relations de
taille (`hasSize`), où la virgule n'est souvent pas un séparateur mais une
décimale.

---

## 3. Les cinq trous de la détection actuelle

L'audit attrape ce qu'il mesure. Voici ce qu'il ne mesure pas, et ce que
chaque trou a laissé passer.

### G1 — Les collisions ne regardent que les petits vocabulaires

Le détecteur F10 ignore les relations de plus de 1 200 valeurs distinctes. Il
a donc **entièrement raté** le cas le plus parlant du jeu : dans `Books`,
**32 valeurs sont à la fois auteur et éditeur**, pour **16 641 triplets
`hasAuthor`** — et c'est une *borne basse*, mesurée sur les 1 000 valeurs les
plus fréquentes de chaque relation seulement.

```
Zondervan                   auteur ×1521   éditeur ×5747
Thomas Nelson               auteur ×1079   éditeur ×7135
Hal Leonard                 auteur ×899    éditeur ×9096
Scholastic                  auteur ×881    éditeur ×16541
Houghton Mifflin Harcourt   auteur ×539    éditeur ×3263
```

Nuance à ne pas écraser : certains sont légitimement les deux — *Rick Steves*,
*Fodor's* et *Lonely Planet* publient sous leur propre nom. Ces lignes sont **à
arbitrer**, pas à supprimer en bloc.

### G2 — Aucun détecteur de « valeur hors-sujet fréquente »

`German Edition` ×1308, `Spanish Edition` ×1152, `Japanese Edition` ×1126
figurent parmi les **dix auteurs les plus fréquents** de `Books`. Aucun des
douze drapeaux ne les voit : ils sont fréquents (donc pas hapax), courts (donc
pas F5), sans séparateur ni chiffre. Sur les 1 000 valeurs les plus fréquentes
de `hasAuthor`, **10 marqueurs d'édition totalisent 6 143 triplets**.

C'est le trou le plus gênant, parce qu'il concerne les valeurs les plus
visibles du graphe.

### G3 — Pas de comparaison des valeurs entre catégories

F2 et F12 comparent des *nombres*. Rien ne compare les *valeurs elles-mêmes* :
une couleur présente dans une seule catégorie sur trente est suspecte, et
personne ne le voit.

### G4 — Pas de vérification valeur ↔ clé source

La configuration déclare de quelles clés chaque relation est lue. Rien ne
vérifie que la valeur produite est plausible pour cette clé — c'est ce qui
aurait attrapé `Live2Pedal` en marque sur un flash Canon.

### G5 — Pas d'échantillon humain par couple

La feuille d'annotation existante (540 lignes) est stratifiée **par
opérateur**, ce qui répond au point 2 du relecteur mais ne dit rien sur un
couple (catégorie, relation) précis.

---

## 4. Ce qu'une correction invalide

À décider avant d'écrire la première ligne de correctif, parce que c'est ce
qui coûte, pas la correction elle-même.

| artefact | invalidé par une réécriture du `.kg` ? |
|---|---|
| `<CAT>.nt.gz` | **oui** — dérivé du `.kg`, à réexporter |
| `<CAT>.report.json` | **oui** — tous les comptes changent |
| `recbole/<CAT>.kg` et `.link` | **oui** |
| Table 2 (connectivité à 2 sauts) | **oui** — à recalculer |
| Table 5 (ablation en aval, CKE) | **oui** — les 12 exécutions sont à refaire |
| `full_vocabulary.md` et Table 6 | **oui** |
| `ontology/amazon-m3kg.ttl` | **oui** — régénéré en 2 min |
| **les splits figés** | **non** — ils portent sur les interactions, pas sur le graphe |
| `<CAT>.text`, `<CAT>.image`, `<CAT>.link` | **non** |

Le point important : **« garde les splits figés » est respecté** par une
correction du `.kg`. Les splits sont définis sur les interactions
utilisateur-produit, que rien ici ne touche. La comparabilité d'une exécution
à l'autre est préservée.

En revanche, **Table 5 serait à refaire**, et c'est le vrai coût caché : les
12 exécutions CKE de l'ablation en aval ont été produites sur les `.kg`
actuels.

---

## 5. Trois stratégies, et celle que je recommande

**S1 — Tout corriger, republier une v1.1.** Classes A et B, reconstruction
comprise. Coût : 32 Go, 10,7 h de construction, réexport des 34 archives
(40 Go), recalcul des Tables 2 et 5, 12 exécutions CKE. Le jeu de données
devient nettement meilleur. Incompatible avec une soumission en décembre.

**S2 — Corriger la classe A seulement, et publier l'audit.** On supprime ou
répare ce qui l'est sans les métadonnées, on documente le reste en limitation
mesurée. Coût : quelques heures, pas de téléchargement, mais Table 2 et
Table 5 restent à recalculer.

**S3 — Ne rien corriger pour cette soumission, publier l'audit tel quel.**
L'audit devient lui-même une contribution : aucun des jeux de données
concurrents ne publie une mesure de la qualité de son propre vocabulaire. Les
Tables 2 et 5 restent valides, puisque le graphe ne bouge pas.

> **Ma recommandation : S3 maintenant, S2 juste après la soumission, S1 pour
> la v1.1.**
>
> Deux raisons. D'abord, un papier de ressource qui **mesure et publie ses
> propres défauts** est plus solide qu'un papier qui les corrige en silence :
> c'est exactement ce que le critère « Fiabilité » attend, et cela désamorce
> la question « avez-vous vérifié vos triplets ? » mieux qu'une affirmation.
> Ensuite, corriger maintenant invalide Table 5, dont les 12 exécutions ont
> coûté des jours de GPU, pour un gain que le relecteur ne verra pas — alors
> que l'audit, lui, se voit.
>
> Ce n'est pas un renoncement : S2 est entièrement préparé par les tâches
> ci-dessous et se lance le lendemain de la soumission.

---

## 6. Tâches — détection

> ⬛ décision qui vous revient · ⏱ estimation · ⛓ dépend de

### D1 — Élargir les collisions aux gros vocabulaires *(ferme G1)*

Retirer le plafond de 1 200 valeurs dans `collisions()` de `audit_valeurs.py`.
L'intersection d'ensembles reste bon marché même sur 1,3 M valeurs. Produire
la liste complète auteur ↔ éditeur, marque ↔ studio, couleur ↔ taille.

⏱ 1 h de code, + une passe d'audit (22 min).

### D2 — Détecter les valeurs hors-sujet fréquentes *(ferme G2)*

Trois signaux cumulables, tous mesurables sans ressource extérieure :

1. la valeur est fréquente dans la relation **et** présente dans une autre
   relation de la même catégorie (c'est D1, étendu aux fréquences) ;
2. la valeur apparaît dans le **titre** du produit à un emplacement
   caractéristique (« German Edition » est un suffixe de titre, pas un nom
   d'auteur) ;
3. la valeur correspond à un lexique fermé d'une **autre** relation
   (`hasLanguage`, `hasFormat`, `hasMainCategory`).

⏱ 1 journée. **C'est la tâche de détection qui rapporte le plus.**

### D3 — Comparer les valeurs, pas seulement les comptes *(ferme G3)*

Pour chaque relation, la part de ses valeurs qu'aucune autre catégorie ne
porte. Une couleur propre à une seule catégorie sur trente est suspecte.

⏱ 3 h.

### D4 — Vérifier la plausibilité valeur ↔ clé source *(ferme G4)*

Pour un échantillon de triplets, retrouver la clé déclarée dans
`configs/categories.yaml` et vérifier que la valeur en est une lecture
plausible. **Nécessite les métadonnées : classe B.** À garder pour la v1.1.

### D5 ⬛ Échantillon humain par couple *(ferme G5)*

Même dispositif que la feuille d'annotation existante, mais stratifié par
couple (catégorie, relation) au lieu de l'être par opérateur. 30 lignes sur
les 20 couples les plus suspects = 600 lignes, deux annotateurs.

⏱ ~2 h par annotateur. ⬛ Ne le lancez que si vous avez les annotateurs : la
première feuille attend toujours ses verdicts.

### D6 — Corriger l'incohérence rapports ↔ graphe

Sur **51 couples**, le `distinct_normalized` des `.report.json` dépasse le
compte réel du `.kg` — 1 768 101 auteurs annoncés pour `Books` contre
1 312 433 présents, à triplets identiques. Le rapport compte les valeurs à une
étape et les triplets à une autre.

`full_vocabulary.md`, publié dans le supplément, en hérite. **À corriger même
si rien d'autre ne bouge** : c'est un chiffre faux dans un document publié, et
il se répare sans toucher au graphe, en régénérant le supplément depuis les
comptes de l'audit.

⏱ 2 h. **Priorité haute, coût nul, aucun effet de bord.**

---

## 7. Tâches — correction

### C1 — Troncatures Amazon *(classe C, 23 162 triplets)*

`By Fujino Omori , Takashi Yagi , Kiyotaka Haimura & 1 More`. La valeur est
incomplète **dans la fiche source** : ni normalisation ni reconstruction ne la
répare. 93 % sont sur `CDs_and_Vinyl / hasArtist` (21 538 triplets).

**Décision à prendre** : supprimer ces triplets, ou les garder en les
marquant. Je recommande de les **supprimer** — un contributeur sur une liste
tronquée est un faux négatif garanti pour tous les autres — et de publier le
compte retiré.

⬛ ⏱ 1 h de script + réécriture du `.kg`.

### C2 — Séparateurs résiduels *(classe A, 318 couples, 137 181 valeurs)*

**À ne surtout pas traiter en bloc.** Trois sous-ensembles, trois traitements :

- **relations à personnes** (`hasArtist`, `hasProducer`, `hasContributor`) :
  découpage sur `,` et `&` justifié, les opérateurs existent déjà dans la
  chaîne et n'ont pas été activés pour ces couples ;
- **relations à organisations** (`hasPublisher`, `hasStore`, `hasBrand`) :
  **danger** — « Houghton Mifflin Harcourt » ou « Simon & Schuster » ne se
  découpent pas. Exige une liste d'exceptions ou une décision par fréquence ;
- **relations de taille** (`hasSize`) : la virgule y est souvent une
  **décimale**. Le découpage ferait des dégâts. À traiter en dernier, ou pas.

⏱ 2 jours, l'essentiel en vérification manuelle des exceptions.

### C3 — Valeurs hors-sujet *(classe A, ≥ 22 784 triplets sur Books seul)*

Marqueurs d'édition et de langue dans `hasAuthor` (6 143 triplets), éditeurs
dans `hasAuthor` (16 641, borne basse). Correction : liste noire pour les
marqueurs, et pour les éditeurs **déplacement** vers `hasPublisher` plutôt que
suppression — sauf les cas légitimement doubles, à arbitrer à la main.

⛓ D1 et D2, qui fournissent la liste exhaustive. ⏱ 1 journée + arbitrage.

### C4 — Numériques dans relations qualitatives *(classe A, 11 829 valeurs)*

`hasMaterial` en porte 1 956 sur `Office_Products`. Vérifier d'abord s'il
s'agit de références produit (à supprimer) ou de mesures mal rangées (à
déplacer vers la relation de mesure correspondante).

⏱ 4 h d'analyse, puis 2 h de correction.

### C5 — Artefacts *(classe A, 1 465 valeurs)*

URL, entités HTML, caractères de contrôle. Suppression ou nettoyage
mécaniques, sans arbitrage. **La correction la plus simple du lot.**

⏱ 2 h.

### C6 — Doublons de casse et d'accent *(classe A, 1 151 valeurs)*

`Alice Mabel Bacon` / `Alice M. Bacon` dans `Books`. Fusion sur la forme
repliée, en gardant la forme la plus fréquente.

⚠ Vérifier que la fusion ne détruit pas une distinction réelle (deux personnes
homonymes). ⏱ 3 h.

### C7 — Hapax massif et effondrements *(classe B)*

F3 sur 81 couples et F12 sur 17 traduisent un problème d'**extraction**, pas
de nettoyage : aucun post-traitement ne les répare. Reconstruction nécessaire.
À verser à la v1.1.

### C8 — Régénérer tous les dérivés

⛓ C1 à C6. Réexport des `.nt.gz`, des `.report.json`, des fichiers RecBole,
de l'ontologie, des 34 archives, des `SHA256SUMS`. Puis recalcul de Table 2 et
réexécution des 12 CKE de Table 5.

⏱ Réexport ~5 h ; les 12 exécutions CKE, plusieurs jours de GPU.

---

## 8. Ordre d'exécution

```
MAINTENANT, sans rien casser (stratégie S3)
  D6  corriger full_vocabulary.md     2 h   priorité haute, aucun effet de bord
  D1  élargir les collisions          1 h + 22 min d'audit
  D2  détecter le hors-sujet          1 j   la tâche qui rapporte le plus
  D3  comparer les valeurs            3 h
        └─> l'audit devient une section du papier

APRÈS LA SOUMISSION (stratégie S2)
  C5  artefacts                       2 h   le plus simple
  C1  troncatures                     1 h   ⬛ décision : supprimer ?
  C6  doublons de casse               3 h
  C3  valeurs hors-sujet              1 j   ⛓ D1, D2
  C4  numériques                      6 h
  C2  séparateurs                     2 j   ⚠ le plus risqué, en dernier
        └─> C8 régénération           5 h + GPU

v1.1 (stratégie S1)
  D4  plausibilité valeur ↔ clé       ⛓ 32 Go
  C7  hapax et effondrements          ⛓ 32 Go + 10,7 h
```

---

## 9. Ce qui ne doit pas bouger

- **Les splits figés.** Aucune tâche de ce plan ne les touche : ils portent sur
  les interactions, pas sur le graphe.
- **`eval_step` et les réglages de protocole.** Si les 12 CKE sont refaites,
  elles le seront avec exactement les mêmes réglages, sinon la comparaison
  avec les résultats actuels ne veut plus rien dire.
- **La file GPU**, en pause, et qui le reste jusqu'à votre mot.
- **Le `.tex`**, tant que les chiffres ne vous ont pas été montrés.
