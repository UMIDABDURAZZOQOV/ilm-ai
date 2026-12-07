"""Matematika 1-sinf, 3-qism: 1-5-mavzular (masala tarkibi, yechish algoritmi, sodda masalalar, shartning berilish usullari). PDF 6-15."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 3)
one = B.one

start("math-uz-g1-p3", 1, "Masala va uni yechish",
      "grade1/g1p3-ch01-masala-va-uni-yechish.json", first=1)

LT = ["<", ">", "="]
GT = [">", "<", "="]
EQ = ["=", "<", ">"]

# 1-mavzu ---------------------------------------------------------------
lesson(
    "Masalaning tarkibi",
    figures=B.figs(6, 7),
    cards=[
        card("Masala nima?", "**Masala** — shartga va unga mos savolga ega bo‘lgan matn.\n\n"
             "Masalaning qismlari: **sharti**, **savoli** va **yechimi**.",
             6, "shartga va mos savolga ega", figs=[one(6, 1)]),
        card("Shart, savol, yechim", "**Masala sharti** — masalani yechish uchun berilgan ma’lumotlar.\n\n"
             "**Masala savoli** — nimani topish kerakligi haqidagi ko‘rsatma.\n\n"
             "**Masalaning yechimi** — savolga javob topish uchun tuzilgan matematik ifoda.",
             6, "savolga javob topish uchun tuzilgan matematik ifoda"),
    ],
    examples=[
        ex("Rasmlar",
           "O‘qituvchi darsga 12 ta rangli va 7 ta oq-qora rasm tayyorladi. Jami nechta rasm tayyorlagan?",
           ["Shart: 12 ta rangli, 7 ta oq-qora rasm.", "Savol: jami nechta rasm?", "Yechim: $12 + 7 = 19$."],
           "19 ta rasm", 6, "12 ta rangli va 7 ta oq-qora rasm", fig=one(6, 3)),
    ],
    qs=[
        num("Devorga 12 ta, 11 ta va 10 ta medal osilgan. Jami nechta medal bor?", "33",
            ["$12 + 11 = 23$.", "$23 + 10 = 33$."], 6, "Devorga jami nechta medal osib", fig=one(6, 2)),
        num("O‘quvchilar 4 ta masala va 12 ta misol yechdilar. Jami nechta topshiriq bajarildi?", "16",
            ["$4 + 12 = 16$."], 7, "4 ta masala va 12 ta misol yechdilar"),
        num("Qalamdonda 5 ta oddiy va 8 ta rangli qalam bor. Jami nechta qalam bor?", "13",
            ["$5 + 8 = 13$."], 7, "Qalamdonda 5 ta oddiy va 8 ta rangli qalam bor"),
        num("Zanjir: $11 + 38 - 25 + 33 - 16 + 28 - 19 = ?$", "50",
            ["$11 + 38 = 49$, $49 - 25 = 24$.", "$24 + 33 = 57$, $57 - 16 = 41$.", "$41 + 28 = 69$, $69 - 19 = 50$."],
            7, "Sonli zanjirni kim", fig=one(7, 1)),
        ch("Jadvaldagi so‘zni toping: N = 73 + 14, O = 86 − 32, U = 26 + 31, T = 68 − 31, B = 45 + 54, K = 96 − 54. "
           "Javoblar tartibi: 87, 54, 57, 37, 99, 57, 42.",
           ["NOUTBUK", "KITOB", "TUNUK", "BUTUN"],
           ["N = 87, O = 54, U = 57, T = 37, B = 99, U = 57, K = 42.", "So‘z: NOUTBUK."],
           7, "Jadvalni to'ldiring.", fig=one(7, 3)),
        ch("Masalaning qaysi qismi «nimani topish kerak»ligini aytadi?", ["Savoli", "Sharti", "Yechimi"],
           ["Masala savoli — nimani topish kerakligi haqidagi ko‘rsatma."], 6, "nimani topish kerakligi haqidagi"),
        ch("Doira, kvadrat va uchburchak shu tartibda turibdi. Doira va uchburchak orasidagi shakl qaysi?",
           ["Kvadrat", "Doira", "Uchburchak"], ["O‘rtada kvadrat turibdi."], 7,
           "Doira va uchburchak orasidagi shaklni moviy rangga", fig=one(7, 2)),
    ])

# 2-mavzu ---------------------------------------------------------------
lesson(
    "Masalani yechish algoritmi",
    figures=B.figs(8, 9),
    cards=[
        card("Yechish rejasi", "Masalani yechish rejasi:\n\n1) berilganlarni ajratish;\n2) savol tanlash;\n3) ifoda tuzish;\n4) javobni yozish.",
             8, "masalani yechish rejasi", figs=[one(8, 1)]),
        card("Avval reja", "Istalgan masalani yechish uchun **dastlab reja tuziladi**. Amallar ketma-ketligi — **algoritm**.",
             8, "Istalgan masalani yechish uchun dastlab reja tuziladi", figs=[one(8, 3)]),
    ],
    examples=[
        ex("Planshet va telefonlar",
           "Do‘konda 37 ta planshet va 42 ta telefon bor. Jami nechta?",
           ["Berilgan: 37 ta planshet, 42 ta telefon.", "Savol: jami nechta?", "Ifoda: $37 + 42 = 79$."],
           "79 ta", 8, "1. Masalani yeching.", fig=one(8, 2)),
    ],
    qs=[
        num("Rasmda 46 dona samolyot va 22 dona qo‘g‘irchoq. Jami nechta o‘yinchoq?", "68",
            ["$46 + 22 = 68$."], 9, "Rasm bo‘yicha masala tuzing va uni yeching", fig=one(9, 4)),
        num("Sxema: son 45 dan katta bo‘lsa, undan 11 ayiriladi, aks holda 20 qo‘shiladi. 73 dan nima hosil bo‘ladi?", "62",
            ["$73 > 45$ — «Ha» yo‘li.", "$73 - 11 = 62$."], 9, "Strelkalar bo‘ylab harakatlanib, amallarni bajaring", fig=one(9, 1)),
        num("Xuddi shu sxemada 15 dan nima hosil bo‘ladi?", "35",
            ["$15 > 45$ emas — «Yo‘q» yo‘li.", "$15 + 20 = 35$."], 9, "Strelkalar bo‘ylab harakatlanib, amallarni bajaring", fig=one(9, 1)),
        num("$85 + (86 - 74) = ?$", "97", ["$86 - 74 = 12$.", "$85 + 12 = 97$."], 8,
            "So'zni toping.", fig=one(8, 3)),
        ch("Masalani yechish amallari ketma-ketligini bildiruvchi so‘z qaysi?", ["ALGORITM", "MASALA", "IFODA", "JAVOB"],
           ["A = 69, L = 97, G = 14, O = 10, R = 96, I = 77, T = 65, M = 90.", "So‘z: ALGORITM."], 8,
           "masalani yechishdagi amallar", fig=one(8, 3)),
        ch("Qaysi shakl ichida algoritm yozilgan?", ["Taom retsepti", "Sinf o‘quvchilari ro‘yxati", "Dars jadvali"],
           ["Retsept — taom tayyorlash qadamlarining ketma-ketligi, ya’ni algoritm.", "Masala yechish rejasi ham algoritm."],
           9, "Ichiga algoritm yozilgan shakllarni bo‘yang", fig=one(9, 2)),
        ch("Zanjir: 12, 23, 34, 45, 56, 67, ... Keyingi son qaysi?", ["78", "68", "77", "89"],
           ["Har safar 11 qo‘shiladi.", "$67 + 11 = 78$."], 9, "7. Misollarni yeching.", fig=one(9, 3)),
    ])

# 3-mavzu ---------------------------------------------------------------
lesson(
    "Sodda masalalar",
    figures=B.figs(10, 11),
    cards=[
        card("Butun va qismlar", "Sodda masalalar uchun sxema: **butun** ikki **qism**dan iborat.\n\n"
             "Butunni topish — qismlarni qo‘shamiz. Qismni topish — butundan ma’lum qismni ayiramiz.",
             10, "sodda masalalar uchun sxema", figs=[one(10, 1)]),
        card("Reja — algoritm", "Masalani yechish rejasi ham algoritmdir: berilganlarni aniqlash → savol tanlash → ifoda tuzish → qiymatini hisoblash → javobni yozish.",
             10, "Masalani yechish rejasi ham", figs=[one(10, 3)]),
    ],
    examples=[
        ex("Darsliklar",
           "Maktabga 88 ta yangi darslik olib kelinishi kerak edi. Ulardan 30 tasi keltirildi. Yana nechta kitob keltirilishi kerak?",
           ["Butun — 88, keltirildi — 30.", "Qolgan qism: $88 - 30 = 58$."], "58 ta kitob", 10,
           "Maktabga 88 ta yangi darslik olib kelinishi kerak edi", fig=one(10, 4)),
    ],
    qs=[
        num("36 ta chipta sotib olindi, 24 tasi tarqatildi. Nechta chipta qoldi?", "12",
            ["$36 - 24 = 12$."], 10, "Sayohatga borish uchun 36 ta chipta sotib olindi", fig=one(10, 5)),
        num("Vagonda 64 ta o‘rindiq, 42 yo‘lovchi ketmoqda. Nechta bo‘sh o‘rindiq bor?", "22",
            ["$64 - 42 = 22$."], 11, "Poyezd vagonida 64 ta o'rindiq mavjud"),
        num("$(16 + 43) - 27 = ?$", "32", ["$16 + 43 = 59$.", "$59 - 27 = 32$."], 11,
            "Xatjildlar ustiga yozilgan ifodalar qiymatini hisoblang", fig=one(11, 2)),
        num("$45 + 52$ va $42 + 55$ — ikkalasi ham nechaga teng?", "97",
            ["$45 + 52 = 97$.", "$42 + 55 = 97$."], 10, "Har bir misollar juftligidagi qonuniyatni aniqlang", fig=one(10, 2)),
        ch("$32 + 27 \\;?\\; 47 + 11$", GT, ["$32 + 27 = 59$.", "$47 + 11 = 58$.", "$59 > 58$."], 11,
           "Ifodalar qiymatini taqqoslang", fig=one(11, 4)),
        ch("$17 + 22 \\;?\\; 40$", LT, ["$17 + 22 = 39$.", "$39 < 40$."], 11, "4. Taqqoslang.", fig=one(11, 1)),
        ch("Piramidada pastdagi qo‘shni ikki son yig‘indisi ustiga yoziladi. Pastki qator: 5, 7, 6, 4. Eng tepadagi son?",
           ["48", "25", "23", "22"], ["2-qator: 12, 13, 10.", "3-qator: 25, 23.", "Tepasi: $25 + 23 = 48$."], 11,
           "Algoritmni aniqlang va bo‘sh kataklarni to'ldiring", fig=one(11, 3)),
    ])

# 4-mavzu ---------------------------------------------------------------
lesson(
    "Masala shartining berilish usullari",
    figures=B.figs(12, 13),
    cards=[
        card("To‘rt usul", "Masala sharti **matn**, **rasm**, **qisqa yozuv** yoki **sxema** ko‘rinishida berilishi mumkin.",
             12, "Masala sharti matn, rasm, qisqa yozuv yoki sxema", figs=[one(12, 1)]),
        card("Qisqa yozuv va sxema", "Qisqa yozuv: «O‘qidi — 8 bet, Qoldi — 9 bet, ? bet».\n\n"
             "Sxema: butun «? ta» ikki qismga bo‘linadi — Radio 5 ta, Televizor 10 ta.",
             12, "Masala sharti matn, rasm, qisqa yozuv yoki sxema", figs=[one(13, 1), one(13, 2)]),
    ],
    examples=[
        ex("Ilmiy filmlar",
           "Abror 12 ta ilmiy-ommabop filmni tomosha qildi. U tomosha qiladigan yana 24 ta film bor. Jami nechta film bor?",
           ["Shart matn bilan berilgan.", "$12 + 24 = 36$."], "36 ta film", 12,
           "Abror 12 ta ilmiy-ommabop filmni tomosha qildi"),
    ],
    qs=[
        num("Rasmda 6 ta qizil va 8 ta sariq robot. Robotlar jami nechta?", "14",
            ["$6 + 8 = 14$."], 12, "Robotlar jami nechta?", fig=one(12, 3)),
        num("Sardor ikki kitob o‘qidi: birida 7 ta, ikkinchisida 12 ta hikoya. Jami nechta hikoya?", "19",
            ["$7 + 12 = 19$."], 13, "Birinchi kitobda 7 ta, ikkinchi kitobda esa 12 ta hikoya bor"),
        num("Qisqa yozuv: O‘qidi — 8 bet, Qoldi — 9 bet. Jami necha bet?", "17",
            ["$8 + 9 = 17$."], 12, "Masala sharti matn, rasm, qisqa yozuv yoki sxema", fig=one(13, 1)),
        num("Sxema: Radio 5 ta, Televizor 10 ta. Jami nechta?", "15",
            ["$5 + 10 = 15$."], 12, "Masala sharti matn, rasm, qisqa yozuv yoki sxema", fig=one(13, 2)),
        ch("39 sonini xona qo‘shiluvchilari yig‘indisi ko‘rinishida yozing.", ["$30 + 9$", "$3 + 9$", "$39 + 0$", "$20 + 19$"],
           ["39 — 3 o‘nlik va 9 birlik.", "$39 = 30 + 9$."], 12, "Sonlarni xona qo'shiluvchilari yig'indisi", fig=one(12, 2)),
        ch("Misollar: 26 + 31, 59 − 45, 62 + 16, 73 − 50, 81 + 11, 89 − 72. Ovallarda: T 14, O 92, P 57, Sh 23, I 37, R 78, I 17, Q 76. Qaysi harflar bo‘yalmay qoladi?",
           ["I (37) va Q (76)", "T va O", "P va R", "Sh va Q"],
           ["Javoblar: 57, 14, 78, 23, 92, 17.", "37 va 76 javob emas — I va Q bo‘yalmaydi."], 13,
           "Qaysi harflar bo'yalmay qoldi?", fig=one(13, 4)),
        ch("Sehrli kvadratda har bir ustun va qatordagi sonlar yig‘indisi nechaga teng bo‘lishi kerak?", ["15", "9", "12", "18"],
           ["Shartda: yig‘indi 15 ga teng."], 13, "sonlar yig‘indisi 15 ga teng", fig=one(13, 3)),
    ])

# 5-mavzu ---------------------------------------------------------------
lesson(
    "Masalalar yechish",
    figures=B.figs(14, 15),
    cards=[
        card("Butun va qismlar", "Masalani yechishda butun va qismlarni ajratamiz: butun noma’lum bo‘lsa — qo‘shamiz, qism noma’lum bo‘lsa — ayiramiz.",
             14, "butun va qismlar", figs=[one(14, 1)]),
        card("Ballar jadvali", "Robotlar uchta topshiriqdan ball oldi. Eng katta umumiy ball to‘plagan robot g‘olib bo‘ladi.\n\n"
             "1-robot: $5 + 3 + 5 = 13$, Bibi: $4 + 4 + 2 = 10$, Pinki: $5 + 2 + 4 = 11$, Aybo: $3 + 5 + 4 = 12$.",
             14, "Eng katta umumiy ball to‘plagan robot g'olib", figs=[one(14, 3)]),
    ],
    examples=[
        ex("Chiqindi tashuvchi robotlar",
           "Birinchi robot mashinaga 46 qop, ikkinchisi 42 qop chiqindi yukladi. Mashina necha qop chiqindini olib chiqadi?",
           ["Butun noma’lum — qo‘shamiz.", "$46 + 42 = 88$."], "88 qop", 15,
           "Agar birinchi robot mashinaga 46 qop", fig=one(15, 1)),
    ],
    qs=[
        num("Shkafda 12 ta o‘yinchoq bor edi. 8 tasi olindi. Nechta qoldi?", "4",
            ["$12 - 8 = 4$."], 15, "Shkafda 12 ta o'yinchoq bor edi"),
        num("$58 - 23 = ?$", "35", ["$8 - 3 = 5$.", "$50 - 20 = 30$.", "35."], 15, "7. Hisoblang."),
        num("Jadvaldagi g‘olib robot necha ball to‘pladi?", "13",
            ["1-robot: $5 + 3 + 5 = 13$ — eng ko‘p."], 14, "Eng katta umumiy ball to‘plagan robot g'olib", fig=one(14, 3)),
        num("$40 + 33 = ?$", "73", ["$40 + 30 = 70$.", "$70 + 3 = 73$."], 15,
            "misollarning birinchi soni oldin kelgan misolning natijasiga teng", fig=one(15, 2)),
        ch("Javoblarni kamayish tartibida joylang: A 53 + 41, N 97 − 16, D 20 + 50, R 93 − 32, O 28 + 21, I 14 + 32, D 40 − 30. Robotning nomi?",
           ["ANDROID", "DROIDNA", "RADION", "ODINAR"],
           ["94 A, 81 N, 70 D, 61 R, 49 O, 46 I, 10 D.", "ANDROID."], 14, "Javoblarni kamayish tartibida", fig=one(14, 2)),
        ch("Pinki robotining umumiy balli qancha?", ["11", "10", "12", "13"],
           ["$5 + 2 + 4 = 11$."], 14, "Eng katta umumiy ball to‘plagan robot g'olib", fig=one(14, 3)),
        ch("Qalamni qog‘ozdan uzmay chizishda bir chiziq ustidan necha marta yurish mumkin?", ["Bir marta", "Ikki marta", "Uch marta"],
           ["Shart: chiziqlar ustidan ikki marta yurmaslik kerak."], 15, "ustidan ikki marta yurmagan holda", fig=one(15, 3)),
    ])

finish()
