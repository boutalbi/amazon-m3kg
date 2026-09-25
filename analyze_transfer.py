#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""What the pipeline produces on a category nobody configured for it.

Seven of the thirty-three categories declare no relation of their own: four run
on the generic profile alone, three on the block of a sibling category. They
were not set up as an experiment, but they answer the question an experiment
would ask -- what does the method reach without being told anything about the
category -- on released data, without rebuilding anything.

Quality and coverage are reported apart, because they do not behave the same
way: the audit score holds, the number of relations does not.

    python analyze_transfer.py
    -> paper/tables/numbers.tex receives the macros
       out_final/transfer.json keeps the detail
"""
import argparse
import io
import json
import os
import re
import sys

import yaml

RACINE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(RACINE, "configs", "categories.yaml")
STATS = os.path.join(RACINE, "paper", "tables", "stats.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")


def key(label):
    return re.sub(r"[^a-z0-9]", "", label.lower().replace("&", " and "))


def number(cell):
    """'---' means the audit could not score the category, which is not zero."""
    cleaned = re.sub(r"[^0-9.]", "", cell)
    return float(cleaned) if cleaned else None


def read_config():
    cfg = yaml.safe_load(io.open(CONFIG, encoding="utf-8"))
    own, inherit = {}, {}
    for name, block in cfg["categories"].items():
        if name.startswith("_"):
            continue
        block = block or {}
        own[name] = len(block.get("relations", {}) or {})
        inherit[name] = block.get("inherit")
    generic = (cfg["categories"].get("_generic") or {}).get("relations", {}) or {}
    return own, inherit, len(generic)


def read_stats(own, inherit):
    lookup = dict((key(n.replace("_", " ")), n) for n in own)
    rows = []
    for line in io.open(STATS, encoding="utf-8"):
        if "&" not in line or line.lstrip().startswith("%"):
            continue
        body = line.split(r"\\")[0]
        # An escaped ampersand belongs to the category name, not to the column
        # separator, so it is put aside before the split.
        cells = [c.strip().replace("\x00", "&") for c in body.replace(r"\&", "\x00").split("&")]
        if len(cells) != 7:
            continue
        name = lookup.get(key(cells[0].replace(r"\,", "").replace(r"\textbf", "").strip("{} ")))
        if name is None:
            continue
        rows.append({"category": name, "own": own[name], "inherit": inherit[name],
                     "products": number(cells[1]), "relations": number(cells[3]),
                     "tpp": number(cells[4]), "q": number(cells[6])})
    return rows


def median(values):
    values = sorted(v for v in values if v is not None)
    return values[len(values) // 2] if values else None


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=os.path.join(RACINE, "out_final", "transfer.json"))
    args = ap.parse_args()

    own, inherit, generic_relations = read_config()
    rows = read_stats(own, inherit)
    if len(rows) != len(own):
        sys.exit("matched %d categories of %d: the table and the configuration disagree"
                 % (len(rows), len(own)))

    configured = [r for r in rows if r["own"] > 0]
    inherited = [r for r in rows if r["own"] == 0]
    pure_generic = [r for r in inherited if str(r["inherit"]) == "_generic"]
    sibling = [r for r in inherited if r["inherit"] and not str(r["inherit"]).startswith("_")]
    richest_sibling = max(sibling, key=lambda r: r["products"]) if sibling else None

    summary = {
        "configured": len(configured), "inherited": len(inherited),
        "pure_generic": len(pure_generic), "sibling": len(sibling),
        "generic_relations": generic_relations,
        "q_median_configured": median([r["q"] for r in configured]),
        "q_median_inherited": median([r["q"] for r in inherited]),
        "relations_median_configured": median([r["relations"] for r in configured]),
        "relations_median_inherited": median([r["relations"] for r in inherited]),
        "tpp_median_configured": median([r["tpp"] for r in configured]),
        "tpp_median_inherited": median([r["tpp"] for r in inherited]),
        "unscored_inherited": sum(1 for r in inherited if r["q"] is None),
        "richest_sibling": richest_sibling,
        "detail": sorted(inherited, key=lambda r: -(r["products"] or 0)),
    }
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with io.open(args.out, "w", encoding="utf-8") as fh:
        json.dump(summary, fh, ensure_ascii=False, indent=1)

    macros = [
        ("nbCatConfigurees", "%d" % len(configured)),
        ("nbCatHeritees", "%d" % len(inherited)),
        ("nbCatGenerique", "%d" % len(pure_generic)),
        ("nbRelGenerique", "%d" % generic_relations),
        ("qMedianConfig", "%.0f" % summary["q_median_configured"]),
        ("qMedianHeritee", "%.0f" % summary["q_median_inherited"]),
        ("relMedianConfig", "%.0f" % summary["relations_median_configured"]),
        ("relMedianHeritee", "%.0f" % summary["relations_median_inherited"]),
        ("tppMedianConfig", "%.2f" % summary["tpp_median_configured"]),
        ("tppMedianHeritee", "%.2f" % summary["tpp_median_inherited"]),
    ]
    if richest_sibling:
        macros += [
            ("catSoeur", richest_sibling["category"].replace("_", " ")),
            ("catSoeurSource", str(richest_sibling["inherit"]).replace("_", " ")),
            ("catSoeurRel", "%.0f" % richest_sibling["relations"]),
            ("catSoeurTpp", "%.2f" % richest_sibling["tpp"]),
            ("catSoeurQ", "%.0f" % richest_sibling["q"]),
        ]

    lines = []
    if os.path.exists(CHIFFRES):
        mine = set(name for name, _ in macros)
        for line in io.open(CHIFFRES, encoding="utf-8").read().split("\n"):
            if line.startswith(r"\newcommand") and line.split("{")[1].split("}")[0] in mine:
                continue
            if line.strip():
                lines.append(line)
    for name, value in macros:
        lines.append(r"\newcommand{\%s}{%s}" % (name, value))
    io.open(CHIFFRES, "w", encoding="utf-8").write("\n".join(lines) + "\n")

    print("configured by hand      : %2d categories, Q median %.0f, %.0f relations, T/P %.2f"
          % (len(configured), summary["q_median_configured"],
             summary["relations_median_configured"], summary["tpp_median_configured"]))
    print("no configuration of own : %2d categories, Q median %.0f, %.0f relations, T/P %.2f"
          % (len(inherited), summary["q_median_inherited"],
             summary["relations_median_inherited"], summary["tpp_median_inherited"]))
    print("  of which on the generic profile alone: %d (%d of them unscored by the audit)"
          % (len(pure_generic), sum(1 for r in pure_generic if r["q"] is None)))
    if richest_sibling:
        print("  largest inheriting a sibling: %s from %s, %.0f relations, T/P %.2f, Q %.0f"
              % (richest_sibling["category"], richest_sibling["inherit"],
                 richest_sibling["relations"], richest_sibling["tpp"], richest_sibling["q"]))
    print("\n%d macros written to %s" % (len(macros), CHIFFRES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
