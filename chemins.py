#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Ou se trouvent les depots et dossiers voisins dont ce depot a besoin.

Le projet est eclate sur quatre emplacements : ce depot (l'article et la
construction du KG), le depot des experiences RecBole, les resultats
inter-domaines, et les journaux TensorRec. Ils se renvoyaient l'un a l'autre
par chemin absolu ecrit en dur, ce qui rendait le projet non deplacable : une
copie sur un autre disque continuait de lire l'original en silence.

Chaque chemin se resout dans cet ordre, et le premier qui existe gagne :

  1. la variable d'environnement, si elle est posee -- et si elle designe un
     dossier inexistant, c'est une erreur, pas un repli silencieux ;
  2. un voisin de ce depot, c'est-a-dire un dossier frere ou un sous-dossier :
     c'est ce qui rend une copie complete autonome, sans rien a configurer ;
  3. le chemin historique de la machine d'origine, pour que rien ne casse la
     ou le projet a ete construit.

Les noms de variables sont ceux que prepare_repo.sh emploie deja pour le
depot public : M3KG_DATA, M3KG_AMAZONKG, M3KG_EXP. Les deux autres suivent la
meme convention.

Pour savoir ce qui est resolu et comment, sans rien lancer :

    python chemins.py
"""
import io
import os
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(RACINE)

# Les chemins de la machine sur laquelle le jeu a ete construit. Ils ne sont
# pas une valeur par defaut souhaitable : ils sont le dernier recours, pour
# que le depot d'origine continue de fonctionner sans variable posee.
HISTORIQUE = {
    "M3KG_EXP": r"C:/Users/Bouta/PycharmProjects/M3KG_vs_AmazonKG",
    "M3KG_DATA": r"C:/Users/Bouta/Downloads",
    "M3KG_AMAZONKG": r"C:/Users/Bouta/Downloads/grail_project/data_amazonkg",
    "M3KG_CROSSDOMAIN": r"C:/Users/Bouta/PycharmProjects/amazon-m3kg/experiments/cross_domain",
    "M3KG_TENSORREC": r"C:/Users/Bouta/PycharmProjects/TensorRec/log",
}

# Les voisins, essayes dans l'ordre. Relatifs a ce depot ou a son parent, pour
# qu'une copie de l'ensemble -- depots freres sous un meme dossier -- se
# resolve d'elle-meme.
VOISINS = {
    "M3KG_EXP": [os.path.join(PARENT, "M3KG_vs_AmazonKG")],
    "M3KG_DATA": [os.path.join(RACINE, "data")],
    "M3KG_AMAZONKG": [os.path.join(RACINE, "data", "amazonkg"),
                      os.path.join(PARENT, "externes", "amazonkg")],
    "M3KG_CROSSDOMAIN": [os.path.join(PARENT, "externes", "cross_domain")],
    "M3KG_TENSORREC": [os.path.join(PARENT, "externes", "tensorrec_log")],
}

QUOI = {
    "M3KG_EXP": u"le depot des experiences RecBole (run_all.py, results/, datasets/)",
    "M3KG_DATA": u"les metadonnees brutes Amazon (meta_<CAT>.jsonl.gz)",
    "M3KG_AMAZONKG": u"Amazon-KG v2.0, pour la comparaison tete-a-tete",
    "M3KG_CROSSDOMAIN": u"les resultats inter-domaines",
    "M3KG_TENSORREC": u"les journaux TensorRec",
}


def _normalise(chemin):
    return os.path.abspath(chemin).replace("\\", "/")


def resoudre(variable, strict=True):
    """Le dossier designe par `variable`, selon l'ordre decrit en tete.

    strict=True leve une erreur nommant la variable si rien n'est trouve ;
    c'est ce qu'il faut quand le script ne peut rien faire sans. strict=False
    rend le chemin historique meme absent, pour les scripts qui echoueront
    plus loin sur un fichier precis, avec un message plus parlant.
    """
    pose = os.environ.get(variable)
    if pose:
        if os.path.isdir(pose):
            return _normalise(pose)
        raise SystemExit(
            "%s est posee a %s, qui n'existe pas.\n"
            "Corrigez la variable, ou retirez-la pour laisser la resolution "
            "automatique chercher %s." % (variable, pose, QUOI.get(variable, variable)))
    for candidat in VOISINS.get(variable, []):
        if os.path.isdir(candidat):
            return _normalise(candidat)
    hist = HISTORIQUE.get(variable)
    if hist and os.path.isdir(hist):
        return _normalise(hist)
    if strict:
        raise SystemExit(
            "introuvable : %s.\n"
            "Essayes dans l'ordre :\n  %s\nPosez %s pour le dire explicitement :\n"
            "  set %s=D:\\chemin\\vers\\le\\dossier"
            % (QUOI.get(variable, variable),
               "\n  ".join(VOISINS.get(variable, []) + ([hist] if hist else [])),
               variable, variable))
    return _normalise(hist) if hist else None


def origine(variable):
    """D'ou vient la resolution : la variable, un voisin, ou l'historique."""
    if os.environ.get(variable):
        return u"variable d'environnement"
    for candidat in VOISINS.get(variable, []):
        if os.path.isdir(candidat):
            return u"voisin du depot"
    hist = HISTORIQUE.get(variable)
    if hist and os.path.isdir(hist):
        return u"chemin historique"
    return u"introuvable"


# --- les raccourcis que les scripts emploient --------------------------------

def experiences(strict=True):
    """La racine du depot des experiences RecBole."""
    return resoudre("M3KG_EXP", strict)


def resultats_exp(strict=True):
    """Les .json d'executions : <experiences>/results."""
    return os.path.join(experiences(strict), "results").replace("\\", "/")


def jeux_exp(strict=True):
    """Les jeux RecBole : <experiences>/datasets."""
    return os.path.join(experiences(strict), "datasets").replace("\\", "/")


def donnees(strict=False):
    """Les metadonnees brutes Amazon. Non strict : elles ont ete supprimees."""
    return resoudre("M3KG_DATA", strict)


def amazonkg(strict=False):
    """Amazon-KG v2.0."""
    return resoudre("M3KG_AMAZONKG", strict)


def cross_domain(strict=True):
    """Les resultats inter-domaines."""
    return resoudre("M3KG_CROSSDOMAIN", strict)


def tensorrec_log(strict=True):
    """Les journaux TensorRec."""
    return resoudre("M3KG_TENSORREC", strict)


def rapport():
    """Ce qui est resolu, d'ou, et si c'est present. Pour diagnostiquer."""
    lignes = [u"depot courant : %s" % _normalise(RACINE), u""]
    large = max(len(v) for v in HISTORIQUE)
    for variable in sorted(HISTORIQUE):
        try:
            valeur = resoudre(variable, strict=False)
        except SystemExit as exc:
            valeur, etat = None, u"ERREUR : %s" % exc
        else:
            etat = u"present" if valeur and os.path.isdir(valeur) else u"ABSENT"
        lignes.append(u"%-*s  %s" % (large, variable, QUOI[variable]))
        lignes.append(u"%-*s  -> %s" % (large, u"", valeur or u"(rien)"))
        lignes.append(u"%-*s     %s, %s" % (large, u"", origine(variable), etat))
        lignes.append(u"")
    return u"\n".join(lignes)


if __name__ == "__main__":
    texte = rapport()
    try:
        print(texte)
    except UnicodeEncodeError:
        print(texte.encode("ascii", "replace").decode("ascii"))
    sys.exit(0)
