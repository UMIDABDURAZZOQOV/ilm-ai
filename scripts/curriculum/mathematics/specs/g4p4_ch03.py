"""Matematika 4-sinf, 4-qism. 113–114-mavzular, PDF 17–22."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, mathsrc, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p4/p{page:03d}-{name}.webp", page, box, raw=True)


def tree_diagram():
    import pictures
    from pymupdf import Rect

    source = "matematika-4-p4/p018-daraxtlar-sxemasi.webp"
    box = Rect(*(value * 72 / 150 for value in (134, 962, 711, 1131)))
    if not (pictures.MEDIA / source).exists():
        book = mathsrc.book("math-uz-g4-p4")
        crop = pictures.render_clean(str(mathsrc.sources_dir() / book["file_name"]), 18, box).convert("RGB")
        points = crop.load()
        background = points[500, 155]
        # The scan has a blue library stamp over the right side of the diagram.
        for y in range(64, crop.height):
            for x in range(548, crop.width):
                red, green, blue = points[x, y]
                if blue > green + 4 and blue > red + 26:
                    points[x, y] = background
        pictures._save(crop, source)
    return pic(source, 18, str(box))


def landscape_puzzle():
    import pictures
    from PIL import ImageDraw
    from pymupdf import Rect

    source = "matematika-4-p4/p020-peyzaj-kodi.webp"
    box = Rect(*(value * 72 / 150 for value in (76, 499, 801, 662)))
    if not (pictures.MEDIA / source).exists():
        book = mathsrc.book("math-uz-g4-p4")
        crop = pictures.render_clean(str(mathsrc.sources_dir() / book["file_name"]), 20, box)
        ImageDraw.Draw(crop).rectangle((620, 0, crop.width, 35), fill=crop.getpixel((615, 37)))
        pictures._save(crop, source)
    return pic(source, 20, str(box))


start("math-uz-g4-p4", 3, "Nostandart shakllar yuzi",
      "grade4/g4p4-ch03-nostandart-shakllar-yuzi.json", first=5)

forest = picture(17, "ormon", (531, 112, 851, 332))
raft = picture(17, "yogoch-sol", (649, 370, 846, 538))
letters = picture(17, "daraxt-kataklari", (193, 732, 817, 876))
grids = picture(17, "uchta-nostandart-shakl", (140, 967, 839, 1141))
crate = picture(18, "yogoch-quti", (630, 322, 794, 443))
shelf = picture(18, "kitob-tokchasi", (571, 530, 797, 627))
tree_scheme = tree_diagram()
tree_key = picture(19, "daraxtlar-va-tenglamalar", (150, 200, 816, 332))
board = picture(19, "taxta", (673, 407, 827, 503))
cut_boards = picture(19, "ikki-taxta-yuzi", (128, 976, 809, 1126))
raft_quote = "Rasmdagi sol oltita bir xil g‘o‘ladan yasalgan."
shape_quote = "Nostandart shakllarning yuzini quyidagicha hisoblash mumkin"
lesson(
    "Nostandart shakllar yuzi",
    figures=[forest, raft, letters, grids, crate, shelf, tree_scheme, tree_key, board, cut_boards],
    cards=[
        card("Kataklarni sanang", "Katakli shaklda bo‘yalgan kataklar soni yuzni beradi. 4 ta katak 1 cm² bo‘lsa, kataklar sonini 4 ga bo‘ling.",
             17, "Agar bir kvadrat santimetr 4 katakdan iborat bo‘lsa", figs=[forest["id"], letters["id"]]),
        card("Shaklni qismlarga ajrating",
             "Shaklni to‘g‘ri to‘rtburchak va uchburchak kabi tanish qismlarga bo‘ling. Qismlar yuzini qo‘shing.",
             18, shape_quote, figs=[grids["id"], crate["id"]]),
    ],
    examples=[
        ex("Tokchaning tayanchi", "Tomoni 30 cm bo‘lgan kvadrat taxta teng ikkita to‘g‘ri burchakli uchburchakka bo‘lindi. Bitta tayanchning yuzi qancha?",
           [r"Kvadratning yuzi $30\times30=900$ cm².", r"Tayanch kvadratning yarmi. $900\div2=450$ cm²."],
           "450 cm²", 18, "Bitta tayanchning yuzini toping.", fig=shelf["id"]),
        ex("Ikki turdagi daraxt", "Sxemada bir turdagi daraxtlarning soni 10 ulush, ikkinchi turining soni 1 ulush. Ayirma 927 ta daraxt. Jami nechta daraxt bor?",
           [r"Ayirma 9 ulush. $927\div9=103$ ta daraxt bitta ulushga to‘g‘ri keladi.",
            r"Jami 11 ulush. $103\times11=1133$."],
           "1 133 ta", 18, "Sxema bo‘yicha masala tuzing va uni yeching.", fig=tree_scheme["id"]),
    ],
    qs=[
        num("Sol oltita g‘o‘ladan yasalgan. Bitta g‘o‘laning radiusi 15 cm. Solning eni necha santimetr?", "180",
            [r"Bitta g‘o‘laning diametri $15\times2=30$ cm.", r"Oltita g‘o‘la uchun $6\times30=180$ cm."],
            17, raft_quote, fig=raft["id"]),
        num("Solning eni 180 cm, uzunligi 4 m 30 cm. Uning yuzi necha kvadrat santimetr?", "77400",
            [r"4 m 30 cm 430 cm ga teng.", r"$180\times430=77400$ cm²."],
            17, "Solning yuzini kvadrat santimetrlarda toping.", fig=raft["id"]),
        num("DARAXT yozuvida 4 ta katak 1 cm² ga teng. Butun so‘zning yuzi necha kvadrat santimetr?", "19",
            ["Harflar bo‘yicha kataklar 14, 14, 14, 14, 10 va 10. Jami 76 katak.", r"$76\div4=19$ cm²."],
            17, "Kataklardagi yozuvlarning yuzini toping.", fig=letters["id"]),
        ch("Rasmdagi pushti shakl, yashil shakl va ko‘k uchburchakning yuzlari chapdan o‘ngga necha katak?",
           ["60, 36, 24", "60, 36, 48", "56, 32, 24"],
           [r"Pushti yuzi $8\times6+4\times3=60$. Yashil yuzi $4\times3+8\times3=36$.",
            r"Ko‘k yuzi $8\times6\div2=24$."],
           17, "113. Nostandart shakllar yuzi", fig=grids["id"]),
        num("Qutining bo‘yi 45 cm. Eni bo‘yidan 7 cm qisqa. Qopqog‘ining yuzi necha kvadrat santimetr?", "1710",
            [r"Eni $45-7=38$ cm.", r"Qopqoqning yuzi $45\times38=1710$ cm²."],
            18, "Bu quti uchun yasalgan qopqoqning yuzini toping.", fig=crate["id"]),
        ch("Bitta tokchaga 15 kitob sig‘adi va 4 ta burama mix kerak. Bir plitadan 3 ta tokcha chiqadi. 240 kitob uchun nechta tokcha, mix va plita kerak?",
           ["16 tokcha, 64 mix, 6 plita", "16 tokcha, 64 mix, 5 plita", "15 tokcha, 60 mix, 5 plita"],
           [r"$240\div15=16$ tokcha. $16\times4=64$ mix.",
            "5 plita 15 tokchaga yetadi. Yana bir plita kerak."],
           18, "Barcha tokchalar uchun nechta plita sotib olish kerak?"),
        ch("Rasmdagi tenglamalarni yeching. Jadvaldagi mos o‘simliklar qaysilar?",
           ["Evkalipt va baobab", "Moychechak va za’faron", "Evkalipt va moychechak"],
           [r"Birinchisi cm² da $x=(744+502)\div7=178$. Bu evkalipt.",
            r"Ikkinchisi mm² da $y=(1603-1208)\times14=5530$. Bu baobab."],
           19, "Javoblarni quyidagi jadvaldan toping.", fig=tree_key["id"]),
        num("Bo‘yi 34 dm, eni 4 dm taxtadan to‘liq eni bo‘ylab 1 m 2 dm uzunlikdagi bo‘lak kesildi. Taxta yuzi necha kvadrat detsimetrga kamaydi?",
            "48", [r"1 m 2 dm 12 dm ga teng.", r"$12\times4=48$ dm²."],
            19, "Taxtaning yuzi qanchaga kamaydi?", fig=board["id"]),
        num("Duradgor 34 ta bo‘lak tayyorladi. Har kesish 10 000 so‘m. U 250 000 so‘m oldi. Dastlab nechta g‘o‘la bor edi?",
            "9", [r"$250000\div10000=25$ marta kesilgan. Har kesish bo‘laklar sonini 1 taga ko‘paytiradi.",
                  "$34-25=9$."], 19, "Dastlab g‘o‘lalar soni nechta bo‘lgan?"),
        ch("Rasmdagi ikki taxtaning yuzlarini chapdan o‘ngga tanlang.",
           ["216 cm² va 175 cm²", "264 cm² va 175 cm²", "216 cm² va 350 cm²"],
           [r"Chapda $22\times12-8\times6=216$ cm².", r"O‘ngda $25\times14\div2=175$ cm²."],
           19, "Har bir taxtaning yuzini toping.", fig=cut_boards["id"]),
    ],
)

landscape = picture(20, "landshaft", (486, 108, 820, 331))
stream = picture(20, "soy-va-daraxtlar", (550, 366, 807, 521))
landscape_key = landscape_puzzle()
pink = picture(20, "pushti-uchburchak", (628, 781, 803, 956))
yellow = picture(21, "oltiburchak-yuzi", (621, 300, 834, 476))
coordinates = picture(21, "trapetsiya-koordinatalari", (582, 689, 834, 874))
trapezoid_code = picture(21, "trapetsiya-kodi", (133, 992, 811, 1140))
pond = picture(22, "hovuz", (554, 327, 696, 430))
area_rule = "Ko‘pburchakning yuzini topish uchun uni to‘g‘ri to‘rtburchakning ichiga olib"
pink_quote = "Bu mulohazalardagi bo‘sh o‘rinlarni to‘ldiring."
lesson(
    "Shaklni to‘g‘ri to‘rtburchakkacha to‘ldirish",
    figures=[landscape, stream, landscape_key, pink, yellow, coordinates, trapezoid_code, pond],
    cards=[
        card("Atrofini to‘ldiring", "Shaklning atrofidan to‘g‘ri to‘rtburchak o‘tkazing. U shaklning chetlariga tegib tursin.",
             21, area_rule, figs=[landscape["id"], stream["id"]]),
        card("Ortiqcha yuzni ayiring", "Katta to‘rtburchakning yuzini hisoblang. Undan shakl tashqarisida qolgan uchburchaklar yuzlarini ayiring.",
             21, "atrofidagi ortiqcha uchburchaklarning yuzlarini ayirib tashlash kerak.", fig=yellow["id"]),
    ],
    examples=[
        ex("Atirgullar maydoni", "5 m enli maydonning bo‘yi 20 m. Ichkari chegarasi bo‘ylab 1 m enli yo‘lak bor. Qolgan joyga atirgul ekildi. U maydonning necha foizi?",
           [r"Jami yuz $5\times20=100$ m².",
            r"Yo‘lak ikki chetdan 1 m dan joy oladi. Ichkari qism $3\times18=54$ m².",
            r"$\frac{54}{100}=54\%$."], r"$54\%$", 22, "Maydonchaning qancha qismiga atirgul ko‘chati ekilgan?"),
    ],
    qs=[
        ch("Koddagi juft natijalarni o‘sish tartibida o‘qing. Harflar qaysi tartibda chiqadi?",
           ["P, E, Z, A, Y, J", "P, E, Y, Z, A, J", "P, E, A, Z, J, Y"],
           [r"Juft natijalar 74 P, 82 E, 214 Z, 368 A, 450 Y va 528 J.",
            "Ular o‘sish tartibida PEZAYJ bo‘ladi. Shu harflardan PEYZAJ so‘zi tuziladi."],
           20, "Juft qiymatlarni o‘sish tartibida joylashtirib", fig=landscape_key["id"]),
        ch("Chizmada kvadratning yuzi va uning yuqori chap, o‘ng va pastki yashil uchburchaklari yuzlarini tartib bilan tanlang.",
           ["36, 8, 6, 6 katak", "36, 6, 8, 6 katak", "36, 8, 12, 12 katak"],
           [r"Kvadrat $6\times6=36$ katak. Yuqori chap uchburchak $4\times4\div2=8$.",
            r"O‘ng va pastki uchburchaklarning har biri $6\times2\div2=6$ katak."],
           20, pink_quote, fig=pink["id"]),
        num("Chizmadagi pushti uchburchakning yuzi nechta katak?", "16",
            [r"Yashil kvadrat 36 katak. Tashqaridagi yashil uchburchaklar $8+6+6=20$ katak.",
             "$36-20=16$."], 20, pink_quote, fig=pink["id"]),
        num("Chizmadagi sariq oltiburchakning yuzi nechta katak?", "36",
            [r"To‘rtburchak yuzi $8\times6=48$ katak. Burchaklardagi to‘rt uchburchakning har biri $2\times3\div2=3$ katak.",
             r"$48-4\times3=36$."], 21, "oltiburchakning yuzini toping", fig=yellow["id"]),
        num("Chizmadagi $ABCD$ shaklining yuzi nechta katak?", "12",
            [r"Qamrab turgan to‘rtburchak 6 ga 3. Yuzi $6\times3=18$.",
             r"Yonlarda ikki uchburchak, har biri $2\times3\div2=3$ katak. $18-3-3=12$."],
            21, "Bu shaklning yuzini topa olasizmi?", fig=coordinates["id"]),
        ch("Koddagi ifodalarni hisoblang. Pastki jadvaldagi sonlarga mos harflarni o‘qing. Qaysi shakl nomi chiqadi?",
           ["TRAPETSIYA", "TRAPESTIYA", "TRAPETISYA"],
           [r"$100-13\times7=9$ T, $(89+51)\div7=20$ R, $70\times10-670=30$ A.",
            r"$168\div(72\div9)=21$ P, $360\div4\div18=5$ E, $96\times10\div6+82=242$ S.",
            r"$42-320\div80=38$ I, $(560\div70\times9)+13=85$ Y. Jadvalda TRAPETSIYA."],
           21, "4-topshiriqda chizilgan shakl yana qanday nomlanishini toping.", fig=trapezoid_code["id"]),
        num("Hovuzning yuzi 270 m² edi. Yozda uning uchdan biri qoldi. Yuzi necha kvadrat metrga kamaydi?",
            "180", [r"$270\div3=90$ m² qoldi.", "$270-90=180$ m² kamaydi."],
            22, "Hovuzning yuzi qanchaga kamaygan?", fig=pond["id"]),
        num("Gulpushtining bo‘yi 12 m, eni undan 3 marta qisqa. Atrofiga har metrga 2 tup gul ekiladi. Nechta ko‘chat kerak?",
            "64", [r"Eni $12\div3=4$ m. Perimetri $(12+4)\times2=32$ m.",
                   r"$32\times2=64$ ta gul."], 22, "Bu gulpushtining atrofiga ekish uchun nechta gul ko‘chati kerak bo‘ladi?"),
        num("Akmal 50 m/min tezlikda yurib hovuzni 12 daqiqada aylandi. Madina 30 m/min tezlikda hovuzni necha daqiqada aylanadi?",
            "20", [r"Yo‘l $50\times12=600$ m.", r"$600\div30=20$ daqiqa."],
            22, "u hovuzni qancha vaqtda aylanib chiqadi?"),
        num("Katakli yuzada $A(1;3)$, $B(5;7)$ va $C(11;3)$ uchlari bor. Uchburchakning yuzi nechta katak?",
            "20", [r"$AC$ gorizontal. Uzunligi $11-1=10$ katak. $B$ nuqtaning shu asosgacha balandligi $7-3=4$ katak.",
                   r"$10\times4\div2=20$."], 22, "hosil bo‘lgan uchburchakning yuzini kataklarda hisoblang."),
    ],
)

raise SystemExit(finish())
