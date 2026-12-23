import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8b/"
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
start("geo-uz-g8-p2", 5, "Qishloq xo‘jaligi, yengil va oziq-ovqat sanoati", "grade8/g8p2-ch05-qishloq-xojaligi.json", first=26)
asm = P("agrosanoat", 69, "36,396,434,556")
hissa = P("xojaliklar-hissasi", 70, "r1")
yer = P("yer-dinamikasi", 72, "60,399,450,556")
ekin = P("ekin-tarkibi", 74, "r1")
paxta = P("paxta-aloqalari", 74, "r2")
bug = P("bugdoy", 75, "262,43,434,164")
qorakol = P("qorakol", 76, "53,436,197,554")
chorva = P("chorvachilik", 77, "r1")
deh = P("dehqonchilik", 78, "r1")
sug = P("sugoriladigan", 79, "250,44,433,181")
yt = P("yengil-tarmoqlari", 80, "54,437,224,553")
yp = P("yengil-punktlari", 81, "r1")
toq = P("toqimachilik", 82, "54,43,185,291")
tj = P("toqimachilik-jarayoni", 83, "r1")
moy = P("yog-moy", 84, "100,391,405,557")
ozq = P("oziq-ovqat", 85, "r1")
shakl = P("sanoat-shakllari", 86, "r1")

lesson("Agrosanoat majmuasi",
    figures=[asm, hissa],
    cards=[
        card("Daladan do‘kongacha", "Mahsulotni yetishtirish, qayta ishlash va sotish — hammasi birga agrosanoat majmuasi.", 69, "Agrosanoat majmuas i (ASM)", fig="p069-agrosanoat", rule=True),
        card("Birinchi guruh", "Traktor, o‘g‘it, yem — dehqonga kerak narsalar.", 69, "ASMda birinchi guruhni", fig="p069-agrosanoat", rule=True),
        card("Ikkinchi guruh", "Dehqonchilik va chorvachilikning o‘zi.", 69, "qishloq xo‘jaligi ikkinchi", rule=True),
        card("Uchinchi guruh", "Yengil va oziq-ovqat sanoati: tolani mato, bug‘doyni non qiladi.", 69, "qayta ish laydigan tarmoqlar uchinchi", rule=True),
        card("Kim yetishtiradi?", "Dehqon xo‘jaliklari, fermerlar va yirik korxonalar. Sut, go‘sht, sabzavotning ko‘pi dehqonlardan.", 70, "Endilikda dehqon xo‘jaligi, fermer", fig="p070-xojaliklar-hissasi", rule=True),
    ],
    examples=[
        ex("Pomidor sharbati", "O‘g‘it zavodi, dala, sharbat zavodi. Har biri qaysi guruh?", ["O‘g‘it — birinchi.", "Dala — ikkinchi.", "Sharbat — uchinchi."], "1, 2, 3-guruh", 69, "Agrosanoat majmuas i (ASM)", fig="p069-agrosanoat"),
        ex("Necha marta oshdi?", "2000-yilda 100 kg kartoshka olingan bo‘lsa, 2017-yilda 4 marta ko‘p.", ["100 · 4 = 400."], "400 kg", 70, "lda 2000-yilga nisbatan"),
    ],
    qs=[
        ch("Traktor zavodi qaysi guruhda?", ["Birinchi", "Ikkinchi", "Uchinchi"], ["Dalaga texnika beradi.", "Birinchi."], 69, "ASMda birinchi guruhni", fig="p069-agrosanoat"),
        ch("Non zavodi qaysi guruhda?", ["Uchinchi", "Birinchi", "Ikkinchi"], ["Hosilni qayta ishlaydi.", "Uchinchi."], 69, "qayta ish laydigan tarmoqlar uchinchi"),
        ch("Go‘sht va sutning ko‘pini kim beradi?", ["Dehqon xo‘jaliklari", "Zavodlar", "Chet el korxonalari"], ["Diagrammada ko‘k rang.", "Dehqonlar."], 70, "Endilikda dehqon xo‘jaligi, fermer", fig="p070-xojaliklar-hissasi"),
        ch("Paxta yakkahokimligi nega yomon edi?", ["Oziq-ovqat chetdan kelardi", "Paxta o‘smasdi", "Suv ortib qolardi"], ["Hamma yer paxta edi.", "Non va go‘sht yetmasdi."], 70, "yakkahokimligining hukmronligi"),
        num("Tuxum 4,8 marta oshgan. Oldin 10 mln dona bo‘lsa, endi necha mln?", "48", ["10 · 4,8.", "48."], 70, "lda 2000-yilga nisbatan", unit="mln", variant=True),
    ])

lesson("Qishloq xo‘jaligi va yer",
    figures=[yer, sug],
    cards=[
        card("Asosiy vosita — yer", "Zavodda dastgoh, dalada yer ishlaydi. Yer yaxshi bo‘lsa, hosil ko‘p.", 71, "sitasi ham yer hisoblanadi", rule=True),
        card("Ish mavsumiy", "Bahorda ekiladi, kuzda yig‘iladi. Tabiat o‘zi vaqtni belgilaydi.", 71, "Shu bois, qishloq xo‘jaligida ko‘pgina", rule=True),
        card("Melioratsiya", "Yerni tekislash, sug‘orish, sho‘rini yuvish, daraxt ekish.", 71, "Melioratsiya – yerning holatini yaxshilash", fig="p079-sugoriladigan", rule=True),
        card("Yashil inqilob", "Serhosil nav, o‘g‘it va texnika hosilni keskin oshirdi.", 72, "Yashil inqilob", rule=True),
        card("Yer ham ko‘payadi, ham kamayadi", "Qo‘riq ochilsa — ko‘payadi. Uy qurilsa yoki sho‘r bossa — kamayadi.", 72, "yerlar kengayishi va ayni", fig="p072-yer-dinamikasi", rule=True),
    ],
    examples=[
        ex("Hosildorlik", "20 gektardan 1 000 sentner bug‘doy olindi. Bir gektardan-chi?", ["1 000 : 20 = 50."], "50 sentner", 72, "hosildorlikni oshirishga erishish"),
        ex("Yer hisobi", "Tumanda 10 000 ga ekin yeri. 300 ga ochildi, 500 gasiga uy qurildi.", ["10 000 + 300 = 10 300.", "10 300 − 500 = 9 800."], "9 800 ga — kamaydi", 72, "yerlar kengayishi va ayni", fig="p072-yer-dinamikasi"),
    ],
    qs=[
        ch("Sho‘r yuvish nima?", ["Melioratsiya", "Migratsiya", "Mexanizatsiya"], ["Yer holati yaxshilanadi.", "Melioratsiya."], 71, "Melioratsiya – yerning holatini yaxshilash"),
        ch("Dalada asosiy mehnat vositasi?", ["Yer", "Kompyuter", "Quvur"], ["Yersiz ekin yo‘q.", "Yer."], 71, "sitasi ham yer hisoblanadi"),
        num("40 gektardan 1 600 sentner hosil olindi. Bir gektardan necha sentner?", "40", ["1 600 : 40.", "40."], 72, "hosildorlikni oshirishga erishish", unit="s", variant=True),
        ch("Ekin yerini nima kamaytiradi?", ["Uy qurilishi va sho‘rlanish", "Sug‘orish", "Yaxshi urug‘"], ["Sxemada minus belgisi.", "Qurilish, sho‘r."], 72, "yerlar sho‘rlanishi, hatto", fig="p072-yer-dinamikasi"),
        ch("Bizga qaysi yo‘l to‘g‘ri?", ["Intensiv", "Ekstensiv", "Farqi yo‘q"], ["Yer va suv cheklangan.", "Intensiv."], 72, "yagona to‘g‘ri yo‘li"),
    ])

lesson("Dehqonchilik",
    figures=[ekin, paxta, bug, deh],
    cards=[
        card("Sug‘oriladigan yer — oltin", "Yerimizning 9 foizi sug‘oriladi. Hosilning 98 foizdan ko‘pi shu yerdan.", 73, "9,2 foizini tashkil etsa-da", rule=True),
        card("Vegetatsiya davri", "O‘rtacha harorat +5 °C dan yuqori kunlar. Shunda o‘simlik o‘sadi.", 73, "davri – sutkalik", rule=True),
        card("G‘alla ko‘paydi", "Oldin ekin yerining 20 foizi don edi, hozir yarmidan ko‘pi.", 74, "donli ekinlar maydonlari hissasi", figs=["p074-ekin-tarkibi", "p075-bugdoy"], rule=True),
        card("Paxta", "Asosiy texnik ekin. Tola, moy, kunjara beradi. O‘nlab tarmoqni bog‘laydi.", 73, "asosiy texnik ekin bo‘lgan paxta", fig="p074-paxta-aloqalari", rule=True),
        card("Almashlab ekish", "Paxtadan keyin beda ekilsa, yer dam oladi, sho‘ri kamayadi.", 73, "Paxta beda, makkajo‘xori va sholi", rule=True),
        card("Qayerda nima?", "Sholi — Xorazm. Anor — Quva va Dashnobod. Qovun — Xorazm, Buxoro, Jizzax. Mayiz — Samarqand.", 75, "anorlari, Andijon uzumi", fig="p078-dehqonchilik", rule=True),
    ],
    examples=[
        ex("Diagrammani o‘qing", "1970-yilda don 32,4 foiz, 2017-yilda 52,1 foiz. Farqi?", ["52,1 − 32,4 = 19,7."], "19,7 foizga ko‘paydi", 74, "donli ekinlar maydonlari hissasi", fig="p074-ekin-tarkibi"),
        ex("Nega erta pishadi?", "Mevalarimiz shimoldagidan 60 kun oldin pishadi. Bu nimaga foydali?", ["Shimolda hali meva yo‘q.", "Narxi baland bo‘ladi."], "Eksport qilish qulay", 75, "60–70 kun erta yetiladi"),
    ],
    qs=[
        ch("Hosilning deyarli hammasi qaysi yerdan?", ["Sug‘oriladigan", "Lalmi", "Cho‘l"], ["Suv — hosil.", "Sug‘oriladigan."], 73, "9,2 foizini tashkil etsa-da"),
        ch("Sholi eng ko‘p qayerda?", ["Xorazmda", "Navoiyda", "Tog‘da"], ["Suv ko‘p kerak.", "Amudaryo quyi oqimi."], 75, "Sholi Xorazm, Qora", fig="p078-dehqonchilik"),
        ch("Paxta qaysi guruh ekiniga kiradi?", ["Texnik ekin", "Don ekini", "Poliz ekini"], ["Sanoatga tola beradi.", "Texnik."], 73, "asosiy texnik ekin bo‘lgan paxta", fig="p074-paxta-aloqalari"),
        ch("Beda nega ekiladi?", ["Yerni yaxshilaydi", "Yerni sho‘rlaydi", "Suvni ko‘paytiradi"], ["Almashlab ekish.", "Tuproq boyiydi."], 73, "Paxta beda, makkajo‘xori va sholi"),
        ch("Anori bilan mashhur joy?", ["Quva", "Uchquduq", "Muborak"], ["Farg‘ona viloyati.", "Quva."], 75, "anorlari, Andijon uzumi"),
    ])

lesson("Chorvachilik",
    figures=[chorva, qorakol],
    cards=[
        card("Yerning uchdan ikki qismi", "Qishloq xo‘jaligi yerining 2/3 qismi yaylov. U chorvaga xizmat qiladi.", 76, "yerlarining 2/3 qismidan", fig="p077-chorvachilik", rule=True),
        card("Cho‘lda", "Qorako‘l qo‘yi va tuya. Ular quruq o‘tga chidaydi.", 76, "butazorlar qorako‘l", fig="p076-qorakol", rule=True),
        card("Tog‘da", "Go‘shtli qo‘y, echki, ot.", 76, "mintaqalarda qo‘y, mayin junli", fig="p077-chorvachilik", rule=True),
        card("Vohada", "Qoramol. Beda, kunjara bilan boqiladi. Shahar yaqinida parranda.", 76, "Chorvachilik paxtachilik bilan", rule=True),
        card("Pillachilik", "Ipak qurti tut bargi yeydi. Aprel–mayda boqiladi.", 77, "Ipak qurtining ozuqasi", rule=True),
        card("Baliqchilik", "Ko‘l, suv ombori va hovuzlarda baliq urchitiladi.", 77, "suv omborlarida baliq"),
    ],
    examples=[
        ex("Yil bo‘yi ko‘chish", "Cho‘l qo‘ylari yozda qayerda boqiladi?", ["Yozda cho‘l o‘ti quriydi.", "Tog‘ yaylovida o‘t bor."], "Tog‘ yaylovida", 79, "yozda esa tog‘ yaylovlariga"),
        ex("Yaylov hisobi", "Qishloq xo‘jaligi yeri 24 mln ga bo‘lsa, yaylov qancha?", ["24 : 3 · 2 = 16."], "16 mln ga", 76, "yerlarining 2/3 qismidan"),
    ],
    qs=[
        ch("Cho‘lda qaysi qo‘y boqiladi?", ["Qorako‘l", "Angor", "Merinos"], ["Terisi bilan mashhur.", "Qorako‘l."], 76, "butazorlar qorako‘l", fig="p076-qorakol"),
        ch("Ipak qurti nima yeydi?", ["Tut bargi", "G‘o‘za bargi", "Beda"], ["Faqat bitta daraxt.", "Tut."], 77, "Ipak qurtining ozuqasi"),
        ch("Pilla qaysi oyda boqiladi?", ["Aprel–may", "Avgust", "Dekabr"], ["Tut barg chiqargan payt.", "Bahor."], 77, "ipak qurti asosan aprel"),
        ch("Sut fermasi qayerga qulay?", ["Shahar yaqiniga", "Cho‘l o‘rtasiga", "Muzlikka"], ["Sut tez buziladi.", "Xaridor yaqin."], 79, "shaharlar tevaragida shahar atrofi"),
        num("Tumanda 90 ming ga qishloq xo‘jaligi yeri bor. 2/3 qismi yaylov. Necha ming ga?", "60", ["90 : 3 = 30.", "30 · 2 = 60."], 76, "yerlarining 2/3 qismidan", unit="ming ga", variant=True),
    ])

lesson("Qishloq xo‘jaligining hududiy turlari",
    figures=[deh, sug, chorva],
    cards=[
        card("Nega joyiga qarab?", "Suv, issiq, tuproq har joyda boshqa. Shuning uchun ekin ham boshqa.", 78, "sharoiti turli joyda turli", fig="p078-dehqonchilik", rule=True),
        card("G‘arbdan sharqqa", "Bizda mintaqalar tekislikdan tog‘ga qarab almashadi: cho‘l → adir → tog‘ → yaylov.", 79, "balki g‘arbdan sharqqa, ya‘ni", fig="p078-dehqonchilik", rule=True),
        card("Vohalar", "Farg‘ona, Mirzacho‘l, Qashqadaryo, Zarafshon, Xorazm: paxta, g‘alla, bog‘, uzum.", 79, "eng katta sug‘oriladigan yerlar Farg‘ona", fig="p079-sugoriladigan", rule=True),
        card("Cho‘l", "Qo‘ychilik va tuyachilik.", 79, "Cho‘llarda qo‘ychilik va tuya", fig="p077-chorvachilik", rule=True),
        card("Shahar atrofi", "Sabzavot, sut, tuxum, baliq. Shaharga har kuni yangi mahsulot kerak.", 79, "shaharlar tevaragida shahar atrofi", rule=True),
    ],
    examples=[
        ex("Qaysi tur?", "Xo‘jalik Toshkentdan 15 km da. Issiqxona, parranda, sut.", ["Shaharga yaqin.", "Tez buziladigan mahsulot."], "Shahar atrofi xo‘jaligi", 79, "shaharlar tevaragida shahar atrofi"),
        ex("Xaritadan toping", "Navoiy viloyatining ko‘p qismi sariq. Nima bilan shug‘ullanadi?", ["Sariq — cho‘l-yaylov.", "Cho‘lda qo‘y boqiladi."], "Qo‘ychilik", 79, "Cho‘llarda qo‘ychilik va tuya", fig="p078-dehqonchilik"),
    ],
    qs=[
        ch("Paxta qaysi yerda o‘sadi?", ["Faqat sug‘oriladigan", "Lalmi", "Tog‘ yaylovi"], ["Suv ko‘p kerak.", "Sug‘oriladigan."], 79, "Paxta faqat sug‘orish mumkin"),
        ch("Bizda mintaqalar qaysi tomonga almashadi?", ["G‘arbdan sharqqa", "Shimoldan janubga", "Almashmaydi"], ["Tekislikdan tog‘ga.", "G‘arbdan sharqqa."], 79, "balki g‘arbdan sharqqa, ya‘ni"),
        ch("Shahar atrofida nima yetishtiriladi?", ["Sabzavot va sut", "Faqat paxta", "Saksovul"], ["Yangi mahsulot kerak.", "Sabzavot, sut."], 79, "yangi oziq-ovqat mahsulotlari"),
        ch("Eng katta sug‘oriladigan yerlardan biri?", ["Farg‘ona vodiysi", "Ustyurt", "Qizilqum"], ["Suvi va kanallari ko‘p.", "Farg‘ona vodiysi."], 79, "eng katta sug‘oriladigan yerlar Farg‘ona", fig="p078-dehqonchilik"),
        ch("Xo‘jalik turini nima belgilaydi?", ["Tabiat va xaridor", "Faqat xohish", "Tuman nomi"], ["Suv, tuproq, shahar yaqinligi.", "Ikkalasi."], 78, "chunki aholining va sanoatning"),
    ])

lesson("Yengil sanoat",
    figures=[yt, tj, toq, yp],
    cards=[
        card("Nimadan iborat?", "Paxta tozalash, to‘qimachilik, trikotaj, ipak, charm, poyabzal.", 80, "Paxta tozalash, to‘qimachilik, trikotaj", fig="p080-yengil-tarmoqlari", rule=True),
        card("Paxtadan ko‘ylakkacha", "Paxta → tola → ip → mato → ko‘ylak.", 83, "Ip yigirish Gazlama Tayyor", fig="p083-toqimachilik-jarayoni", rule=True),
        card("Paxta zavodi dala yonida", "Chigit va chiqindini uzoqqa tashish foydasiz.", 80, "korxonalari paxtakor tuman", fig="p081-yengil-punktlari", rule=True),
        card("Pilla joyida chuviladi", "50 tonnalik vagonga atigi 4 tonna pilla sig‘adi. U juda yengil, joy egallaydi.", 81, "4 tonna pilla joylash", rule=True),
        card("To‘qimachilik", "Toshkent, Farg‘ona, Andijon, Buxoro. Ishchi va xaridor ko‘p joyda.", 82, "kent, Farg‘ona, Andijon va Buxoro", fig="p082-toqimachilik", rule=True),
        card("Hunarmandchilik", "G‘ijduvon, Rishton — kulolchilik. Xiva — gilam.", 81, "Xiva esa gilam to‘qish"),
    ],
    examples=[
        ex("Tola yoki ko‘ylak?", "1 kg tola 2 dollar, undan tikilgan ko‘ylaklar 20 dollar. Nimani sotgan foydali?", ["20 − 2 = 18 dollar farq.", "Qayta ishlasak, qiymat bizda qoladi."], "Tayyor ko‘ylakni", 83, "Ip yigirish Gazlama Tayyor", fig="p083-toqimachilik-jarayoni"),
        ex("Bo‘sh vagon", "50 tonnalik vagonga 4 tonna pilla yuklandi. Necha foiz to‘ldi?", ["4 : 50 = 0,08."], "8 foiz", 81, "4 tonna pilla joylash"),
    ],
    qs=[
        ch("Tolaning keyingi bosqichi?", ["Ip", "Ko‘ylak", "Chigit"], ["Tola yigiriladi.", "Ip."], 83, "Ip yigirish Gazlama Tayyor", fig="p083-toqimachilik-jarayoni"),
        ch("Paxta tozalash zavodi qayerga?", ["Paxta dalasi yoniga", "Tog‘ga", "Portga"], ["Xomashyo ko‘p, og‘ir.", "Dala yoniga."], 80, "korxonalari paxtakor tuman"),
        ch("Gilam to‘qish bilan mashhur shahar?", ["Xiva", "Olmaliq", "Angren"], ["Xorazmda.", "Xiva."], 81, "Xiva esa gilam to‘qish"),
        ch("Yengil sanoatga nima kirmaydi?", ["Neft qazish", "Poyabzal", "Trikotaj"], ["Neft — yoqilg‘i sanoati.", "Kirmaydi."], 80, "Paxta tozalash, to‘qimachilik, trikotaj", fig="p080-yengil-tarmoqlari"),
        num("50 tonnalik vagonga 4 tonna pilla sig‘adi. 20 tonna pillaga nechta vagon kerak?", "5", ["20 : 4.", "5."], 81, "4 tonna pilla joylash", unit="ta", variant=True),
    ])

lesson("Oziq-ovqat sanoati",
    figures=[ozq, moy],
    cards=[
        card("Vazifasi", "Bug‘doyni un, mevani sharbat, sutni pishloq qiladi.", 83, "mahsulotlarini qayta ishlash negi", rule=True),
        card("Xomashyo yonida", "Tez buziladigan narsa joyida ishlanadi: pomidor, meva, shakar.", 83, "Xomashyo tez buziluvchan", rule=True),
        card("Iste’molchi yonida", "Non va shirinlik shaharda yopiladi. Yangi bo‘lishi kerak.", 84, "Non zavodlari, makaron", fig="p085-oziq-ovqat", rule=True),
        card("O‘simlik moyi", "Asosan chigitdan. Zavodlar paxta tozalash zavodlariga yaqin.", 84, "ajratib olingan chigitdan", fig="p084-yog-moy", rule=True),
        card("Muzlatkich yordam berdi", "Endi go‘shtni uzoqqa ham olib boramiz. Shuning uchun go‘sht kombinati katta shaharda.", 84, "tezligi va maxsus muzlatkichlar", rule=True),
    ],
    examples=[
        ex("Qayerga quramiz?", "Non zavodi va konserva zavodi.", ["Non — xaridor yoniga.", "Konserva — dala yoniga."], "Non shaharga, konserva qishloqqa", 85, "aholining soni va joylashishi"),
        ex("Xaritani o‘qing", "Qaysi hududda oziq-ovqat sanoati eng rivojlangan?", ["Eng to‘q rangni topamiz.", "Toshkent atrofi."], "Toshkent va viloyati", 85, "68-rasm. Oziq-ovqat", fig="p085-oziq-ovqat"),
    ],
    qs=[
        ch("Konserva zavodi nega dala yonida?", ["Pomidor tez buziladi", "Shaharda odam yo‘q", "Dalada elektr yo‘q"], ["Uzoq yo‘lda eziladi.", "Joyida ishlanadi."], 83, "Xomashyo tez buziluvchan"),
        ch("O‘simlik moyimiz asosan nimadan?", ["Chigitdan", "Zaytundan", "Ko‘mirdan"], ["Paxta urug‘i.", "Chigit."], 84, "ajratib olingan chigitdan", fig="p084-yog-moy"),
        ch("Non zavodi qayerda bo‘ladi?", ["Har bir katta shaharda", "Faqat konda", "Faqat cho‘lda"], ["Non har kuni kerak.", "Shaharda."], 84, "Non zavodlari, makaron", fig="p085-oziq-ovqat"),
        ch("Go‘shtni uzoqqa tashishga nima yordam berdi?", ["Muzlatkichli mashina", "Ot-arava", "Quvur"], ["Sovuqda buzilmaydi.", "Muzlatkich."], 84, "tezligi va maxsus muzlatkichlar"),
        ch("Bug‘doyni yoki unni tashish qulay?", ["Bug‘doyni", "Unni", "Ikkalasini ham bo‘lmaydi"], ["Un namlanadi, to‘kiladi.", "Bug‘doy."], 84, "Bug‘doyni ta shish un"),
    ])

lesson("Sanoat tuguni, rayoni va erkin zonalar",
    figures=[shakl],
    cards=[
        card("Sanoat punkti", "Bir-ikki zavodi bor kichik joy.", 86, "sanoat punkti hisoblanadi", rule=True),
        card("Sanoat markazi", "Zavodi ko‘p shahar, lekin zavodlar bir-biriga bog‘lanmagan.", 86, "sanoat markazi deyiladi", rule=True),
        card("Sanoat tuguni", "Yonma-yon zavodlar bitta yo‘l, bitta suv, bitta energiyadan foydalanadi. Bu arzon.", 86, "sanoat tugunlari vujudga", fig="p086-sanoat-shakllari", rule=True),
        card("Sanoat rayoni", "Tugun va markazlar to‘plangan katta hudud. Masalan, Angren–Olmaliq, Toshkent–Chirchiq.", 86, "Angren–Olmaliq, Toshkent–Chirchiq", fig="p086-sanoat-shakllari", rule=True),
        card("Erkin iqtisodiy zona", "Soliq va boj yengil joy. Chet el sarmoyasi keladi. Navoiy, Angren, Jizzax.", 87, "alohida hu- quqiy tartiboti", rule=True),
    ],
    examples=[
        ex("Punktmi, tugunmi?", "Shaharchada bitta paxta zavodi bor.", ["Zavod bitta.", "Bog‘lanish yo‘q."], "Sanoat punkti", 86, "sanoat punkti hisoblanadi"),
        ex("Tejash", "4 zavod alohida yo‘l qursa, har biriga 10 mlrd. Birga bitta yo‘l 15 mlrd.", ["4 · 10 = 40.", "40 − 15 = 25."], "25 mlrd tejaladi", 86, "mablag‘larni tejashga", fig="p086-sanoat-shakllari"),
    ],
    qs=[
        ch("Tugunning asosiy belgisi?", ["Yo‘l va energiya umumiy", "Bitta zavod", "Zavod yo‘q"], ["Birgalikda foydalanadi.", "Umumiy."], 86, "energiya va suv manbalaridan birgalikda", fig="p086-sanoat-shakllari"),
        ch("Katta sanoat rayonimiz?", ["Angren–Olmaliq", "Mo‘ynoq", "Zomin"], ["Ko‘mir va mis.", "Angren–Olmaliq."], 86, "Angren–Olmaliq, Toshkent–Chirchiq"),
        ch("Erkin iqtisodiy zona nega tuziladi?", ["Sarmoya va texnologiya jalb qilishga", "Yerni bo‘sh saqlashga", "Dam olishga"], ["Imtiyoz beriladi.", "Sarmoya keladi."], 87, "va boshqaruv tajribasini jalb"),
        ch("Zavodlari ko‘p, ammo bog‘lanmagan shahar?", ["Sanoat markazi", "Sanoat tuguni", "Sanoat punkti"], ["Suv va energiya alohida.", "Markaz."], 86, "sanoat markazi deyiladi"),
        ch("Bitta zavodli shaharcha?", ["Sanoat punkti", "Sanoat rayoni", "Sanoat tuguni"], ["Eng kichik shakl.", "Punkt."], 86, "sanoat punkti hisoblanadi"),
    ])
sys.exit(finish())
