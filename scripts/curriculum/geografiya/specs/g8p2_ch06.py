import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8b/"
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
start("geo-uz-g8-p2", 6, "Transport, xizmatlar va tashqi aloqalar", "grade8/g8p2-ch06-transport-xizmatlar.json", first=34)
yol = P("transport-xaritasi", 88, "53,293,450,550")
ish = P("transport-ishi", 89, "37,42,433,256")
afr = P("afrosiyob", 91, "235,43,434,162")
tog = P("tog-yoli", 92, "53,43,216,291")
qam = P("qamchiq", 93, "219,42,433,174")
sam = P("samolyot", 94, "54,43,250,162")
xiz = P("xizmatlar", 95, "45,412,412,553")
min_ = P("teleminora", 97, "291,42,434,301")
tal = P("talim", 97, "208,382,433,538")
tib = P("tibbiyot", 98, "53,42,239,166")
tur = P("turizm", 100, "85,38,400,217")
say = P("sayyohlar", 101, "228,43,433,193")
sav = P("tashqi-savdo", 103, "37,42,434,281")
eks = P("eksport-import", 104, "72,42,437,224")

lesson("Transport turlari",
    figures=[yol, ish],
    cards=[
        card("Transport nima qiladi?", "Yuk va yo‘lovchini tashiydi. Zavod, dala va do‘konni bir-biriga ulaydi.", 88, "Transport yo‘lovchilarni va yuklarni tashish", fig="p088-transport-xaritasi", rule=True),
        card("Turlari", "Temiryo‘l, avtomobil, suv, havo, quvur va elektr liniyalari.", 88, "havo, quvur (neft va tabiiy gaz tashish)", fig="p088-transport-xaritasi", rule=True),
        card("Bitta safar — bir necha transport", "Avval avtomobil, keyin poyezd yoki samolyot. Ular birga transport majmuasi bo‘ladi.", 89, "asosida transport majmuasini tashkil etadi", rule=True),
        card("Qaysi biri arzon?", "Quvur, suv va temiryo‘l arzon. Avtomobil va samolyot qimmatroq.", 89, "Yuk quvur, suv, temiryo‘l transportlarida", rule=True),
        card("Transport ishi", "Qancha yuk va qancha masofaga tashilgani. Tonna-kilometr bilan o‘lchanadi.", 90, "ma‘lum vaqtda ma‘lum masofaga tashilgan yuk", fig="p089-transport-ishi", rule=True),
    ],
    examples=[
        ex("Transport ishini hisoblang", "Mashina 5 tonna yukni 100 km ga olib bordi. Qancha ish bajardi?", ["Yukni masofaga ko‘paytiramiz.", "5 · 100 = 500."], "500 tonna-kilometr", 90, "ma‘lum vaqtda ma‘lum masofaga tashilgan yuk"),
        ex("Diagrammani o‘qing", "Eng ko‘p yukni kim tashiydi? Eng uzoqqa-chi?", ["Eng baland — avtomobil: 1 203 mln tonna.", "Eng o‘ngda — samolyot: 5 079 km."], "Ko‘p yuk — avtomobil, uzoq yo‘l — samolyot", 89, "bajargan ish.", fig="p089-transport-ishi"),
    ],
    qs=[
        ch("Avtomobil bitta yukni o‘rtacha necha km ga tashiydi?", ["55 km", "369 km", "846 km", "5 079 km"], ["Pastdagi o‘qqa qarang.", "Avtomobil ostida 55."], 89, "bajargan ish.", fig="p089-transport-ishi"),
        num("Poyezd 200 tonna yukni 300 km ga olib bordi. Necha tonna-kilometr?", "60000", ["200 · 300.", "60 000."], 90, "ma‘lum vaqtda ma‘lum masofaga tashilgan yuk", variant=True),
        ch("Yukni uy eshigigacha qaysi transport olib keladi?", ["Avtomobil", "Poyezd", "Kema", "Quvur"], ["U temir izga bog‘liq emas.", "Istalgan joyga boradi."], 90, "Avtomobilda esa istalgan joyga yetkazib bersa"),
        ch("Port belgisi xaritada qaysi shaharda?", ["Termiz", "Namangan", "Buxoro", "Jizzax"], ["Langar belgisini toping.", "U eng janubda, Amudaryo bo‘yida."], 88, "asosiy transport tugunlari", fig="p088-transport-xaritasi"),
        ch("Nega kema arzon tashiydi?", ["Bir yo‘la juda ko‘p yuk oladi", "Juda tez yuradi", "Yo‘lda ko‘p to‘xtaydi"], ["Tanker 100 minglab tonna oladi.", "Bir tonnaga xarajat oz tushadi."], 89, "Katta hajmli 100 minglab tonna yuklarni"),
    ])

lesson("Temiryo‘l va avtomobil yo‘llari",
    figures=[afr, tog, qam, yol],
    cards=[
        card("Temiryo‘l", "Qishda ham, yozda ham ishlaydi. Tez va arzon. Uzunligi 7 ming km dan oshgan.", 90, "iqlimiy sharoitlar va yil fasllari", fig="p088-transport-xaritasi", rule=True),
        card("Magistral", "Asosiy yo‘l. Undan kichik yo‘llar tarqaladi.", 90, "asosiy transport yo‘li", rule=True),
        card("O‘z yo‘limiz", "Avval vodiyga Tojikiston orqali borardik. Endi Angren–Pop yo‘li tog‘dan o‘tadi.", 91, "aynan Angren–Pop hamda", rule=True),
        card("Tranzit", "Yuk yurtimizdan o‘tib, boshqa davlatga ketadi. Buning uchun haq olamiz.", 91, "yuk yoki yo‘lovchilarning oraliqdagi", rule=True),
        card("«Afrosiyob»", "Tezyurar poyezd. Toshkentni Samarqand, Buxoro va Qarshi bilan bog‘laydi.", 92, "O‘rta Osiyoda birinchi bor bunyod etilgan", fig="p091-afrosiyob", rule=True),
        card("Avtomobil yo‘li", "Qisqa yo‘lda va tog‘da eng qulay. Vodiyga Qamchiq tonnelidan o‘tiladi.", 92, "Qisqa (100 km gacha) va o‘rtacha", figs=["p092-tog-yoli", "p093-qamchiq"], rule=True),
    ],
    examples=[
        ex("Yo‘l vaqti", "Toshkentdan Samarqandgacha 344 km. «Afrosiyob» o‘rtacha 172 km/soat yursa, necha soat?", ["Vaqt = masofa : tezlik.", "344 : 172 = 2."], "2 soat", 92, "Toshkent–Buxoro, Toshkent–Qarshi"),
        ex("Nega tonnel?", "Qamchiq dovoni deyarli 2 270 m balandda. Nega yo‘l tonneldan o‘tkazilgan?", ["Balandda qor va ko‘chki ko‘p.", "Tonnel ichi xavfsiz va yo‘l qisqa."], "Qishda ham yurish uchun", 92, "Qamchiq dovonidan (dengiz sathidan", fig="p093-qamchiq"),
    ],
    qs=[
        ch("Toshkentni vodiy bilan qaysi temiryo‘l bog‘laydi?", ["Angren–Pop", "G‘uzor–Boysun–Qumqo‘rg‘on", "Navoiy–Uchquduq–Nukus"], ["Pop — Namangan viloyatida.", "Demak, Angren–Pop."], 91, "aynan Angren–Pop hamda"),
        ch("Qozog‘iston yuki bizdan o‘tib Afg‘onistonga ketdi. Bu nima?", ["Tranzit", "Eksport", "Fraxt", "Import"], ["Yuk faqat o‘tib ketdi.", "Bu tranzit."], 91, "yuk yoki yo‘lovchilarning oraliqdagi"),
        num("Ikki yo‘lli temiryo‘ldan kuniga 150 juft poyezd, bir yo‘llidan 30 juft o‘tadi. Necha marta ko‘p?", "5", ["150 : 30.", "5."], 91, "kecha-kunduzda 150 juft poyezdga", unit="marta"),
        ch("Katta O‘zbek trakti Toshkentni qaysi viloyatgacha bog‘laydi?", ["Surxondaryo", "Xorazm", "Andijon"], ["Yo‘l Samarqand va Qashqadaryodan o‘tadi.", "Oxiri — Surxondaryo."], 92, "Surxondaryo viloyatlari orqali o‘tadigan"),
        ch("Tog‘da qaysi transport eng qulay?", ["Avtomobil", "Temiryo‘l", "Suv"], ["Yo‘l tik va burilishli.", "Mashina chiqa oladi."], 92, "tog‘li rayonlarida avtomobil transportining", fig="p092-tog-yoli"),
        ch("Toshkent atrofidagi halqa yo‘l nega kerak?", ["Yuk mashinalari shaharga kirmaydi", "Poyga o‘tkaziladi", "Temiryo‘l o‘rniga"], ["Yo‘l shaharni aylanib o‘tadi.", "Ko‘chalar bo‘shaydi."], 92, "harakatini kamaytirish maqsadida"),
    ])

lesson("Suv, havo va quvur transporti",
    figures=[sam, yol, ish],
    cards=[
        card("Suv transporti", "Arzon, lekin sekin. Bizda u Amudaryoda. Asosiy port — Termiz.", 93, "suv transporti asosan Amudaryo kemachiligidan", fig="p088-transport-xaritasi", rule=True),
        card("Fraxt", "Kema bilan yuk tashish haqi. Dengizimiz yo‘q, shuning uchun boshqalarga to‘laymiz.", 93, "suv yo‘lida yuk tashish haqi", rule=True),
        card("Havo transporti", "Eng tez va eng qimmat. Tog‘ ham, dengiz ham to‘sqinlik qilmaydi.", 93, "Havo transporti transportning eng qimmat", fig="p094-samolyot", rule=True),
        card("Samolyotda nima tashiladi?", "Shoshilinch va qimmat yuk: pochta, tez buziladigan mahsulot.", 93, "shoshilinch va qimmatbaho", rule=True),
        card("Quvur", "Gaz va neft oqadi. Toshkentga gaz Buxoro va Muborakdan keladi.", 94, "Gaz quvurlari ichida", fig="p088-transport-xaritasi", rule=True),
        card("Qishimiz iliq — foyda", "Sovuqda neft quyuqlashadi, quvurni isitish kerak. Bizda bunga hojat yo‘q.", 94, "sovuqda quyuq", rule=True),
    ],
    examples=[
        ex("Qaysi transport?", "Uch yuk bor: tabiiy gaz, gullar, shag‘al. Uni nima bilan jo‘natamiz?", ["Gaz — quvurda.", "Gul so‘liydi — samolyotda.", "Shag‘al og‘ir va arzon — poyezd yoki kemada."], "Quvur, samolyot, poyezd", 93, "shoshilinch va qimmatbaho"),
        ex("Yo‘l vaqti", "Samolyot 900 km/soat tezlikda 2 700 km uchdi. Necha soat?", ["2 700 : 900 = 3."], "3 soat", 93, "Havo transporti transportning eng qimmat", fig="p094-samolyot"),
    ],
    qs=[
        ch("Eng tez transport?", ["Havo", "Suv", "Quvur", "Temiryo‘l"], ["Samolyot soatiga 900 km yuradi.", "Havo."], 93, "Havo transporti transportning eng qimmat"),
        ch("Fraxt nima?", ["Kemada yuk tashish haqi", "Samolyot chiptasi", "Quvur bosimi"], ["Bu suv yo‘liga tegishli.", "Yuk tashish haqi."], 93, "suv yo‘lida yuk tashish haqi"),
        ch("Bizda suv transporti nega kam?", ["Dengizga chiqish yo‘q", "Suv sovuq", "Kema qimmat"], ["Yurtimiz materik ichida.", "Faqat Amudaryo bor."], 93, "materik ichkarisida joylashgan"),
        ch("Quvur orqali nima tashiladi?", ["Gaz va neft", "Ko‘mir va temir", "Paxta va don"], ["Quvurda suyuqlik va gaz oqadi.", "Gaz, neft."], 94, "gaz va qisman neft"),
        num("Samolyot soatiga 800 km uchadi. 4 soatda necha km?", "3200", ["800 · 4.", "3 200."], 93, "Havo transporti transportning eng qimmat", unit="km", variant=True),
        ch("Quvur transporti yukni o‘rtacha qancha masofaga olib boradi?", ["846 km", "55 km", "369 km"], ["Quvur rasmi ostidagi son.", "846."], 89, "bajargan ish.", fig="p089-transport-ishi"),
    ])

lesson("Xizmat ko‘rsatish",
    figures=[xiz, min_, tal, tib],
    cards=[
        card("Xizmat nima?", "Narsa ishlab chiqarmaydi, lekin yordam beradi: o‘qitadi, davolaydi, ta’mirlaydi.", 95, "Uning bosh vazifasi aholiga maishiy", fig="p095-xizmatlar", rule=True),
        card("Ikki guruh", "Ehtiyojiy xizmat — maktab, shifoxona. Ish xizmati — reklama, maslahat, ijara.", 95, "sohalari tarkibi nihoyatda", fig="p095-xizmatlar", rule=True),
        card("Qayerda ochiladi?", "Odam ko‘p joyda. Har kuni kerak bo‘lsa — uyga yaqin.", 96, "Kundalik xizmat ko‘rsatish korxonasi uy", rule=True),
        card("Aloqa", "Pochta va elektron aloqa: telefon, radio, televideniye, internet.", 96, "Ikkinchisi elektron aloqa", fig="p097-teleminora", rule=True),
        card("Ta’lim", "Savodxonlik 99 foizdan yuqori. Bu dunyodagi eng yuqori ko‘rsatkichlardan.", 98, "dunyodagi eng yuqori ko‘rsatkichlardan", fig="p097-talim", rule=True),
        card("Sog‘liqni saqlash", "O‘rtacha umr 1990-yilda 67, 2017-yilda 74 yosh bo‘ldi.", 98, "umr ko‘rish davomiyligi 1990-yildagi", fig="p098-tibbiyot", rule=True),
    ],
    examples=[
        ex("Qayerga ochamiz?", "Non do‘koni va avtomobil saloni. Qaysi biri har mahallada bo‘lishi kerak?", ["Non har kuni olinadi.", "Mashina yillab bir marta olinadi."], "Non do‘koni", 96, "Kundalik xizmat ko‘rsatish korxonasi uy"),
        ex("Umr qancha uzaydi?", "67 yoshdan 74 yoshga yetdi. Necha yil qo‘shildi?", ["74 − 67 = 7."], "7 yil", 98, "umr ko‘rish davomiyligi 1990-yildagi", fig="p098-tibbiyot"),
    ],
    qs=[
        ch("Qaysi biri xizmat ko‘rsatish?", ["Shifoxona", "Po‘lat zavodi", "Paxta dalasi"], ["U odamni davolaydi.", "Mahsulot chiqarmaydi."], 95, "Uning bosh vazifasi aholiga maishiy"),
        ch("Reklama sxemada qaysi guruhda?", ["Ish xizmati", "Ehtiyojiy xizmat", "Maishiy xizmat"], ["Reklama tomon o‘qni toping.", "O‘q ish xizmatidan chiqadi."], 95, "sohalari tarkibi nihoyatda", fig="p095-xizmatlar"),
        ch("Qaysi xizmat uyga yaqin bo‘lishi kerak?", ["Maktabgacha ta’lim", "Muzey", "Avtosalon"], ["Bolani har kuni olib boriladi.", "Bog‘cha yaqin bo‘lsin."], 96, "Kundalik xizmat ko‘rsatish korxonasi uy"),
        ch("Kichik qishloqda nega katta savdo markazi ochilmaydi?", ["Xaridor yetmaydi", "Joy yo‘q", "Taqiqlangan"], ["Odam oz.", "Savdo foyda bermaydi."], 96, "kichik qishloqlarda yirik"),
        num("Toshkent teleminorasi 375 metr. 3 metrli qavatlar bo‘lsa, necha qavatga teng?", "125", ["375 : 3.", "125."], 97, "Balandligi 375 metr bo‘lgan Toshkent", unit="qavat", fig="p097-teleminora"),
    ])

lesson("Rekreatsiya va turizm",
    figures=[tur, say],
    cards=[
        card("Rekreatsiya", "Dam olib, kuchni tiklash.", 99, "kuch, energiyani tiklashda", rule=True),
        card("Tabiiy resurs", "Tog‘, sharshara, g‘or, buloq. Masalan: Chimyon, Shohimardon.", 99, "sharsharalar, g‘orlar, buloqlar", rule=True),
        card("Madaniy resurs", "Qadimgi shahar, maqbara, qal’a, muzey.", 99, "qadimgi shaharlar, maqbaralar", fig="p101-sayyohlar", rule=True),
        card("Turizm shaharlari", "Samarqand, Buxoro, Xiva, Shahrisabz, Toshkent, Qo‘qon.", 99, "asosan, Samarqand, Buxoro, Xiva, Shahrisabz", fig="p100-turizm", rule=True),
        card("Nega foydali?", "Sayyoh mehmonxona, ovqat, yo‘l va sovg‘aga pul to‘laydi. Ko‘p odamga ish chiqadi.", 101, "Rekreatsiya xo‘jaligi tarkibiga mehmonxonalar", rule=True),
        card("Bugun", "Kitob chiqqan 2019-yilda endi rivojlanayotgan edi. 2024-yilda sayyohlar bir necha million bo‘ldi.", 101, "sayohat qiluvchilarning soni yildan yilga", rule=True),
    ],
    examples=[
        ex("Yo‘l tuzing", "Sayyoh Toshkentdan Xivagacha bormoqchi. Yo‘lda qaysi shaharlarni ko‘radi?", ["Xaritadagi sariq chiziqni kuzating.", "Samarqand, Shahrisabz, Buxoro."], "Samarqand – Shahrisabz – Buxoro – Xiva", 100, "eng yirik turistik markazlari", fig="p100-turizm"),
        ex("Qancha qoldiradi?", "Har sayyoh 300 dollar sarflasa, 1 000 sayyoh-chi?", ["300 · 1 000 = 300 000."], "300 000 dollar", 100, "katta daromad manbayi bo‘lib"),
    ],
    qs=[
        ch("Qaysi biri tabiiy resurs?", ["Sharshara", "Muzey", "Maqbara", "Madrasa"], ["Uni odam qurmagan.", "Sharshara."], 99, "sharsharalar, g‘orlar, buloqlar"),
        ch("Xaritada eng g‘arbdagi turizm shahri?", ["Xiva", "Buxoro", "Qo‘qon", "Samarqand"], ["Chap tomonga qarang.", "Xiva."], 100, "eng yirik turistik markazlari", fig="p100-turizm"),
        ch("Chimyon qaysi viloyatda?", ["Toshkent", "Buxoro", "Xorazm"], ["Tog‘li dam olish joyi.", "Toshkent viloyati."], 99, "Toshkent viloyatidagi «Chimyon»"),
        ch("Rekreatsiya xo‘jaligiga nima kiradi?", ["Mehmonxona", "Neft zavodi", "Paxta dalasi"], ["U yerda dam olinadi.", "Mehmonxona."], 101, "Rekreatsiya xo‘jaligi tarkibiga mehmonxonalar"),
        num("2015-yilda Fransiyaga 83,7 mln, Ispaniyaga 65 mln sayyoh keldi. Farqi necha mln?", "18.7", ["83,7 − 65.", "18,7."], 100, "Ispaniya (65,0 million)", unit="mln"),
    ])

lesson("Tashqi iqtisodiy aloqalar",
    figures=[sav, eks],
    cards=[
        card("Eksport", "Mahsulotni chet elga sotish.", 102, "xorijga chiqarilishi eksport", rule=True),
        card("Import", "Mahsulotni chet eldan olib kelish.", 102, "import deb ataladi", rule=True),
        card("Nega savdo qilamiz?", "O‘zimizda ortig‘ini sotamiz. Yo‘g‘ini yoki arzonini olib kelamiz.", 102, "xorijdan keltirilsa arzon tushadigan", rule=True),
        card("Kim bilan?", "Eng ko‘p Xitoy va Rossiya bilan. Keyin Qozog‘iston, Koreya, Turkiya.", 102, "mahsulotlarning eng ko‘pi Xitoyga", fig="p103-tashqi-savdo", rule=True),
        card("Tarkib o‘zgardi", "2003-yilda paxta tolasi eksportning 19 foizi edi. 2018-yilda 2 foizga ham yetmadi. Endi tolani o‘zimiz qayta ishlaymiz.", 102, "xomashyo mahsulotlari eksporti kamayib", fig="p104-eksport-import", rule=True),
        card("Investitsiya", "Korxona ochish yoki yangilash uchun kiritilgan pul.", 103, "kiritish shakli investitsiya deb ataladi", rule=True),
    ],
    examples=[
        ex("Savdo balansi", "2018-yilda eksport 14,3, import 19,6 mlrd dollar. Farqi qancha?", ["19,6 − 14,3 = 5,3.", "Import ko‘p."], "Import 5,3 mlrd dollarga ko‘p", 102, "2018-yilda eksport 14,3 mlrd"),
        ex("Xomashyomi, tayyormi?", "1 kg paxta tolasi 2 dollar, undan tikilgan kiyim 15 dollar. Qaysi birini sotish foydali?", ["15 − 2 = 13 dollar ko‘p.", "Yana odamlarga ish chiqadi."], "Tayyor kiyimni", 102, "xomashyo mahsulotlari eksporti kamayib"),
    ],
    qs=[
        ch("Gilosni Rossiyaga sotdik. Bu nima?", ["Eksport", "Import", "Tranzit"], ["Mahsulot chetga chiqdi.", "Eksport."], 102, "xorijga chiqarilishi eksport"),
        num("2017-yilda eksportimizning 16,0 foizi Xitoyga, 15,5 foizi Rossiyaga ketdi. Ikkalasi necha foiz?", "31.5", ["16,0 + 15,5.", "31,5."], 102, "mahsulotlarning eng ko‘pi Xitoyga", unit="%", fig="p103-tashqi-savdo"),
        ch("Importda eng katta ulush nimaniki?", ["Mashina va uskunalar", "Oziq-ovqat", "Paxta tolasi", "Energotashuvchilar"], ["Import ustunlariga qarang.", "Eng balandi — yashil: mashinalar."], 103, "3/4 qismini texnik", fig="p104-eksport-import"),
        ch("Paxta tolasi eksporti nega kamaydi?", ["Mato va kiyim o‘zimizda tikiladi", "Paxta ekilmaydi", "Hech kim olmaydi"], ["Tayyor mahsulot qimmatroq.", "Tola o‘zimizda qoladi."], 102, "xomashyo mahsulotlari eksporti kamayib"),
        ch("Chet el kompaniyasi bizda zavod qurishga pul berdi. Bu nima?", ["Investitsiya", "Fraxt", "Import"], ["Pul ishlab chiqarishga kirdi.", "Investitsiya."], 103, "kiritish shakli investitsiya deb ataladi"),
        ch("Birinchi erkin iqtisodiy zona qayerda ochildi?", ["Navoiyda", "Xivada", "Gulistonda"], ["U yerda katta aeroport bor.", "Navoiy."], 104, "Navoiy viloyatida tashkil etilgandi"),
    ])
sys.exit(finish())
