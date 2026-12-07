"""Matematika 1-sinf, 3-qism: 6-11-mavzular (butunni va qismlarni topishga doir masalalar). PDF 16-27."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 3)
one = B.one

start("math-uz-g1-p3", 2, "Butun va qismlarni topishga doir masalalar",
      "grade1/g1p3-ch02-butun-va-qismlar.json", first=6)

# 6-mavzu ---------------------------------------------------------------
lesson(
    "Butunni topishga doir masalalar",
    figures=B.figs(16, 17),
    cards=[
        card("Qism + qism = butun", "Masalada ikki **qism** berilib, **butun** so‘ralsa, qismlarni qo‘shamiz:\n\n"
             "**qism + qism = butun**.",
             16, "qism + qism = butun", figs=[one(16, 1)]),
        card("Ifoda tuzamiz", "Harbiy dronlar — 42 ta, fuqarolik dronlari — 25 ta. Jami dronlar: $42 + 25 = 67$.",
             16, "Masalaga doir ifoda tuzing va uning qiymatini hisoblang", figs=[one(16, 2)]),
    ],
    examples=[
        ex("Jo‘natmalar",
           "Dron bir oyda 14 ta katta va 32 ta kichik jo‘natmani manziliga yetkazdi. Jami nechta jo‘natma?",
           ["Qismlar: 14 va 32.", "Butun: $14 + 32 = 46$."], "46 ta", 17,
           "Dron bir oyda 14 ta katta va 32 ta kichik"),
    ],
    qs=[
        num("Birinchi dron 35 ta, ikkinchi dron 42 ta yuk tashidi. Jami nechta?", "77",
            ["$35 + 42 = 77$."], 16, "qism + qism = butun", fig=one(16, 3)),
        num("Uchta dron og‘irligi: ayiq + o‘rdak + qo‘g‘irchoq = 9, ayiq + qo‘g‘irchoq = 7. O‘rdakcha necha kilogramm?", "2",
            ["Ikki rasmning farqi — o‘rdakcha.", "$9 - 7 = 2$."], 17, "rdakchaning vaznini toping", fig=one(17, 2)),
        num("$47 + 21 = ?$", "68", ["$7 + 1 = 8$.", "$40 + 20 = 60$.", "68."], 17, "6. Hisoblang.", fig=one(17, 3)),
        num("$98 - 56 = ?$", "42", ["$8 - 6 = 2$.", "$90 - 50 = 40$.", "42."], 17, "6. Hisoblang.", fig=one(17, 3)),
        ch("Katta dron 30 kg gacha yuk ko‘taradi. Qaysi qutini ko‘tara oladi?", ["25 kg", "38 kg", "42 kg", "45 kg"],
           ["Faqat 30 dan kichik yoki teng son mos.", "$25 < 30$."], 16, "Katta dronlar 30 kg gacha", fig=one(16, 4)),
        ch("Diagrammada qaysi dron ko‘proq yuk ko‘taradi: samolyotsimon (7 kg) yoki to‘rt parrakli (10 kg)?",
           ["To‘rt parrakli dron", "Samolyotsimon dron", "Ikkalasi bir xil"],
           ["$10 > 7$."], 17, "Fermerga eng yaxshi dronni", fig=one(17, 1)),
    ])

# 7-mavzu ---------------------------------------------------------------
lesson(
    "Butunni topish: robotlar",
    figures=B.figs(18, 19),
    cards=[
        card("Sxema bo‘yicha", "Sxemada butun — «Hammasi bo‘lib ? ta», qismlar — «Yig‘ib olindi 42 ta» va «Qoldi 14 ta».\n\n"
             "Butun: $42 + 14 = 56$.",
             18, "qism + qism = butun", figs=[one(18, 1), one(18, 4)]),
        card("Qulay hisoblash", "Yig‘indida qo‘shiluvchilarni o‘nlik hosil qiladigan qilib guruhlaymiz:\n\n"
             "$1 + 3 + 5 + 7 + 9 = (1 + 9) + (3 + 7) + 5 = 25$.",
             19, "Qanday qilib yig'indining qiymatini qulayroq hisoblash", figs=[one(19, 2)]),
    ],
    examples=[
        ex("Robot yaratuvchilar",
           "Robot yaratishda 12 nafar muhandis va 8 nafar dasturchi ishladi. Jami necha kishi ishtirok etgan?",
           ["Qismlar: 12 va 8.", "$12 + 8 = 20$."], "20 kishi", 18,
           "Uy ishlariga yordam beruvchi robotni yaratish ustida", fig=one(18, 3)),
    ],
    qs=[
        num("Robot yasash uchun 22 ta plastik va 36 ta metall qism ishlatildi. Jami nechta?", "58",
            ["$22 + 36 = 58$."], 19, "Robot yasash uchun 22 ta plastik va 36 ta metall qismdan"),
        num("$1 + 2 + 3 + 7 + 8 + 9 = ?$", "30",
            ["$(1 + 9) + (2 + 8) + (3 + 7)$.", "$10 + 10 + 10 = 30$."], 19,
            "Qanday qilib yig'indining qiymatini qulayroq hisoblash", fig=one(19, 2)),
        num("3 o‘nl. 4 birl. + 2 o‘nl. 1 birl. = ?", "55",
            ["5 o‘nlik va 5 birlik.", "55."], 19, "3 o‘nl. 4 birl. + 2 o‘nl. 1 birl."),
        ch("Qaysi misol ortiqcha: $6 + 9$, $1 + 14$, $3 + 12$, $8 + 7$, $5 + 10$, $2 + 12$, $11 + 4$?",
           ["$2 + 12$", "$6 + 9$", "$8 + 7$", "$11 + 4$"],
           ["Qolganlarining hammasi 15 ga teng.", "$2 + 12 = 14$."], 18, "Ortiqcha misolni toping", fig=one(18, 2)),
        ch("Robot-changyutkichlar: «Aqlli robot» — quvvat 100, ovoz 45, kafolat 2 yil; «Uy bekasi roboti» — quvvat 85, ovoz 50, kafolat 1 yil. Qaysi biri yaxshiroq?",
           ["«Aqlli robot»", "«Uy bekasi roboti»", "Ikkalasi bir xil"],
           ["Quvvati katta, ovozi past, kafolati uzoq.", "«Aqlli robot»."], 19,
           "Eng yaxshi robot-changyutkichni tanlashga yordam bering", fig=one(19, 1)),
        ch("1 o‘nl. 8 birl. + 6 o‘nl. qaysi songa teng?", ["78", "24", "68", "86"],
           ["$18 + 60 = 78$."], 19, "1 o‘nl. 8 birl. + 6 o‘nl."),
    ])

# 8-mavzu ---------------------------------------------------------------
lesson(
    "Butunni topish: kasalxonadagi robotlar",
    figures=B.figs(20, 21),
    cards=[
        card("Butun noma’lum", "Butunni topish uchun hamma qismlarni qo‘shamiz.\n\n"
             "Kasalxonada 8 ta va 3 ta robot ishlayapti: $8 + 3 = 11$.",
             20, "Kasalxonada jami nechta robot ishlayapti?", figs=[one(20, 1), one(20, 3)]),
        card("Qo‘shni sonlar", "Sonning qo‘shnilari — undan 1 ta kichik va 1 ta katta sonlar: 47, **48**, 49.",
             20, "Qo‘shni sonlarni yozing", figs=[one(20, 5)]),
    ],
    examples=[
        ex("Bemorlar",
           "Ikkinchi qavatdagi bemorlardan 7 nafari dorisini oldi, qolgan 4 nafariga dorini robot olib boradi. Qavatda necha bemor bor?",
           ["Qismlar: 7 va 4.", "Butun: $7 + 4 = 11$."], "11 nafar", 20,
           "Ulardan yetti nafari dorilarini oldi", fig=one(20, 4)),
    ],
    qs=[
        num("Robot birinchi qavatda 22 ta, ikkinchi qavatda 24 ta palatani tozaladi. Jami nechta?", "46",
            ["$22 + 24 = 46$."], 21, "birinchi qavatdagi 22 ta palatani"),
        num("Robot 9 dan boshlab $+7, +6, +10, +11, +4, +8$ yo‘lidan o‘tdi. Oxirida qaysi son?", "55",
            ["$7 + 6 + 10 + 11 + 4 + 8 = 46$.", "$9 + 46 = 55$."], 21, "Kim robotni yo'lakdan tezroq olib o‘tdi", fig=one(21, 1)),
        num("Ikkinchi robot 8 dan boshlab $+4, +6, +7, +10, +12, +5$ yo‘lidan o‘tdi. Oxirida qaysi son?", "52",
            ["$4 + 6 + 7 + 10 + 12 + 5 = 44$.", "$8 + 44 = 52$."], 21, "Kim robotni yo'lakdan tezroq olib o‘tdi", fig=one(21, 1)),
        num("$9 + 8 = ?$", "17", ["$9 + 1 = 10$.", "$10 + 7 = 17$."], 20, "qism + qism = butun", fig=one(20, 2)),
        ch("Qatorda: 1 ta ko‘k, 2 ta sariq, 3 ta pushti, 4 ta yashil, 3 ta to‘q sariq kvadrat, keyin 2 ta bo‘sh. Bo‘sh kvadratlar qaysi rangda bo‘ladi?",
           ["To‘q sariq", "Ko‘k", "Yashil", "Sariq"],
           ["Har bir rang bittaga ko‘payadi: 1, 2, 3, 4, 5.", "To‘q sariq 5 ta bo‘lishi kerak."], 21,
           "Qonuniyatni aniqlang va oxirgi ikkita kvadratni bo‘yang", fig=one(21, 3)),
        ch("61 sonining qo‘shnilari qaysilar?", ["60 va 62", "51 va 71", "60 va 61", "59 va 63"],
           ["Bittaga kichik — 60, bittaga katta — 62."], 20, "Qo‘shni sonlarni yozing", fig=one(20, 5)),
        ch("$50 + 5$ yig‘indisi qaysi?", ["55", "505", "45", "60"], ["5 o‘nlik va 5 birlik — 55."], 21, "Yig'indilarni toping"),
    ])

# 9-mavzu ---------------------------------------------------------------
lesson(
    "Qismlarni topishga doir masalalar",
    figures=B.figs(22, 23),
    cards=[
        card("Butun − qism = qism", "Butun va bitta qism ma’lum bo‘lsa, ikkinchi qismni topish uchun **butundan ma’lum qismni ayiramiz**.\n\n"
             "Yig‘indi 13, ikkinchi qo‘shiluvchi 4 → birinchisi $13 - 4 = 9$.",
             22, "yig‘indi 13, ikkinchi qo‘shiluvchi 4", figs=[one(22, 1)]),
        card("Yetishmayotgan qism", "Rasmdagi har bir buyumning qaysi qismi yetishmayotganini toping: butun — qism = qism.",
             22, "Qanday qism yetishmayotganini aniqlang", figs=[one(22, 2)]),
    ],
    examples=[
        ex("Robot qismlari",
           "Mashg‘ulot uchun 46 ta qism tayyorlandi. 36 tasidan robot yasaldi. Nechta qism ortib qoldi?",
           ["Butun — 46, qism — 36.", "$46 - 36 = 10$."], "10 ta", 22,
           "Robototexnika mashg'uloti uchun 46 ta qism tayyorlandi"),
    ],
    qs=[
        num("Butun 17 ga, ikkinchi qismi 10 ga teng. Birinchi qismi nechaga teng?", "7",
            ["$17 - 10 = 7$."], 22, "butun 17 ga, ikkinchi qismi 10 ga teng"),
        num("24 ta egri chiziq + ? ta siniq chiziq = 69 ta chiziq. ? = ?", "45",
            ["$69 - 24 = 45$."], 23, "24 ta egri chiziq"),
        num("62 ta konus + ? ta silindr = 89 ta jism. Nechta silindr?", "27",
            ["$89 - 62 = 27$."], 23, "ta silindr = 89 ta hajmli jism"),
        num("Mashg‘ulot 45 minut davom etdi, 20 minut video ko‘rildi. Robot necha minut yig‘ildi?", "25",
            ["$45 - 20 = 25$."], 23, "Robototexnika mashg‘uloti 45 minut davom etdi"),
        num("$\\square + 34 = 98$", "64", ["$98 - 34 = 64$."], 23, "Bo‘sh katakchalarni", fig=one(23, 1)),
        ch("Ko‘rgazmada 49 ta robot. 15 tasini kichik guruh yig‘di. Katta guruh nechtasini yig‘di?", ["34", "64", "24", "35"],
           ["$49 - 15 = 34$."], 23, "Ko‘rgazmaga 49 ta robot qo'yilgan"),
        ch("Qismlari 6 va 12 bo‘lgan butun nechaga teng?", ["18", "6", "16", "72"],
           ["Butun = qism + qism.", "$6 + 12 = 18$."], 22, "qismlari 6 va 12 sonlaridan iborat"),
    ])

# 10-mavzu --------------------------------------------------------------
lesson(
    "Qismlarni topish: jadval va taqvim",
    figures=B.figs(24, 25),
    cards=[
        card("Qo‘shiluvchini topish", "Noma’lum qo‘shiluvchini topish uchun **yig‘indidan ma’lum qo‘shiluvchini ayiramiz**.\n\n"
             "$42 + \\square = 68$ → $68 - 42 = 26$.",
             24, "Jadvalni toldiring", figs=[one(24, 1), one(24, 2)]),
        card("Yechish rejasi", "Namuna: $39 + \\square = 89$.\n\n1) $89 - 39 = 50$;\n2) tekshiramiz: $39 + 50 = 89$.",
             25, "Noma’lum qismni berilgan reja bo‘yicha toping", figs=[one(25, 3)]),
    ],
    examples=[
        ex("Maxsus belgilar",
           "Bayramda 18 ta to‘garak qatnashchisi va ularning ota-onalariga jami 48 ta belgi tarqatildi. Nechta ota-ona kelgan?",
           ["Butun — 48, qism — 18.", "$48 - 18 = 30$."], "30 ta", 24, "Agar jami 48 ta maxsus belgi", fig=one(24, 3)),
    ],
    qs=[
        num("17 hosil bo‘lishi uchun 13 ni necha birlik orttirish kerak?", "4",
            ["$17 - 13 = 4$."], 24, "uchun 13 sonini necha birlik"),
        num("90 hosil bo‘lishi uchun 50 ga qaysi sonni qo‘shish kerak?", "40",
            ["$90 - 50 = 40$."], 24, "uchun 50 soniga qaysi sonni"),
        num("$67 + \\square = 88$", "21", ["$88 - 67 = 21$."], 25, "Noma’lum qismni berilgan reja bo‘yicha toping", fig=one(25, 3)),
        num("Ikki aravachada 30 ta kitob. Birida 10 ta. Ikkinchisida nechta?", "20",
            ["$30 - 10 = 20$."], 25, "Bitta aravachada 10 ta kitob bor"),
        ch("Bayram 7-fevralda. Aziz bayramgacha 17 kun qolganini hisobladi. U hisobni qaysi sanadan boshlagan?",
           ["21-yanvar", "24-yanvar", "17-yanvar", "31-yanvar"],
           ["7-fevraldan 7 kun orqaga — 31-yanvar.", "Yana 10 kun orqaga — 21-yanvar."], 25,
           "uchun 17 kun qolganini taqvimga qarab hisobladi", fig=one(25, 1)),
        ch("Jadval: qo‘shiluvchi 11, yig‘indi 21. Ikkinchi qo‘shiluvchi qaysi?", ["10", "32", "11", "9"],
           ["$21 - 11 = 10$."], 24, "Jadvalni toldiring", fig=one(24, 2)),
        ch("Labirintda qaysi robot ko‘proq detal yig‘adi — buni qanday aniqlaymiz?",
           ["Har bir robot yo‘lidagi detallarni sanab, solishtiramiz", "Robotlarning rangiga qarab", "Taxmin qilib"],
           ["Har bir yo‘ldagi detallar soni sanaladi.", "Ko‘p detalli yo‘l g‘olib."], 25,
           "Kimning roboti ko'proq detal yig'adi", fig=one(25, 2)),
    ])

# 11-mavzu --------------------------------------------------------------
lesson(
    "Masalalar yechish: butun va qismlar",
    figures=B.figs(26, 27),
    cards=[
        card("Ikki qoida", "**qism + qism = butun** — butunni topish.\n\n**butun − qism = qism** — qismni topish.",
             26, "Rasmda amallarni tasvirlang", figs=[one(26, 1), one(26, 2)]),
        card("Ayirma jadvali", "Kamayuvchi − ayriluvchi = ayirma.\n\nKamayuvchi noma’lum bo‘lsa: ayriluvchi + ayirma. Ayriluvchi noma’lum bo‘lsa: kamayuvchi − ayirma.",
             27, "Jadvalni to'ldiring.", figs=[one(27, 1)]),
    ],
    examples=[
        ex("Pochtachi",
           "Pochtachi 78 ta xonadonga xat yetkazishi kerak. 32 tasiga yetkazdi. Yana nechta xonadon qoldi?",
           ["Butun — 78, qism — 32.", "$78 - 32 = 46$."], "46 ta", 26, "Pochtachi 78 ta xonadonga xatlarni"),
    ],
    qs=[
        num("Jo‘natma 5 kun samolyotda va 5 kun poyezdda keldi. Necha kunda kelgan?", "10",
            ["$5 + 5 = 10$."], 26, "Jo'natma 5 kun davomida samolyotda"),
        num("37 ta jo‘natmaning 23 tasi Toshkentga ketdi. Boshqa shaharlarga nechta?", "14",
            ["$37 - 23 = 14$."], 27, "O‘zbekistonga 37 ta jo'natma yig‘ildi"),
        num("$73 - (82 - 51) = ?$", "42", ["$82 - 51 = 31$.", "$73 - 31 = 42$."], 27, "7. Hisoblang."),
        num("Ayriluvchi 60, ayirma 30. Kamayuvchi nechaga teng?", "90",
            ["$60 + 30 = 90$."], 27, "Jadvalni to'ldiring.", fig=one(27, 1)),
        ch("«30 dan kichik sonlar» qutilarida 18, 32, 30, 28, 9 yozilgan. Qaysilari noto‘g‘ri turibdi?",
           ["32 va 30", "18 va 9", "28 va 30", "Faqat 32"],
           ["$32 > 30$.", "30 o‘zi 30 dan kichik emas."], 26, "30 dan kichik sonlar yozilgan", fig=one(26, 3)),
        ch("$17 - 8$ ni rasmda qanday tasvirlaymiz?", ["17 ta doiradan 8 tasini o‘chiramiz", "17 ga 8 ta doira qo‘shamiz", "8 ta doira chizamiz"],
           ["Ayirish — olib tashlash.", "$17 - 8 = 9$."], 26, "Rasmda amallarni tasvirlang", fig=one(26, 2)),
        ch("Xaritadagi sonlar — yo‘l bo‘laklariga ketadigan vaqt. Eng tez yo‘lni qanday topamiz?",
           ["Har bir yo‘ldagi sonlarni qo‘shib, eng kichik yig‘indini tanlaymiz", "Eng qisqa ko‘rinadigan yo‘lni", "Eng ko‘p burilishli yo‘lni"],
           ["Har bir yo‘l uchun vaqtlar yig‘indisi hisoblanadi.", "Eng kichik yig‘indi — eng tez yo‘l."], 27,
           "Pochtachi pochtadan uyiga tezroq yetib borishi", fig=one(27, 2)),
    ])

finish()
