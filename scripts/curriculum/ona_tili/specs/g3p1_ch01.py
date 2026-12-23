"""Ona tili 3-sinf, 1-qism: Nutq, tovushlar, gap turlari, gap bo‘laklari (PDF 5–88)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g3-p1", 1, "Nutq, tovushlar va gap", "grade3/g3p1-ch01-nutq-tovush-gap.json", first=1)

# 1 ─ Nutq, matn, tovush, alifbo
lesson(
    "Nutq, matn, tovush va alifbo",
    cards=[
        rule("Nutq va matn",
             "**Nutq** — gaplar orqali bildirilgan fikr: nutq gaplardan, gap so‘zlardan tuziladi. **Matn** — nutqning "
             "**yozma shakli**; undagi gaplar mazmunan bog‘lanadi.",
             8, "Nutq gaplar orqali bildirilgan fikrdir"),
        rule("Unli va undosh",
             "**Unli** — havo erkin o‘tadi, **ovozdan** iborat, **bo‘g‘in hosil qiladi**. **Undosh** — havo **to‘siqqa** "
             "uchraydi.",
             19, "Unli tovushlar ovozdan tashkil topadi"),
        rule("Alifbo",
             "Tartib bilan berilgan harflar to‘plami — **alifbo**: **26 ta harf** va **3 ta harf birikmasi** (sh, ch, ng).",
             23, "Alifboda 26 ta harf va 3 ta harflar birikmasi (sh, ch, ng) bor"),
    ],
    examples=[
        ex("Nutq tarkibi",
           "Nutq nimadan, gap nimadan tuziladi?",
           ["Nutq — gaplardan.", "Gap — so‘zlardan."],
           "nutq — gaplardan, gap — so‘zlardan", 8, "Nutq gaplardan, gap esa so‘zlardan tashkil topadi"),
    ],
    qs=[
        ch("Nutq nima?",
           ["gaplar orqali bildirilgan fikr", "faqat harflar", "faqat rasm", "bitta tovush"],
           ["Fikr."],
           8, "Nutq gaplar orqali bildirilgan fikrdir"),
        ch("Matn nutqning qaysi shakli?",
           ["yozma", "og‘zaki", "ichki", "musiqiy"],
           ["Yozma."],
           13, "Matn nutqning yozma shaklidir"),
        ch("Matndagi gaplar qanday bo‘ladi?",
           ["mazmunan bog‘langan", "bir-biriga aloqasiz", "faqat so‘roq", "faqat bitta so‘zli"],
           ["Bog‘langan."],
           13, "Matndagi gaplar mazmun jihatdan o‘zaro bog‘lanadi"),
        ch("Qaysi tovushlar bo‘g‘in hosil qiladi?",
           ["unlilar", "undoshlar", "jarangsizlar", "hech qaysi"],
           ["Unlilar."],
           19, "Unli tovush bo‘g‘in hosil qiladi"),
        ch("Alifbo nima?",
           ["tartib bilan berilgan harflar to‘plami", "so‘zlar ro‘yxati", "gaplar to‘plami", "kitob nomi"],
           ["Harflar to‘plami."],
           23, "Tartib bilan berilgan harflar to‘plami alifbo deyiladi"),
        ch("Alifboda nechta harf birikmasi bor?",
           ["3 ta", "26 ta", "1 ta", "6 ta"],
           ["sh, ch, ng."],
           23, "Alifboda 26 ta harf va 3 ta harflar birikmasi (sh, ch, ng) bor"),
    ],
)

# 2 ─ Undoshlar imlosi va bo‘g‘in ko‘chirish
lesson(
    "Jarangli-jarangsiz undoshlar va ko‘chirish",
    cards=[
        rule("Jarangli va jarangsiz",
             "**Ovoz va shovqin**dan iborat undosh — **jarangli**; **faqat shovqin**dan — **jarangsiz**.",
             32, "faqat shovqinning o‘zidan iborat bo‘lgan undoshlar jarangsiz undoshlar deyiladi"),
        rule("So‘z oxirini tekshirish",
             "*kitob, ozod, avlod, yalpiz* oxirida jarangsiz eshitiladi. Tekshirish: **unli qo‘shamiz** — *kitob — kitobi*, "
             "*yalpiz — yalpizi*.",
             34, "kitob - kitobi, yalpiz - yalpizi"),
        rule("d, t aytilmasa ham yoziladi",
             "*baland, rost, go‘sht* — oxiridagi **d, t** aytilmasa ham **yoziladi**.",
             37, "talaffuz qilinmaydi, ammo yoziladi: baland, rost, go‘sht"),
        rule("Ko‘chirish",
             "**sh, ch, ng** ajratilmaydi: oldingi satrda qoladi (*chuch-vara, teng-dosh*) yoki birga ko‘chadi "
             "(*ko‘-ngil, de-ngiz*). **Qo‘sh undosh** ajratiladi: *kat-ta, var-rak, ma-hal-la*.",
             28, "Keyingi satrga birgalikda ko‘chiriladi: ko‘-ngil, de-ngiz"),
    ],
    examples=[
        ex("Tekshirish",
           "[ozot] — oxirida d mi, t mi?",
           ["Unli qo‘shamiz: ozodi.", "d eshitiladi."],
           "ozod", 34, "kitob, ozod, avlod, yalpiz"),
    ],
    qs=[
        ch("Faqat shovqindan iborat undosh qanday ataladi?",
           ["jarangsiz", "jarangli", "unli", "cho‘ziq"],
           ["Jarangsiz."],
           32, "faqat shovqinning o‘zidan iborat bo‘lgan undoshlar jarangsiz undoshlar deyiladi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["yalpiz", "yalpis", "yalbiz", "yalpez"],
           ["yalpizi → yalpiz."],
           34, "kitob - kitobi, yalpiz - yalpizi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["go‘sht", "go‘sh", "go‘shd", "gusht"],
           ["t aytilmasa ham yoziladi."],
           37, "talaffuz qilinmaydi, ammo yoziladi: baland, rost, go‘sht"),
        ch("«tengdosh» qanday ko‘chiriladi?",
           ["teng-dosh", "ten-gdosh", "tengd-osh", "te-ngdosh"],
           ["ng oldingi satrda qoladi."],
           28, "Oldingi satrda qoladi: chuch-vara, teng-dosh"),
        ch("«mahalla» qanday ko‘chiriladi?",
           ["ma-hal-la", "ma-ha-lla", "mah-al-la", "ma-hall-a"],
           ["Qo‘sh l ajratiladi."],
           37, "kat-ta, var-rak, ma-hal-la"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["baland", "balan", "balant", "baleand"],
           ["d yoziladi."],
           37, "talaffuz qilinmaydi, ammo yoziladi: baland, rost, go‘sht"),
    ],
)

# 3 ─ Gap turlari
lesson(
    "Darak, so‘roq, buyruq va his-hayajon gaplar",
    cards=[
        rule("Darak gap",
             "Biror voqea haqida **xabar** — **darak gap**. Oxirida ovoz pasayadi, **nuqta** qo‘yiladi.",
             49, "Biror narsa-voqea haqida xabarni bildirgan gap darak gap deyiladi"),
        rule("So‘roq gap",
             "**So‘rash** mazmunidagi gap — **so‘roq gap**; oxiriga **so‘roq belgisi**.",
             57, "So‘rash mazmunini bildirgan gaplar so‘roq gaplar deyiladi"),
        rule("Buyruq gap",
             "**Buyurish, maslahat, iltimos** — **buyruq gap**; oxiriga **nuqta**: *Bolalar, yo‘l harakati qoidalariga "
             "har doim amal qiling.*",
             54, "Buyurish, maslahat, iltimos mazmunini bildirgan gaplar buyruq gap deyiladi"),
        rule("His-hayajon gap",
             "**Kuchli his-hayajon, quvonch, ajablanish** — **his-hayajon gap**; oxiriga **undov belgisi**.",
             67, "Kuchli his-hayajon, quvonch, ajablanish bilan aytilgan gaplar his-hayajon gap deyiladi"),
    ],
    examples=[
        ex("Gap turini aniqlash",
           "«Iltimos, eshikni yoping.» — bu qanday gap?",
           ["Iltimos mazmuni bor.", "Buyruq gap, oxirida nuqta."],
           "buyruq gap", 54, "Buyurish, maslahat, iltimos mazmunini bildirgan gaplar buyruq gap deyiladi"),
    ],
    qs=[
        ch("Xabar bildirgan gap qanday ataladi?",
           ["darak gap", "so‘roq gap", "buyruq gap", "his-hayajon gap"],
           ["Darak."],
           49, "Biror narsa-voqea haqida xabarni bildirgan gap darak gap deyiladi"),
        ch("Darak gap oxirida ovoz qanday bo‘ladi?",
           ["pasayadi", "ko‘tariladi", "o‘zgarmaydi", "qichqiriladi"],
           ["Pasayadi."],
           49, "Darak gap oxirida ovoz pasayadi"),
        ch("«Yo‘l qoidalariga amal qiling.» — qanday gap?",
           ["buyruq gap", "so‘roq gap", "darak gap", "his-hayajon gap"],
           ["Buyurish."],
           54, "yo‘l harakati qoidalariga har doim amal qiling"),
        ch("Buyruq gap oxiriga nima qo‘yiladi?",
           ["nuqta", "so‘roq belgisi", "vergul", "qo‘shtirnoq"],
           ["Nuqta."],
           54, "Buyruq gapning oxiriga nuqta qo‘yiladi"),
        ch("«Qanday go‘zal kun!» — qanday gap?",
           ["his-hayajon gap", "darak gap", "so‘roq gap", "buyruq gap"],
           ["Hayajon."],
           67, "Kuchli his-hayajon, quvonch, ajablanish bilan aytilgan gaplar his-hayajon gap deyiladi"),
        ch("So‘roq gap oxiriga nima qo‘yiladi?",
           ["so‘roq belgisi", "nuqta", "undov belgisi", "vergul"],
           ["(?)"],
           57, "So‘rash mazmunini bildirgan gaplar so‘roq gaplar deyiladi"),
    ],
)

# 4 ─ Gap bo‘laklari
lesson(
    "Gap bo‘laklari: ega va kesim",
    cards=[
        rule("Gap bo‘lagi",
             "Gapda **mustaqil ma’noli** so‘z — **gap bo‘lagi**.",
             74, "Mustaqil ma‘noga ega so‘z gapning bo‘lagi deyiladi"),
        rule("Bosh va ikkinchi darajali",
             "Asosiy mazmunni beruvchilar — **bosh bo‘laklar**; uni to‘ldiruvchilar — **ikkinchi darajali**: "
             "*Bilimli bola charchashni bilmaydi* → bosh: **bola, bilmaydi**.",
             79, "Bilimli bola charchashni bilmaydi"),
        rule("Ega va kesim",
             "**Ega** — gap kim/nima haqida (tagiga **bir chiziq**). **Kesim** — ega nima qilgani (tagiga **ikki chiziq**). "
             "Ega va kesim — **gapning asosi**.",
             82, "Ega va kesim gapning bosh bo‘laklaridir"),
    ],
    examples=[
        ex("Ega va kesim",
           "«O‘quvchilar dars tayyorladi» — ega va kesim?",
           ["Kim? — o‘quvchilar (ega).", "Nima qildi? — tayyorladi (kesim)."],
           "ega: o‘quvchilar; kesim: tayyorladi", 82, "Gapning egasi nima qilganini bildirgan bo‘lak kesim deyiladi"),
    ],
    qs=[
        ch("Mustaqil ma’noli so‘z gapda nima deyiladi?",
           ["gap bo‘lagi", "bo‘g‘in", "harf", "tovush"],
           ["Gap bo‘lagi."],
           74, "Mustaqil ma‘noga ega so‘z gapning bo‘lagi deyiladi"),
        ch("Gapning bosh bo‘laklari qaysilar?",
           ["ega va kesim", "faqat ega", "faqat kesim", "barcha so‘zlar"],
           ["Ega va kesim."],
           82, "Ega va kesim gapning bosh bo‘laklaridir"),
        ch("Gap kim yoki nima haqida ekanini qaysi bo‘lak bildiradi?",
           ["ega", "kesim", "ikkinchi darajali bo‘lak", "tinish belgisi"],
           ["Ega."],
           82, "Gapning kim yoki nima haqida aytilganini bildirgan bo‘lak ega deyiladi"),
        ch("Ega nima qilganini qaysi bo‘lak bildiradi?",
           ["kesim", "ega", "sarlavha", "bo‘g‘in"],
           ["Kesim."],
           82, "Gapning egasi nima qilganini bildirgan bo‘lak kesim deyiladi"),
        ch("Eganing tagiga nechta chiziq chiziladi?",
           ["bitta", "ikkita", "uchta", "chizilmaydi"],
           ["Bitta to‘g‘ri chiziq."],
           82, "Eganing tagiga bir to‘g‘ri chiziq"),
        ch("«Bilimli bola charchashni bilmaydi» — «bilimli» qanday bo‘lak?",
           ["ikkinchi darajali", "ega", "kesim", "bo‘lak emas"],
           ["To‘ldiruvchi so‘z."],
           79, "Asosiy mazmunni to‘ldirish uchun xizmat qiladigan"),
    ],
)

sys.exit(finish())
