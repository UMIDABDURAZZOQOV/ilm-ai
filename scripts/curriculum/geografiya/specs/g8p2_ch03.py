import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8b/"
start("geo-uz-g8-p2", 3, "Iqtisodiyot, sanoat va energetika", "grade8/g8p2-ch03-iqtisodiyot-va-energetika.json", first=11)
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
tuz = P("iqtisodiyot-tuzilishi", 27, "r2")
biz = P("kichik-biznes", 28, "r1")
tugun = P("sanoat-tugunlari", 30, "53.8,292.6,448.4,552")
tark = P("sanoat-tarkibi", 31, "r1")
yoq = P("yoqilgi-majmuasi", 33, "r1")
yon = P("yonish-issiqligi", 34, "r1")
dina = P("yoqilgi-dinamikasi", 34, "r2")
gazd = P("gaz-davlatlari", 35, "r1")
mub = P("muborak", 36, "r1")
ng = P("neft-gaz", 37, "39.8,42.9,432.2,190")
ang = P("angren", 38, "r1")
kom = P("komir-ishlatilishi", 39, "36.7,42.3,434.1,236.4")
els = P("elektr-stansiyalar", 40, "r1")
tal = P("talimarjon", 41, "264,262.3,433.4,376")
kas = P("chirchiq-kaskadi", 42, "r1")
elo = P("elektr-osishi", 43, "r1")

lesson("Milliy iqtisodiyot nimadan iborat?",
    figures=[tuz, biz],
    cards=[
        card("Tarmoqlar", "Sanoat, qishloq xo‘jaligi, qurilish, transport, savdo, ta’lim, tibbiyot. Hammasi birga — milliy iqtisodiyot.", 29, "port, qurilish, aloqa, savdo, fan", fig="p027-iqtisodiyot-tuzilishi", rule=True),
        card("Yalpi ichki mahsulot — YIM", "Mamlakatda bir yilda yaratilgan hamma mahsulot va xizmat qiymati.", 28, "yalpi ichki mahsulot tarkibida sanoatning", rule=True),
        card("Sanoat o‘sdi", "YIMda sanoat ulushi: 2000-yilda 14,2 foiz, 2018-yilda 30,6 foiz.", 28, "2000-yilda 14,2 foizdan", rule=True),
        card("Kichik biznes", "Nonvoyxona, tikuv sexi, do‘kon. Ular ko‘p ish o‘rni beradi.", 29, "Kichik biznesni har tomonlama", fig="p028-kichik-biznes", rule=True),
        card("Ekstensiv yo‘l", "Ko‘proq yer, ko‘proq suv olib o‘sish. Orolning qurishiga ham sabab bo‘lgan.", 29, "Ekstensiv xo‘jalik yuritish – ishlab", rule=True),
        card("Intensiv yo‘l", "Fan va texnika bilan o‘sha yerdan ko‘proq olish. Suv va xomashyo tejaladi.", 29, "Intensiv xo‘jalik yuritish – fan va", rule=True),
    ],
    examples=[
        ex("Qaysi yo‘l?", "Fermer yangi yer ochmadi. Tomchilatib sug‘ordi, hosil 2 marta oshdi.", ["Yer ko‘paymadi.", "Texnika yordam berdi."], "Intensiv", 29, "Intensiv xo‘jalik yuritish – fan va"),
        ex("Ulushni toping", "YIM 1000 so‘m bo‘lsa, sanoat ulushi 30 foiz. Sanoat qancha?", ["1000 · 0,3 = 300."], "300 so‘m", 28, "yalpi ichki mahsulot tarkibida sanoatning"),
    ],
    qs=[
        ch("Ko‘proq yer ochib hosilni oshirish — qaysi yo‘l?", ["Ekstensiv", "Intensiv", "Hech qaysi"], ["Boylik ko‘proq sarflanadi.", "Ekstensiv."], 29, "Ekstensiv xo‘jalik yuritish – ishlab"),
        ch("Intensiv yo‘lda o‘sish nima hisobiga?", ["Fan va texnika", "Ko‘proq suv", "Ko‘proq yer"], ["Kam sarf, ko‘p natija.", "Fan va texnika."], 29, "Intensiv xo‘jalik yuritish – fan va"),
        num("Sanoat ulushi 14,2 foizdan 30,6 foizga oshdi. Necha foizga ko‘paydi?", "16.4", ["30,6 − 14,2.", "16,4."], 28, "2000-yilda 14,2 foizdan", unit="%"),
        ch("Qaysi biri iqtisodiyot tarmog‘i?", ["Qurilish", "Daryo", "Tog‘"], ["Odam mehnati bor.", "Qurilish."], 29, "port, qurilish, aloqa, savdo, fan", fig="p027-iqtisodiyot-tuzilishi"),
        ch("Suvni ko‘p sarflash nimaga olib keldi?", ["Orol qurishiga", "Orol to‘lishiga", "Yomg‘ir ko‘payishiga"], ["Daryo suvi dengizga yetmadi.", "Orol quridi."], 29, "Suv sarfining ko‘payishi Orol"),
        ch("Kichik biznes nega qo‘llab-quvvatlanadi?", ["Ko‘p ish o‘rni beradi", "Soliq to‘lamaydi", "Faqat bitta odam ishlaydi"], ["Har shahar va qishloqda bor.", "Ish o‘rni beradi."], 29, "biznes va xususiy tadbirkorlikni rivojlantirish", fig="p028-kichik-biznes"),
    ])

lesson("Sanoat va uni joylashtirish",
    figures=[tugun, tark],
    cards=[
        card("Sanoat nima qiladi?", "Zavod, kon va elektr stansiyalar. Boshqa hamma tarmoqqa mashina va material beradi.", 30, "tarmoqlarida texnika taraqqi- yoti sanoatga", fig="p030-sanoat-tugunlari", rule=True),
        card("Zavodga nima ko‘p kerak?", "Biriga xomashyo, biriga energiya, biriga suv, biriga ko‘p ishchi. Joyi ham shunga qarab tanlanadi.", 31, "ko‘p suv va ko‘p mehnattalab", rule=True),
        card("Kombinat", "Bir joyda bir-biriga bog‘liq bir necha zavod. Birining chiqindisi boshqasiga xomashyo.", 31, "ishlab chiqarishning kombinat shakli", rule=True),
        card("Ixtisoslashuv", "Zavod faqat bir xil narsa chiqaradi. Ishchi tez va yaxshi ishlaydi.", 32, "asosan bir xil mahsulot", rule=True),
        card("Kooperativlashuv", "Bitta mahsulotni bir necha zavod birga yasaydi. Masalan, avtomobilni.", 32, "bir qancha korxona qatna", rule=True),
        card("Majmua", "Bir-biriga bog‘langan tarmoqlar to‘plami. Masalan, yoqilg‘i-energetika majmuasi.", 32, "Ishlab chiqarish jarayoni o‘zaro bog‘langan", rule=True),
    ],
    examples=[
        ex("Qaysi shakl?", "Bir zavod shina, bir zavod oyna, bir zavod dvigatel beradi. Asakada mashina yig‘iladi.", ["Bitta mahsulot.", "Bir necha zavod qatnashadi."], "Kooperativlashuv", 32, "bir qancha korxona qatna"),
        ex("Aluminiy zavodi qayerga?", "Aluminiy eritishga juda ko‘p elektr kerak.", ["Bu — ko‘p energiya talab ish.", "Arzon elektr izlaymiz."], "Katta elektr stansiya yoniga", 31, "energiya ta- lab, ko‘p suv"),
    ],
    qs=[
        ch("Zavod faqat tugma ishlab chiqaradi. Bu…", ["Ixtisoslashuv", "Kombinat", "Majmua"], ["Bir xil mahsulot.", "Ixtisoslashuv."], 32, "asosan bir xil mahsulot"),
        ch("Tikuv fabrikasi qaysi guruhga kiradi?", ["Ko‘p mehnattalab", "Ko‘p suv talab", "Ko‘p energiya talab"], ["Ko‘p tikuvchi kerak.", "Mehnattalab."], 31, "ko‘p suv va ko‘p mehnattalab"),
        ch("Kichik zavodlar nega qishloqda quriladi?", ["Ish o‘rni kerak", "U yerda metro bor", "Yer yo‘q"], ["Aholining yarmi qishloqda.", "Ish o‘rni."], 32, "Qishloq aholisini ish bilan ta‘minlash"),
        ch("Kombinatning foydasi nimada?", ["Tashish va chiqindi kamayadi", "Ishchi kerak emas", "Suv kerak emas"], ["Zavodlar yonma-yon.", "Xarajat kamayadi."], 31, "ishlab chiqarishning kombinat shakli"),
        ch("Sanoatsiz qaysi tarmoq mashinasiz qoladi?", ["Hammasi", "Faqat transport", "Faqat dala"], ["Mashinani sanoat beradi.", "Hammasi."], 30, "tarmoqlarida texnika taraqqi- yoti sanoatga", fig="p031-sanoat-tarkibi"),
    ])

lesson("Yoqilg‘i-energetika majmuasi",
    figures=[yoq, yon, dina],
    cards=[
        card("Nimadan iborat?", "Yoqilg‘i sanoati: neft, gaz, ko‘mir. Va elektroenergetika.", 33, "Bu majmuaga yoqilg‘i", fig="p033-yoqilgi-majmuasi", rule=True),
        card("Shartli yoqilg‘i", "Yoqilg‘ilarni solishtirish uchun o‘lchov. 1 kg yaxshi toshko‘mir bergan issiqlik — 1 birlik.", 33, "1 kg toshko‘mir yonganda", fig="p034-yonish-issiqligi", rule=True),
        card("Mahalliy yoqilg‘i", "Issiqligi kam yoqilg‘ini uzoqqa tashish foydasiz. Joyida yoqiladi. Masalan, qo‘ng‘ir ko‘mir.", 33, "mahalliy yoqilg‘i hisoblanadi", rule=True),
        card("Eng tejamlisi", "Neft va gaz. Quvurda oqadi, vagon kerak emas.", 34, "Eng tejamli yoqilg‘i neft va gazdir", fig="p034-yonish-issiqligi", rule=True),
        card("Energetika balansi", "Qancha energiya olindi va qancha sarflandi — shu nisbat.", 34, "geti ka balansi deyiladi", fig="p034-yoqilgi-dinamikasi", rule=True),
    ],
    examples=[
        ex("Shartli yoqilg‘iga aylantiring", "Qo‘ng‘ir ko‘mir koeffitsienti 0,45. 10 t necha tonna shartli yoqilg‘i?", ["10 · 0,45 = 4,5."], "4,5 t", 33, "issiqlik koeffitsient darajasi 1 ga"),
        ex("Tashiymizmi?", "O‘tin og‘ir, issiqligi kam. Uni 1000 km ga tashish foydalimi?", ["Yo‘l puli ko‘p.", "Issiqligi oz."], "Yo‘q, joyida ishlatiladi", 33, "uzoq masofalarga tashilganda"),
    ],
    qs=[
        ch("Shartli yoqilg‘i nega kerak?", ["Yoqilg‘ilarni solishtirishga", "Mashina yurgizishga", "Uy qurishga"], ["Umumiy o‘lchov.", "Solishtirish uchun."], 33, "salmog‘ini taq qos lash uchun"),
        num("Gazning koeffitsienti 1,5. 100 birlik gaz necha birlik shartli yoqilg‘i?", "150", ["100 · 1,5.", "150."], 33, "issiqlik koeffitsient darajasi 1 ga", variant=True),
        ch("Qaysi yoqilg‘i mahalliy hisoblanadi?", ["Qo‘ng‘ir ko‘mir", "Neft", "Gaz"], ["Issiqligi kam.", "Uzoqqa tashilmaydi."], 33, "Issiqligi (kaloriyasi) kam", fig="p034-yonish-issiqligi"),
        ch("Gazni tashish nega arzon?", ["Quvurda oqadi", "Qopda tashiladi", "Muzlatiladi"], ["Vagon va haydovchi kerak emas.", "Quvur."], 34, "quvurlar orqali yuborish arzon"),
        ch("Tugamaydigan energiya manbai?", ["Quyosh va shamol", "Neft", "Ko‘mir"], ["Har kuni bor.", "Quyosh va shamol."], 33, "geotermal energiya kabi bitmas"),
    ])

lesson("Neft va gaz sanoati",
    figures=[ng, gazd, mub],
    cards=[
        card("Gazimiz ko‘p", "Yoqilg‘ilarimiz orasida gaz birinchi. Yiliga 60 mlrd m³ ga yaqin olingan (2018).", 35, "endilikda yiliga qazib olinayotgan gaz", fig="p035-gaz-davlatlari", rule=True),
        card("Konlar qayerda?", "Qashqadaryo, Buxoro, Surxondaryo, Farg‘ona vodiysi, Ustyurt.", 36, "Surxondaryo va Qash qadaryo", fig="p037-neft-gaz", rule=True),
        card("Gaz — toza yoqilg‘i", "Havoni ko‘mir va neftdan kam ifloslaydi. Undan o‘g‘it va plastmassa ham olinadi.", 35, "gaz havoni eng kam ifloslantiradi", rule=True),
        card("Yo‘ldosh gaz", "Neft bilan birga chiqadigan gaz.", 35, "Gazning ozroq qismi", rule=True),
        card("Neft qanday chiqadi?", "Bosim kuchli bo‘lsa, o‘zi otiladi — fontan. Eng arzoni shu. Keyin nasos tortadi.", 36, "eng arzon usuli fontan usuli", rule=True),
        card("Zavod qayerda?", "Neft iste’molchi yaqinida qayta ishlanadi. Aks holda benzin, moy, mazutga alohida quvur kerak. Zavodlar Farg‘ona, Buxoroda.", 37, "neft o‘sha yerga yetkazilib", rule=True),
    ],
    examples=[
        ex("Qishga zaxira", "Yozda gaz kam yoqiladi, qishda ko‘p. Qanday yechim topilgan?", ["Yozgi ortiqcha gaz yig‘iladi.", "Yer ostidagi omborda saqlanadi."], "Yerosti gaz omborlari", 36, "gazni yerosti omborlariga"),
        ex("Quvur yoki poyezd?", "Neftni poyezdda tashish 40 mln so‘m. Quvur 4 marta arzon.", ["40 : 4 = 10."], "10 mln so‘m", 36, "barobar arzonga tushadi", fig="p037-neft-gaz"),
    ],
    qs=[
        ch("O‘zbekistonda qaysi yoqilg‘i ko‘p?", ["Tabiiy gaz", "Neft", "Toshko‘mir"], ["Neft va ko‘mirdan ko‘p.", "Gaz."], 35, "nisbatan tabiiy gaz ancha ko‘p", fig="p035-gaz-davlatlari"),
        ch("Neftning o‘zi otilib chiqishi nima deyiladi?", ["Fontan", "Nasos", "Karyer"], ["Bosim itaradi.", "Fontan."], 36, "eng arzon usuli fontan usuli"),
        ch("Muborakda nima qilinadi?", ["Gaz qayta ishlanadi", "Mashina yig‘iladi", "Paxta tozalanadi"], ["Gazdan oltingugurt ajratiladi.", "Gaz zavodi."], 36, "Muborak gazni qayta ishlash", fig="p036-muborak"),
        ch("Neftni qayta ishlash zavodi qayerga quriladi?", ["Iste’molchi yaqiniga", "Faqat kon ustiga", "Tog‘ cho‘qqisiga"], ["Mahsulot turi ko‘p.", "Yaqinida tarqatish oson."], 37, "neft o‘sha yerga yetkazilib"),
        ch("Gaz yozda qayerga yig‘iladi?", ["Yerosti omborlariga", "Daryoga", "Bochkaga"], ["Qishga zaxira.", "Yer ostiga."], 36, "gazni yerosti omborlariga"),
        ch("Gaz yoqilg‘idan tashqari yana nima?", ["Kimyo xomashyosi", "Qurilish toshi", "Oziq-ovqat"], ["O‘g‘it, plastmassa, tola.", "Xomashyo."], 36, "kimyo sanoatining qimmatli xomashyosi"),
    ])

lesson("Ko‘mir sanoati",
    figures=[ang, kom],
    cards=[
        card("Uch kon", "Angren, Sharg‘un, Boysun. Asosiysi — Angren.", 39, "asosiy zaxiralari Angren", rule=True),
        card("Angren", "Qo‘ng‘ir ko‘mir. Yerga yaqin yotadi, ochiq usulda — karyerda olinadi.", 38, "Ko‘mir koni yer sirtiga yaqin", fig="p038-angren", rule=True),
        card("Ochiq usul arzon", "Shaxtadan 6 marta unumli.", 38, "dan 6 barobar unum li", fig="p038-angren", rule=True),
        card("Sharg‘un", "Surxondaryoda. Sifatli toshko‘mir, shaxtadan olinadi. Osma yo‘lda tog‘dan tushiriladi.", 38, "yuqori sifatli toshko‘mir", rule=True),
        card("Ko‘mir nimaga kerak?", "Elektr stansiyaga, metall eritishga, kimyoga, uyni isitishga.", 39, "metallurgiya, kimyo kabi sanoat", fig="p039-komir-ishlatilishi", rule=True),
        card("Yerni tiklash", "Karyer yerni buzadi. Uni qayta ko‘kalamzor qilish — rekultivatsiya.", 38, "maydonlar rekulti vatsiya", rule=True),
    ],
    examples=[
        ex("Solishtiring", "Angren va Sharg‘un ko‘miri. Farqi?", ["Angren: qo‘ng‘ir, ochiq, ko‘p.", "Sharg‘un: tosh, shaxta, oz."], "Sharg‘unniki sifatli, Angrenniki ko‘p va arzon", 38, "yuqori sifatli toshko‘mir"),
        ex("Unumdorlik", "Shaxtada bir konchi 5 t olsa, ochiq usulda necha tonna?", ["5 · 6 = 30."], "30 t", 38, "dan 6 barobar unum li", fig="p038-angren"),
    ],
    qs=[
        ch("Eng katta ko‘mir konimiz?", ["Angren", "Boysun", "Sharg‘un"], ["Toshkent viloyatida.", "Angren."], 39, "asosiy zaxiralari Angren", fig="p038-angren"),
        ch("Ochiq usul qachon qulay?", ["Ko‘mir yerga yaqin bo‘lsa", "Ko‘mir juda chuqur bo‘lsa", "Dengiz tagida bo‘lsa"], ["Ustini ochish oson.", "Yaqin bo‘lsa."], 38, "Ko‘mir koni yer sirtiga yaqin"),
        ch("Buzilgan yerni qayta tiklash?", ["Rekultivatsiya", "Migratsiya", "Kooperatsiya"], ["Daraxt ekiladi, tekislanadi.", "Rekultivatsiya."], 38, "maydonlar rekulti vatsiya"),
        ch("Sharg‘un ko‘miri qanday?", ["Toshko‘mir", "Qo‘ng‘ir ko‘mir", "Torf"], ["Issiqligi ko‘p.", "Toshko‘mir."], 38, "yuqori sifatli toshko‘mir"),
        ch("Briket nima?", ["Presslangan ko‘mir kukuni", "Neft turi", "Gaz quvuri"], ["Mayda ko‘mir siqiladi.", "Kesak-kesak bo‘ladi."], 38, "Briket – ko‘mir kuku"),
        num("Ochiq usul shaxtadan 6 marta unumli. Shaxtada 8 t olinsa, ochiq usulda necha tonna?", "48", ["8 · 6.", "48."], 38, "dan 6 barobar unum li", unit="t", variant=True),
    ])

lesson("Issiqlik elektr stansiyalari",
    figures=[els, tal, elo],
    cards=[
        card("IES", "Yoqilg‘i yoqiladi, bug‘ turbinani aylantiradi. Elektrimizning 90 foizga yaqini shundan olingan (2018).", 40, "energiyasining 90 foiziga", fig="p040-elektr-stansiyalar", rule=True),
        card("Yirik IESlar", "Sirdaryo, Talimarjon, Yangi Angren, Toshkent, Navoiy, Taxiatosh.", 40, "Toshkent, Angren, Yangi Angren, Navoiy", fig="p041-talimarjon", rule=True),
        card("IES qayerga quriladi?", "Yoqilg‘ini tashish qimmat bo‘lsa — kon yoniga. Elektrni uzatish qimmat bo‘lsa — shahar yoniga.", 41, "stansiyani yoqilg‘i manbayiga yaqin", rule=True),
        card("IEM", "Elektr ham, issiq suv ham beradi. Issiq suv 20 km dan keyin soviydi, shuning uchun shahar yoniga quriladi.", 41, "issiq suv 20 km dan olis masofada", rule=True),
        card("Talab o‘syapti", "1970-yilda 18,3, 2017-yilda 60,1 mlrd kW·h. Hozir 80 mlrd dan oshgan.", 43, "Elektr energiya ishlab chiqarish ning", fig="p043-elektr-osishi", rule=True),
    ],
    examples=[
        ex("Nega ko‘mir koni yonida?", "Angren IESi Angren konining yonida. Nega?", ["Qo‘ng‘ir ko‘mir og‘ir, issiqligi kam.", "Tashish qimmat. Elektr esa simdan oqadi."], "Ko‘mirni tashishdan elektrni uzatish arzon", 41, "Yangi Angren IESlarini ko‘mir koni"),
        ex("Necha marta o‘sdi?", "1970: 18,3; 2017: 60,1 mlrd kW·h.", ["60,1 : 18,3 ≈ 3,3."], "Taxminan 3,3 marta", 43, "Elektr energiya ishlab chiqarish ning", fig="p043-elektr-osishi"),
    ],
    qs=[
        ch("IES nimani yoqadi?", ["Gaz, ko‘mir, mazut", "Suv", "Shamol"], ["Issiqlik kerak.", "Yoqilg‘i."], 43, "milliard kub metr tabiiy gaz, 86 ming"),
        ch("IEM oddiy IESdan nimasi bilan farq qiladi?", ["Issiq suv ham beradi", "Suv bilan ishlaydi", "Faqat kechasi ishlaydi"], ["Ikkita mahsulot.", "Elektr va issiqlik."], 41, "issiqlik elektr markazi"),
        ch("IEM nega shahar yonida?", ["Issiq suv yo‘lda soviydi", "Shaharda ko‘mir bor", "Yer arzon"], ["20 km dan uzoqqa yetmaydi.", "Suv soviydi."], 41, "issiq suv 20 km dan olis masofada"),
        ch("Talimarjon IESi qaysi viloyatda?", ["Qashqadaryo", "Xorazm", "Andijon"], ["Gaz konlari yaqin.", "Qashqadaryo."], 41, "Qashqa daryo viloyatida Tali marjon", fig="p041-talimarjon"),
        ch("Elektrning afzalligi nimada?", ["Simdan uzoqqa tez boradi", "Qopda saqlanadi", "Og‘irligi yo‘q yuk mashinasi"], ["Vagon kerak emas.", "Simdan uzatiladi."], 41, "energiyasining simlar orqali uzatilishi"),
    ])

lesson("GES, quyosh, shamol va atom energiyasi",
    figures=[kas, els],
    cards=[
        card("GES", "Suv yuqoridan tushib turbinani aylantiradi. Yoqilg‘i kerak emas, elektri 4 marta arzon.", 42, "4 barobar arzon", fig="p042-chirchiq-kaskadi", rule=True),
        card("Birinchi GES", "1926-yil, Bo‘zsuv kanali, Toshkent.", 42, "birinchi GES 1926-yili", rule=True),
        card("Kaskad", "Bir daryoda ketma-ket GESlar. Chirchiq–Bo‘zsuvda 19 ta.", 42, "Bu kaskad GESlar soniga", fig="p042-chirchiq-kaskadi", rule=True),
        card("Quyosh va shamol", "Tutun chiqarmaydi, tugamaydi. So‘nggi yillarda katta quyosh va shamol stansiyalari qurildi.", 43, "suvining qalqishidan", rule=True),
        card("Atom stansiyasi — AES", "Uran atomi parchalanib issiqlik beradi. 1 kg uran 2,5 ming tonna ko‘mirga teng. Bizda qurilishi rejalangan.", 44, "2,5 ming tonna ko‘mir yonganda", rule=True),
        card("Energetika tizimi", "Hamma stansiya simlar bilan bitta tarmoqqa ulangan. Biri to‘xtasa, boshqasi yordam beradi.", 44, "bir markazdan boshqarib", fig="p040-elektr-stansiyalar", rule=True),
    ],
    examples=[
        ex("Uran va ko‘mir", "2 kg uran necha tonna ko‘mir o‘rnini bosadi?", ["1 kg — 2 500 t.", "2 · 2 500 = 5 000."], "5 000 t", 44, "2,5 ming tonna ko‘mir yonganda"),
        ex("GESmi yoki IES?", "Tog‘da tez daryo oqadi, ko‘mir yo‘q.", ["Suv kuchi tekin.", "Yoqilg‘ini tashish shart emas."], "GES", 42, "Tog‘ daryolariga qurilgan"),
    ],
    qs=[
        ch("GES elektri nega arzon?", ["Yoqilg‘i sotib olinmaydi", "Kam odam ishlatadi", "Tunda ishlaydi"], ["Suv o‘zi oqadi.", "Yoqilg‘i yo‘q."], 42, "tabiiy suv oqimi", fig="p042-chirchiq-kaskadi"),
        ch("Ketma-ket qurilgan GESlar nima deyiladi?", ["Kaskad", "Karyer", "Kombinat"], ["Zinapoyaga o‘xshaydi.", "Kaskad."], 42, "GESlar kaskadi", fig="p042-chirchiq-kaskadi"),
        ch("AES yoqilg‘isi?", ["Uran", "Oltin", "Torf"], ["Atom parchalanadi.", "Uran."], 43, "uran atomlaridan foydalaniladi"),
        ch("«Fizika–Quyosh» inshooti qayerda?", ["Parkentda", "Xivada", "Termizda"], ["Toshkent viloyatida.", "Parkent."], 44, "Parkent tumanida Quyosh"),
        ch("Umumiy energetika tizimining foydasi?", ["Elektr uzilmay keladi", "Sim kerak emas", "Elektr tekin"], ["Stansiyalar bir-birini to‘ldiradi.", "Uzilmaydi."], 44, "bir maromda ta‘minlanadi"),
        num("GES elektri IESnikidan 4 marta arzon. IES 400 so‘m bo‘lsa, GES necha so‘m?", "100", ["400 : 4.", "100."], 42, "4 barobar arzon", unit="so‘m", variant=True),
    ])
sys.exit(finish())
