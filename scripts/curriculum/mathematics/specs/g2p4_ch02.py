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
finish()
