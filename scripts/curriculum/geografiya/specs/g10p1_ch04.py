import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-10/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
C = lambda n: ours(B + f"c-{n}.webp")
M = lambda n: ours(B + f"m-{n}.webp")
E8 = lambda n: ours(f"geografiya-8b/{n}.webp")
start("geo-uz-g10-p1", 4, "Jahon xo‘jaligi", "grade10/g10p1-ch04-xojalik.json", first=17)
tar, mar, tmk, osi, nef, gaz, ele, pol, bok, alu, avt, bug, qor, qoy, sav = [C(n) for n in "tarmoqlar markazlar tmk neft-osishi neft gaz elektr polat boksit alyuminiy avtomobil bugdoy qoramol qoy savdo".split()]
mm, mo, md = M("markazlar"), M("opek"), M("dengiz-yollari")
dav = P("uch-davr", 44, "160,598,549,766", ("423,738,549,766",)); sek = P("sektorlar", 45, "98,373,505,614"); opb = P("opek-binolari", 53, "42,564,541,770")
sug = P("suyuq-gaz", 54, "37,458,154,541"); sta = P("elektr-stansiyalar", 55, "43,376,543,502")
bma = P("bugdoy-xaritasi", 59, "222,561,560,748"); sho = P("sholi", 60, "56,122,553,286"); qxa = P("qoramol-xaritasi", 60, "56,517,553,775")
yil, tov, qyl, sig = P("yilqi", 61, "443,88,560,171"), P("tovuq", 61, "443,184,560,262"), P("qoylar", 61, "443,467,560,545"), P("sigirlar", 61, "443,649,560,727")
yol, mag = P("avtomagistral", 63, "324,329,559,473"), P("maglev", 63, "324,507,559,627")
qvr, por = P("quvur", 64, "28,82,313,420"), P("shanxay-porti", 64, "28,443,313,763"); tur = P("sayyohlik", 67, "43,472,542,600")

lesson("Jahon xo‘jaligi nima?",
    figures=[dav, sek, tar],
    cards=[
        card("Jahon xo‘jaligi", "Savdo va kredit bilan bog‘langan davlatlar iqtisodiyoti.", 44, "iqtisodiy aloqalar orqali bog‘langan", rule=True),
        card("Uch davr", "Avval qishloq xo‘jaligi asosiy edi. Keyin sanoat. Hozir — xizmatlar.", 45, "jahon iqtisodiyotida uchinchi — postindustrial davr", fig="p044-uch-davr", rule=True),
        card("To‘rt sektor", "1 — xomashyo. 2 — zavod va qurilish. 3 — xizmat. 4 — ilm, ta‘lim, axborot.", 45, "baliqchilik, ovchilik, tog‘-kon sanoati birlamchi", fig="p045-sektorlar", rule=True),
        card("Boy davlatda", "Mahsulotning 75 foizini xizmatlar beradi. Qishloq xo‘jaligi — atigi 1 foiz.", 45, "davlatlarida xizmat ko‘rsatish sohalari va sanoat", fig="c-tarmoqlar", rule=True),
        card("Xalqaro mehnat taqsimoti", "Har davlat o‘ziga qulay narsani ko‘p chiqaradi va almashadi. Yaponiya — mashina, Kuvayt — neft.", 46, "xo‘jaligining ma‘lum mahsulotlarni ishlab chiqarishga ixtisoslashishi", rule=True),
    ],
    examples=[
        ex("Qaysi sektor?", "Shifokor, konchi, tikuvchi, olim — har biri qaysi sektorda?", ["Konchi xomashyo oladi — 1.", "Tikuvchi tayyor mahsulot qiladi — 2.", "Shifokor xizmat qiladi — 3.", "Olim bilim yaratadi — 4."], "3, 1, 2, 4", 45, "yangi bilim, ilmiy-texnik va texnologik", fig="p045-sektorlar"),
        ex("Yaponiya nega mashina sotadi?", "Unda neft ham, temir ham deyarli yo‘q.", ["Xomashyoni sotib oladi.", "Texnologiyasi va ustalari kuchli.", "Tayyor mashina qimmat turadi."], "Texnologiyasi kuchli", 46, "Yaponiya jahonda radioelektronika, robototexnika"),
    ],
    qs=[
        ch("Tog‘-kon sanoati qaysi sektorda?", ["Birlamchi", "Ikkilamchi", "Uchlamchi"], ["U xomashyo beradi."], 45, "baliqchilik, ovchilik, tog‘-kon sanoati birlamchi", fig="p045-sektorlar"),
        ch("Rivojlangan davlatda nima ustun?", ["Xizmatlar", "Sanoat", "Qishloq xo‘jaligi"], ["75 foiz."], 45, "davlatlarida xizmat ko‘rsatish sohalari va sanoat", fig="c-tarmoqlar"),
        ch("Sanoat davri nimadan boshlandi?", ["Bug‘ mashinasidan", "Kompyuterdan", "Temir qurollardan"], ["XVIII asr, Yevropa.", "Zavodlar paydo bo‘ldi."], 44, "Uatt tomonidan bug‘ mashinasining ixtiro"),
        ch("Germaniya qanday davlat?", ["Postindustrial", "Agrar", "Agrar-industrial"], ["Xizmat va ilm ustun."], 46, "Senegal agrar, Braziliya industrial, Germaniya postindustrial"),
        ch("Peru, Zambiya nima sotadi?", ["Mis", "Kofe", "Avtomobil"], ["Yerida mis konlari ko‘p."], 46, "Peru, Zambiya va Kongo Demokratik"),
        ch("O‘zbekiston qanday davlat?", ["Industrial-agrar", "Postindustrial", "Agrar"], ["Sanoat ham, qishloq xo‘jaligi ham katta."], 46, "O‘zbekiston industrial-agrar"),
    ])

lesson("Dunyo iqtisodiyotining markazlari",
    figures=[mar, mm, tmk],
    cards=[
        card("Avval bitta markaz", "XVII–XIX asrlarda Angliya birinchi edi. Keyin AQSH ham yetib oldi.", 48, "mobaynida jahon iqtisodiyotida Angliya alohida"),
        card("Hozir ko‘p markaz", "AQSH va Kanada, Yevropa Ittifoqi, Xitoy, Yaponiya, Hindiston, Braziliya.", 49, "polisentrik — ko‘p markazlilik holati", figs=["m-markazlar", "c-markazlar"], rule=True),
        card("Yevropa Ittifoqi", "27 ta davlat birlashgan. Bojsiz savdo qiladi.", 49, "tarkibiga 27 ta davlatni birlashtiradi", rule=True),
        card("Globallashuv", "Davlatlar bir-biriga tobora ko‘proq bog‘lanmoqda: savdo, internet, madaniyat.", 50, "madaniy aloqalarning keskin ravishda kuchayishida", rule=True),
        card("Integratsiya", "Davlatlar yagona bozorga birlashishi. Yevropa Ittifoqi — hudud, OPEK — tarmoq bo‘yicha.", 50, "Integratsion uyushmalarning mintaqaviy", rule=True),
        card("TMK", "Transmilliy kompaniya: ikki yoki undan ko‘p davlatda ishlaydi. Masalan, Toyota, Amazon.", 50, "ikki va undan ortiq mamlakatda faoliyat", fig="c-tmk", rule=True),
    ],
    examples=[
        ex("Uchta yirik markaz", "Shimoliy Amerika 26,4, Yevropa Ittifoqi 17,8, Xitoy 16,5 foiz. Jami?", ["26,4 + 17,8 + 16,5 = 60,7."], "60,7 foiz — yarmidan ko‘p", 49, "yalpi milliy mahsuloti (YMM)", fig="c-markazlar"),
        ex("Nega chet elda zavod?", "Kompaniya nega boshqa davlatda ham zavod ochadi?", ["Ishchi arzonroq.", "Xaridor yaqin.", "Boj to‘lamaydi."], "Arzon va xaridorga yaqin", 50, "ikki va undan ortiq mamlakatda faoliyat"),
    ],
    qs=[
        ch("Dunyo mahsulotida eng katta ulush?", ["Shimoliy Amerika", "Xitoy", "Yaponiya"], ["26,4 foiz."], 49, "yalpi milliy mahsuloti (YMM)", fig="c-markazlar"),
        ch("XVIII asrda yetakchi davlat?", ["Angliya", "AQSH", "Xitoy"], ["Mustamlakalari ko‘p edi."], 48, "mobaynida jahon iqtisodiyotida Angliya alohida"),
        ch("OPEK davlatlarni nima bo‘yicha birlashtiradi?", ["Neft", "Qo‘shnichilik", "Til"], ["Bu — tarmoq uyushmasi."], 50, "Neft eksport qiluvchi mamlakatlar tashkiloti"),
        ch("TMK nima?", ["Bir necha davlatda ishlaydigan kompaniya", "Davlatlar ittifoqi", "Neft turi"], ["Masalan, Volkswagen."], 50, "ikki va undan ortiq mamlakatda faoliyat"),
        ch("Walmart qaysi davlat kompaniyasi?", ["AQSH", "Xitoy", "Yaponiya"], ["U do‘konlar tarmog‘i."], 50, "AQSHning ko‘p tarmoqli Walmart", fig="c-tmk"),
        num("Yevropa Ittifoqida nechta davlat bor?", "27", ["27 ta davlat."], 49, "tarkibiga 27 ta davlatni birlashtiradi", unit="ta"),
    ])

lesson("Neft, gaz va ko‘mir",
    figures=[osi, nef, mo, opb, gaz, sug],
    cards=[
        card("Neft kerak bo‘ldi", "70 yilda qazish 8 barobar ko‘paydi. Endi dengiz tagidan ham olinadi.", 53, "dengiz sayozligidagi neft havzalari", fig="c-neft-osishi"),
        card("Kim ko‘p qazadi?", "AQSH, Rossiya, Saudiya Arabistoni.", 54, "davlatlar orasida neft qazib olish bo‘yicha", fig="c-neft", rule=True),
        card("OPEK", "Neft sotuvchi 13 davlat tashkiloti. Markazi — Vena shahrida.", 53, "bosh qarorgohi Avstriya poytaxti Vena", figs=["m-opek", "p053-opek-binolari"], rule=True),
        card("Gaz tozaroq", "Kam zarar qiladi, arzon va issiq beradi. AQSH, Rossiya, Eron ko‘p qazadi.", 54, "ekologik jihatdan nisbatan bezarar", fig="c-gaz", rule=True),
        card("Suyuq gaz", "Gaz −160 °C gacha sovitiladi va 600 barobar kichrayadi. Shunda uni kemada tashish mumkin.", 54, "600 marotabagacha siqiladi", fig="p054-suyuq-gaz", rule=True),
        card("Ko‘mir", "Dunyo ko‘mirining yarmini Xitoy qazadi. Ko‘pi o‘z davlatida yoqiladi.", 55, "Qazib olingan ko‘mirning 50%i Xitoy", rule=True),
    ],
    examples=[
        ex("Uchta davlat ulushi", "Dunyoda 4165 mln t neft olindi. AQSH — 712,7. Necha foiz?", ["712,7 : 4165 ≈ 0,171."], "≈ 17 foiz", 54, "AQSH (712,7 mln t)", fig="c-neft"),
        ex("Yaponiya gazi", "Yaponiyaga nega quvur emas, kema?", ["U — orol.", "Gazni suyultirib kemada olib keladi."], "Orol bo‘lgani uchun", 54, "suyultirilgan gazning asosiy iste‘molchilaridir"),
    ],
    qs=[
        ch("Neftni eng ko‘p kim qazadi?", ["AQSH", "Iroq", "Kanada"], ["712,7 mln t."], 54, "AQSH (712,7 mln t)", fig="c-neft"),
        ch("OPEK markazi qaysi shaharda?", ["Vena", "London", "Dubay"], ["Vena — Avstriya poytaxti."], 53, "bosh qarorgohi Avstriya poytaxti Vena"),
        ch("Qaysi davlat OPEK a‘zosi?", ["Nigeriya", "Rossiya", "Xitoy"], ["Xaritada bo‘yalgan."], 53, "Kuvayt, Liviya, Nigeriya, Saudiya", fig="m-opek"),
        num("AQSH 914,6 mlrd kub metr gaz oldi. Dunyoda — 3854. Necha foiz? (butun son)", "24", ["914,6 : 3854 ≈ 0,237."], 54, "AQSH (914,6 milliard", unit="%"),
        ch("Gaz nega suyultiriladi?", ["Hajmi kichrayadi, kemaga sig‘adi", "Yaxshi yonadi", "Rangi o‘zgaradi"], ["600 barobar kichik joy oladi."], 54, "600 marotabagacha siqiladi", fig="p054-suyuq-gaz"),
        ch("Ko‘mirning yarmini kim qazadi?", ["Xitoy", "AQSH", "Avstraliya"], ["3,9 mlrd t."], 55, "Qazib olingan ko‘mirning 50%i Xitoy"),
    ])

lesson("Elektr energiyasi",
    figures=[ele, sta],
    cards=[
        card("Kim ko‘p ishlab chiqaradi?", "Xitoy 7,8, AQSH 4,3 trln kVt·soat.", 55, "eng ko‘p elektr energiyasini ishlab chiqaradi", fig="c-elektr"),
        card("Issiqlik stansiyasi — IES", "Ko‘mir, gaz yoki neft yoqadi. Dunyoda eng ko‘p shu. Polsha, JAR, Niderlandiya.", 55, "Issiqlik elektr energetikasi elektr energetika sanoatining", fig="p055-elektr-stansiyalar", rule=True),
        card("Suv stansiyasi — GES", "Daryo turbinani aylantiradi. Norvegiyada tokning 99 foizi shundan.", 55, "elektr energetika suv oqimining energiyasini", rule=True),
        card("Atom stansiyasi — AES", "Uran yadrosi issiqlik beradi. Fransiyada tokning 72 foizi shundan.", 55, "davlatida AESlar faoliyat", rule=True),
        card("Toza energiya", "Quyosh, shamol, dengiz qalqishi, Yer issiqligi. Zarari deyarli yo‘q, lekin ulushi hali kichik.", 55, "atrof-muhitga deyarli salbiy", rule=True),
    ],
    examples=[
        ex("Norvegiyada nega GES?", "Tokning 99 foizi suvdan olinadi. Nega?", ["Tog‘i ko‘p.", "Yomg‘ir va qor ko‘p.", "Daryolari tez oqadi."], "Tez oqar tog‘ daryolari ko‘p", 55, "GESlar asosan suvi ko‘p bo‘lgan tog‘"),
        ex("Xitoy ulushi", "Dunyoda 27, Xitoyda 7,8 trln kVt·soat. Necha foiz?", ["7,8 : 27 ≈ 0,289."], "≈ 29 foiz", 55, "Jahonda 2020-yil taxminan 27 trln", fig="c-elektr"),
    ],
    qs=[
        ch("Fransiya tokni asosan nimadan oladi?", ["Atomdan", "Ko‘mirdan", "Suvdan"], ["72 foizi — AES."], 55, "Respublikasi (5496) AESlar asosida olinuvchi"),
        ch("Braziliyada qaysi stansiya ko‘p?", ["GES", "AES", "IES"], ["Amazonka va Parana suvga to‘la."], 55, "GESlar asosan suvi ko‘p bo‘lgan tog‘"),
        ch("Qaysi biri muqobil energiya?", ["Shamol", "Ko‘mir", "Neft"], ["U tugamaydi va havoni ifloslantirmaydi."], 55, "(quyosh, shamol, suv qalqishi, geyzerlardan"),
        ch("GES qayerga quriladi?", ["Tog‘ daryosining tor joyiga", "Cho‘lga", "Dengiz o‘rtasiga"], ["Tor joyni to‘sish oson."], 55, "vodiylarining toraygan joylariga quriladi"),
        ch("«Uch dara» GESi qayerda?", ["Xitoyda", "Rossiyada", "Yaponiyada"], ["Yanszi daryosida."], 55, "GESI (Xitoy) Kasivadzaki", fig="p055-elektr-stansiyalar"),
        num("Xitoy 7,8, Rossiya 1,1 trln kVt·soat. Xitoyda necha marta ko‘p? (butun son)", "7", ["7,8 : 1,1 ≈ 7,1."], 55, "Rossiya (1,1 trln", fig="c-elektr"),
    ])

lesson("Po‘lat, alyuminiy, avtomobil",
    figures=[pol, bok, alu, avt],
    cards=[
        card("Po‘lat", "Xitoy 2000-yilda 128, 2018-yilda 928 mln t eritdi. Bu — dunyo po‘latining yarmi.", 56, "Jahon mamlakatlarining po‘lat eritish", fig="c-polat", rule=True),
        card("Nega Xitoy?", "Ko‘mir va temir rudasi bor, ishchisi ko‘p, shaharlari tez qurilmoqda.", 56, "Jahon mamlakatlarining po‘lat eritish"),
        card("Boksit", "Alyuminiy rudasi. Xitoy va Avstraliya ko‘p qazadi.", 57, "Boksit rudalari (alyuminiyning asosiy", fig="c-boksit", rule=True),
        card("Alyuminiyga tok kerak", "Eritish uchun juda ko‘p elektr ketadi. Shuning uchun u arzon tok bor joyda eritiladi.", 57, "bo‘yicha peshqadam davlatlar qatoriga kiradi", fig="c-alyuminiy", rule=True),
        card("Avtomobil", "2000-yilda AQSH birinchi edi. 2018-yilda — Xitoy: 27,8 mln dona.", 58, "avtomobillar ishlab chiqarish hajmi qanday", fig="c-avtomobil", rule=True),
    ],
    examples=[
        ex("Po‘latda Xitoy ulushi", "2018-yil: dunyo 1817, Xitoy 928 mln t.", ["928 : 1817 ≈ 0,511."], "≈ 51 foiz", 57, "Jahon 850 | Jahon 1433", fig="c-polat"),
        ex("Norvegiya boksiti yo‘q", "Lekin alyuminiyda dunyoda 8-o‘rinda. Qanday?", ["Rudani chetdan oladi.", "GESlari arzon tok beradi."], "Arzon tok tufayli", 57, "boksit rudalari qazib olish bo‘yicha yuqori ko‘rsatkichlarga"),
    ],
    qs=[
        num("Xitoy po‘lati 128 dan 928 mln t ga chiqdi. Necha marta o‘sdi? (o‘ndan birgacha)", "7.3", ["928 : 128 = 7,25."], 56, "Jahon mamlakatlarining po‘lat eritish", fig="c-polat"),
        ch("2000–2018-yillarda qaysi davlat po‘lati kamaydi?", ["AQSH", "Hindiston", "Xitoy"], ["102 dan 87 mln t ga."], 56, "Jahon mamlakatlarining po‘lat eritish", fig="c-polat"),
        ch("Avstraliya nega kam alyuminiy eritadi?", ["Boksitni xom holda sotadi", "Boksiti yo‘q", "Dengizga chiqa olmaydi"], ["Boksitda ikkinchi, alyuminiyda oltinchi."], 57, "Qaysi davlatlar boksit rudalarini ko‘p qazib turib", fig="c-alyuminiy"),
        ch("2018-yilda avtomobil bo‘yicha birinchi?", ["Xitoy", "AQSH", "Yaponiya"], ["27,8 mln dona."], 58, "avtomobillar ishlab chiqarish hajmi qanday", fig="c-avtomobil"),
        ch("Alyuminiy zavodi nega GES yonida?", ["Ko‘p tok kerak", "Suvda sovitiladi", "Ruda daryoda"], ["GES toki arzon."], 57, "bo‘yicha peshqadam davlatlar qatoriga kiradi"),
    ])

lesson("Dehqonchilik",
    figures=[bug, bma, sho],
    cards=[
        card("Qishloq xo‘jaligi", "Ikki qism: dehqonchilik va chorvachilik. 1,4 mlrd kishi shu sohada ishlaydi.", 59, "dehqonchilik (ziroatchilik) va chorvachilikka", rule=True),
        card("Uchta asosiy don", "Bug‘doy, sholi, makkajo‘xori. Hosilning 90 foizi shular.", 59, "sholi va makkajo‘xori yetishtirish salmog‘i", rule=True),
        card("Bug‘doy", "Mo‘tadil dashtlarda o‘sadi. Eng ko‘p Xitoyda, Hindistonda, Rossiyada.", 59, "yarimsharlarning o‘rta kengliklariga to‘g‘ri", figs=["c-bugdoy", "p059-bugdoy-xaritasi"], rule=True),
        card("Sholi", "Issiqlik, suv va ko‘p qo‘l mehnati kerak. Shuning uchun Janubiy va Sharqiy Osiyoda.", 59, "Ko‘proq qo‘l mehnatiga asoslangan sholichilik", fig="p060-sholi", rule=True),
        card("Boshqa ekinlar", "Qahva — Braziliya, choy — Xitoy, kakao — Kot-d‘Ivuar, paxta — Xitoy, Hindiston.", 60, "Quvvat beruvchi ekin turlari", rule=True),
        card("Yog‘ va shakar", "Yog‘: soya, kungaboqar, zaytun. Shakar: qandlavlagi, shakarqamish.", 60, "ekinlardan qandlavlagi yetishtirishda"),
    ],
    examples=[
        ex("Uch davlat ulushi", "735 mln t bug‘doydan Xitoy 131, Hindiston 100, Rossiya 72 mln t yetishtirdi.", ["131 + 100 + 72 = 303.", "303 : 735 ≈ 0,41."], "≈ 41 foiz", 59, "735 mln tonna bug‘doy yetishtirilgan", fig="c-bugdoy"),
        ex("Zaytun qayerda?", "Nega Italiya, Ispaniya va Gretsiyada ko‘p?", ["Yozi issiq va quruq.", "Qishi iliq va yomg‘irli."], "O‘rta dengiz iqlimi mos", 60, "zaytun (Italiya, Ispaniya, Gretsiya"),
    ],
    qs=[
        ch("Sholi eng ko‘p yetishtiriladigan joy?", ["Sharqiy va Janubiy Osiyo", "Shimoliy Yevropa", "Kanada"], ["Issiq, nam, ishchi ko‘p."], 59, "Ko‘proq qo‘l mehnatiga asoslangan sholichilik", fig="p060-sholi"),
        ch("Qahva bo‘yicha birinchi?", ["Braziliya", "Rossiya", "Fransiya"], ["Issiq, nam tog‘ yonbag‘irlari bor."], 60, "qahva Braziliya, Vetnam, Indoneziya"),
        ch("Bug‘doyni eng ko‘p kim yetishtiradi?", ["Xitoy", "AQSH", "Fransiya"], ["131 mln t."], 59, "Xitoy (131 mln t), Hindiston", fig="c-bugdoy"),
        ch("Bug‘doyni kim ko‘p sotib oladi?", ["Misr", "Rossiya", "Kanada"], ["Cho‘l ko‘p, aholi ko‘p."], 59, "Misr, Indoneziya, Turkiya kabi davlatlar"),
        ch("Bug‘doy qaysi kengliklarda ko‘p?", ["O‘rta kengliklar", "Ekvator", "Qutb"], ["Xaritada yashil rang."], 59, "yarimsharlarning o‘rta kengliklariga to‘g‘ri", fig="p059-bugdoy-xaritasi"),
        ch("Qaysi biri qandli ekin?", ["Shakarqamish", "Soya", "Paxta"], ["Braziliya va Hindistonda ko‘p."], 60, "shakarqamish yetishtirishda esa Braziliya"),
    ])

lesson("Chorvachilik va baliqchilik",
    figures=[qor, qxa, qoy, qyl, tov, sig, yil],
    cards=[
        card("Qoramol", "Go‘sht va sutning ko‘pini beradi. Eng ko‘p Hindistonda.", 61, "go‘sht va sutning asosiy qismini qoramolchilik", figs=["c-qoramol", "p061-sigirlar"], rule=True),
        card("Sut yoki go‘sht?", "Nam, o‘tloq joyda — sut. Quruq dashtda — go‘sht uchun boqiladi.", 61, "Mo‘tadil mintaqaning o‘rmon va dasht zonalarida intensiv", fig="p060-qoramol-xaritasi", rule=True),
        card("Qo‘y", "Quruq dasht va tog‘da ham o‘t topadi. Xitoy va Avstraliyada ko‘p.", 61, "Qo‘ychilik asosan tog‘li hududlar", figs=["c-qoy", "p061-qoylar"], rule=True),
        card("Cho‘chqa va parranda", "Don ko‘p joyda boqiladi. Dunyo cho‘chqalarining deyarli yarmi Xitoyda.", 61, "Cho‘chqachilik asosan donchilik va kartoshkachilik", fig="p061-tovuq"),
        card("Boshqa sohalar", "Yilqi — Xitoy, Braziliya. Tuya — Somali, Sudan. Pilla — Xitoy, O‘zbekiston.", 61, "pillachilik (Xitoy, Yaponiya, O‘zbekiston", fig="p061-yilqi"),
        card("Baliqchilik", "Okean baliqlarining 66 foizi Tinch okeanda ovlanadi.", 62, "okeanlar orasida Tinch okean", rule=True),
    ],
    examples=[
        ex("Hindiston mollari", "299 mln qoramol bor, lekin mol go‘shti kam yeyiladi. Nega?", ["Aholining ko‘pi — hindu.", "Ular sigirni muqaddas deb biladi."], "Din tufayli", 61, "Hindiston (299 mln bosh)", fig="c-qoramol"),
        ex("Ulush", "1,48 mlrd qoramoldan 299 mln tasi Hindistonda.", ["299 : 1480 ≈ 0,202."], "≈ 20 foiz", 61, "umumiy soni 1,48 milliard boshdan"),
    ],
    qs=[
        ch("Qo‘y nega quruq dashtda boqiladi?", ["Kam va past o‘t ham yetadi", "Suvni yaxshi ko‘radi", "Sovuqdan qo‘rqadi"], ["Mol uchun esa o‘t ko‘p bo‘lishi kerak."], 61, "Qo‘ychilik asosan tog‘li hududlar"),
        ch("Eng ko‘p qoramol qayerda?", ["Hindiston", "Pokiston", "Xitoy"], ["299 mln bosh."], 61, "Hindiston (299 mln bosh)", fig="c-qoramol"),
        ch("Baliq eng ko‘p ovlanadigan okean?", ["Tinch", "Atlantika", "Hind"], ["66 foiz."], 62, "okeanlar orasida Tinch okean"),
        ch("Tuyachilik qayerda rivojlangan?", ["Somali va Sudanda", "Norvegiyada", "Yaponiyada"], ["Tuya cho‘lga chidamli."], 61, "tuyachilik (Somali, Sudan, Mavritaniya"),
        ch("Cho‘chqa eng ko‘p qayerda?", ["Xitoyda", "Eronda", "Misrda"], ["442 mln bosh.", "Musulmon davlatlarda boqilmaydi."], 61, "hissasiga to‘g‘ri keladi (442 mln bosh)"),
        num("Xitoyda 164, Sudanda 40,8 mln qo‘y. Necha marta ko‘p? (butun son)", "4", ["164 : 40,8 ≈ 4,02."], 61, "Qo‘ylar bosh soni bo‘yicha jahonda", fig="c-qoy"),
    ])

lesson("Transport",
    figures=[yol, mag, qvr, por, md],
    cards=[
        card("Transport turlari", "Quruqlik: temir yo‘l, avtomobil, quvur. Suv: dengiz, daryo. Havo: samolyot.", 63, "quruqlik (temir yo‘l, avtomobil va quvur)", rule=True),
        card("Avtomobil", "Eng ko‘p tarqalgan. Eshikdan eshikkacha olib boradi.", 63, "olib borib qo‘yish imkoniyatining mavjudligi", fig="p063-avtomagistral", rule=True),
        card("Temir yo‘l", "Og‘ir yukni uzoqqa arzon tashiydi. Ob-havoga deyarli bog‘liq emas.", 63, "Temir yo‘l transporti katta hajmdagi yuklarni", fig="p063-maglev", rule=True),
        card("Quvur", "Neft va gazni to‘xtovsiz, arzon yetkazadi.", 64, "Quvur transporti suyuq va gazsimon", fig="p064-quvur", rule=True),
        card("Dengiz", "Dunyo yukining 60 foizdan ko‘pini tashiydi. Eng yirik portlar: Shanxay, Singapur, Rotterdam.", 64, "Dengiz transporti orqali jahonda tashilayotgan", fig="p064-shanxay-porti", rule=True),
        card("Kanal va bo‘g‘izlar", "Suvaysh va Panama kanallari yo‘lni qisqartiradi. Malakka va Xormuz — eng gavjum bo‘g‘izlar.", 64, "Suvaysh va Panama kanallarining ahamiyati", fig="m-dengiz-yollari", rule=True),
    ],
    examples=[
        ex("Qaysi transport?", "Toshkentdan Moskvaga: 1) gul, 2) 2000 t ko‘mir, 3) gaz. Nimada?", ["Gul so‘liydi — samolyot.", "Ko‘mir og‘ir — poyezd.", "Gaz — quvur."], "Samolyot, poyezd, quvur", 65, "yuklarni eng yuqori tezlik bilan tashiydigan"),
        ex("Suvaysh kanali", "Hindistondan Italiyaga kema nega Suvayshdan o‘tadi?", ["Aks holda Afrikani aylanib o‘tadi.", "Kanal Qizil va O‘rta dengizni ulaydi."], "Yo‘l ancha qisqaradi", 64, "Suvaysh va Panama kanallarining ahamiyati", fig="m-dengiz-yollari"),
    ],
    qs=[
        ch("Yukni eng ko‘p nima tashiydi?", ["Dengiz transporti", "Samolyot", "Avtomobil"], ["Bitta kema minglab konteyner oladi."], 64, "Dengiz transporti orqali jahonda tashilayotgan"),
        ch("Yo‘lovchini eng ko‘p nima tashiydi?", ["Avtomobil", "Kema", "Samolyot"], ["U hamma joyga boradi."], 63, "yo‘lovchilarni tashish bo‘yicha esa avtomobil"),
        ch("Xaritadagi 3-raqam?", ["Malakka bo‘g‘izi", "Gibraltar bo‘g‘izi", "Panama kanali"], ["Malayziya va Sumatra orasida."], 64, "Malakka, Bob-al-Mandeb, La Mansh", fig="m-dengiz-yollari"),
        ch("Panama kanali nimalarni ulaydi?", ["Atlantika va Tinch okeanni", "Qizil va O‘rta dengizni", "Qora va Marmar dengizni"], ["Ikki Amerika orasida."], 64, "Suvaysh va Panama kanallarining ahamiyati", fig="m-dengiz-yollari"),
        ch("Temir yo‘l eng zich qayerda?", ["Yevropada", "Afrikada", "Avstraliyada"], ["Chexiya, Belgiya, Germaniya."], 63, "Yevropa davlatlari (Chexiya, Belgiya"),
        ch("Eng tez, lekin qimmat transport?", ["Havo", "Quvur", "Daryo"], ["Yo‘lovchilarning 20 foizi uchadi."], 65, "yuklarni eng yuqori tezlik bilan tashiydigan"),
    ])

lesson("Xalqaro savdo va turizm",
    figures=[sav, tur],
    cards=[
        card("Eksport va import", "Eksport — chetga sotish. Import — chetdan olish.", 66, "davlatning eksport va import yig‘indisi", rule=True),
        card("Aylanma va balans", "Aylanma = eksport + import. Balans = eksport − import.", 67, "eksporti va importi qiymatlarining ayirmasi", rule=True),
        card("Kim yetakchi?", "Xitoy, AQSH, Germaniya. Xitoy ko‘proq sotadi, AQSH ko‘proq oladi.", 66, "Xitoy, AQSH, Germaniya, Yaponiya, Fransiya tashqi", fig="c-savdo", rule=True),
        card("Nima sotiladi?", "Boy davlatlar — tayyor mahsulot. Kambag‘al davlatlar — xomashyo.", 67, "bozoriga asosan mineral resurslar, o‘rmon", rule=True),
        card("Kapital eksporti", "Chet elda zavod qurish uchun pul kiritish.", 67, "kapital eksporti kuchayib bormoqda"),
        card("Xalqaro turizm", "Eng ko‘p sayyoh Yevropaga boradi: Fransiya, Ispaniya, Italiya. Afrikada — Misr, Marokash.", 67, "Yevropa eng katta turistik oqimni", fig="p067-sayyohlik", rule=True),
    ],
    examples=[
        ex("AQSH balansi", "Eksport 1430,2, import 2405,4 mlrd dollar.", ["1430,2 − 2405,4 = −975,2.", "Minus: ko‘proq sotib oladi."], "−975,2 mlrd dollar", 66, "AQSH | 3835,6 1430,2 2405,4", fig="c-savdo"),
        ex("Germaniya aylanmasi", "Eksport 1385,8, import 1173,2 mlrd dollar.", ["1385,8 + 1173,2 = 2559,0."], "2559 mlrd dollar", 66, "Germaniya 2559,0 1385,8 1173,2"),
    ],
    qs=[
        num("Xitoy: eksport 2590,6, import 2055,6 mlrd dollar. Balans?", "535", ["2590,6 − 2055,6 = 535."], 67, "eksporti va importi qiymatlarining ayirmasi", unit="mlrd dollar", fig="c-savdo"),
        ch("Qaysi davlatda import eksportdan ko‘p?", ["Fransiya", "Germaniya", "Xitoy"], ["488,5 < 582,8."], 66, "5 Fransiya | 1071,3", fig="c-savdo"),
        ch("Chetga sotish nima deyiladi?", ["Eksport", "Import", "Balans"], ["Import — sotib olish."], 66, "davlatning eksport va import yig‘indisi"),
        ch("Qadimgi Karfagen qoldiqlari qayerda?", ["Tunisda", "Italiyada", "Keniyada"], ["Shimoliy Afrikada."], 67, "Qadimgi Karfagen qoldiqlari (Tunis)", fig="p067-sayyohlik"),
        ch("Serengeti bog‘iga nega borishadi?", ["Yovvoyi hayvonlarni ko‘rgani", "Dengizda cho‘milgani", "Qadimgi shaharni ko‘rgani"], ["U Tanzaniyada."], 67, "Keniya, Tanzaniya, Ruanda hududidagi"),
        ch("Sayyoh eng ko‘p boradigan qit‘a?", ["Yevropa", "Afrika", "Avstraliya"], ["Tarixi boy, yo‘llari qulay."], 67, "Yevropa eng katta turistik oqimni"),
    ])
sys.exit(finish())
