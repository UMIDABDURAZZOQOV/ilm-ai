"""Ona tili 1-sinf, 1-qism, 27–32-mavzular: So‘z, gap, tinish belgilari, matn (PDF 71–90)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g1-p1", 4, "So‘z, gap va tinish belgilari", "grade1/g1p1-ch04-soz-gap.json", first=9)

# 9 ─ So‘z va gap
lesson(
    "So‘z va gap",
    cards=[
        rule("So‘z",
             "So‘z — nimanidir **ifodalash** uchun xizmat qiladigan **eng kichik nutq vositasi**.",
             71, "eng kichik nutq vositasi"),
        rule("Gap",
             "Gap **tugallangan fikr** bildiradi va **so‘zlardan** tuziladi. Gapdagi **birinchi so‘z bosh harf** bilan "
             "yoziladi: *Kitobdan yaxshi do‘st yo‘q.*",
             76, "Gapdagi birinchi so‘z bosh harf bilan yoziladi"),
    ],
    examples=[
        ex("Gap tuzish",
           "So‘zlardan gap tuzing: do‘st, yaxshi, kitobdan, yo‘q.",
           ["Fikr tugallansin.", "Birinchi so‘z — bosh harf bilan."],
           "Kitobdan yaxshi do‘st yo‘q.", 76, "Kitobdan yaxshi do‘st yo‘q"),
    ],
    qs=[
        ch("Eng kichik nutq vositasi nima?",
           ["so‘z", "gap", "matn", "kitob"],
           ["So‘z."],
           71, "eng kichik nutq vositasi"),
        ch("Gap nimadan tuziladi?",
           ["so‘zlardan", "matnlardan", "rasmlardan", "raqamlardan"],
           ["So‘zlardan."],
           76, "Gap tugallangan fikrni bildiradi"),
        ch("Gapdagi birinchi so‘z qanday yoziladi?",
           ["bosh harf bilan", "kichik harf bilan", "qavs ichida", "chiziqcha bilan"],
           ["Bosh harf."],
           76, "Gapdagi birinchi so‘z bosh harf bilan yoziladi"),
        ch("Qaysi gap to‘g‘ri yozilgan?",
           ["Kitobdan yaxshi do‘st yo‘q.", "kitobdan yaxshi do‘st yo‘q.", "Kitobdan yaxshi do‘st yo‘q",
            "kitobdan Yaxshi do‘st yo‘q."],
           ["Bosh harf va nuqta."],
           76, "Kitobdan yaxshi do‘st yo‘q"),
        ch("Qaysi biri gap?",
           ["Bolalar bog‘da o‘ynadi.", "bog‘da", "bolalar", "o‘ynadi bog‘da"],
           ["Tugallangan fikr."],
           76, "Gap tugallangan fikrni bildiradi"),
    ],
)

# 10 ─ Tinish belgilari; matn
lesson(
    "Gap oxirida tinish belgilari. Matn",
    cards=[
        rule("Nuqta (.)",
             "**Xabar** bildirgan gap oxiriga **nuqta** qo‘yiladi: *Tong otdi.*",
             81, "Xabar, darak mazmunini bildirgan gaplar oxiriga nuqta"),
        rule("So‘roq belgisi (?)",
             "**So‘roq** bildirgan gap oxiriga **so‘roq belgisi**: *Tong otdimi?*",
             81, "So‘roq mazmunini bildirgan gaplar oxiriga so‘roq belgisi"),
        rule("Undov belgisi (!)",
             "**His-hayajon** bildirgan gap oxiriga **undov belgisi**: *Tong otdi!*",
             81, "His-hayajon mazmundagi"),
        rule("Vergul (,)",
             "Vergul — **eng qisqa to‘xtash** (pauza): *Bog‘da olma, shaftoli, uzum, nok pishdi.*",
             83, "eng qisqa (pauza) to‘xtashni bildiradi"),
        card("Matn",
             "Ertak, topishmoq, maqol, matal, hikoya va she’r — hammasi **matn**.",
             85, "Barcha ertak, topishmoq, maqol, matal, hikoya va she‘rlar matn hisoblanadi"),
    ],
    examples=[
        ex("Belgini tanlash",
           "«Sen maktabga bording___» — oxiriga qaysi belgi?",
           ["Bu — savol.", "So‘roq belgisi."],
           "?", 81, "So‘roq mazmunini bildirgan gaplar oxiriga so‘roq belgisi"),
    ],
    qs=[
        ch("Xabar bildirgan gap oxiriga nima qo‘yiladi?",
           ["nuqta", "so‘roq belgisi", "undov belgisi", "vergul"],
           ["Nuqta."],
           81, "Xabar, darak mazmunini bildirgan gaplar oxiriga nuqta"),
        ch("«Tong otdimi» — oxiriga qaysi belgi?",
           ["?", ".", "!", ","],
           ["So‘roq."],
           81, "So‘roq mazmunini bildirgan gaplar oxiriga so‘roq belgisi"),
        ch("Hayajon bilan aytilgan gap oxiriga nima qo‘yiladi?",
           ["undov belgisi", "nuqta", "vergul", "chiziqcha"],
           ["Undov."],
           81, "His-hayajon mazmundagi"),
        ch("Vergul nimani bildiradi?",
           ["eng qisqa to‘xtashni", "gap tugaganini", "savolni", "hayajonni"],
           ["Qisqa pauza."],
           83, "eng qisqa (pauza) to‘xtashni bildiradi"),
        ch("«Bog‘da olma___ shaftoli___ uzum pishdi» — bo‘sh joylarga nima qo‘yiladi?",
           ["vergul", "nuqta", "so‘roq belgisi", "undov belgisi"],
           ["Sanalganda vergul."],
           83, "Bog‘da olma, shaftoli, uzum, nok pishdi"),
        ch("Gaplar bir-biridan qanday belgilar bilan ajratiladi?",
           ["nuqta, so‘roq yoki undov belgisi", "faqat vergul", "qavs", "tutuq belgisi"],
           [". ? !"],
           83, "Yozma nutqda bitta gap ikkinchi gapdan nuqta"),
        ch("Ertak va she’r nima hisoblanadi?",
           ["matn", "harf", "tovush", "bo‘g‘in"],
           ["Matn."],
           85, "Barcha ertak, topishmoq, maqol, matal, hikoya va she‘rlar matn hisoblanadi"),
    ],
)

sys.exit(finish())
