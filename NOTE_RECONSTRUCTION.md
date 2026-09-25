# Reconstruction v2 — repartition en cours

Quatre lots tournent en parallele. La machine a 6 coeurs physiques et 45 Go
libres ; la construction est mono-thread et consomme 400 Mo, donc les process_category
en serie laissait cinq coeurs inoccupes.

| lot | script | categories |
|-----|--------|------------|
| 1 | `run_build.sh` | Books, puis tout ce qui reste non marque |
| 2 | `run_build_batch.sh lot2` | Automotive, Sports_and_Outdoors, Cell_Phones_and_Accessories |
| 3 | `run_build_batch.sh lot3` | Electronics, Beauty_and_Personal_Care, Arts_Crafts_and_Sewing, Toys_and_Games |
| 4 | `run_build_batch.sh lot4` | Clothing_Shoes_and_Jewelry |

## Un point de vigilance

Le lot 1 a TOUTES les categories dans sa liste : il ne saute que celles qui
portent deja leur marqueur `out_final/.v2/<CAT>`. Or le marqueur n'est ecrit
qu'a la FIN d'une construction. Pour que le lot 1 ne reprenne pas
Clothing_Shoes_and_Jewelry pendant que le lot 4 le construit — les deux
ecriraient dans les memes fichiers — le marqueur a ete pose A L'AVANCE, apres
le demarrage du lot 4.

**Consequence** : ce marqueur-la ne prouve rien tant que le lot 4 n'a pas fini.
La verification qui fait foi est la presence de `out_final/<CAT>.report.json`
pour les 15 categories. A controler avant de regenerer les tableaux :

```bash
ls out_final/*.report.json | wc -l   # doit valoir 15
```

## Ensuite

1. `python paper/generate_tables.py` — tableau et macros de chiffres
2. `bash paper/generate_figures.sh` — les quatre figures, dont m3kg_books.pdf
   qui est actuellement produite depuis un extrait et non depuis le .kg final
3. recompiler l'article
