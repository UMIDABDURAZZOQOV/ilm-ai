import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-9/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
start("geo-uz-g9-p1", 5, "Iqtisodiyot va sanoat", "grade9/g9p1-ch05-sanoat.json", first=24)
C = lambda n: ours(B + f"c-{n}.webp")
E8 = lambda n: ours(f"geografiya-8b/{n}.webp")
yaim = C("yaim"); gaz = C("gaz"); ele = C("elektr"); avt = C("avto")
fun = P("sanoat-vazifalari", 79, "257,267,524,502"); gz = P("gaz-zavodi", 82, "68,70,288,207"); kom = P("komir-koni", 83, "304,338,527,568")
ies = P("ies", 86, "63,64,130,129"); ges = P("ges", 86, "64,273,129,340"); aes = P("aes", 86, "64,469,129,535"); qes = P("qes", 87, "49,64,115,131"); shes = P("shes", 87, "48,235,114,299")
kim = P("kimyo-mahsulotlari", 88, "65,430,316,665"); met = P("metallurgiya-korxonasi", 92, "66,68,543,320")
mt = P("mashinasozlik-tarmoqlari", 94, "283,382,540,665"); mn = P("mashinasozlik-natijasi", 96, "66,66,331,327")
az = P("avtomobil-zavodi", 97, "55,448,311,665"); ax = P("avto-eksport", 98, "303,69,533,321"); oy = P("zamonaviy-oyna", 102, "280,490,540,655")
st = E8("p030-sanoat-tugunlari"); ym = E8("p033-yoqilgi-majmuasi"); el = E8("p040-elektr-stansiyalar"); mz = E8("p049-metall-zavodi"); se = E8("p064-sherobod-sement"); yo = E8("p068-tutun")

lesson("O‘zbekiston iqtisodiyotining tuzilishi",
    figures=[yaim, table("t-tarmoqlar", ["Narsa ishlab chiqaradi", "Xizmat ko‘rsatadi"], [["Sanoat", "Ta’lim va fan"], ["Qishloq xo‘jaligi", "Sog‘liqni saqlash"], ["Qurilish", "Sport va san’at"], ["Transport, aloqa, savdo", "Maishiy xizmat"]])],
    cards=[
        card("Milliy iqtisodiyot", "Yurtdagi hamma korxona, dala, do‘kon va xizmatlar birga.", 74, "liyat yurituvchi korxonalar, tashkilotlar", rule=True),
        card("Ikki xil soha", "Birida buyum yaratiladi, ikkinchisida xizmat ko‘rsatiladi.", 74, "rini qondirishga xizmat qiladi, turli mahsulotlarni", fig="t-tarmoqlar", rule=True),
        card("YIM", "Yalpi ichki mahsulot. Bir yilda yaratilgan hamma mahsulot va xizmatning narxi.", 75, "Yalpi ichki mahsulot (YIM)", rule=True),
        card("Tarkibi o‘zgaryapti", "Xizmatlar ulushi 41 dan 48 foizga chiqdi. Qishloq xo‘jaligi 23 dan 18,5 ga tushdi.", 75, "sur‘ati va samaradorligini baholash", fig="c-yaim", rule=True),
        card("Ekstensiv o‘sish", "Ko‘proq yer, ko‘proq ishchi, ko‘proq xomashyo.", 75, "Ekstensiv – asosan ishlab chiqarishga", rule=True),
        card("Intensiv o‘sish", "Yangi texnika va bilim. Oz sarflab, ko‘p olish.", 75, "Intensiv – mavjud resurslarning", rule=True),
    ],
    examples=[
        ex("Qaysi yo‘l?", "Dehqon yer qo‘shmadi. Tomchilatib sug‘orib, hosilni 2 barobar oshirdi.", ["Yer o‘sha-o‘sha.", "Texnologiya yangilandi."], "Intensiv yo‘l", 76, "kamroq resurs bilan ko‘proq mahsulot"),
        ex("Ulush", "YIM 1 000 so‘m deylik. 2024-yilda xizmatlar qancha?", ["48,1 foiz.", "1 000 · 0,481."], "481 so‘m", 75, "sur‘ati va samaradorligini baholash", fig="c-yaim"),
    ],
    qs=[
        ch("YIM nimani ko‘rsatadi?", ["Bir yilda yaratilgan jami qiymatni", "Bankdagi pul miqdorini", "Aholi sonini"], ["Mahsulot + xizmat.", "Jami qiymat."], 75, "Yalpi ichki mahsulot (YIM)"),
        ch("YIMda eng katta ulush kimda?", ["Xizmatlarda", "Qurilishda", "Qishloq xo‘jaligida"], ["48,1 foiz.", "Xizmatlar."], 75, "sur‘ati va samaradorligini baholash", fig="c-yaim"),
        ch("Zavod yana 3 ta sex qurib, 500 ishchi oldi. Bu qaysi yo‘l?", ["Ekstensiv", "Intensiv", "Ikkalasi ham emas"], ["Resurs ko‘paydi.", "Ekstensiv."], 76, "yangi sexlar qurdi va ko‘proq"),
        ch("Qaysi soha buyum yaratmaydi?", ["Ta’lim", "Sanoat", "Qurilish"], ["Jadvalga qarang.", "Ta’lim — xizmat."], 74, "rini qondirishga xizmat qiladi, turli mahsulotlarni", fig="t-tarmoqlar"),
        num("Qishloq xo‘jaligi ulushi 23 dan 18,5 foizga tushdi. Farqi?", "4.5", ["23 − 18,5.", "4,5."], 75, "sur‘ati va samaradorligini baholash", unit="%", fig="c-yaim"),
    ])

lesson("Sanoat — iqtisodiyotning tayanchi",
    figures=[fun, st],
    cards=[
        card("Sanoat nima qiladi?", "Xomashyoni oladi, tayyor mahsulotga aylantiradi.", 77, "tabiiy xomashyolarni qayta ishlab", rule=True),
        card("Undiruvchi va qayta ishlovchi", "Biri yer ostidan qazib oladi. Ikkinchisi undan buyum yasaydi.", 80, "Undiruvchi sanoat", rule=True),
        card("Nega tayanch?", "Ish beradi, eksport beradi, boshqa sohalarni ham tortadi.", 79, "rivojlanishi qishloq xo‘jaligi, xizmatlar", fig="p079-sanoat-vazifalari", rule=True),
        card("Zavod joyi", "Xomashyo, elektr, ishchi va yo‘l yaqin bo‘lsin. Shunda xarajat kam.", 79, "ni xo mashyo, energiya manbalari", rule=True),
        card("Yirik tugunlar", "Toshkent, Navoiy, Farg‘ona vodiysi, Olmaliq–Angren.", 78, "diyotimizda sanoatning yuzlab", fig="p030-sanoat-tugunlari", rule=True),
    ],
    examples=[
        ex("Zanjirni tuzing", "Ruda → ? → avtomobil. O‘rtada nima bor?", ["Rudadan metall eritiladi.", "Metall — yarim tayyor mahsulot."], "Metall list", 80, "Yarim tayyor mahsulot"),
        ex("Zavodni qayerga quramiz?", "Konserva zavodi: dala yonidami, tog‘dami?", ["Pomidor tez buziladi.", "Dala yaqin bo‘lsin."], "Dala yonida", 79, "ni xo mashyo, energiya manbalari"),
    ],
    qs=[
        ch("Ko‘mir qazish qaysi sanoat?", ["Undiruvchi", "Qayta ishlovchi", "Yengil"], ["Yer ostidan olinadi.", "Undiruvchi."], 80, "Undiruvchi sanoat"),
        ch("Qaysi biri xomashyo?", ["Neft", "Benzin", "Avtomobil"], ["Tabiatdan olinadi.", "Neft."], 80, "Xomashyo – tabiatdan olinadigan"),
        ch("Qaysi tarmoq sement chiqaradi?", ["Qurilish materiallari", "Metallurgiya", "Kimyo"], ["Sement, g‘isht, oyna.", "Qurilish materiallari."], 77, "materiallar ishlab chiqariladi"),
        ch("Zavod uchun nima muhimroq?", ["Yo‘l va elektr", "Chiroyli manzara", "Baland tog‘"], ["Mahsulot tashiladi, dastgoh ishlaydi.", "Yo‘l va elektr."], 79, "Infratuzilmaning rivojlangani"),
        ch("Eksportning asosi nima?", ["Tayyor va yarim tayyor mahsulot", "Chet eldan kelgan tovar", "Sayyohlar soni"], ["Sotib, valyuta olamiz.", "O‘zimiz ishlab chiqargan mahsulot."], 78, "lotlar valyuta tushumini oshirib", fig="p079-sanoat-vazifalari"),
    ])

lesson("Yoqilg‘i sanoati",
    figures=[ym, gz, gaz, kom],
    cards=[
        card("Gaz", "Qashqadaryo, Buxoro, Qoraqalpog‘iston. Muborak, Qandim, Gazlida tozalanadi.", 82, "gazni qayta ishlash zavodlari, Sho‘rtan", fig="p082-gaz-zavodi", rule=True),
        card("Gaz kamayyapti", "2018-yilda 61,6 mlrd kub m edi. 2024-yilda — 41,5.", 82, "ko‘ra, O‘zbekistonda tabiiy gaz qazib", fig="c-gaz", rule=True),
        card("Neft", "Uni benzin, dizel, kerosinga ajratadi. Eng katta zavod — Qorovulbozorda.", 83, "ridagi Buxoro neftni qayta ishlash", fig="p033-yoqilgi-majmuasi", rule=True),
        card("Ikki xil ko‘mir", "Toshko‘mir — sifatli: Sharg‘un, Boysun. Qo‘ng‘ir ko‘mir — sifati past: Angren.", 83, "Toshko‘mir yuqori sifatli bo‘lib", rule=True),
        card("Ko‘mir ko‘payyapti", "2023-yil — 6,5 mln t, 2024-yil — 8,5 mln t. Asosan ochiq usulda qazib olinadi.", 84, "tonnadan 2024-yilda 8,5 million", fig="p083-komir-koni", rule=True),
        card("Tejash shart", "Gaz, neft, ko‘mir tugaydi. Qaytadan paydo bo‘lmaydi.", 84, "qazilmalari tugaydigan va qayta", rule=True),
    ],
    examples=[
        ex("Gaz necha foiz kamaydi?", "61,6 dan 41,5 ga tushdi.", ["61,6 − 41,5 = 20,1.", "20,1 : 61,6 ≈ 0,33."], "≈ 33 foiz", 82, "ko‘ra, O‘zbekistonda tabiiy gaz qazib", fig="c-gaz"),
        ex("Nega uzoqqa tashilmaydi?", "Angren ko‘miri nega joyida yoqiladi?", ["Qo‘ng‘ir ko‘mir kam issiq beradi.", "Tashish puli o‘zidan qimmatga tushadi."], "Tashish foydasiz", 83, "san qazib olingan hududda", fig="p083-komir-koni"),
    ],
    qs=[
        ch("Angrenda qaysi ko‘mir bor?", ["Qo‘ng‘ir ko‘mir", "Toshko‘mir", "Torf"], ["Sifati pastroq.", "Qo‘ng‘ir."], 83, "viloyatidagi Angren (qo‘ng‘ir"),
        ch("Neft mahsulotlari eng ko‘p qayerda chiqadi?", ["Buxoro viloyatida", "Toshkent viloyatida", "Surxondaryoda"], ["Qorovulbozor.", "80 foizdan ko‘p."], 83, "mahsulotlarini ishlab chiqarishda Buxoro", fig="p033-yoqilgi-majmuasi"),
        ch("Gaz kamaysa, avvalo nima qiyinlashadi?", ["Elektr ishlab chiqarish", "Baliq boqish", "Yo‘l qurish"], ["Elektr gazdan olinadi.", "Elektr."], 82, "olsak, gaz hajmining bunday qisqarishi", fig="c-gaz"),
        num("Ko‘mir 6,5 dan 8,5 mln t ga oshdi. Necha mln t qo‘shildi?", "2", ["8,5 − 6,5.", "2."], 84, "tonnadan 2024-yilda 8,5 million", unit="mln t"),
        ch("Benzin nimadan olinadi?", ["Neftdan", "Ko‘mirdan", "Urandan"], ["Neftni haydaymiz.", "Neft."], 83, "kerosin kabi yoqilg‘ilar bilan"),
        ch("Surgil koni qayerda?", ["Qoraqalpog‘istonda", "Andijonda", "Jizzaxda"], ["Ustyurt, gaz.", "Qoraqalpog‘iston."], 82, "Qandim, Surgil kabi yirik"),
    ])

lesson("Elektr energetikasi",
    figures=[ele, el, ies, ges, aes, qes, shes],
    cards=[
        card("Talab o‘syapti", "2010-yilda 52, 2024-yilda 82,7 mlrd kVt·soat.", 85, "ning kengayishi va maishiy texnikadan", fig="c-elektr", rule=True),
        card("IES — issiqlik", "Gaz yoki ko‘mir yoqadi. Kecha-kunduz ishlaydi, lekin havoni bulg‘aydi. Asosiysi shu.", 86, "iqlim va mavsumga bog‘liq emas", fig="p086-ies", rule=True),
        card("GES — suv", "Daryo turbinani aylantiradi. Toza, ammo suv kerak. Eng yirigi — Chorvoq.", 86, "ning oqimi turbinani aylantiradi", fig="p086-ges", rule=True),
        card("AES — atom", "Uran bilan ishlaydi. Tutun yo‘q, lekin qimmat va chiqindisi xavfli. Jizzaxda qurilyapti.", 86, "bo‘lgan talab o‘sib borayotgani", fig="p086-aes", rule=True),
        card("Quyosh stansiyasi", "Tez quriladi, arzon. Tunda ishlamaydi. Navoiy, Samarqand, Buxoro va boshqalarda bor.", 87, "Mamlaka- timizning quyoshli iqlimi", fig="p087-qes", rule=True),
        card("Shamol stansiyasi", "Qoraqalpog‘iston va Navoiyda. Bittasi 1,5–2 ming uyga yetadi.", 87, "bir vaqtning o‘zida 1,5–2 ming xonadonni", fig="p087-shes", rule=True),
    ],
    examples=[
        ex("Jon boshiga elektr", "2024-yil: 82,7 mlrd kVt·soat, 37,5 mln kishi.", ["82 700 : 37,5 ≈ 2 205."], "≈ 2 200 kVt·soat", 87, "O‘zbekistonda aholi jon boshiga", fig="c-elektr"),
        ex("Qaysi stansiya?", "Cho‘l, quyoshli, daryo yo‘q. Nima quramiz?", ["GESga suv kerak.", "Quyosh esa ko‘p."], "Quyosh stansiyasi", 87, "to‘g‘ridan to‘g‘ri elektr", fig="p087-qes"),
    ],
    qs=[
        ch("Elektrimiz asosan qayerdan keladi?", ["Issiqlik stansiyasidan", "Atom stansiyasidan", "Shamoldan"], ["Gaz yoqiladi.", "IES."], 86, "energiyasining asosiy qismi issiqlik", fig="p040-elektr-stansiyalar"),
        num("52 dan 82,7 ga oshdi. Necha mlrd kVt·soat qo‘shildi?", "30.7", ["82,7 − 52.", "30,7."], 85, "2010-yildan 2024-yilgacha elektr", unit="mlrd", fig="c-elektr"),
        ch("Eng yirik GES qaysi?", ["Chorvoq", "Farhod", "Tuyamo‘yin"], ["Chirchiq daryosida.", "Chorvoq."], 86, "yurtimizdagi dastlabki AES"),
        ch("Quyosh stansiyasining kamchiligi?", ["Tunda ishlamaydi", "Tutun chiqaradi", "Uran kerak"], ["Nur bo‘lmasa, tok yo‘q.", "Tun."], 87, "tunda yoki quyosh nuri kam", fig="p087-qes"),
        ch("AESning afzalligi nima?", ["Havoga karbonat angidrid chiqarmaydi", "Bir yilda quriladi", "Chiqindisi yo‘q"], ["Yonish yo‘q.", "Tutun yo‘q."], 86, "atmosferaga karbonat angidrid chiqarmaydi", fig="p086-aes"),
        ch("Birinchi AES qaysi viloyatda qurilyapti?", ["Jizzax", "Andijon", "Buxoro"], ["Kitobda aytilgan.", "Jizzax."], 86, "yurtimizdagi dastlabki AES"),
    ])

lesson("Kimyo sanoati",
    figures=[kim, table("t-kimyo", ["Shahar", "Nima chiqadi"], [["Chirchiq, Navoiy, Farg‘ona", "Azotli o‘g‘it"], ["Olmaliq", "Ammofos (fosforli o‘g‘it)"], ["Dehqonobod", "Kaliyli o‘g‘it"], ["Qo‘ng‘irot", "Soda"], ["Sho‘rtan, Qirqqiz", "Polietilen (plastik)"], ["Andijon, Yangiyo‘l", "Etil spirti"]])],
    cards=[
        card("Hamma joyda kimyo", "Sovun, bo‘yoq, dori, shina, o‘g‘it, plastik.", 88, "Masalan, kir yuvish kukunlari", fig="p088-kimyo-mahsulotlari", rule=True),
        card("Xomashyo xilma-xil", "Tuz, gaz, neft, o‘simlik, chiqindi, hatto havodagi azot.", 88, "tarkibidagi azotdan ham foydalanish", rule=True),
        card("Suv va elektr ko‘p kerak", "Shuning uchun zavod daryo va stansiya yonida.", 89, "Yirik suv havzalari", rule=True),
        card("O‘g‘it — eng muhimi", "Dehqonchilikka azot, fosfor va kaliy kerak.", 89, "agrokimyo tarmog‘i muhim", fig="t-kimyo", rule=True),
        card("Kombinat", "Bir zavod chiqindisi — boshqasining xomashyosi. Yonma-yon tursa, tashish tejaladi.", 89, "texnologik jihatdan o‘za", rule=True),
        card("Xavfi", "Chiqindisi zararli. Uylardan uzoqroqda quriladi.", 89, "zararli chiqindilar chiqargani sababli", rule=True),
    ],
    examples=[
        ex("Chirchiqda nega?", "O‘g‘it zavodi nega aynan Chirchiqda?", ["Daryo bor — suv yetadi.", "GES bor — elektr arzon.", "Temiryo‘l va dala yaqin."], "Suv, elektr, yo‘l bor", 90, "arda ishlab chiqarilgan energiya"),
        ex("Dehqonobodda nega?", "Kaliyli o‘g‘it zavodi nega u yerda?", ["Yonida Tubegatan koni.", "U yerda kaliy tuzi bor."], "Kon yaqin", 89, "Dehqonobod K aliyli", fig="t-kimyo"),
    ],
    qs=[
        ch("Qo‘ng‘irotda nima chiqariladi?", ["Soda", "Azotli o‘g‘it", "Etil spirti"], ["Osh tuzi yaqin.", "Soda."], 89, "Qo‘ng‘irot Soda Farg‘ona", fig="t-kimyo"),
        ch("Polietilen nimadan olinadi?", ["Gazdan", "Marmardan", "Paxtadan"], ["Sho‘rtan — gaz koni.", "Gaz."], 89, "Sho‘rtan Polietilen", fig="t-kimyo"),
        ch("Kombinat nimasi bilan foydali?", ["Tashish xarajati kamayadi", "Suv kerak bo‘lmaydi", "Ishchi kerak emas"], ["Zavodlar yonma-yon.", "Tashish kam."], 89, "transport xarajatlarini tejashga"),
        ch("Neft-kimyo zavodi qayerga quriladi?", ["Neft koni yoniga", "Shahar markaziga", "Tog‘ cho‘qqisiga"], ["Neftni tashish qimmat.", "Kon yoniga."], 89, "neft konlariga yaqinroq joylashtirish"),
        ch("Qaysi mahsulot kimyo sanoatiniki?", ["Shampun", "Non", "G‘isht"], ["Rasmdagi idishlarga qarang.", "Shampun."], 88, "Masalan, kir yuvish kukunlari", fig="p088-kimyo-mahsulotlari"),
    ])

lesson("Metallurgiya sanoati",
    figures=[met, mz],
    cards=[
        card("Qora va rangli", "Qora — temir va po‘lat. Rangli — mis, oltin, rux, qo‘rg‘oshin.", 91, "ferroqotishmalar ishlab chiqarishdan", rule=True),
        card("Bekobod", "Eng yirik po‘lat zavodi. Asosan temir-tersakni eritadi.", 91, "Bu korxona ikkilamchi xomashyo", fig="p049-metall-zavodi", rule=True),
        card("Nega Bekobodda?", "Yo‘l bor, Farhod GESi bor, Sirdaryo suvi pechni sovitadi.", 91, "pechlarni sovitish uchun suv", rule=True),
        card("Rangli metall — kon yonida", "Rudada metall juda oz. Tashishdan ko‘ra joyida eritish arzon.", 92, "Qazib olingan rudalar tarkibida oz", rule=True),
        card("Ikki gigant", "Navoiy kombinati — oltin. Olmaliq kombinati — mis, rux, qo‘rg‘oshin.", 92, "Navoiy va Olmaliq kon-metallurgiya", rule=True),
        card("Zavodga nima kerak?", "Ruda, elektr, suv, ishchi, yo‘l. Undan metall va chiqindi chiqadi.", 92, "Chunki metallarni eritish natijasida", fig="p092-metallurgiya-korxonasi", rule=True),
    ],
    examples=[
        ex("Rudani hisoblang", "Rudada 0,5 foiz mis. 1 000 t rudadan qancha mis chiqadi?", ["1 000 · 0,005 = 5."], "5 t", 92, "Qazib olingan rudalar tarkibida oz"),
        ex("Temir koni yo‘q-ku?", "Yirik temir konimiz yo‘q. Po‘lat qayerdan?", ["Eski mashina va quvurlar yig‘iladi.", "Pechda qayta eritiladi."], "Temir-tersakdan", 91, "Bu korxona ikkilamchi xomashyo", fig="p049-metall-zavodi"),
    ],
    qs=[
        ch("Eng yirik po‘lat zavodi qayerda?", ["Bekobodda", "Navoiyda", "Buxoroda"], ["Sirdaryo bo‘yida.", "Bekobod."], 91, "Metallurgiya zavodining aynan"),
        ch("Qaysi biri rangli metall?", ["Mis", "Po‘lat", "Cho‘yan"], ["Po‘lat va cho‘yan — temirdan.", "Mis."], 91, "ferroqotishmalar ishlab chiqarishdan"),
        ch("Olmaliq nimaga ixtisoslashgan?", ["Mis va rux", "Oltin", "Alyuminiy"], ["Qurama tog‘i mis konlari.", "Mis, rux, qo‘rg‘oshin."], 92, "ri, Chirchiq shahrida joylashgan"),
        ch("Rangli metall zavodi nega kon yonida?", ["Rudada metall oz, tashish qimmat", "Kon yonida havo toza", "Ishchilar tog‘ni yaxshi ko‘radi"], ["1 t rudada bir necha kg.", "Joyida eritish arzon."], 92, "Qazib olingan rudalar tarkibida oz"),
        num("Rudada 2 foiz rux. 500 t rudada necha t?", "10", ["500 · 0,02.", "10."], 92, "Qazib olingan rudalar tarkibida oz", unit="t"),
        ch("Muruntov qaysi kombinatga ruda beradi?", ["Navoiy", "Olmaliq", "Bekobod"], ["Oltin.", "Navoiy."], 92, "Viloyatdagi Muruntov oltin koni"),
    ])

lesson("Mashinasozlik",
    figures=[mt, mn],
    cards=[
        card("Mashina — faqat avtomobil emas", "Traktor, poyezd, stanok, televizor — hammasi mashinasozlik.", 94, "ishlatamiz. Lekin aslida texnika", fig="p094-mashinasozlik-tarmoqlari", rule=True),
        card("Bilimli odam kerak", "Muhandis va dasturchi. Shuning uchun zavod katta shaharda, institut yonida.", 94, "texnika yo‘nalishidagi oliy va o‘rta", rule=True),
        card("Yo‘l kerak", "Minglab detal keladi, tayyor mashina ketadi.", 95, "zavodlar asosan temiryo‘l tarmoqlari", rule=True),
        card("Metall kerak", "Bekobod — po‘lat, Olmaliq — rangli metall beradi.", 95, "rangli metall mahsulotlari bilan sanoatni", rule=True),
        card("Bitta zavod — ko‘p ish", "Bir soha o‘ssa, boshqalari ham o‘sadi. Bu multiplikativ effekt.", 96, "bir sohadagi rivojlanishning boshqa", fig="p096-mashinasozlik-natijasi", rule=True),
    ],
    examples=[
        ex("Traktor zavodi qayerda?", "Dala ko‘p, chorva ko‘p viloyatda qaysi mashina zavodi foydali?", ["Mijoz — dehqon.", "Traktor va kombayn kerak."], "Qishloq xo‘jaligi mashinalari", 95, "agrar soha rivojlangan hududlarda"),
        ex("Zanjir", "Avtozavod ochildi. Yana kimga ish chiqadi?", ["Shina, oyna, o‘rindiq zavodlari.", "Yuk tashuvchi, sotuvchi, usta."], "Ko‘p sohaga", 96, "bir sohadagi rivojlanishning boshqa", fig="p096-mashinasozlik-natijasi"),
    ],
    qs=[
        ch("Qaysi biri mashinasozlikka kiradi?", ["Stanok yasash", "Sement yasash", "Non yopish"], ["Asbob va dastgoh.", "Stanoksozlik."], 94, "ishlatamiz. Lekin aslida texnika", fig="p094-mashinasozlik-tarmoqlari"),
        ch("Poyezd va vagon zavodlari asosan qayerda?", ["Toshkentda", "Xorazmda", "Surxondaryoda"], ["Eng katta temiryo‘l tuguni.", "Toshkent."], 95, "eng yirik transport uzeli"),
        ch("Mashinasozlikka eng muhim nima?", ["Malakali ishchi", "Unumdor tuproq", "Dengiz"], ["Murakkab texnika.", "Bilimli ishchi."], 94, "ishchilarni talab qiladi"),
        ch("Multiplikativ effekt nima?", ["Bir soha boshqasini ham o‘stiradi", "Bir soha boshqasini yopadi", "Narx ikki barobar oshadi"], ["Zanjirdek.", "Birga o‘sadi."], 96, "bir sohadagi rivojlanishning boshqa"),
        ch("Zamonaviy mashinasozlik ilk bor qayerda shakllangan?", ["Buyuk Britaniyada", "Yaponiyada", "AQSHda"], ["XVIII asr sanoat inqilobi.", "Buyuk Britaniya."], 95, "bor Buyuk Britaniyada"),
    ])

lesson("Avtomobilsozlik",
    figures=[az, avt, ax],
    cards=[
        card("Asakadan boshlangan", "1996-yil: Damas, Tiko, Neksiya. 2008-yildan — Chevrolet.", 97, "avtomobillar “Chevrolet” markasi", fig="p097-avtomobil-zavodi", rule=True),
        card("Qayerdamiz?", "Dunyoda 29-o‘rin. Markaziy Osiyoda birinchimiz.", 97, "davlatlari orasida esa birinchi", rule=True),
        card("Tez o‘syapti", "2017-yilda 140 ming, 2024-yilda 430 ming yengil avtomobil.", 98, "iqtisodiyoti sezilarli darajada", fig="c-avto", rule=True),
        card("Samarqand", "Isuzu avtobusi va MAN yuk mashinasi shu yerda yig‘iladi.", 98, "Yaponiyaning ISUZU", rule=True),
        card("Eksport", "Qozog‘iston asosiy xaridorlardan. Yangi bozorlar — Afrika va Yaqin Sharq.", 98, "ning 30 dan ortiq turini ishlab", fig="p098-avto-eksport", rule=True),
        card("Elektromobil", "Tutuni yo‘q. Jizzaxda BYD zavodi 2024-yilda ochilgan.", 100, "Jizzax viloyatida “BYD”", rule=True),
    ],
    examples=[
        ex("Necha barobar?", "140,2 ming → 430,1 ming.", ["430,1 : 140,2 ≈ 3,1."], "3,1 barobar", 98, "iqtisodiyoti sezilarli darajada", fig="c-avto"),
        ex("Elektromobil doim tozami?", "Elektr ko‘mirdan olinsa-chi?", ["Mashinadan tutun chiqmaydi.", "Lekin stansiyadan chiqadi."], "Elektr toza manbadan bo‘lsa — toza", 99, "elektr energiyasi, vodorod, quyosh"),
    ],
    qs=[
        ch("Birinchi yengil avtomobil zavodi qayerda ochilgan?", ["Asakada", "Jizzaxda", "Samarqandda"], ["Andijon viloyati.", "Asaka."], 97, "ratsiyasi bilan Asaka shahrida"),
        ch("Qaysi yilda ishlab chiqarish kamaygan?", ["2021", "2019", "2023"], ["280 → 237 ming.", "2021."], 98, "iqtisodiyoti sezilarli darajada", fig="c-avto"),
        ch("Jizzaxda qanday mashina chiqadi?", ["Elektromobil", "Samolyot", "Teplovoz"], ["BYD.", "Elektromobil."], 100, "Jizzax viloyatida “BYD”"),
        ch("Elektromobilning havo uchun foydasi?", ["Tutun chiqarmaydi", "Yo‘lni buzmaydi", "Arzon turadi"], ["Yonish yo‘q.", "Tutun yo‘q."], 99, "havoning ifloslanishini kamaytirish"),
        num("2024-yilda 430 ming, 2023-yilda 421 ming. Necha ming oshdi?", "9", ["430 − 421.", "9."], 98, "iqtisodiyoti sezilarli darajada", unit="ming", fig="c-avto"),
    ])

lesson("Qurilish materiallari sanoati",
    figures=[se, oy],
    cards=[
        card("Nimalar chiqadi?", "Sement, g‘isht, oyna, gips, plitka, beton.", 101, "Qurilish materiallari sanoati sement", rule=True),
        card("Sement shaharlari", "Quvasoy, Ohangaron, Angren, Navoiy, Bekobod, Zafarobod.", 102, "sement zavodlari ishlab chiqarish", fig="p064-sherobod-sement", rule=True),
        card("Xomashyo yonida", "Sement — ohaktosh yonida. Oyna — kvars qumi yonida. Tashish arzonlashadi.", 102, "Masalan, sement zavodlari ohaktosh", rule=True),
        card("G‘ozg‘on marmari", "Navoiy viloyatida. Dunyoga mashhur.", 102, "34 ta marmar konidan", rule=True),
        card("Issiqni saqlaydigan oyna", "Ikki qavatli oyna issiqning 87 foizini xonada qoldiradi.", 103, "energiya tejovchi ikki yoki uch", fig="p102-zamonaviy-oyna", rule=True),
    ],
    examples=[
        ex("Tashish narxi", "1 t sementga 1,5 t ohaktosh kerak. Kon 100 km da. 1 t ni 1 km ga tashish — 1 000 so‘m.", ["1,5 · 100 = 150.", "150 · 1 000 = 150 000."], "150 000 so‘m", 103, "Ohak - toshni tashish qiymati"),
        ex("Zavod kon yonida bo‘lsa", "Kon 5 km da. Endi qancha?", ["1,5 · 5 · 1 000 = 7 500."], "7 500 so‘m — 20 barobar arzon", 103, "Sement zavodi ohaktosh konidan"),
    ],
    qs=[
        ch("Sementga asosiy xomashyo?", ["Ohaktosh", "Kvars qumi", "Temir ruda"], ["Tog‘dagi oq tosh.", "Ohaktosh."], 102, "Masalan, sement zavodlari ohaktosh", fig="p064-sherobod-sement"),
        ch("Oyna nimadan olinadi?", ["Kvars qumidan", "Marmardan", "Tuzdan"], ["Qum eritiladi.", "Kvars qumi."], 102, "lari zaxirasi ko‘p bo‘lgan"),
        ch("G‘ozg‘on nima bilan mashhur?", ["Marmar", "Sement", "Oltin"], ["Navoiy viloyati.", "Marmar."], 102, "34 ta marmar konidan"),
        num("1 t sementga 1,5 t ohaktosh. 40 t sementga necha t?", "60", ["40 · 1,5.", "60."], 103, "Ohak - toshni tashish qiymati", unit="t"),
        ch("Ikki qavatli oyna nega yaxshi?", ["Issiqni ushlaydi", "Yorug‘lik o‘tkazmaydi", "Yengilroq"], ["87 foiz issiq xonada qoladi.", "Issiqni ushlaydi."], 103, "energiya tejovchi ikki yoki uch", fig="p102-zamonaviy-oyna"),
        ch("Oq sement qayerda chiqadi?", ["Angrenda", "Quvasoyda", "Bekobodda"], ["Bezak uchun.", "Angren."], 102, "zakbop oq sement ishlab"),
    ])

sys.exit(finish())
