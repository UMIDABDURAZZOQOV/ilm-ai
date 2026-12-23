import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B, B5 = "geografiya-6/", "geografiya-5/"
start("geo-uz-g6-p1", 2, "Okeanlar tabiati", "grade6/g6p1-ch02-okeanlar.json", first=13)

lesson("Dunyo okeani va uning qismlari",
    figures=[ours(B + "m-okeanlar.webp"), pic(B + "p032-okeanlar-yarimshari.webp", 32, "64,415,186,536", raw=True),
             table("dengiz", ["Dengiz turi", "Misol"], [["Materiklar orasidagi", "O‘rta dengiz, Karib dengizi"], ["Ichki", "Boltiq, Qora dengiz"], ["Chekka", "Bering, Arabiston dengizi"]])],
    cards=[
        card("Yaxlit suv qobig‘i", "Dunyo okeani 361 mln km² joyni egallaydi. Shimoliy yarimsharning 61 % i, janubiy yarimsharning 81 % i suv. Okeanlar yarimsharida esa 90,5 % suv.", 32, "Dunyo okeani Yer sharining 361 mln kv km", fig="p032-okeanlar-yarimshari"),
        card("Dengizlar", "Dengiz okeandan quruqlik, orol yoki suvosti ko‘tarilmasi bilan ajraladi. Uch turi bor: materiklar orasidagi, ichki va chekka dengizlar.", 33, "3) chekka dengizlar", fig="dengiz"),
        card("Qo‘ltiq va bo‘g‘iz", "Qo‘ltiq — okeanning quruqlikka kirgan qismi: Bengaliya, Meksika, Gudzon. Bo‘g‘iz — suvlarni qo‘shib turadigan tor joy: Dreyk, Mozambik, Gibraltar.", 33, "turadigan kambar suv bo‘g‘iz deyiladi", fig="m-okeanlar"),
        card("Nechta dengiz bor?", "Dunyo okeanida 67 ta dengiz bor. Kaspiy va Orol quruqlik ichida, aslida ular ko‘l, lekin dengiz deb ataladi.", 34, "Dunyo okeanida jami 67 ta, quruqlikda esa 2 ta"),
        card("Okeanni kim o‘rgangan?", "Magellan, Kolumb, Kuk kabi dengizchilar suzib o‘rgangan. «Chellenjer» kemasi ekspeditsiyasi okean faniga asos solgan. 1960-yilda Jan Pikar Mariana cho‘kmasiga tushgan.", 33, "1960- yilda fransuz Jan Pikar Mariana"),
    ],
    examples=[
        ex("Bo‘g‘izni topamiz", "Afrika va Madagaskar orasidagi suv qanday nomlanadi?", ["Orol va materik orasidagi tor suv — bo‘g‘iz.", "Xaritada 3-raqam — Mozambik."], "Mozambik bo‘g‘izi", 33, "turadigan kambar suv bo‘g‘iz deyiladi", fig="m-okeanlar"),
        ex("Dengizmi, ko‘lmi?", "Kaspiy nega haqiqiy dengiz emas?", ["Dengiz okeanning bir qismi.", "Kaspiy okean bilan tutashmagan."], "Okean bilan tutashmagani uchun ko‘l", 34, "Dunyo okeanida jami 67 ta, quruqlikda esa 2 ta"),
    ],
    qs=[
        ch("Qaysi yarimsharda suv ko‘proq?", ["Janubiy", "Shimoliy", "Ikkalasida teng"], ["Shimoliyda 61 %, janubiyda 81 %.", "Janubiy yarimsharda ko‘proq."], 32, "yarimsharda 81 % ini qoplagan"),
        ch("Bengaliya, Meksika va Gudzon — bular nima?", ["Qo‘ltiqlar", "Bo‘g‘izlar", "Orollar", "Cho‘kmalar"], ["Ular okeanning quruqlikka kirgan qismlari.", "Bular — qo‘ltiqlar."], 33, "Bengaliya, Meksika, Gudzon", fig="m-okeanlar"),
        ch("Xaritada 1-raqam Janubiy Amerika va Antarktida orasida turibdi. Bu qaysi bo‘g‘iz?", ["Dreyk", "Gibraltar", "Bering", "Mozambik"], ["Gibraltar — Yevropa va Afrika orasida.", "Janubiy Amerika janubida — Dreyk."], 33, "Dreyk, Mo- zambik", fig="m-okeanlar"),
        ch("Bering dengizi qaysi turga kiradi?", ["Chekka", "Ichki", "Materiklar orasidagi"], ["U quruqlik chetida, okeanga ochiq.", "Bunday dengiz chekka dengiz."], 33, "3) chekka dengizlar", fig="dengiz"),
        num("Dunyo okeanida nechta dengiz bor?", "67", ["Quruqlikdagi ikkitasi — Kaspiy va Orol — alohida.", "Okeanda 67 ta."], 34, "Dunyo okeanida jami 67 ta, quruqlikda esa 2 ta"),
        ch("Mariana cho‘kmasiga 1960-yilda kim tushgan?", ["Jan Pikar", "Magellan", "Kolumb"], ["Magellan va Kolumb bir necha asr oldin yashagan.", "1960-yilda — Jan Pikar."], 33, "1960- yilda fransuz Jan Pikar Mariana"),
    ])

lesson("Okean tubi relyefi",
    figures=[pic(B + "p036-okean-tubi.webp", 36, "70,50,452,244", raw=True)],
    cards=[
        card("Tubdagi yotqiziqlar", "Qirg‘oq yaqinida daryo va shamol keltirgan qum-loyqa — terrigen yotqiziqlar, tubning 25 % i. 5000 m dan chuqurda qizil okean gili, 36 % i.", 35, "Terrigen yotqiziqlar Dunyo okeanining 25 % ini qoplaydi"),
        card("Relyef shakllari", "Qirg‘oqdan ichkariga: materik sayozligi, materik yonbag‘ri, materik etagi, okean tagi. Eng chuqur joylar — cho‘kmalar.", 36, "Okean tubida materik sayozligi, materik yonbag‘ri", fig="p036-okean-tubi"),
        card("O‘rta okean tizmalari", "Okean o‘rtasidan suvosti tog‘lari o‘tadi. Ularning umumiy uzunligi 60 ming km dan ortiq, u barcha okeanlarni kesib o‘tadi.", 36, "u barcha okeanlarni kesib o‘tgan", fig="p036-okean-tubi"),
        card("Okean havzalari", "Beshta havza bor: Tinch, Atlantika, Hind, Shimoliy Muz va berk havza. Daryo qaysi okeanga quyilsa, shu havzaga kiradi. Amudaryo — berk havzada.", 36, "Daryo qaysi havzaga o‘z suvini quysa"),
    ],
    examples=[
        ex("Havzani aniqlaymiz", "Nil O‘rta dengizga quyiladi. U qaysi okean havzasida?", ["O‘rta dengiz Gibraltar orqali Atlantikaga tutashgan.", "Demak, Atlantika havzasi."], "Atlantika okeani havzasi", 36, "Daryo qaysi havzaga o‘z suvini quysa"),
        ex("Yotqiziqni topamiz", "Olimlar 5500 m chuqurlikdan qizg‘ish loy olishdi. Bu nima?", ["Qirg‘oqda qum-loyqa bo‘ladi.", "5000 m dan chuqurda okean gili yotadi."], "Okean gili", 35, "U okeanning 5 000 m dan chuqur qismlarida bo‘ladi"),
    ],
    qs=[
        ch("Qirg‘oqqa eng yaqin relyef shakli qaysi?", ["Materik sayozligi", "Okean tagi", "O‘rta okean tizmasi", "Cho‘kma"], ["U eng sayoz qism.", "Bu — shelf, materik sayozligi."], 36, "Okean tubida materik sayozligi, materik yonbag‘ri", fig="p036-okean-tubi"),
        ch("O‘rta okean tizmalari qayerda uchraydi?", ["Barcha okeanlarda", "Faqat Tinch okeanda", "Faqat qutblarda"], ["Ular 60 ming km ga cho‘zilgan.", "Barcha okeanlarni kesib o‘tadi."], 36, "u barcha okeanlarni kesib o‘tgan"),
        ch("Terrigen yotqiziqlar qayerdan keladi?", ["Quruqlikdan", "Kosmosdan", "Okean o‘rtasidan"], ["«Terra» — yer.", "Ularni daryo va shamol quruqlikdan keltiradi."], 35, "Terrigen yotqiziqlar Dunyo okeanining 25 % ini qoplaydi"),
        ch("Daryoning qaysi havzaga tegishliligi nimaga bog‘liq?", ["Suvi qayerga quyilishiga", "Uzunligiga", "Suvining rangiga"], ["Daryo oxir-oqibat okeanga yoki ko‘lga boradi.", "Shu joy uning havzasini belgilaydi."], 36, "Daryo qaysi havzaga o‘z suvini quysa"),
        num("Dunyo tabiiy xaritasida nechta havza ajratiladi?", "5", ["To‘rt okean havzasi va berk havza.", "4 + 1 = 5."], 36, "Dunyoning tabiiy xaritasida beshta havzani"),
        ch("Okeanning eng chuqur joyi nima deyiladi?", ["Cho‘kma", "Shelf", "Tizma"], ["Shelf sayoz, tizma — ko‘tarilgan joy.", "Eng chuquri — cho‘kma."], 36, "chuqur cho‘kmalar", fig="p036-okean-tubi"),
    ])

lesson("Okean suvining sho‘rligi va harorati",
    figures=[table("shor", ["Joy", "Sho‘rligi"], [["Fin qo‘ltig‘i", "2 ‰"], ["Ekvator", "34–35 ‰"], ["O‘rtacha okean", "35 ‰"], ["Atlantika tropigi", "37,9 ‰"], ["Qizil dengiz", "42 ‰"]]), ours(B + "m-okeanlar.webp")],
    cards=[
        card("Promille nima?", "Sho‘rlik promille (‰) bilan o‘lchanadi: 1 litr suvda necha gramm tuz borligi. 1 g dan kam bo‘lsa, suv chuchuk hisoblanadi.", 37, "1 grammdan kam bo‘lsa, chuchuk"),
        card("Nega har xil?", "Tropikda issiq va yog‘in kam — suv bug‘lanadi, sho‘rlik ortadi. Ekvatorda yomg‘ir ko‘p — sho‘rlik kamroq. Eng sho‘ri — Qizil dengiz, 42 ‰.", 37, "Ekvatorial zonaga (34 — 35", fig="shor"),
        card("Yuza harorati", "Okean yuzasining o‘rtacha harorati 17,54 °C. Ekvatorga yaqin joyda 27–28 °C, qutbda −1…−2 °C. Eng issiq suv — Fors qo‘ltig‘ida.", [37, 38], ["ning o‘rtacha yillik harorati 17,54 °C ga teng", "Dunyo okeanining eng issiq suvi Fors qo‘ltig‘ida"], fig="m-okeanlar"),
        card("Chuqurlikda", "1000 m dan chuqurda suv deyarli hamma joyda 2–3 °C. Okean suvi −2 °C da muzlaydi.", 38, "Okean suvlari –2 °C da muzlaydi"),
    ],
    examples=[
        ex("Qaysi suv sho‘rroq?", "5 litr okean suvida 185 g tuz bor. Sho‘rligi qancha?", ["1 litrga: 185 : 5 = 37 g.", "Demak, 37 ‰."], "37 ‰", 37, "1 litr suvda erigan moddalar"),
        ex("Fin qo‘ltig‘i", "Fin qo‘ltig‘ida sho‘rlik nega atigi 2 ‰?", ["Unga ko‘p daryo quyiladi, bug‘lanish kam.", "Chuchuk suv sho‘r suvni suyultiradi."], "Daryo suvi ko‘p, bug‘lanish kam", 37, "dengizlarda 2 ‰ dan (Fin qo‘ltig‘i)", fig="shor"),
    ],
    qs=[
        ch("Eng sho‘r dengiz qaysi?", ["Qizil dengiz", "Boltiq dengizi", "Bering dengizi"], ["U issiq cho‘llar orasida, daryo quyilmaydi.", "Sho‘rligi 42 ‰."], 37, "42‰ gacha (Qizil dengiz)", fig="shor"),
        num("3 litr okean suvida 105 g tuz bor. Sho‘rligi necha ‰?", "35", ["1 litrdagi tuzni topamiz.", "105 : 3 = 35."], 37, "1 litr suvda erigan moddalar", unit="‰", variant=True),
        ch("Okean suvi necha darajada muzlaydi?", ["−2 °C", "0 °C", "+4 °C"], ["Chuchuk suv 0 °C da muzlaydi.", "Tuz tufayli okean suvi −2 °C da muzlaydi."], 38, "Okean suvlari –2 °C da muzlaydi"),
        ch("Ekvatorda sho‘rlik tropikdagidan nega past?", ["Yomg‘ir ko‘p yog‘adi", "Suv muzlaydi", "Quyosh yo‘q"], ["Yomg‘ir — chuchuk suv.", "U okean suvini suyultiradi."], 37, "Ekvatorial zonaga (34 — 35"),
        ch("3000 m chuqurlikda suv harorati taxminan qancha?", ["2–3 °C", "17–18 °C", "27–28 °C"], ["Quyosh nuri u yerga yetmaydi.", "1000 m dan chuqurda 2–3 °C."], 38, "2 — 3 °C atrofida"),
        ch("Eng issiq okean suvi qayerda?", ["Fors qo‘ltig‘ida", "Gudzon qo‘ltig‘ida", "Dreyk bo‘g‘izida"], ["U issiq cho‘llar orasidagi sayoz qo‘ltiq.", "Bu — Fors qo‘ltig‘i."], 38, "Dunyo okeanining eng issiq suvi Fors qo‘ltig‘ida"),
    ])

lesson("Okean oqimlari va to‘lqinlar",
    figures=[ours(B + "m-oqimlar.webp")],
    cards=[
        card("Okean oqimi", "Katta suv massasining uzoqqa yo‘nalgan harakati — okean oqimi. Uni asosan doimiy shamollar hosil qiladi.", 38, "Bir tomonga esadigan shamollar ta‘sirida okean suvining"),
        card("Iliq va sovuq oqimlar", "Iliq oqim ekvatordan qutbga, sovuq oqim qutbdan ekvatorga boradi. Golfstrim va Kurosio — iliq, Peru va Kanar — sovuq.", 38, "Okean oqimlari haroratiga ko‘ra iliq va sovuq", fig="m-oqimlar"),
        card("Qalqish", "Oy va Quyosh suvni tortadi. Shuning uchun suv sutkada ikki marta ko‘tarilib, ikki marta pasayadi. Ochiq okeanda 1–2 m.", 38, "Quyosh va Oyning tortish kuchi ta‘sirida"),
        card("To‘lqin va sunami", "Shamol to‘lqini odatda 4 m gacha. Sunami zilzila va suvosti vulqonidan hosil bo‘ladi. U soatiga 700–800 km tezlikda yuradi, qirg‘oqda 10 m, ba’zan 50 m ga ko‘tariladi.", [38, 39], ["sunami (yaponcha", "Tezligi soatiga 700 — 800 km"]),
    ],
    examples=[
        ex("Sunami qachon keladi?", "Zilzila qirg‘oqdan 1600 km uzoqda bo‘ldi. Sunami 800 km/soat tezlikda. Qachon yetib keladi?", ["Vaqt = masofa : tezlik.", "1600 : 800 = 2 soat."], "2 soatdan keyin", 39, "Tezligi soatiga 700 — 800 km"),
        ex("Iliqmi yoki sovuq?", "Oqim Antarktida tomondan ekvatorga qarab oqadi. U qanday oqim?", ["Qutbdan kelgan suv sovuq.", "Demak, sovuq oqim."], "Sovuq oqim", 38, "Qutblardan ekvator tomon", fig="m-oqimlar"),
    ],
    qs=[
        ch("Qaysi oqim iliq?", ["Golfstrim", "Peru", "Kanar", "Bengela"], ["Xaritada iliq oqimlar qizil.", "Golfstrim qizil chiziq bilan ko‘rsatilgan."], 38, "Okean oqimlari haroratiga ko‘ra iliq va sovuq", fig="m-oqimlar"),
        ch("Qalqishga nima sabab bo‘ladi?", ["Oy va Quyoshning tortishi", "Vulqon", "Baliqlar harakati"], ["Suv sutkada ikki marta ko‘tariladi.", "Uni Oy va Quyosh tortadi."], 38, "Quyosh va Oyning tortish kuchi ta‘sirida"),
        ch("Sunami nimadan hosil bo‘ladi?", ["Zilzila va suvosti vulqonidan", "Kuchli yomg‘irdan", "Oy tutilishidan"], ["Tub birdan silkinadi.", "Suvga katta kuch uzatiladi."], 38, "sunami (yaponcha"),
        num("Sunami 700 km/soat tezlikda yuradi. 2100 km ni necha soatda o‘tadi?", "3", ["Masofa : tezlik.", "2100 : 700 = 3."], 39, "Tezligi soatiga 700 — 800 km", unit="soat", variant=True),
        ch("Peru oqimi qaysi materik qirg‘og‘ida?", ["Janubiy Amerika", "Afrika", "Avstraliya"], ["Xaritadan Peru yozuvini toping.", "U Janubiy Amerikaning g‘arbida."], 38, "Okean oqimlari haroratiga ko‘ra iliq va sovuq", fig="m-oqimlar"),
        ch("Okean oqimlarini asosan nima harakatlantiradi?", ["Doimiy shamollar", "Kemalar", "Yulduzlar"], ["Shamol yuza suvni suradi.", "Bir tomonga esuvchi doimiy shamollar oqim hosil qiladi."], 38, "Bir tomonga esadigan shamollar ta‘sirida okean suvining"),
    ])

lesson("Okean iqlimga qanday ta’sir qiladi?",
    figures=[pic(B + "p040-suv-aylanishi.webp", 40, "64,49,206,159", raw=True), ours(B + "m-oqimlar.webp")],
    cards=[
        card("Issiqlik ombori", "Quyoshdan kelgan issiqlikning 70 % ini okean yutadi va asta-sekin havoga beradi. Shuning uchun u Yerni «isitib» turadi.", 39, "issiqlikning 70 % ini yutadi", fig="p040-suv-aylanishi"),
        card("Nam manbai", "Okeandan suv bug‘lanadi va quruqlikka yog‘in beradi. Okean ustidagi havo — dengiz havosi, quruqlik ustidagisi — kontinental havo.", 40, "hosil bo‘lsa, kontinental havo massalari deb", fig="p040-suv-aylanishi"),
        card("Oqimlar ishi", "Iliq oqim qirg‘oqqa issiq va nam olib keladi. Sovuq oqim yonida yog‘in kam bo‘ladi, cho‘l paydo bo‘lishi mumkin.", 40, "vuq dengiz oqimlari issiqlik va sovuqlikni", fig="m-oqimlar"),
        card("Tayfun va sohil hayoti", "Tayfunlar 5–20° kengliklarda, iliq okean ustida tug‘iladi. Dunyo aholisining 27 % i qirg‘oqqa 50 km gacha yaqin yashaydi.", 40, "Quyun (tayfun) va bo‘ronlar ikkala yarimsharning"),
    ],
    examples=[
        ex("Namib cho‘li", "Afrikaning janubi-g‘arbida okean bor, lekin cho‘l. Nega?", ["Qirg‘oqda sovuq Bengela oqimi o‘tadi.", "Sovuq havo ko‘tarilmaydi, yog‘in bo‘lmaydi."], "Sovuq oqim tufayli", 40, "vuq dengiz oqimlari issiqlik va sovuqlikni", fig="m-oqimlar"),
        ex("Qaysi havo namroq?", "Hind okeani ustidan va Gobi cho‘li ustidan kelgan havo. Qaysi biri nam?", ["Okean ustida suv bug‘lanadi.", "Cho‘l ustida nam yo‘q."], "Okeandan kelgani", 40, "hosil bo‘lsa, kontinental havo massalari deb"),
    ],
    qs=[
        num("Okean Yerga kelgan Quyosh issiqligining necha foizini yutadi?", "70", ["U issiqlik omboriga o‘xshaydi.", "70 % ini yutadi."], 39, "issiqlikning 70 % ini yutadi", unit="%"),
        ch("Okean yuzasida hosil bo‘lgan havo nima deyiladi?", ["Dengiz havo massasi", "Kontinental havo massasi", "Qutb havosi"], ["Quruqlik ustidagisi — kontinental.", "Okean ustidagisi — dengiz havosi."], 40, "hosil bo‘lsa, kontinental havo massalari deb"),
        ch("Tayfunlar qayerda hosil bo‘ladi?", ["5–20° kengliklardagi okean ustida", "Qutblarda", "Cho‘llar ustida"], ["Ularga iliq suv kerak.", "Bu ekvatorga yaqin kengliklar."], 40, "Quyun (tayfun) va bo‘ronlar ikkala yarimsharning"),
        ch("Sovuq oqim yonidagi qirg‘oqda ko‘pincha nima bo‘ladi?", ["Yog‘in kam, quruq", "Yog‘in juda ko‘p", "Doim qor"], ["Sovuq suv ustidagi havo ko‘tarilmaydi.", "Bulut hosil bo‘lmaydi, yog‘in kam."], 40, "vuq dengiz oqimlari issiqlik va sovuqlikni"),
        ch("Yevropaning g‘arbi nega qishda iliq?", ["Iliq Golfstrim oqimi ta’sirida", "Ekvatorga yaqin", "Vulqonlar ko‘p"], ["Xaritada iliq oqim Yevropaga boradi.", "Bu — Golfstrim va uning davomi."], 40, "vuq dengiz oqimlari issiqlik va sovuqlikni", fig="m-oqimlar"),
        ch("Okean-atmosfera-quruqlik tizimini nima harakatlantiradi?", ["Quyosh energiyasi", "Oy nuri", "Baliqlar"], ["Suvni Quyosh isitib, bug‘latadi.", "Asosiy kuch — Quyosh energiyasi."], 39, "laydigan qudratli kuch quyosh energiyasidir", fig="p040-suv-aylanishi"),
    ])

lesson("Okean boyliklari va ularni asrash",
    figures=[table("hayot", ["Guruh", "Qanday yashaydi", "Misol"], [["Plankton", "Oqim bilan suzib yuradi", "Mayda suvo‘t va qisqichbaqalar"], ["Nekton", "O‘zi erkin suzadi", "Baliq, kit"], ["Bentos", "Suv tubida yashaydi", "Dengiz yulduzi"]]), ours(B + "m-okeanlar.webp")],
    cards=[
        card("Okean hayoti", "Okeanda 160 ming hayvon va 10 ming atrofida o‘simlik turi bor. Eng kattasi — 150 tonnalik ko‘k kit.", 41, "Hozir Dunyo okeanida 160 ming hayvon turi"),
        card("Uch guruh", "Plankton oqim bilan suzadi, nekton o‘zi suzadi, bentos tubda yashaydi.", 41, "Nektonlar — erkin ko‘chib yuruvchi", fig="hayot"),
        card("Neft, gaz va minerallar", "Okean tubidan neft, gaz, tuz, magniy va boshqa boyliklar olinadi. Neft va gaz eng ko‘p Fors ko‘rfazida, shuningdek Shimoliy dengiz va Meksika qo‘ltig‘ida.", 41, "Fors ko‘rfazidan, shuningdek", fig="m-okeanlar"),
        card("Dengiz transporti", "Savdo yuklarining 60 % dan ortig‘i kemada tashiladi — bu eng arzon yo‘l. 2700 dan ortiq port-shahar bor.", 42, "tashishning 60 % dan ortig‘i dengiz transporti orqali"),
        card("Okeanni asrash", "Neft tashiydigan tanker halokatga uchrasa, qush va baliqlar nobud bo‘ladi. Okeanni xalqaro tashkilotlar birga himoya qiladi.", 42, "tankerlar halokatga uchrab"),
    ],
    examples=[
        ex("Qaysi guruh?", "Delfin, dengiz yulduzi va mayda suvo‘t qaysi guruhga kiradi?", ["Delfin o‘zi suzadi — nekton.", "Dengiz yulduzi tubda — bentos.", "Mayda suvo‘t oqim bilan — plankton."], "Nekton, bentos, plankton", 41, "Nektonlar — erkin ko‘chib yuruvchi", fig="hayot"),
        ex("Oqsil manbai", "Okean biologik boyligining 2 % idan foydalanilsa ham, bu nima beradi?", ["Baliq — oqsil manbai.", "Odamlar yeydigan oqsilning 20 % i."], "Dunyodagi oqsilning 20 % ini", 41, "moddalarning 20 % ini tashkil etadi"),
    ],
    qs=[
        ch("Suv tubida yashaydigan organizmlar nima deyiladi?", ["Bentos", "Nekton", "Plankton"], ["Nekton suzadi, plankton oqadi.", "Tubdagilar — bentos."], 41, "bentos organizmlar", fig="hayot"),
        ch("Kitlar qaysi guruhga kiradi?", ["Nekton", "Plankton", "Bentos"], ["Kit o‘zi erkin suzadi.", "Bunday organizm — nekton."], 41, "Nektonlar — erkin ko‘chib yuruvchi", fig="hayot"),
        ch("Okeandan neft va gaz eng ko‘p qayerda olinadi?", ["Fors ko‘rfazida", "Dreyk bo‘g‘izida", "Mariana cho‘kmasida"], ["U Arabiston yarimoroli yonida.", "Bu — Fors ko‘rfazi."], 41, "Fors ko‘rfazidan, shuningdek"),
        ch("Eng arzon transport turi qaysi?", ["Dengiz", "Havo", "Avtomobil"], ["Bitta kema minglab tonna yuk oladi.", "Shuning uchun dengiz transporti arzon."], 42, "Dunyo okeani eng muhim va arzon dengiz transporti"),
        ch("Tanker halokati nega xavfli?", ["Neft suvga to‘kilib, jonzotlarni nobud qiladi", "Suv muzlab qoladi", "Okean qurib qoladi"], ["Tanker neft tashiydi.", "To‘kilgan neft suv yuzini qoplaydi."], 42, "tankerlar halokatga uchrab"),
        ch("Planktonga nima xos?", ["Oqimga qarshi suza olmaydi", "Suv tubini kovlaydi", "Quruqlikda yashaydi"], ["Plankton juda mayda.", "Uni suv oqimi olib yuradi."], 41, "planktonlar suv oqimlariga qarshilik", fig="hayot"),
    ])
sys.exit(finish())
