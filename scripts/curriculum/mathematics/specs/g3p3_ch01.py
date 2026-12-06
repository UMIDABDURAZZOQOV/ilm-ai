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

# 70-mavzu ------------------------------------------------------------
lesson(
    "Tonna va sentner",
    figures=B.figs(8, 9, 10),
    cards=[
        card("Tonna va sentner",
             "Og‘ir jismlarning massasini katta birliklar — tonna (t) va sentnerlarda (q) o‘lchaymiz.\n\n"
             "1 t $= 1000$ kg, 1 q $= 100$ kg, 1 t $= 10$ q.",
             8, "Og‘ir jismlarning massasini katta", figs=[one(8, 1), one(8, 3)]),
        card("Netto",
             "«Netto» — idishsiz, qadoqsiz sof massa.\n\n"
             "Netto $=$ idish bilan birga massa $-$ idishning massasi.",
             9, "so‘zi yashik ichidagi narsaning", figs=[one(9, 2)]),
    ],
    examples=[
        ex("Tonna va sentner bilan amal",
           "Hisoblang: (5 t − 9 q 44 kg) : 4.",
           ["5 t $= 5000$ kg, 9 q 44 kg $= 944$ kg.", "$5000 - 944 = 4056$ kg.", "$4056 : 4 = 1014$ kg."],
           "1014 kg", 10, "Hisoblang. 4 q 7 kg"),
        ex("Jo‘natma",
           "Onam 3 kg 270 g yong‘oq, undan 1 kg 150 g ko‘p mayiz, mayizdan 960 g kam o‘rik qo‘ydi. Jo‘natma 10 kg dan oshmasligi kerak. Qoidaga amal qilinganmi?",
           ["Mayiz: $3270 + 1150 = 4420$ g; o‘rik: $4420 - 960 = 3460$ g.", "Jami: $3270 + 4420 + 3460 = 11150$ g $= 11$ kg 150 g.", "$11$ kg 150 g $> 10$ kg."],
           "Yo‘q, jo‘natma 11 kg 150 g — 10 kg dan oshib ketgan", 10, "Onam qarindoshlari uchun"),
    ],
    qs=[
        ch("Samolyot $28 \\cdot (36 + 42) - 1178$, yuk mashinasi $(95 - 78) \\cdot 79 + 1629$, kema $5978 - (768 : 4 + 1782)$. Qutilar: 2972, 4004, 1006. Kemada qaysi quti tashiladi?",
           ["4004", "2972", "1006", "1178"],
           ["Samolyot: $28 \\cdot 78 - 1178 = 1006$; mashina: $17 \\cdot 79 + 1629 = 2972$.", "Kema: $768 : 4 = 192$, $192 + 1782 = 1974$, $5978 - 1974 = 4004$."],
           8, "Har bir yuk qaysi transportda", fig=one(8, 2)),
        num("1 700 kg necha sentner bo‘ladi?", "17",
            ["1 q $= 100$ kg.", "$1700 : 100 = 17$ q."],
            8, "Berilgan o‘lchov birligiga"),
        num("320 q necha tonna bo‘ladi?", "32",
            ["1 t $= 10$ q.", "$320 : 10 = 32$ t."],
            8, "Berilgan o‘lchov birligiga"),
        num("Hisoblang: 7 t − 21 q. Javobni kilogrammda yozing.", "4900",
            ["7 t $= 7000$ kg, 21 q $= 2100$ kg.", "$7000 - 2100 = 4900$ kg."],
            9, "Qulay massa birliklarida hisoblang."),
        ch("O‘sish tartibida joylashtiring: 20 kg, 20 q, 20 t, 240 kg, 8 kg, 800 kg.",
           ["8 kg, 20 kg, 240 kg, 800 kg, 20 q, 20 t", "8 kg, 20 kg, 20 q, 240 kg, 800 kg, 20 t", "20 t, 20 q, 800 kg, 240 kg, 20 kg, 8 kg", "8 kg, 20 kg, 240 kg, 20 q, 800 kg, 20 t"],
           ["Kilogrammda: 20, 2000, 20 000, 240, 8, 800.", "O‘sish tartibida: 8, 20, 240, 800, 2000, 20 000."],
           9, "a) o‘sish tartibida:"),
        num("Dastgohning massasi 2 q 86 kg, yog‘och yashik undan 11 marta yengil. Umumiy yuk necha kilogramm?", "312",
            ["Dastgoh: 286 kg; yashik: $286 : 11 = 26$ kg.", "Jami: $286 + 26 = 312$ kg."],
            9, "Massasi 2q 86 kg", fig=one(9, 1)),
        num("Yashik bilan olmaning massasi 31 kg 200 g, yashikning massasi 3 kg 600 g. Olmaning netto massasi necha gramm?", "27600",
            ["$31200 - 3600 = 27600$ g.", "Bu 27 kg 600 g."],
            9, "Olmaning sof massasini toping."),
        num("Baliqning netto massasi $(5680 \\cdot 420 + 5789400) : 5000 - 1495$ g, bankaning massasi $(71 \\cdot 5010 - 355455) : 15$ g. Konservaning umumiy massasi necha gramm?", "157",
            ["Baliq: $(2385600 + 5789400) : 5000 - 1495 = 1635 - 1495 = 140$ g.", "Banka: $(355710 - 355455) : 15 = 255 : 15 = 17$ g.", "Jami: $140 + 17 = 157$ g."],
            9, "Agar baliqning netto massasi"),
        ch("8 kg jo‘natma: mashina — har kg uchun 67 000 so‘m; samolyot — 100 000 so‘m + har kg uchun 23 000 so‘m; poyezd — hammasi uchun 300 000 so‘m. Eng arzoni qaysi?",
           ["Samolyot — 284 000 so‘m", "Mashina — 536 000 so‘m", "Poyezd — 300 000 so‘m", "Hammasi bir xil"],
           ["Mashina: $8 \\cdot 67000 = 536000$; samolyot: $100000 + 8 \\cdot 23000 = 284000$.", "Poyezd: 300 000. Eng arzoni — samolyot."],
           10, "eng arzon yetkazib berish", fig=one(10, 1)),
        num("Hisoblang: 3 · (7 kg 24 g − 5 kg 9 g). Javobni grammda yozing.", "6045",
            ["$7024 - 5009 = 2015$ g.", "$3 \\cdot 2015 = 6045$ g."],
            10, "Hisoblang. 4 q 7 kg"),
    ],
)

# 71-mavzu ------------------------------------------------------------
lesson(
    "Massa birliklari",
    figures=B.figs(11, 12, 13),
    cards=[
        card("Massa birliklari zanjiri",
             "Massa gramm, kilogramm, sentner va tonnalarda o‘lchanadi.\n\n"
             "1 kg $= 1000$ g, 1 q $= 100$ kg, 1 t $= 10$ q $= 1000$ kg. Uzuk grammlarda, qop kilogrammlarda, mashina tonnalarda o‘lchanadi.",
             11, "kilogramm, sentner va tonnalarda", figs=[one(11, 1), one(11, 2), one(11, 3)]),
        card("Kichik birlikka o‘tkazish",
             "Murakkab massalar bilan hisoblashda hammasini eng kichik birlikka o‘tkazamiz.\n\n"
             "5 t − 9 q 71 kg $= 5000 - 971 = 4029$ kg.",
             11, "Eng kichik o‘lchov birligiga"),
    ],
    examples=[
        ex("Tenglama",
           "Tenglamani yeching: $y : 3 = $ 2 t 2 q 67 kg + 123 kg.",
           ["2 t 2 q 67 kg $= 2267$ kg; $2267 + 123 = 2390$ kg.", "$y = 2390 \\cdot 3 = 7170$ kg."],
           "$y = 7170$ kg", 11, "Tenglamalarni yeching."),
        ex("Sehrli kvadrat",
           "Birinchi qator: 7, ?, 10 (yig‘indi 32). Ikkinchi qator: ?, 8, 9 (32). Ustunlar yig‘indisi 32, 34, 33. Bo‘sh kataklarni to‘ldiring.",
           ["1-qator: $32 - 7 - 10 = 15$; 2-qator: $32 - 8 - 9 = 15$.", "1-ustun: $32 - 7 - 15 = 10$; 2-ustun: $34 - 15 - 8 = 11$; 3-ustun: $33 - 10 - 9 = 14$.",
            "Tekshirish: $10 + 11 + 14 = 35$."],
           "15, 15, 10, 11, 14", 13, "Kim o‘zining sehrli kvadratini", fig=one(13, 1)),
    ],
    qs=[
        num("720 q necha tonna bo‘ladi?", "72",
            ["1 t $= 10$ q.", "$720 : 10 = 72$ t."],
            11, "Berilgan massa birliklarida ifodalang."),
        num("56 q 73 kg necha kilogramm bo‘ladi?", "5673",
            ["56 q $= 5600$ kg.", "$5600 + 73 = 5673$ kg."],
            11, "Berilgan massa birliklarida ifodalang."),
        num("Hisoblang: 45 kg 29 g − 29 kg 342 g. Javobni grammda yozing.", "15687",
            ["$45029 - 29342$.", "$= 15687$ g, ya’ni 15 kg 687 g."],
            11, "Eng kichik o‘lchov birligiga"),
        num("Tenglamani yeching: $x \\cdot 4 = $ 5 t 18 kg − 3 q 26 kg. Javobni kilogrammda yozing.", "1173",
            ["$5018 - 326 = 4692$ kg.", "$x = 4692 : 4 = 1173$ kg."],
            11, "Tenglamalarni yeching."),
        ch("Kran 30 t gacha ko‘taradi. Yuk: 6 ta g‘isht bloki (1110 kg dan), 4 ta beton plita (6 t 500 kg dan), 18 qop qum (50 kg dan). Kran bu yukni ko‘tara oladimi?",
           ["Yo‘q, yuk 33 560 kg — 30 t dan og‘ir", "Ha, yuk 29 560 kg", "Ha, yuk roppa-rosa 30 t", "Yo‘q, yuk 40 t"],
           ["G‘isht: $6 \\cdot 1110 = 6660$; plita: $4 \\cdot 6500 = 26000$; qum: $18 \\cdot 50 = 900$ kg.", "Jami $33560$ kg $> 30000$ kg."],
           12, "Kranning yuk ko‘tarish quvvati", fig=one(12, 1)),
        ch("Taqqoslang: $(30075 + 2375) + 4016$ va $30075 + (2375 + 4019)$.",
           ["$<$", "$>$", "$=$", "Taqqoslab bo‘lmaydi"],
           ["Ikkalasida 30 075 va 2375 bor.", "$4016 < 4019$, demak chap tomon kichik."],
           12, "Ifodalarni taqqoslang."),
        ch("$567234 : 9 + 24 \\cdot (83668 - 82474)$ ni amallar tartibida hisoblang. Natijalar: L 1194, I 63026, F 28656, T 91682. Qaysi ko‘targich nomi chiqadi?",
           ["LIFT", "FILT", "TILF", "LFIT"],
           ["Qavs: $83668 - 82474 = 1194$ (L); bo‘lish: $567234 : 9 = 63026$ (I).", "Ko‘paytirish: $24 \\cdot 1194 = 28656$ (F); qo‘shish: $63026 + 28656 = 91682$ (T)."],
           12, "qanday ko‘targichlarning nomi", fig=one(12, 2)),
        ch("$(123 - 4 \\cdot 8) \\cdot 3 : 7 + 16 + (48 - 27 - 6) \\cdot 5$ ni amallar tartibida hisoblang. Har bir natijaga jadvaldagi harfni qo‘ysak, qaysi so‘z chiqadi?",
           ["ESKALATOR", "ESKALTORA", "SEKALATOR", "ESKOLATAR"],
           ["Qavslar: 32 E, 91 S; 21 K, 15 A.", "So‘ng: 273 L, 39 A, 75 T, 55 O, 130 R — E-S-K-A-L-A-T-O-R."],
           12, "qanday ko‘targichlarning nomi"),
        num("Lift 500 kg ko‘taradi. Unda massasi 85 kg, 92 kg va 103 kg bo‘lgan uch quruvchi bor. Ular 20 kg li qopdan nechta sement olishlari mumkin?", "11",
            ["Quruvchilar: $85 + 92 + 103 = 280$ kg.", "Qolgan: $500 - 280 = 220$ kg; $220 : 20 = 11$ qop."],
            13, "Agar bir qop sementning massasi"),
        num("Lift 1600 kg ko‘taradi. Unga 25 kg li 32 qop shakar va 20 kg li 48 yashik yog‘ yuklandi. Me’yordan necha kilogramm ortiq yuk ortilgan?", "160",
            ["Shakar: $32 \\cdot 25 = 800$ kg; yog‘: $48 \\cdot 20 = 960$ kg.", "Jami: $1760$ kg; $1760 - 1600 = 160$ kg ortiq."],
            13, "Liftning yuk ko‘tarish quvvati"),
    ],
)
finish()
