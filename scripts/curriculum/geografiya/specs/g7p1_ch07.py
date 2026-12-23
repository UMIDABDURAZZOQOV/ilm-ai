import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B, O = "geografiya-7/", "geografiya-6/"
start("geo-uz-g7-p1", 7, "Yevrosiyo", "grade7/g7p1-ch07-yevrosiyo.json", first=68)
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
yev = ours(O + "m-yevrosiyo.webp")
tab = P("yevrosiyo-tabiiy", 148, "r1", 90)
iqx = P("yevrosiyo-iqlim", 152, "r1", 90)
hav = P("yevrosiyo-havzalar", 157, "r1", 90)
zon = P("yevrosiyo-zonalar", 162, "r1", 90)
olk = P("yevrosiyo-olkalar", 165, "43,352,567,754")

lesson("Yevrosiyo: geografik o‘rni",
    figures=[P("yevrosiyo-chekka", 146, "56,389,551,790"), yev],
    cards=[
        card("Eng katta materik", "Maydoni 54,6 mln km². Quruqlikning uchdan bir qismi — Yevrosiyo.", 143, "Yer yuzidagi quruqlik maydonining 1/3 qismini", fig="m-yevrosiyo"),
        card("Ikki qit’a", "Yevropa — 10 mln km², Osiyo — 44,6 mln km². Ular bitta materikda.", 143, "Yevropa (maydoni 10 mln km²) va Osiyodan", fig="m-yevrosiyo", rule=True),
        card("Chegara qayerda?", "Ural tog‘ining sharqiy etagi, Emba daryosi, Kaspiyning shimoli, Kuma-Manich botig‘i.", 143, "Ural tog‘larining sharqiy etaklari", fig="p146-yevrosiyo-chekka", rule=True),
        card("To‘rt chekka nuqta", "Shimolda Chelyuskin, janubda Piay, g‘arbda Rok, sharqda Dejnyov burni.", 143, "Chelyuskin burni, janubiy — Piay burni", fig="p146-yevrosiyo-chekka", rule=True),
        card("Qo‘shnilari", "Sharqda Bering bo‘g‘izi Amerikadan, g‘arbda Gibraltar Afrikadan ajratadi.", 143, "g‘arbda Gibraltar bo‘g‘izi uni Afrikadan", fig="m-yevrosiyo"),
        card("Rekordlar", "Eng baland tog‘ — 8 848 m, eng chuqur ko‘l — Baykal, eng katta ko‘l — Kaspiy. Hammasi shu yerda.", 143, "va eng katta ko‘li bor (Kaspiy)"),
    ],
    examples=[
        ex("Yig‘indini tekshiring", "Yevropa 10, Osiyo 44,6 mln km². Birga qancha?", ["10 + 44,6 = 54,6."], "54,6 mln km²", 143, "Yevropa (maydoni 10 mln km²) va Osiyodan", fig="m-yevrosiyo"),
        ex("Qaysi yarimshar?", "Piay burni ekvatorga juda yaqin, lekin shimolida. Materik qaysi yarimsharda?", ["Eng janubiy nuqta ham ekvatordan shimolda."], "Shimoliy yarimsharda", 143, "butunlay shimoliy yarimsharda joylashgan", fig="p146-yevrosiyo-chekka"),
    ],
    qs=[
        ch("Yevropa va Osiyo chegarasi qaysi tog‘dan o‘tadi?", ["Ural", "Himolay", "Alp"], ["Chegara Uralning sharqiy etagidan boshlanadi.", "Ural."], 143, "Ural tog‘larining sharqiy etaklari", fig="p146-yevrosiyo-chekka"),
        ch("Eng shimoliy nuqta qaysi?", ["Chelyuskin burni", "Piay burni", "Rok burni", "Dejnyov burni"], ["Piay — janub, Rok — g‘arb, Dejnyov — sharq.", "Chelyuskin."], 143, "Chelyuskin burni, janubiy — Piay burni", fig="p146-yevrosiyo-chekka"),
        ch("Yevrosiyoni Afrikadan nima ajratadi?", ["Gibraltar bo‘g‘izi", "Bering bo‘g‘izi", "Panama kanali"], ["Bering — Amerika tomonda.", "Gibraltar."], 143, "g‘arbda Gibraltar bo‘g‘izi uni Afrikadan", fig="m-yevrosiyo"),
        ch("Dunyodagi eng katta ko‘l qaysi?", ["Kaspiy", "Baykal", "Viktoriya"], ["Baykal — eng chuquri.", "Kaspiy — eng kattasi."], 143, "va eng katta ko‘li bor (Kaspiy)"),
        num("Osiyo 44,6, Yevropa 10 mln km². Osiyo necha mln km² katta?", "34.6", ["44,6 − 10.", "34,6."], 143, "Yevropa (maydoni 10 mln km²) va Osiyodan", unit="mln km²", variant=True),
        ch("«Osiyo» so‘zi nimadan kelgan?", ["Osu — sharq", "Yerep — g‘arb", "Ural — tog‘"], ["Yerep — Yevropa, ya’ni g‘arb.", "Osu — sharq."], 143, "Yerep — g‘arb, Osiyo atamasi esa Osu"),
    ])

lesson("Yevrosiyoni kim o‘rgangan?",
    figures=[P("marko-polo", 145, "r1"), P("bobur", 145, "r2"), P("semyonov", 146, "r1"), P("yevrosiyo-organilishi", 144, "r1|0,0,38,0", 90)],
    cards=[
        card("Qadimgi olimlar", "Eratosfen va Ptolemey ilk xaritalarni tuzgan. Gerodot va Strabon yerlarni tasvirlab yozgan.", 143, "Eratosfen va Ptolemey tuzgan xaritalarda"),
        card("Xorazmiy", "70 ga yaqin olim bilan «Dunyo xaritalari»ni tuzgan. «Yerning surati» kitobini yozgan.", 143, "70 ga yaqin olimlar “Dunyo xaritalari”ni"),
        card("Beruniy qonuni", "Daryo tez oqsa — katta tosh, sekin oqsa — mayda qum olib keladi. Buni Beruniy Amudaryoda topgan.", 143, "suv oqimining tezligiga to‘g‘ri proporsional", rule=True),
        card("Marko Polo", "Italiyadan Xitoygacha borgan. Xitoyda 17 yil yashab, dengiz orqali qaytgan.", 145, "Xitoyda 17 yil yashagan", fig="p145-marko-polo"),
        card("Bobur va Samarqandiy", "Bobur «Boburnoma»da O‘rta Osiyo, Afg‘oniston va Hindistonni tasvirlagan. Abdurazzoq Samarqandiy Hindistonda elchi bo‘lgan.", 145, "Uning “Boburnoma” asaridagi", fig="p145-bobur"),
        card("Semyonov-Tyanshanskiy", "Yevropaliklardan birinchi bo‘lib Markaziy Tyanshanga kelgan. Familiyasiga tog‘ nomi qo‘shilgan.", 146, "Tyanshanskiy deb atalish huquqini oldi", figs=["p146-semyonov", "p144-yevrosiyo-organilishi"]),
    ],
    examples=[
        ex("Beruniy qonuni ishda", "Tog‘da daryo katta toshlar olib keladi, tekislikda faqat loyqa. Nega?", ["Tog‘da suv tez oqadi.", "Tekislikda oqim sekinlashadi, og‘ir tosh cho‘kadi."], "Oqim tezligi har xil bo‘lgani uchun", 143, "suv oqimining tezligiga to‘g‘ri proporsional"),
        ex("Borish va qaytish", "Marko Polo xaritada qizil va yashil yo‘l bilan ko‘rsatilgan. Qaysi biri dengizdan o‘tadi?", ["Qizil — borish, quruqlikdan.", "Yashil — qaytish, okean bo‘ylab."], "Yashil — qaytish yo‘li", 145, "Eron orqali vataniga qaytib borgan", fig="p145-marko-polo"),
    ],
    qs=[
        ch("Marko Polo qaysi davlatga borgan?", ["Xitoy", "Avstraliya", "Braziliya"], ["U yerda 17 yil yashagan.", "Xitoy."], 145, "Xitoyda 17 yil yashagan", fig="p145-marko-polo"),
        ch("Beruniy qonuni nima haqida?", ["Daryo tezligi va olib kelgan jinsi", "Yulduzlar soni", "Shamol yo‘nalishi"], ["Tez oqim katta tosh keltiradi.", "Tezlik va jins massasi."], 143, "suv oqimining tezligiga to‘g‘ri proporsional"),
        ch("«Yerning surati» kitobini kim yozgan?", ["Xorazmiy", "Bobur", "Marko Polo"], ["Arabcha nomi «Kitob surat ul-arz».", "Xorazmiy."], 143, "Xorazmiy “Kitob surat ul-arz”"),
        ch("Markaziy Tyanshanni qaysi yevropalik birinchi o‘rgangan?", ["Semyonov-Tyanshanskiy", "Kolumb", "Gudzon"], ["Unga tog‘ nomi berilgan.", "Semyonov-Tyanshanskiy."], 146, "Tyanshanskiy deb atalish huquqini oldi", fig="p146-semyonov"),
        ch("«Sayyoh olimlar» kitobi kim haqida?", ["O‘rta osiyolik olimlar", "Yevropa shohlari", "Kemasozlar"], ["Uni H. Hasanov yozgan.", "O‘rta osiyolik allomalar haqida."], 145, "Hasanov “Sayyoh olimlar” asarida"),
    ])

lesson("Yevrosiyo qanday tuzilgan? Boyliklari",
    figures=[P("olovli-halqa", 147, "83,551,384,776"), tab],
    cards=[
        card("Bo‘laklardan yig‘ilgan", "Materik turli yoshdagi platformalardan iborat: Sharqiy Yevropa, Sibir, Xitoy, Hindiston, Tarim.", 147, "Eng qadimgi qismlari Sharqiy Yevropa", fig="p148-yevrosiyo-tabiiy"),
        card("Ikki faol mintaqa", "Alp-Himolay va Tinch okean «olovli halqasi». Bu yerda zilzila va vulqon ko‘p.", 147, "Hozirgi paytda Yevrosiyo materigida ikkita faol", fig="p147-olovli-halqa", rule=True),
        card("Bizda nega zilzila bo‘ladi?", "O‘zbekiston Alp-Himolay mintaqasi yonida. Toshkentda 1966-yilda kuchli zilzila bo‘lgan.", 147, "Toshkent — 1966", fig="p148-yevrosiyo-tabiiy"),
        card("Rudalar", "Temir, oltin, olmos magmatik va metamorfik jinslarda. Olmos Yoqutiston va Hindistonda ko‘p.", 147, "Markaziy Yoqutiston, Hindiston yarimorolida olmos"),
        card("Neft va gaz", "Cho‘kindi jinslar qatlamida bo‘ladi. Zaxirasi bo‘yicha Yevrosiyo birinchi.", 147, "Cho‘kindi jinslar qatlamlarida asosan neft", fig="p148-yevrosiyo-tabiiy", rule=True),
    ],
    examples=[
        ex("Neftmi yoki oltinmi?", "Tekislikda qalin cho‘kindi jins topildi. Bu yerdan nima qidirasiz?", ["Oltin — magmatik jinsda.", "Neft va gaz — cho‘kindi jinsda."], "Neft va gaz", 147, "Cho‘kindi jinslar qatlamlarida asosan neft", fig="p148-yevrosiyo-tabiiy"),
        ex("Xavfli joy", "Yaponiya va Moskva. Qaysida zilzila ko‘p?", ["Yaponiya «olovli halqa»da.", "Moskva qadimgi platformada."], "Yaponiyada", 147, "Hozirgi paytda Yevrosiyo materigida ikkita faol", fig="p147-olovli-halqa"),
    ],
    qs=[
        ch("Yevrosiyodagi ikki faol mintaqa qaysi?", ["Alp-Himolay va «olovli halqa»", "Ural va Sibir", "Dekan va Arabiston"], ["Zilzila shu yerlarda ko‘p.", "Alp-Himolay va Tinch okean halqasi."], 147, "Hozirgi paytda Yevrosiyo materigida ikkita faol", fig="p147-olovli-halqa"),
        ch("Neft qaysi jinslarda bo‘ladi?", ["Cho‘kindi", "Magmatik", "Metamorfik"], ["U qadimgi organizmlardan hosil bo‘lgan.", "Cho‘kindi jinslarda."], 147, "Cho‘kindi jinslar qatlamlarida asosan neft"),
        ch("Etna va Vezuviy nima?", ["Harakatdagi vulqonlar", "Daryolar", "Cho‘llar"], ["Ular O‘rta dengiz yonida.", "Vulqonlar."], 147, "Etna, Stromboli, Vezuviy kabi harakatdagi"),
        ch("Qaysi biri qadimgi platforma?", ["Sibir", "Himolay", "Alp"], ["Himolay va Alp — yosh tog‘lar.", "Sibir platformasi."], 147, "Eng qadimgi qismlari Sharqiy Yevropa"),
        ch("Olmos qayerda ko‘p?", ["Yoqutistonda", "Yevropa tekisligida", "Kaspiyda"], ["U Sibirning sharqida.", "Yoqutistonda."], 147, "Markaziy Yoqutiston, Hindiston yarimorolida olmos"),
    ])

lesson("Yevrosiyo tog‘lari va tekisliklari",
    figures=[P("jomolungma", 150, "192,94,554,311"), P("klyuchi", 149, "43,206,536,677"), tab,
             table("toglar", ["Yoshi", "Misol"], [["Qadimgi", "Ural, Dekan"], ["Yoshargan", "Tyanshan, Oltoy"], ["Eng yosh", "Alp, Kavkaz, Pomir, Himolay"]])],
    cards=[
        card("Yarmi tog‘", "Tog‘lar materikning 50 foizini egallaydi. Ular plitalar to‘qnashgan joyda ko‘tarilgan.", 149, "Tog‘lar materik maydonining 50% qismini", fig="p148-yevrosiyo-tabiiy"),
        card("Uch xil yosh", "Ural — qadimgi, past. Tyanshan — yoshargan. Alp, Kavkaz, Pomir — eng yosh va baland.", 149, "Yoshargan tog‘larga Tyanshan, Oltoy", fig="toglar", rule=True),
        card("Dunyoning tomi", "Himolaydagi Jomolungma — 8 848 m. 1998-yilda Rustam Rajabov birinchi o‘zbekistonlik bo‘lib unga chiqqan.", 149, "alpinist Rustam Rajabov zabt etgan", fig="p150-jomolungma"),
        card("Klyuchi Sopkasi", "Materikning eng baland harakatdagi vulqoni, 4 750 m. U Kamchatkada.", 149, "Klyuchi Sopkasidir — 4750 m", fig="p149-klyuchi"),
        card("Eng past joy", "O‘lik dengiz sohili dengiz sathidan 405 m past. Bu butun quruqlikdagi eng past nuqta.", 150, "O‘lik dengizidir (–405 m)", fig="p148-yevrosiyo-tabiiy"),
        card("Tekisliklar", "Keksa platformada: Sharqiy Yevropa, Sharqiy Sibir. Yosh platformada: G‘arbiy Sibir, Turon.", 150, "G‘arbiy Sibir, Hind-Gang va Turon pasttekisliklari", fig="p148-yevrosiyo-tabiiy"),
    ],
    examples=[
        ex("Balandlik farqi", "Jomolungma 8 848 m, O‘lik dengiz −405 m. Farqi necha metr?", ["8 848 + 405 = 9 253."], "9 253 m", 150, "O‘lik dengizidir (–405 m)", fig="p150-jomolungma"),
        ex("Nega Ural past?", "Ural 2 km ga ham yetmaydi, Himolay 8 km dan baland. Nega?", ["Ural juda qadimgi, uzoq yemirilgan.", "Himolay hali ham ko‘tarilyapti."], "Ural qari, Himolay yosh", 149, "eng keksa qadimgi tog‘lardir", fig="toglar"),
    ],
    qs=[
        ch("Qaysi tog‘ eng qadimgi?", ["Ural", "Himolay", "Alp"], ["Alp va Himolay — yosh.", "Ural."], 149, "eng keksa qadimgi tog‘lardir", fig="toglar"),
        ch("Jomolungma qaysi tog‘da?", ["Himolay", "Kavkaz", "Tyanshan"], ["Balandligi 8 848 m.", "Himolayda."], 149, "eng baland nuqtasi Himolay tizmasidagi", fig="p150-jomolungma"),
        ch("Quruqlikdagi eng past joy?", ["O‘lik dengiz sohili", "Ajal vodiysi", "Turon pasttekisligi"], ["Ajal vodiysi — −86 m.", "O‘lik dengiz — −405 m."], 150, "O‘lik dengizidir (–405 m)"),
        ch("Turon pasttekisligi qanday platformada?", ["Yosh", "Eng keksa", "Vulqonli"], ["Sharqiy Yevropa — keksa.", "Turon — yosh, cho‘kindi bilan qoplangan."], 150, "G‘arbiy Sibir, Hind-Gang va Turon pasttekisliklari", fig="p148-yevrosiyo-tabiiy"),
        ch("Klyuchi Sopkasi nima?", ["Vulqon", "Ko‘l", "Cho‘l"], ["U Kamchatkada.", "Harakatdagi vulqon."], 149, "Klyuchi Sopkasidir — 4750 m", fig="p149-klyuchi"),
        ch("Baland tog‘lar qanday paydo bo‘lgan?", ["Plitalar to‘qnashganda", "Shamol qum uyganda", "Daryo toshganda"], ["To‘qnashgan yer burmalanadi va ko‘tariladi.", "Plitalar to‘qnashuvi."], 149, "litosfera plitalarining o‘zaro to‘qnashgan"),
    ])

lesson("Yevrosiyo iqlimi nega har xil?",
    figures=[iqx, P("oymyakon-1", 151, "43,312,194,461"), P("oymyakon-2", 151, "196,312,425,461"), P("qish", 153, "0,328,595,842")],
    cards=[
        card("Uch sabab", "Iqlimga kenglik, okean va relyef ta’sir qiladi. Yevrosiyo ulkan, shuning uchun farq ham katta.", 151, "Yevrosiyoning iqlimi boshqa materiklar iqlimiga qaraganda", fig="p152-yevrosiyo-iqlim", rule=True),
        card("Sovuqlik qutbi", "Oymyakonda −71 °C kuzatilgan. Odam yashaydigan joylar ichida eng sovug‘i shu.", 151, "Shimoliy yarimsharning “sovuqlik qutbi”", figs=["p151-oymyakon-1", "p151-oymyakon-2"]),
        card("Atlantika isitadi", "G‘arbdan iliq va nam havo keladi. G‘arbiy Yevropada qish iliq, yoz salqin.", 151, "Atlantika okeanidan keladigan iliq va nam", fig="p152-yevrosiyo-iqlim"),
        card("Sharqqa borsak", "Okean uzoqlashadi, yomg‘ir kamayadi. Yoz issiqroq, qish sovuqroq bo‘ladi. Bu — kontinental iqlim.", 151, "iqlimning kontinentalligi orta boradi", figs=["p152-yevrosiyo-iqlim", "p153-qish"], rule=True),
        card("Musson", "Yozda Tinch okeandan yomg‘ir keladi. Cherrapunja qishlog‘iga yiliga 12 000 mm dan ko‘p yog‘adi.", 151, "yozgi musson shamollari", fig="p152-yevrosiyo-iqlim"),
        card("Tog‘ — devor", "Himolay, Tyanshan, Kavkaz sovuq shamolni janubga o‘tkazmaydi. Tibet va Pomirda esa qish qattiq.", 153, "shimoldan keladigan sovuq shamollarning janubga", fig="p152-yevrosiyo-iqlim"),
    ],
    examples=[
        ex("London va Oymyakon", "Londonda qish 0 °C atrofida, Oymyakonda −48 °C. Nega?", ["London Atlantika yonida — iliq havo keladi.", "Oymyakon okeandan uzoqda."], "London okean yonida, Oymyakon materik ichida", 151, "Atlantika okeanidan keladigan iliq va nam", fig="p152-yevrosiyo-iqlim"),
        ex("Yillik farqni toping", "Shaharda iyul +30 °C, yanvar −20 °C. Farqi qancha? Iqlimi qanday?", ["30 + 20 = 50 °C.", "Farq juda katta."], "50 °C — kontinental iqlim", 151, "qish va yoz oylarining haroratlari"),
    ],
    qs=[
        ch("Shimoliy yarimsharning sovuqlik qutbi qayer?", ["Oymyakon", "Cherrapunja", "Tibet"], ["U yerda −71 °C bo‘lgan.", "Oymyakon."], 151, "Shimoliy yarimsharning “sovuqlik qutbi”", fig="p151-oymyakon-1"),
        ch("Eng ko‘p yomg‘ir qayerda yog‘adi?", ["Cherrapunjada", "Oymyakonda", "Arabistonda"], ["Musson nam havo keltiradi.", "Cherrapunja, Hindiston."], 151, "Hindistondagi Cherrapunja qishlog‘idir"),
        ch("G‘arbiy Yevropada qish nega iliq?", ["Atlantikadan iliq havo keladi", "Ekvatorga yaqin", "Cho‘l bor"], ["Okean asta soviydi.", "Undan iliq havo esadi."], 151, "Atlantika okeanidan keladigan iliq va nam", fig="p152-yevrosiyo-iqlim"),
        ch("Kontinental iqlim belgisi?", ["Yozi issiq, qishi sovuq", "Yil bo‘yi bir xil", "Doim yomg‘ir"], ["Okeandan uzoqda farq katta.", "Yozi issiq, qishi sovuq."], 151, "iqlimning kontinentalligi orta boradi"),
        ch("Himolay iqlimga qanday ta’sir qiladi?", ["Sovuq shamolni to‘sadi", "Yomg‘ir keltiradi", "Okeanni isitadi"], ["Tog‘ g‘arbdan sharqqa cho‘zilgan.", "Shimol shamoli janubga o‘tolmaydi."], 153, "shimoldan keladigan sovuq shamollarning janubga"),
        ch("Musson yozda qayerdan esadi?", ["Okeandan quruqlikka", "Quruqlikdan okeanga", "Qutbdan"], ["Yozda quruqlik tez isiydi.", "Nam havo okeandan keladi."], 151, "yozgi musson shamollari"),
    ])

lesson("Sovuq va mo‘tadil mintaqalar",
    figures=[iqx, P("motadil-tabiat", 154, "r1"), P("subarktika", 155, "r1"),
             table("sovuq", ["Mintaqa", "Yozi", "Qishi"], [["Arktika", "+1…+3 °C", "−40 °C"], ["Subarktika", "+4…+14 °C", "uzoq va sovuq"], ["Mo‘tadil (g‘arbda)", "+15…+20 °C", "0 °C atrofida"]])],
    cards=[
        card("Hamma iqlim bor", "Yevrosiyo — barcha iqlim mintaqalari bor yagona materik.", 154, "barcha iqlim mintaqalari", fig="p152-yevrosiyo-iqlim", rule=True),
        card("Arktika", "Quyosh past turadi va yerni isitolmaydi. Yozi +1…+3 °C, qishi −40 °C.", 154, "Harorat yoz oylarida ham past", fig="sovuq"),
        card("Subarktika", "Yozi salqin, bulut ko‘p, shamol sovuq. Yiliga 200–400 mm yog‘in.", 154, "Bu yerga 200–400 mm atrofida", figs=["p155-subarktika", "sovuq"]),
        card("Mo‘tadil — eng kattasi", "Atlantikadan Tinch okeangacha cho‘zilgan. To‘rt fasl aniq seziladi.", 154, "Yevrosiyoning eng katta qismini", fig="p154-motadil-tabiat"),
        card("Mo‘tadilning to‘rt turi", "Dengiz, mo‘tadil-kontinental, kontinental va musson. Okeanga yaqinlik farq qildiradi.", 154, "kontinental va musson iqlim tiplari", fig="p152-yevrosiyo-iqlim", rule=True),
    ],
    examples=[
        ex("Qaysi tur?", "Yozda ko‘p yomg‘ir, qishi quruq. Joy Tinch okean bo‘yida. Qaysi iqlim turi?", ["Yozda shamol okeandan esadi.", "Qishda quruqlikdan esadi."], "Musson", 154, "sharqiy qismidagi Tinch okean sohillarida musson", fig="p152-yevrosiyo-iqlim"),
        ex("Quyosh bor, issiq yo‘q", "Arktikada yozda quyosh oylab botmaydi. Nega baribir sovuq?", ["Quyosh juda past turadi.", "Nuri qiya tushadi, muz esa uni qaytaradi."], "Nur qiya tushgani uchun", 154, "quruqlik yuzasini isita olmaydi"),
    ],
    qs=[
        ch("Eng katta iqlim mintaqasi qaysi?", ["Mo‘tadil", "Arktika", "Ekvatorial"], ["U ikki okean orasida cho‘zilgan.", "Mo‘tadil."], 154, "Yevrosiyoning eng katta qismini", fig="p152-yevrosiyo-iqlim"),
        ch("Atlantika bo‘yida mo‘tadil iqlimning qaysi turi?", ["Dengiz", "Musson", "Kontinental"], ["Qishi yumshoq, yozi salqin.", "Dengiz iqlimi."], 154, "iliq havo massalarining ta‘siri tufayli qish yumshoq"),
        ch("Arktikada yog‘in qanday yog‘adi?", ["Qor bo‘lib", "Iliq jala bo‘lib", "Faqat do‘l bo‘lib"], ["Harorat juda past.", "Qor."], 154, "50–100 mm atrofida qor shaklida"),
        ch("Iyuli +10 °C, bulutli va shamolli. Qaysi mintaqa?", ["Subarktika", "Arktika", "Tropik"], ["Jadvalda subarktika yozi +4…+14 °C.", "Subarktika."], 154, "Yoz oylarida o‘rtacha harorat +4 °C dan", fig="sovuq"),
        ch("Musson sohilida yomg‘ir qachon ko‘p?", ["Yozda", "Qishda", "Hech qachon"], ["90 foizi aprel–noyabrda.", "Asosan yozda."], 154, "Yog‘ingarchilik asosan yoz oylarida"),
    ])

lesson("Issiq mintaqalar",
    figures=[iqx, P("ekvatorial", 155, "r7"),
             table("issiq", ["Mintaqa", "Qayerda", "Belgisi"], [["Subtropik", "O‘rta dengizdan Xitoygacha", "O‘simlik yil bo‘yi o‘sadi"], ["Tropik", "Arabiston, Eron, Hind havzasi", "Quruq va jazirama"], ["Subekvatorial", "Hindiston, Filippin", "Musson yomg‘iri"], ["Ekvatorial", "Malakka va orollar", "+24 °C, 3 000 mm dan ko‘p"]])],
    cards=[
        card("Subtropik: uch xil", "O‘rta dengizda qish yomg‘irli. Ichkarida quruq. Tinch okean bo‘yida yoz yomg‘irli.", 155, "O‘rta dengiz bo‘yi iqlimidir", fig="p152-yevrosiyo-iqlim", rule=True),
        card("O‘zbekiston janubi", "U yer quruq subtropik: yozi juda issiq, yomg‘ir yiliga 100–150 mm.", 155, "O‘zbekistonning janubi quruq subtropik", fig="p152-yevrosiyo-iqlim"),
        card("Tropik", "Arabiston, Eron, Hind havzasi. Yozi +30…+35 °C, yil bo‘yi quruq havo turadi.", 155, "Arabiston yarimoroli, Eron tog‘ligi", fig="issiq"),
        card("Subekvatorial", "Hindiston va Filippin. Yozda musson kuchli yomg‘ir keltiradi.", 155, "Bu hududlarga musson iqlim tipi xos", fig="issiq"),
        card("Ekvatorial", "Malakka yarimoroli va orollar. Yil bo‘yi issiq va yomg‘ir ko‘p.", 155, "yil davomida harorat yuqori (+24 °C)", figs=["p155-ekvatorial", "issiq"]),
    ],
    examples=[
        ex("Dengiz yonidagi cho‘l", "Arabiston uch tomondan dengiz bilan o‘ralgan. Nega quruq?", ["Bu yerda tropik havo pastga tushadi.", "Tushgan havo isiydi, bulut hosil bo‘lmaydi."], "Quruq tropik havo hukmron bo‘lgani uchun", 155, "quruq va issiq kontinental tropik havo", fig="p152-yevrosiyo-iqlim"),
        ex("Zaytun qayerda o‘sadi?", "Unga iliq, yomg‘irli qish va quruq yoz kerak. Qayerga ekamiz?", ["Yomg‘irli qish — O‘rta dengiz iqlimi."], "O‘rta dengiz sohiliga", 155, "O‘rta dengiz sohillarida qish iliq"),
    ],
    qs=[
        ch("O‘rta dengiz bo‘yida yomg‘ir qachon ko‘p?", ["Qishda", "Yozda", "Yil bo‘yi bir xil"], ["Yozi quruq.", "Qishda Atlantikadan nam shamol keladi."], 155, "O‘rta dengiz sohillarida qish iliq"),
        ch("Arabiston qaysi mintaqada?", ["Tropik", "Mo‘tadil", "Ekvatorial"], ["Issiq va quruq.", "Tropik."], 155, "Arabiston yarimoroli, Eron tog‘ligi", fig="issiq"),
        ch("Malakka yarimorolining janubida qanday iqlim?", ["Ekvatorial", "Subarktika", "Tropik cho‘l"], ["Yil bo‘yi issiq va nam.", "Ekvatorial."], 155, "yil davomida harorat yuqori (+24 °C)", fig="issiq"),
        ch("O‘zbekistonning janubi qaysi iqlimda?", ["Quruq subtropik", "Nam ekvatorial", "Arktika"], ["Yozi jazirama, yomg‘ir kam.", "Quruq subtropik."], 155, "O‘zbekistonning janubi quruq subtropik"),
        ch("O‘rta dengizda o‘simlik nega qishda ham o‘sadi?", ["Harorat 0 °C dan yuqori", "Qor ko‘p", "Yomg‘ir yo‘q"], ["Sovuq bo‘lmasa, o‘sish to‘xtamaydi.", "Qish iliq."], 155, "yil davomida to‘xtamaydi"),
    ])

lesson("Yevrosiyo daryolari",
    figures=[hav, table("toyinish", ["Daryo", "Suvi nimadan", "Qachon to‘ladi"], [["Volga, Ob, Lena", "Qor va yomg‘ir", "Bahorda"], ["Gang, Mekong, Amur", "Musson yomg‘iri", "Yozda"], ["Amudaryo, Sirdaryo", "Tog‘ muzi va qori", "Yoz boshida"], ["Katta Zond orollari", "Yomg‘ir", "Yil bo‘yi bir xil"]])],
    cards=[
        card("Besh havza", "Suv to‘rt okeanga va berk havzaga oqadi. Berk havza — okeanga chiqmaydigan joy.", 156, "Yevrosiyo daryolari suvlarini beshta havzaga", fig="p157-yevrosiyo-havzalar", rule=True),
        card("Berk havza daryolari", "Amudaryo, Sirdaryo va Volga okeanga yetmaydi. Volga Kaspiyga quyiladi.", 156, "Volga berk havzaning eng yirik daryolari", fig="p157-yevrosiyo-havzalar"),
        card("Suvni nimadan oladi?", "Yomg‘ir, qor, muz va yerosti suvidan. Ko‘pincha aralash bo‘ladi.", 156, "yomg‘ir, qor, muz va yerosti suvidan", fig="toyinish", rule=True),
        card("Shimol daryolari", "Ob, Yenisey, Lena qor erigan bahorda toshadi. Qishda uzoq muzlaydi.", 156, "bahorda to‘lib oqadi va qirg‘oqlaridan", fig="toyinish"),
        card("Musson daryolari", "Gang, Mekong, Amur yozgi yomg‘irdan keyin to‘ladi.", 156, "suv sathi yozda keskin ko‘tariladi", fig="toyinish"),
        card("Bizning daryolar", "Amudaryo va Sirdaryoga tog‘ muzi va qori suv beradi. Yoz boshida to‘ladi, kuzda kamayadi.", 156, "yozning boshida to‘lib oqadi", figs=["toyinish", "p157-yevrosiyo-havzalar"]),
    ],
    examples=[
        ex("Amudaryo nega yozda to‘ladi?", "Yozda yomg‘ir yog‘maydi, lekin Amudaryo to‘la. Nega?", ["Uning suvi yomg‘irdan emas.", "Issiqda tog‘dagi muz va qor eriydi."], "Tog‘ muzligi erigani uchun", 156, "yozning boshida to‘lib oqadi", fig="toyinish"),
        ex("Lena qaysi havzada?", "Lena shimolga oqadi. Qaysi okeanga quyiladi?", ["Shimolda — Shimoliy Muz okeani.", "Xaritada u shu rangda."], "Shimoliy Muz okeaniga", 156, "Shimolga oqadigan daryolar qishda uzoq vaqt", fig="p157-yevrosiyo-havzalar"),
    ],
    qs=[
        ch("Berk havza nima?", ["Suvi okeanga chiqmaydigan hudud", "Muz bosgan daryo", "Eng chuqur ko‘l"], ["Masalan, Kaspiy va Orol havzasi.", "Okeanga chiqmaydi."], 156, "Volga berk havzaning eng yirik daryolari", fig="p157-yevrosiyo-havzalar"),
        ch("Gang qachon to‘lib oqadi?", ["Yozda, mussonda", "Qishda", "Kuzda"], ["U yomg‘irdan to‘yinadi.", "Musson yozda keladi."], 156, "suv sathi yozda keskin ko‘tariladi", fig="toyinish"),
        ch("Volga qayerga quyiladi?", ["Kaspiyga", "Orolga", "Atlantikaga"], ["U berk havza daryosi.", "Kaspiyga."], 156, "Volga berk havzaning eng yirik daryolari"),
        ch("Sibir daryolari nega bahorda toshadi?", ["Qor eriydi", "Musson keladi", "Okean ko‘tariladi"], ["Qishda qor to‘planadi.", "Bahorda birdan eriydi."], 156, "bahorda to‘lib oqadi va qirg‘oqlaridan", fig="toyinish"),
        ch("Sirdaryoning suvi asosan nimadan?", ["Tog‘ qori va muzidan", "Dengizdan", "Musson yomg‘iridan"], ["U tog‘dan boshlanadi.", "Qor va muzdan."], 156, "baland tog‘larning muz va qor suvlaridan"),
        ch("Katta Zond orollari daryosi nega yil bo‘yi bir xil?", ["Yomg‘ir doim yog‘adi", "Muz bor", "Suv ombori bor"], ["Bu ekvatorial iqlim.", "Yomg‘ir har oy yog‘adi."], 156, "ularning rejimi yil davomida o‘zgarmaydi"),
    ])

lesson("Ko‘llar, muzliklar, muzloq yer",
    figures=[P("kaspiy-xarita", 156, "r1"), P("kaspiy", 156, "r2"), P("baykal-xarita", 156, "r3"), P("baykal", 156, "r4"), P("fedchenko", 158, "28,93,156,161"), P("muzloq-yer", 158, "r2"), P("muzloq-xarita", 158, "199,197,522,457")],
    cards=[
        card("Kaspiy", "Dunyodagi eng katta ko‘l — 376 ming km². Kattaligi uchun dengiz deb ataymiz.", 156, "Dunyodagi eng katta (Kaspiy, 376 ming km²)", figs=["p156-kaspiy-xarita", "p156-kaspiy"]),
        card("Baykal", "Dunyodagi eng chuqur ko‘l — 1 620 m. Yer yorig‘ida paydo bo‘lgan.", 156, "eng chuqur (Baykal, 1620 m)", figs=["p156-baykal-xarita", "p156-baykal"]),
        card("Ko‘l qanday paydo bo‘ladi?", "Yer yorilsa — tektonik (Baykal, Issiqko‘l). Tog‘ qulab, daryoni to‘ssa — to‘g‘onli (Sarez). Yana vulqonli va morena ko‘llari bor.", 156, "tektonik (Baykal, Jeneva, Issiqko‘l), to‘g‘onli (Sarez)", rule=True),
        card("Oqar va oqmas ko‘l", "Baykaldan daryo chiqadi — suvi chuchuk. Issiqko‘l va Kaspiydan chiqmaydi — oqmas ko‘l.", 158, "oqar (Baykal, Onega), oqmas", rule=True),
        card("Fedchenko muzligi", "Pomirda, uzunligi 72 km. Muzlik — chuchuk suv ombori.", 156, "Pomir tog‘idagi Fedchenko muzligi", fig="p158-fedchenko"),
        card("Doimiy muzloq yer", "Shimolda yer osti yil bo‘yi muzlagan. Qalinligi 1 500 m gacha yetadi.", 158, "Ularning harorati doimo 0 °C dan past", figs=["p158-muzloq-xarita", "p158-muzloq-yer"]),
    ],
    examples=[
        ex("Nega sho‘r?", "Oqmas ko‘l suvi nega ko‘pincha sho‘r?", ["Daryo oz-ozdan tuz keltiradi.", "Suv bug‘lanadi, tuz qoladi."], "Tuz chiqib ketolmaydi", 158, "oqar (Baykal, Onega), oqmas"),
        ex("Muzlik uzunligi", "Fedchenko muzligi 72 km. Soatiga 4 km yursa, necha soat ketadi?", ["72 : 4 = 18."], "18 soat", 156, "Uning uzunligi 72 km", fig="p158-fedchenko"),
    ],
    qs=[
        ch("Eng chuqur ko‘l qaysi?", ["Baykal", "Kaspiy", "Orol"], ["Kaspiy — eng kattasi.", "Baykal — 1 620 m."], 156, "eng chuqur (Baykal, 1620 m)", fig="p156-baykal-xarita"),
        ch("Sarez ko‘li qanday paydo bo‘lgan?", ["Tog‘ qulab daryoni to‘sgan", "Vulqon og‘zida", "Odam qazgan"], ["U to‘g‘onli ko‘l.", "Qulagan tog‘ to‘g‘on bo‘lgan."], 156, "tektonik (Baykal, Jeneva, Issiqko‘l), to‘g‘onli (Sarez)"),
        ch("Qaysi ko‘l oqmas?", ["Issiqko‘l", "Baykal", "Onega"], ["Baykal va Onegadan daryo chiqadi.", "Issiqko‘l — oqmas."], 158, "oqar (Baykal, Onega), oqmas"),
        ch("Doimiy muzloq yer qayerda ko‘p?", ["Shimolda", "Arabistonda", "Hindistonda"], ["Shimolga borsak, muz qalinlashadi.", "Shimolda."], 158, "Ko‘p yillik muzloq yerlar Yevrosiyoning shimoliy", fig="p158-muzloq-xarita"),
        ch("Fedchenko muzligi qaysi tog‘da?", ["Pomir", "Alp", "Ural"], ["Uzunligi 72 km.", "Pomirda."], 156, "Pomir tog‘idagi Fedchenko muzligi", fig="p158-fedchenko"),
        ch("Rasmdagi uzun, ingichka ko‘l qaysi?", ["Baykal", "Kaspiy", "Balxash"], ["U yer yorig‘i shaklida.", "Baykal."], 156, "eng chuqur (Baykal, 1620 m)", fig="p156-baykal-xarita"),
    ])

lesson("Muz sahrosidan taygagacha",
    figures=[zon, P("tayga", 160, "170,469,553,684"),
             table("shimol", ["Zona", "O‘simligi", "Hayvoni"], [["Arktika sahrosi", "Mox, lishaynik", "Oq ayiq, morj, tyulen"], ["Tundra", "Mox, pakana qayin", "Shimol bug‘usi, lemming"], ["O‘rmon-tundra", "Siyrak tilog‘och, tol", "Qutb tulkisi, rosomaxa"], ["Tayga", "Qarag‘ay, kedr", "Qo‘ng‘ir ayiq, silovsin"], ["Aralash o‘rmon", "Eman, zarang, qarag‘ay", "—"]])],
    cards=[
        card("Arktika sahrosi", "Deyarli hamma yer muz. Toshloqda faqat mox va lishaynik o‘sadi.", 160, "Ko‘p yillik muzlar zonaning deyarli", fig="p162-yevrosiyo-zonalar"),
        card("Tundra", "Eng issiq oy +10 °C. Pakana qayin, mox, qutb lolaqizg‘aldog‘i o‘sadi.", 160, "Pakana qayin, butalar, qutb lolaqizg‘aldog‘i", fig="shimol"),
        card("O‘rmon-tundra", "Tundradan biroz iliq. Siyrak daraxtlar boshlanadi.", 160, "iqlimi tundraga nisbatan iliqroq", fig="shimol"),
        card("Tayga", "Igna bargli qalin o‘rmon. Tuprog‘i podzol. Ayiq, silovsin, olmaxon yashaydi.", 160, "Tayga o‘rmonlarida ignabargli daraxtlardan", fig="p160-tayga", rule=True),
        card("Aralash va keng bargli o‘rmon", "Faqat materikning g‘arbi va sharqida bor. Ichkarida yomg‘ir yetmaydi.", 160, "materikning g‘arbiy va sharqiy qismlarida joylashgan", fig="p162-yevrosiyo-zonalar", rule=True),
    ],
    examples=[
        ex("Nega o‘rtada yo‘q?", "Keng bargli o‘rmon g‘arbda va sharqda bor, o‘rtada yo‘q. Nega?", ["Eman va zarangga nam kerak.", "Nam okeandan keladi, ichkariga yetmaydi."], "Materik ichida nam yetishmaydi", 161, "materikning faqat g‘arbiy va sharqiy", fig="p162-yevrosiyo-zonalar"),
        ex("Zonani toping", "Bug‘u mox yeyapti, qayin tizzadan kelyapti. Qaysi zona?", ["Pakana qayin va bug‘u — jadvalda.", "Tundra."], "Tundra", 160, "Tundrada shimol bug‘usi, lemminglar", fig="shimol"),
    ],
    qs=[
        ch("Taygada qaysi daraxt o‘sadi?", ["Qarag‘ay", "Palma", "Saksovul"], ["Igna bargli daraxtlar.", "Qarag‘ay."], 160, "Tayga o‘rmonlarida ignabargli daraxtlardan", fig="p160-tayga"),
        ch("Tundra hayvoni qaysi?", ["Lemming", "Panda", "Tuya"], ["Panda — subtropikda, tuya — cho‘lda.", "Lemming."], 160, "Tundrada shimol bug‘usi, lemminglar", fig="shimol"),
        ch("Shimoldan janubga to‘g‘ri tartib?", ["Arktika sahrosi → tundra → tayga", "Tayga → tundra → Arktika sahrosi", "Tundra → Arktika sahrosi → tayga"], ["Eng shimolda muz.", "Keyin tundra, so‘ng o‘rmon."], 160, "Subarktika mintaqasi ikkita tabiat zonasidan", fig="p162-yevrosiyo-zonalar"),
        ch("Taygaga qaysi tuproq xos?", ["Podzol", "Qora tuproq", "Ferralit"], ["Qora tuproq — dashtda.", "Podzol."], 160, "podzol tuproqlar uchraydi"),
        ch("Aralash o‘rmon nega shunday atalgan?", ["Igna va keng bargli daraxt birga", "Cho‘l bilan aralash", "Faqat buta o‘sadi"], ["U yerda qarag‘ay ham, eman ham bor.", "Ikki xil daraxt."], 160, "ignabargli va keng bargli daraxtlar uchraydi"),
    ])

lesson("Dasht va cho‘llar",
    figures=[P("chol-hayvonlari", 161, "43,330,539,696"), zon, P("dasht", 155, "r5")],
    cards=[
        card("Dasht", "Daraxt kam, o‘t ko‘p. Tuprog‘i — unumdor qora tuproq. Sug‘ur, sayg‘oq, bo‘ri yashaydi.", 161, "dashtlarda qora tuproqlar tarqalgan", fig="p155-dasht", rule=True),
        card("Chalacho‘l", "Yozi +24…+27 °C, yomg‘ir 150–250 mm. O‘t siyraklashadi.", 161, "yog‘in kam (150–250 mm)", fig="p162-yevrosiyo-zonalar"),
        card("Cho‘l", "Qizilqum, Qoraqum, Taklamakon, Gobi. Yozi jazirama, qishi sovuq. Faqat erta bahorda yashil bo‘ladi.", 161, "Cho‘llar faqat erta bahorda yashil rang oladi", fig="p162-yevrosiyo-zonalar", rule=True),
        card("Cho‘l hayvonlari", "Ikki o‘rkachli tuya, jayron, sayg‘oq, echkemar, ilon. Ko‘pi kechasi faol.", 161, "Osiyoda ikki o‘rkachli tuya", fig="p161-chol-hayvonlari"),
        card("Cho‘l nega kerak?", "Cho‘l — yaylov. Unda qo‘y va tuya boqiladi.", 161, "Cho‘llardan yaylov sifatida foydalaniladi", fig="p161-chol-hayvonlari"),
    ],
    examples=[
        ex("Lola nega bahorda ochiladi?", "Qizilqumda lola aprelda ochilib, mayda yo‘qoladi. Nega?", ["Yomg‘ir bahorda yog‘adi.", "Yozda yer quriydi."], "Suv faqat bahorda yetadi", 161, "Cho‘llar faqat erta bahorda yashil rang oladi"),
        ex("Bug‘doyga qaysi yer?", "Bug‘doyni taygaga ekamizmi yoki dashtga?", ["Dashtda qora tuproq — unumdor.", "Taygada podzol — kambag‘al."], "Dashtga", 161, "dashtlarda qora tuproqlar tarqalgan", fig="p155-dasht"),
    ],
    qs=[
        ch("Eng unumdor tuproq qaysi zonada?", ["Dashtda", "Tundrada", "Cho‘lda"], ["U yerda qora tuproq.", "Dashtda."], 161, "dashtlarda qora tuproqlar tarqalgan"),
        ch("Gobi nima?", ["Cho‘l", "Daryo", "Tog‘"], ["U Markaziy Osiyoda.", "Cho‘l."], 161, "Qoraqum va Qizilqum, Taklamakon, Gobi", fig="p162-yevrosiyo-zonalar"),
        ch("Cho‘l hayvoni qaysi?", ["Ikki o‘rkachli tuya", "Lemming", "Morj"], ["U suvsiz uzoq yashaydi.", "Tuya."], 161, "Osiyoda ikki o‘rkachli tuya", fig="p161-chol-hayvonlari"),
        ch("Cho‘l qachon yashil bo‘ladi?", ["Erta bahorda", "Yozda", "Qishda"], ["Bahorda yomg‘ir yog‘adi.", "Erta bahorda."], 161, "Cho‘llar faqat erta bahorda yashil rang oladi"),
        ch("Cho‘l iqlimi qanday?", ["Yozi issiq, qishi sovuq, quruq", "Yil bo‘yi iliq va nam", "Yozi salqin va yomg‘irli"], ["U okeandan uzoq.", "Keskin kontinental."], 161, "Uning iqlimi — keskin kontinental"),
        num("Chalacho‘lga yiliga 250 mm, dashtga 450 mm yog‘in yog‘sa, farqi necha mm?", "200", ["450 − 250.", "200."], 161, "yog‘in kam (150–250 mm)", unit="mm", variant=True),
    ])

lesson("Subtropikdan ekvator o‘rmonigacha",
    figures=[zon, P("ekvatorial", 155, "r7"),
             table("janub", ["Zona", "O‘simligi", "Hayvoni"], [["O‘rta dengiz o‘rmoni", "Tosh eman, mirta, zaytun", "—"], ["Musson o‘rmoni", "Kameliya, dafna", "Panda, gibbon, qoplon"], ["Quruq subtropik cho‘l", "Saksovul, yantoq", "Jayron, toshbaqa"], ["Fasliy nam o‘rmon", "Daraxt turi juda ko‘p", "Fil, maymun"], ["Ekvatorial o‘rmon", "Ko‘p qavatli o‘rmon", "Orangutan, karkidon"]])],
    cards=[
        card("O‘rta dengiz bo‘yi", "Barglar qattiq, yil bo‘yi yashil. Bunday barg yozda suvni kam yo‘qotadi. Zaytun, anor, uzum yetishtiriladi.", 163, "anjir, anor, uzum, zaytun va sitrus", fig="p162-yevrosiyo-zonalar", rule=True),
        card("Musson o‘rmoni", "Janubi-sharqda, yozi juda nam. Panda va gibbon shu yerda yashaydi.", 163, "Hayvonot olamida panda, qoplon, gibbon", fig="janub"),
        card("Quruq subtropik cho‘l", "Saksovul, yantoq, shuvoq o‘sadi. O‘zbekiston cho‘llari ham shunga o‘xshash.", 163, "Bular O‘zbekiston cho‘llari uchun ham xos", fig="janub"),
        card("Fasliy nam o‘rmon", "Hindiston va Shri Lankada. Hozir ham yovvoyi fil bor.", 163, "hozir ham yovvoyi fillarni uchratish", fig="janub"),
        card("Ekvatorial o‘rmon", "Malakka va orollarda. Yil bo‘yi issiq va nam. Orangutan va karkidon yashaydi.", 163, "karkidonlar, orangutan maymunlari", figs=["p155-ekvatorial", "janub"], rule=True),
    ],
    examples=[
        ex("Barg nega qattiq?", "O‘rta dengizda daraxt bargi qattiq va mayda. Nega?", ["Yozda yomg‘ir yo‘q.", "Mayda, qattiq barg suvni kam bug‘latadi."], "Suvni tejash uchun", 163, "mayda bargli tosh eman"),
        ex("Panda qayerda?", "Panda uchun yozi nam, qishi salqin o‘rmon kerak. Qaysi zona?", ["Yozi nam — musson.", "Joyi — Xitoy janubi."], "Subtropik musson o‘rmoni", 163, "Hayvonot olamida panda, qoplon, gibbon", fig="janub"),
    ],
    qs=[
        ch("Orangutan qaysi zonada yashaydi?", ["Ekvatorial o‘rmonda", "Taygada", "Dashtda"], ["Unga yil bo‘yi meva kerak.", "Ekvatorial o‘rmonda."], 163, "karkidonlar, orangutan maymunlari", fig="janub"),
        ch("Saksovul qayerda o‘sadi?", ["Cho‘lda", "Tundrada", "Ekvatorial o‘rmonda"], ["Ildizi juda chuqur.", "Cho‘lda."], 163, "oq va qora saksovullar"),
        ch("O‘rta dengiz bo‘yida nima yetishtiriladi?", ["Zaytun va anor", "Kakao va banan", "Kedr va tilog‘och"], ["Yozi issiq, qishi iliq.", "Zaytun, anor, uzum."], 163, "anjir, anor, uzum, zaytun va sitrus"),
        ch("Yovvoyi fil Yevrosiyoning qayerida bor?", ["Hindiston va Shri Lankada", "Sibirda", "Arabistonda"], ["Fasliy nam o‘rmonda.", "Hindiston va Shri Lanka."], 163, "hozir ham yovvoyi fillarni uchratish"),
        ch("Ekvatorial o‘rmon boshqalardan nimasi bilan farq qiladi?", ["Yil bo‘yi bir xil issiq va nam", "Qishi qorli", "Yozi quruq"], ["U yerda fasl sezilmaydi.", "Doim issiq va nam."], 163, "haroratning deyarli bir xilligi bilan", fig="p155-ekvatorial"),
    ])

lesson("Yevrosiyo aholisi va tabiati",
    figures=[ours(O + "m-aholi-zich.webp"), P("barguzin-1", 164, "r1"), P("barguzin-2", 164, "42,509.5,157,585"), P("belovej-1", 164, "r3"), P("belovej-2", 164, "42,672,156,740")],
    cards=[
        card("Eng ko‘p aholi", "2020-yilda 5 mlrd 373 mln kishi yashagan. Bu dunyo aholisining katta qismi.", 164, "Yevrosiyoda 2020- yil 1- iyul", fig="m-aholi-zich"),
        card("Qayer zich?", "Hindiston, Buyuk Xitoy tekisligi va Yevropa zich. Shimol, tog‘ va cho‘lda kam.", 164, "Buyuk Xitoy tekisligi, Yevropada aholi zich", fig="m-aholi-zich", rule=True),
        card("Tillar", "Yevropada german, roman, slavyan tillari. O‘zbek, qozoq, turk, qirg‘iz — turkiy tillar.", 164, "turkiy tilga mansub millatlardir"),
        card("Yer o‘zgardi", "Sharqiy Yevropa dashtining 80 foizi haydalgan. O‘rnida dala, bog‘ va shahar bor.", 164, "kashtan tuproqli dashtlarning 80% maydoni", rule=True),
        card("Qo‘riqxonalar", "Barguzin, Belovej pushchasi, Chotqol, Issiqko‘l. Ular noyob tabiatni asraydi.", 164, "Chotqol, Issiqko‘l, Barguzin", figs=["p164-barguzin-1", "p164-barguzin-2", "p164-belovej-1", "p164-belovej-2"]),
    ],
    examples=[
        ex("Yevropa va Osiyo", "Osiyoda 4 626 mln, Yevropada 747 mln kishi. Osiyoda necha marta ko‘p?", ["4 626 : 747 ≈ 6,2."], "Taxminan 6 marta", 164, "Yevropada 747 mln, Osiyoda 4 mlrd", fig="m-aholi-zich"),
        ex("Nega Xitoy tekisligi zich?", "Buyuk Xitoy tekisligi zich, Tibet esa bo‘sh. Nega?", ["Tekislikda yer unumdor, suv bor.", "Tibet baland va sovuq."], "Tekislikda dehqonchilik qulay", 164, "tog‘lar va cho‘llarida esa juda siyrak", fig="m-aholi-zich"),
    ],
    qs=[
        ch("Qayerda aholi zich?", ["Hindistonda", "Tibetda", "Sibir shimolida"], ["Yer unumdor, iqlim iliq.", "Hindistonda."], 164, "Buyuk Xitoy tekisligi, Yevropada aholi zich", fig="m-aholi-zich"),
        ch("Qaysi til turkiy?", ["Qozoq", "Nemis", "Polyak"], ["Nemis — german, polyak — slavyan.", "Qozoq — turkiy."], 164, "turkiy tilga mansub millatlardir"),
        ch("Chotqol nima?", ["Qo‘riqxona", "Cho‘l", "Dengiz"], ["U Tyanshan tog‘ida.", "Qo‘riqxona."], 164, "Chotqol, Issiqko‘l, Barguzin"),
        ch("Dashtning ko‘p qismi nimaga aylangan?", ["Ekin maydoniga", "Muzlikka", "O‘rmonga"], ["Tuprog‘i unumdor.", "80 foizi o‘zlashtirilgan."], 164, "kashtan tuproqli dashtlarning 80% maydoni"),
        ch("Aholi qayerda tez o‘smoqda?", ["Janubiy va O‘rta Osiyoda", "Yevropada", "Arktikada"], ["Yevropada o‘sish past.", "Janubiy va O‘rta Osiyoda."], 164, "Aholining o‘sishi O‘rta Osiyoda"),
    ])

lesson("Yevrosiyo o‘lkalari: tekislik va Sibir",
    figures=[olk, ours(O + "m-sharqiy-yevropa.webp"), ours(O + "m-sibir.webp")],
    cards=[
        card("O‘lka nima?", "Tabiati o‘xshash katta hudud. Yevrosiyo 14 ta yirik o‘lkaga bo‘lingan.", 165, "14 ta yirik tabiiy geografik o‘lkalarga bo‘lingan", fig="p165-yevrosiyo-olkalar", rule=True),
        card("Nimaga qarab bo‘linadi?", "Kenglik, balandlik va okeandan uzoqlikka qarab.", 165, "kenglik zonalligi, balandlik mintaqalanishiga", fig="p165-yevrosiyo-olkalar", rule=True),
        card("Sharqiy Yevropa", "4 mln km² tekislik, qadimgi platformada. Volga, Dnepr, Pechora oqadi.", 166, "Volga, Dnepr, Pechora, Mezen", fig="m-sharqiy-yevropa"),
        card("G‘arbiy Sibir", "Juda tekis: balandligi 300 m dan oshmaydi. Ob va Irtish shimolga oqadi.", 166, "O‘lka hududining mutlaq balandligi 300 m", fig="m-sibir"),
        card("Sharqiy Sibir", "Yassitog‘lar o‘lkasi, qattiq Sibir platformasida. Yenisey va Lena oqadi.", 166, "asosan, yassitog‘liklardan iborat", fig="m-sibir"),
    ],
    examples=[
        ex("Maydonini hisoblang", "G‘arbiy Sibir 2 500 km ga 1 900 km. To‘rtburchak desak, maydoni?", ["2 500 × 1 900 = 4 750 000.", "Aslida u to‘rtburchak emas, maydoni kichikroq."], "Ko‘pi bilan 4,75 mln km²", 166, "shimoldan janubga 2500 km", fig="m-sibir"),
        ex("Botqoq nega ko‘p?", "G‘arbiy Sibirda botqoq ko‘p. Nega?", ["Yer juda tekis, suv sekin oqadi.", "Tagi muzloq, suv singmaydi."], "Tekis va muzloq yer sababli", 166, "O‘lka hududining mutlaq balandligi 300 m", fig="m-sibir"),
    ],
    qs=[
        num("Yevrosiyo nechta yirik o‘lkaga bo‘lingan?", "14", ["Xaritadagi rim raqamlarini sanang.", "14 ta."], 165, "14 ta yirik tabiiy geografik o‘lkalarga bo‘lingan", fig="p165-yevrosiyo-olkalar"),
        ch("Qaysi o‘lka juda tekis va past?", ["G‘arbiy Sibir", "Sharqiy Sibir", "Markaziy Osiyo"], ["Balandligi 300 m dan oshmaydi.", "G‘arbiy Sibir."], 166, "O‘lka hududining mutlaq balandligi 300 m"),
        ch("Volga qaysi o‘lkada?", ["Sharqiy Yevropa", "G‘arbiy Sibir", "Old Osiyo"], ["U tekislikdan oqadi.", "Sharqiy Yevropa."], 166, "Volga, Dnepr, Pechora, Mezen", fig="m-sharqiy-yevropa"),
        ch("Ob qaysi okean havzasida?", ["Shimoliy Muz", "Tinch", "Hind"], ["G‘arbiy Sibir daryolari shimolga oqadi.", "Shimoliy Muz okeani."], 166, "hududdagi deyarli barcha daryolar", fig="m-sibir"),
        ch("Sharqiy Sibirda qaysi relyef ko‘p?", ["Yassitog‘lik", "Pasttekislik", "Orol"], ["O‘rta Sibir yassitog‘ligi shu yerda.", "Yassitog‘lik."], 166, "asosan, yassitog‘liklardan iborat"),
    ])

lesson("Yevrosiyo o‘lkalari: Osiyo markazi",
    figures=[olk, ours(O + "m-old-osiyo.webp"), ours(O + "m-markaziy-osiyo.webp")],
    cards=[
        card("O‘rta Osiyo", "O‘zbekiston shu o‘lkada. Mushketov uni «materik ichidagi noyob tabiatli materik» degan.", 166, "O‘zbekiston joylashgan O‘rta Osiyo o‘lkasi", fig="p165-yevrosiyo-olkalar"),
        card("Old Osiyo", "Kichik Osiyo yarimoroli, Armaniston va Eron tog‘liklari. Zilzila ko‘p bo‘ladi.", 166, "Old Osiyo o‘lkasi Kichik Osiyo yarimoroli", fig="m-old-osiyo"),
        card("Kavkaz cho‘qqisi", "Old Osiyoning eng baland joyi Kavkazda — 5 642 m. Ko‘llari: Urmiya va Van.", 166, "balandligi 5642 m ga yetadi", fig="m-old-osiyo"),
        card("Markaziy Osiyo", "Baland tog‘lar va botiqlar o‘lkasi. Chogori — 8 611 m, To‘rfon botig‘i — −154 m.", 166, "To‘rfon botig‘iga (–154 m)", fig="m-markaziy-osiyo", rule=True),
        card("Suv nega okeanga chiqmaydi?", "Atrofini tog‘ o‘ragan. Tarim daryosi cho‘lda qurib qoladi, ko‘llari sho‘r.", 166, "berk havzada joylashgan", fig="m-markaziy-osiyo", rule=True),
    ],
    examples=[
        ex("Farqni toping", "Chogori 8 611 m, To‘rfon −154 m. Farqi necha metr?", ["8 611 + 154 = 8 765."], "8 765 m", 166, "To‘rfon botig‘iga (–154 m)", fig="m-markaziy-osiyo"),
        ex("Qaysi o‘lka?", "Van ko‘li, Araks daryosi, tez-tez zilzila.", ["Van va Araks — Turkiya va Eron tomonda."], "Old Osiyo", 166, "Urmiya, Van va boshqa kichik ko‘llar", fig="m-old-osiyo"),
    ],
    qs=[
        ch("O‘zbekiston qaysi o‘lkada?", ["O‘rta Osiyo", "Old Osiyo", "Sharqiy Osiyo"], ["Xaritaga qarang.", "O‘rta Osiyo."], 166, "O‘zbekiston joylashgan O‘rta Osiyo o‘lkasi", fig="p165-yevrosiyo-olkalar"),
        ch("To‘rfon botig‘i qaysi o‘lkada?", ["Markaziy Osiyo", "Old Osiyo", "G‘arbiy Sibir"], ["U Taklamakon tomonda.", "Markaziy Osiyo."], 166, "To‘rfon botig‘iga (–154 m)", fig="m-markaziy-osiyo"),
        ch("Tarim daryosi okeanga yetadimi?", ["Yo‘q, cho‘lda quriydi", "Ha, Hind okeaniga", "Ha, Tinch okeanga"], ["U berk havzada.", "Okeanga yetmaydi."], 166, "berk havzada joylashgan"),
        ch("Old Osiyoda nega zilzila ko‘p?", ["Alp-Himolay mintaqasida", "Qadimgi platformada", "Muz ostida"], ["Bu yer hali faol.", "Alp-Himolay mintaqasi."], 166, "Alp-Himolay seysmik mintaqasiga kiradi"),
        ch("Chogori nima?", ["Cho‘qqi", "Ko‘l", "Daryo"], ["Balandligi 8 611 m.", "Dunyodagi ikkinchi cho‘qqi."], 166, "tizmasidagi Chogori cho‘qqisi"),
    ])

lesson("Takrorlash: materiklarni solishtiring",
    figures=[tab,
             table("choqqi", ["Materik", "Eng baland cho‘qqi", "Metr"], [["Yevrosiyo", "Jomolungma", "8 848"], ["Janubiy Amerika", "Akonkagua", "6 960"], ["Shimoliy Amerika", "Denali", "6 194"], ["Afrika", "Kilimanjaro", "5 895"], ["Antarktida", "Vinson", "5 140"]]),
             table("orol", ["Orol", "Maydoni, km²"], [["Grenlandiya", "2 175 600"], ["Yangi Gvineya", "829 300"], ["Kalimantan", "735 200"], ["Madagaskar", "587 000"]]),
             table("botiq", ["Botiq", "Metr", "Materik"], [["O‘lik dengiz", "−405", "Yevrosiyo"], ["To‘rfon", "−154", "Yevrosiyo"], ["Assal ko‘li", "−153", "Afrika"], ["Kattara", "−133", "Afrika"]]),
             table("tekislik", ["Tekislik", "Materik", "mln km²"], [["Amazonka", "Janubiy Amerika", "5"], ["Sharqiy Yevropa", "Yevrosiyo", "4"], ["O‘rta Sibir yassitog‘ligi", "Yevrosiyo", "3,5"], ["G‘arbiy Sibir", "Yevrosiyo", "2"]])],
    cards=[
        card("Cho‘qqilar", "Har materikning o‘z «tomi» bor. Eng balandi — Jomolungma.", 171, "Jomolungma (Everest) 8848", fig="choqqi", rule=True),
        card("Orollar", "Eng katta orol — Grenlandiya. U O‘zbekistondan taxminan besh marta katta.", 172, "Grenlandiya 2 175 600", fig="orol", rule=True),
        card("Botiqlar", "Eng past quruqlik — O‘lik dengiz sohili.", 173, "Quruqlikdagi eng past botiqlar", fig="botiq", rule=True),
        card("Tekisliklar", "Eng katta tekislik — Amazonka pasttekisligi, 5 mln km².", 170, "Amazonka pasttekisligi Janubiy Amerika", fig="tekislik", rule=True),
        card("Materikni tasvirlash rejasi", "O‘rni → o‘rganilishi → relyefi → iqlimi → suvlari → zonalari → aholisi. Shu tartib bilan yodda saqlang.", 168, "geografik o‘rni, chekka nuqtalari, maydoni", fig="p148-yevrosiyo-tabiiy", rule=True),
    ],
    examples=[
        ex("Ketma-ket joylang", "Denali, Vinson, Akonkagua, Kilimanjaro. Balandidan boshlang.", ["6 960 — Akonkagua.", "6 194 — Denali.", "5 895 — Kilimanjaro, 5 140 — Vinson."], "Akonkagua, Denali, Kilimanjaro, Vinson", 171, "Eng baland tog‘ cho‘qqilari", fig="choqqi"),
        ex("Qaysi materik?", "Janubiy yarimshar, kenguru, evkalipt, daryosi kam.", ["Kenguru faqat bitta materikda yovvoyi yashaydi."], "Avstraliya", 168, "Avstraliya tabiatiga qiziqqan"),
    ],
    qs=[
        ch("Shimoliy Amerikaning eng baland cho‘qqisi?", ["Denali", "Akonkagua", "Vinson"], ["Jadvalga qarang.", "Denali — 6 194 m."], 171, "Mak Kinli (Denali) 6194", fig="choqqi"),
        ch("Eng katta orol qaysi?", ["Grenlandiya", "Madagaskar", "Kalimantan"], ["Uning maydoni 2 mln km² dan ortiq.", "Grenlandiya."], 172, "Grenlandiya 2 175 600", fig="orol"),
        num("Jomolungma 8 848 m, Kilimanjaro 5 895 m. Farqi necha metr?", "2953", ["8 848 − 5 895.", "2 953."], 171, "Jomolungma (Everest) 8848", unit="m", fig="choqqi", variant=True),
        ch("Assal ko‘li qaysi materikda?", ["Afrika", "Yevrosiyo", "Avstraliya"], ["Jadvalga qarang.", "Afrika."], 173, "Quruqlikdagi eng past botiqlar", fig="botiq"),
        ch("Selva, And, Amazonka. Qaysi materik?", ["Janubiy Amerika", "Afrika", "Osiyo"], ["Amazonka — eng sersuv daryo.", "Janubiy Amerika."], 170, "Amazonka pasttekisligi Janubiy Amerika"),
        ch("Eng sovuq, muz bosgan materik?", ["Antarktida", "Yevrosiyo", "Shimoliy Amerika"], ["Eng baland joyi — Vinson.", "Antarktida."], 171, "Vinson(tog‘ massivi) 5140", fig="choqqi"),
    ])
sys.exit(finish())
