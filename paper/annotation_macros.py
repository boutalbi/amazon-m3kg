# -*- coding: utf-8 -*-
r"""Macros et tableau de la validation humaine, depuis data/annotation_sheet.csv.

ECRIT        tables/annotation_numbers.tex   (les macros, a charger en preambule)
             tables/annotation.tex           (le tableau par strate)
N'ECRIT PAS  tables/numbers.tex -- pour que la version longue du papier
             (main.tex) reste rigoureusement inchangee. Seul main_reduit.tex
             charge ces deux fichiers.

LA FICHE. Deux annotateurs externes, qui n'ont pas construit la chaine, ont
juge 540 decisions tirees en neuf strates de 60, une question par strate, avec
trois reponses possibles : correct, incorrect, incertain. << incertain >> est
offert expres, pour qu'un annotateur n'ait jamais a deviner ; son taux est
une mesure en soi, celle de ce que la fiche permet de verifier.

DEUX BLOCS JAMAIS MELANGES. Les strates ne posent pas la meme sorte de
question. Cinq portent sur une decision de vocabulaire, qu'on tranche en
regardant les deux ecritures ; quatre portent sur un produit, qu'il faut
confronter a sa fiche. Agreger les neuf donnerait un chiffre qui ne veut
rien dire, donc on ne le calcule pas.

LA STRATE personnes EST RAPPORTEE A PART, et ce n'est pas un rejet. Sa
question demandait si le nom est bien forme ET bien celui du produit, alors
que le seul contexte fourni est le titre, qui ne nomme l'auteur ou l'acteur
que 2 fois sur 60. Un annotateur a repondu incertain 57 fois, ce qui est
juste ; l'autre a juge la seule moitie verifiable. Ils ont repondu a deux
questions differentes, donc aucun coefficient d'accord n'a de sens ici, et le
module n'en calcule pas.

LE KAPPA EST PIEGEUX SUR CES DONNEES. Quand les deux annotateurs repondent
presque toujours la meme chose, l'accord attendu par hasard rejoint l'accord
observe et le kappa s'effondre sans que personne se soit contredit : la strate
plural affiche 95 % d'accord pour un kappa nul, et subsomption 100 % d'accord
pour un kappa non defini (une seule categorie employee). Le tableau donne donc
toujours l'accord brut a cote, et la prose le dit.

    python annotation_macros.py
"""
import collections
import csv
import io
import os

RACINE = os.path.dirname(os.path.abspath(__file__))
FICHE = os.path.join(RACINE, "data", "annotation_sheet.csv")
CHIFFRES = os.path.join(RACINE, "tables", "annotation_numbers.tex")
TABLEAU = os.path.join(RACINE, "tables", "annotation.tex")

VALIDES = ("correct", "incorrect", "incertain")

# Fautes de frappe relevees dans la fiche et arbitrees par l'auteur le
# 08/12/2026. Une seule subsiste apres sa passe de correction. On la corrige
# nommement plutot que par rapprochement approximatif, pour que la correction
# soit lisible et revocable.
CORRECTIONS = {
    ("309", "verdict_B"): ("incerbein", "incertain"),
}

# Les cinq strates qui tranchent une decision de vocabulaire : on y compare
# deux ecritures, sans avoir besoin du produit.
BLOC_VOCABULAIRE = ("canon", "plural", "weaksplit", "subsomption", "roles")
# Les trois strates qui confrontent une valeur a un produit. personnes en est
# exclue : voir l'en-tete.
BLOC_PRODUIT = ("lexiques", "mesures", "tables")
A_PART = "personnes"

ORDRE = BLOC_VOCABULAIRE[:1] + ("plural", "weaksplit", "subsomption", "roles",
                                "lexiques", "mesures", "tables", A_PART)

# Intitule court de chaque strate pour le tableau, en anglais comme le papier.
INTITULE = {
    "canon": "Two spellings denote the same thing",
    "plural": "Singular and plural denote the same thing",
    "weaksplit": "The field held several values, split correctly",
    "subsomption": "The contributor is already given more precisely",
    "roles": "The role was correctly stripped from the name",
    "lexiques": "The type is the product's, judged on its title",
    "mesures": "The quantity class is the right one",
    "tables": "The normalised value is right for this product",
    "personnes": "The person name is well formed and the product's",
}


def net(v):
    return (v or "").strip().lower()


def lire():
    lignes = list(csv.DictReader(io.open(FICHE, encoding="utf-8-sig"), delimiter=";"))
    corrigees = 0
    for l in lignes:
        for (ident, col), (avant, apres) in CORRECTIONS.items():
            if l["id"] == ident and net(l[col]) == avant:
                l[col] = apres
                corrigees += 1
    return lignes, corrigees


def paires(lignes):
    """Les couples (A, B) dont les deux verdicts sont dans les trois valeurs."""
    out = []
    for l in lignes:
        a, b = net(l["verdict_A"]), net(l["verdict_B"])
        if a in VALIDES and b in VALIDES:
            out.append((a, b))
    return out


def accord(p):
    """Accord brut, accord attendu, kappa de Cohen. kappa None si degenere."""
    n = len(p)
    A = [a for a, _ in p]
    B = [b for _, b in p]
    cats = sorted(set(A) | set(B))
    obs = sum(1 for a, b in p if a == b) / float(n)
    ca, cb = collections.Counter(A), collections.Counter(B)
    att = sum((ca[c] / float(n)) * (cb[c] / float(n)) for c in cats)
    k = None if att >= 1.0 else (obs - att) / (1.0 - att)
    return obs, att, k


def tranchees(p):
    """Les couples ou aucun des deux n'a repondu incertain."""
    return [(a, b) for a, b in p if a != "incertain" and b != "incertain"]


def valide(p):
    """Part des couples tranches ou les deux ont repondu correct."""
    t = tranchees(p)
    if not t:
        return None, 0
    return 100.0 * sum(1 for a, b in t if a == "correct" and b == "correct") / len(t), len(t)


def pct(x):
    return ("%.1f" % x).replace(".0", "") if abs(x - round(x)) < 0.05 else "%.1f" % x


def main():
    lignes, corrigees = lire()
    par = {}
    for l in lignes:
        par.setdefault(net(l["strate"]), []).append(l)

    m = []  # les macros

    def mac(nom, val):
        m.append("\\newcommand{\\%s}{%s}" % (nom, val))

    mac("annotLignes", "\\num{%d}" % len(lignes))
    mac("annotStrates", "%d" % len(par))
    mac("annotParStrate", "%d" % min(len(g) for g in par.values()))
    mac("annotJuges", "two")
    mac("annotCorrigees", "%d" % corrigees)

    # --- les deux blocs
    for cle, strates in (("Voc", BLOC_VOCABULAIRE), ("Prod", BLOC_PRODUIT)):
        p = []
        for s in strates:
            p += paires(par[s])
        obs, att, k = accord(p)
        v, nt = valide(p)
        A = [a for a, _ in p]
        B = [b for _, b in p]
        mac("annot%sN" % cle, "\\num{%d}" % len(p))
        mac("annot%sStrates" % cle, {5: "Five", 3: "Three"}.get(len(strates), "%d" % len(strates)))
        mac("annot%sAccord" % cle, pct(100 * obs))
        mac("annot%sKappa" % cle, "%.2f" % k)
        mac("annot%sTranchees" % cle, "\\num{%d}" % nt)
        mac("annot%sValide" % cle, pct(v))
        mac("annot%sIncertainA" % cle, pct(100.0 * A.count("incertain") / len(A)))
        mac("annot%sIncertainB" % cle, pct(100.0 * B.count("incertain") / len(B)))

    # --- la strate rapportee a part
    P = par[A_PART]
    pp = paires(P)
    A = [a for a, _ in pp]
    B = [b for _, b in pp]
    dans_titre = sum(1 for l in P
                     if net(l["propose"]) and net(l["propose"]) in net(l["contexte"]))
    rel = collections.Counter(l["relation"] for l in P)
    mac("annotPersN", "%d" % len(P))
    mac("annotPersDansTitre", "%d" % dans_titre)
    mac("annotPersIncertainA", "%d" % A.count("incertain"))
    mac("annotPersCorrectB", "%d" % B.count("correct"))
    mac("annotPersRelations", ", ".join(
        "\\texttt{%s} (%d)" % (r, n) for r, n in rel.most_common()))
    mac("annotPersRelPrincipale", "\\texttt{%s}" % rel.most_common(1)[0][0])

    # --- le detail par strate, pour le tableau
    rangs = []
    for s in ORDRE:
        p = paires(par[s])
        obs, att, k = accord(p)
        v, nt = valide(p)
        A = [a for a, _ in p]
        B = [b for _, b in p]
        rangs.append(dict(
            strate=s, n=len(p), intitule=INTITULE[s],
            a=(A.count("correct"), A.count("incorrect"), A.count("incertain")),
            b=(B.count("correct"), B.count("incorrect"), B.count("incertain")),
            accord=100 * obs, kappa=k, valide=v, nt=nt))

    io.open(CHIFFRES, "w", encoding="utf-8").write(
        "% GENERE PAR paper/annotation_macros.py -- NE PAS EDITER A LA MAIN\n"
        + "\n".join(m) + "\n")

    t = ["% GENERE PAR paper/annotation_macros.py -- NE PAS EDITER A LA MAIN",
         "\\begin{table}[tb]", "\\centering",
         "\\caption{Human validation, \\annotParStrate{} decisions per stratum, "
         "judged independently by \\annotJuges{} annotators who did not build the "
         "pipeline. \\textbf{A} and \\textbf{B} give each annotator's counts as "
         "correct\\,/\\,incorrect\\,/\\,unsure; \\textbf{Agr.} is raw agreement and "
         "$\\kappa$ Cohen's. We print both because $\\kappa$ collapses when one "
         "answer dominates, which is the case here: it is nil on \\emph{plural} at "
         "\\annotStratePluralAccord\\,\\% agreement and undefined on "
         "\\emph{subsumption}, where a single category was used. \\textbf{Endorsed} "
         "is the share of pairs both annotators resolved on which both answered "
         "correct, with that count. The last row is reported apart and carries no "
         "coefficient: see the text.}",
         "\\label{tab:annotation}", "\\footnotesize",
         "\\begin{tabular}{llrccrc}", "\\toprule",
         "Stratum & Question & $n$ & A & B & Agr. & Endorsed \\\\", "\\midrule"]
    for r in rangs:
        if r["strate"] == A_PART:
            t.append("\\midrule")
        nom = r["strate"].replace("weaksplit", "weak split").replace(
            "subsomption", "subsumption").replace("roles", "roles").replace(
            "lexiques", "lexicons").replace("mesures", "measures").replace(
            "tables", "tables").replace("personnes", "persons")
        if r["strate"] == A_PART:
            t.append("\\emph{%s} & %s & %d & %d/%d/%d & %d/%d/%d & "
                     "\\multicolumn{2}{c}{\\emph{reported apart}} \\\\"
                     % (nom, r["intitule"], r["n"],
                        r["a"][0], r["a"][1], r["a"][2],
                        r["b"][0], r["b"][1], r["b"][2]))
        else:
            k = "n/a" if r["kappa"] is None else "%.2f" % r["kappa"]
            t.append("%s & %s & %d & %d/%d/%d & %d/%d/%d & %s\\,\\%% ($\\kappa$ %s) "
                     "& %s\\,\\%% (%d) \\\\"
                     % (nom, r["intitule"], r["n"],
                        r["a"][0], r["a"][1], r["a"][2],
                        r["b"][0], r["b"][1], r["b"][2],
                        pct(r["accord"]), k, pct(r["valide"]), r["nt"]))
    t += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    io.open(TABLEAU, "w", encoding="utf-8").write("\n".join(t) + "\n")

    # la legende cite l'accord de plural : il lui faut sa macro
    pl = [r for r in rangs if r["strate"] == "plural"][0]
    sup = "\\newcommand{\\annotStratePluralAccord}{%s}" % pct(pl["accord"])
    with io.open(CHIFFRES, "a", encoding="utf-8") as fh:
        fh.write(sup + "\n")

    print("ecrit %s (%d macros)" % (os.path.basename(CHIFFRES), len(m) + 1))
    print("ecrit %s (%d strates)" % (os.path.basename(TABLEAU), len(rangs)))
    print("corrections appliquees :", corrigees)
    print()
    for r in rangs:
        k = "n/a  " if r["kappa"] is None else "%.3f" % r["kappa"]
        print("  %-12s n=%-3d A %2d/%2d/%2d  B %2d/%2d/%2d  accord %5.1f%%  kappa %s  "
              "valide %s"
              % (r["strate"], r["n"], r["a"][0], r["a"][1], r["a"][2],
                 r["b"][0], r["b"][1], r["b"][2], r["accord"], k,
                 ("%5.1f%% sur %d" % (r["valide"], r["nt"])) if r["valide"] is not None else "n/a"))


if __name__ == "__main__":
    main()
