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
# 41-mavzu ------------------------------------------------------------
lesson(
    "Ikki xonali sonni bir xonali songa bo‘lish",
    figures=B.figs(8, 9, 10),
    cards=[
        card("Bo‘linuvchini qulay sonlarga ajratamiz",
             "Bo‘linuvchini bo‘lish qulay bo‘lgan sonlar yig‘indisi yoki ayirmasi ko‘rinishiga keltirish mumkin.\n\n"
             "$68 : 2 = (60 + 8) : 2 = 30 + 4 = 34$.",
             8, "Bo‘linuvchini bo‘lish qulay bo‘lgan sonlar yig‘indisi", figs=[one(8, 1)]),
        card("Yig‘indi yoki ayirma",
             "Bir sonni ikki xil yo‘l bilan ajratsa bo‘ladi:\n\n"
             "$168 : 6 = (120 + 48) : 6 = 20 + 8 = 28$;\n\n"
             "$168 : 6 = (180 - 12) : 6 = 30 - 2 = 28$.",
             8, "168 : 6 = (180 - 12) : 6 = 180 : 6 - 12 : 6"),
    ],
    examples=[
        ex("Ayirma orqali",
           "Hisoblang: $145 : 5$.",
           ["$145 = 150 - 5$.", "$(150 - 5) : 5 = 150 : 5 - 5 : 5 = 30 - 1 = 29$."],
           "29", 8, "d) 145 : 5 = (150 - 5) : 5"),
        ex("Termometrlar",
           "135 ta termometr bir xil qutilarga solindi: I bo‘limga 2 quti, II bo‘limga 3 quti, III bo‘limga 4 quti. Har bir qutida nechta termometr bor?",
           ["Jami qutilar: $2 + 3 + 4 = 9$.", "$135 : 9 = (90 + 45) : 9 = 10 + 5 = 15$."],
           "15 ta", 9, "Har bir qutida nechtadan termometr bor?"),
    ],
    qs=[
        ch("Rasmga qarang: 6 qatorda 42 quti, 3 qatorda 18 quti, 5 qatorda 75 quti. Qaysi qator boshqalaridan ajralib turadi?",
           ["5 qatorda 75 quti: har qatorda 15 ta — ikki xonali son", "6 qatorda 42 quti: har qatorda 7 ta", "3 qatorda 18 quti: har qatorda 6 ta", "Hammasi bir xil"],
           ["$42 : 6 = 7$; $18 : 3 = 6$; $75 : 5 = 15$.", "Faqat uchinchi qatorda bo‘linma ikki xonali."],
           8, "Qaysi qator boshqalaridan ajralib turibdi?", fig=one(8, 2)),
        num("Yig‘indi ko‘rinishiga keltirib hisoblang: $78 : 3$.", "26",
            ["$78 = 60 + 18$.", "$60 : 3 + 18 : 3 = 20 + 6 = 26$."],
            8, "b) 78 : 3 = (60 + 18) : 3"),
        num("Ayirma ko‘rinishiga keltirib hisoblang: $126 : 7$.", "18",
            ["$126 = 140 - 14$.", "$140 : 7 - 14 : 7 = 20 - 2 = 18$."],
            8, "e) 126 : 7 = (140 - 14) : 7"),
        num("84 metrlik dokani qirqib, 6 metrlik bintlar tayyorlandi. Bitta dokadan nechta bint chiqadi?", "14",
            ["$84 : 6 = (60 + 24) : 6$.", "$10 + 4 = 14$ ta bint."],
            9, "Bitta dokadan nechta bint chiqar ekan?"),
        num("Tenglamani yeching: $749 : y = 7$.", "107",
            ["Noma’lum bo‘luvchi $=$ bo‘linuvchi $:$ bo‘linma.", "$y = 749 : 7 = (700 + 49) : 7 = 100 + 7 = 107$."],
            9, "Tenglamalarni yeching. Javobini tekshiring."),
        ch("Rasmdagi ifodalarni hisoblang va natijalarni jadvaldagi sonlar o‘rniga qo‘ying. Dori tayyorlovchi mutaxassis qanday ataladi?",
           ["FARMATSEVT", "FARMASEVT", "FERMATSAVT", "FARMATSERT"],
           ["F: $5\\,600 : 80 + 830 = 900$; A: $70 \\cdot 9 + 195 = 825$; R: $600 : 2 + 127 = 427$; M: $57 \\cdot 8 + 229 = 685$.",
            "T: $8\\,000 : 8 - 210 = 790$; S: $69 \\cdot 8 - 128 = 424$; E: $25 \\cdot 8 - 163 = 37$; V: $1\\,800 : 3 - 144 = 456$.",
            "900 825 427 685 825 790 424 37 456 790 → FARMATSEVT."],
           9, "Dori tayyorlovchi mutaxassisni nima deb atash", fig=one(9, 2)),
        num("Rasmdagi chap chizma bo‘yicha ifoda tuzib hisoblang: $((147 - 93) + (163 - 139)) : (24 : 8)$.", "26",
            ["$147 - 93 = 54$; $163 - 139 = 24$; $54 + 24 = 78$.", "$24 : 8 = 3$.", "$78 : 3 = (60 + 18) : 3 = 20 + 6 = 26$."],
            10, "Har bir chizma uchun ifoda tuzib, uni yeching.", fig=one(10, 2)),
        num("Rasmdagi o‘ng chizma bo‘yicha ifoda tuzib hisoblang: $720 : (38 \\cdot 9 - 47 \\cdot 6)$.", "12",
            ["$38 \\cdot 9 = 342$; $47 \\cdot 6 = 282$; $342 - 282 = 60$.", "$720 : 60 = 12$."],
            10, "Har bir chizma uchun ifoda tuzib, uni yeching.", fig=one(10, 2)),
        num("Havoni tozalash apparati minut mili 3 bilan 4 o‘rtasida yoki 8 bilan 9 o‘rtasida turganida ishlaydi (rasmga qarang). Apparat bir sutkada necha soat ishlaydi?", "4",
            ["Minut mili 3 dan 4 gacha 5 minutda, 8 dan 9 gacha yana 5 minutda o‘tadi: har soatda $5 + 5 = 10$ minut.",
             "Sutkada: $24 \\cdot 10 = 240$ minut.", "$240 : 60 = 4$ soat."],
            10, "Bu apparat bir sutkada necha soat ishlaydi?", fig=one(10, 3)),
        num("Bemorga kuniga 4 ta dori ichish buyurildi. Bir idishda 80 ta, ikkinchisida undan 56 ta kam dori bor. Bemor dorilarni necha kun ichadi?", "26",
            ["Ikkinchi idishda: $80 - 56 = 24$ ta.", "Jami: $80 + 24 = 104$ ta.", "$104 : 4 = (80 + 24) : 4 = 20 + 6 = 26$ kun."],
            10, "Bemor bu dorilarni necha kun ichadi?"),
    ])
finish()
