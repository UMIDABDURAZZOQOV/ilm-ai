"""Matematika 4-sinf, 3-qism. 102–104-mavzular, PDF 99–107."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p3", 17, "O‘nli kasrlarning xonalari",
      "grade4/g4p3-ch17-onli-kasrlarning-xonalari.json", first=33)

botany = picture(99, "biologlar", (493, 106, 815, 290))
thermometer = picture(99, "termometr", (131, 381, 752, 459))
lamarck = picture(100, "lamark-kodi", (98, 225, 783, 321))
blank_tenths = picture(100, "raqam-kataklari", (136, 403, 706, 450))
plants = picture(101, "osimliklar-kodi", (137, 157, 785, 246))
animals = picture(101, "hayvonlar-kodi", (137, 248, 785, 344))
biology_quote = "biologiya nimalarni o‘rganishini toping."
lesson(
    "O‘nli kasrlarning xonalari: o‘ndan birlar",
    figures=[botany, thermometer, lamarck, blank_tenths, plants, animals],
    cards=[
        card("O‘ndan bir ulush", r"Maxraji 10 bo‘lgan kasrda verguldan keyin bitta raqam yozing. $\frac1{10}=0{,}1$.",
             99, "Maxraji 10 bo‘lgan oddiy kasrni verguldan keyin bitta raqami bo‘lgan", fig=botany["id"]),
        card("Termometrning kichik bo‘linmalari", "Termometrda qo‘shni butun sonlar orasida 10 ta teng oraliq bor. Har oraliq 0,1 daraja.",
             99, "Har bir gradus nechta teng qismga bo‘lingan?", fig=thermometer["id"]),
    ],
    examples=[
        ex("O‘nli kasrlarni qo‘shish", "2,4 ga 14,8 ni qo‘shing.",
           [r"Sonlarni $2\frac4{10}$ va $14\frac8{10}$ deb yozing.",
            r"$2\frac4{10}+14\frac8{10}=16+\frac{12}{10}=17\frac2{10}=17{,}2$."],
           "17,2", 100, "Namuna bo‘yicha hisoblang."),
    ],
    qs=[
        num("Rasmdagi termometr necha darajani ko‘rsatmoqda?", "38",
            ["Rangli ustun oxiriga qarang. U 38 daraja chizig‘igacha yetgan."],
            99, "Rasmdagi termometr qanday haroratni ko‘rsatmoqda?", fig=thermometer["id"]),
        ch("Rasmda bo‘sh kataklar bor. Chapdan o‘ngga qaysi raqamlarni yozasiz?",
           ["2, 4, 3, 8", "1, 4, 3, 8", "2, 4, 8, 3"],
           ["Uchta son 2,1 va 6,4 va 3,8. Har bir kasrning butun qismini verguldan oldin yozing."],
           100, "Tushirib qoldirilgan raqamlarni toping.", fig=blank_tenths["id"]),
        ch("Maxraji 10 bo‘lgan kasrlarning harflarini jadvalda chapdan o‘ngga o‘qing. Olimning nomi nima?",
           ["LAMARK", "LAMRAK", "LAMARS"],
           [r"$\frac7{10}$, $\frac3{10}$, $\frac5{10}$, $\frac1{10}$, $\frac8{10}$ va $\frac9{10}$ ni oling.",
            "Ularning harflari L, A, M, A, R, K."],
           100, "olim nomini toping", fig=lamarck["id"]),
        num("7,2 va 4,5 ning yig‘indisini toping.", "11,7",
            [r"Butun qismlar $7+4=11$. O‘ndan birlar $2+5=7$ ta.", "Yig‘indi 11,7."],
            100, "Namuna bo‘yicha hisoblang."),
        num("8,1 dan 2,5 ni ayiring.", "5,6",
            [r"$8\frac1{10}=7\frac{11}{10}$.", r"$7\frac{11}{10}-2\frac5{10}=5\frac6{10}=5{,}6$."],
            100, "Namuna bo‘yicha hisoblang."),
        ch("Birinchi koddagi ifodani hisoblang. Ichki qavsdan boshlang. Har natijaga mos harfni yozing. Qaysi so‘z chiqadi?",
           ["O‘SIMLIKLAR", "O‘SIMLIK", "O‘SIMLAR"],
           [r"$65-18=47$ O‘, $2\times97=194$ S, $4\times47=188$ I, $194-188=6$ M.",
            r"$52\div4=13$ L, $13-8=5$ I, $6\times5=30$ K.",
            "$30+34=64$ L, $64-18=46$ A, $46+54=100$ R."],
           101, biology_quote, fig=plants["id"]),
        ch("Ikkinchi kodni amallar tartibida yeching. Har natijaga mos harfni oling. Qaysi so‘z chiqadi?",
           ["HAYVONLAR", "HAYVORLAN", "HAYVON"],
           [r"$457-398=59$ H, $5\times59=295$ A, $722-295=427$ Y, $427+16=443$ V.",
            r"$443\times9=3987$ O, $546\div6=91$ N, $3987+91=4078$ L.",
            "$4078-133=3945$ A, $3945-905=3040$ R."],
           101, biology_quote, fig=animals["id"]),
        num("Avtobus 20 daqiqa 100 m/min tezlikda, yana 10 daqiqa bundan 10 m/min sekinroq yurdi. Jami necha metr yurdi?",
            "2900", [r"Avval $20\times100=2000$ m yurdi.", r"Keyin $10\times(100-10)=900$ m yurdi.",
                     "$2000+900=2900$ m."], 101, "Avtobus qancha masofani bosib o‘tgan?"),
        num("Lola tug‘ilishidan bir yil oldin ota-onasining yoshi jami 40 edi. Ikki yildan keyin Lola va ota-onasining yoshi jami 90 bo‘ladi. Lola hozir necha yoshda?",
            "14", ["Lola tug‘ilganda ota-onasining yig‘indi yoshi 42 edi.",
                   r"Uch kishining yoshi yig‘indisi har yili 3 ga ortadi. $(90-42)\div3=16$.",
                   "Ikki yildan keyin Lola 16 yoshga kiradi. Hozir 14 yoshda."],
            101, "hozir Lola necha yoshda?"),
        num(r"$124\frac9{10}$ ni o‘nli kasr sifatida yozing.", "124,9",
            ["124 verguldan oldin, 9 verguldan keyin yoziladi."],
            101, "Sonlarni o‘nli kasr ko‘rinishida yozing."),
    ],
)

chemist = picture(102, "kimyogar", (493, 88, 823, 278))
milk = picture(102, "sut-tarkibi", (136, 366, 804, 673))
hundredths = picture(102, "yuzdan-birlar-jadvali", (88, 888, 810, 1005))
hundred_model = picture(102, "ikki-butun-yuzdan-ottiz-tort", (143, 1010, 740, 1129))
decimal_labels = picture(103, "onli-kasr-kartochkalari", (133, 424, 789, 519))
equations = picture(104, "tenglama-sxemalari", (92, 397, 794, 502))
scheme_quote = "Ifodalar tuzing va ularning qiymatlarini hisoblang."
write_decimal = "Sonlarni o‘nli kasr ko‘rinishida yozing."
write_fraction = "Sonlarni oddiy kasr ko‘rinishida yozing."
lesson(
    "O‘nli kasrlarning xonalari: yuzdan birlar",
    figures=[chemist, milk, hundredths, hundred_model, decimal_labels, equations],
    cards=[
        card("Yuzdan birlar xonasi",
             "O‘ndan bir ulushni yana 10 ta teng qismga bo‘ling. Har bo‘lak yuzdan bir ulushga teng.",
             102, "yuzdan birlar xonasi hosil boladi.", figs=[chemist["id"], hundredths["id"]]),
        card("Verguldan keyin ikki raqam",
             r"Maxraj 100 bo‘lsa, verguldan keyin ikki raqam yozing. $3\frac4{100}=3{,}04$.",
             103, "Maxraji yuz bo‘lgan oddiy kasrni verguldan keyin ikkita raqami bor",
             figs=[hundred_model["id"], milk["id"]]),
    ],
    examples=[
        ex("Shakarning ulushi", "200 g choyga 5 g dan ikki qoshiq shakar qo‘shildi. Shakar aralashmaning qanday qismi?",
           [r"Shakar $2\times5=10$ g. Aralashma $200+10=210$ g.",
            r"Shakar $\frac{10}{210}=\frac1{21}$ qism."],
           r"$\frac1{21}$", 104, "Shakar bu eritmaning qanday qismini tashkil qiladi?"),
    ],
    qs=[
        ch("Jadvaldagi yog‘lar miqdori 3,25 g. Bu kasr qanday o‘qiladi?",
           ["Uch butun yuzdan yigirma besh", "Uch butun o‘ndan yigirma besh", "Uch butun yuzdan ellik ikki"],
           ["Verguldan oldin 3, undan keyin 25 yozilgan. Ikki kasr xonasi yuzdan ulushni bildiradi."],
           102, "Hamma sonlarni ham o‘qiy oldingizmi?", fig=milk["id"]),
        ch("Rangli kartochkalardagi 77,06 sonini o‘qing.",
           ["Yetmish yetti butun yuzdan olti", "Yetmish yetti butun o‘ndan olti",
            "Yetmish yetti butun yuzdan oltmish"],
           ["Butun qism 77. Verguldan keyingi 06 yuzdan olti demak."],
           103, "Ularning butun qismida qanday raqamlar turibdi?", fig=decimal_labels["id"]),
        num(r"$\frac7{100}$ ni o‘nli kasr ko‘rinishida yozing.", "0,07",
            ["Butun qism 0. Verguldan keyingi ikki raqam 07."], 103, write_decimal),
        num(r"$50\frac3{100}$ ni o‘nli kasr ko‘rinishida yozing.", "50,03",
            ["Butun qism 50. Yuzdan uch kasr qismi uchun 03 yozing."], 103, write_decimal),
        ch("72,04 sonining kasr ko‘rinishini tanlang.",
           [r"$72\frac4{100}$", r"$72\frac4{10}$", r"$72\frac{40}{100}$"],
           ["Verguldan keyingi 04 yuzdan 4 ni bildiradi."], 103, write_fraction),
        num("Chap chizmada $x$ ni toping. $x$ uchta teng oraliqni qamraydi.", "855",
            ["717 ichida 432 va bitta kichik oraliq bor. Kichik oraliq $717-432=285$.",
             r"$x=3\times285=855$."], 104, scheme_quote,
            fig=equations["id"]),
        num("O‘ng chizmada $y$ ni toping.", "158",
            ["Uchta teng oraliq va 123 birgalikda 597.", r"$y=(597-123)\div3=158$."],
            104, scheme_quote, fig=equations["id"]),
        num("Kolbaga 250 ml suv sig‘adi. Bu bir litrning qanday qismi?", "1/4",
            [r"1 litr 1 000 ml. $\frac{250}{1000}=\frac14$."], 104, "Kolbaga 250 millilitr suv sig‘adi."),
        num("Tutun 60 cm ko‘tarildi. Bu 1 metrning qanday qismi?", "60/100",
            [r"1 m 100 cm. 60 cm shu 100 cm ning $\frac{60}{100}$ qismi."],
            104, "Likopchadan chiqqan tutun 60 cm balandlikka ko‘tarildi."),
    ],
)

medical_lab = picture(105, "tibbiyot-laboratoriyasi", (509, 105, 831, 290))
medicine = picture(105, "vitamin-dorisi", (301, 469, 434, 540))
doctor = picture(105, "shifokor", (710, 341, 801, 553))
thousandths = picture(105, "mingdan-birlar-jadvali", (139, 810, 820, 926))
thousand_model = picture(105, "mingdan-ulushlar-modeli", (221, 975, 805, 1110))
bottles = picture(106, "dori-qutilari", (558, 798, 785, 957))
gran = picture(107, "gran-kodi", (155, 151, 786, 254))
pound = picture(107, "funt-kodi", (155, 272, 786, 357))
mass_cipher_quote = "Farmatsevtik massa o‘lchovi qanday atalishini toping."
lesson(
    "O‘nli kasrlarning xonalari: mingdan birlar",
    figures=[medical_lab, medicine, doctor, thousandths, thousand_model, bottles, gran, pound],
    cards=[
        card("Mingdan birlar xonasi", "Yuzdan bir ulushni 10 ta teng qismga bo‘ling. Har bo‘lak mingdan bir ulush.",
             105, "Shunda keyingi xona - mingdan birlar paydo bo‘ladi.",
             figs=[medical_lab["id"], thousandths["id"], thousand_model["id"]]),
        card("Verguldan keyin uch raqam", r"$7\frac{23}{1000}=7{,}023$. Mingdan 23 ni yozish uchun verguldan keyin 023 yozing.",
             106, "Maxraji 1000 bolgan oddiy kasrni verguldan keyin uchta",
             figs=[doctor["id"], medicine["id"]]),
    ],
    examples=[
        ex("Ombordagi qutilar",
           "Omborda 3 567 quti tabletka bor. Suyuq dori qutilari 184 ta ko‘p. Vitamin qutilari tabletkadan 3 marta kam. Jami nechta quti bor?",
           [r"Suyuq dori $3567+184=3751$ quti.", r"Vitaminlar $3567\div3=1189$ quti.",
            "$3567+3751+1189=8507$ quti."], "8 507 quti", 106, "Omborda jami necha quti dori bor?", fig=bottles["id"]),
    ],
    qs=[
        ch("0,568 sonini qanday o‘qish kerak?",
           ["Nol butun mingdan besh yuz oltmish sakkiz", "Nol butun yuzdan besh yuz oltmish sakkiz",
            "Nol butun mingdan besh yuz sakson olti"],
           ["Verguldan keyin uch raqam bor. 568 ni mingdan ulush qilib o‘qing."],
           105, "Siz bu sonning nomini ayta olasizmi?"),
        num(r"$\frac{68}{1000}$ ni o‘nli kasrga aylantiring.", "0,068",
            ["Butun qism 0. Verguldan keyin 068 yozing."], 106, write_decimal),
        num(r"$43\frac8{1000}$ ni o‘nli kasrga aylantiring.", "43,008",
            ["43 dan keyin vergul yozing. Mingdan sakkiz 008 bilan yoziladi."], 106, write_decimal),
        ch("1,607 ning kasr ko‘rinishini tanlang.",
           [r"$1\frac{607}{1000}$", r"$1\frac{67}{1000}$", r"$1\frac{670}{1000}$"],
           ["Butun qism 1. Mingdan bir ulushlar 607 ta."], 106, write_fraction),
        num("Omborda 3 567 quti tabletka bor. Suyuq dorilar bundan 184 quti ko‘p, vitaminlar esa tabletkadan 3 marta kam. Suyuq dori vitaminlardan nechta quti ko‘p?",
            "2562", [r"$3567+184=3751$ va $3567\div3=1189$.", "$3751-1189=2562$ quti."],
            106, "Qaysi biri ko‘p va qancha ko‘p?", fig=bottles["id"]),
        ch("Birinchi kodni yeching. Har amal natijasiga mos harfni oling. Qaysi massa birligi chiqadi?",
           ["GRAN", "GRAT", "GARN"],
           [r"$21488\div68=316$ G, $36\times709=25524$ R.",
            "$316+44782=45098$ A, $45098-25524=19574$ N."],
           107, mass_cipher_quote, fig=gran["id"]),
        ch("Ikkinchi kodni yeching. Natijalarga mos harflar qaysi massa birligini bildiradi?",
           ["FUNT", "FUTN", "VUNT"],
           [r"$325\times70=22750$ F, $8547\times4=34188$ U.",
            r"$22750+34188=56938$ N, $56938\div56938=1$ T."],
           107, mass_cipher_quote, fig=pound["id"]),
        num(r"Kitobdagi masalada 1 gran $\frac{62}{1000}$ g ga teng. Dori moddasi 6 gran, yordamlashuvchi moddalar undan ikki marta ko‘p. Ikkalasining massasi necha gramm?",
            "1,116", [r"Yordamchi modda $6\times2=12$ gran. Jami 18 gran.",
                      r"$18\times\frac{62}{1000}=\frac{1116}{1000}=1{,}116$ g."],
            107, "Bir farmatsevtik gran bitta bug‘doy donasining massasiga"),
        num("18 shifokorning har bir xorijligi 4 mahalliy shifokor bilan, har bir mahalliysi 5 xorijlik bilan tanishdi. Mahalliy shifokorlar nechta?",
            "8", [r"Tanishuvlarni ikki tomondan sanang. 10 xorijlik uchun $10\times4=40$.",
                  r"8 mahalliy shifokor uchun $8\times5=40$. $10+8=18$."],
            107, "nechta mahalliy shifokor qatnashgan?"),
        ch(r"Chaqiruv 18:38 da keldi. Yo‘lga 15 daqiqa, bemor uyida $\frac23$ soat, qaytishga yana 15 daqiqa ketdi. Shifokor qachon qaytib keldi?",
           ["19:48", "19:28", "20:08"],
           [r"$\frac23$ soat 40 daqiqa. Jami $15+40+15=70$ daqiqa.",
            "18:38 dan 1 soat 10 daqiqa keyin 19:48 bo‘ladi."],
           107, "soat 18:38 da chaqiruv kelib tushdi."),
    ],
)

raise SystemExit(finish())
