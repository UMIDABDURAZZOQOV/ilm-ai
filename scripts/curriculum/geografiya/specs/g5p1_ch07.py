import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-5/"
start("geo-uz-g5-p1", 7, "Biosfera. Inson va tabiat", "grade5/g5p1-ch07-biosfera.json", first=30)

lesson("Biosfera — hayot qobig‘i",
    figures=[pic(B + "p095-biosfera.webp", 95, "45,46,416,247", raw=True), pic(B + "p099-ekvatorial-ormon.webp", 99, "35,47,218,162", raw=True)],
    cards=[
        card("Biosfera nima?", "Organizmlar yashaydigan qobiq — biosfera. Unga atmosferaning quyi qismi, butun gidrosfera va litosferaning yuqori qismi kiradi. Odam ham biosferada yashaydi.", 94, "ga yetadi. Odam ham mana shu biosferada yashaydi", fig="p095-biosfera"),
        card("Tirik zanjir", "O‘simlik suv, tuz va karbonat angidriddan Quyosh nurida organik modda hosil qiladi. O‘txo‘r hayvon o‘simlikni, go‘shtxo‘r esa boshqa hayvonni yeydi. Mikroblar qoldiqlarni chiritib, yana mineralga aylantiradi.", 94, "zga ko‘rinmaydigan mayda organizmlar, ya‘ni mikroblar"),
        card("Hayot qayerda zich?", "Organizmlar yer yuzasida, tuproqda va suvning yuza qismida eng ko‘p. Issiq va nam ekvatorial o‘rmonda hayot juda boy. Cho‘lda nam kam, o‘simlik ham kam.", 95, "rmonlar o‘simlik va hayvonot dunyosiga juda boy", fig="p099-ekvatorial-ormon"),
        card("Cho‘lga moslashish", "Cho‘l o‘simliklarining bargi mayda yoki tikanli, ildizi uzun. Ular suvni kam bug‘latadi. Cho‘l hayvonlari uzoq vaqt suvsiz yashay oladi.", 95, "llarda ko‘p hayvonlar uzoq vaqt suvsiz yashay oladi"),
        card("Vohalar", "Inson cho‘lga ariq qazib, suv chiqargan, bog‘ va ekinzor yaratgan. Odam obod qilgan bunday joylar voha deyiladi.", 96, "gan, obod qilingan bunday joylar vohalar deb ataladi"),
    ],
    examples=[
        ex("Zanjirni tuzamiz", "O‘t, qo‘y va bo‘rini oziqlanish tartibida joylashtiring.", ["O‘t organik modda tayyorlaydi.", "Qo‘y o‘tni yeydi — o‘txo‘r.", "Bo‘ri qo‘yni yeydi — go‘shtxo‘r."], "O‘t → qo‘y → bo‘ri", 94, "simliklar tayyorlagan organik moddalarni yeydilar"),
        ex("Nega bargi mayda?", "Saksovulning bargi nega juda mayda?", ["Barg orqali suv bug‘lanadi.", "Barg mayda bo‘lsa, suv kam yo‘qoladi."], "Suvni tejash uchun", 95, "yerlarda namni kam bug‘latadigan mayda bargli"),
    ],
    qs=[
        ch("Biosfera nima?", ["Organizmlar yashaydigan qobiq", "Yerning yadrosi", "Faqat okean suvi", "Atmosferaning eng yuqori qismi"], ["«Bios» — hayot.", "Biosfera — hayot qobig‘i."], 94, "ga yetadi. Odam ham mana shu biosferada yashaydi", fig="p095-biosfera"),
        ch("Quyosh nurida organik moddani kim hosil qiladi?", ["O‘simliklar", "O‘txo‘r hayvonlar", "Go‘shtxo‘r hayvonlar"], ["Hayvonlar tayyor oziqni yeydi.", "Uni o‘simliklar tayyorlaydi."], 94, "simliklar tayyorlagan organik moddalarni yeydilar"),
        ch("Ekvatorial o‘rmonda hayot nega boy?", ["Yil bo‘yi issiq va nam", "Qor ko‘p yog‘adi", "Yomg‘ir yog‘maydi"], ["Hayotga issiqlik va suv kerak.", "U yerda ikkalasi ham yetarli."], 95, "yerlarda iqlim yil bo‘yi issiq", fig="p099-ekvatorial-ormon"),
        ch("Mikroblarning tabiatdagi vazifasi nima?", ["Qoldiqlarni chiritib, mineralga aylantirish", "Havoni sovitish", "Tog‘larni yemirish"], ["Ular ko‘zga ko‘rinmaydi.", "O‘simlik va hayvon qoldiqlarini parchalaydi."], 94, "zga ko‘rinmaydigan mayda organizmlar, ya‘ni mikroblar"),
        ch("Voha nima?", ["Inson suv chiqarib obod qilgan joy", "Qor bosgan tekislik", "Dengiz ostidagi tog‘"], ["U ko‘pincha cho‘l orasida bo‘ladi.", "Odamlar suv chiqarib, bog‘ yaratgan."], 96, "gan, obod qilingan bunday joylar vohalar deb ataladi"),
        ch("Qaysi moslashish cho‘l o‘simligiga xos?", ["Uzun ildiz va mayda barg", "Keng barg va kalta ildiz", "Suvda suzuvchi barg"], ["Uzun ildiz chuqurdagi suvga yetadi.", "Mayda barg suvni kam bug‘latadi."], 95, "yerlarda namni kam bug‘latadigan mayda bargli"),
    ])

lesson("Tabiat zonalari",
    figures=[pic(B + "p098-tabiat-zonalari.webp", 98, "57,46,443,417", raw=True), pic(B + "p099-chol.webp", 99, "238,47,421,162", raw=True),
             pic(B + "p099-muzlik-choli.webp", 99, "35,169,218,284", raw=True), pic(B + "p099-savanna.webp", 99, "238,169,421,284", raw=True),
             pic(B + "p099-ekvatorial-ormon.webp", 99, "35,47,218,162", raw=True)],
    cards=[
        card("Tabiat zonasi nima?", "Suv, havo, tuproq, o‘simlik va hayvonlar bir-biriga bog‘langan. Biri o‘zgarsa, boshqasi ham o‘zgaradi. Ekvatordan qutbga tomon issiqlik kamayadi, shuning uchun tabiat ham zona-zona almashadi.", 97, "Tabiat zonalari ekvatordan qutblarga tomon almashinib boradi", fig="p098-tabiat-zonalari"),
        card("Issiq o‘rmonlar", "Ekvator yonida yil bo‘yi +25 °C atrofida, yog‘in 2000 mm dan ko‘p, faqat yoz bo‘ladi. Undan shimol va janubda mavsumiy nam o‘rmonlar bor: yozi nam, qishi quruq, daraxtlar bargini to‘kadi.", 97, "doimiy yashil o‘rmonlar", fig="p099-ekvatorial-ormon"),
        card("Savanna va cho‘l", "Savannada o‘t baland, daraxt siyrak. Sher, fil, zebra va jirafa yashaydi. Cho‘lda yog‘in juda kam, yantoq, saksovul, yulg‘un o‘sadi, tuya va kaltakesak yashaydi.", 98, "Yantoq, saksovul, yulg‘un ko‘p uchraydi", figs=["p099-savanna", "p099-chol"]),
        card("Dasht va o‘rmon", "Dasht asosan o‘tloq, tuprog‘i unumdor, shuning uchun ekinzorga aylantirilgan. Aralash o‘rmonlarda qarag‘ay, eman va qayin o‘sadi, yog‘in 400–500 mm.", 99, "tuproqlari dehqonchilik uchun qulay"),
        card("Tundra va muzlik cho‘llari", "Tundrada qish uzun va juda sovuq. Pakana qayin, mox va lishaynik o‘sadi. Antarktida va qutb orollarida muzlik cho‘llari bor. Tog‘da ham tabiat etakdan cho‘qqiga almashadi — bu balandlik mintaqalanishi.", 100, "tomon ham almashinib boradi", fig="p099-muzlik-choli"),
    ],
    examples=[
        ex("Zonani topamiz", "Yil bo‘yi issiq, har kuni yomg‘ir, doim yashil baland daraxtlar. Bu qaysi zona?", ["Yil bo‘yi issiq va nam — ekvator yoni.", "Doim yashil o‘rmon."], "Sernam ekvatorial o‘rmon", 97, "doimiy yashil o‘rmonlar", fig="p099-ekvatorial-ormon"),
        ex("Tog‘ga chiqamiz", "Tog‘ etagida cho‘l, yuqorida archa, cho‘qqida qor. Bu hodisa nima deyiladi?", ["Balandda havo sovuqroq.", "Tabiat balandlik bo‘yicha almashyapti."], "Balandlik mintaqalanishi", 100, "tomon ham almashinib boradi"),
    ],
    qs=[
        ch("Tabiat zonalari nega almashadi?", ["Ekvatordan qutbga tomon issiqlik kamayadi", "Yer Oydan uzoqlashadi", "Okean suvi sho‘r"], ["Yer shar shaklida.", "Quyosh issiqligi bir xil taqsimlanmaydi."], 97, "Yer yuzida bir xilda taqsimlanmaydi", fig="p098-tabiat-zonalari"),
        ch("Zebra, jirafa va sher qaysi zonada yashaydi?", ["Savannada", "Tundrada", "Taygada", "Muzlik cho‘lida"], ["U yerda o‘t baland, daraxt siyrak.", "Bu — savanna."], 98, "antilopalar, zebra, jirafalar yashaydi", fig="p099-savanna"),
        ch("Saksovul va yantoq qaysi zonaga xos?", ["Cho‘l", "Tundra", "Ekvatorial o‘rmon"], ["Ular quruqlikka moslashgan.", "Bu — cho‘l o‘simliklari."], 98, "Yantoq, saksovul, yulg‘un ko‘p uchraydi", fig="p099-chol"),
        ch("Mox, lishaynik va pakana qayin qayerda o‘sadi?", ["Tundrada", "Savannada", "Cho‘lda"], ["U yerda qish uzun, yoz qisqa va salqin.", "Bu — tundra."], 100, "deb ataluvchi butalar, mox va lishayniklar"),
        ch("Qaysi zona yerlari deyarli to‘liq haydalgan?", ["Dasht", "Tundra", "Ekvatorial o‘rmon"], ["U yerning tuprog‘i unumdor.", "Bu — dasht zonasi."], 99, "tuproqlari dehqonchilik uchun qulay"),
        ch("Ekvatordan qutbga qarab qaysi tartib to‘g‘ri?", ["Savanna, dasht, tundra", "Tundra, dasht, savanna", "Dasht, savanna, tundra"], ["Savanna issiq, ekvatorga yaqin.", "Tundra qutbga yaqin, dasht o‘rtada."], 97, "Tabiat zonalari ekvatordan qutblarga tomon almashinib boradi", fig="p098-tabiat-zonalari"),
        ch("Ekvatorial o‘rmonda nechta fasl bor?", ["Bitta — yoz", "Ikkita", "To‘rtta"], ["Harorat yil bo‘yi bir xil.", "Fasllar almashmaydi, doim yoz."], 97, "faqat bitta fasl – yoz bo‘ladi"),
    ])

lesson("Inson va tabiat",
    figures=[table("resurs", ["Tugamaydigan", "Tugaydigan", "Tugaydigan, lekin tiklanadigan"], [["Quyosh issiqligi", "Ko‘mir", "O‘simliklar"], ["Havo", "Neft", "Hayvonlar"], ["Yerning ichki issiqligi", "Gaz", "Tuproq, suv"]]),
             pic(B + "p095-biosfera.webp", 95, "45,46,416,247", raw=True)],
    cards=[
        card("Yer aholisi", "2020-yilda Yerda taxminan 7 mlrd 800 mln odam yashagan, yarmidan ko‘pi Osiyoda. Odamlar tekislik, vodiy va dengiz bo‘yida zich yashaydi. Eng ko‘p aholi Xitoy va Hindistonda.", 102, "dengiz bo‘ylarida, vodiylarda"),
        card("Tabiiy resurslar", "Inson tabiatdan oladigan zarur narsalar — tabiiy resurslar. Quyosh issiqligi tugamaydi. Neft va ko‘mir tugaydi. O‘simlik, tuproq va suv ehtiyot qilinsa, qayta tiklanadi.", 103, "Tabiiy resurslar ikkita katta turga bo‘linadi", fig="resurs"),
        card("Foydali va zararli ta’sir", "Inson bog‘lar, vohalar yaratadi. Lekin o‘rmonlar kesiladi, tutun va chiqindi havo-suvni ifloslaydi. Havo isib, muzliklar eriyapti.", 103, "shular ta‘sirida Yer yuzida havo harorati ko‘tarilib bormoqda"),
        card("Noosfera", "Biosferaning odam yashaydigan va kuchli ta’sir qiladigan qismi — noosfera, «aql qobig‘i». Orol dengizi qurigan joyga saksovul va yulg‘un ekilmoqda. Tabiatni asrash — hammamizning ishimiz.", [102, 103], ["Noosfera aqllilar qobig‘i", "Mamlakatimizda Orol dengizi qurib"], fig="p095-biosfera"),
    ],
    examples=[
        ex("Resurs turini topamiz", "Neft, Quyosh issiqligi va o‘rmon — har biri qaysi turga kiradi?", ["Neft millionlab yilda hosil bo‘ladi — tugaydi.", "Quyosh issiqligi tugamaydi.", "O‘rmonni qayta ekish mumkin — tiklanadi."], "Tugaydigan, tugamaydigan, tiklanadigan", 103, "lekin qayta tiklanadigan boyliklar ham mavjud", fig="resurs"),
        ex("Nega saksovul?", "Orolning qurigan tubiga nega saksovul ekiladi?", ["Qurigan tubdan shamol tuz va qum ko‘taradi.", "Saksovul qumni ushlab turadi va cho‘lda o‘sadi."], "Qum va tuzni to‘xtatish uchun", 103, "saksovul va yulg‘un ekilmoqda"),
    ],
    qs=[
        ch("Qaysi resurs tugamaydi?", ["Quyosh issiqligi", "Neft", "Ko‘mir", "Temir rudasi"], ["Qazib olinadigan boyliklar tugaydi.", "Quyosh issiqligi tugamaydi."], 103, "Tugamaydigan tabiiy resurslarga havo", fig="resurs"),
        ch("Qaysi resursni qayta tiklash mumkin?", ["O‘simliklar", "Neft", "Tabiiy gaz"], ["Daraxtni qayta ekish mumkin.", "Neft va gaz tiklanishi uchun millionlab yil kerak."], 103, "lekin qayta tiklanadigan boyliklar ham mavjud", fig="resurs"),
        ch("Dunyo aholisining yarmidan ko‘pi qayerda yashaydi?", ["Osiyoda", "Afrikada", "Yevropada", "Avstraliyada"], ["Xitoy va Hindiston shu yerda.", "Bu — Osiyo."], 102, "yarmidan ko‘pi Osiyo qit‘asida joylashgan"),
        ch("Biosferaning inson kuchli ta’sir qiladigan qismi nima?", ["Noosfera", "Mantiya", "Stratosfera"], ["«Noos» — aql.", "Bu — noosfera."], 102, "Noosfera aqllilar qobig‘i", fig="p095-biosfera"),
        ch("Yerda havo isishining oqibati qaysi?", ["Muzliklar erib kamayadi", "Muzliklar kattalashadi", "Tog‘lar pasayadi"], ["Issiqda muz eriydi.", "Antarktida va tog‘ muzliklari kamaymoqda."], 103, "shular ta‘sirida Yer yuzida havo harorati ko‘tarilib bormoqda"),
        ch("Qaysi ish tabiatga foyda keltiradi?", ["Daraxt ekish", "Chiqindini daryoga tashlash", "O‘rmonni kesish"], ["O‘rmon havoni tozalaydi.", "Daraxt ekish — tabiatni asrash."], 103, "Hozirgi vaqtda tabiatni, suv va havoni toza tutish"),
    ])
sys.exit(finish())
