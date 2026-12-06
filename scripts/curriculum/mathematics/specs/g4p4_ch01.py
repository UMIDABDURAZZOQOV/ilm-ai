"""Matematika 4-sinf, 4-qism. 109–110-mavzular, PDF 5–10."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, mathsrc, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p4/p{page:03d}-{name}.webp", page, box, raw=True)


def reflection_diagram():
    import pictures
    from PIL import ImageDraw
    from pymupdf import Rect

    source = "matematika-4-p4/p008-nuqtaning-aksi.webp"
    box = Rect(*(value * 72 / 150 for value in (544, 829, 803, 1089)))
    if not (pictures.MEDIA / source).exists():
        book = mathsrc.book("math-uz-g4-p4")
        crop = pictures.render_clean(str(mathsrc.sources_dir() / book["file_name"]), 8, box)
        # The lower right of the page illustration overlaps the guide character.
        ImageDraw.Draw(crop).rectangle((239, 252, crop.width, crop.height), fill="white")
        pictures._save(crop, source)
    return pic(source, 8, str(box))


start("math-uz-g4-p4", 1, "O‘q simmetriya",
      "grade4/g4p4-ch01-oq-simmetriya.json", first=1)

park = picture(5, "kuzgi-bog", (499, 104, 831, 323))
patterns = picture(5, "naqshlar", (136, 420, 776, 624))
objects = picture(5, "simmetriya-buyumlari", (117, 753, 820, 866))
axes = picture(5, "uchta-simmetriya-oqi", (250, 987, 730, 1134))
solids = picture(6, "hajmli-shakllar", (92, 198, 438, 378))
towers = picture(6, "minoralar", (458, 162, 661, 396))
grids = picture(6, "boyalgan-simmetriya", (83, 558, 748, 758))
schemes = picture(7, "kasr-amallari-sxemalari", (139, 351, 785, 525))
axis_quote = "Shaklni ikkita bir xil bo‘lakka bo‘luvchi chiziq simmetriya o‘qi deb ataladi."
colour_quote = "Qaysi rasmda shakllarning simmetrik qismlari bo‘yalgan?"
area_quote = "Yuzni ko‘rsatilgan o‘lchov birliklarida ifodalang."
scheme_quote = "Sxemalar bo‘yicha ifodalar tuzing."
lesson(
    "O‘q simmetriya",
    figures=[park, patterns, objects, axes, solids, towers, grids, schemes],
    cards=[
        card("Simmetriya o‘qi", "Shaklni o‘q bo‘yicha buklab ko‘ring. Ikki bo‘lak ustma-ust tushsa, u chiziq simmetriya o‘qi bo‘ladi.",
             5, axis_quote, figs=[axes["id"], park["id"]]),
        card("Hajmli shakllarda simmetriya", "Simmetriyani yassi naqshlarda ham, silindr va piramida kabi hajmli shakllarda ham ko‘rish mumkin.",
             6, "0 ‘q simmetriya nafaqat yassi shakllarda, shakllarda ham uchraydi.",
             figs=[solids["id"], towers["id"], objects["id"]]),
    ],
    examples=[
        ex("Gulpushtilardagi gullar", "Doira shaklidagi 7 ta gulpushtiga 875 ta gul ekildi. Bitta kvadrat gulpushtida bittasidan 15 ta ko‘p gul bor. 12 ta kvadrat gulpushtida nechta gul bor?",
           [r"Har doira gulpushtida $875\div7=125$ ta.", "Har kvadrat gulpushtida $125+15=140$ ta.",
            r"$12\times140=1680$."], "1 680 ta", 7, "12 ta bir xil kvadrat shaklidagi gulpushtiga nechta gul ekilgan?"),
    ],
    qs=[
        ch("Rasmdagi birinchi va ikkinchi naqshlarning tashqi shakllari qanday?",
           ["Doira va kvadrat", "Doira va uchburchak", "Kvadrat va doira"],
           ["Birinchi naqshning chegarasi aylana. Ikkinchisining chegarasi kvadrat."],
           5, "Bu rasmlarda qanday geometrik shakllarni topa olasiz?", fig=patterns["id"]),
        ch("Rasmdagi ranglarni hisobga oling. Qaysi naqshning chap va o‘ng yarmi o‘zaro aks tasvir bo‘ladi?",
           ["Boyqush", "Xonqizi", "Gul"],
           ["Boyqushda chap va o‘ng tomondagi ranglar bir xil joylarda takrorlangan.",
            "Xonqizining qora dog‘lari va gulning ranglari ikki tomonda bir xil joylashmagan."],
           6, colour_quote, fig=grids["id"]),
        num("Boyqush chizilgan kvadratning necha foizi bo‘yalgan? Faqat sonni yozing.", "64",
            ["Kvadratda 100 ta katak bor. Bo‘yalgan kataklar yuqoridan pastga 2, 8, 4, 6, 4, 10, 10, 8, 6 va 6 ta.",
             "$2+8+4+6+4+10+10+8+6+6=64$."], 6, "Bu qism foizlarda qancha bo‘ladi?", fig=grids["id"]),
        ch("Chap ustundagi kataklarni to‘ldiring. 12 m² 17 dm² ni dm² da, 25 dm² 18 cm² ni cm² da, 87 ga 19 ar ni arda yozing.",
           ["1 217, 2 518, 8 719", "137, 268, 889", "1 217, 2 518, 871"],
           [r"$12\times100+17=1217$. $25\times100+18=2518$.",
            r"$87\times100+19=8719$."], 6, area_quote),
        ch("O‘ng ustundagi kataklarni to‘ldiring. 46 m² 5 dm² ni dm² da, 45 dm² 16 mm² ni mm² da, 5 ar 9 m² ni m² da yozing.",
           ["4 605, 450 016, 509", "465, 4 516, 509", "4 605, 45 016, 59"],
           [r"$46\times100+5=4605$. 1 dm² 10 000 mm², shuning uchun $45\times10000+16=450016$.",
            r"$5\times100+9=509$."], 6, area_quote),
        num("Chap sxemadagi oxirgi katakka qaysi kasr yoziladi?", "7 1/7",
            [r"Avval $\frac{20}{7}-\frac87=\frac{12}{7}$.",
             r"Keyin $\frac{12}{7}+5\frac37=7\frac17$."], 7, scheme_quote, fig=schemes["id"]),
        num("O‘ng sxemadagi oxirgi katakka qaysi kasr yoziladi?", "3 3/7",
            [r"$6\frac19+1\frac89=8$.", r"$\frac37\times8=\frac{24}{7}=3\frac37$."],
            7, scheme_quote, fig=schemes["id"]),
        num(r"$(4\frac25-x)+6\frac15=7\frac35$. $x$ ni toping.", "3",
            [r"$4\frac25-x=7\frac35-6\frac15=1\frac25$.", r"$x=4\frac25-1\frac25=3$."],
            7, "Tenglamalarni yeching."),
        num("25 952 sonidan keyin ikki tomondan bir xil o‘qiladigan eng kichik sonni toping.", "26062",
            ["Boshida 25 qolsa, oxiri 52 bo‘ladi. 25 952 dan kattaroq bunday son yo‘q.",
             "Keyingi boshlanish 26. O‘rtaga eng kichik raqam 0 ni, oxiriga 62 ni yozing."],
            7, "25952 dan keyingi palindrom son qaysi son bo‘ladi?"),
    ],
)

lamps = picture(8, "chiroqlar", (485, 111, 814, 332))
mirror_text = picture(8, "akslangan-matn", (144, 437, 758, 621))
letters = picture(8, "simmetrik-harflar", (132, 697, 733, 789))
orthogonal = reflection_diagram()
points = picture(9, "simmetrik-nuqtalar-kataklari", (166, 182, 778, 312))
segments = picture(9, "simmetrik-kesmalar-kataklari", (166, 420, 778, 550))
half = picture(9, "yarim-naqsh", (539, 619, 831, 834))
wax = picture(10, "mum-kodi", (132, 315, 777, 402))
half_figure = picture(10, "yarim-rasm-kataklari", (501, 894, 794, 1108))
mirror_quote = "Bu yerda nima yozilganini toping."
lesson(
    "To‘g‘ri chiziqqa nisbatan simmetriya",
    figures=[lamps, mirror_text, letters, orthogonal, points, segments, half, wax, half_figure],
    cards=[
        card("Aks tasvir", "Ko‘zgu tasvirda chap va o‘ng tomonlar almashadi. Aks ettirilgan matnni ko‘zgu yordamida o‘qish mumkin.",
             8, "Unda nima yozilganini qanday o‘qish mumkin?", figs=[lamps["id"], mirror_text["id"]]),
        card("O‘qdan teng masofa",
             "Nuqtadan o‘qqa tik chiziq o‘tkazing. Aks nuqtani o‘qning qarama-qarshi tomoniga, o‘qdan xuddi shu masofaga qo‘ying.",
             8, "qarama-qarshi tomonga xuddi shu masofada В nuqta qo‘yiladi.",
             figs=[orthogonal["id"], points["id"], segments["id"], half["id"], half_figure["id"]]),
    ],
    examples=[
        ex("Shamning qolgan qismi", "20 cm sham bir tekisda 80 daqiqada yonib tugaydi. 60 daqiqadan keyin shamning necha santimetri qoladi?",
           [r"Qolgan yonish vaqti $80-60=20$ daqiqa.",
            r"Bu vaqtning $\frac{20}{80}=\frac14$ qismi. Shamning qolgan uzunligi $20\div4=5$ cm."],
           "5 cm", 10, "uning qolgan qismining uzunligini toping."),
    ],
    qs=[
        ch("Aks ettirilgan matnni ko‘zguda o‘qing. Yer uchun asosiy yorug‘lik manbai sifatida nima aytilgan?",
           ["Quyosh", "Oy", "Sham"],
           ["Matnni chap-o‘ng akslantiring. Birinchi jumlada Quyosh aytilgan."],
           8, mirror_quote, fig=mirror_text["id"]),
        ch("Rasmda berilgan harflardan qaysilarining tik o‘qqa nisbatan aksi o‘ziga teng?",
           ["X, H, T, Y", "X, H, R, P", "X, H, R, T"],
           ["X, H, T va Y harflarining chap va o‘ng yarmi bir-birining aksi. R va P da bunday emas."],
           8, "Qaysi harflarning teskari (aks) tasviri o‘zi bilan bir xil bo‘ladi?", fig=letters["id"]),
        num("Birinchi katakli rasmda $A$ nuqtaning aksi $l$ o‘qidan o‘ngga necha katak narida bo‘ladi?", "2",
           ["$A$ nuqta o‘qdan 2 katak chapda. Aksi shu qatorda 2 katak o‘ngda bo‘ladi."],
           9, "nisbatan bu nuqtalarga simmetrik nuq", fig=points["id"]),
        ch("Kesmalar rasmining o‘ng tomonidagi $EF$ ni akslantiring. Qaysi uch o‘z joyida qoladi?",
           ["$E$", "$F$", "Ikkala uch"],
           ["$E$ nuqta o‘q ustida. $F$ nuqta o‘qdan narigi tomonga o‘tadi."],
           9, "nisbatan bu kesmalarga simmetrik kesmalar yasang.", fig=segments["id"]),
        ch(r"Qiymatlarni o‘sish tartibida yozing. O‘: $178\times2+292$, G: $9\times10\times11$, Z: $(324-221)\times8$, U: $22788\div9$, K: $224\times3-189$. Qaysi so‘z hosil bo‘ladi?",
           ["KO‘ZGU", "KO‘GUZ", "ZO‘KGU"],
           ["O‘sish tartibida 483 K, 648 O‘, 824 Z, 990 G, 2 532 U."],
           9, "yashiringan so‘zni bilib oling."),
        ch("Koddagi amallarni tartib bilan bajaring. Natijalarga mos harflardan qanday so‘z chiqadi?",
           ["MUM", "TUM", "MUK"],
           [r"$12880\div8=1610$ → M, $3100-1610=1490$ → U.",
            r"$7\times1490=10430$ → M."],
           10, "bu yerda nimaning nomi yashiringanini aniqlang", fig=wax["id"]),
        num("Bir xil uzunlikdagi ikki sham daqiqada 3 mm va 5 mm qisqaradi. Bir soatdan keyin birinchi shamdan 14 cm qoladi. Ikkinchi shamdan necha santimetr qoladi?",
            "2", [r"Birinchi sham 60 daqiqada $60\times3=180$ mm, ya’ni 18 cm qisqardi. Dastlabki uzunlik 32 cm.",
                  r"Ikkinchisi $60\times5=300$ mm, ya’ni 30 cm qisqardi. $32-30=2$ cm qoldi."],
            10, "Ikkinchi shamning balandligi qanday bo‘lgan qismi yonmay qolgan?"),
        num("12 daqiqa 45 soniyadan 3 daqiqa 11 soniya bilan 4 daqiqa 56 soniyaning yig‘indisini ayiring. Javobni soniyada yozing.",
            "278", ["Qavs ichida 8 daqiqa 7 soniya chiqadi.",
                    r"Ayirma 4 daqiqa 38 soniya. $4\times60+38=278$ soniya."],
            10, "12 min 45 s - (3 min 11 s + 4 min 56 s)"),
        num("6 soat 12 daqiqaga 3 soat 45 daqiqa va 2 soat 7 daqiqaning ayirmasini qo‘shing. Javobni daqiqada yozing.",
            "470", ["Qavs ichida 1 soat 38 daqiqa qoladi.",
                    r"Jami 7 soat 50 daqiqa. $7\times60+50=470$ daqiqa."],
            10, "6 h 12 min + (3 h 45 min - 2 h 7 min)"),
        num("Sham daqiqada 3 mm qisqaradi. 60 daqiqadan keyin 14 cm qoldi. Dastlab sham necha santimetr bo‘lgan?",
            "32", [r"Yonib ketgan qism $60\times3=180$ mm, ya’ni 18 cm.", "$18+14=32$ cm."],
            10, "Bir soatdan keyin birinchi shamning balandligi 14 cm"),
    ],
)

raise SystemExit(finish())
