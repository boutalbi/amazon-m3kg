#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assemble le paquet de depot Zenodo dans archives/zenodo/.

Contenu :
  <CAT>.zip x 33            extraits de l archive globale (membres STORED, donc
                            copie sans recompression ; le CRC est verifie a la
                            lecture, puis testzip sur chaque zip extrait)
  overlap.json, shared_users.json, dead_links.json
                            sorties d analyse, noms anglais (copie de out_final/)
  build_summary.json        un enregistrement par categorie, reassemble depuis les
                            <CAT>.report.json livres dans les zips (alphabetique)
  head_to_head_subsets.zip  nos deux graphes sur les items d Amazon-KG v2.0
  Amazon-M3KG_supplement.pdf, full_vocabulary.md
  README.md                 fiche du jeu de donnees, table par categorie
  LICENSE                   CC BY 4.0
  SHA256SUMS.txt            un condense par fichier
  zenodo_metadata.json      metadonnees du depot (a completer : auteurs, DOI code)

    python prepare_zenodo.py [--dest archives/zenodo] [--sans-categories]
    python prepare_zenodo.py --dest <version>/zenodo --archives <version>/zenodo \
                             --seulement-build-summary
"""
import argparse
import datetime
import hashlib
import io
import json
import os
import shutil
import sys
import zipfile

ICI = os.path.dirname(os.path.abspath(__file__))
import chemins
ARCHIVE = os.path.join(ICI, "archives", "Amazon-M3KG.zip")
OUT_FINAL = os.path.join(ICI, "out_final")
REPORTS = os.path.join(OUT_FINAL, "reports")
EXP = chemins.jeux_exp()
PAPER = os.path.join(ICI, "paper")
DEPOT_GIT = "https://github.com/boutalbi/amazon-m3kg"

# build_summary.json n est volontairement PAS dans cette liste. Il n est pas une
# sortie d analyse a copier : out_final/build_summary.json est reecrit par
# build_trimodal_kg.py a chaque appel de « build » avec les seules categories de
# cet appel, et avant finalize_outputs.py, donc le copier publiait le dernier lot
# construit, avec les comptes d avant le filtre tri-modal. Il est reassemble ici
# depuis les <CAT>.report.json livres dans les zips : assembler_build_summary().
ANALYSES = ["overlap.json", "shared_users.json", "dead_links.json"]
# users_per_category.json est le cache des identifiants (7 GB), pas une sortie a publier
# anciens noms des memes fichiers a la racine de l archive globale
ANCIENS = {"overlap.json": "recouvrement.json", "shared_users.json": "utilisateurs_partages.json",
           "dead_links.json": "liens_morts.json"}

LICENCE = """Amazon-M3KG -- terms of use

Three kinds of content are released here, under distinct terms.

1. DERIVED DATA -- normalised attribute values and relations (<CAT>.kg,
   <CAT>.nt.gz), value maps, audit reports, RecBole files, analyses.
   These are our own work: Creative Commons Attribution 4.0 International
   (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/
   Share and adapt freely, with appropriate credit.

2. PRODUCT TITLES AND DESCRIPTIONS (<CAT>.text) -- carried verbatim from
   Amazon Reviews 2023 (Hou et al., 2024, https://amazon-reviews-2023.github.io/),
   which its authors distribute publicly for research and which states no
   licence. They are passed on for research use with attribution to that
   corpus. The construction pipeline rebuilds this file from the upstream
   dump, so a user may regenerate it rather than rely on this copy.

3. PRODUCT IMAGES -- distributed as URLs only (<CAT>.image), never as pixels:
   they are copyrighted works of the sellers.

Any takedown request from the upstream authors or from a rights holder will be
honoured. The code is released separately under the MIT licence.
"""


def sha256(chemin, bloc=1 << 24):
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for morceau in iter(lambda: f.read(bloc), b""):
            h.update(morceau)
    return h.hexdigest()


def extraire_categories(dest):
    """Copie chaque <CAT>.zip de l archive globale vers dest, puis testzip.
    Si l archive globale n existe plus, les zips deja extraits font foi."""
    if not os.path.exists(ARCHIVE):
        deja = sorted(f for f in os.listdir(dest)
                      if f.endswith(".zip") and f != "head_to_head_subsets.zip")
        print("archive globale absente : %d zips de categorie deja dans le paquet" % len(deja))
        return deja
    z = zipfile.ZipFile(ARCHIVE)
    cats = sorted((i for i in z.infolist() if i.filename.endswith(".zip")), key=lambda i: i.filename)
    print("%d categories dans l archive" % len(cats))
    for zi in cats:
        cible = os.path.join(dest, zi.filename)
        if os.path.exists(cible) and os.path.getsize(cible) == zi.file_size:
            print("  deja la  %-40s %6.2f GB" % (zi.filename, zi.file_size / 1e9))
            continue
        print("  extrait  %-40s %6.2f GB" % (zi.filename, zi.file_size / 1e9), flush=True)
        with z.open(zi) as src, open(cible + ".part", "wb") as dst:
            shutil.copyfileobj(src, dst, 1 << 24)      # le CRC est verifie par zipfile
        if os.path.getsize(cible + ".part") != zi.file_size:
            sys.exit("taille inattendue pour %s" % zi.filename)
        mauvais = zipfile.ZipFile(cible + ".part").testzip()
        if mauvais:
            sys.exit("membre corrompu dans %s : %s" % (zi.filename, mauvais))
        os.replace(cible + ".part", cible)
    return [i.filename for i in cats]


def copier_analyses(dest):
    z = zipfile.ZipFile(ARCHIVE) if os.path.exists(ARCHIVE) else None
    for nom in ANALYSES:
        src = os.path.join(OUT_FINAL, nom)
        if not os.path.exists(src):
            print("  ABSENT  ", nom)
            continue
        shutil.copy2(src, os.path.join(dest, nom))
        # coherence avec la copie archivee sous l ancien nom
        ancien = ANCIENS.get(nom)
        if z is not None and ancien and ancien in z.namelist():
            zi = z.getinfo(ancien)
            meme = zi.file_size == os.path.getsize(src)
            print("  %-28s %s" % (nom, "identique a %s dans l archive" % ancien if meme else
                                  "copie de out_final (celle de l archive, %s, date du %04d-%02d-%02d : 15 categories)"
                                  % ((ancien,) + zi.date_time[:3])))
        else:
            print("  %-28s copie" % nom)


def assembler_build_summary(dest, archives=None):
    """Reecrit build_summary.json : un enregistrement par categorie, lu dans le
    <CAT>.report.json livre a l interieur de <CAT>.zip, en ordre alphabetique.

    Les zips sont lus dans `archives` (defaut : dest). archives/zenodo du depot
    est une jonction vers la version publiee et gelee : pour une version en
    chantier, passer explicitement son dossier zenodo.

    Rien n est imprime qui vienne des donnees (la console est en cp1252) : les
    categories en defaut sont designees par leur rang dans la liste triee."""
    src = archives or dest
    zips = sorted(f for f in os.listdir(src)
                  if f.endswith(".zip") and f != "head_to_head_subsets.zip")
    if not zips:
        sys.exit("aucun <CAT>.zip dans %s" % src)
    rapports, manquants = [], []
    for rang, nom in enumerate(zips, 1):
        cat = nom[:-len(".zip")]
        membre = cat + ".report.json"
        with zipfile.ZipFile(os.path.join(src, nom)) as z:
            if membre not in z.namelist():
                manquants.append(rang)
                continue
            r = json.loads(z.read(membre).decode("utf-8"))
        if r.get("category") != cat:
            sys.exit("champ category incoherent dans le rapport du zip de rang %d" % rang)
        rapports.append(r)
    if manquants:
        sys.exit("%d zip(s) sans <CAT>.report.json (rangs %s) : build_summary.json non ecrit"
                 % (len(manquants), ", ".join(str(r) for r in manquants)))
    rapports.sort(key=lambda r: r["category"])
    cible = os.path.join(dest, "build_summary.json")
    avant = None
    if os.path.exists(cible):
        try:
            avant = len(json.load(io.open(cible, encoding="utf-8")))
        except (ValueError, OSError):
            avant = None
    # meme forme que les autres JSON a la racine du depot : CRLF, pas de saut final
    with open(cible, "w", encoding="utf-8") as fh:
        json.dump(rapports, fh, ensure_ascii=False, indent=2)
    print("  build_summary.json           %s -> %d categories, %s triplets"
          % ("?" if avant is None else str(avant), len(rapports),
             "{:,}".format(sum(r["triples"] for r in rapports))))
    return rapports


def zipper_sous_ensembles(dest):
    cible = os.path.join(dest, "head_to_head_subsets.zip")
    with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for d in ("M3KG-AKGsubset-Books", "M3KG-AKGsubset-Movies_and_TV"):
            for f in sorted(os.listdir(os.path.join(EXP, d))):
                zf.write(os.path.join(EXP, d, f), "%s/%s" % (d, f))
    print("  head_to_head_subsets.zip  %.1f MB" % (os.path.getsize(cible) / 1e6))


def table_categories():
    lignes = []
    for nom in sorted(os.listdir(REPORTS)):
        if not nom.endswith(".report.json"):
            continue
        r = json.load(io.open(os.path.join(REPORTS, nom), encoding="utf-8"))
        rel = sum(1 for s in r["relations"].values() if s["triples"])
        rb = None
        rec = os.path.join(REPORTS, r["category"] + ".recbole.json")
        if os.path.exists(rec):
            rb = json.load(io.open(rec, encoding="utf-8"))
        lignes.append((r["category"], r["products_kept"], r["triples"], rel,
                       r["avg_triples_per_product"],
                       rb["inter_file"]["rows"] if rb else None,     # paires user-produit du .inter
                       rb.get("interactions") if rb else None))       # 5-core
    lignes.sort(key=lambda t: -t[1])
    return lignes


def ecrire_readme(dest, cats, lignes):
    tp = sum(l[1] for l in lignes)
    tt = sum(l[2] for l in lignes)
    md = ["# Amazon-M3KG — data",
          "",
          "**A Normalised Product Knowledge Graph Aligned with Text and Images for Cross-Domain Recommendation at Catalogue Scale.**",
          "",
          "Product knowledge graph, text and image URLs for %d Amazon Reviews 2023 categories: "
          "%s products, %s triples, aligned on `product_id` (Amazon `parent_asin`). Every published "
          "product carries all three modalities. The graph is derived from the product metadata "
          "(learned normalisation, no encyclopaedic linking). Code, construction rules, audit tool "
          "and exporters: %s." % (len(lignes), "{:,}".format(tp), "{:,}".format(tt), DEPOT_GIT),
          "",
          "## Files",
          "",
          "| File | Content |",
          "|---|---|",
          "| `<CATEGORY>.zip` (×%d) | one archive per category, see below |" % len(cats),
          "| `overlap.json` | shared entities between categories: Jaccard per pair, counts per relation |",
          "| `shared_users.json` | shared users between categories, from the interaction files |",
          "| `dead_links.json` | dead-link measurement of the image URLs (300 per category, dated) |",
          "| `build_summary.json` | construction summary per category |",
          "| `head_to_head_subsets.zip` | our graph rebuilt on the exact items of Amazon-KG v2.0 (Books, Movies & TV), RecBole format |",
          "| `Amazon-M3KG_supplement.pdf` | supplementary material of the paper (all tables) |",
          "| `full_vocabulary.md` | relation vocabulary per category with distinct-value counts |",
          "| `SHA256SUMS.txt` | checksums of every file above |",
          "",
          "Each `<CATEGORY>.zip` contains:",
          "",
          "| Member | Content |",
          "|---|---|",
          "| `<CAT>.kg` | `subject TAB relation TAB value` — the graph; taxonomy edges after a `# taxonomie` line |",
          "| `<CAT>.link` | `subject TAB product_id TAB n_homonyms TAB product_name` |",
          "| `<CAT>.text` | `product_id TAB title + description` |",
          "| `<CAT>.image` | `product_id TAB variant TAB URL` |",
          "| `<CAT>.signal` | rating and popularity classes — aggregates over all reviews, kept **out** of the graph; never use for training |",
          "| `<CAT>.report.json` | per-relation statistics, tri-modal filter counts |",
          "| `<CAT>.valuemap.json` | every learned merge (variant → canonical form) |",
          "| `<CAT>.nt.gz` | N-Triples serialisation, schema.org alignment via `owl:equivalentProperty` |",
          "| `recbole/<CAT>.inter` | user, item, rating, timestamp — all reviews on released products |",
          "| `recbole/<CAT>.{train,valid,test}.inter` | frozen 5-core, chronological per user, 80/10/10 |",
          "| `recbole/<CAT>.kg`, `recbole/<CAT>.link` | graph and item–entity link in RecBole atomic format |",
          "| `recbole/<CAT>.recbole.json` | counts of the export |",
          "",
          "Subjects are `name ##product_id`; joining the three modalities is a three-way join on "
          "`product_id` through `.link` (loading snippet in the code repository README).",
          "",
          "## Categories",
          "",
          "| Category | Products | Triples | Relations | Triples/product | Interactions | 5-core |",
          "|---|---:|---:|---:|---:|---:|---:|"]
    for c, p, t, rel, tpp, inter, core in lignes:
        md.append("| %s | %s | %s | %d | %.2f | %s | %s |" % (
            c.replace("_", " "), "{:,}".format(p), "{:,}".format(t), rel, tpp,
            "{:,}".format(inter) if inter else "—", "{:,}".format(core) if core else "—"))
    md += ["| **Total** | **%s** | **%s** | | | | |" % ("{:,}".format(tp), "{:,}".format(tt)),
           "",
           "## Licence and provenance",
           "",
           "Three kinds of content, three regimes (see `LICENSE`). The **derived data** -- normalised "
           "attributes and relations, value maps, audit reports, RecBole files, analyses -- are ours, "
           "under CC BY 4.0. The **titles and descriptions** in `<CAT>.text` are carried verbatim from "
           "Amazon Reviews 2023 (Hou et al., 2024), which its authors distribute publicly for research "
           "and which states no licence; they are passed on for research use with attribution, and the "
           "pipeline rebuilds them from the upstream dump. The **images** are URLs only, never pixels. "
           "Version %s, built %s." % ("1.0.0", datetime.date.today().isoformat()),
           "",
           "## Citation",
           "",
           "The paper is under submission; until it is published, cite the resource as:",
           "",
           "```bibtex",
           "@misc{amazonm3kg2026,",
           "  title        = {Amazon-M3KG: A Normalised Product Knowledge Graph Aligned with Text and Images for Cross-Domain Recommendation at Catalogue Scale},",
           "  howpublished = {Zenodo},",
           "  year         = {2026}",
           "}",
           "```",
           ""]
    io.open(os.path.join(dest, "README.md"), "w", encoding="utf-8", newline="\n").write("\n".join(md))


def ecrire_metadonnees(dest, lignes):
    tp = sum(l[1] for l in lignes)
    tt = sum(l[2] for l in lignes)
    meta = {"metadata": {
        "upload_type": "dataset",
        "title": "Amazon-M3KG: A Normalised Product Knowledge Graph Aligned with Text and Images for Cross-Domain Recommendation at Catalogue Scale",
        "creators": [{"name": "Boutalbi, Rafika", "affiliation": "Aix-Marseille University, LIS Lab"}],
        "description": ("<p>Product knowledge graph, text and image URLs for %d Amazon Reviews 2023 "
                        "categories: %s products and %s normalised triples, aligned on one product "
                        "identifier. The graph is derived from the product metadata by a learned "
                        "normalisation, without encyclopaedic linking, so one procedure covers every "
                        "category. Distributed with frozen RecBole splits, an N-Triples serialisation, "
                        "the audit report of every relation, and the graphs of the head-to-head comparison "
                        "with Amazon-KG v2.0.</p><p>Code: <a href='%s'>%s</a>.</p>"
                        % (len(lignes), "{:,}".format(tp), "{:,}".format(tt), DEPOT_GIT, DEPOT_GIT)),
        "access_right": "open",
        "license": "cc-by-4.0",
        "version": "1.0.0",
        "language": "eng",
        "keywords": ["knowledge graph", "recommender systems", "cross-domain recommendation",
                     "multimodal", "Amazon Reviews 2023", "dataset", "RecBole", "N-Triples"],
        "related_identifiers": [
            {"identifier": DEPOT_GIT, "relation": "isSupplementedBy", "resource_type": "software"},
            {"identifier": "https://amazon-reviews-2023.github.io/", "relation": "isDerivedFrom", "resource_type": "dataset"}],
    }}
    io.open(os.path.join(dest, "zenodo_metadata.json"), "w", encoding="utf-8").write(json.dumps(meta, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dest", default=os.path.join(ICI, "archives", "zenodo"))
    ap.add_argument("--archives", default=None,
                    help="dossier ou lire les <CAT>.zip (defaut : --dest). "
                         "archives/zenodo est une jonction vers la version gelee, "
                         "donc pour une version en chantier le passer explicitement")
    ap.add_argument("--sans-categories", action="store_true", help="tout sauf les 33 zips (test rapide)")
    ap.add_argument("--seulement-build-summary", "--only-build-summary",
                    dest="seulement_bs", action="store_true",
                    help="ne reecrire que build_summary.json dans --dest ; ne touche "
                         "ni aux zips, ni au README, ni a SHA256SUMS.txt")
    args = ap.parse_args()
    os.makedirs(args.dest, exist_ok=True)

    if args.seulement_bs:
        print("== build_summary.json seul")
        assembler_build_summary(args.dest, args.archives)
        print("== SHA256SUMS.txt n a PAS ete recalcule : il couvre build_summary.json")
        return 0

    print("== categories")
    if args.sans_categories:
        cats = [i.filename for i in zipfile.ZipFile(ARCHIVE).infolist() if i.filename.endswith(".zip")]
    else:
        cats = extraire_categories(args.dest)
    print("== analyses")
    copier_analyses(args.dest)
    assembler_build_summary(args.dest, args.archives)
    print("== face-a-face")
    zipper_sous_ensembles(args.dest)
    print("== documents")
    shutil.copy2(os.path.join(PAPER, "Amazon-M3KG_supplement.pdf"), args.dest)
    shutil.copy2(os.path.join(PAPER, "supplement", "full_vocabulary.md"), args.dest)
    io.open(os.path.join(args.dest, "LICENSE"), "w", encoding="utf-8", newline="\n").write(LICENCE)
    lignes = table_categories()
    ecrire_readme(args.dest, cats, lignes)
    ecrire_metadonnees(args.dest, lignes)
    print("== sommes SHA-256")
    fichiers = sorted(f for f in os.listdir(args.dest)
                      if f not in ("SHA256SUMS.txt", "zenodo_metadata.json") and not f.endswith(".part"))
    with io.open(os.path.join(args.dest, "SHA256SUMS.txt"), "w", encoding="utf-8", newline="\n") as s:
        total = 0
        for f in fichiers:
            chemin = os.path.join(args.dest, f)
            total += os.path.getsize(chemin)
            s.write("%s  %s\n" % (sha256(chemin), f))
            print("  %s  %s" % (f, "%.2f GB" % (os.path.getsize(chemin) / 1e9)))
    print("== %d fichiers, %.1f GB dans %s" % (len(fichiers), total / 1e9, args.dest))


if __name__ == "__main__":
    sys.exit(main())
