import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B, B5 = "geografiya-6/", "geografiya-5/"
start("geo-uz-g6-p1", 4, "Avstraliya, Tinch okean va Okeaniya", "grade6/g6p1-ch04-avstraliya.json", first=28)
av = ours(B + "m-avstraliya.webp")

lesson("Avstraliyaning o‘rni va relyefi",
    figures=[av, table("qism", ["Qism", "Qanday joy", "Muhim nuqtasi"], [["G‘arb", "Yassitog‘lik, qoldiq tog‘lar", "Zil cho‘qqisi, 1510 m"], ["Markaz", "Past tekislik, 100 m gacha", "Eyr ko‘li, −16 m"], ["Sharq", "Katta Suvayirg‘ich tizmasi", "Kosyushko, 2228 m"]])],
    cards=[
        card("Eng kichik materik", "Maydoni 7 mln 659 ming km². Eng kichik, eng past va eng quruq materik. Unda bitta davlat bor — Avstraliya Ittifoqi.", 67, "yagona davlat — Avstraliya Ittifoqi bor"),
        card("Janubdagi yer", "«Australius» — janubiy degani. Materik butunlay janubiy yarimsharda. Sharqida Tinch okean, qolgan tomonlarida Hind okeani.", 68, "to‘liq janubiy yarimsharda joylashgan", fig="m-avstraliya"),
        card("Kashf etilishi", "1606-yilda niderlandiyalik Yanszon Keyp-York yarimoroliga tushgan. Keyin Torres va Tasman o‘rgangan.", 68, "U 1606- yilda Keyp-York yarimorolini"),
        card("Uch xil relyef", "Materikning 95 % i pasttekislik va yassitog‘lik, 5 % i tog‘. G‘arb — yassitog‘lik, markaz — pasttekislik, sharq — Katta Suvayirg‘ich tizmasi.", 68, "Materikning 95 % hududi pasttekislik va yassi", fig="qism"),
        card("Tinch yer, boy zamin", "Materik qadimgi platformada yotadi: vulqon yo‘q, kuchli zilzila bo‘lmaydi. Boksit, temir, rux, uran ko‘p. Ular yer yuzasiga yaqin, ochiq usulda olinadi.", 68, "Kuchli zilzilalar kuzatilmaydi, vulqonlar umuman yo‘q"),
    ],
    examples=[
        ex("Balandlik farqi", "Kosyushko 2228 m, Eyr ko‘li −16 m. Farq qancha?", ["Manfiy balandlikni qo‘shamiz.", "2228 + 16 = 2244 m."], "2244 m", 69, "Kossyushko cho‘qqisi, 2 228 m", fig="qism"),
        ex("Nega vulqon yo‘q?", "Yaponiyada vulqon ko‘p, Avstraliyada yo‘q. Nega?", ["Vulqon plitalar chegarasida bo‘ladi.", "Avstraliya plita o‘rtasida, mustahkam platformada."], "U qattiq platforma ustida", 68, "Materik asosini qadimgi qattiq va mustahkam platforma"),
    ],
    qs=[
        ch("Avstraliyaning eng baland tog‘i qaysi?", ["Kosyushko", "Kilimanjaro", "Akonkagua", "Denali"], ["U Avstraliya Alp tog‘larida, 2228 m.", "Bu — Kosyushko."], 69, "Kossyushko cho‘qqisi, 2 228 m", fig="m-avstraliya"),
        ch("Avstraliyaning sharqida nima joylashgan?", ["Katta Suvayirg‘ich tizmasi", "Katta Viktoriya cho‘li", "And tog‘lari"], ["Xaritaning o‘ng tomoniga qarang.", "U yerda tog‘ tizmasi bor."], 69, "Katta Suvayirg‘ich tizmasini hosil qi", fig="m-avstraliya"),
        ch("Avstraliyada nechta davlat bor?", ["Bitta", "Uchta", "O‘nta", "Davlat yo‘q"], ["Butun materikni bitta davlat egallagan.", "Avstraliya Ittifoqi."], 67, "yagona davlat — Avstraliya Ittifoqi bor"),
        ch("Avstraliyani g‘arbdan qaysi okean o‘rab turadi?", ["Hind", "Atlantika", "Tinch", "Shimoliy Muz"], ["Tinch okean sharqda.", "G‘arbda Hind okeani."], 68, "janubdan Hind okeani, sharqdan Tinch okean", fig="m-avstraliya"),
        num("Avstraliya materigi yevropaliklar tomonidan nechanchi yilda kashf etilgan?", "1606", ["Yanszon Keyp-Yorkka tushgan yil.", "1606-yil."], 68, "U 1606- yilda Keyp-York yarimorolini"),
        ch("Nega Avstraliyada rudani qazish arzon?", ["Yer yuzasiga yaqin yotadi", "Dengiz tubida yotadi", "Vulqonlar chiqarib beradi"], ["Chuqur shaxta kerak emas.", "Ochiq usulda qaziladi."], 68, "ular arzon — ochiq usulda qazib olinadi"),
    ])

lesson("Avstraliya iqlimi, suvlari va tabiati",
    figures=[pic(B + "p072-avstraliya-hayvonlari.webp", 72, "64,49,452,230", raw=True), av,
             table("zona", ["Zona", "O‘simlik", "Hayvon"], [["Nam o‘rmon", "Evkalipt, palma, paporotnik", "Koala, o‘rdakburun, to‘ti"], ["Savanna", "Evkalipt, akatsiya, baland o‘t", "Kenguru, vombat"], ["Cho‘l", "Skreb — tikanli changalzor", "Dingo, emu, ilonlar"]])],
    cards=[
        card("Eng quruq materik", "Yog‘in Afrikadagidan besh baravar kam. Sharqdan nam shamol keladi, lekin uni Katta Suvayirg‘ich tizmasi to‘sadi.", 70, "Avstraliya Yeri- mizdagi eng qurg‘oqchil materik", fig="m-avstraliya"),
        card("To‘rt iqlim mintaqasi", "Shimolda subekvatorial, o‘rtada tropik, janubda subtropik, Tasmaniyada mo‘tadil. Yoz dekabr–fevralda bo‘ladi.", 70, "Avstraliya materigida to‘rtta iqlim min"),
        card("Kriklar", "Krik — quruq daryo o‘zani. Suv faqat yomg‘irdan keyin keladi va tez qurib qoladi. Eng katta doimiy daryo — Murrey va irmog‘i Darling.", 71, "Daryolarning quruq o‘zanlari kriklar deb ataladi", fig="m-avstraliya"),
        card("Tabiat zonalari", "Avstraliya cho‘l egallagan maydon ulushi bo‘yicha birinchi, o‘rmon bo‘yicha oxirgi. O‘tib bo‘lmas tikanli butazor — skreb.", [71, 72], ["cho‘l zonasi egallagan hududlar bo‘yicha birinchi", "changalzorlarni — skreblarni"], fig="zona"),
        card("Ajoyib hayvonlar", "Kenguru va koala bolasini xaltasida olib yuradi. O‘rdakburun va yexidna esa tuxum qo‘yib, bolasini sut bilan boqadi.", [71, 74], ["Tropik o‘rmonlarda xaltali ayiq — koala", "Tuxumdan bola ochib, suti bilan boqadigan"], fig="p072-avstraliya-hayvonlari"),
    ],
    examples=[
        ex("Qaysi oy issiq?", "Sidneyda yanvar issiqmi yoki sovuqmi?", ["Avstraliya janubiy yarimsharda.", "U yerda yoz dekabr–fevralda."], "Issiq, yoz", 70, "Yozda (dekabr-fevral)"),
        ex("Tog‘ to‘sig‘i", "Katta Suvayirg‘ich tizmasining qaysi tomoni yomg‘irli?", ["Shamol okeandan — sharqdan esadi.", "Bulut tog‘ga urilib, sharqda yog‘adi."], "Sharqiy tomoni", 70, "tizmasining sharqiy yonbag‘irlariga yog‘in", fig="m-avstraliya"),
    ],
    qs=[
        ch("Krik nima?", ["Quruq daryo o‘zani", "Tikanli butazor", "Baland tog‘", "Sho‘r dengiz"], ["Tikanli butazor — skreb.", "Quruq o‘zan — krik."], 71, "Daryolarning quruq o‘zanlari kriklar deb ataladi"),
        ch("Tuxum qo‘yadigan sutemizuvchi qaysi?", ["O‘rdakburun", "Kenguru", "Koala"], ["Kenguru va koala tirik tug‘adi.", "O‘rdakburun tuxum qo‘yadi."], 74, "(o‘rdakburun va yexidna)", fig="p072-avstraliya-hayvonlari"),
        ch("Avstraliyaning eng katta daryo tizimi qaysi?", ["Murrey–Darling", "Nil", "Missisipi", "Amazonka"], ["U janubi-sharqda oqadi.", "Murrey va irmog‘i Darling."], 71, "Murrey va uning yirik irmog‘i Darlingdan", fig="m-avstraliya"),
        ch("Eyr ko‘li qanday ko‘l?", ["Oqmas va sho‘r", "Oqar va chuchuk", "Muzlik ko‘li"], ["Undan daryo chiqmaydi, suv bug‘lanadi.", "Tuz qoladi — ko‘l sho‘r."], 71, "Ular juda sho‘rlangan. Ko‘llar"),
        ch("Tasmaniya qaysi iqlim mintaqasida?", ["Mo‘tadil", "Ekvatorial", "Tropik"], ["U eng janubda, g‘arbiy shamollar yo‘lida.", "Mo‘tadil mintaqa."], 71, "mo‘tadil iqlim mintaqasi asosiy qismini egallaydi"),
        ch("Avstraliyaga xos daraxt qaysi?", ["Evkalipt", "Baobab", "Archa"], ["Koala uning bargini yeydi.", "Evkalipt."], 71, "paporotniklar , evkaliptlar ko‘p uch", fig="zona"),
    ])

lesson("Avstraliya aholisi",
    figures=[ours(B + "m-aholi-zich.webp"), av],
    cards=[
        card("Aborigenlar", "Avstraliyaning tub aholisi — aborigenlar. Ular ov qilib, o‘simlik terib yashagan. Yevropaliklar kelgach, ularni quruq yerlarga siqib chiqargan.", 73, "Aborigenlar ovchilik, termachilik bilan kun"),
        card("Hozirgi aholi", "Ko‘pchilik — yevropaliklar avlodi, ingliz tilida gaplashadi. Aholining deyarli yarmi ikki shaharda: Sidney va Melburnda yashaydi.", [67, 73], ["ikkita shaharda (Sidney, Melburn)", "ingliz tilida so‘zlashuvchi avstraliyaliklardan iborat"]),
        card("Qayerda zich?", "Aholi zichligi juda past. Odamlar sharq, janubi-sharq va janubi-g‘arb chekkalarida to‘plangan, chunki ichkari cho‘l.", 73, "Aholining ko‘p qismi materikning yashash uchun qulay", fig="m-aholi-zich"),
        card("Tabiat o‘zgardi", "Ov va ekinzor tufayli ko‘p hayvon kamaydi. O‘rmon o‘rnida bug‘doyzor va uzumzor paydo bo‘ldi — bu antropogen landshaft, ya‘ni odam yaratgan tabiat.", 73, "lar — bug‘doyzorlar, uzumzorlar, zaytunzorlar egallagan"),
    ],
    examples=[
        ex("Shahar tanlaymiz", "Nega yirik shaharlar materik markazida emas?", ["Markaz — cho‘l, suv yo‘q.", "Sharqiy sohilda yomg‘ir va port bor."], "Markaz quruq, sohil qulay", 73, "Aholining ko‘p qismi materikning yashash uchun qulay", fig="m-avstraliya"),
        ex("Tabiiymi, antropogenmi?", "Evkalipt o‘rmoni va uzumzor. Qaysi biri antropogen?", ["Uzumzorni odam ekkan.", "O‘rmon o‘zi o‘sgan."], "Uzumzor", 73, "lar — bug‘doyzorlar, uzumzorlar, zaytunzorlar egallagan"),
    ],
    qs=[
        ch("Avstraliyaning tub aholisi kimlar?", ["Aborigenlar", "Eskimoslar", "Maorilar", "Inklar"], ["Maorilar Yangi Zelandiyada yashaydi.", "Avstraliyada — aborigenlar."], 73, "Aborigenlar ovchilik, termachilik bilan kun"),
        ch("Avstraliyada aholi qayerda zich?", ["Janubi-sharqda", "Markazda", "Shimoli-g‘arbda"], ["Iqlim yumshoq va suv bor joyni toping.", "Bu — janubi-sharq."], 73, "Aholining ko‘p qismi materikning yashash uchun qulay", fig="m-aholi-zich"),
        ch("Ko‘pchilik avstraliyaliklar qaysi tilda gaplashadi?", ["Ingliz", "Ispan", "Portugal", "Arab"], ["Ko‘chib kelganlarning ko‘pi ingliz.", "Ingliz tili."], 73, "ingliz tilida so‘zlashuvchi avstraliyaliklardan iborat"),
        ch("Antropogen landshaft nima?", ["Inson o‘zgartirgan tabiat", "Vulqon yaratgan yer", "Odam bormagan o‘rmon"], ["«Antropos» — odam.", "Odam yaratgan yoki o‘zgartirgan joy."], 73, "bo‘lgan sharqiy va janubi-sharqiy qismlarida"),
        ch("Milliy bog‘lar nima uchun tuziladi?", ["Kamyob o‘simlik va hayvonni saqlash uchun", "Shahar qurish uchun", "Ruda qazish uchun"], ["Ayrim kengurular yo‘qolish arafasida.", "Bog‘da ular himoyada."], 74, "milliy bog‘lar va qo‘riqxonalar bunyod etilgan"),
        ch("Avstraliyaning ikki eng yirik shahri qaysi?", ["Sidney va Melburn", "Qohira va Lagos", "London va Parij"], ["Aholining yarmiga yaqini shu yerda.", "Sidney va Melburn."], 67, "ikkita shaharda (Sidney, Melburn)"),
    ])

lesson("Tinch okean",
    figures=[ours(B + "m-tinch.webp"), table("chuqur", ["Cho‘kma", "Chuqurligi"], [["Mariana", "11 022 m"], ["Tonga", "10 882 m"], ["Kermadek", "10 047 m"], ["Kuril-Kamchatka", "9 783 m"]])],
    cards=[
        card("Eng katta okean", "Maydoni 180 mln km² — Yer yuzining uchdan biridan ko‘p. Uni beshta materik o‘rab turadi. Eng keng joyi ekvatorda.", 75, "Eng keng joyi ekvatorda va uning atrofida", fig="m-tinch"),
        card("Nomi qayerdan?", "1513-yilda Balboa uni ko‘rib, Janubiy okean degan. Magellan 1520–1521-yillarda bo‘ronsiz suzib o‘tib, Tinch okean deb atagan.", 75, "davrida uni Tinch okean deb atagan"),
        card("«Olovli halqa»", "Okean chetlarida vulqonlar va kuchli zilzilalar ko‘p. Sababi — Tinch okean plitasi yiliga 10 sm dan tez siljiydi.", 76, "da kuchli va halokatli zilzilalar, vulqon"),
        card("Eng chuqur joy", "Mariana cho‘kmasi — 11 022 m. Chuqurligi 10 km dan ortiq beshta botiqning hammasi shu okeanda.", 76, "Bular Mariana (11 022 m), Tonga (10 882 m)", fig="chuqur"),
        card("Iqlimi va hayoti", "Bu eng iliq okean: ekvatorda suv 28–29 °C. Okeandagi jonzotlarning yarmi, ovlanadigan baliqning ham yarmi shu yerda. G‘arbida tayfunlar esadi.", [76, 77], ["harorati yil davomida 28 — 29 °C", "tirik organizmlarning yarmi shu okeanga"]),
    ],
    examples=[
        ex("Everest sig‘adimi?", "Jomolungma 8848 m. Uni Mariana cho‘kmasiga qo‘ysak, ustida necha metr suv qoladi?", ["11 022 − 8848 = 2174."], "2174 m", 76, "Bular Mariana (11 022 m), Tonga (10 882 m)", fig="chuqur"),
        ex("Plita qancha siljiydi?", "Plita yiliga 10 sm siljisa, 1000 yilda qancha yo‘l yuradi?", ["10 sm × 1000 = 10 000 sm.", "Bu 100 m."], "100 m", 76, "Uning yillik siljish tezligi 10 sm dan katta"),
    ],
    qs=[
        ch("Dunyodagi eng chuqur joy qaysi?", ["Mariana cho‘kmasi", "Tonga cho‘kmasi", "Puerto-Riko cho‘kmasi", "Yava cho‘kmasi"], ["Chuqurligi 11 022 m.", "Bu — Mariana."], 76, "Bular Mariana (11 022 m), Tonga (10 882 m)", fig="m-tinch"),
        ch("Okeanga «Tinch» nomini kim bergan?", ["Magellan", "Balboa", "Kolumb", "Kuk"], ["Balboa Janubiy okean degan.", "Magellan — Tinch okean."], 75, "davrida uni Tinch okean deb atagan"),
        ch("«Olovli halqa» nimasi bilan mashhur?", ["Vulqon va zilzila", "Issiq cho‘llar", "Muzliklar"], ["U plitalar chegarasi bo‘ylab o‘tadi.", "Vulqon va zilzilalar ko‘p."], 76, "da kuchli va halokatli zilzilalar, vulqon"),
        ch("Qaysi materik Tinch okean bo‘yida emas?", ["Afrika", "Avstraliya", "Janubiy Amerika", "Antarktida"], ["Afrika Atlantika va Hind okeani orasida.", "Demak, Afrika."], 75, "Okeanni beshta materik chegaralab turadi", fig="m-tinch"),
        ch("Tayfun nima?", ["Kuchli shamol", "Sovuq oqim", "Suvosti tog‘i"], ["Xitoycha «katta shamol».", "Tropik kengliklarda esadi."], 76, "mollar — tayfunlar (xitoycha"),
        num("Mariana cho‘kmasi 11 022 m, Tonga 10 882 m. Farqi necha metr?", "140", ["11 022 − 10 882.", "140 m."], 76, "Bular Mariana (11 022 m), Tonga (10 882 m)", unit="m", variant=True),
    ])

lesson("Okeaniya orollari",
    figures=[ours(B + "m-okeaniya.webp"), table("orol", ["Orol turi", "Qanday paydo bo‘lgan", "Misol"], [["Materik oroli", "Materikdan ajralgan", "Yangi Gvineya, Yangi Zelandiya"], ["Vulqon oroli", "Suvosti vulqonidan", "Gavayi, Pasxa"], ["Marjon oroli", "Marjonlar skeletidan", "Nauru, Marshall orollari"]])],
    cards=[
        card("Orollar dunyosi", "Tinch okeanning markazi va g‘arbida 7 mingdan ortiq orol bor. Ular birga Okeaniya deyiladi. Hududning atigi 2 % i quruqlik.", 78, "O‘zi egallagan maydonga nisbatan quruqlik atigi 2 %", fig="m-okeaniya"),
        card("Uch qism", "Melaneziya — «qora orollar», Mikroneziya — «kichik orollar», Polineziya — «ko‘p orollar».", 78, "uchta qismga, ya‘ni to‘plam orollariga bo‘linadi", fig="m-okeaniya"),
        card("Orollar qanday paydo bo‘lgan?", "Orollar uch xil: materik, vulqon va marjon orollari. Halqa shaklidagi marjon oroli — atoll.", 79, "Okeaniyada biogen (marjon, atoll, rif) orollar", fig="orol"),
        card("Eng balandi va boyliklari", "Eng baland nuqta — Yangi Gvineyadagi Jaya, 5030 m. Yangi Kaledoniyada nikel, Nauruda fosforit bor.", 79, "Okeaniyaning eng baland nuqtasi Yangi Gvineya"),
        card("Kim o‘rgangan?", "Magellandan keyin Kuk ko‘p orolni xaritaga tushirgan. Mikluxo-Maklay Yangi Gvineyada papuaslar bilan yashab, ularning hayotini yozib qoldirgan.", 79, "Kuk (1771 — 1773- y.) ko‘plab orollarni xaritaga"),
    ],
    examples=[
        ex("Orol turini topamiz", "Gavayi orollarida harakatdagi vulqon bor. U qaysi turga kiradi?", ["Vulqon tubdan ko‘tarilib, suvdan chiqqan.", "Bu — vulqon oroli."], "Vulqon oroli", 79, "vulqonli orollar (Gavayi, Pasxa, Tuamotu)", fig="orol"),
        ex("Qaysi qismda?", "Fiji va Yangi Gvineya Okeaniyaning qaysi qismida?", ["Xaritada ular Avstraliyaning shimoli-sharqida.", "Bu — Melaneziya."], "Melaneziya", 78, "Santa-Krus, Yangi Gebrit orollari", fig="m-okeaniya"),
    ],
    qs=[
        ch("Gavayi orollari Okeaniyaning qaysi qismiga kiradi?", ["Polineziya", "Melaneziya", "Mikroneziya"], ["Xaritaning o‘ng tomoniga qarang.", "Gavayi — Polineziyada."], 78, "Polineziyaga Gavayi orollari", fig="m-okeaniya"),
        ch("«Mikroneziya» so‘zi nimani bildiradi?", ["Kichik orollar", "Qora orollar", "Ko‘p orollar"], ["«Mikro» — kichik.", "Kichik orollar."], 78, "(yunoncha, kichik orollar)"),
        ch("Atoll nima?", ["Yoy yoki halqa shaklidagi marjon oroli", "Vulqon krateri", "Chuqur cho‘kma"], ["Uni marjonlar quradi.", "O‘rtasida sayoz suv qoladi."], 78, "(atoll — yarim yoy yoki yarim doira shaklidagi", fig="orol"),
        ch("Okeaniyaning eng katta oroli qaysi?", ["Yangi Gvineya", "Pasxa", "Nauru", "Taiti"], ["Xaritadan eng yirigini toping.", "Yangi Gvineya."], 78, "Melaneziyaga Yangi Gvineya", fig="m-okeaniya"),
        ch("Yangi Kaledoniya qaysi ruda bilan mashhur?", ["Nikel", "Olmos", "Osh tuzi"], ["Fosforit — Nauruda.", "Yangi Kaledoniyada — nikel."], 79, "Yangi Kaledoniyada nikel"),
        ch("Qaysi orol vulqondan paydo bo‘lgan?", ["Pasxa", "Yangi Zelandiya", "Marshall orollari"], ["Yangi Zelandiya — materik oroli.", "Pasxa — vulqon oroli."], 79, "vulqonli orollar (Gavayi, Pasxa, Tuamotu)", fig="orol"),
    ])

lesson("Okeaniya tabiati va aholisi",
    figures=[ours(B + "m-okeaniya.webp"), table("tabiat", ["Joy", "O‘simlik", "Hayvon"], [["Issiq orollar", "Kokos, sago palmasi, banan", "Dengiz qushlari"], ["Yangi Gvineya", "Nam yashil o‘rmon", "Kazuar"], ["Yangi Zelandiya", "Kauri daraxti, paporotnik", "Kivi, pingvin"]])],
    cards=[
        card("Iliq va yumshoq", "Orollarning ko‘pi issiq mintaqada. Kunduzi +30 °C, kechasi +23 °C. Okean haroratni bir me‘yorda ushlab turadi.", 80, "Kunduz tush paytida +30 °C, kechasi"),
        card("Juda ko‘p yomg‘ir", "Yiliga o‘rtacha 3000–4000 mm yog‘adi. Gavayi tog‘larining shamolga qaragan yonbag‘rida 12 500 mm dan ham ko‘p.", 80, "yonbag‘irlariga yiliga 12 500 — 14 000 mm"),
        card("O‘ziga xos tabiat", "Kokos va sago palmasi, banan o‘sadi. Okean yirik hayvonlarni o‘tkazmagan, shuning uchun mahalliy yirtqich yo‘q. Yangi Zelandiyada uchmaydigan kivi yashaydi.", 80, "diyada 3 turdagi kivi tovuqlari", fig="tabiat"),
        card("Aholisi", "2016-yilda 16 mln ga yaqin kishi yashagan. Yangi Zelandiyaning tub aholisi — maorilar. Odamlar baliq ovlaydi, kokos, banan, qahva yetishtiradi, sayyohlarni kutadi.", [80, 81], ["Okeaniyada 16 mln ga yaqin aholi yashaydi", "Yangi Zelandiyada tub joy aholisi maorilar"], fig="m-okeaniya"),
        card("Begona hayvonlar xavfi", "Odamlar olib kelgan kalamush, mushuk va quyon mahalliy qushlarga katta zarar yetkazmoqda.", 80, "keltirilgan kalamush, yovvoyilashgan mushuk"),
    ],
    examples=[
        ex("Sutkalik farq", "Orolda kunduzi +30 °C, kechasi +23 °C. Farq qancha? Nega kichik?", ["30 − 23 = 7 °C.", "Okean issiqlikni saqlaydi."], "7 °C; okean ta‘sirida", 80, "Kunduz tush paytida +30 °C, kechasi"),
        ex("Kivi nega uchmaydi?", "Yangi Zelandiyada kivi yerda yuradi va uchmaydi. Nega ilgari bu xavfli emas edi?", ["Orolda yirtqich sutemizuvchi yo‘q edi.", "Uchib qochishga hojat bo‘lmagan."], "Yirtqichlar yo‘q edi", 80, "sutemizuvchilarning deyarli mutlaqo yo‘qligi"),
    ],
    qs=[
        ch("Yangi Zelandiyaning tub aholisi kimlar?", ["Maorilar", "Aborigenlar", "Papuaslar", "Eskimoslar"], ["Aborigenlar — Avstraliyada, papuaslar — Yangi Gvineyada.", "Maorilar."], 81, "Yangi Zelandiyada tub joy aholisi maorilar"),
        ch("Kivi qayerda yashaydi?", ["Yangi Zelandiyada", "Gavayida", "Afrikada"], ["Bu uchmaydigan qush.", "Yangi Zelandiya ramzi."], 80, "diyada 3 turdagi kivi tovuqlari", fig="tabiat"),
        ch("Okeaniyada nega kun va tun harorati yaqin?", ["Okean ta‘sirida", "Cho‘l bo‘lgani uchun", "Tog‘ baland bo‘lgani uchun"], ["Suv sekin isib, sekin soviydi.", "Shu sababli farq kichik."], 80, "haroratning tebranishi fasllar bo‘yicha"),
        ch("Okeaniyada yirik mahalliy sutemizuvchilar nega kam?", ["Okean ularning o‘tishiga to‘siq", "Yomg‘ir kam", "O‘simlik yo‘q"], ["Orollar materiklardan uzoq.", "Hayvonlar suzib o‘ta olmagan."], 80, "Okeanlar hayvonlarning tarqalishi uchun katta"),
        ch("Okeaniyadagi muhim palma qaysi?", ["Kokos", "Archa", "Qayin"], ["Mevasidan sut, moy va tola olinadi.", "Kokos palmasi."], 80, "lardan qimmatlisi kokos va sago palmalari", fig="tabiat"),
        ch("Gavayi tog‘larining qaysi tomoniga ko‘p yomg‘ir yog‘adi?", ["Shamolga qaragan tomoniga", "Shamoldan pana tomoniga", "Ikkalasiga teng"], ["Nam havo tog‘ga urilib ko‘tariladi.", "Shu tomonda yog‘in ko‘p."], 80, "yonbag‘irlariga yiliga 12 500 — 14 000 mm"),
    ])
sys.exit(finish())
