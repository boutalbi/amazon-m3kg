#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Genere l'ontologie d'Amazon-M3KG en Turtle, depuis les sorties publiees.

Jusqu'ici la publication disait QUELLES relations existent (la nomenclature du
supplement) mais pas ce qu'elles signifient formellement : ni classe, ni
domaine, ni co-domaine, ni hierarchie. Un reutilisateur devait deviner. Ce
script produit le schema manquant, et le produit PLUTOT QUE DE L'ECRIRE : tout
y est lu des .report.json et de configs/categories.yaml, de sorte que
l'ontologie ne puisse pas decrire un graphe different de celui qui est publie.

Trois choix de modelisation, et leurs raisons.

1. REUTILISER AVANT DE DECLARER. schema.org porte la hierarchie des types
   e-commerce (GoodRelations y a ete absorbe en 2012) mais, comme le rappelle
   l'atelier W3C/GS1, il « porte la hierarchie et refuse les axiomes ». Nous
   fournissons donc les axiomes que schema.org ne donne pas -- domaine,
   co-domaine, hierarchie de proprietes -- et alignons sur ses termes plutot
   que d'en inventer. GS1 Web Vocabulary et SKOS servent au meme titre.

2. LA FORCE DE L'ALIGNEMENT EST VERIFIEE, PAS DECLAREE. Les .nt.gz publies
   affichent owl:equivalentProperty pour 29 relations. C'est trop fort :
   owl:equivalentProperty affirme que les deux proprietes ont la MEME
   extension. Le script lit le dump officiel de schema.org
   (vendor/schemaorg-current-https.jsonld) et ne pose rdfs:subPropertyOf que
   si le domaine declare de la propriete cible accepte notre classe sujet ET
   si son type attendu peut accueillir un noeud de valeur. Sinon il pose un
   simple rdfs:seeAlso et ecrit la raison du refus dans le fichier. Aucun
   alignement n'est affirme sans que la raison soit verifiable.

3. UN PRODUIT N'EST PAS TOUJOURS SEULEMENT UN schema:Product. schema.org
   declare author sur CreativeWork, actor sur Movie, byArtist sur MusicAlbum.
   Un livre vendu sur Amazon est les deux : un produit et une oeuvre. Nous
   typons donc les produits des categories d'oeuvres sous des classes plus
   specifiques, ce qui rend valides des alignements qui echouaient sur le
   domaine -- et nous ne le faisons QUE pour les categories qui sont
   reellement des oeuvres : Toys_and_Games porte hasLanguage sans etre une
   oeuvre, donc hasLanguage reste faiblement aligne. C'est l'inverse qui
   serait malhonnete : tordre le typage pour faire passer un alignement.

Les noeuds de valeur ne portent pas de rdf:type dans les .nt.gz : ils le
recoivent par inference, depuis le rdfs:range de la relation qui les atteint.
L'ontologie est donc utile sans reexporter une seule ligne de donnees.

    python build_ontology.py                     -> out_final/amazon-m3kg.ttl
    python build_ontology.py --base https://w3id.org/amazon-m3kg/
    python build_ontology.py --verifie-seulement  (table des alignements)
"""
import argparse
import io
import json
import os
import sys
from collections import Counter, defaultdict

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, "paper"))
from build_trimodal_kg import make_plan, load_config            # noqa: E402
from relation_vocabulary import SCHEMA_ORG                      # noqa: E402
from sample_annotation import FAMILLES, PRECEDENCE              # noqa: E402

RAPPORTS = os.path.join(RACINE, "out_final", "reports")
DUMP = os.path.join(RACINE, "vendor", "schemaorg-current-https.jsonld")
# L'ontologie va dans un dossier VERSIONNE, pas dans out_final/ : ce dernier
# est ignore par git parce qu'il porte 47 Go de donnees reconstruites, alors
# qu'un schema doit pouvoir etre relu, diffe et cite. prepare_zenodo.py le
# recopiera dans l'archive au moment de la publication.
SORTIE = os.path.join(RACINE, "ontology", "amazon-m3kg.ttl")

# Base des IRI : exactement celle qu'ecrit export_ntriples.py, sinon
# l'ontologie decrirait des IRI que les donnees n'emploient pas. '.example'
# est un TLD reserve (RFC 2606) : non dereferencable par construction, ce qui
# est honnete pour une version 1.0 mais doit etre remplace par une IRI
# perenne (w3id.org, purl.org) avant publication definitive -- d'ou --base.
BASE_DEFAUT = "https://m3kg.example/"

VERSION_JEU = "1.0.0"
LICENCE = "https://creativecommons.org/licenses/by/4.0/"

# --- classes de produit par categorie --------------------------------------
# Decision de modelisation, pas une deduction : une categorie recoit une
# classe d'oeuvre quand ses produits SONT des oeuvres. Toute categorie
# absente de cette table est un simple m3kg:Product. Le script verifie
# ensuite que cette table rend bien valides les alignements concernes, et
# signale ceux qu'elle ne sauve pas.
CLASSE_PAR_CAT = {
    "Books": "BookProduct",
    "Kindle_Store": "BookProduct",
    "Movies_and_TV": "MovieProduct",
    "CDs_and_Vinyl": "MusicAlbumProduct",
    "Digital_Music": "MusicAlbumProduct",
    "Software": "SoftwareProduct",
    "Video_Games": "VideoGameProduct",
}

# notre hierarchie de classes de sujet, et le terme schema.org de chacune
PARENT_CLASSE = {
    "Product": None,
    "CreativeWorkProduct": "Product",
    "BookProduct": "CreativeWorkProduct",
    "MovieProduct": "CreativeWorkProduct",
    "MusicAlbumProduct": "CreativeWorkProduct",
    "SoftwareProduct": "CreativeWorkProduct",
    "VideoGameProduct": "SoftwareProduct",
}
SCHEMA_CLASSE = {
    "Product": "Product",
    "CreativeWorkProduct": "CreativeWork",
    "BookProduct": "Book",
    "MovieProduct": "Movie",
    "MusicAlbumProduct": "MusicAlbum",
    "SoftwareProduct": "SoftwareApplication",
    "VideoGameProduct": "VideoGame",
}

# Classes schema.org qu'une classe de valeur peut specialiser. Ce qui en est
# volontairement absent dit le reste du modele : QuantitativeValue, Mass,
# Date, Number veulent un nombre et une unite ou un point dans le temps, et
# nos mesures sont des classes ordinales qui ont perdu l'un et l'autre ; Text
# et URL sont des litteraux, et nos objets sont des noeuds ; Product n'y est
# pas non plus, bien que schema:material l'accepte, parce que « Coton » n'est
# pas un produit. Aligner par-dessus l'un de ces types serait une fausse
# promesse, verifiable par n'importe quel raisonneur.
RANGE_CLASSE_OK = {"Brand", "Organization", "Country", "Audience",
                   "DefinedTerm", "ProductModel", "Person", "PerformingGroup",
                   "MusicGroup", "Language", "BookFormatType",
                   "MusicAlbumReleaseType", "Genre", "SizeSpecification"}

# Quand plusieurs types attendus conviennent, l'ordre declare par schema.org
# ne dit rien de nos valeurs : schema:author accepte Organization puis Person,
# et nos valeurs passent par person_name. On prefere donc la classe personne
# -- mais SEULEMENT pour la famille 'personnes', celle que person_name
# caracterise. Pas pour 'roles' : strip_roles sert aussi a retirer « Inc. »
# d'une marque, et l'appliquer a hasBrand donnait schema:Organization la ou
# schema:Brand est le bon terme.
PREF_PERSONNE = ("Person", "PerformingGroup", "MusicGroup", "Organization")

# --- familles d'operateurs -> classe de valeur ------------------------------
# FAMILLES et PRECEDENCE viennent de sample_annotation.py : une seule source
# pour la correspondance operateur -> famille, dans tout le depot.
CLASSE_VALEUR_FAMILLE = {
    "personnes": "PersonValue",
    "roles": "OrganizationValue",
    "lexiques": "LexiconValue",
    "mesures": "BinnedValue",
    "tables": "MappedValue",
}
PARENT_VALEUR = {
    "Value": None,
    "PersonValue": "Value",
    "OrganizationValue": "Value",
    "LexiconValue": "Value",
    "BinnedValue": "Value",
    "MappedValue": "Value",
    "BooleanValue": "Value",
    "FreeValue": "Value",
}
COMMENTAIRE_VALEUR = {
    "Value": "A normalised attribute value. Identified by the pair "
             "(relation, value), never by the value alone: 'Silver' under "
             "hasColor and under hasMaterial are two distinct nodes.",
    "PersonValue": "A person name, folded by the person-name operators.",
    "OrganizationValue": "The name of an organisation, with its legal-form "
                         "and role suffixes stripped. Inferred from the "
                         "operators rather than declared: a relation that "
                         "strips role suffixes without applying the "
                         "person-name operators names an organisation, which "
                         "is the case for hasBrand and hasRecordLabel.",
    "LexiconValue": "A term from a closed lexicon, matched in the title or "
                    "the record.",
    "BinnedValue": "An ordinal class derived from a measurement. NOT a "
                   "quantity: the numeric value and its unit are not kept, "
                   "so these values must not be aligned with a schema.org "
                   "property whose expected type is QuantitativeValue.",
    "MappedValue": "A value rewritten through a hand-written table.",
    "BooleanValue": "A flag with a single attested value; the triple's "
                    "presence carries the information.",
    "FreeValue": "A value normalised only by the generic operators "
                 "(case, splitting, frequency-based canonicalisation).",
}

# Signaux publies HORS du graphe, dans <CAT>.signal : derives des agregats
# d'evaluations, donc susceptibles de fuiter vers un split de test. Declares
# ici parce qu'un reutilisateur doit savoir qu'ils existent et pourquoi ils
# ne sont pas dans le .kg.
SIGNAUX = {
    "hasPopularity": "Popularity band derived from Amazon rating aggregates.",
    "hasRatingLevel": "Rating band derived from Amazon rating aggregates.",
}
# Les deux signaux ont bien des valeurs -- des bandes -- dans <CAT>.signal :
# leur donner un co-domaine evite le seul trou de declaration du fichier.
CLASSE_SIGNAL = "BinnedValue"

PREFIXES = [
    ("m3kg", "{base}"),
    ("rel", "{base}relation/"),
    ("cls", "{base}class/"),
    ("cat", "{base}category/"),
    ("rdf", "http://www.w3.org/1999/02/22-rdf-syntax-ns#"),
    ("rdfs", "http://www.w3.org/2000/01/rdf-schema#"),
    ("owl", "http://www.w3.org/2002/07/owl#"),
    ("xsd", "http://www.w3.org/2001/XMLSchema#"),
    ("skos", "http://www.w3.org/2004/02/skos/core#"),
    ("dct", "http://purl.org/dc/terms/"),
    ("vann", "http://purl.org/vocab/vann/"),
    ("schema", "https://schema.org/"),
    ("gs1", "https://gs1.org/voc/"),
]


# ---------------------------------------------------------------------------
def lit(s):
    """Litteral Turtle : les cles de la fiche Amazon contiennent des guillemets
    et des antislashs, et un fichier qui ne parse pas ne sert a rien."""
    s = (s.replace("\\", "\\\\").replace('"', '\\"')
          .replace("\n", "\\n").replace("\r", "").replace("\t", "\\t"))
    return '"%s"' % s


def nom_classe_valeur(rel):
    """hasColor -> ColorValue. Le nom suit la relation pour qu'on puisse
    toujours remonter de la classe a la relation sans table."""
    base = rel[3:] if rel.startswith("has") else rel
    return base + "Value"


def ancetres(cls, parents):
    vus, pile = set(), [cls]
    while pile:
        c = pile.pop()
        if c is None or c in vus:
            continue
        vus.add(c)
        p = parents.get(c)
        pile.extend(p if isinstance(p, list) else [p])
    return vus


def plus_specifique_commune(classes):
    """Classe de sujet la plus specifique qui couvre toutes celles passees.
    Si une relation est portee par Books et par Movies_and_TV, son domaine est
    CreativeWorkProduct ; si elle est portee par Books et Automotive, c'est
    Product."""
    if not classes:
        return "Product"
    communs = None
    for c in classes:
        a = ancetres(c, PARENT_CLASSE)
        communs = a if communs is None else (communs & a)
    if not communs:
        return "Product"
    # la plus specifique = celle dont la chaine d'ancetres est la plus longue
    return max(communs, key=lambda c: len(ancetres(c, PARENT_CLASSE)))


def charge_schemaorg(chemin):
    """Proprietes et hierarchie de classes de schema.org, depuis le dump
    officiel. Sans lui, aucun alignement ne peut etre verifie, donc le script
    refuse de produire un fichier qui aurait l'air verifie sans l'etre."""
    if not os.path.exists(chemin):
        sys.exit("dump schema.org absent : %s\n"
                 "Recuperez-le :\n  curl -sL -o %s \\\n"
                 "    https://schema.org/version/latest/"
                 "schemaorg-current-https.jsonld" % (chemin, chemin))
    doc = json.load(io.open(chemin, encoding="utf-8"))

    def ids(n, cle):
        v = n.get(cle)
        if not v:
            return []
        v = [v] if isinstance(v, dict) else v
        return [x["@id"].split(":")[-1].split("/")[-1]
                for x in v if isinstance(x, dict)]

    props, parents, version = {}, {}, None
    for n in doc["@graph"]:
        t = n.get("@type")
        t = t if isinstance(t, list) else [t]
        nom = n["@id"].split(":")[-1].split("/")[-1]
        if "rdf:Property" in t:
            props[nom] = (ids(n, "schema:domainIncludes"),
                          ids(n, "schema:rangeIncludes"))
        elif "rdfs:Class" in t:
            parents[nom] = ids(n, "rdfs:subClassOf")
    version = doc.get("@context", {}).get("schemaVersion") or \
        doc.get("schemaVersion")
    return props, parents, version


def famille(ops):
    """Famille d'operateurs d'une relation, dans l'ordre de precedence de
    sample_annotation.py : une relation passe par plusieurs operateurs, et
    c'est le plus caracterisant qui nomme la valeur."""
    if "boolean_flag" in ops:
        return "boolean"
    trouvees = set(FAMILLES[o] for o in ops if o in FAMILLES)
    for f in PRECEDENCE:
        if f in trouvees:
            return f
    return None


# ---------------------------------------------------------------------------
def collecte():
    """Ce que les sorties publiees contiennent, relation par relation."""
    cfg = load_config(os.path.join(RACINE, "configs", "categories.yaml"))
    cats, sources, ops = defaultdict(set), defaultdict(set), defaultdict(set)
    triplets, distincts = Counter(), defaultdict(int)
    subsume, infos_cat = {}, {}
    for nom in sorted(os.listdir(RAPPORTS)):
        if not nom.endswith(".report.json"):
            continue
        cat = nom[: -len(".report.json")]
        r = json.load(io.open(os.path.join(RAPPORTS, nom), encoding="utf-8"))
        plan = make_plan(cfg, cat)
        infos_cat[cat] = (r.get("products_kept", 0), r.get("triples", 0),
                          r.get("taxonomy_edges", 0) or 0)
        for rel, st in (r.get("relations") or {}).items():
            n = st.get("triples", 0) if isinstance(st, dict) else 0
            if not n:
                continue
            cats[rel].add(cat)
            triplets[rel] += n
            d = st.get("distinct_normalized") or 0
            distincts[rel] = max(distincts[rel], d)
            spec = plan.relations.get(rel) or {}
            sources[rel] |= set(spec.get("sources") or [])
            for o in spec.get("ops") or []:
                ops[rel].add(o if isinstance(o, str) else o.get("op", "?"))
            if spec.get("subsumed_by"):
                subsume[rel] = [x for x in spec["subsumed_by"]]
    return cats, sources, ops, triplets, distincts, subsume, infos_cat


def aligne(rel, domaine, props, parents_schema, fam=None):
    """Force de l'alignement schema.org, et sa raison.

    Rend (predicat, cible, raison) ou (None, None, raison) : le predicat est
    rdfs:subPropertyOf quand l'alignement entraine quelque chose de vrai,
    rdfs:seeAlso quand il ne fait que signaler une parente."""
    if rel not in SCHEMA_ORG:
        return None, None, None
    cible = SCHEMA_ORG[rel].split(":", 1)[1]
    if cible not in props:
        return None, cible, "absent de schema.org"
    doms, rngs = props[cible]
    a_sujet = ancetres(SCHEMA_CLASSE[domaine], parents_schema)
    if not (set(doms) & a_sujet):
        return ("rdfs:seeAlso", cible,
                "domain mismatch: schema:%s is declared on %s, our subject is "
                "schema:%s" % (cible, ", ".join(sorted(doms)[:4]),
                               SCHEMA_CLASSE[domaine]))
    classes = [r for r in rngs if r in RANGE_CLASSE_OK]
    if classes:
        if fam == "personnes":
            classes.sort(key=lambda c: PREF_PERSONNE.index(c)
                         if c in PREF_PERSONNE else len(PREF_PERSONNE))
        return "rdfs:subPropertyOf", cible, classes[0]
    return ("rdfs:seeAlso", cible,
            "object model differs: none of the expected types of schema:%s "
            "(%s) can hold a normalised concept node, which is what the "
            "object is here -- a node carrying rdfs:label"
            % (cible, ", ".join(sorted(rngs))))


# ---------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", default=BASE_DEFAUT,
                    help="base des IRI ; doit etre celle des .nt.gz publies")
    ap.add_argument("--schemaorg", default=DUMP)
    ap.add_argument("-o", "--out", default=SORTIE)
    ap.add_argument("--verifie-seulement", action="store_true",
                    dest="verifie", help="table des alignements, rien d'ecrit")
    args = ap.parse_args(argv)

    props, parents_schema, version_schema = charge_schemaorg(args.schemaorg)
    cats, sources, ops, triplets, distincts, subsume, infos_cat = collecte()

    # --- famille d'operateurs, domaine, puis alignement ---------------------
    # La famille se calcule avant l'alignement : elle decide quel type attendu
    # choisir quand schema.org en propose plusieurs.
    familles = dict((rel, famille(ops[rel])) for rel in cats)
    domaine, alignement = {}, {}
    for rel in cats:
        classes = set(CLASSE_PAR_CAT.get(c, "Product") for c in cats[rel])
        domaine[rel] = plus_specifique_commune(classes)
        alignement[rel] = aligne(rel, domaine[rel], props, parents_schema,
                                 familles[rel])

    forts = sorted(r for r in alignement
                   if alignement[r][0] == "rdfs:subPropertyOf")
    faibles = sorted(r for r in alignement if alignement[r][0] == "rdfs:seeAlso")
    morts = sorted(r for r in SCHEMA_ORG if r not in cats)

    if args.verifie:
        print("schema.org : %d proprietes lues" % len(props))
        print("relations publiees : %d sur %d categories\n"
              % (len(cats), len(infos_cat)))
        l = max(len(r) for r in cats)
        for rel in sorted(cats, key=lambda r: (-len(cats[r]), -triplets[r])):
            p, c, raison = alignement[rel]
            if not c:
                continue
            print("%-*s %-22s %-20s %s" % (l, rel, "schema:" + c,
                                           domaine[rel],
                                           (p or "") + " -- " + str(raison)))
        print("\nFORT   %2d : %s" % (len(forts), ", ".join(forts)))
        print("FAIBLE %2d : %s" % (len(faibles), ", ".join(faibles)))
        print("alignements declares pour des relations ABSENTES du graphe "
              "%2d : %s" % (len(morts), ", ".join(morts)))
        return 0

    # --- classes de valeur --------------------------------------------------
    classe_valeur, familles_vues = {}, Counter()
    for rel in cats:
        f = familles[rel]
        familles_vues[f or "generique"] += 1
        if f == "boolean" or (distincts[rel] == 1 and "boolean_flag" in ops[rel]):
            parent = "BooleanValue"
        else:
            parent = CLASSE_VALEUR_FAMILLE.get(f, "FreeValue")
        classe_valeur[rel] = (nom_classe_valeur(rel), parent)

    # --- ecriture -----------------------------------------------------------
    B = args.base
    t = []
    a = t.append
    a("# " + "=" * 74)
    a("# Amazon-M3KG -- ontology of the released knowledge graph")
    a("#")
    a("# GENERATED BY build_ontology.py FROM THE RELEASED OUTPUTS.")
    a("# Do not edit by hand: every count, source key, domain and alignment")
    a("# below is read from out_final/reports/*.report.json and")
    a("# configs/categories.yaml, so that this file cannot describe a graph")
    a("# other than the one that is published.")
    a("#")
    a("# Alignments are verified against the official schema.org dump, not")
    a("# asserted: rdfs:subPropertyOf appears only where the target's")
    a("# declared domain accepts our subject class and its expected type can")
    a("# hold a concept node. Everywhere else the link is rdfs:seeAlso and")
    a("# m3kg:alignmentNote says what failed.")
    a("# " + "=" * 74)
    a("")
    for p, u in PREFIXES:
        a("@prefix %-7s <%s> ." % (p + ":", u.format(base=B)))
    a("")

    # --- en-tete d'ontologie ------------------------------------------------
    a("m3kg:ontology a owl:Ontology ;")
    a('    dct:title "Amazon-M3KG ontology"@en ;')
    a('    dct:description "The schema of Amazon-M3KG: product classes, '
      'relation vocabulary with domains and ranges, value classes, and '
      'verified alignments to schema.org."@en ;')
    a('    owl:versionInfo "%s" ;' % VERSION_JEU)
    a("    dct:license <%s> ;" % LICENCE)
    a('    vann:preferredNamespacePrefix "m3kg" ;')
    a("    vann:preferredNamespaceUri <%s> ;" % B)
    a("    dct:source <https://schema.org/> ,")
    a("        <https://gs1.org/voc/> ,")
    a("        <http://purl.org/goodrelations/v1> ,")
    a("        <http://www.w3.org/2004/02/skos/core> ;")
    a('    rdfs:comment "Reuse before declaration: schema.org carries the '
      'e-commerce type hierarchy (GoodRelations was absorbed into it in 2012) '
      'but states few axioms. This ontology supplies the axioms schema.org '
      'leaves out -- domain, range, property hierarchy -- and aligns to its '
      'terms rather than inventing new ones."@en ;')
    a('    rdfs:comment "The value nodes in the released N-Triples carry no '
      'rdf:type. They receive one by inference, from the rdfs:range of the '
      'relation that reaches them, so this ontology is usable without '
      're-exporting any data."@en .')
    a("")

    # --- proprietes d'annotation propres au jeu -----------------------------
    a("# " + "-" * 74)
    a("# Annotation properties: the metadata this ontology carries about")
    a("# itself. Declared so that the counts below are machine-readable.")
    a("# " + "-" * 74)
    ANNOTS = [
        ("sourceKey", "A metadata key of the Amazon record that this relation "
                      "is read from. Several keys per relation is the rule, "
                      "not the exception."),
        ("categoryCount", "How many of the released categories carry this "
                          "relation."),
        ("tripleCount", "How many triples this relation holds across the "
                        "whole release."),
        ("distinctValuesMax", "The largest number of distinct normalised "
                              "values this relation takes in any single "
                              "category."),
        ("alignmentNote", "Why an alignment is rdfs:seeAlso rather than "
                          "rdfs:subPropertyOf."),
        ("productClass", "The product class the items of a category belong "
                         "to."),
        ("productCount", "Tri-modal products released for a category."),
        ("publishedIn", "The released file a statement comes from."),
    ]
    for nom, desc in ANNOTS:
        a("m3kg:%s a owl:AnnotationProperty ;" % nom)
        a('    rdfs:label "%s" ;' % nom)
        a("    rdfs:comment %s@en ." % lit(desc))
    a("")

    # --- classes de sujet ---------------------------------------------------
    a("# " + "-" * 74)
    a("# Product classes. A book sold on Amazon is both a product and a")
    a("# creative work; schema.org declares author on CreativeWork and actor")
    a("# on Movie, so the finer typing is what makes those alignments valid.")
    a("# A category receives a creative-work class only when its items really")
    a("# are works: Toys_and_Games carries hasLanguage without being one.")
    a("# " + "-" * 74)
    for cls in ["Product", "CreativeWorkProduct", "BookProduct",
                "MovieProduct", "MusicAlbumProduct", "SoftwareProduct",
                "VideoGameProduct"]:
        porteuses = sorted(c for c in infos_cat
                           if plus_specifique_commune(
                               {CLASSE_PAR_CAT.get(c, "Product")}) == cls)
        a("cls:%s a owl:Class ;" % cls)
        a('    rdfs:label "%s" ;' % cls)
        parents = []
        if PARENT_CLASSE[cls]:
            parents.append("cls:%s" % PARENT_CLASSE[cls])
        parents.append("schema:%s" % SCHEMA_CLASSE[cls])
        a("    rdfs:subClassOf %s ;" % " , ".join(parents))
        if cls == "Product":
            a("    skos:closeMatch gs1:Product ;")
            a("    rdfs:comment %s@en ;"
              % lit("A tri-modal Amazon product: it has a title, a "
                    "description and at least one image, which is what the "
                    "release filter requires."))
        if porteuses:
            a("    rdfs:comment %s@en ."
              % lit("Categories typed with this class: %s."
                    % ", ".join(porteuses)))
        else:
            a("    rdfs:comment %s@en ."
              % lit("Abstract: no category is typed with this class "
                    "directly; its subclasses are."))
    a("")
    a("cls:ProductType a owl:Class ;")
    a('    rdfs:label "ProductType" ;')
    a("    rdfs:subClassOf skos:Concept ;")
    a("    rdfs:comment %s@en ."
      % lit("A node of the product-type taxonomy. Its subject is a type, not "
            "a product, which is why those edges are written at the end of "
            "the .kg after a comment line."))
    a("")

    # --- classes de valeur --------------------------------------------------
    a("# " + "-" * 74)
    a("# Value classes. A value is a normalised term, not a literal: it is a")
    a("# node with an rdfs:label, so SKOS is the right ceiling.")
    a("# " + "-" * 74)
    for cls in ["Value", "PersonValue", "OrganizationValue", "LexiconValue",
                "BinnedValue", "MappedValue", "BooleanValue", "FreeValue"]:
        a("cls:%s a owl:Class ;" % cls)
        a('    rdfs:label "%s" ;' % cls)
        a("    rdfs:subClassOf %s ;"
          % ("skos:Concept" if cls == "Value" else "cls:%s" % PARENT_VALEUR[cls]))
        a("    rdfs:comment %s@en ." % lit(COMMENTAIRE_VALEUR[cls]))
    a("")

    # --- categories ---------------------------------------------------------
    a("# " + "-" * 74)
    a("# The %d released categories." % len(infos_cat))
    a("# " + "-" * 74)
    a("cls:Category a owl:Class ;")
    a('    rdfs:label "Category" ;')
    a("    rdfs:subClassOf skos:Concept ;")
    a("    rdfs:comment %s@en ."
      % lit("One released category: its own graph, its own frozen splits."))
    a("")
    for cat in sorted(infos_cat):
        produits, trip, taxo = infos_cat[cat]
        a("cat:%s a cls:Category ;" % cat)
        a("    rdfs:label %s ;" % lit(cat.replace("_", " ")))
        a("    m3kg:productClass cls:%s ;" % CLASSE_PAR_CAT.get(cat, "Product"))
        a("    m3kg:productCount %d ;" % produits)
        a("    m3kg:tripleCount %d%s ." % (trip, ""))
    a("")

    # --- relations ----------------------------------------------------------
    a("# " + "-" * 74)
    a("# %d relations. Ordered as in the paper: by how many categories carry" % len(cats))
    a("# them, then by size. 'Pop.' figures are release-wide.")
    a("# " + "-" * 74)
    plus_specifiques = defaultdict(list)       # rel generale -> [rel precises]
    for rel, couvrantes in subsume.items():
        for c in couvrantes:
            if c in cats:
                plus_specifiques[rel].append(c)

    sous_propriete = {}                        # rel precise -> rel generale
    for generale, precises in plus_specifiques.items():
        for p in precises:
            sous_propriete[p] = generale

    for rel in sorted(cats, key=lambda r: (-len(cats[r]), -triplets[r], r)):
        vcls, vparent = classe_valeur[rel]
        pred, cible, raison = alignement[rel]
        a("rel:%s a owl:ObjectProperty ;" % rel)
        a("    rdfs:label %s ;" % lit(rel))
        a("    rdfs:domain cls:%s ;" % domaine[rel])
        a("    rdfs:range cls:%s ;" % vcls)
        if rel in sous_propriete:
            a("    rdfs:subPropertyOf rel:%s ;" % sous_propriete[rel])
        if pred == "rdfs:subPropertyOf":
            a("    rdfs:subPropertyOf schema:%s ;" % cible)
        elif pred == "rdfs:seeAlso":
            a("    rdfs:seeAlso schema:%s ;" % cible)
            a("    m3kg:alignmentNote %s@en ;" % lit(raison))
        a("    m3kg:categoryCount %d ;" % len(cats[rel]))
        a("    m3kg:tripleCount %d ;" % triplets[rel])
        if distincts[rel]:
            a("    m3kg:distinctValuesMax %d ;" % distincts[rel])
        for cle in sorted(sources[rel]):
            a("    m3kg:sourceKey %s ;" % lit(cle))
        a("    m3kg:publishedIn %s ." % lit("<CAT>.kg"))
        # la classe de valeur de cette relation
        a("cls:%s a owl:Class ;" % vcls)
        a('    rdfs:label "%s" ;' % vcls)
        if pred == "rdfs:subPropertyOf" and raison in RANGE_CLASSE_OK:
            a("    rdfs:subClassOf cls:%s , schema:%s ;" % (vparent, raison))
        else:
            a("    rdfs:subClassOf cls:%s ;" % vparent)
        a("    rdfs:comment %s@en ."
          % lit("Values of rel:%s, in %d categor%s."
                % (rel, len(cats[rel]), "y" if len(cats[rel]) == 1 else "ies")))
        a("")

    # --- relation de taxonomie ---------------------------------------------
    taxo_total = sum(v[2] for v in infos_cat.values())
    cats_taxo = sorted(c for c in infos_cat if infos_cat[c][2])
    a("# " + "-" * 74)
    a("# The one taxonomy relation. Its subject is a product type, so it is")
    a("# neither a product attribute nor reachable from a product.")
    a("# " + "-" * 74)
    a("rel:hasSubtype a owl:ObjectProperty ;")
    a('    rdfs:label "hasSubtype" ;')
    a("    rdfs:domain cls:ProductType ;")
    a("    rdfs:range cls:ProductType ;")
    a("    rdfs:subPropertyOf skos:narrower ;")
    a("    m3kg:categoryCount %d ;" % len(cats_taxo))
    a("    m3kg:tripleCount %d ;" % taxo_total)
    a("    m3kg:publishedIn %s ;" % lit("<CAT>.kg, taxonomy block"))
    a("    rdfs:comment %s@en ."
      % lit("Broad type to narrow type, as in 'Bag hasSubtype Clutch', which "
            "is the direction of skos:narrower and the inverse of "
            "rdfs:subClassOf. Carried by %s." % ", ".join(cats_taxo)))
    a("")

    # --- signaux hors graphe ------------------------------------------------
    a("# " + "-" * 74)
    a("# Published OUTSIDE the graph, in <CAT>.signal. Derived from Amazon")
    a("# rating aggregates, so they can leak into a test split; they are kept")
    a("# out of the .kg on purpose and declared here only so that a reuser")
    a("# knows they exist and why they are separate.")
    a("# " + "-" * 74)
    for nom, desc in sorted(SIGNAUX.items()):
        vcls = nom_classe_valeur(nom)
        a("rel:%s a owl:ObjectProperty ;" % nom)
        a('    rdfs:label "%s" ;' % nom)
        a("    rdfs:domain cls:Product ;")
        a("    rdfs:range cls:%s ;" % vcls)
        a("    m3kg:publishedIn %s ;" % lit("<CAT>.signal"))
        a("    rdfs:comment %s@en ." % lit(desc + " Excluded from the graph: "
                                           "it may leak into a test split."))
        a("cls:%s a owl:Class ;" % vcls)
        a('    rdfs:label "%s" ;' % vcls)
        a("    rdfs:subClassOf cls:%s ;" % CLASSE_SIGNAL)
        a("    rdfs:comment %s@en ."
          % lit("Values of rel:%s, published in <CAT>.signal and not in the "
                "graph." % nom))
    a("")

    # --- modalites ----------------------------------------------------------
    a("# " + "-" * 74)
    a("# The three modalities. The properties are schema.org's own; what is")
    a("# declared here is only which file carries each one.")
    a("# " + "-" * 74)
    for prop, fichier, note in (
            ("rdfs:label", "<CAT>.link",
             "The product title, verbatim from the Amazon record."),
            ("schema:description", "<CAT>.text",
             "Title and description, carried verbatim from Amazon Reviews "
             "2023; no licence is stated upstream, so they are passed on for "
             "research use with attribution."),
            ("schema:image", "<CAT>.image",
             "An image URL. No pixels are redistributed.")):
        a("%s m3kg:publishedIn %s ;" % (prop, lit(fichier)))
        a("    rdfs:comment %s@en ." % lit(note))
    a("")

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    io.open(args.out, "w", encoding="utf-8").write("\n".join(t) + "\n")

    # --- compte rendu -------------------------------------------------------
    print("ecrit : %s" % args.out)
    print("  base des IRI          : %s" % B)
    print("  dump schema.org       : %d proprietes" % len(props))
    print("  categories            : %d" % len(infos_cat))
    print("  relations             : %d (+ hasSubtype, + %d signaux)"
          % (len(cats), len(SIGNAUX)))
    print("  classes de produit    : %d" % len(PARENT_CLASSE))
    print("  classes de valeur     : %d nommees + %d familles"
          % (len(cats), len(PARENT_VALEUR)))
    print("  alignements FORT      : %d  %s" % (len(forts), ", ".join(forts)))
    print("  alignements FAIBLE    : %d  %s" % (len(faibles), ", ".join(faibles)))
    print("  sous-proprietes       : %s"
          % ("; ".join("%s <- %s" % (g, ", ".join(sorted(p)))
                       for g, p in sorted(plus_specifiques.items())) or "aucune"))
    if morts:
        print("  ATTENTION alignements declares pour des relations absentes "
              "du graphe : %s" % ", ".join(morts))
    print("  familles de valeur    : %s"
          % ", ".join("%s=%d" % (k, v) for k, v in familles_vues.most_common()))
    print("  lignes                : %d" % len(t))
    return 0


if __name__ == "__main__":
    sys.exit(main())
