"""Matematika 2-sinf, 4-qism: ko‘paytirish xossalari, amallar tartibi va tenglamalar — kitobdagi 117-129-mavzular va yakuniy dars, 1-darsdan boshlab. PDF 5-32."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 4)
one = B.one

start("math-uz-g2-p4", 1, "Ko‘paytirish xossalari, amallar tartibi va tenglamalar",
      "grade2/g2p4-ch01-xossalar-tenglamalar.json", first=1)

# 117-mavzu ------------------------------------------------------------
lesson(
    "Ko‘paytirish xossalari: o‘rin almashtirish",
    figures=B.figs(5, 6),
    cards=[
        card("O‘rin almashtirish xossasi",
             "Ko‘paytuvchilarning o‘rinlari almashinishi bilan natija o‘zgarmaydi:\n\n$a \\cdot b = b \\cdot a$.\n\n"
             "Rasmda anorlar 3 qatorda 4 tadan, olmalar 4 qatorda 3 tadan: $4 \\cdot 3 = 3 \\cdot 4 = 12$.",
             5, "Ko‘paytuvchilarning o‘rinlari almashinishi bilan natija o‘zgarmaydi.", figs=[one(5, 2)]),
        card("Mehmondo‘stlik dasturxoni",
             "Bayram dasturxonida likopchalar qatorlab teriladi. Qatorlar va har bir qatordagi likopchalar sonini ko‘paytirib, jami likopchalarni tez sanash mumkin.",
             6, "Navro‘z munosabati bilan mahallada bayram dasturxoni yozildi.", figs=[one(5, 1), one(6, 1)]),
        card("Guruhlash xossasi",
             "Uchta sonni ko‘paytirganda ko‘paytuvchilarni istalgancha guruhlash mumkin:\n\n"
             "$(7 \\cdot 2) \\cdot 5 = 7 \\cdot (2 \\cdot 5) = 7 \\cdot 10 = 70$.",
             6, "Namuna bo‘yicha yozing va hisoblang."),
    ],
    examples=[
        ex("Qulay usul",
           "$70 \\cdot 3$ ni qulay usul bilan hisoblang.",
           ["O‘rin almashtiramiz: $70 \\cdot 3 = 3 \\cdot 70$.", "$3 \\cdot 7 = 21$, demak $3 \\cdot 70 = 210$."],
           "210", 5, "Ko‘paytirishning o‘rin almashtirish xossasidan foydalaning."),
    ],
    qs=[
        num("Rasmda anorlar 3 qatorda 4 tadan joylashgan. Nechta anor bor?", "12",
            ["$4 \\cdot 3 = 12$."], 5, "Ifoda tuzing. Ularda qanday umumiylik bor?", fig=one(5, 2)),
        num("Qulay usul bilan hisoblang: $3 \\cdot 60$.", "180",
            ["$3 \\cdot 6 = 18$, demak $3 \\cdot 60 = 180$."], 5, "Ko‘paytirishning o‘rin almashtirish xossasidan foydalaning."),
        num("Bir to‘plamda 6 ta finjon, bir qutida 5 ta to‘plam bor. Ikkita qutida jami nechta finjon bor?", "60",
            ["Bir qutida: $6 \\cdot 5 = 30$.", "Ikki qutida: $30 \\cdot 2 = 60$."], 5, "Bir qutida 5 ta finjonlar to‘plami bor."),
        num("Rasmdagi har bir stolga 2 qatorda 4 tadan likopcha qo‘yilgan. 5 ta stolga nechta likopcha qo‘yilgan?", "40",
            ["Bir stolga: $2 \\cdot 4 = 8$.", "5 ta stolga: $8 \\cdot 5 = 40$."], 6, "5 ta stolga nechta likopcha qo‘yilgan?", fig=one(6, 1)),
        ch("$(2 \\cdot 4) \\cdot 5$ va $2 \\cdot (4 \\cdot 5)$ ifodalari haqida nima to‘g‘ri?",
           ["Ikkalasi 40 ga teng", "Birinchisi katta", "Ikkinchisi katta", "Ikkalasi 13 ga teng"],
           ["$(2 \\cdot 4) \\cdot 5 = 8 \\cdot 5 = 40$.", "$2 \\cdot (4 \\cdot 5) = 2 \\cdot 20 = 40$.", "Ko‘paytuvchilarni guruhlash natijani o‘zgartirmaydi."], 6,
           "ifoda nimani anglatadi?"),
        num("Namuna bo‘yicha hisoblang: $5 \\cdot (8 \\cdot 2)$.", "80",
            ["$5 \\cdot (8 \\cdot 2) = (5 \\cdot 2) \\cdot 8 = 10 \\cdot 8 = 80$."], 6, "Namuna bo‘yicha yozing va hisoblang."),
        num("Har bir stolda 4 likopcha yeryong‘oq, 2 likopcha bodom, 4 likopcha yong‘oq va bir necha likopcha xandonpista. 3 ta stolda 42 ta likopcha. Har bir stolda nechta likopcha xandonpista bor?", "4",
            ["Bir stolda: $42 : 3 = 14$ likopcha.", "$4 + 2 + 4 = 10$.", "Xandonpista: $14 - 10 = 4$."], 6, "3 ta stol, 42 ta likopcha"),
        num("Hisoblang: $(4 \\cdot 2) \\cdot 5$.", "40",
            ["$4 \\cdot (2 \\cdot 5) = 4 \\cdot 10 = 40$."], 6, "Misollarni yeching."),
        num("$x$ sonini 3 ga bo‘lishdi va 9 ga ega bo‘lishdi. $x$ ni toping.", "27",
            ["$x : 3 = 9$.", "$x = 9 \\cdot 3 = 27$."], 6, "Tenglamalar tuzing va ularni yeching."),
        num("$z$ sonini 23 va 14 sonlari yig‘indisiga qo‘shishdi va 51 ga ega bo‘lishdi. $z$ ni toping.", "14",
            ["$(23 + 14) + z = 51$, ya’ni $37 + z = 51$.", "$z = 51 - 37 = 14$."], 6, "Tenglamalar tuzing va ularni yeching."),
    ])

# 118-mavzu ------------------------------------------------------------
lesson(
    "Ko‘paytirish xossalari: guruhlash",
    figures=B.figs(7, 8),
    cards=[
        card("Bir nechta ko‘paytuvchi",
             "Bir nechta sonni ko‘paytirishda ko‘paytuvchilarning o‘rnini almashtirish va ularni qulay guruhlash mumkin. Avval 10 hosil qiladigan juftlarni ko‘paytirish qulay:\n\n"
             "$5 \\cdot 2 \\cdot 4 = (5 \\cdot 2) \\cdot 4 = 10 \\cdot 4 = 40$.",
             7, "Ko‘paytirishning ma‘lum xossalaridan foydalanib hisoblang."),
        card("O‘lkamning madaniyati",
             "Toshkentdagi tarixiy joylar va Amir Temur muzeyi — o‘lkamiz madaniyatining bir qismi. Masalalarda shu joylarga sayohat haqida hisoblaymiz.",
             7, "Amir Temur muzeyiga boshlang‘ich sinf o‘quvchilari", figs=[one(7, 1), one(7, 2)]),
    ],
    examples=[
        ex("Muzeyga sayohat",
           "O‘quvchilar 3 guruhga bo‘lindi. Har bir guruh uchun 5 ta avtobus, har bir avtobusda 2 tadan sinf. Muzeyga nechta sinf borgan?",
           ["$3 \\cdot 5 \\cdot 2 = 3 \\cdot (5 \\cdot 2) = 3 \\cdot 10 = 30$."],
           "30 ta sinf", 7, "Muzeyga nechta sinf borgan?"),
    ],
    qs=[
        num("Qulay usul bilan hisoblang: $2 \\cdot 3 \\cdot 2 \\cdot 5$.", "60",
            ["$(2 \\cdot 5) \\cdot (3 \\cdot 2) = 10 \\cdot 6 = 60$."], 7, "Ko‘paytirishning ma‘lum xossalaridan foydalanib hisoblang."),
        num("Qulay usul bilan hisoblang: $5 \\cdot 2 \\cdot 2 \\cdot 4$.", "80",
            ["$(5 \\cdot 2) \\cdot (2 \\cdot 4) = 10 \\cdot 8 = 80$."], 7, "Ko‘paytirishning ma‘lum xossalaridan foydalanib hisoblang."),
        num("Hisoblang: $3 \\cdot 4 \\cdot 2 \\cdot 2$.", "48",
            ["$3 \\cdot 4 = 12$, $2 \\cdot 2 = 4$.", "$12 \\cdot 4 = 48$."], 7, "Ko‘paytirishning ma‘lum xossalaridan foydalanib hisoblang."),
        num("Rasmdagi sxemada 4 ta jamoa (2-“A”, 2-“B”, 2-“D”, 2-“E”), har birida 7 kishi va sardor. Tanlovda necha nafar ishtirokchi qatnashgan?", "32",
            ["Bir jamoada: $7 + 1 = 8$ kishi.", "4 ta jamoada: $8 \\cdot 4 = 32$."], 7,
            "Tanlovda necha nafar ishtirokchi qatnashgan?", fig=one(7, 3)),
        ch("Rasmdagi diagramma bo‘yicha qaysi yili hammasidan ko‘p bino qurilgan?", ["2019", "2020", "2018", "2021"],
           ["Eng baland ustun — 2019-yil: 9 ta bino."], 8, "Qaysi yili hammasidan ko‘p bino qurilgan?", fig=one(8, 1)),
        num("Rasmdagi diagramma bo‘yicha 2018-yilda nechta bino qurilgan?", "6",
            ["2018-yil ustuni 6 ga yetadi."], 8, "2018-yilda nechta bino qurilgan?", fig=one(8, 1)),
        num("Rasmdagi diagramma bo‘yicha 5 yil ichida hammasi bo‘lib nechta bino qurilgan?", "30",
            ["2017: 3, 2018: 6, 2019: 9, 2020: 8, 2021: 4.", "$3 + 6 + 9 + 8 + 4 = 30$."], 8,
            "5 yil ichida hammasi bo lib nechta bino qurilgan?", fig=one(8, 1)),
        ch("Kinoteatrda $a$ nafar o‘g‘il bola va $b$ nafar qiz bola 3 ta qatorni to‘liq band qilishdi. Har bir qatorda necha nafar bola o‘tirgan?",
           ["$(a + b) : 3$", "$a + b : 3$", "$(a + b) \\cdot 3$", "$a : 3 + b$"],
           ["Avval jami bolalar: $a + b$.", "Keyin 3 qatorga teng bo‘lamiz: $(a + b) : 3$. Qavs kerak, aks holda faqat $b$ bo‘linadi."], 8,
           "Har bir qatorda necha nafar bola o‘tirgan?"),
        ch("Hisoblang: $52$ cm $+ 48$ cm.", ["100 cm = 1 m", "90 cm", "10 dm 8 cm", "100 dm"],
           ["$52 + 48 = 100$ cm.", "100 cm = 1 m."], 8, "52 cm + 48 cm 30 dm : 6"),
        num("Birinchi jamoa 16 ta, ikkinchisi 1 ta kam, uchinchisi ikkinchidan 3 marta kam yodgorlik nomini aytdi. Hammasi bo‘lib nechta yodgorlik nomini aytishgan?", "36",
            ["Ikkinchi: $16 - 1 = 15$.", "Uchinchi: $15 : 3 = 5$.", "Jami: $16 + 15 + 5 = 36$."], 8,
            "nechta tarixiy yodgorliklar nomini ayta olganlar?"),
    ])

# 119-mavzu ------------------------------------------------------------
lesson(
    "Nolning xossalari",
    figures=B.figs(9, 10),
    cards=[
        card("Nolga ko‘paytirish",
             "Istalgan sonni nolga ko‘paytirganda, nol hosil bo‘ladi:\n\n$a \\cdot 0 = 0 \\cdot a = 0$.\n\n"
             "Masalan, $0 \\cdot 3 = 0 + 0 + 0 = 0$: uchta bo‘sh qo‘rada jami 0 ta kasal jonivor.",
             9, "Istalgan sonni nolga ko‘paytirganda, nol hosil bo‘ladi.", figs=[one(9, 1)]),
        card("Nolni bo‘lish",
             "Nolni istalgan (noldan farqli) songa bo‘lganda, nol hosil bo‘ladi:\n\n$0 : a = 0$.\n\n"
             "Masalan, 0 ta olmani 3 bolaga teng bo‘lsak, har biriga 0 ta tegadi: $0 : 3 = 0$.",
             10, "Nolni istalgan songa bo‘lganda, nol hosil bo‘ladi."),
        card("O‘lkam tabiati",
             "Buxoro bug‘ulari qo‘riqxonada saqlanadi. Ularning boshqacha nomini 6-topshiriqdagi harfli misollardan bilib olasiz.",
             10, "Buxoro bug‘ulari qo‘riqxonasiga 50 qop jelud", figs=[one(10, 1)]),
    ],
    examples=[
        ex("Uch qo‘ra",
           "Uchta qo‘raning har birida 6 kishi ishlaydi. Qo‘ralarda hammasi bo‘lib necha kishi ishlaydi? Agar qo‘ralarning birortasida ham kasal jonivor bo‘lmasa, jami nechta kasal jonivor bor?",
           ["Ishchilar: $6 \\cdot 3 = 18$.", "Kasal jonivorlar: har qo‘rada 0 ta, $0 \\cdot 3 = 0$."],
           "18 kishi; 0 ta kasal jonivor", 9, "Ularning har birida 6 kishi ishlaydi."),
    ],
    qs=[
        num("Uchta qo‘raning har birida 5 tadan bug‘u bolasi dunyoga keldi. Hammasi bo‘lib nechta bug‘u bolasi dunyoga kelgan?", "15",
            ["$5 \\cdot 3 = 15$."], 9, "Uchta qo‘raning har birida 5 tadan bug‘u bolasi dunyoga keldi."),
        num("Hisoblang: $7 \\cdot 0$.", "0",
            ["Istalgan sonni nolga ko‘paytirsak, 0 chiqadi."], 9, "Hisoblang va xulosa chiqaring."),
        num("Sanjar, Mahmud va Karim 18 ta olmani teng bo‘lib olishdi. Har bir bolaga nechtadan olma tegadi?", "6",
            ["$18 : 3 = 6$."], 9, "Agar ular 18 ta olma tergan bo‘lsalar"),
        ch("$0 : 3$ ifoda nimani anglatishi mumkin?",
           ["0 ta olmani 3 bolaga bo‘lsak, har biriga 0 ta tegadi", "3 ta olmani hech kimga bermaslik", "3 ta olmani 0 bolaga bo‘lish", "Har bir bolaga 3 tadan olma tegadi"],
           ["Bo‘linuvchi 0: bo‘ladigan narsa yo‘q.", "Demak har bir bolaga 0 ta tegadi: $0 : 3 = 0$."], 9,
           "0 : 3 ifoda nimani anglatishi mumkinligini"),
        num("Hisoblang: $0 : 4$.", "0",
            ["Nolni istalgan songa bo‘lganda, nol hosil bo‘ladi."], 10, "Nolni istalgan songa bo‘lganda, nol hosil bo‘ladi."),
        num("Qo‘riqxonaga 50 qop jelud keltirildi. Har kuni ertalab 5 qop, kechqurun ham shuncha berildi. Bu oziqa necha kunga yetadi?", "5",
            ["Bir kunda: $5 + 5 = 10$ qop.", "$50 : 10 = 5$ kun."], 10, "bu oziqa bug‘ularga necha kunga yetadi?", fig=one(10, 1)),
        ch("Qiymatlarni hisoblab, o‘sish tartibida joylashtiring: O $14 : 7 + 0 : 3$, N $(65 - 44) : 7$, G $5 \\cdot 6 - 8 \\cdot 3$, U $0 \\cdot 5 + 4 \\cdot 3$, L $(0 + 6) \\cdot 3$, X $7 \\cdot 7 - 6 \\cdot 8$. Buxoro bug‘ulari yana qanday ataladi?",
           ["XONGUL", "XOLGUN", "GULXON", "NOXGUL"],
           ["O: $2 + 0 = 2$. N: $21 : 7 = 3$. G: $30 - 24 = 6$.", "U: $0 + 12 = 12$. L: $6 \\cdot 3 = 18$. X: $49 - 48 = 1$.",
            "O‘sish tartibi: X(1), O(2), N(3), G(6), U(12), L(18) — XONGUL."], 10,
           "Buxoro bug‘ulari yana boshqacha qanday atalishini bilib oling."),
        num("Hisoblang: $0 \\cdot 5 + 4 \\cdot 3$.", "12",
            ["$0 \\cdot 5 = 0$, $4 \\cdot 3 = 12$.", "$0 + 12 = 12$."], 10, "Qiymatlarni hisoblang, ularni o‘sish tartibida joylashtiring"),
        num("Rasmdagi sxema bo‘yicha: daraxtzor 139 gektar, butazor undan 76 gektar kam, o‘tloqzor butazordan 7 marta kam. O‘tloqzor necha gektar?", "9",
            ["Butazor: $139 - 76 = 63$ gektar.", "O‘tloqzor: $63 : 7 = 9$ gektar."], 10,
            "esa butazordan 7 marta kam maydonni band etgan.", fig=one(10, 2)),
        num("Rasmdagi sxema bo‘yicha ko‘chatzorning yuzi necha gektarga teng (daraxtzor 139, butazor 63, o‘tloqzor 9 gektar)?", "211",
            ["$139 + 63 + 9 = 211$ gektar."], 10, "zorning yuzi necha gektarga teng?", fig=one(10, 2)),
    ])

# 120-mavzu ------------------------------------------------------------
lesson(
    "1 ga ko‘paytirish, 1 ga bo‘lish",
    figures=B.figs(11, 12),
    cards=[
        card("Bir bilan ko‘paytirish va bo‘lish",
             "Yodda tuting:\n\n$a \\cdot 1 = 1 \\cdot a = a$, $a : 1 = a$.\n\n"
             "Masalan, $6 \\cdot 1 = 6$ — oltita birlikni qo‘shsak 6 bo‘ladi; $99 : 1 = 99$.",
             11, "Agar imkoni bo‘lsa, ko‘paytirishni qo‘shish bilan almashtiring."),
        card("Tog‘ sayyohligi",
             "O‘zbekiston tog‘larida sayyohlar chodirlarda dam oladi, osma yo‘llarda tog‘ga chiqadi. Rasmlardagi ifodalar chodirlar sonini ko‘rsatadi.",
             11, "Rasmlar yonidagi ifodalar nimani anglatadi?", figs=[one(11, 1)]),
    ],
    examples=[
        ex("Chodirlar",
           "Chodirlar yonidagi ifodalar $4 \\cdot 2$ va $4 \\cdot 1$ nimani anglatadi?",
           ["$4 \\cdot 2$: 2 xil rangdagi chodir, har biridan 4 tadan — $4 + 4 = 8$ ta.", "$4 \\cdot 1$: bitta rangdagi 4 ta chodir — 4 ta."],
           "8 ta va 4 ta chodir", 11, "Rasmlar yonidagi ifodalar nimani anglatadi?"),
    ],
    qs=[
        num("Rasmdagi chap tomonda $4 \\cdot 2$ ifodasi yozilgan. Chap rasmda nechta chodir bor?", "8",
            ["$4 \\cdot 2 = 4 + 4 = 8$."], 11, "Rasmlar yonidagi ifodalar nimani anglatadi?", fig=one(11, 2)),
        num("Hisoblang: $99 \\cdot 1$.", "99",
            ["Istalgan sonni 1 ga ko‘paytirsak, o‘zi chiqadi."], 11, "Agar imkoni bo‘lsa, ko‘paytirishni qo‘shish bilan almashtiring."),
        num("Mehmonxonada har bir sayyohga bir piyoladan choy berildi. Hammasi bo‘lib 49 piyola tarqatildi. Necha nafar sayyoh bo‘lgan?", "49",
            ["$49 : 1 = 49$."], 11, "Hammasi bo‘lib 49 piyola choy tarqatildi."),
        num("Rasmdagi ikkita osma yo‘lning har birida 9 tadan o‘rindiq. Birida juft o‘rindiqlar, ikkinchisida yakka o‘rindiqlar. Juft o‘rindiqli yo‘lda nechta o‘rin bor?", "18",
            ["Juft o‘rindiq — 2 o‘rin.", "$9 \\cdot 2 = 18$."], 12, "Har bir osma yo‘lda nechta o‘rin bor?", fig=one(12, 1)),
        num("Yakka o‘rindiqli osma yo‘lda (9 ta o‘rindiq) nechta o‘rin bor?", "9",
            ["$9 \\cdot 1 = 9$."], 12, "ikkinchisida esa yakka o‘rindiqlar o‘rnatilgan."),
        num("Tenglamani yeching: $15 \\cdot x = 15$.", "1",
            ["$x = 15 : 15 = 1$."], 12, "Tenglamalarni yeching."),
        num("Tenglamani yeching: $x : 6 = 1$.", "6",
            ["$x = 1 \\cdot 6 = 6$."], 12, "Tenglamalarni yeching."),
        ch("Qaysi tenglamaning yechimi $x = 0$ emas?",
           ["$12 : x = 12$", "$x : 5 = 0$", "$x \\cdot 7 = 0$", "$8 \\cdot x = 0$"],
           ["$12 : x = 12$ da $x = 12 : 12 = 1$.", "Qolgan uchtasida $x = 0$."], 12, "Tenglamalarni yeching."),
        num("9 ta jamoaning har biri tog‘ cho‘qqisiga bittadan bayroq o‘rnatdi. Hammasi bo‘lib nechta bayroq o‘rnatilgan?", "9",
            ["$9 \\cdot 1 = 9$."], 12, "Agar musobaqada 9 ta jamoa ishtirok etgan bo‘lsa"),
    ])

# 121-mavzu ------------------------------------------------------------
lesson(
    "Ikki amalli ifodalar",
    figures=B.figs(13, 14),
    cards=[
        card("Ikki amalli ifoda",
             "Ifodada ikkita amal bo‘lsa, ularni tartib bilan bajaramiz. Faqat ko‘paytirish va bo‘lishdan iborat ifodada amallar chapdan o‘ngga bajariladi.\n\n"
             "Namuna: $6 \\cdot 3 : 9 = 18 : 9 = 2$.",
             13, "Misollarni namuna bo‘yicha yeching."),
        card("Gullab yashnagan bog‘",
             "Daraxt bizga meva, yog‘och, qog‘oz va dori beradi. Maktab bog‘ida gulpushtilarga lola, nargis va sumbul ekiladi.",
             13, "Amallar tartibi.", figs=[one(13, 1), one(13, 2)]),
    ],
    examples=[
        ex("Sumbullar",
           "O‘quvchilar 4 gulpushti lola, lolalardan 6 marta ko‘p nargis, nargislardan 3 marta kam sumbul ekdilar. Necha gulpushti sumbul ekdilar?",
           ["Nargis: $4 \\cdot 6 = 24$.", "Sumbul: $24 : 3 = 8$.", "Bitta ifoda: $4 \\cdot 6 : 3 = 8$."],
           "8 gulpushti", 13, "necha gulpushti sumbul ekdilar?"),
    ],
    qs=[
        num("Rasmdagi diagrammada bog‘dagi 100 ta daraxt: teraklar 50, emanlar 10, chinorlar ?. Nechta chinor bor?", "40",
            ["$100 - 50 - 10 = 40$."], 13, "Agar bog‘da hammasi bo‘lib 100 ta daraxt bo‘lsa", fig=one(13, 3)),
        ch("Rasmdagi diagramma bo‘yicha $50 : 10$ ifodasi nimani anglatadi?",
           ["Teraklar emanlardan necha marta ko‘p", "Teraklar va emanlar birgalikda nechta", "Chinorlar nechta", "Teraklar emanlardan nechta ko‘p"],
           ["50 — teraklar, 10 — emanlar.", "Bo‘lish «necha marta ko‘p»ni topadi: $50 : 10 = 5$ marta."], 13,
           "Ushbu ifodalar nimani anglatishi mumkin?", fig=one(13, 3)),
        num("Namuna bo‘yicha yeching: $21 : 3 \\cdot 2$.", "14",
            ["Chapdan o‘ngga: $21 : 3 = 7$.", "$7 \\cdot 2 = 14$."], 13, "Misollarni namuna bo‘yicha yeching."),
        num("Namuna bo‘yicha yeching: $25 : 5 \\cdot 7$.", "35",
            ["$25 : 5 = 5$.", "$5 \\cdot 7 = 35$."], 13, "Misollarni namuna bo‘yicha yeching."),
        ch("Bog‘da $a$ ta ignabargli daraxt, ulardan 2 marta ko‘p yaproqli daraxt bor. Hammasi bo‘lib nechta daraxt bor?",
           ["$a + a \\cdot 2$", "$a \\cdot 2$", "$a + 2$", "$a + a : 2$"],
           ["Yaproqli: $a \\cdot 2$.", "Jami: $a + a \\cdot 2$."], 14, "Bog‘da hammasi bo‘lib nechta daraxt bor?"),
        num("Rasmdagi sxema bo‘yicha: jami 284 ta gul — atirgullar 75, qo‘qongullar 64, pionlar 81, gerberlar ?. Nechta gerber keltirilgan?", "64",
            ["$75 + 64 + 81 = 220$.", "$284 - 220 = 64$."], 14, "Shaharni ko‘kalamzorlashtirish uchun gullar keltirildi.", fig=one(14, 1)),
        num("Rasmdagi jadval bo‘yicha: 4 ta maysazorning har birida 6 tadan gulpushti. Jami nechta gulpushti?", "24",
            ["$4 \\cdot 6 = 24$."], 14, "Jadval bo‘yicha masalalar o‘ylab toping.", fig=one(14, 2)),
        num("Rasmdagi jadval bo‘yicha: 8 ta maysazorda jami 32 ta gulpushti. Bir maysazorda nechta gulpushti?", "4",
            ["$32 : 8 = 4$."], 14, "Jadval bo‘yicha masalalar o‘ylab toping.", fig=one(14, 2)),
        num("Hisoblang: $8 : 4 \\cdot 9$.", "18",
            ["$8 : 4 = 2$.", "$2 \\cdot 9 = 18$."], 14, "Bog‘da nechta gul bor?"),
        num("Hisoblang: $10 : 2 \\cdot 8$.", "40",
            ["$10 : 2 = 5$.", "$5 \\cdot 8 = 40$."], 14, "Bog‘da nechta gul bor?"),
    ])

# 122-mavzu ------------------------------------------------------------
lesson(
    "Amallarning bajarilish tartibi",
    figures=B.figs(15, 16),
    cards=[
        card("Chapdan o‘ngga",
             "Faqat qo‘shish bilan ayirish yoki ko‘paytirish bilan bo‘lish amallarini o‘z ichiga olgan ifodalarda amallar chapdan o‘ngga tomon tartib bilan bajariladi.\n\n"
             "$126 - 24 + 12 = 102 + 12 = 114$; $15 : 5 \\cdot 2 = 3 \\cdot 2 = 6$.",
             15, "amallar chapdan o‘ngga tomon tartib bilan bajariladi.", figs=[one(15, 1)]),
        card("Avval ko‘paytirish va bo‘lish",
             "Ifodada qo‘shish yoki ayirish bilan birga ko‘paytirish yoki bo‘lish bo‘lsa, avval ko‘paytirish va bo‘lish bajariladi.\n\n"
             "Namuna: $96 - 5 \\cdot 4 = 96 - 20 = 76$; $36 : 6 + 81 = 6 + 81 = 87$.",
             16, "Namuna bo‘yicha bajaring."),
    ],
    examples=[
        ex("Anor terimi",
           "Bir butadan 9 kg, ikkinchi butadan ikki marta ko‘p anor terildi. Ikki butadan necha kilogramm anor terilgan?",
           ["Ikkinchi butadan: $9 \\cdot 2 = 18$ kg.", "Jami: $9 + 9 \\cdot 2 = 9 + 18 = 27$ kg."],
           "27 kg", 15, "Ikki butadan necha kilogramm anor terib olingan?"),
    ],
    qs=[
        num("Birinchi qopda 48 kg, ikkinchi qopda 6 marta kam bug‘doy bor. Ikkita qopda necha kilogramm bug‘doy bor?", "56",
            ["Ikkinchi qop: $48 : 6 = 8$ kg.", "Jami: $48 + 8 = 56$ kg."], 15, "Ikkita qopda necha kilogramm bug‘doy bor?"),
        num("Hisoblang: $341 - 214 - 100$.", "27",
            ["Chapdan o‘ngga: $341 - 214 = 127$.", "$127 - 100 = 27$."], 15, "Faqat qo‘shish bilan ayirish yoki ko‘paytirish bilan"),
        num("Hisoblang: $15 : 5 \\cdot 2$.", "6",
            ["$15 : 5 = 3$.", "$3 \\cdot 2 = 6$."], 15, "Faqat qo‘shish bilan ayirish yoki ko‘paytirish bilan"),
        num("Ko‘paytmasi 36 ga teng bo‘lgan nechta sonlar juftligi bor ($2 \\cdot 18$ va $18 \\cdot 2$ bitta deb hisoblang)?", "5",
            ["$1 \\cdot 36$, $2 \\cdot 18$, $3 \\cdot 12$, $4 \\cdot 9$, $6 \\cdot 6$.", "Jami 5 ta."], 15,
            "Har bir son uchun nechta shunday variant hosil bo‘lishi mumkin?"),
        num("Namuna bo‘yicha bajaring: $69 - 3 \\cdot 6$.", "51",
            ["Avval ko‘paytirish: $3 \\cdot 6 = 18$.", "$69 - 18 = 51$."], 16, "Namuna bo‘yicha bajaring."),
        num("Namuna bo‘yicha bajaring: $42 + 14 : 2$.", "49",
            ["Avval bo‘lish: $14 : 2 = 7$.", "$42 + 7 = 49$."], 16, "Namuna bo‘yicha bajaring."),
        ch("$19 + 7 \\cdot 7$ ifodasining qiymati qaysi?", ["68", "182", "33", "56"],
           ["Avval ko‘paytirish: $7 \\cdot 7 = 49$.", "$19 + 49 = 68$. (182 — noto‘g‘ri tartib: $26 \\cdot 7$.)"], 16, "Namuna bo‘yicha bajaring."),
        num("Rasmdagi har bir yashikda 9 kg pomidor. Hamma yashiklarda necha kilogramm pomidor bor?", "36",
            ["Rasmda 4 ta yashik.", "$9 \\cdot 4 = 36$ kg."], 16, "Jadvalni rasm bo‘yicha to‘ldiring.", fig=one(16, 1)),
        num("Jadvalda $a = 36$, $b = 6$, $c = a : b$, $d = c + 14$. $d$ ni toping.", "20",
            ["$c = 36 : 6 = 6$.", "$d = 6 + 14 = 20$."], 16, "Jadvalni daftaringizga ko‘chirib chizing. Uni to‘ldiring."),
        num("Yuk mashinasi birinchi safar 454 ta, ikkinchi safar 127 ta kam, uchinchi safar ikkinchidan 144 ta ko‘p tarvuz keltirdi. Uchinchi safar birinchidan nechta ko‘p tarvuz keltirgan?", "17",
            ["Ikkinchi: $454 - 127 = 327$.", "Uchinchi: $327 + 144 = 471$.", "$471 - 454 = 17$."], 16,
            "Mashina qachon ko‘p tarvuz keltirgan"),
    ])

# 123-mavzu ------------------------------------------------------------
lesson(
    "Amallar tartibi: avval ko‘paytirish va bo‘lish",
    figures=B.figs(17, 18),
    cards=[
        card("Amallar tartibi",
             "Sonli ifodalarda amallar quyidagi tartibda bajariladi: dastlab ko‘paytirish va bo‘lish tartib bilan chapdan o‘ngga; keyin qo‘shish va ayirish tartib bilan chapdan o‘ngga.\n\n"
             "$135 - 7 \\cdot 8 + 14 = 135 - 56 + 14 = 93$.",
             17, "dastlab ko‘paytirish va bo‘lish tartib bilan chapdan", figs=[one(17, 1)]),
        card("Paxta chanoqlari",
             "Birinchi tupda $a$ ta chanoq bo‘lsa, ikkinchi tupdagi chanoqlar soni masalaga qarab topiladi: $b$ ta ko‘p — $a + b$, $b$ marta ko‘p — $a \\cdot b$, $b$ ta kam — $a - b$, $b$ marta kam — $a : b$.",
             17, "Masalalarga doir ifodalar yozing."),
    ],
    examples=[
        ex("Ikki tup",
           "Birinchi tupda $a$ ta chanoq, ikkinchi tupda $b$ marta ko‘p. Ikki tupda jami nechta chanoq?",
           ["Ikkinchi tupda: $a \\cdot b$.", "Jami: $a + a \\cdot b$."],
           "$a + a \\cdot b$", 17, "Masalalarga doir ifodalar yozing."),
    ],
    qs=[
        ch("Birinchi tupda $a$ ta chanoq, ikkinchi tupda $b$ marta kam. Ikki tupda jami nechta chanoq?",
           ["$a + a : b$", "$a + a \\cdot b$", "$a + a - b$", "$(a + a) : b$"],
           ["Ikkinchi tupda: $a : b$.", "Jami: $a + a : b$."], 17, "Masalalarga doir ifodalar yozing."),
        num("Hisoblang: $6 : 2 + 20 + 11$.", "34",
            ["Avval bo‘lish: $6 : 2 = 3$.", "$3 + 20 + 11 = 34$."], 17, "Amallarning bajarilish tartibiga rioya qilgan holda hisoblang."),
        num("Hisoblang: $21 + 24 : 6 - 17 + 46$.", "54",
            ["Avval bo‘lish: $24 : 6 = 4$.", "Chapdan o‘ngga: $21 + 4 - 17 + 46 = 54$."], 17, "Amallarning bajarilish tartibiga rioya qilgan holda hisoblang."),
        num("Hisoblang: $42 : 6 + 36 : 9$.", "11",
            ["$42 : 6 = 7$, $36 : 9 = 4$.", "$7 + 4 = 11$."], 17, "Amallarning bajarilish tartibiga rioya qilgan holda hisoblang."),
        num("Jadvalda $a = 7$, $b = a \\cdot 3$, $c = b - 5$, $d = c + 2$. $d$ ni toping.", "18",
            ["$b = 21$.", "$c = 21 - 5 = 16$.", "$d = 16 + 2 = 18$."], 18, "Jadvalni daftaringizga ko‘chirib chizing va to‘ldiring."),
        num("Amallar dasturini tuzib hisoblang: $28 - 14 : 2 + 5$.", "26",
            ["1) $14 : 2 = 7$.", "2) $28 - 7 = 21$.", "3) $21 + 5 = 26$."], 18, "Amallar dasturini tuzing."),
        num("Amallar dasturini tuzib hisoblang: $24 + 4 \\cdot 6 - 16$.", "32",
            ["1) $4 \\cdot 6 = 24$.", "2) $24 + 24 = 48$.", "3) $48 - 16 = 32$."], 18, "Amallar dasturini tuzing."),
        num("Rasmdagi sxema bo‘yicha: I bochkada 36 l, II bochkada 9 l kam, III bochkada I va II bochkalardagidan birgalikda 7 marta kam. Uchala bochkada jami necha litr?", "72",
            ["II: $36 - 9 = 27$ l.", "III: $(36 + 27) : 7 = 63 : 7 = 9$ l.", "Jami: $36 + 27 + 9 = 72$ l."], 18,
            "Sxema bo‘yicha masala o‘ylab toping va uni yeching.", fig=one(18, 1)),
        num("Hisoblang: $82 - 54 : 9$.", "76",
            ["$54 : 9 = 6$.", "$82 - 6 = 76$."], 18, "Jadvalni daftaringizga ko‘chirib chizing va to‘ldiring."),
        ch("$74 - 45 : 9$ ifodaning qiymati qaysi?", ["69", "29", "9", "79"],
           ["Avval bo‘lish: $45 : 9 = 5$.", "$74 - 5 = 69$."], 18, "Jadvalni daftaringizga ko‘chirib chizing va to‘ldiring."),
    ])

# 124-mavzu ------------------------------------------------------------
lesson(
    "Qavsli ifodalarda amallar tartibi",
    figures=B.figs(19, 20),
    cards=[
        card("Qavslar",
             "Qavsli ifodalarda amallarning bajarilish tartibi:\n\n1. Qavslar ichidagi amallar birinchi navbatda bajariladi.\n"
             "2. Keyin ko‘paytirish va bo‘lish tartib bilan chapdan o‘ngga bajariladi.\n3. Oxirida qo‘shish va ayirish bajariladi.\n\n"
             "Namuna: $100 - (91 - 9) = 100 - 82 = 18$.",
             19, "Qavslar ichidagi amallar birinchi navbatda bajariladi."),
        card("Buyuk ipak yo‘li",
             "Ipak yo‘lidagi karvonlarda tuyalarga gazlama va boshqa yuklar ortilgan. Karvondagi tuyalarni yarmiga bo‘lish uchun avval ularni qo‘shish kerak — buni qavs ko‘rsatadi.",
             19, "Karvonda 6 ta bir o‘rkachli va 8 ta ikki o‘rkachli tuya bor.", figs=[one(19, 1)]),
    ],
    examples=[
        ex("Xatoni toping",
           "Karvonda 6 ta bir o‘rkachli va 8 ta ikki o‘rkachli tuya bor. Tuyalarning yarmiga gazlama ortilgan. $6 + 8 : 2 = 6 + 4 = 10$ ifodadagi xato nima?",
           ["Yarmini topish uchun avval hamma tuyalarni qo‘shish kerak.", "To‘g‘risi: $(6 + 8) : 2 = 14 : 2 = 7$."],
           "7 ta tuya; qavs kerak", 19, "ifodadagi xatoni toping."),
    ],
    qs=[
        num("Namuna bo‘yicha yeching: $254 - (60 + 6)$.", "188",
            ["$60 + 6 = 66$.", "$254 - 66 = 188$."], 19, "Misollarni namuna bo‘yicha yeching"),
        num("Namuna bo‘yicha yeching: $345 - (121 - 8)$.", "232",
            ["$121 - 8 = 113$.", "$345 - 113 = 232$."], 19, "Misollarni namuna bo‘yicha yeching"),
        num("Hisoblang: $(81 - 9) : 9$.", "8",
            ["Qavs: $81 - 9 = 72$.", "$72 : 9 = 8$."], 19, "Qavslar ichidagi amallar birinchi navbatda bajariladi."),
        num("Hisoblang: $81 - 9 : 9$.", "80",
            ["Qavs yo‘q — avval bo‘lish: $9 : 9 = 1$.", "$81 - 1 = 80$."], 19, "Keyin ko‘paytirish va bo‘lish tartib bilan chapdan"),
        ch("$12 - 3 \\cdot 4$ va $(12 - 3) \\cdot 4$ ifodalarining qiymatlari qaysi?",
           ["0 va 36", "36 va 0", "36 va 36", "0 va 0"],
           ["$12 - 3 \\cdot 4 = 12 - 12 = 0$.", "$(12 - 3) \\cdot 4 = 9 \\cdot 4 = 36$."], 19, "Qavslar ichidagi amallar birinchi navbatda bajariladi."),
        num("Rasmdagi sxema bo‘yicha: $49 : 7 + 45 : 9 + 36 : 6$ yig‘indini toping.", "18",
            ["$7 + 5 + 6 = 18$."], 20, "Sxema bo‘yicha ifoda tuzing.", fig=one(20, 1)),
        num("Halima xola 30 m gazlama oldi. 18 m dan choyshab, qolganidan 6 ta yostiq jildi tikdi. Bitta yostiq jildiga necha metr ketgan?", "2",
            ["$(30 - 18) : 6 = 12 : 6 = 2$ m."], 20, "Bitta yostiq jildiga necha metr gazlama ketgan?"),
        ch("Taqqoslang: $48 : 8 + 10$ va $48 : 6 + 12$.", ["$16 < 20$", "$16 > 20$", "$16 = 16$", "$6 < 8$"],
           ["$48 : 8 + 10 = 6 + 10 = 16$.", "$48 : 6 + 12 = 8 + 12 = 20$.", "$16 < 20$."], 20, "Qonuniyatni aniqlang, yana beshta misol yozing."),
        num("Rasmdagi sxema bo‘yicha: sopol va kashta buyumlari birgalikda 284 ta, sopol 181 ta. Nechta kashta bor?", "103",
            ["$181 + x = 284$.", "$x = 284 - 181 = 103$."], 20, "Sxemalar bo‘yicha masalalar o‘ylab toping.", fig=one(20, 2)),
        num("Rasmdagi sxema bo‘yicha: ipak va jun birgalikda 943 m, jun 451 m. Ipak necha metr?", "492",
            ["$x + 451 = 943$.", "$x = 943 - 451 = 492$ m."], 20, "Ularga doir tenglamalar yozing.", fig=one(20, 2)),
    ])

finish()
