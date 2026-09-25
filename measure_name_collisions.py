#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""How much of the Books <-> Movies bridge is one person, and how much is one name.

The bridge between the two categories is nominal: hasAuthor "John Smith" and
hasActor "John Smith" are the same graph entity without anything proving they
are the same person. Products were disambiguated with an identifier, people
were not.

Two things are measured on a sample of bridge entities. First, what can be
decided without a human: a name shaped like a placeholder ("Various", "Anonymous")
is not a person at all, and a title shared between the entity's books and its
films is strong evidence of a genuine adaptation, hence of one person. Second,
everything else is written out for a human to judge, in the format
annotation/score.py reads.

    python measure_name_collisions.py --archives /path/to/zips --sample 200
    -> out_final/name_collisions.json    the counts
       out_final/name_collisions.csv     the sample, verdict column empty
"""
import argparse
import csv
import io
import json
import os
import random
import re
import sys
import time
from collections import defaultdict

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)
from archive_reader import set_output_dir, open_file  # noqa: E402

SOURCE, TARGET = "Books", "Movies_and_TV"
AUTHOR = "hasAuthor"
# The roles a person holds on a film; hasContributor covers the rest.
PERSON_ROLES = ("hasActor", "hasDirector", "hasWriter", "hasProducer", "hasContributor")
MAX_ITEMS = 12
# Values that name no one. Kept short and literal: a longer guess would hide
# real collisions behind a rule nobody can check.
PLACEHOLDERS = {"various", "various artists", "various authors", "anonymous", "unknown",
                "n/a", "na", "none", "author", "staff", "editors", "et al", "collectif"}
# A bridge can be spurious without any homonym: the product shelved under Books
# is itself a video, so the person is the same but the link says nothing about
# an adaptation.
VIDEO_MARKERS = re.compile(
    r"\b(blu[- ]?ray|dvd|vhs|digital copy|digital hd|ultimate edition|widescreen|"
    r"season \d|complete series|\[pal\]|\[ntsc\]|box ?set|4k uhd)\b", re.IGNORECASE)
# Names that denote a body rather than a person.
ORGANISATION = re.compile(
    r"\b(institute|institut|press|publishing|publishers|inc|llc|ltd|gmbh|corporation|"
    r"company|studios?|productions?|entertainment|media|records|university|college|"
    r"society|association|foundation|museum|editions|verlag|books)\b", re.IGNORECASE)
STOPWORDS = {"the", "a", "an", "le", "la", "les", "un", "une"}
HEADER = ["id", "entity", "books", "films", "roles", "book_titles", "film_titles",
          "shared_title", "automatic", "question", "verdict", "note"]
QUESTION = ("Is this the SAME person in both categories? "
            "(1 yes / 0 no, two different people sharing a name / ? unsure)")


def normalise_title(t):
    t = re.sub(r"[\(\[].*?[\)\]]", " ", t.lower())
    t = t.split(":")[0]
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    words = [w for w in t.split() if w and w not in STOPWORDS]
    return " ".join(words)


def entity_items(cat, relations, limit=MAX_ITEMS):
    """entity -> {relation: [subjects]} for the relations asked for."""
    fh = open_file(cat, ".kg")
    if fh is None:
        sys.exit("%s: .kg not found" % cat)
    out = defaultdict(lambda: defaultdict(list))
    wanted = set(relations)
    for line in fh:
        if line.startswith("# taxonomie"):
            break
        if line.startswith("#"):
            continue
        p = line.rstrip("\n").split("\t")
        if len(p) == 3 and p[1] in wanted:
            bucket = out[p[2]][p[1]]
            if len(bucket) < limit:
                bucket.append(p[0])
    return out


def subject_to_pid(cat):
    fh = open_file(cat, ".link")
    out = {}
    if fh is None:
        return out
    for line in fh:
        if line.startswith("#"):
            continue
        p = line.rstrip("\n").split("\t")
        if len(p) >= 2:
            out[p[0]] = p[1]
    return out


def titles_for(cat, wanted):
    fh = open_file(cat, ".text")
    out = {}
    if fh is None:
        return out
    for line in fh:
        if line.startswith("#"):
            continue
        p = line.rstrip("\n").split("\t")
        if len(p) >= 2 and p[0] in wanted:
            out[p[0]] = p[1].partition(" . ")[0][:120]
            if len(out) == len(wanted):
                break
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--archives", required=True)
    ap.add_argument("--out", default=os.path.join(RACINE, "out_final"))
    ap.add_argument("--sample", type=int, default=200)
    ap.add_argument("--seed", type=int, default=13)
    args = ap.parse_args()

    set_output_dir(args.archives, archive=args.archives)
    t0 = time.time()
    print("%s: reading the person roles" % TARGET, flush=True)
    films = entity_items(TARGET, PERSON_ROLES)
    print("  %s entities in a person role (%.0f s)" % (format(len(films), ","), time.time() - t0))

    print("%s: reading %s" % (SOURCE, AUTHOR), flush=True)
    books = entity_items(SOURCE, (AUTHOR,))
    print("  %s authors (%.0f s)" % (format(len(books), ","), time.time() - t0))

    bridges = sorted(set(books) & set(films))
    print("bridge entities: %s" % format(len(bridges), ","))

    rng = random.Random(args.seed)
    sample = sorted(rng.sample(bridges, min(args.sample, len(bridges))))

    need_books = set(s for e in sample for s in books[e][AUTHOR])
    need_films = set(s for e in sample for r in films[e] for s in films[e][r])
    print("fetching the titles of %d books and %d films" % (len(need_books), len(need_films)),
          flush=True)
    b_pid, f_pid = subject_to_pid(SOURCE), subject_to_pid(TARGET)
    b_titles = titles_for(SOURCE, set(b_pid.get(s) for s in need_books if b_pid.get(s)))
    f_titles = titles_for(TARGET, set(f_pid.get(s) for s in need_films if f_pid.get(s)))

    rows, counts = [], defaultdict(int)
    for i, entity in enumerate(sample, 1):
        bt = [b_titles.get(b_pid.get(s), "") for s in books[entity][AUTHOR]]
        ft = [f_titles.get(f_pid.get(s), "") for r in sorted(films[entity])
              for s in films[entity][r]]
        bt = [t for t in bt if t]
        ft = [t for t in ft if t]
        videos = [t for t in bt if VIDEO_MARKERS.search(t)]
        # A shared title only attests an adaptation when the book is a book: a
        # film sold under Books shares its title with itself.
        nb = set(normalise_title(t) for t in bt
                 if not VIDEO_MARKERS.search(t) and normalise_title(t))
        nf = set(normalise_title(t) for t in ft if normalise_title(t))
        shared = sorted(nb & nf)
        low = entity.strip().lower()
        if low in PLACEHOLDERS or len(low) < 3:
            verdict = "not a person: placeholder"
        elif ORGANISATION.search(entity):
            verdict = "not a person: organisation"
        elif shared:
            verdict = "same person: an adaptation shares its title"
        elif videos and len(videos) == len(bt):
            verdict = "spurious: the books are videos"
        elif videos:
            verdict = "partly videos, undecidable here"
        else:
            verdict = "undecidable here"
        counts[verdict] += 1
        rows.append({"id": "N%04d" % i, "entity": entity,
                     "books": len(books[entity][AUTHOR]),
                     "films": sum(len(v) for v in films[entity].values()),
                     "roles": ", ".join(sorted(films[entity])),
                     "book_titles": " | ".join(bt[:3]), "film_titles": " | ".join(ft[:3]),
                     "shared_title": shared[0] if shared else "",
                     "automatic": verdict, "question": QUESTION, "verdict": "", "note": ""})

    os.makedirs(args.out, exist_ok=True)
    csv_p = os.path.join(args.out, "name_collisions.csv")
    with io.open(csv_p, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=HEADER, delimiter=";", quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    summary = {"source": SOURCE, "target": TARGET, "seed": args.seed,
               "bridge_entities": len(bridges), "sampled": len(sample),
               "automatic": dict(counts)}
    with io.open(os.path.join(args.out, "name_collisions.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, ensure_ascii=False, indent=1)

    print("\nwhat can be decided without a human, on %d sampled bridges:" % len(sample))
    for k in sorted(counts, key=lambda k: -counts[k]):
        print("  %-34s %4d (%5.1f %%)" % (k, counts[k], 100.0 * counts[k] / len(sample)))
    print("\nwritten: %s" % csv_p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
