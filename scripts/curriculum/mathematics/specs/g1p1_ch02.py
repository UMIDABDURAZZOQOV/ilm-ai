"""Matematika 1-sinf, 1-qism: 9-20-mavzular (1 dan 10 gacha sonlar, qo'shish, ayirish, 1-5). PDF 21-44."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 1)
one = B.one

start("math-uz-g1-p1", 2, "1 dan 5 gacha sonlar, qo‘shish va ayirish",
      "grade1/g1p1-ch02-sonlar-qoshish-ayirish.json", first=9)

LT = ["<", ">", "="]
GT = [">", "<", "="]
EQ = ["=", "<", ">"]

# 9-mavzu ---------------------------------------------------------------
lesson(
    "1 dan 10 gacha bo‘lgan sonlar",
    figures=B.figs(21, 22),
    cards=[
        card("1 dan 10 gacha",
             "1, 2, 3, 4, 5, 6, 7, 8, 9, 10 — bular sonlar. Ularni tartib bilan sanaymiz. Har bir songa shuncha narsa mos keladi.",
             21, "1, 2, 3, 4, 5, 6, 7, 8, 9, 10", figs=[one(21, 1), one(22, 1)]),
        card("Kundalik daftar",
             "Azizning kundaligiga qaraymiz. Har kuni nechta dars bo‘lsa, shuncha aylana chizamiz.",
             21, "shu kuni uning nechta darsi bo'lsa, shuncha aylana chizing", figs=[one(21, 3)]),
        card("O‘yin soqqasi",
             "O‘yin soqqasining (kubchaning) har bir tomonida nuqtalar bor. Nuqtalarni sanab, sonni topamiz.",
             22, "Kubchaning ko'rinmayotgan tomonlarida nechta nuqta", figs=[one(22, 2)]),
    ],
    examples=[
        ex("Piramidadagi sharlar",
           "Piramidada nechta shar bor?",
           ["Tepada 1 ta yashil shar.", "Keyin 2 ta sariq va 3 ta pushti shar.", "Pastda 4 ta ko‘k shar.",
            "Hammasini sanaymiz: 1, 2, 3, ..., 10."], "10 ta shar", 21, "1, 2, 3, 4, 5, 6, 7, 8, 9, 10", fig=one(21, 1)),
    ],
    qs=[
        num("Piramidada nechta ko‘k shar bor?", "4",
            ["Pastki qatorga qaraymiz.", "Ko‘k sharlar: 1, 2, 3, 4."], 21, "1, 2, 3, 4, 5, 6, 7, 8, 9, 10", fig=one(21, 1)),
        num("Dushanba kuni Azizning nechta darsi bor?", "4",
            ["Alifbe, Yozuv, Matematika, Ingliz tili.", "Hammasi 4 ta."], 21,
            "Azizning kundalik daftarini ko'rib chiqing", fig=one(21, 3)),
        num("Payshanba kuni Azizning nechta darsi bor?", "5",
            ["Matematika, Yozuv, Tarbiya, Ingliz tili, Tasviriy san’at.", "Hammasi 5 ta."], 21,
            "Azizning kundalik daftarini ko'rib chiqing", fig=one(21, 3)),
        num("Shanba kuni Azizning nechta darsi bor?", "0",
            ["Shanba kuniga qaraymiz.", "U yerda birorta ham dars yozilmagan: 0 ta."], 21,
            "Azizning kundalik daftarini ko'rib chiqing", fig=one(21, 3)),
        ch("Qaysi kuni dars ko‘p: dushanbami yoki jumami?", ["Juma", "Dushanba", "Teng"],
           ["Dushanba — 4 ta dars, juma — 5 ta dars.", "Jumada ko‘p."], 21,
           "Azizning kundalik daftarini ko'rib chiqing", fig=one(21, 3)),
        ch("9 dan keyin qaysi son keladi?", ["10", "8", "7"],
           ["Sanaymiz: ..., 8, 9, 10.", "9 dan keyin 10."], 21, "1, 2, 3, 4, 5, 6, 7, 8, 9, 10"),
    ])

# 10-mavzu --------------------------------------------------------------
lesson(
    "Narsalar sanog‘i. Oldingi va keyingi son",
    figures=B.figs(23, 24),
    cards=[
        card("Oldingi va keyingi son",
             "4 dan oldin 3 keladi. 4 dan keyin 5 keladi. Keyingi son 1 ta katta, oldingi son 1 ta kichik.",
             23, "Har bir sondan keyin keladigan 1 ta katta son mavjud.", figs=[one(23, 1)]),
        card("Sonning qo‘shnilari",
             "Oldin va keyin keladigan sonlar — sonning **qo‘shnilari**.",
             23, "Oldin va keyin keladigan sonlar berilgan sonning", figs=[one(23, 3)]),
        card("Bittadan tashlab",
             "1 dan boshlab, orada bittadan tashlab sanaymiz: 1, 3, 5, 7, 9.",
             23, "Quyidagi sonlarni 1 sonidan boshlab, orada bittadan", figs=[one(23, 4)]),
    ],
    examples=[
        ex("7 ning qo‘shnilari",
           "7 sonining qo‘shnilarini toping.",
           ["7 dan oldin 6 keladi.", "7 dan keyin 8 keladi."], "6 va 8", 23,
           "Oldin va keyin keladigan sonlar berilgan sonning"),
    ],
    qs=[
        num("5 dan keyin qaysi son keladi?", "6",
            ["Keyingi son 1 ta katta.", "5 dan keyin 6."], 23, "Har bir sondan keyin keladigan 1 ta katta son mavjud."),
        num("5 dan oldin qaysi son keladi?", "4",
            ["Oldingi son 1 ta kichik.", "5 dan oldin 4."], 23, "Har bir sondan oldin keladigan 1 ta kichik son mavjud."),
        num("Bittadan tashlab sanaymiz: 1, 3, 5, 7, ... Keyingi son qaysi?", "9",
            ["7 dan keyin 8 ni tashlab o‘tamiz.", "Keyingi son 9."], 23,
            "Quyidagi sonlarni 1 sonidan boshlab, orada bittadan", fig=one(23, 4)),
        ch("9 sonining qo‘shnilari qaysi?", ["8 va 10", "7 va 9", "9 va 10"],
           ["9 dan oldin 8.", "9 dan keyin 10."], 23, "Oldin va keyin keladigan sonlar berilgan sonning"),
        ch("Qizil kataklarda qaysi sonlar yozilgan?", ["1, 3, 5, 7, 9", "2, 4, 6, 8, 10", "1, 2, 3, 4, 5"],
           ["Qizil kataklarni chapdan o‘qiymiz.", "1, 3, 5, 7, 9."], 23,
           "Qizil kataklardagi sonlarni chapdan o'ngga", fig=one(23, 4)),
    ])

# 11-mavzu --------------------------------------------------------------
lesson(
    "Qo‘shish",
    figures=B.figs(25, 26),
    cards=[
        card("Qo‘shish",
             "Ikki guruhni birlashtiramiz — bu **qo‘shish**. Qo‘shish belgisi: **+** (plus). Natija — **yig‘indi**.",
             25, "qo'shish belgisi (plus)", figs=[one(25, 1)]),
        card("Hayotda",
             "O‘g‘il bolalar va qizlar — bolalar. Matematikada: O‘ + Q = B.",
             25, "bolalar va Qizlar - Bolalar", figs=[one(25, 3)]),
        card("Rasmda qo‘shish",
             "2 ta gul va yana 3 ta gul — guldasta. $2 + 3 = 5$.",
             26, "Rasmga qarab gap tuzing va yig‘indini toping.", figs=[one(26, 1)]),
    ],
    examples=[
        ex("Yig‘indini toping",
           "U konvertida 3 ta uchburchak, K konvertida 2 ta kvadrat. Ikkalasini birlashtirsak, nechta shakl bo‘ladi?",
           ["Uchburchaklar — 3 ta.", "Kvadratlar — 2 ta.", "$3 + 2 = 5$."], "5 ta shakl", 25,
           "Yig‘indini toping.", fig=one(25, 4)),
    ],
    qs=[
        num("2 ta gul va 3 ta gul. Guldastada nechta gul bo‘ladi?", "5",
            ["$2 + 3$.", "Sanaymiz: 1, 2, 3, 4, 5."], 26, "Rasmga qarab gap tuzing va yig‘indini toping.", fig=one(26, 1)),
        num("1 ta chizg‘ich va 3 ta uchburchak. Hammasi nechta?", "4",
            ["$1 + 3$.", "Hammasi 4 ta."], 26, "Rasmga qarab gap tuzing va yig‘indini toping.", fig=one(26, 2)),
        num("3 ta qiz va 2 ta o‘g‘il bola o‘ynayapti. Jami nechta bola?", "5",
            ["O‘ + Q = B.", "$2 + 3 = 5$."], 25, "bolalar va Qizlar - Bolalar", variant=True),
        num("$2 + 1 = ?$", "3",
            ["2 ga 1 ni qo‘shamiz.", "2 dan keyingi son — 3."], 25, "Yig‘indini toping.", variant=True),
        ch("Qo‘shish belgisi qaysi?", ["+", "−", "="],
           ["Qo‘shish belgisi — plus.", "U «+» ko‘rinishida yoziladi."], 25, "qo'shish belgisi (plus)"),
        ch("Qo‘shishning natijasi nima deyiladi?", ["Yig‘indi", "Ayirma", "Belgi"],
           ["Qo‘shganda yig‘indi hosil bo‘ladi.", "Natija — yig‘indi."], 25, "qo'shish belgisi (plus)"),
    ])

# 12-mavzu --------------------------------------------------------------
lesson(
    "Ayirish",
    figures=B.figs(27, 28),
    cards=[
        card("Ayirish",
             "Guruhdan bir qismini olib tashlaymiz — bu **ayirish**. Ayirish belgisi: **−** (minus). Natija — **ayirma**.",
             27, "ayirish belgisi (minus)", figs=[one(27, 1)]),
        card("Hayotda",
             "Bolalar orasidan qizlar chiqib ketdi. O‘g‘il bolalar qoldi. Matematikada: B − Q = O‘.",
             27, "Bolalar orasidan qizlar chiqib ketdi.", figs=[one(27, 4)]),
        card("Rasmda ayirish",
             "4 ta olxo‘ri va 1 ta nok bor. Nokni olib qo‘ysak, 4 ta olxo‘ri qoladi.",
             28, "Rasmlar asosida masala tuzing va ayirmani toping.", figs=[one(28, 2)]),
    ],
    examples=[
        ex("Sinfda nechta qoldi?",
           "Sinfda 5 o‘quvchi bor edi. 2 o‘quvchi chiqib ketdi. Sinfda nechta o‘quvchi qoldi?",
           ["Bor edi: 5 ta.", "Chiqib ketdi: 2 ta.", "$5 - 2 = 3$."], "3 nafar o‘quvchi", 27,
           "Sinfda necha nafar o'quvchi qoldi?", fig=one(27, 2)),
    ],
    qs=[
        num("Rasmga qarang. Sinfda nechta o‘quvchi bor edi?", "5",
            ["Rasmdagi bolalarni sanaymiz.", "1, 2, 3, 4, 5."], 27, "o'quvchi chiqib ketdi.", fig=one(27, 2)),
        num("Sh konvertida 3 ta kvadrat va 1 ta uchburchak. Undan 1 ta uchburchakni olamiz. Nechta shakl qoladi?", "3",
            ["$4 - 1$.", "3 ta kvadrat qoladi."], 27, "Ayirmani toping", fig=one(27, 5)),
        num("$4 - 1 = ?$", "3",
            ["4 dan 1 ni olamiz.", "4 dan oldingi son — 3."], 27, "Sinfda necha nafar o'quvchi qoldi?", variant=True),
        ch("Ayirish belgisi qaysi?", ["−", "+", "="],
           ["Ayirish belgisi — minus.", "U «−» ko‘rinishida yoziladi."], 27, "ayirish belgisi (minus)"),
        ch("Ayirishning natijasi nima deyiladi?", ["Ayirma", "Yig‘indi", "Belgi"],
           ["Ayirganda ayirma hosil bo‘ladi.", "Natija — ayirma."], 27, "ayirish belgisi (minus)"),
        ch("Olxo‘rilar va nok bor edi. Nokni olib qo‘ysak, nima qoladi?", ["4 ta olxo‘ri", "4 ta nok", "1 ta olxo‘ri"],
           ["Olxo‘rilar 4 ta.", "Nokni olsak, 4 ta olxo‘ri qoladi."], 28,
           "Rasmlar asosida masala tuzing va ayirmani toping.", fig=one(28, 2)),
    ])

# 13-mavzu --------------------------------------------------------------
lesson(
    "Sonlarni taqqoslash",
    figures=B.figs(29, 30),
    cards=[
        card("Belgilar",
             "Ko‘p — **>**, kam — **<**, teng — **=**. Belgining ochiq tomoni katta songa qaraydi.",
             29, "Taqqoslashni o‘rganamiz:", figs=[one(29, 1)]),
        card("Taqqoslaymiz",
             "5 ta qulupnay va 4 ta gilos: $5 > 4$. 4 ta olma va 5 ta olma: $4 < 5$. 6 va 6: $6 = 6$.",
             29, "Taqqoslashni o‘rganamiz:", figs=[one(29, 2)]),
        card("Juftlaymiz",
             "Narsalarni juftlarga ajratamiz. Juftsiz qolgan narsa qaysi guruhda bo‘lsa, o‘sha guruh ko‘p.",
             29, "Bolalarni juftliklarga ajrating.", figs=[one(29, 3)]),
    ],
    examples=[
        ex("Qaysi guruh ko‘p?",
           "9 ta bola bor. Chapdan 5 tasi 1-guruhga, qolganlari 2-guruhga o‘tdi. Qaysi guruhda bolalar ko‘p?",
           ["1-guruhda 5 ta bola.", "Qolganlarini sanaymiz: 2-guruhda 4 ta bola.", "$5 > 4$."], "1-guruhda ko‘p", 29,
           "Chapdan besh nafar bola 1-guruhga, qolgan bolalar esa", fig=one(29, 1)),
    ],
    qs=[
        num("Ikki guruhda hammasi bo‘lib nechta bola bor?", "9",
            ["1-guruhda 5 ta, 2-guruhda 4 ta.", "Hammasini sanaymiz: 9 ta."], 29,
            "Chapdan besh nafar bola 1-guruhga, qolgan bolalar esa", fig=one(29, 1)),
        num("Shu bolalarni juftlarga ajratsak, nechta bola juftsiz qoladi?", "1",
            ["9 ta boladan 4 ta juftlik chiqadi.", "1 ta bola juftsiz qoladi."], 29,
            "Necha nafar bola juftsiz qoldi?", fig=one(29, 1)),
        num("Amir 7 ta, Lola 4 ta olma terdi. Amir nechta ko‘p terdi?", "3",
            ["Olmalarni juftlaymiz: 4 juft bo‘ladi.", "Amirda 3 ta olma ortib qoladi."], 30, "Amir 7 ta, Lola esa 4 ta"),
        ch("Qaysi belgi to‘g‘ri: 3 ... 5", LT,
           ["3 ta narsa 5 tadan kam.", "$3 < 5$."], 29, "Taqqoslashni o‘rganamiz:", fig=one(29, 3)),
        ch("Qaysi belgi to‘g‘ri: 4 ... 2", GT,
           ["4 ta narsa 2 tadan ko‘p.", "$4 > 2$."], 29, "Taqqoslashni o‘rganamiz:", fig=one(29, 3)),
        ch("Shakllarni shakli bo‘yicha ajratamiz. Qaysilari ko‘p?", ["Kvadratlar", "Uchburchaklar", "Teng"],
           ["Kvadratlar — 5 ta, uchburchaklar — 2 ta.", "Kvadratlar ko‘p."], 30,
           "Guruhlarga ajrating va taqqoslang.", fig=one(30, 2)),
    ])

# 14-mavzu --------------------------------------------------------------
lesson(
    "1 soni va raqami",
    figures=B.figs(31, 32),
    cards=[
        card("Bir",
             "Bir soni **1** raqami bilan yoziladi. Bitta qulupnay — 1.",
             31, "1 raqami bilan yoziladi.", figs=[one(31, 1)]),
        card("Dunyoda yagona",
             "Quyosh bitta, Oy bitta. Vatan bitta, Ona bitta.",
             31, "Tasvirlangan narsalarning qaysilari dunyoda yagona?", figs=[one(31, 2)]),
        card("Nima bitta, nima ko‘p?",
             "Stolda kompyuter bitta, chiroq bitta. Kitoblar esa ko‘p.",
             31, "Tasvirlangan narsalarning qaysilari dunyoda yagona?", figs=[one(31, 3)]),
    ],
    examples=[
        ex("Kim necha yosh katta?",
           "Uch yil avval Aziz Loladan 1 yosh katta edi. Hozir Aziz Loladan necha yosh katta?",
           ["Har yili Aziz ham, Lola ham 1 yoshga kattalashadi.", "Ularning farqi o‘zgarmaydi."], "1 yosh", 32,
           "1 yosh katta edi. Hozir", fig=one(32, 5)),
    ],
    qs=[
        num("Rasmda nechta qulupnay bor?", "1",
            ["Qulupnayni sanaymiz.", "Bitta — 1."], 31, "1 raqami bilan yoziladi.", fig=one(31, 1)),
        num("Lola 5 yoshda, Aziz 6 yoshda. 2 yildan keyin Aziz Loladan necha yosh katta bo‘ladi?", "1",
            ["Ikkalasi ham 2 yoshga kattalashadi.", "Farq o‘zgarmaydi: 1 yosh."], 32, "1 yosh katta edi. Hozir", variant=True),
        ch("Bobur shaklni o‘yladi: u kvadrat emas, havorang emas, aylana yoki uchburchak. Qaysi shakl?",
           ["To‘q sariq uchburchak", "Ko‘k doira", "Ko‘k uchburchak", "To‘q sariq romb"],
           ["Kvadrat va romb aylana ham, uchburchak ham emas.", "Ko‘k shakllar ham to‘g‘ri kelmaydi.",
            "Qoladi — to‘q sariq uchburchak."], 32, "u aylana yoki uchburchak shaklida", fig=one(32, 3)),
        ch("Qaysi narsa dunyoda yagona?", ["Quyosh", "Gul", "Kapalak"],
           ["Gullar va kapalaklar ko‘p.", "Quyosh esa bitta."], 31,
           "Tasvirlangan narsalarning qaysilari dunyoda yagona?", fig=one(31, 2)),
        ch("Stoldagi rasmda nima ko‘p?", ["Kitoblar", "Kompyuter", "Chiroq"],
           ["Kompyuter va chiroq bittadan.", "Kitoblar ko‘p."], 31,
           "Tasvirlangan narsalarning qaysilari dunyoda yagona?", fig=one(31, 3)),
        ch("Qaysi kiyimning jufti bo‘lmaydi?", ["Ko‘ylak", "Paypoq", "Qo‘lqop"],
           ["Paypoq va qo‘lqop juft bo‘ladi.", "Ko‘ylak bitta kiyiladi."], 32,
           "Jufti bo'lmaydigan kiyimlarni", fig=one(32, 2)),
    ])

# 15-mavzu --------------------------------------------------------------
lesson(
    "2 soni va raqami",
    figures=B.figs(33, 34),
    cards=[
        card("Ikki",
             "Ikki soni **2** raqami bilan yoziladi. Ikkita piyola — 2.",
             33, "2 raqami bilan yoziladi.", figs=[one(33, 1)]),
        card("2 ning tarkibi",
             "$1 + 1 = 2$. $2 - 1 = 1$. 2 — bu 1 va 1.",
             34, "2 sonining tarkibi", figs=[one(34, 1)]),
        card("Juft narsalar",
             "Shippak juft bo‘ladi: bitta shippak va yana bitta shippak — $1 + 1 = 2$.",
             34, "Rasmga qarab misol tuzing va javobini toping.", figs=[one(34, 2)]),
    ],
    examples=[
        ex("Stolda nechta olma?",
           "Stolda 2 ta olma bor. Ulardan bittasini teng ikkiga bo‘lishdi. Stolda nechta olma bor?",
           ["Bitta olma butun.", "Ikkinchi olma ikki bo‘lak, lekin u baribir bitta olma.", "$1 + 1 = 2$."],
           "2 ta olma", 33, "Stolda 2 ta olma bor.", fig=one(33, 3)),
    ],
    qs=[
        num("Bitta shippak va yana bitta shippak. Hammasi nechta?", "2",
            ["$1 + 1$.", "Hammasi 2 ta."], 34, "Rasmga qarab misol tuzing va javobini toping.", fig=one(34, 2)),
        num("$2 - 1 = ?$", "1",
            ["2 dan 1 ni olamiz.", "1 qoladi."], 34, "2 sonining tarkibi"),
        num("Azizning faqat bitta akasi bor. Akasi nechta bo‘lsa, singlisi ham shuncha. Oilada o‘g‘il bolalar nechtaga ko‘p?", "1",
            ["O‘g‘il bolalar: Aziz va akasi — 2 ta.", "Qiz bola: singlisi — 1 ta.", "2 ta 1 tadan 1 taga ko‘p."], 34,
            "Azizning faqat bitta"),
        ch("Qaysi belgi to‘g‘ri: 1 ... 2", LT,
           ["1 — 2 dan kam.", "$1 < 2$."], 34, "2 sonining tarkibi"),
        ch("Qaysi narsa juft bo‘lib sotilmaydi?", ["Koptok", "Etik", "Qo‘lqop"],
           ["Etik va qo‘lqop juft bo‘ladi.", "Koptok bitta sotiladi."], 33, "Juftsiz sotiladigan", fig=one(33, 2)),
    ])

# 16-mavzu --------------------------------------------------------------
lesson(
    "3 soni va raqami",
    figures=B.figs(35, 36),
    cards=[
        card("Uch",
             "Uch soni **3** raqami bilan yoziladi. Uchta barg — 3.",
             35, "3 raqami bilan yoziladi.", figs=[one(35, 1)]),
        card("Bor edi, sindi, qoldi",
             "3 ta kosa bor edi. 1 tasi sindi. 2 tasi qoldi: $3 - 1 = 2$.",
             36, "foydalanib, kichik matn tuzing. So‘ng misol yozing va uni", figs=[one(36, 1)]),
        card("Bor edi, uchib keldi, bo‘ldi",
             "2 ta qush bor edi. 1 tasi uchib keldi. 3 ta bo‘ldi: $2 + 1 = 3$.",
             36, "foydalanib, kichik matn tuzing. So‘ng misol yozing va uni", figs=[one(36, 2)]),
    ],
    examples=[
        ex("Qaysi rasmda ko‘p?",
           "Har bir rasmda nechtadan qahramon bor? Qaysi rasmda ko‘proq?",
           ["Botirlar — 3 ta.", "Ayiqlar — 3 ta.", "$3 = 3$."], "Teng: 3 tadan", 35,
           "Har bir rasmda nechtadan qahramon tasvirlangan?", fig=one(35, 2)),
    ],
    qs=[
        num("3 ta kosa bor edi, 1 tasi sindi. Nechta qoldi?", "2",
            ["$3 - 1$.", "2 ta qoldi."], 36, "foydalanib, kichik matn tuzing. So‘ng misol yozing va uni", fig=one(36, 1)),
        num("2 ta qush bor edi, 1 tasi uchib keldi. Nechta bo‘ldi?", "3",
            ["$2 + 1$.", "3 ta bo‘ldi."], 36, "foydalanib, kichik matn tuzing. So‘ng misol yozing va uni", fig=one(36, 2)),
        num("$3 = 1 + ?$", "2",
            ["3 — bu 1 va 2.", "Javob: 2."], 35, "sonlardan hosil bo'ladi?"),
        ch("Birinchi koptok qizil emas. Ikkinchisi qizil ham, sariq ham emas. Koptoklar qanday tartibda turadi?",
           ["Sariq, ko‘k, qizil", "Qizil, sariq, ko‘k", "Ko‘k, qizil, sariq"],
           ["Ikkinchisi qizil ham, sariq ham emas — u ko‘k.", "Birinchisi qizil emas — u sariq.", "Uchinchisi — qizil."], 36,
           "Qoidaga ko'ra koptoklarni", fig=one(36, 3)),
        ch("Qaysi rasmda qahramonlar ko‘p?", ["Teng", "Botirlar rasmida", "Ayiqlar rasmida"],
           ["Botirlar 3 ta, ayiqlar 3 ta.", "Teng."], 35, "Har bir rasmda nechtadan qahramon tasvirlangan?", fig=one(35, 2)),
    ])

# 17-mavzu --------------------------------------------------------------
lesson(
    "4 soni va raqami",
    figures=B.figs(37, 38),
    cards=[
        card("To‘rt",
             "To‘rt soni **4** raqami bilan yoziladi. To‘rtta xonqizi — 4.",
             37, "4 raqami bilan yoziladi.", figs=[one(37, 1)]),
        card("4 ning tarkibi",
             "Shakli bo‘yicha: 3 ta uchburchak va 1 ta kvadrat. Rangi bo‘yicha: 2 ta qizil va 2 ta ko‘k. O‘lchami bo‘yicha: 1 ta katta va 3 ta kichik. Har doim — 4.",
             38, "Narsalarni guruhlarga ajrating va bo'sh kataklarni to‘ldiring.", figs=[one(38, 1)]),
        card("Juftliklar",
             "8 ta bola raqsga tushyapti. Ularni juftlarga ajratsak, 4 ta juftlik bo‘ladi.",
             37, "Bolalarni juftliklarga ajrating. Nechta juftlik hosil bo'ldi?", figs=[one(37, 2)]),
    ],
    examples=[
        ex("Yana nechta ishtirokchi?",
           "Konsert ro‘yxatida 8 ta joy bor. 4 ta ishtirokchi yozilgan, yana Akmal qo‘shildi. Yana nechta ishtirokchi taklif etish kerak?",
           ["Akmal bilan 5 ta ishtirokchi bo‘ldi.", "Bo‘sh joylar: 6, 7, 8.", "Yana 3 ta ishtirokchi kerak."], "3 ta", 38,
           "qo‘shildi. Yana nechta ishtirokchi taklif", fig=one(38, 4)),
    ],
    qs=[
        num("Nechta qizil aylanacha bor?", "4",
            ["Qizil aylanachalarni sanaymiz.", "1, 2, 3, 4."], 37, "Qizil, yashil, sariq va", fig=one(37, 3)),
        num("Nechta yashil aylanacha bor?", "3",
            ["Yashil aylanachalarni sanaymiz.", "1, 2, 3."], 37, "Qizil, yashil, sariq va", fig=one(37, 3)),
        num("3 ta uchburchak va 1 ta kvadrat. Hammasi nechta shakl?", "4",
            ["$3 + 1$.", "Hammasi 4 ta."], 38, "Narsalarni guruhlarga ajrating va bo'sh kataklarni to‘ldiring.", fig=one(38, 1)),
        ch("Qizil va ko‘k aylanachalarni taqqoslang: 4 ... 1", GT,
           ["Qizil — 4 ta, ko‘k — 1 ta.", "$4 > 1$."], 37, "Qizil, yashil, sariq va", fig=one(37, 3)),
        ch("Sariq va yashil aylanachalarni taqqoslang: 2 ... 3", LT,
           ["Sariq — 2 ta, yashil — 3 ta.", "$2 < 3$."], 37, "Qizil, yashil, sariq va", fig=one(37, 3)),
        ch("Qizil doiralar 3 ta, sariq doiralar 4 ta: 3 ... 4", LT,
           ["3 — 4 dan kam.", "$3 < 4$."], 38, "Qora kataklarga", fig=one(38, 2)),
    ])

# 18-mavzu --------------------------------------------------------------
lesson(
    "5 soni va raqami",
    figures=B.figs(39, 40),
    cards=[
        card("Besh",
             "Besh soni **5** raqami bilan yoziladi.",
             39, "5 raqami bilan yoziladi.", figs=[one(39, 1)]),
        card("5 ning tarkibi",
             "3 ta tennis to‘pi va 2 ta koptok — 5. 4 ta halqa va 1 ta arqon — 5. $3 + 2 = 5$, $4 + 1 = 5$.",
             39, "sonlardan hosil bo'ladi?", figs=[one(39, 3)]),
        card("Dominolar",
             "Har bir dominoda 5 ta nuqta bo‘lsin. Pastda 1 ta nuqta bo‘lsa, tepaga 4 ta qo‘yamiz.",
             39, "natijada har bir dominoda", figs=[one(39, 4)]),
    ],
    examples=[
        ex("Nuqtalarni taqqoslaymiz",
           "Ko‘k nuqtalar 2 ta, sariq nuqtalar 5 ta. Qaysi belgi qo‘yiladi?",
           ["2 ta 5 tadan kam.", "Belgining ochiq tomoni 5 ga qaraydi."], "$2 < 5$", 40,
           "Qora kataklarga sonlarni, havorang kataklarga taqqoslash", fig=one(40, 1)),
    ],
    qs=[
        num("Dominoning pastida 2 ta nuqta. Hammasi 5 ta bo‘lishi uchun tepasiga nechta qo‘yamiz?", "3",
            ["$2 + 3 = 5$.", "Tepaga 3 ta."], 39, "natijada har bir dominoda", fig=one(39, 4)),
        num("$3 + 2 = ?$", "5", ["3 dan keyin 2 qadam: 4, 5.", "Javob: 5."], 40, "Misollarni yeching."),
        num("$5 - 3 = ?$", "2", ["5 dan 3 qadam orqaga: 4, 3, 2.", "Javob: 2."], 40, "Misollarni yeching."),
        num("$5 - 1 = ?$", "4", ["5 dan oldingi son.", "Javob: 4."], 40, "Misollarni yeching."),
        ch("Ko‘k nuqtalar 4 ta, sariq nuqtalar 4 ta. Qaysi belgi?", EQ,
           ["Ikkalasi ham 4 ta.", "$4 = 4$."], 40, "Qora kataklarga sonlarni, havorang kataklarga taqqoslash", fig=one(40, 1)),
        ch("Ko‘k nuqta 1 ta, sariq nuqtalar 3 ta. Qaysi belgi?", LT,
           ["1 — 3 dan kam.", "$1 < 3$."], 40, "Qora kataklarga sonlarni, havorang kataklarga taqqoslash", fig=one(40, 1)),
    ])

# 19-mavzu --------------------------------------------------------------
lesson(
    "1 dan 5 gacha bo‘lgan sonlar",
    figures=B.figs(41, 42),
    cards=[
        card("Butun va qismlar",
             "3 ta sariq va 2 ta pushti doira — bu **qismlar**. Hammasi birga — **butun**: 5 ta.",
             41, "Butunni qismlarga bo'ling.", figs=[one(41, 1)]),
        card("Umumiy nom",
             "Sabzi va lavlagi — sabzavotlar. Gantel va raketka — sport anjomlari.",
             41, "Har bir guruhni umumiy so‘z bilan nomlang.", figs=[one(41, 2)]),
        card("Quyosh va oy",
             "3 ta quyosh va 2 ta oy — hammasi 5 ta: $3 + 2 = 5$.",
             41, "Butunni qismlarga bo'ling.", figs=[one(41, 3)]),
    ],
    examples=[
        ex("Nechta shar qoldi?",
           "5 ta shar bor edi. 2 tasi uchib ketdi. Nechta shar qoldi?",
           ["Bor edi: 5 ta.", "Uchib ketdi: 2 ta.", "$5 - 2 = 3$."], "3 ta shar", 42, "5 ta shar bor edi.", fig=one(42, 3)),
    ],
    qs=[
        num("2 ta to‘q sariq va 2 ta yashil kapalak. Hammasi nechta?", "4",
            ["$2 + 2$.", "Hammasi 4 ta."], 42, "Rasmlarga qarab, misollar tuzing va ularni yeching.", fig=one(42, 1)),
        num("Stakanda 3 ta tayoqcha, yonida 2 ta tayoqcha. Hammasi nechta?", "5",
            ["$3 + 2$.", "Hammasi 5 ta."], 42, "Rasmlarga qarab, misollar tuzing va ularni yeching.", fig=one(42, 1)),
        num("$4 - 2 = ?$", "2", ["4 dan 2 qadam orqaga: 3, 2.", "Javob: 2."], 42,
            "Rasmlarga qarab, misollar tuzing va ularni yeching."),
        ch("Sabzi va lavlagining umumiy nomi qaysi?", ["Sabzavotlar", "Mevalar", "Sport anjomlari"],
           ["Sabzi va lavlagi polizda o‘sadi.", "Ular — sabzavotlar."], 41,
           "Har bir guruhni umumiy so‘z bilan nomlang.", fig=one(41, 2)),
        ch("Gantel va raketkaning umumiy nomi qaysi?", ["Sport anjomlari", "Sabzavotlar", "Idishlar"],
           ["Ular bilan sport qilamiz.", "Ular — sport anjomlari."], 41,
           "Har bir guruhni umumiy so‘z bilan nomlang.", fig=one(41, 2)),
    ])

# 20-mavzu --------------------------------------------------------------
lesson(
    "1 dan 5 gacha bo‘lgan sonlar bilan amallar bajarish",
    figures=B.figs(43, 44),
    cards=[
        card("Amallar",
             "Qo‘shish va ayirish — **amallar**. 3 ta yashil olma va 2 ta qizil olma: $3 + 2 = 5$.",
             43, "qo‘shish va ayirish", figs=[one(43, 1)]),
        card("Chizg‘ich yordamida",
             "Chizg‘ichda o‘ngga qadam qo‘ysak — qo‘shamiz. Chapga qadam qo‘ysak — ayiramiz.",
             44, "Chizg'ichdan foydalanib, misollarni yeching.", figs=[one(43, 4)]),
        card("Qadamlab ayirish",
             "5 dan chapga 1 qadam, yana 1 qadam: $5 - 1 - 1 = 3$. Bu $5 - 2$ bilan bir xil.",
             44, "Rasmlar va misollarni chiziqlar yordamida bog‘lang.", figs=[one(44, 1)]),
    ],
    examples=[
        ex("Qalamlarni taqqoslaymiz",
           "6 ta qizil va 2 ta yashil qalam bor. Qaysi belgi qo‘yiladi?",
           ["Qizil qalamlar — 6 ta.", "Yashil qalamlar — 2 ta.", "6 ta 2 tadan ko‘p."], "$6 > 2$", 43,
           "Qora kataklarga sonlarni, havorang kataklarga", fig=one(43, 2)),
    ],
    qs=[
        num("$3 + 2 = ?$", "5", ["3 dan o‘ngga 2 qadam: 4, 5.", "Javob: 5."], 44, "Chizg'ichdan foydalanib, misollarni yeching."),
        num("$5 - 1 = ?$", "4", ["5 dan chapga 1 qadam.", "Javob: 4."], 44, "Chizg'ichdan foydalanib, misollarni yeching."),
        num("$4 - 2 = ?$", "2", ["4 dan chapga 2 qadam: 3, 2.", "Javob: 2."], 44, "Chizg'ichdan foydalanib, misollarni yeching."),
        num("$4 + 1 = ?$", "5", ["4 dan o‘ngga 1 qadam.", "Javob: 5."], 44, "Chizg'ichdan foydalanib, misollarni yeching."),
        num("$5 - 1 - 1 = ?$", "3", ["$5 - 1 = 4$.", "$4 - 1 = 3$."], 44,
            "Rasmlar va misollarni chiziqlar yordamida bog‘lang.", fig=one(44, 1)),
        ch("$5 - 1 - 1$ qaysi misol bilan teng?", ["$5 - 2$", "$5 - 1$", "$4 - 2$"],
           ["Ikki marta 1 dan ayirish — 2 ni ayirish.", "$5 - 1 - 1 = 5 - 2 = 3$."], 44,
           "Rasmlar va misollarni chiziqlar yordamida bog‘lang.", fig=one(44, 1)),
    ])

finish()
