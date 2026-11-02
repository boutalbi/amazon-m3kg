# Évaluation humaine de la normalisation

Cette feuille répond au point 2 du rapport de relecture, qui demande une
évaluation humaine **par opérateur**. Une précision globale ne dirait pas
lequel des opérateurs se trompe ; c'est le seul chiffre qui permette de
corriger la chaîne au lieu de la décrire.

## Ce qu'il faut faire

Deux annotateurs jugent **toute** la feuille, **indépendamment** et **sans se
concerter** — c'est la condition pour que le κ de Cohen mesure quelque chose.
L'annotateur A remplit la colonne `verdict_A`, l'annotateur B la colonne
`verdict_B`. Travaillez sur deux copies séparées de `annotation_sheet.csv`,
puis fusionnez les deux colonnes dans un seul fichier avant de dépouiller.

Chaque ligne porte sa propre question dans la colonne `question`. Ne la
devinez pas : les lignes ne posent pas toutes la même.

## Les trois verdicts

| à écrire | sens |
|---|---|
| `correct` | la décision de l'opérateur est juste |
| `incorrect` | elle est fausse |
| `incertain` | vous ne pouvez pas trancher avec ce que la ligne montre |

`incertain` est un verdict légitime, pas un aveu : si le contexte ne suffit
pas, le dire est plus honnête que de deviner. Ces lignes sont comptées à part
et ne sont versées dans aucun camp — les mettre en `correct` flatterait la
chaîne, en `incorrect` la punirait. Elles sont publiées comme taux
d'indécision à côté de la précision.

Les désaccords entre A et B ne comptent pas non plus : ils sont publiés en
colonne « Pend. » et vont à l'arbitrage. Un troisième lecteur les tranche
**après** le calcul du κ, qui se fait sur les verdicts bruts — arbitrer
d'abord gonflerait artificiellement l'accord.

La colonne `note` est libre : utilisez-la dès qu'une ligne vous paraît mal
posée plutôt que simplement fausse. C'est ce qui permettra de corriger la
configuration, et non seulement de la noter.

## Les deux sortes de lignes

**Opérateurs appris** (`canon`, `weaksplit`, `plural`). La table de décision
est publiée dans `<CAT>.valuemap.json`, donc la ligne vous montre
*exactement* ce que l'opérateur a décidé : `contexte` est la forme de surface
rencontrée, `propose` la forme retenue.

- `canon` — ces deux écritures désignent-elles la même chose ? Jugez aussi la
  forme **retenue** : si `Yartan` devient `yartan`, la fusion peut être juste
  et la forme gardée mauvaise. Dans ce cas : `incorrect`, et dites-le en note.
- `weaksplit` — le champ contenait-il bien plusieurs valeurs, et le découpage
  est-il correct ? `Ergonomic, Washable` → `Ergonomic | Washable` est juste ;
  un nom propre coupé en deux ne l'est pas.
- `plural` — ce singulier et ce pluriel désignent-ils la même chose, et le
  sens de la fusion est-il le bon ?

**Opérateurs déterministes** (`lexiques`, `mesures`, `personnes`, `roles`,
`tables`, `subsomption`). Ils n'ont pas de table publiée : leur décision ne se
lit que dans le triplet produit. `contexte` est le titre du produit, `propose`
l'objet du triplet. La question est : ce triplet est-il vrai de ce produit ?

Pour `subsomption` la question s'inverse — `contexte` liste ce que les
relations plus précises déclarent déjà pour le même produit, et vous dites si
le contributeur y figure **déjà**. Répondre `correct` signifie « le triplet
n'est pas redondant » ; `incorrect` signifie « il l'est », donc la subsomption
a laissé passer un doublon.

Un piège sur `subsomption` : plusieurs relations sont plafonnées par
`max_values`, donc une personne peut être absente de la liste `déjà déclaré`
parce que le plafond l'a coupée, et non parce qu'elle manquait. Si le contexte
montre une liste visiblement tronquée — un film à dix acteurs qui n'en déclare
que cinq — c'est `incertain`, avec une note. Le plafond est un choix de la
chaîne, pas une erreur de la subsomption, et les deux ne doivent pas être
comptés ensemble.

Jugez sur ce que la ligne montre. Si le titre ne suffit pas à trancher, c'est
`incertain` : aller chercher la fiche produit sur Amazon changerait la question
posée, puisque la chaîne n'a eu que ces métadonnées.

## Quand c'est fini

```bash
python score_annotation.py
```

Rend le κ de Cohen, la précision par opérateur avec intervalle de Wilson à
95 %, et écrit `paper/tables/annotation.tex`. Le script refuse de publier une
précision s'il n'a aucune ligne tranchée par les deux annotateurs.

La feuille, le manifeste et les verdicts sont **versionnés** : c'est un travail
humain qu'aucun script ne peut refaire. Le tirage, lui, est reproductible —
même graine, même feuille — ce qui permet à un tiers de refaire l'annotation
sur le même échantillon.
