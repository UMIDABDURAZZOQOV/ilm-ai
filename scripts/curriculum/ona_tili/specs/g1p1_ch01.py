"""Ona tili 1-sinf, 1-qism, 1–7-mavzular: Ona tili, matn, nutq, tovush va harf (PDF 7–26)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g1-p1", 1, "Ona tili, nutq, tovush va harf", "grade1/g1p1-ch01-nutq-tovush-harf.json", first=1)

# 1 ─ Ona tili; matn va gap
lesson(
    "Ona tili. Matn va gap",
    cards=[
        rule("Ona tilim",
             "O‘zbek tili — **mening ona tilim**. O‘zbek tili — O‘zbekiston Respublikasining **davlat tili**.",
             7, "Respublikasining davlat tili"),
        rule("Gap",
             "Har bir gap **tugallangan fikr** bildiradi. Gapdagi so‘zlar ma’no jihatdan bir-biriga bog‘lanadi.",
             9, "Har bir gap biror tugallangan fikrni ifodalaydi"),
        rule("Matn",
             "Matn **gaplardan** tuziladi. Ma’nosi bog‘langan **ikki yoki undan ortiq gap** — matn.",
             9, "Mazmunan bog‘langan ikki yoki undan ortiq gap matn deyiladi"),
    ],
    examples=[
        ex("Matnmi yoki gapmi?",
           "«Quyosh chiqdi. Qorlar erib ketdi. Chumchuqlar chirqilladi.» Bu nima?",
           ["Uchta gap bor.", "Gaplar bir mavzuda bog‘langan."],
           "matn", 9, "Mazmunan bog‘langan ikki yoki undan ortiq gap matn deyiladi"),
    ],
    qs=[
        ch("O‘zbekiston Respublikasining davlat tili qaysi?",
           ["o‘zbek tili", "ingliz tili", "rus tili", "turk tili"],
           ["O‘zbek tili."],
           7, "Respublikasining davlat tili"),
        ch("Matn nimadan tuziladi?",
           ["gaplardan", "faqat harflardan", "rasmlardan", "raqamlardan"],
           ["Gaplardan."],
           9, "Matn gaplardan tuziladi"),
        ch("Matn uchun kamida nechta bog‘langan gap kerak?",
           ["ikkita", "bitta", "o‘nta", "gap kerak emas"],
           ["Ikki yoki undan ortiq."],
           9, "Mazmunan bog‘langan ikki yoki undan ortiq gap matn deyiladi"),
        ch("Gap nimani bildiradi?",
           ["tugallangan fikrni", "bitta harfni", "bitta tovushni", "hech narsani"],
           ["Tugallangan fikr."],
           9, "Har bir gap biror tugallangan fikrni ifodalaydi"),
        ch("Qaysi biri gap?",
           ["Ertalab quyosh chiqdi.", "quyosh", "ertalab", "chiqdi quyosh ertalab va"],
           ["Tugallangan fikr bor."],
           9, "Har bir gap biror tugallangan fikrni ifodalaydi"),
    ],
)

# 2 ─ Til va nutq
lesson(
    "Til va nutq: og‘zaki va yozma nutq",
    cards=[
        rule("Nutq faqat insonda",
             "Yer yuzida ko‘p tirik mavjudot yashaydi, lekin **faqat inson** nutqqa ega.",
             11, "Ulardan faqat insongina nutqqa ega"),
        rule("Og‘zaki nutq",
             "Biz **eshitadigan** va **gapiradigan** nutq. «Og‘zaki» so‘zi **og‘iz** so‘zidan olingan.",
             12, "bu biz eshitayotgan yoki talaffuz qilayotgan nutq"),
        rule("Yozma nutq",
             "Biz **o‘qiydigan** va **yozadigan** nutq. Yozishda **harflar** va yozma belgilardan foydalanamiz.",
             12, "bu biz o‘qiydigan yoki yozadigan nutq"),
    ],
    examples=[
        ex("Qanday nutq?",
           "Onam menga ertak aytib berdi. Bu qanday nutq?",
           ["Ertakni eshitdim.", "Eshitilgan nutq — og‘zaki."],
           "og‘zaki nutq", 12, "bu biz eshitayotgan yoki talaffuz qilayotgan nutq"),
    ],
    qs=[
        ch("Kim nutqqa ega?",
           ["faqat inson", "barcha hayvonlar", "qushlar", "baliqlar"],
           ["Faqat inson."],
           11, "Ulardan faqat insongina nutqqa ega"),
        ch("Do‘stingiz bilan gaplashsangiz — bu qanday nutq?",
           ["og‘zaki nutq", "yozma nutq", "nutq emas", "rasm"],
           ["Gapirish va eshitish — og‘zaki."],
           12, "bu biz eshitayotgan yoki talaffuz qilayotgan nutq"),
        ch("Kitob o‘qisangiz — bu qanday nutq?",
           ["yozma nutq", "og‘zaki nutq", "qo‘shiq", "o‘yin"],
           ["O‘qish va yozish — yozma."],
           12, "bu biz o‘qiydigan yoki yozadigan nutq"),
        ch("«Og‘zaki» so‘zi qaysi so‘zdan olingan?",
           ["og‘iz", "qo‘l", "ko‘z", "quloq"],
           ["Og‘iz."],
           12, "degan so‘zdan olingan bolib"),
        ch("Yozishda nimadan foydalanamiz?",
           ["harflar va yozma belgilardan", "faqat ovozdan", "faqat qo‘l harakatidan", "hech nimadan"],
           ["Harflar."],
           12, "Yozishda biz harflar va yozma belgilardan foydalanamiz"),
    ],
)

# 3 ─ Tovush va harf; alifbo
lesson(
    "Tovush va harf. O‘zbek alifbosi",
    cards=[
        rule("Tovush",
             "Tovushni **aytamiz va eshitamiz**. O‘zbek tilida **30 ta tovush** bor. So‘zlar tovushlardan iborat.",
             15, "Tovushlarni talaffuz qilamiz va eshitamiz"),
        rule("Harf",
             "Harfni **yozamiz, ko‘ramiz va o‘qiymiz**. O‘zbek tilida **29 ta harf** bor. Har bir tovush ma’lum harf "
             "bilan ifodalanadi.",
             19, "Biz harflarni yozamiz, ko‘ramiz va o‘qiymiz"),
        rule("Bitta tovush — yangi so‘z",
             "So‘zda bitta tovushni o‘zgartirsak, **ma’no o‘zgaradi** yoki yangi so‘z chiqadi: *non — nok*, *tosh — tol*.",
             17, "u holda so‘zning ma‘nosi o‘zgaradi"),
        rule("Alifbo",
             "Alifbo — harflarning **ma’lum tartibdagi** ketma-ketligi. Unda 29 ta harf: **3 ta harf birikmasi** "
             "(ch, sh, ng) va **1 ta tutuq belgisi** (‘) bor.",
             22, "Unda 3 ta (ch, sh, ng) harf birikmasi, 1 ta tutuq belgisi"),
    ],
    examples=[
        ex("Yangi so‘z",
           "«tosh» so‘zidagi «sh» ni «l» ga almashtiring.",
           ["Bitta tovush o‘zgardi.", "Yangi so‘z chiqdi."],
           "tol", 17, "u holda so‘zning ma‘nosi o‘zgaradi"),
    ],
    qs=[
        ch("O‘zbek tilida nechta tovush bor?",
           ["30 ta", "29 ta", "26 ta", "33 ta"],
           ["30 ta."],
           15, "tilida 30 ta tovush bor"),
        ch("O‘zbek tilida nechta harf bor?",
           ["29 ta", "30 ta", "24 ta", "33 ta"],
           ["29 ta."],
           19, "tilida 29 ta harf bor"),
        ch("Tovushni nima qilamiz?",
           ["aytamiz va eshitamiz", "yozamiz", "chizamiz", "o‘chiramiz"],
           ["Aytamiz va eshitamiz."],
           15, "Tovushlarni talaffuz qilamiz va eshitamiz"),
        ch("Harfni nima qilamiz?",
           ["yozamiz, ko‘ramiz, o‘qiymiz", "faqat eshitamiz", "faqat aytamiz", "hidlaymiz"],
           ["Yozamiz va o‘qiymiz."],
           19, "Biz harflarni yozamiz, ko‘ramiz va o‘qiymiz"),
        ch("Qaysi biri harf birikmasi?",
           ["sh", "s", "a", "b"],
           ["ch, sh, ng — harf birikmalari."],
           22, "Unda 3 ta (ch, sh, ng) harf birikmasi, 1 ta tutuq belgisi"),
        ch("«non» so‘zidagi «n» ni oxirida «k» ga almashtirsak, qanday so‘z chiqadi?",
           ["nok", "non", "kon", "nos"],
           ["Bitta tovush o‘zgardi — yangi so‘z."],
           17, "u holda so‘zning ma‘nosi o‘zgaradi"),
        ch("Alifboda nechta tutuq belgisi bor?",
           ["1 ta", "3 ta", "29 ta", "yo‘q"],
           ["Bitta: (‘)."],
           22, "Unda 3 ta (ch, sh, ng) harf birikmasi, 1 ta tutuq belgisi"),
    ],
)

sys.exit(finish())
