#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""What actually bridges two categories: the same entity, under which relations.

The overlap analysis counts an entity as shared when it carries the same
relation on both sides. That view misses the interesting bridge: a novelist is
hasAuthor in Books and hasActor or hasDirector in Movies & TV, so the entity
joins the two domains under two different names. Counting only same-relation
matches makes such a pair look disconnected.

hasMainCategory is the opposite case. It labels the domain -- its values are
per-category, so it never bridges anything -- while being the single most
connected entity inside a category.

    python analyze_bridges.py --archives /path/to/zips
    -> bridges.json, one entry per pair: shared entities, the share reached
       under the same relation, and the relation pairs that carry the rest

    python analyze_bridges.py --from-json bridges.json   # print it again
"""
import argparse
import io
import json
import os
import sys
import time
from collections import Counter, defaultdict

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)
from archive_reader import set_output_dir, open_file  # noqa: E402

PAIRS = [("Home_and_Kitchen", "Tools_and_Home_Improvement"),
         ("Electronics", "Cell_Phones_and_Accessories"),
         ("Books", "Movies_and_TV")]


def entity_relations(cat):
    """entity -> set of relations it carries in this category."""
    fh = open_file(cat, ".kg")
    if fh is None:
        sys.exit("%s: .kg not found" % cat)
    out = defaultdict(set)
    for line in fh:
        if line.startswith("# taxonomie"):
            break
        if line.startswith("#"):
            continue
        p = line.rstrip("\n").split("\t")
        if len(p) == 3:
            out[p[2]].add(p[1])
    return out


def analyse(a, b, cache):
    for cat in (a, b):
        if cat not in cache:
            t0 = time.time()
            print("  %s: reading" % cat, flush=True)
            cache[cat] = entity_relations(cat)
            print("    %s entities, %.0f s" % (format(len(cache[cat]), ","), time.time() - t0),
                  flush=True)
    ea, eb = cache[a], cache[b]
    shared = set(ea) & set(eb)
    same_relation, crossing = 0, Counter()
    for e in shared:
        ra, rb = ea[e], eb[e]
        if ra & rb:
            same_relation += 1
        else:
            for x in sorted(ra):
                for y in sorted(rb):
                    crossing[(x, y)] += 1
    return {"source": a, "target": b,
            "entities_a": len(ea), "entities_b": len(eb), "shared": len(shared),
            "shared_same_relation": same_relation,
            "shared_crossing_relations": len(shared) - same_relation,
            "top_crossings": [{"in_%s" % a: x, "in_%s" % b: y, "entities": n}
                              for (x, y), n in crossing.most_common(12)]}


def show(rows):
    for r in rows:
        a, b = r["source"], r["target"]
        print("\n=== %s <-> %s ===" % (a, b))
        print("  %s entities in common out of %s and %s"
              % (format(r["shared"], ","), format(r["entities_a"], ","),
                 format(r["entities_b"], ",")))
        total = max(1, r["shared"])
        print("  under the same relation: %s (%.1f %%)"
              % (format(r["shared_same_relation"], ","),
                 100.0 * r["shared_same_relation"] / total))
        print("  only under different relations: %s (%.1f %%)"
              % (format(r["shared_crossing_relations"], ","),
                 100.0 * r["shared_crossing_relations"] / total))
        if r["top_crossings"]:
            print("  the crossings that carry the most entities:")
            for c in r["top_crossings"][:8]:
                print("    %-24s -> %-24s %8s"
                      % (c["in_%s" % a], c["in_%s" % b], format(c["entities"], ",")))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--archives", help="folder holding the <CAT>.zip files")
    ap.add_argument("--out", default=os.path.join(RACINE, "out_final", "bridges.json"))
    ap.add_argument("--from-json", dest="from_json",
                    help="print an earlier result instead of recomputing it")
    args = ap.parse_args()

    if args.from_json:
        show(json.load(io.open(args.from_json, encoding="utf-8"))["pairs"])
        return 0
    if not args.archives:
        sys.exit("--archives is required unless --from-json is given")

    set_output_dir(args.archives, archive=args.archives)
    cache, rows = {}, []
    for a, b in PAIRS:
        print("%s <-> %s" % (a, b), flush=True)
        rows.append(analyse(a, b, cache))
        # Two pairs at a time at most: the entity tables of six categories do
        # not need to sit in memory together.
        for cat in list(cache):
            if cat not in [c for pair in PAIRS[len(rows):] for c in pair]:
                del cache[cat]
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with io.open(args.out, "w", encoding="utf-8") as fh:
        json.dump({"pairs": rows}, fh, ensure_ascii=False, indent=1)
    show(rows)
    print("\nwritten: %s" % args.out)
    write_macros(rows)
    return 0


def write_macros(rows):
    """The Books/Movies pair feeds the text, being the one that crosses roles."""
    chiffres = os.path.join(RACINE, "paper", "tables", "numbers.tex")
    if not os.path.exists(chiffres):
        return
    pair = next((r for r in rows if r["source"] == "Books"), None)
    if pair is None:
        return
    total = max(1, pair["shared"])
    top = pair["top_crossings"][0] if pair["top_crossings"] else None
    macros = [("pontsLivresFilms", "{:,}".format(pair["shared"]).replace(",", "\\,")),
              ("partPontsCroises", "%.1f" % (100.0 * pair["shared_crossing_relations"] / total)),
              ("pontsMemeRelation", "%d" % pair["shared_same_relation"])]
    if top:
        macros.append(("pontAuteurActeur",
                       "{:,}".format(top["entities"]).replace(",", "\\,")))
    mine = set(n for n, _ in macros)
    lines = [l for l in io.open(chiffres, encoding="utf-8").read().split("\n")
             if l.strip() and not (l.startswith(r"\newcommand")
                                   and l.split("{")[1].split("}")[0] in mine)]
    for name, value in macros:
        lines.append(r"\newcommand{\%s}{%s}" % (name, value))
    io.open(chiffres, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("%d macros written to %s" % (len(macros), chiffres))


if __name__ == "__main__":
    sys.exit(main())
