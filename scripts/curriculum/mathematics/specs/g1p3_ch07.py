"""Matematika 1-sinf, 3-qism: 35-42-mavzular (massa, hajm, kattaliklar). PDF 64-79.
43-44-mavzular (3-nazorat ishi) va 45-mavzu (o'yin-dars) kitobda alohida sahifaga ega emas."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 3)
one = B.one

start("math-uz-g1-p3", 7, "Massa, hajm va kattaliklar",
      "grade1/g1p3-ch07-massa-hajm-kattaliklar.json", first=35)

GT = [">", "<", "="]
LT = ["<", ">", "="]
EQ = ["=", "<", ">"]

# 35-mavzu --------------------------------------------------------------
lesson(
    "Massa. Kilogramm",
    figures=B.figs(64, 65),
    cards=[
        card("Massa", "Predmetlarning massasi **kilogramm**larda o‘lchanadi: bir kilogramm — **1 kg**.\n\n"
             "Massa **tarozi** yordamida o‘lchanadi.",
             64, "Predmetlarning massalari kilogrammlarda", figs=[one(64, 1), one(64, 3)]),
        card("Qaysi biri og‘ir?", "Tarozining og‘ir tomoni pastga tushadi. Bitta olma bitta qulupnaydan og‘ir.",
             64, "Nima og‘ir? Bitta qulupnaymi yoki bitta olmami", figs=[one(64, 2)]),
    ],
    examples=[
        ex("Tarvuz",
           "Tarozining bir pallasida tarvuz va 2 kg li tosh, ikkinchisida 10 kg li tosh. Tarozi muvozanatda. Tarvuz necha kilogramm?",
           ["Tarvuz + 2 = 10.", "$10 - 2 = 8$."], "8 kg", 65, "Tarvuzning massasini toping", fig=one(65, 1)),
    ],
    qs=[
        num("Supermarketdan 5 kg sabzavot, 5 kg meva va 1 kg un olindi. Jami necha kilogramm?", "11",
            ["$5 + 5 + 1 = 11$."], 64, "Supermarketdan 5 kg sabzavot, 5 kg meva va 1 kg un"),
        num("1 ta apelsin — 2 kg, 2 ta — 4 kg. 4 ta apelsin necha kilogramm?", "8",
            ["Har bir apelsin 2 kg qo‘shadi.", "2, 4, 6, 8."], 65, "Qonuniyatni aniqlang va zanjirni davom ettiring", fig=one(65, 3)),
        num("1 ta tarvuz — 5 kg, 2 ta — 10 kg. 3 ta tarvuz necha kilogramm?", "15",
            ["5, 10, 15."], 65, "Qonuniyatni aniqlang va zanjirni davom ettiring", fig=one(65, 3)),
        num("Savatlarda 5 kg va 6 kg. $6\\text{ kg} - 5\\text{ kg} = ?$ (kg)", "1",
            ["$6 - 5 = 1$ — ikkinchi savat 1 kg og‘ir."], 65, "Berilgan ifodalardan nimani bilib olish mumkin", fig=one(65, 4)),
        ch("Savatlardagi mevaning umumiy massasi qaysi ifoda bilan topiladi?", ["$5\\text{ kg} + 6\\text{ kg}$", "$6\\text{ kg} - 5\\text{ kg}$", "$6\\text{ kg} + 6\\text{ kg}$"],
           ["Umumiy massa — qo‘shamiz.", "$5 + 6 = 11$ kg."], 65, "Berilgan ifodalardan nimani bilib olish mumkin", fig=one(65, 4)),
        ch("Massa nima bilan o‘lchanadi?", ["Tarozi", "Chizg‘ich", "Soat", "Termometr"],
           ["Jismning massasi tarozi yordamida o‘lchanadi."], 64, "Jismning massasi tarozi yordamida", fig=one(64, 3)),
    ])

# 36-mavzu --------------------------------------------------------------
lesson(
    "Massa: masalalar",
    figures=B.figs(66, 67),
    cards=[
        card("Uchtalab sanash", "Tegirmon bir marta 3 kg bug‘doy yanchadi.\n\nIkki marta — 6 kg, uch marta — 9 kg, besh marta — 15 kg.",
             66, "Kichik tegirmonda bir marta yanchganda 3 kilogramm", figs=[one(66, 1), one(66, 2)]),
        card("Qavs o‘zgartiradi", "$56 - 12 + 10 = 54$, lekin $56 - (12 + 10) = 34$.\n\nQavs ichidagi amal birinchi bajariladi, shuning uchun natija farq qiladi.",
             67, "Ifodalarning qiymatini toping", figs=[one(67, 1)]),
    ],
    examples=[
        ex("Un qopi",
           "Qopdan 8 kg un olingandan so‘ng, qopda 6 kg un qoldi. Dastlab qopda necha kilogramm un bo‘lgan?",
           ["Butun noma’lum: olingan + qolgan.", "$8 + 6 = 14$."], "14 kg", 66,
           "Qopdan 8 kg un olingandan so'ng, qopda 6 kg un qoldi", fig=one(66, 3)),
    ],
    qs=[
        num("Birinchi qopda 30 kg, ikkinchisida 2 kg ortiq bug‘doy. Ikkinchi qopda necha kilogramm?", "32",
            ["$30 + 2 = 32$."], 66, "Birinchi qopda 30 kg"),
        num("Xarid: 4 kg, 5 kg va 3 kg. Umumiy massa necha kilogramm?", "12",
            ["$4 + 5 + 3 = 12$."], 66, "Xaridning umumiy massasini", fig=one(66, 4)),
        num("Bir yashik bodring 36 kg, pomidor 13 kg kam. Pomidor necha kilogramm?", "23",
            ["$36 - 13 = 23$."], 67, "Bir yashik bodringning massasi 36 kg"),
        num("$47\\text{ kg} - (15\\text{ kg} + 11\\text{ kg}) = ?$ (kg)", "21",
            ["$15 + 11 = 26$.", "$47 - 26 = 21$."], 67, "Ifodalarning qiymatini toping", fig=one(67, 1)),
        num("Bir mashinaga 40 qop un sig‘adi. 90 qop un uchun nechta mashina kerak?", "3",
            ["Ikki mashina: $40 + 40 = 80$ — yetmaydi.", "Uchinchisiga 10 qop. 3 ta mashina."], 67,
            "Bitta yuk mashinasiga 40 qop un ortish mumkin", fig=one(67, 3)),
        ch("$77 - \\square = 26$. Noma’lum son qaysi?", ["51", "103", "41", "61"],
           ["$77 - 26 = 51$."], 67, "Noma’lum qismni berilgan reja bo'yicha toping", fig=one(67, 4)),
    ])

# 37-mavzu --------------------------------------------------------------
lesson(
    "Hajm. Litr",
    figures=B.figs(68, 69),
    cards=[
        card("Hajm", "Idishga qancha suyuqlik sig‘ishi — uning **hajmi**. Hajm **litr**larda o‘lchanadi: bir litr — **1 l**.",
             68, "Qaysi idishga ko‘proq suyuqlik sig'ishini", figs=[one(68, 2)]),
        card("Idishlar", "Katta bochkaga 100 l, chelakka 10 l, kichik shishaga 1–2 l suv sig‘adi.",
             68, "mos hajm bilan tutashtiring", figs=[one(68, 3)]),
    ],
    examples=[
        ex("Bochka",
           "Bochkada 50 l suv bor edi. Unga yana 20 l qo‘shildi. Bochkada qancha suv bo‘ldi?",
           ["$50 + 20 = 70$."], "70 l", 68, "suv bor edi. Unga yana"),
    ],
    qs=[
        num("Chelakka 9 l, obdastaga 5 l kam, bankaga obdastadan 3 l kam suv sig‘adi. Bankaga necha litr?", "1",
            ["Obdasta: $9 - 5 = 4$.", "Banka: $4 - 3 = 1$."], 69, "obdastaga chelakdagidan", fig=one(69, 1)),
        num("Toshkentdan Chirchiqqa 6 l benzin ketadi. Borib-kelish uchun necha litr?", "12",
            ["$6 + 6 = 12$."], 69, "Toshkent shahridan Chirchiq shahriga borish"),
        num("Bidonda 12 l paxta yog‘i bor edi. 6 l quyib olindi. Qancha qoldi?", "6",
            ["$12 - 6 = 6$."], 69, "paxta yog‘i bor edi"),
        num("Konus + kub + silindr = 28, kub + silindr = 26. Konus + konus + konus = ?", "6",
            ["Konus: $28 - 26 = 2$.", "$2 + 2 + 2 = 6$."], 68, "Yig‘indini toping.", fig=one(68, 1)),
        ch("Paxtadan nimalar ishlab chiqariladi? (M 10 − 4, O 40 + 50, I 6 + 14, Q 80 − 30, Y 23 + 16, G 20 − 8, A 3 + 7, Z 34 + 12, L 76 − 35)",
           ["MOMIQ, MOY, GAZLAMA", "QOG‘OZ, MOY, UN", "SHAKAR, MOMIQ, YOG‘OCH"],
           ["6 90 6 20 50 → M O M I Q.", "6 90 39 → M O Y.", "12 10 46 41 10 6 10 → G A Z L A M A."], 69,
           "Misollarni yeching va paxtadan", fig=one(69, 2)),
        ch("Eng katta bochkaga qaysi hajm mos?", ["100 l", "1 l", "2 l", "10 l"],
           ["Eng katta idish — eng katta hajm."], 68, "mos hajm bilan tutashtiring", fig=one(68, 3)),
        ch("$19 + 60 = ?$", ["79", "69", "25", "80"], ["$19 + 60 = 79$."], 69, "7. Misollarni yeching."),
    ])

# 38-mavzu --------------------------------------------------------------
lesson(
    "Hajm: taqqoslash va masalalar",
    figures=B.figs(70, 71),
    cards=[
        card("Bir turdagi kattaliklar", "Faqat **bir turdagi** kattaliklarni taqqoslash mumkin: litrni litr bilan, kilogrammni kilogramm bilan.\n\n"
             "25 l va 52 l ni taqqoslash mumkin, 12 l + 1 kg ni 13 l bilan — yo‘q.",
             70, "Faqat bir turdagi kattaliklarni taqqoslash mumkin", figs=[one(70, 3)]),
        card("Idishlar juftligi", "Bir xil shakldagi idishlar hajmini ko‘z bilan solishtirish oson, har xil shaklli idishlarga esa aniq javob berib bo‘lmaydi.",
             70, "Har bir juftlikdagi idishlarning hajmini taqqoslang", figs=[one(70, 1), one(70, 2)]),
    ],
    examples=[
        ex("Ichimlik",
           "9 l suv, 4 l meva sharbati va 2 l shakar qiyomi aralashtirildi. Necha litr ichimlik bo‘ldi?",
           ["$9 + 4 + 2 = 15$."], "15 l", 70, "Oshxonada har xil retseptlar bo‘yicha ichimliklar", fig=one(70, 4)),
    ],
    qs=[
        num("To‘la bochkada 50 l suv. 30 l quyib olindi. Necha litr qoldi?", "20",
            ["$50 - 30 = 20$."], 71, "suv sig'adi. To‘la bochkadan"),
        num("Akvarium 28 l. Alisher 16 l suv quydi. Yana necha litr kerak?", "12",
            ["$28 - 16 = 12$."], 71, "Alisher uchun 28 litr hajmli akvarium"),
        num("9 l suv, 2 l sharbat va 8 l qiyom. Ichimlik necha litr?", "19",
            ["$9 + 2 + 8 = 19$."], 70, "Oshxonada har xil retseptlar bo‘yicha ichimliklar", fig=one(70, 4)),
        num("$57\\text{ kg} - 41\\text{ kg} = ?$ (kg)", "16", ["$57 - 41 = 16$."], 71, "9. Hisoblang."),
        ch("$25\\text{ l} \\;?\\; 52\\text{ l}$", LT, ["$25 < 52$."], 70, "Faqat bir turdagi kattaliklarni taqqoslash mumkin", fig=one(70, 3)),
        ch("Qaysi taqqoslashda xato bor?", ["$12\\text{ l} + 1\\text{ kg}$ va $13\\text{ l}$", "$25\\text{ l}$ va $52\\text{ l}$", "$15\\text{ kg}$ va $12\\text{ kg}$"],
           ["Litr bilan kilogrammni qo‘shib bo‘lmaydi."], 70, "Faqat bir turdagi kattaliklarni taqqoslash mumkin", fig=one(70, 3)),
        ch("Rasmda B + S = I va 4 + 5 = 9. I — idish. I qancha?", ["9", "4", "5", "1"],
           ["$4 + 5 = 9$."], 71, "Rasmdan foydalanib, bo‘sh kataklarni to'ldiring", fig=one(71, 2)),
    ])

# 39-mavzu --------------------------------------------------------------
lesson(
    "Kattaliklar: uzunlik, massa, hajm",
    figures=B.figs(72, 73),
    cards=[
        card("Kattalik", "**Kattalik** — predmetning o‘lchash mumkin bo‘lgan xossasi.\n\nUzunlik (cm, dm), massa (kg) va hajm (l) — kattaliklar.",
             72, "predmetning olchash mumkin", figs=[one(72, 1)]),
        card("Jadvaldagi so‘z", "A 14 + □ = 17, K □ + 10 = 18, T 17 − □ = 12 … Topilgan sonlar jadvalda 8 4 1 5 3 2 0 7 tartibida.\n\nSo‘z: **KATTALIK**.",
             72, "Amallarning noma’lum komponentini topib", figs=[one(72, 2)]),
    ],
    examples=[
        ex("Osh",
           "Oshpaz 5 kg go‘sht, shuncha guruch, 2 kg piyoz va 3 kg sabzi tayyorladi. Umumiy massa?",
           ["Guruch ham 5 kg.", "$5 + 5 + 2 + 3 = 15$."], "15 kg", 72,
           "Oshpaz osh tayyorlash uchun 5 kg go‘sht", fig=one(72, 3)),
    ],
    qs=[
        num("Sxema: go‘sht 6 kg, piyoz 3 kg, sabzi 4 kg. Jami necha kilogramm?", "13",
            ["$6 + 3 + 4 = 13$."], 73, "Sxema bo‘yicha masala tuzing", fig=one(73, 4)),
        num("$41\\text{ l} + 51\\text{ l} = ?$ (l)", "92", ["$41 + 51 = 92$."], 73, "Kattaliklarni taqqoslang", fig=one(73, 1)),
        num("$13 + 15 - \\square = 27$", "1", ["$13 + 15 = 28$.", "$28 - 27 = 1$."], 72,
            "Amallarning noma’lum komponentini topib", fig=one(72, 2)),
        ch("$46\\text{ kg} + 12\\text{ kg} \\;?\\; 24\\text{ kg} + 35\\text{ kg}$", LT, ["$58 < 59$."], 73, "Kattaliklarni taqqoslang"),
        ch("$34\\text{ kg} + 62\\text{ kg} \\;?\\; 43\\text{ kg} + 26\\text{ kg}$", GT, ["$96 > 69$."], 73, "Kattaliklarni taqqoslang"),
        ch("Chelak 10 l, kastrulka 5 l, banka 3 l. Kastrulkada 2 l suv qanday hosil qilinadi?",
           ["Kastrulkani to‘ldirib, undan bankani to‘ldiramiz", "Bankani ikki marta kastrulkaga quyamiz", "Chelakdan yarmini quyamiz"],
           ["Kastrulkaga 5 l quyamiz.", "Undan 3 l bankaga — kastrulkada $5 - 3 = 2$ l."], 73,
           "Suv to'ldirilgan chelakdan", fig=one(73, 3)),
    ])

# 40-mavzu --------------------------------------------------------------
lesson(
    "Kattaliklar va ularning xossalari",
    figures=B.figs(74, 75),
    cards=[
        card("O‘rin almashtirish", "Kattaliklarni qo‘shganda ham qo‘shiluvchilarning o‘rni almashsa, yig‘indi o‘zgarmaydi:\n\n"
             "23 kg + 15 kg = 15 kg + 23 kg = 38 kg.",
             74, "o'rin almashish qonuniga", figs=[one(74, 2), one(74, 3)]),
        card("Teskari so‘zlar", "Grafin finjondan **katta** — finjon grafindan **kichik**.\n\nJo‘va pichoqdan **uzun** — pichoq jo‘vadan **qisqa**.",
             75, "Tushirib qoldirilgan so‘zlarni yozing", figs=[one(75, 1)]),
    ],
    examples=[
        ex("Tort",
           "Qandolatchi 2 kg shakar, 4 kg un va 2 kg sariyog‘ aralashtirdi. Qancha aralashma bo‘ldi?",
           ["$2 + 4 + 2 = 8$."], "8 kg", 74, "Qandolatchi tort pishirish uchun 2 kg shakar"),
    ],
    qs=[
        num("Tort uchun 16 kg, pirog uchun 4 kg kam ho‘l meva kerak. Pirog uchun necha kilogramm?", "12",
            ["$16 - 4 = 12$."], 75, "Tort tayyorlash uchun 16 kg"),
        num("$(78 - 44) + 2 = ?$", "36", ["$78 - 44 = 34$.", "$34 + 2 = 36$."], 75, "9. Hisoblang."),
        num("Sxema: $41 + 42$, keyin 99 dan shu yig‘indini ayiramiz. Natija?", "16",
            ["$41 + 42 = 83$.", "$99 - 83 = 16$."], 75, "Natijani sxema bo'yicha toping", fig=one(75, 2)),
        num("$78\\text{ dm} + 21\\text{ dm} = ?$ (dm)", "99", ["$78 + 21 = 99$."], 74, "o'rin almashish qonuniga", fig=one(74, 3)),
        ch("Pichoq jo‘vadan …", ["qisqa", "uzun", "og‘ir", "katta"],
           ["Jo‘va pichoqdan uzun bo‘lsa, pichoq jo‘vadan qisqa."], 75, "Tushirib qoldirilgan so‘zlarni yozing", fig=one(75, 1)),
        ch("56 ni xonalar bo‘yicha yoying.", ["5 o‘nl. 6 birl.", "6 o‘nl. 5 birl.", "56 birl. 0 o‘nl.", "5 o‘nl. 0 birl."],
           ["$56 = 50 + 6$."], 74, "Sonlarni xonalar bo‘yicha yoying", fig=one(74, 4)),
        ch("30 cm va 3 dm ni taqqoslang.", ["30 cm = 3 dm", "30 cm > 3 dm", "30 cm < 3 dm"],
           ["3 dm = 30 cm."], 74, "o'rin almashish qonuniga", fig=one(74, 1)),
    ])

# 41-mavzu --------------------------------------------------------------
lesson(
    "Kattaliklar: jadval va masalalar",
    figures=B.figs(76, 77),
    cards=[
        card("Yig‘indi jadvali", "Kattaliklarni qo‘shganda o‘lchov birligi saqlanadi: 60 l + 30 l = 90 l.\n\n"
             "Noma’lum qo‘shiluvchi: 48 dm − 8 dm = 40 dm.",
             76, "Jadvalni to'ldiring.", figs=[one(76, 1), one(76, 2)]),
        card("Qulay usul", "$15\\text{ l} + 26\\text{ l} + 5\\text{ l} = (15 + 5) + 26 = 46$ l.",
             76, "Natijani qulay usul bilan hisoblang", figs=[one(76, 4)]),
    ],
    examples=[
        ex("Ikki yashik",
           "Birinchi yashikda 12 kg meva, ikkinchisida 3 kg ko‘p. Ikkala yashikda jami necha kilogramm?",
           ["Ikkinchi: $12 + 3 = 15$.", "Jami: $12 + 15 = 27$."], "27 kg", 76, "4. Masalani yeching.", fig=one(76, 5)),
    ],
    qs=[
        num("Rasmda 6 kg, 5 kg va 4 kg. Jami necha kilogramm?", "15",
            ["$6 + 5 + 4 = 15$."], 76, "Rasmda berilgan ma’lumotlar asosida masala", fig=one(76, 3)),
        num("$6\\text{ l} + 18\\text{ l} + 14\\text{ l} = ?$ (l)", "38",
            ["$6 + 14 = 20$.", "$20 + 18 = 38$."], 76, "Natijani qulay usul bilan hisoblang", fig=one(76, 4)),
        num("$30 + (80 - 60) = ?$", "50", ["$80 - 60 = 20$.", "$30 + 20 = 50$."], 77, "7. Hisoblang."),
        num("Birinchi yashikda 10 kg, ikkinchisida 8 kg kam. Ikkinchisida necha kilogramm?", "2",
            ["$10 - 8 = 2$."], 77, "Berilgan shart bo‘yicha masala tuzing"),
        ch("Birinchi ustun: 12 + 23 = B, 30 + 40 = O, 7 + 7 = D, 90 − 20 = O, 39 − 2 = M. Qaysi yong‘oq?",
           ["BODOM", "FUNDUK", "PISTA", "YONG‘OQ"],
           ["35 B, 70 O, 14 D, 70 O, 37 M."], 77, "Ifodalarning qiymatlarini hisoblang va qiymatlarga mos", fig=one(77, 1)),
        ch("To‘rtinchi ustun: 9 + 9, 31 + 14, 42 + 13, 30 + 41, 29 − 1. Qaysi yong‘oq?",
           ["PISTA", "BODOM", "FUNDUK", "YONG‘OQ"],
           ["18 P, 45 I, 55 S, 71 T, 28 A."], 77, "Ifodalarning qiymatlarini hisoblang va qiymatlarga mos", fig=one(77, 1)),
    ])

# 42-mavzu --------------------------------------------------------------
lesson(
    "Masalalar yechish: kattaliklar",
    figures=B.figs(78, 79),
    cards=[
        card("Bir nechta qism", "Butun 27, qismlar 12 va 8. Uchinchi qism: $27 - 12 - 8 = 7$.",
             78, "Dalada 12 ta, polizda esa 8 ta ariquti", figs=[one(78, 1), one(78, 2)]),
        card("Ifoda nimani bildiradi?", "Shkafda 15 ta tog‘ asali, 12 ta gul asali va 2 ta bo‘sh kuvacha.\n\n"
             "$15 + 12$ — asalli kuvachalar, $15 + 12 + 2$ — jami kuvachalar.",
             78, "Vinni-Puxning shkafida 15 ta", figs=[one(78, 3)]),
    ],
    examples=[
        ex("Vinni-Pux asali",
           "Vinni-Pux bochkadagi asalning 5 kg ini yedi. Boyqushga 3 kg kam asal qoldi. Bochkada qancha asal bo‘lgan?",
           ["Qolgan: $5 - 3 = 2$ kg.", "Bo‘lgan: $5 + 2 = 7$ kg."], "7 kg", 79, "Vinni-Pux asalning 5 kilogrammini"),
    ],
    qs=[
        num("Dalada 12 ta, polizda 8 ta ariquti. Jami 27 ta. Bog‘da nechta?", "7",
            ["$12 + 8 = 20$.", "$27 - 20 = 7$."], 78, "Dalada 12 ta, polizda esa 8 ta ariquti", fig=one(78, 2)),
        num("Bir son o‘yladim, unga 33 ni qo‘shib 76 hosil qildim. Qanday son?", "43",
            ["$76 - 33 = 43$."], 78, "unga 33 sonini qo'shdim"),
        num("92 ni 41 taga kamaytiring.", "51", ["$92 - 41 = 51$."], 78, "92 ni 41 taga kamaytiring"),
        num("Kuvachada 20 l, ikkinchisida 3 l kam. Ikkinchisida necha litr?", "17",
            ["$20 - 3 = 17$."], 79, "Masala tuzing. Uning yechimi", fig=one(79, 2)),
        ch("$18 + (32 - 21) \\;?\\; 15 + (57 - 43)$", EQ, ["$18 + 11 = 29$.", "$15 + 14 = 29$."], 79,
           "Ifodalarni hisoblang va ularning qiymatlarini taqqoslang"),
        ch("Lola hammadan kam, Davron hammadan ko‘p yedi, Botir Komrondan kam yedi. Ortib borish tartibi?",
           ["Lola, Botir, Komron, Davron", "Davron, Komron, Botir, Lola", "Lola, Komron, Botir, Davron"],
           ["Eng kam — Lola, eng ko‘p — Davron.", "Botir Komrondan oldin."], 79, "Lola hammadan kam yedi"),
    ])

finish()
