#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fabrique configs/rules/music_rules.json : les lexiques d'extraction des
titres pour Digital_Music et CDs_and_Vinyl.

Diagnostic de depart, mesure sur les sorties reelles de Digital_Music :
  hasGenre couvre 0,3 % des produits (225 triplets sur 70 530)
  aucun attribut de format n'existe
  hasArtist couvre 67,2 % des produits alors que 94,0 % ont une source

Les termes viennent des frequences reelles de 70 537 titres. Les formats y
dominent -- 'cd' apparait dans 14,4 % des titres, 'lp' et 'vinyl' dans 6 % --
les genres sont plus minces mais restent vingt fois ce que la fiche fournit.

TROIS RELATIONS PLUTOT QU'UNE. La demande groupait 'CD, LIVE, Vinyl' sous un
meme attribut 'type'. Les separer n'est pas un raffinement gratuit : un CD
enregistre en concert est les deux a la fois, et melanger le support physique
et la nature de l'enregistrement sous un seul nom de relation est exactement
le defaut que nous reprochons a Amazon-KG, ou une relation 'subject' unique
porte l'auteur, le genre, le lieu et l'annee. On distingue donc :
  hasMediaFormat   le support        CD, Vinyl, Cassette, Digital, DVD
  hasReleaseType   la nature         Live, Compilation, Remix, Single, EP
  hasGenre         le style musical  Jazz, Rock, K-Pop, Classical
  hasEra           la decennie       1970s, 1980s
"""
import io
import json
import os

RACINE = os.path.dirname(os.path.abspath(__file__))
CHEMIN = os.path.join(RACINE, "configs", "rules", "music_rules.json")

# --- genres ------------------------------------------------------------------
# 'house' et 'dance' seuls sont ECARTES : dans ces titres ils appartiennent
# neuf fois sur dix a autre chose ('Jungle House', 'Dance With Me'). Seules
# leurs formes qualifiees sont retenues.
GENRES = {
    "jazz": "Jazz", "smooth jazz": "Jazz", "jazz fusion": "Jazz",
    "bebop": "Jazz", "big band": "Jazz", "swing": "Jazz",
    "rock": "Rock", "hard rock": "Rock", "classic rock": "Rock",
    "punk": "Punk", "punk rock": "Punk", "indie rock": "Indie",
    "indie": "Indie", "alternative rock": "Alternative",
    "grunge": "Rock", "psychedelic": "Psychedelic Rock",
    "metal": "Metal", "heavy metal": "Metal", "death metal": "Metal",
    "black metal": "Metal", "thrash": "Metal",
    "pop": "Pop", "k-pop": "K-Pop", "kpop": "K-Pop", "j-pop": "J-Pop",
    "britpop": "Pop", "synth pop": "Synth-Pop", "synthpop": "Synth-Pop",
    "hip hop": "Hip-Hop", "hip-hop": "Hip-Hop", "rap": "Hip-Hop",
    "r&b": "R&B", "rhythm and blues": "R&B", "soul": "Soul",
    "motown": "Soul", "funk": "Funk", "disco": "Disco",
    "blues": "Blues", "delta blues": "Blues", "country": "Country",
    "bluegrass": "Bluegrass", "americana": "Country",
    "folk": "Folk", "singer songwriter": "Folk",
    "classical": "Classical", "opera": "Opera", "symphony": "Classical",
    "concerto": "Classical", "sonata": "Classical", "philharmonic": "Classical",
    "orchestra": "Classical", "orchestral": "Classical", "chamber music": "Classical",
    "baroque": "Classical", "choral": "Classical", "requiem": "Classical",
    "gospel": "Gospel", "spiritual": "Gospel", "worship": "Gospel",
    "reggae": "Reggae", "ska": "Ska", "dub": "Reggae",
    "latin": "Latin", "salsa": "Latin", "bossa nova": "Latin",
    "tango": "Latin", "flamenco": "Flamenco", "mariachi": "Latin",
    "electronic": "Electronic", "techno": "Techno", "trance": "Trance",
    "house music": "House", "deep house": "House", "tech house": "House",
    "drum & bass": "Drum & Bass", "drum and bass": "Drum & Bass",
    "dubstep": "Dubstep", "ambient": "Ambient", "new age": "New Age",
    "dance music": "Dance", "eurodance": "Dance", "edm": "Electronic",
    "soundtrack": "Soundtrack", "original score": "Soundtrack",
    "musical": "Musical", "broadway": "Musical",
    "christmas": "Christmas", "holiday": "Christmas", "noel": "Christmas",
    "world music": "World", "celtic": "Celtic", "afrobeat": "Afrobeat",
    "instrumental": "Instrumental", "acoustic": "Acoustic",
    "a cappella": "A Cappella", "acapella": "A Cappella",
    "meditation": "Meditation", "relaxation": "Meditation",
    "children's music": "Children's Music", "lullaby": "Children's Music",
    "karaoke": "Karaoke", "spoken word": "Spoken Word",
    "audiobook": "Spoken Word",
}

# --- support physique --------------------------------------------------------
MEDIA = {
    "cd": "CD", "cds": "CD", "audio cd": "CD", "compact disc": "CD",
    "sacd": "SACD", "hdcd": "CD", "enhanced cd": "CD",
    "vinyl": "Vinyl", "lp": "Vinyl", "lps": "Vinyl", "12 inch": "Vinyl",
    "45 rpm": "Vinyl", "33 rpm": "Vinyl", "78 rpm": "Vinyl",
    "7 inch": "Vinyl", "record": "Vinyl", "records": "Vinyl",
    "cassette": "Cassette", "audio cassette": "Cassette", "tape": "Cassette",
    "dvd": "DVD", "dvd audio": "DVD", "blu-ray": "Blu-ray", "bluray": "Blu-ray",
    "mp3": "Digital", "digital download": "Digital", "streaming": "Digital",
    "minidisc": "MiniDisc", "8-track": "8-Track",
}

# --- nature de l'enregistrement ----------------------------------------------
RELEASE = {
    "live": "Live", "live in concert": "Live", "live at": "Live",
    "unplugged": "Live", "in concert": "Live",
    "compilation": "Compilation", "greatest hits": "Compilation",
    "best of": "Compilation", "anthology": "Compilation",
    "collection": "Compilation", "essential": "Compilation",
    "very best": "Compilation",
    "remix": "Remix", "remixes": "Remix", "remixed": "Remix",
    "remaster": "Remastered", "remastered": "Remastered",
    "deluxe edition": "Deluxe Edition", "special edition": "Special Edition",
    "box set": "Box Set", "boxset": "Box Set",
    "single": "Single", "singles": "Single", "maxi single": "Single",
    "ep": "EP", "mini album": "EP",
    "soundtrack": "Soundtrack", "original cast": "Cast Recording",
    "cast recording": "Cast Recording",
    "import": "Import", "japan import": "Import",
    "tribute": "Tribute", "cover": "Covers",
    "demo": "Demo", "bootleg": "Bootleg",
}

# --- decennies ---------------------------------------------------------------
# Marginales -- 0,4 % des titres de Digital_Music -- mais elles portent sur
# CDs_and_Vinyl, dix fois plus gros. Les deux ecritures ('70s et 70s) et la
# forme longue convergent sur un seul libelle.
ERAS = {}
for siecle, base in ((19, 30), (19, 40), (19, 50), (19, 60), (19, 70),
                     (19, 80), (19, 90), (20, 0), (20, 10), (20, 20)):
    annee = siecle * 100 + base
    libelle = "%ds" % annee
    for forme in ("%02ds" % base, "'%02ds" % base, "%ds" % annee,
                  "%02d's" % base, "%d's" % annee):
        ERAS[forme] = libelle


def main():
    regles = {
        "_comment": ("Lexiques d'extraction des titres musicaux. Termes en "
                     "minuscules ; l'appariement se fait sur des mots entiers "
                     "et ignore la casse et les separateurs internes. Genere "
                     "par tools_add_rules_music.py."),
        "genre_title_map": GENRES,
        "media_format_map": MEDIA,
        "release_type_map": RELEASE,
        "era_map": ERAS,
    }
    os.makedirs(os.path.dirname(CHEMIN), exist_ok=True)
    with io.open(CHEMIN, "w", encoding="utf-8") as fh:
        json.dump(regles, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    print("ecrit : %s" % CHEMIN)
    for nom, table in (("genre", GENRES), ("support", MEDIA),
                       ("nature", RELEASE), ("decennie", ERAS)):
        print("  %-9s %3d termes -> %2d libelles"
              % (nom, len(table), len(set(table.values()))))


if __name__ == "__main__":
    main()
