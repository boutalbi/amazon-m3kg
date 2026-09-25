#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests du decoupage intelligent sur separateur ambigu."""

import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from build_trimodal_kg import build_weak_split_index, _split_value, _WEAK_SEPS, match_key


def index(corpus, keep_whole=(), min_evidence=3):
    """Simule la passe 1 sur un corpus de valeurs brutes, puis construit l'index."""
    atomes, entiers = Counter(), Counter()
    for valeur in corpus:
        if any(sep in valeur for sep in _WEAK_SEPS):
            entiers[valeur] += 1
        else:
            atomes[match_key(valeur)] += 1
    return build_weak_split_index(atomes, entiers, _WEAK_SEPS,
                                  min_evidence=min_evidence, keep_whole=keep_whole)


def test_genre_coupe():
    """'Action & Adventure' se coupe car Action et Adventure existent seuls."""
    corpus = (["Action"] * 5 + ["Adventure"] * 4 + ["Action & Adventure"] * 3
              + ["Comedy"] * 6)
    idx = index(corpus)
    assert idx.get("Action & Adventure") == ["Action", "Adventure"], idx


def test_marque_ne_coupe_pas():
    """'Bath & Body Works' reste entier : aucun fragment n'existe seul."""
    corpus = (["Bath & Body Works"] * 40 + ["AVON"] * 10 + ["KISS"] * 8
              + ["Maybelline"] * 6)
    assert index(corpus) == {}


def test_fragments_identiques():
    """'Johnson & Johnson' reste entier meme si 'Johnson' est atteste seul."""
    corpus = ["Johnson"] * 20 + ["Johnson & Johnson"] * 15
    assert index(corpus) == {}


def test_repetition_sur_virgule():
    """Mais 'Vehicle Specific, Vehicle Specific' est une liste redondante :
    la virgule n'est pas une conjonction, on coupe."""
    corpus = ["Vehicle Specific"] * 20 + ["Vehicle Specific, Vehicle Specific"] * 5
    idx = index(corpus)
    assert idx.get("Vehicle Specific, Vehicle Specific") == \
        ["Vehicle Specific", "Vehicle Specific"], idx


def test_underscore_et_espace_equivalents():
    """match_key doit rabattre l'underscore : 'Air_powered' == 'Air Powered'."""
    from build_trimodal_kg import match_key as mk
    assert mk("Air_powered") == mk("Air Powered") == "air powered"
    assert mk("Not_applicable") == mk("not applicable")


def test_liste_exception():
    """Une forme protegee par la table de regles n'est jamais coupee."""
    corpus = (["Bath"] * 9 + ["Body Works"] * 7 + ["Bath & Body Works"] * 5)
    assert index(corpus).get("Bath & Body Works") == ["Bath", "Body Works"]
    assert index(corpus, keep_whole=["Bath & Body Works"]) == {}


def test_preuve_insuffisante():
    """Un fragment vu une seule fois ne suffit pas a justifier la coupe."""
    corpus = ["Adventure"] * 1 + ["Action"] * 10 + ["Action & Adventure"] * 3
    assert index(corpus, min_evidence=3) == {}


def test_acteurs_separateur_sur():
    """Le point-virgule coupe toujours, sans avoir besoin de preuve."""
    parts = _split_value("Tom Hanks; Meg Ryan; Bill Pullman", [";"], 3)
    assert parts == ["Tom Hanks", "Meg Ryan", "Bill Pullman"], parts


def test_esperluette_collee_intacte():
    """'AT&T' n'a pas d'espaces autour du &, il n'est jamais candidat."""
    corpus = ["AT&T"] * 10 + ["Verizon"] * 8
    assert index(corpus) == {}


def test_trois_fragments():
    corpus = (["Rock"] * 9 + ["Pop"] * 8 + ["Jazz"] * 7
              + ["Rock, Pop, Jazz"] * 4)
    assert index(corpus).get("Rock, Pop, Jazz") == ["Rock", "Pop", "Jazz"]


def test_titre_avec_esperluette():
    """Un titre de film garde son & : les fragments ne sont pas attestes."""
    corpus = (["Bonnie & Clyde"] * 3 + ["Casablanca"] * 4 + ["Titanic"] * 5
              + ["Fargo"] * 2)
    assert index(corpus) == {}


def test_keep_roles():
    """Le champ 'store' de Books porte la mention de responsabilite."""
    from collections import Counter as _C
    from build_trimodal_kg import OPS, OpContext

    def appliquer(valeur, roles=("author",)):
        ctx = OpContext(relation="hasAuthor", params={"roles": list(roles)},
                        rules={}, person=None, pass_no=2, collector={},
                        valuemap={}, side={}, stats=_C())
        return OPS["keep_roles"]([valeur], ctx)

    assert appliquer("Nora Roberts (Author)") == ["Nora Roberts"]
    assert appliquer("Wu Jun (Author), Reading Room (Reader)") == ["Wu Jun"]
    assert appliquer("Mary Pope Osborne (Author), Sal Murdocca (Illustrator)") \
        == ["Mary Pope Osborne"]
    # une valeur deja propre traverse intacte : la source 'author/name' est melangee
    assert appliquer("J.K. Rowling") == ["J.K. Rowling"]
    assert appliquer("Stephen King") == ["Stephen King"]
    # aucun role voulu -> rien
    assert appliquer("Acme Corp (Manufacturer)") == []


if __name__ == "__main__":
    total = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            fn()
            total += 1
            print("  ok  %s" % nom)
    print("%d tests de decoupage passent." % total)
