"""Ona tili 2-sinf, 2-qism: Tutuq belgisi, bo‘g‘in, so‘z ma’nosi (PDF 5–88)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g2-p2", 1, "Tutuq belgisi, bo‘g‘in va so‘z ma’nosi", "grade2/g2p2-ch01-bogin-soz-manosi.json", first=1)

# 1 ─ Tutuq belgisi; bo‘g‘in tuzilishi
lesson(
    "Tutuq belgisi va bo‘g‘in tuzilishi",
    cards=[
        rule("Tutuq belgisining 2 vazifasi",
             "**Unlidan keyin** — unli **cho‘zib** aytiladi: *ma’no, e’lon*. **Undoshdan keyin** — undoshdan so‘ng "
             "**biroz to‘xtaladi**: *jur’at, sur’at*.",
             9, "Tutuq belgisining ikkita vazifasi bor"),
        rule("Bo‘g‘in tuzilishi",
             "Har bir bo‘g‘inda **unli** bor. Bo‘g‘in: bitta unlidan (*o-na, sa-o-dat*); unli va undoshdan (*bo-la, ol-ma*); "
             "unli va bir nechta undoshdan (*mak-tab, sinf, dars-lik*) tuziladi.",
             25, "mak-tab, sinf, dars-lik"),
        rule("Bo‘g‘inlar soni",
             "So‘zda **nechta unli** bo‘lsa, shuncha bo‘g‘in: *uy* — 1, *o‘-quv-chi* — 3.",
             27, "Har bir bo‘g‘inda unli tovush qatnashadi"),
    ],
    examples=[
        ex("Bo‘g‘inlarga ajratish",
           "«darslik» so‘zini bo‘g‘inlarga ajrating.",
           ["Unlilar: a, i — ikkita.", "dars-lik."],
           "dars-lik", 25, "mak-tab, sinf, dars-lik"),
    ],
    qs=[
        ch("Tutuq belgisining nechta vazifasi bor?",
           ["ikkita", "bitta", "uchta", "yo‘q"],
           ["Ikkita."],
           9, "Tutuq belgisining ikkita vazifasi bor"),
        ch("«e’lon» so‘zida tutuq belgisi nimani bildiradi?",
           ["unlini cho‘zib aytishni", "to‘xtashni", "katta harfni", "savolni"],
           ["Unlidan keyin — cho‘zish."],
           9, "shu unli tovush cho‘zib aytiladi"),
        ch("«jur’at» so‘zida tutuq belgisi nimani bildiradi?",
           ["undoshdan keyin biroz to‘xtashni", "unlini cho‘zishni", "so‘z oxirini", "hech narsani"],
           ["Undoshdan keyin — to‘xtash."],
           9, "talaffuz vaqtida shu undosh tovushdan keyin biroz to‘xtash kerak"),
        ch("Har bir bo‘g‘inda qaysi tovush albatta bo‘ladi?",
           ["unli", "undosh", "j", "ng"],
           ["Unli."],
           27, "Har bir bo‘g‘inda unli tovush qatnashadi"),
        ch("«sinf» so‘zida nechta bo‘g‘in bor?",
           ["1 ta", "2 ta", "3 ta", "4 ta"],
           ["Bitta unli — bitta bo‘g‘in."],
           25, "mak-tab, sinf, dars-lik"),
        ch("«saodat» qanday bo‘g‘inlarga ajraladi?",
           ["sa-o-dat", "sao-dat", "sa-od-at", "s-ao-dat"],
           ["Uchta unli."],
           25, "o-na, a-ka, sa-o-dat"),
    ],
)

# 2 ─ Bo‘g‘in ko‘chirish
lesson(
    "So‘zni qatordan qatorga ko‘chirish",
    cards=[
        rule("Bo‘g‘inlab ko‘chirish",
             "So‘z qatordan qatorga **bo‘g‘inlab** ko‘chiriladi: *da-raxt, ol-cha, va’-da, san’-at*.",
             35, "So‘z bir qatordan ikkinchi qatorga bo‘g‘inlab ko‘chiriladi"),
        rule("Bo‘linmaydigan so‘zlar",
             "**Bir bo‘g‘inli** so‘z bo‘linmaydi (*sinf*). Bir bo‘g‘ini **bitta unli** bo‘lgan ikki bo‘g‘inli so‘z ham "
             "bo‘linmaydi: *ona, o‘rik, ahil, uzum*.",
             41, "Bir bo‘g‘inli so‘zlar qatordan qatorga ko‘chirish uchun bo‘g‘inlarga bo‘linmaydi"),
        rule("sh, ch, ng va qo‘sh undosh",
             "**sh, ch, ng** keyingi qatorga **birga** ko‘chiriladi. Yonma-yon **bir xil undoshlar** ajratiladi: "
             "*chaq-qon, ar-ra, say-yora*.",
             53, "chaq-qon, ar-ra, say-yora"),
    ],
    examples=[
        ex("Ko‘chirish",
           "«arra» so‘zini qanday ko‘chiramiz?",
           ["Ikki r yonma-yon.", "Biri oldingi, biri keyingi bo‘g‘inda."],
           "ar-ra", 53, "chaq-qon, ar-ra, say-yora"),
    ],
    qs=[
        ch("So‘z qatordan qatorga qanday ko‘chiriladi?",
           ["bo‘g‘inlab", "harflab", "istalgan joydan", "ko‘chirilmaydi"],
           ["Bo‘g‘inlab."],
           35, "So‘z bir qatordan ikkinchi qatorga bo‘g‘inlab ko‘chiriladi"),
        ch("Qaysi so‘z bo‘linib ko‘chirilmaydi?",
           ["uzum", "daraxt", "olcha", "maktab"],
           ["u-zum — bitta unli qolib ketadi."],
           41, "Bunday ikki bo‘g‘inli so‘zlar ham qatordan qatorga ko‘chirishda bo‘g‘inlarga bo‘linmaydi"),
        ch("Bir bo‘g‘inli so‘z ko‘chirishda bo‘linadimi?",
           ["yo‘q", "ha", "faqat oxirida", "faqat boshida"],
           ["Bo‘linmaydi."],
           41, "Bir bo‘g‘inli so‘zlar qatordan qatorga ko‘chirish uchun bo‘g‘inlarga bo‘linmaydi"),
        ch("«chaqqon» qanday ko‘chiriladi?",
           ["chaq-qon", "cha-qqon", "chaqq-on", "ch-aqqon"],
           ["Qo‘sh q ajratiladi."],
           53, "chaq-qon, ar-ra, say-yora"),
        ch("sh, ch, ng ko‘chirishda qanday bo‘ladi?",
           ["birga ko‘chiriladi", "ajratiladi", "tashlab ketiladi", "ikki marta yoziladi"],
           ["Birga."],
           43, "keyingi qatorga birgalikda ko‘chiriladi"),
        ch("«olcha» qanday ko‘chiriladi?",
           ["ol-cha", "olc-ha", "o-lcha", "olch-a"],
           ["ch birga."],
           35, "da-raxt, ol-cha"),
    ],
)

# 3 ─ So‘z va uning ma’nosi
lesson(
    "So‘z va uning ma’nosi",
    cards=[
        rule("So‘zlar nimani bildiradi",
             "So‘zlar shaxs va narsa **nomini**, **harakatini**, **belgisini**, **sanog‘ini** bildiradi: *Madina, qalam; "
             "yugurdi; sariq; beshta*.",
             64, "So‘zlar shaxs va narsa nomini, uning harakatini, belgisini, sanog‘ini bildiradi"),
        rule("So‘z ma’nosi",
             "So‘zni eshitganda esga tushadigan ma’lumot — **so‘zning ma’nosi**. Ma’nosiz so‘z bo‘lmaydi; ma’noni **izohli "
             "lug‘at**dan ko‘ramiz.",
             79, "So‘zlarning ma‘nosini izohli lug‘atdan ko‘rish mumkin"),
        rule("Ko‘p ma’noli so‘z",
             "Bir nechta ma’nosi bor so‘z — **ko‘p ma’noli**: *temir* — metall; yana *qattiq, chidamli*: «temir odam».",
             80, "ko‘p ma‘noli so‘zlar deyiladi"),
    ],
    examples=[
        ex("Ko‘p ma’no",
           "«temir odam» birikmasida «temir» qanday ma’noda?",
           ["Odam metalldan emas.", "Kuchli, chidamli."],
           "chidamli, kuchli", 80, "kuchli va chidamli kishilarni"),
    ],
    qs=[
        ch("«yugurdi» so‘zi nimani bildiradi?",
           ["harakatni", "nomni", "belgini", "sanoqni"],
           ["Harakat."],
           64, "So‘zlar shaxs va narsa nomini, uning harakatini, belgisini, sanog‘ini bildiradi"),
        ch("«sariq» so‘zi nimani bildiradi?",
           ["belgini", "harakatni", "nomni", "sanoqni"],
           ["Belgi."],
           64, "So‘zlar shaxs va narsa nomini, uning harakatini, belgisini, sanog‘ini bildiradi"),
        ch("So‘zning ma’nosini qayerdan ko‘rish mumkin?",
           ["izohli lug‘atdan", "xaritadan", "soatdan", "kalendardan"],
           ["Izohli lug‘at."],
           79, "So‘zlarning ma‘nosini izohli lug‘atdan ko‘rish mumkin"),
        ch("Hech qanday ma’no anglatmaydigan so‘z bormi?",
           ["yo‘q", "ha, ko‘p", "faqat qisqa so‘zlar", "faqat uzun so‘zlar"],
           ["Bo‘lmaydi."],
           79, "hech qanday ma‘no anglatmaydigan so‘zlar bo‘lmaydi"),
        ch("Bir nechta ma’nosi bor so‘z qanday ataladi?",
           ["ko‘p ma’noli so‘z", "ma’nosiz so‘z", "qisqa so‘z", "yangi so‘z"],
           ["Ko‘p ma’noli."],
           80, "ko‘p ma‘noli so‘zlar deyiladi"),
        ch("So‘zni eshitganda esga tushadigan ma’lumot nima?",
           ["so‘zning ma’nosi", "so‘zning harfi", "bo‘g‘in", "tovush"],
           ["Ma’no."],
           77, "Mana shu ma‘lumotlar so‘zning ma‘nosi hisoblanadi"),
    ],
)

sys.exit(finish())
