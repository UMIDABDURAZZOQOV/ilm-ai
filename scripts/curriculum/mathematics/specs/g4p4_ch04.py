"""Matematika 4-sinf, 4-qism. 115-mavzu, PDF 23–25."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p4/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p4", 4, "To‘g‘ri burchakli parallelepiped",
      "grade4/g4p4-ch04-kuboid.json", first=7)

room = picture(23, "xona-interyeri", (523, 109, 846, 330))
interior = picture(23, "interyer-kodi", (116, 443, 828, 650))
prints = picture(23, "buyumlar-va-izlar", (116, 793, 835, 943))
square = picture(23, "kvadrat", (626, 1019, 707, 1100))
cube = picture(23, "kub", (716, 1012, 829, 1126))
cube_net = picture(24, "kub-yoyilmasi", (117, 341, 382, 462))
cuboid_net = picture(24, "kuboid-yoyilmasi", (447, 331, 721, 476))
grid = picture(24, "katakli-kub-yoyilmasi", (475, 619, 794, 871))
faces = picture(24, "kuboid-yoqlari", (614, 922, 803, 1061))
painters = picture(25, "boyoqchilar-jadvali", (171, 443, 794, 595))
net_quote = "Yoyilmaning yuzi shaklning to‘la sirti yuziga teng."
lesson(
    "To‘g‘ri burchakli parallelepiped (kuboid)",
    figures=[room, interior, prints, square, cube, cube_net, cuboid_net, grid, faces, painters],
    cards=[
        card("Kubning yoqlari", "Kubning 6 ta yog‘i kvadrat. Uning 12 ta qirrasi va 8 ta uchi bor.",
             23, "Matndagi xatoni toping.", figs=[square["id"], cube["id"], room["id"]]),
        card("Yoyilma", "Yoyilma — hajmli shaklning tekislikka ochilgan barcha yoqlari. Uning yuzi shaklning to‘la sirti yuziga teng.",
             24, net_quote, figs=[cube_net["id"], cuboid_net["id"], grid["id"]]),
    ],
    examples=[
        ex("Kulrang devorlar", "Xonaning uzun devori 5,4 m, balandligi 2,8 m. Bir uzun devor va ikkinchisining uchdan biri kulrangga bo‘yaldi. Kulrang yuza qancha?",
           [r"Bitta devorning yuzi $5{,}4\times2{,}8=15{,}12$ m².",
            r"Ikkinchining uchdan biri $15{,}12\div3=5{,}04$ m². Jami $15{,}12+5{,}04=20{,}16$ m²."],
           "20,16 m²", 25, "Kulrang bo‘yoq bilan bo‘yalgan devorlar yuzini toping."),
    ],
    qs=[
        ch("Kodni yeching. Ifodalarning natijalariga mos harflarni pastki qatordagi sonlar tartibida o‘qing. Qaysi so‘z chiqadi?",
           ["INTERYER", "INTERER", "INTREYER"],
           [r"I 100, N 1 800, T 360, E 2 000, R 34, Y 4 800. Qator I, N, T, E, R, Y, E, R."],
           23, "Binoning ichki ko‘rinishi nima deb atalishini toping.", fig=interior["id"]),
        ch("Oltita yashil kvadrat iz qaysi buyumdan tushgan?", ["Harfli kub", "G‘isht", "Kitob"],
           ["Kubning oltita yog‘i bir xil kvadrat. G‘isht va kitobning yoqlari bir xil kvadrat emas."],
           23, "Bu izlar qaysi buyumga tegishli?", fig=prints["id"]),
        ch("Kub haqidagi to‘g‘ri javobni tanlang.", ["12 qirra, 6 yoq, 8 uch", "6 qirra, 4 yoq, 8 uch", "8 qirra, 6 yoq, 12 uch"],
           ["Kubning 6 ta kvadrat yog‘i, 12 ta qirrasi va 8 ta uchi bor."],
           23, "Matndagi xatoni toping.", fig=cube["id"]),
        num("Katakli yoyilmadagi bitta kvadratning yuzi nechta katak?", "16",
            [r"Har tomonda 4 tadan katak bor. $4\times4=16$."], 24, "kubning bitta yog‘i yuzini", fig=grid["id"]),
        num("Katakli yoyilmadagi kubning to‘la sirti nechta katak?", "96",
            [r"Bitta yoq 16 katak. Olti yoq $6\times16=96$ katak."], 24, "kubning to‘la sirti yuzini", fig=grid["id"]),
        num("Ko‘k yoqning bo‘yi 7 dm, eni 3 dm. Uning yuzi necha kvadrat detsimetr?", "21",
            [r"$7\times3=21$ dm²."], 24, "Ko‘k yog‘ining bo‘yi 7 dm, eni 3 dm.", fig=faces["id"]),
        num("Yashil yoqning bo‘yi 7 dm, eni 2 dm. Uning yuzi necha kvadrat detsimetr?", "14",
            [r"$7\times2=14$ dm²."], 24, "Yashil yog‘ining bo‘yi 7 dm, eni 2 dm.", fig=faces["id"]),
        ch("Ko‘k yoq 7 dm ga 3 dm, yashil yoq 7 dm ga 2 dm. Qizil yoqning o‘lchamlari qaysi?",
           ["3 dm va 2 dm", "7 dm va 3 dm", "7 dm va 2 dm"],
           ["Qizil yoqning bir tomoni ko‘k yoqning eniga, ikkinchisi yashil yoqning eniga teng."],
           24, "Har bir qizil yog‘ining eni va bo‘yini topa olasizmi?", fig=faces["id"]),
        num("Jadvaldagi ikki bo‘yoqchi 432 m² devorni necha soatda bo‘yaydi?", "9",
            [r"Ikkinchisi soatiga $28\div7\times5=20$ m². Ikkalasi soatiga $28+20=48$ m².",
             r"$432\div48=9$ soat."], 25, "barcha devorlarni qancha vaqtda bo‘yaydi?", fig=painters["id"]),
        num("Birinchi qavatda 2 ta xonadon bor. Keyingi har qavatda 6 tadan. 65-xonadon nechanchi qavatda?", "12",
            [r"11-qavatgacha $2+10\times6=62$ ta xonadon bor.", "63–68-xonadonlar 12-qavatda."],
            25, "65-xonadon nechanchi qavatda joylashgan?"),
    ],
)

raise SystemExit(finish())
