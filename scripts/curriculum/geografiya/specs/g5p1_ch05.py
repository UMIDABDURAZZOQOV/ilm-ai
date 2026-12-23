import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-5/"
start("geo-uz-g5-p1", 5, "Yerning suv qobig‘i — gidrosfera", "grade5/g5p1-ch05-gidrosfera.json", first=18)

lesson("Gidrosfera va suvning aylanishi",
    figures=[pic(B + "p060-okeanlar.webp", 60, "59,47,442,176", raw=True),
             table("qismlar", ["Gidrosfera qismi", "Ulushi", "Suv miqdori"], [["Dunyo okeani", "96,5 %", "1340 mln km³"], ["Quruqlikdagi suvlar", "3,5 %", "47,5 mln km³"]]),
             table("okeanlar", ["Okean", "Maydoni", "Eng chuqur joyi"], [["Tinch", "180 mln km²", "Mariana, 11022 m"], ["Atlantika", "91 mln km²", "Puerto-Riko, 8742 m"], ["Hind", "76 mln km²", "Zond, 7729 m"], ["Shimoliy Muz", "14 mln km²", "5527 m"]])],
    cards=[
        card("Suv qobig‘i", "Yerdagi barcha suv — gidrosfera. Suv uch holatda uchraydi: suyuq, qattiq (muz) va bug‘. Uning 96,5 % i okeanlarda, lekin u sho‘r. Chuchuk suvning ko‘p qismi muzliklarda.", 59, "Gidrosferadagi suvning asosiy qismi okeanlarda", fig="qismlar"),
        card("Suvning aylanishi", "Quyosh okean suvini bug‘latadi. Shamol bug‘ni quruqlikka olib boradi, u yerda yomg‘ir va qor yog‘adi. Suv daryolar orqali yana okeanga qaytadi. Bu harakat hech qachon to‘xtamaydi.", 59, "to‘xtovsiz harakati suvning tabiatda aylanishi deyiladi"),
        card("To‘rt okean", "Tinch okean eng katta va eng chuqur. Undan keyin Atlantika va Hind okeanlari turadi. Shimoliy Muz okeani eng kichik va eng sovuq. Hammasi birga Dunyo okeani deyiladi.", 60, "Tinch okean eng katta va eng chuqur okean", figs=["p060-okeanlar", "okeanlar"]),
    ],
    examples=[
        ex("Okeanlarni taqqoslaymiz", "Tinch okean Atlantika okeanidan taxminan necha marta katta?", ["Tinch — 180, Atlantika — 91 mln km².", "180 : 91 ≈ 2."], "Taxminan 2 marta", 60, "91 mln km2 76 mln km2", fig="okeanlar"),
        ex("Tomchining yo‘li", "Suv tomchisi okeandan tog‘ga qanday yetib boradi?", ["Quyosh uni bug‘ga aylantiradi.", "Shamol bug‘ni quruqlikka olib ketadi.", "U qor yoki yomg‘ir bo‘lib yog‘adi."], "Bug‘ bo‘lib, shamol bilan", 59, "Quyosh nuri okeanlardan juda ko‘p suvni bug‘latadi"),
    ],
    qs=[
        ch("Yerdagi suvning eng ko‘p qismi qayerda?", ["Okeanlarda", "Daryolarda", "Ko‘llarda", "Muzliklarda"], ["Suvning 96,5 % i bitta joyda yig‘ilgan.", "Bu — Dunyo okeani."], 59, "Gidrosferadagi suvning asosiy qismi okeanlarda", fig="qismlar"),
        ch("Eng katta va eng chuqur okean qaysi?", ["Tinch", "Atlantika", "Hind", "Shimoliy Muz"], ["Uning maydoni 180 mln km².", "Mariana botig‘i ham shu okeanda."], 60, "Tinch okean eng katta va eng chuqur okean", fig="p060-okeanlar"),
        ch("Shimoliy Muz okeani nega eng sovuq?", ["Shimoliy qutb atrofida joylashgan", "Eng chuqur okean", "Ekvatorda joylashgan"], ["Qutbga Quyosh juda kam issiqlik beradi.", "Okean shu qutb atrofida joylashgan."], 60, "eng sovuq okean hisoblanadi"),
        ch("Suv okeandan havoga qanday ko‘tariladi?", ["Bug‘lanib", "Muzlab", "Daryo orqali"], ["Quyosh suvni isitadi.", "Suv bug‘ga aylanib ko‘tariladi."], 59, "Quyosh nuri okeanlardan juda ko‘p suvni bug‘latadi"),
        ch("Nega okean suvi bilan ekin sug‘orilmaydi?", ["U juda sho‘r", "U juda issiq", "U juda kam"], ["Okean suvida tuz ko‘p.", "Tuzli suv o‘simlikka zarar qiladi."], 59, "bu suv juda sho‘r bo‘lganligi uchun"),
        num("Dunyoda nechta okean bor?", "4", ["Tinch, Atlantika, Hind, Shimoliy Muz.", "Jami 4 ta."], 60, "Dunyoda okeanlar 4 ta", fig="p060-okeanlar"),
        num("Mariana botig‘ining chuqurligi necha metr?", "11022", ["Bu dunyodagi eng chuqur joy.", "U Tinch okeanda, 11022 m."], 60, "Eng chuqur joyi Mariana botig‘i – 11022 metr", unit="m", fig="okeanlar"),
    ])

lesson("Dengiz, bo‘g‘iz va okean tubi",
    figures=[pic(B + "p061-okean-tubi.webp", 61, "61,47,399,233", raw=True), pic(B + "p062-exolot.webp", 62, "59,47,443,181", raw=True)],
    cards=[
        card("Chekka va ichki dengizlar", "Dengiz — okeanning kichik qismi. Chekka dengiz materik chetida joylashadi: Bering, Arabiston dengizi. Ichki dengiz quruqlik ichiga kirib boradi: Qora, Qizil, O‘rta dengiz.", 60, "chekkasiga tutashgan dengizlar chekka dengizlar deyiladi"),
        card("Qo‘ltiq va bo‘g‘iz", "Qo‘ltiq — suvning quruqlik ichiga kirgan sayoz qismi: Bengaliya, Fors qo‘ltiqlari. Bo‘g‘iz — ikki katta suvni tutashtiruvchi tor yo‘lak. Gibraltar bo‘g‘izi Atlantika okeanini O‘rta dengiz bilan bog‘laydi.", 61, "Hind okeanining Bengaliya va Fors qo‘ltiqlari"),
        card("Okean tubi", "Qirg‘oq yonida 200 m gacha sayoz joy — shelf. U neft va gazga boy. Undan keyin materik yonbag‘ri, so‘ng okean tubi boshlanadi. U yerda tekisliklar, tog‘lar va chuqur botiqlar bor.", 61, "Uning chuqurligi 200 m dan oshmaydi", fig="p061-okean-tubi"),
        card("Exolot", "Chuqurlik exolot bilan o‘lchanadi. Asbob tubga tovush yuboradi, tovush qaytib keladi. Suvda tovush 1 sekundda 1500 m yo‘l bosadi. Tovush borib qaytgani uchun vaqt 2 ga bo‘linadi.", 62, "qaytib kelishiga ketgan vaqt asosida", fig="p062-exolot"),
    ],
    examples=[
        ex("Chuqurlikni hisoblaymiz", "Tovush okean tubiga borib, 4 sekundda qaytdi. Chuqurlik qancha?", ["Faqat borish vaqti: 4 : 2 = 2 sekund.", "2 × 1500 = 3000 m."], "3000 m", 62, "Demak, okeanning chuqurligi 3000 m ekan", fig="p062-exolot"),
        ex("Neft qayerda?", "Kema 150 m chuqurlikda neft qidirmoqda. Bu okeanning qaysi qismi?", ["Shelf 200 m gacha.", "150 m < 200 m."], "Shelf", 61, "sayozliklari foydali qazilmalarga, ayniqsa, neft va gazga boy", fig="p061-okean-tubi"),
    ],
    qs=[
        num("Tovush dengiz tubiga borib, 6 sekundda qaytdi. Chuqurlik necha metr? Tovush tezligi 1500 m/s.", "4500", ["Borish vaqti: 6 : 2 = 3 sekund.", "3 × 1500 = 4500 m."], 62, "Tovush to‘lqini yetib borib", unit="m", variant=True),
        ch("Ikki katta suv havzasini tutashtiruvchi tor yo‘lak nima?", ["Bo‘g‘iz", "Qo‘ltiq", "Shelf", "Orol"], ["Gibraltar shunga misol.", "U bo‘g‘iz deyiladi."], 61, "Gibraltar bo‘g‘izi Atlantika okeanini"),
        ch("Qaysi biri ichki dengiz?", ["Qora dengiz", "Bering dengizi", "Arabiston dengizi"], ["Bering va Arabiston — chekka dengizlar.", "Qora dengiz quruqlik ichiga kirib borgan."], 61, "Qora dengiz ichki dengizlardir"),
        ch("Shelf nima?", ["Materikning 200 m gacha chuqurlikdagi davomi", "Okeanning eng chuqur joyi", "Suv ostidagi vulqon"], ["U qirg‘oqqa tutashgan sayoz joy.", "Chuqurligi 200 m dan oshmaydi."], 61, "Uning chuqurligi 200 m dan oshmaydi", fig="p061-okean-tubi"),
        ch("Okean chuqurligi qaysi asbob bilan o‘lchanadi?", ["Exolot", "Seysmograf", "Termometr", "Nivelir"], ["Asbob tubga tovush yuboradi.", "Bu — exolot."], 61, "chuqurligi exolot deb ataladigan asbob bilan", fig="p062-exolot"),
        ch("Bengaliya va Fors qo‘ltiqlari qaysi okeanda?", ["Hind", "Tinch", "Atlantika", "Shimoliy Muz"], ["Ular Hindiston va Arabiston yarimorollari yonida.", "Bu — Hind okeani."], 61, "Hind okeanining Bengaliya va Fors qo‘ltiqlari"),
        ch("Qirg‘oqdan uzoqlashganda qaysi tartib to‘g‘ri?", ["Shelf, materik yonbag‘ri, okean tubi", "Okean tubi, shelf, materik yonbag‘ri", "Materik yonbag‘ri, okean tubi, shelf"], ["Avval sayoz joy keladi.", "Keyin qiya yonbag‘ir, so‘ng okean tubi."], 61, "Undan chuqurda okean tagi boshlanadi", fig="p061-okean-tubi"),
    ])

lesson("Daryolar",
    figures=[pic(B + "p063-daryo-vodiysi.webp", 63, "36,352,210,550", raw=True), pic(B + "p064-daryo-havzasi.webp", 64, "94,336,406,561", raw=True),
             pic(B + "p065-sharshara.webp", 65, "37,46,214,157", raw=True), pic(B + "p065-niagara.webp", 65, "226,46,420,157", raw=True)],
    cards=[
        card("Daryo nima?", "Daryo — chuqurlikda oqayotgan suv oqimi. U oqadigan chuqur joy o‘zan deyiladi. Daryo boshlanadigan joy — manba, quyiladigan joy — mansab. Unga yondan qo‘shiladigan kichik daryolar — irmoqlar.", [63, 64], ["chuqurlikda oqayotgan suv oqimi daryo deb ataladi", "quyiladigan joyi daryoning mansabi deyiladi"], fig="p063-daryo-vodiysi"),
        card("Havza va suvayirg‘ich", "Suvi bitta daryoga yig‘iladigan maydon — daryo havzasi. Qo‘shni havzalarni suvayirg‘ich ajratadi, u ko‘pincha tog‘ cho‘qqilaridan o‘tadi. Eng katta havza — Amazonkaniki, 7 mln km².", 64, "havzalarini bir-biridan ajratib turadigan chegara suvayirg‘ich", fig="p064-daryo-havzasi"),
        card("Tog‘ va tekislik daryosi", "Tog‘ daryosi tez oqadi, vodiysi tor va chuqur. Tekislikda daryo keng yoyilib, sekin oqadi: og‘ir toshlar tog‘da qoladi, qum va loyqa tekislikda cho‘kadi.", 65, "Daryo tekislikka chiqqanda esa suvdan qum va loyqa cho‘kib qoladi"),
        card("Sharsharalar", "Suv baland joydan tushsa, sharshara bo‘ladi. Eng balandi — Janubiy Amerikadagi Anxel, 1054 m. Niagara 48 m, Viktoriya 120 m, lekin ularning suvi ko‘p.", 65, "Churun daryosidagi Anxel sharsharasi", figs=["p065-sharshara", "p065-niagara"]),
        card("Daryoga suv qayerdan keladi?", "Daryolar yomg‘ir, qor, muz va buloq suvlaridan to‘yinadi. Amudaryo va Zarafshon tog‘ muzliklaridan suv oladi va yozda sersuv bo‘ladi. Sirdaryo aralash to‘yinadi.", 65, "Amudaryo bilan Zarafshon daryosi ana shunday daryolar"),
    ],
    examples=[
        ex("Nega yozda to‘ladi?", "Amudaryo nega qishda emas, yozda sersuv bo‘ladi?", ["U tog‘ qori va muzliklardan suv oladi.", "Muzliklar yozda eriydi."], "Yozda muzliklar erigani uchun", 65, "Ular yozda sersuv bo‘ladi"),
        ex("Tog‘ daryosimi?", "Daryo tor darada shovqin bilan juda tez oqyapti. U qanday daryo?", ["Tez oqim va tor vodiy — tog‘ belgisi.", "Tekislikda daryo sekin oqadi."], "Tog‘ daryosi", 64, "nda juda tez oqadi, vodiylari tor va chuqur"),
    ],
    qs=[
        ch("Daryo boshlanadigan joy nima deyiladi?", ["Manba", "Mansab", "Irmoq", "Delta"], ["Daryoning boshi va quyilish joyi bor.", "Boshi — manba."], 63, "Daryo boshlanadigan joy uning man", fig="p064-daryo-havzasi"),
        ch("Bosh daryoga yondan quyiladigan kichik daryo nima?", ["Irmoq", "Suvayirg‘ich", "O‘zan", "Mansab"], ["U asosiy daryoni suvga boyitadi.", "Bu — irmoq."], 63, "tomonlardan kelib quyiladigan", fig="p064-daryo-havzasi"),
        ch("Ikki daryo havzasini nima ajratib turadi?", ["Suvayirg‘ich", "Sharshara", "Delta"], ["Tog‘larda u cho‘qqilar bo‘ylab o‘tadi.", "Bu chegara suvayirg‘ich deyiladi."], 64, "havzalarini bir-biridan ajratib turadigan chegara suvayirg‘ich"),
        ch("Dunyodagi eng baland sharshara qaysi?", ["Anxel", "Niagara", "Viktoriya"], ["Niagara 48 m, Viktoriya 120 m.", "Anxel — 1054 m."], 65, "Churun daryosidagi Anxel sharsharasi"),
        ch("Tekislik daryosi tog‘ daryosidan nimasi bilan farq qiladi?", ["Sekin oqadi va keng yoyiladi", "Tezroq oqadi", "Vodiysi tor va chuqur"], ["Tekislikda yer qiya emas.", "Shuning uchun suv sekin va keng oqadi."], 65, "keng o‘zanda yoyilib, sekin oqadi"),
        ch("Sirdaryo qanday to‘yinadi?", ["Aralash", "Faqat yomg‘irdan", "Faqat buloqdan"], ["Unga yomg‘ir, qor va yer osti suvlari tushadi.", "Bunday to‘yinish aralash deyiladi."], 65, "aralash to‘yinuvchi daryolar deyiladi"),
        ch("Daryo tekislikka chiqqanda nima cho‘kadi?", ["Qum va loyqa", "Faqat katta toshlar", "Hech narsa"], ["Katta toshlar tog‘da qoladi.", "Oqim sekinlashgach, qum va loyqa cho‘kadi."], 65, "Daryo tekislikka chiqqanda esa suvdan qum va loyqa cho‘kib qoladi"),
    ])

lesson("Ko‘llar va muzliklar",
    figures=[pic(B + "p067-oqmas-oqar-kol.webp", 67, "39,437,412,558", raw=True), pic(B + "p068-tog-muzligi.webp", 68, "59,46,241,170", raw=True),
             pic(B + "p069-antarktida-muzligi.webp", 69, "53,47,228,177", raw=True), pic(B + "p069-aysberg.webp", 69, "247,47,420,177", raw=True)],
    cards=[
        card("Ko‘l nima?", "Tabiiy chuqurlikda to‘plangan suv — ko‘l. U okean bilan tutashmaydi. Eng katta ko‘l — Kaspiy, 376 ming km². Eng chuquri — Baykal, 1620 m.", 66, "Eng katta ko‘l Kaspiy ko‘li"),
        card("Ko‘llar qanday paydo bo‘ladi?", "Yer po‘sti cho‘kib yoki yorilib, tektonik ko‘l hosil bo‘ladi: Issiqko‘l, Baykal. Tog‘ qulab vodiyni to‘ssa, to‘g‘on ko‘l bo‘ladi: Sarez. Daryoning eski o‘zanida esa o‘zan ko‘l qoladi.", 67, "tog‘lar qulab, vodiyni to‘sib qolishidan vujudga keladi"),
        card("Oqar va oqmas ko‘l", "Ko‘ldan daryo oqib chiqsa, u oqar ko‘l: Baykaldan Angara daryosi chiqadi. Daryo chiqmasa — oqmas: Kaspiy, Orol. Issiq joyda oqmas ko‘l suvi sho‘r bo‘ladi, chunki suv bug‘lanib, tuz qoladi. Eng sho‘ri — O‘lik dengiz.", 67, "suv bug‘lanib ketib, suvda erigan tuzlar qoladi", fig="p067-oqmas-oqar-kol"),
        card("Muzliklar", "Sovuq joylarda qor erib ulgurmaydi, zichlashib muzga aylanadi. Muzlik hosil bo‘ladigan eng quyi balandlik — qor chizig‘i. Amudaryo, Sirdaryo va Zarafshon suvining ko‘p qismini tog‘ muzliklari beradi.", 68, "Qor yig‘iladigan va muzlik hosil bo‘ladigan balandlikning quyi chegarasi", fig="p068-tog-muzligi"),
        card("Aysberglar", "Antarktida va Grenlandiya qalin muz bilan qoplangan. Muzlik dengizga siljib, sinib tushsa, suzuvchi muz tog‘i — aysberg bo‘ladi. Uning katta qismi suv tagida, shuning uchun u kemalar uchun xavfli.", 68, "Aysbergning katta qismi suv tagida bo‘ladi", figs=["p069-antarktida-muzligi", "p069-aysberg"]),
    ],
    examples=[
        ex("Oqarmi yoki oqmas?", "Baykalga 300 dan ortiq daryo quyiladi, bittasi — Angara oqib chiqadi. Bu qanday ko‘l?", ["Ko‘ldan daryo chiqyaptimi? Ha, Angara.", "Demak, ko‘l oqar."], "Oqar ko‘l", 67, "Angara daryosi oqib chiqadi", fig="p067-oqmas-oqar-kol"),
        ex("Kema va muz tog‘i", "Kemachi kichik muz tepasini ko‘rdi. Nega u uzoqdan aylanib o‘tishi kerak?", ["Aysbergning ko‘p qismi suv ostida.", "Kema ko‘rinmas muzga urilishi mumkin."], "Muzning katta qismi suv ostida yashirin", 68, "Aysbergning katta qismi suv tagida bo‘ladi", fig="p069-aysberg"),
    ],
    qs=[
        ch("Dunyodagi eng chuqur ko‘l qaysi?", ["Baykal", "Kaspiy", "Orol", "Sarez"], ["Kaspiy eng katta ko‘l.", "Eng chuquri — Baykal, 1620 m."], 66, "Eng chuqur ko‘l — Baykal"),
        ch("Sarez ko‘li qanday hosil bo‘lgan?", ["Tog‘ qulab, vodiyni to‘sgan", "Odamlar to‘g‘on qurgan", "Vulqon og‘zi suvga to‘lgan"], ["U Pomir tog‘laridagi to‘g‘on ko‘l.", "Qulagan tog‘ daryo yo‘lini to‘sgan."], 67, "tog‘lar qulab, vodiyni to‘sib qolishidan vujudga keladi"),
        ch("Oqmas ko‘l deb nimaga aytiladi?", ["Undan daryo oqib chiqmaydigan ko‘lga", "Suvi muzlagan ko‘lga", "Daryo quyilmaydigan ko‘lga"], ["Daryolar quyilishi mumkin.", "Ammo birorta daryo oqib chiqmaydi."], 67, "bunday ko‘l oqmas ko‘l deyiladi", fig="p067-oqmas-oqar-kol"),
        ch("Issiq o‘lkadagi oqmas ko‘l suvi nega sho‘r bo‘ladi?", ["Suv bug‘lanadi, tuz qoladi", "Unga dengiz quyiladi", "Baliqlar tuz chiqaradi"], ["Issiqda suv tez bug‘lanadi.", "Tuz bug‘lanmaydi va yig‘ilib boradi."], 67, "suv bug‘lanib ketib, suvda erigan tuzlar qoladi"),
        ch("Muzlikdan sinib, dengizda suzib yuradigan muz tog‘i nima?", ["Aysberg", "Geyzer", "Shelf", "Qor chizig‘i"], ["«Iys» — muz, «berg» — tog‘.", "Bu — aysberg."], 68, "Bular aysberglar deyiladi", fig="p069-aysberg"),
        ch("Qor chizig‘i nima?", ["Muzlik hosil bo‘ladigan balandlikning quyi chegarasi", "Tog‘ning eng baland cho‘qqisi", "Daryoning boshlanish joyi"], ["Undan pastda qor yozda erib ketadi.", "Undan yuqorida muzlik hosil bo‘ladi."], 68, "Qor yig‘iladigan va muzlik hosil bo‘ladigan balandlikning quyi chegarasi", fig="p068-tog-muzligi"),
        ch("Qaysi ko‘l tektonik yo‘l bilan hosil bo‘lgan?", ["Issiqko‘l", "Sarez", "Suv ombori"], ["Tektonik ko‘llar Yer po‘sti yorilgan joyda bo‘ladi.", "Issiqko‘l va Baykal — shunday."], 67, "Issiqko‘l va Baykal ko‘llari shunday ko‘llardir"),
    ])

lesson("Yer osti suvlari",
    figures=[pic(B + "p070-buloq.webp", 70, "169,47,436,183", raw=True), pic(B + "p069-artezian.webp", 69, "205,460,400,583", raw=True)],
    cards=[
        card("Suv yerga qanday shimiladi?", "Yomg‘ir va qor suvi g‘ovak jinslardan o‘tib, chuqurga tushadi. Shag‘al va qum suvni yaxshi o‘tkazadi. Gil, granit va ohaktosh yaxshi o‘tkazmaydi, suv ularning ustida to‘planadi.", 69, "al, qum suvni yaxshi o‘tkazadi", fig="p070-buloq"),
        card("Grunt suvi va buloq", "Yer yuzasiga yaqin g‘ovak jinslardagi suv — grunt suvi. U qish va bahorda ko‘tariladi, yozda pasayadi. Jar va vodiylarda yer yuziga chiqsa, buloq bo‘ladi.", 70, "Yer yuzasidagi g‘ovak jinslar orasidagi suvlar grunt suvi", fig="p070-buloq"),
        card("Artezian quduq", "Ikki suv o‘tkazmaydigan qatlam orasidagi suv bosim ostida bo‘lishi mumkin. Shunday joyni burg‘ilasa, suv o‘zi otilib chiqadi — bu artezian quduq. Rasmda A — grunt suvli qatlam, B — bosimli suvli qatlam.", [69, 70], ["Qatlamlar orasidagi bosimli suvli qatlam", "dan suv o‘zi oqib, ba‘zan otilib chiqadi"], fig="p069-artezian"),
        card("Mineral suvlar", "Chuqurdagi suv issiq, unda tuz va minerallar erigan bo‘ladi. Bu mineral suv, u bilan kasalliklar davolanadi: Toshkent, Chimyon, Chortoq suvlari. Yer osti suvi cheklangan, uni tejash kerak.", 70, "Toshkent, Chimyon, Chortoq mineral suvlari"),
    ],
    examples=[
        ex("Qayerda ko‘lmak qoladi?", "Bir joy qumli, ikkinchisi gilli. Yomg‘irdan keyin qaysi birida ko‘lmak uzoq turadi?", ["Qum suvni tez o‘tkazadi.", "Gil suvni yaxshi o‘tkazmaydi."], "Gilli joyda", 69, "Granit, ohaktosh, qumtosh, gil singari jinslar suvni yaxshi"),
        ex("Quduq nega bahorda to‘ladi?", "Hovlidagi quduq suvi bahorda ko‘tarilib, kuz boshida pasaydi. Nega?", ["Quduqda grunt suvi bor.", "Bahorda qor eriydi va yomg‘ir ko‘p yog‘adi."], "Grunt suvi qor va yomg‘irdan to‘yinadi", 70, "Yozda, kuz boshida esa pasayib qoladi"),
    ],
    qs=[
        ch("Qaysi jins suvni yaxshi o‘tkazadi?", ["Shag‘al", "Gil", "Granit"], ["G‘ovak jinsdan suv oson o‘tadi.", "Shag‘al — shunday jins."], 69, "al, qum suvni yaxshi o‘tkazadi", fig="p070-buloq"),
        ch("Grunt suvi yer yuziga chiqqan joy nima deyiladi?", ["Buloq", "Ko‘l", "Aysberg", "Bo‘g‘iz"], ["U jarlar va daryo vodiylarida uchraydi.", "Bu — buloq."], 70, "siga chiqib, buloqlarni hosil qiladi", fig="p070-buloq"),
        ch("Suv bosim bilan o‘zi otilib chiqadigan quduq qanday ataladi?", ["Artezian", "Tektonik", "Grunt"], ["Suv ikki o‘tkazmaydigan qatlam orasida siqilgan.", "Bunday quduq artezian deyiladi."], 70, "artezian quduqlar deyiladi", fig="p069-artezian"),
        ch("Grunt suvlari sathi qachon yuqori bo‘ladi?", ["Qish va bahorda", "Yoz o‘rtasida", "Kuz boshida"], ["Qor eriganda va yomg‘ir yog‘ganda suv ko‘payadi.", "Bu qish va bahorga to‘g‘ri keladi."], 70, "Grunt suvlari sathi qish va bahorda"),
        ch("Mineral suv oddiy suvdan nimasi bilan farq qiladi?", ["Unda tuz va minerallar erigan", "U faqat okeanda bo‘ladi", "U hech qachon isimaydi"], ["U chuqur qatlamlardan chiqadi.", "Yo‘lda tuz va minerallarni eritib oladi."], 70, "tarkibida turli tuzlar hamda minerallar erigan"),
        ch("Shifobaxsh Chortoq va Chimyon suvlari qaysi mamlakatda?", ["O‘zbekistonda", "Islandiyada", "Hindistonda"], ["Toshkent mineral suvi ham shu ro‘yxatda.", "Ular O‘zbekistonda."], 70, "Toshkent, Chimyon, Chortoq mineral suvlari"),
    ])
sys.exit(finish())
