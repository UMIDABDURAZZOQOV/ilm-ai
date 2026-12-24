"""Ona tili 5-sinf, 1-qism, 2-bob: Fan va texnologiyalar (PDF 42–80)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 2, "Fan va texnologiyalar", "grade5/g5p1-ch02-fan.json", first=6)

D = "ona-tili-5-p1/"
texnika1 = pic(D + "p044-texnika-1.webp", 44, "222,226,402,378", raw=True)
texnika2 = pic(D + "p044-texnika-2.webp", 44, "30,374,392,478", raw=True)
budilnik = pic(D + "p045-soat.webp", 45, "1")
quyosh = pic(D + "p045-quyosh-soati.webp", 45, "2")
qum = pic(D + "p045-qum-soati.webp", 45, "3")
qol = pic(D + "p050-qol-soatlari.webp", 50, "1")
qurilmalar = pic(D + "p080-qurilmalar.webp", 80, "18,46,382,508", raw=True)
lugat = pic(D + "p069-lugat.webp", 69, "38,379,406,534", raw=True)
qirov = pic(D + "p062-qirov.webp", 62, "1")
yer = pic(D + "p072-yer-qatlamlari.webp", 72, "40,140,197,252", raw=True)
kerak = pic(D + "p072-kerakli-narsalar.webp", 72, "266,116,378,258", raw=True)
uy1 = pic(D + "p073-aqlli-uy.webp", 73, "270,52,398,110", raw=True)
uy2 = pic(D + "p074-aqlli-uy.webp", 74, "8,470,360,595", raw=True)

# 6 ─ Unlilar talaffuzi va imlosi
lesson(
    "Unli tovushlarning talaffuzi va imlosi",
    figures=[budilnik, quyosh, qum, qol, texnika1, texnika2, qurilmalar],
    cards=[
        rule("A va o",
             "Nutqimizda **a** va **o** tovushlarining yozilishi va aytilishi doim ham mos kelavermaydi. "
             "**a** tovushi savol, zamon, baho, jahon, navbat, varaq so‘zlarida o kabi aytilsa-da, **a** yoziladi.",
             50, "Jumladan, a tovushi savol, zamon, baho, jahon, navbat, varaq"),
        rule("O harfi qanday yoziladi?",
             "**o** tovushi kompyuter, okean, monitoring, omonim singari so‘zlarda a, tonna, Yevropa, tort kabi "
             "so‘zlarda o‘ aytilsa-da, **o** yoziladi. Termos, tormoz, direktor kabi so‘zlarning oxirgi "
             "bo‘g‘inidagi o tovushi i ga moyil aytilsa ham, **o** yoziladi.",
             50, "Termos, tormoz, direktor kabi so‘zlarning oxirgi bo‘g‘inidagi"),
        rule("E va u",
             "**E** tovushi kecha, ekran, ne’mat kabi so‘zlarda aniq talaffuz qilinadi. Telefon, teatr, okean, "
             "material kabi so‘zlarda i ga o‘xshash aytiladi, lekin **e** yoziladi. **U** tovushi kunduzi, qovun, "
             "tovuq kabi so‘zlarda i kabi aytilsa ham, **u** yoziladi.",
             58, "Telefon, teatr, okean, material kabi so‘zlarda i ga o‘xshash aytiladi, lekin e yoziladi"),
        rule("I va o‘",
             "**I** tovushi bir, kir, qirg‘oq kabi so‘zlarda qisqa talaffuz etilsa ham, yozuvda saqlanadi. "
             "**O‘** tovushi ayrim shevalarda u ga o‘xshash aytilsa ham, **o‘** yoziladi. Masalan: to‘y, o‘rdak, xo‘roz.",
             58, "ayrim shevalarda u ga o‘xshash aytilsa ham"),
        card("Soatning paydo bo‘lish tarixi",
             "Dastlabki quyosh soatida aylana markaziga **gnomon** — o‘q o‘rnatilgan, uning soyasi vaqtni "
             "ko‘rsatgan. Qum va suv soatlari deyarli bir vaqtda yaratilgan; Qadimgi Rimda suv soatini "
             "«klepsidra» deyishgan. Ilk cho‘ntak soatlarini XVI asrda nemis ustasi Peter Genleyn ixtiro qilgan, "
             "qo‘l soatlari esa 1809-yildan ommalasha boshlagan.",
             [45, 46], ["Qadimgi Rimda suv soatlarini “klepsidra” deb atashgan",
                        "Ilk cho‘ntak soatlarini XVI asrda nemis ustasi Peter Genleyn ixtiro qilgan"],
             figs=["p045-soat", "p045-quyosh-soati", "p045-qum-soati", "p050-qol-soatlari"]),
        card("Fan atamalari",
             "Teleskop, linza, kosmik apparat, kislorod, elektr zaryadi — fan va texnikaga oid atamalar. "
             "Ularni yozishda talaffuzga emas, imlo qoidasiga tayaning.",
             43, "Eng oddiy teleskop truba va ikkita maxsus shisha", figs=["p044-texnika-1", "p044-texnika-2"]),
    ],
    examples=[
        ex("Xatoni to‘g‘rilaymiz",
           "Xato yozilgan so‘zlarni to‘g‘rilang: komol, zovol.",
           ["Bu so‘zlarda a tovushi o kabi eshitiladi, lekin a yoziladi.",
            "komol → kamol, zovol → zavol."],
           "kamol, zavol", 51, "komol, ta‘rif, zovol, novda, sovdo"),
    ],
    qs=[
        ch("«Savol», «zamon», «jahon» so‘zlarida a tovushi qanday aytiladi va qanday yoziladi?",
           ["o kabi aytiladi, lekin a yoziladi", "a kabi aytiladi va o yoziladi",
            "o kabi aytiladi va o yoziladi", "i kabi aytiladi, a yoziladi"],
           ["Qoida: a tovushi savol, zamon, jahon so‘zlarida o kabi aytilsa-da, a yoziladi."],
           50, "Jumladan, a tovushi savol, zamon, baho, jahon, navbat, varaq"),
        ch("«Direktor» so‘zining oxirgi bo‘g‘inidagi o tovushi qanday aytiladi?",
           ["i ga moyil aytiladi, lekin o yoziladi", "u kabi aytiladi va u yoziladi",
            "a kabi aytiladi va a yoziladi", "umuman aytilmaydi"],
           ["Termos, tormoz, direktor so‘zlarining oxirgi bo‘g‘inidagi o i ga moyil aytilsa ham, o yoziladi."],
           50, "Termos, tormoz, direktor kabi so‘zlarning oxirgi bo‘g‘inidagi"),
        ch("«Telefon», «teatr» so‘zlarida e tovushi qanday aytiladi?",
           ["i ga o‘xshash aytiladi, lekin e yoziladi", "aniq e aytiladi", "a kabi aytiladi", "o kabi aytiladi"],
           ["Telefon, teatr, okean, material so‘zlarida e i ga o‘xshash aytiladi, lekin e yoziladi."],
           58, "Telefon, teatr, okean, material kabi so‘zlarda i ga o‘xshash aytiladi"),
        txt("Xato yozilgan so‘zni to‘g‘rilab yozing: kampyuter",
            "kompyuter",
            ["Kompyuter so‘zida o tovushi a kabi eshitiladi, lekin o yoziladi: kompyuter."],
            78, "fotoaparat - kampyuter"),
        txt("Xato yozilgan so‘zni to‘g‘rilab yozing: mikraskop",
            "mikroskop",
            ["O tovushi a kabi eshitilsa ham, o yoziladi: mikroskop."],
            78, "( mikraskop ) elektron po‘chta radyo"),
        txt("Xato yozilgan so‘zni to‘g‘rilab yozing: transpirt",
            "transport",
            ["Oxirgi bo‘g‘indagi o i ga moyil eshitilsa ham, o yoziladi: transport."],
            78, "operatr transpirt"),
        ch("Qaysi qatorda «kunduzi», «qovun», «tovuq» so‘zlarining imlosi to‘g‘ri tushuntirilgan?",
           ["u tovushi i kabi aytilsa ham, u yoziladi", "u o‘rniga i yoziladi",
            "u o‘rniga o yoziladi", "u tovushi umuman yozilmaydi"],
           ["U tovushi kunduzi, qovun, tovuq kabi so‘zlarda i kabi aytilsa ham, u yoziladi."],
           58, "U tovushi kunduzi, qovun, tovuq kabi so‘zlarda i kabi aytilsa ham, u yoziladi"),
        txt("Rasmdagi 10-raqamli qurilmaning nomini imlo qoidasiga ko‘ra to‘g‘ri yozing.",
            "monitor",
            ["Bu monitor. O tovushi a kabi eshitilsa ham, o yoziladi: monitor."],
            [79, 50], ["Rasmdagi narsa-buyumlar nomini ro‘yxat shaklida yozing",
                       "kompyuter, okean, monitoring, omonim singari"],
            fig="p080-qurilmalar"),
        ch("Rasmdagi quyosh soatida vaqtni nima ko‘rsatgan?",
           ["gnomonning soyasi", "qum zarralari", "oqib tushayotgan suv", "prujina"],
           ["Gnomonning soyasi quyoshning harakatiga qarab vaqtni ko‘rsatib turgan."],
           45, "Gnomonning soyasi quyoshning harakatiga qarab vaqtni ko‘rsatib turgan", fig="p045-quyosh-soati"),
        ch("Quyosh soatining eng katta kamchiligi nima edi?",
           ["bulutli havoda ishlamagan", "juda og‘ir bo‘lgan", "vaqtni umuman ko‘rsatmagan",
            "uni faqat podsholar ishlatgan"],
           ["Bulutli havoda bunday soatlar ishlamas edi, chunki ular quyosh nuri va soyaga asoslangan."],
           45, "Lekin bulutli havoda bunday soatlar ishlamas edi"),
    ],
)

# 7 ─ Sinonimlar
lesson(
    "Sinonimlar (ma’nodosh so‘zlar)",
    figures=[lugat],
    cards=[
        rule("Sinonim nima?",
             "**Sinonim (ma’nodosh)lar** bir umumiy ma’noni ifodalaydi. Bir nechta sinonim so‘z "
             "**sinonimlar qatorini** hosil qiladi. Masalan: osmon, fazo, samo, ko‘k.",
             51, "Sinonim (ma‘nodosh)lar bir umumiy ma‘noni ifodalaydi"),
        rule("Bosh so‘z",
             "Sinonimlar qatoridagi hammaga tushunarli va nutqda faol qo‘llanadigan so‘z **bosh so‘z** hisoblanadi.",
             51, "Sinonimlar qatoridagi hammaga tushunarli va nutqda faol qo‘llanadigan so‘z bosh so‘z hisoblanadi"),
        card("Sinonimlar qatorlari",
             "odam — kishi, inson, kimsa; aqlli — esli, miyali, kallali, oqil; vaqt — payt, zamon, fursat, mahal, "
             "chog‘, muddat, dam, lahza; soya — ko‘lanka; buyum — narsa, predmet; aniq — ochiq, yaqqol, ravshan, oydin.",
             52, "esli, payt, kishi, miyali, zamon, kallali, narsa, ochiq, fursat, oqil"),
        card("Fe’l sinonimlari",
             "daf qilmoq — yo‘qotmoq, haydamoq, quvmoq; tanovul qilmoq — iste’mol qilmoq, ovqatlanmoq, yemoq; "
             "eslamoq — xotirlamoq, yodga olmoq; nobud bo‘lmoq — halok bo‘lmoq, vafot etmoq; "
             "kashf qilmoq — yaratmoq, ixtiro qilmoq, bunyod etmoq.",
             56, "kashf qilmoq yaratmoq, ixtiro qilmoq, bunyod etmoq"),
        card("Lug‘at tuzamiz",
             "Lug‘atda so‘zlar alifbo tartibida, izohlari bilan beriladi. Masalan: Amma — otaning singlisi yoki opasi. "
             "Bobo — otaning yoki onaning otasi.",
             67, "Amma - otaning singlisi yoki opasi", fig="p069-lugat"),
    ],
    examples=[
        ex("Sinonim topamiz",
           "«odam» so‘ziga 3-ustundagi so‘zlardan sinonimlar toping.",
           ["Ma’nosi odamga yaqin so‘zlarni tanlaymiz.", "kishi, inson, kimsa — odamning ma’nodoshlari."],
           "kishi, inson, kimsa", 52, "odam kishi, inson, kimsa"),
    ],
    qs=[
        ch("Sinonimlar qanday so‘zlar?",
           ["bir umumiy ma’noni ifodalaydigan so‘zlar", "qarama-qarshi ma’noli so‘zlar",
            "bir xil yozilib, har xil ma’noli so‘zlar", "faqat fe’llar"],
           ["Sinonim (ma’nodosh)lar bir umumiy ma’noni ifodalaydi."],
           51, "Sinonim (ma‘nodosh)lar bir umumiy ma‘noni ifodalaydi"),
        ch("Sinonimlar qatoridagi bosh so‘z qanday so‘z?",
           ["hammaga tushunarli va nutqda faol qo‘llanadigan so‘z", "eng uzun so‘z",
            "qatorda oxirgi turgan so‘z", "eng kam ishlatiladigan so‘z"],
           ["Hammaga tushunarli va nutqda faol qo‘llanadigan so‘z bosh so‘z hisoblanadi."],
           51, "hammaga tushunarli va nutqda faol qo‘llanadigan so‘z bosh so‘z"),
        ch("«osmon, fazo, samo, ko‘k» qatorida bosh so‘z qaysi?",
           ["osmon", "samo", "fazo", "ko‘k"],
           ["Eng tushunarli va ko‘p qo‘llanadigan so‘z — osmon."],
           51, "Masalan: osmon, fazo, samo, ko‘k"),
        ch("«aqlli» so‘zining sinonimi qaysi?",
           ["oqil", "ochiq", "ko‘lanka", "predmet"],
           ["Aqlli — esli, miyali, kallali, oqil."],
           52, "esli, payt, kishi, miyali, zamon, kallali"),
        ch("Qaysi qatorda «vaqt» so‘zining sinonimlari berilgan?",
           ["payt, fursat, mahal", "narsa, predmet, buyum", "ochiq, yaqqol, ravshan", "kishi, inson, kimsa"],
           ["Vaqt — payt, zamon, fursat, mahal, chog‘, muddat, lahza."],
           52, "fursat, oqil, mahal, chog‘, inson, yaqqol, muddat, dam, lahza"),
        txt("«soya» so‘zining sinonimini yozing.",
            "ko‘lanka",
            ["Soyaning ma’nodoshi — ko‘lanka."],
            52, "ravshan, kimsa, ko‘lanka, oydin"),
        ch("«tanovul qilmoq» so‘zining sinonimlari qaysi qatorda?",
           ["iste’mol qilmoq, ovqatlanmoq, yemoq", "xotirlamoq, yodga olmoq",
            "yaratmoq, ixtiro qilmoq", "haydamoq, quvmoq"],
           ["Tanovul qilmoq — iste’mol qilmoq, ovqatlanmoq, yemoq."],
           56, "iste‘mol qilmoq, ovqatlanmoq, yemoq"),
        ch("«kashf qilmoq» so‘zining sinonimlari qaysi qatorda?",
           ["yaratmoq, ixtiro qilmoq, bunyod etmoq", "yo‘qotmoq, haydamoq, quvmoq",
            "halok bo‘lmoq, vafot etmoq", "iste’mol qilmoq, yemoq"],
           ["Kashf qilmoq — yaratmoq, ixtiro qilmoq, bunyod etmoq."],
           56, "yaratmoq, ixtiro qilmoq, bunyod etmoq"),
        txt("Sinonimlar qatori uchun bosh so‘zni yozing: … — qutlamoq, muborakbod etmoq.",
            "tabriklamoq",
            ["Qutlamoq va muborakbod etmoq — tabriklamoqning ma’nodoshlari; eng faol so‘z tabriklamoq."],
            79, "qutlamoq, muborakbod etmoq", variant=True),
        txt("Sinonimlar qatori uchun bosh so‘zni yozing: … — hozirlamoq, taxt qilmoq, shaylamoq.",
            "tayyorlamoq",
            ["Hozirlamoq, taxt qilmoq, shaylamoq — tayyorlamoqning ma’nodoshlari."],
            79, "hozirlamoq, taxt qilmoq, shaylamoq", variant=True),
    ],
)

# 8 ─ Bo‘lishli va bo‘lishsiz fe’llar
lesson(
    "Bo‘lishli va bo‘lishsiz fe’llar",
    cards=[
        rule("Ikki tur",
             "Fe’llar **bo‘lishli** va **bo‘lishsiz** turlarga bo‘linadi. Bo‘lishli fe’llar harakat yoki holatning "
             "bajarilishini bildiradi. Masalan: ko‘rmoq, ko‘rdi, ko‘radi.",
             60, "Bo‘lishli fe‘llar harakat yoki holatning bajarilishini bildiradi"),
        rule("Bo‘lishsiz fe’l",
             "**Bo‘lishsiz** fe’llar harakat yoki holatning bajarilmasligini bildiradi. Masalan: ko‘rmadi, ko‘rmaydi.",
             60, "Bo‘lishsiz fe‘llar esa harakat yoki holatning"),
        card("Bo‘lishsiz shakllar",
             "Bitta fe’lning bo‘lishsiz shakli turlicha bo‘lishi mumkin: ko‘rmoq — ko‘rmagan, ko‘rgan emas, "
             "ko‘rgani yo‘q. Ko‘pincha -ma qo‘shimchasi qo‘shiladi: o‘ynamoq — o‘ynamaslik, "
             "ixtiro qilingan — ixtiro qilinmagan.",
             [78, 61], ["ko‘rmoq: ko‘rmagan, ko‘rgan emas, ko‘rgani yo‘q",
                        "o‘ynamaslik, ixtiro qilingan - ixtiro qilinmagan"]),
        card("Matndan misol",
             "Robotlar haqidagi matnda: «Ular tezroq ishlaydi, ko‘proq narsa biladi va hech qachon dam olmaydi.» "
             "Ishlaydi, biladi — bo‘lishli, olmaydi — bo‘lishsiz fe’l.",
             60, "Ular tezroq ishlaydi, ko‘proq narsa biladi va hech qachon dam olmaydi"),
    ],
    examples=[
        ex("Bo‘lishsizga aylantiramiz",
           "«ixtiro qilingan» fe’lini bo‘lishsiz shaklga keltiring.",
           ["Fe’l o‘zagidan keyin -ma qo‘shimchasini qo‘shamiz.", "qilin + ma + gan → qilinmagan."],
           "ixtiro qilinmagan", 61, "ixtiro qilingan - ixtiro qilinmagan"),
    ],
    qs=[
        ch("Bo‘lishsiz fe’llar nimani bildiradi?",
           ["harakat yoki holatning bajarilmasligini", "harakatning bajarilishini",
            "narsaning belgisini", "narsaning sonini"],
           ["Bo‘lishsiz fe’llar harakat yoki holatning bajarilmasligini bildiradi."],
           60, "Bo‘lishsiz fe‘llar esa harakat yoki holatning"),
        ch("Qaysi fe’l bo‘lishsiz?",
           ["ko‘rmadi", "ko‘rdi", "ko‘radi", "ko‘rmoq"],
           ["Ko‘rmadi — harakat bajarilmagan: bo‘lishsiz fe’l."],
           60, "Masalan: ko‘rmadi, ko‘rmaydi"),
        ch("Qaysi gapda harakatning bajarilmagani ifodalangan?",
           ["Ipakday mayin, buloq suviday tiniq xayollaringizga hech kim xalal bermaydi.",
            "So‘z doriga o‘xshaydi – ortiqchasi zarar keltiradi.",
            "Yuristlarga avtomatlashtirilgan yordamchilar ko‘proq asqatadi."],
           ["«xalal bermaydi» — bo‘lishsiz fe’l, harakat bajarilmaydi."],
           59, "xayollaringizga hech kim xalal bermaydi"),
        ch("«Ular hech qachon dam olmaydi» gapidagi bo‘lishsiz fe’l qaysi?",
           ["olmaydi", "ular", "hech qachon", "dam"],
           ["Olmaydi — -ma qo‘shimchali bo‘lishsiz fe’l."],
           60, "hech qachon dam olmaydi"),
        ch("Qaysi qatorda «ko‘rmoq» fe’lining bo‘lishsiz shakllari berilgan?",
           ["ko‘rmagan, ko‘rgan emas, ko‘rgani yo‘q", "ko‘rdi, ko‘radi, ko‘rgan",
            "ko‘rib, ko‘rsa, ko‘rgach", "ko‘rmoq, ko‘rish, ko‘rgan"],
           ["Bo‘lishsiz shakllar: ko‘rmagan, ko‘rgan emas, ko‘rgani yo‘q."],
           78, "ko‘rmoq: ko‘rmagan, ko‘rgan emas, ko‘rgani yo‘q"),
        txt("«kashf etilgan edi» fe’lini bo‘lishsiz shaklga keltirib yozing.",
            "kashf etilmagan edi",
            ["-ma qo‘shimchasini qo‘shamiz: kashf etil + ma + gan edi → kashf etilmagan edi."],
            61, "tarjima qilmoqchi, sovib qolibdi", accept=["kashf etilgan emas edi"]),
        txt("«qizidi» fe’lini bo‘lishsiz shaklga keltirib yozing.",
            "qizimadi",
            ["-ma qo‘shimchasini qo‘shamiz: qizi + ma + di → qizimadi."],
            61, "kashf etilgan edi, qizidi, tasavvur qilish"),
        txt("«so‘zlab beribdi» fe’lini bo‘lishsiz shaklga keltirib yozing.",
            "so‘zlab bermabdi",
            ["-ma qo‘shimchasini qo‘shamiz: ber + ma + bdi → so‘zlab bermabdi."],
            61, "ko‘rib beramiz, so‘zlab beribdi, o‘rganmoq"),
        txt("«o‘rganmoq» fe’lini namunadagidek (o‘ynamoq — o‘ynamaslik) bo‘lishsiz shaklga keltiring.",
            "o‘rganmaslik",
            ["Namunada o‘ynamoq — o‘ynamaslik. Xuddi shunday: o‘rganmoq — o‘rganmaslik."],
            61, "o‘ynamaslik, ixtiro qilingan - ixtiro qilinmagan"),
    ],
)

# 9 ─ Sarlavha
lesson(
    "Matn sarlavhasi va uning yozilishi",
    figures=[qirov],
    cards=[
        rule("Sarlavha qanday yoziladi?",
             "Matn sarlavhasi satr o‘rtasida **bosh harf** bilan, **qo‘shtirnoqsiz** yoziladi. "
             "Sarlavhadan keyin **nuqta qo‘yilmaydi**.",
             66, "Matn sarlavhasi satr o‘rtasida bosh harf bilan, qo‘shtirnoqsiz yoziladi"),
        rule("Tinish belgili sarlavhalar",
             "Sarlavha so‘roq gap shaklida bo‘lsa, so‘roq belgisi qo‘yiladi: Radioteleskop nima? "
             "His-hayajon ifodalansa, undov belgisi qo‘yiladi: Bor bo‘lsin yorug‘lik! "
             "Mazmunan tugallanmagan gap shaklida bo‘lsa, ko‘p nuqta qo‘yiladi: Vaqtni tejay desangiz…",
             68, "Sarlavha so‘roq gap shaklida bo‘lsa, quyidagicha yoziladi"),
        card("Mavzudan sarlavhaga",
             "Mavzu sarlavhaga aylantirilganda qisqaradi: «Mening eng yaxshi ko‘rgan fanim» — Sevimli fanim; "
             "«O‘tmishdagi buyuk geografik kashfiyotlarning fan taraqqiyotidagi o‘rni haqida» — "
             "Buyuk geografik kashfiyotlar.",
             66, "kabi mavzular quyidagicha sarlavhaga aylantiriladi"),
        card("Gap turidagi sarlavhalar",
             "Darak: Tomas Edison — qat’iyatli kashfiyotchi. So‘roq: Tabiiy fanlar nimani o‘rganadi? "
             "Buyruq: Olovdan saqlaning! Istak: Qani edi ixtirochi bo‘lsam…",
             67, "Tabiiy fanlar nimani o‘rganadi? Buyruq gap Olovdan saqlaning!"),
        card("So‘roq shaklidagi sarlavha",
             "Deraza oynasidagi qirov naqshlari haqidagi matn sarlavhasi so‘roq gap shaklida: "
             "Nima uchun qishda deraza oynalarida naqshlar paydo bo‘ladi? Bunday sarlavha o‘quvchini "
             "javob izlashga undaydi.",
             62, "Nima uchun qishda deraza oynalarida naqshlar paydo bo‘ladi?", fig="p062-qirov"),
    ],
    examples=[
        ex("Mavzuni sarlavhaga aylantiramiz",
           "«Til o‘rgatuvchi robot ixtiro qilmoqchiman» mavzusini sarlavhaga aylantiring.",
           ["Asosiy narsani ajratamiz: robot, u til o‘rgatadi.", "Ortiqcha so‘zlarni tushiramiz, nuqta qo‘ymaymiz."],
           "Til o‘rgatuvchi robot", 66, "Til o‘rgatuvchi robot ixtiro qilmoqchiman Til o‘rgatuvchi robot"),
    ],
    qs=[
        ch("Matn sarlavhasi qanday yoziladi?",
           ["satr o‘rtasida, bosh harf bilan, qo‘shtirnoqsiz", "satr boshida, qo‘shtirnoq ichida",
            "kichik harf bilan, oxirida nuqta bilan", "satr oxirida, katta harflar bilan"],
           ["Sarlavha satr o‘rtasida bosh harf bilan, qo‘shtirnoqsiz yoziladi."],
           66, "Matn sarlavhasi satr o‘rtasida bosh harf bilan"),
        ch("Oddiy darak shaklidagi sarlavhadan keyin qaysi belgi qo‘yiladi?",
           ["hech qanday belgi qo‘yilmaydi", "nuqta", "vergul", "ikki nuqta"],
           ["Sarlavhadan keyin nuqta qo‘yilmaydi."],
           66, "Sarlavhadan keyin nuqta qo‘yilmaydi"),
        ch("Tanlov nomi sahna devoriga qanday yozilishi kerak?",
           ["Ixtirochi bolalar – maktabimiz faxri", "“Ixtirochi bolalar – maktabimiz faxri”",
            "Mavzu: “Ixtirochi bolalar – maktabimiz faxri”"],
           ["Sarlavha qo‘shtirnoqsiz yoziladi va oldiga «Mavzu» so‘zi qo‘shilmaydi."],
           67, "Tanlov nomi qanday yozilishi lozim"),
        ch("«Qor ko‘chishiga nima sabab bo‘ladi» sarlavhasi oxiriga qaysi belgi qo‘yiladi?",
           ["so‘roq belgisi", "nuqta", "undov belgisi", "hech qanday belgi"],
           ["Sarlavha so‘roq gap shaklida — so‘roq belgisi qo‘yiladi."],
           68, "Qor ko‘chishiga nima sabab bo‘ladi"),
        ch("«Xayr, maktabim» sarlavhasi oxiriga qaysi belgi qo‘yiladi?",
           ["undov belgisi", "so‘roq belgisi", "nuqta", "vergul"],
           ["Sarlavhada his-hayajon ifodalangan — undov belgisi qo‘yiladi."],
           68, "Xayr, maktabim"),
        ch("«Sog‘lom bo‘lay desangiz» sarlavhasi oxiriga qaysi belgi qo‘yiladi?",
           ["ko‘p nuqta", "nuqta", "so‘roq belgisi", "hech qanday belgi"],
           ["Gap mazmunan tugallanmagan — ko‘p nuqta qo‘yiladi: Sog‘lom bo‘lay desangiz…"],
           68, "Sog‘lom bo‘lay desangiz"),
        ch("«O‘zbek kimyogarlarining ixtirosi» sarlavhasidan keyin qaysi belgi qo‘yiladi?",
           ["hech qanday belgi qo‘yilmaydi", "nuqta", "undov belgisi", "ko‘p nuqta"],
           ["Bu oddiy darak shaklidagi sarlavha — undan keyin nuqta qo‘yilmaydi."],
           68, "O‘zbek kimyogarlarining ixtirosi"),
        txt("Mavzuni sarlavhaga aylantirib yozing: «Mening orzularim haqida»",
            "Mening orzularim",
            ["«haqida» so‘zini tushiramiz: Mening orzularim."],
            66, "Mening orzularim haqida", accept=["Orzularim"]),
        ch("Rasmdagi hodisa haqidagi matn sarlavhasi qaysi gap shaklida yozilgan?",
           ["so‘roq gap shaklida", "buyruq gap shaklida", "istak gap shaklida",
            "tugallanmagan gap shaklida"],
           ["Sarlavha: «Nima uchun qishda deraza oynalarida naqshlar paydo bo‘ladi?» — so‘roq gap."],
           62, "Nima uchun qishda deraza oynalarida naqshlar paydo bo‘ladi?", fig="p062-qirov"),
    ],
)

# 10 ─ Buyruq gap
lesson(
    "Buyruq gap",
    figures=[yer, kerak, uy1, uy2],
    cards=[
        rule("Buyruq gap",
             "**Buyruq gaplar** biror ishni bajarish yoki bajarmaslikka da’vat etadi. Masalan: She’rni yod oling.",
             71, "Buyruq gaplar biror ishni bajarish yoki bajarmaslikka"),
        rule("Buyruq gapning ma’nolari",
             "Buyruq gaplar buyurishdan boshqa ma’nolarni ham bildira oladi: Har kuni ertalab jismoniy tarbiya "
             "bilan shug‘ullaning. (maslahat, tavsiya) Kitobingni berib tur. (iltimos) Elektr hisoblagichga "
             "tegmang! (ogohlantirish) Niyatlaringga yet! (tilak)",
             71, "Buyruq gaplar buyurishdan boshqa ma‘nolarni ham bildira oladi"),
        rule("Tinish belgisi",
             "Buyruq gaplar oxiriga **nuqta**, ba’zan **undov belgisi** qo‘yiladi.",
             71, "Buyruq gaplar oxiriga nuqta, ba‘zan undov belgisi qo‘yiladi"),
        card("Otaning uch tavsiyasi",
             "«Uch og‘a-ini botirlar» ertagida ota o‘g‘illariga aytadi: To‘g‘ri bo‘ling. Maqtanchoq bo‘lmang. "
             "Dangasalik qilmang. Bu gaplar — maslahat ma’nosidagi buyruq gaplar.",
             70, "To‘g‘ri bo‘ling - bexavotir bo‘lasiz. Maqtanchoq bo‘lmang"),
        card("Ish tartibini yozamiz",
             "Biror narsa yasash tartibi buyruq gaplar bilan yoziladi: Qizil, sariq, jigarrang plastilin, plastmassa "
             "pichoq va turli hajmdagi 2 ta piyola tayyorlang. Katta piyola yordamida Yer po‘stini yasang…",
             72, "Qizil, sariq, jigarrang plastilin, plastmassa pichoq va turli hajmdagi 2 ta piyola",
             figs=["p072-yer-qatlamlari", "p072-kerakli-narsalar"]),
        card("«Aqlli» uy qoidalari",
             "«Aqlli» uyda chiroqlar, harorat va namlik avtomatik boshqariladi. Undan foydalanish qoidalarini ham "
             "buyruq gaplar bilan yozish qulay.",
             74, "“Aqlli” uyda resurslarni tejash imkoniyati bor", figs=["p073-aqlli-uy", "p074-aqlli-uy"]),
    ],
    examples=[
        ex("Qoidani buyruq gapga aylantiramiz",
           "«Kompyuterni sozlash ishlarini o‘zbilarmonlik bilan olib bormaslik.» qoidasini buyruq gap shaklida yozing.",
           ["«bormaslik» o‘rniga buyruq shaklini qo‘yamiz: bormang.", "Gap oxiriga nuqta qo‘yamiz."],
           "Kompyuterni sozlash ishlarini o‘zbilarmonlik bilan olib bormang.",
           71, "Kompyuterni sozlash ishlarini o‘zbilarmonlik bilan olib bormaslik"),
    ],
    qs=[
        ch("Buyruq gaplar nimaga da’vat etadi?",
           ["biror ishni bajarish yoki bajarmaslikka", "faqat savolga javob berishga",
            "faqat xabar berishga", "orzu qilishga"],
           ["Buyruq gaplar biror ishni bajarish yoki bajarmaslikka da’vat etadi."],
           71, "Buyruq gaplar biror ishni bajarish yoki bajarmaslikka"),
        ch("«Kitobingni berib tur.» gapi qanday ma’noni bildiradi?",
           ["iltimos", "ogohlantirish", "tilak", "maslahat"],
           ["Kitobingni berib tur — iltimos ma’nosidagi buyruq gap."],
           71, "Kitobingni berib tur. (iltimos)"),
        ch("«Elektr hisoblagichga tegmang!» gapi qanday ma’noni bildiradi?",
           ["ogohlantirish", "iltimos", "tilak", "xabar"],
           ["Bu gap xavf haqida ogohlantiradi."],
           71, "Elektr hisoblagichga tegmang! (ogohlantirish)"),
        ch("«Har kuni ertalab jismoniy tarbiya bilan shug‘ullaning.» gapi qanday ma’noni bildiradi?",
           ["maslahat, tavsiya", "ogohlantirish", "iltimos", "so‘roq"],
           ["Bu gap foydali ishni maslahat beradi."],
           71, "Har kuni ertalab jismoniy tarbiya bilan shug‘ullaning"),
        ch("Buyruq gaplar oxiriga qanday belgi qo‘yiladi?",
           ["nuqta, ba’zan undov belgisi", "faqat so‘roq belgisi", "faqat ko‘p nuqta", "vergul"],
           ["Buyruq gaplar oxiriga nuqta, ba’zan undov belgisi qo‘yiladi."],
           71, "Buyruq gaplar oxiriga nuqta, ba‘zan undov belgisi"),
        ch("Qaysi maqol buyruq gap shaklida?",
           ["O‘ynab gapirsang ham, o‘ylab gapir!", "Hunarli kishi xor bo‘lmas.",
            "Birovga choh qazigan o‘zi yiqilar.", "Qalovini topsang, qor yonar."],
           ["«o‘ylab gapir!» — biror ishni bajarishga da’vat: buyruq gap."],
           71, "Birovga choh qazigan o‘zi yiqilar. Hunarli kishi xor bo‘lmas"),
        txt("Qoidani buyruq gap shaklida yozing: «Kompyuter yoqilgan holatda sim va tok ulagichlarga tegmaslik.»",
            "Kompyuter yoqilgan holatda sim va tok ulagichlarga tegmang.",
            ["«tegmaslik» o‘rniga buyruq shaklini qo‘yamiz: tegmang."],
            71, "Kompyuter yoqilgan holatda sim va tok ulagichlarga tegmaslik",
            accept=["Kompyuter yoqilgan holatda sim va tok ulagichlarga tegma",
                    "Kompyuter yoqilgan holatda sim va tok ulagichlarga tegmanglar"]),
        txt("Qoidani buyruq gap shaklida yozing: «Favqulodda vaziyatlarda tezda kattalarga xabar berish.»",
            "Favqulodda vaziyatlarda tezda kattalarga xabar bering.",
            ["«xabar berish» o‘rniga buyruq shaklini qo‘yamiz: xabar bering."],
            71, "Favqulodda vaziyatlarda tezda kattalarga xabar berish",
            accept=["Favqulodda vaziyatlarda tezda kattalarga xabar ber",
                    "Favqulodda vaziyatlarda tezda kattalarga xabar beringlar"]),
        ch("Yer maketini yasash tartibidagi qaysi gap buyruq gap?",
           ["Sariq plastilindan dumaloq yadro yasang.", "Yerning ichki qismi qatlamli tuzilishga ega.",
            "U Yer po‘sti, mantiya va yadrodan iborat.", "Qani edi o‘zim ham shunday maket yasasam…"],
           ["«yasang» — ishni bajarishga da’vat: buyruq gap."],
           72, "Keyingi bosqichda sariq rangli plastilindan dumaloq shakldagi yadro yasaladi",
           fig="p072-kerakli-narsalar", variant=True),
    ],
)

sys.exit(finish())
