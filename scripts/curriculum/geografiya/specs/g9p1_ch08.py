import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-9/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
start("geo-uz-g9-p1", 8, "O‘zbekiston hududlari", "grade9/g9p1-ch08-hududlar.json", first=45)
from viloyat9 import region
C = lambda n: ours(B + f"c-{n}.webp")
E8 = lambda n: ours(f"geografiya-8b/{n}.webp")
poy = P("viloyat-markazlari", 136, "80,232,530,459"); omi = P("ixtisoslashuv-omillari", 138, "72,62,330,286"); ray = E8("p107-iqtisodiy-rayonlar"); rah = C("rayon-aholi")
kos = P("toshkent-kosmosdan", 140, "71,453,539,666"); plan = P("toshkent-plani", 141, "67,80,458,460", ("386,288,458,460", "286,428,386,460")); tci = P("tashkent-city", 142, "70,434,297,637"); tah = C("toshkent-aholi"); met = E8("p118-metro")
tv, fa, an, na = region("toshkent-viloyati"), region("fargona"), region("andijon"), region("namangan")
si, ji, sa, nv = region("sirdaryo"), region("jizzax"), region("samarqand"), region("navoiy")
bu, qa, su, xo, qq = region("buxoro"), region("qashqadaryo"), region("surxondaryo"), region("xorazm"), region("qoraqalpogiston")
agl = E8("p119-aglomeratsiya"); zich = C("viloyat-zichlik"); anu = C("andijon-ulush"); asa = E8("p132-asaka")
kh = C("kartoshka-hosili"); km = C("kartoshka-maydoni"); hs = C("hudud-savdo")
sis = C("sirdaryo-sanoat"); jy = C("jizzax-yer"); zom = E8("p126-zomin"); sas = C("samarqand-sanoat"); say = E8("p101-sayyohlar")
pir = P("manzilgohlar", 169, "364,61,523,197"); qis = P("qishloqlar-kosmosdan", 169, "143,408,525,512")
nyh = C("navoiy-yhm"); mur = E8("p053-muruntov"); bes = E8("p150-buxoro-eski"); qor = E8("p139-qorovulbozor")
sho = E8("p047-shortan"); mev = E8("p154-mevalar"); kop = E8("p151-termiz-koprik")
kha = P("khorezm-auto", 185, "326,70,524,201"); xiv = E8("p165-xiva"); shl = E8("p162-sholi"); oto = E8("p166-otov")

lesson("Har hudud nima ishlab chiqaradi?",
    figures=[poy, omi, ray, rah],
    cards=[
        card("Mehnat taqsimoti", "Andijon mashina yasaydi, Navoiy oltin qazadi. Keyin almashadi.", 137, "hududlarning turli mahsulot va xizmatlarni", fig="p136-viloyat-markazlari", rule=True),
        card("Ixtisoslashuv", "Hudud o‘ziga keragidan ko‘p chiqaradigan mahsulot.", 137, "hududlarga olib chiqiladigan", rule=True),
        card("Nimaga bog‘liq?", "Tabiat, ishchi, texnika, odat va joylashgan o‘rniga.", 138, "boshqa hududlar bilan savdo", fig="p138-ixtisoslashuv-omillari", rule=True),
        card("6 iqtisodiy rayon", "Toshkent, Farg‘ona, Mirzacho‘l, Zarafshon, Janubiy, Quyi Amudaryo.", 138, "a iqtisodiy rayon", fig="p107-iqtisodiy-rayonlar", rule=True),
        card("Koeffitsiyent", "Mahsulotdagi ulush : aholidagi ulush. 1 dan katta bo‘lsa — ixtisoslashgan.", 139, "koeffitsiyent 1,0 dan yuqori", rule=True),
    ],
    examples=[
        ex("Samarqand va kartoshka", "Aholining 11,4, kartoshkaning 20,1 foizi Samarqandda.", ["20,1 : 11,4 ≈ 1,76.", "1 dan katta."], "Ixtisoslashgan", 139, "Samarqand viloyatida O‘zbekiston aholisining"),
        ex("Samarqand va paxta", "Paxtaning 7,2 foizi shu yerda.", ["7,2 : 11,4 ≈ 0,63.", "1 dan kichik."], "Ixtisoslashmagan", 139, "Samarqand viloyatida O‘zbekiston aholisining"),
    ],
    qs=[
        ch("O‘zbekistonda nechta iqtisodiy rayon bor?", ["6", "12", "14"], ["Xaritadan sanang.", "6."], 138, "a iqtisodiy rayon", fig="p107-iqtisodiy-rayonlar"),
        ch("Aholisi eng ko‘p rayon?", ["Farg‘ona", "Toshkent", "Mirzacho‘l"], ["28,6 foiz.", "Farg‘ona."], 139, "Farg‘ona 28,6 %", fig="c-rayon-aholi"),
        num("Tuxumda ulush 15,4, aholida 11,4 foiz. Koeffitsiyent? (yuzdan birgacha)", "1.35", ["15,4 : 11,4.", "≈ 1,35."], 139, "Samarqand viloyatida O‘zbekiston aholisining"),
        ch("Koeffitsiyent 0,5 chiqdi. Bu nima degani?", ["Bu mahsulotga ixtisoslashmagan", "Eng yaxshi hudud", "Aholisi yo‘q"], ["1 dan kichik.", "Ixtisoslashmagan."], 139, "koeffitsiyent 1,0 dan yuqori"),
        ch("Hudud nega mahsulot almashadi?", ["Hammasini o‘zi yetishtirolmaydi", "Yo‘l bo‘lgani uchun", "Shunday odat"], ["Tabiati har xil.", "Borini sotib, yo‘g‘ini oladi."], 137, "tashqaridan olib kiriladi"),
    ])

lesson("Toshkent shahri",
    figures=[tah, kos, plan, tci, met],
    cards=[
        card("Poytaxt", "1930-yildan. 12 ta tuman. Chirchiq vodiysida.", 140, "yildan buyon mamlakatimiz poytaxti", fig="p141-toshkent-plani", rule=True),
        card("Aholisi", "3 mln 113 ming. Markaziy Osiyoda birinchi.", 142, "Shahar aholisi, 2025- yil", fig="c-toshkent-aholi", rule=True),
        card("Shahar kengaymoqda", "Chapda 1991-, o‘ngda 2020-yil. Yonida Yangi Toshkent qurilmoqda.", 141, "Toshkent shahri kengayib bormoqda", fig="p140-toshkent-kosmosdan", rule=True),
        card("Iqtisodiyoti", "Mamlakat mahsulotining deyarli 20 foizi shu yerda.", 142, "sanoatidagi ulushi deyarli 20", fig="p142-tashkent-city", rule=True),
        card("Transport tuguni", "Metro, ikki vokzal, xalqaro aeroport.", 142, "xalqaro aeroport mavjud", fig="p118-metro", rule=True),
    ],
    examples=[
        ex("Zichlik", "3 113 ming kishi, 450 km² yer. Taxminan necha kishi?", ["3 113 000 : 450 ≈ 6 900.", "Aniqroq maydon bilan 7 156."], "≈ 7 ming kishi/km²", 142, "Aholining o‘rtacha zich"),
        ex("Necha marta ko‘paydi?", "1950: 755 ming. 2025: 3 113 ming.", ["3 113 : 755 ≈ 4,1."], "≈ 4 marta", 142, "155 755 964 1385", fig="c-toshkent-aholi"),
    ],
    qs=[
        ch("Toshkent qaysi daryo vodiysida?", ["Chirchiq", "Zarafshon", "Surxondaryo"], ["Bo‘zsuv ham shundan.", "Chirchiq."], 140, "Chirchiq daryosi vodiysida joylashgan"),
        num("2020: 2 572, 2025: 3 113 ming kishi. Necha ming qo‘shildi?", "541", ["3 113 − 2 572.", "541."], 142, "2234 2572 3113", unit="ming", fig="c-toshkent-aholi"),
        ch("Shahar tumanlari soni?", ["12", "14", "6"], ["Planda ko‘ring.", "12."], 140, "dudiy jihatdan 12 ta tumandan", fig="p141-toshkent-plani"),
        ch("Eski shahar mahallalari qayerda?", ["Shimoli-g‘arbda", "Janubda", "Sharqda"], ["Chorsu tomon.", "Shimoli-g‘arb."], 143, "shimoli-g‘arbiy hududlari (Eski"),
        ch("Shahar nega tez o‘sdi?", ["Yo‘llar, zavodlar, o‘qish joylari", "Dengiz bo‘yida", "Oltin koni bor"], ["Yo‘llar kesishgan joy.", "Ish va o‘qish."], 140, "rivojlanishiga uning geografik o‘rni"),
    ])

lesson("Toshkent viloyati",
    figures=[tv, agl],
    cards=[
        card("O‘rni", "Shimoli-sharqda. 15 tuman, markazi — Nurafshon.", 144, "mamlakatimizning shimoli-sharqiy", fig="p145-toshkent-viloyati", rule=True),
        card("Tabiati", "Shimolda G‘arbiy Tyanshan, janubda tekislik. Suvi: Chirchiq, Ohangaron.", 144, "Chirchiq va Ohangaron daryolarining", rule=True),
        card("Boyligi", "Angren — ko‘mir. Olmaliq — mis va oltin.", 144, "Angren mamlakatimizdagi eng yi", rule=True),
        card("Zavodlari", "Olmaliq — mis, Bekobod — po‘lat, Chirchiq — o‘g‘it.", 146, "Bekobod shahridagi", rule=True),
        card("Shahar atrofi", "Toshkent yonida sabzavot, meva, parranda.", 146, "Toshkent shahriga tutash tumanlarda", fig="p119-aglomeratsiya", rule=True),
        card("Mayatnik qatnov", "Ko‘pchilik ertalab Toshkentga boradi, kechqurun qaytadi.", 146, "shahriga qatnashi tebranma", rule=True),
    ],
    examples=[
        ex("Xaritani o‘qiymiz", "Xaritada binafsha rang shimolda. Bu nima?", ["U yerda baland tog‘.", "Qo‘riqlanadigan yer."], "Qo‘riqlanadigan tabiat", 145, "alohida muhofaza etiladigan tabiiy", fig="p145-toshkent-viloyati"),
        ex("Zichlik", "3 109 ming kishi, 15,14 ming km².", ["3 109 : 15,14 ≈ 205."], "205 kishi/km²", 145, "hududga 205 kishiga teng"),
    ],
    qs=[
        ch("Eng yirik ko‘mir koni?", ["Angren", "Bekobod", "Chinoz"], ["Ohangaron vodiysida.", "Angren."], 144, "Angren mamlakatimizdagi eng yi"),
        ch("Olmaliq nima bilan mashhur?", ["Mis", "Sholi", "Neft"], ["Kon-metallurgiya kombinati.", "Mis."], 144, "Qalmoqqir, Dalneye, Saricheku mis"),
        ch("Po‘lat zavodi qayerda?", ["Bekobodda", "Parkentda", "Qibrayda"], ["O‘zmetkombinat.", "Bekobod."], 146, "Bekobod shahridagi", fig="p145-toshkent-viloyati"),
        ch("Dam olish uchun qaysi tuman mashhur?", ["Bo‘stonliq", "Bo‘ka", "Oqqo‘rg‘on"], ["Chorvoq shu yerda.", "Bo‘stonliq."], 146, "Bo‘stonliq va Parkent tumanlarida"),
        ch("Viloyatdan Farg‘ona vodiysiga yo‘l nega muhim?", ["Vodiyni qolgan hududlar bilan bog‘laydi", "Dengizga olib chiqadi", "Eng qisqa ko‘cha"], ["Tog‘ orqali o‘tadi.", "Vodiyni bog‘laydi."], 144, "boshqa viloyatlarni Farg‘ona vodiysi"),
    ])

lesson("Farg‘ona viloyati",
    figures=[fa],
    cards=[
        card("O‘rni", "Vodiyning janubida. 15 tuman, 9 shahar.", 147, "Farg‘ona vodiysining janubiy", fig="p148-fargona", rule=True),
        card("Eksklav", "Boshqa davlat yeri bilan o‘ralgan bo‘lagimiz: So‘x, Shohimardon.", 147, "hududidan ajralgan va boshqa davlat", rule=True),
        card("Suv va yer", "Soylar tog‘dan tushib, yelpig‘ich shaklida unumdor yer yasagan.", 148, "soylar konussimon yoyilmalarni", rule=True),
        card("Neft", "Birinchi neft koni — Chimyon.", 148, "Mamlakatimizdagi birinchi ishga", rule=True),
        card("Sanoati", "Farg‘ona — o‘g‘it va neft. Quvasoy — sement. Marg‘ilon — mato.", 149, "neftni qayta ishlash korxonalari, Quvasoy", rule=True),
        card("Aholisi", "4 mln 145 ming. Soni va zichligi bo‘yicha ikkinchi.", 149, "ikkinchi o‘rinda turadi. Aholining", rule=True),
    ],
    examples=[
        ex("Zichlik", "4 145 ming kishi, 6,76 ming km².", ["4 145 : 6,76 ≈ 613."], "613 kishi/km²", 149, "zichligi 1 km2 ga 613"),
        ex("So‘xga borish", "So‘xga borayotgan odam qaysi davlat yerini ko‘radi?", ["So‘x atrofi — Qirg‘iziston.", "Xaritada u janubda alohida."], "Qirg‘iziston", 147, "So‘x va Shohimardon eksklav", fig="p148-fargona"),
    ],
    qs=[
        ch("Qaysi biri eksklav?", ["Shohimardon", "Qo‘qon", "Marg‘ilon"], ["Alohida bo‘lak.", "Shohimardon."], 147, "So‘x va Shohimardon eksklav", fig="p148-fargona"),
        ch("Sement zavodi qaysi shaharda?", ["Quvasoy", "Marg‘ilon", "Qo‘qon"], ["Ohaktosh yaqin.", "Quvasoy."], 149, "neftni qayta ishlash korxonalari, Quvasoy"),
        ch("Birinchi neft koni?", ["Chimyon", "Gazli", "Muruntov"], ["Farg‘ona viloyatida.", "Chimyon."], 148, "neft koni – Chimyon"),
        ch("Viloyatning shimolida nima bor?", ["Yozyovon cho‘li", "Oloy tizmasi", "Orol dengizi"], ["Shimoli past va quruq.", "Yozyovon."], 147, "da Qoraqalpoq va Yozyovon", fig="p148-fargona"),
        ch("Bog‘lar qayerda ko‘p?", ["Janubda, tog‘ etagida", "Shimolda, cho‘lda", "Hech qayerda"], ["Salqin va qiya yer.", "Janubda."], 149, "janubiy qismlarida bog‘dorchilik"),
    ])

lesson("Andijon viloyati",
    figures=[an, zich, anu, asa],
    cards=[
        card("O‘rni", "Eng sharqda. Qirg‘iziston bilan chegaradosh. Markazi — Andijon.", 150, "ka sharqiy qismida joylashgan", fig="p151-andijon", rule=True),
        card("Eng zich viloyat", "1 km² da 805 kishi.", 150, "805 kishiga to‘g‘ri", fig="c-viloyat-zichlik", rule=True),
        card("Boyligi", "Qazilmasi kam. Asosiy boylik — unumdor yer va Qoradaryo suvi.", 150, "tabiiy boyliklari unumdor", rule=True),
        card("Mashinasozlik", "Asakada avtomobil zavodi. Viloyat sanoatining 60 foizidan ko‘pi.", 152, "Asaka avtomobil zavodi", fig="p132-asaka", rule=True),
        card("Dalasi", "Meva, sabzavot, pilla bo‘yicha birinchi.", 152, "vorlar, sabzavotlar, pilla", fig="c-andijon-ulush", rule=True),
    ],
    examples=[
        ex("Meva", "Aholining 9,2, mevaning 21,4 foizi Andijonda.", ["21,4 : 9,2 ≈ 2,3."], "K ≈ 2,3 — ixtisoslashgan", 152, "foizi istiqomat qilishini", fig="c-andijon-ulush"),
        ex("Zavod va shaharcha", "Asakada mashina zavodi bor. Yonida yana nima ochiladi?", ["Mashinaga oyna, o‘rindiq, chiroq kerak.", "Ehtiyot qism zavodlari."], "Ehtiyot qism zavodlari", 152, "ehtiyot qismlarini yetkazib"),
    ],
    qs=[
        ch("Aholisi eng zich viloyat?", ["Andijon", "Navoiy", "Buxoro"], ["805 kishi.", "Andijon."], 150, "805 kishiga to‘g‘ri", fig="c-viloyat-zichlik"),
        ch("Avtomobil zavodi qaysi shaharda?", ["Asaka", "Xonobod", "Shahrixon"], ["Xaritada eng katta halqa.", "Asaka."], 152, "Asaka avtomobil zavodi", fig="p151-andijon"),
        num("Uzum ulushi 4,6, aholi 9,2 foiz. Koeffitsiyent?", "0.5", ["4,6 : 9,2.", "0,5."], 152, "foizi istiqomat qilishini", fig="c-andijon-ulush"),
        ch("Asaka tumanida nima ekilmaydi?", ["Paxta", "Kartoshka", "Sabzavot"], ["Yagona shunday tuman.", "Paxta."], 152, "Asaka tumani viloyatning paxta"),
        ch("Andijon suv ombori qaysi daryoda?", ["Qoradaryo", "Amudaryo", "Chirchiq"], ["Sharqda.", "Qoradaryo."], 150, "Qoradaryoda Andijon suv"),
    ])

lesson("Namangan viloyati",
    figures=[na],
    cards=[
        card("O‘rni", "Vodiyning shimolida. 11 qishloq tumani. Markazi — Namangan.", 153, "Farg‘ona vodiysining shimoliy", fig="p154-namangan", rule=True),
        card("Yer shakli", "Janubi past, shimoli-g‘arbi tog‘. Qamchiq dovoni shu yerda.", 153, "Toshkent viloyati bilan bog‘laydigan Qamchiq", rule=True),
        card("Eng shaharlashgan", "Aholining 64,9 foizi shaharda — birinchi o‘rin.", 154, "Viloyatda shahar aholisining", rule=True),
        card("Namangan shahri", "713 ming kishi. Toshkentdan keyin ikkinchi.", 154, "Tosh kentdan keyingi", rule=True),
        card("Sanoati", "Mato, oziq-ovqat, elektr. To‘raqo‘rg‘onda issiqlik stansiyasi.", 155, "energiyasining asosiy qismi", rule=True),
        card("Dam olish", "Chortoq, Nanay, G‘ova — tog‘ etagida.", 155, "Chortoq, Kosonsoy, Nanay", rule=True),
    ],
    examples=[
        ex("Qishloqda necha kishi?", "3 131,7 ming kishi, 35,1 foizi qishloqda.", ["3 131,7 · 0,351 ≈ 1 099."], "≈ 1,1 mln", 154, "qishloq aholisining salmog‘i"),
        ex("Tog‘ va aholi", "Yeri vodiyda eng katta, aholisi esa eng kam. Nega?", ["Shimoli-g‘arbi tog‘.", "Tog‘da kam yashaladi."], "Tog‘ ko‘p", 154, "tog‘li yerlarining nisbatan"),
    ],
    qs=[
        ch("Shahar aholisi ulushi eng yuqori viloyat?", ["Namangan", "Xorazm", "Buxoro"], ["64,9 foiz.", "Namangan."], 154, "Viloyatda shahar aholisining"),
        ch("Qamchiq dovoni qaysi tizmada?", ["Qurama", "Oloy", "Nurota"], ["Toshkent viloyati bilan chegara.", "Qurama."], 153, "ma tizmalari viloyatning shimoli-g‘arbidan"),
        ch("Paxta qaysi tumanda ko‘p ekiladi?", ["Mingbuloq", "Yangiqo‘rg‘on", "Chortoq"], ["Janubdagi tekislik.", "Mingbuloq."], 155, "Mingbuloq, Pop, Norin", fig="p154-namangan"),
        ch("Yangiqo‘rg‘on nima bilan mashhur?", ["Meva va uzum", "Sholi", "Ko‘mir"], ["Tog‘ etagi, salqin.", "Bog‘lar."], 155, "Yangiqo‘rg‘on meva va uzum"),
        num("O‘zbekistonning 82,7 mlrd kVt·soat elektridan 8 foizi shu yerda. Necha mlrd? (o‘ndan birgacha)", "6.6", ["82,7 · 0,08 = 6,616.", "≈ 6,6."], 155, "elektr energiyasining 8 foi", unit="mlrd"),
    ])

lesson("Hududlarni taqqoslaymiz",
    figures=[kh, km, hs],
    cards=[
        card("Hosildorlik", "Hosil : maydon. 1 gektardan necha sentner.", 156, "kartoshkaning hosildorligini", rule=True),
        card("Kim ko‘p yig‘di?", "Andijon: 456,6 ming t. Farg‘ona: 386,6.", 156, "Namangan va Farg‘ona viloyatlarida", fig="c-kartoshka-hosili", rule=True),
        card("Kim ko‘p ekdi?", "Farg‘ona: 16,4 ming ga. Lekin hosili Andijondan kam.", 156, "ming gektar ekin maydoniga", fig="c-kartoshka-maydoni", rule=True),
        card("Aholi hisobi", "Yangi son = eski + tug‘ilgan − o‘lgan + kelgan − ketgan.", 157, "Tug‘ilganlar soni O‘lganlar", rule=True),
        card("Savdo", "Toshkent shahri importi qolganlardan bir necha marta ko‘p.", 157, "tashqi savdo aylanmasi va balansini", fig="c-hudud-savdo", rule=True),
    ],
    examples=[
        ex("Namangan, 2024", "362 ming t kartoshka, 8,3 ming ga yer.", ["362 : 8,3 ≈ 43,6 t.", "43,6 · 10 = 436 sentner."], "436 s/ga", 156, "natijani 10 ga ko‘paytirgan", fig="c-kartoshka-maydoni"),
        ex("Toshkent shahri aholisi", "3 040,8 ming. Tug‘ildi 68,2, o‘ldi 16,7, keldi 92,1, ketdi 71,6.", ["68,2 − 16,7 = 51,5.", "92,1 − 71,6 = 20,5.", "3 040,8 + 51,5 + 20,5."], "3 112,8 ming", 157, "Toshkent shahri 3040,8 68,2"),
    ],
    qs=[
        ch("Farg‘onada 2024-yil: 386,6 ming t, 16,4 ming ga. Hosildorlik?", ["≈ 236 s/ga", "≈ 436 s/ga", "≈ 24 s/ga"], ["386,6 : 16,4 ≈ 23,6 t.", "× 10 = 236."], 156, "natijani 10 ga ko‘paytirgan"),
        ch("2024: Namangan 436, Andijon 349, Farg‘ona 236 s/ga. Yerdan kim unumli foydalandi?", ["Namangan", "Farg‘ona", "Andijon"], ["Eng katta sonni toping.", "Namangan."], 156, "kartoshkaning hosildorligini"),
        num("Toshkent viloyati: eksport 1 918,4, import 3 978,2 mln dollar. Saldo?", "-2059.8", ["1 918,4 − 3 978,2.", "−2 059,8."], 157, "tashqi savdo aylanmasi va balansini", unit="mln", fig="c-hudud-savdo"),
        num("Andijonda 86,3 ming tug‘ildi, 17,8 ming o‘ldi. Tabiiy ko‘payish necha ming?", "68.5", ["86,3 − 17,8.", "68,5."], 157, "Andijon viloyati ? 86,3", unit="ming"),
        ch("Farg‘ona ko‘p ekib, kam oldi. Sababi nima bo‘lishi mumkin?", ["Suv, urug‘ yoki o‘g‘it yetmagan", "Yeri kichik bo‘lgan", "Aholisi kam bo‘lgan"], ["Maydon katta edi.", "Demak, bir gektardan kam."], 156, "o‘rtacha arifmetik qiymatini", fig="c-kartoshka-maydoni"),
    ])

lesson("Sirdaryo viloyati",
    figures=[si, sis],
    cards=[
        card("O‘rni", "Sirdaryoning chap qirg‘og‘i. 8 tuman. Markazi — Guliston.", 158, "mi chap sohilida joylashgan", fig="p159-sirdaryo", rule=True),
        card("Tekis yer", "Qurish oson. Ammo suv oqib ketmaydi, yer sho‘rlanadi.", 158, "Bunday relyef uy-joy qurilishi", rule=True),
        card("Yangi viloyat", "1950–1970-yillarda cho‘l ochildi. Odamlar vodiydan ko‘chib keldi.", 158, "migratsiya jarayonlari natijasida", rule=True),
        card("Aholisi", "931 ming — eng kam.", 159, "aholi soni bo‘yicha oxirgi o‘rinda", rule=True),
        card("Shirin", "Eng yirik elektr stansiyamiz — Sirdaryo IES.", 159, "Sirdaryo IES bilan", fig="c-sirdaryo-sanoat", rule=True),
        card("Dalasi", "Paxta, g‘alla, poliz, baliq. Yaylov kam, chorva kam.", 160, "qishloq xo‘jaligi paxta, g‘alla", rule=True),
    ],
    examples=[
        ex("Shirin ulushi", "Viloyat sanoati 18 208, Shirin 7 258 mlrd so‘m.", ["7 258 : 18 208 ≈ 0,40."], "≈ 40 foiz", 160, "Shirin sh. 7258", fig="c-sirdaryo-sanoat"),
        ex("Sharq va g‘arb", "Sharqida aholi zich, g‘arbida siyrak. Nega?", ["Sharqi oldinroq ochilgan.", "U yerda shaharlar ulgurib qurilgan."], "Oldinroq o‘zlashtirilgan", 159, "yerlar nisbatan oldinroq"),
    ],
    qs=[
        ch("Sirdaryo IES qayerda?", ["Shirin", "Guliston", "Baxt"], ["Viloyat sanoatining 40 foizi.", "Shirin."], 159, "Shirin shahrida joylashgan", fig="c-sirdaryo-sanoat"),
        ch("Aholisi eng kam viloyat?", ["Sirdaryo", "Andijon", "Jizzax"], ["931 ming.", "Sirdaryo."], 159, "aholi soni bo‘yicha oxirgi o‘rinda"),
        ch("Yer nega sho‘rlanadi?", ["Juda tekis, suv turib qoladi", "Dengiz yaqin", "Tog‘ baland"], ["Nishab kichik.", "Suv bug‘lanadi, tuz qoladi."], 158, "ning o‘ta kichikligi sizot"),
        ch("Qo‘ychilik nega kam?", ["Yaylov kam", "Suv yo‘q", "Sovuq"], ["Yer ekinga ochilgan.", "Yaylov qolmagan."], 160, "Tabiiy yaylovlar, o‘tloqlar"),
        ch("Viloyatni sug‘oradigan kanal?", ["Janubiy Mirzacho‘l", "Amu-Buxoro", "Katta Farg‘ona"], ["Xaritada janubda.", "Janubiy Mirzacho‘l."], 158, "Janubiy Mirzacho‘l", fig="p159-sirdaryo"),
    ])

lesson("Jizzax viloyati",
    figures=[ji, jy, zom],
    cards=[
        card("O‘rni", "Mamlakat markazida. 12 tuman.", 161, "O‘zbekistonning markazida joy", fig="p162-jizzax", rule=True),
        card("Uch xil yer", "Janubi — tog‘, sharqi — Mirzacho‘l, shimoli — Qizilqum va Aydarko‘l.", 163, "ta yirik qismga bo‘linadi", rule=True),
        card("Lalmi yurt", "Tog‘ etagida yomg‘ir suvi bilan bug‘doy, arpa ekiladi.", 162, "Lalmi yerlarda asosan arpa", fig="c-jizzax-yer", rule=True),
        card("Avtomobil zavodi", "G‘allaorolda. Viloyatning eng yirik korxonasi.", 162, "Jizzax avtomobil zavodi", rule=True),
        card("Zomin", "Archazor, toza havo, sanatoriy.", 163, "betakror archazorlar bilan", fig="p126-zomin", rule=True),
    ],
    examples=[
        ex("G‘allaorol", "Sug‘oriladigan 5,9, lalmi 78,5 ming ga. Lalmi ulushi?", ["5,9 + 78,5 = 84,4.", "78,5 : 84,4 ≈ 0,93."], "≈ 93 foiz", 163, "allaorol 5, 9 78,5", fig="c-jizzax-yer"),
        ex("Do‘stlik nega teskari?", "Do‘stlikda lalmi yer 0.", ["U tekis Mirzacho‘lda.", "Yomg‘ir kam, kanal bor."], "Faqat sug‘oriladi", 163, "Do‘stlik 33, 5 0, 0", fig="c-jizzax-yer"),
    ],
    qs=[
        ch("Lalmi yer nima bilan sug‘oriladi?", ["Yomg‘ir va qor suvi", "Kanal", "Quduq"], ["Sug‘orilmaydi.", "Yomg‘ir."], 162, "lalmi dehqonchilik rivojlangan"),
        ch("Bizdagi eng yirik ko‘llar tizimi?", ["Aydarko‘l-Arnasoy", "Dengizko‘l", "Sariqamish"], ["Jizzax shimolida.", "Aydar-Arnasoy."], 161, "Aydarko‘l-Arnasoy ko‘llar", fig="p162-jizzax"),
        num("Zominda sug‘oriladigan 17, lalmi 39,8 ming ga. Jami necha ming?", "56.8", ["17 + 39,8.", "56,8."], 163, "Zomin 17, 0 39,8", unit="ming ga", fig="c-jizzax-yer"),
        ch("Marjonbuloqdan nima qazib olinadi?", ["Oltin", "Neft", "Tuz"], ["G‘allaorol tomonda.", "Oltin."], 161, "Marjonbuloqdan oltin"),
        ch("Jizzaxda dehqonchilikning hamma turi bor. Nega?", ["Tog‘i ham, cho‘li ham bor", "Aholisi eng ko‘p", "Dengizga yaqin"], ["Yer shakli har xil.", "Tog‘, tekislik, cho‘l."], 163, "ta yirik qismga bo‘linadi"),
    ])

lesson("Samarqand viloyati",
    figures=[sa, sas, say],
    cards=[
        card("O‘rni", "Markazda, Zarafshon bo‘yida. Ko‘p yo‘l kesishgan.", 164, "viloyatining markaziy qismini", fig="p165-samarqand", rule=True),
        card("Eng ko‘p aholi", "4 mln 297 ming — birinchi.", 165, "yillik o‘sish sur‘ati", rule=True),
        card("Ikki daryo oralig‘i", "Zarafshon Oqdaryo va Qoradaryoga bo‘linadi. O‘rtasi — Miyonqol.", 164, "Miyonqol nomli o‘ziga xos", rule=True),
        card("Sanoati", "Oziq-ovqat — 39 foiz. Yana avtobus va MAN yuk mashinasi.", 166, "sanoati salkam 40", fig="c-samarqand-sanoat", rule=True),
        card("Uzum va kartoshka", "Uzumimizning 36, kartoshkaning 20 foizi.", 166, "uzumning 36 foizi", rule=True),
        card("Sayyohlar shahri", "Registon va Go‘ri Amir. Xalqaro turizm markazi.", 166, "xalqaro va ichki turizm", fig="p101-sayyohlar", rule=True),
    ],
    examples=[
        ex("Oziq-ovqat ulushi", "Jami 45 407,9, oziq-ovqat 17 625,3 mlrd so‘m.", ["17 625,3 : 45 407,9 ≈ 0,388."], "≈ 39 foiz", 167, "Oziq-ovqat sanoati 802,9", fig="c-samarqand-sanoat"),
        ex("Uzumga ixtisoslashganmi?", "Aholi ulushi 11,4, uzum 36 foiz.", ["36 : 11,4 ≈ 3,2."], "Ha, juda kuchli", 166, "uzumning 36 foizi"),
    ],
    qs=[
        ch("Aholisi eng ko‘p viloyat?", ["Samarqand", "Farg‘ona", "Andijon"], ["4,3 mln.", "Samarqand."], 165, "yillik o‘sish sur‘ati"),
        ch("MAN yuk mashinasi qayerda yig‘iladi?", ["Jomboyda", "Urgutda", "Nurobodda"], ["Samarqand yonida.", "Jomboy."], 166, "tumanida esa yuk avtomobillari"),
        ch("Aholisi eng ko‘p qishloq tumani?", ["Urgut", "Paxtachi", "Qo‘shrabot"], ["572,6 ming kishi.", "Urgut."], 165, "Urgut tumani aholi soni"),
        ch("Qorako‘l qo‘yi qayerda boqiladi?", ["Nurobodda", "Toyloqda", "Jomboyda"], ["Cho‘l va adir yaylovi.", "Nurobod."], 166, "xususan, qorako‘lchilik", fig="p165-samarqand"),
        ch("Samarqand o‘rni nega qulay?", ["Janub, g‘arb, sharq yo‘llari kesishadi", "Dengiz bo‘yida", "Chegarada"], ["Markazda.", "Yo‘llar kesishadi."], 164, "hududidan o‘tgan transport yo‘llari"),
    ])

lesson("Qishloqdan katta shahargacha",
    figures=[pir, qis],
    cards=[
        card("To‘rt pog‘ona", "Qishloqlar eng ko‘p, katta shaharlar eng kam.", 169, "piramidaga Toshkent viloyatidagi", fig="p169-manzilgohlar", rule=True),
        card("Yuqoriga chiqsak", "Shahar kattaroq, xizmat ko‘proq, orasi uzoqroq.", 169, "Xizmat ko‘rsatish turlarining soni", rule=True),
        card("Uch xil qishloq", "A — soy bo‘ylab. B — to‘g‘ri ko‘chali, reja bilan. D — cho‘lda tarqoq.", 169, "Kosmosdan olingan aholi manzilgohlari", fig="p169-qishloqlar-kosmosdan", rule=True),
        card("Nega har xil?", "Tog‘da yer va suv tor joyda. Tekislikda keng. Cho‘lda quduqlar uzoq.", 169, "ularning shakllanishiga ta‘sir", rule=True),
    ],
    examples=[
        ex("Kosmosdan qaraymiz", "Uylar uzun chiziq bo‘lib joylashgan. Bu qayer?", ["Soy bo‘ylab qurilgan.", "Atrofi tog‘."], "Tog‘ qishlog‘i", 169, "Kosmosdan olingan aholi manzilgohlari", fig="p169-qishloqlar-kosmosdan"),
        ex("Kinoteatr qayerda?", "Piramidaning qaysi qavatida?", ["Ko‘p tomoshabin kerak.", "Yuqori qavat."], "Shaharda", 169, "Xizmat ko‘rsatish turlarining soni", fig="p169-manzilgohlar"),
    ],
    qs=[
        ch("Qaysi manzilgoh eng ko‘p?", ["Qishloq", "Katta shahar", "Shaharcha"], ["Piramidaning pasti.", "Qishloq."], 169, "piramidaga Toshkent viloyatidagi", fig="p169-manzilgohlar"),
        ch("Ko‘chalari to‘g‘ri qishloq qayerda?", ["Yangi ochilgan tekislikda", "Tog‘ darasida", "Muzlikda"], ["Reja bilan qurilgan.", "Tekislik."], 169, "Kosmosdan olingan aholi manzilgohlari", fig="p169-qishloqlar-kosmosdan"),
        ch("Cho‘lda uylar nega tarqoq?", ["Suv va yaylov uzoq-uzoqda", "Yer qimmat", "Yomg‘ir ko‘p"], ["Chorvaga katta yaylov kerak.", "Shuning uchun tarqoq."], 169, "ularning shakllanishiga ta‘sir"),
        ch("Shahar kattalashsa, xizmat turlari…", ["ko‘payadi", "kamayadi", "o‘zgarmaydi"], ["Talab ko‘p.", "Ko‘payadi."], 169, "Xizmat ko‘rsatish turlarining soni"),
        ch("Urbanizatsiya kuchaysa, qaysi qavat kattalashadi?", ["Shaharlar", "Qishloqlar", "Hech qaysi"], ["Odam shaharga ko‘chadi.", "Shaharlar."], 169, "rbanizatsiya jarayonining jadal", fig="p169-manzilgohlar"),
    ])

lesson("Navoiy viloyati",
    figures=[nv, nyh, mur],
    cards=[
        card("Eng katta viloyat", "Mamlakatning to‘rtdan biri. 8 tuman.", 170, "bekiston maydonining 1/4", fig="p171-navoiy", rule=True),
        card("Kam aholi", "1 km² da 10 kishi. Ko‘p joyi — Qizilqum.", 171, "zichligi 1 km² ga 10 kishi", rule=True),
        card("Eng past nuqta", "Mingbuloq botig‘i: dengiz sathidan 12 m past.", 170, "Mingbuloq botig‘i (-12 m)", rule=True),
        card("Boyligi", "Oltin (Muruntov), uran, kumush, marmar (G‘ozg‘on).", 170, "Muruntov oltin koni", fig="p053-muruntov", rule=True),
        card("Sanoat kuchi", "Mahsulotining 76 foizi — sanoat va qurilish.", 173, "Sanoat va qurilish 76,3", fig="c-navoiy-yhm", rule=True),
        card("Resurs shaharlar", "Zarafshon, Uchquduq — kon yonida paydo bo‘lgan.", 172, "Zarafshon, Uchquduq, G‘ozg‘on", rule=True),
    ],
    examples=[
        ex("Necha marta ko‘p?", "Sanoat 76,3, qishloq xo‘jaligi 10,7 foiz.", ["76,3 : 10,7 ≈ 7,1."], "≈ 7 marta", 173, "Sanoat va qurilish 76,3", fig="c-navoiy-yhm"),
        ex("Zichlik", "1 094,7 ming kishi, 111,1 ming km².", ["1 094,7 : 111,1 ≈ 9,9."], "≈ 10 kishi/km²", 171, "zichligi 1 km² ga 10 kishi"),
    ],
    qs=[
        ch("Maydoni eng katta viloyat?", ["Navoiy", "Sirdaryo", "Andijon"], ["111 ming km².", "Navoiy."], 170, "bekiston maydonining 1/4"),
        ch("Muruntovdan nima olinadi?", ["Oltin", "Ko‘mir", "Neft"], ["Dunyodagi yiriklardan.", "Oltin."], 170, "Muruntov oltin koni", fig="p053-muruntov"),
        ch("Aholi qayerda to‘plangan?", ["Zarafshon bo‘yida", "Qizilqumda", "Tog‘ cho‘qqisida"], ["Suv bor joyda.", "Janubda."], 171, "Aholi Zarafshon daryosi havzasidagi", fig="p171-navoiy"),
        ch("Viloyat dalasida asosiy tarmoq?", ["Qorako‘lchilik", "Sholichilik", "Baliqchilik"], ["Cho‘l yaylovi keng.", "Qorako‘l qo‘yi."], 172, "qorako‘lchilikka ixtisoslashgan"),
        ch("Navoiy erkin iqtisodiy zonasi nima uchun?", ["Sarmoya jalb qilish uchun", "Hayvonlarni asrash uchun", "Dam olish uchun"], ["Quruvchiga soliq yengil.", "Zavodlar keladi."], 172, "jadal iqtisodiy-ijtimoiy rivojlantirish"),
    ])

lesson("Buxoro viloyati",
    figures=[bu, qor, bes],
    cards=[
        card("O‘rni", "Qizilqum janubida, Zarafshonning quyi qismida. 11 tuman.", 174, "Zarafshon daryosining quyi oqimida", fig="p175-buxoro", rule=True),
        card("Ikki voha", "Buxoro va Qorako‘l. Deyarli hamma odam shu yerda.", 174, "Buxoro va Qorako‘l vohalarini", rule=True),
        card("Suvi", "Amu-Buxoro kanali. Suv pastdan nasos bilan ko‘tariladi.", 174, "kanaliga suv nasos stansiyalari", rule=True),
        card("Neft va gaz", "Gazli — gaz. Qorovulbozor — neft zavodi.", 175, "Buxoro neftni qayta ishlash", fig="p139-qorovulbozor", rule=True),
        card("Dalasi", "Paxta, pilla, uzum, qorako‘l teri.", 176, "paxta, uzum, pilla, qorako‘l", rule=True),
        card("Qadimiy shahar", "Butun dunyodan sayyoh keladi.", 176, "Buxoro shahri boy tarixiy-madaniy", fig="p150-buxoro-eski", rule=True),
    ],
    examples=[
        ex("Zichlik", "2 077 ming kishi, 40,22 ming km².", ["2 077 : 40,22 ≈ 51,6."], "≈ 52 kishi/km²", 175, "hududga 52 kishini"),
        ex("Voha va cho‘l", "O‘rtacha 52 kishi. Vohada ham 52 mi?", ["Cho‘l deyarli bo‘sh.", "Hamma vohada."], "Yo‘q, ancha ko‘p", 175, "sug‘oriladigan hududlarda yuqori", fig="p175-buxoro"),
    ],
    qs=[
        ch("Neft zavodi qayerda?", ["Qorovulbozorda", "G‘ijduvonda", "Vobkentda"], ["Viloyat sanoatining 2/5 qismi.", "Qorovulbozor."], 176, "Qorovulbozor tumaniga to‘g‘ri", fig="p139-qorovulbozor"),
        ch("Amu-Buxoro kanalida nasos nega kerak?", ["Daryo dalalardan past", "Suv sho‘r", "Kanal tor"], ["Suv o‘zi tepaga chiqmaydi.", "Nasos ko‘taradi."], 174, "Amudaryo nisbatan past"),
        ch("Cho‘lda nima bilan shug‘ullanadi?", ["Yaylov chorvachiligi", "Sholichilik", "Bog‘dorchilik"], ["Suv kam, o‘t bor.", "Qo‘y boqiladi."], 176, "cho‘llarida cho‘l-yaylov"),
        ch("Aholi nega sharqda yashaydi?", ["U yerda suv va voha bor", "U yerda dengiz bor", "U yer salqin tog‘"], ["Zarafshon kelib tugaydi.", "Voha."], 174, "Buxoro va Qorako‘l vohalarini", fig="p175-buxoro"),
        num("5 ta teng qismdan 2 tasi Qorovulbozorniki. Bu necha foiz?", "40", ["2 : 5 = 0,4.", "40."], 176, "Qorovulbozor tumaniga to‘g‘ri", unit="%"),
    ])

lesson("Qashqadaryo viloyati",
    figures=[qa, sho],
    cards=[
        card("O‘rni", "Janubda. Sharqi — Hisor tog‘i, g‘arbi — Qarshi cho‘li.", 177, "timizning janubida joylashgan", fig="p178-qashqadaryo", rule=True),
        card("Gaz va neft yurti", "Zaxirasi va qazib olish bo‘yicha birinchi.", 177, "qazib olinishi bo‘yicha mamlaka", rule=True),
        card("Zavodlari", "Sho‘rtan, Muborak — gaz. Tallimarjon — elektr. Dehqonobod — kaliy o‘g‘it.", 178, "Dehqonobod kaliy zavodi", fig="p047-shortan", rule=True),
        card("Suvi", "Qashqadaryo kam. Amudaryodan Qarshi kanali nasos bilan olib keladi.", 177, "kanalga nasos stansiyalari yordamida", rule=True),
        card("Dalasi", "Paxta, qoramol, qo‘y-echki bo‘yicha birinchi.", 179, "paxta yetishtirish, qoramollar", rule=True),
        card("Shahrisabz", "Tog‘ oralig‘idagi qadimiy shahar.", 179, "Shahrisabz va Qarshi shaharlaridagi", rule=True),
    ],
    examples=[
        ex("Yil davomida o‘sish", "3 639 ming kishi, yiliga 2,4 foiz tabiiy o‘sish.", ["3 639 · 0,024 ≈ 87."], "≈ 87 ming kishi", 178, "tabiiy o‘sish koeffitsiyenti 2,4"),
        ex("Zavod nega shu yerda?", "Sho‘rtan gaz-kimyo majmuasi nega aynan shu yerda?", ["Gaz koni yonida.", "Uzoqqa tashish shart emas."], "Xomashyoga yaqin", 178, "gaz-kimyo majmuasi, Muborak", fig="p047-shortan"),
    ],
    qs=[
        ch("Gaz eng ko‘p qaysi viloyatdan olinadi?", ["Qashqadaryo", "Namangan", "Jizzax"], ["Sho‘rtan, Muborak.", "Qashqadaryo."], 178, "daryo viloyatidan qazib olinadi"),
        ch("Lalmi bug‘doy qayerda ekiladi?", ["Sharqda, tog‘ etagida", "G‘arbda, cho‘lda", "Kanal ichida"], ["Tog‘da yomg‘ir ko‘p.", "Sharqda."], 179, "chorvachiligi, lalmikor dehqonchilik", fig="p178-qashqadaryo"),
        ch("Qarshi kanali suvni qayerdan oladi?", ["Amudaryodan", "Sirdaryodan", "Aydarko‘ldan"], ["Nasos bilan.", "Amudaryo."], 177, "Amudaryodan suv oladigan Qar"),
        ch("Shahrisabz qayerda joylashgan?", ["Tog‘ oralig‘idagi botiqda", "Cho‘l o‘rtasida", "Amudaryo bo‘yida"], ["Kitob-Shahrisabz botig‘i.", "Tog‘ oralig‘i."], 177, "Kitob-Shahrisabz tog‘ oraliq"),
        ch("Dehqonoboddan nima chiqadi?", ["Kaliy o‘g‘iti", "Avtomobil", "Oltin"], ["Tuz konlari bor.", "Kaliy."], 178, "Dehqonobod kaliy zavodi"),
    ])

lesson("Surxondaryo viloyati",
    figures=[su, kop, mev],
    cards=[
        card("Eng janub", "Tojikiston, Afg‘oniston, Turkmaniston bilan chegaradosh. Markazi — Termiz.", 180, "nubida joylashgan viloyatdir", fig="p181-surxondaryo", rule=True),
        card("Eng baland nuqta", "Hazrati Sulton — 4643 m, Hisor tog‘ida.", 180, "cho‘qqisi (4643 m)", rule=True),
        card("Issiq iqlim", "Shimoldan tog‘ to‘sadi. Hosil boshqa joydan oldin pishadi.", 182, "Viloyat iqlimining nisbatan", rule=True),
        card("Mevasi", "Anor, anjir, limon, uzum.", 182, "Surxondaryo anjir, anor", fig="p154-mevalar", rule=True),
        card("Janubga darvoza", "Termiz ko‘prigi Afg‘onistonga, undan okeanga yo‘l ochadi.", 180, "Hind okeaniga chiqish imkonini", fig="p151-termiz-koprik", rule=True),
        card("Sanoati kam", "Mamlakat sanoatining 1,6 foizi. Ko‘mir — Sharg‘unda.", 182, "mahsulotlarining 1,6 foizigina", rule=True),
    ],
    examples=[
        ex("Aholi o‘sishi", "2 945 ming kishi, tabiiy o‘sish 2,5 foiz — eng yuqori.", ["2 945 · 0,025 ≈ 74."], "≈ 74 ming kishi", 181, "tabiiy o‘sish koeffitsiyenti 2,5"),
        ex("Erta pomidor", "Aprelda pomidor nega Surxondan keladi?", ["Janubda, issiq.", "Tog‘ sovuqni to‘sadi."], "Oldin pishadi", 182, "hududlarga nisbatan oldinroq pishadi"),
    ],
    qs=[
        ch("O‘zbekistonning eng baland cho‘qqisi?", ["Hazrati Sulton", "Beshtor", "Adelunga"], ["4643 m.", "Hazrati Sulton."], 180, "cho‘qqisi (4643 m)"),
        ch("Limon nega Surxondaryoda o‘sadi?", ["Qishi iliq", "Qishi qorli", "Yozi salqin"], ["Subtropik iqlim.", "Iliq qish."], 180, "subtropik iqlim xususiyatlari", fig="p154-mevalar"),
        ch("Viloyatning Afg‘oniston bilan chegarasi qaysi daryo?", ["Amudaryo", "Sirdaryo", "Zarafshon"], ["Janubda.", "Amudaryo."], 180, "janubdan Amudaryo orqali"),
        ch("Sharg‘undan nima olinadi?", ["Toshko‘mir", "Oltin", "Gaz"], ["Shimolda, tog‘da.", "Ko‘mir."], 180, "Sharg‘un va Boysun konlaridan", fig="p181-surxondaryo"),
        ch("Sug‘oriladigan yerlar qayerda?", ["Surxon va Sherobod vodiysida", "Hisor cho‘qqisida", "Bobotog‘da"], ["Daryo bo‘yida.", "Vodiyda."], 182, "Sug‘oriladigan yerlar asosan Surxondaryo", fig="p181-surxondaryo"),
    ])

lesson("Xorazm viloyati",
    figures=[xo, kha, xiv, shl],
    cards=[
        card("O‘rni", "Amudaryoning quyi oqimi. 11 tuman. Markazi — Urganch.", 183, "orazm viloyati Amudaryoning quyi", fig="p184-xorazm", rule=True),
        card("Yer-suvi", "Yer daryo loyqasidan. Unumdor, lekin sho‘rlanadi.", 183, "Amudaryoning allyuvial yotqiziqlaridan", rule=True),
        card("Sholi va qovun", "Suv, tekis yer, issiq. Gurvak qovuni mashhur.", 185, "Amudaryo suvi, tekis relyef", fig="p162-sholi", rule=True),
        card("Yangi zavod", "Pitnakda yengil avtomobil yig‘iladi. Xivada gilam to‘qiladi.", 185, "yengil avtomobil va maxsus", fig="p185-khorezm-auto", rule=True),
        card("Xiva", "Ichan qal’a — ochiq osmon ostidagi muzey. UNESCO ro‘yxatida.", 184, "ochiq osmon ostidagi", fig="p165-xiva", rule=True),
        card("Qishloq ko‘p", "Faqat 33 foizi shaharda — eng kam ko‘rsatkich.", 184, "shahar aholisining salmog‘i", rule=True),
    ],
    examples=[
        ex("Zichlik", "2 032,4 ming kishi, 6,05 ming km².", ["2 032,4 : 6,05 ≈ 336."], "336 kishi/km²", 184, "zichligi – 336 kishi"),
        ex("Ikki bo‘lak", "Xaritada viloyat ikki qism. Kichigi nima?", ["Amudaryoning o‘ng qirg‘og‘i.", "Cho‘l-yaylov yeri."], "Tuproqqal‘a massivi", 183, "qal‘a massividir", fig="p184-xorazm"),
    ],
    qs=[
        ch("Sholi uchun eng kerakli narsa?", ["Ko‘p suv", "Baland tog‘", "Sovuq yoz"], ["Dala suvda turadi.", "Suv."], 185, "Amudaryo suvi, tekis relyef", fig="p162-sholi"),
        ch("Ichan qal’a qaysi shaharda?", ["Xivada", "Urganchda", "Pitnakda"], ["Muzey-shahar.", "Xiva."], 184, "Ichanqal‘a majmuasi", fig="p165-xiva"),
        num("2 032 ming kishining 33 foizi shaharda. Necha ming? (butun son)", "671", ["2 032 · 0,33 = 670,56.", "≈ 671."], 184, "shahar aholisining salmog‘i", unit="ming"),
        ch("Viloyatda qaysi foydali qazilma bor?", ["Ohaktosh va gil", "Neft", "Oltin"], ["Qurilish materiallari.", "Ohaktosh, gil."], 183, "Foydali qazilmalardan ohaktosh"),
        ch("Amudaryo Xorazmda nega toshadi?", ["Qirg‘og‘i past", "Dengiz ko‘tariladi", "Muzlik yonida"], ["Yer tekis.", "Suv chiqib ketadi."], 183, "qirg‘oqlari past, shu sababli"),
    ])

lesson("Qoraqalpog‘iston Respublikasi",
    figures=[qq, oto],
    cards=[
        card("O‘rni", "Shimoli-g‘arbda. 16 tuman. Poytaxti — Nukus.", 186, "Poytaxti – Nukus shahrida", fig="p187-qoraqalpogiston", rule=True),
        card("O‘z boshqaruvi", "Jo‘qorg‘i Kenges va Vazirlar Kengashi ishlaydi.", 186, "Kenges va Vazirlar Kengashi", rule=True),
        card("To‘rt xil yer", "Ustyurt platosi, Amudaryo deltasi, Qizilqum, Orolqum.", 186, "tosi, sharqida Qizilqum cho‘li", rule=True),
        card("Boyligi", "Gaz, tuz, temir ruda.", 186, "Sulton Uvays tizmasida temir", rule=True),
        card("Kimyo", "Qo‘ng‘irotda soda, Ustyurtda polietilen.", 188, "Qo‘ng‘irot soda zavodida", rule=True),
        card("Qiyinchilik", "Suv kam, Orol qurigan. Shuning uchun aholi sekin ko‘payadi — 1,3 foiz.", 187, "asosan Orolbo‘yidagi noxush", rule=True),
    ],
    examples=[
        ex("Zichlik", "2 029,7 ming kishi, 166,59 ming km².", ["2 029,7 : 166,59 ≈ 12,2."], "≈ 12 kishi/km²", 187, "mamlakat aholisidagi ulushi 5,4"),
        ex("O‘tov", "Cho‘ponlar o‘tovda yashagan. Nega g‘ishtli uyda emas?", ["Yaylovdan yaylovga ko‘chgan.", "O‘tov tez yig‘iladi."], "Ko‘chish oson", 187, "hamda chorvachilik uchun qulay", fig="p166-otov"),
    ],
    qs=[
        ch("Poytaxti qaysi shahar?", ["Nukus", "Urganch", "Mo‘ynoq"], ["342 ming kishi.", "Nukus."], 186, "Poytaxti – Nukus shahrida", fig="p187-qoraqalpogiston"),
        ch("Yagona soda zavodimiz qayerda?", ["Qo‘ng‘irotda", "Chimboyda", "Beruniyda"], ["Tuz va ohaktosh yaqin.", "Qo‘ng‘irot."], 188, "Qo‘ng‘irot soda zavodida"),
        ch("G‘arbida qaysi yer shakli bor?", ["Ustyurt platosi", "Hisor tog‘i", "Farg‘ona vodiysi"], ["Baland tekislik.", "Ustyurt."], 186, "g‘arbiy qismida Ustyurt", fig="p187-qoraqalpogiston"),
        ch("Sug‘orma dehqonchilik nega kam?", ["Suv yetmaydi", "Yer yo‘q", "Sovuq"], ["Amudaryo suvi yuqorida sarflanadi.", "Suv kam."], 187, "Uning yuqori va o‘rta oqimida"),
        ch("Elektrni qaysi stansiya beradi?", ["Taxiatosh IES", "Sirdaryo IES", "Chorvoq GES"], ["Nukus yonida.", "Taxiatosh."], 188, "Taxiatosh IES – Qoraqalpog‘istondagi"),
    ])

lesson("O‘zbekiston bo‘ylab: takrorlash",
    figures=[poy, ray, zich],
    cards=[
        card("Oltin va gaz", "Oltin — Navoiy. Gaz — Qashqadaryo. Mis — Olmaliq.", 190, "uruntov oltin koni", fig="p136-viloyat-markazlari", rule=True),
        card("Mashina", "Asaka — yengil. Jomboy — yuk mashinasi (MAN).", 190, "bekistondagi eng yirik avtomobil", rule=True),
        card("Kimyo va elektr", "Soda — Qo‘ng‘irot. Eng yirik IES — Shirin.", 190, "bekistondagi yagona soda zavodi", rule=True),
        card("Aholi", "Eng ko‘p — Samarqand. Eng zich — Andijon. Eng siyrak — Navoiy.", 189, "aholi zichligi va joylashuvi", fig="c-viloyat-zichlik", rule=True),
        card("Hududni qanday o‘rganamiz?", "Iqlim → suv → aholi → sanoat. Biri ikkinchisiga sabab.", 189, "harorat va yog‘in miqdorining umumiy", rule=True),
    ],
    examples=[
        ex("Topib ko‘ring", "Cho‘l, oltin koni, 1 km² da 10 kishi.", ["Siyrak aholi.", "Muruntov."], "Navoiy", 190, "uruntov oltin koni"),
        ex("Sababni topamiz", "Andijon zich, Navoiy siyrak. Nega?", ["Andijonda suv va unumdor yer.", "Navoiyda — cho‘l."], "Suv va yer", 189, "tabiiy sharoit bilan bog‘liqligi", fig="c-viloyat-zichlik"),
    ],
    qs=[
        ch("Qamchiq dovoni qayerda?", ["Namangan — Toshkent yo‘lida", "Buxoro — Navoiy yo‘lida", "Termiz — Qarshi yo‘lida"], ["Qurama tizmasi.", "Vodiyga yo‘l."], 190, "avtomobil zavodi; • R"),
        ch("Sho‘rtan majmuasi qaysi viloyatda?", ["Qashqadaryo", "Farg‘ona", "Xorazm"], ["Gaz yurti.", "Qashqadaryo."], 190, "rtan gaz-kimyo majmuasi"),
        ch("So‘x qaysi viloyatning eksklavi?", ["Farg‘ona", "Andijon", "Jizzax"], ["Vodiyning janubi.", "Farg‘ona."], 190, "lmaliq kon-metallurgiya"),
        ch("Quyi Amudaryo rayoniga nima kiradi?", ["Xorazm va Qoraqalpog‘iston", "Buxoro va Navoiy", "Jizzax va Sirdaryo"], ["Daryoning quyi oqimi.", "Shimoli-g‘arb."], 189, "aholi zichligi va joylashuvi", fig="p107-iqtisodiy-rayonlar"),
        ch("“Zomin” sanatoriysi qaysi viloyatda?", ["Jizzax", "Buxoro", "Xorazm"], ["Archazor tog‘lar.", "Jizzax."], 190, "tarixiy yodgorligi"),
        ch("Yangi qo‘shni bo‘ldingiz: suvi bor tekis yer. Nima ko‘proq bo‘ladi?", ["Aholi va dehqonchilik", "Muzlik", "Cho‘l"], ["Suv — hayot.", "Odam ko‘p."], 190, "aholi joylashuviga qanday ta‘sir"),
    ])

sys.exit(finish())
