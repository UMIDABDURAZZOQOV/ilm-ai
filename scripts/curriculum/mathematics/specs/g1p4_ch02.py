"""Matematika 1-sinf, 4-qism: kitobdagi 116-122-mavzular (ko'pburchak, perimetr, burchak), qism ichida 5-11-darslar. PDF 13-26."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 4)
one = B.one

start("math-uz-g1-p4", 2, "Ko‘pburchaklar, perimetr va burchak",
      "grade1/g1p4-ch02-kopburchak-perimetr-burchak.json", first=5)

GT = [">", "<", "="]
LT = ["<", ">", "="]
EQ = ["=", "<", ">"]

# 116-mavzu -------------------------------------------------------------
lesson(
    "Ko‘pburchak",
    figures=B.figs(13, 14),
    cards=[
        card("Ochiq va yopiq siniq chiziq", "Siniq chiziqning boshi va oxiri tutashmasa — **ochiq**, tutashsa — **yopiq** siniq chiziq.\n\n"
             "Yopiq siniq chiziq bilan chegaralangan shakl — **ko‘pburchak**.",
             13, "Yopiq siniq chiziqlarni havorang", figs=[one(13, 1), one(13, 3)]),
        card("Ko‘pburchakning nomi", "Ko‘pburchakning nomi uchlari soniga bog‘liq:\n\n3 ta uchi — **uchburchak**, 4 ta uchi — **to‘rtburchak**, "
             "5 ta uchi — **beshburchak**.\n\nKo‘pburchakda uchlar soni tomonlar soniga teng.",
             14, "Ko‘pburchakning nomi uchlarining", figs=[one(14, 1), one(14, 2)]),
    ],
    examples=[
        ex("Ikki bo‘g‘in",
           "Siniq chiziqda ikkita bo‘g‘in bor. Birinchi bo‘g‘in 45 cm, ikkinchisi 12 cm kaltaroq. Butun siniq chiziqning uzunligi qancha?",
           ["Ikkinchi bo‘g‘in: $45 - 12 = 33$ cm.", "Uzunlik: $45 + 33 = 78$ cm."],
           "78 cm", 13, "Siniq chiziqda ikkita bo‘g‘in mavjud"),
    ],
    qs=[
        num("Uchta pushti silindr birga 30 ga teng. Bitta silindr nechaga teng?", "10",
            ["$10 + 10 + 10 = 30$."], 13, "Hayvonlarga ikkita bir xil qo‘ra qurilgan edi", fig=one(13, 1)),
        num("Silindr 10 ga teng. Silindr + kub + silindr = 22. Kub nechaga teng?", "2",
            ["$10 + 10 = 20$.", "$22 - 20 = 2$."], 13, "Hayvonlarga ikkita bir xil qo‘ra qurilgan edi", fig=one(13, 1)),
        num("Silindr = 10, kub = 2. Silindr + kub + kub = ?", "14",
            ["$10 + 2 + 2 = 14$."], 13, "Hayvonlarga ikkita bir xil qo‘ra qurilgan edi", fig=one(13, 1)),
        num("Oltiburchakning nechta uchi bor?", "6",
            ["Olti — 6 ta uch va 6 ta tomon."], 14, "Hisoblang va yozing", fig=one(14, 2)),
        num("Oltiburchak bo‘ylab: $8 + 3 = 11$, keyin $\\square - 4$. Natija nechaga teng?", "7",
            ["$11 - 4 = 7$."], 14, "Ko‘pburchak tomonlari bo‘ylab harakatlanib", fig=one(14, 3)),
        num("Yulduz bo‘ylab: $43 + 16 = 59$, keyin $\\square - 21$. Natija nechaga teng?", "38",
            ["$59 - 21 = 38$."], 14, "Ko‘pburchak tomonlari bo‘ylab harakatlanib", fig=one(14, 3)),
        ch("Uchburchakning nechta tomoni bor?", ["3", "4", "5"],
           ["Uchburchakning 3 ta uchi va 3 ta tomoni bor."], 14, "Ko‘pburchakning nomi uchlarining", fig=one(14, 2)),
    ])

# 117-mavzu -------------------------------------------------------------
lesson(
    "Ko‘pburchakning perimetri",
    figures=B.figs(15, 16),
    cards=[
        card("Muntazam ko‘pburchak", "**Muntazam** ko‘pburchakning hamma tomonlari teng.\n\nKvadrat — muntazam to‘rtburchak, teng tomonli uchburchak — muntazam uchburchak.",
             15, "Muntazam ko‘pburchaklarning hamma", figs=[one(15, 1), one(15, 3)]),
        card("Perimetr", "Ko‘pburchakning barcha tomonlari uzunliklari yig‘indisi **perimetr** deyiladi.\n\n"
             "Masalan, tomonlari 10 dm, 10 dm va 11 dm bo‘lgan uchburchakning perimetri: $10 + 10 + 11 = 31$ dm.",
             16, "yig‘indisi perimetr deyiladi", figs=[one(16, 1), one(16, 3)]),
    ],
    examples=[
        ex("Qo‘g‘irchoq uyi",
           "Qo‘g‘irchoq uyining tomonlari 10 dm, 10 dm va 11 dm. Uning perimetrini toping.",
           ["Hamma tomonlarni qo‘shamiz.", "$10 + 10 = 20$, $20 + 11 = 31$."],
           "31 dm", 16, "Qo'g'irchoq uyining", fig=one(16, 3)),
    ],
    qs=[
        ch("Qaysi shakl ortiqcha: trapetsiya, romb, beshburchak, uchburchak, kvadrat, doira?", ["Doira", "Kvadrat", "Romb", "Uchburchak"],
           ["Qolganlari ko‘pburchak, doira esa ko‘pburchak emas — uning uchlari yo‘q."], 15, "Shakllarni ayting. Ortiqcha shaklni toping", fig=one(15, 2)),
        num("$30\\text{ cm} = \\square\\text{ dm}$", "3",
            ["$10\\text{ cm} = 1\\text{ dm}$, demak $30\\text{ cm} = 3\\text{ dm}$."], 15, "Detsimetrlarda ifodalang", fig=one(15, 4)),
        num("$90\\text{ cm} = \\square\\text{ dm}$", "9",
            ["9 ta o‘n santimetr — 9 dm."], 15, "Detsimetrlarda ifodalang", fig=one(15, 4)),
        num("$79 - \\square = 31$", "48",
            ["$79 - 31 = 48$."], 16, "Javoblarni o'sish tartibida qo'ying", fig=one(16, 2)),
        num("$22 + \\square = 67$", "45",
            ["$67 - 22 = 45$."], 16, "Javoblarni o'sish tartibida qo'ying", fig=one(16, 2)),
        ch("Qutiga 8 ta qo‘g‘irchoq 2 qator, har qatorda 4 tadan joylashadi. Har biri tomoni 20 cm li kvadratni egallasa, quti o‘lchamlari qanday?",
           ["80 cm va 40 cm", "40 cm va 40 cm", "160 cm va 20 cm"],
           ["Uzunligi: 4 ta kvadrat — $20 + 20 + 20 + 20 = 80$ cm.", "Eni: 2 ta kvadrat — $20 + 20 = 40$ cm."],
           16, "Qo'g'irchoq qutining", fig=one(16, 4)),
    ])

# 118-mavzu -------------------------------------------------------------
lesson(
    "Ko‘pburchakning perimetri: masalalar",
    figures=B.figs(17, 18),
    cards=[
        card("P harfi", "Perimetr **P** harfi bilan belgilanadi.\n\nMuntazam ko‘pburchakda bir tomonni tomonlar soniga qadar qayta-qayta qo‘shamiz: "
             "tomoni 2 cm li oltiburchakda $P = 2 + 2 + 2 + 2 + 2 + 2 = 12$ cm.",
             17, "Perimetr P harfi bilan belgilanadi", figs=[one(17, 1), one(17, 2)]),
        card("Noma’lum tomon", "Perimetr va boshqa tomonlar ma’lum bo‘lsa, noma’lum tomonni ayirish bilan topamiz.\n\n"
             "$P = 12$ cm, tomonlar 5 cm va 3 cm: uchinchi tomon $12 - 5 - 3 = 4$ cm.",
             17, "Uchburchakning", figs=[one(17, 4)]),
    ],
    examples=[
        ex("Stol chetiga tasma",
           "Stolning chetlari: 14 dm, 2 dm, 1 dm, 2 dm, 12 dm, 2 dm, 1 dm, 2 dm. Tasma qanday uzunlikda bo‘lishi kerak?",
           ["Uzun tomonlar: $14 + 12 = 26$.", "Kichik bo‘laklar: $2 + 1 + 2 + 2 + 1 + 2 = 10$.", "$26 + 10 = 36$."],
           "36 dm", 18, "Qo‘g‘irchoqlar ko'rgazmasi uchun mo'ljallangan stol", fig=one(18, 2)),
    ],
    qs=[
        num("Muntazam beshburchakning tomoni 5 cm. Perimetri necha santimetr?", "25",
            ["$5 + 5 + 5 + 5 + 5 = 25$."], 17, "ko'pburchaklarning perimetrlarini toping", fig=one(17, 2)),
        num("Tomoni 3 cm li teng tomonli uchburchakning perimetri?", "9",
            ["$3 + 3 + 3 = 9$."], 17, "ko'pburchaklarning perimetrlarini toping", fig=one(17, 2)),
        num("Yulduzning 10 ta tomoni bor, har biri 3 cm. Yulduzning perimetri?", "30",
            ["10 marta 3 ni qo‘shamiz: 3, 6, 9, …, 30."], 17, "Yulduzning perimetrini", fig=one(17, 3)),
        num("Uchburchakda $P = 12$ cm, ikki tomoni 5 cm va 3 cm. Uchinchi tomon?", "4",
            ["$5 + 3 = 8$.", "$12 - 8 = 4$."], 17, "Uchburchakning", fig=one(17, 4)),
        num("$22 + (34 + 33) = ?$", "89",
            ["$34 + 33 = 67$.", "$22 + 67 = 89$."], 18, "Misollarni yeching va javoblarini kamayish tartibida", fig=one(18, 1)),
        ch("Javoblarni kamayish tartibida qo‘ying: P 89, A 72, P 70, Y 65, E 55, «–» 54, M 52, A 41, SH 38, E 34. Qanday so‘z chiqdi?",
           ["PAPYE-MASHE", "PAPYE-SHEMA", "MASHE-PAPYE"],
           ["89 P, 72 A, 70 P, 65 Y, 55 E, 54 –, 52 M, 41 A, 38 SH, 34 E."], 18, "Misollarni yeching va javoblarini kamayish tartibida", fig=one(18, 1)),
    ])

# 119-mavzu -------------------------------------------------------------
lesson(
    "To‘g‘ri to‘rtburchak va kvadrat",
    figures=B.figs(19, 20),
    cards=[
        card("Tomonlari", "**Kvadrat**ning barcha tomonlari teng.\n\n**To‘g‘ri to‘rtburchak**ning qarama-qarshi tomonlari teng.",
             19, "qarama-qarshi tomonlari teng", figs=[one(19, 1)]),
        card("Perimetrni hisoblash", "Kvadrat: bir tomonni 4 marta qo‘shamiz. Tomoni 12 dm: $12 + 12 + 12 + 12 = 48$ dm.\n\n"
             "To‘g‘ri to‘rtburchak: ikki uzun va ikki qisqa tomon. 20 dm va 4 dm: $20 + 4 + 20 + 4 = 48$ dm.",
             19, "Jadvaldagi bo‘shliqlarni toldiring", figs=[one(19, 3)]),
    ],
    examples=[
        ex("Ikki gilam",
           "To‘g‘ri to‘rtburchak gilamning tomonlari 22 dm va 12 dm. Kvadrat gilamning tomoni uning kichik tomoniga teng. Ikkala gilamning perimetri qancha?",
           ["To‘g‘ri to‘rtburchak: $22 + 12 + 22 + 12 = 68$ dm.", "Kvadrat tomoni 12 dm: $12 + 12 + 12 + 12 = 48$ dm."],
           "68 dm va 48 dm", 19, "Gilamlar perimetrini toping", fig=one(19, 2)),
    ],
    qs=[
        num("Kvadratning tomoni 5 dm. Perimetri?", "20",
            ["$5 + 5 + 5 + 5 = 20$."], 19, "Jadvaldagi bo‘shliqlarni toldiring", fig=one(19, 3)),
        num("To‘g‘ri to‘rtburchakning tomonlari 8 dm va 2 dm. Perimetri?", "20",
            ["$8 + 2 + 8 + 2 = 20$."], 19, "Jadvaldagi bo‘shliqlarni toldiring", fig=one(19, 3)),
        num("To‘g‘ri to‘rtburchak gilam: 22 dm va 12 dm. Perimetri?", "68",
            ["$22 + 12 = 34$.", "$34 + 34 = 68$."], 19, "Gilamlar perimetrini toping", fig=one(19, 2)),
        ch("Teng tomonli uchburchak (3, 3, 3 cm), kvadrat (3 cm) va uchburchak (3, 3, 1 cm). Qaysi shakl ortiqcha?",
           ["3, 3 va 1 cm li uchburchak", "Kvadrat", "Teng tomonli uchburchak"],
           ["Qolgan ikkitasining hamma tomonlari 3 cm.", "3, 3, 1 cm li uchburchakning tomonlari teng emas."],
           20, "Qaysi shakl ortiqcha? Tanlovingizni tushuntiring", fig=one(20, 2)),
        num("Ortiqcha uchburchakning tomonlari 3 cm, 3 cm va 1 cm. Perimetri?", "7",
            ["$3 + 3 + 1 = 7$."], 20, "Ortiqcha shaklning perimetrini toping", fig=one(20, 2)),
        num("Uchburchak $P = 6$ cm, kvadrat $P = 8$ cm, beshburchak $P = 10$ cm (har tomoni 2 cm). Keyingi shakl — oltiburchak. Uning perimetri?", "12",
            ["Har safar bitta tomon (2 cm) qo‘shiladi.", "$10 + 2 = 12$."], 20, "keyingi shakl qanday bo'lishi kerak", fig=one(20, 3)),
    ])

# 120-mavzu -------------------------------------------------------------
lesson(
    "To‘g‘ri to‘rtburchak va kvadrat: masalalar",
    figures=B.figs(21, 22),
    cards=[
        card("Hayotdagi to‘rtburchaklar", "Bozor maydoni, gilam, xalta, quticha — to‘g‘ri to‘rtburchak yoki kvadrat shaklida bo‘lishi mumkin.\n\n"
             "Perimetr — shaklning chegarasi bo‘ylab yurgandagi butun yo‘l.",
             21, "Xaritada bozor maydoni", figs=[one(21, 1), one(21, 2)]),
        card("Sig‘adimi?", "Kvadrat quticha to‘g‘ri to‘rtburchak xaltaga sig‘ishi uchun uning tomoni xaltaning **kichik** tomonidan katta bo‘lmasligi kerak.\n\n"
             "Quticha 18 cm, xalta 20 cm va 30 cm: $18 < 20$ — sig‘adi.",
             22, "Quticha xaltaga sig‘adimi", figs=[one(22, 1)]),
    ],
    examples=[
        ex("Sovg‘alar",
           "Sayyohlar bozordan 6 ta, 8 ta, 4 ta va 9 ta sovg‘a sotib olishdi. Hammasi bo‘lib nechta sovg‘a?",
           ["$6 + 8 = 14$.", "$14 + 4 = 18$.", "$18 + 9 = 27$."],
           "27 ta", 21, "Sayyohlar Samarqand shahrining bozorini", fig=one(21, 3)),
    ],
    qs=[
        num("To‘g‘ri to‘rtburchakning tomonlari 7 cm va 3 cm. Perimetri?", "20",
            ["$7 + 3 + 7 + 3 = 20$."], 21, "kvadratning tomonlari to‘g‘ri to'rtburchakning", fig=one(21, 4)),
        num("Qonuniyat: 1, 2, 4, 7, … (har safar 1, 2, 3 ga ortadi). Keyingi son?", "11",
            ["Endi 4 ga ortadi: $7 + 4 = 11$."], 21, "kvadratning tomonlari to‘g‘ri to'rtburchakning", fig=one(21, 1)),
        ch("Xalta 20 cm va 30 cm, kvadrat quticha tomoni 18 cm. Quticha xaltaga sig‘adimi?",
           ["Ha, sig‘adi", "Yo‘q, sig‘maydi", "Faqat yotqizilsa sig‘adi"],
           ["$18 < 20$ va $18 < 30$."], 22, "Quticha xaltaga sig‘adimi", fig=one(22, 1)),
        ch("Taqqoslang: $5\\text{ dm }2\\text{ cm} \\;\\square\\; 53\\text{ cm}$", LT,
           ["$5\\text{ dm }2\\text{ cm} = 52$ cm.", "$52 < 53$."], 22, "Imkoni boricha taqqoslang", fig=one(22, 2)),
        ch("Taqqoslang: $3\\text{ dm} \\;\\square\\; 30\\text{ cm}$", EQ,
           ["$3\\text{ dm} = 30\\text{ cm}$."], 22, "Imkoni boricha taqqoslang", fig=one(22, 2)),
        num("To‘rtburchak uchlarida: 11 dan yuqoriga $+44$, so‘ng chapdan o‘ngga qarab yuqori o‘ng uchdan $+23$ bilan 55 ga kelinadi. Yuqori o‘ng uchdagi son?", "32",
            ["$11 + 44 = 55$.", "$\\square + 23 = 55$, demak $55 - 23 = 32$."],
            22, "Tushirib qoldirilgan amallarni strelkalar ustiga yozing", fig=one(22, 3)),
        num("Uchburchak: 30 dan $+60$ va $+20$. Yuqori uchdagi son?", "90",
            ["$30 + 60 = 90$."], 22, "Tushirib qoldirilgan amallarni strelkalar ustiga yozing", fig=one(22, 3)),
    ])

# 121-mavzu -------------------------------------------------------------
lesson(
    "Burchak",
    figures=B.figs(23, 24),
    cards=[
        card("Nur", "To‘g‘ri chiziqning boshi bor, oxiri yo‘q qismi **nur** deyiladi.\n\nTo‘g‘ri chiziqdagi A nuqta uni ikki nurga ajratadi.",
             23, "To‘g‘ri chiziqning boshi bor, oxiri yo‘q", figs=[one(23, 3), one(23, 4)]),
        card("Burchak turlari", "Bir nuqtadan chiquvchi ikki nurdan hosil bo‘lgan shakl **burchak** deyiladi.\n\n"
             "Burchaklar: **to‘g‘ri**, **o‘tkir** (to‘g‘ridan kichik) va **o‘tmas** (to‘g‘ridan katta). Ularni uchburchakli chizg‘ich bilan aniqlaymiz.",
             24, "Bir nuqtadan chiquvchi ikki nurdan hosil", figs=[one(23, 1), one(24, 1), one(24, 2)]),
    ],
    examples=[
        ex("Ko‘zachalar ortidagi so‘z",
           "Ko‘zachalar: $98 - (43 + 34)$, $(99 - 78) + 5$, $(69 - 51) - 10$, $29 - 13 - 0$, $97 - 56 + 2$, $(87 + 12) - 60$. "
           "Jadval: 8 R, 16 CH, 21 B, 23 V, 26 U, 39 K, 43 A, 45 N, 46 P. Qanday so‘z hosil bo‘ladi?",
           ["21 — B, 26 — U, 8 — R, 16 — CH, 43 — A, 39 — K."],
           "BURCHAK", 23, "Ko'zachalar ortida yashiringan sonlarni toping", fig=one(23, 2)),
    ],
    qs=[
        num("$98 - (43 + 34) = ?$", "21",
            ["$43 + 34 = 77$.", "$98 - 77 = 21$."], 23, "Ko'zachalar ortida yashiringan sonlarni toping", fig=one(23, 2)),
        num("$(69 - 51) - 10 = ?$", "8",
            ["$69 - 51 = 18$.", "$18 - 10 = 8$."], 23, "Ko'zachalar ortida yashiringan sonlarni toping", fig=one(23, 2)),
        num("$\\square + 4 = 27$. Kvadratcha nechaga teng?", "23",
            ["$27 - 4 = 23$."], 23, "to‘g‘ri burchak", fig=one(23, 1)),
        num("4 + doira = uchburchak, uchburchak − 3 = kvadrat, kvadrat + 4 = 27. Doira + kvadrat = ?", "45",
            ["Kvadrat: $27 - 4 = 23$.", "Uchburchak: $23 + 3 = 26$.", "Doira: $26 - 4 = 22$.", "$22 + 23 = 45$."], 23, "to‘g‘ri burchak", fig=one(23, 1)),
        ch("To‘g‘ri burchakdan kichik burchak qanday ataladi?", ["O‘tkir", "O‘tmas", "To‘g‘ri"],
           ["To‘g‘ri burchakdan kichigi — o‘tkir, kattasi — o‘tmas."], 24, "Ustaxonada naqsh yaratishda ishlatiladigan", fig=one(24, 3)),
        ch("Burchak nechta nurdan hosil bo‘ladi?", ["Ikkita", "Bitta", "Uchta"],
           ["Bir nuqtadan chiquvchi ikki nur burchak hosil qiladi."], 24, "Bir nuqtadan chiquvchi ikki nurdan hosil", fig=one(24, 1)),
    ])

# 122-mavzu -------------------------------------------------------------
lesson(
    "To‘rtburchaklar",
    figures=B.figs(25, 26),
    cards=[
        card("To‘rtburchak", "O‘zaro tutashtirilgan 4 ta kesma (tomonlar) va 4 ta nuqta (uchlar)dan iborat shakl **to‘rtburchak** deyiladi.\n\n"
             "To‘g‘ri to‘rtburchak, kvadrat va romb — to‘rtburchaklar.",
             25, "4 ta kesma (tomonlar) va 4 ta nuqta", figs=[one(25, 1), one(25, 3)]),
        card("Burchaklarni ajratish", "Shakllardagi burchaklarni ko‘zdan kechiramiz: to‘g‘ri, o‘tkir va o‘tmas.\n\n"
             "To‘g‘ri to‘rtburchak va kvadratning hamma burchaklari to‘g‘ri.",
             25, "Teatr sahnasi qanday shaklda", figs=[one(26, 1)]),
    ],
    examples=[
        ex("Ifoda tuzamiz",
           "45 dan 12 va 13 sonlari yig‘indisini ayiring.",
           ["Ifoda: $45 - (12 + 13)$.", "$12 + 13 = 25$.", "$45 - 25 = 20$."],
           "20", 26, "45 dan 12 va 13 sonlari yig'indisini ayiring"),
    ],
    qs=[
        ch("To‘g‘ri to‘rtburchak, romb, beshburchak va to‘rtburchak berilgan. Qaysi shakl ortiqcha?",
           ["Beshburchak", "Romb", "To‘g‘ri to‘rtburchak"],
           ["Qolganlarining 4 tadan uchi bor.", "Beshburchakning uchi 5 ta."], 25, "Teatr sahnasi qanday shaklda", fig=one(25, 2)),
        num("Uzunligi 6 cm, eni 3 cm bo‘lgan to‘g‘ri to‘rtburchakning perimetri?", "18",
            ["$6 + 3 + 6 + 3 = 18$."], 25, "uzunligi 6 cm ga va eni 3 cm ga teng"),
        num("23 ga 15 va 21 sonlari yig‘indisini qo‘shing.", "59",
            ["$15 + 21 = 36$.", "$23 + 36 = 59$."], 26, "23 ga 15 va 21 sonlari"),
        num("66 dan 54 va 42 sonlari ayirmasini ayiring.", "54",
            ["$54 - 42 = 12$.", "$66 - 12 = 54$."], 26, "66 dan 54 va 42 sonlari ayirmasini ayiring"),
        num("72 ga 23 va 12 sonlari ayirmasini qo‘shing.", "83",
            ["$23 - 12 = 11$.", "$72 + 11 = 83$."], 26, "72 ga 23 va 12 sonlari"),
        num("8 ta sozanda kvadrat xonada har devor bo‘ylab 3 tadan o‘tirishi kerak. Burchaklarga nechta sozanda o‘tiradi?", "4",
            ["Burchakdagi sozanda ikki devorga tegishli.", "4 ta burchak va har devor o‘rtasida 1 tadan: $4 + 4 = 8$."],
            26, "Sozandalarni kvadrat shaklidagi xonaga", fig=one(26, 2)),
    ])

finish()
