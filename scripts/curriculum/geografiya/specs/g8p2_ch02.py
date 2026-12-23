import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8b/"
start("geo-uz-g8-p2", 2, "Tabiiy boyliklar va aholi", "grade8/g8p2-ch02-boyliklar-va-aholi.json", first=5)
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
boy = P("boyliklar", 14, "r1")
qaz = P("qazilmalar", 16, "r1")
osish = P("aholi-osishi", 18, "r1")
tabmex = P("tabiiy-mexanik", 18, "r2")
umr = P("umr", 19, "r1")
band = P("bandlik", 21, "r1")
pir = P("piramida", 21, "r2")
millat = P("milliy-tarkib", 22, "r1")
shah = P("shaharlar", 23, "36.8,290.9,432.9,552")
katta = P("katta-shaharlar", 24, "r1")
turmush = P("shahar-turmushi", 25, "r1")
qs_ = P("qishloq-shahar", 26, "r1")
tog = ours("geografiya-8/m-uzb-tog.webp")
suv = ours("geografiya-8/m-uzb-suv.webp")

lesson("Tabiiy sharoit va tabiiy boyliklar",
    figures=[boy, qaz],
    cards=[
        card("Farqi nimada?", "Sharoit — bizni o‘rab turgan narsa: relyef, iqlim. Boylik — ishlatadigan narsamiz: neft, suv, tuproq.", 13, "Tabiiy boyliklar tabiiy sharoitdan farq", fig="p014-boyliklar", rule=True),
        card("Tugaydi va tiklanmaydi", "Neft, gaz, ko‘mir, ruda. Olsangiz — qaytmaydi.", 13, "yerosti boyliklari tugaydigan va tiklan", fig="p016-qazilmalar", rule=True),
        card("Tugaydi, lekin tiklanadi", "Tuproq, o‘simlik, hayvon, suv. Ammo sekin tiklanadi.", 14, "tugaydigan va tiklanadigan tabiiy", fig="p014-boyliklar", rule=True),
        card("Tugamaydi", "Quyosh va shamol energiyasi, iqlim.", 14, "Quyosh energiyasi tugamaydigan", fig="p014-boyliklar", rule=True),
        card("Tejash yo‘llari", "Kondan to‘liq qazib olish. Hamma moddasini ishlatish. Tejamkor texnika.", 13, "konlardan qazilmalarni to‘liq qazib", rule=True),
    ],
    examples=[
        ex("Uch guruhga ajrating", "Neft, daraxt, quyosh nuri.", ["Neft — tiklanmaydi.", "Daraxt — qayta o‘sadi.", "Quyosh — tugamaydi."], "Tiklanmaydigan, tiklanadigan, tugamaydigan", 14, "tugaydigan va tiklanadigan tabiiy", fig="p014-boyliklar"),
        ex("Necha yilga yetadi?", "Konda 40 mln t ko‘mir bor. Yiliga 2 mln t olinadi.", ["40 : 2 = 20."], "20 yilga", 13, "tabiiy boyliklar zaxirasidan tejab"),
    ],
    qs=[
        ch("Qaysi boylik tiklanmaydi?", ["Tabiiy gaz", "O‘rmon", "Shamol"], ["Gaz millionlab yilda hosil bo‘ladi.", "Tiklanmaydi."], 13, "yerosti boyliklari tugaydigan va tiklan", fig="p014-boyliklar"),
        ch("Quyosh energiyasi qaysi guruhda?", ["Tugamaydigan", "Tiklanmaydigan", "Tugaydigan"], ["Har kuni keladi.", "Tugamaydi."], 14, "Quyosh energiyasi tugamaydigan"),
        ch("Relyef va iqlim nima?", ["Tabiiy sharoit", "Mineral boylik", "Mahsulot"], ["Ular bizni o‘rab turadi.", "Sharoit."], 13, "ishlab chiqarish samaradorligining muhim"),
        ch("Unumdor tuproq qanday tiklanadi?", ["Juda sekin", "Bir kunda", "Hech qachon"], ["O‘simlikdan ham sekin.", "Asrlar kerak."], 14, "Unumdor tuproq esa undan ham sekin"),
        num("Konda 60 mln t ruda bor. Yiliga 3 mln t olinsa, necha yilga yetadi?", "20", ["60 : 3.", "20."], 13, "tabiiy boyliklar zaxirasidan tejab", unit="yil", variant=True),
    ])

lesson("Boyliklarning xo‘jalikdagi ahamiyati",
    figures=[qaz, tog, suv],
    cards=[
        card("Cho‘l — 400 m gacha", "Qo‘y boqiladi. Yer ostida gaz, neft, oltin, oltingugurt.", 15, "sathidan 400 metr balandlikkacha", fig="p016-qazilmalar", rule=True),
        card("Adir — 400–1200 m", "Tuprog‘i yaxshi, havosi mo‘tadil. Dehqonchilik uchun eng qulay.", 15, "400–1200 metrgacha baland", fig="m-uzb-tog", rule=True),
        card("Tog‘ — 1200 m dan baland", "Yong‘oq, pista, bodom o‘sadi. Mis, oltin, ko‘mir bor. Dam olish joyi.", 16, "sathidan 1200 metrdan baland bo‘lgan", fig="m-uzb-tog", rule=True),
        card("Yaylov — eng yuqorida", "Yozi qisqa va salqin. Yozda mol boqiladi.", 17, "Yaylovning qulay joylaridan", rule=True),
        card("Suv", "Daryolar tog‘ qoridan boshlanadi. Suvning ko‘pi bahor va yoz boshida keladi, omborga yig‘iladi.", 17, "Daryolardagi yillik suvning 70–95 foizi", fig="m-uzb-suv", rule=True),
        card("Yer", "Yerga yomon qaralsa, sho‘r bosadi. Zovur qazish, yuvish va almashlab ekish kerak.", 17, "almashlab ekishga rioya qilish", rule=True),
    ],
    examples=[
        ex("Qaysi mintaqa?", "Joy dengiz sathidan 800 m baland. Bu qaysi mintaqa?", ["400 dan baland, 1200 dan past."], "Adir", 15, "400–1200 metrgacha baland"),
        ex("Yaylov yetadimi?", "Cho‘lda bitta qo‘yga 3 ga o‘tloq kerak. 600 gektarda nechta qo‘y boqish mumkin?", ["600 : 3 = 200."], "200 ta qo‘y", 15, "uchun 2–3 gektar"),
    ],
    qs=[
        ch("Dehqonchilik uchun eng qulay mintaqa?", ["Adir", "Yaylov", "Baland tog‘"], ["Tuproq yaxshi, havo mo‘tadil.", "Adir."], 15, "Adirlar deh- qonchilik uchun eng qulay"),
        ch("Gaz konlari ko‘proq qayerda?", ["Cho‘lda", "Yaylovda", "Muzlikda"], ["Buxoro, Qashqadaryo tekisligi.", "Cho‘lda."], 15, "neft, gaz, oltingugurt, oltin", fig="p016-qazilmalar"),
        num("Bitta qo‘yga 2 ga o‘tloq kerak. 500 gektarda nechta qo‘y boqiladi?", "250", ["500 : 2.", "250."], 15, "uchun 2–3 gektar", unit="ta", variant=True),
        ch("Suv ombori nega kerak?", ["Bahorgi suvni yozga saqlaydi", "Suvni sho‘rlaydi", "Yomg‘ir yog‘diradi"], ["Suv bahorda ko‘p keladi.", "Ekin yozda ichadi."], 17, "suv omborlari ga yig‘ilib", fig="m-uzb-suv"),
        ch("Sho‘r bosgan yerni nima tuzatadi?", ["Zovur qazish va yuvish", "Ko‘proq tuz", "Hech narsa"], ["Zovur sho‘r suvni olib ketadi.", "Yuvish tuzni tushiradi."], 17, "Zovur qazib, yerosti suvlarini"),
        ch("Marmar koni bilan mashhur tog‘?", ["Nurota", "Boysun", "Hisor"], ["G‘ozg‘on marmari.", "Nurota."], 16, "Nurota tog‘larida marmar", fig="p016-qazilmalar"),
    ])

lesson("O‘zbekiston aholisi",
    figures=[osish, tabmex, umr],
    cards=[
        card("Nechta odam?", "2019-yilda 33,2 million edi. Hozir 37 milliondan oshgan.", 18, "aholisi 2019-yil 33,2 mln", fig="p018-aholi-osishi", rule=True),
        card("Tabiiy ko‘payish", "Tug‘ilganlar − o‘lganlar. Bizda tug‘ilganlar ancha ko‘p.", 18, "nisbatan tug‘ilgan lar sonining ortiqligi", fig="p018-tabiiy-mexanik", rule=True),
        card("Mexanik ko‘payish", "Ko‘chib kelganlar − ko‘chib ketganlar. Ko‘chish — migratsiya.", 18, "mexanik ko‘payishi deyiladi", fig="p018-tabiiy-mexanik", rule=True),
        card("Emigratsiya va immigratsiya", "Emigratsiya — ketish. Immigratsiya — kelish.", 18, "mamlakatga ko‘ chib kelish", rule=True),
        card("Zichlik", "1 km² ga necha odam to‘g‘ri keladi. Bir asr oldin 10–11 kishi, 2019-yilda 70 dan ortiq.", 19, "10–11 kishini tashkil", rule=True),
        card("Umr davomiyligi", "1991-yilda 66,4 yosh, 2016-yilda 73,8 yosh. Tibbiyot yaxshilandi.", 19, "ko‘rsatkich 73,8 yosh", fig="p019-umr", rule=True),
    ],
    examples=[
        ex("Zichlikni toping", "Viloyatda 3 mln kishi, maydoni 6 000 km². Zichlik?", ["3 000 000 : 6 000 = 500."], "500 kishi/km²", 19, "1 kv.km hududga to‘g‘ri keladigan"),
        ex("Aholi qancha ko‘paydi?", "Yilda 700 ming tug‘ildi, 150 ming vafot etdi. 10 ming ko‘chib ketdi.", ["Tabiiy: 700 − 150 = 550 ming.", "Ko‘chish: 550 − 10 = 540 ming."], "540 ming kishiga", 18, "Aholi migratsiya hisobiga ham"),
    ],
    qs=[
        num("Tug‘ilganlar 800 ming, o‘lganlar 170 ming. Tabiiy ko‘payish necha ming?", "630", ["800 − 170.", "630."], 18, "nisbatan tug‘ilgan lar sonining ortiqligi", unit="ming", variant=True),
        ch("Boshqa davlatga butunlay ko‘chib ketish nima?", ["Emigratsiya", "Immigratsiya", "Ichki migratsiya"], ["E — chiqish.", "Emigratsiya."], 18, "mamlakatdan ko‘chib ketish"),
        ch("Qishloqdan Toshkentga ko‘chish — bu…", ["Ichki migratsiya", "Tashqi migratsiya", "Tabiiy ko‘payish"], ["Mamlakat ichida.", "Ichki."], 18, "rayonlari o‘rtasida yoki qishloq"),
        num("Maydon 200 km², aholi 60 000. Zichlik necha kishi/km²?", "300", ["60 000 : 200.", "300."], 19, "1 kv.km hududga to‘g‘ri keladigan", unit="kishi/km²", variant=True),
        ch("Umr davomiyligi nega oshdi?", ["Tibbiyot yaxshilandi", "Aholi kamaydi", "Havo isidi"], ["Bolalar va onalar o‘limi kamaydi.", "Tibbiyot."], 20, "bolalar va onalar o‘limi", fig="p019-umr"),
    ])

lesson("Aholi tarkibi: yosh, mehnat, millat",
    figures=[band, pir, millat],
    cards=[
        card("Mehnatga yaroqli yosh", "Erkaklar 16–60, ayollar 16–55 yosh. Ular aholining yarmidan ko‘pi.", 20, "Erkaklarning 16 yoshdan 60", rule=True),
        card("Ikki xil ish", "Biri buyum yaratadi: zavod, dala, qurilish. Biri xizmat qiladi: o‘qituvchi, shifokor.", 20, "ishlab chiqaruvchi va moddiy ne‘mat", fig="p021-bandlik", rule=True),
        card("Yosh piramidasi", "Pasti — bolalar, tepasi — keksalar. Bir yoni erkaklar, bir yoni ayollar. Pasti keng bo‘lsa, bola ko‘p.", 21, "Aholining yosh va jins tarkibi", fig="p021-piramida", rule=True),
        card("Erkak va ayol", "Urushdan keyin erkaklar kam edi. Hozir deyarli teng.", 21, "deyarli o‘zaro tenglashdi", fig="p021-piramida", rule=True),
        card("Millatlar", "O‘zbeklar 1989-yilda 71,5 foiz, 2017-yilda qariyb 84 foiz. Tojik, qozoq, qoraqalpoq, rus va boshqalar ham yashaydi.", 22, "1989-yilda 71,5 foizni", fig="p022-milliy-tarkib", rule=True),
    ],
    examples=[
        ex("Piramidani o‘qiymiz", "Mamlakat piramidasining pasti tor, tepasi keng. Bu nimani bildiradi?", ["Past — bolalar: kam.", "Tepa — keksalar: ko‘p."], "Aholi qariyapti", 21, "Aholining yosh va jins tarkibi", fig="p021-piramida"),
        ex("Qaysi sohada?", "Tikuvchi, shifokor, quruvchi, o‘qituvchi.", ["Tikuvchi, quruvchi — buyum yaratadi.", "Shifokor, o‘qituvchi — xizmat qiladi."], "Ikkitadan", 20, "tibbiyot xodimlarining mehnat"),
    ],
    qs=[
        ch("Kim moddiy boylik yaratadi?", ["Zavod ishchisi", "O‘qituvchi", "Shifokor"], ["Buyum chiqaradi.", "Ishchi."], 20, "Ular foydali qazilmalar, mashinalar"),
        ch("Piramidaning pasti keng bo‘lsa…", ["Bolalar ko‘p", "Keksalar ko‘p", "Aholi yo‘q"], ["Pastda kichik yosh.", "Bola ko‘p."], 21, "Aholining yosh va jins tarkibi", fig="p021-piramida"),
        ch("1959-yilda ayollar nega ko‘p edi?", ["Urushda erkaklar halok bo‘lgan", "Qizlar ko‘p tug‘ilgan", "Erkaklar sanalmagan"], ["Ikkinchi jahon urushi.", "Erkaklar halok bo‘lgan."], 21, "jahon urushining asorati"),
        ch("Ayollar necha yoshgacha mehnatga yaroqli hisoblanadi?", ["55", "60", "45"], ["Nafaqa yoshi.", "55."], 20, "larning 16 yoshdan 55"),
        ch("Eng ko‘p sonli millat?", ["O‘zbeklar", "Tojiklar", "Ruslar"], ["Qariyb 84 foiz.", "O‘zbeklar."], 22, "1989-yilda 71,5 foizni", fig="p022-milliy-tarkib"),
        num("1959-yilda ayollar 52 foiz edi. Erkaklar necha foiz?", "48", ["100 − 52.", "48."], 21, "kelib ayollar 52 foizni", unit="%"),
    ])

lesson("Shaharlar",
    figures=[shah, katta, turmush],
    cards=[
        card("Nechta shahar?", "119 shahar, 1071 shaharcha, 11 mingdan ortiq qishloq (2019).", 22, "119 ta shahar, 1071 ta shaharcha", fig="p023-shaharlar", rule=True),
        card("Qadimgi shaharlar", "Samarqand, Buxoro, Xiva daryo va karvon yo‘li bo‘yida o‘sgan. Hunar va savdo ularni boyitgan.", 23, "soy bo‘ylarida yoki karvon", fig="p023-shaharlar", rule=True),
        card("Yangi shaharlar", "Angren — ko‘mir, Navoiy va Zarafshon — oltin, Chirchiq — suv energiyasi tufayli paydo bo‘lgan.", 25, "foydali qazilmalar va suv boyliklari", fig="p023-shaharlar", rule=True),
        card("Kattaligi", "Katta — 100 mingdan ortiq. Yirik — 250 ming. Juda yirik — 500 ming. Millioner — 1 million.", 23, "juda yirik shaharlar (aholisi 500", fig="p024-katta-shaharlar", rule=True),
        card("Aglomeratsiya", "Katta shahar atrofida yo‘ldosh shaharlar o‘sadi. Eng kattasi — Toshkent atrofi.", 24, "ular yonida yo‘ldosh shaharlar vujudga", rule=True),
        card("Shahar turmushi", "Suv, gaz, issiqlik, transport, maktab, teatr — hammasi yaqin.", 24, "shahar turmush tarzining holati", fig="p025-shahar-turmushi"),
    ],
    examples=[
        ex("Shahar bo‘la oladimi?", "Aholi 9 ming, 3 mingi — dehqon oilalari, 6 mingi — ishchi va xizmatchi oilalari.", ["7 mingdan ko‘p — mos.", "6 : 9 = 2/3 — mos."], "Ha, bo‘la oladi", 24, "yashayotgan aholining 2/3 qismi"),
        ex("Toifasini toping", "Shaharda 300 ming kishi bor.", ["250 mingdan ko‘p.", "500 mingdan kam."], "Yirik shahar", 23, "yirik shaharlar (aholisi 250"),
    ],
    qs=[
        ch("Angren shahri nega paydo bo‘lgan?", ["Ko‘mir koni tufayli", "Dengiz porti tufayli", "Karvon yo‘li tufayli"], ["Yangi, sanoat shahri.", "Ko‘mir."], 24, "Yangi shaharlar (Angren, Bekobod"),
        ch("Millioner shaharimiz qaysi?", ["Toshkent", "Nukus", "Termiz"], ["Aholisi milliondan ortiq.", "Toshkent."], 24, "Toshkent – mamlakat poytaxti", fig="p024-katta-shaharlar"),
        ch("150 ming kishilik shahar qaysi toifada?", ["Katta", "Yirik", "Juda yirik"], ["100 mingdan ko‘p, 250 dan kam.", "Katta."], 23, "katta shaharlar (aholisi 100"),
        ch("Shahar va yo‘ldosh shaharlari birga nima deyiladi?", ["Aglomeratsiya", "Tuman", "Voha"], ["Toshkent, Chirchiq, Yangiyo‘l…", "Aglomeratsiya."], 24, "Toshkent mam- lakatimizda eng katta shahar"),
        num("Shahar bo‘lish uchun aholining 2/3 qismi ishchi-xizmatchi oilasi bo‘lishi kerak. 12 ming kishidan necha ming?", "8", ["12 : 3 = 4.", "4 · 2 = 8."], 24, "yashayotgan aholining 2/3 qismi", unit="ming", variant=True),
        ch("Qadimgi shaharlar ko‘proq qayerda qurilgan?", ["Daryo va karvon yo‘li bo‘yida", "Tog‘ cho‘qqisida", "Kon ustida"], ["Suv va savdo kerak.", "Daryo va yo‘l bo‘yi."], 23, "soy bo‘ylarida yoki karvon"),
    ])

lesson("Qishloqlar va shaharlashuv",
    figures=[qs_, shah],
    cards=[
        card("Qishloq nima bilan yashaydi?", "Asosan dehqonchilik va chorvachilik, hosilni qayta ishlash.", 25, "Aholisining asosiy faoliyat turi qishloq", rule=True),
        card("Kattaligi", "Yirik — 5 mingdan ko‘p. Katta — 3–5 ming. O‘rta — 1–3 ming. Kichik — 1 minggacha.", 25, "Yirik aholi punktlari", rule=True),
        card("Bizda qishloqlar zich", "Suv bor vohaga hamma yig‘ilgan. Shuning uchun qishloqlar yaqin va katta.", 25, "bir-biriga yaqin joylashgan va aholisi", rule=True),
        card("Muammo", "Qishloq kengaysa, ekin yeri kamayadi.", 26, "qishloq xo‘jaligiga yaroqli yerlarni", rule=True),
        card("Shaharlashuv", "Shahar aholisi ulushi oshishi. Oldin 60 foiz qishloqda edi, hozir taxminan yarmi shaharda.", 26, "60 foiz aholisi qishloqda", fig="p026-qishloq-shahar", rule=True),
    ],
    examples=[
        ex("Ulushni hisoblang", "Viloyatda 2 mln kishi, 800 mingi shaharda. Shahar aholisi necha foiz?", ["800 : 2 000 = 0,4.", "0,4 = 40 foiz."], "40 foiz", 26, "60 foiz aholisi qishloqda", fig="p026-qishloq-shahar"),
        ex("Nega shaharcha bo‘ldi?", "Qishloqda zavodlar qurildi, ko‘p odam shu yerda ishlaydi.", ["Mashg‘ulot o‘zgardi.", "Dehqonchilik asosiy emas."], "Endi u shaharcha maqomini oladi", 26, "aholi punktlariga shaharcha maqomi"),
    ],
    qs=[
        ch("4 ming kishilik qishloq qaysi toifada?", ["Katta", "O‘rta", "Kichik"], ["3–5 ming oralig‘ida.", "Katta."], 25, "Katta aholi punktlari"),
        num("1 000 ming aholining 450 mingi shaharda. Necha foiz?", "45", ["450 : 1 000 = 0,45.", "45 foiz."], 26, "60 foiz aholisi qishloqda", unit="%", variant=True),
        ch("Shaharlashuv nima?", ["Shahar aholisi ulushi oshishi", "Qishloq ko‘payishi", "Ko‘chalar kengayishi"], ["Odamlar shaharda ko‘proq.", "Ulush oshadi."], 26, "yarmidan ortig‘i shaharlarda", fig="p026-qishloq-shahar"),
        ch("Qishloq haddan tashqari kengaysa nima bo‘ladi?", ["Ekin yeri kamayadi", "Suv ko‘payadi", "Hosil oshadi"], ["Uy dalaga quriladi.", "Yer kamayadi."], 26, "qishloq xo‘jaligiga yaroqli yerlarni"),
        ch("Nega qishloqlar bir-biriga yaqin?", ["Suvli joy kam", "Yer ko‘p", "Tog‘ ko‘p"], ["Hamma vohaga yig‘ilgan.", "Suv kam."], 25, "bir-biriga yaqin joylashgan va aholisi", fig="p023-shaharlar"),
    ])
sys.exit(finish())
