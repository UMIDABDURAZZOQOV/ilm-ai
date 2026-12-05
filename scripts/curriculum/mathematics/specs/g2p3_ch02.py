"""Matematika 2-sinf, 3-qism: ko‘paytirish va bo‘lish — kitobdagi 85-104-mavzular va yakuniy dars, 14-darsdan boshlab. PDF 31-71."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 3)
one = B.one

start("math-uz-g2-p3", 2, "Ko‘paytirish va bo‘lish",
      "grade2/g2p3-ch02-kopaytirish-bolish.json", first=14)

# 85-mavzu -------------------------------------------------------------
lesson(
    "Ko‘paytirish tushunchasi",
    figures=B.figs(31, 32),
    cards=[
        card("Ko‘paytirish",
             "Bir xil qo‘shiluvchilar yig‘indisi uchun qisqa yozuv o‘ylab topilgan:\n\n"
             "$5 + 5 + 5 + 5 + 5 + 5 = 5 \\cdot 6$\n\n"
             "Bu amal ko‘paytirish deb ataladi. Bunday deyish mumkin: “5 ni 6 ga ko‘paytirish”.",
             31, "Bu yangi amal ko‘paytirish deb ataladi."),
        card("Guruhlab sanash",
             "Doiralarni beshtadan guruhlab sanaymiz: $5 + 5 + 5 + 5 = 5 \\cdot 4 = 20$.\n\n"
             "Kubiklarni o‘ntadan guruhlab sanaymiz: $10 + 10 + 10 = 10 \\cdot 3 = 30$.",
             31, "Doiralarni beshtadan guruhlab sanang.", figs=[one(31, 2), one(31, 3)]),
        card("Yuqoridan ko‘rinish",
             "Fazoviy shaklga tepadan qarang: qaysi rangli qismlar ko‘rinadi? Oltita tasvirdan mosini tanlang.",
             31, "Shaklning yuqoridan ko‘rinishini toping.", figs=[one(31, 1)]),
    ],
    examples=[
        ex("To‘rtta sinf",
           "Har bir sinfda 35 nafardan o‘quvchi o‘qiydi. To‘rtta sinfda hammasi bo‘lib necha nafar o‘quvchi o‘qiydi?",
           ["$35 + 35 + 35 + 35$ — bir xil qo‘shiluvchilar.", "Qisqa yozuv: $35 \\cdot 4$.", "$35 + 35 + 35 + 35 = 140$."],
           "140 nafar", 31, "Har bir sinfda 35 nafardan o‘quvchi o‘qiydi."),
        ex("Ko‘paytmani yig‘indi bilan almashtirish",
           "$7 \\cdot 5$ ni yig‘indi ko‘rinishida yozing va hisoblang.",
           ["$7 \\cdot 5$ — 7 ni 5 marta qo‘shish.", "$7 + 7 + 7 + 7 + 7 = 35$."],
           "35", 32, "Sonlar yig‘indisi ko‘rinishida yozing"),
    ],
    qs=[
        num("Doiralar beshtadan 4 guruhga ajratilgan. Hammasi bo‘lib nechta doira?", "20",
            ["$5 + 5 + 5 + 5 = 5 \\cdot 4 = 20$."], 31, "Doiralarni beshtadan guruhlab sanang.", fig=one(31, 2)),
        num("Kubiklar o‘ntadan 3 ta qatorga terilgan. Hammasi bo‘lib nechta kubik?", "30",
            ["$10 + 10 + 10 = 10 \\cdot 3 = 30$."], 31, "Kubiklarni o‘ntadan guruhlab sanang.", fig=one(31, 3)),
        ch("$7 + 7 + 7$ yig‘indini ko‘paytirish yordamida yozing.", ["$7 \\cdot 3$", "$3 \\cdot 3$", "$7 + 3$", "$7 \\cdot 7$"],
           ["7 soni 3 marta qo‘shilgan.", "$7 + 7 + 7 = 7 \\cdot 3$."], 31, "Ko‘paytirish yordamida yozing va hisoblang."),
        num("$20 + 20 + 20 + 20 + 20$ ni ko‘paytirish yordamida yozing va hisoblang.", "100",
            ["20 soni 5 marta: $20 \\cdot 5$.", "$20 + 20 + 20 + 20 + 20 = 100$."], 31, "Ko‘paytirish yordamida yozing va hisoblang."),
        ch("$x + x + x + x + x + x$ ni qisqaroq ko‘rinishda yozing.", ["$x \\cdot 6$", "$x + 6$", "$x \\cdot 5$", "$6 + x$"],
           ["$x$ soni 6 marta qo‘shilgan.", "Qisqa yozuv: $x \\cdot 6$."], 31, "Qisqaroq ko‘rinishda yozing."),
        num("$100 \\cdot 7$ ko‘paytmani yig‘indi bilan almashtiring va hisoblang.", "700",
            ["$100 \\cdot 7 = 100 + 100 + 100 + 100 + 100 + 100 + 100$.", "Natija: $700$."], 32,
            "Ko‘paytmani yig‘indi bilan almashtiring va hisoblang."),
        ch("Taqqoslang: $30 + 30 + 30$ va $40 \\cdot 3$.",
           ["$30 + 30 + 30 < 40 \\cdot 3$", "$30 + 30 + 30 > 40 \\cdot 3$", "$30 + 30 + 30 = 40 \\cdot 3$"],
           ["$30 + 30 + 30 = 30 \\cdot 3$.", "Ikkala ifodada ham 3 marta qo‘shiladi, lekin 30 soni 40 dan kichik."], 32,
           "Taqqoslang, o‘z javobingizni tushuntiring."),
        ch("Taqqoslang: $19 + 19 + 19$ va $19 \\cdot 4$.",
           ["$19 + 19 + 19 < 19 \\cdot 4$", "$19 + 19 + 19 > 19 \\cdot 4$", "$19 + 19 + 19 = 19 \\cdot 4$"],
           ["$19 + 19 + 19 = 19 \\cdot 3$.", "19 ni 3 marta olish 4 marta olishdan kam."], 32,
           "Taqqoslang, o‘z javobingizni tushuntiring."),
        num("Jadval bo‘yicha maktabda hammasi bo‘lib necha nafar o‘qituvchi ishlaydi?", "102",
            ["Matematika va informatika: $10$ nafar.", "Ona tili va adabiyot: $10 + 22 = 32$ nafar.",
             "Tarix va tarbiya: $32 - 18 = 14$ nafar.", "Boshqa fanlar — qavsdagi ikki fan qancha bo‘lsa, shuncha: $32 + 14 = 46$ nafar.",
             "Jami: $10 + 32 + 14 + 46 = 102$ nafar."], 32, "Jadval bo‘yicha maktabda hammasi bo‘lib necha nafar", fig=one(32, 1)),
        num("Ijtimoiy to‘garaklarga 365 nafar, texnik to‘garakka 78 nafar kam o‘quvchi qatnaydi. Uchala to‘garakka 920 nafar qatnasa, ijodiy to‘garakka necha nafar qatnaydi?", "268",
            ["Texnik: $365 - 78 = 287$ nafar.", "Ikkalasi: $365 + 287 = 652$ nafar.", "Ijodiy: $920 - 652 = 268$ nafar."], 32,
            "Ijodiy to‘garakka necha nafar o‘quvchi qatnaydi?"),
    ])

# 86-mavzu -------------------------------------------------------------
lesson(
    "To‘g‘ri to‘rtburchakning yuzi",
    figures=B.figs(33, 34),
    cards=[
        card("To‘g‘ri to‘rtburchakning yuzi",
             "To‘g‘ri to‘rtburchakning yuzini topish uchun uning bo‘yini eniga ko‘paytirish kerak.\n\n"
             "To‘g‘ri to‘rtburchakning yuzi $S$ harfi bilan belgilanadi:\n\n$S = a \\cdot b$",
             33, "To‘g‘ri to‘rtburchakning yuzini topish uchun uning bo‘yini eniga ko‘paytirish kerak.", figs=[one(33, 5)]),
        card("Kub yoyilmasi",
             "Kubning yoyilmasiga qarang. A, B, C, D kublaridan qaysi biri shu yoyilmadan yasalishini o‘ylab ko‘ring.",
             33, "Kvadrat, yuz o‘lchovi, bo‘yi, eni.", figs=[one(33, 1)]),
        card("Qadimiy o‘yinlar",
             "“Klassik”, “Xochchalar-nolchalar” va “15” o‘yinlarining maydoni to‘g‘ri to‘rtburchak yoki kvadrat shaklida. "
             "Ularning yuzini ham bo‘yini eniga ko‘paytirib topamiz.",
             34, "Lola bilan Malika qadimiy o‘yinlar o‘ynashdi.", figs=[one(34, 1)]),
    ],
    examples=[
        ex("5 cm va 6 cm",
           "Tomonlari 5 cm va 6 cm bo‘lgan to‘g‘ri to‘rtburchakning yuzini hisoblang.",
           ["$S = a \\cdot b$.", "$S = 6 \\cdot 5 = 6 + 6 + 6 + 6 + 6 = 30\\ \\text{cm}^2$."],
           "30 cm²", 33, "Tomonlari 5 cm va 6 cm bo‘lgan to‘g‘ri to‘rtburchak yasang."),
        ex("Zarg‘aldoq to‘g‘ri to‘rtburchak",
           "To‘rt qator, har qatorda 3 tadan katak. Yuzi nechta katak?",
           ["$3 + 3 + 3 + 3 = 3 \\cdot 4$.", "$3 \\cdot 4 = 12$ katak."],
           "12 katak", 33, "yuzlarini hisoblash uchun ifodalar tuzing."),
    ],
    qs=[
        num("Maydon tomonlari 1 m bo‘lgan kvadratlarga bo‘lingan (rasmda). $5 + 5 + 5$ ifoda yordamida maydonning yuzini toping. Necha $\\text{m}^2$?", "15",
            ["Bo‘yi 5 m, eni 3 m.", "$5 + 5 + 5 = 5 \\cdot 3 = 15\\ \\text{m}^2$."], 33, "Bu maydonning bo‘yi va eni qanday?", fig=one(33, 2)),
        num("Sariq to‘g‘ri to‘rtburchakning yuzi nechta katak? ($6 + 6 + 6 + 6$)", "24",
            ["4 qator, har birida 6 ta katak.", "$6 \\cdot 4 = 24$."], 33, "yuzlarini hisoblash uchun ifodalar tuzing.", fig=one(33, 3)),
        ch("Yashil to‘g‘ri to‘rtburchakning yuzi uchun qisqa ifoda qaysi?", ["$5 \\cdot 4$", "$4 + 5$", "$5 \\cdot 5$", "$6 \\cdot 4$"],
           ["4 qator, har birida 5 ta katak.", "$5 + 5 + 5 + 5 = 5 \\cdot 4 = 20$."], 33, "yuzlarini hisoblash uchun ifodalar tuzing.", fig=one(33, 3)),
        num("Ko‘k to‘g‘ri to‘rtburchakning yuzi nechta katak?", "10",
            ["2 qator, har birida 5 ta katak.", "$5 \\cdot 2 = 10$."], 33, "yuzlarini hisoblash uchun ifodalar tuzing.", fig=one(33, 4)),
        num("Bo‘yi 5 cm va eni 2 cm bo‘lgan to‘g‘ri to‘rtburchakning yuzi necha $\\text{cm}^2$?", "10",
            ["$S = 5 \\cdot 2 = 10\\ \\text{cm}^2$."], 34, "Ular bo‘yi 5 cm va eni 2 cm bo‘lgan"),
        num("“Xochchalar-nolchalar” uchun tomoni 3 cm bo‘lgan kvadrat chizildi. Uning yuzi necha $\\text{cm}^2$?", "9",
            ["Kvadratning bo‘yi ham, eni ham 3 cm.", "$S = 3 \\cdot 3 = 9\\ \\text{cm}^2$."], 34, "tomoni 3 cm bo‘lgan kvadrat chizishdi."),
        num("“15” o‘yini uchun kvadrat ramkaning tomoni 4 dm. Ramkaning yuzi necha $\\text{dm}^2$?", "16",
            ["$S = 4 \\cdot 4 = 4 + 4 + 4 + 4 = 16\\ \\text{dm}^2$."], 34, "Ramkaning tomonlari uzunligi 4 dm."),
        num("Bo‘yi 10 cm va eni 4 cm bo‘lgan to‘g‘ri to‘rtburchakning yuzi necha $\\text{cm}^2$?", "40",
            ["$S = 10 \\cdot 4 = 10 + 10 + 10 + 10 = 40\\ \\text{cm}^2$."], 34, "Berilgan o‘lchamlar bo‘yicha to‘g‘ri", fig=one(34, 3)),
        ch("Misollarni yeching va javoblarni katakchalardagi sonlar tartibida joylang. Tanlov qanday ataladi?\n\n"
           "A $718 + (180 - 53)$, O $365 + (192 + 283)$, I $205 + 87 + 229$, V $805 - 375 + 193$, "
           "K $(655 - 147) - 226$, N $918 - (800 - 68)$, R $662 - (98 + 91)$, T $(600 - 79) - (285 + 146)$",
           ["VIKTORINA", "VITRINA", "KARTINA", "OLIMPIADA"],
           ["A $= 845$, O $= 840$, I $= 521$, V $= 623$, K $= 282$, N $= 186$, R $= 473$, T $= 90$.",
            "623 521 282 90 840 473 521 186 845 → V I K T O R I N A."], 34, "tanlovning qanday atalishini aniqlang.", fig=one(34, 2)),
        num("Matematika olimpiadasida 312 kishi qatnashdi, bu rus tili olimpiadasidagidan 187 kishi ko‘p. O‘qish olimpiadasida ikkalasida birgalikda qancha bo‘lsa, shuncha kishi qatnashdi. O‘qish olimpiadasida necha kishi qatnashgan?", "437",
            ["Rus tili: $312 - 187 = 125$ kishi.", "O‘qish: $312 + 125 = 437$ kishi."], 34, "O‘qish olimpiadasida necha kishi qatnashgan?"),
    ])

# 87-mavzu -------------------------------------------------------------
lesson(
    "Ko‘paytirish komponentlari",
    figures=B.figs(35, 36),
    cards=[
        card("Ko‘paytirish komponentlari",
             "$2 \\cdot 4 = 8$\n\n2 va 4 — ko‘paytuvchilar, 8 — ko‘paytma.\n\n$2 \\cdot 4$ ifoda ham ko‘paytma deb ataladi.",
             35, "ifoda ham ko‘paytma deb ataladi."),
        card("n marta olingan son",
             "Bir xil son necha marta olinsa, shu songa ko‘paytiriladi:\n\n"
             "$5 + 5 + \\dots + 5$ (20 marta) $= 5 \\cdot 20$\n\n$c + c + \\dots + c$ ($n$ marta) $= c \\cdot n$",
             35, "Ko‘paytirish bilan almashtiring."),
    ],
    examples=[
        ex("Nafaqaxo‘rlarni ziyorat",
           "Uch nafar nafaqaxo‘rning har birining uyiga 4 kishidan iborat guruh borib keldi. Hammasi bo‘lib necha kishi ziyorat qildi?",
           ["$4 + 4 + 4 = 4 \\cdot 3$.", "$4 \\cdot 3 = 12$ kishi."],
           "12 kishi", 35, "Sinf o‘quvchilariga uch nafar nafaqaxo‘rni ziyorat qilib"),
        ex("Qo‘shishni ko‘paytirish bilan almashtirish",
           "$120 + 120 + 120 + 120$ ni ko‘paytirish bilan almashtiring va hisoblang.",
           ["120 soni 4 marta: $120 \\cdot 4$.", "$120 + 120 = 240$, $240 + 240 = 480$."],
           "480", 36, "Qo‘shishni ko‘paytirish bilan almashtiring."),
    ],
    qs=[
        ch("$2 \\cdot 4 = 8$ tenglikda 8 soni qanday ataladi?", ["ko‘paytma", "ko‘paytuvchi", "yig‘indi", "qo‘shiluvchi"],
           ["Ko‘paytiriladigan sonlar — ko‘paytuvchilar.", "Natija — ko‘paytma."], 35, "Ko‘paytirish komponentlari ko‘paytuvchi"),
        ch("$3 + 3 + 3 + 3 + 3$ ni ko‘paytirish yordamida yozing.", ["$3 \\cdot 5$", "$5 \\cdot 5$", "$3 + 5$", "$3 \\cdot 3$"],
           ["3 soni 5 marta qo‘shilgan.", "$3 \\cdot 5$."], 35, "Ko‘paytirish yordamida yozing. 3 + 3"),
        num("6 soni 8 marta olindi. Ko‘paytmani hisoblang.", "48",
            ["$6 \\cdot 8 = 6 + 6 + 6 + 6 + 6 + 6 + 6 + 6$.", "$= 48$."], 35, "6 soni 8 marta olindi."),
        ch("$c + c + c + \\dots + c$ ($n$ marta) ni ko‘paytirish bilan almashtiring.", ["$c \\cdot n$", "$c + n$", "$n \\cdot n$", "$c \\cdot c$"],
           ["$c$ soni $n$ marta qo‘shilgan.", "$c \\cdot n$."], 35, "Ko‘paytirish bilan almashtiring."),
        ch("Sonlar qonuniyatini toping. Yuqorida: 2, 5, 9, 14, ?. Pastda: 4, 8, 13, 19, ?. So‘roq o‘rnidagi sonlar qaysi?",
           ["20 va 26", "19 va 25", "20 va 25", "18 va 24"],
           ["Yuqorida: $+3, +4, +5$, keyingisi $+6$: $14 + 6 = 20$.", "Pastda: $+4, +5, +6$, keyingisi $+7$: $19 + 7 = 26$."],
           35, "Ko‘paytuvchi, ko‘paytma.", fig=one(35, 1)),
        num("Stendda 4 qator, har birida 10 tadan fotosurat bor. Stendda nechta fotosurat?", "40",
            ["$10 + 10 + 10 + 10 = 10 \\cdot 4 = 40$."], 36, "4 qatorning har birida 10 tadan fotosurat"),
        num("2-sinflardan 215 o‘quvchi taklif etildi. Bu 1-sinflardagidan 27 kam, 3-sinflardagidan 52 ko‘p. Uchala sinfdan jami nechta a’lochi taklif etilgan?", "620",
            ["1-sinflar: $215 + 27 = 242$.", "3-sinflar: $215 - 52 = 163$.", "Jami: $215 + 242 + 163 = 620$."], 36,
            "Barcha uch sinfdan jami qancha"),
        ch("a) rasmdagi yulduzchalar uchun ko‘paytmani tanlang.", ["$7 \\cdot 3 = 21$", "$7 \\cdot 4 = 28$", "$6 \\cdot 3 = 18$", "$3 \\cdot 3 = 9$"],
           ["3 qator, har birida 7 ta yulduzcha.", "$7 \\cdot 3 = 21$."], 36, "Rasmlarga doir ko‘paytmalar yozing.", fig=one(36, 1)),
        num("d) rasmdagi strelkalar nechta? Ko‘paytma yordamida hisoblang.", "36",
            ["4 qator, har birida 9 ta strelka.", "$9 \\cdot 4 = 36$."], 36, "Rasmlarga doir ko‘paytmalar yozing.", fig=one(36, 1)),
        num("Xorda birinchi qatorda 117 kishi, ikkinchi qatorda 9 kishi kam, uchinchi qatorda ikkinchisidan 15 kishi kam. Xorda necha kishi?", "318",
            ["Ikkinchi qator: $117 - 9 = 108$.", "Uchinchi qator: $108 - 15 = 93$.", "Jami: $117 + 108 + 93 = 318$."], 36,
            "Xorda necha kishi qo‘shiq aytmoqda?"),
    ])

# 88-mavzu -------------------------------------------------------------
lesson(
    "Ko‘paytirishning o‘rin almashtirish xossasi",
    figures=B.figs(37, 38),
    cards=[
        card("O‘rin almashtirish xossasi",
             "Ko‘paytuvchilarning o‘rinlari almashishi bilan ko‘paytma o‘zgarmaydi.\n\n$a \\cdot b = b \\cdot a$\n\n"
             "Patnisda 7 tadan 2 qator kulcha bor. Patnis burilsa, 2 tadan 7 qator bo‘ladi: $7 \\cdot 2 = 2 \\cdot 7 = 14$.",
             37, "Ko‘paytuvchilarning o‘rinlari almashishi bilan ko‘paytma o‘zgarmaydi.", figs=[one(37, 3)]),
        card("Hisoblashning qulay usuli",
             "$3 + 3 + 3 + 3 + 3 + 3 + 3 + 3 + 3 + 3 = 3 \\cdot 10 = 10 \\cdot 3 = 10 + 10 + 10 = 30$",
             37, "Hisoblashning qulay usullaridan birini o‘rganing."),
        card("Ortiqcha shakl",
             "Doiralardagi qora va oq bo‘laklarga, “+” va “o” belgilarining joylashishiga qarang. Qaysi doira boshqalariga o‘xshamaydi?",
             37, "Yondosh mavzu: savdo-sotiq.", figs=[one(37, 1)]),
        card("Yaroqlilik muddati",
             "Ishlab chiqarilgan vaqti — mahsulot ishlab chiqarilgan va qadoqlangan kun.\n\n"
             "Yaroqlilik muddati — mahsulotdan foydalanish mumkin bo‘lgan kunlar soni. Xarid qilishda ikkalasini ham tekshiring.",
             38, "bu mahsulotdan foydalanish mumkin bo‘lgan kunlar soni.", figs=[one(38, 1), one(38, 2), one(38, 3)]),
    ],
    examples=[
        ex("Kim ko‘proq banka sanadi?",
           "Aziz 5 tadan 3 qator bankani, Amir esa 3 tadan 5 qator bankani sanadi. Kim ko‘proq sanagan?",
           ["Aziz: $5 \\cdot 3 = 15$.", "Amir: $3 \\cdot 5 = 15$.", "Ko‘paytuvchilar o‘rni almashgani bilan ko‘paytma o‘zgarmaydi."],
           "Ikkalasi teng — 15 tadan", 37, "bankadan 3 qator bankani sanadi.", fig=one(37, 2)),
        ex("Sharbat qadoqlash",
           "Mashina 1 minutda 30 quti sharbat qadoqlaydi. U 5 minutda necha quti qadoqlaydi?",
           ["$30 \\cdot 5 = 30 + 30 + 30 + 30 + 30$.", "$= 150$ quti."],
           "150 quti", 38, "Mashina 1 minutda 30 quti sharbat qadoqlaydi."),
    ],
    qs=[
        ch("Patnisda 7 tadan 2 qator kulcha bor. Novvoy patnisni burib qo‘ysa, 2 tadan 7 qator bo‘ladi. Kulchalar soni nima bo‘ladi?",
           ["O‘zgarmaydi: $7 \\cdot 2 = 2 \\cdot 7 = 14$", "Ko‘payadi", "Kamayadi"],
           ["Kulchalarning joylashishi o‘zgardi, soni emas.", "$7 \\cdot 2 = 14$, $2 \\cdot 7 = 14$."], 37,
           "Har bir qatorda 7 tadan 2 qator kulcha bor.", fig=one(37, 3)),
        num("Qulay usul bilan hisoblang: $4 + 4 + 4 + 4 + 4$.", "20",
            ["$4 \\cdot 5 = 5 \\cdot 4 = 5 + 5 + 5 + 5 = 20$."], 37, "Qulay usul bilan hisoblang."),
        num("Qulay usul bilan hisoblang: $2 + 2 + 2 + 2 + 2 + 2 + 2 + 2 + 2 + 2 + 2 + 2$ (12 ta ikki).", "24",
            ["$2 \\cdot 12 = 12 \\cdot 2 = 12 + 12 = 24$."], 37, "Qulay usul bilan hisoblang."),
        num("Qulay usul bilan hisoblang: 7 ni 10 marta qo‘shing.", "70",
            ["$7 \\cdot 10 = 10 \\cdot 7 = 70$."], 37, "Qulay usul bilan hisoblang."),
        num("Qog‘oz qutida 2 litr sharbat bor. Xaridor 12 quti sotib oldi. Jami necha litr?", "24",
            ["$2 \\cdot 12 = 12 \\cdot 2 = 24$ litr."], 38, "Qog‘oz qutida 2 litr sharbat bor."),
        num("Xaltada 3 kg un bor. 20 xalta unning massasi necha kilogramm?", "60",
            ["$3 \\cdot 20 = 20 \\cdot 3 = 20 + 20 + 20 = 60$ kg."], 38, "Xaltada 3 kg un bor."),
        num("Bitta daftar 3 ming so‘m turadi. 100 ta daftar necha ming so‘m turadi?", "300",
            ["$3 \\cdot 100 = 100 \\cdot 3 = 300$ ming so‘m."], 38, "Bitta daftar 3 ming so‘m turadi."),
        num("Tenglamani yeching: $(x - 237) + 215 = 476$. $x$ nimaga teng?", "498",
            ["$x - 237 = 476 - 215 = 261$.", "$x = 261 + 237 = 498$."], 38, "Tenglamalarni yeching."),
        num("Tenglamani yeching: $(600 - z) - 148 = 243$. $z$ nimaga teng?", "209",
            ["$600 - z = 243 + 148 = 391$.", "$z = 600 - 391 = 209$."], 38, "Tenglamalarni yeching."),
        num("O‘rin almashtirish xossasi yordamida hisoblang: $4 \\cdot 50$.", "200",
            ["$4 \\cdot 50 = 50 \\cdot 4 = 50 + 50 + 50 + 50 = 200$."], 38, "rin almashtirish xossasi yordamida hisoblang."),
    ])

# 89-mavzu -------------------------------------------------------------
lesson(
    "Ko‘p xonali sonlarni 1 ga ko‘paytirish",
    figures=B.figs(39, 40),
    cards=[
        card("1 ga ko‘paytirish",
             "Sonni 1 ga ko‘paytirganda aynan o‘sha sonning o‘zi hosil bo‘ladi.\n\n$a \\cdot 1 = 1 \\cdot a = a$",
             39, "Sonni 1 ga ko‘paytirganda aynan o‘sha sonning o‘zi hosil bo‘ladi."),
        card("Birlarni qo‘shish",
             "Bir xil qo‘shiluvchilar 1 ga teng bo‘lsa ham ko‘paytirish bilan yoziladi:\n\n$1 + 1 + 1 + 1 + 1 = 1 \\cdot 5 = 5$",
             39, "Ko‘p sonli qo‘shishni ko‘paytirish bilan almashtiring."),
        card("Ortiqcha shakl",
             "Shakllarni xayolan aylantiring. Qaysi biri qolganlarining ko‘zgudagi aksi bo‘lib chiqadi?",
             39, "Yondosh mavzu: davlat.", figs=[one(39, 1)]),
    ],
    examples=[
        ex("Mamlakatlar kartochkasi",
           "To‘plamda har birida bitta mamlakat surati bo‘lgan 7 ta kartochka bor. To‘plamda nechta mamlakat bor?",
           ["Har bir kartochkada 1 tadan mamlakat.", "$1 \\cdot 7 = 7$."],
           "7 ta", 39, "bo‘lgan 7 ta kartochka bor."),
        ex("3 cm va 1 cm",
           "Tomonlari 3 cm va 1 cm bo‘lgan to‘g‘ri to‘rtburchakning yuzi nimaga teng?",
           ["Uni tomoni 1 cm bo‘lgan 3 ta kvadratga bo‘lamiz.", "$S = 3 \\cdot 1 = 3\\ \\text{cm}^2$."],
           "3 cm²", 39, "kvadratlarga bo‘ling.", fig=one(39, 2)),
    ],
    qs=[
        num("$1 + 1 + 1 + 1 + 1 + 1 + 1$ ni ko‘paytirish bilan almashtiring va hisoblang.", "7",
            ["1 soni 7 marta: $1 \\cdot 7 = 7$."], 39, "Ko‘p sonli qo‘shishni ko‘paytirish bilan almashtiring."),
        num("Hisoblang: $1 \\cdot 9$.", "9",
            ["Sonni 1 ga ko‘paytirsak, o‘zi chiqadi: $1 \\cdot 9 = 9$."], 39, "Sonni 1 ga ko‘paytirganda aynan"),
        num("$x \\cdot 1 = 6$. $x$ nimaga teng?", "6",
            ["$x \\cdot 1 = x$.", "Demak, $x = 6$."], 39, "shunday qiymatini tanlangki, natijada to‘g‘ri tenglik"),
        num("$t \\cdot 553 = 553$. $t$ nimaga teng?", "1",
            ["$1 \\cdot 553 = 553$.", "Demak, $t = 1$."], 39, "shunday qiymatini tanlangki, natijada to‘g‘ri tenglik"),
        num("To‘qqizta turli davlat haqida ma’ruza tayyorlanadi, har bir ma’ruzachi bitta davlat haqida gapiradi. Necha kishi ma’ruza o‘qiydi?", "9",
            ["$1 \\cdot 9 = 9$ kishi."], 40, "Har bir ma‘ruzachi bir davlat haqida gapiradi."),
        num("Hisoblang: $A = 47 + 29 + 53 + 30$, $B = 265 + A + 41 + 35 + 27$, $D = B - (190 + 127)$, "
            "$E = 756 - (256 + D)$, $F = (E + 364) - 144$, $G = (530 + 174) - F$. $G$ — dunyodagi davlatlar soni. $G$ nimaga teng?", "194",
            ["$A = (47 + 53) + (29 + 30) = 159$.", "$B = (265 + 35) + (159 + 41) + 27 = 527$.", "$D = 527 - 317 = 210$.",
             "$E = 756 - 466 = 290$.", "$F = 654 - 144 = 510$.", "$G = 704 - 510 = 194$."], 40,
            "Oxirgi ifodadan hozirgi kunda dunyoda nechta davlat"),
        ch("27-yanvarda o‘qituvchi bir haftadan keyin ochiq dars bo‘lishini e’lon qildi. Ochiq dars qaysi sanada?",
           ["3-fevral", "4-fevral", "2-fevral", "28-yanvar"],
           ["Bir hafta — 7 kun.", "Yanvarda 31 kun: 28, 29, 30, 31-yanvar — 4 kun.", "Yana 3 kun: 1, 2, 3-fevral."], 40,
           "27-yanvarda o‘qituvchi bir haftadan keyin"),
        ch("Yevropada bu davlatni Yegipet deb atashadi. A $586 + 37 + 114 + 63$, M $173 + 89 + 11 + 27$, I $760 - (160 + 202)$, "
           "R $845 - (329 + 445)$, O $(478 + 228) - 278$, S $(139 + 656) - 556$. Sonlar tartibi: 300, 398, 239, 71. Davlatning o‘z nomi qanday?",
           ["MISR", "SIRM", "MIRS", "RIMS"],
           ["M $= 300$, I $= 398$, S $= 239$, R $= 71$ (A $= 800$, O $= 428$ ortiqcha).", "300 398 239 71 → M I S R."], 40,
           "Yevropada bu davlatni Yegipet deb atashadi."),
        num("Akbar 18 ta davlatni topdi, bu Doniyor topganidan 13 ta ko‘p. Doniyor nechta davlatni topgan?", "5",
            ["$18 - 13 = 5$."], 40, "Har bir bola nechta davlatni topgan?"),
        num("Akbar 18 ta davlatni topdi, bu Ibrohim topganidan 4 ta kam. Ibrohim nechta davlatni topgan?", "22",
            ["Ibrohim ko‘proq topgan: $18 + 4 = 22$."], 40, "Har bir bola nechta davlatni topgan?"),
    ])

# 90-mavzu -------------------------------------------------------------
lesson(
    "Bir xonali sonlarni 1 ga ko‘paytirish",
    figures=B.figs(41, 42),
    cards=[
        card("1 ni ko‘paytirish",
             "$1 \\cdot 4 = 1 + 1 + 1 + 1 = 4$\n\n$1 \\cdot 3 = 1 + 1 + 1 = 3$\n\n"
             "$5 \\cdot 1 = 5$ — bu yerda 5 soni bir marta olingan, uni bir xil qo‘shiluvchilar yig‘indisi ko‘rinishida yozib bo‘lmaydi.",
             41, "Ifodalardan qaysi birini qo‘shiluvchilar yig‘indisi"),
        card("Sonli nur",
             "Sonli nurda har bir qadam 1 ga teng: $1 \\cdot 1 = 1$, $1 \\cdot 2 = 2$, $1 \\cdot 3 = 3$, …, $1 \\cdot 10 = 10$.",
             41, "Sonli nurdan foydalanib, qolgan ko‘paytmalarni toping."),
        card("Ortiqcha shakl",
             "Beshta shaklni xayolan aylantirib solishtiring. Qaysi biri boshqalarining ko‘zgudagi aksi?",
             41, "Yondosh mavzu: do‘stlik.", figs=[one(41, 1)]),
        card("Rasmlar bo‘yicha savol tuzing",
             "a) rasmdagi qo‘llar va b) rasmdagi bolalar guruhlariga qarang. Har bir guruhda nechtadan bola bor, guruhlar nechta? "
             "Shunga mos ko‘paytirish ifodasini tuzing.",
             42, "Rasmlar bo‘yicha savol va ifodalar tuzing.", figs=[one(42, 1), one(42, 2)]),
        card("Oylardagi kunlar",
             "Yanvar 31, fevral 28, mart 31, aprel 30, may 31, iyun 30, iyul 31, avgust 31, sentabr 30, oktabr 31, noyabr 30, dekabr 31 kun.",
             42, "Qonuniyatni aniqlang va jadvalni to‘ldiring.", figs=[one(42, 5)]),
    ],
    examples=[
        ex("Konsert",
           "Konsertda 3 qo‘shiqchining har biri 5 tadan qo‘shiq kuyladi. Jami nechta qo‘shiq kuylangan?",
           ["$5 + 5 + 5 = 5 \\cdot 3$.", "$5 \\cdot 3 = 15$ ta qo‘shiq."],
           "15 ta", 41, "Konsertda 3 qo‘shiqchining har biri 5 tadan qo‘shiq kuyladi."),
        ex("Ikki oromgoh",
           "“Do‘stlik” oromgohida 445 nafar o‘quvchi dam oldi. Bu “Semurg‘” oromgohidagidan 189 nafar ko‘p. Ikki oromgohda jami necha nafar dam olgan?",
           ["“Semurg‘”: $445 - 189 = 256$ nafar.", "Jami: $445 + 256 = 701$ nafar."],
           "701 nafar", 42, "Bu ikki oromgohda jami necha nafar o‘quvchi dam olgan?"),
    ],
    qs=[
        ch("Qaysi ifodani bir xil qo‘shiluvchilar yig‘indisi ko‘rinishida yozib bo‘lmaydi?", ["$5 \\cdot 1$", "$1 \\cdot 4$", "$1 \\cdot 3$"],
           ["$1 \\cdot 4 = 1 + 1 + 1 + 1$, $1 \\cdot 3 = 1 + 1 + 1$.", "$5 \\cdot 1$ da 5 bir marta olingan — qo‘shiladigan ikkinchi son yo‘q."],
           41, "Ifodalardan qaysi birini qo‘shiluvchilar yig‘indisi"),
        num("Diyor har bir do‘sti uchun bir qutidan sharbat oldi. 7 nafar do‘sti bo‘lsa, necha quti olgan?", "7",
            ["$1 \\cdot 7 = 7$ quti."], 41, "Diyor do‘stlari uchun bir qutidan sharbat sotib oldi."),
        num("Malika 5 nafar dugonasining har biriga 2 tadan konfet tayyorladi. Nechta konfet olgan?", "10",
            ["$2 \\cdot 5 = 10$ ta."], 41, "Malika dugonalari uchun 2 tadan konfet"),
        ch("Hisoblang va taqqoslang: $3 \\cdot 5$ va $4 \\cdot 5$.", ["$3 \\cdot 5 < 4 \\cdot 5$", "$3 \\cdot 5 > 4 \\cdot 5$", "$3 \\cdot 5 = 4 \\cdot 5$"],
           ["$3 \\cdot 5 = 15$, $4 \\cdot 5 = 20$.", "$15 < 20$."], 41, "Hisoblang va taqqoslang."),
        num("Hayvonot bog‘iga 155 nafar o‘quvchi bordi, Botanika bog‘iga esa 89 nafar kam. Jami necha nafar o‘quvchi ekskursiyaga borgan?", "221",
            ["Botanika bog‘i: $155 - 89 = 66$.", "Jami: $155 + 66 = 221$."], 41, "Jami necha nafar o‘quvchi ekskursiyaga borgan?"),
        ch("$283 + (700 - 629) - 119 + (800 - 435 + 125)$ ifodada amallarni to‘g‘ri tartibda bajaring. Har bir natijaga mos harflarni tartib bilan yozing. Qaysi so‘z chiqadi?",
           ["OG‘AYNI", "G‘OYANI", "AYNIG‘O", "YO‘NALISH"],
           ["Qavslar: $700 - 629 = 71$ (O), $800 - 435 = 365$ (G‘), $365 + 125 = 490$ (A).",
            "So‘ng: $283 + 71 = 354$ (Y), $354 - 119 = 235$ (N), $235 + 490 = 725$ (I).", "So‘z: OG‘AYNI."], 42,
           "Amallar tartibidan foydalanib, so‘z hosil qiling.", fig=one(42, 3)),
        ch("“Og‘ayni” so‘zi qanday ma’noni anglatadi?", ["Do‘st", "Qo‘shni", "Ustoz", "Mehmon"],
           ["Og‘ayni — yaqin do‘st, o‘rtoq."], 42, "Shu ma‘noni anglatuvchi yana bir so‘z"),
        ch("Akbarning tug‘ilgan kuni 27-yanvarda. G‘ofurning tug‘ilgan kuni 13 kun keyin. Bu qaysi sana?",
           ["9-fevral", "8-fevral", "10-fevral", "40-yanvar"],
           ["$27 + 13 = 40$.", "Yanvarda 31 kun bor: $40 - 31 = 9$.", "Demak, 9-fevral."], 42,
           "G‘ofurning tug‘ilgan kuni qaysi sanada?", fig=one(42, 4)),
        num("Avgust oyida necha kun bor?", "31",
            ["Iyul va avgust — ketma-ket ikkita 31 kunlik oy."], 42, "Qonuniyatni aniqlang va jadvalni to‘ldiring.", fig=one(42, 5)),
        num("Amallarni to‘g‘ri tartibda bajaring: $900 - (123 + 215) - (500 - (236 + 145))$.", "443",
            ["$123 + 215 = 338$.", "$236 + 145 = 381$, $500 - 381 = 119$.", "$900 - 338 = 562$, $562 - 119 = 443$."], 42,
            "Amallarning to‘g‘ri tartibini ko‘rsating va hisoblang."),
    ])

finish()
