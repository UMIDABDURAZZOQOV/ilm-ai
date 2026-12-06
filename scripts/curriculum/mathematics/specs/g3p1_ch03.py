"""Matematika 3-sinf, 1-qism: ko‘paytirish va bo‘lish — kitobdagi 23-34-mavzular, 24-darsdan boshlab. PDF 75-110."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 1)
one = B.one

start("math-uz-g3-p1", 3, "Ko‘paytirish va bo‘lish",
      "grade3/g3p1-ch03-kopaytirish.json", first=24)

# 23-mavzu ------------------------------------------------------------
lesson(
    "Sonlarni 10, 100, 1 000 ga ko‘paytirish va bo‘lish",
    figures=B.figs(75, 76, 77),
    cards=[
        card("10, 100, 1 000 ga ko‘paytirish",
             "Sonni 10, 100, 1 000, … ga ko‘paytirish uchun ikkinchi ko‘paytuvchida nechta nol bo‘lsa, sonning oxiriga shuncha nol yozamiz.\n\n"
             "$3 \\cdot 10 = 30$; $7 \\cdot 100 = 700$; $9 \\cdot 1\\,000 = 9\\,000$.",
             75, "ko‘paytuvchida nechta nol bo‘lsa, sonning oxiriga shuncha", figs=[one(75, 1)]),
        card("10, 100, 1 000 ga bo‘lish",
             "Sonni 10, 100, 1 000, … ga bo‘lish uchun bo‘luvchida nechta nol bo‘lsa, bo‘linuvchining oxiridan shuncha nolni o‘chiramiz.\n\n"
             "$70 : 10 = 7$; $600 : 100 = 6$; $50\\,000 : 1\\,000 = 50$.",
             75, "bo‘luvchida nechta nol bo‘lsa"),
    ],
    examples=[
        ex("Ketma-ket amallar",
           "Hisoblang: $700 : 100 \\cdot 1\\,000$.",
           ["Chapdan o‘ngga: $700 : 100 = 7$.", "$7 \\cdot 1\\,000 = 7\\,000$."],
           "$7\\,000$", 77, "700 : 100 ■ 1 000"),
        ex("Bir xil qo‘shiluvchilar",
           "Qo‘shishni ko‘paytirish bilan almashtiring: $100\\,000 + 100\\,000 + 100\\,000 + 100\\,000$.",
           ["4 ta bir xil qo‘shiluvchi: $100\\,000 \\cdot 4$.", "$100\\,000 \\cdot 4 = 400\\,000$."],
           "$400\\,000$", 75, "Qo‘shishni ko‘paytirish bilan almashtiring."),
    ],
    qs=[
        num("Rasmga qarang: 1 000 talik ikkita kub. Ular nechta birlikni tashkil qiladi ($1\\,000 \\cdot 2$)?", "2000",
            ["Har bir katta kubda $1\\,000$ ta birlik.", "$1\\,000 \\cdot 2 = 2\\,000$."],
            75, "Rasmga qarab hisoblang.", fig=one(75, 2)),
        num("Boburning otasi maosh oldi: 27 ta 100 000 so‘mlik va 13 ta 10 000 so‘mlik banknot. U necha so‘m maosh olgan?", "2830000",
            ["$27 \\cdot 100\\,000 = 2\\,700\\,000$.", "$13 \\cdot 10\\,000 = 130\\,000$.", "Jami: $2\\,700\\,000 + 130\\,000 = 2\\,830\\,000$ so‘m."],
            75, "U qancha maosh olgan?"),
        num("Hisoblang: $1\\,284 \\cdot 100$.", "128400",
            ["100 da ikkita nol — sonning oxiriga ikkita nol yozamiz.", "$1\\,284 \\cdot 100 = 128\\,400$."],
            76, "38 ■ 100 = 4 • 10 000 = 1 284 • 100 ="),
        num("Bo‘lishni bajaring: $405\\,030 : 10$.", "40503",
            ["10 da bitta nol — oxiridagi bitta nolni o‘chiramiz.", "$405\\,030 : 10 = 40\\,503$."],
            76, "250 000:100 = 405 030:10 ="),
        num("Sut qutisi 10 000 so‘m, 1 litr yog‘ 10 000 so‘m, 1 kg yong‘oq 100 000 so‘m. 2 quti sut, 5 kg yong‘oq va 8 l yog‘ sotib olindi. Jami necha so‘m to‘landi?", "600000",
            ["Sut: $10\\,000 \\cdot 2 = 20\\,000$.", "Yong‘oq: $100\\,000 \\cdot 5 = 500\\,000$.", "Yog‘: $10\\,000 \\cdot 8 = 80\\,000$.",
             "Jami: $20\\,000 + 500\\,000 + 80\\,000 = 600\\,000$ so‘m."],
            76, "Jami xarid uchun qancha to‘landi?", fig=one(76, 1)),
        num("Rasmga qarang. Akmalda 3 ta 100 000 so‘mlik, 4 ta 10 000 so‘mlik va 2 ta 1 000 so‘mlik pul bor. Akmalning hamyonida necha so‘m bor?", "342000",
            ["$100\\,000 \\cdot 3 = 300\\,000$.", "$10\\,000 \\cdot 4 = 40\\,000$.", "$1\\,000 \\cdot 2 = 2\\,000$.", "Jami: $342\\,000$ so‘m."],
            76, "Akmal va Madinaning hamyonida", fig=one(76, 2)),
        ch("Rasmga qarang. Kimning puli ko‘p: Akmalningmi yoki Madinaningmi?",
           ["Madinaning", "Akmalning", "Teng", "Aniqlab bo‘lmaydi"],
           ["Akmal: 3 ta 100 000 so‘mlik — $342\\,000$ so‘m.", "Madinada 4 ta 100 000 so‘mlik — $400\\,000$ so‘mdan ko‘p.", "Demak, Madinaning puli ko‘p."],
           76, "Kimning puli ko‘p? Qancha ko‘p?", fig=one(76, 2)),
        num("Tenglamani yeching: $x \\cdot 10\\,000 = 670\\,000$.", "67",
            ["Noma’lum ko‘paytuvchi = ko‘paytma : ma’lum ko‘paytuvchi.", "$x = 670\\,000 : 10\\,000 = 67$."],
            77, "x • 10 000 = 670 000"),
        num("Rasmga qarang: 3 ta albom va 2 quti bo‘yoq 52 000 so‘m, 2 ta albom va 2 quti bo‘yoq 40 000 so‘m. Bitta albom necha so‘m?", "12000",
            ["Birinchi xarid ikkinchisidan bitta albomga ko‘p.", "Albom: $52\\,000 - 40\\,000 = 12\\,000$ so‘m.",
             "(2 quti bo‘yoq: $40\\,000 - 24\\,000 = 16\\,000$, bir quti — $8\\,000$ so‘m.)"],
            77, "Bitta albom necha so‘m?", fig=one(77, 1)),
        num("Ona 537 000 so‘mlik xarid qildi va sotuvchiga 5 ta 100 000 so‘mlik va 4 ta 10 000 so‘mlik kupyura berdi. Sotuvchi necha so‘m qaytim berishi kerak?", "3000",
            ["Berilgan pul: $500\\,000 + 40\\,000 = 540\\,000$ so‘m.", "Qaytim: $540\\,000 - 537\\,000 = 3\\,000$ so‘m."],
            77, "Sotuvchi qancha qaytim berishi kerak?"),
    ])
finish()
