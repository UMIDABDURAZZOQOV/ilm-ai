import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
import photos8
B = "geografiya-8/"
start("geo-uz-g8-p1", 6, "Tekislik okruglari va Orol", "grade8/g8p1-ch06-tekislik-okruglari.json", first=60)
F = photos8.cut(pic)
def M(page, name): return ours(B + f"p{page}-{name}-xaritasi.webp")
zar, qizil = M(128, "zarafshon"), M(154, "qizilqum")
amu, ust = F["amudaryo-xaritasi"], F["ustyurt-xaritasi"]
okrug = pic(B + "p106-tabiiy-okruglar.webp", 106, "r1", raw=True)
sath = pic(B + "p052-orol-sathi.webp", 52, "r1", raw=True)
kiyik = pic(B + "p065-kiyiklar.webp", 65, "r1", raw=True)
saks = pic(B + "p061-saksovul.webp", 61, "r1", raw=True)

lesson("Quyi Zarafshon: Buxoro va Qorako‘l vohalari",
    figures=[zar, okrug],
    cards=[
        card("Qayerda?", "Zarafshonning quyi qismida. Ikki voha: Buxoro va Qorako‘l. Atrofi qum.", 146, "ichiga Buxoro va Qorako‘l vo- halarini", fig="p128-zarafshon-xaritasi", rule=True),
        card("Yo‘lakdan keyin kengayadi", "Tor Xazar yo‘lagidan chiqqach, vodiy yoyilib vohaga aylanadi.", 148, "kengayib, pasayib, Buxoro va Qorako‘l", fig="p128-zarafshon-xaritasi", rule=True),
        card("Daryo o‘zgargan", "Qadimda Zarafshonga Qashqadaryo va Sangzor quyilgan. Ular ajralgach, suv kamaydi va Amudaryoga yetmay qoldi.", 147, "Zarafshonga quyilmay qo‘yishi", rule=True),
        card("Zilzila", "Tinch joy deb o‘ylashgan. Ammo Gazlida 1976-yili 9 balli zilzila bo‘ldi.", 147, "Gazlida 1976- va 1987- yillari", rule=True),
        card("Gaz yurti", "Gazli, Jarqoq, Qorovulbozor — gaz va neft konlari.", 147, "muhim konlari Gazli, Jarqoq", fig="p128-zarafshon-xaritasi", rule=True),
    ],
    examples=[
        ex("Vohalarni solishtiring", "Buxoro 102 × 60 km, Qorako‘l 100 × 50 km. Taxminiy maydonlari?", ["102 · 60 ≈ 6 100 km².", "100 · 50 = 5 000 km²."], "Buxoro vohasi kattaroq", 148, "Buxoro vohasining uzunligi 102 km"),
        ex("Nega sho‘r?", "Qorako‘lda sho‘rxok Buxoronikidan ko‘p. Nega?", ["U pastroq: 180–200 m.", "Suv va tuz past joyga yig‘iladi."], "Past joy, suvi chiqib ketmaydi", 148, "vohasi Buxoro vohasidan sho‘rxoklar"),
    ],
    qs=[
        ch("Bu okrugda qaysi ikki voha bor?", ["Buxoro va Qorako‘l", "Xiva va Nukus", "Qarshi va Kitob"], ["Zarafshonning quyi qismi.", "Buxoro va Qorako‘l."], 146, "ichiga Buxoro va Qorako‘l vo- halarini", fig="p128-zarafshon-xaritasi"),
        ch("Zarafshon suvi nega kamaydi?", ["Irmoqlari ajralib ketdi", "Tog‘ pasaydi", "Orol quridi"], ["Qashqadaryo va Sangzor.", "Endi quyilmaydi."], 147, "Zarafshonga quyilmay qo‘yishi"),
        ch("Gazli nimasi bilan mashhur?", ["Gaz koni", "Oltin koni", "Ko‘li"], ["Nomida ham bor.", "Gaz."], 147, "muhim konlari Gazli, Jarqoq"),
        ch("Okrug atrofida nima ko‘p?", ["Qumliklar", "Archazorlar", "Muzliklar"], ["Qizilqum va Sandiqli.", "Qumliklar."], 146, "janubi g‘arbdan Sandiqli", fig="p106-tabiiy-okruglar"),
        ch("Buxoro vohasi qayoqqa qiya?", ["Janubi g‘arbga", "Shimolga", "Sharqqa"], ["Qorako‘l tomonga.", "Janubi g‘arbga."], 148, "Buxoro vohasi janubi g‘arbga qarab"),
    ])

lesson("Quyi Zarafshon: issiq o‘lka va jayronlar",
    figures=[zar, kiyik],
    cards=[
        card("Eng issiq joylardan biri", "Iyulda +28…+29,6 °C. Sovuqsiz 204–214 kun.", 149, "zbekistonning eng issiq hudud- laridan", rule=True),
        card("Yozda yomg‘ir yo‘q", "Nam havo keladi, lekin juda issiq bo‘lgani uchun yog‘maydi.", 149, "lekin haroratning yuqoriligi tufayli", rule=True),
        card("Amu-Buxoro kanali", "Zarafshon suvi yetmay qoldi. 268 km kanal Amudaryodan suv olib keladi.", 150, "uzunligi 268 km bo‘lgan Amu-Buxoro", fig="p128-zarafshon-xaritasi", rule=True),
        card("Suv omborlari va ko‘llar", "To‘dako‘l va Quyimozor kanaldan to‘ladi. Sho‘rko‘l, Qoraqir esa dala zovuridan.", 150, "To‘dako‘l va Qu- yimozor suv omborlari", fig="p128-zarafshon-xaritasi"),
        card("«Jayron» ekomarkazi", "Yo‘qolib borayotgan jayronlar shu yerda ko‘paytiriladi.", 151, "Bu yerda xalqaro", fig="p065-kiyiklar", rule=True),
    ],
    examples=[
        ex("Kanal nega kerak bo‘ldi?", "Buxoroda daryo bor-ku. Nega yana kanal qazilgan?", ["Zarafshon suvini Samarqand va Navoiy ishlatib bo‘ladi.", "Buxoroga oz yetadi."], "Daryo suvi yetmaydi", 149, "vohasiga suvi to‘la yetib kelmaydi", fig="p128-zarafshon-xaritasi"),
        ex("Yog‘in fasllari", "Bahorda 46, qishda 40, yozda 3 foiz. Kuzda necha foiz?", ["100 − 46 − 40 − 3 = 11."], "Taxminan 11 foiz", 149, "44—48 foizi bahorga"),
    ],
    qs=[
        ch("Amu-Buxoro kanali suvni qayerdan oladi?", ["Amudaryodan", "Sirdaryodan", "Oroldan"], ["Nomiga qarang.", "Amudaryo."], 150, "Amu-Buxoro kanalidan keladigan suvdan"),
        ch("Buxorodagi ekomarkazda qaysi hayvon ko‘paytiriladi?", ["Jayron", "Qor barsi", "Ayiq"], ["U cho‘l kiyigi.", "Jayron."], 151, "kirgan jayronlar muhofaza", fig="p065-kiyiklar"),
        ch("Yozda nega yomg‘ir yog‘maydi?", ["Havo juda issiq", "Shamol yo‘q", "Dengiz yaqin"], ["Bulut paydo bo‘lmaydi.", "Issiq."], 149, "lekin haroratning yuqoriligi tufayli"),
        ch("To‘dako‘l nima?", ["Suv ombori", "Tog‘", "Gaz koni"], ["Kanal suvi bilan to‘ladi.", "Suv ombori."], 150, "To‘dako‘l va Qu- yimozor suv omborlari", fig="p128-zarafshon-xaritasi"),
        num("Amu-Buxoro 268 km, Qarshi kanali 200 km. Farqi necha km?", "68", ["268 − 200.", "68."], 150, "uzunligi 268 km bo‘lgan Amu-Buxoro", unit="km", variant=True),
    ])

lesson("Qizilqum: qum, tog‘ va oltin",
    figures=[qizil, F["tomditov"], F["mustahkam-qum"]],
    cards=[
        card("Qayerda?", "Amudaryo bilan Sirdaryo orasida. O‘zbekistonning eng katta tabiiy okrugi.", 152, "Amudaryo bilan Sirdaryo orasida joylashgan", fig="p154-qizilqum-xaritasi", rule=True),
        card("Qum shakllari", "Marza — uzun qum tepa, o‘simlik ushlab turadi. Barxan — ko‘chib yuradi. Taqir — qotgan gil.", 152, "marzalari, qum do‘nglari, barxanlar", fig="p158-mustahkam-qum", rule=True),
        card("Cho‘l ichida tog‘lar", "Tomditov 974 m, Quljuqtov 785 m, Bo‘kantov 764 m. Ular qadimgi tog‘ qoldig‘i.", 152, "Tomditov (974 m), Ovminzatov (695 m)", fig="p154-tomditov", rule=True),
        card("Bir paytlar orol bo‘lgan", "Qizilqumni dengiz bosgan. Tog‘lar suvdan orol bo‘lib chiqib turgan.", 153, "paleozoy qoldiq tog‘lari orol kabi", fig="p154-tomditov", rule=True),
        card("Boyliklari", "Oltin — Muruntov, uran — Uchquduq, gaz — Gazli.", 153, "Qizilqum okrugida oltin (Muruntov", fig="p154-qizilqum-xaritasi", rule=True),
    ],
    examples=[
        ex("Eng baland va eng past", "Tomditov 974 m, Mingbuloq −12 m. Farqi?", ["974 − (−12) = 986."], "986 m", 152, "sathidan 12 m past. Eng baland", fig="p154-tomditov"),
        ex("Barxanmi yoki marza?", "Qum ustida saksovul o‘sgan, tepa joyida turibdi. Bu nima?", ["O‘simlik ildizi qumni ushlaydi.", "Barxan esa ko‘chadi."], "Marza qum", 152, "langan. Barxanlar nisbatan kam"),
    ],
    qs=[
        ch("Ko‘chib yuradigan qum tepa nima deyiladi?", ["Barxan", "Taqir", "Marza"], ["Shamol uni suradi.", "Barxan."], 152, "marzalari, qum do‘nglari, barxanlar"),
        ch("Qizilqumdagi eng baland tog‘?", ["Tomditov", "Bo‘kantov", "Yetimtov"], ["974, 764, 511 m.", "Tomditov."], 152, "Tomditov (974 m), Ovminzatov (695 m)", fig="p154-tomditov"),
        ch("Uchquduqda nima qazib olinadi?", ["Uran", "Ko‘mir", "Tuz"], ["Atom elektr stansiyalar yoqilg‘isi.", "Uran."], 153, "Ko‘kpatas), uran (Uchquduq)"),
        ch("Taqir qanday paydo bo‘ladi?", ["Bahorgi suv qurib, gil qotadi", "Qum ko‘chadi", "Muz eriydi"], ["Bahorda ko‘lmak, yozda qattiq yer.", "Gil qotadi."], 152, "lib, yozda suvi qurib, taqirga"),
        ch("Qizilqum qaysi ikki daryo orasida?", ["Amudaryo va Sirdaryo", "Ili va Chu", "Zarafshon va Norin"], ["Xaritada ikkala chetida.", "Amudaryo va Sirdaryo."], 152, "Amudaryo bilan Sirdaryo orasida joylashgan", fig="p154-qizilqum-xaritasi"),
    ])

lesson("Qizilqum: iqlimi, o‘simlik va hayvonlari",
    figures=[F["qum-osimliklari"], F["chayon"], saks],
    cards=[
        card("Issiq va quruq", "Iyulda +30 °C, qum yuzi +80 °C gacha. Yiliga 75–100 mm yog‘in.", 153, "Lekin qumlar yuzasi", rule=True),
        card("Qishi izg‘irinli", "Shimol ochiq. Sovuq −31…−35 °C gacha tushadi.", 153, "izg‘irinli sovuqlar vujudga keladi", rule=True),
        card("Daryo yo‘q, yerosti suvi bor", "Faqat chetidan Amudaryo o‘tadi. Chuqurda esa chuchuk suv ko‘p.", 156, "Aksincha, yerosti suvlari zaxirasi ko‘p", rule=True),
        card("600 dan ortiq o‘simlik", "Bahorda lola va boychechak. Yozda saksovul, juzg‘un, qandim qoladi.", 156, "Qizilqumda 600 dan ortiq", fig="p154-qum-osimliklari", rule=True),
        card("Hayvonlari", "Jayron, qo‘shoyoq, echkemar, chayon. Ko‘pi kechasi chiqadi.", 156, "sharotlardan chayon, qoraqurt", fig="p155-chayon"),
        card("Qizilqum qo‘riqxonasi", "Amudaryo bo‘yidagi to‘qayni va xongulni asraydi.", 156, "qilish uchun Qizilqum qo‘riqxonasi", rule=True),
    ],
    examples=[
        ex("Bug‘lanishni hisoblang", "Yog‘in 100 mm, bug‘lanish 1 500 mm. Necha marta ko‘p?", ["1 500 : 100 = 15."], "15 marta", 156, "lgan bug‘lanish 1000 —1500 mm"),
        ex("Lola nega tez guldaydi?", "Lola mart–aprelda ochiladi, iyunda yo‘q. Nega?", ["Bahorda nam bor.", "Yozda tuproq qurib qoladi."], "Bahor namidan foydalanadi", 156, "Yozning boshlanishi bilan ular sarg‘ayib", fig="p154-qum-osimliklari"),
    ],
    qs=[
        ch("Qizilqumda nega doimiy daryo yo‘q?", ["Yog‘in kam, bug‘lanish ko‘p", "Tog‘ yo‘q", "Suv muzlaydi"], ["75–100 mm yog‘in.", "Suv yetmaydi."], 156, "tufayli doimiy oquvchi suvlar yo‘q"),
        ch("Yozda ham o‘sadigan o‘simlik?", ["Saksovul", "Lola", "Boychechak"], ["Ildizi chuqur.", "Saksovul."], 156, "Okrugning mustahkamlangan qumliklarida juzg‘un", fig="p061-saksovul"),
        ch("Rasmdagi zaharli jonivor qaysi?", ["Chayon", "Qoraqurt", "Chigirtka"], ["Dumi nayzali, qisqichi bor.", "Chayon."], 156, "sharotlardan chayon, qoraqurt", fig="p155-chayon"),
        ch("Bahorgi qisqa umrli o‘tlar nima deyiladi?", ["Efemerlar", "Archazor", "To‘qay"], ["Lola, chuchmoma.", "Efemer."], 156, "bahorda o‘suvchi efemer"),
        ch("Qizilqum qo‘riqxonasi qayerda?", ["Amudaryo bo‘yida", "Tomditovda", "Mingbuloqda"], ["To‘qayni asraydi.", "Amudaryo bo‘yida."], 156, "daryo sohillarida to‘qay landshafti"),
    ])

lesson("Quyi Amudaryo: delta qanday paydo bo‘lgan?",
    figures=[amu],
    cards=[
        card("Qayerda?", "Xorazm va Qoraqalpog‘iston. Tuyamo‘yindan Orolgacha 400 km.", 157, "Tuyamo‘yin tangligidan boshlanib", fig="p158-amudaryo-xaritasi", rule=True),
        card("Delta nima?", "Daryo tekis yerda sekinlashadi, loyqasini tashlaydi va tarmoqlanadi.", 157, "daryo tarmoqlanib, ilonizi bo‘lib", fig="p158-amudaryo-xaritasi", rule=True),
        card("Ikki delta", "Qadimgisi — Xiva atrofida. Hozirgisi — Taxiatoshdan shimolda, eni 140–150 km.", 157, "Taxiatosh tangligidan shimoli g‘arbga", fig="p158-amudaryo-xaritasi", rule=True),
        card("Eski o‘zanlar", "Ko‘hnadaryo va Daryoliq. Amudaryo bir paytlar Sariqamishga oqqan.", 159, "daryo, Daryoliq, Davdan", rule=True),
        card("Sulton Uvays", "Tekislikdagi past tog‘. Unda marmar va temir bor.", 159, "Sulton Uvays tog‘ida marmar"),
    ],
    examples=[
        ex("Loyqa qayerga ketadi?", "Amudaryo tog‘da loyqa oladi. Nega deltada tashlaydi?", ["Tekislikda suv sekin oqadi.", "Sekin suv loyqani ko‘tara olmaydi."], "Suv sekinlashadi", 157, "Quyi Amudaryo yer yuzasi tekis"),
        ex("Kenglikni solishtiring", "Tuyamo‘yindan keyin 10 km, deltada 150 km. Necha marta keng?", ["150 : 10 = 15."], "15 marta", 157, "Delta bu qismda kengayadi", fig="p158-amudaryo-xaritasi"),
    ],
    qs=[
        ch("Delta nima?", ["Daryo quyilishidagi tarmoqli tekislik", "Tog‘ darasi", "Suv ombori"], ["Loyqadan paydo bo‘ladi.", "Tarmoqli tekislik."], 157, "daryo tarmoqlanib, ilonizi bo‘lib", fig="p158-amudaryo-xaritasi"),
        ch("Okrug janubda qayerdan boshlanadi?", ["Tuyamo‘yindan", "Termizdan", "Nukusdan"], ["Daryo toraygan joy.", "Tuyamo‘yin."], 157, "Tuyamo‘yin tangligidan boshlanib"),
        ch("Daryoliq va Ko‘hnadaryo nima?", ["Eski o‘zanlar", "Tog‘lar", "Shaharlar"], ["Amudaryo ulardan oqqan.", "Eski o‘zan."], 159, "daryo, Daryoliq, Davdan"),
        ch("Hozirgi delta qayerdan boshlanadi?", ["Taxiatoshdan", "Xivadan", "Buxorodan"], ["Shimoli g‘arbga qarab.", "Taxiatosh."], 157, "Taxiatosh tangligidan shimoli g‘arbga"),
        ch("Sulton Uvays nima?", ["Past tog‘", "Ko‘l", "Kanal"], ["Marmar bor.", "Tog‘."], 159, "Sulton Uvays tog‘ida marmar"),
    ])

lesson("Quyi Amudaryo: suvi, to‘qayi, qushlari",
    figures=[amu, F["qarqara"]],
    cards=[
        card("Yog‘ini eng kam", "Yiliga 80–100 mm. Bug‘lanish esa 20 marta ko‘p.", 159, "zbekistonda eng kam yog‘in", rule=True),
        card("Bitta daryo", "Amudaryo. 1961-yilgacha Orolga yiliga 31 km³ suv quygan.", 160, "Orolga yiliga 30,98 km", fig="p158-amudaryo-xaritasi", rule=True),
        card("Suv qayoqqa ketdi?", "Kanallar orqali dalaga. Toshsaqa, Shovot, Qizketgan.", 160, "Shovot, Toshsaqa, Qizketgan", rule=True),
        card("Zovur ko‘llari", "Daladan chiqqan sho‘r suv Sariqamish va Sudochyega oqadi.", 160, "Sudochye, Qorategin", fig="p158-amudaryo-xaritasi"),
        card("To‘qay", "Turang‘il, jiyda, qamish. Qirg‘ovul, to‘ng‘iz, qarqara, birqozon yashaydi.", 161, "qo‘g‘a, turang‘il, yovvoyi jiyda", fig="p158-qarqara", rule=True),
        card("Biosfera rezervati", "Buxoro bug‘usi (xongul) shu yerda asraladi.", 161, "Quyi Amudaryo davlat biosfera rezervati", rule=True),
    ],
    examples=[
        ex("Nega sho‘r bosadi?", "Yer tekis, yerosti suvi 1–2,5 m da. Nega dala sho‘rlanadi?", ["Suv oqib ketolmaydi.", "Yuzaga chiqib bug‘lanadi, tuz qoladi."], "Suv yuzada va turg‘un", 160, "suvi sho‘r bo‘lib, chuqurligi"),
        ex("Marta hisobi", "Yog‘in 100 mm, bug‘lanish 2 000 mm. Tekshiring.", ["2 000 : 100 = 20."], "20 marta", 159, "nisbatan 20 marta ko‘p"),
    ],
    qs=[
        ch("Eng kam yog‘in qaysi okrugda?", ["Quyi Amudaryoda", "Farg‘onada", "Chirchiq-Ohangaronda"], ["80–100 mm.", "Quyi Amudaryo."], 159, "zbekistonda eng kam yog‘in"),
        ch("Amudaryo suvi asosan nimaga ketadi?", ["Sug‘orishga", "Orolni to‘ldirishga", "Muzlikka"], ["Kanallar orqali.", "Dalaga."], 160, "Shovot, Toshsaqa, Qizketgan"),
        ch("Turang‘il qayerda o‘sadi?", ["To‘qayda", "Tog‘da", "Taqirda"], ["Daryo bo‘yida.", "To‘qayda."], 161, "qo‘g‘a, turang‘il, yovvoyi jiyda"),
        ch("Rezervatda qaysi hayvon asraladi?", ["Buxoro bug‘usi", "Qor barsi", "Menzbir sug‘uri"], ["Xongul ham deyiladi.", "Buxoro bug‘usi."], 161, "hayvon hamda qushlarni (Buxoro"),
        ch("Rasmdagi uzun oyoqli qush nega suv bo‘yida yashaydi?", ["Baliq tutib yeydi", "Qumda uya quradi", "Muzni yaxshi ko‘radi"], ["Uzun oyoq va tumshuq sayoz suvga mos.", "Baliq tutadi."], 161, "qo‘ton, jingalakdor birqozon", fig="p158-qarqara"),
        ch("Sariqamishga qanday suv oqadi?", ["Daladan chiqqan zovur suvi", "Muzlik suvi", "Dengiz suvi"], ["Zovurlar orqali.", "Zovur suvi."], 160, "Sariqamish ko‘liga oqizilmoqda", fig="p158-amudaryo-xaritasi"),
    ])

lesson("Ustyurt: tik jarli plato",
    figures=[ust, F["shorxok"]],
    cards=[
        card("Qayerda?", "Eng shimoli g‘arbda. Platoning bir qismi Qozog‘iston va Turkmanistonda.", 162, "Ustyurt platosining faqat janubi-sharqiy", fig="p163-ustyurt-xaritasi", rule=True),
        card("Chinklar", "Plato chetidagi tik jarlar. Orol bo‘yida 190 m gacha.", 162, "Chinklarning balandligi Orol", rule=True),
        card("Past-balandi", "Eng baland joyi Qorabovur, 292 m. Borsakelmas botig‘ining tubi 63 m.", 164, "Qorabovur balandligiga aylanadi", fig="p163-ustyurt-xaritasi", rule=True),
        card("Borsakelmas", "Tubi botqoq sho‘rxok. Nomi ham shundan: borgan qaytmasligi mumkin.", 164, "qoqlashgan sho‘rxoklardan iborat", fig="p163-shorxok"),
        card("Dengiz qoldirgan qatlam", "Ustida 3–4,5 km qalin ohaktosh, gil, mergel. Ichida gaz va neft bor.", 162, "3 — 4,5 km mezozoy", rule=True),
    ],
    examples=[
        ex("Balandlik farqi", "Qorabovur 292 m, Borsakelmas tubi 63 m. Farqi?", ["292 − 63 = 229."], "229 m", 164, "Qorabovur balandligiga aylanadi", fig="p163-ustyurt-xaritasi"),
        ex("Plato nima?", "Ustyurt atrofdan baland, lekin usti tekis. U tog‘mi?", ["Tog‘ning cho‘qqisi bor.", "Bu yerda usti tekis, cheti tik."], "Yo‘q, bu plato", 162, "denudatsion plato hisoblanib", fig="p163-ustyurt-xaritasi"),
    ],
    qs=[
        ch("Ustyurt nima?", ["Plato", "Vodiy", "Tog‘ tizmasi"], ["Usti tekis, cheti tik.", "Plato."], 162, "denudatsion plato hisoblanib", fig="p163-ustyurt-xaritasi"),
        ch("Ustyurtning tik chetlari nima deyiladi?", ["Chink", "Barxan", "Terrasa"], ["190 m gacha.", "Chink."], 162, "Chinklarning balandligi Orol"),
        ch("Ustyurtdagi eng baland joy?", ["Qorabovur", "Borsakelmas", "Asaka-Ovdon"], ["292 m.", "Qorabovur."], 164, "Qorabovur balandligiga aylanadi"),
        ch("Borsakelmas tubida nima bor?", ["Botqoq sho‘rxok", "Archazor", "Shahar"], ["Yurish xavfli.", "Sho‘rxok."], 164, "qoqlashgan sho‘rxoklardan iborat", fig="p163-shorxok"),
        ch("Ustyurtda qaysi boylik bor?", ["Gaz va neft", "Oltin", "Ko‘mir"], ["Qalin cho‘kindi ichida.", "Gaz va neft."], 164, "Ustyurtda neft va gaz"),
    ])

lesson("Ustyurt: sovuq qish va sayg‘oqlar",
    figures=[ust, F["yumron"], F["qandim"]],
    cards=[
        card("Qishi eng sovuq okrug", "Yanvarda −10…−11 °C, ba’zan −38 °C. Shimolda to‘siq yo‘q.", 164, "zbekistonning qishi eng sovuq hududidir", fig="p163-ustyurt-xaritasi", rule=True),
        card("Issiq kunlar qisqa", "Sovuqsiz atigi 153 kun. Mamlakatda eng qisqa.", 164, "153 kunni tashkil etadi", rule=True),
        card("Yozda ham yomg‘ir bor", "Yog‘inning 23 foizi yozda. Kaspiy yaqin, harorat pastroq.", 165, "yozda O‘zbekiston bo‘yicha eng ko‘p", rule=True),
        card("Daryosi yo‘q", "Bahorda ko‘lmaklar to‘ladi, yozda qurib sho‘rxok bo‘ladi.", 165, "rugida doimiy oqar suvlar", rule=True),
        card("O‘simligi", "Shuvoq, sho‘ra, saksovul. Tuprog‘ida chirindi 1 foizga ham yetmaydi.", 165, "asosan, shuvoq va sho‘ralardan", fig="p163-qandim"),
        card("Hayvonlari", "Yumronqoziq, sayg‘oq, Ustyurt qo‘yi. Sayg‘oqni asrash uchun buyurtmaxona bor.", 165, "Ustyurtda jayron, sayg‘oq", fig="p163-yumron", rule=True),
    ],
    examples=[
        ex("Kunlarni solishtiring", "Buxoroda sovuqsiz 210 kun, Ustyurtda 153. Farqi?", ["210 − 153 = 57."], "57 kun", 164, "153 kunni tashkil etadi"),
        ex("Paxta ekamizmi?", "Paxtaga taxminan 200 sovuqsiz kun kerak. Ustyurtda ekish mumkinmi?", ["Ustyurtda 153 kun.", "Ustiga daryo ham yo‘q."], "Yo‘q", 164, "153 kunni tashkil etadi", fig="p163-ustyurt-xaritasi"),
    ],
    qs=[
        ch("Ustyurt nega qishda eng sovuq?", ["Shimolda va ochiq", "Juda baland", "Muzligi bor"], ["Arktika havosi to‘siqsiz kiradi.", "Shimolda va ochiq."], 164, "zbekistonning qishi eng sovuq hududidir", fig="p163-ustyurt-xaritasi"),
        ch("Ustyurtda qaysi hayvon uchun buyurtmaxona ochilgan?", ["Sayg‘oq", "Ayiq", "To‘ng‘iz"], ["U dasht kiyigi.", "Sayg‘oq."], 165, "ketayotgan sayg‘oqlarni muhofaza"),
        ch("Ustyurtda daryo bormi?", ["Doimiy daryo yo‘q", "Amudaryo o‘tadi", "Uch daryo bor"], ["Faqat bahorgi ko‘lmaklar.", "Yo‘q."], 165, "rugida doimiy oqar suvlar"),
        ch("Rasmdagi hayvon qaysi?", ["Yumronqoziq", "Bo‘ri", "Sayg‘oq"], ["Kichik kemiruvchi, tik turadi.", "Yumronqoziq."], 165, "tulki, yumronqoziq", fig="p163-yumron"),
        num("Yog‘in: qish 17, bahor 34, yoz 23 foiz. Kuzda necha foiz?", "26", ["100 − 17 − 34 − 23.", "26."], 165, "17 foizi qishga, 34 foizi", unit="%"),
    ])

lesson("Orol: dengiz qanday qilib cho‘lga aylandi?",
    figures=[sath, amu, saks],
    cards=[
        card("Ilgari ulkan ko‘l edi", "Unga Amudaryo va Sirdaryo quygan. O‘rni yer cho‘kishidan paydo bo‘lgan.", 166, "Orol dengizining tubi tektonik", rule=True),
        card("1961-yildan keyin", "Yangi yerlar ochildi, suv dalaga ketdi. Daryolar Orolga yetmay qoldi.", 166, "Orolga kam suv quya boshladi", fig="p052-orol-sathi", rule=True),
        card("Orolqum", "50 ming km² dan ortiq dengiz tubi quridi. Bu yangi cho‘l — Orolqum.", 166, "cho‘li paydo bo‘ldi", fig="p158-amudaryo-xaritasi", rule=True),
        card("Tuz yomg‘iri", "Shamol tuz va changni uchiradi. U dalaga, hatto tog‘ muzliklariga ham tushadi.", 167, "yomg‘iri, ayniqsa, unga yaqin", rule=True),
        card("Iqlim ham o‘zgardi", "Mo‘ynoqda yanvar 1960-yili −4 °C edi, endi −8 °C. Yoz issiqroq.", 167, "Orol suv sathining pasayishi natijasida qish", rule=True),
        card("Nima qilinyapti?", "Quruq tubga saksovul ekilyapti. Ildizi qumni ushlab, changni kamaytiradi.", 167, "saksovul, juzg‘un va boshqa o‘simliklar", fig="p061-saksovul", rule=True),
    ],
    examples=[
        ex("Dengiz nega iqlimni yumshatadi?", "Orol kichraygach qish sovidi. Nega?", ["Suv issiqni yozda yig‘ib, qishda beradi.", "Suv kamaysa, bu yordam yo‘qoladi."], "Isitib turadigan suv qolmadi", 167, "Orol suv sathining pasayishi natijasida qish"),
        ex("Grafikni o‘qing", "Suv sathi qaysi yildan keyin tez pasaygan?", ["1961-yilgacha chiziq deyarli tekis.", "Keyin pastga tushadi."], "1961-yildan keyin", 166, "Orol havzasida 1961- yildan boshlab", fig="p052-orol-sathi"),
    ],
    qs=[
        ch("Orol qurishining asosiy sababi?", ["Daryo suvi sug‘orishga ketdi", "Zilzila bo‘ldi", "Vulqon otildi"], ["Amudaryo va Sirdaryo yetib bormadi.", "Sug‘orish."], 166, "Orolga kam suv quya boshladi", fig="p052-orol-sathi"),
        ch("Orol o‘rnidagi yangi cho‘l nomi?", ["Orolqum", "Qizilqum", "Qoraqum"], ["Orol + qum.", "Orolqum."], 166, "cho‘li paydo bo‘ldi"),
        ch("Tuz bo‘roni nimaga zarar qiladi?", ["Dala, muzlik va sog‘liqqa", "Faqat baliqqa", "Hech narsaga"], ["Shamol uzoqqa olib boradi.", "Ko‘p narsaga."], 167, "esa iqtisodiyotga, aholi salomatligiga"),
        ch("Orol tubiga nega saksovul ekiladi?", ["Qumni ushlaydi", "Meva beradi", "Suv chiqaradi"], ["Ildizi uzun.", "Qumni ushlaydi."], 167, "saksovul, juzg‘un va boshqa o‘simliklar", fig="p061-saksovul"),
        num("Mo‘ynoqda yanvar −4 dan −8 °C ga tushdi. Necha gradus sovigan?", "4", ["8 − 4.", "4."], 167, "yanvarning o‘rtacha harorati –4°C", unit="°C"),
        ch("Orolga qaysi daryolar quygan?", ["Amudaryo va Sirdaryo", "Ili va Chu", "Zarafshon va Norin"], ["O‘lkaning ikki yirik daryosi.", "Amudaryo va Sirdaryo."], 166, "daryo va Sirdaryo suvi bilan to‘lishi"),
    ])

lesson("Okruglarni solishtiramiz",
    figures=[okrug, ust, F["surxondaryo-xaritasi"], table("jadval-ikki-okrug", ["", "Ustyurt", "Surxondaryo"], [["O‘rni", "Shimoli g‘arb", "Eng janub"], ["Yer yuzasi", "Plato, 100–292 m", "Vodiy va tog‘, 4 643 m gacha"], ["Yanvar", "−10…−11 °C", "+2,8 °C"], ["Yog‘in", "100–120 mm", "133 dan 900 mm gacha"], ["Daryo", "Yo‘q", "Surxondaryo, Sherobod"], ["O‘simlik", "Shuvoq, sho‘ra", "Anor, archa, to‘qay"]])],
    cards=[
        card("Qanday solishtiriladi?", "Bir xil savollar beriladi: qayerda, yeri qanday, iqlimi, suvi, tirik tabiati.", 169, "Okruglarning geografik joylashuvidagi farqlar", rule=True),
        card("Ustyurt", "Ochiq plato. Sovuq, quruq, daryosiz.", 164, "zbekistonning qishi eng sovuq hududidir", fig="p163-ustyurt-xaritasi"),
        card("Surxondaryo", "Tog‘ panasidagi vodiy. Iliq, daryoli, mevali.", 143, "vodiysining iqlimi quruq subtropik", fig="p141-surxondaryo-xaritasi"),
        card("Farq sababi", "Biri shimolda va ochiq, ikkinchisi janubda va tog‘ panasida. Qolgan farqlar shundan.", 169, "geografik o‘rni bilan relyefning", fig="jadval-ikki-okrug", rule=True),
    ],
    examples=[
        ex("Yanvar farqi", "Ustyurtda −10, Surxondaryoda +2,8 °C. Farqi?", ["2,8 − (−10) = 12,8."], "12,8 °C", 169, "Okruglarning iqlimi nimalari bilan farq", fig="jadval-ikki-okrug"),
        ex("Qizilqum va Farg‘ona", "Ikkalasini relyef va suv bo‘yicha solishtiring.", ["Qizilqum — ochiq tekislik, doimiy daryosi yo‘q.", "Farg‘ona — tog‘ orasidagi vodiy, Sirdaryo o‘tadi."], "Tekis va quruq — vodiy va suvli", 169, "Farg‘ona tabiiy geografik okruglariga", fig="p106-tabiiy-okruglar"),
    ],
    qs=[
        ch("Qaysi okrugda qish iliqroq?", ["Surxondaryo", "Ustyurt", "Orol"], ["Eng janubdagisi.", "Surxondaryo."], 143, "Sherobod va Termizda +2,8°C", fig="jadval-ikki-okrug"),
        ch("Qaysi okrug plato?", ["Ustyurt", "Farg‘ona", "Surxondaryo"], ["Chinklar bilan o‘ralgan.", "Ustyurt."], 162, "denudatsion plato hisoblanib", fig="p163-ustyurt-xaritasi"),
        ch("O‘rta Zarafshon Quyi Zarafshondan nimasi bilan farq qiladi?", ["Ikki tomonini tog‘ o‘ragan", "Orolga yaqin", "Qum bosgan"], ["Quyisida tog‘ yo‘q.", "Tog‘ o‘ragan."], 148, "ikki tomondan tog‘lar o‘rab"),
        ch("Balandlik mintaqalari qayerda to‘liq ko‘rinadi?", ["Surxondaryoda", "Ustyurtda", "Qizilqumda"], ["Baland tog‘ kerak.", "Surxondaryo: 4643 m."], 142, "baland cho‘qqi — Hazrat Sulton", fig="p141-surxondaryo-xaritasi"),
        ch("Okrug tabiatini birinchi navbatda nima belgilaydi?", ["O‘rni va relyefi", "Aholisi", "Yo‘llari"], ["Iqlim va suv shularga bog‘liq.", "O‘rni va relyefi."], 169, "geografik o‘rni bilan relyefning", fig="p106-tabiiy-okruglar"),
    ])
sys.exit(finish())
