import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B, B5 = "geografiya-6/", "geografiya-5/"
start("geo-uz-g6-p1", 7, "Yevrosiyo tabiati va aholisi", "grade6/g6p1-ch07-yevrosiyo.json", first=47)
ye = ours(B + "m-yevrosiyo.webp")
def g5(name, page): return pic(B5 + name + ".webp", page, "0,0,1,1", book="geo-uz-g5-p1", raw=True)

lesson("Yevrosiyo — eng katta materik",
    figures=[ye, g5("p009-xorazmiy-xaritasi", 9), g5("p009-beruniy-xaritasi", 9)],
    cards=[
        card("Ikki qit’a — bitta materik", "Yevrosiyo Yevropa (10 mln km²) va Osiyodan (44 mln km²) iborat. Bu quruqlikning 36,5 % i.", 113, "Quruqlik maydonining deyarli 36,5 % ini", fig="m-yevrosiyo"),
        card("Geografik o‘rni", "Shimoliy yarimsharda joylashgan. Sharqda Bering bo‘g‘izi Amerikadan, g‘arbda Gibraltar Afrikadan ajratadi. To‘rt okean yuvib turadi.", 113, "Yevrosiyo materigi sharqda Bering bo‘g‘izi", fig="m-yevrosiyo"),
        card("Rekordlar", "Eng baland cho‘qqi — Jomolungma, 8848 m. Eng chuqur ko‘l — Baykal, eng katta ko‘l — Kaspiy. Balandligi 8000 m dan oshgan 14 ta cho‘qqining hammasi shu yerda.", 113, "14 ta cho‘qqining barchasi shu"),
        card("Al-Xorazmiy", "Uning boshchiligida 70 ga yaqin olim jahon xaritalarini tuzgan. Shu xaritalar asosida «Kitob surat al-arz» — «Yerning surati» yozilgan.", 114, "boshchiligida 70 ga yaqin olimlar", fig="p009-xorazmiy-xaritasi"),
        card("Beruniy va Bobur", "Beruniy «Hindiston» asarini yozgan va daryo tosh-qumni qanday tashishini tushuntirgan. Bobur «Boburnoma»da O‘rta Osiyo va Hindiston tabiatini tasvirlagan.", 114, "batafsil o‘rganib, „Hindiston“ asarini", fig="p009-beruniy-xaritasi"),
    ],
    examples=[
        ex("Osiyo Yevropadan necha marta katta?", "Osiyo 44 mln km², Yevropa 10 mln km².", ["44 : 10 = 4,4."], "4,4 marta", 113, "Osiyo (maydoni 44 mln kv km)"),
        ex("Beruniy qonuni", "Tog‘da daryo tez, tekislikda sekin oqadi. Yirik toshlar qayerda qoladi?", ["Tez suv yirik toshni ham suradi.", "Sekinlashganda avval yirik toshlar cho‘kadi."], "Tog‘ etagida", 114, "suv oqimining tezligiga to‘g‘ri"),
    ],
    qs=[
        ch("Yevrosiyo qaysi qit’alardan iborat?", ["Yevropa va Osiyo", "Yevropa va Afrika", "Osiyo va Avstraliya"], ["Nomining o‘zi aytib turibdi.", "Yevropa va Osiyo."], 113, "Yevropa (maydoni 10 mln kv km) va"),
        ch("Yevrosiyoni Afrikadan nima ajratadi?", ["Gibraltar bo‘g‘izi", "Bering bo‘g‘izi", "Dreyk bo‘g‘izi", "Panama kanali"], ["Bering — Amerika tomonda.", "Gibraltar bo‘g‘izi."], 113, "g‘arbda Gibraltar bo‘g‘izi uni Afrikadan", fig="m-yevrosiyo"),
        ch("«Kitob surat al-arz» muallifi kim?", ["Al-Xorazmiy", "Beruniy", "Bobur", "Ibn Sino"], ["Nomi «Yerning surati» degani.", "Al-Xorazmiy."], 114, "Bu xaritalar asosida Xorazmiy"),
        ch("«Hindiston» asarini kim yozgan?", ["Beruniy", "Al-Xorazmiy", "Bobur"], ["U Hindistonda yashab, tabiatini o‘rgangan.", "Beruniy."], 114, "batafsil o‘rganib, „Hindiston“ asarini"),
        ch("Dunyodagi eng baland cho‘qqi qaysi?", ["Jomolungma", "Chogori", "Monblan", "Elbrus"], ["U Himolay tog‘larida, 8848 m.", "Jomolungma (Everest)."], 113, "supermaterik (8 848 m)", fig="m-yevrosiyo"),
        num("8000 m dan baland nechta cho‘qqi bor?", "14", ["Hammasi Yevrosiyoda.", "14 ta."], 113, "14 ta cho‘qqining barchasi shu"),
    ])

lesson("Yevrosiyo relyefi va boyliklari",
    figures=[pic(B + "p154-yevrosiyo-tabiiy.webp", 154, "0,0,1,1", raw=True), ye, table("tog", ["Tog‘ yoshi", "Misollar"], [["Qadimgi", "Ural, Dekan, Qozog‘iston past tog‘lari"], ["Yoshargan", "Tyanshan, Oltoy"], ["Eng yosh", "Alp, Kavkaz, Pomir, Himolay"]])],
    cards=[
        card("Tuzilishi", "Materik qadimgi platformalar va ular orasidagi burmali tog‘lardan iborat. Platformada tekislik, burmali mintaqada tog‘ bor.", 115, "osiyo qadimgi mustahkam platformalardan", fig="p154-yevrosiyo-tabiiy"),
        card("Ikki faol mintaqa", "Alp-Himolay va Tinch okean «olovli halqasi»da vulqon va zilzilalar ko‘p. 1966-yilgi Toshkent zilzilasi ham shu sababli bo‘lgan.", 115, "Alp-Himolay va Tinch okean"),
        card("Tog‘lar", "Materikning yarmi tog‘. Ural keksa va past, Alp, Kavkaz, Pomir, Himolay yosh va baland. Eng baland harakatdagi vulqon — Kamchatkadagi Klyuchi Sopkasi.", 116, "Tog‘lar materik maydonining 50 % qismini", fig="tog"),
        card("Eng baland va eng past", "Eng baland — Jomolungma, 8848 m. Eng past — O‘lik dengiz qirg‘og‘i, darslikda −405 m (hozir suvi kamayib, −430 m atrofida).", 116, "lashgan O‘lik dengizdir (–405 m)", fig="m-yevrosiyo"),
        card("Boyliklar", "Yevrosiyo neft va gazga eng boy materik. Kurskda temir, Yoqutiston va Hindistonda olmos, O‘rta Osiyoda oltin bor.", 116, "Yevrosiyo neft va gaz konlarining boyligi", fig="p154-yevrosiyo-tabiiy"),
    ],
    examples=[
        ex("Farqni topamiz", "Jomolungma 8848 m, O‘lik dengiz −405 m. Farq qancha?", ["8848 + 405 = 9253."], "9253 m", 116, "lashgan O‘lik dengizdir (–405 m)", fig="m-yevrosiyo"),
        ex("Neft qayerda?", "G‘arbiy Sibir tekisligida neft ko‘p, Uralda ruda ko‘p. Nega?", ["Tekislikda cho‘kindi jins qalin — neft hosil bo‘ladi.", "Tog‘da magmatik jins — ruda bor."], "Jinslar har xil", 116, "Cho‘kindi jinslar qatlamlarida, asosan, neft", fig="p154-yevrosiyo-tabiiy"),
    ],
    qs=[
        ch("Qaysi tog‘ eng keksa?", ["Ural", "Himolay", "Alp", "Kavkaz"], ["Keksa tog‘ past bo‘ladi.", "Ural."], 116, "yassi tog‘ligi eng keksa qadimgi tog‘lardir", fig="tog"),
        ch("Quruqlikdagi eng past joy qaysi?", ["O‘lik dengiz qirg‘og‘i", "To‘rfon botig‘i", "Ajal vodiysi", "Eyr ko‘li"], ["−405 m.", "O‘lik dengiz."], 116, "lashgan O‘lik dengizdir (–405 m)", fig="m-yevrosiyo"),
        ch("Himolayda nega zilzila ko‘p?", ["Plitalar to‘qnashadi", "Muz ko‘p", "Yomg‘ir ko‘p"], ["Hindiston plitasi Yevrosiyoga bosadi.", "Yer po‘sti silkinadi."], 116, "plitalarining o‘zaro to‘qnashgan"),
        ch("Kursk nima bilan mashhur?", ["Temir ruda", "Olmos", "Neft"], ["U yerda kompas ham adashadi.", "Kursk magnit anomaliyasi — temir koni."], 116, "magnit anomaliyasi temir ruda koni"),
        ch("G‘arbiy Sibir relyefi qanday?", ["Pasttekislik", "Baland tog‘", "Yassitog‘"], ["Xaritada u yashil rangda.", "Pasttekislik."], 117, "G‘arbiy Sibir, Hind-Gang va Turon", fig="p154-yevrosiyo-tabiiy"),
        ch("Eng baland harakatdagi vulqon qayerda?", ["Kamchatkada", "Italiyada", "Islandiyada"], ["Klyuchi Sopkasi, 4750 m.", "Kamchatka yarimorolida."], 116, "yarimorolidagi Klyuchi Sopkasidir"),
    ])

lesson("Yevrosiyo iqlimini nima belgilaydi?",
    figures=[ye, table("rekord", ["Joy", "Rekordi"], [["Oymyakon", "−71 °C — shimoliy yarimsharning sovuqlik qutbi"], ["Cherrapunja", "Yiliga 12 665 mm yog‘in"], ["Arabiston", "Iyulda o‘rtacha +32 °C"]])],
    cards=[
        card("Uch sabab", "Iqlim uch narsaga bog‘liq: geografik kenglik, okeandan uzoqlik va relyef.", 118, "okeanlardan keladigan havo massalariga va relyefiga"),
        card("Kenglik", "Iyulda shimolda +12 °C, janubda +28 °C. Yanvarda Sibirda −48 °C gacha, Janubiy Osiyoda +20 °C.", 118, "Uning shimolida bu harorat +12 °C ga", fig="rekord"),
        card("Okeandan uzoqlik", "G‘arbga Atlantikadan iliq, nam havo keladi: qish yumshoq, yoz salqin. Sharqqa borgan sari yog‘in kamayadi, qish sovuqroq, yoz issiqroq bo‘ladi — bu kontinental iqlim.", 118, "Sharqqa borgan sari dengiz havo", fig="m-yevrosiyo"),
        card("Musson", "Yozda Tinch okean va Hind okeanidan nam shamol esib, ko‘p yomg‘ir keltiradi. Qishda shamol quruqlikdan esadi — havo quruq.", 118, "yozgi musson shamollari o‘zi bilan"),
        card("Tog‘lar to‘siq", "Himolay, Kavkaz, Alp g‘arbdan sharqqa cho‘zilgan. Ular shimol sovug‘ini janubga o‘tkazmaydi.", 119, "shimoldan keladigan sovuq shamollarning janubga"),
    ],
    examples=[
        ex("London va Toshkent", "Londonda qish iliqroq, Toshkentda yoz issiqroq. Nega?", ["London okeanga yaqin.", "Toshkent okeandan uzoq — iqlim kontinental."], "Okeandan uzoqlik har xil", 118, "Sharqqa borgan sari dengiz havo", fig="m-yevrosiyo"),
        ex("Yillik amplituda", "Oymyakonda yozda +36 °C, qishda −71 °C bo‘lgan. Farq qancha?", ["36 + 71 = 107."], "107 °C", 143, "Oymyakonda qishda harorat –71 °C ga", fig="rekord"),
    ],
    qs=[
        ch("Shimoliy yarimsharning sovuqlik qutbi qaysi?", ["Oymyakon", "Vostok", "Cherrapunja"], ["«Vostok» — janubda, Antarktidada.", "Oymyakon, −71 °C."], 118, "bu harorat Oymyakonda –71 °C ga", fig="rekord"),
        ch("Eng ko‘p yog‘in yog‘adigan joy qaysi?", ["Cherrapunja", "Oymyakon", "Gobi"], ["U Hindistonda, tog‘ etagida.", "12 665 mm."], 118, "distondagi Cherrapunja qishlog‘idir", fig="rekord"),
        ch("G‘arbiy Yevropada qish nega yumshoq?", ["Atlantikadan iliq havo keladi", "Ekvatorga yaqin", "Cho‘l bo‘lgani uchun"], ["Okean va Golfstrim isitadi.", "Iliq, nam havo keladi."], 118, "okeanidan keladigan iliq va nam dengiz havo"),
        ch("Himolay tog‘lari Hindistonga qanday ta’sir qiladi?", ["Shimol sovug‘ini to‘sadi", "Yomg‘irni to‘xtatadi", "Hech qanday"], ["Tog‘ devorga o‘xshaydi.", "Sovuq havo o‘ta olmaydi."], 119, "shimoldan keladigan sovuq shamollarning janubga"),
        ch("Yozgi musson qayerdan esadi?", ["Okeandan quruqlikka", "Quruqlikdan okeanga", "Shimoliy qutbdan"], ["Yozda quruqlik tez isiydi.", "Nam havo okeandan keladi."], 118, "yozgi musson shamollari o‘zi bilan"),
        ch("Kontinental iqlimga nima xos?", ["Yozi issiq, qishi sovuq", "Yozi ham, qishi ham iliq", "Har kuni yomg‘ir"], ["Okean ta’siri yo‘q.", "Yoz va qish farqi katta."], 118, "yoz oylarining haroratlari o‘rtasida katta farq"),
    ])

lesson("Sovuq va mo‘tadil iqlim mintaqalari",
    figures=[table("motadil", ["Iqlim tipi", "Qayerda", "Qanday"], [["Dengiz", "G‘arbiy Yevropa", "Qishi yumshoq, yozi salqin, yomg‘ir yil bo‘yi"], ["Mo‘tadil kontinental", "Sharqiy Yevropa", "Qishi sovuqroq, yozi iliq"], ["Kontinental", "Sibir, Markaziy Osiyo", "Qishi qattiq sovuq, yozi issiq, yog‘in kam"], ["Musson", "Tinch okean sohili", "Yozi yomg‘irli, qishi quruq"]]), ye, g5("p101-musson", 101)],
    cards=[
        card("Arktika", "Eng shimoliy orollar va sohil. Yozda +1…+3 °C, qishda −40 °C. Yog‘in atigi 50–100 mm, hammasi qor.", 120, "Yillik yog‘in 50 — 100 mm atrofida qor"),
        card("Subarktika", "Skandinaviya shimolidan Bering dengizigacha tor chiziq. Yozda +4…+14 °C, bulutli va shamolli.", 120, "Yoz oylarida o‘rtacha harorat +4 °C dan"),
        card("Mo‘tadil mintaqa", "Eng katta mintaqa: Atlantikadan Tinch okeangacha. Unda to‘rt iqlim tipi bor.", 120, "Mo‘tadil iqlim mintaqasi Yevrosiyoning eng katta", fig="motadil"),
        card("Sharqdagi musson", "Tinch okean sohilida yog‘inning 90 % i iliq oylarga to‘g‘ri keladi. Qishda deyarli yog‘maydi.", 121, "Yog‘ingarchilik, asosan, yoz oylarida bo‘ladi", fig="p101-musson"),
    ],
    examples=[
        ex("Tipni aniqlaymiz", "Yanvarda 0 °C, iyulda +17 °C, yil bo‘yi 1000 mm yog‘in. Bu qaysi tip?", ["Qish yumshoq, yoz salqin.", "Yomg‘ir yil bo‘yi — okean yaqin."], "Mo‘tadil dengiz iqlimi", 121, "Yanvarning o‘rtacha harorati 0 °C atrofida", fig="motadil"),
        ex("Bir kenglik, har xil qish", "London va Irkutsk deyarli bir kenglikda. Nega Irkutskda qish juda sovuq?", ["London okean bo‘yida.", "Irkutsk materik ichida."], "Irkutsk okeandan uzoq", 120, "materik ichkarisida tarkib topgan", fig="m-yevrosiyo"),
    ],
    qs=[
        ch("Mo‘tadil mintaqada nechta iqlim tipi bor?", ["4 ta", "2 ta", "7 ta"], ["Dengiz, mo‘tadil kontinental, kontinental, musson.", "4 ta."], 120, "mo‘tadil-kontinental, kontinental va musson iqlim tiplari", fig="motadil"),
        ch("Musson iqlimida yomg‘ir asosan qachon yog‘adi?", ["Yozda", "Qishda", "Yil bo‘yi teng"], ["Yozda shamol okeandan esadi.", "Yozda."], 121, "Yog‘ingarchilik, asosan, yoz oylarida bo‘ladi", fig="p101-musson"),
        ch("Arktikada yozda nega sovuq?", ["Quyosh past turadi", "Quyosh umuman chiqmaydi", "Yomg‘ir ko‘p yog‘adi"], ["Yozda Quyosh botmaydi, lekin past.", "Nur yerni isita olmaydi."], 120, "quruqlik yuzasini isita olmaydi"),
        ch("Yevrosiyodagi eng katta iqlim mintaqasi qaysi?", ["Mo‘tadil", "Arktika", "Ekvatorial"], ["U g‘arbdan sharqqa butun materikni kesib o‘tadi.", "Mo‘tadil."], 120, "Mo‘tadil iqlim mintaqasi Yevrosiyoning eng katta"),
        ch("G‘arbiy Yevropaga qaysi iqlim tipi xos?", ["Dengiz", "Musson", "Kontinental"], ["Unga Atlantika ta’sir qiladi.", "Dengiz iqlimi."], 120, "Yevrosiyoning g‘arbiy qismida Atlantika", fig="motadil"),
        ch("Arktikada yog‘in qancha?", ["50–100 mm", "1000 mm", "3000 mm"], ["Sovuq havoda bug‘ kam.", "50–100 mm."], 120, "Yillik yog‘in 50 — 100 mm atrofida qor"),
    ])

lesson("Issiq iqlim mintaqalari",
    figures=[table("issiq", ["Mintaqa", "Yozi", "Qishi", "Qayerda"], [["Subtropik", "Issiq", "Yumshoq", "O‘rta dengiz bo‘yi, O‘rta Osiyo janubi"], ["Tropik", "Juda issiq, quruq", "Iliq, quruq", "Arabiston, Eron janubi"], ["Subekvatorial", "Yomg‘irli", "Quruq", "Hindiston, Hindixitoy"], ["Ekvatorial", "Yomg‘irli", "Yomg‘irli", "Malakka, Indoneziya"]]), ye],
    cards=[
        card("Subtropik mintaqa", "Yozda tropik, qishda mo‘tadil havo keladi. O‘rta dengiz bo‘yida yoz quruq, qish iliq va yomg‘irli.", [121, 122], ["Yozda tropik havo, qishda esa mo‘tadil", "Bu subtropik iqlim tipi O‘rta dengizbo‘yi"], fig="issiq"),
        card("Bizga yaqin iqlim", "Materik ichida subtropik kontinental iqlim: yoz juda issiq va quruq, yog‘in 100–150 mm. O‘zbekistonning janubi shu hududda.", 122, "O‘zbekistonning janubi quruq subtropik"),
        card("Tropik mintaqa", "Arabiston, Eron janubi va Hind daryosi havzasi. Yozda +30…+35 °C, yomg‘ir kam.", 122, "Tropik iqlim mintaqasi Arabiston yarimoroli", fig="m-yevrosiyo"),
        card("Subekvatorial va ekvatorial", "Hindiston va Hindixitoyda yozgi musson kuchli yomg‘ir keltiradi. Malakka va Indoneziya orollarida yil bo‘yi issiq va seryomg‘ir: 3000 mm dan ko‘p.", [122, 123], ["Subekvatorial iqlim mintaqasi Hindiston", "yog‘in mo‘l (3 000 mm dan ko‘p)"], fig="issiq"),
    ],
    examples=[
        ex("Termiz iqlimi", "Termizda yozda +40 °C, yog‘in yiliga 150 mm atrofida. Bu qaysi iqlim?", ["Yoz juda issiq, quruq.", "O‘zbekiston janubi."], "Quruq subtropik", 122, "O‘zbekistonning janubi quruq subtropik"),
        ex("Rim va Shanxay", "Ikkalasi ham subtropik mintaqada. Rimda qish yomg‘irli, Shanxayda yoz yomg‘irli. Nega?", ["Rimga qishda Atlantikadan nam havo keladi.", "Shanxayga yozda Tinch okeandan musson keladi."], "Nam shamol har xil vaqtda esadi", 122, "g‘irni Atlantika okeanidan esadigan", fig="m-yevrosiyo"),
    ],
    qs=[
        ch("O‘rta dengiz iqlimida yomg‘ir qachon ko‘p?", ["Qishda", "Yozda", "Yil bo‘yi bir xil"], ["Yozda quruq tropik havo turadi.", "Qishda."], 128, "yoz quruq va issiq, qish iliq"),
        ch("Arabiston yarimoroli qaysi mintaqada?", ["Tropik", "Mo‘tadil", "Ekvatorial"], ["U issiq va quruq.", "Tropik."], 122, "Tropik iqlim mintaqasi Arabiston yarimoroli", fig="issiq"),
        ch("O‘zbekistonning janubi qaysi iqlimga kiradi?", ["Quruq subtropik", "Dengiz", "Ekvatorial"], ["Yozi jazirama, yog‘in kam.", "Quruq subtropik."], 122, "O‘zbekistonning janubi quruq subtropik"),
        ch("Yil bo‘yi issiq va yomg‘irli joy qaysi?", ["Malakka yarimoroli", "Arabiston", "Eron"], ["U ekvatorga yaqin.", "Malakka."], 122, "Malakka yarimorolining janubiy qismlari", fig="issiq"),
        ch("Subekvatorial mintaqada qish qanday?", ["Quruq", "Qorli", "Eng yomg‘irli"], ["Qishda musson quruqlikdan esadi.", "Quruq."], 122, "Bu hududlarga musson iqlim tipi xos", fig="issiq"),
        ch("Subtropik mintaqaga qishda qaysi havo keladi?", ["Mo‘tadil", "Tropik", "Ekvatorial"], ["«Sub» mintaqada havo almashadi.", "Yozda tropik, qishda mo‘tadil."], 121, "Yozda tropik havo, qishda esa mo‘tadil"),
    ])

lesson("Yevrosiyo daryo va ko‘llari",
    figures=[ye, table("havza", ["Havza", "Daryolar"], [["Shimoliy Muz okeani", "Ob, Yenisey, Lena"], ["Tinch okean", "Yanszi, Xuanxe, Amur"], ["Hind okeani", "Hind, Gang"], ["Atlantika", "Dnepr, Dunay, Reyn"], ["Berk havza", "Volga, Amudaryo, Sirdaryo"]]), g5("p068-tog-muzligi", 68)],
    cards=[
        card("Beshta havza", "Daryolar to‘rt okeanga va berk havzaga quyiladi. Volga Kaspiyga, Amudaryo va Sirdaryo Orolga oqqan — bular berk havza.", 124, "Yevropadagi Volga berk havzaning eng yirik", fig="havza"),
        card("Daryolar nimadan to‘yinadi?", "Yomg‘ir, qor, muz va yerosti suvidan. Volga va Ob bahorda qor erib toshadi. Gang yozda musson yomg‘iridan to‘ladi.", 124, "Yevrosiyo daryolari to‘yini"),
        card("Bizning daryolar", "Amudaryo va Sirdaryo tog‘ qori va muzidan to‘yinadi. Shuning uchun suv yozda ko‘p, qishda kam.", 124, "baland tog‘larning muz va qor suvlaridan", fig="p068-tog-muzligi"),
        card("Ko‘llar", "Eng kattasi — Kaspiy, 376 ming km². Eng chuquri — Baykal, 1620 m. Sarez ko‘li daryoni tog‘ ko‘chkisi to‘sib hosil bo‘lgan.", 124, "eng katta (Kaspiy, 376 ming kv km)", fig="m-yevrosiyo"),
        card("Muzliklar va muzloq yer", "Pomirdagi Fedchenko muzligi 72 km. Sibirda yer yil bo‘yi muzlab yotadi — bu ko‘p yillik muzloq yer.", [124, 125], ["Uning uzunligi 72 km, qalinligi", "Ko‘p yillik muzloq yerlar Yevrosiyoning"]),
    ],
    examples=[
        ex("Nega yozda to‘ladi?", "Bahorda yomg‘ir ko‘p, lekin Amudaryo yozda to‘ladi. Nega?", ["U tog‘ muzligidan to‘yinadi.", "Muz yozda eriydi."], "Yozda tog‘ muzlari eriydi", 124, "baland tog‘larning muz va qor suvlaridan", fig="p068-tog-muzligi"),
        ex("Oqarmi, oqmasmi?", "Baykaldan daryo chiqadi, Issiqko‘ldan chiqmaydi. Qaysi biri sho‘rroq?", ["Oqmas ko‘lda tuz to‘planadi.", "Issiqko‘l — oqmas."], "Issiqko‘l", 124, "oqmas (Issiqko‘l, Balxash, Kaspiy, Orol)"),
    ],
    qs=[
        ch("Dunyodagi eng chuqur ko‘l qaysi?", ["Baykal", "Kaspiy", "Tanganika", "Issiqko‘l"], ["Darslikda 1620 m.", "Baykal."], 124, "eng chuqur (Baykal 1 620 m)", fig="m-yevrosiyo"),
        ch("Volga qaysi havzaga kiradi?", ["Berk havza", "Atlantika", "Shimoliy Muz okeani"], ["U Kaspiyga quyiladi.", "Kaspiy okean bilan tutashmagan."], 124, "Yevropadagi Volga berk havzaning eng yirik", fig="havza"),
        ch("Lena daryosi qaysi okeanga quyiladi?", ["Shimoliy Muz", "Tinch", "Hind"], ["Sibir daryolari shimolga oqadi.", "Shimoliy Muz okeani."], 124, "Yenisey, Lena, Pechora", fig="havza"),
        ch("Amudaryo asosan nimadan to‘yinadi?", ["Tog‘ qori va muzidan", "Musson yomg‘iridan", "Dengiz suvidan"], ["U Pomirdan boshlanadi.", "Qor va muzdan."], 124, "baland tog‘larning muz va qor suvlaridan"),
        ch("Gang daryosi qachon to‘ladi?", ["Yozda, musson paytida", "Qishda", "Bahorda qor eriganda"], ["Yozgi musson kuchli yomg‘ir keltiradi.", "Yozda."], 124, "ularning suv sathi yozda keskin"),
        ch("Sarez ko‘li qanday paydo bo‘lgan?", ["Ko‘chki daryoni to‘sgan", "Vulqon kraterida", "Odam qurgan"], ["Tog‘ qulab, to‘g‘on hosil qilgan.", "To‘g‘onli ko‘l."], 124, "to‘g‘onli (Sarez)"),
    ])

lesson("Arktikadan cho‘lgacha: tabiat zonalari",
    figures=[g5("p098-tabiat-zonalari", 98), g5("p099-muzlik-choli", 99), g5("p099-chol", 99),
             table("zona", ["Zona", "O‘simlik", "Hayvon"], [["Tundra", "Mox, pakana qayin", "Shimol bug‘usi, lemming"], ["Tayga", "Qarag‘ay, kedr, tilog‘och", "Qo‘ng‘ir ayiq, silovsin"], ["Keng bargli o‘rmon", "Eman, buk, jo‘ka", "To‘ng‘iz, bug‘u"], ["Dasht", "Betaga, shuvoq", "Sayg‘oq, sug‘ur"], ["Cho‘l", "Saksovul, sho‘ra", "Tuya, jayron, echkemar"]])],
    cards=[
        card("Arktika sahrosi", "Muz bilan qoplangan. Toshlarda mox va lishaynik o‘sadi, oq ayiq, morj, tulen yashaydi.", 125, "Arktika mintaqasida bitta tabiat zonasi", fig="p099-muzlik-choli"),
        card("Tundra", "Eng issiq oyda ham +10 °C dan oshmaydi, daraxt o‘smaydi. Mox, pakana qayin, shimol bug‘usi va lemming bor.", 126, "Tundrada shimol bug‘usi, lemminglar yashaydi", fig="p098-tabiat-zonalari"),
        card("O‘rmonlar", "Tayga — qarag‘ay, kedr, tilog‘och o‘rmoni. Janubroqda aralash, keyin keng bargli o‘rmon: eman, buk, jo‘ka.", 126, "o‘rmonlarida ignabargli daraxtlardan", fig="zona"),
        card("Dasht", "Unumdor qora tuproqli o‘tloq. Sayg‘oq, sug‘ur, yumronqoziq yashaydi. Ko‘p qismi haydalib, bug‘doy ekilgan.", 127, "dashtlarda qora tuproqlar tarqalgan", fig="zona"),
        card("Cho‘l", "Qizilqum, Qoraqum, Gobi. Yozi quruq va issiq, qishi sovuq. Ikki o‘rkachli tuya, jayron, echkemar yashaydi.", 127, "Cho‘llar faqat erta bahorda yashil rang", fig="p099-chol"),
    ],
    examples=[
        ex("Tartib bilan", "Tayga, tundra, cho‘l, dashtni shimoldan janubga joylashtiring.", ["Eng sovug‘i — tundra.", "Keyin o‘rmon, dasht, cho‘l."], "Tundra, tayga, dasht, cho‘l", 126, "dan janubga tomon quyidagi tabiat zonalari", fig="p098-tabiat-zonalari"),
        ex("Daraxt nega yo‘q?", "Tundrada baland daraxt nega o‘smaydi?", ["Yer chuqurda muzlab yotadi, ildiz kirmaydi.", "Yoz qisqa va sovuq."], "Sovuq va muzloq yer tufayli", 126, "o‘rtacha harorati +10 °C bo‘ladi"),
    ],
    qs=[
        ch("Tayga qanday o‘rmon?", ["Igna bargli", "Keng bargli", "Doim yomg‘irli"], ["Qarag‘ay va tilog‘och o‘sadi.", "Igna bargli."], 126, "o‘rmonlarida ignabargli daraxtlardan", fig="zona"),
        ch("Lemming qaysi zonada yashaydi?", ["Tundra", "Cho‘l", "Savanna"], ["Bu sovuqqa chidamli kemiruvchi.", "Tundra."], 126, "Tundrada shimol bug‘usi, lemminglar yashaydi", fig="zona"),
        ch("Eng unumdor qora tuproq qayerda?", ["Dashtda", "Taygada", "Cho‘lda"], ["O‘t ildizlari chirib, chirindi to‘planadi.", "Dashtda."], 127, "dashtlarda qora tuproqlar tarqalgan"),
        ch("Qizilqum qaysi zonaga kiradi?", ["Cho‘l", "Dasht", "Tundra"], ["Yog‘in kam, yoz issiq.", "Cho‘l."], 127, "Qoraqum va Qizilqum, Taklamakon", fig="p099-chol"),
        ch("Cho‘l qachon yashil bo‘ladi?", ["Erta bahorda", "Yozda", "Kuzda"], ["Bahorda yomg‘ir yog‘adi.", "Yozda o‘t quriydi."], 127, "Cho‘llar faqat erta bahorda yashil rang"),
        ch("Arktika sahrosida nima o‘sadi?", ["Mox va lishaynik", "Qarag‘ay", "Saksovul"], ["Faqat eng chidamli o‘simliklar.", "Mox va lishaynik."], 125, "faqat mox va lishayniklar o‘sadi", fig="p099-muzlik-choli"),
    ])

lesson("Issiq mintaqalar tabiati",
    figures=[pic(B + "p130-osiyo-hayvonlari.webp", 130, "98,48,416,226", raw=True), g5("p099-ekvatorial-ormon", 99),
             table("zona", ["Zona", "O‘simlik", "Hayvon"], [["O‘rta dengiz bo‘yi", "Zaytun, tosh eman, mirta", "—"], ["Musson o‘rmoni", "Kameliya, magnoliya, bambuk", "Panda, gibbon"], ["Tropik cho‘l", "Juda siyrak", "Onagr, sirtlon"], ["Savanna", "Sal, tik, akatsiya", "Fil, yo‘lbars"], ["Ekvatorial o‘rmon", "7,5 ming tur (Malakka)", "Orangutan, karkidon"]])],
    cards=[
        card("O‘rta dengiz bo‘yi", "Yoz quruq, qish iliq va yomg‘irli. Zaytun, anjir, anor, uzum, sitrus mevalar yetishtiriladi.", 128, "Madaniy o‘simliklardan anjir, anor, uzum", fig="zona"),
        card("Musson o‘rmonlari", "Janubi-sharqda yozi sernam. Kameliya, bambuk o‘sadi; panda, gibbon, piton yashaydi.", 129, "gibbon (maymun), tapir, piton", fig="p130-osiyo-hayvonlari"),
        card("Tropik cho‘l", "Arabistondagi Rub al-Xali — eng quruq va issiq qumli cho‘l. Onagr (yovvoyi eshak) va sirtlon uchraydi.", 129, "Rub al-Xali qumli cho‘li eng quruq"),
        card("Savanna", "Hindiston va Hindixitoyda. Baland o‘t, sal, akatsiya, palma o‘sadi. Fil, yo‘lbars, maymun yashaydi.", 129, "Hayvonlardan fil, maymun, yo‘lbars", fig="p130-osiyo-hayvonlari"),
        card("Ekvatorial o‘rmon", "Malakka va orollarda. Yil bo‘yi bir xil issiq va nam. Faqat Malakkada 7,5 ming o‘simlik turi bor. Orangutan shu yerda yashaydi.", 130, "Malakkaning o‘zida 7,5 ming tur", fig="p099-ekvatorial-ormon"),
    ],
    examples=[
        ex("Hayvonni zonaga qo‘yamiz", "Orangutan, sayg‘oq, onagr qayerda yashaydi?", ["Orangutan — ekvatorial o‘rmon.", "Sayg‘oq — dasht va chalacho‘l.", "Onagr — cho‘l."], "O‘rmon, dasht, cho‘l", 130, "karkidonlar, orangutan maymunlar"),
        ex("Zaytun nega quruq yozga chidaydi?", "O‘rta dengiz daraxtlari barglari qalin va mayda. Bu nima uchun?", ["Mayda, qalin bargdan suv kam bug‘lanadi.", "Yozda yomg‘ir yo‘q."], "Suvni tejash uchun", 128, "Bu yerda yoz quruq va issiq", fig="zona"),
    ],
    qs=[
        ch("Orangutan qaysi zonada yashaydi?", ["Ekvatorial o‘rmon", "Tundra", "Cho‘l"], ["U daraxtdan daraxtga o‘tib yuradi.", "Ekvatorial o‘rmon."], 130, "karkidonlar, orangutan maymunlar"),
        ch("Rub al-Xali nima?", ["Cho‘l", "Daryo", "Tog‘", "O‘rmon"], ["U Arabistonda, juda quruq.", "Qumli cho‘l."], 129, "Rub al-Xali qumli cho‘li eng quruq"),
        ch("O‘rta dengiz bo‘yida nima yetishtiriladi?", ["Zaytun va uzum", "Kokos va kakao", "Kartoshka va javdar"], ["Quruq yozga chidamli o‘simliklar.", "Zaytun va uzum."], 128, "Madaniy o‘simliklardan anjir, anor, uzum", fig="zona"),
        ch("Bambuk bilan oziqlanadigan hayvon qaysi?", ["Panda", "Yo‘lbars", "Piton"], ["Yo‘lbars va piton — yirtqich.", "Panda."], 129, "yo‘lbars, panda, qoplon", fig="p130-osiyo-hayvonlari"),
        ch("Yovvoyi fillar Yevrosiyoning qayerida bor?", ["Hindistonda va Shri-Lankada", "Sibirda", "Arabistonda"], ["Ularga issiq va nam o‘rmon kerak.", "Hindiston va Shri-Lanka."], 130, "Shri-Lanka orolida hozir ham yovvoyi", fig="p130-osiyo-hayvonlari"),
        ch("Musson o‘rmonida qaysi fasl quruq?", ["Qish", "Yoz", "Ikkalasi ham yo‘q"], ["Yozda musson yomg‘ir keltiradi.", "Qish quruq."], 128, "qish esa quruqligi va sal"),
    ])

lesson("Tog‘lardagi balandlik mintaqalari",
    figures=[pic(B + "p132-balandlik-mintaqalari.webp", 132, "0,0,1,1", raw=True)],
    cards=[
        card("Tog‘ga chiqsak, tabiat o‘zgaradi", "Yuqoriga chiqqan sari soviydi, o‘simlik almashadi. Eng pastki mintaqa tog‘ joylashgan tabiat zonasi bilan bir xil.", 131, "bo‘lsa, balandlik mintaqaning asosi ham", fig="p132-balandlik-mintaqalari"),
        card("Himolay", "Etagida botqoqli changalzor — teraya. Keyin nam o‘rmon, keng bargli, igna bargli o‘rmon, o‘tloq, tepasida qor va muz.", 131, "changalzorlar — terayalar joylashgan", fig="p132-balandlik-mintaqalari"),
        card("Alp", "Alp Himolaydan past va shimolroqda, shuning uchun mintaqalari kamroq.", 132, "mintaqalar soni qutblardan ekvator tomon ortib", fig="p132-balandlik-mintaqalari"),
        card("Oddiy qoida", "Qutbdagi tog‘da 1 ta mintaqa, taygadagi tog‘da 3 ta, dashtdagi tog‘da 7 ta mintaqa bo‘ladi.", 132, "Agar bunday tog‘ qutbda bo‘lsa bitta", rule=True),
    ],
    examples=[
        ex("Nechta mintaqa?", "Ekvator yaqinidagi va qutb yaqinidagi baland tog‘. Qaysi birida mintaqa ko‘p?", ["Ekvatorda pastda issiq, tepada muz.", "Qutbda pastda ham, tepada ham muz."], "Ekvatordagisida", 132, "mintaqalar soni qutblardan ekvator tomon ortib"),
        ex("Harorat", "Tog‘ etagida +24 °C. 2000 m yuqorida necha daraja? (1000 m da 6 °C pasayadi)", ["2 × 6 = 12.", "24 − 12 = 12."], "+12 °C", 131, "lardagi balandlik mintaqalarining soni va turi"),
    ],
    qs=[
        ch("Balandlik mintaqalari qayerda ko‘p?", ["Ekvatorga yaqin baland tog‘da", "Qutbdagi tog‘da", "Past tepalikda"], ["Ikki shart: baland va issiq etak.", "Ekvatorga yaqin tog‘da."], 132, "mintaqalar soni qutblardan ekvator tomon ortib"),
        ch("Himolay etagidagi botqoqli changalzor nima deyiladi?", ["Teraya", "Pushta", "Tayga", "Pampa"], ["Unda baland o‘t va bambuk o‘sadi.", "Teraya."], 131, "changalzorlar — terayalar joylashgan"),
        ch("Eng yuqori mintaqada nima bor?", ["Qor va muz", "Nam o‘rmon", "Dasht"], ["Rasmning tepasiga qarang.", "Qor, muz, qoyatosh."], 131, "qor va muzliklar almashib", fig="p132-balandlik-mintaqalari"),
        ch("Rasmga ko‘ra, igna bargli o‘rmondan yuqorida nima bor?", ["O‘tloqlar", "Subekvatorial o‘rmon", "Teraya"], ["Daraxt o‘sishiga sovuq.", "Subalp va alp o‘tloqlari."], 131, "baland bo‘yli subalp va past bo‘yli alp", fig="p132-balandlik-mintaqalari"),
        ch("Dasht zonasidagi tog‘ning eng pastki mintaqasi qaysi?", ["Dasht", "Tundra", "Qor va muz"], ["Pastki mintaqa atrofdagi zona bilan bir xil.", "Dasht."], 131, "bo‘lsa, balandlik mintaqaning asosi ham"),
        num("Taygadagi baland tog‘da nechta mintaqa hosil bo‘ladi?", "3", ["Tayga, undan yuqorida o‘tloq, tepada qor.", "3 ta."], 132, "agar taygada joylashsa uchta"),
    ])

lesson("Yevrosiyo aholisi va davlatlari",
    figures=[ours(B + "m-yevrosiyo-siyosiy.webp"), ours(B + "m-aholi-zich.webp")],
    cards=[
        card("Eng ko‘p aholi", "2016-yilda Yevrosiyoda 5 mlrd 177 mln kishi yashagan: Osiyoda 4,4 mlrd, Yevropada 740 mln. Bu dunyo aholisining ko‘p qismi.", 133, "5 mlrd 177 mln kishi yashaydi"),
        card("Qayerda zich?", "Hindiston, Buyuk Xitoy tekisligi va Yevropada zich. Shimolda, tog‘ va cho‘llarda siyrak.", 133, "Hindiston yarimoroli, Buyuk Xitoy tekisligi, Yevropada", fig="m-aholi-zich"),
        card("Xalqlar va tillar", "Yevropada german, roman, slavyan tillari bor. O‘zbek, qozoq, qirg‘iz, turk, turkman tillari — turkiy tillar.", 133, "qalpoqlar, tatarlar, boshqirdlar turkiy til guruhini"),
        card("Siyosiy xarita", "90 dan ortiq davlat bor. Eng kattasi — Rossiya, 17,1 mln km², eng kichigi — Vatikan, 0,4 km².", 134, "Materikning siyosiy xaritasida 90 tadan ortiq", fig="m-yevrosiyo-siyosiy"),
        card("Eng ko‘p aholili davlatlar", "2016-yilda Xitoy birinchi, Hindiston ikkinchi edi. Hozir Hindiston birinchi o‘ringa chiqdi.", 134, "Hindiston (1,3 mlrd ga yaqin)"),
    ],
    examples=[
        ex("Zichlik", "Davlatda 30 mln kishi, maydoni 300 ming km². Zichligi qancha?", ["Aholi : maydon.", "30 000 000 : 300 000 = 100."], "1 km² da 100 kishi", 133, "(1 kv km ga 96 kishiga yaqin)"),
        ex("Xaritadan topamiz", "O‘zbekistonga shimoldan qaysi davlat qo‘shni?", ["Xaritada O‘zbekiston — qizil.", "Tepasida katta davlat — Qozog‘iston."], "Qozog‘iston", 134, "Materikning siyosiy xaritasida 90 tadan ortiq", fig="m-yevrosiyo-siyosiy"),
    ],
    qs=[
        ch("Maydoni eng katta davlat qaysi?", ["Rossiya", "Xitoy", "Hindiston", "Qozog‘iston"], ["U ham Yevropada, ham Osiyoda.", "17,1 mln km²."], 134, " Rossiya (maydoni 17,1 mln kv km)", fig="m-yevrosiyo-siyosiy"),
        ch("Eng kichik davlat qaysi?", ["Vatikan", "Lixtenshteyn", "Yaponiya"], ["U Rim shahri ichida.", "0,4 km²."], 134, "Vatikan (0,4 kv km)"),
        ch("Aholi qayerda eng zich?", ["Buyuk Xitoy tekisligida", "Sibirda", "Gobi cho‘lida"], ["Tekis, unumdor, iliq joy kerak.", "Buyuk Xitoy tekisligi."], 133, "Hindiston yarimoroli, Buyuk Xitoy tekisligi, Yevropada", fig="m-aholi-zich"),
        ch("O‘zbek tili qaysi guruhga kiradi?", ["Turkiy", "German", "Slavyan", "Roman"], ["Qozoq, qirg‘iz, turk tillariga yaqin.", "Turkiy."], 133, "qalpoqlar, tatarlar, boshqirdlar turkiy til guruhini"),
        ch("Aholi O‘rta Osiyoda qanday o‘smoqda?", ["Yevropadan tez", "Yevropadan sekin", "O‘smayapti"], ["Yevropada tug‘ilish past.", "O‘rta Osiyoda o‘sish yuqori."], 133, "Aholining o‘sishi O‘rta Osiyoda"),
        ch("Xaritada Hindistonning shimoli-g‘arbida qaysi davlat bor?", ["Pokiston", "Yaponiya", "Turkiya"], ["Hindiston chap yuqorisiga qarang.", "Pokiston."], 134, "Pokiston (203,4 mln)", fig="m-yevrosiyo-siyosiy"),
    ])
sys.exit(finish())
