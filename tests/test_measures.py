#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests des etapes 2, 3 et 4 du plan de normalisation :
conversions d'unites et binning, drapeaux booleens, lecture des ages.

Comme pour les dimensions, l'essentiel des cas verifie des REFUS. Une
conversion qui devine une unite absente ou ignore une unite qu'elle ne connait
pas factory des valeurs fausses que plus rien ne signale ensuite.
"""
import io
import json
import os
import sys
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from build_trimodal_kg import (  # noqa: E402
    bin_value, parse_age_min_months, parse_quantity,
)

REGLES = json.load(io.open(
    os.path.join(RACINE, "configs", "rules", "common_rules.json"),
    encoding="utf-8"))


class TestConversionMasse(unittest.TestCase):

    def test_livres_vers_grammes(self):
        self.assertAlmostEqual(parse_quantity("1 Pounds", "mass"), 453.59237, 3)

    def test_onces_vers_grammes(self):
        self.assertAlmostEqual(parse_quantity("16 Ounces", "mass"), 453.59, 1)

    def test_kilos_vers_grammes(self):
        self.assertAlmostEqual(parse_quantity("0.1 Kilograms", "mass"), 100.0, 6)

    def test_virgule_decimale(self):
        self.assertAlmostEqual(parse_quantity("1,5 kg", "mass"), 1500.0, 6)

    def test_trois_ecritures_du_meme_poids_convergent(self):
        a = parse_quantity("1 Pounds", "mass")
        b = parse_quantity("16 Ounces", "mass")
        c = parse_quantity("453.6 Grams", "mass")
        for x, y in ((a, b), (b, c)):
            self.assertLess(abs(x - y) / x, 0.01)

    def test_unite_absente_refusee(self):
        self.assertIsNone(parse_quantity("500", "mass"))

    def test_unite_absente_acceptee_si_supposee(self):
        self.assertEqual(parse_quantity("500", "mass", "g"), 500.0)

    def test_unite_inconnue_refusee(self):
        # le champ a ete detourne : ne pas lire '16' en ignorant 'Teeth'
        self.assertIsNone(parse_quantity("16 Teeth", "mass"))

    def test_valeur_non_scalaire_refusee(self):
        self.assertIsNone(parse_quantity("1 x 1 x 1 inches", "length"))

    def test_zero_refuse(self):
        self.assertIsNone(parse_quantity("0 Pounds", "mass"))


class TestConversionVolumeEtLongueur(unittest.TestCase):

    def test_quarts_vers_ml(self):
        self.assertAlmostEqual(parse_quantity("2 Quarts", "volume"), 1892.7, 1)

    def test_gallons_vers_ml(self):
        self.assertAlmostEqual(parse_quantity("5 Gallons", "volume"), 18927.06, 1)

    def test_once_liquide_distincte_de_l_once_de_masse(self):
        # meme ecriture, deux grandeurs : c'est la relation qui tranche
        self.assertAlmostEqual(parse_quantity("12 Ounces", "volume"), 354.9, 1)
        self.assertAlmostEqual(parse_quantity("12 Ounces", "mass"), 340.2, 1)

    def test_livres_refusees_en_capacite(self):
        self.assertIsNone(parse_quantity("1.5 Pounds", "volume"))

    def test_pouces_vers_mm(self):
        self.assertAlmostEqual(parse_quantity("1.25 Inches", "length"), 31.75, 2)

    def test_mois_refuses_en_longueur(self):
        self.assertIsNone(parse_quantity("30 months", "length"))


class TestClasses(unittest.TestCase):

    def test_classe_de_poids(self):
        self.assertEqual(bin_value(680, REGLES["weight_bins"]), "W08-Medium")

    def test_classe_de_charge(self):
        self.assertEqual(bin_value(136078, REGLES["load_bins"]), "LC09-Heavy Plus")

    def test_classe_de_capacite(self):
        self.assertEqual(bin_value(750, REGLES["capacity_bins"]), "CAP04-Medium Small")

    def test_classe_extreme_sans_borne_haute(self):
        self.assertEqual(bin_value(999999, REGLES["weight_bins"]), "W15-Extreme")

    def test_toute_valeur_positive_tombe_dans_une_classe(self):
        for table in ("weight_bins", "volume_bins", "load_bins",
                      "blade_bins", "capacity_bins"):
            for n in (0, 0.5, 7, 42, 1234, 98765, 10 ** 7):
                self.assertIsNotNone(bin_value(n, REGLES[table]),
                                     "%s ne classe pas %s" % (table, n))

    def test_bornes_contigues(self):
        # la borne haute d'une classe est la borne basse de la suivante :
        # aucune valeur ne doit tomber dans un trou
        for table in ("weight_bins", "volume_bins", "load_bins",
                      "blade_bins", "capacity_bins"):
            bins = REGLES[table]
            for prec, suiv in zip(bins, bins[1:]):
                self.assertEqual(prec[2], suiv[1],
                                 "%s : trou entre %s et %s" % (table, prec[0], suiv[0]))


class TestAges(unittest.TestCase):

    def test_intervalle_en_mois(self):
        self.assertEqual(parse_age_min_months("0-6 months"), 0.0)

    def test_intervalle_mixte(self):
        self.assertEqual(parse_age_min_months("6 Months - 3 Years"), 6.0)

    def test_borne_ouverte(self):
        self.assertEqual(parse_age_min_months("12 months and up"), 12.0)

    def test_nombre_seul_en_annees_par_defaut(self):
        self.assertEqual(parse_age_min_months("3+"), 36.0)

    def test_nombre_seul_en_mois_si_demande(self):
        self.assertEqual(parse_age_min_months("3+", "months"), 3.0)

    def test_mot_seul(self):
        self.assertEqual(parse_age_min_months("Newborn"), 0.0)
        self.assertEqual(parse_age_min_months("Babies"), 1.0)
        self.assertEqual(parse_age_min_months("Toddler"), 12.0)

    def test_valeur_sans_age_refusee(self):
        self.assertIsNone(parse_age_min_months("Unisex"))
        self.assertIsNone(parse_age_min_months(""))

    def test_tranches_de_developpement(self):
        attendu = [(0, "Newborn"), (0.5, "Newborn"), (3, "Infant"),
                   (12, "Toddler"), (36, "Preschool"), (72, "School Age"),
                   (144, "Preteen"), (180, "Teen"), (240, "Adult")]
        for mois, label in attendu:
            self.assertEqual(bin_value(mois, REGLES["age_bins"]), label,
                             "%s mois" % mois)

    def test_chaine_complete_age_puis_tranche(self):
        mois = parse_age_min_months("18 Months & Up")
        self.assertEqual(bin_value(mois, REGLES["age_bins"]), "Toddler")


    def test_stade_nomme_retombe_dans_sa_tranche(self):
        for mot, tranche in (("Newborn", "Newborn"), ("Babies", "Infant"),
                             ("Toddler", "Toddler"), ("Preschool", "Preschool"),
                             ("Kid", "School Age"), ("Teen", "Teen"),
                             ("Adult", "Adult")):
            mois = parse_age_min_months(mot)
            self.assertEqual(bin_value(mois, REGLES["age_bins"]), tranche, mot)

    def test_plusieurs_stades_le_plus_jeune_l_emporte(self):
        self.assertEqual(parse_age_min_months("Teen and Adults"), 168.0)

    def test_nombre_nu_trop_grand_lu_en_mois(self):
        # champ 'Manufacturer Minimum Age (MONTHS)' : '96.00' et '168.0'
        self.assertEqual(parse_age_min_months("96.00"), 96.0)
        self.assertEqual(parse_age_min_months("168.0"), 168.0)

    def test_dimension_amazon_avec_poids_accole(self):
        # 'Product Dimensions' agrege dimension et poids : 65,7 % des produits
        from build_trimodal_kg import parse_dimensions
        self.assertEqual(
            parse_dimensions("16 x 1 x 1 inches; 1.76 Ounces", "cm", None, 3, 2),
            "40.64 x 2.54 x 2.54 cm")

if __name__ == "__main__":
    unittest.main(verbosity=1)
    print("Tests des mesures, booleens et ages passes.")
