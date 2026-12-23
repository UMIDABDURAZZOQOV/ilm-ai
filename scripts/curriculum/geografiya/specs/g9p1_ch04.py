import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-9/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
start("geo-uz-g9-p1", 4, "Aholi va demografiya", "grade9/g9p1-ch04-aholi.json", first=16)
C = lambda n: ours(B + f"c-{n}.webp")
son = C("aholi-soni"); tab = C("tabiiy-kopayish"); mig = C("migratsiya"); yosh = C("yosh-tarkibi"); pir = C("piramida")
zich = C("zichlik"); sha = C("shaharlar"); ulu = C("shahar-ulushi"); dun = C("dunyo-shahar"); kel = C("kelgan-shahar")
xar = P("aholi-xaritasi", 56, "68,246,541,545")
omil = P("shahar-omillari", 60, "62,52,312,326")
tur = P("migratsiya-turlari", 64, "64,426,342,658")
sab = P("migratsiya-sabablari", 65, "80,430,500,662")
ge1 = P("google-earth-nuqta", 71, "68,446,515,656"); ge2 = P("google-earth-maydon", 72, "68,275,506,462")
agl = ours("geografiya-8b/p119-aglomeratsiya.webp"); qi = ours("geografiya-8b/p026-qishloq-shahar.webp")

lesson("O‘zbekiston aholisining soni va o‘sishi",
    figures=[son, tab, mig],
    cards=[
        card("Hozir necha kishimiz?", "2025-yil boshida 37,5 mln. 28-avgustda 38 mln dan oshdi. Dunyoda 43-o‘rin.", 51, "ton aholisining soni 38 mln kishidan", rule=True),
        card("Tez o‘syapmiz", "1950-yilda 6,2 mln edi. 75 yilda 6 barobar oshdi.", 51, "bekiston aholisi sonining o‘sib borishida", fig="c-aholi-soni", rule=True),
        card("Tabiiy ko‘payish", "Tug‘ilganlar minus vafot etganlar. O‘sishning asosiy sababi shu.", 52, "Aholining tabiiy ko‘payishi", fig="c-tabiiy-kopayish", rule=True),
        card("Mexanik ko‘payish", "Ko‘chib kelganlar minus ko‘chib ketganlar. Buni migratsiya saldosi ham deydi.", 52, "doimiy yashash maqsadida kelgan", rule=True),
        card("Bizda saldo manfiy", "2024-yilda 2 229 kishi keldi, 10 842 kishi ketdi.", 52, "2229 kishi ko‘chib kelgan", fig="c-migratsiya", rule=True),
        card("Ikki so‘z", "Immigratsiya — kirib kelish. Emigratsiya — chiqib ketish.", 52, "Immigratsiya – aholining mamlakatga", rule=True),
    ],
    examples=[
        ex("Tabiiy ko‘payish", "2024-yil: 926,4 ming tug‘ildi, 174,4 ming vafot etdi. Ko‘payish?", ["926,4 − 174,4.", "752."], "752 ming kishi", 52, "Aholining tabiiy ko‘payishi", fig="c-tabiiy-kopayish"),
        ex("Umumiy ko‘payish", "Tabiiy 752 ming, saldo −8,6 ming. Jami?", ["752 − 8,6.", "≈ 743."], "≈ 743 ming kishi", 52, "Migratsiya saldosi manfiyligi sababli"),
    ],
    qs=[
        num("Tug‘ilgan 900 ming, vafot etgan 170 ming. Tabiiy ko‘payish necha ming?", "730", ["900 − 170.", "730."], 52, "Aholining tabiiy ko‘payishi", unit="ming"),
        ch("Aholimiz asosan nimadan ko‘payadi?", ["Tug‘ilishdan", "Chetdan ko‘chib kelishdan", "Hudud kengayishidan"], ["Kelganlar juda kam.", "Tug‘ilish."], 51, "bekiston aholisi sonining o‘sib borishida", fig="c-tabiiy-kopayish"),
        ch("Emigratsiya nima?", ["Mamlakatdan chiqib ketish", "Mamlakatga kirib kelish", "Shahar ichida uy almashtirish"], ["E — tashqariga.", "Chiqib ketish."], 52, "Emigratsiya – aholining mamlakatdan"),
        num("Bir yilda 3 000 kishi keldi, 9 000 kishi ketdi. Saldo?", "-6000", ["3 000 − 9 000.", "−6 000."], 52, "doimiy yashash maqsadida kelgan", unit="kishi"),
        ch("Qaysi yilda eng ko‘p odam ketgan?", ["2021", "2022", "2024"], ["Eng uzun ko‘k ustun.", "2021."], 52, "Mamlakat aholisining soniga faqat tashqi", fig="c-migratsiya"),
        num("1990-yilda 20,2 mln, 2025-yilda 37,5 mln. Necha mln ko‘paydi?", "17.3", ["37,5 − 20,2.", "17,3."], 53, "respublikamiz aholisi 1990–2025-", unit="mln", fig="c-aholi-soni"),
    ])

lesson("Aholining yosh va jins tarkibi",
    figures=[yosh, pir],
    cards=[
        card("Uch yosh guruhi", "Kichiklar — 16 gacha. Ishlash yoshidagilar. Nafaqadagilar.", 54, "mehnatga layoqatli yoshdan kichiklar", fig="c-yosh-tarkibi", rule=True),
        card("Ishlash yoshi", "16 yoshdan boshlanadi. Erkaklarda 60, ayollarda 55 gacha.", 54, "larda 60, ayollarda esa 55", rule=True),
        card("Biz yosh xalqmiz", "O‘rtacha yosh 29,3. Dunyoda — 30,9.", 54, "Yurtimiz aholisining o‘rtacha yoshi", rule=True),
        card("Mehnat resursi", "Ishlay oladigan odamlar. Ishlayotgan nafaqaxo‘r va 14–16 yoshli o‘smir ham kiradi.", 55, "Mehnat resurslari – mehnatga layoqatli", rule=True),
        card("O‘g‘il ko‘p, buvi ko‘p", "O‘g‘il bola ko‘proq tug‘iladi. Lekin ayollar uzoqroq yashaydi.", 55, "davomiyligi erkak- larga nisbatan", fig="c-piramida", rule=True),
        card("130 dan ortiq millat", "O‘zbeklar — 85 foizga yaqin. Yana tojik, qozoq, qoraqalpoq, rus va boshqalar.", 55, "tarkibida o‘zbeklarning ulushi deyarli", rule=True),
    ],
    examples=[
        ex("Piramidani o‘qish", "20–24 yoshlilar 30–34 yoshlilardan kam. Nega?", ["20–24 yoshlilar 2001–2005-yillarda tug‘ilgan.", "O‘shanda kam bola tug‘ilgan."], "Ular tug‘ilgan yillarda tug‘ilish past edi", 57, "yurtimizdagi 30–34 yoshli va 20–24", fig="c-piramida"),
        ex("Yuk qancha?", "100 kishidan 56 tasi ishlash yoshida. Qolgani necha?", ["100 − 56 = 44.", "Ularni 56 kishi boqadi."], "44 kishi", 54, "mehnatga layoqatli yoshdagilar", fig="c-yosh-tarkibi"),
    ],
    qs=[
        num("Aholining 32 foizi kichik, 12 foizi nafaqada. Ishlash yoshida necha foiz?", "56", ["100 − 32 − 12.", "56."], 54, "mehnatga layoqatli yoshdagilar", unit="%", fig="c-yosh-tarkibi"),
        ch("Keksalar orasida kim ko‘proq?", ["Ayollar", "Erkaklar", "Teng"], ["Ayollar uzoqroq yashaydi.", "Piramida tepasiga qarang."], 55, "davomiyligi erkak- larga nisbatan", fig="c-piramida"),
        ch("Piramidaning pasti keng bo‘lsa, bu nimani bildiradi?", ["Bolalar ko‘p", "Keksalar ko‘p", "Aholi kamayyapti"], ["Pastda — 0–4 yosh.", "Bolalar ko‘p."], 55, "da yaqqol ko‘rinadi", fig="c-piramida"),
        ch("Kim mehnat resursiga kiradi?", ["Ishlayotgan nafaqaxo‘r", "5 yoshli bola", "Chet eldagi sayyoh"], ["Ishlayaptimi? Ha.", "Demak, kiradi."], 55, "Mehnat resurslari – mehnatga layoqatli"),
        ch("Qirg‘izlar qaysi viloyatda ko‘proq yashaydi?", ["Andijonda", "Xorazmda", "Buxoroda"], ["Qirg‘iziston yonida.", "Andijon."], 55, "Andijon, Farg‘ona va Jizzax viloyatlarida"),
        ch("Dunyoga nisbatan aholimiz qanday?", ["Yoshroq", "Keksaroq", "Xuddi shunday"], ["29,3 va 30,9 yosh.", "Yoshroq."], 54, "Yurtimiz aholisining o‘rtacha yoshi"),
    ])

lesson("Aholi zichligi va joylashuvi",
    figures=[xar, zich],
    cards=[
        card("Zichlik", "Aholi soni : maydon. 1 kv. km ga necha kishi to‘g‘ri keladi.", 56, "hududga qancha aholi to‘g‘ri kelishini", rule=True),
        card("O‘rtacha 84", "Butun yurt bo‘yicha 1 kv. km ga 84 kishi.", 57, "aholi zichligi 84 kishi", rule=True),
        card("Eng zich", "Andijon — 805. Keyin Farg‘ona, Namangan, Xorazm. U yerda suv va unumdor yer bor.", 57, "viloyatlarida bu ko‘rsatkich eng yuqori", fig="c-zichlik", rule=True),
        card("Eng siyrak", "Navoiy — 10, Qoraqalpog‘iston — 12. Katta qismi cho‘l.", 57, "ton Respublikasida (12 kishi", fig="c-zichlik", rule=True),
        card("Soni bo‘yicha", "4 mln dan ko‘p: Samarqand va Farg‘ona. 1 mln dan kam: faqat Sirdaryo.", 56, "viloyat – Sirdaryo", fig="p056-aholi-xaritasi", rule=True),
    ],
    examples=[
        ex("Zichlikni hisoblang", "Xorazm: 2 032 ming kishi, 6,05 ming kv. km.", ["2 032 : 6,05 ≈ 336."], "336 kishi", 57, "maydoni esa quyidagi jadvalda", fig="c-zichlik"),
        ex("Odam ko‘p, lekin siyrak?", "Qoraqalpog‘istonda 2 mln kishi, zichlik esa 12. Nega?", ["Maydoni 166,6 ming kv. km.", "Odamlar katta yerga taralgan."], "Maydoni juda katta", 57, "ton Respublikasida (12 kishi", fig="p056-aholi-xaritasi"),
    ],
    qs=[
        num("Viloyatda 600 000 kishi, maydoni 4 000 kv. km. Zichlik?", "150", ["600 000 : 4 000.", "150."], 56, "hududga qancha aholi to‘g‘ri kelishini", unit="kishi"),
        ch("Eng zich viloyat?", ["Andijon", "Navoiy", "Buxoro"], ["805 kishi.", "Andijon."], 57, "viloyatlarida bu ko‘rsatkich eng yuqori", fig="c-zichlik"),
        ch("Navoiyda nega odam siyrak?", ["Katta qismi cho‘l", "Yeri juda kichik", "Tog‘lari baland"], ["Qizilqum shu yerda.", "Suv kam."], 57, "maydonining katta qismini cho‘llar"),
        ch("Aholisi eng kam viloyat?", ["Sirdaryo", "Samarqand", "Farg‘ona"], ["930,8 ming.", "Sirdaryo."], 56, "viloyat – Sirdaryo", fig="p056-aholi-xaritasi"),
        ch("Odamlar qayerga ko‘proq joylashadi?", ["Daryo vodiysiga", "Tik tog‘ga", "Qumli cho‘lga"], ["Suv va yer kerak.", "Vodiy."], 56, "qismi daryo vodiylarida, tog‘oldi"),
        num("1990-yilda 20 200 ming kishi, maydon 448,9 ming kv. km. Zichlik ≈ necha? (butun son)", "45", ["20 200 : 448,9.", "≈ 45."], 57, "respublikamizda aholi zichligi", unit="kishi"),
    ])

lesson("Shahar va qishloq",
    figures=[sha, omil, qi],
    cards=[
        card("Asosiy farq — ish", "Qishloqda dehqonchilik va chorva. Shaharda zavod, savdo, xizmat.", 58, "Asosiy farq aholi bandligi bilan", rule=True),
        card("Necha dona?", "120 shahar, 1 059 shaharcha, 10 987 qishloq va ovul. 2025-yil.", 58, "120 ta shahar, 1059 ta shaharcha", rule=True),
        card("Shaharlar kattaligi", "50 minggacha — kichik. 100 mingdan — katta. 1 mln dan — millioner.", 59, "shaharlar (1 000 000 kishi va undan", rule=True),
        card("Bitta millioner", "Toshkent — 3,1 mln. Keyin Namangan va Samarqand.", 59, "si o‘rta, 11 tasi katta", fig="c-shaharlar", rule=True),
        card("Shahar qayerda paydo bo‘ladi?", "Yo‘l, suv, kon, zavod, qulay iqlim bor joyda.", 59, "jihatdan ularning geografik o‘rni", fig="p060-shahar-omillari", rule=True),
        card("Qishloq — suv yonida", "Daryo, kanal, buloq atrofida. Cho‘lda qishloq kam va kichik.", 60, "ariq, buloq, quduq singari suv manbalari", fig="p026-qishloq-shahar", rule=True),
    ],
    examples=[
        ex("Qaysi toifa?", "Nukusda 342 ming kishi. Bu qanday shahar?", ["Yirik: 250–500 ming.", "342 shu oraliqda."], "Yirik shahar", 59, "yirik (250 000 – 500 000 kishi)", fig="c-shaharlar"),
        ex("Zarafshon nega qurilgan?", "Cho‘l o‘rtasida shahar paydo bo‘ldi. Sabab nima?", ["Yonida Muruntov oltin koni.", "Ishchilarga uy kerak bo‘lgan."], "Oltin koni", 59, "jihatdan ularning geografik o‘rni", fig="p060-shahar-omillari"),
    ],
    qs=[
        ch("Shahar bilan qishloqning asosiy farqi?", ["Odamlarning ishi", "Havoning rangi", "Uylarning yoshi"], ["Kim nima ish qiladi?", "Bandlik."], 58, "Asosiy farq aholi bandligi bilan"),
        ch("Yurtimizda nechta millioner shahar bor?", ["1 ta", "3 ta", "6 ta"], ["Faqat Toshkent.", "1 ta."], 59, "si o‘rta, 11 tasi katta", fig="c-shaharlar"),
        ch("80 ming kishilik shahar qanday?", ["O‘rta", "Kichik", "Katta"], ["50–100 ming.", "O‘rta."], 59, "o‘rta (50 000 – 100 000 kishi)"),
        ch("Ikkinchi yirik shahar qaysi?", ["Namangan", "Buxoro", "Nukus"], ["713 ming.", "Namangan."], 59, "si o‘rta, 11 tasi katta", fig="c-shaharlar"),
        ch("Ko‘p qishloq nega kanal yonida?", ["Suv kerak", "Baliq sotish uchun", "Havo sovuq"], ["Dala va uyga suv.", "Suv yonida yashash oson."], 60, "ariq, buloq, quduq singari suv manbalari"),
        ch("Ovul deb nimani aytamiz?", ["Olis cho‘ldagi kichik qishloqni", "Katta shahar mahallasini", "Zavod shaharchasini"], ["Qoraqalpog‘iston, Navoiy, Buxoro.", "Cho‘l qishlog‘i."], 58, "cho‘l hududlaridagi kichik qishloqlar"),
    ])

lesson("Urbanizatsiya",
    figures=[dun, ulu, agl],
    cards=[
        card("Urbanizatsiya nima?", "Shahar aholisining ulushi ortishi. Lotincha «urbs» — shahar.", 62, "shahar aholisi soni va ulushining o‘sishi", rule=True),
        card("Dunyoda", "1800-yilda 3 foiz shaharda edi. 2024-yilda — 58 foiz.", 61, "yil ma‘lumotlariga ko‘ra, shaharlarda jahon", fig="c-dunyo-shahar", rule=True),
        card("Bizda", "1940-yilda 24,5 foiz. 2025-yilda 51 foiz.", 61, "85 yil davomida shahar aholisi", fig="c-shahar-ulushi", rule=True),
        card("Shahar qanday o‘sadi?", "Yangi shahar quriladi. Qishloq shaharchaga aylanadi. Odamlar ko‘chib keladi.", 62, "aholining qishloqlardan shaharlarga ko‘chib", rule=True),
        card("Aglomeratsiya", "Katta shahar va atrofidagi joylar bir butun bo‘lib yashaydi. Odamlar har kuni qatnaydi.", 62, "bog‘langan yirik shaharlar", fig="p119-aglomeratsiya", rule=True),
        card("Yaxshi va yomon tomoni", "Yaxshi: ish, o‘qish, shifoxona. Yomon: tirbandlik, tutun, qimmat uy.", 63, "ishlash, o‘qish, turli xizmatlardan", rule=True),
    ],
    examples=[
        ex("Ulushni toping", "Viloyatda 2 mln kishi, 1 mln i shaharda. Urbanizatsiya darajasi?", ["1 : 2 = 0,5."], "50 foiz", 61, "jami aholi tarkibidagi shahar joylarida"),
        ex("Toshkent necha foiz o‘sdi?", "1990-yil — 2 151 ming, 2025-yil — 3 113 ming.", ["3 113 − 2 151 = 962.", "962 : 2 151 ≈ 0,45."], "≈ 45 foiz", 63, "aholisi 2025-yilga kelib 1990"),
    ],
    qs=[
        ch("Urbanizatsiya darajasi nima bilan o‘lchanadi?", ["Shahar aholisining ulushi bilan", "Binolar balandligi bilan", "Mashinalar soni bilan"], ["Foiz.", "Shahar aholisi ulushi."], 61, "jami aholi tarkibidagi shahar joylarida"),
        num("Viloyatda 3 mln kishi, shaharda 1,2 mln. Necha foiz?", "40", ["1,2 : 3 = 0,4.", "40."], 61, "jami aholi tarkibidagi shahar joylarida", unit="%"),
        ch("Dunyo aholisining yarmi qachon shaharda yashay boshladi?", ["2010-yil atrofida", "1900-yilda", "1800-yilda"], ["2000-yil — 47 foiz.", "2010-yil — 50 foiz."], 61, "dunyo bo‘yicha, jumladan, O‘zbekistonda", fig="c-dunyo-shahar"),
        ch("Aglomeratsiya nima?", ["Katta shahar va bog‘langan atrofi", "Bitta kichik qishloq", "Ikki davlat ittifoqi"], ["Toshkent va atrofi.", "Birga yashaydigan hudud."], 62, "bog‘langan yirik shaharlar", fig="p119-aglomeratsiya"),
        ch("Qaysi biri katta shaharning muammosi?", ["Tirbandlik", "Ish kamligi", "Maktab yo‘qligi"], ["Mashina ko‘p.", "Tirbandlik."], 63, "ishlash, o‘qish, turli xizmatlardan"),
    ])

lesson("Migratsiya",
    figures=[tur, sab],
    cards=[
        card("Migratsiya", "Odamning boshqa hududga ko‘chishi. Doimiy yoki vaqtincha.", 64, "bir hududdan boshqa hududga doimiy", fig="p064-migratsiya-turlari", rule=True),
        card("Ichki va tashqi", "Viloyatdan viloyatga — ichki. Boshqa davlatga — tashqi.", 64, "boshqa davlatga ko‘chish tushuniladi", fig="p064-migratsiya-turlari", rule=True),
        card("Mavsumiy", "Bahorda dalaga boradi, kuzda qaytadi.", 64, "Mavsumiy migratsiya ko‘proq qishloq", rule=True),
        card("Vaxtali", "Olis konda 15 kun ishlaydi, 15 kun uyda dam oladi.", 65, "bilan almashib mehnat qilish nazarda", rule=True),
        card("Mayatniksimon", "Har kuni shaharga ishga borib keladi. Soat mayatnigidek.", 65, "kunlik va haftalik tartibda kechadi", rule=True),
        card("Eng ko‘p sabab — ish", "Dunyoda 304 mln migrant bor. Eng ko‘pi AQSHda — 52,4 mln.", 65, "rantlar soni 304 million kishini", fig="p065-migratsiya-sabablari", rule=True),
    ],
    examples=[
        ex("Qaysi tur?", "Bekzod Chirchiqda yashaydi, har kuni Toshkentga ishga boradi.", ["Kechqurun qaytadi.", "Har kuni takrorlanadi."], "Mayatniksimon", 65, "kunlik va haftalik tartibda kechadi", fig="p064-migratsiya-turlari"),
        ex("Sababi nima?", "Orol qurigani uchun oila ko‘chib ketdi. Bu qaysi sabab?", ["Tabiat buzilgan.", "Ekologik sabab."], "Ekologik", 65, "Ekologik (tabiiy) migratsiya tabiiy", fig="p065-migratsiya-sabablari"),
    ],
    qs=[
        ch("Andijondan Navoiyga ko‘chish — qaysi migratsiya?", ["Ichki", "Tashqi", "Mayatniksimon"], ["Davlat o‘zgarmadi.", "Ichki."], 64, "yatdan boshqa viloyatga ko‘chish esa"),
        ch("Ustyurtda 15 kun ishlab, 15 kun uyda bo‘lish — bu nima?", ["Vaxtali", "Mavsumiy", "Doimiy"], ["Navbat bilan ishlash.", "Vaxtali."], 66, "davo - mida korxona yotoqxonasidan"),
        ch("Urush tufayli ko‘chish qaysi sabab?", ["Siyosiy", "Oilaviy", "Iqtisodiy"], ["Urush — siyosat.", "Siyosiy."], 65, "Siyosiy migratsiya urush yoki"),
        ch("Eng ko‘p migrant qaysi davlatda?", ["AQSH", "Germaniya", "Fransiya"], ["52,4 mln.", "AQSH."], 65, "Shtatlari (52,4 mln kishi)"),
        ch("Bir mahalla ichida uy almashtirish migratsiyami?", ["Yo‘q", "Ha, ichki", "Ha, mavsumiy"], ["Hudud o‘zgarmadi.", "Migratsiya emas."], 64, "Bitta manzilgoh ichidagi"),
        ch("Shaharga ko‘chishning ijtimoiy sababi?", ["Yaxshi maktab va shifoxona", "Suv tanqisligi", "Yuqori maosh"], ["Maosh — iqtisodiy, suv — tabiiy.", "Maktab — ijtimoiy."], 65, "keng imkoniyatlar; • tibbiy xizmat", fig="p065-migratsiya-sabablari"),
    ])

lesson("Migratsiya qonunlari va «markaz–chekka»",
    figures=[kel],
    cards=[
        card("Qisqa yo‘l", "Ko‘pchilik yaqin joyga ko‘chadi. Uzoqqa ketgan esa katta shaharni tanlaydi.", 67, "Migrantlar ko‘proq qisqa masofalarga", rule=True),
        card("Zinapoya", "Qishloq → kichik shahar → katta shahar → poytaxt.", 67, "kichik shaharlardan katta shaharlarga", rule=True),
        card("Teskari oqim", "Bir qismi doim orqaga qaytadi.", 67, "mos holda teskari yo‘nalishdagi", rule=True),
        card("Kim ko‘chadi?", "Asosan ishlash yoshidagilar. Yo‘l va transport yaxshilansa, ko‘chish ko‘payadi.", 67, "ko‘proq mehnatga layoqatli yoshdagilar", rule=True),
        card("Markaz va periferiya", "Markazda pul, zavod, universitet to‘planadi. Chekka hudud xomashyo va ishchi beradi.", 68, "chekka, olis) hududlarni ajratish", rule=True),
        card("Bizda markaz", "2024-yilda faqat Toshkent shahri va viloyatiga kelgan ko‘p, ketgan kam.", 68, "hududlarda ijobiy migratsiya saldosi", fig="c-kelgan-shahar", rule=True),
    ],
    examples=[
        ex("Toshkent saldosi", "92 145 kishi keldi, 71 616 kishi ketdi.", ["92 145 − 71 616 = 20 529.", "Musbat."], "+20 529 kishi", 68, "Toshkent shahri 92145 71616", fig="c-kelgan-shahar"),
        ex("Qashqadaryo saldosi", "11 109 keldi, 17 819 ketdi.", ["11 109 − 17 819 = −6 710.", "Manfiy — odamlar markazga ketyapti."], "−6 710 kishi", 68, "Qashqadaryo 11109 17819"),
    ],
    qs=[
        num("Namangan: 3 314 keldi, 5 355 ketdi. Saldo?", "-2041", ["3 314 − 5 355.", "−2 041."], 68, "Namangan 3314 5355", unit="kishi"),
        ch("Qaysi hududda saldo musbat?", ["Toshkent viloyatida", "Samarqandda", "Buxoroda"], ["32 434 keldi, 28 856 ketdi.", "Toshkent viloyati."], 68, "Toshkent 32434 28856"),
        ch("Ravenshtayn fikricha, qishloqdan chiqqan avval qayerga boradi?", ["Kichik shaharga", "To‘g‘ri poytaxtga", "Chet elga"], ["Zinapoya qoidasi.", "Kichik shahar."], 67, "kichik shaharlardan katta shaharlarga"),
        ch("Periferiya nima?", ["Chekka, sekin rivojlangan hudud", "Poytaxt markazi", "Chegara posti"], ["Markazning teskarisi.", "Chekka hudud."], 68, "chekka, olis) hududlarni ajratish"),
        ch("Kim ko‘proq ko‘chadi?", ["Yosh ishchilar", "Keksalar", "Bog‘cha bolalari"], ["Ish izlaydi.", "Ishlash yoshidagilar."], 67, "ko‘proq mehnatga layoqatli yoshdagilar"),
    ])

lesson("Mahallam aholisini o‘rganaman",
    figures=[ge1, ge2],
    cards=[
        card("stat.uz", "Rasmiy sayt. Tug‘ilish, ko‘chish, aholi soni — har tuman bo‘yicha.", 69, "vebsaytidan olish mumkin", rule=True),
        card("Google Earth", "Mahallangizni kosmosdan ko‘rasiz. Nuqtaning koordinatasi va balandligi chiqadi.", 71, "hallangizni yiriklashtirib", fig="p071-google-earth-nuqta", rule=True),
        card("Aholini taxmin qilish", "Xonadonlar soni × bir xonadondagi kishilar.", 72, "Xonadonlarda yashovchi", rule=True),
        card("Maydonni o‘lchash", "«Masofa va maydon» tugmasi. Chegarani nuqtalab chiqasiz.", 72, "hallangiz chegaralarini nuqtalar", fig="p072-google-earth-maydon", rule=True),
        card("Zichlik", "Aholini maydonga bo‘lasiz.", 72, "Buning uchun aholi sonini hudud", rule=True),
    ],
    examples=[
        ex("Mahalla zichligi", "400 xonadon, har birida 5 kishi. Maydon 0,5 kv. km.", ["400 · 5 = 2 000 kishi.", "2 000 : 0,5 = 4 000."], "4 000 kishi / kv. km", 72, "Buning uchun aholi sonini hudud"),
        ex("Ko‘p qavatli uy", "9 qavat, 2 yo‘lak, har qavatda 4 xonadon. O‘rtacha 4 kishi.", ["9 · 2 · 4 = 72 xonadon.", "72 · 4 = 288."], "288 kishi", 72, "uni qavatlar soniga ko‘paytirish"),
    ],
    qs=[
        num("250 xonadon, har birida 4 kishi. Jami necha kishi?", "1000", ["250 · 4.", "1 000."], 72, "Xonadonlarda yashovchi", unit="kishi"),
        num("Mahallada 3 000 kishi, maydoni 0,6 kv. km. Zichlik?", "5000", ["3 000 : 0,6.", "5 000."], 72, "Buning uchun aholi sonini hudud", unit="kishi"),
        ch("Aholi haqidagi rasmiy raqam qayerda?", ["stat.uz saytida", "O‘yin ilovasida", "Reklama taxtasida"], ["Statistika qo‘mitasi.", "stat.uz."], 69, "vebsaytidan olish mumkin"),
        ch("Mahallada kichik bolalar ko‘p. Eng avval nima kerak?", ["Bog‘cha", "Qariyalar uyi", "Aeroport"], ["Bolalar yoshi — 3–6.", "Bog‘cha."], 70, "ko‘rsatish muassasalariga (bog‘cha"),
        ch("Google Earth nimani ko‘rsatmaydi?", ["Odamlarning yoshini", "Nuqta koordinatasini", "Joy balandligini"], ["Yosh — statistika ishi.", "Xaritada ko‘rinmaydi."], 71, "hallangizni yiriklashtirib", fig="p071-google-earth-nuqta"),
    ])

sys.exit(finish())
