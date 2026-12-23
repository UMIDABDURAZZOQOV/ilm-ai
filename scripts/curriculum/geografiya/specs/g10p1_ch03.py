import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-10/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
C = lambda n: ours(B + f"c-{n}.webp")
M = lambda n: ours(B + f"m-{n}.webp")
E8 = lambda n: ours(f"geografiya-8b/{n}.webp")
start("geo-uz-g10-p1", 3, "Jahon aholisi", "grade10/g10p1-ch03-aholi.json", first=10)
aho, qit, top, zic, yos, din, sht, urb, agl = [C(n) for n in "dunyo-aholisi qitalar-ulushi aholi-2020 zichlik yosh dinlar shahar-tarix urban-mintaqa aglomeratsiya".split()]
mig = P("odamlar-tarqalishi", 27, "44,583,423,763"); kop = P("tabiiy-kopayish", 29, "46,86,545,298"); zmap = P("zichlik-xaritasi", 30, "56,297,555,577")
pir = P("piramidalar", 33, "41,526,553,697"); irq = P("irqlar", 34, "58,286,553,460"); qab = P("qabilalar", 36, "57,403,552,549")
sox = P("soxta-shahar", 40, "57,448,552,604"); oli = P("olik-shaharlar", 41, "50,86,548,253")

lesson("Dunyoda qancha odam bor?",
    figures=[aho, mig, kop],
    cards=[
        card("Odam qayerdan tarqaldi?", "Ilk odamlar Afrikada paydo bo‘lgan. Keyin Osiyo, Yevropa va Avstraliyaga ko‘chgan. Amerikaga eng oxirida borgan.", 27, "Migratsion harakatlar natijasida avval Afrikaning", fig="p027-odamlar-tarqalishi"),
        card("Aholi tez o‘sdi", "1804-yilda 1 mlrd edi. 2011-yilda 7 mlrd bo‘ldi.", 28, "1 milliard kishi 1804", fig="c-dunyo-aholisi", rule=True),
        card("Tabiiy ko‘payish", "Tug‘ilganlardan vafot etganlarni ayiramiz. 1000 kishiga hisoblanadi, belgisi — ‰.", 28, "har 1000 kishiga to‘g‘ri keluvchi", rule=True),
        card("Demografik portlash", "O‘lim kamaydi, tug‘ilish ko‘p qoldi. Aholi juda tez ko‘paydi. Bu 1960–1980-yillarda bo‘ldi.", 28, "o‘lim darajasi pasayishi tufayli aholi sonining", rule=True),
        card("Demografik inqiroz", "Tug‘ilish o‘limdan kam. Aholi kamayadi. Masalan, Yaponiya, Germaniya, Italiya.", 28, "tug‘ilishning o‘lim darajasidan ko‘ra pastroq", rule=True),
        card("Nega endi sekinlashdi?", "Odamlar shaharga ko‘chdi, ayollar ko‘proq ishlayapti, oilada bola kamaydi.", 28, "urbanizatsiya jarayoni, ayollarning iqtisodiyotda"),
    ],
    examples=[
        ex("Dunyo, 2020-yil", "Tug‘ilish 19 ‰, o‘lim 7 ‰. Tabiiy ko‘payish?", ["19 − 7 = 12."], "12 ‰", 28, "jahon aholisi tug‘ilish koeffitsiyenti"),
        ex("Latviya, 2020-yil", "17,5 ming bola tug‘ildi, 28,9 ming kishi vafot etdi.", ["17,5 − 28,9 = −11,4.", "Minus — aholi kamaydi."], "−11,4 ming kishi", 43, "Latviya 1907,7 17,5 28,9"),
    ],
    qs=[
        num("Tug‘ilish 25 ‰, o‘lim 6 ‰. Tabiiy ko‘payish?", "19", ["25 − 6 = 19."], 28, "har 1000 kishiga to‘g‘ri keluvchi", unit="‰"),
        ch("Demografik portlash nega bo‘ldi?", ["O‘lim kamaydi", "Tug‘ilish to‘xtadi", "Odamlar ko‘chdi"], ["Dori va yordam ko‘paydi.", "Tug‘ilish esa ko‘pligicha qoldi."], 28, "o‘lim darajasi pasayishi tufayli aholi sonining"),
        ch("Tabiiy ko‘payish eng yuqori qit‘a?", ["Afrika", "Yevropa", "Avstraliya"], ["Xaritada yashil va ko‘k ranglar shu yerda."], 29, "Osiyo va ayniqsa, Afrikadagi", fig="p029-tabiiy-kopayish"),
        ch("Odam qaysi qit‘aga eng kech borgan?", ["Amerika", "Osiyo", "Yevropa"], ["U yerga Osiyo orqali o‘tgan."], 27, "Amerika qit‘asida inson faoliyati", fig="p027-odamlar-tarqalishi"),
        num("Aholi 1987-yilda 5 mlrd, 1999-yilda 6 mlrd bo‘ldi. Necha yil ketdi?", "12", ["1999 − 1987 = 12."], 28, "6 milliard kishi 1999 12", unit="yil"),
        ch("Qaysi davlatda aholi tabiiy kamaymoqda?", ["Yaponiya", "Nigeriya", "Hindiston"], ["Bola kam, keksa ko‘p."], 29, "Yaponiyada tabiiy ko‘payishning manfiy holati"),
    ])

lesson("Odamlar qayerda zich yashaydi?",
    figures=[top, qit, zmap, zic],
    cards=[
        card("Eng ko‘p aholi", "2020-yilda Xitoy birinchi, Hindiston ikkinchi edi. 2050-yilda Hindiston birinchi bo‘lishi kutiladi.", 30, "2050-yilga kelib Osiyoning", fig="c-aholi-2020", rule=True),
        card("Osiyo va Afrika", "Har 10 kishidan 6 tasi Osiyoda yashaydi. Afrika ulushi esa tez o‘sadi.", 30, "jahon aholisining salkam 60% i", fig="c-qitalar-ulushi", rule=True),
        card("Aholi zichligi", "Aholini maydonga bo‘lamiz. Dunyoda o‘rtacha 57 kishi.", 31, "o‘rtacha 57 kishi to‘g‘ri kelishini", fig="c-zichlik", rule=True),
        card("Qayerda zich?", "Daryo vodiysi, tekislik va dengiz bo‘yida. Masalan, Nil, Ganga, Yanszi.", 31, "Nil, Ganga, Hind, Yanszi, Xuanxe", fig="p030-zichlik-xaritasi", rule=True),
        card("Qayerda siyrak?", "Cho‘lda, sovuq joyda va qalin o‘rmonda. Eng siyrak davlat — Mongoliya.", 31, "hududi ko‘proq cho‘llardan iborat bo‘lgan Mongoliya"),
    ],
    examples=[
        ex("Qozog‘iston", "Aholi 18,7 mln, maydon 2724,9 ming kv. km. Zichlik?", ["18,7 mln = 18 700 ming.", "18 700 : 2724,9 ≈ 6,9."], "≈ 6,9 kishi", 43, "Qozog‘iston: maydoni"),
        ex("Buyuk Britaniya", "Aholi 67,2 mln, maydon 243,8 ming kv. km.", ["67 200 : 243,8 ≈ 275,6."], "≈ 276 kishi", 43, "Buyuk Britaniya: maydoni"),
    ],
    qs=[
        num("Gana: aholi 31,1 mln, maydon 238,5 ming kv. km. Zichlik? (butun son)", "130", ["31 100 : 238,5 ≈ 130,4."], 43, "Gana: maydoni — 238,5", unit="kishi"),
        ch("2020–2050-yillarda qaysi qit‘a ulushi o‘sadi?", ["Afrika", "Yevropa", "Osiyo"], ["17,2 dan 24,1 foizga."], 30, "Afrikaning jahon aholisi hududiy", fig="c-qitalar-ulushi"),
        ch("Eng siyrak davlat?", ["Mongoliya", "Bangladesh", "Monako"], ["1 kv. km ga 2,2 kishi."], 31, "194 Mongoliya 2,2", fig="c-zichlik"),
        ch("Odamlar nega daryo bo‘yida ko‘p?", ["Suv va unumdor yer bor", "Havo sovuq", "O‘rmon qalin"], ["Dehqonchilik oson."], 30, "tekisliklar, daryo vodiy va"),
        ch("Kanada nega siyrak?", ["Ko‘p joyi sovuq", "Cho‘li ko‘p", "Suvi yo‘q"], ["Shimolida yashash qiyin."], 31, "sovuq iqlimli Kanada va Islandiya"),
        ch("Qaysi davlat 2020-yilda birinchi o‘ntalikda?", ["Nigeriya", "Qozog‘iston", "Kanada"], ["206,1 mln kishi."], 30, "Afrika davlatlaridan faqat Nigeriya", fig="c-aholi-2020"),
    ])

lesson("Yosh va jins tarkibi",
    figures=[yos, pir],
    cards=[
        card("Uch yosh guruhi", "Bolalar — 0–14, ishlaydiganlar — 15–64, keksalar — 65 dan katta.", 32, "bolalar (0-14 yosh)", rule=True),
        card("Aholi qarimoqda", "Keksalar 1950-yilda 5,1 foiz edi. 2050-yilda 16 foiz bo‘ladi. Chunki odam uzoq yashaydi.", 32, "o‘rtacha umr davomiyligining oshishi", rule=True),
        card("Afrika va Yevropa", "Afrikada bola ko‘p: 41 foiz. Yevropada keksa ko‘p: 19 foiz.", 32, "bolalar salmog‘i keksalarnikiga qaraganda", fig="c-yosh", rule=True),
        card("Erkak va ayol", "Dunyoda deyarli teng. Erkaklar 50,5, ayollar 49,5 foiz.", 33, "jahon aholisining jinsiy tarkibida erkaklar"),
        card("Yosh-jins piramidasi", "Pasti keng bo‘lsa — bola ko‘p. Pasti tor bo‘lsa — aholi qariyapti.", 33, "piramidasining quyi qismi katta salmoqqa", fig="p033-piramidalar", rule=True),
    ],
    examples=[
        ex("Piramidani o‘qiymiz", "Chapdagi piramidaning pasti tor. Bu qanday davlat?", ["Pastda bolalar turadi.", "Tor — bola kam.", "Bola kam bo‘lsa — rivojlangan davlat."], "Rivojlangan davlat", 33, "Rivojlangan (I) va rivojlanayotgan", fig="p033-piramidalar"),
        ex("Qatarda erkak nega 67 foiz?", "Boshqa davlatlarda deyarli teng. Bu yerda-chi?", ["Neft sohasiga chet eldan ishchi keladi.", "Ularning ko‘pi — erkak."], "Ko‘chib kelgan ishchilar tufayli", 33, "hamda migratsion jarayonlar ta‘sir"),
    ],
    qs=[
        ch("Afrikada bolalar necha foiz?", ["41", "16", "26"], ["Diagrammaga qarang."], 32, "Afrika aholisining yosh tarkibida bolalar", fig="c-yosh"),
        ch("O‘ngdagi piramida pasti keng. Bu nima?", ["Bola ko‘p", "Keksa ko‘p", "Aholi kamaygan"], ["Eng pastki qator — 0–4 yosh."], 33, "piramidasining quyi qismi katta salmoqqa", fig="p033-piramidalar"),
        num("Bolalar 17, keksalar 19 foiz. Ishlaydiganlar necha foiz?", "64", ["100 − 17 − 19 = 64."], 43, "15-64 yoshdagi aholining salmog‘i", unit="%"),
        ch("Keksalar nega ko‘paymoqda?", ["Tibbiyot yaxshilandi", "Bola ko‘p tug‘ilyapti", "Odam ko‘chyapti"], ["Odam uzoqroq yashaydi."], 32, "tibbiy xizmatning rivojlanishi"),
        ch("Yevropada nega ayol ko‘proq?", ["Ayollar uzoqroq yashaydi, keksa ko‘p", "Erkaklar tug‘ilmaydi", "Ayollar ko‘chib keladi"], ["Keksalar ichida ayol ko‘p."], 33, "umr davomiyligi erkaklarga nisbatan"),
    ])

lesson("Irqlar",
    figures=[irq],
    cards=[
        card("Irq nima?", "Tashqi ko‘rinishi o‘xshash odamlar guruhi: teri, soch, ko‘z, burun.", 33, "insonlarning tashqi ko‘rinish belgilari", rule=True),
        card("Nega paydo bo‘lgan?", "Tana iqlimga moslashgan. Issiqda to‘q teri quyoshdan saqlaydi.", 33, "tashqi muhitga moslashishi natijasida", rule=True),
        card("To‘rt asosiy irq", "Yevropeoid, mongoloid, negroid, avstraloid.", 34, "to‘rtta asosiy irqqa", fig="p034-irqlar", rule=True),
        card("Qayerda ko‘p?", "Yevropeoid — Yevropada. Mongoloid — Sharqiy Osiyoda. Negroid — Afrikada. Avstraloid — Avstraliya va Okeaniyada.", 34, "asosan Afrika hamda Amerika davlatlarida istiqomat"),
        card("Aralash irqlar", "Metis: yevropeoid + hindu. Mulat: yevropeoid + negroid. Sambo: hindu + negroid.", 34, "metislar yevropeoid va amerikalik hindular", rule=True),
        card("Hamma teng", "Tashqi ko‘rinish aql va odobga ta‘sir qilmaydi. Irqchilik — jinoyat.", 34, "barcha irq vakillari huquqiy jihatdan", rule=True),
    ],
    examples=[
        ex("Amerikaning tub xalqi", "Hindular qaysi irqqa kiradi? Nega?", ["Ota-bobolari Osiyodan o‘tgan.", "Osiyoda mongoloid irq ko‘p."], "Mongoloid", 34, "Amerika qit‘asining tub xalqlari ham mongoloid"),
        ex("Farg‘ona-Pomir irqi", "Bu asosiy irqmi?", ["Ikki irq oralig‘ida paydo bo‘lgan.", "Markaziy Osiyoda ko‘p."], "Yo‘q, oraliq irq", 34, "Ularga efiop, dravid, ural, farg‘ona-pomir"),
    ],
    qs=[
        ch("Irqlar nega har xil?", ["Tana iqlimga moslashgan", "Tili har xil", "Dini har xil"], ["Til va din irqni bildirmaydi."], 33, "tashqi muhitga moslashishi natijasida"),
        ch("Sharqiy Osiyoda qaysi irq ko‘p?", ["Mongoloid", "Negroid", "Avstraloid"], ["Xitoy, Koreya, Yaponiya."], 34, "Sharqiy va Janubi-sharqiy Osiyo davlatlarida keng"),
        ch("Metis kim?", ["Yevropeoid va hindu avlodi", "Yevropeoid va negroid avlodi", "Hindu va negroid avlodi"], ["Ikkinchisi — mulat, uchinchisi — sambo."], 34, "metislar yevropeoid va amerikalik hindular"),
        ch("Eng ko‘p odam qaysi irqda?", ["Yevropeoid", "Avstraloid", "Negroid"], ["Dunyo aholisining 40 foizidan ko‘pi."], 34, "jahon aholisining 40% idan ortiq"),
        ch("1965-yilda BMT nimani qabul qildi?", ["Irqiy kamsitishga qarshi hujjat", "Freon bitimi", "Dengiz qonuni"], ["Hamma irq teng huquqli."], 34, "1965-yil Irqiy kamsitishning"),
    ])

lesson("Xalqlar va tillar",
    figures=[qab],
    cards=[
        card("Etnos", "Tili, joyi va urf-odati bir bo‘lgan xalq. Dunyoda 3–4 ming etnos bor.", 36, "jahonda 3-4 ming etnos mavjud", rule=True),
        card("Qabila, elat, millat", "Qabila — eng qadimiysi. Elat — kichik xalq. Millat — davlati bor katta xalq.", 36, "Elatlar qabila va urug‘lar hamda millatlar", fig="p036-qabilalar", rule=True),
        card("Bir millatli davlat", "Yaponiya, Islandiya, Norvegiya. Ikki millatli: Kanada, Belgiya. Ko‘p millatli: Hindiston, Indoneziya.", 36, "bir millatli (masalan, Yaponiya", rule=True),
        card("Til oilalari", "O‘xshash tillar bitta oila. Eng kattasi — hind-yevropa. Unda dunyoning 45 foizi gapiradi.", 37, "hind-yevropa til oilasi so‘zlashuvchilar soniga", rule=True),
        card("BMT tillari", "6 ta: xitoy, ingliz, ispan, fransuz, arab, rus.", 37, "Xitoy, ingliz, ispan, fransuz, arab va rus tillari", rule=True),
    ],
    examples=[
        ex("Braziliya tili", "Braziliyaliklar qaysi tilda gapiradi? Nega?", ["Braziliya Portugaliya mustamlakasi edi.", "Til o‘sha davrdan qolgan."], "Portugal tilida", 36, "braziliyaliklar uchun portugal tillari"),
        ex("Koreys tili", "Koreys, yapon, bask tillari qaysi oilada?", ["Ularga o‘xshash til topilmagan.", "Hech qaysi oilaga kirmaydi."], "Hech qaysisida", 37, "hech qaysi til oilasiga kiritilmaydigan"),
    ],
    qs=[
        ch("Qaysi davlat ikki millatli?", ["Belgiya", "Yaponiya", "Hindiston"], ["Flamand va vallonlar."], 36, "ikki millatli (masalan, Kanada, Belgiya)"),
        ch("Eng katta til oilasi?", ["Hind-yevropa", "Turkiy", "Koreys"], ["Dunyoning 45 foizi."], 37, "hind-yevropa til oilasi so‘zlashuvchilar soniga"),
        ch("Qaysi til BMT tili emas?", ["Yapon", "Arab", "Ispan", "Rus"], ["BMT tillari 6 ta. Yapon yo‘q."], 37, "Xitoy, ingliz, ispan, fransuz, arab va rus tillari"),
        ch("Qabilalar hozir qayerda bor?", ["Afrika markazi va Okeaniyada", "Yevropada", "Yaponiyada"], ["Chekka, o‘rmonli joylarda saqlangan."], 36, "Okeaniya orollari, Afrikaning markaziy", fig="p036-qabilalar"),
        ch("Bir millatli davlat?", ["Norvegiya", "Indoneziya", "Kanada"], ["Aholisining deyarli hammasi bir xalq."], 36, "bir millatli (masalan, Yaponiya"),
    ])

lesson("Dinlar",
    figures=[din, table("t-dinlar", ["Guruh", "Dinlar"], [["Sodda", "Totemizm, animizm, shamanizm"], ["Mahalliy", "Induizm, sintoizm, iudaizm"], ["Jahon", "Buddizm, xristianlik, islom"]])],
    cards=[
        card("Uch guruh", "Sodda, mahalliy va jahon dinlari.", 37, "Dinlar sodda (primitiv), mahalliy va jahon dinlariga", fig="t-dinlar", rule=True),
        card("Mahalliy din", "Bir davlat yoki bir xalq dini. Induizm — Hindiston, sintoizm — Yaponiya.", 37, "Mahalliy dinlar orasida induizm", rule=True),
        card("Xristianlik", "Eng ko‘p tarqalgan: 2,4 mlrd. Uch yo‘nalish: katolik, protestant, pravoslav.", 38, "yirik mazhablarga ajraladi", fig="c-dinlar", rule=True),
        card("Islom", "1,6 mlrd kishi. Jahon dinlarining eng yoshi. 50 ta davlatda davlat dini.", 38, "eng yoshi hisoblangan islom dini", rule=True),
        card("Sunniylik va shialik", "Musulmonlarning 90 foizi — sunniy. O‘zbekistonda ham. Eronda — shialik.", 38, "O‘zbekistonda ham islomning sunniylik yo‘nalishi", rule=True),
        card("Buddizm", "700 mln kishi. Sharqiy va Janubi-sharqiy Osiyoda: Mongoliya, Myanma, Tailand.", 38, "buddizm dini 700 mln dan ortiq", rule=True),
    ],
    examples=[
        ex("Lotin Amerikasi", "U yerda nega katolik ko‘p?", ["Uni Ispaniya va Portugaliya egallagan.", "Ular katolik edi."], "Ispan va portugallardan o‘tgan", 38, "G‘arbiy va Janubiy Yevropa, Janubiy Amerika"),
        ex("Jahon dinimi?", "Induizmga juda ko‘p odam ishonadi. Nega u jahon dini emas?", ["Ko‘pi Hindiston va Nepalda.", "Dunyoga keng tarqalmagan."], "U mahalliy din", 37, "Induizm I Hindiston, Nepal, Shri Lanka"),
    ],
    qs=[
        ch("Qaysi biri jahon dini?", ["Buddizm", "Induizm", "Sintoizm", "Iudaizm"], ["Jahon dini 3 ta: buddizm, xristianlik, islom."], 37, "Buddizm, xristianlik va islom dinlari jahonning", fig="t-dinlar"),
        ch("Shialik qaysi davlatda ko‘p?", ["Eron", "O‘zbekiston", "Misr"], ["Yana Iroq, Ozarbayjon, Bahrayn."], 38, "Eron, Ozarbayjon, Iroq, Livan, Bahrayn"),
        ch("Sintoizm qaysi davlat dini?", ["Yaponiya", "Xitoy", "Hindiston"], ["Xitoyda — konfutsiylik, daosizm."], 37, "5 | Sintoizm Yaponiya"),
        ch("Pravoslavlar qayerda ko‘p?", ["Sharqiy Yevropada", "Janubiy Amerikada", "Afrikada"], ["Rossiya, Ukraina, Gretsiya."], 38, "Sharqiy va Janubiy Yevropa, Shimoliy Osiyo"),
        ch("Eng ko‘p odam ishonadigan din?", ["Xristianlik", "Islom", "Buddizm"], ["2,4 mlrd kishi."], 38, "xristianlik yetakchilik qiladi", fig="c-dinlar"),
    ])

lesson("Shaharlar o‘sishi",
    figures=[sht, urb, sox, agl, oli],
    cards=[
        card("Urbanizatsiya", "Shaharda yashovchilar ulushi o‘sishi. 1900-yilda 14, 2020-yilda 56 foiz.", 39, "jahon aholisining 56% i shaharlarda", fig="c-shahar-tarix", rule=True),
        card("Uch daraja", "Yuqori — 75 foizdan ko‘p. O‘rta — 50–75. Past — 50 dan kam.", 39, "yuqori darajada urbanizatsiyalashgan", rule=True),
        card("Eng yuqori va past", "Eng yuqori — Shimoliy Amerika, 82 foiz. Eng past — Afrika, 43 foiz.", 39, "eng yuqori urbanizatsiya darajasi Shimoliy Amerikaga", fig="c-urban-mintaqa"),
        card("Soxta urbanizatsiya", "Qishloqdan kelganlar shahar chetida suvsiz, yo‘lsiz uylar quradi. Braziliya va Hindistonda ko‘p.", 40, "infratuzilmaga ega bo‘lmagan, qishloqlardan", fig="p040-soxta-shahar", rule=True),
        card("Aglomeratsiya va megalopolis", "Aglomeratsiya — katta shahar va atrofidagi shaharlar. Ular qo‘shilsa — megalopolis.", 40, "aglomeratsiyalarining bir", fig="c-aglomeratsiya", rule=True),
        card("Monoshahar", "Bitta zavod yoki konga bog‘liq shahar. Kon tugasa, odamlar ketadi, shahar bo‘shaydi.", 40, "Bunday xususiyatga ega bo‘lgan shahar", fig="p041-olik-shaharlar", rule=True),
    ],
    examples=[
        ex("Shahar ulushi", "Meksikada shaharda 93,3 mln kishi. Bu — aholining 73 foizi. Aholi qancha?", ["93,3 : 0,73 ≈ 127,8."], "≈ 127,8 mln", 43, "Meksika 93,3 73"),
        ex("Qaysi daraja?", "Misrda shahar aholisi 50 foizdan kam. Qaysi guruh?", ["50 dan kam — past."], "Past darajali", 39, "past darajada urbanizatsiyalashgan mamlakatlar"),
    ],
    qs=[
        ch("Shahar aholisi 80 foiz. Qaysi daraja?", ["Yuqori", "O‘rta", "Past"], ["75 dan ko‘p — yuqori."], 39, "yuqori darajada urbanizatsiyalashgan"),
        ch("1950–2020-yillarda qaysi mintaqa ko‘proq o‘sdi?", ["Lotin Amerikasi", "Yevropa", "Avstraliya va Okeaniya"], ["41 dan 79 ga: +38.", "Yevropa: +24. Avstraliya: +6."], 40, "urbanizatsiya darajasi vaqt o‘tishi bilan o‘sib", fig="c-urban-mintaqa"),
        num("Avstriya: 8,9 mln aholi, shaharda 59 foiz. Shaharda necha mln? (o‘ndan birgacha)", "5.3", ["8,9 · 0,59 ≈ 5,25."], 43, "Avstriya 8,9 59", unit="mln"),
        ch("Bu shahar nega bo‘shab qolgan?", ["Bitta konga bog‘liq edi", "Suv bosgan", "Urush bo‘lgan"], ["Kon tugadi — ish tugadi."], 41, "shaharlarga aylangan monoshaharlar namunalari", fig="p041-olik-shaharlar"),
        ch("Eng yirik aglomeratsiya?", ["Tokio-Iokogama", "Dehli", "Manila"], ["37,8 mln kishi."], 41, "aholisi soni 37,8 mln kishi", fig="c-aglomeratsiya"),
        ch("Bosvash megalopolisi qayerda?", ["AQSH", "Yaponiya", "Buyuk Britaniya"], ["Boston–Vashington. Eng yirigi — Nyu York."], 41, "(Bosvash) | AQSH"),
    ])
sys.exit(finish())
