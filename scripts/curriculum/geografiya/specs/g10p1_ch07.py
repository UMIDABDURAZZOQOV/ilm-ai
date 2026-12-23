import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-10/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
C = lambda n: ours(B + f"c-{n}.webp")
M = lambda n: ours(B + f"m-{n}.webp")
E8 = lambda n: ours(f"geografiya-8b/{n}.webp")
start("geo-uz-g10-p1", 7, "Afrika, Avstraliya va Amerika", "grade10/g10p1-ch07-afrika-amerika.json", first=47)
gib = P("gibraltar", 142, "31,88,239,225"); mus = P("afrika-1914", 142, "34,284,240,517"); sax = P("saxel", 142, "31,565,239,758")
azi = P("afrika-zichlik", 145, "415,307,556,463"); din = P("afrika-dinlar", 146, "324,215,534,422")
dra = P("drakon", 148, "170,504,360,619"); kal = P("kalaxari", 148, "363,504,553,619"); key = P("keyptaun", 149, "47,553,287,734"); tuy = P("tuyaqush", 149, "294,553,534,734")
abu = P("abuja", 151, "43,349,233,513"); nre = P("nigeriya-relyef", 151, "236,349,425,513"); nza = P("neft-zavodi", 152, "58,373,551,683")
qoh = P("qohira", 154, "171,457,360,596"); nil = P("nil", 154, "364,457,553,596"); asv = P("asvon", 155, "43,278,312,423"); suv = P("suvaysh", 155, "317,278,537,423"); sfi = P("sfinks", 155, "101,517,482,734")
kos = P("kossyushko", 159, "43,444,232,586"); ach = P("avstraliya-choli", 159, "236,444,425,586"); sid = P("sidney", 160, "58,210,551,518"); avz = P("avstraliya-zichlik", 160, "62,557,290,780"); qoy = P("qoychilik", 161, "43,137,309,286"); qo2 = P("qoylar", 161, "44,294,288,476")
pan = P("panama", 162, "57,401,551,678")
den = P("denali", 167, "43,493,232,619"); aja = P("ajal-vodiysi", 167, "237,493,425,619"); nyu = P("nyu-york", 168, "58,379,551,686"); aqz = P("aqsh-zichlik", 169, "106,125,478,382")
pax = P("paxta", 171, "43,270,536,675"); yel = P("yellouston", 172, "62,252,301,411"); ye2 = P("yellouston-tepadan", 172, "308,252,549,411"); nia = P("niagara", 172, "61,416,549,665"); ray = P("aqsh-rayonlari", 173, "95,148,500,407")
kan = P("kanada-tabiat", 174, "171,485,379,610"); tor = P("toronto", 174, "383,485,551,610"); kzi = P("kanada-aholi", 175, "432,84,555,192"); pla = P("platforma", 175, "433,289,555,396")
ama = P("amazoniya", 176, "86,606,315,758"); san = P("san-paulu", 176, "320,606,551,758"); bzi = P("braziliya-zichlik", 177, "314,87,552,309"); sha = P("shakarqamish", 177, "257,621,552,768"); brz = P("brazilia", 178, "60,482,558,740")
maf = M("afrika"); mam = M("amerika"); aho = C("afrika-aholi"); bol = C("afrika-bola"); jar = C("jar"); ene = C("aqsh-energiya"); tda = C("tort-davlat"); tsh = C("tort-shahar")

lesson("Afrika xaritasi",
    figures=[maf, gib, mus, sax],
    cards=[
        card("Qayerda?", "O‘rtasidan ekvator o‘tadi. Maydoni 30,3 mln kv. km.", 141, "Afrikaning o‘rtasidan ekvator chizig‘i", fig="m-afrika", rule=True),
        card("Qo‘shnilari", "Osiyodan — Suvaysh kanali va Qizil dengiz, Yevropadan — Gibraltar ajratadi.", 141, "dengiz va Gibraltar bo‘g‘izi esa Yevropa", fig="p142-gibraltar", rule=True),
        card("Mustamlaka davri", "1914-yilda faqat Efiopiya va Liberiya mustaqil edi.", 141, "1914-yilga kelib Afrikada faqatgina 2 ta", fig="p142-afrika-1914", rule=True),
        card("Afrika yili", "1960-yilda 17 davlat mustaqil bo‘ldi. Hozir 54 davlat bor.", 142, "Afrikaning hozirgi siyosiy xaritasida 54 ta", rule=True),
        card("Dengizsiz davlatlar", "16 ta davlat dengizga chiqmaydi — bu dunyoda eng ko‘p. Lesoto to‘liq JAR ichida.", 142, "16 ta davlat quruqlik ichkarisida joylashgan", rule=True),
        card("Saxel", "Sahroi Kabir janubidagi chala cho‘l. Yildan yilga cho‘lga aylanyapti.", 143, "cho‘llashish jarayonidan eng jiddiy zarar", fig="p142-saxel", rule=True),
    ],
    examples=[
        ex("Chegara nega to‘g‘ri chiziq?", "Afrikada ko‘p chegara chizg‘ich bilan chizilgandek. Nega?", ["Chegarani Yevropa davlatlari chizgan.", "Xalq qayerda yashashini hisobga olmagan."], "Mustamlaka davridan qolgan", 142, "chegaralari mustamla- kachilik davrida shakllangan"),
        ex("Efiopiya", "Efiopiya aholisi 115 mln. Uning dengizi yo‘q. Tovar qanday keladi?", ["Qo‘shni Jibutining porti orqali.", "Yo‘l uzayadi, tovar qimmatlashadi."], "Qo‘shni davlat porti orqali", 142, "davlati orasida aholi soni bo‘yicha yetakchisi"),
    ],
    qs=[
        ch("1914-yilda qaysi davlat mustaqil edi?", ["Efiopiya", "Misr", "Nigeriya"], ["Yana Liberiya."], 141, "1914-yilga kelib Afrikada faqatgina 2 ta"),
        ch("Algeriya (Jazoir) kimning mustamlakasi edi?", ["Fransiyaning", "Belgiyaning", "Germaniyaning"], ["Xaritada ko‘k rang."], 142, "Afrikaning hozirgi siyosiy xaritasida 54 ta", fig="p142-afrika-1914"),
        ch("Qaysi davlat boshqa davlat ichida?", ["Lesoto", "Chad", "Mali"], ["Uni JAR o‘rab turadi."], 142, "Lesoto davlati geografik o‘rnining"),
        ch("Qaysi biri orol davlat?", ["Madagaskar", "Gana", "Keniya"], ["Yana Mavrikiy, Seyshel, Komor."], 142, "Madagaskar, Kabo Verde, Komor orollari"),
        num("54 davlatdan 3 tasi monarxiya. Respublika nechta?", "51", ["54 − 3 = 51."], 142, "Afrika davlatlaridan 51 tasi respublika", unit="ta"),
        ch("Saxelning muammosi?", ["Cho‘llashish", "Sovuq", "Ko‘p yomg‘ir"], ["Yomg‘ir kam, mol ko‘p boqiladi."], 143, "cho‘llashish jarayonidan eng jiddiy zarar", fig="p142-saxel"),
    ])

lesson("Afrika aholisi va xo‘jaligi",
    figures=[aho, bol, azi, din, maf],
    cards=[
        card("Aholisi", "1,34 mlrd kishi. Eng ko‘pi Nigeriyada.", 145, "Afrikada 2020-yil holatiga ko‘ra 1,34 milliardga yaqin", fig="c-afrika-aholi", rule=True),
        card("Tez o‘sadi", "Yiliga 2,6 foiz. Dunyoda 1,1 foiz. Bola ko‘p tug‘iladi.", 145, "Afrikada bu ko‘rsatkich 2,6% ni", fig="c-afrika-bola", rule=True),
        card("Qayerda yashaydi?", "Nil bo‘yi, Gvineya qo‘ltig‘i, Sharqiy Afrika zich. Cho‘l bo‘sh.", 145, "Nil vodiysi va deltasi", fig="p145-afrika-zichlik", rule=True),
        card("Ikki Afrika", "Shimoli — arablar, islom. Tropik Afrika — yuzlab xalq, turli din.", 146, "arab va barbarlar ustunlik qiladi", figs=["m-afrika", "p146-afrika-dinlar"], rule=True),
        card("Xomashyo sotadi", "Neft, mis, uran, olmos, oltin. Zavod kam.", 146, "xomashyo yetkazadigan tarmoqlar ustunlik qiladi", rule=True),
        card("Bitta ekin", "Kot-d‘Ivuar va Gana — kakao, Efiopiya — kofe, Keniya — choy. Bu xavfli.", 146, "bir ekin turining yakkahokimligi xosdir", rule=True),
    ],
    examples=[
        ex("Bitta ekin nega xavfli?", "Gana asosan kakao sotadi. Kakao arzonlashsa nima bo‘ladi?", ["Pul faqat kakaodan keladi.", "Narx tushsa, daromad ham tushadi."], "Butun davlat pulsiz qoladi", 146, "bir ekin turining yakkahokimligi xosdir"),
        ex("Bir yilda qancha?", "1340 mln aholi yiliga 2,6 foiz ko‘paydi. Qancha odam qo‘shildi?", ["1340 · 0,026 ≈ 35."], "≈ 35 mln — O‘zbekiston aholisicha", 145, "Afrikada bu ko‘rsatkich 2,6% ni"),
    ],
    qs=[
        ch("Afrikada aholisi bo‘yicha ikkinchi davlat?", ["Efiopiya", "Misr", "JAR"], ["115 mln."], 145, "Afrikada 2020-yil holatiga ko‘ra 1,34 milliardga yaqin", fig="c-afrika-aholi"),
        num("Nigerda bir ayolga 7,1, Yaponiyada 1,3 bola. Farqi?", "5.8", ["7,1 − 1,3 = 5,8."], 145, "tug‘ilish va aholi tabiiy ko‘payishining yuqori", fig="c-afrika-bola"),
        ch("Shimoliy Afrikada asosiy xalq?", ["Arablar", "Hindlar", "Inglizlar"], ["Asosiy din — islom."], 146, "arab va barbarlar ustunlik qiladi"),
        ch("Keniyaning asosiy ekini?", ["Choy", "Kakao", "Paxta"], ["Kakao — Ganada."], 146, "bir ekin turining yakkahokimligi xosdir"),
        ch("Zambiya va KDR nima qaziydi?", ["Mis", "Fosforit", "Neft"], ["Fosforit — Marokashda."], 146, "Zambiya va KDR mis rudalari"),
        ch("Qayerda aholi eng siyrak?", ["Sahroi Kabirda", "Nil bo‘yida", "Gvineya sohilida"], ["Suv yo‘q."], 145, "tropik cho‘llarda aholi zichligi juda past", fig="p145-afrika-zichlik"),
    ])

lesson("Janubiy Afrika Respublikasi",
    figures=[dra, kal, key, tuy, jar],
    cards=[
        card("Pasport", "Aholisi 59,6 mln (2020). Ikki okean orasida.", 148, "qit‘asining chekka janubiy qismida", fig="p149-keyptaun", rule=True),
        card("Uch poytaxt", "Pretoriya — prezident, Keyptaun — parlament, Blumfonteyn — sud.", 148, "JAR parlamenti Keyptaunda, Oliy sudi esa", rule=True),
        card("Tabiati", "Sharqda Drakon tog‘lari, shimoli-g‘arbda Kalaxari cho‘li.", 148, "Sharqiy qismida Drakon tog‘lari", figs=["p148-drakon", "p148-kalaxari"], rule=True),
        card("Yer osti boyligi", "Oltin, platina, olmos, ko‘mir, marganes.", 149, "platina, palladiy rudalari, olmos", rule=True),
        card("Aholisi", "80 foizga yaqini mahalliy xalqlar. 11 ta til rasmiy.", 148, "JAR konstitutsiyasiga binoan 11 ta til", fig="c-jar", rule=True),
        card("Xo‘jaligi", "Afrikada eng rivojlangan. Uzum, qo‘y, hatto tuyaqush boqadi.", 149, "JAR Afrikaning iqtisodiy jihatdan eng", fig="p149-tuyaqush", rule=True),
    ],
    examples=[
        ex("Diagrammani o‘qiymiz", "JARda bolalar ulushi Afrikadan kam. Bu nimani bildiradi?", ["Bola kamroq tug‘iladi.", "Shahar ko‘p, tibbiyot yaxshi."], "JAR rivojlangan davlatlarga yaqin", 149, "suv resurslari hamda sanoatning rivojlanganligi", fig="c-jar"),
        ex("Zichlik", "Aholi 59,6 mln, maydon 1219,9 ming kv. km.", ["59 600 : 1219,9 ≈ 49."], "≈ 49 kishi", 149, "suv resurslari hamda sanoatning rivojlanganligi"),
    ],
    qs=[
        ch("Parlament qaysi shaharda?", ["Keyptaun", "Pretoriya", "Durban"], ["Prezident esa Pretoriyada."], 148, "JAR parlamenti Keyptaunda, Oliy sudi esa"),
        ch("Eng yirik shahri?", ["Yoxannesburg", "Pretoriya", "Blumfonteyn"], ["Iqtisodiy poytaxt."], 148, "iqtisodiy poytaxti — Yoxannesburg"),
        ch("Eng katta daryosi?", ["Oranj", "Nil", "Zambezi"], ["Atlantikaga quyiladi."], 148, "JARdagi eng yirik daryo — Oranj"),
        ch("Afrikanerlar kim?", ["Gollandlar avlodi", "Arablar", "Hindlar"], ["Afrikaans tilida gapiradi."], 148, "ko‘chib kelgan gollandlarning avlodlari"),
        num("59,6 mln aholining 67 foizi shaharda. Necha mln? (butun son)", "40", ["59,6 · 0,67 ≈ 40."], 148, "Shahar aholisining ulushi 67%", unit="mln"),
        ch("Elektr asosan nimadan?", ["Ko‘mirdan", "Suvdan", "Gazdan"], ["Ko‘mir ko‘p, suv kam."], 149, "asosan ko‘mirda ishlaydigan IESlarda"),
    ])

lesson("Nigeriya",
    figures=[abu, nre, nza, aho],
    cards=[
        card("Pasport", "Aholisi 206,1 mln (2020) — Afrikada birinchi. 36 shtatli federatsiya.", 151, "Nigeriya federativ davlat bo‘lib, 36 ta shtat", fig="c-afrika-aholi", rule=True),
        card("Poytaxti ko‘chgan", "Avval Lagos edi. Juda to‘lib ketdi. 1991-yildan — Abuja.", 152, "poytaxt Abuja shahriga ko‘chirilgan", fig="p151-abuja", rule=True),
        card("Tabiati", "Doim issiq. Janubda yomg‘ir ko‘p — o‘rmon, shimolda kam — savanna.", 151, "Yog‘in miqdori janubiy dengizbo‘yi", fig="p151-nigeriya-relyef", rule=True),
        card("Niger daryosi", "Afrikada uchinchi uzun daryo. Quyilishda katta delta hosil qilgan.", 151, "Niger deltasi mamlakatning muhim iqtisodiy", rule=True),
        card("Ko‘p xalq", "250 dan ortiq. Yiriklari — xausa, yoruba, igbo. Davlat tili — ingliz.", 152, "Eng yirik millatlar — xausa, yoruba", rule=True),
        card("Neft", "Davlat pulining asosiy qismi neftdan. Aholi ko‘pi esa dehqon.", 152, "daromadlarining bosh manbai — neft eksporti", fig="p152-neft-zavodi", rule=True),
    ],
    examples=[
        ex("Nega ingliz tili?", "250 xalq bor. Davlat tili nega ingliz tili?", ["Avval Britaniya mustamlakasi edi.", "Bitta xalq tilini tanlash qolganlarni xafa qiladi."], "Hammaga birdek begona, betaraf til", 152, "aholisi 250 tadan ziyod mahalliy millat"),
        ex("Boymi, kambag‘almi?", "Jami mahsuloti Afrikada birinchi. Kishi boshiga 5200 dollar. Nega oz?", ["Mahsulot katta.", "Lekin 206 mln kishiga bo‘linadi."], "Aholi ko‘p — ulush kichik", 152, "YIMning aholi jon boshiga to‘g‘ri keladigan"),
    ],
    qs=[
        ch("Hozirgi poytaxti?", ["Abuja", "Lagos", "Niamey"], ["Niamey — Niger poytaxti."], 152, "poytaxt Abuja shahriga ko‘chirilgan"),
        ch("Niger daryosi qayerga quyiladi?", ["Gvineya qo‘ltig‘iga", "Qizil dengizga", "O‘rta dengizga"], ["Atlantika okeaniga kiradi."], 151, "Niger Gvineya qo‘ltig‘iga quyilishda"),
        ch("Shimolda qaysi din ko‘p?", ["Islom", "Xristianlik", "Buddizm"], ["Janubda — xristianlik."], 152, "Nigeriyaning shimoliy shtatlarida islom dini"),
        ch("Yer qayerda past?", ["Janubda", "Shimolda", "Sharqda"], ["Xaritada yashil."], 151, "Nigeriya shimolida relyef asosan yassi", fig="p151-nigeriya-relyef"),
        num("Nigeriya 206,1, Misr 100,8 mln. Farqi?", "105.3", ["206,1 − 100,8 = 105,3."], 151, "Nigeriya federativ davlat bo‘lib, 36 ta shtat", unit="mln", fig="c-afrika-aholi"),
        ch("Asosiy daromad?", ["Neft", "Kofe", "Turizm"], ["Konlari janubda."], 152, "daromadlarining bosh manbai — neft eksporti"),
    ])

lesson("Misr",
    figures=[qoh, nil, asv, suv, sfi],
    cards=[
        card("Pasport", "Poytaxti — Qohira. Aholisi 100,8 mln (2020). Ikki qit‘ada: Sinay — Osiyoda.", 154, "qit‘asidagi Sinay yarimorolida", fig="p154-qohira", rule=True),
        card("Cho‘l", "Yiliga 200 mm ham yomg‘ir yog‘maydi.", 154, "mamlakat hududi asosan tropik cho‘llar", rule=True),
        card("Nil — hayot", "Yagona daryo. Aholining 90 foizdan ko‘pi uning bo‘yida.", 154, "Mamlakatning yagona daryosi", fig="p154-nil", rule=True),
        card("Asvon to‘g‘oni", "Nilni to‘sib, katta suv ombori qilingan. Ekinga suv, uyga tok beradi.", 154, "Asvon suv ombori barpo etilgan", fig="p155-asvon", rule=True),
        card("Suvaysh kanali", "O‘rta va Qizil dengizni ulaydi. Kemalar pul to‘lab o‘tadi.", 155, "kemalar tranzitidan tushadigan bojlar", fig="p155-suvaysh", rule=True),
        card("Xo‘jaligi", "Paxta, bug‘doy, sholi, neft, turizm. Donni baribir chetdan oladi.", 155, "Misr iqtisodiyotining muhim tarmoqlaridan biri turizmdir", fig="p155-sfinks", rule=True),
    ],
    examples=[
        ex("Haqiqiy zichlik", "O‘rtacha zichlik 101 kishi. Nil bo‘yida nega minglab?", ["Yerning ko‘pi cho‘l.", "Odam faqat suv bor joyda."], "Hamma Nil bo‘yiga yig‘ilgan", 154, "aholi juda notekis joylashgan"),
        ex("Suvaysh yopilsa", "Kema Hindistondan Yevropaga qanday boradi?", ["Afrikani aylanib o‘tadi.", "Yo‘l uzayadi, yoqilg‘i ko‘p ketadi."], "JAR atrofidan — uzoq yo‘l", 154, "Suvaysh kanali bu ikki dengizni tutashtiradi"),
    ],
    qs=[
        ch("Suvaysh kanali qaysi dengizlarni ulaydi?", ["O‘rta va Qizil", "Qora va O‘rta", "Qizil va Arab"], ["Osiyo va Afrika chegarasi ham."], 154, "Suvaysh kanali bu ikki dengizni tutashtiradi"),
        ch("Nil qaysi tomonga oqadi?", ["Janubdan shimolga", "Shimoldan janubga", "Sharqdan g‘arbga"], ["O‘rta dengizga quyiladi."], 154, "janubdan shimolga kesib o‘tib"),
        ch("Nil nega “tranzit” daryo?", ["Cho‘ldan o‘tadi, irmoq olmaydi", "Kema o‘tadi", "Quriydi"], ["Suvi janubdagi nam joydan keladi."], 154, "oqib o‘tadigan tranzit daryo"),
        ch("Misr nimani ko‘p sotib oladi?", ["Don", "Paxta", "Neft"], ["Aholisi ko‘p, yeri kam."], 155, "donga bo‘lgan ehtiyojini import hisobiga"),
        num("100,8 mln aholi yiliga 1,8 foiz ko‘paysa, qancha qo‘shiladi? (o‘ndan birgacha, mln)", "1.8", ["100,8 · 0,018 ≈ 1,8."], 154, "ya‘ni deyarli 2 mln kishiga", unit="mln"),
        ch("Asvon ombori nima uchun kerak?", ["Suv yig‘ish va tok", "Baliqni to‘sish", "Kema yasash"], ["Toshqin suvi yil bo‘yi yetadi."], 154, "Asvon suv ombori barpo etilgan"),
    ])

lesson("Avstraliya",
    figures=[kos, ach, sid, avz, qoy, qo2],
    cards=[
        card("Bir materik — bir davlat", "Maydoni 7692 ming kv. km. Aholisi atigi 25,8 mln (2020).", 159, "materikni to‘liq egallagan dunyodagi yagona", rule=True),
        card("Poytaxti", "Kanberra. Eng katta shaharlari esa Sidney va Melburn.", 159, "Kanberra shahri Avstraliyaning", fig="p160-sidney", rule=True),
        card("Quruq yer", "Yerning ko‘pi cho‘l. Asosiy daryosi — Murrey.", 159, "Mamlakat hududining katta qismini cho‘l", fig="p159-avstraliya-choli", rule=True),
        card("Tog‘i past", "Eng balandi — Kossyushko, 2228 m.", 159, "eng baland nuqtasi — Kossyushko", fig="p159-kossyushko", rule=True),
        card("Aholisi", "1 kv. km ga 3 kishi. Hamma sohilda. Tub xalq — aborigenlar, 1 foiz.", 160, "aholi zichligi eng past davlatlardan", fig="p160-avstraliya-zichlik", rule=True),
        card("Xo‘jaligi", "Temir, ko‘mir, uran. Jun eksportida birinchi.", 160, "jun eksporti bo‘yicha esa 1-o‘rinda", figs=["p161-qoychilik", "p161-qoylar"], rule=True),
    ],
    examples=[
        ex("Odam nega sohilda?", "Avstraliyaning o‘rtasi bo‘sh. Nega?", ["O‘rtasi cho‘l, suv yo‘q.", "Sharqiy sohilda yomg‘ir bor."], "Suv faqat sohilda", 160, "ichki hududlarida esa aholi juda siyrak", fig="p160-avstraliya-zichlik"),
        ex("Zichlik", "25,8 mln kishi, 7692 ming kv. km.", ["25 800 : 7692 ≈ 3,4."], "≈ 3 kishi", 160, "aholi zichligi eng past davlatlardan"),
    ],
    qs=[
        ch("Poytaxti?", ["Kanberra", "Sidney", "Melburn"], ["Ikki katta shahar orasida qurilgan."], 159, "Kanberra shahri Avstraliyaning"),
        ch("Aholi asosan nima hisobiga ko‘payadi?", ["Ko‘chib kelganlar", "Ko‘p tug‘ilish", "Urush"], ["Tabiiy ko‘payish 0,5 foiz."], 159, "tashqi migratsiya ko‘proq ta‘sir"),
        ch("Nima sotishda dunyoda birinchi?", ["Jun", "Neft", "Kofe"], ["Qo‘yi juda ko‘p."], 160, "jun eksporti bo‘yicha esa 1-o‘rinda"),
        ch("Sharqidagi tog‘?", ["Katta Suvayirg‘ich", "And", "Drakon"], ["Kossyushko shu yerda."], 159, "o‘rtacha balandlikdagi Katta Suvayirg‘ich"),
        ch("Aholi eng zich joy?", ["Janubi-sharq", "Markaz", "Shimoli-g‘arb"], ["Sidney va Melburn shu yerda."], 161, "hududi hisoblanadi", fig="p160-avstraliya-zichlik"),
        num("25,8 mln aholining 86 foizi shaharda. Necha mln? (butun son)", "22", ["25,8 · 0,86 ≈ 22."], 160, "yuqori urbanizatsiyalashgan davlatlar qatoriga", unit="mln"),
    ])

lesson("Amerika xaritasi",
    figures=[mam, pan, table("t-amerika", ["Tur", "Davlatlar"], [["Orol (13 ta)", "Kuba, Gaiti, Yamayka, Bagam va boshqalar"], ["Sohil bo‘yida (20 ta)", "AQSH, Kanada, Meksika, Braziliya, Argentina, Chili va boshqalar"], ["Ichki (2 ta)", "Boliviya, Paragvay"]])],
    cards=[
        card("Ikki materik", "Shimoliy va Janubiy Amerika. Orasida — Panama kanali.", 162, "Panama kanali ajratadi", fig="p162-panama", rule=True),
        card("35 davlat", "Kanada, AQSH, Braziliya, Argentina — dunyoning eng katta 10 taligida.", 162, "siyosiy xaritasida 35 ta mustaqil davlat", rule=True),
        card("Dengizga ko‘ra", "13 tasi orol. Faqat Boliviya va Paragvay dengizsiz.", 165, "ta davlat — Boliviya va Paragvay dengizga", fig="t-amerika", rule=True),
        card("Boshqaruv", "26 respublika, 9 monarxiya. Bular Britaniya qirolini davlat boshlig‘i deb tan oladi.", 165, "26 tasi respublika, 9 tasi Britaniya", rule=True),
        card("Lotin Amerikasi", "AQSHdan janubdagi hammasi. Ispan, portugal, fransuz tili lotindan chiqqan.", 165, "portugal va fransuz tillarida so‘zlashishi", fig="m-amerika", rule=True),
        card("Grenlandiya", "Eng katta orol. Daniyaga qaraydi.", 162, "U Daniya qirolligi tarkibidagi avtonom", rule=True),
    ],
    examples=[
        ex("Meksika qayerda?", "Meksika Shimoliy Amerika materigida. Lekin Lotin Amerikasi deyiladi. Nega?", ["Materik — tabiatga ko‘ra.", "Mintaqa — til va madaniyatga ko‘ra.", "Meksikada ispancha gapiradi."], "Tili va madaniyati lotin", 165, "portugal va fransuz tillarida so‘zlashishi"),
        ex("Panama kanali", "Kema Nyu Yorkdan Los Anjelesga boradi. Kanal nega kerak?", ["Kanalsiz butun Janubiy Amerikani aylanadi.", "Kanal bilan to‘g‘ri o‘tadi."], "Yo‘l juda qisqaradi", 162, "Panama kanali ajratadi", fig="p162-panama"),
    ],
    qs=[
        ch("Dengizga chiqmaydigan davlat?", ["Paragvay", "Urugvay", "Peru"], ["Yana Boliviya."], 165, "ta davlat — Boliviya va Paragvay dengizga"),
        ch("Karib dengizidagi eng katta orol davlat?", ["Kuba", "Yamayka", "Gaiti"], ["Poytaxti — Gavana."], 165, "eng kattasi Kubadir"),
        num("35 davlatdan 26 tasi respublika. Monarxiya nechta?", "9", ["35 − 26 = 9."], 165, "26 tasi respublika, 9 tasi Britaniya", unit="ta"),
        ch("Amerikani Osiyodan nima ajratadi?", ["Bering bo‘g‘izi", "Dreyk bo‘g‘izi", "Panama kanali"], ["Dreyk — Antarktida tomonda."], 162, "Bering bo‘g‘izi bilan Osiyodan"),
        ch("Qaysi biri Lotin Amerikasida emas?", ["Kanada", "Meksika", "Chili"], ["Xaritada ko‘k rang."], 165, "Shimoliy Amerikada AQSH va Kanada", fig="m-amerika"),
        ch("Qaysi davlat federativ?", ["Meksika", "Peru", "Kuba"], ["Yana AQSH, Kanada, Braziliya, Argentina, Venesuela."], 165, "Amerikada 7 ta federativ davlat"),
    ])

lesson("AQSH: yer va odamlar",
    figures=[den, aja, nyu, aqz],
    cards=[
        card("Pasport", "Poytaxti — Vashington. Maydoni 9519 ming kv. km. Aholisi 329,9 mln (2020).", 167, "yetakchi davlatlaridan biri", rule=True),
        card("Uch qism", "Asosiy 48 shtat, Alyaska va Gavayi. Jami 50 shtat.", 167, "AQSH 50 ta shtat va Kolumbiya", rule=True),
        card("Eng baland va eng past", "Denali — 6194 m, Ajal vodiysi — dengizdan 86 m past.", 167, "Materikning eng past nuqtasi — Ajal vodiysi", figs=["p167-denali", "p167-ajal-vodiysi"], rule=True),
        card("Suvlari", "Missisipi, Missuri. Shimolda beshta Buyuk ko‘l.", 168, "Buyuk ko‘llar tizimi joylashgan", rule=True),
        card("Aholisi", "Ko‘chib kelganlar avlodi. Tub xalq — hindular, juda oz.", 168, "AQSHning tub aholisi amerikalik hindular", fig="p168-nyu-york", rule=True),
        card("Megalopolis", "Uchta: Boston–Vashington, Chikago–Pitsburg, San-Fransisko–San-Diyego.", 168, "AQSH hududida 3 ta megalopolis", fig="p169-aqsh-zichlik", rule=True),
    ],
    examples=[
        ex("Tornado", "AQSHda tornado nega ko‘p?", ["Janubdan issiq nam havo keladi.", "Shimoldan sovuq havo keladi.", "O‘rtada tekislik — to‘suvchi tog‘ yo‘q."], "Issiq va sovuq havo tekislikda to‘qnashadi", 167, "Meksika ko‘rfaziga tutash hududlarda tropik"),
        ex("Zichlik", "329,9 mln kishi, 9519 ming kv. km.", ["329 900 : 9519 ≈ 35."], "≈ 35 kishi", 168, "AQSHda aholi zichligining o‘rtacha"),
    ],
    qs=[
        ch("Alyaska nima?", ["Shtat", "Alohida davlat", "Orol"], ["49-shtat, Kanada ortida."], 167, "49-shtat Alyaska, 50-shtat esa Gavayi"),
        ch("AQSH quruqlikda kimlar bilan chegaradosh?", ["Kanada va Meksika", "Kanada va Kuba", "Meksika va Panama"], ["Kuba — orol."], 167, "U quruqlikda faqat Kanada va Meksika"),
        num("Denali 6194 m, Ajal vodiysi −86 m. Farqi?", "6280", ["6194 + 86 = 6280."], 167, "Materikning eng past nuqtasi — Ajal vodiysi", unit="m"),
        ch("Aholi eng zich qism?", ["Shimoli-sharq", "Tog‘li g‘arb", "Alyaska"], ["Boston–Vashington shu yerda."], 168, "AQSHda aholi zichligining o‘rtacha", fig="p169-aqsh-zichlik"),
        ch("Ikkinchi ko‘p gapiriladigan til?", ["Ispan", "Fransuz", "Nemis"], ["50 mln kishiga yaqin."], 168, "kundalik hayotda ispan tilida"),
        ch("Chet eldan kelganlar soni bo‘yicha AQSH nechanchi?", ["Birinchi", "Uchinchi", "Beshinchi"], ["46 mln kishi."], 168, "AQSH xorijiy migrantlarning soni"),
    ])

lesson("AQSH xo‘jaligi",
    figures=[ene, pax, yel, ye2, nia, ray],
    cards=[
        card("Kuchi", "Jami mahsuloti dunyoda ikkinchi. Dollar — dunyo puli.", 170, "asosiy xalqaro valyuta funksiyasini", rule=True),
        card("Sanoati", "Samolyot, raketa, kompyuter, avtomobil. Neft va gaz qazishda birinchi.", 170, "aerokosmik sanoat, avtomobilsozlik", fig="c-aqsh-energiya", rule=True),
        card("Qayerda nima?", "Texas — neft. Buyuk ko‘llar — avtomobil. Kaliforniya — elektronika.", 170, "Buyuk ko‘llarga tutash shtatlar", rule=True),
        card("Dehqonchilik", "Makkajo‘xori, soya, paxta sotishda birinchi. Hammasi mashinada.", 171, "Makkajo‘xori, soya va paxta eksporti", fig="p171-paxta", rule=True),
        card("Turizmi", "Turizmdan eng ko‘p pul oladi. Yellouston, Niagara mashhur.", 172, "turizm hisobiga eng katta daromad", figs=["p172-yellouston", "p172-yellouston-tepadan", "p172-niagara"]),
        card("To‘rt rayon", "Shimoli-sharq — bank. O‘rta G‘arb — don. Janub — neft, paxta. G‘arb — elektronika, tog‘.", 172, "4 ta yirik iqtisodiy rayon", fig="p173-aqsh-rayonlari", rule=True),
    ],
    examples=[
        ex("Avtomobil nega ko‘l bo‘yida?", "Avtomobil zavodlari nega Buyuk ko‘llar yonida?", ["Yaqinda temir va ko‘mir bor edi.", "Ko‘ldan kema arzon tashiydi."], "Po‘lat yaqin, tashish arzon", 170, "Buyuk ko‘llarga tutash shtatlar"),
        ex("Yoqilg‘i ulushi", "Neft 39, gaz 32, ko‘mir 12 foiz. Jami yonadigan yoqilg‘i?", ["39 + 32 + 12 = 83."], "83 foiz", 170, "balansida neft va tabiiy gaz yetakchi", fig="c-aqsh-energiya"),
    ],
    qs=[
        ch("Texas qaysi rayonda?", ["Janub", "G‘arb", "O‘rta G‘arb"], ["Xaritada yashil."], 172, "4 ta yirik iqtisodiy rayon", fig="p173-aqsh-rayonlari"),
        ch("AQSH eng ko‘p nimadan energiya oladi?", ["Neftdan", "Ko‘mirdan", "Atomdan"], ["39 foiz."], 170, "balansida neft va tabiiy gaz yetakchi", fig="c-aqsh-energiya"),
        ch("Paxta ko‘proq qayerda?", ["Missisipi janubida", "Alyaskada", "Buyuk ko‘llarda"], ["Issiq va nam."], 171, "Missisipi havzasining janubidagi paxta"),
        ch("Kimyo sanoati markazi?", ["Xyuston", "Boston", "Chikago"], ["Neft yonida."], 170, "yirik markazi Xyuston shahri"),
        ch("Eng ko‘p yo‘lovchili aeroport?", ["Atlanta", "Nyu York", "Chikago"], ["Ko‘p reys shu yerda ulanadi."], 172, "Atlanta shahridagi aeroport jahon"),
        num("Atom 8, suv 3, quyosh-shamol 6 foiz. Jami tutunsiz energiya?", "17", ["8 + 3 + 6 = 17."], 170, "balansida neft va tabiiy gaz yetakchi", unit="%", fig="c-aqsh-energiya"),
    ])

lesson("Kanada",
    figures=[kan, tor, kzi, pla],
    cards=[
        card("Pasport", "Poytaxti — Ottava. Maydoni bo‘yicha dunyoda 2-o‘rin. Aholisi 38,2 mln (2020).", 174, "kattaligi bo‘yicha jahonda 2-o‘rinda", rule=True),
        card("Sovuq yurt", "Yerning 75 foizi sovuq iqlimda. Tayga, tundra, muz.", 174, "sovuq iqlim zonasiga to‘g‘ri keladi", fig="p174-kanada-tabiat", rule=True),
        card("Ko‘l va o‘rmon", "Ko‘llar soni bo‘yicha dunyoda birinchi.", 174, "ko‘llar soni bo‘yicha dunyoda birinchi", rule=True),
        card("Ikki til", "Ingliz va fransuz. Fransuzlar Kvebekda, markazi — Monreal.", 174, "kanadalik inglizlar va kanadalik fransuzlardir", rule=True),
        card("Hamma janubda", "Aholi AQSH chegarasi yonida yashaydi. 1 kv. km ga 4 kishi.", 175, "aholi zichligi yuqori", figs=["p175-kanada-aholi", "p174-toronto"], rule=True),
        card("Xo‘jaligi", "Uran, nikel, kaliy tuzi, neft, yog‘och, qog‘oz, bug‘doy.", 175, "Kanada jahondagi eng yirik bug‘doy", fig="p175-platforma", rule=True),
    ],
    examples=[
        ex("Xaritani o‘qiymiz", "Xaritada to‘rt rangli joyning har birida aholining choragi yashaydi. Nima ko‘rinadi?", ["Qizil va yashil joy juda kichik.", "Lekin aholining yarmi shu yerda.", "Sariq joy ulkan, lekin bo‘sh."], "Aholi janubi-sharqda to‘plangan", 175, "aholi zichligi yuqori", fig="p175-kanada-aholi"),
        ex("Nega ikki til?", "Kanadada nega fransuz tili ham rasmiy?", ["Avval fransuzlar kelgan.", "Keyin inglizlar oldi.", "Kvebekda fransuzlar qolgan."], "Ikki xalq birga yashaydi", 174, "ham fransuz tillari rasmiy til"),
    ],
    qs=[
        ch("Poytaxti?", ["Ottava", "Toronto", "Monreal"], ["Toronto — eng yirik shahar."], 174, "Poytaxti — Ottava shahri"),
        ch("Fransuz tilida gapiradigan provinsiya?", ["Kvebek", "Ontario", "Alberta"], ["85 foizi shu yerda."], 174, "Kvebek provinsiyasida istiqomat"),
        ch("G‘arbidagi tog‘?", ["Kordilyera", "Appalachi", "And"], ["AQSHga ham davom etadi."], 174, "qismi baland Kordilyera tog‘lari"),
        ch("Quruqlikda kim bilan chegaradosh?", ["Faqat AQSH", "AQSH va Meksika", "AQSH va Rossiya"], ["Dunyodagi eng uzun chegara."], 174, "quruqlikda faqat AQSH bilan"),
        num("38,2 mln kishi, 9984,6 ming kv. km. Zichlik? (butun son)", "4", ["38 200 : 9984,6 ≈ 3,8 ≈ 4."], 175, "aholi zichligi yuqori", unit="kishi"),
        ch("Bug‘doy qayerda ekiladi?", ["Janubiy dashtda", "Tundrada", "Shimoliy orolda"], ["Yeri qora tuproq."], 175, "unumdor qora tuproqli dashtlarda"),
    ])

lesson("Braziliya",
    figures=[ama, san, bzi, sha, brz, tda, tsh],
    cards=[
        card("Pasport", "Poytaxti — Brazilia. Maydoni 8515,7 ming kv. km. Aholisi 211,8 mln (2020).", 176, "Janubiy Amerikadagi eng yirik davlat", figs=["p178-brazilia", "c-tort-davlat"], rule=True),
        card("Amazonka", "Dunyoning eng sersuv daryosi. Atrofi — ulkan o‘rmon.", 176, "uzun va sersuv daryosi — Amazonka", fig="p176-amazoniya", rule=True),
        card("Portugal tili", "Portugaliya mustamlakasi edi. Atrofdagilar ispancha gapiradi.", 177, "eng ko‘pishlatiladigan til — portugal", rule=True),
        card("Shaharlar", "San-Paulu va Rio. Kambag‘al mahalla — favela.", 176, "Braziliyada bunday shahar mavzelari", figs=["p176-san-paulu", "c-tort-shahar"], rule=True),
        card("Aholi", "Janubi-sharqiy sohil juda zich, Amazoniya bo‘sh.", 177, "aholi eng zich joylashgan hududlardan", fig="p177-braziliya-zichlik", rule=True),
        card("Xo‘jaligi", "Kofe, shakar sotishda birinchi. Shakarqamishdan mashina yoqilg‘isi oladi.", 177, "u shakar, kofe va tamaki eksporti", fig="p177-shakarqamish", rule=True),
    ],
    examples=[
        ex("O‘simlikdan yoqilg‘i", "Braziliya mashinalari nima bilan yuradi?", ["Shakarqamish eziladi.", "Sharbati achitiladi.", "Etanol chiqadi — u yonadi."], "Shakarqamish etanoli bilan", 177, "bioyoqilg‘i (etanol)dan foydalanib"),
        ex("Poytaxt nega ichkarida?", "Avval poytaxt Rio edi. Nega ichkariga ko‘chirildi?", ["Hamma sohilda edi.", "Ichkari bo‘sh edi.", "Yangi poytaxt odam va yo‘l olib keldi."], "Ichkarini rivojlantirish uchun", 176, "Brazilia shahri mamlakatning markaziy"),
    ],
    qs=[
        ch("Davlat tili?", ["Portugal", "Ispan", "Ingliz"], ["Portugaliya mustamlakasi edi."], 177, "eng ko‘pishlatiladigan til — portugal"),
        ch("Qaysi davlat bilan chegaradosh emas?", ["Chili", "Peru", "Argentina"], ["Yana Ekvador bilan ham."], 176, "Braziliya Chili va Ekvadordan tashqari"),
        ch("Eksportda birinchi mahsuloti?", ["Kofe", "Neft", "Bug‘doy"], ["Yana shakar."], 177, "u shakar, kofe va tamaki eksporti"),
        ch("Elektr ko‘proq nimadan?", ["Suvdan", "Ko‘mirdan", "Atomdan"], ["Itaypu — ulkan GES."], 177, "Itaypu va Tukurui jahondagi eng yirik"),
        num("211,8 mln aholining 87 foizi shaharda. Necha mln? (butun son)", "184", ["211,8 · 0,87 ≈ 184."], 176, "yuqori urbanizatsiyalashgan davlat", unit="mln", fig="c-tort-shahar"),
        ch("Amazoniya nega siyrak?", ["Qalin nam o‘rmon", "Cho‘l", "Muz"], ["Xaritada sariq rang."], 177, "aksincha, aholi juda siyrak joylashgan", fig="p177-braziliya-zichlik"),
    ])
sys.exit(finish())
