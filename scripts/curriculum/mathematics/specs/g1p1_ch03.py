"""Matematika 1-sinf, 1-qism: 21-31-mavzular (6-10 sonlari, natural, juft-toq, chiziqlar). PDF 45-68.

PDF 55-56 repeat PDF 53-54 (25-mavzu) in the scan, so only 53-54 are used."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 1)
one = B.one

start("math-uz-g1-p1", 3, "6 dan 10 gacha sonlar, natural sonlar va chiziqlar",
      "grade1/g1p1-ch03-sonlar-chiziqlar.json", first=21)

LT = ["<", ">", "="]
GT = [">", "<", "="]


def n(prompt, value, steps, page, quote, **kw):
    return num(prompt, value, steps, page, quote, **kw)


# 21-mavzu --------------------------------------------------------------
lesson(
    "6 soni va raqami",
    figures=B.figs(45, 46),
    cards=[
        card("Olti", "Olti soni **6** raqami bilan yoziladi.", 45, "6 raqami bilan yoziladi.", figs=[one(45, 1)]),
        card("Qo‘ng‘izning oyoqlari",
             "Qo‘ng‘izning chap tomonida 3 ta, o‘ng tomonida 3 ta oyog‘i bor. Hammasi — 6 ta.",
             45, "Pastki oyoqlar:", figs=[one(45, 2)]),
        card("6 ning tarkibi",
             "$5 + 1 = 6$, $4 + 2 = 6$, $3 + 3 = 6$, $2 + 2 + 2 = 6$.",
             45, "6 soni qanday sonlardan tarkib topganini", figs=[one(45, 3)]),
    ],
    examples=[
        ex("Nechta parta?",
           "Aziz qatorning boshidan uchinchi, oxiridan to‘rtinchi partada o‘tiribdi. Qatorda nechta parta bor?",
           ["Boshidan: 1, 2, 3 — Azizning partasi.", "Oxiridan to‘rtinchi bo‘lsa, undan keyin yana 3 ta parta bor.",
            "$3 + 3 = 6$."], "6 ta parta", 46, "uchinchi, oxiridan"),
    ],
    qs=[
        n("Qutichada 6 bo‘lak bo‘r bor edi. 2 tasini olishdi. Nechta qoldi?", "4",
          ["$6 - 2$.", "4 ta qoldi."], 46, "Qutichada 6 bo'lak bo'r"),
        n("Behruz Shohruzdan 2 yil avval tug‘ilgan. Hozir Behruz 5 yoshda. Shohruz necha yoshda?", "3",
          ["Shohruz Behruzdan 2 yosh kichik.", "$5 - 2 = 3$."], 46, "2 yil avval tug'ilgan."),
        n("Qo‘ng‘izning hammasi bo‘lib nechta oyog‘i bor?", "6",
          ["Chapda 3 ta, o‘ngda 3 ta.", "$3 + 3 = 6$."], 45, "Pastki oyoqlar:", fig=one(45, 2)),
        n("Dominoning tepasida 2 ta nuqta. Hammasi 6 ta bo‘lishi uchun pastiga nechta qo‘yamiz?", "4",
          ["$2 + 4 = 6$.", "Pastga 4 ta."], 46, "har bir dominoda 6 tadan nuqta", fig=one(46, 1)),
        ch("Qaysi misolda 6 hosil bo‘ladi?", ["$4 + 2$", "$4 + 1$", "$3 + 2$"],
           ["$4 + 2 = 6$.", "Qolganlari 5 ga teng."], 45, "6 soni qanday sonlardan tarkib topganini"),
    ])

# 22-mavzu --------------------------------------------------------------
lesson(
    "7 soni va raqami",
    figures=B.figs(47, 48),
    cards=[
        card("Yetti", "Yetti soni **7** raqami bilan yoziladi. Yettita qalam — 7.", 47, "7 raqami bilan yoziladi.", figs=[one(47, 1)]),
        card("7 ning tarkibi",
             "Har bir guruhda yuqorida 3 ta, pastda 4 ta shakl: $3 + 4 = 7$.",
             47, "Misollami yeching va ularni mos kelgan rasmlar bilan", figs=[one(47, 2)]),
        card("Mashg‘ulotlar jadvali",
             "Jadvalda haftaning har bir kuni uchun mashg‘ulotlar rasmi chizilgan.",
             48, "Mashg'ulotlar jadvali", figs=[one(48, 1)]),
    ],
    examples=[
        ex("Nechta tovuq?",
           "Hovlida xo‘roz va tovuqlar yuribdi. Har bir tovuqning 2 tadan jo‘jasi bor. Hammasi bo‘lib 7 ta parranda. Nechta tovuq bor?",
           ["Xo‘roz — 1 ta. Qolgan parrandalar: $7 - 1 = 6$.", "Har bir tovuq 2 ta jo‘jasi bilan — 3 ta parranda.",
            "$3 + 3 = 6$: demak, 2 ta tovuq."], "2 ta tovuq", 48, "nechta tovuq bor?"),
    ],
    qs=[
        n("Kafe ayvonida 3 ta stol, hovlida 4 ta stol bor. Kafeda hammasi bo‘lib nechta stol bor?", "7",
          ["$3 + 4$.", "7 ta stol."], 48, "hovlida esa 4 ta stol", fig=one(48, 2)),
        n("$4 + 3 = ?$", "7", ["4 dan keyin 3 qadam: 5, 6, 7.", "Javob: 7."], 47, "Qaysi misollar noto‘g‘ri?"),
        n("$7 - 2 = ?$", "5", ["7 dan 2 qadam orqaga: 6, 5.", "Javob: 5."], 47, "Qaysi misollar noto‘g‘ri?"),
        ch("Qaysi misol noto‘g‘ri?", ["$4 + 3 = 1$", "$7 - 1 = 6$", "$7 - 2 = 5$", "$1 + 6 = 7$"],
           ["$4 + 3 = 7$, 1 emas.", "Qolganlari to‘g‘ri."], 47, "Qaysi misollar noto‘g‘ri?"),
        ch("Qaysi misol noto‘g‘ri?", ["$2 + 1 = 4$", "$3 + 3 = 6$", "$5 - 4 = 1$"],
           ["$2 + 1 = 3$, 4 emas.", "Qolganlari to‘g‘ri."], 47, "Qaysi misollar noto‘g‘ri?"),
    ])

# 23-mavzu --------------------------------------------------------------
lesson(
    "8 soni va raqami",
    figures=B.figs(49, 50),
    cards=[
        card("Sakkiz", "Sakkiz soni **8** raqami bilan yoziladi. Sakkizta gul — 8.", 49, "8 raqami bilan yoziladi.", figs=[one(49, 1)]),
        card("Rasmdan misol",
             "3 ta va 5 ta qush — 8 ta. 7 ta yashil va 1 ta ko‘k shar — 8 ta. 4 ta qoshiq va 4 ta kosa — 8 ta.",
             50, "Rasmga qarab misollar yozing.", figs=[one(50, 1)]),
        card("Chizg‘ichda qo‘shish",
             "$7 + 1 = 8$, $6 + 2 = 8$, $5 + 3 = 8$. Chizg‘ichda o‘ngga qadam qo‘yamiz.",
             50, "Misollar tuzing va chizg'ichdan foydalanib, ularni yeching.", figs=[one(50, 2)]),
    ],
    examples=[
        ex("Yangi so‘z",
           "OLMAXON so‘zidan XON ni olib tashlang. Qanday so‘z qoladi?",
           ["OLMAXON = OLMA + XON.", "XON ni olsak, OLMA qoladi."], "OLMA", 50,
           "Namunaga qarab yeching va yangi so'zni toping."),
    ],
    qs=[
        n("$6 + 2 = ?$", "8", ["6 dan o‘ngga 2 qadam: 7, 8.", "Javob: 8."], 50,
          "Misollar tuzing va chizg'ichdan foydalanib, ularni yeching.", fig=one(50, 2)),
        n("Rasmda 3 ta va 5 ta qush. Hammasi nechta?", "8", ["$3 + 5$.", "8 ta."], 50,
          "Rasmga qarab misollar yozing.", fig=one(50, 1)),
        ch("JASORAT − J = ?", ["ASORAT", "JASOR", "SORAT"],
           ["Boshidagi J harfini olib tashlaymiz.", "ASORAT qoladi."], 50, "Namunaga qarab yeching va yangi so'zni toping."),
        ch("KO‘LMAK − MAK = ?", ["KO‘L", "LAK", "KO‘M"],
           ["Oxiridagi MAK ni olib tashlaymiz.", "KO‘L qoladi."], 50, "Namunaga qarab yeching va yangi so'zni toping."),
        ch("Yil boshidan sanasak, qaysi sana oldin keladi?", ["8-mart", "8-sentabr", "8-dekabr"],
           ["Yil yanvardan boshlanadi.", "Mart — sentabr va dekabrdan oldin."], 49, "Yil boshida oldin qaysi sana", fig=one(49, 2)),
        ch("O‘quv yili boshidan sanasak, qaysi sana oldin keladi?", ["8-sentabr", "8-mart", "8-dekabr"],
           ["O‘quv yili sentabrda boshlanadi.", "Demak, 8-sentabr birinchi."], 49, "quv yili boshidan hisoblansa-chi?", fig=one(49, 2)),
    ])

# 24-mavzu --------------------------------------------------------------
lesson(
    "9 soni va raqami",
    figures=B.figs(51, 52),
    cards=[
        card("To‘qqiz", "To‘qqiz soni **9** raqami bilan yoziladi. To‘qqizta qalam — 9.", 51, "9 raqami bilan yoziladi.", figs=[one(51, 1)]),
        card("9 ning tarkibi", "$1 + 8$, $2 + 7$, $3 + 6$, $4 + 5$ — hammasi 9.", 52, "9 sonining tarkibini yozing."),
        card("Butun va qismlar",
             "Butun — 9 ta shakl. Rangi bo‘yicha qismlar: 2 ta qizil va 7 ta ko‘k. $2 + 7 = 9$.",
             51, "Guruhlarga ajrating. Butunni qizil qalam bilan,", figs=[one(51, 2)]),
    ],
    examples=[
        ex("Yashiklardagi olmalar",
           "Ikkita yashikda 9 ta olma bor. Birinchi yashikda ikkinchisidan 1 ta ko‘p. Har bir yashikda nechta olma bor?",
           ["Ikkala yashikda teng bo‘lsa, 1 ta olma ortib qoladi: $9 - 1 = 8$.", "8 ni teng bo‘lamiz: $4 + 4$.",
            "Ortiqcha 1 ta birinchi yashikka: $5$ va $4$."], "5 ta va 4 ta", 52, "olmalardan 1 ta ko‘p.", fig=one(52, 2)),
    ],
    qs=[
        n("O‘quv yili 9 oy davom etadi. Shundan 1 oy ta’til. O‘qish necha oy davom etadi?", "8",
          ["$9 - 1$.", "8 oy."], 52, "quv yili 9 oy davom etadi"),
        n("Zanjir bo‘ylab yeching: $9 - 2 + 1 - 6 + 5 - 4 + 3 = ?$", "6",
          ["$9 - 2 = 7$, $7 + 1 = 8$, $8 - 6 = 2$.", "$2 + 5 = 7$, $7 - 4 = 3$, $3 + 3 = 6$."], 52,
          "Misolni zanjir bo'ylab yeching."),
        n("$9 = 4 + ?$", "5", ["4 ga nechta qo‘shsak, 9 bo‘ladi?", "$4 + 5 = 9$."], 52, "9 sonining tarkibini yozing."),
        n("Birinchi yashikda nechta olma bor?", "5",
          ["Yashiklarda 5 ta va 4 ta olma.", "Birinchisida 1 ta ko‘p — 5 ta."], 52, "olmalardan 1 ta ko‘p.", fig=one(52, 2)),
        ch("Shakllar rangi bo‘yicha qanday qismlarga bo‘linadi?", ["2 ta va 7 ta", "3 ta va 5 ta", "4 ta va 4 ta"],
           ["Qizil shakllar — 2 ta.", "Ko‘k shakllar — 7 ta."], 51, "Guruhlarga ajrating. Butunni qizil qalam bilan,", fig=one(51, 2)),
    ])

# 25-mavzu --------------------------------------------------------------
lesson(
    "0 soni va raqami",
    figures=B.figs(53, 54),
    cards=[
        card("Nol", "Nol soni **0** raqami bilan yoziladi. Bo‘sh xaltada hech narsa yo‘q — 0.",
             53, "0 raqami bilan yoziladi.", figs=[one(53, 1)]),
        card("Nol bilan amallar",
             "$3 + 0 = 3$, $0 + 3 = 3$, $4 - 0 = 4$, $4 - 4 = 0$.",
             53, "Rasmga qarab misollar tuzing. Xulosa qiling.", figs=[one(53, 3)]),
        card("Nuqtalarni sanaymiz",
             "Dominoning bir tomoni bo‘sh bo‘lsa, unda 0 ta nuqta.",
             53, "Hammasi bo‘lib nechta nuqta bor? Yozing.", figs=[one(53, 2)]),
    ],
    examples=[
        ex("Nechta sovg‘a qoldi?",
           "O‘qituvchi ko‘rik-tanlovga 9 ta sovg‘a keltirdi. 9 ta sovg‘a g‘oliblarga tarqatildi. Nechta sovg‘a qoldi?",
           ["Bor edi: 9 ta.", "Tarqatildi: 9 ta.", "$9 - 9 = 0$."], "0 ta", 54, "ko'rik-tanlovga 9 ta sovg'a keltirdi"),
    ],
    qs=[
        n("Birinchi dominoda hammasi bo‘lib nechta nuqta bor?", "9",
          ["Chapda 4 ta, o‘ngda 5 ta.", "$4 + 5 = 9$."], 53, "Hammasi bo‘lib nechta nuqta bor? Yozing.", fig=one(53, 2)),
        n("Ikkinchi dominoda nechta nuqta bor?", "3",
          ["Chapda 3 ta, o‘ng tomoni bo‘sh.", "$3 + 0 = 3$."], 53, "Hammasi bo‘lib nechta nuqta bor? Yozing.", fig=one(53, 2)),
        n("$4 - 4 = ?$", "0", ["Hammasini olib tashladik.", "Hech narsa qolmadi: 0."], 54, "4. Hisoblang."),
        n("$8 - 0 = ?$", "8", ["Hech narsa olmadik.", "8 qoladi."], 54, "4. Hisoblang."),
        n("$0 + 7 - 7 = ?$", "0", ["$0 + 7 = 7$.", "$7 - 7 = 0$."], 54, "4. Hisoblang."),
        ch("6 ta nuqta va bo‘sh kartochka: 6 ... 0", GT,
           ["Bo‘sh kartochkada 0 ta nuqta.", "$6 > 0$."], 54, "Qora kataklarga sonlarni, havorang kataklarga taqqoslash", fig=one(54, 1)),
    ])

# 26-mavzu --------------------------------------------------------------
lesson(
    "10 soni",
    figures=B.figs(57, 58),
    cards=[
        card("O‘n", "10 soni ikkita raqam — 1 va 0 bilan yoziladi.", 57, "raqamlari bilan yoziladi.", figs=[one(57, 1)]),
        card("Vagonlardagi toshlar",
             "Vagonlarda 1, 2, 3, ... , 9 ta tosh. Har bir keyingi vagonda bitta ko‘p.",
             57, "Vagonlarga ularda nechta tosh borligini yozing.", figs=[one(57, 2)]),
        card("10 ning tarkibi", "$9 + 1$, $8 + 2$, $7 + 3$, $6 + 4$, $5 + 5$ — hammasi 10.",
             57, "10 sonining tarkibini toping", figs=[one(58, 1)]),
    ],
    examples=[
        ex("Parolni toping",
           "Komil parol qo‘ydi. Qo‘l < ? < kamalak, xonqizi < ? < o‘rgimchak, velosiped < ? < mashina. Parolni toping.",
           ["Qo‘lda 5 ta barmoq, kamalakda 7 ta rang: orasida 6.", "Xonqizining 6 ta, o‘rgimchakning 8 ta oyog‘i: orasida 7.",
            "Velosipedda 2 ta, mashinada 4 ta g‘ildirak: orasida 3."], "673", 58,
           "Komil kompyuteriga parol kiritib qo'ydi.", fig=one(58, 2)),
    ],
    qs=[
        n("Oxirgi vagonda nechta tosh bo‘lishi kerak?", "10",
          ["Oldingi vagonda 9 ta tosh.", "Keyingisida bitta ko‘p: 10 ta."], 57,
          "Vagonlarga ularda nechta tosh borligini yozing.", fig=one(57, 2)),
        n("$10 - 4 = ?$", "6", ["10 dan 4 qadam orqaga.", "Javob: 6."], 57, "4. Hisoblang."),
        n("$5 + 5 = ?$", "10", ["5 dan 5 qadam oldinga.", "Javob: 10."], 57, "4. Hisoblang."),
        n("$10 = 7 + ?$", "3", ["7 ga nechta qo‘shsak, 10 bo‘ladi?", "$7 + 3 = 10$."], 57, "10 sonining tarkibini toping"),
        ch("10 ... 4", GT, ["10 — 4 dan katta.", "$10 > 4$."], 58, "5. Taqqoslang."),
    ])

# 27-mavzu --------------------------------------------------------------
lesson(
    "1 dan 10 gacha bo‘lgan sonlar. Sonlarni taqqoslash",
    figures=B.figs(59, 60),
    cards=[
        card("O‘sish va kamayish",
             "O‘sish tartibi: 1, 2, 3, ... , 10. Kamayish tartibi: 10, 9, 8, ... , 1.",
             59, "Ushbu sonlarni o‘sish tartibida joylashtiring:", figs=[one(59, 1)]),
        card("Uycha", "Har bir ustunda sonlar yig‘indisi 10: $5 + 5$, $4 + 6$, $7 + 3$, $2 + 8$, $9 + 1$.",
             59, "Har bir ustundagi", figs=[one(59, 2)]),
        card("Chizma parol", "Nuqtalarni ko‘rsatma bo‘yicha tutashtiramiz: 1 → 2 → 5 → 6 → 8 → 9.",
             60, "Planshetning paroli chizma shaklida", figs=[one(60, 2), one(60, 3)]),
    ],
    examples=[
        ex("Yashirin so‘z",
           "Hisoblang va harflarni o‘sish tartibida qo‘ying: N: $10 + 0 - 3 - 2$, I: $3 + 5 - 7 + 3$, F: $6 - 5 + 9 - 2$, S: $6 + 4 - 7 - 2$.",
           ["N = 5, I = 4, F = 8, S = 1.", "O‘sish tartibi: 1, 4, 5, 8.", "Harflar: S, I, N, F."], "SINF", 60,
           "Hisoblang va harflarni tartib bilan", fig=one(60, 1)),
    ],
    qs=[
        n("Uychada tepada 10. Ustunning yuqorisida 7. Pastiga qaysi son yoziladi?", "3",
          ["$7 + ? = 10$.", "$7 + 3 = 10$."], 59, "Har bir ustundagi", fig=one(59, 2)),
        n("$6 - 5 + 9 - 2 = ?$", "8", ["$6 - 5 = 1$, $1 + 9 = 10$.", "$10 - 2 = 8$."], 60, "Hisoblang va harflarni tartib bilan"),
        n("$10 + 0 - 3 - 2 = ?$", "5", ["$10 + 0 = 10$, $10 - 3 = 7$.", "$7 - 2 = 5$."], 60, "Hisoblang va harflarni tartib bilan"),
        ch("Kamayish tartibida: M = $10 - 1$, T = $8 - 3$, A = $9 - 2$, A = $10 - 6$, K = $2 + 4$, B = $7 - 7$. Qaysi so‘z hosil bo‘ladi?",
           ["MAKTAB", "KITOB", "MAKBAT"],
           ["M = 9, A = 7, K = 6, T = 5, A = 4, B = 0.", "Kattadan kichikka: M, A, K, T, A, B."], 60,
           "Hisoblang va harflarni tartib bilan", fig=one(60, 1)),
        ch("1, 3, 6, 8, 5, 7, 10, 9, 2, 4 sonlarini kamayish tartibida yozsak, birinchi qaysi son turadi?", ["10", "1", "9"],
           ["Kamayish — kattadan kichikka.", "Eng kattasi — 10."], 59, "kamayish tartibida joylashtiring:"),
        ch("9 ... 10", LT, ["9 — 10 dan oldin keladi.", "$9 < 10$."], 59, "3. Taqqoslang."),
    ])

# 28-mavzu --------------------------------------------------------------
lesson(
    "Natural sonlar",
    figures=B.figs(61, 62),
    cards=[
        card("Natural sonlar", "Sanoqda natural sonlar kerak bo‘ladi: 1, 2, 3, ... , 10 — natural sonlar.",
             61, "Sanoqda natural sonlar kerak bo'ladi.", figs=[one(61, 1)]),
        card("Nol", "0 soni natural son hisoblanmaydi.", 61, "0 soni natural son hisoblanmaydi."),
        card("Rasmlardan misol", "4 ta va 5 ta qulupnay: $4 + 5 = 9$. 2 ta va 4 ta pirojnoe: $2 + 4 = 6$.",
             62, "belgisiga oid misollar", figs=[one(62, 1), one(62, 2)]),
    ],
    examples=[
        ex("Kataklarni to‘ldiramiz",
           "1 dan boshlab ko‘rsatkichlar bo‘yicha yuring: $+2$, $+1$, $+2$, $-1$, $-1$. Qaysi son hosil bo‘ladi?",
           ["$1 + 2 = 3$, $3 + 1 = 4$.", "$4 + 2 = 6$, $6 - 1 = 5$, $5 - 1 = 4$."], "4", 62,
           "Kataklarga kerakli sonlarni yozing."),
    ],
    qs=[
        n("Ikki likopchada nechta qulupnay bor?", "9", ["Birinchisida 4 ta, ikkinchisida 5 ta.", "$4 + 5 = 9$."], 62,
          "belgisiga oid misollar", fig=one(62, 1)),
        n("Ikki likopchada nechta pirojnoe bor?", "6", ["Birinchisida 2 ta, ikkinchisida 4 ta.", "$2 + 4 = 6$."], 62,
          "belgisiga oid misollar", fig=one(62, 2)),
        n("6 dan boshlab yuring: $-2$, $-2$, $-1$, $+2$, $+1$. Qaysi son hosil bo‘ladi?", "4",
          ["$6 - 2 = 4$, $4 - 2 = 2$, $2 - 1 = 1$.", "$1 + 2 = 3$, $3 + 1 = 4$."], 62, "Kataklarga kerakli sonlarni yozing."),
        ch("Qaysi son natural emas?", ["0", "1", "10"], ["Sanoq 1 dan boshlanadi.", "0 natural son emas."], 61,
           "0 soni natural son hisoblanmaydi."),
        ch("Qaysi son ikki xonali?", ["12", "9", "3"], ["Bir xonali sonlar bitta raqam bilan yoziladi.", "12 ikki raqam bilan yoziladi."],
           61, "Bir xonali sonlarni havorang"),
    ])

# 29-mavzu --------------------------------------------------------------
lesson(
    "Juft va toq sonlar",
    figures=B.figs(63, 64),
    cards=[
        card("Toq sonlar", "1, 3, 5, 7 va 9 — **toq** sonlar.", 63, "1, 3, 5, 7 va 9 - toq sonlar.", figs=[one(63, 1)]),
        card("Juft sonlar", "0, 2, 4, 6, 8 va 10 — **juft** sonlar.", 63, "0, 2, 4, 6, 8 va 10 - juft sonlar."),
        card("Ko‘chadagi uylar", "Ko‘chaning bir tomonida toq raqamli uylar: 1, 3, 5. Ikkinchi tomonida juft: 2, 4, 6.",
             63, "Oldin ko'chaning bir tomonidagi", figs=[one(64, 1)]),
    ],
    examples=[
        ex("Nechta gazeta?",
           "Ko‘chada 6 ta uy bor. Pochtachi 3-raqamli uyga 3 ta, qolgan uylarga bittadan gazeta olib keldi. Hammasi nechta gazeta?",
           ["3-uyga — 3 ta.", "Qolgan 5 ta uyga bittadan — 5 ta.", "$3 + 5 = 8$."], "8 ta gazeta", 64,
           "Pochtachi 3-raqamli uyga 3 ta, qolgan", fig=one(64, 1)),
    ],
    qs=[
        n("Basketbol jamoasida 5 nafar o‘yinchi bor. Maydonda ikki jamoa o‘ynaydi. Maydonda nechta o‘yinchi bo‘ladi?", "10",
          ["Ikki jamoa — 5 tadan.", "$5 + 5 = 10$."], 64, "Basketbol jamoasida 5 nafar"),
        n("Aziz kitobning 2-betidan 10-betigacha o‘qidi. U nechta bet o‘qidi?", "9",
          ["Sanaymiz: 2, 3, 4, 5, 6, 7, 8, 9, 10.", "9 ta bet."], 63, "ikkinchi betidan o'ninchi betigacha"),
        n("Shu betlardan nechtasi toq?", "4", ["Toq betlar: 3, 5, 7, 9.", "4 ta."], 63, "ikkinchi betidan o'ninchi betigacha"),
        ch("Birinchi jamoada juft raqamlilar, ikkinchisida toq raqamlilar o‘ynaydi. Kim boshqa jamoaning kiyimini kiygan?",
           ["7-raqamli o‘yinchi", "2-raqamli o‘yinchi", "5-raqamli o‘yinchi"],
           ["Toq raqamlilar ko‘k kiyimda: 1, 3, 5.", "7 toq son, lekin u sariq kiyimda."], 63,
           "raqamlilar, ikkinchi jamoada toq raqamlilar", fig=one(63, 2)),
        ch("Qaysi son juft?", ["8", "7", "9"], ["Juft sonlar: 0, 2, 4, 6, 8, 10.", "8 — juft."], 63, "0, 2, 4, 6, 8 va 10 - juft sonlar."),
    ])

# 30-mavzu --------------------------------------------------------------
lesson(
    "Nuqta. To‘g‘ri va egri chiziq",
    figures=B.figs(65, 66),
    cards=[
        card("Chiziqlar", "Chiziqlar **to‘g‘ri** va **egri** bo‘ladi. Ikki chiziq kesishgan joy — **nuqta**.",
             65, "To‘g‘ri chiziqlar", figs=[one(65, 1)]),
        card("Nuqtalarning nomi", "Matematikada nuqtalar lotin harflari bilan belgilanadi: A, B, C, D, E, F, ...",
             66, "Matematikada nuqtalar lotin alifbosining", figs=[one(66, 1), one(66, 2)]),
        card("Eng qisqa yo‘l", "A dan B gacha 4 ta yo‘l bor. Eng qisqasi — to‘g‘ri chiziq bo‘ylab.",
             65, "nechta yo'l o‘tgan? Eng", figs=[one(65, 2)]),
    ],
    examples=[
        ex("Yashirin so‘z",
           "Hisoblang va harflarni o‘sish tartibida qo‘ying: Q: $3 + 2 + 1$, N: $5 - 4 + 0$, T: $7 + 2 + 1 - 3$, U: $9 + 0 - 9 + 4$, A: $2 + 6 + 1 + 1$.",
           ["Q = 6, N = 1, T = 7, U = 4, A = 10.", "O‘sish tartibi: 1, 4, 6, 7, 10.", "Harflar: N, U, Q, T, A."], "NUQTA", 66,
           "Natijalarni o‘sish tartibida qo'ying:", fig=one(66, 3)),
    ],
    qs=[
        n("A shahardan B shahargacha nechta yo‘l o‘tgan?", "4",
          ["Yo‘llarni sanaymiz: qizil, yashil, qora, ko‘k.", "4 ta yo‘l."], 65, "nechta yo'l o‘tgan? Eng", fig=one(65, 2)),
        n("$7 + 2 + 1 - 3 = ?$", "7", ["$7 + 2 = 9$, $9 + 1 = 10$.", "$10 - 3 = 7$."], 66, "Natijalarni o‘sish tartibida qo'ying:"),
        n("$5 + 5 - 4 - 6 = ?$", "0", ["$5 + 5 = 10$, $10 - 4 = 6$.", "$6 - 6 = 0$."], 66, "Natijalarni kamayish tartibida qo‘ying:"),
        ch("Kamayish tartibida: Z = $6 + 2 - 3$, I = $7 + 3 - 4$, I = $10 + 0 - 9$, Q = $5 + 5 - 4 - 6$, CH = $3 + 5 + 2$. Qaysi so‘z hosil bo‘ladi?",
           ["CHIZIQ", "QIZICH", "ZICHIQ"],
           ["CH = 10, I = 6, Z = 5, I = 1, Q = 0.", "Kattadan kichikka: CH, I, Z, I, Q."], 66,
           "Natijalarni kamayish tartibida qo‘ying:", fig=one(66, 4)),
        ch("A dan B gacha eng qisqa yo‘l qaysi?", ["To‘g‘ri chiziqli yo‘l", "Ko‘k egri yo‘l", "Qizil egri yo‘l"],
           ["Egri yo‘llar aylanib o‘tadi.", "To‘g‘ri yo‘l eng qisqa."], 65, "nechta yo'l o‘tgan? Eng", fig=one(65, 2)),
        ch("Rasmdagi qizil chiziqlar qanday?", ["To‘g‘ri", "Egri", "Siniq"],
           ["Ular egri ko‘rinadi, lekin chizg‘ich bilan tekshiramiz.", "Chizg‘ichga to‘liq tegadi — to‘g‘ri."], 66,
           "Qaysi chiziqlar to‘g‘ri va qaysi", fig=one(66, 5)),
    ])

# 31-mavzu --------------------------------------------------------------
lesson(
    "To‘g‘ri chiziq kesmasi. Siniq chiziq",
    figures=B.figs(67, 68),
    cards=[
        card("Nuqtalar chiziqni bo‘ladi", "To‘g‘ri chiziqdagi nuqtalar uni bir nechta qismga bo‘ladi.",
             67, "To‘g‘ri chiziqdagi nuqtalar uni bir", figs=[one(67, 1)]),
        card("Kesma", "To‘g‘ri chiziqning ikki nuqta orasidagi qismi — **kesma**. Bu nuqtalar — kesmaning **oxirlari**.",
             67, "qismi kesma deb ataladi.", figs=[one(67, 2)]),
        card("Siniq chiziq", "Siniq chiziq — bir-biriga ketma-ket ulangan kesmalar. Kesmalar — uning bo‘g‘inlari.",
             68, "Siniq chiziq bir-biriga ketma-ket ulangan", figs=[one(68, 1), one(68, 2)]),
    ],
    examples=[
        ex("Nechta kesma?",
           "Uycha rasmida qizil va havorang kesmalar bor. Hammasi bo‘lib nechta kesma?",
           ["Qizil kesmalar: AE va ED — 2 ta.", "Havorang kesmalar: AB, BC, CD, AD — 4 ta.", "$2 + 4 = 6$."], "6 ta kesma", 67,
           "Qizil kesmalar nechta? Havorang kesmalar-chi? Hammasi", fig=one(67, 3)),
    ],
    qs=[
        n("Uychada nechta qizil kesma bor?", "2", ["Tomdagi kesmalar: AE va ED.", "2 ta."], 67,
          "Qizil kesmalar nechta? Havorang kesmalar-chi? Hammasi", fig=one(67, 3)),
        n("Uychada nechta havorang kesma bor?", "4", ["AB, BC, CD va AD.", "4 ta."], 67,
          "Qizil kesmalar nechta? Havorang kesmalar-chi? Hammasi", fig=one(67, 3)),
        ch("Kesmani chegaralovchi nuqtalar nima deyiladi?", ["Kesmaning oxirlari", "Kesmaning o‘rtasi", "Siniq chiziq"],
           ["Kesma ikki nuqta bilan chegaralanadi.", "Ular — kesmaning oxirlari."], 67, "kesmaning oxirlari deb ataladi."),
        ch("Siniq chiziq nimadan iborat?", ["Ketma-ket ulangan kesmalardan", "Bitta kesmadan", "Egri chiziqdan"],
           ["Siniq chiziqning bo‘g‘inlari bor.", "Ular — ketma-ket ulangan kesmalar."], 68, "Siniq chiziq bir-biriga ketma-ket ulangan"),
        ch("Ikki nuqta orqali nechta to‘g‘ri chiziq o‘tkazish mumkin?", ["1 ta", "2 ta", "Juda ko‘p"],
           ["Chizg‘ichni ikki nuqtaga qo‘yamiz.", "Faqat bitta to‘g‘ri chiziq chiqadi."], 67, "ushbu ikki nuqta orqali to‘g‘ri chiziq"),
    ])

finish()
