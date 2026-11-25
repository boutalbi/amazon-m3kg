# Kindle Store — vocabulaire des relations

13 relations, 13658434 triplets, 634021 valeurs distinctes au total. **8 relations portent au moins un drapeau.**

| relation | triplets | distincts | attendu | hapax | ratio | drapeaux |
|---|---:|---:|---:|---:|---:|---|
| `hasCategory` | 3 364 673 | 114 | 806 | 11% | 0.00 | F1 ouverte |
| `hasAuthor` | 1 307 051 | 501 205 | 792243 | 67% | 0.38 | F1 ouverte, F3 hapax 67%, F9 artefacts 1, F11 troncature 58 |
| `hasMainCategory` | 1 158 151 | 3 | 40 | 0% | 0.00 | F12 effondrement /13 |
| `hasLanguage` | 1 126 513 | 37 | 784 | 16% | 0.00 | F12 effondrement /21 |
| `hasPublicationYear` | 1 126 096 | 158 | 240 | 20% | 0.00 | F1 ouverte |
| `hasPageRange` | 1 109 864 | 5 | 3 | 0% | 0.00 | — |
| `hasTextToSpeech` | 1 081 275 | 1 | — | 0% | 0.00 | — |
| `hasFormat` | 1 015 783 | 2 | 8 | 50% | 0.00 | — |
| `hasWordWise` | 980 065 | 1 | — | 0% | 0.00 | — |
| `hasPublisher` | 726 790 | 132 436 | 107354 | 66% | 0.18 | F1 ouverte, F3 hapax 66%, F6 separateurs 10185, F9 artefacts 549, F11 troncature 8 |
| `hasDeviceUsage` | 478 847 | 5 | — | 0% | 0.00 | F6 separateurs 4 |
| `hasXRay` | 157 906 | 1 | — | 0% | 0.00 | — |
| `hasEdition` | 25 420 | 53 | 114 | 0% | 0.00 | F6 separateurs 51 |

## F13 — valeurs partagées dans un vocabulaire ouvert

F10 s'arrête à 1 200 valeurs distinctes, parce qu'un homonyme entre deux vocabulaires ouverts n'est pas une faute. Ce qui en est une, c'est le **trafic** : le nombre d'arêtes qui pointent sur une valeur que deux relations se partagent. Seules les paires dépassant 1 000 arêtes d'un côté sont listées.

Le nombre de valeurs partagées est une borne basse : les valeurs vues une seule fois dans leur relation sont écartées, ne pouvant porter qu'une arête.

| relations | valeurs partagées | arêtes douteuses | arêtes à gauche | arêtes à droite | exemples |
|---|---:|---:|---:|---:|---|
| `hasAuthor` ↔ `hasPublisher` | 6 047 | **28 668** | 69 689 | 53 475 | `Charles River Editors` 1657/1378 · `Baby Professor` 191/198 · `Jenika Snow` 219/131 · `Erik Schubach` 122/115 |

## Le vocabulaire, relation par relation

### `hasCategory` — 114 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Kindle eBooks` ×1148487 · `Literature` ×381597 · `Fiction` ×381597 · `Romance` ×111663 · `Religion` ×92604 · `Spirituality` ×92604 · `Science Fiction` ×82149 · `Fantasy` ×82149 · `Children's eBooks` ×72806 · `Mystery` ×62123

Liste complète : `listes/Kindle_Store.txt`.

### `hasAuthor` — 501 205 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 67%, F9 artefacts 1, F11 troncature 58**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Charles River Editors` ×1657 · `Michael Anderle` ×768 · `Bwwm Club` ×616 · `Bookrags` ×529 · `Charles Dickens` ×449 · `Captivating History` ×431 · `William Shakespeare` ×402 · `Hourly History` ×396 · `Jane Austen` ×392 · `Mark Twain` ×388

Liste complète : `listes/Kindle_Store.txt`.

*F11 troncature* — exemples :

- `By Carlo Zen , Chika Tojo , Shinobu Shinotsuki & 0 More`
- `By Shigemitsu Harada , Issei Hatsuyoshiya , Akane Shimizu & 0 More`
- `By G.O. , Chihiro , Tatsuhiko & 0 More`
- `By Kugane Maruyama , Hugin Miyama , So-Bin , Satoshi Oshio & 1 More`
- `By Pan Tachibana , Sho Okagiri , Yoshiaki Katsurai & 0 More`
- `By Kuro , Tsubaki Himana , Yuu Kamiya & 0 More`
- `By Charles Soule , Giuseppe Camuncoli , Jim Cheung (Cover Art) & 0 More`
- `By Rick Laprade , J. McClary , Eleonora Dalla Rosa (Artist, Colorist) & 0 More`

*F3 hapax* — exemples :

- `Kent Rodgers`
- `Paul R. Magocsi`
- `Paul Robert Magocsi`
- `Joe McGinniss Jr.`
- `Vijender Sharma`
- `E. Wayne Hart`
- `Amy Mall`
- `Pat McNulty`

*F9 artefacts* — exemples :

- `茉由❤️マスクガール`

### `hasMainCategory` — 3 valeurs distinctes

**Drapeaux : F12 effondrement /13**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Buy a Kindle` ×1158143 · `Magazine Subscriptions` ×5 · `Software` ×3

### `hasLanguage` — 37 valeurs distinctes

**Drapeaux : F12 effondrement /21**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `English` ×1098366 · `Spanish` ×19569 · `German` ×2747 · `French` ×1951 · `Italian` ×1043 · `Portuguese` ×933 · `Russian` ×363 · `Mandarin` ×339 · `Japanese` ×277 · `Afrikaans` ×211 · `Tamil` ×174 · `Arabic` ×156 · `Dutch` ×106 · `Hindi` ×62 · `Marathi` ×49 · `Swedish` ×33 · `Catalan` ×26 · `Malayalam` ×18 · `Icelandic` ×14 · `Gujarati` ×13 · `Norwegian` ×12 · `Danish` ×11 · `Irish` ×9 · `Welsh` ×5 · `Scots` ×4 · `Scots Gaelic` ×4 · `Bokmål Norwegian` ×3 · `Taiwanese Chinese` ×3 · `Corsican` ×2 · `Swahili` ×2 · `Finnish` ×2 · `Multilingual` ×1 · `Latin` ×1 · `Greek` ×1 · `Ukrainian` ×1 · `Basque` ×1 · `Polish` ×1

### `hasPublicationYear` — 158 valeurs distinctes

**Drapeaux : F1 ouverte**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `2014` ×105708 · `2015` ×97216 · `2013` ×92413 · `2020` ×90672 · `2016` ×88394 · `2017` ×86364 · `2021` ×84296 · `2018` ×83456 · `2019` ×81300 · `2012` ×78104

Liste complète : `listes/Kindle_Store.txt`.

### `hasPageRange` — 5 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `200+` ×613340 · `0-50` ×131165 · `150-200` ×128966 · `50-100` ×118613 · `100-150` ×117780

### `hasTextToSpeech` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Text to Speech` ×1081275

### `hasFormat` — 2 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Kindle Edition` ×1015782 · `Digital` ×1

### `hasWordWise` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Word Wise` ×980065

### `hasPublisher` — 132 436 valeurs distinctes

**Drapeaux : F1 ouverte, F3 hapax 66%, F6 separateurs 10185, F9 artefacts 549, F11 troncature 8**

Vocabulaire ouvert. Les 10 plus fréquentes :

> `Penguin Random House` ×23874 · `HarperCollins` ×12651 · `Harlequin` ×10478 · `Simon & Schuster` ×10324 · `Macmillan` ×9872 · `Oxford University Press` ×7410 · `Hachette Book Group` ×7325 · `Springer` ×7115 · `Independently published` ×4935 · `Open Road Media` ×3334

Liste complète : `listes/Kindle_Store.txt`.

*F11 troncature* — exemples :

- `Infinite Ink Presents...`
- `To The Stars...`
- `Nugent X Nation Publishing House/Word To Vince Presents...`
- `Teganjaz Books Presents...`
- `The History of the World's Greatest Entrepreneurs...`
- `The Buck Stops Here...`
- `Spinning Wheel Presents...`
- `The History of the World's Greatest...`

*F3 hapax* — exemples :

- `Brad Armstrong`
- `Indic History`
- `Word Construction Publishing`
- `Priola House`
- `Jonathon Wardley`
- `Almost Magical Marketing`
- `Salem Patterson`
- `love, truth, and life publishing`

*F6 separateurs* — exemples :

- `Simon & Schuster`
- `Skull & Crosspens Press`
- `Taylor & Francis`
- `love, truth, and life publishing`
- `Meditation, Music and More`
- `Weidenfeld & Nicolson`
- `Empowerment Productions, LLC`
- `Shmoop University, Inc.`

*F9 artefacts* — exemples :

- `US Army and www.survivalebooks.com`
- `www.fundamental-changes.com`
- `www.stauntonhistory.com`
- `www.GuaranteedCelebrity.com`
- `www.survival-mastery.com`
- `Patrick D. Smith, www.PatrickSmithOnline.com`
- `www.LifestyleAcademy.com l Kris Gilbertson Inc.`
- `www.the4threalm.com`

### `hasDeviceUsage` — 5 valeurs distinctes

**Drapeaux : F6 separateurs 4**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `Unlimited` ×468033 · `Up to 5 Simultaneous Devices, Per Publisher Limits` ×5908 · `Up to 4 Simultaneous Devices, Per Publisher Limits` ×3868 · `Up to 2 Simultaneous Devices, Per Publisher Limits` ×697 · `Up to 3 Simultaneous Devices, Per Publisher Limits` ×341

*F6 separateurs* — exemples :

- `Up to 4 Simultaneous Devices, Per Publisher Limits`
- `Up to 5 Simultaneous Devices, Per Publisher Limits`
- `Up to 2 Simultaneous Devices, Per Publisher Limits`
- `Up to 3 Simultaneous Devices, Per Publisher Limits`

### `hasXRay` — 1 valeurs distinctes

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `X-Ray` ×157906

### `hasEdition` — 53 valeurs distinctes

**Drapeaux : F6 separateurs 51**

Vocabulaire fermé, donné en entier (valeur ×fréquence) :

> `1st Edition, Kindle Edition` ×10318 · `[Print Replica] Kindle Edition` ×6661 · `2nd Edition, Kindle Edition` ×2547 · `3rd Edition, Kindle Edition` ×1174 · `4th Edition, Kindle Edition` ×683 · `5th Edition, Kindle Edition` ×483 · `6th Edition, Kindle Edition` ×348 · `First Edition, Kindle Edition` ×286 · `7th Edition, Kindle Edition` ×258 · `8th Edition, Kindle Edition` ×203 · `9th Edition, Kindle Edition` ×146 · `New Ed Edition, Kindle Edition` ×134 · `Kindle Interactive Edition` ×125 · `Second Edition, Kindle Edition` ×122 · `10th Edition, Kindle Edition` ×114 · `11th Edition, Kindle Edition` ×102 · `007 Edition, Kindle Edition` ×93 · `001 Edition, Kindle Edition` ×85 · `008 Edition, Kindle Edition` ×82 · `009 Edition, Kindle Edition` ×73 · `006 Edition, Kindle Edition` ×72 · `12th Edition, Kindle Edition` ×71 · `01 Edition, Kindle Edition` ×71 · `005 Edition, Kindle Edition` ×70 · `004 Edition, Kindle Edition` ×62 · `002 Edition, Kindle Edition` ×61 · `2013th Edition, Kindle Edition` ×59 · `UK Ed. Edition, Kindle Edition` ×58 · `003 Edition, Kindle Edition` ×58 · `2014th Edition, Kindle Edition` ×57 · `010 Edition, Kindle Edition` ×55 · `13th Edition, Kindle Edition` ×53 · `Third Edition, Kindle Edition` ×50 · `New Edition, Kindle Edition` ×48 · `14th Edition, Kindle Edition` ×47 · `0th Edition, Kindle Edition` ×44 · `011 Edition, Kindle Edition` ×40 · `012 Edition, Kindle Edition` ×39 · `2012th Edition, Kindle Edition` ×37 · `2015th Edition, Kindle Edition` ×36 · `New E. Edition, Kindle Edition` ×34 · `15th Edition, Kindle Edition` ×33 · `013 Edition, Kindle Edition` ×30 · `2010th Edition, Kindle Edition` ×25 · `Main Edition, Kindle Edition` ×24 · `015 Edition, Kindle Edition` ×22 · `2011th Edition, Kindle Edition` ×21 · `Fourth Edition, Kindle Edition` ×21 · `16th Edition, Kindle Edition` ×20 · `2009th Edition, Kindle Edition` ×19 · `2007th Edition, Kindle Edition` ×19 · `014 Edition, Kindle Edition` ×15 · `2008th Edition, Kindle Edition` ×12

*F6 separateurs* — exemples :

- `2nd Edition, Kindle Edition`
- `1st Edition, Kindle Edition`
- `5th Edition, Kindle Edition`
- `16th Edition, Kindle Edition`
- `005 Edition, Kindle Edition`
- `3rd Edition, Kindle Edition`
- `New Ed Edition, Kindle Edition`
- `7th Edition, Kindle Edition`

