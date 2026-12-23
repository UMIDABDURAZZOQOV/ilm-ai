import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B, B5 = "geografiya-6/", "geografiya-5/"
start("geo-uz-g6-p1", 8, "Yevrosiyo o‘lkalari", "grade6/g6p1-ch08-yevrosiyo-olkalari.json", first=57)
olk = pic(B + "p137-yevrosiyo-olkalari.webp", 137, "0,0,1,1", raw=True)

lesson("Yevrosiyo o‘lkalari va inson izi",
    figures=[olk],
    cards=[
        card("Odam o‘zgartirgan tabiat", "Dashtning 80 % i haydalib, dala va shaharga aylangan. Odam yaratgan bunday joy antropogen tabiat kompleksi deyiladi.", 135, "kashtan tuproqli dashtlarning 80 % maydoni"),
        card("Tabiatni asrash", "Qo‘riqxona va milliy bog‘larda noyob joy, o‘simlik va hayvon asl holida saqlanadi. Chatqol, Issiqko‘l, Belovej — shular qatorida.", 135, "Osiyoda Chatqol, Issiqko‘l, Barguzin"),
        card("Rayonlashtirish", "Materikni tabiati har xil qismlarga ajratish tabiiy geografik rayonlashtirish deyiladi.", 136, "Tabiiy geografik rayonlashtirish deganda", rule=True),
        card("14 ta o‘lka", "Yevrosiyo 14 ta yirik o‘lkaga bo‘lingan. O‘zbekiston O‘rta Osiyo o‘lkasida — xaritada X raqami, sariq rang.", 136, "14 ta yirik tabiiy geografik o‘lkalarga", fig="p137-yevrosiyo-olkalari"),
    ],
    examples=[
        ex("Xaritadan o‘qiymiz", "Xaritada XIII raqamli o‘lka qaysi?", ["Ro‘yxatdan XIII ni topamiz.", "Janubiy Osiyo — Hindiston joylashgan yer."], "Janubiy Osiyo", 136, "Janubiy Osiyo, Janubi-sharqiy Osiyo", fig="p137-yevrosiyo-olkalari"),
        ex("Tabiiymi?", "Paxta dalasi, Chatqol qo‘riqxonasi, Toshkent shahri. Qaysi biri antropogen?", ["Dala va shaharni odam yaratgan.", "Qo‘riqxona asl holida."], "Paxta dalasi va shahar", 135, "turli ekin maydonlari kabi antropogen"),
    ],
    qs=[
        ch("O‘zbekiston qaysi o‘lkada?", ["O‘rta Osiyo", "Old Osiyo", "Markaziy Osiyo", "Janubiy Osiyo"], ["Xaritada X raqami.", "O‘rta Osiyo."], 136, "O‘zbekiston joylashgan O‘rta Osiyo o‘lkasi", fig="p137-yevrosiyo-olkalari"),
        num("Yevrosiyo nechta yirik tabiiy o‘lkaga bo‘lingan?", "14", ["Ro‘yxatdagi oxirgi raqam — XIV.", "14 ta."], 136, "14 ta yirik tabiiy geografik o‘lkalarga", fig="p137-yevrosiyo-olkalari"),
        ch("Antropogen kompleks qaysi?", ["Bug‘doy dalasi", "Tog‘ muzligi", "Qo‘riqxona o‘rmoni"], ["«Antropos» — odam.", "Dalani odam yaratgan."], 135, "turli ekin maydonlari kabi antropogen"),
        ch("Chatqol nima?", ["Qo‘riqxona", "Cho‘l", "Orol"], ["U O‘zbekiston tog‘larida.", "Qo‘riqxona."], 135, "Osiyoda Chatqol, Issiqko‘l, Barguzin"),
        ch("Xaritada V raqamli o‘lka qaysi?", ["G‘arbiy Sibir", "Shimoliy Yevropa", "Uzoq Sharq"], ["Ro‘yxatga qarang: V.", "G‘arbiy Sibir."], 136, "Sharqiy Yevropa, G‘arbiy Sibir, Sharqiy Sibir", fig="p137-yevrosiyo-olkalari"),
        ch("Rayonlashtirish nima?", ["Tabiati har xil qismlarga ajratish", "Davlat chegarasini chizish", "Shahar qurish"], ["Asosi — tabiiy sharoit.", "Materik qismlarga ajratiladi."], 136, "Tabiiy geografik rayonlashtirish deganda"),
    ])

lesson("O‘rta Yevropa: Alp va Karpat",
    figures=[ours(B + "m-orta-yevropa.webp"), table("solish", ["", "Alp", "Karpat"], [["Uzunligi", "1200 km", "1500 km"], ["Eng baland joyi", "Monblan, 4807 m", "Gerlaxovski-Shtit, 2655 m"], ["Iqlimi", "Yumshoq, juda nam", "Biroz kontinental"], ["Boyligi", "Muzlik va daryolar", "O‘rmon, neft, tuz"]])],
    cards=[
        card("Yosh tog‘lar", "Alp va Karpat Alp burmalanishida ko‘tarilgan. Ular O‘rta Yevropada yoy shaklida cho‘zilgan.", 138, "Alp tog‘ burmalanishida vujudga kelgan eng yosh", fig="m-orta-yevropa"),
        card("Alp", "Uzunligi 1200 km, eng baland cho‘qqisi — Monblan, 4807 m. Yiliga 2000–3000 mm yog‘in yog‘adi, muzlik ko‘p. Reyn va Rona shu yerdan boshlanadi.", [138, 139], ["qismida joylashgan besh qirrali Monblan", "Bu muzliklardan Reyn, Rona"], fig="solish"),
        card("Karpat", "Alpdan past, 2655 m gacha. Buk, eman, qarag‘ay o‘rmonlariga boy. Oder va Visla shu yerdan boshlanadi.", 139, "Oder, Visla daryolari Karpatdan boshlanadi", fig="m-orta-yevropa"),
        card("Planina va pushta", "Tog‘dagi yaylov — planina. Pasttekislikda saqlangan dasht — pushta.", 139, "Pasttekisliklarda ah- yon-ahyonda pushta"),
    ],
    examples=[
        ex("Alp nega daryolar vatani?", "Reyn, Rona va boshqa daryolar Alpdan boshlanadi. Nega?", ["Yog‘in 2000–3000 mm.", "Muzliklar yil bo‘yi eriydi."], "Yog‘in va muzlik ko‘p", 139, "Yiliga 2 000 — 3 000 mm atrofida", fig="m-orta-yevropa"),
        ex("Balandlik farqi", "Monblan 4807 m, Gerlaxovski-Shtit 2655 m. Farqi qancha?", ["4807 − 2655 = 2152."], "2152 m", 139, "qisidir (2 655 m)", fig="solish"),
    ],
    qs=[
        ch("Alp tog‘larining eng baland cho‘qqisi qaysi?", ["Monblan", "Elbrus", "Denali", "Chogori"], ["4807 m.", "Monblan."], 138, "qismida joylashgan besh qirrali Monblan", fig="m-orta-yevropa"),
        ch("Qaysi daryo Alpdan boshlanadi?", ["Reyn", "Volga", "Visla"], ["Visla — Karpatdan.", "Reyn."], 139, "Bu muzliklardan Reyn, Rona", fig="m-orta-yevropa"),
        ch("Pushta nima?", ["Dasht", "Tog‘ yaylovi", "Muzlik"], ["Tog‘ yaylovi — planina.", "Pushta — dasht."], 139, "Pasttekisliklarda ah- yon-ahyonda pushta"),
        ch("Karpatning eng katta boyligi nima?", ["O‘rmon", "Olmos", "Cho‘l"], ["Uni «o‘rmonli Karpat» deyishadi.", "O‘rmon."], 139, "Karpatning eng katta tabiiy boyligi"),
        ch("Qaysi tog‘ balandroq?", ["Alp", "Karpat", "Ikkalasi teng"], ["4807 m va 2655 m.", "Alp."], 138, "Alp tog‘larining eng baland joyi", fig="solish"),
        ch("Alp va Karpat qanday tog‘lar?", ["Yosh burmali", "Juda keksa", "Faqat vulqonli"], ["Ular o‘tkir cho‘qqili va baland.", "Yosh burmali tog‘lar."], 138, "Alp tog‘ burmalanishida vujudga kelgan eng yosh"),
    ])

lesson("Sharqiy Yevropa tekisligi",
    figures=[ours(B + "m-sharqiy-yevropa.webp")],
    cards=[
        card("Katta tekislik", "Maydoni qariyb 4 mln km². Qadimgi, barqaror platformada yotadi, shuning uchun tekis va zilzila kam.", 140, "Sharqiy Yevropa platformasida tashkil topgan", fig="m-sharqiy-yevropa"),
        card("Boyliklari", "Kursk va Krivoy Rogda temir, Donetskda toshko‘mir, Volga-Uralda neft bor.", 140, "Krivoy Rogdagi temir koni, Kursk magnit"),
        card("Iqlimi", "G‘arbda qish −6…−8 °C, sharqda −10…−20 °C. Yog‘in g‘arbdan sharqqa kamayadi: 800 dan 600 mm gacha, Kaspiy bo‘yida 200 mm.", 141, "Tekislikning g‘arbida qish yumshoq"),
        card("Daryolari", "Volga, Ural Kaspiyga, Dnepr Qora dengizga oqadi. Pechora va Shimoliy Dvina shimolga oqadi.", 141, "eng yirik daryolar Volga, Dnepr va Ural", fig="m-sharqiy-yevropa"),
        card("Hamma zonalar bir joyda", "Shimoldan janubga tundra, tayga, aralash va keng bargli o‘rmon, dasht, cho‘l ketma-ket keladi. Tog‘ to‘siq bo‘lmagani uchun chiziqlar aniq ko‘rinadi.", 141, "Sharqiy Yevropa tekisligida shimoldan janubga"),
    ],
    examples=[
        ex("Shimoldan janubga sayohat", "Pechoradan Kaspiyga borsangiz, qaysi zonalarni ko‘rasiz?", ["Avval tundra va tayga.", "Keyin keng bargli o‘rmon, dasht, oxirida cho‘l."], "Tundra → tayga → o‘rmon → dasht → cho‘l", 141, "Sharqiy Yevropa tekisligida shimoldan janubga", fig="m-sharqiy-yevropa"),
        ex("Nega zilzila kam?", "Sharqiy Yevropada kuchli zilzila deyarli bo‘lmaydi. Nega?", ["U plita o‘rtasida.", "Platforma qadimgi va mustahkam."], "Mustahkam platformada joylashgan", 140, "Sharqiy Yevropa platformasida tashkil topgan"),
    ],
    qs=[
        ch("Volga qayerga quyiladi?", ["Kaspiyga", "Qora dengizga", "Boltiqqa"], ["Xaritadan quyi oqimini kuzating.", "Kaspiy."], 141, "eng yirik daryolar Volga, Dnepr va Ural", fig="m-sharqiy-yevropa"),
        ch("Shimolga oqadigan daryo qaysi?", ["Pechora", "Dnepr", "Ural"], ["Dnepr va Ural janubga oqadi.", "Pechora."], 141, "daryolari Pechora, Mezen, Shimoliy", fig="m-sharqiy-yevropa"),
        ch("Yog‘in qaysi tomonga kamayadi?", ["G‘arbdan sharqqa", "Sharqdan g‘arbga", "O‘zgarmaydi"], ["Nam havo Atlantikadan keladi.", "Sharqqa kamayadi."], 141, "miqdori g‘arbdan sharq tomonga kamayib"),
        ch("Donetsk havzasi nimaga boy?", ["Toshko‘mirga", "Olmosga", "Oltinga"], ["Bu yoqilg‘i.", "Toshko‘mir."], 140, "chora va Donetsk havzalaridagi toshko‘mir"),
        ch("Tekislikning eng janubi-sharqida qaysi zona bor?", ["Cho‘l", "Tundra", "Tayga"], ["Kaspiy bo‘yida yog‘in 200 mm.", "Cho‘l."], 141, "garchilik (200 mm) Kaspiybo‘yi", fig="m-sharqiy-yevropa"),
        ch("Bu yerda tabiat zonalari nega aniq ko‘rinadi?", ["Tekis, tog‘ to‘sig‘i yo‘q", "Vulqon ko‘p", "Aholi kam"], ["Tog‘ zonalarni buzadi.", "Tekislikda ular to‘g‘ri chiziq bo‘lib keladi."], 140, "turli kengliklarda joy"),
    ])

lesson("G‘arbiy va Sharqiy Sibir",
    figures=[ours(B + "m-sibir.webp"), table("sibir", ["", "G‘arbiy Sibir", "Sharqiy Sibir"], [["Relyefi", "Pasttekislik, 300 m gacha", "Yassitog‘lik, 400–600 m"], ["Qishi", "−25…−30 °C", "−20…−40 °C, Oymyakonda −71 °C"], ["Daryolari", "Ob, Irtish", "Yenisey, Lena, Kolima"], ["Boyligi", "Neft, ko‘mir", "Olmos, ko‘mir"]])],
    cards=[
        card("G‘arbiy Sibir", "Dunyodagi eng katta pasttekisliklardan biri. Balandligi 300 m dan oshmaydi, botqoq ko‘p. Neft va ko‘mirga boy.", 142, "mutlaq balandligi 300 m dan oshmaydi", fig="m-sibir"),
        card("Sharqiy Sibir", "Yeniseydan sharqda. Qadimgi platforma ustidagi yassitog‘lik. Eng baland joyi — Putorana, 1701 m.", 143, "Putorana tog‘larida balandlik 1 701 m", fig="m-sibir"),
        card("Keskin kontinental iqlim", "Sharqiy Sibirda qish juda sovuq, yoz iliq. Oymyakonda qishda −71 °C, yozda +36 °C kuzatilgan.", 143, "yillik havo harorati tafovuti juda katta", fig="sibir"),
        card("Daryolar", "Ob, Irtish, Yenisey, Lena, Kolima — hammasi shimolga, Shimoliy Muz okeaniga oqadi.", 142, "Shimoliy Muz okeani havzasiga kiradi", fig="m-sibir"),
        card("Muzloq yer va tayga", "Shimolda yer yil bo‘yi muzlab yotadi. Janubroqda tayga: qarag‘ay, kedr, tilog‘och. Oq ayiq, qutb tulkisi, bug‘u yashaydi.", 143, "muzloq yerlar katta maydonni"),
    ],
    examples=[
        ex("Daryo nega toshadi?", "Ob bahorda janubda eriydi, shimolda hali muz. Nima bo‘ladi?", ["Janubdan suv keladi.", "Shimoldagi muz yo‘lni to‘sadi."], "Suv toshib, yerni botqoq qiladi", 142, "janubdan shimolga tomon salgina nishab", fig="m-sibir"),
        ex("Uy ustunda", "Yoqutistonda uylar ustunlar ustiga quriladi. Nega?", ["Uy issig‘i muzloq yerni eritadi.", "Yer cho‘ksa, uy qiyshayadi."], "Muzloq yer erib ketmasligi uchun", 143, "muzloq yerlar katta maydonni"),
    ],
    qs=[
        ch("G‘arbiy va Sharqiy Sibirni qaysi daryo ajratadi?", ["Yenisey", "Volga", "Amur"], ["Xaritaning o‘rtasiga qarang.", "Yenisey."], 142, "da G‘arbiy Sibir pasttekisligidan sharqda", fig="m-sibir"),
        ch("G‘arbiy Sibirning asosiy boyligi nima?", ["Neft", "Olmos", "Marvarid"], ["Cho‘kindi jins qalin.", "Neft."], 142, "Neft va ko‘mir hududning asosiy", fig="sibir"),
        ch("Sibir daryolari qayerga oqadi?", ["Shimoliy Muz okeaniga", "Hind okeaniga", "Kaspiyga"], ["Yer shimolga nishab.", "Shimoliy Muz okeani."], 142, "Shimoliy Muz okeani havzasiga kiradi", fig="m-sibir"),
        ch("Sharqiy Sibir relyefi asosan qanday?", ["Yassitog‘lik", "Pasttekislik", "Cho‘l tekisligi"], ["Pasttekislik — G‘arbiy Sibir.", "Yassitog‘lik."], 143, "O‘lkaning relyefi, asosan, yassi tog‘liklardan", fig="sibir"),
        ch("Sharqiy Sibirda iqlim qanday?", ["Keskin kontinental", "Dengiz", "Musson"], ["Yoz va qish farqi juda katta.", "Keskin kontinental."], 143, "uning keskin kontinentalligidir"),
        num("Oymyakonda qishda −71 °C, yozda +36 °C bo‘lgan. Farqi necha °C?", "107", ["71 + 36.", "107."], 143, "Oymyakonda qishda harorat –71 °C ga", unit="°C"),
    ])

lesson("Markaziy Osiyo",
    figures=[ours(B + "m-markaziy-osiyo.webp")],
    cards=[
        card("Qayerda?", "Xitoyning g‘arbi va Mongoliya. Bu O‘rta Osiyo emas: O‘zbekiston O‘rta Osiyoda, Markaziy Osiyo tabiiy o‘lkasi esa undan sharqda.", 144, "Bu o‘lkada Xitoy va Mongoliya hududidagi", fig="m-markaziy-osiyo"),
        card("Tog‘lar va botiqlar", "Tibet, Qoraqurum, Kunlun, Oltoy, Tyanshan. Eng baland joy — Chogori, 8611 m. Eng past — To‘rfon botig‘i, −154 m.", 144, "Qoraqurum tizmasidagi Chogori cho‘qqisi", fig="m-markaziy-osiyo"),
        card("Nega quruq?", "Baland tog‘lar nam havoni to‘sadi. Taklamakon va Gobida yiliga 100 mm dan kam yog‘in yog‘adi. Qish qattiq: shimolda −24 °C.", 144, "Gobi cho‘llarida 100 mm dan kam"),
        card("Daryo va ko‘llar", "Tarim kabi daryolar cho‘lda qurib qoladi — berk havza. Lobnor ko‘lining maydoni o‘zgarib turadi. Sharqdagi daryolar Tinch va Hind okeaniga boradi.", 145, "Ko‘llaridan Lobnor (maydoni o‘zgarib turadi)", fig="m-markaziy-osiyo"),
    ],
    examples=[
        ex("Balandlik farqi", "Chogori 8611 m, To‘rfon −154 m. Farq qancha?", ["8611 + 154 = 8765."], "8765 m", 144, "nuqtasi Taklamakon cho‘lidagi To‘rfon"),
        ex("Cho‘l atrofida tog‘", "Taklamakonni uch tomondan tog‘ o‘ragan. Bu iqlimga qanday ta’sir qiladi?", ["Bulut tog‘dan o‘tolmaydi.", "Yomg‘ir tashqi yonbag‘irda qoladi."], "Ichkari juda quruq bo‘ladi", 144, "Gobi cho‘llarida 100 mm dan kam", fig="m-markaziy-osiyo"),
    ],
    qs=[
        ch("Gobi nima?", ["Cho‘l", "Daryo", "Ko‘l", "Dengiz"], ["U Mongoliya va Xitoyda.", "Cho‘l."], 144, "Gobi cho‘li joylashgan baland tekislik", fig="m-markaziy-osiyo"),
        ch("Markaziy Osiyoning eng baland cho‘qqisi qaysi?", ["Chogori", "Monblan", "Elbrus"], ["Qoraqurumda, 8611 m.", "Chogori."], 144, "Qoraqurum tizmasidagi Chogori cho‘qqisi", fig="m-markaziy-osiyo"),
        ch("To‘rfon nima?", ["Chuqur botiq", "Baland cho‘qqi", "Daryo"], ["−154 m.", "Botiq."], 144, "nuqtasi Taklamakon cho‘lidagi To‘rfon"),
        ch("Tarim daryosi qaysi havzada?", ["Berk", "Tinch okean", "Hind okeani"], ["U cho‘lda qurib qoladi.", "Berk havza."], 145, "Zulayho va b.) berk havzada", fig="m-markaziy-osiyo"),
        ch("Bu o‘lkada nega yog‘in kam?", ["Okeandan uzoq va tog‘ bilan to‘silgan", "Ekvatorda joylashgan", "Dengiz bo‘yida"], ["Nam havo yetib kelmaydi.", "Shu sababli quruq."], 144, "Gobi cho‘llarida 100 mm dan kam"),
        ch("Tibet nima?", ["Baland tog‘lik", "Pasttekislik", "Yarimorol"], ["Uni «dunyo tomi» deyishadi.", "Baland tog‘lik."], 144, "Tibet tog‘ligi, Qoraqurum", fig="m-markaziy-osiyo"),
    ])

lesson("Sharqiy Osiyo",
    figures=[ours(B + "m-sharqiy-osiyo.webp")],
    cards=[
        card("Qayerda?", "Xitoyning sharqi, Koreya yarimoroli va Yaponiya orollari. Dengiz bo‘ylab minglab kilometrga cho‘zilgan.", 145, "Koreya yarimorolini, Yapon orollarini egallaydi", fig="m-sharqiy-osiyo"),
        card("Buyuk Xitoy tekisligi", "Uni Xuanxe va Yanszi daryolari keltirgan loyqa hosil qilgan. Tuprog‘i unumdor, aholisi juda zich.", 146, "daryolari keltirgan alluvial yotqiziqlardan", fig="m-sharqiy-osiyo"),
        card("Musson iqlimi", "Yozda okeandan nam havo keladi: yog‘inning 80 % i yozda. Qishda shimol sovuq va quruq (−6 °C), janub iliq (+3 °C).", 146, "Yog‘inning qariyb 80 % i yoz oylariga"),
        card("Dehqonchilik", "Yiliga 2–3 marta hosil olinadi. Asosiy ekin — sholi, mashhuri — Xitoy choyi. Paxta, shakarqamish, soya ham ekiladi.", 146, "Bu o‘lkaning asosiy ekini sholi"),
        card("Boyliklar", "Janubiy Xitoy tog‘larida qalay va volfram, sharqda toshko‘mir va temir ko‘p.", 146, "nubiy Xitoy past tog‘lari qalayi"),
    ],
    examples=[
        ex("Sholi nega shu yerda?", "Sholiga suv va issiq kerak. Buyuk Xitoy tekisligi nega mos?", ["Yozda musson yomg‘iri ko‘p.", "Yoz issiq: +26 °C."], "Yozi issiq va seryomg‘ir", 146, "iyulning o‘rtacha harorati +26 °C", fig="m-sharqiy-osiyo"),
        ex("Yozgi yog‘in", "Yillik yog‘in 1000 mm, 80 % i yozda. Yozda necha mm?", ["1000 × 0,8 = 800."], "800 mm", 146, "Yog‘inning qariyb 80 % i yoz oylariga"),
    ],
    qs=[
        ch("Buyuk Xitoy tekisligini nima hosil qilgan?", ["Daryo loyqasi", "Vulqon lavasi", "Muzlik"], ["Xuanxe nomi «sariq daryo» — suvi loyqa.", "Daryo yotqiziqlari."], 146, "daryolari keltirgan alluvial yotqiziqlardan"),
        ch("Sharqiy Osiyoning asosiy ekini nima?", ["Sholi", "Zaytun", "Kakao"], ["U suvda o‘sadi.", "Sholi."], 146, "Bu o‘lkaning asosiy ekini sholi"),
        ch("Qaysi biri Sharqiy Osiyo daryosi?", ["Yanszi", "Gang", "Volga"], ["Gang — Hindistonda.", "Yanszi."], 146, "tekislikdan Xuanxe, Yanszi va boshqa", fig="m-sharqiy-osiyo"),
        ch("Yomg‘ir asosan qachon yog‘adi?", ["Yozda", "Qishda", "Kuzda"], ["Yozgi musson okeandan esadi.", "Yozda."], 146, "Yog‘inning qariyb 80 % i yoz oylariga"),
        ch("Koreya qanday joy?", ["Yarimorol", "Orol", "Cho‘l"], ["Uch tomoni suv.", "Yarimorol."], 145, "Koreya yarimorolini, Yapon orollarini egallaydi", fig="m-sharqiy-osiyo"),
        ch("Janubiy Xitoyda yiliga necha marta hosil olinadi?", ["3 marta", "1 marta", "Hosil olinmaydi"], ["Shimolda ikki marta.", "Janubda hatto uch marta."], 146, "hatto uch marta hosil"),
    ])

lesson("Janubiy Osiyo",
    figures=[ours(B + "m-janubiy-osiyo.webp")],
    cards=[
        card("Uch xil yer", "Shimolda Himolay tog‘lari, o‘rtada Hind-Gang pasttekisligi, janubda Hindiston yarimoroli.", 147, "gan Hindiston yarimorolini va alluvial", fig="m-janubiy-osiyo"),
        card("Himolay — «qorlar makoni»", "Uzunligi 2400 km, o‘rtacha balandligi 6000 m. Eng baland cho‘qqi — Jomolungma, 8848 m. Yosh va serzilzila tog‘.", 147, "Himolay „qorlar makoni“ demakdir", fig="m-janubiy-osiyo"),
        card("Hind-Gang pasttekisligi", "3000 km ga cho‘zilgan, daryo yotqiziqlaridan tuzilgan. Sharqi sernam, toshqin bo‘ladi. G‘arbida Tar cho‘li bor.", [147, 148], ["ligi 3 000 km ga boradigan Hind-Gang", "Tar cho‘lida yiliga 100 — 150 mm"], fig="m-janubiy-osiyo"),
        card("Hindiston yarimoroli", "Qadimgi platforma, temir, marganes, olmos, ko‘mirga boy. G‘arbida G‘arbiy Gatt, sharqida Sharqiy Gatt tog‘lari.", 148, "yarimorolining asosi eng"),
        card("Musson hayoti", "Yozgi musson yomg‘ir keltiradi, dehqon shuni kutadi. G‘arbiy Gattda nam o‘rmon, markazda savanna, deltada mangra o‘sadi.", 148, "Hindiston yarimorolining iqlimi subekvatorial musson"),
    ],
    examples=[
        ex("G‘arbiy Gatt nega nam?", "Musson dengizdan g‘arbdan esadi. Qaysi tog‘ oldida yomg‘ir ko‘p?", ["Shamol birinchi G‘arbiy Gattga uriladi.", "Bulut shu yerda yomg‘ir beradi."], "G‘arbiy Gatt oldida", 148, "G‘arbiy Gatt tog‘larida doimiy yashil", fig="m-janubiy-osiyo"),
        ex("Gang suvi", "Gang quyi oqimida 2500 mm, Tar cho‘lida 125 mm yog‘in. Farqi necha marta?", ["2500 : 125 = 20."], "20 marta", 148, "yog‘in miqdori 2 500 mm ga"),
    ],
    qs=[
        ch("«Himolay» nomi nimani bildiradi?", ["Qorlar makoni", "Katta daryo", "Issiq yer"], ["Tepasi doim oppoq.", "Qorlar makoni."], 147, "Himolay „qorlar makoni“ demakdir"),
        ch("Tar cho‘li qayerda?", ["Hind-Gang pasttekisligi g‘arbida", "Tibetda", "Shri-Lankada"], ["U Hind daryosining sharqida.", "Pasttekislik g‘arbi."], 148, "Tar cho‘lida yiliga 100 — 150 mm", fig="m-janubiy-osiyo"),
        ch("Gang qayerga quyiladi?", ["Bengaliya qo‘ltig‘iga", "Arabiston dengiziga", "Kaspiyga"], ["Arabiston dengiziga Hind quyiladi.", "Bengaliya qo‘ltig‘i."], 148, "Gang va Braxmaputra deltasida", fig="m-janubiy-osiyo"),
        ch("Hindiston yarimoroli nimaga boy?", ["Temir va marganes rudasiga", "Faqat tuzga", "Muzga"], ["Qadimgi kristall jinslarda ruda bor.", "Temir va marganes."], 148, "mir va marganes rudalari, oltin, olmos"),
        ch("Himolay nega serzilzila?", ["Alp-Himolay faol mintaqasida", "Qadimgi platformada", "Okean o‘rtasida"], ["Plitalar to‘qnashgan joy.", "Faol mintaqa."], 147, "Bu mintaqa o‘ta faol bo‘lib"),
        ch("Yarimorolning markazida qaysi tabiat zonasi bor?", ["Savanna", "Tundra", "Tayga"], ["Yozda nam, qishda quruq.", "Savanna."], 148, "markazida savanna o‘rmonlari"),
    ])

lesson("Old Osiyo",
    figures=[ours(B + "m-old-osiyo.webp")],
    cards=[
        card("Qayerda?", "Kichik Osiyo yarimoroli, Arman va Eron tog‘liklari. Sharqda O‘rta Osiyo bilan chegaradosh.", 149, "Old Osiyo o‘lkasi Kichik Osiyo yarimoroli", fig="m-old-osiyo"),
        card("Tog‘li va serzilzila", "Pontiy, Tavr, Zagros, Elburs, Kavkaz tog‘lari bor. Eng baland cho‘qqi — Kavkazdagi Elbrus, 5642 m. O‘lka Alp-Himolay seysmik mintaqasida.", 149, "Old Osiyoning eng baland nuqtasi Kav", fig="m-old-osiyo"),
        card("Iqlimi", "G‘arbda O‘rta dengiz iqlimi, janubi-sharqda subtropik kontinental. Yozda ba’zi joyda +45…+50 °C.", 149, "Yoz oylarida ba‘zi joylarda havo harorati"),
        card("Suvlari", "Daryolari kalta: Kura, Araks, Karun, Atrek. Urmiya va Van — sho‘r ko‘llar.", 150, "Urmiya, Van va boshqa kichik ko‘llar", fig="m-old-osiyo"),
        card("Tabiati", "Yovvoyi tok, xandon pista, xurmo, eman o‘sadi. Tog‘ qo‘yi, jayron, qoplon, chiyabo‘ri yashaydi.", 150, "yovvoyi tok , chirmoviq, xandon pista"),
    ],
    examples=[
        ex("Elbrus va Elburs", "Bu ikki nom bir narsami?", ["Elbrus — Kavkazdagi cho‘qqi.", "Elburs — Erondagi tog‘ tizmasi."], "Yo‘q, ikki xil joy", 149, "Kavkaz, Pontiy, Tavr, Zagros, Elbrus tog‘lari", fig="m-old-osiyo"),
        ex("Nega ichkarida quruq?", "Eron tog‘ligi dengizlar orasida, lekin quruq. Nega?", ["Chetlarida baland tog‘lar bor.", "Ular nam havoni to‘sadi."], "Tog‘lar bulutni o‘tkazmaydi", 149, "janubi sharqida esa subtropik kon", fig="m-old-osiyo"),
    ],
    qs=[
        ch("Kichik Osiyo qanday joy?", ["Yarimorol", "Orol", "Cho‘l"], ["Qora dengiz va O‘rta dengiz orasida.", "Yarimorol."], 149, "Old Osiyo o‘lkasi Kichik Osiyo yarimoroli", fig="m-old-osiyo"),
        ch("Old Osiyoning eng baland cho‘qqisi qaysi?", ["Elbrus", "Monblan", "Chogori"], ["Kavkazda, 5642 m.", "Elbrus."], 149, "Old Osiyoning eng baland nuqtasi Kav", fig="m-old-osiyo"),
        ch("Zagros nima?", ["Tog‘", "Daryo", "Ko‘l"], ["U Eronning g‘arbida.", "Tog‘ tizmasi."], 149, "Kavkaz, Pontiy, Tavr, Zagros, Elbrus tog‘lari", fig="m-old-osiyo"),
        ch("Bu o‘lkaning g‘arbida qanday iqlim bor?", ["O‘rta dengiz iqlimi", "Arktika iqlimi", "Ekvatorial iqlim"], ["Yozi quruq, qishi yomg‘irli.", "O‘rta dengiz iqlimi."], 149, "san, O‘rta dengiz iqlimi"),
        ch("Old Osiyoda nega zilzila ko‘p?", ["Alp-Himolay mintaqasida", "Muz ko‘p", "Okean o‘rtasida"], ["Tog‘lari yosh, yer faol.", "Alp-Himolay seysmik mintaqasi."], 149, "Alp-Himolay seysmik mintaqasiga kiradi"),
        ch("Bu o‘lkada yovvoyi holda nima o‘sadi?", ["Tok va xandon pista", "Kokos va banan", "Mox va lishaynik"], ["Quruq va issiqqa chidamli.", "Tok va xandon pista."], 150, "yovvoyi tok , chirmoviq, xandon pista"),
    ])
sys.exit(finish())
