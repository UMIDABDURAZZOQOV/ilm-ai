"""Matematika 4-sinf, 3-qism. 101-mavzu, PDF 96–98."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p3", 16, "O‘nli kasr",
      "grade4/g4p3-ch16-onli-kasr.json", first=32)

lab = picture(96, "laboratoriya", (484, 96, 809, 291))
millions = picture(96, "millionlar-jadvali", (107, 398, 784, 639))
line = picture(96, "ondan-ulushlar", (131, 764, 730, 855))
tenths = picture(97, "ondan-birlar-jadvali", (214, 292, 799, 405))
model = picture(97, "ikki-butun-ondan-uch", (271, 438, 744, 544))
reading = picture(97, "onli-sonlar-jadvali", (143, 659, 804, 876))
weights = picture(98, "olchov-diagrammasi", (144, 240, 738, 514))
decimal_quote = "kasr qismi butun qismdan vergul bilan ajratiladi"
write_quote = "Sonlarni raqamlar bilan yozing."
lesson(
    "O‘nli kasr",
    figures=[lab, millions, line, tenths, model, reading, weights],
    cards=[
        card("Vergulning o‘rni", "O‘nli kasrda vergul butun qismni kasr qismidan ajratadi. 2,3 sonida 2 ta butun bor.",
             97, decimal_quote, figs=[lab["id"], tenths["id"]]),
        card("O‘ndan birlar xonasi", "Verguldan keyingi birinchi xona o‘ndan birlar xonasi. 2,3 sonida o‘ndan bir ulush 3 ta.",
             97, "o‘ndan bir ulushdan nechta borligini ko‘rsatadi.", figs=[model["id"], reading["id"]]),
    ],
    examples=[
        ex("Kubchalar qatori",
           "Qirrasi 10 cm bo‘lgan kub qirrasi 1 cm bo‘lgan kubchalarga bo‘lindi. Hammasi bir qatorga terilsa, qator necha metr bo‘ladi?",
           [r"Har qatlamda $10\times10=100$ kubcha bor. 10 ta qatlamda 1 000 kubcha bor.",
            "Qator uzunligi 1 000 cm, ya’ni 10 m."], "10 m", 98, "kubchalarni bir qator qilib tersa"),
    ],
    qs=[
        ch("Jadvalning birinchi satridagi sonni qanday o‘qiymiz?",
           ["O‘ttiz ikki million besh yuz oltmish yetti ming ikki yuz yigirma olti",
            "O‘ttiz ikki million besh yuz yetmish olti ming ikki yuz yigirma olti",
            "O‘ttiz ikki million besh yuz oltmish yetti ming ikki yuz oltmish ikki"],
           ["Millionlar sinfida 32, minglar sinfida 567, birlar sinfida 226 bor."],
           96, "Jadvalga yozilgan sonlarni o‘qing.", fig=millions["id"]),
        ch("$OA$, $OB$ va $OD$ kesmalari $OE$ ning qanday qismlariga teng?",
           [r"$\frac1{10}$, $\frac2{10}$, $\frac5{10}$", r"$\frac1{10}$, $\frac3{10}$, $\frac5{10}$",
            r"$\frac1{10}$, $\frac2{10}$, $\frac4{10}$"],
           ["$OE$ 10 ta teng oraliqdan iborat. $OA$ da 1 ta, $OB$ da 2 ta, $OD$ da 5 ta oraliq bor."],
           96, "OE kesma 10 ta qismga bo‘lingan.", fig=line["id"]),
        num("Yigirma sakkiz butun o‘ndan besh sonini o‘nli kasr shaklida yozing.",
            "28,5", ["Butun qism 28. Verguldan keyin 5 yoziladi.", "Javob 28,5."], 97, write_quote),
        num("Bir yuz olti butun o‘ndan uch sonini raqam bilan yozing.", "106,3",
            ["Butun qism 106. O‘ndan birlar xonasida 3 bor.", "Javob 106,3."], 97, write_quote),
        num("Yetmish butun o‘ndan to‘rt sonini raqam bilan yozing.", "70,4",
            ["Butun qism 70. O‘ndan birlar xonasida 4 bor.", "Javob 70,4."], 97, write_quote),
        ch("Diagrammada 24,7 kg yozuvi bor. Bu sonni qanday o‘qiymiz?",
           ["Yigirma to‘rt butun o‘ndan yetti", "Yigirma yetti butun o‘ndan to‘rt",
            "Yigirma to‘rt butun yuzdan yetti"],
           ["Vergulgacha 24 yozilgan. Verguldan keyingi bitta raqam o‘ndan yettini bildiradi."],
           98, "vaznlarini o‘qing", fig=weights["id"]),
        num(r"$(4\frac5{10}-2\frac8{10})+6\frac7{10}-1\frac9{10}=?$", "6,5",
            [r"Birinchi qavs $1\frac7{10}$. Unga $6\frac7{10}$ ni qo‘shsak, $8\frac4{10}$ bo‘ladi.",
             r"$8\frac4{10}-1\frac9{10}=6\frac5{10}=6{,}5$."], 98, "7. Hisoblang."),
        ch("Matndagi sonlarni tartib bilan yozing. Fil massasi yetti butun o‘ndan besh, uning tishi to‘rt butun o‘ndan bir, jirafa bo‘yi olti butun o‘ndan sakkiz, urg‘ochi jirafaniki to‘rt butun o‘ndan olti.",
           ["7,5 va 4,1 va 6,8 va 4,6", "7,5 va 4,1 va 6,6 va 4,8", "7,5 va 4,01 va 6,8 va 4,6"],
           ["Butun son verguldan oldin keladi.", "O‘ndan birlar tartibda 5, 1, 8 va 6."],
           98, "Matndagi sonlarni toping va ularni o‘nli kasr ko‘rinishida yozing."),
    ],
)

raise SystemExit(finish())
