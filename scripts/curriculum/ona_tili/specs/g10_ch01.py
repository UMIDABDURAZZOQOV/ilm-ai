"""Ona tili 10-sinf, I bob: Muhabbat o‘zi nima? (PDF 6–22).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 1, "Muhabbat o‘zi nima?", "grade10/g10-ch01-muhabbat.json", first=1)

# 1 ─ Matn turlari va nutq uslublari
lesson(
    "Matn turlari va nutq uslublari",
    cards=[
        rule("Matn turlari",
             "Matn — mazmun va shakl jihatidan yaxlit birlik. **Ifoda shakliga** ko‘ra: yozma, og‘zaki; "
             "**ko‘rinishiga** ko‘ra: monologik, dialogik; **hajmiga** ko‘ra: mikromatn, makromatn; **maqsadiga** "
             "ko‘ra: hikoya, tasviriy, muhokama matn.",
             8, "Matn ifoda shakliga ko‘ra yozma va og‘zaki"),
        rule("Nutq uslublari",
             "Tilda **so‘zlashuv, publitsistik, ilmiy, rasmiy, badiiy** uslublar farqlanadi. Birliklar: "
             "**so‘zlashuv** (*anaqa*), **kitobiy** (*o‘shal*), **betaraf** (*bu, o‘sha*).",
             8, "Tilda so‘zlashuv, publitsistik, ilmiy, rasmiy va badiiy uslublar farqlanadi"),
        rule("Rasmiy uslub",
             "**Ariza, rezyume, tilxat, dalolatnoma**, qonun, qaror, nizom rasmiy uslubda yoziladi. Har bir hujjatning "
             "o‘z **qolipi** va maxsus so‘zlari bor.",
             11, "Ariza, rezyume, tilxat, dalolatnoma kabilar"),
        rule("Ilmiy uslub",
             "Ilm-fanga doir fikr bayoni: **terminlar**, ta’rif-qoidalar, murakkab jumlalar; **bo‘yoqdor birlik, ibora, "
             "maqol ishlatilmaydi**. Keng ommaga **ilmiy-ommabop** shaklda: terminlar izohlanadi, ba’zan ko‘chma "
             "ma’no ham qo‘llanadi.",
             14, "Ilmiy uslub ilm-fanga doir fikrlarni bayon etishga mo‘ljallangan"),
        rule("Badiiy uslub",
             "Tilning **bor imkoniyatini** ko‘rsatadigan uslub: ko‘chma ma’no, bo‘yoqdor birlik, inversiya, "
             "**tavtologiya** (ortiqcha takror), ritorik so‘roq, eskirgan va yangi so‘zlar.",
             15, "Badiiy uslub tilning bor imkoniyatini namoyish qila oladigan uslubdir"),
    ],
    examples=[
        ex("Birlik turi",
           "«anaqa», «o‘shal», «bu» so‘zlari qaysi birliklarga kiradi?",
           ["anaqa — so‘zlashuvga xos.", "o‘shal — kitobiy.", "bu — betaraf, har uslubda."],
           "so‘zlashuv, kitobiy, betaraf", 8, "so‘zlashuv (anaqa), kitobiy (o‘shal) va betaraf (bu, o‘sha)"),
        ex("Rezyume qaysi uslubda?",
           "Ma’lumotnoma (rezyume, CV) qaysi uslubda yoziladi?",
           ["Rezyume — rasmiy hujjat.", "U qat’iy qolip asosida to‘ldiriladi."],
           "rasmiy uslub", 11, "Har bir hujjat matni o‘ziga xos qolipi va maxsus so‘zlariga ega"),
    ],
    qs=[
        ch("Ko‘rinishiga ko‘ra matn qanday turlarga bo‘linadi?",
           ["monologik va dialogik", "yozma va og‘zaki", "mikromatn va makromatn", "hikoya va tasviriy"],
           ["Monologik va dialogik."],
           8, "ko‘rinishiga ko‘ra monologik va dialogik"),
        ch("Hajmiga ko‘ra matn qanday turlarga bo‘linadi?",
           ["mikromatn va makromatn", "monologik va dialogik", "yozma va og‘zaki", "ilmiy va badiiy"],
           ["Mikromatn va makromatn."],
           8, "hajmiga ko‘ra mikromatn va makromatn"),
        ch("Qaysi qatorda nutq uslublari to‘g‘ri sanalgan?",
           ["so‘zlashuv, publitsistik, ilmiy, rasmiy, badiiy", "hikoya, tasviriy, muhokama",
            "yozma, og‘zaki", "monologik, dialogik"],
           ["Besh uslub."],
           8, "Tilda so‘zlashuv, publitsistik, ilmiy, rasmiy va badiiy uslublar farqlanadi"),
        ch("«Anaqa» qanday birlik?",
           ["so‘zlashuvga xos", "kitobiy", "betaraf", "ilmiy termin"],
           ["So‘zlashuvga xos."],
           8, "so‘zlashuv (anaqa), kitobiy (o‘shal)"),
        ch("«O‘shal» qanday birlik?",
           ["kitobiy", "so‘zlashuvga xos", "betaraf", "sheva so‘zi"],
           ["Kitobiy."],
           8, "kitobiy (o‘shal) va betaraf (bu, o‘sha)"),
        ch("Ariza, rezyume, tilxat qaysi uslubda yoziladi?",
           ["rasmiy", "badiiy", "so‘zlashuv", "publitsistik"],
           ["Rasmiy uslubda."],
           11, "Ariza, rezyume, tilxat, dalolatnoma kabilar"),
        ch("Ilmiy uslubda nimalardan foydalanilmaydi?",
           ["bo‘yoqdor birlik, ibora va maqollardan", "terminlardan", "ta’rif-qoidalardan", "kirish so‘zlardan"],
           ["Bo‘yoqdor birlik, ibora, maqol ishlatilmaydi."],
           14, "bo‘yoqdor birliklar, ibora va maqollardan foydalanilmaydi"),
        ch("Ilmiy ma’lumot keng ommaga qaysi shaklda yetkaziladi?",
           ["ilmiy-ommabop", "sof ilmiy", "rasmiy", "dialogik"],
           ["Ilmiy-ommabop shaklda."],
           14, "keng ommaga ilmiy-ommabop shaklda yetkaziladi"),
        ch("Tilning bor imkoniyatini namoyish qiladigan uslub qaysi?",
           ["badiiy", "ilmiy", "rasmiy", "so‘zlashuv"],
           ["Badiiy uslub."],
           15, "Badiiy uslub tilning bor imkoniyatini namoyish qila oladigan uslubdir"),
        ch("Tavtologiya nima?",
           ["ortiqcha takror", "zid ma’noli so‘z", "eskirgan so‘z", "ilmiy termin"],
           ["Ortiqcha takror."],
           15, "tavtologiya(ortiqcha takrorlar)"),
    ],
)

# 2 ─ Sevgi, muhabbat, ishq; argumentli esse; antonimlar
lesson(
    "Muhabbat so‘zlari, argumentli esse va antonimlar",
    cards=[
        card("Sevgi va muhabbat",
             "**Sevgi** — turkiy, **muhabbat** — arabcha so‘z. Pirimqul Qodirov fikricha, sevgi **bir qalbda** bo‘ladi, "
             "muhabbat esa **ikki qalb o‘rtasida** — ikki tomonlama munosabat.",
             6, "sevgi bir qalbda bo‘lsa, muhabbat ikki qalb o‘rtasida"),
        card("Ishq",
             "**Ishq** so‘zi «chirmovuq o‘t» ma’nosidan olingan: chirmovuq daraxtni chirmab quritgani kabi, ishq odamning "
             "o‘y-xayolini «chirmab» oladi. Majnun timsoli — ishq sevgidan yuqori daraja.",
             7, "Chirmovuq daraxtga chirmashib unga ziyon yetkazadi"),
        rule("Argumentli esse",
             "Muallif biror masalada o‘z **nuqtayi nazarini fakt va dalillar** bilan himoya qiladi: avval **har ikki "
             "tomon** uchun faktlar, yakunda **kuchli dalillar** bilan o‘z pozitsiyasi.",
             19, "Bunday esseda muallif biror masalada o‘z nuqtayi nazarini fakt va dalillar bilan"),
        rule("Antonimlar uslubiyati",
             "**Antonimlar** — zid ma’noli birliklar. Ular fikrni **tushunarliroq** va **ta’sirliroq** qiladi: "
             "«Yaxshidan bog‘ qoladi, yomondan — dog‘».",
             22, "Antonimlar, ya‘ni o‘zaro zid ma‘noli birliklardan"),
        card("Til sandig‘i",
             "**Almisoqdan / Daqyonusdan qolgan** — juda eski. **Taqim** — tizzaning orqa chuqurchasi. **Qitmir** — "
             "aslida xurmo danagi pardasi. **Kundosh** — «kunilamoq» (qizg‘anmoq) bilan bog‘liq.",
             12, "juda qadim zamon nazarda tutilgan"),
    ],
    examples=[
        ex("Antonim ta’siri",
           "«Yaxshidan bog‘ qoladi, yomondan — dog‘» maqolida ikkinchi qism nima beradi?",
           ["Birinchi qism fikrni aytadi.", "Zid ma’noli «yomon — dog‘» ta’sirchanlikni oshiradi."],
           "ta’sirchanlik", 22, "Yaxshidan bog‘ qoladi, yomondan"),
        ex("Esse xulosasi",
           "Namuna essening oxirgi gapi nima vazifani bajaradi?",
           ["Ikki tomon faktlari keltirilgan.", "Oxirida muallif o‘z pozitsiyasini aytadi: oliy ta’limda o‘qish kerak."],
           "pozitsiya — xulosa", 18, "men maktabni bitirib oliy ta‘limda o‘qish kerak deb hisoblayman"),
    ],
    qs=[
        ch("Pirimqul Qodirov fikricha, muhabbat sevgidan nimasi bilan farqlanadi?",
           ["ikki qalb o‘rtasida bo‘ladi", "faqat kitobiy so‘z", "faqat ota-onaga qaratiladi", "farqi yo‘q"],
           ["Ikki tomonlama munosabat."],
           6, "sevgi bir qalbda bo‘lsa, muhabbat ikki qalb o‘rtasida"),
        ch("«Sevgi» so‘zi kelib chiqishiga ko‘ra qanday?",
           ["turkiy (o‘zbekcha)", "arabcha", "forscha", "ruscha"],
           ["Turkiy so‘z."],
           6, "so‘zi o‘zbekcha (turkiy) bo‘lsa"),
        ch("«Ishq» so‘zi qaysi ma’nodan olingan?",
           ["chirmovuq o‘t", "xum", "don", "yurak"],
           ["«Chirmovuq o‘t»."],
           7, "Chirmovuq daraxtga chirmashib unga ziyon yetkazadi"),
        ch("Tizzaning orqa tomonidagi chuqurcha qanday ataladi?",
           ["taqim", "tirsak", "to‘piq", "kift"],
           ["Taqim."],
           9, "Tizzaning orqa tomonidagi chuqurcha taqim deyiladi"),
        ch("«Almisoqdan qolgan» iborasi qanday ma’noni bildiradi?",
           ["juda eski", "juda yangi", "juda qimmat", "juda kichik"],
           ["Juda qadim zamondan."],
           12, "juda qadim zamon nazarda tutilgan"),
        ch("«Qitmir» so‘zi aslida nimani anglatadi?",
           ["xurmo danagini qoplab turuvchi parda", "ayyor tulki", "eski tanga", "chirmovuq"],
           ["Xurmo danagi pardasi."],
           19, "xurmo danagini qoplab turuvchi yupqa pardani anglatadi"),
        ch("«Kundosh» so‘zi qaysi fe’l bilan aloqador?",
           ["kunilamoq (qizg‘anmoq)", "kun bo‘lmoq", "kunduz", "kun chiqmoq"],
           ["«Bola ukasini kunilayapti» — qizg‘anyapti."],
           15, "Bola ukasini kunilayapti"),
        ch("Argumentli esseda muallif nima qiladi?",
           ["o‘z nuqtayi nazarini fakt va dalillar bilan himoya qiladi", "faqat voqeani hikoya qiladi",
            "faqat manzarani tasvirlaydi", "rasmiy hujjat to‘ldiradi"],
           ["Fakt va dalillar bilan."],
           19, "Bunday esseda muallif biror masalada o‘z nuqtayi nazarini fakt va dalillar bilan"),
        ch("Argumentli esseda avval nima keltiriladi?",
           ["har ikki tomon uchun faktlar", "faqat xulosa", "faqat sarlavha", "faqat iqtibos"],
           ["Avval ikki tomon faktlari, so‘ng pozitsiya."],
           19, "Avval har ikki tomon uchun faktlar keltiradi"),
        ch("Antonimlar nutqda nimaga xizmat qiladi?",
           ["fikrni tushunarliroq va ta’sirliroq qilishga", "matnni qisqartirishga", "rasmiylikka",
            "imloni to‘g‘rilashga"],
           ["Tushunarlilik va ta’sirchanlik."],
           22, "fikrni tushunarliroq berish, ta‘sirchanlikni oshirish"),
    ],
)

sys.exit(finish())
