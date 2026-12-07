"""Matematika 1-sinf, 3-qism: 30-34-mavzular (uzunlik, santimetr, detsimetr). PDF 54-63."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 3)
one = B.one

start("math-uz-g1-p3", 6, "Uzunlik: santimetr va detsimetr",
      "grade1/g1p3-ch06-uzunlik-santimetr-detsimetr.json", first=30)

GT = [">", "<", "="]
LT = ["<", ">", "="]

# 30-mavzu --------------------------------------------------------------
lesson(
    "Uzunlik. Santimetr",
    figures=B.figs(54, 55),
    cards=[
        card("Qadimgi o‘lchovlar", "Qadimda uzunlikni **tirsak**, **duym** (bosh barmoq eni) va **fut** (oyoq kafti) bilan o‘lchaganlar.\n\n"
             "Odamlarning qo‘l-oyog‘i har xil, shuning uchun bu o‘lchovlar aniq emas.",
             54, "Qadim zamonlarda uzunlikni quyidagicha", figs=[one(54, 2)]),
        card("Santimetr", "Chizg‘ichdagi ikki uzun bo‘linma orasidagi masofa — **1 santimetr** (1 cm).\n\n"
             "Daftarda 1 santimetr 2 katakka teng.",
             54, "Ikki uzun bo'linma orasidagi masofa santimetr deyiladi", figs=[one(54, 3), one(54, 4)]),
    ],
    examples=[
        ex("Maktab yo‘li",
           "Darvozadan gulpushtigacha 32 qadam, gulpushtidan maktabgacha 10 qadam ko‘p. Darvozadan maktabgacha jami necha qadam?",
           ["Ikkinchi qism: $32 + 10 = 42$.", "Jami: $32 + 42 = 74$."], "74 qadam", 55,
           "Maktab darvozasidan gulpushtigacha 32 qadam"),
    ],
    qs=[
        num("Bog‘bon 16 yashik shaftoli, undan 4 yashik kam nok terdi. Jami necha yashik?", "28",
            ["Nok: $16 - 4 = 12$.", "Jami: $16 + 12 = 28$."], 55, "Bog'bon bog'dan 16 yashik shaftoli"),
        num("Qalam chizg‘ichning 0 belgisidan 7 belgisigacha yetadi. Qalamning uzunligi necha santimetr?", "7",
            ["Boshi 0 da, uchi 7 da.", "7 cm."], 55, "Ushbu predmetlarning uzunligini toping", fig=one(55, 1)),
        num("$\\square - 10 = 8$", "18", ["$8 + 10 = 18$."], 55, "Bo‘sh katakchalarni to‘ldiring", fig=one(55, 3)),
        num("$17 - \\square = 10$", "7", ["$17 - 10 = 7$."], 55, "Bo‘sh katakchalarni to‘ldiring", fig=one(55, 3)),
        ch("Kodda 2 = O, 5 = V, 3 = Q, 1 = A, 4 = T (25314 = OVQAT, 31514 = QAVAT). 32523 qaysi so‘z?",
           ["QOVOQ", "QAVAT", "OVQAT", "QOVUQ"], ["3 = Q, 2 = O, 5 = V.", "32523 → Q O V O Q."], 54,
           "25314 = OVQAT 31514 = QAVAT", fig=one(54, 1)),
        ch("1 santimetr daftarda nechta katakka teng?", ["2 ta", "1 ta", "10 ta", "4 ta"],
           ["Kitobda: 1 santimetr 2 katakni tashkil etadi."], 54, "1 santimetr 2 katakni tashkil etadi", fig=one(54, 4)),
    ])

# 31-mavzu --------------------------------------------------------------
lesson(
    "Kesmalarni o‘lchash",
    figures=B.figs(56, 57),
    cards=[
        card("Kesma", "Arqondan kesib olingan bo‘lak — **kesma**. Kesmaning boshi va oxiri bor, ular **nuqtalar** bilan belgilanadi: A, B, C, D, …\n\n"
             "Butun arqon undan kesilgan bo‘lakdan uzun.",
             56, "Kesmaning boshi va oxiri nuqtalar bilan belgilanadi", figs=[one(56, 2), one(56, 3)]),
        card("Kesmaning uzunligi", "A va B nuqtalar orasida necha santimetr borligini ko‘rsatuvchi son — **AB kesmaning uzunligi**.\n\n"
             "Rasmda AB = 12 cm.",
             56, "kesmaning uzunligi hisoblanadi", figs=[one(56, 4)]),
    ],
    examples=[
        ex("Qalamlar",
           "Qizil qalam 15 cm, ko‘k qalam 12 cm. Qizil qalam necha santimetr uzun?",
           ["Kattasidan kichigini ayiramiz.", "$15 - 12 = 3$."], "3 cm", 57, "Qizil qalamning uzunligi 15 cm"),
    ],
    qs=[
        num("$13\\text{ cm} + 85\\text{ cm} = ?$ (cm)", "98", ["$13 + 85 = 98$."], 57,
            "Kesmalarning uzunligini o'lchang va qiymatlarini taqqoslang", fig=one(57, 2)),
        num("$40\\text{ cm} - 20\\text{ cm} = ?$ (cm)", "20", ["$40 - 20 = 20$."], 57,
            "Kesmalarning uzunligini o'lchang va qiymatlarini taqqoslang", fig=one(57, 2)),
        num("Chizg‘ichda A nuqta 0 da, B nuqta 12 da. AB necha santimetr?", "12",
            ["$12 - 0 = 12$."], 56, "kesmaning uzunligi hisoblanadi", fig=one(56, 4)),
        ch("$14 + 3 \\;?\\; 15 + 5$", LT, ["$17 < 20$."], 57, "Ifodalarni taqqoslang", fig=one(57, 4)),
        ch("$6 + 8 \\;?\\; 5 + 7$", GT, ["$14 > 12$."], 57, "Ifodalarni taqqoslang", fig=one(57, 4)),
        ch("Qaysi biri uzun: butun arqonmi yoki undan kesib olingan bo‘lakmi?", ["Butun arqon", "Kesilgan bo‘lak", "Teng"],
           ["Bo‘lak arqonning bir qismi, qism butundan kichik."], 56, "Arqonning o'rtasidan bir bo‘lak kesib", fig=one(56, 2)),
        ch("A dan B gacha yo‘lda eng kichik natijaga ega bo‘lish uchun nima qilinadi?",
           ["Har bir yo‘ldagi sonlar bilan amallarni bajarib, natijalarni taqqoslaymiz", "Eng qisqa yo‘lni tanlaymiz", "Eng tez mashinani tanlaymiz"],
           ["Har bir yo‘l bo‘yicha 12 dan boshlab amallar bajariladi.", "Eng kichik natijali yo‘l tanlanadi."], 57,
           "qaysi avtomobilni tanlash kerak", fig=one(57, 3)),
    ])

# 32-mavzu --------------------------------------------------------------
lesson(
    "Santimetr. Detsimetr",
    figures=B.figs(58, 59),
    cards=[
        card("Detsimetr", "Kattaroq predmetlar **detsimetr** (dm)larda o‘lchanadi.\n\n**1 dm = 10 cm**.",
             58, "1 detsimetr 10 santimetrdan iborat", figs=[one(58, 1), one(58, 2)]),
        card("Kesmalar yig‘indisi", "C nuqta AB kesmani ikkiga bo‘lsa: AC + CB = AB.\n\nAB − AC = CB, AB − CB = AC.",
             59, "kesmalar uzunligini chizg‘ich bilan o'lchang", figs=[one(59, 2)]),
    ],
    examples=[
        ex("Mato",
           "Tikuvchi 79 m matodan 14 m qirqib oldi. To‘pda necha metr mato qoldi?",
           ["Butun — 79, qism — 14.", "$79 - 14 = 65$."], "65 m", 59, "Tikuvchi uzunligi 79 m bo'lgan mato"),
    ],
    qs=[
        num("Qizil choynak 20 cm, ko‘k choynak 17 cm. Qizil necha santimetr baland?", "3",
            ["$20 - 17 = 3$."], 59, "balandligi ko‘k choynakning", fig=one(59, 3)),
        num("$91\\text{ dm} - 21\\text{ dm} = ?$ (dm)", "70", ["$91 - 21 = 70$."], 59, "7. Hisoblang."),
        num("$67\\text{ cm} - 34\\text{ cm} = ?$ (cm)", "33", ["$67 - 34 = 33$."], 59, "7. Hisoblang."),
        num("1 dm necha santimetr?", "10", ["1 dm = 10 cm."], 58, "1 detsimetr 10 santimetrdan iborat"),
        ch("72 sonini xona qo‘shiluvchilari yig‘indisi bilan yozing.", ["$70 + 2$", "$7 + 2$", "$60 + 12$", "$72 + 0$"],
           ["7 o‘nlik va 2 birlik."], 59, "kesmalar uzunligini chizg‘ich bilan o'lchang", fig=one(59, 1)),
        ch("8 cm li tasma bilan 16 cm ni o‘lchash mumkinmi?", ["Ha, tasmani 2 marta qo‘yib", "Yo‘q", "Faqat chizg‘ich bilan"],
           ["$8 + 8 = 16$."], 59, "Uzunligi 8cm bo‘lgan tasma yordamida"),
        ch("Stolning uzunligini qaysi birlikda o‘lchash qulayroq?", ["Detsimetrda", "Santimetrda", "Ikkalasi ham bir xil"],
           ["Katta predmetlar detsimetrlarda o‘lchanadi."], 58, "Qanday predmetlarni detsimetrlarda", fig=one(58, 2)),
    ])

# 33-mavzu --------------------------------------------------------------
lesson(
    "Detsimetr bilan santimetr orasidagi bog‘lanish",
    figures=B.figs(60, 61),
    cards=[
        card("O‘nlik va detsimetr", "Ikki xonali son: 48 = 4 o‘nl. 8 birl.\n\nXuddi shunday: 48 cm = 4 dm 8 cm, chunki 1 dm = 10 cm.",
             60, "Namuna bo'yicha yozing", figs=[one(60, 1), one(60, 2)]),
        card("Birliklarni almashtirish", "4 dm = 40 cm, 70 cm = 7 dm.\n\n1 dm 3 cm = 13 cm, 16 cm = 1 dm 6 cm.",
             60, "Uzunliklarni berilgan o'lchov birliklarida ifodalang", figs=[one(60, 3), one(60, 4)]),
    ],
    examples=[
        ex("Bloknot",
           "Bloknotning bo‘yi 2 dm 4 cm, eni bo‘yidan 1 dm qisqa. Enini santimetrlarda toping.",
           ["Bo‘yi: 2 dm 4 cm = 24 cm.", "1 dm = 10 cm.", "Eni: $24 - 10 = 14$ cm."], "14 cm", 60, "Bloknotning bo‘yi 2dm 4cm"),
    ],
    qs=[
        num("Katta kishining yuragi minutiga 70 marta, bolaniki 80 marta uradi. Bolaniki nechtaga tezroq?", "10",
            ["$80 - 70 = 10$."], 61, "katta kishining yuragi 70 marta"),
        num("3 dm 6 cm necha santimetr?", "36", ["3 dm = 30 cm.", "$30 + 6 = 36$."], 61, "Santimetrlarda ifodalang"),
        num("1 yoshda o‘g‘il bolaning o‘rtacha bo‘yi 76 cm, qiz bolaniki 74 cm. O‘g‘il bola necha santimetr baland?", "2",
            ["$76 - 74 = 2$."], 61, "Jadval bo'yicha savollarga javob bering", fig=one(61, 1)),
        num("60 cm necha detsimetr?", "6", ["10 cm = 1 dm.", "60 cm = 6 dm."], 60, "Bo'sh katakchalarni to'ldiring."),
        ch("2 yoshli o‘g‘il bolaning o‘rtacha bo‘yi 87 cm. Bu necha dm necha cm?", ["8 dm 7 cm", "87 dm", "7 dm 8 cm", "8 dm 70 cm"],
           ["87 = 8 o‘nlik 7 birlik.", "8 dm 7 cm."], 61, "Jadval bo'yicha savollarga javob bering", fig=one(61, 1)),
        ch("O‘g‘il va qiz bolaning bo‘yi qaysi yoshda teng?", ["6 oyligida (66 cm)", "Tug‘ilganda", "1 yoshda", "3 yoshda"],
           ["Jadvalda 6 oyda ikkalasi ham 66 cm."], 61, "o‘g‘il bola bilan qiz bolaning bo'yi necha oyligida", fig=one(61, 1)),
    ])

# 34-mavzu --------------------------------------------------------------
lesson(
    "Masalalar yechish: uzunlik",
    figures=B.figs(62, 63),
    cards=[
        card("O‘lchab taqqoslaymiz", "Shakllar tomonlari va mixlarning uzunligini chizg‘ich bilan o‘lchab, natijalarni taqqoslaymiz: qaysi biri uzun va qancha uzun.",
             62, "Ushbu burama mixlarning uzunligini", figs=[one(62, 2), one(62, 3)]),
        card("Birliklar va o‘nliklar", "3 o‘nl. 4 birl. = 34 birl. — xuddi 3 dm 4 cm = 34 cm kabi.",
             63, "Bo‘sh katakchalarni to'ldiring. Nimani bilib oldingiz", figs=[one(63, 1)]),
    ],
    examples=[
        ex("Bo‘yoqchilar",
           "Maktabning 49 ta xonasini bo‘yash kerak. 1-kuni 15 ta, 2-kuni 14 ta xona bo‘yaldi. Yana nechta qoldi?",
           ["Bo‘yaldi: $15 + 14 = 29$.", "Qoldi: $49 - 29 = 20$."], "20 ta", 63,
           "Bo'yoqchilar maktabning 49 ta xonasini", fig=one(63, 2)),
    ],
    qs=[
        num("Birinchi kesma 4 cm, ikkinchisi undan 7 cm uzun. Ikkinchi kesma necha santimetr?", "11",
            ["$4 + 7 = 11$."], 63, "Birinchi kesmaning uzunligi 4 cm"),
        num("$3 + 39 + 7 = ?$", "49", ["$3 + 7 = 10$.", "$39 + 10 = 49$."], 63, "Qulay usul bilan hisoblang", fig=one(63, 4)),
        num("$5 + (17 + 5) = ?$", "27", ["$5 + 5 = 10$.", "$10 + 17 = 27$."], 63, "Qulay usul bilan hisoblang", fig=one(63, 4)),
        num("6 dm 2 cm necha santimetr?", "62", ["$60 + 2 = 62$."], 63, "Bo‘sh katakchalarni to'ldiring. Nimani bilib oldingiz", fig=one(63, 1)),
        ch("Jadval: 40 U, 30 R, 90 I, 70 CH, 20 U, 10 Q, 60 V. Yaxlit sonlarni o‘sish tartibida yozsak qaysi so‘z chiqadi?",
           ["QURUVCHI", "BO‘YOQCHI", "UQUVCHI", "CHIVRUQ"],
           ["10 Q, 20 U, 30 R, 40 U, 60 V, 70 CH, 90 I."], 62, "Oldin barcha yaxlit sonlarni", fig=one(62, 4)),
        ch("Yaxlit bo‘lmagan sonlar: 71 B, 73 O‘, 75 Y, 77 O, 79 Q, 81 CH, 83 I. Qaysi so‘z? Ikkala so‘zni nima birlashtiradi?",
           ["BO‘YOQCHI — ikkalasi ham kasb", "BO‘YOQCHI — ikkalasi ham rang", "QURUVCHI — ikkalasi ham hayvon"],
           ["71, 73, 75, 77, 79, 81, 83 → BO‘YOQCHI.", "Quruvchi va bo‘yoqchi — kasblar."], 62,
           "Oldin barcha yaxlit sonlarni", fig=one(62, 4)),
    ])

finish()
