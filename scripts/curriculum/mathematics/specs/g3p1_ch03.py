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
# 24-mavzu ------------------------------------------------------------
lesson(
    "Yaxlit sonlarni ko‘paytirish",
    figures=B.figs(78, 80),
    cards=[
        card("Yaxlit sonlarni ko‘paytirish",
             "Ikkita yaxlit sonni ko‘paytirish uchun xayolan nollarini olib tashlaymiz, qolgan sonlarni ko‘paytiramiz va natijaga ikkala ko‘paytuvchidagi barcha nollarni yozamiz.\n\n"
             "$7\\,000 \\cdot 600 = 4\\,200\\,000$ ($7 \\cdot 6 = 42$, nollar: $3 + 2 = 5$ ta).",
             78, "Ikkita yaxlit sonni ko‘paytirish uchun xayolan", figs=[one(78, 1)]),
        card("Nega shunday?",
             "Ko‘paytirish xossalari yordamida:\n\n"
             "$30 \\cdot 70 = (3 \\cdot 10) \\cdot (7 \\cdot 10) = (3 \\cdot 7) \\cdot (10 \\cdot 10) = 21 \\cdot 100 = 2\\,100$.",
             78, "30 • 70 = (3 • 10) • (7 • 10)"),
    ],
    examples=[
        ex("Xona qo‘shiluvchilari",
           "Ifoda qiymatini xona qo‘shiluvchilari yig‘indisi ko‘rinishida yozing: $6\\,000 \\cdot 8\\,000 + 60 \\cdot 3\\,000 + 17 \\cdot 10 + 900 : 100$.",
           ["$6\\,000 \\cdot 8\\,000 = 48\\,000\\,000$; $60 \\cdot 3\\,000 = 180\\,000$.", "$17 \\cdot 10 = 170$; $900 : 100 = 9$.",
            "Yig‘indi: $48\\,180\\,179 = 40\\,000\\,000 + 8\\,000\\,000 + 100\\,000 + 80\\,000 + 100 + 70 + 9$."],
           "$48\\,180\\,179$", 80, "a) 6 000 ■ 8 000 + 60 ■ 3 000"),
        ex("Qavsli ifoda",
           "Hisoblang: $80 \\cdot (375 + 525) - 1\\,954$.",
           ["Qavs: $375 + 525 = 900$.", "$80 \\cdot 900 = 72\\,000$.", "$72\\,000 - 1\\,954 = 70\\,046$."],
           "$70\\,046$", 80, "80 • (375 + 525) - 1 954"),
    ],
    qs=[
        num("Hisoblang: $60 \\cdot 8\\,000$.", "480000",
            ["$6 \\cdot 8 = 48$.", "Nollar: $1 + 3 = 4$ ta → $480\\,000$."],
            78, "300 - 90 60 - 8 000"),
        num("Hisoblang: $40 \\cdot 20 \\cdot 3\\,000$.", "2400000",
            ["$4 \\cdot 2 \\cdot 3 = 24$.", "Nollar: $1 + 1 + 3 = 5$ ta → $2\\,400\\,000$."],
            78, "d) 40 ■ 20 ■ 3 000"),
        num("Ekskursiyaga 30 kishi boradi. Ikki kishi uchun 240 000 so‘m ketadi. Butun guruh necha so‘m sarflaydi?", "3600000",
            ["30 kishi — $30 : 2 = 15$ ta juftlik.", "$240\\,000 \\cdot 15 = 3\\,600\\,000$ so‘m."],
            79, "Butun guruh qancha sarflashi kerak?"),
        num("500 so‘mdan 20 ta daftar, 1 200 so‘mdan 4 ta ruchka va 15 000 so‘mdan 2 ta bloknot olindi. Hammasi uchun necha so‘m to‘landi?", "44800",
            ["Daftarlar: $500 \\cdot 20 = 10\\,000$.", "Ruchkalar: $1\\,200 \\cdot 4 = 4\\,800$.", "Bloknotlar: $15\\,000 \\cdot 2 = 30\\,000$.",
             "Jami: $10\\,000 + 4\\,800 + 30\\,000 = 44\\,800$ so‘m."],
            79, "Hammasi uchun qancha pul to‘landi?"),
        num("Eng kichik besh xonali son bilan 7 ning ko‘paytmasini eng kichik uch xonali son bilan 5 ning bo‘linmasiga qo‘shing.", "70020",
            ["Eng kichik besh xonali son — $10\\,000$; $10\\,000 \\cdot 7 = 70\\,000$.", "Eng kichik uch xonali son — $100$; $100 : 5 = 20$.",
             "$70\\,000 + 20 = 70\\,020$."],
            79, "Eng kichik besh xonali son bilan 7 sonining"),
        ch("Qaysi taqqoslash to‘g‘ri?",
           ["$200 \\cdot 5 \\cdot c = c \\cdot 500 \\cdot 2$", "$60 \\cdot 8\\,000 = 600 \\cdot 80$", "$20 \\cdot 50 \\cdot 3 > 600 \\cdot 5 \\cdot 2$", "$4\\,000 \\cdot 7 < 7\\,000 \\cdot 4$"],
           ["$200 \\cdot 5 = 1\\,000$ va $500 \\cdot 2 = 1\\,000$ — ikkalasi ham $1\\,000 \\cdot c$, teng.",
            "$480\\,000 > 48\\,000$; $3\\,000 < 6\\,000$; $28\\,000 = 28\\,000$ — qolganlari noto‘g‘ri."],
           79, "Ifodalarni taqqoslang."),
        num("Rasmga qarang: bog‘lamda 80 ta 50 000 so‘mlik kupyura. Bog‘lamda necha so‘m bor?", "4000000",
            ["$50\\,000 \\cdot 80$: $5 \\cdot 8 = 40$, nollar: $4 + 1 = 5$ ta.", "$4\\,000\\,000$ so‘m."],
            80, "Har bir bog‘lamda qanchadan pul bor?", fig=one(80, 1)),
        num("Dilshodning onasi aytdi: «Menga yana 150 000 so‘m berilsa va hamma pulning yarmini shirinlikka ishlatsam, 250 000 so‘m qoladi». Onasida necha so‘m bor edi?", "350000",
            ["Qolgan 250 000 — hamma pulning yarmi, demak hammasi $250\\,000 \\cdot 2 = 500\\,000$.",
             "Bu 150 000 qo‘shilgandan keyingi pul: $500\\,000 - 150\\,000 = 350\\,000$ so‘m."],
            80, "Uning qancha puli bor edi?"),
        ch("Rasmdagi ifodani amallar tartibida hisoblang, natijalarga mos harflarni yozing. Banknotning qiymati qanday ataladi?",
           ["NOMINAL", "NOMILAN", "MONINAL", "NOMINA"],
           ["$80 \\cdot 60 = 4\\,800$ (N), $4\\,800 + 2\\,389 = 7\\,189$ (O).",
            "$3\\,575 + 2\\,976 = 6\\,551$ (M), $6\\,551 - 4\\,151 = 2\\,400$ (I), $2\\,400 \\cdot 2 = 4\\,800$ (N).",
            "$9\\,390 - 7\\,189 = 2\\,201$ (A), $2\\,201 + 4\\,800 = 7\\,001$ (L).", "N O M I N A L."],
           80, "Banknotlarning qiymati qanday atalishini", fig=one(80, 2)),
        num("Kamzul uchun 8 ta 50 000 so‘mlik, 10 ta 20 000 so‘mlik va 30 ta 5 000 so‘mlik kupyura berildi. Jami necha so‘m to‘landi?", "750000",
            ["$50\\,000 \\cdot 8 = 400\\,000$.", "$20\\,000 \\cdot 10 = 200\\,000$.", "$5\\,000 \\cdot 30 = 150\\,000$.", "Jami: $750\\,000$ so‘m."],
            80, "Jami qancha pul to‘landi?"),
    ])
finish()
