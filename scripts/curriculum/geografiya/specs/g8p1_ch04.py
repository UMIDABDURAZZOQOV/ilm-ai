import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8/"
start("geo-uz-g8-p1", 4, "O‘zbekiston tabiati", "grade8/g8p1-ch04-ozbekiston.json", first=32)
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
uzb, qoshni, tog, suv, qaz = (ours(B + f"m-uzb{x}.webp") for x in ("", "-qoshnilar", "-tog", "-suv", "-qazilma"))
kesim, fasl = P("yer-kesimi", 80, "r1"), P("toshkent-iqlim", 90, "r1")
sarf, iflos = P("suv-sarfi", 97, "93,436,410,612"), P("suv-ifloslanishi", 98, "66,46,451,178")
tur, havo = P("resurs-turlari", 103, "44,46,432,254"), P("havo-ifloslanishi", 103, "50,440,440,612")
okrug = P("tabiiy-okruglar", 106, "r1")
kiyik, qush, yirt = P("kiyiklar", 65, "r1"), P("qushlar", 65, "r2"), P("yirtqichlar", 66, "r1")
yumron, ilon, saks = P("yumronqoziq", 68, "r1"), P("sudraluvchilar", 69, "r1"), P("saksovul", 61, "r1")
baland, artez = ours(B + "m-balandlik.webp"), ours(B + "m-artezian.webp")

lesson("O‘zbekiston qayerda joylashgan?",
    figures=[qoshni, uzb, table("jadval-chekka", ["Chekka nuqta", "Qayerda", "Koordinata"], [["Shimoliy", "Ustyurtning shimoli sharqi", "45°36′ sh. k."], ["Janubiy", "Termiz yonida, Amudaryo", "37°11′ sh. k."], ["G‘arbiy", "Ustyurt platosi", "56°00′ shq. u."], ["Sharqiy", "Farg‘ona vodiysining sharqi", "73°10′ shq. u."]])],
    cards=[
        card("Ikki daryo orasida", "O‘zbekiston O‘rta Osiyoning markazida. Asosan Amudaryo bilan Sirdaryo orasida.", 78, "asosan, Amudaryo bilan Sirdaryo orasida joylashgan", fig="m-uzb", rule=True),
        card("Besh qo‘shni", "Shimolda Qozog‘iston, sharqda Qirg‘iziston, janubi sharqda Tojikiston, janubi g‘arbda Turkmaniston, janubda Afg‘oniston.", 78, "sharqda Qirg‘iziston bilan", fig="m-uzb-qoshnilar", rule=True),
        card("Chekka nuqtalar", "Shimoldan janubga 925 km, g‘arbdan sharqqa 1 400 km.", 78, "biy nuqtasi orasidagi masofa 925 km ga", fig="jadval-chekka"),
        card("Ispaniya bilan bir kenglikda", "Lekin iqlimi boshqacha. Chunki dengiz uzoq.", 78, "Ispaniya, Italiya, Gretsiya kabi mamlakatlar", rule=True),
        card("Tog‘ janubda, ochiqlik shimolda", "Janubdagi tog‘lar iliq va nam havoni to‘sadi. Shimol ochiq — sovuq havo bemalol kiradi.", 78, "iliq havo oqimlarini tog‘lar to‘sib turadi", fig="m-uzb", rule=True),
    ],
    examples=[
        ex("Necha gradusga cho‘zilgan?", "Shimoliy nuqta 45°36′, janubiy nuqta 37°11′. Farqi qancha?", ["45°36′ − 37°11′.", "45 − 37 = 8°, 36 − 11 = 25′."], "8°25′", 78, "shimoliy kenglikdadir", fig="jadval-chekka"),
        ex("Nega qish sovuq?", "O‘zbekiston Italiya bilan bir kenglikda. Nega qishi sovuqroq?", ["Italiya dengiz bo‘yida, dengiz isitib turadi.", "O‘zbekiston materik ichida, shimoli esa ochiq."], "Dengizdan uzoq va shimoldan sovuq havo keladi", 78, "ochiq bo ‘lganligi tufayli sovuq havo oqimi", fig="m-uzb-qoshnilar"),
    ],
    qs=[
        ch("O‘zbekiston asosan qaysi ikki daryo orasida?", ["Amudaryo va Sirdaryo", "Ili va Chu", "Panj va Vaxsh"], ["Xaritadagi ikki yirik daryoni toping.", "Amudaryo va Sirdaryo."], 78, "asosan, Amudaryo bilan Sirdaryo orasida joylashgan", fig="m-uzb"),
        ch("Qaysi davlat bilan chegara Amudaryo orqali o‘tadi va u janubda?", ["Afg‘oniston", "Qozog‘iston", "Qirg‘iziston"], ["Termiz yonida daryo — chegara.", "Afg‘oniston."], 78, "diysida Afg‘oniston bilan (Amudaryo orqali)", fig="m-uzb-qoshnilar"),
        ch("Eng janubiy nuqta qaysi shahar yonida?", ["Termiz", "Nukus", "Andijon"], ["Jadvaldan janubiy nuqtani toping.", "Termiz."], 78, "biy nuqtasi Termiz shahri yonida", fig="jadval-chekka"),
        ch("Qaysi davlat O‘zbekistonga qo‘shni EMAS?", ["Eron", "Tojikiston", "Turkmaniston", "Qozog‘iston"], ["Qo‘shnilar beshta.", "Eron ular orasida yo‘q."], 78, "sharqda Qirg‘iziston bilan", fig="m-uzb-qoshnilar"),
        ch("Hind okeanining nam havosi nega yetib kelmaydi?", ["Tog‘lar to‘sadi", "Cho‘l yutadi", "Daryo to‘sadi"], ["Janubda baland tog‘lar bor.", "Ular havoni to‘sadi."], 78, "iliq havo oqimlarini tog‘lar to‘sib turadi"),
        num("G‘arbdan sharqqa 1 400 km, shimoldan janubga 925 km. Farqi necha km?", "475", ["1 400 − 925.", "475."], 78, "orasidagi masofa esa 1400 km ga", unit="km", variant=True),
    ])

lesson("Maydoni, aholisi va viloyatlari",
    figures=[uzb, qoshni],
    cards=[
        card("448,9 ming km²", "O‘rta Osiyoda uchinchi o‘rin: Qozog‘iston va Turkmanistondan keyin.", 79, "kattaligi jihatidan O‘rta Osiyoda", fig="m-uzb-qoshnilar", rule=True),
        card("Kattami yoki kichik?", "Buyuk Britaniyadan ham, Italiyadan ham katta. Shveysariyadan 10 marta katta.", 79, "Britaniya va Italiya kabi davlatlar hududidan katta"),
        card("Aholisi", "Kitob yozilganda 32,1 mln edi. Hozir 37 milliondan oshgan. O‘rta Osiyoda eng ko‘pi.", 79, "mln dan ortiq kishi yashaydi", rule=True),
        card("14 ta hudud", "12 viloyat, Toshkent shahri va Qoraqalpog‘iston Respublikasi.", 79, "12 viloyat, Toshkent shahri", fig="m-uzb", rule=True),
        card("Mustaqillik", "1991-yil 31-avgustda mustaqil deb e’lon qilindi. Poytaxti — Toshkent.", 79, "avgustda mustaqil deb", rule=True),
    ],
    examples=[
        ex("Zichlikni toping", "Aholi 32,1 mln, maydon 448,9 ming km². 1 km² ga necha kishi to‘g‘ri keladi?", ["Zichlik = aholi : maydon.", "32 100 000 : 448 900 ≈ 71,5."], "Taxminan 72 kishi", 79, "O‘zbekiston maydoni 448,9 ming kv km"),
        ex("Hududlarni sanang", "12 viloyat, 1 respublika, 1 shahar. Jami nechta?", ["12 + 1 + 1 = 14."], "14 ta", 79, "12 viloyat, Toshkent shahri", fig="m-uzb"),
    ],
    qs=[
        ch("Maydoni bo‘yicha O‘zbekiston O‘rta Osiyoda nechanchi?", ["Uchinchi", "Birinchi", "Beshinchi"], ["Oldinda Qozog‘iston va Turkmaniston.", "Uchinchi."], 79, "kattaligi jihatidan O‘rta Osiyoda", fig="m-uzb-qoshnilar"),
        num("O‘zbekistonda nechta viloyat bor?", "12", ["Toshkent shahri va Qoraqalpog‘iston alohida.", "12."], 79, "12 viloyat, Toshkent shahri", unit="ta"),
        ch("Qoraqalpog‘iston mamlakatning qaysi qismida?", ["Shimoli g‘arbida", "Janubida", "Sharqida"], ["Nukusni xaritadan toping.", "Shimoli g‘arbda."], 79, "Qoraqalpog‘iston Respublikasidan iborat", fig="m-uzb"),
        ch("Aholi asosan nima hisobiga ko‘payadi?", ["Tabiiy ko‘payish", "Ko‘chib kelish", "Hudud kengayishi"], ["Tug‘ilganlar vafot etganlardan ko‘p.", "Tabiiy ko‘payish."], 79, "ko‘payish hisobiga o‘sib bormoqda"),
        num("Aholining 51 foizi shaharda. Qishloqda necha foiz?", "49", ["100 − 51.", "49."], 79, "49 foizi esa qishloqlarda yashaydi", unit="%"),
    ])

lesson("Tekisliklar: Ustyurtdan Qizilqumgacha",
    figures=[tog, kesim],
    cards=[
        card("Beshdan to‘rt qismi — tekislik", "78,7 foiz tekislik, 21,3 foiz tog‘ va tog‘ oralig‘i.", 80, "foiz) qismi tekislikdan", fig="m-uzb-tog", rule=True),
        card("G‘arb past, sharq baland", "Kesimga qarang: Ustyurtdan Hazrat Sultongacha yer ko‘tarilib boradi.", 80, "yer yuzasi g‘arb va shimoli g‘arbdan", fig="p080-yer-kesimi", rule=True),
        card("Ustyurt platosi", "Cheti tik jar bilan o‘ralgan. Bu jarlar chink deyiladi.", 80, "ular chinklar deb yuritiladi", fig="m-uzb-tog", rule=True),
        card("Amudaryo deltasi", "Daryo olib kelgan loyqa va qumdan paydo bo‘lgan. Eski o‘zanlar hozir ham bor.", 80, "juda katta delta hosil bo‘lgan"),
        card("Qizilqum — faqat qum emas", "Qum orasida past tog‘lar ham bor: Bo‘kantov, Tomditov, Quljuqtov.", 82, "tekisliklar orasida qad ko‘tarib turibdi", fig="m-uzb-tog"),
        card("Dengizdan ham past joy", "Mingbuloq botig‘i tubi okean sathidan 12 m past.", 82, "Mingbuloq botig‘ining tubi okean sathi- dan", fig="p080-yer-kesimi", rule=True),
    ],
    examples=[
        ex("Kesimni o‘qing", "Kesimda eng past joy va eng baland joy qaysi?", ["Chiziq eng pastga tushgan joy — Mingbuloq.", "Eng yuqori uchi — Hazrat Sulton."], "Mingbuloq va Hazrat Sulton", 80, "Mingbuloq botig‘i bilan Hazrat Sulton", fig="p080-yer-kesimi"),
        ex("Tekislikning maydoni", "Mamlakat 448,9 ming km². Uning 78,7 foizi tekislik. Bu qancha?", ["448,9 · 0,787 ≈ 353."], "Taxminan 353 ming km²", 80, "foiz) qismi tekislikdan"),
    ],
    qs=[
        ch("O‘zbekistonning ko‘p qismi qanday?", ["Tekislik", "Tog‘", "Adir"], ["78,7 foiz.", "Tekislik."], 80, "foiz) qismi tekislikdan", fig="m-uzb-tog"),
        ch("Chink nima?", ["Ustyurt chetidagi tik jar", "Qum tepa", "Daryo irmog‘i"], ["Plato atrofida tik yonbag‘ir bor.", "Bu — chink."], 80, "ular chinklar deb yuritiladi"),
        ch("Yer yuzasi qaysi tomonga ko‘tariladi?", ["Sharq va janubi sharqqa", "G‘arbga", "Shimoli g‘arbga"], ["Tog‘lar sharqda.", "Sharqqa."], 80, "yer yuzasi g‘arb va shimoli g‘arbdan", fig="p080-yer-kesimi"),
        ch("Mingbuloq botig‘i qaysi cho‘lda?", ["Qizilqum", "Qoraqum", "Qarshi cho‘li"], ["Xaritadan nuqtani toping.", "Qizilqum."], 82, "Mingbuloq botig‘ining tubi okean sathi- dan", fig="m-uzb-tog"),
        ch("Bo‘kantov va Tomditov qayerda?", ["Qizilqum ichida", "Farg‘ona vodiysida", "Ustyurtda"], ["Ular cho‘ldagi past tog‘lar.", "Qizilqumda."], 82, "tekisliklar orasida qad ko‘tarib turibdi"),
        num("Hazrat Sulton 4643 m, Mingbuloq tubi −12 m. Balandlik farqi necha metr?", "4655", ["4643 − (−12) = 4643 + 12.", "4655."], 83, "Hazrat Sulton (4643 m) Hisor", unit="m", variant=True),
    ])

lesson("Tog‘lar va tog‘ oralig‘idagi vodiylar",
    figures=[tog, P("orografik", 81, "42,50,408,630", 90)],
    cards=[
        card("Ikki tog‘ tizimi", "Shimoli sharqda G‘arbiy Tyanshan, janubda Hisor-Oloy tarmoqlari.", 82, "Hisor-Oloy tog‘ tizmalarining g‘arbiy", fig="m-uzb-tog", rule=True),
        card("G‘arbiy Tyanshan", "Qorjontov, Ugom, Piskom, Chatqol, Qurama. Katta Chimyon — 3 309 m.", 82, "nomli cho‘qqi bo‘lib, uning balandligi 3309 m", fig="p081-orografik"),
        card("Eng baland cho‘qqi", "Hazrat Sulton, 4 643 m. U Hisor tog‘ida.", 83, "Hazrat Sulton (4643 m) Hisor", fig="m-uzb-tog", rule=True),
        card("Amir Temur darvozasi", "Morguzar va Nurota tog‘larini Sangzor daryosi ochgan tor dara ajratadi.", 82, "daryosining «Amir Temur", fig="p081-orografik"),
        card("Tog‘ orasidagi vodiylar", "Farg‘ona, Chirchiq-Ohangaron, Zarafshon, Surxon-Sherobod. Yeri tekis, daryosi bor — aholi shu yerda zich.", 83, "tog‘ oraliq botiqlarining yer yuzasi deyarli tekis", fig="m-uzb-tog", rule=True),
        card("Miyonqol oroli", "Samarqand yaqinida Zarafshon ikkiga bo‘linadi: Oqdaryo va Qoradaryo. Orasida orol bor.", 83, "15 km ga yaqin Miyonqol orolini"),
    ],
    examples=[
        ex("Vodiyni nima o‘ragan?", "Farg‘ona vodiysi atrofidagi tog‘larni toping.", ["Shimolda Chatqol, g‘arbda Qurama.", "Sharqda Farg‘ona, janubda Oloy va Turkiston tog‘lari."], "To‘rt tomoni tog‘", 82, "g‘arbdan Qurama, shimoldan Chatqol", fig="m-uzb-tog"),
        ex("Cho‘qqilar farqi", "Hazrat Sulton 4 643 m, Katta Chimyon 3 309 m. Farqi?", ["4 643 − 3 309 = 1 334."], "1 334 m", 83, "Hazrat Sulton (4643 m) Hisor"),
    ],
    qs=[
        ch("O‘zbekistonning eng baland cho‘qqisi?", ["Hazrat Sulton", "Katta Chimyon", "Hayotboshi"], ["Uchalasini xaritadan solishtiring.", "Hazrat Sulton — 4643 m."], 83, "Hazrat Sulton (4643 m) Hisor", fig="m-uzb-tog"),
        ch("Chatqol va Qurama qaysi tog‘ tizimiga kiradi?", ["G‘arbiy Tyanshan", "Hisor", "Nurota"], ["Ular shimoli sharqda.", "G‘arbiy Tyanshan."], 82, "sharqiy qismida G‘arbiy Tyanshanning"),
        ch("«Amir Temur darvozasi» nima?", ["Tor dara", "Cho‘qqi", "Ko‘l"], ["Uni Sangzor daryosi o‘ygan.", "Dara."], 82, "daryosining «Amir Temur"),
        ch("Hayotboshi cho‘qqisi qaysi tog‘da?", ["Nurota", "Chatqol", "Bobotog‘"], ["Balandligi 2169 m.", "Shimoliy Nurota."], 82, "tizmasidagi Hayotboshi cho‘qqisining", fig="m-uzb-tog"),
        ch("Oqdaryo va Qoradaryo orasidagi orol?", ["Miyonqol", "Barsakelmas", "Orolqum"], ["U Zarafshon vodiysida.", "Miyonqol."], 83, "15 km ga yaqin Miyonqol orolini"),
        ch("Nega aholi vodiylarda zich?", ["Yeri tekis, suvi bor", "Havosi eng sovuq", "Qumi ko‘p"], ["Dehqonchilikka tekis yer va suv kerak.", "Vodiyda ikkalasi bor."], 83, "tog‘ oraliq botiqlarining yer yuzasi deyarli tekis"),
    ])

lesson("Yer yuzasi qanday paydo bo‘lgan?",
    figures=[ours(B + "m-qatlamlar.webp"), tog, table("jadval-tarix", ["Davr", "Nima bo‘ldi?"], [["Gersin tog‘ burmalanishi", "Baland tog‘lar ko‘tarildi"], ["Yura, bo‘r, paleogen", "Tog‘ yemirildi, dengiz bosdi"], ["Neogen", "Dengiz chekindi, tog‘ qayta ko‘tarildi"], ["Antropogen", "Terrasa va adirlar paydo bo‘ldi"]])],
    cards=[
        card("Ikki katta bo‘lak", "Sharqda harakatchan Tyanshan tog‘lari, g‘arbda tinch Turon plitasi.", 84, "orogeni tarqalgan yerlar va Turon plitasidan", fig="m-uzb-tog", rule=True),
        card("Bu yer dengiz bo‘lgan", "Paleogenda dengiz chuqurligi 200 m dan oshmagan. Tubida qalin qatlam to‘plangan.", 84, "gen davrida chuqurligi 200 metrdan oshmagan", fig="m-qatlamlar", rule=True),
        card("Tog‘ qayta ko‘tarildi", "Neogenda dengiz chekindi. Bir joy ko‘tarilib tog‘, bir joy cho‘kib vodiy bo‘ldi.", 85, "cho‘kkan joylarda esa tog‘ oralig‘idagi botiqlar", fig="jadval-tarix", rule=True),
        card("Adirlar", "Vodiy chetlari ko‘proq ko‘tarilgan. Shunday adirlar hosil bo‘lgan.", 85, "botiqlarning bu qismlarida past tog‘lar"),
        card("Yer hali ham harakatda", "Shuning uchun zilzila bo‘ladi, kuchi 8–9 ballga yetishi mumkin.", 85, "Ularning kuchi 8—9 ballga yetadi", rule=True),
    ],
    examples=[
        ex("Chig‘anoq qayerdan?", "Cho‘lda qoya ichidan dengiz chig‘anog‘i topildi. Nega?", ["Bu yerni bir paytlar dengiz bosgan.", "Chig‘anoq cho‘kindi ichida qolgan."], "Bu joy dengiz tubi bo‘lgan", 84, "larida dengiz va ko‘llar ostida qolib", fig="m-qatlamlar"),
        ex("Tartiblang", "Dengiz, terrasa, gersin tog‘lari — qaysi biri birinchi?", ["Avval gersin tog‘lari.", "Keyin dengiz.", "Oxirida terrasalar."], "Gersin tog‘lari → dengiz → terrasa", 84, "Gersin burmali tog‘ paydo bo‘lish davrida", fig="jadval-tarix"),
    ],
    qs=[
        ch("O‘zbekistonning g‘arbiy tekisligi qaysi tuzilmada?", ["Turon plitasi", "Tyanshan orogeni", "Hind plitasi"], ["Tekislik tinch joyda bo‘ladi.", "Turon plitasi."], 84, "orogeni tarqalgan yerlar va Turon plitasidan", fig="m-uzb-tog"),
        ch("Oxirgi dengiz qaysi davrda bo‘lgan?", ["Paleogen", "Antropogen", "Arxey"], ["Neogenda u chekingan.", "Paleogen."], 85, "harakatlar boshlanganligi sababli paleogen dengizi", fig="jadval-tarix"),
        ch("Farg‘ona vodiysi qanday paydo bo‘lgan?", ["Yer cho‘kkan", "Muz o‘ygan", "Vulqon otilgan"], ["Atrofi ko‘tarilgan, o‘rtasi cho‘kkan.", "Yer cho‘kkan."], 85, "cho‘kkan joylarda esa tog‘ oralig‘idagi botiqlar"),
        ch("Zilzila nimani bildiradi?", ["Yer harakati davom etyapti", "Daryo toshdi", "Shamol kuchaydi"], ["Yer po‘sti hali ham siljiydi.", "Harakat davom etyapti."], 85, "tektonik hara- katlar faol davom etayotganligi"),
        ch("Paleogen dengizi qanday edi?", ["Sayoz, 200 m gacha", "Juda chuqur, 5 km", "Muzlagan"], ["Kitobda: 200 m dan oshmagan.", "Sayoz."], 84, "gen davrida chuqurligi 200 metrdan oshmagan"),
    ])

lesson("Yer osti boyliklari",
    figures=[qaz, table("jadval-qazilma", ["Boylik", "Mashhur konlar"], [["Neft", "Ko‘kdumaloq, Mingbuloq"], ["Gaz", "Sho‘rtan, Muborak"], ["Ko‘mir", "Angren, Sharg‘un, Boysun"], ["Oltin", "Muruntov, Ko‘kpatas"], ["Mis", "Qalmoqqir, Sariqcheku"], ["Fosforit", "Markaziy Qizilqum"]])],
    cards=[
        card("Neft va gaz", "Dengiz cho‘kindisi qalin joyda topiladi: Farg‘ona, Buxoro, Qashqadaryo, Ustyurt.", 85, "Neft va gaz konlari Farg‘ona", fig="m-uzb-qazilma", rule=True),
        card("Ko‘mir", "Angrenda qo‘ng‘ir ko‘mir. Sharg‘unda toshko‘mir: u yaxshiroq yonadi.", 86, "yuqori sifatli Sharg‘un toshko‘mir", fig="m-uzb-qazilma", rule=True),
        card("Oltin", "Muruntov — Qizilqumda. Dunyodagi eng yirik oltin konlaridan biri.", 86, "qumdagi Muruntov, Ko‘kpatas", fig="m-uzb-qazilma", rule=True),
        card("Mis", "Qalmoqqir va Sariqcheku. Ikkalasi Toshkent viloyatida.", 86, "asosiylari Toshkent viloyatidagi", fig="jadval-qazilma", rule=True),
        card("Marmar", "Navoiy teatri va Toshkent metrosi shu marmar bilan bezatilgan.", 86, "Toshkent metrosi bekatlarini"),
    ],
    examples=[
        ex("Nega neft tekislikda?", "Neft ko‘p tekislik va vodiylarda, oltin tog‘ jinslarida. Nega?", ["Neft qalin dengiz cho‘kindisida hosil bo‘ladi.", "Oltin va mis vulqon va yer yoriqlari bilan bog‘liq."], "Paydo bo‘lishi har xil", 84, "rudali, rangli, nodir", fig="m-uzb-qazilma"),
        ex("Xaritani o‘qing", "Qashqadaryo atrofida qanday boyliklar bor?", ["Xaritada: Sho‘rtan, Muborak, Ko‘kdumaloq."], "Gaz va neft", 86, "siylari Sho‘rtan, Muborak", fig="m-uzb-qazilma"),
    ],
    qs=[
        ch("Muruntovda nima qazib olinadi?", ["Oltin", "Ko‘mir", "Neft"], ["U Qizilqumda.", "Oltin."], 86, "qumdagi Muruntov, Ko‘kpatas", fig="m-uzb-qazilma"),
        ch("Qo‘ng‘ir ko‘mir koni qaysi?", ["Angren", "Sho‘rtan", "Qalmoqqir"], ["U Toshkent viloyatida.", "Angren."], 86, "(Angren) qo‘ng‘ir ko‘mir koni", fig="jadval-qazilma"),
        ch("Qalmoqqir qaysi metall bilan mashhur?", ["Mis", "Temir", "Titan"], ["Olmaliq yonida.", "Mis."], 86, "asosiylari Toshkent viloyatidagi", fig="jadval-qazilma"),
        ch("Sho‘rtan va Muborak — bular…", ["gaz konlari", "tuz konlari", "marmar konlari"], ["Qashqadaryoda.", "Gaz."], 86, "siylari Sho‘rtan, Muborak", fig="m-uzb-qazilma"),
        ch("Sharg‘un ko‘mir koni qaysi viloyatda?", ["Surxondaryo", "Navoiy", "Xorazm"], ["Xaritaning janubiga qarang.", "Surxondaryo."], 86, "Surxondaryo viloyatining tog‘li qismida", fig="m-uzb-qazilma"),
        ch("Fosforit konlari qayerda?", ["Markaziy Qizilqumda", "Farg‘onada", "Chatqolda"], ["Undan o‘g‘it olinadi.", "Qizilqumda."], 86, "Uning katta zaxirasi Markaziy Qizilqumda"),
    ])

lesson("O‘zbekiston iqlimi: issiq yoz, sovuq qish",
    figures=[uzb, table("jadval-harorat", ["Joy", "Yillik o‘rtacha", "Yanvar"], [["Toshkent", "+11,9 °C", "+0,9 °C"], ["Termiz", "+17,0 °C", "+2,8 °C"], ["Nukus", "+10,8 °C", "—"], ["Samarqand", "—", "+0,3 °C"], ["Ustyurt", "—", "−10…−11 °C"]])],
    cards=[
        card("Kontinental iqlim", "Dengiz uzoq. Shuning uchun yoz juda issiq, qish sovuq, yog‘in kam.", 87, "rigining ichki qismida joylashganligi tufayli kontinental", fig="m-uzb", rule=True),
        card("Serquyosh o‘lka", "Quyosh shimolda yiliga 2 500–2 800, janubda 3 000–3 100 soat nur sochadi.", 87, "«serquyosh o‘lka» deb ataladi", rule=True),
        card("Qishda sovuq kiradi", "Shimol ochiq. Arktika va Sibir havosi to‘siqsiz keladi.", 88, "Ba‘zan Arktika va Sibir havo massalarining", fig="m-uzb", rule=True),
        card("Yozda o‘z havosi", "Tekislik qizib ketadi va shu yerning o‘zida issiq, quruq Turon havosi paydo bo‘ladi.", 87, "ron tropik havosi shakllanadi"),
        card("Janub iliqroq", "Shimoldan janubga tomon harorat oshadi. Termiz eng iliq.", 88, "Toshkentda +11,9°C, Termizda +17,0°C", fig="jadval-harorat", rule=True),
        card("Rekordlar", "Termizda +50 °C gacha, Ustyurtda −38 °C gacha. Qum yuzi +80 °C gacha qiziydi.", 88, "Termizda +50°C gacha yetadi"),
    ],
    examples=[
        ex("Farqni toping", "Eng yuqori +50 °C, eng past −38 °C. Farqi?", ["50 − (−38) = 88."], "88 °C", 88, "–38°C gacha pasayadi"),
        ex("Tog‘ to‘siq bo‘lganda", "Surxondaryo qishda Ustyurtdan ancha iliq. Nega?", ["U janubda, quyosh baland turadi.", "Tog‘lar shimol sovug‘ini to‘sadi."], "Janubda va tog‘ panasida", 88, "eng past harorat Surxondaryoda", fig="jadval-harorat"),
    ],
    qs=[
        ch("O‘zbekistonning iqlimi qanday?", ["Kontinental", "Dengiz iqlimi", "Ekvatorial"], ["Dengizdan uzoq.", "Kontinental."], 87, "rigining ichki qismida joylashganligi tufayli kontinental", fig="m-uzb"),
        ch("Eng sovuq harorat qayerda kuzatilgan?", ["Ustyurtda", "Termizda", "Farg‘onada"], ["U shimoli g‘arbda, ochiq joyda.", "Ustyurt."], 88, "–38°C gacha pasayadi", fig="jadval-harorat"),
        ch("Yillik o‘rtacha harorati eng yuqori shahar?", ["Termiz", "Toshkent", "Nukus"], ["Jadvalni solishtiring.", "+17,0 — Termiz."], 88, "Toshkentda +11,9°C, Termizda +17,0°C", fig="jadval-harorat"),
        ch("Turon havosi qanday?", ["Issiq va quruq", "Sovuq va nam", "Iliq va nam"], ["U qizigan cho‘lda paydo bo‘ladi.", "Issiq va quruq."], 87, "ron tropik havosi shakllanadi"),
        num("Termiz +17,0, Nukus +10,8 °C. Farqi necha gradus?", "6.2", ["17,0 − 10,8.", "6,2."], 88, "Nukusda +10,8°C", unit="°C", variant=True, fig="jadval-harorat"),
    ])

lesson("Yog‘in va shamollar",
    figures=[uzb, baland, table("jadval-shamol", ["Shamol", "Qayerda", "Tezligi"], [["Bekobod", "Farg‘onadan Mirzacho‘lga", "30–40 m/s"], ["Qo‘qon", "G‘arbdan Farg‘onaga", "15–25 m/s"], ["Afg‘on", "Surxon-Sherobod", "15–20 m/s"], ["Tog‘-vodiy", "Barcha vodiylarda", "Yengil"]])],
    cards=[
        card("Yomg‘ir Atlantikadan", "Nam havoni g‘arbiy shamol olib keladi. Yo‘l uzoq, shuning uchun nami kam.", 88, "Atlantika okeanidan esuvchi", rule=True),
        card("Tekislikda oz, tog‘da ko‘p", "Qizilqumda 100 mm atrofida, adirda 300–550 mm, tog‘da 800–900 mm.", 88, "Ustyurt, Quyi Amudaryo va Qizilqumga", fig="m-balandlik", rule=True),
        card("Bahor va qishda yog‘adi", "Yog‘inning 40 foizi bahorda, 30 foizi qishda tushadi.", 88, "va bahorda (40 foizi) yog‘adi", rule=True),
        card("Bekobod shamoli", "Farg‘ona vodiysidan tor «Xo‘jand» darvozasi orqali o‘tadi. Tor joyda havo tezlashadi.", 89, "bo‘lganda «Xo‘jand» darvozasi", fig="jadval-shamol", rule=True),
        card("Afg‘on shamoli", "Janubi g‘arbdan chang-to‘zon olib keladi. Ekinga zarar qiladi.", 89, "va quruq afg‘on shamoli esib", fig="jadval-shamol"),
        card("Tog‘-vodiy shamoli", "Kunduzi vodiydan tog‘ga, kechasi tog‘dan vodiyga esadi.", 89, "vodiydan tog‘ga, kechasi tog‘dan", fig="jadval-shamol", rule=True),
    ],
    examples=[
        ex("Nega cho‘l quruq?", "Nukusda bug‘lanish yog‘indan 27 marta ko‘p. Bu nimani bildiradi?", ["1 litr yomg‘ir tushsa, 27 litr bug‘lana oladi.", "Demak, suv doim yetmaydi."], "Sug‘orishsiz ekin bo‘lmaydi", 89, "Nukusda 27 marta) ko‘p"),
        ex("Shamol yo‘nalishi", "Soat 14:00. Vodiyda turibsiz. Tog‘-vodiy shamoli qayoqqa esadi?", ["Kunduzi tog‘ yonbag‘ri tez qiziydi, havo ko‘tariladi.", "O‘rniga vodiydan havo boradi."], "Tog‘ga", 89, "vodiydan tog‘ga, kechasi tog‘dan", fig="jadval-shamol"),
    ],
    qs=[
        ch("Yog‘inni asosan qaysi okean havosi keltiradi?", ["Atlantika", "Hind", "Tinch"], ["Nam havo g‘arbdan keladi.", "Atlantika."], 88, "Atlantika okeanidan esuvchi"),
        ch("Eng kam yog‘in qayerga tushadi?", ["Qizilqumga", "Chatqol tog‘lariga", "Hisorga"], ["100 mm atrofida.", "Qizilqum."], 88, "Ustyurt, Quyi Amudaryo va Qizilqumga", fig="m-uzb"),
        ch("Yog‘in eng ko‘p tushadigan fasl?", ["Bahor", "Yoz", "Kuz"], ["40 foizi.", "Bahor."], 88, "va bahorda (40 foizi) yog‘adi"),
        ch("Bekobod shamoli nega kuchli?", ["Tor darvozadan o‘tadi", "Dengizdan keladi", "Muzlikdan tushadi"], ["Tor joyda havo tezlashadi.", "Xo‘jand darvozasi tor."], 89, "bo‘lganda «Xo‘jand» darvozasi", fig="jadval-shamol"),
        ch("Surxondaryoga chang olib keladigan shamol?", ["Afg‘on shamoli", "Bekobod", "Qo‘qon"], ["U janubi g‘arbdan esadi.", "Afg‘on."], 89, "va quruq afg‘on shamoli esib", fig="jadval-shamol"),
        num("Tog‘da 900 mm, cho‘lda 100 mm yog‘in. Necha marta farq?", "9", ["900 : 100.", "9."], 88, "yonbag‘irlariga 800 — 900 mm", unit="marta", variant=True),
    ])

lesson("Yil fasllari",
    figures=[fasl, table("jadval-fasl", ["Fasl", "Qachon boshlanadi? (sutkalik o‘rtacha)"], [["Bahor", "Harorat +5 °C dan oshganda"], ["Yoz", "Harorat +20 °C dan oshganda"], ["Kuz", "Harorat +20 °C dan pasayganda"], ["Qish", "Harorat +5 °C dan pasayganda"]])],
    cards=[
        card("Fasl taqvimga qaramaydi", "Iqlimda fasl harorat bilan aniqlanadi. Bahor fevralda ham kelishi mumkin.", 90, "aslida fevral oyidan, o‘rtacha sutkalik", fig="jadval-fasl", rule=True),
        card("Diagrammani o‘qing", "Doira — fasllar. Qizil bo‘lak eng katta: yoz eng uzun. Ustunlar — yog‘in, chiziq — harorat.", 90, "Toshkent shahrining iqlim", fig="p090-toshkent-iqlim", rule=True),
        card("Qish", "Qish chillasi 25-dekabrdan 5-fevralgacha, 40 kun. Eng sovuq vaqt.", 90, "kunlar «qish chillasi»", rule=True),
        card("Bahor", "Ob-havo tez o‘zgaradi. Kuchli jala tog‘da sel keltiradi.", 90, "tog‘ va tog‘ etaklarida selni"),
        card("Yoz", "Besh oy davom etadi. Yoz chillasi 25-iyundan 5-avgustgacha.", 91, "yoz uzoq besh oy davom etadi", fig="p090-toshkent-iqlim", rule=True),
        card("Issiqlik ham boylik", "225–266 kun sovuq bo‘lmaydi. Shuning uchun paxta, qovun, uzum shirin pishadi.", 91, "hududida 225 — 266 kun", rule=True),
    ],
    examples=[
        ex("Faslni aniqlang", "Mart, sutkalik o‘rtacha harorat +12 °C. Qaysi fasl?", ["+5 dan yuqori, +20 dan past.", "Harorat ko‘tarilib boryapti."], "Bahor", 90, "aslida fevral oyidan, o‘rtacha sutkalik", fig="jadval-fasl"),
        ex("Sentabr — kuzmi?", "10-sentabr, sutkalik o‘rtacha +24 °C. Iqlimda qaysi fasl?", ["Kuz +20 dan pasayganda boshlanadi.", "24 > 20."], "Hali yoz", 91, "lar kuzni o‘rtacha sutkalik harorat", fig="jadval-fasl"),
    ],
    qs=[
        ch("Toshkentda qaysi fasl eng uzun?", ["Yoz", "Bahor", "Qish"], ["Doiradagi eng katta bo‘lakni toping.", "Qizil — yoz."], 91, "yoz uzoq besh oy davom etadi", fig="p090-toshkent-iqlim"),
        num("Iqlimda yoz sutkalik o‘rtacha harorat necha gradusdan oshganda boshlanadi?", "20", ["Jadvalga qarang.", "+20."], 91, "dan oshganda boshlanib", unit="°C", fig="jadval-fasl"),
        ch("Qish chillasi necha kun?", ["40", "20", "90"], ["25-dekabrdan 5-fevralgacha.", "40 kun."], 90, "40 kun)da sodir bo‘ladi"),
        ch("Sel ko‘proq qaysi faslda keladi?", ["Bahorda", "Yozda", "Kuzda"], ["Bahorda jala yog‘adi.", "Bahor."], 90, "tog‘ va tog‘ etaklarida selni"),
        ch("O‘zbekistonda quyoshdan nima olish qulay?", ["Elektr energiya", "Neft", "Ko‘mir"], ["Quyosh ko‘p nur sochadi.", "Elektr."], 91, "uni elektr energiyaga aylantirib"),
    ])

lesson("O‘zbekiston daryolari",
    figures=[suv, P("fandaryo", 51, "r1"), table("jadval-daryo", ["Daryo", "Uzunligi", "Suvi qachon ko‘p?"], [["Zarafshon", "877 km", "Iyun–avgust"], ["Chirchiq", "397 km (Chatqol bilan)", "Mart–iyun"], ["Qashqadaryo", "373 km", "May"], ["Ohangaron", "236 km", "Aprel–may"], ["Surxondaryo", "196 km", "Mart–iyun"]])],
    cards=[
        card("Tog‘da tug‘iladi", "Tog‘da yog‘in ko‘p, bug‘lanish kam. Shuning uchun daryo zich.", 92, "tog‘ va adirlarda daryolar tarmog‘i zich", fig="p051-fandaryo", rule=True),
        card("Dengizga yetmaydi", "Tekislikda suv sug‘orishga ketadi, shimiladi, bug‘lanadi. Hammasi berk havzada.", 92, "Respublikamiz daryolari berk havzaga kiradi", fig="m-uzb-suv", rule=True),
        card("Balandlik suv vaqtini belgilaydi", "4 500 m dan baland boshlansa — yozda to‘ladi. Past tog‘dan boshlansa — bahorda.", 92, "dan baland tog‘lardagi muzliklar", fig="jadval-daryo", rule=True),
        card("Zarafshon", "Zarafshon muzligidan boshlanadi. Suvining deyarli hammasi Tojikistonda yig‘iladi. Amudaryoga yetib bormaydi.", 93, "Zarafshon ilgari Amudaryoga", fig="m-uzb-suv", rule=True),
        card("Chirchiq", "Chatqol va Piskom qo‘shilishidan hosil bo‘ladi. Sirdaryoning sersuv irmog‘i.", 93, "U Chatqol va Piskom daryolarining", fig="m-uzb-suv", rule=True),
        card("Qashqadaryo va Surxondaryo", "Qashqadaryo cho‘lda qurib qoladi. Surxondaryo Amudaryoga quyiladi.", 94, "masofada oqib Amudaryoga kelib", fig="m-uzb-suv"),
    ],
    examples=[
        ex("Zarafshon kimniki?", "Yillik suv 5,4 km³, 5,2 km³ Tojikistonda yig‘iladi. Bu necha foiz?", ["5,2 : 5,4 · 100 ≈ 96."], "Taxminan 96 foiz", 94, "shundan 5,2 km 3 Tojikiston hududida"),
        ex("Yozda qaysi daryo sersuv?", "Avgustda Zarafshon va Ohangaronni solishtiring.", ["Zarafshon muzlikdan: iyun–avgustda to‘ladi.", "Ohangaron qordan: aprel–mayda to‘ladi."], "Zarafshon", 95, "suvlarining salmog‘i katta", fig="jadval-daryo"),
    ],
    qs=[
        ch("Chirchiq qaysi ikki daryodan hosil bo‘ladi?", ["Chatqol va Piskom", "Norin va Qoradaryo", "Panj va Vaxsh"], ["Ular Chorvoqda uchrashadi.", "Chatqol va Piskom."], 93, "U Chatqol va Piskom daryolarining", fig="m-uzb-suv"),
        ch("Muzlikdan to‘yinadigan daryo qaysi?", ["Zarafshon", "Ohangaron", "Sangzor"], ["Suvi yozda ko‘p.", "Zarafshon."], 94, "Zarafshon muz-qorlarning erishidan", fig="jadval-daryo"),
        ch("Surxondaryo qayerga quyiladi?", ["Amudaryoga", "Sirdaryoga", "Orolga"], ["Xaritaning janubiga qarang.", "Amudaryo."], 94, "masofada oqib Amudaryoga kelib", fig="m-uzb-suv"),
        ch("Qashqadaryoning oxiri qayerda?", ["Cho‘lda qurib qoladi", "Kaspiyda", "Sirdaryoda"], ["Muborakka yetmaydi.", "Quriydi."], 94, "boshlanadi va Muborakka yetmasdan"),
        ch("Tog‘ daryosi qishda nega kam muzlaydi?", ["Tez oqadi", "Sho‘r", "Chuqur emas"], ["Nishab katta.", "Tez oqadi."], 93, "tog‘li qismida shiddat bilan oqishi"),
        num("Zarafshon 877, Qashqadaryo 373 km. Farqi necha km?", "504", ["877 − 373.", "504."], 94, "uzunligi 373 km", unit="km", variant=True, fig="jadval-daryo"),
    ])

lesson("Ko‘llar, suv omborlari va yerosti suvlari",
    figures=[suv, artez],
    cards=[
        card("Ko‘llar", "Orol, Aydarko‘l, Arnasoy, Tuzkon, Sudochye. Ko‘pi kichik va daryo bo‘yida.", 96, "Mirzacho‘ldagi Arnasoy, Aydarko‘l", fig="m-uzb-suv"),
        card("Ko‘llar har xil paydo bo‘ladi", "Tog‘da — tektonik, to‘siq va morena ko‘llari. Tekislikda — ko‘pincha dala zovuri suvidan.", 95, "Tog‘lardagi ko‘llar tektonik", rule=True),
        card("Suv ombori nega kerak?", "Qish va bahor suvini yig‘ib, yozda ekinga beradi.", 96, "kuzgi suvlarni to‘plab, yozda ekin", fig="m-uzb-suv", rule=True),
        card("Sizot suvi", "Yerga yaqin suv. Buloq bo‘lib chiqadi yoki quduqdan olinadi.", 96, "bo‘lib oqib chiqadi yoki quduq", fig="m-artezian", rule=True),
        card("Artezian suvi", "Ikki qatlam orasida, bosim ostida. Quduq qazilsa, o‘zi otilib chiqadi. Toza va chuchuk.", 96, "sababli otilib chiqadi", fig="m-artezian", rule=True),
        card("Shifobaxsh suv", "1 500–3 000 m chuqurda +40…+70 °C li mineral suv bor: Chortoq, Chimyon, Toshkent.", 96, "issiq mineral suvlar joylashgan"),
    ],
    examples=[
        ex("Suv o‘zi otildi", "Quduq qazildi, suv nasossiz otilib chiqdi. Bu qanday suv?", ["Suv bosim ostida ekan.", "U ikki suv o‘tkazmas qatlam orasida."], "Artezian suvi", 96, "sababli otilib chiqadi", fig="m-artezian"),
        ex("Suv omborini toping", "Zarafshondagi suv ombori qaysi?", ["Xaritada Zarafshon yonidagi nuqta."], "Kattaqo‘rg‘on", 96, "voq, Kattaqo‘rg‘on, Tuyabo‘g‘iz", fig="m-uzb-suv"),
    ],
    qs=[
        ch("Chorvoq nima?", ["Suv ombori", "Tabiiy ko‘l", "Muzlik"], ["Uni odamlar qurgan.", "Suv ombori."], 96, "havzalari — suv omborlari ham", fig="m-uzb-suv"),
        ch("Bosim ostidagi qatlamlararo suv nima deyiladi?", ["Artezian", "Sizot", "Zovur"], ["U otilib chiqadi.", "Artezian."], 96, "sababli otilib chiqadi", fig="m-artezian"),
        ch("Aydarko‘l qayerda?", ["Mirzacho‘lda", "Ustyurtda", "Surxondaryoda"], ["Xaritaga qarang.", "Mirzacho‘l yonida."], 96, "Mirzacho‘ldagi Arnasoy, Aydarko‘l", fig="m-uzb-suv"),
        ch("Suv ombori suvi asosan qachon ishlatiladi?", ["Yozda", "Qishda", "Kuzda"], ["Yozda ekin suv so‘raydi.", "Yozda."], 96, "kuzgi suvlarni to‘plab, yozda ekin"),
        ch("Qaysi suv yer yuzasiga eng yaqin?", ["Sizot suvi", "Artezian suvi", "Issiq mineral suv"], ["Oddiy quduq suvi.", "Sizot suvi."], 96, "suvlari yer betiga yaqin joylashgan", fig="m-artezian"),
    ])

lesson("Suv qayerga ketadi va uni kim ifloslaydi?",
    figures=[sarf, iflos],
    cards=[
        card("90 foizi dalaga", "Har 10 chelak suvning 9 tasi ekin sug‘orishga ketadi.", 97, "ishlatilayotgan suvlarning 90,1 foizi", fig="p097-suv-sarfi", rule=True),
        card("Daryo elektr ham beradi", "Chorvoq, Xo‘jakent, Farhod, Andijon — suv elektr stansiyalari.", 98, "sadida Chirchiq daryosida — Chorvoq", rule=True),
        card("Eng katta ifloslovchi — dala", "78 foizi sug‘oriladigan yerdan: o‘g‘it va zahar suvga yuviladi.", 98, "suvlarning 78 foizi sug‘oriladigan yerlarga", fig="p098-suv-ifloslanishi", rule=True),
        card("Nima qilish kerak?", "Zovur suvini daryoga quymaslik, zavod suvini tozalash, daryo bo‘yini asrash.", 98, "Daryo yoqalarida sanitar zonalar", rule=True),
        card("Tejash dalada boshlanadi", "Tomchilatib sug‘orish suvni ko‘p tejaydi. Chunki eng ko‘p suv dalada.", 98, "qishloq xo‘jaligida noratsional foydalanish"),
    ],
    examples=[
        ex("Qayerda tejash foydali?", "Dala 90,1, sanoat 2,2 foiz suv oladi. Qayerda 10 foiz tejash ko‘proq foyda beradi?", ["90,1 ning 10 foizi ≈ 9.", "2,2 ning 10 foizi ≈ 0,2."], "Dalada", 97, "ishlatilayotgan suvlarning 90,1 foizi", fig="p097-suv-sarfi"),
        ex("Dala hajmi", "Yiliga 57,8 km³ suv ishlatiladi, 90 foizi dalaga. Bu qancha?", ["57,8 · 0,9 ≈ 52."], "Taxminan 52 km³", 97, "yiliga o‘rtacha 57,781 km 3 suvdan"),
    ],
    qs=[
        ch("Suvning eng ko‘p qismi nimaga sarflanadi?", ["Sug‘orishga", "Sanoatga", "Ichishga"], ["Diagrammada eng katta bo‘lak.", "Sug‘orish."], 97, "ishlatilayotgan suvlarning 90,1 foizi", fig="p097-suv-sarfi"),
        ch("Suvni eng ko‘p nima ifloslaydi?", ["Sug‘oriladigan yerlar", "Sanoat", "Uy xo‘jaligi"], ["78 foiz.", "Sug‘oriladigan yerlar."], 98, "suvlarning 78 foizi sug‘oriladigan yerlarga", fig="p098-suv-ifloslanishi"),
        num("Ifloslanishda dala 78, sanoat 18 foiz. Qolgani (uy xo‘jaligi) necha foiz?", "4", ["100 − 78 − 18.", "4."], 98, "foizi sanoat hissasiga to‘g‘ri", unit="%", fig="p098-suv-ifloslanishi"),
        ch("Farhod GESi qaysi daryoda?", ["Sirdaryoda", "Zarafshonda", "Amudaryoda"], ["Kitobda: Uchqo‘rg‘on va Farhod.", "Sirdaryo."], 98, "Sirdaryoda — Uchqo‘rg‘on, Farhod"),
        ch("Daryoni toza saqlash uchun nima qilinadi?", ["Oqova suv tozalanadi", "Zovur daryoga ulanadi", "Daryo bo‘yiga ferma quriladi"], ["Iflos suv daryoga tushmasligi kerak.", "Tozalanadi."], 98, "lanadigan suvlarni iloji boricha tozalash"),
    ])

lesson("Cho‘l va adir tabiati",
    figures=[saks, yumron, ilon, baland],
    cards=[
        card("To‘rt mintaqa", "Cho‘l, adir, tog‘, yaylov. Yuqoriga chiqqan sari tabiat o‘zgaradi.", 99, "cho‘l, adir, tog‘ va yay- lov", fig="m-balandlik", rule=True),
        card("Cho‘l — 70 foiz", "Tuprog‘i kambag‘al: chirindi 1 foizdan oshmaydi. O‘simlik oz, chirindi ham oz.", 99, "O‘zbekiston hududining 70 foizini", rule=True),
        card("Qurg‘oqchilikka chidamli", "Saksovul, juzg‘un, selin. Ildizi uzun, bargi mayda.", 100, "qumli yerlarda o‘suvchi saksovul", fig="p061-saksovul", rule=True),
        card("Issiqdan yashirinish", "Kunduzi qum +80 °C. Hayvonlar inida yotadi, kechqurun chiqadi.", 100, "bekinib, kech kirishi bilan faollashadi", fig="p068-yumronqoziq", rule=True),
        card("Echkemar", "Eng katta kaltakesak, 1,5 m gacha. Ilon va kaltakesak yeydi.", 100, "eng kattasi echkemar bo‘lib", fig="p069-sudraluvchilar"),
        card("Adir", "400–1 200 m balandda. Bo‘z tuproq unumliroq. Bahorda lola, lalmi bug‘doy.", 100, "Adir mintaqasi. Okean sathidan", fig="m-balandlik", rule=True),
    ],
    examples=[
        ex("Qaysi tuproq unumli?", "Qumli cho‘lda chirindi 0,3–0,6 foiz, adirda 1,5–2,5 foiz. Nega?", ["Adirda yomg‘ir ko‘p, o‘t ko‘p o‘sadi.", "O‘t chirib, chirindi beradi."], "Adirda o‘simlik ko‘p", 100, "chirindi 1,5—2,5 foizni tashkil"),
        ex("Nega sariq rang?", "Cho‘l hayvonlari ko‘pi qum rangida. Bu nima beradi?", ["Yirtqich ularni ko‘rmaydi."], "Yashirinishga yordam beradi", 100, "aksariyatining rangi qum rangidadir", fig="p068-yumronqoziq"),
    ],
    qs=[
        ch("Cho‘l mamlakatning necha foizi?", ["70", "20", "40"], ["Eng katta mintaqa.", "70 foiz."], 99, "O‘zbekiston hududining 70 foizini"),
        ch("Saksovul nega cho‘lda o‘sa oladi?", ["Ildizi chuqurdan suv oladi", "Suv kerak emas", "Muzda yashaydi"], ["Yer ostidagi suvga yetadi.", "Ildizi uzun."], 100, "qurg‘oqchilikka chidamli o‘simliklar", fig="p061-saksovul"),
        ch("Cho‘l hayvoni yozda qachon faol?", ["Kechqurun", "Tushda", "Peshinda"], ["Kunduzi qum juda issiq.", "Kechqurun."], 100, "bekinib, kech kirishi bilan faollashadi", fig="p068-yumronqoziq"),
        ch("Adirdan yuqorida qaysi mintaqa?", ["Tog‘", "Cho‘l", "Dengiz"], ["Tartib: cho‘l, adir, tog‘, yaylov.", "Tog‘."], 99, "cho‘l, adir, tog‘ va yay- lov", fig="m-balandlik"),
        ch("Daryo bo‘yidagi quyuq changalzor nima deyiladi?", ["To‘qay", "Yaylov", "Taqir"], ["Turang‘il, jiyda, qamish o‘sadi.", "To‘qay."], 100, "va b.) to‘qayzorlar joy- lashib"),
    ])

lesson("Tog‘ va yaylov tabiati",
    figures=[yirt, kiyik, baland],
    cards=[
        card("Tog‘ mintaqasi", "1 200 dan 2 800 m gacha. Tuproqda chirindi 4–6 foiz: ancha unumli.", 101, "miqdori 4—6 foizgacha", fig="m-balandlik", rule=True),
        card("Tog‘ o‘rmoni", "Archa, yong‘oq, terak. Bodom, pista, olma ham yovvoyi o‘sadi.", 101, "landliklarida archa, yong‘oq", rule=True),
        card("O‘rmon nimaga kerak?", "Selni to‘xtatadi, tuproqni ushlaydi, havoni tozalaydi.", 101, "sellarning oldini oladi", rule=True),
        card("Hayvonlari", "Qo‘ng‘ir ayiq, silovsin, bo‘ri, burgut, kaklik. Sudraluvchi kam: havo salqin.", 101, "o‘rmon olmaxoni, qo‘ng‘ir ayiq", fig="p066-yirtqichlar"),
        card("Yaylov", "2 700–2 800 m dan baland. Sovuq, nam. Daraxt yo‘q, o‘tloq bor.", 102, "Yaylov mintaqasi 2700—2800 m dan", fig="m-balandlik", rule=True),
        card("Yaylov hayvonlari", "Alqor, tog‘ takasi, sug‘ur va qor barsi.", 102, "muflon, qoplon, qor barsi", fig="p065-kiyiklar"),
    ],
    examples=[
        ex("O‘rmon kesilsa…", "Tog‘ yonbag‘ridagi archalar kesildi. Bahorda nima bo‘ladi?", ["Suvni ushlaydigan ildiz yo‘q.", "Jala tuproqni yuvadi."], "Sel ko‘payadi", 101, "tuproqlarni yuvilib ketishdan saqlaydi"),
        ex("Nega ilon kam?", "Tog‘da ilon va kaltakesak nega cho‘ldagidan kam?", ["Ularning tanasi tashqi issiqlikdan isiydi.", "Tog‘da havo salqin."], "Issiqlik yetmaydi", 101, "Lekin havoning salqinligi tufayli", fig="m-balandlik"),
    ],
    qs=[
        ch("Archa o‘rmonlari qaysi mintaqada?", ["Tog‘", "Cho‘l", "Adir"], ["1400–2500 m.", "Tog‘."], 101, "landliklarida archa, yong‘oq", fig="m-balandlik"),
        ch("O‘rmon seldan qanday saqlaydi?", ["Suv va tuproqni ushlaydi", "Yomg‘irni to‘xtatadi", "Qorni ko‘paytiradi"], ["Ildizlar tuproqni mahkam tutadi.", "Ushlaydi."], 101, "sellarning oldini oladi"),
        ch("Eng yuqori mintaqa qaysi?", ["Yaylov", "Tog‘", "Adir"], ["2700 m dan baland.", "Yaylov."], 102, "Yaylov mintaqasi 2700—2800 m dan", fig="m-balandlik"),
        ch("Qor barsi qayerda yashaydi?", ["Yaylovda", "Cho‘lda", "To‘qayda"], ["Sovuq, baland joyda.", "Yaylov."], 102, "muflon, qoplon, qor barsi"),
        ch("Yaylovda nega daraxt yo‘q?", ["Juda sovuq", "Juda issiq", "Juda sho‘r"], ["Baland joyda yoz qisqa.", "Sovuq."], 102, "landda joylashgan bo‘lib, iqlimi sovuq"),
        ch("Tuprog‘i eng unumli mintaqa qaysi?", ["Tog‘", "Cho‘l", "Taqir yer"], ["Chirindini solishtiring: 4–6 va 0,3–1 foiz.", "Tog‘."], 101, "miqdori 4—6 foizgacha"),
    ])

lesson("Tabiiy boyliklarni asrash",
    figures=[tur, havo, kiyik],
    cards=[
        card("Tugaydigan va tugamaydigan", "Neft tugaydi. Quyosh va shamol tugamaydi.", 102, "tabiiy resurs (boylik) hisoblanadi", fig="p103-resurs-turlari", rule=True),
        card("Tiklanadimi?", "O‘rmon va hayvon asralsa, tiklanadi. Neft va ruda qayta tiklanmaydi.", 103, "Tiklanmaydigan Tiklanadigan", fig="p103-resurs-turlari", rule=True),
        card("Havoni nima buzadi?", "Eng ko‘pi — uglerod oksidi, 51 foiz. Katta shaharda ifloslanishning 80 foizi avtomobildan.", 104, "havosi ifloslanishining 80 foizi", fig="p103-havo-ifloslanishi", rule=True),
        card("Qizil kitob", "Yo‘qolib borayotgan turlar ro‘yxati. Ikki jild: o‘simliklar va hayvonlar.", 105, "ikki jildli «O‘zbekiston", rule=True),
        card("Kimlar bor?", "Jayron, xongul, qoplon, burgut, laylak, Chimyon lolasi.", 105, "sirtlon, qoplon, gepard, xongul", fig="p065-kiyiklar"),
        card("Qo‘riqxona", "U yerda ov ham, daraxt kesish ham taqiqlangan. Turon yo‘lbarsi esa asralmay, yo‘qolib ketgan.", 105, "Turon yo‘lbarsi butunlay yo‘qolib", rule=True),
    ],
    examples=[
        ex("Resurs turini toping", "Ko‘mir va o‘rmon. Qaysi biri tiklanadi?", ["Ko‘mir — yerosti boyligi, tiklanmaydi.", "O‘rmon qayta o‘sadi."], "O‘rmon", 103, "Tiklanmaydigan Tiklanadigan", fig="p103-resurs-turlari"),
        ex("Havoni kim ifloslaydi?", "Uglerod oksidi 51 foiz, u ko‘proq mashinadan chiqadi. Nima yordam beradi?", ["Mashina kamaysa, gaz kamayadi."], "Jamoat transporti va elektromobil", 104, "havosi ifloslanishining 80 foizi", fig="p103-havo-ifloslanishi"),
    ],
    qs=[
        ch("Qaysi biri tugamaydigan resurs?", ["Quyosh energiyasi", "Neft", "Ko‘mir"], ["Sxemaga qarang.", "Quyosh."], 103, "Quyosh radiatsiyasi Atmosfera havosi", fig="p103-resurs-turlari"),
        ch("Havoga eng ko‘p chiqadigan zararli gaz?", ["Uglerod oksidi", "Azot oksidlari", "Oltingugurt qo‘shoksidi"], ["Diagrammada eng katta bo‘lak.", "51 foiz."], 103, "Uglerod oksidi: 51 %", fig="p103-havo-ifloslanishi"),
        ch("Qizil kitob nima uchun kerak?", ["Kamayib ketgan turlarni asrash", "Ov joylarini ko‘rsatish", "Dorilarni sotish"], ["Unda noyob turlar bor.", "Asrash uchun."], 105, "ikki jildli «O‘zbekiston"),
        ch("Butunlay yo‘qolib ketgan hayvon?", ["Turon yo‘lbarsi", "Jayron", "Laylak"], ["Uni endi tabiatda uchratib bo‘lmaydi.", "Turon yo‘lbarsi."], 105, "Turon yo‘lbarsi butunlay yo‘qolib"),
        ch("Tiklanadigan, lekin tugashi mumkin bo‘lgan boylik?", ["O‘simliklar", "Shamol", "Neft"], ["Asralsa o‘sadi, asralmasa tugaydi.", "O‘simliklar."], 103, "Tiklanmaydigan Tiklanadigan", fig="p103-resurs-turlari"),
    ])

lesson("O‘zbekistonning 11 ta tabiiy okrugi",
    figures=[okrug, uzb],
    cards=[
        card("Avval ikki qism", "Tekislik qismi va tog‘li qism. Relyefi, iqlimi, tuprog‘i boshqa-boshqa.", 107, "tekislik qismi hamda tog‘oldi va tog‘", fig="m-uzb", rule=True),
        card("Tekislikda 5 okrug", "Ustyurt, Quyi Amudaryo, Qizilqum, Quyi Zarafshon, Orol.", 107, "4) Quyi Zarafshon, 5) Orol", fig="p106-tabiiy-okruglar", rule=True),
        card("Tog‘li qismda 6 okrug", "Surxondaryo, Qashqadaryo, O‘rta Zarafshon, Mirzacho‘l, Chirchiq-Ohangaron, Farg‘ona.", 107, "1) Surxondaryo, 2) Qashqadaryo", fig="p106-tabiiy-okruglar", rule=True),
        card("Bu viloyat emas", "Okrugni tabiat ajratadi: yer, iqlim, suv, tuproq. Viloyat chegarasini esa odamlar belgilaydi.", 107, "vaqtda tabiiy hududiy komplekslardan iborat", rule=True),
        card("Nega kerak?", "Har joyda nima ekish, nimani asrashni bilish uchun.", 107, "boyliklardan oqilona foydalanib"),
    ],
    examples=[
        ex("Rangdan toping", "Xaritadagi eng katta okrug qaysi?", ["Sariq rang, 8-raqam."], "Qizilqum", 106, "tabiiy geografik okruglari", fig="p106-tabiiy-okruglar"),
        ex("Qaysi qismda?", "Farg‘ona va Ustyurt qaysi qismga kiradi?", ["Farg‘ona tog‘lar orasida.", "Ustyurt — plato, cho‘l."], "Farg‘ona — tog‘li, Ustyurt — tekislik", 107, "4) Quyi Zarafshon, 5) Orol", fig="p106-tabiiy-okruglar"),
    ],
    qs=[
        num("O‘zbekistonda jami nechta tabiiy okrug bor?", "11", ["5 + 6.", "11."], 107, "1) Surxondaryo, 2) Qashqadaryo", unit="ta"),
        ch("Qaysi okrug tekislik qismida?", ["Quyi Amudaryo", "Farg‘ona", "Surxondaryo"], ["U shimoli g‘arbda.", "Quyi Amudaryo."], 107, "4) Quyi Zarafshon, 5) Orol", fig="p106-tabiiy-okruglar"),
        ch("Eng katta okrug qaysi?", ["Qizilqum", "Orol", "Mirzacho‘l"], ["Xaritada sariq.", "Qizilqum."], 106, "tabiiy geografik okruglari", fig="p106-tabiiy-okruglar"),
        ch("Okruglar nimaga qarab ajratiladi?", ["Tabiatiga", "Aholisiga", "Shaharlariga"], ["Relyef, iqlim, suv, tuproq.", "Tabiat."], 107, "vaqtda tabiiy hududiy komplekslardan iborat"),
        ch("Mirzacho‘l qaysi qismga kiradi?", ["Tog‘oldi va tog‘li", "Tekislik", "Hech qaysi"], ["Kitobdagi 6 okrug ro‘yxatida.", "Tog‘oldi va tog‘li."], 107, "1) Surxondaryo, 2) Qashqadaryo"),
        ch("Tog‘ga chiqqan sari tabiat o‘zgaradi. Bu nima deyiladi?", ["Balandlik mintaqalanishi", "Soat mintaqasi", "Delta"], ["Cho‘l, adir, tog‘, yaylov.", "Balandlik mintaqalanishi."], 107, "zgarib boradi va balandlik mintaqalanishi"),
    ])
sys.exit(finish())
