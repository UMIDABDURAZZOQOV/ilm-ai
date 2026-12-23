import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B, B5 = "geografiya-6/", "geografiya-5/"
start("geo-uz-g6-p1", 5, "Antarktida va Janubiy Amerika", "grade6/g6p1-ch05-janubiy-amerika.json", first=34)
ant = pic(B + "p083-antarktida.webp", 83, "45,249,432,544", raw=True)
ja = ours(B + "m-janubiy-amerika.webp")

lesson("Antarktida — muz materigi",
    figures=[ant],
    cards=[
        card("Yagona muzli materik", "Antarktida janubiy qutb atrofida, maydoni 14 mln km². Doimiy muz bilan qoplangan. Yerdagi chuchuk suvning 80 % i shu yerda.", [81, 82], ["Doimiy muz bilan qoplangan yagona", "chuchuk suv zaxirasi bo‘yicha (80 %)"], fig="p083-antarktida"),
        card("Hech kimniki emas", "Bironta davlatga tegishli emas. 1959-yilgi shartnomaga ko‘ra, u faqat ilm-fan va sayyohlik uchun ishlatiladi. Olimlar ilmiy stansiyalarda yashaydi.", 82, "bironta mamlakatga tegishli bo‘lmagan"),
        card("Kashf etilishi", "1820-yilda Bellinsgauzen va Lazarev materikni topgan. 1911-yil 14-dekabrda Amundsen birinchi bo‘lib qutbga yetgan, Skott ikkinchi bo‘lgan.", 82, "R. Amundsen 1911- yilning 14- dekabr kuni"),
        card("Muz ostidagi yer", "Muzning o‘rtacha qalinligi 2000 m, eng qalini 4500 m. Muz bilan hisoblasak, bu eng baland materik — o‘rtacha 2040 m.", 83, "Muz qoplamining o‘rtacha qalinligi 2 000 m"),
        card("Tog‘lar va vulqon", "Transantarktida tog‘lari materikni ikkiga bo‘ladi. Eng baland joyi — Vinson massivi. Erebus esa harakatdagi vulqon. Muzdan chiqib turgan cho‘qqi — nunatak.", 84, "eng balandi — Erebus vulqoni (3 794 m)", fig="p083-antarktida"),
    ],
    examples=[
        ex("Shimol qayerda?", "Olim aynan Janubiy qutbda turibdi. Qaysi tomonga yursa, shimolga boradi?", ["Janubiy qutb — eng janubiy nuqta.", "Undan hamma yo‘l shimolga olib boradi."], "Istalgan tomonga", 82, "Antarktida Janu- biy qutbiy doirada", fig="p083-antarktida"),
        ex("Muz erisa-chi?", "Antarktida muzi erib ketsa, okean sathi nima bo‘ladi?", ["Muzda juda ko‘p suv saqlanadi.", "U okeanga quyiladi."], "Okean sathi ko‘tariladi", 82, "chuchuk suv zaxirasi bo‘yicha (80 %)"),
    ],
    qs=[
        ch("Janubiy qutbga birinchi bo‘lib kim yetgan?", ["Amundsen", "Skott", "Lazarev", "Kuk"], ["Skott bir oycha keyin borgan.", "Amundsen, 1911-yil."], 82, "R. Amundsen 1911- yilning 14- dekabr kuni"),
        ch("Antarktida qaysi davlatga tegishli?", ["Hech qaysi davlatga", "Rossiyaga", "Avstraliyaga", "AQSHga"], ["1959-yilda xalqaro shartnoma tuzilgan.", "U hech kimniki emas."], 82, "bironta mamlakatga tegishli bo‘lmagan"),
        ch("Antarktidadagi harakatdagi vulqon qaysi?", ["Erebus", "Kilimanjaro", "Gekla"], ["Balandligi 3794 m.", "Erebus."], 84, "eng balandi — Erebus vulqoni (3 794 m)"),
        num("Yerdagi chuchuk suvning necha foizi Antarktidada?", "80", ["U muz holida turibdi.", "80 %."], 82, "chuchuk suv zaxirasi bo‘yicha (80 %)", unit="%"),
        ch("Nunatak nima?", ["Muzdan chiqib turgan cho‘qqi", "Suzib yuruvchi muz", "Qorli bo‘ron"], ["Suzuvchi muz — aysberg.", "Muzdan chiqqan tog‘ — nunatak."], 84, "cho‘qqilarini fanda nunutaklar deb atashadi"),
        ch("Materikni qanday tog‘lar ikkiga bo‘ladi?", ["Transantarktida tog‘lari", "And tog‘lari", "Atlas tog‘lari"], ["Ular And tog‘larining davomi.", "Transantarktida tog‘lari."], 82, "tog‘ tizmasi Antarktidani ikki qismga bo‘lib"),
    ])

lesson("Antarktida iqlimi va hayoti",
    figures=[pic(B + "p085-antarktida-hayvonlari.webp", 85, "58,48,420,201", raw=True), ant],
    cards=[
        card("Sovuqlik qutbi", "Qishda o‘rtacha −60 °C. «Vostok» stansiyasida −89,2 °C o‘lchangan — bu Yerdagi eng sovuq harorat.", 85, "ilmiy stansiyasida havo harorati –89,2 °C", fig="p083-antarktida"),
        card("Nega yozda ham sovuq?", "Qutbda yozda Quyosh botmaydi, lekin muz va qor uning energiyasining 80 % dan ko‘pini qaytaradi.", 85, "80 % dan ko‘prog‘ini qaytaradi"),
        card("Shamollar o‘lkasi", "Markazda sovuq, og‘ir havo to‘planadi va okeanga qarab esadi. Shamol sekundiga 30–35 m, ba‘zan 90 m tezlikda.", 84, "tezligi esa bir soniyada 30 — 35 m"),
        card("Hayot — sohilda", "Ichkarida deyarli jonzot yo‘q. Sohilda pingvinlarning 17 turi, tulen va kitlar bor. Ular baliq va krill — mayda qisqichbaqa bilan oziqlanadi.", 85, "Bu yerda pingvinlarning 17 turi tarqalgan", fig="p085-antarktida-hayvonlari"),
        card("Kitlar himoyada", "Ko‘k kit uzunligi 33 m, og‘irligi 160 t gacha yetgan. 1967-yildan uni ovlash taqiqlangan.", 86, "boshlab, ko‘k kitlarni ovlash taqiqlangan"),
    ],
    examples=[
        ex("Iyul — qaysi fasl?", "Iyulda Antarktidada nega qutb tuni bo‘ladi?", ["Janubiy yarimsharda iyul — qish.", "Qutb Quyoshdan teskari buriladi."], "Chunki u yerda qish", 84, "Qish oylarida (aprel-sentabr)"),
        ex("Farqni topamiz", "Qishda −89 °C, yozda −36 °C. Farq qancha?", ["−36 − (−89) = 89 − 36.", "53 °C."], "53 °C", 85, "–36 °C dan yuqori ko‘tarilmaydi"),
    ],
    qs=[
        ch("Yerning «sovuqlik qutbi» qayerda?", ["«Vostok» stansiyasida", "Grenlandiyada", "Shimoliy qutbda"], ["U yerda −89,2 °C o‘lchangan.", "Antarktidadagi «Vostok»."], 85, "ilmiy stansiyasida havo harorati –89,2 °C"),
        ch("Muz Quyosh energiyasining ko‘p qismini nima qiladi?", ["Qaytaradi", "Yutadi", "Suvga aylantiradi"], ["Oq yuza yorug‘likni qaytaradi.", "80 % dan ko‘p."], 85, "80 % dan ko‘prog‘ini qaytaradi"),
        ch("Pingvinlar nima bilan oziqlanadi?", ["Baliq va qisqichbaqa", "O‘t va barg", "Mox"], ["Ular suvda yaxshi suzadi.", "Baliq va qisqichbaqa ovlaydi."], 85, "Pingvinlar suvda yaxshi suzadi", fig="p085-antarktida-hayvonlari"),
        ch("Antarktidada qaysi hayvon yashamaydi?", ["Oq ayiq", "Pingvin", "Dengiz qoploni", "Ko‘k kit"], ["Oq ayiq Arktikada — shimolda yashaydi.", "Antarktidada u yo‘q."], 85, "dengiz sheri va ko‘plab pingvinlar yashaydi", fig="p085-antarktida-hayvonlari"),
        ch("Antarktidada nechta iqlim mintaqasi bor?", ["2 ta", "4 ta", "6 ta"], ["Antarktika va subantarktika.", "Ikkita."], 85, "Antarktida hududida ikkita iqlim mintaqasini"),
        ch("Aysberg nima?", ["Muzlikdan ajralgan suzuvchi muz tog‘i", "Muzdan chiqqan cho‘qqi", "Sovuq shamol"], ["Muz chetdan sinib, okeanga tushadi.", "U suzib yuradi."], 85, "Ko‘plab aysberglar ajralib chiqadi"),
    ])

lesson("Janubiy Amerikaning o‘rni va relyefi",
    figures=[ja, pic(B + "p152-janubiy-amerika.webp", 152, "65,50,452,561", raw=True)],
    cards=[
        card("Geografik o‘rni", "Materik butunlay G‘arbiy yarimsharda. Shimolidan ekvator o‘tadi. G‘arbida Tinch okean, sharqida Atlantika. Shimoliy Amerikadan Panama kanali ajratadi.", 87, "Janubiy Amerika to‘liq G‘arbiy yarimsharda", fig="m-janubiy-amerika"),
        card("Rekordlar", "Eng uzun tog‘ — And, eng sersuv daryo — Amazonka, eng baland sharshara — Anxel shu materikda. U eng sernam materik.", 86, "eng qalin Amazoniya o‘rmonlari"),
        card("Kashf etilishi", "1492-yil 12-oktabrda Kolumb Amerika oroliga yetgan, lekin uni Hindiston deb o‘ylagan. Beruniy esa bu quruqlik borligini undan 450 yil oldin taxmin qilgan. Materik nomi Amerigo Vespuchchidan.", 87, "kashfiyotidan 450 yil oldin bashorat qilgan"),
        card("Tog‘li g‘arb", "G‘arbda And tog‘lari 9000 km ga cho‘zilgan. Eng baland cho‘qqi — Akonkagua, 6960 m. Vulqon va zilzila ko‘p.", 88, "materikning eng baland nuqtasi Akonkagua (6 960 m)", fig="m-janubiy-amerika"),
        card("Tekis sharq va boyliklar", "Sharqda Amazonka, Orinoko, La-Plata pasttekisliklari, Braziliya va Gviana yassitog‘liklari. Andda mis, Braziliyada temir, pasttekisliklarda neft bor.", 88, "Braziliya yassitog‘ligidagi bazaltli va metamorfik", fig="p152-janubiy-amerika"),
    ],
    examples=[
        ex("Tog‘ qayerda, neft qayerda?", "Mis qidirgan geolog va neft qidirgan geolog qayerga boradi?", ["Mis — magmatik jinslarda, tog‘da.", "Neft — cho‘kindi jinslarda, pasttekislikda."], "Mis — Andga, neft — pasttekislikka", 88, "Cho‘kindi tog‘ jinslari to‘plangan botiqlarda neft", fig="p152-janubiy-amerika"),
        ex("Beruniy taxmini", "Kolumb Amerikaga 1492-yilda yetdi. Beruniy buni taxminan qachon taxmin qilgan?", ["450 yil oldin.", "1492 − 450 = 1042."], "1040-yillar atrofida", 87, "kashfiyotidan 450 yil oldin bashorat qilgan"),
    ],
    qs=[
        ch("Janubiy Amerikaning eng baland cho‘qqisi qaysi?", ["Akonkagua", "Denali", "Kosyushko", "Elbrus"], ["And tog‘larida, 6960 m.", "Akonkagua."], 88, "materikning eng baland nuqtasi Akonkagua (6 960 m)", fig="m-janubiy-amerika"),
        ch("And tog‘lari materikning qaysi tomonida?", ["G‘arbida", "Sharqida", "Shimolida"], ["Ular Tinch okean bo‘ylab cho‘zilgan.", "G‘arbda."], 88, "eng uzun (9 000 km) And tog‘", fig="m-janubiy-amerika"),
        ch("Amerika kimning nomi bilan atalgan?", ["Amerigo Vespuchchi", "Xristofor Kolumb", "Magellan"], ["U bu yer Yangi Dunyo ekanini aytgan.", "Amerigo Vespuchchi."], 87, "boshlab Yangi Dunyoga Amerika deb nom berildi"),
        ch("Shimoliy va Janubiy Amerikani nima ajratadi?", ["Panama kanali", "Suvaysh kanali", "Gibraltar bo‘g‘izi"], ["Suvaysh — Afrika va Osiyo orasida.", "Panama kanali."], 87, "materiklarining chegarasi shartli ravishda Panama"),
        ch("Titikaka nima?", ["Baland tog‘ ko‘li", "Cho‘l", "Daryo", "Vulqon"], ["U And tog‘larida, 3810 m balandda.", "Chuchuk suvli ko‘l."], 88, "Dunyodagi eng baland tog‘ ko‘llaridan biri", fig="m-janubiy-amerika"),
        num("Kolumb Amerikaga nechanchi yilda yetgan?", "1492", ["12-oktabr kuni.", "1492-yil."], 87, "yilning 12- oktabr kuni San-Salvador"),
    ])

lesson("Janubiy Amerika iqlimi va suvlari",
    figures=[ja, table("suv", ["Nomi", "Rekordi"], [["Amazonka", "Eng sersuv daryo, 6992 km"], ["Anxel", "Eng baland sharshara, 1054 m"], ["Iguasu", "Eng keng sharshara, 2700 m"], ["Titikaka", "Eng balanddagi katta chuchuk ko‘l"]]),
             table("iqlim", ["Mintaqa", "Yog‘in", "Xususiyati"], [["Ekvatorial", "3500 mm dan ko‘p", "Doim issiq va nam"], ["Subekvatorial", "1000–2000 mm", "Yozi nam, qishi quruq"], ["Tropik", "Sharqda ko‘p, g‘arbda deyarli yo‘q", "G‘arbda Atakama cho‘li"], ["Subtropik", "1000–2000 mm", "Yozi issiq, qishi yumshoq"], ["Mo‘tadil", "G‘arbda ko‘p, sharqda 300–400 mm", "Sharqda qish sovuq"]])],
    cards=[
        card("Iqlim mintaqalari", "Shimoldan janubga: subekvatorial, ekvatorial, yana subekvatorial, tropik, subtropik, mo‘tadil. Ekvatorda yil bo‘yi 24–25 °C.", 89, "Ular shimoldan janubga quyidagi tartibda almashinadi", fig="iqlim"),
        card("Atakama — quruq sohil", "Tinch okean sohilida sovuq Peru oqimi o‘tadi. Yomg‘ir deyarli yog‘maydi, namlikni faqat tuman va shudring beradi.", 90, "Tropik mintaqaning Tinch okean sohillariga Peru sovuq", fig="m-janubiy-amerika"),
        card("Amazonka", "500 dan ortiq irmog‘i bor, uzunligi 6992 km. Quyilish joyida kengligi 320 km. Okean qalqishi suvni 1400 km gacha orqaga suradi.", 90, "Amazonka daryosi 500 dan ortiq", fig="m-janubiy-amerika"),
        card("Sharsharalar", "Orinoko havzasidagi Anxel — dunyodagi eng baland, 1054 m. Parana havzasidagi Iguasu — eng keng, 2700 m.", 90, "Orinoko daryosida dunyodagi eng baland", fig="suv"),
        card("Ko‘llar", "Marakaybo — eng yirik ko‘l, shimolda. Titikaka — And tog‘larida, 3810 m balandlikdagi chuchuk ko‘l.", 90, "Eng yirik ko‘li — Marakaybo"),
    ],
    examples=[
        ex("Ikki cho‘l", "Atakama va Afrikadagi Namib cho‘llari nimasi bilan o‘xshash?", ["Ikkalasi okean bo‘yida.", "Ikkalasi yonidan sovuq oqim o‘tadi."], "Sovuq oqim tufayli quruq", 90, "shudring Afrikadagi Namib cho‘li kabi Atakama"),
        ex("Necha baravar baland?", "Niagara 48 m, Anxel 1054 m. Anxel necha marta baland?", ["1054 : 48 ≈ 22."], "Taxminan 22 marta", 90, "(1 054 m) Anxel sharsharasi vujudga kelgan", fig="suv"),
    ],
    qs=[
        ch("Dunyodagi eng sersuv daryo qaysi?", ["Amazonka", "Nil", "Kongo", "Missisipi"], ["500 dan ortiq irmog‘i bor.", "Amazonka."], 90, "Amazonka daryosi 500 dan ortiq", fig="suv"),
        ch("Eng baland sharshara qaysi?", ["Anxel", "Iguasu", "Niagara", "Viktoriya"], ["Balandligi 1054 m.", "Anxel."], 90, "(1 054 m) Anxel sharsharasi vujudga kelgan", fig="suv"),
        ch("Atakama nega quruq?", ["Sovuq Peru oqimi tufayli", "Ekvatordan uzoqligi uchun", "Okean yo‘qligi uchun"], ["Sovuq suv ustida bulut hosil bo‘lmaydi.", "Peru oqimi sovuq."], 90, "Tropik mintaqaning Tinch okean sohillariga Peru sovuq", fig="m-janubiy-amerika"),
        ch("Ekvatorial mintaqada yog‘in qancha?", ["3500 mm dan ko‘p", "300–400 mm", "100 mm dan kam"], ["U yer eng sernam joy.", "3500 mm dan ko‘p."], 89, "3 500 mm dan ko‘p. Yil davomida", fig="iqlim"),
        ch("Titikaka ko‘li qayerda?", ["And tog‘larida", "Amazonka deltasida", "Patagoniyada"], ["U 3810 m balandlikda.", "And tog‘larida."], 90, "And tog‘laridagi Titikaka ko‘li", fig="m-janubiy-amerika"),
        ch("Iguasu sharsharasi qaysi daryo havzasida?", ["Parana", "Amazonka", "Orinoko"], ["Orinokoda — Anxel.", "Paranada — Iguasu."], 90, "Parana daryosi sersuvligi va uzunligi"),
    ])

lesson("Janubiy Amerika tabiat zonalari",
    figures=[pic(B + "p092-piranya.webp", 92, "65,49,194,216", raw=True), ja,
             table("zona", ["Zona", "Mahalliy nomi", "Kimlar yashaydi"], [["Ekvatorial o‘rmon", "Selva", "Maymun, yalqov, anakonda, yaguar"], ["Savanna", "Lyanos", "Chumolixo‘r, nandu, zirhli"], ["Dasht", "Pampa", "Lama, pampa bug‘usi"], ["Cho‘l", "Atakama", "Deyarli hayot yo‘q"], ["Chalacho‘l", "Patagoniya", "Kemiruvchilar, nutriya"]]),
             table("and", ["Balandlik", "Ekvator yaqinidagi And"], [["0–1000 m", "Nam ekvatorial o‘rmon"], ["1000–2000 m", "Tog‘ o‘rmoni: xin daraxti, paporotnik"], ["2000–3000 m", "Bargini to‘kuvchi va igna bargli o‘rmon"], ["3000–4500 m", "Baland tog‘ o‘tloqlari — paramos"], ["4500 m dan yuqori", "Qoyalar, qor va muz"]])],
    cards=[
        card("Selva", "Amazonka havzasidagi ekvatorial o‘rmon — selva. Unda 4000 ga yaqin daraxt turi bor: kauchuk beruvchi geveya, kakao, balandligi 80 m li seyba.", 91, "selva (portugalcha,", fig="zona"),
        card("O‘rmon jonzotlari", "Maymun dumi bilan osiladi, yalqov daraxtdan deyarli tushmaydi. Daryoda ulkan anakonda ilon va o‘tkir tishli piranya balig‘i bor.", 92, "yalqovlar, hatto qurbaqa va kaltakesaklar", fig="p092-piranya"),
        card("Savanna va pampa", "Savannada chumolixo‘r, zirhli va nandu tuyaqushi yashaydi. Pampa — «daraxtsiz yer», hosildor dasht.", 92, "Dashtlar Janubiy Amerikada pampa", fig="zona"),
        card("Atakama va Patagoniya", "Atakamada o‘simlik namni tuman va shudringdan oladi. Janubda esa quruq, sovuq Patagoniya chalacho‘li.", 93, "o‘lka Patagoniya deb ataladi", fig="m-janubiy-amerika"),
        card("And qavatlari", "Tog‘ga ko‘tarilgan sari soviydi va tabiat almashadi. Ekvatorga yaqin va baland tog‘da mintaqalar ko‘proq. Andda kondor, lama va ko‘zoynakli ayiq yashaydi.", 94, "yonbag‘irlarida yirik yirtqich qushlardan", fig="and"),
    ],
    examples=[
        ex("Tepada necha daraja?", "And etagida +26 °C. Har 1000 m da 6 °C pasaysa, 3000 m da necha daraja?", ["3 × 6 = 18 °C pasayadi.", "26 − 18 = 8 °C."], "+8 °C", 94, "And tog‘larining balandligi 5 000 — 6 000 metrni", fig="and"),
        ex("Qayerda mintaqa ko‘p?", "Ekvatordagi va janubdagi bir xil baland tog‘. Qaysi birida mintaqa ko‘p?", ["Ekvatorda etagi issiq, tepasi qorli.", "Orada hamma mintaqa joylashadi."], "Ekvatordagisida", 93, "Balandlik mintaqalarining ko‘p yoki", fig="and"),
    ],
    qs=[
        ch("Janubiy Amerikadagi ekvatorial o‘rmon nima deyiladi?", ["Selva", "Pampa", "Skreb", "Tayga"], ["Pampa — dasht.", "O‘rmon — selva."], 91, "selva (portugalcha,", fig="zona"),
        ch("Pampa nima?", ["Dasht", "Cho‘l", "O‘rmon", "Botqoq"], ["So‘zi «daraxtsiz yerlar» degani.", "Bu — dasht."], 92, "Dashtlar Janubiy Amerikada pampa", fig="zona"),
        ch("Piranya nima?", ["Yirtqich baliq", "Ilon", "Qush"], ["U Amazonkada yashaydi.", "Tishlari o‘tkir baliq."], 92, "piranya balig‘i", fig="p092-piranya"),
        ch("Kauchuk qaysi daraxtdan olinadi?", ["Geveya", "Seyba", "Kakao"], ["Uning sutsimon shirasi kauchuk bo‘ladi.", "Geveya."], 91, "kauchuk beradigan ge"),
        ch("And tog‘larida yashaydigan yirik yirtqich qush qaysi?", ["Kondor", "Kolibri", "Kivi"], ["Kolibri — eng mayda qush.", "Kondor."], 94, "yonbag‘irlarida yirik yirtqich qushlardan"),
        ch("Eng baland mintaqada nima bor?", ["Qoya, qor va muz", "Nam o‘rmon", "Xin daraxti"], ["4500 m dan yuqorida juda sovuq.", "Qor va muz."], 93, "Balandlik mintaqalarining ko‘p yoki", fig="and"),
    ])

lesson("Janubiy Amerika o‘lkalari",
    figures=[ja, table("olka", ["Tog‘li G‘arb", "Tekislikli Sharq"], [["Shimoliy And", "Orinoko pasttekisligi (Lyanos)"], ["Markaziy And", "Amazoniya"], ["Janubiy And", "Gviana va Braziliya yassitog‘liklari"], ["—", "Patagoniya"]])],
    cards=[
        card("Ikki yirik o‘lka", "Materik relyefiga ko‘ra ikkiga bo‘linadi: Tog‘li G‘arb va Tekislikli Sharq.", 94, "tabiiy geografik o‘lkaga ajratilgan", fig="olka"),
        card("Amazoniya", "Eng katta botqoqli pasttekislik. Yil bo‘yi +24…+27 °C, yog‘in 1500–3000 mm. Ko‘p qavatli o‘rmon, zich daryolar.", 95, "Amazoniya pasttekisligi materikning eng katta", fig="m-janubiy-amerika"),
        card("Amazoniya jonzotlari", "Daraxt baqasi, anakonda, toshbaqa, kayman va alligator yashaydi. Braziliya nomi qizil yog‘ochli «pau-brazil» daraxtidan olingan.", 95, "Daryolarda, shuningdek, kaymanlar"),
        card("Braziliya yassitog‘ligi", "Qadimgi kristall jinslardan tuzilgan, temir, olmos va oltinga boy. Sharqida nam o‘rmon, ichkarida savanna. Janubida araukariya va Paragvay choyi o‘sadi.", 95, "eng qadimgi kristall va metamorfik tog‘", fig="m-janubiy-amerika"),
    ],
    examples=[
        ex("Solishtiramiz", "Amazoniya va Braziliya yassitog‘ligi: qayerda ruda, qayerda o‘rmon ko‘p?", ["Amazoniya past, nam — qalin o‘rmon.", "Yassitog‘lik qadimgi jinsdan — ruda ko‘p."], "O‘rmon — Amazoniyada, ruda — yassitog‘likda", 95, "eng qadimgi kristall va metamorfik tog‘"),
        ex("O‘lkani topamiz", "Sayohatchi baland tog‘, vulqon va lama ko‘rdi. U qaysi o‘lkada?", ["Lama va vulqon And tog‘larida.", "Bu — Tog‘li G‘arb."], "Tog‘li G‘arbda", 94, "tabiiy geografik o‘lkaga ajratilgan", fig="olka"),
    ],
    qs=[
        ch("Janubiy Amerika nechta yirik o‘lkaga bo‘linadi?", ["2 ta", "4 ta", "7 ta"], ["Tog‘li G‘arb va Tekislikli Sharq.", "Ikkita."], 94, "tabiiy geografik o‘lkaga ajratilgan"),
        ch("Amazoniyada harorat yil bo‘yi qanday?", ["+24…+27 °C", "0…+10 °C", "+35…+45 °C"], ["U ekvatorga yaqin, doim nam.", "+24…+27 °C."], 95, "Yil bo‘yi harorat +24 °C, +27 °C"),
        ch("Gviana va Braziliya yassitog‘liklari orasida nima bor?", ["Amazonka pasttekisligi", "Atakama", "Patagoniya"], ["Xaritada ular orasidan katta daryo oqadi.", "Amazonka pasttekisligi."], 95, "joylashgan. Amazoniya issiq va nam", fig="m-janubiy-amerika"),
        ch("Patagoniya materikning qayerida?", ["Janubida", "Shimolida", "Markazida"], ["U salqin va quruq.", "Janubda."], 95, "Patagoniya kabi kichik", fig="m-janubiy-amerika"),
        ch("Qaysi biri Tog‘li G‘arbga kiradi?", ["Markaziy And", "Amazoniya", "Braziliya yassitog‘ligi"], ["Qolgan ikkisi sharqda.", "Markaziy And."], 95, "Tog‘li hududida Shimoliy", fig="olka"),
        ch("Paragvay choyi nima?", ["Doimiy yashil o‘simlik", "Daryo", "Hayvon"], ["U janubdagi o‘rmonlarda o‘sadi.", "Bargidan ichimlik damlanadi."], 96, "orasida Paragvay choyi alohida ajralib"),
    ])

lesson("Janubiy Amerika aholisi va bog‘lari",
    figures=[pic(B + "p098-jau.webp", 98, "268,49,449,176", raw=True), pic(B + "p098-chako.webp", 98, "64,49,252,176", raw=True), ours(B + "m-aholi-zich.webp"),
             table("aralash", ["Nomi", "Kimlarning avlodi"], [["Metis", "Yevropalik + hindu"], ["Mulat", "Yevropalik + afrikalik"], ["Sambo", "Hindu + afrikalik"]])],
    cards=[
        card("Aralash xalq", "2016-yilda 419 mln kishi. Uch irq vakillari yashaydi. Ko‘p nikoh aralash bo‘lgani uchun metis, mulat va sambolar ko‘p.", 97, "Yevropaliklar bilan indeyeslarning cha", fig="aralash"),
        card("Tillar", "Ko‘pchilik ispan tilida, braziliyaliklar portugal tilida gaplashadi.", 97, "Aholining ko‘pchiligi ispan tilida"),
        card("Inklar", "And tog‘larida inklar kuchli davlat qurgan: saroy, yo‘l, sug‘orish kanallari. Hindular makkajo‘xori, kartoshka va yeryong‘oqni birinchi bo‘lib ekkan.", 97, "Inklarning ulkan ibo- datxona va saroylarining"),
        card("Aholi qayerda zich?", "Odamlar asosan okean sohillarida va And yassitog‘liklarida. Ichki o‘rmonda aholi juda siyrak.", 97, "Materikning keng ichki tekisliklarida aholi siyrak", fig="m-aholi-zich"),
        card("O‘rmonni asrash", "Amazoniya o‘rmoni kesilib, kichrayib bormoqda. Uni asrash uchun Jau, Chako, Manu kabi milliy bog‘lar tuzilgan.", 98, "Braziliyadagi Jau milliy bog‘i UNESCO", figs=["p098-jau", "p098-chako"]),
    ],
    examples=[
        ex("Kartoshka vatani", "Kartoshka Yevropaga qayerdan kelgan?", ["Uni birinchi hindular ekkan.", "Kolumbdan keyin Yevropaga olib borilgan."], "Janubiy Amerikadan", 97, "g‘oqni birinchi bo‘lib eka boshlaganlar"),
        ex("Kim bo‘ladi?", "Otasi ispan, onasi hindu bolani nima deb atashgan?", ["Yevropalik va hindu avlodi.", "Metis."], "Metis", 97, "tishishidan hosil bo‘lgan avlodlar metislar", fig="aralash"),
    ],
    qs=[
        ch("Braziliyada qaysi tilda gaplashiladi?", ["Portugal", "Ispan", "Ingliz", "Fransuz"], ["Qolgan ko‘p davlatda ispan tili.", "Braziliyada — portugal."], 97, "Aholining ko‘pchiligi ispan tilida"),
        ch("Inklar davlati qayerda bo‘lgan?", ["And tog‘larida", "Amazoniyada", "Patagoniyada"], ["Ular tog‘da yo‘l va kanal qurgan.", "And tog‘larida."], 97, "Faqat And tog‘larida inklarning"),
        ch("Metislar kimlarning avlodi?", ["Yevropaliklar va hindular", "Yevropaliklar va afrikaliklar", "Hindular va afrikaliklar"], ["Ikkinchisi — mulat, uchinchisi — sambo.", "Metis — yevropalik va hindu."], 97, "tishishidan hosil bo‘lgan avlodlar metislar", fig="aralash"),
        ch("Aholi qayerda eng siyrak?", ["Ekvatorial o‘rmonda", "Atlantika sohilida", "And yassitog‘ligida"], ["Qalin o‘rmonda yashash qiyin.", "Aholi deyarli yo‘q joylar bor."], 97, "Materikning keng ichki tekisliklarida aholi siyrak", fig="m-aholi-zich"),
        ch("Jau milliy bog‘i qaysi davlatda?", ["Braziliya", "Argentina", "Peru"], ["Argentinada — Chako.", "Jau — Braziliyada."], 98, "Braziliyadagi Jau milliy bog‘i UNESCO", fig="p098-jau"),
        ch("Hindular birinchi bo‘lib nimani ekkan?", ["Kartoshka va makkajo‘xori", "Bug‘doy va arpa", "Choy va sholi"], ["Bu ekinlar Amerikadan tarqalgan.", "Kartoshka va makkajo‘xori."], 97, "g‘oqni birinchi bo‘lib eka boshlaganlar"),
    ])
sys.exit(finish())
