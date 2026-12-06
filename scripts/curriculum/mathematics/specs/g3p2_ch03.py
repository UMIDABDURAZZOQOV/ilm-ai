"""Matematika 3-sinf, 2-qism: ikki va uch xonali songa burchakli bo‘lish — kitobdagi 54-61-mavzular. PDF 49-72."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 2)
one = B.one

start("math-uz-g3-p2", 3, "Ikki va uch xonali songa bo‘lish",
      "grade3/g3p2-ch03-ikki-uch-xonali-songa-bolish.json", first=16)


# 54-mavzu ------------------------------------------------------------
lesson(
    "Ikki xonali sonni ikki xonali songa bo‘lish",
    figures=B.figs(49, 50, 51),
    cards=[
        card("Tanlash usuli",
             "Ikki xonali sonni ikki xonali songa bo‘lganda bo‘linma tanlash usuli bilan topiladi: "
             "bo‘luvchiga ko‘paytirganda bo‘linuvchiga teng yoki undan salgina kichik son chiqadigan son tanlanadi. "
             "Qoldiq bo‘luvchidan kichik bo‘lishi kerak.",
             49, "bo‘linma tanlash usuli bilan topiladi"),
        card("Bo‘linmani tanlab ko‘ramiz",
             "$75 : 15$. Bo‘linma 4 bo‘lsin: $4 \\cdot 15 = 60$, qoldiq $75 - 60 = 15$ — bu bo‘luvchidan kichik emas, bo‘linmani kattaroq olamiz.\n\n"
             "Bo‘linma 5: $5 \\cdot 15 = 75$, qoldiq 0. Demak, $75 : 15 = 5$.",
             49, "bo‘linmani sal kattaroq tanlash mumkin", figs=[one(49, 4)]),
    ],
    examples=[
        ex("Jo‘mrak",
           "Bir minutda jo‘mrakdan 15 litr suv oqib ketadi. Hajmi 90 litrlik vanna necha minutda to‘ladi?",
           ["Har minutda 15 litr: $90 : 15$.", "Tanlaymiz: $6 \\cdot 15 = 90$.", "Vanna 6 minutda to‘ladi."],
           "6 minut", 49, "Hajmi 90 litrlik vanna necha minutda", fig=one(49, 3)),
        ex("Basseyn perimetri",
           "Basseynning yuzi 98 m², uzunligi 14 m. Uning perimetri qanday?",
           ["Eni: $98 : 14 = 7$ m (chunki $7 \\cdot 14 = 98$).", "Perimetr: $(14 + 7) \\cdot 2 = 42$ m."],
           "42 m", 50, "bitta basseynning yuzi 98 m2"),
    ],
    qs=[
        num("Bir minutda jo‘mrakdan 15 litr suv oqib ketadi. 9 minutda necha litr suv oqib chiqadi?", "135",
            ["$15 \\cdot 9 = 135$ litr."],
            49, "9 minutda necha litr suv oqib chiqadi?", fig=one(49, 2)),
        num("$13 \\cdot \\square = 91$ bo‘lishi uchun katakka qaysi bir xonali son yoziladi?", "7",
            ["Tanlaymiz: $13 \\cdot 6 = 78$, $13 \\cdot 7 = 91$.", "Katakka 7 yoziladi."],
            50, "Shunday bir xonali son tanlangki", fig=one(50, 1)),
        num("$95 : 19$ ni bajaring.", "5",
            ["Tanlaymiz: $19 \\cdot 4 = 76$, $19 \\cdot 5 = 95$.", "$95 : 19 = 5$."],
            50, "Daftaringizga ko‘chirib yozib, bo‘lishni bajaring.", fig=one(50, 2)),
        num("$51 : 17$ ni bajaring.", "3",
            ["Tanlaymiz: $17 \\cdot 3 = 51$.", "$51 : 17 = 3$."],
            50, "Daftaringizga ko‘chirib yozib, bo‘lishni bajaring."),
        num("Bitta idishga 18 l suv sig‘adi. Bir oyda sinf 90 l suv ishlatsa, nechta idish kerak bo‘ladi?", "5",
            ["$90 : 18$: tanlaymiz $18 \\cdot 5 = 90$.", "5 ta idish kerak."],
            50, "Bitta idishga 18", fig=one(50, 3)),
        num("Sinfdagi 26 ta o‘quvchiga 78 ta idishchada suv tayyorlandi. Har bir o‘quvchiga nechtadan idishcha to‘g‘ri keladi?", "3",
            ["$78 : 26$: tanlaymiz $26 \\cdot 3 = 78$.", "Har biriga 3 tadan."],
            50, "Sinfdagi 26 ta o‘quvchiga 78 ta idishchada"),
        num("Qulay usulda hisoblang: $(35 + 42 + 84) : 7$.", "23",
            ["Har bir qo‘shiluvchini 7 ga bo‘lamiz: $35 : 7 = 5$, $42 : 7 = 6$, $84 : 7 = 12$.", "$5 + 6 + 12 = 23$."],
            50, "Qulay usulda hisoblang."),
        ch("$48 : 3 - 16 : 4 + 5 \\cdot 17$, $120 - (24 \\cdot 4) + 36 : 2$ va $(658 : 7 + 13) - 49$ ifodalaridan qaysi birining qiymati eng katta?",
           ["$48 : 3 - 16 : 4 + 5 \\cdot 17$", "$120 - (24 \\cdot 4) + 36 : 2$", "$(658 : 7 + 13) - 49$", "Hammasi teng"],
           ["$16 - 4 + 85 = 97$.", "$120 - 96 + 18 = 42$.", "$94 + 13 - 49 = 58$. Eng kattasi 97."],
           51, "Bu ifodalarni hisoblab, ularni o‘zaro taqqoslang."),
        num("$99 : 11$ ni bajaring.", "9",
            ["Tanlaymiz: $11 \\cdot 9 = 99$.", "$99 : 11 = 9$."],
            51, "Bo‘lishni bajarib, javoblarni kamayish tartibida joylashtiring."),
        num("5 kg kirni qo‘lda yuvishga 90 l, avtomat mashinada 45 l suv ketadi. Avtomat mashina suvni necha marta kam sarflaydi?", "2",
            ["$90 : 45 = 2$.", "Avtomat mashina 2 marta kam suv sarflaydi."],
            51, "Avtomat kir yuvish mashinasi suvni qo‘lda yuvishga", fig=one(51, 2)),
    ],
)

# 55-mavzu ------------------------------------------------------------
lesson(
    "Ikki xonali songa burchakli bo‘lish",
    figures=B.figs(52, 53, 54),
    cards=[
        card("Burchakli bo‘lish algoritmi",
             "1) Bo‘linuvchidan bo‘luvchiga bo‘linadigan eng kichik raqamlar guruhini — to‘liqsiz bo‘linuvchini ajratamiz.\n\n"
             "2) Bo‘linmani tanlab, bo‘luvchi ostiga yozamiz. 3) Qoldiqni topamiz.\n\n"
             "4) Bo‘linuvchining yana bitta raqamini pastga tushiramiz. 5) Yangi bo‘linmani tanlaymiz.\n\n"
             "6) 4–5-amallarni raqamlar qolmaguncha takrorlaymiz.",
             52, "Burchakli bo‘lish algoritmi"),
        card("Misol: $1862 : 38$",
             "186 — to‘liqsiz bo‘linuvchi. $38 \\cdot 4 = 152$, qoldiq $186 - 152 = 34$.\n\n"
             "2 ni tushiramiz: 342. $38 \\cdot 9 = 342$, qoldiq 0. Javob: $1862 : 38 = 49$.",
             52, "Bo‘linuvchining yana bitta raqamini pastga olib tushamiz.", figs=[one(52, 2)]),
    ],
    examples=[
        ex("Oilaning gaz sarfi",
           "To‘rt kishilik oila bir yilda 132 kubometr gaz ishlatadi. Har oyda bir xil sarflasa, bir oyda qancha gaz sarflaydi?",
           ["Bir yilda 12 oy: $132 : 12$.", "Tanlaymiz: $12 \\cdot 11 = 132$.", "Bir oyda 11 kubometr."],
           "11 kubometr", 52, "bir oyda qancha gaz sarflaydi?"),
        ex("METAN",
           "$12890 - 2 \\cdot (4569 - 2110) - 880 : 16$ ni amallar tartibida hisoblang.",
           ["Qavs: $4569 - 2110 = 2459$ (M).", "$2 \\cdot 2459 = 4918$ (E); $880 : 16 = 55$ (T).",
            "$12890 - 4918 = 7972$ (A); $7972 - 55 = 7917$ (N). Asosiy gaz — METAN."],
           "7917 (METAN)", 53, "Amallar tartibiga rioya qilib, masalani yeching."),
    ],
    qs=[
        num("$1314 : 18$ ni burchakli usulda bajaring.", "73",
            ["131 — to‘liqsiz bo‘linuvchi: $18 \\cdot 7 = 126$, qoldiq 5.", "54 ni olamiz: $18 \\cdot 3 = 54$. Javob: $73$."],
            53, "Bo‘lishni daftarda bajaring.", fig=one(53, 1)),
        num("$1024 : 64$ ni burchakli usulda bajaring.", "16",
            ["102 — to‘liqsiz bo‘linuvchi: $64 \\cdot 1 = 64$, qoldiq 38.", "384 ni olamiz: $64 \\cdot 6 = 384$. Javob: $16$."],
            53, "Bo‘lishni daftarda bajaring."),
        num("Tenglamani yeching: $x \\cdot 35 = 823 + 17$.", "24",
            ["$x \\cdot 35 = 840$.", "$x = 840 : 35 = 24$. Tekshirish: $24 \\cdot 35 = 840$."],
            53, "Tenglamalarni yechib, javobini tekshirib"),
        num("Tenglamani yeching: $4355 : y = 143 - 76$.", "65",
            ["$4355 : y = 67$.", "$y = 4355 : 67 = 65$. Tekshirish: $67 \\cdot 65 = 4355$."],
            53, "Tenglamalarni yechib, javobini tekshirib"),
        ch("$x + 2093 : 23 + 255 : 17$ ifodani soddalashtiring.",
           ["$x + 106$", "$x + 91$", "$x + 15$", "$x + 2348$"],
           ["$2093 : 23 = 91$, $255 : 17 = 15$.", "$91 + 15 = 106$, demak $x + 106$."],
           53, "Ifodalarni soddalashtiring."),
        num("Yozda 23 kubometr, kuzda yozdagidan 2 marta ko‘p gaz sarflandi. Bahorda kuzdagidan 3 kubometr kam, qishda yoz va kuzda birgalikda qancha bo‘lsa, shuncha sarflandi. Yil davomida jami qancha gaz sarflangan?", "181",
            ["Kuz: $23 \\cdot 2 = 46$; bahor: $46 - 3 = 43$.", "Qish: $23 + 46 = 69$.", "Jami: $23 + 46 + 43 + 69 = 181$ kubometr."],
            53, "Masalaga ilova qilingan qisqacha shartdan", fig=one(53, 2)),
        ch("Hisoblamay turib solishtiring: $833 : 7$ va $833 : 17$.",
           ["$833 : 7 > 833 : 17$", "$833 : 7 < 833 : 17$", "$833 : 7 = 833 : 17$", "Solishtirib bo‘lmaydi"],
           ["Bir xil sonni kichikroq songa bo‘lsak, bo‘linma kattaroq chiqadi.", "$7 < 17$, demak $833 : 7 > 833 : 17$."],
           54, "Hisoblamay turib solishtirib ko‘ring."),
        ch("Hisoblamay turib solishtiring: $721 + 319$ va $719 + 321$.",
           ["$=$", "$>$", "$<$", "Solishtirib bo‘lmaydi"],
           ["Birinchi qo‘shiluvchi 2 ga kamaydi, ikkinchisi 2 ga oshdi.", "Yig‘indi o‘zgarmaydi: ikkalasi ham 1040."],
           54, "Hisoblamay turib solishtirib ko‘ring."),
        num("$1311 : 23$ ni bajaring.", "57",
            ["131 — to‘liqsiz bo‘linuvchi: $23 \\cdot 5 = 115$, qoldiq 16.", "161 ni olamiz: $23 \\cdot 7 = 161$. Javob: $57$."],
            54, "Ikki xonali javoblarni kamayib borish tartibida"),
        num("Gaz hisoblagich o‘rnatilmagan uyda har bir kishiga 13 200 so‘mdan to‘lanadi. 8 kishilik oila qancha to‘laydi?", "105600",
            ["$13200 \\cdot 8 = 105600$ so‘m."],
            54, "8 kishilik oila qancha to‘laydi?"),
    ],
)

# 56-mavzu ------------------------------------------------------------
lesson(
    "Uch xonali songa burchakli bo‘lish",
    figures=B.figs(55, 56, 57),
    cards=[
        card("Uch xonali songa bo‘lish",
             "Uch xonali songa bo‘lish ham ikki xonali songa bo‘lish kabi bajariladi: to‘liqsiz bo‘linuvchini ajratamiz, "
             "bo‘linmani tanlaymiz, qoldiqni topamiz va keyingi raqamni tushiramiz.\n\n"
             "Masalan, $774 : 129$: $129 \\cdot 6 = 774$, demak javob 6.",
             55, "Uch xonali songa bo‘lish ham ikki xonali songa bo‘lish kabi bajariladi."),
        card("Bir xil javoblar",
             "$1792 : 7 = 256$, $7936 : 31 = 256$, $31744 : 124 = 256$.\n\n"
             "Bo‘luvchi bir necha marta ortsa va bo‘linuvchi ham shuncha marta ortsa, bo‘linma o‘zgarmaydi: $124 = 31 \\cdot 4$ va $31744 = 7936 \\cdot 4$.",
             55, "Hisoblashlarni daftaringizda bajaring. Nimani sezdingiz?", figs=[one(55, 2)]),
    ],
    examples=[
        ex("Ko‘mir vagonlari",
           "Bitta vagonga 67 tonna toshko‘mir yuklanadi. 1 206 tonna ko‘mirni tashish uchun nechta vagon kerak?",
           ["$1206 : 67$: 120 — to‘liqsiz bo‘linuvchi, $67 \\cdot 1 = 67$, qoldiq 53.", "536 ni olamiz: $67 \\cdot 8 = 536$.", "Javob: 18 ta vagon."],
           "18 ta vagon", 56, "1 206 tonna ko‘mirni tashish uchun", fig=one(56, 1)),
        ex("Shaxta maydoni",
           "Shaxta uchun uzunligi 700 m, eni undan 150 m qisqa bo‘lgan to‘rtburchak joy ajratilgan. Perimetrini toping.",
           ["Eni: $700 - 150 = 550$ m.", "Perimetr: $(700 + 550) \\cdot 2 = 2500$ m."],
           "2500 m", 56, "uzunligi 700 m, eni 150 m", fig=one(56, 5)),
    ],
    qs=[
        ch("Ifodalarni qiymatlari bilan tutashtiring: VOL $12 \\cdot 11$, AS $15 \\cdot 18$, NI $60 \\cdot 42$, GRA $17 \\cdot 24$; qiymatlar: 270 BEST, 408 FIT, 132 FRAM, 2520 KEL. Qaysi foydali qazilma nomi to‘g‘ri hosil bo‘ladi?",
           ["GRAFIT", "GRAKEL", "ASFRAM", "VOLBEST"],
           ["$17 \\cdot 24 = 408$ — FIT.", "Demak GRA + FIT = GRAFIT. Qolganlari: VOLFRAM, ASBEST, NIKEL."],
           55, "Ifodalar va ularning qiymatlarini tutashtiring"),
        num("$4256 : 152$ ni bajaring.", "28",
            ["425 — to‘liqsiz bo‘linuvchi: $152 \\cdot 2 = 304$, qoldiq 121.", "1216 ni olamiz: $152 \\cdot 8 = 1216$. Javob: 28."],
            55, "Hisoblang. 774:129"),
        num("$25745 : 271$ ni bajaring.", "95",
            ["2574 — to‘liqsiz bo‘linuvchi: $271 \\cdot 9 = 2439$, qoldiq 135.", "1355 ni olamiz: $271 \\cdot 5 = 1355$. Javob: 95."],
            55, "Hisoblang. 774:129"),
        num("Yuk poyezdiga har biriga 60 tonna neft sig‘adigan 3 ta va 50 tonna sig‘adigan 5 ta sisterna ulandi. Jami qancha neft bor (tonnada)?", "430",
            ["$60 \\cdot 3 = 180$, $50 \\cdot 5 = 250$.", "$180 + 250 = 430$ t."],
            56, "Yuk poyezdiga har biriga 60 tonna neft", fig=one(56, 2)),
        num("Shaxtadan bir yilda 3 139 000 tonna ko‘mir qazib olindi. Bir yil 365 kun bo‘lsa, kuniga qancha ko‘mir qazib olinadi (tonnada)?", "8600",
            ["$3139000 = 3139$ ming. $3139 : 365 = 8$ (qoldiq 219).", "$2190 : 365 = 6$, so‘ng qolgan ikkita 0 ni yozamiz: $8600$.", "Tekshirish: $365 \\cdot 8600 = 3139000$. Kuniga 8600 tonna."],
            56, "Birinchi shaxtadan bir yilda 3 139 000 tonna"),
        num("Tomonlari 9 dm, 7 dm, 15 dm va 11 dm bo‘lgan to‘rtburchakning perimetrini toping (dm da).", "42",
            ["$9 + 7 + 15 + 11 = 42$ dm."],
            56, "Bu shakllarning perimetrini toping.", fig=one(56, 3)),
        num("Tomonlari 82 m, 118 m va 107 m bo‘lgan uchburchakning perimetrini toping (m da).", "307",
            ["$82 + 118 + 107 = 307$ m."],
            56, "Bu shakllarning perimetrini toping.", fig=one(56, 4)),
        ch("K $3763 : 53$, O $2310 : 42$, N $8188 : 92$, A $1443 : 39$, L $6441 : 113$, Y $7008 : 219$, T $4998 : 147$, SH $13536 : 752$. Javoblarni 18, 34, 55, 57, 89, 32, 37 kataklariga qo‘ysak, qaysi so‘z chiqadi?",
           ["SHTOLNYA", "SHTONLYA", "SHOTLNYA", "SHTOLYNA"],
           ["SH 18, T 34, O 55, L 57, N 89, Y 32, A 37 (K $= 71$ ishlatilmaydi).", "18-34-55-57-89-32-37: SH-T-O-L-N-Y-A."],
           57, "foydali qazilmalar qazib olinadigan", fig=one(57, 2)),
        num("$13536 : 752$ ni bajaring.", "18",
            ["1353 — to‘liqsiz bo‘linuvchi: $752 \\cdot 1 = 752$, qoldiq 601.", "6016 ni olamiz: $752 \\cdot 8 = 6016$. Javob: 18."],
            57, "Bo‘lishni bajarsangiz"),
        num("Birinchi kun karyerdan 24 mashina ko‘mir olib chiqildi, ikkinchi kun 4 mashina kam, uchinchi kun birinchi va ikkinchi kunlardagidan birgalikda 2 baravar kam. Uch kunda necha mashina?", "66",
            ["Ikkinchi kun: $24 - 4 = 20$.", "Uchinchi kun: $(24 + 20) : 2 = 22$.", "Jami: $24 + 20 + 22 = 66$ mashina."],
            57, "Birinchi kun karyerdan 24 mashina"),
    ],
)

# 57-mavzu ------------------------------------------------------------
lesson(
    "Sonlarni bo‘lish",
    figures=B.figs(58, 59, 60),
    cards=[
        card("Bo‘luvchi katta — bo‘linma kichik",
             "Bir xil sonni turli sonlarga bo‘lsak, bo‘luvchi qancha katta bo‘lsa, bo‘linma shuncha kichik bo‘ladi.\n\n"
             "$12798 : 3 > 12798 : 9$, chunki $3 < 9$. Bo‘luvchi 2 marta ortsa, bo‘linma 2 marta kamayadi: $18432 : 48$ — bu $18432 : 24$ ning yarmi.",
             58, "Ifodalarni hisoblamay turib, ularni taqqoslang."),
        card("Yuz va bir tomon",
             "To‘g‘ri to‘rtburchakning yuzi va bir tomoni ma’lum bo‘lsa, ikkinchi tomonini bo‘lish bilan topamiz.\n\n"
             "$S = 92000$ m², eni 230 m: uzunligi $92000 : 230 = 400$ m.",
             59, "har bir joyning uzunligini aniqlang.", figs=[one(59, 1)]),
    ],
    examples=[
        ex("Xonaki hayvonlar",
           "Mangust $12942 : 719$, lama $12474 : 54$, bo‘g‘ma ilon $10285 : 121$, qo‘tos $8662 : 61$. Xitoy $63 + 79$, Hindiston $111 - 93$, Peru $420 - 189$, Braziliya $42 + 43$. Qaysi hayvon qaysi mamlakatda xonaki?",
           ["Mangust 18, lama 231, bo‘g‘ma ilon 85, qo‘tos 142.", "Xitoy 142, Hindiston 18, Peru 231, Braziliya 85.",
            "Xitoy — qo‘tos, Hindiston — mangust, Peru — lama, Braziliya — bo‘g‘ma ilon."],
           "Xitoy — qo‘tos, Hindiston — mangust, Peru — lama, Braziliya — bo‘g‘ma ilon", 58,
           "Turli mamlakatlarda qaysi jonivorlar xonaki", fig=one(58, 2)),
        ex("Fermer xo‘jaligi",
           "215 ta qo‘y bor, echkilar qo‘ylardan 126 ta kam, sigirlar qo‘y va echkilar birgalikda qancha bo‘lsa, shundan 2 baravar kam. Jami nechta jonivor?",
           ["Echkilar: $215 - 126 = 89$.", "Sigirlar: $(215 + 89) : 2 = 304 : 2 = 152$.", "Jami: $215 + 89 + 152 = 456$."],
           "456 ta", 58, "Fermer xo‘jaligida 215 ta qo‘y bor"),
    ],
    qs=[
        num("$12474 : 54$ ni bajaring (lama uchun ifoda).", "231",
            ["124 — to‘liqsiz bo‘linuvchi: $54 \\cdot 2 = 108$, qoldiq 16.", "167: $54 \\cdot 3 = 162$, qoldiq 5; 54: $54 \\cdot 1 = 54$. Javob: 231."],
            58, "Turli mamlakatlarda qaysi jonivorlar xonaki"),
        num("Suruvda 196 ta qo‘y bor. Uni 7 guruhga teng bo‘lsak, har birida nechtadan qo‘y bo‘ladi?", "28",
            ["$196 : 7$: $19 : 7 = 2$ (q. 5), $56 : 7 = 8$.", "Har birida 28 ta."],
            58, "Suruvda 196 ta qo‘y bor edi."),
        ch("Hisoblamay turib taqqoslang: $11175 : 745$ va $11175 : 447$.",
           ["$11175 : 745 < 11175 : 447$", "$11175 : 745 > 11175 : 447$", "$11175 : 745 = 11175 : 447$", "Taqqoslab bo‘lmaydi"],
           ["Bo‘linuvchi bir xil.", "$745 > 447$ — kattaroq songa bo‘lganda bo‘linma kichikroq."],
           58, "Ifodalarni hisoblamay turib, ularni taqqoslang."),
        num("Molxona uchun yuzi 51 000 m², eni 170 m bo‘lgan to‘g‘ri to‘rtburchak joy ajratildi. Uning uzunligi necha metr?", "300",
            ["Bittadan 0 olib tashlaymiz: $5100 : 17 = 300$ m."],
            59, "Molxona uchun ikkita joy ajratilgan.", fig=one(59, 1)),
        ch("$(6 + 5) \\cdot 3$, $(6 + 5) + (6 + 5) + (6 + 5)$, $6 \\cdot 3 + 5 \\cdot 3$, $6 + 5 \\cdot 3$ — qaysi ifoda ortiqcha?",
           ["$6 + 5 \\cdot 3$", "$(6 + 5) \\cdot 3$", "$6 \\cdot 3 + 5 \\cdot 3$", "$(6 + 5) + (6 + 5) + (6 + 5)$"],
           ["Uchtasining qiymati 33.", "$6 + 5 \\cdot 3 = 6 + 15 = 21$ — u ortiqcha."],
           59, "Har bir ustundagi ortiqcha ifodani toping."),
        num("Qishda har bir sigirdan 12 l sut olinib, jami 720 l sut olindi. Sigirlar nechta?", "60",
            ["$720 : 12 = 60$ ta sigir."],
            59, "Savolga javob berish uchun ifodalar tuzing."),
        num("Tenglamani yeching: $x + 334915 = 680324$.", "345409",
            ["$x = 680324 - 334915$.", "$x = 345409$. Tekshirish: $345409 + 334915 = 680324$."],
            60, "Tenglamani yechib, javobini tekshirib"),
        num("Sigir bir bog‘ pichanni 1 kunda, ot 2 kunda, qo‘y 3 kunda yeydi. 30 kunda uchalasi birgalikda necha bog‘ pichan yeydi?", "55",
            ["Sigir: $30 : 1 = 30$; ot: $30 : 2 = 15$; qo‘y: $30 : 3 = 10$.", "Jami: $30 + 15 + 10 = 55$ bog‘."],
            60, "Sigir bir bog‘ pichanni 1 kunda"),
        num("Otlar bir kunda 132 kg pichan yeydi va pichanni 3 kunda tugatadi. Qo‘ylar xuddi shuncha pichanni 9 kunda yeydi. Qo‘ylar bir kunda necha kilogramm pichan yeydi?", "44",
            ["Pichan: $132 \\cdot 3 = 396$ kg.", "Qo‘ylar bir kunda: $396 : 9 = 44$ kg."],
            60, "Otlar bu pichanni 3 kunda, qo‘ylar 9 kunda yeydi.", fig=one(60, 1)),
        ch("A $234 + 728$, B $193 + 893$, U $3375 : 9$, N $253 \\cdot 4$, T $1792 : 8$. 224, 962, 1086, 375, 1012 kataklariga harflarni qo‘ysak, qaysi so‘z chiqadi?",
           ["TABUN", "TUBAN", "BATUN", "TANUB"],
           ["T $224$, A $962$, B $1086$, U $375$, N $1012$.", "224-962-1086-375-1012: T-A-B-U-N."],
           60, "Bu hayvonlar guruhi qanday atalishini toping."),
    ],
)

# 58-mavzu ------------------------------------------------------------
lesson(
    "Sonlarni bo‘lish: amallar tartibi",
    figures=B.figs(61, 62, 63),
    cards=[
        card("Amallar dasturi",
             "Murakkab ifodani hisoblashdan oldin amallar dasturini tuzamiz: avval qavslar ichidagi amallar, "
             "so‘ng chapdan o‘ngga ko‘paytirish va bo‘lish, oxirida qo‘shish va ayirish.\n\n"
             "Masalan, $9000 : 3 : 30 + 8 \\cdot (202 : 2 - 100) = 100 + 8 \\cdot 1 = 108$.",
             61, "Amallar dasturini tuzib, hisoblang."),
        card("Bo‘lishni ko‘paytirish bilan tekshirish",
             "Bo‘linmani bo‘luvchiga ko‘paytirsak, bo‘linuvchi chiqishi kerak.\n\n"
             "$431600 : 830 = 520$, chunki $520 \\cdot 830 = 431600$.",
             61, "so‘ng javobini ko‘paytirish bilan tekshirib"),
    ],
    examples=[
        ex("Apelsinlar",
           "Ikki yashikda jami 40 ta apelsin bor. Har biridan bir xil miqdorda olingach, birinchisida 15 ta, ikkinchisida 9 ta qoldi. Dastlab har birida nechta bo‘lgan?",
           ["Qolgani: $15 + 9 = 24$; olingani: $40 - 24 = 16$.", "Har biridan: $16 : 2 = 8$ ta.", "Birinchisida $15 + 8 = 23$, ikkinchisida $9 + 8 = 17$ ta."],
           "23 ta va 17 ta", 63, "Ikkita yashikka jami 40 ta apelsin solingan.", fig=one(63, 1)),
        ex("Kungaboqar yog‘i",
           "Onam 2000 so‘mdan 3 bog‘ ko‘kat, 6000 so‘mdan 4 kg kartoshka, 12 000 so‘mdan 2 kg guruch va 3 shisha yog‘ oldi. Jami 159 000 so‘m. Bir shisha yog‘ necha so‘m?",
           ["Ko‘kat: $6000$; kartoshka: $24000$; guruch: $24000$. Jami $54000$ so‘m.", "Yog‘ga: $159000 - 54000 = 105000$ so‘m.", "Bir shisha: $105000 : 3 = 35000$ so‘m."],
           "35 000 so‘m", 63, "Barcha xarid 159 000 so‘m", fig=one(63, 2)),
    ],
    qs=[
        ch("O‘simliklar va mevalarni ifodalarning qiymatiga ko‘ra tutashtiring. To‘rtinchi o‘simlik ostida $3549 : 7$ yozilgan. Uning mevasi ostidagi ifoda qaysi?",
           ["$39 \\cdot 13$", "$167 \\cdot 3$", "$26 \\cdot 8$", "$11 \\cdot 55$"],
           ["$3549 : 7 = 507$.", "$39 \\cdot 13 = 507$, $167 \\cdot 3 = 501$, $26 \\cdot 8 = 208$, $11 \\cdot 55 = 605$."],
           61, "Bu mevalar qaysi o‘simlikdan uzib olinganini", fig=one(61, 2)),
        num("$1248 : 6$ ni hisoblang.", "208",
            ["$12 : 6 = 2$; $4 < 6$ — bo‘linmaga 0; $48 : 6 = 8$.", "$1248 : 6 = 208$."],
            61, "Bu mevalar qaysi o‘simlikdan uzib olinganini", fig=one(61, 3)),
        num("Hisoblang: $(40 \\cdot 80) : 100 + (8 \\cdot 70 - 657 \\cdot 0) : 10 - 10 \\cdot (9 \\cdot 3 : 27 + 4)$.", "38",
            ["$3200 : 100 = 32$.", "$(560 - 0) : 10 = 56$.", "$9 \\cdot 3 : 27 + 4 = 1 + 4 = 5$, $10 \\cdot 5 = 50$.", "$32 + 56 - 50 = 38$."],
            61, "Amallar dasturini tuzib, hisoblang."),
        num("$151300 : 170$ ni bajaring.", "890",
            ["Bittadan 0 olib tashlaymiz: $15130 : 17$.", "$151 : 17 = 8$ (q. 15); $153 : 17 = 9$; $0 : 17 = 0$.", "Javob: $890$."],
            61, "so‘ng javobini ko‘paytirish bilan tekshirib"),
        num("$461760 : 1248$ ni bajaring.", "370",
            ["4617 — to‘liqsiz bo‘linuvchi: $1248 \\cdot 3 = 3744$, qoldiq 873.", "8736: $1248 \\cdot 7 = 8736$, qoldiq 0; oxirgi 0 — bo‘linmaga 0.", "Javob: $370$."],
            61, "so‘ng javobini ko‘paytirish bilan tekshirib"),
        num("Bog‘da tushlikkacha 880 kg, tushlikdan keyin 730 kg olma terildi. Bir yashikka 35 kg sig‘sa, nechta yashik kerak?", "46",
            ["Jami: $880 + 730 = 1610$ kg.", "$1610 : 35 = 46$ ta yashik."],
            62, "Bir yashikka 35 kg olma"),
        num("Sabzi uchun ifodani hisoblang: $18046 : 7 - 578$.", "2000",
            ["$18046 : 7 = 2578$.", "$2578 - 578 = 2000$."],
            63, "Yaxlit javoblarni yozib chiqib"),
        num("Yong‘oq uchun ifodani hisoblang: $25512 : 8 + 811$.", "4000",
            ["$25512 : 8 = 3189$.", "$3189 + 811 = 4000$."],
            63, "Yaxlit javoblarni yozib chiqib"),
        num("Piyoz uchun ifodani hisoblang: $173847 : 501 - 47$.", "300",
            ["$173847 : 501 = 347$.", "$347 - 47 = 300$."],
            63, "Yaxlit javoblarni yozib chiqib"),
        num("No‘xat uchun ifodani hisoblang: $284000 : 400 + 90$.", "800",
            ["$2840 : 4 = 710$.", "$710 + 90 = 800$."],
            63, "Yaxlit javoblarni yozib chiqib"),
    ],
)
finish()
