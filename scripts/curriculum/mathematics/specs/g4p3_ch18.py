"""Matematika 4-sinf, 3-qism. 105–106-mavzular, PDF 108–112."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p3", 18, "Uzunlikning o‘nli ulushlar ko‘rinishida yozilishi",
      "grade4/g4p3-ch18-uzunlikning-onli-ulushlari.json", first=36)

seller = picture(108, "sotuvchi", (490, 98, 815, 288))
towels = picture(108, "qizil-va-yashil-sochiqlar", (119, 375, 729, 597))
key = picture(108, "kalit-olchovi", (302, 778, 550, 916))
lines = picture(109, "chiziq-nur-kesma", (495, 812, 811, 1046))
arshin = picture(110, "arshin-kodi", (141, 168, 755, 267))
length_quote = "1 mm = 0,1 cm = 0,01 dm = 0,001 m"
lesson(
    "Uzunlikni o‘nli ulushlarda yozish: sotuvchi",
    figures=[seller, towels, key, lines, arshin],
    cards=[
        card("Millimetr — santimetrning ulushi",
             "1 cm 10 mm ga teng. 8 mm esa 0,8 cm. Shuning uchun 5 cm 8 mm ni 5,8 cm deb yozish mumkin.",
             109, length_quote, figs=[key["id"], seller["id"]]),
        card("Mayda birliklarni o‘nli kasrda yozing",
             "1 dm 0,1 m, 1 cm 0,01 m, 1 mm 0,001 m. Metrlarda yozish uchun shu ulushlardan foydalaning.",
             109, length_quote, fig=lines["id"]),
    ],
    examples=[
        ex("Santimetrga o‘tkazamiz", "5 dm 2 cm 3 mm ni santimetrda yozing.",
           [r"5 dm 50 cm ga teng. 3 mm 0,3 cm ga teng.", r"$50+2+0{,}3=52{,}3$ cm."],
           "52,3 cm", 109, "santimetrlarda: 5 dm 2 cm 3 mm"),
    ],
    qs=[
        ch("Rasmdagi qaysi sochiqning yuzi katta?", ["Yashil sochiq", "Qizil sochiq", "Yuzlari teng"],
           [r"Qizil sochiqning yuzi $3{,}4\times3{,}2=10{,}88$ dm².",
            r"Yashil sochiqning yuzi $3{,}3\times3{,}3=10{,}89$ dm²."],
           108, "Qaysi sochiq kattaligini ayta olasizmi?", fig=towels["id"]),
        num("1 metrning yuzdan bir ulushi necha santimetr?", "1",
            [r"1 metr 100 cm. $100\div100=1$ cm."], 109, "1 metrning yuzdan bir ulushini"),
        num("7 m 2 dm 5 cm 4 mm ni metrda yozing.", "7,254",
            [r"$2$ dm $=0{,}2$ m, $5$ cm $=0{,}05$ m, $4$ mm $=0{,}004$ m.",
             "$7+0{,}2+0{,}05+0{,}004=7{,}254$ m."], 109, "5 m 6 dm 4 cm, 7 m 2 dm 5 cm 4 mm"),
        num("4 dm 3 cm 2 mm ni detsimetrda yozing.", "4,32",
            ["3 cm 0,3 dm, 2 mm 0,02 dm.", "$4+0{,}3+0{,}02=4{,}32$ dm."], 109, "15 dm 6 cm, 4 dm 3cm 2 mm"),
        ch("Ifodani amallar tartibida hisoblang. Har natijaga mos harfni oling. Qaysi uzunlik birligi yashiringan?",
           ["ARSHIN", "ARSHNI", "ASHRIN"],
           [r"$23\times78=1794$ A, $1794-1455=339$ R, $45927\div9=5103$ SH.",
            r"$7\times339=2373$ I, $5103+2373=7476$ N. So‘z ARSHIN."],
           110, "Bu yerda qanday uzunlik o‘lchovi yashiringan?", fig=arshin["id"]),
        ch("900 g shakar 9 000 so‘m, 2 kg shakar 17 500 so‘m. Kamida 9 kg shakar kerak. Qaysi tanlov eng arzon?",
           ["5 ta katta qadoq", "4 ta katta va 2 ta kichik qadoq", "10 ta kichik qadoq"],
           [r"5 ta katta qadoq 10 kg va 87 500 so‘m. 4 ta katta va 2 ta kichik 9,8 kg va 88 000 so‘m.",
            "Katta qadoqlar soni 3, 2, 1 yoki 0 bo‘lsa, kamida 4, 6, 8 yoki 10 ta kichik qadoq kerak. Xarajat ortadi."],
           110, "9 kg shakar sotib olish uchun qanday qadoqdagisi olinsa, arzonroq tushadi?"),
        num("Sharchalar 5, 10 yoki 15 tadan qadoqlangan. 70 ta sharcha uchun eng kam nechta qadoq kerak?", "5",
            [r"4 qadoqqa eng ko‘pi bilan $4\times15=60$ ta sig‘adi.",
             r"$4\times15+10=70$. 5 qadoq yetadi."], 110, "Azizaga uyini bezatish uchun 70 ta sharcha zarur."),
        num("Sharchalar 5, 10 yoki 15 tadan qadoqlangan. 130 ta sharcha uchun eng kam nechta qadoq kerak?", "9",
            [r"8 qadoqqa eng ko‘pi bilan $8\times15=120$ ta sig‘adi.",
             r"$8\times15+10=130$. 9 qadoq yetadi."], 110, "Agar unga 130 ta sharcha kerak bo‘lganda-chi?"),
        num("Birinchi smenada 1 484 quti sharbat sotildi. Ikkinchi smenada 230 ta ko‘proq sotildi. Har kuni shu miqdorda sotilsa, 7 kunda jami nechta quti sotiladi?",
            "22386", [r"Ikkinchi smenada $1484+230=1714$ quti. Bir kunda $1484+1714=3198$ quti.",
                      r"$3198\times7=22386$."], 110, "1484 quti sharbat sotildi"),
    ],
)

research = picture(111, "tadqiqotchi", (503, 96, 829, 287))
lesson(
    "Uzunlikni o‘nli ulushlarda yozish: tadqiqotchi",
    figures=[research],
    cards=[
        card("Bir xil birliklarni solishtiring",
             r"Kilometrni metrga o‘tkazing. 1 km 1 000 m bo‘lsa, 193 m uning $\frac{193}{1000}$ qismi.",
             111, "193 metr 1 kilometrning qanday qismini tashkil qiladi?", fig=research["id"]),
        card("Oldin birliklarni almashtiring", "Uzunliklarni qo‘shishdan yoki ayirishdan oldin barchasini bir xil birlikda yozing.",
             112, "1 m 34 cm + 42 dm 6 cm - 2 m 1 dm 9 cm"),
    ],
    examples=[
        ex("Uch uzunlik", "1 m 34 cm ga 42 dm 6 cm ni qo‘shing. Natijadan 2 m 1 dm 9 cm ni ayiring. Javobni metrda yozing.",
           ["Uzunliklar 1,34 m, 4,26 m va 2,19 m.", "$1{,}34+4{,}26-2{,}19=3{,}41$."],
           "3,41 m", 112, "1 m 34 cm + 42 dm 6 cm - 2 m 1 dm 9 cm"),
    ],
    qs=[
        ch("28 cm 1 dm ning qanday qismi?",
           [r"$\frac{28}{10}$", r"$\frac{28}{100}$", r"$\frac{28}{1000}$"],
           [r"1 dm 10 cm. Demak, kasr $\frac{28}{10}$."], 111, "28 santimetr 1 detsimetrning qanday qismini tashkil qiladi?"),
        num("18 soat 1 sutkaning qanday qismi?", "3/4",
            [r"Sutkada 24 soat bor. $\frac{18}{24}=\frac34$."], 111, "18 soat 1 sutkaning qanday qismini tashkil qiladi?"),
        num("100 g 4 kg ning qanday qismi?", "1/40",
            [r"4 kg 4 000 g. $\frac{100}{4000}=\frac1{40}$."], 111, "100 gramm 4 kilogrammning qanday qismini tashkil qiladi?"),
        num("6 m 2 dm 3 cm 5 mm ni metrda yozing.", "6,235",
            ["2 dm 0,2 m, 3 cm 0,03 m, 5 mm 0,005 m.", "$6+0{,}2+0{,}03+0{,}005=6{,}235$."],
            111, "6 m 2 dm 3 cm 5 mm, 7 m 4 cm"),
        num("9 dm 4 mm ni detsimetrda yozing.", "9,04",
            ["1 dm 100 mm. 4 mm 0,04 dm.", "$9+0{,}04=9{,}04$ dm."], 111, "12 dm 7 cm, 9 dm 4 mm"),
        num(r"$(15\frac47-x)+3\frac27=6\frac17$. $x$ ni toping.", "12 5/7",
            [r"$15\frac47-x=6\frac17-3\frac27=2\frac67$.",
             r"$x=15\frac47-2\frac67=12\frac57$."], 111, "Tenglamalarni yeching."),
        num("To‘g‘ri chiziqda 18 ta nuqta bor. Qo‘shni nuqtalar oralig‘i 10 cm. Ikki chetdagi nuqta orasida necha santimetr bor?",
            "170", [r"18 nuqta orasida $18-1=17$ ta oraliq bor.", r"$17\times10=170$ cm."],
            112, "To‘g‘ri chiziqda 18 ta nuqta shunday qo‘yilganki"),
        num("2 dm 6 cm 3 mm va 8 dm 5 cm 6 mm uzunliklarni qo‘shing. Javobni santimetrda yozing.", "111,9",
            ["Birinchi uzunlik 26,3 cm. Ikkinchisi 85,6 cm.", "$26{,}3+85{,}6=111{,}9$ cm."],
            112, "2 dm 6 cm 3 mm + 8 dm 5 cm 6 mm"),
        ch("Birinchi velosipedchi 22 km/h tezlikda kuniga 8 soat yurdi. Ikkinchisi 25 km/h tezlikda kuniga 7 soat yurdi. Bir haftada kim necha kilometr ko‘p yurdi?",
           ["Birinchi velosipedchi 7 km ko‘p yurdi.", "Ikkinchi velosipedchi 7 km ko‘p yurdi.",
            "Birinchi velosipedchi 1 km ko‘p yurdi."],
           [r"Birinchisi bir kunda $22\times8=176$ km. Ikkinchisi $25\times7=175$ km.",
            r"7 kunda farq $(176-175)\times7=7$ km."], 112, "U necha kilometr ko‘p yo‘l yurgan?"),
    ],
)

raise SystemExit(finish())
