"""Matematika 3-sinf, 3-qism: yuz va hajm birliklari — kitobdagi 75-81-mavzular va yakuniy dars. PDF 23-45."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 3)
one = B.one

start("math-uz-g3-p3", 2, "Yuz va hajm birliklari",
      "grade3/g3p3-ch02-yuz-hajm.json", first=7)


# 75-mavzu ------------------------------------------------------------
lesson(
    "Yuz birliklari",
    figures=B.figs(23, 24, 25),
    cards=[
        card("Yuz nima?",
             "Shaklning yuzi — uning ichiga joylashtirish mumkin bo‘lgan o‘lchov kvadratlari soni.\n\n"
             "Birlik sifatida tomoni 1 mm, 1 cm, 1 dm, 1 m bo‘lgan kvadratlar olinadi. Ularning yuzi 1 mm², 1 cm², 1 dm², 1 m² deb belgilanadi.",
             23, "Shaklning yuzi - bu uning ichki", figs=[one(23, 1), one(23, 2)]),
        card("Yuz birliklarining bog‘lanishi",
             "1 dm² kvadratga 10 qator, har birida 10 tadan 1 cm² li kvadrat joylashadi: 1 dm² $= 100$ cm².\n\n"
             "1 cm² $= 100$ mm², 1 m² $= 100$ dm² $= 10\\,000$ cm².",
             24, "1 kvadrat detsimetrda necha kvadrat", figs=[one(24, 1)]),
    ],
    examples=[
        ex("Pavilyon maydoni",
           "Maydonning bo‘yi 8 m, eni undan 4 m 6 dm qisqa. Uni tomoni 20 cm li kvadrat plitkalar bilan qoplashadi. Maydon yuzi qancha va nechta plitka kerak?",
           ["Eni: 80 dm $-$ 46 dm $= 34$ dm.", "Yuzi: $80 \\cdot 34 = 2720$ dm² $= 27$ m² 20 dm².", "Bitta plitka: 2 dm $\\cdot$ 2 dm $= 4$ dm²; $2720 : 4 = 680$ ta."],
           "27 m² 20 dm², 680 ta plitka", 24, "Avtobus bekati pavilyonining", fig=one(24, 2)),
        ex("Yo‘l qanday ataladi?",
           "Hisoblang va javoblarni jadvaldagi tartibda harflarga almashtiring: 60, 738, 1379, 215, 93, 160, 1000, 331, 160. A $400 : 50 \\cdot 20$, B $6000 : (72 + 28)$, K $93 - 12 \\cdot 7 + 322$, R $42 \\cdot 20 - 17 \\cdot 6$, S $(180 : 3 - 17) \\cdot 5$, T $8000 : (80 : 10)$, U $175 \\cdot 1 + 602 \\cdot 2$, CH $1000 - (222 \\cdot 4 + 19)$.",
           ["A 160, B 60, K 331, R 738.", "S 215, T 1000, U 1379, CH 93.", "60 B, 738 R, 1379 U, 215 S, 93 CH, 160 A, 1000 T, 331 K, 160 A."],
           "BRUSCHATKA — kub yoki parallelepiped shaklidagi toshlar yotqizilgan yo‘l", 25, "Hisoblang. To‘g‘ri burchakli parallelepiped"),
    ],
    qs=[
        num("Uchta maydon har xil kvadrat plitkalar bilan qoplangan. Eng kichik plitkalar 10 qator, har birida 10 tadan, tomoni 1 dm. Maydonning yuzi necha kvadrat detsimetr?", "100",
            ["Eng mayda plitkalar: $10 \\cdot 10 = 100$ ta — eng ko‘p plitka shu holatda kerak.", "Har biri 1 dm², demak yuz $100$ dm² $= 1$ m²."],
            23, "maydonning yuzi qanday?", fig=one(23, 3)),
        num("1 m² necha kvadrat santimetr bo‘ladi?", "10000",
            ["1 m² $= 100$ dm², 1 dm² $= 100$ cm².", "$100 \\cdot 100 = 10000$ cm²."],
            24, "Bo‘sh joylarni to‘ldirib"),
        ch("Taqqoslang: 21 cm² va 2100 mm².",
           ["$=$", "$>$", "$<$", "Taqqoslab bo‘lmaydi"],
           ["1 cm² $= 100$ mm².", "21 cm² $= 2100$ mm² — teng."],
           24, "Taqqoslang. 5 dm2 30 cm2"),
        ch("Taqqoslang: 75 dm² va 7 m² 5 dm².",
           ["$<$", "$>$", "$=$", "Taqqoslab bo‘lmaydi"],
           ["7 m² 5 dm² $= 705$ dm².", "$75 < 705$."],
           24, "Taqqoslang. 5 dm2 30 cm2"),
        num("Kvadrat detsimetrlarda hisoblang: 33 m² 75 dm² + 42 m² 18 dm² − 19 m² 67 dm².", "5626",
            ["$3375 + 4218 = 7593$ dm².", "$7593 - 1967 = 5626$ dm² $= 56$ m² 26 dm²."],
            24, "Qulaylik uchun eng kichik"),
        num("Kvadrat millimetrlarda hisoblang: 426 cm² : 10 + 4 · (5 cm² 32 mm² − 278 mm²).", "5276",
            ["426 cm² $= 42600$ mm², $42600 : 10 = 4260$.", "$532 - 278 = 254$, $4 \\cdot 254 = 1016$; $4260 + 1016 = 5276$ mm²."],
            24, "Qulaylik uchun eng kichik"),
        ch("O‘yin maydonchalari bir xil uchta bo‘lakdan (sariq, yashil, to‘q sariq) turlicha yig‘ilgan. Birinchi shaklning yuzi 4 cm². Qaysi shaklning yuzi eng katta?",
           ["Hammasining yuzi teng — 4 cm² dan", "Birinchisiniki", "Uyga o‘xshaganiniki", "Eng balandiniki"],
           ["Har bir shakl aynan o‘sha uchta bo‘lakdan tuzilgan.", "Bo‘laklar yuzlari yig‘indisi o‘zgarmaydi: har birining yuzi 4 cm²."],
           25, "Qaysi shaklning yuzi eng katta?", fig=one(25, 1)),
        num("Kvadrat santimetrlarda hisoblang: 42 dm² 26 cm² − 15 dm² 63 cm² + 14 dm² 19 cm².", "4082",
            ["$4226 - 1563 = 2663$ cm².", "$2663 + 1419 = 4082$ cm²."],
            25, "Eng kichik yuz o‘lchov birligiga"),
        num("Kvadrat santimetrlarda hisoblang: 300 · (4 dm² − 193 cm²).", "62100",
            ["4 dm² $= 400$ cm²; $400 - 193 = 207$ cm².", "$300 \\cdot 207 = 62100$ cm²."],
            25, "Eng kichik yuz o‘lchov birligiga"),
        ch("Birinchi yo‘lka 17 m 40 cm ga 1 m 48 cm, ikkinchisi 15 m 80 cm ga 1 m 12 cm. Qaysi yo‘lkaning yuzi katta va qancha katta?",
           ["Birinchisiniki, 80 560 cm² ga", "Ikkinchisiniki, 80 560 cm² ga", "Birinchisiniki, 8 056 cm² ga", "Ikkalasi teng"],
           ["Birinchi: $1740 \\cdot 148 = 257520$ cm²; ikkinchi: $1580 \\cdot 112 = 176960$ cm².", "$257520 - 176960 = 80560$ cm² $= 8$ m² 5 dm² 60 cm²."],
           25, "Qaysi yo‘lkaning yuzi katta"),
    ],
)

# 76-mavzu ------------------------------------------------------------
lesson(
    "Ar va gektar",
    figures=B.figs(26, 27, 28),
    cards=[
        card("Ar va gektar",
             "Katta maydonlar — dalalar, bog‘lar — arlar va gektarlarda o‘lchanadi.\n\n"
             "1 ar $= 100$ m² (1 a), 1 gektar $= 100$ a $= 10\\,000$ m² (1 ha).",
             26, "Katta maydonlar arlar va gektarlarda", figs=[one(26, 1), one(26, 2)]),
        card("Hosildorlik",
             "Hosildorlik — bir birlik maydondan olinadigan hosil.\n\n"
             "Kartoshka hosildorligi 270 q/ha bo‘lsa, har gektardan 270 sentner hosil olinadi.",
             28, "Hosildorlik - bu bir birlik maydondan", figs=[one(28, 1)]),
    ],
    examples=[
        ex("Dala yuzi",
           "Maydonning bo‘yi 2450 m, eni bo‘yidan 7 marta qisqa. Uning yuzini toping. Yuz qiymatida nechta to‘liq yuzlik bor?",
           ["Eni: $2450 : 7 = 350$ m.", "Yuzi: $2450 \\cdot 350 = 857500$ m² $= 85$ ha 75 a.", "To‘liq yuzliklar: $857500 : 100 = 8575$ ta."],
           "857 500 m², 8575 ta to‘liq yuzlik", 26, "eni esa bo‘yidan 7 marta qisqa"),
        ex("Kartoshka hosili",
           "Hosildorlik 270 q/ha. Bo‘yi 2 km, eni 500 m bo‘lgan maydondan necha tonna kartoshka olinadi?",
           ["Yuzi: $2000 \\cdot 500 = 1000000$ m² $= 100$ ha.", "Hosil: $270 \\cdot 100 = 27000$ q.", "1 t $= 10$ q: $27000 : 10 = 2700$ t."],
           "2700 t", 28, "Bo‘yi 2 km, eni 500 m"),
    ],
    qs=[
        num("3 ha 5 a necha kvadrat metr bo‘ladi?", "30500",
            ["3 ha $= 30000$ m², 5 a $= 500$ m².", "$30000 + 500 = 30500$ m²."],
            26, "kvadrat metrlarda: 7 gektar"),
        num("4500 m² necha ar bo‘ladi?", "45",
            ["1 a $= 100$ m².", "$4500 : 100 = 45$ a."],
            26, "arlarda: 5 gektar"),
        ch("Taqqoslang: 310 a va 3 ha.",
           ["$>$", "$<$", "$=$", "Taqqoslab bo‘lmaydi"],
           ["3 ha $= 300$ a.", "$310 > 300$."],
           26, "Taqqoslang. 230m2"),
        num("Loviya 7 ha 19 a ga ekildi. Makkajo‘xori loviyadan 3 ha 5 a ko‘p, bug‘doy makkajo‘xoridan 4 marta kam. Dehqon yerining umumiy yuzi necha ar?", "1999",
            ["Makkajo‘xori: $719 + 305 = 1024$ a; bug‘doy: $1024 : 4 = 256$ a.", "Jami: $719 + 1024 + 256 = 1999$ a $= 19$ ha 99 a."],
            27, "Fermerga tegishli yerning umumiy", fig=one(27, 1)),
        ch("Rasmdagi qaysi ko‘pburchaklarda to‘g‘ri burchak bor?",
           ["1- va 4-shakllarda", "Faqat 3-shaklda", "2- va 3-shakllarda", "Hammasida"],
           ["1-shaklda chap tomon pastki va yuqori tomonlarga tik.", "4-shakl — to‘g‘ri burchakli uchburchak; 2- va 3-shakllarning burchaklari to‘g‘ri emas."],
           27, "To‘g‘ri burchakli ko‘pburchaklarni", fig=one(27, 2)),
        num("12 ta millionlik 400 ta minglik 830 ta birlikdan iborat sonni yozing.", "12400830",
            ["$12 \\cdot 1000000 + 400 \\cdot 1000 + 830$.", "$= 12400830$."],
            27, "12ta millionlik 400ta minglik"),
        num("Javdardan 252 451 kg hosil olindi. Necha to‘liq sentner hosil yig‘ib olindi?", "2524",
            ["1 q $= 100$ kg.", "$252451 : 100 = 2524$ (qoldiq 51 kg) — 2524 to‘liq sentner."],
            27, "Necha to‘liq sentner hosil", fig=one(27, 3)),
        ch("Bir uyum pichanni ot bir oyda, echki ikki oyda, qo‘y uch oyda, quyon olti oyda yeydi. Hammasi birgalikda qancha vaqtda yeydi?",
           ["Yarim oyda", "Bir oyda", "Ikki oyda", "Chorak oyda"],
           ["Bir oyda: ot 1 uyum, echki yarim, qo‘y uchdan bir, quyon oltidan bir uyum yeydi.", "Jami $1 + \\frac{1}{2} + \\frac{1}{3} + \\frac{1}{6} = 2$ uyum bir oyda, demak 1 uyum — yarim oyda."],
           28, "Barcha hayvonlar bu pichanni birgalikda"),
        num("Arlarda hisoblang: 45 ha 12 a + 81 ha 38 a − 16 ha 87 a.", "10963",
            ["$4512 + 8138 = 12650$ a.", "$12650 - 1687 = 10963$ a $= 109$ ha 63 a."],
            28, "Eng kichik o‘lchov birligiga"),
        num("Maydon 87 ha. Birinchi kun 23 ha 16 a, ikkinchi kun undan 1 ha 45 a ko‘p shudgor qilindi. Uchinchi kunga necha ar qoldi?", "3923",
            ["Ikkinchi kun: $2316 + 145 = 2461$ a.", "Ikki kunda: $2316 + 2461 = 4777$ a; qoldi $8700 - 4777 = 3923$ a $= 39$ ha 23 a."],
            28, "Uchinchi kunga qancha gektar"),
    ],
)

# 77-mavzu ------------------------------------------------------------
lesson(
    "Yuz birliklarining bog‘lanishlari",
    figures=B.figs(29, 30, 31),
    cards=[
        card("Barcha yuz birliklari bog‘langan",
             "Yuz birliklari zanjiri: ha → a → m² → dm² → cm² → mm². Har bir qo‘shni birlik keyingisidan 100 marta katta.\n\n"
             "Kattadan kichikka o‘tishda 100 ga ko‘paytiramiz, kichikdan kattaga o‘tishda 100 ga bo‘lamiz.",
             29, "Barcha yuz birliklari", figs=[one(29, 3), one(29, 1)]),
        card("Bir ar qancha?",
             "Tomoni 10 m bo‘lgan kvadratning yuzi $10 \\cdot 10 = 100$ m², ya’ni 1 ar.\n\n"
             "1 a $= 100$ m² $= 10\\,000$ dm², 1 ha $= 100$ a $= 10\\,000$ m².",
             30, "Rasmdan foydalanib, bu kvadratda", figs=[one(30, 1)]),
    ],
    examples=[
        ex("Quroq yostiq",
           "Madina 10 cm × 10 cm li bir xil parchalar tayyorladi. Yostiqning har bir tomonida 4 tadan parcha bor. Yostiq qanday o‘lchamda va unga nechta parcha ketadi?",
           ["Tomoni: $4 \\cdot 10 = 40$ cm.", "Parchalar: $4 \\cdot 4 = 16$ ta."],
           "40 cm × 40 cm, 16 ta parcha", 29, "Yostiq uchun qancha", fig=one(29, 2)),
        ex("Quroq tikish texnikasi",
           "$72000 : 60 \\cdot 3 + 90000 : (63000 : 70 + 100) - 2100$ ni amallar tartibida hisoblang. Natijalar: V 3600, K 1590, O 90, P 900, R 3690, CH 1200, E 1000.",
           ["Qavs ichida: $63000 : 70 = 900$ (P), $900 + 100 = 1000$ (E).", "So‘ng: $72000 : 60 = 1200$ (CH), $1200 \\cdot 3 = 3600$ (V), $90000 : 1000 = 90$ (O).", "Oxirida: $3600 + 90 = 3690$ (R), $3690 - 2100 = 1590$ (K)."],
           "PECHVORK", 31, "Quroq tikish texnikasi nima deb", fig=one(31, 1)),
    ],
    qs=[
        num("Ko‘rpa 180 cm × 220 cm, uning ikkala tomoni ham tomoni 1 dm li kvadrat parchalardan tikiladi. Nechta parcha kerak?", "792",
            ["Bir tomoni: $18 \\cdot 22 = 396$ ta parcha.", "Ikki tomoni: $396 \\cdot 2 = 792$ ta."],
            29, "Ko‘rpaning har ikki tomoni"),
        num("Kvadrat millimetrlarda hisoblang: (400 000 mm² − 30 dm² 4 cm²) · 501.", "49899600",
            ["30 dm² 4 cm² $= 3004$ cm² $= 300400$ mm².", "$400000 - 300400 = 99600$; $99600 \\cdot 501 = 49899600$ mm²."],
            29, "(400 000 mm2 - 30 dm2 4 cm2)"),
        num("Kvadrat santimetrlarda hisoblang: 45 m² 30 dm² : 6 + 1 200 cm² · 82.", "173900",
            ["$4530$ dm² $: 6 = 755$ dm² $= 75500$ cm².", "$1200 \\cdot 82 = 98400$; $75500 + 98400 = 173900$ cm²."],
            29, "45 m2 30 dm2: 6 + 1 200 cm2"),
        num("7 ha necha kvadrat metr bo‘ladi?", "70000",
            ["1 ha $= 10000$ m².", "$7 \\cdot 10000 = 70000$ m²."],
            30, "Keltirilgan o‘lchov birliklarida"),
        num("80 ha necha ar bo‘ladi?", "8000",
            ["1 ha $= 100$ a.", "$80 \\cdot 100 = 8000$ a."],
            30, "Keltirilgan o‘lchov birliklarida"),
        num("Quroq ko‘rpada eng kichik kvadrat 8 cm × 8 cm. To‘g‘ri to‘rtburchak bo‘lak 2 ta kichik kvadratga, katta kvadrat 2 ta to‘g‘ri to‘rtburchakka teng. Ko‘rpa har tomonda 6 ta kichik kvadrat uzunligiga teng. Ko‘rpaning yuzi necha cm²?", "2304",
            ["Tomoni: $6 \\cdot 8 = 48$ cm.", "Yuzi: $48 \\cdot 48 = 2304$ cm²."],
            30, "bu ko‘rpaning yuzini toping", fig=one(30, 2)),
        ch("Ko‘rpa tikish darsi 11:30 da boshlandi: 45 minutlik ikki dars, ular orasida 10 minut tanaffus. Dars soat nechada tugadi?",
           ["13:10", "13:00", "12:40", "13:20"],
           ["Jami: $45 + 10 + 45 = 100$ minut $= 1$ soat 40 minut.", "11:30 $+$ 1 soat 40 minut $=$ 13:10."],
           31, "Ko‘rpa tikish darsi soat"),
        num("Naqsh ko‘rinishi va o‘lchamlari bir xil bo‘lgan 4 ta shakldan iborat. Butun naqshning yuzi 784 cm². Har bir shaklning yuzi necha cm²?", "196",
            ["Shakllar bir xil, demak yuz 4 ga teng bo‘linadi.", "$784 : 4 = 196$ cm²."],
            31, "Agar butun naqshning yuzi", fig=one(31, 2)),
        num("Kvadrat santimetrlarda hisoblang: 14 dm² 53 cm² · 18.", "26154",
            ["14 dm² 53 cm² $= 1453$ cm².", "$1453 \\cdot 18 = 26154$ cm²."],
            31, "Eng kichik yuz birligiga keltirib"),
        num("Eng katta quroq choyshabning uzunligi 200 m, kengligi undan 3000 cm qisqa. Uning yuzi necha kvadrat metr?", "34000",
            ["3000 cm $= 30$ m; kengligi $200 - 30 = 170$ m.", "Yuzi: $200 \\cdot 170 = 34000$ m² $= 3$ ha 40 a."],
            31, "Ushbu quroq choyshabning yuzi"),
    ],
)

# 78-mavzu ------------------------------------------------------------
lesson(
    "Masalalar yechish: foydali qazilmalar",
    figures=B.figs(32, 33, 34),
    cards=[
        card("Yuzlarni taqqoslash",
             "Turli birliklarda yozilgan yuzlarni taqqoslash uchun ularni bir xil birlikka keltiramiz.\n\n"
             "Masalan, 37 a $= 3700$ m² $= 370\\,000$ dm², 42 ha $= 420\\,000$ m².",
             33, "Jadvaldan teng qiymatlarni", figs=[one(32, 1), one(33, 1)]),
        card("Tenglamani sxema bo‘yicha tuzish",
             "Sxemada $n$ ga 12 789 qo‘shilib 445 003 hosil bo‘ldi: $n + 12789 = 445003$, $n = 445003 - 12789 = 432214$.\n\n"
             "Noma’lum qo‘shiluvchi $=$ yig‘indi $-$ ma’lum qo‘shiluvchi; noma’lum kamayuvchi $=$ ayirma $+$ ayriluvchi; noma’lum ayriluvchi $=$ kamayuvchi $-$ ayirma.",
             33, "Sxemalar bo‘yicha tenglamalar", figs=[one(33, 2)]),
    ],
    examples=[
        ex("Qaysi foydali qazilmalar?",
           "Hisoblang: O‘ $6782 + 2509$, E $9278 - 2079$, T $5938 + 3197$, R $12005 - 4917$, M $32 \\cdot 45$, N $3987 : 9$, F $(29 + 31) \\cdot 100$, I $670 \\cdot 12$. Qatorlar: 9135, 7199, 1440, 8040, 7088 va 443, 7199, 6000, 9135.",
           ["T 9135, E 7199, M 1440, I 8040, R 7088 — TEMIR.", "N 443, E 7199, F 6000, T 9135 — NEFT."],
           "TEMIR va NEFT", 32, "qaysi foydali qazilmalar haqida", fig=one(32, 3)),
        ex("Omborda qancha ko‘mir?",
           "Ko‘mir 100 kg dan kam. 5 kg dan qoplansa 3 kg, 6 kg dan qoplansa 4 kg ortadi, 7 kg dan qoplansa hammasi to‘liq qoplanadi. Omborda qancha ko‘mir bor?",
           ["7 ga karrali sonlar: 7, 14, 21, 28, 35, ...", "6 ga bo‘lganda 4 qoldiq: 28 ($28 = 6 \\cdot 4 + 4$).", "5 ga bo‘lganda: $28 = 5 \\cdot 5 + 3$ — mos keladi."],
           "28 kg", 34, "Omborda 100 kg dan kam"),
    ],
    qs=[
        num("Ekskavatorlar qatori: 5, 6, 11, 17, 28, ? Keyingi son qaysi?", "45",
            ["Har bir son oldingi ikki sonning yig‘indisi: $5 + 6 = 11$, $6 + 11 = 17$, $11 + 17 = 28$.", "Keyingisi: $17 + 28 = 45$."],
            32, "Transportlar zanjiridagi qonuniyatni", fig=one(32, 2)),
        num("Buldozerlar qatori: 15, 31, 29, 45, 43, ? Keyingi son qaysi?", "59",
            ["Navbat bilan $+16$ va $-2$: $15 + 16 = 31$, $31 - 2 = 29$, $29 + 16 = 45$, $45 - 2 = 43$.", "Keyingisi: $43 + 16 = 59$."],
            32, "Transportlar zanjiridagi qonuniyatni"),
        ch("Jadvaldagi 780 000 mm² qaysi yuzga teng?",
           ["7 800 cm²", "780 cm²", "78 m²", "56 dm²"],
           ["1 cm² $= 100$ mm².", "$780000 : 100 = 7800$ cm²."],
           33, "Jadvaldan teng qiymatlarni"),
        num("Uch omborda 840 t ko‘mir bor. Birinchisida 319 t, bu ikkinchisidagidan 115 t ko‘p. Uchinchi omborda necha tonna ko‘mir bor?", "317",
            ["Ikkinchi: $319 - 115 = 204$ t.", "Uchinchi: $840 - 319 - 204 = 317$ t."],
            33, "Uchinchi omborda qancha ko‘mir"),
        num("Tenglamani yeching: $(500 - c) \\cdot 5 = 55$.", "489",
            ["$500 - c = 55 : 5 = 11$.", "$c = 500 - 11 = 489$."],
            33, "Tenglamalarni yeching. x + 5"),
        num("Sxema: $x$ dan 104 117 ayirilsa 62 130 qoladi. $x$ ni toping.", "166247",
            ["$x - 104117 = 62130$.", "$x = 62130 + 104117 = 166247$."],
            33, "Sxemalar bo‘yicha tenglamalar"),
        num("Sxema: 803 109 dan $t$ ayirilsa 455 927 qoladi. $t$ ni toping.", "347182",
            ["$803109 - t = 455927$.", "$t = 803109 - 455927 = 347182$."],
            33, "Sxemalar bo‘yicha tenglamalar"),
        ch("Rasmdagi ifodalardan qaysi birining qiymati toq? (Toq qiymatli buyum neftdan ishlab chiqarilmaydi.)",
           ["$912 - (612 + 157)$ — qozon", "$124 + 189 + 111$ — shina", "$(114 + 322) : 2$ — bo‘yoq", "$(541 + 226) - 141$ — sham"],
           ["Shina 424, kanistr 6, bo‘yoq 218, qalam $2 \\cdot 141 = 282$, sham 626 — juft.", "Qozon: $912 - 769 = 143$ — toq."],
           34, "Faqat juft qiymatlarni toping", fig=one(34, 1)),
        num("Tenglamani yeching: (9 cm 2 mm − $y$) : 3 = 2 cm 8 mm. $y$ necha millimetr?", "8",
            ["Millimetrlarda: $(92 - y) : 3 = 28$, $92 - y = 84$.", "$y = 92 - 84 = 8$ mm."],
            34, "Tenglamalarni yeching. (x + 1 dm 3 cm)"),
        num("Sxemada ko‘mir 3 ta teng qism, temir shunday 1 qism — 56 t. Ko‘mir temirdan necha tonna ko‘p?", "112",
            ["Ko‘mir: $56 \\cdot 3 = 168$ t.", "$168 - 56 = 112$ t."],
            34, "Sxema bo‘yicha masala o‘ylab", fig=one(34, 2)),
    ],
)
finish()
