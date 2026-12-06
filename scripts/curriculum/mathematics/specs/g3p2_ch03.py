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
finish()
