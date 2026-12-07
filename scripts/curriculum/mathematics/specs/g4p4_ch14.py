"""Matematika 4-sinf, 4-qism. 134-mavzu va yakuniy dars, PDF 81–84."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def pictures(*regions):
    result = []
    for page, name, pixels in regions:
        box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
        result.append(pic(f"matematika-4-p4/p{page:03d}-{name}.webp", page, box, raw=True))
    return result


start("math-uz-g4-p4", 14, "Burchaklarga doir masalalar va yakuniy dars",
      "grade4/g4p4-ch14-burchaklar-yakuniy-dars.json", first=27)
figures = pictures(
    (81, "tog-sayohati", (509, 105, 835, 292)),
    (81, "sayohat-sonli-nuri", (135, 344, 827, 501)),
    (81, "uchta-uchburchak", (110, 645, 825, 840)),
    (82, "katakli-uchburchak-va-tortburchak", (431, 405, 785, 589)),
)
photo, number_line, triangles, grid = [f["id"] for f in figures]
coord_quote = "Sonli nurda tasvirlangan obyektlarning koordinatalarini toping."
angle_quote = "Gradus o‘lchovi quyidagicha bo‘lgan burchaklarni yasang"
lesson(
    "Burchaklarga doir masalalar",
    figures=figures,
    cards=[
        card("Sonli nurdagi joy", "Buyum ostidagi qora nuqtaga qarang. Uning sonli nurdagi o‘rni buyumning koordinatasi bo‘ladi.",
             81, coord_quote, figs=[number_line, photo]),
        card("To‘g‘ri burchak", r"Bir tomon tik, ikkinchisi yotiq bo‘lsa, ular orasida $90^\circ$ li to‘g‘ri burchak hosil bo‘ladi.",
             82, "Uchburchakdagi С burchak - to‘g‘ri burchak.", figs=[triangles, grid]),
    ],
    examples=[
        ex("Ta’til rejasi", "Ta’til 17-iyulda boshlanadi va 21 kun davom etadi. 4 kun ta’mirga, 3 kun qarindoshlar bilan, 10 kun dala hovlida o‘tadi. Qarindoshlarni yo‘qlash dala hovlisidan oldin. Eng kech qachon borish mumkin?",
           ["Ta’tilning so‘nggi kuni 6-avgust.", "Dala hovlisida 10 kun qolish uchun 28-iyulda yo‘lga chiqish kerak.",
            "Qarindoshlarni 25, 26 va 27-iyulda yo‘qlash mumkin. Ta’mirni bungacha tugatish mumkin."],
           "25-iyul", 82, "eng kech sanani ayting."),
    ],
    qs=[
        num("Sonli nurda chodirning koordinatasi nima?", 14, "Chodir ostidagi nuqta 14 ga to‘g‘ri keladi.", 81, coord_quote, fig=number_line),
        num("Sonli nurda mashinaning koordinatasi nima?", "63/2",
            [r"Nuqta 28 va 35 ning o‘rtasida.", r"$28+\frac72=31\frac12$."], 81, coord_quote, fig=number_line),
        num("Sonli nurda gulxanning koordinatasi nima?", "147/2",
            [r"Nuqta 70 va 77 ning o‘rtasida.", r"$70+\frac72=73\frac12$."], 81, coord_quote, fig=number_line),
        ch("O‘rta uchburchakning qaysi uchida to‘g‘ri burchak bor?",
           ["R", "S", "P"], "R uchida tik va yotiq tomonlar tutashadi.",
           81, "Ushbu uchburchaklardagi barcha burchaklarning gradus o‘lchovlarini aniqlang.", fig=triangles),
        num(r"Yoyiq burchakning $\frac56$ qismi necha gradus?", 150, r"$180\div6\times5=150$.", 81, angle_quote),
        num(r"To‘g‘ri burchakning $\frac15$ qismi necha gradus?", 18, r"$90\div5=18$.", 81, angle_quote),
        ch(r"$1<y<8$ tengsizlikka mos butun sonlarni tanlang.",
           ["2, 3, 4, 5, 6, 7", "1, 2, 3, 4, 5, 6, 7", "2, 3, 4, 5, 6, 7, 8"],
           "1 va 8 chegaralari yechimga kirmaydi.",
           82, "Tengsizliklarning yechimini sonli nurda ko‘rsating."),
        ch("Birinchi poyezd 05:45 da keldi. Poyezdlar har 2 soat 40 minutda keladi. Keyingisi qachon keladi?",
           ["08:25", "07:25", "08:45"], "05:45 ga 2 soat qo‘shilsa, 07:45 bo‘ladi. Yana 40 minut qo‘shilsa, 08:25 bo‘ladi.",
           82, "Keyingi poyezd soat nechada keladi?"),
    ],
)

figures = pictures(
    (83, "nature-kodi", (89, 288, 809, 441)),
    (83, "katakli-togri-burchakli-uchburchak", (497, 629, 817, 816)),
    (84, "oltita-taqqoslash", (114, 212, 680, 311)),
    (84, "hovli-rejasi", (68, 546, 790, 1076)),
)
angles, triangle, compare, plan = [f["id"] for f in figures]
compare_quote = "6700 kg □ 63 t 6000 kg □ 60 q"
lesson(
    "Yakuniy dars: burchak va kattaliklar",
    figures=figures,
    cards=[
        card("Uchburchak burchaklari", r"Uchburchakning uchta ichki burchagi yig‘indisi $180^\circ$.",
             83, "uchburchakning barcha burchaklari yig‘indisi har doim 180° ga teng bo‘ladi.", fig=triangle),
        card("Reja masshtabi", "Hovli rejasidagi 1 cm haqiqiy hovlida 1 metrga mos keladi.",
             84, "Chizmadagi bir santimetr real hayotdagi bir metrga to‘g‘ri keladi", fig=plan),
    ],
    examples=[
        ex("Kilometr va metr", "20 km 700 m ni 20 700 m bilan taqqoslang.",
           [r"20 km = 20 000 m.", r"$20000+700=20700$ m. Ikkala uzunlik teng."],
           "Teng", 84, "20 km 700 m □ 20700 m", fig=compare),
    ],
    qs=[
        ch("Burchak harflarini kichigidan kattasiga qarab yozing. Qanday so‘z chiqadi?",
           ["NATURE", "NAUTRE", "NATUER"],
           "N eng kichik, keyin A keladi. T to‘g‘ri burchak. U va R o‘tmas, R kattaroq. E yoyiq burchak.",
           83, "burchaklar gradus o‘lchovlarining o‘sishi tartibida joylashtiring.", fig=angles),
        num("Katakli chizmadagi uchburchakda nechta to‘g‘ri burchak bor?", 1,
            "Chap pastki uchda tik va yotiq tomonlar kesishadi. U yerda bitta to‘g‘ri burchak hosil bo‘lgan.",
            83, "Uchburchakdagi barcha burchaklarning gradus o‘lchovlarini toping.", fig=triangle),
        num("Uchburchakning uchta ichki burchagi yig‘indisi necha gradus?", 180,
            r"Ularni yonma-yon qo‘ysangiz, bitta yoyiq burchak hosil qiladi. Yig‘indi $180^\circ$.",
            83, "Ularning yig‘indisini hisoblang.", fig=triangle),
        ch(r"$70^\circ$ li burchakning turi qanday?", ["O‘tkir", "To‘g‘ri", "O‘tmas"],
           r"$70^\circ$ $90^\circ$ dan kichik.", 83, "Daftaringizda 70° li burchak yasang."),
        num("6 tonna 9 sentner necha kilogramm?", 6900,
            r"6 tonna = 6 000 kg. 9 sentner = 900 kg. $6000+900=6900$.", 84, compare_quote, fig=compare),
        ch("6 000 kg va 60 sentner orasiga qaysi belgini qo‘yasiz?",
           ["$=$", "$<$", "$>$"], r"$60\times100=6000$ kg. Massalar teng.", 84, compare_quote, fig=compare),
        num("100 dm necha metr?", 10, r"$100\div10=10$ m.", 84, "20 km 700 m □ 20700 m 1000 m", fig=compare),
    ],
)
raise SystemExit(finish())
