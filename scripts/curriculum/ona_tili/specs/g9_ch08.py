"""Ona tili 9-sinf, 8-bo‘lim: Tinish belgilarining qo‘llanishi. Ish qog‘ozlari (PDF 99–117).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 8, "Tinish belgilari. Ish qog‘ozlari", "grade9/g9-ch08-tinish-belgilari.json", first=14)

# 14 ─ Nuqta, vergul, so‘roq va undov belgisi
lesson(
    "Tinish belgilari: nuqta, vergul, so‘roq va undov",
    cards=[
        rule("Punktuatsiya",
             "Tinish belgilari va ularni to‘g‘ri qo‘llash qoidalarini o‘rgatuvchi bo‘lim — **punktuatsiya**. Tinish "
             "belgilari yozma nutqni to‘g‘ri, aniq, ifodali va tez tushunarli qiladi.",
             99, "tilshunoslik bo‘limi punktuatsiya deb nomlanadi"),
        rule("Nuqta",
             "**Nuqta** his-hayajonsiz aytilgan **darak, buyruq** va **atov** gaplardan keyin qo‘yiladi.",
             101, "his-hayajonsiz aytilgan darak, buyruq gaplar, atov gaplardan so‘ng qo‘yiladi"),
        rule("Vergul",
             "**Vergul**: uyushiq bo‘laklar, undalmalar, kirish so‘zlar, ajratilgan bo‘laklar orasida; *ha, yo‘q, "
             "rahmat, xo‘sh, qani, xayr* kabi so‘zlardan keyin; qo‘shma gap qismlari orasida; ko‘chirma bilan muallif "
             "gapi orasida.",
             102, "Vergul uyushiq bo‘laklar, undalmalar, kirish so‘z va birikmalar"),
        rule("So‘roq belgisi",
             "**So‘roq belgisi** so‘roq gap oxiriga qo‘yiladi. Matndagi so‘z yoki jumla **mujmal, noaniq** bo‘lsa, "
             "undan keyin **qavs ichida (?)** qo‘yilishi mumkin.",
             104, "So‘roq belgisi so‘roq gaplarning oxiriga qo‘yiladi"),
        rule("Undov belgisi",
             "**Undov belgisi** kuchli his-hayajonli gaplardan, buyurish, yalinish, istak gaplaridan keyin; hayajon "
             "bilan aytilgan undalma va *ha, yo‘q, xo‘p, uzr* kabi so‘z-gaplardan keyin qo‘yiladi. O‘ta kuchli "
             "hayajonda **uchtagacha** undov qo‘yiladi.",
             104, "Undov belgisi kuchli his-hayajon bilan aytilgan gaplardan"),
    ],
    examples=[
        ex("Hayajonli undalma",
           "«Ey bo‘tam! Tilingni yomon so‘zlardan saqla!» Nega ikki joyda undov?",
           ["«Ey bo‘tam» — hayajon bilan aytilgan undalma.", "«Tilingni ... saqla» — buyruq, hayajonli."],
           "ikkalasi ham undov bilan", 105, "Ey bo‘tam! Tilingni yomon so‘zlardan saqla!"),
        ex("Hazil javob",
           "«Yukni ko‘proq ortsang, ovozi o‘chadi!» Gap oxiridagi belgi nega undov?",
           ["Gap kuchli his bilan, maslahat-buyruq ohangida aytilgan."],
           "undov belgisi", 104, "Yukni ko‘proq ortsang, ovozi o‘chadi!"),
    ],
    qs=[
        ch("Tinish belgilarini o‘rgatuvchi bo‘lim qanday ataladi?",
           ["punktuatsiya", "fonetika", "leksikologiya", "orfografiya"],
           ["Punktuatsiya."],
           99, "tilshunoslik bo‘limi punktuatsiya deb nomlanadi"),
        ch("Nuqta qaysi gaplardan keyin qo‘yiladi?",
           ["his-hayajonsiz darak, buyruq va atov gaplardan", "faqat so‘roq gaplardan", "undov gaplardan",
            "faqat undalmadan"],
           ["Hayajonsiz darak, buyruq, atov gaplardan."],
           101, "his-hayajonsiz aytilgan darak, buyruq gaplar, atov gaplardan so‘ng qo‘yiladi"),
        ch("Vergul qaysi bo‘laklarni ajratadi?",
           ["uyushiq bo‘lak, undalma, kirish so‘z, ajratilgan bo‘lak", "faqat ega va kesimni",
            "faqat gap oxirini", "faqat iqtibosni"],
           ["Shular orasida vergul."],
           102, "Vergul uyushiq bo‘laklar, undalmalar, kirish so‘z va birikmalar"),
        ch("«Ha, yo‘q, rahmat, xo‘sh, xayr» kabi so‘zlardan keyin odatda qaysi belgi qo‘yiladi?",
           ["vergul", "nuqtali vergul", "ikki nuqta", "qavs"],
           ["Vergul (hayajon bo‘lsa — undov)."],
           102, "ha, yo‘q, rahmat, xo‘sh, qani, xayr, ofarin, salom"),
        ch("Qo‘shma gap tarkibidagi sodda gaplar orasida ko‘pincha qaysi belgi qo‘yiladi?",
           ["vergul", "nuqta", "qo‘shtirnoq", "ko‘p nuqta"],
           ["Vergul."],
           102, "Qo‘shma gaplarni tashkil qilgan sodda gaplar orasida"),
        ch("So‘roq belgisi qayerga qo‘yiladi?",
           ["so‘roq gap oxiriga", "darak gap oxiriga", "undalmadan keyin", "har gap boshiga"],
           ["So‘roq gap oxiriga."],
           104, "So‘roq belgisi so‘roq gaplarning oxiriga qo‘yiladi"),
        ch("Matndagi so‘z mujmal, noaniq bo‘lsa, undan keyin nima qo‘yilishi mumkin?",
           ["qavs ichida so‘roq belgisi", "ikki nuqta", "nuqtali vergul", "tire"],
           ["(?)"],
           104, "undan so‘ng qavs ichiga so‘roq belgisi"),
        ch("Undov belgisi qanday gaplardan keyin qo‘yiladi?",
           ["kuchli his-hayajonli gaplardan", "hayajonsiz darak gaplardan", "atov gaplardan", "so‘roq gaplardan"],
           ["Kuchli his-hayajonli gaplardan."],
           104, "Undov belgisi kuchli his-hayajon bilan aytilgan gaplardan"),
        ch("O‘ta kuchli hayajonda ketma-ket nechtagacha undov belgisi qo‘yilishi mumkin?",
           ["uchtagacha", "ikkitagacha", "beshtagacha", "faqat bitta"],
           ["Uchtagacha."],
           104, "ketma-ket uchtagacha undov belgisi"),
        ch("«Ey bo‘tam!» — undalmadan keyin nega undov belgisi qo‘yilgan?",
           ["kuchli his-hayajon bilan aytilgan", "so‘roq ma’nosi bor", "gap tugallanmagan", "iqtibos"],
           ["Hayajonli undalmadan keyin undov qo‘yiladi."],
           104, "kuchli his-hayajon bilan aytilgan undalmalar"),
    ],
)

# 15 ─ Ikki nuqta, nuqtali vergul, tire, qo‘shtirnoq, ko‘p nuqta, qavs
lesson(
    "Ikki nuqta, nuqtali vergul, tire, qo‘shtirnoq, ko‘p nuqta, qavs",
    cards=[
        rule("Ikki nuqta",
             "**Ikki nuqta**: ikkinchi qism birinchisining uzviy davomi bo‘lgan bog‘lovchisiz qo‘shma gapda; "
             "ko‘chirmadan **oldin kelgan muallif gapidan** keyin; uyushiq bo‘laklardan **oldin kelgan "
             "umumlashtiruvchi so‘zdan** keyin.",
             106, "shaklan tugallangan, lekin mazmunan keyingisi birinchisining uzviy davomi"),
        rule("Nuqtali vergul",
             "**Nuqtali vergul**: bog‘lovchisiz qo‘shma gap qismlari tugal va bir-biridan uzoqroq bo‘lsa, qiyoslansa; "
             "uyushiq bo‘laklar **guruhlanib**, ichida vergul bo‘lsa.",
             107, "o‘zaro vergullar yordamida bir-biridan ajratilganda, nuqtali vergul"),
        rule("Tire",
             "**Tire**: dialogdagi har gap boshida; **bog‘lamasiz ot kesim bilan ega** orasida; umumlashtiruvchi "
             "so‘zdan oldin; muallif gapi bilan ko‘chirma orasida; zid ma’noli bog‘lovchisiz qo‘shma gapda.",
             108, "Tire dialoglardagi har bir gapning boshida"),
        rule("Qo‘shtirnoq",
             "**Qo‘shtirnoq**: ko‘chirma gap va **iqtiboslar**; ko‘chma ma’noli, kesatiq so‘zlar; **asar, gazeta, "
             "jurnal, spektakl, kartina nomlari**.",
             109, "Iqtiboslar qo‘shtirnoq ichida yoziladi"),
        rule("Qavs va ko‘p nuqta",
             "**Qavs**: kiritma gap, remarka, izoh, nomning ikkinchi shakli. **Ko‘p nuqta**: tugallanmagan gap oxirida, "
             "matn qisqartirilganda, fikr bo‘lib-bo‘lib yoki duduqlanib aytilganda, tushirilgan so‘z o‘rnida.",
             111, "ikki xil shakli berilsa, ulardan biri qavsga olinadi"),
    ],
    examples=[
        ex("Nuqtali vergul",
           "«Foydali so‘z go‘dakdan chiqsa ham quloq sol; yomon so‘z mo‘ysafiddan chiqsa ham quloq solma.»",
           ["Ikki qism tugal fikr, bir-biriga qiyoslanmoqda.", "Shuning uchun nuqtali vergul."],
           "nuqtali vergul", 107, "Foydali so‘z go‘dakdan chiqsa ham quloq sol; yomon so‘z"),
        ex("Tire",
           "«Kitob — eng yaqin sadoqatli do‘stimiz.» Nega tire?",
           ["Kesim ot bilan ifodalangan: «do‘stimiz».", "Bog‘lama yo‘q — ega bilan kesim orasida tire."],
           "bog‘lamasiz ot kesim", 108, "eng yaqin sadoqatli do‘stimiz"),
    ],
    qs=[
        ch("Uyushiq bo‘laklardan oldin kelgan umumlashtiruvchi so‘zdan keyin qaysi belgi qo‘yiladi?",
           ["ikki nuqta", "tire", "nuqtali vergul", "qavs"],
           ["Ikki nuqta."],
           106, "uyushiq bo‘laklardan oldin kelgan umumlashtiruvchi so‘zdan keyin ishlatiladi"),
        ch("Ko‘chirma gapdan oldin kelgan muallif gapidan keyin qaysi belgi qo‘yiladi?",
           ["ikki nuqta", "nuqta", "nuqtali vergul", "ko‘p nuqta"],
           ["Ikki nuqta."],
           106, "ko‘chirma gapdan oldin kelgan muallif gapi"),
        ch("Uyushiq bo‘laklar guruhlanib, ichida vergul bo‘lsa, guruhlar orasiga nima qo‘yiladi?",
           ["nuqtali vergul", "tire", "ikki nuqta", "nuqta"],
           ["Nuqtali vergul."],
           107, "o‘zaro vergullar yordamida bir-biridan ajratilganda, nuqtali vergul"),
        ch("«Foydali so‘z go‘dakdan chiqsa ham quloq sol ... yomon so‘z mo‘ysafiddan chiqsa ham quloq solma.» "
           "Qismlar orasidagi belgi qaysi?",
           ["nuqtali vergul", "ikki nuqta", "qavs", "so‘roq"],
           ["Nuqtali vergul."],
           107, "Foydali so‘z go‘dakdan chiqsa ham quloq sol; yomon so‘z"),
        ch("Bog‘lamasiz ot kesim bilan ega orasiga qaysi belgi qo‘yiladi?",
           ["tire", "vergul", "ikki nuqta", "qo‘shtirnoq"],
           ["Tire."],
           108, "bog‘lamasiz qo‘llangan ot kesim bilan ega orasida"),
        ch("Dialogdagi har bir gap boshida qaysi belgi qo‘yiladi?",
           ["tire", "qo‘shtirnoq", "ikki nuqta", "ko‘p nuqta"],
           ["Tire."],
           108, "Tire dialoglardagi har bir gapning boshida"),
        ch("Iqtiboslar qanday yoziladi?",
           ["qo‘shtirnoq ichida", "qavs ichida", "tire bilan", "ko‘p nuqta bilan"],
           ["Qo‘shtirnoq ichida."],
           109, "Iqtiboslar qo‘shtirnoq ichida yoziladi"),
        ch("Asar, gazeta, jurnal nomlari qanday yoziladi?",
           ["qo‘shtirnoq ichida", "qavs ichida", "katta harflar bilan, belgisiz", "tire bilan"],
           ["Qo‘shtirnoq ichida."],
           109, "Badiiy asarlar, gazeta, jurnal, musiqa asarlari"),
        ch("Kiritma gap va remarkalar qaysi belgi ichiga olinadi?",
           ["qavs", "qo‘shtirnoq", "tire", "nuqtali vergul"],
           ["Qavs."],
           111, "Kiritma gaplar, remarkalar, izoh ma‘nosidagi"),
        ch("Mazmunan tugallanmay qolgan gap oxiriga nima qo‘yiladi?",
           ["ko‘p nuqta", "nuqta", "nuqtali vergul", "ikki nuqta"],
           ["Ko‘p nuqta."],
           111, "Mazmunan tugallanmay qolgan gaplar oxirida"),
    ],
)

# 16 ─ Ish qog‘ozlari: rasmiy uslub, ariza, tushuntirish xati
lesson(
    "Ish qog‘ozlari: rasmiy uslub, ariza, tushuntirish xati",
    cards=[
        rule("Rasmiy uslub",
             "Muayyan nutqiy **qolip** va qat’iy odat tusiga kirgan shakllarga ega uslub — **rasmiy uslub**. "
             "**Ariza, bildirishnoma, tilxat, tushuntirish xati, bayonnoma, ishonchnoma** shu uslubda yoziladi.",
             116, "Ariza, bildirishnoma, tilxat, tushuntirish xati, bayonnoma"),
        card("Ariza",
             "Kimga (lavozimi, ismi — jo‘nalish kelishigida), kimdan (-dan), hujjat nomi — **ARIZA**, so‘rov "
             "(«...so‘rayman»), sana va imzo.",
             117, "Meni ingliz tili chuqurlashtirilib"),
        card("Tushuntirish xati",
             "Sababni bayon qiladi: «Men onamning qattiq betobligi tufayli ... kela olmadim». Hujjat ilova qilinsa, "
             "**Ilova:** deb yoziladi; so‘ng sana va imzo.",
             117, "Men onamning qattiq betobligi tufayli"),
    ],
    examples=[
        ex("Tushuntirish xati qismlari",
           "Karimjon Salimovning tushuntirish xati qanday qismlardan iborat?",
           ["Kimga: maktab direktoriga. Kimdan: 9-sinf o‘quvchisidan.", "Nomi, sabab bayoni, va’da.",
            "Ilova, sana, imzo."],
           "kimga, kimdan, nomi, matn, ilova, sana, imzo", 117, "Qoldirgan darslarimni o‘zlashtirib olishga"),
    ],
    qs=[
        ch("Qolip va qat’iy shakllarga ega nutq uslubi qaysi?",
           ["rasmiy uslub", "badiiy uslub", "so‘zlashuv uslubi", "publitsistik uslub"],
           ["Rasmiy uslub."],
           116, "rasmiy uslub sanaladi"),
        ch("Qaysi hujjat rasmiy uslubda yoziladi?",
           ["ariza", "she’r", "ertak", "hikoya"],
           ["Ariza — rasmiy hujjat."],
           116, "Ariza, bildirishnoma, tilxat, tushuntirish xati, bayonnoma"),
        ch("Namunadagi arizada o‘quvchi nimani so‘raydi?",
           ["ingliz tili chuqur o‘qitiladigan sinfga o‘tkazishni", "ta’til berishni", "kitob olishni",
            "baho o‘zgartirishni"],
           ["9-«A» sinfiga o‘tkazishni."],
           117, "Meni ingliz tili chuqurlashtirilib"),
        ch("Namunadagi ariza kimga yozilgan?",
           ["maktab direktoriga", "sinf rahbariga", "ota-onasiga", "sinfdoshiga"],
           ["Direktor K. Komilovga."],
           117, "maktabi direktori K.Komilovga"),
        ch("Tushuntirish xatida qo‘shilgan hujjat qanday belgilanadi?",
           ["Ilova:", "Taklif:", "Xulosa:", "Izoh:"],
           ["«Ilova:»"],
           117, "Ilova: Onamning kasalligi haqidagi"),
        ch("Karimjon tushuntirish xatida darsga kelmaganini nima bilan izohlaydi?",
           ["onasining qattiq betobligi", "o‘zining safari", "to‘y", "ob-havo"],
           ["Onasining betobligi."],
           117, "Men onamning qattiq betobligi tufayli"),
    ],
)

sys.exit(finish())
