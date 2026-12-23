import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B, O = "geografiya-7/", "geografiya-6/"
start("geo-uz-g7-p1", 6, "Janubiy va Shimoliy Amerika, Shimoliy Muz okeani", "grade7/g7p1-ch06-amerika.json", first=50)
def P(name, page, box): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True)
C, C2 = "|0,0,0,-14", "|0,0,0,-26"
jam, sham, muz = ours(O + "m-janubiy-amerika.webp"), ours(O + "m-shimoliy-amerika.webp"), ours(O + "m-shimoliy-muz.webp")
jt = P("janubiy-amerika-tabiiy", 105, "r1|0,0,0,42")
st = P("shimoliy-amerika-tabiiy", 122, "r1")

lesson("Janubiy Amerika: o‘rni va kashf etilishi",
    figures=[jam, P("janubiy-amerika-organilishi", 104, "r1"), P("vespuchchi", 103, "r1"), P("kolumb", 103, "r2")],
    cards=[
        card("Uchburchak materik", "Janubiy Amerika janubga tomon torayadi. Maydoni 17,8 mln km². U butunlay g‘arbiy yarimsharda.", 103, "Materik butunligicha g‘arbiy yarimsharda joylashgan", fig="m-janubiy-amerika"),
        card("Nima o‘rab turadi?", "Shimolda Karib dengizi, g‘arbda Tinch okean, sharqda Atlantika. Shimoliy Amerikadan Panama kanali ajratadi.", 103, "Shimoliy Amerika materigidan XX asrda qazilgan Panama kanali", fig="m-janubiy-amerika", rule=True),
        card("Kolumb", "U Hindistonga g‘arb tomondan bormoqchi edi. 1492-yil 12-oktabrda yangi yerga yetdi, lekin uni Hindiston deb o‘yladi.", 103, "Hindiston qirg‘oqlariga tomon suzganida Kolumb", fig="p103-kolumb"),
        card("Nega «Amerika»?", "Amerigo Vespuchchi bu yerlar Hindiston emas, Yangi Dunyo ekanini aytdi. Materik uning nomi bilan atalgan.", 103, "Amerigo Vespuchchi sharafiga Amerika deb atagan", fig="p103-vespuchchi"),
        card("Beruniy va Gumboldt", "Beruniy g‘arbda quruqlik borligini 450 yil oldin taxmin qilgan. Gumboldt esa materik tabiatini birinchilardan bo‘lib o‘rgangan.", 103, "Kolumb kashfiyotidan 450 yil oldin bashorat", fig="p104-janubiy-amerika-organilishi"),
    ],
    examples=[
        ex("Nega Kolumb adashdi?", "Kolumb nega yangi yerni Hindiston deb o‘yladi?", ["Yer shar shaklida, g‘arbga suzsa ham Hindistonga yetadi.", "Yo‘lda noma’lum materik borligini u bilmagan."], "Yo‘lda boshqa materik borligini bilmagani uchun", 103, "o‘zi borgan yerlarini Hindiston deb o‘ylagan", fig="p103-kolumb"),
        ex("Qaysi tomoni uzunroq?", "Materik shimoldan janubga 7 000 km, g‘arbdan sharqqa 5 000 km. Farqi qancha?", ["7 000 − 5 000 = 2 000."], "2 000 km", 103, "Shimoldan janubga 7 000 km", fig="m-janubiy-amerika"),
    ],
    qs=[
        ch("Janubiy Amerikaning g‘arbida qaysi okean bor?", ["Tinch okean", "Atlantika okeani", "Hind okeani"], ["Atlantika — sharqda.", "G‘arbda — Tinch okean."], 103, "g‘arbda Tinch okean, sharqda esa", fig="m-janubiy-amerika"),
        ch("Materik kimning nomi bilan atalgan?", ["Amerigo Vespuchchi", "Xristofor Kolumb", "Aleksandr Gumboldt"], ["Bu yer Yangi Dunyo ekanini u aytgan.", "Amerigo Vespuchchi."], 103, "Amerigo Vespuchchi sharafiga Amerika deb atagan", fig="p103-vespuchchi"),
        ch("Ikki Amerikani nima ajratadi?", ["Panama kanali", "Suvaysh kanali", "Bering bo‘g‘izi"], ["Suvaysh — Afrika va Osiyo orasida.", "Panama kanali."], 103, "Shimoliy Amerika materigidan XX asrda qazilgan Panama kanali", fig="m-janubiy-amerika"),
        ch("Materikning eng janubida qaysi orol bor?", ["Olovli Yer", "Madagaskar", "Grenlandiya"], ["Grenlandiya — shimolda, Madagaskar — Afrikada.", "Olovli Yer."], 103, "Materikning eng janubida Olovli Yer oroli bor", fig="m-janubiy-amerika"),
        num("Kolumb Amerikaga nechanchi yilda yetdi?", "1492", ["12-oktabr, 1492-yil."], 103, "ispancha xaloskor degani", fig="p103-kolumb"),
        ch("Beruniy nimani oldindan aytgan?", ["G‘arbda noma’lum quruqlik borligini", "Panama kanali qazilishini", "Antarktida muz ekanini"], ["U buni «Hindiston» asarida yozgan.", "Kolumbdan 450 yil oldin."], 103, "Kolumb kashfiyotidan 450 yil oldin bashorat"),
    ])

lesson("Janubiy Amerika relyefi va boyliklari",
    figures=[jt, P("anxel", 106, "r1"), P("anxel-xarita", 106, "r2" + C)],
    cards=[
        card("Ikki xil qism", "G‘arbda yosh va baland And tog‘lari. Sharqda qadimgi tekislik va yassitog‘liklar.", 106, "And tog‘ sistemasidan iborat", fig="p105-janubiy-amerika-tabiiy", rule=True),
        card("And — eng uzun tog‘", "Quruqlikdagi eng uzun tog‘ zanjiri, qariyb 9 000 km. Eng baland nuqtasi — Akonkagua, 6 960 m.", 106, "u qariyib 9000 km ga cho‘zilgan", fig="p105-janubiy-amerika-tabiiy"),
        card("Nega zilzila ko‘p?", "And Tinch okean «olovli halqasi»da. Bu yerda eng baland harakatdagi vulqon Lyulyaylyako bor, 6 723 m.", 106, "sohil zonasi Tinch okean", fig="p105-janubiy-amerika-tabiiy"),
        card("Sharq nega tinch?", "Sharq qadimgi platformada. Cho‘kkan joyida pasttekislik, ko‘tarilgan joyida yassitog‘lik hosil bo‘lgan.", 106, "ko‘tarilgan qismlarida yassitog‘liklar", fig="p105-janubiy-amerika-tabiiy"),
        card("Anxel", "Dunyodagi eng baland sharshara, 1 054 m. U Gviana yassitog‘ligida.", 106, "Gviana yassitog‘ligida dunyodagi eng baland sharshara", figs=["p106-anxel", "p106-anxel-xarita"]),
        card("Boyliklar", "Andda mis, qalay, kumush. Yassitog‘likda temir va marganes. Botiqlarda neft va gaz.", 106, "botiq va bukilmalarida neft, tabiiy gaz, ko‘mir topilgan", fig="p105-janubiy-amerika-tabiiy", rule=True),
    ],
    examples=[
        ex("Neft qayerda?", "Neftni Amazonka pasttekisligidan qidirasizmi yoki Braziliya yassitog‘ligidanmi?", ["Neft cho‘kindi jinslarda yig‘iladi.", "Cho‘kindi jinslar botiqlarda ko‘p.", "Amazonka — botiq."], "Amazonka pasttekisligidan", 106, "botiq va bukilmalarida neft, tabiiy gaz, ko‘mir topilgan", fig="p105-janubiy-amerika-tabiiy"),
        ex("Qaysi biri baland?", "Akonkagua 6 960 m, Lyulyaylyako 6 723 m. Farqi necha metr?", ["6 960 − 6 723 = 237."], "237 m", 106, "materikning eng baland nuqtasi Akonkagua"),
    ],
    qs=[
        ch("And tog‘lari materikning qayerida?", ["G‘arbida", "Sharqida", "Markazida"], ["Xaritada jigarrang yo‘lak Tinch okean bo‘ylab ketgan.", "G‘arbda."], 106, "And tog‘ sistemasidan iborat", fig="p105-janubiy-amerika-tabiiy"),
        ch("Nega sharqda zilzila kam?", ["Qadimgi platformada joylashgan", "Okeandan uzoq", "Yomg‘ir ko‘p yog‘adi"], ["Zilzila plitalar chegarasida ko‘p bo‘ladi.", "Platforma esa barqaror."], 106, "yer qimirlashlari kamdan kam"),
        ch("Eng baland sharshara qaysi?", ["Anxel", "Niagara", "Viktoriya", "Iguasu"], ["Balandligi 1 054 m.", "Anxel."], 106, "Gviana yassitog‘ligida dunyodagi eng baland sharshara", fig="p106-anxel"),
        ch("«And» so‘zi inklar tilida nimani bildiradi?", ["Mis", "Oltin", "Qor"], ["Tog‘da mis rudasi ko‘p.", "Mis."], 106, "mahalliy inklar tilida"),
        ch("Titikaka nimasi bilan mashhur?", ["Juda baland joylashgan ko‘l", "Eng chuqur dengiz", "Eng uzun daryo"], ["U 3 810 m balandlikda.", "Baland tog‘ ko‘li."], 106, "Dunyodagi eng baland tog‘ ko‘llaridan biri", fig="p105-janubiy-amerika-tabiiy"),
        num("Anxel 1 054 m, Iguasu 72 m. Anxel necha metr baland?", "982", ["1 054 − 72.", "982."], 106, "Anxel (balandligi 1054 m)", unit="m", variant=True),
    ])

lesson("Janubiy Amerika iqlimi",
    figures=[P("janubiy-amerika-iqlim", 108, "r1" + C),
             table("iqlim", ["Mintaqa", "Belgisi"], [["Ekvatorial", "Yil bo‘yi +24…+25 °C, yog‘in 3 500 mm dan ko‘p"], ["Subekvatorial", "Yozi yomg‘irli, qishi quruq"], ["Tropik", "Sharqi nam, g‘arbi quruq — Atakama"], ["Subtropik", "Yozi issiq, sharqida yomg‘ir ko‘p"], ["Mo‘tadil", "G‘arbi nam, sharqi quruq"]])],
    cards=[
        card("Eng sernam materik", "Janubiy Amerikaga boshqa materiklardan ko‘p yomg‘ir yog‘adi. Lekin u Afrikadek jazirama emas.", 107, "sayyoramizdagi eng sernam materik", fig="p108-janubiy-amerika-iqlim"),
        card("Besh xil iqlim", "Ekvatorial, subekvatorial, tropik, subtropik va mo‘tadil. Tog‘larda iqlim balandlik bo‘yicha o‘zgaradi.", 107, "2 ta subekvatorial, tropik, subtropik", fig="iqlim", rule=True),
        card("Nega sharq nam?", "Passat shamollari Atlantikadan nam havo olib keladi. Bulut Braziliya yassitog‘ligiga urilib, yomg‘ir beradi.", 107, "Bu shamollar Atlantika okeanida", fig="p108-janubiy-amerika-iqlim"),
        card("Atakama — okean bo‘yidagi cho‘l", "Yonida okean bor, lekin yomg‘ir yog‘maydi. Sababi — Peru sovuq oqimi. Sovuq suv ustida havo ko‘tarilmaydi, bulut paydo bo‘lmaydi.", 107, "sohillariga Peru sovuq oqimi yog‘in keltirmaydi", fig="p108-janubiy-amerika-iqlim", rule=True),
        card("Janubdagi farq", "G‘arbda yiliga 2 000–3 000 mm yog‘in, sharqda atigi 300–400 mm. And tog‘lari g‘arb shamolini to‘sadi.", 107, "Yil davomida 2000–3000 mm gacha", fig="p108-janubiy-amerika-iqlim"),
    ],
    examples=[
        ex("Sohil nega cho‘l?", "Atakama Tinch okean bo‘yida. Nega u yerda yomg‘ir yog‘maydi?", ["Sohildan Peru sovuq oqimi o‘tadi.", "Suv ustidagi havo sovuq va og‘ir, yuqoriga chiqmaydi.", "Bulut hosil bo‘lmaydi."], "Peru sovuq oqimi tufayli", 107, "Atakama cho‘li ustida yillab", fig="p108-janubiy-amerika-iqlim"),
        ex("Yanvarda yozmi, qishmi?", "Braziliyada yanvarda +25 °C, iyulda +17 °C. Qaysi oy yoz?", ["Braziliya janubiy yarimsharda.", "Yanvar issiqroq."], "Yanvar — yoz", 107, "Yanvarning o‘rtacha harorati +25 °C"),
    ],
    qs=[
        ch("Atakama cho‘liga qaysi oqim sabab?", ["Peru sovuq oqimi", "Golfstrim iliq oqimi", "Braziliya iliq oqimi"], ["Iliq oqim yomg‘ir keltiradi.", "Sovuq oqim quritadi — Peru oqimi."], 107, "sohillariga Peru sovuq oqimi yog‘in keltirmaydi"),
        ch("Ekvatorial mintaqada havo qanday?", ["Yil bo‘yi issiq va yomg‘irli", "Yozi quruq, qishi sovuq", "Yil bo‘yi sovuq"], ["Harorat +24…+25 °C.", "Yog‘in 3 500 mm dan ko‘p."], 107, "3 500 mm dan ko‘p", fig="iqlim"),
        ch("Subekvatorial mintaqada yomg‘ir qachon yog‘adi?", ["Yozda", "Qishda", "Hech qachon"], ["Qishda oylab yomg‘ir bo‘lmaydi.", "Yozda."], 107, "Qishda bir necha oylab yog‘in yog‘maydi"),
        ch("Braziliyaning sharqiga nam havoni nima keltiradi?", ["Atlantikadan esgan passat", "Tinch okean shamoli", "Antarktida shamoli"], ["Passat janubi-sharqdan esadi.", "U Atlantikadan nam oladi."], 107, "Bu shamollar Atlantika okeanida", fig="p108-janubiy-amerika-iqlim"),
        ch("Agar And sharqda bo‘lganida, ichki tekislik qanday bo‘lardi?", ["Ancha quruq", "Yanada nam", "O‘zgarmas edi"], ["Tog‘ Atlantikadan kelgan nam havoni to‘sardi.", "Tekislikka yomg‘ir kam yetardi."], 107, "Bu shamollar Atlantika okeanida"),
        num("Janubda g‘arbiy sohilga 2 000 mm, sharqqa 400 mm yog‘in yog‘sa, g‘arbda necha marta ko‘p?", "5", ["2 000 : 400.", "5 marta."], 107, "yog‘in 300–400 mm", variant=True),
    ])

lesson("Amazonka va boshqa suvlar",
    figures=[P("amazonka", 110, "57,94,350,290"), P("piranya", 110, "r2"), P("iguasu-1", 110, "57,342,303,506"), P("iguasu-2", 110, "r4"), P("janubiy-amerika-havzalar", 109, "r1")],
    cards=[
        card("Eng sersuv daryo", "Amazonka Ukayali irmog‘i bilan 6 992 km. Unga 500 dan ortiq irmoq quyiladi.", 107, "500 dan ortiq irmoqqa ega", figs=["p110-amazonka"]),
        card("Teskari oqadigan daryo", "Okean suvi ko‘tarilganda to‘lqin daryoga kiradi. Suv 1 400 km gacha orqaga oqadi.", 107, "okeandagi qalqish hodisasi sababchidir", fig="p110-amazonka"),
        card("Daryodagi hayot", "Bargi 2 metrli nilufar — viktoriya-regiya o‘sadi. Chuchuk suv delfini va yirtqich piranya yashaydi.", 107, "Daryoda chuchuk suv delfini", fig="p110-piranya"),
        card("Parana va Iguasu", "Parana — ikkinchi katta daryo. Undagi Iguasu sharsharasi dunyoda eng keng: 2 700 m.", 110, "dunyodagi eng keng (kengligi 2700 m", figs=["p110-iguasu-1", "p110-iguasu-2"]),
        card("Ko‘llar", "Eng katta ko‘l — Marakaybo, u dengizga tutashgan. Titikaka esa baland tog‘da.", 110, "Karib dengizi bilan tutashgan", fig="p109-janubiy-amerika-havzalar"),
        card("Nega deyarli hammasi Atlantikaga oqadi?", "And tog‘lari g‘arbda, Tinch okeanga juda yaqin. Tekislik esa sharqqa qiya. Shuning uchun katta daryolar Atlantikaga oqadi.", 107, "sernam bo‘lishiga sabab yog‘in miqdorining", fig="p109-janubiy-amerika-havzalar", rule=True),
    ],
    examples=[
        ex("Daryo nega to‘la?", "Amazonka nega yil bo‘yi sersuv?", ["U ekvator bo‘ylab oqadi, yomg‘ir doim yog‘adi.", "Irmoqlari ikki yarimshardan keladi."], "Yomg‘ir ko‘p va irmoqlari 500 dan ortiq", 107, "500 dan ortiq irmoqqa ega", fig="p110-amazonka"),
        ex("Kengligini solishtiring", "Amazonka o‘rta oqimda 5 km, quyi oqimda 80 km keng. Necha marta kengaygan?", ["80 : 5 = 16."], "16 marta", 107, "quyi oqimida 80 km"),
    ],
    qs=[
        ch("Katta daryolar qaysi okeanga quyiladi?", ["Atlantika", "Tinch", "Shimoliy Muz"], ["Xaritada Atlantika havzasi eng katta.", "Atlantika."], 107, "sernam bo‘lishiga sabab yog‘in miqdorining", fig="p109-janubiy-amerika-havzalar"),
        ch("Amazonka nega ba’zan teskari oqadi?", ["Okean suvi ko‘tarilib kiradi", "Zilzila bo‘ladi", "Qor eriydi"], ["Bu qalqish hodisasi.", "Okean to‘lqini daryoga kiradi."], 107, "okeandagi qalqish hodisasi sababchidir"),
        ch("Iguasu nimasi bilan birinchi?", ["Kengligi", "Balandligi", "Chuqurligi"], ["Eng balandi — Anxel.", "Iguasu — eng keng, 2 700 m."], 110, "dunyodagi eng keng (kengligi 2700 m", fig="p110-iguasu-1"),
        ch("Piranya nima?", ["Yirtqich baliq", "Suv ilon", "Nilufar"], ["U Amazonkada yashaydi.", "Yirtqich baliq."], 107, "Daryoda chuchuk suv delfini", fig="p110-piranya"),
        ch("Baland tog‘dagi ko‘l qaysi?", ["Titikaka", "Marakaybo", "Ontario"], ["Marakaybo dengiz bo‘yida.", "Titikaka And tog‘larida."], 110, "And tog‘larida Titikaka ko‘li joylashgan"),
        ch("Viktoriya-regiya nima?", ["Bargi 2 metrli nilufar", "Sharshara", "Timsoh"], ["U suv ustida suzib o‘sadi.", "Ulkan nilufar."], 107, "barglarining diametri 2 m gacha"),
    ])

lesson("Selva va savannalar",
    figures=[P("yalqov", 112, "r1"), P("yaguar", 112, "r2"), P("tapir", 112, "81,545,273,669"), P("maymunlar", 112, "321,544,530,673"), P("janubiy-amerika-zonalar", 113, "r1|0,0,0,52")],
    cards=[
        card("Selva — nam o‘rmon", "Janubiy Amerikaning ekvatorial o‘rmoni selva deyiladi. U Afrika o‘rmonidan katta va sernamroq.", 112, "portugalcha — “o‘rmon”", fig="p113-janubiy-amerika-zonalar", rule=True),
        card("Selva daraxtlari", "Seyba 80 m ga yetadi. Geveyadan kauchuk, kakaodan shokolad olinadi. Shoxlarda orxideya gullaydi.", 112, "Daraxtlarda chiroyli gulli orxideyalar ko‘p", fig="p113-janubiy-amerika-zonalar"),
        card("Daraxtda yashash", "Yer nam va qorong‘i. Shuning uchun ko‘p hayvon daraxtda yashaydi: maymun, yalqov, hatto qurbaqa.", 112, "ko‘proq daraxtda yashashga moslashgan", figs=["p112-yalqov", "p112-maymunlar"]),
        card("Suv bo‘yida", "Daryo va botqoq yonida tapir, kapibara va eng yirik ilon anakonda yashaydi. Mashhur yirtqich — yaguar.", 112, "botqoqli yerlarda tapirlar, kapibara", figs=["p112-tapir", "p112-yaguar"]),
        card("Savanna", "Bu o‘tloq yer. Yozi yomg‘irli, qishi quruq. Mayda bug‘u, chumolixo‘r va nandu tuyaqushi yashaydi.", 114, "Savannalar hayvonlari — mayda bug‘ular", fig="p113-janubiy-amerika-zonalar"),
    ],
    examples=[
        ex("Yalqov nega daraxtda?", "Yalqov juda sekin yuradi. U qanday omon qoladi?", ["Daraxtda oziq — barg ko‘p.", "Yerdagi yirtqichlardan uzoqroq turadi."], "Daraxtda ham oziq bor, ham xavfsizroq", 112, "ko‘proq daraxtda yashashga moslashgan", fig="p112-yalqov"),
        ex("Selvami yoki savannami?", "Tasvir: baland o‘t, siyrak palma, qishda yomg‘ir yo‘q.", ["Selvada yomg‘ir yil bo‘yi yog‘adi.", "Bu yerda quruq fasl bor."], "Savanna", 112, "savannalaridagi o‘tloq yerlarda palmalar"),
    ],
    qs=[
        ch("Selva nima?", ["Ekvatorial o‘rmon", "Daraxtsiz dasht", "Tog‘ muzligi"], ["Portugalcha «o‘rmon».", "Ekvator yonidagi nam o‘rmon."], 112, "portugalcha — “o‘rmon”"),
        ch("Rasmdagi hayvonning nomi nima?", ["Yalqov", "Tapir", "Yaguar"], ["U shoxga osilib yashaydi.", "Yalqov."], 112, "ko‘proq daraxtda yashashga moslashgan", fig="p112-yalqov"),
        ch("Geveya daraxtidan nima olinadi?", ["Kauchuk", "Paxta moyi", "Shakar"], ["Kauchukdan rezina qilinadi.", "Kauchuk."], 116, "kauchuk beradigan geveya daraxti"),
        ch("Eng yirik bo‘g‘ma ilon qaysi?", ["Anakonda", "Kobra", "Qora ilon"], ["U botqoq va daryoda yashaydi.", "Anakonda."], 112, "eng yirik bo‘g‘ma anakonda iloni"),
        ch("Nandu nima?", ["Tuyaqush", "Maymun", "Baliq"], ["U savannada tez yuguradi.", "Amerika tuyaqushi."], 114, "qushlardan nandu tuyaqushi"),
        ch("Xaritadagi eng katta yashil yer — selva qaysi daryo bo‘yida?", ["Amazonka", "Parana", "Missisipi"], ["U ekvator bo‘ylab oqadi.", "Amazonka."], 118, "Amazoniya o‘rmonlari maydoni qisqardi", fig="p113-janubiy-amerika-zonalar"),
    ])

lesson("Pampa, Patagoniya va And mintaqalari",
    figures=[P("and-mintaqalari", 115, "r1"), P("janubiy-amerika-zonalar", 113, "r1|0,0,0,52"),
             table("andjadval", ["Balandlik, m", "Mintaqa", "Harorat"], [["1 000", "Nam ekvatorial o‘rmon", "24–26 °C"], ["2 000", "Tog‘ o‘rmoni", "15–20 °C"], ["3 000", "Baland tog‘ o‘rmoni", "10–12 °C"], ["4 000", "O‘tloq — paramos", "4–8 °C"], ["5 000–6 000", "Qor va muzlik", "0 °C dan past"]])],
    cards=[
        card("Pampa", "Savannadan janubdagi dasht. Hindularcha «daraxtsiz yer». Tuprog‘i hosildor.", 114, "hindular tilida — “daraxtsiz yer”", fig="p113-janubiy-amerika-zonalar", rule=True),
        card("Tez yuguradiganlar", "Pampa ochiq joy, yashirinib bo‘lmaydi. Shuning uchun bug‘u va nandu tez yuguradi.", 114, "Ochiq pampa uchun tez yuguruvchi hayvonlar"),
        card("Patagoniya", "Materik janubidagi quruq chalacho‘l. Tikanli buta va kam o‘t o‘sadi.", 114, "qattiq tabiatli o‘lkasi Patagoniya deb ataladi", fig="p113-janubiy-amerika-zonalar"),
        card("And — qavat-qavat tabiat", "Yuqoriga chiqqan sari sovuqroq bo‘ladi. Pastda nam o‘rmon, keyin o‘tloq, tepada qor.", 114, "quyidagi balandlik mintaqalari uchraydi", figs=["p115-and-mintaqalari", "andjadval"], rule=True),
        card("Mintaqa qachon ko‘p bo‘ladi?", "Tog‘ baland bo‘lsa va ekvatorga yaqin bo‘lsa, mintaqa ko‘p bo‘ladi.", 114, "ekvatorga yaqin yoki undan uzoqda joylashganligiga", fig="p115-and-mintaqalari"),
        card("And hayvonlari", "Ko‘zoynakli ayiq, shinshilla, yovvoyi lama. Tik qoyalarda yirik qush kondor yashaydi.", 115, "yirik yirtqich qushlardan kondorlar"),
    ],
    examples=[
        ex("Qaysi mintaqa?", "Sayyoh Andda 4 000 m balandlikda. Harorat 6 °C. U qayerda?", ["Jadvalda 4 000 m — paramos.", "Harorati 4–8 °C — mos."], "Baland tog‘ o‘tlog‘ida (paramos)", 114, "Baland tog‘ o‘tloqlari (paramos)", fig="andjadval"),
        ex("Qayerda mintaqa ko‘p?", "Ekvatordagi 6 000 m tog‘ va janubdagi 3 000 m tog‘. Qaysida mintaqa ko‘p?", ["Birinchisi baland.", "U ekvatorga yaqin, pastda issiq o‘rmon bor."], "Ekvatordagi baland tog‘da", 114, "ekvatorga yaqin yoki undan uzoqda joylashganligiga", fig="p115-and-mintaqalari"),
    ],
    qs=[
        ch("Pampa nima?", ["Janubiy Amerika dashti", "Nam o‘rmon", "Tog‘ muzligi"], ["Nomi «daraxtsiz yer» degani.", "Dasht."], 114, "hindular tilida — “daraxtsiz yer”"),
        ch("And tog‘ining eng tepasida nima bor?", ["Qor va muzlik", "Paramos o‘tlog‘i", "Tog‘ o‘rmoni"], ["Tepada harorat 0 °C dan past.", "Qor va muzlik."], 114, "Qor va muzliklar O‘simliksiz", fig="p115-and-mintaqalari"),
        ch("Patagoniya qaysi zona?", ["Chalacho‘l", "Selva", "Savanna"], ["Yog‘in kam, o‘simlik siyrak.", "Chalacho‘l."], 114, "qattiq tabiatli o‘lkasi Patagoniya deb ataladi"),
        ch("Pampa hayvonlari nega tez yuguradi?", ["Ochiq joyda yashirinib bo‘lmaydi", "Havo sovuq", "Daraxt ko‘p"], ["Pampada daraxt yo‘q.", "Qochib qutulish kerak."], 114, "Ochiq pampa uchun tez yuguruvchi hayvonlar"),
        ch("Paramos nima?", ["Baland tog‘ o‘tlog‘i", "Sovuq oqim", "Yirtqich qush"], ["U 4 000 m atrofida.", "O‘tloq."], 114, "Baland tog‘ o‘tloqlari (paramos)", fig="andjadval"),
        ch("Pastdan tepaga to‘g‘ri tartib qaysi?", ["Nam o‘rmon → o‘tloq → muzlik", "O‘tloq → nam o‘rmon → muzlik", "Muzlik → o‘tloq → nam o‘rmon"], ["Pastda issiq va nam.", "Tepada muz."], 115, "ekvatorga yaqin kenglikdagi balandlik mintaqalari", fig="p115-and-mintaqalari"),
    ])

lesson("Janubiy Amerika o‘lkalari",
    figures=[P("janubiy-amerika-olkalar", 117, "r1"), P("braziliya-yassitogligi", 116, "r1" + C2), P("amazonka", 110, "57,94,350,290")],
    cards=[
        card("Ikki katta o‘lka", "Relyefiga ko‘ra: tog‘li G‘arb va tekislikli Sharq.", 116, "tog‘li G‘arb va tekislikli Sharq", fig="p117-janubiy-amerika-olkalar", rule=True),
        card("Tog‘li G‘arb", "Bu — And tog‘lari. Ular Shimoliy, Markaziy va Janubiy Andga bo‘linadi.", 116, "Shimoliy, Markaziy va Janubiy Andga bo‘linadi", fig="p117-janubiy-amerika-olkalar"),
        card("Amazoniya", "Gviana va Braziliya yassitog‘liklari orasidagi issiq, nam pasttekislik. Bu materikning eng katta botqoqli yeri.", 116, "materikning eng katta botqoqlashgan hududidir", fig="p110-amazonka"),
        card("Braziliya yassitog‘ligi", "Qadimgi qattiq jinslardan tuzilgan. Temir, olmos, oltin va uran ko‘p.", 116, "eng qadimgi kristall va metamorfik", fig="p116-braziliya-yassitogligi"),
        card("Braziliya nomi qayerdan?", "Bu yerda pay brazil — qizil daraxt o‘sadi. Davlat nomi shundan kelgan.", 116, "Braziliya nomining kelib chiqishiga sabab"),
    ],
    examples=[
        ex("Qaysi o‘lka?", "Yil bo‘yi +24…+27 °C, daryolar juda zich, ko‘p yarusli o‘rmon.", ["Issiq va nam — ekvator yoni.", "Zich daryolar — pasttekislik."], "Amazoniya", 116, "Amazoniya issiq va nam iqlimli o‘lka", fig="p117-janubiy-amerika-olkalar"),
        ex("O‘simlik nega o‘zgaradi?", "Braziliya yassitog‘ligida okeandan ichkariga yursak, o‘rmon savannaga aylanadi. Nega?", ["Nam havo okeandan keladi.", "Ichkarida yomg‘ir kamayadi."], "Okeandan uzoqlashgan sari namlik kamayadi", 118, "Atlantika okeanidan uzoqlashgan sari", fig="p116-braziliya-yassitogligi"),
    ],
    qs=[
        ch("O‘lkalar nimaga qarab ajratilgan?", ["Relyefiga", "Aholi soniga", "Tiliga"], ["Bir tomoni tog‘, bir tomoni tekislik.", "Relyefiga."], 116, "tog‘li G‘arb va tekislikli Sharq", fig="p117-janubiy-amerika-olkalar"),
        ch("Qaysi biri tekislikli Sharqqa kirmaydi?", ["Markaziy And", "Amazoniya", "Patagoniya", "Gviana yassitog‘ligi"], ["And — tog‘.", "U tog‘li G‘arbda."], 116, "Shimoliy, Markaziy va Janubiy Andga bo‘linadi", fig="p117-janubiy-amerika-olkalar"),
        ch("Braziliya yassitog‘ligi nimaga boy?", ["Temir, olmos, oltin", "Faqat tuz", "Faqat torf"], ["Qadimgi kristall jinslarda ruda ko‘p.", "Temir, olmos, oltin."], 116, "Kristall jinslar orasida temir, olmos"),
        ch("Amazoniya qaysi ikki yassitog‘lik orasida?", ["Gviana va Braziliya", "Dekan va Tibet", "Meksika va Gviana"], ["Xaritaga qarang.", "Shimolida Gviana, janubida Braziliya."], 116, "Gviana va Braziliya yassitog‘liklari oralig‘ida", fig="p117-janubiy-amerika-olkalar"),
        ch("Braziliya nomi nimadan kelgan?", ["Qizil daraxtdan", "Daryodan", "Shoh nomidan"], ["Daraxtning nomi — pay brazil.", "Qizil daraxt."], 116, "Braziliya nomining kelib chiqishiga sabab"),
    ])

lesson("Janubiy Amerika aholisi va bog‘lari",
    figures=[P("jau", 118, "r1"), P("kanayma", 118, "r2"), P("galapagos-toshbaqa", 119, "r1"), P("iguana", 119, "r2"), jam,
             table("irqlar", ["Kimlar chatishgan", "Avlodi"], [["Yevropalik + hindu", "Metis"], ["Yevropalik + negr", "Mulat"], ["Hindu + negr", "Sambo"]])],
    cards=[
        card("Birinchi odamlar", "Hindular 20 ming yil oldin Osiyodan Shimoliy Amerika orqali kelgan. Andda inklar davlati bo‘lgan.", 118, "And tog‘larida qadimgi inklar davlati bo‘lgan", fig="m-janubiy-amerika"),
        card("Hindular sovg‘asi", "Kartoshka, makkajo‘xori va yeryong‘oqni birinchi bo‘lib hindular ekkan. Bugun ularni butun dunyo yeydi.", 118, "birinchi bo‘lib eka boshlaganlar"),
        card("Aralash aholi", "XVI asrdan yevropaliklar, keyin afrikaliklar keldi. Ulardan metis, mulat va sambolar paydo bo‘ldi.", 118, "Hindular bilan negrlar chatishmasi sambo", fig="irqlar", rule=True),
        card("Qayerda yashaydi?", "429 mln aholining ko‘pi okean sohilida. O‘rmon ichida deyarli hech kim yashamaydi.", 118, "asosan okean sohillarida yashaydi", fig="m-janubiy-amerika"),
        card("O‘rmon qisqaryapti", "Daraxt kesilib, o‘rniga ekin ekilyapti. Shuning uchun milliy bog‘lar ochilgan. Ular 200 ga yaqin.", 118, "Ularning soni 200 ga yaqin", figs=["p118-jau", "p118-kanayma"]),
        card("Galapagos", "Ispancha «toshbaqa». Bu orollarda ulkan toshbaqa, iguana, hatto pingvin ham bor.", 119, "Orollarda noyob hayvonlar — yirik toshbaqalar", figs=["p119-galapagos-toshbaqa", "p119-iguana"]),
    ],
    examples=[
        ex("Zichlikni toping", "Aholisi 429 mln, maydoni 17,8 mln km². 1 km² ga necha kishi to‘g‘ri keladi?", ["429 : 17,8 ≈ 24."], "Taxminan 24 kishi", 118, "429 mln aholi yashaydi"),
        ex("Nega sohilda?", "Nega ko‘pchilik okean bo‘yida yashaydi?", ["Ko‘chib kelganlar kemadan shu yerga tushgan.", "Bu yer yashash uchun qulay."], "Tarixi va qulay tabiati uchun", 118, "asosan okean sohillarida yashaydi", fig="m-janubiy-amerika"),
    ],
    qs=[
        ch("Metis kim?", ["Yevropalik va hindu avlodi", "Hindu va negr avlodi", "Yevropalik va negr avlodi"], ["Hindu va negr — sambo, yevropalik va negr — mulat.", "Metis — yevropalik va hindu."], 118, "Yevropaliklar bilan hindularning chatishishidan", fig="irqlar"),
        ch("Braziliyada qaysi tilda gaplashadilar?", ["Portugal", "Ispan", "Ingliz"], ["Ko‘p davlatda ispan tili.", "Braziliyada — portugal tili."], 118, "braziliyaliklar portugal tilida so‘zlashadilar"),
        ch("Inklar qayerda yashagan?", ["And tog‘larida", "Pampada", "Olovli Yerda"], ["Ular saroy, yo‘l va kanallar qurgan.", "And tog‘larida."], 118, "And tog‘larida qadimgi inklar davlati bo‘lgan"),
        ch("Kartoshkaning vatani qayer?", ["Janubiy Amerika", "Yevropa", "Avstraliya"], ["Uni birinchi hindular ekkan.", "Janubiy Amerika."], 118, "birinchi bo‘lib eka boshlaganlar"),
        ch("Galapagos so‘zi nimani bildiradi?", ["Toshbaqa", "Vulqon", "Pingvin"], ["Orolda ulkan toshbaqalar bor.", "Toshbaqa."], 119, "Bu orollarda ulkan toshbaqa", fig="p119-galapagos-toshbaqa"),
        ch("Amazoniya o‘rmoni nega qisqaryapti?", ["Ekinzor uchun kesilyapti", "Muz bosyapti", "Dengiz tagida qolyapti"], ["O‘rmon o‘rnida plantatsiya qilinadi.", "Daraxt kesilishi sabab."], 118, "Amazoniya o‘rmonlari maydoni qisqardi", fig="p118-jau"),
    ])

lesson("Shimoliy Amerika: o‘rni va kashf etilishi",
    figures=[sham, P("shimoliy-amerika-organilishi", 121, "r1"), P("kabot", 120, "r1|0,0,0,24"), P("gudzon", 120, "r2|0,0,0,24"), P("makenzi", 120, "r3|0,0,0,18"), P("bering", 120, "r4|0,0,0,24")],
    cards=[
        card("Uchinchi materik", "Maydoni 24,2 mln km². U shimolda keng, janubda tor. Uch okean suvi yuvib turadi.", 120, "maydonining kattaligiga ko‘ra sayyoramizda uchinchi materik", fig="m-shimoliy-amerika", rule=True),
        card("Qo‘shnilari", "Yevrosiyodan Bering bo‘g‘izi ajratadi, eni 85 km. Janubiy Amerikaga Panama bo‘yni ulaydi, eng tor joyi 48 km.", 120, "Yevrosiyodan Bering bo‘g‘izi", fig="m-shimoliy-amerika", rule=True),
        card("Rekordlar", "Eng katta orol — Grenlandiya, 2,2 mln km². Eng baland suv ko‘tarilishi — Fandi qo‘ltig‘ida, 18 m.", 120, "dunyodagi eng katta oroli bor materik", fig="m-shimoliy-amerika"),
        card("Birinchi yevropaliklar", "X asr oxirida normanlar Grenlandiyaga keldi. XV asrda Jon Kabot Nyufaundlend va Labradorni ochdi.", 120, "Jon Kabot Nyufaundlend orolini", fig="p120-kabot"),
        card("Gudzon va Makenzi", "Gudzon sharqiy, Makenzi shimoliy qismini o‘rgandi. Qo‘ltiq va daryo ularning nomi bilan ataladi.", 120, "Gudzon XVII asrda va A", figs=["p120-gudzon", "p120-makenzi", "p121-shimoliy-amerika-organilishi"]),
        card("Alyaska sotilgan", "Bering va Chirikov Alyaska qirg‘og‘ini o‘rgandi. Rossiya Alyaskani 1867-yilda AQSHga sotdi.", 120, "yilda AQSHga sotib yuborilgan", fig="p120-bering"),
    ],
    examples=[
        ex("Osiyoga yaqinmi?", "Bering bo‘g‘izi 85 km. 17 km/soat tezlikda suzgan kema uni necha soatda o‘tadi?", ["85 : 17 = 5."], "5 soat", 120, "bo‘g‘izi (kengligi 85 km)", fig="m-shimoliy-amerika"),
        ex("Nomini kim qoldirgan?", "Shimolda katta Gudzon qo‘ltig‘i bor. Nomi qayerdan?", ["Bu yerda ingliz dengizchisi suzgan.", "Uning ismi — Genri Gudzon."], "Genri Gudzondan", 120, "Gudzon XVII asrda va A", fig="p121-shimoliy-amerika-organilishi"),
    ],
    qs=[
        ch("Shimoliy Amerikani Yevrosiyodan nima ajratadi?", ["Bering bo‘g‘izi", "Panama bo‘yni", "Magellan bo‘g‘izi"], ["Panama — janubda.", "Bering bo‘g‘izi."], 120, "Yevrosiyodan Bering bo‘g‘izi", fig="m-shimoliy-amerika"),
        ch("Eng katta orol qaysi?", ["Grenlandiya", "Kuba", "Madagaskar"], ["Maydoni 2,2 mln km².", "Grenlandiya."], 120, "dunyodagi eng katta oroli bor materik", fig="m-shimoliy-amerika"),
        ch("Materikni nechta okean yuvib turadi?", ["3 ta", "2 ta", "4 ta"], ["Tinch, Atlantika, Shimoliy Muz.", "3 ta."], 120, "3 ta okean suvlari yuvib turadi", fig="m-shimoliy-amerika"),
        ch("Alyaska 1867-yilda kimga sotilgan?", ["AQSHga", "Kanadaga", "Angliyaga"], ["Avval u Rossiyaniki edi.", "AQSHga."], 120, "yilda AQSHga sotib yuborilgan"),
        ch("Nyufaundlend orolini kim ochgan?", ["Jon Kabot", "Vitus Bering", "Kolumb"], ["Bering — Alyaska tomonda.", "Jon Kabot."], 120, "Jon Kabot Nyufaundlend orolini", fig="p120-kabot"),
        num("Shimoliy Amerika 24,2, Janubiy Amerika 17,8 mln km². Farqi necha mln km²?", "6.4", ["24,2 − 17,8.", "6,4."], 120, "uning maydoni 24,2 mln km²", unit="mln km²", variant=True),
    ])

lesson("Shimoliy Amerika relyefi va boyliklari",
    figures=[st, P("denali", 123, "r1"), P("ajal-vodiysi", 123, "r2"), P("kolorado-kanyoni-1", 123, "r3"), P("kolorado-kanyoni-2", 123, "r4")],
    cards=[
        card("Uch qism", "G‘arbda baland Kordilyera, o‘rtada tekisliklar, sharqda past Appalachi tog‘lari.", 123, "Materik sharqida baland bo‘lmagan Appalachi", fig="p122-shimoliy-amerika-tabiiy", rule=True),
        card("Tekislik nega ko‘p?", "Materikning ko‘p qismi qadimgi platformada. Buyuk va Markaziy tekisliklar shu yerda.", 123, "tekislik qismi qadimgi platformaga mos keladi", fig="p122-shimoliy-amerika-tabiiy"),
        card("Appalachi", "Bu eski tog‘, juda yemirilgan. Shuning uchun past: eng baland joyi 2 037 m. Yonida Mamont g‘ori bor, 500 km.", 123, "Bu tog‘lar juda yemirilgan", fig="p122-shimoliy-amerika-tabiiy"),
        card("Kordilyera", "Yosh va baland. Cho‘qqisi — Denali, 6 194 m. Eng past joy — Ajal vodiysi, −86 m, u ham shu tog‘lar orasida.", 123, "eng past nuqtasi Ajal vodiysi", figs=["p123-denali", "p123-ajal-vodiysi"]),
        card("Kanyon", "Daryo tog‘ni kesib, tor va chuqur vodiy hosil qiladi. Kolorado kanyoni 2 km ga yaqin chuqur.", 123, "bunday tor vodiylar kanyonlar deyiladi", figs=["p123-kolorado-kanyoni-1", "p123-kolorado-kanyoni-2"], rule=True),
        card("Boyliklar", "Shimoliy tekislikda temir va nikel. Janubiy tekislikda neft, gaz, ko‘mir. Kordilyerada oltin va uran.", 123, "tekisliklarning shimoliy qismi metall rudalari", fig="p122-shimoliy-amerika-tabiiy"),
    ],
    examples=[
        ex("Balandlik farqi", "Denali 6 194 m, Ajal vodiysi −86 m. Farqi qancha?", ["6 194 − (−86).", "6 194 + 86 = 6 280."], "6 280 m", 123, "eng past nuqtasi Ajal vodiysi", fig="p123-denali"),
        ex("Qaysi tog‘ yosh?", "Appalachi past, Kordilyera baland. Qaysi biri eski?", ["Eski tog‘ uzoq vaqt yemiriladi.", "Yemirilgan tog‘ past bo‘ladi."], "Appalachi eski", 123, "Bu tog‘lar juda yemirilgan", fig="p122-shimoliy-amerika-tabiiy"),
    ],
    qs=[
        ch("Kordilyera qayerda?", ["G‘arbda", "Sharqda", "Markazda"], ["Xaritada Tinch okean bo‘ylab.", "G‘arbda."], 123, "Materikning g‘arbida meridional cho‘zilgan", fig="p122-shimoliy-amerika-tabiiy"),
        ch("Nega Kordilyerada zilzila ko‘p?", ["Tinch okean «olovli halqasi»da", "Qadimgi platformada", "Muz bosgan"], ["Halqa — plitalar chegarasi.", "Zilzila va vulqon shu yerda."], 123, "Materikning tog‘li qismi Tinch okean"),
        ch("Materikning eng baland cho‘qqisi?", ["Denali", "Akonkagua", "Mitchell"], ["Akonkagua — Janubiy Amerikada.", "Denali, 6 194 m."], 123, "materikning eng baland cho‘qqisi — Denali", fig="p123-denali"),
        ch("Kanyon nima?", ["Daryo kesgan tor chuqur vodiy", "Baland cho‘qqi", "Muzlik ko‘li"], ["Suv jinsni asta kesadi.", "Tor chuqur vodiy."], 123, "bunday tor vodiylar kanyonlar deyiladi", fig="p123-kolorado-kanyoni-1"),
        ch("Eng uzun g‘or qaysi?", ["Mamont g‘ori", "Ajal vodiysi", "Fandi"], ["Uzunligi 500 km.", "Appalachi yonidagi Mamont g‘ori."], 123, "uzun (500 km) Mamont g‘ori bor"),
        ch("Neft qaysi jinslarda bor?", ["Cho‘kindi jinslarda", "Granitda", "Muzda"], ["Tekislikda cho‘kindi jins qalin.", "Neft shu qatlamda."], 123, "cho‘kindi jinslari orasida neft"),
    ])

lesson("Shimoliy Amerika iqlimi",
    figures=[P("shimoliy-amerika-iqlim", 125, "r1"), st,
             table("iqlim2", ["Mintaqa", "Belgisi"], [["Arktika", "Yil bo‘yi sovuq, qishda qutb tuni"], ["Subarktika", "Yanvar −25…−30 °C, iyul +5…+7 °C"], ["Mo‘tadil", "Qishi qorli, yozi iliq; eng katta mintaqa"], ["Subtropik", "Yozi issiq, qishi iliq"], ["Tropik", "Yil bo‘yi issiq"], ["Subekvatorial", "+25 °C, 1 500–2 000 mm yog‘in"]])],
    cards=[
        card("Deyarli hamma iqlim bor", "Materik shimoldan janubga juda cho‘zilgan. Ekvatorial iqlimdan boshqa hammasi bor.", 124, "Materikda ekvatorial iqlim mintaqasidan boshqa", figs=["p125-shimoliy-amerika-iqlim", "iqlim2"], rule=True),
        card("Tog‘ — to‘siq", "Kordilyera okeandan kelgan nam havoni to‘sadi. Sohilga ko‘p yomg‘ir yog‘adi, ichkari quruq qoladi.", 124, "dengiz havosi yo‘lida to‘siq bo‘ladi", fig="p125-shimoliy-amerika-iqlim"),
        card("Shimol ochiq", "Shimolda ko‘ndalang tog‘ yo‘q. Arktika sovug‘i Meksika qo‘ltig‘igacha yetib boradi.", 124, "Meksika qo‘ltig‘ichaga hech qanday to‘siqqa", fig="p122-shimoliy-amerika-tabiiy", rule=True),
        card("Kuchli dovullar", "Sovuq va issiq havo tekislikda to‘qnashadi. Bosim farqidan kuchli dovul boshlanadi.", 124, "dovullarning esishiga sabab bo‘ladi"),
        card("Qor sovuqni oshiradi", "Qishda yer qor bilan qoplanadi. Oq qor quyosh nurini qaytaradi va havo yanada soviydi.", 124, "Quyosh nuri bir qismining qor sirtidan qaytib"),
    ],
    examples=[
        ex("Dovul nega ko‘p?", "Nega aynan markaziy tekislikda dovul ko‘p bo‘ladi?", ["Shimoldan sovuq havo to‘siqsiz keladi.", "Janubdan issiq havo keladi.", "Ular tekislikda uchrashadi."], "Sovuq va issiq havo to‘qnashgani uchun", 124, "dovullarning esishiga sabab bo‘ladi", fig="p125-shimoliy-amerika-iqlim"),
        ex("Qaysi mintaqa?", "Yanvarda −28 °C, iyulda +6 °C. Bu qaysi mintaqa?", ["Jadvalga qaraymiz.", "Yanvar −25…−30, iyul +5…+7."], "Subarktika", 124, "Yanvarning o‘rtacha harorati –25 °C", fig="iqlim2"),
    ],
    qs=[
        ch("Shimoliy Amerikada qaysi iqlim yo‘q?", ["Ekvatorial", "Arktika", "Tropik"], ["Materik ekvatorga yetmaydi.", "Ekvatorial iqlim yo‘q."], 124, "Materikda ekvatorial iqlim mintaqasidan boshqa"),
        ch("Sovuq havo nega janubgacha yetadi?", ["Shimolda ko‘ndalang tog‘ yo‘q", "Okean iliq", "Yer past"], ["Tog‘lar shimoldan janubga cho‘zilgan.", "Yo‘lni to‘sadigan tog‘ yo‘q."], 124, "Shimolda tog‘ tizmalarining mavjud emasligi", fig="p122-shimoliy-amerika-tabiiy"),
        ch("Kordilyeraning g‘arbiy yonbag‘rida yomg‘ir nega ko‘p?", ["Nam havo tog‘ga urilib ko‘tariladi", "U yer cho‘l", "Shamol yo‘q"], ["Havo ko‘tarilib soviydi.", "Bulut va yomg‘ir hosil bo‘ladi."], 124, "Bu havo yuqoriga ko‘tarilib soviydi"),
        ch("Eng katta maydonni qaysi mintaqa egallaydi?", ["Mo‘tadil", "Tropik", "Subekvatorial"], ["U 40° va 60° kenglik orasida.", "Mo‘tadil."], 124, "katta qismi mo‘tadil iqlim mintaqasida", fig="p125-shimoliy-amerika-iqlim"),
        ch("Qor havoni nega sovitadi?", ["Quyosh nurini qaytaradi", "Nurni yutadi", "Shamolni to‘sadi"], ["Oq sirt nurni qaytaradi.", "Yer isimaydi."], 124, "Quyosh nuri bir qismining qor sirtidan qaytib"),
    ])

lesson("Missisipi, Buyuk ko‘llar, Niagara",
    figures=[P("shimoliy-amerika-havzalar", 127, "r1"), P("buyuk-kollar", 126, "r1"), P("buyuk-kollar-kosmos", 126, "r2" + C), P("niagara", 126, "r3" + C), P("daryo", 128, "0,366,595,842")],
    cards=[
        card("To‘rt havza", "Daryolar Atlantika, Tinch va Shimoliy Muz okeaniga hamda berk havzaga oqadi.", 126, "Shimoliy Muz okeanlari va berk havzaga", fig="p127-shimoliy-amerika-havzalar", rule=True),
        card("Missisipi", "Nomi hindularcha «katta daryo». Missuri bilan 6 420 km. Meksika qo‘ltig‘iga quyiladi.", 126, "Meksika qo‘ltig‘iga quyiladi", fig="p127-shimoliy-amerika-havzalar"),
        card("Makkenzi", "Shimolda oqadi, qor suvidan to‘yinadi. Yilning ko‘p qismida muzlab yotadi.", 126, "Yilning ko‘p qismida daryo muzlab yotadi", fig="p128-daryo"),
        card("G‘arbdagi daryolar", "Yukon, Kolumbiya va Kolorado tog‘dan tushadi. Shuning uchun ular tez oqadi.", 126, "qisqa, lekin tezoqar daryolar", fig="p127-shimoliy-amerika-havzalar"),
        card("Buyuk ko‘llar", "Beshta: Yuqori, Guron, Michigan, Eri, Ontario. Ular bir-biriga tutash.", 126, "Yuqori, Guron, Michigan, Eri, Ontario kiradi", figs=["p126-buyuk-kollar", "p126-buyuk-kollar-kosmos"], rule=True),
        card("Niagara", "Eri va Ontario orasida, balandligi 48 m. Suv ohaktoshni yemirgani uchun sharshara sekin orqaga chekinyapti.", 128, "Sharshara sekin-asta Eri ko‘li tomon chekinib", fig="p126-niagara"),
    ],
    examples=[
        ex("Delta o‘sishi", "Missisipi deltasi yiliga 100 m o‘sadi. 1 km o‘sishi uchun necha yil kerak?", ["1 km = 1 000 m.", "1 000 : 100 = 10."], "10 yil", 126, "tomon 100 m o‘sib boradi"),
        ex("Nega Niagara siljiydi?", "Niagara nega Eri ko‘li tomon chekinyapti?", ["Suv kuchli uriladi.", "Tagidagi ohaktosh yemiriladi va qulaydi."], "Suv ohaktoshni yemirgani uchun", 128, "Chunki suv ohaktosh qatlamlarni", fig="p126-niagara"),
    ],
    qs=[
        ch("Missisipi qayerga quyiladi?", ["Meksika qo‘ltig‘iga", "Gudzon qo‘ltig‘iga", "Tinch okeanga"], ["U janubga oqadi.", "Meksika qo‘ltig‘i."], 126, "Meksika qo‘ltig‘iga quyiladi", fig="p127-shimoliy-amerika-havzalar"),
        ch("Niagara qaysi ko‘llar orasida?", ["Eri va Ontario", "Yuqori va Guron", "Michigan va Vinnipeg"], ["Suv Eridan Ontarioga tushadi.", "Eri va Ontario."], 126, "Eri va Ontario ko‘llari oralig‘ida", fig="p126-niagara"),
        ch("Qaysi biri Buyuk ko‘llarga kirmaydi?", ["Vinnipeg", "Eri", "Guron", "Michigan"], ["Beshta: Yuqori, Guron, Michigan, Eri, Ontario.", "Vinnipeg alohida ko‘l."], 126, "Yuqori, Guron, Michigan, Eri, Ontario kiradi", fig="p126-buyuk-kollar"),
        ch("Makkenzi qaysi okeanga quyiladi?", ["Shimoliy Muz", "Tinch", "Atlantika"], ["U shimolga oqadi.", "Shimoliy Muz okeani."], 126, "Makkenzi Shimoliy Muz okeaniga quyiluvchi", fig="p127-shimoliy-amerika-havzalar"),
        ch("G‘arbdagi daryolar nega qisqa?", ["Tog‘ okeanga yaqin", "Yomg‘ir yo‘q", "Muzlab qolgan"], ["Kordilyera Tinch okean yonida.", "Suv tez okeanga yetadi."], 126, "qisqa, lekin tezoqar daryolar", fig="p127-shimoliy-amerika-havzalar"),
        ch("Eng uzun tog‘-vodiy muzligi qayerda?", ["Alyaskada", "Floridada", "Kubada"], ["Uzunligi 145 km.", "Alyaskada, Habbard muzligi."], 128, "eng uzun tog‘-vodiy muzligidir"),
    ])

lesson("Tundra va tayga",
    figures=[P("shimoliy-amerika-zonalar", 130, "r1|0,0,0,68"), P("qoyhokiz", 129, "r1" + C), P("tundra", 131, "0,328,595,842")],
    cards=[
        card("Zonalar qanday joylashgan?", "Shimolda zonalar g‘arbdan sharqqa cho‘zilgan. Markaz va janubda esa shimoldan janubga. Sababi — relyef va iqlim.", 129, "Bunga materik relyefi va iqlimi sabab", fig="p130-shimoliy-amerika-zonalar", rule=True),
        card("Arktika cho‘li", "Grenlandiya va Kanada orollarida. Qishda −35 °C dan sovuq. Faqat mox va lishaynik o‘sadi.", 129, "Qishi juda sovuq (–35 °C dan past)", fig="p130-shimoliy-amerika-zonalar"),
        card("Qo‘yho‘kiz", "Qalin junli hayvon, faqat shu sovuq zonada yashaydi. Oq ayiq va morj ham bor.", 129, "faqat shu zonada yashaydi", fig="p129-qoyhokiz"),
        card("Tundra", "Yer tagi ko‘p yillik muz. Shuning uchun katta daraxt yo‘q: mox, pakana tol va qayin o‘sadi. Bug‘u karibu yashaydi.", 129, "ko‘p yillik muzloqlar sharoitida", fig="p131-tundra", rule=True),
        card("Tayga", "Igna bargli o‘rmon: qarag‘ay, tilog‘och, pixta. Ayiq, silovsin, suvsar va los yashaydi.", 129, "igna bargli o‘rmonlarni hosil qiladi", fig="p130-shimoliy-amerika-zonalar"),
    ],
    examples=[
        ex("Tundrada nega daraxt past?", "Tundrada qayin tizzagacha bo‘ladi. Nega?", ["Yer tagi muzlagan, ildiz chuqur ketolmaydi.", "Yoz qisqa va salqin."], "Muzloq yer va qisqa yoz sababli", 129, "ko‘p yillik muzloqlar sharoitida", fig="p131-tundra"),
        ex("Shimoldan janubga", "Tayga, Arktika cho‘li, tundra. Shimoldan boshlab joylang.", ["Eng sovug‘i — Arktika cho‘li.", "Daraxt taygada boshlanadi."], "Arktika cho‘li → tundra → tayga", 129, "Undan keyin tayga zonasi keladi", fig="p130-shimoliy-amerika-zonalar"),
    ],
    qs=[
        ch("Rasmdagi qalin junli hayvon qaysi?", ["Qo‘yho‘kiz", "Bizon", "Los"], ["U Arktika cho‘lida yashaydi.", "Qo‘yho‘kiz."], 129, "faqat shu zonada yashaydi", fig="p129-qoyhokiz"),
        ch("Taygada qanday o‘rmon bor?", ["Igna bargli", "Keng bargli", "Doimiy yashil nam o‘rmon"], ["Qarag‘ay va pixta bargi — igna.", "Igna bargli."], 129, "igna bargli o‘rmonlarni hosil qiladi"),
        ch("Karibu nima?", ["Shimol bug‘usi", "Oq tulki", "Qush"], ["Tundrada yashaydi.", "Shimol bug‘usi."], 129, "shimol bug‘usi, oq tulki"),
        ch("Arktika cho‘lida nima o‘sadi?", ["Mox va lishaynik", "Palma", "Eman"], ["Yozi ham +5 °C dan past.", "Faqat mox va lishaynik."], 129, "mox va lishayniklardan iborat siyrak"),
        ch("Tundra va tayga orasida nima bor?", ["O‘rmon-tundra", "Savanna", "Cho‘l"], ["Bu yerda daraxt siyrak.", "O‘rmon-tundra — oraliq zona."], 129, "siyrak o‘rmonlar — o‘rmon-tundra zonasi", fig="p130-shimoliy-amerika-zonalar"),
    ])

lesson("Preriya, sekvoyya va janubiy zonalar",
    figures=[P("shimoliy-amerika-zonalar", 130, "r1|0,0,0,68"), P("preriya-1", 129, "r2"), P("preriya-2", 129, "r3" + C), P("sekvoyya", 137, "0,292,595,842"),
             table("zonajad", ["Zona", "O‘simligi", "Hayvoni"], [["Dasht (preriya)", "Chalov, betaga", "Bizon, skuns"], ["Cho‘l", "Kaktus, shuvoq, yukka", "Ilon, kemiruvchi"], ["Nam janubiy o‘rmon", "Eman, palma, kiparis", "Alligator"], ["Tog‘", "Qarag‘ay, kedr", "Puma, tog‘ qo‘yi"]])],
    cards=[
        card("Aralash va keng bargli o‘rmon", "Taygadan janubda qarag‘ay bilan birga zarang, eman, kashtan o‘sadi. Tuprog‘i kulrang va qo‘ng‘ir.", 129, "Aralash va keng bargli o‘rmonlarning kulrang", fig="p130-shimoliy-amerika-zonalar"),
        card("Sekvoyya", "Tinch okean sohilidagi ulkan daraxt. Bo‘yi 100 m dan, tanasi 9 m dan oshishi mumkin. Rasmda mashina uning ichidan o‘tyapti.", 129, "tanasining diametri 9 m gacha yetadigan sekvoyya", fig="p137-sekvoyya"),
        card("Preriya", "Shimoliy Amerika dashti preriya deyiladi. Qora tuproqda baland o‘t o‘sadi, bizon yashaydi.", 129, "dashtlari preriyalar deb ataladi", figs=["p129-preriya-1", "p129-preriya-2"], rule=True),
        card("Cho‘l", "Yomg‘ir kam. Kaktusning bo‘yi 4–9 m. Qora ilon va kemiruvchilar yashaydi.", 129, "kaktus (bo‘yi 4–9 m)", fig="zonajad"),
        card("Janub va tog‘lar", "Janubda issiq nam o‘rmon, u yerda alligator bor. Tog‘larda puma, tog‘ qo‘yi va kondor yashaydi.", 131, "Hayvonlardan alligator", fig="zonajad"),
    ],
    examples=[
        ex("Uy bilan solishtiring", "Sekvoyya 100 m, bir qavat 3 m. U necha qavatli uydek?", ["100 : 3 ≈ 33."], "Taxminan 33 qavatli uydek", 129, "balandligi 100 m dan oshadigan", fig="p137-sekvoyya"),
        ex("Qaysi zona?", "Daraxt yo‘q, o‘t beligacha, poda bo‘lib bizon yuribdi.", ["Daraxt yo‘q — dasht.", "Bizon — Amerika dashti hayvoni."], "Preriya", 129, "Asosiy hayvonlari bizon", fig="p129-preriya-1"),
    ],
    qs=[
        ch("Preriya nima?", ["Shimoliy Amerika dashti", "Nam o‘rmon", "Muzlik"], ["Janubiy Amerikada — pampa.", "Shimoliyda — preriya."], 129, "dashtlari preriyalar deb ataladi", fig="p129-preriya-2"),
        ch("Sekvoyya qayerda o‘sadi?", ["Tinch okean sohilida", "Grenlandiyada", "Floridada"], ["Sohil nam va iliq.", "Tinch okean sohilida."], 129, "Tinch okean sohillarida balandligi", fig="p137-sekvoyya"),
        ch("Preriyaning mashhur hayvoni?", ["Bizon", "Oq ayiq", "Alligator"], ["U o‘t yeydi.", "Bizon."], 129, "Asosiy hayvonlari bizon", fig="zonajad"),
        ch("Alligator qaysi zonada yashaydi?", ["Janubdagi nam o‘rmonda", "Taygada", "Tundrada"], ["Unga issiq va suv kerak.", "Janubiy nam o‘rmonda."], 131, "Hayvonlardan alligator", fig="zonajad"),
        ch("Kaktus nega cho‘lda yashay oladi?", ["Tanasida suv saqlaydi", "Ildizi yo‘q", "Suv kerak emas"], ["Cho‘lda yomg‘ir kam.", "Suvni tanasida yig‘adi."], 129, "kaktus (bo‘yi 4–9 m)"),
        ch("Qaysi juftlik to‘g‘ri?", ["Pampa — Janubiy Amerika dashti", "Preriya — Afrika cho‘li", "Selva — Kanada o‘rmoni"], ["Preriya — Shimoliy Amerika dashti, selva — Amazonka o‘rmoni.", "Pampa — to‘g‘ri."], 114, "hindular tilida — “daraxtsiz yer”"),
    ])

lesson("Shimoliy Amerika o‘lkalari",
    figures=[P("shimoliy-amerika-olkalar", 135, "r1|0,0,0,78"), P("kordilyera-1", 134, "r1"), P("kordilyera-2", 134, "r2"), P("kolorado-1", 134, "r3"), P("kolorado-2", 134, "r4"), P("ajal-vodiysi", 123, "r2")],
    cards=[
        card("To‘rt o‘lka", "Arktika orollari, Sharq, Kordilyera tog‘lari va Markaziy Amerika.", 134, "orollari, Sharq, Kordilyera tog‘lari, Markaziy Amerika", fig="p135-shimoliy-amerika-olkalar", rule=True),
        card("Arktika orollari", "Grenlandiya va Kanada orollari. Qahraton sovuq, yashash qiyin.", 134, "tabiiy sharoitining noqulayligi", fig="p135-shimoliy-amerika-olkalar"),
        card("Sharq", "Asosan tekislik. Shuning uchun tabiat zonalari aniq ko‘rinadi. Appalachi ham shu yerda.", 134, "geografik zonalarning yaqqol aks etganligidir", fig="p135-shimoliy-amerika-olkalar"),
        card("Alyaska va Kanada Kordilyerasi", "Bir necha qator baland tog‘. Zilzila va vulqon ko‘p. Oltin, neft va ko‘mir qazib olinadi.", 134, "Alyaska yarimorolida va Aleut orollarida kuchli", figs=["p134-kordilyera-1", "p134-kordilyera-2"]),
        card("Katta Havza va Kolorado", "Quruq cho‘l va chalacho‘l. Eng issiq joyi — Ajal vodiysi.", 136, "Shimoliy Amerikaning eng issiq", figs=["p134-kolorado-1", "p134-kolorado-2", "p123-ajal-vodiysi"]),
        card("Markaziy Amerika", "Yukatan, Panama tomondagi tor bo‘yin, Kuba, Gaiti, Yamayka. Iqlimi tropik.", 136, "Markaziy Amerika bo‘yni, Gaiti, Yamayka, Kuba", fig="p135-shimoliy-amerika-olkalar"),
    ],
    examples=[
        ex("Ajal vodiysi nega quruq?", "U tog‘lar orasidagi botiq. Nega yomg‘ir yog‘maydi?", ["Okean namini tog‘lar to‘sadi.", "Botiqda havo qizib ketadi."], "Atrofidagi tog‘lar namni o‘tkazmaydi", 136, "Tog‘lar orasida suvsiz cho‘ldan iborat", fig="p123-ajal-vodiysi"),
        ex("Qaysi o‘lka?", "Kuba oroli qaysi o‘lkaga kiradi?", ["U Karib dengizida, tropikda.", "Xaritada janubiy rangda."], "Markaziy Amerika", 136, "Markaziy Amerika bo‘yni, Gaiti, Yamayka, Kuba", fig="p135-shimoliy-amerika-olkalar"),
    ],
    qs=[
        ch("Grenlandiya qaysi o‘lkada?", ["Arktika orollari", "Sharq", "Markaziy Amerika"], ["U eng shimolda.", "Arktika orollari."], 134, "Grenlandiya, Kanada-Arktika arxipelagini", fig="p135-shimoliy-amerika-olkalar"),
        ch("Sharq o‘lkasida zonalar nega aniq?", ["Yer tekis", "Tog‘ baland", "Orol ko‘p"], ["Tog‘ zonalarni buzadi.", "Tekislikda ular aniq ko‘rinadi."], 134, "geografik zonalarning yaqqol aks etganligidir"),
        ch("Eng issiq va quruq joy qaysi?", ["Ajal vodiysi", "Alyaska", "Labrador"], ["U −86 m botiqda.", "Ajal vodiysi."], 136, "Shimoliy Amerikaning eng issiq", fig="p123-ajal-vodiysi"),
        ch("Aleut orollarida nima ko‘p?", ["Vulqon va zilzila", "Cho‘l", "Nam ekvatorial o‘rmon"], ["Ular «olovli halqa»da.", "Vulqon va zilzila."], 134, "Alyaska yarimorolida va Aleut orollarida kuchli"),
        ch("Alyaskaning g‘arbida o‘rmon nega qalin?", ["Dengiz havosi ko‘p yomg‘ir keltiradi", "Yer cho‘l", "Odam ko‘p"], ["Bu yerda dengiz iqlimi.", "Yog‘in ko‘p."], 134, "Shu sababli ignabargli qalin o‘rmonlar", fig="p134-kordilyera-2"),
    ])

lesson("Shimoliy Amerika aholisi va bog‘lari",
    figures=[P("yelloustoun", 136, "r1"), P("vud-buffalo", 136, "r2"), sham, P("sekvoyya", 137, "0,292,595,842")],
    cards=[
        card("Tubjoy xalqlar", "Hindular, eskimoslar va aleutlar. Ular 25–30 ming yil oldin Osiyodan Bering bo‘g‘izi orqali kelgan.", 136, "Yevrosiyodan Bering bo‘g‘izi orqali kelgan", fig="m-shimoliy-amerika", rule=True),
        card("Ko‘chib kelganlar", "Kolumbdan keyin yevropaliklar keldi. AQSH va Kanadada ko‘pchilik inglizcha, Kanadaning bir qismi fransuzcha gapiradi.", 136, "fransuz tilida gaplashadi", fig="m-shimoliy-amerika"),
        card("Kim ko‘p?", "Meksika va Markaziy Amerikada metis va mulatlar ko‘pchilik. Materikda 590 mln kishi yashaydi.", 136, "mulatlar va metislar ko‘pchilikni tashkil etadi", fig="m-shimoliy-amerika"),
        card("Qayer zich?", "Janub va sharqda aholi ko‘p: tuproq unumdor, iqlim iliq. Tundra, tayga va quruq tog‘da kam.", 136, "Materikning janubi va sharqida aholi zichligi katta", fig="m-shimoliy-amerika", rule=True),
        card("Yelloustoun", "Materikdagi birinchi milliy bog‘, 1872-yil. Bu yerda issiq suv otiladi — geyzer.", 136, "Materikdagi birinchi milliy bog‘", fig="p136-yelloustoun"),
        card("Boshqa bog‘lar", "Vud Buffalo, Katta Kanyon, Sekvoyya, Mamont, Yosemit. Qo‘riqlanadigan yer maydoni dunyoda birinchi o‘rinda.", 136, "Vud Buffalo milliy bog‘i, Yelloustoun", figs=["p136-vud-buffalo", "p137-sekvoyya"]),
    ],
    examples=[
        ex("Zichlikni solishtiring", "590 mln kishi, 24,2 mln km². 1 km² ga necha kishi?", ["590 : 24,2 ≈ 24."], "Taxminan 24 kishi", 136, "590 mln kishi (Markaziy Amerika bilan birga)", fig="m-shimoliy-amerika"),
        ex("Odamlar qayerdan o‘tgan?", "Osiyodan Amerikaga dengiz orqali qanday o‘tishgan?", ["Muzlik davrida suv sathi past bo‘lgan.", "Bering bo‘g‘izi o‘rni quruqlik edi."], "Bering bo‘g‘izi o‘rnidan", 136, "Yevrosiyodan Bering bo‘g‘izi orqali kelgan", fig="m-shimoliy-amerika"),
    ],
    qs=[
        ch("Tubjoy xalq qaysi?", ["Eskimoslar", "Inglizlar", "Fransuzlar"], ["Ingliz va fransuzlar Yevropadan kelgan.", "Eskimoslar — tubjoy."], 136, "hindular, eskimoslar va aleutlardir"),
        ch("Birinchi milliy bog‘ qaysi?", ["Yelloustoun", "Jau", "Yosemit"], ["1872-yilda ochilgan.", "Yelloustoun."], 136, "Materikdagi birinchi milliy bog‘", fig="p136-yelloustoun"),
        ch("Shimolda aholi nega siyrak?", ["Sovuq, yashash qiyin", "Yomg‘ir ko‘p", "Yer hosildor"], ["U yerda tundra va tayga.", "Sovuq va noqulay."], 136, "noqulay, tundra va tayga o‘rmonlaridan"),
        ch("Kanadada ingliz tilidan tashqari qaysi til keng tarqalgan?", ["Fransuz", "Portugal", "Arab"], ["Bu yerga fransuzlar ham ko‘chgan.", "Fransuz."], 136, "fransuz tilida gaplashadi"),
        ch("Milliy bog‘ nima uchun kerak?", ["Tabiatni asrash uchun", "Zavod qurish uchun", "Ekin ekish uchun"], ["U yerda ov va daraxt kesish cheklanadi.", "Tabiat kelajak avlodga qoladi."], 136, "uni asrab-avaylash va kelajak avlodga", fig="p136-vud-buffalo"),
        num("Yelloustoun 1872-yilda ochilgan. 2022-yilda u necha yoshga to‘lgan?", "150", ["2022 − 1872.", "150."], 136, "Materikdagi birinchi milliy bog‘", unit="yil", variant=True),
    ])

lesson("Shimoliy Muz okeani: o‘rni va tubi",
    figures=[muz, P("muz-okean-tubi", 139, "36,170,533,678")],
    cards=[
        card("Eng kichik okean", "14 mln km². U eng kichik, eng sayoz va eng sovuq okean. O‘rtacha chuqurligi 1 225 m.", 138, "eng kichik (14 mln km²)", fig="m-shimoliy-muz", rule=True),
        card("Qayerda?", "Shimoliy qutb atrofida. Uni Yevrosiyo va Shimoliy Amerika o‘rab turadi. Tinch okeanga Bering bo‘g‘izi ulaydi.", 138, "Bering bo‘g‘izi orqali Tinch okean bilan", fig="m-shimoliy-muz"),
        card("Qutb tuni va kuni", "Qutbda Quyosh 189 kun chiqmaydi, 178 kun botmaydi.", 138, "qutb tunlari (189 kun) va kunlari (178 kun)", rule=True),
        card("Okean tubi", "O‘rtasidan Lomonosov suvosti tizmasi o‘tgan. U okeanni ikkiga bo‘ladi. Eng chuqur joyi 5 527 m.", 139, "Lomonosov suvosti tog‘ tizmasi", fig="p139-muz-okean-tubi"),
        card("Shelf boyligi", "Qirg‘oq yonidagi sayoz joy — shelf. Bu okeanda shelf juda keng, unda neft va gaz ko‘p.", 138, "shelfi (materik sayozligi)da ulkan neft va gaz", fig="p139-muz-okean-tubi"),
        card("Kim o‘rgangan?", "Yunon Pifey birinchi yozgan. Nansen, Makarov, Piri va Amundsen muzli suvlarni o‘rgandi.", 138, "Okean to‘g‘risidagi birinchi ma‘lumotni"),
    ],
    examples=[
        ex("Chuqurlikni solishtiring", "Eng chuqur joyi 5 527 m, o‘rtachasi 1 225 m. Farqi qancha?", ["5 527 − 1 225 = 4 302."], "4 302 m", 138, "o‘rtacha chuqurligi 1225 m", fig="p139-muz-okean-tubi"),
        ex("Nega sayoz?", "Nega bu okean o‘rtacha sayoz?", ["Uning katta qismi — shelf.", "Shelf materikning suv bosgan sayoz cheti."], "Shelfi juda keng bo‘lgani uchun", 138, "shelfning katta ekanligi", fig="p139-muz-okean-tubi"),
    ],
    qs=[
        ch("Eng kichik okean qaysi?", ["Shimoliy Muz", "Hind", "Atlantika"], ["Maydoni 14 mln km².", "Shimoliy Muz okeani."], 138, "eng kichik (14 mln km²)"),
        ch("Okeanni Tinch okean bilan nima ulaydi?", ["Bering bo‘g‘izi", "Gibraltar", "Magellan bo‘g‘izi"], ["U Alyaska va Osiyo orasida.", "Bering bo‘g‘izi."], 138, "Bering bo‘g‘izi orqali Tinch okean bilan", fig="m-shimoliy-muz"),
        ch("Okean o‘rtasidan qaysi tizma o‘tadi?", ["Lomonosov", "And", "Kordilyera"], ["U suv ostida.", "Lomonosov tizmasi."], 139, "Lomonosov suvosti tog‘ tizmasi", fig="p139-muz-okean-tubi"),
        ch("Shelf nima?", ["Materikning sayoz suvosti cheti", "Suzuvchi muz", "Sovuq oqim"], ["U qirg‘oqqa tutash.", "Neft va gaz shu yerda."], 138, "shelfi (materik sayozligi)da ulkan neft va gaz"),
        num("Qutb tuni 189 kun, qutb kuni 178 kun. Tun necha kun uzun?", "11", ["189 − 178.", "11."], 138, "qutb tunlari (189 kun) va kunlari (178 kun)", unit="kun", variant=True),
        ch("Bu okeanni qaysi ikki materik o‘raydi?", ["Yevrosiyo va Shimoliy Amerika", "Afrika va Avstraliya", "Antarktida va Afrika"], ["Xaritaga qarang.", "Yevrosiyo va Shimoliy Amerika."], 138, "Uni ikkita materik o‘rab turadi", fig="m-shimoliy-muz"),
    ])

lesson("Shimoliy Muz okeani: suvi va hayoti",
    figures=[P("muz-okean-oqimlar", 140, "r1"), P("oq-ayiq", 138, "r1" + C), P("tyulen", 138, "r2" + C), P("morj", 138, "r3" + C), P("kit", 138, "r4" + C)],
    cards=[
        card("Suvi sovuq", "Yillik o‘rtacha harorat −1…−2 °C. Atlantikaga tutash joyda 0 °C atrofida.", 139, "Yillik o‘rtacha harorat –1°C…–2°C dan"),
        card("Qirg‘oqda suv nega chuchukroq?", "Ob, Yenisey, Lena, Makenzi daryolari chuchuk suv quyadi. Shuning uchun sho‘rlik qirg‘oqda 25–29‰, ochiq okeanda 32‰.", 139, "boshqa yirik daryolar yiliga 5000", rule=True),
        card("Iliq oqim", "Atlantikadan Shimoliy Atlantika iliq oqimi kiradi. U yerdagi portlar qishda ham muzlamaydi.", 140, "suvi muzlamaydigan portlar", fig="p140-muz-okean-oqimlar", rule=True),
        card("Toroslar", "Suzuvchi muzlar urilib, ustma-ust qalashadi. Bunday muz uyumi toros deyiladi.", 140, "Qalashib ketgan muzlar — toroslar"),
        card("Hayvonlar", "Oq ayiq, morj, tyulen va kit yashaydi. Qalin yog‘ ularni sovuqdan saqlaydi.", 140, "morj, tyulen, oq ayiq ko‘p uchraydi", figs=["p138-oq-ayiq", "p138-tyulen", "p138-morj", "p138-kit"]),
        card("Odamga foydasi", "Arzon dengiz yo‘li o‘tadi. Kemalar 1–4 oy qatnaydi, muzyorar kemalar bu vaqtni uzaytiradi.", 140, "atom muzyorar kemalari navigatsiya davrini"),
    ],
    examples=[
        ex("Port nega muzlamaydi?", "Norvegiya shimolda, lekin portlari qishda ochiq. Nega?", ["Atlantikadan iliq oqim keladi.", "U suvni isitadi."], "Shimoliy Atlantika iliq oqimi tufayli", 140, "suvi muzlamaydigan portlar", fig="p140-muz-okean-oqimlar"),
        ex("Tuzni hisoblang", "Sho‘rlik 32‰. 1 kg suvda necha gramm tuz bor?", ["‰ — 1 000 g suvdagi tuz.", "1 000 g da 32 g."], "32 g", 139, "Okean yuzasidagi suvning sho‘rligi 32‰"),
    ],
    qs=[
        ch("Toros nima?", ["Qalashgan muz uyumi", "Baliq turi", "Iliq oqim"], ["Muzlar bir-biriga uriladi.", "Ustma-ust qalashadi."], 140, "Qalashib ketgan muzlar — toroslar"),
        ch("Qirg‘oqda suv nega chuchukroq?", ["Daryolar suv quyadi", "Baliq ko‘p", "Muz yo‘q"], ["Ob, Yenisey, Lena katta daryolar.", "Ular chuchuk suv keltiradi."], 139, "boshqa yirik daryolar yiliga 5000"),
        ch("Iliq oqim qaysi okeandan kiradi?", ["Atlantika", "Hind", "Tinch"], ["Nomi — Shimoliy Atlantika oqimi.", "Atlantikadan."], 140, "qudratli Shimoliy Atlantika iliq oqimi", fig="p140-muz-okean-oqimlar"),
        ch("Rasmdagi uzun tishli hayvon qaysi?", ["Morj", "Tyulen", "Kit"], ["Uning ikki uzun tishi bor.", "Morj."], 140, "morj, tyulen, oq ayiq ko‘p uchraydi", fig="p138-morj"),
        ch("Navigatsiya davri nima?", ["Kema qatnaydigan mavsum", "Qutb tuni", "Baliq ovlash taqiqi"], ["Boshqa vaqt suv muzlaydi.", "Bu yerda u 1–4 oy."], 140, "Navigatsiya (kema qatnovi"),
        ch("Hayot qayerda ko‘proq?", ["Daryo quyilish joyi va Atlantika yonida", "Qutbning o‘zida", "Eng chuqur joyda"], ["U yerda plankton ko‘p.", "Planktonni baliq yeydi."], 140, "Organizmlar Atlantika bilan tutash"),
    ])
sys.exit(finish())
