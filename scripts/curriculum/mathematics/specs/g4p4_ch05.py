"""Matematika 4-sinf, 4-qism. 116–117-mavzular, PDF 26–31."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, mathsrc, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p4/p{page:03d}-{name}.webp", page, box, raw=True)


def clean_picture(page, name, pixels, blank, fill=None):
    import pictures
    from PIL import ImageDraw
    from pymupdf import Rect

    source = f"matematika-4-p4/p{page:03d}-{name}.webp"
    box = Rect(*(value * 72 / 150 for value in pixels))
    if not (pictures.MEDIA / source).exists():
        book = mathsrc.book("math-uz-g4-p4")
        crop = pictures.render_clean(str(mathsrc.sources_dir() / book["file_name"]), page, box)
        ImageDraw.Draw(crop).rectangle(blank, fill=fill or crop.getpixel((blank[0] - 5, blank[1])))
        pictures._save(crop, source)
    return pic(source, page, str(box))


start("math-uz-g4-p4", 5, "Ko‘pburchak va prizma",
      "grade4/g4p4-ch05-kopburchak-va-prizma.json", first=8)

cardboard = picture(26, "karton-qogoz", (475, 116, 810, 336))
matching = picture(26, "prizma-asoslarini-moslash", (173, 418, 698, 663))
red_prism = picture(26, "qizil-oltiburchakli-prizma", (676, 730, 793, 855))
stamps = clean_picture(26, "prizma-izlari", (76, 850, 777, 941), (850, 0, 892, 5))
green_prism = picture(26, "prizma-namunasi", (61, 1008, 187, 1147))
base_labels = clean_picture(27, "prizmaning-asos-va-yon-yoqlari", (580, 122, 827, 371), (0, 0, 56, 190), "white")
triangular_prism = picture(27, "uchburchakli-prizma", (160, 501, 242, 633))
three_prisms = picture(27, "uchta-prizma", (258, 710, 655, 837))
area_boxes = picture(28, "prizma-yuzi-sxemalari", (106, 153, 765, 305))
whatman = picture(28, "vatman-kodi", (111, 550, 781, 646))
prism_quote = "Ikki qarama-qarshi yog‘i ko‘pburchak, qolgan yoqlari esa to‘g‘ri to‘rtburchak bo‘lgan hajmli shakl prizma deb ataladi."
prism_count_quote = "Ularda nechta uch, yoq va qirra borligini ayting."
lesson(
    "Ko‘pburchak va prizma",
    figures=[cardboard, matching, red_prism, stamps, green_prism, base_labels, triangular_prism, three_prisms, area_boxes, whatman],
    cards=[
        card("Prizmaning ikki asosi", "Prizmaning ikkita bir xil ko‘pburchak asosi bor. Asoslar qarama-qarshi joylashadi.",
             26, prism_quote, figs=[cardboard["id"], green_prism["id"], base_labels["id"]]),
        card("Prizmaning yon yoqlari", "Uchburchakli prizmaning 2 ta uchburchak asosi va 3 ta to‘g‘ri to‘rtburchak yon yog‘i bor.",
             27, "Uchta yon yog‘i - to‘g‘ri to‘rtburchaklar.", figs=[triangular_prism["id"], red_prism["id"]]),
    ],
    examples=[
        ex("Besh yon yoq", "Beshburchakli prizma uchun 16 cm ga 25 cm bo‘lgan 5 ta taxtacha tayyorlandi. Jami necha kvadrat detsimetr taxta kerak?",
           [r"Bitta taxtacha $16\times25=400$ cm².",
            r"Beshta taxtacha $5\times400=2000$ cm². $2000\div100=20$ dm²."],
           "20 dm²", 27, "Bu taxtachalar uchun qancha material ketgan?"),
    ],
    qs=[
        ch("Hajmli shakllarga asos bo‘ladigan yassi shakllarning harflarini chapdan o‘ngga tanlang.",
           ["f, e, a, b", "f, a, e, b", "f, e, b, a"],
           ["Chapdan asoslar uchburchak, beshburchak, oltiburchak va sakkizburchak.",
            "Mos harflar f, e, a va b."], 26, "Har bir hajmli shakl uchun yassi shakllar orasidan uning juftini tanlang.",
           fig=matching["id"]),
        ch("Oltiburchakli prizma izlarida bitta ortiqcha shakl va bitta yetishmagan shakl bor. Ular qaysi?",
           ["Ortiqcha doira, yetishmagan to‘g‘ri to‘rtburchak",
            "Ortiqcha oltiburchak, yetishmagan doira", "Ortiqcha doira, yetishmagan oltiburchak"],
           ["Prizmaga ikkita oltiburchak va oltita to‘g‘ri to‘rtburchak kerak.",
            "Izlarda ikkita oltiburchak va beshta to‘g‘ri to‘rtburchak bor. Doira ortiqcha."],
           26, "Bu yerda qaysi izni tushirishning imkoni yo‘q? Qaysi iz yetishmayapti?", fig=stamps["id"]),
        ch("O‘rtadagi yashil prizmada nechta uch, yoq va qirra bor? Shu tartibda javobni tanlang.",
           ["10, 7, 15", "10, 5, 15", "12, 8, 18"],
           ["Asoslari beshburchak. Ikki asosda 10 ta uch.", "Yoq 2 asos va 5 yon yoqdan iborat. Qirralar 5 tadan uch guruh."],
           27, prism_count_quote, fig=three_prisms["id"]),
        num("Rasmdagi o‘ng to‘q sariq prizmaning asoslari oltiburchak. Uning nechta qirrasi bor?",
            "18", ["Har asosda 6 tadan qirra bor. Yon tomonda yana 6 ta qirra bor.", "$6+6+6=18$."],
            27, prism_count_quote, fig=three_prisms["id"]),
        num("Chap sxemada $x$ bilan belgilangan bitta katak yuzi necha kvadrat millimetr?", "2127",
            [r"Besh katak yuzlari yig‘indisi $45242-34607=10635$ mm².",
             r"$x=10635\div5=2127$ mm²."], 28, "Tenglamalar tuzing va ularni yeching.", fig=area_boxes["id"]),
        num("O‘ng sxemada $y$ bilan belgilangan bitta katak yuzi necha kvadrat santimetr?", "1543",
            [r"Uchta katakning yuzi $9183-4554=4629$ cm².", r"$y=4629\div3=1543$ cm²."],
            28, "Tenglamalar tuzing va ularni yeching.", fig=area_boxes["id"]),
        ch("Ifoda kodini yeching. Avval qavs ichini, keyin ko‘paytirishni, so‘ng ayirish va qo‘shishni hisoblang. Qog‘oz nomi qanday?",
           ["VATMAN", "VATAMN", "VATNAM"],
           [r"$62244\div9=6916$ V, $52871\div7=7553$ A, $6916+7553=14469$ T.",
            r"$47\times208=9776$ M, $90000-14469=75531$ A, $75531+9776=85307$ N."],
           28, "ataluvchi qog‘oz nomini ayting.", fig=whatman["id"]),
        num("Qirrasi 1 m bo‘lgan bo‘yalgan kubni qirrasi 1 cm bo‘lgan kubchalarga bo‘lishdi. Uchta yog‘i bo‘yalgan kubchalar nechta?",
            "8", ["Uchta yog‘i bo‘yalgan kubchalar katta kubning uchlarida. Katta kubning 8 ta uchi bor."],
            28, "Uchta yog‘i bo‘yalgan kubik nechta bo‘ladi?"),
        ch("Qirrasi 100 ta kichik kubchadan iborat bo‘yalgan kub bo‘lindi. Ikkita yog‘i bo‘yalgan, bitta yog‘i bo‘yalgan va bo‘yoqsiz kubchalarning sonlarini shu tartibda tanlang.",
           ["1 176, 57 624, 941 192", "1 200, 60 000, 941 192", "1 176, 57 624, 1 000 000"],
           [r"Qirralarning uchlaridan tashqari qismida $12\times98=1176$ kubcha.",
            r"Yoqlarning chetlaridan tashqari qismida $6\times98\times98=57624$ kubcha.",
            r"Ichkarida $98\times98\times98=941192$ kubcha."],
           28, "Hech qaysi yog‘i bo‘yalmagan nechta kubik hosil bo‘ladi?"),
        num("Beshburchakli prizmaning barcha yoqlari tekislikda alohida tasvirlansa, nechta shakl chiqadi?",
            "7", ["2 ta beshburchak asos va 5 ta to‘g‘ri to‘rtburchak yon yoq bor. $2+5=7$."],
            28, "Nechta shakl hosil bo‘ldi?"),
    ],
)

metals = picture(29, "metal-ombori", (517, 109, 848, 300))
objects = picture(29, "prizma-buyumlari", (204, 387, 733, 505))
parts = picture(29, "uchburchakli-prizma-yoqlari", (131, 629, 822, 776))
hex_net = picture(29, "oltiburchakli-prizma-yoyilmasi", (177, 922, 614, 1140))
pent_prism = picture(30, "beshburchakli-prizma", (647, 128, 792, 361))
cake_pan = picture(30, "oltiburchakli-qolip", (509, 433, 797, 558))
time_blanks = picture(30, "vaqt-kataklari", (119, 1046, 748, 1107))
bronze = picture(31, "mis-qalay-kodi", (146, 212, 735, 573))
brass = picture(31, "jez-kodi", (148, 876, 696, 982))
parts_quote = "Akmal chizmada uchburchakli prizmaning alohida qismlarini tasvirladi."
lesson(
    "Prizma va uning yoyilmasi",
    figures=[metals, objects, parts, hex_net, pent_prism, cake_pan, time_blanks, bronze, brass],
    cards=[
        card("Prizma yoyilmasi", "Yoyilmada ikkita bir xil asos va yon yoqlar bor. Oltiburchakli prizmaning 6 ta to‘g‘ri to‘rtburchak yon yog‘i bor.",
             29, "Oltiburchakli prizmaning yoyilmasi", figs=[metals["id"], hex_net["id"]]),
        card("To‘la sirt", "Prizmaning to‘la sirtini topish uchun ikkala asosning yuzi va barcha yon yoqlar yuzlarini qo‘shing.",
             29, parts_quote, fig=parts["id"]),
    ],
    examples=[
        ex("Qolip uchun tasma", "Oltiburchakli qolipning har bir tomoni 35 cm. Balandligi 10 cm. Yon tasmaning yuzi qancha?",
           [r"Oltita yonning uzunligi $6\times35=210$ cm.", r"Tasmaning yuzi $210\times10=2100$ cm²."],
           "2 100 cm²", 30, "bu tasmaning yuzi qanday bo‘lishi kerak?", fig=cake_pan["id"]),
    ],
    qs=[
        ch("Rasmdagi qaysi buyum to‘g‘ri to‘rtburchak asosli prizma shaklida?",
           ["Yotiq g‘isht", "Havo shari", "Sham"],
           ["Yotiq g‘ishtning qarama-qarshi yoqlari to‘g‘ri to‘rtburchaklar."],
           29, "Ushbu buyumlarning qaysilari yoki ularning qaysi qismlari prizma shakliga ega?", fig=objects["id"]),
        ch("Rasmdagi yoyilmani to‘ldirish uchun qaysi detaldan nusxa kerak?",
           ["Uchburchak", "Eng katta to‘g‘ri to‘rtburchak", "Eng kichik to‘g‘ri to‘rtburchak"],
           ["Uchburchakli prizmaning ikkita bir xil asosi bor. Rasmda hozircha bitta uchburchak ko‘rinadi."],
           29, "To‘liq prizma hosil bo‘lishi uchun qanday detaldan nusxa ko‘chirish kerak?", fig=parts["id"]),
        num("Rasmdagi uchburchakli prizmaning ikkinchi asosi ham qo‘shilsa, to‘la sirti nechta katak bo‘ladi?",
            "144", [r"Bir asos $6\times8\div2=24$ katak. Ikki asos 48 katak.",
                    r"Yon yoqlar $6\times4=24$, $8\times4=32$, $10\times4=40$ katak. Jami $48+24+32+40=144$."],
            29, "prizma to‘la sirtining", fig=parts["id"]),
        num("Beshburchakli prizmaning bir xil yon yoqlari 216 cm² dan. Balandligi 18 cm. Asosining perimetri necha santimetr?",
            "60", [r"Asosning bir tomoni $216\div18=12$ cm.", r"$5\times12=60$ cm."],
            30, "prizmaning asosida yotuvchi beshburchakning perimetrini toping.", fig=pent_prism["id"]),
        num("18 kg metalldan 750 ta vint yoki 200 ta bolt chiqadi. Bitta bolt bitta vintdan necha gramm og‘ir?",
            "66", [r"$18000\div750=24$ g va $18000\div200=90$ g.", "$90-24=66$ g."],
            30, "Bolt vintdan necha gramm og‘ir?"),
        ch("Vaqtlarni taqqoslang. Avval chap ustun, keyin o‘ng ustundagi ishoralarni yuqoridan pastga tanlang.",
           ["<, >, <, >", ">, >, <, <", "<, <, >, >"],
           ["Chapda 467 daqiqa 747 daqiqadan kam, 226 daqiqa 220 daqiqadan ko‘p.",
            "O‘ngda 440 soniya 560 soniyadan kam, 647 soniya 407 soniyadan ko‘p."],
           30, "7. Taqqoslang.", fig=time_blanks["id"]),
        ch("Rasmdagi ifodalarni hisoblang. Pastdagi kasrlar uchun mos harflarni toping. Qotishma tarkibidagi ikki metall qanday?",
           ["MIS va QALAY", "MIS va RUX", "KUMUSH va QALAY"],
           [r"$4\frac8{11}$ M, $4\frac4{22}$ I, $7\frac6{11}$ S.",
            r"$2\frac{17}{22}$ Q, $7\frac4{11}$ A, $6\frac8{22}$ L, yana $7\frac4{11}$ A, $4\frac{14}{15}$ Y."],
           31, "Bronza qanday metallar qotishmasidan iborat ekanini toping.", fig=bronze["id"]),
        num("70 ta metall bo‘lakdan detal yasashadi. Har 7 ta detalning qoldig‘idan yana bir bo‘lak tayyorlash mumkin. Qoldiqlardan qayta foydalansak, jami nechta detal chiqadi?",
            "81", [r"Avval 70 ta detal va $70\div7=10$ ta yangi bo‘lak.",
                   "Yangi 10 ta detalning 7 ta qoldig‘idan yana 1 ta bo‘lak chiqadi. Jami $70+10+1=81$ detal."],
            31, "70 ta bo‘lakdan nechta detal yasash mumkin?"),
        ch("$x=17$ bo‘lganda ifodalarni hisoblang. Natijalarni o‘sish tartibida yozing. Birinchi uchta harf qanday metall nomini beradi?",
           ["JEZ", "ZES", "JES"],
           ["O‘sish tartibi 368 J, 591 E, 783 Z, 803 S, 2 380 N, 6 800 K. Birinchi uchta harf JEZ."],
           31, "Natijalarni o‘sib borish tartibida yozib", fig=brass["id"]),
        num("250 ta mix 3 kg. 70 ta mix necha gramm?", "840",
            [r"Bitta mix $3000\div250=12$ g.", r"$70\times12=840$ g."],
            31, "necha gramm mix sotib olish kerak?"),
    ],
)

raise SystemExit(finish())
