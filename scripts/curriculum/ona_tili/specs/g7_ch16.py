"""Ona tili 7-sinf, 16-mavzu: Temiryo‘llar (PDF 151–162)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 16, "Temiryo‘llar", "grade7/g7-ch16-temiryollar.json", first=30)

D = "ona-tili-7/"
vokzal = pic(D + "p151-toshkent-vokzali.webp", 151, "42,237,520,412", raw=True)
logo = pic(D + "p151-logotip-va-belgi.webp", 151, "44,584,520,758", raw=True)
vaziyatlar = pic(D + "p152-kesishma-vaziyatlari.webp", 152, "71,71,547,436", raw=True)
kassa = pic(D + "p153-chipta-kassasi.webp", 153, "42,175,519,335", raw=True)
qumsoat = pic(D + "p154-qum-soat.webp", 154, "309,480,547,757", raw=True)
kesishmalar = pic(D + "p155-kesishma-qoidalari.webp", 155, "40,114,520,310", raw=True)
belgilar = pic(D + "p156-temiryol-belgilari.webp", 156, "160,140,445,352", raw=True)
afrosiyob = pic(D + "p157-afrosiyob.webp", 157, "42,136,392,402", raw=True)
andijon = pic(D + "p160-andijon-vokzali.webp", 160, "344,350,549,563", raw=True)
yonilgi = pic(D + "p162-yonilgi.webp", 162, "70,174,259,302", raw=True)
vodiy = pic(D + "p162-vodiy.webp", 162, "329,457,548,604", raw=True)

# 30 ─ Temiryo‘l qoidalari, atamalar va o‘zlashma so‘zlar imlosi
lesson(
    "Temiryo‘l kesishmasi qoidalari va o‘zlashma so‘zlar",
    figures=[vokzal, logo, vaziyatlar, kesishmalar, belgilar, kassa, qumsoat],
    cards=[
        rule("Kesishmaga kirish taqiqlanadi",
             "**Shlagbaum yopiq** yoki yopila boshlagan bo‘lsa, svetofor ishorasidan qat’i nazar kesishmaga "
             "kirish taqiqlanadi. **Svetoforning taqiqlovchi ishorasida** — shlagbaum holatidan qat’i nazar. "
             "Kesishmadan keyin **tirbandlik** bo‘lsa ham kirib bo‘lmaydi.",
             155, "Shlagbaum holatidan qat‘i nazar, svetoforning taqiqlovchi ishorasida",
             figs=["p155-kesishma-qoidalari", "p152-kesishma-vaziyatlari"]),
        rule("Qayerda to‘xtash kerak",
             "Harakat taqiqlangan paytda to‘xtash chizig‘i va svetofor bo‘lmasa, haydovchi **shlagbaumga kamida "
             "5 metr** qolganda to‘xtaydi. Kesishma oldidagi mashinalarni qarama-qarshi bo‘lakka chiqib aylanib "
             "o‘tish taqiqlanadi.",
             155, "shlagbaumga kamida 5 metr qolganda to‘xtashi kerak"),
        card("Temiryo‘l atamalari",
             "**Shlagbaum** — qatnovni to‘xtatuvchi ko‘tarma g‘ov. **Bir izli temiryo‘l** — bitta izga ega yo‘l; "
             "**ko‘p izli** — bir nechta izli. **Temiryo‘l kesishmasi** — avtomobil yo‘li va temiryo‘lning bir "
             "tekislikda kesishishi.",
             155, "qo‘lda yoki avtomatik boshqariladigan ko‘tarma g‘ov", figs=["p156-temiryol-belgilari"]),
        card("O‘zlashma so‘zlar imlosi",
             "To‘g‘ri yozing: **avtomagistral, rels, shlagbaum, platforma, svetofor, inspektor, metr, avtobus, "
             "trotuar, transport**; **poyezd, kupe, vagon, platskart, xarid, tatbiq**. Talaffuzda «poyez» "
             "eshitilsa ham, yozuvda **poyezd**.",
             156, "avtomagistral avto‘magistral relis rels", figs=["p153-chipta-kassasi"]),
        card("Vaqt — poyezd",
             "Dildora Bozorova: yoshlikda vaqtni behuda sovurganlarning hayoti **relsdan chiqib ketgan poyezdni** "
             "eslatadi. Har kuni 5 soat zoye qilinsa, bir yilda 1800 soat — 75 sutka umr havoga sovuriladi.",
             154, "relsdan chiqib ketgan poyezdni eslatadi", figs=["p154-qum-soat"]),
        card("Temiryo‘l odobi",
             "Temiryo‘lda o‘ynamang, poyezd tagiga kirmang, piyodalar ko‘prigidan foydalaning. Poyezd batamom "
             "to‘xtamaguncha chiqmang va tushmang. Vagon oynasidan boshingizni chiqarmang. Egasiz sumkani "
             "ko‘rsangiz, darhol xabar bering.",
             161, "Poyezd batamom to‘xtamaguncha unga chiqmang", figs=["p151-toshkent-vokzali",
                                                                   "p151-logotip-va-belgi"]),
    ],
    examples=[
        ex("Imloni tanlaymiz",
           "«relis / rels», «svetafo‘r / svetofor», «aftobus / avtobus» — to‘g‘risini tanlang.",
           ["O‘zlashma so‘zlar asl shaklida yoziladi.", "Talaffuzdagi o‘zgarish yozuvga ko‘chirilmaydi."],
           "rels, svetofor, avtobus", 156, "svetafo‘r svetofor inspektor"),
        ex("Qachon kirish mumkin emas?",
           "Shlagbaum ochiq, lekin svetoforda taqiqlovchi ishora yonib turibdi. Kesishmaga kirish mumkinmi?",
           ["Qoida: shlagbaum holatidan qat’i nazar.", "Svetofor taqiqlasa — kirilmaydi."],
           "Yo‘q, kirish taqiqlanadi.", 155, "svetoforning taqiqlovchi ishorasida kesishmaga"),
    ],
    qs=[
        ch("Shlagbaum yopilayotgan bo‘lsa, svetoforda ruxsat ishorasi bo‘lsa ham nima qilinadi?",
           ["kesishmaga kirilmaydi", "tez o‘tib ketiladi", "signal chalinadi", "orqaga yuriladi"],
           ["Svetofor ishorasidan qat’i nazar, kirish taqiqlanadi."],
           155, "Svetofor ishorasidan qat‘i nazar, shlagbaum yopiq"),
        ch("Svetofor bo‘lmasa, haydovchi shlagbaumga necha metr qolganda to‘xtaydi?",
           ["kamida 5 metr", "1 metr", "kamida 50 metr", "100 metr"],
           ["Kamida 5 metr."],
           155, "shlagbaumga kamida 5 metr qolganda"),
        ch("Qatnovni to‘xtatib qo‘yadigan ko‘tarma g‘ov qanday ataladi?",
           ["shlagbaum", "svetofor", "platforma", "rels"],
           ["Shlagbaum."],
           155, "qo‘lda yoki avtomatik boshqariladigan ko‘tarma g‘ov"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["rels", "relis", "rils", "relz"],
           ["To‘g‘ri: rels."],
           156, "avto‘magistral relis rels"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["svetofor", "svetafo‘r", "svetafor", "svitofor"],
           ["To‘g‘ri: svetofor."],
           156, "svetafo‘r svetofor inspektor"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["trotuar", "trotuvar", "tratuar", "trotvar"],
           ["To‘g‘ri: trotuar."],
           156, "trotuar trotuvar transport"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["xarid", "harid", "xaridd", "harit"],
           ["To‘g‘ri: xarid."],
           153, "oldindan harid/xarid qilish muddatiga"),
        ch("Avtomobil yo‘li va temiryo‘lning bir tekislikda kesishishi nima deyiladi?",
           ["temiryo‘l kesishmasi", "bir izli temiryo‘l", "platforma", "tambur"],
           ["Temiryo‘l kesishmasi."],
           156, "Avtomobil va temiryo‘lning bir tekislikdagi kesishishi"),
        ch("Poyezd batamom to‘xtamaguncha nima qilish mumkin emas?",
           ["unga chiqish va undan tushish", "chiptani ko‘rsatish", "joyda o‘tirish", "kitob o‘qish"],
           ["Poyezd batamom to‘xtamaguncha unga chiqmang va undan tushmang."],
           161, "Poyezd batamom to‘xtamaguncha unga chiqmang"),
        txt("«poyez» deb talaffuz qilinadigan so‘z qanday yoziladi?",
            "poyezd", ["Yozuvda: poyezd."],
            154, "Namuna poyezd – poyez"),
    ],
)

# 31 ─ Qo‘shaloq tinish belgilari, tire va so‘zlar farqi
lesson(
    "Qo‘shaloq tinish belgilari va tire",
    figures=[afrosiyob, andijon, yonilgi, vodiy],
    cards=[
        rule("Qo‘shaloq tinish belgilari",
             "1) His-hayajonli **so‘roq gap** oxirida so‘roq va undov ketma-ket: **?!** 2) Kuchli his-hayajonda "
             "ikki yoki uchta bir xil belgi: **Diqqat, diqqat!!!** 3) So‘roq yoki undovdan keyin fikr tugallanmasa "
             "— **?..** yoki **!..** 4) Muallif gapi va ko‘chirma gap orasida belgilar ketma-ket keladi: **», –**",
             159, "so‘roq va undov belgisi ketma-ket qo‘yiladi"),
        rule("Tire so‘zlar orasida",
             "Tire so‘zlar orasida «undan bungacha» yoki «u bunga qarshi» ma’nosini beradi: **Toshkent – Andijon** "
             "(Toshkentdan Andijongacha yo‘nalish), **«Navbahor» – «Nasaf»** (ikki jamoa bellashuvi). Bunday "
             "tire ikki tomondan bo‘sh joy bilan yoziladi.",
             160, "Yuqoridagi holatlarda tire har ikki tomondan"),
        card("«Meni kichik olim deyishadi»",
             "Olimjon o‘quvchiga murojaat qilib gapiradi: «Ahvollaringiz qalay?! Yaxshi yuribsizmi?!» "
             "U «Afrosiyob» tezyurar poyezdi haqida: «Qanday maza!..» deydi. Bu gaplarda qo‘shaloq belgilar bor.",
             157, "Ah- vollaringiz qalay?! Yaxshi yuribsizmi?!", figs=["p157-afrosiyob"]),
        card("E’lon matni",
             "«**Diqqat, diqqat!!!** Hurmatli yo‘lovchilar...» — temiryo‘l xodimlari e’loni. Unda "
             "**Toshkent – Andijon – Toshkent** yo‘nalishi tire bilan yozilgan.",
             160, "Toshkent – Andijon – Toshkent yo‘nalishi", figs=["p160-andijon-vokzali"]),
        card("Yonilg‘i va yoqilg‘i",
             "**Yonilg‘i** — yonadigan suyuq modda: benzin, kerosin, solyarka. **Yoqilg‘i** — issiqlik olish uchun "
             "yoqiladigan ashyo. Shuning uchun «avtomobillarga **yonilg‘i** quyish shoxobchasi» deyish to‘g‘ri.",
             162, "Yonilg‘i yonadigan suyuq modda", figs=["p162-yonilgi"]),
        card("Voha va vodiy",
             "**Voha** — cho‘l va chalacho‘lda obod qilingan joy: Zarafshon vohasi, Xorazm vohasi. **Vodiy** — "
             "daryo bo‘yi yoki tog‘lar orasidagi tekislik: Farg‘ona vodiysi, Hisor vodiysi.",
             162, "voha va vodiyning bitta aniq, keskin farqi bor", figs=["p162-vodiy"]),
    ],
    examples=[
        ex("Belgini tanlaymiz",
           "«Nahot shunday joyda ham o‘z yomonligingni qo‘ymasang» — his-hayajonli so‘roq gap oxiriga qaysi "
           "belgilar qo‘yiladi?",
           ["Gap so‘roq ma’nosida.", "His-hayajon bilan aytilgan — undov ham qo‘shiladi."],
           "?!", 159, "nahot shunday joyda ham o‘z yomon"),
        ex("Tire ma’nosi",
           "«Toshkent – Samarqand yo‘nalishi» birikmasida tire nimani bildiradi?",
           ["Ikki shahar nomi orasida turibdi.", "«Undan bungacha» ma’nosi."],
           "Toshkentdan Samarqandgacha bo‘lgan yo‘nalish", 160,
           "Toshkent – Andijon shaklida Toshkentdan Andijongacha"),
    ],
    qs=[
        ch("His-hayajon bilan aytilgan so‘roq gap oxirida qaysi belgilar qo‘yiladi?",
           ["?!", "..", ";", ",–"],
           ["So‘roq va undov ketma-ket: ?!"],
           159, "so‘roq va undov belgisi ketma-ket qo‘yiladi"),
        ch("Kuchli his-hayajonda gap oxirida nechta bir xil belgi qo‘yilishi mumkin?",
           ["ikki yoki uchta", "faqat bitta", "beshta", "hech qanday"],
           ["Ketma-ket ikkita yoki uchta bir xil belgi."],
           159, "ketma-ket ikkita bir xil yoki uchta bir xil belgi"),
        ch("So‘roq gapda fikr tugallanmay qolsa, qanday belgi qo‘yiladi?",
           ["?..", "?!", "!!!", ","],
           ["So‘roq belgisidan so‘ng ko‘p nuqta: ?.."],
           159, "fikr tugallanmay qolsa, mazkur"),
        ch("«Toshkent – Andijon» shaklidagi tire qanday ma’noni beradi?",
           ["undan bungacha", "u bunga qarshi", "ya’ni", "va"],
           ["Toshkentdan Andijongacha bo‘lgan yo‘nalish."],
           160, "Toshkentdan Andijongacha bo‘lgan yo‘nalish"),
        ch("«Navbahor» – «Nasaf» shaklidagi tire qanday ma’noni beradi?",
           ["u bunga qarshi", "undan bungacha", "ya’ni", "sanash"],
           ["Ikki jamoaning qarama-qarshiligi."],
           160, "jamoalari qarama-qarshiligi haqida gap bormoqda"),
        ch("So‘zlar orasidagi bunday tire qanday yoziladi?",
           ["ikki tomondan bo‘sh joy bilan", "bo‘sh joysiz", "faqat chap tomondan bo‘sh joy bilan",
            "qavs ichida"],
           ["Har ikki tomondan bo‘sh joy bilan ajratib yoziladi."],
           160, "tire har ikki tomondan bo‘sh joy bilan ajratib"),
        ch("Benzin, kerosin, solyarka qanday ataladi?",
           ["yonilg‘i", "yoqilg‘i", "moy", "gaz"],
           ["Yonadigan suyuq moddalar — yonilg‘i."],
           162, "Benzin, kerosin, solyarka va shu kabi mahsulotlar yonilg‘i"),
        ch("Cho‘l va chalacho‘lda obod qilingan joy qanday ataladi?",
           ["voha", "vodiy", "viloyat", "tuman"],
           ["Voha."],
           162, "cho‘l va chalacho‘llarda obod qilingan yerni"),
        ch("Qaysi birikma to‘g‘ri?",
           ["Farg‘ona vodiysi", "Farg‘ona vohasi", "Xorazm vodiysi", "Zarafshon vodiysi"],
           ["Farg‘ona — vodiy; Xorazm va Zarafshon — voha."],
           162, "Zarafshon vohasi. Xorazm vohasi"),
        ch("Olimjon qaysi tezyurar poyezd haqida gapiradi?",
           ["«Afrosiyob»", "«Sharq»", "«Registon»", "«Navbahor»"],
           ["«Afrosiyob»."],
           158, "Ko‘z ochib yumguncha yetib kelasiz"),
    ],
)

sys.exit(finish())
