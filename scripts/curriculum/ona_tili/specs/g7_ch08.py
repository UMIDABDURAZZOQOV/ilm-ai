"""Ona tili 7-sinf, 8-mavzu: Veterinar (PDF 73–84)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 8, "Veterinar", "grade7/g7-ch08-veterinar.json", first=14)

D = "ona-tili-7/"
veterinarlar = pic(D + "p073-veterinarlar.webp", 73, "17,436,545,725", raw=True)
tovuqlar = pic(D + "p074-veterinar.webp", 74, "52,41,559,362", raw=True)
maymun = pic(D + "p074-maymun.webp", 74, "111,364,507,652", raw=True)
hayvonlar = pic(D + "p076-veterinar-hayvonlar.webp", 76, "28,210,568,497", raw=True)
uy_hayvonlari = pic(D + "p077-uy-hayvonlari.webp", 77, "63,99,499,312", raw=True)
kuchukchalar = pic(D + "p079-kuchukchalar.webp", 79, "249,71,519,248", raw=True)
quyon = pic(D + "p080-quyon.webp", 80, "71,609,547,757", raw=True)
holatlar = pic(D + "p081-hayvonlar-holati.webp", 81, "43,401,519,706", raw=True)
jonivorlar = pic(D + "p082-jonivorlar.webp", 82, "71,340,547,659", raw=True)
toti = pic(D + "p083-toti.webp", 83, "285,223,501,381", raw=True)
uzum = pic(D + "p084-uzum.webp", 84, "71,176,305,464", raw=True)
afina = pic(D + "p084-afina-maktabi.webp", 84, "317,510,547,707", raw=True)

# 14 ─ Fe’lning o‘tgan zamon shakli
lesson(
    "Fe’lning o‘tgan zamon shakli",
    figures=[veterinarlar, tovuqlar, maymun, hayvonlar, uy_hayvonlari],
    cards=[
        rule("Fe’l zamonlari",
             "Fe’l ifodalagan harakat-holat uch zamondan biriga tegishli bo‘ladi: **o‘tgan zamon, hozirgi zamon, "
             "kelasi zamon**. Masalan: pisand qilmadi — pisand qilmayapti — pisand qilmoqchi emas.",
             78, "Bular: o‘tgan zamon, hozirgi zamon, kelasi zamon"),
        rule("O‘tgan zamon shakli",
             "O‘tgan zamon shakli harakat nutq so‘zlanayotgan paytdan **oldin** bajarilganini bildiradi. U **-di, "
             "-(i)b, -gan (-kan, -qan)** qo‘shimchalari va **edi** so‘zi yordamida hosil qilinadi. **-(i)b** dan so‘ng "
             "har doim shaxs-son qo‘shimchasi keladi: Manzura orzusiga yet**di**; ishtirok et**ibdi**; nima uchun "
             "kel**gan**?; til o‘rganmoqchi **edi**.",
             78, "Bu zamon shakli -di, -(i)b, -gan (-kan, -qan) qo‘shimchalari va edi so‘zi yordamida hosil qilinadi"),
        card("Veterinar — muhim kasb",
             "Xalq orasida veterinarni «mol doktori» deyishadi, lekin uning ishi kengroq: hayvon kasalliklarini "
             "davolash va oldini olish, emlash, mikrochiplash, jarrohlik, hayvonlarni parvarish qilish bo‘yicha "
             "maslahat berish. Mashhur yozuvchi Chingiz Aytmatovning asl kasbi ham veterinar bo‘lgan.",
             76, "Chingiz Aytmatovning asl kasbi veterinar bo‘lganini bilasizmi",
             figs=["p073-veterinarlar", "p074-veterinar", "p074-maymun", "p076-veterinar-hayvonlar"]),
        card("Veterinariya atamalari",
             "**epizootiya** — biror hududda hayvonlarning o‘ta xavfli va yuqumli kasalliklari tarqalishi; "
             "**biologik chiqindilar** — xavfli deb topilgan hayvon chiqindilari, hayvon jasadi; **ozuqabop "
             "qo‘shimchalar** — yemishda yetishmaydigan moddalar va vitaminlar manbai; **veterinar osoyishtalik** — "
             "epizootiya bo‘lmagan qulay sharoit.",
             75, "Biror hududda hayvonlarning o‘ta xavfli va yuqumli kasalliklari tarqalishi",
             fig="p077-uy-hayvonlari"),
        card("Kasal hayvon belgilari",
             "Kasallangan hayvon asosiy to‘dadan ajralib turadi, tebranib yuradi, qattiq hurkib tushadi; yo‘tal, "
             "burundan suyuqlik kelishi, ich ketishi, isitma ko‘tarilishi kuzatiladi. Bunday hayvonni veterinarga "
             "ko‘rsatish kerak.",
             83, "asosiy to‘dadan ajralib turish"),
    ],
    examples=[
        ex("O‘tgan zamon shaklini topamiz",
           "«Kechagi musobaqada bizdan faqat 2 kishi ishtirok etibdi.» Fe’l qaysi zamonda va qaysi qo‘shimcha bilan?",
           ["Harakat nutq paytidan oldin bo‘lgan.", "et + ib + di: -(i)b dan so‘ng shaxs-son qo‘shimchasi kelgan."],
           "o‘tgan zamon, -(i)b qo‘shimchasi", 78, "Kechagi musobaqada bizdan faqat 2 kishi ishtirok etibdi"),
        ex("Zamon bo‘yicha o‘zgartiramiz",
           "«pisand qilmadi» fe’lini hozirgi zamonga qo‘ying.",
           ["O‘tgan zamon: pisand qilmadi.", "Hozirgi zamon -yap- bilan: pisand qilmayapti."],
           "pisand qilmayapti", 77, "pisand qilmadi pisand qilmayapti pisand qilmoqchi emas"),
    ],
    qs=[
        ch("Fe’l ifodalagan harakat necha zamondan biriga tegishli bo‘ladi?",
           ["uch zamondan", "ikki zamondan", "to‘rt zamondan", "bitta zamonga"],
           ["O‘tgan, hozirgi va kelasi zamon."],
           78, "uch zamondan biriga tegishli bo‘lishi"),
        ch("O‘tgan zamon shakli nimani bildiradi?",
           ["harakat nutq paytidan oldin bajarilganini", "harakat hozir bajarilayotganini",
            "harakat keyin bajarilishini", "harakat bajarilmasligini"],
           ["O‘tgan zamon — nutq paytidan oldingi harakat."],
           78, "O‘tgan zamon shakli yordamida fe‘ldan anglashilgan harakat-holat"),
        ch("Qaysi qo‘shimcha o‘tgan zamon shaklini hosil qiladi?",
           ["-gan", "-yap", "-moqchi", "-ar"],
           ["-di, -(i)b, -gan (-kan, -qan) va edi so‘zi."],
           78, "Bu zamon shakli -di, -(i)b, -gan (-kan, -qan) qo‘shimchalari"),
        ch("Qaysi qo‘shimchadan so‘ng har doim shaxs-son qo‘shimchasi keladi?",
           ["-(i)b", "-di", "-gan", "-moqda"],
           ["-(i)b qo‘shimchasidan so‘ng har doim shaxs-son qo‘shimchasi keladi."],
           78, "-(i)b qo‘shimchasidan so‘ng har doim shaxs-son qo‘shimchasi keladi"),
        ch("«Bu beg‘amxo‘ja uch yil oldin ham til o‘rganmoqchi edi.» O‘tgan zamon qaysi vosita bilan ifodalangan?",
           ["edi so‘zi", "-gan qo‘shimchasi", "-di qo‘shimchasi", "-(i)b qo‘shimchasi"],
           ["o‘rganmoqchi + edi."],
           78, "Bu beg‘amxo‘ja uch yil oldin ham til o‘rganmoqchi edi"),
        txt("«pisand qilmadi» fe’lini hozirgi zamonga qo‘yib yozing.",
            "pisand qilmayapti", ["Hozirgi zamon: pisand qilmayapti."],
            77, "pisand qilmadi pisand qilmayapti"),
        ch("«epizootiya» atamasining ma’nosi qaysi?",
           ["hududda hayvonlarning xavfli yuqumli kasalliklari tarqalishi", "hayvon jasadi",
            "hayvonlar yemishidagi vitaminlar", "go‘sht va sut mahsulotlari"],
           ["Epizootiya — yuqumli kasallikning tarqalishi."],
           75, "Biror hududda hayvonlarning o‘ta xavfli va yuqumli kasalliklari tarqalishi"),
        ch("Veterinarning vazifasiga qaysi biri kiradi?",
           ["hayvonlarni emlash", "uy qurish", "kiyim tikish", "non yopish"],
           ["Davolash, oldini olish, emlash, mikrochiplash, jarrohlik."],
           76, "emlash, mikrochiplash, jarrohlik amaliyotini o‘tkazish"),
        ch("Qaysi mashhur yozuvchining asl kasbi veterinar bo‘lgan?",
           ["Chingiz Aytmatov", "Abdulla Qodiriy", "Paulo Koelo", "Erkin Vohidov"],
           ["Yozuvchi ilk asarlarini qishloqda veterinarlik qilib yurgan vaqtlari yozgan."],
           76, "Chingiz Aytmatovning asl kasbi veterinar bo‘lganini bilasizmi"),
        ch("Veterinarlikning ahamiyati ayniqsa qaysi sohada yuqori?",
           ["qishloq xo‘jaligida", "sportda", "savdoda", "san’atda"],
           ["Qishloq xo‘jaligi mahsulotlarining hajmi va sifati veterinarlarga bog‘liq."],
           76, "Ayniqsa, qishloq xo‘jaligida uning ahamiyati yuqori"),
    ],
)

# 15 ─ Taqlid fe’llar va iboralar
lesson(
    "Taqlid fe’llar va iboralar",
    figures=[kuchukchalar, quyon, holatlar, jonivorlar, toti, uzum, afina],
    cards=[
        rule("Taqlid so‘zlardan yasalgan fe’llar",
             "Taqlid so‘zlardan hosil bo‘lgan fe’llar ikki guruhga bo‘linadi: **tovushga taqlid** (akillamoq, "
             "miyovlamoq, vovullamoq, ma’ramoq, qurullamoq) va **holatga taqlid** (lapanglamoq, dikanglamoq).",
             83, "Holatga taqlidni bildiruvchi fe‘llar Tovushga taqlidni bildiruvchi fe‘llar", fig="p083-toti"),
        rule("«har» bilan kelgan olmoshlar",
             "«har» so‘zi bilan kelgan belgilash olmoshlari **ajratib** yoziladi: har bir inson, har kim, har kungi, "
             "har yerda, har qachon, har qancha, har narsa, har qaysi.",
             83, "har bir inson, har kim, har kungi, har yerda"),
        card("«Oqbo‘yin» qissasi",
             "Normurod Norqobilovning «Oqbo‘yin» qissasida kuchukcha Oqbo‘yin, uning inisi Oqto‘sh va bo‘ri "
             "Yoldor haqida hikoya qilinadi. Hayvon nomlari atoqli ot bo‘lgani uchun bosh harf bilan yoziladi. "
             "**sinchi** — hayvonning tashqi ko‘rinishiga qarab fe’lini aytib bera oladigan odam; **et** — go‘sht.",
             80, "hayvonlarning tashqi ko‘rinishi, o‘zini tutishiga qarab, fe‘lini aytib bera oladigan odam",
             figs=["p079-kuchukchalar", "p080-quyon"]),
        card("Iboralar",
             "**ko‘zdan kechirmoq** — sinchiklab ko‘rmoq; **chap bermoq** — ushlatmay qochib qolmoq; **ichi-tashi "
             "baravar yonmoq** — qattiq kuyinmoq. Hayvon nomlari bilan: **ilonning yog‘ini yalagan** — ayyor, "
             "mug‘ombir; **pashshadan fil yasamoq** — arzimas narsani bo‘rttirmoq; **qo‘y og‘zidan cho‘p olmagan** — "
             "juda yuvosh.",
             83, "Ilonning yog‘ini yalagan – ayyor, mug‘ombir",
             figs=["p081-hayvonlar-holati", "p082-jonivorlar"]),
        card("So‘z latofati",
             "«Uzum» so‘zi «uzmoq»dan olingan: ungan narsa — unum, jamiyat tuzilishi — tuzum, yutgan narsa — yutum. "
             "**Diyeta** aslida «taom» demakdir; Qadimgi Yunonistonda xalq majlisi a’zolarining ish haqi ham diyeta "
             "deyilgan (Erkin Vohidov).",
             84, "bu so‘zning uzmoqdan olingani xayolimga kelgan edi",
             figs=["p084-uzum", "p084-afina-maktabi"]),
    ],
    examples=[
        ex("Taqlid fe’lni guruhlaymiz",
           "«akillamoq» fe’li qaysi guruhga kiradi?",
           ["It chiqaradigan ovozni bildiradi.", "Demak, tovushga taqlid."],
           "tovushga taqlidni bildiruvchi fe’l", 83, "Tovushga taqlidni bildiruvchi fe‘llar g‘ingshimoq akillamoq"),
    ],
    qs=[
        ch("Taqlid so‘zlardan hosil bo‘lgan fe’llar qanday guruhlarga bo‘linadi?",
           ["tovushga taqlid va holatga taqlid", "sodda va qo‘shma", "o‘timli va o‘timsiz", "bo‘lishli va bo‘lishsiz"],
           ["Holatga va tovushga taqlidni bildiruvchi fe’llar."],
           83, "Holatga taqlidni bildiruvchi fe‘llar"),
        ch("«akillamoq» qaysi guruhga kiradi?",
           ["tovushga taqlid", "holatga taqlid", "qo‘shma fe’l", "juft fe’l"],
           ["Darslik jadvalida akillamoq tovushga taqlid ustunida."],
           83, "Tovushga taqlidni bildiruvchi fe‘llar g‘ingshimoq akillamoq"),
        ch("Qaysi fe’l holatga taqlidni bildiradi?",
           ["lapanglamoq", "miyovlamoq", "vovullamoq", "ma’ramoq"],
           ["lapanglamoq — yurish holatiga taqlid; qolganlari ovoz."],
           83, "lapanglamoq, dikanglamoq, dupurlamoq"),
        ch("«har» bilan kelgan olmoshlar qanday yoziladi?",
           ["ajratib: har kim, har qachon", "qo‘shib: harkim, harqachon", "chiziqcha bilan: har-kim",
            "bosh harf bilan"],
           ["har bir, har kim, har yerda — ajratib yoziladi."],
           83, "har bir inson, har kim, har kungi, har yerda"),
        ch("«Ilonning yog‘ini yalagan» iborasining ma’nosi qaysi?",
           ["ayyor, mug‘ombir", "juda yuvosh", "juda ozg‘in", "qo‘rqoq"],
           ["Namuna: ilonning yog‘ini yalagan — ayyor, mug‘ombir."],
           83, "Ilonning yog‘ini yalagan – ayyor, mug‘ombir"),
        ch("«Pashshadan fil yasamoq» iborasining ma’nosi qaysi?",
           ["arzimas narsani bo‘rttirib ko‘rsatmoq", "katta ish qilmoq", "hayvon boqmoq", "tez yugurmoq"],
           ["Kichik narsani juda katta qilib ko‘rsatish."],
           83, "Pashshadan fil yasamoq"),
        ch("Matnda «sinchi» deb kimga aytilgan?",
           ["hayvonning ko‘rinishiga qarab fe’lini aytib bera oladigan odamga", "ovchiga",
            "bo‘riga", "veterinarga"],
           ["Karim podachi — sinchi, itni farqlay biladi."],
           79, "Karim podachi – sinchi, itni farqlay biladi"),
        ch("«Etni dorilab yo‘lga tashladi.» «et» so‘zi bu yerda qanday ma’noda?",
           ["go‘sht", "odamning badani", "teri", "suyak"],
           ["Bo‘rini zaharlash uchun go‘shtni dorilagan."],
           79, "Etni dorilab yo‘lga tashladi"),
        ch("Erkin Vohidovning fikricha «uzum» so‘zi qaysi so‘zdan olingan?",
           ["uzmoq", "uzun", "uzoq", "o‘zum"],
           ["Ishkomdan uzib yeganimiz uzum bo‘ladi-da."],
           84, "bu so‘zning uzmoqdan olingani"),
        ch("«Diyeta» so‘zi aslida qanday ma’noni bildiradi?",
           ["taom", "parhez", "ochlik", "dori"],
           ["Diyetani parhez o‘rnida ishlatamiz, lekin aslida «taom» demakdir."],
           84, "Diyetani biz parhez o‘rnida ishlatamiz"),
    ],
)

sys.exit(finish())
