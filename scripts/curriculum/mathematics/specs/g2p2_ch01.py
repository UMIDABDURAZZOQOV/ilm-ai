"""Matematika 2-sinf, 2-qism: kitobdagi 42-49-mavzular, 1-8-darslar. PDF 5-20."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 2)
one = B.one

start("math-uz-g2-p2", 1, "Yuzliklar va uch xonali sonlar",
      "grade2/g2p2-ch01-uch-xonali-sonlar.json", first=1)

# 42-mavzu -------------------------------------------------------------
lesson(
    "Yuzlik. Yuzliklar bilan hisoblash",
    figures=B.figs(5, 6),
    cards=[
        card("Yuzlik", "100 sonini yuzlik deymiz: $100 = 1$ yuzlik $= 10$ o‘nlik.\n\n"
             "200 — ikki yuz, 300 — uch yuz, … 900 — to‘qqiz yuz. 10 yuzlik — ming: $1\\,000$.",
             5, "100 soni ko‘p hollarda yuzlik deb ataladi", figs=[one(5, 4)]),
        card("Yuzliklarni qo‘shish va ayirish", "Yuzliklarni xuddi birliklar kabi qo‘shamiz:\n\n"
             "$5$ yuzl. $+ 3$ yuzl. $= 8$ yuzl., ya’ni $500 + 300 = 800$.",
             6, "safning qanday atalishini bilib oling."),
        card("Mantiqiy boshqotirma", "Har bir qatorda uchta shakl juftligi bor: tashqi shakl va uning ichidagi kichik shakl. "
             "Juftliklar qatordan qatorga surilib boradi.",
             5, "42. Yuzlik. Yuzliklar bilan hisoblash Yondosh mavzu:", figs=[one(5, 1)]),
    ],
    examples=[
        ex("Bayram namoyishi",
           "Ko‘k beretkalarda 2 yuz, yashil beretlarda 4 yuz, qora beretkalarda 3 yuz harbiy bor. Hammasi bo‘lib nechta harbiy?",
           ["$2$ yuzl. $+ 4$ yuzl. $+ 3$ yuzl. $= 9$ yuzl.", "$200 + 400 + 300 = 900$."],
           "900 ta harbiy", 6, "Agar ko‘k beretkalarda 2 yuz harbiy"),
    ],
    qs=[
        ch("Rasmdagi boshqotirmada so‘roq o‘rnida qaysi shakl turadi?",
           ["Ichida kvadrat bor uchburchak", "Ichida doira bor kvadrat", "Ichida uchburchak bor doira"],
           ["1-qator: doira (ichida uchburchak), uchburchak (ichida kvadrat), kvadrat (ichida doira).",
            "Har qatorda juftliklar bittaga suriladi.", "3-qator: kvadrat, doira, keyin — ichida kvadrat bor uchburchak."],
           5, "42. Yuzlik. Yuzliklar bilan hisoblash Yondosh mavzu:", fig=one(5, 1)),
        num("Jadvalda 1 dan 100 gacha nomerlar bor. Nechta nomer tushirib qoldirilgan?", "11",
            ["Tushib qolganlar: 13, 18, 27, 31, 35, 49, 53, 69, 78, 86, 93.", "Jami 11 ta."],
            5, "Qaysi nomerlar tushirib qoldirilgan?", fig=one(5, 3)),
        ch("Jadvalning uchinchi qatorida (21 dan 30 gacha) qaysi nomer yo‘q?", ["27", "26", "28"],
           ["Qator: 21, 22, 23, 24, 25, 26, …, 28, 29, 30.", "27 yo‘q."], 5, "Qaysi nomerlar tushirib qoldirilgan?", fig=one(5, 3)),
        num("$1\\,000$ sonini yozish uchun nechta raqam kerak?", "4",
            ["$1\\,000$ — bir, nol, nol, nol.", "4 ta raqam."], 5, "Ularda nechta raqam bor?", fig=one(5, 4)),
        num("Bitta kvadratcha — 100 kishilik saf. d) qatorida 8 ta kvadratcha bor. Namoyishda necha kishi bo‘ladi?", "800",
            ["8 ta yuzlik.", "$8$ yuzl. $= 800$."], 6, "Paraddan oldin harbiylar harakat rejasini tuzadilar.", fig=one(6, 1)),
        ch("Taqqoslang: $600 + 300 - 200$ … $300 + (900 - 700)$", [">", "<", "="],
           ["$600 + 300 - 200 = 700$.", "$300 + 200 = 500$.", "$700 > 500$."], 6, "Taqqoslang. 600 + 300 - 200"),
        num("Avtomobillar paradi 35 minut, samolyotlar paradi 15 minut. Harbiy texnika paradi jami necha minut?", "50",
            ["$35 + 15 = 50$."], 6, "Harbiy avtomobillar paradi 35 minut"),
        num("Birinchi uyda 3 yuzta xonadon, ikkinchi uyda 2 yuzta ko‘p. Jami nechta xonadon?", "800",
            ["Ikkinchi uy: $300 + 200 = 500$.", "Jami: $300 + 500 = 800$."],
            6, "Birinchi uyda 3 yuzta, ikkinchi uyda 2 yuzta ko‘p xonadon bor."),
        ch("Misollarni yeching: A = 600, V = 400, E = 300, K = 500, L = 900, N = 700, O = 200. «500 200 900 200 700 700 600» qaysi so‘z?",
           ["KOLONNA", "KOLLEKTIV", "KONVOY"],
           ["A: $(5 + 8) - 7 = 6$ yuzl., K: $11 - 8 + 2 = 5$ yuzl., O: $(15 - 6) - 7 = 2$ yuzl.",
            "L: $4 + 8 - 3 = 9$ yuzl., N: $(8 + 9) - 10 = 7$ yuzl.", "500 200 900 200 700 700 600 → K O L O N N A."],
           6, "safning qanday atalishini bilib oling.", fig=one(6, 3)),
    ])

# 43-mavzu -------------------------------------------------------------
lesson(
    "Uch xonali sonlarning nomlanishi va yozilishi: transport xodimlari",
    figures=B.figs(7, 8),
    cards=[
        card("Uch xonali son", "Uch xonali sonda uchta xona bor: yuzliklar, o‘nliklar, birliklar.\n\n"
             "$324$: 3 yuzlik, 2 o‘nlik, 4 birlik — uch yuz yigirma to‘rt.",
             7, "uch yuz yigirma to‘rt", figs=[one(7, 3)]),
        card("O‘nliklarda ifodalash", "$293 = 2$ yuzl. $9$ o‘nl. $3$ birl. $= 29$ o‘nl. $3$ birl.\n\n"
             "2 yuzlikda 20 o‘nlik bor, shuning uchun $20 + 9 = 29$ o‘nlik.",
             8, "Namuna: 293 = 2 yuzl. 9 o‘nl. 3 birl. = 29 o‘nl. 3 birl."),
        card("Boshqotirma", "Har qatorda ikki shakl bir-biriga yaqinlashib boradi: oldin alohida, keyin kesishadi, oxirida bitta shaklga aylanadi.",
             7, "43. Uch xonali sonlarning nomlanishi va yozilishi Yondosh mavzu: transport xodimlari", figs=[one(7, 1)]),
    ],
    examples=[
        ex("Taksi xizmati",
           "Kunduzgi smenada 4 yuzta, tungi smenada 2 yuzta haydovchi ishlaydi. Jami nechta haydovchi?",
           ["$4$ yuzl. $+ 2$ yuzl. $= 6$ yuzl.", "$400 + 200 = 600$."],
           "600 nafar", 8, "Taksi xizmatida 4 yuzta haydovchi kunduzgi smenada"),
    ],
    qs=[
        ch("Rasmdagi boshqotirmada so‘roq o‘rnida qaysi shakl turadi?",
           ["Bitta to‘g‘ri to‘rtburchak", "Ikkita alohida to‘g‘ri to‘rtburchak", "Bitta doira"],
           ["Har qatorda ikki shakl yaqinlashib, oxirida bitta shaklga aylanadi.",
            "Uchinchi qatorda to‘g‘ri to‘rtburchaklar: alohida, kesishgan, keyin bitta."],
           7, "43. Uch xonali sonlarning nomlanishi va yozilishi Yondosh mavzu: transport xodimlari", fig=one(7, 1)),
        ch("Jadvaldagi qaysi kasb egasi transport xodimi emas?", ["Oshpaz", "Haydovchi", "Uchuvchi"],
           ["Haydovchi va uchuvchi transportni boshqaradi.", "Oshpaz ovqat tayyorlaydi."],
           7, "Jadvaldan faqat transport xodimlarini tanlang", fig=one(7, 2)),
        num("Jadval bo‘yicha: uchuvchining nomeri qaysi?", "400",
            ["Jadvalda: 400 — Uchuvchi."], 7, "Jadvaldan faqat transport xodimlarini tanlang", fig=one(7, 2)),
        num("Birinchi kassada «3 yuzl. 5 o‘nl. 8 birl.» chipta sotildi. Bu qaysi son?", "358",
            ["3 yuzlik — 300, 5 o‘nlik — 50, 8 birlik — 8.", "$300 + 50 + 8 = 358$."],
            7, "Aeroportda 6 ta kassa ishlaydi.", fig=one(7, 4)),
        num("Sariq avtomobilda 400 kg shakar va 300 kg un. U necha kilogramm yuk olib ketmoqda?", "700",
            ["$400 + 300 = 700$."], 7, "Bu avtomobillar jami necha kilogramm yuk olib ketmoqda?", fig=one(7, 5)),
        num("Qizil avtomobilda 600 kg shakar va 200 kg un, sariqda 400 kg shakar va 300 kg un. Qizil avtomobil necha kilogramm ko‘p yuk olib ketmoqda?", "100",
            ["Qizil: $600 + 200 = 800$.", "Sariq: $400 + 300 = 700$.", "$800 - 700 = 100$."],
            7, "Bu avtomobillar jami necha kilogramm yuk olib ketmoqda?", fig=one(7, 5)),
        num("651 sonida nechta to‘liq o‘nlik bor?", "65",
            ["$651 = 6$ yuzl. $5$ o‘nl. $1$ birl.", "6 yuzlik = 60 o‘nlik, $60 + 5 = 65$."],
            8, "Namuna: 293 = 2 yuzl. 9 o‘nl. 3 birl. = 29 o‘nl. 3 birl."),
        num("Yuk 40 kg dan ko‘p bo‘lsa, qo‘shimcha pul to‘lanadi. Qaysi yo‘lovchining yuki 40 kg dan ko‘p? Uning yuki necha kilogramm?", "44",
            ["$27 + 7 = 34$, $19 + 3 = 22$, $28 + 5 = 33$.", "$35 + 9 = 44$, $44 > 40$."],
            8, "Agar yukning umumiy massasi 40 kg dan ko‘p bo‘lsa", fig=one(8, 1)),
        num("Styuardessa 16 stakan qahva, qahvadan 7 stakan ko‘p sharbat va ikkalasi birgalikda qancha bo‘lsa, shuncha stakan suv tarqatdi. Jami nechta stakan?", "78",
            ["Sharbat: $16 + 7 = 23$.", "Suv: $16 + 23 = 39$.", "Jami: $16 + 23 + 39 = 78$."],
            8, "Parvoz davomida styuardessa 16 stakan qahva"),
        num("Uch xonali son ko‘rinishida yozing: 8 yuzl. 9 o‘nl. 4 birl.", "894",
            ["$800 + 90 + 4 = 894$."], 8, "Uch xonali sonlar ko‘rinishida yuzing:"),
    ])

# 44-mavzu -------------------------------------------------------------
lesson(
    "Uch xonali sonlarning nomlanishi va yozilishi: YPX xodimlari",
    figures=B.figs(9, 10),
    cards=[
        card("Nol raqami", "$203 = 2$ yuzl. $0$ o‘nl. $3$ birl.\n\nO‘nliklar yo‘q bo‘lsa, ularning o‘rniga 0 yozamiz: $200 + 3 = 203$.",
             9, "nechta jezllar keltirilganligini aniqlang", figs=[one(9, 3)]),
        card("Sehrli kvadrat", "Sehrli kvadratda har bir qator, ustun va diagonal bo‘yicha sonlar yig‘indisi bir xil.",
             9, "sehrli kvadrat", figs=[one(9, 1)]),
        card("Diagramma", "Ustunning balandligi hodisalar sonini ko‘rsatadi. Har rang — bir xil hodisa.",
             9, "Noyabr oyida qanday yo‘l hodisalari koproq sodir boldi?", figs=[one(9, 2)]),
    ],
    examples=[
        ex("DYX posti",
           "Soat 7 dan 8 gacha postdan 3 yuzta avtomobil, soat 8 dan 9 gacha 100 ta ko‘p avtomobil o‘tdi. Ikki soatda nechta avtomobil o‘tdi?",
           ["Ikkinchi soat: $300 + 100 = 400$.", "Jami: $300 + 400 = 700$."],
           "700 ta avtomobil", 10, "Ertalab soat 7 dan 8 gacha DYX posti orqali 3 yuzta"),
    ],
    qs=[
        num("Sehrli kvadratda markazda 9, chap yuqorida 7, o‘ng yuqorida 3, chap pastda 15. Har bir qator, ustun va diagonal yig‘indisi bir xil. Yuqori qatorning o‘rtasida qaysi son?", "17",
            ["Diagonal: $3 + 9 + 15 = 27$ — har bir yig‘indi 27.", "Yuqori qator: $7 + ? + 3 = 27$.", "$27 - 10 = 17$."],
            9, "sehrli kvadrat", fig=one(9, 1)),
        num("Shu sehrli kvadratda o‘ng pastki burchakda qaysi son?", "11",
            ["Diagonal: $7 + 9 + ? = 27$.", "$27 - 16 = 11$."], 9, "sehrli kvadrat", fig=one(9, 1)),
        ch("Diagramma bo‘yicha: noyabr oyida qanday yo‘l hodisalari ko‘proq sodir bo‘ldi?",
           ["Harakat tezligini oshirish", "Qizil chiroqda o‘tish", "Piyodani urib ketish"],
           ["Noyabr: qizil chiroqda o‘tish 109, piyodani urib ketish 70, tezlikni oshirish 156.", "Eng ko‘pi — 156."],
           9, "Noyabr oyida qanday yo‘l hodisalari koproq sodir boldi?", fig=one(9, 2)),
        num("Diagramma bo‘yicha: noyabrdan dekabrgacha piyodalar bilan YTH holatlari qanchaga kamaydi?", "20",
            ["Noyabr: 70, dekabr: 50.", "$70 - 50 = 20$."],
            9, "Noyabrdan dekabrgacha piyodalar bilan YTH holatlari qancha kam bo‘lgan?", fig=one(9, 2)),
        num("Ikki qutida 100 tadan jezl va yana 3 ta jezl bor. Jami nechta jezl?", "203",
            ["$100 + 100 = 200$.", "$200 + 3 = 203$."], 9, "nechta jezllar keltirilganligini aniqlang", fig=one(9, 3)),
        num("Namuna bo‘yicha hisoblang: $900 + 6 = ?$", "906",
            ["$900 + 6 = 9$ yuzl. $6$ birl. $= 906$."], 10, "Namuna bo‘yicha hisoblang: 700 + 6 = 7 yuzl. 6 birl. = 706"),
        num("Toshkentdan Termizgacha 708 km. Unda nechta butun yuzlik kilometr bor?", "7",
            ["$708 = 7$ yuzl. $0$ o‘nl. $8$ birl.", "7 ta butun yuzlik."], 10, "nechta butun yuzlik kilometr?", fig=one(10, 1)),
        num("«STOP» belgisining barcha 8 ta tomoni 3 dm dan. Uning perimetri necha detsimetr?", "24",
            ["8 ta tomonni qo‘shamiz: $3 + 3 + 3 + 3 + 3 + 3 + 3 + 3$.", "$= 24$ dm."],
            10, "Bu belgilarning perimetrlarini toping.", fig=one(10, 2)),
        num("Uchburchak belgining har bir tomoni 7 dm. Uning perimetri necha detsimetr?", "21",
            ["$7 + 7 + 7 = 21$ dm."], 10, "Bu belgilarning perimetrlarini toping.", fig=one(10, 2)),
        num("YPX xodimi 65 ta yengil va 28 ta yuk mashinasini tekshirdi. Jami nechta mashina?", "93",
            ["$65 + 28 = 93$."], 10, "Kun davomida YPX xodimi 65 ta yengil va 28 ta yuk mashinasini tekshirdi."),
    ])

# 45-mavzu -------------------------------------------------------------
lesson(
    "Uch xonali sonlarning nomlanishi va yozilishi: shifokorlar",
    figures=B.figs(11, 12),
    cards=[
        card("Xona qo‘shiluvchilari", "Uch xonali sonni xona qo‘shiluvchilariga ajratamiz:\n\n$879 = 800 + 70 + 9$.\n\n"
             "Teskarisi: $8$ yuzl. $5$ birl. $= 805$.",
             11, "Sonlarni namuna bo‘yicha yozing. 8 yuzl. 5 birl. = 805"),
        card("Modellar", "Kvadrat plastinka — 100, tayoqcha — 10, kubik — 1. Modelni ko‘rib sonni aytamiz.",
             11, "407, 470, 47 sonlari uchun mos keladigan modellarni toping.", figs=[one(11, 3)]),
        card("Boshqotirma", "Shakldagi bo‘sh joyni to‘ldirish uchun qaysi uchta detal kerakligini o‘ylab ko‘ring.",
             11, "Qaysi uchta detal kerak?", figs=[one(11, 1)]),
    ],
    examples=[
        ex("Emlash",
           "87 nafar o‘quvchi emlanishi kerak. Birinchi kun 29 nafar, ikkinchi kun 5 nafar ko‘p emlandi. Yana nechta o‘quvchi emlanishi kerak?",
           ["Ikkinchi kun: $29 + 5 = 34$.", "Ikki kunda: $29 + 34 = 63$.", "Qoldi: $87 - 63 = 24$."],
           "24 nafar", 12, "Grippga qarshi emlashni 87 nafar maktab o‘quvchisi olishi kerak."),
    ],
    qs=[
        ch("Tez tibbiy yordam telefon raqami qaysi?", ["103", "101", "104"],
           ["101 — yong‘in xavfsizligi, 102 — ichki ishlar, 103 — tez tibbiy yordam, 104 — gaz xizmati."],
           11, "Maxsus xizmatlar va ularning telefon nomerlari"),
        num("Ikki qutida 100 tadan niqob va 4 ta 10 talik paket bor. Jami nechta niqob?", "240",
            ["$100 + 100 = 200$.", "$10 + 10 + 10 + 10 = 40$.", "$200 + 40 = 240$."],
            11, "Rasm bo‘yicha qancha niqob olib kelinganini aniqlang.", fig=one(11, 2)),
        num("Namuna bo‘yicha yozing: 6 yuzl. 3 birl. = ?", "603",
            ["O‘nliklar yo‘q — 0 yozamiz.", "$600 + 3 = 603$."], 11, "Sonlarni namuna bo‘yicha yozing. 8 yuzl. 5 birl. = 805"),
        ch("407 soniga qaysi model mos keladi?", ["b)", "a)", "d)"],
           ["407 — 4 yuzlik, 0 o‘nlik, 7 birlik: plastinkalar va kubiklar.", "a) da tayoqchalar bor (470), d) da plastinka yo‘q (47)."],
           11, "407, 470, 47 sonlari uchun mos keladigan modellarni toping.", fig=one(11, 3)),
        num("Tenglamani yeching: $m + 40 = 640$. $m = ?$", "600",
            ["$m = 640 - 40 = 600$."], 12, "Tenglamalarni yeching. 400 + x = 408"),
        num("Tenglamani yeching: $n + 2 = 802$. $n = ?$", "800",
            ["$n = 802 - 2 = 800$."], 12, "Tenglamalarni yeching. 400 + x = 408"),
        ch("Rasm bo‘yicha qaysi kasallik eng yuqumli?", ["Qizamiq", "Gripp", "COVID-19"],
           ["Qizil nuqtalar — yuqtirib oladiganlar.", "Qizamiq atrofida qizil nuqtalar eng ko‘p."],
           12, "Kasalliklar nomlarini ular yuqumliligining kamayishi tartibida yozing.", fig=one(12, 1)),
        num("Tenglamani yeching: $23 + (x + 18) = 92 - 17$. $x = ?$", "34",
            ["$92 - 17 = 75$.", "$x + 18 = 75 - 23 = 52$.", "$x = 52 - 18 = 34$."],
            12, "Tenglamanlarni yeching. 23 + (x + 18) = 92 - 17"),
        num("Tenglamani yeching: $80 - (62 - y) = 24 + 19$. $y = ?$", "25",
            ["$24 + 19 = 43$.", "$62 - y = 80 - 43 = 37$.", "$y = 62 - 37 = 25$."],
            12, "80 - (62 - y) = 24 + 19"),
        num("2-“A” da 32 o‘quvchi, 2-“B” da 5 nafar kam, 2-“D” da 2-“A” dan 3 nafar ko‘p. Nechta shpris kerak?", "94",
            ["2-“B”: $32 - 5 = 27$.", "2-“D”: $32 + 3 = 35$.", "$32 + 27 + 35 = 94$."],
            12, "Hamshira har bir kishini yangi shpris bilan emladi."),
    ])

# 46-mavzu -------------------------------------------------------------
lesson(
    "Uch xonali sonlarning nomlanishi va yozilishi: o‘qituvchilar",
    figures=B.figs(13, 14),
    cards=[
        card("To‘liq yuzliklar va o‘nliklar", "$340$ da 3 ta to‘liq yuzlik va 34 ta to‘liq o‘nlik bor.\n\n"
             "To‘liq o‘nliklar sonini bilish uchun oxirgi raqamni berkitamiz: $857 → 85$.",
             14, "857 sonida to‘liq o‘nlik nechta?", figs=[one(13, 4)]),
        card("Jadval bo‘yicha son tuzish", "Har bir ustundagi misol javobi — shu xonaning raqami.\n\n"
             "Yuzl.: $28 + 65 - 87 = 6$, O‘nl.: $85 - (92 - 8) = 1$, Birl.: $36 - (27 + 6) = 3$. Son: 613.",
             13, "Jadval bo‘yicha sonlarni tuzing.", figs=[one(13, 5)]),
    ],
    examples=[
        ex("Majlislar zali",
           "Har bir qatorda 33 ta o‘rin. Birinchi qatorda 28, ikkinchida 19 o‘quvchi o‘tiribdi. Ikki qatorda nechta bo‘sh o‘rin bor?",
           ["1-qator: $33 - 28 = 5$.", "2-qator: $33 - 19 = 14$.", "$5 + 14 = 19$."],
           "19 ta", 14, "Majlislar zalida har bir qatorda 33 ta o‘rin bor."),
    ],
    qs=[
        num("Rasmdagi boshqotirma: uchta ikki mo‘yqalamli guruh = 12, ikkita uch qalamli guruh = 18. Ikkita mo‘yqalam va uchta qalam nechaga teng?", "13",
            ["Ikkita mo‘yqalam: $12 = 4 + 4 + 4$, demak 4.", "Uchta qalam: $18 = 9 + 9$, demak 9.", "$4 + 9 = 13$."],
            13, "Yondosh mavzu: o‘qituvchi va murabbiylar", fig=one(13, 1)),
        ch("Qaysi parallel sinfda eng ko‘p o‘quvchi o‘qiydi?", ["2-sinf", "5-sinf", "6-sinf"],
           ["Sonlar: 203, 220, 180, 185, 210, 212, 190, 207, 204.", "Eng kattasi 220 — 2-sinf."],
           13, "Har bir parallel sinfda nechta o‘quvchi o‘qishini ayting.", fig=one(13, 2)),
        num("Rasmda 3 ta yuzlik plastinka va 4 ta o‘nlik tayoqcha. Qaysi son yozilgan?", "340",
            ["$300 + 40 = 340$."], 13, "Qaysi son yozilgan? Unda to‘liq yuzlik nechta?", fig=one(13, 4)),
        num("340 sonida nechta to‘liq o‘nlik bor?", "34",
            ["3 yuzlik = 30 o‘nlik.", "$30 + 4 = 34$."], 13, "Qaysi son yozilgan? Unda to‘liq yuzlik nechta?", fig=one(13, 4)),
        num("Jadvalning ikkinchi qatori bo‘yicha sonni tuzing: $42 + 18 - 55$, $72 - (81 - 9)$, $51 - (29 + 18)$.", "504",
            ["Yuzl.: $60 - 55 = 5$.", "O‘nl.: $72 - 72 = 0$.", "Birl.: $51 - 47 = 4$.", "Son: 504."],
            13, "Jadval bo‘yicha sonlarni tuzing.", fig=one(13, 5)),
        num("Jadvalning uchinchi qatori bo‘yicha sonni tuzing: $14 + 67 - 72$, $31 - (27 - 4)$, $52 - (47 + 5)$.", "980",
            ["Yuzl.: $81 - 72 = 9$.", "O‘nl.: $31 - 23 = 8$.", "Birl.: $52 - 52 = 0$.", "Son: 980."],
            13, "Jadval bo‘yicha sonlarni tuzing.", fig=one(13, 5)),
        num("Sport maydonchasidagi har bir kvadratga 10 o‘quvchi sig‘adi. Rasmda nechta o‘quvchi saf bo‘lib turadi?", "100",
            ["Kvadratlar: chapda 4, o‘ngda 4, pastda o‘rtada 2 — jami 10.", "10 ta o‘nlik — 100."],
            14, "Har bir kvadrat o‘n o‘quvchini sig‘dira oladi.", fig=one(14, 1)),
        num("Uzunligi 8 cm, eni undan 5 cm qisqa to‘g‘ri to‘rtburchakning perimetri necha santimetr?", "22",
            ["Eni: $8 - 5 = 3$ cm.", "$8 + 3 + 8 + 3 = 22$ cm."], 14, "Daftaringizga uzunligi 8 cm va eni 5 cm qisqa bo‘lgan"),
        num("2-“A” da 32 o‘quvchi, 2-“B” da 5 nafar ko‘p, 2-“D” da 2-“B” dan 7 nafar kam. Ekskursiyada nechta o‘quvchi bo‘lgan?", "99",
            ["2-“B”: $32 + 5 = 37$.", "2-“D”: $37 - 7 = 30$.", "$32 + 37 + 30 = 99$."],
            14, "Uchta parallel ikkinchi sinf o‘quvchilari"),
        ch("A = 9, D = 35, O = 61, G = 75, E = 99, P = 17. «17 99 35 9 75 61 75» qaysi so‘z?",
           ["PEDAGOG", "PEDAGOGIKA", "GAZETA"],
           ["A: $98 - 89 = 9$, D: $62 - 27 = 35$, O: $33 + 28 = 61$.", "G: $56 + 19 = 75$, E: $86 + 13 = 99$, P: $43 - 26 = 17$.",
            "17 99 35 9 75 61 75 → P E D A G O G."],
           14, "kasbi boshqacha qanday atalishini bilib oling.", fig=one(14, 2)),
    ])

# 47-mavzu -------------------------------------------------------------
lesson(
    "Uch xonali sonlarni taqqoslash: dasturchilar",
    figures=B.figs(15, 16),
    cards=[
        card("Taqqoslash qoidasi", "Avval yuzliklarni taqqoslaymiz. Yuzliklar teng bo‘lsa — o‘nliklarni, ular ham teng bo‘lsa — birliklarni.\n\n"
             "$327 < 514$, $489 > 432$, $460 < 468$.",
             15, "Ikkita uch xonali sonni taqqoslaganda, avval ularni yuzliklar soni bo‘yicha taqqoslanadi"),
        card("Cho‘plar boshqotirmasi", "Bitta cho‘pni boshqa joyga qo‘yib, tenglikni to‘g‘ri qiling.",
             15, "Cho‘pni tenglik to‘g‘ri bo‘ladigan qilib qayta qo‘ying", figs=[one(15, 1)]),
    ],
    examples=[
        ex("Anvarning tangalari",
           "Dushanba: 26 va 18 tanga, seshanba: 14 va 25 tanga. Qaysi kun ko‘p va qanchaga ko‘p tanga oldi?",
           ["Dushanba: $26 + 18 = 44$.", "Seshanba: $14 + 25 = 39$.", "$44 - 39 = 5$."],
           "Dushanba, 5 ta ko‘p", 16, "Anvar kompyuter o‘yinida tanga yig‘adi."),
    ],
    qs=[
        ch("Rasmdagi «26 + 15 = 13» da bitta cho‘pni ko‘chirib to‘g‘ri tenglik hosil qiling.",
           ["$28 - 15 = 13$", "$26 - 15 = 11$", "$26 + 15 = 41$"],
           ["«+» dagi tik cho‘pni olsak, «−» qoladi.", "Shu cho‘pni 6 ga qo‘ysak, 8 bo‘ladi.", "$28 - 15 = 13$ — to‘g‘ri."],
           15, "Cho‘pni tenglik to‘g‘ri bo‘ladigan qilib qayta qo‘ying", fig=one(15, 1)),
        ch("Sherzodning dasturi qaysi sonni noto‘g‘ri ajratdi?", ["21", "530", "402"],
           ["21 — ikki xonali: 0 yuzlik, 2 o‘nlik, 1 birlik.", "Dastur esa 2 yuzlik, 1 o‘nlik, 0 birlik deb yozdi."],
           15, "Sherzod sonlarni yuzliklar, o‘nliklar va birliklarga ajratuvchi dastur yaratdi.", fig=one(15, 2)),
        ch("Taqqoslang: $834$ … $856$", ["<", ">", "="],
           ["Yuzliklar teng: 8 va 8.", "O‘nliklar: 3 < 5.", "$834 < 856$."], 15, "834 □ 856 692 □ 695"),
        ch("Taqqoslang: $692$ … $695$", ["<", ">", "="],
           ["Yuzliklar va o‘nliklar teng.", "Birliklar: 2 < 5."], 15, "834 □ 856 692 □ 695"),
        ch("Diskning A tomonida 230 ta, B tomonida 225 ta o‘yin bor. Qaysi tomonda ko‘p?", ["A tomonida", "B tomonida", "Teng"],
           ["Yuzliklar teng: 2 va 2.", "O‘nliklar: 3 > 2.", "$230 > 225$."], 15, "Diskning A tomonida 230 ta o‘yin"),
        num("Chizmadagi qizil yo‘l: 1 dm 6 cm, 4 dm 7 cm va 5 dm 1 cm. Robot jami necha santimetr yurdi?", "114",
            ["$16 + 47 + 51$ cm.", "$16 + 47 = 63$, $63 + 51 = 114$ cm."],
            16, "Robot chizmada chizilgan yo‘ldan o‘tishi kerak.", fig=one(16, 1)),
        num("Ko‘k yo‘l: 7 dm 2 cm, 3 dm 3 cm, 5 dm 8 cm va 7 dm 9 cm. Robot jami necha santimetr yurdi?", "242",
            ["$72 + 33 = 105$.", "$105 + 58 = 163$.", "$163 + 79 = 242$ cm."],
            16, "Robot chizmada chizilgan yo‘ldan o‘tishi kerak.", fig=one(16, 1)),
        ch("A = 99, K = 64, E = 46, R = 76, X = 18. «18 99 64 46 76» qaysi so‘z?", ["XAKER", "XAKKER", "KAREX"],
           ["X: $37 - 19 = 18$, A: $67 + 32 = 99$, K: $91 - 27 = 64$.", "E: $75 - 29 = 46$, R: $58 + 18 = 76$.",
            "18 99 64 46 76 → X A K E R."],
           16, "dasturchi qanday ataladi? Hisoblang va bilib oling.", fig=one(16, 2)),
        ch("Taqqoslang: $640$ … $599$", [">", "<", "="],
           ["Yuzliklar: 6 > 5.", "$640 > 599$."], 16, "Sonlarni taqqoslang. 478 □ 487"),
        num("Robot oldinga 43 m va 28 m, keyin orqaga 37 m va 35 m yurdi. Qaysi yo‘nalishdagi yo‘l necha metr uzun?", "1",
            ["Oldinga: $43 + 28 = 71$ m.", "Orqaga: $37 + 35 = 72$ m.", "Orqaga 1 m uzun."],
            16, "Robot 43 metr to‘g‘riga yurdi"),
    ])

# 48-mavzu -------------------------------------------------------------
lesson(
    "Uch xonali sonlarni taqqoslash: buxgalterlar",
    figures=B.figs(17, 18),
    cards=[
        card("Xonalar soni bo‘yicha", "Istalgan uch xonali son ikki xonali va bir xonali sondan katta: $103 > 89$, $301 > 9$.",
             17, "Istalgan uch xonali son ikki xonali va bir xonali sondan katta.", figs=[one(17, 3)]),
        card("Ifodalarni taqqoslash", "Bir xil songa katta son qo‘shilsa, yig‘indi katta bo‘ladi: $m + 21 < m + 210$.",
             18, "Ifodalarni taqqoslang. a □ a + 290"),
        card("Boshqotirma", "Shaklni 4 ta teng qismga bo‘lish kerak: har bir qism bir xil shakl va bir xil katakchadan iborat.",
             17, "Shaklni 4 ta teng qismga bo‘ling.", figs=[one(17, 1)]),
    ],
    examples=[
        ex("Usta va shogird",
           "Usta 23 ta kosa va 17 ta lagan, shogirdi 12 ta kosa va 14 ta lagan yasadi. Jami nechta idish? Usta nechta ortiq yasagan?",
           ["Usta: $23 + 17 = 40$.", "Shogird: $12 + 14 = 26$.", "Jami: $40 + 26 = 66$. Farq: $40 - 26 = 14$."],
           "66 ta idish, usta 14 ta ortiq", 18, "Usta 23 ta kosa va 17 ta lagan yasadi."),
    ],
    qs=[
        num("Har bir xodim oyda kamida 175 soat ishlashi kerak. Jadvalda nechta xodim bu qoidaga rioya qilmagan?", "2",
            ["175 dan kam: Xaydarov — 173, Maxmudov — 174.", "Jami 2 xodim."],
            17, "kamida 175 soat ish joyida bo‘lishi kerak", fig=one(17, 2)),
        ch("Taqqoslang: $89$ … $103$", ["<", ">", "="],
           ["89 — ikki xonali, 103 — uch xonali.", "Uch xonali son katta."], 17, "Sonlarni taqqoslang. 34 □ 170"),
        ch("Taqqoslang: $450$ … $405$", [">", "<", "="],
           ["Yuzliklar teng.", "O‘nliklar: 5 > 0."], 17, "Sonlarni taqqoslang. 34 □ 170"),
        num("Madina noyabrda 27 tanga, dekabrda 13 tanga ko‘p yig‘di. Akmal noyabrda 32 tanga, dekabrda 8 tanga kam yig‘di. Madina necha tanga ko‘p yig‘di?", "11",
            ["Madina: $27 + 40 = 67$.", "Akmal: $32 + 24 = 56$.", "$67 - 56 = 11$."],
            17, "Noyabr oyida Madinada 27 tanga"),
        ch("Taqqoslang: $d + 453$ … $d + 289$", [">", "<", "="],
           ["Ikkalasida ham $d$ bor.", "$453 > 289$, demak $d + 453 > d + 289$."], 18, "Ifodalarni taqqoslang. a □ a + 290"),
        ch("Taqqoslang: $b$ … $b - 20$", [">", "<", "="],
           ["Sondan 20 ni ayirsak, u kichrayadi.", "$b > b - 20$."], 18, "Ifodalarni taqqoslang. a □ a + 290"),
        ch("Qaysi misol ortiqcha?", ["$94 - (40 - 4)$", "$45 + (8 + 9)$", "$75 - (6 + 7)$"],
           ["$45 + 17 = 62$, $46 + 16 = 62$, $28 + 34 = 62$, $91 - 29 = 62$, $75 - 13 = 62$.", "$94 - 36 = 58$ — boshqalardan farqli."],
           18, "qaysi biri ortiqcha ekanini aniqlang"),
        num("Jadval bo‘yicha: ishchi soat 7:00 dan 17:00 gacha ishlaydi. U necha soat ishlaydi?", "10",
            ["$17 - 7 = 10$ soat."], 18, "Har bir kasb egasi necha soat ishlashini aniqlang.", fig=one(18, 1)),
        num("Jadval bo‘yicha: ofitsiant 14:00 dan 23:00 gacha ishlaydi. U necha soat ishlaydi?", "9",
            ["$23 - 14 = 9$ soat."], 18, "Har bir kasb egasi necha soat ishlashini aniqlang.", fig=one(18, 1)),
        num("89 sonida nechta to‘liq o‘nlik bor?", "8",
            ["$89 = 8$ o‘nl. $9$ birl.", "Yuzlik yo‘q."], 18, "89 sonida nechta yuzlik va nechta onlik bor?"),
    ])

# 49-mavzu -------------------------------------------------------------
lesson(
    "Uch xonali sonlarni taqqoslash: jurnalistlar",
    figures=B.figs(19, 20),
    cards=[
        card("O‘sish va kamayish tartibi", "O‘sish tartibi — kichikdan kattaga: 4, 41, 56, 73, 108.\n\n"
             "Kamayish tartibi — kattadan kichikka: 735, 459, 448, 392.",
             19, "Sonlarni o‘sish tartibida yozing. 987 108 56"),
        card("Yo‘llar boshqotirmasi", "Xaritadagi barcha yo‘llarni bir martadan bosib o‘tish yo‘lini qidiring.",
             19, "Qanday qilib bu mamlakat bo‘ylab barcha yo‘llarni bir marta bosib o‘tish mumkin?", figs=[one(19, 1)]),
        card("Rassomning xatolari", "Rasmlarga diqqat bilan qarang: rassom har birida xato qilgan.",
             20, "Jurnalist jurnal rasmlarining har birida rassom xato qilganini payqadi.", figs=[one(20, 2)]),
    ],
    examples=[
        ex("Gazeta xodimlari",
           "Gazetada 37 jurnalist, jurnalistlardan 19 nafar kam fotograf va 6 nafar ko‘p muharrir ishlaydi. Jami necha kishi?",
           ["Fotograf: $37 - 19 = 18$.", "Muharrir: $37 + 6 = 43$.", "$37 + 18 + 43 = 98$."],
           "98 kishi", 19, "Gazetada 37 nafar jurnalist"),
    ],
    qs=[
        ch("Jurnalist gazetaga 120 ta, jurnalga 52 ta maqola yozdi. Qaysi nashrda maqolalari ko‘p?", ["Gazetada", "Jurnalda", "Teng"],
           ["120 — uch xonali, 52 — ikki xonali.", "$120 > 52$."], 19, "Jurnalist yil davomida gazetaga 120 ta"),
        num("376, 392, 459, 220, 735, 448 sonlarini kamayish tartibida yozing. Uchinchi o‘rinda qaysi son turadi?", "448",
            ["Kamayish tartibida: 735, 459, 448, 392, 376, 220.", "Uchinchisi — 448."], 19, "Bu sonlarni kamayish tartibida ayting."),
        num("987, 108, 56, 908, 307, 73, 4, 41, 441 sonlarini o‘sish tartibida yozing. Beshinchi o‘rinda qaysi son turadi?", "108",
            ["O‘sish tartibida: 4, 41, 56, 73, 108, 307, 441, 908, 987.", "Beshinchisi — 108."], 19, "Sonlarni o‘sish tartibida yozing. 987 108 56"),
        num("Maqoladagi sonlar: o‘ttiz, qirq besh, bir yuz qirq yetti, bir yuz o‘ttiz sakkiz, ikki yuz o‘n, yetti. Eng kattasi qaysi?", "210",
            ["Sonlar: 30, 45, 147, 138, 210, 7.", "Kamayish tartibida: 210, 147, 138, 45, 30, 7."],
            19, "Maqoladan barcha uchragan sonlarni ko‘chirib yozing"),
        ch("Taqqoslang: $100 + 30 + 2$ … $200 + 30 + 1$", ["<", ">", "="],
           ["$132$ va $231$.", "Yuzliklar: 1 < 2."], 20, "Sonlarni xona qo‘shiluvchilari yig‘indisi ko‘rinishida yozib taqqoslang."),
        ch("Taqqoslang: $500 + 9$ … $400 + 90$", [">", "<", "="],
           ["$509$ va $490$.", "Yuzliklar: 5 > 4."], 20, "Sonlarni xona qo‘shiluvchilari yig‘indisi ko‘rinishida yozib taqqoslang."),
        ch("Misollarni yeching va javoblarni o‘sish tartibida joylang. Qaysi so‘z hosil bo‘ladi?",
           ["INTERVYU", "INVENTAR", "TUNIVERY"],
           ["V 74, I 18, N 29, T 48, E 54, U 82, R 70, Y 79.", "O‘sish tartibida: 18 I, 29 N, 48 T, 54 E, 70 R, 74 V, 79 Y, 82 U."],
           20, "misollarni hisoblang va javoblarni o‘sish tartibida joylashtiring.", fig=one(20, 1)),
        num("Jurnalistlar 34 ta va 47 ta maqola tayyorladi. Gazetaning birinchi soniga 22 ta, ikkinchisiga 18 ta kiritildi. Nechta maqola zahirada?", "41",
            ["Tayyorlandi: $34 + 47 = 81$.", "Kiritildi: $22 + 18 = 40$.", "$81 - 40 = 41$."],
            20, "birinchi soniga 22 ta maqola, ikkinchi soniga 18 ta maqola kiritildi."),
        num("340, 207, 65, 9, 81, 810, 808, 921 sonlarini o‘sish tartibida yozing. Oxiridan ikkinchi son qaysi?", "810",
            ["O‘sish tartibida: 9, 65, 81, 207, 340, 808, 810, 921.", "Oxiridan ikkinchisi — 810."],
            20, "a) o‘sish tartibida - 340, 207, 65, 9, 81, 810, 808, 921"),
        num("70, 104, 780, 406, 6, 604, 64, 302 sonlarini kamayish tartibida yozing. Ikkinchi o‘rinda qaysi son turadi?", "604",
            ["Kamayish tartibida: 780, 604, 406, 302, 104, 70, 64, 6.", "Ikkinchisi — 604."],
            20, "b) kamayish tartibida - 70, 104, 780"),
    ])

finish()
