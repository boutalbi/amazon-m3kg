#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests du nettoyage des mentions accolees aux noms (strip_roles / keep_roles)."""

import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from build_trimodal_kg import OPS, OpContext


def appliquer(op, valeurs, relation="hasArtist", **params):
    ctx = OpContext(relation=relation, params=params, rules={}, person=None,
                    pass_no=2, collector={}, valuemap={}, side={}, stats=Counter())
    return OPS[op](list(valeurs), ctx)


def strip(v, **params):
    res = appliquer("strip_roles", [v], **params)
    return res[0] if res else None


# ------------------------------------------------------------------ roles

def test_role_simple_retire():
    assert strip("Wayv (Artist)") == "Wayv"
    assert strip("Various Artists (Performer)") == "Various Artists"
    assert strip("Nora Roberts (Author)") == "Nora Roberts"


def test_role_multiple_retire():
    assert strip("Bach,j.s. (Artist, Composer)") == "Bach,j.s."
    assert strip("Smith (Author & Illustrator)") == "Smith"
    assert strip("Dupont (Auteur et Compositeur)") == "Dupont"


def test_etiquette_de_fiche_retiree():
    """Le cas signale : 'Wayv (Artist) Format: Audio Cd' -> 'Wayv'."""
    assert strip("Wayv (Artist) Format: Audio Cd") == "Wayv"
    assert strip("Various Artists (Artist) Format: Vinyl") == "Various Artists"
    assert strip("Various Artists (Performer) Format: Audio Cassette") == "Various Artists"
    assert strip("Beethoven,ludwig van (Artist) Format: Audio Cd") == "Beethoven,ludwig van"
    assert strip("Un Nom Rated: PG-13") == "Un Nom"


def test_parenthese_qui_fait_partie_du_nom():
    """Toutes les parentheses ne sont pas des roles."""
    for v in ("BMG Rights Management (US) LLC",
              "BMG Rights Management (UK) Ltd",
              "Album-Oriented Rock (AOR)",
              "Mvd (Generic)",
              "SHRAPNEL (ORCH)",
              "Summit (Classical)"):
        assert strip(v) == v, "%r a ete abime en %r" % (v, strip(v))


def test_deux_points_qui_font_partie_du_nom():
    """'Mot:' n'est une etiquette que si le mot est dans la liste fermee."""
    for v in ("Nikki Sixx: Heroin Diaries", "Km: 0", "Re: Member", "D: Ream"):
        assert strip(v) == v, "%r a ete abime en %r" % (v, strip(v))


def test_valeur_propre_intacte():
    for v in ("J.K. Rowling", "Stephen King", "Wayv", "Daft Punk"):
        assert strip(v) == v


def test_valeur_reduite_a_rien():
    """'(Artist) Format: Audio Cd' ne contient aucun nom : rien ne sort."""
    assert appliquer("strip_roles", ["(Artist) Format: Audio Cd"]) == []


def test_roles_personnalisables():
    assert strip("Acme (Manufacturer)") == "Acme (Manufacturer)"
    assert strip("Acme (Manufacturer)", extra_roles=["manufacturer"]) == "Acme"


def test_etiquettes_conservables():
    assert strip("Wayv (Artist) Format: Audio Cd", keep_labels=True) == "Wayv Format: Audio Cd"


# ------------------------------------------------------------------ keep_roles

def test_keep_roles_selectionne():
    """keep_roles FILTRE (une seule personne retenue), strip_roles NETTOIE."""
    r = appliquer("keep_roles", ["Wu Jun (Author), Reading Room (Reader)"],
                  relation="hasAuthor", roles=["author"])
    assert r == ["Wu Jun"]


if __name__ == "__main__":
    n = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            fn()
            n += 1
            print("  ok  %s" % nom)
    print("%d tests de roles passent." % n)
