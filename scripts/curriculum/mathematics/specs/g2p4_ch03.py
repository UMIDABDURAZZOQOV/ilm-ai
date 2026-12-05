"""Matematika 2-sinf, 4-qism: takrorlash, yakuniy dars va mantiqiy topshiriqlar — kitobdagi 147-149-mavzular, yakuniy dars va mantiqiy topshiriqlar, 33-darsdan boshlab. PDF 69-82."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 4)
one = B.one

start("math-uz-g2-p4", 2, "Takrorlash va mantiqiy topshiriqlar",
      "grade2/g2p4-ch03-takrorlash-mantiqiy.json", first=33)


# 147-mavzu ------------------------------------------------------------
lesson(
    "Takrorlash: kasblar va masalalar",
    figures=B.figs(69, 70),
    cards=[
        card("Sxema bo‘yicha masala",
             "Sxema masaladagi miqdorlarni kesmalar bilan ko‘rsatadi. “Ko‘p” bo‘lsa — qo‘shamiz, “kam” bo‘lsa — ayiramiz, “marta ko‘p” bo‘lsa — ko‘paytiramiz.\n\n"
             "Masalan, pirojniylar 46 ta, kruassanlar 25 ta ko‘p: $46 + 25 = 71$; hammasi $46 + 71 = 117$.",
             69, "Sxema bo‘yicha masala tuzing.", figs=[one(69, 2)]),
        card("Tenglamalarni takrorlaymiz",
             "Noma’lum bo‘linuvchi = bo‘linma · bo‘luvchi; noma’lum ko‘paytuvchi = ko‘paytma : ma’lum ko‘paytuvchi.\n\n"
             "$x : 5 = 100 \\Rightarrow x = 500$; $x \\cdot 40 = 400 \\Rightarrow x = 10$.",
             70, "Tenglamalarni yeching. x : 5 = 100"),
    ],
    examples=[
        ex("To‘garaklar",
           "75 nafar o‘quvchi ijodiy to‘garakda: 48 nafari tasviriy san’at, 15 nafari teatr, qolganlari kulolchilik to‘garagida. Kulolchilik to‘garagida necha nafar o‘quvchi bor?",
           ["$48 + 15 = 63$.", "$75 - 63 = 12$."],
           "12 nafar", 69, "Ikkinchi sinflarning 75 nafar o‘quvchisi ijodiy to‘garakda"),
    ],
    qs=[
        num("Rasmdagi a) sxema: pirojniylar 46 ta, kruassanlar 25 ta ko‘p. Hammasi bo‘lib nechta pishiriq?", "117",
            ["Kruassanlar: $46 + 25 = 71$.", "Hammasi: $46 + 71 = 117$."], 69,
            "Sxema bo‘yicha masala tuzing.", fig=one(69, 2)),
        num("Rasmdagi b) sxema: jami 27 kg. Un 5 kg, shakar undan 4 marta ko‘p. Yong‘oq necha kilogramm?", "2",
            ["Shakar: $5 \\cdot 4 = 20$ kg.", "Yong‘oq: $27 - 5 - 20 = 2$ kg."], 69,
            "Sxema bo‘yicha masala tuzing.", fig=one(69, 2)),
        ch("Ekskursiyalar sonini o‘sish tartibida joylashtiring: 214, 241, 201, 211, 125, 152.",
           ["125, 152, 201, 211, 214, 241", "125, 152, 211, 201, 214, 241", "152, 125, 201, 211, 241, 214", "241, 214, 211, 201, 152, 125"],
           ["Avval yuzliklar: 1 yuzlikli — 125, 152; 2 yuzlikli — qolganlari.", "So‘ng o‘nliklar va birliklar: 201, 211, 214, 241."], 69,
           "Bu barcha sonlarni o‘sish tartibida joylashtiring."),
        num("Rasmdagi uylar: birinchisida 140 ta xonadon, ikkinchisida 70 ta kam, uchinchisida ikkinchisidan 3 marta ko‘p. Uchinchi uyda nechta xonadon bor?", "210",
            ["Ikkinchi uy: $140 - 70 = 70$.", "Uchinchi uy: $70 \\cdot 3 = 210$."], 70,
            "Rasm bo‘yicha masala tuzing.", fig=one(70, 1)),
        num("Tenglamani yeching: $600 : x = 60$.", "10",
            ["$x = 600 : 60 = 10$."], 70, "Tenglamalarni yeching. x : 5 = 100"),
        num("Tenglamani yeching: $10 \\cdot x = 1000$.", "100",
            ["$x = 1000 : 10 = 100$."], 70, "Tenglamalarni yeching. x : 5 = 100"),
        num("Tikuvchida 38 m yashil va 26 m sariq mato bor. Barchasidan 8 ta choyshab tikdi. Har bir choyshabga necha metr mato ketgan?", "8",
            ["$38 + 26 = 64$ m.", "$64 : 8 = 8$ m."], 70, "Har bir choyshabga necha metr mato ketgan?"),
    ])

# 148-mavzu ------------------------------------------------------------
lesson(
    "Takrorlash: miyani mashq qildiramiz",
    figures=B.figs(71, 72),
    cards=[
        card("Sonli nurdagi qonuniyat",
             "Sonli nurda belgilangan sonlar: 0, 10, 30, 60, 100. Ularning orasidagi farqlar 10, 20, 30, 40 — har safar 10 ga ortadi. Keyingi farq 50, demak navbatdagi son $100 + 50 = 150$.",
             71, "Qonuniyatni aniqlang va sonli nurda qanday son oxirgi", figs=[one(71, 2)]),
        card("Harfli ifodalar",
             "Sotilgan $a$ ta va qolgan $b$ ta tovar — dastlab $a + b$ ta bo‘lgan. Narxi ikki marta arzon — $k : 2$. Bitta koptok $f$ so‘m bo‘lsa, 6 tasi — $f \\cdot 6$.",
             72, "Shunday 6 ta koptok uchun qancha pul"),
    ],
    examples=[
        ex("Velosipedchilar",
           "Birinchi velosipedchi 12 km yurdi, ikkinchisi 6 km ko‘p yurdi. Ikkalasi birgalikda necha kilometr yurgan?",
           ["Ikkinchisi: $12 + 6 = 18$ km.", "Birgalikda: $12 + 18 = 30$ km."],
           "30 km", 72, "Sxema bo‘yicha masala tuzing."),
    ],
    qs=[
        num("Rasmdagi jadval: 1-jamoa 3 ta daraxtning har biridan 23 tadan narsa topdi. Jamoa jami nechta narsa topgan?", "69",
            ["$23 \\cdot 3 = 69$."], 71, "Har bir jamoa bog‘dagi daraxtlardan nechta narsa topgan?", fig=one(71, 1)),
        num("Rasmdagi jadval: 1-jamoa 23 tadan 3 daraxtdan, 2-jamoa 41 tadan 2 daraxtdan, 3-jamoa 33 tadan 2 daraxtdan narsa topdi. Hammasi bo‘lib nechta narsa?", "217",
            ["$23 \\cdot 3 = 69$, $41 \\cdot 2 = 82$, $33 \\cdot 2 = 66$.", "$69 + 82 + 66 = 217$."], 71,
            "Jamoalar hammasi bo‘lib nechta narsa topganlar?", fig=one(71, 1)),
        num("Rasmdagi sonli nur: 0, 10, 30, 60, 100, ?. Oxirgi bo‘linmaga qaysi son mos keladi?", "150",
            ["Farqlar: 10, 20, 30, 40.", "Keyingi farq 50: $100 + 50 = 150$."], 71,
            "Qonuniyatni aniqlang va sonli nurda qanday son oxirgi", fig=one(71, 2)),
        ch("Hisoblamasdan eng katta qiymatli ifodani toping.",
           ["$100 \\cdot (40 + 40)$", "$30 \\cdot 100$", "$140 \\cdot 5$", "$290 - 12$"],
           ["$100 \\cdot 80 = 8000$.", "$30 \\cdot 100 = 3000$, $140 \\cdot 5 = 700$, $290 - 12 = 278$."], 71,
           "Hisoblamasdan eng katta qiymatga ega bo‘lgan ifodani toping."),
        ch("Sport kostyumi $k$ so‘m, krossovka undan ikki marta arzon. Krossovka narxi qaysi ifoda?",
           ["$k : 2$", "$k \\cdot 2$", "$k - 2$", "$k + 2$"],
           ["Ikki marta arzon — 2 ga bo‘lamiz."], 72, "Krossovkalar narxi sport kastumlari narxidan ikki marta"),
        num("Rasmdagi sxema: birinchi velosipedchi 12 km, ikkinchisi 6 km ko‘p yurdi. Jami necha kilometr?", "30",
            ["$12 + 6 = 18$.", "$12 + 18 = 30$ km."], 72, "Sxema bo‘yicha masala tuzing.", fig=one(72, 1)),
        num("Rasmdagi topishmoq: ikki g‘ildirak 16 ga teng, uchta ikki g‘ildirakli velosiped 66 ga teng. Uch g‘ildirakli velosiped nechaga teng?", "30",
            ["Bitta g‘ildirak: $16 : 2 = 8$.", "Bitta velosiped: $66 : 3 = 22$, ramasi $22 - 16 = 6$.",
             "Uch g‘ildirakli: $8 \\cdot 3 + 6 = 30$."], 72, "O‘yiab ko‘ring. O + O = 16", fig=one(72, 2)),
        num("Hisoblang: $7 \\cdot 45$.", "315",
            ["$7 \\cdot 40 + 7 \\cdot 5 = 280 + 35 = 315$."], 72, "7. Hisoblang. 42 - 5"),
        num("Hisoblang: $34 \\cdot 7$.", "238",
            ["$30 \\cdot 7 + 4 \\cdot 7 = 210 + 28 = 238$."], 72, "7. Hisoblang. 42 - 5"),
    ])
finish()
