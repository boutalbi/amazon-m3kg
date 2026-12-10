#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Macros de l'audit des valeurs, depuis audit_valeurs/.

Pendant de audit_macros.py, qui porte le SCORE d'audit (les quatre axes notes
sur 100). Celui-ci porte les DRAPEAUX : le passage valeur par valeur sur les
archives publiees, ses quatorze detecteurs, et ce que l'arbitrage en a fait.

Deux sources, toutes deux dans le depot et non dans v1.2/, pour que l'article
se regenere depuis le depot seul :

  audit_valeurs/mesures.csv   une ligne par couple (categorie, relation), la
                              colonne `drapeaux` donnant « F6 separateurs 87 »
                              separe par des barres ;
  audit_valeurs/SYNTHESE.md   les drapeaux croises F13 et F14, qui ne vivent
                              pas dans mesures.csv parce qu'ils ne portent pas
                              sur un couple mais sur une paire de relations.

Les deux copies doivent etre en phase avec v1.2/audit : le verifier avant de
regenerer, sinon l'article decrit une passe d'audit qui n'est pas celle de la
version deposee.

    python flag_macros.py            # ecrit dans paper/tables/numbers.tex
    python flag_macros.py --montrer  # affiche sans ecrire
"""
import argparse
import csv
import io
import json
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(RACINE, "audit_valeurs")
MESURES = os.path.join(AUDIT, "mesures.csv")
SYNTHESE = os.path.join(AUDIT, "SYNTHESE.md")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")
TABLEAU = os.path.join(RACINE, "paper", "tables", "flags.tex")
RESTE = os.path.join(AUDIT, "reste_edition.json")

# Les libelles anglais des detecteurs. Traduction de `libelle` dans
# audit_valeurs.py : si un detecteur change de sens la-bas, il change ici.
LIBELLES = [
    ("F1", "open vocabulary: a reading condition, not a fault"),
    ("F6", "residual separators: a split the pipeline missed"),
    ("F3", "a majority of values seen only once"),
    ("F7", "numeric values in a qualitative relation"),
    ("F12", "far fewer values than the same relation elsewhere"),
    ("F2", "far more values than the same relation elsewhere"),
    ("F4", "one value per product: the relation connects nothing"),
    ("F5", "values too long to be attributes"),
    ("F8", "case or accent duplicates: a canonicalisation missed"),
    ("F9", "artefacts: URLs, HTML entities, emoji, control characters"),
    ("F11", "a value Amazon truncated (\\texttt{\\& 3 More})"),
]

# Les quatorze detecteurs, dans l'ordre ou le code de l'audit les pose. Ceux
# qui n'apparaissent plus dans mesures.csv ont ete corriges mecaniquement : le
# compte zero est le resultat, pas une absence de mesure.
DRAPEAUX = ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10",
            "F11", "F12", "F13", "F14"]

# Les drapeaux qui portent un compte de valeurs dans leur libelle, et le nom de
# la macro qui le recoit.
COMPTES = {"F6": "valeursSeparateurs", "F7": "valeursNumeriques"}

# Un nom de macro LaTeX ne peut pas contenir de chiffre : les drapeaux sont
# donc nommes par ce qu'ils attrapent, ce qui se lit mieux dans le texte.
COUPLES = {"F1": "couplesOuverts", "F2": "couplesExplosion",
           "F3": "couplesHapax", "F4": "couplesQuasiId",
           "F6": "couplesSeparateurs", "F7": "couplesNumeriques",
           "F12": "couplesEffondres"}

# Les deux paires que l'arbitrage a jugees legitimes : la taxonomie Amazon EST
# l'audience et le type de produit a son premier niveau. Nommees ici et non
# devinees, pour que la soustraction soit lisible.
LEGITIMES = [("Clothing_Shoes_and_Jewelry", "hasCategory", "hasTargetAudience"),
             ("Clothing_Shoes_and_Jewelry", "hasCategory", "hasProductType")]


def milliers(n):
    return u"\\num{%s}" % u"{:,}".format(int(n)).replace(u",", u"\\,")


def joli(nom):
    return nom.replace("_and_", " \\& ").replace("_", " ")


def nombre(s):
    return int(re.sub(r"[^\d]", "", s) or 0)


# --- mesures.csv -------------------------------------------------------------

def lire_mesures():
    """Compte les couples par drapeau, et les valeurs quand le libelle en
    porte un. Le fichier est en `;` avec une marque d'octets."""
    couples, valeurs, relations, lignes = {}, {}, {}, []
    total = marques = 0
    with io.open(MESURES, encoding="utf-8-sig", newline="") as fh:
        for ligne in csv.DictReader(fh, delimiter=";"):
            total += 1
            lignes.append({"rel": ligne["relation"],
                           "dis": int(ligne["distincts"]),
                           "tri": int(ligne["triplets"])})
            brut = (ligne.get("drapeaux") or "").strip()
            if not brut:
                continue
            marques += 1
            for item in brut.split("|"):
                item = item.strip()
                if not item:
                    continue
                code = item.split()[0]
                couples[code] = couples.get(code, 0) + 1
                relations.setdefault(code, set()).add(ligne["relation"])
                chiffres = re.findall(r"(\d+)\s*$", item)
                if chiffres:
                    valeurs[code] = valeurs.get(code, 0) + int(chiffres[0])
    return total, marques, couples, valeurs, relations, lignes


# --- SYNTHESE.md -------------------------------------------------------------

def bloc(texte, titre):
    morceaux = texte.split("## " + titre)
    if len(morceaux) < 2:
        sys.exit("section absente de SYNTHESE.md : %s" % titre)
    return morceaux[1].split("\n## ")[0]


def lignes_table(bl):
    """Les lignes de donnees d'un tableau markdown."""
    out = []
    for l in bl.split("\n"):
        if not l.startswith("| ") or set(l) <= set("|-: "):
            continue
        cols = [c.strip() for c in l.strip("|").split("|")]
        if cols and cols[0].startswith(u"cat"):
            continue
        out.append(cols)
    return out


def lire_synthese():
    texte = io.open(SYNTHESE, encoding="utf-8").read()
    d = {}

    f13 = bloc(texte, u"F13 — la même valeur sous deux relations, "
                      u"vocabulaire ouvert")
    m = re.search(r"\*\*([\d\s  ]+) paires\*\*.{0,80}?"
                  r"\*\*([\d\s  ]+) arêtes\*\*", f13, re.S)
    if not m:
        sys.exit("le total de F13 n'a pas ete retrouve dans SYNTHESE.md")
    d["paires"] = nombre(m.group(1))
    d["aretes"] = nombre(m.group(2))

    # Les deux paires jugees legitimes, retrouvees par leur nom et non par leur
    # rang : si l'audit est relance et que le classement bouge, la soustraction
    # doit suivre les paires, pas les deux premieres lignes.
    reste = d["aretes"]
    vues = []
    classement = []
    for cols in lignes_table(f13):
        cat = cols[0]
        rels = re.findall(r"`([A-Za-z]+)`", cols[1])
        if len(rels) != 2:
            continue
        aretes = nombre(cols[3])
        cle = (cat, rels[0], rels[1])
        if cle in LEGITIMES or (cat, rels[1], rels[0]) in LEGITIMES:
            reste -= aretes
            vues.append(cle)
        else:
            classement.append((aretes, cat, rels))
    if len(vues) != len(LEGITIMES):
        sys.exit("paires jugees legitimes introuvables dans SYNTHESE.md : "
                 "attendu %d, vu %d" % (len(LEGITIMES), len(vues)))
    d["paires_retenues"] = d["paires"] - len(vues)
    d["aretes_retenues"] = reste
    classement.sort(reverse=True)
    d["pire_aretes"], d["pire_cat"], d["pire_rels"] = classement[0]

    f14 = bloc(texte, u"F14 — valeur fréquente portée par plusieurs familles "
                      u"d'opérateurs")
    m = re.search(r"\*\*([\d\s  ]+) valeurs\.\*\*", f14)
    if not m:
        sys.exit("le total de F14 n'a pas ete retrouve dans SYNTHESE.md")
    d["jetons"] = nombre(m.group(1))
    for cle, titre in (("jetons_forts", u"F14a"), ("jetons_faibles", u"F14b")):
        m = re.search(re.escape(titre) + r"[^\n(]*\((\d+)\)", f14)
        if not m:
            sys.exit("le total de %s n'a pas ete retrouve" % titre)
        d[cle] = int(m.group(1))
    return d


def reste_edition():
    r"""Ce que D7 laisse en place, depuis audit_valeurs/reste_edition.json.

    Rend None quand le fichier n'est pas la, pour que flag_macros reste
    utilisable sans lui plutot que de mourir.

    Le piege que ces macros existent pour eviter : le premier chiffre avance
    (257 valeurs / 876 triplets) venait d'un motif portant `Editions` et
    `re.I`, donc melait l'artefact non traite aux pluriels que D7 exclut
    expres -- de vrais editeurs. `mesure_reste_edition.py` reprend le motif de
    `appliquer_f6.py` et separe les deux. Ne jamais recalculer ces nombres a
    la main depuis le JSON : ils sortent d'ici.
    """
    if not os.path.exists(RESTE):
        return None
    d = json.load(io.open(RESTE, encoding="utf-8"))
    t = d["_totaux"]
    vise = t["couple_traite_vise_triplets"]
    reste = t["couple_traite_reste_triplets"]
    cat, rel = "Books", "hasAuthor"          # le couple que D7 declare
    b = d[cat][rel]
    # La lacune de portee : le meme artefact, la meme relation, hors D7.
    hors = []
    for c in sorted(d):
        if c.startswith("_") or c == cat:
            continue
        x = d[c].get(rel) or {}
        if x.get("vise_triplets"):
            hors.append((c, x["vise_valeurs"], x["vise_triplets"]))
    return {
        "vise": vise, "reste": reste,
        "reste_valeurs": t["couple_traite_reste_valeurs"],
        "part": 100.0 * vise / (vise + reste) if vise + reste else 0.0,
        "pluriel_valeurs": b["pluriel_valeurs"],
        "pluriel_triplets": b["pluriel_triplets"],
        "hors": hors,
        "tete": b["reste_tete"],
    }


# --- ecriture ----------------------------------------------------------------

def fusionner(macros):
    """Reecrit numbers.tex en remplacant nos macros et en gardant les autres,
    comme le fait audit_macros.py."""
    noms = set("\\" + n for n, _ in macros)
    gardees = []
    if os.path.exists(CHIFFRES):
        for l in io.open(CHIFFRES, encoding="utf-8").read().split("\n"):
            if l.strip() and not (l.startswith(r"\newcommand")
                                  and l.split("{")[1].split("}")[0] in noms):
                gardees.append(l)
    for nom, val in macros:
        gardees.append(r"\newcommand{\%s}{%s}" % (nom, val))
    io.open(CHIFFRES, "w", encoding="utf-8").write("\n".join(gardees) + "\n")


def reemploi(lignes):
    """Le reemploi de vocabulaire — valeurs distinctes pour mille triplets —
    de deux relations choisies sans arbitraire : la plus grosse en triplets et
    la plus grosse en vocabulaire.

    C'est la lecture la plus parlante des deux comptes pris separement : une
    relation normalisee porte beaucoup de triplets sur peu de valeurs, une
    relation qui se comporte comme du texte libre fait l'inverse.

    Prendre les extremes du ratio lui-meme ne marche pas : le minimum est
    toujours un booleen (`hasTextToSpeech`, 1 valeur pour 1 081 275 triplets),
    ce qui est vrai et ne demontre rien. Les deux maxima, eux, designent des
    relations substantielles et ne dependent d'aucun seuil."""
    par = {}
    for l in lignes:
        d = par.setdefault(l["rel"], {"dis": 0, "tri": 0})
        d["dis"] += l["dis"]
        d["tri"] += l["tri"]
    def avec(rel):
        d = par[rel]
        return (1000.0 * d["dis"] / d["tri"], rel, d)
    return (avec(max(par, key=lambda r: par[r]["tri"])),
            avec(max(par, key=lambda r: par[r]["dis"])))


def ecrire_tableau(total, couples, s):
    r"""Le tableau des detecteurs. Les onze premiers portent sur un couple
    (categorie, relation), les trois derniers traversent les categories et ne
    se comptent donc pas dans la meme unite : la colonne le dit."""
    l = [r"% GENERE PAR paper/flag_macros.py -- NE PAS EDITER A LA MAIN",
         r"\begin{table}[t]",
         r"\caption{The \nbDrapeaux{} value-level detectors, run on the"
         r" published archives. \nbCouplesDrapeau{} of the \nbCouplesAudit{}"
         r" (category, relation) couples carry at least one flag. The four"
         r" detectors at zero are those the mechanical pass emptied.}",
         r"\label{tab:flags}",
         r"\centering\footnotesize",
         r"\begin{tabular}{@{}llr@{}}",
         r"\toprule",
         r"& what it catches & flagged \\",
         r"\midrule",
         r"\multicolumn{3}{@{}l}{\emph{per (category, relation) couple}}\\"]
    for code, texte in LIBELLES:
        n = couples.get(code, 0)
        l.append(r"%s & %s & %s \\" % (code, texte,
                                       milliers(n) if n else r"\textbf{0}"))
    l += [r"\midrule",
          r"\multicolumn{3}{@{}l}{\emph{across categories, counted in their"
          r" own unit}}\\",
          r"F10 & one value under two relations, closed vocabulary"
          r" & see F13 \\",
          r"F13 & one value under two relations, weighted by traffic"
          r" & \nbPairesPartagees{} pairs \\",
          r"F14 & a frequent value whose tokens belong to another"
          r" operator family & \nbValeursJetons{} values \\",
          r"\bottomrule",
          r"\end{tabular}",
          r"\end{table}", ""]
    io.open(TABLEAU, "w", encoding="utf-8").write("\n".join(l))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--montrer", action="store_true",
                    help="affiche les macros sans ecrire numbers.tex")
    args = ap.parse_args()

    for chemin in (MESURES, SYNTHESE):
        if not os.path.exists(chemin):
            sys.exit("manquant : %s" % chemin)

    total, marques, couples, valeurs, relations, lignes = lire_mesures()
    s = lire_synthese()
    (rf, relf, df), (rr, relr, dr) = reemploi(lignes)

    vides = [c for c in DRAPEAUX if not couples.get(c)
             and c not in ("F10", "F13", "F14")]

    macros = [
        ("nbCouplesAudit", milliers(total)),
        ("nbCouplesDrapeau", milliers(marques)),
        ("partCouplesDrapeau", "%.0f" % (100.0 * marques / total)),
        ("nbDrapeaux", str(len(DRAPEAUX))),
        ("nbDrapeauxVides", str(len(vides))),
    ]
    for code in ("F1", "F6", "F3", "F7", "F12", "F4", "F2"):
        macros.append((COUPLES[code], milliers(couples.get(code, 0))))
    for code, nom in sorted(COMPTES.items()):
        macros.append((nom, milliers(valeurs.get(code, 0))))
    macros.append(("relNumeriques", str(len(relations.get("F7", ())))))
    macros.append(("relSeparateurs", str(len(relations.get("F6", ())))))

    macros += [
        ("nbPairesPartagees", milliers(s["paires"])),
        ("aretesPartagees", milliers(s["aretes"])),
        ("nbPairesLegitimes", str(len(LEGITIMES))),
        ("nbPairesPartageesRetenues", milliers(s["paires_retenues"])),
        ("aretesPartageesRetenues", milliers(s["aretes_retenues"])),
        ("baissePartagees", "%.0f" % (100.0 * (s["aretes"] - s["aretes_retenues"])
                                      / s["aretes"])),
        ("catPairePartageeMax", joli(s["pire_cat"])),
        ("relPairePartageeMax", r"\texttt{%s}/\texttt{%s}"
         % tuple(s["pire_rels"])),
        ("aretesPairePartageeMax", milliers(s["pire_aretes"])),
        ("nbValeursJetons", milliers(s["jetons"])),
        ("nbValeursJetonsFortes", milliers(s["jetons_forts"])),
        ("nbValeursJetonsFaibles", milliers(s["jetons_faibles"])),
        # Le reemploi du vocabulaire, aux deux extremes.
        ("relReemploiFort", r"\texttt{%s}" % relf),
        ("tripletsReemploiFort", milliers(df["tri"])),
        ("valeursReemploiFort", milliers(df["dis"])),
        ("parMilleReemploiFort", "%.2f" % rf),
        ("relReemploiFaible", r"\texttt{%s}" % relr),
        ("tripletsReemploiFaible", milliers(dr["tri"])),
        ("valeursReemploiFaible", milliers(dr["dis"])),
        ("parMilleReemploiFaible", "%.0f" % rr),
        ("facteurReemploi", milliers(round(rr / rf))),
    ]

    # Ce que D7 laisse en place. Absent si la mesure n'a pas tourne : l'article
    # garde alors ses \providecommand a ?? plutot qu'un chiffre invente.
    re_ = reste_edition()
    if re_:
        macros += [
            ("editionRetireesTriplets", milliers(re_["vise"])),
            ("resteEditionValeurs", milliers(re_["reste_valeurs"])),
            ("resteEditionTriplets", milliers(re_["reste"])),
            ("partEditionRetirees", "%.1f" % re_["part"]),
            ("editionPlurielValeurs", milliers(re_["pluriel_valeurs"])),
            ("editionPlurielTriplets", milliers(re_["pluriel_triplets"])),
        ]
        if re_["hors"]:
            cat, _v, tri = max(re_["hors"], key=lambda x: x[2])
            macros += [
                ("editionHorsPorteeCat", joli(cat)),
                ("editionHorsPorteeTriplets", milliers(tri)),
            ]

    large = max(len(n) for n, _ in macros)
    for nom, val in macros:
        print("%-*s  %s" % (large, nom, val.encode("ascii", "replace")
                            .decode("ascii")))
    print("")
    print("drapeaux a zero (corriges mecaniquement) : %s"
          % (", ".join(vides) or "aucun"))
    if args.montrer:
        print("\n--montrer : numbers.tex n'a pas ete touche")
        return 0
    fusionner(macros)
    print("%d macros ecrites dans %s" % (len(macros), CHIFFRES))
    ecrire_tableau(total, couples, s)
    print("tableau ecrit dans %s" % TABLEAU)
    return 0


if __name__ == "__main__":
    sys.exit(main())
