"""Ona tili 10-sinf, X bob: Tabiat va inson (PDF 170–190)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 10, "Tabiat va inson", "grade10/g10-ch10-tabiat-va-inson.json", first=21)

# 21 ─ Matnni qisqartirish va kengaytirish
lesson(
    "Matnni qisqartirish va kengaytirish",
    cards=[
        rule("Qisqartirish usullari",
             "Ikki usul: 1) **tahrirlash** orqali; 2) mazmunni **ixcham qayta yozish**. Avval matn **maqsadi, g‘oyasi** "
             "aniqlanadi.",
             172, "Matnni qisqartirish ikki xil usulda amalga oshiriladi"),
        rule("Qanday qisqartiriladi",
             "Uyushiq bo‘lak, kiritma, ilova **tushiriladi**; birikma → **sinonim so‘z**; yoyiq → **yig‘iq**, qo‘shma → "
             "**sodda** gap; ko‘chirma → **o‘zlashtirma**; takror tushiriladi; badiiy ifoda **soddalashtiriladi**.",
             172, "yoyiq gaplar yig‘iq gaplarga, qo‘shma gaplar esa sodda gaplarga aylantiriladi"),
        rule("Qanday kengaytiriladi",
             "Avval **maqsad va g‘oya** aniqlanadi. So‘ng: kiritma, izoh, **lirik chekinish**; **maqol, ibora, sitata**; "
             "yig‘iq → **yoyiq**, sodda → **qo‘shma**, o‘zlashtirma → **ko‘chirma**; ritorik so‘roq, murojaat, undov.",
             187, "yig‘iq gaplarni yoyiq gaplarga, sodda gaplarni qo‘shma gaplarga"),
        card("Til sandig‘i: Unutilgan so‘zlar",
             "O‘rnini chet so‘z egallagan o‘zbekcha so‘zlar: **im** — parol, **archi** — sumka, **utug** — dazmol, "
             "**ulatu** — dastro‘mol.",
             176, "hozirda uning o‘rnini boshqa tildan o‘zlashgan so‘zlar egallagan"),
    ],
    examples=[
        ex("Qisqartirish namunasi",
           "«ifloslanish radiusi 40 kilometrgacha bo‘lishi mumkin» → qisqasi?",
           ["kilometr → km.", "«bo‘lishi mumkin» → «bo‘ladi»."],
           "radiusi 40 kmgacha bo‘ladi", 174, "yaqin atrofdagi tuproqlarning ifloslanish radiusi 40 kmgacha bo‘ladi"),
        ex("Kengaytirish",
           "«Daraxt ekaylik» gapini qanday kengaytirish mumkin?",
           ["Murojaat va sabab qo‘shiladi.", "Maqol bilan boyitiladi."],
           "Do‘stlar, daraxt ekaylik: «Bir tup daraxt — ming yil soya»", 187,
           "mazmunga mos maqollar, ibora, hikmatli so‘z va sitatalar"),
    ],
    qs=[
        ch("Matnni qisqartirish necha usulda amalga oshiriladi?",
           ["ikki", "bir", "uch", "besh"],
           ["Tahrirlash va ixcham qayta yozish."],
           172, "Matnni qisqartirish ikki xil usulda amalga oshiriladi"),
        ch("Qisqartirishdan oldin dastlab nima aniqlanadi?",
           ["matnning maqsadi, g‘oyasi", "so‘zlar soni", "muallif yoshi", "sarlavha shrifti"],
           ["Maqsad va g‘oya."],
           172, "Dastlab matnning maqsadi, g‘oyasi aniqlanadi"),
        ch("Qisqartirishda qo‘shma gaplar nimaga aylantiriladi?",
           ["sodda gaplarga", "ko‘chirma gaplarga", "savol gaplarga", "o‘zgarmaydi"],
           ["Sodda gaplarga."],
           172, "qo‘shma gaplar esa sodda gaplarga aylantiriladi"),
        ch("Qisqartirishda ko‘chirma gaplar nima bilan almashtiriladi?",
           ["o‘zlashtirma gaplar", "dialog", "she’r", "savol"],
           ["O‘zlashtirma."],
           172, "ko‘chirma gaplar o‘zlashma gaplar bilan almashtiriladi"),
        ch("Qisqartirishda nimalar qisqartiriladi?",
           ["uyushiq bo‘laklar, kiritmalar, ilovalar", "ega va kesim", "sarlavha", "asosiy fikr"],
           ["Qo‘shimcha unsurlar."],
           172, "gaplardagi uyushiq bo‘laklar, kiritmalar, ilovalar, eslatmalar qisqartiriladi"),
        ch("Kengaytirishda sodda gaplar nimaga aylantiriladi?",
           ["qo‘shma gaplarga", "so‘z birikmasiga", "yig‘iq gaplarga", "o‘zgarmaydi"],
           ["Qo‘shma gaplarga."],
           187, "sodda gaplarni qo‘shma gaplarga"),
        ch("Kengaytirishda nimalar qo‘shiladi?",
           ["maqol, ibora, hikmatli so‘z, sitata", "faqat raqamlar", "faqat qisqartmalar", "hech narsa"],
           ["Maqol, ibora, sitata."],
           187, "mazmunga mos maqollar, ibora, hikmatli so‘z va sitatalar"),
        ch("Kengaytirishda qaysi stilistik usullar qo‘llanadi?",
           ["ritorik so‘roq, murojaat, undov", "faqat qisqartma", "faqat atama", "faqat raqam"],
           ["Ritorik so‘roq va boshqalar."],
           187, "turli stilistik usullar, ritorik so‘roq, murojaat, undovlar qo‘llanadi"),
        ch("Kengaytirishda matnga qanday unsurlar kiritiladi?",
           ["kiritma, izoh, lirik chekinish", "faqat jadval", "faqat sarlavha", "hech narsa"],
           ["Kiritma, izoh, lirik chekinish."],
           187, "matn mazmuniga mos kiritma, ilova, izoh, eslatma, lirik chekinishlar kiritiladi"),
        ch("«Im» so‘zining hozirgi muqobili qaysi?",
           ["parol", "sumka", "dazmol", "dastro‘mol"],
           ["Parol."],
           176, "hozirda uning o‘rnini boshqa tildan o‘zlashgan so‘zlar egallagan"),
    ],
)

# 22 ─ Tushunish omillari, muloqot, talaffuzi farqli qo‘shimchalar
lesson(
    "Tushunish, muloqot va talaffuzi farqli qo‘shimchalar",
    cards=[
        rule("Tushunishga ta’sir etuvchi omillar",
             "**Tushunish** — gap, harakat, ishoraning asl mazmunini anglash. Omillar: 1) **til birliklari** ifodasi "
             "(o‘rinli, to‘g‘ri so‘z; og‘zaki nutqda **imo-ishora**, yuz harakati); 2) **tushunuvchining xususiyatlari** "
             "(mavzudan xabardorligi).",
             179, "biror gap, ish-harakat, imo-ishora va shu kabilarning ma‘no-mazmunini anglamoq"),
        rule("Nutqiy vaziyatda muloqot",
             "Bir fikr suhbatdoshning **yoshi, jinsi**, vaziyatiga qarab **turli shaklda** aytiladi: katta-kichik, tanish-"
             "notanish bilan muloqot farq qiladi.",
             183, "bir mazmundagi fikrni suhbatdoshning yoshi, jinsi, nutq vaziyatidan kelib turli ifoda shakllarida"),
        rule("Talaffuzi farqli qo‘shimchalar",
             "1) **u** li bir bo‘g‘inli so‘zga **-ir, -il, -ib** qo‘shilsa, -ur, -ul, -ub aytilsa ham **i** yoziladi: "
             "*tushirmoq, tug‘ilmoq, urinmoq, uzib*. 2) **-yap** undoshdan keyin -ayap aytilsa ham **-yap** yoziladi: "
             "*kelyapti, boryapman*.",
             183, "-ur, -ul, -ub tarzida talaffuz qilinsa-da, yozuvda asliga muvofiq yoziladi"),
    ],
    examples=[
        ex("To‘g‘ri yozish",
           "[borayapman] qanday yoziladi?",
           ["Undosh bilan tugagan fe’l: bor-.", "-yap yoziladi."],
           "boryapman", 183, "-ayap holida talaffuz qilinsa ham, -yap yoziladi"),
        ex("Xulosaga shoshilmaslik",
           "Suhbatdosh gapini noto‘g‘ri tushunmaslik uchun nima qilish kerak?",
           ["O‘z muhitidan kelib chiqib baho bermaslik.", "Vaziyatni to‘la o‘rganib, keyin xulosa."],
           "vaziyatni to‘la o‘rganib, keyin xulosa qilish", 179,
           "vaziatni to‘la o‘rganib, keyin xulosaga kelishi turli ko‘ngilxiraliklarning oldini oladi"),
    ],
    qs=[
        ch("Tushunish nima?",
           ["gap, harakat, ishoraning asl mazmunini anglash", "matnni yodlash", "ovoz chiqarib o‘qish",
            "tez gapirish"],
           ["Asl mazmunni anglash."],
           179, "biror gap, ish-harakat, imo-ishora va shu kabilarning ma‘no-mazmunini anglamoq"),
        ch("Tushunishga ta’sir etuvchi omillar nechta guruhga bo‘linadi?",
           ["ikki", "bir", "uch", "to‘rt"],
           ["Til birliklari va tushunuvchi xususiyatlari."],
           179, "tushunuvchilarning xususiyatlari bilan bog‘liq omillar"),
        ch("Og‘zaki nutqda tushunishga yana nima ta’sir etadi?",
           ["imo-ishora, yuz, qo‘l harakatlari", "qog‘oz rangi", "shrift", "hech narsa"],
           ["Imo-ishoralar."],
           179, "og‘zaki nutda imo-ishoralar, tana, ko‘z, qo‘l, yuz harakatlari ham ta‘siri etadi"),
        ch("Ko‘ngilxiraliklarning oldini olish uchun nima qilish kerak?",
           ["vaziyatni to‘la o‘rganib, keyin xulosa qilish", "darhol javob berish", "gapni bo‘lish",
            "faqat o‘z fikrini aytish"],
           ["Avval o‘rganish."],
           179, "vaziatni to‘la o‘rganib, keyin xulosaga kelishi"),
        ch("Muloqotda fikr nimaga qarab turli shaklda aytiladi?",
           ["suhbatdoshning yoshi, jinsi, vaziyatga", "ob-havoga", "kun vaqtiga", "faqat mavzuga"],
           ["Yosh, jins, vaziyat."],
           183, "bir mazmundagi fikrni suhbatdoshning yoshi, jinsi, nutq vaziyatidan"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["tushirmoq", "tushurmoq", "tushirmok", "tusharmoq"],
           ["-ir yoziladi."],
           183, "-ur, -ul, -ub tarzida talaffuz qilinsa-da, yozuvda asliga muvofiq yoziladi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["tug‘ilmoq", "tug‘ulmoq", "tug‘lmoq", "tuqilmoq"],
           ["-il yoziladi."],
           183, "Tarkibida [u] unlisi ishtirok etgan bir bo‘ginli so‘zlarga -ir, -il, -ib"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["urinmoq", "urunmoq", "urinmok", "uronmoq"],
           ["-in yoziladi."],
           183, "yozuvda asliga muvofiq yoziladi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["kelyapti", "kelayapti", "kelaypti", "kelyapdi"],
           ["-yap yoziladi."],
           183, "-ayap holida talaffuz qilinsa ham, -yap yoziladi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["boryapman", "borayapman", "boraypman", "boryabman"],
           ["-yap yoziladi."],
           183, "Hozirgi zamon -yap qo‘shimchasi undosh bilan tugagan fe‘l asoslariga qo‘shilib"),
    ],
)

sys.exit(finish())
