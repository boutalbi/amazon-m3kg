#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Effet de la version 2 de la configuration (lexiques, classes de mesure,
audience, subsomption) sur chaque categorie : v1 -> v2, avant filtre tri-modal.

Reponse au point 16 du rapport : l'effet des lexiques de titre n'etait chiffre
que sur Fashion et Digital Music, l'audience nulle part.

Sources -- toutes deux AVANT le filtre tri-modal, pour compare_category a perimetre
egal :
  v1 : reports_v1/<CAT>.report.json (rapport archive avant la reconstruction)
  v2 : logs_v2/<CAT>.build.log, tableau final 'RELATION TRIPLETS ...' -- le
       .report.json de v2 est reecrit par finalize_outputs.py avec les
       comptes apres filtre, le journal de construction garde les bruts.

Ecrit :
  paper/tables/v2_effect.tex   une ligne par categorie : produits, triplets/
                              produit v1 et v2, triplets gagnes par les
                              relations nouvelles (lexiques, classes de mesure,
                              audience), perdus par subsomption
  paper/tables/numbers.tex   \effetAudienceProduits, \effetAudienceCats,
                              \effetLexiquesTriplets, \effetMesuresTriplets

    python paper/v2_effect.py
"""
import io
import json
import os
import re
import sys
from collections import OrderedDict

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V1 = os.path.join(RACINE, "reports_v1")
LOGS = os.path.join(RACINE, "logs_v2")
OUT = os.path.join(RACINE, "out_final")
TEX = os.path.join(RACINE, "paper", "tables", "v2_effect.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")

# Familles de relations introduites ou refaites en v2.
LEXIQUES = {"hasProductType", "hasProductSubtype", "hasColor", "hasMaterial", "hasSize",
            "hasGenre", "hasMediaFormat", "hasReleaseType", "hasEra", "hasArtistFromTitle"}
MESURES = {"hasWeightCategory", "hasVolumeCategory", "hasCapacityCategory", "hasLoadCategory",
           "hasBladeLengthCategory", "hasBatteryRequirement", "hasBatteryInclusion",
           "hasAvailabilityStatus", "hasAgeRange"}
AUDIENCE = {"hasTargetAudience", "hasDepartment"}
SUBSUMEES = {"hasContributor"}
SIGNAL = {"hasPopularity", "hasRatingLevel"}

_LIGNE = re.compile(r"^\s+(has\w+)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+([\d.]+)%")
_RESUME = re.compile(r"produits lus ([\d,]+) \| retenus ([\d,]+) \| triplets ([\d,]+)")


def entier(s):
    return int(s.replace(",", ""))


def lire_v2(cat):
    p = os.path.join(LOGS, cat + ".build.log")
    if not os.path.exists(p):
        return None
    rels, produits, triples = OrderedDict(), None, None
    for l in io.open(p, encoding="utf-8", errors="replace"):
        m = _RESUME.search(l)
        if m:
            produits, triples = entier(m.group(2)), entier(m.group(3))
        m = _LIGNE.match(l)
        if m:
            rels[m.group(1)] = entier(m.group(2))
    if produits is None:
        return None
    return {"products_kept": produits, "triples": triples, "relations": rels}


def lire_v1(cat):
    p = os.path.join(V1, cat + ".report.json")
    if not os.path.exists(p):
        return None
    r = json.load(io.open(p, encoding="utf-8"))
    rels = {k: v.get("triples", 0) for k, v in r.get("relations", {}).items() if isinstance(v, dict)}
    return {"products_kept": r["products_kept"], "triples": r["triples"], "relations": rels}


def lire_subsume(cat):
    p = os.path.join(OUT, "reports", cat + ".report.json")
    if not os.path.exists(p):
        return 0
    ops = json.load(io.open(p, encoding="utf-8")).get("op_stats", {})
    return sum(v for k, v in ops.items() if k.endswith(":subsume"))


def main():
    cats = sorted(f[:-len(".build.log")] for f in os.listdir(LOGS) if f.endswith(".build.log"))
    lignes = []
    tot = {"lex": 0, "mes": 0, "aud_prod": 0, "aud_cats": 0, "sub": 0}
    for c in cats:
        v1, v2 = lire_v1(c), lire_v2(c)
        if v2 is None:
            continue
        r1 = v1["relations"] if v1 else {}
        r2 = v2["relations"]
        # on compare hors signaux d'evaluation, qui ne sont plus dans le graphe
        t1 = (v1["triples"] - sum(r1.get(s, 0) for s in SIGNAL)) if v1 else None
        t2 = v2["triples"] - sum(r2.get(s, 0) for s in SIGNAL)
        lex = sum(r2.get(r, 0) - r1.get(r, 0) for r in LEXIQUES)
        mes = sum(r2.get(r, 0) - r1.get(r, 0) for r in MESURES)
        aud = sum(r2.get(r, 0) for r in AUDIENCE)
        # la subsomption etait deja active en v1 : on lit le compte de
        # l'operateur dans le rapport, pas une difference v1/v2
        sub = lire_subsume(c)
        tot["lex"] += max(0, lex)
        tot["mes"] += max(0, mes)
        tot["aud_prod"] += aud
        tot["aud_cats"] += 1 if aud else 0
        tot["sub"] += max(0, sub)
        lignes.append((c, v2["products_kept"],
                       (t1 / v1["products_kept"]) if v1 else None, t2 / v2["products_kept"],
                       lex, mes, aud, aud / v2["products_kept"], sub))

    t = []
    a = t.append
    a(r"% GENERE PAR paper/v2_effect.py -- NE PAS EDITER A LA MAIN")
    a(r"\begin{table}[t]")
    a(r"\centering")
    a(r"\caption{Effect of the title lexicons, quantity classes, corpus-wide "
      r"audience lexicon and subsumption on every category, before the tri-modal "
      r"filter (evaluation signals excluded from both versions). T/P: triples per "
      r"product before and after; $\Delta$~columns: triples gained by the lexicon "
      r"relations and by the quantity classes, target-audience triples, "
      r"triples removed by subsumption.}")
    a(r"\label{tab:effet}")
    a(r"\setlength{\tabcolsep}{3pt}")
    a(r"\scriptsize")
    a(r"\begin{tabular}{lrrrrrrr}")
    a(r"\toprule")
    a(r"Category & Products & T/P v1 & T/P v2 & $\Delta$ lexicons & $\Delta$ quantities & Audience & Subsumed \\")
    a(r"\midrule")
    for c, n, tp1, tp2, lex, mes, aud, part, sub in lignes:
        nom = c.replace("_and_", " \\& ").replace("_", " ")
        f = lambda x: "{:,}".format(x).replace(",", r"\,")
        a(r"%s & %s & %s & %.2f & %s & %s & %s (%.0f\,\%%) & %s \\" % (
            nom, f(n), ("%.2f" % tp1) if tp1 is not None else "---", tp2,
            f(lex) if lex else "---", f(mes) if mes else "---",
            f(aud) if aud else "---", 100 * part, f(sub) if sub else "---"))
    a(r"\bottomrule")
    a(r"\end{tabular}")
    a(r"\end{table}")
    io.open(TEX, "w", encoding="utf-8").write("\n".join(t) + "\n")

    if os.path.exists(CHIFFRES):
        s = io.open(CHIFFRES, encoding="utf-8").read()
        s = "\n".join(l for l in s.splitlines() if "effet" not in l)
        s += ("\n\\newcommand{\\effetAudienceProduits}{%s}\n\\newcommand{\\effetAudienceCats}{%d}\n"
              "\\newcommand{\\effetLexiquesTriplets}{%s}\n\\newcommand{\\effetMesuresTriplets}{%s}\n"
              "\\newcommand{\\effetSubsomptionTriplets}{%s}\n"
              % tuple("{:,}".format(x).replace(",", r"\,") if isinstance(x, int) and i != 1 else x
                      for i, x in enumerate((tot["aud_prod"], tot["aud_cats"], tot["lex"], tot["mes"], tot["sub"]))))
        io.open(CHIFFRES, "w", encoding="utf-8").write(s)
    print("%-30s %9s %7s %7s %10s %10s %10s %10s" % ("categorie", "produits", "T/P v1", "T/P v2", "lexiques", "mesures", "audience", "subsomp."))
    for c, n, tp1, tp2, lex, mes, aud, part, sub in lignes:
        print("%-30s %9s %7s %7.2f %10s %10s %10s %10s" % (
            c[:30], format(n, ","), ("%.2f" % tp1) if tp1 is not None else "-", tp2,
            format(lex, ","), format(mes, ","), format(aud, ","), format(sub, ",")))
    print("total : lexiques +%s, mesures +%s, audience %s produits sur %d cat., subsomption -%s"
          % (format(tot["lex"], ","), format(tot["mes"], ","), format(tot["aud_prod"], ","), tot["aud_cats"], format(tot["sub"], ",")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
