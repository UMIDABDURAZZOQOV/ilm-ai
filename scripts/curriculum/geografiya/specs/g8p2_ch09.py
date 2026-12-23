import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8b/"
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
start("geo-uz-g8-p2", 9, "Zarafshon va Janubiy rayonlar", "grade8/g8p2-ch09-zarafshon-janubiy.json", first=51)
zr = P("zarafshon-rayoni", 138, "54,78,164,263")
qor = P("qorovulbozor", 139, "284,44,433,137")
sm = P("samarqand", 140, "54,248,450,548")
bux_ = P("buxoriy", 143, "292,373,434,536")
nvs = P("navoiy-salmogi", 145, "299,303,434,513")
nv = P("navoiy", 146, "54,42,450,342")
nvm = P("navoiy-mahsulot", 147, "46,42,418,157")
bxs = P("buxoro-salmogi", 148, "54,330,170,518")
bx = P("buxoro", 149, "37,42,433,314")
bxe = P("buxoro-eski", 150, "54,42,198,130")
jan = P("janubiy-rayon", 151, "334,80,434,222")
kop = P("termiz-koprik", 151, "297,397,434,532")
qds = P("qashqadaryo-salmogi", 153, "299,307,434,516")
mev = P("mevalar", 154, "54,43,209,173")
qd = P("qashqadaryo", 155, "37,256,434,547")
qdm = P("qashqadaryo-mahsulot", 156, "54,42,451,164")
sxs = P("surxondaryo-salmogi", 157, "299,304,434,513")
suri = P("surxon-suri", 158, "54,436,257,566")
sx = P("surxondaryo", 159, "37,42,433,354")
ter = P("termiz", 160, "54,422,209,538")

lesson("Zarafshon iqtisodiy rayoni",
    figures=[zr, qor],
    cards=[
        card("Tarkibi", "Samarqand, Buxoro va Navoiy viloyatlari.", 138, "Buxoro va Navoiy viloyatlari hududidan", fig="p138-zarafshon-rayoni", rule=True),
        card("Vodiy va cho‘l", "Katta qismi — Qizilqum. Odamlar Zarafshon bo‘yida yashaydi.", 138, "Maydonining asosiy qismi tekislik", fig="p138-zarafshon-rayoni", rule=True),
        card("Suv yetmaydi", "Amudaryo suvi nasoslar bilan 64 metr yuqoriga chiqariladi.", 138, "Suvni 64 metr balanddagi", rule=True),
        card("Boyliklari", "Gaz — Gazli. Oltin — Muruntov. Volfram — Ingichka.", 138, "Muruntov oltin koni", rule=True),
        card("Qorovulbozor", "Yiliga 5 mln tonna neftni qayta ishlay oladi.", 139, "yiliga 5 mln tonna neftni", fig="p139-qorovulbozor", rule=True),
        card("Cho‘l chorvasi", "Qorako‘l qo‘yi va tuyalarning yarmidan ko‘pi shu yerda.", 139, "qorako‘l qo‘ylarning va tuyalarning", rule=True),
    ],
    examples=[
        ex("Nega nasos kerak?", "Amudaryo pastda, Buxoro dalasi balandda.", ["Suv o‘zi yuqoriga chiqmaydi.", "Nasos 64 metr ko‘taradi."], "Suvni ko‘tarish uchun", 138, "Suvni 64 metr balanddagi"),
        ex("Kuniga qancha neft?", "Zavod yiliga 5 mln tonna qayta ishlasa, kuniga-chi? (365 kun)", ["5 000 000 : 365.", "≈ 13 700."], "Taxminan 13 700 tonna", 139, "yiliga 5 mln tonna neftni", fig="p139-qorovulbozor"),
    ],
    qs=[
        ch("Bu rayonga qaysi viloyat kirmaydi?", ["Qashqadaryo", "Samarqand", "Buxoro", "Navoiy"], ["Xaritada uch shahar bor.", "Qashqadaryo — Janubiy rayonda."], 138, "Buxoro va Navoiy viloyatlari hududidan", fig="p138-zarafshon-rayoni"),
        ch("Muruntovda nima bor?", ["Oltin", "Gaz", "Ko‘mir", "Tuz"], ["Dunyodagi eng katta konlardan.", "Oltin."], 138, "Muruntov oltin koni"),
        ch("Navoiy IES nima bilan ishlaydi?", ["Tabiiy gaz", "Shamol", "Yog‘och"], ["Gaz koni yaqin.", "Gaz."], 139, "IES tabiiy gaz bilan"),
        ch("Buxoroga suv qaysi daryodan ham keltiriladi?", ["Amudaryo", "Norin", "Chirchiq"], ["Zarafshon suvi yetmaydi.", "Amu–Buxoro kanali."], 138, "Buxoro mashina kanallari"),
        num("Nasos suvni 64 m ga ko‘taradi. 16 metrli uylar bo‘lsa, nechta uy balandligi?", "4", ["64 : 16.", "4."], 138, "Suvni 64 metr balanddagi", unit="uy"),
    ])

lesson("Samarqand viloyati",
    figures=[sm, bux_],
    cards=[
        card("O‘rni", "Zarafshonning o‘rta oqimi. Uch tomoni tog‘ — sovuq shamol kam kiradi.", 140, "sovuq havo oqimini birmuncha", fig="p140-samarqand", rule=True),
        card("Zarafshon", "Muzdan suv oladi, yozda to‘ladi. Suvining 90 foizi dalaga ketadi.", 141, "Uning 90 foiz suvi", rule=True),
        card("Aholisi eng ko‘p", "Viloyatlar ichida birinchi. 2017-yilda 3,7 mln, hozir 4 mln dan oshgan.", 140, "yetakchi o‘rinlardan birida turadi", rule=True),
        card("Dala va chorva", "Uzum, meva, g‘alla. Qoramol soni bo‘yicha birinchi. Urgut — tamaki.", 142, "mollar soni jihatidan viloyat", fig="p140-samarqand", rule=True),
        card("SamAvto", "Isuzu avtobus va yuk mashinalari yig‘iladi.", 142, "avtoma- shinalari ishlab", rule=True),
        card("Samarqand shahri", "2 750 yoshda. Ipak yo‘lining markazi, Amir Temur poytaxti.", 143, "shaharning yoshi 2750", fig="p143-buxoriy", rule=True),
    ],
    examples=[
        ex("Nega vodiyda zich?", "Vodiyda 250 kishi, tog‘da 15–20 kishi bir kv. km da.", ["Vodiyda suv, yo‘l va unumdor yer bor.", "Tog‘da ekin joyi oz."], "Yashash oson", 141, "km ga 250 va undan", fig="p140-samarqand"),
        ex("Shahar qachon paydo bo‘lgan?", "2007-yilda 2 750 yoshi nishonlangan.", ["2 750 − 2 007 = 743."], "Miloddan avvalgi VIII asr", 143, "shaharning yoshi 2750"),
    ],
    qs=[
        ch("Zarafshon qachon to‘lib oqadi?", ["Yozda", "Qishda", "Kech kuzda"], ["Muz issiqda eriydi.", "Yozda."], 141, "oylarida to‘lib oqadi"),
        ch("Tamaki qayerda ekiladi?", ["Urgutda", "Nurobodda", "Ishtixonda"], ["Viloyatning janubi sharqi.", "Urgut."], 142, "Urgut tumani tamaki"),
        ch("SamAvto nima chiqaradi?", ["Avtobus va yuk mashinasi", "Samolyot", "Traktor"], ["«Isuzu» rusumi.", "Avtobus."], 142, "avtoma- shinalari ishlab"),
        ch("Ikkinchi sanoat shahri?", ["Kattaqo‘rg‘on", "Bulung‘ur", "Payariq"], ["Yonida suv ombori bor.", "Kattaqo‘rg‘on."], 144, "keyingi ikkinchi o‘rinni", fig="p140-samarqand"),
        num("2017-yilda 3 720 ming kishi, maydoni 16,8 ming kv. km. Zichlik? (butun songacha)", "221", ["3 720 : 16,8.", "≈ 221."], 171, "asosiy ijtimoiy ko‘rsatkichlar", unit="kishi/kv. km"),
    ])

lesson("Navoiy viloyati",
    figures=[nv, nvs, nvm],
    cards=[
        card("Eng katta viloyat", "Maydoni bo‘yicha birinchi, aholisi eng kamlardan.", 144, "maydonining kattaligi bo‘yicha", fig="p145-navoiy-salmogi", rule=True),
        card("Oltin", "Zarafshon shahri Muruntov koni yonida qurilgan.", 147, "Zarafshon shahri Muruntov", fig="p146-navoiy", rule=True),
        card("Navoiy shahri", "Kimyo, sement, elektr. Yosh va reja bilan qurilgan shahar.", 147, "elektr-kimyo kombinati, sement", fig="p147-navoiy-mahsulot", rule=True),
        card("Sement", "Xomashyosi — tuf zavod yonidan topildi. Endi chetdan olinmaydi.", 145, "sement mahsulotining asosiy", rule=True),
        card("Cho‘l chorvasi", "Qizilqumda qorako‘l qo‘ylari. Tomdi tumani yetakchi.", 145, "Bu sohada Tomdi tumani", fig="p146-navoiy", rule=True),
        card("Erkin zona", "«Navoiy» zonasida zavodlarga imtiyoz beriladi.", 146, "«Navoiy» erkin industrial", rule=True),
    ],
    examples=[
        ex("Zichlik", "958 ming kishi, 111 ming kv. km.", ["958 : 111 ≈ 8,6."], "Bir kv. km da 9 kishi", 171, "asosiy ijtimoiy ko‘rsatkichlar"),
        ex("Tuf necha yilga yetadi?", "Zaxira 120 mln tonna deylik. Yiliga 2,5 mln tonna olinsa?", ["120 : 2,5 = 48."], "48 yil", 145, "yilga yetishi aniqlandi"),
    ],
    qs=[
        ch("Hududi eng katta viloyat?", ["Navoiy", "Buxoro", "Samarqand", "Andijon"], ["Diagrammada hudud 24,7 foiz.", "Navoiy."], 144, "maydonining kattaligi bo‘yicha", fig="p145-navoiy-salmogi"),
        ch("Uchquduq va Tomdida nega odam oz?", ["Suvsiz cho‘l", "Doim qor", "Botqoq"], ["Bu Qizilqum.", "Suv kam."], 145, "Tomdi, Uchquduq", fig="p146-navoiy"),
        ch("Zarafshon shahri nega qurilgan?", ["Oltin koni uchun", "Port uchun", "Paxta uchun"], ["Muruntov yonida.", "Oltin."], 147, "Zarafshon shahri Muruntov"),
        num("2017-yilda viloyat 3 570 ming tonna sement chiqardi. Bu necha mln tonna?", "3.57", ["1 mln = 1 000 ming.", "3 570 : 1 000 = 3,57."], 147, "Sanoat ishlab chiqarishning tarmoq", unit="mln t", fig="p147-navoiy-mahsulot"),
        ch("Kimyo zavodining xomashyosi?", ["Tabiiy gaz", "Paxta tolasi", "Marmar"], ["Gazdan ammiak olinadi.", "Undan o‘g‘it."], 145, "kimyo sanoati tabiiy gaz"),
    ])

lesson("Buxoro viloyati",
    figures=[bx, bxs, bxe],
    cards=[
        card("O‘rni", "Zarafshonning quyi oqimi, atrofi cho‘l. Yog‘in kam, qum ko‘chadi.", 148, "yog‘in kamligi, cho‘lda", fig="p149-buxoro", rule=True),
        card("Gaz va neft", "Gazli, Qandim. Neft Qorovulbozorda qayta ishlanadi.", 148, "Porsonko‘l hudud", fig="p149-buxoro", rule=True),
        card("Buxoro shahri", "Ochiq osmon ostidagi muzey. YUNESKO ro‘yxatida.", 148, "obidalarning qariyb", fig="p150-buxoro-eski", rule=True),
        card("Hunarlari", "Zardo‘zlik, zargarlik, miskarlik, ganchkorlik.", 150, "zardo‘zlik, shoyi to‘qish", rule=True),
        card("Kogon", "Temiryo‘l tuguni. «Afrosiyob» Toshkentdan 4 soatda yetadi.", 150, "Kogon temiryo‘l stansiyasi", rule=True),
        card("Dala", "Paxta, g‘alla. Bahor erta keladi — o‘rik, shaftoli.", 148, "ning erta kelishi va iliq", fig="p148-buxoro-salmogi", rule=True),
    ],
    examples=[
        ex("Paxtaga ixtisoslashganmi?", "Paxta maydonida 8,2, aholida 5,7 foiz.", ["K = 8,2 : 5,7 ≈ 1,44."], "Ha", 148, "viloyatining salmog‘i", fig="p148-buxoro-salmogi"),
        ex("Qum ko‘chsa-chi?", "Shamol qumni dala va yo‘lga olib keladi. Nima qilish kerak?", ["Saksovul ekiladi.", "Ildizi qumni ushlaydi."], "Cho‘lga buta ekish", 148, "yog‘in kamligi, cho‘lda"),
    ],
    qs=[
        ch("Gazli shahri nega paydo bo‘lgan?", ["Gaz koni ochilgan", "Port qurilgan", "Bozor bo‘lgan"], ["Nomi aytib turibdi.", "Gaz koni."], 150, "Gaz koni negizida Gazli"),
        ch("Buxoroning mashhur hunari?", ["Zardo‘zlik", "Avtomobilsozlik", "Kema yasash"], ["Zar ip bilan kashta.", "Zardo‘zlik."], 150, "zardo‘zlik, shoyi to‘qish"),
        ch("Neft zavodi qayerda?", ["Qorovulbozor", "Romitan", "Vobkent"], ["Xaritaning janubi sharqida.", "1997-yilda ochilgan."], 148, "Qorovulbozor shahrida", fig="p149-buxoro"),
        num("«Afrosiyob» 600 km ni 4 soatda bosadi. O‘rtacha tezligi?", "150", ["600 : 4.", "150."], 149, "qariyb 4 soatda", unit="km/soat"),
        ch("Bu yerda o‘rik nega erta pishadi?", ["Bahor erta va iliq keladi", "Yomg‘ir ko‘p", "Tog‘ baland"], ["Janubi-g‘arb, cho‘l.", "Harorat tez ko‘tariladi."], 148, "ning erta kelishi va iliq"),
    ])

lesson("Janubiy iqtisodiy rayon",
    figures=[jan, kop],
    cards=[
        card("Tarkibi", "Qashqadaryo va Surxondaryo viloyatlari.", 151, "Qashqadaryo va Surxondaryo vilo", fig="p151-janubiy-rayon", rule=True),
        card("Janubiy darvoza", "Afg‘oniston, Turkmaniston, Tojikiston bilan chegaradosh.", 151, "janubiy darvozasi hisoblanadi", fig="p151-janubiy-rayon", rule=True),
        card("Do‘stlik ko‘prigi", "Amudaryo ustida. Afg‘onistonga poyezd va mashina o‘tadi.", 151, "shu ko‘prik orqali amalga", fig="p151-termiz-koprik", rule=True),
        card("Yoqilg‘i xazinasi", "Sho‘rtan va Muborak gazi. U butun yurtga yetadi.", 151, "Muborak gaz konlari butun", rule=True),
        card("Yangi temiryo‘l", "Toshg‘uzor–Boysun–Qumqo‘rg‘on. Tog‘ qishloqlariga ish keldi.", 152, "Boysun tumani orqali iqtisodiy", rule=True),
    ],
    examples=[
        ex("Yo‘l nima berdi?", "Boysundan ko‘mir va meva olib chiqish kerak.", ["Avval yo‘l uzoq edi, chetdan o‘tardi.", "Endi poyezd o‘zimizda yuradi."], "Tashish arzon, ish ko‘p", 152, "Boysun tumani orqali iqtisodiy"),
        ex("Ikki viloyatni solishtiring", "Sanoatda Qashqadaryo 7,4 foiz, Surxondaryo 1,6 foiz.", ["7,4 : 1,6 ≈ 4,6."], "Qashqadaryoda 4–5 marta ko‘p", 152, "biridan keskin farq qiladi"),
    ],
    qs=[
        ch("Janubiy rayonga nima kiradi?", ["Qashqadaryo va Surxondaryo", "Buxoro va Navoiy", "Xorazm va Buxoro"], ["Xaritada Qarshi va Termiz.", "Shu ikki viloyat."], 151, "Qashqadaryo va Surxondaryo vilo", fig="p151-janubiy-rayon"),
        ch("Ko‘prik qaysi daryo ustida?", ["Amudaryo", "Surxondaryo", "Qashqadaryo"], ["Chegara daryosi.", "Amudaryo."], 151, "daryoda qurilgan avtomobil", fig="p151-termiz-koprik"),
        ch("Qashqadaryo sanoati nega kuchli?", ["Gaz va neft qaziladi", "Dengiz bor", "Poytaxt yaqin"], ["Qazib oluvchi sanoat.", "Gaz, neft."], 152, "Qashqadaryo viloyatida, asosan"),
        ch("Aholi qayerda zich?", ["Sug‘oriladigan yerda", "Tog‘da", "Cho‘lda"], ["Suv bor joyda.", "100–250 kishi."], 151, "250 kishi), tog‘, cho‘l"),
        num("Aholining har 7 kishisidan 1 tasi shu yerda. 35 mln dan necha mln?", "5", ["35 : 7.", "5."], 151, "aholisining har yettitasidan", unit="mln", variant=True),
    ])

lesson("Qashqadaryo viloyati",
    figures=[qd, qds, qdm, mev],
    cards=[
        card("Gaz va neft yurti", "Yoqilg‘i sanoati bo‘yicha birinchi.", 153, "neft va gaz konlari shu hududda", figs=["p155-qashqadaryo", "p156-qashqadaryo-mahsulot"], rule=True),
        card("G‘alla va paxta", "Ekin maydoni bo‘yicha birinchi.", 153, "paxta ekin maydonlari bo‘yicha", fig="p153-qashqadaryo-salmogi", rule=True),
        card("Suv keltiriladi", "Qarshi kanali Amudaryo suvini 132 metr ko‘taradi. Talimarjon ombori to‘ldiriladi.", 153, "Nasoslar suvni 132 metr", rule=True),
        card("Bog‘lar", "Kitob–Shahrisabz: olma, uzum, anor.", 154, "asosan, Kitob", fig="p154-mevalar", rule=True),
        card("Qarshi va Shahrisabz", "Qarshi — 2 700 yoshda, markaz. Shahrisabz — Amir Temur vatani.", 156, "shaharning 2700 yillik", rule=True),
    ],
    examples=[
        ex("Ixtisosini toping", "Don maydonida 14,9, aholida 9,6 foiz.", ["K = 14,9 : 9,6 ≈ 1,55."], "Donga ixtisoslashgan", 153, "viloyatining salmog‘i", fig="p153-qashqadaryo-salmogi"),
        ex("Gaz ulushi", "2017-yilda bu yerda 36,2 mlrd kub metr gaz olindi. Mamlakatda 56 mlrd bo‘lsa, ulushi?", ["36,2 : 56 ≈ 0,65."], "Taxminan 65 foiz", 156, "ishlab chiqarishning tarmoq", fig="p156-qashqadaryo-mahsulot"),
    ],
    qs=[
        ch("Viloyatning bosh boyligi?", ["Gaz", "Oltin", "Mis", "Marvarid"], ["Sho‘rtan, Muborak.", "Gaz."], 153, "neft va gaz konlari shu hududda"),
        ch("Qarshi cho‘liga suv qayerdan keladi?", ["Amudaryodan", "Sirdaryodan", "Norindan"], ["Amu–Qarshi kanali.", "Amudaryo."], 153, "Nasoslar suvni 132 metr"),
        ch("Amir Temur qayerda tug‘ilgan?", ["Shahrisabzda", "Qarshida", "G‘uzorda"], ["Oqsaroy shu yerda.", "Shahrisabz."], 156, "Amir Temur tug‘ilgan"),
        ch("Dehqonobodda nima chiqariladi?", ["Kaliy o‘g‘iti", "Avtomobil", "Shoyi"], ["U yerda kaliy tuzi bor.", "Kaliy o‘g‘iti."], 155, "tonna kaliy o‘g‘it", fig="p155-qashqadaryo"),
        num("Nasos suvni avval 100, keyin yana 32 metr ko‘tardi. Jami?", "132", ["100 + 32.", "132."], 153, "Nasoslar suvni 132 metr", unit="m"),
    ])

lesson("Surxondaryo viloyati",
    figures=[sx, sxs, suri, ter],
    cards=[
        card("Eng issiq o‘lka", "Tog‘lar shimoldagi sovuqni to‘sadi. Iqlimi subtropik.", 157, "subtropik o‘lkasi hisoblanadi", fig="p159-surxondaryo", rule=True),
        card("Afg‘on shamoli", "Janubdan issiq va quruq shamol esadi, ekinni quritadi.", 157, "janubdan issiq va quruq", rule=True),
        card("Dala", "Ingichka tolali paxta, anor, xurmo, uzum.", 158, "ingichka tolali paxta yetishtiriladi", fig="p157-surxondaryo-salmogi", rule=True),
        card("Chorva", "Hisor qo‘yi 150 kg gacha yetadi. «Surxon suri» terisi mashhur.", 158, "hisor zotli qo‘ylar", fig="p158-surxon-suri", rule=True),
        card("Boyliklari", "Ko‘mir — Sharg‘un va Boysun. Polimetall — Xonjiza.", 160, "un va Boysun ko‘mir konlari", fig="p159-surxondaryo", rule=True),
        card("Termiz", "Qadimiy shahar, daryo porti, Afg‘onistonga eshik.", 160, "yuklarning talay qismi Termiz", fig="p160-termiz", rule=True),
    ],
    examples=[
        ex("Nega bu yerda iliq?", "Ikki sababni toping.", ["U eng janubda.", "Tog‘lar sovuq havoni to‘sadi."], "Janubiy o‘rin va tog‘lar", 157, "keladigan sovuq havo oqimini", fig="p159-surxondaryo"),
        ex("Sanoat kammi?", "Aholida 7,7, sanoatda 1,6 foiz.", ["K = 1,6 : 7,7 ≈ 0,2."], "Ha, sanoat hali kam", 157, "viloyatining salmog‘i", fig="p157-surxondaryo-salmogi"),
    ],
    qs=[
        ch("Ingichka tolali paxta nega shu yerda?", ["Eng issiq joy", "Eng sernam joy", "Eng baland joy"], ["Unga ko‘p issiqlik kerak.", "Janub."], 158, "ingichka tolali paxta yetishtiriladi"),
        ch("Ko‘mir konlari?", ["Sharg‘un va Boysun", "Angren va Olmaliq", "Gazli va Muborak"], ["Xaritada shimolda.", "Sharg‘un, Boysun."], 160, "un va Boysun ko‘mir konlari", fig="p159-surxondaryo"),
        ch("Termizda nima bor?", ["Daryo porti", "Metro", "Dengiz porti"], ["Amudaryo bo‘yida.", "Port."], 160, "yuklarning talay qismi Termiz"),
        ch("Afg‘on shamoli qanday?", ["Issiq va quruq", "Sovuq va nam", "Iliq va nam"], ["Cho‘ldan keladi.", "Ekinni quritadi."], 157, "janubdan issiq va quruq"),
        num("2 514 ming kishi, 20,1 ming kv. km. Zichlik? (butun songacha)", "125", ["2 514 : 20,1.", "≈ 125."], 171, "asosiy ijtimoiy ko‘rsatkichlar", unit="kishi/kv. km"),
    ])
sys.exit(finish())
