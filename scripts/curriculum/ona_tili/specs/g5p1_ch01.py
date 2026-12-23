"""Ona tili 5-sinf, 1-qism, 1-bob: O‘zbekiston — Vatanim manim! (PDF 5–40)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 1, "O‘zbekiston — Vatanim manim!", "grade5/g5p1-ch01-vatan.json", first=1)

D = "ona-tili-5-p1/"
xarita = pic(D + "p005-xarita.webp", 5, "40,142,392,330", raw=True)
qarama = pic(D + "p006-qarama-qarshi.webp", 6, "1")
lugat = pic(D + "p007-izohli-lugat.webp", 7, "70,120,340,268", raw=True)
zanjir = pic(D + "p012-harflar-zanjiri.webp", 12, "24,213,372,298", raw=True)
daraxt = pic(D + "p008-daraxt.webp", 8, "1")
asboblar = pic(D + "p014-musiqa-asboblari.webp", 14, "30,436,362,580", raw=True)
sozlar = pic(D + "p017-sozlar.webp", 17, "1")
majnuntol = pic(D + "p039-majnuntol.webp", 39, "205,252,394,402", raw=True)
harakat1 = pic(D + "p027-harakatlar-1.webp", 27, "1")
harakat2 = pic(D + "p027-harakatlar-2.webp", 27, "2")
diagramma = pic(D + "p029-diagramma.webp", 29, "185,428,372,540", raw=True)
voqealar = pic(D + "p030-voqealar.webp", 30, "1")
doppilar = pic(D + "p036-doppilar.webp", 36, "20,298,388,543", raw=True)
buyumlar = pic(D + "p040-buyumlar.webp", 40, "1")

# 1 ─ Alifbo
lesson(
    "Alifbo va alifbo tartibi",
    figures=[xarita, qarama, zanjir],
    cards=[
        rule("Alifbo nima?",
             "Harflarning ma’lum bir tartibda joylashuvi **alifbo** deyiladi. "
             "Hozirgi o‘zbek alifbosi lotin yozuviga asoslangan.",
             5, "Harflarning ma‘lum bir tartibda joylashuvi alifbo deyiladi. Alifbo so‘zi arab yozuvidagi"),
        rule("Alifbo so‘zining kelib chiqishi",
             "**Alifbo** so‘zi arab yozuvidagi harflar tartibining birinchi va ikkinchi harflari — "
             "**alif** va **bo (be)** nomlarining qo‘shiluvidan hosil bo‘lgan. "
             "Alifboni «Alifbe»dan farqlash kerak: «Alifbe» — birinchi sinfda o‘qilgan savod kitobi.",
             5, "alif va bo (be) nomlarining qo‘shiluvidan hosil bo‘lgan. Alifboni “Alifbe”dan farqlash kerak."),
        card("O‘zbek alifbosining tartibi",
             "A, B, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, X, Y, Z, O‘, G‘, Sh, Ch. "
             "Rasmdagi yarim doiralarda harflar aynan shu tartibda berilgan: har bir so‘zning qarama-qarshi "
             "ma’nosi shu harfdan boshlanadi (shirin — achchiq).",
             [5, 6], ["Hozirgi o‘zbek alifbosi lotin yozuviga asoslangan",
                      "Bu so‘zlar yarim doirada ko‘rsatilgan harfdan boshlanadi"], fig="p006-qarama-qarshi"),
        card("Alifbo tartibida yozish",
             "So‘zlarni alifbo tartibida yozish uchun avval birinchi harfiga qaraymiz: qaysi harf alifboda "
             "oldin kelsa, o‘sha so‘z oldin yoziladi. Birinchi harflar bir xil bo‘lsa, ikkinchi harfga qaraymiz. "
             "Insonga xos sifatlar shu tartibda: Aqlli, Bilimdon, Dono, Epchil…",
             39, "Insonga xos sifatlarni alifbo tartibida yozishni davom ettiring", fig="p005-xarita"),
        card("Harflar zanjiri",
             "Harflar zanjirida so‘zlar yashiringan. Ularni topib, alifbo tartibida yozish — "
             "alifboni mustahkamlashning qiziqarli usuli.",
             12, "zanjiridagi so‘ztarni toping va alifbo tartibida yozing", fig="p012-harflar-zanjiri"),
    ],
    examples=[
        ex("Xaritadagi joy nomlari",
           "Buxoro, Termiz, Andijon, Jizzax nomlarini alifbo tartibida yozing.",
           ["Birinchi harflar: B, T, A, J.",
            "Alifboda A, keyin B, keyin J, keyin T keladi."],
           "Andijon, Buxoro, Jizzax, Termiz", 5, "Xaritadagi joy nomlarini alifbo tartibida yozing"),
    ],
    qs=[
        ch("Harflarning ma’lum bir tartibda joylashuvi nima deyiladi?",
           ["alifbo", "Alifbe", "talaffuz", "imlo"],
           ["Harflarning ma’lum bir tartibda joylashuvi alifbo deyiladi."],
           5, "Harflarning ma‘lum bir tartibda joylashuvi alifbo deyiladi"),
        ch("«Alifbo» so‘zi qaysi harflar nomlarining qo‘shiluvidan hosil bo‘lgan?",
           ["alif va bo (be)", "a va b", "alif va lom", "be va te"],
           ["Alifbo — arab yozuvidagi birinchi va ikkinchi harflar: alif va bo (be) nomlaridan."],
           5, "alif va bo (be) nomlarining qo‘shiluvidan hosil bo‘lgan"),
        ch("«Alifbe» nima?",
           ["birinchi sinfda o‘qilgan savod kitobi", "harflarning tartibi", "lotin yozuvi", "izohli lug‘at"],
           ["«Alifbe» — birinchi sinfda o‘qilgan savod kitobi; uni alifbodan farqlash kerak."],
           5, "“Alifbe” - siz birinchi sinfda o‘qigan savod kitobi"),
        ch("Hozirgi o‘zbek alifbosi qaysi yozuvga asoslangan?",
           ["lotin yozuviga", "arab yozuviga", "kirill yozuviga", "qadimgi turk yozuviga"],
           ["Hozirgi o‘zbek alifbosi lotin yozuviga asoslangan."],
           5, "Hozirgi o‘zbek alifbosi lotin yozuviga asoslangan"),
        ch("Xaritadagi joy nomlarining qaysi qatori alifbo tartibida yozilgan?",
           ["Andijon, Buxoro, Jizzax, Termiz", "Buxoro, Andijon, Termiz, Jizzax",
            "Jizzax, Andijon, Buxoro, Termiz", "Termiz, Jizzax, Buxoro, Andijon"],
           ["Birinchi harflarga qarang: A, B, J, T — alifboda shu tartibda keladi."],
           5, "Xaritadagi joy nomlarini alifbo tartibida yozing", fig="p005-xarita", variant=True),
        txt("Samarqand, Navoiy, Guliston, Qarshi — alifbo tartibida qaysi nom birinchi turadi? Nomni yozing.",
            "Guliston",
            ["Birinchi harflar: S, N, G, Q. Alifboda G harfi ulardan oldin keladi — Guliston birinchi."],
            5, "Xaritadagi joy nomlarini alifbo tartibida yozing", variant=True),
        txt("O‘zbek alifbosida Z harfidan keyin qaysi harf keladi?",
            "O‘",
            ["Joy nomlari jadvalida Zarafshondan keyin O‘rtasaroy, keyin G‘ijduvon keladi: Z, O‘, G‘."],
            6, "Zarafshon O‘rtasaroy G‘ijduvon Shahrisabz"),
        ch("Aqlli, Bilimdon, Dono, Epchil… Qatorni alifbo tartibida qaysi so‘z davom ettiradi?",
           ["Farosatli", "Odobli", "Mehribon", "Halol"],
           ["Epchil E harfi bilan boshlanadi; alifboda E dan keyin F keladi — Farosatli."],
           39, "Aqlli Bilimdon Dono Epchil", variant=True),
        ch("Nukus va Namangan — alifbo tartibida qaysi biri oldin yoziladi?",
           ["Namangan, chunki ikkinchi harfi a harfi u dan oldin keladi",
            "Nukus, chunki u qisqaroq so‘z", "Ikkalasini istalgan tartibda yozish mumkin"],
           ["Birinchi harflar bir xil (N), shuning uchun ikkinchi harfga qaraymiz: a harfi u dan oldin."],
           5, "Urqanch Navoiy Nukus Buxoro", variant=True),
    ],
)

# 2 ─ Gap turlari
lesson(
    "Gapning ifoda maqsadiga ko‘ra turlari",
    figures=[buyumlar],
    cards=[
        rule("Gapning to‘rt turi",
             "Gapning ifoda maqsadiga ko‘ra to‘rtta turi bor: 1) **darak gap**; 2) **so‘roq gap**; "
             "3) **buyruq gap**; 4) **istak gap**.",
             12, "Gapning ifoda maqsadiga ko‘ra to‘rtta turi bor: 1) darak gap; 2) so‘roq gap; 3) buyruq gap; 4) istak gap"),
        card("Turlarni farqlaymiz",
             "Vatan nima? — so‘roq gap. Vatan ona tuproqdan boshlanadi. — darak gap. "
             "Dunyo ko‘raman desang, o‘qi! — buyruq gap. Qaniydi men ham o‘qib, olim bo‘lsam… — istak gap.",
             12, "1. Vatan nima? 2. Vatan ona tuproqdan boshlanadi. 3. Dunyo ko‘raman desang, o‘qi!"),
        rule("Darak gap",
             "Darak gaplar **xabar** ma’nosini bildiradi. Bunday gaplar oxiriga yozuvda **nuqta** qo‘yiladi. "
             "Masalan: Vatan ostonadan boshlanadi.",
             13, "Darak gaplar xabar ma‘nosini bildiradi. Bunday gaplar oxiriga yozuvda nuqta qo‘yiladi"),
        rule("His-hayajonli darak gap",
             "Darak gap his-hayajon bilan aytilsa, gap oxiriga **undov belgisi** qo‘yiladi. "
             "Masalan: Vatanimga xizmat qilaman!",
             13, "Darak gap his-hayajon bilan aytilsa, gap oxiriga undov belgisi qo‘yiladi"),
        card("Rasmdagi buyumlar",
             "Atlas, chopon, beshik, lagan — milliy buyumlar. Ular ishtirokida darak gaplar tuzish mumkin.",
             40, "Rasmdagi narsa-buyumlar nomini toping. Ular ishtirokida 4 ta darak gap tuzib", fig="p040-buyumlar"),
    ],
    examples=[
        ex("So‘roq gapdan darak gapga",
           "«Vatan ostonadan boshlanadimi?» gapini darak gapga aylantiring.",
           ["So‘roq ma’nosini beruvchi -mi qo‘shimchasini tushiramiz.",
            "Gap oxiriga so‘roq belgisi o‘rniga nuqta qo‘yamiz."],
           "Vatan ostonadan boshlanadi.", 13, "Vatan ostonadan boshlanadimi? Vatan ostonadan boshlanadi."),
    ],
    qs=[
        ch("Gapning ifoda maqsadiga ko‘ra nechta turi bor?",
           ["to‘rtta", "uchta", "ikkita", "beshta"],
           ["Darak, so‘roq, buyruq va istak gap — to‘rtta tur."],
           12, "Gapning ifoda maqsadiga ko‘ra to‘rtta turi bor"),
        ch("«Vatan nima?» gapi ifoda maqsadiga ko‘ra qaysi turga kiradi?",
           ["so‘roq gap", "darak gap", "buyruq gap", "istak gap"],
           ["Bu gap orqali biror narsa so‘raladi — bu so‘roq gap."],
           12, "1. Vatan nima? 2. Vatan ona tuproqdan boshlanadi"),
        ch("«Dunyo ko‘raman desang, o‘qi!» gapi qaysi turga kiradi?",
           ["buyruq gap", "so‘roq gap", "istak gap", "darak gap"],
           ["«O‘qi!» — biror ishni bajarishga undash, ya’ni buyruq gap."],
           12, "3. Dunyo ko‘raman desang, o‘qi!"),
        ch("«Qaniydi men ham o‘qib, olim bo‘lsam…» gapi qaysi turga kiradi?",
           ["istak gap", "buyruq gap", "so‘roq gap", "darak gap"],
           ["«Qaniydi… bo‘lsam» — orzu-istakni bildiradi, bu istak gap."],
           12, "4. Qaniydi men ham o‘qib, olim bo‘lsam"),
        ch("Darak gaplar qanday ma’noni bildiradi?",
           ["xabar ma’nosini", "so‘rash ma’nosini", "buyruq ma’nosini", "orzu-istak ma’nosini"],
           ["Darak gaplar xabar ma’nosini bildiradi."],
           13, "Darak gaplar xabar ma‘nosini bildiradi"),
        ch("Oddiy darak gap oxiriga yozuvda qaysi belgi qo‘yiladi?",
           ["nuqta", "so‘roq belgisi", "vergul", "ikki nuqta"],
           ["Darak gaplar oxiriga yozuvda nuqta qo‘yiladi."],
           13, "Bunday gaplar oxiriga yozuvda nuqta qo‘yiladi"),
        ch("«Vatanimga xizmat qilaman!» gapi oxirida nima uchun undov belgisi qo‘yilgan?",
           ["Darak gap his-hayajon bilan aytilgan", "Bu so‘roq gap", "Bu istak gap", "Gap tugamagan"],
           ["Darak gap his-hayajon bilan aytilsa, gap oxiriga undov belgisi qo‘yiladi."],
           13, "Masalan: Vatanimga xizmat qilaman!"),
        txt("So‘roq gapni darak gapga aylantirib yozing: «Mahallada bilimdon yoshlar ko‘pmi?»",
            "Mahallada bilimdon yoshlar ko‘p.",
            ["-mi qo‘shimchasini tushiramiz va oxiriga nuqta qo‘yamiz: Mahallada bilimdon yoshlar ko‘p."],
            13, "Mahallada bilimdon yoshlar ko‘pmi?"),
        txt("Darak gapga aylantirib yozing: «Har bir inson Vatanini ham ota-onasidek qadrlashi kerakmi?»",
            "Har bir inson Vatanini ham ota-onasidek qadrlashi kerak.",
            ["-mi qo‘shimchasini tushiramiz: Har bir inson Vatanini ham ota-onasidek qadrlashi kerak."],
            13, "Har bir inson Vatanini ham ota-onasidek qadrlashi kerakmi?"),
        ch("Rasmdagi buyumlar ishtirokida tuzilgan qaysi gap darak gap?",
           ["Lagan chiroyli naqshlar bilan bezatilgan.", "Laganni menga bering!",
            "Bu chopon kimniki?", "Qaniydi menda ham shunday chopon bo‘lsa…"],
           ["Darak gap xabar beradi va oxiriga nuqta qo‘yiladi: «Lagan chiroyli naqshlar bilan bezatilgan.»"],
           40, "Ular ishtirokida 4 ta darak gap tuzib, yozing", fig="p040-buyumlar", variant=True),
    ],
)

# 3 ─ Bosh va ko‘chma ma’no
lesson(
    "Bosh va ko‘chma ma’no",
    figures=[lugat, daraxt, sozlar, asboblar, majnuntol],
    cards=[
        rule("Bosh ma’no",
             "So‘zni yakka holda ko‘rganda yoki eshitganda anglanadigan birinchi ma’no **bosh ma’no** sanaladi. "
             "Masalan: bosh — odam a’zosi, oq — rang.",
             20, "So‘zni yakka holda ko‘rganda yoki eshitganda anglanadigan birinchi ma‘no bosh ma‘no sanaladi"),
        rule("Ko‘chma ma’no",
             "Agar so‘z boshqa so‘zlar bilan bog‘lanib kelsa, uning **ko‘chma ma’nosi** hosil bo‘lishi mumkin. "
             "Ko‘chma ma’no bosh ma’nodan farqli, unga qo‘shimcha ma’nodir. "
             "Masalan: ko‘chaning boshi — ko‘chaning boshlang‘ich qismi, oq yo‘l — xatarsiz yo‘l.",
             20, "Ko‘chma ma‘no bosh ma‘nodan farqli, unga qo‘shimcha ma‘nodir"),
        card("Juftlarni solishtiramiz",
             "ko‘ylakning etagi — tog‘ning etagi; odamning qulog‘i — qozonning qulog‘i; "
             "odamning ko‘zi — buloqning ko‘zi; toza kiyim — toza qalb. Har juftda bitta so‘z bosh, "
             "ikkinchisi ko‘chma ma’noda keladi.",
             20, "ko‘ylakning etagi toza qalb qozonning qulog‘i odamning ko‘zi tog‘ning etagi toza kiyim"),
        card("Bir so‘z — ikki ma’no",
             "Qaynamoq: 1. Qozonda sho‘rva qaynayapti (bosh ma’no). 2. Dalalarda ish qaynaydi (ko‘chma ma’no).",
             21, "Qaynamoq - 1. Qozonda sho‘rva qaynayapti. 2. Dalalarda ish qaynaydi"),
        card("Yangi so‘zlar",
             "yantoq — cho‘lda o‘sadigan, tikanli, ko‘p yillik begona o‘t; xoqon — hukmdor, podshoh; "
             "falokat — musibat, ko‘ngilsiz voqea; taxmon — sandiq qo‘yib, ustiga o‘rin-ko‘rpa yig‘iladigan "
             "tokchasimon joy; qo‘ra — qo‘ylarni saqlashga mo‘ljallangan maxsus joy; tarsaki — shapaloq.",
             [8, 16], ["Quyidagi so‘zlarning izohini aniqlab, daftaringizga yozing",
                       "Quyidagi so‘zlar va ularning izohini o‘zaro moslab yozing"],
             figs=["p007-izohli-lugat", "p008-daraxt"]),
        card("Aytilishi va yozilishi",
             "changqovuz, pochtachi, kitob, mushtlashmoq, sehr, uzr, urush, sayr — bu so‘zlarni talaffuz qilib, "
             "aytilishi va yozilishidagi farqqa e’tibor bering.",
             17, "Quyidagi so‘zlarni talaffuz qiling. Aytilishi va yozilishida qanday farq borligini yozing",
             fig="p017-sozlar"),
    ],
    examples=[
        ex("Ko‘chma ifoda",
           "«Sakson bilan sirlashgan, ko‘zoynaksiz kitob o‘qiydigan buvim bor edi.» Ajratilgan bo‘lak qanday ma’noni bildiradi?",
           ["«Sakson bilan sirlashgan» so‘zma-so‘z emas, ko‘chma ma’noda qo‘llangan.",
            "U buvining yoshini bildiradi."],
           "sakson yoshga kirgan", 20, "Sakson bilan sirlashgan - sakson yoshga kirgan"),
    ],
    qs=[
        ch("So‘zni yakka holda ko‘rganda yoki eshitganda anglanadigan birinchi ma’no qanday ataladi?",
           ["bosh ma’no", "ko‘chma ma’no", "qo‘shimcha ma’no", "izoh"],
           ["Bunday birinchi ma’no bosh ma’no sanaladi."],
           20, "anglanadigan birinchi ma‘no bosh ma‘no sanaladi"),
        ch("«Ko‘chaning boshi» birikmasida «bosh» so‘zi qanday ma’noni bildiradi?",
           ["ko‘chaning boshlang‘ich qismi", "odamning a’zosi", "rahbar, boshliq", "eng katta uy"],
           ["Bu ko‘chma ma’no: ko‘chaning boshi — ko‘chaning boshlang‘ich qismi."],
           20, "ko‘chaning boshi- ko‘chaning boshlang‘ich qismi"),
        ch("«Oq yo‘l» birikmasi nimani bildiradi?",
           ["xatarsiz yo‘l", "oq rangli yo‘l", "qorli yo‘l", "uzun yo‘l"],
           ["«Oq» bu yerda ko‘chma ma’noda: oq yo‘l — xatarsiz yo‘l."],
           20, "oq yo‘l - xatarsiz yo‘l"),
        txt("«Tog‘ning etagi» birikmasida «etak» so‘zi bosh ma’noda qo‘llanganmi yoki ko‘chma ma’noda? "
            "Bitta so‘z bilan yozing: bosh yoki ko‘chma.",
            "ko‘chma",
            ["Etakning bosh ma’nosi — kiyimning pastki qismi (ko‘ylakning etagi). Tog‘ning etagi — ko‘chma ma’no."],
            20, "ko‘ylakning etagi toza qalb qozonning qulog‘i odamning ko‘zi tog‘ning etagi",
            accept=["ko‘chma ma’no", "ko‘chma ma’noda"]),
        txt("«Odamning qulog‘i» birikmasida «quloq» so‘zi qaysi ma’noda? Bitta so‘z bilan yozing: bosh yoki ko‘chma.",
            "bosh",
            ["Quloq — odam a’zosi, bu so‘zning birinchi, bosh ma’nosi. Qozonning qulog‘i esa ko‘chma ma’no."],
            20, "toza kiyim odamning qulog‘i buloqning ko‘zi",
            accept=["bosh ma’no", "bosh ma’noda"]),
        ch("«Yantoq» so‘zining izohi qaysi?",
           ["cho‘lda o‘sadigan, tikanli, ko‘p yillik begona o‘t", "hukmdor, podshoh",
            "musibat, ko‘ngilsiz voqea", "dala, cho‘l, sahro"],
           ["Yantoq — cho‘lda o‘sadigan, tikanli, ko‘p yillik begona o‘t."],
           8, "G cho‘lda o‘sadigan, tikanli, ko‘p yillik begona o‘t"),
        ch("«Xoqon» so‘zi nimani bildiradi?",
           ["hukmdor, podshoh", "dala, cho‘l, sahro", "musibat, ko‘ngilsiz voqea", "atrofi o‘ralgan joy"],
           ["Xoqon — hukmdor, podshoh. Matnda O‘g‘uzxon Turk davlatining xoqoni deyilgan."],
           8, "F hukmdor, podshoh"),
        ch("«Changqovuz» matnida «qo‘lga tushdim» birikmasi qanday ma’noni bildiradi?",
           ["biror nojo‘ya ish bilan tutilmoq", "qo‘lini jarohatlamoq", "biror narsani qo‘lga olmoq",
            "qo‘rqib ketmoq"],
           ["Bola changqovuzni so‘ramay olganini buvisi bilib qoldi — u nojo‘ya ish bilan tutildi."],
           21, "Kechki payt echkilarni daladan haydab kelib, qo‘raga qamayotganimda “qo‘lga tushdim”"),
        ch("Rasmdagi qaysi musiqa asbobi changqovuz bo‘lishi mumkin?",
           ["pastdagi kichkina metall asbob — u labga qo‘yib chalinadi",
            "chapdagi ikkita katta qizil nog‘ora",
            "uzun dastali, torli katta asbob",
            "o‘ngdagi uzun yog‘och nay"],
           ["Matnda changqovuz kichkinagina, baxmal matoga o‘raladigan va labga qo‘yib chalinadigan asbob deyilgan."],
           [14, 15], ["Rasmdagi qaysi musiqa asbobini changqovuz deb o‘ytaysiz",
                      "jonajon changqovuzini labga qo‘yib, kuy chalib berardi"],
           fig="p014-musiqa-asboblari"),
        ch("She’rdagi «Quyosh kulib qaraydi» misrasida «kulib» so‘zi qaysi ma’noda qo‘llangan?",
           ["ko‘chma ma’noda", "bosh ma’noda", "ikkalasida ham emas"],
           ["Quyosh odamdek kula olmaydi — so‘z ko‘chma ma’noda: quyosh charaqlab chiqdi."],
           39, "Bulutning orasidan Quyosh kulib qaraydi", fig="p039-majnuntol"),
    ],
)

# 4 ─ Fe’l
lesson(
    "Fe’l: harakat va holat fe’llari",
    figures=[harakat1, harakat2],
    cards=[
        rule("Fe’l nimani ifodalaydi?",
             "**Fe’llar** harakat va holatni ifodalaydi. Masalan: Hasharda yigitlar meva **uzdi**, qizlar yer "
             "**supurdi**. (harakat) Keksalar yoshlarning mehnatsevarligini ko‘rib **quvondi**. (holat)",
             27, "Fe‘llar harakat va holatni ifodalaydi. Masalan: Hasharda yigitlar meva uzdi, qizlar yer supurdi"),
        rule("Bajaruvchi",
             "Harakat yoki holatni shaxs yoki narsa bajaradi. Ushbu shaxs yoki narsa **bajaruvchi** deyiladi. "
             "Masalan: **Mevalar** pishdi. **Bog‘bon** ularni qushlardan himoya qilmoqda.",
             27, "Harakat yoki holatni shaxs yoki narsa bajaradi. Ushbu shaxs yoki narsa bajaruvchi"),
        rule("Harakat va holat fe’llari",
             "Fe’llar nimani atab kelishiga ko‘ra harakat va holat fe’llariga bo‘linadi. **Harakat fe’llari** "
             "jismoniy faoliyat natijasida ro‘y bergan harakatni bildiradi. **Holat fe’llari** esa shaxsning ichki "
             "kechinmalari va narsalarning bir holatdan ikkinchisiga o‘tish jarayonini ifodalaydi. "
             "Masalan: o‘stirmoq — harakat fe’li, isimoq — holat fe’li.",
             28, "Harakat fe‘llari jismoniy faoliyat natijasida ro‘y bergan harakatni bildiradi"),
        card("Rasmlardagi harakatlar",
             "Rasmlarga qarang: bolalar dars tayyorlayapti, kitob o‘qiyapti, skripka chalyapti, rasm chizyapti. "
             "Bu so‘zlar — harakatni bildiruvchi fe’llar.",
             27, "Rasmlarni diqqat bilan kuzating. Ulardagi harakat va holatni", figs=["p027-harakatlar-1", "p027-harakatlar-2"]),
        card("Ikki guruh",
             "Harakat fe’llari: yozmoq, yugurmoq, gaplashmoq, yasamoq, ekmoq, quymoq. "
             "Holat fe’llari: sarg‘aymoq, xafa bo‘lmoq, qizarmoq, ikkilanmoq, hayratlanmoq, quvonmoq.",
             29, "yozmoq, yugurmoq, sarg‘aymoq, xafa bo‘lmoq, gaplashmoq, qimirlamoq, qizarmoq, yasamoq, ikkilanmoq"),
    ],
    examples=[
        ex("Fe’llarni ajratamiz",
           "«Sakramoq» va «qizarmoq» fe’llarini guruhlarga ajrating.",
           ["Sakramoq — jismoniy harakat: oyoq bilan sakraymiz.",
            "Qizarmoq — holat: yuz yoki meva bir holatdan ikkinchisiga o‘tadi."],
           "sakramoq — harakat fe’li, qizarmoq — holat fe’li",
           28, "Jismoniy harakatni ifodalovchi so‘zlar Holatni ifodalovchi so‘zlar sakramoq qizarmoq"),
    ],
    qs=[
        ch("Fe’llar nimani ifodalaydi?",
           ["harakat va holatni", "narsaning nomini", "narsaning belgisini", "narsaning sonini"],
           ["Fe’llar harakat va holatni ifodalaydi."],
           27, "Fe‘llar harakat va holatni ifodalaydi"),
        ch("«Hasharda yigitlar meva uzdi» gapidagi fe’l qaysi?",
           ["uzdi", "hasharda", "yigitlar", "meva"],
           ["Harakatni bildiruvchi so‘z — uzdi."],
           27, "Hasharda yigitlar meva uzdi"),
        ch("«Keksalar yoshlarning mehnatsevarligini ko‘rib quvondi» gapidagi «quvondi» qanday fe’l?",
           ["holat fe’li", "harakat fe’li", "bu fe’l emas"],
           ["Quvonmoq — ichki kechinma, shuning uchun holat fe’li."],
           27, "Keksalar yoshlarning mehnatsevarligini ko‘rib quvondi"),
        txt("«Mevalar pishdi.» gapida bajaruvchi qaysi so‘z? Yozing.",
            "mevalar",
            ["Pishish holatini mevalar bajaradi — bajaruvchi: mevalar."],
            27, "Masalan: Mevalar pishdi"),
        ch("Harakat fe’llari nimani bildiradi?",
           ["jismoniy faoliyat natijasida ro‘y bergan harakatni", "shaxsning ichki kechinmalarini",
            "narsaning rangini", "narsalarning sonini"],
           ["Harakat fe’llari jismoniy faoliyat natijasida ro‘y bergan harakatni bildiradi."],
           28, "Harakat fe‘llari jismoniy faoliyat natijasida ro‘y bergan harakatni bildiradi"),
        txt("«Yugurmoq» — harakat fe’limi yoki holat fe’li? Bitta so‘z bilan yozing: harakat yoki holat.",
            "harakat",
            ["Yugurish — jismoniy faoliyat, shuning uchun yugurmoq harakat fe’li."],
            29, "yozmoq, yugurmoq, sarg‘aymoq, xafa bo‘lmoq", accept=["harakat fe’li"]),
        txt("«Xafa bo‘lmoq» — harakat fe’limi yoki holat fe’li? Bitta so‘z bilan yozing: harakat yoki holat.",
            "holat",
            ["Xafa bo‘lish — shaxsning ichki kechinmasi, shuning uchun holat fe’li."],
            29, "sarg‘aymoq, xafa bo‘lmoq, gaplashmoq", accept=["holat fe’li"]),
        ch("Qaysi qatorda faqat holat fe’llari berilgan?",
           ["yayramoq, quvonmoq, hayratlanmoq", "ekmoq, solmoq, quymoq",
            "ulashmoq, parvarishlamoq, aylanmoq", "sakramoq, ekmoq, solmoq"],
           ["Yayramoq, quvonmoq, hayratlanmoq — ichki kechinmalar; qolgan qatorlarda jismoniy harakatlar bor."],
           28, "yayramoq, quvonmoq, bilmoq, ulashmoq, parvarishlamoq"),
        ch("Rasmda bolalar qanday harakatlarni bajaryapti?",
           ["kitob o‘qiyapti, skripka chalyapti, rasm chizyapti", "yuguryapti, sakrayapti, suzyapti",
            "uxlayapti, ovqatlanyapti, yig‘layapti", "ekin ekyapti, suv quyyapti, yer supuryapti"],
           ["Rasmda qiz kitob o‘qiyapti, ikkinchi qiz skripka chalyapti, bola rasm chizyapti."],
           27, "Rasmlarni diqqat bilan kuzating. Ulardagi harakat va holatni", fig="p027-harakatlar-2"),
    ],
)

# 5 ─ Matn
lesson(
    "Matn",
    figures=[diagramma, voqealar, doppilar],
    cards=[
        rule("Matn nima?",
             "**Matn** bir nechta gapdan tuziladi. Gaplar matnni hosil qilishi uchun: 1) biror mavzu doirasida "
             "birlasha olishi; 2) mazmun va grammatik jihatdan bog‘langan bo‘lishi lozim.",
             29, "Matn bir nechta gapdan tuziladi. Gaplar matnni hosil qilishi uchun: 1) biror mavzu doirasida birlasha olishi"),
        card("Gaplar qanday bog‘lanadi?",
             "Mahallamizda ikkita do‘kon bor. Ular yonma-yon joylashgan. Lekin ko‘pchilik o‘ng tomondagi do‘kondan "
             "savdo qiladi. Chunki u yerda mahsulot turlari ko‘proq. — Bu matn mahalladagi do‘konlar mavzusida; "
             "gaplar **ular, u yerda, lekin, chunki** so‘zlari yordamida bog‘langan.",
             29, "Mahallamizda ikkita do‘kon bor. Ular yonma-yon joylashgan"),
        card("Ma’lumotni matnga aylantiramiz",
             "Diagrammada yurtimizdagi teatr, muzey va mehmonxonalar soni berilgan (stat.uz, 2023-yil). "
             "Bu ma’lumotlarni yozma shaklda ifodalab, kichik matn tuzish mumkin.",
             29, "Quyidagi diagrammada yurtimizdagi teatr, muzey va mehmonxonalar soni haqida", fig="p029-diagramma"),
        card("Rasm asosida hikoya",
             "Rasmda ifodalangan voqealar ketma-ketligi asosida hikoya yozing. Atrofni tasvirlashni ham unutmang "
             "va hikoyangizga sarlavha qo‘ying.",
             30, "Rasmda ifodalangan voqealar ketma-ketligi asosida hikoya yozing", fig="p030-voqealar"),
        card("Tasviriy matn: do‘ppi",
             "Do‘ppi uch qismdan — tepa, kizak va jiyakdan tuzilgan. O‘zbekistonning har bir hududi o‘ziga xos "
             "do‘ppisi bilan ajralib turadi: Buxoro, Shahrisabz, Chust, Boysun do‘ppilari.",
             35, "Do‘ppi uch qismdan - tepa (aylana va to‘rtburchak shaklida bichiladi), kizak", fig="p036-doppilar"),
    ],
    examples=[
        ex("Matnmi yoki yo‘qmi?",
           "«Mahallamizda ikkita do‘kon bor. Ular yonma-yon joylashgan.» — bu gaplar matn hosil qiladimi?",
           ["Ikkala gap bitta mavzuda — mahalladagi do‘konlar haqida.",
            "Ikkinchi gapdagi «ular» so‘zi birinchi gapdagi do‘konlarga ishora qilib, gaplarni bog‘laydi."],
           "Ha, matn hosil qiladi.", 29, "Mahallamizda ikkita do‘kon bor. Ular yonma-yon joylashgan"),
    ],
    qs=[
        ch("Matn nimadan tuziladi?",
           ["bir nechta gapdan", "bitta so‘zdan", "faqat sarlavhadan", "alohida harflardan"],
           ["Matn bir nechta gapdan tuziladi."],
           29, "Matn bir nechta gapdan tuziladi"),
        ch("Gaplar matn hosil qilishi uchun nima lozim?",
           ["biror mavzu doirasida birlashishi va mazmun, grammatik jihatdan bog‘lanishi",
            "hammasi so‘roq gap bo‘lishi", "har biri boshqa mavzuda bo‘lishi", "hammasi bir xil so‘z bilan boshlanishi"],
           ["Gaplar bir mavzu doirasida birlashishi va mazmunan, grammatik jihatdan bog‘langan bo‘lishi kerak."],
           29, "2) mazmun va grammatik jihatdan bog‘langan bo‘lishi"),
        ch("Qaysi gaplar matn hosil qiladi?",
           ["Mahallamizda ikkita do‘kon bor. Ular yonma-yon joylashgan.",
            "Mahallamizda ikkita do‘kon bor. Kabutar uzoqlarga uchibdi.",
            "Quyosh kulib qaraydi. Lagan naqshlar bilan bezatilgan.",
            "Do‘ppi uch qismdan tuzilgan. Yugurmoq — harakat fe’li."],
           ["Birinchi qatordagi gaplar bitta mavzuda va «ular» so‘zi bilan bog‘langan."],
           29, "Mahallamizda ikkita do‘kon bor. Ular yonma-yon joylashgan"),
        ch("«Lekin ko‘pchilik o‘ng tomondagi do‘kondan savdo qiladi. Chunki u yerda mahsulot turlari ko‘proq.» "
           "Bu gaplarni qaysi so‘z bog‘lab turibdi?",
           ["chunki", "ko‘pchilik", "savdo", "mahsulot"],
           ["«Chunki» so‘zi ikkinchi gap birinchisining sababini aytayotganini ko‘rsatadi."],
           29, "Lekin ko‘pchilik o‘ng tomondagi dokondan savdo qiladi"),
        txt("Diagrammaga ko‘ra yurtimizda qaysi muassasalar eng ko‘p: teatr, muzey yoki mehmonxona? Bitta so‘z bilan yozing.",
            "mehmonxona",
            ["Diagrammadagi eng katta qism — mehmonxonalar: ular 1167 ta, muzeylar 134 ta, teatrlar 50 ta."],
            29, "Soni Teatr 50 Muzey 134 Mehmonxona 1167", fig="p029-diagramma",
            accept=["mehmonxonalar"]),
        ch("Qaysi gap do‘ppini tasvirlaydi?",
           ["Do‘ppi uch qismdan — tepa, kizak va jiyakdan tuzilgan.",
            "O‘zbeklar qadimdan boy madaniyati bilan atrofdagilarni hayratga solgan.",
            "Milliy liboslar va bosh kiyimlar kundalik hayotning ajralmas qismi bo‘lgan.",
            "Mahallamizda ikkita do‘kon bor."],
           ["Tasviriy gap narsaning o‘zini — shakli, qismlari, bezagini ko‘rsatadi: do‘ppining uch qismi."],
           35, "Do‘ppi uch qismdan - tepa (aylana va to‘rtburchak shaklida bichiladi), kizak"),
        txt("Do‘ppining gardish shaklidagi o‘rta qismi nima deb ataladi?",
            "kizak",
            ["Kitobda: kizagi (do‘ppining gardish shaklidagi o‘rta qismi)."],
            35, "kizagi (do‘ppining gardish shaklidagi o‘rta qismi)"),
        ch("Qaysi do‘ppi to‘q rangda bo‘lib, timsollari oq iplarda tikiladi va atrofida o‘n oltita qubba tasviri bor?",
           ["Chust do‘ppisi", "Buxoro do‘ppisi", "Shahrisabz do‘ppisi", "Boysun do‘ppisi"],
           ["Chust do‘ppilari to‘q rangda, timsollari oq iplarda tikilgan, atrofida o‘n oltita qubba tasviri bor."],
           36, "Chust do‘ppilari to‘q rangda bo‘ladi. Do‘ppidagi timsollar oq iplarda tikilgan"),
        ch("Buxoro do‘ppisi qanday iplar bilan tikiladi?",
           ["tilla va kumush rangli iplar bilan", "faqat oq iplar bilan", "qora jun iplar bilan",
            "rangli ipak bilan iroqi chokda"],
           ["Buxoroning do‘ppisi zarrin naqshli bo‘lib, tasmaga tilla va kumush rangli iplar bilan tikiladi."],
           36, "tasmaga tilla va kumush rangli iplar bilan tikiladi"),
        ch("Do‘ppi haqidagi tasviriy matnga qaysi sarlavha mos keladi?",
           ["Do‘ppi — milliylik timsoli", "Mahalladagi do‘konlar", "Kabutar va qafas", "Changqovuz"],
           ["Matn do‘ppi haqida, sarlavha ham uning mavzusini aks ettirishi kerak."],
           37, "Do‘ppi - milliylik timsoli"),
    ],
)

sys.exit(finish())
