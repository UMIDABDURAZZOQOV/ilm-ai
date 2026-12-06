"""Matematika 3-sinf, 2-qism: bo‘lish — kitobdagi 40-47-mavzular, 1-darsdan boshlab. PDF 5-28."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 2)
one = B.one

start("math-uz-g3-p2", 3, "Bo‘lish",
      "grade3/g3p2-ch01-bolish.json", first=1)

# 40-mavzu ------------------------------------------------------------
lesson(
    "Yig‘indini songa bo‘lish",
    figures=B.figs(5, 6, 7),
    cards=[
        card("Yig‘indini songa bo‘lish",
             "Yig‘indini biror songa bo‘lish uchun har bir qo‘shiluvchini shu songa bo‘lib, bo‘linmalarni qo‘shish mumkin.\n\n"
             "$(30 + 18) : 6 = 30 : 6 + 18 : 6 = 5 + 3 = 8$.",
             5, "har bir qo‘shiluvchini shu songa", figs=[one(5, 1)]),
        card("Ikki usul — bir javob",
             "Yig‘indini avval hisoblab, keyin bo‘lsa ham bo‘ladi: $(30 + 18) : 6 = 48 : 6 = 8$.\n\n"
             "Qaysi usul osonroq bo‘lsa, o‘shani tanlaymiz.",
             5, "(30 + 18) : 6 = 48 : 6 = 8"),
        card("Qachon qulay?",
             "Har bir qo‘shiluvchi songa bo‘linsa, birinchi usul qulay: $(28 + 56) : 7 = 4 + 8 = 12$.\n\n"
             "Qo‘shiluvchilar bo‘linmasa, avval qo‘shamiz: $(24 + 21) : 5 = 45 : 5 = 9$.",
             6, "Misollarni ikki xil usul bilan yechib ko‘ring."),
    ],
    examples=[
        ex("Rangli varaqachalar",
           "12 ta ko‘k, 18 ta sariq va 6 ta yashil varaqacha 3 ta qatorga teng tarqatildi. Har bir qatorga nechtadan varaqacha tegdi?",
           ["Aziza usuli: $(12 + 18 + 6) : 3 = 36 : 3 = 12$.", "Madina usuli: $12 : 3 + 18 : 3 + 6 : 3 = 4 + 6 + 2 = 12$.",
            "Ikkalasi ham to‘g‘ri."],
           "12 ta", 5, "Har bir qatordagi o‘quvchilar nechtadan varaqacha olgan?"),
        ex("Ingliz tili guruhlari",
           "Sinfda 14 ta qiz va 16 ta o‘g‘il bola bor. Sinf ikkita teng guruhga bo‘lindi. Har bir guruhda nechta o‘quvchi bor?",
           ["Ifoda: $(14 + 16) : 2$.", "Qulay usul: $14 : 2 + 16 : 2 = 7 + 8 = 15$."],
           "15 ta", 6, "Har bir guruhda nechtadan o‘quvchi bor?"),
    ],
    qs=[
        num("Rasmdagi zanjir bo‘yicha amallarni ketma-ket bajaring: $36 : 4 \\cdot 6 - 12 : 7 + 14 : 10 \\cdot 9$ (har bir amalni oldingi natija bilan bajaring). Oxirida qaysi son chiqadi? Akmalda 16 chiqqan edi.", "18",
            ["$36 : 4 = 9$; $9 \\cdot 6 = 54$; $54 - 12 = 42$.", "$42 : 7 = 6$; $6 + 14 = 20$; $20 : 10 = 2$; $2 \\cdot 9 = 18$.",
             "Demak, Akmal xato qilgan — to‘g‘ri javob 18."],
            5, "Akmal amallarni to‘g‘ri bajardimi?", fig=one(5, 2)),
        ch("Aziza $(12 + 18 + 6) : 3$ deb, Madina esa $12 : 3 + 18 : 3 + 6 : 3$ deb yechdi. Kim to‘g‘ri yechgan?",
           ["Ikkalasi ham", "Faqat Aziza", "Faqat Madina", "Hech kim"],
           ["Aziza: $36 : 3 = 12$.", "Madina: $4 + 6 + 2 = 12$.", "Yig‘indini songa bo‘lishning ikkala usuli ham to‘g‘ri."],
           5, "Kim to‘g‘ri yechgan?", fig=one(5, 3)),
        num("Qulay usulda hisoblang: $(28 + 56) : 7$.", "12",
            ["Ikkala qo‘shiluvchi ham 7 ga bo‘linadi.", "$28 : 7 + 56 : 7 = 4 + 8 = 12$."],
            6, "(60 + 8) : 2 (28 + 56) : 7"),
        num("Qulay usulda hisoblang: $(60 + 8) : 2$.", "34",
            ["$60 : 2 + 8 : 2 = 30 + 4 = 34$."],
            6, "(30 + 40) : 10 (60 + 8) : 2"),
        ch("Rasmdagi varaqachalarga qarang. Qaysi varaqacha ortiqcha?",
           ["Olim: $(24 + 21) : 5$", "O‘qituvchi: $(42 + 36) : 6$", "Pedagog: $(54 + 18) : 9$", "O‘qituvchi: $(30 + 12) : 6$"],
           ["Qolgan uchtasida har bir qo‘shiluvchi bo‘luvchiga bo‘linadi: $7 + 6$, $6 + 2$, $5 + 2$.",
            "$(24 + 21) : 5$ da 24 ham, 21 ham 5 ga bo‘linmaydi — avval qo‘shish kerak: $45 : 5 = 9$.",
            "Qolgan so‘zlar — o‘qituvchi kasbining nomlari, «Olim» esa boshqa so‘z."],
           6, "Bu yerda qaysi varaqacha ortiqcha ekan?", fig=one(6, 1)),
        num("Jadvalga qarang. O‘qituvchi bir kunda jami necha minut ishlaydi?", "630",
            ["$5$ h $+ 2$ h $30$ min $+ 40$ min $+ 2$ h $20$ min $= 9$ h $90$ min $= 10$ h $30$ min.",
             "$10 \\cdot 60 + 30 = 630$ min. Bu me’yordagi 8 soatdan 2 soat 30 minut ko‘p."],
            7, "Uning ish vaqtini me‘yordagi vaqt bilan solishtirib", fig=one(7, 1)),
        num("Kvadrat stol atrofida 4 kishi o‘tiradi (har bir tomonda bittadan, rasmga qarang). Shunday 9 ta stolni bir qator qilib taqashdi. Uzun stol atrofida necha kishi o‘tiradi?", "20",
            ["Uzun tomonlarda: har bir stolda yuqorida va pastda bittadan — $9 \\cdot 2 = 18$.", "Ikki chetda yana bittadan: $18 + 2 = 20$."],
            7, "Endi bu uzun stol atrofida necha kishi", fig=one(7, 2)),
        ch("Rasmdagi ifodalarni qulay usulda hisoblang va qiymatlarni kamayish tartibida qo‘ying. Qadimgi Yunonistonda arifmetika o‘qituvchisi qanday nomlangan?",
           ["KALKULATOR", "KALKULTOR", "KULKALATOR", "KALLATORKU"],
           ["KA: $50$; L: $47$; KU: $34$; LA: $32$; TO: $14$; R: $7$.", "Kamayish tartibida: KA L KU LA TO R → KALKULATOR."],
           7, "Qadimgi Yunonistonda arifmetika o‘qituvchisi", fig=one(7, 3)),
        num("Jadvalga qarang: 24 ta boshlang‘ich, 16 ta o‘rta va 8 ta katta sinf. Har bir sinfda 2 tadan ingliz tili guruhi bor. Maktabda jami nechta ingliz tili guruhi bor?", "96",
            ["Sinflar: $24 + 16 + 8 = 48$.", "Guruhlar: $48 \\cdot 2 = 96$."],
            7, "Maktabda jami nechta ingliz tili guruhi bor?", fig=one(7, 4)),
        num("Maktabda 96 ta ingliz tili guruhi bor. Bitta o‘qituvchi 8 ta guruhga dars o‘ta oladi. Nechta ingliz tili o‘qituvchisi kerak?", "12",
            ["$96 : 8 = 12$ ta o‘qituvchi.", "Qulay usul: $(80 + 16) : 8 = 10 + 2 = 12$."],
            7, "nechta ingliz tili o‘qituvchisi ishlashi kerak?"),
    ])
finish()
