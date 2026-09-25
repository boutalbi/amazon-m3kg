#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests de l'operation fold_plural.

Le point delicat n'est pas de fusionner Thriller/Thrillers : c'est de NE PAS
fusionner ce qui se ressemble sans etre la meme chose. La moitie des cas
ci-dessous verifie donc des non-fusions.
"""
import os
import sys
import unittest
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_trimodal_kg import build_plural_index, singular_forms  # noqa: E402


class TestFormesSingulieres(unittest.TestCase):

    def test_flexion_reguliere_s(self):
        self.assertIn("thriller", singular_forms("Thrillers"))

    def test_flexion_es(self):
        self.assertIn("mysterie", singular_forms("Mysteries"))
        self.assertIn("mystery", singular_forms("Mysteries"))

    def test_flexion_ies(self):
        self.assertIn("biography", singular_forms("Biographies"))

    def test_double_s_ignore(self):
        # 'Dress' n'est pas le pluriel de 'Dres', 'Press' pas celui de 'Pres'
        self.assertEqual(singular_forms("Dress"), [])
        self.assertEqual(singular_forms("Press"), [])

    def test_valeur_trop_courte(self):
        self.assertEqual(singular_forms("Gas"), [])


class TestIndexPluriel(unittest.TestCase):

    def test_fusion_vers_la_forme_majoritaire(self):
        # cas reel Books : Thriller 217k, Thrillers 136k
        idx = build_plural_index(Counter({"Thriller": 217030, "Thrillers": 135737}))
        self.assertEqual(idx.get("Thrillers"), "Thriller")
        self.assertNotIn("Thriller", idx)

    def test_le_pluriel_gagne_s_il_est_majoritaire(self):
        # cas reel Books : Arts 260k, Art 591
        idx = build_plural_index(Counter({"Arts": 259974, "Art": 591}))
        self.assertEqual(idx.get("Art"), "Arts")

    def test_pas_de_fusion_si_le_singulier_est_absent(self):
        # on ne singularise jamais une valeur isolee
        idx = build_plural_index(Counter({"Textbooks": 5000}))
        self.assertEqual(idx, {})

    def test_paire_semantiquement_distincte_protegee(self):
        # lunettes vs materiau, vetement vs adjectif
        idx = build_plural_index(Counter({"Glasses": 900, "Glass": 400,
                                          "Shorts": 800, "Short": 300}))
        self.assertEqual(idx, {})

    def test_exception_supplementaire_par_configuration(self):
        idx = build_plural_index(Counter({"Springs": 90, "Spring": 40}),
                                 keep_distinct=["spring"])
        self.assertEqual(idx, {})

    def test_egalite_de_frequence_deterministe(self):
        a = build_plural_index(Counter({"Wars": 244, "War": 244}))
        b = build_plural_index(Counter({"War": 244, "Wars": 244}))
        self.assertEqual(a, b)
        self.assertEqual(a.get("Wars"), "War")   # a egalite, la forme courte

    def test_min_count_ecarte_les_hapax(self):
        idx = build_plural_index(Counter({"Rituals": 15, "Ritual": 1}), min_count=3)
        self.assertEqual(idx, {})

    def test_chaine_resolue(self):
        # si B -> A et C -> B, alors C doit pointer directement sur A
        idx = build_plural_index(Counter({"Party": 100, "Parties": 50,
                                          "Partie": 10, "Parties ": 1}))
        for perdant, gagnant in idx.items():
            self.assertNotIn(gagnant, idx, f"{perdant} -> {gagnant} non resolu")

    def test_casse_ignoree_pour_l_appariement(self):
        idx = build_plural_index(Counter({"thrillers": 10, "Thriller": 100}))
        self.assertEqual(idx.get("thrillers"), "Thriller")


if __name__ == "__main__":
    unittest.main(verbosity=2)
