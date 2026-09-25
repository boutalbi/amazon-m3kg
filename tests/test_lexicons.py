#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests de l'extraction lexicale des titres.

Trois familles de cas, dans cet ordre d'importance :

  1. LES BORNES. Un terme court ne doit jamais s'allumer a l'interieur d'un
     mot : sans borne, 'tie' se declenche sur 'Aesthetic', 'men' sur 'women'
     et 'ring' sur 'earring'. C'est le defaut qui factory le plus de faux
     triplets et il est invisible dans les statistiques agregees.
  2. L'ARBITRAGE ENTRE TERMES. 'Dress Shoes' est une chaussure, pas une robe.
  3. LES REFUS. Un titre sans terme connu ne doit rien produire.
"""
import io
import json
import os
import sys
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
import build_trimodal_kg as B  # noqa: E402

MODE = json.load(io.open(
    os.path.join(RACINE, "configs", "rules", "fashion_rules.json"),
    encoding="utf-8"))
COMMUN = json.load(io.open(
    os.path.join(RACINE, "configs", "rules", "common_rules.json"),
    encoding="utf-8"))


def libelles(lexique, texte):
    return [l for _p, l, _b in B._find_terms(B.compile_lexicon(lexique), texte)]


def dominant(lexique, texte):
    trouves = B._find_terms(B.compile_lexicon(lexique), texte)
    return B._dominant(trouves) if trouves else None


class TestBornes(unittest.TestCase):
    """Un terme ne s'allume jamais a l'interieur d'un mot."""

    def test_tie_pas_dans_aesthetic(self):
        self.assertEqual(libelles({"tie": "Tie"}, "Aesthetic Lingerie"), [])

    def test_men_pas_dans_women(self):
        self.assertEqual(libelles({"men": "Men"}, "Womens Dress"), [])

    def test_men_pas_dans_management(self):
        self.assertEqual(libelles({"men": "Men"}, "Management Manual"), [])

    def test_ring_pas_dans_earring(self):
        self.assertEqual(libelles({"ring": "Ring"}, "Gold Earrings"), [])

    def test_top_pas_dans_laptop(self):
        self.assertEqual(libelles({"top": "Top"}, "Laptop Sleeve"), [])

    def test_suit_pas_dans_swimsuit(self):
        self.assertEqual(libelles({"suit": "Suit"}, "Swimsuit"), [])

    def test_bra_pas_dans_bracelet(self):
        self.assertEqual(libelles({"bra": "Bra"}, "Silver Bracelet"), [])


class TestSeparateurs(unittest.TestCase):
    """Espace, tiret ou rien : le meme terme."""

    def test_trois_ecritures(self):
        lex = {"t-shirt": "T-Shirt"}
        for ecriture in ("T-Shirt", "T Shirt", "Tshirt", "TSHIRT"):
            self.assertEqual(libelles(lex, "Womens %s Black" % ecriture),
                             ["T-Shirt"], ecriture)

    def test_terme_multi_mots(self):
        self.assertEqual(libelles({"sterling silver": "Sterling Silver"},
                                  "925 Sterling Silver Ring"),
                         ["Sterling Silver"])


class TestArbitrage(unittest.TestCase):

    def test_terme_long_bat_terme_court(self):
        lex = {"dress": "Dress", "shoe": "Shoes", "dress shoe": "Shoes"}
        self.assertEqual(libelles(lex, "Mens Dress Shoe Leather"), ["Shoes"])

    def test_dominant_suit_la_repetition(self):
        # cas reel : 'Pant' fermait la marche mais 'Short' revient deux fois
        lex = MODE["product_type_map"]
        self.assertEqual(
            dominant(lex, "Womens Running Workout Shorts Yoga Fitness Short Pant"),
            "Shorts")

    def test_dominant_departage_a_droite(self):
        # une occurrence chacun : la tete du nom compose l'emporte
        lex = MODE["product_type_map"]
        self.assertEqual(dominant(lex, "Mini Summer T-Shirt Dress"), "Dress")


class TestRefus(unittest.TestCase):

    def test_titre_sans_terme_connu(self):
        self.assertIsNone(dominant(MODE["product_type_map"],
                                   "Brooks Launch 5 Black Ebony Primer Grey 11 B"))

    def test_population_ignore_ce_qui_n_est_pas_une_population(self):
        self.assertEqual(libelles(COMMUN["population_map"], "Silverware Set"), [])


class TestPopulation(unittest.TestCase):

    def test_compose_donne_deux_libelles(self):
        # 'Baby Girls' doit rejoindre les Baby ET les Girls, pas former une
        # troisieme entite
        self.assertEqual(
            sorted(set(libelles(COMMUN["population_map"], "Baby Girls Fur Vest"))),
            ["Baby", "Girls"])

    def test_possessif(self):
        self.assertIn("Women", libelles(COMMUN["population_map"],
                                        "Women's Cotton Maxi Dress"))

    def test_termes_ambigus_ecartes(self):
        # 'Cat Print' est un motif, pas un destinataire ; 'Juniors' est une
        # coupe aux Etats-Unis et un age ailleurs
        for titre in ("Cat Print T-Shirt", "Dog Face Hoodie", "Juniors Top"):
            self.assertEqual(libelles(COMMUN["population_map"], titre), [],
                             titre)


class TestTailles(unittest.TestCase):

    def _tailles(self, titre):
        out = []
        for _p, libelle, brut in B._find_terms(B.compile_lexicon(B._TAILLES_LETTRES), titre):
            if len(brut) == 1 and brut.islower():
                continue
            if libelle not in out:
                out.append(libelle)
        return out

    def test_lettres_multiples(self):
        self.assertEqual(self._tailles("Womens Dress S M L XL"),
                         ["S", "M", "L", "XL"])

    def test_casse_ignoree_au_dela_d_une_lettre(self):
        self.assertEqual(self._tailles("Size xl Black"), ["XL"])

    def test_lettre_minuscule_isolee_refusee(self):
        # 'Women's' ne doit pas produire la taille S
        self.assertEqual(self._tailles("Women's Dress"), [])

    def test_synonymes_ramenes_a_une_forme(self):
        self.assertEqual(self._tailles("3X-Large"), self._tailles("XXXL"))

    def test_mesures_converties_vers_une_seule_unite(self):
        a = list(B._TAILLE_MESUREE.finditer("18 inch Chain"))
        b = list(B._TAILLE_MESUREE.finditer("45.7 cm Chain"))
        self.assertTrue(a and b)
        pouces = float(a[0].group("n")) * B._VERS_CM["inch"]
        cm = float(b[0].group("n")) * B._VERS_CM["cm"]
        self.assertLess(abs(pouces - cm), 0.1)

    def test_nombre_sans_unite_refuse(self):
        # dans un titre, un nombre nu est aussi souvent un lot ou un modele
        self.assertEqual(list(B._TAILLE_MESUREE.finditer("Pack of 3 Socks")), [])


class TestSousTypes(unittest.TestCase):

    def test_sous_type_cherche_sous_son_type(self):
        # 'boot cut' est une coupe de jean, pas une botte : le sous-lexique des
        # chaussures ne doit pas etre consulte pour un jean
        sous = MODE["product_subtype_map"]
        self.assertIn("Bootcut Jeans",
                      libelles(sous["Jeans"], "Womens Boot Cut Jeans Blue"))
        self.assertNotIn("Boot",
                         libelles(sous["Jeans"], "Womens Boot Cut Jeans Blue"))

    def test_chaque_type_a_sous_types_existe_comme_type(self):
        # un sous-lexique dont le type n'est pas produit par le lexique des
        # types ne serait jamais consulte
        types = set(MODE["product_type_map"].values())
        for t in MODE["product_subtype_map"]:
            self.assertIn(t, types, t)


if __name__ == "__main__":
    unittest.main(verbosity=1)
