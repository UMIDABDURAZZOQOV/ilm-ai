import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8/"
start("geo-uz-g8-p1", 3, "O‘rta Osiyo: suv, tuproq va tirik tabiat", "grade8/g8p1-ch03-tabiat.json", first=20)
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
osiyo = ours(B + "m-orta-osiyo.webp")
fan = P("fandaryo", 51, "r1")
kiyik, qush, yirt = P("kiyiklar", 65, "r1"), P("qushlar", 65, "r2"), P("yirtqichlar", 66, "r1")
yumron, ilon, saks = P("yumronqoziq", 68, "r1"), P("sudraluvchilar", 69, "r1"), P("saksovul", 61, "r1")

lesson("Suv qayerdan keladi, qayerda sarflanadi?",
    figures=[osiyo, fan],
    cards=[
        card("Suv teng taqsimlanmagan", "O‘lkaning 70 foizi — tekislik, u yerda daryo juda kam. Tog‘da esa ko‘p.", 48, "maydonining salkam 70 foizga yaqin", fig="m-orta-osiyo", rule=True),
        card("Tekislikda nega kam?", "Cho‘lga yiliga atigi 100 mm yog‘in tushadi. U ham tez bug‘lanadi.", 49, "yog‘gan yog‘in suvlarining tezda bug‘lanib", rule=True),
        card("Tog‘da nega ko‘p?", "Tog‘da yog‘in ko‘p, havo salqin. Suv qor va muz bo‘lib to‘planadi.", 49, "katta qor dalalari va yirik muzliklar", fig="p051-fandaryo", rule=True),
        card("Tog‘ beradi, tekislik oladi", "Suv tog‘da to‘planadi, tekislikda ekin va bug‘lanishga ketadi. Bu — o‘lkaning eng muhim xususiyati.", 49, "tekisliklar esa ana shu suvni sarf qiladigan", fig="m-orta-osiyo", rule=True),
    ],
    examples=[
        ex("Daryo yo‘li", "Amudaryoni xaritadan kuzating. Suv qayerda yig‘iladi, qayerda kamayadi?", ["Boshi — Pomir, muzliklar.", "Keyin Qizilqum va Qoraqum orasidan o‘tadi: suvi sarflanadi."], "Pomirda yig‘iladi, cho‘lda kamayadi", 49, "atrofdagi tekisliklardan o‘tadigan katta va kichik", fig="m-orta-osiyo"),
        ex("Yog‘inni solishtiring", "Cho‘lda 100 mm, tog‘da 1 000 mm yog‘in. Tog‘da necha marta ko‘p?", ["1 000 : 100 = 10."], "10 marta", 49, "bor-yo‘g‘i 100 mm atrofida yog‘in-sochin"),
    ],
    qs=[
        ch("O‘rta Osiyo daryolarining suvi asosan qayerdan keladi?", ["Tog‘lardan", "Cho‘llardan", "Kaspiydan"], ["Tog‘da qor va muz bor.", "Tog‘lardan."], 49, "o‘lkani sharq va janubdan o‘rab turgan baland", fig="m-orta-osiyo"),
        ch("Cho‘lda yomg‘ir suvi nega daryoga aylanmaydi?", ["Tez bug‘lanib ketadi", "Muzlab qoladi", "Dengizga oqadi"], ["Havo juda issiq.", "Suv bug‘lanadi."], 49, "yog‘gan yog‘in suvlarining tezda bug‘lanib"),
        num("O‘lkaning 70 foizi tekislik. Qolgani necha foiz?", "30", ["100 − 70.", "30."], 48, "maydonining salkam 70 foizga yaqin", unit="%"),
        ch("Tog‘da suv qanday saqlanadi?", ["Qor va muz holida", "Qum ostida", "Kanallarda"], ["Tepada salqin.", "Qor va muzlik."], 49, "katta qor dalalari va yirik muzliklar", fig="p051-fandaryo"),
        ch("Tekislik suv uchun qanday joy?", ["Sarflaydigan", "To‘playdigan", "Muzlatadigan"], ["Ekinlar va issiq havo suvni oladi.", "Sarflaydi."], 49, "tekisliklar esa ana shu suvni sarf qiladigan"),
    ])

lesson("O‘rta Osiyo daryolari",
    figures=[osiyo, fan, table("jadval-toyinish", ["To‘yinishi", "Suvi qachon ko‘p?", "Misol"], [["Muzlik va qor", "Yozda", "Amudaryo, Zarafshon"], ["Qor va muzlik", "Iyun–iyul", "Sirdaryo, Chirchiq"], ["Doimiy va mavsumiy qor", "Bahorda", "Ohangaron, Qashqadaryo"], ["Qor va yomg‘ir", "Bahorda, jalada", "Murg‘ob, Sheroboddaryo"]])],
    cards=[
        card("12 mingga yaqin daryo", "10 mingdan ko‘pi tog‘da. Faqat yirik daryolar cho‘lni kesib o‘ta oladi.", 50, "O‘rtà Îsiyodà 12 minggà yaqin dàryo", fig="p051-fandaryo"),
        card("To‘rt xil to‘yinish", "Suvi muzlikdan kelsa — yozda to‘ladi. Yomg‘irdan kelsa — bahorda.", 50, "doi- miy qorlardan suv oladi, ular yozda sersuv", fig="jadval-toyinish", rule=True),
        card("Amudaryo — eng sersuv", "Panj va Vaxsh qo‘shilib hosil bo‘ladi. Uzunligi 2 540 km. Orolga qarab oqadi.", 50, "O‘rta Osiyoning eng sersuv daryosi", fig="m-orta-osiyo", rule=True),
        card("Sirdaryo — eng uzun", "Norin va Qoradaryo qo‘shilib hosil bo‘ladi. Uzunligi 3 019 km.", 51, "O‘rta Osiyodagi eng uzun daryo", fig="m-orta-osiyo", rule=True),
        card("Yo‘lda kamayadi", "Amudaryo cho‘lda 1 500 km oqadi. Irmoq qo‘shilmaydi, suvi kanallarga va bug‘lanishga ketadi.", 50, "salkam 1500 km masofada", fig="m-orta-osiyo"),
        card("Ili", "Tyanshandan boshlanib, Balxash ko‘liga quyiladi. 1 384 km.", 51, "muzliklardan suv olib, Balxash ko‘liga", fig="m-orta-osiyo"),
    ],
    examples=[
        ex("Qaysi daryo yozda sayoz?", "Ohangaron qordan to‘yinadi, Zarafshon muzlikdan. Avgustda qaysi biri sayoz?", ["Past tog‘ qori bahorda erib bo‘ladi.", "Muzlik yozda ham eriydi."], "Ohangaron", 50, "suvi bahorda ko‘- payib, ba‘zan toshadi", fig="jadval-toyinish"),
        ex("Qaysi biri uzun?", "Sirdaryo 3 019 km, Amudaryo 2 540 km. Farqi?", ["3 019 − 2 540 = 479."], "479 km", 51, "O‘rta Osiyodagi eng uzun daryo"),
    ],
    qs=[
        ch("Eng sersuv daryo qaysi?", ["Amudaryo", "Sirdaryo", "Zarafshon"], ["Sirdaryo — uzuni.", "Amudaryo — sersuvi."], 50, "O‘rta Osiyoning eng sersuv daryosi", fig="m-orta-osiyo"),
        ch("Norin va Qoradaryo qo‘shilib qaysi daryo hosil bo‘ladi?", ["Sirdaryo", "Amudaryo", "Ili"], ["Ular Farg‘ona vodiysida uchrashadi.", "Sirdaryo."], 51, "Qoradaryo bilan qo‘shiladi va shu yerdan"),
        ch("Muzlikdan to‘yinadigan daryo qachon to‘lib oqadi?", ["Yozda", "Qishda", "Kuzda"], ["Muz issiqda eriydi.", "Yozda."], 50, "doi- miy qorlardan suv oladi, ular yozda sersuv", fig="jadval-toyinish"),
        ch("Ili daryosi qayerga quyiladi?", ["Balxash", "Orol", "Kaspiy"], ["Xaritaning sharqiga qarang.", "Balxash."], 51, "muzliklardan suv olib, Balxash ko‘liga", fig="m-orta-osiyo"),
        ch("Panj va Vaxsh qaysi daryoning boshi?", ["Amudaryo", "Sirdaryo", "Chu"], ["Ikkalasi Pomirdan oqadi.", "Amudaryo."], 50, "Panj va Vaxsh daryolarining"),
        num("Amudaryo 2 540, Ili 1 384 km. Amudaryo necha km uzun?", "1156", ["2 540 − 1 384.", "1 156."], 50, "Uzunligi 2540 km, suv to‘plash", unit="km", variant=True),
    ])

lesson("Ko‘llar, Orol va suv omborlari",
    figures=[P("orol-sathi", 52, "r1"), osiyo, table("jadval-ombor", ["Suv ombori", "Daryosi"], [["Chorvoq", "Chirchiq"], ["Andijon", "Qoradaryo"], ["Kattaqo‘rg‘on", "Zarafshon"], ["Tuyamo‘yin", "Amudaryo"], ["To‘xtag‘ul", "Norin"]])],
    cards=[
        card("Tektonik ko‘llar", "Orol, Issiqko‘l, Balxash, Qorako‘l. Yer cho‘kkan joyga suv to‘lgan.", 52, "paydo bo‘lishiga ko‘ra tektonik ko‘llar", fig="m-orta-osiyo", rule=True),
        card("Tog‘ va tekislik ko‘llari", "Tog‘da qulagan tosh soyni to‘sib, ko‘l paydo qiladi. Aydarko‘l esa ortiqcha suvdan yig‘ilgan.", 52, "ko‘llarga Arnasoy va Aydarko‘l misol"),
        card("Orol: 1957 va keyin", "Avval jahonda to‘rtinchi ko‘l edi. Rasmda uning qanday kichrayganini ko‘ring.", 52, "esa to‘rtinchi o‘rinda turardi", fig="p052-orol-sathi"),
        card("Nega quridi?", "1960- yildan Amudaryo va Sirdaryo suvi dalalarga olindi. Orolga suv yetib kelmay qoldi.", 53, "Sirdaryoning juda ko‘p suvi sarf bo‘lishi", fig="p052-orol-sathi", rule=True),
        card("Oqibati", "35 yilda sathi 16,5 m pasaydi. Quruq tubdan tuzli chang uchadi. Ichimlik suvi yetishmaydi.", 53, "uning sathi 16,5 m ga pasaydi", rule=True),
        card("Suv omborlari", "Sun’iy ko‘llar. Yozda ekinga suv, GESga kuch beradi. Chorvoqda 2 mlrd m³ suv bor.", 53, "daryolarida sun‘iy ko‘llar", fig="jadval-ombor", rule=True),
    ],
    examples=[
        ex("Yiliga necha sm?", "Orol sathi 35 yilda 16,5 m pasaydi. O‘rtacha yiliga necha sm?", ["16,5 m = 1 650 sm.", "1 650 : 35 ≈ 47."], "Taxminan 47 sm", 53, "uning sathi 16,5 m ga pasaydi", fig="p052-orol-sathi"),
        ex("Tabiiymi yoki sun’iy?", "Issiqko‘l va Chorvoq. Qaysi birini odam qurgan?", ["Issiqko‘l — yer cho‘kmasi.", "Chorvoqda to‘g‘on bor."], "Chorvoq — sun’iy", 53, "daryolarida sun‘iy ko‘llar", fig="jadval-ombor"),
    ],
    qs=[
        ch("Orol nega quridi?", ["Daryo suvi dalaga olindi", "Zilzila bo‘ldi", "Yomg‘ir to‘xtadi"], ["Ikki daryo suvi sug‘orishga ketdi.", "Orolga yetmadi."], 53, "Sirdaryoning juda ko‘p suvi sarf bo‘lishi", fig="p052-orol-sathi"),
        ch("Chorvoq suv ombori qaysi daryoda?", ["Chirchiq", "Zarafshon", "Norin"], ["U Toshkent viloyatida.", "Chirchiq."], 53, "Chirchiq daryosida — Chorvoq", fig="jadval-ombor"),
        ch("Issiqko‘l paydo bo‘lishiga ko‘ra qanday ko‘l?", ["Tektonik", "Sun’iy", "Daryo qoldig‘i"], ["Yer cho‘kkan joyda hosil bo‘lgan.", "Tektonik."], 52, "paydo bo‘lishiga ko‘ra tektonik ko‘llar", fig="m-orta-osiyo"),
        ch("Quruq Orol tubidan nima uchadi?", ["Tuzli chang", "Kul", "Toza qor"], ["Dengiz suvi sho‘r edi, tuzi qoldi.", "Shamol uni uchiradi."], 53, "uning tagidagi tuzlarning shamol bilan"),
        ch("Suv ombori nima uchun kerak emas?", ["Yomg‘ir yog‘dirish uchun", "Sug‘orish uchun", "GES uchun", "Dam olish uchun"], ["Uchta vazifasini eslang.", "Yomg‘ir yog‘dirmaydi."], 54, "ulardan GESlar qurish, daryo suv oqimini"),
        ch("Aydarko‘l qanday paydo bo‘lgan?", ["Ortiqcha suv yig‘ilib", "Muzlik erib", "Vulqon otilib"], ["Dalalardan tashlangan suv yig‘ilgan.", "Tashlama suvdan."], 52, "ko‘llarga Arnasoy va Aydarko‘l misol"),
    ])

lesson("Yerosti suvlari",
    figures=[osiyo, ours(B + "m-artezian.webp")],
    cards=[
        card("Yer tagidagi boylik", "Yomg‘ir va daryo suvining bir qismi yerga singadi va qatlamlar orasida yig‘iladi.", 54, "juda katta yerosti suv boyliklariga ham", rule=True),
        card("Tog‘da — buloq", "Suv tosh yoriqlaridan buloq bo‘lib chiqadi va daryoga qo‘shiladi.", 54, "tog‘larda ko‘pincha buloqlar tarzida", rule=True),
        card("Tekislikda — artezian", "Suv ikki suv o‘tkazmas qatlam orasida qisilib yotadi. Quduq qazilsa, o‘zi ko‘tariladi.", 54, "yerosti suvlari artezian havzalaridan iborat", fig="m-artezian", rule=True),
        card("Cho‘l tagida suv", "Qizilqum va Qoraqum tagida ichimlik suvi bor. Quduqlar 200–250 m chuqur.", 55, "(200—250 m gacha) artezian quduqlari", fig="m-orta-osiyo"),
        card("Shifobaxsh suv", "Chuqurdagi suv issiq va minerallarga boy — termal suv. Chimyon, Chortoq shifoxonalari shunda.", 55, "Bunday suvlar termal suvlar deyiladi", rule=True),
    ],
    examples=[
        ex("Suv qayerdan kelgan?", "Qizilqumda yomg‘ir deyarli yo‘q. Quduqdagi suv qayerdan?", ["Tog‘ yonbag‘rida suv yerga singadi.", "Qatlam bo‘ylab tekislikkacha oqib keladi."], "Tog‘lardan va daryolardan shimilgan", 54, "tog‘ yonbag‘irlaridagi suvlarning shimilishi", fig="m-artezian"),
        ex("Oddiymi yoki termal?", "Quduqdan 60 °C li, yodli suv chiqdi. Bu qanday suv?", ["Suv issiq.", "Tarkibida mineral modda bor."], "Termal mineral suv", 55, "ko‘pincha issiq, tarkibida turli mineral"),
    ],
    qs=[
        ch("Termal suv qanday suv?", ["Issiq va mineralli", "Muzdek va toza", "Yomg‘ir suvi"], ["U chuqurdan chiqadi.", "Issiq."], 55, "Bunday suvlar termal suvlar deyiladi"),
        ch("Artezian suv qayerda yotadi?", ["Suv o‘tkazmas qatlamlar orasida", "Ko‘l tubida", "Muz ichida"], ["U bosim ostida.", "Ikki qatlam orasida."], 54, "yerosti suvlari artezian havzalaridan iborat", fig="m-artezian"),
        ch("Cho‘lda chorva nima bilan sug‘oriladi?", ["Artezian quduqlar suvi bilan", "Dengiz suvi bilan", "Buloqlar bilan"], ["Cho‘lda daryo yo‘q.", "Chuqur quduq qazilgan."], 55, "(200—250 m gacha) artezian quduqlari"),
        ch("Tog‘da yerosti suvi ko‘pincha qanday chiqadi?", ["Buloq bo‘lib", "Quduq orqali", "Umuman chiqmaydi"], ["Tosh yoriqlaridan.", "Buloq."], 54, "tog‘larda ko‘pincha buloqlar tarzida"),
        ch("Qaysi shifoxona O‘zbekistonda?", ["Chortoq", "Obigarm", "Qorasuv"], ["Obigarm — Tojikistonda, Qorasuv — Qozog‘istonda.", "Chortoq — Farg‘ona vodiysida."], 55, "Farg‘ona vodiysida — Chimyon, Polvontosh"),
    ])

lesson("Tuproq qanday paydo bo‘ladi?",
    figures=[P("tuproq-kesma", 58, "r1"), table("jadval-tuproq-tarkib", ["Qismi", "Bu nima?"], [["Ona jins", "Maydalangan tosh"], ["Organik modda", "O‘simlik va hayvon qoldig‘i, chirindi"], ["Tuproq eritmasi", "Oziq modda erigan suv"]])],
    cards=[
        card("Tosh tuproqqa aylanadi", "Tosh yemirilib maydalanadi. Bu hali tuproq emas — ona jins.", 55, "tuproq hosil qiluvchi jinslar deyiladi", rule=True),
        card("Tirik tabiat yordam beradi", "O‘simlik va hayvon qoldig‘i chirib, chirindi (gumus) hosil qiladi.", 56, "yangi modda — chirindi (gumus)ga aylanadi", rule=True),
        card("Unumdorlik", "Tuproqning eng muhim xususiyati — hosil bera olishi. Toshda bu yo‘q.", 56, "muhim xususiyati ularning unumdorligidir", rule=True),
        card("Uch qism", "Ona jins, organik modda va tuproq eritmasi.", 56, "Tuproqlar tarkibi, asosan, uch qismdan", fig="jadval-tuproq-tarkib", rule=True),
        card("Qavatlari", "Tepada chirindi qavati, pastda yuvilgan va moddalar yig‘ilgan qavat, eng pastda ona jins.", 58, "chirindi yig‘ila- digan qavat", fig="p058-tuproq-kesma", rule=True),
        card("Tuproqni asrash", "Suv yuvadi, shamol uchiradi, sho‘r bosadi. Asralmasa, unumi yo‘qoladi.", 57, "sho‘r bosib ketishdan, iflos lanish- dan saqlanmasa"),
    ],
    examples=[
        ex("Nega qora tuproq unumdor?", "Tuproq qanchalik qora bo‘lsa, shuncha unumdor. Nega?", ["Qora rangni chirindi beradi.", "Chirindida o‘simlik oziqasi bor."], "Chirindisi ko‘p bo‘lgani uchun", 56, "yangi modda — chirindi (gumus)ga aylanadi", fig="p058-tuproq-kesma"),
        ex("Donador tuproq", "Mayda chang tuproqda suv singmaydi, donadorida singadi. Nega?", ["Donalar orasida bo‘shliq bor.", "Havo va suv o‘sha yerdan o‘tadi."], "Donalar orasida bo‘shliq bor", 56, "tuproqlar donador bo‘lib, unumdorligi oshadi"),
    ],
    qs=[
        ch("Tuproq toshdan nimasi bilan farq qiladi?", ["Unumdorligi", "Og‘irligi", "Rangi"], ["Tuproqda ekin o‘sadi.", "Unumdorlik."], 56, "muhim xususiyati ularning unumdorligidir"),
        ch("Chirindi nimadan hosil bo‘ladi?", ["O‘simlik va hayvon qoldig‘idan", "Tuzdan", "Yomg‘irdan"], ["Ular chirib parchalanadi.", "Gumus hosil bo‘ladi."], 56, "yangi modda — chirindi (gumus)ga aylanadi"),
        ch("Rasmda chirindi qavati qayerda?", ["Eng tepada", "O‘rtada", "Eng pastda"], ["O‘simlik qoldig‘i yuzaga tushadi.", "Tepada."], 58, "chirindi yig‘ila- digan qavat", fig="p058-tuproq-kesma"),
        ch("Ona jins nima?", ["Maydalangan tog‘ jinsi", "Chirigan barg", "O‘g‘it"], ["Tuproq uning ustida paydo bo‘ladi.", "Tog‘ jinsi."], 55, "tuproq hosil qiluvchi jinslar deyiladi", fig="jadval-tuproq-tarkib"),
        ch("Madaniy tuproq qanday tuproq?", ["Inson unumini oshirgan", "Hech tegilmagan", "Faqat tog‘dagi"], ["U haydalgan, o‘g‘itlangan, sug‘orilgan.", "Inson mehnati bilan."], 56, "tuproqlar madaniy tuproqlar deyiladi"),
    ])

lesson("O‘rta Osiyo tuproqlari",
    figures=[P("tuproq-kesma", 58, "r1"), table("jadval-tuproqlar", ["Tuproq", "Balandligi", "Chirindi"], [["Cho‘l tuproqlari", "Tekislikda", "0,2–0,7 %"], ["Och bo‘z", "Tog‘ etagi", "1–1,5 %"], ["To‘q bo‘z", "Adir yuqorisi", "2,5–4 %"], ["Tog‘-dasht", "1 100–2 600 m", "4–6 %"]])],
    cards=[
        card("To‘rt guruh", "Cho‘l, bo‘z, tog‘-o‘rmon-dasht va baland tog‘ tuproqlari. Pastdan yuqoriga almashadi.", 57, "1) cho‘l tuproqlari; 2) bo‘z tuproqlar", fig="jadval-tuproqlar", rule=True),
        card("Cho‘l tuproqlari", "Sur tusli qo‘ng‘ir, taqir, qumli. Chirindisi juda kam, unumi past.", 58, "Surqo‘ng‘ir tuproqlar unumdor- ligi past", fig="jadval-tuproqlar"),
        card("O‘tloq-alluvial", "Daryo deltalarida. Unumdor, lekin tez sho‘rlanadi.", 58, "tuproqlar ancha unumdor bo‘lsa-da, tez sho‘rlanadi"),
        card("Bo‘z tuproqlar", "Tog‘ etaklarida, lyoss ustida. Sug‘oriladigan dehqonchilikning asosi — shu tuproq.", 59, "kasining asosiy sug‘oriladigan dehqonchilik", fig="p058-tuproq-kesma", rule=True),
        card("Balandlikka chiqsangiz", "Yog‘in ko‘payadi, o‘t qalinlashadi, chirindi ham oshadi.", 59, "chi- rindi miqdori oshib borib", fig="jadval-tuproqlar", rule=True),
        card("Eng unumdori", "Tog‘-dasht tuproqlari: chirindisi 4–6 foiz. Mevali daraxt va tok ekiladi.", 59, "Bunday tuproqlarda chirindi juda ko‘p", rule=True),
    ],
    examples=[
        ex("Chirindini hisoblang", "1 000 kg to‘q bo‘z tuproqda 3 % chirindi bor. Necha kg?", ["1 000 × 0,03 = 30."], "30 kg", 59, "to‘q bo‘z tuproqlarda esa 2,5—4,0 foizgacha", fig="jadval-tuproqlar"),
        ex("Nega cho‘lda chirindi kam?", "Cho‘l tuprog‘ida chirindi 0,3 foiz. Tog‘da 5 foiz. Nega?", ["Cho‘lda o‘simlik siyrak.", "Chirindi o‘simlikdan hosil bo‘ladi."], "O‘simlik kam bo‘lgani uchun", 57, "Tuproqning yuza qatlamida 0,2 — 0,3 foiz"),
    ],
    qs=[
        ch("Paxta va bug‘doy asosan qaysi tuproqda yetishtiriladi?", ["Bo‘z tuproq", "Taqir", "Alp tuprog‘i"], ["U tog‘ etagida, sug‘oriladi.", "Bo‘z tuproq."], 59, "kasining asosiy sug‘oriladigan dehqonchilik"),
        ch("Eng ko‘p chirindi qaysi tuproqda?", ["Tog‘-dasht", "Taqir", "Och bo‘z", "Qumli"], ["Jadvaldagi foizlarni solishtiring.", "4–6 foiz — tog‘-dasht."], 59, "Bunday tuproqlarda chirindi juda ko‘p", fig="jadval-tuproqlar"),
        ch("O‘tloq-alluvial tuproqning xavfi nima?", ["Tez sho‘rlanadi", "Muzlab qoladi", "Toshga aylanadi"], ["Yerosti suvi yuzaga yaqin.", "Suv bug‘lansa, tuz qoladi."], 58, "tuproqlar ancha unumdor bo‘lsa-da, tez sho‘rlanadi"),
        num("2 000 kg tuproqda 4 foiz chirindi bor. Necha kg?", "80", ["2 000 × 0,04.", "80."], 59, "to‘q bo‘z tuproqlarda esa 2,5—4,0 foizgacha", unit="kg", variant=True),
        ch("Balandga chiqqan sari chirindi qanday o‘zgaradi?", ["Ko‘payadi", "Kamayadi", "O‘zgarmaydi"], ["Yog‘in va o‘t ko‘payadi.", "Chirindi ham."], 59, "chi- rindi miqdori oshib borib", fig="jadval-tuproqlar"),
    ])

lesson("Dasht va cho‘l o‘simliklari",
    figures=[saks, osiyo, table("jadval-chol", ["Cho‘l turi", "O‘simligi"], [["Qumli", "Saksovul, juzg‘un, quyonsuyak"], ["Toshli", "Shuvoq, sho‘rak, kavrak"], ["Sho‘rxok", "Sho‘ralar, ajriq"], ["Lyossli (efemer)", "Lola, boychechak, qo‘ng‘irbosh"]])],
    cards=[
        card("9 000 tur", "Tog‘da 8 000 dan ortiq tur bor, tekislikda bor-yo‘g‘i 1 000 ga yaqin.", 60, "tekisliklarda o‘simlik turlari kam"),
        card("Shimolda dasht", "52° kenglikdan shimolda qora tuproq va boshoqli o‘tlar: chalov, betaga. Janubroqda — chalacho‘l.", 60, "52° shimoliy kenglikdan shimoldagi yerlarda", fig="m-orta-osiyo"),
        card("To‘rt xil cho‘l", "Qumli, toshli, sho‘rxok va lyossli. Har birining o‘simligi boshqa.", 61, "juda katta tekislikdan iborat bo‘lib", fig="jadval-chol", rule=True),
        card("Saksovul", "Qumli cho‘l daraxti, bo‘yi 6–7 m. Ildizi qumni ushlab turadi.", 61, "saksovul (ba‘zan bo‘yi 6—7 metrga", fig="p061-saksovul", rule=True),
        card("Efemerlar", "Lola, boychechak. Bahorda tez gullaydi, yoz issig‘idan oldin urug‘ berib quriydi.", 73, "bahorda qisqa muddatda unib- o‘sib", rule=True),
        card("To‘qay", "Daryo bo‘yidagi qalin o‘rmon: turang‘il, tol, jiyda, qamish.", 62, "asosan, turang‘il, tol va jiyda eng", rule=True),
    ],
    examples=[
        ex("Saksovul qanday chidaydi?", "Saksovulning bargi deyarli yo‘q, ildizi uzun. Bu unga nima beradi?", ["Barg kichik — suv kam bug‘lanadi.", "Uzun ildiz chuqur suvga yetadi."], "Suvni tejaydi va chuqurdan oladi", 69, "ildizi uzun, bargi kichik, ignasimon", fig="p061-saksovul"),
        ex("Qaysi cho‘l?", "Yer oppoq tuz, faqat sho‘ra o‘sadi. Bu qaysi cho‘l?", ["Tuz bosgan yer — sho‘rxok."], "Sho‘rxok cho‘l", 61, "sho‘ra o‘simliklar o‘sadigan sho‘rxoklar", fig="jadval-chol"),
    ],
    qs=[
        ch("Bu qaysi o‘simlik?", ["Saksovul", "Archa", "Turang‘il"], ["U qumda o‘sadi, bargi mayda.", "Saksovul."], 61, "simon daraxti — saksovul", fig="p061-saksovul"),
        ch("Lola nega yozda ko‘rinmaydi?", ["Bahorda gullab, qurib qoladi", "Yozda gullaydi", "Suvda yashaydi"], ["U efemer o‘simlik.", "Issiqdan oldin urug‘ beradi."], 73, "bahorda qisqa muddatda unib- o‘sib"),
        ch("To‘qay qayerda o‘sadi?", ["Daryo bo‘yida", "Barxanda", "Muzlikda"], ["Unga ko‘p nam kerak.", "Daryo vodiysida."], 62, "asosan, turang‘il, tol va jiyda eng"),
        ch("Qayerda o‘simlik turi ko‘proq?", ["Tog‘da", "Qumli cho‘lda", "Sho‘rxokda"], ["Tog‘da nam ko‘p.", "8 000 dan ortiq tur."], 60, "tekisliklarda o‘simlik turlari kam"),
        ch("Toshli cho‘lda nima o‘sadi?", ["Shuvoq", "Qamish", "Yong‘oq"], ["Jadvalga qarang.", "Shuvoq va sho‘raklar."], 61, "Toshli cho‘llarda o‘simliklar siyrak bo‘lib", fig="jadval-chol"),
    ])

lesson("Adir, tog‘ va yaylov o‘simliklari",
    figures=[P("tog-manzara", 4, "67.5,176,184,303"), table("jadval-togzona", ["Mintaqa", "Balandlik", "O‘simligi"], [["Adir", "500–1 600 m", "Rang, pista, bodom"], ["Tog‘", "1 200–3 000 m", "Archa, yong‘oq, olma, na’matak"], ["Yaylov", "2 700 m dan yuqori", "Past bo‘yli o‘tlar"]])],
    cards=[
        card("Uch qavat", "Tog‘ga chiqsangiz, tabiat qavatma-qavat o‘zgaradi: adir, tog‘, yaylov.", 60, "balandlik mintaqasi — adir (tog‘oldi)", fig="jadval-togzona", rule=True),
        card("Adir", "Cho‘l bilan tog‘ orasidagi qirlar. Bahorda ko‘m-ko‘k, yozda sarg‘ayadi. Pista, bodom o‘sadi.", 62, "tog‘oldi qirlaridir. Adirlar o‘simligi", fig="jadval-togzona"),
        card("Tog‘ o‘rmonlari", "Archa, zarang, yong‘oq, yovvoyi olma. Yong‘oqzorlar Farg‘ona tizmasida ko‘p.", 63, "asosan, Farg‘ona tog‘ tizmasida", fig="p004-tog-manzara", rule=True),
        card("Yong‘oq qayerni yoqtiradi?", "Issiq va nam yonbag‘irni. Shuning uchun g‘arbiy yonbag‘irda o‘sadi.", 63, "Yong‘oqzorlar eng nam va issiq joylarda"),
        card("Yaylov", "2 700 m dan yuqorida. Yoz qisqa, o‘t zich va past. Yozda chorva boqiladi.", 64, "o‘tlar juda zich o‘sadi, bo‘yi past", fig="jadval-togzona", rule=True),
    ],
    examples=[
        ex("Qaysi mintaqadamiz?", "Balandligi 3 100 m, daraxt yo‘q, past o‘tlar gullagan. Bu qayer?", ["Daraxt tugagan.", "2 700 m dan yuqori."], "Yaylov", 64, "o‘tlar juda zich o‘sadi, bo‘yi past", fig="jadval-togzona"),
        ex("Nega yaylovda daraxt yo‘q?", "Yaylovda yozda ham kechasi −5 °C bo‘lishi mumkin. Bu daraxtga qanday ta’sir qiladi?", ["Yoz juda qisqa.", "Yangi novda ulgurmay muzlaydi."], "Yoz qisqa va sovuq bo‘lgani uchun", 64, "havo harorati kechalari —5°C gacha"),
    ],
    qs=[
        ch("Pista va bodom qayerda o‘sadi?", ["Adirda", "Yaylovda", "To‘qayda"], ["Toshli, quruqroq yonbag‘ir.", "Adir."], 62, "odatda, pista, bodom", fig="jadval-togzona"),
        ch("Pastdan yuqoriga to‘g‘ri tartib qaysi?", ["Adir — tog‘ — yaylov", "Yaylov — tog‘ — adir", "Tog‘ — adir — yaylov"], ["Balandliklarni solishtiring.", "Adir — eng past."], 60, "balandlik mintaqasi — adir (tog‘oldi)", fig="jadval-togzona"),
        ch("Tog‘ o‘rmonining ignabargli daraxti qaysi?", ["Archa", "Yong‘oq", "Zarang"], ["Yong‘oq va zarang — keng bargli.", "Archa."], 63, "archaning bir necha turi bor"),
        ch("Yong‘oqzorlar qaysi tog‘da ko‘p?", ["Farg‘ona tizmasida", "Kopetdog‘da", "Hindukushda"], ["Nam va issiq joy.", "Farg‘ona tizmasi."], 63, "asosan, Farg‘ona tog‘ tizmasida"),
        ch("Yaylov qachon foydalaniladi?", ["Yozda", "Qishda", "Yil bo‘yi"], ["Qishda −40 °C sovuq.", "Yozda chorva boqiladi."], 69, "Bu mintaqadan faqat yozda"),
    ])

lesson("Hayvonot dunyosi",
    figures=[kiyik, qush, yirt, yumron, ilon],
    cards=[
        card("Chalacho‘l va cho‘l", "Yumronqoziq, qo‘shoyoq, jayron, sayg‘oq (oqquyruq). Ko‘plari in qazib yashaydi.", 65, "Bu yerda eng ko‘p tarqalgan hayvon turi yum-", figs=["p068-yumronqoziq", "p065-kiyiklar"], rule=True),
        card("Issiqdan qanday qochadi?", "Ba’zisi suv ichmaydi, ba’zisi faqat kechasi yuradi, ba’zisi ildizdagi suvni so‘radi.", 65, "umuman, suv ichmaydi, ba‘zilari", rule=True),
        card("Sudraluvchilar", "Toshbaqa, echkemar, ko‘lvor ilon, kapcha (ko‘zoynakli) ilon. Cho‘lda juda ko‘p.", 66, "toshbaqa va kaltakesak nihoyatda ko‘p", fig="p069-sudraluvchilar"),
        card("Tog‘ hayvonlari", "Tog‘ takasi, arxar, qor qoploni, ayiq, sug‘ur. Qor qoploni — eng noyoblaridan.", 67, "tog‘ qo‘yi (arxar), qor qoploni", fig="p066-yirtqichlar", rule=True),
        card("To‘qay hayvonlari", "To‘ng‘iz, bug‘u, qirg‘ovul, o‘rdak, g‘oz. Ularga suv va qamish kerak.", 67, "Asosiy hayvonlari to‘ng‘iz, bug‘u", fig="p065-qushlar", rule=True),
        card("Nega kamaydi?", "Cho‘l haydaldi, konlar ochildi, tartibsiz ov bo‘ldi. Endi ularni qo‘riqlash shart.", 67, "ovchilik xo‘jaligi ishlarida qat‘iy tartibning"),
    ],
    examples=[
        ex("Kim qayerda?", "Arxar, qirg‘ovul, qo‘shoyoq. Kim tog‘da, kim to‘qayda, kim cho‘lda?", ["Arxar — tog‘ qo‘yi.", "Qirg‘ovul — to‘qay qushi.", "Qo‘shoyoq — cho‘l kemiruvchisi."], "Arxar — tog‘, qirg‘ovul — to‘qay, qo‘shoyoq — cho‘l", 67, "g‘oz, qirg‘ovul, loyxo‘rak"),
        ex("Nega kechasi?", "Cho‘l hayvonlari ko‘pi kechasi ovga chiqadi. Nega?", ["Kunduzi qum juda issiq.", "Kechasi salqin, suv kam yo‘qotiladi."], "Kechasi salqin bo‘lgani uchun", 69, "kunduzi uxlab, kechasi ovga chiqadi"),
    ],
    qs=[
        ch("Rasmdagi 2-hayvon — cho‘lda yashovchi kiyik. Bu qaysi?", ["Jayron", "Morxo‘r", "Tyanshan qo‘yi"], ["Morxo‘r va qo‘y — tog‘da.", "Jayron — tekislikda."], 65, "1 — morxo‘r; 2 — jayron; 3", fig="p065-kiyiklar"),
        ch("Qor qoploni qayerda yashaydi?", ["Baland tog‘da", "Qumli cho‘lda", "To‘qayda"], ["Nomida «qor» bor.", "Baland tog‘da."], 67, "tog‘ qo‘yi (arxar), qor qoploni", fig="p066-yirtqichlar"),
        ch("To‘ng‘iz qayerda ko‘p?", ["To‘qayda", "Barxanda", "Muzlik yonida"], ["U qamishzorni yoqtiradi.", "To‘qay."], 67, "Asosiy hayvonlari to‘ng‘iz, bug‘u"),
        ch("Sudraluvchi hayvon qaysi?", ["Echkemar", "Yumronqoziq", "Kaklik"], ["Yumronqoziq — kemiruvchi, kaklik — qush.", "Echkemar."], 69, "iloni; 3 — echkemar", fig="p069-sudraluvchilar"),
        ch("Buxoro kiyigi (xongul) qayerda saqlanib qolgan?", ["Qizilqumdagi saksovulzorlarda", "Pomir muzliklarida", "To‘rg‘ayda"], ["Kitobda cho‘l hayvonlari ichida aytilgan.", "Qizilqum."], 66, "Qizilqumdagi saksovulzorlarda Buxoro"),
        ch("Hayvonlar kamayishining sababi qaysi?", ["Tartibsiz ov", "Qo‘riqxonalar", "Ko‘p yomg‘ir"], ["Qo‘riqxona asraydi.", "Ov va yer o‘zlashtirish zarar qilgan."], 67, "ovchilik xo‘jaligi ishlarida qat‘iy tartibning"),
    ])

lesson("Tabiat zonalari va balandlik mintaqalari",
    figures=[osiyo, saks, ours(B + "m-balandlik.webp")],
    cards=[
        card("Tekislikda — shimoldan janubga", "Dasht, chalacho‘l, cho‘l, subtropik cho‘l. Janubga borgan sari issiq va quruq.", 68, "Mo‘tadil iqlim mintaqasida dasht, chalacho‘l", fig="m-orta-osiyo", rule=True),
        card("Dasht", "Qora va to‘q kashtan tuproq. Deyarli hammasi haydalgan — bug‘doyzor.", 68, "Dasht zonasi hozirgi paytda deyarli to‘liq"),
        card("Chalacho‘l", "Yozi issiq, qishi qattiq, nam yetishmaydi. Kashtan tuproq, shuvoq.", 68, "Asosan, kashtan tuproqlar tarqalgan"),
        card("Cho‘l", "Eng katta zona. Sabab — issiqlik ko‘p, yog‘in kam, oqar suv yo‘q.", 68, "Cho‘llarning hosil bo‘lishiga asosiy sabab", fig="p061-saksovul", rule=True),
        card("Tog‘da — pastdan yuqoriga", "Cho‘l, chalacho‘l, dasht, o‘rmon, o‘tloq, qor va muz. Buni balandlik mintaqalari deymiz.", 69, "balandlik mintaqalari cho‘ldan boshlanadi", fig="m-balandlik", rule=True),
    ],
    examples=[
        ex("Balandlikni toping", "Archazor va yong‘oqzor. Bu qaysi balandlik?", ["O‘rmon mintaqasi.", "2 000–2 700 m."], "2 000–2 700 m", 69, "mintaqasiga dengiz sathidan 2000", fig="m-balandlik"),
        ex("Radiatsiya farqi", "Shimolda 100, janubda 160 kkal/sm². Janubda necha marta ko‘p?", ["160 : 100 = 1,6."], "1,6 marta", 67, "shimolida kamroq (100 kkal/sm 2)"),
    ],
    qs=[
        ch("Eng katta zona qaysi?", ["Cho‘l", "Dasht", "O‘rmon"], ["Turon tekisligi to‘liq shunda.", "Cho‘l."], 68, "Cho‘l zonasiga Turon tekisligi", fig="m-orta-osiyo"),
        ch("Bug‘doyzorga aylantirilgan zona qaysi?", ["Dasht", "Cho‘l", "Subalp"], ["Tuprog‘i qora, unumdor.", "Dasht."], 68, "Dasht zonasi hozirgi paytda deyarli to‘liq"),
        ch("Tog‘ning eng tepasida nima bor?", ["Doimiy qor va muz", "O‘rmon", "Adir"], ["U yerda juda sovuq.", "Nival mintaqa."], 70, "tog‘larning doimiy qor va muzlar", fig="m-balandlik"),
        ch("Tekislikda zonalar nega shimoldan janubga almashadi?", ["Quyosh issig‘i har xil", "Tuproq rangi har xil", "Shamol yo‘q"], ["Janubda nur ko‘p.", "Issiqlik va nam o‘zgaradi."], 67, "haroratning, namlikning notekis taqsimlanishiga"),
        ch("O‘rmondan keyin yuqorida qaysi mintaqa keladi?", ["Subalp o‘tloq", "Cho‘l", "Dasht"], ["Daraxt tugaydi, o‘t qoladi.", "Subalp."], 69, "Subalp va alp o‘tloqlari mintaqasiga balandligi", fig="m-balandlik"),
    ])

lesson("Ikki kichik o‘lka: Turon va Qozog‘iston",
    figures=[P("tabiiy-rayonlar", 72, "69,68,436,608", 90)],
    cards=[
        card("Nega qismlarga bo‘lamiz?", "Har joyning tabiati boshqa. Uni bilib foydalansak, tabiatga zarar kam bo‘ladi.", 70, "xususiyatlarni hisobga olib ta‘sir ko‘r- satish"),
        card("Ikki kichik o‘lka", "Sariq — Turon, yashil — Qozog‘iston. Ularni iqlim ajratadi.", 70, "ikkita tabiiy geografik kichik o‘lkani ajratish", fig="p072-tabiiy-rayonlar", rule=True),
        card("Turon o‘lkasi", "Subtropikka yaqin: qish yumshoq, yoz quruq. Efemerlar o‘sadi. Yarmi — 200 m dan past tekislik.", 73, "iqlimida subtropik iqlimga xos", fig="p072-tabiiy-rayonlar", rule=True),
        card("Qozog‘iston o‘lkasi", "Mo‘tadil: qish qattiq, yog‘in yil bo‘yi teng. Efemerlar o‘smaydi. Katta qismi past tog‘ va qir.", 73, "efemer va efemeroid o‘simliklar o‘s- maydi", fig="p072-tabiiy-rayonlar", rule=True),
        card("Tabiiy rayonlar", "Har kichik o‘lka tog‘li va tekislik guruhlariga bo‘linadi. Masalan, Turonda: Qizilqum, Qoraqum, G‘arbiy Tyanshan, Pomir.", 75, "Tekislik tabiiy rayonlar guruhi — Qoraqum", rule=True),
        card("Tog‘ shamollari", "Xo‘jand yo‘lagida Bekobod va Qo‘qon shamollari esadi. Tor joyda shamol kuchayadi.", 73, "mahalliy Bekobod va Qo‘qon shamollari"),
    ],
    examples=[
        ex("Qaysi o‘lkada?", "Bahorda cho‘l lolaqizg‘aldoqqa to‘ladi, yozda hammasi quriydi. Bu qaysi kichik o‘lka?", ["Lola — efemer.", "Efemer Qozog‘iston o‘lkasida o‘smaydi."], "Turon", 73, "iqlimida subtropik iqlimga xos", fig="p072-tabiiy-rayonlar"),
        ex("Guruhini toping", "Ustyurt platosi qaysi guruhda: tog‘li yoki tekislik?", ["Plato — baland tekislik.", "Demak, tekislik guruhi."], "Tekislik guruhi", 75, "guruhi — Ustyurt platosi va Mang‘ishloq", fig="p072-tabiiy-rayonlar"),
    ],
    qs=[
        ch("Qizilqum qaysi kichik o‘lkada?", ["Turon", "Qozog‘iston", "Markaziy Osiyo"], ["Xaritaning janubiy, sariq qismi.", "Turon."], 75, "Tekislik tabiiy rayonlar guruhi — Qoraqum", fig="p072-tabiiy-rayonlar"),
        ch("Kichik o‘lkalar nimaga qarab ajratilgan?", ["Iqlimiga", "Aholisiga", "Davlat chegarasiga"], ["Biri mo‘tadil, biri subtropikka yaqin.", "Iqlim."], 70, "tabiiy geografik o‘lkasida iqlim ta‘sirida"),
        ch("Efemerlar qayerda ko‘p?", ["Turon o‘lkasida", "Qozog‘iston o‘lkasida", "Ikkisida teng"], ["Ularga bahor yomg‘iri kerak.", "Turon."], 73, "iqlimida subtropik iqlimga xos"),
        ch("Qaysi biri tog‘li tabiiy rayon?", ["G‘arbiy Tyanshan", "Qoraqum", "To‘rg‘ay"], ["Qoraqum — cho‘l, To‘rg‘ay — plato.", "G‘arbiy Tyanshan."], 75, "Tog‘li tabiiy rayonlar guruhi — G‘arbiy"),
        ch("Bekobod shamoli qayerda esadi?", ["Xo‘jand yo‘lagida", "Ustyurtda", "Pomirda"], ["Farg‘ona vodiysi og‘zi — tor joy.", "Xo‘jand yo‘lagi."], 73, "mahalliy Bekobod va Qo‘qon shamollari"),
    ])

lesson("O‘rta Osiyo tabiatini asrash",
    figures=[P("orol-sathi", 52, "r1"), yirt],
    cards=[
        card("Berk o‘lka — nozik o‘lka", "Suv ham, iflos havo ham tashqariga chiqib keta olmaydi: tog‘lar to‘sadi.", 76, "ifloslovchi moddalar ham tashqariga chiqib keta", rule=True),
        card("Yer sho‘rlanishi", "Ko‘p suv quyilsa, tuz yuzaga chiqadi va yer hosil bermay qo‘yadi.", 76, "tuproqlarni sho‘r bosishiga", rule=True),
        card("Zaharli kimyo", "Paxta yakka hokimligi davrida dalaga ko‘p zahar sepilgan, odamlar kasallangan.", 76, "gerbetsid, pestitsid va defo- liantlarning"),
        card("Orol fojiasi", "2010- yilga kelib dengiz 3 ta kichik ko‘lga aylandi. Tuzli chang yuzlab km ga uchadi.", 77, "dengiz 3 ta kichik ko‘lga aylanib", fig="p052-orol-sathi", rule=True),
        card("Saksovul kesilsa", "Ildiz qumni ushlab turadi. Kesilsa, qum ko‘chadi. Archa kesilsa, tuproq yuviladi.", 77, "bu o‘simliklar kamayib, to‘zima qumlar", rule=True),
        card("Yechim", "Suvni tejash, davlatlar hamkorligi, qo‘riqxona va milliy bog‘lar.", 77, "qo‘riqxona, milliy bog‘ va buyurtmaxonalar", fig="p066-yirtqichlar", rule=True),
    ],
    examples=[
        ex("Zanjirni tuzing", "Daryodan ko‘p suv olindi. Oxirida odamlar kasal bo‘ldi. Oradagi bosqichlar?", ["Suv dalaga ketdi — Orol quridi.", "Tubidan tuzli chang ko‘tarildi.", "Havo va suv ifloslandi."], "Orol quridi → tuzli chang → kasallik", 77, "Bu yerdan shamol sho‘r, chang va qumlarni", fig="p052-orol-sathi"),
        ex("Uyda suv tejash", "Jo‘mrakdan daqiqasiga 6 l oqadi. Tish yuvganda 2 daqiqa yopsangiz, qancha tejaysiz?", ["6 × 2 = 12."], "12 litr", 76, "undan tejab foydalanish eng muhim"),
    ],
    qs=[
        ch("Nega ifloslangan havo O‘rta Osiyodan chiqib ketmaydi?", ["Baland tog‘lar to‘sadi", "Shamol umuman yo‘q", "Dengiz tortadi"], ["Sharq va janubda tog‘.", "Havo qamalib qoladi."], 76, "ifloslovchi moddalar ham tashqariga chiqib keta"),
        ch("Saksovul kesilsa nima bo‘ladi?", ["Qum ko‘cha boshlaydi", "Yomg‘ir ko‘payadi", "Ko‘l paydo bo‘ladi"], ["Ildizi qumni ushlardi.", "Qum to‘ziydi."], 77, "bu o‘simliklar kamayib, to‘zima qumlar"),
        ch("Ortiqcha sug‘orish nimaga olib keladi?", ["Yer sho‘rlanishiga", "Yer muzlashiga", "Tog‘ o‘sishiga"], ["Suv bug‘lansa, tuz qoladi.", "Sho‘rlanish."], 76, "tuproqlarni sho‘r bosishiga"),
        ch("Noyob hayvonlarni asrash uchun nima tashkil etiladi?", ["Qo‘riqxona", "Karyer", "Paxtazor"], ["U yerda ov taqiqlangan.", "Qo‘riqxona."], 77, "qo‘riqxona, milliy bog‘ va buyurtmaxonalar", fig="p066-yirtqichlar"),
        num("2010- yilga kelib Orol nechta kichik ko‘lga bo‘lindi?", "3", ["Xaritada bo‘laklarni sanang.", "3."], 77, "dengiz 3 ta kichik ko‘lga aylanib"),
    ])
sys.exit(finish())
