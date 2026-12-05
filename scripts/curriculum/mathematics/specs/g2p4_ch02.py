"""Matematika 2-sinf, 4-qism: yaxlit sonlarni ko‘paytirish, ming, kilometr, taqsimot xossasi, hajm, aylana va doira — kitobdagi 130-146-mavzular va yakuniy dars, 15-darsdan boshlab. PDF 33-68."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 4)
one = B.one

start("math-uz-g2-p4", 2, "Yaxlit sonlarni ko‘paytirish, hajm, aylana va doira",
      "grade2/g2p4-ch02-yaxlit-sonlar-hajm-doira.json", first=15)

# 130-mavzu ------------------------------------------------------------
lesson(
    "10 ga va 100 ga ko‘paytirish",
    figures=B.figs(33, 34),
    cards=[
        card("10 ga va 100 ga ko‘paytirish",
             "Sonni 10 ga ko‘paytirsak, uning o‘ng tomoniga bitta nol yoziladi, 100 ga ko‘paytirsak — ikkita nol: $7 \\cdot 10 = 70$, $7 \\cdot 100 = 700$.\n\n"
             "O‘rin almashtirish xossasi: $10 \\cdot 7 = 7 \\cdot 10 = 70$.",
             33, "Nima uchun misollardagi natijalar bir xil?", figs=[one(33, 1)]),
        card("10 ga va 100 ga bo‘lish",
             "Istalgan sonni 10 ga yoki 100 ga bo‘lish uchun bu sonning o‘ng tomonidan bo‘luvchida nechta nol bo‘lsa, shuncha nolni olib tashlash kerak:\n\n"
             "$50 : 10 = 5$, $700 : 100 = 7$.",
             33, "Istalgan sonni 10 ga yoki 100 ga bo‘lish uchun bu"),
    ],
    examples=[
        ex("O‘zaro teskari misollar",
           "$6 \\cdot 100$ ga teskari misol tuzing.",
           ["$6 \\cdot 100 = 600$.", "Teskari misol: $600 : 100 = 6$."],
           "$600 : 100 = 6$", 34, "Namuna bo‘yicha o‘zaro teskari misollar tuzing."),
    ],
    qs=[
        num("Har bir tokchada 10 tadan kitob bor. Yettita tokchada nechta kitob bor?", "70",
            ["$10 \\cdot 7 = 70$."], 33, "Yettita tokchada nechta kitob bor?"),
        num("Ko‘paytirishni qo‘shish bilan almashtiring va hisoblang: $100 \\cdot 4$.", "400",
            ["$100 + 100 + 100 + 100 = 400$."], 33, "Namuna bo‘yicha ko‘paytirishni qo‘shish bilan almashtiring."),
        num("Hisoblang: $700 : 100$.", "7",
            ["Bo‘luvchida ikkita nol — sondan ikkita nolni olib tashlaymiz: 7."], 34, "Namuna bo‘yicha o‘zaro teskari misollar tuzing."),
        num("Bitta yo‘lakka 10 qator, har birida 50 tadan plitka yotqizildi. 3 ta shunday yo‘lakka nechta plitka kerak?", "1500",
            ["Bitta yo‘lakka: $50 \\cdot 10 = 500$.", "3 ta yo‘lakka: $500 \\cdot 3 = 1500$."], 34, "ta shunday yo‘lakka nechta plitka kerak bo‘lgan?"),
        num("Rasmdagi zanjir: $10 \\cdot 1 = 10$, $10 \\cdot 2 = 20$, $10 \\cdot 3 = ?$ Uchinchi blokda nechta o‘rin bor?", "30",
            ["Uch qatorda 10 tadan: $10 \\cdot 3 = 30$."], 34, "Keyingi blokda nechta o‘rin bo‘ladi?", fig=one(34, 1)),
        num("Jadvalda $a = 44$. $a \\cdot 10$ ni toping.", "440",
            ["$44 \\cdot 10 = 440$."], 34, "Qonuniyatni aniqlang va jadvalni to‘ldiring."),
        num("Jadvalda $a = 55$. $a + 100$ ni toping.", "155",
            ["$55 + 100 = 155$."], 34, "Qonuniyatni aniqlang va jadvalni to‘ldiring."),
        ch("Qaysi tenglik noto‘g‘ri?", ["$5 \\cdot 100 = 50$", "$5 \\cdot 10 = 50$", "$50 : 10 = 5$", "$500 : 100 = 5$"],
           ["$5 \\cdot 100 = 500$, 50 emas."], 34, "Namuna bo‘yicha o‘zaro teskari misollar tuzing."),
        num("Velosipedchilar har bir yo‘lakchaga 10 kishidan bo‘lindi. Uchta yo‘lakchada necha nafar velosipedchi bor?", "30",
            ["$10 \\cdot 3 = 30$."], 34, "Musobaqada uchta yo‘lakchada necha nafar velosipedchi"),
        num("Teskari masala: 30 nafar velosipedchi 3 ta yo‘lakchaga baravar bo‘lindi. Har bir yo‘lakchada necha kishi?", "10",
            ["$30 : 3 = 10$."], 34, "Berilgan masalaga teskari masalalar tuzing va ularni yeching."),
    ])

# 131-mavzu ------------------------------------------------------------
lesson(
    "10 ga va 100 ga ko‘paytirish va bo‘lish: masalalar",
    figures=B.figs(35, 36),
    cards=[
        card("Qavs va 10, 100",
             "Avval qavs ichini hisoblaymiz, keyin 10 yoki 100 ga ko‘paytiramiz: $(13 + 38) \\cdot 10 = 51 \\cdot 10 = 510$.",
             35, "jismoniy tarbiya - mening sevimli darsim.", figs=[one(35, 1)]),
        card("Noma‘lum ko‘paytuvchi va bo‘luvchi",
             "$42 \\cdot x = 420$ bo‘lsa, $x = 420 : 42 = 10$. $700 : m = 7$ bo‘lsa, $m = 700 : 7 = 100$.",
             35, "Tenglamalarni yeching."),
    ],
    examples=[
        ex("Estafeta",
           "Estafeta 10 bosqichdan iborat, har bosqichda 10 ball. Jamoa birinchi bosqichda 8, ikkinchisida 6 ball olib, qolganlarida to‘liq ball oldi. Necha ball yo‘qotgan?",
           ["Mumkin bo‘lgan ball: $10 \\cdot 10 = 100$.", "Yo‘qotilgan: $(10 - 8) + (10 - 6) = 2 + 4 = 6$."],
           "6 ball", 35, "u necha ball yo‘qotgan bo ladi?"),
    ],
    qs=[
        num("Hisoblang: $(91 - 27) \\cdot 100$.", "6400",
            ["$91 - 27 = 64$.", "$64 \\cdot 100 = 6400$."], 35, "Maktab estafetasida 100 ball to‘plash kerak."),
        num("Hisoblang: $100 \\cdot (81 - 48)$.", "3300",
            ["$81 - 48 = 33$.", "$100 \\cdot 33 = 3300$."], 35, "Maktab estafetasida 100 ball to‘plash kerak."),
        num("Tenglamani yeching: $n : 10 = 85$.", "850",
            ["$n = 85 \\cdot 10 = 850$."], 35, "Tenglamalarni yeching."),
        num("Estafetada 4 ta jamoa, har birida 5 kishi. Jami necha kishi?", "20",
            ["$5 \\cdot 4 = 20$."], 35, "Estafetada jami necha kishi ishtirok etmoqda?"),
        num("Rasmdagi shaxmat taxtasi 8 qator. Oq donalar dastlabki ikki qatorni, qora donalar ham shuncha joyni egallaydi. Hammasi bo‘lib nechta dona?", "32",
            ["Bir qatorda 8 ta katak.", "Oq: $8 \\cdot 2 = 16$, qora: 16.", "Jami: $16 + 16 = 32$."], 35,
            "Shaxmat taxtasida hammasi bo‘lib nechta", fig=one(35, 2)),
        num("Shaxmatda piyodalar soni barcha donalar sonidan (32) ikki marta kichik. Piyodalar nechta?", "16",
            ["$32 : 2 = 16$."], 35, "piyodalar jami nechta?"),
        num("Rasmdagi o‘yinda 100 ta yacheyka, har 10 yacheyka bir rangga bo‘yalgan. Jami nechta rang ishlatilgan?", "10",
            ["$100 : 10 = 10$."], 36, "Jami nechta rangdan foydalanilgan?", fig=one(36, 1)),
        num("Maktabga 18 ta futbol to‘pi, 4 ta kam basketbol to‘pi, ikkalasining yig‘indisidan 4 marta kam tennis to‘pi keltirildi. Hammasi 10 ta tokchaga baravar qo‘yildi. Har bir tokchada nechta to‘p?", "4",
            ["Basketbol: $18 - 4 = 14$.", "Tennis: $(18 + 14) : 4 = 8$.", "Jami: $18 + 14 + 8 = 40$; $40 : 10 = 4$."], 36,
            "Har bir tokchaga nechtadan", fig=one(36, 2)),
        num("Hisoblang: $(785 - 235) : 10 + 100 \\cdot 4$.", "455",
            ["$785 - 235 = 550$, $550 : 10 = 55$.", "$100 \\cdot 4 = 400$.", "$55 + 400 = 455$."], 36, "(785 - 235) : 10 + 100"),
        num("Bir maydoncha 250 m², ikkinchisi 10 marta kichik. Ikkalasining umumiy yuzi necha kvadrat metr?", "275",
            ["Ikkinchisi: $250 : 10 = 25$.", "Jami: $250 + 25 = 275$."], 36, "Ikkita maydonchaning umumiy"),
    ])

# 132-mavzu ------------------------------------------------------------
lesson(
    "Ming",
    figures=B.figs(37, 38),
    cards=[
        card("Ming — bu 10 ta yuzlik",
             "Ming — bu 10 ta yuzlik: $100 \\cdot 10 = 1000$. Bir minglikda 100 ta o‘nlik bor.\n\n"
             "$999 + 1 = 1000$: 9 yuzlik 9 o‘nlik 9 birlikka 1 birlik qo‘shsak, ming hosil bo‘ladi.",
             37, "Ming - bu 10 ta yuzlik.", figs=[one(37, 2)]),
        card("Salomatlik — tuman boylik",
             "Toza havoda sayr qilish va harakat salomatlikni mustahkamlaydi.",
             37, "Rasm yordamida ming nima ekanini qanday tushuntirish", figs=[one(37, 1)]),
    ],
    examples=[
        ex("Mingdan ayirish",
           "Hisoblang: $1000 - 20$.",
           ["1000 = 100 ta o‘nlik.", "100 ta o‘nlikdan 2 ta o‘nlikni ayiramiz: 98 ta o‘nlik = 980."],
           "980", 38, "Hisoblang. 1000 - 200"),
    ],
    qs=[
        num("Rasmdagi jadvalda har bir katakdagi son: (qator − 1) · 100 + ustun · 10. 2-qator, 7-ustundagi daraxt ortida qanday son?", "170",
            ["2-qator: 110, 120, ..., 200.", "7-ustun: 170."], 37, "Daraxtlar ortiga qanday sonlar yashiringan?", fig=one(37, 3)),
        num("Rasmdagi jadvalda 8-qator, 9-ustundagi daraxt ortida qanday son?", "790",
            ["8-qator: 710, 720, ..., 800.", "9-ustun: 790."], 37, "Daraxtlar ortiga qanday sonlar yashiringan?", fig=one(37, 3)),
        num("Bir minglikda nechta o‘nlik bor?", "100",
            ["$1000 : 10 = 100$."], 37, "Bir minglikda nechta o‘nlik bor?"),
        num("Hisoblang: $1000 - 8$.", "992",
            ["$1000 - 8 = 992$."], 38, "Hisoblang. 1000 - 200"),
        num("Tenglamani yeching: $x + 120 = 1000$.", "880",
            ["$x = 1000 - 120 = 880$."], 38, "Tenglamalarni yeching."),
        num("Tenglamani yeching: $1000 : x = 10$.", "100",
            ["$x = 1000 : 10 = 100$."], 38, "Tenglamalarni yeching."),
        num("Rasmdagi sxema: jami 1000, I guruh $4 \\cdot 100$. II guruh qancha?", "600",
            ["I guruh: $4 \\cdot 100 = 400$.", "II guruh: $1000 - 400 = 600$."], 38, "Masala tuzing va uni daftaringizda yeching.", fig=one(38, 1)),
        num("Rasmdagi jadval: qo‘shiluvchilar 20, ?, 780, yig‘indi 1000. Noma‘lum qo‘shiluvchini toping.", "200",
            ["$20 + 780 = 800$.", "$1000 - 800 = 200$."], 38, "Jadval bo‘yicha misollar tuzing va ularni yeching.", fig=one(38, 2)),
        ch("Rasmdagi misollarni hisoblang va harflarni 52, 400, 900, 40, 80, 4, 10 tartibida yozing. Avtosayyohlar uchun yozgi oromgoh qanday ataladi?",
           ["KEMPING", "KEMPIGN", "PIKNIK", "KEMKING"],
           ["K: $520 : 10 = 52$; E: $100 \\cdot 4 = 400$; M: $100 \\cdot 9 = 900$.", "P: $400 : 10 = 40$; I: $800 : 10 = 80$; N: $40 : 10 = 4$; G: $1000 : 100 = 10$.", "KEMPING."], 38,
           "Avtosayyohlar uchun yozgi oromgoh qanday", fig=one(38, 3)),
        num("Osma yo‘ldan ertalab 48 sayyoh, kechqurun ulardan 56 nafar ko‘p sayyoh o‘tdi. Bir kunda jami necha sayyoh o‘tgan?", "152",
            ["Kechqurun: $48 + 56 = 104$.", "Jami: $48 + 104 = 152$."], 38, "Bir kunda osma yo‘ldan jami necha nafar sayyoh o‘tgan?"),
    ])

# 133-mavzu ------------------------------------------------------------
lesson(
    "Kilometr",
    figures=B.figs(39, 40),
    cards=[
        card("Kilometr",
             "Bir kilometr ming metrdan iborat: 1 km = 1000 m.\n\n"
             "Boshqa birliklar: 1 m = 10 dm = 100 cm, 1 dm = 10 cm = 100 mm, 1 cm = 10 mm.",
             39, "Bir kilometr ming metrdan iborat.", figs=[one(39, 3)]),
        card("Qulay birlik",
             "Kichik narsalarni (qurt, kitob) santimetr yoki millimetrda, doskani metr yoki detsimetrda, yo‘lni kilometrda o‘lchash qulay.",
             39, "Ushbu obyektlarni olchashda qaysi birliklardan foydalanish qulayroq?", figs=[one(39, 1), one(39, 2)]),
    ],
    examples=[
        ex("Kilometrdan ayirish",
           "Hisoblang: 1 km − 540 m.",
           ["1 km = 1000 m.", "$1000 - 540 = 460$ m."],
           "460 m", 40, "Hisoblang. 1 km - 900 m"),
    ],
    qs=[
        ch("Rasmdagi obyektlardan qaysi birining uzunligini kilometrda o‘lchash qulay?",
           ["Yo‘l", "Qurt", "Kitob", "Sinf doskasi"],
           ["Yo‘l uzun — uni kilometrda o‘lchaymiz.", "Qurt va kitob — santimetrda, doska — metrda."], 39,
           "Ushbu obyektlarni olchashda qaysi birliklardan foydalanish qulayroq?", fig=one(39, 2)),
        num("1 dm necha millimetr?", "100",
            ["1 dm = 10 cm, 1 cm = 10 mm.", "$10 \\cdot 10 = 100$ mm."], 39, "Bo‘sh joylarni toldiring."),
        num("Rasmdagi yugurish yo‘lakchasi to‘g‘ri to‘rtburchak shaklida: bo‘yi 350 m, eni 150 m. Uning uzunligi (perimetri) necha metr?", "1000",
            ["$(350 + 150) \\cdot 2 = 500 \\cdot 2 = 1000$ m.", "Bu 1 km."], 40, "Rasm bo‘yicha yugurish yo‘lakchasining uzunligini toping.", fig=one(40, 1)),
        num("Yugurishda 37 nafar ayol va 44 nafar erkak qatnashdi. Ular 9 ta guruhga baravar bo‘lindi. Har bir guruhda necha nafar sportchi?", "9",
            ["$37 + 44 = 81$.", "$81 : 9 = 9$."], 40, "Har bir guruhda necha nafar sportchi bo‘lgan?"),
        ch("Qaysi taqqoslash to‘g‘ri?", ["10 dm = 1 m", "1 km < 100 m", "10 cm > 1 m", "100 mm > 1 dm"],
           ["10 dm = 1 m — to‘g‘ri.", "1 km = 1000 m > 100 m; 10 cm < 100 cm; 100 mm = 1 dm."], 40, "1 km 100 m 1 m 100 cm"),
        num("2 m 30 cm necha santimetr?", "230",
            ["2 m = 200 cm.", "$200 + 30 = 230$ cm."], 40, "Bir o‘lchov birligini boshqa o‘lchov birligiga o‘tkazing."),
        num("97 cm necha millimetr?", "970",
            ["1 cm = 10 mm.", "$97 \\cdot 10 = 970$ mm."], 40, "Bir o‘lchov birligini boshqa o‘lchov birligiga o‘tkazing."),
        num("Marafonda uchta klubdan baravar jami 30 nafar sportchi qatnashdi. Har bir klubdan necha nafar?", "10",
            ["$30 : 3 = 10$."], 40, "Har bir klubdan necha nafardan"),
        num("Hisoblang: 1 km − 285 m (javobni metrda yozing).", "715",
            ["$1000 - 285 = 715$ m."], 40, "Hisoblang. 1 km - 900 m"),
        num("Hisoblang: 284 m + 499 m (javobni metrda yozing).", "783",
            ["$284 + 499 = 783$ m."], 40, "Hisoblang. 1 km - 900 m"),
    ])

finish()
