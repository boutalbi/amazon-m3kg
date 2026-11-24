#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Markdown -> LaTeX -> PDF, pour les documents de travail de ce projet.

Pandoc n'est pas installe sur cette machine ; TeX Live 2026 l'est. Ce script
fait la conversion dont ce document a besoin, pas une conversion generale :
titres, paragraphes, gras, italique, code en ligne, blocs de code, tableaux
GFM, listes, citations, filets.

Deux precautions qui decident du resultat :

  - les polices. DejaVu Sans Mono porte les caracteres semi-graphiques des
    schemas (└ ├ ─ │ ┬), le symbole ⊑ et les fleches ; verifie avant d'ecrire
    une ligne de ce script. En revanche ⬛ ⏱ ⛓ manquent a DejaVu : ils sont
    remplaces par des mots, ce qui se lit mieux sur papier de toute facon.

  - l'ordre des substitutions. On protege d'abord le code en ligne, on
    echappe ensuite les caracteres speciaux de LaTeX, on applique le balisage,
    et seulement a la fin les pictogrammes -- qui introduisent des
    antislashs et ne doivent donc pas repasser par l'echappement.

    python md2pdf.py entree.md sortie.pdf
"""
import os
import re
import subprocess
import sys

# Pictogrammes absents de DejaVu, ou qu'un rendu LaTeX sert mieux.
# Appliques APRES l'echappement : ils introduisent des commandes.
GLYPHES = [
    ("\u2b1b", r"\textbf{[DÉCISION]}"),      # carre noir
    ("\u23f1", r"\textbf{[durée]}"),          # chronometre
    ("\u26d3", r"\textbf{[dépend de]}"),      # chaine
    ("\u26a0", r"\textbf{[attention]}"),      # panneau
    ("\u2192", r"$\rightarrow$"),
    ("\u2291", r"$\sqsubseteq$"),
    ("\u00b7", r"\textperiodcentered{}"),
    ("\u00d7", r"$\times$"),
]

# Dans un bloc de code, rien n'est interprete : une commande LaTeX s'y
# afficherait telle quelle. Les pictogrammes absents de DejaVu Sans Mono y
# sont donc remplaces par du texte ASCII, pas par du balisage. Sans cette
# table, un ⛓ ecrit dans un schema sortait en caractere manquant.
GLYPHES_CODE = [("⬛", "[DECISION]"), ("⏱", "[duree]"),
                ("⛓", "<-"), ("⚠", "[!]")]

SPECIAUX = [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"),
            ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("{", r"\{"),
            ("}", r"\}"), ("~", r"\textasciitilde{}"),
            ("^", r"\textasciicircum{}")]

PREAMBULE = r"""\documentclass[11pt,a4paper]{article}
\usepackage{fontspec}
\usepackage[french]{babel}
\usepackage[margin=2.2cm]{geometry}
\usepackage{tabularx}
\usepackage{booktabs}
\usepackage{array}
\usepackage{framed}
\usepackage{fancyvrb}
\usepackage{enumitem}
\usepackage[hidelinks,bookmarks=true,bookmarksopen=true]{hyperref}

\setmainfont{DejaVu Serif}[Scale=0.92]
\setsansfont{DejaVu Sans}[Scale=0.92]
\setmonofont{DejaVu Sans Mono}[Scale=0.80]

% colonnes de largeur ponderee : une colonne « relation » n'a pas besoin de
% la meme place qu'une colonne de commentaire.
\newcolumntype{Y}[1]{>{\hsize=#1\hsize\linewidth=\hsize\raggedright\arraybackslash}X}
\newcolumntype{Z}[1]{>{\hsize=#1\hsize\linewidth=\hsize\raggedleft\arraybackslash}X}

\setlength{\parindent}{0pt}
\setlength{\parskip}{0.55em}
\setlist{nosep,leftmargin=1.4em,topsep=0.3em}
\renewcommand{\arraystretch}{1.25}
\sloppy
\emergencystretch=2em

\DefineVerbatimEnvironment{Code}{Verbatim}
  {fontsize=\small,frame=leftline,framerule=0.8pt,rulecolor=\color{black},
   framesep=8pt,xleftmargin=6pt,baselinestretch=0.95}
\usepackage{color}

\titleformat\relax
"""


def echappe(s):
    for a, b in SPECIAUX:
        s = s.replace(a, b)
    return s


def glyphes(s):
    for a, b in GLYPHES:
        s = s.replace(a, b)
    return s


def inline(s):
    """Un fragment de texte Markdown -> LaTeX."""
    codes = []

    def garde(m):
        codes.append(m.group(1))
        return "\x00%d\x00" % (len(codes) - 1)

    s = re.sub(r"`([^`]+)`", garde, s)
    # liens [texte](url) : poses avant l'echappement, restitues apres
    liens = []

    def garde_lien(m):
        liens.append((m.group(1), m.group(2)))
        return "\x01%d\x01" % (len(liens) - 1)

    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", garde_lien, s)

    s = echappe(s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\\textbf{\1}", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\\emph{\1}", s)
    s = glyphes(s)

    for i, (txt, url) in enumerate(liens):
        txt = glyphes(echappe(txt))
        s = s.replace("\x01%d\x01" % i,
                      r"\href{%s}{%s}" % (url.replace("%", r"\%"), txt))
    for i, c in enumerate(codes):
        s = s.replace("\x00%d\x00" % i, mono(c))
    return s


def mono(c):
    r"""Code en ligne. Un identifiant comme owl:equivalentProperty ou
    prepare\_zenodo.py:191 est un seul mot insecable pour TeX : il deborde de
    la marge, et dans une cellule de tableau il deborde du tableau. On ouvre
    donc des points de coupure apres les separateurs d'identifiant."""
    t = glyphes(echappe(c))
    # Jamais de coupure en tete d'identifiant (« .report.json » ne doit pas
    # se fendre apres le point initial), et apres « : » seulement quand ce
    # qui suit est assez long pour que la coupure serve : on veut couper
    # owl:equivalentProperty, pas rdfs:range.
    t = re.sub(r"(?<=\w)(\\_|/|\.|-)(?=\w)", r"\1\\allowbreak{}", t)
    t = re.sub(r"(?<=\w):(?=\w{12,})", r":\\allowbreak{}", t)
    return r"\texttt{%s}" % t


def poids(colonnes, n):
    """Largeurs proportionnelles au contenu le plus long de chaque colonne,
    bornees pour qu'une colonne ne disparaisse jamais, puis normalisees pour
    que la somme vaille le nombre de colonnes -- ce qu'exige tabularx."""
    longueurs = [max(1, max(len(c) for c in col)) for col in colonnes]
    total = float(sum(longueurs))
    w = [max(0.45, min(2.4, (l / total) * n)) for l in longueurs]
    f = n / sum(w)
    return [x * f for x in w]


def tableau(lignes):
    """Tableau GFM -> tabularx."""
    def cellules(l):
        l = l.strip()
        if l.startswith("|"):
            l = l[1:]
        if l.endswith("|"):
            l = l[:-1]
        return [c.strip() for c in l.split("|")]

    entete = cellules(lignes[0])
    aligns = cellules(lignes[1])
    corps = [cellules(l) for l in lignes[2:]]
    n = len(entete)
    corps = [c + [""] * (n - len(c)) for c in corps if any(x for x in c)]

    colonnes = [[entete[i]] + [c[i] for c in corps] for i in range(n)]
    w = poids(colonnes, n)
    spec = "".join(("Z{%.2f}" if aligns[i].endswith(":")
                    and not aligns[i].startswith(":") else "Y{%.2f}") % w[i]
                   for i in range(n))

    t = [r"\begin{center}\small",
         r"\begin{tabularx}{\textwidth}{%s}" % spec, r"\toprule",
         " & ".join(r"\textbf{%s}" % inline(c) for c in entete) + r" \\",
         r"\midrule"]
    for c in corps:
        t.append(" & ".join(inline(x) for x in c) + r" \\")
    t += [r"\bottomrule", r"\end{tabularx}", r"\end{center}"]
    return t


def convertis(md):
    lignes = md.split("\n")
    out, i = [], 0
    titre = None
    liste_ouverte = False
    citation = False

    def ferme_liste():
        nonlocal liste_ouverte
        if liste_ouverte:
            out.append(r"\end{%s}" % liste_ouverte)
            liste_ouverte = False

    def ferme_citation():
        nonlocal citation
        if citation:
            out.append(r"\end{leftbar}")
            citation = False

    while i < len(lignes):
        l = lignes[i]
        nu = l.strip()

        # --- bloc de code -------------------------------------------------
        if nu.startswith("```"):
            ferme_liste(); ferme_citation()
            i += 1
            bloc = []
            while i < len(lignes) and not lignes[i].strip().startswith("```"):
                bloc.append(lignes[i])
                i += 1
            i += 1
            out.append(r"\begin{Code}")
            for b in bloc:
                for a, r in GLYPHES_CODE:
                    b = b.replace(a, r)
                out.append(b)
            out.append(r"\end{Code}")
            continue

        # --- tableau --------------------------------------------------------
        if (nu.startswith("|") and i + 1 < len(lignes)
                and re.match(r"^\|[\s:|-]+\|$", lignes[i + 1].strip())):
            ferme_liste(); ferme_citation()
            bloc = []
            while i < len(lignes) and lignes[i].strip().startswith("|"):
                bloc.append(lignes[i])
                i += 1
            out.extend(tableau(bloc))
            continue

        # --- titres ---------------------------------------------------------
        m = re.match(r"^(#{1,4})\s+(.*)$", nu)
        if m:
            ferme_liste(); ferme_citation()
            niveau, texte = len(m.group(1)), inline(m.group(2))
            if niveau == 1 and titre is None:
                titre = texte
            else:
                cmd = {2: "section", 3: "subsection", 4: "subsubsection"}
                out.append("\\%s*{%s}" % (cmd.get(niveau, "subsubsection"),
                                          texte))
                out.append(r"\addcontentsline{toc}{%s}{%s}"
                           % (cmd.get(niveau, "subsubsection"), texte))
            i += 1
            continue

        # --- filet ----------------------------------------------------------
        if re.match(r"^-{3,}$", nu):
            ferme_liste(); ferme_citation()
            out.append(r"\par\medskip\hrule\medskip")
            i += 1
            continue

        # --- citation -------------------------------------------------------
        # Les lignes d'un meme paragraphe sont RECOLLEES avant traitement :
        # un **gras** coupe par un retour a la ligne ne serait pas reconnu
        # autrement, et le Markdown de ce projet est justifie a 76 colonnes.
        if nu.startswith(">"):
            ferme_liste()
            if not citation:
                out.append(r"\begin{leftbar}")
                citation = True
            bloc = []
            while i < len(lignes) and lignes[i].strip().startswith(">"):
                bloc.append(lignes[i].strip()[1:].strip())
                i += 1
            out.append(inline(" ".join(x for x in bloc if x)))
            continue
        ferme_citation()

        # --- listes, a puces et numerotees ----------------------------------
        PUCE = r"^[-*]\s+"
        NUM = r"^\d+\.\s+"
        marque = (PUCE if re.match(PUCE, nu)
                  else NUM if re.match(NUM, nu) else None)
        if marque:
            voulue = "itemize" if marque == PUCE else "enumerate"
            if liste_ouverte and liste_ouverte != voulue:
                ferme_liste()
            if not liste_ouverte:
                out.append(r"\begin{%s}" % voulue)
                liste_ouverte = voulue
            item = [re.sub(marque, "", nu)]
            i += 1
            while (i < len(lignes) and lignes[i].strip()
                   and not re.match(PUCE, lignes[i].strip())
                   and not re.match(NUM, lignes[i].strip())
                   and not lignes[i].strip().startswith(("#", "|", "```", ">"))
                   and lignes[i].startswith(" ")):
                item.append(lignes[i].strip())
                i += 1
            out.append(r"\item " + inline(" ".join(item)))
            continue
        ferme_liste()

        # --- paragraphe -------------------------------------------------------
        if not nu:
            out.append("")
            i += 1
            continue
        para = []
        while (i < len(lignes) and lignes[i].strip()
               and not lignes[i].strip().startswith(("#", "|", "```", ">", "- ", "* "))
               and not re.match(r"^\d+\.\s+", lignes[i].strip())
               and not re.match(r"^-{3,}$", lignes[i].strip())):
            para.append(lignes[i].strip())
            i += 1
        if not para:                 # garde-fou : jamais de boucle infinie
            out.append(inline(nu))
            i += 1
            continue
        out.append(inline(" ".join(para)))

    ferme_liste(); ferme_citation()
    return titre, "\n".join(out)


def main():
    if len(sys.argv) < 3:
        sys.exit("usage: md2pdf.py entree.md sortie.pdf")
    src, dst = sys.argv[1], os.path.abspath(sys.argv[2])
    md = open(src, encoding="utf-8").read()
    titre, corps = convertis(md)

    tex = PREAMBULE.replace("\\titleformat\\relax", "")
    tex += "\n\\begin{document}\n"
    if titre:
        tex += (r"\begin{center}{\LARGE\sffamily\bfseries %s}\end{center}"
                % titre) + "\n\\medskip\n"
    tex += corps + "\n\\end{document}\n"

    travail = os.path.join(os.path.dirname(dst) or ".", "_md2pdf")
    os.makedirs(travail, exist_ok=True)
    base = os.path.splitext(os.path.basename(dst))[0]
    chemin = os.path.join(travail, base + ".tex")
    open(chemin, "w", encoding="utf-8").write(tex)

    for passe in (1, 2):                    # deux passes : table des matieres
        r = subprocess.run(["xelatex", "-interaction=nonstopmode",
                            "-halt-on-error", base + ".tex"],
                           cwd=travail, capture_output=True, text=True,
                           errors="replace")
        if r.returncode != 0:
            journal = os.path.join(travail, base + ".log")
            sortie = open(journal, encoding="utf-8",
                          errors="replace").read() if os.path.exists(journal) else r.stdout
            erreurs = [l for l in sortie.split("\n") if l.startswith("!")]
            print("echec xelatex (passe %d) :" % passe)
            print("\n".join(erreurs[:10]) or sortie[-2000:])
            return 1

    produit = os.path.join(travail, base + ".pdf")
    os.replace(produit, dst)
    journal = open(os.path.join(travail, base + ".log"), encoding="utf-8",
                   errors="replace").read()
    manquants = sorted(set(re.findall(r"Missing character: There is no (.) ",
                                      journal)))
    print("ecrit : %s" % dst)
    # La console Windows est en cp1252 : afficher les caracteres manquants
    # tels quels faisait planter le script APRES avoir produit le PDF, ce qui
    # ressemblait a un echec alors que le fichier etait bon. On les donne donc
    # par leur point de code.
    if manquants:
        print("caracteres manquants : %s"
              % ", ".join("U+%04X" % ord(c) for c in manquants))
    else:
        print("caracteres manquants : aucun")
    return 0


if __name__ == "__main__":
    sys.exit(main())
