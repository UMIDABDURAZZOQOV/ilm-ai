"""Ona tili 2-sinf, 4-qism: Gap, nutq, suhbat va matn (PDF 5–86)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g2-p4", 1, "Gap, nutq va matn", "grade2/g2p4-ch01-gap-matn.json", first=1)

# 1 ─ Gap va gap asosi
lesson(
    "Gap va gapning asosi",
    cards=[
        rule("Gap",
             "Gap **tugallangan fikr** bildiradi, so‘zlardan tuziladi; birinchi so‘zi **bosh harf** bilan boshlanadi.",
             8, "Gapning birinchi so‘zi bosh harf bilan boshlanadi"),
        rule("Gap oxiridagi belgilar",
             "**Xabar** — nuqta (.); **so‘rash** — so‘roq belgisi (?); **kuchli his-hayajon** — undov belgisi (!).",
             11, "Gap xabar mazmunini bildirsa, oxiriga nuqta"),
        rule("Gapning asosi",
             "Gap **kim (nima)** haqida ekanini va u haqda **nima deyilganini** bildiruvchi so‘zlar — **gapning asosi**: "
             "*(Kim?) Salim koptokni (nima qildi?) tepdi.* → **Salim tepdi**.",
             20, "shu gapning asosi hisoblanadi"),
        rule("So‘zlar bog‘lanishi",
             "Gapda so‘zlar **mazmunan bog‘lanadi**; bog‘lanishni **so‘roq berib** aniqlaymiz: *(qanday?) mazali mevalar*.",
             24, "so‘roq berish yo‘li bilan aniqlash mumkin"),
    ],
    examples=[
        ex("Gap asosini topish",
           "«Muz issiqda eriydi» gapining asosi qaysi so‘zlar?",
           ["Nima haqida? — muz.", "Nima qiladi? — eriydi."],
           "muz eriydi", 20, "Muz issiqda (nima qiladi?) eriydi"),
    ],
    qs=[
        ch("Gapning birinchi so‘zi qanday yoziladi?",
           ["bosh harf bilan", "kichik harf bilan", "qavsda", "chiziqcha bilan"],
           ["Bosh harf."],
           8, "Gapning birinchi so‘zi bosh harf bilan boshlanadi"),
        ch("So‘rash mazmunidagi gap oxiriga nima qo‘yiladi?",
           ["so‘roq belgisi", "nuqta", "undov belgisi", "vergul"],
           ["(?)"],
           11, "Gap so‘rash mazmunini bildirsa, oxiriga so‘roq belgisi"),
        ch("Kuchli hayajon bilan aytilgan gap oxiriga nima qo‘yiladi?",
           ["undov belgisi", "nuqta", "so‘roq belgisi", "vergul"],
           ["(!)"],
           11, "Gap kuchli his-hayajon bilan aytilsa, oxiriga undov belgisi"),
        ch("«Salim koptokni tepdi» gapining asosi qaysi?",
           ["Salim tepdi", "koptokni tepdi", "Salim koptokni", "faqat Salim"],
           ["Kim? Nima qildi?"],
           20, "Salim koptokni (nima qildi?) tepdi"),
        ch("«Oshpaz taom pishiradi» gapi kim haqida?",
           ["oshpaz", "taom", "pishiradi", "hech kim"],
           ["Kim? — oshpaz."],
           14, "Gap kim (kimlar) yoki nima (nimalar) haqida aytiladi"),
        ch("«mazali mevalar» — «mazali» so‘ziga qanday so‘roq beriladi?",
           ["qanday?", "kim?", "nima qiladi?", "nechta?"],
           ["Belgi — qanday?"],
           24, "(qanday?) mazali mevalar"),
    ],
)

# 2 ─ Nutq, suhbat, matn
lesson(
    "Nutq, suhbat va matn",
    cards=[
        rule("Nutq nima uchun kerak",
             "Nutq kishilarga **xabar berish** yoki **so‘rash** uchun kerak.",
             33, "Nutq kishilarga shaxs va narsa haqida xabar berish yoki so‘rash uchun kerak"),
        rule("Suhbat",
             "**Ikki yoki undan ortiq** odamning o‘zaro so‘zlashuvi — **suhbat**.",
             41, "Ikki yoki undan ortiq odamning o‘zaro so‘zlashuvi suhbat deb ataladi"),
        rule("Matn",
             "Mazmunan bog‘langan **ikki yoki undan ortiq gap** — **matn**. Matnga **sarlavha** qo‘yish mumkin.",
             52, "Matnga sarlavha qo‘yish mumkin"),
        rule("Kalit so‘zlar",
             "Matndagi **eng muhim** so‘zlar — **kalit so‘zlar**: kalit qulfni ochgandek, ular matn mazmunini ochadi.",
             57, "Matndagi eng muhim so‘zlarni kalit so‘zlar deb ataymiz"),
    ],
    examples=[
        ex("Suhbatmi?",
           "Ali va Vali maktab haqida gaplashyapti. Bu nima?",
           ["Ikki kishi.", "O‘zaro so‘zlashuv."],
           "suhbat", 41, "Ikki yoki undan ortiq odamning o‘zaro so‘zlashuvi suhbat deb ataladi"),
    ],
    qs=[
        ch("Nutq nima uchun kerak?",
           ["xabar berish yoki so‘rash uchun", "faqat qo‘shiq uchun", "faqat yozish uchun", "kerak emas"],
           ["Xabar va so‘roq."],
           33, "Nutq kishilarga shaxs va narsa haqida xabar berish yoki so‘rash uchun kerak"),
        ch("Ikki yoki undan ortiq odamning o‘zaro so‘zlashuvi nima?",
           ["suhbat", "matn", "gap", "so‘z"],
           ["Suhbat."],
           41, "Ikki yoki undan ortiq odamning o‘zaro so‘zlashuvi suhbat deb ataladi"),
        ch("Matn nechta gapdan iborat bo‘ladi?",
           ["ikki yoki undan ortiq", "faqat bitta", "faqat uchta", "gap bo‘lmaydi"],
           ["Ikki va undan ortiq."],
           52, "ikki yoki undan ortiq gap matn deyiladi"),
        ch("Matnga nima qo‘yish mumkin?",
           ["sarlavha", "baho", "narx", "sana"],
           ["Sarlavha."],
           52, "Matnga sarlavha qo‘yish mumkin"),
        ch("Matndagi eng muhim so‘zlar nima deyiladi?",
           ["kalit so‘zlar", "qisqa so‘zlar", "yangi so‘zlar", "bo‘g‘inlar"],
           ["Kalit so‘zlar."],
           57, "Matndagi eng muhim so‘zlarni kalit so‘zlar deb ataymiz"),
    ],
)

sys.exit(finish())
