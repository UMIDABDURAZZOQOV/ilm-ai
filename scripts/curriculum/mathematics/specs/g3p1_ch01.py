"""Matematika 3-sinf, 1-qism: takrorlash — kitobdagi 1-9-mavzular (1 dan 100 gacha va 1000 gacha sonlar, amallar), 1-darsdan boshlab. PDF 5-31."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 1)
one = B.one

start("math-uz-g3-p1", 3, "Takrorlash",
      "grade3/g3p1-ch01-takrorlash.json", first=1)


# 1-mavzu ------------------------------------------------------------
lesson(
    "1 dan 100 gacha sonlar (takrorlash)",
    figures=B.figs(5, 6, 7),
    cards=[
        card("Xonalar bo‘yicha qo‘shish",
             "Ikki xonali sonlarni ustun ko‘rinishida qo‘shganda birliklar birliklar ostiga, o‘nliklar o‘nliklar ostiga yoziladi.\n\n"
             "Agar birliklar yig‘indisi 10 dan katta bo‘lsa, yig‘indining birliklari yoziladi, 1 o‘nlik esa keyingi xonaga qo‘shiladi. "
             "Masalan, $28 + 35$: $8 + 5 = 13$ — 3 ni yozamiz, 1 o‘nlikni eslab qolamiz; $2 + 3 + 1 = 6$. Javob: 63.",
             5, "Sonlarni xonalari bo‘yicha qo‘shish kerak.", figs=[one(5, 1)]),
        card("Qulay usulda hisoblash",
             "Bir nechta sonni qo‘shganda yig‘indisi yaxlit son bo‘ladigan sonlarni avval qo‘shish qulay.\n\n"
             "Masalan, $23 + 49 + 17 = (23 + 17) + 49 = 40 + 49 = 89$; $100 - 14 - 16 = 100 - (14 + 16) = 100 - 30 = 70$.",
             6, "Qulay usulda yeching."),
        card("Nomdosh shaharlar",
             "Toshkent va Peterburg nomlari “tosh shahar” degan ma’noni anglatadi. Toshkent 22 asrdan, Peterburg esa 3 asrdan beri mavjud.",
             6, "Toshkent 22 asrdan, Peterburg esa 3 asrdan beri mavjud.", figs=[one(6, 1), one(6, 2)]),
    ],
    examples=[
        ex("Ustun ko‘rinishida qo‘shish",
           "Hisoblang: $54 + 39$.",
           ["Birliklar: $4 + 9 = 13$ — 3 ni yozamiz, 1 o‘nlik keyingi xonaga o‘tadi.", "O‘nliklar: $5 + 3 + 1 = 9$."],
           "93", 5, "Ustun ko‘rinishida yeching."),
    ],
    qs=[
        num("Ustun ko‘rinishida hisoblang: $71 - 26$.", "45",
            ["Birliklar: 1 dan 6 ni ayirib bo‘lmaydi, 1 o‘nlikni olamiz: $11 - 6 = 5$.", "O‘nliklar: $6 - 2 = 4$."],
            5, "Ustun ko‘rinishida yeching."),
        num("Ustun ko‘rinishida hisoblang: $49 + 4$.", "53",
            ["Birliklar: $9 + 4 = 13$ — 3 ni yozamiz, 1 o‘nlik o‘tadi.", "O‘nliklar: $4 + 1 = 5$."],
            5, "Ustun ko‘rinishida yeching."),
        ch("Tenglamalarni yeching: $x + 46 = 100 - 18$, $y - 25 = 50 - 12$, $81 - z = 100 - 55$. Rasmdagi jadvaldan ildizlarga mos harflarni tartib bilan o‘qing. Toshkent qadimda qanday atalgan?",
           ["ShOSh", "ChOSh", "ShOCh", "TOSh"],
           ["$x = 82 - 46 = 36$ — Sh.", "$y = 38 + 25 = 63$ — O.", "$z = 81 - 45 = 36$ — Sh."],
           5, "Toshkent shahri qadimda qanday atalgan?", fig=one(5, 2)),
        num("3 va 4 raqamlaridan tuzilgan (raqamlari har xil) ikki xonali sonlar yig‘indisini toping.", "77",
            ["Bunday sonlar: 34 va 43.", "$34 + 43 = 77$."],
            5, "3 va 4 raqamlaridan tashkil topgan ikki xonali sonlar"),
        ch("Toshkent 22 asrdan, Peterburg 3 asrdan beri mavjud. Qaysi shahar qadimiyroq va necha asr oldin tashkil topgan?",
           ["Toshkent, 19 asr oldin", "Peterburg, 19 asr oldin", "Toshkent, 25 asr oldin", "Toshkent, 3 asr oldin"],
           ["22 asr 3 asrdan ko‘p — Toshkent qadimiyroq.", "$22 - 3 = 19$ asr."],
           6, "Qaysi shahar qadimiyroq va qancha oldin tashkil topgan?"),
        ch("Qulay usulda hisoblang: T $23 + 49 + 17$, O‘ $100 - 14 - 16$, A $19 + 34 - 14$, E $58 + 66 + 34$, Q $82 - 15 - 25$, Y $48 + 17 - 38$. Ikki xonali javoblarni kamayish tartibida qo‘yib, harflarini o‘qing. Daryo bo‘yidagi chakalakzor qanday ataladi?",
           ["TO‘QAY", "TO‘YAQ", "QAYTO‘", "TOQAYE"],
           ["T: 89, O‘: 70, A: 39, E: 158 (uch xonali), Q: 42, Y: 27.", "Kamayish tartibida: 89, 70, 42, 39, 27 — T, O‘, Q, A, Y."],
           6, "xonali javoblarni kamayish tartibida"),
        ch("Rasmdagi diagramma bo‘yicha O‘zbekistonning qaysi geografik zonasi maydoni bo‘yicha eng katta?",
           ["Cho‘l va dashtlar", "Tog‘lar", "To‘qayzorlar", "Suv havzalari"],
           ["Diagrammada eng katta bo‘lak — Cho‘l va dashtlar."],
           6, "Qaysi zona maydoni boyicha eng katta?", fig=one(6, 3)),
        num("Rasmdagi xaritada viloyatlar maydonlari berilgan: 166, 111, 15, 5, 8, 4, 7, 21, 16, 21, 28, 39 va 6 ming km². O‘zbekistonning umumiy maydoni necha ming km²?", "447",
            ["$166 + 111 = 277$; $277 + 15 + 5 + 8 = 305$.", "$305 + 4 + 7 + 21 + 16 + 21 = 374$.", "$374 + 28 + 39 + 6 = 447$."],
            7, "Respublikasining umumiy maydoni qancha?", fig=one(7, 1)),
        ch("Hisoblang: O $(27 + 83) - 13$, V $45 + 19 - 9$, A $22 + 39 + 18$, U $80 - 15 - 15$, M $36 - (16 + 9)$, N $13 + 46 + 14$, R $25 + 58 - 15$, H $100 - 27 - 13$. Rasmdagi jadval sonlariga mos harflarni o‘qing. O‘zbekiston hududi qadimda qanday atalgan?",
           ["MOVAROUNNAHR", "MAVORUNNAHR", "MOVARONNAHR", "XORAZM"],
           ["O 97, V 55, A 79, U 50, M 11, N 73, R 68, H 60.", "11 97 55 79 68 97 50 73 73 79 60 68 — M O V A R O U N N A H R."],
           7, "hududi qadimda qanday atalganini aniqlang.", fig=one(7, 2)),
        num("Tenglamani yeching: $y - 43 = 8 \\cdot 7$.", "99",
            ["$8 \\cdot 7 = 56$.", "$y = 56 + 43 = 99$."], 7, "Tenglamalami yeching."),
    ])

# 2-mavzu ------------------------------------------------------------
lesson(
    "Uch xonali sonlar (takrorlash)",
    figures=B.figs(8, 9),
    cards=[
        card("O‘rin almashtirish va guruhlash",
             "Qo‘shiluvchilarning o‘rni yoki guruhlanishi o‘zgarsa, yig‘indi o‘zgarmaydi. Shundan qulay hisoblashda foydalanamiz.\n\n"
             "$305 + (195 + 18) = (305 + 195) + 18 = 500 + 18 = 518$.",
             8, "Qo‘shishning o‘rin almashtirish va guruhlash xossalarini eslang.", figs=[one(8, 1)]),
        card("Yig‘indidan sonni ayirish",
             "Yig‘indidan sonni ayirish uchun shu sonni qo‘shiluvchilardan biridan ayirib, ikkinchi qo‘shiluvchini qo‘shish mumkin.\n\n"
             "$(280 + 153) - 260 = (280 - 260) + 153 = 20 + 153 = 173$.",
             8, "Yig‘indidan sonni ayirish xossasini eslang."),
        card("Sondan yig‘indini ayirish",
             "Sondan yig‘indini ayirish uchun qo‘shiluvchilarni ketma-ket ayirish mumkin.\n\n"
             "$778 - (250 + 178) = 778 - 250 - 178 = 528 - 178 = 350$.",
             8, "Sondan yig‘indini ayirish xossasini eslang."),
    ],
    examples=[
        ex("Kurant minoralari",
           "Toshkent kurantining ikkinchi minorasi birinchisidan 62 yil keyin qurildi. Eski minora qurilganiga 75 yil bo‘ldi. Yangi minora qurilganiga necha yil bo‘ldi?",
           ["Yangi minora 62 yil keyin qurilgan — demak u 62 yil kamroq turibdi.", "$75 - 62 = 13$."],
           "13 yil", 9, "Eski minora qurilganiga 75 yil bo‘ldi."),
    ],
    qs=[
        ch("Hisoblang: B $152 + 227$, I $208 + 192$, N $277 + 277$, E $357 - 123$, K $908 - 152$, T $600 - 327$. Rasmdagi jadval sonlariga mos harflarni o‘qing. Toshkentning yana bir qadimgi nomi qanday?",
           ["BINKENT", "BINKET", "BENKINT", "TINKEN"],
           ["B 379, I 400, N 554, E 234, K 756, T 273.", "379 400 554 756 234 554 273 — B I N K E N T."],
           8, "Toshkentning yana bir qadimgi nomini bilib oling.", fig=one(8, 2)),
        num("Qulay usulda hisoblang: $468 + (123 + 132)$.", "723",
            ["$468 + 132 = 600$.", "$600 + 123 = 723$."], 8, "Qo‘shishning o‘rin almashtirish va guruhlash xossalarini eslang."),
        num("Yig‘indidan sonni ayirish xossasidan foydalanib hisoblang: $(327 + 184) - 127$.", "384",
            ["$327 - 127 = 200$.", "$200 + 184 = 384$."], 8, "Yig‘indidan sonni ayirish xossasini eslang."),
        num("Sondan yig‘indini ayirish xossasidan foydalanib hisoblang: $760 - (160 + 375)$.", "225",
            ["$760 - 160 = 600$.", "$600 - 375 = 225$."], 8, "Sondan yig‘indini ayirish xossasini eslang."),
        ch("Hisoblamay taqqoslang: $438 + 167$ va $348 + 125$ ifodalarini.",
           ["$438 + 167 > 348 + 125$", "$438 + 167 < 348 + 125$", "$438 + 167 = 348 + 125$"],
           ["$438 > 348$ va $167 > 125$.", "Ikkala qo‘shiluvchi ham katta — yig‘indi ham katta."],
           8, "Amallarni hisoblamay taqqoslang."),
        num("Toshkent teleminorasining balandligi 375 m, Milliy bank binosiniki 108 m. Teleminora bank binosidan necha metr baland?", "267",
            ["$375 - 108 = 267$ m."], 9, "Teleminora bank binosidan qancha baland?"),
        num("Rasmdagi favvora hovuzi to‘g‘ri to‘rtburchak shaklida: bo‘yi 114 m, eni 50 m. Perimetri bo‘ylab tortiladigan tasmaning uzunligi necha metr?", "328",
            ["$114 + 50 = 164$ m.", "$164 \\cdot 2 = 328$ m."], 9, "tasmaning uzunligi qancha bo‘ladi?", fig=one(9, 1)),
        num("Rasmdagi beshta favvoradan nechtasi ko‘pburchak shaklida?", "4",
            ["Birinchisi doira shaklida — u ko‘pburchak emas.", "Qolganlari: uchburchak, to‘rtburchak, to‘rtburchak, oltiburchak — 4 ta."],
            9, "Ushbu favvoralardan qaysilari ko‘pburchak shaklida?", fig=one(9, 2)),
        num("Barselona metrosida Toshkentdagidan (43 ta) 144 ta, Shanxayda esa 370 ta ko‘p bekat bor. Barselonada Shanxaydagidan nechta kam bekat bor?", "226",
            ["Barselona: $43 + 144 = 187$.", "Shanxay: $43 + 370 = 413$.", "$413 - 187 = 226$."],
            10, "Barselona metrosida stansiyalar soni Shanxaydagidan nechta kam?"),
        ch("Hisoblang: L $236 + 175$, M $286 - (156 + 28)$, P $721 - 368$, O $(222 + 178) - 18$, E $400 - 125$, A $600 - 163 - 137$, S $365 + (35 + 296)$, G $(472 + 189) - 372$, I $102 + (227 + 198)$. Javoblarni ortib borish tartibida qo‘yib, aholisi ko‘p katta shaharlar qanday atalishini bilib oling.",
           ["MEGAPOLIS", "METROPOLIS", "MEGALOPIS", "POLIGAMES"],
           ["M 102, E 275, G 289, A 300, P 353, O 382, L 411, I 527, S 696.", "Ortib borish tartibida: M E G A P O L I S."],
           10, "aholisi ko‘p bo‘lgan katta shaharlar qanday atalishini"),
    ])

# 3-mavzu ------------------------------------------------------------
lesson(
    "Uzunlik birliklari (takrorlash)",
    figures=B.figs(11, 12, 13),
    cards=[
        card("Uzunlik birliklari",
             "$1 \\text{ cm} = 10 \\text{ mm}$, $1 \\text{ dm} = 10 \\text{ cm}$, $1 \\text{ m} = 10 \\text{ dm}$, $1 \\text{ km} = 1000 \\text{ m}$.\n\n"
             "Shuning uchun $1 \\text{ m} = 100 \\text{ cm} = 1000 \\text{ mm}$, $1 \\text{ dm} = 100 \\text{ mm}$.",
             11, "Bu uzunlik birliklari orasida qanday bog‘liqlik borligini eslang.", figs=[one(11, 2)]),
        card("Murakkab ismli sonlar",
             "Bir nechta birlikda berilgan uzunlikni bitta birlikka o‘tkazamiz: $7 \\text{ m } 2 \\text{ dm } 3 \\text{ cm} = 700 + 20 + 3 = 723 \\text{ cm}$.\n\n"
             "Qo‘shish, ayirish va taqqoslashdan oldin ikkala uzunlikni bir xil birlikka keltirish qulay.",
             11, "Nuqtalar o‘mini to‘ldiring.", figs=[one(11, 1)]),
    ],
    examples=[
        ex("Hisoblash va taqqoslash",
           "Taqqoslang: $3 \\text{ m } 6 \\text{ dm } 5 \\text{ cm} + 5 \\text{ m } 7 \\text{ dm } 8 \\text{ cm}$ va $8 \\text{ m } 9 \\text{ dm } 4 \\text{ cm}$.",
           ["$365 + 578 = 943$ cm.", "$8 \\text{ m } 9 \\text{ dm } 4 \\text{ cm} = 894$ cm.", "$943 > 894$."],
           "Yig‘indi katta: $943 \\text{ cm} > 894 \\text{ cm}$", 13, "Hisoblang va taqqoslang."),
    ],
    qs=[
        num("6 santimetr necha millimetrga teng?", "60",
            ["$1 \\text{ cm} = 10 \\text{ mm}$.", "$6 \\cdot 10 = 60$ mm."], 11, "6 santimetr necha millimetrga teng?"),
        num("5 kilometr necha metrga teng?", "5000",
            ["$1 \\text{ km} = 1000 \\text{ m}$.", "$5 \\cdot 1000 = 5000$ m."], 11, "5 kilometr necha metrga teng?"),
        num("$3 \\text{ dm } 4 \\text{ cm } 8 \\text{ mm}$ necha millimetr?", "348",
            ["$3 \\text{ dm} = 300 \\text{ mm}$, $4 \\text{ cm} = 40 \\text{ mm}$.", "$300 + 40 + 8 = 348$ mm."], 11, "Nuqtalar o‘mini to‘ldiring."),
        num("$800 \\text{ cm}$ necha metr?", "8",
            ["$1 \\text{ m} = 100 \\text{ cm}$.", "$800 : 100 = 8$ m."], 11, "Nuqtalar o‘mini to‘ldiring."),
        ch("Taqqoslang: $8 \\text{ m} - 3 \\text{ m } 4 \\text{ dm } 5 \\text{ cm}$ va $5 \\text{ m } 2 \\text{ cm} - 4 \\text{ dm}$.",
           ["Birinchisi kichik", "Birinchisi katta", "Ular teng"],
           ["$800 - 345 = 455$ cm.", "$502 - 40 = 462$ cm.", "$455 < 462$."], 12, "Hisoblang. Taqqoslang."),
        num("Sayyohlik yo‘nalishining birinchi qismi 247 km, ikkinchi qismi birinchisidan 67 km uzunroq. Butun yo‘nalish necha kilometr?", "561",
            ["Ikkinchi qism: $247 + 67 = 314$ km.", "Butun yo‘nalish: $247 + 314 = 561$ km."], 12, "Butun yo‘nalish uzunligini toping."),
        num("Rasmdagi jadval bo‘yicha Orol dengizining suv sathi 1960-yildan 2010-yilgacha necha metrga kamaydi?", "25",
            ["1960-yilda 53 m, 2010-yilda 28 m.", "$53 - 28 = 25$ m."], 12, "suv sathi qanchaga kamaydi?", fig=one(12, 1)),
        num("Rasmdagi jadval bo‘yicha: agar o‘n yil davomida suv sathi yana 2 metrga pasaygan bo‘lsa, 2020-yilda u necha metr bo‘lgan?", "26",
            ["2010-yilda 28 m.", "$28 - 2 = 26$ m."], 12, "suv sathi necha metr bo‘ldi?", fig=one(12, 1)),
        num("Rasmdagi xaritada sahro, tog‘lar va dengizdagi sonlar berilgan. Yashirilgan son sahroda ham, tog‘larda ham bor, dengizda yo‘q, beshdan katta va toq. Bu qaysi son?", "7",
            ["Sahroda ham, tog‘larda ham bor: 4, 5, 7.", "Dengizda (1, 3, 5, 6) yo‘q: 4, 7.", "Beshdan katta va toq: 7."],
            13, "yashirilgan sonni toping.", fig=one(13, 1)),
        ch("Hisoblang: O $912 - 486$, E $825 - 778$, I $357 - 282$, U $56 + 159$, Z $129 + 153$, K $168 + 165$, N $600 - 158$, T $756 - 627$. Faqat uch xonali javoblarni ortib borish tartibida qo‘yib chiqing. O‘zbekistonda kattaligi bo‘yicha to‘rtinchi ko‘l qanday ataladi?",
           ["TUZKON", "TUZKEN", "TOZKUN", "KUZTON"],
           ["O 426, E 47, I 75, U 215, Z 282, K 333, N 442, T 129.", "Uch xonalilar ortib borish tartibida: 129, 215, 282, 333, 426, 442 — T U Z K O N."],
           13, "to‘rtinchi o‘rinda turuvchi ko‘l qanday ataladi?"),
    ])

# 4-mavzu ------------------------------------------------------------
lesson(
    "Ko‘paytirish jadvali (takrorlash)",
    figures=B.figs(14, 15, 16),
    cards=[
        card("Ko‘paytirish — teng qo‘shiluvchilar yig‘indisi",
             "Bir xil sonlarni qo‘shishni ko‘paytirish bilan almashtirish mumkin: $6 + 6 + 6 + 6 + 6 + 6 + 6 = 6 \\cdot 7 = 42$.\n\n"
             "Birinchi ko‘paytuvchi — qo‘shiluvchi, ikkinchisi — qo‘shiluvchilar soni.",
             14, "Qo‘shishni ko‘paytirish bilan almashtiring.", figs=[one(14, 1)]),
        card("Amallar tartibi",
             "Avval qavs ichidagi amallar bajariladi, keyin ko‘paytirish va bo‘lish, so‘ng qo‘shish va ayirish (chapdan o‘ngga).\n\n"
             "$(650 - 330) : 80 \\cdot 7 = 320 : 80 \\cdot 7 = 4 \\cdot 7 = 28$.",
             15, "Amallarning bajarilish tartibini ko‘rsating."),
        card("Noma’lum ko‘paytuvchi va bo‘luvchi",
             "Noma’lum ko‘paytuvchini topish uchun ko‘paytmani ma’lum ko‘paytuvchiga bo‘lamiz: $? \\cdot 5 = 200$, $? = 200 : 5 = 40$.\n\n"
             "Noma’lum bo‘luvchini topish uchun bo‘linuvchini bo‘linmaga bo‘lamiz: $560 : ? = 80$, $? = 560 : 80 = 7$.",
             15, "Tushirib qoldirilgan sonlarni qanday topish kerak?"),
    ],
    examples=[
        ex("Sonlar zanjiri",
           "Har bir keyingi son avvalgi ikki sonning yig‘indisiga teng: 7, 13, 20, ?, ?.",
           ["$13 + 20 = 33$.", "$20 + 33 = 53$."],
           "7, 13, 20, 33, 53", 16, "Har bir keyingi son avvalgi ikki sonning yig‘indisiga teng."),
    ],
    qs=[
        ch("Qo‘shishni ko‘paytirish bilan almashtirib hisoblang: O $2 + 2 + 2 + 2 + 2$, I $4 + 4 + 4$, U $3 + 3 + 3 + 3 + 3 + 3 + 3$, Q $6 + 6 + 6 + 6 + 6 + 6 + 6$, L $5 + 5 + 5 + 5$, N $9 + 9 + 9 + 9 + 9$. Rasmdagi jadval sonlariga mos harflarni o‘qing. Qanday jonivor nomi yashiringan?",
           ["QULON", "QUNOL", "LOQUN", "QOLUN"],
           ["O $2 \\cdot 5 = 10$, I $4 \\cdot 3 = 12$, U $3 \\cdot 7 = 21$, Q $6 \\cdot 7 = 42$, L $5 \\cdot 4 = 20$, N $9 \\cdot 5 = 45$.",
            "42 21 20 10 45 — Q U L O N."],
           14, "jonivor nomi yashiringanini toping", fig=one(14, 2)),
        num("Rasmdagi ko‘paytirish jadvalida ayiq 9-satr va 9-ustun kesishgan katakda turibdi. Uning ostida qanday son yashiringan?", "81",
            ["Katakdagi son — satr va ustun sonlarining ko‘paytmasi.", "$9 \\cdot 9 = 81$."],
            14, "jonivorlar rasmi ostida qanday sonlar yashiringanini aniqlang", fig=one(14, 3)),
        num("Hisoblang: $90 \\cdot 8 + 210 : 70 - 7 \\cdot 50$.", "373",
            ["$90 \\cdot 8 = 720$, $210 : 70 = 3$, $7 \\cdot 50 = 350$.", "$720 + 3 - 350 = 373$."],
            15, "Amallarning bajarilish tartibini ko‘rsating."),
        num("Hisoblang: $900 - ((560 - 60 \\cdot 9) + 90)$.", "790",
            ["$60 \\cdot 9 = 540$; $560 - 540 = 20$.", "$20 + 90 = 110$.", "$900 - 110 = 790$."],
            15, "Amallarning bajarilish tartibini ko‘rsating."),
        num("Rasmdagi chap chizma bo‘yicha ifodaning qiymatini toping: $(4 + 5) \\cdot (8 - 1) - 32 : 4$.", "55",
            ["$(4 + 5) \\cdot (8 - 1) = 9 \\cdot 7 = 63$.", "$32 : 4 = 8$.", "$63 - 8 = 55$."],
            15, "Chizmaga mos keladigan ifodani tanlang.", fig=one(15, 1)),
        num("Qafasda 12 ta oqqush, undan 2 marta kam baliqchi qush bor. Qafasda jami 35 ta qush bo‘lsa, nechtasi saqoqush?", "17",
            ["Baliqchi qushlar: $12 : 2 = 6$.", "Saqoqushlar: $35 - 12 - 6 = 17$."],
            15, "nechtasi saqoqush?"),
        num("Ko‘paytuvchilardan biri 4, ko‘paytma 160. Ikkinchi ko‘paytuvchini toping.", "40",
            ["Noma’lum ko‘paytuvchi = ko‘paytma : ma’lum ko‘paytuvchi.", "$160 : 4 = 40$."],
            15, "Tushirib qoldirilgan sonlarni qanday topish kerak?"),
        num("Tenglamani yeching: $x + 70 \\cdot 5 = 988 - 137$.", "501",
            ["$70 \\cdot 5 = 350$; $988 - 137 = 851$.", "$x = 851 - 350 = 501$."],
            15, "Tenglamalarni yeching."),
        num("Qora ilonning uzunligi 7 dm, kobraniki undan 3 m 5 dm ko‘proq. Kobra qora ilondan necha marta uzun?", "6",
            ["$3 \\text{ m } 5 \\text{ dm} = 35$ dm.", "Kobra: $7 + 35 = 42$ dm.", "$42 : 7 = 6$ marta."],
            16, "Kobra qora ilondan necha marta uzun?"),
        ch("Hisoblang: A $3 \\cdot 9 + 15$, Q $(13 + 7) : 10$, M $16 \\cdot 2 : 8$, I $45 + 15 : 5$, N $80 - 8 \\cdot 6$, Sh $9 : 3 + 5 \\cdot 7$, L $16 - 8 \\cdot 2$, R $60 - 7 \\cdot 7$, T $52 + 4 \\cdot 3$, O $(40 - 10) : 3$, U $64 : 8 \\cdot 9$, Ch $81 : 9 - 3$. Rasmdagi ikkinchi qator: 2 10 11 42 48 0 10 32. Qaysi zaharli ilon nomi chiqadi?",
           ["QORA ILON", "QORA CHIYON", "QALQONTUMSHUQ", "QORA MOLON"],
           ["Q 2, O 10, R 11, A 42, I 48, L 0, N 32.", "2 10 11 42 48 0 10 32 — Q O R A I L O N."],
           16, "zaharli ilonlar nomini bilib oling.", fig=one(16, 1)),
    ])
finish()
