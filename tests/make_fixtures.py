#!/usr/bin/env python3
"""Genere de petits jeux de test au format meta_*.jsonl d'Amazon Reviews 2023."""
import json, os, random, pathlib

OUT = pathlib.Path(__file__).parent / "fixtures"
OUT.mkdir(parents=True, exist_ok=True)
random.seed(7)


# Une URL d'image Amazon s'ecrit .../images/I/<identifiant d'image>[._<transf>_].jpg
# et l'identifiant d'image N'EST PAS l'ASIN du produit. Les fixtures fabriquaient
# .../images/I/B00MV00000._SL1500_.jpg, qui renvoie 400 Bad Request : c'est ce
# qu'on observait sur Movies_and_TV. Les identifiants ci-dessous sont preleves
# dans les vraies metadonnees, donc les URL des fixtures s'ouvrent reellement.
IMAGE_IDS = [
    "41qfjSfqNyL", "71g1lP0pMbL", "31bz+uqzWCL", "71GJhXQGvyL", "31TgqAZ8kQL",
    "41a1Sj7Q20L", "71jrogkcveL", "810s1yPUJgL", "9118ClZ71fL", "91PDRd5QhQL",
    "51TTTf0hZjL", "614-X9xG+UL", "61G2mBATagL", "619lCTWpuGL", "41gK+K5o57L",
    "51iCK1FjFkL", "71k7tLMTbQS", "615N6fkcn9L", "71Jri3yhloL", "71TdThR3dkL",
    "511F2HtJytL", "81ugegqeBkL", "51xAVUQI9LS", "81OW9jlakcL",
]


def img(asin):
    """Identifiant d'image choisi de facon deterministe a partir de l'ASIN."""
    n = sum(ord(c) for c in asin)
    ident = IMAGE_IDS[n % len(IMAGE_IDS)]
    autre = IMAGE_IDS[(n + 7) % len(IMAGE_IDS)]
    return [{"thumb": f"https://m.media-amazon.com/images/I/{ident}._SS40_.jpg",
             "large": f"https://m.media-amazon.com/images/I/{ident}._SL500_.jpg",
             "hi_res": f"https://m.media-amazon.com/images/I/{ident}._SL1500_.jpg",
             "variant": "MAIN"},
            {"thumb": "", "large": f"https://m.media-amazon.com/images/I/{autre}._SL500_.jpg",
             "hi_res": None, "variant": "PT01"}]


# ---------------------------------------------------------------- BOOKS
AUTHOR_VARIANTS = ["J. K. Rowling", "JK Rowling", "J.K.Rowling", "jk rowling",
                   "Rowling", "J.K. Rowling"]
PUB_VARIANTS = ["Scholastic Inc.", "Scholastic", "SCHOLASTIC", "Scholastic Press",
                "Bloomsbury Publishing PLC", "Bloomsbury", "Penguin Books",
                "Penguin Random House", "Random House", "Vintage"]
PAGE_KEYS = ["Hardcover", "Paperback", "Print length"]
LANGS = ["English", "english", "ENGLISH", "Anglais", "French", "Unqualified", "Spanish"]

books = []
for i in range(400):
    asin = f"B00BK{i:05d}"
    title = random.choice([
        "Harry Potter and the Sorcerer's Stone",
        "Harry Potter and the Sorcerer's Stone",       # homonyme volontaire
        f"The Silent Patient Vol. {i%7}",
        f"Atomic Habits ({i%3+1}e edition)",
    ])
    pk = random.choice(PAGE_KEYS)
    details = {
        pk: f"{random.choice([32, 48, 96, 120, 180, 320, 640])} pages",
        "Publisher": random.choice(PUB_VARIANTS) + random.choice(
            ["", f" (June {i%28+1}, 20{10+i%14})", "; Reprint edition"]),
        "Language": random.choice(LANGS),
        "ISBN-10": f"03{i:08d}",
        "Item Weight": f"{random.random()*2:.1f} pounds",
        "Best Sellers Rank": {"Books": i * 13},
    }
    rec = {
        "main_category": random.choice(["Books", "books", "Books "]),
        "title": title,
        "average_rating": round(random.uniform(2.5, 5.0), 1),
        "rating_number": random.choice([3, 42, 480, 5200, 130000]),
        "features": [],
        "description": [f"Description du livre {i}. " * 3],
        "price": f"{random.uniform(4, 60):.2f}",
        "images": img(asin),
        "videos": [],
        "store": random.choice(AUTHOR_VARIANTS),
        "categories": ["Books", "Literature & Fiction", "Genre Fiction", "Sagas"],
        "details": details,
        "parent_asin": asin,
        "author": {"name": random.choice(AUTHOR_VARIANTS), "about": []},
    }
    books.append(rec)

with open(OUT / "meta_Books.jsonl", "w", encoding="utf-8") as f:
    for r in books:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

# ---------------------------------------------------------------- MOVIES
ACTORS = ["Ian Mckellen", "Ian McKellen", "IAN MCKELLEN", "Renee Zellweger",
          "Renée Zellweger", "Various", "See More", "Jr.", "Matthew Mcconaughey",
          "Malcolm Mcdowell", "Jerry Oconnell", "Gerard Depardieu", "Gérard Depardieu",
          "William Macy", "William H. Macy", "Sony Pictures Entertainment"]
STUDIOS = ["Sony Pictures Home Entertainment", "SONY PICTURES", "Sony", "SPHE",
           "Warner Home Video", "WarnerBrothers", "WB", "Warner Bros.",
           "Lions Gate", "LIONSGATE", "Lionsgate Home Entertainment",
           "Universal Studios Home Entertainment", "Harrison Ford"]
GENRES = ["Action & Adventure", "Action/Adventure", "action", "Mystery & Thrillers",
          "Comedy/Romantic Comedies", "Kids & Family", "Science Fiction & Fantasy",
          "Gay & Lesbian", "Feature", "DVD Movie", "Fast 5", "Horror/Supernatural"]
RUNTIMES = ["1 hour and 32 minutes", "92 minutes", "2h 15m", "1:45", "PT2H10M",
            "38 minutes", "185 minutes", "Unqualified"]

movies = []
for i in range(400):
    asin = f"B00MV{i:05d}"
    d = {
        "Studio": random.choice(STUDIOS),
        "Genre": random.choice(GENRES),
        "Runtime": random.choice(RUNTIMES),
        "Language": random.choice(["English (Dolby Digital 5.1)", "English", "english",
                                   "French (DTS 5.1)", "Mandarin Chinese", "Unqualified"]),
        "Director": random.choice(["Steven Spielberg", "steven spielberg", "Joel Cohen",
                                   "Joel Coen", "George Romero", "George A. Romero"]),
        "Producers": random.choice(["Neal H. Moritz", "Neal Moritz", "Various"]),
    }
    if i % 2:
        d["Actors"] = ", ".join(random.sample(ACTORS, 4))
    else:
        d["Starring"] = ", ".join(random.sample(ACTORS, 4))
    movies.append({
        "main_category": "Movies & TV",
        "title": random.choice([f"The Lord of the Rings Vol {i%5}", "Casablanca",
                                "Casablanca", f"Fast & Furious {i%9}"]),
        "average_rating": round(random.uniform(2, 5), 1),
        "rating_number": random.choice([5, 90, 1500, 22000]),
        "description": [f"Synopsis du film {i}."],
        "price": f"{random.uniform(5, 40):.2f}",
        "images": img(asin),
        "store": random.choice(["Sony Pictures", "Warner Bros.", "Lionsgate"]),
        "categories": ["Movies & TV", "Genre for Featured Categories", "Action & Adventure"],
        "details": d,
        "parent_asin": asin,
    })

with open(OUT / "meta_Movies_and_TV.jsonl", "w", encoding="utf-8") as f:
    for r in movies:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

# ---------------------------------------------------------------- FASHION
COLORS = ["Red", "red", "RED", "R", "rouge", "Dark Red", "Navy Blue", "navy",
          "Black", "blk", "noir", "Multi Color", "assorted"]
SIZES = ["S", "small", "Small", "M", "medium", "L", "X-Large", "XL", "one size", "8.5"]
MATS = ["100% Cotton", "cotton", "Polyester", "poly", "Genuine Leather", "Leather",
        "Cotton, Polyester", "N/A"]
fashion = []
for i in range(400):
    asin = f"B00FA{i:05d}"
    fashion.append({
        "main_category": "AMAZON FASHION",
        "title": f"Classic Cotton T-Shirt Model {i%23}",
        "average_rating": round(random.uniform(2, 5), 1),
        "rating_number": random.choice([1, 12, 340, 8000]),
        "description": ["Un t-shirt confortable."],
        "price": f"{random.uniform(8, 90):.2f}",
        "images": img(asin),
        "store": random.choice(["Nike", "NIKE", "nike", "Adidas", "Hanes", "Generic"]),
        "categories": ["Clothing, Shoes & Jewelry", "Men", "Clothing", "Shirts"],
        "details": {
            "Color": random.choice(COLORS),
            "Size": random.choice(SIZES),
            "Material": random.choice(MATS),
            "Department": random.choice(["Men", "mens", "Womens", "unisex-adult"]),
            "Fit Type": random.choice(["Regular", "regular fit", "Slim", "Relaxed"]),
            "Closure Type": random.choice(["Pull On", "Button", "Zipper"]),
        },
        "parent_asin": asin,
    })
with open(OUT / "meta_Amazon_Fashion.jsonl", "w", encoding="utf-8") as f:
    for r in fashion:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

print("fixtures ecrites dans", OUT)
