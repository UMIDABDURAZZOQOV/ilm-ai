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
finish()
