"""Matematika 2-sinf, 3-qism: ko‘paytirish jadvali — kitobdagi 105-116-mavzular, yakuniy dars va mantiqiy masalalar, 35-darsdan boshlab. PDF 73-101."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 3)
one = B.one

start("math-uz-g2-p3", 3, "Ko‘paytirish jadvali",
      "grade2/g2p3-ch03-kopaytirish-jadvali.json", first=35)

# 105-mavzu ------------------------------------------------------------
lesson(
    "6 sonini ko‘paytirish va 6 ga ko‘paytirish",
    figures=B.figs(73, 74),
    cards=[
        card("6 ga ko‘paytirish jadvali",
             "$6 \\cdot 1 = 6$, $6 \\cdot 2 = 12$, $6 \\cdot 3 = 18$, $6 \\cdot 4 = 24$, $6 \\cdot 5 = 30$,\n\n"
             "$6 \\cdot 6 = 36$, $6 \\cdot 7 = 42$, $6 \\cdot 8 = 48$, $6 \\cdot 9 = 54$, $6 \\cdot 10 = 60$.\n\n"
             "Har bir keyingi ko‘paytma oldingisidan 6 ga katta.",
             73, "6 ga ko‘paytirish jadvali", figs=[one(73, 3)]),
        card("Sonli nurda 6 talab sakrash",
             "Sonli nurda har bir sakrash 6 birlik: $6, 12, 18, 24, 30$. Uchta sakrash — $6 \\cdot 3 = 18$, beshta sakrash — $6 \\cdot 5 = 30$.",
             73, "Nur yordamida 3 ta; 4 ta; 5 ta stol atrofiga", figs=[one(73, 2)]),
        card("Sxema bilan masala",
             "Kichik sonni bitta kesma bilan, “3 marta ko‘p” sonni shunday uchta kesma bilan chizamiz. Keyin ikkala sonni qo‘shamiz.",
             74, "Sxemani daftaringizga ko‘chirib chizing", figs=[one(74, 1)]),
        card("Stol o‘yini",
             "Bolalar kubik tashlab, fishkani yo‘l bo‘ylab uyga qarab yurgizishadi. Kubikda tushgan sonlarni qo‘shib, qancha yo‘l qolganini hisoblang.",
             74, "Tanaffusda bolalar kubik va fishkalar bilan stol o‘yini o‘ynashdi.", figs=[one(74, 2)]),
    ],
    examples=[
        ex("Qulay usul",
           "$28 + (8 + 8 + 8 + 8 + 8 + 8)$ ni qulay usul bilan hisoblang.",
           ["Qavs ichida 6 ta bir xil qo‘shiluvchi: $8 \\cdot 6 = 48$.", "$28 + 48 = 76$."],
           "76", 73, "Qulay usul bilan hisoblang."),
    ],
    qs=[
        num("Sehrli kvadratda har bir satr va ustun yig‘indisi 60. Birinchi satr: 17, ?, 19. O‘rtadagi katakka qaysi son yoziladi?", "24",
            ["$17 + 19 = 36$.", "$60 - 36 = 24$."], 73,
            "har bir satr va ustunda joylashgan sonlar yig‘indisi 60 ga teng bo‘lsin.", fig=one(73, 1)),
        num("Sehrli kvadratda (yig‘indi 60) pastki satr: 21, ?, ?. Birinchi ustun: 17, ?, 21. O‘rta satrning chap katagida qaysi son turadi?", "22",
            ["Birinchi ustun: $17 + 21 = 38$.", "$60 - 38 = 22$."], 73,
            "har bir satr va ustunda joylashgan sonlar yig‘indisi 60 ga teng bo‘lsin.", fig=one(73, 1)),
        num("Bitta stol atrofida 6 kishi o‘tiradi. 5 ta stol atrofiga nechta odam o‘tiradi?", "30",
            ["$6 \\cdot 5 = 30$."], 73, "Maktab oshxonasida bitta stol atrofida 6 kishi o‘tirishi mumkin."),
        num("Har bir stolga 6 ta qoshiq qo‘yish kerak. 6 ta stol uchun nechta qoshiq kerak?", "36",
            ["$6 \\cdot 6 = 36$."], 73, "Agar 6 ta stolni hozirlash zarur bo‘lsa, hammasi bo‘lib nechta qoshiq kerak?"),
        ch("$150 - (6 \\cdot 9)$ ni hisoblang.", ["96", "106", "84", "144"],
           ["$6 \\cdot 9 = 54$.", "$150 - 54 = 96$."], 73, "Hisoblang. (7 ■ 6) + (6 ■ 4)"),
        num("Qulay usul bilan hisoblang: $93 + (6 + 6 + 6 + 6 + 6 + 6 + 6)$.", "135",
            ["Qavs ichida 7 ta oltilik: $6 \\cdot 7 = 42$.", "$93 + 42 = 135$."], 73, "93 + (6 + 6 + 6 + 6 + 6 + 6 + 6)"),
        num("Boshlang‘ich sinflarda 6 ta parta, yuqori sinflarda esa 3 marta ko‘p parta ta’mirlandi. Hammasi bo‘lib nechta parta ta’mirlangan?", "24",
            ["Yuqori sinflarda: $6 \\cdot 3 = 18$ ta.", "Hammasi: $6 + 18 = 24$ ta."], 74,
            "boshlang‘ich sinf xonalarining 6 ta partasini va yuqori sinf xonalarining 3 marta ko‘p partasini"),
        num("Patnisda 6 ta go‘shtli va 2 marta ko‘p kartoshkali somsa bor. Hammasi bo‘lib nechta somsa bor?", "18",
            ["Kartoshkali: $6 \\cdot 2 = 12$ ta.", "Hammasi: $6 + 12 = 18$ ta."], 74,
            "Patnisda 6 ta go‘shtli va 2 marta ko‘p kartoshkali somsa bor."),
        ch("Shifr: K $(6 \\cdot 3) + 89$, B $120 - (9 \\cdot 6)$, L $93 - (2 \\cdot 6)$, O $(7 \\cdot 3) - 6$, D $(4 \\cdot 6) + 40$, I $32 + (6 \\cdot 5)$. "
           "Kataklar: 15, 64, 15, 66, 81, 62, 81, 62, 107. Qanday so‘z chiqadi?",
           ["ODOBLILIK", "ODOBLIKIL", "DOOBLILIK", "OBODLILIK"],
           ["K = 107, B = 66, L = 81, O = 15, D = 64, I = 62.", "15 64 15 66 81 62 81 62 107 → O D O B L I L I K."], 74,
           "Hisoblang va xushmuomalalilik"),
    ])

# 106-mavzu ------------------------------------------------------------
lesson(
    "Sonni 6 ga bo‘lish",
    figures=B.figs(75, 76),
    cards=[
        card("6 ga bo‘lish",
             "Bo‘lishni ko‘paytirish jadvali yordamida bajaramiz: $6 \\cdot 7 = 42$ bo‘lgani uchun $42 : 6 = 7$.\n\n"
             "Bo‘linuvchi : bo‘luvchi = bo‘linma.",
             75, "6 ga ko‘paytirish jadvalidan foydalanib hisoblang."),
        card("Kvadratlarni sanang",
             "Rasmda katta va kichik kvadratlar bir-birining ichida joylashgan. Har bir o‘lchamdagi kvadratlarni alohida sanang.",
             75, "Bu yerda nechta kvadrat bor?", figs=[one(75, 1)]),
        card("Uch olma navi",
             "Diagrammada uchta olma ko‘chatining 3–6-yillardagi hosili (kg) ko‘rsatilgan. Barcha yillar bo‘yicha jami: "
             "1-olma $40 + 50 + 70 = 160$ kg, 2-olma $10 + 30 + 35 + 20 = 95$ kg, 3-olma $5 + 40 + 45 + 50 = 140$ kg.",
             76, "Diagrammani o‘rganing va savollarga javob bering", figs=[one(76, 1)]),
    ],
    examples=[
        ex("Ustalar",
           "6 nafar usta 42 ta uskunani baravardan bo‘lib yig‘adi. Har bir usta nechta uskuna yig‘adi?",
           ["$42 : 6 = 7$, chunki $6 \\cdot 7 = 42$."],
           "7 ta", 75, "6 nafar usta 42 ta uskunani yig‘ishi kerak."),
    ],
    qs=[
        ch("$54 : 6$ ni hisoblang.", ["9", "8", "7", "6"],
           ["$6 \\cdot 9 = 54$, demak $54 : 6 = 9$."], 75, "6 ga ko‘paytirish jadvalidan foydalanib hisoblang."),
        num("Bir kunda usta 24 ta o‘yinchoq, shogirdi esa 4 marta kam yig‘adi. Usta va uchta shogirdi bir kunda nechta o‘yinchoq yig‘adi?", "42",
            ["Bitta shogird: $24 : 4 = 6$ ta.", "Uchta shogird: $6 \\cdot 3 = 18$ ta.", "Hammasi: $24 + 18 = 42$ ta."], 75,
            "Usta va uning uchta shogirdi bir kunda nechta o‘yinchoqni yig‘a oladi?"),
        num("48 cm simdan teng tomonli oltiburchak bukildi. Har bir tomoni necha santimetr?", "8",
            ["Oltiburchakning 6 ta teng tomoni bor.", "$48 : 6 = 8$ cm."], 75,
            "Agar simning uzunligi 48 cm bo‘lsa, oltiburchakning har bir tomoni qanchaga teng"),
        num("Rasmdagi teng tomonli rombning tomoni 6 dm. Uni yasash uchun necha detsimetr sim kerak?", "24",
            ["Rombning 4 ta teng tomoni bor.", "$6 \\cdot 4 = 24$ dm."], 75, "Teng tomonli romb va strelka yasash uchun", fig=one(75, 2)),
        num("Rasmdagi strelka tomonlari: 3 dm, 10 dm, 1 dm, 4 dm, 4 dm, 1 dm, 10 dm. Uni yasash uchun necha detsimetr sim kerak?", "33",
            ["$3 + 10 + 1 + 4 + 4 + 1 + 10 = 33$ dm."], 75, "Teng tomonli romb va strelka yasash uchun", fig=one(75, 3)),
        num("Noma’lumni toping: $p : 3 = 6$.", "18",
            ["Bo‘linuvchi = bo‘linma · bo‘luvchi.", "$p = 6 \\cdot 3 = 18$."], 76, "Noma‘lumlarning qiymatini toping."),
        num("Noma’lumni toping: $k : 6 = 8$.", "48",
            ["$k = 8 \\cdot 6 = 48$."], 76, "Noma‘lumlarning qiymatini toping."),
        ch("Diagramma bo‘yicha qaysi olma so‘nggi yilda hammasidan ko‘p hosil berdi?",
           ["1-olma", "2-olma", "3-olma"],
           ["6-yil (yashil ustunlar): 1-olma 70 kg, 2-olma 20 kg, 3-olma 50 kg."], 76,
           "Qaysi olma so‘nggi yilda hammasidan ko‘p hosil berdi?", fig=one(76, 1)),
        ch("$(34 + 8) : 7$ ni hisoblang.", ["6", "7", "5", "8"],
           ["$34 + 8 = 42$.", "$42 : 7 = 6$."], 76, "Amallarni bajaring"),
        num("Bitta yuqori sinf o‘quvchisi uchta quyi sinf o‘quvchisi bilan arqon tortisha oladi. 6 nafar yuqori sinf o‘quvchisiga qarshi nechta quyi sinf o‘quvchisini qo‘yish mumkin?", "18",
            ["$3 \\cdot 6 = 18$."], 76, "6 nafar yuqori sinf o‘quvchisiga qarshi necha nafar quyi sinf"),
    ])

# 107-mavzu ------------------------------------------------------------
lesson(
    "7 sonini ko‘paytirish va 7 ga ko‘paytirish",
    figures=B.figs(77, 78),
    cards=[
        card("7 ga ko‘paytirish jadvali",
             "$7 \\cdot 1 = 7$, $7 \\cdot 2 = 14$, $7 \\cdot 3 = 21$, $7 \\cdot 4 = 28$, $7 \\cdot 5 = 35$,\n\n"
             "$7 \\cdot 6 = 42$, $7 \\cdot 7 = 49$, $7 \\cdot 8 = 56$, $7 \\cdot 9 = 63$, $7 \\cdot 10 = 70$.",
             77, "7 ga ko‘paytirish jadvali", figs=[one(77, 1)]),
        card("Ish vaqti sonli nurda",
             "Sonli nurda Amirning otasi ishlaydigan vaqt yashil bilan, tushlik tanaffusi esa sariq nuqta bilan belgilangan: "
             "yuqorida dushanbadan jumagacha, pastda shanba kuni.",
             78, "Sonli nurda Amirning otasi ishlaydigan vaqt ko‘rsatilgan.", figs=[one(78, 1), one(78, 2)]),
    ],
    examples=[
        ex("Yettitalab sanash",
           "7 dan boshlab yettitalab sanang.",
           ["Har safar 7 qo‘shamiz: 7, 14, 21, 28, 35, 42, 49, 56, 63, 70."],
           "7, 14, 21, 28, 35, 42, 49, 56, 63, 70", 77, "Yettitalab sanang"),
    ],
    qs=[
        ch("Yettitalab sanash: 7, 14, 21, 28, … Keyingi son qaysi?", ["35", "34", "36", "42"],
           ["$28 + 7 = 35$."], 77, "Yettitalab sanang"),
        num("Hisoblang: $89 - (7 \\cdot 7)$.", "40",
            ["$7 \\cdot 7 = 49$.", "$89 - 49 = 40$."], 77, "Hisoblang. 89 - (7 ■ 7)"),
        num("Hisoblang: $35 + (7 \\cdot 6)$.", "77",
            ["$7 \\cdot 6 = 42$.", "$35 + 42 = 77$."], 77, "(4 7) 35 + (7 ■ 6)"),
        num("Sehrli tayoqchaning qizil yulduzcha qismiga 7 cm, ko‘k dastasiga 25 cm sim ketdi. Jami necha santimetr sim kerak bo‘lgan?", "32",
            ["$7 + 25 = 32$ cm."], 77, "ko‘k dastasi uchun 25 cm sim ketgan", fig=one(77, 2)),
        ch("Shifr: I $456 + 183$, B $187 + 178$, K $290 + 120$, U $335 + 375$, N $98 + 574$, T $753 - 92$, A = 697, R = 678. "
           "Kataklar: K, U, N, T, A, R, T, I, B, I tartibida. Rejalashtirish yana qanday ataladi?",
           ["KUN TARTIBI", "TUN TARTIBI", "KUN TARIXI", "KITOB TARTIBI"],
           ["I = 639, B = 365, K = 410, U = 710, N = 672, T = 661.", "Kataklardagi sonlarni harflarga almashtiramiz: KUN TARTIBI."], 78,
           "Hisoblang va o‘quvchilar uchun rejalashtirish yana qanday atalishini aniqlang."),
        num("Hisoblang: $358 - (7 \\cdot 7)$.", "309",
            ["$7 \\cdot 7 = 49$.", "$358 - 49 = 309$."], 78, "Hisoblang. 358 - (7 • 7)"),
        num("Hisoblang: $621 + (9 \\cdot 7)$.", "684",
            ["$9 \\cdot 7 = 63$.", "$621 + 63 = 684$."], 78, "358 - (7 • 7) 621 + (9 ■ 7)"),
        num("Hisoblang: $(80 - 74) \\cdot 7$.", "42",
            ["$80 - 74 = 6$.", "$6 \\cdot 7 = 42$."], 78, "(10 ■ 7) - (7 • 4) (80 - 74) ■ 7"),
        num("Asad 9 yoshda. Bobosi undan 7 marta katta. Bobosi necha yoshda?", "63",
            ["$9 \\cdot 7 = 63$."], 78, "Bobosining yoshi Asadning yoshidan 7 marta katta."),
        num("Asad 9 yoshda, bobosi 63 yoshda. Asad bobosidan necha yosh kichik?", "54",
            ["$63 - 9 = 54$."], 78, "Asad bobosidan necha yosh kichik?"),
    ])


# 108-mavzu ------------------------------------------------------------
lesson(
    "Sonni 7 ga bo‘lish",
    figures=B.figs(79, 80),
    cards=[
        card("Necha marta katta yoki kichik",
             "Bir kattalik boshqasidan necha marta katta yoki kichik ekanini bilish uchun katta kattalikni kichigiga bo‘lamiz.\n\n"
             "$12 : 3 = 4$ — 12 soni 3 dan 4 marta katta, 3 soni 12 dan 4 marta kichik.",
             79, "katta kattalikni kichik kattalikka bo‘lish kerak."),
        card("Ikkitalab guruhlash",
             "14 ta quyonni ikkitadan guruhlasak, 7 ta guruh chiqadi: $14 : 2 = 7$. Demak, 14 soni 2 dan 7 marta katta.",
             79, "Sardorning uyida 14 ta quyon yashaydi.", figs=[one(79, 2)]),
        card("7 ga bo‘lish jadvali",
             "$7 : 7 = 1$, $14 : 7 = 2$, $21 : 7 = 3$, $28 : 7 = 4$, $42 : 7 = 6$, $49 : 7 = 7$, $56 : 7 = 8$, $63 : 7 = 9$, $70 : 7 = 10$.",
             80, "Jadvalni daftaringizga chizing va uni to‘ldiring.", figs=[one(80, 2)]),
    ],
    examples=[
        ex("Necha marta katta?",
           "56 soni 7 dan necha marta katta?",
           ["Katta sonni kichigiga bo‘lamiz: $56 : 7 = 8$."],
           "8 marta", 80, "56 soni 7 dan necha marta katta?"),
    ],
    qs=[
        num("Rasmdagi tenglamalardan foydalaning: uchta suyak 54 ga teng. Bitta suyak nechaga teng?", "18",
            ["$54 : 3 = 18$."], 79, "Bo‘linuvchi, bo‘luvchi, bo‘linma.", fig=one(79, 1)),
        num("Rasmdagi tenglamalar: suyak = 18, uycha = 31, koptokcha = 22. Uycha + koptokcha − kuchukcha = 42. Kuchukcha nechaga teng?", "11",
            ["$31 + 22 = 53$.", "$53 - 42 = 11$."], 79, "Bo‘linuvchi, bo‘luvchi, bo‘linma.", fig=one(79, 1)),
        num("Hayvonot burchagida 2 ta quyon va 3 marta ko‘p to‘tiqush yashaydi. Nechta to‘tiqush bor?", "6",
            ["$2 \\cdot 3 = 6$."], 79, "Hayvonot burchagida 2 ta quyon va 3 marta ko‘p to‘tiqush yashaydi."),
        ch("Qaysi qatordagi sonlarning hammasi 7 ga bo‘linadi?",
           ["28, 35, 70, 42, 21", "28, 45, 35, 62, 70", "15, 42, 48, 21, 35", "35, 62, 70, 15, 42"],
           ["$28 = 7 \\cdot 4$, $35 = 7 \\cdot 5$, $70 = 7 \\cdot 10$, $42 = 7 \\cdot 6$, $21 = 7 \\cdot 3$.",
            "45, 62, 15, 48 sonlari 7 ga bo‘linmaydi."], 79, "sonlari orasidan 7 ga bo‘linadiganlarini tanlab oling."),
        num("Rasmda 3 ta quyon va 9 ta to‘tiqush bor. To‘tiqushlar quyonlardan necha marta ko‘p?", "3",
            ["Katta sonni kichigiga bo‘lamiz: $9 : 3 = 3$."], 79, "Rasm bo‘yicha masala tuzing.", fig=one(79, 3)),
        num("Sxema bo‘yicha: mushuk uchun 4 qadoq, kuchuk uchun 24 qadoq oziqa. Kuchuk oziqasi necha marta ko‘p?", "6",
            ["$24 : 4 = 6$."], 80, "Sxema bo‘yicha masala tuzing.", fig=one(80, 1)),
        num("6 ta o‘rindiqdan 2 tasi singan edi. Bolalar bittasini ta’mirlashdi. Endi siniq o‘rindiqlar butunlaridan necha marta kam?", "5",
            ["Siniq: $2 - 1 = 1$ ta, butun: $6 - 1 = 5$ ta.", "$5 : 1 = 5$ marta kam."], 80,
            "Siniq o‘rindiqlar butun o‘rindiqlardan necha marta kam"),
        num("Hisoblang: $(30 + 26) : 8$.", "7",
            ["$30 + 26 = 56$.", "$56 : 8 = 7$."], 80, "30 + (14 : 2) 78 - (7 • 7) (30 + 26) : 8"),
        num("Maktab hovlisiga 7 ta, maktab tashqarisiga 14 ta donxo‘rak o‘rnatildi. Tashqaridagilar necha marta ko‘p?", "2",
            ["$14 : 7 = 2$."], 80, "Bolalar maktab hovlisiga 7 ta, maktab tashqarisiga 14 ta donxo‘rak o‘rnatdilar."),
        num("Maktab hovlisiga 7 ta, tashqarisiga 14 ta donxo‘rak o‘rnatildi. Jami nechta donxo‘rak yasalgan?", "21",
            ["$7 + 14 = 21$."], 80, "Bolalar jami nechta donxo‘rak yasaganlar?"),
    ])

# 109-mavzu ------------------------------------------------------------
lesson(
    "8 sonini ko‘paytirish va 8 ga ko‘paytirish",
    figures=B.figs(81, 82),
    cards=[
        card("8 ga ko‘paytirish jadvali",
             "$8 \\cdot 1 = 8$, $8 \\cdot 2 = 16$, $8 \\cdot 3 = 24$, $8 \\cdot 4 = 32$, $8 \\cdot 5 = 40$,\n\n"
             "$8 \\cdot 6 = 48$, $8 \\cdot 7 = 56$, $8 \\cdot 8 = 64$, $8 \\cdot 9 = 72$, $8 \\cdot 10 = 80$.",
             81, "8 ga ko‘paytirish jadvali", figs=[one(81, 3)]),
        card("Algoritm",
             "Sonni 8 ga ko‘paytiramiz. Natija 36 dan katta bo‘lsa, undan 21 ni ayiramiz; katta bo‘lmasa, unga 17 ni qo‘shamiz.",
             81, "Hisoblashlarni algoritm bo‘yicha bajaring", figs=[one(81, 5)]),
    ],
    examples=[
        ex("Algoritm bo‘yicha",
           "Algoritm bo‘yicha $x = 2$ uchun $y$ ni toping.",
           ["$2 \\cdot 8 = 16$.", "16 soni 36 dan katta emas — “Yo‘q” yo‘li: $16 + 17 = 33$."],
           "33", 81, "Hisoblashlarni algoritm bo‘yicha bajaring"),
    ],
    qs=[
        num("Rasmdagi 4×4 sehrli kvadratda har bir satr va ustun yig‘indisi 150. Birinchi ustun: 33, 38, ?, 45. Bo‘sh katakda qaysi son?", "34",
            ["$33 + 38 + 45 = 116$.", "$150 - 116 = 34$."], 81, "Sehrli kvadratni to‘ldiring.", fig=one(81, 1)),
        num("Rasmdagi shaxmat taxtasi 8×8 katakli. Unda jami nechta katak bor?", "64",
            ["$8 \\cdot 8 = 64$."], 81, "Shaxmat taxtasida jami nechta katak bo‘ladi?", fig=one(81, 2)),
        num("Rasmdagi shaxmat taxtasida o‘yin boshida oq donalar ikki qatorni, qora donalar ham ikki qatorni egallaydi. Jami nechta dona bor?", "32",
            ["Bir qatorda 8 ta dona, 4 ta qator.", "$8 \\cdot 4 = 32$."], 81, "Taxtada jami nechta shaxmat donalari", fig=one(81, 2)),
        num("Rasmdagi algoritm bo‘yicha $x = 5$ uchun $y$ ni toping.", "19",
            ["$5 \\cdot 8 = 40$.", "$40 > 36$ — “Ha” yo‘li: $40 - 21 = 19$."], 81,
            "Hisoblashlarni algoritm bo‘yicha bajaring", fig=one(81, 5)),
        ch("Algoritm natijalari: A ($x=2$), I ($x=4$), S ($x=5$), Y ($x=6$), N ($x=7$), S ($x=8$). Natijalarni o‘sish tartibida joylashtiring. Xitoyda shaxmatga o‘xshash o‘yin qanday ataladi?",
           ["SYANSI", "SANSIY", "YANSIS", "ISNAYS"],
           ["A: 33, I: 49, S: 19, Y: 27, N: 35, S: 43.", "O‘sish tartibi: 19 S, 27 Y, 33 A, 35 N, 43 S, 49 I."], 81,
           "Xitoyda shaxmatga o‘xshash o‘yin qanday ataladi?", fig=one(81, 4)),
        num("To‘plamda har biri 8 tadan bo‘lgan 5 turdagi tayoqchalar bor. Malika 4 ta, Madina 3 ta tayoqcha oldi. Uyumda nechta tayoqcha qoldi?", "33",
            ["Hammasi: $8 \\cdot 5 = 40$ ta.", "$40 - 4 - 3 = 33$ ta."], 82,
            "Agar uyumdan Malika 4 ta, Madina esa 3 ta tayoqcha olgan bo‘lsa, uyumda nechta tayoqcha qolgan?"),
        num("Shaxmat turniriga 24 kishi, shashka turniriga 16 nafar kam kishi yozildi. Shaxmat turniri necha marta ko‘p ommalashgan?", "3",
            ["Shashka: $24 - 16 = 8$ kishi.", "$24 : 8 = 3$ marta."], 82,
            "Shaxmat turniri shashka turniridan necha marta ko‘p ommalashgan.", fig=one(82, 1)),
        ch("32 soni 8 dan necha marta katta va nechta ortiq?",
           ["4 marta katta, 24 ta ortiq", "24 marta katta, 4 ta ortiq", "4 marta katta, 4 ta ortiq", "3 marta katta, 24 ta ortiq"],
           ["$32 : 8 = 4$ — 4 marta katta.", "$32 - 8 = 24$ — 24 ta ortiq."], 82, "32 soni 8 dan necha marta katta?"),
        ch("A $148 - (8 \\cdot 2)$, E $129 - (9 \\cdot 8)$, K $56 + (7 \\cdot 3)$, I $81 + (8 \\cdot 3)$, D $99 + (8 \\cdot 1)$, R $(8 \\cdot 6) + 75$, N $220 - (10 \\cdot 8)$, S $(8 \\cdot 8) - 14$. "
           "Faqat uch xonali natijalarni kamayish tartibida joylashtiring. Qadimiy o‘yin nomi qanday?",
           ["NARDI", "DARIN", "RANDI", "NADIR"],
           ["Uch xonalilar: A 132, I 105, D 107, R 123, N 140 (E 57, K 77, S 50 — ikki xonali).",
            "Kamayish tartibi: 140 N, 132 A, 123 R, 107 D, 105 I."], 82,
           "Bu sonlarni kamayish tartibida joylashtiring"),
        num("Lola 8 ta so‘z, Zulfiya esa 8 ta ko‘p so‘z o‘yladi. Zulfiya Loladan necha marta ko‘p so‘z o‘yladi?", "2",
            ["Zulfiya: $8 + 8 = 16$ ta.", "$16 : 8 = 2$ marta."], 82, "Zulfiya Loladan necha marta ko‘p so‘z o‘yladi?"),
    ])

# 110-mavzu ------------------------------------------------------------
lesson(
    "Sonni 8 ga bo‘lish",
    figures=B.figs(83, 84),
    cards=[
        card("8 ga bo‘lish",
             "8 ga bo‘lishda 8 ga ko‘paytirish jadvalidan foydalanamiz: $8 \\cdot 7 = 56$ bo‘lgani uchun $56 : 8 = 7$.",
             83, "Sonlarni 8 ga bo‘lish misollarini yozing."),
        card("Kvadratlar boshqotirmasi",
             "Kichik kvadratlarni shunday joylashtiringki, natijada ikkita katta kvadrat hosil bo‘lsin.",
             83, "Kvadratlarni shunday joylashtiringki", figs=[one(83, 1)]),
        card("Tillar diagrammasi",
             "Xaritadagi son har 1000 kishidan nechtasi uchun shu til ona tili ekanini ko‘rsatadi: xitoy 183, ispan 62, ingliz 53, arab 42, rus 22, o‘zbek 4.",
             83, "Diagrammada bir nechta ma‘lum tillar belgilangan.", figs=[one(83, 2)]),
    ],
    examples=[
        ex("Zanjir",
           "Zanjirni bajaring: $45 + 27 \\to : 8 \\to + 26 \\to : 7 \\to \\cdot 2$.",
           ["$45 + 27 = 72$, $72 : 8 = 9$.", "$9 + 26 = 35$, $35 : 7 = 5$.", "$5 \\cdot 2 = 10$."],
           "10", 83, "Topshiriqni zanjir bo‘ylab bajaring."),
    ],
    qs=[
        ch("Diagramma bo‘yicha qaysi til eng ko‘p tarqalgan?", ["Xitoy", "Ispan", "Ingliz", "Arab"],
           ["Eng katta son — xitoy tili: 183."], 83, "Qaysi til eng ko‘p tarqalgan?", fig=one(83, 2)),
        num("Diagramma bo‘yicha xitoy tilida ispan tilidagidan qancha ko‘p odam gaplashadi (1000 kishidan)?", "121",
            ["Xitoy 183, ispan 62.", "$183 - 62 = 121$."], 83, "Xitoy tilida ispan tilidagidan qancha ko‘p odam gaplashadi.", fig=one(83, 2)),
        ch("27, 81, 56, 30, 42, 58, 48, 22, 32 sonlaridan qaysilari 8 ga bo‘linadi?",
           ["56, 48, 32", "56, 42, 48", "81, 56, 32", "48, 32, 22"],
           ["$56 : 8 = 7$, $48 : 8 = 6$, $32 : 8 = 4$.", "Qolganlari 8 ga qoldiqsiz bo‘linmaydi."], 83,
           "8 ga bo‘linadigan sonlarni toping."),
        num("Rasmdagi ikkinchi zanjirni bajaring: $45 + 35 \\to : 8 \\to \\cdot 7 \\to - 54 \\to : 8$. Oxirida qaysi son chiqadi?", "2",
            ["$45 + 35 = 80$, $80 : 8 = 10$.", "$10 \\cdot 7 = 70$, $70 - 54 = 16$.", "$16 : 8 = 2$."], 83,
            "Topshiriqni zanjir bo‘ylab bajaring.", fig=one(83, 3)),
        num("Noma’lumni toping: $x : 7 = 8$.", "56",
            ["$x = 8 \\cdot 7 = 56$."], 84, "Noma‘lumlarning qiymatlarini tanlang."),
        num("Noma’lumni toping: $t \\cdot 8 = 72$.", "9",
            ["$t = 72 : 8 = 9$."], 84, "Noma‘lumlarning qiymatlarini tanlang."),
        num("Maktabda 810 o‘quvchi. Nemis tilini 198 kishi, fransuz tilini 38 nafar ko‘p kishi o‘rganadi, qolganlari ingliz tilini. Necha kishi ingliz tilini o‘rganadi?", "376",
            ["Fransuz: $198 + 38 = 236$.", "$198 + 236 = 434$.", "Ingliz: $810 - 434 = 376$."], 84,
            "necha kishi ingliz tili bilan shug‘ullanadi?"),
        num("Guruhda 30 sayyoh. 16 nafari fransuz, 23 nafari ingliz tilida gaplashadi. Necha nafari ikkala tilda ham gaplashadi?", "9",
            ["$16 + 23 = 39$.", "$39 - 30 = 9$ kishi ikki marta sanalgan."], 84,
            "Necha nafar sayyoh ikkala tilda ham gaplashadi?"),
        ch("A $(64 : 8) + 17$, I $(80 - 8) : 8$, A $(13 + 43) : 8$, P $51 - (32 : 8)$, R $45 - (80 : 8)$, Y $(16 : 8) - 2$. "
           "Rasmdagi kataklar: 47, 25, 35, 0, 7. Qaysi noyob til nomi chiqadi?",
           ["PARYA", "PAYRA", "RAPYA", "PARIY"],
           ["A 25, I 9, A 7, P 47, R 35, Y 0.", "47 P, 25 A, 35 R, 0 Y, 7 A."], 84,
           "noyob tillardan birining nomini toping.", fig=one(84, 1)),
        num("Ingliz tili to‘garagida 32 kishi, nemis tilida 4 marta kam, fransuz tilida inglizdan 14 nafar kam. Uch to‘garakda jami necha kishi?", "58",
            ["Nemis: $32 : 4 = 8$.", "Fransuz: $32 - 14 = 18$.", "Jami: $32 + 8 + 18 = 58$."], 84,
            "Ingliz tili to‘garagiga 32 kishi"),
    ])


# 111-mavzu ------------------------------------------------------------
lesson(
    "9 sonini ko‘paytirish va 9 ga ko‘paytirish",
    figures=B.figs(85, 86),
    cards=[
        card("9 ga ko‘paytirish jadvali",
             "$9 \\cdot 1 = 9$, $9 \\cdot 2 = 18$, $9 \\cdot 3 = 27$, $9 \\cdot 4 = 36$, $9 \\cdot 5 = 45$,\n\n"
             "$9 \\cdot 6 = 54$, $9 \\cdot 7 = 63$, $9 \\cdot 8 = 72$, $9 \\cdot 9 = 81$, $9 \\cdot 10 = 90$.\n\n"
             "Sonli nurda har bir sakrash 9 birlik.",
             85, "9 ga ko‘paytirish jadvali", figs=[one(85, 2), one(85, 3)]),
        card("Naqsh davomi",
             "Kvadrat ichidagi rangli uchburchaklar har safar joyini o‘zgartiradi. Qanday qonuniyat borligini toping va keyingi shaklni o‘ylang.",
             85, "Ko‘paytuvchi, ko‘paytma.", figs=[one(85, 1)]),
        card("Vaqt mintaqalari",
             "Xaritada bir paytning o‘zida turli shaharlardagi vaqt ko‘rsatilgan: Toshkentda 10:00 bo‘lganda Londonda 5:00, Moskvada 8:00, Pekinda 14:00, Sidneyda 16:00.",
             86, "Akmalning turli mamlakatlarda do‘stlari bor.", figs=[one(86, 1)]),
    ],
    examples=[
        ex("Telefon suhbati",
           "Amerika bilan 1 minut gaplashish 9 ming so‘m. 5 minut gaplashish qancha turadi?",
           ["$9 \\cdot 5 = 45$."],
           "45 ming so‘m", 85, "Telefon orqali Amerika bilan bir minut gaplashish uchun 9 ming so‘m to‘lash kerak."),
    ],
    qs=[
        num("Madina xolasi bilan 3 minut, buvisi bilan 9 marta ko‘proq gaplashdi. Buvisi bilan necha minut gaplashdi?", "27",
            ["$3 \\cdot 9 = 27$."], 85, "Madina telefonda xolasi bilan 3 minut, buvisi bilan esa 9 marta ko‘proq vaqt gaplashdi."),
        num("Amerika bilan 1 minut gaplashish 9 ming so‘m. 10 minut necha ming so‘m turadi?", "90",
            ["$9 \\cdot 10 = 90$."], 85, "2 minut gaplashish qancha turadi? 5 minut-chi? 10 minut-chi?"),
        num("Rasmdagi chap sxema: $9 \\cdot 5$ va $4 \\cdot 8$ ning ayirmasini toping.", "13",
            ["$9 \\cdot 5 = 45$, $4 \\cdot 8 = 32$.", "$45 - 32 = 13$."], 85, "9 ga ko‘paytirish jadvali", fig=one(85, 4)),
        num("Rasmdagi o‘ng sxema: $7 \\cdot 9$ va $9 \\cdot 9$ ning yig‘indisini toping.", "144",
            ["$7 \\cdot 9 = 63$, $9 \\cdot 9 = 81$.", "$63 + 81 = 144$."], 85, "9 ga ko‘paytirish jadvali", fig=one(85, 4)),
        ch("“6 sonini 9 marta orttiring” va “7 sonini 9 ta orttiring” ifodalarining qiymatlari qaysi?",
           ["54 va 16", "15 va 63", "54 va 63", "15 va 16"],
           ["9 marta orttirish — ko‘paytirish: $6 \\cdot 9 = 54$.", "9 ta orttirish — qo‘shish: $7 + 9 = 16$."], 86,
           "a) 6 sonini 9 marta orttiring. b) 7 sonini 9 ta orttiring."),
        num("Komila kuniga 9 tadan yangi so‘z o‘rganadi. Bir haftada nechta so‘z o‘rganadi?", "63",
            ["Haftada 7 kun.", "$9 \\cdot 7 = 63$."], 86, "u bir haftada nechta yangi so‘z o‘rganadi?"),
        ch("Xarita bo‘yicha Toshkentda 10:00 bo‘lganda Pekinda 14:00. Toshkentda soat 14:00 bo‘lganda Pekinda soat necha bo‘ladi?",
           ["18:00", "14:00", "10:00", "16:00"],
           ["Pekin Toshkentdan 4 soat oldinda: $14 - 10 = 4$.", "$14 + 4 = 18$ — soat 18:00."], 86,
           "Toshkentda soat 14:00 bo‘lganda Pekinda soat necha", fig=one(86, 1)),
        num("Xarita bo‘yicha Toshkentda 10:00, Londonda 5:00. Toshkent Londondan necha soat oldinda?", "5",
            ["$10 - 5 = 5$ soat."], 86, "Rasm bo‘yicha yana boshqa savollar o‘ylab toping.", fig=one(86, 1)),
        num("Malika 8 yoshda, buvisi undan 9 marta katta. Buvisi necha yoshda?", "72",
            ["$8 \\cdot 9 = 72$."], 86, "Agar Malika 8 yoshda bolsa, buvisi necha yoshda boladi?"),
        ch("Qaysi ifodaning qiymati katta: $(3 + 6) \\cdot 9$ yoki $3 + (6 \\cdot 9)$?",
           ["$(3 + 6) \\cdot 9 = 81$ katta", "$3 + (6 \\cdot 9) = 57$ katta", "Ikkalasi teng"],
           ["$(3 + 6) \\cdot 9 = 9 \\cdot 9 = 81$.", "$3 + (6 \\cdot 9) = 3 + 54 = 57$.", "Qavs amallar tartibini o‘zgartiradi."], 86,
           "Har bir ustundagi sonlar nimasi bilan farqlanadi?"),
    ])

# 112-mavzu ------------------------------------------------------------
lesson(
    "Sonni 9 ga bo‘lish",
    figures=B.figs(87, 88),
    cards=[
        card("9 ga bo‘lish",
             "9 ga bo‘lishda 9 ga ko‘paytirish jadvalidan foydalanamiz: $9 \\cdot 4 = 36$, demak $36 : 9 = 4$.",
             87, "Bo‘linuvchi, boluvchi, bo‘linma."),
        card("Cho‘plar boshqotirmasi",
             "Faqat 2 ta cho‘pning joyini o‘zgartirib, qor parchasi shakldan tashqarida qoladigan qiling.",
             87, "2 ta cho‘pni shunday almashtiringki, natijada qor parchasi tashqarida qolsin.", figs=[one(87, 1)]),
        card("Xobbilar plakati",
             "Plakatda bolalar o‘z xobbilarini rangli kvadratchalar bilan belgilagan. To‘rt bo‘lim — to‘rt xil xobbi: o‘simlik va hayvon parvarishi, rasm va musiqa, sport, kitob va boshqalar.",
             87, "Plakatda necha turdagi xobbilar ko‘rsatilgan?", figs=[one(87, 2)]),
    ],
    examples=[
        ex("Futbol guruhlari",
           "36 nafar bola 9 nafardan guruhlarga bo‘lindi. Nechta guruh hosil bo‘ldi?",
           ["$36 : 9 = 4$, chunki $9 \\cdot 4 = 36$."],
           "4 ta guruh", 87, "36 nafar bola futbolga qiziqadi."),
    ],
    qs=[
        num("Salima har qatorga 9 tadan gul o‘tqazdi: 27 ta gulsafsar va 18 ta qo‘qongul. Nechta qatorga o‘tqazgan?", "5",
            ["Gullar soni: $27 + 18 = 45$.", "$45 : 9 = 5$ qator."], 87, "U 27 ta gulsafsar va 18 ta qo‘qongulni nechta qatorga"),
        num("Rasmda tasmaning katta bo‘lagi 45 dm, kichik bo‘lagi undan 9 marta kichik. Kichik bo‘lak necha detsimetr?", "5",
            ["$45 : 9 = 5$ dm."], 87, "Tasma necha santimetr ekanini toping.", fig=one(87, 3)),
        num("Rasmdagi tasma 45 dm va 5 dm li bo‘laklardan iborat. Butun tasma necha santimetr?", "500",
            ["$45 + 5 = 50$ dm.", "$1$ dm $= 10$ cm, $50 \\cdot 10 = 500$ cm."], 87, "Tasma necha santimetr ekanini toping.", fig=one(87, 3)),
        num("90 va 9 sonlari bo‘linmasini toping.", "10",
            ["$90 : 9 = 10$."], 88, "90 va 9 sonlari bo‘linmasi;"),
        num("107 va 19 sonlari ayirmasini toping.", "88",
            ["$107 - 19 = 88$."], 88, "107 va 19 sonlari ayirmasi."),
        ch("Jadvalda K 27, O 81, I 36, I 63, T 45, B 90, A 18, N 72, S 54. Har birini 9 ga bo‘ling va javoblarni kamayish tartibida joylashtiring. Pul banknotlarini yig‘ish qanday ataladi?",
           ["BONISTIKA", "BOTANIKA", "NUMIZMATIKA", "BONITSKA"],
           ["K 3, O 9, I 4, I 7, T 5, B 10, A 2, N 8, S 6.", "Kamayish tartibi: 10 B, 9 O, 8 N, 7 I, 6 S, 5 T, 4 I, 3 K, 2 A."], 88,
           "Pul banknotlarini yig‘ish qanday ataladi?", fig=one(88, 1)),
        num("Albomda 152 ta fotosurat. 56 tasi sportchilarniki, bu qo‘shiqchilarnikidan 27 ta ko‘p. Aktyorlarning nechta fotosurati bor?", "67",
            ["Qo‘shiqchilar: $56 - 27 = 29$.", "$56 + 29 = 85$.", "Aktyorlar: $152 - 85 = 67$."], 88,
            "ulardan 56 tasi sportchilarniki, bu qo‘shiqchilarnikidan 27 ta"),
        ch("Marat uzunligi 8 dm, kengligi 5 dm bo‘lgan to‘g‘ri to‘rtburchak chizmoqchi. Uning perimetri va yuzi qancha?",
           ["26 dm va 40 dm²", "13 dm va 40 dm²", "26 dm va 13 dm²", "40 dm va 26 dm²"],
           ["Perimetr: $(8 + 5) \\cdot 2 = 26$ dm.", "Yuz: $8 \\cdot 5 = 40$ dm²."], 88,
           "U uzunligi 8 dm va kengligi 5 dm bo‘lgan rasm chizmoqchi."),
        num("Shahzoda o‘z qo‘g‘irchoqlariga 9 ta, singlisinikiga 2 marta ko‘p ko‘ylakcha tikdi. Hammasi bo‘lib nechta tikkan?", "27",
            ["Singlisiniki: $9 \\cdot 2 = 18$.", "$9 + 18 = 27$."], 88, "Shahzoda hammasi bo‘lib nechta ko‘ylakcha tikkan?"),
        num("Tomonlari 7 cm va 6 cm bo‘lgan to‘g‘ri to‘rtburchakning yuzi necha kvadrat santimetr?", "42",
            ["$7 \\cdot 6 = 42$ cm²."], 88, "Tomonlari 7 cm va 6 cm bo‘lgan to g ri to‘rtburchak yasang."),
    ])


# 113-mavzu ------------------------------------------------------------
lesson(
    "Ko‘paytirish jadvali",
    figures=B.figs(89, 90),
    cards=[
        card("Jadvaldagi manzil",
             "Jadvaldagi har bir katakning manzili bor: avval satr raqami, keyin ustun raqami. Masalan, yashil beshburchakning manzili — (5; 7): 5-satr, 7-ustun.",
             89, "Jadvalda har bir belgining manzili bor.", figs=[one(89, 2)]),
        card("Ko‘paytirish jadvali",
             "Ko‘paytirish jadvalida satr va ustun kesishgan katakda ularning ko‘paytmasi turadi. Masalan, 4-satr va 5-ustun kesishmasida $5 \\cdot 4 = 20$.\n\n"
             "Jadvaldan bo‘lish ham topiladi: 5-ustunda 20 ni topib, satr raqamiga qaraymiz — $20 : 5 = 4$.",
             90, "Yodda saqlash qulay bo‘lishi uchun ko‘paytirish jadvali quyidagi ko‘rinishda yoziladi:",
             figs=[one(90, 1), one(90, 2)]),
    ],
    examples=[
        ex("Jadvaldan bo‘lish",
           "Ko‘paytirish jadvali yordamida $56 : 7$ ni toping.",
           ["7-ustundan 56 ni topamiz.", "56 soni 8-satrda turibdi: $7 \\cdot 8 = 56$.", "Demak, $56 : 7 = 8$."],
           "8", 90, "Ko‘paytirish jadvali yordamida hisoblang:"),
    ],
    qs=[
        num("Rasmdagi 4×4 sehrli kvadratda har bir satr va ustun yig‘indisi 110. Uchinchi satr: 35, 21, ?, 32. Bo‘sh katakka qaysi son yoziladi?", "22",
            ["$35 + 21 + 32 = 88$.", "$110 - 88 = 22$."], 89, "Jadval, qator, ustun.", fig=one(89, 1)),
        num("Rasmdagi sehrli kvadratda (yig‘indi 110) uchinchi ustun: 29, ?, 22, 25. Bo‘sh katakka qaysi son yoziladi?", "34",
            ["$29 + 22 + 25 = 76$.", "$110 - 76 = 34$."], 89, "Jadval, qator, ustun.", fig=one(89, 1)),
        ch("Rasmdagi jadvalda (2; 1) manzilda qaysi belgi turibdi?", ["Tomchi", "Uchburchak", "Quyosh", "Kitob"],
           ["2-satr va 1-ustun kesishmasida tomchi bor."], 89, "Jadvalda har bir belgining manzili bor.", fig=one(89, 2)),
        ch("Rasmdagi jadvalda kitobning manzili qanday?", ["(5; 4)", "(4; 5)", "(6; 2)", "(7; 3)"],
           ["Kitob 5-satr va 4-ustunda turibdi: (5; 4)."], 89, "Jadvalda har bir belgining manzili bor.", fig=one(89, 2)),
        num("Rasmdagi jadvalning qaysi satrida birorta ham belgi yo‘q?", "4",
            ["1, 2, 3, 5, 6, 7-satrlarda belgilar bor.", "4-satr bo‘sh."], 89, "birorta ham belgi yo‘q?", fig=one(89, 2)),
        num("Ko‘p qavatli uyda 6 ta yo‘lak, har bir yo‘lakda 8 tadan xonadon bor. Uyda nechta xonadon bor?", "48",
            ["$8 \\cdot 6 = 48$."], 89, "Ko‘p qavatli uyda 6 ta yo‘lak va har bir yo‘lakda 8 tadan xonadon bor."),
        num("Hamid 5 ming so‘mlik 6 ta kupyur oldi. U necha ming so‘m oldi?", "30",
            ["$5 \\cdot 6 = 30$."], 89, "Hamid 5 ming so‘mlik 6 ta kupyur oldi."),
        num("Tumanda 83 ta 5 qavatli uy, 9 qavatli uylar esa 18 ta kam qurildi. Hammasi bo‘lib nechta uy qurilgan?", "148",
            ["9 qavatli: $83 - 18 = 65$.", "Hammasi: $83 + 65 = 148$."], 90, "Bu tumanda hammasi bo‘lib nechta uy qurilgan?"),
        ch("Ko‘paytirish jadvali yordamida hisoblang: $42 : 6$ va $81 : 9$.", ["7 va 9", "6 va 9", "7 va 8", "8 va 9"],
           ["$6 \\cdot 7 = 42$, demak $42 : 6 = 7$.", "$9 \\cdot 9 = 81$, demak $81 : 9 = 9$."], 90, "Ko‘paytirish jadvali yordamida hisoblang:"),
        num("Tomonlari 7 cm va 5 cm bo‘lgan to‘g‘ri to‘rtburchakning perimetri necha santimetr?", "24",
            ["$(7 + 5) \\cdot 2 = 24$ cm."], 90, "tomonlari 7 cm va 5 cm bo‘lgan to‘g‘ri to‘rtburchak yasang."),
    ])

# 114-mavzu ------------------------------------------------------------
lesson(
    "Bo‘lish bilan ko‘paytirish orasidagi bog‘lanish",
    figures=B.figs(91, 92),
    cards=[
        card("Teskari operatsiyalar",
             "Ko‘paytirish va bo‘lish — bir-biriga teskari operatsiyalar. Qo‘shish va ayirish ham shunday.\n\n"
             "$7 \\cdot 8 = 56$ bo‘lsa, $56 : 8 = 7$ va $56 : 7 = 8$.\n\n"
             "$76 + 43 = 119$ bo‘lsa, $119 - 76 = 43$ va $119 - 43 = 76$.",
             91, "Ko‘paytirish va bo‘lish - bir-biriga teskari operatsiyalar.", figs=[one(91, 2)]),
        card("Yuqoridan ko‘rinish",
             "Kublardan yasalgan shaklga tepadan qarang. Oltita tasvirdan qaysi biri shaklning yuqoridan ko‘rinishiga mos keladi?",
             91, "Bo‘lish, ko‘paytirish, teskari operatsiyalar", figs=[one(91, 1)]),
        card("Chiqindilar qancha vaqtda chiriydi",
             "Diagrammada chiqindilarning chirish muddati ko‘rsatilgan: oziq-ovqat qoldiqlari 1–6 haftada, qog‘oz 1–3 oyda, mato 1–3 yilda, rezina etik 50–80 yilda, "
             "temir idish 50–100 yilda, batareyalar 100 yilda, plastik shisha 450 yilda chiriydi. Tabiatni asrash uchun chiqindini to‘g‘ri tashlang.",
             92, "Diagrammani o‘rganib chiqing.", figs=[one(92, 2)]),
    ],
    examples=[
        ex("Noma’lum bo‘linuvchi",
           "$x : 9 = 8$ bo‘lsa, $x$ ni toping.",
           ["Bo‘linuvchi = bo‘linma · bo‘luvchi.", "$x = 8 \\cdot 9 = 72$.", "Tekshiramiz: $72 : 9 = 8$."],
           "72", 91, "Noma‘lum kattaliklarni toping."),
    ],
    qs=[
        num("$76 + 43 = 119$. Shunga ko‘ra $119 - 76$ nechaga teng?", "43",
            ["Ayirish qo‘shishga teskari: $119 - 76 = 43$."], 91, "To‘g‘ri va teskari operatsiyalarni matematik tilda yozing."),
        ch("Rasmdagi sxemada 19 ga 18 qo‘shildi. Natija nechaga teng va orqaga qaytish uchun qaysi amal kerak?",
           ["37; 18 ni ayirish", "37; 18 ni qo‘shish", "1; 18 ni ayirish", "37; 19 ni ayirish"],
           ["$19 + 18 = 37$.", "Qo‘shishga teskari amal — ayirish: $37 - 18 = 19$."], 91,
           "To‘g‘ri va teskari operatsiyalarni matematik tilda yozing.", fig=one(91, 2)),
        ch("Rasmdagi sxemada 9 ni 8 ga ko‘paytirdik. Natija nechaga teng va orqaga qaytish uchun qaysi amal kerak?",
           ["72; 8 ga bo‘lish", "72; 8 ga ko‘paytirish", "17; 8 ni ayirish", "72; 9 ga ko‘paytirish"],
           ["$9 \\cdot 8 = 72$.", "Ko‘paytirishga teskari amal — bo‘lish: $72 : 8 = 9$."], 91,
           "To‘g‘ri va teskari operatsiyalarni matematik tilda yozing.", fig=one(91, 2)),
        num("Noma’lumni toping: $m : 6 = 5$.", "30",
            ["$m = 5 \\cdot 6 = 30$."], 91, "Noma‘lum kattaliklarni toping."),
        num("Noma’lumni toping: $z \\cdot 9 = 54$.", "6",
            ["Ko‘paytuvchi = ko‘paytma : ikkinchi ko‘paytuvchi.", "$z = 54 : 9 = 6$."], 91, "Noma‘lum kattaliklarni toping."),
        num("Rasmdagi birinchi to‘g‘ri to‘rtburchakning tomonlari 8 cm va 3 cm. Uning yuzi necha kvadrat santimetr?", "24",
            ["$8 \\cdot 3 = 24$ cm²."], 92, "Noma‘lum kattalikni toping.", fig=one(92, 1)),
        num("Rasmdagi ikkinchi to‘g‘ri to‘rtburchakning yuzi 45 dm², bir tomoni 5 dm. Ikkinchi tomoni necha detsimetr?", "9",
            ["$45 : 5 = 9$ dm, chunki $9 \\cdot 5 = 45$."], 92, "Noma‘lum kattalikni toping.", fig=one(92, 1)),
        num("Rasmdagi uchinchi to‘g‘ri to‘rtburchakning yuzi 28 m², bir tomoni 7 m. Ikkinchi tomoni necha metr?", "4",
            ["$28 : 7 = 4$ m."], 92, "Noma‘lum kattalikni toping.", fig=one(92, 1)),
        num("Birinchi ko‘paytuvchi 6, ko‘paytma 54. Ikkinchi ko‘paytuvchi nechaga teng?", "9",
            ["$54 : 6 = 9$."], 92, "Birinchi ko‘paytuvchi 6, ko‘paytma 54."),
        num("Son 8 ga bo‘linganda bo‘linmada 7 hosil bo‘ldi. Bo‘linuvchi nechaga teng?", "56",
            ["$7 \\cdot 8 = 56$."], 92, "8 ga bo‘lgandan keyin bo‘linmada 7 hosil bo‘ladi."),
    ])


# 115-mavzu ------------------------------------------------------------
lesson(
    "Bo‘luvchilar va karralilar",
    figures=B.figs(93, 94),
    cards=[
        card("Bo‘luvchilar va karralilar",
             "Agar $a : b = c$ bo‘lsa, $a$ soni — $b$ sonining karralisi, $b$ soni — $a$ sonining bo‘luvchisi.\n\n"
             "Masalan, $45 : 9 = 5$: 45 soni 9 ga karrali, 9 soni 45 ning bo‘luvchisi.",
             93, "a soni - b sonining karralisi."),
        card("Teng guruhlar",
             "8 nafar raqqosa qizni teng guruhlarga bo‘lish mumkin: 1 tadan, 2 tadan, 4 tadan yoki 8 tadan. Bular 8 ning bo‘luvchilari.",
             93, "Har bir guruhda necha nafar qiz bo‘lishi mumkin?", figs=[one(93, 2)]),
    ],
    examples=[
        ex("Tengliklar",
           "9, 5 va 45 sonlaridan 4 ta tenglik tuzing.",
           ["$9 \\cdot 5 = 45$, $5 \\cdot 9 = 45$.", "$45 : 9 = 5$, $45 : 5 = 9$.", "45 — 9 va 5 ning karralisi; 9 va 5 — 45 ning bo‘luvchilari."],
           "$9 \\cdot 5 = 45$, $5 \\cdot 9 = 45$, $45 : 9 = 5$, $45 : 5 = 9$", 93, "9, 5 va 45 sonlaridan foydalanib, 4 ta tenglik yozing."),
    ],
    qs=[
        num("Rasmdagi piramidada har bir katakdagi son ostidagi ikki katak sonlari yig‘indisiga teng (chapdagi namunadagi kabi: $4 + 7 = 11$). Eng yuqorida 56, ikkinchi qatorda ? va 9. Bo‘sh katakda qaysi son?", "47",
            ["$56 = ? + 9$.", "$56 - 9 = 47$."], 93, "Bo‘sh kataklarni to‘ldiring.", fig=one(93, 1)),
        num("Rasmdagi piramidada ikkinchi qator: 47 va 9, pastki qator: ?, 1, ?. Pastki chap katakda qaysi son?", "46",
            ["$47 = ? + 1$.", "$47 - 1 = 46$."], 93, "Bo‘sh kataklarni to‘ldiring.", fig=one(93, 1)),
        ch("28, 45, 35, 64, 56, 49, 29, 14, 17, 42 sonlaridan qaysilari 7 ga bo‘linadi?",
           ["28, 35, 56, 49, 14, 42", "28, 45, 35, 56, 49, 14", "35, 64, 56, 49, 17, 42", "28, 35, 56, 29, 14, 42"],
           ["$28 = 7 \\cdot 4$, $35 = 7 \\cdot 5$, $56 = 7 \\cdot 8$, $49 = 7 \\cdot 7$, $14 = 7 \\cdot 2$, $42 = 7 \\cdot 6$.",
            "45, 64, 29, 17 sonlari 7 ga bo‘linmaydi."], 93, "sonlar qatoridan 7 ga bo‘linadigan sonlarni"),
        ch("2, 5, 6, 7, 3, 4, 9, 8 sonlaridan qaysilari 24 ning bo‘luvchilari?",
           ["2, 6, 3, 4, 8", "2, 5, 6, 3, 4", "2, 6, 7, 4, 8", "3, 4, 6, 8, 9"],
           ["$24 : 2 = 12$, $24 : 3 = 8$, $24 : 4 = 6$, $24 : 6 = 4$, $24 : 8 = 3$.", "24 soni 5, 7 va 9 ga bo‘linmaydi."], 93,
           "24 soni bo‘linadigan sonlarni ko‘chirib yozing."),
        ch("Mahmud “64 soni 7 ga karrali” deydi, Laziz “6 soni 42 ning bo‘luvchisi” deydi. Qaysi biri nohaq?",
           ["Mahmud", "Laziz", "Ikkalasi ham haq", "Ikkalasi ham nohaq"],
           ["$7 \\cdot 9 = 63$, $7 \\cdot 10 = 70$ — 64 soni 7 ga bo‘linmaydi.", "$42 : 6 = 7$ — Laziz haq."], 93, "Ulardan qaysi biri nohaq?"),
        num("Azimning soni 10 dan kichik hamda 2 ga ham, 3 ga ham karrali. Bu qaysi son?", "6",
            ["2 ga karralilar: 2, 4, 6, 8.", "Ulardan 3 ga ham karralisi — 6."], 94, "Azim: U 10 dan kichik hamda 2 va 3 ga karrali."),
        num("Suxrobning soni ikki xonali, 9 ga karrali va birinchi raqami 6. Bu qaysi son?", "63",
            ["9 ga karrali ikki xonali sonlar: 18, 27, 36, 45, 54, 63, 72, 81, 90.", "Birinchi raqami 6 — 63."], 94,
            "Suxrob: U ikki xonali va 9 ga karrali, uning birinchi raqami 6."),
        num("Sumalak retseptida 1 kg bug‘doyga 4 kg un qo‘shiladi. 8 kg bug‘doyga necha kilogramm un kerak?", "32",
            ["$4 \\cdot 8 = 32$ kg."], 94, "8 kg bug‘doyga qancha un kerak boladi?"),
        num("Sotuvchi 28 ta taqinchoq, 9 ta kam haykalcha, taqinchoq va haykalchalar birgalikda qancha bo‘lsa, shuncha do‘ppi sotdi. Hammasi bo‘lib nechta buyum sotgan?", "94",
            ["Haykalchalar: $28 - 9 = 19$.", "Do‘ppilar: $28 + 19 = 47$.", "Hammasi: $28 + 19 + 47 = 94$."], 94,
            "Sotuvchi hammasi bo‘lib nechta buyum sotgan?", fig=one(94, 1)),
        ch("12, 63, 45, 21, 28, 27, 36, 72 sonlaridan qaysilari 9 ga karrali?",
           ["63, 45, 27, 36, 72", "12, 63, 45, 27, 36", "63, 45, 21, 36, 72", "45, 27, 28, 36, 72"],
           ["$63 = 9 \\cdot 7$, $45 = 9 \\cdot 5$, $27 = 9 \\cdot 3$, $36 = 9 \\cdot 4$, $72 = 9 \\cdot 8$.", "12, 21, 28 sonlari 9 ga bo‘linmaydi."], 94,
           "9 ga karrali sonlarni;"),
    ])

# 116-mavzu ------------------------------------------------------------
lesson(
    "Masalalar yechish (ko‘paytirish jadvali)",
    figures=B.figs(95, 96),
    cards=[
        card("Dam olish turlari so‘rovi",
             "Diagrammada har bir ustundagi belgilar soni shu dam olish turini tanlagan bolalar soniga teng: tog‘ sayohati 9, kitob o‘qish 8, suzish 6, tabiat qo‘ynida dam olish 7, kompyuter 4.",
             96, "Savollarga diagramma bo‘yicha javob bering.", figs=[one(96, 1)]),
        card("Yuz va tomonlar",
             "To‘g‘ri to‘rtburchakning yuzi = bo‘yi · eni. Yuz va bir tomon ma’lum bo‘lsa, ikkinchi tomonni bo‘lish bilan topamiz: "
             "ikkinchi tomon = yuz : ma’lum tomon. Masalan, tomonlari 9 cm va 6 cm bo‘lsa, yuzi $9 \\cdot 6 = 54$ cm².",
             95, "Noma‘lum kattalikni toping."),
    ],
    examples=[
        ex("Kabinalar",
           "36 nafar sinfdosh tomosha halqasiga keldi. Bitta kabinaga 4 kishi o‘tiradi. Ular nechta kabinani band qiladi?",
           ["$36 : 4 = 9$, chunki $4 \\cdot 9 = 36$."],
           "9 ta kabina", 95, "Agar bitta kabinaga 4 kishi o‘tirsa"),
    ],
    qs=[
        num("Rasmdagi sehrli kvadratda har bir satr, ustun va diagonal yig‘indisi 12. Yuqori satr: 5, ?, 7. Bo‘sh katakda qaysi son?", "0",
            ["$5 + 7 = 12$.", "$12 - 12 = 0$."], 95, "Sehrli kvadratni to‘ldiring.", fig=one(95, 1)),
        num("Rasmdagi sehrli kvadratda (yig‘indi 12) chap ustun: 5, 6, ?; pastki satr: ?, 8, ?. Markaziy katakda qaysi son?", "4",
            ["Chap ustun: $12 - 5 - 6 = 1$.", "Pastki satr: $12 - 1 - 8 = 3$.", "O‘ng ustun: $12 - 7 - 3 = 2$.", "O‘rta satr: $12 - 6 - 2 = 4$."], 95,
            "Sehrli kvadratni to‘ldiring.", fig=one(95, 1)),
        num("2 ta avtobusning har biriga 34 kishidan o‘tirishdi. Guruhda necha kishi bo‘lgan?", "68",
            ["$34 \\cdot 2 = 68$."], 95, "Har bir avtobusga 34 kishidan o‘tirishdi."),
        num("Bitta attraksion 3 ming so‘m. Laziz 8 ta attraksionga necha ming so‘m sarflagan?", "24",
            ["$3 \\cdot 8 = 24$."], 95, "Laziz 8 ta attraksionga tushishga qancha pul sarflagan?"),
        num("$x$ ning qiymatini toping: $36 : x = 9$.", "4",
            ["Bo‘luvchi = bo‘linuvchi : bo‘linma.", "$x = 36 : 9 = 4$."], 95, "x ning tengliklar to‘g‘ri bo‘ladigan qiymatlarini tanlang."),
        num("Rasmdagi ikkinchi to‘g‘ri to‘rtburchakning yuzi 48 dm², bir tomoni 6 dm. Ikkinchi tomoni necha detsimetr?", "8",
            ["$48 : 6 = 8$ dm."], 95, "Noma‘lum kattalikni toping.", fig=one(95, 2)),
        num("Rasmdagi diagramma bo‘yicha eng mashhur dam olish turini necha nafar bola tanlagan?", "9",
            ["Eng baland ustun — tog‘ sayohati: 9 ta belgi."], 96, "Eng mashhur dam olish turi qaysi?", fig=one(96, 1)),
        num("Rasmdagi diagramma bo‘yicha so‘rovda necha nafar bola ishtirok etgan?", "34",
            ["Ustunlar: 9, 8, 6, 7, 4.", "$9 + 8 + 6 + 7 + 4 = 34$."], 96, "Necha nafar bola so‘rovda ishtirok etgan?", fig=one(96, 1)),
        ch("Hisoblang: N $78 - 8 \cdot 6$, B $9 \cdot 9 - 56$, E $4 \cdot 4 + 11$, K $84 - 7 \cdot 8$, I $7 \cdot 7 - 20$. Qaysi harfning qiymati eng kichik?",
           ["B (25)", "E (27)", "K (28)", "N (30)"],
           ["N: $78 - 48 = 30$. B: $81 - 56 = 25$. E: $16 + 11 = 27$.", "K: $84 - 56 = 28$. I: $49 - 20 = 29$.", "Eng kichigi — B: 25."],
           96, "Hisoblang, sonlarni o‘sib borish tartibida joylashtiring."),
        ch("Rasmdagi jadvalda har bir o‘yinni o‘z anjomi (to‘pi yoki shaybasi) bilan juftlang va kesishgan kataklardagi harflarni o‘yinlar tartibida (futbol, voleybol, tennis, basketbol, regbi, xokkey) o‘qing. Qaysi so‘z chiqadi?",
           ["HORDIQ", "HOVLIQ", "DORIQ", "QIRDOH"],
           ["Futbol — futbol to‘pi: H. Voleybol — voleybol to‘pi: O. Tennis — tennis to‘pi: R.",
            "Basketbol — basketbol to‘pi: D. Regbi — regbi to‘pi: I. Xokkey — shayba: Q."], 96,
           "Ustunlar va satrlar kesishgan kataklarda yotgan harflardan so‘z tuzing.", fig=one(96, 2)),
    ])

finish()
