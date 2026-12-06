"""Matematika 3-sinf, 3-qism: paletka, parallelepiped va kub — kitobdagi 82-88-mavzular. PDF 46-64."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 3)
one = B.one

start("math-uz-g3-p3", 3, "Paletka, parallelepiped va kub",
      "grade3/g3p3-ch03-paletka-parallelepiped.json", first=15)




# 82-mavzu ------------------------------------------------------------
lesson(
    "Yuzni paletka yordamida hisoblash",
    figures=B.figs(46, 47, 48),
    cards=[
        card("Paletka",
             "Paletka — har qanday shaklning yuzini o‘lchash asbobi. U birlik o‘lchov sifatida olingan kvadratchalarga bo‘lingan shaffof plastinka.\n\n"
             "Paletka o‘rniga daftar kataklaridan ham foydalanish mumkin.",
             47, "Paletka - har qanday shaklning", figs=[one(46, 1), one(46, 3), one(46, 4)]),
        card("Taxminiy hisoblash algoritmi",
             "1) Shaklni paletka bilan to‘liq yopamiz. 2) Shakl ichida to‘liq yotgan kvadratlarni sanaymiz. 3) Shaklni qisman qoplaydigan kvadratlarni sanaymiz. "
             "4) To‘liq kvadratlar soniga qisman kvadratlar sonining yarmini qo‘shamiz.\n\n"
             "Rasmdagi doira: 16 ta to‘liq, 20 ta qisman kvadrat: $16 + 20 : 2 = 26$ katak.",
             47, "To‘liq kvadratlar soniga to‘liq", figs=[one(47, 1), one(47, 2)]),
    ],
    examples=[
        ex("Mozaika yuzi",
           "Mozaika 11 qator, har birida 11 tadan plitkadan iborat. Bitta plitkaning yuzi 10 cm². Naqshda nechta plitka bor va butun naqshning yuzi qancha?",
           ["Plitkalar: $11 \\cdot 11 = 121$ ta.", "Yuzi: $121 \\cdot 10 = 1210$ cm²."],
           "121 ta plitka, 1210 cm²", 46, "Agar bitta plitkaning yuzi", fig=one(46, 2)),
        ex("Toshlar zanjiri",
           "129 ta toshdan iborat zanjir «oq, kulrang, qora» tartibida takrorlanadi. Oxiridan sanaganda 18-tosh qanday rangda?",
           ["$129 = 43 \\cdot 3$, demak zanjir qora tosh bilan tugaydi.", "Oxiridan: qora, kulrang, oq, qora, kulrang, oq, ... — har 3-tosh oq.", "18 soni 3 ga bo‘linadi, demak 18-tosh oq."],
           "Oq", 48, "Oxiridan boshlab sanaganda"),
    ],
    qs=[
        num("Sxemada $x$ 4 ta teng bo‘lakdan biri, butun kesma $5691 - 2115$. $x$ ni toping.", "894",
            ["$5691 - 2115 = 3576$.", "$x = 3576 : 4 = 894$; tekshirish: $894 \\cdot 4 = 3576$."],
            48, "Sxemalar bo‘yicha masalalar tuzing", fig=one(48, 1)),
        num("Sxemada $y$ 7 ta teng bo‘lakdan biri, butun kesma $7526 + 1938$. $y$ ni toping.", "1352",
            ["$7526 + 1938 = 9464$.", "$y = 9464 : 7 = 1352$; tekshirish: $1352 \\cdot 7 = 9464$."],
            48, "Sxemalar bo‘yicha masalalar tuzing"),
        num("Mozaikaga 354 ta feruza plitka kerak — bu ko‘k plitkadan 127 ta ko‘p. Ko‘k plitka nechta?", "227",
            ["Feruza ko‘kdan 127 ta ko‘p.", "Ko‘k: $354 - 127 = 227$ ta."],
            48, "Mozaika uchun unga 354ta feruza"),
        num("Feruza plitka 354 ta, bu ko‘kdan 127 ta ko‘p va oqdan 207 ta kam. Mozaikaga jami nechta plitka kerak?", "1142",
            ["Ko‘k: $354 - 127 = 227$; oq: $354 + 207 = 561$.", "Jami: $354 + 227 + 561 = 1142$ ta."],
            48, "Mozaika uchun unga qancha plitka"),
        num("Hisoblang: $261783 + 193740$.", "455523",
            ["Yuzlar va minglar bo‘yicha qo‘shamiz.", "$261783 + 193740 = 455523$."],
            48, "Ifodalarni hisoblang va mos harflar"),
        num("Hisoblang: $543100 - 291928$.", "251172",
            ["Xonalab ayiramiz.", "$543100 - 291928 = 251172$."],
            48, "Ifodalarni hisoblang va mos harflar"),
        num("Hisoblang: $308 \\cdot 71$.", "21868",
            ["$308 \\cdot 70 = 21560$, $308 \\cdot 1 = 308$.", "$21560 + 308 = 21868$."],
            48, "Ifodalarni hisoblang va mos harflar"),
        num("Hisoblang: $98956 : 11$.", "8996",
            ["$11 \\cdot 9000 = 99000$ — bu 44 ga ko‘p.", "$44 : 11 = 4$, demak $9000 - 4 = 8996$."],
            48, "Ifodalarni hisoblang va mos harflar"),
        num("Hisoblang: $471000 : 6$.", "78500",
            ["$471000 : 6 = 78500$.", "Tekshirish: $78500 \\cdot 6 = 471000$."],
            48, "Ifodalarni hisoblang va mos harflar"),
        ch("Umida dekabr va yanvar oylarida har kuni olmosli mozaika tikdi: dekabrda kuniga 40 minut, yanvarda 50 minut. Jami qancha vaqt sarfladi?",
           ["46 soat 30 minut", "45 soat", "90 soat", "31 soat 30 minut"],
           ["Ikkala oyda 31 kundan: $31 \\cdot 40 = 1240$ min, $31 \\cdot 50 = 1550$ min.", "Jami $2790$ min; $2790 : 60 = 46$ (qoldiq 30) — 46 soat 30 minut."],
           48, "Umida necha soat vaqt sarflagan"),
    ],
)
finish()
