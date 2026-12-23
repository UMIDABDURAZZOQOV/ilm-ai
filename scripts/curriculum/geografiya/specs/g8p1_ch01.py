import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8/"
start("geo-uz-g8-p1", 1, "O‘rta Osiyo. Xarita va vaqt", "grade8/g8p1-ch01-xaritalar.json", first=1)
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
osiyo, siyosiy = ours(B + "m-orta-osiyo.webp"), ours(B + "m-orta-osiyo-siyosiy.webp")
olka = P("yevrosiyo-olkalar", 5, "46,72,410,606", 90)
topo = P("topografik", 21, "45,75,428,497")

lesson("O‘rta Osiyo — qanday o‘lka?",
    figures=[osiyo, olka, P("tog-manzara", 4, "67.5,176,184,303")],
    cards=[
        card("Tabiiy o‘lka nima?", "Tabiati o‘xshash, chegarasi ham tabiiy bo‘lgan katta hudud. Yevrosiyoda bunday o‘lka 14 ta.", 4, "tabiiy chegaralari bilan ajralib turadigan yirik", fig="p005-yevrosiyo-olkalar", rule=True),
        card("Qayerda joylashgan?", "Yevrosiyo materigining deyarli qoq o‘rtasida. Okeandan uzoq.", 4, "materigining deyarli qoq o‘rtasida joylashgan", fig="m-orta-osiyo"),
        card("Yer yuzasi uch qism", "G‘arbda — pasttekislik va cho‘l. Shimolda — qir va dasht. Sharq va janubda — baland tog‘lar.", 4, "yer yuzasining tuzilishiga ko‘ra uch qismga", fig="m-orta-osiyo", rule=True),
        card("Iqlimi keskin", "Qishda −50 °C gacha sovuq, yozda Qoraqumda +54 °C gacha issiq kuzatilgan.", 6, "Qoraqumda +54°C ga yetgani kuzatilgan"),
        card("Cho‘l va muzlik yonma-yon", "G‘arbda suvsiz cho‘l, sharqdagi tog‘larda doimiy qor va muz.", 6, "tog‘larda juda katta maydonlarni doimiy qor", fig="p004-tog-manzara"),
    ],
    examples=[
        ex("Harorat farqi", "Eng sovuq −50 °C, eng issiq +54 °C. Farqi necha daraja?", ["Noldan pastga 50, yuqoriga 54.", "50 + 54 = 104."], "104 °C", 6, "Qoraqumda +54°C ga yetgani kuzatilgan"),
        ex("Xaritani o‘qing", "Xaritada tog‘lar qaysi tomonda to‘plangan?", ["Jigarrang joylar — tog‘lar.", "Ular sharqda va janubda: Tyanshan, Pomir, Hindukush, Kopetdog‘."], "Sharq va janubda", 4, "osmono‘par baland tog‘lar ko‘tarilib turganini", fig="m-orta-osiyo"),
    ],
    qs=[
        ch("O‘rta Osiyo qaysi materikda?", ["Yevrosiyo", "Afrika", "Avstraliya"], ["U materikning o‘rtasida.", "Yevrosiyo."], 4, "materigining deyarli qoq o‘rtasida joylashgan", fig="p005-yevrosiyo-olkalar"),
        ch("O‘lkaning g‘arbida nima bor?", ["Pasttekislik va cho‘llar", "Eng baland tog‘lar", "Okean"], ["Turon tekisligi — g‘arbda.", "U yer cho‘l."], 4, "O‘lkaning g‘arbiy qismi cho‘llar egallagan", fig="m-orta-osiyo"),
        ch("Baland tog‘lar qaysi tomonda?", ["Sharq va janubda", "G‘arbda", "Shimolda"], ["Xaritadagi jigarrang joylarga qarang.", "Sharq va janub."], 4, "osmono‘par baland tog‘lar ko‘tarilib turganini", fig="m-orta-osiyo"),
        ch("+54 °C issiq qayerda kuzatilgan?", ["Qoraqumda", "Pomirda", "Tyanshanda"], ["Tog‘lar salqin.", "Qoraqum — issiq cho‘l."], 6, "Qoraqumda +54°C ga yetgani kuzatilgan", fig="m-orta-osiyo"),
        num("Yevrosiyo nechta tabiiy geografik o‘lkaga bo‘lingan?", "14", ["Xaritadagi rim raqamlari I dan XIV gacha.", "14 ta."], 5, "XIV. Janubi-sharqiy Osiyo", fig="p005-yevrosiyo-olkalar"),
    ])

lesson("O‘rta Osiyoning o‘rni va chegaralari",
    figures=[osiyo],
    cards=[
        card("Kattaligi", "Shimoldan janubga 2 200 km, g‘arbdan sharqqa 2 750 km.", 7, "Shimoldan janubga 2200 km va g‘arbdan", fig="m-orta-osiyo", rule=True),
        card("Chekka nuqtalari", "Shimol — Ayirtov yaqini, 53,8° sh.k. Janub — 34° sh.k. G‘arb — Tubqarag‘ay burni. Sharq — Qora Irtish vodiysi.", 6, "eng shimoliy nuqtasi 53,8° shimoliy kenglikda"),
        card("Janub va sharq: tog‘lar", "Chegara Tyanshan, Hindukush va Kopetdog‘ tomondagi tog‘larning suvayirg‘ichidan o‘tadi. Tog‘ nam havo va daryolarni to‘sadi.", 7, "chegara tog‘larning suvayirg‘ichidan o‘tkaziladi", fig="m-orta-osiyo", rule=True),
        card("G‘arb: Kaspiy", "G‘arbda chegara — Kaspiy dengizi qirg‘og‘i.", 7, "G‘arb tomonda Kaspiy dengizi qirg‘oqlari", fig="m-orta-osiyo"),
        card("Berk o‘lka", "Daryolari okeanga yetmaydi. Suv ko‘llarga quyiladi yoki qumga singadi.", 8, "yaxlit berk o‘lka (shimoli-sharqiy kichik", fig="m-orta-osiyo", rule=True),
        card("Bitta o‘lka — katta farqlar", "Qoragiyo botig‘i dengizdan 132 m past. Tog‘lari 7 000 m dan baland. Cho‘lda yiliga 70–80 mm, tog‘da 1 000 mm yog‘in.", 8, "132 m past bo‘lgan Qoragiyo botig‘i"),
    ],
    examples=[
        ex("Kenglik farqini km ga aylantiring", "Shimoliy nuqta 53,8°, janubiy nuqta 34°. 1° ≈ 111 km. Oraliq necha km?", ["53,8 − 34 = 19,8°.", "19,8 × 111 ≈ 2 200 km."], "Taxminan 2 200 km", 7, "Shimoldan janubga 2200 km va g‘arbdan"),
        ex("Nega qurg‘oqchil?", "O‘rta Osiyo Janubiy Yevropa bilan bir kenglikda. Nega u yer nam, bu yer quruq?", ["Yevropa dengiz bo‘yida.", "O‘rta Osiyo okeandan 1 000 km dan ortiq uzoqda.", "Nam havo yetib kelguncha qurib qoladi."], "Okeandan uzoq bo‘lgani uchun", 7, "dengiz va okeanlardan uzoqda joylashganligi", fig="m-orta-osiyo"),
    ],
    qs=[
        ch("O‘rta Osiyoning g‘arbiy chegarasi nima?", ["Kaspiy dengizi", "Balxash ko‘li", "Pomir tog‘i"], ["Xaritaning chap chetiga qarang.", "Kaspiy."], 7, "G‘arb tomonda Kaspiy dengizi qirg‘oqlari", fig="m-orta-osiyo"),
        ch("Nega O‘rta Osiyo «berk o‘lka» deyiladi?", ["Daryolari okeanga chiqmaydi", "Yo‘llari yopiq", "Atrofi dengiz"], ["Suvi ichkarida qoladi.", "Daryolar okeanga yetmaydi."], 8, "yaxlit berk o‘lka (shimoli-sharqiy kichik"),
        num("Qoragiyo tubi −132 m. Balandligi 7 000 m bo‘lgan cho‘qqi undan necha metr baland?", "7132", ["7 000 + 132.", "7 132."], 8, "132 m past bo‘lgan Qoragiyo botig‘i", unit="m", variant=True),
        ch("Janubiy va sharqiy chegara nima bo‘ylab o‘tadi?", ["Tog‘lar suvayirg‘ichi", "Dengiz qirg‘og‘i", "Katta daryolar"], ["U tomonda baland tog‘lar.", "Suvayirg‘ich bo‘ylab."], 7, "chegara tog‘larning suvayirg‘ichidan o‘tkaziladi", fig="m-orta-osiyo"),
        ch("Eng yaqin okean qaysi?", ["Hind okeani", "Tinch okean", "Atlantika okeani"], ["U ham 1 000 km dan uzoq.", "Hind okeani."], 8, "Hind okeanigacha bo‘lgan masofa 1000 km"),
        ch("Sovuq quruq shamol qaysi tomondan bemalol kiradi?", ["Shimoldan", "Janubdan", "Sharqdan"], ["Janub va sharqni tog‘ to‘sgan.", "Shimol ochiq — tekislik."], 8, "shimoldan sovuq, quruq shamollar"),
    ])

lesson("O‘rta Osiyoni kimlar o‘rgangan?",
    figures=[osiyo],
    cards=[
        card("Buyuk Ipak yo‘li", "G‘arb va Sharqni bog‘lagan savdo yo‘li. Savdogar va olimlar shu yo‘ldan yurib, yerlarni tasvirlagan.", 9, "asosiy savdo yo‘li hisoblangan", rule=True),
        card("Xitoy sayyohlari", "Chjan-Syan 13 yil Issiqko‘l, Farg‘ona va Xorazmni o‘rgangan. Syuan-Szan VII asrda Samarqand va Pomirgacha borgan.", 9, "Chjan-Syan 13 yil davomida", fig="m-orta-osiyo"),
        card("Xorazmiy va Beruniy", "Xorazmiy O‘rta Osiyo geografiyasiga asos solgan. Beruniy yer tuzilishi va qazilmalarni yozgan.", 9, "O‘rta Osiyo geografiyasiga asos solgan"),
        card("Koshg‘ariy va Bobur", "Koshg‘ariy lug‘atida joy nomlarini to‘plagan. Bobur Farg‘ona vodiysini tasvirlagan.", 10, "ayniqsa, Farg‘ona vodiysidagi joylar"),
        card("XIX asr olimlari", "Semyonov-Tyanshanskiy, Seversov, Fedchenko, Mushketov tog‘ va cho‘llarni o‘rgangan.", 10, "Semyonov-Tyanshanskiy (1856—1897)"),
        card("Bugun", "Olimlar suvni asrash va tabiatni toza saqlashni o‘rganmoqda.", 10, "suv boyligimiz va uni muhofaza qilish"),
    ],
    examples=[
        ex("Necha yil?", "Syuan-Szan 629- yildan 645- yilgacha sayohat qilgan. Bu necha yil?", ["645 − 629 = 16."], "16 yil", 9, "Syuan-Szan 16 yil davomida"),
        ex("Asar va muallif", "«Devonu lug‘otit turk» lug‘at. Nega u geografiya uchun ham muhim?", ["Unda ko‘p joy nomi yozilgan.", "Geografik atamalar ham bor."], "Joy nomlari saqlangani uchun", 10, "ko‘p joy nomlari va geo- grafik atamalar"),
    ],
    qs=[
        ch("O‘rta Osiyo geografiyasiga kim asos solgan?", ["Xorazmiy", "Gerodot", "Fedchenko"], ["Asari — «Yer tasviri».", "Xorazmiy."], 9, "O‘rta Osiyo geografiyasiga asos solgan"),
        ch("Farg‘ona vodiysini «Boburnoma»da kim tasvirlagan?", ["Bobur", "Beruniy", "Istaxriy"], ["Kitob nomida javob bor.", "Bobur."], 10, "ayniqsa, Farg‘ona vodiysidagi joylar"),
        ch("Chjan-Syan qayerdan kelgan?", ["Xitoydan", "Arabistondan", "Rossiyadan"], ["U 13 yil sayohat qilgan.", "Xitoy sayyohi."], 9, "Xitoy sayyohi Chjan-Syan"),
        ch("«Devonu lug‘otit turk» muallifi kim?", ["Mahmud Koshg‘ariy", "Yoqut", "Mushketov"], ["XI asr olimi.", "Koshg‘ariy."], 10, "Mahmud Koshg‘ariy (XI asr) ham"),
        ch("Bugungi olimlar uchun eng muhim mavzu?", ["Suvni asrash", "Yangi qit’a topish", "Ipak sotish"], ["O‘lkada suv kam.", "Suvni muhofaza qilish."], 10, "suv boyligimiz va uni muhofaza qilish"),
    ])

lesson("Aholisi va siyosiy xaritasi",
    figures=[siyosiy],
    cards=[
        card("Siyosiy xarita", "Davlatlar va ularning chegarasi ko‘rsatilgan xarita. Tarix o‘zgarsa, u ham o‘zgaradi.", 11, "davlatlarning ma‘lum bir tarixiy davrdagi", fig="m-orta-osiyo-siyosiy", rule=True),
        card("Besh mustaqil davlat", "1991- yildan: O‘zbekiston, Qozog‘iston, Qirg‘iziston, Tojikiston, Turkmaniston.", 12, "Beshinchi bosqich 1991- yildan boshlanadi", fig="m-orta-osiyo-siyosiy", rule=True),
        card("Janubiy qismi", "O‘lkaning janubi Afg‘oniston va Eronga kiradi.", 12, "janubi Afg‘oniston va Eron davlatlari", fig="m-orta-osiyo-siyosiy"),
        card("Avval qanday edi?", "Rossiya bosib olguncha uch davlat bor edi: Qo‘qon xonligi, Xiva xonligi, Buxoro amirligi.", 12, "Qo‘qon xonligi, Xiva xonligi va Buxoro"),
        card("Odamlar qayerda yashaydi?", "Suv bor joyda: vodiy, daryo bo‘yi va vohalarda. Cho‘lda odam kam.", 11, "daryo bo‘yla rida, vohalarda", rule=True),
    ],
    examples=[
        ex("Poytaxtlarni toping", "Xaritadagi qizil nuqtalar — poytaxtlar. Qirg‘iziston poytaxti qaysi?", ["Qirg‘iziston — ko‘k rangda.", "Undagi nuqta — Bishkek."], "Bishkek", 12, "Turkmaniston va Qirg‘iziston tashkil topdi", fig="m-orta-osiyo-siyosiy"),
        ex("Qo‘shnilarni sanang", "O‘zbekiston bilan nechta davlat chegaradosh?", ["Shimolda Qozog‘iston, sharqda Qirg‘iziston, Tojikiston.", "Janubda Afg‘oniston, g‘arbda Turkmaniston."], "5 ta", 12, "janubi Afg‘oniston va Eron davlatlari", fig="m-orta-osiyo-siyosiy"),
    ],
    qs=[
        ch("Ashxobod qaysi davlat poytaxti?", ["Turkmaniston", "Tojikiston", "Qozog‘iston"], ["Xaritada g‘arbiy-janubda.", "Turkmaniston."], 12, "Tojikiston, Turkmaniston va Qirg‘iziston", fig="m-orta-osiyo-siyosiy"),
        ch("Maydoni eng katta davlat qaysi?", ["Qozog‘iston", "O‘zbekiston", "Qirg‘iziston", "Tojikiston"], ["Sariq rangli davlatga qarang.", "Qozog‘iston."], 12, "O‘zbekiston, Qozog‘iston, Tojikiston", fig="m-orta-osiyo-siyosiy"),
        ch("Besh davlat qachon mustaqil bo‘ldi?", ["1991- yilda", "1924- yilda", "1880- yilda"], ["Ittifoq parchalangan yil.", "1991."], 12, "Beshinchi bosqich 1991- yildan boshlanadi"),
        ch("Nega aholi vohalarda zich?", ["U yerda suv bor", "U yer baland", "U yer sovuq"], ["O‘lkaning ko‘p qismi cho‘l.", "Hayot suv bor joyda."], 11, "daryo bo‘yla rida, vohalarda"),
        ch("Qaysi davlat XIX asr boshida O‘rta Osiyoda bo‘lgan?", ["Buxoro amirligi", "Usmonlilar davlati", "Mo‘g‘uliston"], ["Uchta davlat: Qo‘qon, Xiva, Buxoro.", "Buxoro amirligi."], 12, "Qo‘qon xonligi, Xiva xonligi va Buxoro"),
        ch("O‘zbekiston qaysi davlat bilan chegaradosh emas?", ["Eron", "Afg‘oniston", "Turkmaniston", "Qirg‘iziston"], ["Oramizda Turkmaniston bor.", "Eron."], 12, "janubi Afg‘oniston va Eron davlatlari", fig="m-orta-osiyo-siyosiy"),
    ])

lesson("Nega xaritada xato bo‘ladi? Proyeksiyalar",
    figures=[P("globus-qirqim", 14, "r1"),
             table("jadval-proyeksiya", ["Turi", "Nima to‘g‘ri?", "Nima uchun?"], [["Teng burchakli", "Burchak, yo‘nalish", "Yo‘l topish"], ["Teng maydonli", "Maydon", "Davlatlarni solishtirish"], ["Ixtiyoriy", "Hammasida ozroq xato", "Umumiy xarita"]])],
    cards=[
        card("Globus va xarita", "Globus — dumaloq, shakllar to‘g‘ri. Xarita — tekis, shuning uchun cho‘ziladi va buziladi.", 13, "Yerning qavariq yuzasi tekis yuzada", fig="p014-globus-qirqim", rule=True),
        card("Apelsin po‘stlog‘i", "Apelsin po‘stini stolga yoysangiz, yirtiladi. Yer yuzasi ham shunday — uzilgan joyni cho‘zib to‘ldiradilar.", 13, "tasvirda uzilishlar ro‘y beradi", fig="p014-globus-qirqim"),
        card("Proyeksiya (andaza)", "Dumaloq Yerni tekis qog‘ozga tushirishning matematik usuli.", 13, "tekis yuzada tasvirlashning matematik usul- laridir", rule=True),
        card("Uch xil proyeksiya", "Biri burchakni, biri maydonni to‘g‘ri ko‘rsatadi. Ikkalasi birdan bo‘lmaydi.", 13, "Xarita andazalari, asosan, uch xil", fig="jadval-proyeksiya", rule=True),
        card("Silindr va konus", "Dunyo xaritasi ko‘pincha silindrsimon. O‘zbekiston xaritasi — konussimon.", 14, "xaritalari konussimon andazadan foydalanib"),
    ],
    examples=[
        ex("Qaysi xarita kerak?", "Ikki davlat maydonini solishtirmoqchisiz. Qaysi proyeksiya kerak?", ["Maydon xatosiz bo‘lishi kerak.", "Bu — teng maydonli."], "Teng maydonli", 13, "Teng may- donli xaritalardan geografik obyektlar", fig="jadval-proyeksiya"),
        ex("Kapitan xaritasi", "Kema kapitani yo‘nalishni aniqlaydi. Unga qaysi xarita qulay?", ["Yo‘nalish — burchak.", "Burchak to‘g‘ri bo‘lishi kerak."], "Teng burchakli", 13, "xaritalarda yo‘nalishlarni aniqlash qulay", fig="jadval-proyeksiya"),
    ],
    qs=[
        ch("Nega xaritada xato bo‘ladi?", ["Yer dumaloq, qog‘oz tekis", "Bo‘yoq yetmaydi", "Yer juda kichik"], ["Dumaloq yuza yoyilganda uziladi.", "Shuning uchun cho‘ziladi."], 13, "Yerning qavariq yuzasi tekis yuzada", fig="p014-globus-qirqim"),
        ch("Yerning eng to‘g‘ri modeli qaysi?", ["Globus", "Dunyo xaritasi", "Joy plani"], ["U ham dumaloq.", "Globus."], 12, "Globus Yerning modeli ekanini bilasiz"),
        ch("Teng burchakli xaritada nima xato bo‘ladi?", ["Maydon", "Burchak", "Yo‘nalish"], ["Burchak to‘g‘ri, demak yo‘nalish ham.", "Maydon buziladi."], 13, "maydonlar va masofalarni tasvirlashda xatolarga", fig="jadval-proyeksiya"),
        ch("O‘zbekiston xaritasi qaysi andazada?", ["Konussimon", "Silindrsimon", "Azimutli"], ["Silindrsimon — dunyo xaritasi uchun.", "Konussimon."], 14, "xaritalari konussimon andazadan foydalanib"),
        num("Silindrsimon xaritada meridian va parallel necha gradusda kesishadi?", "90", ["To‘g‘ri burchak ostida.", "90°."], 14, "bir-biri bilan 90° li burchak os- tida", unit="°"),
    ])

lesson("Plan, xarita va shartli belgilar",
    figures=[P("joy-plani", 16, "r1"), P("toshkent-xarita", 16, "180,345,450,628"), P("kosmosurat", 17, "r1"), P("shartli-belgilar", 22, "64,48,452,605"),
             table("jadval-belgilar", ["Belgi turi", "Misol"], [["Masshtabli", "Qum cho‘li, muz maydoni"], ["Masshtabsiz", "Kon, GES, shahar nuqtasi"], ["Chiziqli", "Daryo, yo‘l, chegara"], ["Tushuntirish", "Oqim yo‘nalishi, daraxt turi"]])],
    cards=[
        card("Joy plani", "Kichik joyning juda yirik chizmasi: 1:5 000 va undan yirik. Har uy ko‘rinadi.", 15, "tuzilgan chizmasidir. Planda maydoni", fig="p016-joy-plani", rule=True),
        card("Xarita", "Katta joyning kichraytirilgan va soddalashtirilgan tasviri. Belgilar bilan chiziladi.", 15, "shartli belgilar bilan tekis yuzaga tu- shirilgan", fig="p016-toshkent-xarita", rule=True),
        card("Aerosurat va kosmosurat", "Aerosurat samolyotdan, kosmosurat kosmosdan olinadi. Bu — haqiqiy surat.", 15, "kosmik ke- malar yordamida olingan tasviri", fig="p017-kosmosurat", rule=True),
        card("Shartli belgi", "Xaritadagi «alifbo». Belgini bilsangiz, xaritani o‘qiysiz.", 15, "joylanishini, miq- dorini, sifatini", fig="p022-shartli-belgilar"),
        card("Belgi turlari", "Maydon — masshtabli. Nuqta — masshtabsiz. Daryo va yo‘l — chiziqli.", 17, "Chiziqli shartli belgilar bilan daryolar", fig="jadval-belgilar", rule=True),
    ],
    examples=[
        ex("Surat yoki xarita?", "Bir joyning kosmosurati va xaritasi bor. Qaysi birida shahar nomi yozilgan?", ["Kosmosurat — oddiy surat, yozuvsiz.", "Xaritada nom va belgilar bor."], "Xaritada", 15, "Shartli belgilar xaritalarni boshqa", fig="p016-toshkent-xarita"),
        ex("Belgi turini toping", "Temiryo‘l xaritada qora chiziq bilan chizilgan. Bu qaysi belgi?", ["Yo‘l uzun va ingichka.", "U chiziq bilan ko‘rsatiladi."], "Chiziqli belgi", 17, "Chiziqli shartli belgilar bilan daryolar", fig="jadval-belgilar"),
    ],
    qs=[
        ch("Maktab hovlisini nimada chizish qulay?", ["Joy planida", "Dunyo xaritasida", "Globusda"], ["Joy kichik.", "Plan yirik masshtabli."], 15, "tuzilgan chizmasidir. Planda maydoni", fig="p016-joy-plani"),
        ch("Daryo qanday belgi bilan ko‘rsatiladi?", ["Chiziqli", "Masshtabsiz nuqta", "Harfli"], ["Daryo uzun.", "Chiziqli."], 17, "Chiziqli shartli belgilar bilan daryolar", fig="jadval-belgilar"),
        ch("Rasmdagi tasvir qayerdan olingan?", ["Kosmosdan", "Tog‘ tepasidan", "Qo‘lda chizilgan"], ["Butun voha bir suratda ko‘rinadi.", "Bu — kosmosurat."], 17, "Mirzacho‘l va Toshkent vohalarining kosmosurati", fig="p017-kosmosurat"),
        ch("Oltin koni xaritada qanday belgi bilan beriladi?", ["Masshtabsiz", "Masshtabli", "Chiziqli"], ["Kon xaritada juda kichik.", "Shuning uchun nuqta yoki shakl qo‘yiladi."], 15, "ko‘rsatib bo‘lmaydigan voqea va hodisalar", fig="jadval-belgilar"),
        ch("Muzlik maydonini qaysi belgi haqiqiy o‘lchamda ko‘rsatadi?", ["Masshtabli", "Masshtabsiz", "Harfli"], ["Maydonni o‘lchash mumkin.", "Masshtabli."], 15, "muz qoplagan yerlar maydonini", fig="jadval-belgilar"),
    ])

lesson("Xarita turlari va masshtab",
    figures=[P("toshkent-xarita", 16, "180,345,450,628"), siyosiy,
             table("jadval-masshtab", ["Masshtab", "Qancha?"], [["Yirik", "1:10 000 dan 1:200 000 gacha"], ["O‘rta", "1:200 000 dan 1:1 000 000 gacha"], ["Mayda", "1:1 000 000 dan kichik"]])],
    cards=[
        card("Masshtabiga ko‘ra", "Maxraj qancha kichik bo‘lsa, xarita shuncha yirik va aniq.", 18, "yirik masshtabli — 1:10000 dan 1:200000", fig="jadval-masshtab", rule=True),
        card("Umumiy va mavzuli", "Umumiy xaritada hammasi bor: relyef, daryo, shahar. Mavzuli xaritada bitta mavzu.", 18, "umumiy geografik xaritalar va mavzuli", fig="p016-toshkent-xarita", rule=True),
        card("Mavzuli xarita ikki xil", "Tabiiy: iqlim, tuproq, relyef. Ijtimoiy-iqtisodiy: aholi, siyosiy, sanoat.", 18, "ta- biiy va iqtisodiy xaritalarga bo‘linadi", fig="m-orta-osiyo-siyosiy", rule=True),
        card("Atlas", "Bir tartibda tuzilgan xaritalar to‘plami. Bu nomni Merkator 1595- yilda bergan.", 19, "Livanning afsonaviy qiroli At- las nomi"),
        card("Masofani topish", "Xaritadagi sm ni 1 sm ga to‘g‘ri keladigan km ga ko‘paytiring.", 19, "Bu ikki son (km va sm) ko‘paytirilsa", rule=True),
    ],
    examples=[
        ex("Haqiqiy masofa", "Masshtab 1:1 000 000. Ikki nuqta orasi 4,5 sm. Necha km?", ["1 sm = 1 000 000 sm = 10 km.", "4,5 × 10 = 45."], "45 km", 19, "Binobarin, 4,5 × 10 = 45 km"),
        ex("Toshkent — Dushanbe", "Atlasda oraliq 4,5 sm, 1 sm = 77 km. Masofa qancha?", ["4,5 × 77 = 346,5."], "346,5 km", 30, "Dushanbe shahri oralig‘i 4,5 sm", fig="m-orta-osiyo-siyosiy"),
        ex("Qaysi biri yirik?", "1:50 000 va 1:5 000 000. Qaysi xaritada qishloq ko‘chasi ko‘rinadi?", ["Maxraj kichik — xarita yirik.", "50 000 kichikroq."], "1:50 000", 18, "yirik masshtabli — 1:10000 dan 1:200000", fig="jadval-masshtab"),
    ],
    qs=[
        num("Masshtab 1:1 000 000. Xaritada 7 sm. Haqiqatda necha km?", "70", ["1 sm = 10 km.", "7 × 10 = 70."], 19, "Binobarin, 4,5 × 10 = 45 km", unit="km", variant=True),
        num("1 sm = 77 km. Xaritada 3 sm. Necha km?", "231", ["3 × 77.", "231."], 30, "Unda 1 sm da 77 km deb", unit="km", variant=True),
        ch("Qaysi masshtab eng yirik?", ["1:25 000", "1:500 000", "1:2 000 000"], ["Eng kichik maxrajni toping.", "25 000."], 18, "yirik masshtabli — 1:10000 dan 1:200000", fig="jadval-masshtab"),
        ch("Iqlim xaritasi qaysi turga kiradi?", ["Mavzuli, tabiiy", "Umumiy geografik", "Ijtimoiy-iqtisodiy"], ["Bitta mavzu — iqlim.", "Iqlim — tabiat."], 18, "okean tagi relyefi, iqlim, tuproq"),
        ch("Bu xarita qaysi turga kiradi?", ["Siyosiy", "Iqlim", "Tuproq"], ["Unda davlatlar va poytaxtlar bor.", "Siyosiy xarita."], 18, "madaniy-siyosiy, siyosiy-ma‘muriy", fig="m-orta-osiyo-siyosiy"),
        ch("«Atlas» so‘zini kim kiritgan?", ["Merkator", "Ptolemey", "Beruniy"], ["XVI asr xaritachisi.", "Merkator."], 18, "xaritashunosi Merkator tomonidan"),
    ])

lesson("Topografik xarita",
    figures=[topo, P("shartli-belgilar", 22, "64,48,452,605"), P("yonbagir", 24, "r1"),
             table("jadval-katak", ["Masshtab", "1 km xaritada"], [["1:100 000", "1 sm"], ["1:50 000", "2 sm"], ["1:25 000", "4 sm"], ["1:10 000", "10 sm"]])],
    cards=[
        card("Topografik xarita", "Yirik masshtabli xarita: 1:200 000 va undan yirik. Kichik joyni juda aniq ko‘rsatadi.", 20, "xaritalar topografik xaritalar deb ataladi", fig="p021-topografik", rule=True),
        card("Nega xatosi kam?", "Kichik joy deyarli tekis. Shuning uchun uni cho‘zish kerak emas.", 20, "chunki kichik maydon yuzasi tekis- likka yaqin", fig="p021-topografik"),
        card("Kilometrli katak", "Har katakning tomoni haqiqatda 1 km.", 23, "Har bir katakning tomonlari 1000 m", fig="jadval-katak", rule=True),
        card("Ranglar tili", "Suv — ko‘k, o‘simlik — yashil, relyef — gorizontal chiziqlar.", 24, "Relyef topografik xaritalarda go rizontallar", fig="p022-shartli-belgilar"),
        card("Gorizontallar", "Chiziqlar zich bo‘lsa — yonbag‘ir tik. Siyrak bo‘lsa — yotiq.", 24, "Gorizo ntallar bir-biriga qancha yaqin", fig="p024-yonbagir", rule=True),
    ],
    examples=[
        ex("Tepalik balandligi", "Gorizontallar har 5 m dan. Etakdan tepagacha 6 oraliq bor. Tepalik qancha baland?", ["6 × 5 = 30."], "30 m", 21, "Uzluksiz gorizontallar har 5 metrdan", fig="p021-topografik"),
        ex("Kataklar bilan masofa", "Ikki qishloq orasida 3 ta katak bor. Masofa necha km?", ["Bitta katak — 1 km.", "3 × 1 = 3."], "3 km", 23, "Har bir katakning tomonlari 1000 m", fig="p021-topografik"),
    ],
    qs=[
        ch("Gorizontallar juda yaqin chizilgan. Yonbag‘ir qanday?", ["Tik", "Yotiq", "Tekis"], ["Zich chiziq — balandlik tez o‘zgaradi.", "Tik."], 24, "Gorizo ntallar bir-biriga qancha yaqin", fig="p024-yonbagir"),
        num("Masshtab 1:25 000: 1 sm = 250 m. Xaritada 6 sm. Necha metr?", "1500", ["6 × 250.", "1 500."], 21, "1 santimetr 250 metr", unit="m", variant=True, fig="p021-topografik"),
        num("Gorizontallar har 5 m dan. 9 oraliq necha metr balandlik?", "45", ["9 × 5.", "45."], 21, "Uzluksiz gorizontallar har 5 metrdan", unit="m", variant=True),
        ch("Topografik xaritada daryo qaysi rangda?", ["Ko‘k", "Yashil", "Jigarrang"], ["Suv — ko‘k.", "O‘simlik — yashil."], 23, "Daryolar, soylar hamda ularning irmoqlari ko‘k", fig="p022-shartli-belgilar"),
        ch("1:50 000 xaritada 1 km necha sm?", ["2 sm", "1 sm", "4 sm", "10 sm"], ["1 sm = 500 m.", "1 km = 2 sm."], 23, "1:50 000 bo‘lsa, 2 sm", fig="jadval-katak"),
        ch("Nega topografik xaritada xato kam?", ["Joy kichik, deyarli tekis", "Rangi ko‘p", "Qog‘ozi katta"], ["Yer qavariqligi sezilmaydi.", "Shuning uchun xato kam."], 20, "chunki kichik maydon yuzasi tekis- likka yaqin"),
    ])

lesson("Koordinata va azimut",
    figures=[topo, P("magnit-ogish", 21, "r1")],
    cards=[
        card("Nuqta manzili", "Topografik xaritada nuqta ikki son bilan beriladi: x — pastdan yuqoriga, y — chapdan o‘ngga.", 23, "yuqori tomonga yo‘nalish x bilan", fig="p021-topografik", rule=True),
        card("Avval katak, keyin metr", "Katak raqamini oling. Unga katak ichidagi masofani metrda qo‘shing.", 25, "ramka chekkasida ko‘rsatilgan raqamlarga", fig="p021-topografik", rule=True),
        card("Azimut", "Shimol yo‘nalishi bilan narsaga yo‘nalish orasidagi burchak. Soat mili bo‘yicha o‘lchanadi.", 25, "Azimut shimolga yo‘nalish chizig‘i bilan", rule=True),
        card("Kompas biroz adashadi", "Kompas magnit qutbni ko‘rsatadi, haqiqiy shimolni emas. Oradagi burchak — magnit og‘ish.", 25, "magnit og‘ish burchagini aniq bilish kerak", fig="p021-magnit-ogish", rule=True),
        card("Tuzatish", "Sharqiy og‘ish qo‘shiladi, g‘arbiy og‘ish ayiriladi. Shunda haqiqiy azimut chiqadi.", 26, "og‘ish burchagi bo‘lsa, uning qiymati magnit", rule=True),
    ],
    examples=[
        ex("Koordinatani yozing", "Nuqta 65 — 13- katakda. Pastki chiziqdan 750 m, chap chiziqdan 500 m. x va y?", ["x = 65 km + 750 m = 65 750.", "y = 13 km + 500 m = 13 500."], "x = 65 750, y = 13 500", 25, "koordinatalari x = 65750, y = 13500", fig="p021-topografik"),
        ex("Haqiqiy azimut", "Kompasda 40°. Magnit og‘ish sharqqa 6°. Haqiqiy azimut?", ["Sharqiy og‘ish qo‘shiladi.", "40 + 6 = 46."], "46°", 26, "og‘ish burchagi bo‘lsa, uning qiymati magnit"),
    ],
    qs=[
        num("Kompasda 85°, magnit og‘ish sharqqa 5°. Haqiqiy azimut?", "90", ["85 + 5.", "90°."], 26, "og‘ish burchagi bo‘lsa, uning qiymati magnit", unit="°", variant=True),
        num("Azimut aniq sharqqa necha gradus?", "90", ["Shimol — 0°, sharq — chorak aylana.", "360 : 4 = 90."], 25, "Azimut shimolga yo‘nalish chizig‘i bilan", unit="°"),
        ch("x = 66 200. Bu nuqta 66- chiziqdan qancha yuqorida?", ["200 m", "66 m", "2 km"], ["66 — katak raqami, km.", "Qolgani — 200 m."], 25, "ramka chekkasida ko‘rsatilgan raqamlarga", fig="p021-topografik"),
        ch("Kompas strelkasi nimani ko‘rsatadi?", ["Magnit meridianni", "Haqiqiy meridianni", "Ekvatorni"], ["U magnit qutbga buriladi.", "Shuning uchun og‘ish bor."], 25, "Kompas strelkasi magnit meridiani holatini", fig="p021-magnit-ogish"),
        ch("Azimut qaysi yo‘nalishdan boshlab o‘lchanadi?", ["Shimoldan", "Janubdan", "G‘arbdan"], ["Shimol — 0°.", "Soat mili bo‘yicha aylanamiz."], 25, "Azimut shimolga yo‘nalish chizig‘i bilan"),
    ])

lesson("Vaqt va soat mintaqalari",
    figures=[P("soat-mintaqalari", 28, "66,70,411,612", 90)],
    cards=[
        card("Nega vaqt har joyda boshqa?", "Yer g‘arbdan sharqqa aylanadi. Sharqda Quyosh oldin chiqadi.", 27, "Yer o‘z o‘qi atrofida g‘arbdan sharqqa", fig="p028-soat-mintaqalari", rule=True),
        card("15 gradus — 1 soat", "Yer 24 soatda 360° aylanadi. 360 : 24 = 15° — bir soat.", 27, "24 soat mintaqasiga bo‘lingan (360°", rule=True),
        card("Mahalliy va mintaqa vaqti", "Mahalliy vaqt har meridianda o‘zi. Mintaqa vaqti butun mintaqada bir xil — shunisi qulay.", 27, "Bir soat mintaqasidagi vaqt mintaqa vaqti", fig="p028-soat-mintaqalari", rule=True),
        card("Sharqqa qo‘sh, g‘arbga ayir", "Joy sizdan sharqda bo‘lsa, soatni qo‘shing. G‘arbda bo‘lsa, ayiring.", 30, "bizdan sharqda bo‘lganda mintaqa vaqtiga qo‘shiladi", rule=True),
        card("Sana chizig‘i", "180° meridian yaqinida yangi kun boshlanadi. G‘arb tomonida — bugun, sharq tomonida — hali kecha.", 27, "Bu chegara sana o‘zgarishi chizig‘i", rule=True),
        card("Taqvim", "Quyosh taqvimi Yerning Quyosh atrofida aylanishiga, qamariy taqvim Oyga bog‘liq. Qamariy yil — 354 kun.", 29, "bo‘lib, bir yil 354 kunga teng", rule=True),
    ],
    examples=[
        ex("Uzunlikdan vaqt farqi", "Bosh meridianda (0°) soat 12:00. 60° sharqiy uzunlikda mahalliy vaqt nechada?", ["60 : 15 = 4 soat.", "Sharqda — qo‘shamiz: 12 + 4."], "16:00", 27, "har bir meridian qo‘shni meridiandan bir soat"),
        ex("Ikki mintaqa", "2- mintaqada soat 10:00. 7- mintaqada soat necha?", ["7 − 2 = 5 soat.", "7- mintaqa sharqroqda: 10 + 5."], "15:00", 30, "bizdan sharqda bo‘lganda mintaqa vaqtiga qo‘shiladi"),
        ex("Qamariy yil", "Quyosh yili 365 kun, qamariy yil 354 kun. Ramazon har yili necha kun oldin keladi?", ["365 − 354 = 11."], "11 kun oldin", 29, "bo‘lib, bir yil 354 kunga teng"),
    ],
    qs=[
        num("Ikki joy orasida 45° uzunlik bor. Mahalliy vaqt farqi necha soat?", "3", ["45 : 15.", "3 soat."], 27, "24 soat mintaqasiga bo‘lingan (360°", unit="soat", variant=True),
        num("5- mintaqada soat 18:00. 1- mintaqada soat necha? (faqat soatni yozing)", "14", ["5 − 1 = 4 soat.", "G‘arbda — ayiramiz: 18 − 4 = 14."], 30, "g‘arb tomonda bo‘lsa, bizdagi mintaqa vaqtidan", variant=True),
        ch("Quyosh qayerda oldin chiqadi?", ["Tokioda", "Toshkentda", "Parijda"], ["Eng sharqdagi shaharni toping.", "Tokio."], 27, "Yer o‘z o‘qi atrofida g‘arbdan sharqqa", fig="p028-soat-mintaqalari"),
        num("Yer yuzasi nechta soat mintaqasiga bo‘lingan?", "24", ["Sutkada 24 soat.", "24 mintaqa."], 27, "24 soat mintaqasiga bo‘lingan (360°"),
        ch("Bitta meridiandagi ikki shaharda mahalliy vaqt qanday?", ["Bir xil", "1 soat farq", "12 soat farq"], ["Farq faqat uzunlikdan chiqadi.", "Bir xil."], 27, "bitta meri- dianning hamma joyida vaqt bir"),
        ch("Yangi sana qayerdan boshlanadi?", ["180° meridian yaqinidan", "0° meridiandan", "Ekvatordan"], ["U sana o‘zgarishi chizig‘i deyiladi.", "180°."], 27, "Bu chegara sana o‘zgarishi chizig‘i"),
    ])
sys.exit(finish())
