import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-9/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
start("geo-uz-g9-p1", 3, "Iqlim va suv", "grade9/g9p1-ch03-iqlim-va-suv.json", first=11)
foy = P("iqlim-foydalanish", 35, "44,425,292,664")
yog = P("yogin-quyosh-xaritasi", 36, "68,69,540,366")
met = P("meteorolog", 38, "300,81,530,226")
har = P("harorat-grafigi", 39, "275,442,530,601")
mos = P("moslashish", 41, "271,64,536,305")
oro = P("orol-havzasi", 45, "45,66,308,230")
tar = P("daryolar-taqsimoti", 45, "64,530,518,670")
ega = P("egatlab", 47, "57,497,197,630"); yom = P("yomgirlatib", 47, "218,497,364,667"); tom = P("tomchilatib", 47, "380,497,525,667")
omb = P("suv-ombori-vazifasi", 48, "310,74,558,316")
an = P("andijon-ombori", 48, "71,453,302,627.5"); qor = P("qorovultepa-ombori", 48, "310,453,540,627.5")
sar = ours("geografiya-9/c-suv-sarfi.webp"); suv = ours("geografiya-8/m-uzb-suv.webp")
mz = ours("geografiya-8/p134-zarafshon-tizmasi.webp")

lesson("O‘zbekistonning iqlim resurslari",
    figures=[foy, yog, met],
    cards=[
        card("Iqlim ham boylik", "Quyosh, shamol, yomg‘ir — ekin, elektr va dam olish uchun kerak.", 35, "yog‘ingarchilik iqlim resurslarini", fig="p035-iqlim-foydalanish", rule=True),
        card("+10 °C chegarasi", "Kunlik o‘rtacha havo +10 °C dan oshsa, o‘simlik faol o‘sadi.", 35, "oshganda o‘simliklarning faol o‘sish", rule=True),
        card("Issiqlik yig‘indisi", "Bizda 4 500–5 900 °C. Paxta, xurmo, sholiga yetadi.", 35, "4500–5900 °C ga yetadi", rule=True),
        card("Yog‘in", "G‘arbda kam, sharqda ko‘p. 200 mm dan oshsa, sug‘ormay ekin ekiladi — lalmi yer.", 36, "200 mm dan ortiq", fig="p036-yogin-quyosh-xaritasi", rule=True),
        card("Quyosh", "Janubda ko‘p, shimolda oz. Chunki shimolda quyosh pastroq turadi.", 36, "Quyosh radiatsiyasi janubdan shimolga", fig="p036-yogin-quyosh-xaritasi", rule=True),
        card("Shamol", "Bekobod shamoli — 30–40 m/s. Qo‘qon shamoli — 15–25 m/s. Shamol stansiyalari quriladi.", 36, "Bekobod shamoli", rule=True),
    ],
    examples=[
        ex("Lalmi bo‘ladimi?", "Bir joyda yiliga 120 mm, boshqasida 400 mm yog‘in. Qayerda sug‘ormay bug‘doy ekamiz?", ["Chegara — 200 mm.", "400 > 200."], "400 mm li joyda", 36, "200 mm dan ortiq", fig="p036-yogin-quyosh-xaritasi"),
        ex("Yig‘indi qanday chiqadi?", "10 kun havo o‘rtacha 25 °C bo‘ldi. Yig‘indiga qancha qo‘shiladi?", ["Har kunning haroratini qo‘shamiz.", "10 · 25 = 250."], "250 °C", 35, "yuqori bo‘lgan haroratlarning yillik"),
    ],
    qs=[
        ch("O‘simlik qachon faol o‘sadi?", ["+10 °C dan oshganda", "0 °C da", "+30 °C dan oshgandagina"], ["Bahorda ko‘karadi.", "+10 °C."], 35, "oshganda o‘simliklarning faol o‘sish"),
        ch("Lalmi yer nima?", ["Yomg‘ir suvi bilan ekiladigan yer", "Kanal suvi bilan ekiladigan yer", "Ekin o‘smaydigan yer"], ["Sug‘orilmaydi.", "Yomg‘ir yetadi."], 36, "yerni sug‘ormasdan, tabiiy namlik"),
        ch("Quyosh energiyasi qayerda ko‘p?", ["Surxondaryoda", "Toshkentda", "Qoraqalpog‘iston shimolida"], ["Janub kerak.", "Surxondaryo."], 36, "Quyosh radiatsiyasi janubdan shimolga"),
        ch("Eng kuchli mahalliy shamol?", ["Bekobod shamoli", "Qo‘qon shamoli", "Oddiy shabada"], ["30–40 m/s.", "Bekobod."], 36, "Bekobod shamoli"),
        ch("Yog‘in qaysi tomonga ortadi?", ["G‘arbdan sharqqa", "Sharqdan g‘arbga", "Hamma joyda bir xil"], ["Sharqda tog‘ bor.", "Sharqqa ortadi."], 36, "g‘arbdan sharqqa tomon, relyefning", fig="p036-yogin-quyosh-xaritasi"),
        ch("Ob-havoni kim oldindan aytadi?", ["Meteorolog", "Geolog", "Demograf"], ["Meteostansiya, sun’iy yo‘ldosh.", "Meteorolog."], 38, "sohalar uchun ob-havo prognozlarini", fig="p038-meteorolog"),
    ])

lesson("Iqlim o‘zgarishining O‘zbekistondagi oqibatlari",
    figures=[har, mos],
    cards=[
        card("Issiqxona gazlari", "Karbonat angidrid, metan, azot oksidi. Issiqni ushlab qoladi — Yer isiydi.", 39, "energiyasining fazoga tarqalishiga", rule=True),
        card("Bizda tezroq", "1880-yildan beri 1,6 °C issidi. Dunyoda — 1 °C.", 39, "nisbatan 1,6 °C ga oshgan", rule=True),
        card("Ikki shahar", "Ko‘k chiziq — Toshkent, pushti — Andijon. Ikkalasi ham yuqorilayapti.", 39, "iagrammadan Toshkent va An", fig="p039-harorat-grafigi", rule=True),
        card("Suv kamayadi", "Muzliklar qisqaryapti. To‘linsuv yozdan bahorga ko‘chyapti. Yozda suv yetmaydi.", 40, "larda to‘linsuv davri yoz oylaridan", rule=True),
        card("Ob-havo keskinlashadi", "Yozda jazirama, bahorda sel, qishda qor ko‘chkisi ko‘payadi.", 40, "yoz oylarida issiqlik to‘lqinlari", rule=True),
        card("Nima qilamiz?", "Suvni tejaymiz, daraxt ekamiz, quyosh va shamoldan elektr olamiz.", 41, "Ular suvni tejashga, qayta tiklanuvchi", fig="p041-moslashish", rule=True),
    ],
    examples=[
        ex("50 yilda qancha?", "Har 10 yilda 0,2 °C isiydi. 50 yilda-chi?", ["50 yil — 5 marta 10 yil.", "5 · 0,2 = 1."], "1 °C", 41, "rorati 0, 2 °C ga ortib"),
        ex("Muz ko‘p edi, suv ko‘p edi", "Muzlik eriyapti. Nega avval suv ko‘payib, keyin kamayadi?", ["Avval tez erib, ko‘p suv beradi.", "Muz tugagach, beradigan suv qolmaydi."], "Muz zaxirasi tugaydi", 40, "maydonining qisqarib borishi bilan"),
    ],
    qs=[
        ch("Issiqxona gazi nima qiladi?", ["Issiqni ushlab qoladi", "Havoni sovitadi", "Yomg‘irni to‘xtatadi"], ["Issiqxona pardasi kabi.", "Issiqni chiqarmaydi."], 39, "energiyasining fazoga tarqalishiga"),
        ch("Bizda isish dunyo o‘rtachasidan qanday?", ["Tezroq", "Sekinroq", "Teng"], ["1,6 va 1 °C.", "Tezroq."], 39, "nisbatan 1,6 °C ga oshgan", fig="p039-harorat-grafigi"),
        ch("To‘linsuv bahorga ko‘chsa, nima bo‘ladi?", ["Yozda suv yetmay qoladi", "Yozda suv ortib ketadi", "Hech narsa o‘zgarmaydi"], ["Suv erta oqib ketadi.", "Ekin esa yozda suv so‘raydi."], 40, "larda to‘linsuv davri yoz oylaridan"),
        ch("Qaysi ish iqlimga yordam beradi?", ["Daraxt ekish", "O‘rmonni kesish", "Ko‘proq ko‘mir yoqish"], ["Daraxt gazni yutadi.", "Daraxt ekish."], 41, "shillik darajasini oshirishga", fig="p041-moslashish"),
        num("Har 10 yilda 0,2 °C. 30 yilda necha gradus?", "0.6", ["3 · 0,2.", "0,6."], 41, "rorati 0, 2 °C ga ortib", unit="°C"),
        ch("Qishki turizmga nima xavf soladi?", ["Qor kamayishi", "Yozning uzunligi", "Shamolning susayishi"], ["Isisa, qor kam yog‘adi.", "Chang‘ichilarga qor kerak."], 41, "hududlarda qishki turizmga salbiy"),
    ])

lesson("Tekislik va tog‘ iqlimi",
    figures=[mz],
    cards=[
        card("Tekislik", "Yoz uzun va juda issiq. Yog‘in kam — ekin sug‘oriladi.", 42, "Yoz fasli juda issiq bo‘ladi va", rule=True),
        card("Tog‘", "Salqin, yog‘in ko‘p. Lalmi ekin o‘sadi, bulutli kun ko‘p.", 42, "Bulutli kunlarning ko‘p bo‘lishi", fig="p134-zarafshon-tizmasi", rule=True),
        card("Balandlik", "Har 1 km ga havo taxminan 6 °C soviydi.", 42, "limini taqqoslang", rule=True),
        card("Tabiiy sabablar", "Vulqon, Quyosh faolligi, chirigan moddalar gazi iqlimga ta’sir qiladi.", 43, "ndoneziyada vulqon otilishi", rule=True),
        card("Inson sababi (antropogen)", "Ko‘mir yoqish, o‘rmon kesish, gaz sizishi. Asosiy isish shundan.", 43, "tropik o‘rmonlar qishloq xo‘jaligi", rule=True),
    ],
    examples=[
        ex("Tog‘da necha gradus?", "Shahar 500 m da, 34 °C. Dam olish joyi 2 500 m da. U yerda-chi?", ["Farq 2 km.", "2 · 6 = 12.", "34 − 12 = 22."], "≈ 22 °C", 42, "Te- kislik va tog‘ iqlimining"),
        ex("Tabiiymi, antropogenmi?", "«Ko‘mir stansiyasi ishga tushdi». Bu qaysi omil?", ["Stansiyani odam qurgan.", "Ko‘mir yonsa, karbonat angidrid chiqadi."], "Antropogen", 43, "issiqlik elektr stansiyasi ishga"),
    ],
    qs=[
        ch("Quyosh stansiyasi qayerda yaxshiroq ishlaydi?", ["Tekis cho‘lda", "Bulutli tog‘da", "O‘rmon ichida"], ["Ochiq kun ko‘p kerak.", "Cho‘l."], 42, "Bulutli kunlarning ko‘p bo‘lishi"),
        ch("Qaysi biri antropogen omil?", ["O‘rmonni kesish", "Vulqon otilishi", "Quyosh dog‘lari"], ["Odam qiladi.", "O‘rmon kesish."], 43, "tropik o‘rmonlar qishloq xo‘jaligi"),
        ch("Qaysi biri iqlimga foydali?", ["Elektrobuslar ko‘payishi", "Gaz sizib chiqishi", "O‘rmon yong‘ini"], ["Kam tutun.", "Elektrobus."], 43, "200 dan ortiq elektrobus"),
        num("Tog‘ etagida 30 °C. 3 km balandda necha gradus? (1 km — 6 °C)", "12", ["3 · 6 = 18.", "30 − 18 = 12."], 42, "limini taqqoslang", unit="°C"),
        ch("Tekislikda chorva suvni qayerdan ichadi?", ["Quduqdan, yerosti suvidan", "Muzlikdan", "Sharsharadan"], ["Cho‘lda soy yo‘q.", "Quduq."], 42, "yerosti suvlarning ahamiyati katta"),
    ])

lesson("O‘zbekistonning suv resurslari",
    figures=[suv, oro, tar],
    cards=[
        card("Daryolar", "Asosiy suv — daryodan: Amudaryo, Sirdaryo, Zarafshon, Norin, Qoradaryo.", 44, "suv resurslarining asosiy manbayi", fig="m-uzb-suv", rule=True),
        card("Suv chetdan keladi", "Orol havzasi suvining 55,4 foizi Tojikistonda hosil bo‘ladi. Bizda — 7,7 foiz.", 45, "8 % dan kamroq qismini tashkil", fig="p045-orol-havzasi", rule=True),
        card("Transchegaraviy daryo", "Ikki yoki undan ko‘p davlatdan oqib o‘tadigan daryo.", 44, "undan ko‘p davlat hududidan oqib", rule=True),
        card("Ikki daryo", "Chapda Amudaryo: 80 foiz Tojikistonda. O‘ngda Sirdaryo: 74 foiz Qirg‘izistonda.", 45, "mudaryo va Sirdaryo havzalari qaysi", fig="p045-daryolar-taqsimoti", rule=True),
        card("Mashina kanali", "Suv pastdan tepaga nasos bilan chiqadi. Masalan, Amu-Buxoro, Qarshi, Amu-Zang.", 44, "Ayrim kanallar yerning tabiiy nishabiga", rule=True),
        card("Kelishish kerak", "Daryo umumiy. Qo‘shnilar suvni birga, tejab ishlatishi shart.", 45, "suv tejaydigan texnologiyalarni amaliyotga", rule=True),
    ],
    examples=[
        ex("Qaysi daryo?", "Suvining 74 foizi Qirg‘izistonda hosil bo‘ladi. Bu qaysi daryo?", ["Norin va Qoradaryo Qirg‘izistondan.", "Ular qo‘shilib Sirdaryo bo‘ladi."], "Sirdaryo", 45, "mudaryo va Sirdaryo havzalari qaysi", fig="p045-daryolar-taqsimoti"),
        ex("Nasos nega kerak?", "Qarshi dashti Amudaryodan balandda. Suv qanday boradi?", ["Suv o‘zi tepaga oqmaydi.", "Nasos ko‘tarib beradi."], "Nasos yordamida", 44, "Ayrim kanallar yerning tabiiy nishabiga"),
    ],
    qs=[
        ch("Orol havzasi suvi eng ko‘p qayerda hosil bo‘ladi?", ["Tojikistonda", "O‘zbekistonda", "Qozog‘istonda"], ["55,4 foiz.", "Tojikiston."], 45, "8 % dan kamroq qismini tashkil", fig="p045-orol-havzasi"),
        ch("Transchegaraviy daryo nima?", ["Bir necha davlatdan o‘tadigan daryo", "Dengizga yetmaydigan daryo", "Odam qazigan daryo"], ["Chegara kesib o‘tadi.", "Bir necha davlat."], 44, "undan ko‘p davlat hududidan oqib"),
        ch("Qaysi kanalda suv nasos bilan ko‘tariladi?", ["Amu-Buxoro", "Katta Farg‘ona", "Darg‘om"], ["Mashina kanali.", "Amu-Buxoro."], 44, "Ayrim kanallar yerning tabiiy nishabiga"),
        ch("Tekislikdagi ko‘llarimiz suvi qanday?", ["Sho‘r", "Chuchuk", "Doim muz"], ["Suv bug‘lanadi, tuz qoladi.", "Sho‘r."], 44, "ko‘llar sho‘r ko‘llar bo‘lib"),
        num("Orol havzasida Tojikiston 55,4, Qirg‘iziston 25,3 foiz. Birga necha foiz?", "80.7", ["55,4 + 25,3.", "80,7."], 45, "8 % dan kamroq qismini tashkil", unit="%", fig="p045-orol-havzasi"),
    ])

lesson("Suvni tejash va suv omborlari",
    figures=[sar, ega, yom, tom, omb, an, qor],
    cards=[
        card("Suv dalaga ketadi", "Yiliga 51–53 kub km suv ishlatamiz. 91 foizi — qishloq xo‘jaligiga.", 46, "Bu hajmning eng katta qismi (91 %)", fig="c-suv-sarfi", rule=True),
        card("Egatlab sug‘orish", "Eski usul. Suvning ko‘pi bug‘lanadi yoki yerga singib ketadi.", 47, "zamonaviy tejam", fig="p047-egatlab", rule=True),
        card("Yangi usullar", "Yomg‘irlatib va tomchilatib. Tomchilatib sug‘orish 40–50 foiz suvni tejaydi.", 47, "batan 40–50 % suvni tejaydi", figs=["p047-yomgirlatib", "p047-tomchilatib"], rule=True),
        card("Suv ombori", "Bahorda suvni yig‘adi, yozda beradi. Yana: elektr, baliq, dam olish, seldan himoya.", 48, "to‘linsuv davrida suvni zaxiralab", fig="p048-suv-ombori-vazifasi", rule=True),
        card("O‘zanli ombor", "Daryo to‘g‘on bilan to‘siladi. Andijon, Chorvoq, Tuyamo‘yin.", 48, "daryo o‘zanini to‘g‘on bilan to‘sish", fig="p048-andijon-ombori", rule=True),
        card("Quyilma ombor", "Daryo yonidagi botiqqa kanal bilan suv solinadi. Tolimarjon, To‘dako‘l.", 48, "o‘zaniga yaqin botiqda joylashgan", fig="p048-qorovultepa-ombori", rule=True),
    ],
    examples=[
        ex("Qancha tejaldi?", "1 gektarga 11 000 kub m suv ketadi. Tomchilatsa, yarmi yetadi. 100 gektarda qancha tejaladi?", ["1 gektarda 5 500 kub m.", "100 · 5 500 = 550 000."], "550 000 kub m", 49, "Tomchilatib sug‘organda suv sarfi 50", fig="p047-tomchilatib"),
        ex("O‘zanlimi, quyilmami?", "Ombor daryodan chetda, suv kanal orqali keladi. Bu qaysi tur?", ["Daryo to‘silmagan.", "Suv kanaldan quyiladi."], "Quyilma", 48, "o‘zaniga yaqin botiqda joylashgan", fig="p048-qorovultepa-ombori"),
    ],
    qs=[
        ch("Suvni eng ko‘p kim ishlatadi?", ["Qishloq xo‘jaligi", "Sanoat", "Uylar"], ["91 foiz.", "Qishloq xo‘jaligi."], 46, "Bu hajmning eng katta qismi (91 %)", fig="c-suv-sarfi"),
        ch("Eng tejamkor usul qaysi?", ["Tomchilatib", "Egatlab", "Bostirib"], ["Suv to‘g‘ri ildizga boradi.", "Tomchilatib."], 47, "batan 40–50 % suvni tejaydi", fig="p047-tomchilatib"),
        ch("Andijon suv ombori qaysi tur?", ["O‘zanli", "Quyilma", "Tabiiy ko‘l"], ["Qoradaryo to‘g‘on bilan to‘silgan.", "O‘zanli."], 49, "Chorvoq, Andijon, Chimqo‘rg‘on", fig="p048-andijon-ombori"),
        num("1 gektarga 11 000 kub m ketadi. 50 foiz tejasak, necha kub m qoladi?", "5500", ["11 000 : 2.", "5 500."], 49, "Tomchilatib sug‘organda suv sarfi 50", unit="kub m"),
        ch("Suv ombori bahorda nima qiladi?", ["Ortiqcha suvni yig‘adi", "Bo‘shatib yuboradi", "Muzlatadi"], ["Bahorda suv ko‘p.", "Yozga saqlaydi."], 48, "to‘linsuv davrida suvni zaxiralab", fig="p048-suv-ombori-vazifasi"),
        ch("Kanal tubi nega beton qilinadi?", ["Suv yerga singib ketmasin", "Baliq ko‘paysin", "Suv isisin"], ["Tuproq suvni shimadi.", "Beton — shimmaydi."], 48, "sug‘orish jarayonida tuproqqa shimilish"),
    ])

sys.exit(finish())
