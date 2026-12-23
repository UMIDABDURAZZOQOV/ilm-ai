import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-9/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)

start("geo-uz-g9-p1", 1, "O‘zbekistonning geografik o‘rni", "grade9/g9p1-ch01-geografik-orni.json", first=1)
fan = P("fan-tarmoqlari", 8, "95,65,515,332")
yop = P("yopiq-davlatlar", 12, "69,55,540,342")
hud = P("hudud", 14, "74,399,242,674")
tuz = P("mamuriy-tuzilish", 15, "45,68,535,312")
sm = P("siyosiy-xarita", 15, "50,376,528,684", ["366,402,512,438"])
qosh = ours("geografiya-8/m-uzb-qoshnilar.webp")
uz = ours("geografiya-8/m-uzb.webp")
yo = ours("geografiya-8b/p011-temiryollar.webp")
lom = P("lomonosov", 9, "65,64,184,181"); bar = P("baranskiy", 9, "397,180,516,298"); jon = P("jonston", 9, "65,298,184,416")
akr = P("akramov", 9, "394,450,515,572"); sol = P("soliyev", 9, "64,571,183,689"); qay = P("qayumov", 10, "72,64,190,182")

lesson("Ijtimoiy-iqtisodiy geografiya nimani o‘rganadi?",
    figures=[fan],
    cards=[
        card("Savol: nega aynan shu yerda?", "Maktab, zavod, bozor nega shu joyda? Bu fan shunga javob beradi.", 7, "joylashtirish zaruriyatini keltirib", rule=True),
        card("Tabiiy geografiyadan farqi", "Tabiiy geografiya — tog‘, daryo, iqlim. Bu fan — odam va xo‘jalik.", 7, "faoliyati bilan geografik muhit", rule=True),
        card("Iqtisodiy qismi", "Sanoat, qishloq xo‘jaligi, transport.", 8, "dastlab iqtisodiy geografiya sifatida shakllangan", fig="p008-fan-tarmoqlari", rule=True),
        card("Ijtimoiy qismi", "Aholi, xizmat ko‘rsatish, dam olish va turizm.", 8, "ijtimoiylashuvga olib keldi", fig="p008-fan-tarmoqlari", rule=True),
        card("Hayotda kerakmi?", "Ha. Yangi yo‘l, bekat yoki do‘kon joyini tanlashda ishlatiladi.", 7, "shaharlarda transport yo‘nalishlarini belgilash", rule=True),
    ],
    examples=[
        ex("Do‘kon qayerda ochiladi?", "Ikki joy bor: katta mahalla yonida yoki chekka yo‘lda. Qaysi biri yaxshi?", ["Xaridor kim? Mahalla odamlari.", "Odam ko‘p joyda savdo ham ko‘p."], "Katta mahalla yonida", 7, "yangi sanoat korxo"),
        ex("Qaysi tarmoq?", "Olim shahar avtobuslarini o‘rganyapti. Bu qaysi tarmoq?", ["Avtobus — transport.", "Transport iqtisodiy geografiyaga kiradi."], "Transport geografiyasi", 8, "dastlab iqtisodiy geografiya sifatida shakllangan", fig="p008-fan-tarmoqlari"),
    ],
    qs=[
        ch("Bu fan nimani o‘rganadi?", ["Aholi va xo‘jalikning joylashuvini", "Tog‘ jinslarining tarkibini", "Yulduzlar harakatini"], ["Odam va uning ishi.", "Qayerda va nega?"], 7, "aholisi, uning xo‘jalik faoliyati"),
        ch("Qaysi biri iqtisodiy geografiyaga kiradi?", ["Sanoat geografiyasi", "Aholi geografiyasi", "Turizm geografiyasi"], ["Sxemaning chap tomoniga qarang.", "Sanoat."], 8, "dastlab iqtisodiy geografiya sifatida shakllangan", fig="p008-fan-tarmoqlari"),
        ch("Shifoxonalar joylashuvini kim o‘rganadi?", ["Ijtimoiy geografiya", "Iqlimshunoslik", "Geologiya"], ["Shifoxona — xizmat.", "Xizmat ijtimoiy qismda."], 8, "ijtimoiylashuvga olib keldi", fig="p008-fan-tarmoqlari"),
        ch("Qadimda odamlar avval qanday joyni tanlagan?", ["Dehqonchilik va ovga qulay joyni", "Zavodga yaqin joyni", "Eng baland tog‘ cho‘qqisini"], ["Avval ovqat topish kerak.", "Unumdor yer va ov joyi."], 7, "chorvachilik va ovchilik uchun qulay hududlar"),
        ch("Shaharga yangi bekat kerak. Avval nimani bilish lozim?", ["Odamlar qayerda ko‘p yashashini", "Ob-havo qanday bo‘lishini", "Bekatning rangini"], ["Bekat odamlar uchun.", "Aholi ko‘p joyga qo‘yiladi."], 7, "shaharlarda transport yo‘nalishlarini belgilash"),
    ])

lesson("O‘zbekistonning geografik o‘rni",
    figures=[yop, qosh, yo],
    cards=[
        card("Geografik o‘rin nima?", "Joyning boshqa joylarga nisbatan turishi. U uch xil: tabiiy, iqtisodiy, siyosiy.", 11, "geografik obyektlarga nisbatan joylashuvi", rule=True),
        card("Tabiiy o‘rni", "Yevrosiyo markazida, okeandan uzoqda. Shuning uchun yozi issiq, qishi sovuq.", 11, "dengiz va okeanlardan uzoqda", rule=True),
        card("Ikki karra yopiq", "Dunyoda 44 davlatning dengizi yo‘q. Dengizgacha kamida 2 davlatni kesib o‘tadigani — faqat O‘zbekiston va Lixtenshteyn.", 12, "ega bo‘lmagan 44 ta mustaqil davlatdan", fig="p012-yopiq-davlatlar", rule=True),
        card("Iqtisodiy o‘rni", "Dengiz yo‘q, lekin Osiyo va Yevropa yo‘llari biz orqali o‘tadi.", 12, "markaziy iqtisodiy geografik o‘ringa", fig="p011-temiryollar", rule=True),
        card("Siyosiy o‘rni", "5 qo‘shni: Qozog‘iston, Qirg‘iziston, Tojikiston, Turkmaniston, Afg‘oniston.", 12, "janubda Afg‘oniston bilan chegaradosh", fig="m-uzb-qoshnilar", rule=True),
        card("Tashkilotlar", "MDH, SHHT va TDT a’zosi. 160 dan ortiq davlat bilan aloqa bor.", 12, "160 dan ortiq davlatlar bilan", rule=True),
    ],
    examples=[
        ex("Yopiqmi, ikki karra yopiqmi?", "Mongoliyaning qo‘shnilari — Rossiya va Xitoy. Ikkalasining dengizi bor. Mongoliya qanday davlat?", ["O‘zida dengiz yo‘q — yopiq.", "Bitta qo‘shnidan o‘tsa, dengizga chiqadi."], "Yopiq, lekin ikki karra emas", 12, "kamida ikkita mamlakat hududi", fig="p012-yopiq-davlatlar"),
        ex("Qaysi o‘rin?", "«O‘zbekiston Turkmaniston bilan chegaradosh». Bu o‘rinning qaysi turi?", ["Davlat chegarasi haqida gap ketyapti.", "Davlatlararo aloqa — siyosiy."], "Siyosiy geografik o‘rin", 11, "davlatning boshqa mamlakatlar"),
    ],
    qs=[
        ch("Qaysi davlat ham ikki karra yopiq?", ["Lixtenshteyn", "Mongoliya", "Boliviya"], ["Yevropadagi juda kichik davlat.", "Lixtenshteyn."], 12, "ega bo‘lmagan 44 ta mustaqil davlatdan", fig="p012-yopiq-davlatlar"),
        ch("Iqlimimiz nega kontinental?", ["Okeandan uzoqdamiz", "Ekvatorga yaqinmiz", "Butun yurt tog‘li"], ["Okean havoni yumshatadi.", "U bizdan uzoq."], 11, "dengiz va okeanlardan uzoqda"),
        ch("Janubdagi qo‘shnimiz qaysi?", ["Afg‘oniston", "Qozog‘iston", "Qirg‘iziston"], ["Termiz ortiga qarang.", "Afg‘oniston."], 12, "janubda Afg‘oniston bilan chegaradosh", fig="m-uzb-qoshnilar"),
        ch("«Bir makon, bir yo‘l» yo‘llari yurtimizdan o‘tadi. Bu qaysi o‘rin?", ["Iqtisodiy", "Tabiiy", "Siyosiy"], ["Yo‘l — savdo uchun.", "Savdo — iqtisodiy."], 13, "bir qancha magistral yo‘llar"),
        ch("Dengiz yo‘qligi nimaga xalal beradi?", ["Arzon dengiz tashuviga", "Havo yo‘llariga", "Temiryo‘l qurishga"], ["Kema bilan tashish eng arzon.", "Bizda port yo‘q."], 12, "chunki xalqaro savdo aloqalarida dengiz"),
        num("Qo‘shni davlatlarimiz nechta?", "5", ["Xaritada sanang.", "5 ta."], 12, "janubda Afg‘oniston bilan chegaradosh", unit="ta", fig="m-uzb-qoshnilar"),
    ])

lesson("O‘zbekistonning ma’muriy-hududiy tuzilishi",
    figures=[hud, tuz, sm],
    cards=[
        card("Hududi", "448,9 ming kv. km. Dunyoda 56-o‘rin, Osiyoda 15-o‘rin. Germaniya va Italiyadan katta.", 14, "Respublikasining hududi 448,9 ming", fig="p014-hudud", rule=True),
        card("Nega bo‘linadi?", "Katta yurtni bir joydan boshqarish qiyin. Mahalliy ish joyida hal bo‘ladi.", 14, "mahalliy muammolarni joyida hal", rule=True),
        card("Yirik birliklar", "Qoraqalpog‘iston, 12 viloyat va Toshkent shahri. Jami 14 ta.", 15, "Mamlakatimizda viloyatlar soni 12", fig="p015-siyosiy-xarita", rule=True),
        card("Zinapoya", "Viloyat → tuman → shaharcha, qishloq, ovul.", 14, "shaharcha, qishloq va ovullar", fig="p015-mamuriy-tuzilish", rule=True),
        card("Shaharlar uch xil", "Respublikaga, viloyatga yoki tumanga bo‘ysunadi. Toshkent — respublikaga.", 16, "Toshkent shahri O‘zbekiston Respublikasi", rule=True),
        card("Necha odam kerak?", "Viloyat shahri — 30 mingdan. Tuman shahri — 7 mingdan. Shaharcha — 2 mingdan.", 16, "da 30 ming aholisi bo‘lgan", rule=True),
    ],
    examples=[
        ex("Pog‘onani top", "Chilonzor tumani qaysi pog‘onada?", ["U Toshkent shahri ichida.", "Sxemada: Toshkent shahri → shahar tumanlari."], "Toshkent shahrining tumani", 14, "tumanlar va shaharlar bor", fig="p015-mamuriy-tuzilish"),
        ex("Keles qanday shahar?", "Keles Toshkent tumanida. U kimga bo‘ysunadi?", ["Kitob misoliga qaraymiz.", "Keles — tuman bo‘ysunuvidagi shahar."], "Toshkent tumaniga", 16, "yatidagi Keles shahri Toshkent"),
    ],
    qs=[
        num("Viloyatlar soni nechta?", "12", ["Qoraqalpog‘iston va Toshkent shahri alohida.", "12 ta."], 15, "Mamlakatimizda viloyatlar soni 12", unit="ta"),
        ch("Qaysi biri viloyat emas, respublika?", ["Qoraqalpog‘iston", "Xorazm", "Navoiy"], ["Poytaxti — Nukus.", "Qoraqalpog‘iston."], 15, "ahar, shaharcha, qishloq va ovullar soni", fig="p015-siyosiy-xarita"),
        ch("Qaysi davlat bizdan kichik?", ["Italiya", "Qozog‘iston", "Hindiston"], ["Kitobda Yaponiya, Germaniya, Italiya berilgan.", "Italiya."], 14, "liya hududidan katta"),
        ch("Aholisi 8 ming, zavodi bor joy nima bo‘la oladi?", ["Tuman shahri", "Viloyat shahri", "Viloyat markazi"], ["7 mingdan ko‘p, 30 mingdan kam.", "Tuman shahri."], 16, "kamida 7 ming aholisi bo‘lgan"),
        ch("Toshkent viloyatining markazi qaysi shahar?", ["Nurafshon", "Chirchiq", "Angren"], ["Xaritada sariq bilan belgilangan.", "Nurafshon."], 15, "O‘zbekiston Respublikasi viloyatlari markazlari", fig="p015-siyosiy-xarita"),
        num("Jami yirik birliklar: 12 viloyat, 1 respublika, 1 shahar. Nechta?", "14", ["12 + 1 + 1.", "14."], 15, "Mamlakatimizda viloyatlar soni 12", unit="ta"),
    ])

lesson("Xaritada masofa va chekka nuqtalar",
    figures=[uz, qosh],
    cards=[
        card("Masshtab", "1 : 70 000 000 — xaritada 1 sm, yerda 700 km.", 18, "70 000 000 = 1 cm da 700 km", rule=True),
        card("Masofa topish", "Chizg‘ich bilan o‘lchang. Masshtabga ko‘paytiring.", 18, "Undan so‘ng proporsiya", rule=True),
        card("1 gradus necha km?", "Meridian bo‘ylab 1° — 111,1 km.", 18, "meridian yoyining uzunligi 111,1 km", rule=True),
        card("Chekka nuqtalar", "Shimolda 45°36′, janubda 37°11′ sh. k. G‘arbda 56°, sharqda 73°10′ shq. u.", 18, "mizning chekka nuqtalarini", fig="m-uzb", rule=True),
        card("Eng uzun va eng qisqa chegara", "Eng uzuni — Qozog‘iston bilan. Eng qisqasi — Afg‘oniston bilan.", 18, "eng qisqa ma- sofada chegaradosh", fig="m-uzb-qoshnilar", rule=True),
    ],
    examples=[
        ex("Tinch okeangacha", "Xaritada 5,8 sm. Masshtab 1 : 70 000 000. Yerda necha km?", ["1 sm — 700 km.", "5,8 · 700 = 4 060."], "4 060 km", 18, "lgan masofa xaritada 5,8 cm"),
        ex("Ekvatorgacha", "Janubiy nuqta 37,2° da. Ekvatorgacha necha km?", ["Ekvator — 0°.", "37,2 · 111,1 ≈ 4 133."], "≈ 4 130 km", 18, "meridian yoyining uzunligi 111,1 km", fig="m-uzb"),
    ],
    qs=[
        num("Masshtab 1 : 70 000 000. Xaritada 3 sm. Yerda necha km?", "2100", ["1 sm — 700 km.", "3 · 700 = 2 100."], 18, "70 000 000 = 1 cm da 700 km", unit="km"),
        num("Meridian bo‘ylab 10° necha km?", "1111", ["1° — 111,1 km.", "10 · 111,1."], 18, "meridian yoyining uzunligi 111,1 km", unit="km"),
        ch("Eng uzun chegara qaysi davlat bilan?", ["Qozog‘iston", "Afg‘oniston", "Turkmaniston"], ["Shimolga qarang.", "Qozog‘iston."], 18, "zbekiston bilan eng katta", fig="m-uzb-qoshnilar"),
        ch("Eng janubiy nuqta qaysi shahar yaqinida?", ["Termiz", "Nukus", "Andijon"], ["Xaritaning eng pasti.", "Termiz."], 18, "mizning chekka nuqtalarini", fig="m-uzb"),
        num("Shimoliy nuqta 45,6° da. Shimoliy qutbgacha necha gradus?", "44.4", ["Qutb — 90°.", "90 − 45,6 = 44,4."], 18, "Shimoliy qutbgacha", unit="°"),
        ch("Bizdan Hind okeaniga boradigan yo‘lda qaysi davlat bor?", ["Afg‘oniston", "Mongoliya", "Rossiya"], ["Hind okeani janubda.", "Avval Afg‘oniston."], 18, "okeanlardan qaysi dav- latlar", fig="m-uzb-qoshnilar"),
    ])

lesson("Geograf olimlar va o‘rganish bosqichlari",
    figures=[lom, bar, jon, akr, sol, qay],
    cards=[
        card("Besh bosqich", "Qadimgi davr → Rossiya imperiyasi → sovet davri → 1991–2016 → 2017-yildan hozirgacha.", 8, "davrga qadar besh asosiy bosqichga", rule=True),
        card("Lomonosov va Baranskiy", "Lomonosov: aholi — davlat kuchi. Baranskiy: «geografik mehnat taqsimoti».", 9, "tushunchasi va mamlakat", figs=["p009-lomonosov", "p009-baranskiy"], rule=True),
        card("Ron Jonston", "«Inson geografiyasi lug‘ati»ning bosh muharriri. Shahar va saylov geografiyasini o‘rgangan.", 9, "Jonston “Inson geografiyasi lug‘ati”", fig="p009-jonston", rule=True),
        card("Z. M. Akramov", "Fanlar akademiyasida Geografiya bo‘limini tuzgan.", 9, "kiston Fanlar akademiyasida Geografiya", fig="p009-akramov", rule=True),
        card("A. S. Soliyev", "Aholi va shaharlar geografiyasini o‘rgangan.", 9, "Olimning tadqiqotlari aholi va shaharlar", fig="p009-soliyev", rule=True),
        card("A. A. Qayumov", "Jahon iqtisodiy geografiyasi bo‘yicha o‘zbekcha birinchi maktab darsligi va atlasiga katta hissa qo‘shgan.", 10, "o‘zbek tilida ilk bor nashr", fig="p010-qayumov", rule=True),
    ],
    examples=[
        ex("Mehnat taqsimoti", "Andijon avtomobil, Namangan mato chiqaradi. Bu nima?", ["Har hudud o‘zi yaxshi biladigan ishni qiladi.", "Keyin almashadi."], "Geografik mehnat taqsimoti", 9, "tushunchasi va mamlakat", fig="p009-baranskiy"),
    ],
    qs=[
        ch("«Geografik mehnat taqsimoti» kimniki?", ["Baranskiy", "Jonston", "Lomonosov"], ["Mamlakatshunoslik asoschisi.", "Baranskiy."], 9, "tushunchasi va mamlakat", fig="p009-baranskiy"),
        ch("Fanlar akademiyasida Geografiya bo‘limini kim tuzgan?", ["Akramov", "Soliyev", "Qayumov"], ["O‘rta Osiyoni o‘rgangan olim.", "Akramov."], 9, "kiston Fanlar akademiyasida Geografiya"),
        num("O‘zbekistonni o‘rganish nechta bosqichga bo‘linadi?", "5", ["Qadimdan hozirgacha.", "5 ta."], 8, "davrga qadar besh asosiy bosqichga", unit="ta"),
        ch("2017-yildan boshlangan bosqich qaysi?", ["Mamlakatni modernizatsiya qilish davri", "Sovet davri", "O‘rta asrlar bosqichi"], ["Eng yangi bosqich.", "Modernizatsiya."], 8, "dan o‘rganish bosqichi (2017"),
        ch("Jonston nimani tahrir qilgan?", ["Inson geografiyasi lug‘atini", "O‘zbekiston atlasini", "Yulduzlar xaritasini"], ["Lug‘at.", "Inson geografiyasi lug‘ati."], 9, "Jonston “Inson geografiyasi lug‘ati”", fig="p009-jonston"),
    ])

sys.exit(finish())
