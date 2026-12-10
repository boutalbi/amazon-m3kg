#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Le vocabulaire des VALEURS : la liste des valeurs de chaque relation.

Pendant de relation_vocabulary.py, qui donne le schema (quelles relations, lues
sur quelles cles). Celui-ci descend d'un cran : pour chaque relation de chaque
categorie, quelles valeurs elle porte et combien de fois.

Pourquoi deux sorties et non une. La mesure prealable (976 couples, 166
relations) montre que la question « peut-on publier la liste fermee des
valeurs » n'a pas une reponse mais deux, separees par trois ordres de
grandeur :

  586 couples sur 976 ont au plus SEUIL_FERME valeurs. Ensemble : 7 923
  valeurs, et 35 % des triplets du graphe. Celles-la se lisent a l'oeil, et
  c'est une liste fermee au sens propre.

  390 couples en portent davantage, jusqu'a 1 312 400 pour `hasAuthor` dans
  Books. Leur enumeration est la donnee elle-meme ; elle se publie, mais en
  TSV compresse et par categorie, pas dans un document.

D'ou :

  paper/supplement/closed_vocabulary.md
      les couples fermes, valeur par valeur avec son nombre de triplets.
      Relisible, citable, et c'est le fichier que demande une relecture.

  paper/supplement/vocabulary/<CAT>.tsv.gz
      l'enumeration complete, une ligne par (relation, valeur) :
          relation <TAB> valeur <TAB> triplets <TAB> portee
      `portee` vaut `item` ou `taxonomie` : les aretes de taxonomie ont un
      sujet qui n'est pas un produit, et l'audit les tient a part depuis
      toujours. Les melanger ferait croire a des valeurs d'attribut qui n'en
      sont pas.

  paper/tables/vocabulary_profile.tex et les macros associees
      la distribution, pour l'article.

ATTENTION, le meme piege que pour l'audit : `archives/zenodo` est une jonction
vers v1.1, la version GELEE. Pour decrire v1.2 il FAUT passer
`--archives D:\Amazon-M3KG\v1.2\zenodo`.

    python value_vocabulary.py --archives D:\Amazon-M3KG\v1.2\zenodo
"""
import argparse
import gzip
import io
import os
import sys
import time
from collections import Counter, defaultdict

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
import archive_reader as A                                      # noqa: E402

ARCHIVES = "archives/zenodo"
TAXO = "# taxonomie"
SEUIL_FERME = 60          # le seuil de l'audit : <= 60 valeurs = ferme

SUPP = os.path.join(RACINE, "paper", "supplement")
FERME = os.path.join(SUPP, "closed_vocabulary.md")
DUMP = os.path.join(SUPP, "vocabulary")
TEX = os.path.join(RACINE, "paper", "tables", "vocabulary_profile.tex")
CHIFFRES = os.path.join(RACINE, "paper", "tables", "numbers.tex")

PALIERS = [(1, 10), (10, 60), (60, 100), (100, 1000), (1000, 10000),
           (10000, 100000), (100000, 10 ** 9)]


def milliers(n):
    return "{:,}".format(int(n)).replace(",", " ")


def tex_nombre(n):
    return u"\\num{%s}" % u"{:,}".format(int(n)).replace(u",", u"\\,")


def joli(nom):
    return nom.replace("_and_", " \\& ").replace("_", " ")


def categories(source):
    """Les categories que l'archive porte reellement. `v1.2/zenodo` contient
    34 zip pour 33 categories : `head_to_head_subsets.zip` est un jeu derive
    et ne porte pas de `<nom>.kg`."""
    import zipfile
    out = []
    for n in sorted(os.listdir(source)):
        if not n.endswith(".zip"):
            continue
        cat = n[:-4]
        try:
            with zipfile.ZipFile(os.path.join(source, n)) as z:
                z.getinfo("%s.kg" % cat)
        except (KeyError, zipfile.BadZipFile):
            print("ignore : %s ne porte pas de %s.kg" % (n, cat))
            continue
        out.append(cat)
    return out


def lis_categorie(cat):
    """Les valeurs de chaque relation, avec leur frequence. Meme lecture que
    audit_valeurs.lis_categorie : un seul passage, taxonomie a part."""
    par_rel = defaultdict(Counter)
    taxo = defaultdict(Counter)
    dans_taxo = False
    for ligne in A.open_file(cat, ".kg"):
        if ligne.startswith("# "):
            if ligne.startswith(TAXO):
                dans_taxo = True
            continue
        p = ligne.rstrip("\n").split("\t")
        if len(p) != 3:
            continue
        (taxo if dans_taxo else par_rel)[p[1]][p[2]] += 1
    return par_rel, taxo


# --- les sorties -------------------------------------------------------------

def ecris_dump(cat, par_rel, taxo):
    """Une ligne par (relation, valeur). Trie par relation puis par frequence
    decroissante : la tete d'une relation est ce qu'on lit en premier."""
    if not os.path.isdir(DUMP):
        os.makedirs(DUMP)
    chemin = os.path.join(DUMP, "%s.tsv.gz" % cat)
    n = 0
    with gzip.open(chemin, "wt", encoding="utf-8", newline="\n") as fh:
        fh.write(u"relation\tvalue\ttriples\tscope\n")
        for portee, source in ((u"item", par_rel), (u"taxonomy", taxo)):
            for rel in sorted(source):
                for val, cpt in sorted(source[rel].items(),
                                       key=lambda x: (-x[1], x[0])):
                    # Une valeur ne peut pas contenir de tabulation : le .kg
                    # est lui-meme en TSV. On verifie plutot que de supposer.
                    if u"\t" in val or u"\n" in val:
                        val = val.replace(u"\t", u" ").replace(u"\n", u" ")
                    fh.write(u"%s\t%s\t%d\t%s\n" % (rel, val, cpt, portee))
                    n += 1
    return chemin, n, os.path.getsize(chemin)


def ecris_ferme(fermes, n_fermes, n_couples, part_triplets):
    """Les couples fermes, valeur par valeur. Groupe par categorie."""
    tete = u"\n".join([
        u"# Amazon-M3KG — closed value vocabulary", u"",
        u"Generated by `paper/value_vocabulary.py` from the released "
        u"archives. This file lists **every** value of every (category, "
        u"relation) couple whose vocabulary holds at most %d distinct "
        u"values — the threshold the value audit uses to call a vocabulary "
        u"closed." % SEUIL_FERME, u"",
        u"These are %s of the %s couples in the resource and they carry "
        u"%.0f %% of its triples, so a reader who needs only the constrained "
        u"part of the schema needs only this file. The remaining couples are "
        u"open vocabularies — brands, authors, publishers, artists — whose "
        u"enumeration is the data itself; they are released in full as "
        u"`vocabulary/<category>.tsv.gz`, one line per (relation, value), and "
        u"the audit's `listes/` directory samples their most frequent values."
        % (milliers(n_fermes), milliers(n_couples), part_triplets), u"",
        u"Counts are triples, read from the `.kg` files themselves. Taxonomy "
        u"edges, whose subject is not a product, are excluded here and marked "
        u"`taxonomy` in the full dump.", u"", u"---", u""])

    corps = []
    for cat in sorted(fermes):
        rels = fermes[cat]
        n_val = sum(len(v) for v in rels.values())
        corps.append(u"\n## %s — %d relations, %d values\n"
                     % (cat.replace(u"_", u" "), len(rels), n_val))
        for rel in sorted(rels, key=lambda r: -sum(rels[r].values())):
            vals = rels[rel]
            corps.append(u"\n### `%s` — %d values, %s triples\n"
                         % (rel, len(vals), milliers(sum(vals.values()))))
            corps.append(u"| value | triples |")
            corps.append(u"|---|---:|")
            for val, cpt in sorted(vals.items(), key=lambda x: (-x[1], x[0])):
                # Le pipe est le separateur du tableau : il doit etre echappe.
                corps.append(u"| `%s` | %s |"
                             % (val.replace(u"|", u"\\|"), milliers(cpt)))
            corps.append(u"")
    return tete, u"\n".join(corps)


def ecris_tex(lignes, total_val, total_tri):
    l = [u"% GENERE PAR paper/value_vocabulary.py -- NE PAS EDITER A LA MAIN",
         u"\\begin{table}[t]",
         u"\\caption{Distinct values per (category, relation) couple. The "
         u"vocabulary is concentrated: \\nbCouplesOuvertsVocab{} couples of "
         u"\\nbCouplesVocab{} hold \\partValeursOuvertes\\,\\% of all distinct "
         u"values, while the \\nbCouplesFermes{} couples with at most "
         u"\\seuilFerme{} values carry \\partTripletsFermes\\,\\% of the "
         u"triples. Normalisation shows up here rather than in a reduction "
         u"rate.}",
         u"\\label{tab:vocabulary_profile}",
         u"\\centering\\footnotesize",
         u"\\begin{tabular}{@{}lrrrr@{}}",
         u"\\toprule",
         u"distinct values & couples & \\% & values & triples \\\\",
         u"\\midrule"]
    for bas, haut in PALIERS:
        sel = [x for x in lignes if bas <= x["dis"] < haut]
        if not sel:
            continue
        nom = (u"%s--%s" % (milliers(bas), milliers(haut - 1))
               if haut < 10 ** 9 else u"$\\geq$ %s" % milliers(bas))
        v = sum(x["dis"] for x in sel)
        t = sum(x["tri"] for x in sel)
        l.append(u"%s & %s & %.1f & %s & %.1f\\,\\%% \\\\"
                 % (nom, tex_nombre(len(sel)),
                    100.0 * len(sel) / len(lignes), tex_nombre(v),
                    100.0 * t / total_tri))
    l += [u"\\bottomrule", u"\\end{tabular}", u"\\end{table}", u""]
    io.open(TEX, "w", encoding="utf-8").write(u"\n".join(l))


def fusionner(macros):
    noms = set("\\" + n for n, _ in macros)
    gardees = []
    if os.path.exists(CHIFFRES):
        for ligne in io.open(CHIFFRES, encoding="utf-8").read().split("\n"):
            if ligne.strip() and not (ligne.startswith(r"\newcommand")
                                      and ligne.split("{")[1].split("}")[0]
                                      in noms):
                gardees.append(ligne)
    for nom, val in macros:
        gardees.append(r"\newcommand{\%s}{%s}" % (nom, val))
    io.open(CHIFFRES, "w", encoding="utf-8").write("\n".join(gardees) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--archives", default=ARCHIVES,
                    help="le dossier des zip ; v1.2 doit etre passe "
                         "explicitement, la jonction du depot pointe sur v1.1")
    ap.add_argument("--categories", nargs="+",
                    help="restreindre, pour un essai")
    ap.add_argument("--sans-dump", action="store_true",
                    help="ne pas ecrire les TSV complets")
    args = ap.parse_args()

    A.set_output_dir(None, archive=args.archives)
    cats = args.categories or categories(args.archives)
    print("%d categories, archives : %s\n" % (len(cats), args.archives))

    lignes, fermes = [], {}
    total_dump = octets = 0
    t0 = time.time()
    for i, cat in enumerate(cats, 1):
        t = time.time()
        par_rel, taxo = lis_categorie(cat)
        for rel, vals in par_rel.items():
            lignes.append({"cat": cat, "rel": rel, "dis": len(vals),
                           "tri": sum(vals.values())})
            if len(vals) <= SEUIL_FERME:
                fermes.setdefault(cat, {})[rel] = vals
        if not args.sans_dump:
            _, n, taille = ecris_dump(cat, par_rel, taxo)
            total_dump += n
            octets += taille
        print("[%2d/%d] %-34s %3d relations, %8s valeurs, %6.0f s"
              % (i, len(cats), cat, len(par_rel),
                 milliers(sum(len(v) for v in par_rel.values())),
                 time.time() - t))

    total_val = sum(x["dis"] for x in lignes)
    total_tri = sum(x["tri"] for x in lignes)
    n_fermes = sum(1 for x in lignes if x["dis"] <= SEUIL_FERME)
    val_fermes = sum(x["dis"] for x in lignes if x["dis"] <= SEUIL_FERME)
    tri_fermes = sum(x["tri"] for x in lignes if x["dis"] <= SEUIL_FERME)
    gros = sorted(lignes, key=lambda x: -x["dis"])[:9]
    part_ouv = 100.0 * sum(x["dis"] for x in gros) / total_val

    # closed_vocabulary.md
    tete, corps = ecris_ferme(fermes, n_fermes, len(lignes),
                              100.0 * tri_fermes / total_tri)
    io.open(FERME, "w", encoding="utf-8").write(tete + corps)

    ecris_tex(lignes, total_val, total_tri)
    macros = [
        ("nbCouplesVocab", tex_nombre(len(lignes))),
        ("nbRelationsVocab", tex_nombre(len(set(x["rel"] for x in lignes)))),
        ("nbValeursVocab", tex_nombre(total_val)),
        ("seuilFerme", str(SEUIL_FERME)),
        ("nbCouplesFermes", tex_nombre(n_fermes)),
        ("nbValeursFermees", tex_nombre(val_fermes)),
        ("partCouplesFermes", "%.0f" % (100.0 * n_fermes / len(lignes))),
        ("partTripletsFermes", "%.0f" % (100.0 * tri_fermes / total_tri)),
        ("nbCouplesOuvertsVocab", tex_nombre(len(gros))),
        ("partValeursOuvertes", "%.0f" % part_ouv),
        ("medianeValeurs", tex_nombre(sorted(x["dis"] for x in lignes)
                                      [len(lignes) // 2])),
        ("maxValeurs", tex_nombre(gros[0]["dis"])),
        ("catMaxValeurs", joli(gros[0]["cat"])),
        ("relMaxValeurs", r"\texttt{%s}" % gros[0]["rel"]),
    ]
    fusionner(macros)

    print("\n%s couples, %s relations, %s valeurs distinctes, %s triplets"
          % (milliers(len(lignes)), milliers(len(set(x["rel"]
                                                     for x in lignes))),
             milliers(total_val), milliers(total_tri)))
    print("ferme (<= %d) : %s couples (%.0f %%), %s valeurs, %.0f %% des "
          "triplets" % (SEUIL_FERME, milliers(n_fermes),
                        100.0 * n_fermes / len(lignes), milliers(val_fermes),
                        100.0 * tri_fermes / total_tri))
    print("closed_vocabulary.md : %s o" % milliers(os.path.getsize(FERME)))
    if not args.sans_dump:
        print("dump complet : %s lignes, %s o compresses dans %s"
              % (milliers(total_dump), milliers(octets), DUMP))
    print("%d macros + %s" % (len(macros), TEX))
    print("en %.0f s" % (time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
