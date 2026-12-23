import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8/"
start("geo-uz-g8-p1", 2, "O‘rta Osiyo: relyef va iqlim", "grade8/g8p1-ch02-relyef-iqlim.json", first=11)
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
osiyo = ours(B + "m-orta-osiyo.webp")
gra = P("iqlim-grafik", 47, "56,60,370,632", 90)
era = table("jadval-era", ["Era", "Davom etgan", "Tog‘ hosil bo‘lishi"], [["Arxey", "1 mlrd yil", "—"], ["Proterozoy", "2 mlrd yil", "Baykal"], ["Paleozoy", "330 mln yil", "Kaledon, gersin"], ["Mezozoy", "173 mln yil", "Kimmeriy, laramiy, nevadiy"], ["Kaynozoy", "67 mln yil", "Alp"]])

lesson("Yerning yoshi: geologik vaqt",
    figures=[era, ours(B + "m-qatlamlar.webp")],
    cards=[
        card("Geologik vaqt", "Yer po‘sti paydo bo‘lgandan bugungacha o‘tgan vaqt. U juda uzun — milliardlab yil.", 31, "ketgan vaqt geologik vaqt deyiladi", rule=True),
        card("Beshta era", "Arxey, proterozoy, paleozoy, mezozoy, kaynozoy. Biz kaynozoyda yashaymiz.", 31, "eralarga (arxey, proterozoy, paleozoy", fig="jadval-era", rule=True),
        card("Nisbiy yosh", "Qatlamlar kitob varag‘idek ustma-ust yotadi. Pastdagisi — qari, tepadagisi — yosh.", 31, "pastda yotgan qatlam oldin", fig="m-qatlamlar", rule=True),
        card("Mutlaq yosh", "Tosh necha yil oldin paydo bo‘lgan? Uni uran yordamida topadilar.", 33, "hozirgacha o‘tgan vaqt uning mutlaq yoshi", rule=True),
        card("Uran — tabiiy soat", "Uran bir xil tezlikda qo‘rg‘oshinga aylanadi. 100 g urandan 74 mln yilda 1 g qo‘rg‘oshin chiqadi.", 33, "100 g urandan 74 mln yil davomida 1 g"),
    ],
    examples=[
        ex("Qaysi qatlam qari?", "Jarlikda pastdan yuqoriga: ohaktosh, gil, qum. Eng qarisi qaysi?", ["Qatlamlar buzilmagan.", "Pastdagisi oldin yotgan."], "Ohaktosh", 31, "pastda yotgan qatlam oldin"),
        ex("Uran soati", "100 g uran bo‘lgan toshda 2 g qo‘rg‘oshin topildi. Taxminiy yoshi?", ["1 g — 74 mln yil.", "2 × 74 = 148."], "Taxminan 148 mln yil", 33, "100 g urandan 74 mln yil davomida 1 g"),
    ],
    qs=[
        ch("Hozir qaysi era davom etmoqda?", ["Kaynozoy", "Mezozoy", "Paleozoy", "Arxey"], ["Eng oxirgi era.", "Kaynozoy."], 31, "eralarga (arxey, proterozoy, paleozoy", fig="jadval-era"),
        ch("Qatlamlar buzilmagan. Eng yosh qatlam qayerda?", ["Eng tepada", "Eng pastda", "O‘rtada"], ["Yangi qatlam eskisining ustiga tushadi.", "Tepada."], 31, "Eng ustki qatlam eng yosh qatlam"),
        num("Paleozoy 330, mezozoy 173 mln yil. Paleozoy necha mln yil uzun?", "157", ["330 − 173.", "157."], 33, "geo- xronologik jadval tuzishgan", unit="mln yil", variant=True, fig="jadval-era"),
        ch("Toshning mutlaq yoshi qanday aniqlanadi?", ["Radioaktiv usul bilan", "Rangiga qarab", "Og‘irligiga qarab"], ["Uran bir xil tezlikda parchalanadi.", "Shu soat vazifasini bajaradi."], 33, "radio- logik usul bilan aniqlanmoqda"),
        ch("Alp burmalanishi qaysi erada bo‘lgan?", ["Kaynozoy", "Proterozoy", "Mezozoy"], ["Jadvalning oxirgi qatori.", "Kaynozoy."], 33, "kaynozoy erasida alp", fig="jadval-era"),
    ])

lesson("O‘rta Osiyo qanday paydo bo‘lgan? Zilzilalar",
    figures=[osiyo, era],
    cards=[
        card("Bir vaqtlar — dengiz", "Arxey va proterozoyda bu yer dengiz osti edi. Dengiz nomi — Tetis.", 34, "O‘rta Osiyo hududi dengiz ostida bo‘lgan"),
        card("Birinchi tog‘lar", "Kaledon bosqichida Shimoliy Tyanshan, gersin bosqichida Tyanshanning qolgan qismi ko‘tarilgan.", 34, "Shimoliy Tyanshan ko‘tarilgan", fig="jadval-era"),
        card("Ko‘mir qachon hosil bo‘ldi?", "Mezozoyda iqlim issiq va nam edi. Qalin o‘rmonlar qoldig‘i ko‘mirga aylangan.", 34, "qoldiqlaridan toshko‘mir va qo‘ng‘ir ko‘mir", rule=True),
        card("Alp bosqichi", "Pomir, Kopetdog‘, Hindukush ko‘tarilgan. Tyanshan qayta ko‘tarilib «yoshargan». Tog‘lar Hind okeani nam havosini to‘sgan.", 34, "yana qaytadan ko‘tarilib, yoshargan", fig="m-orta-osiyo", rule=True),
        card("Nega yer qimirlaydi?", "Hindiston-Avstraliya plitasi Yevrosiyo plitasiga tiralgan. Tog‘lar hali ham ko‘tarilmoqda.", 34, "Avstraliya plitalari to‘qnashgan chegarada", rule=True),
        card("Kuchli zilzilalar", "1948 — Ashxobod, 1966 — Toshkent, 1976 — Gazli. Kuchsizlari yiliga 1 000 martadan ko‘p.", 35, "1948- yilda Ashxobodda, 1 966- yilda"),
    ],
    examples=[
        ex("Yosh tog‘ — baland tog‘", "Pomir 7 495 m, Qozog‘iston past tog‘lari ancha past. Nega?", ["Qozog‘iston tog‘lari juda qari, yemirilgan.", "Pomir yosh, hali ko‘tarilmoqda."], "Yoshi va yemirilish har xil", 34, "Tog‘- larning hosil bo‘lishi hozir ham davom", fig="m-orta-osiyo"),
        ex("Qayer xavfliroq?", "Zilzila Qoraqum o‘rtasida ko‘pmi yoki Tyanshan yonidami?", ["Zilzila tog‘ ko‘tarilayotgan joyda ko‘p.", "Tyanshan shunday joy."], "Tyanshan yonida", 34, "Pomir va Tyanshan tog‘lari hamda ularning atrofida", fig="m-orta-osiyo"),
    ],
    qs=[
        ch("O‘rta Osiyo o‘rnida qadimda qaysi dengiz bo‘lgan?", ["Tetis", "Qizil dengiz", "Marjon dengizi"], ["U hozir yo‘q.", "Tetis."], 34, "O‘rta Osiyoni qoplab yotgan Tetis dengizi"),
        ch("Pomir qaysi bosqichda ko‘tarilgan?", ["Alp", "Baykal", "Kaledon"], ["Pomir — yosh tog‘.", "Alp bosqichi."], 34, "Alp burmalanishi natijasida Orqaoloy", fig="jadval-era"),
        ch("Zilzilaning asosiy sababi nima?", ["Plitalar to‘qnashuvi", "Kuchli shamol", "Ko‘p yomg‘ir"], ["Ikki plita bir-birini itaradi.", "Yer qimirlaydi."], 34, "Avstraliya plitalari to‘qnashgan chegarada"),
        ch("Ko‘mir nimadan hosil bo‘lgan?", ["Qadimgi o‘simliklardan", "Vulqon kulidan", "Dengiz tuzidan"], ["Mezozoyda o‘rmonlar bo‘lgan.", "O‘simlik qoldig‘idan."], 34, "qoldiqlaridan toshko‘mir va qo‘ng‘ir ko‘mir"),
        num("Toshkent zilzilasi 1966, Gazli zilzilasi 1976- yilda bo‘lgan. Orasi necha yil?", "10", ["1976 − 1966.", "10."], 35, "1976- yilda Gazlida va 1992- yilda", unit="yil"),
    ])

lesson("O‘rta Osiyoning yerosti boyliklari",
    figures=[osiyo, table("jadval-qazilma", ["Boylik", "Qayerda?"], [["Toshko‘mir", "Qarag‘anda, Ekibastuz, Sharg‘un, Boysun"], ["Qo‘ng‘ir ko‘mir", "Ohangaron vodiysi"], ["Neft va gaz", "Tengiz, Ko‘kdumaloq, Farg‘ona, Qarshi cho‘li"], ["Temir", "To‘rg‘ay"], ["Rangli metall, oltin", "Olmaliq, Muruntov, Jezqazg‘an"], ["Marmar", "G‘ozg‘on, Omonqo‘ton"]])],
    cards=[
        card("Uch guruh", "Yoqilg‘i, rudali va rudasiz qazilmalar. O‘lkada uchalasi ham bor.", 35, "yoqilg‘i, rudali va rudasiz foydali", rule=True),
        card("Yoqilg‘i", "Ko‘mir — Qarag‘anda va Ohangaron. Neft va gaz — tekisliklarda va vodiylarda.", 35, "Markaziy Qozog‘iston (Qarag‘anda, Ekibastuz)", fig="jadval-qazilma"),
        card("Birinchi neft", "Farg‘onadagi Chimyon koni 1880- yilda ochilgan, 1904- yilda ishga tushgan.", 35, "(Chimyon koni) 1880- yilda ochilgan"),
        card("Metallar", "Eng yirik temir koni — To‘rg‘ayda. Olmaliq — mis, Muruntov — oltin.", 35, "eng yirigi To‘rg‘ay supasimon", fig="jadval-qazilma"),
        card("Marmar, tuz, fosforit", "G‘ozg‘on marmari Nurotada. Fosforit Qizilqum va Qoratovda.", 35, "Nurota tog‘ida (G‘ozg‘on)", fig="jadval-qazilma"),
        card("Nega neft tekislikda, metall tog‘da?", "Neft cho‘kindi qatlamlarda yig‘iladi. Metall magma chiqqan yoriqlarda — tog‘da ko‘p.", 35, "Rangli metall konlari Qozog‘iston past", fig="m-orta-osiyo", rule=True),
    ],
    examples=[
        ex("Kutish vaqti", "Chimyon koni 1880- yilda ochildi, 1904- yilda ishladi. Oraliq necha yil?", ["1904 − 1880 = 24."], "24 yil", 35, "(Chimyon koni) 1880- yilda ochilgan"),
        ex("Guruhini toping", "Marmar yonmaydi va undan metall olinmaydi. U qaysi guruhda?", ["Yoqilg‘i emas.", "Ruda ham emas."], "Rudasiz qazilma", 35, "Marmar konlarining eng yiriklari", fig="jadval-qazilma"),
    ],
    qs=[
        ch("O‘zbekistondagi yirik qo‘ng‘ir ko‘mir koni qayerda?", ["Ohangaron vodiysida", "Ustyurtda", "Xorazmda"], ["Toshkent viloyatida.", "Ohangaron."], 35, "ko‘mirning yirik koni Ohangaron vodiysida", fig="jadval-qazilma"),
        ch("Eng yirik temir ruda koni qaysi hududda?", ["To‘rg‘ay", "Pomir", "Qoraqum"], ["Qozog‘iston shimolida.", "To‘rg‘ay."], 35, "eng yirigi To‘rg‘ay supasimon", fig="m-orta-osiyo"),
        ch("G‘ozg‘on nima bilan mashhur?", ["Marmar", "Neft", "Ko‘mir"], ["U Nurota tog‘ida.", "Marmar."], 35, "Nurota tog‘ida (G‘ozg‘on)", fig="jadval-qazilma"),
        ch("Qaysi biri yoqilg‘i emas?", ["Fosforit", "Gaz", "Ko‘mir", "Neft"], ["Uch xili yonadi.", "Fosforitdan o‘g‘it olinadi."], 35, "Fosforit konlari Qoratov, Qizilqum"),
        ch("Neft odatda qayerda yig‘iladi?", ["Cho‘kindi qatlamlarda", "Muzlikda", "Qotgan lavada"], ["Konlar Qoraqum, Ustyurt, vodiylarda.", "Bular cho‘kindi qatlamli tekisliklar."], 35, "Yirik gaz va neft konlari, shuningdek, Qoraqumda"),
    ])

lesson("O‘rta Osiyoning tog‘ va tekisliklari",
    figures=[osiyo, P("tosh-ustun", 37, "r1"), P("dinozavrlar", 37, "r2")],
    cards=[
        card("Turon tekisligi", "O‘lkaning katta qismi. Qoraqum va Qizilqum shu yerda. Relyefni shamol yasaydi: barxan va qum tepalari.", 36, "asosiy relyef shakllari barxanlar", fig="m-orta-osiyo", rule=True),
        card("Ustyurt", "Orol va Kaspiy orasidagi baland tekislik. Cheti tik jarlik — «chink».", 36, "«chink» deb ataladigan ba- land, tik jarliklar", fig="m-orta-osiyo", rule=True),
        card("Tog‘ oralig‘i vodiylari", "Farg‘ona, Zarafshon, Mirzacho‘l. Daryolar loyqa keltirgan — yeri unumdor.", 37, "vohalarga aylantirilgan eng unumdor yerlar"),
        card("Tyanshan", "Sharqdagi eng katta tog‘ tizimi. Eng baland joyi — G‘alaba cho‘qqisi, 7 439 m.", 37, "Xontangri tog‘laridir (G‘alaba cho‘qqisi", fig="m-orta-osiyo", rule=True),
        card("Pomir", "Somoniy cho‘qqisi — 7 495 m. Eng uzun muzlik — Fedchenko ham shu yerda.", 37, "nuqtasi Somoniy cho‘qqisi bo‘lib", fig="m-orta-osiyo", rule=True),
        card("Tabiat haykaltaroshi", "Shamol va suv toshni yemiradi. Zomindagi «Tosh ustun» va «Dinozavrlar kurashi» shunday paydo bo‘lgan.", 38, "shamol va suv ta‘sirida turli relyef", figs=["p037-tosh-ustun", "p037-dinozavrlar"]),
    ],
    examples=[
        ex("Qaysi baland?", "Somoniy 7 495 m, G‘alaba 7 439 m. Farqi qancha?", ["7 495 − 7 439 = 56."], "Somoniy 56 m baland", 37, "bo‘lib, balandligi 7495 m"),
        ex("Nega barxan tog‘da yo‘q?", "Barxan faqat cho‘lda bor. Nega?", ["Barxan quruq qumdan hosil bo‘ladi.", "Tog‘da yer nam va toshli."], "Quruq qum va shamol faqat cho‘lda", 36, "nurash va shamol relyef hosil qiluvchi"),
    ],
    qs=[
        ch("O‘rta Osiyoning eng baland cho‘qqisi qaysi?", ["Somoniy", "G‘alaba", "Hazrati Sulton"], ["U Pomirda.", "7 495 m."], 37, "nuqtasi Somoniy cho‘qqisi bo‘lib"),
        ch("«Chink» nima?", ["Ustyurt chetidagi tik jar", "Qum tepasi", "Tog‘ ko‘li"], ["Ustyurt atrofdan keskin ko‘tariladi.", "Cheti — chink."], 36, "«chink» deb ataladigan ba- land, tik jarliklar", fig="m-orta-osiyo"),
        ch("Qizilqum qaysi tekislikda?", ["Turon", "To‘rg‘ay", "Hind-Gang"], ["Xaritaga qarang.", "Turon tekisligi."], 36, "Qoraqum hamda Qizilqum joylashgan", fig="m-orta-osiyo"),
        ch("Bu tosh ustunni nima yasagan?", ["Shamol va suv", "Odamlar", "Hayvonlar"], ["Tosh ming yillab yemirilgan.", "Shamol va suv."], 38, "shamol va suv ta‘sirida turli relyef", fig="p037-tosh-ustun"),
        ch("Nega vodiylar yeri unumdor?", ["Suv tog‘dan loyqa keltirgan", "Shamol qum keltirgan", "U yer baland"], ["Loyqada oziq moddalar ko‘p.", "Uni oqar suv yotqizgan."], 37, "doimiy oqar suvlar oqizib keltirib"),
        ch("Eng uzun muzlik qayerda?", ["Pomirda", "Tyanshanda", "Kopetdog‘da"], ["Uning nomi — Fedchenko.", "Pomir."], 37, "O‘rta Osiyodagi eng uzun muzlik"),
    ])

lesson("Iqlimga nima ta’sir qiladi? Quyosh radiatsiyasi",
    figures=[P("nur-toshkent", 39, "r1"), P("nur-yoz", 39, "r2"), P("nur-qish", 39, "r3")],
    cards=[
        card("Uch omil", "Geografik o‘rin va Quyosh, havo massalari, relyef. Iqlim shu uchovidan tuziladi.", 38, "harakati, joyning relyef tuzilishi", rule=True),
        card("Quyosh radiatsiyasi", "Quyoshdan yerga keladigan nur va issiqlik.", 38, "issiqligi Quyosh radiatsiyasi deb ataladi", rule=True),
        card("Tik nur — issiq", "Nur tik tushsa, kichik joyga yig‘iladi — qattiq qizdiradi. Qiya tushsa, yoyilib ketadi.", 40, "yuza- siga qancha tik tushsa", fig="p039-nur-toshkent", rule=True),
        card("Shimol va janub", "Janubda nur tikroq, shuning uchun issiqlik ko‘proq.", 40, "Yalpi radiatsiya shimolga tomon kamayib boradi", figs=["p039-nur-yoz", "p039-nur-qish"]),
        card("Yalpi radiatsiya", "To‘g‘ri nur + bulut va changda tarqalgan nur. Qoraqum janubida — 150 kkal/sm².", 40, "radiatsiya birgalikda yalpi radiatsiya deb", rule=True),
        card("Kun uzunligi", "Dekabrda janubda kun 1 soat 10 minut uzun. Iyunda esa shimolda uzunroq.", 40, "nis- batan taxminan 1 soat -u 10 minut uzun"),
    ],
    examples=[
        ex("Yalpi radiatsiyani toping", "To‘g‘ri radiatsiya 110, tarqoq 40 kkal/sm². Yalpi qancha?", ["Yalpi = to‘g‘ri + tarqoq.", "110 + 40 = 150."], "150 kkal/sm²", 40, "radiatsiya birgalikda yalpi radiatsiya deb"),
        ex("Yoz va qish", "Rasmda A — iyun, B — dekabr. Nega dekabrda sovuq?", ["Dekabrda nur qiya tushadi.", "Bir xil nur katta joyga yoyiladi."], "Nur qiya tushgani uchun", 40, "yuza- siga qancha tik tushsa", fig="p039-nur-toshkent"),
    ],
    qs=[
        ch("Nur qanday tushsa, yer ko‘proq isiydi?", ["Tik", "Qiya", "Farqi yo‘q"], ["Tik nur kichik joyga yig‘iladi.", "Tik."], 40, "yuza- siga qancha tik tushsa", fig="p039-nur-toshkent"),
        num("To‘g‘ri radiatsiya 95, tarqoq 35 kkal/sm². Yalpi qancha?", "130", ["95 + 35.", "130."], 40, "radiatsiya birgalikda yalpi radiatsiya deb", unit="kkal/sm²", variant=True),
        ch("Qayerda radiatsiya ko‘proq?", ["Qoraqum janubida", "Qozog‘iston shimolida", "To‘rg‘ayda"], ["Janubda nur tikroq.", "Qoraqum janubi."], 40, "Yalpi radiatsiya Qoraqum cho‘lining janubida"),
        ch("Tarqoq radiatsiya nimadan paydo bo‘ladi?", ["Bulut va chang nurni sochadi", "Yer aylanadi", "Oy yoritadi"], ["Nur yo‘lda tarqaladi.", "Bulut, chang, bug‘ sababli."], 40, "atmosferada tarqoq radiatsiya vujudga"),
        ch("Qaysi biri iqlimga ta’sir qiluvchi asosiy omil emas?", ["Foydali qazilma", "Geografik o‘rin", "Havo massalari", "Relyef"], ["Uch omilni eslang.", "Qazilma iqlimni yaratmaydi."], 38, "harakati, joyning relyef tuzilishi"),
    ])

lesson("Havo massalari, siklon va antisiklon",
    figures=[P("havo-frontlari", 41, "r1"), P("siklon", 42, "r1"),
             table("jadval-siklon", ["", "Siklon", "Antisiklon"], [["Markazda bosim", "Past", "Yuqori"], ["Havo", "Ko‘tariladi", "Pastga tushadi"], ["Ob-havo", "Bulutli, yog‘in", "Ochiq, quruq"], ["Aylanishi (shimolda)", "Soat miliga teskari", "Soat mili bo‘yicha"]])],
    cards=[
        card("Havo massasi", "Xususiyati bir xil, juda katta havo to‘plami. To‘rt xil: arktika, mo‘tadil, tropik, ekvator.", 41, "to‘plamlari havo massalari deyiladi", rule=True),
        card("Bizga qaysilari keladi?", "Arktika — sovuq va quruq. Mo‘tadil — salqin, yog‘inli. Tropik — yozda issiq va quruq.", 41, "Arktika havo massalari qishda Shimoliy Muz", rule=True),
        card("Havo fronti", "Ikki xil havo uchrashgan zona. U yerda ob-havo tez o‘zgaradi.", 42, "oraliq zona, ya‘ni havo fronti hosil", fig="p041-havo-frontlari", rule=True),
        card("Siklon", "Markazida bosim past. Havo ko‘tariladi, soviydi — yomg‘ir yog‘adi.", 43, "Yuqoriga ko‘tarilayotgan havo sovib", fig="p042-siklon", rule=True),
        card("Antisiklon", "Markazida bosim yuqori. Havo pastga tushadi — osmon ochiq. Yozda issiq, qishda qattiq sovuq.", 43, "havo yuqoridan pastga tushadi", fig="jadval-siklon", rule=True),
    ],
    examples=[
        ex("Ob-havoni ayting", "Barometr pasaymoqda, bosim tushib ketdi. Nima kutish kerak?", ["Bosim past — siklon yaqin.", "Siklon yog‘in keltiradi."], "Bulut va yog‘in", 43, "suv bug‘lariga to‘yinadi va yog‘ingarchilik", fig="jadval-siklon"),
        ex("Qaysi front?", "Havo birdan sovib, jala quydi. Bu qaysi front?", ["Iliq front sekin ilitadi.", "Keskin sovish — sovuq front."], "Sovuq front", 42, "Sovuq front uchun, aksincha", fig="p041-havo-frontlari"),
    ],
    qs=[
        ch("Siklon markazida bosim qanday?", ["Past", "Yuqori", "O‘zgarmaydi"], ["Havo yuqoriga ko‘tariladi.", "Past."], 42, "Ularning ba‘zilari markazida havo bosi- mi", fig="p042-siklon"),
        ch("Antisiklonda osmon ko‘pincha qanday?", ["Ochiq", "Bulutli", "Tumanli va yomg‘irli"], ["Havo tushadi va isiydi.", "Bulut hosil bo‘lmaydi."], 43, "bulut vujudga kelishi va yog‘ingarchilik", fig="jadval-siklon"),
        ch("Qishda eng sovuq havo qayerdan keladi?", ["Arktikadan", "O‘rta dengizdan", "Hind okeanidan"], ["Shimoliy Muz okeani ustidan.", "Arktika havosi."], 41, "Arktika havo massalari qishda Shimoliy Muz"),
        ch("Shimoliy yarimsharda siklonda havo qanday aylanadi?", ["Soat miliga teskari", "Soat mili bo‘yicha", "Aylanmaydi"], ["Antisiklonda aksincha.", "Teskari."], 42, "markazga tomon soat strelkasi harakatiga teskari", fig="p042-siklon"),
        ch("Havo fronti nima?", ["Ikki havo massasi chegarasi", "Tog‘ cho‘qqisi", "Kuchli shamol nomi"], ["Iliq va sovuq havo uchrashadi.", "Oradagi zona — front."], 42, "oraliq zona, ya‘ni havo fronti hosil", fig="p041-havo-frontlari"),
        ch("Yozda O‘rta Osiyoda qaysi havo turadi?", ["Quruq tropik", "Arktika", "Ekvator"], ["U issiq va changli.", "Kontinental tropik."], 42, "kontinental tropik havo massasi"),
    ])

lesson("Tekislik iqlimi: qish va yoz",
    figures=[osiyo, gra],
    cards=[
        card("Qishda ikki kuch", "Shimoldan Sibir antisikloni sovuq olib keladi. Janubdan siklonlar iliq havo olib keladi.", 43, "Markaziy Osiyo (Sibir) antisikloni", rule=True),
        card("Janub siklonlari", "Kaspiy janubi, Murg‘ob va Tajan tomondan kiradi. Harorat 10–20 °C ko‘tariladi, yomg‘ir yog‘adi.", 44, "Yo- g‘inlar — yomg‘ir, ba‘zan qor ana shu", fig="m-orta-osiyo"),
        card("Sovuq bostirib kirsa", "Shimoldan Arktika havosi kelsa, −10…−20 °C, shimoli-sharqda −45 °C gacha sovuq bo‘ladi.", 44, "shimoli sharqida harorat –35 –45°C"),
        card("Yozda — Turon havosi", "Yer qizib, o‘z issiq va quruq havosi paydo bo‘ladi. O‘rtacha 30 °C atrofida.", 44, "Turon kontinental tropik havosi tarkib", rule=True),
        card("Nega yozda salqin tushmaydi?", "Shimoldan havo keladi, lekin issiq yerga tegib tez isiydi. Yomg‘ir ham bermaydi.", 44, "yer betiga tegib tezda isiydi", rule=True),
    ],
    examples=[
        ex("Yanvarda yomg‘ir", "Yanvarda birdan iliydi va yomg‘ir yog‘di. Sababi?", ["Janubdan siklon kelgan.", "U iliq tropik havo olib keladi."], "Janubiy siklon", 44, "Siklonlar keltirgan iliq tropik havo"),
        ex("Grafikni o‘qing", "Dushanbeda yiliga 611 mm, G‘azalida 118 mm yog‘in. Necha mm farq?", ["611 − 118 = 493."], "493 mm", 47, "yog‘inlarning oylar bo‘yicha taqsimlanishi", fig="p047-iqlim-grafik"),
    ],
    qs=[
        ch("Qishda iliq siklonlar qaysi tomondan keladi?", ["Janub va janubi-g‘arbdan", "Shimoldan", "Shimoli-sharqdan"], ["Shimolda Sibir sovug‘i.", "Janubdan."], 44, "hududiga janubi g‘arb va janub- dan kirib"),
        ch("Sibir antisikloni qanday ob-havo beradi?", ["Ochiq va sovuq", "Issiq va nam", "Iliq va yomg‘irli"], ["Antisiklonda osmon ochiq.", "Qishda yer qattiq soviydi."], 43, "bo‘lib, kechalari yer yuzasi yanada soviy- di"),
        ch("Turon tropik havosi qanday?", ["Issiq va quruq", "Sovuq va nam", "Salqin va nam"], ["U cho‘l ustida paydo bo‘ladi.", "Issiq, quruq."], 44, "Turon kontinental tropik havosi tarkib"),
        ch("G‘arbdan keladigan nam havo qayerda to‘yinadi?", ["Atlantika va O‘rta dengizda", "Orol dengizida", "Tinch okeanda"], ["U uzoq g‘arbdan keladi.", "Atlantika, O‘rta va Qora dengiz."], 44, "massalari Atlantika okeani, O‘rta dengiz"),
        ch("Grafikda qaysi shaharda yog‘in eng ko‘p?", ["Dushanbe", "G‘azali", "Mashhad"], ["Sonlarni solishtiring: 611, 118, 247.", "Dushanbe."], 47, "yog‘inlarning oylar bo‘yicha taqsimlanishi", fig="p047-iqlim-grafik"),
    ])

lesson("Tog‘ iqlimi",
    figures=[P("tog-manzara", 4, "67.5,176,184,303"), osiyo],
    cards=[
        card("Baland — salqin", "Har 1 000 m ga ko‘tarilsangiz, harorat taxminan 6 °C pasayadi.", 45, "havo ha- rorati esa pasaya boradi", rule=True),
        card("Yog‘in ko‘proq", "Balandda bosim kam, havo tiniq, yog‘in ko‘p.", 45, "namlik va yog‘in-sochin ko‘payadi", fig="p004-tog-manzara", rule=True),
        card("G‘arbiy yonbag‘ir — nam", "Nam shamol g‘arbdan keladi. Tog‘ uni ko‘taradi, havo soviydi, yomg‘ir yog‘adi.", 45, "g‘arbiy va janubi-g‘arbiy yonbag‘irlarida yaqqol", fig="m-orta-osiyo", rule=True),
        card("Tog‘-vodiy shamoli", "Kunduzi pastdan tepaga esadi, kechasi tepadan pastga.", 45, "Bu shamol kunduzi vodiy bo‘ylab pastdan", rule=True),
        card("Qor uzoq turadi", "Tog‘da qish uzoq, yoz qisqa. Qor daryolarga suv beradi.", 45, "Baland tog‘- larda qor ko‘p yog‘ib"),
    ],
    examples=[
        ex("Tog‘ tepasida necha daraja?", "Etakda 30 °C. Joy undan 2 000 m baland. U yerda necha daraja?", ["1 000 m — 6 °C.", "2 × 6 = 12. 30 − 12 = 18."], "Taxminan 18 °C", 45, "havo ha- rorati esa pasaya boradi"),
        ex("Kechasi nega salqin?", "Tog‘ qishlog‘ida kechasi salqin shabada esadi. Qayerdan?", ["Kechasi tepadagi havo tez soviydi.", "Sovuq havo og‘ir, pastga oqadi."], "Tog‘ tepasidan", 46, "yuqoridan pastga esib, salqin havo"),
    ],
    qs=[
        num("Etakda 24 °C. 3 000 m balandroqda harorat taxminan necha daraja? (1 000 m — 6 °C)", "6", ["3 × 6 = 18.", "24 − 18 = 6."], 45, "havo ha- rorati esa pasaya boradi", unit="°C", variant=True),
        ch("Balandga chiqqanda bosim nima bo‘ladi?", ["Pasayadi", "Ortadi", "O‘zgarmaydi"], ["Tepada havo siyrak.", "Pasayadi."], 45, "oshadi, havo bo- simi pasayadi"),
        ch("Qaysi yonbag‘irda yog‘in ko‘p?", ["G‘arbiy", "Sharqiy", "Hammasida teng"], ["Nam havo g‘arbdan keladi.", "G‘arbiy."], 45, "g‘arbiy va janubi-g‘arbiy yonbag‘irlarida yaqqol"),
        ch("Kunduzi tog‘-vodiy shamoli qayoqqa esadi?", ["Pastdan tepaga", "Tepadan pastga", "Esmaydi"], ["Kunduzi yonbag‘ir isiydi, havo ko‘tariladi.", "Tepaga."], 45, "Bu shamol kunduzi vodiy bo‘ylab pastdan"),
        ch("Tog‘ iqlimining belgisi qaysi?", ["Qish uzoq, yoz qisqa", "Yil bo‘yi jazirama", "Yog‘in deyarli yo‘q"], ["Tepada salqin.", "Qish uzoq."], 45, "qish davri uzoq, yoz qisqaroq bo‘ladi"),
    ])

lesson("Qozog‘iston iqlimi va Turon iqlimi",
    figures=[gra, osiyo, table("jadval-ikki-iqlim", ["", "Turon (janub)", "Qozog‘iston (shimol)"], [["Mintaqa", "Subtropikka yaqin", "Mo‘tadil"], ["Qish", "Yumshoq, siklonlar", "Qahraton, antisiklon"], ["Yoz", "Jazirama, quruq", "O‘zgaruvchan, yog‘inli"], ["Yog‘in", "Asosan qish va bahorda", "Yoz va qishda teng"]])],
    cards=[
        card("Ikki iqlimiy o‘lka", "Shimolda — Qozog‘iston iqlimi. Janubda — Turon iqlimi.", 46, "1) Qozog‘iston iqlimi; 2) Turon iqlimi", fig="m-orta-osiyo", rule=True),
        card("Chegara qayerda?", "Ustyurt janubi, Qizilqum shimoli, Qoratov va Farg‘ona tizmasi bo‘ylab. Aniq chiziq emas.", 46, "Undan keyin chegara Qoratov, Talas Olatovi", fig="m-orta-osiyo"),
        card("Turon iqlimi", "Yoz jazirama va quruq. Yog‘in asosan qish va bahorda. Yozda faqat 2–5 foiz.", 48, "2–5 foizi yoz oylariga to‘g‘ri", fig="jadval-ikki-iqlim", rule=True),
        card("Qozog‘iston iqlimi", "Qish uzoq va qahraton, qor qalin. Yozgi va qishki yog‘in deyarli teng.", 48, "qishki va yozgi yog‘inlar miqdori deyarli teng", fig="jadval-ikki-iqlim", rule=True),
        card("Grafikdan ko‘ramiz", "Dushanbeda yozda ustunlar yo‘q — yomg‘ir yo‘q. Ostonada yozda ham yog‘adi.", 47, "yog‘inlarning oylar bo‘yicha taqsimlanishi", fig="p047-iqlim-grafik"),
    ],
    examples=[
        ex("Yozgi yog‘in qancha?", "Dushanbeda yiliga 611 mm. Yozda 4 foizi yog‘adi. Necha mm?", ["611 × 0,04 ≈ 24."], "Taxminan 24 mm", 48, "2–5 foizi yoz oylariga to‘g‘ri", fig="p047-iqlim-grafik"),
        ex("Qaysi iqlim?", "Shaharda qishda −20 °C, qor qalin, yozda yomg‘ir yog‘adi. Qaysi iqlim?", ["Qish qahraton.", "Yozda ham yog‘in bor."], "Qozog‘iston iqlimi", 48, "qahraton qish uzoq davom etadi", fig="jadval-ikki-iqlim"),
    ],
    qs=[
        ch("Toshkent qaysi iqlim o‘lkasida?", ["Turon", "Qozog‘iston", "Arktika"], ["U janubiy qismda.", "Yozi quruq — Turon."], 48, "O‘rta Osiyoning janubiy q ismini egallagan", fig="m-orta-osiyo"),
        ch("Turon iqlimida yog‘in qachon ko‘p?", ["Qish va bahorda", "Yozda", "Kuzning boshida"], ["Siklonlar shu paytda keladi.", "Qish va bahor."], 48, "qish va bahor oylariga, atigi", fig="p047-iqlim-grafik"),
        ch("Qozog‘istonda qishda nima hukmron?", ["Antisiklon", "Tropik havo", "Musson"], ["Sibir sovug‘i.", "Antisiklon."], 48, "Osiyo antisiklonining ta‘siri katta", fig="jadval-ikki-iqlim"),
        num("Ostonada yiliga 311 mm, G‘azalida 118 mm yog‘in. Farqi necha mm?", "193", ["311 − 118.", "193."], 47, "yog‘inlarning oylar bo‘yicha taqsimlanishi", unit="mm", variant=True, fig="p047-iqlim-grafik"),
        ch("Qaysi belgi Turon iqlimiga xos?", ["Yoz quruq va jazirama", "Yozda ko‘p yomg‘ir", "Qalin qor uzoq yotadi"], ["Yozda yog‘in 2–5 foiz.", "Quruq va jazirama."], 48, "2–5 foizi yoz oylariga to‘g‘ri", fig="jadval-ikki-iqlim"),
    ])
sys.exit(finish())
