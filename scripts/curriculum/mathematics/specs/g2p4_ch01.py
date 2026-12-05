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

# 125-mavzu ------------------------------------------------------------
lesson(
    "Amallar tartibi: murakkab ifodalar",
    figures=B.figs(21, 22),
    cards=[
        card("Ko‘p amalli ifoda",
             "Murakkab ifodada ham tartib bir xil: avval qavs ichidagi amallar, keyin ko‘paytirish va bo‘lish, oxirida qo‘shish va ayirish.\n\n"
             "$(27 : 3 + 15) - 18 : 3 = (9 + 15) - 6 = 24 - 6 = 18$.",
             21, "(27 : 3 + 15) - 18 :", figs=[one(21, 1)]),
        card("Muzey eksponatlari",
             "Diagrammada muzeydagi eksponatlar: matolar 8, kiyimlar 6, qurollar 12, idishlar 4. Har bir ustunning yarmi bir qavatda turadi.",
             21, "Muzey eksponatlari baravardan ikkita qavatga taqsimlangan.", figs=[one(21, 2)]),
    ],
    examples=[
        ex("Ko‘rgazma zallari",
           "Muzeyga 16 ta surat, 28 ta ko‘za va 4 ta haykalcha keltirilib, 4 ta zalga baravar joylashtirildi. Har bir zalda nechta eksponat bor?",
           ["Jami: $16 + 28 + 4 = 48$.", "Bir zalda: $48 : 4 = 12$.", "Bitta ifoda: $(16 + 28 + 4) : 4 = 12$."],
           "12 ta", 21, "Har bir zalda jami nechta eksponat bor?"),
    ],
    qs=[
        num("Hisoblang: $(51 - 54 : 6) + 17$.", "59",
            ["Qavs ichida avval bo‘lish: $54 : 6 = 9$, $51 - 9 = 42$.", "$42 + 17 = 59$."], 21, "(51 - 54 : 6) + 17"),
        num("Hisoblang: $(16 + 16 : 2) - 24 : 6$.", "20",
            ["Qavs: $16 + 8 = 24$.", "$24 : 6 = 4$.", "$24 - 4 = 20$."], 21, "(16 + 16 : 2) - 24"),
        num("Hisoblang: $(46 + 54) : 10 + 56$.", "66",
            ["$(46 + 54) = 100$.", "$100 : 10 = 10$.", "$10 + 56 = 66$."], 21, "(46 + 54) : 10 + 56"),
        num("Rasmdagi diagramma bo‘yicha muzeyda jami nechta eksponat bor?", "30",
            ["$8 + 6 + 12 + 4 = 30$."], 21, "Butun muzeyda qancha borligini-chi?", fig=one(21, 2)),
        num("Rasmdagi diagramma bo‘yicha eksponatlar ikki qavatga baravar taqsimlangan. Bir qavatda nechta eksponat bor?", "15",
            ["Jami 30 ta.", "$30 : 2 = 15$ (yoki $4 + 3 + 6 + 2 = 15$)."], 21,
            "Har bir qavatda nechtadan eksponat borligini qanday", fig=one(21, 2)),
        num("Tenglamani yeching: $x : 4 = 8$.", "32",
            ["$x = 8 \\cdot 4 = 32$."], 21, "Tenglamalarni yeching."),
        ch("Uyda $a$ ta xonadon bor. $b$ tasi bir xonali, ikki xonalilar bir xonalilardan 2 marta ko‘p, qolganlari uch xonali. Nechta uch xonali xonadon bor?",
           ["$a - b - b \\cdot 2$", "$(a + b) - c$", "$(a + b + c) : 2$", "$a - b \\cdot 2$"],
           ["Ikki xonalilar: $b \\cdot 2$.", "Uch xonalilar: $a - b - b \\cdot 2$."], 22, "Uyda nechta uch xonali xonadon bor?"),
        num("Yangi uyga 100 ta rom keltirildi. 28 tasi birinchi qavatdagi do‘konlarga, qolganlari yuqori qavatlarga 9 tadan qo‘yildi. Bu uy necha qavatli?", "9",
            ["Yuqori qavatlar: $(100 - 28) : 9 = 72 : 9 = 8$.", "Birinchi qavat bilan: $8 + 1 = 9$ qavat."], 22, "Bu uy necha qavatli?"),
        ch("$72 : 8 + 25 : 5 - (70 - 67) + 8$ ifodada amallar ostiga a, g, r, a, z, r harflari yozilgan. Harflarni amallar bajarilish tartibida o‘qing. Qadimiy san‘at ustasining kasbi qanday ataladi?",
           ["ZARGAR", "GARZAR", "RAZGAR", "AGRZAR"],
           ["1) qavs $(70 - 67)$ — z.", "2) $72 : 8$ — a, 3) $25 : 5$ — r.", "4) qo‘shish — g, 5) ayirish — a, 6) qo‘shish — r.", "ZARGAR; qiymati $9 + 5 - 3 + 8 = 19$."], 22,
           "Ifodani hisoblang va harflarni amallarning bajarilish tartibi"),
        num("Jadvalda $P = (a + b) \\cdot 2$ qonuniyati bor ($a = 2$, $b = 4$ da $P = 12$). $a = 4$, $b = 6$ bo‘lsa, $P$ ni toping.", "20",
            ["$(4 + 6) \\cdot 2 = 10 \\cdot 2 = 20$."], 22, "Qonuniyatni aniqlang va jadvalni to‘ldiring."),
    ])

# 126-mavzu ------------------------------------------------------------
lesson(
    "Tenglamalar",
    figures=B.figs(23, 24),
    cards=[
        card("Tenglama, noma‘lum, ildiz",
             "Noma‘lum son harf bilan belgilangan tenglik tenglama deyiladi. Tenglamani to‘g‘ri tenglikka aylantiradigan son uning ildizi.\n\n"
             "Masalan, $59 + x = 128$ tenglamaning ildizi $x = 128 - 59 = 69$.",
             23, "Tenglama, noma‘lum, ildiz.", figs=[one(23, 1)]),
        card("Noma‘lum qo‘shiluvchi, ko‘paytuvchi, bo‘linuvchi",
             "Noma‘lum qo‘shiluvchi = yig‘indi − ma‘lum qo‘shiluvchi.\nNoma‘lum ko‘paytuvchi = ko‘paytma : ma‘lum ko‘paytuvchi.\n"
             "Noma‘lum bo‘linuvchi = bo‘linma · bo‘luvchi; noma‘lum bo‘luvchi = bo‘linuvchi : bo‘linma.",
             23, "Tenglamalarni yeching."),
    ],
    examples=[
        ex("Gulli piyolalar",
           "Ustaxonada 42 ta piyolaga, piyolalardan 7 marta kam choynakka va bir nechta laganga gul chizildi. Jami 87 ta buyum. Nechta laganga gul chizilgan?",
           ["Choynaklar: $42 : 7 = 6$.", "Tenglama: $42 + 6 + x = 87$, ya’ni $48 + x = 87$.", "$x = 87 - 48 = 39$."],
           "39 ta lagan", 23, "nechta laganga gul chizilgan?"),
    ],
    qs=[
        num("Rasmdagi sxema: laganlar 59 ta va ko‘zalar $x$ ta, jami 128 ta. $x$ ni toping.", "69",
            ["$59 + x = 128$.", "$x = 128 - 59 = 69$."], 23, "Sxemalar bo‘yicha tenglamalar yozing.", fig=one(23, 2)),
        num("Rasmdagi sxema: tuvaklar $x$ ta va choynaklar 48 ta, jami 97 ta. $x$ ni toping.", "49",
            ["$x + 48 = 97$.", "$x = 97 - 48 = 49$."], 23, "Sxemalar bo‘yicha tenglamalar yozing.", fig=one(23, 2)),
        num("Tenglamani yeching: $6 \\cdot c = 42$.", "7",
            ["$c = 42 : 6 = 7$."], 23, "Tenglamalarni yeching."),
        num("Tenglamani yeching: $k : 5 = 6$.", "30",
            ["$k = 6 \\cdot 5 = 30$."], 23, "Tenglamalarni yeching."),
        num("Rasmdagi sxema bo‘yicha $x$ ni toping: $a = 2$, $b = 9$. ($a \\cdot b > 30$ bo‘lsa 15 ni ayiramiz, aks holda 5 ni qo‘shamiz.)", "23",
            ["$2 \\cdot 9 = 18$.", "$18 > 30$ emas — «Yo‘q»: $18 + 5 = 23$."], 24, "Jadvalni toldiring.", fig=one(24, 1)),
        num("Rasmdagi sxema bo‘yicha $x$ ni toping: $a = 7$, $b = 6$.", "27",
            ["$7 \\cdot 6 = 42$.", "$42 > 30$ — «Ha»: $42 - 15 = 27$."], 24, "Jadvalni toldiring.", fig=one(24, 1)),
        num("Tanlovda 2-“A” dan 25, 2-“B” dan 2 nafar ko‘p, 2-“D” dan 2-“B” dagidan 3 marta kam, 2-“E” dan $x$ o‘quvchi — jami 90 nafar. $x$ ni toping.", "29",
            ["2-“B”: $25 + 2 = 27$.", "2-“D”: $27 : 3 = 9$.", "$25 + 27 + 9 + x = 90$, $61 + x = 90$, $x = 29$."], 24,
            "Qisqa sharti bo‘yicha masala tuzing."),
        num("$x$ ning qiymatini toping: $x - (142 + 323) = 200$.", "665",
            ["$142 + 323 = 465$.", "$x = 200 + 465 = 665$."], 24, "ning qiymatini toping."),
        num("$x$ ning qiymatini toping: $115 + x + 218 = 500$.", "167",
            ["$115 + 218 = 333$.", "$x = 500 - 333 = 167$."], 24, "ning qiymatini toping."),
        num("100 quti plitkadan 27 tasi ko‘k, moviylar ham shuncha, qolganlari sariq. Nechta quti sariq plitka?", "46",
            ["$27 + 27 + x = 100$.", "$54 + x = 100$, $x = 46$."], 24, "qolganlari sariq rangli plitkalar."),
    ])

# 127-mavzu ------------------------------------------------------------
lesson(
    "Tenglamalar: bor edi, ishlatildi, qoldi",
    figures=B.figs(25, 26),
    cards=[
        card("Bor edi — ishlatildi — qoldi",
             "«Bor edi − ishlatildi = qoldi». Noma‘lumni $x$ bilan belgilab tenglama tuzamiz:\n\n"
             "• ishlatilgani noma‘lum: $284 - x = 97$, $x = 284 - 97 = 187$;\n• bor bo‘lgani noma‘lum: $x - 54 = 96$, $x = 96 + 54 = 150$.",
             25, "Masalalarga doir tenglamalar yozing va ularni yeching.", figs=[one(25, 2)]),
        card("Gilamdo‘zlik",
             "O‘zbek gilamlari qo‘lda to‘qiladi. Gilamning uzunligini metr va detsimetrda o‘lchaymiz: 1 m = 10 dm.",
             25, "Gilamdo‘zlar uzunligi 6 m bo‘lgan gilamni", figs=[one(25, 1)]),
    ],
    examples=[
        ex("To‘qilgan qism",
           "Uzunligi 6 m bo‘lgan gilamning 26 dm qismini to‘qish qoldi. Necha detsimetri to‘qib bo‘lingan?",
           ["6 m = 60 dm.", "$60 - 26 = 34$ dm."],
           "34 dm", 25, "Gilamning qanday qismi to‘qib bo‘lingan?"),
    ],
    qs=[
        num("Rasmdagi sxema: bor edi 284 m ip, $x$ m ishlatildi, 97 m qoldi. $x$ ni toping.", "187",
            ["$284 - x = 97$.", "$x = 284 - 97 = 187$."], 25, "Masalalarga doir tenglamalar yozing va ularni yeching.", fig=one(25, 2)),
        num("Rasmdagi sxema: $x$ g‘altak bor edi, 54 tasi ishlatildi, 96 tasi qoldi. $x$ ni toping.", "150",
            ["$x - 54 = 96$.", "$x = 96 + 54 = 150$."], 25, "Masalalarga doir tenglamalar yozing va ularni yeching.", fig=one(25, 2)),
        ch("Qaysi gap to‘g‘ri?",
           ["Agar 45 ni 9 marta kamaytirsak, 5 hosil bo‘ladi", "42 soni yettidan olti marta kichik", "8 soni 40 dan beshta kam", "8 ni 8 ga ko‘paytirsak, 16 hosil bo‘ladi"],
           ["$45 : 9 = 5$ — «9 ta» emas, «9 marta» kamaytirish kerak.", "42 soni 7 dan 6 marta katta; 8 soni 40 dan 32 ta kam; $8 \\cdot 8 = 64$."], 25, "Xatolarni toping."),
        num("Tenglamani yeching: $x - (141 + 123) = 245$.", "509",
            ["$141 + 123 = 264$.", "$x = 245 + 264 = 509$."], 26, "Tenglamalarni yeching."),
        num("Tenglamani yeching: $(214 + 345) - x = 152$.", "407",
            ["$214 + 345 = 559$.", "$x = 559 - 152 = 407$."], 26, "Tenglamalarni yeching."),
        ch("Fabrikaga ertalab $a$, kechqurun $b$ g‘altak ip keltirildi va uchta sexga baravar bo‘lindi. Har bir sex nechta g‘altak olgan?",
           ["$(a + b) : 3$", "$a + b : 3$", "$(a + b) \\cdot 3$", "$a : 3 + b$"],
           ["Avval jami: $a + b$.", "Keyin 3 ga bo‘lamiz: $(a + b) : 3$."], 26, "Har bir sex nechta g‘altak ip olgan?"),
        ch("Qaysi shaklni yasash mumkin?",
           ["Tomoni 4 cm bo‘lgan kvadrat", "Tomonlari 5 cm, 4 cm va 1 cm bo‘lgan uchburchak", "Bo‘yi 8 cm, eni bo‘yidan 1 dm qisqa to‘g‘ri to‘rtburchak", "Hech birini"],
           ["$4 + 1 = 5$ — bunday «uchburchak» tekis chiziqqa aylanib qoladi.", "1 dm = 10 cm, 8 cm dan 10 cm qisqa eni bo‘lmaydi.", "Kvadratni yasash mumkin."], 26,
           "Uchbu shakllardan qaysi birini yasash mumkin?"),
        num("Rasmdagi jadval: bitta gilam 5 metr, umumiy uzunlik 20 metr. Nechta gilam bor?", "4",
            ["$20 : 5 = 4$."], 26, "Jadval bo‘yicha masala tuzing.", fig=one(26, 1)),
        num("Tenglamani yeching: $840 - x = 256$.", "584",
            ["$x = 840 - 256 = 584$."], 26, "Tenglama tuzib, masalani yeching."),
        num("8 nafar qizning har biri 5 metrli gilam to‘qidi. Gilamlarni bir-biriga ulasa, necha metrli gilam hosil bo‘ladi?", "40",
            ["$x = 5 \\cdot 8 = 40$ m."], 26, "qanday uzunlikdagi gilam hosil bo‘ladi."),
    ])

# 128-mavzu ------------------------------------------------------------
lesson(
    "Tenglamalar: ko‘paytuvchi va bo‘linuvchini topish",
    figures=B.figs(27, 28),
    cards=[
        card("Teskari masalalar",
             "Bir masaladan ikki teskari masala tuziladi: $10 \\cdot 2 = 20$ (ikki kunda nechta avtomobil), $20 : 10 = 2$ (necha kunda), $20 : 2 = 10$ (bir kunda nechta).",
             27, "Bunday masalalar qanday ataladi?", figs=[one(27, 1)]),
        card("Guruhlash yordam beradi",
             "$x \\cdot 5 \\cdot 2 = 40$ tenglamada avval $5 \\cdot 2 = 10$ ni hisoblaymiz (guruhlash qonuni): $x \\cdot 10 = 40$, $x = 4$.",
             27, "Oxirgi tenglama nimasi bilan farq qiladi?"),
    ],
    examples=[
        ex("Ikki amalli tenglama",
           "Tenglamani yeching: $172 - 65 - t = 13$.",
           ["$172 - 65 = 107$.", "$107 - t = 13$, $t = 107 - 13 = 94$."],
           "$t = 94$", 27, "Tenglamalarni yeching."),
    ],
    qs=[
        num("Zavodda ikki kunda 20 ta avtomobil yig‘iladi. Bir kunda nechta avtomobil yig‘iladi?", "10",
            ["$20 : 2 = 10$."], 27, "Bir kunda nechta avtomobil yig‘iladi?"),
        num("Tenglamani yeching: $x \\cdot 5 \\cdot 2 = 40$.", "4",
            ["$5 \\cdot 2 = 10$.", "$x \\cdot 10 = 40$, $x = 4$."], 27, "Oxirgi tenglama nimasi bilan farq qiladi?"),
        num("Tenglamani yeching: $m + 24 : 6 = 19$.", "15",
            ["$24 : 6 = 4$.", "$m + 4 = 19$, $m = 15$."], 27, "Tenglamalarni yeching."),
        num("Tenglamani yeching: $45 : 9 + n = 51$.", "46",
            ["$45 : 9 = 5$.", "$5 + n = 51$, $n = 46$."], 27, "Tenglamalarni yeching."),
        num("Bir qadoqda 8 ta vitamin bor. Beshta qadoqda nechta vitamin bo‘ladi?", "40",
            ["$8 \\cdot 5 = 40$."], 27, "Beshta qadoqda shunday vitaminlardan"),
        num("Rasmdagi jadval: har bir avtomobilda 4 ta eshik, barcha eshiklar 20 ta. Nechta avtomobil bor?", "5",
            ["$4 \\cdot x = 20$.", "$x = 20 : 4 = 5$."], 28, "Jadval bo‘yicha tenglama tuzing.", fig=one(28, 1)),
        num("Rasmdagi to‘g‘ri to‘rtburchakning bo‘yi 6 cm, yuzi 18 cm² ($6 \\cdot x = 18$). Uning perimetri necha santimetr?", "18",
            ["Eni: $x = 18 : 6 = 3$ cm.", "Perimetr: $(6 + 3) \\cdot 2 = 18$ cm."], 28, "Uning perimetrini hisoblang.", fig=one(28, 2)),
        num("Tenglamani yeching: $(44 + 19) : y = 9$.", "7",
            ["$44 + 19 = 63$.", "$63 : y = 9$, $y = 63 : 9 = 7$."], 28, "Hisoblang. d ■ 6 = 54"),
        num("16 nafar sayyoh 4 ta mashinada baravar yo‘l oldi. Har bir mashinada necha nafar yo‘lovchi bo‘lgan?", "4",
            ["$4 \\cdot x = 16$.", "$x = 16 : 4 = 4$."], 28, "16 nafar sayyoh avtomobillarda Chimyonga yo‘l oldi."),
        num("Hisoblang: $814 - (351 + 265)$.", "198",
            ["$351 + 265 = 616$.", "$814 - 616 = 198$."], 28, "814 - (351 + 265)"),
    ])

# 129-mavzu ------------------------------------------------------------
lesson(
    "Masalalar yechish: sodda va tarkibli masalalar",
    figures=B.figs(29, 30),
    cards=[
        card("Sodda va tarkibli masalalar",
             "Bitta amal bilan yechiladigan masala sodda masala, ikki yoki undan ortiq amal bilan yechiladigan masala tarkibli masala deyiladi.\n\n"
             "Masalan, «ayollar erkaklardan qancha ko‘p» savoliga javob berish uchun avval ayollar sonini topamiz, keyin taqqoslaymiz.",
             29, "Masalalar, sodda va tarkibli", figs=[one(29, 1)]),
        card("Ko‘paytma va bo‘linma jadvali",
             "Noma‘lum ko‘paytuvchi = ko‘paytma : ma‘lum ko‘paytuvchi. Noma‘lum bo‘linuvchi = bo‘linma · bo‘luvchi. Noma‘lum bo‘luvchi = bo‘linuvchi : bo‘linma.",
             29, "Qanday sonlar tushirib qoldirilgan?"),
    ],
    examples=[
        ex("Mehmonxona xizmatchilari",
           "Mehmonxonada 76 nafar xizmatchi, ulardan 29 nafari erkaklar, qolganlari ayollar. Ayollar erkaklardan qancha ko‘p?",
           ["Ayollar: $76 - 29 = 47$.", "Farq: $47 - 29 = 18$."],
           "18 nafar", 29, "Ayollar erkaklardan qancha ko‘p."),
    ],
    qs=[
        num("Rasmdagi jadvalda ko‘paytma 40, ikkinchi ko‘paytuvchi 5. Birinchi ko‘paytuvchi nechaga teng?", "8",
            ["$40 : 5 = 8$."], 29, "Qanday sonlar tushirib qoldirilgan?", fig=one(29, 2)),
        num("Rasmdagi jadvalda bo‘luvchi 6, bo‘linma 6. Bo‘linuvchi nechaga teng?", "36",
            ["$6 \\cdot 6 = 36$."], 29, "Qanday sonlar tushirib qoldirilgan?", fig=one(29, 2)),
        num("Rasmdagi jadvalda bo‘linuvchi 64, bo‘linma 8. Bo‘luvchi nechaga teng?", "8",
            ["$64 : 8 = 8$."], 29, "Qanday sonlar tushirib qoldirilgan?", fig=one(29, 2)),
        num("58 nafar volontyordan 9 kishi bino ichida ishladi, qolganlari 7 kishilik guruhlarga bo‘lindi. Bino yonida nechta guruh ishlagan?", "7",
            ["$58 - 9 = 49$.", "$49 : 7 = 7$ guruh."], 29, "Bino yonida nechta guruh ishlagan?"),
        num("Tenglamani yeching: $35 : x = 7$.", "5",
            ["$x = 35 : 7 = 5$."], 29, "Tenglamalarni yeching."),
        num("Rasmdagi hiyobonda yo‘lning har ikki tomoniga 10 tadan chiroq qo‘yilgan, chiroqlar orasiga bittadan o‘rindiq. Yo‘l bo‘ylab nechta o‘rindiq o‘rnatilgan?", "18",
            ["Bir tomonda 10 ta chiroq orasida $10 - 1 = 9$ ta oraliq.", "Ikki tomonda: $9 \\cdot 2 = 18$."], 30, "nechta o rindiq o‘rnatilgan?", fig=one(30, 1)),
        ch("Qonuniyatni aniqlang: 10, 10, 20, 30, 50, 80, ... Keyingi ikki son qaysi?",
           ["130, 210", "110, 140", "100, 120", "130, 180"],
           ["Har bir son oldingi ikkitasining yig‘indisi: $10 + 10 = 20$, $20 + 30 = 50$.", "$50 + 80 = 130$, $80 + 130 = 210$."], 30,
           "Qonuniyatlarni aniqlang va yana ikkitadan qiymatlar yozing."),
        num("Qonuniyatni aniqlang: 901, 802, 703, 604, ... Keyingi son qaysi?", "505",
            ["Har safar 99 kamayadi: $604 - 99 = 505$."], 30, "Qonuniyatlarni aniqlang va yana ikkitadan qiymatlar yozing."),
        num("To‘g‘ri chiziqda $AB = 8$ cm kesma belgilandi, B nuqtadan $BC = 5$ cm kesma ajratildi. Hammasi bo‘lib nechta kesma hosil bo‘ldi?", "3",
            ["Kesmalar: AB, BC va AC.", "Jami 3 ta."], 30, "Hammasi bo‘lib nechta kesma hosil bo‘ldi?"),
        num("Monitorlar 9 ta stansiyaning har biriga uchtadan tarqatildi. Monitorlar nechta bo‘lgan?", "27",
            ["$3 \\cdot 9 = 27$."], 30, "Monitorlar nechta bo‘lgan?"),
    ])

# Yakuniy dars ---------------------------------------------------------
lesson(
    "Yakuniy dars: mening o‘lkam",
    figures=B.figs(31, 32),
    cards=[
        card("Mening o‘lkam",
             "O‘zbekistonda ko‘plab diqqatga sazovor tarixiy va madaniy obyektlar mavjud. Grafikda bobdagi mavzular raqamlari va topshiriqlar raqamlari ko‘rsatilgan.",
             31, "Keling, ularning ayrimlari haqida bilib olamiz.", figs=[one(31, 1)]),
        card("Bob bo‘yicha takrorlash",
             "Bu bobda ko‘paytirish xossalari, 0 va 1 bilan amallar, amallar tartibi, qavslar va tenglamalarni o‘rgandik. Noma‘lum ko‘paytuvchi = ko‘paytma : ma‘lum ko‘paytuvchi; noma‘lum bo‘linuvchi = bo‘linma · bo‘luvchi.",
             32, "Tenglamalarni yechib, dasturxon tuzang."),
    ],
    examples=[
        ex("Bir xil noma‘lumlar",
           "Paxtalar ortida bir xil son yashiringan: $x \\cdot (5 - 2) + x : 2 + x = 27$. $x$ ni toping.",
           ["Sinab ko‘ramiz: $x = 6$ da $6 \\cdot 3 + 6 : 2 + 6 = 18 + 3 + 6 = 27$.", "Demak $x = 6$."],
           "6", 32, "Paxtalar ortida qanday son yashiringan?"),
    ],
    qs=[
        num("Rasmdagi tenglama: somsa $\\cdot 3 = 18$. Somsa ortida qanday son?", "6",
            ["$18 : 3 = 6$."], 32, "Tenglamalarni yechib, dasturxon tuzang.", fig=one(32, 1)),
        num("Rasmdagi tenglama: kosa $: 4 = 2$. Kosa ortida qanday son?", "8",
            ["Bo‘linuvchi = bo‘linma · bo‘luvchi: $2 \\cdot 4 = 8$."], 32, "Tenglamalarni yechib, dasturxon tuzang.", fig=one(32, 1)),
        num("Rasmdagi tenglama: $7 \\cdot$ non $= 14$. Non ortida qanday son?", "2",
            ["$14 : 7 = 2$."], 32, "Tenglamalarni yechib, dasturxon tuzang.", fig=one(32, 1)),
        num("Rasmdagi tenglama: $9 :$ choynak $= 9$. Choynak ortida qanday son?", "1",
            ["$9 : 9 = 1$."], 32, "Tenglamalarni yechib, dasturxon tuzang.", fig=one(32, 1)),
        num("Rasmdagi bir qutida 6 ta piyola va 1 ta choynak bor. 4 ta qutida jami nechta buyum bo‘ladi?", "28",
            ["Bir qutida: $6 + 1 = 7$ ta buyum.", "4 ta qutida: $7 \\cdot 4 = 28$."], 32, "Masalalar tuzing va ularni yeching.", fig=one(32, 2)),
        num("Rasmdagi bir qutida 1 ta ko‘za va 4 ta stakan bor. 5 ta qutida nechta stakan bo‘ladi?", "20",
            ["$4 \\cdot 5 = 20$."], 32, "Masalalar tuzing va ularni yeching.", fig=one(32, 3)),
        num("Rasmdagi tenglamada har bir paxta ortida bir xil son: paxta $\\cdot (5 - 2) +$ paxta $: 2 +$ paxta $= 27$. Bu son qaysi?", "6",
            ["$x \\cdot 3 + x : 2 + x = 27$.", "$x = 6$: $18 + 3 + 6 = 27$."], 32, "Paxtalar ortida qanday son yashiringan?", fig=one(32, 4)),
    ])

finish()
