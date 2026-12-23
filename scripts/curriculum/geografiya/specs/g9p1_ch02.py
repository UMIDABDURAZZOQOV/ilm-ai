import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-9/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
start("geo-uz-g9-p1", 2, "Tabiiy resurslar va yer osti", "grade9/g9p1-ch02-tabiiy-resurslar.json", first=6)
res = P("tabiiy-resurslar", 21, "54,66,527,295.5")
tab = P("tabiiy-xarita", 24, "69,69,541,379")
och = P("zilzila-ochogi", 26, "308,257,545,429.5")
pli = P("litosfera-plitalari", 26, "325,530,539,680")
uy = P("zilzilabardosh-uylar", 27, "211,515,545,682", ["211,654,470,682"])
tz = P("toshkent-zilzilasi", 28, "374,122,541,262")
mt = P("mineral-tasnifi", 29, "50,428,305,668")
kon = P("konni-ozlashtirish", 33, "298,457,528,682")
qaz = ours("geografiya-8/m-uzb-qazilma.webp"); tog = ours("geografiya-8/m-uzb-tog.webp")
rt = ours("geografiya-8/p103-resurs-turlari.webp")
olt = ours("geografiya-9/c-oltin.webp")
qam = ours("geografiya-8b/p093-qamchiq.webp"); mur = ours("geografiya-8b/p053-muruntov.webp"); ang = ours("geografiya-8b/p038-angren.webp")

lesson("Tabiiy sharoit va tabiiy resurslar",
    figures=[res],
    cards=[
        card("Resurs — olinadi", "Neft, suv, yer, o‘rmon, quyosh nuri. Ularni ishlatamiz.", 20, "Tabiiy resurslar (tabiiy boyliklar)", fig="p021-tabiiy-resurslar", rule=True),
        card("Sharoit — yordam beradi yoki xalal", "Tekis yer, issiq yoz, baland tog‘. Ularni olib bo‘lmaydi.", 20, "qulaylik yoki noqulaylik", rule=True),
        card("Tugaydigan", "Neft, gaz, ko‘mir. Ishlatgan sari kamayadi.", 20, "tugash ehtimoli mavjud", rule=True),
        card("Tugamaydigan", "Quyosh va shamol. Ishlatsak ham kamaymaydi.", 20, "zaxirasi kamaymaydigan yoki muntazam", fig="p021-tabiiy-resurslar", rule=True),
        card("Cho‘l va adir", "Cho‘l — chorva, neft, gaz, quyosh stansiyasi. Adir — dehqonchilik.", 21, "Cho‘l mintaqasi foydali qazilmalarga boy", rule=True),
        card("Tog‘ va yaylov", "Tog‘ — ruda, dorivor o‘simlik, dam olish. Yaylov — qor va muz, ya’ni suv manbayi.", 21, "Ushbu mintaqadagi qor va muzliklarning", rule=True),
    ],
    examples=[
        ex("Sharoitmi, resursmi?", "«G‘arbda yer tekis, yo‘l qurish oson». Bu nima?", ["Tekis yerni olib ketmaymiz.", "U ishni osonlashtiradi."], "Tabiiy sharoit", 20, "hamda tabiiy omillardan iborat"),
        ex("Qaysi mintaqa?", "Balandlik 1 800 m. Bu qaysi mintaqa?", ["Adir — 1 200 m gacha.", "Tog‘ — 1 200 dan 2 800 m gacha."], "Tog‘ mintaqasi", 21, "m dan 2700–2800 m gacha) va yaylov"),
    ],
    qs=[
        ch("Qaysi biri tabiiy resurs?", ["Tabiiy gaz", "Tekis relyef", "Yumshoq qish"], ["Qaysini olib ishlatamiz?", "Gazni."], 20, "Tabiiy resurslar (tabiiy boyliklar)"),
        ch("Qaysi resurs tugamaydi?", ["Shamol", "Ko‘mir", "Neft"], ["Shamol har kuni esadi.", "Shamol."], 20, "zaxirasi kamaymaydigan yoki muntazam", fig="p021-tabiiy-resurslar"),
        ch("Neft va gaz qaysi mintaqada ko‘p?", ["Cho‘lda", "Yaylovda", "Adirda"], ["Buxoro, Qarshi cho‘llari.", "Cho‘l."], 21, "Cho‘l mintaqasi foydali qazilmalarga boy"),
        ch("700 m balandlik — qaysi mintaqa?", ["Adir", "Cho‘l", "Yaylov"], ["500 dan 1 200 m gacha.", "Adir."], 21, "m dan 1000–1200 m gacha"),
        ch("Yaylov mintaqasi nega muhim?", ["Qor va muz daryolarga suv beradi", "Neft konlari ko‘p", "Paxta yaxshi o‘sadi"], ["Baland, sovuq.", "Muz erib suvga aylanadi."], 21, "Ushbu mintaqadagi qor va muzliklarning"),
        ch("Lalmikor dehqonchilik qayerda?", ["Adirning yuqori qismida", "Cho‘l markazida", "Muzliklar yonida"], ["Yomg‘ir yetarli joy kerak.", "Adir."], 21, "Adirlarning yuqoriroq qismlarida"),
    ])

lesson("Relyef xo‘jalikka qanday ta’sir qiladi?",
    figures=[tab, tog, qam],
    cards=[
        card("Tekislik ko‘p", "Yurtimizning 78,7 foizi tekislik. 21,3 foizi tog‘ va tog‘ oralig‘i.", 24, "hududining 78,7% ini tekisliklar", fig="p024-tabiiy-xarita", rule=True),
        card("Balandga chiqsak", "Havo soviydi, yog‘in ko‘payadi. Daryolar ham tog‘dan boshlanadi.", 23, "yog‘in miqdori ortib boradi", fig="m-uzb-tog", rule=True),
        card("Odamlar qayerda?", "Tekislik va vodiyda. Yer unumdor, uy qurish oson.", 23, "tekisliklarda, qulay sharoitga ega daryo", fig="p024-tabiiy-xarita", rule=True),
        card("Dala", "Tekis yer — sug‘orish oson. Tik yonbag‘irda tuproq yuviladi (eroziya).", 23, "bag‘irlar esa eroziyaga moyil", rule=True),
        card("Yo‘l", "Tekisda arzon. Tog‘da tunnel va ko‘prik kerak. Masalan, Qamchiq dovoni.", 24, "Qamchiq kabi dovonlardan o‘tgan", fig="p093-qamchiq", rule=True),
        card("Sanoat va dam olish", "Zavodlar tekislikda, kon yaqinida. Tog‘ esa salqin — sayyohlar uchun.", 25, "tekisliklar va tog‘oldi hududlar esa neft", rule=True),
    ],
    examples=[
        ex("Tekislik maydoni", "448,9 ming kv. km ning 78,7 foizi necha?", ["448,9 · 0,787.", "≈ 353,3."], "≈ 353 ming kv. km", 24, "hududining 78,7% ini tekisliklar", fig="p024-tabiiy-xarita"),
        ex("Qaysi yer kimga?", "Ikki yer bor: tekis vodiy va tik qoya. Paxta qayerga ekiladi?", ["Paxtaga suv va texnika kerak.", "Tik joyda ikkalasi ham qiyin."], "Tekis vodiyga", 24, "texnikalardan foydalanish qiyin"),
    ],
    qs=[
        ch("Yurtimizda qaysi relyef ko‘p?", ["Tekislik", "Baland tog‘", "Tog‘ oralig‘i botig‘i"], ["78,7 foiz.", "Tekislik."], 24, "hududining 78,7% ini tekisliklar", fig="p024-tabiiy-xarita"),
        ch("Tog‘ga chiqsak, nima ortadi?", ["Yog‘in", "Harorat", "Aholi zichligi"], ["Havo soviydi.", "Yog‘in ko‘payadi."], 23, "yog‘in miqdori ortib boradi"),
        ch("Tik yonbag‘irda nega dala kam?", ["Tuproq yuvilib ketadi", "Quyosh tushmaydi", "Havo yetmaydi"], ["Suv tez oqadi.", "Tuproqni olib ketadi."], 23, "bag‘irlar esa eroziyaga moyil"),
        ch("Dovondan yo‘l o‘tkazish uchun nima quriladi?", ["Tunnel", "Kanal", "Suv ombori"], ["Tog‘ ichidan o‘tish kerak.", "Tunnel."], 24, "Qamchiq kabi dovonlardan o‘tgan", fig="p093-qamchiq"),
        ch("Atrofi tog‘ bilan o‘ralgan past joy nima?", ["Vodiy", "Plato", "Orol"], ["Farg‘ona kabi.", "Vodiy."], 23, "atrofi tog‘lar bilan o‘ralgan botiq"),
        num("Tekislik 78,7 foiz. Tog‘lar bilan botiqlar-chi?", "21.3", ["100 − 78,7.", "21,3."], 24, "21,3% ini tog‘lar", unit="%"),
    ])

lesson("Zilzila va uning oqibatlari",
    figures=[och, pli, uy, tz],
    cards=[
        card("Nega yer silkinadi?", "Yer qobig‘i plitalardan iborat. Ular itarishadi, jinslar sinadi — to‘lqin tarqaladi.", 26, "jinslarining sinishiga, yorilishiga sabab", fig="p026-litosfera-plitalari", rule=True),
        card("O‘choq va epitsentr", "O‘choq — chuqurda, sinish joyi. Epitsentr — uning tepasi, yer yuzida.", 26, "bosim va kuchlanish", fig="p026-zilzila-ochogi", rule=True),
        card("Talafot nimaga bog‘liq?", "Kuchiga, aholi zichligiga, bino turiga, vaqtiga, epitsentrga yaqinligiga, yerning qattiqligiga.", 27, "chalik yaqin bo‘lsa, talafot ham", rule=True),
        card("Toshkent, 1966-yil", "26-aprel, soat 5:23. 8 ball, magnituda 5,3. 300 ming kishi uysiz qoldi.", 28, "1966-yilning 26-aprelida", fig="p028-toshkent-zilzilasi", rule=True),
        card("Oldini olib bo‘lmaydi", "Kunini aniq aytib ham bo‘lmaydi. Lekin mustahkam uy qursa bo‘ladi.", 27, "aniq prognoz qilish imkonsiz", rule=True),
        card("Mustahkam uy", "Yengil tom, kichik deraza, beton bog‘lama. Poydevorda zarbani yutadigan shina.", 27, "Uy poydevorida zarbani yutish uchun", fig="p027-zilzilabardosh-uylar", rule=True),
    ],
    examples=[
        ex("Qayerda xavfliroq?", "Bir xil zilzila: biri cho‘lda, biri katta shaharda. Qayerda talafot ko‘p?", ["Shaharda odam va bino ko‘p.", "Cho‘lda deyarli hech kim yo‘q."], "Katta shaharda", 27, "shaharlarda aholi siyrak yashaydigan"),
        ex("Tun va kun", "Zilzila yarim tunda bo‘ldi. Odamlar qayerda edi?", ["Tunda hamma uyda.", "Demak, uylar mustahkamligi hal qiladi."], "Uylarida", 27, "xonadonlarda zilziladan ko‘proq"),
    ],
    qs=[
        ch("Zilzilaning asosiy sababi nima?", ["Plitalar harakati", "Kuchli yomg‘ir", "Quyosh issig‘i"], ["Yer qobig‘i siljiydi.", "Plitalar."], 26, "jinslarining sinishiga, yorilishiga sabab", fig="p026-litosfera-plitalari"),
        ch("Epitsentr qayerda?", ["O‘choqning tepasida, yer yuzida", "Yer yadrosida", "Eng yaqin shaharda"], ["Rasmga qarang.", "O‘choq ustidagi nuqta."], 26, "Zilzilalar inson xo‘jalik faoliyati", fig="p026-zilzila-ochogi"),
        ch("Qaysi yer xavfsizroq?", ["Qattiq tosh ustida", "Yumshoq tuproq ustida", "Nam qum ustida"], ["Yumshoq yer ko‘p tebranadi.", "Qattiq tosh."], 27, "qattiq tog‘ jinslari ustidagi"),
        ch("Odam faoliyati ham zilzila chaqiradimi?", ["Ha, kuchsizroq", "Ha, eng kuchlisini", "Hech qachon"], ["Katta to‘g‘on, kon bo‘shlig‘i.", "Bunday zilzila kuchsizroq."], 26, "tan kuchsizroq bo‘ladi"),
        num("Toshkent zilzilasi necha ball bo‘lgan?", "8", ["1966-yil.", "8 ball."], 28, "Zilzilaning kuchi 8 ball", unit="ball", fig="p028-toshkent-zilzilasi"),
        ch("Zilzilabardosh uyning tomi qanday bo‘ladi?", ["Yengil", "Og‘ir beton", "Qalin tuproqli"], ["Yiqilsa, og‘ir tom xavfli.", "Yengil."], 27, "Devorlarni qurishda yengil materiallardan", fig="p027-zilzilabardosh-uylar"),
    ])

lesson("O‘zbekistonning mineral resurslari",
    figures=[mt, qaz, mur, ang],
    cards=[
        card("Uch guruh", "Yoqilg‘i: neft, gaz, ko‘mir. Ma’danli: oltin, mis. Noma’dan: tuz, marmar.", 29, "issiqlik va elektr energiyasini", fig="p029-mineral-tasnifi", rule=True),
        card("2 537 ta kon", "2023-yil hisobi. Oltin, uran, mis bo‘yicha dunyoda oldingi o‘rinlardamiz.", 29, "mineral resurslarning 2537 ta koni", rule=True),
        card("Gaz va neft", "Gaz — Qashqadaryo, Buxoro, Qoraqalpog‘iston. Eng yirik neft koni — Ko‘kdumaloq.", 29, "eng yirik neft koni Qashqadaryo", fig="m-uzb-qazilma", rule=True),
        card("Ko‘mir va uran", "Ko‘mir — Angren, Sharg‘un, Boysun. Uran — Uchquduq.", 30, "Uran konlarining asosiy qismi Navoiy", fig="p038-angren", rule=True),
        card("Oltin va mis", "Oltin — Muruntov (Navoiy). Mis — Olmaliq atrofi (Toshkent viloyati).", 30, "Oltinning eng yirik konlari", fig="p053-muruntov", rule=True),
        card("Tuz va marmar", "Kaliy — Tubegatan. Osh tuzi — Borsakelmas. Marmar — G‘ozg‘on.", 30, "ulardan eng yirigi Navoiy viloyatidagi", fig="m-uzb-qazilma", rule=True),
    ],
    examples=[
        ex("Qaysi guruh?", "Uran — ma’danmi, yoqilg‘imi?", ["Uran atom stansiyasida energiya beradi.", "Sxemada yoqilg‘i-energetika qatorida."], "Yoqilg‘i-energetika", 29, "issiqlik va elektr energiyasini", fig="p029-mineral-tasnifi"),
        ex("Qayerda kon oz?", "Xorazm, Sirdaryo va Andijonda kon kam. Nega Xorazmda?", ["Yer daryo loyqasidan hosil bo‘lgan.", "Ruda tog‘ jinslarida bo‘ladi."], "Yer loyqadan, tog‘ jinsi yo‘q", 31, "Ayni paytda, Xorazm, Sirdaryo va Andijon"),
    ],
    qs=[
        ch("Qaysi biri noma’dan resurs?", ["Marmar", "Mis", "Ko‘mir"], ["Metall ham, yoqilg‘i ham emas.", "Marmar."], 30, "marmar konlari bilan mashhur", fig="p029-mineral-tasnifi"),
        ch("Muruntov koni nimaga boy?", ["Oltin", "Neft", "Ko‘mir"], ["Navoiy, Qizilqum.", "Oltin."], 30, "Oltinning eng yirik konlari", fig="p053-muruntov"),
        ch("Eng yirik neft koni qaysi viloyatda?", ["Qashqadaryo", "Xorazm", "Sirdaryo"], ["Ko‘kdumaloq.", "Qashqadaryo."], 29, "eng yirik neft koni Qashqadaryo"),
        ch("Uchquduqda nima qazib olinadi?", ["Uran", "Kaliy tuzi", "Tabiiy gaz"], ["Navoiy viloyati.", "Uran."], 30, "Uran konlarining asosiy qismi Navoiy", fig="m-uzb-qazilma"),
        ch("Mis konlari qayerda?", ["Toshkent viloyatida", "Buxoroda", "Xorazmda"], ["Olmaliq, Qurama tog‘i.", "Toshkent viloyati."], 30, "Mis rudalarining yirik konlari"),
        ch("Qaysi juft to‘g‘ri?", ["Angren — ko‘mir", "G‘ozg‘on — neft", "Tubegatan — oltin"], ["G‘ozg‘on — marmar, Tubegatan — tuz.", "Angren — ko‘mir."], 30, "kabi ko‘mir konlari mavjud", fig="p038-angren"),
    ])

lesson("Kon necha yilga yetadi?",
    figures=[kon, olt],
    cards=[
        card("Qoida", "Yil = zaxira : bir yilda qazib olinadigan miqdor.", 32, "zaxiralar hajmini yillik qazib olish miqdoriga", rule=True),
        card("Jon boshiga", "Zaxirani aholi soniga bo‘lamiz. Kim boyroq ekani ko‘rinadi.", 33, "uchun esa resurs zaxiralari hajmi", rule=True),
        card("Har kon ham foydali emas", "Sifati past, juda chuqur yoki yo‘ldan uzoq bo‘lsa, qazish qimmat.", 33, "yillar davomida foydalanilmaydi", fig="p033-konni-ozlashtirish", rule=True),
        card("Oltinda uchinchimiz", "2024-yilda 5 990 t. Oldinda Avstraliya va JAR.", 33, "oltin zaxiralariga eng boy bo‘lgan", fig="c-oltin", rule=True),
    ],
    examples=[
        ex("Tubegatan", "Kaliy tuzi: zaxira 226 270 ming t. Yiliga 2 656 ming t olinadi. Necha yil?", ["226 270 : 2 656 ≈ 85."], "≈ 85 yil", 32, "aliy tuzi Qashqadaryo viloyati"),
        ex("Kishi boshiga oltin", "5 990 t oltin, 37,2 mln kishi. Bir kishiga necha gramm?", ["5 990 t = 5 990 mln g.", "5 990 : 37,2 ≈ 161."], "≈ 161 g", 33, "oltin zaxiralari tonnada", fig="c-oltin"),
    ],
    qs=[
        num("Zaxira 600 mln t, yiliga 12 mln t. Necha yilga yetadi?", "50", ["600 : 12.", "50."], 32, "zaxiralar hajmini yillik qazib olish miqdoriga", unit="yil"),
        ch("Xitoyda 2 000 t oltin, 1 440 mln kishi. Bizda 5 990 t, 37 mln. Kishi boshiga kimda ko‘p?", ["O‘zbekistonda", "Xitoyda", "Ikkalasida teng"], ["Xitoy: ≈ 1,4 g.", "Biz: ≈ 161 g."], 33, "oltin zaxiralari tonnada", fig="c-oltin"),
        ch("Oltin zaxirasida kim birinchi?", ["Avstraliya", "Rossiya", "AQSH"], ["Eng uzun ustun.", "Avstraliya."], 33, "oltin zaxiralariga eng boy bo‘lgan", fig="c-oltin"),
        ch("Qaysi kon tezroq ochiladi?", ["Yo‘l yaqinidagi sayoz kon", "Cho‘l ichidagi chuqur kon", "Rudasi sifatsiz kon"], ["Arzonini tanlaymiz.", "Yo‘l yaqin, sayoz."], 33, "yillar davomida foydalanilmaydi", fig="p033-konni-ozlashtirish"),
        ch("Qazib olish ikki baravar oshsa, kon muddati nima bo‘ladi?", ["Ikki baravar qisqaradi", "Ikki baravar uzayadi", "O‘zgarmaydi"], ["Zaxira o‘sha-o‘sha.", "Tezroq tugaydi."], 32, "zaxiralar hajmini yillik qazib olish miqdoriga"),
    ])

sys.exit(finish())
