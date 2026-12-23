import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-7/"
start("geo-uz-g7-p1", 1, "Geografiya va xaritalar", "grade7/g7p1-ch01-xaritalar.json", first=1)

lesson("Geografiya nimani o‘rganadi?",
    figures=[pic(B + "p007-geografiya-daraxti.webp", 7, "r2|0,6,0,0", raw=True), pic(B + "p007-tabiat-manzaralari.webp", 7, "r1", raw=True)],
    cards=[
        card("Yer haqidagi fan", "«Geografiya» yunoncha «yerni tasvirlab yozaman» degani. U Yer yuzi tabiati, aholisi, xo‘jaligi va tabiatni asrashni o‘rganadi.", 6, "Yunoncha “ge” — Yer, “grafo” — yozaman"),
        card("Ikki katta tarmoq", "Tabiiy geografiya tabiatni, ijtimoiy-iqtisodiy geografiya odamlar va xo‘jalikni o‘rganadi. Har birining yana shoxlari bor.", 6, "unda bir qancha tarmoqlar shakllandi", fig="p007-geografiya-daraxti"),
        card("Geografiya «nega?» deb so‘raydi", "Nega cho‘lda yomg‘ir kam? Nega tog‘ tepasida yozda ham qor bor? Tabiiy geografiya sababini tushuntiradi.", [6, 7], ["biiy geografiya sayyoramiz tabiati xilma", "jazirama yozda ham qor erimay yotishini"], fig="p007-tabiat-manzaralari"),
        card("Bu yil nimani o‘rganamiz?", "Materiklar va okeanlar tabiatini: har birining o‘rni, relyefi, iqlimi, suvlari, hayoti va insonning ta’siri.", 7, "har bir materikning geografik o‘rni, relyefi"),
    ],
    examples=[
        ex("Qaysi tarmoq?", "Olim daryo suvini o‘lchayapti, ikkinchisi shahar aholisini sanayapti. Ular qaysi tarmoqda ishlaydi?", ["Daryo — tabiat: gidrologiya.", "Aholi — jamiyat: aholi geografiyasi."], "Gidrologiya va aholi geografiyasi", 6, "unda bir qancha tarmoqlar shakllandi", fig="p007-geografiya-daraxti"),
        ex("Geografik savol", "«Cho‘l» haqida geografik savol tuzing.", ["Geograf joy va sababni so‘raydi.", "Masalan: nega cho‘llar tropiklarda ko‘p?"], "Qayerda? Nega aynan shu yerda?", 6, "biiy geografiya sayyoramiz tabiati xilma"),
    ],
    qs=[
        ch("«Geografiya» so‘zi nimani anglatadi?", ["Yerni tasvirlab yozaman", "Yulduzlarni sanayman", "Tarixni aytaman"], ["«Ge» — Yer, «grafo» — yozaman.", "Yerni tasvirlab yozaman."], 6, "Yunoncha “ge” — Yer, “grafo” — yozaman"),
        ch("Iqlimshunoslik qaysi tarmoqqa kiradi?", ["Tabiiy geografiya", "Ijtimoiy-iqtisodiy geografiya", "Tarix fani"], ["Iqlim — tabiat hodisasi.", "Tabiiy geografiya."], 6, "unda bir qancha tarmoqlar shakllandi", fig="p007-geografiya-daraxti"),
        ch("Qaysi biri ijtimoiy-iqtisodiy geografiyaga kiradi?", ["Sanoat geografiyasi", "Geomorfologiya", "Biogeografiya"], ["Sanoat — odam faoliyati.", "Sanoat geografiyasi."], 6, "unda bir qancha tarmoqlar shakllandi", fig="p007-geografiya-daraxti"),
        ch("Geomorfologiya nimani o‘rganadi?", ["Relyefni", "Aholini", "Shaharlarni"], ["«Morfe» — shakl.", "Yer yuzasi shakllari — relyef."], 6, "unda bir qancha tarmoqlar shakllandi", fig="p007-geografiya-daraxti"),
        ch("Geografiyaning o‘rganish obyekti nima?", ["Geografik qobiq", "Faqat xaritalar", "Koinot"], ["Tirik va notirik tabiat birga joylashgan qobiq.", "Geografik qobiq."], 6, "Geografiyaning o‘rganish obyekti — geografik qobiq"),
        ch("Tabiat boyliklaridan foydalanishda geografiya nima beradi?", ["Tejab, asrab foydalanish yo‘lini", "Hammasini tez ishlatishni", "Hech narsa"], ["Tabiat kambag‘allashmasligi kerak.", "Asrab foydalanish yo‘lini."], 6, "uni avaylab-asrash uchun geografiya fanini"),
    ])

lesson("Xarita va uning turlari",
    figures=[pic(B + "p012-dunyo-xaritasi.webp", 12, "r3", raw=True), pic(B + "p013-balandlik-shkalasi.webp", 13, "r1", raw=True), pic(B + "p012-raqamli-xarita.webp", 12, "r2|0,0,0,-26", raw=True),
             table("tur", ["Xarita turi", "Nimani ko‘rsatadi", "Misol"], [["Tabiiy", "Tabiat", "Relyef, tuproq, iqlim xaritasi"], ["Siyosiy-ma’muriy", "Davlat va viloyatlar", "Dunyoning siyosiy xaritasi"], ["Ijtimoiy-iqtisodiy", "Zavod, ekin, yo‘l", "Sanoat xaritasi"]])],
    cards=[
        card("Globus va xarita", "Globus — Yerning kichraytirilgan modeli, shakllar to‘g‘ri. Xarita tekis qog‘ozda, shuning uchun unda xatolik bo‘ladi: qutbga yaqin joylar kattaroq chiqadi.", 11, "asosiy xatoliklar ikki xil bo‘ladi: maydon xatoligi", fig="p012-dunyo-xaritasi"),
        card("Uch tur", "Xaritalar tabiiy, siyosiy-ma’muriy va ijtimoiy-iqtisodiy bo‘ladi. Bitta mavzuga bag‘ishlangani mavzuli xarita deyiladi.", 11, "Geografik xaritalarni shartli ravishda 3 turga", fig="tur"),
        card("Ranglar tili", "Yashil — 200 m gacha, sariq — 200–500 m, jigarrang — undan baland. Moviy qancha to‘q bo‘lsa, suv shuncha chuqur. Bu — balandliklar shkalasi.", 13, "Bunday belgilar balandliklar shkalasi deb ataladi", fig="p013-balandlik-shkalasi"),
        card("Raqamli xarita", "Telefondagi xarita doim yangilanib turadi — bu uning afzalligi.", 12, "tasvirlanayotgan ma‘lumotlar doimo yangilab", fig="p012-raqamli-xarita"),
        card("Yozuvsiz xarita", "Unda faqat konturlar bor. Amaliy ishlarda o‘zingiz to‘ldirasiz.", 13, "Yozuvsiz xaritalar ham mavjud bo‘lib"),
    ],
    examples=[
        ex("Rangdan balandlik", "Xaritada joy sariq rangda. Balandligi qancha bo‘lishi mumkin?", ["Shkaladan sariqni topamiz.", "Sariq: 200–500 m."], "200–500 m", 13, "200 dan 500 metrgacha baland bo‘lgan qirlar sariq", fig="p013-balandlik-shkalasi"),
        ex("Grenlandiya aldaydi", "Xaritada Grenlandiya Avstraliyadek ko‘rinadi, aslida 3,5 marta kichik. Nega?", ["Dumaloq Yer tekis qog‘ozga yoyilgan.", "Qutbga yaqin joy cho‘zilib ketadi."], "Xaritaning maydon xatoligi", 11, "larga yaqin orollar, dengizlar aslidan kattaroq"),
    ],
    qs=[
        ch("Qaysi modelda materiklar shakli eng to‘g‘ri?", ["Globusda", "Dunyo xaritasida", "Yozuvsiz xaritada"], ["Yer dumaloq.", "Globus ham dumaloq."], 11, "Globusda materiklar, okeanlar, orol"),
        ch("Pasttekislik xaritada qaysi rangda?", ["Yashil", "Sariq", "Jigarrang", "Moviy"], ["0–200 m.", "Yashil."], 13, "gacha bo‘lgan pasttekisliklar yashil rangga", fig="p013-balandlik-shkalasi"),
        ch("Davlat chegaralari qaysi xaritada?", ["Siyosiy-ma’muriy", "Tuproq", "Iqlim"], ["Davlat — siyosiy birlik.", "Siyosiy-ma’muriy."], 12, "Siyosiy-ma‘muriy xaritalarda dunyodagi", fig="tur"),
        ch("Iqlim xaritasi qaysi turga kiradi?", ["Tabiiy", "Siyosiy", "Ijtimoiy-iqtisodiy"], ["Iqlim — tabiat hodisasi.", "Tabiiy, mavzuli xarita."], 12, "Iqlim xaritalarida Yer yuzining qayerida", fig="tur"),
        ch("Xaritada shamol va oqim nima bilan ko‘rsatiladi?", ["Strelka bilan", "Nuqta bilan", "Yashil rang bilan"], ["Ular harakatlanadi, yo‘nalishi bor.", "Strelka."], 13, "shamol yo‘nalishi strelkalar yordamida"),
        ch("Raqamli xaritaning afzalligi nima?", ["Doim yangilanadi", "Og‘ir", "Rangsiz"], ["Yangi yo‘l qurilsa, tez qo‘shiladi.", "Yangilanadi."], 12, "tasvirlanayotgan ma‘lumotlar doimo yangilab", fig="p012-raqamli-xarita"),
    ])

lesson("Geografik koordinatalar",
    figures=[pic(B + "p014-daraja-tori.webp", 14, "r1+r2+r3|0,0,0,-12", raw=True), pic(B + "p014-kenglik.webp", 14, "r4", raw=True), pic(B + "p015-uzunlik.webp", 15, "r1", raw=True), pic(B + "p015-gps.webp", 15, "r2+r3", raw=True)],
    cards=[
        card("Daraja to‘ri", "Shaxmatda har katak harf va raqam bilan topiladi. Yerda ham shunday: parallel va meridianlar to‘r hosil qiladi.", 14, "katakchalar daraja (gradus) to‘ri deyiladi", fig="p014-daraja-tori"),
        card("Kenglik", "Ekvatordan qancha uzoqlik. Ekvator 0°, qutblar 90°. Ekvatordan yuqorisi — shimoliy kenglik, pasti — janubiy kenglik.", 14, "Ekvator chizig‘i 0° kenglik deb qabul qilingan", fig="p014-kenglik"),
        card("Uzunlik", "Bosh meridiandan qancha uzoqlik. Bosh meridian London yaqinidagi Grinvichdan o‘tadi. Sharqqa va g‘arbga 180° gacha sanaladi.", 14, "Geografik uzunlik 0° dan 180° gacha hisoblanadi", fig="p015-uzunlik"),
        card("Koordinata", "Kenglik va uzunlik birga koordinata bo‘ladi. Toshkent: 41° shimoliy kenglik, 69° sharqiy uzunlik.", 15, "Toshkentning geografik koordinatasi 41° shimoliy", rule=True),
        card("GPS", "Telefon koordinatani sun’iy yo‘ldoshlar yordamida topadi.", 15, "GPS navigatorlar yordamida ham aniqlanmoqda", fig="p015-gps"),
    ],
    examples=[
        ex("Yarimsharni topamiz", "Joy: 34° janubiy kenglik, 151° sharqiy uzunlik. U qaysi yarimsharlarda?", ["Janubiy kenglik — Janubiy yarimshar.", "Sharqiy uzunlik — Sharqiy yarimshar.", "Bu — Sidney."], "Janubiy va Sharqiy", 14, "Ekvatordan janubda joylashgan nuqtalar"),
        ex("Kengliklar farqi", "Toshkent 41° sh.k., Qohira 30° sh.k. Farq necha gradus? Necha km?", ["41 − 30 = 11°.", "Meridianda 1° ≈ 111 km: 11 × 111 = 1221 km."], "11°, taxminan 1220 km", 14, "41° parallelda, Qohira shahri 30°"),
    ],
    qs=[
        ch("Ekvatorning kengligi necha gradus?", ["0°", "90°", "180°"], ["Kenglik ekvatordan sanaladi.", "0°."], 14, "Ekvator chizig‘i 0° kenglik deb qabul qilingan"),
        ch("Bosh meridian qayerdan o‘tadi?", ["Grinvichdan", "Toshkentdan", "Qohiradan"], ["London yaqinidagi rasadxona.", "Grinvich."], 14, "London shahri yaqinidagi Grinvich"),
        ch("Toshkent qaysi yarimsharlarda?", ["Shimoliy va Sharqiy", "Shimoliy va G‘arbiy", "Janubiy va Sharqiy"], ["41° shimoliy, 69° sharqiy.", "Shimoliy va Sharqiy."], 15, "Toshkentning geografik koordinatasi 41° shimoliy"),
        num("Nuqta 25° shimoliy kenglikda, ikkinchisi 15° janubiy kenglikda. Orasi necha gradus?", "40", ["Ekvatorning ikki tomonida — qo‘shamiz.", "25 + 15 = 40."], 14, "Ekvatordan janubda joylashgan nuqtalar", unit="°", variant=True),
        ch("Uzunlik eng ko‘pi bilan necha gradus bo‘ladi?", ["180°", "90°", "360°"], ["Sharqqa 180, g‘arbga 180.", "180°."], 14, "Geografik uzunlik 0° dan 180° gacha hisoblanadi", fig="p015-uzunlik"),
        ch("Bir parallelda yotgan joylarning nimasi bir xil?", ["Kengligi", "Uzunligi", "Balandligi"], ["Parallel ekvatorga parallel.", "Ekvatordan uzoqligi teng — kengligi bir xil."], 14, "parallel chiziqlar geografik kenglikni bildiradi", fig="p014-kenglik"),
        num("Meridian bo‘ylab 1° taxminan 111 km. 5° necha km?", "555", ["5 × 111.", "555 km."], 14, "berilgan nuqtagacha bo‘lgan meridian", unit="km", variant=True),
    ])

lesson("Masshtab",
    figures=[table("masshtab", ["Turi", "Ko‘rinishi"], [["Sonli", "1 : 10 000 000"], ["Nomli", "1 cm da 100 km"], ["Chiziqli", "Bo‘laklarga bo‘lingan chiziq"]]), pic(B + "p016-sirkul.webp", 16, "r1", raw=True), pic(B + "p017-masshtab-ozgarishi.webp", 17, "r1+r2+r3|0,0,0,-14", raw=True)],
    cards=[
        card("Masshtab nima?", "Masofa xaritada necha marta kichraytirilganini ko‘rsatadi. 1 : 10 000 — xaritadagi 1 cm joyda 10 000 cm, ya’ni 100 m.", 16, "masofalar uzunligiga nisbati masshtab", rule=True),
        card("Uch ko‘rinish", "Sonli, nomli va chiziqli masshtab bir narsani uch xil aytadi.", 16, "sonli masshtab, nomli masshtab va chiziqli masshtab", fig="masshtab"),
        card("Sonlidan nomliga", "Kilometrga o‘tkazish uchun 100 000 ga bo‘lamiz, chunki 1 km = 100 000 cm. 1 : 22 000 000 → 1 cm da 220 km.", 16, "1 cm da 220 kilometr bo‘ladi", rule=True),
        card("Sirkul bilan o‘lchash", "Sirkulning uchlarini ikki nuqtaga qo‘yamiz, keyin chiziqli masshtabga olib boramiz.", 16, "sirkulning ikki uchi xaritadagi", fig="p016-sirkul"),
        card("Katta va kichik masshtab", "1 : 10 000 xaritada uylar ko‘rinadi, 1 : 50 000 da ko‘proq joy, lekin tafsilot kam.", 17, "Masshtab 1 : 10 000 Masshtab 1 : 25 000", fig="p017-masshtab-ozgarishi"),
    ],
    examples=[
        ex("Haqiqiy masofa", "Masshtab 1 : 11 000 000. Buxoro va Nukus orasi xaritada 3 cm. Haqiqatda necha km?", ["1 cm da 110 km.", "3 × 110 = 330."], "330 km", 17, "Masshtabi 1:11 000 000 bo‘lgan xaritada"),
        ex("Masshtabni topamiz", "900 km masofa xaritada 5 cm. Masshtab qanday?", ["900 : 5 = 180 — 1 cm da 180 km.", "180 km = 18 000 000 cm."], "1 : 18 000 000", 17, "900 km li masofa xaritada 5 cm"),
    ],
    qs=[
        num("Masshtab 1 : 500 000. 1 cm da necha km?", "5", ["100 000 ga bo‘lamiz.", "500 000 : 100 000 = 5."], 16, "1 cm da 220 kilometr bo‘ladi", unit="km", variant=True),
        num("Masshtab 1 : 1 000 000. Xaritada 7 cm. Haqiqatda necha km?", "70", ["1 cm da 10 km.", "7 × 10 = 70."], 16, "1 cm da 220 kilometr bo‘ladi", unit="km", variant=True),
        ch("«1 cm da 100 m» — bu qaysi masshtab?", ["Nomli", "Sonli", "Chiziqli"], ["O‘lchov birligi so‘z bilan yozilgan.", "Nomli."], 16, "Agar masshtab 1 santimetrda 100 metr", fig="masshtab"),
        ch("«1 cm da 25 km» sonli masshtabda qanday yoziladi?", ["1 : 2 500 000", "1 : 25 000", "1 : 250 000"], ["1 km = 100 000 cm.", "25 × 100 000 = 2 500 000."], 16, "sonli masshtab deb ataladi"),
        ch("Qaysi xaritada tafsilot ko‘proq?", ["1 : 10 000", "1 : 50 000", "1 : 1 000 000"], ["Qancha kam kichraytirilsa, shuncha batafsil.", "1 : 10 000."], 17, "Masshtab 1 : 10 000 Masshtab 1 : 25 000", fig="p017-masshtab-ozgarishi"),
        num("Uygacha 600 m. Planda 6 cm qilib chizildi. Masofa necha marta kichraytirilgan?", "10000", ["600 m = 60 000 cm.", "60 000 : 6 = 10 000."], 16, "masofani 10 000 marta qisqartirdingiz", variant=True),
    ])

lesson("Yerni kim kashf etgan?",
    figures=[pic(B + "p008-eratosfen-xaritasi.webp", 8, "r1", raw=True), pic(B + "p008-ptolemey-xaritasi.webp", 8, "r2", raw=True), pic(B + "p008-xorazmiy-xaritasi.webp", 8, "r4", raw=True), pic(B + "p009-beruniy-xaritasi.webp", 9, "r1|0,0,0,-12", raw=True), pic(B + "p009-nosir-xisrav.webp", 9, "r3", raw=True), pic(B + "p010-toshkent-globusi.webp", 10, "r2|0,0,0,-14", raw=True), pic(B + "p012-dunyo-xaritasi.webp", 12, "r3", raw=True)],
    cards=[
        card("Birinchi xaritalar", "Miloddan avvalgi III asrda Eratosfen Yer kattaligini hisoblagan va xarita tuzgan. II asrda Ptolemey yanada to‘liqroq xarita chizgan.", 8, "Bu xaritaga nisbatan ancha mukammalroq xaritani", figs=["p008-eratosfen-xaritasi", "p008-ptolemey-xaritasi"]),
        card("Bobolarimiz", "Al-Xorazmiy «Yerning tasviri» kitobini yozgan. Beruniy globus yasagan va narigi yarimsharda ham quruqlik borligini aytgan.", 8, "Yer sharining narigi tomonida ham quruqlik", figs=["p008-xorazmiy-xaritasi", "p009-beruniy-xaritasi"]),
        card("Nosir Xisrav", "Yetti yilda 15 ming km dan ortiq yo‘l yurib, Janubi-g‘arbiy Osiyo va Misrni o‘rgangan.", 9, "15 ming kilometrdan ortiq yo‘lni bosib", fig="p009-nosir-xisrav"),
        card("Buyuk kashfiyotlar", "1492 — Kolumb Amerikaga, 1498 — Vasko da Gama Hindistonga yetdi. 1519–1522 — Magellan ekspeditsiyasi dunyoni aylandi va Yer sharsimonligini isbotladi.", 9, "kemalarda dunyoni g‘arbdan sharqqa aylanib", fig="p012-dunyo-xaritasi"),
        card("O‘zbek Magellani", "Hamidulla Hasanov ko‘p materiklarga borgan, ekvatorni ikki marta kesib o‘tgan. 1984-yilda uning rahbarligida ulkan Toshkent globusi yasalgan.", 10, "Hasanov O‘zbek Magellani nomini olgan", fig="p010-toshkent-globusi"),
    ],
    examples=[
        ex("Magellan nimani isbotladi?", "Kemalar doim g‘arbga suzib, yana Ispaniyaga qaytdi. Bundan qanday xulosa chiqadi?", ["Tekis yerda bunday bo‘lmaydi.", "Demak, Yer dumaloq."], "Yer sharsimon", 9, "Natijada Yerning sharsimonligi isbotlandi", fig="p012-dunyo-xaritasi"),
        ex("Amerika nomi", "Amerikaga Kolumb birinchi yetgan. Nega u Vespuchchi nomi bilan atalgan?", ["Kolumb uni Hindiston deb o‘ylagan.", "Vespuchchi yangi yer ekanini tushungan."], "Yangi qit’a ekanini Vespuchchi aytgan", 9, "o‘rgangan Amerigo Vespuchchi nomi berilgan"),
    ],
    qs=[
        ch("Dunyo bo‘ylab birinchi sayohatni kim boshlagan?", ["Magellan", "Kolumb", "Kuk", "Vasko da Gama"], ["1519–1522-yillar.", "Magellan ekspeditsiyasi."], 9, "yillarda Fernan Magellan boshchiligidagi"),
        ch("Shimoliy yarimshar globusini kim yasagan?", ["Beruniy", "Al-Xorazmiy", "Bobur"], ["U «Hindiston» asari muallifi.", "Beruniy."], 8, "Shimoliy yarimshar globusini yasagan"),
        ch("«O‘zbek Magellani» kim?", ["Hamidulla Hasanov", "Mahmud Koshg‘ariy", "Nosir Xisrav"], ["U ekvatorni ikki marta kesib o‘tgan.", "Hamidulla Hasanov."], 10, "Hasanov O‘zbek Magellani nomini olgan"),
        ch("Hindistonga dengiz yo‘lini 1498-yilda kim topgan?", ["Vasko da Gama", "Yanszon", "Kolumb"], ["U Afrikani aylanib o‘tgan.", "Vasko da Gama."], 9, "kemalarda Afrikani aylanib, Hindistonga"),
        ch("Yer kattaligini birinchilardan bo‘lib kim hisoblagan?", ["Eratosfen", "Ptolemey", "Magellan"], ["Miloddan avvalgi III asr.", "Eratosfen."], 8, "Eratosfen Yerning kattaligini ancha aniq"),
        ch("Hozir geograflar nimadan foydalanadi?", ["Kosmik surat va raqamli xaritadan", "Faqat yelkanli kemadan", "Faqat globusdan"], ["Texnika rivojlandi.", "Sun’iy yo‘ldosh suratlari va raqamli xaritalar."], 10, "kosmik suratlardan, raqamli xaritalar"),
    ])
sys.exit(finish())
