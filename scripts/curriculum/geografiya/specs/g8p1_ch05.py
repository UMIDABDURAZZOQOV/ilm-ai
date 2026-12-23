import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
import photos8
B = "geografiya-8/"
start("geo-uz-g8-p1", 5, "Tog‘oldi va tog‘li okruglar", "grade8/g8p1-ch05-togli-okruglar.json", first=48)
F = photos8.cut(pic)
def M(page, name): return ours(B + f"p{page}-{name}-xaritasi.webp")
farg, mirza, zar, qashqa = M(116, "fargona"), M(122, "mirzachol"), M(128, "zarafshon"), M(134, "qashqadaryo")
chir, surx, baland = F["chirchiq-xaritasi"], F["surxondaryo-xaritasi"], ours(B + "m-balandlik.webp")

lesson("Chirchiq-Ohangaron: tog‘lari va boyliklari",
    figures=[chir, F["koksuv"]],
    cards=[
        card("Qayerda?", "Shimoli sharqda, Sirdaryo bilan G‘arbiy Tyanshan orasida. Toshkent shu okrugda.", 109, "Sirdaryo bilan G‘arbiy Tyan- shan tog‘lari", fig="p110-chirchiq-xaritasi", rule=True),
        card("Panja kabi tog‘lar", "Talas Olatovidan panjadek tarqaladi: Qorjontov, Ugom, Piskom, Chatqol, Qurama. Orasida daryolar.", 109, "g‘arbga qarab panjasimon yo‘nalishga ega", fig="p110-chirchiq-xaritasi", rule=True),
        card("Yer Sirdaryoga qiya", "Shimoli sharq baland, janubi g‘arb past. Daryolar ham shu tomonga oqadi.", 109, "Sirdaryoga tomon asta-sekin pasayib boradi", fig="p110-koksuv"),
        card("Qamchiq dovoni", "2 267 m. Shu yerdagi tunnel Toshkentni Farg‘ona vodiysi bilan bog‘laydi.", 111, "Qamchiq dovoni (2267 m) dan", rule=True),
        card("Boyliklari", "Mis, oltin, qo‘rg‘oshin. Kaolin — chinni idish uchun oq gil.", 111, "Ohangaron vodiysida mis, oltin", fig="p110-chirchiq-xaritasi", rule=True),
    ],
    examples=[
        ex("Daryo qayoqqa oqadi?", "Chirchiq nega janubi g‘arbga oqadi?", ["Shimoli sharqda baland tog‘lar.", "Yer Sirdaryo tomonga pasayadi."], "Yer shu tomonga qiya", 109, "Sirdaryoga tomon asta-sekin pasayib boradi", fig="p110-chirchiq-xaritasi"),
        ex("Cho‘qqilarni solishtiring", "Beshtor 4 299 m, Katta Chimyon 3 309 m. Farqi?", ["4 299 − 3 309 = 990."], "990 m", 111, "cho‘qqisi — Beshtor 4299 m"),
    ],
    qs=[
        ch("Bu okrugdagi tog‘lar qaysi tizimga kiradi?", ["G‘arbiy Tyanshan", "Pomir", "Kopetdog‘"], ["Shimoli sharqda.", "G‘arbiy Tyanshan."], 109, "tog‘lar G‘arbiy Tyanshan- ning bir qismi", fig="p110-chirchiq-xaritasi"),
        ch("Okrugni Farg‘ona vodiysidan qaysi tog‘ ajratadi?", ["Qurama", "Ugom", "Nurota"], ["Qamchiq dovoni shu tog‘da.", "Qurama."], 109, "Qurama tizmasi okrugni Farg‘ona vodiysidan"),
        ch("Qamchiqdan nima o‘tadi?", ["Yo‘l va temiryo‘l tunneli", "Kanal", "Davlat chegarasi"], ["Toshkent – Farg‘ona vodiysi yo‘li.", "Tunnel."], 111, "vodiysiga tunnel orqali avtomobil"),
        ch("Kaolin nimaga ishlatiladi?", ["Chinni idishga", "Yoqilg‘iga", "O‘g‘itga"], ["Bu oq gil.", "Chinni."], 111, "chinni xomashyosi — kaolin"),
        ch("Okrugning eng past joyi qaysi tomonda?", ["Janubi g‘arbda, Sirdaryo bo‘yida", "Shimoli sharqda", "Chatqolda"], ["Yer Sirdaryoga pasayadi.", "Janubi g‘arb."], 109, "Sirdaryoga tomon asta-sekin pasayib boradi", fig="p110-chirchiq-xaritasi"),
    ])

lesson("Chirchiq-Ohangaron: iqlimi va tabiati",
    figures=[F["piskom"], F["chorvoq"], baland],
    cards=[
        card("Bitta okrug, ikki iqlim", "Iyulda tekislikda +27 °C, tog‘da +20 °C atrofida.", 112, "rorati +27°C. Aksincha, tog‘li qismi", rule=True),
        card("Yomg‘ir tog‘da ko‘p", "Tekislikda 250–300 mm. Nam shamolga qaragan yonbag‘irda 2 000 mm gacha.", 112, "yog‘in tekislik qismining janubi g‘arbiga", fig="m-balandlik", rule=True),
        card("Chirchiq suvi", "55 foizi Chatqoldan, 36 foizi Piskomdan. Ular Chorvoqda qo‘shiladi.", 112, "shuning 55 foizi Chatqolga", fig="p110-piskom", rule=True),
        card("Tuproq", "Tog‘ o‘rmonida chirindi 10 foizgacha. Pastda sug‘oriladigan bo‘z tuproq.", 113, "tarkibida chirindi miqdori 10 foizga", rule=True),
        card("O‘simlik balandlikka qaraydi", "Pastda lola, o‘rtada do‘lana, tog‘da archa va yong‘oq, eng tepada o‘tloq.", 113, "qayin, tol, terak, olma, olcha", fig="m-balandlik"),
        card("Chatqol qo‘riqxonasi", "Qor barsi va Menzbir sug‘uri shu yerda asraladi. Yonida Ugom-Chatqol milliy bog‘i bor.", 114, "(irbis) va malla sug‘ur (Menzbir sug‘uri)", rule=True),
    ],
    examples=[
        ex("Uchinchi manba", "Chirchiq suvining 55 foizi Chatqoldan, 36 foizi Piskomdan. Qolgani?", ["100 − 55 − 36 = 9.", "Bu Ugom va mayda irmoqlar."], "9 foiz", 112, "komga, 9 foizi Ugom", fig="p110-piskom"),
        ex("Yozda qayerga boramiz?", "Toshkentda +27, Chatqolda +17 °C. Nega farq bor?", ["Yuqoriga chiqqan sari havo soviydi.", "Chatqol ancha baland."], "Balandlik sabab", 112, "Chatqolda +17,3°C", fig="p110-chorvoq"),
    ],
    qs=[
        ch("Chirchiq suvining eng ko‘pini qaysi daryo beradi?", ["Chatqol", "Piskom", "Ugom"], ["55 foizi.", "Chatqol."], 112, "shuning 55 foizi Chatqolga"),
        ch("Yog‘in qayerda eng ko‘p?", ["Nam shamolga qaragan yonbag‘irda", "Tekislikda", "Sirdaryo bo‘yida"], ["Havo ko‘tarilib soviydi.", "Yonbag‘irda."], 112, "G‘arbiy Tyanshan tizmalarining nam havoga", fig="m-balandlik"),
        ch("Chatqol qo‘riqxonasida qaysi noyob yirtqich bor?", ["Qor barsi", "Yo‘lbars", "Sher"], ["U Qizil kitobda.", "Qor barsi."], 114, "barsi, malla sug‘ur, to‘ng‘iz"),
        ch("Eng unumli tuproq qayerda?", ["Tog‘ o‘rmonida", "Tekislikda", "Daryo toshlog‘ida"], ["Chirindi 10 foizgacha.", "Tog‘ o‘rmonida."], 113, "tarkibida chirindi miqdori 10 foizga"),
        num("Iyul: tekislikda +27, tog‘da +20 °C. Farqi necha gradus?", "7", ["27 − 20.", "7."], 112, "bo‘lib, iyulning o‘rtacha harorati +20°C", unit="°C", variant=True),
    ])

lesson("Farg‘ona vodiysi: tog‘lar orasidagi bodom",
    figures=[farg, F["podshoota"]],
    cards=[
        card("Shakli bodomga o‘xshaydi", "Har tomoni tog‘. Uzunligi 370 km, kengligi o‘rtacha 190 km.", 114, "ko‘rinishi bodom shaklida bo‘lib", fig="p116-fargona-xaritasi", rule=True),
        card("Bitta darvoza", "Faqat g‘arbda, Xo‘jand yonida ochiq. Eni atigi 9 km.", 114, "tor yeri — g‘arbida eni 9 km", fig="p116-fargona-xaritasi", rule=True),
        card("Nega chuqur?", "Tog‘lar ko‘tarilgan, vodiy cho‘kkan. Daryolar uni qum va gil bilan to‘ldirgan.", 114, "Okrug tektonik botiqda joylashib", rule=True),
        card("O‘rtasida cho‘l bor", "Yozyovon cho‘li. Barxanlar ham bor. Ko‘p qismi hozir ekinzor.", 115, "Botiqning markaziy qismida Yozyovon"),
        card("Daryo yoyilmasi", "Tog‘dan chiqqan daryo tosh va loyqani yelpig‘ichdek yoyadi. Eng kattasi — So‘x yoyilmasi.", 115, "Eng katta yoyilmani So‘x daryosi", fig="p117-podshoota", rule=True),
        card("Boyliklari", "Neft, gaz, oltingugurt.", 115, "sida qazilma boyliklaridan neft", fig="p116-fargona-xaritasi"),
    ],
    examples=[
        ex("Yer qayoqqa pasayadi?", "Uchqo‘rg‘on 500, Qo‘qon 405, Xo‘jand 320 m. Sirdaryo qayoqqa oqadi?", ["Balandlik sharqdan g‘arbga kamayadi.", "Suv pastga oqadi."], "G‘arbga", 115, "g‘arbidagi Qo‘qon shahrida 405 m", fig="p116-fargona-xaritasi"),
        ex("Nega yoyilma unumli?", "Odamlar qadimdan So‘x yoyilmasida dehqonchilik qiladi. Nega?", ["Daryo loyqasi unumli.", "Suv yaqin."], "Tuproq va suv bor", 115, "malar qadimdan dehqonchilik uchun", fig="p117-podshoota"),
    ],
    qs=[
        ch("Vodiy qaysi tomondan ochiq?", ["G‘arbdan", "Sharqdan", "Shimoldan"], ["Xo‘jand darvozasi.", "G‘arbdan."], 114, "tor yeri — g‘arbida eni 9 km", fig="p116-fargona-xaritasi"),
        ch("Yozyovon nima?", ["Cho‘l", "Tog‘", "Ko‘l"], ["Vodiy markazida qumlik.", "Cho‘l."], 115, "Botiqning markaziy qismida Yozyovon"),
        ch("Eng katta yoyilmani qaysi daryo hosil qilgan?", ["So‘x", "Norin", "Chirchiq"], ["U janubdagi tog‘lardan keladi.", "So‘x."], 115, "Eng katta yoyilmani So‘x daryosi"),
        ch("Vodiy janubini qaysi tog‘lar o‘raydi?", ["Oloy va Turkiston", "Chatqol", "Ugom"], ["Chatqol shimolda.", "Oloy va Turkiston."], 114, "Oloy va Turkiston tizmalari o‘rab turadi", fig="p116-fargona-xaritasi"),
        num("Farg‘ona 578 m, Namangan 449 m balandda. Farqi necha metr?", "129", ["578 − 449.", "129."], 115, "larning balandligi 600 — 1200 m", unit="m", variant=True),
        ch("Farg‘ona vodiysida qaysi boylik bor?", ["Neft", "Olmos", "Uran"], ["Xaritada qora uchburchaklar.", "Neft."], 115, "sida qazilma boyliklaridan neft", fig="p116-fargona-xaritasi"),
    ])

lesson("Farg‘ona vodiysi: iqlimi, daryolari, tabiati",
    figures=[farg, F["podshoota"], F["andijon-ombori"]],
    cards=[
        card("Tog‘ qalqon", "Tog‘lar shimol sovug‘ini ham, g‘arb namini ham to‘sadi. Qish mo‘tadil, yoz issiq va quruq.", 118, "chi sovuq va g‘arbdan esuvchi nam", fig="p116-fargona-xaritasi", rule=True),
        card("Qishda sovuq cho‘kadi", "Sovuq havo og‘ir. U tog‘dan tushib, vodiy tubida to‘planadi.", 118, "sovuq havo Farg‘ona botig‘ining markaziy", rule=True),
        card("Yog‘in", "G‘arbda 80–250 mm, sharqdagi adirlarda 300–400 mm.", 118, "miqdori 80 — 250 mm", rule=True),
        card("Norin + Qoradaryo = Sirdaryo", "Baliqchi yonida qo‘shiladi. Norin 578 km, Qoradaryo 180 km.", 119, "Baliqchi qishlog‘ida Norin bilan tutashadi", fig="p116-fargona-xaritasi", rule=True),
        card("Janub daryolari yozda to‘ladi", "So‘x va Isfara muzlikdan boshlanadi. Shimoldagilar esa may–iyunda to‘ladi.", 119, "Bu daryo va soylar muz va qorlardan", fig="p117-podshoota"),
        card("Suvni yig‘ish", "Qoradaryoda Andijon suv ombori qurilgan. Yozda dalani sug‘oradi.", 98, "Qoradaryoda — Andijon GESlari", fig="p117-andijon-ombori"),
    ],
    examples=[
        ex("Yanvarda qayer iliqroq?", "Qo‘qonda −2,2, Kampirravotda −4,8 °C. Nega?", ["Qo‘qon pastda, g‘arbda.", "Kampirravot balandroq, tog‘ yonida."], "Qo‘qon iliqroq, u pastda", 118, "Kampirravotda yanvarniki", fig="p116-fargona-xaritasi"),
        ex("Avgustda qaysi daryo sersuv?", "So‘xmi yoki Kosonsoymi?", ["So‘x muzlikdan: iyul–sentabrda to‘ladi.", "Kosonsoy may–iyunda to‘ladi."], "So‘x", 119, "yillik oqimining 60 foizga yaqini iyul"),
    ],
    qs=[
        ch("Sirdaryo qaysi daryolardan hosil bo‘ladi?", ["Norin va Qoradaryo", "So‘x va Isfara", "Chatqol va Piskom"], ["Baliqchi yonida.", "Norin va Qoradaryo."], 119, "Baliqchi qishlog‘ida Norin bilan tutashadi", fig="p116-fargona-xaritasi"),
        ch("Qishda sovuq havo qayerda to‘planadi?", ["Vodiy tubida", "Tog‘ cho‘qqisida", "Adirda"], ["Sovuq havo og‘ir, pastga tushadi.", "Vodiy tubida."], 118, "sovuq havo Farg‘ona botig‘ining markaziy"),
        ch("Yog‘in vodiyning qaysi qismida kamroq?", ["G‘arbida", "Sharqida", "Adirlarda"], ["80–250 mm.", "G‘arbida."], 118, "miqdori 80 — 250 mm"),
        ch("Qishda vodiydan Mirzacho‘lga qaysi shamol esadi?", ["Bekobod shamoli", "Afg‘on shamoli", "Musson"], ["Xo‘jand darvozasidan o‘tadi.", "Bekobod."], 118, "kuchli Bekobod shamoli vodiydan"),
        ch("Shimol sovug‘i vodiyga nega qiyin kiradi?", ["Tog‘lar to‘sadi", "Daryo to‘sadi", "Cho‘l isitadi"], ["Chatqol shimolda turibdi.", "Tog‘lar."], 118, "chi sovuq va g‘arbdan esuvchi nam", fig="p116-fargona-xaritasi"),
    ])

lesson("Mirzacho‘l: cho‘l va tog‘ yonma-yon",
    figures=[mirza, F["amir-temur-darvozasi"], F["turkiston"]],
    cards=[
        card("Qayerda?", "Sirdaryo bilan Arnasoy ko‘li orasida. Janubida Turkiston, Morguzar, Nurota tog‘lari.", 120, "Arnasoy ko‘li oralig‘ida joylashgan", fig="p122-mirzachol-xaritasi", rule=True),
        card("Chegara — suvayirg‘ich", "Tog‘ning shimoliy yonbag‘ri Mirzacho‘lga, janubiysi O‘rta Zarafshonga kiradi.", 120, "chegara ularning suvayirg‘ich qismlari", fig="p122-turkiston", rule=True),
        card("Tekisligi", "Balandligi 250–300 m. Shimoli g‘arbga, Arnasoy tomon pasayadi.", 121, "Okrugning tekislik qismi shimoli g‘arbga", rule=True),
        card("Amir Temur darvozasi", "Sangzor daryosi tog‘ni kesib o‘tgan. Eng tor joyi 120–130 m.", 121, "vodiysining eng tor joyi Amir Temur", fig="p123-amir-temur-darvozasi", rule=True),
        card("Sirdaryoning eski izlari", "Yettisoy, Sardoba, Sho‘ro‘zak — daryo qadimda oqqan past joylar.", 121, "qadimiy o‘zanlarida Yettisoy, Sardoba"),
    ],
    examples=[
        ex("Darvozani kim ochgan?", "Morguzar va Nurota orasidagi dara qanday paydo bo‘lgan?", ["Sangzor daryosi ming yillab toshni yuvgan.", "Tog‘ ikkiga bo‘lingan."], "Daryo suvi o‘ygan", 121, "Sangzor daryo vodiysi orqali Nurota", fig="p123-amir-temur-darvozasi"),
        ex("Suv qayoqqa yig‘iladi?", "Ortiqcha sug‘orish suvi nega Arnasoyga boradi?", ["Yer shimoli g‘arbga qiya.", "Arnasoy eng pastda."], "U eng past joy", 121, "Arnasoy tomon pasayib", fig="p122-mirzachol-xaritasi"),
    ],
    qs=[
        ch("Mirzacho‘l janubida qaysi tog‘ bor?", ["Turkiston", "Ugom", "Bobotog‘"], ["Xaritaning pastiga qarang.", "Turkiston."], 120, "g‘arbda Turkiston, Morguzar", fig="p122-mirzachol-xaritasi"),
        ch("Amir Temur darvozasidan qaysi daryo o‘tadi?", ["Sangzor", "Zarafshon", "Chirchiq"], ["U Jizzaxga oqadi.", "Sangzor."], 121, "Sangzor daryo vodiysi orqali Nurota", fig="p123-amir-temur-darvozasi"),
        ch("Tekislik qaysi tomonga pasayadi?", ["Shimoli g‘arbga", "Janubga", "Sharqqa"], ["Arnasoy tomonga.", "Shimoli g‘arbga."], 121, "Okrugning tekislik qismi shimoli g‘arbga"),
        ch("Yettisoy, Sardoba, Sho‘ro‘zak botiqlari nimaning izi?", ["Eski Sirdaryoning", "Muzlikning", "Vulqonning"], ["Ular o‘zanga o‘xshaydi.", "Sirdaryo."], 121, "qadimiy o‘zanlarida Yettisoy, Sardoba"),
        ch("Morguzarning eng baland joyi 2621 m, Nurotaniki 2169 m. Qaysi baland?", ["Morguzar", "Nurota", "Teng"], ["2621 > 2169.", "Morguzar."], 121, "eng baland qismi esa 2621 m"),
    ])

lesson("Mirzacho‘l: Aydarko‘l, sho‘r yer va tabiati",
    figures=[mirza, F["aydarkol"], F["sangzor"]],
    cards=[
        card("Sovuq havo tuzog‘i", "Shimol ochiq, janub tog‘. Sovuq havo kiradi-yu, chiqolmay to‘planadi: −35 °C gacha.", 124, "rug janubidagi tog‘lardan o‘ta olmay", fig="p122-mirzachol-xaritasi", rule=True),
        card("Bug‘lanish kuchli", "Yog‘in 250 mm, bug‘lanish 1 000–1 200 mm. Suv doim yetmaydi.", 124, "bug‘lanish yog‘in miqdoriga", rule=True),
        card("Aydarko‘l qanday paydo bo‘ldi?", "1969-yili Sirdaryo toshdi. Chordaradan ortiqcha suv past joyga tashlandi. Ko‘l shunday tug‘ildi.", 125, "yillarda Sirdaryo nihoyatda sersuv", fig="p123-aydarkol", rule=True),
        card("Nega tuproq sho‘r?", "Yerosti suvi yuzada, 1–5 m da. U bug‘lanadi, tuzi esa qoladi.", 125, "qiyin bo‘lib, yuzada", rule=True),
        card("Tog‘ga yaqin suv chuchuk", "U yerda suv 10–20 m chuqurda va oqib turadi.", 125, "chuchuklashib boradi"),
        card("Hayvonlari", "Cho‘lda qo‘shoyoq va jayron. To‘qayda qirg‘ovul. Tog‘da kiyik, olqor, burgut.", 126, "qaylarida to‘qay mushugi", fig="p122-sangzor"),
    ],
    examples=[
        ex("Necha marta ko‘p?", "Yog‘in 250 mm, bug‘lanish 1 000 mm. Necha marta?", ["1 000 : 250 = 4."], "4 marta", 124, "nisbatan 4 — 4,5 baravar"),
        ex("Sho‘rni qanday yo‘qotamiz?", "Dalaga oq tuz chiqdi. Nima qilish kerak?", ["Tuz yerosti suvi bilan ko‘tariladi.", "Zovur qazilsa, suv pasayadi va ketadi."], "Zovur qazish va tuzni yuvish", 125, "chuqurlikda) joylashib, sho‘r"),
    ],
    qs=[
        ch("Aydarko‘l nega paydo bo‘ldi?", ["Chordaradan ortiqcha suv tashlandi", "Yer cho‘kdi", "Muzlik eridi"], ["1969–1970-yillar.", "Ortiqcha suv."], 125, "yillarda Sirdaryo nihoyatda sersuv", fig="p123-aydarkol"),
        ch("Tuproq nega sho‘rlanadi?", ["Yerosti suvi bug‘lanib, tuz qoladi", "Yomg‘ir tuzli", "Qum sho‘r"], ["Suv ketadi, tuz qoladi.", "Bug‘lanish."], 125, "qiyin bo‘lib, yuzada"),
        ch("Qishda bu yer nega qattiq soviydi?", ["Sovuq havo tog‘ oldida to‘planadi", "Dengiz yaqin", "Juda baland"], ["Janubdagi tog‘ to‘sadi.", "To‘planadi."], 124, "rug janubidagi tog‘lardan o‘ta olmay"),
        ch("Okrugning asosiy daryosi qaysi?", ["Sirdaryo", "Amudaryo", "Zarafshon"], ["Shimoli sharqdan oqib o‘tadi.", "Sirdaryo."], 124, "yirik va asosiy suv manbayi", fig="p122-mirzachol-xaritasi"),
        num("Sangzor uzunligi 123, Ohangaronniki 236 km. Farqi necha km?", "113", ["236 − 123.", "113."], 124, "Daryoning uzunligi 123 km", unit="km", variant=True),
    ])

lesson("O‘rta Zarafshon: Samarqand botig‘i",
    figures=[zar, F["nurota-etagi"]],
    cards=[
        card("Mamlakat markazida", "Shimolda Nurota, janubda Qoratepa, Zirabuloq, Ziyovuddin tog‘lari. Orasida Zarafshon vodiysi.", 126, "Okrug O‘zbekistonning markaziy qismini", fig="p128-zarafshon-xaritasi", rule=True),
        card("Goh keng, goh tor", "Samarqand botig‘ining eni 50–60 km. Xazar yo‘lagida esa atigi 8–10 km.", 127, "yati shundaki, u goh kengayadi", fig="p128-zarafshon-xaritasi", rule=True),
        card("G‘arbga pasayadi", "Samarqand 700 m, Kattaqo‘rg‘on 450 m, Navoiy 347 m.", 127, "Navoiyda 347 m ga tushib", rule=True),
        card("Jarlar qayerdan?", "Yer yumshoq lyossdan. Jala suvi uni oson yuvib, jar qiladi.", 127, "Shu sababli soy va mavsumiy suvlar", rule=True),
        card("Tog‘lari qari", "Paleozoyda ko‘tarilgan, keyin yemirilib pasaygan.", 127, "so‘nggi nurash oqibatida pasayib", fig="p128-nurota-etagi"),
    ],
    examples=[
        ex("Qiyalikni toping", "Samarqand 700 m, Navoiy 347 m. Necha metr pasayadi?", ["700 − 347 = 353."], "353 m", 127, "Navoiyda 347 m ga tushib", fig="p128-zarafshon-xaritasi"),
        ex("Xazar yo‘lagidan keyin", "Zarafshon yo‘lakdan chiqqach vodiy yana kengayadi. U yer nima?", ["U yerda tog‘ yo‘q.", "Daryo yoyilib, voha hosil qilgan."], "Buxoro vohasi", 130, "sayib, Buxoro vohasini hosil qiladi", fig="p128-zarafshon-xaritasi"),
    ],
    qs=[
        ch("O‘rta va Quyi Zarafshonni nima ajratadi?", ["Xazar yo‘lagi", "Qamchiq dovoni", "Xo‘jand darvozasi"], ["U yerda vodiy eng tor.", "Xazar yo‘lagi."], 127, "Quyi Zarafshon okrugidan Xazar", fig="p128-zarafshon-xaritasi"),
        ch("Okrug shimolida qaysi tog‘ bor?", ["Nurota", "Qoratepa", "Hisor"], ["Qoratepa janubda.", "Nurota."], 127, "Okrugning shimolida Nurota tizmasi", fig="p128-zarafshon-xaritasi"),
        ch("Jarlar nega ko‘p?", ["Yer yumshoq, suv oson yuvadi", "Zilzila ko‘p", "Muzlik o‘ygan"], ["Lyoss — yumshoq jins.", "Suv yuvadi."], 127, "Shu sababli soy va mavsumiy suvlar"),
        ch("Qaysi shahar balandroq?", ["Samarqand", "Navoiy", "Kattaqo‘rg‘on"], ["700, 347, 450 m.", "Samarqand."], 127, "Samarqand shahri yaqinida balandlik"),
        ch("Zarafshon vodiysi qanday yer?", ["Cho‘kkan", "Ko‘tarilgan plato", "Vulqon krateri"], ["Atrofi tog‘, o‘rtasi past.", "Cho‘kkan."], 126, "cho‘kkan Zarafshon vodiysining"),
    ])

lesson("O‘rta Zarafshon: suvi va tabiati",
    figures=[zar, F["zarafshon-vodiysi"]],
    cards=[
        card("Qishi yumshoq", "Janubda joylashgan, shimolida tog‘ bor. Yanvarda −1…−2 °C.", 130, "sharqdan tog‘lar bilan o‘ralganligidan", rule=True),
        card("Yog‘in sharqqa oshadi", "Navoiy 177 mm, Samarqand 328 mm, Omonqo‘ton 881 mm.", 130, "Navoiyda (mutlaq balandligi 347 m)", fig="p128-zarafshon-xaritasi", rule=True),
        card("Zarafshon yozda to‘ladi", "Suvining 61 foizi ekin sug‘oriladigan davrda keladi. Dehqonga juda qulay.", 131, "yillik oqimining 61 foizini", fig="p129-zarafshon-vodiysi", rule=True),
        card("Irmog‘i yo‘q", "120 ta soy bor, ammo suvi sug‘orishga ketib, daryoga yetmaydi.", 131, "quyilmaydigan 120 ta soy"),
        card("Suvi boshqa joylarga ham boradi", "Eski Tuyatortar — Sangzorga, Eski Anhor — Qashqadaryoga. Kattaqo‘rg‘onda suv ombori bor.", 131, "bir qismi Eski Tuyatortar kanali", fig="p128-zarafshon-xaritasi", rule=True),
        card("Zarafshon qo‘riqxonasi", "1975-yilda ochilgan. To‘qayni, chakandani va to‘ng‘izni asraydi.", 133, "yili Zarafshon qo‘riqxonasi tashkil", rule=True),
    ],
    examples=[
        ex("Yog‘in nega har xil?", "Navoiy 177, Samarqand 328 mm. Sababi?", ["Samarqand balandroq va tog‘ga yaqin.", "Balandda bulut ko‘p yomg‘ir beradi."], "Balandlik farqi", 130, "Kattaqo‘rg‘onda (465 m)", fig="p128-zarafshon-xaritasi"),
        ex("Farqni toping", "Omonqo‘ton 881, Samarqand 328 mm. Farqi?", ["881 − 328 = 553."], "553 mm", 130, "Omonqo‘tonda 881 mm"),
    ],
    qs=[
        ch("Zarafshon nega yozda sersuv?", ["Muzlik eriydi", "Yozda yomg‘ir ko‘p", "Suv omboridan keladi"], ["Yozda issiq.", "Muzlik eriydi."], 131, "Zarafshon daryosi muz-qorlarning", fig="p129-zarafshon-vodiysi"),
        ch("Eski Anhor kanali suvni qayerga eltadi?", ["Qashqadaryoga", "Orolga", "Farg‘onaga"], ["Janubdagi qo‘shni okrugga.", "Qashqadaryo."], 131, "Eski Anhor kanali orqali Qashqadaryo"),
        ch("Eng ko‘p yog‘in qayerda?", ["Omonqo‘tonda", "Navoiyda", "Samarqandda"], ["Tog‘da.", "881 mm — Omonqo‘ton."], 130, "Omonqo‘tonda 881 mm"),
        ch("Zarafshon qo‘riqxonasi nimani asraydi?", ["To‘qayni", "Muzlikni", "Qumni"], ["Chakanda va to‘ng‘iz.", "To‘qay."], 133, "yili Zarafshon qo‘riqxonasi tashkil"),
        ch("Miyonqol nimaning orasida?", ["Oqdaryo va Qoradaryo", "Norin va Qoradaryo", "Amudaryo va Panj"], ["Zarafshon ikkiga bo‘linadi.", "Oqdaryo va Qoradaryo."], 131, "daryoga (janubdagisi) ajralib"),
    ])

lesson("Qashqadaryo: cho‘ldan Hisorgacha",
    figures=[qashqa, F["hisor"], F["zarafshon-tizmasi"]],
    cards=[
        card("Qayerda?", "Janubda. Shimolida Zarafshon, sharqida Hisor, janubi sharqida Boysun tog‘lari.", 133, "Qashqadaryo okrugi O‘zbekistonning janubida", fig="p134-qashqadaryo-xaritasi", rule=True),
        card("Sharq baland, g‘arb past", "Hisordan Kitob-Shahrisabz botig‘iga, keyin adirga, so‘ng Qarshi cho‘liga.", 136, "Kitob-Shahrisabz botig‘iga, so‘ng", fig="p135-hisor", rule=True),
        card("Cho‘llari", "Qarshi, Qarnob, Jom, Nishon. Past joylarida sho‘rxok.", 136, "Qarshi cho‘li va vohasi joylashgan", fig="p134-qashqadaryo-xaritasi"),
        card("Karst — suv o‘ygan g‘or", "Chaqilkalonda ohaktosh ko‘p. Suv uni eritadi. Kili g‘ori chuqurligi — 1 082 m.", 136, "chuqur — Kili (1082 m) g‘ori", fig="p134-zarafshon-tizmasi", rule=True),
        card("Boyliklari", "Gaz va neft. Yana marmar, tuz, gips.", 137, "Qashqadaryo okrugida gaz, neft", fig="p134-qashqadaryo-xaritasi", rule=True),
    ],
    examples=[
        ex("G‘or nega aynan shu yerda?", "Granit tog‘da karst g‘ori bo‘lmaydi, Chaqilkalonda bor. Nega?", ["Ohaktosh suvda asta eriydi.", "Granit erimaydi."], "Chaqilkalon ohaktoshdan", 136, "mergel, ohaktoshlardan tashkil topgan"),
        ex("Kesimni o‘ylang", "Hisordan Qarshiga boryapsiz. Yo‘lda nimalar almashadi?", ["Tog‘, keyin Kitob-Shahrisabz botig‘i.", "So‘ng adir va cho‘l."], "Tog‘ → botiq → adir → cho‘l", 136, "Kitob-Shahrisabz botig‘iga, so‘ng", fig="p134-qashqadaryo-xaritasi"),
    ],
    qs=[
        ch("Okrugning g‘arbida nima bor?", ["Qarshi cho‘li", "Hisor tog‘i", "Muzliklar"], ["G‘arb past.", "Qarshi cho‘li."], 136, "Qarshi cho‘li va vohasi joylashgan", fig="p134-qashqadaryo-xaritasi"),
        ch("Kili nima?", ["Chuqur g‘or", "Cho‘qqi", "Daryo"], ["1082 m chuqurlikda.", "G‘or."], 136, "chuqur — Kili (1082 m) g‘ori"),
        ch("Karst qaysi toshda paydo bo‘ladi?", ["Ohaktoshda", "Granitda", "Bazaltda"], ["Suvda eriydigan tosh.", "Ohaktosh."], 136, "mergel, ohaktoshlardan tashkil topgan"),
        ch("Qashqadaryoning asosiy qazilma boyligi?", ["Gaz va neft", "Oltin", "Ko‘mir"], ["Xaritadagi uchburchaklar.", "Gaz va neft."], 137, "Qashqadaryo okrugida gaz, neft", fig="p134-qashqadaryo-xaritasi"),
        ch("Sharqda qaysi tog‘ bor?", ["Hisor", "Nurota", "Chatqol"], ["Mamlakatning eng baland tog‘i.", "Hisor."], 136, "sharqiy qismida Hisor tizmasi", fig="p135-hisor"),
    ])

lesson("Qashqadaryo: suvi, kanali va qo‘riqxonasi",
    figures=[qashqa, F["oqsuv"], F["hisor"]],
    cards=[
        card("Qishi iliq", "Shimol va sharq tog‘ bilan to‘silgan. Yanvarda 0…+2 °C.", 137, "yo‘lini to‘sadi", fig="p134-qashqadaryo-xaritasi", rule=True),
        card("Daryolari", "Eng kattasi Qashqadaryo. Irmoqlari: Oqsuv, Yakkabog‘, Tanxoz, G‘uzordaryo.", 138, "singib ketadi", fig="p135-oqsuv", rule=True),
        card("Suv nega yetmaydi?", "Yer ko‘p, daryo kichik. Yog‘in tekislikda 131–155 mm.", 137, "131—155 mm bo‘lsa", rule=True),
        card("Qarshi magistral kanali", "200 km. Nasoslar Amudaryo suvini 150–200 m balandga ko‘taradi.", 139, "suvini 150—200 m balandlikka", rule=True),
        card("Hisor qo‘riqxonasi", "78 ming gektar archazor. Oq tirnoqli ayiq, qor qoploni, silovsin.", 140, "maydoni 78 ming gektar bo‘lib", fig="p135-hisor", rule=True),
        card("Kitob kenglik stansiyasi", "Bunday stansiya dunyoda 5 ta. U Yer qutblarining siljishini kuzatgan.", 140, "dunyodagi 5 ta kenglik stansiyasidan biri"),
    ],
    examples=[
        ex("Nega nasos kerak?", "Amudaryo pastda, Qarshi cho‘li balandda. Suv o‘zi bora oladimi?", ["Suv faqat pastga oqadi.", "Demak, ko‘tarish kerak."], "Yo‘q, nasos ko‘taradi", 139, "suvini 150—200 m balandlikka", fig="p134-qashqadaryo-xaritasi"),
        ex("Farqni toping", "Oqsuv 115 km, Jinnidaryo 57 km. Farqi?", ["115 − 57 = 58."], "58 km", 138, "Oqsuv. Uzunligi 115 km"),
    ],
    qs=[
        ch("Qarshi kanali suvni qaysi daryodan oladi?", ["Amudaryo", "Sirdaryo", "Zarafshon"], ["Nasoslar ko‘taradi.", "Amudaryo."], 139, "yordamida Amudaryo suvini"),
        ch("Qashqadaryo qayerda tugaydi?", ["Qumlarga singib ketadi", "Amudaryoga quyiladi", "Orolga quyiladi"], ["Muborakka yetmaydi.", "Singib ketadi."], 138, "singib ketadi"),
        ch("Hisor qo‘riqxonasida qaysi hayvon asraladi?", ["Qor qoploni", "Jayron", "Sayg‘oq"], ["U tog‘da yashaydi.", "Qor qoploni."], 140, "tirnoqli Hisor ayig‘i, qor qoploni", fig="p135-hisor"),
        ch("Qish nega nisbatan iliq?", ["Tog‘lar sovuqni to‘sadi", "Dengiz yaqin", "Vulqon bor"], ["Shimol va sharqda tog‘.", "To‘sadi."], 137, "yo‘lini to‘sadi"),
        ch("Oqsuv nimadan to‘yinadi?", ["Qor va muzlikdan", "Yomg‘irdan", "Kanaldan"], ["Botirboy va Seversev muzliklari.", "Muzlikdan."], 138, "Seversev muzligidan boshlanuvchi", fig="p135-oqsuv"),
    ])

lesson("Surxondaryo: eng janubiy okrug",
    figures=[surx, F["hisor-etagi"]],
    cards=[
        card("Qayerda?", "Eng janubda. Afg‘oniston bilan chegara — Amudaryo.", 140, "Surxondaryo okrugi O‘zbekistonning eng janubida", fig="p141-surxondaryo-xaritasi", rule=True),
        card("Tog‘ devorlari", "Shimolda Hisor, g‘arbda Boysun va Ko‘hitang, sharqda Bobotog‘.", 142, "Okrugni shimol tomonidan Hisor tizmasi", fig="p141-surxondaryo-xaritasi", rule=True),
        card("Eng baland cho‘qqi shu yerda", "Hazrat Sulton, 4 643 m.", 142, "baland cho‘qqi — Hazrat Sulton", fig="p141-hisor-etagi", rule=True),
        card("Uchburchak vodiy", "Uzunligi 170 km. Janubda keng, 110 km; shimolda tor, 15–20 km.", 142, "ko‘ra vodiy uchburchakka o‘xshash", fig="p141-surxondaryo-xaritasi"),
        card("Boyliklari", "Sharg‘unda toshko‘mir, Xo‘jaikonda eng katta tuz koni. Neft ham bor.", 142, "katta Xo‘jaikon tuz koni", rule=True),
    ],
    examples=[
        ex("Yo‘nalishni toping", "Surxondaryo daryosi shimoldan janubga oqadi. Nega?", ["Shimolda Hisor baland.", "Janubda vodiy past."], "Yer janubga pasayadi", 142, "zilgan bo‘lib, shu yo‘nalishda pasayib", fig="p141-surxondaryo-xaritasi"),
        ex("Cho‘qqilar", "Hisor 4 643 m, Bobotog‘ 2 289 m. Farqi?", ["4 643 − 2 289 = 2 354."], "2 354 m", 142, "eng baland Zarkosa cho‘qqisi 2289"),
    ],
    qs=[
        ch("Okrugning janubiy chegarasi qaysi daryo?", ["Amudaryo", "Sirdaryo", "Zarafshon"], ["Narigi qirg‘oq — Afg‘oniston.", "Amudaryo."], 140, "Amudaryo orqali o‘tgan davlat chegarasiga", fig="p141-surxondaryo-xaritasi"),
        ch("Sharqda qaysi tog‘ bor?", ["Bobotog‘", "Ko‘hitang", "Nurota"], ["Ko‘hitang g‘arbda.", "Bobotog‘."], 142, "okrugining sharqida Bobotog‘", fig="p141-surxondaryo-xaritasi"),
        ch("Sharg‘unda nima qazib olinadi?", ["Toshko‘mir", "Oltin", "Marmar"], ["U yaxshi yonadi.", "Toshko‘mir."], 142, "toshko‘mir Sharg‘undan qazib"),
        ch("Vodiy qayerda kengroq?", ["Janubda", "Shimolda", "Hamma joyda teng"], ["Shakli uchburchak.", "Janubda."], 142, "ko‘ra vodiy uchburchakka o‘xshash"),
        ch("Xo‘jaikon nima bilan mashhur?", ["Tuz koni", "Suv ombori", "Muzlik"], ["Mamlakatda eng kattasi.", "Tuz."], 142, "katta Xo‘jaikon tuz koni"),
    ])

lesson("Surxondaryo: anor va xurmo yurti",
    figures=[surx, F["uchqizil"], F["boysun-darasi"]],
    cards=[
        card("Quruq subtropik iqlim", "Hisor shimol sovug‘ini to‘sadi. Qish qisqa va iliq: yanvarda +2,8 °C.", 143, "vodiysining iqlimi quruq subtropik", fig="p141-surxondaryo-xaritasi", rule=True),
        card("Eng issiq kun", "Termiz, 1914-yil 21-iyul: +50 °C. O‘zbekiston rekordi.", 143, "Bu respublikamizda qayd qilingan eng", rule=True),
        card("Anor, anjir, xurmo", "Bu yerda issiqsevar mevalar o‘sadi. Denovda maxsus bog‘ bor.", 145, "anjir, xurmo, shakarqamish, sitrus", rule=True),
        card("Daryolari", "To‘polon va Qoratog‘ qo‘shilib, Surxondaryo bo‘ladi. U 196 km oqib, Amudaryoga quyiladi.", 143, "Surxondaryo To‘polondaryo bilan Qoratog‘", fig="p141-boysun-darasi", rule=True),
        card("Suv omborlari", "Janubiy Surxon va Uchqizil.", 144, "Uchqizil (suv sig‘imi 16 mln", fig="p141-uchqizil"),
        card("Surxondaryo qo‘riqxonasi", "Amudaryodagi Payg‘ambarorolda xongul, Ko‘hitangda burama shoxli morxo‘r asraladi.", 145, "Birinchi qismi Payg‘ambarorol", rule=True),
    ],
    examples=[
        ex("Nega xurmo Toshkentda sovuq uradi?", "Surxondaryoda esa bemalol o‘sadi. Nega?", ["Surxondaryo janubda.", "Hisor sovuqni to‘sadi."], "Qishi iliq", 145, "Surxondaryo vodiysida quruq subtropik iqlim", fig="p141-surxondaryo-xaritasi"),
        ex("Yog‘in qachon?", "Yozda yog‘inning 1–2 foizi, qishda 46–48 foizi tushadi. Ekin yozda nimadan suv oladi?", ["Yozda yomg‘ir deyarli yo‘q.", "Daryo va suv ombori qoladi."], "Daryo va suv omboridan", 143, "yozga esa atigi 1—2 foizi", fig="p141-uchqizil"),
    ],
    qs=[
        ch("Surxondaryo vodiysining iqlimi?", ["Quruq subtropik", "Mo‘tadil dengiz", "Subarktik"], ["Anor va xurmo o‘sadi.", "Quruq subtropik."], 143, "vodiysining iqlimi quruq subtropik"),
        ch("Shimol sovug‘ini nima to‘sadi?", ["Hisor tog‘i", "Amudaryo", "Bobotog‘"], ["Hisor shimolda.", "Hisor."], 142, "Okrugni shimol tomonidan Hisor tizmasi", fig="p141-surxondaryo-xaritasi"),
        num("Termizdagi rekord harorat necha gradus?", "50", ["1914-yil.", "+50."], 143, "+50°C ga ko‘tarilganligi", unit="°C"),
        ch("Surxondaryo qaysi daryolardan hosil bo‘ladi?", ["To‘polon va Qoratog‘", "Chatqol va Piskom", "Norin va Qoradaryo"], ["Ikkalasi Hisordan.", "To‘polon va Qoratog‘."], 143, "Surxondaryo To‘polondaryo bilan Qoratog‘"),
        ch("Morxo‘r qayerda asraladi?", ["Ko‘hitang tog‘ida", "Payg‘ambarorolda", "Denov bog‘ida"], ["U tog‘ echkisi.", "Ko‘hitang."], 146, "tog‘ landshafti hamda morxo‘r"),
        ch("Bobotog‘ nima bilan mashhur?", ["Xandonpista", "Archa", "Xurmo"], ["Tog‘ sharqda.", "Xandonpista."], 145, "zining xandonpistalari bilan mashhurdir"),
    ])
sys.exit(finish())
