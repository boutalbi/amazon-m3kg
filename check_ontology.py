#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Verifie ontology/amazon-m3kg.ttl : il parse, il est complet, il entraine.

Une ontologie que personne ne peut verifier ne vaut pas grand-chose. Ce
script est l'epreuve, et il est volontairement separe du generateur : si le
meme fichier produisait et validait, une erreur de modele passerait des deux
cotes.

Trois questions, dans cet ordre.

  1. PARSE. Un Turtle qui ne parse pas n'est pas une ontologie.

  2. COMPLETUDE. Toute IRI du namespace citee quelque part doit etre
     declaree quelque part : une classe de valeur oubliee, un parent
     mal orthographie, et le fichier devient un piege silencieux. Toute
     propriete d'objet doit porter un domaine et un co-domaine -- c'est
     precisement ce qui manquait avant ce fichier.

  3. ENTAILMENT. La seule preuve qui compte : sur un triplet tel que les
     .nt.gz en contiennent, un raisonneur RDFS doit retrouver (a) le type du
     noeud de valeur, que les donnees ne declarent pas, (b) son type
     schema.org quand l'alignement est fort, et (c) le triplet general que la
     subsomption avait retire a la construction. Si ces trois-la sortent,
     l'ontologie rend service sans qu'une ligne de donnees soit reexportee.

    python check_ontology.py
    python check_ontology.py --ttl autre.ttl --base https://w3id.org/...

Depend de rdflib (pip install rdflib).
"""
import argparse
import os
import sys

try:
    from rdflib import Graph, URIRef, RDF, RDFS, OWL
except ImportError:
    sys.exit("rdflib manquant : pip install rdflib")

RACINE = os.path.dirname(os.path.abspath(__file__))
TTL = os.path.join(RACINE, "ontology", "amazon-m3kg.ttl")
BASE = "https://m3kg.example/"

# Namespaces qu'il n'est pas de notre ressort de declarer.
EXTERNES = ("https://schema.org/", "http://www.w3.org/", "https://gs1.org/",
            "http://purl.org/")


def ferme_rdfs(g):
    """Cloture RDFS minimale : sous-propriete, domaine, co-domaine,
    sous-classe. Ecrite a la main plutot que tiree d'un raisonneur complet
    pour que l'on voie exactement quelles regles sont appliquees."""
    change = True
    while change:
        change = False
        for s, p, o in list(g):
            for sup in g.objects(p, RDFS.subPropertyOf):
                if (s, sup, o) not in g:
                    g.add((s, sup, o))
                    change = True
            for dom in g.objects(p, RDFS.domain):
                if (s, RDF.type, dom) not in g:
                    g.add((s, RDF.type, dom))
                    change = True
            for rng in g.objects(p, RDFS.range):
                if (o, RDF.type, rng) not in g:
                    g.add((o, RDF.type, rng))
                    change = True
            if p == RDF.type:
                for sup in g.objects(o, RDFS.subClassOf):
                    if (s, RDF.type, sup) not in g:
                        g.add((s, RDF.type, sup))
                        change = True


def court(iri, base):
    return (str(iri).replace(base + "class/", "cls:")
            .replace(base + "relation/", "rel:").replace(base, "m3kg:")
            .replace("https://schema.org/", "schema:")
            .replace("http://www.w3.org/2004/02/skos/core#", "skos:"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ttl", default=TTL)
    ap.add_argument("--base", default=BASE)
    args = ap.parse_args(argv)
    if not os.path.exists(args.ttl):
        sys.exit("absent : %s\nGenerez-le : python build_ontology.py"
                 % args.ttl)
    B = args.base

    # --- 1. parse ----------------------------------------------------------
    g = Graph()
    g.parse(args.ttl, format="turtle")
    print("1. parse       : %d triplets, %d sujets"
          % (len(g), len(set(g.subjects()))))

    # --- 2. completude -----------------------------------------------------
    declares = set()
    for t in (OWL.Class, OWL.ObjectProperty, OWL.AnnotationProperty,
              OWL.Ontology, URIRef(B + "class/Category")):
        declares |= set(g.subjects(RDF.type, t))
    manquants = set()
    for s, _p, o in g:
        for n in (s, o):
            if not isinstance(n, URIRef):
                continue
            u = str(n)
            if (u.startswith(EXTERNES) or not u.startswith(B) or u == B):
                continue
            if n not in declares:
                manquants.add(u)
    classes = set(g.subjects(RDF.type, OWL.Class))
    props = set(g.subjects(RDF.type, OWL.ObjectProperty))
    sans_dom = sorted(court(p, B) for p in props
                      if not list(g.objects(p, RDFS.domain)))
    sans_rng = sorted(court(p, B) for p in props
                      if not list(g.objects(p, RDFS.range)))
    print("2. completude  : %d classes, %d proprietes d'objet"
          % (len(classes), len(props)))
    print("   IRI citees mais non declarees : %d%s"
          % (len(manquants),
             "  -> " + ", ".join(sorted(manquants)[:5]) if manquants else ""))
    print("   sans rdfs:domain : %d%s"
          % (len(sans_dom), "  -> " + ", ".join(sans_dom) if sans_dom else ""))
    print("   sans rdfs:range  : %d%s"
          % (len(sans_rng), "  -> " + ", ".join(sans_rng) if sans_rng else ""))

    # --- 3. entailment -----------------------------------------------------
    # Un film et un acteur, exactement comme un .nt.gz les ecrit : le noeud
    # de valeur n'a aucun rdf:type dans les donnees.
    d = Graph()
    for t in g:
        d.add(t)
    film = URIRef(B + "product/B000TESTXX")
    acteur = URIRef(B + "entity/hasActor/Robert%20De%20Niro")
    d.add((film, URIRef(B + "relation/hasActor"), acteur))
    d.add((film, RDF.type, URIRef(B + "class/MovieProduct")))
    ferme_rdfs(d)

    tf = sorted(court(x, B) for x in d.objects(film, RDF.type))
    tv = sorted(court(x, B) for x in d.objects(acteur, RDF.type))
    contrib = (film, URIRef(B + "relation/hasContributor"), acteur) in d
    sch = (film, URIRef("https://schema.org/actor"), acteur) in d
    print("3. entailment  : a partir d'UN triplet de donnees")
    print("   le produit est : %s" % ", ".join(tf))
    print("   la valeur est  : %s" % ", ".join(tv))
    print("   rel:hasContributor restitue par la hierarchie : %s" % contrib)
    print("   schema:actor restitue par l'alignement        : %s" % sch)

    ok = (not manquants and not sans_dom and not sans_rng and contrib and sch
          and "cls:PersonValue" in tv and "schema:Person" in tv)
    print("\nVERDICT : %s" % ("tout passe" if ok else "A CORRIGER"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
