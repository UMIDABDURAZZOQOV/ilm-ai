import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-5/"
start("geo-uz-g5-p1", 3, "Geografik xaritalar", "grade5/g5p1-ch03-geografik-xaritalar.json", first=6)

lesson("Azimut va masofani o‘lchash",
    figures=[pic(B + "p023-ufq-tekisligi.webp", 23, "1"), pic(B + "p024-azimut-kompas.webp", 24, "1"), pic(B + "p025-olchov-gildirak.webp", 25, "1")],
    cards=[
        card("Ufq", "Osmon bilan Yer tutashgandek ko‘ringan chiziq ufq deyiladi. Sizdan ufqqacha bo‘lgan doira shaklidagi tekis yer — ufq tekisligi.", 23, "Yer tutashgan chiziq ufq deb ataladi", fig="p023-ufq-tekisligi"),
        card("Azimut", "Azimut — joydagi ikki yo‘nalish orasidagi burchak. Biri doim shimolga, ikkinchisi biz izlagan narsaga yo‘naladi. U shimoldan boshlab soat mili yo‘nalishi bo‘yicha kompas yordamida o‘lchanadi.", 24, "Azimut kompas yordamida aniqlanadi", fig="p024-azimut-kompas"),
        card("Tomonlar gradusda", "Shimol — 0° (360°), sharq — 90°, janub — 180°, g‘arb — 270°. Masalan, 45° — shimoli-sharq, 225° — janubi-g‘arb.", 24, "stadionga yo‘nalish azimuti 225°", fig="p024-azimut-kompas"),
        card("Qadamlab o‘lchash", "100 m masofani necha qadamda bosib o‘tishingizni sanang. 200 qadam bo‘lsa, bir qadam 50 cm. Odam piyoda bir soatda o‘rtacha 5 km yuradi, shuning uchun masofani vaqt orqali ham taxminlash mumkin.", 25, "bir soatda o‘rtacha 5 kilometr yo‘l bosib"),
        card("O‘lchov g‘ildiragi", "Diametri 32 cm bo‘lgan g‘ildirak bir aylanganda 1 metr yo‘l bosadi. Necha marta aylansa, masofa shuncha metr. Bu usul qadamlashdan aniqroq.", 25, "Bu g‘ildirakning bir aylanishi 1 metrga teng", fig="p025-olchov-gildirak"),
    ],
    examples=[
        ex("Bir qadam necha santimetr?", "Siz 100 m masofani 200 qadamda o‘tdingiz. Bir qadamingiz uzunligi qancha?", ["100 m = 10 000 cm.", "10 000 : 200 = 50 cm."], "50 cm", 25, "10000 : 200 = 50 cm"),
        ex("Kutubxonagacha", "Abror kutubxonaga 45 daqiqada yetib bordi. U soatiga 5 km yuradi. Masofa taxminan qancha?", ["45 daqiqa — soatning to‘rtdan uch qismi.", "5 × 3 : 4 = 3,75 km."], "3,75 km", 26, "Abror uyidan kutubxonagacha bo‘lgan masofani 45"),
    ],
    qs=[
        ch("Azimut qaysi asbob yordamida aniqlanadi?", ["Kompas", "Ruletka", "Nivelir", "Termometr"], ["Bu asbobning strelkasi shimolni ko‘rsatadi.", "Azimut kompas bilan aniqlanadi."], 24, "Azimut kompas yordamida aniqlanadi"),
        ch("Azimut qaysi yo‘nalishdan boshlab hisoblanadi?", ["Shimoldan", "Janubdan", "Sharqdan", "G‘arbdan"], ["Azimutning bir tomoni har doim bitta yo‘nalishda turadi.", "Hisob shimoldan boshlanadi."], 24, "Azimut shimolga yo‘nalishdan boshlab"),
        ch("90° azimut ufqning qaysi tomoniga to‘g‘ri keladi?", ["Sharq", "G‘arb", "Janub", "Shimol"], ["Shimoldan soat mili bo‘yicha 90° buramiz.", "Bu — sharq."], 24, "Azimut shimolga yo‘nalishdan boshlab", fig="p024-azimut-kompas"),
        num("Siz 100 m masofani 250 qadamda bosib o‘tdingiz. Bir qadamingiz necha santimetr?", "40", ["100 m = 10 000 cm.", "10 000 : 250 = 40 cm."], 25, "10000 : 200 = 50 cm", unit="cm", variant=True),
        num("O‘lchov g‘ildiragi 85 marta to‘liq aylandi. Bir aylanish 1 metr. Masofa necha metr?", "85", ["Bir aylanish — 1 metr.", "85 × 1 = 85 metr."], 25, "Bu g‘ildirakning bir aylanishi 1 metrga teng", unit="m", variant=True),
        num("Kompas ustidagi cho‘pning bir uchi 90° azimutni ko‘rsatyapti. Ikkinchi uchi necha gradusni ko‘rsatadi?", "270", ["Cho‘pning uchlari qarama-qarshi tomonda: farq 180°.", "90 + 180 = 270°."], 32, "uchi 90° azimutni ko‘rsatsa", unit="°"),
        ch("Qaysi usul masofani aniqroq o‘lchaydi?", ["O‘lchov g‘ildiragi", "Qadamlab o‘lchash", "Ko‘z bilan chamalash"], ["Qadam har safar biroz har xil bo‘ladi.", "G‘ildirak esa har aylanishda aynan 1 metr yuradi."], 25, "Bu g‘ildirakning bir aylanishi 1 metrga teng", fig="p025-olchov-gildirak"),
    ])

lesson("Joy balandligi",
    figures=[pic(B + "p027-nisbiy-mutlaq.webp", 27, "1"), pic(B + "p028-elektron-nivelir.webp", 28, "60,214,173,341", raw=True), pic(B + "p029-gorizontallar.webp", 29, "1")],
    cards=[
        card("Relyef", "Yer yuzidagi tog‘, qir, tekislik va botiqlar — barcha notekisliklar birgalikda relyef deyiladi. Okean tubi ham tekis emas: u yerda ham tog‘lar va chuqur botiqlar bor.", 27, "notekisliklar relyef deb ataladi"),
        card("Mutlaq balandlik", "Joyning dengiz sathidan balandligi — mutlaq balandlik. Dengiz sathi 0 deb olinadi. Toshkent o‘rtacha 400 m, Hazrati Sulton cho‘qqisi 4643 m balandlikda.", [28, 27], ["dengiz sathidan balandligi mutlaq balandlik deyiladi", "tog‘ining balandligi 4643 m"], fig="p027-nisbiy-mutlaq"),
        card("Nisbiy balandlik", "Bir joyning ikkinchi joydan tik balandligi — nisbiy balandlik. Masalan, tepalikning o‘z etagidan qancha baland ekani. Balandliklar nivelir asbobi bilan o‘lchanadi.", 27, "nisbatan tik balandligi nisbiy balandlik deb ataladi", fig="p028-elektron-nivelir"),
        card("Dengizdan past joylar", "Ba’zi quruqliklar dengiz sathidan ham past. Ularning balandligi manfiy son bilan yoziladi: Qizilqumdagi Mingbuloq botig‘i −12 m.", 29, "Mingbuloq botig‘ining dengiz"),
        card("Gorizontallar", "Xaritada mutlaq balandligi bir xil nuqtalarni tutashtirgan chiziqlar gorizontallar deyiladi. Qiyalik tomonini kichik chiziqcha — bergshtrix ko‘rsatadi. U tashqariga qarasa tepalik, ichkariga qarasa botiq.", 29, "Bu chiziqcha bergshtrix deb ataladi", fig="p029-gorizontallar"),
    ],
    examples=[
        ex("Ikki xil balandlik", "Tog‘ etagi 900 m, cho‘qqisi 2300 m mutlaq balandlikda. Nisbiy balandlik qancha?", ["Nisbiy balandlik — ikki joy orasidagi farq.", "2300 − 900 = 1400 m."], "1400 m", 27, "nisbatan tik balandligi nisbiy balandlik deb ataladi", fig="p027-nisbiy-mutlaq"),
        ex("Mingbuloq va Toshkent", "Toshkent 400 m, Mingbuloq botig‘i −12 m. Farq qancha?", ["Botiq 0 dan 12 m past.", "400 + 12 = 412 m."], "412 m", 29, "Mingbuloq botig‘ining dengiz"),
    ],
    qs=[
        ch("Yer yuzasidagi barcha notekisliklar birgalikda nima deyiladi?", ["Relyef", "Azimut", "Masshtab", "Iqlim"], ["Bu so‘z tog‘, qir va tekisliklarni birlashtiradi.", "U relyef deyiladi."], 27, "notekisliklar relyef deb ataladi"),
        ch("Mutlaq balandlik nimadan boshlab o‘lchanadi?", ["Dengiz sathidan", "Tepalik etagidan", "Yer markazidan", "Eng yaqin daryodan"], ["Uning sanoq boshi 0 deb olingan.", "Bu — dengiz sathi."], 28, "dengiz sathidan balandligi mutlaq balandlik deyiladi", fig="p027-nisbiy-mutlaq"),
        num("Tepalik etagi 350 m, tepasi 520 m mutlaq balandlikda. Uning nisbiy balandligi necha metr?", "170", ["Nisbiy balandlik — farq.", "520 − 350 = 170 m."], 27, "nisbatan tik balandligi nisbiy balandlik deb ataladi", unit="m", variant=True),
        ch("Balandlik qaysi asbob bilan o‘lchanadi?", ["Nivelir", "Kompas", "Barometr", "Ruletka"], ["Bu asbob uch oyoqli tayanchga o‘rnatiladi.", "U nivelir deb ataladi."], 27, "balandliklar nivelir asbobi bilan", fig="p028-elektron-nivelir"),
        ch("Gorizontal chiziq qanday nuqtalarni tutashtiradi?", ["Mutlaq balandligi bir xil nuqtalarni", "Harorati bir xil nuqtalarni", "Bir daryo bo‘yidagi nuqtalarni"], ["Bitta gorizontal bo‘ylab yursak, balandlik o‘zgarmaydi.", "U bir xil balandlikdagi nuqtalarni tutashtiradi."], 29, "mutlaq balandligi bir xil bo‘lgan nuqtalarni", fig="p029-gorizontallar"),
        ch("Balandligi −12 m deb yozilgan joy haqida nima deya olamiz?", ["U dengiz sathidan past", "U juda baland tog‘", "U dengiz sathi bilan teng"], ["Oldidagi manfiy belgiga e’tibor bering.", "Manfiy balandlik — dengiz sathidan past joy."], 29, "Mingbuloq botig‘ining dengiz"),
        num("O‘zbekistondagi Hazrati Sulton cho‘qqisining mutlaq balandligi necha metr?", "4643", ["Bu mamlakatimizdagi eng baland nuqta.", "Balandligi 4643 m."], 27, "tog‘ining balandligi 4643 m", unit="m"),
    ])

lesson("Masshtab",
    figures=[pic(B + "p031-masshtab-turlari.webp", 31, "37,50,257,129", raw=True), pic(B + "p031-sirkul.webp", 31, "269,50,420,253", raw=True),
             table("turlar", ["Turi", "Yozilishi"], [["Sonli masshtab", "1:10 000"], ["Nomli masshtab", "1 cm da 100 m"], ["Chiziqli masshtab", "Teng bo‘laklarga bo‘lingan chiziq"]])],
    cards=[
        card("Masshtab nima?", "Yo‘lni qog‘ozga haqiqiy uzunligida chizib bo‘lmaydi, uni kichraytiramiz. Masshtab masofa xaritada necha marta kichraytirilganini ko‘rsatadi.", 30, "marta kichraytirilganligini ko‘rsatuvchi kasr sondir"),
        card("Uch xil masshtab", "Masshtab sonli, nomli va chiziqli bo‘ladi. Ular bitta narsani turlicha yozadi.", 31, "Masshtab uch xil ko‘rinishda bo‘ladi", fig="turlar"),
        card("Sonlidan nomliga", "1:22 000 000 masshtabda 1 cm da necha km borligini bilish uchun oxirgi 5 ta nolni o‘chiramiz: 1 cm da 220 km. Chunki 1 km = 100 000 cm.", 31, "aniqlash uchun 5 ta nolni o‘chiramiz"),
        card("Chiziqli masshtab", "Sirkul uchlarini xaritadagi ikki nuqtaga qo‘yamiz, keyin uni chiziqli masshtabga olib kelamiz. Masofa hisob-kitobsiz ko‘rinadi.", 31, "Chiziqli masshtabdan foydalanish eng qulay", figs=["p031-masshtab-turlari", "p031-sirkul"]),
    ],
    examples=[
        ex("Bekatgacha yo‘l", "600 m yo‘l qog‘ozda 6 cm. Masshtabni toping.", ["600 m = 60 000 cm.", "60 000 : 6 = 10 000 marta kichraytirilgan."], "1:10 000", 30, "Siz masofani 10000 marta qisqartirdingiz"),
        ex("Toshkentdan Samarqandgacha", "Masshtab 1:11 000 000. Xaritada masofa 3 cm. Haqiqiy masofa qancha?", ["5 ta nolni o‘chiramiz: 1 cm da 110 km.", "110 × 3 = 330 km."], "330 km", 32, "Samarqand shaharlari orasidagi masofa 3 cm"),
    ],
    qs=[
        ch("«1 cm da 100 m» — bu qaysi masshtab turi?", ["Nomli", "Sonli", "Chiziqli"], ["Unda birliklar — cm va m — nomi bilan yozilgan.", "Bu nomli masshtab."], 31, "Agar masshtab 1 santimetrda 100 metr deb yozilsa", fig="turlar"),
        num("Masshtab 1:22 000 000 bo‘lsa, 1 cm da necha kilometr bo‘ladi?", "220", ["Oxirgi 5 ta nolni o‘chiramiz.", "1 cm da 220 km."], 31, "Shunda nomli masshtab 1 cm da 220 kilometr", unit="km"),
        num("Masshtab 1 cm da 50 km. Xaritada ikki shahar orasi 4 cm. Haqiqiy masofa necha km?", "200", ["Har bir santimetr — 50 km.", "50 × 4 = 200 km."], 32, "shaharlar orasidagi haqiqiy masofani aniqlang", unit="km", variant=True),
        ch("Ikki shahar orasi 900 km, xaritada 5 cm. Masshtab qanday?", ["1:18 000 000", "1:1 800 000", "1:9 000 000", "1:5 000 000"], ["900 : 5 = 180, demak 1 cm da 180 km.", "180 km = 18 000 000 cm: masshtab 1:18 000 000."], 32, "Agar ikki shahar orasidagi 900 km"),
        ch("Qaysi masshtabda joy batafsilroq ko‘rinadi?", ["1:10 000", "1:1 000 000", "1:22 000 000"], ["Qancha kam kichraytirilsa, tafsilot shuncha ko‘p.", "1:10 000 da masofa eng kam kichraytirilgan."], 30, "marta kichraytirilganligini ko‘rsatuvchi kasr sondir"),
        ch("Chiziqli masshtabda masofani o‘lchash uchun nima ishlatiladi?", ["Sirkul", "Kompas", "Nivelir"], ["Uning ikki uchini ikki nuqtaga qo‘yamiz.", "Bu — sirkul."], 31, "nuqtalarga qo‘yib, so‘ng uni masshtabga ham qo‘yiladi", fig="p031-sirkul"),
        num("Masshtab 1:10 000. Xaritada 7 cm bo‘lgan yo‘l haqiqatda necha metr?", "700", ["1:10 000 — bu 1 cm da 100 m.", "100 × 7 = 700 m."], 31, "Shunda masshtab 1:10000 bo‘ladi", unit="m", variant=True),
    ])

lesson("Amaliy mashg‘ulot: azimut, masofa va masshtab",
    figures=[pic(B + "p024-azimut-kompas.webp", 24, "1")],
    cards=[
        card("Tomonni topish", "Avval yuzingiz qaysi tomonda ekanini aniqlang. Keyin eslang: orqa tomon — qarama-qarshisi, o‘ng tomon — soat mili bo‘yicha keyingisi. Janubga qarasangiz, o‘ngda g‘arb, chapda sharq bo‘ladi.", 32, "Agar siz yuzingiz bilan janubga qarab turgan"),
        card("Tabiat belgilari", "Quyosh g‘arbda botadi. Yolg‘iz daraxtning shimol tomonida shoxlari kamroq va siyrakroq bo‘ladi. Kompas bo‘lmasa, shu belgilar yordam beradi.", 32, "daraxtlarning shoxlari kam va siyrak edi"),
        card("Azimut bo‘yicha yurish", "0° yoki 360° — shimolga, 90° — sharqqa, 180° — janubga, 270° — g‘arbga yurish. Yo‘lni katakli qog‘ozga chizsangiz, qayerga kelganingiz darrov ko‘rinadi.", 32, "O‘quvchi A nuqtadan B nuqtaga 360° li azimut", fig="p024-azimut-kompas"),
    ],
    examples=[
        ex("Kvadrat yo‘l", "O‘quvchi A nuqtadan 360° azimut bilan 100 m, keyin 90° bilan 100 m, so‘ng 180° bilan 100 m yurdi. A nuqtaga qaysi azimut bilan, necha metr yurib qaytadi?", ["Shimolga, sharqqa, janubga yurdi — kvadratning uch tomoni.", "U A nuqtadan 100 m sharqda turibdi.", "Qaytish uchun g‘arbga yuradi: azimut 270°."], "270°, 100 m", 32, "O‘quvchi A nuqtadan B nuqtaga 360° li azimut"),
        ex("Zuhra qayerga qarayapti?", "Zuhra botayotgan Quyoshga qarab turibdi. Uning o‘ng tomonida qaysi tomon?", ["Quyosh g‘arbda botadi, demak u g‘arbga qaragan.", "G‘arbga qaraganda o‘ngda shimol bo‘ladi."], "Shimol", 32, "tomonda esa Quyosh endi botayotgan edi"),
    ],
    qs=[
        ch("Siz janubga qarab turibsiz. Sharq qaysi tomoningizda?", ["Chapda", "O‘ngda", "Orqada", "Oldinda"], ["Shimolga qaraganda sharq o‘ngda edi.", "Janubga burilsak, sharq chapda qoladi."], 32, "Agar siz yuzingiz bilan janubga qarab turgan"),
        ch("Hasan daraxt shoxlari siyrak bo‘lgan tomonga qarab turibdi. Bu qaysi tomon?", ["Shimol", "Janub", "G‘arb", "Sharq"], ["Quyosh kam tushgan tomonda shoxlar siyrak bo‘ladi.", "Bizda bu — shimol tomon."], 32, "daraxtlarning shoxlari kam va siyrak edi"),
        num("180° azimut bilan borgan sayyoh orqasiga qaytmoqchi. U necha gradusli azimut bilan yuradi? (0 dan 359 gacha)", "0", ["180° — janub, orqasi — shimol.", "Shimol azimuti 0°."], 24, "Azimut shimolga yo‘nalishdan boshlab", unit="°", accept=["360"]),
        num("G‘arb tomonning azimuti necha gradus?", "270", ["Shimol 0°, sharq 90°, janub 180°.", "Yana 90° qo‘shsak, 270° — g‘arb."], 24, "Azimut shimolga yo‘nalishdan boshlab", unit="°"),
        num("Siz 200 m yurishingiz kerak. Bir qadamingiz yarim metr. Necha qadam tashlaysiz?", "400", ["1 metrda 2 qadam bor.", "200 × 2 = 400 qadam."], 26, "yurish uchun 400 qadam tashlaysiz"),
        num("Toshkentdan Madridgacha 7500 km. Bu masofa xaritada 25 cm bo‘lsa, 1 cm da necha km bor?", "300", ["Masofani santimetrlar soniga bo‘lamiz.", "7500 : 25 = 300 km."], 33, "7500 km li masofa birinchi xaritad", unit="km"),
        ch("A nuqtadan 90° bilan 300 m, keyin 270° bilan 100 m yurdingiz. Endi qayerdasiz?", ["A dan 200 m sharqda", "A dan 400 m sharqda", "A dan 200 m g‘arbda", "A nuqtada"], ["Avval sharqqa 300 m, keyin g‘arbga 100 m.", "300 − 100 = 200 m sharqda."], 32, "O‘quvchi A nuqtadan B nuqtaga 360° li azimut", variant=True),
    ])

lesson("Geografik xaritalar",
    figures=[pic(B + "p036-dunyo-tabiiy-xaritasi.webp", 36, "1"), pic(B + "p035-orta-osiyo-xaritasi.webp", 35, "39,310,417,558", raw=True),
             table("ranglar", ["Balandlik", "Xaritadagi rang", "Relyef"], [["0–200 m", "Yashil", "Pasttekislik"], ["200–500 m", "Sariq", "Qir"], ["500 m dan baland", "Jigarrang", "Yassitog‘ va tog‘"]])],
    cards=[
        card("Globus va xarita", "Globus Yer shaklini to‘g‘ri ko‘rsatadi, lekin unda hammasi juda kichik. Geografik xaritada Yer yuzasi tekis qog‘ozda kichraytirilib, shartli belgilar bilan tasvirlanadi. Shuning uchun qutblarga yaqin joylar xaritada aslidan kattaroq ko‘rinadi.", 34, "qutblarga yaqin orollar, dengizlar aslidan ko‘ra kattaroq tasvirlanadi", fig="p036-dunyo-tabiiy-xaritasi"),
        card("Xaritalarning uch turi", "Tabiiy geografik xaritalar — relyef, tuproq, o‘simlik, iqlim xaritalari. Siyosiy xaritalarda davlatlar, iqtisodiy-ijtimoiy xaritalarda esa sanoat, qishloq xo‘jaligi va transport ko‘rsatiladi.", 34, "xaritalarni shartli ravishda 3 turga bo‘lish mumkin"),
        card("Mavzuli va umumgeografik", "Bitta mavzuga bag‘ishlangan xarita mavzuli xarita deyiladi. Umumgeografik xaritada esa hududning umumiy ko‘rinishi — relyefi, daryolari, ko‘llari va shaharlari birga beriladi.", 35, "bunday xaritalar mavzuli xaritalar deb ataladi", fig="p035-orta-osiyo-xaritasi"),
        card("Ranglar tili", "Shartli belgilar — xaritaning tili. Balandliklar shkalasi har bir rang qaysi balandlikni bildirishini aytadi.", 36, "Bunday belgilar balandliklar shkalasi deb ataladi", fig="ranglar"),
        card("Strelka va belgilar", "Dengiz oqimlari va shamollar strelka bilan, foydali qazilmalar maxsus belgilar bilan ko‘rsatiladi.", 37, "shamol yo‘nalishi strelkalar yordamida ko‘rsatiladi"),
    ],
    examples=[
        ex("Rangni o‘qiymiz", "O‘rta Osiyo xaritasida bir hudud yashil, boshqasi jigarrang. Qaysi biri baland?", ["Yashil — 0–200 m, pasttekislik.", "Jigarrang — 500 m dan baland."], "Jigarrang hudud", 36, "pasttekisliklar yashil rangga", fig="p035-orta-osiyo-xaritasi"),
        ex("Kerakli xaritani tanlaymiz", "Neft konlari qayerda ekanini bilmoqchisiz. Qaysi xaritani ochasiz?", ["Neft — foydali qazilma.", "Foydali qazilmalar xaritasi — tabiiy, mavzuli xarita."], "Foydali qazilmalar xaritasi", 34, "Yerning boshqa mineral boyliklari qayerlarda joylashganligi"),
    ],
    qs=[
        ch("Davlatlar chegarasi qaysi xaritada tasvirlanadi?", ["Siyosiy", "Relyef", "Tuproqlar", "Iqlim"], ["Relyef, tuproq va iqlim — tabiiy xaritalar.", "Davlatlar siyosiy xaritada ko‘rsatiladi."], 34, "da dunyodagi davlatlar, siyosiy"),
        ch("Pasttekisliklar xaritada qaysi rangda beriladi?", ["Yashil", "Jigarrang", "Sariq", "Qizil"], ["0 dan 200 metrgacha bo‘lgan joylar — pasttekislik.", "Ular yashil rangda."], 36, "pasttekisliklar yashil rangga"),
        ch("Qayerda qancha yog‘in yog‘ishini qaysi xaritadan bilamiz?", ["Iqlim xaritasidan", "Siyosiy xaritadan", "Tuproqlar xaritasidan"], ["Yog‘in, harorat va shamol — iqlim belgilari.", "Ular iqlim xaritasida beriladi."], 34, "Yer yuzining qayerida qancha yog‘in yog‘ishi"),
        ch("Dengiz oqimlari xaritada nima bilan ko‘rsatiladi?", ["Strelka bilan", "Nuqta bilan", "Yashil rang bilan"], ["Oqim harakat qiladi, uning yo‘nalishi bor.", "Yo‘nalishni strelka ko‘rsatadi."], 37, "shamol yo‘nalishi strelkalar yordamida ko‘rsatiladi", fig="p036-dunyo-tabiiy-xaritasi"),
        ch("Nega Dunyo xaritasida qutblarga yaqin orollar aslidan katta ko‘rinadi?", ["Shar yuzasi tekis qog‘ozga yoyilgani uchun", "Ular har yili o‘sib borgani uchun", "Ular muhimroq bo‘lgani uchun"], ["Yerning yuzasi qabariq, qog‘oz esa tekis.", "Yoyganda maydon va yo‘nalish xatosi paydo bo‘ladi."], 34, "maydon xatoligi va yo‘nalish xatoligi"),
        ch("Faqat bitta mavzuga bag‘ishlangan xarita qanday ataladi?", ["Mavzuli xarita", "Umumgeografik xarita", "Yozuvsiz xarita"], ["Masalan, faqat tuproqlar yoki faqat iqlim.", "Bu — mavzuli xarita."], 35, "bunday xaritalar mavzuli xaritalar deb ataladi"),
        ch("Konturlardan boshqa hech narsa yozilmagan xarita qaysi?", ["Yozuvsiz xarita", "Tabiiy xarita", "Siyosiy xarita"], ["Unda amaliy ishlarni o‘zimiz bajaramiz.", "Bu — yozuvsiz xarita."], 35, "Bularda konturlar beriladi, xolos"),
    ])

lesson("Geografik koordinatalar",
    figures=[pic(B + "p039-kenglik.webp", 39, "1"), pic(B + "p039-uzunlik.webp", 39, "2"), pic(B + "p039-yoldosh.webp", 39, "39,438,215,561", raw=True)],
    cards=[
        card("Daraja to‘ri", "Shaxmat taxtasida katakni harf va raqam bilan topamiz. Xaritada esa meridian va parallellar kesishib, daraja (gradus) to‘rini hosil qiladi. U har qanday joyning o‘rnini topishga yordam beradi.", 38, "daraja (gradus) to‘ri deyiladi"),
        card("Geografik kenglik", "Kenglik — ekvatordan nuqtagacha gradusda o‘lchangan masofa. Ekvator 0°, qutblar 90°. Ekvatordan shimolda — shimoliy kenglik, janubda — janubiy kenglik.", 38, "tor chizig‘i 0° kenglik deb qabul qilingan", fig="p039-kenglik"),
        card("Geografik uzunlik", "Uzunlik — Bosh meridiandan nuqtagacha gradusda o‘lchangan masofa: 0° dan 180° gacha. G‘arbda — g‘arbiy uzunlik, sharqda — sharqiy uzunlik.", 39, "Geografik uzunlik 0° dan 180° gacha hisoblanadi", fig="p039-uzunlik"),
        card("Koordinata", "Kenglik va uzunlik birgalikda joyning geografik koordinatasi bo‘ladi. Toshkent: 41° shimoliy kenglik, 69° sharqiy uzunlik.", 40, "koordinatasi 41° shimoliy kenglik va 69° sharqiy uzunlikni"),
        card("GPS", "Bugun koordinatani sun’iy yo‘ldoshlar bilan ishlaydigan GPS navigator bir zumda aniqlaydi. Telefondagi xarita ham shunday ishlaydi.", 40, "GPS navigatorlar yordamida ham aniqlanmoqda", fig="p039-yoldosh"),
    ],
    examples=[
        ex("Toshkentni topamiz", "Toshkent 41° sh.k. va 69° sh.u. da. U qaysi yarimsharlarda?", ["Kenglik shimoliy — Shimoliy yarimshar.", "Uzunlik sharqiy — Sharqiy yarimshar."], "Shimoliy va Sharqiy yarimsharda", 40, "koordinatasi 41° shimoliy kenglik va 69° sharqiy uzunlikni"),
        ex("Kenglikning o‘zi yetadimi?", "Do‘stingiz «men 41° shimoliy kenglikdaman» dedi. Uni topa olasizmi?", ["Bitta parallelda juda ko‘p nuqta bor.", "Aniq topish uchun uzunlik ham kerak."], "Yo‘q, uzunlik ham kerak", 38, "Lekin har bir parallelda bitta nuqta emas"),
    ],
    qs=[
        ch("Geografik kenglik qayerdan boshlab hisoblanadi?", ["Ekvatordan", "Bosh meridiandan", "Shimoliy qutbdan", "Toshkentdan"], ["Kenglikning boshlanish chizig‘i 0° deb olingan.", "Bu — ekvator."], 38, "tor chizig‘i 0° kenglik deb qabul qilingan", fig="p039-kenglik"),
        ch("Geografik uzunlik qayerdan boshlab hisoblanadi?", ["Bosh meridiandan", "Ekvatordan", "Janubiy qutbdan", "Tropikdan"], ["Uzunlikning 0° chizig‘i Grinvichdan o‘tadi.", "Bu — Bosh meridian."], 38, "Bosh meridiandan berilgan nuqtagacha", fig="p039-uzunlik"),
        num("Qutblarning geografik kengligi necha gradus?", "90", ["Ekvator — 0°.", "Eng katta kenglik qutblarda: 90°."], 38, "Qutblar kengligi esa 90° deb olingan", unit="°"),
        num("Geografik uzunlik ko‘pi bilan necha gradus bo‘ladi?", "180", ["Uzunlik g‘arbga ham, sharqqa ham sanaladi.", "Ikkalasi 180° da tutashadi."], 39, "Geografik uzunlik 0° dan 180° gacha hisoblanadi", unit="°"),
        ch("Toshkentning geografik koordinatasi qaysi?", ["41° sh.k., 69° sh.u.", "69° sh.k., 41° sh.u.", "41° j.k., 69° g‘.u.", "30° sh.k., 50° sh.u."], ["Avval kenglik, keyin uzunlik yoziladi.", "Toshkent: 41° shimoliy kenglik, 69° sharqiy uzunlik."], 40, "koordinatasi 41° shimoliy kenglik va 69° sharqiy uzunlikni"),
        ch("Meridian va parallellar kesishib hosil qilgan to‘r nima deyiladi?", ["Daraja to‘ri", "Gorizontallar", "Masshtab", "Ufq"], ["Undagi chiziqlar gradusda belgilanadi.", "U daraja (gradus) to‘ri deyiladi."], 38, "daraja (gradus) to‘ri deyiladi"),
        ch("Ekvatordan janubda joylashgan shaharning kengligi qanday bo‘ladi?", ["Janubiy kenglik", "Shimoliy kenglik", "Sharqiy uzunlik"], ["Kenglik ekvatorga nisbatan nomlanadi.", "Janubdagi joylar janubiy kenglikda."], 38, "kengligi esa janubiy kenglik deb"),
        ch("Bosh meridian London yaqinidagi qaysi rasadxonadan o‘tadi?", ["Grinvich", "Pulkovo", "Parij", "Samarqand"], ["U Bosh meridian boshlanadigan joy.", "Bu — Grinvich rasadxonasi."], 38, "Grinvich rasadxonasidan o‘tgan meridian"),
    ])

lesson("Amaliy mashg‘ulot: koordinatalarni topish",
    figures=[pic(B + "p042-koordinatalar-globusi.webp", 42, "1")],
    cards=[
        card("Yarimsharni aniqlash", "Ekvatordan yuqorida — Shimoliy, pastda — Janubiy yarimshar. Bosh meridiandan o‘ngda — Sharqiy, chapda — G‘arbiy yarimshar.", 41, "A nuqta Bosh meridiandan g‘arbda"),
        card("Koordinatani o‘qish", "1) Nuqta qaysi parallelda turganini toping — bu kenglik. 2) Qaysi meridianda turganini toping — bu uzunlik. 3) Sonlar qaysi tomonga ortayotganiga qarang: yuqoriga ortsa shimoliy, o‘ngga ortsa sharqiy.", 42, "nuqtalarning geografik koordinatalarini aniqlang", fig="p042-koordinatalar-globusi"),
        card("Koordinatadan joyni topish", "Endi teskarisi: avval kenglik bo‘yicha parallelni, keyin uzunlik bo‘yicha meridianni topasiz. Ular kesishgan joy — izlangan nuqta. Kema halokatga uchrasa, qutqaruvchilar aynan shunday topadi.", 42, "10° janubiy kenglik va 60° sharqiy uzunlik ekanligi"),
    ],
    examples=[
        ex("Kema qayerda?", "Kema 10° janubiy kenglik va 60° sharqiy uzunlikda. U qaysi okeanda?", ["Ekvatordan biroz janubda, Afrikadan sharqda.", "Bu joy — Hind okeani."], "Hind okeanida", 42, "nomli kemasi Hind okeanida"),
        ex("A nuqtaning yarimshari", "A nuqta Bosh meridiandan g‘arbda va ekvatordan janubda. U qaysi yarimsharlarda?", ["Janubda — Janubiy yarimshar.", "G‘arbda — G‘arbiy yarimshar."], "Janubiy va G‘arbiy", 41, "A nuqta Bosh meridiandan g‘arbda"),
    ],
    qs=[
        ch("Nuqta 35° janubiy kenglik va 140° sharqiy uzunlikda. U qaysi yarimsharlarda?", ["Janubiy va Sharqiy", "Shimoliy va Sharqiy", "Janubiy va G‘arbiy", "Shimoliy va G‘arbiy"], ["Kenglik janubiy, uzunlik sharqiy.", "Demak, Janubiy va Sharqiy yarimshar."], 41, "ekvatordan janubda joylashgan bo‘lsa", variant=True),
        ch("Nuqta 0° kenglikda joylashgan. U qayerda?", ["Ekvatorda", "Shimoliy qutbda", "Bosh meridianda", "Tropikda"], ["0° kenglik — kenglik sanog‘ining boshi.", "Bu ekvator chizig‘i."], 38, "tor chizig‘i 0° kenglik deb qabul qilingan"),
        num("Toshkent 69° sharqiy uzunlikda, Parij taxminan 2° sharqiy uzunlikda. Ular orasida necha gradus bor?", "67", ["Ikkalasi ham sharqiy uzunlikda — ayiramiz.", "69 − 2 = 67°."], 42, "Parij shaharlari bir-biridan necha gradus", unit="°"),
        num("Biri 20° g‘arbiy, ikkinchisi 30° sharqiy uzunlikda. Ular orasida necha gradus bor?", "50", ["Ular Bosh meridianning ikki tomonida — qo‘shamiz.", "20 + 30 = 50°."], 42, "Parij shaharlari bir-biridan necha gradus", unit="°", variant=True),
        ch("Xaritada kenglik sonlari yuqoriga qarab ortib boryapti. Bu qaysi yarimshar?", ["Shimoliy", "Janubiy", "G‘arbiy"], ["Kenglik ekvatordan uzoqlashgan sari ortadi.", "Yuqoriga ortsa — Shimoliy yarimshar."], 41, "nuqtaning qaysi yarimsharda"),
        ch("11° janubiy kenglik va 143° sharqiy uzunlik qaysi materikka yaqin?", ["Avstraliyaga", "Afrikaga", "Shimoliy Amerikaga", "Antarktidaga"], ["Janubiy va Sharqiy yarimshar, ekvatorga yaqin.", "Bu — Avstraliyaning eng shimoliy cheti."], 42, "11° janubiy kenglik va 143° sharqiy uzunlik"),
        ch("20° shimoliy kenglik va 155° g‘arbiy uzunlikda qaysi orollar joylashgan?", ["Gavayi orollari", "Madagaskar", "Britaniya orollari", "Yaponiya orollari"], ["Bu Tinch okeanning o‘rtasi.", "U yerda Gavayi orollari bor."], 42, "20° shimoliy kenglik va 155° g‘arbiy uzunlik"),
    ])
sys.exit(finish())
