#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests de la normalisation des dimensions (hasSize et assimiles)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from build_trimodal_kg import parse_dimensions as pd


def test_ecritures_equivalentes():
    """Toutes ces ecritures designent la meme taille."""
    attendu = "48 x 48 cm"
    for forme in ("48*48", "48 * 48", "48x48", "48 x 48", "48X48",
                  "48cm*48cm", "48 cm x 48 cm", "48cm x 48cm",
                  "48-x-48-cm", "48 by 48 cm", "48×48"):
        assert pd(forme) == attendu, "%r -> %r" % (forme, pd(forme))


def test_conversion_pouces_vers_cm():
    assert pd("12x16 inches") == "30.5 x 40.6 cm"
    assert pd('30" x 40"') == "76.2 x 101.6 cm"
    assert pd("12-x-12-inch") == "30.5 x 30.5 cm"
    assert pd("46'' x 46''") == "116.8 x 116.8 cm"


def test_unite_ecrite_une_seule_fois():
    """'12x16 inches' : l'unite finale vaut pour les deux dimensions."""
    assert pd("12x16 inches") == pd("12 inches x 16 inches")


def test_trois_dimensions():
    assert pd("52x28x8 inch") == "132.1 x 71.1 x 20.3 cm"
    assert pd("10 x 20 x 30 cm") == "10 x 20 x 30 cm"


def test_parenthese_ignoree():
    assert pd("47x47 inch (pack of 1)") == "119.4 x 119.4 cm"
    assert pd("30x40 inch (pack of 1)") == pd("30 x 40 inches")


def test_dimension_simple():
    assert pd("8mm") == "0.8 cm"
    assert pd("10 inch") == "25.4 cm"
    assert pd("2 m") == "200 cm"


def test_decimale_eclatee_par_la_source():
    """Amazon ecrit indifferemment '7.5 inches' et '7 5 inch'."""
    assert pd("7 5 inch") == pd("7.5 inches") == "19.1 cm"
    assert pd("8 5 inch") == pd("8.5 inches")
    assert pd("7 25 inch") == pd("7.25 inches")


def test_unite_cible_pouces():
    assert pd("30x40cm", unite_cible="in") == "11.8 x 15.7 in"
    assert pd("48*48", unite_cible="in") == "48 x 48 in"


def test_unite_supposee_configurable():
    """Sans unite ecrite, on peut supposer le pouce plutot que l'unite cible."""
    assert pd("48*48") == "48 x 48 cm"                       # defaut
    assert pd("48*48", unite_supposee="in") == "121.9 x 121.9 cm"


def test_non_dimensions_rejetees():
    """Ce qui n'est pas une mesure de longueur doit etre laisse tranquille."""
    for forme in ("Small", "One Size", "Large", "XL", "146 x 38 month",
                  "12 count", "3 pack", "500 ml", "16 GB", "Medium",
                  "", "Taille unique"):
        assert pd(forme) is None, "%r -> %r" % (forme, pd(forme))


def test_dimension_noyee_dans_du_texte():
    """La mesure est extraite meme entouree de qualificatifs."""
    assert pd("small 4x1.5 inch") == "10.2 x 3.8 cm"
    assert pd("12 x 12 inch - 25 sheets") == "30.5 x 30.5 cm"
    assert pd("16x20 no frame") == pd("16x20 canvas wrap") == "16 x 20 cm"


def test_double_unite_barre_oblique():
    """'30x40cm/12x16inch' : la meme mesure ecrite deux fois, on prend la 1re."""
    assert pd("30x40cm/12x16inch") == "30 x 40 cm"
    assert pd('30x40cm/12"x16') == "30 x 40 cm"


def test_unite_non_longueur_bloque_la_recherche():
    """Sans ce garde-fou, '146 x 38 month' serait lu '146 x 38 cm'."""
    assert pd("146 x 38 month") is None
    assert pd("2 x 3 pack") is None
    assert pd("4 x 6 count") is None


def test_trop_de_dimensions():
    assert pd("1 x 2 x 3 x 4 cm") is None


def test_zero_rejete():
    assert pd("0 x 40 cm") is None


if __name__ == "__main__":
    n = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            fn()
            n += 1
            print("  ok  %s" % nom)
    print("%d tests de dimensions passent." % n)
