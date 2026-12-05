"""Matematika 3-sinf, 1-qism: ko‘p xonali sonlar, qo‘shish va ayirish — kitobdagi 10-22-mavzular va yakuniy dars, 10-darsdan boshlab. PDF 32-72."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 1)
one = B.one

start("math-uz-g3-p1", 3, "Ko‘p xonali sonlar, qo‘shish va ayirish",
      "grade3/g3p1-ch02-kop-xonali-sonlar.json", first=10)


# 10-mavzu ------------------------------------------------------------
lesson(
    "Ko‘p xonali sonlar",
    figures=B.figs(32, 33, 34),
    cards=[
        card("Xona va sinflar",
             "Yozuvda sonning har bir raqami ma’lum o‘rinni egallaydi — bu o‘rin xona deyiladi: birlar, o‘nlar, yuzlar.\n\n"
             "Ko‘p xonali sonlar o‘ngdan boshlab uchta raqamli guruhlarga — sinflarga bo‘linadi: birlar sinfi va minglar sinfi. "
             "Masalan, 258 169: minglar sinfida 258, birlar sinfida 169 — «ikki yuz ellik sakkiz ming bir yuz oltmish to‘qqiz».",
             33, "Bu o‘rin xona deb ataladi.", figs=[one(33, 1), one(32, 1)]),
        card("Minglar va birliklardan son tuzish",
             "Minglar sinfidagi son nechta minglik borligini, birlar sinfidagi son esa nechta birlik borligini bildiradi.\n\n"
             "65 ta minglik va 567 ta birlik: 65 567. 1 ta minglik va 355 ta birlik: 1 355. 70 ta minglik va 400 ta birlik: 70 400.",
             33, "uchta raqamdan iborat guruhlarga bo‘linadi."),
    ],
    examples=[
        ex("Muzey",
           "Nukusdagi I. V. Savitskiy nomidagi san’at muzeyi soat 9:00 da ochilib, 17:00 da yopiladi. Muzey kuniga necha soat ishlaydi?",
           ["$17 - 9 = 8$."], "8 soat", 34, "Muzey kuniga necha soat ishlaydi?"),
    ],
    qs=[
        ch("76, 894, 308, 38, 3, 8, 17, 72, 172, 225, 95, 5 sonlaridan qaysilari uch xonali?",
           ["894, 308, 172, 225", "894, 308, 172, 225, 95", "76, 894, 308, 172", "308, 172, 225, 72"],
           ["Uch xonali sonda uchta raqam bor: 894, 308, 172, 225.", "Bir xonalilar: 3, 8, 5; ikki xonalilar: 76, 38, 17, 72, 95."],
           32, "Sonlarni uchta guruhga bo‘ling:"),
        num("325 sonida jami nechta o‘nlik bor?", "32",
            ["325 = 3 yuzlik 2 o‘nlik 5 birlik.", "3 yuzlik = 30 o‘nlik; $30 + 2 = 32$ o‘nlik."], 32, "Har bir sonda nechta yuzlik, o‘nlik va birlik bor?"),
        num("Qoraqalpog‘iston maydoni 166 600 kvadrat kilometr. Bu sonni yozishda nechta raqam ishtirok etgan?", "6",
            ["Minglar sinfida 166 — 3 ta raqam.", "Birlar sinfida 600 — 3 ta raqam.", "$3 + 3 = 6$."], 32, "Bu sonlarda nechta raqam ishtirok etgan?"),
        num("Rasmdagi jadvalda minglar sinfida 95, birlar sinfida 161 yozilgan. Bu son nechta raqamdan iborat?", "5",
            ["Son: 95 161.", "Minglar sinfida 2 ta, birlar sinfida 3 ta raqam: $2 + 3 = 5$."], 33, "Yozilgan sonlarni o‘qing.", fig=one(33, 2)),
        num("380 ta minglik va 607 ta birlikdan iborat sonni yozing.", "380607",
            ["Minglar sinfi — 380, birlar sinfi — 607.", "Son: 380 607."], 33, "b) 380 ta minglik 607 ta birlik;"),
        num("Tenglamani yeching: $a : 7 = 29 + 41$.", "490",
            ["$29 + 41 = 70$.", "Noma’lum bo‘linuvchi: $a = 70 \\cdot 7 = 490$."], 33, "Tenglamalarni yeching."),
        num("Hisoblang (javobni santimetrda yozing): $9 \\text{ m} - 1 \\text{ m } 6 \\text{ cm} - (5 \\text{ m } 39 \\text{ cm} + 24 \\text{ dm } 5 \\text{ cm})$.", "10",
            ["Santimetrga o‘tkazamiz: 900, 106, 539, 245.", "Qavs: $539 + 245 = 784$.", "$900 - 106 - 784 = 10$ cm."], 33, "9 m - 1 m 6 cm - (5 m 39 cm"),
        num("Muzeyda 47 ta qoraqalpoq rassomlari asari, ulardan ikki marta ko‘p o‘zbek rassomlari asari bor. Jami 235 ta asar bo‘lsa, rus rassomlarining nechta asari bor?", "94",
            ["O‘zbek rassomlari: $47 \\cdot 2 = 94$.", "Rus rassomlari: $235 - 47 - 94 = 94$."], 34, "rus rassomlarining nechta asari joy olgan?", fig=one(34, 1)),
        num("Bir nechta rassom ko‘rgazmaga 50 ta surat berdi. Har biri kamida bitta surat berdi va ularning suratlari soni har xil. Ko‘pi bilan nechta rassom bo‘lishi mumkin?", "9",
            ["Rassomlar ko‘p bo‘lishi uchun eng kichik har xil sonlarni olamiz: 1, 2, 3, ...", "$1 + 2 + \\dots + 9 = 45 \\le 50$ — oxirgisi 14 ta bersa, jami 50.", "$1 + 2 + \\dots + 10 = 55 > 50$ — 10 ta rassom bo‘lolmaydi."],
            34, "nechta rassom bo‘lishi mumkin?"),
        ch("Hisoblang: A $700 - 176 + 283$, E $543 + 207 - 615$, B $16 \\cdot 4 + 23 \\cdot 8$, R $500 : 5 - 720 : 9$, D $(673 - 594) \\cdot 3$, Q $26 \\cdot 5 + 14 \\cdot 7$. Rasmdagi jadval sonlariga mos harflarni o‘qing. Zamonaviy qoraqalpoq adabiy tili asoschisi kim?",
           ["BERDAQ", "BEDRAQ", "BARDEQ", "QERDAB"],
           ["A 807, E 135, B 248, R 20, D 237, Q 228.", "248 135 20 237 807 228 — B E R D A Q."],
           34, "qoraqalpoq adabiy tili asoschisi kimligini toping.", fig=one(34, 2)),
    ])

# 11-mavzu ------------------------------------------------------------
lesson(
    "Pozitsion sanoq sistemasi",
    figures=B.figs(35, 36, 37),
    cards=[
        card("O‘nta raqam",
             "Biz sonlarni 10 ta raqam bilan yozamiz: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9. Ular arab raqamlari deyiladi, lekin Hindistonda kashf qilingan.\n\n"
             "0 raqami tufayli eng uzun sonlarni ham o‘nta raqam yordamida yozish mumkin bo‘ldi.",
             35, "Boshqa xalqlarda bo‘lmagan 0 raqami", figs=[one(35, 3), one(35, 1)]),
        card("Pozitsion sanoq sistemasi",
             "Raqamning qiymati uning qaysi xonada turganiga bog‘liq. 528 sonida 5 — 5 yuzlik, 2 — 2 o‘nlik, 8 — 8 birlik.\n\n"
             "528 da to‘liq o‘nliklar soni — 52, to‘liq yuzliklar soni — 5.",
             35, "Bu raqamning qiymati uning joylashgan o‘rniga bog‘liqligini anglatadi."),
        card("Rim raqamlari",
             "Rim yozuvida: I = 1, V = 5, X = 10, L = 50, C = 100. Kichik raqam katta raqamdan keyin tursa qo‘shiladi, oldin tursa ayiriladi: XII = 12, IX = 9, XXV = 25, LIII = 53.",
             36, "Sonlarni arab raqamlarida yozing va amallarni bajaring."),
    ],
    examples=[
        ex("Esdalik sovg‘alar",
           "3 ta magnitli esdalik sovg‘a uchun 60 000 so‘m to‘landi. 5 ta magnit uchun qancha to‘lash kerak?",
           ["Bitta magnit: $60\\,000 : 3 = 20\\,000$ so‘m.", "5 ta magnit: $20\\,000 \\cdot 5 = 100\\,000$ so‘m."],
           "100 000 so‘m", 37, "5 ta magnit uchun qancha to‘lash kerak?"),
    ],
    qs=[
        ch("Rasmdagi misollarni yeching (S $235 + 123$, O $683 - 541$, H $708 + 213$, N $562 - 319$, I $259 + 154$, D $302 - 187$, T $700 - 228$) va jadval sonlariga mos harflarni o‘qing. Qaysi mamlakat nomi yashirilgan?",
           ["HINDISTON", "HINDSTON", "INDONEZIYA", "HISONDIT"],
           ["S 358, O 142, H 921, N 243, I 413, D 115, T 472.", "921 413 243 115 413 358 472 142 243 — H I N D I S T O N."],
           35, "Bu yerda qaysi mamlakat nomi yashirilgan?", fig=one(35, 2)),
        num("2, 5, 8 raqamlaridan (har bir raqam bir martadan) nechta uch xonali son tuzish mumkin?", "6",
            ["Yuzliklar xonasiga 3 xil raqam, o‘nliklarga qolgan 2 tasi, birliklarga oxirgisi.", "258, 285, 528, 582, 825, 852 — 6 ta."],
            35, "raqamlaridan tuzish mumkin bo‘lgan uch xonali sonlarni ayting."),
        num("Rasmdagi jadvaldan: LXXII − XXXIII ni arab raqamlarida hisoblang.", "39",
            ["LXXII = 50 + 10 + 10 + 2 = 72.", "XXXIII = 30 + 3 = 33.", "$72 - 33 = 39$."], 36, "Sonlarni arab raqamlarida yozing va amallarni bajaring.", fig=one(36, 1)),
        num("5 ta minglik va 304 ta birlikdan iborat sonni raqamlar bilan yozing.", "5304",
            ["Minglar sinfi — 5, birlar sinfi — 304.", "Son: 5 304."], 36, "Sonlarni raqamlar bilan yozing, ularda:"),
        ch("Sayyohlar 9:00 da chiqdi. Yodgorliklarga 5 soat 45 minut, tushlikka 35 minut, bozorga esa yodgorliklardan 2 soat 50 minut kam vaqt ajratdi. Ular soat nechada qaytib keladi?",
           ["18:15", "17:15", "18:45", "15:20"],
           ["Bozor: $5 \\text{ h } 45 \\text{ min} - 2 \\text{ h } 50 \\text{ min} = 2 \\text{ h } 55 \\text{ min}$.", "Jami: $5 \\text{ h } 45 \\text{ min} + 35 \\text{ min} + 2 \\text{ h } 55 \\text{ min} = 9 \\text{ h } 15 \\text{ min}$.", "$9{:}00 + 9 \\text{ h } 15 \\text{ min} = 18{:}15$."],
           36, "ular soat nechada qaytib kelishadi?"),
        num("Eng katta ikki xonali son bilan eng kichik uch xonali sonning yig‘indisidan 3 marta orttirilgan eng katta bir xonali sonni ayiring.", "172",
            ["$99 + 100 = 199$.", "$9 \\cdot 3 = 27$.", "$199 - 27 = 172$."], 36, "Eng katta ikki xonali son bilan eng kichik uch xonali sonning"),
        num("Eng kichik uch xonali son bilan eng kichik natural sonning ayirmasini eng katta ikki xonali songa bo‘ling.", "1",
            ["Eng kichik natural son — 1: $100 - 1 = 99$.", "$99 : 99 = 1$."], 36, "eng katta ikki xonali songa bo‘ling."),
        num("8 dona sopol haykalcha uchun 720 000 so‘m to‘langan. 4 tasi uchun necha so‘m to‘lash kerak?", "360000",
            ["4 ta — 8 tasining yarmi.", "$720\\,000 : 2 = 360\\,000$ so‘m."], 37, "haykalchalarning 4 tasi uchun qancha"),
        ch("Hisoblang: A $60 : 2 - 17$, G $48 : 6 + 8$, I $59 - 6 \\cdot 5$, L $180 : 9 - 6$, M $32 + 7 \\cdot 2$, O $54 : 9 + 18$, R $81 : 9 + 19$, T $64 - 8 \\cdot 3$. Javoblarga mos harflarni o‘sish tartibida qo‘ying. Al-Xorazmiy nomidan kelib chiqqan qaysi so‘z hosil bo‘ladi?",
           ["ALGORITM", "ALGORTIM", "LOGARITM", "ALGIRTOM"],
           ["A 13, L 14, G 16, O 24, R 28, I 29, T 40, M 46.", "O‘sish tartibida: A L G O R I T M."],
           37, "Javoblarga mos harflarni o‘sish tartibida qo‘yib chiqing.", fig=one(37, 1)),
        ch("Rasmdagi doiraviy misollarda har bir misol oldingisining javobidan boshlanadi. A misolining javobidan boshlab harflarni tartib bilan o‘qing. Qaysi so‘z chiqadi?",
           ["ALGEBRA", "ALGEBR", "ARGEBLA", "ABLEGRA"],
           ["A: $367 - 156 = 211$ → L: $211 + 508 = 719$ → G: $719 - 87 = 632$.", "→ E: $632 + 109 = 741$ → B: $741 - 249 = 492$ → R: $492 - 125 = 367$ → yana A.", "A L G E B R A."],
           37, "Doiraviy misollarni yeching.", fig=one(37, 2)),
    ])

# 12-mavzu ------------------------------------------------------------
lesson(
    "Ko‘p xonali sonlarning o‘qilishi va yozilishi",
    figures=B.figs(38, 39, 40),
    cards=[
        card("Sinflar bo‘yicha o‘qish",
             "Sonlarni o‘qishda har bir sinf nomi alohida aytiladi: millionlar, minglar. Oxirgi — birliklar sinfi nomi aytilmaydi.\n\n"
             "Agar xonada 0 turgan bo‘lsa, bu xona o‘qilmaydi: 740 203 058 — «740 million 203 ming 58».",
             38, "Sonlarni o‘qishda har bir sinf nomi alohida aytiladi.", figs=[one(38, 2), one(38, 1)]),
        card("Nollardan iborat sinf",
             "Agar sinfning uchala xonasida ham 0 tursa, bu sinf nomi aytilmaydi: 57 000 261 — «57 million 261».",
             39, "bu sinf nomi aytilmaydi.", figs=[one(39, 1)]),
    ],
    examples=[
        ex("Sonni o‘qish",
           "12 345 678 sonini o‘qing.",
           ["Millionlar sinfi — 12, minglar sinfi — 345, birliklar sinfi — 678."],
           "12 million 345 ming 678", 38, "12 345 678 soni 12 million 345 ming 678 kabi o‘qiladi."),
    ],
    qs=[
        num("Minorai Kalon masjidining hovlisi ikki yuz sakkizta g‘isht ustun bilan o‘ralgan. Bu sonni raqamlar bilan yozing.", "208",
            ["Ikki yuz — 2 yuzlik, o‘nliklar yo‘q — 0, sakkiz — 8.", "208."], 38, "ikki yuz sakkizta g‘isht ustunlar bilan o‘ralgan."),
        num("Rasmdagi jadvalning birinchi qatorida yozilgan sonni raqamlar bilan yozing.", "11103270",
            ["Millionlar: 11, minglar: 103, birliklar: 270.", "11 103 270."], 39, "Jadvalda yozilgan sonlarni o‘qing.", fig=one(39, 2)),
        ch("Rasmdagi jadvalning uchinchi qatoridagi son qanday o‘qiladi?",
           ["70 million 680 ming 85", "7 million 68 ming 85", "70 million 68 ming 85", "70 million 680 ming 850"],
           ["Millionlar: 70, minglar: 680, birliklar: 085.", "085 dagi 0 o‘qilmaydi — 85."], 39, "Jadvalda yozilgan sonlarni o‘qing.", fig=one(39, 2)),
        ch("28 000 036 soni qanday o‘qiladi?",
           ["28 million 36", "28 million 36 ming", "28 ming 36", "2 million 800 ming 36"],
           ["Minglar sinfida 000 — bu sinf nomi aytilmaydi.", "28 million 36."], 39, "Sonlarni jadvalga yozing va ularni o‘qing:"),
        num("Hisoblang: $700 \\cdot (153 + 47)$.", "140000",
            ["$153 + 47 = 200$.", "$700 \\cdot 200 = 140\\,000$."], 39, "Hosil bo‘lgan sonlarni o‘qing."),
        num("Hisoblang: $(5 + 683) \\cdot 10\\,000$.", "6880000",
            ["$5 + 683 = 688$.", "$688 \\cdot 10\\,000 = 6\\,880\\,000$ — 6 million 880 ming."], 39, "Hosil bo‘lgan sonlarni o‘qing."),
        num("8 ta zar to‘n ustida 40 nafar chevar ishlaydi (har bir to‘nga bir xil). 7 ta to‘nni tikish uchun nechta chevar kerak?", "35",
            ["Bitta to‘nga: $40 : 8 = 5$ chevar.", "7 ta to‘nga: $5 \\cdot 7 = 35$."], 40, "7 ta to‘nni tikish uchun nechta chevar kerak bo‘ladi?", fig=one(40, 1)),
        num("Tenglamani yeching: $860 - y = 119 + 237$.", "504",
            ["$119 + 237 = 356$.", "Noma’lum ayriluvchi: $y = 860 - 356 = 504$.", "Tekshirish: $860 - 504 = 356$."], 40, "Tenglamalarni yeching va tekshiring."),
        num("Usta 3 cm² baxmalga 150 ta chok tikadi. 20 cm² naqsh uchun nechta chok kerak?", "1000",
            ["1 cm² ga: $150 : 3 = 50$ chok.", "20 cm² ga: $50 \\cdot 20 = 1000$ chok."], 40, "nechta chok tikilishi kerak?"),
        ch("Hisoblang: G $259 + 317$, I $961 - 408$, U $345 - 117$, D $950 - 398$, L $322 + 167$, A $529 + 219$, Z $225 + 168$, O‘ $540 - 117$, N $300 - 225$. Rasmdagi jadval sonlariga mos harflarni o‘qing. Chevarlar tikadigan naqsh qanday ataladi?",
           ["GULDO‘ZI", "GULDO‘Z", "DULGO‘ZI", "GULZO‘DI"],
           ["G 576, I 553, U 228, D 552, L 489, A 748, Z 393, O‘ 423, N 75.", "576 228 489 552 423 393 553 — G U L D O‘ Z I."],
           40, "naqsh qanday atalishini bilib oling.", fig=one(40, 2)),
    ])

# 13-mavzu ------------------------------------------------------------
lesson(
    "Birliklar, o‘nliklar, yuzliklar va minglar",
    figures=B.figs(41, 43),
    cards=[
        card("Xona birliklari",
             "1 o‘nlik = 10 birlik. 1 yuzlik = 10 o‘nlik = 100 birlik. 1 minglik = 10 yuzlik = 100 o‘nlik = 1 000 birlik. 1 million = 1 000 minglik = 1 000 000 birlik.\n\n"
             "Masalan, 5 ta minglikda $5 \\cdot 100 = 500$ ta o‘nlik bor.",
             41, "Bitta minglikda nechta birlik, o‘nlik, yuzlik bor?", figs=[one(41, 2), one(41, 1)]),
        card("10, 100, 1 000 ga ko‘paytirish",
             "Oxiri nol bilan tugagan sonlarni ko‘paytirishda nollarsiz qismlarni ko‘paytirib, keyin hamma nollarni oxiriga yozamiz:\n\n"
             "$25 \\cdot 3\\,000 = 75\\,000$; $800 \\cdot 7\\,000 = 5\\,600\\,000$.",
             42, "Ko‘paytirishni bajaring.", figs=[one(43, 1)]),
    ],
    examples=[
        ex("Ruda tashish",
           "7 ta yuk mashinasida 28 tonna ruda olib chiqildi. 15 ta mashina bilan qancha ruda tashish mumkin?",
           ["Bitta mashina: $28 : 7 = 4$ t.", "15 ta mashina: $4 \\cdot 15 = 60$ t."],
           "60 t", 42, "15 ta mashina bilan qancha ruda tashish mumkin?"),
    ],
    qs=[
        num("4 ta minglik va 6 ta yuzlikda nechta o‘nlik bor?", "460",
            ["4 minglik 6 yuzlik = 4 600 birlik.", "$4\\,600 : 10 = 460$ o‘nlik."], 41, "4 ta minglik va 6 ta yuzlikda necha o‘nlik bor?", fig=one(41, 2)),
        num("27 minglik necha birlikka teng?", "27000",
            ["1 minglik = 1 000 birlik.", "$27 \\cdot 1\\,000 = 27\\,000$."], 42, "Daftaringizga ko‘chirib yozing va bo‘sh joylarni to‘ldiring."),
        num("Hisoblang: $2\\,800 \\cdot 70$.", "196000",
            ["$28 \\cdot 7 = 196$.", "Uchta nolni yozamiz: $196\\,000$."], 42, "Ko‘paytirishni bajaring."),
        num("Birinchi toifa vagonda chipta 160 000 so‘m. 2 nafar katta va 3 nafar boladan iborat oila necha so‘m to‘laydi?", "800000",
            ["Oilada $2 + 3 = 5$ kishi.", "$160\\,000 \\cdot 5 = 800\\,000$ so‘m."], 42, "har ikki holat bo‘yicha qancha pul to‘lashi kerak?"),
        num("Ekonom-klass chiptasi 98 000 so‘m, birinchi toifa — 160 000 so‘m. Birinchi toifa chiptasi necha so‘m qimmat?", "62000",
            ["$160\\,000 - 98\\,000 = 62\\,000$ so‘m."], 42, "Birinchi toifa vagon narxi ekonom-klass vagoniga qaraganda"),
        num("Muruntov konidan 2 yilda 100 t oltin qazib olindi. Qazib olish 75 yil davom etsa, kondagi oltin zaxirasi necha tonna?", "3750",
            ["Bir yilda: $100 : 2 = 50$ t.", "75 yilda: $50 \\cdot 75 = 3\\,750$ t."], 42, "bu kondagi oltin zaxirasi qancha?"),
        ch("Rasmdagi ifodani amallar tartibida yeching. Har bir amal natijasiga mos harfni amallar bajarilish tartibida yozing. Qoyatosh suratli g‘or qanday ataladi?",
           ["SARMISHSOY", "SHARMISOY", "SARIMSHOY", "SARMISOY"],
           ["$27 \\cdot 3 = 81$ (S), $81 + 319 = 400$ (A), $600 : 20 = 30$ (R), $217 - 30 = 187$ (M), $418 - 187 = 231$ (I).",
            "$67 \\cdot 7 = 469$ (S), $400 : 2 = 200$ (Sh), $200 + 231 = 431$ (O), $431 + 469 = 900$ (Y).", "S A R M I S Sh O Y."],
           43, "bu g‘or qanday atalishini bilib oling.", fig=one(43, 2)),
        ch("4, 6, 7 raqamlaridan (har biri bir marta) uch xonali sonlar tuzildi. Qaysi sonlar ko‘proq chiqdi?",
           ["Juft sonlar: 4 ta juft, 2 ta toq", "Toq sonlar: 4 ta toq, 2 ta juft", "Teng: 3 tadan", "Juft sonlar: 5 ta juft, 1 ta toq"],
           ["Sonlar: 467, 476, 647, 674, 746, 764 — 6 ta.", "Juftlar (oxiri 4 yoki 6): 476, 674, 746, 764 — 4 ta.", "Toqlar (oxiri 7): 467, 647 — 2 ta."],
           43, "Nechta son hosil bo‘ldi?"),
        ch("Visola poyezd boshidan 17-vagonga, Malika oxiridan 9-vagonga chiqdi. Ular qo‘shni vagonlarda ketyapti. Poyezdda nechta vagon bo‘lishi mumkin?",
           ["24 yoki 26", "25", "26", "24 yoki 25"],
           ["Malikaning vagoni 16- yoki 18-vagon (boshidan).", "16-vagon oxiridan 9-chi bo‘lsa: $16 + 8 = 24$ ta vagon.", "18-vagon oxiridan 9-chi bo‘lsa: $18 + 8 = 26$ ta vagon."],
           43, "Poyezdda nechta vagon bo‘lishi mumkin?"),
        num("«Afrosiyob» poyezdida arzon chipta 146 ming so‘m, qimmati undan 136 ming so‘m ortiq. Ikkita qimmat chipta necha ming so‘m turadi?", "564",
            ["Qimmat chipta: $146 + 136 = 282$ ming so‘m.", "Ikkitasi: $282 \\cdot 2 = 564$ ming so‘m."], 43, "Ikkita qimmat chipta uchun qancha to‘lash kerak bo‘ladi?"),
    ])
# 14-mavzu ------------------------------------------------------------
lesson(
    "Ko‘p xonali sonlarni taqqoslash",
    figures=B.figs(44, 45, 46),
    cards=[
        card("Raqamlar soni har xil bo‘lsa",
             "Ikki sonning raqamlari soni turlicha bo‘lsa, raqamlari ko‘p son katta bo‘ladi.\n\n"
             "$28\\,937 < 289\\,370$; $98 < 123$; $9\\,999 < 10\\,000$.",
             45, "Agar sonlarning raqamlar miqdori turlicha", figs=[one(44, 1)]),
        card("Raqamlar soni teng bo‘lsa",
             "Raqamlar soni teng bo‘lsa, sonlarni yuqori xonadan boshlab xonama-xona taqqoslaymiz. Birinchi farq qilgan xonada qaysi sonning raqami katta bo‘lsa, o‘sha son katta.\n\n"
             "$3\\,450 < 3\\,540$ (yuzlar: $4 < 5$); $65\\,100\\,239 < 65\\,100\\,241$ (o‘nlar: $3 < 4$).",
             45, "ularni yuqori xonadan boshlab xonalar bo‘yicha taqqoslaymiz"),
    ],
    examples=[
        ex("Yulduzchali sonlar",
           "Taqqoslang: $9{*}{*}$ va $1{*}{*}{*}{*}$.",
           ["$9{*}{*}$ — uch xonali son, $1{*}{*}{*}{*}$ — besh xonali son.", "Raqamlari ko‘p son katta, demak $9{*}{*} < 1{*}{*}{*}{*}$."],
           "$9{*}{*} < 1{*}{*}{*}{*}$", 45, "Sonlardagi ba‘zi raqamlar yulduzcha bilan almashtirildi"),
    ],
    qs=[
        ch("Diagrammaga qarang. Qaysi hududda eng ko‘p aholi yashaydi?",
           ["Samarqand viloyati", "Farg‘ona viloyati", "Toshkent", "Xorazm viloyati"],
           ["Eng katta sonlar: Samarqand — 4 008 843, Farg‘ona — 3 878 034.", "Ikkalasi ham yetti xonali; millionlar: $4 > 3$.", "Demak, eng ko‘p aholi Samarqand viloyatida."],
           44, "Qayerda eng ko‘p aholi yashaydi?", fig=one(44, 2)),
        ch("Rasmdagi kubiklar bilan ifodalangan sonlarni yozing va taqqoslang. Qaysi to‘plamda kubiklar ko‘p?",
           ["Chapda: $2\\,235 > 1\\,313$", "O‘ngda: $1\\,313 > 2\\,235$", "Ikkalasida teng", "Chapda: $2\\,230 > 1\\,310$"],
           ["Chapda: 2 ta minglik, 2 ta yuzlik, 3 ta o‘nlik, 5 ta birlik — $2\\,235$.", "O‘ngda: 1 ta minglik, 3 ta yuzlik, 1 ta o‘nlik, 3 ta birlik — $1\\,313$.", "Minglar: $2 > 1$, demak chapda ko‘p."],
           44, "Qaysi to‘plamda kubiklar ko‘p?", fig=one(44, 3)),
        ch("Jadvaldagi eng katta son qaysi?",
           ["1 000 000", "999 999", "999 998", "Hammasi teng"],
           ["999 998 va 999 999 — olti xonali, 1 000 000 — yetti xonali.", "Raqamlari ko‘p son katta: 1 000 000 eng katta."],
           45, "Jadvaldagi eng katta son qaysi?", fig=one(45, 1)),
        ch("Qaysi taqqoslash to‘g‘ri?",
           ["$70\\,057 < 70\\,570$", "$2\\,830 < 2\\,083$", "$280 < 267$", "$834\\,921 < 98\\,567$"],
           ["$70\\,057$ va $70\\,570$: o‘n minglar va minglar teng, yuzlar: $0 < 5$ — to‘g‘ri.", "$2\\,830 > 2\\,083$, $280 > 267$, $834\\,921 > 98\\,567$ — qolganlari noto‘g‘ri."],
           45, "834 921 □ 98 567 70 057 70 570"),
        num("1925-yilda Samarqand O‘zbekistonning poytaxti bo‘lgan. 1, 9, 2, 5 raqamlaridan (har biri bir marta) tuzish mumkin bo‘lgan eng katta to‘rt xonali sonni yozing.", "9521",
            ["Eng katta son uchun raqamlarni kamayish tartibida yozamiz: 9, 5, 2, 1 — $9\\,521$.", "(Eng kichigi esa o‘sish tartibida: $1\\,259$.)"],
            45, "raqamlarining o‘rnini almashtirib, eng katta va eng kichik"),
        ch("Ba’zi raqamlar yulduzcha bilan almashtirildi. Qaysi juftlikni aniq taqqoslab bo‘lmaydi?",
           ["$627{*}$ va $6\\,271$", "$283{*}{*}$ va $27{*}{*}{*}$", "$9{*}{*}$ va $1{*}{*}{*}{*}$", "Hammasini aniq taqqoslab bo‘ladi"],
           ["$283{*}{*} > 27{*}{*}{*}$: ikkalasi besh xonali, o‘n minglar teng (2), minglar: $8 > 7$.",
            "$9{*}{*} < 1{*}{*}{*}{*}$: raqamlari kam son kichik.",
            "$627{*}$ — 6270 dan 6279 gacha bo‘lishi mumkin: 6270 < 6271, 6272 > 6271. Aniq aytib bo‘lmaydi."],
           45, "Sonlardagi ba‘zi raqamlar yulduzcha bilan almashtirildi"),
        num("Sayyohlar avtobusi Toshkent – Samarqand – Shahrisabz – Qarshi yo‘lidan yurdi, keyin Qarshidan Samarqand orqali Toshkentga qaytdi. Chizma bo‘yicha avtobus necha kilometr yurgan?", "961",
            ["Toshkent – Samarqand: 310 km; Samarqand – Shahrisabz: 85 km; Shahrisabz – Qarshi: 120 km.",
             "Qaytishda: Qarshi – Samarqand 136 km, Samarqand – Toshkent 310 km.",
             "$310 + 85 + 120 + 136 + 310 = 961$ km."],
            46, "Chizma bo‘yicha avtobus necha", fig=one(46, 1)),
        num("Yahyo 5, 6, 7, 8, 9 raqamlaridan raqamlari takrorlanmaydigan besh xonali sonlarni yozib, ularni o‘sish tartibida joylashtirdi. 79 865 dan keyin qaysi son keladi?", "85679",
            ["79 865 — 7 bilan boshlanadigan sonlarning eng kattasi (qolgan raqamlar kamayish tartibida).",
             "Keyingi son 8 bilan boshlanadigan eng kichik son: qolgan raqamlar 5, 6, 7, 9 o‘sish tartibida.", "Javob: $85\\,679$."],
            46, "Yozuvda 79 865 sonidan keyin qaysi son"),
        num("Sayyoh Toshkentdan Samarqandgacha 312 km, Samarqanddan Buxorogacha esa undan 57 km kam yo‘l bosdi. Sayyoh jami necha km yo‘l bosgan?", "567",
            ["Samarqand – Buxoro: $312 - 57 = 255$ km.", "Jami: $312 + 255 = 567$ km."],
            46, "Sayyoh bosib o‘tgan umumiy masofa qancha?"),
        ch("Sonlarni o‘sish tartibida yozing: 99 998, 315, 3 015, 23 009, 210, 3 150, 100 000.",
           ["210, 315, 3 015, 3 150, 23 009, 99 998, 100 000", "210, 315, 3 150, 3 015, 23 009, 99 998, 100 000",
            "315, 210, 3 015, 3 150, 23 009, 99 998, 100 000", "210, 315, 3 015, 3 150, 99 998, 23 009, 100 000"],
           ["Uch xonalilar: $210 < 315$.", "To‘rt xonalilar: $3\\,015 < 3\\,150$ (yuzlar: $0 < 1$).", "Besh xonalilar: $23\\,009 < 99\\,998$; oxirida olti xonali $100\\,000$."],
           46, "Sonlarni o‘sish tartibida yozing."),
    ])
finish()
