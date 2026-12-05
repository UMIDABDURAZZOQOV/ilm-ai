"""Matematika 1-sinf, 4-qism: kitobdagi 123-128-mavzular (sohalar, teng shakllar, tangram, simmetriya, hajmli shakllar),
qism ichida 12-17-darslar. PDF 27-38."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 4)
one = B.one

start("math-uz-g1-p4", 3, "Shakllar, simmetriya va hajmli shakllar",
      "grade1/g1p4-ch03-shakllar-simmetriya.json", first=12)

# 123-mavzu -------------------------------------------------------------
lesson(
    "Sohalar va chegaralar",
    figures=B.figs(27, 28),
    cards=[
        card("Chegara va soha", "Shaklning **chegarasi** — uning atrofidagi yopiq chiziq.\n\nShaklning **sohasi** — uning ichki qismi.",
             27, "Shaklning chegarasi — bu uning atrofidagi yopiq", figs=[one(27, 1), one(27, 3)]),
        card("Ichida, chegarada, tashqarida", "Nuqta shaklning ichida (sohasida), chegarasida yoki tashqarisida yotishi mumkin.\n\n"
             "Ikki doira ustma-ust tushsa, ularning **umumiy sohasi** paydo bo‘ladi: undagi nuqta ikkala doiraning ichida yotadi.",
             28, "Shaklning chegarasiga", figs=[one(28, 1), one(28, 2), one(28, 3)]),
    ],
    examples=[
        ex("Xatjilddagi shakllar",
           "Xatjildda 35 ta uchburchak, ulardan 22 ta kam kvadrat bor. Xatjildda nechta shakl bor?",
           ["Kvadratlar: $35 - 22 = 13$.", "Hammasi: $35 + 13 = 48$."],
           "48 ta", 27, "Xatjildda 35 ta uchburchak"),
    ],
    qs=[
        num("$23 + 56 - 18 = ?$", "61",
            ["$23 + 56 = 79$.", "$79 - 18 = 61$."], 27, "Amallarni bajaring", fig=one(27, 2)),
        num("$98 - (79 - 57) = ?$", "76",
            ["$79 - 57 = 22$.", "$98 - 22 = 76$."], 27, "Amallarni bajaring", fig=one(27, 2)),
        num("$82 - (30 + 42) = ?$", "10",
            ["$30 + 42 = 72$.", "$82 - 72 = 10$."], 27, "Amallarni bajaring", fig=one(27, 2)),
        ch("Ikki doira ustma-ust tushgan: A faqat chap doirada, B ikkalasining umumiy qismida, M faqat o‘ng doirada. Qaysi nuqta ikkala doiraning ichida?",
           ["B", "A", "M"],
           ["Umumiy sohadagi nuqta ikkala doiraga tegishli — bu B."], 28, "Qaysi nuqta bir vaqtda ikkala doiraning ichida", fig=one(28, 2)),
        ch("Shaklning ichki qismi nima deyiladi?", ["Sohasi", "Chegarasi", "Tashqarisi"],
           ["Ichki qism — soha, atrofidagi yopiq chiziq — chegara."], 27, "Shaklning sohasi — bu uning ichki qismi", fig=one(27, 3)),
        ch("Xaritada davlat chegarasi qanday chiziq?", ["Yopiq chiziq", "Ochiq chiziq", "Nur"],
           ["Chegara shaklni har tomondan o‘rab turadi — u yopiq chiziq."], 28, "Bu davlatimiz xaritasi", fig=one(28, 3)),
    ])

# 124-mavzu -------------------------------------------------------------
lesson(
    "Teng shakllar",
    figures=B.figs(29, 30),
    cards=[
        card("Teng shakllar", "Shakllarni ustma-ust qo‘yganda hamma tomonlari mos kelsa, ular **teng** hisoblanadi.\n\n"
             "Teng shakllarning shakli ham, o‘lchami ham bir xil.",
             30, "Agar shakllarni ustma-ust qo‘yganimizda hamma", figs=[one(30, 1), one(30, 2)]),
        card("Shakllarning xossalari", "Shakllar **shakli**, **o‘lchami**, **rangi** va **miqdori** bilan farq qilishi mumkin.\n\n"
             "Bir xil shakllarni topish uchun ularning shakli va o‘lchamini solishtiramiz.",
             29, "mos keladigan shakllar", figs=[one(29, 1), one(29, 3), one(29, 4)]),
    ],
    examples=[
        ex("Uch shaklning perimetri",
           "A beshburchak: 12, 12, 12, 10, 10. B to‘rtburchak: 20, 10, 20, 10. D uchburchak: 15, 25, 20. Qaysi shakllarning perimetri bir xil?",
           ["A: $12 + 12 + 12 + 10 + 10 = 56$.", "B: $20 + 10 + 20 + 10 = 60$.", "D: $15 + 25 + 20 = 60$."],
           "B va D (60 dan); eng kichigi A (56)", 30, "Qaysi shakllarning perimetrlari bir xil", fig=one(30, 3)),
    ],
    qs=[
        num("$(40 + 4) + 3 = ?$", "47",
            ["$44 + 3 = 47$."], 29, "mos keladigan shakllar", fig=one(29, 2)),
        num("$(60 + 9) + 10 = ?$", "79",
            ["$69 + 10 = 79$."], 29, "mos keladigan shakllar", fig=one(29, 2)),
        num("A beshburchakning tomonlari 12, 12, 12, 10 va 10. Perimetri?", "56",
            ["$36 + 20 = 56$."], 30, "Qaysi shakllarning perimetrlari bir xil", fig=one(30, 3)),
        ch("Bobur bilan Ahmad qizil baliqcha yasamadi. Bobur va Alisher sariq baliqcha yasamadi. Kim **yashil** baliqcha yasadi?",
           ["Bobur", "Ahmad", "Alisher"],
           ["Qizilni Alisher yasagan (Bobur ham, Ahmad ham emas).", "Sariqni Ahmad yasagan.", "Yashil Boburga qoladi."],
           30, "Bobur, Ahmad hamda Alisher rangli", fig=one(30, 4)),
        ch("Shu masalada kim **qizil** baliqcha yasadi?", ["Alisher", "Bobur", "Ahmad"],
           ["Bobur ham, Ahmad ham qizil yasamadi — demak Alisher."], 30, "Bobur, Ahmad hamda Alisher rangli", fig=one(30, 4)),
        ch("Ikki shakl qachon teng bo‘ladi?",
           ["Ustma-ust qo‘yganda hamma tomonlari mos kelsa", "Rangi bir xil bo‘lsa", "Ikkalasi ham to‘rtburchak bo‘lsa"],
           ["Teng shakllarning shakli va o‘lchami bir xil."], 30, "Agar shakllarni ustma-ust qo‘yganimizda hamma", fig=one(30, 2)),
    ])

# 125-mavzu -------------------------------------------------------------
lesson(
    "Alohida qismlardan shakllar tuzish",
    figures=B.figs(31, 32),
    cards=[
        card("Tangram", "**Tangram** — kvadratdan kesilgan 7 ta qism: 5 ta uchburchak va 2 ta to‘rtburchak (kvadrat va parallelogramm).\n\n"
             "Shu qismlardan odam, qush, hayvon va boshqa shakllar yasash mumkin.",
             31, "Tangramda nechta uchburchak bor", figs=[one(31, 2), one(31, 3)]),
        card("Qismlardan butun", "Shakllarni qismlarga bo‘lish va qismlardan yangi shakl yig‘ish mumkin.\n\n"
             "Qismlar soni o‘zgarmaydi: shakl qanday yasalsa ham, tangramda 7 ta qism bor.",
             31, "Tangram qismlaridan shakllar yasashga", figs=[one(31, 1), one(31, 4)]),
    ],
    examples=[
        ex("Ikki to‘plam",
           "Qutida «Tangram»ning 2 ta to‘plami aralashgan. Har to‘plamda 7 ta qism. Qutida hammasi bo‘lib nechta qism bor?",
           ["Ifoda: $7 + 7$.", "$7 + 7 = 14$."], "14 ta", 32, "boshqotirmasining 2 ta to'plami"),
    ],
    qs=[
        num("Tangram to‘plamidan 2 ta uchburchak yo‘qoldi. Nechta qism qoldi?", "5",
            ["$7 - 2 = 5$."], 32, "to'plamidan 2 ta uchburchak yo'qoldi"),
        num("Kitobchada 80 ta shakl bor, Dilnoza 30 tasini yasadi. Yana nechta shakl qoldi?", "50",
            ["$80 - 30 = 50$."], 32, "kitobchada 80 ta shakl tasvirlangan"),
        num("Uchburchak burchaklarida 2, 7 va 1. O‘rtadagi son — ularning yig‘indisi. U nechaga teng?", "10",
            ["$2 + 7 + 1 = 10$."], 31, "uchburchak to‘rtburchak tangram", fig=one(31, 1)),
        num("Shu qoida bo‘yicha: burchaklarda 9, 9 va 1. O‘rtadagi son?", "19",
            ["$9 + 9 + 1 = 19$."], 31, "uchburchak to‘rtburchak tangram", fig=one(31, 1)),
        num("Keyingi sonni yozing: 19, 28, 37, 46, 55, 64, …", "73",
            ["Har safar 9 ga ortadi.", "$64 + 9 = 73$."], 32, "Har bir qatorda keyingi ikki sonni yozing"),
        num("Keyingi sonni yozing: 19, 16, 13, 10, …", "7",
            ["Har safar 3 ga kamayadi.", "$10 - 3 = 7$."], 32, "Har bir qatorda keyingi ikki sonni yozing"),
        num("$45 + 12 - 31 = ?$", "26",
            ["$45 + 12 = 57$.", "$57 - 31 = 26$."], 32, "Masalalarga ifodalar tuzing", fig=one(32, 1)),
    ])

# 126-mavzu -------------------------------------------------------------
lesson(
    "Simmetriya",
    figures=B.figs(33, 34),
    cards=[
        card("Simmetriya o‘qi", "Shaklni ikkita bir xil qismga bo‘lgan chiziq **simmetriya o‘qi** deyiladi.\n\n"
             "Simmetriya — narsaning xossasi: u qismlarning bir xilligini bildiradi.",
             33, "Shaklni ikkita bir xil qismga bo'lgan chiziq", figs=[one(33, 3), one(33, 2)]),
        card("O‘q yo‘nalishlari", "Simmetriya o‘qi **vertikal**, **gorizontal** va **diagonal** bo‘lishi mumkin.\n\n"
             "Ayrim shakllarda bir nechta simmetriya o‘qi bor: masalan, kvadratda 4 ta.",
             34, "Simmetriya o‘qi nafaqat vertikal, balki gorizontal", figs=[one(34, 2), one(33, 4)]),
    ],
    examples=[
        ex("Simmetrik shakllar",
           "Aziza 35 ta simmetrik shakl chizdi. Madina 14 ta kam chizdi. Ular jami nechta shakl chizishdi?",
           ["Madina: $35 - 14 = 21$.", "Jami: $35 + 21 = 56$."],
           "56 ta", 34, "Aziza 35 ta simmetrik shakl chizdi"),
    ],
    qs=[
        num("Piramidada har bir son ostidagi ikki son ayirmasiga teng. Pastki qator: 8, 2, 3, 7. Uning ustida: 6, 1, ?. Noma’lum son?", "4",
            ["$8 - 2 = 6$, $3 - 2 = 1$.", "$7 - 3 = 4$."], 33, "simmetriya o‘qi vertikal o‘q", fig=one(33, 1)),
        num("Shu piramidada 6, 1, 4 qatorining ustida 5 va ?. Noma’lum son?", "3",
            ["$6 - 1 = 5$, $4 - 1 = 3$.", "Eng tepada: $5 - 3 = 2$."], 33, "simmetriya o‘qi vertikal o‘q", fig=one(33, 1)),
        ch("Anvar chizgan narsalar orasida bitta harf bor. U qaysi harf?", ["A", "M", "S"],
           ["Anvarning rasmida simmetrik **A** harfi bor."], 34, "Kim hammadan ko‘p simmetrik", fig=one(34, 1)),
        ch("Qaysi harf vertikal o‘qqa nisbatan simmetrik?", ["A", "F", "R", "S"],
           ["A ni o‘rtasidan tik bo‘lsak, ikki bir xil yarim hosil bo‘ladi."], 34, "Alifbodagi bir nechta simmetrik"),
        ch("Simmetriya o‘qi shaklni qanday qismlarga bo‘ladi?", ["Ikkita bir xil qismga", "Uchta qismga", "Turli o‘lchamli qismlarga"],
           ["O‘q shaklni ikki bir xil yarmiga ajratadi."], 33, "Shaklni ikkita bir xil qismga bo'lgan chiziq", fig=one(33, 3)),
        ch("Doiraning nechta simmetriya o‘qi bor?", ["Juda ko‘p (cheksiz)", "Bitta", "Ikkita"],
           ["Doira markazidan o‘tgan har qanday chiziq uni ikki teng qismga bo‘ladi."], 34, "Simmetriya o‘qi nafaqat vertikal, balki gorizontal", fig=one(34, 2)),
    ])

# 127-mavzu -------------------------------------------------------------
lesson(
    "Simmetriya o‘qlariga ega bo‘lgan yassi shakllar",
    figures=B.figs(35, 36),
    cards=[
        card("Simmetrik shakllar", "Vaza, harf yoki geometrik shakl simmetriya o‘qi bo‘yicha bukilganda ikki yarmi ustma-ust tushsa, u **simmetrik**.\n\n"
             "Yarmi berilgan bo‘lsa, ikkinchi yarmini ko‘zgudagidek chizib, butun shaklni tiklaymiz.",
             35, "Berilgan rasmdan simmetrik vazalarni toping", figs=[one(35, 2), one(36, 1)]),
        card("O‘qlar soni", "Kvadrat — 4 ta o‘q, to‘g‘ri to‘rtburchak — 2 ta, romb — 2 ta, teng yonli trapetsiya — 1 ta, "
             "muntazam oltiburchak — 6 ta, doira — juda ko‘p.",
             36, "Har bir shaklda nechtadan simmetriya o'qlari", figs=[one(36, 2), one(35, 3)]),
    ],
    examples=[
        ex("Yashirin so‘z",
           "Harflar ostida sonlar: A — 31, 56, 92; E — 40; I — 63; K — 71; M — 22, 45; T — 37, 61. Sonlarni o‘sish tartibida qo‘ying.",
           ["22 M, 31 A, 37 T, 40 E, 45 M, 56 A, 61 T, 63 I, 71 K, 92 A."],
           "MATEMATIKA", 35, "Sonlarni o'sish tartibida qo‘ying va", fig=one(35, 4)),
    ],
    qs=[
        ch("Shahrizoda simmetriya o‘qi bittadan ko‘p bo‘lgan shakllarni qirqdi: kvadrat, to‘g‘ri to‘rtburchak, romb, trapetsiya, doira, oltiburchak. Qaysi shaklda xato qildi?",
           ["Trapetsiya", "Romb", "Doira", "Oltiburchak"],
           ["Teng yonli trapetsiyaning faqat bitta simmetriya o‘qi bor."], 35, "Shahrizoda simmetriya o'qlari bittadan ortiq", fig=one(35, 3)),
        num("Piyola = 12. Choynak va 3 ta piyola = 56. Choynak nechaga teng?", "20",
            ["3 ta piyola: $12 + 12 + 12 = 36$.", "$56 - 36 = 20$."], 35, "vertikal o‘qi gorizontal o‘qi", fig=one(35, 1)),
        num("Choynak = 20, piyola = 12. Choynak + piyola = ?", "32",
            ["$20 + 12 = 32$."], 35, "vertikal o‘qi gorizontal o‘qi", fig=one(35, 1)),
        num("Romb = 4, uchburchak = 3, beshburchak = 5. $(\\text{romb} + \\text{uchburchak}) - (\\text{beshburchak} - \\text{romb}) = ?$", "6",
            ["$4 + 3 = 7$.", "$5 - 4 = 1$.", "$7 - 1 = 6$."], 36, "ekanini bilgan holda topshiriqni", fig=one(36, 3)),
        num("Beshburchak + beshburchak + uchburchak + uchburchak = ? (beshburchak = 5, uchburchak = 3)", "16",
            ["$5 + 5 + 3 + 3 = 16$."], 36, "ekanini bilgan holda topshiriqni", fig=one(36, 3)),
        num("Kvadratning nechta simmetriya o‘qi bor?", "4",
            ["2 ta o‘rta chiziq va 2 ta diagonal."], 36, "Har bir shaklda nechtadan simmetriya o'qlari", fig=one(36, 2)),
    ])

# 128-mavzu -------------------------------------------------------------
lesson(
    "Hajmli shakllar",
    figures=B.figs(37, 38),
    cards=[
        card("Hajmli shakllar", "**Shar**, **kub**, **piramida**, **konus**, **silindr**, **kuboid** (to‘g‘ri burchakli parallelepiped) va **prizma** — hajmli shakllar.\n\n"
             "Atrofimizda: koptok — shar, Rubik kubigi — kub, shlyapa — silindr, chamadon — kuboid.",
             37, "Hajmli shakllarga qarang", figs=[one(37, 1), one(37, 3)]),
        card("Yassi va hajmli", "Doira, uchburchak, kvadrat — **yassi** shakllar: ular qog‘ozda yotadi.\n\n"
             "Shar, kub, piramida — **hajmli**: ularni qo‘lga olish mumkin. Konusga yondan qarasak uchburchak, silindrga yondan qarasak to‘rtburchak ko‘ramiz.",
             37, "Shakllarni ikki guruhga bo'ling", figs=[one(37, 2), one(38, 1)]),
    ],
    examples=[
        ex("Piramidalar",
           "O‘quvchilar 28 ta shakl tayyorladi: 14 tasi shar, 3 tasi kub, qolganlari piramida. Nechta piramida?",
           ["$14 + 3 = 17$.", "$28 - 17 = 11$."],
           "11 ta", 38, "hajmli naqsh yasash uchun 28 ta shakl", fig=one(38, 2)),
    ],
    qs=[
        num("Simdan tomoni 3 dm bo‘lgan kvadrat yasaldi. Sim necha detsimetr?", "12",
            ["$3 + 3 + 3 + 3 = 12$."], 38, "Simdan tomoni 3 dm bo'lgan kvadrat yasaldi"),
        num("Shu 12 dm simdan teng tomonli uchburchak yasaldi. Uning har bir tomoni necha detsimetr?", "4",
            ["Uchta teng tomon: $4 + 4 + 4 = 12$."], 38, "Simdan tomoni 3 dm bo'lgan kvadrat yasaldi"),
        num("Kvadrat jadvalda qatorlar yig‘indisi 13, 15, 17; ustunlar 15, 19, 11. Birinchi qatorda 8 va 2 bor. Birinchi katakdagi son?", "3",
            ["$13 - 8 - 2 = 3$."], 37, "shar, kub, piramida", fig=one(37, 1)),
        num("Shu jadvalda birinchi ustun: 3, 2 va ?; yig‘indisi 15. Noma’lum son?", "10",
            ["$15 - 3 - 2 = 10$."], 37, "shar, kub, piramida", fig=one(37, 1)),
        ch("Qaysi narsa shar shakliga o‘xshaydi?", ["Koptok", "Chamadon", "Shlyapa", "Tort bo‘lagi"],
           ["Koptok — shar, chamadon — kuboid, shlyapa — silindr."], 37, "Hajmli shakllarga qarang", fig=one(37, 3)),
        ch("Qaysi shakl hajmli emas?", ["Doira", "Kub", "Piramida", "Shar"],
           ["Doira — yassi shakl, qolganlari hajmli."], 37, "Shakllarni ikki guruhga bo'ling", fig=one(37, 2)),
    ])

finish()
