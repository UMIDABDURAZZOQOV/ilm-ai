"""Matematika 4-sinf, 4-qism. 121-mavzu, PDF 41–43."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p4/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p4", 7, "Doira va shar", "grade4/g4p4-ch07-doira-va-shar.json", first=13)
aquarium = picture(41, "akvarium", (506, 107, 827, 288))
shapes = picture(41, "yassi-shakllar", (187, 390, 739, 482))
groups = picture(41, "doira-va-sharga-oxshash-buyumlar", (145, 617, 819, 782))
circle = picture(41, "radius-va-diametr", (632, 878, 810, 1081))
thread = picture(42, "ipdagi-doira", (643, 127, 758, 416))
rotation = picture(42, "doira-va-shar", (187, 719, 616, 876))
grid = picture(42, "katakli-doira-va-shar", (447, 949, 773, 1106))
bowl = picture(43, "dumaloq-akvarium", (685, 140, 819, 276))
tanks = picture(43, "akvariumlar-jadvali", (567, 369, 819, 556))
fish = picture(43, "baliqlar-kodi", (135, 640, 827, 929))

diameter_quote = "CB diametr ikkita radiusdan iborat."
rule_quote = "Doiraning o‘z diametri atrofida aylanishidan hosil bo‘lgan geometrik shakl shar deb ataladi."
group_quote = "Bu obyektlarni ikki guruhga ajrating."
fish_quote = "Dumaloq akvariumga qaysi baliqlarni solish mumkin?"
tank_quote = "qatorlardagi suv sathi har bir qator yonidagi raqamga mos kelsin."

lesson(
    "Doira va shar",
    figures=[aquarium, shapes, groups, circle, thread, rotation, grid, bowl, tanks, fish],
    cards=[
        card("Markaz, radius va diametr",
             "Radius markazdan aylanagacha boradi. Diametr markazdan o‘tadi va ikkita radiusdan iborat.",
             41, diameter_quote, figs=[circle["id"], shapes["id"]]),
        card("Shar", "Doira diametri atrofida aylansa, shar hosil bo‘ladi. Sharning ham markazi va radiusi bor.",
             42, rule_quote, figs=[thread["id"], rotation["id"], grid["id"]]),
        card("Doira va sharga o‘xshash buyumlar",
             "Likopchaning yuzi doiraga o‘xshaydi. Globus esa sharga o‘xshaydi.",
             41, group_quote, figs=[groups["id"], aquarium["id"]]),
    ],
    examples=[
        ex("Baliqlar uchun suv", "Uchta baliqning uzunligi 3 cm, 4 cm va 2 cm. Har 1 cm uchun 3 litr suv kerak. 25 litr yetadimi?",
           [r"Jami uzunlik $3+4+2=9$ cm.", r"$9\times3=27$ litr. 25 litr kamlik qiladi."],
           "27 litr kerak", 43, "uzunligi 1 cm bo‘lgan bitta baliqchaga 3 litr suv kerak bo‘ladi."),
    ],
    qs=[
        ch("Rasmdagi ko‘pburchaklarning perimetrini topish uchun nima kerak?",
           ["Tomonlarining uzunligi", "Har birining radiusi", "Har birining yuzi"],
           "Perimetrni topish uchun barcha tomonlar uzunligini qo‘shing.",
           41, "Bu yerdagi shakllardan qaysilarining perimetrini topa olasiz?", fig=shapes["id"]),
        ch("Qaysi guruhdagi buyumlar sharga o‘xshaydi?",
           ["Globus, koptok, tarvuz", "Tanga, quymoq, likopcha", "Obi non, tanga, koptok"],
           "Globus, koptok va tarvuz dumaloq hajmli buyumlardir.", 41, group_quote, fig=groups["id"]),
        ch(r"Chizmada $CB$ kesma qanday nomlanadi?",
           ["Diametr", "Radius", "Aylana"],
           r"$CB$ aylanadagi ikki nuqtani tutashtiradi va $O$ markazdan o‘tadi.",
           41, diameter_quote, fig=circle["id"]),
        num("Akvariumga 20 litr suv sig‘adi. Akmal 2 litrdan uch marta suv quydi. Qolgan suvni 250 ml li idishda necha marta olib keladi?", 56,
            [r"$20-3\times2=14$ litr suv qoldi.", r"$14000\div250=56$."],
            43, "Dumaloq akvariumga 20 I suv sig‘adi.", fig=bowl["id"]),
        num("Jadvaldagi ustun va qator yig‘indilariga qarang. Yuqori chap idishdagi suvni oltidan bir litr ulushlarda sanang. Nechta ulush bor?", 3,
            [r"O‘ng idishdagi $\frac{2}{6}$ litr pastki qatorga tushadi.",
             r"Pastki keng idishda $\frac{10}{6}-\frac{2}{6}=\frac{8}{6}$ litr, ya’ni har ustunda $\frac{4}{6}$ litr bor.",
             r"Yuqori chap idishda $\frac{7}{6}-\frac{4}{6}=\frac{3}{6}$ litr bo‘ladi."],
            43, tank_quote, fig=tanks["id"]),
        num("Yuqori o‘rta idishdagi suvni oltidan bir litr ulushlarda sanang. Nechta ulush bor?", 5,
            [r"Pastki keng idish o‘rta ustunga $\frac{4}{6}$ litr suv beradi.",
             r"O‘rta ustunda jami $\frac{9}{6}$ litr. $9-4=5$ ta ulush qoladi."],
            43, tank_quote, fig=tanks["id"]),
        ch("Har bir misolni yeching. Baliqlar tagidagi sonlar o‘rniga mos harflarni qo‘ying. Chapdan o‘ngga qanday nomlar chiqadi?",
           ["DANIO, NEON, GUPPI", "NEON, DANIO, GUPPI", "DANIO, GUPPI, NEON"],
           ["Chapda 312 D, 217 A, 254 N, 487 I, 200 O. Bu DANIO.",
            "O‘rtada 254 N, 866 E, 200 O, 254 N. Bu NEON.",
            "O‘ngda 631 G, 300 U, 635 P, 635 P, 487 I. Bu GUPPI."],
           43, fish_quote, fig=fish["id"]),
    ],
)
raise SystemExit(finish())
