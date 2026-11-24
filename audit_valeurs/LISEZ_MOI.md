# Audit des valeurs — comment lire ces fichiers

Produit par `audit_valeurs.py`, qui lit le `.kg` de chaque catégorie dans les
archives et relève, pour chaque relation, **toutes les valeurs distinctes et
leur fréquence**. C'est la source qui compte : le `.kg` porte le vocabulaire
final, celui qui est publié. `valuemap.json` ne porte que les fusions
apprises, donc une partie du chemin ; il sert à vérifier les fusions
elles-mêmes, pas le résultat.

```bash
python audit_valeurs.py                    # les 33 catégories
python audit_valeurs.py --categorie Books  # une seule
python audit_valeurs.py --seuil-ferme 80   # élargir la liste complète
```

## Les fichiers

| fichier | contenu |
|---|---|
| `SYNTHESE.md` | le classement des anomalies, toutes catégories confondues — **commencer ici** |
| `<CATEGORIE>.md` | une page par catégorie : tableau des relations, puis pour chacune son vocabulaire et ses exemples fautifs |
| `mesures.csv` | les mêmes mesures pour une feuille de calcul (`;`, UTF-8 BOM) |
| `listes/<CATEGORIE>.txt` | le vocabulaire complet, `valeur <TAB> fréquence`, pour relire à la main |

`listes/` n'est pas versionné : il se régénère, et il pèse plusieurs dizaines
de mégaoctets.

## Le principe

**Une anomalie se mesure, elle ne se décrète pas.** Chaque drapeau est un
compte, et le rapport donne toujours les exemples qui l'ont déclenché — pour
qu'on puisse contredire le script en regardant les valeurs plutôt qu'en le
croyant sur parole.

Un vocabulaire trop grand est le signal d'alerte de départ, mais il ne suffit
pas : une marque est ouverte par nature, et 30 000 marques ne sont pas une
anomalie. Ce qui en est une, c'est une relation **qui se comporte autrement
qu'elle-même dans les autres catégories**.

## Les douze drapeaux

| | ce qu'il attrape |
|---|---|
| **F1** ouverte | le vocabulaire dépasse le seuil de clôture (60 valeurs). Pas une faute : la condition de lecture de tout le reste |
| **F2** explosion | beaucoup plus de valeurs que la même relation ailleurs, à volume corrigé |
| **F3** hapax | majorité de valeurs vues une seule fois : du texte libre déguisé en attribut |
| **F4** quasi-identifiant | une valeur par produit ou presque : la relation ne connecte rien |
| **F5** longues | valeurs de plus de 80 caractères : des descriptions, pas des attributs |
| **F6** séparateurs | virgules, points-virgules, barres résiduels : un découpage multivalué a été manqué |
| **F7** numériques | valeurs purement numériques dans une relation qualitative |
| **F8** casse | deux valeurs qui ne diffèrent que par la casse ou les accents : canonicalisation manquée |
| **F9** artefacts | URL, entités HTML, emoji, caractères de contrôle |
| **F10** collisions | la même valeur sous deux relations de la même catégorie |
| **F11** troncature | valeur coupée par Amazon (« & 3 More ») : **incomplète par construction** |
| **F12** effondrement | beaucoup *moins* de valeurs qu'ailleurs : normalisation trop forte |

## Deux précautions de méthode

**La correction de volume.** Comparer les nombres bruts de valeurs distinctes
d'une catégorie à l'autre ne mesure que la taille des catégories :
`Digital_Music` a forcément moins de marques que `Home_and_Kitchen`, sans que
rien n'aille mal. La première version de ce script s'y est laissé prendre et
signalait un « effondrement » sur toutes les petites catégories. F2 et F12
comparent donc des **densités** — nombre de valeurs divisé par la racine du
nombre de triplets, soit la loi de Heaps prise à β = 0,5. C'est une
approximation, mais elle retire l'essentiel de l'effet de taille.

La colonne **attendu** des tableaux donne, en nombre de valeurs, ce que cette
densité médiane prédirait au volume de la catégorie. C'est elle qu'il faut
comparer à **distincts**, jamais un compte brut d'une autre catégorie.

**Les faux positifs écartés.** Le bloc Unicode des symboles divers a d'abord
été compté comme artefact, puis retiré : il contient l'étoile noire ★, qui
appartient légitimement à des noms de groupes japonais comme 恵比寿★マスカッツ.
Signaler ceux-là aurait décrédibilisé les vrais signalements.

À l'inverse, un drapeau qu'il faut lire avec la tête : pour
`hasMainCategory`, **une seule valeur par catégorie est le comportement
attendu**, pas un effondrement.
