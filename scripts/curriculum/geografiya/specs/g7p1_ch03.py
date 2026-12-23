import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-7/"
start("geo-uz-g7-p1", 3, "Dunyo okeani", "grade7/g7p1-ch03-dunyo-okeani.json", first=18)
def P(name, page, box): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True)
C = "|0,0,0,-14"

lesson("Dunyo okeani va to‘rt okean",
    figures=[P("yarimsharlar-suvi", 36, "r1+r2"), P("okean-va-dengizlar", 37, "r2" + C), P("materik-okean-yarimshari", 37, "r1+r3"), P("tort-okean", 37, "r4"), ours("geografiya-6/m-okeanlar.webp")],
    cards=[
        card("Bitta katta suv", "Yer sharidagi uzluksiz suv qobig‘i — Dunyo okeani. Maydoni 361 mln km².", 36, "uzluksiz suvli qobig‘i dunyo okeani", fig="m-okeanlar", rule=True),
        card("Janubda suv ko‘p", "Suv Shimoliy yarimsharning 61 foizini, Janubiy yarimsharning 81 foizini qoplagan.", 36, "Suv Yer yuzasining Shimoliy yarimsharda 61% ini", fig="p036-yarimsharlar-suvi"),
        card("To‘rt okean", "Tinch, Atlantika, Hind va Shimoliy Muz. Ba’zi olimlar beshinchi — Janubiy okeanni ham ajratadi.", 36, "yilda 4 ta alohida okean ajratildi", fig="p037-tort-okean"),
        card("Yana ikki yarimshar", "Yerni «materiklar yarimshari» va «okeanlar yarimshari»ga ham bo‘lish mumkin. Ikkinchisining 90,5 foizi suv.", 36, "Okeanlar yarimsharida Yer yuzining 90,5% qismini", fig="p037-materik-okean-yarimshari"),
        card("Havza", "Daryo suvini qaysi okeanga quysa, o‘sha okean havzasiga kiradi. Okeanga yetmasa — berk havza.", 37, "Daryo qaysi havzaga o‘z suvini quysa", fig="p037-okean-va-dengizlar", rule=True),
    ],
    examples=[
        ex("Amudaryo qaysi havzada?", "Amudaryo Orol tomon oqadi. Orol okeanga ulanmagan. Havzasi qaysi?", ["Suv okeanga yetmaydi."], "Berk havza", 37, "Shimoliy Muz okeani havzalari va berk havzalardir"),
        ex("Quruqlik ulushi", "Janubiy yarimsharning 81 foizi suv. Quruqlik necha foiz?", ["100 − 81 = 19."], "19 foiz", 36, "Janubiy yarimsharda 81% ini qoplagan", fig="p036-yarimsharlar-suvi"),
    ],
    qs=[
        num("Shimoliy yarimsharning 61 foizi suv. Quruqlik necha foiz?", "39", ["100 − 61.", "39."], 36, "Suv Yer yuzasining Shimoliy yarimsharda 61% ini", unit="%", variant=True),
        ch("Hozir odatda nechta okean ajratiladi?", ["4 ta", "2 ta", "7 ta"], ["Tinch, Atlantika, Hind, Shimoliy Muz.", "4 ta."], 36, "yilda 4 ta alohida okean ajratildi", fig="m-okeanlar"),
        ch("Eng katta okean qaysi?", ["Tinch", "Hind", "Shimoliy Muz"], ["Rasmda eng katta shakl.", "Tinch okean."], 36, "Tinch, Atlantika, Hind va Shimoliy Muz okeanlari", fig="p037-tort-okean"),
        ch("Boltiq va Qora dengiz qaysi okeanga kiradi?", ["Atlantika", "Hind", "Tinch"], ["Xaritada 1 va 14-raqamlar.", "Atlantika."], 37, "Atlantika okeani dengizlari: 1. Boltiq", fig="p037-okean-va-dengizlar"),
        ch("Berk havza nima?", ["Suvi okeanga yetmaydigan havza", "Muzlagan okean", "Eng chuqur joy"], ["Masalan, Orol va Kaspiy havzasi.", "Okeanga yetmaydigan havza."], 37, "Shimoliy Muz okeani havzalari va berk havzalardir"),
        ch("«Dunyo okeani» atamasini kim kiritgan?", ["Y. M. Shokalskiy", "Magellan", "Beruniy"], ["1917-yil.", "Shokalskiy."], 36, "yil Y. M. Shokalskiy kiritdi"),
    ])

lesson("Dengiz, qo‘ltiq, bo‘g‘iz",
    figures=[P("dengiz-turi-1", 38, "r1"), P("dengiz-turi-3", 38, "r4"), P("mozambik", 38, "r3" + C), P("qizil-dengiz", 38, "r5" + C), P("qora-dengiz", 38, "r6" + C), P("arabiston-dengizi", 38, "r7" + C),
             table("turlar", ["Dengiz turi", "Misol"], [["Materiklar orasidagi", "O‘rta, Qizil"], ["Materik ichkarisidagi", "Qora, Azov"], ["Chekka", "Arabiston, Bering"]])],
    cards=[
        card("Dengiz", "Okeanning bir qismi. Uni quruqlik, orollar yoki suv ostidagi tog‘lar ajratib turadi.", 38, "ular Dunyo okeanidan quruqlik yoki orollar", rule=True),
        card("Uch xil dengiz", "Materiklar orasidagi, materik ichkarisidagi va chekka.", 38, "xususiyatiga qarab 3 turga bo‘linadi", figs=["turlar", "p038-qizil-dengiz", "p038-qora-dengiz", "p038-arabiston-dengizi"]),
        card("Qo‘ltiq", "Okeanning quruqlikka kirib turgan qismi. Eng kattalari: Bengaliya, Meksika, Gudzon.", 38, "quruqlik ichkarisiga kirib turgan qismi qo‘ltiq", rule=True),
        card("Qo‘ltiq turlari", "Laguna — ko‘rfazni qum ajratgan sayoz suv. Liman — daryo og‘zini suv bosgan joy. Fyord — muz o‘ygan tor va chuqur qo‘ltiq. 1-rasm — laguna, 3-rasm — fyord.", 38, "Qo‘ltiqlarning laguna, liman va fyord", figs=["p038-dengiz-turi-1", "p038-dengiz-turi-3"]),
        card("Bo‘g‘iz", "Ikki suvni tutashtirgan tor suv yo‘li. Mozambik bo‘g‘izi Afrikani Madagaskardan ajratadi.", 38, "bir-biri bilan qo‘shib turadigan kambar suv", fig="p038-mozambik", rule=True),
        card("Okeanni kim o‘rgangan?", "«Chellenjer» kemasi okeanografiyaga asos solgan. 1960-yilda Jak Pikar Mariana cho‘kmasiga tushgan.", 39, "yilda okeanolog Jak Pikar Mariana"),
    ],
    examples=[
        ex("Dengiz turini toping", "Qizil dengiz Afrika bilan Osiyo orasida. U qaysi tur?", ["Ikki qit’a orasida yotibdi."], "Materiklar orasidagi dengiz", 38, "materiklar orasidagi dengizlar", fig="p038-qizil-dengiz"),
        ex("Bo‘g‘izmi yoki qo‘ltiqmi?", "Gibraltar O‘rta dengizni Atlantika bilan tutashtiradi. Bu nima?", ["Ikki suvni qo‘shadi, tor."], "Bo‘g‘iz", 38, "Bularga Dreyk, Mozambik, Gibraltar"),
    ],
    qs=[
        ch("Mozambik bo‘g‘izi qaysi orolni Afrikadan ajratadi?", ["Madagaskarni", "Grenlandiyani", "Yaponiyani"], ["Afrikaning janubi-sharqida.", "Madagaskar."], 38, "Bularga Dreyk, Mozambik, Gibraltar", fig="p038-mozambik"),
        ch("Quruqlik ichiga kirib turgan suv nima deyiladi?", ["Qo‘ltiq", "Bo‘g‘iz", "Orol"], ["Masalan, Meksika.", "Qo‘ltiq."], 38, "quruqlik ichkarisiga kirib turgan qismi qo‘ltiq"),
        ch("Qora dengiz qaysi turga kiradi?", ["Materik ichkarisidagi", "Chekka", "Okean o‘rtasidagi"], ["U deyarli hamma tomondan quruqlik bilan o‘ralgan.", "Materik ichkarisidagi."], 38, "2) materik ichkarisidagi dengizlar", fig="p038-qora-dengiz"),
        ch("Qaysi biri bo‘g‘iz?", ["La-Mansh", "Bengaliya", "Gudzon"], ["Bengaliya, Gudzon — qo‘ltiqlar.", "La-Mansh."], 38, "Bularga Dreyk, Mozambik, Gibraltar"),
        ch("Muz o‘ygan tor qo‘ltiq nima?", ["Fyord", "Liman", "Laguna"], ["Norvegiyada ko‘p.", "Fyord."], 38, "Qo‘ltiqlarning laguna, liman va fyord"),
        ch("Mariana cho‘kmasiga 1960-yilda kim tushgan?", ["Jak Pikar", "Kolumb", "Kuk"], ["U batiskafda tushgan.", "Jak Pikar."], 39, "yilda okeanolog Jak Pikar Mariana"),
    ])

lesson("Okean tubi qanday?",
    figures=[P("okean-tubi", 40, "r1" + C), P("okean-tubi-xaritasi", 41, "r1" + C), P("gavvoslar", 41, "r3"),
             table("pogona", ["Qism", "Chuqurligi"], [["Shelf (materik sayozligi)", "200 m gacha"], ["Materik yonbag‘ri", "3 000 m gacha"], ["Okean tubi (abissal)", "6 000 m gacha"], ["Cho‘kma", "6 000 m dan chuqur"]])],
    cards=[
        card("Suv tagida ham tog‘ bor", "Okean tubi tekis emas: sayozlik, qiya yonbag‘ir, tekislik, tog‘ va cho‘kmalar bor.", 40, "Okean tubida materik sayozligi, materik yonbag‘ri", fig="p040-okean-tubi"),
        card("Chuqurlik pog‘onalari", "Shelf 200 m gacha, yonbag‘ir 3 000 m gacha, tub 6 000 m gacha, undan chuquri — cho‘kma.", 41, "3 000 m gacha, abissal", fig="pogona", rule=True),
        card("O‘rta okean tizmasi", "Yerdagi eng uzun tog‘: 60 ming km dan ortiq. U hamma okeandan o‘tadi.", 40, "uzunligi 60 ming km dan ortiq", fig="p041-okean-tubi-xaritasi"),
        card("Tubdagi cho‘kindi", "Qirg‘oq yaqinida quruqlikdan kelgan (terrigen) jinslar, uzoqda okean loyqasi, eng chuqurda qizil gil.", 40, "quruqlik bilan bog‘liq cho‘kindilar"),
        card("Tubni o‘rganish", "G‘avvoslar sayoz joyni, chuqur apparatlar va exolot chuqur joyni o‘rganadi.", 48, "chuqurligini aniqlashda exolot asbobidan", fig="p041-gavvoslar"),
    ],
    examples=[
        ex("Exolot bilan o‘lchaymiz", "Tovush okean tubiga borib, 4 sekundda qaytdi. Suvda tovush 1 500 m/s yuradi. Chuqurlik?", ["Borishga yarmi — 2 s ketdi.", "2 × 1 500 = 3 000."], "3 000 m", 48, "chuqurligini aniqlashda exolot asbobidan"),
        ex("Qaysi qism?", "Chuqurlik 150 m, baliq ko‘p, neft bor. Bu qayer?", ["200 m dan sayoz."], "Shelf", 40, "materik sayozligi (shelf)ga to‘g‘ri keladi", fig="pogona"),
    ],
    qs=[
        ch("Shelf necha metrgacha davom etadi?", ["200 m", "3 000 m", "6 000 m"], ["Eng sayoz qism.", "200 m."], 40, "200 m chuqurlikka qadar davom etadi", fig="pogona"),
        num("Tovush 2 sekundda qaytdi. Tezligi 1 500 m/s. Chuqurlik necha metr?", "1500", ["Borishga 1 s ketgan.", "1 × 1 500 = 1 500."], 48, "chuqurligini aniqlashda exolot asbobidan", unit="m", variant=True),
        ch("Qizil gil qayerda to‘planadi?", ["Eng chuqur joylarda", "Qirg‘oqda", "Daryoda"], ["5 000 m dan chuqurda.", "Eng chuqur joylarda."], 40, "5 000 m dan chuqur qismlarida bo‘ladi"),
        ch("Terrigen cho‘kindi qayerdan keladi?", ["Quruqlikdan", "Koinotdan", "Baliqlardan"], ["«Terra» — yer.", "Uni daryolar quruqlikdan olib keladi."], 40, "quruqlik bilan bog‘liq cho‘kindilar"),
        ch("O‘rta okean tizmasi haqida qaysi gap to‘g‘ri?", ["Hamma okeandan o‘tadi", "Faqat Hind okeanida", "Quruqlikda joylashgan"], ["Uzunligi 60 ming km dan ortiq.", "Hamma okeandan o‘tadi."], 40, "u barcha okeanlarni kesib o‘tgan", fig="p041-okean-tubi-xaritasi"),
        ch("Shelfdan keyin nima boshlanadi?", ["Materik yonbag‘ri", "Vulqon oroli", "Cho‘kma"], ["Rasmda suv osti qiyalab ketadi.", "Materik yonbag‘ri."], 41, "Undan pastda qiyaroq materik yonbag‘ri", fig="p040-okean-tubi"),
    ])

lesson("Okean suvi: sho‘rligi va harorati",
    figures=[P("shorlik", 42, "r1" + C), P("suv-harorati", 43, "r1" + C)],
    cards=[
        card("Sho‘rlik promilleda", "1 litr suvda necha gramm tuz bor? Shu son promille (‰) bilan yoziladi. 1 g dan kam bo‘lsa — chuchuk suv.", 42, "miqdori suvning sho‘rlik darajasini", rule=True),
        card("O‘rtacha 35 ‰", "Har litr okean suvida 35 gramm tuz bor.", 42, "suvining o‘rtacha sho‘rligi 35‰", fig="p042-shorlik", rule=True),
        card("Qayerda sho‘rroq?", "Tropikda: suv ko‘p bug‘lanadi, yomg‘ir kam. Ekvatorda yomg‘ir suvni suyultiradi. Qizil dengiz — 42 ‰.", 42, "nisbatan tropik mintaqalarda suvning", fig="p042-shorlik"),
        card("Harorat", "Yuza suvining o‘rtachasi 17,5 °C. Ekvator yaqinida 27–28 °C, qutblarda −1…−2 °C.", 42, "yillik harorati 17,54 °C ga teng", fig="p043-suv-harorati"),
        card("Chuqurda doim sovuq", "1 000 m dan pastda +2…+3 °C. Sho‘r suv 0 da emas, −2 °C da muzlaydi.", 43, "Okean suvlari –2 °C da muzlaydi", rule=True),
    ],
    examples=[
        ex("Qancha tuz qoladi?", "10 litr okean suvi bug‘latildi. Necha gramm tuz qoladi?", ["1 litrda 35 g.", "10 × 35 = 350."], "350 g", 42, "suvining o‘rtacha sho‘rligi 35‰"),
        ex("Boltiq nega chuchukroq?", "Unga ko‘p daryo quyiladi, bug‘lanish kam. Sho‘rlik ko‘pmi yoki kam?", ["Daryo suvi chuchuk — suyultiradi.", "Salqin joyda suv kam bug‘lanadi."], "Kam", 42, "dengizlarda 2‰ dan (Fin qo‘ltig‘i)", fig="p042-shorlik"),
    ],
    qs=[
        num("Sho‘rligi 35 ‰ bo‘lgan 4 litr suvda necha gramm tuz bor?", "140", ["4 × 35.", "140."], 42, "suvining o‘rtacha sho‘rligi 35‰", unit="g", variant=True),
        ch("Qaysi dengiz juda sho‘r?", ["Qizil", "Boltiq", "Shimoliy"], ["Issiq, daryo quyilmaydi.", "Qizil dengiz — 42 ‰."], 42, "42‰ gacha (Qizil dengiz)"),
        ch("Okean suvi necha darajada muzlaydi?", ["−2 °C", "0 °C", "+4 °C"], ["Tuz muzlashga xalaqit beradi.", "−2 °C."], 43, "Okean suvlari –2 °C da muzlaydi"),
        ch("Ekvatorda suv nega tropikdagidan kamroq sho‘r?", ["Yomg‘ir ko‘p yog‘adi", "Suv muzlaydi", "Baliq ko‘p"], ["Yomg‘ir suvi chuchuk.", "Yomg‘ir suvni suyultiradi."], 42, "nisbatan tropik mintaqalarda suvning", fig="p042-shorlik"),
        ch("2 000 m chuqurlikda harorat qancha?", ["+2…+3 °C", "+25 °C", "−20 °C"], ["Quyosh nuri yetmaydi.", "+2…+3 °C."], 43, "chuqurda, o‘rta hisobda +2"),
        ch("Eng iliq yuza suv qaysi kenglikda?", ["Ekvator yaqinida", "Qutb doirasida", "60° kenglikda"], ["Quyosh tik turadi.", "Ekvator yaqinida."], 42, "yuza suvining o‘rtacha harorati +27", fig="p043-suv-harorati"),
    ])

lesson("Okean suvi harakatda",
    figures=[P("oqimlar", 43, "r2"), P("atlantika-oqimlari", 48, "r2"), P("qalqish", 44, "r1+r2"), P("sunami-qirgoqda", 44, "r3"), P("sunami", 44, "r4"), ours("geografiya-6/m-oqimlar.webp")],
    cards=[
        card("Uch xil harakat", "Oqim — suv uzoqqa oqadi. Qalqish — ko‘tarilib pasayadi. To‘lqin — shamoldan chayqaladi.", 43, "harakati oqimlar, qalqishlar va to‘lqinlar", rule=True),
        card("Oqimlar", "Ularni doimiy shamollar haydaydi. Ekvatordan iliq, qutbdan sovuq oqim keladi.", 43, "yo‘nalgan gorizontal harakati okean oqimlari", figs=["m-oqimlar", "p043-oqimlar"]),
        card("Eng katta oqim", "G‘arbiy shamollar oqimi — uzunligi 30 ming km.", 44, "G‘arbiy shamollar oqimi (uzunligi 30 ming km)", fig="p048-atlantika-oqimlari"),
        card("Qalqish", "Oy va Quyosh suvni tortadi. Sutkada ikki marta suv ko‘tariladi, ikki marta pasayadi.", 44, "Quyosh va Oyning tortish kuchi ta‘sirida", fig="p044-qalqish", rule=True),
        card("Sunami", "Uni shamol emas, zilzila yoki vulqon hosil qiladi. Ochiq okeanda balandligi 1 m, qirg‘oqda 10 m va undan ham baland.", 44, "zilzila va harakatdagi vulqonlar ta‘sirida", figs=["p044-sunami", "p044-sunami-qirgoqda"], rule=True),
        card("Agar suv birdan chekinsa", "Dengiz to‘satdan orqaga qochsa, bu sunami belgisi. Darrov baland joyga chiqing!", 44, "Lekin qirg‘oqqa kelganda 10 m"),
    ],
    examples=[
        ex("Sunamigacha necha soat?", "Zilzila qirg‘oqdan 1 600 km da bo‘ldi. To‘lqin soatiga 800 km yuradi. Qancha vaqt bor?", ["1 600 : 800 = 2."], "2 soat", 44, "Tezligi soatiga 700–800 km ni tashkil"),
        ex("Oqim va iqlim", "Bir qirg‘oq yonidan iliq, ikkinchisidan sovuq oqim o‘tadi. Qaysi biri iliqroq va yomg‘irliroq?", ["Iliq suv havoni isitadi va ko‘p bug‘lanadi."], "Iliq oqim yonidagi qirg‘oq", 43, "Bu materiklar tabiatining rang-barang", fig="m-oqimlar"),
    ],
    qs=[
        ch("Qalqishga nima sabab?", ["Oy va Quyosh tortishi", "Shamol", "Zilzila"], ["Oy suvni o‘ziga tortadi.", "Oy va Quyosh."], 44, "Quyosh va Oyning tortish kuchi ta‘sirida", fig="p044-qalqish"),
        ch("Sunami nimadan paydo bo‘ladi?", ["Suv osti zilzilasidan", "Kuchli yomg‘irdan", "Oydan"], ["Okean tubi siljib, suvni turtadi.", "Zilzila va vulqondan."], 44, "zilzila va harakatdagi vulqonlar ta‘sirida", fig="p044-sunami"),
        ch("Sunami qirg‘oqqa yaqinlashganda nima bo‘ladi?", ["Sekinlashadi, lekin balandlashadi", "Tezlashadi va pasayadi", "Yo‘qoladi"], ["Rasmda: 835, keyin 50 km/soat.", "Sekinlashib, balandlashadi."], 44, "Ochiq okeanda balandligi 1 m dan oshmaydi", fig="p044-sunami"),
        num("Bir sutkada suv necha marta ko‘tariladi?", "2", ["Ikki marta ko‘tariladi, ikki marta pasayadi.", "2."], 44, "ikki marta ko‘tarilib, ikki marta pasayadi"),
        ch("Xaritada qizil strelka qanday oqim?", ["Iliq", "Sovuq", "Daryo"], ["Ko‘k — sovuq.", "Qizil — iliq."], 43, "qizil rangda iliq oqimlar", fig="p043-oqimlar"),
        ch("Qutbdan ekvatorga qanday oqim keladi?", ["Sovuq", "Iliq", "Issiq"], ["Qutb suvi sovuq.", "Sovuq oqim."], 43, "Qutblardan ekvator tomon tub sovuq"),
    ])

lesson("Okean boyliklari va uni asrash",
    figures=[P("okean-organizmlari", 45, "r1" + C), P("neft-platformalari", 46, "r1" + C), P("neft-ifloslanishi", 46, "r2" + C),
             table("guruhlar", ["Guruh", "Qanday yashaydi", "Misol"], [["Plankton", "Oqim bilan suzadi", "Mayda suvo‘tlar"], ["Nekton", "O‘zi erkin suzadi", "Baliq, kit, delfin"], ["Bentos", "Tubda yashaydi", "Qisqichbaqa, marjon"]])],
    cards=[
        card("Uch guruh", "Plankton suv bilan oqadi, nekton o‘zi suzadi, bentos tubda yashaydi.", 45, "Nektonlar — erkin ko‘chib yuruvchi", figs=["p045-okean-organizmlari", "guruhlar"], rule=True),
        card("Okean boqadi", "Biologik boyligining atigi 2 foizi ishlatiladi, lekin u odamlar yeydigan oqsilning 20 foizini beradi.", 45, "iste‘mol qilinadigan oqsil moddalarning 20% ini"),
        card("Neft va gaz", "Ular shelfdan olinadi. Eng ko‘pi — Fors qo‘ltig‘ida.", 45, "neft va gaz eng ko‘p Fors qo‘ltig‘idan", fig="p046-neft-platformalari"),
        card("Arzon yo‘l", "Savdo yuklarining 60 foizidan ko‘pi dengizda tashiladi. 2 700 dan ortiq port shahar bor.", 46, "60% dan ortig‘i dengiz transporti"),
        card("Neft to‘kilsa — falokat", "Tanker halokatga uchrasa, qush va baliqlar nobud bo‘ladi. Okeanni barcha davlatlar birga asraydi.", 46, "dengiz organizmlariga katta talofat", fig="p046-neft-ifloslanishi"),
    ],
    examples=[
        ex("Qaysi guruh?", "Delfin, marjon, mayda suvo‘t. Guruhlarga ajrating.", ["Delfin o‘zi suzadi — nekton.", "Marjon tubda — bentos, suvo‘t oqadi — plankton."], "Nekton, bentos, plankton", 45, "bentos organizmlar — okean suvlari tubida", fig="guruhlar"),
        ex("Plankton yo‘qolsa?", "Mayda planktonni kichik baliq, uni katta baliq yeydi. Plankton yo‘qolsa nima bo‘ladi?", ["Kichik baliq och qoladi.", "Keyin katta baliq ham."], "Butun oziq zanjiri uziladi", 45, "planktonlar suv oqimlariga qarshilik", fig="p045-okean-organizmlari"),
    ],
    qs=[
        ch("Kit qaysi guruhga kiradi?", ["Nekton", "Plankton", "Bentos"], ["O‘zi erkin suzadi.", "Nekton."], 45, "Nektonlar — erkin ko‘chib yuruvchi", fig="guruhlar"),
        ch("Tubda yashovchilar nima deyiladi?", ["Bentos", "Nekton", "Plankton"], ["Qisqichbaqa, marjon.", "Bentos."], 45, "bentos organizmlar — okean suvlari tubida", fig="p045-okean-organizmlari"),
        ch("Dengizda neft eng ko‘p qayerdan olinadi?", ["Fors qo‘ltig‘idan", "Gudzondan", "Qora dengizdan"], ["Arabiston yarimoroli yonida.", "Fors qo‘ltig‘i."], 45, "neft va gaz eng ko‘p Fors qo‘ltig‘idan"),
        ch("Tanker nima tashiydi?", ["Neft", "Odam", "Baliq"], ["U maxsus kema.", "Neft."], 46, "maxsus kema — tankerlar", fig="p046-neft-ifloslanishi"),
        ch("Dengiz transportining afzalligi nima?", ["Arzon", "Eng tez", "Faqat qishda ishlaydi"], ["Bitta kema juda ko‘p yuk oladi.", "Arzon."], 46, "muhim va arzon dengiz transporti"),
        ch("Qaysi boylik biologik?", ["Baliq", "Neft", "Osh tuzi"], ["«Bio» — hayot.", "Baliq."], 45, "treska, seld, skumbriya baliqlari"),
    ])
sys.exit(finish())
