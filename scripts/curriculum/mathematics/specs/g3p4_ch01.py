"""Matematika 3-sinf, 4-qism. 111–113-mavzular, PDF 5–13."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def pictures(*regions):
    result = []
    for page, name, pixels in regions:
        box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
        result.append(pic(f"matematika-3-p4/p{page:03d}-{name}.webp", page, box,
                          raw=name != "olchamlari-berilgan-kuboid"))
    return result


start("math-uz-g3-p4", 1, "Perimetr, yuz va hajm", "grade3/g3p4-ch01-perimetr-yuz-hajm.json", first=1)
figures = pictures(
    (5, "gulzorli-bog", (510, 117, 837, 333)),
    (5, "tort-gulpushti", (160, 426, 799, 550)),
    (5, "oltiburchak-perimetri", (685, 606, 803, 768)),
    (6, "teng-tomonli-kvadrat", (543, 229, 708, 390)),
    (6, "perimetrni-topish-shakllari", (131, 634, 764, 740)),
    (6, "yogoch-fotoramka", (608, 954, 771, 1121)),
    (7, "sayilgoh-arklari", (579, 139, 821, 326)),
    (7, "ifodalar-sxemalari", (154, 406, 795, 554)),
    (7, "maysazor-kodi", (148, 647, 820, 743)),
    (7, "xiyobon-kodi", (148, 1042, 766, 1141)),
)
garden, beds, hexagon, square, shapes, frame, arches, schemes, lawn, avenue = [f["id"] for f in figures]
lesson(
    "Muntazam shakllarning perimetri",
    figures=figures,
    cards=[
        card("Hamma tomonlarni qo‘shing", "Ko‘pburchakning hamma tomonlari uzunligini qo‘shsangiz, perimetri chiqadi.",
             5, "Ko‘pburchakning perimetri uning barcha tomonlari uzunliklari yig‘indisiga teng.",
             figs=[beds, hexagon, garden]),
        card("Kvadrat perimetri", r"Kvadratning to‘rtta tomoni bir xil. Bir tomoni $a$ bo‘lsa, perimetri $4\times a$.",
             6, "Kvadrat perimetri formulasi:", fig=square),
    ],
    examples=[
        ex("Ikki ramka", "Katta ramkaning tomoni 35 cm. Kichigining tomoni 80 mm qisqa. Ikkala kvadrat ramka uchun qancha reyka kerak?",
           [r"80 mm = 8 cm. Kichik tomon $35-8=27$ cm.",
            r"Perimetrlarni qo‘shing. $35\times4+27\times4=248$ cm."],
           "248 cm", 6, "Katta ramkaning tomoni 35cm, kichik ramkaning tomoni", fig=frame),
    ],
    qs=[
        ch("Oltita teng tomoni bor gulpushtini tanlang.", ["Chapdan uchinchi", "Chapdan ikkinchi", "O‘ng chetdagi"],
           "Uchinchi gulpushti oltiburchak.", 5, "Qanday gulpushti muntazam ko‘pburchak shakliga ega?", fig=beds),
        num("Muntazam sakkizburchakning har bir tomoni 45 cm. Perimetri necha santimetr?", 360,
            r"$45\times8=360$ cm.", 5, "Gulpushti muntazam sakkizburchak shakliga ega."),
        num("Kvadratning perimetri 688 cm. Bir tomoni necha santimetr?", 172,
            r"$688\div4=172$ cm.", 6, "kvadratning perimetri 688 cm bo‘lsa"),
        ch(r"Yashil uchburchakning perimetri qaysi ifoda?", [r"$a+b+c$", r"$a\times b$", r"$a+a+a$"],
           r"Uchta tomonni qo‘shing. $a+b+c$.", 6, "Kvadrat perimetri formulasi:", fig=shapes),
        num("Bir arkda 5 ta to‘sin bor. Har biri 1 m 40 cm. 5 ta arkka necha metr to‘sin ketadi?", 35,
            [r"Bitta arkka $140\times5=700$ cm, ya’ni 7 m ketadi.", r"$7\times5=35$ m."],
            7, "Har bir ark bir xil uzunlikdagi beshta to‘sindan iborat.", fig=arches),
        num("Chapdagi sxemaning eng pastki katagiga qaysi son yoziladi?", 139,
            [r"$326\times7=2282$, $432-96=336$.", r"$(2282-336)\div14=139$."],
            7, "Sxemalar bo‘yicha ifodalar tuzing va ularning qiymatlarini hisoblang.", fig=schemes),
        ch("Amallar natijalariga mos harflarni toping. Qavs ichidan boshlang. Qaysi so‘z chiqadi?",
           ["MAYSAZOR", "MAYSAZRO", "MASYAZOR"],
           ["Qavsdan 81 333 M. Keyingi hisoblarda 50 800 A, 487 998 Y, 69 714 S.",
            "So‘ng 120 514 A, 134 278 Z, 529 939 O, 5 800 R."],
           7, "Bu yerda qanday so‘z yashiringan?", fig=lawn),
        ch("Amallarni bajaring. Kalitdagi H harfini X deb o‘qing. Qaysi so‘z chiqadi?",
           ["XIYOBON", "XIYONOB", "XIYOBNO"],
           ["1 407 X, 630 I, 4 221 Y, 603 O, 27 B, 1 409 O, 441 N."],
           7, "Shaharliklar dam oladigan joy qanday ataladi?", fig=avenue),
    ],
)

figures = pictures(
    (8, "qurilish-maydoni", (491, 125, 821, 345)),
    (8, "uchta-katakli-rasm", (124, 430, 773, 586)),
    (8, "yuzini-topish-shakllari", (138, 693, 763, 810)),
    (8, "kvadrat-va-tortburchak-yuzi", (232, 939, 784, 1134)),
    (9, "ikkita-boyalgan-maydon", (208, 155, 788, 302)),
    (9, "uchburchak-yuzi-formulasi", (327, 459, 714, 602)),
    (9, "besh-va-on-ikki-katet", (529, 666, 825, 798)),
    (9, "xonadon-yuzi-jadvali", (170, 949, 793, 1116)),
    (10, "qum-sement-shagal", (77, 550, 779, 696)),
)
construction, patterns, areas, formulas, shaded, triangle_rule, triangle, apartment, materials = [f["id"] for f in figures]
apartment_quote = "butun xonadonning yuzini toping."
lesson(
    "To‘g‘ri to‘rtburchak va kvadratning yuzi",
    figures=figures,
    cards=[
        card("Bo‘yi va eni", "To‘g‘ri to‘rtburchak yuzini topish uchun bo‘yini eniga ko‘paytiring. Kvadratning bo‘yi va eni teng.",
             8, "Kvadrat yuzining formulasi To‘g‘ri to‘rtburchak yuzining formulasi",
             figs=[formulas, areas, patterns]),
        card("Yarim yuza", "To‘g‘ri burchakli uchburchak mos to‘g‘ri to‘rtburchakning yarmini egallaydi.",
             9, "To‘g‘ri burchakli uchburchakning yuzi mos to‘g‘ri to‘rtburchak yuzining yarmiga teng.",
             figs=[triangle_rule, construction]),
    ],
    examples=[
        ex("Uchburchakning yuzi", "To‘g‘ri burchakli uchburchakning tik tomoni 5 cm, yotiq tomoni 12 cm. Yuzi qancha?",
           [r"Mos to‘g‘ri to‘rtburchak yuzi $5\times12=60$ cm².", r"Uchburchak yuzi $60\div2=30$ cm²."],
           "30 cm²", 9, "Uning perimetri va yuzini toping.", fig=triangle),
    ],
    qs=[
        num("Chap shaklning sariq qismi necha kvadrat metr?", 8100,
            [r"Kvadrat yuzi $180\times180=32400$ m².", r"To‘rtta teng qismdan bittasi bo‘yalgan. $32400\div4=8100$."],
            9, "Bo‘yalgan maydonning yuzini toping.", fig=shaded),
        num("O‘ng shaklning yashil qismi necha kvadrat metr?", 40000,
            r"$320\times250\div2=40000$ m².", 9, "Bo‘yalgan maydonning yuzini toping.", fig=shaded),
        num("Xonadon jadvalidagi yotoqxonaning yuzi necha kvadrat metr?", 18,
            r"Mehmonxona 24 m² va u yotoqxonadan 6 m² katta. $24-6=18$.", 9, apartment_quote, fig=apartment),
        num("Jadvaldagi barcha xonalarning yuzi jami necha kvadrat metr?", 73,
            [r"Oshxona $24\div2=12$, koridor $12\div3=4$, balkon $4\times2=8$ m².",
             r"$24+18+12+4+7+8=73$ m²."], 9, apartment_quote, fig=apartment),
        num("Bino 60 m uzun. Eni 100 dm qisqa. Bino atrofiga har 10 metrda bittadan chiroq o‘rnatiladi. Nechta chiroq kerak?", 22,
            [r"100 dm = 10 m. Eni $60-10=50$ m.", r"Perimetr $2\times(60+50)=220$ m. $220\div10=22$."],
            10, "har 10 metrda chiroqlar o‘rnatiladi."),
        num("Beton uchun 10 qism sement, 28 qism qum va 48 qism shag‘al kerak. 280 kg qum ishlatilsa, necha kilogramm beton chiqadi?", 860,
            [r"Har bir qism $280\div28=10$ kg.", r"$10+28+48=86$ qism. $86\times10=860$ kg."],
            10, "280 kg qumdan qancha beton tayyorlanadi?", fig=materials),
        ch("2 qop sement 3 qop qumga teng. 4 qop qum 3 qop gipsga teng. Eng og‘ir va eng yengil qoplarni shu tartibda tanlang.",
           ["Sement, qum", "Gips, qum", "Sement, gips"],
           [r"Bir qop sement $1\frac12$ qop qumga teng. Bir qop gips $1\frac13$ qop qumga teng.",
            r"$1\frac12>1\frac13>1$."], 10, "Qanday qop eng og‘ir va qanday qop eng yengil?"),
    ],
)

figures = pictures(
    (11, "suvdagi-aysberg", (517, 111, 843, 327)),
    (11, "kubik-materiallari-kodi", (143, 411, 809, 713)),
    (11, "olti-hajmli-shakl", (146, 870, 821, 984)),
    (12, "kubning-birlik-kublari", (609, 122, 757, 263)),
    (12, "kuboidning-ikki-formulasi", (190, 451, 675, 603)),
    (12, "akvarium-baliqlari", (578, 815, 749, 950)),
    (13, "aysberg-tenglamasi", (591, 289, 804, 535)),
    (13, "olchamlari-berilgan-kuboid", (566, 766, 819, 881)),
    (13, "uchta-suv-idishi", (267, 963, 654, 1143)),
)
ice, cipher, solids, cubes, formulas, fish, iceberg, box, jars = [f["id"] for f in figures]
cubes_quote = "Katta kubning ichiga jami nechta kub sig‘adi?"
lesson(
    "Kuboidning hajmi",
    figures=figures,
    cards=[
        card("Hajm va birlik kublar", "Hajmni birlik kublar bilan o‘lchash mumkin. Bir qatlamga nechta kub sig‘ishini toping. So‘ng qatlamlar soniga ko‘paytiring.",
             12, "shaklning ichiga necha birlik o‘lchovlar, masalan, kublar joylashishini ko‘rsatadi.",
             figs=[cubes, solids]),
        card("Kuboid hajmi", "Bo‘yi, eni va balandligini bir xil birlikda yozing. Uchala o‘lchamni ko‘paytiring.",
             12, "V= a ■b ■с V= S ■ h", figs=[formulas, ice]),
    ],
    examples=[
        ex("Akvarium hajmi", "Akvarium 80 cm uzun, 5 dm keng va 700 mm baland. Necha litr suv sig‘adi?",
           [r"5 dm = 50 cm. 700 mm = 70 cm.", r"$80\times50\times70=280000$ cm³. Bu 280 litr."],
           "280 litr", 12, "Akvariumning bo‘yi 80 cm, eni 5 dm, balandligi esa 700 mm.", fig=fish),
    ],
    qs=[
        ch("Uchta kodni oching. Kubiklar chapdan o‘ngga nimalardan yasalgan?",
           ["Po‘kak, daraxt, temir", "Daraxt, po‘kak, temir", "Temir, daraxt, po‘kak"],
           ["Chapda 6 P, 2 O‘, 60 K, 20 A, 60 K.", "O‘rtada 100 D, 20 A, 61 R, 20 A, 56 X, 70 T.",
            "O‘ngda 70 T, 22 E, 10 M, 7 I, 61 R."],
           11, "Bu kubiklar qanday materiallardan yasalganini toping.", fig=cipher),
        num("Katta kubning eng pastki qatlamiga nechta kichik kub sig‘adi?", 9,
            r"Qatlamda 3 ta qator va har qatorda 3 ta kub bor. $3\times3=9$.",
            12, "Katta kubning pastki qatoriga nechta oq kub joylashtirilgan?", fig=cubes),
        num("Katta kubning ichiga hammasi bo‘lib nechta birlik kub sig‘adi?", 27,
            r"9 tadan 3 qatlam bor. $9\times3=27$.", 12, cubes_quote, fig=cubes),
        num("Akvariumga 280 litr suv sig‘adi. Har bir baliqqa 7 litr suv kerak. Eng ko‘pi bilan nechta baliq sig‘adi?", 40,
            r"$280\div7=40$.", 12, "Bu akvariumga eng ko‘pi bilan nechta baliqni joylashtirish mumkin?"),
        num("Diagrammaga qarang. Aysbergning suvdan chiqib turgan qismi necha santimetr?", 499,
            [r"$3x+28=1525$.", r"$x=(1525-28)\div3=499$ cm."],
            13, "aysbergning ko‘rinadigan qismi balandligini aniqlang.", fig=iceberg),
        num("Chizmadagi kuboidning hajmi necha kub santimetr?", 6000,
            r"$25\times16\times15=6000$ cm³.", 13, "burchakli parallelepipedning hajmini toping.", fig=box),
        num("Uchta idishdagi suvning jami hajmi necha millilitr?", 1531,
            [r"O‘rtada $865\div5=173$ ml. O‘ngda $173+320=493$ ml.",
             r"Jami $865+173+493=1531$ ml."],
            13, "Ushbu idishlardagi suvning umumiy hajmini toping.", fig=jars),
    ],
)
raise SystemExit(finish())
