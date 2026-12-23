import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8b/"
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
start("geo-uz-g8-p2", 4, "Kimyo, metall, mashina va qurilish", "grade8/g8p2-ch04-kimyo-metall-mashina.json", first=18)
kim = P("kimyo-tarkibi", 45, "36.8,314.5,432.7,553")
sho = P("shortan", 47, "272.4,42,434.7,144")
met = P("metallurgiya-sxemasi", 48, "r1")
pech = P("metall-zavodi", 49, "296,43,433,204")
alu = P("aluminiy", 52, "54,42.4,450,199")
mur = P("muruntov", 53, "280,230,435,388")
mash = P("mashinasozlik", 54, "r1")
zav = P("mashina-zavodi", 55, "r1")
trak = P("paxta-mashinasi", 56, "54,429,245,554")
tex = P("texnika-zavodi", 57, "287,43,433,155")
avto = P("avtozavod-aloqalari", 59, "36,42,434,275")
eks = P("avto-eksport", 60, "r1")
yog = P("yogoch", 63, "r1")
sem = P("sherobod-sement", 64, "54,433,223,553")
oyna = P("oyna-zavodi", 65, "259,435,434,553")
uy = P("qishloq-uylari", 66, "54,42,231,173")
eko = P("sanoat-ekologiya", 67, "r1")
tut = P("tutun", 68, "r1")
qaz = P("qazilmalar", 16, "r1")


lesson("Kimyo sanoati",
    figures=[kim, sho],
    cards=[
        card("Nima beradi?", "O‘g‘it, plastmassa, sun’iy tola, bo‘yoq, rezina.", 45, "mineral o‘g‘itlar ishlab chiqarish salmoqli", fig="p045-kimyo-tarkibi", rule=True),
        card("Xomashyo hamma yerda", "Gaz, neft, tuz, fosforit, hatto havo. Shuning uchun zavodni ko‘p joyga qursa bo‘ladi.", 46, "yog‘och, suv, hatto ha- vodan", rule=True),
        card("Ammo cheklov bor", "Suv va energiyani ko‘p oladi, tabiatni ifloslaydi.", 46, "energiya va suvni ko‘p ishlatishi", rule=True),
        card("O‘g‘it zavodlari", "Azotli — Chirchiq, Navoiy, Farg‘ona. Kaliyli — Dehqonobod. Fosforit — Qizilqum. Soda — Qo‘ng‘irot.", 46, "od kaliyli o‘g‘itlar zavodi", rule=True),
        card("Sho‘rtan", "Gazdan polietilen olinadi: paket, quvur, plyonka.", 47, "Sho‘rtan kabi tabiiy gaz konlaridan", fig="p047-shortan", rule=True),
    ],
    examples=[
        ex("Havodan o‘g‘it", "Chirchiq zavodi azotni qayerdan oladi?", ["Havoning 78 foizi — azot.", "Gaz yordamida u o‘g‘itga aylanadi."], "Havodan", 46, "dastlab havo tar- kibidagi azotdan"),
        ex("Kapronmi, ipakmi?", "Ipakka 20 soat mehnat ketsa, kapronga 20 marta kam. Necha soat?", ["20 : 20 = 1."], "1 soat", 46, "barobar kam mehnat sarf"),
    ],
    qs=[
        ch("Kaliyli o‘g‘it zavodi qayerda?", ["Dehqonobodda", "Chirchiqda", "Popda"], ["Qashqadaryoda.", "Dehqonobod."], 46, "od kaliyli o‘g‘itlar zavodi"),
        ch("Kimyo zavodini hamma joyga nega qurmaymiz?", ["Tabiatni ifloslaydi", "Xomashyo yo‘q", "Mahsuloti keraksiz"], ["Suv va energiyani ko‘p oladi.", "Zarari bor."], 46, "tabiatga jiddiy salbiy ta‘sir"),
        ch("Qo‘ng‘irotda nima ishlab chiqariladi?", ["Soda", "Avtomobil", "Oltin"], ["Yaqinida tuz ko‘p.", "Soda."], 46, "Qo‘ng‘irot soda zavodlari"),
        ch("Polietilen nimadan olinadi?", ["Gazdan", "Marmardan", "Paxtadan"], ["Sho‘rtan majmuasi.", "Gaz."], 47, "Tabiiy gazdan kimyoviy tola", fig="p047-shortan"),
        ch("O‘g‘it kimga kerak?", ["Dehqonga", "Haydovchiga", "Konchiga"], ["Hosilni oshiradi.", "Dehqon."], 45, "qishloq xo‘jaligi (o‘g‘itlar", fig="p045-kimyo-tarkibi"),
        num("1 tonna kondensatdan 150 kg plastmassa chiqadi. 4 tonnadan necha kg?", "600", ["4 · 150.", "600."], 47, "Uning har tonnasidan 50 kg", unit="kg", variant=True),
    ])

lesson("Qora metallurgiya",
    figures=[met, pech],
    cards=[
        card("Qora metall nima?", "Temir va uning qotishmalari: cho‘yan, po‘lat.", 48, "ya – temir rudasi qazib", rule=True),
        card("Yo‘li", "Ruda → cho‘yan (domna pechida) → po‘lat → prokat (list, quvur, sterjen).", 49, "domna pechlarida cho‘yan eritib", fig="p048-metallurgiya-sxemasi", rule=True),
        card("Zavod qayerga?", "Ruda yoki ko‘mir yoniga, ba’zan ularning o‘rtasiga.", 49, "xomashyo yoki yoqilg‘i bazalari yaqinida", rule=True),
        card("Bekobod zavodi", "1946-yildan. Rudadan emas, eski temir-tersakdan po‘lat eritadi.", 49, "Bekobod metallurgiya zavodi 1946", fig="p049-metall-zavodi", rule=True),
        card("Metall yetmaydi", "Bir qismi Rossiya va Qozog‘istondan keltiriladi. Shuning uchun Toshkentda yangi zavod qurilgan.", 50, "Toshkent metallurgiya zavodi shulardan", rule=True),
    ],
    examples=[
        ex("Tersak nega foydali?", "Eski darvozani tashlab yubormay, zavodga topshirdik.", ["U qayta eritiladi.", "Ruda va ko‘mir tejaladi."], "Yangi po‘lat bo‘ladi", 49, "temir-tersakdan (metallomdan) po‘lat"),
        ex("Tartiblang", "Prokat, ruda, po‘lat, cho‘yan.", ["Avval qazib olinadi: ruda.", "Domnada: cho‘yan.", "Keyin po‘lat va prokat."], "Ruda → cho‘yan → po‘lat → prokat", 49, "domna pechlarida cho‘yan eritib", fig="p048-metallurgiya-sxemasi"),
    ],
    qs=[
        ch("Cho‘yan qayerda eritiladi?", ["Domna pechida", "Tandirda", "Turbinada"], ["Ruda va koks solinadi.", "Domna."], 49, "domna pechlarida cho‘yan eritib", fig="p048-metallurgiya-sxemasi"),
        ch("Bekobod zavodi po‘latni nimadan oladi?", ["Temir-tersakdan", "Mis rudasidan", "Neftdan"], ["Eski metall eritiladi.", "Tersak."], 49, "temir-tersakdan (metallomdan) po‘lat", fig="p049-metall-zavodi"),
        ch("Prokat nima?", ["List, quvur, sterjen", "Erigan ruda", "Ko‘mir"], ["Po‘latdan yasalgan tayyor buyum.", "Prokat."], 49, "tayyor mahsulot – prokat"),
        ch("Metallurgiya kombinati qayerga quriladi?", ["Ruda yoki yoqilg‘i yoniga", "Dengiz tubiga", "Bog‘ ichiga"], ["Ikkalasi og‘ir yuk.", "Yaqin bo‘lsin."], 49, "xomashyo yoki yoqilg‘i bazalari yaqinida"),
        ch("Qora metall qaysi?", ["Po‘lat", "Mis", "Oltin"], ["Asosi temir.", "Po‘lat."], 48, "ya – temir rudasi qazib"),
    ])

lesson("Rangli metallurgiya: mis va oltin",
    figures=[mur, alu, qaz],
    cards=[
        card("Rangli metallar", "Og‘ir: mis, rux, qo‘rg‘oshin. Yengil: aluminiy, titan. Qimmatbaho: oltin, kumush. Qiyin eriydigan: volfram.", 51, "Og‘ir metallar Yengil metallar", rule=True),
        card("Olmaliq", "Mis markazi. Rudada mis bilan birga oltin, kumush, molibden ham bor.", 51, "Olmaliq kon-metallurgiya kombinati", fig="p016-qazilmalar", rule=True),
        card("Boyitish fabrikasi", "Rudadan keraksiz toshni ajratadi. Metall ulushi oshadi.", 52, "rudaning keraksiz qo‘shil malarini", rule=True),
        card("Muruntov", "Yevrosiyodagi eng katta oltin koni. Karyeri 2 × 4 km, chuqurligi 400 m dan ortiq.", 53, "Yevrosiyodagi oltin konlari ichida", fig="p053-muruntov", rule=True),
        card("Oltinda oldindamiz", "O‘zbekiston dunyoda ilk o‘ntalikda. Kitobda 7-o‘rin deyilgan (2019).", 53, "yicha dunyo da yettinchi", rule=True),
        card("Aluminiy — tok yutadi", "Uni elektr toki bilan ajratadilar. Shuning uchun arzon elektr yoniga quriladi.", 52, "aluminiyni elektroliz", fig="p052-aluminiy", rule=True),
    ],
    examples=[
        ex("Qancha oltin?", "1 tonna rudada 2 gramm oltin bor. 1 kg oltin uchun necha tonna ruda?", ["1 kg = 1000 g.", "1000 : 2 = 500."], "500 tonna", 52, "tog‘ jinslaridan ajratib olish", fig="p053-muruntov"),
        ex("Lampochka simi", "Nega sim volframdan, aluminiydan emas?", ["Volfram 3 400 °C atrofida eriydi.", "Aluminiy 660 °C da erib ketadi."], "Volfram juda issiqqa chidaydi", 52, "Volframning erish harorati"),
    ],
    qs=[
        ch("Eng katta oltin konimiz?", ["Muruntov", "Angren", "Gazli"], ["Qizilqumda.", "Muruntov."], 53, "Yevrosiyodagi oltin konlari ichida", fig="p053-muruntov"),
        ch("Olmaliq nimasi bilan mashhur?", ["Mis", "Paxta", "Soda"], ["Kon-metallurgiya kombinati.", "Mis."], 51, "Bu yerda mis eritish zavodi"),
        ch("Bronza nimadan?", ["Mis va qalay", "Temir va ko‘mir", "Oltin va kumush"], ["Ikki metall qotishmasi.", "Mis + qalay."], 53, "Mis sof holida ham, qalayi"),
        ch("Boyitish fabrikasi nima qiladi?", ["Keraksiz toshni ajratadi", "Oltin sotadi", "Prokat yasaydi"], ["Ruda boyroq bo‘ladi.", "Ajratadi."], 52, "rudaning keraksiz qo‘shil malarini"),
        ch("Aluminiy zavodiga nima ko‘p kerak?", ["Elektr", "Yog‘och", "Tuz"], ["Elektroliz.", "Elektr."], 51, "Ularni olishda juda ko‘p elektr", fig="p052-aluminiy"),
        num("1 tonna rudada 2 g oltin bor. 3 000 tonnada necha kg?", "6", ["3 000 · 2 = 6 000 g.", "6 kg."], 52, "tog‘ jinslaridan ajratib olish", unit="kg", variant=True),
    ])

lesson("Mashinasozlik",
    figures=[mash, zav, trak, tex],
    cards=[
        card("Hamma tarmoqqa kerak", "Traktor, stanok, lift, muzlatkich, kompyuter — hammasini mashinasozlik beradi.", 54, "iqtisodiyotning barcha sohalari uchun", fig="p054-mashinasozlik", rule=True),
        card("Minglab detal", "Bitta zavod hamma detalni yasay olmaydi. Zavodlar bo‘lib yasaydi.", 54, "Mashinalar minglab detallardan", fig="p055-mashina-zavodi", rule=True),
        card("Qayerga quriladi?", "Yaxshi yo‘l, malakali ishchi, xaridor va metall yaqin joyga.", 55, "transport magistrallari; b) malakali", rule=True),
        card("Qishloq mashinasozligi", "Paxta va g‘alla uchun: seyalka, kultivator, terim mashinasi. Toshkent va Chirchiqda.", 56, "traktor seyalkalari, kultivatorlar", fig="p056-paxta-mashinasi", rule=True),
        card("Boshqa markazlar", "Andijon — nasoslar. Samarqand — liftlar. Chirchiq — kimyo uskunasi.", 57, "Samarqand liftsozlik zavodi", rule=True),
        card("Elektrotexnika", "Televizor, muzlatkich, konditsioner. Eng tez o‘sayotgan tarmoq.", 57, "ka va elektrotexn ika", fig="p057-texnika-zavodi", rule=True),
    ],
    examples=[
        ex("Ko‘p metall yoki ko‘p mehnat?", "Temiryo‘l vagoni va telefon. Qaysi biri qaysi guruhda?", ["Vagonga tonnalab metall ketadi.", "Telefonga metall oz, aniq mehnat ko‘p."], "Vagon — metall talab, telefon — mehnat talab", 55, "temiryo‘l vagonlarini ish lab"),
        ex("Nega aynan bizda?", "O‘zbekistonda birinchi bo‘lib qishloq mashinasozligi paydo bo‘lgan. Nega?", ["Paxta qo‘l mehnatini ko‘p talab qilardi.", "Mashina xaridori shu yerda edi."], "Paxtaga mashina kerak edi", 55, "qo‘l mehnatini ko‘p talab qiladi"),
    ],
    qs=[
        ch("Mashinasozlik zavodlari nega hamkorlik qiladi?", ["Detal juda ko‘p", "Ishchi yo‘q", "Metall yo‘q"], ["Minglab detal.", "Bo‘lib yasaladi."], 54, "Mashinalar minglab detallardan", fig="p055-mashina-zavodi"),
        ch("Liftlar qayerda yasaladi?", ["Samarqandda", "Nukusda", "Termizda"], ["Liftsozlik zavodi.", "Samarqand."], 57, "Samarqand liftsozlik zavodi"),
        ch("Paxta terish mashinasi qaysi tarmoqqa kiradi?", ["Qishloq mashinasozligi", "Avtomobilsozlik", "Elektrotexnika"], ["Dalada ishlaydi.", "Qishloq mashinasozligi."], 56, "paxta teradigan mashinaning", fig="p056-paxta-mashinasi"),
        ch("Irrigatsiya mashinasozligi markazi?", ["Andijon", "Buxoro", "Navoiy"], ["Nasos va kanal texnikasi.", "Andijon."], 56, "Irrigatsiya mashinasoz ligining markazi"),
        ch("Qaysi biri ko‘p metall talab?", ["Kon ekskavatori", "Soat", "Telefon"], ["U juda og‘ir.", "Ekskavator."], 55, "material ko‘p) kerak bo‘lsa"),
    ])

lesson("Avtomobilsozlik",
    figures=[avto, eks],
    cards=[
        card("Asaka", "1996-yilda Andijon viloyatining Asaka shahrida birinchi avtomobillar chiqdi: Damas, Tico, Nexia.", 58, "Asaka shahrida paxta tashiy", rule=True),
        card("Bir mashina — ko‘p zavod", "O‘rindiq, oyna, bak, akkumulator turli shaharlardan keladi.", 59, "avtomobil o‘rindiqlari avtomobil oynalari", fig="p059-avtozavod-aloqalari", rule=True),
        card("Mahalliylashtirish", "Detallarni o‘zimizda yasash. Boshida 20 foiz edi, keyin 85 foizgacha oshgan.", 58, "Dastlabki yili avtomobil qismlarining", rule=True),
        card("Boshqa zavodlar", "Xorazm — yengil mashina, Samarqand — avtobus va yuk mashinasi, Toshkent — dvigatel. Jizzaxda ham zavod bor.", 60, "Powertrain Uzbekistan» avtomobil dvigatellari", rule=True),
        card("Eksport", "Mashinalar qo‘shni davlatlarga ham sotiladi.", 59, "avtomobillarning eksport hajmi", fig="p060-avto-eksport", rule=True),
    ],
    examples=[
        ex("Mahalliy ulush", "Mashinada 2 000 detal. 85 foizi o‘zimizniki. Nechta?", ["2 000 · 0,85 = 1 700."], "1 700 ta", 58, "5 yil o‘tgach bu ko‘rsatkich 60 foizga"),
        ex("Akkumulator yo‘li", "Jizzaxda yasalgan akkumulator qayerga boradi?", ["Sxemaga qarang.", "O‘q Asakaga boradi."], "Asakaga, yig‘uv zavodiga", 59, "Jizzax akkumulator zavodi", fig="p059-avtozavod-aloqalari"),
    ],
    qs=[
        ch("Birinchi yengil avtomobil zavodimiz qayerda?", ["Asakada", "Buxoroda", "Gulistonda"], ["Andijon viloyati.", "Asaka."], 58, "Asaka shahrida paxta tashiy"),
        ch("Detallarni o‘zimizda yasash nima?", ["Mahalliylashtirish", "Eksport", "Import"], ["Mahalliy — o‘zimizniki.", "Mahalliylashtirish."], 58, "Mahalliylashtirish loyihalarini"),
        ch("Mahalliylashtirishning foydasi?", ["Ish o‘rni ko‘payadi", "Mashina og‘irlashadi", "Zavod yopiladi"], ["Kichik zavodlar ochiladi.", "Ish o‘rni."], 58, "qo‘shimcha ish joylari yaratildi", fig="p059-avtozavod-aloqalari"),
        num("Mashinada 3 000 detal bor, 60 foizi mahalliy. Nechta?", "1800", ["3 000 · 0,6.", "1 800."], 58, "5 yil o‘tgach bu ko‘rsatkich 60 foizga", unit="ta", variant=True),
        ch("Avtobuslar qaysi shaharda yig‘iladi?", ["Samarqandda", "Asakada", "Xivada"], ["SamAvto zavodi.", "Samarqand."], 60, "Loyihani ishlab chi qish davrida"),
    ])

lesson("Yog‘ochni qayta ishlash sanoati",
    figures=[yog],
    cards=[
        card("Ikki bosqich", "Avval yog‘och tayyorlanadi, keyin undan taxta, mebel, eshik yasaladi.", 62, "O‘rmon sanoati yog‘och tayyorlash", fig="p063-yogoch", rule=True),
        card("O‘rmonimiz kam", "Yiliga 10 mln m³ yog‘och kerak. Tabiiy o‘rmonimiz juda oz, shuning uchun chetdan keltiramiz.", 62, "bizda nihoyatda cheklangan", rule=True),
        card("Terak yordam beradi", "Terak tez o‘sadi. Terakzorlar ko‘paytirilmoqda.", 63, "terakzorlar maydoni har", rule=True),
        card("Selluloza", "Maydalangan yog‘och massasi. Undan qog‘oz va sun’iy tola olinadi. Qamish va somondan ham bo‘ladi.", 62, "Selluloza – mayda langan", fig="p063-yogoch", rule=True),
        card("Chiqindi yo‘q", "Qipiq va po‘stloqdan spirt, moy, bo‘yoq olinadi.", 63, "chiqindilari (shox-shabba, qipiq", fig="p063-yogoch", rule=True),
    ],
    examples=[
        ex("Qog‘ozni tejash", "1 tonna makulatura taxminan 17 daraxtni saqlaydi. Maktab 3 tonna topshirdi.", ["17 · 3 = 51."], "51 daraxt", 62, "tejamkorlik bilan foydalanish maqsadida"),
        ex("Qog‘oz nimadan?", "O‘rmonsiz qog‘oz qilsa bo‘ladimi?", ["Selluloza o‘simlikning hammasida bor.", "Qamish, somon, g‘o‘zapoya."], "Ha, bo‘ladi", 63, "mahalliy xomashyo qamish"),
    ],
    qs=[
        ch("Yog‘ochni nega chetdan olamiz?", ["O‘rmonimiz kam", "Bizda daraxt taqiqlangan", "U tekin"], ["Iqlimimiz quruq.", "O‘rmon kam."], 62, "bizda nihoyatda cheklangan"),
        ch("Yog‘och uchun qaysi daraxt ko‘p ekiladi?", ["Terak", "Anor", "Limon"], ["Tez o‘sadi.", "Terak."], 63, "terakzorlar maydoni har"),
        ch("Qog‘oz nimadan olinadi?", ["Sellulozadan", "Neftdan", "Tuzdan"], ["Yog‘och massasi.", "Selluloza."], 62, "sun‘iy tola va qo g‘oz", fig="p063-yogoch"),
        ch("Qipiq nima bo‘ladi?", ["Qayta ishlanadi", "Faqat tashlanadi", "Eksport qilinmaydi"], ["Spirt, bo‘yoq olinadi.", "Qayta ishlanadi."], 63, "chiqindilari (shox-shabba, qipiq"),
        num("1 tonna makulatura 17 daraxtni saqlaydi. 5 tonna-chi?", "85", ["17 · 5.", "85."], 62, "tejamkorlik bilan foydalanish maqsadida", unit="ta", variant=True),
    ])

lesson("Qurilish materiallari sanoati",
    figures=[sem, oyna, uy],
    cards=[
        card("Sement", "Ohaktosh va gildan pishiriladi. Zavodlar: Ohangaron, Navoiy, Quvasoy, Bekobod, Sherobod.", 64, "sement Quvasoy, Ohangaron", fig="p064-sherobod-sement", rule=True),
        card("Zavod kon yonida", "Tosh va gil og‘ir, tashish qimmat. Sherobodda ikkalasi ham bor.", 64, "mavjud konlar aynan shu hududda", fig="p064-sherobod-sement", rule=True),
        card("G‘ozg‘on marmari", "Navoiy viloyatida. Toshkent metrosi va Moskva metrosi bekatlari shu tosh bilan bezatilgan.", 65, "G‘ozg‘on koni marmar", rule=True),
        card("Oyna", "Kvars qumidan. Zavodi Jizzaxda.", 65, "Jizzax oyna zavodi Markaziy", fig="p065-oyna-zavodi", rule=True),
        card("Temir-beton", "Og‘ir bloklarni uzoqqa tashib bo‘lmaydi. Zavodi qurilish ko‘p shahar yoniga quriladi.", 65, "Qurilishning asoslaridan biri temir", fig="p066-qishloq-uylari", rule=True),
    ],
    examples=[
        ex("Necha yilga yetadi?", "Konda 708 mln t xomashyo bor. Yiliga 2 mln t ishlatilsa?", ["708 : 2 = 354."], "354 yilga", 64, "708 million tonna sement"),
        ex("Qayerga quramiz?", "Beton blok zavodi: kon yoniga yoki shahar yoniga?", ["Tayyor blok og‘ir.", "Xaridor — shahar."], "Shahar yoniga", 65, "Katta va og‘ir qismlar"),
    ],
    qs=[
        ch("Sement zavodi qayerga quriladi?", ["Ohaktosh koni yoniga", "O‘rmon ichiga", "Dengiz bo‘yiga"], ["Tosh og‘ir.", "Kon yoniga."], 64, "mavjud konlar aynan shu hududda", fig="p064-sherobod-sement"),
        ch("G‘ozg‘onda nima qazib olinadi?", ["Marmar", "Ko‘mir", "Neft"], ["Bezak toshi.", "Marmar."], 65, "G‘ozg‘on koni marmar"),
        ch("Oyna nimadan olinadi?", ["Kvars qumidan", "Gildan", "Marmardan"], ["Qum erisa — shisha.", "Kvars qumi."], 65, "deraza oynalari ishlab", fig="p065-oyna-zavodi"),
        ch("Beton zavodi nega shahar yonida?", ["Blok og‘ir, tashish qimmat", "Shaharda kon bor", "Shaharda suv yo‘q"], ["Qurilish shaharda ko‘p.", "Tashish kamayadi."], 65, "Katta va og‘ir qismlar"),
        num("Zavod yiliga 1,5 mln t sement beradi. 4 yilda necha mln t?", "6", ["1,5 · 4.", "6."], 64, "yiliga 1,5 million tonna", unit="mln t", variant=True),
    ])

lesson("Sanoat va ekologiya",
    figures=[eko, tut],
    cards=[
        card("Havoni kim ifloslaydi?", "IES, metallurgiya, neft zavodi, sement zavodi.", 67, "atmosferaning ifloslanishiga ta‘sir", fig="p068-tutun", rule=True),
        card("Suvni-chi?", "Kimyo, neft-kimyo, qog‘oz, go‘sht va sut zavodlari.", 67, "suv resurslarini ifloslanishiga", rule=True),
        card("Yerni-chi?", "Konlar. Karyer va chiqindi tepalari yerni egallaydi.", 67, "yer resurslarini i", rule=True),
        card("Og‘ir metallar", "Qo‘rg‘oshin, simob tuproqqa, o‘tga, keyin odamga o‘tadi. Kasallik keltiradi.", 68, "kishilar organizmidagi immunitetni", rule=True),
        card("Ekologik ekspertiza", "Zavod qurishdan oldin zarari hisoblanadi. Zarar foydadan ko‘p bo‘lsa, ruxsat berilmaydi.", 68, "pertiza o‘tkazilishi shartdir", fig="p067-sanoat-ekologiya", rule=True),
        card("Yechim", "Filtr qo‘yish, suvni tozalash, chiqindidan g‘isht va yo‘l materiali qilish.", 68, "shlakli qurilish materialiga", rule=True),
    ],
    examples=[
        ex("Ruxsat beramizmi?", "Zavod yiliga 50 mlrd so‘m foyda beradi. Tabiatni tiklashga 70 mlrd kerak.", ["70 > 50.", "Zarar foydadan katta."], "Yo‘q, ruxsat berilmaydi", 68, "etishga ketadigan sarf-xarajatlardan"),
        ex("Qo‘rg‘oshin yo‘li", "Zavod tutunidagi qo‘rg‘oshin odamga qanday yetadi?", ["Tutun → tuproq → o‘t.", "O‘t → sigir → sut → odam."], "Ozuqa zanjiri orqali", 68, "Ular tuproq, o‘simlik va hayvonlar"),
    ],
    qs=[
        ch("Havoni eng ko‘p ifloslaydigan tarmoq?", ["Issiqlik energetikasi", "Tikuvchilik", "Turizm"], ["Yoqilg‘i yoqiladi.", "Energetika."], 67, "issiqlik ener- getikasi, metallurgiya", fig="p068-tutun"),
        ch("Ekologik ekspertiza qachon o‘tkaziladi?", ["Zavod qurishdan oldin", "Zavod yopilgach", "Hech qachon"], ["Zararni oldindan bilish kerak.", "Oldin."], 68, "pertiza o‘tkazilishi shartdir", fig="p067-sanoat-ekologiya"),
        ch("Metallurgiya chiqindisi (shlak)dan nima qilsa bo‘ladi?", ["Qurilish materiali", "Ovqat", "O‘yinchoq"], ["Qayta ishlanadi.", "Qurilishga."], 68, "shlakli qurilish materialiga"),
        ch("Konlar asosan nimani buzadi?", ["Yerni", "Quyoshni", "Shamolni"], ["Karyer qaziladi.", "Yer."], 68, "Tog‘-kon sa- noati tuproq qatlamini"),
        ch("Og‘ir metallar nega xavfli?", ["Tanada yig‘iladi", "Juda og‘ir ko‘tariladi", "Rangi yomon"], ["Asta-sekin zaharlaydi.", "Yig‘iladi."], 68, "a‘zosiga o‘tganidan keyin asta-sekin"),
    ])
sys.exit(finish())
