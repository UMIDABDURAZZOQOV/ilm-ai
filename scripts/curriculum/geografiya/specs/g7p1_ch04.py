import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B, O = "geografiya-7/", "geografiya-6/"
start("geo-uz-g7-p1", 4, "Afrika, Atlantika va Hind okeanlari", "grade7/g7p1-ch04-afrika.json", first=24)
def P(name, page, box): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True)
C, C2 = "|0,0,0,-14", "|0,0,0,-26"
afr = ours(O + "m-afrika.webp")
tabiiy = P("afrika-tabiiy", 53, "r1")

lesson("Afrika: geografik o‘rni",
    figures=[P("chekka-nuqtalar", 49, "r1"), afr],
    cards=[
        card("Ikkinchi katta materik", "Afrika Yevrosiyodan keyin ikkinchi: 29,2 mln km². U eng issiq materik.", 49, "kattaligiga ko‘ra Yevrosiyodan keyingi ikkinchi", fig="m-afrika"),
        card("To‘rt yarimsharda", "Ekvator Afrikaning o‘rtasidan, bosh meridian g‘arbidan o‘tadi. Hamma yarimsharda joylashgan yagona materik.", 49, "hamma yarimsharlarda joylashgan yagona", fig="p049-chekka-nuqtalar", rule=True),
        card("To‘rt chekka nuqta", "Shimolda Ben Sekka, janubda Igna, g‘arbda Almadi, sharqda Ras Xafun burni.", 50, "shimoliy — Ben Sekka burni; janubiy — Igna", fig="p049-chekka-nuqtalar", rule=True),
        card("Qo‘shnilari", "Yevropadan Gibraltar bo‘g‘izi ajratadi, Osiyoga Suvaysh bo‘yni ulaydi. Sharqida Madagaskar oroli bor.", 50, "torgina Gibraltar bo‘g‘izi bilan", fig="m-afrika"),
    ],
    examples=[
        ex("Shimoldan janubga", "Ben Sekka 37° shimoliy, Igna 35° janubiy kenglikda. Orasi necha km? (1° ≈ 111 km)", ["37 + 35 = 72°.", "72 × 111 = 7 992."], "Taxminan 8 000 km", 50, "shimoldan janubga 8 000 km", fig="p049-chekka-nuqtalar"),
        ex("Nega iqlimi takrorlanadi?", "Afrikaning shimolida ham, janubida ham cho‘l bor. Nega?", ["Ekvator o‘rtadan o‘tadi.", "Ikki tomonda mintaqalar bir xil tartibda keladi."], "Ekvator materikni teng ikkiga bo‘lgani uchun", 49, "chekka nuqtalari ekvatordan deyarli bir xil"),
    ],
    qs=[
        ch("Afrikaning eng janubiy nuqtasi qaysi?", ["Igna burni", "Ben Sekka burni", "Almadi burni", "Ras Xafun burni"], ["Ben Sekka — shimol, Almadi — g‘arb, Ras Xafun — sharq.", "Igna."], 50, "shimoliy — Ben Sekka burni; janubiy — Igna", fig="p049-chekka-nuqtalar"),
        ch("Afrikani Yevropadan nima ajratadi?", ["Gibraltar bo‘g‘izi va O‘rta dengiz", "Mozambik bo‘g‘izi", "Suvaysh bo‘yni"], ["Suvaysh — Osiyo tomonda.", "Gibraltar va O‘rta dengiz."], 50, "torgina Gibraltar bo‘g‘izi bilan", fig="m-afrika"),
        ch("Afrikaga nima xos?", ["To‘rt yarimsharda joylashgan", "Eng sovuq", "Eng kichik"], ["Eng sovug‘i — Antarktida, eng kichigi — Avstraliya.", "To‘rt yarimsharda."], 49, "hamma yarimsharlarda joylashgan yagona"),
        ch("Madagaskarni Afrikadan nima ajratadi?", ["Mozambik bo‘g‘izi", "Gibraltar", "Adan qo‘ltig‘i"], ["U Afrikaning janubi-sharqida.", "Mozambik bo‘g‘izi."], 50, "Mozambik bo‘g‘izi bilan ajralgan", fig="m-afrika"),
        num("Afrika orollarsiz 29,2 mln km², orollar bilan 30,3 mln km². Orollar necha mln km²?", "1.1", ["30,3 − 29,2.", "1,1."], 49, "orollari bilan birga 30,3 mln km²", unit="mln km²", variant=True),
        ch("Afrikaning g‘arbida qaysi okean bor?", ["Atlantika", "Hind", "Tinch"], ["Sharqida — Hind okeani.", "G‘arbida — Atlantika."], 49, "chekka nuqtalari ekvatordan deyarli bir xil", fig="p049-chekka-nuqtalar"),
    ])

lesson("Afrikani kim o‘rgangan?",
    figures=[P("sayohatlar", 50, "r2" + C), P("ibn-battuta", 50, "r1"), P("livingston", 50, "r3"), P("vasko-da-gama", 50, "r4"), P("vavilov", 51, "r2"), P("yunker", 51, "r1")],
    cards=[
        card("Odamzod beshigi", "Bu yerda 3–4 mln yil avval qadimgi odamlar yashagan. 6 000 yil avval Nil bo‘yida ilk davlat paydo bo‘lgan.", 51, "Unda 3–4 mln yil avval odamlar yashagani"),
        card("Ibn Battuta", "Marokashlik sayyoh. Shimoliy va Sharqiy Afrikani, Nil bo‘yi va Sahroi Kabirni kezgan.", 51, "mashhur marokashlik sayyoh Ibn Battutaning", fig="p050-ibn-battuta"),
        card("Dengizchilar", "Dias 1487-yilda Yaxshi Umid burniga yetdi. Vasko da Gama 1498-yilda Afrikani aylanib, Hindistonga bordi.", 51, "yilda Bartolomeu Dias Afrikaning janubidagi", fig="p050-vasko-da-gama"),
        card("Livingston", "Janubiy Afrikani g‘arbdan sharqqa kesib o‘tdi, Viktoriya sharsharasiga nom berdi.", 51, "sharsharani topib, qirolicha Viktoriya", figs=["p050-livingston", "p050-sayohatlar"]),
        card("Stenli va Yunker", "Stenli Nilning boshini aniqladi va Kongo daryosini o‘rgandi. Yunker Markaziy va Sharqiy Afrikani tekshirdi.", 51, "Vasiliy Yunker XIX asr oxirida Markaziy", fig="p051-yunker"),
        card("Vavilov", "1926–1927-yillarda 6 000 dan ortiq ekin namunasini yig‘di. Qattiq bug‘doy vatani Efiopiya ekanini topdi.", 51, "Vavilov Efiopiya qimmatli qattiq bug‘doy", fig="p051-vavilov"),
    ],
    examples=[
        ex("Kim bu?", "Zambezi bo‘ylab suzdi, ulkan sharsharaga qirolicha nomini berdi.", ["Sharshara — Viktoriya."], "Devid Livingston", 51, "sharsharani topib, qirolicha Viktoriya", fig="p050-sayohatlar"),
        ex("Kim oldin?", "Dias, Livingston, Vavilov. Vaqt bo‘yicha joylang.", ["Dias — XV asr.", "Livingston — XIX asr, Vavilov — XX asr."], "Dias → Livingston → Vavilov", 51, "yilda Bartolomeu Dias Afrikaning janubidagi"),
    ],
    qs=[
        ch("Viktoriya sharsharasini qaysi sayyoh atagan?", ["Livingston", "Dias", "Vavilov"], ["U Zambezini o‘rgangan.", "Livingston."], 51, "sharsharani topib, qirolicha Viktoriya", fig="p050-livingston"),
        ch("Vavilov nima yig‘gan?", ["Madaniy o‘simlik namunalarini", "Olmos", "Hayvon terisini"], ["U o‘simlikshunos olim.", "6 000 dan ortiq o‘simlik namunasi."], 51, "6000 dan ortiq madaniy o‘simlik", fig="p051-vavilov"),
        ch("Ibn Battuta qayerlik edi?", ["Marokash", "Ispaniya", "Angliya"], ["Marokash Afrikaning shimoli-g‘arbida.", "Marokashlik."], 51, "mashhur marokashlik sayyoh Ibn Battutaning"),
        ch("Yaxshi Umid burniga 1487-yilda kim yetgan?", ["Bartolomeu Dias", "Kolumb", "Stenli"], ["U Atlantika sohillarini o‘rgangan.", "Dias."], 51, "yilda Bartolomeu Dias Afrikaning janubidagi"),
        ch("Afrika nega «sivilizatsiya beshigi» deyiladi?", ["Eng qadimgi odamlar shu yerda yashagan", "Eng katta materik", "Eng baland tog‘ shu yerda"], ["Olimlar qadimgi odam izlarini topgan.", "Odamlar shu yerdan tarqalgan."], 51, "Afrika sivilizatsiyaning beshigi"),
    ])

lesson("Afrika relyefi va yer yorig‘i",
    figures=[P("yer-yorigi", 52, "r1"), P("gorst", 52, "r2"), P("graben", 52, "r3"), tabiiy, P("kilimanjaro", 54, "r1"), P("keniya", 54, "r2"), P("sharqiy-yassitoglik", 54, "r3" + C),
             table("ikki", ["", "«Past» Afrika", "«Baland» Afrika"], [["Qayerda", "Shimol va g‘arb", "Sharq va janub"], ["Balandligi", "1 000 m gacha", "1 000 m dan baland"], ["Misol", "Sahroi Kabir, Kongo botig‘i", "Efiopiya tog‘ligi"]])],
    cards=[
        card("Qadimgi platforma", "Afrika — Gondvananing bo‘lagi. Yer po‘sti qadimgi, shuning uchun tekislik va yassitog‘ ko‘p.", 52, "qadimgi Gondvana materigining bir qismi", fig="p053-afrika-tabiiy"),
        card("Yer yorilyapti", "Sharqda quruqlikdagi eng katta yoriq bor. Plitalar uzoqlashyapti. Kelajakda sharqiy qismi orolga aylanishi mumkin.", 52, "Kelajakda Buyuk Afrika yer yorig‘idan", fig="p052-yer-yorigi"),
        card("Gorst va graben", "Yer bo‘lagi ko‘tarilsa — gorst, cho‘ksa — graben. Grabenlarda chuqur ko‘llar paydo bo‘lgan.", 52, "Grabenlarda chuqur ko‘llar", figs=["p052-gorst", "p052-graben"], rule=True),
        card("Past va baland Afrika", "Shimol va g‘arb past, sharq va janub baland. Chegara Angoladan Efiopiyaga boradi.", 54, "chegara Angola-Efiopiya yo‘nalishidan", figs=["ikki", "p054-sharqiy-yassitoglik"]),
        card("Eng baland, eng past", "Kilimanjaro vulqoni — 5 895 m, Keniya — 5 199 m. Eng past joy — Assal ko‘li, −153 m.", 54, "(Afar botig‘idagi Assal ko‘li", figs=["p054-kilimanjaro", "p054-keniya"]),
    ],
    examples=[
        ex("Ekvatorda qor", "Kilimanjaro ekvatorga yaqin, lekin cho‘qqisida qor bor. Nega?", ["Har 100 m da 0,6 °C soviydi.", "5 895 m da harorat 30 °C dan ortiq past."], "Juda balandligi uchun", 54, "Kilimanjaro (5 895 m)", fig="p054-kilimanjaro"),
        ex("Chegarani bilamiz", "Darfur platosi 1 000 m gacha, shimolda. U qaysi Afrikada?", ["Shimol, 1 000 m gacha."], "«Past» Afrikada", 54, "(Darfur, Axaggar, Tibesti va boshqa)", fig="ikki"),
    ],
    qs=[
        ch("Cho‘kkan yer bo‘lagi nima deyiladi?", ["Graben", "Gorst", "Plato"], ["Gorst ko‘tarilgan.", "Graben cho‘kkan."], 52, "Grabenlarda chuqur ko‘llar", fig="p052-graben"),
        ch("Atlas tog‘lari Afrikaning qayerida?", ["Shimoli-g‘arbida", "Janubida", "Sharqida"], ["U yerda Yevrosiyo plitasi bilan to‘qnashgan.", "Shimoli-g‘arbida."], 52, "Materikning chekka shimoli-g‘arbida", fig="p053-afrika-tabiiy"),
        num("Kilimanjaro 5 895 m, Assal ko‘li −153 m. Farq necha metr?", "6048", ["5 895 + 153.", "6 048."], 54, "(Afar botig‘idagi Assal ko‘li", unit="m", variant=True),
        ch("«Baland» Afrikaga nima kiradi?", ["Efiopiya tog‘ligi", "Kongo botig‘i", "Sahroi Kabir"], ["Sharq va janub baland.", "Efiopiya tog‘ligi."], 54, "“Baland” Afrikada Efiopiya tog‘ligi", fig="ikki"),
        ch("Afrikaning sharqida nega zilzila ko‘p?", ["Yer yorig‘i o‘tadi", "Okean chuqur", "Yomg‘ir ko‘p"], ["Plitalar uzoqlashyapti.", "Yer yorig‘i tufayli."], 52, "tez-tez zilzila va vulqonlar otilib", fig="p052-yer-yorigi"),
    ])

lesson("Afrikaning yer osti boyliklari",
    figures=[tabiiy, table("boylik", ["Boylik", "Qayerda"], [["Olmos, oltin, uran", "Janubiy Afrika"], ["Mis", "Zambiya va Kongo DR chegarasi"], ["Neft va gaz", "Shimol, Gvineya qo‘ltig‘i"], ["Fosforit", "Shimol"]])],
    cards=[
        card("Olmosda birinchi", "Afrika olmos qazib olishda dunyoda birinchi.", 54, "Afrika olmos qazib chiqarishda dunyoda birinchi", fig="p053-afrika-tabiiy"),
        card("Rudalar — magmadan", "Magma yoriqlardan ko‘tarilib qotgan. Shu yerda oltin, mis, uran, olmos hosil bo‘lgan. Ular janub va sharqda.", 54, "keng tarqalishi rudali foydali qazilmalar", fig="boylik", rule=True),
        card("Neft — cho‘kindidan", "Neft, gaz va ko‘mir qadimgi dengiz va botqoq cho‘kindilarida to‘plangan. Neft shimolda va Gvineya qo‘ltig‘ida.", 54, "Gvineya qo‘ltig‘i bo‘ylarida neft konlari", fig="p053-afrika-tabiiy", rule=True),
        card("Mis mintaqasi", "Zambiya va Kongo Demokratik Respublikasi chegarasida.", 54, "Mashhur “mis mintaqasi” Zambiya", fig="boylik"),
    ],
    examples=[
        ex("Neftmi yoki mis?", "Geolog cho‘kindi jinsli tekislikda. U nimani qidirishi kerak?", ["Mis magmatik jinsda bo‘ladi.", "Neft cho‘kindi jinsda."], "Neft va gaz", 54, "cho‘kindi yo‘l bilan hosil bo‘lgan"),
        ex("Fosforit kimga kerak?", "Fosforitdan nima qilinadi?", ["U fosforga boy.", "Fosfor o‘simlikni oziqlantiradi."], "O‘g‘it", 54, "Fosforitdan o‘g‘it ishlab chiqariladi"),
    ],
    qs=[
        ch("Afrika qaysi boylikda dunyoda birinchi?", ["Olmos", "Toshko‘mir", "Osh tuzi"], ["Eng qattiq tosh.", "Olmos."], 54, "Afrika olmos qazib chiqarishda dunyoda birinchi"),
        ch("Magmatik jins bilan nima bog‘liq?", ["Mis va oltin rudasi", "Neft", "Toshko‘mir"], ["Neft va ko‘mir — cho‘kindi.", "Rudalar."], 54, "keng tarqalishi rudali foydali qazilmalar"),
        ch("«Mis mintaqasi» qayerda?", ["Zambiya va Kongo DR chegarasida", "Sahroi Kabirda", "Madagaskarda"], ["Materikning janubi-markazida.", "Zambiya — Kongo DR."], 54, "Mashhur “mis mintaqasi” Zambiya", fig="boylik"),
        ch("Neft Afrikaning qayerida ko‘p?", ["Shimolda va Gvineya qo‘ltig‘ida", "Sharqiy tog‘larda", "Janubiy yassitog‘da"], ["U yerda cho‘kindi jins qalin.", "Shimol va Gvineya qo‘ltig‘i."], 54, "Gvineya qo‘ltig‘i bo‘ylarida neft konlari", fig="p053-afrika-tabiiy"),
        ch("Fosforit asosan nimaga ishlatiladi?", ["O‘g‘itga", "Yoqilg‘iga", "Pulga"], ["Unda fosfor bor.", "O‘g‘it."], 54, "Fosforitdan o‘g‘it ishlab chiqariladi"),
    ])

lesson("Afrika nega issiq va nega quruq?",
    figures=[P("iqlim-xaritasi", 56, "r1"), P("samum", 57, "r3" + C), P("iqlim-diagrammasi", 75, "r1")],
    cards=[
        card("Quyosh tepada", "Materikning ko‘p qismi ikki tropik orasida. Quyosh yiliga ikki marta zenitda bo‘ladi. O‘rtacha +20 °C dan issiq.", 55, "Yiliga ikki marta har bir nuqtada qoq tepada", fig="p056-iqlim-xaritasi"),
        card("Rekord", "Tripoli yaqinida +58 °C qayd etilgan. Qish yo‘q hisobi: eng chetida ham +10 °C dan past emas.", 55, "eng yuqori harorat kuzatilgan (+58°C)"),
        card("Yomg‘ir teng emas", "Kongo va Gvineya qo‘ltig‘ida ko‘p. Kamerun tog‘i yonbag‘rida yiliga 10 000 mm gacha!", 55, "Kongo havzasi va Gvineya qo‘ltig‘iga yog‘in", fig="p056-iqlim-xaritasi"),
        card("Nega cho‘l bor?", "Tropikda havo pastga tushadi, bulut hosil bo‘lmaydi. Sohilda sovuq oqim ham yomg‘irga yo‘l bermaydi.", 55, "Sovuq havo og‘irroq bo‘ladi, yuqoriga", rule=True),
        card("Samum", "Cho‘lning issiq, qumli shamoli. Qum bo‘ronini ko‘taradi.", 57, "kuchli samum (arabcha", fig="p057-samum"),
    ],
    examples=[
        ex("Diagrammani o‘qiymiz", "Ustun — yomg‘ir (o‘ng tomon, mm), qizil chiziq — harorat (chap tomon). Eng yomg‘irli va eng sovuq oylar qaysi? Bu qaysi yarimshar?", ["Eng baland ustun — 6-oy.", "Eng past harorat — 7-oy.", "Iyulda sovuq bo‘lsa — janubiy yarimshar."], "Iyun; iyul; Janubiy yarimshar", 55, "Hududning katta qismida qish va yoz", fig="p075-iqlim-diagrammasi"),
        ex("Tuman bor, yomg‘ir yo‘q", "Namib cho‘li okean yonida. Nega yomg‘ir yog‘maydi?", ["Yonidan sovuq oqim o‘tadi.", "Sovuq havo ko‘tarilmaydi — bulut yo‘q, faqat tuman."], "Sovuq oqim tufayli", 55, "harorat pasayganda tuman hosil bo‘ladi"),
    ],
    qs=[
        ch("Diagrammada eng ko‘p yomg‘ir qaysi oyda?", ["Iyun", "Yanvar", "Oktabr"], ["Eng baland ustunni toping.", "06 — iyun."], 55, "Hududning katta qismida qish va yoz", fig="p075-iqlim-diagrammasi"),
        ch("Sovuq oqim sohil iqlimiga qanday ta’sir qiladi?", ["Quruq qiladi", "Seryomg‘ir qiladi", "Ta’sir qilmaydi"], ["Sovuq havo ko‘tarila olmaydi.", "Bulut yo‘q — quruq."], 55, "Sovuq havo og‘irroq bo‘ladi, yuqoriga"),
        ch("Quyosh zenitda bo‘lishi nimani anglatadi?", ["Qoq tepada turishini", "Botayotganini", "Ko‘rinmasligini"], ["Soya deyarli yo‘qoladi.", "Qoq tepada."], 55, "Yiliga ikki marta har bir nuqtada qoq tepada"),
        ch("Eng ko‘p yomg‘ir qayerda?", ["Kamerun tog‘i yonbag‘rida", "Sahroi Kabirda", "Namibda"], ["10 000 mm gacha.", "Kamerun tog‘i."], 55, "ayniqsa, Kamerun tog‘ining janubi"),
        ch("Samum nima?", ["Issiq qumli shamol", "Sovuq oqim", "Tog‘"], ["Arabcha «issiq shamol».", "Shamol."], 57, "kuchli samum (arabcha", fig="p057-samum"),
        ch("Afrikaning ko‘p qismida qish va yoz nimasi bilan farq qiladi?", ["Namligi bilan", "Qori bilan", "Kunning yo‘qligi bilan"], ["Harorat doim yuqori.", "Yomg‘irli va quruq fasl bor."], 55, "Hududning katta qismida qish va yoz"),
    ])

lesson("Afrikaning iqlim mintaqalari",
    figures=[ours(O + "m-afrika-iqlim.webp"), P("ekvatorial-ormon", 55, "r1+r2" + C2), P("subekvatorial-ormon", 57, "r1" + C2), P("sahroi-kabir", 57, "r2" + C2),
             table("mintaqa", ["Mintaqa", "Yoz", "Qish"], [["Ekvatorial", "Issiq, yomg‘irli", "Issiq, yomg‘irli"], ["Subekvatorial", "Sernam", "Quruq"], ["Tropik", "Juda issiq, quruq", "Iliq, quruq"], ["Subtropik", "Issiq, quruq", "Iliq, yog‘inli"]])],
    cards=[
        card("7 ta mintaqa", "1 ekvatorial, 2 subekvatorial, 2 tropik, 2 subtropik. Shimolda bori janubda ham bor.", 55, "materikda bitta ekvatorial, ikkita subekvatorial", fig="m-afrika-iqlim", rule=True),
        card("Ekvatorial", "Bitta fasl — yoz. Doim +26 °C, har kuni deyarli yomg‘ir.", 57, "Bu mintaqada doim bitta fasl — yoz", fig="p055-ekvatorial-ormon"),
        card("Subekvatorial", "Ikki fasl: yozi sernam, qishi quruq.", 57, "sernam yoz va quruq qish keskin farq", fig="p057-subekvatorial-ormon"),
        card("Tropik", "Sahroi Kabir shu yerda. Qum 70–80 °C gacha qiziydi, kechasi 0 °C gacha sovishi mumkin.", 57, "Quyosh toshloq va qumli cho‘llarning", fig="p057-sahroi-kabir"),
        card("Subtropik", "Eng shimol va eng janubda. Yozi quruq 27–28 °C, qishi yomg‘irli 10–12 °C.", 57, "Shuning uchun yoz juda qurg‘oqchil, qish sernam", fig="mintaqa"),
    ],
    examples=[
        ex("Sutkalik farq", "Cho‘lda kunduzi +45 °C, kechasi +5 °C. Farq qancha? Nega katta?", ["45 − 5 = 40 °C.", "Bulut yo‘q — issiq tez chiqib ketadi."], "40 °C", 57, "havoda bulut deyarli bo‘lmaydi"),
        ex("Qaysi mintaqa?", "Doim issiq, yozda jala, qishda bir tomchi ham yo‘q.", ["Ekvatorialda qishda ham yog‘adi.", "Tropikda yozda ham quruq."], "Subekvatorial", 57, "sernam yoz va quruq qish keskin farq", fig="mintaqa"),
    ],
    qs=[
        ch("Afrikada qaysi mintaqa faqat bitta?", ["Ekvatorial", "Tropik", "Subtropik"], ["Qolganlari ikkitadan.", "Ekvatorial."], 55, "materikda bitta ekvatorial, ikkita subekvatorial", fig="m-afrika-iqlim"),
        ch("Subtropikda yomg‘ir qachon yog‘adi?", ["Qishda", "Yozda", "Hech qachon"], ["Yozda quruq tropik havo turadi.", "Qishda."], 57, "Shuning uchun yoz juda qurg‘oqchil, qish sernam", fig="mintaqa"),
        ch("Subekvatorial mintaqada yozda qaysi havo turadi?", ["Ekvatorial", "Tropik", "Mo‘tadil"], ["Yozda issiq va nam havo keladi.", "Ekvatorial."], 57, "Yozda ekvatorial havo massasi, qishda"),
        num("Afrikada nechta iqlim mintaqasi bor? (1 + 2 + 2 + 2)", "7", ["Hammasini qo‘shamiz.", "7."], 55, "materikda bitta ekvatorial, ikkita subekvatorial"),
        ch("Rasmdagi manzara qaysi mintaqaga xos?", ["Tropik", "Ekvatorial", "Subekvatorial"], ["Qum va quruq havo.", "Tropik."], 57, "Tropik mintaqalar har ikki yarimsharning", fig="p057-sahroi-kabir"),
    ])

lesson("Afrika daryolari",
    figures=[P("havzalar", 59, "r2"), P("nil", 58, "r1+r2" + C), P("kongo", 58, "r3"), P("kongo-havzasi", 58, "r4" + C), P("viktoriya-sharsharasi", 59, "r1" + C2),
             table("daryolar", ["Daryo", "Uzunligi", "Quyiladi"], [["Nil", "6 671 km", "O‘rta dengiz"], ["Kongo", "4 320 km", "Atlantika okeani"], ["Niger", "4 160 km", "Atlantika okeani"], ["Zambezi", "2 660 km", "Hind okeani"]])],
    cards=[
        card("Uch havza", "Atlantika, Hind okeani va berk havza. Xaritada ular uch rangda.", 58, "Ular uchta havzaga — Atlantika okeani", fig="p059-havzalar"),
        card("Nil", "Dunyodagi eng uzun daryolardan. Oq Nil va Ko‘k Nildan yig‘iladi, dengizga quyilishda delta hosil qiladi. Ahmad Farg‘oniy unda suv o‘lchagich — nilometr qurgan.", 58, "Vatandoshimiz Ahmad Farg‘oniy", fig="p058-nil"),
        card("Kongo", "Afrikaning eng sersuv daryosi. Ekvatorni ikki marta kesib o‘tadi, yil bo‘yi to‘la oqadi.", 58, "Daryo ekvatorni ikki marta kesib", figs=["p058-kongo", "p058-kongo-havzasi"]),
        card("Niger", "Quruq yerlardan oqadi, suvi ekin sug‘orishga juda kerak.", 58, "Daryoning kattagina qismi qurg‘oqchil", fig="daryolar"),
        card("Zambezi", "Hind okeaniga quyiladi. Viktoriya sharsharasi — 120 m baland, 1 800 m keng. Mahalliy nomi «gumburlovchi tutun».", 59, "kengligi 1800 m, balandligi 120 metr", fig="p059-viktoriya-sharsharasi"),
    ],
    examples=[
        ex("Qisqaroq, lekin sersuvroq", "Kongo Nildan qisqa. Nega suvi ko‘proq?", ["Kongo doim yomg‘irli joydan oqadi.", "Nil uzoq cho‘ldan o‘tadi, bug‘lanadi."], "Ekvatorial yomg‘ir tufayli", 58, "Sersuvligi va havzasining maydoniga ko‘ra", fig="p059-havzalar"),
        ex("Uzunlik farqi", "Nil 6 671 km, Kongo 4 320 km. Farq?", ["6 671 − 4 320 = 2 351."], "2 351 km", 58, "uning uzunligi — 4320 km", fig="daryolar"),
    ],
    qs=[
        ch("Nil qayerga quyiladi?", ["O‘rta dengizga", "Hind okeaniga", "Chad ko‘liga"], ["U shimolga oqadi.", "O‘rta dengiz."], 58, "Nil O‘rta dengizga quyiladigan joyda", fig="p059-havzalar"),
        ch("Viktoriya sharsharasi qaysi daryoda?", ["Zambezi", "Nil", "Niger"], ["Hind okeaniga quyiladigan eng katta daryo.", "Zambezi."], 58, "Bu daryoda mashhur sharsharalardan biri", fig="p059-viktoriya-sharsharasi"),
        ch("Ekvatorni ikki marta kesadigan daryo qaysi?", ["Kongo", "Nil", "Oranj"], ["Markaziy Afrikada.", "Kongo."], 58, "Daryo ekvatorni ikki marta kesib", fig="p058-kongo-havzasi"),
        ch("Nilometrni kim qurgan?", ["Ahmad Farg‘oniy", "Beruniy", "Livingston"], ["Vatandoshimiz.", "Ahmad Farg‘oniy."], 58, "Vatandoshimiz Ahmad Farg‘oniy"),
        ch("Shari daryosi qaysi havzada?", ["Berk havza", "Atlantika", "Hind"], ["U Chad ko‘liga quyiladi, okeanga yetmaydi.", "Berk havza."], 58, "Berk havzadagi Shari daryosi Chad", fig="p059-havzalar"),
        num("Viktoriya sharsharasi 120 m. 3 metrli qavatdan necha qavat bo‘ladi?", "40", ["120 : 3.", "40."], 59, "kengligi 1800 m, balandligi 120 metr", variant=True),
    ])

lesson("Afrika ko‘llari",
    figures=[P("havzalar", 59, "r2"), P("tanganika", 59, "r3"), P("tanganika-nyasa", 59, "r4"), P("nyasa", 59, "r5" + C2),
             table("kollar", ["Ko‘l", "Qanday paydo bo‘lgan", "Belgisi"], [["Tanganika", "Yer yorig‘ida", "Eng chuqur va uzun"], ["Nyasa (Malavi)", "Yer yorig‘ida", "706 m chuqur"], ["Viktoriya", "Yer egilgan joyda", "Eng katta, sayoz"], ["Chad", "Berk havzada", "Maydoni o‘zgarib turadi"]])],
    cards=[
        card("Yoriqdagi ko‘llar", "Tanganika va Nyasa yer yorig‘ida turadi. Shuning uchun ular uzun, tor va chuqur.", 58, "Ko‘llar juda chuqur va uzun", figs=["p059-tanganika-nyasa", "p059-nyasa"], rule=True),
        card("Tanganika", "Uzunligi 650 km, eni 50–80 km. Chuqurligi bo‘yicha dunyoda Baykaldan keyin ikkinchi.", 59, "dunyoda Baykal ko‘lidan keyin ikkinchi", fig="p059-tanganika"),
        card("Viktoriya", "Maydoni bo‘yicha Afrikada birinchi. Lekin sayoz: o‘rtacha 40 m, chunki yoriqda emas.", 59, "maydoniga ko‘ra Afrikadagi eng katta", fig="kollar"),
        card("Chad", "Yomg‘ir ko‘p bo‘lsa ikki baravar kengayadi, qurg‘oqda kichrayadi. Shuning uchun xaritada qirg‘og‘i uzuq chiziq.", 59, "ko‘l maydoni ikki barobar kengayadi", fig="p059-havzalar"),
    ],
    examples=[
        ex("Shaklidan bilamiz", "Ko‘l 560 km uzun, juda tor va 706 m chuqur. U qanday paydo bo‘lgan?", ["Uzun, tor, chuqur — yoriq belgisi."], "Tektonik — yer yorig‘ida", 59, "Nyasa ko‘lining uzunligi 560 km", fig="kollar"),
        ex("Chad nega sayoz?", "Ko‘l yassi botiqda, atrofi cho‘l. Chuqurligi 4–7 m. Yomg‘ir kamaysa nima bo‘ladi?", ["Suv yoyilgan va tez bug‘lanadi."], "Maydoni kichrayadi", 59, "Qurg‘oqchil davrda qirg‘oqlari kichrayadi"),
    ],
    qs=[
        ch("Afrikaning eng chuqur ko‘li qaysi?", ["Tanganika", "Chad", "Viktoriya"], ["Yer yorig‘ida.", "Tanganika."], 59, "dunyoda Baykal ko‘lidan keyin ikkinchi", fig="kollar"),
        ch("Eng katta maydonli ko‘l qaysi?", ["Viktoriya", "Nyasa", "Chad"], ["U sayoz, lekin keng.", "Viktoriya."], 59, "maydoniga ko‘ra Afrikadagi eng katta"),
        ch("Chad ko‘li nega o‘zgarib turadi?", ["Yomg‘ir va Shari daryosiga bog‘liq", "Zilziladan", "Okean qalqishidan"], ["Suv ko‘p bo‘lsa kengayadi.", "Yomg‘ir va daryoga bog‘liq."], 59, "Uning maydoni yog‘in miqdori va Shari"),
        ch("Yoriqdagi ko‘l qanday bo‘ladi?", ["Uzun va chuqur", "Dumaloq va sayoz", "Doim quruq"], ["Yoriq shaklini oladi.", "Uzun va chuqur."], 58, "Ko‘llar juda chuqur va uzun", fig="p059-tanganika-nyasa"),
        num("Tanganika 650 km, Nyasa 560 km. Tanganika necha km uzun?", "90", ["650 − 560.", "90."], 59, "Nyasa ko‘lining uzunligi 560 km", unit="km", variant=True),
    ])

lesson("Afrika o‘rmonlari va savannalari",
    figures=[P("tabiat-zonalari", 63, "r1|0,0,0,74"), P("gileya", 74, "r3"), P("baobab", 62, "r1" + C), P("afrika-hayvonlari", 64, "r1" + C), P("mitti-begemot", 65, "r1"), P("okapi", 65, "r2")],
    cards=[
        card("Zonalar takrorlanadi", "Ekvatorial o‘rmon bitta, savanna, cho‘l va subtropik o‘rmon ikkitadan.", 62, "Afrika materigida doimiy sernam ekvatorial", fig="p063-tabiat-zonalari", rule=True),
        card("Ekvatorial o‘rmon — gileya", "Doim yashil, juda qalin, ko‘p qavatli. Tuprog‘i temirga boy, shuning uchun qizil.", 62, "doimiy yashilligi, ko‘p yarusliligi", fig="p074-gileya"),
        card("O‘rmon hayvonlari", "Gorilla, shimpanze, okapi va bo‘yi 80 cm li mitti begemot. Ko‘pi daraxtda yashaydi.", 62, "mitti begemot (bo‘yi 80 cm gacha)", figs=["p065-okapi", "p065-mitti-begemot"]),
        card("Savanna", "Baland o‘t va yakka daraxtlar: akatsiya, bahaybat baobab. Afrikaning 40 foizi savanna.", 62, "Savannalar Afrika hududining 40% ga", fig="p062-baobab"),
        card("Yirik hayvonlar yurti", "Fil, jirafa, zebra, sher, karkidon. Eng katta qush — tuyaqush: 2,8 m, 90 kg.", 64, "eng katta Afrika tuyaqushi (bo‘yi 2,8 m", fig="p064-afrika-hayvonlari"),
    ],
    examples=[
        ex("O‘t nega har xil?", "Bir savannada o‘t 3 m, boshqasida pakana. Nega?", ["Yomg‘irli fasl 7–9 oy — o‘t baland.", "6 oydan kam — past."], "Yomg‘irli fasl uzunligiga bog‘liq", 62, "yomg‘irli faslning qanchalik uzoq davom"),
        ex("O‘rmonda qorong‘i", "Gileyada yerda o‘t kam. Nega?", ["Daraxtlar bir necha qavat.", "Nur pastga yetmaydi."], "Quyosh nuri yetmaydi", 62, "Ba‘zan tangadek joyga ham quyosh nuri", fig="p074-gileya"),
    ],
    qs=[
        ch("Savanna Afrikaning necha foizi?", ["40", "10", "90"], ["Eng katta zonalardan.", "40 foiz."], 62, "Savannalar Afrika hududining 40% ga", fig="p063-tabiat-zonalari"),
        ch("Ekvatorial o‘rmon tuprog‘i nega qizil?", ["Temir ko‘p", "Qum ko‘p", "Tuz ko‘p"], ["«Ferrum» — temir.", "Temirga boy."], 62, "Tuproqning ona jinslari temir"),
        ch("Okapi qayerda yashaydi?", ["Ekvatorial o‘rmonda", "Cho‘lda", "Muzda"], ["U jirafaning o‘rmondagi qarindoshi.", "Ekvatorial o‘rmonda."], 62, "bo‘yi 80 cm gacha), okapi", fig="p065-okapi"),
        ch("Baobab qaysi zonaning daraxti?", ["Savanna", "Ekvatorial o‘rmon", "Cho‘l"], ["Tanasida suv saqlaydi — quruq fasl uchun.", "Savanna."], 62, "bahaybat baobab", fig="p062-baobab"),
        ch("Qaysi hayvon savannada emas, o‘rmonda yashaydi?", ["Gorilla", "Zebra", "Jirafa"], ["Zebra va jirafa ochiq joyda.", "Gorilla."], 62, "— gorilla, shimpanze, martishka", fig="p064-afrika-hayvonlari"),
    ])

lesson("Afrika cho‘llari va subtropiklari",
    figures=[P("tabiat-zonalari", 63, "r1|0,0,0,74"), P("sahroi-kabir", 57, "r2" + C2), P("velvichiya", 65, "r5" + C), P("velvichiya-bargi", 65, "r3"), P("namib-joyi", 65, "r4")],
    cards=[
        card("Sahroi Kabir", "Yerdagi eng katta cho‘l. Ko‘p qismi qum emas — tosh. Toshloq cho‘l gamada deyiladi.", 64, "Toshloq cho‘llarni mahalliy aholi gamada", fig="p057-sahroi-kabir"),
        card("Tosh ham yoriladi", "Kunduzi 40–50 °C, kechasi 0 °C. Tosh kengayib-torayib yoriladi.", 64, "Tropik cho‘llarda tun bilan kun harorati", rule=True),
        card("Voha", "Cho‘ldagi suvli joy. Unda xurmo o‘sadi, odamlar yashaydi.", 64, "Vohalarda eng keng tarqalgan o‘simlik"),
        card("Velvichiya", "Namib cho‘lidagi ajoyib o‘simlik: bo‘yi 50 cm, bargi 3 m, yoshi 150 yildan ortiq.", 65, "Namib cho‘lida ajoyib velvichiya", figs=["p065-velvichiya", "p065-velvichiya-bargi", "p065-namib-joyi"]),
        card("Subtropiklar", "Eng shimol va janubda bargi qattiq, doim yashil o‘rmonlar: zaytun, kedr, probka emani. Atlasda qishda qor yog‘adi.", 65, "qattiq bargli doimiy yashil o‘rmonlar va butazorlardan", fig="p063-tabiat-zonalari"),
    ],
    examples=[
        ex("Hayvonlar moslashgan", "Cho‘lda ilon va toshbaqa yashaydi, qurbaqa yo‘q. Nega?", ["Ilon va toshbaqa uzoq suvsiz tura oladi.", "Qurbaqa terisi doim nam bo‘lishi kerak."], "Suvsizlikka moslashgani uchun", 64, "Kaltakesak, toshbaqa va ilonlar uzoq"),
        ex("Barg nega qattiq?", "Subtropikda yoz issiq va quruq. Qattiq barg nimaga kerak?", ["Qattiq barg suvni kam bug‘latadi."], "Suvni saqlash uchun", 65, "qattiq bargli doimiy yashil o‘rmonlar va butazorlardan"),
    ],
    qs=[
        ch("Gamada nima?", ["Toshloq cho‘l", "Shamol", "Daraxt"], ["Shamol — samum.", "Toshloq cho‘l."], 64, "Toshloq cho‘llarni mahalliy aholi gamada"),
        ch("Velvichiya qayerda o‘sadi?", ["Namib cho‘lida", "Kongoda", "Atlasda"], ["Afrikaning janubi-g‘arbiy sohili.", "Namib."], 65, "Namib cho‘lida ajoyib velvichiya", fig="p065-velvichiya"),
        ch("Vohada asosan nima o‘sadi?", ["Xurmo", "Archa", "Sholi"], ["Issiqqa chidamli daraxt.", "Xurmo."], 64, "Vohalarda eng keng tarqalgan o‘simlik"),
        num("Kunduzi 48 °C, kechasi 3 °C. Farq necha daraja?", "45", ["48 − 3.", "45."], 64, "Tropik cho‘llarda tun bilan kun harorati", unit="°C", variant=True),
        ch("Atlas tog‘larida qishda nima yog‘adi?", ["Qor", "Faqat qum", "Hech narsa"], ["3 000 m dan tepada sovuq.", "Qor — 2 m gacha."], 65, "Shimoliy subtropikdagi Atlas tog‘larining"),
    ])

lesson("Afrika o‘lkalari, aholisi va bog‘lari",
    figures=[P("olkalar", 67, "r1|0,0,0,82"), P("etosha", 68, "r1"), P("serengeti", 68, "r2"),
             table("olka", ["O‘lka", "Nimasi bilan mashhur"], [["Shimoliy", "Sahroi Kabir, Atlas, Sudan"], ["Markaziy", "Kongo o‘rmonlari"], ["Sharqiy", "Kilimanjaro, yer yorig‘i, ko‘llar"], ["Janubiy", "Namib, Kap tog‘lari, Madagaskar"]])],
    cards=[
        card("To‘rt o‘lka", "Shimoliy, Markaziy, Sharqiy, Janubiy. Sharqiysi eng baland — «materikning tomi».", 66, "ko‘ra to‘rtta yirik tabiiy geografik o‘lkaga", figs=["p067-olkalar", "olka"]),
        card("Aholisi", "2020-yilda 1 mlrd 338 mln kishi. Shimolda yevropeoid, Sahroi Kabirdan janubda negroid irqi vakillari yashaydi.", 66, "1 mlrd 338 mln kishidan ortdi"),
        card("Qayerda zich?", "O‘rta dengiz sohili, Gvineya qo‘ltig‘i va janubi-sharqda. Cho‘l deyarli bo‘sh.", 68, "O‘rta dengiz sohillari, Gvineya qo‘ltig‘i"),
        card("Cho‘l bostirib kelyapti", "Yarim asrda Sahroi Kabir 650 000 km² ga kengaydi. Uni to‘xtatish uchun 1 500 km li o‘rmon ekilyapti.", 68, "cho‘lining maydoni 650 000 km² ga"),
        card("392 ta bog‘ va qo‘riqxona", "Serengeti, Etosha, Ngorongoro. Ularda fil, zebra, karkidon himoya qilinadi.", 68, "maqsadida 392 ta milliy bog‘", figs=["p068-serengeti", "p068-etosha"]),
    ],
    examples=[
        ex("O‘zbekiston bilan solishtiramiz", "Sahroi Kabir 650 000 km² ga kengaygan. O‘zbekiston 449 000 km². Qaysi biri katta?", ["650 000 > 449 000.", "650 : 449 ≈ 1,4."], "Kengaygan qismi 1,4 marta katta", 68, "cho‘lining maydoni 650 000 km² ga"),
        ex("O‘lkani toping", "Sayohatchi vulqon, chuqur ko‘l va yer yorig‘ini ko‘rdi.", ["Yer yorig‘i sharqda."], "Sharqiy Afrika", 66, "Shu sababli o‘lkada tektonik ko‘llar ko‘p", fig="p067-olkalar"),
    ],
    qs=[
        ch("«Materikning tomi» qaysi o‘lka?", ["Sharqiy Afrika", "Shimoliy Afrika", "Markaziy Afrika"], ["Kilimanjaro shu yerda.", "Sharqiy Afrika."], 66, "Sharqiy Afrikani ba‘zan", fig="olka"),
        ch("Pigmeylar qayerda yashaydi?", ["Ekvatorial o‘rmonda", "Sahroi Kabirda", "Atlasda"], ["Past bo‘yli o‘rmon xalqi.", "Ekvatorial o‘rmonda."], 66, "Ekvatorial o‘rmonlarda pigmeylar yashashadi"),
        ch("Cho‘l kengayishini nima to‘xtatadi?", ["Ihota o‘rmonlari", "Yangi zavodlar", "Ko‘proq chorva"], ["Daraxt qumni ushlaydi.", "Ihota o‘rmonlari."], 68, "km bo‘lgan keng ihota o‘rmonlari"),
        ch("Serengeti nima?", ["Milliy bog‘", "Cho‘l", "Daryo"], ["Unda yovvoyi hayvonlar himoya qilinadi.", "Milliy bog‘."], 68, "“Serengeti”, “Rungva”", fig="p068-serengeti"),
        ch("Kongo o‘rmonlari qaysi o‘lkada?", ["Markaziy", "Janubiy", "Shimoliy"], ["Ekvator atrofida.", "Markaziy Afrika."], 66, "Markaziy Afrika Gvineya qo‘ltig‘i", fig="p067-olkalar"),
        ch("Aholi qayerda siyrak?", ["Sahroi Kabirda", "Gvineya qo‘ltig‘ida", "O‘rta dengiz bo‘yida"], ["Suv yo‘q joyda yashash qiyin.", "Sahroi Kabirda."], 68, "Afrika aholisi juda notekis joylashgan"),
    ])

lesson("Atlantika okeani",
    figures=[P("atlantika-tubi", 70, "r1"), ours(O + "m-atlantika.webp"), P("chellenjer", 69, "r1"), P("kusto", 69, "r2"), P("neft-pardasi", 71, "r1"), P("neft-qirgoqda", 71, "r2")],
    cards=[
        card("Beshta materik orasida", "Maydoni 91 mln km² — ikkinchi o‘rin. Shimoldan janubga 12 ming km cho‘zilgan.", 69, "Atlantika okeani beshta materik orasida", fig="m-atlantika"),
        card("Yosh okean", "Gondvana va Lavraziya bo‘linganda paydo bo‘lgan. O‘rtasida 15 000 km li tog‘ tizmasi yotadi.", 70, "shimoldan janubga 15 000 km masofaga", fig="p070-atlantika-tubi"),
        card("Eng chuquri", "Puerto-Riko cho‘kmasi — 8 742 m.", 70, "Okeanning eng chuqur qismi Puerto Riko", rule=True),
        card("Suvi", "Yuzasi +16,5 °C — sovuqroq, chunki Shimoliy Muz okeanidan suv va muz keladi. Lekin sho‘r: 37,5 ‰.", 70, "Okeanning o‘rtacha sho‘rligi (37,5‰)"),
        card("Golfstrim", "Qudratli iliq oqim. Yevropaning qishini yumshatadi.", 71, "Mashhur Golfstrim oqimi okeandagi", fig="m-atlantika"),
        card("O‘rganish va asrash", "«Chellenjer» va Jak Iv Kusto okeanni o‘rgangan. Hozir asosiy xavf — neft pardasi.", 71, "suv yuzasi neft pardasi bilan qoplanib", figs=["p069-chellenjer", "p069-kusto", "p071-neft-pardasi", "p071-neft-qirgoqda"]),
    ],
    examples=[
        ex("Okean kengayadi", "Ikki plita yiliga 2 cm uzoqlashsa, 100 yilda okean qancha kengayadi?", ["2 × 100 = 200 cm."], "2 metr", 70, "litosfera plitalari nazariyasiga ko‘ra, yosh", fig="p070-atlantika-tubi"),
        ex("Norvegiyada port muzlamaydi", "Norvegiya shimolda, lekin portlari qishda ham ochiq. Nega?", ["Golfstrimning davomi u yerga iliq suv olib keladi."], "Iliq oqim tufayli", 71, "Shimoliy Atlantika iliq oqimi Golfstrim", fig="m-atlantika"),
    ],
    qs=[
        ch("Atlantikaning eng chuqur joyi qaysi?", ["Puerto-Riko", "Mariana", "Yava"], ["Mariana — Tinch, Yava — Hind okeanida.", "Puerto-Riko."], 70, "Okeanning eng chuqur qismi Puerto Riko", fig="m-atlantika"),
        ch("Golfstrim qanday oqim?", ["Iliq", "Sovuq", "Suv osti"], ["Yevropani isitadi.", "Iliq."], 71, "Mashhur Golfstrim oqimi okeandagi"),
        ch("Qaysi oqim sovuq?", ["Bengela", "Golfstrim", "Braziliya"], ["Namib cho‘li yonidan o‘tadi.", "Bengela."], 71, "Kanar, Bengela sovuq oqimlari"),
        ch("Okean o‘rtasida nima yotadi?", ["Suv osti tog‘ tizmasi", "Katta materik", "Tekis qum"], ["Rasmda S shaklida ko‘rinadi.", "O‘rta Atlantika tizmasi."], 70, "shimoldan janubga 15 000 km masofaga", fig="p070-atlantika-tubi"),
        ch("Atlantika nechta materik orasida?", ["5", "2", "3"], ["2 ta Amerika, Yevrosiyo, Afrika, Antarktida.", "5."], 69, "Atlantika okeani beshta materik orasida"),
        ch("Neft pardasi nega xavfli?", ["Tirik mavjudotlar nafas ololmaydi", "Suv sho‘r bo‘ladi", "Suv muzlaydi"], ["Neft havoni o‘tkazmaydi.", "Baliq va qushlar nobud bo‘ladi."], 71, "suv yuzasi neft pardasi bilan qoplanib", fig="p071-neft-qirgoqda"),
    ])

lesson("Hind okeani",
    figures=[ours(O + "m-hind.webp"), P("dengiz-toshbaqasi", 73, "r1"), P("meduza", 73, "r2"), P("dengiz-iloni", 73, "r3")],
    cards=[
        card("Geografik o‘rni", "Maydoni 76 mln km², uchinchi o‘rin. Katta qismi Janubiy yarimsharda.", 72, "Okeanning katta qismi janubiy yarimshardadir", fig="m-hind"),
        card("Eng sho‘r okean", "Qizil dengiz — 42 ‰. Bengaliya qo‘ltig‘i kam sho‘r, chunki unga katta daryolar quyiladi.", 72, "Qizil dengiz suvi eng sho‘r (42‰)", rule=True),
        card("Eng chuquri", "Yava (Zond) cho‘kmasi — 7 729 m.", 72, "eng chuqur joyi Yava (Zond) cho‘kmasida", fig="m-hind"),
        card("Shamol oqimni buradi", "Shimolda musson shamoli yozda bir tomonga, qishda teskari esadi. Oqim ham yo‘nalishini o‘zgartiradi.", 72, "Musson shamollari suv harakati yo‘nalishi"),
        card("Hayoti", "Ulkan toshbaqa, dengiz iloni, meduza, akula. Marjon orollari ham bor.", 73, "ulkan dengiz toshbaqalari, dengiz ilonlari", figs=["p073-dengiz-toshbaqasi", "p073-meduza", "p073-dengiz-iloni"]),
        card("Neft okeani", "Fors qo‘ltig‘ida neft ko‘p. Neft tashishda birinchi, shuning uchun ifloslanish xavfi katta.", 73, "Fors qo‘ltig‘ida neft va gaz konlari ko‘p"),
    ],
    examples=[
        ex("Ikki okeanni solishtiramiz", "Atlantika 91 mln, Hind 76 mln km². Farq?", ["91 − 76 = 15."], "15 mln km²", 72, "Maydoni 76 mln km²"),
        ex("Qizil dengiz nega sho‘r?", "Atrofi cho‘l, daryo quyilmaydi. Xulosa?", ["Suv ko‘p bug‘lanadi.", "Chuchuk suv qo‘shilmaydi."], "Tuz to‘planib boradi", 72, "Qizil dengiz suvi eng sho‘r (42‰)", fig="m-hind"),
    ],
    qs=[
        ch("Hind okeanining eng chuqur joyi qaysi?", ["Yava cho‘kmasi", "Mariana cho‘kmasi", "Puerto-Riko cho‘kmasi"], ["7 729 m.", "Yava (Zond)."], 72, "eng chuqur joyi Yava (Zond) cho‘kmasida", fig="m-hind"),
        ch("Hind okeani shimolida oqimni nima o‘zgartiradi?", ["Musson shamoli", "Qalqish", "Zilzila"], ["U faslga qarab yo‘nalishini o‘zgartiradi.", "Musson."], 72, "Musson shamollari suv harakati yo‘nalishi"),
        ch("Bengaliya qo‘ltig‘i nega kam sho‘r?", ["Katta daryolar quyiladi", "Muz ko‘p", "Yomg‘ir yo‘q"], ["Gang chuchuk suv olib keladi.", "Daryolar suyultiradi."], 72, "sho‘rligi eng pasti Bengaliya"),
        ch("Qaysi materik Hind okeani bilan tutashmaydi?", ["Janubiy Amerika", "Afrika", "Avstraliya"], ["U Atlantika va Tinch okean orasida.", "Janubiy Amerika."], 72, "Shimoldan Yevrosiyo bilan tutashgan", fig="m-hind"),
        ch("Neft eng ko‘p qayerda?", ["Fors qo‘ltig‘ida", "Mozambik bo‘g‘izida", "Avstraliya janubida"], ["Arabiston yarimoroli yonida.", "Fors qo‘ltig‘i."], 73, "Fors qo‘ltig‘ida neft va gaz konlari ko‘p"),
        ch("Hindistonga borish yo‘lini ochgan sayohat qachon bo‘lgan?", ["1497–1499", "1919–1921", "1650–1660"], ["Vasko da Gama.", "1497–1499."], 72, "Vasko da Gama (1497–1499)"),
    ])
sys.exit(finish())
