# Ontologie d'Amazon-M3KG

`amazon-m3kg.ttl` est le schéma du graphe publié : classes de produit, 166
relations avec domaine et co-domaine, classes de valeur, hiérarchie de
propriétés, et alignements vers schema.org.

Jusqu'ici la publication disait **quelles** relations existent — la
nomenclature du supplément — mais pas ce qu'elles signifient formellement. Un
réutilisateur devait deviner si l'objet d'un `hasColor` était une chaîne, une
instance, ou autre chose. Ce fichier répond.

```bash
python build_ontology.py      # régénère depuis les sorties publiées
python check_ontology.py      # parse, complétude, entailments (rdflib)
```

**Ne pas éditer à la main.** Chaque compte, chaque clé source, chaque domaine
et chaque alignement est lu de `out_final/reports/*.report.json` et de
`configs/categories.yaml`, pour que le fichier ne puisse pas décrire un graphe
autre que celui qui est publié.

## Les quatre décisions de modélisation

**Réutiliser avant de déclarer.** schema.org porte la hiérarchie des types
e-commerce — GoodRelations y a été absorbé en 2012 — mais énonce peu
d'axiomes. Nous fournissons ceux qu'il laisse de côté (domaine, co-domaine,
hiérarchie de propriétés) et alignons sur ses termes plutôt que d'en inventer.
SKOS plafonne les valeurs ; GS1 Web Vocabulary est cité en `skos:closeMatch`.

**La force d'un alignement est vérifiée, pas déclarée.** Les `.nt.gz` publiés
affichent `owl:equivalentProperty` pour 29 relations, ce qui affirme une
identité d'extension qui n'est pas vraie. Le générateur lit le dump officiel
de schema.org (`vendor/schemaorg-current-https.jsonld`) et ne pose
`rdfs:subPropertyOf` que si le domaine déclaré de la cible accepte notre
classe sujet **et** si son type attendu peut accueillir un nœud de concept.
Sinon : `rdfs:seeAlso`, et `m3kg:alignmentNote` dit ce qui a échoué. 17 forts,
10 faibles.

**Un produit n'est pas toujours seulement un `schema:Product`.** schema.org
déclare `author` sur `CreativeWork`, `actor` sur `Movie`, `byArtist` sur
`MusicAlbum`. Un livre vendu sur Amazon est les deux. Les catégories d'œuvres
reçoivent donc une classe plus spécifique, ce qui fait passer de 10 à 17 le
nombre d'alignements forts. Une catégorie ne la reçoit **que** si ses articles
sont réellement des œuvres : `Toys_and_Games` porte `hasLanguage` sans en être
une, donc `hasLanguage` reste faiblement aligné. Tordre le typage pour sauver
un alignement serait l'inverse du travail.

**Rien à réexporter.** Les nœuds de valeur des `.nt.gz` ne portent aucun
`rdf:type`. Ils le reçoivent par inférence, depuis le `rdfs:range` de la
relation qui les atteint. `check_ontology.py` le prouve sur un triplet : d'un
seul `film hasActor X`, un raisonneur RDFS tire le type de `X`, son
`schema:Person`, et le `hasContributor` que la subsomption avait retiré à la
construction.

## Limite connue

La base des IRI est `https://m3kg.example/`, celle qu'écrit
`export_ntriples.py`. `.example` est un TLD réservé (RFC 2606) : non
déréférençable par construction. C'est honnête pour une version 1.0, mais une
IRI pérenne (`w3id.org`, `purl.org`) doit la remplacer avant publication
définitive — et des deux côtés à la fois, sinon l'ontologie décrirait des IRI
que les données n'emploient pas :

```bash
python build_ontology.py --base https://w3id.org/amazon-m3kg/
```
