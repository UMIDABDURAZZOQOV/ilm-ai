import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-10/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
C = lambda n: ours(B + f"c-{n}.webp")
M = lambda n: ours(B + f"m-{n}.webp")
E8 = lambda n: ours(f"geografiya-8b/{n}.webp")
start("geo-uz-g10-p1", 5, "Yevropa davlatlari", "grade10/g10p1-ch05-yevropa.json", first=26)
aho, tok = C("yevropa-aholi"), C("rossiya-tok")
sia, sub = P("yevropa-siyosiy", 71, "41,82,539,577"), P("yevropa-mintaqalari", 72, "130,418,478,735")
gre, gzi, fra = P("germaniya-relyef", 76, "327,477,551,776"), P("germaniya-zichlik", 77, "355,80,565,349"), P("frankfurt", 77, "214,429,557,775")
bol, bre, ben, bzi = P("britaniya-qismlari", 79, "442,531,555,752"), P("britaniya-relyef", 80, "35,87,199,346"), P("ben-nevis", 80, "72,497,285,773"), P("britaniya-zichlik", 80, "311,474,553,757")
mas, lua, uzu, luv, eif = P("markaziy-massiv", 82, "59,570,302,716"), P("luara", 82, "307,570,550,716"), P("uzumzor", 83, "43,454,280,593"), P("luvr", 83, "285,454,526,593"), P("eyfel", 84, "130,330,555,845")
ire, str_, izi, zay, nea, ven = P("italiya-relyef", 85, "363,538,558,778"), P("stromboli", 86, "37,87,282,239"), P("italiya-zichlik", 86, "36,277,283,566"), P("zaytunzor", 86, "78,635,321,772"), P("neapol", 86, "325,635,551,772"), P("venetsiya", 87, "10,335,545,845")
zon, din, kop, bas, nor, don = P("rossiya-zonalari", 88, "57,568,552,699"), P("rossiya-dinlari", 89, "43,236,538,392"), P("peterburg", 89, "5,600,545,846"), P("moskva", 90, "160,470,585,846"), P("norilsk-avtovaz", 91, "43,605,537,746"), P("don-eksporti", 92, "29,250,312,419")

lesson("Yevropa: chegara va davlatlar",
    figures=[sia, sub],
    cards=[
        card("Qayerda?", "Yevrosiyoning g‘arbida. Maydoni — 10 mln kv. km.", 70, "Qit‘a maydoni 10 mln", fig="p071-yevropa-siyosiy", rule=True),
        card("Osiyo bilan chegara", "Ural tog‘i, Emba daryosi, Kaspiy, Kuma-Manich, Azov, Qora dengiz, Bosfor, Dardanell.", 70, "Ural tog‘lari, Emba daryosi", rule=True),
        card("44 ta davlat", "Ko‘pi kichik. Eng kattasi — Rossiya. Mittilari: Vatikan, Monako, San Marino, Malta.", 70, "44 ta mustaqil davlat mavjud", rule=True),
        card("Dengizga ko‘ra", "Orol davlat — 4 ta, yarimorol — 7 ta, ichki — 14 ta.", 72, "Orol davlatlar (4 ta): Buyuk Britaniya, Irlandiya", rule=True),
        card("Boshqaruv", "32 ta respublika, 12 ta monarxiya. Ko‘p respublika — parlamentar.", 72, "32 tasi respublika, 12 tasi monarxiya", rule=True),
        card("To‘rt mintaqa", "Shimoliy, G‘arbiy, Janubiy va Sharqiy Yevropa.", 72, "Yevropa qit‘asi 4 ta subregionga bo‘linadi", fig="p072-yevropa-mintaqalari", rule=True),
    ],
    examples=[
        ex("Rossiya qaysi qit‘ada?", "Yeri 17,1 mln kv. km. Yevropada 24 foizi. Qancha?", ["17,1 · 0,24 ≈ 4,1."], "≈ 4,1 mln kv. km", 71, "Rossiya hududining 4,1 mln"),
        ex("Yarimorol davlat", "Ispaniya, Italiya, Gretsiya — nega yarimorol davlat?", ["Uch tomoni dengiz.", "Bir tomoni quruqlikka ulangan."], "Uch tomoni dengiz bo‘lgani uchun", 72, "Yarimorol davlatlar (7 ta): Gretsiya"),
    ],
    qs=[
        ch("Yevropa va Osiyoni qaysi tog‘ ajratadi?", ["Ural", "Alp", "Karpat"], ["Undan janubda — Emba daryosi."], 70, "Ural tog‘lari, Emba daryosi"),
        ch("Shvetsiya qaysi mintaqada?", ["Shimoliy Yevropa", "Janubiy Yevropa", "Sharqiy Yevropa"], ["Xaritada ko‘k rang."], 72, "Shimoliy Yevropa, G‘arbiy Yevropa", fig="p072-yevropa-mintaqalari"),
        ch("Qaysi biri orol davlat?", ["Islandiya", "Daniya", "Chexiya"], ["Daniya — yarimorol, Chexiya — ichki."], 72, "Orol davlatlar (4 ta): Buyuk Britaniya, Irlandiya"),
        num("Yevropada 44 davlat. 12 tasi monarxiya. Respublika nechta?", "32", ["44 − 12 = 32."], 72, "32 tasi respublika, 12 tasi monarxiya", unit="ta"),
        ch("Qaysi davlat federativ?", ["Belgiya", "Italiya", "Fransiya"], ["Yana Avstriya, Germaniya, Shveysariya, Rossiya, Bosniya."], 72, "Avstriya, Belgiya, Bosniya va Gersegovina"),
        ch("Yevropani Afrikadan nima ajratadi?", ["Gibraltar bo‘g‘izi", "Bosfor bo‘g‘izi", "La Mansh"], ["Ispaniya va Marokash orasida."], 70, "Gibraltar bo‘g‘izi uni Afrikadan ajratib"),
    ])

lesson("Germaniya",
    figures=[gre, gzi, fra, aho],
    cards=[
        card("Pasport", "Poytaxti — Berlin. Maydoni 357,4 ming kv. km. Aholisi 83,3 mln.", 77, "Myunxen, Kyoln, Frankfurt Mayn", fig="c-yevropa-aholi"),
        card("Kim boshqaradi?", "Parlamentar respublika. Asosiy rahbar — federal kansler. 16 ta federal yer bor.", 76, "ya‘ni federal kansler hisoblanadi", rule=True),
        card("Yer yuzasi", "Shimoli past tekislik, o‘rtasi past tog‘, janubi — Alp.", 76, "relyefi shimoldan janubga tomon", fig="p076-germaniya-relyef", rule=True),
        card("Aholi", "Tug‘ilish kam. Aholi chet eldan kelganlar hisobiga ko‘payadi. 13 mln kishi ko‘chib kelgan.", 77, "ko‘payishining manbai faol tashqi migratsiya", rule=True),
        card("Eng zich joy", "Reyn vodiysidagi Rur sanoat rayoni.", 77, "Rur sanoat rayoni aynan shu daryo havzasida", fig="p077-germaniya-zichlik", rule=True),
        card("Xo‘jaligi", "Yevropada birinchi. Mashina, dastgoh, dori chiqaradi. Bank markazi — Frankfurt.", 77, "hajmi bo‘yicha 1-o‘rinda turadi", fig="p077-frankfurt", rule=True),
    ],
    examples=[
        ex("Zichlik", "Aholi 83,3 mln, maydon 357,4 ming kv. km.", ["83 300 : 357,4 ≈ 233."], "≈ 233 kishi", 76, "kishiga teng bo‘lgan aholisi"),
        ex("Kema yo‘li", "Shimoliy dengizdan Qora dengizga kema quruqlik orqali o‘tadimi?", ["Reyn va Dunay kanal bilan ulangan.", "Kema daryodan daryoga o‘tadi."], "Ha: Reyn — kanal — Dunay", 76, "Dunay orqali Shimoliy va Boltiq dengizlari"),
    ],
    qs=[
        ch("Germaniyada asosiy hokimiyat kimda?", ["Kanslerda", "Prezidentda", "Qirolda"], ["Prezident bor, lekin vakolati kam."], 76, "ya‘ni federal kansler hisoblanadi"),
        ch("Eng baland joyi qayerda?", ["Janubda", "Shimolda", "Markazda"], ["U yerda Alp tog‘lari."], 76, "relyefi shimoldan janubga tomon", fig="p076-germaniya-relyef"),
        ch("Aholi nega ko‘paymoqda?", ["Chet eldan ko‘chib kelishyapti", "Bola ko‘p tug‘ilyapti", "O‘lim yo‘q"], ["Tabiiy ko‘payish manfiy."], 77, "ko‘payishining manbai faol tashqi migratsiya"),
        ch("Rur nima?", ["Zich sanoat rayoni", "Tog‘", "Port"], ["Ko‘mir va metallurgiyadan boshlangan."], 77, "Rur sanoat rayoni aynan shu daryo havzasida"),
        num("Germaniya 83,3, Italiya 60,3 mln kishi. Farqi?", "23", ["83,3 − 60,3 = 23."], 76, "kishiga teng bo‘lgan aholisi", unit="mln", fig="c-yevropa-aholi"),
        ch("Germaniyaning mashhur mahsuloti?", ["Avtomobil", "Qahva", "Neft"], ["Mercedes, BMW, Volkswagen."], 77, "stanoksozlik, avtomobilsozlik, elektrotexnika"),
    ])

lesson("Buyuk Britaniya",
    figures=[bol, bre, ben, bzi],
    cards=[
        card("To‘rt o‘lka", "Angliya, Shotlandiya, Uels, Shimoliy Irlandiya. Poytaxti — London.", 79, "Angliya, Shotlandiya, Uels va Shimoliy Irlandiyadan", fig="p079-britaniya-qismlari", rule=True),
        card("Orol davlat", "Fransiyadan La Mansh ajratadi. Quruqlikda faqat Irlandiya bilan chegaradosh.", 79, "Quruqlikda faqat Irlandiya bilan chegaradosh", rule=True),
        card("Monarxiya", "Konstitutsion. Qiroli yana 14 davlat rahbari: Kanada, Avstraliya va boshqalar.", 79, "Boshqaruv shakli — konstitutsion monarxiya", rule=True),
        card("Yumshoq iqlim", "Golfstrim issiq suv olib keladi. Qish yumshoq, yomg‘ir ko‘p.", 79, "Golfstrim oqimi ta‘sirida mo‘tadil dengiz iqlimi", rule=True),
        card("Tog‘ va tekislik", "Shimoli-g‘arbi tog‘li, janubi-sharqi tekis. Eng baland tog‘ — Ben Nevis.", 79, "eng baland tog‘i — Ben Nevis", figs=["p080-britaniya-relyef", "p080-ben-nevis"]),
        card("Xo‘jaligi", "Sanoat inqilobi shu yerda boshlangan. London — dunyoning eng yirik moliya markazlaridan.", 80, "Buyuk Britaniya sanoat inqilobining vatani", rule=True),
    ],
    examples=[
        ex("London va Orenburg", "Ikkisi deyarli bir kenglikda. London qishi nega iliq?", ["London yonida okean bor.", "Golfstrim suvi issiq.", "Orenburg dengizdan uzoq."], "Okean va Golfstrim isitadi", 79, "Golfstrim oqimi ta‘sirida mo‘tadil dengiz iqlimi"),
        ex("Angliyada nechta odam?", "Aholi 67,2 mln. 85 foizi Angliyada.", ["67,2 · 0,85 ≈ 57."], "≈ 57 mln", 80, "85% qismi Angliyada yashaydi"),
    ],
    qs=[
        ch("Aholining ko‘pi qayerda?", ["Angliyada", "Shotlandiyada", "Uelsda"], ["85 foizi."], 80, "85% qismi Angliyada yashaydi"),
        ch("Shotlandiya shimoli nega siyrak?", ["Tog‘li", "Cho‘l", "O‘rmon"], ["Xaritada yashil — kam aholi."], 80, "shimoli-g‘arbiy tog‘li hududlarida", fig="p080-britaniya-zichlik"),
        ch("Buyuk Britaniyani Fransiyadan nima ajratadi?", ["La Mansh", "Gibraltar", "Bosfor"], ["Uning tagidan tunnel ham o‘tgan."], 79, "La Mansh bo‘g‘izi Buyuk Britaniyani Fransiyaning"),
        ch("Neft qayerdan olinadi?", ["Shimoliy dengiz tubidan", "Shotlandiya tog‘idan", "Temzadan"], ["Endi yetmaydi — chetdan ham oladi."], 79, "Neft va gaz konlari Shimoliy dengizning tubida"),
        ch("Sanoat inqilobi qaysi davlatda boshlangan?", ["Buyuk Britaniya", "Germaniya", "Italiya"], ["Bug‘ mashinasi shu yerda yaratilgan."], 80, "Buyuk Britaniya sanoat inqilobining vatani"),
        ch("Gibraltar kimga tegishli?", ["Buyuk Britaniyaga", "Ispaniyaga", "Marokashga"], ["Yevropadagi yagona mustamlaka hudud."], 79, "yagona mustamlaka hudud — Gibraltar"),
    ])

lesson("Fransiya",
    figures=[mas, lua, uzu, luv, eif],
    cards=[
        card("Pasport", "Poytaxti — Parij, Sena bo‘yida. Maydoni 547 ming kv. km. Prezidentlik respublikasi, unitar.", 82, "Sena daryosi vodiysida joylashgan", fig="p084-eyfel", rule=True),
        card("Ikki dengiz", "G‘arbda Atlantika, janubda O‘rta dengiz. Korsika oroli ham Fransiyaniki.", 82, "O‘rta dengizdagi Korsika oroli Fransiyaga"),
        card("Yer yuzasi", "Ko‘p joyi tekislik. Chetida Alp va Pireney, o‘rtasida Markaziy massiv.", 82, "Alp, Pireney, Ardenna, Vogeza", figs=["p082-markaziy-massiv", "p082-luara"], rule=True),
        card("Uch xil iqlim", "G‘arbi — yumshoq dengiz. Sharqi — kontinental. Janubi — O‘rta dengiz subtropigi.", 82, "mo‘tadil dengiz iqlimi, sharqiy hududlarida", rule=True),
        card("Xo‘jaligi", "Samolyot, avtomobil, atir, uzum va pishloq. Tokning ko‘pi AESdan — dunyoda birinchi.", 83, "AESlar birinchi darajali ahamiyatga", fig="p083-uzumzor", rule=True),
        card("Turizm", "Sayyoh soni bo‘yicha dunyoda birinchi. Luvr muzeyi — eng mashhuri.", 83, "turistlar eng ko‘p tashrif buyuradigan", fig="p083-luvr", rule=True),
    ],
    examples=[
        ex("Nega AES?", "Fransiya nega tokni atomdan oladi?", ["Neft va gazi kam.", "Uran koni bor.", "Texnologiyasi kuchli."], "Yoqilg‘i kam, uran bor", 82, "temir, uran va boksit rudalari"),
        ex("Zichlik", "Aholi 64,9 mln, maydon 547 ming kv. km.", ["64 900 : 547 ≈ 119."], "≈ 119 kishi", 82, "Fransiya aholisi 65 mln"),
    ],
    qs=[
        ch("Eng uzun daryosi?", ["Luara", "Sena", "Rona"], ["Rona — eng sersuvi."], 82, "Eng uzun daryosi — Luara", fig="p082-luara"),
        ch("Fransiyaga eng ko‘p nima uchun borishadi?", ["Sayohat uchun", "Neft uchun", "Paxta uchun"], ["Parij, Luvr, dengiz bo‘yi."], 83, "turistlar eng ko‘p tashrif buyuradigan"),
        ch("Uzum qayerda yaxshi o‘sadi?", ["Janubda", "Alp cho‘qqisida", "La Mansh ostida"], ["Yozi issiq, qishi iliq."], 83, "uzumchilik hamda vinochilik sohalarida", fig="p083-uzumzor"),
        ch("Marikultura nima?", ["Dengiz jonivorlarini boqish", "Uzum ekish", "Atir yasash"], ["Dengizning sayoz joyida boqiladi."], 83, "marikultura, ya‘ni turli dengiz"),
        ch("Fransiya qanday davlat?", ["Unitar, prezidentlik respublikasi", "Federativ, monarxiya", "Mutlaq monarxiya"], ["18 ta hududga bo‘linadi."], 82, "Boshqaruv shakli — prezidentlik respublikasi"),
        ch("Ko‘chib kelganlarning ko‘pi qayerdan?", ["Afrikadan", "Yaponiyadan", "Kanadadan"], ["Oldingi mustamlakalaridan."], 82, "mustamlakalari bo‘lgan turli Afrika"),
    ])

lesson("Italiya",
    figures=[ire, str_, izi, zay, nea, ven],
    cards=[
        card("Etikka o‘xshash davlat", "Apennin yarimorolida. Orollari — Sitsiliya, Sardiniya. Poytaxti — Rim.", 85, "eng yirik orol — Sitsiliya va Sardiniya", fig="p085-italiya-relyef", rule=True),
        card("Anklav", "Hamma tomoni bitta davlat bilan o‘ralgan davlat. Vatikan va San Marino.", 85, "joylashuvga ega mamlakatlar anklav", rule=True),
        card("Tog‘ va vulqon", "Shimolda Alp, bo‘yiga Apennin tog‘i. Etna, Vezuviy, Stromboli — otilib turadigan vulqonlar.", 85, "Etna (Yevropadagi eng baland harakatdagi", fig="p086-stromboli", rule=True),
        card("Aholi", "Po daryosi bo‘yida — Padan tekisligida eng zich. Tabiiy ko‘payish manfiy.", 85, "Padan tekisligida eng yuqori", fig="p086-italiya-zichlik"),
        card("Shimol va janub", "Shimol — zavodlar: Milan, Turin. Janub — dehqonchilik, kambag‘alroq.", 86, "Janubiy hududlari esa qoloq agrar iqtisodiyot", rule=True),
        card("Dala va sayyoh", "Zaytun, uzum, apelsin, pomidor. Yiliga 50 mln sayyoh keladi.", 86, "Italiyaga yiliga o‘rtacha hisobda 50 mln", figs=["p086-zaytunzor", "p086-neapol", "p087-venetsiya"], rule=True),
    ],
    examples=[
        ex("Alp nega foydali?", "Italiya qishi iliq. Bunga Alp qanday yordam beradi?", ["Alp shimolda turadi.", "Sovuq havoni to‘sadi."], "Sovuq shamolni to‘sadi", 85, "Alp tog‘lari Italiya hududini sovuq havo"),
        ex("Nega vulqon ko‘p?", "Italiya ostida nima bor?", ["Afrika va Yevrosiyo plitalari to‘qnashadi.", "Yer yorilib, magma chiqadi."], "Plitalar to‘qnashadi", 85, "Italiya seysmik va vulkanik jihatdan faol"),
    ],
    qs=[
        ch("Qaysi davlat anklav?", ["San Marino", "Monako", "Malta"], ["U Italiya ichida.", "Monako dengizga chiqadi."], 85, "joylashuvga ega mamlakatlar anklav"),
        ch("Eng yirik tekislik?", ["Padan", "Toskana", "Sitsiliya"], ["Po daryosi oqadi."], 85, "Alp va Apennin tog‘lari o‘rtasida Padan"),
        ch("Sanoat qayerda kuchli?", ["Shimolda", "Janubda", "Sardiniyada"], ["Milan va Turin."], 86, "Janubiy hududlari esa qoloq agrar iqtisodiyot"),
        ch("Bu qanday ekin?", ["Zaytun", "Sholi", "Paxta"], ["O‘rta dengiz iqlimini yaxshi ko‘radi."], 86, "pomidor va zaytun yetishtirish", fig="p086-zaytunzor"),
        ch("Yevropadagi eng baland faol vulqon?", ["Etna", "Vezuviy", "Stromboli"], ["Sitsiliya orolida."], 85, "Etna (Yevropadagi eng baland harakatdagi"),
        ch("Yog‘in qachon ko‘p?", ["Qishda", "Yozda", "Yil bo‘yi teng"], ["Yozi quruq va issiq."], 85, "yog‘ingarchilik ko‘proq qish oylariga"),
    ])

lesson("Rossiya: tabiat va aholi",
    figures=[zon, din, kop, bas],
    cards=[
        card("Eng katta davlat", "17,1 mln kv. km. Uchta okeanga chiqadi. 16 ta davlat bilan chegaradosh.", 88, "jami 16 ta mustaqil davlat bilan chegaradosh", rule=True),
        card("Federatsiya", "85 ta hudud. Poytaxti — Moskva.", 88, "Rossiya 85 ta turli maqomdagi regionlar", fig="p090-moskva", rule=True),
        card("Eksklav", "Asosiy yeridan ajralgan bo‘lak. Kaliningrad — Rossiya eksklavi.", 88, "alohida ajralgan holda joylashgan bo‘lib, eksklav", rule=True),
        card("Tabiat", "70 foizi tekislik. Tundra, tayga, dasht bor. Ko‘p yeri sovuq — ekin bitmaydi.", 88, "tayga, tundra, aralash va keng bargli", fig="p088-rossiya-zonalari", rule=True),
        card("Suvga boy", "Yenisey, Lena, Ob, Volga. Baykal — dunyodagi eng chuqur ko‘l.", 88, "Baykal ko‘li Yer yuzidagi eng chuqur", rule=True),
        card("Aholi", "146,7 mln, 100 dan ortiq millat. 1 kv. km ga atigi 8 kishi. Ko‘pi g‘arb va janubda.", 89, "o‘rtacha ko‘rsatkichi ancha past", figs=["p089-rossiya-dinlari", "p089-peterburg"], rule=True),
    ],
    examples=[
        ex("Zichlik", "Aholi 146,7 mln, maydon 17,1 mln kv. km.", ["146,7 : 17,1 ≈ 8,6."], "≈ 8–9 kishi", 89, "o‘rtacha ko‘rsatkichi ancha past"),
        ex("Anklav va eksklav", "Kaliningrad va Vatikan nimasi bilan farq qiladi?", ["Kaliningrad — Rossiyaning uzilgan bo‘lagi: eksklav.", "Vatikan — butun davlat, Italiya ichida: anklav."], "Biri bo‘lak, biri davlat", 88, "alohida ajralgan holda joylashgan bo‘lib, eksklav"),
    ],
    qs=[
        ch("Dunyodagi eng chuqur ko‘l?", ["Baykal", "Kaspiy", "Ladoga"], ["Eng ko‘p chuchuk suv ham shunda."], 88, "Baykal ko‘li Yer yuzidagi eng chuqur"),
        ch("Rossiya nechta okeanga chiqadi?", ["3", "2", "4"], ["Shimoliy Muz, Tinch, Atlantika."], 88, "birdaniga uchta okeanga chiqish"),
        ch("Aholi ko‘p qismi qayerda?", ["G‘arb va janubda", "Shimolda", "Uzoq Sharqda"], ["U yerda iliqroq."], 89, "ko‘proq Rossiyaning g‘arbiy va janubiy"),
        ch("Tatar va boshqirdlar qaysi dinda?", ["Islom", "Buddizm", "Pravoslav"], ["Buryat va qalmiqlar — buddist."], 89, "xalqlar islom diniga mansub", fig="p089-rossiya-dinlari"),
        ch("Kaliningrad qaysi dengiz bo‘yida?", ["Boltiq", "Qora", "Barens"], ["Polsha va Litva orasida."], 88, "Boltiq dengizi bo‘yidagi Kaliningrad"),
        ch("Subtropik iqlim qayerda bor?", ["Qora dengiz bo‘yida", "Sibirda", "Moskvada"], ["Sochi shahri."], 88, "Faqatgina Qora dengiz bo‘yidagi"),
    ])

lesson("Rossiya xo‘jaligi",
    figures=[tok, nor, don],
    cards=[
        card("Neft va gaz", "Gaz zaxirasi bo‘yicha birinchi. Eng ko‘p G‘arbiy Sibirdan olinadi. Davlat daromadining asosiy manbai.", 91, "davlat byudjeti uchun eng yirik daromad", rule=True),
        card("Elektr", "Tokning 64 foizini issiqlik stansiyalari beradi.", 91, "issiqlik stansiyalarida ishlab chiqariladi (64%)", fig="c-rossiya-tok"),
        card("Metall", "Alyuminiy va nikel bo‘yicha ikkinchi. Eritishga Yenisey GESlari tok beradi.", 91, "Yenisey va Angara daryolarida qurilgan", fig="p091-norilsk-avtovaz", rule=True),
        card("Mashina va o‘g‘it", "Samolyot, raketa, avtomobil. O‘g‘it bo‘yicha Xitoydan keyin ikkinchi.", 91, "Barcha turdagi mineral o‘g‘itlarni ishlab", fig="p091-norilsk-avtovaz"),
        card("Don", "Janubdagi dashtda bug‘doy ekiladi. Ko‘pini chetga sotadi.", 92, "Dehqonchilikning eng muhim tarmog‘i donchilik", fig="p092-don-eksporti", rule=True),
        card("Transsib", "Moskva–Vladivostok. Dunyodagi eng uzun temir yo‘l.", 92, "Jahondagi eng uzun temir yo‘l Moskvani", rule=True),
    ],
    examples=[
        ex("Alyuminiy nega Sibirda?", "Boksit uzoqda, lekin zavodlar Sharqiy Sibirda. Nega?", ["Eritishga juda ko‘p tok kerak.", "Yenisey va Angarada katta GESlar bor."], "Arzon tok bor", 91, "Yenisey va Angara daryolarida qurilgan"),
        ex("Yer ko‘p, ekin kam", "Rossiyada yer eng ko‘p. Qishloq xo‘jaligida atigi 10 foizi ishlatiladi. Nega?", ["Ko‘p yeri muz va tayga.", "Yoz qisqa va salqin."], "Sovuq bo‘lgani uchun", 92, "qishloq xo‘jaligida foydalaniladigan yerlar uning"),
    ],
    qs=[
        ch("Rossiya qaysi zaxirada birinchi?", ["Gaz", "Neft", "Ko‘mir"], ["Ko‘mirda — 2, neftda — 6."], 91, "tabiiy gaz zaxiralari bo‘yicha esa 1-o‘rinni"),
        ch("Asosiy neft-gaz rayoni?", ["G‘arbiy Sibir", "Kavkaz", "Uzoq Sharq"], ["Ob daryosi atrofi."], 91, "yoqilg‘i sanoatining eng yirik rayoni G‘arbiy"),
        num("IES — 64, AES — 19 foiz. Qolgani GES. Necha foiz?", "17", ["100 − 64 − 19 = 17."], 91, "GESlarning ulushi 17%", unit="%", fig="c-rossiya-tok"),
        ch("Don eksporti qanday o‘zgargan?", ["Tez o‘sgan", "To‘xtagan", "Kamaygan"], ["1990-yillarda deyarli yo‘q edi."], 92, "Rossiya don eksportining dinamikasi", fig="p092-don-eksporti"),
        ch("Transsib qaysi shaharlarni ulaydi?", ["Moskva va Vladivostok", "Moskva va Sochi", "Qozon va Norilsk"], ["Yevropadan Tinch okeangacha."], 92, "Jahondagi eng uzun temir yo‘l Moskvani"),
        ch("Daryoda kema nega faqat yozda yuradi?", ["Qishda muzlaydi", "Yozda suv ko‘p", "Qishda dam olinadi"], ["Bir necha oy muz turadi."], 92, "daryolar bir necha oy davomida muzlashi"),
    ])
sys.exit(finish())
