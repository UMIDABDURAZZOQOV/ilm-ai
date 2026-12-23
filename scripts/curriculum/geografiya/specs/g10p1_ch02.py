import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-10/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
C = lambda n: ours(B + f"c-{n}.webp")
M = lambda n: ours(B + f"m-{n}.webp")
E8 = lambda n: ours(f"geografiya-8b/{n}.webp")
start("geo-uz-g10-p1", 2, "Jahon tabiiy resurslari", "grade10/g10p1-ch02-tabiiy-resurslar.json", first=6)
zax, fon = C("zaxira-yil"), C("yer-fondi")
yay, sug, eki, orm = P("yaylov", 21, "368,313,543,424"), P("sugorish", 21, "368,429,543,529"), P("ekin-dalasi", 21, "368,533,543,662"), P("daraxt-kesish", 21, "368,667,543,781")
gur = P("guri-suv-ombori", 22, "55,264,341,455"); tay = P("tayga", 23, "431,85,558,177"); tro = P("tropik-ormon", 23, "431,181,558,272"); geo = P("geotermal-stansiya", 23, "40,440,542,781")

lesson("Yer osti boyliklari",
    figures=[zax],
    cards=[
        card("Tabiiy resurs", "Inson foydalanadigan tabiat boyligi: yer, suv, o‘rmon, iqlim va qazilmalar.", 18, "Tabiiy resurslar asosan mineral, yer, suv", rule=True),
        card("Uch xil qazilma", "Yoqilg‘i — neft, gaz, ko‘mir. Ruda — temir, mis. Noruda — tuz, olmos, fosforit.", 18, "energetika, rudali va noruda mineral", rule=True),
        card("Nega notekis?", "Yer po‘sti har joyda har xil tuzilgan. Yoqilg‘i platforma chetidagi botiqlarda ko‘p.", 19, "qadimgi platformalarning chekka botiq qismlarida", rule=True),
        card("Neft va gaz qayerda?", "Eng ko‘pi — Fors qo‘ltig‘ida. Yana Rossiya, Venesuela, AQSHda bor.", 19, "Eng yirik neft-gaz zaxiralari Fors qo‘ltig‘i mamlakatlari"),
        card("Necha yilga yetadi?", "Zaxirani bir yillik qazishga bo‘lamiz.", 19, "yillik qazib olish hajmiga bo‘lib aniqlanadi", fig="c-zaxira-yil", rule=True),
    ],
    examples=[
        ex("Ko‘mir", "Zaxira 1074 mlrd t. Yiliga 7,7 mlrd t qaziladi. Necha yilga yetadi?", ["1074 : 7,7 ≈ 139."], "≈ 139 yil", 18, "Ko‘mir mlrdt 1074,0 7.7", fig="c-zaxira-yil"),
        ex("Neft", "Zaxira 244,4 mlrd t. Yiliga 4,2 mlrd t olinadi.", ["244,4 : 4,2 ≈ 58."], "≈ 58 yil", 18, "Neft mlrd t 244,4 4,2"),
    ],
    qs=[
        ch("Qaysi yoqilg‘i eng uzoq yetadi?", ["Ko‘mir", "Neft", "Gaz"], ["139 yil — eng ko‘p."], 18, "Ko‘mir mlrdt 1074,0 7.7", fig="c-zaxira-yil"),
        ch("Qaysi biri noruda boylik?", ["Osh tuzi", "Mis", "Temir", "Uran"], ["Mis, temir — ruda. Uran — yoqilg‘i."], 19, "osh tuzi, kaliy tuzlari, fosforit"),
        num("Zaxira 60 mlrd t, yiliga 1,5 mlrd t qaziladi. Necha yilga yetadi?", "40", ["60 : 1,5 = 40."], 19, "yillik qazib olish hajmiga bo‘lib aniqlanadi", unit="yil"),
        ch("Marokash nimaga boy?", ["Fosforit", "Neft", "Ko‘mir"], ["Undan o‘g‘it qilinadi."], 19, "Marokash fosforitga boy"),
        ch("Qaysi davlatda qazilma deyarli yo‘q?", ["Singapur", "Kanada", "Qozog‘iston"], ["Hududi juda kichik."], 19, "Vatikan, Andorra, San Marino, Singapur"),
        ch("Yangi konlar mahsuloti nega qimmat?", ["Uzoq va borish qiyin joyda", "Sifati past", "Hech kim olmaydi"], ["Yo‘l, uy, tok kerak bo‘ladi."], 20, "mineral xomashyoning tannarxi ancha qimmatdir"),
    ])

lesson("Iqlim va yer resurslari",
    figures=[fon, yay, sug, eki],
    cards=[
        card("Agroiqlim", "Ekin uchun issiqlik va namlik kerak. Issiqlik 10 °C dan yuqori haroratlar yig‘indisi bilan o‘lchanadi.", 21, "Eng muhim agroiqlimiy ko‘rsatkichlar", rule=True),
        card("Issiqlik qayerda ko‘p?", "Ekvatorda 8000 °C dan ko‘p, Arktikada 400 °C ga yetmaydi. Shuning uchun tropikda yiliga 2–3 hosil olinadi.", 21, "termik resurslari ekvatordan qutblarga tomon kamayib boradi", rule=True),
        card("Suv yetmasa", "Issiq, lekin quruq joyda ekinni sug‘orish kerak. O‘zbekiston ham shunday.", 21, "tabiiy namgarchilikning ozligi hisobiga", fig="p021-sugorish"),
        card("Ekin yerlari", "Hamma yerning atigi 11 foizi. Lekin oziq-ovqatning 88 foizini beradi.", 21, "mahsulotlarining 88% ini", figs=["c-yer-fondi", "p021-ekin-dalasi"], rule=True),
        card("Yaylovlar", "Yerning 23 foizi. Oziq-ovqatning 10 foizini beradi.", 21, "yaylovlar esa 10% ini yetkazib", fig="p021-yaylov"),
        card("Yer kamaymoqda", "Eroziya har yili 6–7 mln gektar yerni ishdan chiqaradi. Eroziya — tuproq yuvilishi.", 21, "eroziya (tuproq yuvilishi) jarayoni tufayli", rule=True),
    ],
    examples=[
        ex("Ekin yeri qancha?", "Yer fondi 13,4 mlrd gektar. 11 foizi — ekin yeri.", ["13,4 · 0,11 ≈ 1,47."], "≈ 1,5 mlrd gektar", 21, "umumiy hajmi 13,4 milliard gektarga", fig="c-yer-fondi"),
        ex("Shahar o‘sdi", "Shahar kengaysa, ekin yeri nega kamayadi?", ["Uy va yo‘l ko‘pincha dala o‘rniga quriladi.", "U yerda ekin ekib bo‘lmaydi."], "Dala o‘rniga bino tushadi", 22, "ekin maydonlarining qisqarishiga olib"),
    ],
    qs=[
        ch("Yer fondida ekin yeri necha foiz?", ["11", "23", "30", "33"], ["Diagrammada ajratilgan ustun."], 21, "Jumladan, ishlov beriladigan yerlar ulushi 11%", fig="c-yer-fondi"),
        ch("Nega tropikda yiliga 2–3 hosil olinadi?", ["Yil bo‘yi issiq", "Tuprog‘i qora", "Kuni qisqa"], ["Issiqlik yetarli.", "Qish yo‘q."], 21, "davomida 2-3 marotaba hosil olish"),
        num("Yer fondi 13,4 mlrd ga. O‘rmonlar 30 foiz. Bu necha mlrd ga? (o‘ndan birgacha)", "4.0", ["13,4 · 0,3 ≈ 4,0."], 21, "umumiy hajmi 13,4 milliard gektarga", unit="mlrd ga", fig="c-yer-fondi"),
        ch("Eroziya nima?", ["Tuproq yuvilishi", "Yomg‘ir turi", "O‘g‘it"], ["Suv va shamol unumdor qatlamni olib ketadi."], 21, "eroziya (tuproq yuvilishi) jarayoni tufayli"),
        ch("Musson iqlimida ekin qachon sug‘oriladi?", ["Qishda", "Yozda", "Hech qachon"], ["Yozda yomg‘ir ko‘p.", "Qish quruq."], 21, "iliq va quruq qishda qo‘llanadi"),
    ])

lesson("Suv, o‘rmon va Yer issiqligi",
    figures=[gur, tay, tro, orm, geo],
    cards=[
        card("Chuchuk suv oz", "Yerdagi suvning atigi 3 foizi chuchuk. Uning ko‘pi muz holida.", 22, "Lekin uning asosiy qismi sayyoramizning chekka", rule=True),
        card("Suv omborlari", "Daryo suvini yig‘ib qo‘yadi. Dunyoda 40 mingdan ko‘p.", 22, "suv omborlarining soni 40 mingdan oshib", fig="p022-guri-suv-ombori"),
        card("Shimoliy o‘rmonlar", "Ignabargli daraxtlar. Rossiya, Kanada, AQSH, Finlyandiya.", 23, "Bunday o‘rmonlarga Rossiya, Kanada, AQSH", fig="p023-tayga", rule=True),
        card("Janubiy o‘rmonlar", "Issiq va nam joyda, keng bargli, qalin. Braziliya, Kongo DR, Indoneziya.", 23, "Tropik o‘rmonlarda keng bargli daraxtlar", fig="p023-tropik-ormon", rule=True),
        card("O‘rmon kamaymoqda", "200 yilda ikki barobar kamaydi. Sabab — yog‘och, yangi dala va qurilish.", 22, "o‘rmonlari 2 baravarga kamaydi", fig="p021-daraxt-kesish"),
        card("Geotermal energiya", "Yer ichidagi issiqlik. Vulqonli joylarda ko‘p: Islandiya, Yaponiya, Filippin.", 23, "Yerning ichki energiyasi, ya‘ni geotermal", fig="p023-geotermal-stansiya", rule=True),
    ],
    examples=[
        ex("Kuvayt suvi", "Kuvaytda daryo yo‘q. Suv qayerdan?", ["Yonida Fors qo‘ltig‘i bor.", "Dengiz suvi chuchitiladi."], "Dengizdan chuchitib olinadi", 22, "eng katta davlat Kuvayt hisoblanadi"),
        ex("O‘rmonlar ulushi", "O‘rmon — 40 mln kv. km. Quruqlik — taxminan 134 mln. Necha foiz?", ["40 : 134 ≈ 0,3."], "≈ 30 foiz", 22, "Jahonda o‘rmonlar 40 mln"),
    ],
    qs=[
        ch("Insonga suvni asosan nima beradi?", ["Daryolar", "Muzliklar", "Dengizlar"], ["Muz uzoqda, dengiz sho‘r."], 22, "asosiy manba daryolar bo‘lib"),
        ch("Bu qanday o‘rmon?", ["Ignabargli tayga", "Tropik o‘rmon", "Mangrov"], ["Tik, ignabargli daraxtlar."], 23, "sifatli, ignabargli daraxtlarning", fig="p023-tayga"),
        ch("Qaysi davlat janubiy o‘rmon mintaqasida?", ["Braziliya", "Finlyandiya", "Kanada"], ["Amazonka o‘rmoni shu yerda."], 23, "Janubiy o‘rmon mintaqasida Braziliya"),
        ch("Bug‘ chiqayotgan bu stansiya nimadan tok oladi?", ["Yer ichidagi issiqlikdan", "Ko‘mirdan", "Shamoldan"], ["Islandiyada yer osti suvi qaynoq."], 23, "Geotermal energiyaga asosan tektonik", fig="p023-geotermal-stansiya"),
        ch("Geotermal energiya qayerda ko‘p?", ["Yer po‘sti harakatlanadigan joyda", "Tekis dashtda", "Cho‘lda"], ["U yerda issiqlik yuzaga yaqin."], 23, "Geotermal energiyaga asosan tektonik"),
        ch("Baliqqa eng boy joylardan biri?", ["Atlantikaning shimoliy dengizlari", "O‘lik dengiz", "Arktika markazi"], ["Tinch okeanning shimoli-g‘arbi ham boy."], 23, "Atlantika okeanining shimoliy dengizlari baliqlarga"),
    ])

lesson("Butun dunyoning ekologik muammolari",
    figures=[P("issiqxona", 25, "436,677,538,783"), P("chollashish", 26, "56,265,158,365"), P("ormonsizlanish", 26, "56,430,158,532"), P("chuchuk-suv", 26, "56,600,160,712")],
    cards=[
        card("Issiqxona effekti", "Karbonat angidrid kabi gazlar issiqlikni ushlab qoladi. Havo isiydi, muzliklar eriydi.", 25, "deb ataladigan ushbu gazsimon moddalarning", fig="p025-issiqxona", rule=True),
        card("Ozon qatlami", "U bizni zararli nurdan saqlaydi. Freon gazi uni yemiradi. 1987-yilda Monrealda freon cheklandi.", 26, "hayotning qalqoni hisoblangan ozon qatlamining", rule=True),
        card("Cho‘llashish", "Yer cho‘lga aylanadi. Sabab: daraxt kesish, molni ko‘p boqish, suvni isrof qilish.", 26, "sabablari daraxt va butalarning kesilishi", fig="p026-chollashish", rule=True),
        card("O‘rmonsizlanish", "Oxirgi 100 yilda juda tezlashdi. Yechim: kam kesish, ko‘p ekish.", 26, "o‘rmonlar kesilishini cheklash hamda daraxtlarni", fig="p026-ormonsizlanish", rule=True),
        card("Suv tanqisligi", "Afrika, Osiyoning quruq joylari va O‘zbekistonda suv yetishmaydi.", 26, "Turkmaniston, Qozog‘iston kabi Markaziy Osiyo", fig="p026-chuchuk-suv"),
        card("Yaxshi misollar", "Buyuk Britaniyada o‘rmon 3 barobar ko‘paydi. Orol tubiga daraxt ekilmoqda.", 26, "Orol dengizining qurigan tubini"),
    ],
    examples=[
        ex("Sabab va oqibat", "Zavodlardan gaz ko‘paydi. Nega tog‘dagi muz kamayadi?", ["Gaz issiqlikni ushlaydi.", "Havo isiydi.", "Muz eriydi."], "Havo isigani uchun", 25, "ko‘p yillik muzliklar maydonining qisqarishiga"),
        ex("Nega «global»?", "Freonni bitta davlat to‘xtatsa, yetarlimi?", ["Havo hamma joyda bitta.", "Gaz butun dunyoga tarqaladi.", "Hamma birga to‘xtatishi kerak."], "Yo‘q, hamma davlat kerak", 26, "bitimga jahondagi aksariyat mamlakatlar qo‘shilgan"),
    ],
    qs=[
        ch("Ozon qatlamini nima yemiradi?", ["Freon", "Kislorod", "Suv bug‘i"], ["Freon — sovitkichlarda ishlatilgan gaz."], 26, "birikmalar (freonlar)ning ko‘p chiqarib"),
        ch("Havo isishiga qaysi gaz sabab?", ["Karbonat angidrid", "Kislorod", "Azot"], ["U issiqlikni ushlab qoladi."], 25, "karbonat angidrid (CO,)"),
        ch("Cho‘llashishni nima tezlashtiradi?", ["Molni tartibsiz boqish", "Daraxt ekish", "Suvni tejash"], ["Mol o‘tni yeb bitiradi.", "Yer ochilib qoladi."], 26, "chorva mollarining tartibsiz boqilishi"),
        ch("Monreal bitimi nima haqida?", ["Freonni cheklash", "O‘rmon ekish", "Baliq ovlash"], ["1987-yil, Kanada."], 26, "Kanadaning Monreal shahrida 1987-yili"),
        ch("17-iyun qanday kun?", ["Cho‘llashishga qarshi kurash kuni", "Suv kuni", "Yer kuni"], ["1995-yildan beri nishonlanadi."], 26, "har yili 17-iyun Butunjahon cho‘llashish"),
        ch("Qaysi ish oqilona foydalanish?", ["Kesilgan o‘rniga daraxt ekish", "Oqava suvni daryoga quyish", "Dalani haddan ortiq sug‘orish"], ["Boylikni qayta tiklash kerak."], 25, "muhofaza qilish va qayta tiklashga"),
    ])
sys.exit(finish())
