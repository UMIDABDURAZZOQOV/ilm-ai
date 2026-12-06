"""Matematika 3-sinf, 3-qism: doira va aylana, ulushlar — kitobdagi 89-95-mavzular va yakuniy dars. PDF 65-86."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 3)
one = B.one

start("math-uz-g3-p3", 4, "Doira, aylana va ulushlar",
      "grade3/g3p3-ch04-doira-ulushlar.json", first=22)




# 89-mavzu ------------------------------------------------------------
lesson(
    "Doira va aylana",
    figures=B.figs(65, 66, 67),
    cards=[
        card("Aylana va doira",
             "Aylana bir nuqta atrofida yasaladi. Bu nuqta aylananing markazi deyiladi.\n\n"
             "Aylana — doiraning chegarasi, doira esa aylana va uning ichki sohasi. Halqa aylanaga, patnis va non doiraga o‘xshaydi.",
             65, "aylana - bu doiraning chegarasi", figs=[one(65, 2), one(65, 1)]),
        card("Radius va diametr",
             "Aylana markazini uning istalgan nuqtasi bilan tutashtiruvchi kesma — radius. Markazdan o‘tib, aylananing ikki nuqtasini tutashtiruvchi kesma — diametr.\n\n"
             "Diametr ikki radiusga teng: $d = r \\cdot 2$, $r = d : 2$. Bitta aylananing barcha radiuslari teng.",
             65, "Aylananing markazi bilan uning istalgan nuqtasini", figs=[one(65, 3), one(66, 1)]),
    ],
    examples=[
        ex("Daraxtli yo‘lak",
           "Bo‘lishni bajaring: X $1325 : 5$, I $3780 : 12$, N $4080 : 2$, O $6186 : 6$, Y $3192 : 7$, B $8940 : 10$, O $5588 : 11$. Uch xonali javoblarni o‘sish tartibida joylashtiring.",
           ["X 265, I 315, Y 456, O 508, B 894 — uch xonali, o‘sish tartibida: X-I-Y-O-B.",
            "Qolganlari to‘rt xonali: O 1031, N 2040 — ular ham o‘sish tartibida so‘z oxiriga qo‘shiladi.",
            "So‘z: XIYOBON — bir yoki ikki tomoniga daraxt ekilgan yo‘lak."],
           "XIYOBON", 66, "Uch xonali javoblarni o‘sish tartibida joylashtiring"),
        ex("Arg‘imchoq",
           "To‘rt bola arg‘imchoq uchdi: har gal uch kishi uchib, bittasi qarab turdi. Jasur hammadan ko‘p — 10 marta, Aziza hammadan kam — 7 marta uchdi. Madina va Akmal necha martadan uchgan?",
           ["Har gal 3 kishi uchadi, demak jami uchishlar soni 3 ga bo‘linadi.",
            "Madina va Akmal 7 dan ko‘p, 10 dan kam: 8 yoki 9 marta. $10 + 7 + 8 + 8 = 33$ — 3 ga bo‘linadi; 34 va 35 bo‘linmaydi.",
            "Demak, 11 marta uchilgan: Madina 8, Akmal 8 marta."],
           "Jasur 10, Madina 8, Akmal 8, Aziza 7", 67, "har bir bola necha martadan"),
    ],
    qs=[
        num("Yumaloq maydonchaning diametri 40 m 6 dm. Uning radiusi necha detsimetr?", "203",
            ["40 m 6 dm $= 406$ dm.", "Radius diametrning yarmi: $406 : 2 = 203$ dm $= 20$ m 3 dm."],
            66, "Yumaloq maydonchaning diametri 40 m 6 dm", fig=one(66, 2)),
        num("78 ta chinor, qayrag‘och undan 18 ta ko‘p, akatsiya qayrag‘ochdan 3 marta kam keltirildi. Jami nechta ko‘chat?", "206",
            ["Qayrag‘och: $78 + 18 = 96$ ta.", "Akatsiya: $96 : 3 = 32$ ta.", "$78 + 96 + 32 = 206$ ta."],
            66, "Hammasi bo‘lib nechta ko‘chat olib kelingan?", fig=one(66, 3)),
        num("Hisoblang: $100000 \\cdot 293$.", "29300000",
            ["100 000 ga ko‘paytirish — songa beshta nol yozish.", "$293 \\cdot 100000 = 29300000$."],
            67, "Doira va aylana 7. Hisoblang"),
        num("Kvadrat gulpushtining tomoni $a = 1$ m 8 dm. Uning yuzi necha dm²?", "324",
            ["1 m 8 dm $= 18$ dm.", "$18 \\cdot 18 = 324$ dm²."],
            67, "Har bir gulpushtining yuzini toping"),
        num("Gulpushtining yuzi 324 dm² $= 32400$ cm². Bitta gulga $b = 9$ cm² yer kerak. Gulpushtiga nechta gul ekiladi?", "3600",
            ["324 dm² $= 32400$ cm² (1 dm² $= 100$ cm²).", "$32400 : 9 = 3600$ ta gul."],
            67, "Bitta bunday gulpushtiga"),
        num("Bog‘da $n = 12$ ta yumaloq va undan 2 marta ko‘p kvadrat gulpushti bor. Jami nechta gulpushti?", "36",
            ["Kvadrat: $12 \\cdot 2 = 24$ ta.", "$12 + 24 = 36$ ta."],
            67, "Bog‘da jami nechta gulpushti bor?"),
        num("36 ta gulpushtining har biriga 3600 tadan gul ketadi. Jami nechta gul ko‘chati kerak?", "129600",
            ["$36 \\cdot 3600$.", "$36 \\cdot 36 = 1296$, ikki nol qo‘shamiz: $129600$."],
            67, "jami nechta gul ko‘chati olib kelish kerak"),
        num("570 240 soni 2, 3, 4, 5, 6, 7, 9 va 11 sonlaridan qaysi biriga bo‘linmaydi?", "7",
            ["Raqamlar yig‘indisi 18 — 2, 3, 6, 9 ga bo‘linadi; 0 bilan tugaydi — 5 ga; 40 — 4 ga; $570240 : 11 = 51840$.",
             "$570240 : 7 = 81462$ (qoldiq 6) — 7 ga bo‘linmaydi."],
            67, "570240 soni 2, 3, 4, 5, 6, 7, 9 va 11"),
        ch("Qaysi doiraning diametri eng katta: OA = 7 dm 3 cm, OB = 72 cm (radiuslar), CD = 156 cm (diametr), OM = 740 mm (radius)?",
           ["CD = 156 cm bo‘lgan doira", "OA = 7 dm 3 cm bo‘lgan doira", "OM = 740 mm bo‘lgan doira", "OB = 72 cm bo‘lgan doira"],
           ["Diametrlar: $73 \\cdot 2 = 146$ cm, $72 \\cdot 2 = 144$ cm, $156$ cm, $74 \\cdot 2 = 148$ cm.", "Eng kattasi — 156 cm."],
           67, "Qaysi doiraning diametri eng katta?", fig=one(67, 1)),
        ch("Aylananing markazidan o‘tib, uning ikki nuqtasini tutashtiruvchi kesma qanday ataladi?",
           ["Diametr", "Radius", "Markaz", "Doira"],
           ["Radius markazni aylananing bitta nuqtasi bilan tutashtiradi.", "Markazdan o‘tib, ikki nuqtani tutashtiruvchi kesma — diametr (rasmdagi BC)."],
           65, "Aylananing markazidan o‘tib, uning ikkita nuqtasini", fig=one(65, 3)),
    ],
)
finish()
