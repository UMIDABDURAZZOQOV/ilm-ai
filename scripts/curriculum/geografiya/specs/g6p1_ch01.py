import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-6/"
start("geo-uz-g6-p1", 1, "Materiklar, okeanlar va geografik qobiq", "grade6/g6p1-ch01-geografik-qobiq.json", first=1)
qobiq = pic(B + "p006-geografik-qobiq.webp", 6, "100,49,417,221", raw=True)

lesson("Materiklar, qit’alar va okeanlar",
    figures=[qobiq, table("okean", ["Okean", "Maydoni"], [["Tinch", "180 mln km²"], ["Atlantika", "91 mln km²"], ["Hind", "76 mln km²"], ["Shimoliy Muz", "14 mln km²"]])],
    cards=[
        card("Nimani o‘rganamiz?", "6-sinfda materiklar va okeanlar tabiatini o‘rganamiz. Ular birga eng katta tabiat kompleksini — geografik qobiqni hosil qiladi.", 5, "Geografik qobiq eng yirik tabiat kompleksidir", fig="p006-geografik-qobiq"),
        card("Materik", "Materik — bir butun yirik quruqlik. Ular oltita: Yevrosiyo, Afrika, Shimoliy Amerika, Janubiy Amerika, Antarktida, Avstraliya.", 6, "Yer yuzida oltita materik bor"),
        card("Qit’a boshqacha", "Qit’a — tarix davomida shakllangan tushuncha. Ular ham oltita: Afrika, Avstraliya, Antarktida, Amerika, Yevropa va Osiyo. Yevropa bilan Osiyo bitta materik, lekin ikkita qit’a.", 6, "Yer yuzi oltita qit‘a"),
        card("Okeanlar va qirg‘oq", "Dunyo okeani to‘rt qismga bo‘linadi. Ayrim olimlar beshinchi — Janubiy okeanni ham ajratadi. Suv bilan quruqlik tutashgan chegara qirg‘oq chizig‘i deyiladi.", [6, 7], ["Olimlar beshinchi Janubiy okeanni ham", "yuzasi tutashgan chegara qirg‘oq chizig‘i deyiladi"], fig="okean"),
    ],
    examples=[
        ex("Materikmi, qit’ami?", "O‘zbekiston qaysi materikda va qaysi qit’ada joylashgan?", ["Materik — Yevrosiyo.", "Yevrosiyoning sharqiy qismi — Osiyo qit’asi."], "Yevrosiyo materigi, Osiyo qit’asi", 6, "Yer yuzi oltita qit‘a"),
        ex("Amerikani sanaymiz", "Nega materiklarda ikkita Amerika bor, qit’alarda bitta?", ["Shimoliy va Janubiy Amerika — ikkita alohida quruqlik.", "Tarixan ikkalasi bitta qit’a hisoblangan."], "Materik — quruqlikka, qit’a — tarixga qarab ajratiladi", 6, "tida, Amerika, Yevropa va Osiyoga ajratilgan"),
    ],
    qs=[
        ch("Qaysi nom materik emas, balki qit’a?", ["Yevropa", "Yevrosiyo", "Avstraliya", "Afrika"], ["Avstraliya va Afrika ham materik, ham qit’a.", "Yevropa — Yevrosiyo materigining qismi, alohida qit’a."], 6, "tida, Amerika, Yevropa va Osiyoga ajratilgan"),
        num("Yer yuzida nechta materik bor?", "6", ["Yevrosiyo, Afrika, ikki Amerika, Antarktida, Avstraliya.", "Jami 6 ta."], 6, "Yer yuzida oltita materik bor"),
        ch("Eng yirik tabiat kompleksi qaysi?", ["Geografik qobiq", "Afrika", "Tinch okean", "Tundra"], ["Materiklar va okeanlar uning qismlari.", "Hammasini geografik qobiq birlashtiradi."], 5, "Geografik qobiq eng yirik tabiat kompleksidir", fig="p006-geografik-qobiq"),
        ch("Ayrim olimlar ajratadigan beshinchi okean qaysi?", ["Janubiy okean", "Kaspiy", "O‘rta dengiz"], ["U Antarktida atrofida.", "Bu — Janubiy okean."], 6, "Olimlar beshinchi Janubiy okeanni ham"),
        ch("Qirg‘oq chizig‘i nima?", ["Suv va quruqlik yuzasi tutashgan chegara", "Ikki materik orasidagi okean", "Dengizning eng chuqur joyi"], ["U xaritada quruqlikni suvdan ajratadi.", "Suv bilan quruqlik chegarasi."], 7, "yuzasi tutashgan chegara qirg‘oq chizig‘i deyiladi"),
    ])

lesson("Xarita, atlas va globus",
    figures=[pic("geografiya-5/p092-issiqlik-mintaqalari.webp", 92, "57,274,443,560", book="geo-uz-g5-p1", raw=True),
             table("tur", ["Nimasiga ko‘ra", "Xarita turlari"], [["Hududi", "Dunyo, yarimsharlar, materik, mamlakat, viloyat"], ["Masshtabi", "Yirik, o‘rta, mayda"], ["Mazmuni", "Umumgeografik va mavzuli"], ["Maqsadi", "O‘quv, ilmiy, turistik, targ‘ibot"]]),
             table("mas", ["Tur", "Masshtab"], [["Yirik", "1 : 10 000 – 1 : 200 000"], ["O‘rta", "1 : 200 000 – 1 : 1 000 000"], ["Mayda", "1 : 1 000 000 va undan mayda"]])],
    cards=[
        card("Xaritalar turlari", "Xaritalar hududi, masshtabi, mazmuni va maqsadiga qarab guruhlanadi.", 7, "Geografik xaritalar g‘oyat", fig="tur"),
        card("Masshtabiga ko‘ra", "1 : 10 000 dan 1 : 200 000 gacha — yirik, 1 : 1 000 000 gacha — o‘rta, undan maydasi — mayda masshtabli. Yirik masshtabda kichik joy, lekin batafsil ko‘rinadi.", 8, "o‘rta masshtabli (1 : 200 000 dan 1 : 1 000 000 gacha)", fig="mas"),
        card("Mazmuniga ko‘ra", "Umumgeografik xarita joyning umumiy ko‘rinishini beradi, masalan tabiiy va siyosiy xarita. Mavzuli xarita bitta narsani ko‘rsatadi: iqlim yoki tabiat zonalari. Bir nechta bog‘liq narsani ko‘rsatsa — kompleks xarita.", 8, "bir qancha komponentlar ko‘rsatilgan"),
        card("Atlas va globus", "Atlas — yagona dastur asosida tuzilgan xaritalar to‘plami. Globus — Yerning kichraytirilgan modeli, unda materiklar shakli xatosiz ko‘rinadi.", [8, 9], ["geografik atlas", "Globusda kartografik"], fig="p092-issiqlik-mintaqalari"),
        card("Bilib qo‘ying", "Beruniy XI asrda shimoliy yarimshar globusini yasagan. Butun Yer globusini 1492-yilda Martin Bexaym yasagan, lekin unda Amerika yo‘q edi. «Atlas» nomini Merkator taklif qilgan.", 9, "1492- yilda Martin Bexaym yasagan"),
    ],
    examples=[
        ex("Masshtab turi", "Shahar xaritasi 1 : 25 000 masshtabda. Bu qanday xarita?", ["1 : 10 000 dan 1 : 200 000 gacha — yirik.", "25 000 shu oraliqda."], "Yirik masshtabli", 8, "yirik masshtabli (1 : 10 000 dan 1 : 200 000 gacha)", fig="mas"),
        ex("Mavzulimi?", "Xaritada faqat yog‘in miqdori ko‘rsatilgan. U qanday xarita?", ["Umumgeografik xarita joyni umumiy ko‘rsatadi.", "Bu yerda bitta mavzu — yog‘in."], "Mavzuli xarita", 8, "Mavzuli tabiiy xaritalarda ayrim tabiat komponentlari"),
    ],
    qs=[
        ch("1 : 5 000 000 masshtabli xarita qaysi turga kiradi?", ["Mayda masshtabli", "O‘rta masshtabli", "Yirik masshtabli"], ["1 000 000 dan katta son — maydaroq masshtab.", "Demak, mayda masshtabli."], 8, "mayda masshtabli (1 : 1 000 000 va undan mayda)", fig="mas"),
        ch("Iqlim xaritasi mazmuniga ko‘ra qanday xarita?", ["Mavzuli", "Umumgeografik", "Siyosiy"], ["U faqat iqlimni ko‘rsatadi.", "Bitta mavzuga bag‘ishlangan xarita — mavzuli."], 8, "Mavzuli tabiiy xaritalarda ayrim tabiat komponentlari"),
        ch("Atlas nima?", ["Xaritalarning tizimli to‘plami", "Yerning kichik modeli", "Bitta shahar plani"], ["Yerning modeli — globus.", "Atlas — xaritalar to‘plami."], 8, "geografik atlas"),
        ch("Materiklar shakli qayerda eng to‘g‘ri ko‘rinadi?", ["Globusda", "Dunyo xaritasida", "Joy planida"], ["Tekis qog‘ozga shar yuzasini xatosiz tushirib bo‘lmaydi.", "Globus shar shaklida, xato yo‘q."], 9, "Globusda kartografik"),
        ch("Sayohatchi uchun tuzilgan xarita qaysi belgiga ko‘ra ajratilgan?", ["Maqsadiga", "Masshtabiga", "Hududiga"], ["Turistik, o‘quv, ilmiy — nima uchun ekanini bildiradi.", "Bu — maqsad."], 8, "Maqsadiga ko‘ra, xaritalarni", fig="tur"),
        ch("XI asrda shimoliy yarimshar globusini kim yasagan?", ["Abu Rayhon Beruniy", "Martin Bexaym", "Merkator"], ["Bexaym globusi 1492-yilda yasalgan.", "Undan ancha oldin — Beruniy."], 9, "Mashhur vatandoshimiz Abu Rayhon Beruniy"),
    ])

lesson("Geografik qobiq",
    figures=[qobiq, pic(B + "p011-qobiq-boglanishi.webp", 11, "66,50,408,279", raw=True)],
    cards=[
        card("Geografik qobiq nima?", "Troposfera, gidrosfera, biosfera va litosferaning ustki qismi bir-biriga ta’sir qilib, yaxlit qobiq hosil qiladi. Bu — geografik qobiq. Qalinligi 30–35 km.", 10, "yaxlit qobiq Yerning geografik qobig‘i deb", fig="p006-geografik-qobiq"),
        card("Chegaralari", "Yuqori chegarasi ozon pardasida, pastkisi g‘ovak jinslarning tagida. Ozon pardasi tirik mavjudotni ultrabinafsha nurlardan saqlaydi.", 10, "Ozon pardasi Yerdagi orga"),
        card("Uchta xususiyat", "Birinchisi: qobiqlar doim bir-biriga ta’sir qiladi. Ikkinchisi: modda va energiya almashinadi. Uchinchisi: faqat shu yerda hayot va inson bor.", 10, "modda va energiya almashinish jarayonining"),
        card("Energiya qayerdan?", "Jarayonlarning ko‘pini Quyosh energiyasi, kamrog‘ini Yerning ichki energiyasi yurgizadi. Okean suvi 3000 yilda, havodagi nam esa atigi 10 kunda yangilanadi.", 10, "okean suvi 3 000 yilda bir marta yangilanadi", fig="p011-qobiq-boglanishi"),
        card("Vertikal va gorizontal tuzilish", "Qobiqlarning ustma-ust joylashishi — vertikal tuzilish. Iqlim mintaqalari va tabiat zonalarining yer yuzi bo‘ylab almashishi — gorizontal tuzilish.", 11, "Bunga iqlim mintaqalari, tabiat zonalari yaqqol misoldir"),
    ],
    examples=[
        ex("Kirmaydigan qismni topamiz", "Yadro geografik qobiqqa kiradimi?", ["Qobiqqa litosferaning faqat ustki qismi kiradi.", "Yadro ancha chuqurda."], "Yo‘q", 10, "yaxlit qobiq Yerning geografik qobig‘i deb"),
        ex("Tuzilish turi", "Tog‘ ustida havo, ostida tosh, yonida daryo. Havo va toshning ustma-ust turishi qaysi tuzilish?", ["Balandlik bo‘yicha joylashish — vertikal.", "Kenglik bo‘yicha almashish — gorizontal."], "Vertikal", 11, "Geografik qobiq"),
    ],
    qs=[
        ch("Geografik qobiqning yuqori chegarasi qayerda?", ["Ozon pardasida", "Oyda", "Tog‘ cho‘qqilarida", "Yer yadrosida"], ["Undan yuqorida hayot yo‘q.", "Chegara ozon pardasiga to‘g‘ri keladi."], 10, "chegarasi ozon pardasiga, pastki chegarasi", fig="p006-geografik-qobiq"),
        ch("Geografik qobiqdagi jarayonlarning asosiy energiyasi qayerdan keladi?", ["Quyoshdan", "Oydan", "Yer yadrosidan"], ["Yerning ichki energiyasi kamroq rol o‘ynaydi.", "Asosiy manba — Quyosh."], 10, "Quyosh energiyasi va kamroq", fig="p011-qobiq-boglanishi"),
        ch("Atmosferadagi nam qancha vaqtda to‘liq yangilanadi?", ["10 kunda", "3000 yilda", "1 soatda"], ["3000 yil — okean suvi uchun.", "Havodagi nam 10 kunda yangilanadi."], 10, "yangilanishi uchun atigi 10 kun kerak bo‘ladi"),
        ch("Tabiat zonalarining almashishi qaysi tuzilishga misol?", ["Gorizontal", "Vertikal", "Ichki"], ["Zonalar yer yuzi bo‘ylab almashadi.", "Bu gorizontal tuzilish."], 11, "Bunga iqlim mintaqalari, tabiat zonalari yaqqol misoldir"),
        ch("Ozon pardasi nimadan himoya qiladi?", ["Ultrabinafsha nurlardan", "Shamoldan", "Zilziladan"], ["U Quyoshdan keladigan zararli nurlarni to‘sadi.", "Bular ultrabinafsha nurlar."], 10, "Ozon pardasi Yerdagi orga"),
        ch("Qaysi biri geografik qobiqqa kirmaydi?", ["Yadro", "Gidrosfera", "Biosfera", "Troposfera"], ["Yadro Yer markazida.", "Qobiqqa faqat ustki qatlamlar kiradi."], 10, "yaxlit qobiq Yerning geografik qobig‘i deb"),
    ])

lesson("Geografik qobiq qanday rivojlangan?",
    figures=[pic(B + "p014-qobiq-shakllanishi.webp", 14, "134,49,387,319", raw=True),
             table("bosqich", ["Bosqich", "Vaqti", "Nima bo‘lgan"], [["Nobiogen", "4,6 mlrd – 570 mln yil oldin", "Litosfera, atmosfera, gidrosfera"], ["Biogen", "570 mln yil oldindan", "Biosfera rivojlangan"], ["Antropogen", "2 mln yil oldindan", "Inson paydo bo‘lgan"]]),
             table("era", ["Era", "Qancha davom etgan", "Asosiy voqea"], [["Arxey", "1 mlrd yil", "Bakteriyalar"], ["Proterozoy", "2 mlrd yil", "Yashil suvo‘tlar"], ["Paleozoy", "330 mln yil", "Quruqlikda o‘simliklar, toshko‘mir"], ["Mezozoy", "173 mln yil", "Dinozavrlar"], ["Kaynozoy", "67 mln yil", "Yosh tog‘lar, inson"]])],
    cards=[
        card("Uch bosqich", "Geografik qobiq uch bosqichda rivojlangan: nobiogen — hayotsiz davr, biogen — hayot kuchaygan davr, antropogen — inson davri.", 12, "ajratishadi: nobio", fig="bosqich"),
        card("Hayot paydo bo‘ladi", "Hayot 3,8–3,5 mlrd yil oldin boshlangan, lekin organizmlar juda oddiy bo‘lgan. 570 mln yil oldin organizmlar ko‘payib, biosfera shakllangan.", 12, "Yerda hayot 3,8 — 3,5 mlrd yil muqaddam paydo", fig="p014-qobiq-shakllanishi"),
        card("Eralar", "Yer tarixi beshta eraga bo‘linadi. Paleozoyda toshko‘mir hosil bo‘lgan, mezozoyda dinozavrlar yashagan. Biz kaynozoy erasida yashayapmiz.", 13, "Geoxronologik jadval", fig="era"),
        card("Inson davri", "Inson 2 mln yil oldin paydo bo‘lgan. Hozir uning xo‘jaligi tabiatni sezilarli o‘zgartiryapti. Orolbo‘yi muammosi shundan.", 12, "Orolbo‘yi ekologik muammosidir"),
    ],
    examples=[
        ex("Qaysi bosqich?", "3 mlrd yil oldin Yerda okean bor edi, organizmlar juda oddiy edi. Bu qaysi bosqich?", ["Biogen bosqich 570 mln yil oldin boshlangan.", "3 mlrd yil undan ancha oldin."], "Nobiogen", 12, "4,6 mlrd yildan to 570 mln yilgacha", fig="bosqich"),
        ex("Eralarni tartiblaymiz", "Mezozoy, paleozoy va kaynozoyni eskisidan yangisiga joylang.", ["Paleozoy — qadimgi hayot.", "Mezozoy — o‘rta.", "Kaynozoy — yangi."], "Paleozoy, mezozoy, kaynozoy", 13, "Geoxronologik jadval", fig="era"),
    ],
    qs=[
        ch("Biogen bosqich nima bilan boshlangan?", ["Organizmlarning tez rivojlanishi bilan", "Inson paydo bo‘lishi bilan", "Oy hosil bo‘lishi bilan"], ["«Bio» — hayot.", "570 mln yil oldin organizmlar taraqqiy etgan."], 12, "570 mln yil muqaddam boshlangan", fig="bosqich"),
        ch("Dinozavrlar qaysi erada yashagan?", ["Mezozoyda", "Kaynozoyda", "Arxeyda", "Paleozoyda"], ["Bu era 173 mln yil davom etgan.", "Dinozavrlar erasi — mezozoy."], 13, "Geoxronologik jadval", fig="era"),
        ch("Biz hozir qaysi erada yashayapmiz?", ["Kaynozoy", "Mezozoy", "Proterozoy"], ["Eng so‘nggi era.", "Inson shu erada paydo bo‘lgan."], 13, "Geoxronologik jadval", fig="era"),
        ch("Antropogen bosqich nimadan boshlanadi?", ["Inson paydo bo‘lganidan", "Okean hosil bo‘lganidan", "Dinozavrlar yo‘qolganidan"], ["«Antropos» — inson.", "Taxminan 2 mln yil oldin."], 12, "Antropogen bosqich inson paydo bo‘lgandan"),
        num("Yer sayyorasi necha milliard yil oldin paydo bo‘lgan?", "4,6", ["Quyosh sistemasi 5 mlrd yil.", "Yer — 4,6 mlrd yil."], 14, "Yer sayyorasi, 4,6 mlrd yil", unit="mlrd yil", fig="p014-qobiq-shakllanishi"),
        ch("Toshko‘mir asosan qaysi erada hosil bo‘lgan?", ["Paleozoyda", "Arxeyda", "Kaynozoyda"], ["O‘sha paytda quruqlikni qalin o‘rmonlar qoplagan.", "Bu — paleozoy erasi."], 13, "Geoxronologik jadval", fig="era"),
    ])

lesson("Geografik qobiq qonuniyatlari",
    figures=[pic(B + "p014-qobiq-shakllanishi.webp", 14, "134,49,387,319", raw=True), pic("geografiya-5/p098-tabiat-zonalari.webp", 98, "57,46,443,417", book="geo-uz-g5-p1", raw=True)],
    cards=[
        card("Bir butunlik", "Bir qism o‘zgarsa, boshqasi ham o‘zgaradi. Daraxtzor kesilsa, yerosti suvi pasayadi, hayvonlar ketadi, shamol tuproqni uchiradi.", 14, "yerosti suvlari sathi pasayadi, u yerda yashovchi", fig="p014-qobiq-shakllanishi"),
        card("Modda va energiya almashinishi", "Moddalar yuqoriga-pastga va yon tomonga harakatlanadi. Masalan, suv aylanadi, vulqon moddani yer yuziga chiqaradi.", 15, "modda va energiya to‘xtovsiz almashinib turadi"),
        card("Ritmiklik", "Bir xil hodisaning takrorlanishi — ritmiklik. Yer o‘z o‘qi atrofida aylangani uchun kun va tun, Quyosh atrofida aylangani uchun fasllar almashadi.", 15, "Ritmiklik ikkiga bo‘linadi: sutkalik va yillik"),
        card("Zonallik va balandlik mintaqalanishi", "Tabiat ekvatordan qutbga tomon almashadi — zonallik. Tog‘ etagidan cho‘qqiga almashsa — balandlik mintaqalanishi.", 15, "almashinib kelishi balandlik mintaqalanishi deyiladi", fig="p098-tabiat-zonalari"),
    ],
    examples=[
        ex("Qaysi qonuniyat?", "Tog‘ daryosi har kuni tushdan keyin to‘lib oqadi. Bu qaysi qonuniyat?", ["Muzlik kunduzi eriydi.", "Hodisa har kuni takrorlanadi — sutkalik ritm."], "Ritmiklik", 15, "Shuning uchun daryolar tushdan keyin", ),
        ex("O‘rmon kesildi", "Tog‘dagi o‘rmon kesildi, bir necha yildan keyin buloq qurib qoldi. Bu nimani ko‘rsatadi?", ["O‘rmon suvni ushlab turardi.", "Bir qism o‘zgardi — boshqasi ham o‘zgardi."], "Bir butunlikni", 14, "yerosti suvlari sathi pasayadi, u yerda yashovchi"),
    ],
    qs=[
        ch("Fasllarning almashishi qaysi qonuniyatga misol?", ["Yillik ritmiklikka", "Sutkalik ritmiklikka", "Balandlik mintaqalanishiga"], ["Fasllar har yili takrorlanadi.", "Bu yillik ritm."], 15, "Ritmiklik ikkiga bo‘linadi: sutkalik va yillik"),
        ch("Kun va tun nega almashadi?", ["Yer o‘z o‘qi atrofida aylanadi", "Yer Quyosh atrofida aylanadi", "Oy Quyoshni to‘sadi"], ["Bir aylanish — bir sutka.", "Quyosh atrofida aylanish fasllarni beradi."], 15, "aylanishi sutkalik, Quyosh atrofida"),
        ch("Ekvatordan qutbga tomon tabiatning almashishi nima deyiladi?", ["Zonallik", "Ritmiklik", "Tektonika"], ["Issiqlik qutbga tomon kamayadi.", "Tabiat zona-zona almashadi — zonallik."], 15, "birin-ketin almashinishiga zonallik deb", fig="p098-tabiat-zonalari"),
        ch("Daraxtzor kesilsa, yerosti suvi sathi nima bo‘ladi?", ["Pasayadi", "Ko‘tariladi", "O‘zgarmaydi"], ["Daraxt namni yerga shimdiradi.", "U yo‘qolsa, suv kamayadi."], 14, "yerosti suvlari sathi pasayadi, u yerda yashovchi"),
        ch("Balandlik mintaqalanishi qayerda kuzatiladi?", ["Tog‘larda", "Tekisliklarda", "Okean tubida"], ["Balandga chiqqan sari sovuqlashadi.", "Shuning uchun tog‘da tabiat almashadi."], 15, "almashinib kelishi balandlik mintaqalanishi deyiladi"),
        ch("Modda almashinuviga nima ta’sir qilmaydi?", ["Xaritaning masshtabi", "Quyosh energiyasi", "Yerning ichki energiyasi", "Gravitatsiya kuchi"], ["Uch kuch ishlaydi: Quyosh, Yer ichi, gravitatsiya.", "Masshtabning tabiatga aloqasi yo‘q."], 15, "Yerning ichki energiyasi, Quyosh energiyasi hamda gravitatsiya"),
    ])

lesson("Litosfera va Yer relyefi",
    figures=[pic(B + "p018-litosfera.webp", 18, "103,46,413,227", raw=True, wipe=["160,214,345,227"]), pic("geografiya-5/p047-litosfera-plitalari.webp", 47, "37,312,421,561", book="geo-uz-g5-p1", raw=True),
             table("tub", ["Okean tubi", "Chuqurligi"], [["Shelf", "0–200 m"], ["Materik yonbag‘ri", "200–3000 m"], ["Abissal", "3000–6000 m"], ["Botiqlar", "6000 m dan chuqur"]])],
    cards=[
        card("Litosfera qalinligi", "Litosfera — Yer po‘sti va yuqori mantiyaning bir qismi. Okean tagida 50–60 km, quruqlikda 100–200 km. Yer po‘sti bilan mantiya chegarasi Moxorovichich chegarasi deyiladi.", [16, 17], ["yevropalik olim Moxorovichich aniqlagan", "100 — 200 km gacha qalinlikka ega"], fig="p018-litosfera"),
        card("Platforma va geosinklinal", "Platforma — Yer po‘stining mustahkam joyi, tekisliklarga to‘g‘ri keladi: Sharqiy Yevropa, Sibir. Geosinklinal — serharakat joy: zilzila, vulqon va tog‘lar ko‘p, masalan Himolay.", 16, "Platformalar tekisliklarga to‘g‘ri keladi"),
        card("Plitalar nega siljiydi?", "7 ta yirik va 6 ta kichikroq plita bor. Ular ostidagi yumshoq qatlam — astenosfera ustida siljiydi. To‘qnashsa tog‘ ko‘tariladi, uzoqlashsa yangi okean po‘sti hosil bo‘ladi.", 17, "Yettita yirik (6 ta materik va bitta Tinch", fig="p047-litosfera-plitalari"),
        card("Quruqlik relyefi", "Quruqlikning 60 % i tekislik, 40 % i tog‘. Eng baland nuqta — Jomolungma, 8848 m. Eng past — O‘lik dengiz, −405 m.", 17, "larning 40 % ini, tekisliklar".replace("larning", "quruqlikning")),
        card("Okean tubi", "Avval shelf, keyin materik yonbag‘ri, abissal va eng chuqur botiqlar keladi. O‘rta okean tizmalari 60 ming km ga cho‘zilgan.", 18, "abissal (yunoncha, tubsiz) 6 000 m gacha", fig="tub"),
    ],
    examples=[
        ex("Balandlik farqi", "Yer yuzasining eng baland va eng past quruqlik nuqtalari orasidagi farq qancha?", ["Jomolungma 8848 m, O‘lik dengiz −405 m.", "8848 + 405 = 9253 m."], "9253 m", 17, "405 m ga (O‘lik dengiz)"),
        ex("Zilzila qayerda ko‘p?", "Sibir va Himolayning qaysi birida kuchli zilzila ko‘proq?", ["Sibir — platforma, mustahkam.", "Himolay — geosinklinal mintaqa."], "Himolayda", 16, "Geosinklinal mintaqalar Yer po‘stining o‘ta serharakat joylari"),
    ],
    qs=[
        ch("Platformalarga nima xos?", ["Mustahkam va tekis", "Kuchli zilzila", "Yosh baland tog‘lar"], ["Ularda zilzila va vulqon deyarli bo‘lmaydi.", "Platforma — barqaror tekis joy."], 16, "Platformalar tekisliklarga to‘g‘ri keladi"),
        ch("Litosfera plitalari qaysi qatlam ustida siljiydi?", ["Astenosfera", "Yadro", "Granit", "Ozon"], ["U yumshoq va elastik.", "Bu — astenosfera."], 17, "oralig‘idagi astenosfera", fig="p018-litosfera"),
        num("Yirik litosfera plitalari nechta?", "7", ["6 tasi materik, 1 tasi Tinch okean.", "6 + 1 = 7."], 17, "Yettita yirik (6 ta materik va bitta Tinch"),
        ch("O‘rta okean tizmalarida plitalar nima qiladi?", ["Bir-biridan uzoqlashadi", "To‘qnashadi", "To‘xtab turadi"], ["Mantiyadan modda chiqadi.", "Plitalar uzoqlashib, yangi okean po‘sti hosil bo‘ladi."], 17, "yangi okean po‘sti hosil", fig="p047-litosfera-plitalari"),
        ch("Quruqlikning eng past joyi qayerda?", ["O‘lik dengiz bo‘yida", "Jomolungmada", "Kaspiy bo‘yida", "Amazonkada"], ["U dengiz sathidan 405 m past.", "Bu — O‘lik dengiz."], 17, "405 m ga (O‘lik dengiz)"),
        ch("Okean tubidagi 4000 m chuqurlik qaysi mintaqa?", ["Abissal", "Shelf", "Materik yonbag‘ri", "Botiq"], ["Yonbag‘ir 3000 m gacha, botiq 6000 m dan.", "4000 m — abissal."], 18, "abissal (yunoncha, tubsiz) 6 000 m gacha", fig="tub"),
        ch("Materik yer po‘stida bor, okeannikida yo‘q qatlam qaysi?", ["Granit", "Bazalt", "Cho‘kindi"], ["Okean po‘sti ham uch qatlam, lekin...", "unda granit qatlami uchramaydi."], 17, "qatlam uchramaydi", fig="p018-litosfera"),
    ])

lesson("Materiklar qanday paydo bo‘lgan?",
    figures=[pic(B + "p020-plitalar-mexanizmi.webp", 20, "110,401,410,546", raw=True), pic("geografiya-5/p047-litosfera-plitalari.webp", 47, "37,312,421,561", book="geo-uz-g5-p1", raw=True)],
    cards=[
        card("Yer po‘stining hosil bo‘lishi", "Yer avval qizigan holatda bo‘lgan. Yengil moddalar yuqoriga chiqib Yer po‘stini, og‘irlari cho‘kib yadroni hosil qilgan.", 19, "ko‘tarilgan, og‘ir moddalari esa pastga cho‘kkan"),
        card("Pangeya", "200 mln yil oldin bitta materik — Pangeya va bitta okean — Pantalassa bo‘lgan. Keyin Pangeya Lavraziya va Gondvanaga ajralgan.", 20, "Keyinchalik Pangeya ikkita yirik"),
        card("Hozirgi materiklar", "Lavraziyadan Shimoliy Amerika va Yevrosiyo ajralgan. Gondvanadan Afrika, Avstraliya, Antarktida va Janubiy Amerika. Afrika va Janubiy Amerika qirg‘oqlari hozir ham bir-biriga mos keladi.", 20, "Lavraziyadan Shimoliy Amerika va Yevrosiyo, Gondvanadan", fig="p047-litosfera-plitalari"),
        card("Plitalar tektonikasi", "Mantiyadagi qaynoq moddalar aylanib oqadi va plitalarni siljitadi. Yorilgan joyda rift paydo bo‘ladi: Afrika yer yorig‘i, Baykal, Qizil dengiz.", [20, 21], ["moddalarning uyurmali harakati sababdir", "disasi Afrika yer yorig‘i, Baykal ko‘li, Qizil dengiz"], fig="p020-plitalar-mexanizmi"),
        card("Kim birinchi aytgan?", "Materiklar siljishini nemis olimi Vegener 1912-yilda isbotlashga uringan. Beruniy esa bu fikrni undan taxminan 9 asr oldin aytgan.", 19, "1912- yilda nemis geologi A. Vegener ishlab chiqqan"),
    ],
    examples=[
        ex("Kimning avlodi?", "Avstraliya Lavraziyadanmi yoki Gondvanadanmi ajralgan?", ["Lavraziya — Shimoliy Amerika va Yevrosiyo.", "Qolgan to‘rttasi Gondvanadan."], "Gondvanadan", 20, "esa Afrika, Avstraliya, Antarktida va Janubiy Amerika"),
        ex("Bir xil qirg‘oq", "Afrika va Janubiy Amerika qirg‘oqlari nega bir-biriga mos keladi?", ["Ular qadimda bitta quruqlik edi.", "Keyin ajralib, orasida okean paydo bo‘ldi."], "Bir materikdan ajralgani uchun", 20, "Janubiy Amerika va Afrika qirg‘oqlarining bir-biriga"),
    ],
    qs=[
        ch("Qadimgi yagona materik nima deb ataladi?", ["Pangeya", "Pantalassa", "Tetis", "Gondvana"], ["Pantalassa va Tetis — okeanlar.", "Yagona materik — Pangeya."], 20, "bo‘lgan. Keyinchalik Pangeya ikkita"),
        ch("Qaysi materik Lavraziyadan ajralgan?", ["Yevrosiyo", "Afrika", "Avstraliya", "Antarktida"], ["Lavraziyadan ikkitasi: Shimoliy Amerika va ...", "Yevrosiyo."], 20, "Lavraziyadan Shimoliy Amerika va Yevrosiyo, Gondvanadan"),
        ch("Plitalarni nima harakatlantiradi?", ["Mantiyadagi moddalar harakati", "Shamol", "Okean to‘lqinlari"], ["Harakat Yer ichidan keladi.", "Mantiyadagi issiq modda aylanib oqadi."], 20, "moddalarning uyurmali harakati sababdir", fig="p020-plitalar-mexanizmi"),
        ch("Qaysi joyda Yer po‘sti kengayib, yorilmoqda?", ["Qizil dengizda", "Himolayda", "Sibir tekisligida"], ["Himolayda plitalar to‘qnashadi.", "Qizil dengiz — kengayish joyi."], 21, "disasi Afrika yer yorig‘i, Baykal ko‘li, Qizil dengiz"),
        ch("Materiklar siljishi haqida eng birinchi kim aytgan?", ["Beruniy", "Vegener", "Laplas"], ["Vegener — 1912-yilda.", "Beruniy bu fikrni 9 asr oldin aytgan."], 19, "Lekin undan deyarli 9 asr avval vatandoshimiz"),
        ch("Lavraziya va Gondvana qaysi materikning bo‘laklari?", ["Pangeyaning", "Afrikaning", "Yevrosiyoning"], ["Avval bitta materik bo‘lgan.", "U ikkiga bo‘lingan."], 20, "Keyinchalik Pangeya ikkita yirik"),
    ])

lesson("Gidrosfera va uning qismlari",
    figures=[pic("geografiya-5/p069-antarktida-muzligi.webp", 69, "53,47,228,177", book="geo-uz-g5-p1", raw=True), pic("geografiya-5/p064-daryo-havzasi.webp", 64, "94,336,406,561", book="geo-uz-g5-p1", raw=True),
             table("shor", ["Kenglik", "Sho‘rligi"], [["Ekvator", "34 ‰"], ["Tropiklar", "36 ‰"], ["Mo‘tadil va qutbiy", "33 ‰"], ["O‘rtacha", "35 ‰"]])],
    cards=[
        card("Okean suvi", "Okean suvining o‘rtacha sho‘rligi 35 ‰: 1 litr suvda 35 g tuz. Eng iliq okean — Tinch, +19,4 °C. Sho‘r suv 0 °C da emas, −2 °C da muzlaydi. Okean Quyosh issiqligini yig‘ib turadi.", 22, "Okean suvlarining o‘rtacha sho‘rligi 35", fig="shor"),
        card("Daryolar", "Daryo ko‘pligi yog‘in va relyefga bog‘liq. Amazonka va Kongo sernam joyda. Amudaryo, Sirdaryo va Nil esa cho‘lni kesib o‘tadi — ular tranzit daryolar.", 22, "darolar cho‘llarni kesib o‘tadi".replace("daro", "daryo"), fig="p064-daryo-havzasi"),
        card("Ko‘llar", "Ko‘llar tektonik, muzlik, vulqonli, karst va sun’iy bo‘ladi. Kaspiy, Orol, Issiqko‘l va Balxash — oqmas ko‘llar. Baykal 1620 m, Tanganika 1470 m chuqur. Balxashning yarmi chuchuk, yarmi sho‘r.", 22, "Balxash ko‘lining yarmi chuchuk, yarmi sho‘r"),
        card("Muzliklar", "Muzliklar quruqlikning 11 % ini qoplaydi, 99 % i qutbiy o‘lkalarda. Ekvatorda qor chizig‘i 4,5–5 km balandda, qutbda dengiz sathida.", 23, "Muzliklar quruqlikning 11 % maydonini egallaydi", fig="p069-antarktida-muzligi"),
        card("Yerosti suvi va muzloq yerlar", "Yerosti suvi yog‘in shimilishidan hosil bo‘ladi. Shimolda yer ko‘p yil muzlab yotadi — ko‘p yillik muzloq yerlar, qalinligi 1500 m gacha.", 23, "Yerosti suvlari yog‘inlarning Yer po‘stiga shimilishidan"),
    ],
    examples=[
        ex("Tuzni hisoblaymiz", "Sho‘rligi 35 ‰ bo‘lgan 2 litr okean suvida qancha tuz bor?", ["35 ‰ — 1 litrda 35 g.", "35 × 2 = 70 g."], "70 g", 22, "Okean suvlarining o‘rtacha sho‘rligi 35", fig="shor"),
        ex("Qor chizig‘i", "Kilimanjaro ekvator yonida, balandligi 5895 m. Nega cho‘qqisida qor bor?", ["U yerda qor chizig‘i taxminan 4,5 km.", "5895 m > 4500 m."], "Cho‘qqi qor chizig‘idan baland", 23, "Kilimanjaro vulqonini 4 500 m"),
    ],
    qs=[
        ch("Okean suvining o‘rtacha sho‘rligi qancha?", ["35 ‰", "3,5 ‰", "270 ‰"], ["270 ‰ — O‘lik dengiz.", "Okeanda o‘rtacha 35 ‰."], 22, "Okean suvlarining o‘rtacha sho‘rligi 35", fig="shor"),
        ch("Sho‘rlik qayerda eng yuqori?", ["Tropiklarda", "Ekvatorda", "Qutblarda"], ["Tropikda issiq va yog‘in kam, suv ko‘p bug‘lanadi.", "Tuz qoladi — 36 ‰."], 22, "Okean suvlarining o‘rtacha sho‘rligi 35", fig="shor"),
        ch("Tranzit daryo qaysi?", ["Amudaryo", "Amazonka", "Kongo"], ["Tranzit daryo cho‘lni kesib o‘tadi.", "Amudaryo tog‘dan boshlanib, cho‘ldan o‘tadi."], 22, "daryolar cho‘llarni kesib o‘tadi"),
        ch("Muzliklarning 99 % i qayerda?", ["Qutbiy o‘lkalarda", "Tog‘larda", "Tekisliklarda"], ["Antarktida va Grenlandiya — ulkan muz.", "Tog‘larda juda oz qismi bor."], 23, "Muzliklar quruqlikning 11 % maydonini egallaydi", fig="p069-antarktida-muzligi"),
        num("Sho‘rligi 35 ‰ bo‘lgan 10 litr suvda necha gramm tuz bor?", "350", ["1 litrda 35 g.", "35 × 10 = 350."], 22, "Okean suvlarining o‘rtacha sho‘rligi 35", unit="g", variant=True),
        ch("Yarmi chuchuk, yarmi sho‘r ko‘l qaysi?", ["Balxash", "Baykal", "Tanganika", "O‘lik dengiz"], ["O‘lik dengiz butunlay sho‘r.", "Balxashning yarmi chuchuk."], 22, "Balxash ko‘lining yarmi chuchuk, yarmi sho‘r"),
        ch("Eng iliq okean qaysi?", ["Tinch", "Shimoliy Muz", "Atlantika"], ["Uning o‘rtacha harorati +19,4 °C.", "Bu — Tinch okean."], 22, "Tinch okean eng issiq"),
    ])

lesson("Atmosfera va iqlim omillari",
    figures=[pic(B + "p025-atmosfera.webp", 25, "138,49,349,352", raw=True), pic("geografiya-5/p081-shamollar.webp", 81, "35,366,303,553", book="geo-uz-g5-p1", raw=True)],
    cards=[
        card("Qatlamlar", "Atmosfera beshta qatlam: troposfera, stratosfera, mezosfera, termosfera, ekzosfera. Havoning 80 % i troposferada.", 24, "80 % i to‘g‘ri keladi", fig="p025-atmosfera"),
        card("Balandda harorat", "Dengiz sathida o‘rtacha +14 °C bo‘lsa, troposfera tepasida −55 °C. Har 100 m da 0,6 °C sovuqlashadi.", 24, "ko‘tarilganda o‘rtacha 0,6"),
        card("Uch omil", "Iqlimni uch omil belgilaydi: geografik kenglik, atmosfera bosimi va havo massalari, yer yuzasi tuzilishi. Kenglik qancha issiqlik kelishini belgilaydi.", 25, "asosan, uchta omil ta‘sir etadi", fig="p081-shamollar"),
        card("Havo massalari", "Ekvatorial havo issiq va nam, tropik — issiq va quruq, mo‘tadil — iliq va nam, qutbiy — sovuq va quruq.", 26, "ekvatorial (issiq va nam), tropik (issiq va"),
    ],
    examples=[
        ex("Haroratni hisoblaymiz", "Yer yuzasida +20 °C. 500 m balandda harorat qancha?", ["Har 100 m da 0,6 °C: 5 × 0,6 = 3.", "20 − 3 = 17."], "+17 °C", 24, "ko‘tarilganda o‘rtacha 0,6"),
        ex("Qaysi havo massasi?", "Bir joyga issiq va juda quruq havo keldi. U qaysi havo massasi?", ["Ekvatorial — issiq, lekin nam.", "Issiq va quruq — tropik."], "Tropik", 26, "ekvatorial (issiq va nam), tropik (issiq va"),
    ],
    qs=[
        num("Yer yuzasida +25 °C. 1000 m balandda harorat necha °C?", "19", ["1000 m — 10 marta 100 m.", "10 × 0,6 = 6; 25 − 6 = 19."], 24, "ko‘tarilganda o‘rtacha 0,6", unit="°C", variant=True),
        ch("Atmosfera havosining ko‘p qismi qaysi qatlamda?", ["Troposferada", "Stratosferada", "Ekzosferada"], ["Quyi qatlam eng zich.", "80 % i troposferada."], 24, "80 % i to‘g‘ri keladi", fig="p025-atmosfera"),
        ch("Ekvatorial havo massasi qanday?", ["Issiq va nam", "Issiq va quruq", "Sovuq va quruq"], ["Ekvator yonida yog‘in ko‘p.", "Havosi issiq va nam."], 26, "ekvatorial (issiq va nam), tropik (issiq va"),
        ch("Qaysi biri iqlim hosil qiluvchi omil emas?", ["Xaritaning rangi", "Geografik kenglik", "Atmosfera bosimi", "Yer yuzasi tuzilishi"], ["Omillar uchta.", "Xarita rangi iqlimga ta’sir qilmaydi."], 25, "asosan, uchta omil ta‘sir etadi"),
        ch("Nega ekvatordan qutbga tomon sovuqlashadi?", ["Quyosh energiyasi kamayadi", "Okean kamayadi", "Tog‘lar balandlashadi"], ["Bu geografik kenglik omili.", "Qutbga issiqlik kam tushadi."], 25, "harorati 25 — 26 °C dan"),
        ch("Troposfera qalinligi ekvatorda qancha?", ["17 km", "8–9 km", "50 km"], ["Qutblarda 8–9 km.", "Ekvatorda 17 km."], 24, "Qalinligi ekvatorda 17 km, qutblarda"),
    ])

lesson("Yerning iqlim mintaqalari",
    figures=[pic("geografiya-5/p092-issiqlik-mintaqalari.webp", 92, "57,274,443,560", book="geo-uz-g5-p1", raw=True),
             table("asosiy", ["Asosiy mintaqa", "Havo massasi", "Iqlimi"], [["Ekvatorial", "Issiq, nam", "Yil bo‘yi issiq va seryomg‘ir"], ["Tropik", "Issiq, quruq", "Yozi issiq, qishi iliq, quruq"], ["Mo‘tadil", "Iliq, nam", "To‘rt fasl aniq"], ["Qutbiy", "Sovuq, quruq", "Yil bo‘yi sovuq, muzlik"]]),
             table("oraliq", ["Oraliq mintaqa", "Yozda", "Qishda"], [["Subekvatorial", "Ekvatorial havo, yomg‘irli", "Tropik havo, quruq"], ["Subtropik", "Tropik havo, quruq", "Mo‘tadil havo, yog‘inli"], ["Subarktika", "Mo‘tadil havo", "Qutbiy havo, sovuq"]])],
    cards=[
        card("7 ta asosiy, 6 ta oraliq", "Yerda 7 ta asosiy va 6 ta oraliq iqlim mintaqasi bor. Asosiysida yil bo‘yi bitta havo massasi turadi.", 26, "7 ta asosiy va 6 ta oraliq iqlim mintaqalari", fig="p092-issiqlik-mintaqalari"),
        card("Asosiy mintaqalar", "Bitta ekvatorial, ikkita tropik, ikkita mo‘tadil, ikkita qutbiy. To‘rt fasl faqat mo‘tadil mintaqada aniq ko‘rinadi.", 26, "Yerning iqlim mintaqalari", fig="asosiy"),
        card("Oraliq mintaqalar", "Nomida «sub» bor. Ularda havo massasi fasl bo‘yicha almashadi: yozda bir qo‘shnisidan, qishda ikkinchisidan keladi.", 26, "fasllar bo‘yicha almashib turadi", fig="oraliq"),
    ],
    examples=[
        ex("Mintaqani topamiz", "Yozi issiq va quruq, qishi iliq va yomg‘irli joy qaysi mintaqada?", ["Yozda quruq — tropik havo.", "Qishda yog‘in — mo‘tadil havo.", "Ikkalasi almashadi — subtropik."], "Subtropik", 26, "fasllar bo‘yicha almashib turadi", fig="oraliq"),
        ex("Nechta qutbiy?", "7 ta asosiy mintaqadan qutbiylari nechta va qaysilar?", ["Har yarimsharda bittadan.", "Shimolda arktika, janubda antarktika."], "2 ta: arktika va antarktika", 26, "7 ta asosiy va 6 ta oraliq iqlim mintaqalari", fig="asosiy"),
    ],
    qs=[
        num("Asosiy va oraliq iqlim mintaqalari jami nechta?", "13", ["7 ta asosiy, 6 ta oraliq.", "7 + 6 = 13."], 26, "7 ta asosiy va 6 ta oraliq iqlim mintaqalari"),
        ch("Qaysi mintaqa oraliq?", ["Subtropik", "Tropik", "Mo‘tadil", "Ekvatorial"], ["Oraliq mintaqalar nomi «sub» bilan boshlanadi.", "Subtropik — oraliq."], 26, "fasllar bo‘yicha almashib turadi", fig="oraliq"),
        ch("To‘rt fasl qaysi mintaqada aniq ko‘rinadi?", ["Mo‘tadil", "Ekvatorial", "Qutbiy"], ["Ekvatorda doim yoz, qutbda doim sovuq.", "To‘rt fasl — mo‘tadil mintaqada."], 26, "Yerning iqlim mintaqalari", fig="asosiy"),
        ch("Subekvatorial mintaqada yoz qanday bo‘ladi?", ["Yomg‘irli", "Quruq", "Sovuq"], ["Yozda ekvatorial havo keladi.", "U nam, shuning uchun yomg‘ir ko‘p."], 26, "fasllar bo‘yicha almashib turadi", fig="oraliq"),
        ch("Asosiy mintaqalarda havo massasi qanday?", ["Yil bo‘yi bitta", "Har faslda almashadi", "Har kuni almashadi"], ["Almashish — oraliq mintaqalarga xos.", "Asosiysida bitta havo massasi hukmron."], 26, "bitta havo massasi hukmron"),
        ch("Tropik iqlimga nima xos?", ["Issiq va quruq", "Doim yomg‘irli", "Doim qorli"], ["Tropik havo quruq.", "Yog‘in kam yog‘adi, cho‘llar ko‘p."], 26, "Yerning iqlim mintaqalari", fig="asosiy"),
    ])

lesson("Tabiat komplekslari va zonallik",
    figures=[pic("geografiya-5/p098-tabiat-zonalari.webp", 98, "57,46,443,417", book="geo-uz-g5-p1", raw=True), pic(B + "p132-balandlik-mintaqalari.webp", 132, "1")],
    cards=[
        card("Tabiat kompleksi", "Relyef, iqlim, suv, tuproq, o‘simlik va hayvonlar birga tabiat kompleksini (landshaftni) hosil qiladi. Eng kattasi — geografik qobiq, keyin materiklar va okeanlar, undan keyin zonalar.", 27, "ega bo‘lgan hududlar tabiat komplekslari (landshaft)"),
        card("Zonalar ketma-ketligi", "Mo‘tadil mintaqada shimoldan janubga: tayga, aralash o‘rmon, keng bargli o‘rmon, o‘rmon-dasht, dasht, chalacho‘l, cho‘l. Okeandan uzoqlashgan sari ham nam kamayib, zonalar almashadi.", 28, "dasht, chalacho‘l va cho‘l tabiat zonalari joylashgan", fig="p098-tabiat-zonalari"),
        card("Tog‘da", "Tog‘ qancha baland va ekvatorga yaqin bo‘lsa, balandlik mintaqalari shuncha ko‘p bo‘ladi.", 28, "undagi tabiat komplekslari shuncha", fig="p132-balandlik-mintaqalari"),
        card("Okeanda va inson yaratgan komplekslar", "Dunyo okeanida ham 11 ta tabiat mintaqasi bor. Inson o‘zgartirgan komplekslar antropogen landshaft deyiladi: ekinzor, shahar.", 28, "Dunyo okeanida 11 ta tabiat mintaqasi ajra"),
    ],
    examples=[
        ex("Qaysi tog‘da ko‘proq?", "Ekvatordagi 5000 m li va shimoldagi 1500 m li tog‘. Qaysi birida balandlik mintaqalari ko‘p?", ["Ekvatorga yaqin — etagi issiq.", "Balandroq — ko‘proq almashadi."], "Ekvatordagisida", 28, "undagi tabiat komplekslari shuncha", fig="p132-balandlik-mintaqalari"),
        ex("Tabiiymi, antropogenmi?", "Paxta dalasi qanday landshaft?", ["Uni odam yaratgan.", "Inson o‘zgartirgan — antropogen."], "Antropogen", 28, "komplekslar yoki antropogen landshaftlar"),
    ],
    qs=[
        ch("Tabiat kompleksini nima hosil qiladi?", ["Bir-biriga bog‘langan tabiat komponentlari", "Faqat o‘simliklar", "Faqat relyef"], ["Relyef, iqlim, suv, tuproq, jonzotlar birga ishlaydi.", "Ular o‘zaro bog‘langan."], 27, "ega bo‘lgan hududlar tabiat komplekslari (landshaft)"),
        ch("Shimoldan janubga qaysi tartib to‘g‘ri?", ["Tayga, dasht, cho‘l", "Cho‘l, dasht, tayga", "Dasht, tayga, cho‘l"], ["Tayga shimolda, sovuq.", "Cho‘l janubda, issiq va quruq."], 28, "dasht, chalacho‘l va cho‘l tabiat zonalari joylashgan", fig="p098-tabiat-zonalari"),
        ch("Balandlik mintaqalari soni nimaga bog‘liq?", ["Tog‘ balandligi va geografik o‘rniga", "Tog‘ nomiga", "Aholi soniga"], ["Baland va ekvatorga yaqin tog‘da ular ko‘p.", "Demak, balandlik va o‘rin muhim."], 28, "undagi tabiat komplekslari shuncha", fig="p132-balandlik-mintaqalari"),
        num("Dunyo okeanida nechta tabiat mintaqasi ajratilgan?", "11", ["1 ta ekvatorial va har xil 5 tur, ikkitadan.", "1 + 2 × 5 = 11."], 28, "Dunyo okeanida 11 ta tabiat mintaqasi ajra"),
        ch("Antropogen landshaftni toping.", ["Shahar", "Antarktida muzligi", "Tundra", "Qalin tayga"], ["Antropogen — inson yaratgan.", "Shahar shunga misol."], 28, "komplekslar yoki antropogen landshaftlar"),
        ch("Tabiat zonalari nomi ko‘proq nima bilan bog‘liq?", ["O‘simlik qoplami bilan", "Daryolar bilan", "Mamlakatlar bilan"], ["Tayga, savanna, dasht — o‘simliklarga qarab.", "Nomlar o‘simlikdan olingan."], 27, "Ularning nomlari ko‘proq o‘simlik qoplami bilan"),
    ])

lesson("Yer yuzi aholisi va tabiiy boyliklar",
    figures=[ours(B + "m-aholi-zich.webp"),
             table("boylik", ["Guruh", "Misol"], [["Mineral", "Neft, temir, osh tuzi"], ["Iqlimiy", "Issiqlik, yorug‘lik"], ["Suv", "Daryo, ko‘l, yerosti suvi"], ["Yer", "Hosildor tuproq"], ["Biologik", "O‘simlik, hayvon"]])],
    cards=[
        card("Aholi soni", "2016-yilda Yer aholisi 7 mlrd 400 mln dan oshgan. Aholi avval sekin, keyin juda tez ko‘paygan. XX asrning 60-yillaridagi keskin o‘sish «demografik portlash» deyiladi.", 29, "demografik portlash"),
        card("Uch irq", "Odamlar uch katta irqqa bo‘linadi: yevropeoid, mongoloid va negroid. Ular orasida aralash irqlar ham ko‘p. Barcha irqlar teng.", 29, "yevropeoid, mongoloid va negroid"),
        card("Zich joylashgan hududlar", "To‘rtta hududda aholi juda zich: Janubiy Osiyo, Sharqiy Osiyo, G‘arbiy Yevropa va Shimoliy Amerikaning sharqi. Odamlar ko‘proq dengiz bo‘yida yashaydi.", 30, "Yer yuzida aholi zich joylashgan to‘rtta", fig="m-aholi-zich"),
        card("Besh xil boylik", "Tabiiy boyliklar: mineral, iqlimiy, suv, yer va biologik. Biologik boyliklarni qayta tiklash mumkin.", 30, "mineral, iqlimiy, suv, yer va biolo", fig="boylik"),
        card("Landshaft va himoya", "Tabiiy, tabiiy-antropogen (yaylov) va antropogen (shahar) landshaftlar bor. Tabiatni asrash uchun qo‘riqxona va milliy bog‘lar tashkil etiladi, noyob turlar «Qizil kitob»ga kiritiladi.", 31, "2. Tabiiy-antropogen landshaftlar"),
    ],
    examples=[
        ex("Nega sohilda?", "Nega ko‘p odam dengiz bo‘yida yashaydi?", ["Iqlimi yumshoq, yashashga qulay.", "Dengiz transporti arzon, portlar bor."], "Iqlim qulay, transport arzon", 30, "eng arzon dengiz transportiga yaqin"),
        ex("Yaylov qaysi guruh?", "Chorva boqiladigan yaylov qanday landshaft?", ["O‘ti tabiiy, lekin inson foydalanadi.", "Oraliq holat — tabiiy-antropogen."], "Tabiiy-antropogen", 31, "2. Tabiiy-antropogen landshaftlar"),
    ],
    qs=[
        ch("Qaysi hududda aholi juda zich?", ["Janubiy Osiyoda", "Antarktidada", "Avstraliya cho‘lida", "Grenlandiyada"], ["Hindiston va Bangladesh shu yerda.", "Bu — Janubiy Osiyo."], 30, "Yer yuzida aholi zich joylashgan to‘rtta", fig="m-aholi-zich"),
        ch("«Demografik portlash» nima?", ["Aholining juda tez ko‘payishi", "Aholining kamayishi", "Vulqon otilishi"], ["«Demos» — xalq.", "Aholi keskin o‘sgan davr shunday ataladi."], 29, "demografik portlash"),
        num("Asosiy irqlar nechta?", "3", ["Yevropeoid, mongoloid, negroid.", "Jami 3 ta."], 29, "yevropeoid, mongoloid va negroid"),
        ch("Qaysi boylikni qayta tiklash mumkin?", ["Biologik", "Neft", "Temir rudasi"], ["O‘simlik va hayvonlar ko‘payadi.", "Neft va ruda tiklanmaydi."], 30, "ularni qayta tiklash mumkinligidir", fig="boylik"),
        ch("Yo‘qolib borayotgan turlar qayerga kiritiladi?", ["Qizil kitobga", "Atlasga", "Geoxronologik jadvalga"], ["Bu kitobdagi turlar alohida himoya qilinadi.", "U «Qizil kitob» deyiladi."], 31, "Yo‘qolib ketish xavfi bo‘lgan"),
        ch("Lalmikor yer qaysi landshaftga kiradi?", ["Tabiiy-antropogen", "Tabiiy", "Shahar"], ["Yaylov va lalmikor yer — oraliq holat.", "Tabiiy va inson ta’siri aralash."], 31, "2. Tabiiy-antropogen landshaftlar"),
    ])
sys.exit(finish())
