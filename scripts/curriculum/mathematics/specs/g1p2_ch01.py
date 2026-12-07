"""Matematika 1-sinf, 2-qism: 42-49-mavzular (11 dan 20 gacha sonlar). PDF 5-20."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 2)
one = B.one

start("math-uz-g1-p2", 1, "11 dan 20 gacha sonlar", "grade1/g1p2-ch01-11-20-sonlar.json", first=42)

LT = ["<", ">", "="]
GT = [">", "<", "="]

# 42-mavzu --------------------------------------------------------------
lesson(
    "11 dan 20 gacha bo‘lgan sonlar",
    figures=B.figs(5, 6),
    cards=[
        card("Ikki xonali sonlar", "11 dan 20 gacha sonlar — **ikki xonali** sonlar. Ularda o‘nliklar va birliklar bor.",
             5, "ikki xonali sonlar", figs=[one(5, 1)]),
        card("Sonlarning nomi", "11 — o‘n bir, 12 — o‘n ikki, ... , 19 — o‘n to‘qqiz, 20 — yigirma. Har birida 1 ta o‘nlik bor.",
             5, "To'liq o'nliklarni ajrating va sonlarni yozing,", figs=[one(5, 3)]),
        card("Bir son — har xil yozuv", "O‘n bir: 11 = 1 o‘nlik 1 birlik = $10 + 1$.",
             6, "Bitta sonni har xil ko'rinishda qanday yozish mumkin", figs=[one(6, 1)]),
    ],
    examples=[
        ex("Nechta daraxt?",
           "Rasmda yuqori qatorda 10 ta, pastki qatorda 6 ta daraxt bor. Hammasi nechta?",
           ["10 ta — bu 1 o‘nlik.", "$10 + 6 = 16$."], "16 ta", 5, "Bu yerda nechta daraxt bor?", fig=one(5, 2)),
    ],
    qs=[
        num("Rasmda nechta o‘tin-tarasha bor?", "12", ["10 ta va yana 2 ta.", "$10 + 2 = 12$."], 6,
            "Yig‘ilgan barglardan ekologik toza o‘tin tayyorlandi.", fig=one(6, 2)),
        num("$14 + 2 = ?$", "16", ["14 dan o‘ngga 2 qadam: 15, 16.", "16."], 6,
            "Chizg‘ich yordamida amallarni bajaring.", fig=one(6, 3)),
        num("Bog‘bon olma bog‘iga 10 ta, olxo‘ri bog‘iga 8 ta barg uyumini ko‘mdi. Hammasi nechta?", "18",
            ["$10 + 8$.", "18 ta."], 6, "Bog‘bon olma bog‘iga daraxtlardan tushgan", fig=one(6, 4)),
        num("Xonadonlarni raqamlash uchun 15 ta raqam olindi. Yo‘lakda nechta xonadon bor?", "12",
            ["1 dan 9 gacha — 9 ta raqam.", "10, 11, 12 — yana 6 ta raqam: $9 + 6 = 15$.", "12 ta xonadon."], 6,
            "Birinchi yo'lakdagi xonadonlarni nomerlash uchun 15 ta"),
        ch("O‘n uch qanday yoziladi?", ["13", "31", "103"], ["1 o‘nlik va 3 birlik.", "13."], 6,
           "Bitta sonni har xil ko'rinishda qanday yozish mumkin"),
        ch("20 soni qanday o‘qiladi?", ["yigirma", "o‘n", "o‘n ikki"], ["20 — ikki o‘nlik.", "U «yigirma» deb o‘qiladi."], 5,
           "To'liq o'nliklarni ajrating va sonlarni yozing,", fig=one(5, 3)),
    ])

# 43-mavzu --------------------------------------------------------------
lesson(
    "11 dan 20 gacha bo‘lgan sonlarning o‘nlikda yozilishi",
    figures=B.figs(7, 8),
    cards=[
        card("Xonalar", "Ikki xonali son ikkita raqam bilan yoziladi. Birinchi raqam — nechta **o‘nlik**, ikkinchisi — nechta **birlik**.\n\n$10 + 3 = 13$: 1 — o‘nlar xonasida, 3 — birlar xonasida.",
             7, "Ikki xonali sonlar ikkita raqam bilan yoziladi.", figs=[one(7, 3)]),
        card("Gullar", "10 ta qizil va 3 ta oq gul: $10 + 3 = 13$.",
             7, "Hovlida hammasi bo'lib nechta gul bor?", figs=[one(7, 2)]),
        card("Har xil yozuv", "O‘n yetti: 17 = 1 o‘nlik 7 birlik = $10 + 7$.",
             8, "Sonni har xil usullarda tasvirlang.", figs=[one(8, 1)]),
    ],
    examples=[
        ex("Yo‘lga necha minut?",
           "Alisher uydan chorrahagacha 10 minut, chorrahadan maktabgacha 8 minut yurdi. Hammasi necha minut?",
           ["$10 + 8$.", "1 o‘nlik va 8 birlik — 18."], "18 minut", 8, "Alisher uydan chorrahagacha 10 minut"),
    ],
    qs=[
        num("Hovlida hammasi bo‘lib nechta gul bor?", "13", ["10 ta qizil, 3 ta oq.", "$10 + 3 = 13$."], 7,
            "Hovlida hammasi bo'lib nechta gul bor?", fig=one(7, 2)),
        num("Rasmda nechta nok bor?", "12", ["Har qatorda 6 tadan.", "$6 + 6 = 12$."], 7,
            "Har bir rasmdagi to'liq o'nliklarni", fig=one(7, 4)),
        num("Rasmda nechta qulupnay bor?", "15", ["Uch qatorda 5 tadan.", "$10 + 5 = 15$."], 7,
            "Har bir rasmdagi to'liq o'nliklarni", fig=one(7, 4)),
        num("$16 = 10 + ?$", "6", ["16 da 1 o‘nlik va 6 birlik.", "6."], 7,
            "Sonlarni o'nliklar va birliklar yig'indisi shaklida yozing"),
        ch("19 sonida nechta o‘nlik va nechta birlik bor?", ["1 o‘nlik 9 birlik", "9 o‘nlik 1 birlik", "19 birlik 0 o‘nlik"],
           ["Birinchi raqam — o‘nliklar: 1.", "Ikkinchi raqam — birliklar: 9."], 7, "Ikki xonali sonlar ikkita raqam bilan yoziladi."),
        ch("O‘n ikki qanday yoziladi?", ["$10 + 2$", "$2 + 2$", "$10 + 12$"],
           ["O‘n ikki — 1 o‘nlik 2 birlik.", "$10 + 2 = 12$."], 8, "Sonni har xil usullarda tasvirlang.", fig=one(8, 1)),
    ])

# 44-mavzu --------------------------------------------------------------
lesson(
    "11 va 12 sonlari",
    figures=B.figs(9, 10),
    cards=[
        card("11 ning tarkibi", "$1 + 10$, $2 + 9$, $3 + 8$, $4 + 7$, $5 + 6$ — hammasi 11.",
             9, "11 va 12 sonlarining tarkibi", figs=[one(9, 2)]),
        card("12 ning tarkibi", "$11 + 1$, $10 + 2$, $9 + 3$, $8 + 4$, $7 + 5$, $6 + 6$ — hammasi 12.",
             9, "11 va 12 sonlarining tarkibini o'rganing.", figs=[one(9, 4)]),
        card("Chizg‘ichda hisoblaymiz", "$11 + 5$: 11 dan o‘ngga 5 qadam — 16.",
             10, "Chizg'ich yordamida yig‘indini hisoblang.", figs=[one(10, 1)]),
    ],
    examples=[
        ex("Necha tur yo‘qoladi?",
           "Yer yuzida har kuni hayvonlarning 6 turi yo‘qolib ketadi. 2 kunda necha turi yo‘qoladi?",
           ["Birinchi kun — 6, ikkinchi kun — 6.", "$6 + 6 = 12$."], "12 turi", 9, "Yer yuzida har kuni hayvonlarning 6 turi"),
    ],
    qs=[
        num("1 ta katta daraxt o‘rniga 6 ta ko‘chat ekiladi. 2 ta katta daraxtni kesgan odam nechta ko‘chat ekishi kerak?", "12",
            ["$6 + 6$.", "12 ta."], 10, "Ikkita katta daraxtni kesgan odam", fig=one(10, 2)),
        num("Madina nechta gulga suv quyishi kerak?", "12", ["Yuqorida 9 ta, pastda 3 ta.", "$9 + 3 = 12$."], 10,
            "Madina nechta gulga suv quyishi kerak?", fig=one(10, 3)),
        num("18 ta shar shishirilishi kerak. 8 tasi shishirildi. Nechta qoldi?", "10", ["$18 - 8$.", "10 ta."], 10,
            "Tug‘ilgan kunga 18 ta shar shishirilishi kerak."),
        num("$12 - 4 = ?$", "8", ["12 dan 4 qadam orqaga.", "8."], 10, "Chizg'ich yordamida yig‘indini hisoblang.", fig=one(10, 1)),
        num("Zafar 10 dan 20 gacha sonlarni yozdi. U 1 raqamini necha marta yozgan?", "11",
            ["10, 12, 13, ... , 19 — har birida bitta 1: 9 marta.", "11 da ikkita 1: yana 2 marta.", "$9 + 2 = 11$."], 10,
            "U 1 raqamini necha marta yozgan?"),
        ch("Qaysi yig‘indi 12 ga teng emas?", ["$7 + 4$", "$8 + 4$", "$6 + 6$"],
           ["$8 + 4 = 12$, $6 + 6 = 12$.", "$7 + 4 = 11$."], 9, "11 va 12 sonlarining tarkibini o'rganing.", fig=one(9, 4)),
    ])

# 45-mavzu --------------------------------------------------------------
lesson(
    "13 va 14 sonlari",
    figures=B.figs(11, 12),
    cards=[
        card("13 ning tarkibi", "$12 + 1$, $11 + 2$, $10 + 3$, $9 + 4$, $8 + 5$, $7 + 6$ — hammasi 13.",
             11, "13 va 14 sonlarining tarkibi", figs=[one(11, 2)]),
        card("14 ning tarkibi", "$13 + 1$, $12 + 2$, ... , $7 + 7$ — hammasi 14.",
             11, "13 va 14 sonlarining tarkibini o‘rganing.", figs=[one(11, 4)]),
        card("Quyosh batareyasi", "Quyosh batareyasi quyosh nurlari yordamida elektr energiyasi ishlab chiqaradi.",
             12, "Quyosh batareyasi quyosh nurlari", figs=[one(12, 1)]),
    ],
    examples=[
        ex("Batareya necha kun ishladi?",
           "14 kunning 9 kuni yomg‘irli, qolgani quyoshli bo‘ldi. Quyosh batareyasi necha kun ishlagan?",
           ["Quyoshli kunlar: $14 - 9$.", "$14 - 9 = 5$."], "5 kun", 12, "14 kunning 9 kuni yomg'irli", fig=one(12, 2)),
    ],
    qs=[
        num("Nurlan jami necha kun ob-havoni kuzatdi?", "14", ["Quyoshli 6 kun, yomg‘irli 8 kun.", "$6 + 8 = 14$."], 11,
            "U jami necha kun ob-havoni kuzatdi?", fig=one(11, 3)),
        num("Tomchilarda qaysi son tushib qolgan? (11 dan 19 gacha)", "16",
            ["Bor: 11, 12, 13, 14, 15, 17, 18, 19.", "16 yo‘q."], 12, "Qaysi son tushirib qoldirilgan?", fig=one(12, 3)),
        num("$? + 8 = 14$", "6", ["$14 - 8$.", "6."], 12, "Bo'shliqlami to'ldiring."),
        num("$14 - ? = 9$", "5", ["$14 - 9$.", "5."], 12, "Bo'shliqlami to'ldiring."),
        num("Aziz, Lola va Said turli sondagi bulut chizdi. Hammasi 6 ta. Eng ko‘p chizgan bola nechta chizgan?", "3",
            ["Turli sonlar: 1, 2 va 3.", "$1 + 2 + 3 = 6$. Eng ko‘pi — 3."], 12, "bo'lib 6 ta bulut bo‘lsa,", fig=one(12, 5)),
        ch("Qaysi yig‘indi 13 ga teng?", ["$7 + 6$", "$7 + 7$", "$6 + 6$"],
           ["$7 + 7 = 14$, $6 + 6 = 12$.", "$7 + 6 = 13$."], 11, "13 va 14 sonlarining tarkibini o‘rganing.", fig=one(11, 4)),
    ])

# 46-mavzu --------------------------------------------------------------
lesson(
    "15 va 16 sonlari",
    figures=B.figs(13, 14),
    cards=[
        card("15 va 16 ning tarkibi", "$8 + 7 = 15$, $9 + 6 = 15$. $8 + 8 = 16$, $9 + 7 = 16$.",
             13, "15 va 16 sonlarining tarkibi", figs=[one(13, 2)]),
        card("Barglar", "Qatorda 15 ta barg: 5 ta yumaloq, 4 ta qirrali yashil va 6 ta sariq-qizil barg.",
             13, "Ilhom barglarni qutilarga solmoqda.", figs=[one(13, 3)]),
        card("Ifodalarni bo‘yaymiz", "Qiymati 14, 15 yoki 16 bo‘lgan ifodalar o‘z rangiga bo‘yaladi.",
             13, "Qaysi ifoda bo'yalmasdan qoldi?", figs=[one(13, 4)]),
    ],
    examples=[
        ex("Chinorning boshqa nomi",
           "Hisoblang va harflarni o‘sish tartibida qo‘ying: A $15 - 10$, L $16 - 14$, P $15 - 14$, A $15 - 4$, N $16 - 3$, T $16 - 6$.",
           ["A = 5, L = 2, P = 1, A = 11, N = 13, T = 10.", "O‘sish tartibi: 1, 2, 5, 10, 11, 13.", "P, L, A, T, A, N."],
           "PLATAN", 14, "chinor daraxtining boshqacha nomini toping.", fig=one(14, 1)),
    ],
    qs=[
        num("Qatorda hammasi bo‘lib nechta barg bor?", "15", ["$5 + 4 + 6$.", "15 ta."], 13,
            "Ilhom barglarni qutilarga solmoqda.", fig=one(13, 3)),
        num("Bo‘yalmay qolgan ifoda $6 + 7$. Uning qiymati nechaga teng?", "13", ["$6 + 7 = 13$.", "13 — 14, 15, 16 emas."], 13,
            "Qaysi ifoda bo'yalmasdan qoldi?", fig=one(13, 4)),
        num("Terak 10 yil avval ekilgan, chinor esa undan 6 yil oldin. Chinor necha yoshda?", "16",
            ["$10 + 6$.", "16 yosh."], 14, "Maktab hovlisiga 10 yil avval terak ekishgan, undan 6 yil"),
        num("$16 - 3 = ?$", "13", ["16 dan 3 qadam orqaga.", "13."], 14, "chinor daraxtining boshqacha nomini toping."),
        ch("Natijalarni kamayish tartibida yozing: Q $16 - 1$, A $15 - 1$, R $15 - 3$, A $16 - 6$, G‘ $19 - 10$, A $16 - 10$, Y $15 - 11$. Qaysi so‘z chiqadi?",
           ["QARAG‘AY", "QARAY", "AYRAG‘"],
           ["Q = 15, A = 14, R = 12, A = 10, G‘ = 9, A = 6, Y = 4.", "Kattadan kichikka: Q, A, R, A, G‘, A, Y."], 14,
           "Natijalarni kamayish tartibida yozing.", fig=one(14, 2)),
        ch("Qaysi ifodaning qiymati 16?", ["$7 + 9$", "$8 + 7$", "$9 + 5$"],
           ["$8 + 7 = 15$, $9 + 5 = 14$.", "$7 + 9 = 16$."], 13, "Qaysi ifoda bo'yalmasdan qoldi?", fig=one(13, 4)),
    ])

# 47-mavzu --------------------------------------------------------------
lesson(
    "17 va 18 sonlari",
    figures=B.figs(15, 16),
    cards=[
        card("17 va 18 ning tarkibi", "$9 + 8 = 17$, $10 + 7 = 17$. $9 + 9 = 18$, $10 + 8 = 18$.",
             15, "17 va 18 sonlarining tarkibi", figs=[one(15, 2)]),
        card("Daraxt misollari", "Ildizdan uchigacha misollarni yechamiz: $1 + 2 = 3$, $3 + 5 = 8$, $8 + 2 = 10$, ...",
             15, "Sinfdoshingiz bilan musobaqalashing.", figs=[one(15, 4)]),
        card("Ifoda va qiymat", "$11 + 4 = 15$, $7 + 3 = 10$, $12 + 6 = 18$, $10 + 2 = 12$, $5 + 8 = 13$, $8 + 9 = 17$, $2 + 5 = 7$.",
             16, "Chiziq yordamida ifodani uning qiymati bilan tutashtiring.", figs=[one(16, 1)]),
    ],
    examples=[
        ex("Nechta archa?",
           "Yo‘l bo‘yida 9 ta zarang o‘sadi. Har ikki zarang orasiga bittadan archa ekiladi. Nechta archa kerak? Hammasi nechta daraxt bo‘ladi?",
           ["9 ta zarang orasida 8 ta oraliq bor.", "Archa — 8 ta.", "$9 + 8 = 17$."], "8 ta archa, 17 ta daraxt", 15,
           "Zaranglar orasiga archalarni tasvirlang.", fig=one(15, 3)),
    ],
    qs=[
        num("1 tup terak 7 tup archa qancha kislorod chiqarsa, shuncha chiqaradi. 2 tup terakni necha tup archaga almashtirish mumkin?", "14",
            ["$7 + 7$.", "14 tup."], 16, "7 tup archa qancha kislorod chiqarsa, 1 tup terak", fig=one(16, 2)),
        num("O‘tgan yili terakning bo‘yi 16 m edi. Bir yilda yana 2 m o‘sdi. Hozir bo‘yi necha metr?", "18",
            ["$16 + 2$.", "18 m."], 16, "16 m ga teng edi.", fig=one(16, 3), unit="m"),
        num("$8 + 9 = ?$", "17", ["$8 + 2 = 10$, yana 7.", "17."], 16,
            "Chiziq yordamida ifodani uning qiymati bilan tutashtiring.", fig=one(16, 1)),
        num("$10 + 7 = ?$", "17", ["1 o‘nlik va 7 birlik.", "17."], 15, "Sinfdoshingiz bilan musobaqalashing.", fig=one(15, 4)),
        ch("$12 + 6$ ning qiymati qaysi?", ["18", "17", "16"], ["12 dan 6 qadam oldinga.", "18."], 16,
           "Chiziq yordamida ifodani uning qiymati bilan tutashtiring.", fig=one(16, 1)),
        ch("Qaysi yig‘indi 18 ga teng?", ["$9 + 9$", "$9 + 8$", "$10 + 7$"],
           ["$9 + 8 = 17$, $10 + 7 = 17$.", "$9 + 9 = 18$."], 15, "17 va 18 sonlarining tarkibi", fig=one(15, 2)),
    ])

# 48-mavzu --------------------------------------------------------------
lesson(
    "19 va 20 sonlari",
    figures=B.figs(17, 18),
    cards=[
        card("19 va 20", "19 — 1 o‘nlik va 9 birlik. 20 — 2 o‘nlik.",
             17, "19 va 20 sonlarining tarkibi", figs=[one(17, 2)]),
        card("Juft va toq", "0, 2, 4, 6, 8 bilan tugaydigan sonlar — **juft**. 1, 3, 5, 7, 9 bilan tugaydigan sonlar — **toq**.",
             18, "0, 2, 4, 6, 8 raqamlari bilan tugaydigan", figs=[one(18, 1)]),
        card("Gullar", "Binafsharang gullar: 7 va 6 — 13 ta. Qizil gullar: 9 va 8 — 17 ta. 13 ham, 17 ham toq son.",
             18, "Ikkita bir xil gulni qo‘shib juftlang.", figs=[one(18, 2)]),
    ],
    examples=[
        ex("Nechta atirgul?",
           "Bog‘bon 10 ta oq va 10 ta qizil atirgul kesib oldi. Hammasi nechta?",
           ["10 — 1 o‘nlik, yana 10 — yana 1 o‘nlik.", "$10 + 10 = 20$."], "20 ta", 17,
           "Bog'bon bog'dan 10 ta oq va 10 ta qizil atirgul kesib oldi", fig=one(17, 3)),
    ],
    qs=[
        num("Tokchalarda hammasi bo‘lib nechta xona guli bor?", "12", ["Yuqorida 8 ta, pastda 4 ta.", "$8 + 4 = 12$."], 18,
            "nechta xona gullari bor?", fig=one(18, 3)),
        num("Gullar teng bo‘lishi uchun yuqoridan pastga nechta gul olib qo‘yish kerak?", "2",
            ["12 ta gul — 6 tadan bo‘lishi kerak.", "Yuqorida 8 ta: $8 - 6 = 2$."], 18, "nechta gulni olib", fig=one(18, 3)),
        num("Nechta binafsharang gul chizilgan?", "13", ["$7 + 6$.", "13 ta."], 18,
            "Ikkita bir xil gulni qo‘shib juftlang.", fig=one(18, 2)),
        num("8 va 10 sonlarining yig‘indisi nechaga teng?", "18", ["$8 + 10 = 18$.", "17 emas — bu xato edi."], 18,
            "8 va 10 sonlarining yig'indisi 17 ga teng."),
        ch("Qaysi son juft?", ["16", "17", "19"], ["16 — 6 bilan tugaydi.", "6 juft raqam."], 18,
           "0, 2, 4, 6, 8 raqamlari bilan tugaydigan"),
        ch("12 ni to‘g‘ri yozing.", ["$12 = 10 + 2$", "$12 = 20 + 1$", "$12 = 10 + 1$"],
           ["12 — 1 o‘nlik 2 birlik.", "$10 + 2 = 12$."], 18, "Berilgan ma’lumotlardagi xatoni toping."),
    ])

# 49-mavzu --------------------------------------------------------------
lesson(
    "Sonlarni taqqoslash",
    figures=B.figs(19, 20),
    cards=[
        card("Taqqoslash", "Sonlarni tarkibi va sonlar qatoridagi o‘rni bo‘yicha taqqoslaymiz: $16 > 13$, $13 < 14$, $13 = 13$.",
             19, "Sonlarni taqqoslash", figs=[one(19, 2)]),
        card("Chizg‘ichda", "Chizg‘ichda o‘ngdagi son katta: 18 son 10 dan o‘ngda, $18 > 10$.",
             19, "Chizg'ichdan foydalanib sonlarni", figs=[one(19, 5)]),
        card("Rasmlar yordamida", "Katta doira — 10, kichik doira — 1: $11 < 15$, $14 < 19$, $15 > 12$.",
             19, "Rasmlar yordamida taqqoslang.", figs=[one(19, 4)]),
    ],
    examples=[
        ex("Qaysi tovuq?",
           "Oq tovuq bir oyda 17 ta, kokilli tovuq 13 ta tuxum qo‘yadi. Ko‘proq tuxum uchun qaysi tovuqni ko‘paytirish kerak?",
           ["17 va 13 da o‘nliklar teng: 1 tadan.", "Birliklar: $7 > 3$.", "$17 > 13$."], "Oq tovuqni", 19,
           "Oq tovuq bir oyda 17 ta tuxum qo‘yadi", fig=one(19, 3)),
    ],
    qs=[
        num("Fermer 1 ta xo‘roz, 9 ta olachipor, 1 ta qora va 8 ta oq tovuq oldi. Hammasi nechta parranda?", "19",
            ["$1 + 9 = 10$.", "$10 + 1 + 8 = 19$."], 20, "Fermer 1 ta xo'roz, 9 ta olachipor, 1 ta qora va 8 ta oq"),
        num("Tovuqxona 20 ta parrandaga mo‘ljallangan, fermerda 19 ta. Nechta joy bo‘sh qoladi?", "1",
            ["$20 - 19$.", "1 ta joy — yangi tovuqxona kerak emas."], 20, "Fermer 1 ta xo'roz, 9 ta olachipor, 1 ta qora va 8 ta oq"),
        ch("11 ... 15", LT, ["Birliklar: $1 < 5$.", "$11 < 15$."], 19, "Rasmlar yordamida taqqoslang.", fig=one(19, 4)),
        ch("15 ... 12", GT, ["Birliklar: $5 > 2$.", "$15 > 12$."], 19, "Rasmlar yordamida taqqoslang.", fig=one(19, 4)),
        ch("8 ... 16", LT, ["8 — bir xonali, 16 — ikki xonali.", "$8 < 16$."], 19, "Chizg'ichdan foydalanib sonlarni", fig=one(19, 5)),
        ch("18 ... 10", GT, ["18 chizg‘ichda 10 dan o‘ngda.", "$18 > 10$."], 19, "Chizg'ichdan foydalanib sonlarni", fig=one(19, 5)),
    ])

finish()
