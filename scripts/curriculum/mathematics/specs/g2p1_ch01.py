"""Matematika 2-sinf, 1-qism: kitobdagi 1-8-mavzular (takrorlash), 1-8-darslar. PDF 5-20 (bosma 4-19)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 1)
one = B.one

start("math-uz-g2-p1", 1, "Takrorlash",
      "grade2/g2p1-ch01-takrorlash.json", first=1)

# 1-mavzu -------------------------------------------------------------
lesson(
    "Takrorlash: 20 gacha sonlar, yig‘indi va ayirma",
    figures=B.figs(5, 6),
    cards=[
        card("Yig‘indi va ayirma", "Qo‘shish natijasi — **yig‘indi**, ayirish natijasi — **ayirma**.\n\n"
             "Masalan: $8 + 5 = 13$ — yig‘indi; $15 - 6 = 9$ — ayirma.",
             5, "20 gacha bo‘lgan sonlar", figs=[one(5, 1), one(5, 3)]),
        card("Diagrammadan o‘qiymiz", "Diagrammada ustun qancha baland bo‘lsa, son shuncha katta.\n\n"
             "Sentabrda 30 kun bor: 10 kun quyoshli, 7 kun bulutli, 9 kun shamolli, qolgani tumanli.",
             5, "Sentabrda qanday ob-havo hodisalari kuzatiladi", figs=[one(5, 4), one(5, 5)]),
    ],
    examples=[
        ex("Tumanli kunlar",
           "Sentabrda 30 kun: 10 kun quyoshli, 7 kun bulutli, 9 kun shamolli. Qolganlari tumanli. Nechta tumanli kun bo‘lgan?",
           ["Ma’lum kunlar: $10 + 7 + 9 = 26$.", "Tumanli: $30 - 26 = 4$."],
           "4 kun", 5, "Sentabr oyida qancha tumanli", fig=one(5, 4)),
    ],
    qs=[
        ch("Qiymatlarni o‘sib borish tartibida yozing: A 15−6, G 14−3, R 19−5, A 8+5, L 6+6, B 12−4, R 6+4. Qanday so‘z hosil bo‘ladi?",
           ["BARGLAR", "BARLAGR", "GARBLAR"],
           ["Qiymatlar: A 9, G 11, R 14, A 13, L 12, B 8, R 10.", "O‘sish tartibida: 8 B, 9 A, 10 R, 11 G, 12 L, 13 A, 14 R."],
           5, "Qiymatlarni o'sib borish tartibida yozing", fig=one(5, 3)),
        num("Quyoshli kunlar (10) bulutli kunlardan (7) nechta ko‘p?", "3",
            ["$10 - 7 = 3$."], 5, "Quyoshli kunlar bulutli kunlardan", fig=one(5, 4)),
        num("Hovlida 6 ta terak, 7 ta zarang va 4 ta eman bor. Hovlida nechta daraxt bor?", "17",
            ["$6 + 7 + 4 = 17$."], 6, "Hovlida nechta daraxt bor"),
        ch("Taqqoslang: $10 + 10 \\;\\square\\; 19$", [">", "<", "="],
           ["$10 + 10 = 20$, $20 > 19$."], 6, "Daftaringizga yozing va taqqoslang", fig=one(6, 2)),
        ch("Taqqoslang: $12 + 6 \\;\\square\\; 19 - 5$", [">", "<", "="],
           ["$12 + 6 = 18$, $19 - 5 = 14$; $18 > 14$."], 6, "Daftaringizga yozing va taqqoslang", fig=one(6, 2)),
        ch("Kodni yeching: T 7+9, U 8+9, M 8+6, A 9+9, N 4+8. 16, 17, 14, 18, 12 qaysi so‘z?",
           ["TUMAN", "TUMNA", "MUTAN"],
           ["$7 + 9 = 16$ — T, $8 + 9 = 17$ — U, $8 + 6 = 14$ — M, $9 + 9 = 18$ — A, $4 + 8 = 12$ — N."],
           6, "Kuzgi tabiat hodisalarini toping", fig=one(6, 3)),
        num("Tanlovga 5 ta she’r, 2 ta ertak va 8 ta tasviriy ish tayyorlandi. Hay’at jami nechta ishni baholaydi?", "15",
            ["$5 + 2 + 8 = 15$."], 6, "Tanlov hay’ati jami"),
    ])

# 2-mavzu -------------------------------------------------------------
lesson(
    "Takrorlash: 100 gacha sonlar, o‘nliklar va birliklar",
    figures=B.figs(7, 8),
    cards=[
        card("O‘nlik va birlik", "Ikki xonali son o‘nliklar va birliklardan tuziladi: **5 o‘nlik 6 birlik = 56**.\n\n"
             "Teskarisi: $81 = 8$ o‘nlik 1 birlik. $100 = 10$ o‘nlik.",
             7, "100 gacha bo'lgan sonlar", figs=[one(7, 1), one(7, 3)]),
        card("O‘nliklarni qo‘shish va ayirish", "O‘nliklar o‘nliklarga, birliklar birliklarga qo‘shiladi:\n\n"
             "4 o‘nl. 5 birl. + 1 o‘nl. 3 birl. = 5 o‘nl. 8 birl. = 58.\n\nYaxlit o‘nliklar: $40 + 50 - 20 = 70$.",
             8, "4 o'nl. 3 birl 7 o'nl. 2 birl", figs=[one(8, 2), one(8, 3)]),
    ],
    examples=[
        ex("Kartoshka",
           "Karim 50 chelak kartoshka yig‘di. U ukasidan 20 chelak ko‘p yig‘di. Bolalar jami necha chelak yig‘ishgan?",
           ["Ukasi: $50 - 20 = 30$.", "Jami: $50 + 30 = 80$."],
           "80 chelak", 8, "Karim 50 chelak kartoshka yig'ib oldi"),
    ],
    qs=[
        num("3 o‘nlik 7 birlik — qaysi son?", "37",
            ["$30 + 7 = 37$."], 7, "Daftaringizga namuna bo‘yicha yozing", fig=one(7, 3)),
        num("2 o‘nl. 9 birl. − 1 o‘nl. 4 birl. = ?", "15",
            ["$29 - 14 = 15$."], 7, "Daftaringizga namuna bo‘yicha yozing", fig=one(7, 3)),
        num("7 o‘nl. 4 birl. + 2 o‘nl. = ?", "94",
            ["$74 + 20 = 94$."], 7, "Daftaringizga namuna bo‘yicha yozing", fig=one(7, 3)),
        num("$30 + 30 + 20 = ?$", "80",
            ["$30 + 30 = 60$, $60 + 20 = 80$."], 8, "30 + 30 + 20 4 0 -1 0 + 50", fig=one(8, 2)),
        num("$73 - 40 + 24 = ?$", "57",
            ["$73 - 40 = 33$.", "$33 + 24 = 57$."], 8, "73 - 40 + 24 62 + 1 7 -2 1", fig=one(8, 3)),
        num("$62 - 40 - 11 = ?$", "11",
            ["$62 - 40 = 22$.", "$22 - 11 = 11$."], 8, "47 - 25 + 32 62 - 40 - 11", fig=one(8, 3)),
        num("Polizdan 20 ta tarvuz, tarvuzdan 10 ta ko‘p qovun, qovundan 10 ta ko‘p qovoq olindi. Nechta qovoq?", "40",
            ["Qovun: $20 + 10 = 30$.", "Qovoq: $30 + 10 = 40$."], 8, "Polizdan 20 ta tarvuz"),
    ])

# 3-mavzu -------------------------------------------------------------
lesson(
    "Takrorlash: to‘g‘ri va egri chiziqlar, nuqtalar",
    figures=B.figs(9, 10),
    cards=[
        card("Nuqta, to‘g‘ri va egri chiziq", "**Nuqta** katta lotin harfi bilan belgilanadi: $M$, $A$.\n\n"
             "**To‘g‘ri chiziq** chizg‘ich bo‘ylab chiziladi va ikki tomonga cheksiz davom etadi. "
             "**Egri chiziq** to‘g‘ri bo‘lmaydi — u egilib boradi.",
             9, "To'g'ri va egri chiziqlar", figs=[one(9, 1), one(9, 2)]),
        card("Kesishish nuqtasi", "Ikki to‘g‘ri chiziq kesishsa, ularning **bitta** umumiy nuqtasi bo‘ladi.\n\n"
             "$AC$ va $BD$ to‘g‘ri chiziqlarning umumiy nuqtasiga nom beramiz, masalan $O$.",
             9, "Ikki to'g'ri chiziqning umumiy nuqtasini", figs=[one(9, 3)]),
    ],
    examples=[
        ex("Pechak o‘simligi",
           "Mayda pechakning uzunligi 7 dm edi. U iyunda 2 dm, iyulda 4 dm, avgustda 3 dm o‘sdi. Kuz boshida uzunligi necha dm?",
           ["O‘sish: $2 + 4 + 3 = 9$ dm.", "Uzunlik: $7 + 9 = 16$ dm."],
           "16 dm", 10, "avgustda esa yana 3 dm ga o'sdi", fig=one(10, 1)),
    ],
    qs=[
        ch("Rasmda $c$, $d$, $l$ chiziqlari qanday chiziqlar?", ["Egri chiziqlar", "To‘g‘ri chiziqlar", "Nuqtalar"],
           ["Bu chiziqlar egilib boradi — ular egri."], 9, "Ularning nomini ayting", fig=one(9, 2)),
        num("Rayhon 37 cm. Yalpiz undan 5 cm qisqa. Yalpiz necha sm?", "32",
            ["$37 - 5 = 32$."], 9, "Rayhon o‘simligining balandligi 37 cm"),
        ch("Taqqoslang: $14 - 9 \\;\\square\\; 15 - 8$", ["<", ">", "="],
           ["$14 - 9 = 5$, $15 - 8 = 7$; $5 < 7$."], 9, "11 - 7 □ 3 + 9 8 + 7 □ 7 + 8", fig=one(9, 4)),
        ch("Taqqoslang: $8 + 7 \\;\\square\\; 7 + 8$", ["=", ">", "<"],
           ["Qo‘shiluvchilarning o‘rni almashsa, yig‘indi o‘zgarmaydi."], 9, "11 - 7 □ 3 + 9 8 + 7 □ 7 + 8", fig=one(9, 4)),
        num("$x - 15 = 54$. $x = ?$", "69",
            ["Noma’lum kamayuvchi: $x = 54 + 15 = 69$."], 10, "Tenglamani yeching"),
        num("$18 + z = 79$. $z = ?$", "61",
            ["$z = 79 - 18 = 61$."], 10, "Tenglamani yeching"),
        num("Gullar jami 58 ta. Anvar 22 tasini, Karim 16 tasini parvarishlaydi. Malika nechta gulni parvarishlaydi?", "20",
            ["$22 + 16 = 38$.", "$58 - 38 = 20$."], 10, "Bu gullar jami 58 ta"),
    ])

# 4-mavzu -------------------------------------------------------------
lesson(
    "Takrorlash: perimetr va siniq chiziq uzunligi",
    figures=B.figs(11, 12),
    cards=[
        card("Perimetr", "Shaklning **perimetri** — barcha tomonlari uzunliklarining yig‘indisi.\n\n"
             "Tomonlari 4 dm va 6 dm bo‘lgan to‘g‘ri to‘rtburchak: $P = 4 + 6 + 4 + 6 = 20$ dm.",
             11, "siniq chiziqning uzunligi", figs=[one(11, 3)]),
        card("Siniq chiziq uzunligi", "Siniq chiziqning uzunligi — barcha **bo‘g‘inlari** uzunliklarining yig‘indisi.\n\n"
             "Har bir bo‘g‘inni o‘lchab, natijalarni qo‘shamiz.",
             11, "Siniq chiziq bo‘g‘inlarini o‘lchang", figs=[one(11, 4)]),
    ],
    examples=[
        ex("Uchburchakning tomoni",
           "Uchburchakning tomonlari $a = 20$ cm, $c = 10$ cm, perimetri 50 cm. $b$ tomoni necha sm?",
           ["$20 + b + 10 = 50$.", "$30 + b = 50$, $b = 20$."],
           "20 cm", 12, "Jadvalni to‘ldiring", fig=one(12, 2)),
    ],
    qs=[
        ch("Hisoblamasdan taqqoslang: $10 + 11 + 12 + 14 \\;\\square\\; 14 + 13 + 11 + 10$", ["<", ">", "="],
           ["Ikkalasida 10, 11, 14 bor; chapda 12, o‘ngda 13.", "$12 < 13$, demak chap tomon kichik."],
           11, "Topshiriqni amallarni hisoblamasdan", fig=one(11, 2)),
        num("Diyor quyon uchun tomonlari 4 dm va 6 dm bo‘lgan in yasamoqchi. Necha dm sim to‘r kerak?", "20",
            ["$4 + 6 + 4 + 6 = 20$."], 11, "Tomonlari 4 dm va 6 dm", fig=one(11, 3)),
        num("Nozim boboning 19 ta qo‘y va echkisi bor. Qo‘ylar 14 ta. Echkilar nechta?", "5",
            ["$14 + x = 19$.", "$x = 19 - 14 = 5$."], 11, "Nozim boboning jami 19 ta uy hayvoni"),
        num("Tovuqlarga 30 kg, o‘rdaklarga undan 10 kg kam don olindi. Jami necha kg?", "50",
            ["O‘rdaklarga: $30 - 10 = 20$.", "Jami: $30 + 20 = 50$."], 12, "Tovuqlar uchun 30 kg"),
        num("Tomoni 4 cm bo‘lgan kvadratning perimetri necha sm?", "16",
            ["$4 + 4 + 4 + 4 = 16$."], 12, "Tomoni 4 cm bo‘lgan kvadrat chizing"),
        num("$14 + (43 + 21) = ?$", "78",
            ["$43 + 21 = 64$.", "$14 + 64 = 78$."], 12, "24 + 22 + 32 14+ (43+ 21)"),
        ch("Katakda 4 ta jigarrang (J) va 5 ta kulrang (K) tovuq bor. Taqqoslang: J □ K", ["<", ">", "="],
           ["$4 < 5$."], 12, "Tovuq katagida 4 ta jigarrang", fig=one(12, 1)),
    ])

# 5-mavzu -------------------------------------------------------------
lesson(
    "Takrorlash: sonli va harfiy ifodalar",
    figures=B.figs(13, 14),
    cards=[
        card("Harfiy ifoda nimani bildiradi", "Boboning $a$ ta sigiri, $b$ ta qo‘yi, $c$ ta oti va $d$ ta echkisi bor.\n\n"
             "$a + b$ — sigir va qo‘ylar birgalikda; $a - b$ — sigirlar qo‘ylardan qanchaga ko‘p; "
             "$a + b + c + d$ — barcha hayvonlar.",
             13, "Quyidagi ifodalar nimani bildiradi", figs=[one(13, 1)]),
        card("Ifodaning qiymati", "Harf o‘rniga son qo‘yib, ifodaning qiymatini topamiz.\n\n"
             "$b = a - 7$ da $a = 14$ bo‘lsa, $b = 14 - 7 = 7$.",
             13, "ning qiymatini toping", figs=[one(13, 2)]),
    ],
    examples=[
        ex("Yashiringan so‘z",
           "$b = a - 7$. $a$: 14 (O‘), 27 (O), 39 (N), 9 (CH), 18 (P). Javoblarni o‘sish tartibida qo‘ying.",
           ["Javoblar: O‘ 7, O 20, N 32, CH 2, P 11.", "O‘sish tartibida: 2 CH, 7 O‘, 11 P, 20 O, 32 N."],
           "CHO‘PON", 13, "Javoblarni o‘sib borish tartibida qo'yib chiqing", fig=one(13, 2)),
    ],
    qs=[
        num("Tomonlari 5 cm, 3 cm va 4 cm bo‘lgan uchburchakning perimetri?", "12",
            ["$5 + 3 + 4 = 12$."], 13, "Uchburchaklarning perimetrlarini toping", fig=one(13, 3)),
        num("Tomonlari 4 cm, 4 cm va 5 cm bo‘lgan uchburchakning perimetri?", "13",
            ["$4 + 4 + 5 = 13$."], 13, "Uchburchaklarning perimetrlarini toping", fig=one(13, 3)),
        num("$a = 9$, $b = 2$ bo‘lsa, $a + b = ?$", "11",
            ["$9 + 2 = 11$."], 13, "ifodaning qiymatini"),
        num("Kecha 43 ta tuxum, bugun undan 2 ta ko‘p tuxum olindi. Ikki kunda nechta?", "88",
            ["Bugun: $43 + 2 = 45$.", "Jami: $43 + 45 = 88$."], 14, "Kecha tovuq katagidan 43 ta tuxum"),
        ch("Bitta otga 3 m joy kerak. Otxona 12 m. Unga 6 ta ot sig‘adimi?", ["Yo‘q, faqat 4 ta ot sig‘adi", "Ha, sig‘adi", "Faqat 3 ta ot sig‘adi"],
           ["Uchtalab sanaymiz: 3, 6, 9, 12 — 4 ta ot.", "6 ta otga $3 \\cdot 6 = 18$ m kerak bo‘lardi."], 14,
           "Otxonada bitta ot uchun 3 metr joy kerak", fig=one(14, 1)),
        ch("«27 va $m$ ning ayirmasi» qanday yoziladi?", ["$27 - m$", "$m - 27$", "$27 + m$"],
           ["Ayirmada birinchi son kamayuvchi: $27 - m$."], 14, "Harfiy va sonli ifodalarni yozing"),
        num("Sigir 7 l va 8 l sut berdi. 5 l qatiqqa, 4 l tvorogga olindi. Necha litr qoldi?", "6",
            ["$7 + 8 = 15$.", "$15 - 5 - 4 = 6$."], 14, "Sigir ertalab 7 litr"),
        num("$20 - (18 + 2) = ?$", "0",
            ["$18 + 2 = 20$.", "$20 - 20 = 0$."], 14, "Hisoblang. (1 2 -6 ) + 9"),
    ])

# 6-mavzu -------------------------------------------------------------
lesson(
    "Takrorlash: tenglama va uning yechimi",
    figures=B.figs(15, 16),
    cards=[
        card("Tenglama", "Noma’lum son harf bilan belgilangan tenglik — **tenglama**.\n\n"
             "Noma’lum qo‘shiluvchi: $x + 16 = 37$, $x = 37 - 16 = 21$.\n\n"
             "Noma’lum ayriluvchi: $98 - y = 47$, $y = 98 - 47 = 51$.",
             15, "tenglamaning yechimi", figs=[one(15, 1)]),
        card("Ikki usulda yechamiz", "Masalani tenglama bilan ham, amal bilan ham yechish mumkin.\n\n"
             "12 ta qushdan 3 tasi qirg‘iy: $3 + x = 12$, $x = 9$ yoki $12 - 3 = 9$.",
             15, "Masalani ikki usulda", figs=[one(15, 3)]),
    ],
    examples=[
        ex("Hayvonlar jadvali",
           "Yo‘lbarslar $x$ ta, sherlar 8 ta, bug‘ular 4 ta, jami 17 ta. Yo‘lbarslar nechta?",
           ["$x + 8 + 4 = 17$.", "$x + 12 = 17$, $x = 5$."],
           "5 ta", 16, "Jadval bo'yicha tenglamalar tuzing", fig=one(16, 2)),
    ],
    qs=[
        num("$z - 15 = 21$. $z = ?$", "36",
            ["Noma’lum kamayuvchi: $z = 21 + 15 = 36$."], 15, "Tenglamani yeching"),
        num("Hayvonot bog‘iga 12 ta qush keltirildi, 3 tasi qirg‘iy, qolgani kaklik. Kakliklar nechta?", "9",
            ["$12 - 3 = 9$."], 15, "Toshkent hayvonot bog'iga 12 ta", fig=one(15, 3)),
        num("$5$ dm $4$ cm $+ 2$ dm $5$ cm. Natijani santimetrda yozing.", "79",
            ["$54 + 25 = 79$ cm."], 15, "Natijani santimetrga o'girib yozing", unit="cm"),
        num("$9$ dm $5$ cm $- 7$ dm $3$ cm. Natijani santimetrda yozing.", "22",
            ["$95 - 73 = 22$ cm."], 15, "Natijani santimetrga o'girib yozing", unit="cm"),
        num("Har bir daraxtga kuniga 10 l suv. Kuniga 90 l suv sarflansa, nechta daraxt ekilgan?", "9",
            ["O‘ntalab sanaymiz: 10, 20, …, 90 — 9 marta."], 16, "Har kuni har bir daraxtni sug'orish uchun 10 litr",
            fig=one(16, 1)),
        num("97 o‘quvchi 3 avtobusda keldi. 1-avtobusda 30, 2-avtobusda undan 3 nafar ko‘p. 3-avtobusda nechta?", "34",
            ["2-avtobus: $30 + 3 = 33$.", "$30 + 33 = 63$, $97 - 63 = 34$."], 16, "Birinchi avtobusda 30 nafar"),
        num("$x - 31 = 42$. $x = ?$", "73",
            ["$x = 42 + 31 = 73$."], 16, "Katakchalar o'rniga harflar yozing"),
        num("$78 - x = 15$. $x = ?$", "63",
            ["$x = 78 - 15 = 63$."], 16, "Katakchalar o'rniga harflar yozing"),
    ])

# 7-mavzu -------------------------------------------------------------
lesson(
    "Takrorlash: o‘zaro teskari va mantiqiy masalalar",
    figures=B.figs(17, 18),
    cards=[
        card("Xona qo‘shiluvchilari", "Ikki xonali sonni o‘nliklar va birliklar yig‘indisi qilib yozamiz:\n\n"
             "$15 = 10 + 5$, $24 = 20 + 4$, $47 = 40 + 7$.",
             17, "xona qo'shiluvchilarining yig'indisi", figs=[one(17, 1)]),
        card("Teskari masalalar", "27 ta o‘yinchoq va 51 ta savatcha sotildi: $27 + 51 = 78$.\n\n"
             "Teskari masalalar: 78 ta ishdan 27 tasi o‘yinchoq — savatchalar $78 - 27 = 51$; "
             "51 tasi savatcha — o‘yinchoqlar $78 - 51 = 27$.",
             17, "teskari masalalar tuzing", figs=[one(17, 2)]),
    ],
    examples=[
        ex("Kim qayerga bordi?",
           "2-«A» Shimoliy Amerikaga bormadi, 2-«B» Sharqiy Osiyoga bordi. Hududlar: Sharqiy Osiyo, Shimoliy Amerika, Uzoq Sharq. 2-«D» qayerga bordi?",
           ["Sharqiy Osiyo — 2-«B».", "2-«A» Shimoliy Amerikaga bormagan — u Uzoq Sharqqa bordi.",
            "Qolgan Shimoliy Amerika — 2-«D»."],
           "Shimoliy Amerika", 17, "har bir sinf qayerga borganligini aniqlang", fig=one(17, 2)),
    ],
    qs=[
        num("Do‘konda 27 ta o‘yinchoq va 51 ta savatcha sotildi. Jami nechta?", "78",
            ["$27 + 51 = 78$."], 17, "Yodgorliklar do'konida"),
        num("Eman 35 m, yong‘oq 24 m. Eman yong‘oqdan necha metr baland?", "11",
            ["$35 - 24 = 11$."], 17, "Eman daraxtining balandligi 35 metr"),
        num("Yong‘oq 24 m, chinor 25 m. Yong‘oq chinordan necha metr past?", "1",
            ["$25 - 24 = 1$."], 17, "Eman daraxtining balandligi 35 metr"),
        num("Teng tomonli uchburchakning tomoni 4 cm. Perimetri?", "12",
            ["$4 + 4 + 4 = 12$."], 18, "teng tomonli uchburchakning"),
        num("Har bir tomonini 2 cm ga kamaytirsak, perimetr necha sm ga kamayadi?", "6",
            ["Uchta tomon, har biri 2 cm: $2 + 2 + 2 = 6$.", "Yangi perimetr: $2 + 2 + 2 = 6$; $12 - 6 = 6$."], 18,
            "Perimetr necha santimetrga kamaydi"),
        num("$2 + 5 + 7 = ?$", "14",
            ["$2 + 5 = 7$, $7 + 7 = 14$."], 18, "barcha tengliklarni tuzing"),
        num("Applikatsiyaga 21 ta olcha, 23 ta o‘rik bargi va bir nechta tok bargi — jami 55 ta. Tok bargi nechta?", "11",
            ["$21 + 23 = 44$.", "$55 - 44 = 11$."], 18, "olcha daraxti bargi, 23 ta o'rik"),
    ])

# 8-mavzu -------------------------------------------------------------
lesson(
    "Takrorlash: teskari masalalar va hisoblash",
    figures=B.figs(19, 20),
    cards=[
        card("Bitta tenglikdan to‘rtta misol", "$40 + 6 = 46$ dan: $6 + 40 = 46$, $46 - 6 = 40$, $46 - 40 = 6$.\n\n"
             "Yig‘indidan bitta qo‘shiluvchini ayirsak, ikkinchisi chiqadi.",
             19, "namunada keltirilgani kabi misollar yozing", figs=[one(19, 3)]),
        card("Harfli ifodalarni taqqoslash", "Songa qo‘shsak ortadi, ayirsak kamayadi:\n\n"
             "$a > a - 3$, $b < b + 7$, $b + 14 < b + 25$.\n\nNolni qo‘shish yoki ayirish sonni o‘zgartirmaydi: $m + 0 = m - 0$.",
             20, "d - 11 □ d - 12 m + 0 □ m - 0", figs=[one(20, 1)]),
    ],
    examples=[
        ex("O‘rgimchak va xonqizi",
           "O‘rgimchak + xonqizi = 14, o‘rgimchak − xonqizi = 2. O‘rgimchak + o‘rgimchak = ?",
           ["Yig‘indi va ayirmani qo‘shsak, ikkita o‘rgimchak chiqadi: $14 + 2 = 16$.", "O‘rgimchak 8, xonqizi 6."],
           "16", 19, "Teskari masalalar", fig=one(19, 1)),
    ],
    qs=[
        num("Fabrikaga 1-kuni 8, 2-kuni 12 yashik, 3-kuni esa birinchi va ikkinchi kunlardagidan 5 yashik ko‘p pilla keltirildi. Uch kunda nechta?", "45",
            ["1- va 2-kun: $8 + 12 = 20$.", "3-kun: $20 + 5 = 25$.", "Jami: $20 + 25 = 45$."], 19, "Ipakchilik fabrikasiga birinchi kuni 8"),
        num("$86 - 12 = ?$", "74", ["$86 - 12 = 74$."], 19, "Hisoblang. 45 + 21"),
        num("$79 - 30 = ?$", "49", ["$79 - 30 = 49$."], 19, "8 3 -4 2 37 + 20 7 9 -3 0"),
        num("Hammasi 68 ta hasharot: 14 tasi qo‘ng‘iz, qolgani kapalak. Kapalaklar nechta?", "54",
            ["$68 - 14 = 54$."], 20, "Chizmadan foydalanib teskari masalalar", fig=one(20, 1)),
        num("Asalari 49 ta hasharotni taklif etdi: 12 ta kapalak, 14 ta asalari, qolgani qo‘ng‘iz. Qo‘ng‘izlar nechta?", "23",
            ["$12 + 14 = 26$.", "$49 - 26 = 23$."], 20, "Asalari bayramga 49 ta hasharotni"),
        num("Jadval: $a = 24$ bo‘lsa, $a + a = ?$", "48",
            ["$24 + 24 = 48$."], 20, "Jadvalni daftaringizga", fig=one(20, 2)),
        ch("Taqqoslang: $d - 11 \\;\\square\\; d - 12$", [">", "<", "="],
           ["Kamroq ayirilsa, natija katta bo‘ladi: $11 < 12$."], 20, "d - 11 □ d - 12 m + 0 □ m - 0"),
    ])

finish()
