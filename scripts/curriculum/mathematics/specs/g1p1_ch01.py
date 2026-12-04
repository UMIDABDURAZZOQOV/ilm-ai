"""Matematika 1-sinf, 1-qism: 1-8-mavzular (narsalar, shakllar, guruhlar). PDF 5-20."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 1)
one = B.one

start("math-uz-g1-p1", 1, "Narsalar, shakllar va guruhlar",
      "grade1/g1p1-ch01-narsalar-shakllar.json", first=1)

# 1-mavzu ---------------------------------------------------------------
lesson(
    "Narsalarning xossalari",
    figures=B.figs(5, 6),
    cards=[
        card("Shakli, rangi, o‘lchami",
             "Har bir narsaning **shakli**, **rangi** va **o‘lchami** bor. Shu belgilar bo‘yicha narsalarni taqqoslaymiz.",
             5, "Shakli, o‘lchami va rangi bo'yicha sizga tanish bo‘lgan", figs=[one(5, 1), one(5, 4)]),
        card("Shakllar",
             "Bular shakllar: kvadrat, romb, doira, uchburchak, to‘g‘ri to‘rtburchak.",
             5, "Siz quyidagi shakllardan qaysilarini bilasiz?", figs=[one(5, 3)]),
        card("Narsa va shakl",
             "Narsalar shakllarga o‘xshaydi. Quyosh — doiraga. Somsa — uchburchakka.",
             6, "Rasm hamda unga o'xshash shaklni chiziq yordamida", figs=[one(6, 4)]),
    ],
    examples=[
        ex("Tokchadagi narsalar",
           "Javonning pastki tokchasida koptok, soat va globus bor. Ular qaysi shaklga o‘xshaydi?",
           ["Koptok, soat, globus — hammasi dumaloq.", "Dumaloq shakl — doira."], "Doira", 6,
           "tokchada joylashgan narsalar uchun umumiy shakl", fig=one(6, 1)),
    ],
    qs=[
        num("Rasmda nechta shakl bor?", "5",
            ["Sanaymiz: kvadrat, romb, doira, uchburchak, to‘g‘ri to‘rtburchak.", "Hammasi 5 ta."], 5,
            "Siz quyidagi shakllardan qaysilarini bilasiz?", fig=one(5, 3)),
        num("Bu qatorda nechta doira bor?", "5",
            ["Birinchi shakl — kvadrat, u doira emas.", "Qolganlari doira: 1, 2, 3, 4, 5."], 5,
            "Shakli, o‘lchami va rangi bo'yicha sizga tanish bo‘lgan", fig=one(5, 4)),
        ch("Rasmdagi sariq shakl qaysi?", ["Uchburchak", "Doira", "Kvadrat", "Romb"],
           ["Sariq rangli shaklni topamiz.", "Uning 3 ta burchagi bor — bu uchburchak."], 5,
           "Siz quyidagi shakllardan qaysilarini bilasiz?", fig=one(5, 3)),
        ch("Quyosh qaysi shaklga o‘xshaydi?", ["Doira", "Uchburchak", "Kvadrat"],
           ["Quyosh dumaloq.", "Dumaloq shakl — doira."], 6,
           "Rasm hamda unga o'xshash shaklni chiziq yordamida", fig=one(6, 4)),
        ch("Somsa qaysi shaklga o‘xshaydi?", ["Uchburchak", "Doira", "Kvadrat"],
           ["Somsaning 3 ta burchagi bor.", "U uchburchakka o‘xshaydi."], 6,
           "Rasm hamda unga o'xshash shaklni chiziq yordamida", fig=one(6, 4)),
        ch("Javonning o‘rta tokchasidagi narsalar qaysi shaklga o‘xshaydi?", ["Uchburchak", "Doira", "Kvadrat"],
           ["U yerda chizg‘ich, belgi va yelkanli qayiq bor.", "Hammasining 3 ta burchagi bor — uchburchak."], 6,
           "tokchada joylashgan narsalar uchun umumiy shakl", fig=one(6, 1)),
    ])

# 2-mavzu ---------------------------------------------------------------
lesson(
    "O‘xshashlik va farq",
    figures=B.figs(7, 8),
    cards=[
        card("Juft so‘zlar",
             "Narsalarni shunday so‘zlar bilan taqqoslaymiz: baland — past, keng — tor, uzun — qisqa, katta — kichik.",
             7, "baland — past keng — tor uzun — qisqa", figs=[one(7, 1)]),
        card("Minoralar",
             "Minoralar o‘xshash: hammasi baland. Lekin ular farq ham qiladi: biri balandroq, biri kengroq.",
             7, "foydalanib, minoralarni taqqoslang", figs=[one(7, 2)]),
        card("Kichrayib boradi",
             "Gullar bir xil, lekin o‘lchami farq qiladi: ular kichrayib boradi.",
             8, "ular kichrayib borsin", figs=[one(8, 2)]),
    ],
    examples=[
        ex("Qaysi minora farq qiladi?",
           "Rasmdagi beshta minoradan qaysi biri boshqalaridan farq qiladi?",
           ["Islomxo‘ja, Kalon, Kalta Minor va Jarqo‘rg‘on minoralari g‘ishtdan qurilgan.",
            "Toshkent televizion minorasi ingichka va temirdan qurilgan."],
           "Toshkent televizion minorasi", 7, "Rasmda qaysi minora boshqalaridan farq qiladi?", fig=one(7, 2)),
    ],
    qs=[
        num("Rasmda nechta minora bor?", "5",
            ["Minoralarni chapdan sanaymiz.", "1, 2, 3, 4, 5 — hammasi 5 ta."], 7,
            "foydalanib, minoralarni taqqoslang", fig=one(7, 2)),
        num("Kataklarda nechta gul bor?", "5",
            ["Har bir katakda bitta gul.", "Kataklar 5 ta, gullar ham 5 ta."], 8,
            "Bo'sh kataklarga gullarni shunday chizingki", fig=one(8, 2)),
        ch("Qaysi minora eng baland?", ["Televizion minora", "Kalta Minor", "Islomxo‘ja minorasi"],
           ["Minoralarning uchini taqqoslaymiz.", "Televizion minora eng baland."], 7,
           "Rasmda qaysi minora boshqalaridan farq qiladi?", fig=one(7, 2)),
        ch("Qaysi minora eng keng?", ["Kalta Minor", "Televizion minora", "Jarqo‘rg‘on minorasi"],
           ["Minoralarning enini taqqoslaymiz.", "Kalta Minor eng keng va yo‘g‘on."], 7,
           "foydalanib, minoralarni taqqoslang", fig=one(7, 2)),
        ch("Qaysi daraxt baland?", ["Chapdagi daraxt", "O‘ngdagi daraxt", "Ikkalasi teng"],
           ["Ikki daraxtni taqqoslaymiz.", "Chapdagisi kattaroq va balandroq."], 8,
           "Baland daraxt tagiga maysa chizing", fig=one(8, 1)),
        ch("«Baland» so‘zining jufti qaysi?", ["past", "keng", "uzun", "kichik"],
           ["Baland — past.", "Ular qarama-qarshi so‘zlar."], 7, "baland — past keng — tor uzun — qisqa"),
        ch("«Uzun» so‘zining jufti qaysi?", ["qisqa", "tor", "past", "katta"],
           ["Uzun — qisqa.", "Ular qarama-qarshi so‘zlar."], 7, "baland — past keng — tor uzun — qisqa"),
    ])

# 3-mavzu ---------------------------------------------------------------
lesson(
    "Narsalarning joylashishi",
    figures=B.figs(9, 10),
    cards=[
        card("Qayerda?",
             "Narsa qayerdaligini shunday aytamiz: **tepada**, **pastda**, **chapda**, **o‘ngda**.",
             9, "tepada pastda chapda o'ngda", figs=[one(9, 1)]),
        card("Bayroq va gerb",
             "O‘zbekiston bayrog‘ida tepada — havorang, pastda — yashil yo‘l bor. Oyning o‘ng tomonida yulduzlar bor.",
             9, "Tayanch so'zlardan foydalanib, O'zbekistonning gerb va", figs=[one(9, 2)]),
        card("Katakning tomonlari",
             "Har bir katakning 4 ta tomoni bor: chap, o‘ng, tepa, past.",
             10, "4 ta tomoni bor: chap, o'ng, tepa, past", figs=[one(10, 1)]),
    ],
    examples=[
        ex("Qaysi hayvon?",
           "O‘ng tomonida undan baland hayvon yo‘q. U qaysi hayvon?",
           ["Hayvonlar: arslon, tuya, kenguru, arslon, fil, yo‘lbars.",
            "Filning o‘ng tomonida faqat kichkina yo‘lbars bor."], "Fil", 10,
           "baland hayvon yo'q. U", fig=one(10, 3)),
    ],
    qs=[
        num("Qatorda nechta hayvon bor?", "6",
            ["Chapdan sanaymiz: arslon, tuya, kenguru, arslon, fil, yo‘lbars.", "Hammasi 6 ta."], 10,
            "Chap tomonida tuya, o‘ng tomonida esa arslon", fig=one(10, 3)),
        num("Ikki rasm orasida nechta farq bor?", "5",
            ["Kitobda aytilgan: beshta farqni toping.", "Farqlar 5 ta."], 9,
            "Quyidagi rasmlar orasidagi beshta farqni toping", fig=one(9, 3)),
        ch("Chap tomonida tuya, o‘ng tomonida arslon. U kim?", ["Kenguru", "Fil", "Yo‘lbars"],
           ["Tuyani topamiz, keyin uning o‘ng tomoniga qaraymiz.", "Tuya va arslon orasida kenguru turibdi."], 10,
           "Chap tomonida tuya, o‘ng tomonida esa arslon", fig=one(10, 3)),
        ch("Filning o‘ng tomonida qaysi hayvon turibdi?", ["Yo‘lbars", "Kenguru", "Tuya"],
           ["Filni topamiz.", "Uning o‘ng tomonida yo‘lbars bor."], 10,
           "baland hayvon yo'q. U", fig=one(10, 3)),
        ch("Bayroqning tepasidagi rang qaysi?", ["Havorang", "Yashil", "Oq"],
           ["Bayroqning tepasiga qaraymiz.", "Tepada havorang yo‘l."], 9,
           "Tayanch so'zlardan foydalanib, O'zbekistonning gerb va", fig=one(9, 2)),
        ch("Bayroqning pastidagi rang qaysi?", ["Yashil", "Havorang", "Oq"],
           ["Bayroqning pastiga qaraymiz.", "Pastda yashil yo‘l."], 9,
           "Tayanch so'zlardan foydalanib, O'zbekistonning gerb va", fig=one(9, 2)),
    ])

# 4-mavzu ---------------------------------------------------------------
lesson(
    "Narsalar sanog‘i",
    figures=B.figs(11, 12),
    cards=[
        card("Sanaymiz",
             "Bir, ikki, uch, to‘rt, besh, olti, yetti, sakkiz, to‘qqiz.",
             11, "Bir, ikki, uch, to'rt, besh, olti, yetti, sakkiz,", figs=[one(11, 1)]),
        card("Tartib bilan sanash",
             "Narsalarni tartib bilan sanaymiz: birinchi, ikkinchi, uchinchi... Shunda adashmaymiz.",
             12, "birinchi piramida, birinchi koptok, ikkinchi", figs=[one(12, 3)]),
        card("Chapdan va o‘ngdan",
             "Vagonlarni chapdan ham, o‘ngdan ham sanash mumkin.",
             12, "qizcha poyezdning chap tomonidan uchinchi", figs=[one(12, 1)]),
    ],
    examples=[
        ex("Orasida nechta vagon?",
           "Poyezdda 8 ta vagon bor. Qizcha chapdan uchinchi vagonda, bola o‘ngdan uchinchi vagonda. Ular orasida nechta vagon bor?",
           ["Qizcha chapdan 3-vagonda.", "O‘ngdan 3-vagon — bu chapdan 6-vagon.",
            "3- va 6-vagon orasida 4- va 5-vagon bor."], "2 ta vagon", 12,
           "qizcha poyezdning chap tomonidan uchinchi", fig=one(12, 1)),
    ],
    qs=[
        num("Poyezdda nechta vagon bor?", "8",
            ["Parovozni sanamaymiz.", "Vagonlarni sanaymiz: 1, 2, 3, 4, 5, 6, 7, 8."], 12,
            "qizcha poyezdning chap tomonidan uchinchi", fig=one(12, 1)),
        num("Rasmda nechta piramidacha bor?", "7",
            ["Faqat piramidachalarni sanaymiz.", "1, 2, 3, 4, 5, 6, 7."], 12,
            "Koptok va piramidachalarni sanang", fig=one(12, 3)),
        num("Rasmda nechta koptok bor?", "4",
            ["Faqat koptoklarni sanaymiz.", "1, 2, 3, 4."], 12,
            "Koptok va piramidachalarni sanang", fig=one(12, 3)),
        num("Qizcha chapdan beshinchi vagonda, bola o‘ngdan beshinchi vagonda. Ular orasida nechta vagon bor?", "0",
            ["O‘ngdan 5-vagon — bu chapdan 4-vagon.", "Bola 4-vagonda, qizcha 5-vagonda — ular yonma-yon.",
             "Orasida vagon yo‘q."], 12, "Agar qizcha chap tomondan beshinchi vagonda", fig=one(12, 2)),
        num("Kiyikchaning nechta oyog‘i bor?", "4",
            ["Kiyikchaning oyoqlarini sanaymiz.", "1, 2, 3, 4."], 12,
            "Rasmdagi oyoqlarni sanang", fig=one(12, 5)),
        ch("Qaysi narsaning bitta oyog‘i bor?", ["Svetofor", "Kiyikcha", "Qizcha"],
           ["Kiyikchaning 4 ta, qizchaning 2 ta oyog‘i bor.", "Svetofor bitta ustunda turibdi."], 12,
           "Rasmdagi oyoqlarni sanang", fig=one(12, 5)),
    ])

# 5-mavzu ---------------------------------------------------------------
lesson(
    "Yassi va hajmli shakllar",
    figures=B.figs(13, 14),
    cards=[
        card("Yassi va hajmli",
             "Romb — **yassi** shakl, u qog‘ozda yotadi. Piramida — **hajmli** shakl, uni qo‘lga olish mumkin.",
             13, "hajmli shakllar", figs=[one(13, 1)]),
        card("Juftlar",
             "Doira — shar. Kvadrat — kub. Uchburchak — piramida. To‘g‘ri to‘rtburchak — kuboid.",
             13, "kuboid (to'g'ri burchakli", figs=[one(13, 3)]),
        card("Yodgorliklarda shakllar",
             "Mustaqillik va ezgulik monumentining tepasida shar bor.",
             13, "Mustaqillik va ezgulik monumenti", figs=[one(13, 2)]),
    ],
    examples=[
        ex("Minorada nechta kub?",
           "Minorada nechta kub bor?",
           ["Tepadan sanaymiz: 1 ta yashil kub.", "Keyingi qatorlarda 2 ta va yana 2 ta kub.",
            "Eng pastda 4 ta kub.", "Hammasini sanasak — 9 ta."], "9 ta kub", 14,
           "Minorada nechta kub bor?", fig=one(14, 2)),
    ],
    qs=[
        num("Minoraning eng pastki qatorida nechta kub bor?", "4",
            ["Eng pastki qatorga qaraymiz.", "Sariq, qizil, yashil, qizil — 4 ta."], 14,
            "Eng pastki qatorda nechta kub bor?", fig=one(14, 2)),
        num("Minorada nechta konus bor?", "3",
            ["Konus — uchi o‘tkir ko‘k shakl.", "Tepada 1 ta, chetlarda 2 ta: hammasi 3 ta."], 14,
            "Ushbu minorani yasash uchun qanday shakllar", fig=one(14, 2)),
        ch("Minoraning eng balandida qanday shakl turibdi?", ["Konus", "Kub", "Shar"],
           ["Eng tepaga qaraymiz.", "U yerda uchi o‘tkir ko‘k konus."], 14,
           "Eng balandda qanday shakl turibdi?", fig=one(14, 2)),
        ch("Minorada qaysi rangli kub ko‘p?", ["Hammasi teng", "Qizil", "Sariq", "Yashil"],
           ["Qizil kublar — 3 ta, sariq — 3 ta, yashil — 3 ta.", "Hammasi teng."], 14,
           "Qanday kub ko'proq: qizilmi, sariqmi yoki", fig=one(14, 2)),
        ch("Qaysi shakl yassi?", ["Doira", "Shar", "Kub", "Konus"],
           ["Shar, kub va konus — hajmli.", "Doira — yassi."], 13, "hajmli shakllar", fig=one(13, 3)),
        ch("Sovg‘a qutisi qaysi shaklga o‘xshaydi?", ["Kub", "Shar", "Konus"],
           ["Qutining hamma tomoni kvadrat.", "Bu — kub."], 14,
           "Narsalar va ularga mos shakllarni chiziqlar yordamida", fig=one(14, 1)),
    ])

# 6-mavzu ---------------------------------------------------------------
lesson(
    "Vaqt bo‘yicha ketma-ketlik",
    figures=B.figs(15, 16),
    cards=[
        card("Oldin va keyin",
             "Ketma-ketlikni shunday aytamiz: **oldin**, **keyin**, **birinchi**, **oxirgi**.",
             15, "oldin keyin birinchi oxirgi", figs=[one(15, 1)]),
        card("Paxtadan mato",
             "Avval urug‘ ekiladi. Keyin nihol chiqadi, paxta o‘sadi. Paxtadan ip, ipdan mato bo‘ladi.",
             15, "Rasmlarning mantiqiy ketma-ketligini ko'rsating", figs=[one(15, 2)]),
        card("Hafta kunlari",
             "Dushanba, seshanba, chorshanba, payshanba, juma, shanba, yakshanba.",
             16, "Hafta kunlarini chiziqlar yordamida to'g'ri tartibda"),
    ],
    examples=[
        ex("Qaysi rasm birinchi?",
           "Paxta rasmlaridan qaysi biri birinchi keladi?",
           ["Hamma narsa urug‘dan boshlanadi.", "Qo‘l yerga urug‘ tashlayotgan rasm — birinchi."],
           "Urug‘ ekish", 15, "Rasmlarning mantiqiy ketma-ketligini ko'rsating", fig=one(15, 2)),
    ],
    qs=[
        num("Haftada nechta kun bor?", "7",
            ["Dushanba, seshanba, chorshanba, payshanba, juma, shanba, yakshanba.", "Hammasi 7 ta."], 16,
            "Hafta kunlarini chiziqlar yordamida to'g'ri tartibda"),
        num("Bu shakl nechta bir xil kubdan qilingan?", "4",
            ["Pastda 3 ta kub: yashil, sariq, qizil.", "Tepada 1 ta ko‘k kub. Hammasi 4 ta."], 16,
            "To'rtta bir xil kubdan shakl hosil qilindi", fig=one(16, 2)),
        ch("Paxta rasmlaridan qaysi biri oxirgi keladi?", ["Mato", "Urug‘ ekish", "Nihol", "Ip"],
           ["Urug‘ — nihol — paxta — ip — mato.", "Oxirgisi — mato."], 15,
           "Rasmlarning mantiqiy ketma-ketligini ko'rsating", fig=one(15, 2)),
        ch("Nihol chiqqandan keyin nima bo‘ladi?", ["Paxta o‘sadi", "Urug‘ ekiladi", "Mato to‘qiladi"],
           ["Urug‘dan nihol chiqadi.", "Keyin nihol o‘sib, paxta ochiladi."], 15,
           "Rasmlarning mantiqiy ketma-ketligini ko'rsating", fig=one(15, 2)),
        ch("Dushanbadan keyin qaysi kun keladi?", ["Seshanba", "Chorshanba", "Yakshanba", "Juma"],
           ["Hafta dushanbadan boshlanadi.", "Undan keyin seshanba."], 16,
           "Hafta kunlarini chiziqlar yordamida to'g'ri tartibda"),
        ch("Haftaning oxirgi kuni qaysi?", ["Yakshanba", "Shanba", "Dushanba"],
           ["Shanbadan keyin yakshanba keladi.", "Yakshanba — oxirgi kun."], 16,
           "Hafta kunlarini chiziqlar yordamida to'g'ri tartibda"),
    ])

# 7-mavzu ---------------------------------------------------------------
lesson(
    "Narsalar guruhi",
    figures=B.figs(17, 18),
    cards=[
        card("Guruhlar",
             "Narsalarni guruhlarga ajratamiz. Guruhlar **teng** yoki **teng emas** bo‘ladi.",
             17, "guruhlar teng emas", figs=[one(17, 1)]),
        card("Umumiy nom",
             "Narsalarni umumiy belgisiga qarab guruhlaymiz va guruhga umumiy nom beramiz.",
             17, "Narsalarni ularni umumlashtiruvchi belgilarga", figs=[one(17, 3)]),
        card("= va ≠",
             "Guruhlarda narsalar bir xil bo‘lsa — guruhlar teng (=). Bir xil bo‘lmasa — teng emas (≠).",
             18, "GURUHLAR TENG EMAS", figs=[one(18, 1)]),
    ],
    examples=[
        ex("Umumiy nom bering",
           "Bir qatorda shkaf, stul, stol bor. Ikkinchi qatorda choynak, piyola, likopcha, qoshiq bor. Ularga umumiy nom bering.",
           ["Shkaf, stul, stol — uyda o‘tirish va narsa qo‘yish uchun.", "Bular — mebel.",
            "Choynak, piyola, likopcha — ovqat va choy uchun. Bular — idishlar."], "Mebel va idishlar", 17,
           "Har bir qatordagi narsalarga qarab, ularga mos umumiy", fig=one(17, 4)),
    ],
    qs=[
        num("Yuqori qatorda nechta o‘yinchoq bor?", "4",
            ["Mashina, ayiqcha, piramidacha, qo‘g‘irchoq.", "Hammasi 4 ta."], 17,
            "Har bir qatordagi narsalarga qarab, ularga mos umumiy", fig=one(17, 5)),
        num("Mebel qatorida nechta narsa bor?", "4",
            ["Shkaf, stul, stol, yana shkaf.", "Hammasi 4 ta."], 17,
            "Har bir qatordagi narsalarga qarab, ularga mos umumiy", fig=one(17, 4)),
        ch("Pastki qatordagilarga umumiy nom bering.", ["Qushlar", "O‘yinchoqlar", "Idishlar"],
           ["Burgut, xo‘roz, pelikan, to‘tiqush.", "Bular — qushlar."], 17,
           "Har bir qatordagi narsalarga qarab, ularga mos umumiy", fig=one(17, 5)),
        ch("Palov uchun qaysi masalliq kerak?", ["Guruch", "Bodring", "Bulg‘or qalampiri"],
           ["Palov guruch, sabzi, piyoz va go‘shtdan tayyorlanadi.", "Guruch kerak."], 17,
           "Oshpaz ovqat tayyorlayapti", fig=one(17, 2)),
        ch("TILAK va KALIT so‘zlaridagi harflar guruhi:", ["Teng (=): harflar bir xil", "Teng emas (≠): KALITda harf ko‘p", "Teng emas (≠): TILAKda harf ko‘p"],
           ["TILAK: T, I, L, A, K. KALIT: K, A, L, I, T.", "Harflar bir xil — guruhlar teng."], 18,
           "belgisini qo'ying"),
        ch("VAQT va OVQAT so‘zlaridagi harflar guruhi:", ["Teng emas (≠): OVQATda O harfi ortiqcha", "Teng (=): harflar bir xil", "Teng emas (≠): VAQTda harf ko‘p"],
           ["OVQAT so‘zida O harfi bor.", "VAQT so‘zida O yo‘q — guruhlar teng emas."], 18,
           "belgisini qo'ying"),
    ])

# 8-mavzu ---------------------------------------------------------------
lesson(
    "Guruhlarni taqqoslash",
    figures=B.figs(19, 20),
    cards=[
        card("Shuncha, ko‘p, kam",
             "Pushti doiralar — 3 ta, ko‘k doiralar — 5 ta. Ko‘k doiralar **ko‘p**, pushti doiralar **kam**.",
             19, "shuncha ko‘p kam", figs=[one(19, 1)]),
        card("Juftlab taqqoslash",
             "Har bir uchburchakni bitta kvadrat bilan juftlaymiz. Juftsiz qolgan narsalar qaysi guruhda bo‘lsa, o‘sha guruh ko‘p.",
             19, "qancha bo‘lsa, shuncha", figs=[one(19, 4)]),
        card("Uychalar",
             "4 ta uchburchak va 4 ta kvadratdan 4 ta uycha bo‘ldi. Uchburchaklar qancha bo‘lsa, kvadratlar shuncha.",
             19, "Uchburchak va kvadrat shakllardan uychalar yig'ing", figs=[one(19, 3)]),
    ],
    examples=[
        ex("Gullar yetarlimi?",
           "Jasur har bir o‘qituvchisiga bittadan gul bermoqchi. Gullar yetarlimi? Yana nechta gul kerak?",
           ["O‘qituvchilar — 5 ta.", "Gullar — 3 ta.", "Har bir gulni bitta o‘qituvchi bilan juftlaymiz: 2 ta o‘qituvchiga gul yetmaydi."],
           "Yetmaydi, yana 2 ta gul kerak", 19, "Jasur har bir o'qituvchisiga bittadan gul sovg'a qilmoqchi", fig=one(19, 2)),
    ],
    qs=[
        num("Ko‘k doiralar nechta?", "5",
            ["Faqat ko‘k doiralarni sanaymiz.", "1, 2, 3, 4, 5."], 19, "shuncha ko‘p kam", fig=one(19, 1)),
        num("Binoda nechta deraza bor?", "6",
            ["Tepada 3 ta, pastda 3 ta deraza.", "Hammasi 6 ta."], 20,
            "bino derazalari va bolalar soni teng", fig=one(20, 1)),
        ch("Qaysi doiralar ko‘p?", ["Ko‘k doiralar", "Pushti doiralar", "Teng"],
           ["Ko‘k — 5 ta, pushti — 3 ta.", "Ko‘k doiralar ko‘p."], 19, "shuncha ko‘p kam", fig=one(19, 1)),
        ch("Sharlar qaysi tomonda ko‘proq?", ["O‘ng tomonda", "Chap tomonda", "Teng"],
           ["Chap tomonda 4 ta shar.", "O‘ng tomonda 5 ta shar — ko‘proq."], 20,
           "Sharlar qaysi tomonda ko'proq", fig=one(20, 1)),
        ch("Kimlar kamroq: qizlarmi yoki o‘g‘il bolalarmi?", ["Qizlar", "O‘g‘il bolalar", "Teng"],
           ["Qizlar — 2 ta, o‘g‘il bolalar — 3 ta.", "Qizlar kamroq."], 20,
           "Kimlar kamroq: qizlarmi yoki o‘g‘il bolalarmi?", fig=one(20, 1)),
        ch("Derazalar va bolalar soni teng bo‘ladimi?", ["Yo‘q, derazalar ko‘p", "Ha, teng", "Yo‘q, bolalar ko‘p"],
           ["Derazalar — 6 ta, bolalar — 5 ta.", "Bitta deraza ortib qoladi: derazalar ko‘p."], 20,
           "bino derazalari va bolalar soni teng", fig=one(20, 1)),
    ])

finish()
