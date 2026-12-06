"""Matematika 3-sinf, 3-qism: massa va uzunlik birliklari — kitobdagi 69-74-mavzular. PDF 5-22."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 3)
one = B.one

start("math-uz-g3-p3", 1, "Massa va uzunlik birliklari",
      "grade3/g3p3-ch01-massa-uzunlik.json", first=1)


# 69-mavzu ------------------------------------------------------------
lesson(
    "Kilogramm va gramm",
    figures=B.figs(5, 6, 7),
    cards=[
        card("Gramm",
             "Yengil jismlarning massasini kichikroq birlik — grammlarda o‘lchaymiz.\n\n"
             "Bir kilogramm ming grammga teng: 1 kg $= 1000$ g.",
             5, "Yengil jismlarning massasini", figs=[one(5, 1), one(5, 2), one(5, 3)]),
        card("Grammga o‘tkazish",
             "Kilogrammni grammga o‘tkazish uchun uni 1000 ga ko‘paytiramiz va qolgan grammlarni qo‘shamiz: 3 kg 200 g $= 3000 + 200 = 3200$ g.\n\n"
             "Massalarni taqqoslash yoki qo‘shish uchun avval ularni bir xil birlikka keltiramiz.",
             5, "Grammlarda ifodalang va massalarning", figs=[one(6, 2)]),
    ],
    examples=[
        ex("Massalar bilan amallar",
           "Grammlarga aylantirib hisoblang: (6 kg 87 g + 1 kg 242 g) · 2.",
           ["6 kg 87 g $= 6087$ g, 1 kg 242 g $= 1242$ g.", "$6087 + 1242 = 7329$ g.", "$7329 \\cdot 2 = 14658$ g $= 14$ kg 658 g."],
           "14 kg 658 g", 7, "Grammlarga aylantiring va hisoblang."),
        ex("Xalta yetadimi?",
           "Aziza 1 kg 500 g olma, 1 kg 200 g olcha va olcha qancha bo‘lsa shuncha qulupnay oldi. Hammasini 5 kg ga mo‘ljallangan xaltada olib keta oladimi?",
           ["Grammlarda: $1500 + 1200 + 1200 = 3900$ g.", "5 kg $= 5000$ g, $3900 < 5000$."],
           "Ha, mevalar 3 kg 900 g, bu 5 kg dan kam", 7, "U xarid qilgan barcha"),
    ],
    qs=[
        ch("Massalarni o‘sish tartibida joylashtiring: 20 kg, 200 g, 3000 g, 2 kg, 3 kg 200 g.",
           ["200 g, 2 kg, 3000 g, 3 kg 200 g, 20 kg", "200 g, 3000 g, 2 kg, 3 kg 200 g, 20 kg", "2 kg, 200 g, 3000 g, 20 kg, 3 kg 200 g", "200 g, 2 kg, 3 kg 200 g, 3000 g, 20 kg"],
           ["Grammlarda: 20 000, 200, 3000, 2000, 3200.", "O‘sish tartibida: 200, 2000, 3000, 3200, 20 000."],
           5, "Grammlarda ifodalang va massalarning"),
        num("Qizlar xaridlarni ko‘tarib kelishdi: 2 kg 960 g, 4 kg 280 g, 3 kg 750 g va 2 kg 460 g. Xaridning umumiy massasi necha gramm?", "13450",
            ["Grammlarda: $2960 + 4280 + 3750 + 2460$.", "$2960 + 4280 = 7240$, $7240 + 3750 = 10990$, $10990 + 2460 = 13450$ g, ya’ni 13 kg 450 g."],
            6, "Xaridning unumiy massasi qanday?", fig=one(6, 1)),
        num("Grammlarga aylantirib hisoblang: 4 kg 309 g + 2 kg 293 g.", "6602",
            ["$4309 + 2293$.", "$= 6602$ g, ya’ni 6 kg 602 g."],
            6, "Grammlarga aylantiring va ularni hisoblang."),
        num("Grammlarga aylantirib hisoblang: 3 kg 227 g : 7.", "461",
            ["3 kg 227 g $= 3227$ g.", "$3227 : 7 = 461$ g."],
            6, "Grammlarga aylantiring va ularni hisoblang."),
        num("Bir xalta shakar 1 kg 980 g, tariq undan 3 marta yengil. Bir xalta un shakar va tariq birgalikda qancha bo‘lsa, shuncha. Un necha gramm?", "2640",
            ["Shakar: 1980 g; tariq: $1980 : 3 = 660$ g.", "Un: $1980 + 660 = 2640$ g, ya’ni 2 kg 640 g."],
            6, "Bir xalta shakarning massasi"),
        num("$\\square - \\square \\cdot \\square + \\square = 72$. Sxemada: o‘rtadagi ko‘paytma 56, birinchi sondan uni ayirsak 9, unga oxirgi sonni qo‘shsak 72. Birinchi son qaysi?", "65",
            ["$\\square - 56 = 9$, demak birinchi son $9 + 56 = 65$.", "Oxirgi son: $72 - 9 = 63$."],
            7, "Bo‘sh kataklarga tushirib qoldirilgan", fig=one(7, 1)),
        num("$(\\square - \\square) \\cdot \\square + \\square = 100$. Sxemada: ayirma 9, ko‘paytma 54, natija 100. Oxirgi qo‘shiluvchi qaysi?", "46",
            ["$9 \\cdot \\square = 54$, ko‘paytuvchi $54 : 9 = 6$.", "$54 + \\square = 100$, oxirgi son $100 - 54 = 46$."],
            7, "Bo‘sh kataklarga tushirib qoldirilgan"),
        ch("Qavslarni qayerga qo‘ysak, $24 + 40 : 8 - 3 \\cdot 9$ ning qiymati 96 bo‘ladi?",
           ["$24 + 40 : (8 - 3) \\cdot 9$", "$(24 + 40) : 8 - 3 \\cdot 9$", "$(24 + 40 : 8 - 3) \\cdot 9$", "$24 + (40 : 8 - 3) \\cdot 9$"],
           ["$8 - 3 = 5$, $40 : 5 = 8$, $8 \\cdot 9 = 72$.", "$24 + 72 = 96$."],
           7, "qiymati 96 ga teng"),
        num("Tarozilar muvozanatda: uchburchak + shar = 2 ta shar + kvadrat; uchburchak = 5 ta shar. 5 ta kvadrat nechta sharga teng?", "20",
            ["Birinchi tarozidan: uchburchak = shar + kvadrat.", "$5$ shar $=$ shar $+$ kvadrat, demak kvadrat $= 4$ shar.", "5 ta kvadrat $= 5 \\cdot 4 = 20$ shar."],
            7, "5 ta kvadratning massasini", fig=one(7, 2)),
        num("Hisoblang: 5 kg 781 g : (480 − 21 · 17). Javobni grammda yozing.", "47",
            ["$21 \\cdot 17 = 357$, $480 - 357 = 123$.", "$5781 : 123 = 47$ g."],
            7, "Grammlarga aylantiring va hisoblang."),
    ],
)
finish()
