"""Matematika 1-sinf, 3-qism: 14-17-mavzular (sonni orttirish va kamaytirishga doir masalalar). PDF 28-35.
12-13-mavzular (1-nazorat ishi) kitobda alohida sahifaga ega emas."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 3)
one = B.one

start("math-uz-g1-p3", 3, "Sonni orttirish va kamaytirishga doir masalalar",
      "grade1/g1p3-ch03-orttirish-kamaytirish.json", first=14)

HDR = "Sonni orttirish va kamaytirishga doir masalalar"

# 14-mavzu --------------------------------------------------------------
lesson(
    "«… ta ko‘p» va «… ta kam» masalalari",
    figures=B.figs(28, 29),
    cards=[
        card("… ta ortiq (+)", "«… ta **ko‘p**» yoki «… ta **ortiq**» — sonni orttiramiz, ya’ni **qo‘shamiz**.\n\n"
             "Azizada 6 ta qalam, Umidada 4 ta ko‘p: $6 + 4 = 10$.",
             28, "Azizaning qalamlaridan 4 ta ko‘p", figs=[one(28, 1), one(28, 3)]),
        card("… ta kam (−)", "«… ta **kam**» — sonni kamaytiramiz, ya’ni **ayiramiz**.\n\n"
             "Azizada 6 ta qalam, Sardorda 2 ta kam: $6 - 2 = 4$.",
             29, "Azizaning qalamlaridan 2 ta kam", figs=[one(29, 1)]),
    ],
    examples=[
        ex("Kitob tokchalari",
           "Yuqori tokchada 7 ta darslik bor. Pastki tokchada 4 ta ko‘p. Pastki tokchada nechta darslik bor?",
           ["«4 ta ko‘p» — qo‘shamiz.", "$7 + 4 = 11$."], "11 ta", 28,
           "Shkafning yuqori tokchasida 7 ta darslik turibdi"),
    ],
    qs=[
        num("Chap qatorda 6 ta stol. O‘ng qatorda bitta kam. O‘ng qatorda nechta stol?", "5",
            ["«Bitta kam» — ayiramiz.", "$6 - 1 = 5$."], 29, "Chap qatorda 6 ta stol bor"),
        num("38 ni 10 taga orttiring.", "48", ["$38 + 10 = 48$."], 29, "Sonlarni 10 taga orttiring", fig=one(29, 3)),
        num("63 ni 10 taga kamaytiring.", "53", ["$63 - 10 = 53$."], 29, "Sonlarni 10 taga kamaytiring", fig=one(29, 3)),
        num("Birinchi rasmda 6 ta kompyuter, ikkinchisida 2 ta ko‘p. Ikkinchi rasmda nechta?", "8",
            ["$6 + 2 = 8$."], 28, "Azizaning qalamlaridan 4 ta ko‘p", fig=one(28, 2)),
        ch("Bo‘sh katakka mos rangli katakdagi sondan 1 ta katta son yoziladi. 92 ning yonidagi bo‘sh katakka qaysi son?",
           ["93", "91", "102", "82"], ["1 ta katta — 1 qo‘shamiz.", "$92 + 1 = 93$."], 29,
           "Har bir bo‘sh katakka uning rangiga mos katakdagi sondan", fig=one(29, 2)),
        ch("«Sardorning qalamlari Azizanikidan 2 ta kam» bo‘lsa, qaysi amal bajariladi?", ["Ayirish", "Qo‘shish", "Hech qanday"],
           ["«Kam» — ayiramiz."], 29, "Sardorning qalamlari esa"),
    ])

# 15-mavzu --------------------------------------------------------------
lesson(
    "Sonni bir necha birlikka orttirish va kamaytirish",
    figures=B.figs(30, 31),
    cards=[
        card("Qanday son?", "«52 dan 17 ta ortiq» — $52 + 17 = 69$.\n\n«49 dan 18 ta kam» — $49 - 18 = 31$.",
             30, "Bu son 52 dan 17 ta ortiq", figs=[one(30, 1)]),
        card("O‘sish va kamayish", "O‘sish tartibi: 1, 3, 5, 7, 9 — har bir keyingi son **2 taga ortadi**.\n\n"
             "Kamayish tartibi: 25, 20, 15, 10, 5 — har bir keyingi son **5 taga kamayadi**.",
             31, "Sonlarni o'sish tartibida yozing"),
    ],
    examples=[
        ex("Murakkab topshiriqlar",
           "Bolalar 10 ta sodda va ulardan 3 ta kam murakkab topshiriqni bajardi. Nechta murakkab topshiriq bajarilgan?",
           ["«3 ta kam» — ayiramiz.", "$10 - 3 = 7$."], "7 ta", 31, "Bolalar 10 ta sodda va ulardan 3 ta kam murakkab"),
    ],
    qs=[
        num("Tanlovda 15 nafar qiz qatnashdi. O‘g‘il bolalar 4 nafar kam. Nechta o‘g‘il bola?", "11",
            ["$15 - 4 = 11$."], 31, "tanlovida 15 nafar qiz"),
        num("Bu son 70 dan 20 ta ortiq. Qaysi son?", "90", ["$70 + 20 = 90$."], 30, "Bu son 70 dan 20 ta ortiq"),
        num("Bu son 49 dan 18 ta kam. Qaysi son?", "31", ["$49 - 18 = 31$."], 30, "Bu son 49 dan 18 ta kam"),
        num("To‘garakda 14 bola. O‘g‘il bolalar qizlardan ko‘p. Qizlar ko‘pi bilan necha nafar bo‘lishi mumkin?", "6",
            ["$14 = 7 + 7$ bo‘lsa, teng bo‘lib qoladi.", "Qizlar 7 dan kam: ko‘pi bilan 6 ($8 + 6 = 14$)."], 30,
            "Informatika to‘garagiga 14 nafar bola qatnashadi", fig=one(30, 2)),
        ch("Xabardagi ortiqcha belgilarni olib tashlang: «!7A23V9%V61A5?L// >O‘(6Y4L54A-, 9K*E%2Y1>I<5N2! #S68O‘1 Y1@L!5A?.»",
           ["AVVAL O‘YLA, KEYIN SO‘YLA", "AVVAL SO‘YLA, KEYIN O‘YLA", "OLDIN O‘QI, KEYIN YOZ"],
           ["Faqat harflarni o‘qiymiz: A V V A L, O‘ Y L A, K E Y I N, S O‘ Y L A."], 31,
           "Shu xabarni o‘qiy olasizmi", fig=one(31, 1)),
        ch("5, 20, 25, 15, 10 ni kamayish tartibida yozsak, har bir keyingi son qanchaga kamayadi?", ["5 ga", "10 ga", "1 ga", "15 ga"],
           ["25, 20, 15, 10, 5.", "Har safar 5 ga kamayadi."], 31, "Sonlarni kamayish tartibida yozing"),
        ch("$17 - 8 = ?$", ["9", "11", "8", "10"], ["$17 - 7 = 10$, yana 1 — 9."], 31, "9. Hisoblang."),
    ])

# 16-mavzu --------------------------------------------------------------
lesson(
    "Orttirish va kamaytirish: sxemalar",
    figures=B.figs(32, 33),
    cards=[
        card("Shart bo‘yicha", "O‘g‘il bolalar — 18 ta doira, qiz bolalar — 3 ta kam.\n\nQiz bolalar: $18 - 3 = 15$ ta doira.",
             32, HDR, figs=[one(32, 1), one(32, 2)]),
        card("Katakchalar xaritasi", "Jadvalda: yuqoriga — $-10$, pastga — $+10$, chapga — $-1$, o‘ngga — $+1$.\n\n"
             "74 ning tepasida 64, o‘ng tomonida 75 turadi.",
             33, "Keyingi ikkita sonni yozing", figs=[one(33, 1)]),
    ],
    examples=[
        ex("Albomdagi suratlar",
           "Azizaning albomida 24 ta, Madinanikida 4 ta ko‘p surat bor. Madinada nechta surat?",
           ["«4 ta ko‘p» — qo‘shamiz.", "$24 + 4 = 28$."], "28 ta", 33, "Azizaning albomida 24 ta"),
    ],
    qs=[
        num("Qizil — 6 ta katakcha, ko‘k — 10 ta ko‘p. Ko‘k nechta katakcha?", "16",
            ["$6 + 10 = 16$."], 32, HDR, fig=one(32, 3)),
        num("Kompyuterlar zanjiri: 50 → $+10$ → $+20$ → $-40$ → $+30$ → $-10$ → $+40$. Oxirgi kompyuter qaysi sonni oladi?", "100",
            ["60, 80, 40, 70, 60.", "$60 + 40 = 100$."], 32, HDR, fig=one(32, 4)),
        num("1, 5, 2, 6, 3, 7, … Keyingi son qaysi?", "4",
            ["Ikki qator aralashgan: 1, 2, 3, … va 5, 6, 7, …", "Keyingisi — 4."], 33, "Keyingi ikkita sonni yozing"),
        num("10, 90, 11, 89, 12, 88, … Keyingi son qaysi?", "13",
            ["Bir qator ortadi: 10, 11, 12, …", "Keyingisi — 13."], 33, "Keyingi ikkita sonni yozing"),
        ch("Misollarni yeching: E 22 − 20 + 3, R 66 + 2 − 60, P 49 − 30 − 10, I 14 − 12 + 1, N 45 − 41 + 6, T 13 + 14 − 20. Javoblar: 9, 8, 3, 10, 7, 5, 8. Qaysi so‘z?",
           ["PRINTER", "PRINT", "TERMIN", "REPTIN"],
           ["E = 5, R = 8, P = 9, I = 3, N = 10, T = 7.", "9 8 3 10 7 5 8 → P R I N T E R."], 33,
           "Misollarni yeching va yashiringan so'zni toping", fig=one(33, 3)),
        ch("Qatordagi shakllar qanday tartibda almashadi?", ["Uchburchak har safar burilib turadi", "Rangi o‘zgaradi", "O‘lchami kattalashadi"],
           ["Har bir kvadratdagi uchburchak boshqa tomonga qaragan."], 33, "Bo‘sh kvadratga kerakli shaklni chizib", fig=one(33, 2)),
    ])

# 17-mavzu --------------------------------------------------------------
lesson(
    "Orttirish va kamaytirish: masalalar yechish",
    figures=B.figs(34, 35),
    cards=[
        card("Ikki son sxemasi", "Birinchi son 12, ikkinchisi 7 ta ortiq: $12 + 7 = 19$.\n\nBirinchi son 46, ikkinchisi 13 ta kam: $46 - 13 = 33$.",
             34, "Birinchi son 12 ga teng", figs=[one(34, 1), one(34, 3)]),
        card("Katta son, kichik son, ayirma", "Katta son − kichik son = ayirma.\n\nKatta son − ayirma = kichik son.",
             34, HDR, figs=[one(34, 2)]),
    ],
    examples=[
        ex("Videorolik",
           "Gidning surat haqidagi hikoyasi 12 minut. Videorolik 5 minut kam davom etadi. Videorolik necha minut?",
           ["«5 minut kam» — ayiramiz.", "$12 - 5 = 7$."], "7 minut", 35, "Gidning surat haqidagi hikoyasi 12 minut", fig=one(35, 1)),
    ],
    qs=[
        num("Sardorda 14 ta to‘rt baho, besh baho 3 ta ko‘p. Nechta besh baho bor?", "17",
            ["$14 + 3 = 17$."], 35, "Sardorning kundaligida 14 ta to‘rt baho bor"),
        num("72 soni 2 ta birlikka orttirilsa, qanday son hosil bo‘ladi?", "74", ["$72 + 2 = 74$."], 34, HDR),
        num("61 soni 3 ta o‘nlikka kamaytirilsa, qanday son hosil bo‘ladi?", "31", ["3 o‘nlik — 30.", "$61 - 30 = 31$."], 34, HDR),
        num("Olma + olma + olma = 9, olma + nok + nok = 17. Olma + nok + olma = ?", "13",
            ["Olma — 3.", "$3 + 2 \\cdot$ nok $= 17$ → nok — 7.", "$3 + 7 + 3 = 13$."], 34, HDR, fig=one(34, 1)),
        num("$40 + \\square = 75$", "35", ["$75 - 40 = 35$."], 35, "Tushirib qoldirilgan sonlarni yozing", fig=one(35, 4)),
        ch("1 + 2, 2 + 3, 3 + 4, 4 + 5, 5 + 6, … Keyingi ifoda va uning qiymati?", ["$6 + 7 = 13$", "$6 + 6 = 12$", "$5 + 7 = 12$"],
           ["Ikkala qo‘shiluvchi 1 taga ortadi.", "$6 + 7 = 13$."], 35, "Keyingi ifodani yozing va uning qiymatini toping", fig=one(35, 3)),
        ch("Namuna: 38 ning chapida 37, o‘ngida 39, tepasida 28, pastida 48. 21 ning tepasida qaysi son?", ["11", "31", "20", "22"],
           ["Tepasi — 10 ta kam.", "$21 - 10 = 11$."], 35, "Bo‘sh katakchalarni namuna bo‘yicha to‘ldiring", fig=one(35, 2)),
    ])

finish()
