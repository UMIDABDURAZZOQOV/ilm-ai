import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8b/"
start("geo-uz-g8-p2", 1, "O‘zbekistonning o‘rni va tuzilishi", "grade8/g8p2-ch01-orni-va-tuzilishi.json", first=1)
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
dunyo = P("dunyo", 7, "r1")
maydon = P("maydon", 8, "r1")
tuz = P("tuzilish", 9, "r1")
temir = P("temiryollar", 11, "r1")
qoshni = ours("geografiya-8/m-uzb-qoshnilar.webp")
uzb = ours("geografiya-8/m-uzb.webp")

lesson("Iqtisodiy va ijtimoiy geografiya nima?",
    figures=[uzb],
    cards=[
        card("Nimani o‘rganadi?", "Tabiiy geografiya tog‘ va daryoni o‘rganadi. Bu fan esa odamlar, zavodlar, dalalar va yo‘llar qayerda va nega joylashganini o‘rganadi.", 4, "milliy iqtiso diyotini aholi va tabiiy sharoit", fig="m-uzb", rule=True),
        card("Joy nega muhim?", "Zavod o‘ylanmay qurilsa, odam ham, pul ham behuda sarflanadi.", 3, "mehnat va mablag‘ni behuda sarflashga", rule=True),
        card("Mehnat unumdorligi", "Bir ishchi qancha boylik yaratadi — shu unumdorlik. Yaxshi mashina va malaka uni oshiradi.", 3, "har bir ishlovchi hisobiga hosil qilingan", rule=True),
        card("Eng qulay joy", "Xomashyo, yoqilg‘i, energiya va ishchi yonma-yon bo‘lsa. Bunday joy kam uchraydi.", 3, "ishchilar o‘zaro yonma- yon joylashsa", rule=True),
        card("Raqamlar eskiradi", "Aholi va ishlab chiqarish har yili o‘zgaradi. Shuning uchun raqam yonida yiliga qarang.", 4, "daliliy ashyolar zamon bilan"),
    ],
    examples=[
        ex("Unumdorlikni hisoblang", "10 ishchi bir kunda 50 ta stol yasaydi. Bir ishchiga nechta?", ["50 : 10 = 5."], "5 ta stol", 3, "har bir ishlovchi hisobiga hosil qilingan"),
        ex("Zavodni qayerga quramiz?", "Pomidor sharbati zavodi. Dala yonigami yoki 300 km naridagi shahargami?", ["Pomidor tez eziladi.", "Uzoq tashish qimmat."], "Dala yoniga", 3, "Agar xomashyo, yoqilg‘i, energiya manbalari"),
    ],
    qs=[
        ch("Iqtisodiy va ijtimoiy geografiya nimani o‘rganadi?", ["Aholi va xo‘jalik joylashuvini", "Faqat tog‘larni", "Yulduzlarni"], ["Odam va xo‘jalik.", "Qayerda va nega?"], 3, "aholi faoliya tining hududiy"),
        num("20 ishchi 160 ta kursi yasadi. Bir ishchiga nechta to‘g‘ri keladi?", "8", ["160 : 20.", "8."], 3, "har bir ishlovchi hisobiga hosil qilingan", unit="ta", variant=True),
        ch("Mehnat unumdorligini nima oshiradi?", ["Yaxshi mashina va malaka", "Uzoq yo‘l", "Ko‘p chiqindi"], ["Mashina ishni tezlatadi.", "Malaka xatoni kamaytiradi."], 3, "mashinalar, malakali ishchilar, elektr"),
        ch("Zavod uchun eng qulay joy qaysi?", ["Xomashyo va energiya yaqin joy", "Hech narsa yo‘q cho‘l", "Eng baland cho‘qqi"], ["Tashish kamayadi.", "Xarajat ham kamayadi."], 3, "ishlab chiqarishda yuqori samaradorlik"),
        ch("Kitobdagi aholi soni nega bugungidan farq qiladi?", ["Raqam har yili o‘zgaradi", "Kitob noto‘g‘ri sanagan", "Aholi soni o‘zgarmaydi"], ["Odamlar tug‘iladi, ko‘chadi.", "Raqam eskiradi."], 4, "daliliy ashyolar zamon bilan"),
    ])

lesson("O‘zbekistonning geografik o‘rni",
    figures=[dunyo, qoshni],
    cards=[
        card("Geografik o‘rin", "Joyning Yer yuzidagi o‘rni. Uch xil: tabiiy, iqtisodiy, siyosiy.", 5, "Geografik o‘rin mohiyatan tabiiy geografik", fig="p007-dunyo", rule=True),
        card("Tabiiy o‘rni", "Okeandan uzoqmiz. Shuning uchun quyosh ko‘p, yomg‘ir kam. Paxta va uzumga yaxshi.", 5, "serquyosh va issiq kunlarning uzoq", fig="p007-dunyo", rule=True),
        card("Dengizgacha ikki davlat", "Dengizga chiqish uchun kamida ikki davlatdan o‘tamiz. Dunyoda bunday davlat ikkita: O‘zbekiston va Lixtenshteyn.", 6, "Ikkinchisi Lixtenshteyn davlatidir", fig="m-uzb-qoshnilar", rule=True),
        card("Buyuk Ipak yo‘li", "Savdo yo‘li bizdan o‘tgan paytda shaharlar boyigan. Savdo dengizga ko‘chgach, qulaylik yo‘qolgan.", 6, "Buyuk Ipak yo‘li", rule=True),
        card("O‘rin o‘zgaradi", "XIX asr oxirida temiryo‘l keldi. Endi Xitoy, Eron, Turkiyaga ham yo‘l bor. O‘rnimiz yaxshilandi.", 6, "quruqlik va havo yo‘llari ochilib", fig="m-uzb-qoshnilar", rule=True),
        card("Siyosiy o‘rni", "Tinch qo‘shni — katta boylik. O‘zbekiston 130 dan ortiq davlat bilan aloqa o‘rnatgan (2019).", 7, "u bilan 130 dan ortiq davlat", rule=True),
    ],
    examples=[
        ex("Qaysi o‘rin?", "«Shahar katta temiryo‘l yonida». Bu qaysi o‘rin?", ["Temiryo‘l — savdo va tashish.", "Demak, iqtisodga tegishli."], "Iqtisodiy geografik o‘rin", 5, "savdo yo‘llari, yirik sav do- sanoat"),
        ex("Dengizga yo‘l", "O‘zbekistondan janubga, Hind okeaniga yuk ketyapti. Qaysi davlatlardan o‘tadi?", ["Xaritaga qarang: Turkmaniston.", "Keyin Eron, u dengiz bo‘yida."], "Turkmaniston va Eron", 6, "ton bilan Eronni bog‘lovchi temiryo‘l", fig="p007-dunyo"),
    ],
    qs=[
        ch("Dengizga chiqish uchun kamida nechta davlatdan o‘tamiz?", ["Ikkita", "Bitta", "Hech qaysi"], ["Qo‘shnilarimizda ham okean yo‘q.", "Kamida ikkita."], 6, "dunyo okeaniga chiqish uchun kamida ikki", fig="p007-dunyo"),
        ch("O‘zbekistonga o‘xshab dengizdan ikki davlat ajratib turgan davlat?", ["Lixtenshteyn", "Shveysariya", "Mo‘g‘uliston"], ["U Yevropada, juda kichik.", "Lixtenshteyn."], 6, "Ikkinchisi Lixtenshteyn davlatidir"),
        ch("«Tog‘ etagida, daryo bo‘yida» — qaysi o‘rin?", ["Tabiiy", "Siyosiy", "Iqtisodiy"], ["Tog‘ va daryo — tabiat.", "Tabiiy."], 5, "okean, dengiz, daryo, tog‘, cho‘l"),
        ch("Ipak yo‘lining ahamiyati nega pasaydi?", ["Savdo dengizga ko‘chdi", "Ipak tugadi", "Tog‘lar ko‘tarildi"], ["Kema ko‘p yuk oladi.", "Savdo dengizga ko‘chdi."], 6, "savdo yo‘llari quruq likdan dengiz"),
        ch("Quyoshli kunlar ko‘pligi kimga yordam beradi?", ["Dehqon va astronomga", "Faqat dengizchiga", "Hech kimga"], ["Hosil pishadi.", "Osmon ochiq, yulduz ko‘rinadi."], 5, "Bulutsiz osmonimiz astronomik"),
        ch("Turkmaniston–Eron temiryo‘li bizga nega foydali?", ["Dengiz portiga olib chiqadi", "Tog‘ga olib chiqadi", "Foydasi yo‘q"], ["Eronda dengiz portlari bor.", "Yuk dengizga chiqadi."], 6, "undan O‘zbekiston tashqi", fig="p007-dunyo"),
    ])

lesson("O‘zbekistonning ma’muriy tuzilishi",
    figures=[maydon, tuz, uzb],
    cards=[
        card("Maydoni", "448,9 ming km². Bu Germaniya, Yaponiya, Italiyadan katta.", 8, "hududi 448,9 ming kv.km", fig="p008-maydon", rule=True),
        card("Birinchi pog‘ona", "Qoraqalpog‘iston Respublikasi, 12 viloyat va Toshkent shahri. Jami 14 ta.", 8, "12 ta viloyat va Toshkent shahri", fig="p009-tuzilish", rule=True),
        card("Ichida nima bor?", "Viloyat → tuman va shahar → shaharcha va qishloq.", 8, "3 pog‘onadan tashkil", fig="p009-tuzilish", rule=True),
        card("Kim o‘zgartiradi?", "Viloyat va tuman chegarasini Oliy Majlis o‘zgartiradi. Qoraqalpog‘istonniki faqat uning roziligi bilan.", 9, "chegarasi faqat uning roziligi bilan", rule=True),
        card("Shahar toifalari", "Toshkent respublikaga, yiriklari viloyatga, kichiklari tumanga bo‘ysunadi.", 10, "poytaxti – Toshkent shahri", rule=True),
        card("Necha kishi kerak?", "Viloyatga bo‘ysunuvchi shahar — kamida 30 ming, tuman shahri — 7 ming, shaharcha — 2 ming kishi.", 10, "kamida 30 ming aholisi", rule=True),
    ],
    examples=[
        ex("Sanab chiqamiz", "Birinchi pog‘onada nechta birlik bor?", ["1 respublika.", "12 viloyat.", "1 shahar — Toshkent.", "1 + 12 + 1 = 14."], "14 ta", 8, "12 ta viloyat va Toshkent shahri", fig="m-uzb"),
        ex("Shaharmi, shaharcha?", "Posyolkada 3 ming kishi yashaydi, zavod bor. Qaysi toifaga mos?", ["Shaharga 7 ming kerak — yetmaydi.", "Shaharchaga 2 ming yetadi."], "Shaharcha", 10, "kamida 2 ming aholisi"),
    ],
    qs=[
        ch("O‘zbekistonda nechta viloyat bor?", ["12", "14", "10"], ["Respublika va Toshkent shahri alohida.", "Viloyat 12 ta."], 8, "12 ta viloyat va Toshkent shahri", fig="m-uzb"),
        ch("O‘zbekiston qaysi davlatdan katta?", ["Germaniyadan", "Qozog‘istondan", "Xitoydan"], ["448,9 ming va 357 ming km².", "Germaniyadan."], 8, "Yaponiya, Germaniya, Buyuk Britaniya", fig="p008-maydon"),
        ch("Respublikaga bevosita bo‘ysunadigan yagona shahar?", ["Toshkent", "Samarqand", "Nukus"], ["U poytaxt.", "Toshkent."], 10, "sunuvidagi yagona shahar hisoblanadi"),
        ch("Qoraqalpog‘iston chegarasi qanday o‘zgaradi?", ["Faqat uning roziligi bilan", "Hokim xohlasa", "O‘z-o‘zidan"], ["U — respublika.", "Rozilik shart."], 9, "chegarasi faqat uning roziligi bilan"),
        ch("Posyolkada 8 ming kishi, zavod bor. U nima bo‘la oladi?", ["Tumanga bo‘ysunuvchi shahar", "Viloyat", "Viloyatga bo‘ysunuvchi shahar"], ["7 mingdan ko‘p, 30 mingdan kam.", "Tuman shahri."], 10, "da 7 ming aholisi bo‘lgan"),
        num("Viloyatlar, Qoraqalpog‘iston va Toshkent shahri jami nechta?", "14", ["12 + 1 + 1.", "14."], 8, "12 ta viloyat va Toshkent shahri", unit="ta", fig="p009-tuzilish"),
    ])

lesson("Ijtimoiy-iqtisodiy xaritalar",
    figures=[temir, ours("geografiya-8/m-uzb-qazilma.webp")],
    cards=[
        card("Bu qanday xarita?", "Unda tog‘ emas, zavod, ekin, yo‘l, shahar va odamlar ko‘rsatiladi.", 11, "sanoat markazlari, qishloq xo‘jaligi va aloqa", fig="p011-temiryollar", rule=True),
        card("Nuqta va belgi", "Nuqta — shahar yoki kon turgan joy.", 11, "nuqtalar, kartodiagramma, kartogramma", fig="m-uzb-qazilma", rule=True),
        card("Kartogramma va kartodiagramma", "Kartogramma: viloyat rangi — zichlik yoki foiz. Kartodiagramma: viloyat ustidagi ustun yoki doira — miqdor.", 11, "nuqtalar, kartodiagramma, kartogramma", fig="p011-temiryollar", rule=True),
        card("Mavzulari", "Sanoat, qishloq xo‘jaligi, aholi, transport, xizmatlar.", 11, "tarixiy, aholi, xo‘jalik va uning"),
        card("Elektron xarita", "Telefondagi xarita joyni topadi va eng qisqa yo‘lni ko‘rsatadi.", 12, "eng qisqa yo‘llarni aniqlash", rule=True),
    ],
    examples=[
        ex("Xaritani o‘qiymiz", "Temiryo‘l xaritasida Qoraqalpog‘iston sariq rangda. Yo‘l zichmi?", ["Rang izohiga qaraymiz.", "Sariq — eng kam zichlik: 50 dan kam."], "Yo‘q, zichligi past", 11, "uzunligi va zichligi", fig="p011-temiryollar"),
        ex("Qaysi xarita kerak?", "Qaysi viloyatda odam zich yashashini bilmoqchimiz.", ["Mavzu — aholi.", "Zichlik rang bilan beriladi."], "Aholi zichligi kartogrammasi", 12, "lashuvi, zichligi, aholining jins"),
    ],
    qs=[
        ch("Viloyat rangi zichlikni bildirsa, bu nima?", ["Kartogramma", "Nuqta usuli", "Fotosurat"], ["Rang — ko‘rsatkich.", "Kartogramma."], 11, "nuqtalar, kartodiagramma, kartogramma", fig="p011-temiryollar"),
        ch("Viloyat ustiga ustun yoki doira chizilsa-chi?", ["Kartodiagramma", "Kartogramma", "Relyef xaritasi"], ["Diagramma xarita ustida.", "Kartodiagramma."], 11, "nuqtalar, kartodiagramma, kartogramma"),
        ch("Qaysi biri iqtisodiy xarita?", ["Sanoat xaritasi", "Tuproq xaritasi", "Iqlim xaritasi"], ["Zavodlarni ko‘rsatadi.", "Sanoat."], 11, "guruhlaridan biri bu sanoat"),
        ch("Paxta hosili qaysi xaritada?", ["Qishloq xo‘jaligi", "Transport", "Aholi"], ["Paxta — ekin.", "Qishloq xo‘jaligi."], 12, "ekilgan yerlarning maydoni, ekinlarning"),
        ch("Elektron xaritaning qulayligi?", ["Eng qisqa yo‘lni topadi", "Faqat rangi chiroyli", "Yangilanmaydi"], ["Joyimizni biladi.", "Yo‘l ko‘rsatadi."], 12, "eng qisqa yo‘llarni aniqlash"),
    ])
sys.exit(finish())
