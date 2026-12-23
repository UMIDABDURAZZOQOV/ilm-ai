import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-5/"
start("geo-uz-g5-p1", 6, "Yerning havo qobig‘i — atmosfera", "grade5/g5p1-ch06-atmosfera.json", first=23)

lesson("Atmosferaning tuzilishi",
    figures=[pic(B + "p073-atmosfera-qatlamlari.webp", 73, "303,113,420,553", raw=True),
             table("havo", ["Gaz", "Havodagi ulushi"], [["Azot", "78 %"], ["Kislorod", "21 %"], ["Karbonat angidrid va boshqa gazlar", "1 %"]])],
    cards=[
        card("Havo qobig‘i", "Atmosfera Yerni ko‘rpadek o‘raydi. U bizni meteor jismlardan va zararli ultrabinafsha nurlardan saqlaydi. Atmosfera bo‘lmasa, Yer kunduzi juda qizib, kechasi qattiq sovib ketardi.", 73, "Havo qobig‘i Yer yuzini"),
        card("Havo tarkibi", "Havoning 78 % i azot, 21 % i kislorod. Qolgani karbonat angidrid, boshqa gazlar, suv bug‘i va chang. Avtomobil va korxona tutuni havoni ifloslaydi.", 73, "Havo dagi gazlarning 78 % ini azot", fig="havo"),
        card("Troposfera", "Eng quyi qatlam, o‘rtacha qalinligi 10–11 km. Suv bug‘i shu yerda, shuning uchun bulut, yomg‘ir va shamol ham shu qatlamda bo‘ladi. Har 1000 m ko‘tarilganda harorat o‘rtacha 6 °C pasayadi.", 74, "tirik mavjudotlar shu qatlamda yashaydi", fig="p073-atmosfera-qatlamlari"),
        card("Yuqori qatlamlar", "Troposfera ustida stratosfera bor, u 50–55 km gacha. Undan yuqorida mezosfera, termosfera va ekzosfera joylashgan. U yerda havo juda siyrak, qutb yog‘dusi va «yulduz uchishi» shu yerda ko‘rinadi.", 74, "hodisalari shu qatlamlarda ro‘y beradi"),
        card("Atmosferani o‘rganish", "Havoni meteorologik stansiyalar, havo sharlari, raketalar va sun’iy yo‘ldoshlar kuzatadi. Ma’lumotlardan ob-havo xaritalari tuziladi.", 74, "minglab meteorologik stansiyalarda o‘rganiladi"),
    ],
    examples=[
        ex("Balandda necha daraja?", "Yer yuzasida +20 °C. 2000 m balandlikda harorat qancha?", ["Har 1000 m da 6 °C pasayadi: 6 × 2 = 12.", "20 − 12 = 8 °C."], "+8 °C", 74, "Yuqoriga ko‘tarilgan sari har 1000 m da harorat"),
        ex("Yomg‘ir qaysi qatlamda?", "Nega yomg‘ir stratosferada yog‘maydi?", ["Bulut suv bug‘idan hosil bo‘ladi.", "Suv bug‘ining hammasi troposferada."], "Suv bug‘i faqat troposferada", 74, "Havodagi barcha suv bug‘lari shu qatlamda", fig="p073-atmosfera-qatlamlari"),
    ],
    qs=[
        ch("Havoda qaysi gaz eng ko‘p?", ["Azot", "Kislorod", "Karbonat angidrid"], ["Kislorod 21 %.", "Azot — 78 %, eng ko‘pi."], 73, "Havo dagi gazlarning 78 % ini azot", fig="havo"),
        ch("Bulut va yomg‘ir qaysi qatlamda hosil bo‘ladi?", ["Troposferada", "Stratosferada", "Mezosferada", "Ekzosferada"], ["Suv bug‘i eng quyi qatlamda.", "Bu — troposfera."], 74, "Bu qatlamda bulutlar paydo bo‘ladi", fig="p073-atmosfera-qatlamlari"),
        num("Yer yuzasida +15 °C. 1000 m balandlikda harorat necha °C?", "9", ["Har 1000 m da 6 °C pasayadi.", "15 − 6 = 9."], 74, "Yuqoriga ko‘tarilgan sari har 1000 m da harorat", unit="°C", variant=True),
        ch("Troposfera ustida qaysi qatlam joylashgan?", ["Stratosfera", "Litosfera", "Ekzosfera"], ["Uning yuqori chegarasi 50–55 km.", "Bu — stratosfera."], 74, "Yuqori chegarasi 50–55 km balandda", fig="p073-atmosfera-qatlamlari"),
        ch("Atmosfera bizni nimadan saqlaydi?", ["Zararli ultrabinafsha nurlardan", "Zilziladan", "Suv toshqinidan"], ["U Yerni qalqon kabi o‘rab turadi.", "Ultrabinafsha nurlar va meteor jismlarni to‘sadi."], 73, "yoshning tirik jonlar uchun zararli bo‘lgan ultrabinafsha"),
        ch("«Yulduz uchishi» va qutb yog‘dusi qayerda kuzatiladi?", ["Atmosferaning yuqori qatlamlarida", "Troposferada", "Okean ustidagi tumanda"], ["Bu joyda havo juda siyrak.", "Bu — mezosfera, termosfera va ekzosfera."], 74, "hodisalari shu qatlamlarda ro‘y beradi"),
        ch("Troposfera qayerda eng qalin?", ["Ekvator ustida", "Shimoliy qutb ustida", "Janubiy qutb ustida"], ["Qutblar ustida 8–9 km.", "Ekvatorda 17 km gacha yetadi."], 74, "ekvatorda 17 km gacha yetadi"),
    ])

lesson("Havo harorati",
    figures=[pic(B + "p077-toshkent-harorati.webp", 77, "169,47,421,200", raw=True)],
    cards=[
        card("Haroratni o‘lchash", "Harorat termometr bilan o‘lchanadi. Termometr yerdan 2 m balandda, soyada turishi kerak. Stansiyalarda har 3 soatda, ya’ni sutkada 8 marta o‘lchanadi.", 75, "Termometr yer yuzasidan 2 m balandga"),
        card("O‘rtacha harorat", "Sutkadagi 8 ta natija qo‘shiladi va 8 ga bo‘linadi. Oylik o‘rtacha uchun kunlar soniga, yillik uchun 12 ga bo‘linadi.", 76, "Haroratlar yig‘indisi 72 °C : 8 = 9 °C"),
        card("Amplituda", "Eng yuqori va eng past harorat farqi — amplituda. Kun soat 14–15 da eng issiq, Quyosh chiqishidan oldin eng sovuq bo‘ladi. Toshkentda yillik amplituda: 27 − (−1) = 28 °C.", 76, "Masalan, Toshkentda yillik amplituda 28 °C ga teng", fig="p077-toshkent-harorati"),
        card("Harorat nimaga bog‘liq?", "Quyosh nuri tik tushsa, yer kuchli isiydi. Balandda esa sovuqroq: har 1000 m da 6 °C pasayadi. Shuning uchun baland tog‘larda qor yozda ham erimaydi.", 77, "larda qor va muzliklar yozda ham erimay turadi"),
    ],
    examples=[
        ex("Sutkalik o‘rtacha", "Kuzatishlar: +6, +4, +5, +10, +14, +16, +10, +7 °C. O‘rtacha harorat qancha?", ["Yig‘indi: 6 + 4 + 5 + 10 + 14 + 16 + 10 + 7 = 72.", "72 : 8 = 9."], "+9 °C", 76, "Haroratlar yig‘indisi 72 °C : 8 = 9 °C"),
        ex("Tog‘da necha daraja?", "Toshkentda (400 m) +35 °C. Nurota tog‘ida (1400 m) harorat qancha?", ["Balandlik farqi: 1400 − 400 = 1000 m.", "35 − 6 = 29 °C."], "+29 °C", 79, "Toshkentda havo harorati +35 °C bo‘lganda Nurota tog‘ida"),
    ],
    qs=[
        num("Sutkadagi 8 ta o‘lchov yig‘indisi 64 °C. O‘rtacha sutkalik harorat necha °C?", "8", ["Yig‘indi o‘lchovlar soniga bo‘linadi.", "64 : 8 = 8."], 75, "shunchaga bo‘linadi", unit="°C", variant=True),
        num("Kunduzi +16 °C, kechasi +4 °C. Sutkalik amplituda necha °C?", "12", ["Amplituda — eng yuqori va eng past farqi.", "16 − 4 = 12."], 76, "eng past harorat farqi 12 °C ga teng", unit="°C"),
        num("Tekislikda +20 °C. 3000 m balandlikdagi tog‘da harorat necha °C?", "2", ["6 × 3 = 18 °C pasayadi.", "20 − 18 = 2."], 77, "tekislikda havo harorati +20 °C bo‘lganda", unit="°C"),
        ch("Kun davomida havo qachon eng issiq bo‘ladi?", ["Soat 14–15 larda", "Quyosh chiqishi oldidan", "Yarim tunda", "Soat 7 da"], ["Yer tushgacha isib boradi.", "Eng yuqori harorat soat 14–15 da."], 76, "Havoning harorati kunduz kuni soat 14"),
        ch("Termometr nega soyaga qo‘yiladi?", ["Quyosh nuri asbobning o‘zini qizitmasligi uchun", "Shamol tegmasligi uchun", "Yomg‘irda ko‘rinishi uchun"], ["Biz havo haroratini o‘lchamoqchimiz.", "Quyosh tushsa, asbob qizib, noto‘g‘ri ko‘rsatadi."], 75, "Quyosh nuri termometrga tushmaydi"),
        ch("Toshkentda qaysi oy eng issiq?", ["Iyul", "Yanvar", "Mart", "Oktabr"], ["Iyulda o‘rtacha +27 °C.", "Yanvarda esa −1 °C."], 76, "iyul oyidagi o‘rtacha harorat +27 °C", fig="p077-toshkent-harorati"),
        ch("Haroratning sutkalik farqi qayerda eng katta?", ["Cho‘lda", "Okean ustida", "Dengiz ustida"], ["Suv ustida farq 1–2 °C.", "Cho‘lda 15–20 °C gacha boradi."], 76, "dasht va cho‘llarda 15–20 °C gacha boradi"),
    ])

lesson("Havo bosimi",
    figures=[pic(B + "p078-barometrlar.webp", 78, "58,46,170,321", raw=True)],
    cards=[
        card("Havo ham bosadi", "1 m³ havo 1 kg 330 g keladi. Havo Yerga va undagi hamma narsaga bosadi — bu havo bosimi. Biz sezmaymiz, chunki tanamiz ichidagi bosim ham shunday.", 77, "Havoning Yer yuzasiga va undagi barcha narsalarga bo‘lgan bosimini"),
        card("Barometr", "Bosim barometr bilan o‘lchanadi. Simobli barometr (a) stansiyalarda ishlatiladi. Metall barometr (b) aneroid deyiladi, uni olib yurish oson.", 77, "simobli barometr va metall barometr", fig="p078-barometrlar"),
        card("Normal bosim", "Dengiz bo‘yida 0 °C da simob 760 mm ni ko‘rsatadi. Bu normal bosim: 760 mm simob ustuni.", [77, 78], ["simob 760 millimetr", "Bunday bosim normal"], fig="p078-barometrlar"),
        card("Balandda bosim kamayadi", "Har 100 m ko‘tarilganda bosim 10 mm pasayadi. 3000 m da nafas qisilib, bosh aylanishi mumkin. Bosimga qarab joyning balandligini topsa bo‘ladi.", [78, 77], ["har 100 m ko‘tarilganda barometrdagi simob 10 mm pasayadi", "Agar tog‘da 3000 m balandga ko‘tarilsa"]),
    ],
    examples=[
        ex("Toshkent balandligi", "Dengiz bo‘yida 760 mm, Toshkentda 720 mm. Toshkent dengiz sathidan qancha baland?", ["Farq: 760 − 720 = 40 mm.", "Har 10 mm — 100 m. 4 × 100 = 400 m."], "400 m", 78, "Toshkentning dengiz sathidan balandligi qancha"),
        ex("Qorjontovda bosim", "Toshkentda (400 m) bosim 720 mm. Qorjontovda (2400 m) bosim qancha?", ["Balandlik farqi: 2400 − 400 = 2000 m.", "2000 : 100 = 20, 20 × 10 = 200 mm.", "720 − 200 = 520 mm."], "520 mm", 79, "havo bosimi 720 mm Hg ga teng bo‘lganda Qorjontov"),
    ],
    qs=[
        ch("Havo bosimi qaysi asbob bilan o‘lchanadi?", ["Barometr", "Termometr", "Fluger", "Exolot"], ["«Baros» — og‘irlik, bosim.", "Asbob — barometr."], 77, "simobli barometr va metall barometr", fig="p078-barometrlar"),
        num("Normal havo bosimi necha mm simob ustuniga teng?", "760", ["U dengiz bo‘yida, 0 °C da o‘lchanadi.", "760 mm."], 78, "Bunday bosim normal", unit="mm"),
        num("Tog‘ etagida bosim 740 mm. 300 m yuqorida bosim necha mm bo‘ladi?", "710", ["Har 100 m da 10 mm pasayadi.", "3 × 10 = 30, 740 − 30 = 710."], 78, "har 100 m ko‘tarilganda barometrdagi simob 10 mm pasayadi", unit="mm", variant=True),
        num("Dengiz bo‘yida 760 mm, qishloqda 700 mm. Qishloq dengizdan necha metr baland?", "600", ["Farq 60 mm.", "Har 10 mm — 100 m, demak 600 m."], 78, "har 100 m ko‘tarilganda barometrdagi simob 10 mm pasayadi", unit="m", variant=True),
        ch("Bosim qayerda eng yuqori?", ["Dengiz bo‘yida", "Baland tog‘ cho‘qqisida", "Tog‘ yonbag‘rida"], ["Balandga chiqqan sari bosim kamayadi.", "Eng past joy — dengiz bo‘yi."], 78, "har 100 m ko‘tarilganda barometrdagi simob 10 mm pasayadi"),
        ch("Biz havo bosimini nega sezmaymiz?", ["Tanamiz ichidagi bosim unga teng", "Havoning og‘irligi yo‘q", "U faqat tog‘da bo‘ladi"], ["Havo tashqaridan bosadi.", "Ichki bosim uni muvozanatlaydi."], 77, "chunki havo bosimi odam tanasidagi ichki bosim bilan bir xil"),
        ch("Aneroid nima?", ["Metall barometr", "Simobli termometr", "Shamol ko‘rsatkichi"], ["Barometr ikki xil bo‘ladi.", "Simobsiz, metall turi — aneroid."], 77, "simobli barometr va metall barometr", fig="p078-barometrlar"),
    ])

lesson("Shamol",
    figures=[pic(B + "p080-briz.webp", 80, "59,403,444,563", raw=True), pic(B + "p081-shamollar.webp", 81, "35,366,303,553", raw=True),
             pic(B + "p101-musson.webp", 101, "82,213,400,359", raw=True),
             pic(B + "p081-fluger.webp", 81, "328,365,421,557", raw=True), pic(B + "p089-shamollar-guli.webp", 89, "240,199,425,406", raw=True)],
    cards=[
        card("Shamol nega esadi?", "Havo bosim yuqori joydan past joyga harakatlanadi. Bu — shamol. Bosim farqi qancha katta bo‘lsa, shamol shuncha kuchli.", 80, "Havoning mana shunday gorizontal harakatiga shamol deyiladi"),
        card("Briz", "Quruqlik tez isiydi va tez soviydi, suv esa sekin. Kunduzi briz dengizdan quruqlikka, kechasi quruqlikdan dengizga esadi.", 80, "marta o‘zgartirib turadigan shamolga briz shamoli deyiladi", fig="p080-briz"),
        card("Musson", "Musson yo‘nalishini yilda ikki marta o‘zgartiradi. Yozda dengizdan nam havo keltirib, ko‘p yomg‘ir yog‘diradi. Qishda quruqlikdan esadi va quruq bo‘ladi. U Sharqiy va Janubiy Osiyoda kuchli.", 81, "Musson shamollari Sharqiy va Janubiy Osiyoda kuchli", fig="p101-musson"),
        card("Passat va G‘arbiy shamollar", "Passatlar 30° kengliklardan ekvatorga doim esib turadi. O‘rta kengliklarda G‘arbiy shamollar esadi, O‘zbekistonga yog‘inni shular olib keladi.", [81, 82], ["Bu shamollar passat shamollari deyiladi", "doim g‘arb tomondan shamollar esib turadi"], fig="p081-shamollar"),
        card("Shamolni o‘lchash", "Shamol qayerdan esayotgan bo‘lsa, o‘sha tomon nomini oladi. Yo‘nalishini fluger, tezligini anemometr ko‘rsatadi. Bir oy yoki yildagi shamollar chizmasi — «shamollar guli».", [82, 88], ["Shamolning tezligi anemometr yordamida o‘lchanadi", "larning yo‘nalishini ko‘rsatuvchi chizma «shamollar guli»"], figs=["p081-fluger", "p089-shamollar-guli"]),
    ],
    examples=[
        ex("Varrak uchirish", "Sohilda kunduzi varrak qaysi tomonga uchadi?", ["Kunduzi quruqlik issiq, bosim past.", "Shamol dengizdan quruqlikka esadi."], "Dengizdan quruqlik tomonga", 80, "dengiz ustidagi havo quruqlikka tomon harakatlanadi", fig="p080-briz"),
        ex("Qaysi shamol kuchliroq?", "Ikki joyda bosim farqi: birinchisida 718 va 701 mm, ikkinchisida 685 va 724 mm. Qayerda shamol kuchliroq?", ["718 − 701 = 17 mm.", "724 − 685 = 39 mm.", "Farq katta joyda shamol kuchli."], "Ikkinchisida", 88, "quyidagi holatlardan qaysi birida shamol kuchliroq"),
    ],
    qs=[
        ch("Shamol qayerdan qayerga esadi?", ["Bosim yuqori joydan past joyga", "Bosim past joydan yuqori joyga", "Doim shimoldan janubga"], ["Havo bosimi katta joydan siqib chiqariladi.", "U past bosimli joyga oqadi."], 80, "Havoning mana shunday gorizontal harakatiga shamol deyiladi"),
        ch("Kechasi briz qaysi tomonga esadi?", ["Quruqlikdan dengizga", "Dengizdan quruqlikka", "Tog‘dan tog‘ga"], ["Kechasi quruqlik tez soviydi, bosimi ortadi.", "Shamol quruqlikdan dengizga esadi."], 80, "shamol quruqlikdan dengiz tomonga esadi", fig="p080-briz"),
        ch("Yo‘nalishini yilda ikki marta o‘zgartiradigan shamol qaysi?", ["Musson", "Briz", "Passat"], ["Briz bir sutkada ikki marta o‘zgaradi.", "Yilda ikki marta — musson."], 81, "shamollarga musson shamollari"),
        ch("Shamol yo‘nalishini qaysi asbob ko‘rsatadi?", ["Fluger", "Barometr", "Anemometr", "Termometr"], ["Anemometr tezlikni o‘lchaydi.", "Yo‘nalishni fluger ko‘rsatadi."], 82, "strelkasi doim shamol", fig="p081-fluger"),
        ch("Shamol g‘arbdan sharqqa esyapti. U qanday nomlanadi?", ["G‘arbiy shamol", "Sharqiy shamol", "Janubiy shamol"], ["Shamol qayerdan kelsa, o‘sha tomon nomini oladi.", "U g‘arbdan kelyapti."], 82, "Masalan, shamol g‘arbdan esayotgan bo‘lsa, g‘arbiy shamol"),
        ch("O‘zbekistonga yog‘inni qaysi shamollar olib keladi?", ["G‘arbiy shamollar", "Passatlar", "Mussonlar"], ["O‘zbekiston o‘rta kengliklarda joylashgan.", "U yerda G‘arbiy shamollar esadi."], 82, "doim g‘arb tomondan shamollar esib turadi", fig="p081-shamollar"),
        ch("«Shamollar guli»da chiziq uzunligi nimani bildiradi?", ["O‘sha tomondan shamol esgan kunlar sonini", "Shamolning haroratini", "Yog‘in miqdorini"], ["Har bir tomonga alohida chiziq chiziladi.", "Uzun chiziq — ko‘p kun esgan."], 88, "mondan esgan kunlar soniga mos", fig="p089-shamollar-guli"),
    ])

lesson("Havo namligi va bulutlar",
    figures=[table("namlik", ["Harorat", "1 m³ havo sig‘diradigan suv bug‘i"], [["0 °C", "5 g"], ["+10 °C", "9 g"], ["+20 °C", "17 g"], ["+30 °C", "30 g"]]),
             pic(B + "p086-bulutlar.webp", 86, "95,46,405,468", raw=True)],
    cards=[
        card("Suv bug‘i", "Havoda doim ko‘rinmas suv bug‘i bor. U okean, tuproq va o‘simliklardan ko‘tariladi. Havo issiq bo‘lsa, ko‘proq bug‘ sig‘diradi.", 84, "Havoning qancha suv bug‘ini tutib turishi havo haroratiga bog‘liq", fig="namlik"),
        card("Mutlaq va nisbiy namlik", "1 m³ havodagi suv bug‘i grammda — mutlaq namlik. Nisbiy namlik esa havo sig‘dira oladigan bug‘ning necha foizi borligini ko‘rsatadi. Bug‘ to‘la bo‘lsa, namlik 100 %. Namlikni gigrometr o‘lchaydi.", 84, "Namga to‘yingan havoda nisbiy namlik 100 % bo‘ladi"),
        card("Bulut qanday hosil bo‘ladi?", "Issiq havo ko‘tarilib, yuqorida soviydi. Undagi ortiqcha bug‘ mayda tomchilarga aylanadi — bu bulut. Harorat 0 °C dan past bo‘lsa, bulut muz zarrachalaridan iborat bo‘ladi.", 84, "Yuqorida issiq havo soviganda bug‘ mayda suv tomchilariga"),
        card("Uch xil bulut", "To‘p-to‘p bulut jala yog‘diradi. Qat-qat bulut osmonni tekis qoplaydi. Patsimon bulut juda balandda bo‘ladi va ob-havo ayniyotganini bildiradi.", [84, 85], ["Bulutlarning, asosan, uch turi bo‘ladi", "Bunday bulutlar patsimon bulutlar deyiladi"], fig="p086-bulutlar"),
    ],
    examples=[
        ex("Nisbiy namlik", "+30 °C da havoda 15 g suv bug‘i bor. Nisbiy namlik necha foiz?", ["+30 °C da havo 30 g sig‘diradi.", "15 — 30 ning yarmi, ya’ni 50 %."], "50 %", 84, "Bunda havoning nisbiy namligi 50 % deyiladi", fig="namlik"),
        ex("Bulutga qarab", "Osmonda juda baland, oq tolaga o‘xshash yupqa bulut bor. U nima deyiladi va nimadan darak beradi?", ["Oq tola — patsimon bulut.", "U ob-havo aynishini bildiradi."], "Patsimon, ob-havo ayniydi", 85, "Ular ob-havo aynib kelayotganini bildiradi", fig="p086-bulutlar"),
    ],
    qs=[
        ch("Qaysi haroratda havo eng ko‘p suv bug‘ini sig‘diradi?", ["+30 °C", "+10 °C", "0 °C"], ["Issiq havo ko‘p bug‘ sig‘diradi.", "+30 °C da 30 g."], 84, "Havoning qancha suv bug‘ini tutib turishi havo haroratiga bog‘liq", fig="namlik"),
        num("0 °C da havo 5 g bug‘ sig‘diradi, hozir unda 3 g bor. Nisbiy namlik necha foiz?", "60", ["3 : 5 = 0,6.", "0,6 — bu 60 %."], 90, "Nisbiy namligi", unit="%", variant=True, fig="namlik"),
        ch("Havo namligi qaysi asbob bilan o‘lchanadi?", ["Gigrometr", "Barometr", "Fluger", "Seysmograf"], ["«Gigro» — nam.", "Asbob — gigrometr."], 84, "Meteorologik stansiyalarda havo namligi maxsus gigrometr"),
        ch("Jala qaysi bulutdan yog‘adi?", ["To‘p-to‘p", "Patsimon", "Hech qaysidan"], ["Patsimon bulut yupqa, soyasi ham yo‘q.", "Jala yomg‘irli to‘p-to‘p bulutdan yog‘adi."], 84, "Bunday bulutlardan qattiq yomg‘ir, jala quyadi", fig="p086-bulutlar"),
        ch("Iliq havo soviganda undagi ortiqcha bug‘ nima bo‘ladi?", ["Suv tomchilariga aylanadi", "Yo‘q bo‘lib ketadi", "Kislorodga aylanadi"], ["Sovuq havo kam bug‘ sig‘diradi.", "Ortiqchasi tomchiga aylanib, bulut bo‘ladi."], 84, "Yuqorida issiq havo soviganda bug‘ mayda suv tomchilariga"),
        ch("Namga to‘yingan havoning nisbiy namligi qancha?", ["100 %", "50 %", "0 %"], ["To‘yingan — ortiq bug‘ sig‘maydi.", "Demak, 100 %."], 84, "Namga to‘yingan havoda nisbiy namlik 100 % bo‘ladi"),
        ch("Qaysi bulut eng balandda bo‘ladi?", ["Patsimon", "Qat-qat", "To‘p-to‘p"], ["U oq tolaga o‘xshaydi.", "Taxminan 6000 m balandda uchraydi."], 86, "B ulutlarning turlari", fig="p086-bulutlar"),
    ])

lesson("Yog‘inlar",
    figures=[pic(B + "p087-yogin-olchagich.webp", 87, "34,46,159,280", raw=True),
             table("daraja", ["Joy", "Yog‘in", "Bug‘lanish", "Namlanish darajasi"], [["Toshkent", "400 mm", "1600 mm", "0,25"], ["Piskom", "900 mm", "900 mm", "1,0"]])],
    cards=[
        card("Yog‘in turlari", "Bulutdagi mayda tomchilar qo‘shilib, yomg‘ir bo‘ladi. Tomchi juda balandda muzlasa — do‘l. Sovuqda esa mayda muzlar qo‘shilib, qor uchquniga aylanadi.", 85, "yomg‘ir tomchilari muzlab do‘lga aylanadi"),
        card("Shudring va qirov", "Yog‘in bulutsiz ham bo‘ladi. Kechqurun yer va o‘simliklar soviydi, bug‘ tomchiga aylanib shudring tushadi. Sovuqda shudring o‘rniga qirov bo‘ladi.", 85, "Yog‘in faqat bulutdan emas, ochiq havodan ham yog‘adi"),
        card("Yog‘inni o‘lchash", "Yog‘in o‘lchagich miqdorni millimetrda ko‘rsatadi. Toshkentga yiliga taxminan 400 mm yog‘adi. Eng ko‘p yog‘in Gavayi orollarida — 14400 mm.", 85, "Yillik yog‘in miqdori 14400 mm ga teng", fig="p087-yogin-olchagich"),
        card("Nega yog‘in har xil?", "O‘zbekiston okeandan uzoq, shuning uchun yog‘in kam. G‘arbdagi tekisliklarda 200 mm atrofida, sharqdagi tog‘larda 800–900 mm. Nam shamolga qaragan yonbag‘irga ko‘proq yog‘adi.", [85, 86], ["Ayniqsa, mamlakatimizning g‘arbiy, shimoli-g‘arbiy", "yog‘in ancha ko‘p – 800–900 mm"]),
        card("Namlanish darajasi", "Yillik yog‘in bug‘lanish miqdoriga bo‘linadi. O‘simlikka 0,9–1,1 eng qulay. Toshkentda 0,25, shuning uchun ekinlar sug‘oriladi.", 87, "namlanish darajasi 400 mm : 1600 mm = 0,25", fig="daraja"),
    ],
    examples=[
        ex("Andijonda nam yetadimi?", "Yillik yog‘in 500 mm, bug‘lanish 1500 mm. Namlanish darajasi qancha?", ["500 : 1500 ≈ 0,33.", "Bu 0,9 dan ancha kam."], "≈ 0,33 — nam yetishmaydi", 90, "Andijon viloyati 500 mm 1500 mm"),
        ex("Ertalabki tomchilar", "Tunda yomg‘ir yog‘magan, lekin ertalab o‘t ho‘l. Nega?", ["Kechasi o‘t sovigan.", "Havodagi bug‘ unda tomchiga aylangan."], "Shudring tushgan", 85, "Biz buni shudring deymiz"),
    ],
    qs=[
        ch("Do‘l qanday hosil bo‘ladi?", ["Yomg‘ir tomchilari balandda muzlaydi", "Qor yerda eriydi", "Shudring quriydi"], ["Iliq havo tomchilarni juda balandga ko‘taradi.", "U yerda ular muzlab, do‘l bo‘ladi."], 85, "yomg‘ir tomchilari muzlab do‘lga aylanadi"),
        ch("Bulutsiz havoda qaysi yog‘in hosil bo‘ladi?", ["Shudring", "Do‘l", "Qor"], ["U sovigan o‘t va yerda paydo bo‘ladi.", "Bu — shudring."], 85, "Yog‘in faqat bulutdan emas, ochiq havodan ham yog‘adi"),
        ch("O‘zbekistonda yog‘in nega kam?", ["Okean va dengizlardan uzoq", "Juda baland joylashgan", "Shamol esmaydi"], ["Nam havo okeandan keladi.", "O‘zbekistonga u kam yetib keladi."], 85, "O‘zbekiston okean va dengizlardan uzoqda"),
        num("Yillik yog‘in 900 mm, bug‘lanish 900 mm. Namlanish darajasi nechaga teng?", "1", ["Yog‘in bug‘lanishga bo‘linadi.", "900 : 900 = 1."], 90, "Piskom qishlog‘i 900 mm 900 mm", fig="daraja"),
        ch("Namlanish darajasi 0,25 bo‘lsa, dehqon nima qilishi kerak?", ["Ekinni sug‘orishi kerak", "Suvni quritishi kerak", "Hech narsa qilmasligi kerak"], ["Qulay daraja 0,9–1,1.", "0,25 juda kam, nam yetishmaydi."], 87, "Shuning uchun ekinlar va daraxtlarni sug‘orib turish zarur", fig="daraja"),
        ch("Yer yuzida eng ko‘p yog‘in qayerda yog‘adi?", ["Gavayi orollarida", "Toshkentda", "Antarktidada"], ["U yerda yiliga 14400 mm yog‘adi.", "Bu — Tinch okeandagi Gavayi orollari."], 85, "Eng ko‘p yog‘in Tinch okeandagi Gavayi orollarida"),
        ch("Yog‘in miqdori qaysi birlikda o‘lchanadi?", ["Millimetrda", "Gradusda", "Foizda"], ["Toshkentda yiliga 400 mm yog‘adi.", "«mm» — millimetr."], 85, "o‘rtacha hisobda 400 mm ga yaqin", fig="p087-yogin-olchagich"),
    ])

lesson("Ob-havo va iqlim",
    figures=[pic(B + "p092-issiqlik-mintaqalari.webp", 92, "57,274,443,560", raw=True),
             table("farq", ["", "Dengiz iqlimi", "Kontinental iqlim"], [["Qish", "Iliq", "Sovuq"], ["Yoz", "Salqin", "Issiq"], ["Yog‘in", "Ko‘p", "Kam"]])],
    cards=[
        card("Ob-havo", "Ob-havo — havoning bugungi yoki yaqin kunlardagi holati. Uning belgilari: harorat, namlik, shamol va bosim. U tez-tez o‘zgaradi. Bir necha kun o‘zgarmasa, barqaror ob-havo deyiladi.", [90, 91], ["harorat, namlik, shamol va havo bosimidir", "uni barqaror ob-havo deyiladi"]),
        card("Iqlim", "Iqlim — joyning ko‘p yillik ob-havosi. U bir-ikki kunda o‘zgarmaydi. Uy, yo‘l va to‘g‘on qurishda, ekin ekishda iqlim hisobga olinadi.", 91, "shu joyning iqlimi deyiladi"),
        card("Issiqlik mintaqalari", "Ekvator Quyoshdan eng ko‘p, qutblar eng kam issiqlik oladi. Yerda 5 ta mintaqa bor: 1 ta issiq, 2 ta mo‘tadil, 2 ta sovuq.", 92, "tropik, ikkita mo‘tadil va ikkita sovuq mintaqalardir", fig="p092-issiqlik-mintaqalari"),
        card("Dengiz va kontinental iqlim", "Dengizga yaqin joyda qish iliq, yoz salqin, yog‘in ko‘p. Okeandan uzoqda qish sovuq, yoz issiq, yog‘in kam. O‘zbekiston iqlimi kontinental. Iqlimga balandlik va tog‘lar ham ta’sir qiladi.", 92, "Qish sovuq, yoz issiq va yog‘in kam yog‘adigan iqlim kontinental", fig="farq"),
    ],
    examples=[
        ex("Ob-havomi yoki iqlim?", "«Ertaga yomg‘ir yog‘adi» va «Bu yerda yoz doim issiq va quruq». Qaysi biri iqlim haqida?", ["Birinchisi bir kun haqida — ob-havo.", "Ikkinchisi ko‘p yillik holat — iqlim."], "Ikkinchisi", 91, "shu joyning iqlimi deyiladi"),
        ex("Bir xil kenglik, har xil qish", "Ispaniya va O‘zbekiston bir xil kenglikda. Nega Ispaniyada qish iliqroq?", ["Ispaniya Atlantika okeani yonida.", "Okeandan iliq va nam havo keladi."], "Okean yaqin", 92, "Atlantika okeanidan Ispaniya va Gretsiyaga"),
    ],
    qs=[
        ch("Joyning ko‘p yillik ob-havo holati nima deyiladi?", ["Iqlim", "Ob-havo", "Namlik", "Briz"], ["Ob-havo har kuni o‘zgaradi.", "Ko‘p yillik holat — iqlim."], 91, "shu joyning iqlimi deyiladi"),
        num("Yerda nechta issiqlik mintaqasi bor?", "5", ["1 ta issiq, 2 ta mo‘tadil, 2 ta sovuq.", "1 + 2 + 2 = 5."], 92, "tropik, ikkita mo‘tadil va ikkita sovuq mintaqalardir", fig="p092-issiqlik-mintaqalari"),
        ch("O‘zbekiston iqlimi qanday?", ["Kontinental", "Dengiz iqlimi", "Sovuq qutb iqlimi"], ["O‘zbekiston okeandan uzoq.", "Qishi sovuq, yozi issiq — kontinental."], 92, "qishi sovuq va yozi juda issiq bo‘ladi", fig="farq"),
        ch("Ekvator atrofi nega eng issiq?", ["Quyoshdan eng ko‘p nur oladi", "Dengizdan uzoq", "U yerda tog‘ yo‘q"], ["Quyosh nuri u yerga tikroq tushadi.", "Shuning uchun issiqlik ko‘p."], 91, "Ekvatorga yaqin yerlar Quyoshdan eng ko‘p nur oladi", fig="p092-issiqlik-mintaqalari"),
        ch("Qaysi gap ob-havo haqida?", ["Bugun shamol kuchli esyapti", "Bu yerda qish har yili sovuq", "Cho‘lda yog‘in har yili kam"], ["Ob-havo — ayni paytdagi holat.", "«Bugun» so‘zi shuni ko‘rsatadi."], 91, "troposferaning biror joydagi ayni paytdagi"),
        ch("Dengiz iqlimiga nima xos?", ["Iliq qish, salqin yoz, ko‘p yog‘in", "Sovuq qish, issiq yoz, kam yog‘in", "Yil bo‘yi qor"], ["Dengiz qishda isitadi, yozda salqinlatadi.", "Nam havo yog‘in keltiradi."], 92, "dengizga yaqin joylar iqlimi dengiz iqlimi deyiladi", fig="farq"),
        ch("Ob-havo elementi bo‘lmaganini toping.", ["Tuproq rangi", "Harorat", "Havo bosimi", "Shamol"], ["Elementlar: harorat, namlik, shamol, bosim.", "Tuproq rangi bularga kirmaydi."], 90, "harorat, namlik, shamol va havo bosimidir"),
    ])
sys.exit(finish())
