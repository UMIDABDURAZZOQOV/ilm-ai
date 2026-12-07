"""Matematika 3-sinf, 4-qism. 114–116-mavzular, PDF 14–22."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def pictures(*regions):
    result = []
    for page, name, pixels in regions:
        box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
        result.append(pic(f"matematika-3-p4/p{page:03d}-{name}.webp", page, box, raw=True))
    return result


start("math-uz-g3-p4", 2, "Qoldiqli bo‘lish va masalalar", "grade3/g3p4-ch02-qoldiqli-bolish.json", first=4)
figures = pictures(
    (14, "qoldiq-sonli-nuri", (233, 700, 728, 808)),
    (14, "bolish-elementlari", (235, 837, 724, 908)),
    (15, "rim-raqamlari-kaliti", (695, 891, 823, 1066)),
    (16, "bir-tirsak", (576, 157, 784, 257)),
)
line, names, romans, cubit = [f["id"] for f in figures]
divide = "Qoldiqli bo‘lishni tekshirishlar bilan bajaring."
dividend = "Qoldiqli bo‘lish formulasidan foydalanib, bo‘linuvchini toping"
lesson("Qoldiqli bo‘lish", figures=figures,
       cards=[
           card("Guruhlar va qoldiq", "Teng guruhlar tuzing. Guruhga kirmagan qism qoldiq bo‘ladi.",
                14, "qismini aniqlashga yordam beradi.", fig=line),
           card("Bo‘linuvchini toping", "Bo‘luvchini to‘liqmas bo‘linmaga ko‘paytiring. Qoldiqni qo‘shing.",
                14, "Qoldiqli bo‘lish formulasi:", fig=names),
           card("Tirsak", "Qadimda mato uzunligini tirsak bilan o‘lchashgan.",
                16, "matoning uzunligi va devorning kengligi tirsaklar bilan o‘lchangan.", fig=cubit),
       ],
       examples=[
           ex("Ko‘ylak tikish", "30 tirsak mato bor. Bitta ko‘ylakka 4 tirsak ketadi. Nechta ko‘ylak tikiladi va qancha mato ortadi?",
              [r"$4\times7=28$ tirsak mato ketadi.", r"$30-28=2$ tirsak qoladi."],
              "7 ta ko‘ylak va 2 tirsak", 15, "Tikuvchida uzunligi 30 tirsak bo‘lgan mato bor."),
       ],
       qs=[
           ch("15 tangani to‘rt o‘g‘ilga teng taqsimlang. Qolganini qizga bering. Qizga har bir o‘g‘ildan ko‘p tegadimi?",
              ["Teng tegadi", "Qizga ko‘p tegadi", "Har bir o‘g‘ilga ko‘p tegadi"],
              r"Har bir o‘g‘ilga 3 ta tegadi. $15-4\times3=3$ ta tanga qizga qoladi.",
              14, "Kimga ko‘proq tanga tegadi: har bir o‘g‘ligami yoki qizigami?"),
           num("45 ni 6 ga bo‘lganda qoldiq nechaga teng?", 3, r"$45=6\times7+3$.", 14, divide),
           num("80 ni 9 ga bo‘lganda qoldiq nechaga teng?", 8, r"$80=9\times8+8$.", 14, divide),
           num("Bo‘luvchi 10, to‘liqmas bo‘linma 4, qoldiq 5. Bo‘linuvchi nechaga teng?", 45,
               r"$10\times4+5=45$.", 15, dividend),
           num("Bir sonni 12 ga bo‘lganda bo‘linma 7, qoldiq 9. Sonni toping.", 93,
               r"$12\times7+9=93$.", 15, "qoldiq esa 9 ga teng bo‘ladi"),
           num("Rim raqamlari bilan yozilgan CCC ni LXV va XIII bo‘linmasiga bo‘ling. Natijani oddiy raqamlarda yozing.", 60,
               [r"CCC = 300, LXV = 65, XIII = 13.", r"$300\div(65\div13)=60$."],
               15, "Sonlarni rim yozuvidan arab yozuviga aylantiring.", fig=romans),
           num("Savatda 4 tadan ko‘p, 20 tadan kam tuxum bor. 2, 3 yoki 4 tadan guruhlasak, 1 ta ortadi. Savatda nechta tuxum bor?", 13,
               ["4 tadan qo‘yilganda 5, 9, 13 yoki 17 mos keladi.",
                "Faqat 13 ni 3 ga bo‘lganda ham 1 ortadi. U toq son."],
               16, "Savatda nechta tuxum bo‘lganini aytib bera olasizmi?"),
       ])

figures = pictures(
    (17, "qadimiy-tarozi-va-chot", (506, 108, 837, 329)),
    (17, "mevali-tarozilar", (152, 437, 777, 632)),
    (17, "pud-va-funt-boshlangich-kataklari", (148, 832, 781, 901)),
    (17, "pud-va-funtdagi-buyumlar", (170, 1009, 762, 1125)),
    (18, "yogoch-quti", (600, 119, 787, 265)),
    (18, "botmon-kodi", (119, 597, 720, 691)),
    (18, "misqol-kodi", (119, 706, 718, 802)),
    (18, "hosil-massasi-sxemasi", (105, 921, 718, 1110)),
    (19, "massa-tenglamalaridagi-buyumlar", (218, 254, 774, 395)),
)
photo, scales, conversions, produce, crate, botmon, misqol, scheme, objects = [f["id"] for f in figures]
measure = "Berilgan vazn birliklarida ifodalang."
lesson("Massa birliklariga doir masalalar", figures=figures,
       cards=[
           card("Pud va funt", "1 funt 400 gramm. 1 pud 16 kilogramm.",
                17, "1funt = 400g, 1pud = 16kg.", figs=[photo, conversions, produce]),
           card("Tarozini tenglang", "Ikki palla orasidagi farqni toping. Yengil pallaga shu massadagi toshni qo‘ying.",
                17, "Qanday massali tarozi toshi qo‘yilishi kerak?", figs=[scales, scheme]),
       ],
       examples=[
           ex("Yog‘och quti", "Quti 46 cm uzun. Eni 8 cm qisqa. Balandligi 3 dm 2 cm. Hajmi qancha?",
              [r"Eni $46-8=38$ cm. Balandligi 32 cm.", r"$46\times38\times32=55936$ cm³."],
              "55 936 cm³", 18, "Qutining hajmini toping.", fig=crate),
       ],
       qs=[
           ch("Uzum va ananasli tarozi tenglashishi uchun qayerga tosh qo‘yasiz?",
              ["Uzum pallasiga", "Ananas pallasiga", "Ikkala pallaga bir xil tosh"],
              r"Uzum yengilroq. Unga $750-420=330$ g qo‘shing.",
              17, "Tarozilarning qaysi pallasiga?", fig=scales),
           num("O‘ng tarozida nok pallasiga necha gramm qo‘shish kerak?", 30,
               r"$210-180=30$ g.", 17, "Qanday massali tarozi toshi qo‘yilishi kerak?", fig=scales),
           num("3 pud necha funt?", 120, [r"3 pud = 48 kg = 48 000 g.", r"$48000\div400=120$."], 17, measure, fig=conversions),
           num("Un qopining massasi necha kilogramm?", 36,
               r"2 pud = 32 kg, 10 funt = 4 kg. $32+4=36$.", 17, "Har bir mahsulotning massasini kilogrammlarda va grammlarda hisoblang.", fig=produce),
           ch("Avval qavslarni hisoblang. Natijalarga mos harflardan qaysi birlik chiqadi?",
              ["BOTMON", "BONMOT", "BOTNOM"], "96 B, 552 O, 13 T, 9 024 M, 4 O, 9 028 N.",
              18, "Qadimda massani o‘lchash uchun yana qanday birliklar ishlatilgan?", fig=botmon),
           ch("Avval qavslarni hisoblang. Natijalarga mos harflardan qaysi birlik chiqadi?",
              ["MISQOL", "MIQSOL", "MISLOQ"], "48 M, 80 I, 357 S, 240 Q, 119 O, 121 L.",
              18, "Qadimda massani o‘lchash uchun yana qanday birliklar ishlatilgan?", fig=misqol),
           ch(r"$64000\div y=10400-9600$. $y$ kilogramm qaysi buyum yoki kishining massasiga mos keladi?",
              ["Odam", "Avtomobil", "Samolyot"], r"$y=64000\div800=80$. 80 kg odamga mos keladi.",
              19, "massaga ega bo‘lishi mumkin bo‘lgan obyektni tanlang.", fig=objects),
           num("Do‘konga birinchi kun 3 pud un keldi. Ikkinchi kun 10 kilogramm kam, uchinchi kun 2 pud 14 kilogramm un keldi. Jami necha kilogramm?", 132,
               [r"Kunlar bo‘yicha 48 kg, $48-10=38$ kg va $32+14=46$ kg.", r"$48+38+46=132$."],
               19, "Shu uch kunda do‘konga qancha un keltirilgan?"),
       ])

figures = pictures(
    (20, "yuz-va-massa-kodlari", (116, 414, 752, 587)),
    (20, "formula-kartochkalari", (67, 791, 780, 992)),
    (20, "yer-shari", (466, 119, 794, 336)),
    (21, "ikki-dala-shakli", (221, 530, 757, 762)),
    (21, "geodeziya-kodi", (141, 921, 826, 1118)),
    (22, "gulli-hovuz", (652, 505, 774, 720)),
    (22, "togri-tortburchakli-dala", (146, 999, 403, 1111)),
    (22, "pogonali-dala", (517, 944, 731, 1129)),
)
codes, formulas, earth, plots, geodesy, pool, rectangle, step = [f["id"] for f in figures]
sort = "Qiymatlarni o‘sish tartibida joylashtiring"
lesson("Formulalar bilan masalalar yechish", figures=figures,
       cards=[
           card("Bir xil birlikni tanlang", "Barcha yuzlarni bir xil birlikda yozing. Massalarni tartiblashda ham shunday qiling.",
                20, sort, figs=[codes, earth]),
           card("Mos formulani tanlang", "Perimetrni tomonlardan toping. Yuza uchun bo‘yi bilan enini ko‘paytiring.",
                20, "formulalarni toping.", fig=formulas),
       ],
       examples=[
           ex("Qoplardagi don", "35 qopning har birida 40 kg don bor. Yashikda yana 17 kg qoldi. Dastlab qancha don bor edi?",
              [r"Qoplardagi don $35\times40=1400$ kg.", r"Qolgan 17 kg ni qo‘shing. $1400+17=1417$ kg."],
              "1 417 kg", 21, "qoldiqli bo‘lish formulasidan foydalanib"),
       ],
       qs=[
           ch("Birinchi jadvaldagi yuzlarni kichigidan kattasiga qo‘ying. Qaysi so‘z chiqadi?",
              ["TOG‘LAR", "TOG‘RAL", "TOG‘RLA"], "cm² da 23 T, 230 O, 2 300 G‘, 20 000 L, 21 000 A, 30 000 R.",
              20, sort, fig=codes),
           ch("Ikkinchi jadvaldagi massalarni kichigidan kattasiga qo‘ying. Qaysi so‘z chiqadi?",
              ["TEKISLIK", "TEKSILIK", "TESKILIK"], "355 g T, 8 600 g E, 405 kg K, 470 kg I, 780 kg S, 3 200 kg L, 5 200 kg I, 5 500 kg K.",
              20, sort, fig=codes),
           num("Kvadratning perimetri 36 dm. Uning bir tomoni necha detsimetr?", 9,
               r"$36\div4=9$ dm.", 20, "agar P = 36dm bo‘lsa, a ni toping."),
           num("Chapdagi dalaning yuzi necha kvadrat metr?", 4570,
               [r"Butun to‘g‘ri to‘rtburchak $60\times82=4920$ m².", r"Kesilgan joy $25\times14=350$ m². $4920-350=4570$."],
               21, "Ushbu ikkita maydonning yuzini kvadrat metrlarda toping.", fig=plots),
           num("O‘ngdagi dalaning yuzi necha kvadrat metr?", 4172,
               r"Bo‘laklarga ajrating. $80\times45+44\times13=3600+572=4172$ m².",
               21, "Ushbu ikkita maydonning yuzini kvadrat metrlarda toping.", fig=plots),
           ch("Hisoblang. Jadvaldagi sonlarga mos harflar qanday fan nomini beradi?",
              ["GEODEZIYA", "GEOZEDIYA", "GEODEZIAY"], "84 G, 10 E, 20 O, 60 D, 10 E, 24 Z, 448 I, 32 Y, 42 A.",
              21, "Yerning shakli va uning sirti haqidagi fan qanday atalishini toping.", fig=geodesy),
           num("Hovuzning eni 25 m, bo‘yi uch marta uzun. Atrofida har metrda atirgul bor. Qo‘shni atirgullar orasiga bittadan nastarin ekilgan. Nechta nastarin bor?", 200,
               [r"Bo‘yi $25\times3=75$ m.", r"Perimetri $2\times(25+75)=200$ m. Yopiq yo‘lda 200 ta oraliq bor."],
               22, "Hovuz bo‘ylab nechta nastarin ko‘chati ekilgan?", fig=pool),
           num("Pog‘onali dalaning yuzi necha kvadrat metr?", 4000,
               r"Chap to‘rtburchak $40\times40=1600$ m². O‘ng to‘rtburchak $40\times60=2400$ m². Jami 4 000 m².",
               22, "Yer maydonlarining yuzini toping.", fig=step),
           num("To‘g‘ri to‘rtburchak shaklidagi dalaning yuzi necha kvadrat metr?", 1358,
               r"$97\times14=1358$ m².", 22, "Yer maydonlarining yuzini toping.", fig=rectangle),
       ])
raise SystemExit(finish())
