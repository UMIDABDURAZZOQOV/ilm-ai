"""Matematika 4-sinf, 4-qism. 127–128-mavzular, PDF 61–66."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def pictures(*regions):
    result = []
    for page, name, pixels in regions:
        box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
        result.append(pic(f"matematika-4-p4/p{page:03d}-{name}.webp", page, box,
                          raw=name != "katakdagi-nuqtalar-va-barg"))
    return result


start("math-uz-g4-p4", 11, "Burchaklarni taqqoslash va gradus", "grade4/g4p4-ch11-burchak-va-gradus.json", first=20)
figures = pictures(
    (61, "nihol", (512, 110, 838, 296)),
    (61, "soat-ulushlari", (126, 389, 826, 632)),
    (61, "barg-burchaklari", (538, 691, 811, 881)),
    (61, "ikki-sektor", (695, 925, 835, 1116)),
    (62, "burchaklarni-ustma-ust-qoyish", (612, 119, 798, 401)),
    (62, "burchak-harflari", (90, 574, 670, 725)),
    (62, "zarang-barglari", (677, 645, 830, 782)),
    (62, "katakdagi-nuqtalar-va-barg", (540, 805, 842, 1116)),
    (63, "pavlovniya-kodi", (112, 757, 816, 972)),
)
plant, clocks, leaves, sectors, overlay, angle_code, maple, points, tree_code = [f["id"] for f in figures]
clock_quote = "Ular soatning qanday ulushini ko‘rsatyapti?"
lesson(
    "Burchaklarni taqqoslash",
    figures=figures,
    cards=[
        card("Burchaklarni ustma-ust qo‘yish", "Burchaklarning uchlarini va bir tomonini ustma-ust qo‘ying. Ikkinchi tomonlari ham ustma-ust tushsa, burchaklar teng.",
             62, "ustma-ust tushsa, bu burchaklar teng bo‘ladi.", figs=[overlay, sectors]),
        card("Kichik burchak", "Bir burchakning ikkinchi tomoni boshqasining ichida qolsa, ichkaridagi burchak kichik bo‘ladi.",
             62, "ichiga tushib qolgan burchak kichik bo‘ladi.", figs=[leaves, plant, points, maple]),
    ],
    examples=[
        ex("Bog‘dagi daraxtlar", "Olma daraxtlari olchadan 3 marta, nok daraxtlari olchadan 4 marta ko‘p. Jami 80, 81 yoki 78 ta daraxt bor. Qaysi son to‘g‘ri?",
           [r"Olcha 1 ulush, olma 3 ulush va nok 4 ulush. Jami $1+3+4=8$ ulush.",
            r"Faqat 80 soni 8 ga qoldiqsiz bo‘linadi. $80\div8=10$.",
            "10 ta olcha, 30 ta olma va 40 ta nok bor."],
           "80 ta", 63, "Bog‘dagi olma daraxtlari olcha daraxtlaridan 3 marta ko‘p"),
    ],
    qs=[
        num("Yuqori qatordagi chapdan uchinchi soat nechta minutni ko‘rsatgan?", 15,
            "Bo‘yalgan qism 12 dan 3 gacha. Har oraliq 5 minut, jami 15 minut.", 61, clock_quote, fig=clocks),
        num("Yuqori qatordagi chapdan to‘rtinchi soatda bir soatning qanday qismi bo‘yalgan? Kasrni yozing.", "1/3",
            [r"Bo‘yalgan qism 20 minut.", r"$\frac{20}{60}=\frac13$."], 61, clock_quote, fig=clocks),
        ch("Rasmda qaysi bargning uchidagi burchak kengroq?",
           ["O‘ngdagi bargniki", "Chapdagi bargniki", "Ikkalasi teng"],
           "O‘ngdagi bargning uchida qora chiziqlar oralig‘i kengroq.",
           61, "Qaysi bargning uchidagi burchak kengroq?", fig=leaves),
        ch("Burchaklar harflarini kichigidan kattasiga qarab yozing. Qaysi so‘z chiqadi?",
           ["MAPLE", "MALPE", "AMPLE"], "Eng kichigi M. Keyin A, P, L va E keladi.",
           62, "Harflarni burchaklar kattaliklarining o‘sishi tartibida joylashtiring.", fig=angle_code),
        num("5 338 soniga 8 va 45 sonlari ko‘paytmasini qo‘shing.", 5698,
            [r"$8\times45=360$.", r"$5338+360=5698$."], 63, "5338 soni bilan 8 va 45 sonlari ko‘paytmasining yig‘indisi."),
        num("Bir qatorda 27 ta daraxt bor. Archa chap chetda, qarag‘ay o‘rtada. Ularning orasida nechta daraxt bor?", 12,
            [r"Qarag‘ayning har ikki tomonida $(27-1)\div2=13$ ta daraxt bor.",
             r"Chap tomondagi 13 daraxtdan archani ayiring. $13-1=12$."],
            63, "Archa bilan qarag‘ay orasida nechta daraxt bor?"),
        ch("Ifodalarni hisoblang. Jadvaldagi sonlar tartibida harflarni o‘qing. Qaysi daraxt nomi chiqadi?",
           ["PAVLOVNIYA", "PAVLINOVYA", "PAVLOVINYA"],
           ["8 508 P, 1 285 A, 9 110 V, 2 L, 920 O, 9 110 V, 4 378 N, 8 000 I, 2 035 Y, 1 285 A."],
           63, "Eng tez o‘sadigan daraxtlardan birining nomini toping.", fig=tree_code),
    ],
)

figures = pictures(
    (64, "globus-va-kitoblar", (482, 108, 809, 294)),
    (64, "kesma-birligi", (103, 386, 794, 447)),
    (64, "uch-xil-olchov", (190, 552, 745, 690)),
    (64, "tort-burchak-turi", (111, 841, 786, 967)),
    (64, "yoyiq-burchak", (182, 1071, 351, 1129)),
    (65, "teng-burchak-ulushlari", (165, 263, 437, 546)),
    (65, "togri-va-yoyiq-burchak", (460, 246, 826, 402)),
    (65, "mesopotamiya-taqvimi", (555, 620, 823, 947)),
    (66, "vavilon-kodi", (49, 446, 642, 535)),
    (66, "kesishuvchi-chiziqlar", (490, 933, 680, 1111)),
)
globe, segments, units, types, straight, fan, degrees, calendar, city_code, crossing = [f["id"] for f in figures]
lesson(
    "Burchakning gradus o‘lchovi",
    figures=figures,
    cards=[
        card("Gradus", r"Burchakni gradusda o‘lchaymiz. To‘g‘ri burchak $90^\circ$ ga teng.",
             65, "To‘g‘ri burchak 90° ni tashkil etadi.", figs=[fan, degrees, globe]),
        card("Yoyiq burchak", r"Tomonlari bir to‘g‘ri chiziq hosil qilsa, burchak yoyiq bo‘ladi. U $180^\circ$ ga teng.",
             64, "Tomonlari to‘g‘ri chiziq hosil qiladigan burchak yoyiq burchak deb ataladi.", fig=straight),
    ],
    examples=[
        ex("Bir oyga mos burchak", r"Doira $360^\circ$. Uni 12 oy uchun teng bo‘lsak, bir oyga necha gradus to‘g‘ri keladi?",
           [r"$360\div12=30$."], r"$30^\circ$", 65, "1 oy necha gradusni tashkil etadi?", fig=calendar),
    ],
    qs=[
        num(r"Chizmada $a$ kesmasiga $e$ kesmasidan nechta sig‘adi?", 12,
            r"$e$ bir bo‘lakka teng. $a$ da 12 ta bir xil bo‘lak bor.", 64,
            "Rasmdagi a kesmada nechta e kesma borligini aniqlang.", fig=segments),
        num(r"Shaklni $b$ o‘lchovi bilan o‘lchang. Nechta uchburchak bor?", 32,
            [r"Ikki qatorda 8 tadan to‘g‘ri to‘rtburchak bor.", r"Har birida 2 tadan uchburchak. $2\times8\times2=32$."],
            64, "Bu shaklda nechta a, b va с o‘lchovlar borligini aniqlang.", fig=units),
        ch("A, B, C va D burchaklardan qaysi biri o‘tkir?",
           ["B", "A", "D"], r"B burchak $90^\circ$ dan kichik.",
           64, "qaysi biri o‘tkir, qaysi biri o‘tmas?", fig=types),
        num("Soatning sekund mili bir minutda necha gradusga buriladi?", 360,
            r"Bir minutda sekund mili butun doira chizadi. To‘liq aylanish $360^\circ$.",
            65, "Soatning sekund mili bir minutda necha gradusga buriladi?"),
        ch("Har bir amal natijasiga mos harfni o‘qing. Avval qavs ichini, keyin qavsdan tashqarini hisoblang. Qanday shahar nomi chiqadi?",
           ["VAVILON", "VAVILNO", "VAVLEON"],
           ["Qavs ichida 22 750 V, 22 500 A, 250 V.", "Keyingi natijalar 17 500 I, 70 L, 112 O, 182 N."],
           66, "Qadimgi Mesopotamiya davlati poytaxtining nomini bilib oling.", fig=city_code),
        num("Ikki qishloq orasida 75 km bor. Ikki yo‘lovchi bir-biriga qarab soatiga 7 km va 8 km yuradi. 2 soatdan keyin ular orasida necha kilometr qoladi?", 45,
            [r"Ular bir soatda $7+8=15$ km yaqinlashadi.", r"2 soatdan so‘ng $75-2\times15=45$ km qoladi."],
            66, "Ular tushgacha 2 soat yurishdi."),
        num("Yo‘lovchilar orasida 45 km qoldi. Ular har soatda 15 km yaqinlashadi. Uchrashishlariga yana necha soat bor?", 3,
            r"$45\div15=3$ soat.", 66, "Bunga qancha vaqt ketadi?"),
        ch(r"Chizmada $\angle MAD$ qaysi turga kiradi?",
           ["O‘tkir burchak", "To‘g‘ri burchak", "O‘tmas burchak"], r"$\angle MAD$ $90^\circ$ dan kichik.",
           66, "Har bir burchak turini aniqlang.", fig=crossing),
    ],
)
raise SystemExit(finish())
