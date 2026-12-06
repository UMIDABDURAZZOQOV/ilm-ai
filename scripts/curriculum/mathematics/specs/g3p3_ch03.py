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

# 83-mavzu ------------------------------------------------------------
lesson(
    "Paletka: rangtasvir va xaritalar",
    figures=B.figs(49, 50, 51),
    cards=[
        card("Paletka bilan yuz",
             "Paletkadagi har bir kvadrat 1 cm² bo‘lsa, shaklning yuzi taxminan: to‘liq kvadratlar soni $+$ qisman kvadratlar sonining yarmi.\n\n"
             "Rassomlar ham xomaki nusxani kataklar bo‘yicha katta devorga ko‘chiradi.",
             49, "Paletkadagi kvadratning", figs=[one(49, 1), one(49, 2), one(49, 3), one(49, 4)]),
        card("O‘lchov birligini tanlash",
             "Yuz o‘lchovi shaklni bo‘sh joy qoldirmay qoplashi kerak.\n\n"
             "Doiralar orasida bo‘sh joylar qoladi, kvadrat yoki uchburchaklar esa shaklni zich qoplaydi — ular bilan yuz aniqroq o‘lchanadi.",
             50, "Tomning yuzini o‘lchash uchun", figs=[one(51, 2), one(51, 3)]),
    ],
    examples=[
        ex("Eni va perimetr",
           "To‘g‘ri to‘rtburchakning yuzi 820 cm², bo‘yi 41 cm. Uning eni va perimetrini toping.",
           ["Eni: $820 : 41 = 20$ cm.", "Perimetr: $(41 + 20) \\cdot 2 = 122$ cm."],
           "Eni 20 cm, perimetri 122 cm", 50, "To‘g‘ri to‘rtburchakning yuzi 820"),
        ex("Natyurmortlar",
           "Jadvalda: natyurmort rasmlari $x - 118$ ta bor edi, 215 tasi sotildi, 256 tasi qoldi. $x$ ni toping.",
           ["Tenglama: $(x - 118) - 215 = 256$.", "$x - 118 = 256 + 215 = 471$.", "$x = 471 + 118 = 589$."],
           "$x = 589$", 50, "Jadval bo‘yicha uchta tenglama", fig=one(50, 2)),
    ],
    qs=[
        ch("Tomning yuzini Madina doiralar bilan, Aziza uchburchaklar bilan o‘lchadi. Kim aniqroq o‘lchagan?",
           ["Aziza — uchburchaklar tomni bo‘sh joysiz qoplaydi", "Madina — doiralar chiroyliroq", "Ikkalasi bir xil aniq", "Hech biri — faqat kvadrat bilan o‘lchash mumkin"],
           ["Doiralar orasida bo‘sh joylar qolib ketadi.", "Uchburchaklar tomni zich qoplaydi, demak Azizaning o‘lchovi aniqroq."],
           50, "Qizlarning qaysi biri o‘z", fig=one(50, 1)),
        num("Peyzajlar: 719 ta bor edi, $y + 112$ tasi sotildi, 234 tasi qoldi. $y$ ni toping.", "373",
            ["$719 - (y + 112) = 234$, demak $y + 112 = 719 - 234 = 485$.", "$y = 485 - 112 = 373$."],
            50, "Jadval bo‘yicha uchta tenglama", fig=one(50, 2)),
        num("Portretlar: 162 ta bor edi, $501 - z$ tasi sotildi, 123 tasi qoldi. $z$ ni toping.", "462",
            ["$162 - (501 - z) = 123$, demak $501 - z = 162 - 123 = 39$.", "$z = 501 - 39 = 462$."],
            50, "Jadval bo‘yicha uchta tenglama"),
        ch("Taqqoslang: 7 m 26 cm va 72 dm 5 cm.",
           ["$>$", "$<$", "$=$", "Taqqoslab bo‘lmaydi"],
           ["Santimetrlarda: 726 va 725.", "$726 > 725$."],
           50, "Taqqoslang. 750"),
        ch("Taqqoslang: 3 dm 4 cm 5 mm va 354 cm.",
           ["$<$", "$>$", "$=$", "Taqqoslab bo‘lmaydi"],
           ["Millimetrlarda: 345 va 3540.", "$345 < 3540$."],
           50, "Taqqoslang. 750"),
        ch("Taqqoslang: 700 dm³ va 70 l.",
           ["$>$", "$<$", "$=$", "Taqqoslab bo‘lmaydi"],
           ["1 l $= 1$ dm³, demak 700 dm³ $= 700$ l.", "$700 > 70$."],
           50, "Taqqoslang. 750"),
        ch("Rassom ikki davlat xaritasini bir xil masshtabda chizdi. Qaysi davlatning maydoni katta?",
           ["O‘zbekiston", "Germaniya", "Teng", "Aniqlab bo‘lmaydi"],
           ["Bir xil masshtabda kataklar sonini solishtiramiz.", "O‘zbekiston xaritasi ko‘proq katakni egallaydi, demak uning maydoni katta."],
           51, "qaysi davlat maydonining yuzi katta", fig=one(51, 1)),
        ch("Rasmda qaysi davlatlarning xaritasi tasvirlangan?",
           ["Germaniya va O‘zbekiston", "Fransiya va Qozog‘iston", "Germaniya va Turkmaniston", "Italiya va O‘zbekiston"],
           ["Chapdagi xarita qora, qizil va sariq ranglarda — Germaniya bayrog‘i.", "O‘ngdagisi ko‘k, oq va yashil ranglarda — O‘zbekiston bayrog‘i."],
           51, "Rasmda qaysi davlatlar tasvirlangan", fig=one(51, 1)),
        num("Qulay usulda hisoblang (cm² larda): 76 dm² 14 cm² + 2 dm² 29 cm² + 3 dm² 86 cm².", "8229",
            ["$7614 + 386 = 8000$ (14 va 86 qulay juftlik).", "$8000 + 229 = 8229$ cm²."],
            51, "Qulay usulda hisoblang."),
        num("Qulay usulda hisoblang (mm² larda): 57 cm² 32 mm² + 53 cm² 96 mm² + 47 cm² 4 mm².", "15832",
            ["$5396 + 4704 = 10100$ (96 va 4 qulay juftlik).", "$10100 + 5732 = 15832$ mm²."],
            51, "Qulay usulda hisoblang."),
    ],
)
finish()
