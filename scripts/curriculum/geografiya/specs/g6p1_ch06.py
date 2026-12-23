import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B, B5 = "geografiya-6/", "geografiya-5/"
start("geo-uz-g6-p1", 6, "Shimoliy Amerika va Shimoliy Muz okeani", "grade6/g6p1-ch06-shimoliy-amerika.json", first=41)
sa = ours(B + "m-shimoliy-amerika.webp")

lesson("Shimoliy Amerikaning o‘rni va relyefi",
    figures=[sa, pic(B + "p153-shimoliy-amerika.webp", 153, "44,50,433,561", raw=True), pic(B + "p107-katta-kanyon.webp", 107, "45,49,231,181", raw=True)],
    cards=[
        card("Geografik o‘rni", "Kattaligi bo‘yicha uchinchi materik. Shimoliy va G‘arbiy yarimsharda, uch okean yuvib turadi. Yevrosiyodan Bering bo‘g‘izi (85 km) ajratadi.", 99, "Materik qirg‘oqlarini 3 ta okean suvlari", fig="m-shimoliy-amerika"),
        card("Rekordlar", "Eng katta orol — Grenlandiya, 2,2 mln km². Eng uzun g‘or — Flint-Mamont. Fandi qo‘ltig‘ida suv 18 m ga ko‘tariladi.", 99, "(Fandi qo‘ltig‘i, 18 m)"),
        card("G‘arb — tog‘lar", "Kordilyera tog‘lari Alyaskadan Meksikagacha cho‘zilgan. Eng baland cho‘qqi — Denali, 6194 m. Eng past joy — Ajal vodiysi, −86 m. Vulqon va zilzilalar bor.", 100, "Materikning eng baland nuqtasi Denali", fig="p153-shimoliy-amerika"),
        card("Katta Kanyon", "Kolorado daryosi yassitog‘ni 2 km ga yaqin chuqurlikda o‘yib, Katta Kanyon darasini hosil qilgan.", 100, "Kolorado platosini Kolorado daryosi kesib", fig="p107-katta-kanyon"),
        card("Sharq — tekislik va eski tog‘", "Markazda Buyuk tekisliklar va Missisipi pasttekisligi. Sharqda past, keksa Appalachi tog‘lari. Tog‘larda ruda, tekisliklarda neft, gaz, ko‘mir bor.", 101, "Materikning sharqiy qismida Appalachi tog‘i", fig="m-shimoliy-amerika"),
    ],
    examples=[
        ex("Balandlik farqi", "Denali 6194 m, Ajal vodiysi −86 m. Farq qancha?", ["6194 + 86 = 6280."], "6280 m", 100, "eng past nuqtasi Ajal vodiysi (–86 m)"),
        ex("Yosh yoki keksa?", "Kordilyera baland va o‘tkir, Appalachi past va yumaloq. Qaysi biri keksa?", ["Vaqt o‘tishi bilan tog‘ yemiriladi.", "Past va yumalog‘i keksaroq."], "Appalachi", 101, "Bu past tog‘ bo‘lib, Ural tog‘i singari keksa"),
    ],
    qs=[
        ch("Shimoliy Amerikaning eng baland cho‘qqisi qaysi?", ["Denali", "Akonkagua", "Mitchell", "Kilimanjaro"], ["U Alyaskada, 6194 m.", "Denali."], 100, "Materikning eng baland nuqtasi Denali", fig="m-shimoliy-amerika"),
        ch("Dunyodagi eng katta orol qaysi?", ["Grenlandiya", "Madagaskar", "Yangi Gvineya", "Kuba"], ["Maydoni 2,2 mln km².", "Grenlandiya."], 99, "(Grenlandiya, 2,2 mln kv km)", fig="m-shimoliy-amerika"),
        ch("Katta Kanyonni qaysi daryo o‘yib yaratgan?", ["Kolorado", "Missisipi", "Yukon"], ["Daryo nomi plato nomi bilan bir xil.", "Kolorado."], 100, "Kolorado platosini Kolorado daryosi kesib", fig="p107-katta-kanyon"),
        ch("Bering bo‘g‘izi nimalarni ajratadi?", ["Yevrosiyo va Shimoliy Amerikani", "Shimoliy va Janubiy Amerikani", "Afrika va Yevropani"], ["U Alyaska va Chukotka orasida.", "Yevrosiyo va Shimoliy Amerika."], 99, "Yevrosiyodan Bering bo‘g‘izi (kengligi 85 km)"),
        ch("Appalachi tog‘lari qayerda?", ["Materik sharqida", "Materik g‘arbida", "Grenlandiyada"], ["G‘arbda Kordilyera.", "Sharqda Appalachi."], 101, "Materikning sharqiy qismida Appalachi tog‘i", fig="m-shimoliy-amerika"),
        ch("Alyaska qaysi davlatga 1867-yilda sotilgan?", ["AQSHga", "Kanadaga", "Yaponiyaga"], ["Uni Rossiya sotgan.", "AQSH sotib olgan."], 100, "yilda Alyaska AQSHga sotib yuborilgan"),
    ])

lesson("Shimoliy Amerika iqlimi va suvlari",
    figures=[sa, table("suv", ["Nomi", "Xususiyati"], [["Missisipi va Missuri", "Eng yirik daryo tizimi, Meksika qo‘ltig‘iga"], ["Makkenzi", "Shimoliy Muz okeaniga"], ["Kolorado, Yukon", "Tinch okean havzasi"], ["Buyuk ko‘llar", "Yuqori, Guron, Michigan, Eri, Ontario"]])],
    cards=[
        card("Olti iqlim mintaqasi", "Arktika, subarktika, mo‘tadil, subtropik, tropik va subekvatorial. Shimolda doim sovuq, janubda doim issiq.", 102, "Materikda 6 ta iqlim mintaqalari tarkib topgan"),
        card("Sovuq havo janubga o‘tadi", "Tog‘lar shimoldan janubga cho‘zilgan. Orada to‘siq yo‘q, shuning uchun Arktika sovug‘i tekislik bo‘ylab uzoqqa kirib boradi.", 102, "yera tog‘lari va tekisliklarning mavjudligi", fig="m-shimoliy-amerika"),
        card("Missisipi", "Eng yirik daryo, nomi «katta daryo» degani. Missuri irmog‘i undan ham uzun. Deltasi yiliga 100 m o‘sadi.", [102, 103], ["o‘zidan uzun bo‘lgan Missuri", "Missisipi deltasi har yili Meksika qo‘ltig‘i"], fig="m-shimoliy-amerika"),
        card("Buyuk ko‘llar", "Beshta ko‘l: Yuqori, Guron, Michigan, Eri, Ontario. Ularni qadimgi muzlik o‘ygan. Eri va Ontario orasida Niagara sharsharasi, 48 m.", 103, "mashhur Niagara sharsharasi (balandligi 48 m)", fig="suv"),
        card("Muzliklar", "Grenlandiya, Kanada orollari va Kordilyerada muz ko‘p. Alyaskadagi Xabbard — eng uzun vodiy muzliklaridan, 145 km.", 103, "Alyaskadagi Xabbort tog‘-vodiy muzligining"),
    ],
    examples=[
        ex("Havzani topamiz", "Makkenzi daryosi shimolga oqadi. U qaysi okean havzasida?", ["Shimolda Shimoliy Muz okeani."], "Shimoliy Muz okeani", 103, "Shimoliy Muz okeaniga quyiladigan daryolardan", fig="suv"),
        ex("Delta o‘sishi", "Missisipi deltasi yiliga 100 m o‘ssa, 50 yilda qancha o‘sadi?", ["100 × 50 = 5000 m = 5 km."], "5 km", 103, "Missisipi deltasi har yili Meksika qo‘ltig‘i"),
    ],
    qs=[
        ch("Niagara sharsharasi qaysi ko‘llar orasida?", ["Eri va Ontario", "Yuqori va Guron", "Michigan va Yuqori"], ["U Buyuk ko‘llarning sharqida.", "Eri va Ontario."], 103, "Faqat Eri va Ontario ko‘llari oralig‘ida"),
        ch("Missisipi qayerga quyiladi?", ["Meksika qo‘ltig‘iga", "Gudzon qo‘ltig‘iga", "Tinch okeanga"], ["U janubga oqadi.", "Meksika qo‘ltig‘i."], 103, "Missisipi deltasi har yili Meksika qo‘ltig‘i", fig="m-shimoliy-amerika"),
        ch("Buyuk ko‘llar qanday paydo bo‘lgan?", ["Qadimgi muzlik o‘ygan", "Vulqon kraterida", "Odam qazigan"], ["Muz siljib, chuqurlik hosil qilgan.", "Keyin suv to‘lgan."], 103, "asosan, qadimgi muz hosil qilgan chuqur"),
        num("Shimoliy Amerikada nechta iqlim mintaqasi bor?", "6", ["Arktikadan subekvatorialgacha.", "6 ta."], 102, "Materikda 6 ta iqlim mintaqalari tarkib topgan"),
        ch("Tinch okean havzasidagi daryo qaysi?", ["Kolorado", "Missisipi", "Makkenzi"], ["Missisipi — Atlantika, Makkenzi — Shimoliy Muz.", "Kolorado — Tinch okean."], 103, "Tinch okean havzasidagi daryolarga Yukon", fig="suv"),
        ch("Arktika havosi nega janubga uzoq kiradi?", ["Kenglik bo‘ylab to‘siq tog‘ yo‘q", "Okean iliq", "Ko‘llar ko‘p"], ["Kordilyera va Appalachi shimoldan janubga cho‘zilgan.", "Ular orasidagi tekislik ochiq yo‘l."], 102, "Arktika sovuq havo massalarining", fig="m-shimoliy-amerika"),
    ])

lesson("Shimoliy Amerika tabiat zonalari",
    figures=[pic(B + "p104-qoyhokiz.webp", 104, "68,419,196,541", raw=True), sa,
             table("zona", ["Zona", "O‘simlik", "Hayvon"], [["Arktika cho‘li", "Mox, lishaynik", "Oq ayiq, morj, qo‘yho‘kiz"], ["Tundra", "Pakana qayin, tol", "Shimol bug‘usi, lemming"], ["Tayga", "Qarag‘ay, tilog‘och", "Los, qo‘ng‘ir ayiq, silovsin"], ["Keng bargli o‘rmon", "Eman, buk, kashtan", "Bobr, yenot, puma"], ["Dasht", "Chalov, bizon o‘ti", "Bizon, bo‘ri"], ["Cho‘l", "Kaktus, yukka", "Ilon, kemiruvchilar"]])],
    cards=[
        card("Zonalar joylashishi", "Shimolda zonalar g‘arbdan sharqqa cho‘zilgan. Buyuk ko‘llardan janubda esa shimoldan janubga: sharqda nam o‘rmon, g‘arbda dasht va cho‘l.", 104, "janubdagi tabiat zonalari deyarli meridian", fig="m-shimoliy-amerika"),
        card("Arktika va tundra", "Arktikada faqat mox va lishaynik o‘sadi. Oq ayiq, morj va uzun yungli qo‘yho‘kiz yashaydi. Tundrada pakana qayin, bug‘u va lemming bor.", 104, "Hayvonot olami oq ayiq, morj", fig="p104-qoyhokiz"),
        card("Tayga va o‘rmonlar", "Tayga — igna bargli o‘rmon: los, ayiq, silovsin. Janubroqda eman, buk, kashtan; daryoda bobr to‘g‘on quradi. Tinch okean sohilida daraxtlar 80–100 m.", 105, "Hay- vonlardan qora va qo‘ng‘ir ayiq", fig="zona"),
        card("Dasht va cho‘l", "Buyuk tekisliklar dashtida bizonlar yurgan. Janubi-g‘arb cho‘lida 4–9 m li kaktuslar o‘sadi.", 105, "kaktus (bo‘yi 4 — 9 m)", fig="zona"),
        card("Tog‘larda", "Kordilyerada bahaybat sekvoyya daraxti o‘sadi. Puma, tog‘ qo‘yi va kondor yashaydi.", 105, "Tog‘larda oq qarag‘ay, kedr, sekvoyya"),
    ],
    examples=[
        ex("Kim qayerda?", "Bizon, morj va los qaysi zonalarda yashaydi?", ["Bizon — o‘tloqli dasht.", "Morj — Arktika.", "Los — tayga."], "Dasht, Arktika cho‘li, tayga", 105, "Asosiy hayvonlari bizon, bo‘ri", fig="zona"),
        ex("Junning foydasi", "Qo‘yho‘kizning juni nega yergacha uzun?", ["U −35 °C dan sovuq joyda yashaydi.", "Uzun jun issiqni ushlaydi."], "Qattiq sovuqdan saqlaydi", 104, "Qishi juda sovuq (–35 °C dan past)", fig="p104-qoyhokiz"),
    ],
    qs=[
        ch("Qo‘yho‘kiz qayerda yashaydi?", ["Shimolda, Arktika va tundrada", "Cho‘lda", "Savannada"], ["Uzun juni sovuqqa mos.", "Arktika va tundrada."], 104, "da shimol bug‘usi, qo‘yho‘kiz, lemming", fig="p104-qoyhokiz"),
        ch("Taygaga qaysi daraxt xos?", ["Qarag‘ay", "Kaktus", "Palma", "Eman"], ["Tayga — igna bargli o‘rmon.", "Qarag‘ay."], 105, "bargli daraxtlar o‘rmonlarni hosil qiladi", fig="zona"),
        ch("Buyuk tekisliklar dashtining eng yirik hayvoni qaysi?", ["Bizon", "Morj", "Alligator"], ["U o‘t yeydigan yovvoyi buqa.", "Bizon."], 105, "Asosiy hayvonlari bizon, bo‘ri", fig="zona"),
        ch("Daryoda to‘g‘on quradigan hayvon qaysi?", ["Bobr", "Yenot", "Puma"], ["U tishi bilan daraxt kesadi.", "Bobr — suv qunduzi."], 105, "bobr (suv qunduzi)"),
        ch("Shimoliy Amerikadagi bahaybat tog‘ daraxti qaysi?", ["Sekvoyya", "Baobab", "Evkalipt"], ["Baobab — Afrikada, evkalipt — Avstraliyada.", "Sekvoyya."], 105, "Tog‘larda oq qarag‘ay, kedr, sekvoyya"),
        ch("Buyuk ko‘llardan janubda zonalar qanday yo‘nalgan?", ["Shimoldan janubga", "G‘arbdan sharqqa", "Aylana bo‘ylab"], ["Yog‘in sharqdan g‘arbga kamayadi.", "Shu sababli zonalar meridian bo‘ylab cho‘zilgan."], 104, "janubdagi tabiat zonalari deyarli meridian"),
    ])

lesson("Shimoliy Amerika o‘lkalari",
    figures=[pic(B + "p107-kanada-kordilyerasi.webp", 107, "240,49,430,181", raw=True), pic(B + "p107-katta-kanyon.webp", 107, "45,49,231,181", raw=True), sa],
    cards=[
        card("Ikki yirik o‘lka", "Sharq — tekislik o‘lkasi, G‘arb — Kordilyera tog‘li o‘lkasi. Ular yana kichik oblastlarga bo‘linadi.", 106, "Sharq — tekislik o‘lkasi va G‘arb", fig="m-shimoliy-amerika"),
        card("Alyaska", "Bir necha parallel tog‘ tizmasi bor. Denali shu yerda. Alyaska va Aleut orollarida vulqon va zilzila ko‘p. Oltin va neft qazib olinadi.", 106, "Alyaska yarimorolida va Aleut orollarida"),
        card("Kanada Kordilyerasi", "G‘arbiy sohilda yomg‘ir ko‘p, qalin igna bargli o‘rmon o‘sadi. Los, grizli ayig‘i, puma yashaydi.", 106, "O‘rmonlarda los, grizli ayig‘i", fig="p107-kanada-kordilyerasi"),
        card("Katta Havza va Kolorado platosi", "Tog‘lar bilan o‘ralgan quruq yer. Bu yerda Ajal vodiysi bor — materikning eng issiq va eng quruq joyi.", 107, "Ajal vodiysi Shimoliy Amerikaning eng issiq", fig="p107-katta-kanyon"),
    ],
    examples=[
        ex("Nega bir tog‘ yashil, biri quruq?", "Kanada Kordilyerasi o‘rmonli, Katta Havza cho‘l. Nega?", ["Kanadaga okeandan nam havo keladi.", "Katta Havzani tog‘lar to‘sib qo‘ygan."], "Nam havo Katta Havzaga yetib bormaydi", 106, "rining g‘arbiy sohilida iqlim dengiz iqlimi", fig="p107-kanada-kordilyerasi"),
        ex("Qaysi o‘lka?", "Vulqon, muzlik va neft bor shimoliy o‘lka qaysi?", ["Vulqon va muz — Tinch okean shimolida.", "Bu — Alyaska."], "Alyaska", 106, "Alyaska yarimorolida va Aleut orollarida"),
    ],
    qs=[
        ch("Materikning eng issiq va quruq joyi qaysi?", ["Ajal vodiysi", "Alyaska", "Labrador", "Florida"], ["U dengiz sathidan 86 m past.", "Ajal vodiysi."], 107, "Ajal vodiysi Shimoliy Amerikaning eng issiq"),
        ch("Denali cho‘qqisi qayerda?", ["Alyaskada", "Meksikada", "Floridada"], ["U shimoli-g‘arbda.", "Alyaskada."], 106, "Materik- ning eng baland cho‘qqisi Denali", fig="m-shimoliy-amerika"),
        ch("Shimoliy Amerika qaysi ikki o‘lkaga bo‘linadi?", ["Tekislikli Sharq va tog‘li G‘arb", "Issiq shimol va sovuq janub", "«Past» va «Baland» Afrika"], ["G‘arbda Kordilyera.", "Sharqda tekislik."], 106, "Sharq — tekislik o‘lkasi va G‘arb", fig="m-shimoliy-amerika"),
        ch("Grizli nima?", ["Ayiq turi", "Baliq", "Daraxt"], ["U Kordilyera o‘rmonlarida yashaydi.", "Katta qo‘ng‘ir ayiq."], 106, "O‘rmonlarda los, grizli ayig‘i"),
        ch("Katta Havzada qanday o‘simliklar o‘sadi?", ["Shuvoq va sho‘ra", "Palma va liana", "Mox va lishaynik"], ["U yer cho‘l va chalacho‘l.", "Quruqlikka chidamli shuvoq va sho‘ra."], 107, "Katta Havza bilan Kolorado platosida cho‘l"),
        ch("Aleut orollarida nega vulqon ko‘p?", ["«Olovli halqa»da joylashgan", "Ekvatorda joylashgan", "Muz ostida joylashgan"], ["Plitalar chegarasi shu yerdan o‘tadi.", "Bu — Tinch okean «olovli halqasi»."], 100, "Tinch okean „olovli halqasi“ mintaqasiga"),
    ])

lesson("Shimoliy Amerika aholisi",
    figures=[ours(B + "m-aholi-zich.webp"), sa],
    cards=[
        card("Tub aholi", "Hindular (indeyeslar), eskimoslar va aleutlar. Ular 25–30 ming yil avval Yevrosiyodan Bering bo‘g‘izi orqali kelgan.", 108, "Yevrosiyodan Bering bo‘g‘izi orqali kelgan", fig="m-shimoliy-amerika"),
        card("Hozirgi aholi", "2016-yilda 578 mln kishi. Ko‘pchilik yevropaliklar avlodi. AQSH va Kanadada ingliz, Kanadaning bir qismida fransuz tilida gaplashiladi.", 108, "Kanadaga ko‘chib kelgan fransuzlarning"),
        card("Aholi qayerda zich?", "Materikning janubiy yarmi va sharqida. Birinchi ko‘chib kelganlar shu yerga joylashgan, yirik shaharlar ham shu yerda. Shimolda aholi siyrak.", 108, "Materikning janubiy yarmida aholi eng ko‘p", fig="m-aholi-zich"),
        card("Birinchi milliy bog‘", "1872-yilda AQSHda Yelloustoun milliy bog‘i ochilgan. Sekvoyya, Katta Kanyon, Yosemit ham mashhur bog‘lar.", 109, "Materikda birinchi milliy bog‘ 1872- yili"),
    ],
    examples=[
        ex("Yo‘lni topamiz", "Hindularning ajdodlari Osiyodan Amerikaga qanday o‘tgan?", ["Muzlik davrida okean sathi past edi.", "Bering bo‘g‘izi o‘rni quruqlik bo‘lgan."], "Bering bo‘g‘izi orqali", 108, "Yevrosiyodan Bering bo‘g‘izi orqali kelgan", fig="m-shimoliy-amerika"),
        ex("Kvebek tili", "Kanadaning Kvebek shahrida ko‘pchilik fransuzcha gaplashadi. Nega?", ["U yerga fransuzlar ko‘chib kelgan.", "Avlodlari tilini saqlagan."], "Fransuzlar avlodi yashaydi", 108, "Kanadaga ko‘chib kelgan fransuzlarning"),
    ],
    qs=[
        ch("Shimolda yashagan tub xalq qaysi?", ["Eskimoslar", "Maorilar", "Pigmeylar", "Inklar"], ["Ular sovuqda ov va baliqchilik qilgan.", "Eskimoslar."], 108, "eskimoslar va aleutlardir"),
        ch("Birinchi milliy bog‘ qaysi?", ["Yelloustoun", "Serengeti", "Jau"], ["1872-yil, AQSH.", "Yelloustoun."], 109, "Materikda birinchi milliy bog‘ 1872- yili"),
        ch("Aholi Shimoliy Amerikaning qayerida siyrak?", ["Shimolida", "Sharqida", "Janubida"], ["Tundra va taygada yashash qiyin.", "Shimolda siyrak."], 108, "Materikning yashash uchun noqulay, tundra", fig="m-aholi-zich"),
        ch("Tub aholi Amerikaga qayerdan kelgan?", ["Yevrosiyodan", "Afrikadan", "Avstraliyadan"], ["Yo‘l Bering bo‘g‘izi orqali.", "Yevrosiyodan."], 108, "Yevrosiyodan Bering bo‘g‘izi orqali kelgan"),
        ch("Kanadada ingliz tilidan tashqari qaysi til keng tarqalgan?", ["Fransuz", "Ispan", "Portugal"], ["Fransiyadan ko‘chib kelganlar ko‘p.", "Fransuz tili."], 108, "Kanadaga ko‘chib kelgan fransuzlarning"),
        ch("Meksikada kimlar ko‘pchilik?", ["Metis va mulatlar", "Eskimoslar", "Aleutlar"], ["Yevropaliklar va tub aholi aralashgan.", "Metis va mulatlar."], 108, "Meksika va Markaziy Amerikada mulatlar va metis"),
    ])

lesson("Shimoliy Muz okeani",
    figures=[ours(B + "m-shimoliy-muz.webp"), table("okean", ["Okean", "Maydoni"], [["Tinch", "180 mln km²"], ["Atlantika", "91 mln km²"], ["Hind", "76 mln km²"], ["Shimoliy Muz", "14 mln km²"]])],
    cards=[
        card("Eng kichik, eng sovuq", "Maydoni 14 mln km², eng sayoz va eng sovuq okean. Shimoliy qutb atrofida, ikki materik — Yevrosiyo va Shimoliy Amerika o‘rab turadi.", 110, "Okean shimoliy qutb atrofida joylashgan", fig="m-shimoliy-muz"),
        card("Tubi", "Maydonining 70 % i sayoz shelf. O‘rtadan Lomonosov suvosti tizmasi o‘tadi. Eng chuqur joyi — 5527 m, Grenlandiya dengizida.", 111, "eng chuqur joyi 5 527 m bo‘lib"),
        card("Qutb tuni va kuni", "Qishda Quyosh oylab chiqmaydi, yozda botmaydi. Qishda −30…−40 °C. Atlantikadan iliq suv kirgani uchun u Antarktidadan iliqroq.", 111, "Uzoq qutb tunlari va kunlari"),
        card("Hayoti", "Markazida hayot kam. Chekka dengizlarda treska, seld, morj, tulen, oq ayiq bor. Qushlar qoyalarda «qushlar bozori» hosil qiladi.", 112, "Arktikada dengiz qushlari"),
        card("Dengiz yo‘li", "Muz tufayli kemalar yiliga 1–4 oy qatnaydi. Atom muzyorar kemalar bu muddatni uzaytiradi. Shelfda neft va gaz bor.", 112, "(kema qatnovi mavsumi) davri 1 — 4 oy"),
    ],
    examples=[
        ex("Okeanlarni solishtiramiz", "Tinch okean Shimoliy Muz okeanidan taxminan necha marta katta?", ["180 : 14 ≈ 12,9."], "Taxminan 13 marta", 110, "Maydoni 14 mln kv km", fig="okean"),
        ex("Qutbda uchrashuv", "Oq ayiq va pingvin nega hech qachon uchrashmaydi?", ["Oq ayiq — Arktikada, shimolda.", "Pingvin — janubda."], "Ular turli yarimsharda yashaydi", 112, "morj, tulen, oq ayiq ko‘p"),
    ],
    qs=[
        ch("Eng kichik okean qaysi?", ["Shimoliy Muz", "Hind", "Atlantika", "Tinch"], ["Maydoni 14 mln km².", "Shimoliy Muz okeani."], 109, "Okeanlarning eng kichigi", fig="okean"),
        ch("Shimoliy Muz okeanini Tinch okean bilan nima bog‘laydi?", ["Bering bo‘g‘izi", "Gibraltar bo‘g‘izi", "Dreyk bo‘g‘izi"], ["U Alyaska va Chukotka orasida.", "Bering bo‘g‘izi."], 110, "Bering bo‘g‘izi orqali Tinch okean bilan", fig="m-shimoliy-muz"),
        ch("Nega bu okeanda kemalar kam qatnaydi?", ["Suv muz bilan qoplangan", "Suv juda sho‘r", "Shamol yo‘q"], ["Muz qalinligi 3–5 m.", "Yozdagina yo‘l ochiladi."], 112, "(kema qatnovi mavsumi) davri 1 — 4 oy"),
        num("Okean maydonining necha foizi shelf?", "70", ["Shuning uchun u eng sayoz.", "70 %."], 111, "uning 70 % maydoni shelflardan iborat", unit="%"),
        ch("Shimoliy Muz okeanida qaysi hayvon yashaydi?", ["Morj", "Pingvin", "Koala"], ["Pingvin — janubda, koala — Avstraliyada.", "Morj."], 112, "morj, tulen, oq ayiq ko‘p"),
        ch("Arktika nega Antarktidadan iliqroq?", ["Okeandan iliq suv kiradi", "U ekvatorga yaqin", "Vulqonlar isitadi"], ["Atlantikadan iliq, sho‘r suv keladi.", "Suv havoni biroz isitadi."], 111, "Bunga sabab Atlantika va Tinch okeanlardan"),
    ])
sys.exit(finish())
