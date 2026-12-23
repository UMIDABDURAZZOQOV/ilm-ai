import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-7/"
start("geo-uz-g7-p1", 2, "Geografik qobiq", "grade7/g7p1-ch02-geografik-qobiq.json", first=6)
def P(name, page, box): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True)

lesson("Geografik qobiq nima?",
    figures=[P("qobiq-tuzilishi", 19, "212,548,428,781"), P("qobiq-tasiri", 20, "172,150,545,363")],
    cards=[
        card("To‘rt qobiq uchrashadi", "Havo, suv, tosh va hayot qobiqlari Yer yuzasida bir-biriga kirib ketadi. Shu umumiy qatlam geografik qobiq deyiladi.", 19, "tutashib turadigan qobiqqa aytiladi", fig="p019-qobiq-tuzilishi", rule=True),
        card("Chegaralari", "Tepada — ozon qatlamigacha, pastda — g‘ovak tog‘ jinslarigacha. Qalinligi 30–35 km atrofida.", 19, "Geografik qobiq uncha qalin emas, 30–35 km"),
        card("Ozon — qalqonimiz", "Ozon qatlami tiriklikni Quyoshning zararli ultrabinafsha nuridan saqlaydi.", 19, "ultrabinafsha nurlaridan muhofaza qiladi", fig="p019-qobiq-tuzilishi"),
        card("Uch xususiyati", "Qismlari bir-biriga ta’sir etadi. Modda va energiya almashadi. Unda hayot bor.", 19, "Ikkinchi xususiyati modda va energiya", rule=True),
        card("Energiya qayerdan?", "Asosan Quyoshdan, ozroq qismi Yerning ichidan keladi.", 20, "Quyosh energiyasi va kamroq qismi Yerning", fig="p020-qobiq-tasiri"),
    ],
    examples=[
        ex("Bir tomchi suv", "Suv dengizdan bug‘landi, yomg‘ir bo‘lib yog‘di, daraxt uni ichdi. Nechta qobiq qatnashdi?", ["Dengiz — gidrosfera, havo — atmosfera.", "Tuproq — litosfera, daraxt — biosfera."], "To‘rttasi ham", 20, "Aylanma harakatdagi suv boshqa komponentlar", fig="p020-qobiq-tasiri"),
        ex("Vertikal yoki gorizontal?", "Ekvatordan qutbga borsak, o‘rmon cho‘lga, cho‘l tundraga almashadi. Bu qaysi tuzilish?", ["Balandlik bo‘ylab — vertikal.", "Kenglik bo‘ylab — gorizontal."], "Gorizontal tuzilish", 20, "tabiat komplekslarining kenglik va uzunlik"),
    ],
    qs=[
        ch("Geografik qobiqning yuqori chegarasi qayerda?", ["Ozon qatlamida", "Oyda", "Tog‘ cho‘qqisida"], ["Undan yuqorida tiriklik yashay olmaydi.", "Ozon qatlami."], 19, "yuqori chegarasini ozon qatlamidan", fig="p019-qobiq-tuzilishi"),
        ch("Geografik qobiqqa qaysi ikki qobiq to‘liq kiradi?", ["Gidrosfera va biosfera", "Atmosfera va litosfera", "Mantiya va yadro"], ["Havo va toshning faqat bir qismi kiradi.", "Suv va hayot qobig‘i to‘liq."], 19, "Geografik qobiqqa gidrosfera va biosfera to‘liq"),
        ch("Asosiy energiya manbai qaysi?", ["Quyosh", "Oy", "Shamol"], ["Shamolning o‘zi ham Quyoshdan kuch oladi.", "Quyosh."], 20, "Quyosh energiyasi va kamroq qismi Yerning", fig="p020-qobiq-tasiri"),
        num("Atmosferadagi nam 10 kunda to‘liq yangilanadi. 30 kunda necha marta yangilanadi?", "3", ["30 : 10.", "3 marta."], 20, "namning to‘liq yangilanishi uchun esa 10 kun", variant=True),
        ch("Qobiqning qalinligi taxminan qancha?", ["30–35 km", "3–5 km", "3 000 km"], ["Yerning o‘lchamiga nisbatan yupqa.", "30–35 km."], 19, "Geografik qobiq uncha qalin emas, 30–35 km"),
        ch("Gorizontal tuzilishga misol qaysi?", ["Tabiat zonalari", "Havo ustida ozon", "Tuproq ostida tosh"], ["Kenglik bo‘ylab almashadi.", "Tabiat zonalari."], 20, "tabiat komplekslarining kenglik va uzunlik"),
    ])

lesson("Geografik qobiq qanday rivojlangan?",
    figures=[P("uch-bosqich", 21, "62,416,458,766"), table("bosqichlar", ["Bosqich", "Qachon", "Asosiy voqea"], [["Nobiogen", "4,6 mlrd – 570 mln yil avval", "Hayot juda oddiy"], ["Biogen", "570 mln yil avvaldan", "O‘simlik va hayvonlar ko‘paydi"], ["Antropogen", "2 mln yil avvaldan", "Inson paydo bo‘ldi"]])],
    cards=[
        card("Uch bosqich", "Nobiogen — hayotdan oldingi, biogen — hayot davri, antropogen — inson davri.", 21, "uch bosqichga ajratiladi: nobiogen, biogen", fig="p021-uch-bosqich", rule=True),
        card("Nobiogen: eng uzuni", "Taxminan 4 milliard yil davom etgan. Tirik mavjudotlar bor edi, lekin juda oddiy edi.", 21, "ular o‘ta oddiy organizmlardan tashkil", fig="bosqichlar"),
        card("Biogen: hayot gullaydi", "570 million yil avval boshlangan. O‘simlik va hayvonlar rivojlanib, biosfera shakllandi.", 21, "asosiy xususiyati tirik organizmlarning taraqqiy", fig="p021-uch-bosqich"),
        card("Antropogen: inson davri", "2 million yil avvaldan hozirgacha. Inson tabiatni kuchli o‘zgartiryapti. Orol muammosi — shunga misol.", 21, "insonning xo‘jalik faoliyati sezilarli ta‘sir", fig="p021-uch-bosqich"),
    ],
    examples=[
        ex("Yer tarixi bir sutkada", "4,6 mlrd yilni 24 soat desak, 570 mln yil necha soat bo‘ladi?", ["570 mln = 0,57 mlrd.", "0,57 : 4,6 × 24 ≈ 3."], "Taxminan 3 soat", 22, "Paleozoy, mezozoy va kaynozoy eralari, 570 mln", fig="bosqichlar"),
        ex("Qaysi bosqich?", "Sug‘orish tufayli dengiz qurib qoldi. Bu qaysi bosqichga xos?", ["Sababchi — inson.", "Antropos — inson."], "Antropogen", 21, "muammolardan biri o‘lkamizdagi Orolbo‘yi"),
    ],
    qs=[
        ch("Eng uzoq davom etgan bosqich qaysi?", ["Nobiogen", "Biogen", "Antropogen"], ["4 mlrd yil.", "Nobiogen."], 21, "o‘z ichiga olib, 4 mlrd yil davom etgan", fig="bosqichlar"),
        ch("«Antropos» nimani anglatadi?", ["Inson", "Hayot", "Tosh"], ["Antropogen — inson bilan bog‘liq.", "Inson."], 32, "yunoncha “antropos” — odam"),
        ch("To‘g‘ri ketma-ketlikni toping.", ["Nobiogen → biogen → antropogen", "Biogen → nobiogen → antropogen", "Antropogen → biogen → nobiogen"], ["Avval hayot kam, keyin ko‘p, keyin inson.", "Nobiogen, biogen, antropogen."], 21, "uch bosqichga ajratiladi: nobiogen, biogen", fig="p021-uch-bosqich"),
        ch("Biogen bosqichning asosiy belgisi nima?", ["Tirik organizmlar rivojlandi", "Zavodlar qurildi", "Yer endi paydo bo‘ldi"], ["«Bio» — hayot.", "Organizmlar taraqqiy etdi."], 21, "asosiy xususiyati tirik organizmlarning taraqqiy"),
        ch("Birinchi tirik organizmlar qachon paydo bo‘lgan?", ["3,8–3,5 mlrd yil avval", "2 mln yil avval", "570 yil avval"], ["Ular nobiogen bosqichda ham bor edi.", "3,8–3,5 mlrd yil avval."], 21, "Tirik organizmlar 3,8–3,5 mlrd yil avval"),
    ])

lesson("Yer tarixi taqvimi",
    figures=[P("geoxronologiya", 22, "25,308,553,636"), P("hayot-yoli", 22, "28,668,595,836"),
             table("eralar", ["Era", "Davomi", "Nima bo‘lgan"], [["Arxey (Ar)", "1 mlrd yil", "Bakteriyalar paydo bo‘lgan"], ["Proterozoy (Pr)", "2 mlrd yil", "Yashil suvo‘tlar"], ["Paleozoy (Pz)", "330 mln yil", "Quruqlikda o‘simliklar, toshko‘mir"], ["Mezozoy (Mz)", "173 mln yil", "Dinozavrlar"], ["Kaynozoy (Kz)", "67 mln yil", "Yosh tog‘lar, inson"]]),
             table("davrlar", ["Era", "Davrlar", "Tog‘ burmalanishi"], [["Paleozoy", "Kembriy, Ordovik, Silur, Devon, Toshko‘mir, Perm", "Baykal, Kaledon, Gersin"], ["Mezozoy", "Trias, Yura, Bo‘r", "Mezozoy"], ["Kaynozoy", "Paleogen, Neogen, Antropogen", "Alp"]])],
    cards=[
        card("Geoxronologiya", "«Ge» — Yer, «xronos» — vaqt. Bu Yer tarixining taqvimi.", 22, "Yer paydo bo‘lganidan hozirgi vaqtgacha", fig="p022-geoxronologiya"),
        card("Besh era", "Arxey, proterozoy, paleozoy, mezozoy, kaynozoy. Biz kaynozoyda yashayapmiz.", 23, "Oddiy bakteriyalar, suvo‘tlar paydo bo‘lgan", fig="eralar", rule=True),
        card("Hayot suvdan chiqqan", "Avval bakteriyalar, keyin baliqlar, so‘ng quruqlikdagi o‘simlik va hayvonlar paydo bo‘lgan.", 23, "Quruqlikda tirik organizmlar, ayniqsa", fig="p022-hayot-yoli"),
        card("Era davrlarga bo‘linadi", "Masalan, mezozoy: trias, yura, bo‘r. Dinozavrlar shu erada yashagan.", 23, "Bahaybat dinozavrlar paydo bo‘lgan", fig="davrlar"),
        card("Keksa va yosh tog‘lar", "Paleozoyda ko‘tarilgan tog‘lar — keksa, kaynozoyda (Alp burmalanishida) ko‘tarilganlari — yosh.", 23, "Yosh tog‘lar, iqlim mintaqalari, tabiat zonalari", fig="davrlar"),
        card("Ikki eon", "Kriptozoy — arxey va proterozoy. Fanerozoy — paleozoy, mezozoy, kaynozoy.", 23, "Yerning yoshi ikkita eonga bo‘linadi"),
    ],
    examples=[
        ex("Dinozavrlar qachon yo‘qolgan?", "Mezozoy tugagach, kaynozoy boshlandi. U 67 mln yildan beri davom etyapti. Mezozoy qachon tugagan?", ["Kaynozoyning boshi — mezozoyning oxiri."], "67 mln yil avval", 23, "Kaynozoy (Kz) 67 mln yil", fig="eralar"),
        ex("Ko‘mir qayerdan?", "Toshko‘mir davri qaysi erada? Ko‘mir nimadan hosil bo‘lgan?", ["Toshko‘mir davri — paleozoyda.", "Qalin o‘rmonlar cho‘kib, ko‘mirga aylangan."], "Paleozoy; qadimgi o‘simliklardan", 23, "Toshko‘mir hosil bo‘lgan", fig="davrlar"),
    ],
    qs=[
        ch("Dinozavrlar qaysi erada yashagan?", ["Mezozoy", "Arxey", "Kaynozoy", "Paleozoy"], ["Trias, yura, bo‘r davrlari.", "Mezozoy."], 23, "Bahaybat dinozavrlar paydo bo‘lgan", fig="eralar"),
        ch("Yura davri qaysi eraga kiradi?", ["Mezozoy", "Paleozoy", "Kaynozoy"], ["Trias, yura, bo‘r.", "Mezozoy."], 23, "Trias (T) Yura", fig="davrlar"),
        ch("Eng qadimgi era qaysi?", ["Arxey", "Proterozoy", "Mezozoy"], ["Taqvim arxeydan boshlanadi.", "Arxey."], 23, "Arxey (Ar) 1 mlrd yil", fig="p022-geoxronologiya"),
        ch("Alp burmalanishida qanday tog‘lar ko‘tarilgan?", ["Yosh tog‘lar", "Keksa tog‘lar", "Hech qanday"], ["Kaynozoy — oxirgi era.", "Yosh tog‘lar."], 23, "Yosh tog‘lar, iqlim mintaqalari, tabiat zonalari", fig="davrlar"),
        num("Mezozoy 173 mln yil, kaynozoy 67 mln yil. Birga necha mln yil?", "240", ["173 + 67.", "240."], 23, "Mezozoy (Mz) 173 mln yil", unit="mln yil", variant=True),
        ch("Paleozoy qaysi eonga kiradi?", ["Fanerozoy", "Kriptozoy", "Antropogen"], ["Kriptozoy — arxey va proterozoy.", "Fanerozoy."], 23, "Kriptozoy eoni arxey va proterozoy"),
    ])

lesson("Litosfera va yer po‘sti",
    figures=[P("yer-posti", 24, "166,304,551,501"), P("moxorovichich", 24, "26,417,156,539")],
    cards=[
        card("Tosh qobiq", "Litosfera — yer po‘sti va mantiyaning ustki qattiq qismi.", 24, "Yerning qattiq, tosh qobig‘idir", fig="p024-yer-posti", rule=True),
        card("Moxo chegarasi", "Yer po‘sti bilan mantiya chegarasini 1909-yilda Moxorovichich topgan.", 24, "olimi Andriya Moxorovichich aniqlagan", fig="p024-moxorovichich"),
        card("Materik po‘sti", "Uch qatlam: cho‘kindi, granit, bazalt. Tekislikda 35–40 km, Himolayda 80 km gacha.", 24, "cho‘kindili, granitli va bazaltli qatlamdan", fig="p024-yer-posti"),
        card("Okean po‘sti", "Yupqa, unda granit qatlam yo‘q. Rasmda okean ostiga qarang.", 24, "Yer po‘stining tuzilishi va Moxo chegarasi", fig="p024-yer-posti"),
        card("Platforma", "Qadimgi, tinch, tekis joy. Kuchli zilzila va vulqon bo‘lmaydi. Masalan, Sharqiy Yevropa.", 24, "Platformalar relyefda tekisliklarga to‘g‘ri", rule=True),
        card("Geosinklinal", "Serharakat joy: zilzila, vulqon va tog‘lar shu yerda.", 24, "Yer po‘stining o‘ta serharakat hududlari"),
    ],
    examples=[
        ex("Qayerda qalinroq?", "Tekislik, Pomir va Himolayda yer po‘sti qalinligini kamdan ko‘pga joylang.", ["Tekislik 35–40 km.", "Pomir 60–70 km, Himolay 80 km gacha."], "Tekislik → Pomir → Himolay", 24, "Himolay tog‘larida esa 80 km ga boradi"),
        ex("Zavod qayerga?", "Zilzila xavfi kam joy kerak. Platformami yoki geosinklinal?", ["Platforma tinch va tekis.", "Geosinklinalda kuchli zilzila bo‘ladi."], "Platforma", 24, "kuchli zilzila va vulqon harakatlari kuzatilmaydi"),
    ],
    qs=[
        ch("Okean yer po‘stida qaysi qatlam yo‘q?", ["Granit", "Bazalt", "Cho‘kindi"], ["Rasmda granit okean ostida tugaydi.", "Granit qatlam."], 24, "Yer po‘stining tuzilishi va Moxo chegarasi", fig="p024-yer-posti"),
        ch("Yer po‘sti qayerda eng qalin?", ["Himolayda", "Okean ostida", "Tekislikda"], ["Baland tog‘ ostida qalin.", "Himolay — 80 km gacha."], 24, "Himolay tog‘larida esa 80 km ga boradi"),
        ch("Platforma relyefda nimaga to‘g‘ri keladi?", ["Tekislikka", "Baland tog‘ga", "Vulqonga"], ["U qadimgi va barqaror.", "Tekislikka."], 24, "Platformalar relyefda tekisliklarga to‘g‘ri"),
        ch("Moxo chegarasi nimalar orasida?", ["Yer po‘sti va mantiya", "Suv va havo", "Mantiya va yadro"], ["1909-yilda topilgan.", "Yer po‘sti bilan mantiya orasida."], 24, "olimi Andriya Moxorovichich aniqlagan", fig="p024-yer-posti"),
        ch("Geosinklinal mintaqaga nima xos?", ["Zilzila va vulqon", "Tinchlik", "Faqat tekislik"], ["U serharakat.", "Zilzila, vulqon, tog‘lar."], 24, "Yer po‘stining o‘ta serharakat hududlari"),
    ])

lesson("Materiklar suzadimi?",
    figures=[P("materiklar-siljishi", 25, "42,187,427,449"), P("litosfera-plitalari", 25, "88,560,488,780"), P("plita-harakatlari", 26, "28,94,162,478"), P("plitalar-toqnashishi", 26, "0,508,595,849"), P("plitalar-uzoqlashishi", 27, "0,508,595,849"), P("vegener", 24, "26,562,156,758")],
    cards=[
        card("Pangeya", "200 million yil avval barcha materiklar bitta edi — Pangeya. Keyin u Lavraziya va Gondvanaga, so‘ng oltita materikka bo‘lindi.", 25, "Pangeya materigi dastlab ikkiga", fig="p025-materiklar-siljishi"),
        card("Kim aytgan?", "1912-yilda Vegener. Undan 9 asr oldin Beruniy ham materiklar suzayotgan barglardek harakatda, degan.", 25, "suv sathidan suzib yurgan", fig="p024-vegener"),
        card("Plitalar", "Yer po‘sti yaxlit emas: 13 ta asosiy bo‘lak — litosfera plitalari. Yettitasi eng yirik.", 25, "Yer po‘stida 13 ta asosiy plita ajratiladi", fig="p025-litosfera-plitalari", rule=True),
        card("Nega siljiydi?", "Plitalar ostida yumshoq astenosfera bor. Plitalar uning ustida sekin siljiydi.", 26, "qatlamining yumshoq va elastik holatdagi", fig="p026-plita-harakatlari"),
        card("To‘qnashsa", "Tog‘ ko‘tariladi, vulqon otiladi, zilzila bo‘ladi. Bir plita ikkinchisi ostiga kirsa — chuqur cho‘kma.", 26, "to‘qnashgan chegaralariga to‘g‘ri keladi", fig="p026-plitalar-toqnashishi"),
        card("Uzoqlashsa", "Yoriqdan magma chiqib, yangi okean po‘sti hosil bo‘ladi. O‘rta okean tizmalari shunday paydo bo‘lgan.", 26, "Natijada ular orasida yangi okean po‘sti", fig="p027-plitalar-uzoqlashishi"),
    ],
    examples=[
        ex("Yapboz bo‘laklari", "Afrikaning g‘arbiy va Janubiy Amerikaning sharqiy qirg‘og‘i bir-biriga mos. Nega?", ["Ular bir vaqtlar bitta materik edi.", "Keyin ajralib, orasida Atlantika paydo bo‘ldi."], "Ikkisi ham Gondvananing bo‘lagi", 25, "Pangeya materigi dastlab ikkiga", fig="p025-materiklar-siljishi"),
        ex("Nega Yaponiyada zilzila ko‘p?", "Xaritadan plitalar chegarasini toping.", ["Yaponiya plitalar chegarasida.", "U yerda plitalar to‘qnashadi."], "Plitalar to‘qnashgan joyda turgani uchun", 25, "Litosfera plitalari to‘qnashish qismlarining", fig="p025-litosfera-plitalari"),
    ],
    qs=[
        ch("Yagona qadimgi materik qanday atalgan?", ["Pangeya", "Tetis", "Pantalassa"], ["Pantalassa va Tetis — okeanlar.", "Pangeya."], 25, "yagona Pangeya materigi parchalanib", fig="p025-materiklar-siljishi"),
        ch("Plitalar uzoqlashgan joyda nima hosil bo‘ladi?", ["O‘rta okean tizmasi", "Himolay kabi tog‘", "Cho‘l"], ["Yoriqdan magma ko‘tariladi.", "Yangi okean po‘sti va tizma."], 26, "Natijada ular orasida yangi okean po‘sti", fig="p027-plitalar-uzoqlashishi"),
        ch("Plitalar qaysi qatlam ustida siljiydi?", ["Astenosfera", "Yadro", "Troposfera"], ["U yumshoq.", "Astenosfera."], 26, "qatlamining yumshoq va elastik holatdagi"),
        ch("Materiklar siljishi g‘oyasini 1912-yilda kim ishlab chiqqan?", ["A. Vegener", "Magellan", "Eratosfen"], ["Bu g‘oya mobilizm deyiladi.", "Alfred Vegener."], 24, "Vegener “materiklarning siljishi”", fig="p024-vegener"),
        num("13 ta asosiy plitadan 7 tasi eng yirik. Qolgani nechta?", "6", ["13 − 7.", "6."], 25, "Yer po‘stida 13 ta asosiy plita ajratiladi", variant=True),
        ch("Vulqon va zilzilalar ko‘proq qayerda?", ["Plitalar chegarasida", "Plitalar o‘rtasida", "Qutblarda"], ["Chegarada plitalar to‘qnashadi.", "Plitalar chegarasida."], 26, "to‘qnashgan chegaralariga to‘g‘ri keladi", fig="p025-litosfera-plitalari"),
    ])

lesson("Relyef: tog‘ va tekisliklar",
    figures=[P("tog-turlari", 27, "38,85,567,366"), table("balandlik", ["Relyef", "Balandligi"], [["Pasttekislik", "0–200 m"], ["Qir", "200–500 m"], ["Past tog‘", "500–1 000 m"], ["O‘rtacha tog‘", "1 000–2 000 m"], ["O‘rtacha baland tog‘", "2 000–3 000 m"], ["Baland tog‘", "3 000 m dan yuqori"]])],
    cards=[
        card("Relyef", "Yer yuzasidagi barcha baland-pastliklar. Ularni ichki va tashqi kuchlar yaratadi.", 26, "ichki va tashqi kuchlarning hosilasidir", rule=True),
        card("Tog‘ ko‘pmi yoki tekislik?", "Quruqlikning 60 foizi tekislik, 40 foizi tog‘.", 26, "Tog‘lar quruqlikning 40% ini"),
        card("Balandlikka qarab nomlanadi", "Pasttekislik 200 m gacha, qir 500 m gacha, undan baland — tog‘.", 26, "200 m dan 500 m balandlikkacha bo‘lgan yerlar qirlar", fig="balandlik", rule=True),
        card("To‘rt xil tog‘", "Past, o‘rtacha, o‘rtacha baland va baland. 3 000 m dan yuqorisi — baland tog‘.", 26, "3000 m dan yuqorilari baland tog‘lar", fig="p027-tog-turlari"),
        card("Eng past va eng baland", "O‘lik dengiz sohili — minus 405 m, Jomolungma — 8 848 m.", 26, "eng baland nuqtasi 8 848 m ga"),
    ],
    examples=[
        ex("Balandliklar farqi", "Jomolungma 8 848 m, O‘lik dengiz sohili −405 m. Farq qancha?", ["Biri dengiz sathidan yuqori, biri past — qo‘shamiz.", "8 848 + 405 = 9 253."], "9 253 m", 26, "eng past nuqtasi –405 m ga (O‘lik dengiz)"),
        ex("Qaysi tog‘?", "Tog‘ balandligi 2 400 m. U qaysi guruhga kiradi?", ["Jadvaldan 2 000–3 000 m qatorini topamiz."], "O‘rtacha baland tog‘", 26, "3000 m dan yuqorilari baland tog‘lar", fig="balandlik"),
    ],
    qs=[
        ch("350 m balandlikdagi tekis yer nima deyiladi?", ["Qir", "Pasttekislik", "Past tog‘"], ["200–500 m.", "Qir."], 26, "200 m dan 500 m balandlikkacha bo‘lgan yerlar qirlar", fig="balandlik"),
        ch("Quruqlikning ko‘p qismi nima?", ["Tekislik", "Tog‘", "Botiq"], ["Tekislik 60%, tog‘ 40%.", "Tekislik."], 26, "Tog‘lar quruqlikning 40% ini"),
        ch("4 600 m li tog‘ qaysi guruhda?", ["Baland tog‘", "O‘rtacha tog‘", "Past tog‘"], ["3 000 m dan yuqori.", "Baland tog‘."], 26, "3000 m dan yuqorilari baland tog‘lar", fig="p027-tog-turlari"),
        ch("Dengiz sathidan past yer nima deyiladi?", ["Botiq", "Qir", "Plato"], ["Masalan, O‘lik dengiz sohili.", "Botiq yoki cho‘kma."], 26, "dengiz sathidan past yerlar"),
        num("Tog‘ etagi 700 m, cho‘qqisi 3 200 m. Cho‘qqi etakdan necha metr baland?", "2500", ["3 200 − 700.", "2 500."], 26, "3000 m dan yuqorilari baland tog‘lar", unit="m", variant=True),
    ])

lesson("Iqlimni nima belgilaydi?",
    figures=[P("iqlim-omillari", 28, "200,258,503,540"), table("havo", ["Havo massasi", "Xususiyati"], [["Ekvatorial", "Issiq va nam"], ["Tropik", "Issiq va quruq"], ["Mo‘tadil", "Iliq va nam"], ["Qutbiy (Arktika, Antarktika)", "Sovuq va quruq"]])],
    cards=[
        card("Iqlim nima?", "Bir joydagi ob-havoning ko‘p yillik odati. Bugungi yomg‘ir — ob-havo, har qish sovuq bo‘lishi — iqlim.", 28, "ko‘pyillik rejimi (holati) shu joyning iqlimi", rule=True),
        card("Omillar", "Geografik kenglik, havo massalari, relyef, yer yuzasi va okean oqimlari. Okeandan uzoqlik ham ta’sir etadi.", 28, "Iqlim hosil qiluvchi omillarga geografik kenglik", fig="p028-iqlim-omillari"),
        card("Kenglik", "Ekvatorda Quyosh tik turadi — issiq. Qutbga borgan sari nur yotiq tushadi — sovuq: +26 dan −10 °C gacha.", 28, "harorati 25–26 °C dan –10 °C gacha"),
        card("Havo massasi", "Xususiyati bir xil bo‘lgan ulkan havo. To‘rt turi bor.", 28, "katta hajmdagi havolari havo massasi", fig="havo", rule=True),
    ],
    examples=[
        ex("Ob-havo yoki iqlim?", "«Toshkentda yoz issiq va quruq» — bu nima?", ["Bir kunlik emas, har yili shunday."], "Iqlim", 28, "ko‘pyillik rejimi (holati) shu joyning iqlimi"),
        ex("Bir kenglik, ikki iqlim", "Bir xil kenglikdagi sohil salqin, materik ichi jazirama. Sabab?", ["Kenglik bir xil — demak, boshqa omil.", "Okean yozda havoni salqinlatadi."], "Okeandan uzoqlik", 28, "okean oqimlari ham iqlim", fig="p028-iqlim-omillari"),
    ],
    qs=[
        ch("Tropik havo qanday bo‘ladi?", ["Issiq va quruq", "Issiq va nam", "Sovuq va quruq"], ["Cho‘llar tropiklarda.", "Issiq va quruq."], 28, "tropik (issiq va quruq)", fig="havo"),
        ch("Ekvatordan qutbga tomon harorat nima bo‘ladi?", ["Pasayadi", "Ko‘tariladi", "O‘zgarmaydi"], ["Quyosh nuri yotiqroq tushadi.", "Pasayadi."], 28, "harorati 25–26 °C dan –10 °C gacha"),
        ch("Qaysi biri iqlim omili emas?", ["Aholi tili", "Relyef", "Okean oqimlari", "Kenglik"], ["Iqlimni tabiat omillari yaratadi.", "Aholi tili."], 28, "Iqlim hosil qiluvchi omillarga geografik kenglik", fig="p028-iqlim-omillari"),
        ch("«Bugun 12 °C, yomg‘ir» — bu nima?", ["Ob-havo", "Iqlim", "Relyef"], ["Bir kunlik holat.", "Ob-havo."], 28, "ko‘pyillik rejimi (holati) shu joyning iqlimi"),
        ch("Ekvatorial havo qanday?", ["Issiq va nam", "Sovuq va nam", "Issiq va quruq"], ["U yerda har kuni jala.", "Issiq va nam."], 28, "ekvatorial (issiq va nam)", fig="havo"),
    ])

lesson("Iqlim mintaqalari",
    figures=[P("iqlim-mintaqalari", 29, "40,437,497,775"), table("asosiy", ["Asosiy mintaqa", "Havosi", "Iqlimi"], [["Ekvatorial", "Ekvatorial", "Doim issiq, seryomg‘ir"], ["Tropik", "Tropik", "Yoz issiq, yomg‘ir kam"], ["Mo‘tadil", "Mo‘tadil", "To‘rt fasl"], ["Qutbiy", "Qutbiy", "Doim sovuq, muzlik"]]),
             table("oraliq", ["Oraliq mintaqa", "Yozda keladi", "Qishda keladi"], [["Subekvatorial", "Ekvatorial havo", "Tropik havo"], ["Subtropik", "Tropik havo", "Mo‘tadil havo"], ["Subarktika, subantarktika", "Mo‘tadil havo", "Qutbiy havo"]])],
    cards=[
        card("7 asosiy, 6 oraliq", "Yer yuzida 7 ta asosiy va 6 ta oraliq mintaqa bor. Ular ekvatorning ikki tomonida takrorlanadi.", 28, "tufayli Yer yuzida 7 ta asosiy", fig="p029-iqlim-mintaqalari", rule=True),
        card("Asosiy: bitta havo", "Asosiy mintaqada yil bo‘yi bitta havo massasi turadi.", 29, "bitta havo massasi hukmron", fig="asosiy"),
        card("Oraliq: havo almashadi", "Oraliq mintaqada yozda bir havo, qishda boshqasi keladi. «Sub» — yonida, ostida degani.", 29, "Oraliq mintaqalarda havo tiplari fasllar", fig="oraliq", rule=True),
        card("Sirli qoida", "Yozda issiqroq tomondagi havo keladi, qishda sovuqroq tomondagisi. Shuni bilsangiz, jadvalni yodlash shart emas.", 30, "Yozda ekvatorial havo massalari, qishda tropik", fig="oraliq"),
        card("Bizda qaysi?", "O‘zbekistonning ko‘p qismi mo‘tadil, janubi subtropik mintaqada. Mo‘tadil mintaqa 40° va 65° orasida.", 30, "40° va 65° kengliklari oralig‘idagi hududlarni", fig="p029-iqlim-mintaqalari"),
    ],
    examples=[
        ex("Jadvalsiz topamiz", "Subtropikda yozda va qishda qaysi havo turadi?", ["U tropik va mo‘tadil orasida.", "Yozda issiqrog‘i — tropik, qishda sovuqrog‘i — mo‘tadil."], "Yozda tropik, qishda mo‘tadil", 30, "Yozda issiq va quruq tropik havo hukmron", fig="oraliq"),
        ex("Mintaqani toping", "Yil bo‘yi +26 °C, yiliga 2 000 mm yomg‘ir. Qaysi mintaqa?", ["Fasl yo‘q, doim issiq va nam."], "Ekvatorial", 29, "Yiliga 1000–2000 mm yog‘in yog‘adi", fig="asosiy"),
    ],
    qs=[
        ch("To‘rt fasl aniq seziladigan mintaqa qaysi?", ["Mo‘tadil", "Ekvatorial", "Tropik"], ["Ekvatorda doim yoz.", "Mo‘tadil."], 29, "To‘rtta fasl aniq namoyon bo‘ladi", fig="asosiy"),
        ch("Subekvatorial mintaqada yoz qanday?", ["Seryomg‘ir", "Quruq", "Qorli"], ["Yozda ekvatorial nam havo keladi.", "Seryomg‘ir."], 30, "Yozda ekvatorial havo massalari kirib kelgani uchun", fig="oraliq"),
        ch("Oraliq mintaqa qaysi?", ["Subtropik", "Tropik", "Mo‘tadil"], ["«Sub» bilan boshlansa — oraliq.", "Subtropik."], 28, "subekvatorial, shimoliy va janubiy subtropik", fig="oraliq"),
        ch("Sahroi Kabir cho‘li qaysi mintaqada?", ["Tropik", "Ekvatorial", "Mo‘tadil"], ["Issiq va quruq havo.", "Tropik."], 30, "cho‘l iqlimi vujudga kelgan (Sahroi Kabir", fig="p029-iqlim-mintaqalari"),
        num("Jami nechta iqlim mintaqasi bor?", "13", ["7 asosiy + 6 oraliq.", "13."], 28, "tufayli Yer yuzida 7 ta asosiy"),
        ch("Subarktikada qishda qaysi havo turadi?", ["Qutbiy", "Mo‘tadil", "Tropik"], ["Qishda sovuqroq tomondagi havo keladi.", "Qutbiy (Arktika) havosi."], 29, "Yozda mo‘tadil, qishda qutbiy", fig="oraliq"),
    ])

lesson("Landshaftlar",
    figures=[P("geotizim", 31, "42,230,425,516"), P("tabiiy-landshaft", 31, "437,488,567,572"), P("oraliq-landshaft", 31, "439,593,567,672"), P("antropogen-landshaft", 31, "437,691,567,781")],
    cards=[
        card("Tabiat komponentlari", "Tog‘ jinsi, havo, suv, tuproq, o‘simlik, hayvon. Ular bir-biriga bog‘liq: biri o‘zgarsa, boshqasi ham o‘zgaradi.", 31, "Tabiat komponentlariga havo, relyef", fig="p031-geotizim"),
        card("Landshaft", "Relyefi, iqlimi va tabiati bir xil bo‘lgan yaxlit joy: o‘rmon, vodiy, qumtepa.", 31, "bitta relyef turi, bir xil iqlimi hamda", rule=True),
        card("Kattadan kichikka", "Geografik qobiq → materik va okeanlar → o‘lkalar → tabiat zonalari. Okeanda ham shunday: dengiz, qo‘ltiq, bo‘g‘iz.", 31, "Eng yirik tabiat kompleksi"),
        card("Tabiiy landshaft", "Inson tegmagan joy: Antarktida, baland tog‘lar.", 32, "insonlar tomonidan foydalanilmaydigan", fig="p031-tabiiy-landshaft"),
        card("O‘rtadagisi", "Tabiiy-antropogen: yaylov, lalmi yer. Tabiat bor, lekin inson ham foydalanadi.", 32, "Ularga yaylovlar, lalmikor yerlar kiradi", fig="p031-oraliq-landshaft"),
        card("Antropogen", "Inson o‘zgartirgan joy: shahar, paxta dalasi, bog‘.", 32, "Inson faoliyati ta‘sirida xususiyati", fig="p031-antropogen-landshaft"),
    ],
    examples=[
        ex("Zanjir", "O‘rmon kesildi. Boshqa komponentlarga nima bo‘ladi?", ["Tuproqni ildiz ushlamaydi — yuviladi.", "Hayvonlar ketadi, daryo loyqalanadi."], "Hammasi o‘zgaradi", 31, "o‘rmonlarni kesishi, yo‘llar qurishi", fig="p031-geotizim"),
        ex("Guruhlang", "Shahar, yaylov, Antarktida — qaysi landshaftlar?", ["Shahar — inson qurgan.", "Yaylov — oraliq, Antarktida — tabiiy."], "Antropogen, tabiiy-antropogen, tabiiy", 31, "ta‘siri darajasiga ko‘ra uch guruhga"),
    ],
    qs=[
        ch("Paxta dalasi qaysi landshaft?", ["Antropogen", "Tabiiy", "Okean landshafti"], ["Uni inson yaratgan.", "Antropogen."], 32, "Inson faoliyati ta‘sirida xususiyati"),
        ch("Eng yirik tabiat kompleksi qaysi?", ["Geografik qobiq", "Materik", "Tabiat zonasi"], ["Qolganlari uning ichida.", "Geografik qobiq."], 31, "Eng yirik tabiat kompleksi"),
        ch("Qaysi biri tabiat komponenti?", ["Tuproq", "Yo‘l", "Uy"], ["Yo‘l va uyni inson quradi.", "Tuproq."], 31, "Tabiat komponentlariga havo, relyef", fig="p031-geotizim"),
        ch("Lalmi dala va yaylov qaysi guruhga kiradi?", ["Tabiiy-antropogen", "Tabiiy", "Antropogen"], ["Ikkisining oralig‘i.", "Tabiiy-antropogen."], 32, "Ularga yaylovlar, lalmikor yerlar kiradi", fig="p031-oraliq-landshaft"),
        ch("Rasmda qaysi landshaft?", ["Antropogen", "Tabiiy", "Tabiiy-antropogen"], ["Binolar va yo‘llar bor.", "Antropogen."], 32, "Inson faoliyati ta‘sirida xususiyati", fig="p031-antropogen-landshaft"),
    ])

lesson("Kenglik zonalligi va balandlik mintaqalari",
    figures=[P("kenglik-zonalligi", 32, "57,310,553,622"), P("balandlik-mintaqalari", 33, "38,90,432,402"), P("ural-kavkaz", 33, "437,90,568,298")],
    cards=[
        card("Tabiat zonasi", "Harorati, namligi, tuprog‘i, o‘simlik va hayvoni bir xil bo‘lgan katta hudud. Nomi ko‘pincha o‘simlikdan olinadi.", 32, "bo‘lgan yirik geotizimlar tabiat zonasi", rule=True),
        card("Kenglik zonalligi", "Ekvatordan qutbga: ekvatorial o‘rmon, savanna, cho‘l, dasht, o‘rmon, tayga, tundra, arktika sahrosi.", 32, "Tabiat zonalarining bunday almashinishi", fig="p032-kenglik-zonalligi", rule=True),
        card("Sababi", "Ikki narsa: Quyosh issig‘i kamayadi va namlik har xil bo‘ladi.", 32, "issiqlik bilan namlik nisbatiga"),
        card("Tog‘da ham zonalar bor", "Yuqoriga har 100 m da 0,6 °C soviydi. Shuning uchun tog‘da zonalar belbog‘dek almashadi.", 32, "harorat (har 100 m da 0,6°C ga) pasayadi", fig="p033-balandlik-mintaqalari", rule=True),
        card("Qayerda ko‘proq?", "Tog‘ qancha baland va ekvatorga yaqin bo‘lsa, mintaqalar shuncha ko‘p. Kavkazda Uraldan ko‘proq.", 32, "Tog‘lar qancha baland bo‘lsa va ekvatorga", fig="p033-ural-kavkaz"),
    ],
    examples=[
        ex("Cho‘qqida necha daraja?", "Etakda +24 °C. 3 000 m yuqorida qancha?", ["3 000 : 100 = 30.", "30 × 0,6 = 18.", "24 − 18 = 6."], "+6 °C", 32, "harorat (har 100 m da 0,6°C ga) pasayadi"),
        ex("Ikki sayohat", "Biri ekvatordan qutbga yurdi, biri baland tog‘ga chiqdi. Nega ko‘rgan manzaralari o‘xshash?", ["Ikki yo‘lda ham havo soviydi.", "Tog‘da bu juda tez bo‘ladi."], "Ikkisida ham harorat pasayadi", 33, "tekisliklardagi zonalarga qaraganda tez almashinadi", fig="p033-balandlik-mintaqalari"),
    ],
    qs=[
        num("Etakda +30 °C. 2 000 m yuqorida necha daraja?", "18", ["20 × 0,6 = 12.", "30 − 12 = 18."], 32, "harorat (har 100 m da 0,6°C ga) pasayadi", unit="°C", variant=True),
        ch("Qutbga eng yaqin zona qaysi?", ["Arktika sahrosi", "Tayga", "Savanna"], ["Rasmning eng chetida, 80° atrofida.", "Arktika sahrosi."], 32, "Tabiat zonalarining bunday almashinishi", fig="p032-kenglik-zonalligi"),
        ch("Tabiat zonalarining nomi ko‘pincha nimadan olinadi?", ["O‘simlikdan", "Davlatdan", "Daryodan"], ["Tayga, savanna, dasht…", "O‘simlik qoplamidan."], 32, "nomlari ko‘proq o‘simlik qoplami bilan"),
        ch("Balandlik mintaqalari qayerda ko‘p?", ["Ekvatorga yaqin baland tog‘da", "Qutbdagi past tog‘da", "Tekislikda"], ["Pastda issiq, tepada muz.", "Ekvatorga yaqin baland tog‘da."], 32, "Tog‘lar qancha baland bo‘lsa va ekvatorga"),
        ch("Tog‘ga chiqqan sari bosim nima bo‘ladi?", ["Kamayadi", "Ortadi", "O‘zgarmaydi"], ["Ustimizda havo kamayadi.", "Kamayadi."], 32, "kamayadi, muayyan balandlikkacha yog‘in"),
        ch("Tog‘ning eng tepasida nima bo‘ladi?", ["Qor va muzliklar", "Cho‘l", "Keng bargli o‘rmon"], ["U yer eng sovuq.", "Qor va muzliklar."], 33, "Tog‘lardagi balandlik mintaqalari", fig="p033-balandlik-mintaqalari"),
    ])

lesson("Yer aholisi",
    figures=[P("aholi-zichligi", 35, "42,517,567,743"), P("irqlar", 34, "27,505,553,638"), table("aholi", ["Yil", "Aholi", "1 mlrd qo‘shilishi uchun"], [["1804", "1 mlrd", "—"], ["1927", "2 mlrd", "123 yil"], ["1960", "3 mlrd", "33 yil"], ["1974", "4 mlrd", "14 yil"], ["1987", "5 mlrd", "13 yil"], ["1999", "6 mlrd", "12 yil"], ["2011", "7 mlrd", "12 yil"], ["2022", "7,9 mlrd", "11 yil"]])],
    cards=[
        card("Hammamiz qayerdan?", "Insonning qadimgi vatani — Afrika va Janubi-g‘arbiy Osiyo. U yerdan odamlar butun Yerga tarqalgan.", 34, "insoniyatning qadimgi vatani Afrika"),
        card("Aholi tez ko‘paydi", "Ikkinchi milliard 123 yilda, keyingilari 11–14 yilda qo‘shildi.", 34, "Aholi soni 1 mlrd. kishiga ko‘payishi", fig="aholi"),
        card("Demografik portlash", "Aholining juda tez o‘sishi. U XX asrning 60-yillarida bo‘lgan.", 34, "ya‘ni aholining juda tez sur‘atlar bilan", rule=True),
        card("Irqlar", "Yevropeoid, mongoloid, negroid, avstraloid. Farq faqat tashqi ko‘rinishda, u turli iqlimda yashashdan kelib chiqqan. Hamma odam teng.", 34, "Irqiy belgilar inson zoti paydo bo‘lgandan keyin", fig="p034-irqlar"),
        card("Nega sohilda yashaymiz?", "Iqlim yumshoq, dengiz yo‘li arzon, port bor. Shuning uchun aholining ko‘pi sohilga yaqin.", 34, "dengiz va okean sohillariga yaqin masofada", fig="p035-aholi-zichligi"),
    ],
    examples=[
        ex("Xaritani o‘qiymiz", "Eng to‘q ranglar qayerda?", ["To‘q rang — zich aholi.", "Janubiy va Sharqiy Osiyo, Yevropa."], "Eng ko‘pi Osiyoda", 34, "Yer yuzi aholisi juda notekis joylashgan", fig="p035-aholi-zichligi"),
        ex("Qancha tezlashdi?", "2-milliard 123 yilda, 7-milliard 12 yilda qo‘shildi. Necha marta tez?", ["123 : 12 ≈ 10."], "Taxminan 10 marta", 34, "1927 2 mlrd. kishi 123 yil", fig="aholi"),
    ],
    qs=[
        ch("Aholi doimiy yashamaydigan materik qaysi?", ["Antarktida", "Avstraliya", "Afrika"], ["U muz bilan qoplangan.", "Antarktida."], 34, "Antarktidadan boshqa barcha materiklarga"),
        ch("Demografik portlash nima?", ["Aholining tez o‘sishi", "Vulqon otilishi", "Aholining kamayishi"], ["«Demos» — xalq.", "Aholining tez o‘sishi."], 34, "ya‘ni aholining juda tez sur‘atlar bilan"),
        ch("Aholi qaysi materikda eng ko‘p va zich?", ["Yevrosiyoda", "Avstraliyada", "Janubiy Amerikada"], ["Xitoy va Hindiston shu yerda.", "Yevrosiyo."], 34, "mamlakatlar Xitoy, Hindiston, AQSH", fig="p035-aholi-zichligi"),
        ch("Irqiy belgilar nima ta’sirida paydo bo‘lgan?", ["Tabiat va iqlim", "Kasb", "Til"], ["Odamlar turli iqlimga moslashgan.", "Tabiiy va iqlimiy sharoit."], 34, "bo‘lishiga avvalo tabiiy va iqlimiy sharoit"),
        num("Aholi 1999-yilda 6 mlrd, 2011-yilda 7 mlrd. Necha yilda 1 mlrd qo‘shilgan?", "12", ["2011 − 1999.", "12."], 34, "2011 7 mlrd. kishi 12 yil", unit="yil", fig="aholi"),
    ])

lesson("Inson tabiatni qanday o‘zgartiryapti?",
    figures=[P("ormon-kesilishi", 35, "437,94,567,176"), P("havo-ifloslanishi", 35, "437,182,567,267"), P("antropogen-landshaft", 31, "437,691,567,781")],
    cards=[
        card("Dalalar", "Ekin va chorva uchun katta yer kerak. Yer haydalgach, yovvoyi o‘simliklar kamayadi.", 35, "Qishloq xo‘jaligi tabiat komplekslarini"),
        card("Ortiqcha suv — sho‘r yer", "Issiq o‘lkada ortiqcha sug‘orilsa, suv bug‘lanadi, tuz tuproqda qoladi.", 35, "ortiqcha sug‘orish tuproqning sho‘r bosishiga", rule=True),
        card("O‘rmonlar kesilyapti", "O‘rmon kamaysa, tuproq yuviladi, hayvonlar uysiz qoladi.", 35, "natijasida o‘rmonlar maydoni", fig="p035-ormon-kesilishi"),
        card("Sanoat", "Gaz havoga, chiqindi tuproq va suvga tushadi. Bu sog‘liqqa ham zarar.", 35, "Gazsimon moddalar atmosferaga", fig="p035-havo-ifloslanishi"),
        card("Shaharlar o‘sadi", "Uy, zavod, yo‘l uchun yangi yer kerak bo‘ladi.", 35, "Shaharlarning o‘sishi uylar, sanoat", fig="p031-antropogen-landshaft"),
    ],
    examples=[
        ex("Dala nega oqardi?", "Dehqon har kuni ko‘p suv quydi. Yil oxirida yer oq bo‘lib qoldi.", ["Suv bug‘landi, tuzi qoldi.", "Yechim: tomchilatib sug‘orish."], "Tuproq sho‘rlangan", 35, "ortiqcha sug‘orish tuproqning sho‘r bosishiga"),
        ex("Zanjirni davom ettiring", "Zavod tutuni → … → kasallik. O‘rtada nima bor?", ["Tutun havoni ifloslaydi.", "Odam shu havodan nafas oladi."], "Havo ifloslanishi", 35, "ifloslanishi kishilar sog‘ligiga", fig="p035-havo-ifloslanishi"),
    ],
    qs=[
        ch("Ortiqcha sug‘orish nimaga olib keladi?", ["Tuproq sho‘rlanishiga", "Tog‘ paydo bo‘lishiga", "Yer unumdor bo‘lishiga"], ["Suv ketadi, tuz qoladi.", "Sho‘rlanishga."], 35, "ortiqcha sug‘orish tuproqning sho‘r bosishiga"),
        ch("O‘rmonlar nega kamayyapti?", ["Ko‘p kesilgani uchun", "Quyosh yo‘qligi uchun", "Dengiz ko‘paygani uchun"], ["Daraxt yog‘och va yer uchun kesiladi.", "Kesilgani uchun."], 35, "natijasida o‘rmonlar maydoni", fig="p035-ormon-kesilishi"),
        ch("Gazsimon chiqindilar avval qayerga tushadi?", ["Atmosferaga", "Mantiyaga", "Okean tubiga"], ["Gaz — havoga.", "Atmosfera."], 35, "Gazsimon moddalar atmosferaga", fig="p035-havo-ifloslanishi"),
        ch("Tabiat komplekslarini ayniqsa kuchli o‘zgartiradigan soha qaysi?", ["Qishloq xo‘jaligi", "Sport", "Kutubxona"], ["Katta maydon haydaladi.", "Qishloq xo‘jaligi."], 35, "Qishloq xo‘jaligi tabiat komplekslarini"),
        ch("Qaysi ish tabiatga foydali?", ["Daraxt ekish", "Suvni ortiqcha quyish", "Chiqindini daryoga tashlash"], ["O‘rmon tuproq va havoni asraydi.", "Daraxt ekish."], 35, "Atrof-muhitning ifloslanishi"),
    ])
sys.exit(finish())
