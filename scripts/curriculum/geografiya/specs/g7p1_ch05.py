import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B, O = "geografiya-7/", "geografiya-6/"
start("geo-uz-g7-p1", 5, "Avstraliya, Tinch okean va Antarktida", "grade7/g7p1-ch05-avstraliya.json", first=38)
def P(name, page, box): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True)
C, C2 = "|0,0,0,-14", "|0,0,0,-26"
avs = ours(O + "m-avstraliya.webp")
hayvon = P("avstraliya-hayvonlari", 84, "62,112,540,720")

lesson("Avstraliya: o‘rni va kashf etilishi",
    figures=[avs, P("organilishi", 79, "r1"), P("tasman", 78, "r1"), P("kuk", 78, "r2"), P("flinders", 79, "r2"), P("torres", 79, "r3"),
             table("kim", ["Yil", "Kim", "Nima topgan"], [["1606", "Yanszon", "Keyp York yarimoroli"], ["1606", "Torres", "Torres bo‘g‘izi"], ["1642", "Tasman", "Tasmaniya oroli"], ["1770", "Kuk", "Sharqiy sohil"], ["1798", "Bass", "Bass bo‘g‘izi"]])],
    cards=[
        card("Eng kichik, eng quruq", "Maydoni 7,66 mln km². Unda bitta davlat bor — Avstraliya Ittifoqi.", 78, "Maydoni — 7 mln 659 ming km²", fig="m-avstraliya"),
        card("Butunlay janubda", "«Australius» — janubiy degani. Janubiy tropik materikning o‘rtasidan o‘tadi. Shimolga borsangiz issiq, janubga borsangiz salqin.", 78, "Avstraliya butunlay Janubiy yarimsharda", fig="m-avstraliya", rule=True),
        card("Materik-orol", "Sharqda Tinch okean, qolgan tomonda Hind okeani. Boshqa materiklardan uzoq.", 78, "unga materik–orol nisbatini berishgan"),
        card("Kech topilgan", "1606-yilda Yanszon birinchi bo‘lib qadam qo‘ydi. Tasman orolni, Kuk sharqiy sohilni ochdi.", 78, "materikka Yangi Gollandiya deb nom berdi", figs=["kim", "p079-organilishi", "p078-tasman", "p078-kuk"]),
        card("Nomini kim qo‘ygan?", "1814-yilda Flinders materikni «Avstraliya» deb atadi.", 78, "yilda ingliz kartografi Metyu Flinders", figs=["p079-flinders", "p079-torres"]),
    ],
    examples=[
        ex("Yangi yil plyajda", "Sidneyda Yangi yil qaysi faslda?", ["Avstraliya Janubiy yarimsharda.", "Dekabr–yanvar u yerda yoz."], "Yozda", 78, "Avstraliya butunlay Janubiy yarimsharda"),
        ex("Qiyosiy maydon", "Avstraliya 7,66 mln, Afrika 29,2 mln km². Afrika necha marta katta?", ["29,2 : 7,66 ≈ 3,8."], "Taxminan 3,8 marta", 78, "Maydoni — 7 mln 659 ming km²"),
    ],
    qs=[
        ch("Avstraliya qaysi yarimsharlarda?", ["Janubiy va Sharqiy", "Shimoliy va Sharqiy", "Janubiy va G‘arbiy"], ["Ekvatordan janubda, Grinvichdan sharqda.", "Janubiy va Sharqiy."], 78, "Avstraliya butunlay Janubiy yarimsharda", fig="m-avstraliya"),
        ch("Avstraliyaga birinchi yetgan yevropalik kim?", ["Yanszon", "Kuk", "Kolumb"], ["1606-yil.", "Yanszon."], 78, "kishi niderlandiyalik Wilyam Yanszondir", fig="kim"),
        ch("Shimolga borgan sari Avstraliyada harorat nima bo‘ladi?", ["Ko‘tariladi", "Pasayadi", "O‘zgarmaydi"], ["Shimolda ekvator yaqin.", "Ko‘tariladi."], 78, "Iqlimi shimolga tomon sovib emas"),
        ch("Tasmaniya orolini kim topgan?", ["Abel Tasman", "Flinders", "Magellan"], ["Orol uning nomi bilan ataladi.", "Tasman."], 78, "Tasmaniya orolini kashf qildi", fig="p078-tasman"),
        ch("Avstraliyada nechta davlat bor?", ["1", "5", "20"], ["Avstraliya Ittifoqi.", "Bitta."], 78, "bitta davlat — Avstraliya Ittifoqi"),
    ])

lesson("Avstraliya relyefi va boyliklari",
    figures=[P("avstraliya-tabiiy", 80, "r1"), avs, table("qism", ["Qism", "Qanday"], [["G‘arb", "Yassitog‘lik"], ["Markaz", "Pasttekislik, 100 m gacha"], ["Sharq", "Katta Suvayirg‘ich tizmasi"]])],
    cards=[
        card("Uch qism", "G‘arbda yassitog‘lik, o‘rtada pasttekislik, sharqda tog‘. Hududning 95 foizi tekis.", 79, "Materikning 95% hududi pasttekislik", fig="qism", rule=True),
        card("Tinch platforma", "Avstraliya — Gondvananing bo‘lagi. Kuchli zilzila yo‘q, harakatdagi vulqon ham yo‘q.", 78, "Kuchli zilzilalar kuzatilmaydi, vulqonlar"),
        card("Eng baland va eng past", "Kossyushko — 2 228 m. Eyr ko‘li — dengizdan 16 m past.", 80, "tog‘lari (Kossyushko cho‘qqisi, 2228 m)", fig="p080-avstraliya-tabiiy"),
        card("Yer osti boyliklari", "Temir, boksit, qo‘rg‘oshin, rux, nikel, uran bo‘yicha dunyoda yetakchi. Ko‘mir janubi-sharqda.", 79, "temir va rangli metallar — boksit", fig="p080-avstraliya-tabiiy"),
    ],
    examples=[
        ex("Farqni topamiz", "Kossyushko 2 228 m, Eyr ko‘li −16 m. Farq?", ["2 228 + 16 = 2 244."], "2 244 m", 80, "tog‘lari (Kossyushko cho‘qqisi, 2228 m)"),
        ex("Nega zilzila yo‘q?", "Yaponiyada zilzila ko‘p, Avstraliyada kam. Nega?", ["Yaponiya plitalar chegarasida.", "Avstraliya plitaning o‘rtasida."], "Plita o‘rtasida turgani uchun", 78, "Hind-Avstraliya litosfera plitasining"),
    ],
    qs=[
        ch("Avstraliyaning tog‘lari qayerda?", ["Sharqda", "Markazda", "G‘arbiy sohilda"], ["Katta Suvayirg‘ich tizmasi.", "Sharqda."], 80, "Materikning sharqida uzoq masofaga cho‘zilgan", fig="m-avstraliya"),
        ch("Eng past joyi qaysi?", ["Eyr ko‘li", "Kossyushko", "Tasmaniya"], ["−16 m.", "Eyr ko‘li."], 80, "Markaziy havza deb ham ataladi", fig="p080-avstraliya-tabiiy"),
        num("Hududning 95 foizi tekis. Tog‘lar necha foiz?", "5", ["100 − 95.", "5."], 79, "Materikning 95% hududi pasttekislik", unit="%", variant=True),
        ch("Avstraliya qaysi qadimgi materikning bo‘lagi?", ["Gondvana", "Lavraziya", "Tetis"], ["Afrika va Antarktida ham.", "Gondvana."], 78, "geologik o‘tmishda Gondvana"),
        ch("Avstraliya nimada dunyo yetakchisi?", ["Boksit va temirda", "Olmosda", "Marvaridda"], ["Boksitdan aluminiy olinadi.", "Boksit va temir."], 79, "temir va rangli metallar — boksit"),
    ])

lesson("Avstraliya iqlimi va suvlari",
    figures=[P("avstraliya-iqlimi", 81, "r1|0,0,0,8"), avs, table("iqlim", ["Mintaqa", "Qayerda", "Yog‘in"], [["Subekvatorial", "Shimol", "Yozda ko‘p"], ["Tropik", "O‘rta qism", "Juda kam, faqat sharqi nam"], ["Subtropik", "Janub", "O‘rtacha"], ["Mo‘tadil", "Tasmaniya", "Yil bo‘yi"]])],
    cards=[
        card("Nega quruq?", "Tropik materikning o‘rtasidan o‘tadi: havo bosimi yuqori, bulut kam.", 81, "Materikning deyarli qoq o‘rtasidan janubiy tropik", fig="p081-avstraliya-iqlimi", rule=True),
        card("To‘rt mintaqa", "Subekvatorial, tropik, subtropik, Tasmaniyada mo‘tadil.", 81, "Avstraliya materigida to‘rtta iqlim mintaqalari", fig="iqlim"),
        card("Tog‘ to‘siq bo‘ladi", "Tinch okeandan nam havo keladi, tog‘ uni to‘sadi. Sharqda 2 000 mm, ichkarida 100–500 mm yog‘in.", 82, "Nam tropik iqlim turi, Tinch okean sohilida", fig="p081-avstraliya-iqlimi"),
        card("Kriklar", "Faqat yomg‘irdan keyin oqadigan daryolar. 60 foiz hudud suvi okeanga yetmaydi.", 82, "Materikning 60% maydoni oqmas ichki", rule=True),
        card("Murrey va Darling", "Eng katta daryo sistemasi. Eyr ko‘li faqat yomg‘irda to‘ladi. Chorva yer osti artezian suvini ichadi.", 82, "Materikning eng katta daryo sistemasi Murrey", fig="m-avstraliya"),
    ],
    examples=[
        ex("Tog‘ning ikki tomoni", "Tog‘ sharqida o‘rmon, g‘arbida cho‘l. Nega?", ["Nam havo sharqdan keladi.", "Tog‘ga ko‘tarilib, yomg‘irini shu yerda to‘kadi."], "Tog‘ nam havoni to‘sadi", 82, "Nam tropik iqlim turi, Tinch okean sohilida", fig="p081-avstraliya-iqlimi"),
        ex("Yoz qachon?", "Subekvatorial mintaqada yomg‘ir dekabr–fevralda. Bu qaysi fasl?", ["Janubiy yarimshar.", "Dekabr–fevral — yoz."], "Yoz", 81, "Yozda (dekabr-fevral) ekvatorial havo"),
    ],
    qs=[
        ch("Krik nima?", ["Vaqtincha oqadigan daryo", "Baland tog‘", "Hayvon"], ["Yomg‘irdan keyin oqadi, keyin quriydi.", "Quruq o‘zanli daryo."], 82, "Bular Avstraliyada kriklar"),
        ch("Avstraliyaning ko‘p qismi qaysi mintaqada?", ["Tropik", "Ekvatorial", "Mo‘tadil"], ["O‘rtasidan tropik o‘tadi.", "Tropik."], 81, "Tropik iqlim mintaqasi katta maydonni egallaydi", fig="p081-avstraliya-iqlimi"),
        ch("Eng katta daryo sistemasi qaysi?", ["Murrey–Darling", "Nil", "Kuper-krik"], ["Katta Suvayirg‘ich tizmasidan boshlanadi.", "Murrey–Darling."], 82, "Materikning eng katta daryo sistemasi Murrey"),
        ch("Eng ko‘p yomg‘ir qayerda yog‘adi?", ["Sharqiy sohilda", "Markazda", "G‘arbiy cho‘lda"], ["Tinch okeandan nam keladi.", "Sharqiy sohilda."], 82, "Nam tropik iqlim turi, Tinch okean sohilida"),
        num("Berk havza 60 %, Hind okeani havzasi 33 %. Tinch okean havzasi necha foiz?", "7", ["100 − 60 − 33.", "7."], 82, "7% i Tinch okean", unit="%"),
    ])

lesson("Avstraliya tabiati va hayvonlari",
    figures=[P("avstraliya-zonalari", 83, "r1|0,0,0,71"), hayvon, P("skreb", 82, "r1"), P("ormon-1", 83, "r2" + C), P("ormon-2", 83, "r3"), P("savanna", 88, "363,347,515,474")],
    cards=[
        card("Tabiat zonalari", "Shimol va sharqda o‘rmon va savanna, o‘rtada cho‘l, janubda qattiq bargli o‘rmon.", 82, "Fasliy nam o‘rmonlar materikning shimoli-sharqiy", fig="p083-avstraliya-zonalari"),
        card("Evkalipt vatani", "Evkalipt juda baland o‘sadi va doim yashil. Koala faqat uning bargini yeydi.", 82, "palma, lavr, daraxtsimon paporotniklar", figs=["p083-ormon-1", "p083-ormon-2", "p088-savanna"]),
        card("Skreb", "Cho‘ldagi o‘tib bo‘lmas tikanli changalzor.", 82, "butazorlar (evkalipt, akatsiyadan", fig="p082-skreb"),
        card("Xaltali hayvonlar", "Kenguru, koala, vombat bolasini qornidagi xaltada katta qiladi.", 82, "xaltali ayiq — koala, lirodum, kenguru", fig="p084-avstraliya-hayvonlari", rule=True),
        card("G‘aroyib hayvonlar", "O‘rdakburun va yexidna tuxum qo‘yadi, lekin bolasini sut bilan boqadi. Emu — katta tuyaqush, dingo — yovvoyi it.", 82, "vombatlar, yexidna, dingo iti", fig="p084-avstraliya-hayvonlari"),
    ],
    examples=[
        ex("Nega hayvonlari boshqacha?", "Kenguru faqat Avstraliya tomonda bor. Nega?", ["Materik juda qadim ajralgan.", "Hayvonlar boshqa joyga o‘tolmagan, alohida rivojlangan."], "Materik uzoq vaqt ajralib turgani uchun", 78, "noyob o‘simliklar va xaltali hayvonlar vatani", fig="p084-avstraliya-hayvonlari"),
        ex("«Koala» nega bunday atalgan?", "Bu so‘z «suv ichmayman» degani. Koala suvni qayerdan oladi?", ["Evkalipt bargi sersuv."], "Bargdan", 82, "“Koala” so‘zi suv ichmay"),
    ],
    qs=[
        ch("Qaysi hayvon xaltali?", ["Kenguru", "Emu", "Dingo"], ["Emu — qush, dingo — it.", "Kenguru."], 82, "xaltali ayiq — koala, lirodum, kenguru", fig="p084-avstraliya-hayvonlari"),
        ch("Tuxum qo‘yadigan sutemizuvchi qaysi?", ["O‘rdakburun", "Koala", "Vombat"], ["Yana yexidna ham.", "O‘rdakburun."], 82, "xaltali iblis, o‘rdakburun, yexidna"),
        ch("Skreb nima?", ["Changalzor", "Ko‘l", "Qush"], ["Tikanli buta.", "Changalzor."], 82, "butazorlar (evkalipt, akatsiyadan", fig="p082-skreb"),
        ch("Materik o‘rtasida qaysi zona bor?", ["Cho‘l va chalacho‘l", "Ekvatorial o‘rmon", "Tundra"], ["Yog‘in 100–500 mm.", "Cho‘l."], 82, "Chala cho‘llar va cho‘llar zonasi", fig="p083-avstraliya-zonalari"),
        ch("Koala nima yeydi?", ["Evkalipt bargi", "Baliq", "Go‘sht"], ["U doim daraxtda.", "Evkalipt bargi."], 82, "xaltali ayiq — koala, lirodum, kenguru"),
    ])

lesson("Avstraliya aholisi va o‘lkalari",
    figures=[P("aborigenlar", 85, "r1+r2" + C), P("xaltali-bori", 85, "r3"), P("vombat", 85, "r4"), P("kakadu", 86, "r1"), P("koala", 86, "r2" + C2), P("olkalar", 86, "r3|0,0,0,75")],
    cards=[
        card("Tubjoy aholi", "Aborigenlar yevropaliklardan ming yillar oldin kelgan. Ovchilik va termachilik bilan yashab, tabiatni juda yaxshi bilgan.", 85, "ular bu yerga Janubi-sharqiy Osiyodan kelgan", fig="p085-aborigenlar"),
        card("Hozirgi aholi", "2020-yilda 26 mln kishi. Ko‘pchiligi ko‘chib kelganlarning avlodi, tili ingliz tili.", 85, "ko‘ra, 26 mln kishi yashaydi"),
        card("Sohilda yashaydi", "Aholi janubi-sharq va sharqda. Yarmi Sidney va Melburnda. Markaz deyarli bo‘sh.", 85, "qulay bo‘lgan janubi-sharqiy, sharqiy"),
        card("Yo‘qolgan hayvonlar", "Xaltali bo‘ri yo‘q bo‘lib ketdi, vombat va kengurularning ba’zi turlari kamaydi.", 85, "Kenguruning ba‘zi turlari, xaltali bo‘ri", figs=["p085-xaltali-bori", "p085-vombat"]),
        card("Milliy bog‘lar", "Kakadu, Kossyushko va boshqalar. Tabiatiga ko‘ra materik 7 o‘lkaga bo‘linadi.", 86, "“Kakadu” milliy bog‘i, “Kossyushko”", figs=["p086-kakadu", "p086-koala", "p086-olkalar"]),
    ],
    examples=[
        ex("Zichlikni hisoblaymiz", "26 mln kishi 7,66 mln km² da yashaydi. 1 km² ga necha kishi?", ["26 : 7,66 ≈ 3,4."], "Taxminan 3 kishi", 85, "Materikda aholi zichligi yuqori emas"),
        ex("Quyon muammosi", "Yevropaliklar bir necha quyon olib keldi, ular millionlab ko‘paydi. Nega?", ["Bu yerda ularning yirtqichi kam edi.", "O‘t ko‘p edi."], "Tabiiy dushmani kam bo‘lgani uchun", 85, "juda tez va kuchli darajada o‘zgardi"),
    ],
    qs=[
        ch("Avstraliyaning tubjoy aholisi kim?", ["Aborigenlar", "Inglizlar", "Papuaslar"], ["Papuaslar — Yangi Gvineyada.", "Aborigenlar."], 85, "tubjoy aholi — aborigenlardan", fig="p085-aborigenlar"),
        ch("Aholi qayerda zich?", ["Janubi-sharqda", "Markazda", "Shimoli-g‘arbda"], ["Iqlimi yumshoq.", "Janubi-sharqda."], 85, "qulay bo‘lgan janubi-sharqiy, sharqiy"),
        ch("Qaysi hayvon butunlay yo‘q bo‘lib ketgan?", ["Xaltali bo‘ri", "Koala", "Kenguru"], ["Oxirgisi 1936-yilda o‘lgan.", "Xaltali bo‘ri."], 85, "Kenguruning ba‘zi turlari, xaltali bo‘ri", fig="p085-xaltali-bori"),
        ch("Kakadu nima?", ["Milliy bog‘", "Shahar", "Tog‘"], ["Shimoliy Avstraliyada.", "Milliy bog‘."], 86, "“Kakadu” milliy bog‘i, “Kossyushko”", fig="p086-kakadu"),
        num("Avstraliya nechta tabiiy o‘lkaga bo‘linadi?", "7", ["Xaritada I dan VII gacha.", "7."], 86, "o‘zgacha bo‘lgan 7 ta tabiiy geografik", fig="p086-olkalar"),
    ])

lesson("Tinch okean: eng katta va eng chuqur",
    figures=[P("tinch-okean", 90, "r2" + C), ours(O + "m-tinch.webp"), P("kuk-sayohati", 89, "r1+r2" + C), P("balboa", 90, "r1"), P("magellan", 90, "r3")],
    cards=[
        card("Ulug‘ okean", "180 mln km² — Dunyo okeanining deyarli yarmi. Yer yuzasining uchdan biri.", 89, "sayyoramiz yuzasining 1/3 qismini", fig="m-tinch"),
        card("Aslida tinch emas", "Magellan bo‘ronga uchramay suzgan va shunday atagan. Aslida bu yerda tayfunlar ko‘p.", 90, "Lekin okean sira tinch emas", fig="p090-magellan"),
        card("Kim o‘rgangan?", "1513-yilda Balboa birinchi ko‘rdi. Kuk uch marta sayohat qildi.", 89, "yilda Panama bo‘ynidan o‘tib", figs=["p090-balboa", "p089-kuk-sayohati"]),
        card("Olovli halqa", "Okean chetidagi plitalar to‘qnashgan halqa. Yerdagi zilzila va vulqonlarning ko‘pi shu yerda.", 89, "bu “olovli halqa” da kuchli", fig="p090-tinch-okean", rule=True),
        card("Mariana cho‘kmasi", "11 022 m — Yerning eng chuqur joyi. Chuqur cho‘kmalar okeanning o‘rtasida emas, chetida.", 90, "Bular Mariana (11 022 m)", fig="m-tinch", rule=True),
        card("Suvi va oqimlari", "Eng iliq okean. Kurosio — iliq, Peru va Kaliforniya — sovuq oqim.", 90, "Peru, Kaliforniya sovuq oqimlari"),
    ],
    examples=[
        ex("Everest cho‘kib ketadi", "Jomolungma 8 848 m, Mariana 11 022 m. Tog‘ni unga qo‘ysak, ustida necha metr suv qoladi?", ["11 022 − 8 848 = 2 174."], "2 174 m", 90, "Bular Mariana (11 022 m)"),
        ex("Atakama nega quruq?", "Janubiy Amerikaning g‘arbiy sohili cho‘l. Qaysi oqim sababchi?", ["Sohildan sovuq Peru oqimi o‘tadi.", "Sovuq havo yomg‘ir bermaydi."], "Peru sovuq oqimi", 90, "Peru, Kaliforniya sovuq oqimlari", fig="m-tinch"),
    ],
    qs=[
        ch("Yerning eng chuqur joyi qaysi?", ["Mariana cho‘kmasi", "Yava cho‘kmasi", "Puerto-Riko"], ["11 022 m.", "Mariana."], 90, "Bular Mariana (11 022 m)", fig="m-tinch"),
        ch("Okeanga «Tinch» nomini kim bergan?", ["Magellan", "Balboa", "Kuk"], ["Balboa «Janubiy okean» degan.", "Magellan."], 89, "uni Tinch okean deb atagan", fig="p090-magellan"),
        ch("«Olovli halqa» nima?", ["Vulqon va zilzila hududi", "Iliq oqim", "Issiq cho‘l"], ["Plitalar chegarasi.", "Vulqon va zilzilalar halqasi."], 89, "bu “olovli halqa” da kuchli", fig="p090-tinch-okean"),
        ch("Qaysi oqim iliq?", ["Kurosio", "Peru", "Kaliforniya"], ["Yaponiya yonidan o‘tadi.", "Kurosio."], 90, "Passatlararo qarshi, Kurosiyo"),
        num("Tinch okean 180 mln, Atlantika 91 mln km². Farq necha mln km²?", "89", ["180 − 91.", "89."], 89, "Maydoni 180 mln km²", unit="mln km²", variant=True),
        ch("Tayfun nima?", ["Kuchli shamol, dovul", "Vulqon", "Baliq"], ["Xitoycha «katta shamol».", "Dovul."], 91, "kuchli shamollar — tayfunlar"),
    ])

lesson("Tinch okean hayoti",
    figures=[P("anchous-tridakna", 91, "r1+r2" + C), ours(O + "m-tinch.webp")],
    cards=[
        card("Eng boy hayot", "Okean katta va qadimgi, shuning uchun turlar juda ko‘p. Marjon orollari atrofi eng gavjum.", 91, "marjon orollari yaqinida jonivorlar"),
        card("Mashhur jonivorlar", "Losos, kit, kalmar, mayda baliq anchous va 30 kg gacha chig‘anoq — tridakna.", 91, "Tridakna nomli eng yirik mollyuskalarning", fig="p091-anchous-tridakna"),
        card("Baliqning yarmi", "Dunyoda tutiladigan baliqning yarmi shu okeandan. Sohilida dunyo aholisining yarmi yashaydi.", 91, "ovlanadigan baliqlarning yarmi Tinch okeanga"),
        card("Yo‘qolgan sigir", "Dengiz sigiri XVIII asrda qirib tugatilgan. Hozir kit ovlash cheklangan.", 91, "hayvonlardan dengiz sigiri qirib tashlandi"),
        card("Tabiat mintaqalari", "Shimoliy qutbiydan boshqa hamma mintaqa bor.", 91, "Tinch okeanda shimoliy qutbiy mintaqadan tashqari", fig="m-tinch"),
    ],
    examples=[
        ex("Nega Peru sohilida baliq ko‘p?", "U yerda sovuq suv chuqurdan ko‘tariladi va oziq olib chiqadi. Keyin nima bo‘ladi?", ["Plankton ko‘payadi.", "Uni anchous yeydi."], "Baliq juda ko‘payadi", 91, "yaqinida anchouslar (uzunligi 16 cm"),
        ex("To‘g‘ri ovlash", "Baliqchi mayda baliqni qaytarib suvga tashladi. Nega?", ["Mayda baliq o‘sib, ko‘payishi kerak."], "Baliq tugab qolmasligi uchun", 91, "ayrim biologik turlarining kamayishiga"),
    ],
    qs=[
        ch("Tridakna nima?", ["Ulkan chig‘anoq", "Kit", "Oqim"], ["Og‘irligi 30 kg gacha.", "Mollyuska."], 91, "Tridakna nomli eng yirik mollyuskalarning", fig="p091-anchous-tridakna"),
        ch("Butunlay qirib tugatilgan hayvon qaysi?", ["Dengiz sigiri", "Losos", "Kalmar"], ["XVIII asr oxirida.", "Dengiz sigiri."], 91, "hayvonlardan dengiz sigiri qirib tashlandi"),
        ch("Tinch okeanda qaysi mintaqa yo‘q?", ["Shimoliy qutbiy", "Tropik", "Ekvatorial"], ["Shimolda uni Yevrosiyo va Amerika yopib turadi.", "Shimoliy qutbiy."], 91, "Tinch okeanda shimoliy qutbiy mintaqadan tashqari", fig="m-tinch"),
        ch("Hayot qayerda eng gavjum?", ["Marjon orollari yonida", "Mariana tubida", "Muz ostida"], ["Iliq, sayoz, yorug‘.", "Marjon orollari yonida."], 91, "marjon orollari yaqinida jonivorlar"),
        ch("Dunyo baliq ovining qancha qismi Tinch okeanda?", ["Yarmi", "O‘ndan biri", "Hammasi"], ["Eng katta okean.", "Yarmi."], 91, "ovlanadigan baliqlarning yarmi Tinch okeanga"),
    ])

lesson("Okeaniya orollari",
    figures=[P("okeaniya-xaritasi", 92, "r1"), ours(O + "m-okeaniya.webp"), P("atoll", 95, "r1|-2,-2,-4,-2"), P("vulqon-oroli", 95, "r3|-3,-2,-3,-2"), P("maklay", 92, "r2"), P("maklay-yoli", 92, "r3" + C2),
             table("orol", ["Orol turi", "Misol"], [["Materik", "Yangi Gvineya, Yangi Zelandiya"], ["Vulqon", "Gavayi, Pasxa"], ["Marjon (atoll)", "Mikroneziyaning ko‘p orollari"]])],
    cards=[
        card("7 mingta orol", "Tinch okeanning o‘rta va janubi-g‘arbiy qismidagi orollar. Jami quruqlik 1,3 mln km².", 92, "umumiy maydoni 1,3 mln km²", fig="m-okeaniya"),
        card("Uch guruh", "Melaneziya — qora orollar, Mikroneziya — kichik orollar, Polineziya — ko‘p orollar.", 92, "Melaneziya (yunoncha, melos — qora", fig="p092-okeaniya-xaritasi", rule=True),
        card("Orol qanday paydo bo‘ladi?", "Materikdan ajralib, vulqondan yoki marjonlardan. Halqa shaklidagi marjon oroli — atoll.", 93, "Materik orollari (Yangi Gvineya, Yangi Zelandiya)", figs=["orol", "p095-atoll", "p095-vulqon-oroli"], rule=True),
        card("Mikluxo-Maklay", "Papuaslar orasida 12 yil yashab, ularning hayotini yozgan.", 93, "Mahalliy aholi — papuaslar bilan", figs=["p092-maklay", "p092-maklay-yoli"]),
        card("Eng baland joyi", "Yangi Gvineyadagi Jaya cho‘qqisi — 4 884 m.", 93, "joylashgan Jaya cho‘qqisi (4 884 m)"),
    ],
    examples=[
        ex("Orol turini toping", "Halqa shaklida, o‘rtasida ko‘k suv, balandligi 2–3 m.", ["Vulqon oroli baland bo‘ladi.", "Halqa — marjon."], "Atoll — marjon oroli", 93, "(atoll — yarim yoy yoki yarim doira", fig="p095-atoll"),
        ex("So‘zni ajratamiz", "«Poli» — ko‘p, «mikro» — kichik, «neziya» — orol. Mikroneziya nima degani?", ["Mikro + nesos."], "Kichik orollar", 92, "Mikroneziya (yunoncha, kichik orollar)"),
    ],
    qs=[
        ch("Gavayi orollari qaysi guruhda?", ["Polineziya", "Melaneziya", "Mikroneziya"], ["Pasxa ham shu guruhda.", "Polineziya."], 93, "Polineziyaga Gavayi orollari", fig="p092-okeaniya-xaritasi"),
        ch("Gavayi qanday paydo bo‘lgan?", ["Vulqondan", "Marjondan", "Materikdan ajralib"], ["Hozir ham vulqoni otiladi.", "Vulqon oroli."], 93, "vulqonli orollar (Gavayi, Pasxa", fig="orol"),
        ch("Atoll nima?", ["Halqasimon marjon oroli", "Baland tog‘", "Qayiq"], ["O‘rtasida laguna bo‘ladi.", "Marjon oroli."], 93, "(atoll — yarim yoy yoki yarim doira", fig="p095-atoll"),
        ch("Papuaslar hayotini kim o‘rgangan?", ["Mikluxo-Maklay", "Amundsen", "Vavilov"], ["1871–1882-yillar.", "Mikluxo-Maklay."], 93, "Mahalliy aholi — papuaslar bilan", fig="p092-maklay"),
        ch("Yangi Gvineya qaysi guruhda?", ["Melaneziya", "Polineziya", "Mikroneziya"], ["Avstraliyaning shimolida.", "Melaneziya."], 92, "Melaneziyaga Yangi Gvineya", fig="p092-okeaniya-xaritasi"),
    ])

lesson("Okeaniya tabiati va aholisi",
    figures=[P("sago-palmasi", 93, "r1"), P("non-daraxti", 93, "r2"), P("pandanus", 93, "r3"), P("okeaniya-guli", 93, "r4" + C2), P("papuaslar", 94, "r1"), P("baliqchilar", 94, "r2"), P("dehqon", 94, "r3")],
    cards=[
        card("Iqlimi", "Issiq va nam, lekin okean havoni yumshatadi. Gavayi tog‘ yonbag‘rida 12 500 mm gacha yomg‘ir!", 93, "yiliga 12 500–14 000 mm yog‘in"),
        card("O‘simliklari", "Kokos, sago palmasi, non daraxti, banan, mango, pandanus.", 93, "qimmatlisi kokos va sago palmalari", figs=["p093-sago-palmasi", "p093-non-daraxti", "p093-pandanus", "p093-okeaniya-guli"]),
        card("Sutemizuvchi deyarli yo‘q", "Okeandan o‘tish qiyin. Shuning uchun qush ko‘p: kivi, kazuar, albatros.", 94, "Okeanlar hayvonlarning tarqalishi uchun", rule=True),
        card("Mohir dengizchilar", "Odamlar Janubi-sharqiy Osiyodan qayiqda kelgan. Yangi Gvineyada papuaslar yashaydi.", 94, "Okeaniyaliklar mohir dengizchi", fig="p094-papuaslar"),
        card("Mashg‘uloti", "Kokos, banan, kofe yetishtiradi, baliq tutadi. Nauruda fosforit, Yangi Kaledoniyada nikel bor.", 94, "dehqonchilik, kokos palmalari, banan", figs=["p094-baliqchilar", "p094-dehqon"]),
    ],
    examples=[
        ex("Kivi nega uchmaydi?", "Yangi Zelandiyada yirtqich sutemizuvchi yo‘q edi. Kivi uchishni unutdi. Bog‘liqlik qanday?", ["Qochadigan dushman bo‘lmagan.", "Qanot kerak bo‘lmay qolgan."], "Xavf bo‘lmagani uchun", 94, "Yangi Zelandiyada 3 turdagi kivi"),
        ex("Mushuk keldi", "Orolga mushuk va kalamush keltirildi. Uchmaydigan qushlarga nima bo‘ladi?", ["Ular qocha olmaydi.", "Tuxumi va o‘zi yeb qo‘yiladi."], "Kamayib ketadi", 94, "Orollarga keltirilgan kalamush"),
    ],
    qs=[
        ch("Kivi qayerda yashaydi?", ["Yangi Zelandiyada", "Afrikada", "Antarktidada"], ["Uchmaydigan qush.", "Yangi Zelandiya."], 94, "Yangi Zelandiyada 3 turdagi kivi"),
        ch("Okeaniyada nega sutemizuvchi kam?", ["Okeandan o‘tolmagan", "Juda sovuq", "O‘t yo‘q"], ["Orollar uzoqda.", "Okean to‘sqinlik qilgan."], 94, "Okeanlar hayvonlarning tarqalishi uchun"),
        ch("Yangi Gvineyaning tubjoy aholisi kim?", ["Papuaslar", "Aborigenlar", "Eskimoslar"], ["Aborigenlar — Avstraliyada.", "Papuaslar."], 94, "tubjoy aholisi — papuaslardir", fig="p094-papuaslar"),
        ch("Okeaniya uchun muhim daraxt qaysi?", ["Kokos palmasi", "Archa", "Terak"], ["Mevasidan yog‘, sut, ip olinadi.", "Kokos."], 93, "qimmatlisi kokos va sago palmalari"),
        ch("Nauru oroli nima bilan mashhur?", ["Fosforit", "Olmos", "Ko‘mir"], ["O‘g‘it xomashyosi.", "Fosforit."], 93, "Nauru orolida fosforit konlari"),
    ])

lesson("Antarktida: muz materigining kashf etilishi",
    figures=[P("antarktida-tabiiy", 96, "r1"), P("bellinsgauzen", 96, "r2"), P("lazarev", 96, "r3"), P("amundsen", 97, "r1"), P("skott-guruhi", 97, "r2"), P("qutb-bayrogi", 97, "r3"), P("skott", 97, "r4"), P("stansiya", 97, "r5"), P("sheklton", 97, "r6"), P("organilishi", 98, "r1")],
    cards=[
        card("Qayerda?", "Janubiy qutb atrofida. Maydoni 14 mln km². Arktika — shimol, Antarktika — uning qarama-qarshisi.", 97, "yaxlit muzli materik bo‘lib, maydoni 14 mln", fig="p096-antarktida-tabiiy"),
        card("Antarktida va Antarktika", "Antarktida — materik. Antarktika — materik, orollar va atrofdagi okean birga.", 97, "Antarktika — Antarktida materigi, unga yaqin", rule=True),
        card("1820-yil", "Bellinsgauzen va Lazarev «Vostok» va «Mirniy» kemalarida materikni topdi.", 97, "“Vostok” kemalarida materikni birinchi bo‘lib", figs=["p096-bellinsgauzen", "p096-lazarev", "p098-organilishi"]),
        card("Qutb uchun poyga", "1911-yil 14-dekabrda Amundsen birinchi yetdi. Skott bir oycha keyin bordi, lekin qaytishda halok bo‘ldi.", 97, "dekabrda norvegiyalik R. Amundsen", figs=["p097-amundsen", "p097-qutb-bayrogi", "p097-skott", "p097-skott-guruhi", "p097-sheklton"]),
        card("Hech kimniki emas", "1959-yilgi shartnoma: materik faqat fan va sayyohlik uchun. Olimlar stansiyalarda ishlaydi.", 98, "materikdan faqat ilmiy va turistik", fig="p097-stansiya"),
    ],
    examples=[
        ex("Amundsen nega yutdi?", "Amundsen it chanasida, Skott asosan otda va piyoda yurdi. Qaysi biri sovuqqa mos?", ["It sovuqqa chidamli va qorda yengil.", "Ot qorga botadi."], "It chanasi", 97, "Janubiy qutbni zabt etishga muvaffaq", fig="p097-qutb-bayrogi"),
        ex("Qutbda qaysi tomon shimol?", "Janubiy qutbda turibsiz. Qaysi tomonga yursangiz shimolga ketasiz?", ["Eng janubiy nuqtadasiz."], "Istalgan tomonga", 96, "Janubiy qutbda Quyoshning chiqishi", fig="p096-antarktida-tabiiy"),
    ],
    qs=[
        ch("Antarktidani 1820-yilda kim topgan?", ["Bellinsgauzen va Lazarev", "Amundsen", "Kuk"], ["Kuk yaqin borgan, lekin yetmagan.", "Bellinsgauzen va Lazarev."], 97, "“Vostok” kemalarida materikni birinchi bo‘lib"),
        ch("Janubiy qutbga birinchi kim yetgan?", ["Amundsen", "Skott", "Sheklton"], ["14-dekabr 1911-yil.", "Amundsen."], 97, "dekabrda norvegiyalik R. Amundsen", fig="p097-amundsen"),
        ch("Antarktika nima?", ["Materik va atrofidagi okean", "Faqat bitta orol", "Shimoliy qutb"], ["Antarktida — materikning o‘zi.", "Antarktika kengroq."], 97, "Antarktika — Antarktida materigi, unga yaqin"),
        ch("Antarktida qaysi davlatniki?", ["Hech qaysi", "Norvegiya", "Rossiya"], ["1959-yil shartnomasi.", "Hech qaysi davlatniki emas."], 98, "materikdan faqat ilmiy va turistik"),
        num("1820-yilda topildi, 1911-yilda qutbga yetildi. Necha yil o‘tdi?", "91", ["1911 − 1820.", "91."], 97, "dekabrda norvegiyalik R. Amundsen", unit="yil"),
    ])

lesson("Muz ostidagi materik",
    figures=[P("muz-osti", 99, "r1" + C), P("shelf-muzligi", 98, "r2"), P("nunataklar", 99, "r2" + C), P("antarktida-tabiiy", 96, "r1")],
    cards=[
        card("Eng baland materik", "O‘rtacha balandligi 2 040 m — muz hisobiga. Muz 2 000 m, ba’zi joyda 4 500 m qalin.", 98, "Muzning eng qalin joyi 4 500 m", fig="p099-muz-osti"),
        card("Muz tagida nima bor?", "Tog‘, vodiy va cho‘kmalar. Ko‘p qismi dengiz sathidan past.", 98, "relyefining deyarli 70% i dengiz sathidan", fig="p099-muz-osti"),
        card("Sharqiy va G‘arbiy", "Transantarktida tog‘lari materikni ikkiga bo‘ladi. Erebus — 3 794 m li harakatdagi vulqon.", 98, "Transantarktida tog‘ tizmasi ko‘tarilib", fig="p096-antarktida-tabiiy"),
        card("Aysberg", "Muz asta dengizga siljiydi va sinadi. Suzib yurgan muz tog‘i — aysberg.", 98, "ko‘pincha sinib aysberglar — muztog‘lar", fig="p098-shelf-muzligi", rule=True),
        card("Nunatak", "Muzdan chiqib turgan tog‘ cho‘qqisi.", 99, "fanda nunataklar deb atashadi", fig="p099-nunataklar", rule=True),
        card("Bir vaqtlar o‘rmon bo‘lgan", "Ko‘mir topilgan — demak, bu yerda issiq va daraxtlar bo‘lgan. Hozir qazib olish taqiqlangan.", 98, "issiq, mo‘tadil iqlimlar va qalin daraxtlar"),
    ],
    examples=[
        ex("Aysbergning yashirin qismi", "Aysbergning taxminan 1/10 qismi suv ustida. Ustida 30 m ko‘rinsa, jami balandligi?", ["30 × 10 = 300 m."], "Taxminan 300 m", 98, "ko‘pincha sinib aysberglar — muztog‘lar", fig="p098-shelf-muzligi"),
        ex("Ko‘mir nima deydi?", "Antarktidada toshko‘mir topildi. Bundan qanday xulosa chiqadi?", ["Ko‘mir o‘simlikdan hosil bo‘ladi.", "Materik bir vaqtlar iliq joyda bo‘lgan va siljigan."], "Bu yer oldin iliq bo‘lgan", 98, "issiq, mo‘tadil iqlimlar va qalin daraxtlar"),
    ],
    qs=[
        ch("Nunatak nima?", ["Muzdan chiqqan cho‘qqi", "Pingvin turi", "Shamol"], ["Rasmda muz orasida qora tog‘.", "Cho‘qqi."], 99, "fanda nunataklar deb atashadi", fig="p099-nunataklar"),
        ch("Aysberg qanday hosil bo‘ladi?", ["Muzlik sinib dengizga tushadi", "Yomg‘irdan", "Vulqondan"], ["Muzlik asta siljiydi.", "Cheti sinadi."], 98, "ko‘pincha sinib aysberglar — muztog‘lar"),
        ch("Erebus nima?", ["Vulqon", "Stansiya", "Kema"], ["3 794 m.", "Harakatdagi vulqon."], 99, "Erebus, Desepshen, Berlin vulqonlari"),
        ch("Antarktida nega eng baland materik?", ["Muzi juda qalin", "Tog‘i eng baland", "Dengizi yo‘q"], ["Muzsiz o‘rtacha balandligi past.", "Muz hisobiga."], 98, "relyefining deyarli 70% i dengiz sathidan", fig="p099-muz-osti"),
        ch("Muzning eng qalin joyi necha metr?", ["4 500", "450", "45 000"], ["O‘rtachasi 2 000 m.", "4 500 m."], 98, "Muzning eng qalin joyi 4 500 m"),
    ])

lesson("Antarktida iqlimi va hayoti",
    figures=[P("antarktida-iqlimi", 100, "r1"), P("antarktida-hayvonlari", 101, "r1" + C), P("qush-bozori-1", 102, "r1"), P("qush-bozori-2", 102, "r2"), P("qush-bozori-3", 102, "r3"), P("muzlik-parchalanishi", 102, "r4|0,0,0,24")],
    cards=[
        card("Sovuqlik qutbi", "«Vostok» stansiyasida 1983-yil 21-iyulda −89,2 °C o‘lchangan. Bu Yer rekordi.", 100, "Yerdagi eng sovuq harorat (–89,2 °C)", fig="p100-antarktida-iqlimi"),
        card("Oq muz isinmaydi", "Yozda Quyosh ko‘p tushadi, lekin muz nurning 90 foizini qaytaradi.", 100, "Lekin uning 90% ini qor va muzlar", rule=True),
        card("Shamollar vatani", "Sovuq og‘ir havo markazdan sohilga «oqadi». Tezligi sekundiga 90 m gacha.", 100, "Shamollar oqimi nomini olgan"),
        card("Hayot — sohil va suvda", "Ichkarida deyarli hayot yo‘q. Sohilda pingvinlarning 17 turi, suvda tyulen, ko‘k kit, kasatka.", 101, "Antarktidaning tipik hayvoni — pingvinlar", fig="p101-antarktida-hayvonlari"),
        card("Qush bozori", "Yozda minglab qush sohilga uya quradi.", 101, "Yozda sohillarda qush “bozor”lari", figs=["p102-qush-bozori-1", "p102-qush-bozori-2", "p102-qush-bozori-3"]),
        card("Xavflar", "Iqlim isigani uchun muz eriyapti, okean ko‘tariladi. Ozon qatlami ham yupqalashgan.", 102, "ko‘tarilishiga olib keladi", fig="p102-muzlik-parchalanishi"),
    ],
    examples=[
        ex("Nega oq kiyim salqin?", "Muz nurning 90 % ini qaytaradi, qoya 85 % ini yutadi. Qaysi biri isiydi?", ["Yutgan narsa isiydi."], "Qoya", 100, "qoyalar quyosh issiqligining 85% qismigacha"),
        ex("Oziq zanjiri", "Plankton, ko‘k kit, pingvin, baliq. Hammasi nimaga bog‘liq?", ["Baliq va kit planktonni yeydi.", "Pingvin baliqni yeydi."], "Planktonga", 101, "Antarktida suvlari planktonlarga boy", fig="p101-antarktida-hayvonlari"),
    ],
    qs=[
        ch("Yerdagi eng past harorat qayerda o‘lchangan?", ["«Vostok» stansiyasida", "Sibirda", "Grenlandiyada"], ["−89,2 °C.", "«Vostok»."], 100, "Yerdagi eng sovuq harorat (–89,2 °C)"),
        ch("Pingvin nima qila olmaydi?", ["Uchish", "Suzish", "Baliq tutish"], ["Qanoti eshkakdek.", "Ucha olmaydi."], 101, "Ular uchmaydi, lekin suvda yaxshi suzadi", fig="p101-antarktida-hayvonlari"),
        ch("Muz Quyosh nuriga nima qiladi?", ["Qaytaradi", "Yutadi", "O‘zgartirmaydi"], ["Oq rang nurni qaytaradi.", "90 foizini qaytaradi."], 100, "Lekin uning 90% ini qor va muzlar"),
        ch("Eng yirik hayvon qaysi?", ["Ko‘k kit", "Pingvin", "Tyulen"], ["Uzunligi 33 m gacha.", "Ko‘k kit."], 101, "eng yirik hayvon — ko‘k kitlar"),
        ch("Materik muzi erisa nima bo‘ladi?", ["Okean ko‘tariladi", "Okean quriydi", "Hech narsa"], ["Suv okeanga qo‘shiladi.", "Okean sathi ko‘tariladi."], 102, "ko‘tarilishiga olib keladi", fig="p102-muzlik-parchalanishi"),
        num("Chuchuk suvning necha foizi Antarktida muzida?", "80", ["Qolgan joylarda atigi 20 %.", "80 %."], 101, "chuchuk suvining 80% ga yaqini", unit="%"),
    ])
sys.exit(finish())
