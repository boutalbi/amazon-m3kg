#!/usr/bin/env python3
"""Tests unitaires des briques de normalisation. Usage : python tests/test_normalisation.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from build_trimodal_kg import (  # noqa: E402
    match_key, tight_key, titlecase_person, PersonNormalizer, DEFAULT_MC_EXCEPTIONS,
    parse_pages, parse_runtime_minutes, bin_value, split_language_audio,
    build_person_clusters, build_valuemap, build_lastname_index, build_prefix_index,
    fix_mojibake, flatten_record,
)
from collections import Counter

fails = []


def check(label, got, exp):
    if got != exp:
        fails.append(f"  {label}\n     attendu : {exp!r}\n     obtenu  : {got!r}")


# --- cles de comparaison -----------------------------------------------------
check("match_key J.K.", match_key("J. K. Rowling"), "j k rowling")
check("tight_key variantes",
      len({tight_key(x) for x in ["J. K. Rowling", "JK Rowling", "J.K.Rowling", "jkrowling"]}), 1)

# --- capitalisation des noms -------------------------------------------------
tc = lambda s: titlecase_person(s, DEFAULT_MC_EXCEPTIONS)
check("Mc", tc("ian mckellen"), "Ian McKellen")
check("Mac exception", tc("william h. macy"), "William H. Macy")
check("O'", tc("jerry o'connell"), "Jerry O'Connell")
check("prenom simple non transforme", tc("Ian McKellen"), "Ian McKellen")
check("initiales", tc("j.k. rowling"), "J.K. Rowling")
check("tiret", tc("helena bonham-carter"), "Helena Bonham-Carter")
check("particule", tc("ludwig van beethoven"), "Ludwig van Beethoven")

# --- filtrage des valeurs invalides -----------------------------------------
pn = PersonNormalizer.from_rules({
    "person_invalid_values": ["Various", "Unknown"],
    "person_invalid_patterns": ["productions", "entertainment", "see more"],
    "person_mappings": {"Renee Zellweger": "Renée Zellweger"},
})
check("Various rejete", pn("Various"), None)
check("societe rejetee", pn("Sony Pictures Entertainment"), None)
check("fragment rejete", pn("Jr."), None)
check("mapping accentue", pn("renee zellweger"), "Renée Zellweger")

# --- clusters de mappings cycliques -----------------------------------------
clusters = build_person_clusters({
    "Chloe Sevigny": "Chlo Sevigny",
    "Chloë Sevigny": "Chloe Sevigny",          # cycle indirect
    "JK Rowling": "J.K. Rowling",
    "J. K. Rowling": "J.K. Rowling",
    "Joanne K. Rowling": "J.K. Rowling",
})
check("cycle : forme accentuee gagne", clusters.get("Chloe Sevigny"), "Chloë Sevigny")
check("cible designee gagne", clusters.get("Joanne K. Rowling"), "J.K. Rowling")
check("la cible n'est pas remappee", "J.K. Rowling" in clusters, False)

# --- pages et durees ---------------------------------------------------------
check("pages 'x pages'", parse_pages("336 pages"), 336)
check("pages avec virgule", parse_pages("1,024 pages"), 1024)
PAGE_BINS = [["0-50", 1, 50], ["50-100", 51, 100], ["100-150", 101, 150],
             ["150-200", 151, 200], ["200+", 201, None]]
check("bin 336", bin_value(336, PAGE_BINS), "200+")
check("bin 50", bin_value(50, PAGE_BINS), "0-50")
check("bin 101", bin_value(101, PAGE_BINS), "100-150")

check("runtime texte", parse_runtime_minutes("1 hour and 32 minutes"), 92)
check("runtime hm", parse_runtime_minutes("2h 15m"), 135)
check("runtime horloge", parse_runtime_minutes("1:45"), 105)
check("runtime ISO", parse_runtime_minutes("PT2H10M"), 130)
check("runtime nu", parse_runtime_minutes("92 minutes"), 92)
RT = [["Short Film", 1, 40], ["Medium-Length", 41, 74],
      ["Feature Film", 75, 149], ["Epic Feature", 150, None]]
check("bin runtime 92", bin_value(92, RT), "Feature Film")
check("bin runtime 185", bin_value(185, RT), "Epic Feature")

# --- langue / audio ----------------------------------------------------------
check("langue+audio", split_language_audio("English (Dolby Digital 5.1)"),
      ("English", "Dolby Digital 5.1"))
check("langue seule", split_language_audio("French"), ("French", None))

# --- canonicalisation apprise ------------------------------------------------
vm = build_valuemap(Counter({"Red": 50, "red": 30, "RED": 5, "Blue": 10}))
check("canon Red", vm.get("red"), "Red")
check("canon RED", vm.get("RED"), "Red")
check("Blue inchange", "Blue" in vm, False)

idx = build_lastname_index(Counter({"J.K. Rowling": 40, "Stephen King": 30, "Tabitha King": 25}), 3)
check("patronyme non ambigu", idx.get("rowling"), "J.K. Rowling")
check("patronyme ambigu ignore", idx.get("king"), None)

pidx = build_prefix_index(Counter({"Bloomsbury": 60, "Bloomsbury Publishing PLC": 20,
                                   "Scholastic": 100, "Random House": 5}), min_count=5)
check("prefixe fusionne", pidx.get("Bloomsbury Publishing PLC"), "Bloomsbury")
check("valeur autonome inchangee", pidx.get("Scholastic"), None)

# --- encodage ----------------------------------------------------------------
check("mojibake repare", fix_mojibake("StellanÃ¥Skarsgard".replace("Ã¥", "Ã¥")), "StellanåSkarsgard")

# --- aplatissement -----------------------------------------------------------
flat = flatten_record({
    "title": "T", "details": {"Actors": "A, B", "Runtime": "92 minutes"},
    "categories": ["Movies & TV", "Action"], "author": {"name": "X", "about": []},
    "images": [{"large": "u"}],
})
check("details aplatis", flat.get("details/Actors"), ["A, B"])
check("categories listees", flat.get("categories"), ["Movies & TV", "Action"])
check("auteur aplati", flat.get("author/name"), ["X"])
check("images exclues", "images" in flat, False)

# -----------------------------------------------------------------------------
if fails:
    print(f"ECHECS ({len(fails)}) :")
    print("\n".join(fails))
    sys.exit(1)
print("Tous les tests de normalisation passent.")
