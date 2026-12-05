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
finish()
