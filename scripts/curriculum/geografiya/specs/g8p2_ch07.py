import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8b/"
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
start("geo-uz-g8-p2", 7, "Iqtisodiy rayonlar. Toshkent", "grade8/g8p2-ch07-toshkent-rayoni.json", first=40)
ray = P("iqtisodiy-rayonlar", 107, "334,42,434,526")
yaim = P("yaim-ulushi", 109, "54,152,410,377")
tx = P("toshkent-rayoni", 110, "51,79,157,232")
tas = P("shahar-tasiri", 111, "37,42,434,276")
tv = P("toshkent-viloyati", 114, "53,42,451,450")
tvs = P("toshkent-v-salmogi", 115, "299,42,434,252")
nur = P("nurafshon", 116, "54,43,191,137")
plan = P("toshkent-plani", 117, "36.5,165.5,431.5,555")
met = P("metro", 118, "54,336,204,449.5")
agl = P("aglomeratsiya", 119, "37,42,434,280")
city = P("tashkent-city", 120, "80,41,417,208")

lesson("Iqtisodiy rayon nima?",
    figures=[ray, yaim],
    cards=[
        card("Har joyning o‘z ishi", "Toshkent mashina yasaydi, Qashqadaryo gaz qazadi, Xorazm sholi ekadi. Bu hududiy mehnat taqsimoti.", 106, "yoki hududiy mehnat taqsimoti deyiladi", rule=True),
        card("Nega shunday?", "Arzon chiqadi, xomashyo yetarli, tashish ham qulay.", 106, "ayirboshlanganda transport xarajati", rule=True),
        card("Iqtisodiy rayon", "O‘z ishi, o‘z boyligi va bog‘langan korxonalari bor hudud.", 106, "hududlar – iqtisodiy rayonlar yuzaga", fig="p107-iqtisodiy-rayonlar", rule=True),
        card("Olti rayon", "Toshkent, Mirzacho‘l, Farg‘ona, Zarafshon, Janubiy, Quyi Amudaryo.", 108, "shartli ravishda oltita iqtisodiy rayonga", fig="p107-iqtisodiy-rayonlar", rule=True),
        card("Ixtisoslashuv koeffitsienti", "K = M : A. M — mahsulotdagi ulush, A — aholidagi ulush. K birdan katta bo‘lsa, rayon shu ishga ixtisoslashgan.", 107, "Agar K ko‘rsatkich birdan", rule=True),
        card("HICHM", "Bir hududdagi bir-biriga bog‘langan korxonalar. Yo‘l, elektr va suv ular uchun umumiy.", 108, "korxonalarning bir umumiy hududdagi", rule=True),
    ],
    examples=[
        ex("Qashqadaryo paxtaga ixtisoslashganmi?", "Paxta maydonida ulushi 12,8 foiz, aholida 9,6 foiz.", ["K = 12,8 : 9,6.", "K ≈ 1,33.", "Birdan katta."], "Ha, ixtisoslashgan", 107, "Agar K ko‘rsatkich birdan"),
        ex("Kim qancha hissa qo‘shadi?", "Toshkent shahri YAIMning 15,5 foizini, viloyati 9,1 foizini beradi. Birga-chi?", ["15,5 + 9,1 = 24,6."], "24,6 foiz — deyarli chorak", 109, "yetakchilik qiladi (85-rasm)", fig="p109-yaim-ulushi"),
    ],
    qs=[
        ch("Jizzax va Sirdaryo qaysi rayonda?", ["Mirzacho‘l", "Zarafshon", "Toshkent", "Janubiy"], ["Xaritada binafsha rang.", "Mirzacho‘l."], 108, "rayoni Sirdaryo va Jizzax viloyatlaridan", fig="p107-iqtisodiy-rayonlar"),
        num("Tarmoqdagi ulush 9 foiz, aholidagi ulush 6 foiz. K nechaga teng?", "1.5", ["K = M : A.", "9 : 6 = 1,5."], 107, "Agar K ko‘rsatkich birdan", variant=True),
        ch("K = 0,7 chiqdi. Bu nimani bildiradi?", ["Rayon bu ishga ixtisoslashmagan", "Rayon yetakchi", "Aholi kam"], ["0,7 birdan kichik.", "Ixtisoslashmagan."], 107, "Agar K ko‘rsatkich birdan"),
        ch("YAIMga eng katta hissani kim qo‘shadi?", ["Toshkent shahri", "Samarqand", "Farg‘ona", "Navoiy"], ["Eng katta bo‘lakni toping.", "15,5 foiz."], 109, "yetakchilik qiladi (85-rasm)", fig="p109-yaim-ulushi"),
        ch("Mamlakat nechta iqtisodiy rayonga bo‘linadi?", ["6", "12", "14", "4"], ["Xaritada olti rang bor.", "6 ta."], 108, "shartli ravishda oltita iqtisodiy rayonga", fig="p107-iqtisodiy-rayonlar"),
        ch("Qashqadaryoda yangi ish nega paydo bo‘ldi?", ["Neft va gaz topildi", "Dengiz yaqin", "Poytaxt ko‘chdi"], ["Kon ochilsa, sanoat keladi.", "Gaz sanoati shunday boshlandi."], 106, "hududida neft va gaz konlari"),
    ])

lesson("Toshkent iqtisodiy rayoni",
    figures=[tx, tas],
    cards=[
        card("Tarkibi", "Toshkent shahri va Toshkent viloyati.", 110, "Toshkent shahri va Toshkent viloyatidan iborat", fig="p110-toshkent-rayoni", rule=True),
        card("Qulay o‘rin", "Uch davlat bilan chegaradosh. Yer tog‘dan daryoga qiya — suv o‘zi oqadi.", 110, "Qozog‘iston, Qirg‘iziston va Tojikiston", rule=True),
        card("Boyliklari", "Ko‘mir, mis, oltin, suv. Neft va gaz esa yo‘q.", 110, "Iqtisodiy rayonda neft bilan tabiiy", rule=True),
        card("Eng kuchli sanoat", "Deyarli hamma tarmoq bor. Sanoatning 2/3 qismi — og‘ir sanoat.", 111, "mahsulotining 2/3 qismi", rule=True),
        card("Elektr", "Yurtimiz elektrining deyarli yarmi shu yerda olingan.", 112, "energiyaning deyarli yarmi shu", rule=True),
        card("Katta shahar ta’siri", "Yaqin tumanlarda sabzavot ekiladi, odamlar shaharga ishga qatnaydi, uylar ko‘payadi.", 110, "Zero, yirik shahar bilan tutash", fig="p111-shahar-tasiri", rule=True),
    ],
    examples=[
        ex("Nega bu yerda sanoat kuchli?", "Uchta sabab toping.", ["Poytaxt va malakali ishchilar bor.", "Ko‘mir va mis yaqin.", "Daryolar elektr beradi."], "Kadr, xomashyo, energiya", 112, "Toshkentning shu rayondaligi"),
        ex("Sxemani o‘qing", "Shahar yonidagi tumanda chiqindi ko‘paysa, nima bo‘ladi?", ["O‘qni kuzating.", "Keyingi katak: ekologik muvozanat zo‘riqadi."], "Tabiat zarar ko‘radi", 111, "tutash tu ma n larda", fig="p111-shahar-tasiri"),
    ],
    qs=[
        ch("Bu rayonda nima yo‘q?", ["Neft va gaz", "Ko‘mir", "Mis", "Oltin"], ["Ko‘mir — Angrenda, mis — Olmaliqda.", "Gaz quvurda keladi."], 110, "Iqtisodiy rayonda neft bilan tabiiy"),
        ch("Eng yirik ko‘mir koni?", ["Angren", "Sharg‘un", "Boysun"], ["U Ohangaron vodiysida.", "Angren."], 110, "Angren ko‘mir havzasi mamlakatda"),
        ch("Chorvoq suv ombori qaysi daryoda?", ["Chirchiq", "Zarafshon", "Surxon"], ["U Toshkent tog‘larida.", "Chirchiqning yuqorisi."], 110, "Chirchiq daryosining yuqori oqimida"),
        ch("Shaharga yaqin tumanlarda nima ekish foydali?", ["Sabzavot", "Paxta", "Bug‘doy"], ["Sabzavot tez buziladi.", "Bozor yaqin bo‘lsin."], 115, "sabzavot va meva yetishtirishga"),
        num("Yog‘in 500 dan 700 mm gacha. O‘rtachasi necha mm?", "600", ["(500 + 700) : 2.", "600."], 110, "daryolari tog‘lardagi yog‘in", unit="mm", variant=True),
    ])

lesson("Toshkent viloyati",
    figures=[tv, tvs, nur],
    cards=[
        card("Markazi — Nurafshon", "2017-yildan viloyat markazi. Avval To‘ytepa deb atalgan.", 116, "2017-yildan boshlab Toshkent", fig="p116-nurafshon", rule=True),
        card("Olmaliq", "Rangli metallurgiya. Mis, oltin, kumush olinadi.", 113, "tog‘-metallurgiya kombinati", fig="p114-toshkent-viloyati", rule=True),
        card("Bekobod va Chirchiq", "Bekobod — po‘lat. Chirchiq — kimyo va qiyin eriydigan metallar.", 113, "O‘zbekiston metallurgiya zavodi", fig="p114-toshkent-viloyati", rule=True),
        card("Angren va Ohangaron", "Angren — ko‘mir va elektr. Ohangaron — sement.", 116, "Shahar 1940-yillarda ko‘mir", fig="p114-toshkent-viloyati", rule=True),
        card("Dala", "Sabzavot va mevada oldinda. Xaridor — poytaxt.", 114, "boshqa viloyatlardan oldinda turadi", fig="p115-toshkent-v-salmogi", rule=True),
        card("Dam olish", "Chorvoq, Chimyon, Kumushkon.", 115, "Kumushkon hudud", rule=True),
    ],
    examples=[
        ex("Ixtisoslashuvni toping", "Sanoatda ulushi 14,6, aholida 8,8 foiz.", ["K = 14,6 : 8,8.", "K ≈ 1,66."], "Sanoat viloyati", 115, "viloyatining salmog‘i", fig="p115-toshkent-v-salmogi"),
        ex("Chiqindi ham foyda", "Mis eritilganda oltingugurtli gaz chiqadi. U bilan nima qilinadi?", ["Gaz ushlab olinadi.", "Undan kislota, keyin o‘g‘it olinadi."], "Ammofos o‘g‘iti", 116, "ammofos zavodida mineral", fig="p114-toshkent-viloyati"),
    ],
    qs=[
        ch("Viloyat markazi qaysi shahar?", ["Nurafshon", "Chirchiq", "Angren", "Olmaliq"], ["2017-yildan beri.", "Nurafshon."], 116, "2017-yildan boshlab Toshkent"),
        ch("Olmaliq nimasi bilan mashhur?", ["Mis", "Ko‘mir", "Avtomobil", "Gaz"], ["Xaritada mis belgisi.", "Tog‘-metallurgiya kombinati."], 113, "tog‘-metallurgiya kombinati", fig="p114-toshkent-viloyati"),
        ch("Po‘lat zavodi qayerda?", ["Bekobod", "Yangiyo‘l", "G‘azalkent"], ["Xaritada eng janubda.", "Bekobod."], 113, "O‘zbekiston metallurgiya zavodi", fig="p114-toshkent-viloyati"),
        ch("Bekobodda nega daraxtzorlar ekilgan?", ["Kuchli shamoldan saqlaydi", "Mevasi uchun", "Yo‘l o‘rniga"], ["U yerda shamol kuchli.", "Daraxt to‘sadi."], 116, "Shahar shamol kuchli"),
        ch("Angren shahri nimadan boshlangan?", ["Ko‘mir konidan", "Portdan", "Bozordan"], ["1940-yillar.", "Ko‘mir qazila boshlagan."], 116, "Shahar 1940-yillarda ko‘mir"),
        num("Viloyatda 2017-yilda 2 861 ming kishi, maydoni 15,3 ming kv. km. Zichlik? (butun songacha)", "187", ["2 861 : 15,3.", "≈ 187."], 171, "asosiy ijtimoiy ko‘rsatkichlar", unit="kishi/kv. km"),
    ])

lesson("Toshkent shahri",
    figures=[plan, met, agl, city],
    cards=[
        card("Poytaxt", "Prezident, parlament, hukumat va elchixonalar shu yerda. Bugun 3 milliondan ortiq kishi yashaydi.", 117, "Markaziy Osiyodagi eng yirik", fig="p117-toshkent-plani", rule=True),
        card("Eng ko‘p mahsulot", "Yalpi ichki mahsulotda birinchi o‘rin.", 118, "mahsulotning eng katta qismi", fig="p120-tashkent-city", rule=True),
        card("Transport tuguni", "Temiryo‘l, avtomobil va havo yo‘llari shu yerda tutashadi.", 118, "Toshkent muhim transport tugunidir", rule=True),
        card("Metro", "Markaziy Osiyoda birinchi metro. Kitobda 36 km, hozir 70 km dan oshgan.", 118, "bo‘lgan metropoliten orqali", fig="p118-metro", rule=True),
        card("Urbanizatsiya", "Shaharlar va shahar aholisining o‘sishi.", 118, "shaharlar va shahar aholisining o‘sishi", rule=True),
        card("Aglomeratsiya", "Katta shahar atrofida kichik shaharlar to‘planadi. Odamlar har kuni qatnaydi.", 119, "yirik shahar atrofida to‘planishi", fig="p119-aglomeratsiya", rule=True),
    ],
    examples=[
        ex("Xaritadan toping", "Toshkent aglomeratsiyasidagi eng katta ikki yo‘ldosh shahar?", ["Eng katta ko‘k doiralarni qidiring.", "Shimoli sharqda va janubi g‘arbda."], "Chirchiq va Yangiyo‘l", 119, "vujudga kelgan (92-rasm)", fig="p119-aglomeratsiya"),
        ex("Metro foydasi", "Bitta poyezdga 800 kishi sig‘adi. Bir mashinada 4 kishi yursa, nechta mashina kerak bo‘lardi?", ["800 : 4 = 200."], "200 ta mashina", 118, "bo‘lgan metropoliten orqali", fig="p118-metro"),
    ],
    qs=[
        ch("Aglomeratsiya nima?", ["Yirik shahar atrofida shaharlar to‘planishi", "Shahar aholisining kamayishi", "Yer osti yo‘li"], ["Chirchiq, Yangiyo‘l, Keles Toshkent atrofida.", "Bu aglomeratsiya."], 119, "yirik shahar atrofida to‘planishi"),
        ch("Qishloqdan shaharga ko‘chish ko‘paysa, nima tezlashadi?", ["Urbanizatsiya", "Melioratsiya", "Eksport"], ["Shahar aholisi o‘sadi.", "Urbanizatsiya."], 118, "shaharlar va shahar aholisining o‘sishi"),
        ch("Planga qarang: Yunusobod tumani shaharning qaysi tomonida?", ["Shimolda", "Janubda", "G‘arbda"], ["Planda yuqori — shimol.", "Yunusobod tepada."], 117, "Toshkent shahri plani", fig="p117-toshkent-plani"),
        ch("Binolar nega mustahkam quriladi?", ["Zilzila bo‘lishi mumkin", "Dengiz to‘lqini bor", "Vulqon yaqin"], ["Toshkent seysmik hududda.", "1966-yilda kuchli zilzila bo‘lgan."], 120, "seysmologik hududda joylashgan"),
        num("Shaharda 3 000 000 kishi, maydoni 400 kv. km. Zichlik?", "7500", ["3 000 000 : 400.", "7 500."], 118, "Endilikda shahar maydoni", unit="kishi/kv. km", variant=True),
    ])
sys.exit(finish())
