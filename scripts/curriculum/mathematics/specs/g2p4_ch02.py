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

# 134-mavzu ------------------------------------------------------------
lesson(
    "Yaxlit sonlarni ko‘paytirish",
    figures=B.figs(41, 42),
    cards=[
        card("Nollarni keyin qo‘shib yozamiz",
             "Yaxlit sonlarni ko‘paytirishda bu sonlarning oxiridagi nollarni hayolan tashlab yuborish, ko‘paytmaga esa hammasi bo‘lib nechta nol tashlab yuborilgan bo‘lsa, shuncha nolni qo‘shib yozish mumkin.\n\n"
             "$40 \\cdot 60 = (4 \\cdot 6) \\cdot 10 \\cdot 10 = 2400$.",
             41, "Yaxlit sonlarni ko‘paytirishda bu sonlarning oxiridagi", figs=[one(41, 1)]),
        card("Guruhlash yordam beradi",
             "Uch sonni ko‘paytirganda 10 yoki 100 hosil qiluvchi juftlikni avval ko‘paytirish qulay: $2 \\cdot 80 \\cdot 5 = (2 \\cdot 5) \\cdot 80 = 10 \\cdot 80 = 800$.",
             42, "Tanish ko‘paytirish qoidalarini qo‘llab hisoblang."),
    ],
    examples=[
        ex("Namuna",
           "Hisoblang: $30 \\cdot 80$.",
           ["$30 \\cdot 80 = 3 \\cdot 10 \\cdot 8 \\cdot 10$.", "$= (3 \\cdot 8) \\cdot 10 \\cdot 10 = 24 \\cdot 100 = 2400$."],
           "2400", 41, "Namuna bo‘yicha hisoblang."),
    ],
    qs=[
        num("Har birida 20 tadan o‘quvchi bo‘lgan uchta sinf nonushtaga keldi. Har biriga bir porsiya bo‘tqa. Necha porsiya bo‘tqa kerak?", "60",
            ["$20 \\cdot 3 = 60$."], 41, "Ular hammasi bo‘lib necha", fig=one(41, 2)),
        num("Ko‘paytirishni qo‘shish bilan almashtirib hisoblang: $4 \\cdot 50$.", "200",
            ["$50 + 50 + 50 + 50 = 200$."], 41, "Ko‘paytirishni qo‘shish bilan almashtirib hisoblang."),
        num("Namuna bo‘yicha hisoblang: $60 \\cdot 70$.", "4200",
            ["$6 \\cdot 7 = 42$.", "Ikkita nol qo‘shamiz: 4200."], 41, "Namuna bo‘yicha hisoblang."),
        num("Namuna bo‘yicha hisoblang: $700 \\cdot 3$.", "2100",
            ["$7 \\cdot 3 = 21$.", "Ikkita nol qo‘shamiz: 2100."], 41, "Namuna bo‘yicha hisoblang."),
        num("Hisoblang: $5 \\cdot 3 \\cdot 40$.", "600",
            ["$5 \\cdot 40 = 200$.", "$200 \\cdot 3 = 600$."], 42, "Tanish ko‘paytirish qoidalarini qo‘llab hisoblang."),
        num("Rasmdagi sxema: rezavorlar 20 kg, mevalar rezavorlardan 2 marta ko‘p, sabzavotlar rezavorlardan 60 kg ko‘p. Hammasi necha kilogramm?", "140",
            ["Mevalar: $20 \\cdot 2 = 40$ kg.", "Sabzavotlar: $20 + 60 = 80$ kg.", "Jami: $80 + 40 + 20 = 140$ kg."], 42,
            "Masalani sxema bo‘yicha yeching.", fig=one(42, 1)),
        num("Pishloq o‘rami 5 kg. Har bir peshtaxtaga 6 ta o‘ram sig‘adi. Yettita peshtaxtada necha kilogramm pishloq bor?", "210",
            ["$5 \\cdot 6 \\cdot 7 = 5 \\cdot (6 \\cdot 7) = 5 \\cdot 42 = 210$ kg."], 42, "Yettita peshtaxtada necha", fig=one(42, 2)),
        num("Jadvalni to‘ldiring: $80 \\cdot 20$.", "1600",
            ["$8 \\cdot 2 = 16$.", "Ikkita nol: 1600."], 42, "Jadvalni to‘ldiring."),
        num("Jadvalni to‘ldiring: $60 \\cdot 70$ va $50 \\cdot 40$ ko‘paytmalari ayirmasini toping.", "2200",
            ["$60 \\cdot 70 = 4200$, $50 \\cdot 40 = 2000$.", "$4200 - 2000 = 2200$."], 42, "Jadvalni to‘ldiring."),
        ch("Qaysi ko‘paytma eng katta?", ["$200 \\cdot 4$", "$30 \\cdot 4$", "$6 \\cdot 50$", "$20 \\cdot 7$"],
           ["$200 \\cdot 4 = 800$; $30 \\cdot 4 = 120$; $6 \\cdot 50 = 300$; $20 \\cdot 7 = 140$."], 42, "Jadvalni to‘ldiring."),
    ])

# 135-mavzu ------------------------------------------------------------
lesson(
    "Yaxlit sonlarni ko‘paytirish: masalalar",
    figures=B.figs(43, 44),
    cards=[
        card("Foydali taom",
             "Meva va shirinliklar bayramlarda ko‘p sotiladi. Grafikda Yangi yil, 8-mart va Navro‘zdagi savdo kilogrammda ko‘rsatilgan.",
             43, "Bayram kunlari meva va shirinliklar savdosini aks ettiruvchi", figs=[one(43, 1), one(43, 2)]),
        card("Qulay usul",
             "$(3 \\cdot 8) \\cdot 5 = 3 \\cdot (8 \\cdot 5) = 3 \\cdot 40 = 120$. Guruhlab, avval 10 ga karrali son hosil qilamiz.",
             43, "usul bilan hisoblang."),
    ],
    examples=[
        ex("Konfet fabrikasi",
           "Fabrikada bir kunda 40 kg konfet tayyorlanadi. Besh ish kunida qancha? Ikki haftada-chi?",
           ["Bir haftada: $40 \\cdot 5 = 200$ kg.", "Ikki haftada: $200 \\cdot 2 = 400$ kg."],
           "200 kg va 400 kg", 43, "Haftaning besh ish kunida qancha konfet tayyorlanadi?"),
    ],
    qs=[
        num("Rasmdagi grafik bo‘yicha Yangi yilda necha kilogramm shirinlik sotilgan?", "400",
            ["Ko‘k chiziq Yangi yilda 400 da."], 43, "Yangi yilda necha kilogramm shirinlik sotilgan?", fig=one(43, 2)),
        ch("Rasmdagi grafik bo‘yicha qaysi bayram kuni hammadan ko‘p meva sotilgan?", ["Navro‘z", "Yangi yil", "8-mart", "Hammasida bir xil"],
           ["Qizil chiziq: Yangi yil 100, 8-mart 200, Navro‘z 400.", "Eng ko‘pi — Navro‘z."], 43, "Qaysi bayram kuni hammadan ko‘p meva sotilgan?", fig=one(43, 2)),
        num("Qulay usul bilan hisoblang: $50 \\cdot (2 \\cdot 7)$.", "700",
            ["$(50 \\cdot 2) \\cdot 7 = 100 \\cdot 7 = 700$."], 43, "usul bilan hisoblang."),
        num("Qulay usul bilan hisoblang: $5 \\cdot (4 \\cdot 9)$.", "180",
            ["$(5 \\cdot 4) \\cdot 9 = 20 \\cdot 9 = 180$."], 43, "usul bilan hisoblang."),
        num("Bir qutidan 9 kg, ikkinchisidan ikki marta ko‘p asal olindi. Hamma asal 3 kg dan bankalarga solindi. Nechta banka kerak?", "9",
            ["Ikkinchi: $9 \\cdot 2 = 18$ kg.", "Jami: $9 + 18 = 27$ kg.", "$27 : 3 = 9$ banka."], 44, "Nechta banka kerak bo‘lgan?", fig=one(44, 1)),
        num("Qulupnay maydonining eni 50 m, bo‘yi ikki marta katta. Uni o‘rab olish uchun necha metr devor kerak?", "300",
            ["Bo‘yi: $50 \\cdot 2 = 100$ m.", "Perimetr: $(50 + 100) \\cdot 2 = 300$ m."], 44, "Bu maydonni o‘rab olish uchun qanday uzunlikdagi taxta devor"),
        num("Shu maydon (eni 50 m, bo‘yi 100 m) yuzi necha kvadrat metr?", "5000",
            ["$50 \\cdot 100 = 5000$ m²."], 44, "Maydonning yuzi qanday?"),
        num("Rasmdagi jadval: bitta grafinda 2 l, grafinlar 40 ta. Umumiy hajmi necha litr?", "80",
            ["$2 \\cdot 40 = 80$ l."], 44, "Noma‘lum qiymatlarni topish uchun ifoda yozing.", fig=one(44, 2)),
        num("Rasmdagi jadval: bitta grafinda 3 l, umumiy hajm 180 l. Nechta grafin?", "60",
            ["$180 : 3 = 60$."], 44, "Noma‘lum qiymatlarni topish uchun ifoda yozing.", fig=one(44, 2)),
        num("Hisoblang: $100 \\cdot 7$.", "700",
            ["Ikkita nol qo‘shamiz: 700."], 44, "Noma‘lum qiymatlarni topish uchun ifoda yozing."),
    ])


# 136-mavzu ------------------------------------------------------------
lesson(
    "Yaxlit sonlarni bo‘lish",
    figures=B.figs(45, 46),
    cards=[
        card("Kattaroq birliklarda bo‘lish",
             "Yaxlit sonni bo‘lishda uni o‘nliklarda ifodalash qulay.\n\n"
             "$60 : 3$: 60 — bu 6 ta o‘nlik. $6$ o‘nl. $: 3 = 2$ o‘nl. $= 20$.",
             45, "Yaxlit sonlarni bo‘lish uchun ularni kattaroq birliklarda ifodalash mumkin", figs=[one(45, 2)]),
        card("O‘nliklarni o‘nliklarga bo‘lish",
             "Bo‘linuvchi ham, bo‘luvchi ham o‘nliklarda ifodalanadi: $150 : 30 = 15$ o‘nl. $: 3$ o‘nl. $= 5$.",
             45, "Namuna: 150 : 30 = 15 o‘nl. : 3 o‘nl. = 5"),
    ],
    examples=[
        ex("Sovunlar",
           "Do‘konga 60 bo‘lak sovun keltirildi va 3 ta yashikka teng joylandi. Bitta yashikda nechta sovun bor?",
           ["60 — bu 6 ta o‘nlik.", "$6$ o‘nl. $: 3 = 2$ o‘nl.", "2 o‘nlik — 20."],
           "20 ta sovun", 45, "Do‘konga 60 bo‘lak sovun keltirildi."),
    ],
    qs=[
        num("Hisoblang: $240 : 40$.", "6",
            ["24 o‘nl. $: 4$ o‘nl. $= 6$."], 45, "Namuna bo‘yicha hisoblang."),
        num("Hisoblang: $420 : 70$.", "6",
            ["42 o‘nl. $: 7$ o‘nl. $= 6$."], 45, "Namuna bo‘yicha hisoblang."),
        num("Hisoblang: $450 : 50$.", "9",
            ["45 o‘nl. $: 5$ o‘nl. $= 9$."], 45, "Namuna bo‘yicha hisoblang."),
        num("Tenglamani yeching: $x \\cdot 3 = 240$.", "80",
            ["Noma’lum ko‘paytuvchi = ko‘paytma : ma’lum ko‘paytuvchi.", "$x = 240 : 3 = 80$."], 45,
            "Tenglamalarni yeching. x ■ 3 = 240"),
        num("Tenglamani yeching: $120 : m = 4$.", "30",
            ["Bo‘luvchi = bo‘linuvchi : bo‘linma.", "$m = 120 : 4 = 30$."], 45, "Tenglamalarni yeching."),
        num("Rasmdagi jadval: do‘konda 40 quti jigarrang poyabzal moyi bor, bu qora moydan 20 quti ko‘p. Hamma qutilar 3 ta peshtaxtaga teng bo‘lindi. Bitta peshtaxtada necha quti?", "20",
            ["Qora moy: $40 - 20 = 20$ quti.", "Jami: $40 + 20 = 60$ quti.", "$60 : 3 = 20$."], 46,
            "Har bir peshtaxtaga necha qutidan moy qo‘yilgan?", fig=one(46, 1)),
        ch("Rasmdagi buyumlarga (taroq, tish cho‘tkasi, stakan, tish pastasi) yuqoridan qarasangiz, qaysi qatordagi shakllarni ko‘rasiz?",
           ["2-qator", "1-qator", "4-qator", "6-qator"],
           ["Taroq yuqoridan chiziq bo‘lib ko‘rinadi, cho‘tka — yashil nuqta.", "Stakan — doira, pasta qopqog‘i — qizil nuqta.", "Shu tartib 2-qatorda."], 46,
           "Agar siz ularga yuqoridan qarasangiz, qanday shakllarni ko‘rasiz?", fig=one(46, 2)),
        num("Ustun ko‘rinishida hisoblang: $704 - 98$.", "606",
            ["$704 - 100 = 604$.", "$604 + 2 = 606$."], 46, "Ustun ko‘rinishida hisoblang."),
        num("Hisoblang: $490 : 7$.", "70",
            ["49 o‘nl. $: 7 = 7$ o‘nl. $= 70$."], 46, "Hisoblang. 400 : 2 140 : 2"),
    ])

# 137-mavzu ------------------------------------------------------------
lesson(
    "Yaxlit sonlarni bo‘lish: nollarni tashlab yuborish",
    figures=B.figs(47, 48),
    cards=[
        card("Teng sondagi nollar",
             "Bo‘linuvchi va bo‘luvchidan teng sondagi nollarni tashlab yuborish mumkin: $80 : 10 = 8 : 1 = 8$.\n\n"
             "Masalan, $600 : 200 = 6 : 2 = 3$.",
             47, "teng sondagi nollarni tashlab yuborish mumkin", figs=[one(47, 2)]),
        card("Amallar tartibi",
             "Avval qavs ichidagi amallar, keyin ko‘paytirish va bo‘lish, so‘ng qo‘shish va ayirish bajariladi.\n\n"
             "$(1000 - 200) : 2 + 30 \\cdot 5 - 50 = 400 + 150 - 50 = 500$.",
             48, "Amallarning bajarilish tartibini ko‘rsating."),
    ],
    examples=[
        ex("Tennis korti",
           "Tennis kortida tomoshabinlar uchun 80 ta o‘rindiq bor, ular 10 ta qatorga teng joylashgan. Bir qatorda nechta joy bor?",
           ["$80 : 10$ — har ikkala sondan bitta nolni tashlaymiz.", "$8 : 1 = 8$."],
           "8 ta joy", 47, "Tennis kortida tomoshabinlar uchun 80 ta orindiq bor."),
    ],
    qs=[
        num("Rasmdagi jadval: bir jamoada 6 ishtirokchi, jamoalar 20 ta. Jami nechta ishtirokchi?", "120",
            ["$6 \\cdot 20 = 120$."], 47, "Jadval bo‘yicha masala tuzing.", fig=one(47, 3)),
        num("Rasmdagi jadval: jamoalar 50 ta, jami 200 ishtirokchi. Bir jamoada nechta ishtirokchi?", "4",
            ["$200 : 50 = 20 : 5 = 4$."], 47, "Jadval bo‘yicha masala tuzing.", fig=one(47, 3)),
        num("Hisoblang: $600 : 30$.", "20",
            ["Bittadan nolni tashlaymiz: $60 : 3 = 20$."], 47, "Hisoblang, taqqoslang va davom ettiring."),
        ch("Qaysi ifodaning qiymati eng katta?",
           ["$500 : 10$", "$400 : 20$", "$900 : 300$", "$1000 : 500$"],
           ["$500 : 10 = 50$, $400 : 20 = 20$.", "$900 : 300 = 3$, $1000 : 500 = 2$.", "Eng kattasi — 50."], 47,
           "Hisoblang, taqqoslang va davom ettiring."),
        num("Hisoblang: $(8 \\cdot 20 - 60) + 200 \\cdot 4 - (1000 - 500)$.", "400",
            ["Qavslar: $160 - 60 = 100$, $1000 - 500 = 500$.", "$200 \\cdot 4 = 800$.", "$100 + 800 - 500 = 400$."], 48,
            "Amallarning bajarilish tartibini ko‘rsating. Hisoblang."),
        num("Tenglamani yeching: $a : 20 = 8$.", "160",
            ["Bo‘linuvchi = bo‘linma · bo‘luvchi.", "$a = 8 \\cdot 20 = 160$."], 48, "Tenglamalarni yeching. a : 20 = 8"),
        num("Tenglamani yeching: $n \\cdot 6 = 540$.", "90",
            ["$n = 540 : 6 = 90$."], 48, "Tenglamalarni yeching."),
        num("Jadvaldagi bo‘linmani toping: bo‘linuvchi 450, bo‘luvchi 50.", "9",
            ["Nollarni tashlaymiz: $45 : 5 = 9$."], 48, "Jadvalni to‘ldiring."),
        num("O‘yingohga kirish chiptasining mingtasidan 800 tasi sotildi. Qolganlari 40 tadan qilib sport maktablariga taqsimlandi. Nechta sport maktabi chipta olgan?", "5",
            ["Qolgan: $1000 - 800 = 200$.", "$200 : 40 = 20 : 4 = 5$."], 48, "Nechta sport maktabi chipta olgan?"),
        num("Rasmdagi sariq uchburchakning tomonlari 20 mm va 40 mm. U shunday tomonli to‘g‘ri to‘rtburchakning yarmi. Uchburchakning yuzi necha kvadrat millimetr?", "400",
            ["To‘g‘ri to‘rtburchak yuzi: $20 \\cdot 40 = 800$ mm².", "Yarmi: $800 : 2 = 400$ mm²."], 48,
            "Ushbu uchburchaklarning yuzlari nimaga teng", fig=one(48, 1)),
    ])

# 138-mavzu ------------------------------------------------------------
lesson(
    "Yig‘indini songa ko‘paytirish",
    figures=B.figs(49, 50),
    cards=[
        card("Sonni yig‘indiga ko‘paytirish",
             "Sonni yig‘indiga ko‘paytirishda bu sonni har bir qo‘shiluvchiga ko‘paytirib, natijalarni qo‘shish mumkin:\n\n"
             "$(20 + 40) \\cdot 10 = 20 \\cdot 10 + 40 \\cdot 10 = 200 + 400 = 600$.",
             49, "Sonni yig‘indiga ko‘paytirishda bu sonni har bir qo‘shiluvchiga ko‘paytirish", figs=[one(49, 2)]),
        card("Ikki usul — bitta javob",
             "$(3 + 5) \\cdot 6$ ni ikki usulda hisoblash mumkin:\n\n"
             "avval qavs: $8 \\cdot 6 = 48$;\n\nyoki har bir qo‘shiluvchini: $3 \\cdot 6 + 5 \\cdot 6 = 18 + 30 = 48$.",
             50, "Namuna: (3 + 5) - 6 = 3- 6 + 5- 6"),
    ],
    examples=[
        ex("Tarvuzlar",
           "Bitta tarvuz o‘rtacha 5 kg keladi. Birinchi yashikda 20 ta, ikkinchisida 10 ta tarvuz bor. Tarvuzlarning umumiy massasi qancha?",
           ["Tarvuzlar soni: $20 + 10 = 30$.", "$(20 + 10) \\cdot 5 = 30 \\cdot 5 = 150$ kg.",
            "Yoki: $20 \\cdot 5 + 10 \\cdot 5 = 100 + 50 = 150$ kg."],
           "150 kg", 50, "Bitta tarvuz o‘rtacha 5 kg keladi."),
    ],
    qs=[
        ch("Rasmdagi maydon: eni 10 m, bo‘ylari 20 m va 40 m. Biri $(20 + 40) \\cdot 10$, ikkinchisi $20 \\cdot 10 + 40 \\cdot 10$ deb yozdi. Kim to‘g‘ri hisoblagan?",
           ["Ikkalasi ham", "Faqat birinchisi", "Faqat ikkinchisi", "Hech biri"],
           ["$(20 + 40) \\cdot 10 = 600$.", "$200 + 400 = 600$.", "Natijalar teng — ikkalasi ham to‘g‘ri."], 49,
           "Biri (20 + 40) ■ 10 deb yozdi.", fig=one(49, 2)),
        num("Rasmdagi maydonning yuzi necha kvadrat metr?", "600",
            ["$(20 + 40) \\cdot 10 = 60 \\cdot 10 = 600$ m²."], 49, "Biri (20 + 40) ■ 10 deb yozdi.", fig=one(49, 2)),
        num("Tomonlari 4 cm va 3 cm hamda 4 cm va 5 cm bo‘lgan ikki to‘g‘ri to‘rtburchakning umumiy yuzi necha kvadrat santimetr?", "32",
            ["$4 \\cdot 3 + 4 \\cdot 5 = 12 + 20 = 32$ cm².", "Bu tomonlari 4 cm va 8 cm bo‘lgan to‘g‘ri to‘rtburchak yuziga teng."], 49,
            "Tomonlari 4 cm va 8 cm bo‘lgan to‘g‘ri to‘rtburchak chizing."),
        num("Namuna bo‘yicha hisoblang: $(2 + 9) \\cdot 4$.", "44",
            ["$2 \\cdot 4 + 9 \\cdot 4 = 8 + 36 = 44$."], 50, "(2 + 9) ■ 4 (3 + 8) ■ 6"),
        num("Namuna bo‘yicha hisoblang: $2 \\cdot (5 + 7)$.", "24",
            ["$2 \\cdot 5 + 2 \\cdot 7 = 10 + 14 = 24$."], 50, "(2 + 9) ■ 4 (3 + 8) ■ 6"),
        num("Son bilan yozing: 5 yuzl. 4 o‘nl. 6 birl.", "546",
            ["5 yuzlik — 500, 4 o‘nlik — 40, 6 birlik — 6.", "$500 + 40 + 6 = 546$."], 50, "Namuna: 7 yuzl. 2 o‘nl. 3 birl. = 723"),
        ch("583 sonini xona qo‘shiluvchilari ko‘rinishida yozing.",
           ["5 yuzl. 8 o‘nl. 3 birl.", "5 yuzl. 3 o‘nl. 8 birl.", "8 yuzl. 5 o‘nl. 3 birl.", "3 yuzl. 8 o‘nl. 5 birl."],
           ["583 = 500 + 80 + 3."], 49, "Namuna: 621 = 6 yuzl. 2 o‘nl. 1 birl."),
        num("Hisoblang: $(50 + 40) \\cdot 6$.", "540",
            ["$90 \\cdot 6 = 540$."], 50, "8. Hisoblang. (20 + 30) • 5"),
        num("Rasmdagi jadval: yashiklar 7 ta, jami 140 kg. Bir yashikda necha kilogramm?", "20",
            ["$140 : 7 = 20$ kg."], 50, "Ifodalar yozing va ularni hisoblang.", fig=one(50, 1)),
        num("Rasmdagi jadval: bir yashikda 8 kg, jami 560 kg. Nechta yashik?", "70",
            ["$560 : 8 = 70$."], 50, "Ifodalar yozing va ularni hisoblang.", fig=one(50, 1)),
    ])

# 139-mavzu ------------------------------------------------------------
lesson(
    "Taqsimot xossasi",
    figures=B.figs(51, 52),
    cards=[
        card("Taqsimot xossasi",
             "Yig‘indini songa ko‘paytirishni har bir qo‘shiluvchini shu songa ko‘paytirib, natijalarni qo‘shish bilan almashtirish mumkin:\n\n"
             "$(a + b) \\cdot c = a \\cdot c + b \\cdot c$.",
             51, "Yig‘indini songa ko‘paytirishni har bir qo‘shiluvchini shu songa ko‘paytirish", figs=[one(51, 2)]),
        card("Teskari yo‘nalishda",
             "Ko‘paytmalar yig‘indisida umumiy ko‘paytuvchi bo‘lsa, uni qavsdan tashqariga chiqarish mumkin:\n\n"
             "$3 \\cdot 5 + 4 \\cdot 5 = (3 + 4) \\cdot 5 = 7 \\cdot 5 = 35$.",
             51, "Namuna: 3 -5 + 4 - 5 = (3 + 4) - 5"),
    ],
    examples=[
        ex("Hovli yuzi",
           "Hovli ikki qismdan iborat: eni 2 m, bo‘ylari 2 m va 5 m. Malika $(2 + 5) \\cdot 2$, Komila $2 \\cdot 2 + 5 \\cdot 2$ deb hisobladi. Kim haq?",
           ["$(2 + 5) \\cdot 2 = 7 \\cdot 2 = 14$.", "$2 \\cdot 2 + 5 \\cdot 2 = 4 + 10 = 14$.", "Ikkalasi ham haq: hovli yuzi 14 m²."],
           "Ikkalasi ham haq, 14 m²", 51, "Qizlardan qaysi biri haq?"),
    ],
    qs=[
        num("Namuna bo‘yicha hisoblang: $(7 + 5) \\cdot 4$.", "48",
            ["$7 \\cdot 4 + 5 \\cdot 4 = 28 + 20 = 48$."], 51, "Namuna: (3 + 7) ■ 5 = 3 ■ 5 + 7 • 5"),
        num("Namuna bo‘yicha hisoblang: $(2 + 9) \\cdot 7$.", "77",
            ["$2 \\cdot 7 + 9 \\cdot 7 = 14 + 63 = 77$."], 51, "Namuna: (3 + 7) ■ 5 = 3 ■ 5 + 7 • 5"),
        num("Namuna bo‘yicha hisoblang: $5 \\cdot 9 + 4 \\cdot 9$.", "81",
            ["$(5 + 4) \\cdot 9 = 9 \\cdot 9 = 81$."], 51, "Namuna: 3 -5 + 4 - 5 = (3 + 4) - 5"),
        num("Namuna bo‘yicha hisoblang: $7 \\cdot 2 + 8 \\cdot 2$.", "30",
            ["$(7 + 8) \\cdot 2 = 15 \\cdot 2 = 30$."], 51, "Namuna: 3 -5 + 4 - 5 = (3 + 4) - 5"),
        ch("Rasmdagi diagramma bo‘yicha o‘quvchilar qaysi ishni eng ko‘p bajarishgan?",
           ["Idish-tovoq yuvishgan (63)", "Changlarni artishgan (49)", "Changyutkichda tozalashgan (42)", "Gullarga suv quyishgan (16)"],
           ["Eng baland ustun — qizil: 63 marta idish-tovoq yuvishgan."], 52,
           "O‘quvchilar ko‘proq qaysi ishni bajarishgan?", fig=one(52, 1)),
        ch("Rasmdagi diagramma bo‘yicha qaysi ish eng kam bajarilgan?",
           ["Pol yuvishgan (10)", "Gullarga suv quyishgan (16)", "Changyutkichda tozalashgan (42)", "Changlarni artishgan (49)"],
           ["Eng past ustun — ko‘k: 10 marta pol yuvishgan."], 52,
           "O‘quvchilar ko‘proq qaysi ishni bajarishgan?", fig=one(52, 1)),
        num("Rasmdagi sxema: uch bola jami 128 ochko to‘pladi, Sardor 38 ochko. Anvar va Nuriddin teng ochko to‘plagan. Anvar necha ochko to‘plagan?", "45",
            ["Anvar va Nuriddin birgalikda: $128 - 38 = 90$.", "$90 : 2 = 45$."], 52,
            "Birinchi o‘rinni teng miqdorda ochko to‘plagan ikki nafar bola egalladi.", fig=one(52, 2)),
        num("Bir yashikda 5 kg bodring va 4 kg pomidor bor. Oltita yashikda jami necha kilogramm sabzavot bo‘ladi?", "54",
            ["$(5 + 4) \\cdot 6 = 9 \\cdot 6 = 54$ kg.", "Yoki: $5 \\cdot 6 + 4 \\cdot 6 = 30 + 24 = 54$ kg."], 52,
            "Bir yashikda 5 kilogramm bodring va 4 kilogramm pomidor bor."),
        num("$(a + b) \\cdot c$ ifodaning qiymatini toping: $a = 7$, $b = 3$, $c = 8$.", "80",
            ["$(7 + 3) \\cdot 8 = 10 \\cdot 8 = 80$."], 52, "ifodaning qiymatini toping."),
        num("$(a + b) \\cdot c$ ifodaning qiymatini toping: $a = 4$, $b = 8$, $c = 10$.", "120",
            ["$(4 + 8) \\cdot 10 = 12 \\cdot 10 = 120$."], 52, "ifodaning qiymatini toping."),
    ])

# 140-mavzu ------------------------------------------------------------
lesson(
    "Taqsimot xossasi: masalalar",
    figures=B.figs(53, 54),
    cards=[
        card("Ikki usulda yechish",
             "Taqsimot xossasi masalani ikki usulda yechishga imkon beradi.\n\n"
             "4 ta sinfdan 5 nafardan o‘g‘il va 5 nafardan qiz bola: $(5 + 5) \\cdot 4 = 40$ yoki $5 \\cdot 4 + 5 \\cdot 4 = 20 + 20 = 40$.",
             53, "Masalani ikkita usul bilan yeching."),
        card("Ko‘paytmani bo‘laklab hisoblash",
             "Ikki xonali sonni o‘nlik va birlikka ajratib ko‘paytirish qulay: $32 \\cdot 6 = 30 \\cdot 6 + 2 \\cdot 6 = 180 + 12 = 192$.",
             53, "Rasmdan foydalanib, ko‘paytmani hisoblang.", figs=[one(53, 3)]),
    ],
    examples=[
        ex("Muz ustida sirk",
           "To‘rtta ikkinchi sinfdan 5 nafardan o‘g‘il bola va shunchadan qiz bola sirkka bordi. Jami necha nafar o‘quvchi bordi?",
           ["1-usul: bir sinfdan $5 + 5 = 10$ nafar, $10 \\cdot 4 = 40$.", "2-usul: $5 \\cdot 4 + 5 \\cdot 4 = 20 + 20 = 40$."],
           "40 nafar", 53, "To‘rtta ikkinchi sinf o‘quvchilari muz ustida sirkka tashrif buyurishdi."),
    ],
    qs=[
        num("Rasmdan foydalanib hisoblang: $47 \\cdot 5$.", "235",
            ["$47 = 40 + 7$.", "$40 \\cdot 5 + 7 \\cdot 5 = 200 + 35 = 235$."], 53,
            "Rasmdan foydalanib, ko‘paytmani hisoblang.", fig=one(53, 3)),
        num("Rasmdan foydalanib hisoblang: $83 \\cdot 7$.", "581",
            ["$83 = 80 + 3$.", "$80 \\cdot 7 + 3 \\cdot 7 = 560 + 21 = 581$."], 53,
            "Rasmdan foydalanib, ko‘paytmani hisoblang.", fig=one(53, 3)),
        num("“6 sonini 5 va 3 sonlari ayirmasiga bo‘lish” ifodasining qiymatini toping.", "3",
            ["To‘g‘ri ifoda: $6 : (5 - 3)$.", "$5 - 3 = 2$, $6 : 2 = 3$."], 53,
            "d) 6 sonini 5 va 3 sonlari ayirmasiga bo‘lish."),
        num("684 sonida nechta yuzlik bor?", "6",
            ["684 = 6 yuzl. 8 o‘nl. 4 birl."], 53, "684, 501, 1000 sonlaridagi yuzliklar miqdorini ayting."),
        ch("341 cm ni metr va santimetrlarda ifodalang.",
           ["3 m 41 cm", "34 m 1 cm", "3 m 4 cm", "31 m 41 cm"],
           ["1 m = 100 cm.", "341 cm = 300 cm + 41 cm = 3 m 41 cm."], 54, "Yangi o‘lchov birligiga o‘tkazing."),
        num("Rasmdagi chiroq ustuni: ustun 4 m, tepasi 2 m. Har bir ustun ichidan sim o‘tadi. 9 ta ustun uchun necha metr sim kerak?", "54",
            ["Bitta ustunga: $4 + 2 = 6$ m.", "$(4 + 2) \\cdot 9 = 6 \\cdot 9 = 54$ m."], 54,
            "Ustunlarni o‘rnatish uchun necha metr sim kerak bo‘ladi?", fig=one(54, 1)),
        num("Tushirib qoldirilgan sonni toping: $(4 + \\square) \\cdot 3 = 18$.", "2",
            ["$18 : 3 = 6$.", "$6 - 4 = 2$."], 54, "Tushirib qoldirilgan sonlarni"),
        num("Tushirib qoldirilgan sonni toping: $(\\square + 4) \\cdot 2 = 18$.", "5",
            ["$18 : 2 = 9$.", "$9 - 4 = 5$."], 54, "Tushirib qoldirilgan sonlarni"),
        num("Rasmdagi jadval: bir jamoada 20 ishtirokchi, jamoalar 5 ta. Jami nechta ishtirokchi?", "100",
            ["$20 \\cdot 5 = 100$."], 54, "Jadval bo‘yicha masala tuzing. Ifoda yozing.", fig=one(54, 2)),
        num("Rasmdagi jadval: bir jamoada 9 ishtirokchi, jami 72. Nechta jamoa?", "8",
            ["$72 : 9 = 8$."], 54, "Jadval bo‘yicha masala tuzing. Ifoda yozing.", fig=one(54, 2)),
    ])

# 141-mavzu ------------------------------------------------------------
lesson(
    "Ikki xonali sonni bir xonali songa ko‘paytirish",
    figures=B.figs(55, 56),
    cards=[
        card("Taqsimot qonunidan foydalanish",
             "Ikki xonali sonni bir xonali songa ko‘paytirish uchun uni o‘nlik va birlikka ajratamiz:\n\n"
             "$15 \\cdot 6 = (10 + 5) \\cdot 6 = 10 \\cdot 6 + 5 \\cdot 6 = 60 + 30 = 90$.",
             56, "Ikki xonali sonni bir xonali songa ko‘paytirish uchun", figs=[one(56, 1)]),
        card("Hisoblamasdan taqqoslash",
             "Sanjar 6 xil mashqning har biridan 10 tadan, Kamol 15 tadan harakat bajaradi. Mashqlar soni bir xil, Kamol har birida ko‘proq qiladi — demak, jami ham Kamolda ko‘p: $6 \\cdot 15 > 6 \\cdot 10$.",
             55, "Matematik amallarni bajarmagan holda savolga qanday javob berish mumkin?", figs=[one(55, 1)]),
    ],
    examples=[
        ex("Mashg‘ulot vaqti",
           "Akmalning mashg‘ulotida 7 ta mashq qo‘llarga, 8 ta mashq mushaklarga tegishli. Har bir mashqqa 3 minut sarflanadi. Mashg‘ulot qancha davom etadi?",
           ["Mashqlar: $7 + 8 = 15$.", "$15 \\cdot 3 = 10 \\cdot 3 + 5 \\cdot 3 = 30 + 15 = 45$ minut."],
           "45 minut", 55, "Agar har bir mashqqa 3 minut sarflansa, mashg‘ulot qancha vaqt davom etadi?"),
    ],
    qs=[
        num("Rasmdagi diagramma: Kamol 6 xil mashqning har biridan 15 tadan harakat bajaradi. Jami nechta harakat?", "90",
            ["$15 \\cdot 6 = 10 \\cdot 6 + 5 \\cdot 6 = 60 + 30 = 90$."], 55,
            "Kamol esa 15 tadan harakatlarni bajaradi.", fig=one(55, 1)),
        num("To‘g‘ri to‘rtburchakning bo‘yi 10 cm, eni 4 cm. Uning yuzi necha kvadrat santimetr?", "40",
            ["$10 \\cdot 4 = 40$ cm²."], 55, "Shu to g ri to‘rtburchakni yasang. Uning yuzini toping."),
        num("Hisoblang: $27 \\cdot 7$.", "189",
            ["$20 \\cdot 7 + 7 \\cdot 7 = 140 + 49 = 189$."], 56, "6. Hisoblang. 2 7 - 7"),
        num("Hisoblang: $45 \\cdot 3$.", "135",
            ["$40 \\cdot 3 + 5 \\cdot 3 = 120 + 15 = 135$."], 56, "6. Hisoblang. 2 7 - 7"),
        num("Hisoblang: $38 \\cdot 9$.", "342",
            ["$30 \\cdot 9 + 8 \\cdot 9 = 270 + 72 = 342$."], 56, "6. Hisoblang. 2 7 - 7"),
        num("Hisoblang: $55 \\cdot 6$.", "330",
            ["$50 \\cdot 6 + 5 \\cdot 6 = 300 + 30 = 330$."], 56, "6. Hisoblang. 2 7 - 7"),
        ch("Rasmdagi soatlar zanjiri: 12:00, 14:05, 17:15, 21:30. Navbatdagi soat qanday vaqtni ko‘rsatadi?",
           ["02:50", "01:45", "03:00", "02:30"],
           ["Oraliqlar: 2 soat 5 min, 3 soat 10 min, 4 soat 15 min.", "Keyingisi: 5 soat 20 min.",
            "21:30 dan 5 soat 20 minut keyin — 02:50."], 56,
           "Navbatdagi soat qanday vaqtni ko‘rsatadi?", fig=one(56, 2)),
        num("Har bir o‘quvchiga bir tyubik tish pastasi va 3 ta tish cho‘tkasi sovg‘a qilindi. Sinfda 32 nafar o‘quvchi. Hammasi bo‘lib nechta tish cho‘tkasi sovg‘a qilingan?", "96",
            ["$32 \\cdot 3 = 30 \\cdot 3 + 2 \\cdot 3 = 90 + 6 = 96$."], 56,
            "Agar sinfda 32 nafar o‘quvchi bo‘lsa", fig=one(56, 3)),
    ])

# 142-mavzu ------------------------------------------------------------
lesson(
    "Ikki xonali sonni ko‘paytirish: masalalar",
    figures=B.figs(57, 58),
    cards=[
        card("Qatorlab joylashtirish",
             "Narsalar teng qatorlarda tursa, ularning sonini ko‘paytirish bilan topamiz: bir qatordagi son × qatorlar soni.\n\n"
             "Bir qatorda 34 ta o‘rindiq, 7 qator: $34 \\cdot 7 = 30 \\cdot 7 + 4 \\cdot 7 = 210 + 28 = 238$.",
             57, "Sxemadan foydalanib, xiyobonga o‘rnatilgan o rindiqlar sonini aniqlang.", figs=[one(57, 1)]),
        card("Kattaliklarni ko‘paytirish",
             "Kattalikni songa ko‘paytirganda birlik o‘zgarmaydi: $45$ dm $\\cdot 5 = 225$ dm, $23$ kg $\\cdot 8 = 184$ kg.",
             57, "Amallarni bajaring. 45 dm • 5"),
    ],
    examples=[
        ex("Gullar",
           "Bog‘ga 3 yashik lola, 4 yashik moychechak va 2 yashik atirgul keltirildi. Har bir yashikda 45 ta gul bor. Hammasi bo‘lib nechta gul?",
           ["Yashiklar: $3 + 4 + 2 = 9$.", "$45 \\cdot 9 = 40 \\cdot 9 + 5 \\cdot 9 = 360 + 45 = 405$."],
           "405 ta gul", 57, "Agar har bir yashikdagi gullar 45 tani tashkil etsa"),
    ],
    qs=[
        num("Rasmdagi sxema: bir qatorda 34 ta o‘rindiq, qatorlar 7 ta. Xiyobonda nechta o‘rindiq bor?", "238",
            ["$34 \\cdot 7 = 210 + 28 = 238$."], 57,
            "Sxemadan foydalanib, xiyobonga o‘rnatilgan o rindiqlar sonini aniqlang.", fig=one(57, 1)),
        num("Amalni bajaring: $54$ l $\\cdot 7$. Javobni litrda yozing.", "378",
            ["$50 \\cdot 7 + 4 \\cdot 7 = 350 + 28 = 378$ l."], 57, "Amallarni bajaring. 45 dm • 5"),
        num("Amalni bajaring: $13 \\cdot 8$ m. Javobni metrda yozing.", "104",
            ["$10 \\cdot 8 + 3 \\cdot 8 = 80 + 24 = 104$ m."], 57, "Amallarni bajaring. 45 dm • 5"),
        num("Hisoblang: $4 \\cdot 92$.", "368",
            ["$4 \\cdot 90 + 4 \\cdot 2 = 360 + 8 = 368$."], 58, "Hisoblang. 3 - 4 6"),
        num("Hisoblang: $74 \\cdot 5$.", "370",
            ["$70 \\cdot 5 + 4 \\cdot 5 = 350 + 20 = 370$."], 58, "Hisoblang. 3 - 4 6"),
        num("Bog‘ xodimlari qushlar uchun har kuni 2 kg don olishadi. Bir haftada necha kilogramm don kerak?", "14",
            ["Haftada 7 kun.", "$2 \\cdot 7 = 14$ kg."], 58, "Bir haftada necha kilogramm don kerak bo‘ladi?"),
        num("Har kuni 2 kg don. 30 kunlik bir oyga necha kilogramm don kerak?", "60",
            ["$2 \\cdot 30 = 60$ kg."], 58, "Bir haftada necha kilogramm don kerak bo‘ladi?"),
        num("Rasmdagi jadval: $a = 29$, $b = 7$. $a \\cdot b$ ni hisoblang.", "203",
            ["$29 \\cdot 7 = 20 \\cdot 7 + 9 \\cdot 7 = 140 + 63 = 203$."], 58, "8. Hisoblang. a 14 25 18", fig=one(58, 1)),
        num("Rasmdagi jadval: $a = 34$, $b = 4$. $a \\cdot b$ ni hisoblang.", "136",
            ["$30 \\cdot 4 + 4 \\cdot 4 = 120 + 16 = 136$."], 58, "8. Hisoblang. a 14 25 18", fig=one(58, 1)),
    ])

# 143-mavzu ------------------------------------------------------------
lesson(
    "Hajmli shakllar",
    figures=B.figs(59, 60),
    cards=[
        card("Kuboid va kub",
             "Kuboid (to‘g‘ri burchakli parallelepiped)ning bo‘yi, eni va balandligi bor. Uning yoqlari — to‘g‘ri to‘rtburchaklar.\n\n"
             "Kubning hamma qirralari teng, yoqlari — teng kvadratlar.",
             60, "Kuboid bilan kub nimasi bilan o‘xshash va nimasi bilan farq qiladi?", figs=[one(60, 1)]),
        card("Yoqlar va qirralar",
             "Yoqlar — hajmli shakldagi bir-biri bilan bog‘langan yassi shakllar. Qirralar — yoqlarni tutashtiruvchi kesmalar.\n\n"
             "Kuboid va kubning 6 tadan yog‘i va 12 tadan qirrasi bor.",
             60, "Qirralar - bu hajmli shaklda yoqlarni tutashtiruvchi kesmalar."),
        card("To‘la sirt yuzi",
             "Kuboidning qarama-qarshi yoqlari teng. Hamma 6 ta yoq yuzlarining yig‘indisi — to‘la sirtining yuzi.",
             60, "hamma yoqlar yuzlarining yig‘indisini (to‘la sirtining yuzini) toping."),
    ],
    examples=[
        ex("Parallelepipedning sirti",
           "To‘g‘ri burchakli parallelepipedning bo‘yi 5 cm, eni 4 cm, balandligi 2 cm. Uning to‘la sirti yuzini toping.",
           ["Yoqlar: $5 \\cdot 4 = 20$, $5 \\cdot 2 = 10$, $4 \\cdot 2 = 8$ cm².", "Har biridan 2 tadan: $20 + 10 + 8 = 38$, $38 \\cdot 2 = 76$ cm²."],
           "76 cm²", 60, "To‘g‘ri burchakli parallelepipedning bo‘yi 5 santimetrga"),
    ],
    qs=[
        ch("Rasmdagi suv havzasining tubi 10 m ga 5 m. Uchta shakldan qaysi biri shunday havza bo‘lishi mumkin?",
           ["O‘rtadagi (10 m, 5 m, balandligi 5 m)", "Chapdagi (10 m, 10 m, balandligi 5 m)", "O‘ngdagi (5 m, 5 m, 5 m)", "Hech biri"],
           ["Tubi — pastki yoq: bo‘yi 10 m, eni 5 m bo‘lishi kerak.", "Chapdagining tubi 10 m ga 10 m, o‘ngdagisi 5 m ga 5 m.", "Faqat o‘rtadagisi mos."], 59,
           "Agar suv havzasining tubi quyidagicha ko‘rinishda bo‘lsa", fig=one(59, 2)),
        ch("Rasmdagi o‘ngdagi shaklning hamma qirralari 5 m. Bu shakl qanday ataladi?",
           ["Kub", "Kvadrat", "Doira", "Uchburchak"],
           ["Hamma qirralari teng hajmli shakl — kub."], 59, "Bu shakllar qanday ataladi?", fig=one(59, 2)),
        num("Rasmdagi shaklning o‘lchamlari: 6 cm, 4 cm, 2 cm. Eng katta yog‘ining yuzi necha kvadrat santimetr?", "24",
            ["Yoqlar: $6 \\cdot 4 = 24$, $6 \\cdot 2 = 12$, $4 \\cdot 2 = 8$.", "Eng kattasi — 24 cm²."], 59,
            "Daftaringizga usbu shaklning uchta turli yoqlarini chizing.", fig=one(59, 3)),
        num("Kuboidning nechta yog‘i bor?", "6",
            ["Old va orqa, yuqori va pastki, chap va o‘ng — 6 ta yoq."], 60, "Kuboidning yoqlari nimaga 0‘xshaydi?"),
        num("Kubning nechta qirrasi bor?", "12",
            ["Yuqorida 4 ta, pastda 4 ta, yon tomonda 4 ta: $4 \\cdot 3 = 12$."], 60, "Ularda qirralar nechta?"),
        num("Kuboid birinchi yog‘ining yuzi 24 dm², ikkinchisi birinchisidan 2 marta katta, uchinchisi ikkinchisidan 30 dm² kichik. Uchinchi yog‘ining yuzi necha kvadrat detsimetr?", "18",
            ["Ikkinchi yoq: $24 \\cdot 2 = 48$ dm².", "Uchinchi yoq: $48 - 30 = 18$ dm²."], 60,
            "Uchinchi yog‘ining yuzini toping."),
        num("Parallelepipedning bo‘yi 5 cm, eni 4 cm, balandligi 2 cm. To‘la sirtining yuzi necha kvadrat santimetr?", "76",
            ["$5 \\cdot 4 = 20$, $5 \\cdot 2 = 10$, $4 \\cdot 2 = 8$.", "$(20 + 10 + 8) \\cdot 2 = 76$ cm²."], 60,
            "To‘g‘ri burchakli parallelepipedning bo‘yi 5 santimetrga"),
        num("Hisoblang: $48 : 8 \\cdot 14$.", "84",
            ["Chapdan o‘ngga: $48 : 8 = 6$.", "$6 \\cdot 14 = 84$."], 60, "7. Hisoblang. 48 8 14"),
        num("Hisoblang: $72 : 8 \\cdot 16$.", "144",
            ["$72 : 8 = 9$.", "$9 \\cdot 16 = 90 + 54 = 144$."], 60, "7. Hisoblang. 48 8 14"),
    ])

# 144-mavzu ------------------------------------------------------------
lesson(
    "Shakllarning hajmi",
    figures=B.figs(61, 62),
    cards=[
        card("Hajm nima?",
             "Shaklning hajmi — bu shakl fazoda qancha o‘rin egallashini ko‘rsatuvchi kattalik. Suyuqlik hajmi odatda litrlarda o‘lchanadi.\n\n"
             "Kesmaning uzunligi, yassi shaklning yuzi, hajmli shaklning esa hajmi bo‘ladi.",
             62, "Shaklning hajmi - bu shakl fazoda qancha o‘rinni egallashini ko‘rsatuvchi kattalik.", figs=[one(61, 2)]),
        card("Kubiklar bilan o‘lchash",
             "Qutining hajmini tomoni 1 cm bo‘lgan kubiklar bilan o‘lchaymiz (1 cm³).\n\n"
             "Tubiga $7 \\cdot 2 = 14$ ta kubik sig‘adi, bunday qatlamlar 4 ta: $14 \\cdot 4 = 56$ cm³.",
             62, "Qutining tubiga nechta kubik sig adi?", figs=[one(62, 1)]),
    ],
    examples=[
        ex("Sharbatlar",
           "Do‘konga 3 litrdan 25 banka olma sharbati va 2 litrdan 12 banka nok sharbati keltirildi. Ichimliklarning umumiy hajmi qancha?",
           ["Olma sharbati: $3 \\cdot 25 = 75$ l.", "Nok sharbati: $2 \\cdot 12 = 24$ l.", "$75 + 24 = 99$ l."],
           "99 litr", 61, "Ichimliklarning umumiy hajmini toping."),
    ],
    qs=[
        num("Rasmdagi shakllardan nechtasi hajmli shakl (kub, konus, piramida, silindr, shar)?", "5",
            ["Hajmli shakllar: kub, konus, piramida, silindr, shar — 5 ta."], 61,
            "Ushbu shakllami qanday uchta guruhga ajratish mumkin?", fig=one(61, 2)),
        ch("Rasmdagi kesmalarning qaysi kattaligini bilish mumkin?",
           ["Uzunligini", "Yuzini", "Hajmini", "Massasini"],
           ["Kesma — chiziq, uning faqat uzunligi bor."], 61,
           "Ulardan qaysilarining uzunligini bilish mumkin?", fig=one(61, 2)),
        num("Qutining bo‘yi 12 cm, eni 4 cm, balandligi 2 cm. Unga tomoni 1 cm bo‘lgan nechta kubik sig‘adi?", "96",
            ["Tubiga: $12 \\cdot 4 = 48$ ta.", "2 qatlam: $48 \\cdot 2 = 96$ ta."], 61,
            "Shunday qutiga tomoni 1 santimetr bo‘lgan o‘yin kubiklaridan nechta sig‘adi?"),
        num("Rasmdagi quti: bo‘yi 7 cm, eni 2 cm, balandligi 4 cm. Qutining hajmi necha kub santimetr?", "56",
            ["Bir qatlam: $7 \\cdot 2 = 14$ cm³.", "4 qatlam: $14 \\cdot 4 = 56$ cm³."], 62,
            "Qutiga hammasi bo lib nechta kubik sig‘adi?", fig=one(62, 1)),
        ch("Rasmdagi cho‘plardan “1 − 1 = 3” yozilgan. Bitta cho‘pni qayerga ko‘chirsak, to‘g‘ri tenglik hosil bo‘ladi?",
           ["3 dagi bitta cho‘pni minusga qo‘yib, $1 + 1 = 2$ hosil qilamiz", "Tenglik belgisidan bitta cho‘pni olib, $1 - 1 - 3$ hosil qilamiz",
            "Birinchi 1 ga qo‘shib, $2 - 1 = 3$ hosil qilamiz", "Minusni olib tashlab, $11 = 3$ hosil qilamiz"],
           ["3 dan bitta cho‘p olinsa, 2 qoladi.", "Uni minusga tik qo‘ysak, plyus bo‘ladi: $1 + 1 = 2$ — to‘g‘ri."], 62,
           "Bitta cho‘pning o‘rnini shunday almashtiringki", fig=one(62, 2)),
        num("Sharbat qutisining tubi tomoni 7 cm bo‘lgan kvadrat, balandligi 20 cm. Qutining hajmi necha kub santimetr?", "980",
            ["Tubining yuzi: $7 \\cdot 7 = 49$ cm².", "$49 \\cdot 20 = 980$ cm³."], 62, "Qutining hajmini toping."),
        num("Hisoblang: $12 \\cdot 4 \\cdot 5$.", "240",
            ["$12 \\cdot 4 = 48$.", "$48 \\cdot 5 = 240$."], 62, "8. Hisoblang. 10 31 5"),
        num("Hisoblang: $22 \\cdot 4 \\cdot 8$.", "704",
            ["$22 \\cdot 4 = 88$.", "$88 \\cdot 8 = 640 + 64 = 704$."], 62, "8. Hisoblang. 10 31 5"),
    ])

# 145-mavzu ------------------------------------------------------------
lesson(
    "Aylana va doira",
    figures=B.figs(63, 64),
    cards=[
        card("Aylana va doira",
             "Sirkulning ignali oyoqchasini O nuqtaga qo‘yib, qalamini aylantirsak, aylana hosil bo‘ladi. Aylana ichki qismi bilan birga doira deb ataladi.",
             63, "Aylana uning ichki qismi bilan birga doira deb ataladi."),
        card("Markaz, radius, diametr",
             "O nuqta — aylananing markazi. Markazni aylana nuqtasi bilan tutashtiruvchi OA kesma — radius.\n\n"
             "Markazdan o‘tib, aylananing ikki nuqtasini tutashtiruvchi kesma — diametr. Radius diametrning yarmiga teng.",
             63, "OA kesma - aylananing radiusi.", figs=[one(64, 1)]),
    ],
    examples=[
        ex("Sirk arenasi",
           "Sirk arenasining diametri 12 m. Markazga savatcha qo‘yilgan, maymun arena chetidan koptok otmoqda. Koptok necha metr uchadi?",
           ["Chetdan markazgacha masofa — radius.", "Radius diametrning yarmi: $12 : 2 = 6$ m."],
           "6 metr", 63, "Sirk arenasining diametri 12 metr."),
    ],
    qs=[
        num("Rasmdagi diagramma: sirkda 1000 ta o‘rin, yarmini bolalar, 350 tasini kattalar egalladi. Nechta o‘rin bo‘sh qoldi?", "150",
            ["Bolalar: $1000 : 2 = 500$.", "$1000 - 500 - 350 = 150$."], 63,
            "Nechta orin bo‘sh qoldi?", fig=one(63, 2)),
        ch("Rasmdagi diagramma qanday shaklda tasvirlangan?",
           ["Doira", "Kvadrat", "Uchburchak", "To‘g‘ri to‘rtburchak"],
           ["Diagramma — bo‘laklarga ajratilgan doira."], 63,
           "Masalaga doir diagramma qanday shaklda", fig=one(63, 2)),
        num("Aylananing diametri 12 m. Radiusi necha metr?", "6",
            ["Radius — diametrning yarmi: $12 : 2 = 6$ m."], 63, "Sirk arenasining diametri 12 metr."),
        ch("Aylana markazini aylananing bir nuqtasi bilan tutashtiruvchi kesma qanday ataladi?",
           ["Radius", "Diametr", "Markaz", "Doira"],
           ["OA kesma — aylananing radiusi."], 63, "OA kesma - aylananing radiusi."),
        num("Aylananing radiusi 4 cm. Diametri necha santimetr?", "8",
            ["Radius diametrning yarmi, demak diametr radiusdan 2 marta katta.", "$4 \\cdot 2 = 8$ cm."], 64,
            "Aylananing radiusi diametrning yarmini tashkil etadi."),
        num("Rasmdagi jadval: 120 dona buyum bor edi. 25 donadan 2 quti, 30 donadan 8 quti va yana 35 dona sotib olindi. Necha dona buyum bo‘ldi?", "445",
            ["$25 \\cdot 2 = 50$, $30 \\cdot 8 = 240$.", "$120 + 50 + 240 + 35 = 445$."], 64,
            "Jadval bo‘yicha ifoda tuzing va masalani yeching.", fig=one(64, 2)),
        num("Sirkda namoyish 70 minut. 10 minut masxarabozlarga va shuncha vaqt fokuschilarga ajratilgan; 7 minut va 11 minut ham boshqa chiqishlarga ketadi. Qolgan vaqt 8 ta hayvonlar chiqishiga teng bo‘lingan. Bittasiga necha minut?", "4",
            ["$70 - 10 - 10 - 7 - 11 = 32$ minut qoldi.", "$32 : 8 = 4$ minut."], 64,
            "Bitta o‘rgatilgan hayvonlar bilan chiqishga necha minut ajratilgan?"),
    ])
finish()
