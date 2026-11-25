# Books — vocabulaire des relations

11 relations, 26148055 triplets, 1524426 valeurs distinctes au total. **9 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 8 069 536 | 998 | 1248 | 21% | 0.00 | F1 ouverte |
| `hasAuthor` | 3 586 991 | 1 312 433 | 830299 | 65% | 0.37 | F1 ouverte, F3 hapax 65%, F8 casse 21, F9 artefacts 3, F11 troncature 7 |
| `hasMainCategory` | 3 045 378 | 23 | 64 | 9% | 0.00 | F6 separateurs 9 |
| `hasLanguage` | 2 820 179 | 865 | 1241 | 50% | 0.00 | F1 ouverte, F3 hapax 50%, F5 longues 27, F6 separateurs 673 |
| `hasPublisher` | 2 761 959 | 209 278 | 258173 | 66% | 0.08 | F1 ouverte, F3 hapax 66%, F6 separateurs 20144, F8 casse 1, F9 artefacts 189, F11 troncature 9 |
| `hasPageRange` | 2 484 189 | 5 | 7 | 0% | 0.00 | — |
| `hasFormat` | 2 410 169 | 13 | 3 | 0% | 0.00 | — |
| `hasReadingAge` | 338 467 | 263 | — | 0% | 0.00 | F1 ouverte, F6 separateurs 95 |
| `hasGradeLevel` | 240 193 | 128 | — | 0% | 0.00 | F1 ouverte, F7 numeriques 87 |
| `hasEdition` | 202 691 | 322 | 150 | 0% | 0.00 | F1 ouverte, F6 separateurs 42 |
| `hasPublicationYear` | 188 303 | 98 | 65 | 28% | 0.00 | F1 ouverte |

## F10 — valeurs partagées entre relations

La même valeur sous deux relations de cette catégorie. Au moins une des deux extractions se trompe.

| relations | valeurs en commun | exemples |
|---|---:|---|
| `hasCategory` ↔ `hasLanguage` | 16 | `Arabic`, `Dutch`, `English`, `French`, `German`, `Gothic` |
| `hasEdition` ↔ `hasFormat` | 7 | `Audio CD`, `Board Book`, `Calendar`, `Comic`, `Hardcover`, `Mass Market Paperback` |
| `hasCategory` ↔ `hasMainCategory` | 3 | `Automotive`, `Computers`, `Software` |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasAuthor` ↔ `hasPublisher` | 5 869 | **53 547** | 90 364 | 504 125 | `Zondervan` 1521/5747 · `Lonely Planet` 1265/2506 · `Thomas Nelson` 1079/7135 · `Hal Leonard` 899/9096 |
| `hasCategory` ↔ `hasPublisher` | 38 | **4 530** | 1 104 229 | 20 215 | `New` 78543/1790 · `World` 12707/1158 · `International` 15757/516 · `Western` 632/364 |

## Le vocabulaire, relation par relation

### `hasCategory` — 998 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Literature` ×596748 · `Fiction` ×577668 · `Children's Books` ×318454 · `Arts` ×189514 · `History` ×177293 · `Photography` ×168633 · `Mystery` ×159643 · `Thriller` ×158798 · `Suspense` ×157263 · `Crafts` ×136739

Liste complète : `listes/Books.txt`.

### `hasAuthor` — 1 312 433 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 65%, F8 casse 21, F9 artefacts 3, F11 troncature 7**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `James Patterson` ×2089 · `William Shakespeare` ×1550 · `Nora Roberts` ×1535 · `Zondervan` ×1521 · `Stephen King` ×1472 · `Agatha Christie` ×1372 · `German Edition` ×1308 · `Lonely Planet` ×1265 · `Spanish Edition` ×1152 · `Japanese Edition` ×1126

Liste complète : `listes/Books.txt`.

*F11 troncature* — exemples :

- `By Chip Zdarsky , Adam Kubert , Joe Quinones (Cover Art, Artist) & 0 More`
- `By Fujino Omori , Takashi Yagi , Kiyotaka Haimura , Suzuhito Yasuda & 1 More`
- `By Marc Sumerak , Mike Hawthorne , James Jean (Cover Art) & 0 More`
- `By Skottie Young (Author, Cover Art), Filipe Andrade , Jake Parker & 0 More`
- `By Marc Sumerak , Carlo Barberi , Mark Brooks (Cover Art) & 0 More`
- `By Jeff Yang , Parry Shen , Keith Chow , Jerry Ma & 1 More`
- `By Shiden Kanzaki , Morinohon , Saki Ukai & 0 More`

*F3 hapax* — exemples :

- `Tori Ruff`
- `Alice Mabel Bacon`
- `Alice M. Bacon`
- `Maureen Barbieri`
- `Alice V. Anderson`
- `Georgeann Wilcoxson`
- `Hedibert F. Lopes`
- `Zeb Beck`

*F8 casse* — exemples :

- `Hartmut Aufderstrasse / Hartmut Aufderstraße`
- `Gabriel Ba / Gabriel Bá`
- `Ernst Weiss / Ernst Weiß`
- `Maria Eugenia Caseiro / María Eugenia Caseiro`
- `Otfried Preussler / Otfried Preußler`
- `German Edition Otfried Preussler / German Edition Otfried Preußler`
- `Adrian / Adrián`
- `Uwe Geissler / Uwe Geißler`

*F9 artefacts* — exemples :

- `Carolina Love💕`
- `Cameron McKenzie ( Http://www.portorials.com )`
- `☸︎ Üriel von Hollenweger`

### `hasMainCategory` — 23 valeurs distinctes

**Drapeaux : F6 separateurs 9**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Books` ×2851139 · `Buy a Kindle` ×193002 · `Musical Instruments` ×360 · `Office Products` ×268 · `Toys & Games` ×224 · `Amazon Home` ×76 · `Software` ×72 · `Automotive` ×61 · `Industrial & Scientific` ×53 · `Arts, Crafts & Sewing` ×32 · `AMAZON FASHION` ×21 · `Sports & Outdoors` ×20 · `Health & Personal Care` ×15 · `Tools & Home Improvement` ×8 · `All Electronics` ×7 · `All Beauty` ×5 · `Cell Phones & Accessories` ×5 · `Home Audio & Theater` ×2 · `Computers` ×2 · `Camera & Photo` ×2 · `Pet Supplies` ×2 · `Baby` ×1 · `Unique Finds` ×1

*F6 separateurs* — exemples :

- `Toys & Games`
- `Industrial & Scientific`
- `Arts, Crafts & Sewing`
- `Home Audio & Theater`
- `Sports & Outdoors`
- `Tools & Home Improvement`
- `Health & Personal Care`
- `Cell Phones & Accessories`

### `hasLanguage` — 865 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 50%, F5 longues 27, F6 separateurs 673**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `English` ×2741808 · `Spanish` ×36191 · `French` ×8980 · `German` ×6102 · `Japanese` ×3026 · `Mandarin` ×1993 · `Italian` ×1927 · `English, Spanish` ×1753 · `Russian` ×1175 · `Middle English` ×1000

Liste complète : `listes/Books.txt`.

*F3 hapax* — exemples :

- `French Canadian`
- `English, Italian, German, French, Spanish`
- `English, Catalan, Spanish`
- `Dutch, English, French`
- `Swedish, Spanish`
- `North-American Indian Languages`
- `German, English, Russian`
- `English, English, English, English, English, English, English`

*F5 longues* — exemples :

- `English, German, Italian, Portuguese, Japanese, Spanish, Chinese, English, Czech, French, German, Danish, Dutch, Finnish, Japanese, Greek, Icelandic, Polish, Po`
- `English, German, Italian, Japanese, Polish, Spanish, English, French, German, Italian, Japanese, Polish, Spanish, Chinese, Czech, Danish, Dutch, English, Finnis`
- `English, German, Italian, Spanish, English, French, German, Italian, Spanish, Danish, Dutch, English, Finnish, French, German, Greek, Icelandic, Korean, Norwegi`
- `English, German, Italian, English, German, Italian, Arabic, English, German, Czech, Danish, Finnish, Greek, Hebrew, Hindi, Hungarian, Icelandic, Norwegian, Poli`
- `English, German, Italian, Portuguese, Spanish, English, French, German, Italian, Portuguese, Spanish, Chinese, English, Greek, Japanese, Korean, Portuguese, Spa`
- `Hindi, Tamil, English, Spanish, French, Italian, German, Japanese, Russian, Ukrainian, Chinese, Telugu, Kannada, Malayalam, Marathi, Punjabi, Gujarati, Bengali,`
- `English, Spanish, French, Italian, German, Japanese, Russian, Hindi, Tamil, Ukrainian, Telugu, Chinese, Marathi, Malayalam, Korean, Bengali, Kannada, Punjabi, G`
- `English, Spanish, French, Italian, German, Japanese, Russian, Ukrainian, Chinese, Hindi, Tamil, Telugu, Kannada, Malayalam, Korean, Bengali, Marathi, Gujarati, `

*F6 separateurs* — exemples :

- `English, Arabic`
- `English, Ukrainian`
- `English, Spanish`
- `English, English`
- `English, Old English`
- `English, Polish`
- `English, French`
- `English, French, Spanish`

### `hasPublisher` — 209 278 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 66%, F6 separateurs 20144, F8 casse 1, F9 artefacts 189, F11 troncature 9**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Independently published` ×396701 · `Penguin Random House` ×116134 · `HarperCollins` ×55259 · `Macmillan` ×46263 · `Simon & Schuster` ×38794 · `Oxford University Press` ×34850 · `Hachette Book Group` ×33036 · `Springer` ×32074 · `Pearson` ×29353 · `McGraw-Hill` ×23717

Liste complète : `listes/Books.txt`.

*F11 troncature* — exemples :

- `SEPAN CUANTOS...`
- `Writers On...`
- `Never Got The Memo...`
- `Iglesia de Jesucristo de los Santos...`
- `Po ideji Kristine i Sergeja Ćetkovića...`
- `Dimwit's Guide to...`
- `Infinite Ink Presents...`
- `The History of the World's Greatest...`

*F3 hapax* — exemples :

- `Giulford ,2004. 2nd Edition`
- `Jessica Mathews, LLC`
- `Fursaken Tails Publishing`
- `RJ Henry Publishing`
- `Intercarta`
- `Lansing Press`
- `Densply Pharmaceutical`
- `Naydus Press`

*F6 separateurs* — exemples :

- `Chatto & Windus`
- `Make Community, LLC`
- `Jessica Mathews, LLC`
- `Simon & Schuster`
- `W. W. Norton & Company`
- `Shoe Publishing / Street Talk Media`
- `W W Norton & Co Inc`
- `Thames & Hudson`

*F8 casse* — exemples :

- `Gerald Drissner / Gerald Drißner`

*F9 artefacts* — exemples :

- `https://www.myidentifiers.com/`
- `US Army and www.survivalebooks.com`
- `www.kit-tinsley.com`
- `www.bnpublishing.com`
- `www.fundamental-changes.com`
- `https://www.isbn-us.com/my-isbns`
- `www.FamilyAudioLibrary.com`
- `www.bnpublishing.net`

### `hasPageRange` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `200+` ×1399287 · `150-200` ×293771 · `100-150` ×293252 · `0-50` ×276116 · `50-100` ×221763

### `hasFormat` — 13 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Paperback` ×1515393 · `Hardcover` ×560381 · `Kindle Edition` ×166944 · `Mass Market Paperback` ×68641 · `Audio CD` ×32292 · `Calendar` ×22350 · `Board Book` ×19185 · `Library Binding` ×12965 · `Comic` ×7880 · `Pamphlet` ×3213 · `Loose Leaf` ×897 · `Digital` ×25 · `Audible Audiobook` ×3

### `hasReadingAge` — 263 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 95**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `18 years and up` ×23092 · `8 - 12 years` ×22579 · `4 - 8 years` ×17544 · `9 - 12 years` ×15308 · `5 - 6 years` ×12358 · `6 - 8 years` ×9993 · `13 years and up` ×9952 · `1 year and up` ×9911 · `12 years and up` ×7501 · `16 years and up` ×7171

Liste complète : `listes/Books.txt`.

*F6 separateurs* — exemples :

- `11+ years, from customers`
- `1 - 3 years, from customers`
- `4 - 8 years, from customers`
- `10+ years, from customers`
- `2 - 4 years, from customers`
- `3 - 5 years, from customers`
- `3 - 7 years, from customers`
- `5 - 9 years, from customers`

### `hasGradeLevel` — 128 valeurs distinctes

**Drapeaux : F1 ouverte, F7 numeriques 87**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `7 - 9` ×22920 · `4 - 6` ×20119 · `3 - 7` ×16700 · `1 - 2` ×16213 · `Preschool - 3` ×15840 · `3 - 4` ×11137 · `2 - 3` ×10485 · `Preschool - 2` ×10195 · `10 - 12` ×9201 · `8 and up` ×7092

Liste complète : `listes/Books.txt`.

*F7 numeriques* — exemples :

- `2 - 5`
- `5 - 9`
- `7 - 9`
- `4 - 8`
- `4 - 6`
- `1 - 2`
- `3 - 4`
- `4 - 7`

### `hasEdition` — 322 valeurs distinctes

**Drapeaux : F1 ouverte, F6 separateurs 42**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `1st Edition` ×62926 · `2nd Edition` ×20448 · `3rd Edition` ×11508 · `First Edition` ×11157 · `Paperback` ×9084 · `4th Edition` ×7934 · `Illustrated Edition` ×6470 · `5th Edition` ×6201 · `6th Edition` ×5016 · `7th Edition` ×4221

Liste complète : `listes/Books.txt`.

*F6 separateurs* — exemples :

- `2nd Edition, Kindle Edition`
- `Second Edition, Revised`
- `1st Edition, Kindle Edition`
- `First Edition, First`
- `3rd Edition, Kindle Edition`
- `Revised, Subsequent Edition`
- `Revised, Updated Edition`
- `7th Edition, Kindle Edition`

### `hasPublicationYear` — 98 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `2014` ×17753 · `2013` ×16948 · `2012` ×16802 · `2015` ×15543 · `2016` ×13772 · `2011` ×13330 · `2017` ×13227 · `2018` ×12873 · `2020` ×12663 · `2019` ×12031

Liste complète : `listes/Books.txt`.

