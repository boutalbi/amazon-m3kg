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

## Les quatorze drapeaux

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
| **F13** collisions ouvertes | comme F10, mais sans le plafond de 1 200 valeurs, et pesé par le trafic |
| **F14** vocabulaire croisé | une valeur d'une relation à personnes dont le vocabulaire trahit une autre origine |

## F13 et F14 : classer sur la partie douteuse, pas sur le total

Ces deux drapeaux ont été écrits après les douze premiers, pour combler deux
trous nommés dans `PLAN_CORRECTION.md`. Ils ont tous les deux demandé
plusieurs versions, et toujours pour la même raison : **une première mesure
qui classe sur le volume total classe sur la partie saine.**

**F13** reprend F10 sans son plafond de 1 200 valeurs distinctes, parce que ce
plafond écartait précisément les relations à personnes et à organisations. La
première version classait les paires sur le maximum des deux côtés et
annonçait 358 millions d'arêtes en cause sur un graphe qui en porte 325
millions — impossible, donc faux. Le signalement porte maintenant sur la somme,
valeur par valeur, du **minimum des deux usages** : `Women` est une catégorie
4 027 065 fois et une marque 3 fois, et ce sont les 3 arêtes de marque qui
sont en cause.

Le nombre de valeurs partagées est une **borne basse** : les valeurs vues une
seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

**F14** cherche ce qu'aucun des douze ne voyait : `German Edition` parmi les
dix auteurs les plus fréquents de Books — fréquent donc pas hapax, court donc
pas F5, sans séparateur ni chiffre. Comparer des valeurs entières ne suffit
pas, car cette valeur n'existe sous aucune autre relation ; ce qui la trahit
est son jeton `German`, qui est une valeur de `hasLanguage`. Le vocabulaire
vient des relations non nommantes du jeu lui-même — aucun lexique écrit à la
main.

Deux contraintes font la différence entre un détecteur et du bruit :

- **la preuve vient de la même catégorie.** Un défaut d'extraction est interne
  au pipeline d'une catégorie. `Universal` est un label de disque dans
  `CDs_and_Vinyl` et une valeur de montage dans `Automotive` : les deux sont
  justes. Sans cette contrainte, F14 sortait `Universal` en tête et enterrait
  `Zondervan`, qui est auteur *et* éditeur dans `Books` ;
- **le classement porte sur le minimum** des deux usages, comme F13. `Disney`
  est une marque 38 993 fois et une couleur 11 fois : le défaut tient en 11
  arêtes.

Le rapport sépare **F14a**, où la valeur entière est reconnue ailleurs — preuve
forte, actionnable — de **F14b**, où seul un jeton l'est. F14b est une liste de
travail et non un verdict : un nom propre fait de mots courants, `CD Baby` ou
`Music on Vinyl`, y est signalé à tort. Je n'ai pas trouvé de critère sans
lexique qui sépare `German Edition` de `Blue Note` ; la colonne de preuve est
là pour qu'on puisse écarter un faux positif en le lisant.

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
