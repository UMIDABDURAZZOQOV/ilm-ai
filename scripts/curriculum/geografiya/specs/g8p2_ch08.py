import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8b/"
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
start("geo-uz-g8-p2", 8, "Mirzacho‘l va Farg‘ona rayonlari", "grade8/g8p2-ch08-mirzachol-fargona.json", first=44)
mz = P("mirzachol-rayoni", 121, "334,84,434,227")
qov = P("qovun", 122, "54,187,185,343")
sir = P("sirdaryo", 123, "37,305,433,551")
sirs = P("sirdaryo-salmogi", 124, "54,42,189,252")
jiz = P("jizzax", 125, "38,225,432,545")
zom = P("zomin", 126, "54,42,450,215")
fr = P("fargona-rayoni", 128, "53,78,158,217")
bog = P("andijon-boglari", 129, "272,43,433,146")
ans = P("andijon-salmogi", 131, "302,42,434,248")
an = P("andijon", 131, "37,308.5,433,549")
asa = P("asaka", 132, "54,42,452,122")
fv = P("fargona", 133, "36,42,434,313")
fvs = P("fargona-salmogi", 134, "54,42,189,252")
nms = P("namangan-salmogi", 136, "55,310,190,519")
nm = P("namangan", 137, "38,43,432,343")

lesson("Mirzacho‘l iqtisodiy rayoni",
    figures=[mz, qov],
    cards=[
        card("Tarkibi", "Sirdaryo va Jizzax viloyatlari.", 121, "rayoni Sirdaryo bilan Jizzax", fig="p121-mirzachol-rayoni", rule=True),
        card("Yo‘l ustida", "Toshkent va Zarafshon orasida. Asosiy yo‘l va temiryo‘llar shu yerdan o‘tadi.", 121, "shon iqtisodiy rayonlari bilan chegaradosh", fig="p121-mirzachol-rayoni", rule=True),
        card("Cho‘l edi", "1950–60-yillarda o‘zlashtirildi. Bir yo‘la kanal, yo‘l, elektr va uylar qurildi.", 121, "Mirzacho‘lning o‘zlashtirilishi", rule=True),
        card("Aholisi oz", "Odamlar boshqa joylardan ko‘chib kelgan. Aholi soni bo‘yicha oxirgi o‘rin.", 121, "boshqa joylardan reja asosida", rule=True),
        card("Paxta va qovun", "Yurtimiz paxtasining 1/4 qismi. Mirzacho‘l qovuni chet elda ham mashhur.", 122, "yalpi hosilining 1/4", fig="p122-qovun", rule=True),
        card("Elektr", "Sirdaryo IES boshqa rayonlarga ham elektr beradi.", 122, "Sirdaryo IESning elektr quvvati", rule=True),
    ],
    examples=[
        ex("Nega qovun shirin?", "Mirzacho‘lda yoz uzun, issiq va quruq. Bu qovunga qanday ta’sir qiladi?", ["Quyosh ko‘p — shakar ko‘p.", "Havo quruq — kasallik kam."], "Qovun shirin bo‘ladi", 122, "cho‘l qovunlari", fig="p122-qovun"),
        ex("Temiryo‘l uchburchagi", "Uchta uch: Jizzax, Sirdaryo, Xovos. Bu nimaga qulay?", ["Har uchdan yo‘l boshqa viloyatga ketadi.", "Poyezd istalgan tomonga buriladi."], "Yuk tez taqsimlanadi", 122, "uchburchak shaklida qurilgan"),
    ],
    qs=[
        ch("Mirzacho‘l rayoniga qaysi viloyatlar kiradi?", ["Sirdaryo va Jizzax", "Navoiy va Buxoro", "Andijon va Namangan"], ["Xaritaga qarang.", "Sirdaryo, Jizzax."], 121, "rayoni Sirdaryo bilan Jizzax", fig="p121-mirzachol-rayoni"),
        ch("Aholi punktlari nega yo‘l yoqasida?", ["Hudud yangi o‘zlashtirilgan", "Tog‘ ko‘p", "Dengiz yaqin"], ["Avval yo‘l qurilgan.", "Keyin odamlar kelgan."], 121, "asosan, katta yo‘l yoqalarida"),
        ch("Mevali daraxtga nima zarar qiladi?", ["Shimoldan keladigan sovuq havo", "Dengiz shamoli", "Vulqon"], ["Arktika havosi to‘siqsiz kiradi.", "Daraxt muzlaydi."], 121, "sovuq Arktika havosi shimoldan"),
        num("Paxtaning 1/4 qismi shu yerda. Mamlakat 3 200 ming tonna yig‘sa, bu yerda necha ming tonna?", "800", ["3 200 : 4.", "800."], 122, "yalpi hosilining 1/4", unit="ming t", variant=True),
        ch("Sirdaryo IES nima beradi?", ["Elektr", "Paxta", "Po‘lat"], ["IES — issiqlik elektr stansiyasi.", "Elektr."], 122, "Sirdaryo IESning elektr quvvati"),
    ])

lesson("Sirdaryo viloyati",
    figures=[sir, sirs],
    cards=[
        card("Markazi — Guliston", "Kichik viloyat. Aholining 2,5 foizi yashaydi.", 123, "Sirdaryo viloyatida mamlakat", fig="p123-sirdaryo", rule=True),
        card("Yer sho‘rlanadi", "Yerosti suvi yaqin. Zovur qaziladi va yer yuviladi.", 123, "yerosti suvlarini zovurlar", rule=True),
        card("Asosiysi — dala", "Paxta, don, poliz. Paxta maydonida 9,6 foiz ulush.", 124, "xo‘jalik negizini qishloq", fig="p124-sirdaryo-salmogi", rule=True),
        card("Shirin", "Bu yerda Sirdaryo IES bor.", 124, "Shirin shahridagi Sirdaryo IES", fig="p123-sirdaryo", rule=True),
        card("Yangiyer", "1957-yilda qurilgan. Quvur va beton buyumlar chiqaradi.", 124, "1957-yilda bunyod bo‘lgan", rule=True),
    ],
    examples=[
        ex("Paxtaga ixtisoslashganmi?", "Paxta maydonida 9,6, aholida 2,5 foiz.", ["K = 9,6 : 2,5 = 3,84.", "Birdan ancha katta."], "Ha, juda ham", 124, "viloyatining salmog‘i", fig="p124-sirdaryo-salmogi"),
        ex("Zovur nega kerak?", "Yerosti suvi yuzaga chiqsa, bug‘lanadi. Tuz-chi?", ["Suv ketadi, tuz qoladi.", "Zovur sho‘r suvni olib ketadi."], "Yer sho‘rlanmaydi", 123, "yerosti suvlarini zovurlar"),
    ],
    qs=[
        ch("Viloyat markazi?", ["Guliston", "Yangiyer", "Shirin", "Xovos"], ["Xaritada eng katta yozuv.", "Guliston."], 124, "viloyatning ma‘muriy markazi", fig="p123-sirdaryo"),
        ch("IES qaysi shaharda?", ["Shirin", "Boyovut", "Baxt"], ["Xaritada pastda, o‘ngda.", "Shirin."], 124, "Shirin shahridagi Sirdaryo IES", fig="p123-sirdaryo"),
        ch("Sho‘r yerni qanday tozalaydi?", ["Suv bilan yuvib, zovurdan chiqarib", "O‘t yoqib", "Qum sepib"], ["Tuz suvda eriydi.", "Zovur olib ketadi."], 123, "yerosti suvlarini zovurlar"),
        num("Hududda ulushi 3,1, paxta maydonida 9,6 foiz. Farqi necha foiz?", "6.5", ["9,6 − 3,1.", "6,5."], 124, "viloyatining salmog‘i", unit="%", fig="p124-sirdaryo-salmogi"),
        ch("Viloyat xo‘jaligining asosi?", ["Qishloq xo‘jaligi", "Turizm", "Baliqchilik"], ["Yer tekis va keng.", "Paxta, don."], 124, "xo‘jalik negizini qishloq"),
    ])

lesson("Jizzax viloyati",
    figures=[jiz, zom],
    cards=[
        card("O‘rni", "Shimoli — tekislik va cho‘l, janubi — tog‘. Suv Sangzor daryosidan.", 125, "hududi Sangzor daryosi hamda", fig="p125-jizzax", rule=True),
        card("Zomin", "Tog‘-o‘rmon qo‘riqxonasi, milliy bog‘ va sanatoriy.", 126, "Zomin milliy tabiiy parki", fig="p126-zomin", rule=True),
        card("Boyliklari", "Uchquloch — polimetall, Marjonbuloq — oltin, Qo‘ytosh — volfram.", 126, "Uchquloch konidan polimetall", fig="p125-jizzax", rule=True),
        card("G‘alla", "Don maydoni bo‘yicha oldingi o‘rinlarda. Ko‘pi lalmi yer.", 127, "G‘alla maydonining kattaligi", fig="p125-jizzax", rule=True),
        card("Jizzax shahri", "Sangzor bo‘yida. Toshkent–Samarqand yo‘li yonidan o‘tadi.", 127, "Jizzax shahri viloyatning", rule=True),
    ],
    examples=[
        ex("Zichlikni toping", "2017-yilda 1 325 ming kishi, maydoni 21,2 ming kv. km.", ["1 325 : 21,2 = 62,5."], "Bir kv. km da 62–63 kishi", 171, "asosiy ijtimoiy ko‘rsatkichlar"),
        ex("Nega shimolga suv oson boradi?", "Yer janubdan shimolga qarab pasayadi.", ["Suv pastga oqadi.", "Nasos kerak emas."], "Sug‘orish arzon", 125, "shimol tomonga nishab"),
    ],
    qs=[
        ch("Zomin nima bilan mashhur?", ["Milliy bog‘ va sanatoriy", "Neft koni", "Dengiz porti"], ["Rasmda tog‘ va archazor.", "Dam olish joyi."], 126, "Zomin milliy tabiiy parki", fig="p126-zomin"),
        ch("Marjonbuloqdan nima qazib olinadi?", ["Oltin", "Ko‘mir", "Gaz", "Tuz"], ["Xaritada Marjonbuloqni toping.", "Oltin."], 126, "Marjonbuloq konidan oltin"),
        ch("Jizzax shahri qaysi daryo bo‘yida?", ["Sangzor", "Zarafshon", "Amudaryo"], ["U tog‘dan oqib keladi.", "Sangzor."], 127, "Sangzor daryosi bo‘yida"),
        num("Ekishga yaroqli 1,2 mln gektarning 1/3 qismi ishlatiladi. Necha ming gektar?", "400", ["1 200 : 3.", "400."], 127, "1,2 mln gektar", unit="ming ga"),
        ch("Lalmi don asosan qayerda ekiladi?", ["Tog‘ oldida", "Shahar ichida", "Ko‘lda"], ["Tog‘ yaqinida yomg‘ir ko‘proq.", "Sug‘ormasdan o‘sadi."], 127, "g‘allakorlik ham katta", fig="p125-jizzax"),
    ])

lesson("Farg‘ona iqtisodiy rayoni",
    figures=[fr, bog],
    cards=[
        card("Tarkibi", "Andijon, Namangan, Farg‘ona viloyatlari.", 128, "jihatdan Andijon, Namangan va", fig="p128-fargona-rayoni", rule=True),
        card("Yer oz, odam ko‘p", "Maydoni 4 foiz, aholisi deyarli 1/3 qism.", 128, "hududining 4 foizidan sal", rule=True),
        card("Tog‘ o‘ragan vodiy", "Qazilmalar tog‘da. O‘rtasidan Sirdaryo oqadi.", 128, "hamma tomondan tog‘lar bilan", rule=True),
        card("Dalasi", "Paxtaning 25, pillaning 45 foizi. Adirda bog‘lar.", 129, "pillaning 45 foiziga", fig="p129-andijon-boglari", rule=True),
        card("Sanoati", "Avtomobil, neftni qayta ishlash, sement, mato.", 129, "Asaka, Qo‘qon, Namangan, Farg‘ona", rule=True),
        card("Yo‘llar", "Temiryo‘l vodiyni halqa qilib aylanadi. Toshkentga Qamchiq orqali chiqiladi.", 129, "vodiy bo‘ylab halqa shaklida", rule=True),
    ],
    examples=[
        ex("Ish yetmasa-chi?", "Aholi tez ko‘payadi, yangi yer yo‘q. Qanday korxona ochish kerak?", ["Ko‘p qo‘l mehnati kerak bo‘lsin.", "Tikuvchilik, konserva, xizmatlar."], "Ko‘p ishchi oladigan korxona", 128, "ishchi kuchi ortiqchaligi"),
        ex("Elektr qayerdan?", "Rayonning o‘zida elektr yetmasdi. Qanday yechildi?", ["To‘raqo‘rg‘onda 900 MW li IES qurildi.", "Kitobda reja edi, endi ishlayapti."], "Yangi stansiya", 129, "bo‘lgan To‘raqo‘rg‘on"),
    ],
    qs=[
        ch("Eng zich joylashgan rayon?", ["Farg‘ona", "Quyi Amudaryo", "Zarafshon"], ["Yer oz, odam ko‘p.", "Farg‘ona."], 128, "Rayon aholisining soni, zichligi"),
        ch("Vodiy pillaning qancha qismini beradi?", ["45 foizini", "5 foizini", "90 foizini"], ["Tut daraxti ko‘p.", "45 foiz."], 129, "pillaning 45 foiziga"),
        ch("Vodiyni Toshkent bilan nima bog‘laydi?", ["Qamchiq dovoni", "Amudaryo", "Ustyurt"], ["Yo‘l Qurama tog‘idan o‘tadi.", "Qamchiq."], 129, "Qamchiq dovoni orqali"),
        ch("Bog‘lar nega adirda?", ["Tekis yer paxta va donga band", "Adirda suv ko‘p", "Adir issiqroq"], ["Yer tejaladi.", "Daraxt qiyalikda ham o‘sadi."], 129, "Tog‘ oralari va yonba", fig="p129-andijon-boglari"),
        num("Vodiyda 9,3 mln kishi, maydoni 18,3 ming kv. km. Zichlik? (butun songacha)", "508", ["9 300 : 18,3.", "≈ 508."], 171, "asosiy ijtimoiy ko‘rsatkichlar", unit="kishi/kv. km"),
    ])

lesson("Andijon viloyati",
    figures=[an, ans, asa],
    cards=[
        card("Eng sharqda", "Eng kichik va eng zich viloyat. G‘arbi tekis, sharqi adir.", 130, "eng sharqiy viloyatidir", fig="p131-andijon", rule=True),
        card("Asaka", "Yurtimiz avtomobil poytaxti. Chevrolet mashinalari shu yerda yig‘iladi.", 132, "Asaka mamlakatning avtomobilsozlik", fig="p132-asaka", rule=True),
        card("Neft", "Ilk neft olingan joylardan. Xo‘jaobodda katta yerosti gaz ombori bor.", 131, "mamlakatda ilk neft olingan", fig="p131-andijon", rule=True),
        card("Dala", "Bo‘sh yer deyarli yo‘q. Hosilni gektardan ko‘proq olib oshiradi.", 130, "faqat hosildorlikni", fig="p131-andijon-salmogi", rule=True),
        card("Andijon shahri", "Bobur tug‘ilgan shahar. Bugun trikotaj, mashinasozlik, universitet.", 132, "davrida ham Andijon", rule=True),
    ],
    examples=[
        ex("Zichlik", "2017-yilda 3 012 ming kishi, maydoni 4,2 ming kv. km.", ["3 012 : 4,2 ≈ 717."], "717 kishi — eng zich viloyat", 171, "asosiy ijtimoiy ko‘rsatkichlar"),
        ex("Yer ko‘paymasa-chi?", "100 gektardan 30 sentnerdan olinardi. Endi 40 sentnerdan. Qancha qo‘shildi?", ["100 · 30 = 3 000.", "100 · 40 = 4 000.", "Farqi 1 000."], "1 000 sentner", 130, "faqat hosildorlikni"),
    ],
    qs=[
        ch("Avtomobil zavodi qayerda?", ["Asaka", "Xonobod", "Marhamat"], ["Rasmda uning mashinalari.", "Asaka."], 132, "Asaka mamlakatning avtomobilsozlik", fig="p132-asaka"),
        ch("Andijon qaysi tomonda?", ["Eng sharqda", "Eng janubda", "Eng g‘arbda"], ["Quyosh avval shu yerda chiqadi.", "Sharqda."], 130, "eng sharqiy viloyatidir"),
        ch("Yerosti gaz ombori qayerda?", ["Xo‘jaobodda", "Muborakda", "Nukusda"], ["U qishga gaz saqlaydi.", "Xo‘jaobod."], 131, "obodda mamlakatimizdagi eng yirik", fig="p131-andijon"),
        num("Aholida ulushi 9,2, hududda 1,0 foiz. Necha marta katta?", "9.2", ["9,2 : 1,0.", "9,2."], 131, "viloyatining salmog‘i", unit="marta", fig="p131-andijon-salmogi"),
        ch("Paxta hosili qanday oshiriladi?", ["Hosildorlik bilan", "Yangi yer ochib", "Cho‘lga ko‘chib"], ["Bo‘sh yer qolmagan.", "Bir gektardan ko‘proq olinadi."], 130, "faqat hosildorlikni"),
    ])

lesson("Farg‘ona viloyati",
    figures=[fv, fvs],
    cards=[
        card("O‘rni", "Vodiyning janubi. So‘x, Isfara, Shohimardon soylari suv beradi.", 132, "Isfayram, Shohimardon", fig="p133-fargona", rule=True),
        card("Farg‘ona shahri", "Neftni qayta ishlash va kimyo markazi.", 134, "Neftni qayta ishlaydigan 2 ta", fig="p133-fargona", rule=True),
        card("Marg‘ilon", "Atlas va shoyi shahri.", 134, "shoyi (atlas) ishlab chiqarishning", rule=True),
        card("Qo‘qon", "Yo‘llar tutashgan shahar. Avval xonlik poytaxti bo‘lgan.", 135, "Qo‘qon xonligi poytaxti", rule=True),
        card("Quvasoy va Rishton", "Quvasoy — sement va chinni. Rishton — kulolchilik.", 135, "kulolchilik buyumlari ishlab", fig="p133-fargona", rule=True),
        card("Bog‘lari", "Quva anori va anjiri mashhur.", 133, "Viloyat anori va anjiri", rule=True),
    ],
    examples=[
        ex("Nega sement Quvasoyda?", "Yonida ohak, mergel, gips va gil bor.", ["Sement shulardan qilinadi.", "Og‘ir toshni uzoqqa tashish qimmat."], "Xomashyo yonida", 135, "ohak, mergel, gips va gil"),
        ex("Ulushni solishtiring", "Aholida 11,1 foiz, sanoatda 6,5 foiz.", ["K = 6,5 : 11,1 ≈ 0,59.", "Birdan kichik."], "Odam boshiga sanoat hali kam", 134, "viloyatining salmog‘i", fig="p134-fargona-salmogi"),
    ],
    qs=[
        ch("Atlas qaysi shaharda to‘qiladi?", ["Marg‘ilon", "Quvasoy", "Oltiariq"], ["Ipak shahri.", "Marg‘ilon."], 134, "shoyi (atlas) ishlab chiqarishning"),
        ch("Kulolchilik markazi?", ["Rishton", "Farg‘ona", "Yaypan"], ["Ko‘k sopol idishlar.", "Rishton."], 135, "kulolchilik buyumlari ishlab"),
        ch("Neftni qayta ishlash zavodlari qayerda?", ["Farg‘ona va Oltiariqda", "Qo‘qon va Rishtonda", "Quva va Beshariqda"], ["Ikki zavod bor.", "Farg‘ona, Oltiariq."], 134, "Neftni qayta ishlaydigan 2 ta"),
        ch("Sement zavodi qaysi shaharda?", ["Quvasoy", "Marg‘ilon", "Qo‘qon"], ["Ohaktosh yonida.", "Quvasoy."], 135, "ohak, mergel, gips va gil", fig="p133-fargona"),
        num("Aholisi 3 620 ming, maydoni 6,7 ming kv. km. Zichlik? (butun songacha)", "540", ["3 620 : 6,7.", "≈ 540."], 171, "asosiy ijtimoiy ko‘rsatkichlar", unit="kishi/kv. km"),
    ])

lesson("Namangan viloyati",
    figures=[nm, nms],
    cards=[
        card("O‘rni", "Vodiyning shimoli. Sharqi yumshoq iqlimli, g‘arbi quruq.", 135, "iqtisodiy rayonning shimoliy qismidadir", fig="p137-namangan", rule=True),
        card("Kanallar", "Shimoliy Farg‘ona, Chust va boshqa kanallar yerga suv beradi.", 136, "sug‘orish inshootlari", rule=True),
        card("Sanoati", "Yengil sanoat asosiy: shoyi, gazlama, tikuvchilik.", 136, "yengil va oziq-ovqat korxonalari", fig="p136-namangan-salmogi", rule=True),
        card("Namangan — gullar shahri", "Ko‘chalari markazdan nur kabi taraladi.", 136, "gullar shahri", rule=True),
        card("Chust, Pop, Uchqo‘rg‘on", "Chust — pichoq va do‘ppi. Pop — rezina. Uchqo‘rg‘on — GES.", 137, "chilik bilan mashhur", fig="p137-namangan", rule=True),
    ],
    examples=[
        ex("Yozda mol qayerda?", "Vodiyda yaylov yetmaydi. Mol qayerga haydaladi?", ["Yozda tog‘da o‘t ko‘p.", "Kuzda qaytariladi."], "Tog‘ yaylovlariga", 136, "yozda tog‘ yaylovlariga", fig="p137-namangan"),
        ex("Chust va Pop", "Ikkalasini xaritadan toping. Nima farqi bor?", ["Chust — hunarmandchilik va tikuvchilik.", "Pop — rezina zavodi, temiryo‘l."], "Hunar va zavod", 137, "Popda texnik rezina", fig="p137-namangan"),
    ],
    qs=[
        ch("Qaysi shahar «gullar shahri»?", ["Namangan", "Andijon", "Qo‘qon"], ["Har yili gullar bayrami.", "Namangan."], 136, "gullar shahri"),
        ch("Pichoqlari bilan mashhur joy?", ["Chust", "Uychi", "Kosonsoy"], ["Hunarmandlar shahri.", "Chust."], 137, "chilik bilan mashhur"),
        ch("Uchqo‘rg‘onda qaysi daryoda GES bor?", ["Norin", "Zarafshon", "So‘x"], ["Norin Sirdaryoni hosil qiladi.", "Norin."], 137, "Norin daryosiga"),
        num("Aholisi 2 700 ming, maydoni 7,4 ming kv. km. Zichlik? (butun songacha)", "365", ["2 700 : 7,4.", "≈ 365."], 171, "asosiy ijtimoiy ko‘rsatkichlar", unit="kishi/kv. km"),
        ch("Viloyatda qaysi sanoat asosiy?", ["Yengil sanoat", "Ko‘mir sanoati", "Gaz sanoati"], ["Paxta va ipak yaqin.", "Mato, kiyim."], 136, "yengil va oziq-ovqat korxonalari"),
    ])
sys.exit(finish())
