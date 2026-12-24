"""Ona tili 9-sinf, 1-bo‘lim: Dunyo tillari va o‘zbek tili. Takrorlash (PDF 3–16).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 1, "Dunyo tillari va o‘zbek tili. Takrorlash", "grade9/g9-ch01-dunyo-tillari.json",
      first=1)

# 1 ─ Dunyo tillari orasida o‘zbek tili
lesson(
    "Dunyo tillari orasida o‘zbek tili",
    cards=[
        card("Qarindosh tillar",
             "Bir-biriga yaqin, umumiy jihatlari ko‘p tillar — **qarindosh tillar**; umumiy jihati bo‘lmagan tillar "
             "qarindosh emas. Qarindosh kishilar bir ajdoddan tarqalgani kabi, qarindosh tillar ham **bir ajdod "
             "tilidan** kelib chiqqan.",
             5, "Bir-biriga yaqin, umumiy jihatlari ko‘p bo‘lgan tillar qarindosh"),
        card("Til oilalari",
             "Yer yuzidagi **7000 ga yaqin** til bir necha **til oilasiga** bo‘linadi: hind-yevropa, turkiy, "
             "xom-som, xitoy-tibet va boshqalar.",
             5, "7000 ga yaqin til hind-yevropa, turkiy"),
        rule("O‘zbek tilining o‘rni",
             "O‘zbek tili **turkiy tillar oilasiga** mansub. Bu oilaga o‘zbek, turk, turkman, qirg‘iz, qozoq, tatar, "
             "uyg‘ur, boshqird, ozarbayjon, qoraqalpoq kabi tillar kiradi. O‘zbek tili — O‘zbekiston Respublikasining "
             "**Davlat tili**.",
             5, "o‘zbek tili dunyo tillari tizimida turkiy tillar oilasiga mansub"),
        card("So‘z qudrati",
             "Xorun ar-Rashid tushini ikki ta’birchi bir xil ma’noda ta’birladi. Biri «yaqinlaring o‘ladi» dedi — "
             "jazo oldi; ikkinchisi «umring hammadan uzun bo‘ladi» dedi — **yuz tillo** oldi. Fikr bir, "
             "**ifoda** boshqa.",
             6, "Sening umring barcha qarindoshlaring umridan uzun bo‘ladi"),
    ],
    examples=[
        ex("Qarindosh tilmi?",
           "O‘zbek va qozoq tillari qarindoshmi?",
           ["Ikkalasi ham turkiy tillar oilasiga kiradi.", "Bir oiladagi tillar — qarindosh."],
           "ha, ikkalasi turkiy til", 5, "o‘zbek, turk, turkman, qirg‘iz, qozoq, tatar"),
    ],
    qs=[
        ch("Yer yuzida taxminan nechta til bor?",
           ["7000 ga yaqin", "700 ga yaqin", "70 ga yaqin", "70 000 dan ortiq"],
           ["7000 ga yaqin til."],
           5, "7000 ga yaqin til"),
        ch("O‘zbek tili qaysi til oilasiga mansub?",
           ["turkiy", "hind-yevropa", "xitoy-tibet", "xom-som"],
           ["Turkiy tillar oilasiga."],
           5, "turkiy tillar oilasiga mansub bo‘lib"),
        ch("Qaysi til turkiy tillar oilasiga kirmaydi?",
           ["fransuz", "qozoq", "turkman", "uyg‘ur"],
           ["Fransuz tili turkiy emas."],
           5, "o‘zbek, turk, turkman, qirg‘iz, qozoq, tatar, uyg‘ur"),
        ch("Umumiy jihatlari ko‘p bo‘lgan tillar qanday ataladi?",
           ["qarindosh tillar", "qardosh bo‘lmagan tillar", "o‘lik tillar", "sun’iy tillar"],
           ["Qarindosh tillar."],
           5, "Bir-biriga yaqin, umumiy jihatlari ko‘p bo‘lgan tillar qarindosh"),
        ch("Qarindosh tillar qayerdan kelib chiqqan?",
           ["bir ajdod tilidan", "turli tillardan", "yozuvdan", "qo‘shni xalqlardan"],
           ["Bir ajdod tilidan."],
           5, "qarindosh tillar ham bir ajdod tilidan kelib chiqqandir"),
        ch("«Ko‘ngil maxzanining qulfi til va ul maxzanning kalitin so‘z bil» — kimning so‘zi?",
           ["Alisher Navoiy", "Abdulla Avloniy", "K. Paustovskiy", "V. Rahmonov"],
           ["Alisher Navoiy."],
           6, "Ko‘ngil maxzanining qulfi til"),
        ch("Abdulla Avloniy fikricha, milliy tilni yo‘qotmak nima?",
           ["millatning ruhini yo‘qotmak", "boylikni yo‘qotmak", "yozuvni yo‘qotmak", "kitobni yo‘qotmak"],
           ["Millatning ruhini yo‘qotmak."],
           6, "Milliy tilni yo‘qotmak millatning ruhini yo‘qotmakdur"),
        ch("Lamartin fikricha, Amir Temur qaysi uch tilni mukammal bilgan?",
           ["turkiy, arabiy, forsiy", "turkiy, xitoy, rus", "arabiy, yunon, lotin", "forsiy, hind, xitoy"],
           ["Turkiy, arabiy, forsiy."],
           6, "(turkiy, arabiy, forsiy)"),
        ch("Xorun ar-Rashid ikkinchi ta’birchiga nima berdi?",
           ["yuz tillo", "yuz darra", "ot", "hech narsa"],
           ["Yuz tillo berishni buyurdi."],
           6, "unga yuz tillo berishni buyuradi"),
        ch("Hikoyatning saboqi nima?",
           ["bir fikrni qanday so‘z bilan aytish muhim", "tush ko‘rish zararli", "ta’birchilar yolg‘onchi",
            "xalifa adolatsiz"],
           ["«Bu ibora bilan u iboraning orasida farq bag‘oyat ko‘p»."],
           6, "bu ibora bilan u iboraning orasida farq bag‘oyat ko‘pdir"),
    ],
)

# 2 ─ Takrorlash: gap bo‘laklari, uyushiq va ajratilgan bo‘laklar, undalma, kirish so‘z
lesson(
    "Takrorlash: gap bo‘laklari, undalma va kirish so‘z",
    cards=[
        rule("Uyushiq bo‘laklar",
             "Bir xil so‘roqqa javob bo‘lib, bitta bo‘lakka tobelanadigan, o‘zaro teng bog‘langan bo‘laklar — "
             "**uyushiq**. Ular sanash ohangi, vergul yoki **va, -u (-yu)** bilan bog‘lanadi: «adovat-u xusumat», "
             "«tashvish-u mashaqqat».",
             11, "Kimki adovat-u xusumat eksa, albatta, u tashvish-u mashaqqat"),
        rule("Ajratilgan bo‘lak",
             "Oldingi bo‘lakni izohlab, mazmun va ohang jihatdan ajratilgan bo‘lak — **ajratilgan bo‘lak**. "
             "Ko‘pincha tire yoki vergul bilan ajratiladi: «buyuk bisoti **– aqli, tafakkuri**».",
             12, "Insonni ehtiros emas, uning buyuk bisoti"),
        rule("Undalma va kirish so‘z",
             "**Undalma** — nutq qaratilgan shaxs yoki narsa: «**Ona tilim**, sen borsan». **Kirish so‘z** — "
             "so‘zlovchining munosabati: *shaksiz, shubhasiz, afsuski, ayniqsa, menimcha*. Ikkalasi ham **vergul** "
             "bilan ajratiladi.",
             13, "Ona tilim, sen borsan, shaksiz"),
    ],
    examples=[
        ex("Undalmani topamiz",
           "«Yurtim, dalalaring bebaho, tuprog‘ing tabarruk.» Undalma qaysi?",
           ["Nutq «Yurtim»ga qaratilgan.", "Gap boshida — bir tomondan vergul."],
           "Yurtim — undalma", 13, "Yurtim, dalalaring bebaho"),
        ex("Kirish so‘zni topamiz",
           "«Afsuski, hayotimizda o‘zgarishlarga to‘g‘anoq bo‘layotgan kimsalar hamon uchramoqda.»",
           ["«Afsuski» hech bir bo‘lakka tobelanmaydi.", "So‘zlovchining afsusini bildiradi."],
           "Afsuski — kirish so‘z", 13, "Afsuski, hayotimizda o‘zgarishlarga"),
    ],
    qs=[
        ch("«Kimki adovat-u xusumat eksa, albatta, u tashvish-u mashaqqat o‘radi.» Qaysi so‘zlar uyushgan?",
           ["adovat-u xusumat; tashvish-u mashaqqat", "kimki; u", "albatta; u", "eksa; albatta"],
           ["-u bilan bog‘langan juftliklar."],
           11, "Kimki adovat-u xusumat eksa, albatta, u tashvish-u mashaqqat"),
        ch("Shu gapdagi «albatta» so‘zi nima?",
           ["kirish so‘z", "undalma", "uyushiq bo‘lak", "ega"],
           ["Ishonchni bildiruvchi kirish so‘z."],
           11, "xusumat eksa, albatta, u tashvish"),
        ch("«Yurtim, dalalaring bebaho» gapida «Yurtim» nima?",
           ["undalma", "ega", "kirish so‘z", "hol"],
           ["Nutq yurtga qaratilgan."],
           13, "Yurtim, dalalaring bebaho"),
        ch("«Bu vidolashuv, ayniqsa, Ulug‘bekka qattiq ta’sir qildi.» Kirish so‘z qaysi?",
           ["ayniqsa", "vidolashuv", "Ulug‘bekka", "qattiq"],
           ["«ayniqsa» — ikki tomondan vergul bilan ajratilgan."],
           13, "Bu vidolashuv, ayniqsa, Ulug‘bekka"),
        ch("«Ey bo‘tam, tilingni yomon so‘zlardan saqla!» Undalma qaysi?",
           ["bo‘tam", "tilingni", "so‘zlardan", "saqla"],
           ["«Ey bo‘tam» — murojaat."],
           13, "Ey bo‘tam, tilingni yomon so‘zlardan saqla!"),
        ch("«Kel, o‘g‘lim, ovqating sovib qoldi.» Undalma qanday ajratilgan?",
           ["ikki tomondan vergul bilan", "bir tomondan vergul bilan", "tire bilan", "ajratilmagan"],
           ["Gap o‘rtasida — ikki tomondan."],
           13, "Kel, o‘g‘lim, ovqating sovib qoldi"),
        ch("«Insonni ehtiros emas, uning buyuk bisoti – aqli, tafakkuri boshqarishi kerak.» «aqli, tafakkuri» nima?",
           ["ajratilgan izohlovchi bo‘lak", "undalma", "kirish so‘z", "kesim"],
           ["«bisoti» so‘zini izohlaydi."],
           12, "Insonni ehtiros emas, uning buyuk bisoti"),
        ch("«Fuzuliy, Bedil va Mashrab devonini yostiqlari ostiga qo‘yib uxlaydilar.» Qaysi so‘zlar uyushgan?",
           ["Fuzuliy, Bedil, Mashrab", "devonini, ostiga", "yostiqlari, uxlaydilar", "qo‘yib, uxlaydilar"],
           ["Kimning devonini? — uchalasi uyushgan."],
           12, "Fuzuliy, Bedil va Mashrab devonini"),
        ch("«Menimcha, ularning qandayligi yaxshi kunda ham bilinadi.» «Menimcha» nimani bildiradi?",
           ["fikr so‘zlovchiniki ekanini", "gumonni", "fikr tartibini", "undashni"],
           ["Fikr so‘zlovchiga nisbatlanadi."],
           15, "Menimcha, ularning qandayligi yaxshi kunda"),
        txt("«Shon-sharaf hissi, faxr» ma’nosidagi so‘zni yozing (bir so‘z, «i» bilan boshlanadi).",
            "iftixor", ["IFTIXOR — shon-sharaf hissi, faxr."],
            16, "IFTIXOR 1 Shon-sharaf hissi, faxr"),
    ],
)

sys.exit(finish())
