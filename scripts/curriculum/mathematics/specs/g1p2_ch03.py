"""Matematika 1-sinf, 2-qism: 59-65-mavzular (21 dan 100 gacha sonlar, taqqoslash, ikki xonali sonlarni qo‘shish). PDF 39-52."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 2)
one = B.one

start("math-uz-g1-p2", 3, "21 dan 100 gacha sonlar va ikki xonali sonlarni qo‘shish",
      "grade1/g1p2-ch03-100-gacha-sonlar.json", first=59)

LT = ["<", ">", "="]
GT = [">", "<", "="]
EQ = ["=", "<", ">"]

# 59-mavzu --------------------------------------------------------------
lesson(
    "21 dan 100 gacha bo‘lgan sonlar",
    figures=B.figs(39, 40),
    cards=[
        card("Sonlarning nomi", "20 dan keyingi ikki xonali sonlarning nomi (yaxlit sonlardan tashqari) **ikki so‘zdan** iborat.\n\nMasalan: 31 — o‘ttiz bir.",
             39, "20 dan keyin keladigan ikki xonali sonlarning nomi", figs=[one(39, 2)]),
        card("Yuzlik jadval", "Jadvalda o‘ngga yurilsa son **1 ga**, pastga yurilsa **10 ga** ortadi.",
             39, "Jadvaldan foydalanib, 42, 18, 56, 83 sonlarining", figs=[one(39, 3)]),
        card("Guruhlab sanash", "Ko‘p narsani sanashda ularni ikkitalab, beshtalab yoki o‘ntalab sanash qulay.",
             40, "ikkitalab, uchtalab, beshtalab yoki birdaniga", figs=[one(40, 2)]),
    ],
    examples=[
        ex("Uch xil yozuv",
           "«Qirq olti» sonini raqamlar bilan va o‘nlik-birlik bilan yozing.",
           ["Qirq — 4 o‘nlik, olti — 6 birlik.", "4 o‘nl. 6 birl. = 46."], "46", 39,
           "Sonlarni uchta usul bilan yozing", fig=one(39, 4)),
    ],
    qs=[
        num("42 sonidan keyin keladigan «qo‘shni» son qaysi?", "43", ["Jadvalda o‘ngga bir qadam: 1 ga ortiq.", "43."], 39,
            "Jadvaldan foydalanib, 42, 18, 56, 83 sonlarining", fig=one(39, 3)),
        num("Jadvalda 56 ning tagidagi son qaysi?", "66", ["Pastga yurilsa 10 ga ortadi.", "$56 + 10 = 66$."], 39,
            "Jadvaldan foydalanib, 42, 18, 56, 83 sonlarining", fig=one(39, 3)),
        num("«Ellik bir» raqamlar bilan qanday yoziladi?", "51", ["5 o‘nlik va 1 birlik.", "51."], 39,
            "Sonlarni uchta usul bilan yozing", fig=one(39, 4)),
        num("Sotuvchi tugmachalarni 5 talab sanadi. 40 ta tugmacha uchun nechta beshlik kerak?", "8",
            ["5, 10, 15, 20, 25, 30, 35, 40.", "8 ta beshlik."], 40, "sotuvchidan 40 ta tugmacha", fig=one(40, 4)),
        ch("20 dan beshtalab sanang: 20, 25, 30, ...", ["35", "31", "40"], ["Har safar 5 qo‘shiladi.", "$30 + 5 = 35$."], 40,
           "b) 20 dan boshlab, beshtalab;"),
        ch("Qaysi qator o‘ntalab to‘g‘ri sanalgan?", ["10, 20, 30, 40", "10, 11, 12, 13", "10, 20, 40, 30"],
           ["O‘ntalab sanaganda har safar 10 qo‘shiladi."], 40, "e) 10 dan 100 gacha o‘ntalab.", fig=one(40, 3)),
    ])

# 60-mavzu --------------------------------------------------------------
lesson(
    "21 dan 100 gacha sonlarning o‘qilishi va yozilishi",
    figures=B.figs(41, 42),
    cards=[
        card("Arab raqamlari", "Biz foydalanadigan raqamlar **arab raqamlari** deyiladi. Matematikaga oid ilk kitobni xorazmlik buyuk olim **Muhammad ibn Muso al-Xorazmiy** yozgan.",
             41, "Biz foydalanayotgan raqamlar arab raqamlari deyiladi.", figs=[one(41, 2)]),
        card("Qadimgi Misr raqamlari", "Misrda 1 — «tayoqcha» |, 10 — «tovoncha» ∩ bilan yozilgan. 6 ta tovoncha va 2 ta tayoqcha — 62.",
             41, "Sonlarni o‘qing va ularni raqamlar bilan yozing.", figs=[one(41, 3)]),
        card("Xona qo‘shiluvchilari", "Ikki xonali son — o‘nliklar va birliklar yig‘indisi: $29 = 20 + 9$.",
             41, "Sonlarni xona qo‘shiluvchilari yig'indisi ko'rinishida", figs=[one(41, 4)]),
    ],
    examples=[
        ex("Muzey chiptalari",
           "Chiptachi chiptalarni beshtalab sanadi: 5 + 5 + 5 + 5 + 5 + 5 + 5 + 5. Nechta chipta?",
           ["5, 10, 15, 20, 25, 30, 35, 40.", "8 ta beshlik — 40."], "40 ta", 42,
           "sanab berdi: 5 + 5 + 5 + 5 + 5 + 5 + 5 + 5."),
    ],
    qs=[
        num("Misrcha 5 ta tovoncha va 8 ta tayoqcha. Bu qaysi son?", "58", ["5 ta o‘nlik — 50.", "$50 + 8 = 58$."], 41,
            "Sonlarni o‘qing va ularni raqamlar bilan yozing.", fig=one(41, 3)),
        num("$37 = 30 + ?$", "7", ["37 da 3 o‘nlik va 7 birlik.", "7."], 41,
            "Sonlarni xona qo‘shiluvchilari yig'indisi ko'rinishida", fig=one(41, 4)),
        num("Albomning har qatorida 10 ta tanga. 5 ta qator to‘la. Nechta tanga?", "50",
            ["10 talab sanaymiz: 10, 20, 30, 40, 50.", "50 ta."], 42, "Albomning har bir qatoriga 10 ta tanga sig‘adi.", fig=one(42, 2)),
        num("29 dan keyin sanang: 29, 30, 31, ... 37. 33 dan keyin qaysi son?", "34", ["Har safar 1 qo‘shiladi.", "34."], 41,
            "Tartib bilan sanang:", fig=one(41, 5)),
        ch("Teskari tartibda: 52, 51, 50, ... Keyingisi?", ["49", "53", "40"], ["Teskari sanaganda 1 ayiriladi.", "$50 - 1 = 49$."], 41,
           "Teskari tartibda sanang:", fig=one(41, 5)),
        ch("46 sonini o‘nliklar va birliklarga ajrating.", ["40 va 6", "4 va 6", "60 va 4"], ["4 o‘nlik — 40.", "6 birlik — 6."], 42,
           "Sonlarni o'nliklar", fig=one(42, 1)),
    ])

# 61-mavzu --------------------------------------------------------------
lesson(
    "Sonlarning o‘qilishi va yozilishi: cho‘t",
    figures=B.figs(43, 44),
    cards=[
        card("Cho‘t", "Toshchalar tizilgan simli chorcho‘p **cho‘t** deyiladi. Har bir simdagi toshchalar nechta birlik, o‘nlik va yuzlik borligini ko‘rsatadi.",
             43, "Toshchalar tizilgan simli chorcho'p", figs=[one(43, 2)]),
        card("Cho‘tda son", "Birinchi cho‘tda 4 ta o‘nlik va 2 ta birlik belgilangan — bu 42.",
             43, "Cho'tlarda qanday sonlar belgilangan?", figs=[one(43, 4)]),
    ],
    examples=[
        ex("Aziz o‘ylagan son",
           "Sonda o‘nliklar soni 6 ga teng, birliklar esa 3 ta kam. Qaysi son?",
           ["O‘nliklar: 6.", "Birliklar: $6 - 3 = 3$.", "Son: 63."], "63", 44, "Unda o'nliklar soni 6 ga teng,"),
    ],
    qs=[
        num("$10 + 2 + 4 + 3 = ?$", "19", ["$10 + 2 = 12$, $12 + 4 = 16$.", "$16 + 3 = 19$."], 43,
            "Javoblarga mos harflardan qanday so‘z", fig=one(43, 3)),
        num("$3 + 4 + 5 + 6 = ?$", "18", ["$3 + 4 = 7$, $7 + 5 = 12$.", "$12 + 6 = 18$."], 43,
            "Javoblarga mos harflardan qanday so‘z", fig=one(43, 3)),
        num("$20 + 70 = ?$", "90", ["2 o‘nlik + 7 o‘nlik = 9 o‘nlik.", "90."], 44, "Misollarni yeching.", fig=one(44, 1)),
        num("$50 + 8 = ?$", "58", ["5 o‘nlik va 8 birlik.", "58."], 44, "Misollarni yeching.", fig=one(44, 1)),
        num("Har dastada 10 ta likopcha. Yuqori tokchada 2 dasta va 2 ta likopcha. Nechta likopcha?", "22",
            ["2 dasta — 20.", "$20 + 2 = 22$."], 44, "Har bir dastada 10 ta likopcha bor.", fig=one(44, 3)),
        ch("Javoblar harflari: 19 — A, 9 — B, 16 — A, 18 — K. Qanday so‘z chiqadi?", ["ABAK", "BAKA", "KABA"],
           ["$10 + 2 + 4 + 3 = 19$ → A; $18 - 4 - 3 - 2 = 9$ → B.", "$10 - 6 + 7 + 5 = 16$ → A; $3 + 4 + 5 + 6 = 18$ → K."], 43,
           "Javoblarga mos harflardan qanday so‘z", fig=one(43, 3)),
    ])

# 62-mavzu --------------------------------------------------------------
lesson(
    "Ikki xonali sonlarni taqqoslash",
    figures=B.figs(45, 46),
    cards=[
        card("Avval o‘nliklar", "Ikki xonali sonlarni taqqoslash **o‘nliklardan** boshlanadi. O‘nligi ko‘p son katta.\n\n$52 > 48$, chunki 5 o‘nlik > 4 o‘nlik.",
             45, "Ikki xonali sonlarni taqqoslash ulardagi o'nliklar", figs=[one(45, 2)]),
        card("O‘nliklar teng bo‘lsa", "O‘nliklar teng bo‘lsa, **birliklar** taqqoslanadi: $83 < 87$.",
             45, "birliklar soni taqqoslanadi.", figs=[one(45, 5)]),
    ],
    examples=[
        ex("Vitaminlar",
           "6 ta plastinkada 10 tadan tabletka bor. Aziz 30 kun, har kuni 2 tadan ichadi. Yetadimi?",
           ["Tabletkalar: 6 o‘nlik = 60.", "Kerak: 30 kun × 2 = 60 (2 talab sanasak: 2, 4, ..., 60).", "$60 = 60$ — yetadi."],
           "Ha, yetadi", 46, "vitaminlar Azizga 30 kunga yetadimi?", fig=one(46, 2)),
    ],
    qs=[
        ch("$34 \\;?\\; 84$", LT, ["3 o‘nlik < 8 o‘nlik.", "$34 < 84$."], 45, "Sonlarni taqqoslang.", fig=one(45, 5)),
        ch("$83 \\;?\\; 87$", LT, ["O‘nliklar teng.", "3 birlik < 7 birlik."], 45, "Sonlarni taqqoslang.", fig=one(45, 5)),
        ch("$39 \\;?\\; 37$", GT, ["O‘nliklar teng.", "9 > 7."], 45, "Sonlarni taqqoslang.", fig=one(45, 5)),
        num("85, 86, 87, 88, ... Nomerlarni tartib bilan yozing. 88 dan keyin qaysi nomer?", "89",
            ["Har bir keyingi nomer 1 ga katta.", "89."], 45, "Nomerlarni to‘g‘ri tartibda yozing.", fig=one(45, 3)),
        num("Navbatdagi bemorlar: 21, 27, 23, 24, 20, 26, 22, 25, 19. Eng kichik nomer qaysi?", "19",
            ["Hammasida 2 o‘nlik, faqat 19 da 1 o‘nlik.", "19."], 45, "Bemorlarni to‘g‘ri tartibda joylashtiring.", fig=one(45, 4)),
        ch("Termometrda 37 nima uchun qizil?", ["Sog‘lom odamning harorati", "Eng katta harorat", "Eng kichik harorat"],
           ["Sog‘lom odamning tana harorati taxminan 37°.", "Shuning uchun u qizil bilan ajratilgan."], 46,
           "Nima uchun 37 soni qizil rang bilan ajratilgan?", fig=one(46, 1)),
    ])

# 63-mavzu --------------------------------------------------------------
lesson(
    "Ikki xonali sonlarni qo‘shish",
    figures=B.figs(47, 48),
    cards=[
        card("Qo‘shish qoidasi", "Ikki xonali sonlarni qo‘shishda **birliklarni birliklarga**, **o‘nliklarni o‘nliklarga** qo‘shamiz.\n\n$13 + 45$: $3 + 5 = 8$, $10 + 40 = 50$ → 58.",
             47, "birliklarga, o‘nliklarni o‘nliklarga qo‘shamiz.", figs=[one(47, 2)]),
        card("O‘nlik va birlik bilan", "1 o‘nl. 3 birl. + 4 o‘nl. 5 birl. = 5 o‘nl. 8 birl. = 58.",
             47, "Sonlarni qo'shing.", figs=[one(47, 5)]),
    ],
    examples=[
        ex("Idishdagi suv",
           "Ona suvga 40 g tuz, 30 g shakar va 12 g limon kislotasi soldi. Hammasi necha gramm?",
           ["$40 + 30 = 70$.", "$70 + 12 = 82$."], "82 g", 47, "Ona bir litr suv quyilgan idishga 40 gramm tuz, 30 gramm",
           fig=one(47, 3)),
    ],
    qs=[
        num("Qutida 34 ta va 24 ta mix bor. Hammasi nechta?", "58", ["Birliklar: $4 + 4 = 8$.", "O‘nliklar: $30 + 20 = 50$.", "58."], 48,
            "Qutida hammasi bo‘lib nechta mix bor?", fig=one(48, 1)),
        num("11 litr havorang va 14 litr sariq bo‘yoq aralashtirildi. Necha litr bo‘ldi?", "25",
            ["$1 + 4 = 5$, $10 + 10 = 20$.", "25 litr."], 48, "Polini bo'yash uchun 11 litr havorang va 14 litr sariq"),
        num("5 o‘nl. 2 birl. + 2 o‘nl. 5 birl. = ?", "77", ["7 o‘nlik va 7 birlik.", "77."], 47, "Sonlarni qo'shing.", fig=one(47, 5)),
        num("Uchta bir xil olmos 90 ga teng. Bitta olmos nechaga teng?", "30", ["$30 + 30 + 30 = 90$.", "30."], 48,
            "Bo‘sh doirachalarni to‘ldiring.", fig=one(48, 4)),
        ch("Havorang va sariq bo‘yoq aralashsa qanday rang chiqadi?", ["yashil", "qizil", "binafsha"],
           ["Ko‘k va sariq aralashsa — yashil."], 48, "Polini bo'yash uchun 11 litr havorang va 14 litr sariq"),
        ch("7 ta uchburchak va 6 ta doira. Qaysi tenglik to‘g‘ri?", ["$7 + 6 = 13$", "$7 + 6 = 12$", "$13 - 7 = 7$"],
           ["$7 + 6 = 13$.", "$13 - 7 = 6$, $13 - 6 = 7$."], 48, "Shart asosida 4 ta tenglik tuzing", fig=one(48, 2)),
    ])

# 64-mavzu --------------------------------------------------------------
lesson(
    "Ikki xonali sonlarni qo‘shish: xonalar",
    figures=B.figs(49, 50),
    cards=[
        card("Xonalarga ajratish", "73 = 7 o‘nl. 3 birl. Birinchi raqam — o‘nliklar, ikkinchisi — birliklar.",
             49, "Namuna: 73 = 7 o‘nl. 3 birl.", figs=[one(49, 4)]),
        card("Yig‘indi", "$45 + 12$: $40 + 10 = 50$, $5 + 2 = 7$ → **57**.",
             50, "16 va 52 sonlari yig'indisi", figs=[one(50, 1)]),
    ],
    examples=[
        ex("Chiroqlar",
           "1-«A» sinfda 10 ta, 1-«B» da ham 10 ta, 1-«D» da bitta ortiq chiroq bor. Hammasi nechta?",
           ["1-«D»: $10 + 1 = 11$.", "$10 + 10 + 11 = 31$."], "31 ta", 49,
           "1-sinflarda hammasi bo‘lib nechta chiroq bor?", fig=one(49, 2)),
    ],
    qs=[
        num("$16 + 52 = ?$", "68", ["$6 + 2 = 8$.", "$10 + 50 = 60$.", "68."], 50, "16 va 52 sonlari yig'indisi", fig=one(50, 1)),
        num("$81 + 14 = ?$", "95", ["$1 + 4 = 5$.", "$80 + 10 = 90$.", "95."], 50, "81 va 14 sonlari yig'indisi", fig=one(50, 1)),
        num("96 da nechta o‘nlik bor?", "9", ["96 = 9 o‘nl. 6 birl."], 49, "Namuna: 73 = 7 o‘nl. 3 birl.", fig=one(49, 4)),
        num("$21 + 12 = ?$", "33", ["$1 + 2 = 3$, $20 + 10 = 30$.", "33."], 50,
            "Misollarni yeching va ularni qoida bo'yicha bo'yang:", fig=one(50, 5)),
        ch("$21 + 32 \\;?\\; 32 + 21$", EQ, ["Qo‘shiluvchilar o‘rni almashgan.", "Yig‘indi o‘zgarmaydi: $53 = 53$."], 50,
           "Misollarni yeching va ularni qoida bo'yicha bo'yang:", fig=one(50, 3)),
        ch("$72 \\;?\\; 73$", LT, ["O‘nliklar teng.", "2 < 3."], 50, "Misollarni yeching va ularni qoida bo'yicha bo'yang:", fig=one(50, 3)),
    ])

# 65-mavzu --------------------------------------------------------------
lesson(
    "Ikki xonali sonlarni qo‘shish: mashq",
    figures=B.figs(51, 52),
    cards=[
        card("Xona birliklari", "Son **xona birliklari** asosida hosil qilinadi: 3 o‘nlik va 4 birlik — 34.",
             51, "Son xona birliklari asosida hosil qilinadi", figs=[one(51, 2)]),
        card("Yig‘indi", "3 o‘nl. 4 birl. + 2 o‘nl. 5 birl. = 5 o‘nl. 9 birl. = 59.",
             51, "Yig'indilarni hisoblang.", figs=[one(51, 4)]),
    ],
    examples=[
        ex("Gul tuvaklari",
           "O‘qituvchilar 12 ta osiladigan tuvak va 21 ta kaktusni parvarish qiladi. Ular nechta tuvakni parvarish qiladi?",
           ["$2 + 1 = 3$.", "$10 + 20 = 30$.", "33 ta."], "33 ta", 51, "21 ta kaktusli tuvak va 45 ta boshqa", fig=one(51, 3)),
    ],
    qs=[
        num("1 o‘nl. 2 birl. + 5 o‘nl. 5 birl. = ?", "67", ["6 o‘nlik va 7 birlik.", "67."], 51, "Yig'indilarni hisoblang.", fig=one(51, 4)),
        num("$22 + 44 = ?$", "66", ["$2 + 4 = 6$, $20 + 40 = 60$.", "66."], 52, "3.Taqqoslang.", fig=one(52, 1)),
        num("$31 + ? = 92$", "61", ["Birliklar: $1 + 1 = 2$.", "O‘nliklar: $30 + 60 = 90$.", "61."], 52,
            "Topilgan sonlarni ortib borish tartibida joylashtiring.", fig=one(52, 3)),
        ch("$18 + 11 \\;?\\; 12 + 16$", GT, ["$18 + 11 = 29$.", "$12 + 16 = 28$.", "$29 > 28$."], 52, "3.Taqqoslang.", fig=one(52, 1)),
        ch("Topilgan sonlar o‘sish tartibida: 11 — D, 13 — A, 26 — R, 34 — A, 51 — X, 61 — T. Qanday so‘z?",
           ["DARAXT", "TARAXD", "DAXRAT"], ["Harflarni sonlar o‘sish tartibida o‘qiymiz.", "D-A-R-A-X-T."], 52,
           "Topilgan sonlarni ortib borish tartibida joylashtiring.", fig=one(52, 3)),
        ch("Anjir xurmodan, anor anjirdan ko‘p. Qaysi ko‘chat eng ko‘p?", ["anor", "anjir", "xurmo"],
           ["Anor > anjir > xurmo.", "Eng ko‘p — anor."], 52, "Anjir xurmodan, anor esa anjirdan ko‘p ekildi."),
    ])

finish()
