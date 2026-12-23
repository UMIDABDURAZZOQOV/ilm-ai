import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-5/"
start("geo-uz-g5-p1", 4, "Yerning qattiq qobig‘i — litosfera", "grade5/g5p1-ch04-litosfera.json", first=13)

lesson("Yerning ichki tuzilishi",
    figures=[pic(B + "p044-yerning-ichki-tuzilishi.webp", 44, "102,47,402,274.5", raw=True),
             table("qobiqlar", ["Qobiq", "Nimadan iborat"], [["Atmosfera", "Havo"], ["Gidrosfera", "Suv: okean, daryo, ko‘l, muzlik"], ["Yer po‘sti", "Qattiq tog‘ jinslari"], ["Biosfera", "Jonzotlar, o‘simliklar va ular yashaydigan muhit"]])],
    cards=[
        card("Tashqi qobiqlar", "Yer qobiqli tuzilgan. Fazogir avval havo qobig‘ini, keyin suv qobig‘ini, uning ostida esa qattiq Yer po‘stini ko‘radi. Hayot bor joylar birgalikda biosfera deyiladi.", 43, "ya‘ni hayot qobig‘i deb ataladi", fig="qobiqlar"),
        card("Yadro, mantiya, po‘st", "Yerning markazida yadro bor, uning radiusi 3470 km. Yadroni qalinligi 2860 km bo‘lgan mantiya o‘rab turadi. Eng ustida Yer po‘sti joylashgan.", [44, 43], ["radiusi 3470 km va harorat 4000 °C atrofida", "Uning qalinligi 2860 km ga teng"], fig="p044-yerning-ichki-tuzilishi"),
        card("Yer po‘stining qalinligi", "Yer po‘stining o‘rtacha qalinligi 35–40 km. Okeanlar tagida u atigi 5 km, baland tog‘larda esa 80 km gacha yetadi.", 43, "baland tog‘larda 80 km gacha yetadi"),
        card("Chuqurlikda harorat", "Yer ichiga har 1000 m tushganda harorat taxminan 33 °C ga ko‘tariladi. Yadroda u 4000 °C atrofida, lekin bosim juda katta bo‘lgani uchun jinslar qattiq holatda deb taxmin qilinadi.", [43, 44], ["sari harorat har 1000 m da 33 °C", "Chunki u chuqurliklarda bosim juda katta"]),
        card("Buni qayerdan bilamiz?", "Yer ichiga kirib ko‘rib bo‘lmaydi. Olimlar vulqondan chiqqan moddalarni va yer qimirlash to‘lqinlarining tarqalishini o‘rganadi.", 43, "yer qimirlash to‘lqinlarining tarqalish xususiyatlariga"),
    ],
    examples=[
        ex("Chuqurdagi harorat", "Yer yuzasida jinslar +5 °C. 2000 m chuqurlikda harorat taxminan qancha?", ["Har 1000 m da 33 °C qo‘shiladi: 33 × 2 = 66.", "5 + 66 = 71 °C."], "+71 °C", 45, "2000 metr chuqurlikda harorat taxminan"),
        ex("Qobiqni topamiz", "Bulut, dengiz va daraxt Yerning qaysi qobiqlariga tegishli?", ["Bulut havoda — atmosfera.", "Dengiz — gidrosfera.", "Daraxt tirik — biosfera."], "Atmosfera, gidrosfera, biosfera", 43, "Bu Yerning havo qobig‘i", fig="qobiqlar"),
    ],
    qs=[
        ch("Yerning eng markaziy qismi nima?", ["Yadro", "Mantiya", "Yer po‘sti", "Atmosfera"], ["Ichkariga tomon: po‘st, mantiya, yadro.", "Markazda yadro joylashgan."], 43, "Yerning markaziy qismida yadro", fig="p044-yerning-ichki-tuzilishi"),
        ch("Yadro bilan Yer po‘sti orasida qaysi qobiq bor?", ["Mantiya", "Gidrosfera", "Biosfera"], ["U yadroni o‘rab turadi, po‘st esa uning ustida.", "Bu — mantiya."], 43, "Yadroni mantiya deb ataladigan qobiq"),
        ch("Yer po‘sti qayerda eng yupqa?", ["Okeanlar tagida", "Baland tog‘larda", "Tekisliklarda"], ["Tog‘larda qalinlik 80 km gacha yetadi.", "Okeanlar tagida esa atigi 5 km dan."], 43, "okeanlar tagida 5 km dan"),
        num("Har 1000 m da harorat 33 °C ortadi. 3000 m chuqurlikda harorat necha °C ga ortadi?", "99", ["3000 m — uch marta 1000 m.", "33 × 3 = 99 °C."], 43, "sari harorat har 1000 m da 33 °C", unit="°C", variant=True),
        ch("Olimlar Yerning ichini nima orqali o‘rganadi?", ["Vulqon moddalari va yer qimirlash to‘lqinlari", "Yadroga tushirilgan odamlar", "Faqat okean suvi"], ["Yer ichiga kirib bo‘lmaydi.", "Shuning uchun vulqon va zilzila to‘lqinlari o‘rganiladi."], 43, "yer qimirlash to‘lqinlarining tarqalish xususiyatlariga"),
        ch("Okean, daryo va muzliklar qaysi qobiqni tashkil qiladi?", ["Gidrosfera", "Atmosfera", "Litosfera", "Mantiya"], ["«Gidro» — suv.", "Suv qobig‘i gidrosfera deyiladi."], 43, "Yerning suv qobig‘i", fig="qobiqlar"),
        num("Mantiyaning qalinligi necha kilometr?", "2860", ["U yadro va Yer po‘sti orasida.", "Qalinligi 2860 km."], 43, "Uning qalinligi 2860 km ga teng", unit="km", fig="p044-yerning-ichki-tuzilishi"),
    ])

lesson("Litosfera va tog‘ jinslari",
    figures=[pic(B + "p046-yer-posti-tuzilishi.webp", 46, "59,47,443,218", raw=True), pic(B + "p047-qadimgi-qoldiqlar.webp", 47, "1"), pic(B + "p047-litosfera-plitalari.webp", 47, "37,312,421,561", raw=True),
             pic(B + "p048-seysmik-mintaqalar.webp", 48, "58,47,444,243", raw=True)],
    cards=[
        card("Litosfera", "Litosfera — toshqobiq degani. Unga Yer po‘sti va mantiyaning yuqori qismi kiradi.", 45, "Litosferaga Yer po‘sti va mantiyaning yuqori qismi kiradi"),
        card("Cho‘kindi jinslar", "Gil, qum, ohaktosh va bo‘r suvda yoki quruqlikda cho‘kib, qatlam-qatlam yotadi. Ular ichida millionlab yil oldin yashagan jonivorlar qoldig‘i uchraydi, shuning uchun qatlamlar Yer tarixi yozilgan kitobga o‘xshaydi.", 45, "qatlamlar Yerning o‘tgan zamonlardagi tabiati yozilgan", fig="p047-qadimgi-qoldiqlar"),
        card("Magmatik jinslar", "Granit va bazalt qaynoq magmaning sovishidan hosil bo‘lgan. Materiklarda Yer po‘sti uch qavat: cho‘kindi, granit, bazalt. Okean ostida granit qavati yo‘q.", 46, "faqat cho‘kindi va bazalt qatlamlaridan iborat", fig="p046-yer-posti-tuzilishi"),
        card("Litosfera plitalari", "Yerning qattiq qobig‘i yaxlit emas, u yirik bo‘laklar — plitalardan iborat. Plitalar sekin siljiydi. To‘qnashgan joyida tog‘lar, yoysimon orollar va chuqur botiqlar paydo bo‘ladi: And tog‘lari, Yaponiya orollari, Mariana botig‘i.", 46, "Bularga And tog‘lari, Yapon orollari, Mariana botig‘ini", fig="p047-litosfera-plitalari"),
        card("Seysmik mintaqalar", "Plitalar tutashgan joylarda yer tez-tez qimirlaydi va vulqonlar ko‘p. Eng yiriklari — Tinch okean «olov» halqasi va Alp–Himolay mintaqasi.", 47, "yer qimirlaydigan mintaqalar litosfera plitalari tutashgan", fig="p048-seysmik-mintaqalar"),
    ],
    examples=[
        ex("Tog‘ tepasidagi chig‘anoq", "Tog‘dagi ohaktosh ichidan dengiz chig‘anog‘i topildi. Bu nimani bildiradi?", ["Ohaktosh — suvda cho‘kkan jins.", "Chig‘anoq dengizda yashagan jonivorniki."], "Bu joy qadimda dengiz bo‘lgan", 46, "yillar ilgari suvda yashagan qadimgi jonivorlar", fig="p047-qadimgi-qoldiqlar"),
        ex("Granitmi yoki gil?", "Granit va gil jinslarning qaysi turiga kiradi?", ["Granit magma sovishidan hosil bo‘ladi.", "Gil cho‘kib to‘planadi."], "Granit — magmatik, gil — cho‘kindi", [46, 45], ["magmatik jinslar deb ataladi", "Ular gil, ohaktosh, qum, qumtosh"]),
    ],
    qs=[
        ch("Litosferaga nimalar kiradi?", ["Yer po‘sti va mantiyaning yuqori qismi", "Faqat yadro", "Havo va suv qobiqlari"], ["«Litos» — tosh degani.", "Bu Yer po‘sti va mantiyaning yuqori qismi."], 45, "Litosferaga Yer po‘sti va mantiyaning yuqori qismi kiradi"),
        ch("Qaysi biri cho‘kindi jins?", ["Ohaktosh", "Granit", "Bazalt"], ["Granit va bazalt magmadan hosil bo‘ladi.", "Ohaktosh esa cho‘kib to‘planadi."], 45, "Ular gil, ohaktosh, qum, qumtosh"),
        ch("Okean ostidagi Yer po‘stida qaysi qavat bo‘lmaydi?", ["Granit", "Bazalt", "Cho‘kindi"], ["Okean ostida po‘st ikki qavat: cho‘kindi va bazalt.", "Granit qavati yo‘q."], 46, "faqat cho‘kindi va bazalt qatlamlaridan iborat", fig="p046-yer-posti-tuzilishi"),
        ch("Granit qanday hosil bo‘lgan?", ["Magma sovib qotishidan", "Qum cho‘kishidan", "O‘simliklar chirishidan"], ["Granit — magmatik jins.", "U magmaning sovishidan hosil bo‘ladi."], 46, "U sovib granitga aylanadi"),
        ch("Ikki litosfera plitasi to‘qnashsa, nima hosil bo‘lishi mumkin?", ["Tog‘lar va chuqur botiqlar", "Botqoqlik", "Keng tekislik"], ["To‘qnashgan joyda Yer po‘sti bukiladi.", "Shunda tog‘lar, orollar va okean botiqlari paydo bo‘ladi."], 46, "Bularga And tog‘lari, Yapon orollari, Mariana botig‘ini", fig="p047-litosfera-plitalari"),
        ch("Tinch okean atrofidagi zilzila va vulqonlar mintaqasi qanday ataladi?", ["«Olov» halqasi", "Alp–Himolay mintaqasi", "Issiqlik mintaqasi"], ["U Tinch okeanni halqa kabi o‘rab turadi.", "Bu Tinch okean «olov» halqasi."], 47, "Tinch okean «olov» halqasi", fig="p048-seysmik-mintaqalar"),
        num("Materiklarda Yer po‘sti nechta qavatdan iborat?", "3", ["Cho‘kindi, granit va bazalt.", "Jami 3 qavat."], 45, "Yer po‘sti uch qavat tog‘ jinslaridan iborat", fig="p046-yer-posti-tuzilishi"),
    ])

lesson("Mineral boyliklar",
    figures=[table("turlari", ["Yoqilg‘i", "Rudali", "Noruda"], [["Ko‘mir", "Temir", "Osh tuzi"], ["Neft", "Mis", "Kaliy tuzi"], ["Gaz", "Aluminiy", "Ohaktosh"], ["Torf", "Oltin, kumush", "Qum, gil"]]),
             pic(B + "p046-yer-posti-tuzilishi.webp", 46, "59,47,443,218", raw=True)],
    cards=[
        card("Uch guruh", "Mineral boyliklar uch guruhga bo‘linadi: yoqilg‘i, rudali va noruda. Ulardan mashinalar, samolyotlar va kosmik apparatlar yasaladi.", 48, "Mineral boyliklar uch guruhga ajratiladi", fig="turlari"),
        card("Yoqilg‘i boyliklari", "Torf, ko‘mir, neft va gaz. Toshko‘mir qattiq va yaltiroq, juda ko‘p issiqlik beradi. Qo‘ng‘ir ko‘mirning issiqligi kamroq — Ohangaron konidagi ko‘mir shunday.", 48, "Ohangaron koni ko‘miri qo‘ng‘ir ko‘mir hisoblanadi"),
        card("Neft va gaz", "Neft va gaz cho‘kindi jinslar orasida, ko‘pincha birga uchraydi. Dengizlarning sayoz joylarida ham ko‘p.", 48, "Neft va gaz konlari ham cho‘kindi jinslar orasida", fig="p046-yer-posti-tuzilishi"),
        card("Rudali boyliklar", "Rudadan temir, mis, aluminiy, qo‘rg‘oshin va rux ajratib olinadi. Oltin va kumush — qimmatbaho metallar. Rudalar Yerning qizib yotgan chuqur qismida hosil bo‘ladi.", 49, "Deyarli barcha rudalar Yerning qizib yotgan"),
        card("Noruda boyliklar", "Eng muhimi — osh tuzi. U ovqatga va tuzlamalarga ishlatiladi. Ko‘p tog‘ jinslari qurilish materiali bo‘ladi.", 49, "orasida eng muhimi osh tuzidir"),
    ],
    examples=[
        ex("Guruhini topamiz", "Mis, neft va osh tuzini guruhlarga ajrating.", ["Mis rudadan olinadi.", "Neft yoqiladi.", "Osh tuzi — na yoqilg‘i, na ruda."], "Mis — rudali, neft — yoqilg‘i, osh tuzi — noruda", 48, "Mineral boyliklar uch guruhga ajratiladi", fig="turlari"),
        ex("Neftni qayerdan izlaymiz?", "Geologlar neft qidiryapti. Granitnimi yoki cho‘kindi qatlamlarnimi tekshirish kerak?", ["Neft qadimgi jonzot qoldiqlaridan hosil bo‘lgan.", "Bunday qoldiqlar cho‘kindi jinslarda saqlanadi."], "Cho‘kindi qatlamlarni", 48, "Neft va gaz konlari ham cho‘kindi jinslar orasida"),
    ],
    qs=[
        ch("Qaysi biri yoqilg‘i boyligi?", ["Tabiiy gaz", "Osh tuzi", "Mis", "Temir"], ["Yoqilganda issiqlik beradigan boylikni toping.", "Bu — tabiiy gaz."], 48, "torf, ko‘mir , neft va gazdan iborat"),
        ch("Temir va mis qaysi guruhga kiradi?", ["Rudali", "Noruda", "Yoqilg‘i"], ["Ular rudani qayta ishlab olinadi.", "Demak, rudali boyliklar."], 48, "Rudali mineral boyliklarga temir rudalari"),
        ch("Noruda boyliklar orasida eng muhimi qaysi?", ["Osh tuzi", "Oltin", "Neft", "Torf"], ["Uni har kuni ovqatga solamiz.", "Bu — osh tuzi."], 49, "orasida eng muhimi osh tuzidir"),
        ch("Ohangaron konidan qanday ko‘mir olinadi?", ["Qo‘ng‘ir ko‘mir", "Toshko‘mir", "Torf"], ["Uning issiqligi toshko‘mirnikidan kamroq.", "Bu — qo‘ng‘ir ko‘mir."], 48, "Ohangaron koni ko‘miri qo‘ng‘ir ko‘mir hisoblanadi"),
        ch("Torf nimadan hosil bo‘ladi?", ["Botqoqlikdagi o‘simlik qoldiqlaridan", "Vulqon lavasidan", "Dengiz tuzidan"], ["Torf botqoqliklarda to‘planadi.", "U o‘simlik qoldiqlaridan hosil bo‘ladi."], 48, "Torf botqoqliklarda o‘simlik qoldiqlaridan"),
        ch("Neft va gaz qaysi materikdan qazib olinmaydi?", ["Antarktidadan", "Afrikadan", "Yevrosiyodan", "Shimoliy Amerikadan"], ["Bu materik qalin muz bilan qoplangan.", "Bu — Antarktida."], 48, "Neft va gaz Antarktidadan boshqa"),
        ch("Toshko‘mir qo‘ng‘ir ko‘mirdan nimasi bilan farq qiladi?", ["Qattiqroq va ko‘proq issiqlik beradi", "Yumshoqroq va kam issiqlik beradi", "Umuman yonmaydi"], ["Toshko‘mir qattiq va yaltiroq.", "U yonganda juda ko‘p issiqlik beradi."], 48, "oshko‘mir qattiq va yaltiroq bo‘lib"),
    ])

lesson("Yer po‘stining harakatlari: vulqon va zilzila",
    figures=[pic(B + "p051-burma-uzilma.webp", 51, "38,402,418,584", raw=True, wipe=["39,520,246,583"]), pic(B + "p052-vulqon.webp", 52, "62,49,238,184", raw=True),
             pic(B + "p052-vulqon-kesmasi.webp", 52, "2"), pic(B + "p052-geyzer.webp", 52, "3"), pic(B + "p053-zilzila-ochogi.webp", 53, "40,377,253,578", raw=True),
             table("ball", ["Kuchi", "Nima bo‘ladi"], [["1–2 ball", "Odamlar sezmaydi"], ["3–5 ball", "Seziladi, imoratlarga zarar yetmaydi"], ["6–7 ball", "Devorlarda yoriqlar paydo bo‘ladi"], ["8 ball", "Devorlar yoriladi, ba’zi uylar buziladi"], ["9–10 ball", "Devorlar qulaydi, imoratlar buziladi"], ["11–12 ball", "Relyef o‘zgaradi, o‘ta halokatli"]])],
    cards=[
        card("Tektonik harakatlar", "Yerning ichki kuchlari ta’sirida Yer po‘sti siljiydi, yoriladi, ko‘tariladi, cho‘kadi va bukiladi. Bular tektonik harakatlar deyiladi. Farg‘ona vodiysi va Tyanshan tog‘lari shunday hosil bo‘lgan.", 51, "cho‘kish, bukilish harakatlariga tektonik harakatlar deyiladi", fig="p051-burma-uzilma"),
        card("Magma va lava", "Yer po‘stidagi yoriqdan yuqoriga ko‘tarilgan qaynoq suyuq jins — magma. Yer yuziga oqib chiqqani lava deyiladi. Lava sovib, vulqon tog‘ini hosil qiladi. Vulqon og‘zi — krater.", 52, "Yer yuziga oqib chiqqan qaynoq suyuq modda lava deyiladi", figs=["p052-vulqon", "p052-vulqon-kesmasi"]),
        card("Geyzer", "Vulqonli o‘lkalarda issiq buloqlar ko‘p. Suvi vaqti-vaqti bilan favvoradek otilib turadigani geyzer deyiladi.", 52, "Bunday buloqlar geyzerlar deyiladi", fig="p052-geyzer"),
        card("Zilzila", "Zilzila boshlanadigan chuqur joy — o‘choq, ya’ni gipotsentr. Uning ustidagi yer yuzasi — markaz, ya’ni epitsentr. Eng katta vayronagarchilik epitsentrda bo‘ladi.", 53, "Yer qimirlash markazida eng ko‘p vayronagarchilik bo‘ladi", fig="p053-zilzila-ochogi"),
        card("Zilzila kuchi", "Zilzilani seysmograf yozib oladi. Uning kuchi binolar va relyefga ta’siriga qarab 12 ballda baholanadi.", 53, "ta‘siriga qarab 12 ballda aniqlashadi", fig="ball"),
    ],
    examples=[
        ex("Toshkent zilzilasi", "1966-yilda Toshkentda devorlar yorildi, ayrim binolar quladi. Bu taxminan necha ball?", ["6–7 ballda faqat yoriqlar paydo bo‘ladi.", "Devorlar yorilib, ba’zi uylar buzilsa — 8 ball."], "Taxminan 8 ball", [54, 53], ["1966-yil 26-aprelda Toshkentda qattiq yer qimirlagan", "8 ballda devorlar yorilib"], fig="ball"),
        ex("Magmami yoki lava?", "Suyuq jins hali yer ostida. U nima deyiladi?", ["Yer ostida — magma.", "Yer yuziga chiqqandagina lava bo‘ladi."], "Magma", 52, "U magma deb ataladi"),
    ],
    qs=[
        ch("Yer yuziga oqib chiqqan qaynoq suyuq jins nima deyiladi?", ["Lava", "Magma", "Granit", "Geyzer"], ["Yer ostida u magma edi.", "Yuzaga chiqqach, lava deyiladi."], 52, "Yer yuziga oqib chiqqan qaynoq suyuq modda lava deyiladi"),
        ch("Vulqonning og‘zi nima deb ataladi?", ["Krater", "Epitsentr", "Mantiya", "Graben"], ["U tog‘ning tepasida joylashgan.", "Kul, gaz va toshlar kraterdan otiladi."], 52, "u krater deb ataladi", fig="p052-vulqon-kesmasi"),
        ch("Zilzila paytida eng ko‘p vayronagarchilik qayerda bo‘ladi?", ["Epitsentrda", "Gipotsentrdan eng uzoq joyda", "Okean o‘rtasida"], ["O‘choq ustidagi joy eng kuchli silkinadi.", "Bu joy epitsentr deyiladi."], 53, "Yer qimirlash markazida eng ko‘p vayronagarchilik bo‘ladi", fig="p053-zilzila-ochogi"),
        ch("Suvi vaqti-vaqti bilan favvora kabi otiladigan issiq buloq qanday ataladi?", ["Geyzer", "Krater", "Sharshara"], ["U vulqonli o‘lkalarda uchraydi.", "Bu — geyzer."], 52, "Bunday buloqlar geyzerlar deyiladi", fig="p052-geyzer"),
        ch("Yer qimirlashini qaysi asbob yozib oladi?", ["Seysmograf", "Nivelir", "Kompas", "Barometr"], ["«Seysmos» — yer qimirlash, «grafo» — yozaman.", "Asbob — seysmograf."], 53, "harakatlari juda sezuvchan asbob"),
        num("Zilzila kuchi eng ko‘pi necha ballda baholanadi?", "12", ["Shkala 1 balldan boshlanadi.", "Eng kuchlisi — 12 ball."], 53, "ta‘siriga qarab 12 ballda aniqlashadi", fig="ball"),
        ch("Zilzila bo‘ldi, uy devorlarida faqat yoriqlar paydo bo‘ldi. Kuchi taxminan qancha?", ["6–7 ball", "1–2 ball", "11–12 ball"], ["1–2 ballni odam sezmaydi, 11–12 ball relyefni o‘zgartiradi.", "Devordagi yoriqlar — 6–7 ball belgisi."], 53, "bo‘lganda uy devorlarida yoriqlar paydo bo‘ladi"),
        ch("Tyanshan tog‘lari qanday hosil bo‘lgan?", ["Yer po‘sti harakatlari natijasida", "Shamol qum uyganidan", "Daryo loyqasidan"], ["Tog‘larni Yerning ichki kuchlari hosil qiladi.", "Yer qatlamlari bukilib, tog‘lar ko‘tarilgan."], 51, "Tyanshan tog‘lari shunday hosil bo‘lgan", fig="p051-burma-uzilma"),
    ])

lesson("Yer yuzasi relyefining asosiy shakllari",
    figures=[pic(B + "p056-materiklar.webp", 56, "96,47,406,211", raw=True), pic(B + "p057-relyef-shakllari.webp", 57, "36,293,419,581", raw=True, wipe=["38,295,208,337"]),
             table("balandlik", ["Relyef", "Dengiz sathidan balandligi"], [["Pasttekislik", "0–200 m"], ["Qir", "200–500 m"], ["Yassitog‘lik", "500 m dan baland tekislik"], ["Past tog‘", "500–1000 m"], ["O‘rtacha tog‘", "1000–2000 m"], ["O‘rtacha baland tog‘", "2000–3000 m"], ["Baland tog‘", "3000 m dan yuqori"]])],
    cards=[
        card("Ichki va tashqi kuchlar", "Yerning ichki kuchlari baland-pastliklarni hosil qiladi. Tashqi kuchlar — suv, shamol, muzlik, Quyosh nuri — ularni yemirib tekislaydi. Ular bir-biriga teskari ishlaydi.", 55, "ichki kuchlar baland-pastliklar hosil qiladi"),
        card("Materiklar va okeanlar", "Yerda 6 ta materik bor: Yevrosiyo, Afrika, Shimoliy Amerika, Janubiy Amerika, Antarktida, Avstraliya. Yer yuzining 71 % ini Dunyo okeani, 29 % ini quruqlik egallaydi.", [55, 56], ["Yer sharida 6 ta materik bor", "Dunyo okeani Yer yuzining 71 foiz"], fig="p056-materiklar"),
        card("Orol va yarimorol", "Orolni hamma tomondan suv o‘ragan: Grenlandiya, Madagaskar. Yarimorolni uch tomondan suv o‘raydi, bir tomoni quruqlikka tutashgan: Arabiston, Hindiston.", [55, 56], ["hamma tomondan suv o‘ragan kichikroq quruqliklar orollar", "Arabiston, Hindiston, Hindixitoy eng katta yarimorollar"]),
        card("Tekisliklar", "Tekisliklar ham har xil balandlikda bo‘ladi: pasttekislik, qir va yassitog‘lik. Eng kattalari — Amazonka, G‘arbiy Sibir, Sharqiy Yevropa va Turon tekisliklari.", 57, "Tekisliklar balandligi 200 m dan 500 m gacha bo‘lsa, ular qirlar", fig="balandlik"),
        card("Tog‘lar", "Dunyoning eng baland cho‘qqisi — Himolaydagi Jomolungma, 8848 m. O‘zbekistonda — Hazrati Sulton, 4643 m. Bir-biriga tutashib uzoqqa cho‘zilgan tog‘lar tog‘ tizmasi deyiladi.", 56, "Himolay tog‘laridagi Jomolungma cho‘qqisi", fig="p057-relyef-shakllari"),
    ],
    examples=[
        ex("Bu qanday tog‘?", "Tog‘ning balandligi 1400 m. U qaysi turga kiradi?", ["1000 m dan 2000 m gacha — o‘rtacha tog‘lar.", "1400 m shu oraliqda."], "O‘rtacha tog‘", 57, "1000 m dan 2000 m gacha bo‘lsa, o‘rtacha tog‘lar", fig="balandlik"),
        ex("Jarni kim yaratdi?", "Yomg‘ir suvi tuproqni yuvib, jar hosil qildi. Bu ichki kuchmi yoki tashqi?", ["Suv Yer yuzasida ishlaydi.", "Suv, shamol, muzlik — tashqi kuchlar."], "Tashqi kuch", 55, "Tashqi kuchlar suv, shamol, muzliklar"),
    ],
    qs=[
        num("Yer sharida nechta materik bor?", "6", ["Yevrosiyo, Afrika, ikki Amerika, Antarktida, Avstraliya.", "Jami 6 ta."], 55, "Yer sharida 6 ta materik bor", fig="p056-materiklar"),
        ch("Balandligi 350 m bo‘lgan tekislik nima deyiladi?", ["Qir", "Pasttekislik", "Yassitog‘lik", "Botiq"], ["Pasttekislik 200 m gacha.", "200–500 m oraliqdagi tekislik — qir."], 57, "Tekisliklar balandligi 200 m dan 500 m gacha bo‘lsa, ular qirlar", fig="balandlik"),
        ch("Qaysi biri yarimorol?", ["Hindiston", "Grenlandiya", "Madagaskar", "Kalimantan"], ["Grenlandiya, Madagaskar va Kalimantan — orollar.", "Hindistonning bir tomoni quruqlikka tutashgan."], 56, "Arabiston, Hindiston, Hindixitoy eng katta yarimorollar"),
        ch("Tashqi kuchlar relyefga qanday ta’sir qiladi?", ["Yemirib, tekislaydi", "Yangi tog‘lar ko‘taradi", "Hech qanday ta’sir qilmaydi"], ["Suv va shamol jinslarni yemirib, chuqurlarni to‘ldiradi.", "Natijada yuzani tekislaydi."], 55, "tashqi kuchlar esa ularni tekislaydi"),
        num("Dunyo okeani Yer yuzining necha foizini egallaydi?", "71", ["Quruqlik 29 % ni egallaydi.", "100 − 29 = 71 %."], 56, "Dunyo okeani Yer yuzining 71 foiz", unit="%"),
        ch("O‘zbekistonning eng baland nuqtasi qaysi?", ["Hazrati Sulton", "Jomolungma", "Bo‘kantov", "Tomditov"], ["U Hisor tizmasida, balandligi 4643 m.", "Bu — Hazrati Sulton cho‘qqisi."], 56, "Hazrati Sulton cho‘qqisi (4643 m)"),
        ch("3500 m balandlikdagi tog‘ qaysi guruhga kiradi?", ["Baland tog‘", "O‘rtacha tog‘", "Past tog‘", "Qir"], ["3000 m dan yuqori tog‘lar alohida guruh.", "Ular baland tog‘lar deyiladi."], 57, "3000 m dan yuqori bo‘lsa, baland tog‘lar", fig="p057-relyef-shakllari"),
        ch("Dunyo okeaniga kirmaydigan nomni toping.", ["Kaspiy", "Tinch", "Hind", "Atlantika"], ["To‘rt okean: Tinch, Atlantika, Hind, Shimoliy Muz.", "Kaspiy okean emas."], 56, "Tinch, Atlantika, Hind va Shimoliy Muz okeanlaridan iborat"),
    ])
sys.exit(finish())
