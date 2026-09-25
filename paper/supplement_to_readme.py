#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Recopie le materiel supplementaire dans le README du depot GitHub.

Les tables du supplement sont les fichiers LaTeX generes dans paper/tables/ ;
ce script les convertit en tableaux Markdown (GitHub Flavored Markdown), rend
les figures en PNG, et remplace dans README.md le bloc compris entre les
marqueurs <!-- SUPPLEMENT:BEGIN --> et <!-- SUPPLEMENT:END -->. Le README
reste ainsi synchrone avec le supplement : on relance le script apres chaque
finalisation.

Usage (depuis paper/) :
    python supplement_to_readme.py --readme <depot>/README.md
                                     --figures <depot>/docs/figures

Le convertisseur ne couvre que les constructions utilisees par nos tables
(booktabs, multicolumn, multirow, une ligne d'ecart-type sous chaque valeur
dans le face-a-face) ; toute commande inconnue reste visible dans la sortie,
ce qui est volontaire : on prefere la voir que la perdre.
"""
import argparse
import io
import os
import re
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
TABLES = os.path.join(ICI, "tables")
FIGURES = os.path.join(ICI, "figures")
AUX = os.path.join(ICI, "main_final.aux")

BEGIN = "<!-- SUPPLEMENT:BEGIN -->"
END = "<!-- SUPPLEMENT:END -->"

# Sections du supplement, dans l'ordre de supplement.tex : (titre, intro, tables, figures)
SECTIONS = [
    ("Normalisation operators",
     "The operators of the declared pipelines (Section 4 of the paper), with what each "
     "learns in the first pass and the default thresholds of the released configuration "
     "(`configs/categories.yaml`, `configs/rules/`).",
     ["operators"], []),
    ("Statistics per category",
     "From the `<CAT>.report.json` of the release; the paper shows the largest categories only.",
     ["stats"], []),
    ("Effect of the normalisation additions per category",
     "Comparison of the archived reports of the first build with the construction logs of the "
     "released one, both before the tri-modal filter. The second "
     "table gives the per-relation view on the two sparsest categories.",
     ["v2_effect", "titles"], []),
    ("Cross-domain overlap",
     "Cross-domain overlap between all 33 categories, as Jaccard indices (%): shared "
     "entities (left, logarithmic colour scale, `hasMainCategory` excluded) and shared "
     "users (right). Computed by `analyze_overlap.py` and "
     "`analyze_shared_users.py` (the latter from the interaction files, i.e. "
     "counting only reviews on released products). Per-pair counts by relation are in "
     "`overlap.json`.",
     ["overlap", "shared_users"], [("overlap_heatmaps_33", None)]),
    ("Interactions and frozen splits",
     "From the `.recbole.json` written by `export_recbole.py`. Splits are chronological "
     "per user, 80/10/10, on the 5-core; "
     "interaction files carry user, item, rating and timestamp.",
     ["interactions"], []),
    ("Head-to-head graphs",
     "Statistics of the four graphs of the comparison (RecBole files in "
     "`experiments/amazonkg_head_to_head/`) and the results table of the paper, from "
     "`experiments/amazonkg_head_to_head/results/`.",
     ["head_to_head_stats", "head_to_head"], []),
    ("Relation vocabulary",
     "Relations carried by at least three categories; the complete per-category "
     "vocabulary with distinct-value counts is in "
     "[`docs/full_vocabulary.md`](docs/full_vocabulary.md).",
     ["vocabulary"], []),
]


# --------------------------------------------------------------------------
# Macros et references
# --------------------------------------------------------------------------
def lire_macros():
    """\\newcommand{\\nom}{valeur} de numbers.tex -> {nom: valeur}."""
    macros = {"resourcename": "Amazon-M3KG"}
    chemin = os.path.join(TABLES, "numbers.tex")
    if os.path.exists(chemin):
        for m in re.finditer(r"\\newcommand\{\\(\w+)\}\{(.*)\}\s*$",
                             io.open(chemin, encoding="utf-8").read(), re.M):
            macros[m.group(1)] = m.group(2)
    return macros


def lire_refs():
    """\\newlabel{sec:x}{{4}{5}...} de l'aux -> {sec:x: '4'}."""
    # numeros de la version soumise, utilises quand l'article n'est pas compile ici
    refs = {"sec:construction": "3", "sec:normalisation": "4", "sec:norm:audit": "4.4",
            "sec:norm:titles": "4.3", "sec:stats": "5", "sec:usage": "6", "sec:limitations": "8"}
    if os.path.exists(AUX):
        for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", io.open(AUX, encoding="utf-8").read()):
            refs[m.group(1)] = m.group(2)
    return refs


# --------------------------------------------------------------------------
# Conversion LaTeX -> texte Markdown
# --------------------------------------------------------------------------
def groupe(s, debut):
    """Contenu du groupe {...} commencant a s[debut] == '{' ; retourne (contenu, fin)."""
    assert s[debut] == "{"
    prof, i = 0, debut
    while i < len(s):
        if s[i] == "{":
            prof += 1
        elif s[i] == "}":
            prof -= 1
            if prof == 0:
                return s[debut + 1:i], i + 1
        i += 1
    raise ValueError("accolade non fermee")


def remplacer_cmd(s, nom, rendu):
    """Remplace \\nom{arg} par rendu(arg), en respectant les accolades imbriquees."""
    motif = "\\" + nom + "{"
    while True:
        k = s.find(motif)
        if k < 0:
            return s
        arg, fin = groupe(s, k + len(motif) - 1)
        s = s[:k] + rendu(arg) + s[fin:]


def latex_vers_md(s, macros, refs):
    s = s.strip()
    # Macros de numbers.tex (avec ou sans {} apres)
    for nom in sorted(macros, key=len, reverse=True):
        s = re.sub(r"\\" + nom + r"(\{\})?(?![A-Za-z])", macros[nom].replace("\\", "\\\\"), s)
    # References
    s = re.sub(r"Section~\\ref\{([^}]+)\}", lambda m: "Section " + refs.get(m.group(1), "?") + " of the paper", s)
    s = re.sub(r"Table~\\ref\{([^}]+)\}", "the table below", s)
    # Commandes avec argument
    s = remplacer_cmd(s, "texttt", lambda a: "`" + a.replace("\\_", "_") + "`")
    s = remplacer_cmd(s, "textbf", lambda a: "**" + a + "**")
    s = remplacer_cmd(s, "emph", lambda a: "*" + a + "*")
    s = remplacer_cmd(s, "textit", lambda a: "*" + a + "*")
    s = remplacer_cmd(s, "tiny", lambda a: a)
    s = remplacer_cmd(s, "num", lambda a: a)
    s = remplacer_cmd(s, "url", lambda a: a)
    # Maths simples
    s = s.replace("$\\pm$", "±").replace("$\\geq 2$", "≥ 2").replace("$\\geq 1$", "≥ 1")
    s = s.replace("$\\Delta$", "Δ").replace("$n$", "*n*").replace("$\\times$", "×")
    s = re.sub(r"\$([^$]*)\$", r"\1", s)
    # Symboles
    s = (s.replace("\\textperthousand", "‰").replace("\\ldots", "…").replace("\\&", "&")
          .replace("\\%", "%").replace("\\_", "_").replace("\\#", "#").replace("\\,", " ")
          .replace("\\ ", " ").replace("~", " ").replace("---", "—").replace("--", "–"))
    s = re.sub(r"\{\\tiny\s*([^}]*)\}", r"\1", s)
    s = re.sub(r"\\\\\[[^\]]*\]", "", s)
    s = s.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", s).strip()


# --------------------------------------------------------------------------
# Lecture d'une table LaTeX
# --------------------------------------------------------------------------
def lire_table(nom, macros, refs):
    src = io.open(os.path.join(TABLES, nom + ".tex"), encoding="utf-8").read()
    src = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith("%"))
    k = src.find("\\caption{")
    legende = latex_vers_md(groupe(src, k + len("\\caption"))[0], macros, refs) if k >= 0 else ""
    deb = src.index("\\toprule") + len("\\toprule")
    fin = src.index("\\bottomrule")
    corps = src[deb:fin]
    # \multirow{n}{*}{X} seul sur sa ligne : on le colle a la ligne suivante
    corps = re.sub(r"\\multirow\{\d+\}\{\*\}\{([^}]*)\}\s*\n\s*&", r"\1 &", corps)
    corps = re.sub(r"\\(cmidrule|addlinespace)(\([^)]*\))?(\[[^\]]*\])?(\{[^}]*\})?", "", corps)
    # le \\[-1pt] du face-a-face laisse son argument optionnel en tete de la ligne suivante
    lignes_brutes = [re.sub(r"^\[[^\]]*\]", "", l.strip()).strip() for l in corps.split("\\\\")]
    lignes_brutes = [l for l in lignes_brutes if l]
    entetes, lignes, en_tete = [], [], True
    for l in lignes_brutes:
        if l.startswith("\\midrule"):
            l = l[len("\\midrule"):].strip()
            if en_tete:
                en_tete = False
            if not l:
                continue
        l = l.replace("\\midrule", "")
        cellules = []
        for c in re.split(r"(?<!\\)&", l):   # & non echappe (\& est un et commercial)
            c = c.strip()
            m = re.match(r"\\multicolumn\{(\d+)\}\{[^}]*\}\{", c)
            if m:
                contenu = groupe(c, m.end() - 1)[0]
                n = int(m.group(1))
                cellules.append(latex_vers_md(contenu, macros, refs))
                cellules.extend([""] * (n - 1))
            else:
                cellules.append(latex_vers_md(c, macros, refs))
        (entetes if en_tete else lignes).append(cellules)
    return legende, entetes, lignes


def fusionner_ecarts_types(lignes):
    """Face-a-face : la ligne '± ...' sous chaque valeur est repliee dans la cellule."""
    resultat = []
    for cellules in lignes:
        if resultat and cellules[0] == "" and any(c.startswith("±") for c in cellules[1:]):
            prec = resultat[-1]
            resultat[-1] = [prec[0]] + [(a + " " + b).strip() for a, b in zip(prec[1:], cellules[1:])]
        else:
            resultat.append(cellules)
    return resultat


def entete_markdown(entetes, largeur):
    """Plusieurs lignes d'en-tete (multicolumn) -> une seule, en propageant les groupes."""
    colonnes = [[] for _ in range(largeur)]
    for ligne in entetes:
        courant = ""   # valeur d'un multicolumn, propagee sur les cellules vides qui le suivent
        for j in range(largeur):
            val = ligne[j] if j < len(ligne) else ""
            if val:
                courant = val
            elif len(entetes) > 1:
                val = courant
            if val:
                colonnes[j].append(val)
    return [" ".join(c) for c in colonnes]


def table_markdown(nom, macros, refs):
    legende, entetes, lignes = lire_table(nom, macros, refs)
    if nom == "head_to_head":
        lignes = fusionner_ecarts_types(lignes)
    largeur = max(len(l) for l in entetes + lignes)
    tete = entete_markdown(entetes, largeur)
    out = ["**Table.** " + legende, ""]
    out.append("| " + " | ".join(tete) + " |")
    out.append("|" + "|".join("---" for _ in range(largeur)) + "|")
    for cellules in lignes:
        cellules = cellules + [""] * (largeur - len(cellules))
        out.append("| " + " | ".join(c.replace("|", "\\|") for c in cellules) + " |")
    return "\n".join(out)


# --------------------------------------------------------------------------
# Figures : PDF -> PNG (pdftoppm, poppler)
# --------------------------------------------------------------------------
def rendre_figure(nom, dossier, dpi=130):
    os.makedirs(dossier, exist_ok=True)
    pdf = os.path.join(FIGURES, nom + ".pdf")
    cible = os.path.join(dossier, nom)
    subprocess.check_call(["pdftoppm", "-png", "-r", str(dpi), "-singlefile", pdf, cible])
    return nom + ".png"


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--readme", required=True, help="README.md du depot a mettre a jour")
    ap.add_argument("--figures", required=True, help="dossier des PNG dans le depot")
    ap.add_argument("--dpi", type=int, default=130)
    args = ap.parse_args()

    macros, refs = lire_macros(), lire_refs()
    rel_fig = os.path.relpath(args.figures, os.path.dirname(os.path.abspath(args.readme))).replace(os.sep, "/")

    bloc = [BEGIN,
            "## Supplementary material",
            "",
            "Everything below is the supplementary material of the paper, computed from the "
            "deposited files (the tables are also in `Amazon-M3KG_supplement.pdf` on Zenodo). "
            "Numbers are those of the deposited version.",
            ""]
    for titre, intro, tables, figures in SECTIONS:
        bloc += ["### " + titre, "", intro, ""]
        if figures:
            if len(figures) > 1:
                bloc.append("| " + " | ".join(f[1] for f in figures) + " |")
                bloc.append("|" + "|".join("---" for _ in figures) + "|")
                bloc.append("| " + " | ".join("![%s](%s/%s)" % (f[1], rel_fig, rendre_figure(f[0], args.figures, args.dpi))
                                              for f in figures) + " |")
            else:
                f = figures[0]
                bloc.append("![%s](%s/%s)" % (titre, rel_fig, rendre_figure(f[0], args.figures, args.dpi)))
            bloc.append("")
        for t in tables:
            bloc += [table_markdown(t, macros, refs), ""]
    bloc.append(END)
    texte = "\n".join(bloc)

    readme = io.open(args.readme, encoding="utf-8").read()
    if BEGIN in readme and END in readme:
        readme = readme[:readme.index(BEGIN)] + texte + readme[readme.index(END) + len(END):]
    else:
        # Insere avant la section Licence, sinon a la fin
        k = readme.find("\n## Licence")
        readme = (readme[:k] + "\n" + texte + "\n" + readme[k:]) if k >= 0 else readme.rstrip("\n") + "\n\n" + texte + "\n"
    io.open(args.readme, "w", encoding="utf-8", newline="\n").write(readme)
    print("README mis a jour :", args.readme, "(%d tables, figures dans %s)" %
          (sum(len(s[2]) for s in SECTIONS), args.figures))


if __name__ == "__main__":
    sys.exit(main())
