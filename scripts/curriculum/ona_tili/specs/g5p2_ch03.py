"""Ona tili 5-sinf, 2-qism, 3-bob: Bolalar o‘yinlari (PDF 62–90)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 3, "Bolalar o‘yinlari", "grade5/g5p2-ch03-oyinlar.json", first=12)

D = "ona-tili-5-p2/"
bolalar = pic(D + "p063-bolalar-oyinlari.webp", 63, "1")
jadval = pic(D + "p064-xususiyatlar-jadvali.webp", 64, "30,116,370,234", raw=True)
baliq = pic(D + "p064-tor.webp", 64, "1")
raqs = pic(D + "p064-raqs-avtomati.webp", 64, "2")
maydon = pic(D + "p066-oyin-maydoni.webp", 66, "45,402,362,565", raw=True)
lugat = pic(D + "p067-soz-izohlari.webp", 67, "32,103,378,190", raw=True)
sinonim = pic(D + "p068-sinonimlar.webp", 68, "22,100,370,182", raw=True)
oyinlar = pic(D + "p069-oyinlar.webp", 69, "1")
sheva = pic(D + "p070-shevalar.webp", 70, "22,104,370,242", raw=True)
lagori = pic(D + "p073-lagori.webp", 73, "2")
intellektual = pic(D + "p077-intellektual-oyinlar.webp", 77, "1")
rebus = pic(D + "p078-rebuslar.webp", 78, "30,145,355,327", raw=True)
rebus2 = pic(D + "p079-rebus.webp", 79, "255,203,392,256", raw=True)
zakovat = pic(D + "p080-zakovat.webp", 80, "1")
infografika = pic(D + "p083-infografika.webp", 83, "44,218,398,528", raw=True)
virtual = pic(D + "p085-oyinlar.webp", 85, "15,362,392,577", raw=True)
lugat2 = pic(D + "p086-soz-izohlari.webp", 86, "30,335,380,442", raw=True)
komiks1 = pic(D + "p088-komiks-maymunlar.webp", 88, "32,56,392,296", raw=True)
xato41 = pic(D + "p088-xatolar.webp", 88, "78,322,388,375", raw=True)
komiks2 = pic(D + "p088-komiks-gullar.webp", 88, "35,398,396,542", raw=True)
nomlar = pic(D + "p089-oyin-nomlari.webp", 89, "60,132,382,243", raw=True)
qoidalar = pic(D + "p089-oyin-qoidalari.webp", 89, "54,296,384,415", raw=True)
moslash = pic(D + "p090-sheva-moslash.webp", 90, "20,63,375,170", raw=True)
xato47 = pic(D + "p090-xatolar.webp", 90, "22,362,378,475", raw=True)

# 12 ─ O‘yin nomlari imlosi
lesson(
    "Xalq o‘yinlari nomining imlosi",
    figures=[bolalar, nomlar, maydon, oyinlar, lugat, sinonim, jadval, baliq, raqs],
    cards=[
        rule("Xalq o‘yinlari nomi",
             "**Xalq o‘yinlari** nomi **qo‘shtirnoqsiz, kichik harf** bilan yoziladi. Masalan: Qizlar **bekinmachoq** "
             "o‘ynayapti. O‘g‘il bolalar esa **chillak** o‘ynashga tayyorlanmoqda.",
             63, "Xalq o‘yinlari nomi qo‘shtirnoqsiz, kichik harf bilan yoziladi", fig="p063-bolalar-oyinlari"),
        rule("O‘yin jumla bilan nomlansa",
             "O‘yin uni o‘ynash chog‘ida aytiladigan so‘z va jumlalar bilan nomlangan bo‘lsa, **qo‘shtirnoq ichida**, "
             "birinchi so‘zi **bosh harf** bilan yoziladi. Masalan: Menga «Kim oladi-ya shuginani-ya?» o‘yini yoqadi.",
             63, "qo‘shtirnoq Ichida, birinchi so‘zi bosh harf bilan yoziladi", fig="p089-oyin-nomlari"),
        card("An’anaviy bolalar o‘yinlari",
             "**Lanka** (qarabtep) — teridan dumaloq kesilib, qo‘rg‘oshin yoki tanga bog‘langan anjom, oyoq bilan "
             "yerga tushirmay tepiladi. **Jonkuyar** — qizlar o‘rtadagi dugonasiga to‘p tekkizib o‘ynaydi. "
             "**To‘ptosh** — toshchalarni otib-ilib, marraga to‘plash. **Quloqcho‘zma** — bakovul ro‘molchaga sovrin "
             "tugib otadi, uni ilib olgan bola qochadi.",
             65, "Bu o‘yinning yana bir nomi - qarabtep", fig="p066-oyin-maydoni"),
        card("Yana qanday o‘yinlar bor?",
             "**Bekinmachoq** — yashiringanlarni topish (Farg‘onada kechqurun o‘ynalsa — **yashintopaloq**). "
             "**Innana** — taxtani g‘o‘la ustiga o‘rnatib, ko‘tarilib-tushib o‘ynash. **Paqpaq** (Qo‘qonda "
             "loyporsildoq) — loyni yerga urib paqillatish. **Chillak** — kalta tayoq **chillakbola**, uzuni "
             "**chillakona** yoki **chillaksop**.",
             66, "ikki tayoqning kaltasi chillakbola", fig="p069-oyinlar"),
        card("Matndagi so‘zlar",
             "**muk tushib** — boshini ko‘tarmay; **virtual o‘yinlar** — kompyuter o‘yinlari, videoo‘yinlar; "
             "**andarmon bo‘lib** — berilib; **qo‘rg‘oshin** — kulrang metall; **muvozanatli** — ikki tomoni teng "
             "holatda.",
             67, "ikki tomoni teng holatda", figs=["p067-soz-izohlari", "p068-sinonimlar"]),
        card("O‘yinlar nimani tarbiyalaydi?",
             "O‘yinlar epchillik, tezkorlik, kuchlilik, tafakkur va zukkolikni tarbiyalaydi. Masalan: bekinmachoq — "
             "tezkorlik, zukkolik. Bolalikda o‘ynagan o‘yinlar kattalikda ham asqotadi: to‘rni suvdan tortib olish "
             "kuch, raqs avtomati esa epchillik talab qiladi.",
             64, "bekinmachoq - tezkorlik, zukkolik",
             figs=["p064-xususiyatlar-jadvali", "p064-tor", "p064-raqs-avtomati"]),
    ],
    examples=[
        ex("Qo‘shtirnoq kerakmi?",
           "«Qizlar (bekinmachoq) o‘ynayapti» gapida o‘yin nomi qanday yoziladi?",
           ["bekinmachoq — xalq o‘yini nomi.", "Xalq o‘yinlari nomi qo‘shtirnoqsiz, kichik harf bilan yoziladi."],
           "Qizlar bekinmachoq o‘ynayapti.", 63, "Qizlar bekinmachoq o‘ynayapti"),
    ],
    qs=[
        ch("Qaysi gapda o‘yin nomi to‘g‘ri yozilgan?",
           ["O‘g‘il bolalar chillak o‘ynashdi.", "O‘g‘il bolalar «Chillak» o‘ynashdi.", "O‘g‘il bolalar Chillak o‘ynashdi."],
           ["Xalq o‘yini nomi qo‘shtirnoqsiz, kichik harf bilan yoziladi: chillak."],
           63, "O‘g‘il bolalar esa chillak o‘ynashga"),
        ch("Qaysi gap to‘g‘ri yozilgan?",
           ["Menga «Kim oladi-ya shuginani-ya?» o‘yini yoqadi.", "Menga kim oladi-ya shuginani-ya o‘yini yoqadi.",
            "Menga «kim oladiya shuginaniya» o‘yini yoqadi."],
           ["Jumla bilan nomlangan o‘yin qo‘shtirnoqda, birinchi so‘zi bosh harf bilan yoziladi."],
           63, "Kim oladi-ya shuginani-ya?” o‘yini yoqadi"),
        ch("Qaysi shakl to‘g‘ri?",
           ["quloqcho‘zma", "quloq-cho‘zma", "«Quloqcho‘zma»"],
           ["Xalq o‘yini: quloqcho‘zma — qo‘shib, qo‘shtirnoqsiz, kichik harf bilan."],
           89, "quloq-cho‘zma quloqcho‘zma"),
        ch("Lanka o‘yinining yana bir nomi qaysi?",
           ["qarabtep", "paqpaq", "innana", "yashintopaloq"],
           ["Lankaning yana bir nomi — qarabtep."],
           65, "Bu o‘yinning yana bir nomi - qarabtep"),
        ch("Farg‘ona vodiysida kechqurun o‘ynaladigan, bekinmachoqqa o‘xshash o‘yin qanday ataladi?",
           ["yashintopaloq", "loyporsildoq", "eshak-eshak", "xolakam"],
           ["Yashintopaloq kechqurun o‘ynalishi bilan bekinmachoqdan farq qiladi."],
           66, "Yashintopaloq kechqurun o‘ynalishi bilan bekinmachoqdan farq qiladi"),
        ch("Chillak o‘yinidagi kalta tayoq nima deyiladi?",
           ["chillakbola", "chillaksop", "chillakona", "lanka"],
           ["Kaltasi chillakbola, uzuni chillakona yoki chillaksop."],
           66, "ikki tayoqning kaltasi chillakbola"),
        ch("Qo‘qon taraflarda paqpaq o‘yini qanday ataladi?",
           ["loyporsildoq", "xolakam", "yashintopaloq", "qarabtep"],
           ["Qo‘qon taraflarda bu o‘yin loyporsildoq deyiladi."],
           66, "bu o‘yin loyporsildoq deyiladi"),
        ch("Qaysi o‘yinda ishtirokchilardan tez yugurish talab etiladi?",
           ["quloqcho‘zma", "to‘ptosh", "innana", "paqpaq"],
           ["Quloqcho‘zmada sovrinni ilib olgan bola qochadi, tengdoshlari unga yetib olishga harakat qiladi."],
           65, "Bolalardan biri epchillik bilan uni ilib oladi va qochib ketadi"),
        ch("«andarmon bo‘lib» nimani bildiradi?",
           ["berilib", "boshini ko‘tarmay", "ikki tomoni teng holatda", "kulrang metall"],
           ["andarmon bo‘lib — berilib."],
           67, "andarmon bo‘lib berilib"),
        ch("Lanka, to‘ptosh va innana o‘yinlarining umumiy jihati qaysi?",
           ["nomi ulardagi anjom, moslamadan olingan", "doim ikki kishi o‘ynaydi", "faqat qizlar o‘ynaydi",
            "qo‘l bilan chaqqon harakat talab qiladi"],
           ["Uchala o‘yin ham o‘z anjomi yoki moslamasi nomi bilan atalgan."],
           67, "Bu o‘yinlarning nomi ulardagi anjom, moslamadan olingan"),
    ],
)

# 13 ─ Sheva so‘zlari
lesson(
    "Sheva so‘zlari",
    figures=[sheva, moslash],
    cards=[
        rule("Sheva so‘zlari",
             "**Sheva so‘zlari** ma’lum bir hududga xos so‘zlardir. Masalan: adabiy tildagi **narvon** Farg‘ona "
             "vodiysida **shoti**, Xorazmda **zangi**; **chelak** Buxoroda **satil**, Farg‘ona vodiysida **paqir**. "
             "Ba’zan sheva so‘zi adabiy so‘zning biroz o‘zgargan holati bo‘ladi: baliq — boliq (Xorazm), balu (Toshkent).",
             69, "Sheva so‘zlari ma‘lum bir hududga xos bo‘lgan so‘zlardir"),
        rule("Qo‘shimchalar ham farq qiladi",
             "Shevalarda nafaqat so‘zlar, balki qo‘shimchalar ham adabiy tildan farq qilishi mumkin: **beryapti** "
             "(adabiy) — bervotti (Toshkent), beropti (Buxoro), berutti (Namangan).",
             69, "bervotti (Toshkent shevasida)"),
        card("Shevalar jadvali",
             "**ona** — opa (Xorazm), aba (Namangan), nana (Buxoro); **ota** — aka (Xorazm), ada (Toshkent), deda "
             "(Namangan); **chumoli** — qarinja (Xorazm), chimaliq (Namangan), mo‘rcha (Buxoro); **olcha** — chiya "
             "(Xorazm), olvali (Namangan), gilos (Buxoro). Darsda, rasmiy uchrashuvlarda, televideniye va radioda "
             "adabiy tilda so‘zlash lozim.",
             70, "chumoli qarinja chumoli chimaliq mo‘rcha", fig="p070-shevalar"),
        card("Sheva va adabiy til",
             "Sheva so‘zlarini adabiy muqobili bilan almashtiramiz: satil — chelak, yumirta — tuxum, jilon — ilon, "
             "pishak — mushuk, zangi — narvon, jo‘rob — supurgi. «Jo‘ropni ol-da, yerni shipir» — «Supurgini ol-da, "
             "yerni supur».",
             70, "Jo‘ropni ol-da, yerni shipir", fig="p090-sheva-moslash"),
        card("«Kim oladi-ya shuginani-ya?»",
             "«Tangalik bolalar» filmidagi o‘yin: o‘rtaga do‘ppi tashlanadi, ishtirokchi qo‘lini orqaga qilib, "
             "do‘ppini qo‘lsiz olishi kerak. Qo‘shiqdagi so‘zlar: **botir** — qo‘rqmas; **shotir** — yugurdak, "
             "xizmatkor; **gajir** — o‘jar, qaysar.",
             72, "Gajir - o‘jar, qaysar"),
    ],
    examples=[
        ex("Narvon",
           "Adabiy tildagi «narvon» so‘zi Farg‘ona vodiysida va Xorazmda qanday aytiladi?",
           ["Qoidadagi misolga qaraymiz.", "Farg‘ona vodiysida — shoti, Xorazmda — zangi."],
           "shoti (Farg‘ona), zangi (Xorazm)", 69, "narvon so‘zi Farg‘ona vodiysida shoti, Xorazmda zangi"),
    ],
    qs=[
        ch("Sheva so‘zlari qanday so‘zlar?",
           ["ma’lum bir hududga xos so‘zlar", "hamma joyda bir xil ishlatiladigan so‘zlar", "eskirgan so‘zlar",
            "chet tildan kirgan so‘zlar"],
           ["Sheva so‘zlari ma’lum bir hududga xos."],
           69, "Sheva so‘zlari ma‘lum bir hududga xos"),
        ch("Adabiy tildagi «chelak» so‘zi Buxoroda qanday aytiladi?",
           ["satil", "paqir", "zangi", "shoti"],
           ["chelak — Buxoroda satil."],
           69, "chelak so‘zi Buxoroda satil"),
        ch("«chelak» so‘zi Farg‘ona vodiysida qanday aytiladi?",
           ["paqir", "satil", "shoti", "nana"],
           ["Farg‘ona vodiysida — paqir."],
           69, "Farg‘ona vodiysida paqir"),
        ch("«baliq» so‘zi Xorazm shevasida qanday aytiladi?",
           ["boliq", "balu", "baloq", "baliq"],
           ["baliq — boliq (Xorazm), balu (Toshkent)."],
           69, "boliq (Xorazm shevasida)"),
        ch("«beryapti» so‘zi Buxoro shevasida qanday aytiladi?",
           ["beropti", "bervotti", "berutti"],
           ["bervotti — Toshkent, beropti — Buxoro, berutti — Namangan."],
           69, "beropti (Buxoro shevasida)"),
        ch("Jadvalga ko‘ra, «chumoli» so‘zi Xorazm shevasida qanday aytiladi?",
           ["qarinja", "chimaliq", "mo‘rcha", "chiya"],
           ["Xorazmda — qarinja."],
           70, "chumoli qarinja"),
        ch("Qayerda adabiy tilda so‘zlash lozim?",
           ["darsda, rasmiy uchrashuvlarda, televideniye va radioda", "faqat uyda", "faqat do‘stlar bilan",
            "hech qayerda"],
           ["Darsda, rasmiy uchrashuvlarda, televideniye va radioda adabiy tilda so‘zlash lozim."],
           70, "Darsda, rasmiy uchrashuvlarda, televideniye va radioda adabiy tilda so‘zlash lozim"),
        ch("«Jo‘ropni ol-da, yerni shipir.» gapidagi «jo‘rop» adabiy tilda qaysi so‘z?",
           ["supurgi", "chelak", "narvon", "tuxum"],
           ["Yerni supurish uchun supurgi kerak: jo‘rop — supurgi."],
           70, "Jo‘ropni ol-da, yerni shipir"),
        ch("«gajir» so‘zi nimani bildiradi?",
           ["o‘jar, qaysar", "qo‘rqmas", "yugurdak, xizmatkor", "epchil"],
           ["Gajir — o‘jar, qaysar."],
           72, "Gajir - o‘jar, qaysar"),
        ch("«Kim oladi-ya shuginani-ya?» o‘yinida asosiy maqsad nima?",
           ["yerdagi bosh kiyimini qo‘l harakatisiz olish", "to‘pni marraga yetkazish", "toshlarni taxlash",
            "eng tez yugurish"],
           ["Asosiy maqsad — yerdagi bosh kiyimini qo‘l harakatisiz olish."],
           71, "yerdagi bosh kiyimini qo‘l harakatisiz olish"),
    ],
)

# 14 ─ Sana, soat, oraliq
lesson(
    "Sana, soat va oraliqni yozish",
    figures=[lagori],
    cards=[
        rule("Sana",
             "Sanani qisqacha ifodalashda yil, kun, oyni bildiruvchi sonlardan so‘ng **nuqta** qo‘yiladi. Bir xonali "
             "sonlar oldiga **0** qo‘shiladi. Masalan: 2012.09.11. (2012-yilning 9-noyabri).",
             73, "Sanani qisqacha ifodalashda yil, kun, oyni bildiruvchi sonlardan so‘ng nuqta qo‘yiladi"),
        rule("Soat va o‘yin hisobi",
             "Soat, o‘yin hisobi kabilarni ifodalashda **ikki nuqta** ishlatiladi. Masalan: O‘rtoqlik o‘yini kecha "
             "20:15 da boshlangan edi. Bizning jamoa 3:1 hisobida g‘alaba qozondi.",
             73, "Soat, o‘yin hisobi kabilarni ifodalashda ikki nuqtadan foydalaniladi"),
        rule("Oraliq",
             "Boshlanish va yakun oralig‘ini (...dan ...gacha) ifodalashda **tire** qo‘llanadi. Masalan: 5–9-sinflar "
             "(5-, 6-, 7-, 8-, 9-sinflar), 1441–1501-yillar (1441-yildan 1501-yilgacha).",
             73, "Boshlanish va yakun oralig‘i"),
        card("Lagori",
             "Lagori — boshqa millat bolalarining milliy o‘yinlaridan biri. Videolavhada bolalar taxlangan "
             "toshlarni koptokcha bilan yiqitib o‘ynaydi.",
             73, "Lagori boshqa millat bolalarining milliy o‘yinlaridan biridir", fig="p073-lagori"),
        card("O‘yin o‘ynash odobi",
             "Jamoat joyida o‘ynaganda boshqalarga xalal bermaslik kerak: bolalar harakatdagi transport vositalariga, "
             "yo‘lovchilarga xalal bermasligi, ehtiyotsizlik qilmasligi lozim.",
             74, "Bolalar harakatdagi transport vositalariga xalal bermoqda"),
    ],
    examples=[
        ex("Soatni yozamiz",
           "«Kecha soat yigirmadan o‘n besh daqiqa o‘tganda» — raqam bilan qanday yoziladi?",
           ["Soat va daqiqa orasiga ikki nuqta qo‘yiladi."],
           "20:15", 73, "kecha 20:15 da boshlangan edi"),
        ex("Oraliqni yozamiz",
           "«5-, 6-, 7-, 8-, 9-sinflar» qisqacha qanday yoziladi?",
           ["Boshlanish — 5, yakun — 9.", "Oraliqni tire bilan ko‘rsatamiz."],
           "5–9-sinflar", 73, "5-9-sinflar (5-, 6-, 7-, 8-, 9-sinflar)"),
    ],
    qs=[
        ch("Sanani qisqacha yozishda sonlardan so‘ng qaysi belgi qo‘yiladi?",
           ["nuqta", "vergul", "ikki nuqta", "tire"],
           ["Sanada sonlardan so‘ng nuqta qo‘yiladi."],
           73, "sonlardan so‘ng nuqta qo‘yiladi"),
        ch("Sanada bir xonali sonlar oldiga nima qo‘shiladi?",
           ["0 raqami", "1 raqami", "nuqta", "tire"],
           ["Bir xonali sonlar oldiga 0 qo‘shiladi: 09."],
           73, "Bunda birxonali sonlaroldiga 0 raqami qo‘shiladi"),
        ch("Soatni ifodalashda qaysi belgi ishlatiladi?",
           ["ikki nuqta", "nuqta", "tire", "vergul"],
           ["Soat: 20:15."],
           73, "ikki nuqtadan foydalaniladi"),
        ch("O‘yin hisobi qaysi qatorda to‘g‘ri yozilgan?",
           ["3:1 hisobida", "3.1 hisobida", "3-1 hisobida"],
           ["O‘yin hisobi ikki nuqta bilan yoziladi."],
           73, "Bizning jamoa 3:1 hisobida g‘alaba qozondi"),
        ch("«1441-yildan 1501-yilgacha» qisqacha qanday yoziladi?",
           ["1441–1501-yillar", "1441:1501-yillar", "1441.1501-yillar"],
           ["Oraliq tire bilan yoziladi."],
           73, "1441-1501-yillar (1441-yildan 1501-yilgacha)"),
        ch("«...dan ...gacha» oralig‘ini ifodalashda qaysi belgi qo‘llanadi?",
           ["tire", "ikki nuqta", "nuqta", "qo‘shtirnoq"],
           ["Oraliqda tire qo‘llanadi."],
           73, "ni ifodalashda tire qo‘llanadi"),
        txt("Bo‘sh o‘ringa d yoki t qo‘yib, so‘zni yozing: «Velosipe... mingan bola».",
            "velosiped", ["To‘g‘ri yozilishi: velosiped."],
            75, "mingan bola toshlarni tepib yiqitdi", variant=True),
        txt("«Bolalar jamoa... joyida o‘ynash qoidalariga ...» — birinchi so‘zni to‘ldirib yozing.",
            "jamoat", ["To‘g‘ri yozilishi: jamoat (joyi)."],
            75, "joyida o‘ynash qoidalariga", variant=True),
        txt("«Bunday hola... takrorlanmasligi uchun...» — so‘zni to‘ldirib yozing.",
            "holat", ["To‘g‘ri yozilishi: holat."],
            75, "takrorlanmasligi uchun zarur chora-ta", variant=True),
        ch("Lagori qanday o‘yin?",
           ["boshqa millat bolalarining milliy o‘yini", "o‘zbek xalq o‘yini", "kompyuter o‘yini",
            "intellektual teleo‘yin"],
           ["Lagori — boshqa millat bolalarining milliy o‘yini."],
           73, "Lagori boshqa millat bolalarining milliy o‘yinlaridan biridir"),
    ],
)

# 15 ─ Ega va kesim
lesson(
    "Ega va kesim",
    cards=[
        rule("Gapning bosh bo‘laklari",
             "**Kesim** va **ega** gapning bosh bo‘laklari, chunki asosiy ma’lumot ular orqali beriladi. Masalan: "
             "Tohirjon kecha ukasi bilan teatrga bordi. Asosiy ma’lumot — Tohirjonning borgani; qachon, qayerga, "
             "kim bilan borgani — ikkinchi darajali ma’lumot.",
             76, "Kesim va ega gapning bosh bo‘laklari sanaladi"),
        rule("Egani qanday topamiz?",
             "Kesim ko‘pincha **gap oxirida** keladi. Kesimga **kim?, nima?, qayer?** so‘roqlarini berib, ega "
             "topiladi. Yaxshilik bir kuni albatta qaytadi: **qaytadi** — kesim; nima qaytadi? — **yaxshilik** — ega. "
             "Ba’zan ega qatnashmaydi: Ertaga jo‘naymiz.",
             76, "Kesimga kim?, nima?, qayer? so‘roqlarini berib, ega topiladi"),
        card("«Gapimni to‘ldir» o‘yini",
             "Biri ega va kesimni yozadi: akam — keldi. Ikkinchisi gapni to‘ldiradi: Akam universitetdan keldi. "
             "Kecha akam keldi. Akam do‘stlari bilan keldi. Ega va kesim o‘zgarmaydi, ikkinchi darajali bo‘laklar "
             "qo‘shiladi.",
             76, "Akam universitetdan keldi"),
    ],
    examples=[
        ex("Asosiy ma’lumot",
           "«Har qanday o‘yin ma’lum qoidalar asosida o‘ynaladi.» gapining asosiy ma’lumotini toping.",
           ["Kesim: o‘ynaladi.", "Nima o‘ynaladi? — o‘yin: ega."],
           "O‘yin o‘ynaladi.", 76, "ma‘lum qoidalar asosida o‘ynaladi. - O‘yin o‘ynaladi"),
    ],
    qs=[
        ch("Gapning bosh bo‘laklari qaysilar?",
           ["ega va kesim", "to‘ldiruvchi va hol", "aniqlovchi va ega", "kesim va hol"],
           ["Kesim va ega — bosh bo‘laklar."],
           76, "Kesim va ega gapning bosh bo‘laklari sanaladi"),
        ch("Kesim ko‘pincha gapning qayerida keladi?",
           ["oxirida", "boshida", "o‘rtasida"],
           ["Kesim ko‘pincha gap oxirida keladi."],
           76, "Kesim ko‘pincha gap oxirida keladi"),
        ch("«Yaxshilik bir kuni albatta qaytadi.» gapida kesim qaysi?",
           ["qaytadi", "yaxshilik", "albatta", "bir kuni"],
           ["Bu gapda qaytadi — kesim."],
           76, "Bu gapda qaytadi- kesim"),
        ch("Shu gapda ega qaysi?",
           ["yaxshilik", "qaytadi", "albatta", "kuni"],
           ["Nima qaytadi? — Yaxshilik: ega."],
           76, "Demak, yaxshilik - ega"),
        ch("Egani topish uchun kesimga qaysi so‘roqlar beriladi?",
           ["kim?, nima?, qayer?", "qanday?, qaysi?", "qachon?, nega?", "nima qildi?"],
           ["Kesimga kim?, nima?, qayer? so‘roqlari beriladi."],
           76, "Kesimga kim?, nima?, qayer? so‘roqlarini berib"),
        ch("«Ertaga jo‘naymiz.» gapida qaysi bosh bo‘lak qatnashmagan?",
           ["ega", "kesim", "ikkalasi ham bor"],
           ["Ba’zan gapda ega qatnashmaydi: Ertaga jo‘naymiz."],
           76, "Ba‘zan gapda ega qatnashmasligi ham mumkin"),
        ch("«Tohirjon kecha ukasi bilan teatrga bordi.» gapidagi asosiy ma’lumot qaysi?",
           ["Tohirjon bordi", "kecha bordi", "ukasi bilan", "teatrga"],
           ["Asosiy ma’lumot — Tohirjonning borgani."],
           76, "Tohirjonning borgani"),
        ch("«Lagorida ikkita muhim qoida bor.» gapining egasi qaysi?",
           ["qoida", "Lagorida", "ikkita", "muhim"],
           ["Kesim: bor. Nima bor? — qoida: ega."],
           76, "Lagorida ikkita muhim qoida bor"),
        ch("«Lagorini kamida ikki ishtirokchi o‘ynaydi.» gapining egasi qaysi?",
           ["ishtirokchi", "Lagorini", "kamida", "ikki"],
           ["Kim o‘ynaydi? — ishtirokchi: ega."],
           76, "Lagorini kamida ikki ishtirokchi o‘ynaydi"),
        txt("«Ishtirokchilar xavfsizlik qoidalariga amal qilmayapti.» gapining kesimini yozing.",
            "amal qilmayapti", ["Kesim gap oxirida: amal qilmayapti."],
            76, "Ishtirokchilar xavfsizlik qoidalariga amal qilmayapti"),
    ],
)

# 16 ─ Qo‘sh va qator undoshlar
lesson(
    "Qo‘sh va qator undoshlar",
    figures=[rebus, rebus2, intellektual],
    cards=[
        rule("Qo‘sh undosh",
             "**Qo‘sh undosh** — yonma-yon kelgan bir xil undoshlar: tayyor, achchiq, jiddiy. So‘z boshida yoki "
             "oxirida kelgan qo‘sh undoshlardan biri **o‘qilmaydi**: ssenariy, metall, kilogramm.",
             78, "Qo‘sh undosh deganda yonma-yon kelgan bir xil undoshlar tushuniladi", fig="p078-rebuslar"),
        rule("Qator undoshlar",
             "**Qator undoshlar** — bir bo‘g‘inda yonma-yon kelgan har xil undoshlar: go‘sht, bad-jahl, qarz-ga, "
             "trak-tor.",
             78, "bir bo‘g‘inda yonma-yon kelgan har xil undoshlar tushuniladi", fig="p079-rebus"),
        card("Rebus qanday yechiladi?",
             "Rebusda «ixtiro» yashiringan: **mix** dan m olib tashlanadi — ix; **tish** dan sh chiqariladi — ti; "
             "**robot** dan oxirgi uch harf chiqariladi — ro. ix + ti + ro = **ixtiro**.",
             78, "chunki mix tasvirining chap tarafida bitta harfni olib tashlashga ishora"),
        card("Intellektual va harakatli o‘yinlar",
             "Krossvord, shaxmat, «Zakovat» — intellektual o‘yinlar: ular tafakkurni ishlatadi. Bekinmachoq, lanka, "
             "kurash, jonkuyar, quloqcho‘zma — harakatli o‘yinlar.",
             77, "harakatli o‘yinlar (bekinmachoq, lanka, kurash, jonkuyar, quloqcho‘zma)",
             fig="p077-intellektual-oyinlar"),
        card("Tushirib qoldirilgan harflar",
             "Sadriddin Salim Buxoriy: «Illat izlaganga illatdir dunyo, G‘urbat izlaganga g‘urbatdir dunyo. Kim neni "
             "izlasa, topgay begumon, Hikmat izlaganga hikmatdir dunyo». So‘zlarni to‘g‘ri harflar bilan tiklang.",
             79, "G‘urbat izlaganga g‘urbat"),
    ],
    examples=[
        ex("Metall",
           "«metall» so‘zida qo‘sh undosh qaysi va u qanday o‘qiladi?",
           ["ll — yonma-yon kelgan bir xil undoshlar.", "So‘z oxiridagi qo‘sh undoshdan biri o‘qilmaydi."],
           "ll; biri o‘qilmaydi", 78, "ssenariy, metall, kilogramm"),
    ],
    qs=[
        ch("Qo‘sh undosh nima?",
           ["yonma-yon kelgan bir xil undoshlar", "bir bo‘g‘indagi har xil undoshlar", "ikki unli",
            "harflar birikmasi"],
           ["Qo‘sh undosh — yonma-yon kelgan bir xil undoshlar."],
           78, "yonma-yon kelgan bir xil undoshlar"),
        ch("Qaysi so‘zda qo‘sh undosh bor?",
           ["achchiq", "go‘sht", "traktor", "qarzga"],
           ["achchiq — chch: qo‘sh undosh."],
           78, "tayyor, achchiq, jiddiy"),
        ch("Qaysi so‘zda qator undosh bor?",
           ["go‘sht", "tayyor", "jiddiy", "achchiq"],
           ["go‘sht — sh va t bir bo‘g‘inda: qator undosh."],
           78, "go‘sht, bad-jahl, qarz-ga, trak-tor"),
        ch("Qaysi so‘zda qo‘sh undoshdan biri o‘qilmaydi?",
           ["ssenariy", "tayyor", "jiddiy", "achchiq"],
           ["So‘z boshidagi qo‘sh undoshdan biri o‘qilmaydi: ssenariy."],
           78, "So‘z boshida yoki oxirida kelgan qo‘sh undoshlardan biri o‘qilmaydi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["kilogramm", "kilogram", "killogramm"],
           ["To‘g‘ri yozilishi: kilogramm."],
           78, "ssenariy, metall, kilogramm"),
        ch("Rebusda «mix» so‘zidan qaysi harf olib tashlandi?",
           ["m", "x", "i"],
           ["Belgi chap tomondan bitta harfni olib tashlashni ko‘rsatadi: mix — ix."],
           78, "chunki mix tasvirining chap tarafida bitta harfni"),
        txt("Rebus: ix + ti + ro. Qanday so‘z hosil bo‘ladi?",
            "ixtiro", ["ix + ti + ro = ixtiro."],
            78, "Demak, bizda ix hosil bo‘ldi"),
        ch("Qaysi biri intellektual o‘yin?",
           ["shaxmat", "lanka", "jonkuyar", "quloqcho‘zma"],
           ["Shaxmat tafakkurni talab qiladi; qolganlari harakatli o‘yinlar."],
           77, "Intellektual o‘yinlar deganda nimani tushunasiz"),
        ch("«...ikmat izlaganga ...ikmatdir dunyo» — bo‘sh o‘ringa qaysi harf yoziladi?",
           ["h", "x", "q"],
           ["To‘g‘ri yozilishi: hikmat."],
           79, "Kim neni izlasa, top"),
        ch("«Ba...t emasmi, ko‘zlaring ochiq?» — bo‘sh o‘ringa qaysi harf yoziladi?",
           ["x", "h", "q"],
           ["To‘g‘ri yozilishi: baxt."],
           79, "emasmi, ko‘zlaring ochiq"),
    ],
)

# 17 ─ Son
lesson(
    "Son: miqdor va tartib sonlar",
    figures=[zakovat, infografika],
    cards=[
        rule("Son",
             "**Son** — beshta, o‘ntacha, yuzlab kabi **miqdorni** yoki birinchi, yigirmanchi kabi **tartibni** "
             "bildiradigan so‘zlar. Miqdor va tartib sonlar so‘z yoki raqam bilan ifodalanadi.",
             81, "Son so‘z turkumi deganda beshta, o‘ntacha, yuzlab kabi miqdorni"),
        rule("Miqdor sonlarning ma’nolari",
             "**Aniq miqdor:** uchta uzuk, o‘n dona quti. **Chama:** beshtacha bola, o‘nlab she’rlar. **Jam:** uchalasi, "
             "beshovi, oltovlon. **Taqsim:** o‘ntadan olma. **Kasr:** uchdan bir, yarim, chorak.",
             81, "o‘ntadan olma (taqsim)"),
        rule("Foiz",
             "Foizni ifodalashda **%** belgisi yoki **foiz** so‘zi ishlatiladi. % belgisi oldingi songa qo‘shib, "
             "keyingi qo‘shimchadan ajratib yoziladi: 25%, 25% iga, 25% dan.",
             84, "% belgisi o‘zidan oldingi songa qo‘shib yoziladi", fig="p083-infografika"),
        card("«Zakovat» intellektual o‘yini",
             "«Zakovat» — yumaloq stol atrofidagi olti bilimdon va savol mualliflari bahsi. Bir daqiqalik muhokamadan "
             "so‘ng javob aytiladi, o‘yin tomonlardan biri 6 ochko olguncha davom etadi. Teleo‘yin birinchi bor "
             "2001-yilda namoyish etilgan, asoschisi va boshlovchisi — Abdurasul Abdullayev.",
             79, "yumaloq stol atrofidagi olti bilimdon va savol mualliflari", fig="p080-zakovat"),
        card("Gadjet",
             "**Gadjet, qurilma** — ishimizni oson, qulay qiluvchi smartfon, planshet, aqlli soat kabi ixcham texnik "
             "vositalar. Infografikada bolalarning internetdan foydalanish maqsadlari foizlarda berilgan.",
             83, "smartfon, planshet, aqlli soat kabi ixcham texnik vositalar"),
    ],
    examples=[
        ex("Foizni yozamiz",
           "«25 foizdan» birikmasini % belgisi bilan yozing.",
           ["% oldingi songa qo‘shib yoziladi: 25%.", "Keyingi qo‘shimcha ajratib yoziladi: 25% dan."],
           "25% dan", 84, "25%, 25% iga, 25% dan"),
    ],
    qs=[
        ch("Qaysi so‘z tartib son?",
           ["birinchi", "beshta", "o‘nlab", "yarim"],
           ["birinchi — tartibni bildiradi."],
           81, "birinchi, yigirmanchi kabi tartibni"),
        ch("«beshtacha bola» birikmasidagi son qanday miqdorni bildiradi?",
           ["chama, noaniq miqdor", "aniq miqdor", "jam", "kasr"],
           ["beshtacha — chama, noaniq miqdor."],
           81, "beshtacha bola, o‘nlab she‘rlar"),
        ch("«uchalasi» qanday ma’nodagi son?",
           ["jam", "taqsim", "kasr", "tartib"],
           ["uchalasi, beshovi — jam."],
           81, "uchalasi, beshovi, oltovlon (jam)"),
        ch("«o‘ntadan olma» birikmasida son qaysi ma’noda?",
           ["taqsim", "jam", "kasr", "aniq miqdor"],
           ["o‘ntadan — taqsim."],
           81, "o‘ntadan olma (taqsim)"),
        ch("Qaysi so‘z kasrni bildiradi?",
           ["chorak", "uchta", "beshovi", "birinchi"],
           ["uchdan bir, yarim, chorak — kasr."],
           81, "uchdan bir, yarim, chorak (kasr)"),
        ch("Qaysi yozuv to‘g‘ri?",
           ["25% dan", "25 %dan", "25%dan"],
           ["% songa qo‘shib, qo‘shimchadan ajratib yoziladi: 25% dan."],
           84, "25%, 25% iga, 25% dan"),
        ch("«Zakovat» teleo‘yini birinchi bor qachon namoyish etilgan?",
           ["2001-yilda", "2022-yilda", "2011-yilda", "1991-yilda"],
           ["Teleo‘yin birinchi bor 2001-yilda namoyish etilgan."],
           79, "birinchi bor 2001-yilda namoyish etilgan"),
        ch("«Zakovat» teleo‘yinida stol atrofida nechta bilimdon o‘tiradi?",
           ["olti", "o‘n bir", "to‘rt", "o‘n ikki"],
           ["Yumaloq stol atrofida olti bilimdon."],
           79, "yumaloq stol atrofidagi olti bilimdon"),
        ch("«Zakovat» teleo‘yini qachongacha davom etadi?",
           ["tomonlardan biri 6 ochko olguncha", "11 ta savol tugaguncha", "bir soat", "bilimdonlar xato qilguncha"],
           ["Tomonlardan biri 6 ochkoni qo‘lga kiritgunga qadar davom etadi."],
           79, "Teleo‘yin tomonlardan biri 6 ochkoni qo‘lga kiritgunga qadar davom etadi"),
        ch("Matnga ko‘ra, «Zakovat» o‘ynagan kishi nimani anglab yetadi?",
           ["hali o‘sishi, kitob varaqlashi kerakligini", "hamma narsani bilishini", "o‘yin oson ekanini",
            "kitob kerak emasligini"],
           ["U hali o‘sishi, kitob varaqlashi kerakligini anglaydi — bu eng katta burilish."],
           80, "hali o‘sishi, kitob varaqlashi kerakligini"),
    ],
)

# 18 ─ O‘lchov so‘zlari
lesson(
    "O‘lchov so‘zlari",
    figures=[virtual, lugat2, komiks1, komiks2, xato41, xato47, qoidalar],
    cards=[
        rule("O‘lchov so‘zlari",
             "**O‘lchov so‘zlari** vazn, hajm, uzunlik kabi miqdorlarni o‘lchaydigan birliklar: uch gramm tuz, to‘rt "
             "litr sut, 3 metr masofa, 4 soat muhlat. Qoshiq, chelak, quti, og‘iz, qop, uy, qadam kabi so‘zlar ham "
             "son bilan kelib o‘lchov vazifasini bajaradi, ammo doim bir xil miqdorni bildirmaydi: uch qoshiq tuz, "
             "bir uy odam. O‘lchov so‘zlari **hisob so‘zlari** ham deyiladi.",
             87, "O‘lchov so‘zlari hisob so‘zlari ham deyiladi"),
        card("Kompyuter o‘yinlari: foyda va zarar",
             "Hans Yorgen Olsen bug‘udan «World of Warcraft» o‘yinidan o‘rgangan usul bilan qutulgan. Ayrim xorij "
             "maktablarida «Minecraft» bilan dasturlash o‘rgatiladi. Berilib ketishning zarari: o‘yinga qaramlik, "
             "odamovilik, jahldorlik, uyqusizlik, ko‘rishning pasayishi, bosh og‘rig‘i, asabiylik.",
             86, "Ayrim xorij maktablarida", figs=["p085-oyinlar", "p086-soz-izohlari"]),
        card("Rasmli hikoya va komiks",
             "Rasmlar asosida qisqa hikoya tuzing, qahramonlarga ism qo‘ying. Hikoyada yolg‘iz, ikkinchi, innana, "
             "urinmoq, arra, bermoq so‘zlari qatnashsin. Ikkinchi komiksga nom taklif qiling.",
             87, "Quyidagi rasmlar asosida qisqa hikoya tuzing",
             figs=["p088-komiks-maymunlar", "p088-komiks-gullar"]),
        card("Son va so‘z yozilishi",
             "Son raqam bilan ifodalanganda **-ta** qo‘shimchasi raqamdan ajratib yoziladi: 11 ta, 24 ta. So‘z va "
             "birikmalardagi xatolarni topib, to‘g‘rilab ko‘chiring.",
             82, "Son raqam(lar) orqali ifodalanganda -ta qo‘shimchasi", figs=["p088-xatolar", "p090-xatolar"]),
        card("Bob yuzasidan takrorlash",
             "Qoidalar qaysi o‘yinga xos? Yutqizgan bola nafas olmay zuvullab qaytadi — chillak. Ishtirokchi tizzasini "
             "bukmaydi — «Kim oladi-ya shuginani-ya?». Sovrinni marraga olib borguncha raqiblariga chap beradi — "
             "quloqcho‘zma.",
             89, "Keltirilgan qoidalar qaysi o‘yinga xos ekanini aniqlang", fig="p089-oyin-qoidalari"),
    ],
    examples=[
        ex("Qarich va siqim",
           "«Yurtim, bir ... yeringni-da, bir ... tuprog‘ingni-da o‘zgaga bermam.» Bo‘sh o‘rinlarga qarich va siqim "
           "so‘zlaridan mosini qo‘ying.",
           ["Yer uzunlik bilan o‘lchanadi: bir qarich yer.", "Tuproq kaftda olinadi: bir siqim tuproq."],
           "bir qarich yeringni-da, bir siqim tuprog‘ingni-da", 87, "tuprog‘ingni-da o‘zgaga bermam"),
    ],
    qs=[
        ch("O‘lchov so‘zlari yana qanday ataladi?",
           ["hisob so‘zlari", "sheva so‘zlari", "tartib sonlar", "paronimlar"],
           ["O‘lchov so‘zlari hisob so‘zlari ham deyiladi."],
           87, "O‘lchov so‘zlari hisob so‘zlari ham deyiladi"),
        ch("Qaysi so‘zning asl vazifasi o‘lchash emas, lekin son bilan kelib o‘lchov so‘zi bo‘la oladi?",
           ["qoshiq", "gramm", "litr", "metr"],
           ["qoshiq, chelak, quti, qop — asl vazifasi o‘lchash emas."],
           87, "qoshiq, chelak, quti, og‘iz, qop, uy, qadam"),
        ch("«bir uy odam» birikmasida o‘lchov so‘zi qaysi?",
           ["uy", "bir", "odam"],
           ["uy — bu yerda o‘lchov (hisob) so‘zi."],
           87, "o‘n qadam masofa, bir uy odam"),
        ch("«Qaqroq cho‘lda bir piyola tugul, bir ... suvga ham zor edik.» Bo‘sh o‘ringa mosini tanlang.",
           ["qultum", "quloch", "qarich", "nafar"],
           ["Suv ichiladi: bir qultum suv."],
           87, "Qaqroq cho‘lda bir piyola tugul"),
        ch("«Besh lagan osh ikki ... odamga kamlik qilsa kerak-ov.» Bo‘sh o‘ringa mosini tanlang.",
           ["uy", "kosa", "siqim", "qarich"],
           ["Ko‘p odam haqida gap boryapti: ikki uy odam."],
           87, "Besh lagan osh ikki"),
        ch("«Devor o‘lgur ham qalin ekan: naq ikki ... keladi-ya.» Bo‘sh o‘ringa mosini tanlang.",
           ["qarich", "qultum", "nafar", "kosa"],
           ["Qalinlik uzunlik bilan o‘lchanadi: ikki qarich."],
           87, "Devor o‘lgur ham qalin ekan"),
        ch("Kompyuter o‘yinlariga berilib ketishning salbiy oqibati qaysi?",
           ["ko‘rish qobiliyatining pasayishi", "bilimning oshishi", "do‘stlar ko‘payishi", "uyquning yaxshilanishi"],
           ["Mutaxassislar ko‘rish qobiliyatining pasayishini sanaydi."],
           86, "ko‘rish qobiliyatining pasayishi"),
        ch("«odamovilik» so‘zining izohi qaysi?",
           ["odamlardan o‘zini olib qochish", "tez jahli chiqmoq", "o‘yin o‘ynamasa, tura olmaslik", "aylanib yurmoq"],
           ["odamovilik — odamlardan o‘zini olib qochish."],
           86, "odamlardan o‘zini olib qochish"),
        ch("Hans Yorgen Olsen bug‘udan qutulish usulini qayerdan o‘rgangan?",
           ["World of Warcraft o‘yinidan", "Minecraft o‘yinidan", "kitobdan", "o‘qituvchisidan"],
           ["Hans bu usulni World of Warcraft o‘yinidan o‘rgangan edi."],
           86, "o‘yinidan o‘rgangan edi"),
        ch("«Tizzani bukish taqiqlanadi» qoidasi qaysi o‘yinga xos?",
           ["Kim oladi-ya shuginani-ya?", "chillak", "quloqcho‘zma", "lanka"],
           ["Do‘ppini olishda qo‘ldan foydalanish va tizzani bukish taqiqlanadi."],
           72, "tizzani bukish qat‘iyan taqiqlanadi"),
    ],
)

sys.exit(finish())
