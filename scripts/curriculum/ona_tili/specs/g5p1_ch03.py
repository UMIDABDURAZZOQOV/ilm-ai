"""Ona tili 5-sinf, 1-qism, 3-bob: Til va dil (PDF 82–110)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 3, "Til va dil", "grade5/g5p1-ch03-til.json", first=11)

D = "ona-tili-5-p1/"
samolyot = pic(D + "p082-samolyot.webp", 82, "300,122,414,262", raw=True)
zanjir = pic(D + "p083-harflar-zanjiri.webp", 83, "40,440,410,528", raw=True)
husnixat = pic(D + "p084-husnixat.webp", 84, "1")
rasmlar = pic(D + "p086-rasmli-hikoya.webp", 86, "1")
sxema = pic(D + "p088-sxema.webp", 88, "37,234,387,346", raw=True)
imlo = pic(D + "p092-imlo.webp", 92, "34,222,362,340", raw=True)
zid1 = pic(D + "p094-zid-sozlar.webp", 94, "1")
zid2 = pic(D + "p094-antonimlar.webp", 94, "60,302,370,584", raw=True)
maymun = pic(D + "p096-maymunlar.webp", 96, "1")
bulut = pic(D + "p098-sozlar-bulutchasi.webp", 98, "236,66,396,156", raw=True)
vositalar = pic(D + "p104-soroq-vositalari.webp", 104, "34,206,398,278", raw=True)
boshqotirma = pic(D + "p107-boshqotirma.webp", 107, "198,343,408,470", raw=True)
qiyofalar = pic(D + "p110-qiyofalar.webp", 110, "1")

# 11 ─ Yonma-yon kelgan unlilar
lesson(
    "Yonma-yon kelgan unlilar",
    figures=[zanjir, husnixat, rasmlar, imlo, boshqotirma],
    cards=[
        rule("Unlilar yonma-yon kelsa",
             "Ayrim so‘zlarda unlilar **yonma-yon** keladi. Ularning talaffuzi va imlosi farqlanishi mumkin. "
             "Imloda: muomala, muallim, doimo, media, badiiy. Talaffuzda: momila, mallim, doyimo, mediya, badiy.",
             88, "Ayrim so‘zlarda unlilar yonma-yon keladi. Ularning talaffuzi va imlosi farqlanishi mumkin"),
        card("Talaffuz qilib ko‘ring",
             "kauchuk, shoira, oila, maosh, duo, muammo — bu so‘zlarda ikki unli yonma-yon keladi. "
             "Aytilishi boshqacha eshitilsa ham, ikkala unli yoziladi.",
             87, "Berilgan so‘ztarni talaffuz qilib ko‘ring. Ularning aytilishi va yozilishida qanday farq bor"),
        card("Harflar zanjiri",
             "Zanjirda nutq, sheva, adabiy, suhbat, notiq, o‘zbek, vatan, madhiya, muomala, ona kabi so‘zlar "
             "yashiringan. Ularni topib, gaplar tuzing.",
             83, "Harflar zanjiridagi so‘zlarni toping. Ular ishtirokida gaplar tuzing", fig="p083-harflar-zanjiri"),
        card("Husnixat",
             "«Husnixating bo‘lsa…» hikoyasida onasi Muhammaddiyorga maslahat beradi: harflarning bo‘yini o‘stirib, "
             "qo‘lni uzmay yozish kerak. Chiroyli yozuv — mehnat va mashq samarasi.",
             85, "Harflaringning bo‘yini o‘stirib, jamalak buramalarga nuqta qo‘y. Qo‘lni uzmay yozish kerak",
             figs=["p084-husnixat", "p086-rasmli-hikoya"]),
        card("To‘g‘ri yozilishini tanlaymiz",
             "doira, tabiat, inshoot, saodat, biologiya — imlosi to‘g‘ri shakllar. Boshqotirmadagi so‘zlarda ham "
             "unlilar yonma-yon keladi.",
             92, "tabyat doira tabiyat doyra tabiat doyira", figs=["p092-imlo", "p107-boshqotirma"]),
    ],
    examples=[
        ex("Talaffuz va imlo",
           "«mediya» deb aytiladigan so‘z qanday yoziladi?",
           ["Bu so‘zda i va a unlilari yonma-yon keladi.", "Talaffuzda y eshitilsa ham, u yozilmaydi."],
           "media", 88, "Imloda: muomala, muallim,doimo, media, badiiy"),
    ],
    qs=[
        ch("Yonma-yon kelgan unlilar haqida qaysi gap to‘g‘ri?",
           ["Ularning talaffuzi va imlosi farqlanishi mumkin", "Ulardan biri doim tushib qoladi",
            "Ular faqat bir xil unlilar bo‘ladi", "Ular hech qachon so‘z o‘rtasida kelmaydi"],
           ["Ayrim so‘zlarda unlilar yonma-yon keladi; talaffuzi va imlosi farqlanishi mumkin."],
           88, "Ularning talaffuzi va imlosi farqlanishi mumkin"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["muallim", "mallim", "mualim", "muallm"],
           ["Talaffuzda «mallim» deyilsa ham, imloda muallim yoziladi."],
           88, "Imloda: muomala, muallim"),
        txt("«momila» deb talaffuz qilinadigan so‘zni to‘g‘ri yozing.",
            "muomala",
            ["Imloda u va o unlilari saqlanadi: muomala."],
            88, "Talaffuzda: momila, mallim, doyimo"),
        txt("«badiy» deb talaffuz qilinadigan so‘zni to‘g‘ri yozing.",
            "badiiy",
            ["Imloda ikkita i yoziladi: badiiy."],
            88, "media, badiiy. Talaffuzda: momila"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["tabiat", "tabyat", "tabiyat"],
           ["i va a yonma-yon keladi, y yozilmaydi: tabiat."],
           92, "tabyat doira tabiyat doyra tabiat doyira", fig="p092-imlo"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["inshoot", "inshoat", "inshot"],
           ["Ikki o yonma-yon keladi: inshoot."],
           92, "inshoot soodat inshoat saodat inshot sodat"),
        ch("Harflar zanjiridagi qaysi so‘zda unlilar yonma-yon kelgan?",
           ["muomala", "sheva", "lahja", "suhbat"],
           ["Muomala so‘zida u va o unlilari yonma-yon keladi."],
           83, "Harflar zanjiridagi so‘zlarni toping", fig="p083-harflar-zanjiri"),
        txt("Gapni to‘ldiring (so‘zlar: saodat, muolaja, sarbon): «Ilm – baxt-… kaliti.»",
            "saodat",
            ["Ilm — baxt-saodat kaliti. Saodat so‘zida a va o yonma-yon keladi."],
            97, "Ilm - baxt-... kaliti"),
        txt("Gapni to‘ldiring (so‘zlar: xushmuomalalik, beodoblik, tabiiy): «… va kamtarlik – kishining chinakam "
            "ma’rifatparvarligidan nishona.»",
            "xushmuomalalik",
            ["Kamtarlik bilan birga yaxshi xislat — xushmuomalalik."],
            97, "va kamtarlik - kishining chinakam ma‘rifatparvarligidan nishona"),
        ch("Muhammaddiyorning onasi chiroyli yozish uchun qanday maslahat berdi?",
           ["Qo‘lni uzmay yozishni", "Faqat kompyuterda yozishni", "Kamroq yozishni", "Rangli qalam ishlatishni"],
           ["Onasi: «Qo‘lni uzmay yozish kerak», — dedi."],
           85, "Qo‘lni uzmay yozish kerak"),
    ],
)

# 12 ─ Epigraf
lesson(
    "Epigraf",
    figures=[sxema, samolyot],
    cards=[
        rule("Epigraf nima?",
             "**Epigraf** — matn mazmunini ifodalaydigan maqol, hikmatli so‘z, she’r yoki biror manbadan olingan "
             "parcha. U **sarlavhadan keyin, o‘ng tomonda** yoziladi.",
             88, "Epigraf - matn mazmunini ifodalaydigan maqol, hikmatli so‘z, she‘r yoki biror manbadan olingan parcha"),
        card("Matnning qismlari",
             "Sxemaga qarang: matnning muallifi, sarlavhasi, sarlavhadan keyin keladigan epigrafi va manbasi bor. "
             "Epigraf matn mazmunini qisqa ifodalaydi.",
             88, "Sizningcha, so‘roq belgisi o‘rniga qanday atama yozilishi kerak", fig="p088-sxema"),
        card("Matn va epigraf",
             "Vatan haqidagi matnga: «Bir o‘lkaki, tuprog‘ida oltin gullaydi.» (Oybek). Ona haqidagi matnga: "
             "«Jannat onalar oyog‘i ostidadir.» (Hadis). Do‘st haqidagi matnga: «Do‘st bilan obod uying…» (E. Vohidov).",
             110, "A. Do‘st bilan obod uying... (E. Vohidov) D. Bir o‘lkaki, tuprog‘ida oltin gullaydi. (Oybek)"),
        card("Ona tilining qadri",
             "O‘tkir Hoshimov Londondan Toshkentga uchayotgan samolyotda ona tilida salom eshitib, ko‘zidan yosh "
             "chiqib ketganini yozadi: «Bu so‘zlar mening tilimda, ona tilimda jarangladi!»",
             82, "Bu so‘zlar mening tilimda, ona tilimda jarangladi", fig="p082-samolyot"),
    ],
    examples=[
        ex("Sarlavhaga epigraf",
           "«Til – dil tarjimoni» sarlavhali matnga epigraf tanlang.",
           ["Matn til va ko‘ngil haqida.", "Shu mazmundagi maqolni tanlaymiz va sarlavhadan keyin o‘ngga yozamiz."],
           "«Tig‘ yarasi bitadi, til yarasi bitmaydi.» (Maqol)",
           [89, 99], ["Sarlavhalarga mos epigraflar topib yozing. Til - dil tarjimoni",
                      "Tig‘ yarasi bitadi, til yarasi bitmaydi"]),
    ],
    qs=[
        ch("Epigraf nima?",
           ["matn mazmunini ifodalaydigan maqol, hikmatli so‘z, she’r yoki parcha", "matnning sarlavhasi",
            "matn muallifining ismi", "matnning oxirgi gapi"],
           ["Epigraf — matn mazmunini ifodalaydigan maqol, hikmatli so‘z, she’r yoki parcha."],
           88, "Epigraf - matn mazmunini ifodalaydigan maqol"),
        ch("Epigraf qayerda yoziladi?",
           ["sarlavhadan keyin, o‘ng tomonda", "sarlavhadan oldin, chap tomonda",
            "matnning eng oxirida", "matnning o‘rtasida"],
           ["Epigraf sarlavhadan keyin, o‘ng tomonda yoziladi."],
           88, "U sarlavhadan keyin, o‘ng tomonda yoziladi"),
        txt("Sxemada so‘roq belgisi o‘rniga qaysi atama yozilishi kerak?",
            "epigraf",
            ["Sarlavhadan keyin keladigan, matn mazmunini ifodalovchi maqol — epigraf."],
            88, "Sizningcha, so‘roq belgisi o‘rniga qanday atama yozilishi kerak", fig="p088-sxema"),
        ch("Qaysi biri epigraf bo‘la olmaydi?",
           ["matn muallifining familiyasi", "maqol", "hikmatli so‘z", "she’rdan parcha"],
           ["Epigraf — maqol, hikmatli so‘z, she’r yoki manbadan parcha; muallif familiyasi epigraf emas."],
           88, "hikmatli so‘z, she‘r yoki biror manbadan olingan parcha"),
        ch("Vatan haqidagi matnga qaysi epigraf mos keladi?",
           ["Bir o‘lkaki, tuprog‘ida oltin gullaydi. (Oybek)", "Jannat onalar oyog‘i ostidadir. (Hadis)",
            "Do‘st bilan obod uying… (E. Vohidov)"],
           ["Vatan — tuprog‘ida oltin gullaydigan o‘lka."],
           110, "Bir o‘lkaki, tuprog‘ida oltin gullaydi"),
        ch("Ona haqidagi matnga qaysi epigraf mos keladi?",
           ["Jannat onalar oyog‘i ostidadir. (Hadis)", "Bir o‘lkaki, tuprog‘ida oltin gullaydi. (Oybek)",
            "Do‘st bilan obod uying… (E. Vohidov)"],
           ["Ona haqidagi matnga onalar haqidagi hikmatli so‘z mos."],
           110, "Jannat onalar oyog‘i ostidadir"),
        ch("Do‘stlik haqidagi matnga qaysi epigraf mos keladi?",
           ["Do‘st bilan obod uying… (E. Vohidov)", "Jannat onalar oyog‘i ostidadir. (Hadis)",
            "Bir o‘lkaki, tuprog‘ida oltin gullaydi. (Oybek)"],
           ["Do‘st haqidagi matnga do‘st haqidagi misra mos."],
           110, "Do‘st bilan obod uying"),
        ch("O‘tkir Hoshimovning ko‘zidan nega yosh chiqib ketdi?",
           ["Samolyotda ona tilida salom eshitgani uchun", "Samolyot kech qolgani uchun",
            "Londonda qolgisi kelgani uchun", "Charchagani uchun"],
           ["«Bu so‘zlar mening tilimda, ona tilimda jarangladi!»"],
           82, "Rostini aytsam, ko‘zimdan yosh chiqib ketdi"),
    ],
)

# 13 ─ Antonimlar
lesson(
    "Antonimlar (zid ma’noli so‘zlar)",
    figures=[zid1, zid2, bulut, qiyofalar],
    cards=[
        rule("Antonim nima?",
             "**Antonimlar** qarama-qarshi ma’noli so‘zlardir. Masalan: baland — past, yig‘lamoq — kulmoq, "
             "foyda — zarar, kecha — kunduz.",
             94, "Antonimlar qarama-qarshi ma‘noli so‘zlardir"),
        card("Maqollarda antonimlar",
             "«Yaxshi topib gapirar, yomon — qopib.» Bu maqolda yaxshi — yomon zid ma’noli so‘zlar.",
             95, "Yaxshi topib gapirar, yomon - qopib"),
        card("Juftlarni topamiz",
             "Bulutchadagi so‘zlardan juftlar: chiroyli — xunuk, yig‘lamoq — kulmoq, oz — ko‘p, oldin — keyin, "
             "bormoq — kelmoq, dono — ahmoq, sog‘ — kasal.",
             98, "kulmoq, xunuk, oz, keyin, bormoq, ahmoq, yig‘lamoq, ko‘p, sog‘, oldin, dono, chiroyli, kelmoq, kasal",
             fig="p098-sozlar-bulutchasi"),
        card("Belgi va harakat antonimlari",
             "Belgi bildiruvchi: katta — kichik. Harakat bildiruvchi: sotmoq — xarid qilmoq. "
             "Qiyofalardagi kayfiyatlar ham zid: kulayotgan — yig‘layotgan.",
             110, "katta kichik sotmoq xarid qilmoq", figs=["p110-qiyofalar", "p094-zid-sozlar"]),
    ],
    examples=[
        ex("Antonim tanlaymiz",
           "«issiq» so‘zining antonimini tanlang: iliq, sovuq, jazirama.",
           ["Iliq va jazirama ham issiqlik darajasini bildiradi.", "Qarama-qarshi ma’noli so‘z — sovuq."],
           "sovuq", 94, "Berilgan so‘zlarning antonimini variantlar ichidan toping"),
    ],
    qs=[
        ch("Antonimlar qanday so‘zlar?",
           ["qarama-qarshi ma’noli so‘zlar", "ma’nodosh so‘zlar", "bir xil yoziladigan so‘zlar", "eskirgan so‘zlar"],
           ["Antonimlar qarama-qarshi ma’noli so‘zlardir."],
           94, "Antonimlar qarama-qarshi ma‘noli so‘zlardir"),
        ch("«baland» so‘zining antonimi qaysi?",
           ["past", "uzun", "katta", "yuqori"],
           ["baland — past."],
           94, "Masalan: baland - past"),
        ch("«sekin» so‘zining antonimi qaysi?",
           ["tez", "asta", "zo‘rg‘a"],
           ["Asta va zo‘rg‘a sekinlikni bildiradi, qarama-qarshisi — tez."],
           94, "Berilgan so‘zlarning antonimini variantlar ichidan toping", fig="p094-antonimlar"),
        ch("«yig‘lamoq» so‘zining antonimi qaysi?",
           ["kulmoq", "ho‘ngramoq", "baqirmoq"],
           ["Ho‘ngramoq ham yig‘lashni bildiradi; zid ma’noli — kulmoq."],
           94, "yig‘lamoq - kulmoq"),
        txt("Bulutchadagi so‘zlardan «oz» so‘zining antonimini toping va yozing.",
            "ko‘p",
            ["oz — ko‘p."],
            98, "kulmoq, xunuk, oz, keyin, bormoq, ahmoq, yig‘lamoq, ko‘p", fig="p098-sozlar-bulutchasi"),
        txt("Bulutchadagi so‘zlardan «dono» so‘zining antonimini toping va yozing.",
            "ahmoq",
            ["dono — ahmoq."],
            98, "ahmoq, yig‘lamoq, ko‘p, sog‘, oldin, dono", fig="p098-sozlar-bulutchasi"),
        txt("«kasal» so‘zining antonimini yozing.",
            "sog‘",
            ["sog‘ — kasal."],
            98, "sog‘, oldin, dono, chiroyli, kelmoq, kasal", accept=["sog‘lom"]),
        txt("«yangi» so‘zining antonimini yozing.",
            "eski",
            ["yangi — eski."],
            101, "qattiq to‘xtamoq yosh tajang yangi yig‘lamoq issiq"),
        ch("«Yaxshi topib gapirar, yomon – qopib.» maqolidagi zid ma’noli so‘zlar qaysilar?",
           ["yaxshi — yomon", "topib — qopib", "gapirar — qopib"],
           ["Qarama-qarshi ma’noli so‘zlar: yaxshi va yomon."],
           95, "Yaxshi topib gapirar, yomon - qopib"),
        ch("«sotmoq» so‘zining antonimi qaysi?",
           ["xarid qilmoq", "almashtirmoq", "tarqatmoq"],
           ["sotmoq — xarid qilmoq."],
           110, "sotmoq xarid qilmoq"),
    ],
)

# 14 ─ So‘roq gap
lesson(
    "So‘roq gap",
    figures=[vositalar, maymun],
    cards=[
        rule("So‘roq gap",
             "**So‘roq gaplardan** biror fikrga aniqlik kiritish yoki nimanidir so‘rash, bilish, surishtirish "
             "maqsadida foydalaniladi. Yozuvda bunday gaplar oxiriga **so‘roq belgisi** qo‘yiladi. "
             "Masalan: Azizxon, barcha topshiriqlarni bajardingmi?",
             99, "Yozuvda bunday gaplar oxiriga so‘roq belgisi qo‘yiladi"),
        rule("So‘roq gap qanday hosil bo‘ladi?",
             "So‘roq gaplarni **-mi, -chi, -a (-ya)** kabi qo‘shimcha yuklamalar hamda **so‘roq so‘zlar** yordamida "
             "hosil qilamiz. Masalan: Uy ishini bajardingmi? O‘zing-chi? Mehmonlar qachon keladi?",
             99, "So‘roq gaplarni -mi, -chi, -a (-ya) kabi qo‘shimcha yuklamalar hamda so‘roq so‘zlar yordamida"),
        card("So‘roq vositalari",
             "-mi yuklamasi va qanday? kim? qachon? qayer? kabi so‘roq so‘zlar yordamida so‘roq gaplar tuzamiz.",
             104, "vositalardan foydalanib so‘roq gaplar tuzing", fig="p104-soroq-vositalari"),
        card("Hikoyalardagi so‘roq gaplar",
             "«Buvijon, ignangizga ip o‘tkazib beraymi?» (-mi) «U nima dedi?» (nima) "
             "«Bu bosh bilan nima qilaman? Yong‘oq chaqamanmi?» (nima, -mi).",
             100, "Buvijon, ignangizga ip o‘tkazib beraymi? - U nima dedi?", fig="p096-maymunlar"),
    ],
    examples=[
        ex("Darak gapdan so‘roq gapga",
           "«Haqiqiy do‘st birodaridan xavotir oladigan, u haqda qayg‘uradigan bo‘ladi.» gapini so‘roq gapga aylantiring.",
           ["Nimani bilmoqchi ekanimizni aniqlaymiz: do‘stning qanday bo‘lishini.",
            "«qanday» so‘roq so‘zini qo‘yamiz va oxiriga so‘roq belgisi qo‘yamiz."],
           "Haqiqiy do‘st qanday bo‘ladi?", 100, "Haqiqiy do‘st bo‘ladi. qanday bo‘ladi?"),
    ],
    qs=[
        ch("So‘roq gaplar oxiriga yozuvda qaysi belgi qo‘yiladi?",
           ["so‘roq belgisi", "nuqta", "vergul", "ko‘p nuqta"],
           ["Yozuvda so‘roq gaplar oxiriga so‘roq belgisi qo‘yiladi."],
           99, "Yozuvda bunday gaplar oxiriga so‘roq belgisi qo‘yiladi"),
        ch("So‘roq gaplar qaysi vositalar yordamida hosil qilinadi?",
           ["-mi, -chi, -a (-ya) yuklamalari va so‘roq so‘zlar", "-lar, -ning qo‘shimchalari",
            "faqat undov belgisi", "faqat sarlavha"],
           ["So‘roq gaplar -mi, -chi, -a (-ya) yuklamalari va so‘roq so‘zlar bilan hosil bo‘ladi."],
           99, "So‘roq gaplarni -mi, -chi, -a (-ya) kabi qo‘shimcha yuklamalar"),
        ch("«Buvijon, ignangizga ip o‘tkazib beraymi?» gapida so‘roq qaysi vosita bilan hosil bo‘lgan?",
           ["-mi yuklamasi", "nima so‘roq so‘zi", "-chi yuklamasi", "qachon so‘roq so‘zi"],
           ["«beraymi» — -mi yuklamasi."],
           100, "Buvijon, ignangizga ip o‘tkazib beraymi?"),
        ch("«U nima dedi?» gapida so‘roq qaysi vosita bilan hosil bo‘lgan?",
           ["nima so‘roq so‘zi", "-mi yuklamasi", "-chi yuklamasi", "-a yuklamasi"],
           ["Gapda so‘roq so‘zi bor: nima."],
           100, "beraymi? - U nima dedi?"),
        ch("«O‘zing-chi?» gapi qaysi vosita bilan hosil bo‘lgan?",
           ["-chi yuklamasi", "-mi yuklamasi", "kim so‘roq so‘zi", "qayer so‘roq so‘zi"],
           ["«O‘zing-chi?» — -chi yuklamasi."],
           99, "Uy ishini bajardingmi? O‘zing-chi?"),
        ch("«Mehmonlar qachon keladi?» gapida so‘roq qaysi vosita bilan hosil bo‘lgan?",
           ["qachon so‘roq so‘zi", "-mi yuklamasi", "-chi yuklamasi", "-ya yuklamasi"],
           ["Gapda so‘roq so‘zi bor: qachon."],
           99, "Mehmonlar qachon keladi?"),
        ch("Rasmdagi vositalardan qaysi biri so‘roq so‘zi emas, yuklama?",
           ["-mi", "qanday", "kim", "qachon"],
           ["-mi — qo‘shimcha yuklama; qanday, kim, qachon — so‘roq so‘zlar."],
           104, "vositalardan foydalanib so‘roq gaplar tuzing", fig="p104-soroq-vositalari"),
        txt("Darak gapni -mi yuklamasi yordamida so‘roq gapga aylantiring: «Xonaga eng yaqin do‘stlarim kirib keldi.»",
            "Xonaga eng yaqin do‘stlarim kirib keldimi?",
            ["Fe’lga -mi qo‘shamiz va oxiriga so‘roq belgisi qo‘yamiz: … kirib keldimi?"],
            100, "Xonaga eng yaqin do‘stlarim", variant=True),
        ch("«Odamlar bilan liq to‘la avtobus navbatdagi bekatda to‘xtadi.» gapidan qaysi so‘roq gap to‘g‘ri tuzilgan?",
           ["Odamlar bilan liq to‘la avtobus qayerda to‘xtadi?", "Odamlar bilan liq to‘la avtobus qayerda to‘xtadi.",
            "Odamlar bilan liq to‘la avtobus to‘xtadi!", "Qani edi avtobus to‘xtasa…"],
           ["So‘roq so‘zi qayerda qo‘yilgan va oxirida so‘roq belgisi bor."],
           100, "noiloj navbatdagi bekatda to‘xtadi", variant=True),
        ch("Qaysi gap so‘roq gap?",
           ["Uy ishini bajardingmi?", "Uy ishini bajardim.", "Uy ishini bajar!", "Qani edi uy ishini bajarsam…"],
           ["-mi yuklamasi va so‘roq belgisi bor: Uy ishini bajardingmi?"],
           99, "Masalan: Uy ishini bajardingmi?"),
    ],
)

# 15 ─ Fe’l zamonlari
lesson(
    "Fe’l zamonlari",
    cards=[
        rule("Uch zamon",
             "Harakat va holat nutq so‘zlanayotgan paytda, undan oldin yoki keyin sodir bo‘lishi mumkin. "
             "Shunga ko‘ra **fe’l zamonlari** uch turga bo‘linadi: o‘tgan, hozirgi va kelasi zamon.",
             103, "Shunga ko‘ra fe‘l zamonlari uch turga bo‘linadi"),
        rule("O‘tgan, hozirgi, kelasi",
             "**O‘tgan zamon** nutq so‘zlanayotgan paytdan oldingi ish-harakatni bildiradi: keldim, aytibsan, "
             "bahslashgan. **Hozirgi zamon** nutq so‘zlanayotgan paytdagi ish-harakatni bildiradi: ketyapman, "
             "aytmoqda, uxlayotir. **Kelasi zamon** keyingi ish-harakatni bildiradi: keladi, o‘qiydi, bormoqchi.",
             103, "Hozirgi zamon nutq so‘zlanayotgan paytdagi ish-harakatni bildiradi"),
        rule("Bir zamon o‘rnida boshqasi",
             "Ba’zan bir zamon qo‘shimchasi boshqa zamonni ifodalashi mumkin. Masalan: Ertaga buvimnikiga "
             "ketyapman. Bu gapda hozirgi zamon qo‘shimchasi (-yap) kelasi zamonni ifodalaydi.",
             103, "Ba‘zan bir zamon qo‘shimchasi boshqa zamonni ifodalashi mumkin"),
        card("Bir fe’l — uch zamon",
             "bordim (o‘tgan zamon) — boryapman (hozirgi zamon) — boraman (kelasi zamon).",
             110, "Hozirgi zamon Kelasi zamon bordim boryapman"),
        card("She’rdagi fe’llar",
             "«Oyim bilan arazlashdim» she’rida: arazlashdim, ovutmadi, sovitmadi, kuydi — o‘tgan zamon; "
             "kelmayapti — hozirgi zamon; yarashaylik — kelasi zamonga ishora.",
             105, "Arazlashdim, ovutmadi, sovitmadi, kuydi, kelmayapti, yarashaylik"),
    ],
    examples=[
        ex("Zamonni aniqlaymiz",
           "«Onamning jahli chiqqanini kamdan kam ko‘rardim.» Harakat qachon sodir bo‘lgan?",
           ["«ko‘rardim» — harakat gapirilayotgan paytdan oldin bo‘lgan.", "Demak, bu o‘tgan zamon."],
           "oldin — o‘tgan zamon", 103, "Onamning jahli chiqqanini kamdan kam ko‘rardim"),
    ],
    qs=[
        ch("Fe’l zamonlari nechta turga bo‘linadi?",
           ["uchta", "ikkita", "to‘rtta", "beshta"],
           ["O‘tgan, hozirgi va kelasi — uch zamon."],
           103, "fe‘l zamonlari uch turga bo‘linadi"),
        ch("O‘tgan zamon fe’li nimani bildiradi?",
           ["nutq so‘zlanayotgan paytdan oldingi ish-harakatni", "nutq so‘zlanayotgan paytdagi ish-harakatni",
            "nutq so‘zlanayotgan paytdan keyingi ish-harakatni", "narsaning belgisini"],
           ["O‘tgan zamon nutq so‘zlanayotgan paytdan oldingi ish-harakatni bildiradi."],
           103, "zamon nutq so‘zlanayotgan paytdan oldingi ish-harakatni bildiradi"),
        ch("«ketyapman» fe’li qaysi zamonda?",
           ["hozirgi zamon", "o‘tgan zamon", "kelasi zamon"],
           ["ketyapman — nutq so‘zlanayotgan paytdagi harakat: hozirgi zamon."],
           103, "Masalan: ketyapman, aytmoqda, uxlayotir"),
        ch("«bormoqchi» fe’li qaysi zamonda?",
           ["kelasi zamon", "hozirgi zamon", "o‘tgan zamon"],
           ["bormoqchi — hali bajarilmagan, keyingi harakat: kelasi zamon."],
           103, "Masalan: keladi, o‘qiydi, bormoqchi"),
        ch("Qaysi qatorda faqat o‘tgan zamon fe’llari berilgan?",
           ["keldim, aytibsan, bahslashgan", "ketyapman, aytmoqda, uxlayotir", "keladi, o‘qiydi, bormoqchi"],
           ["keldim, aytibsan, bahslashgan — oldin bo‘lgan harakatlar."],
           103, "Masalan: keldim, aytibsan, bahslashgan"),
        ch("«Ertaga buvimnikiga ketyapman.» gapida -yap qo‘shimchasi qaysi zamonni ifodalaydi?",
           ["kelasi zamonni", "o‘tgan zamonni", "hozirgi zamonni"],
           ["«Ertaga» so‘zi ko‘rsatadi: harakat keyin bo‘ladi. -yap bu yerda kelasi zamonni ifodalaydi."],
           103, "Masalan: Ertaga buvimnikiga ketyapman"),
        txt("«arazlashdim» fe’li qaysi zamonda? Bitta so‘z bilan yozing: o‘tgan, hozirgi yoki kelasi.",
            "o‘tgan",
            ["arazlashdim — harakat oldin bo‘lgan: o‘tgan zamon."],
            105, "Arazlashdim, ovutmadi, sovitmadi, kuydi", accept=["o‘tgan zamon"]),
        txt("«kelmayapti» fe’li qaysi zamonda? Bitta so‘z bilan yozing: o‘tgan, hozirgi yoki kelasi.",
            "hozirgi",
            ["kelmayapti — -yap qo‘shimchasi, harakat hozir: hozirgi zamon."],
            105, "kuydi, kelmayapti, yarashaylik", accept=["hozirgi zamon"]),
        txt("Jadvalni to‘ldiring: bordim — boryapman — … (kelasi zamon)",
            "boraman",
            ["Kelasi zamon shakli: boraman."],
            110, "Hozirgi zamon Kelasi zamon bordim boryapman"),
        ch("«Onamning jahli chiqqanini kamdan kam ko‘rardim.» gapidagi harakat qachon sodir bo‘lgan?",
           ["gapirilayotgan paytdan oldin", "gapirilayotgan paytda", "gapirilayotgan paytdan keyin"],
           ["«ko‘rardim» — o‘tgan zamon, harakat oldin bo‘lgan."],
           103, "Onamning jahli chiqqanini kamdan kam ko‘rardim"),
    ],
)

sys.exit(finish())
