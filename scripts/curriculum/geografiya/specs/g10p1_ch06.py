import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-10/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
C = lambda n: ours(B + f"c-{n}.webp")
M = lambda n: ours(B + f"m-{n}.webp")
E8 = lambda n: ours(f"geografiya-8b/{n}.webp")
start("geo-uz-g10-p1", 6, "Osiyo davlatlari", "grade10/g10p1-ch06-osiyo.json", first=33)
nur = P("nur-sulton", 103, "43,607,290,754"); das = P("qozoq-dashti", 103, "291,607,538,754")
qoz = P("qozoqlar", 104, "33,390,283,545"); tem = P("temirtau", 104, "33,584,283,748")
kqi = P("qirgiz-kosmos", 106, "57,564,304,718"); nor = P("norin", 106, "305,564,552,718")
sul = P("sulaymontog", 107, "43,85,290,232"); qir = P("qirgizlar", 107, "290,85,538,232"); iss = P("issiqkol", 107, "312,390,558,545")
ash = P("ashxobod", 109, "43,489,290,653"); tko = P("turkman-kosmos", 109, "291,489,538,653")
tur = P("turkmanlar", 110, "33,88,283,253"); axa = P("axalteki", 110, "57,528,304,669"); ava = P("avaza", 110, "305,528,552,669")
dus = P("dushanbe", 112, "57,530,304,678"); som = P("somoniy", 112, "305,530,552,678")
toj = P("tojiklar", 113, "328,87,558,245"); aly = P("alyuminiy-zavodi", 113, "327,278,558,422"); nok = P("norak", 113, "327,437,558,578")
fro = P("frot-ges", 116, "34,604,284,770")
tzi = P("turkiya-zichlik", 117, "50,117,512,293"); aya = P("aya-sofiya", 117, "43,496,290,680"); efe = P("efes", 117, "291,496,538,680")
ere = P("eron-relyef", 119, "273,512,552,779"); afr = P("afgon-relyef", 120, "42,513,358,779"); por = P("pokiston-relyef", 121, "291,513,551,782")
xre = P("xitoy-relyef", 123, "43,521,208,662"); xte = P("xitoy-tekislik", 123, "211,521,373,662"); xch = P("xitoy-chol", 123, "376,521,538,662")
xan = P("xanlar", 124, "57,222,222,343"); uyg = P("uygurlar", 124, "222,222,387,343"); tib = P("tibetliklar", 124, "387,222,552,343")
pek = P("pekin-havo", 125, "43,460,290,626"); uch = P("uch-dara", 125, "290,460,538,626")
sho = P("sholi", 126, "57,458,302,638"); zon = P("xitoy-zonalar", 126, "320,458,553,640")
seu = P("seul", 128, "170,403,361,546"); ktg = P("koreya-tog", 128, "364,403,554,545"); kah = P("koreya-aholi", 128, "31,555,158,700")
kem = P("kemasozlik", 129, "43,395,290,565"); aes = P("aes", 129, "292,395,538,565")
imp = P("imperator", 131, "43,391,233,508"); fud = P("fudziyama", 131, "236,391,426,508")
tok = P("tokio", 132, "57,152,361,340"); tdo = P("tokaydo", 132, "365,152,553,340")
sin = P("sinkansen", 133, "43,87,290,240"); kio = P("kioto", 133, "290,87,538,240")
him = P("himolay", 134, "59,562,219,688"); dek = P("dekan", 134, "225,562,386,688"); tar = P("tar-choli", 134, "391,562,551,688")
toh = P("toj-mahal", 135, "399,88,558,211"); hzi = P("hindiston-zichlik", 135, "398,256,556,443"); ban = P("bangalor", 135, "45,592,288,755"); ipa = P("ipak", 135, "293,592,536,755")
arc = P("arabiston-choli", 137, "286,502,557,677"); chu = P("chuchuklashtirish", 138, "58,86,302,232"); kuv = P("kuvayt", 138, "307,86,552,232"); kab = P("kaba", 138, "55,329,225,468")
sub = M("osiyo"); iqt = M("osiyo-iqtisod"); mfo = M("fors")
yim = C("osiyo-yim"); oti = C("otish-yim"); mil = C("qozoq-millat"); qah = C("qoshni-aholi"); qma = C("qoshni-maydon"); sha = C("osiyo-shahar"); uda = C("uch-davlat"); xul = C("xitoy-ulush")

lesson("Osiyo: eng katta qit‘a",
    figures=[sub],
    cards=[
        card("Eng katta", "Maydoni 44,5 mln kv. km. Insoniyatning deyarli 60 foizi shu yerda.", 95, "insoniyatning deyarli 60% i yashaydi", rule=True),
        card("To‘rt okean", "Osiyoni to‘rtta okean yuvadi. Boshqa bunday qit‘a yo‘q.", 95, "to‘rtta okean bilan yuviladigan yagona qit‘adir", rule=True),
        card("Chegarasi", "Afrikadan — Suvaysh kanali, Amerikadan — Bering bo‘g‘izi ajratadi.", 95, "Suvaysh kanali Osiyoni Afrikadan", rule=True),
        card("47 davlat", "Rossiya hisobga kirmaydi. 34 tasi respublika, 13 tasi monarxiya.", 97, "34 tasi respublika, 13 tasi monarxiya", rule=True),
        card("Dengizga ko‘ra", "35 tasi dengizga chiqadi, 12 tasi ichki. 10 tasi orol davlat.", 97, "Osiyoda 12 ta davlat quruqlik ichkarisida", rule=True),
        card("Besh mintaqa", "Markaziy, Janubi-g‘arbiy, Janubiy, Janubi-sharqiy, Sharqiy. O‘zbekiston — Markaziy Osiyoda.", 97, "Osiyo 5 ta subregionga bo‘linadi", fig="m-osiyo", rule=True),
    ],
    examples=[
        ex("Zichlik", "Aholi 4,6 mlrd, maydon 44,5 mln kv. km. Zichlik qancha?", ["4600 mln : 44,5 mln ≈ 103."], "≈ 103 kishi", 95, "insoniyatning deyarli 60% i yashaydi"),
        ex("Mo‘g‘uliston qaysi turda?", "Mongoliya dengizga chiqadimi?", ["Shimolida Rossiya.", "Janubida Xitoy.", "Dengiz yo‘q."], "Yo‘q, u ichki davlat", 97, "Osiyoda 12 ta davlat quruqlik ichkarisida", fig="m-osiyo"),
    ],
    qs=[
        ch("Tailand qaysi mintaqada?", ["Janubi-sharqiy Osiyo", "Janubiy Osiyo", "Sharqiy Osiyo"], ["Xaritada binafsha rang."], 97, "Osiyo 5 ta subregionga bo‘linadi", fig="m-osiyo"),
        ch("Osiyoni Amerikadan nima ajratadi?", ["Bering bo‘g‘izi", "Suvaysh kanali", "Malakka bo‘g‘izi"], ["Chukotka va Alyaska orasida."], 95, "Bering bo‘g‘izi esa Shimoliy Amerikadan"),
        num("47 davlatdan 35 tasi dengizga chiqadi. Nechtasi chiqmaydi?", "12", ["47 − 35 = 12."], 97, "Osiyoda 12 ta davlat quruqlik ichkarisida", unit="ta"),
        ch("Qaysi biri orol davlat?", ["Shri Lanka", "Vetnam", "Iordaniya"], ["Yana Yaponiya, Filippin, Indoneziya, Kipr."], 97, "Yaponiya, Shri Lanka, Maldiv Respublikasi"),
        ch("Qaysi biri mutlaq monarxiya?", ["Qatar", "Yaponiya", "Turkiya"], ["Yana Saudiya Arabistoni, Ummon, Bruney."], 97, "Saudiya Arabistoni, Ummon, Qatar, Bruney"),
        ch("Eng yosh davlat (2002-yil)?", ["Sharqiy Timor", "Gruziya", "Singapur"], ["Janubi-sharqiy Osiyoda."], 95, "2002-yil mustaqil davlatga aylangan Sharqiy Timor"),
    ])

lesson("Boy va kambag‘al Osiyo",
    figures=[iqt, yim, oti],
    cards=[
        card("Rivojlangan", "Yaponiya — “Katta yettilik”dagi yagona Osiyo davlati. Isroil — ikkinchisi.", 100, "guruhiga kiradigan yagona Osiyo davlati", fig="m-osiyo-iqtisod", rule=True),
        card("Tayanch", "Xitoy va Hindiston. Jami mahsuloti ulkan, lekin kishi boshiga kam.", 100, "tayanch rivojlanayotgan mamlakatlar guruhiga", rule=True),
        card("“Osiyo yo‘lbarslari”", "Koreya, Singapur, Malayziya, Tailand. 1980-yillardan tez o‘sdi.", 100, "Koreya Respublikasi, Singapur, Malayziya, Tailand", rule=True),
        card("Yirik, lekin o‘rtacha", "Indoneziya, Pokiston, Filippin, Vetnam, Turkiya, Eron. Sanoati ham, dehqonchiligi ham bor.", 100, "Yirik industrial-agrar davlatlar", fig="c-osiyo-yim"),
        card("Neft davlatlari", "Fors qo‘ltig‘i va Bruney. Neft ko‘p, aholi kam — daromad yuqori.", 100, "Neft eksport qiluvchi davlatlar", rule=True),
        card("O‘tish davri", "Sobiq ittifoq respublikalari va Mongoliya. Ko‘proq xomashyo sotadi.", 101, "O‘tish iqtisodiyotidagi davlatlar", fig="c-otish-yim", rule=True),
    ],
    examples=[
        ex("Nega Xitoy “rivojlangan” emas?", "Xitoyning mahsuloti dunyoda birinchi. Nega rivojlangan guruhda emas?", ["Aholisi 1,4 mlrd.", "Mahsulot hammaga bo‘linadi.", "Bir kishiga kam tegadi."], "Kishi boshiga mahsuloti kam", 100, "Xitoy YIM hajmiga ko‘ra dunyoda birinchi"),
        ex("Necha marta?", "Qozog‘istonda kishi boshiga 26,6, Tojikistonda 3,9 ming dollar.", ["26,6 : 3,9 ≈ 6,8."], "≈ 7 marta ko‘p", 101, "O‘tish iqtisodiyotidagi davlatlar", fig="c-otish-yim"),
    ],
    qs=[
        ch("“Osiyo yo‘lbarsi” qaysi?", ["Singapur", "Mongoliya", "Nepal"], ["Yangi industrial davlat."], 100, "Koreya Respublikasi, Singapur, Malayziya, Tailand"),
        ch("Kishi boshiga mahsuloti Ozarbayjonnikidan ko‘p davlat?", ["Gruziya", "Armaniston", "Mongoliya"], ["14,8 > 14,5."], 101, "O‘tish iqtisodiyotidagi davlatlar", fig="c-otish-yim"),
        num("Indoneziya 3302, Turkiya 2546 mlrd dollar. Farqi?", "756", ["3302 − 2546 = 756."], 100, "Yirik industrial-agrar davlatlar", unit="mlrd dollar", fig="c-osiyo-yim"),
        ch("Maldiv nimadan pul topadi?", ["Turizmdan", "Neftdan", "Mashinadan"], ["Yana Kipr va Livan."], 101, "Turizm va xizmatlar sohasiga ixtisoslashgan"),
        ch("Eng qoloq agrar davlat qaysi?", ["Afg‘oniston", "Tailand", "Eron"], ["Yana Nepal, Yaman, Laos, Butan."], 101, "Iqtisodiyoti eng qoloq agrar davlatlar"),
        ch("Kuvaytda daromad nega yuqori?", ["Neft ko‘p, aholi kam", "Yeri unumdor", "Zavodi ko‘p"], ["Neft puli kam odamga bo‘linadi."], 100, "aholi sonining nisbatan kamligi"),
    ])

lesson("Qozog‘iston",
    figures=[ours("geografiya-8/m-orta-osiyo-siyosiy.webp"), nur, das, mil, qoz, tem],
    cards=[
        card("Pasport", "Maydoni 2724,9 ming kv. km — dunyoda 9-o‘rin. Aholisi 18,7 mln (2020).", 103, "jahon mamlakatlari ichida 9-o‘rinni egallaydi", fig="m-orta-osiyo-siyosiy", rule=True),
        card("Poytaxti", "Ostona. 2019–2022-yillarda nomi Nur-Sulton edi.", 103, "Mamlakat poytaxti — Nur-Sulton shahri", fig="p103-nur-sulton"),
        card("Qulay o‘rni", "Osiyo va Yevropani ulovchi yo‘llar o‘tadi. Rossiya va Xitoy — qo‘shni.", 103, "Osiyo va Yevropa davlatlarini bog‘lovchi temir yo‘l", rule=True),
        card("Dasht mamlakati", "Yeri tekis, iqlimi quruq. Tog‘ faqat janubi-sharqda.", 103, "Qozog‘iston relyefida tekisliklar hukmronlik qiladi", fig="p103-qozoq-dashti", rule=True),
        card("Aholisi", "1 kv. km ga 7 kishi. Qozoqlar 68,5 foiz.", 104, "Qozoqlar ulushi 68% dan ortiqroq", figs=["c-qozoq-millat", "p104-qozoqlar"], rule=True),
        card("Xo‘jaligi", "Uran bo‘yicha dunyoda birinchi. Neft, ko‘mir, po‘lat, bug‘doy ham ko‘p.", 104, "jami qazib olinayotgan uranning 40%", fig="p104-temirtau", rule=True),
    ],
    examples=[
        ex("Zichlik", "Aholi 18,7 mln, maydon 2724,9 ming kv. km.", ["18 700 : 2724,9 ≈ 7."], "≈ 7 kishi", 104, "aholi zichligining o‘rtacha ko‘rsatkichi juda past"),
        ex("Bug‘doy nega shimolda?", "Shimolda bug‘doyni sug‘ormaydilar. Nega?", ["Shimolda yomg‘ir ko‘proq.", "Yeri tekis va unumdor."], "Yomg‘ir yetadi — lalmi dehqonchilik", 104, "shimoliy viloyatlaridagi lalmi yerlarda"),
    ],
    qs=[
        ch("Qozog‘iston qaysi metall bo‘yicha dunyoda birinchi?", ["Uran", "Oltin", "Mis"], ["40 foizga yaqinini beradi."], 104, "jami qazib olinayotgan uranning 40%"),
        ch("Neft konlari qayerda?", ["Kaspiy yonida", "Oltoyda", "Balxashda"], ["G‘arbda."], 103, "konlari Kaspiy dengiziga yaqin hududlarda"),
        ch("Qarag‘anda nimasi bilan mashhur?", ["Toshko‘mir", "Neft", "Paxta"], ["Ekibastuz ham ko‘mir havzasi."], 103, "Qarag‘anda, Ekibastuz havzalari"),
        num("Qozoqlar 68,5, ruslar 18,9 foiz. Qolganlar necha foiz?", "12.6", ["100 − 68,5 − 18,9 = 12,6."], 104, "Qozoqlar ulushi 68% dan ortiqroq", unit="%", fig="c-qozoq-millat"),
        ch("O‘zbeklar ko‘proq qayerda?", ["Janubda", "Shimolda", "G‘arbda"], ["Turkiston viloyati va Chimkentda."], 104, "o‘zbeklar asosan respublika janubidagi"),
        ch("Elektr nimadan olinadi?", ["Ko‘proq issiqlik stansiyasidan", "Ko‘proq suvdan", "Ko‘proq shamoldan"], ["Ko‘mir ko‘p va arzon."], 104, "qismi IESlarda ishlab chiqariladi"),
    ])

lesson("Qirg‘iziston",
    figures=[kqi, nor, sul, qir, iss],
    cards=[
        card("Pasport", "Poytaxti — Bishkek. Maydoni 199,9 ming kv. km. Aholisi 6,6 mln (2020).", 106, "Bishkek shahri mamlakatning shimolida", rule=True),
        card("Tog‘lar yurti", "Yerining 90 foizi tog‘. Eng balandi — G‘alaba cho‘qqisi.", 106, "Mamlakat hududining deyarli 90% i", fig="p106-qirgiz-kosmos", rule=True),
        card("O‘rni noqulay", "Dengiz yo‘q. Tog‘ sababli katta yo‘llar ham kam o‘tadi.", 106, "iqtisodiy-geografik o‘rni ancha noqulay", rule=True),
        card("Suvi mo‘l", "Muzliklardan Norin, Chuy, Talas boshlanadi. Elektr ham suvdan.", 107, "Eng yirik GESlar Norin daryosida", fig="p106-norin", rule=True),
        card("Aholisi", "Qirg‘izlar 75 foiz, o‘zbeklar 15 foizga yaqin. Ko‘pi Farg‘ona va Chuy vodiysida.", 107, "Aholi eng zich ravishda Farg‘ona va Chuy vodiylarida", figs=["p107-qirgizlar", "p107-sulaymontog"], rule=True),
        card("Xo‘jaligi", "Oltin (Qumtor), chorva, turizm. Sayyohlar Issiqko‘lga boradi.", 107, "Qumtor dunyodagi 10 ta eng yirik oltin konlaridan", fig="p107-issiqkol", rule=True),
    ],
    examples=[
        ex("Nega GES?", "Qirg‘iziston elektrni nega asosan suvdan oladi?", ["Gaz va neft kam.", "Tog‘ daryosi tez oqadi.", "Tez suv turbinani aylantiradi."], "Yoqilg‘i kam, tez daryo ko‘p", 107, "elektr energetika asosan GESlarga tayanadi"),
        ex("Shaharda nechta?", "Aholi 6,6 mln. 34 foizi shaharda.", ["6,6 · 0,34 ≈ 2,2."], "≈ 2,2 mln", 106, "Aholisining 34% igina shaharlarda"),
    ],
    qs=[
        ch("Qumtor nima?", ["Oltin koni", "Ko‘l", "Cho‘qqi"], ["Baland Tyanshanda."], 107, "Qumtor dunyodagi 10 ta eng yirik oltin konlaridan"),
        ch("Eng katta ko‘li?", ["Issiqko‘l", "Sarez", "Balxash"], ["Sarez — Tojikistonda, Balxash — Qozog‘istonda."], 106, "xalqi uchun beqiyos ahamiyatga", fig="p107-issiqkol"),
        ch("Aholi nega vodiyda yashaydi?", ["Yeri tekis va unumdor", "Neft bor", "Dengiz yaqin"], ["Tog‘da dehqonchilik qiyin."], 107, "Aholi eng zich ravishda Farg‘ona va Chuy vodiylarida"),
        ch("G‘alaba cho‘qqisi qaysi tog‘da?", ["Tyanshan", "Pomir", "Kopetdog‘"], ["Xitoy chegarasida."], 106, "Tyanshanning eng baland tog‘i"),
        num("Aholi 6,6 mln, maydon 199,9 ming kv. km. Zichlik? (butun son)", "33", ["6600 : 199,9 ≈ 33."], 106, "Mamlakat hududining deyarli 90% i", unit="kishi"),
        ch("Qaysi shahar ikkinchi o‘rinda?", ["O‘sh", "Talas", "Norin"], ["280 mingdan ko‘p aholi."], 106, "ikkinchi shahar hisoblanadigan O‘shda"),
    ])

lesson("Turkmaniston",
    figures=[ash, tko, tur, axa, ava],
    cards=[
        card("Pasport", "Poytaxti — Ashxobod. Maydoni 491,2 ming kv. km. Aholisi 6 mln (2020).", 109, "Turkmaniston aholi soni jihatidan Markaziy Osiyoda oxirgi", fig="p109-ashxobod", rule=True),
        card("Cho‘l", "Yerining 80 foizi — Qoraqum.", 109, "ortig‘i Qoraqum cho‘liga to‘g‘ri keladi", fig="p109-turkman-kosmos", rule=True),
        card("Suv", "Asosiy suv — Amudaryo. Undan Qoraqum kanali olingan.", 109, "dunyodagi eng yirik sug‘orish kanalidir", rule=True),
        card("Gaz", "Gaz zaxirasi dunyoda 4-o‘rinda. Asosiy daromad ham gazdan.", 109, "tabiiy gaz zaxiralari bo‘yicha jahon", rule=True),
        card("Aholisi", "Turkmanlar 85 foizdan ko‘p, o‘zbeklar 10 foizga yaqin. Ko‘pi daryo bo‘yida.", 110, "Dashog‘uz va Lebap viloyatlarida", fig="p110-turkmanlar", rule=True),
        card("Faxri", "Axalteki oti gerbda ham bor. Kaspiy bo‘yida “Avaza” dam olish joyi qurilgan.", 110, "gerbida ham axalteki oti tasvirlangan", figs=["p110-axalteki", "p110-avaza"]),
    ],
    examples=[
        ex("Zichlik", "Aholi 6 mln, maydon 491,2 ming kv. km.", ["6000 : 491,2 ≈ 12."], "≈ 12 kishi", 109, "Turkmaniston aholi soni jihatidan Markaziy Osiyoda oxirgi"),
        ex("Nega GES yo‘q?", "Turkmaniston elektrni faqat issiqlik stansiyasidan oladi. Nega?", ["Gazi ko‘p.", "Daryosi kam."], "Gaz mo‘l, suv kam", 110, "elektr energiyasi faqat IESlarda"),
    ],
    qs=[
        ch("Yerining ko‘pini nima egallaydi?", ["Qoraqum cho‘li", "Kopetdog‘", "Kaspiy"], ["80 foizdan ortig‘i."], 109, "ortig‘i Qoraqum cho‘liga to‘g‘ri keladi", fig="p109-turkman-kosmos"),
        ch("Asosiy boyligi?", ["Tabiiy gaz", "Oltin", "O‘rmon"], ["Zaxirasi dunyoda 4-o‘rinda."], 109, "tabiiy gaz zaxiralari bo‘yicha jahon"),
        ch("Qoraqum kanali suvni qayerdan oladi?", ["Amudaryodan", "Sirdaryodan", "Kaspiydan"], ["Kaspiy suvi sho‘r."], 109, "Amudaryodan to‘yinadigan Qoraqum kanali"),
        ch("Ashxobod yonidagi tog‘?", ["Kopetdog‘", "Pomir", "Tavr"], ["Eron chegarasida."], 109, "tizmasi etagida joylashgan"),
        num("Aholi 6 mln, 52 foizi shaharda. Bu necha mln?", "3.12", ["6 · 0,52 = 3,12."], 109, "Turkmaniston aholisining 52% i", unit="mln"),
        ch("O‘zbeklar qayerda ko‘p?", ["Dashog‘uz va Lebapda", "Ashxobodda", "Avazada"], ["O‘zbekiston chegarasida."], 110, "Dashog‘uz va Lebap viloyatlarida"),
    ])

lesson("Tojikiston",
    figures=[dus, som, toj, aly, nok, qah, qma],
    cards=[
        card("Pasport", "Poytaxti — Dushanbe. Maydoni 141,4 ming kv. km. Aholisi 9,4 mln (2020).", 112, "Dushanbe shahri mamlakatning janubi-g‘arbidagi", figs=["p112-dushanbe", "c-qoshni-maydon"], rule=True),
        card("Eng baland joy", "Yerining 90 foizdan ko‘pi tog‘. Ismoil Somoniy cho‘qqisi — 7495 m.", 112, "Eng baland nuqtasi Ismoil Somoniy", fig="p112-somoniy", rule=True),
        card("Sarez ko‘li", "1911-yil zilzilada tog‘ quladi. Daryo to‘silib, ko‘l paydo bo‘ldi.", 112, "1911-yili kuchli zilzila natijasida", rule=True),
        card("Aholisi", "Tojiklar 85 foizga yaqin, o‘zbeklar 1 mln dan ko‘p. Shaharda faqat 26 foiz.", 113, "Aholisining 85% ga yaqin qismini tojiklar", figs=["p113-tojiklar", "c-qoshni-aholi"], rule=True),
        card("Tok — suvdan", "Eng mashhuri — Vaxsh daryosidagi Norak GESi.", 113, "Eng yirik GESlar Vaxsh daryosida", fig="p113-norak", rule=True),
        card("Alyuminiy", "Eng katta zavod Tursunzodada. Alyuminiy eksportda birinchi.", 113, "Alyuminiy Tojikiston eksporti tarkibida", fig="p113-alyuminiy-zavodi", rule=True),
    ],
    examples=[
        ex("Nega zavod bu yerda?", "Tojikistonda alyuminiy xomashyosi yo‘q. Zavod nega qurilgan?", ["Alyuminiyga juda ko‘p tok kerak.", "GES toki arzon.", "Xomashyo poyezdda keladi."], "Arzon elektr sababli", 113, "yirik GESlar ishlab chiqaradigan elektr"),
        ex("Kim zichroq?", "Tojikistonda 9,4 mln kishi 141,4 ming, Turkmanistonda 6 mln kishi 491,2 ming kv. km da.", ["9400 : 141,4 ≈ 66.", "6000 : 491,2 ≈ 12."], "Tojikiston 5 marta zichroq", 113, "aholi zichligining yuqoriligi haydaladigan"),
    ],
    qs=[
        ch("Sarez ko‘li qanday paydo bo‘lgan?", ["Zilzilada daryo to‘silgan", "Vulqon otilgan", "Odam qazigan"], ["To‘g‘onli ko‘l deyiladi."], 112, "1911-yili kuchli zilzila natijasida"),
        ch("Norak GESi qaysi daryoda?", ["Vaxsh", "Norin", "Zarafshon"], ["Norin — Qirg‘izistonda."], 113, "Eng yirik GESlar Vaxsh daryosida"),
        ch("Aholisi eng ko‘p davlat qaysi?", ["Qozog‘iston", "Tojikiston", "Turkmaniston"], ["18,7 mln."], 112, "Dushanbe shahri mamlakatning janubi-g‘arbidagi", fig="c-qoshni-aholi"),
        ch("Tojikiston va Qirg‘iziston nimasi bilan o‘xshash?", ["Tog‘li, tok suvdan", "Cho‘lli, gazga boy", "Dengiz bo‘yida"], ["Ikkisida ham dengiz yo‘q."], 113, "Qirg‘iziston singari GESlarga asoslangan"),
        num("9,4 mln aholining 26 foizi shaharda. Necha mln? (o‘ndan birgacha)", "2.4", ["9,4 · 0,26 ≈ 2,4."], 112, "shahar aholisining ulushi eng past", unit="mln"),
        ch("Pomir aholisi qanday joylashgan?", ["Siyrak, mayda qishloqda", "Juda zich", "Faqat shaharda"], ["Baland, sovuq, yer kam."], 113, "yonbag‘irlaridagi mayda qishloqlarda siyrak"),
    ])

lesson("Turkiya",
    figures=[fro, tzi, aya, efe],
    cards=[
        card("Pasport", "Poytaxti — Anqara. Maydoni 783,6 ming kv. km. Aholisi 83,7 mln (2020).", 116, "Poytaxti — Anqara shahri", rule=True),
        card("Ikki qit‘ada", "97 foizi Osiyoda, 3 foizi Yevropada. Orasida Bosfor, Marmar, Dardanell.", 116, "Bosfor va Dardanell bo‘g‘izlari ajratib turadi", rule=True),
        card("Istanbul", "Eng katta shahar, lekin poytaxt emas. Bosfor bo‘yida.", 116, "mashhur tarixiga ega Istanbuldir", fig="p117-aya-sofiya", rule=True),
        card("Tabiati", "Tog‘li, zilzila ko‘p. Daryolari — Frot va Dajla. GES ko‘p.", 116, "Eng yirik daryolari Frot, Dajla, Qizilirmoq", fig="p116-frot-ges", rule=True),
        card("Aholisi", "Turklar 75 foizdan ko‘p, kurdlar 15 foizdan ko‘p. G‘arbi zich, sharqi siyrak.", 116, "shimoli-g‘arbiy qismida aholi zichligi juda yuqori", fig="p117-turkiya-zichlik", rule=True),
        card("Xo‘jaligi", "Kiyim, gazlama, avtomobil, meva va turizm.", 117, "Mamlakat eng ko‘p xorijiy sayyohlarni", fig="p117-efes", rule=True),
    ],
    examples=[
        ex("Bosfor nega muhim?", "Kema Qora dengizdan O‘rta dengizga qanday chiqadi?", ["Bosfordan o‘tadi.", "Marmar dengiziga kiradi.", "Dardanelldan chiqadi."], "Faqat Turkiya bo‘g‘izlaridan", 116, "Bosfor va Dardanell bo‘g‘izlari ajratib turadi"),
        ex("Nega sharqi siyrak?", "Xaritada sharqi sariq. Sababini ayting.", ["Sharqi baland tog‘.", "Qishi sovuq.", "Dengiz va zavod uzoq."], "Tog‘li, sovuq, zavodi kam", 116, "Markaziy va sharqiy tog‘li hududlarida aholi", fig="p117-turkiya-zichlik"),
    ],
    qs=[
        ch("Turkiya poytaxti?", ["Anqara", "Istanbul", "Izmir"], ["Istanbul — eng katta shahar."], 116, "Poytaxti — Anqara shahri"),
        ch("Yevropadagi qismi nima deyiladi?", ["Sharqiy Frakiya", "Kichik Osiyo", "Pont"], ["Bolqon yarimorolida."], 116, "bo‘lib, Sharqiy Frakiya deb ataladi"),
        ch("Bosfor qaysi dengizlarni ulaydi?", ["Qora va Marmar", "Egey va Marmar", "Qizil va O‘rta"], ["Egey va Marmar orasida — Dardanell."], 116, "Bosfor va Dardanell bo‘g‘izlari ajratib turadi"),
        ch("Sanoat qayerda kuchli?", ["G‘arbda", "Sharqda", "Markazda"], ["Portlar va bozorlar shu yerda."], 117, "Sanoat mamlakatning g‘arbida yaxshi rivojlangan"),
        num("Aholi 83,7 mln, maydon 783,6 ming kv. km. Zichlik? (butun son)", "107", ["83 700 : 783,6 ≈ 107."], 116, "Aholi soni jihatidan Turkiya Respublikasi", unit="kishi"),
        ch("Sohil iqlimi qanday?", ["Yumshoq va nam", "Quruq va sovuq", "Doim qor"], ["Ichkarisi esa quruq, qishi sovuq."], 116, "dengizga tutash hududlarida sernam"),
    ])

lesson("Eron, Afg‘oniston, Pokiston",
    figures=[ere, afr, por, uda, sha],
    cards=[
        card("Eron", "Poytaxti — Tehron. Dengizi ikkita: Kaspiy va Fors qo‘ltig‘i. Boyligi — neft va gaz.", 119, "eng katta daromad manbai neft va gaz", fig="p119-eron-relyef", rule=True),
        card("Eron davlati", "Islom respublikasi. Eng yuqori rahbar — ruhoniy, prezident ikkinchi.", 119, "Prezident esa davlatdagi ikkinchi shaxs", rule=True),
        card("Afg‘oniston", "Poytaxti — Kobul. Dengizi yo‘q, tog‘li. Urush sababli sanoati sust.", 120, "Sanoat ishlab chiqarishi juda sust rivojlangan", fig="p120-afgon-relyef", rule=True),
        card("Afg‘on aholisi", "Pushtun, tojik, o‘zbek, xazora. O‘zbeklar 2 mln ga yaqin, shimolda.", 120, "2 millionga yaqin o‘zbeklar istiqomat qiladi", rule=True),
        card("Pokiston", "Poytaxti — Islomobod. Hind daryosi vodiysi. Federatsiya. Gazlama chiqaradi.", 121, "Pokiston ma‘muriy-siyosiy tuzilishi jihatidan federativ", fig="p121-pokiston-relyef", rule=True),
        card("Solishtiramiz", "Pokistonda aholi eng ko‘p. Eronda shahar aholisi ko‘p, Afg‘onistonda eng kam.", 121, "ya‘ni yiliga 4-4,5 mln kishiga teng", figs=["c-uch-davlat", "c-osiyo-shahar"], rule=True),
    ],
    examples=[
        ex("Kim zichroq?", "Pokiston: 220,9 mln, 803,9 ming kv. km. Eron: 84,2 mln, 1648 ming kv. km.", ["220 900 : 803,9 ≈ 275.", "84 200 : 1648 ≈ 51."], "Pokiston: 275 va 51 kishi", 121, "ya‘ni yiliga 4-4,5 mln kishiga teng"),
        ex("Bizga nega muhim?", "Afg‘onistonda tinchlik O‘zbekistonga nima beradi?", ["O‘zbekiston dengizdan uzoq.", "Afg‘oniston orqali Pokiston portiga yo‘l bor."], "Dengizga qisqa yo‘l ochiladi", 120, "davlatlarni bog‘lovchi transport yo‘llari"),
    ],
    qs=[
        ch("Qaysi davlat dengizga chiqmaydi?", ["Afg‘oniston", "Eron", "Pokiston"], ["Atrofi quruqlik."], 120, "bevosita Dunyo okeaniga chiqish"),
        ch("Kaspiyga qaysi davlat chiqadi?", ["Eron", "Pokiston", "Afg‘oniston"], ["Shimolida."], 119, "shimoli-g‘arbda Kaspiy dengizi suvlari", fig="p119-eron-relyef"),
        ch("Qorako‘l teri bo‘yicha birinchi?", ["Afg‘oniston", "Eron", "Pokiston"], ["Quruq yaylovda qorako‘l qo‘yi boqiladi."], 120, "Qorako‘l terilarni tayyorlashda Afg‘oniston"),
        ch("Pokistonning asosiy sanoati?", ["To‘qimachilik", "Kemasozlik", "Neft"], ["Paxtasi o‘zida."], 121, "ayniqsa to‘qimachilik sanoati"),
        num("Pokiston 220,9, Afg‘oniston 38,9 mln. Farqi?", "182", ["220,9 − 38,9 = 182."], 121, "ya‘ni yiliga 4-4,5 mln kishiga teng", unit="mln", fig="c-uch-davlat"),
        ch("Shahar aholisi ulushi eng kam davlat?", ["Afg‘oniston", "Hindiston", "Xitoy"], ["Har to‘rt kishidan bittasi."], 120, "Shahar joylarida aholining", fig="c-osiyo-shahar"),
    ])

lesson("Xitoy: yer va odamlar",
    figures=[xre, xte, xch, xan, uyg, tib],
    cards=[
        card("Pasport", "Poytaxti — Pekin. Maydoni 9,6 mln kv. km. Aholisi 1434 mln (2020).", 123, "U quruqlikda 14 ta davlat bilan chegaradosh", rule=True),
        card("Boshqaruv", "Sotsialistik davlat. Hokimiyat Kommunistik partiyada.", 123, "Xitoy Kommunistik partiyasiga tegishli", rule=True),
        card("G‘arb va sharq", "Sharqi tekis va serdaryo. G‘arbi tog‘ va cho‘l.", 123, "Sharqda tekislik va yassi tog‘liklar", figs=["p123-xitoy-relyef", "p123-xitoy-tekislik", "p123-xitoy-chol"], rule=True),
        card("Aholi siyosati", "Avval oilaga bitta bola. 2016-yildan ikkita, 2021-yildan uchta mumkin.", 124, "2016-yil 2 nafar, 2021-yil esa 3 nafar", rule=True),
        card("56 millat", "Xanlar 90 foizdan ko‘p. Yana 55 xalq bor: uyg‘ur, tibetlik, mo‘g‘ul.", 124, "xanlardan tashqari 55 ta mahalliy millat", figs=["p124-xanlar", "p124-uygurlar", "p124-tibetliklar"], rule=True),
        card("Zichlik", "Tekislikda 800–1000 kishi, Tibetda 1–2 kishi.", 124, "Aholining o‘rtacha zichligi har 1", rule=True),
    ],
    examples=[
        ex("Nega siyosat o‘zgardi?", "Xitoy nega ko‘p bolaga ruxsat berdi?", ["Bola kam tug‘ildi.", "Keksalar ko‘paydi.", "Ishchi kamayadi."], "Aholi qarigani uchun", 123, "qariyalar ulushi tobora ortib"),
        ex("Odam qayerda?", "Aholining 90 foizi qaysi tomonda yashaydi?", ["Sharqi tekis.", "Yeri unumdor, daryo ko‘p.", "Dengiz yaqin."], "Sharqda", 124, "Xuanxe va Yanszi daryolari oralig‘idagi", fig="p123-xitoy-relyef"),
    ],
    qs=[
        ch("Xitoy nechta davlat bilan chegaradosh?", ["14", "10", "7"], ["Rossiya, Hindiston, Qozog‘iston va boshqalar."], 123, "U quruqlikda 14 ta davlat bilan chegaradosh"),
        ch("Eng ko‘p sonli xalqi?", ["Xanlar", "Uyg‘urlar", "Manjurlar"], ["90 foizdan ko‘p."], 124, "xanlardan tashqari 55 ta mahalliy millat"),
        ch("Gonkong 1997-yilgacha kimga qaragan?", ["Buyuk Britaniyaga", "Portugaliyaga", "Yaponiyaga"], ["Portugaliyaga Makao qaragan."], 123, "Buyuk Britaniyaning sobiq mustamlakasi Gonkong"),
        ch("Musulmonlar asosan qayerda?", ["Shinjon-Uyg‘urda", "Tibetda", "Shanxayda"], ["Shimoli-g‘arbda."], 124, "Musulmonlar asosan"),
        num("Aholi 1434 mln, 61 foizi shaharda. Necha mln? (butun son)", "875", ["1434 · 0,61 ≈ 875."], 124, "qatoriga Shanxay, Pekin, Gonkong", unit="mln"),
        ch("Buyuk tekislik qaysi daryolar orasida?", ["Xuanxe va Yanszi", "Amur va Ili", "Ganga va Hind"], ["U yer juda zich."], 124, "Xuanxe va Yanszi daryolari oralig‘idagi"),
    ])

lesson("Xitoy xo‘jaligi",
    figures=[pek, uch, sho, zon, xul],
    cards=[
        card("Dunyo zavodi", "Po‘lat, avtomobil, telefon, kiyim — birinchi o‘rin.", 125, "Xitoy jahonda birinchi o‘rinni egallaydi", rule=True),
        card("Ko‘mir", "Yiliga 4 mlrd tonnaga yaqin. Tokning 70 foizi issiqlik stansiyasidan.", 125, "yiliga 4 milliard tonnaga yaqin ko‘mir", rule=True),
        card("Tutun", "Ko‘p ko‘mir yoqiladi. Shuning uchun Pekin havosi iflos.", 125, "ekologik vaziyatning keskinlashishiga", fig="p125-pekin-havo", rule=True),
        card("“Uch dara”", "Dunyodagi eng katta GES. Yanszi daryosida.", 125, "Yanszi daryosida dunyodagi eng yirik", fig="p125-uch-dara", rule=True),
        card("Dehqonchilik", "Yerning 9 foizi bilan insoniyatning 18 foizini boqadi. Asosiy ekin — sholi.", 126, "Dunyodagi jami ekin maydonlarining 9% iga", figs=["p126-sholi", "c-xitoy-ulush"], rule=True),
        card("Uch zona", "Sharqiy — eng boy, port va zavod. Markaziy va G‘arbiy — xomashyo.", 126, "Sharqiy iqtisodiy rayon o‘zining tabiiy", fig="p126-xitoy-zonalar", rule=True),
    ],
    examples=[
        ex("Sharqi nega boy?", "Xitoyning sharqiy zonasi nega oldinda?", ["Dengiz portlari bor.", "Aholisi zich, ishchi ko‘p.", "Yeri tekis."], "Port, ishchi va tekis yer", 126, "dengizbo‘yi hududlari, Shanxay, Pekin", fig="p126-xitoy-zonalar"),
        ex("Choy", "Dunyoda har 100 kg choyning 41 kg i Xitoyda. Qolganlar nechta?", ["100 − 41 = 59."], "59 kg — boshqa davlatlarda", 126, "Dunyodagi jami ekin maydonlarining 9% iga", fig="c-xitoy-ulush"),
    ],
    qs=[
        ch("“Uch dara” GESi qaysi daryoda?", ["Yanszi", "Xuanxe", "Amur"], ["Eng uzun daryosi."], 125, "Yanszi daryosida dunyodagi eng yirik"),
        ch("Pekin havosi nega iflos?", ["Ko‘mir ko‘p yoqiladi", "Vulqon bor", "Dengiz yaqin"], ["Yoqilg‘ining 95 foizi — ko‘mir."], 125, "ekologik vaziyatning keskinlashishiga"),
        ch("Eng yuqori ulush qaysi mahsulotda?", ["Choy", "Sholi", "Bug‘doy"], ["41,2 foiz."], 126, "Dunyodagi jami ekin maydonlarining 9% iga", fig="c-xitoy-ulush"),
        ch("Eng rivojlangan zona?", ["Sharqiy", "Markaziy", "G‘arbiy"], ["Dengiz bo‘yida."], 126, "Sharqiy iqtisodiy rayon o‘zining tabiiy", fig="p126-xitoy-zonalar"),
        num("Xitoy 7,8 trln kVt·soat tok ishlab chiqardi. Bu dunyoning 28 foizi. Dunyoda necha trln? (butun son)", "28", ["7,8 : 0,28 ≈ 28."], 125, "energiyasi ishlab chiqarish hajmiga ko‘ra", unit="trln"),
        ch("Xitoy qaysi mahsulotda birinchi emas?", ["Makkajo‘xori", "Sholi", "Choy"], ["Unda AQSH oldinda."], 126, "Dunyodagi jami ekin maydonlarining 9% iga"),
    ])

lesson("Koreya Respublikasi",
    figures=[seu, ktg, kah, kem, aes],
    cards=[
        card("Pasport", "Poytaxti — Seul. Maydoni 100,2 ming kv. km. Aholisi 51,8 mln (2020).", 128, "Koreya yarimorolining janubiy qismida", fig="p128-seul", rule=True),
        card("Tog‘li yurt", "Yeri tog‘li, ekin joyi kam. Foydali qazilmasi ham oz.", 128, "dehqonchilikka yaroqli yerlar ko‘p emas", fig="p128-koreya-tog", rule=True),
        card("Musson", "Yozi issiq va nam. Qishi quruq.", 128, "musson shamollari ta‘sirida shakllanadi", rule=True),
        card("Aholi qariyapti", "Bola 12 foiz, keksa 16 foiz. 99 foizi — koreys.", 128, "tabiiy ko‘payishning pastligi", rule=True),
        card("Seul atrofi", "Aholining yarmi ko‘k va qizil joyda — Seul yonida.", 129, "mamlakatda aholining hududiy taqsimlanishi", fig="p128-koreya-aholi"),
        card("Mo‘jiza", "Xomashyosiz boyidi. Kema — dunyoda birinchi. Samsung, Hyundai.", 129, "kemalarni ishlab chiqarish bo‘yicha mamlakat", figs=["p129-kemasozlik", "p129-aes"], rule=True),
    ],
    examples=[
        ex("Qanday boyidi?", "Koreyada neft ham, ko‘p temir ham yo‘q. Qanday boyidi?", ["Xomashyoni sotib oldi.", "Odamlari ta‘limli, mehnatkash.", "Tayyor kema, telefon sotdi."], "Bilim va tayyor mahsulot bilan", 129, "ijtimoiy-iqtisodiy rivojlanishda ulkan yutuqlarga"),
        ex("Zichlik", "Aholi 51,8 mln, maydon 100,2 ming kv. km.", ["51 800 : 100,2 ≈ 517."], "≈ 517 kishi", 129, "zichligining o‘rtacha ko‘rsatkichi ancha yuqori"),
    ],
    qs=[
        ch("Nimada dunyoda birinchi?", ["Kema qurishda", "Neftda", "Paxtada"], ["Katta kemalarni ko‘p quradi."], 129, "kemalarni ishlab chiqarish bo‘yicha mamlakat", fig="p129-kemasozlik"),
        ch("Quruqlikda kim bilan chegaradosh?", ["KXDR", "Xitoy", "Yaponiya"], ["Faqat shimoliy qo‘shnisi."], 128, "shimolda Koreya Xalq Demokratik"),
        num("Bola 12, keksa 16 foiz. 15–64 yoshlilar necha foiz?", "72", ["100 − 12 − 16 = 72."], 128, "tabiiy ko‘payishning pastligi", unit="%"),
        ch("Bola kam tug‘ilsa nima bo‘ladi?", ["Ishchi yetmaydi", "Yer ko‘payadi", "Shahar yo‘qoladi"], ["Pensiyaga ham pul qiyin topiladi."], 128, "ishchi kuchi bilan ta‘minlanganlik"),
        ch("Qaysi biri Koreya kompaniyasi?", ["Hyundai", "Toyota", "Sony"], ["Qolgan ikkisi — Yaponiyaniki."], 129, "boshqa dunyoga mashhur transmilliy"),
        ch("O‘zbekiston savdosida Koreya nechanchi (2020)?", ["4", "1", "10"], ["Oldinda Xitoy, Rossiya, Qozog‘iston."], 129, "Xitoy, Rossiya va Qozog‘istondan keyingi"),
    ])

lesson("Yaponiya",
    figures=[imp, fud, tok, tdo, sin, kio],
    cards=[
        card("Pasport", "Poytaxti — Tokio. Maydoni 377,9 ming kv. km. Aholisi 126 mln (2020).", 131, "Kanto tekisligida joylashgan", fig="p132-tokio", rule=True),
        card("6800 orol", "To‘rttasi katta: Xonsyu, Xokkaydo, Kyusyu, Sikoku.", 131, "4 ta yirik orol — Xonsyu, Xokkaydo", rule=True),
        card("Imperator", "Konstitutsion monarxiya. Ishni bosh vazir boshqaradi.", 131, "imperator maqomiga ega bo‘lgan", fig="p131-imperator", rule=True),
        card("Zilzila yurti", "Zilzila va sunami ko‘p. Eng baland tog‘ — Fudziyama vulqoni.", 131, "zilzila va sunamilar tez-tez", fig="p131-fudziyama", rule=True),
        card("Tokaydo", "Shaharlar tutashib ketgan. Bunday joy megalopolis deyiladi.", 132, "hisobiga Tokaydo megalopolisi shakllangan", fig="p132-tokaydo", rule=True),
        card("Mo‘jiza", "Urushdan keyin tez tiklandi. Toyota, Sony, tezyurar poyezd.", 132, "Yaponiya sanoati eng zamonaviy texnologiyalarga", figs=["p133-sinkansen", "p133-kioto"], rule=True),
    ],
    examples=[
        ex("Nega metall sotib oladi?", "Yaponiya zavodi ko‘p. Lekin ruda va neftni chetdan oladi. Nega?", ["Yer ostida ruda va neft oz.", "Zavodga xomashyo kerak."], "O‘z boyligi kam", 131, "Yaponiya foydali qazilmalarga boy emas"),
        ex("Keksalar", "Aholi 126 mln. Keksalar 29 foiz.", ["126 · 0,29 ≈ 36,5."], "≈ 36,5 mln", 131, "tarkibida qariyalarning ulushi eng yuqori"),
    ],
    qs=[
        ch("Tokio qaysi orolda?", ["Xonsyu", "Xokkaydo", "Kyusyu"], ["Eng katta orol."], 131, "eng yirik oroli Xonsyuning sharqida"),
        ch("Zilzila nega ko‘p?", ["Plitalar tutashgan joyda", "Shahar ko‘p", "Yomg‘ir ko‘p"], ["Tinch okean halqasida."], 131, "Tinch okean seysmik mintaqasida joylashgani"),
        ch("Tokaydo nima?", ["Tutashgan shaharlar", "Tunnel", "Vulqon"], ["Xonsyuning janubi-sharqida."], 132, "hisobiga Tokaydo megalopolisi shakllangan", fig="p132-tokaydo"),
        ch("Eng ko‘p ekiladigan ekin?", ["Sholi", "Paxta", "Bug‘doy"], ["Yerning yarmida."], 132, "Sholi jami ekin maydonlarining yarmiga"),
        ch("Nimaning zaxirasi bo‘yicha birinchi?", ["Yod", "Neft", "Temir"], ["Yod kam uchraydi."], 131, "zaxiralari bo‘yicha dunyoda 1-o‘rinda"),
        num("Aholi 126 mln, maydon 377,9 ming kv. km. Zichlik? (butun son)", "333", ["126 000 : 377,9 ≈ 333."], 132, "Kanto tekisligida aholi zichligi eng yuqori", unit="kishi"),
    ])

lesson("Hindiston",
    figures=[him, dek, tar, toh, hzi, ban, ipa],
    cards=[
        card("Pasport", "Poytaxti — Dehli. Maydoni 3,3 mln kv. km. 28 shtatli federatsiya.", 134, "Tarkibida 28 ta shtat va 8 ta ittifoqdosh", rule=True),
        card("Eng ko‘p aholi", "2020-yil 1400 mln edi. 2023-yilda Xitoydan o‘tib, birinchi bo‘ldi.", 134, "yaqin yillarda Hindiston jahonning aholisi eng ko‘p", rule=True),
        card("Tabiati", "Shimolda Himolay, o‘rtada savanna, g‘arbda Tar cho‘li.", 134, "sayyoramizdagi eng baland tog‘lar", figs=["p134-himolay", "p134-dekan", "p134-tar-choli"], rule=True),
        card("Ko‘p millat, ko‘p din", "Hinduiylar 80, musulmonlar 14 foiz. Rasmiy tili — hind va ingliz.", 135, "Aholining 80% i induizm diniga mansub", rule=True),
        card("Boburiylar", "Toj Mahalni ular qurgan. Agra shahrida.", 135, "Agra shahridagi Toj Mahal majmuasidir", fig="p135-toj-mahal"),
        card("Tafovutlar", "Bangalorda dasturchilar, qishloqda qo‘l mehnati.", 135, "Bangalor shahri butun dunyoga mashhur", figs=["p135-bangalor", "p135-ipak"], rule=True),
    ],
    examples=[
        ex("Nega yiliga 2–3 hosil?", "Hindistonda bir yerdan yiliga 2–3 marta hosil olinadi. Nega?", ["Qishi iliq.", "Yozda yomg‘ir ko‘p.", "Yer sug‘oriladi."], "Yil bo‘yi issiq", 134, "yiliga 2-3 marta hosil yig‘ib olinadi"),
        ex("Odam qayerda zich?", "Xaritadagi qora joylarni toping.", ["Shimolda — Ganga vodiysi.", "Janubda — dengiz bo‘yi.", "Yeri tekis, suvi bor."], "Ganga vodiysi va sohilda", 135, "Aholi zichligi Ganga daryosi vodiysi", fig="p135-hindiston-zichlik"),
    ],
    qs=[
        ch("Asosiy dini?", ["Hinduiylik (induizm)", "Buddizm", "Islom"], ["80 foizi."], 135, "Aholining 80% i induizm diniga mansub"),
        ch("Dasturchilar shahri?", ["Bangalor", "Agra", "Kolkata"], ["Texnoparklari bor."], 135, "Bangalor shahri butun dunyoga mashhur", fig="p135-bangalor"),
        ch("Ganga qayerdan boshlanadi?", ["Himolaydan", "Dekandan", "Tardan"], ["Bengaliya qo‘ltig‘iga quyiladi."], 134, "Bengaliya qo‘ltig‘iga quyiladigan Ganga"),
        ch("Aholi qayerda siyrak?", ["Himolayda", "Ganga vodiysida", "Sohilda"], ["Baland, sovuq."], 135, "baland Himolay tog‘i yonbag‘irlari", fig="p135-hindiston-zichlik"),
        num("Aholi 1400 mln, 35 foizi shaharda. Necha mln?", "490", ["1400 · 0,35 = 490."], 135, "Mamlakatning urbanizatsiya darajasi 35%", unit="mln"),
        ch("Davlat tuzilishi?", ["Federatsiya", "Unitar", "Monarxiya"], ["28 shtat bor."], 134, "Tarkibida 28 ta shtat va 8 ta ittifoqdosh"),
    ])

lesson("Fors qo‘ltig‘i arab davlatlari",
    figures=[mfo, arc, chu, kuv, kab, table("t-fors", ["Davlat", "Poytaxt", "Aholi, mln"], [["Saudiya Arabistoni", "Ar-Riyod", "35"], ["BAA", "Abu Dabi", "9,8"], ["Ummon", "Maskat", "4,7"], ["Kuvayt", "Al Kuvayt", "4,7"], ["Qatar", "Doxa", "2,8"], ["Bahrayn", "Manama", "1,5"]])],
    cards=[
        card("Olti davlat", "Hammasi monarxiya. Eng kattasi — Saudiya Arabistoni.", 137, "davlatlarining barchasi monarxiya", figs=["m-fors", "t-fors"], rule=True),
        card("Qulay joy", "Osiyo, Afrika, Yevropa yaqin. Dengiz yo‘li o‘tadi.", 137, "uchta qit‘a — Osiyo, Afrika va Yevropa", rule=True),
        card("Issiq cho‘l", "Yozda 45 darajadan oshadi. Yiliga 100 mm ham yomg‘ir yog‘maydi.", 137, "asosiy tabiat zonasi tropik cho‘llardir", fig="p137-arabiston-choli", rule=True),
        card("Suv dengizdan", "Daryo yo‘q. Dengiz suvi zavodda chuchuklashtiriladi.", 137, "dengiz suvini chuchuklashtirish katta ahamiyat", fig="p138-chuchuklashtirish", rule=True),
        card("Chet ellik ishchilar", "BAA aholisining 90 foizga yaqini — chet ellik.", 138, "aholisining muhim xususiyati xorijiy migrantlar", fig="p138-kuvayt", rule=True),
        card("Daromadi", "Neft va gaz. Yana bank, savdo, turizm. Makka va Madinaga ziyoratchilar keladi.", 138, "Neft va gaz eksporti mintaqa", fig="p138-kaba", rule=True),
    ],
    examples=[
        ex("Nega chet ellik ko‘p?", "BAA da nega chet ellik ishchi ko‘p?", ["Neft ko‘p ish joyi ochdi.", "Mahalliy aholi oz.", "Maosh yuqori."], "Ish ko‘p, mahalliy aholi oz", 138, "aholisining muhim xususiyati xorijiy migrantlar"),
        ex("Zichlik", "Bahrayn: 1,5 mln kishi, 0,8 ming kv. km. Saudiya: 35 mln, 2149,7 ming.", ["1500 : 0,8 = 1875.", "35 000 : 2149,7 ≈ 16."], "Bahrayn 1875, Saudiya 16 kishi", 137, "eng yirik davlat Saudiya Arabistonidir", fig="t-fors"),
    ],
    qs=[
        ch("Xaritada 4-raqam qaysi davlat?", ["BAA", "Kuvayt", "Bahrayn"], ["Poytaxti — Abu Dabi."], 137, "davlatlarining barchasi monarxiya", fig="m-fors"),
        ch("Ichimlik suvi qayerdan olinadi?", ["Dengiz suvi tozalanadi", "Katta daryodan", "Muzlikdan"], ["Yer osti suvi ham ishlatiladi."], 137, "dengiz suvini chuchuklashtirish katta ahamiyat"),
        ch("Qatar poytaxti?", ["Doxa", "Maskat", "Manama"], ["Maskat — Ummon, Manama — Bahrayn."], 137, "davlatlarining barchasi monarxiya", fig="t-fors"),
        ch("Qaysi davlat orolda?", ["Bahrayn", "Qatar", "Ummon"], ["Qolganlari yarimorolda."], 137, "kichik orollarda joylashgan Bahrayndan"),
        ch("BAA qanday davlat?", ["Yetti amirlik federatsiyasi", "Respublika", "Unitar davlat"], ["Dubay — amirliklardan biri."], 137, "yettita amirliklar federatsiyasi"),
        num("Saudiya aholisi 35 mln. 30 foizi chet ellik. Necha mln?", "10.5", ["35 · 0,3 = 10,5."], 138, "aholisining muhim xususiyati xorijiy migrantlar", unit="mln"),
        ch("Asosiy ekin?", ["Xurmo", "Sholi", "Kartoshka"], ["Issiq va quruqqa chidaydi."], 138, "ekini xurmo palmasi hisoblanadi"),
    ])
sys.exit(finish())
