"""Ona tili 1-sinf, 1-qism, 8–21-mavzular: Unli va undosh tovushlar (PDF 27–58)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g1-p1", 2, "Unli va undosh tovushlar", "grade1/g1p1-ch02-unli-undosh.json", first=4)

# 4 ─ Unli tovushlar
lesson(
    "Unli tovushlar",
    cards=[
        rule("Unli tovush",
             "Havo og‘izdan **erkin, to‘siqsiz** chiqib hosil bo‘lgan tovush — **unli**. O‘zbek tilida **6 ta unli**: "
             "**a, o, i, e, u, o‘**. Unlilar **bo‘g‘in hosil qiladi**.",
             27, "Unli tovushlar: a, o, i, e, u, o‘"),
        rule("Eshitiladi, lekin yozilmaydi",
             "*umr, mehr, sehr, qadr* so‘zlarida qisqa **i** eshitiladi, lekin **yozilmaydi**. *turp* so‘zida qisqa **u** "
             "eshitiladi, lekin yozilmaydi.",
             32, "qisqa i tovushi eshitilsa ham yozuvda i harfi yozilmaydi"),
    ],
    examples=[
        ex("To‘g‘ri yozish",
           "[mehir] deb eshitiladigan so‘z qanday yoziladi?",
           ["Qisqa i eshitiladi.", "Lekin yozilmaydi."],
           "mehr", 32, "qisqa i tovushi eshitilsa ham yozuvda i harfi yozilmaydi"),
    ],
    qs=[
        ch("O‘zbek tilida nechta unli tovush bor?",
           ["6 ta", "24 ta", "29 ta", "3 ta"],
           ["a, o, i, e, u, o‘."],
           27, "Unli tovushlar: a, o, i, e, u, o‘"),
        ch("Qaysi biri unli tovush?",
           ["o", "b", "sh", "t"],
           ["o — unli."],
           27, "Unli tovushlar: a, o, i, e, u, o‘"),
        ch("Unli tovush aytilganda havo qanday chiqadi?",
           ["erkin, to‘siqsiz", "to‘siqqa uchrab", "chiqmaydi", "burundan"],
           ["Erkin."],
           27, "to‘siqqa uchramay chiqishidan hosil bo‘ladigan tovushlar unli tovushlar deyiladi"),
        ch("Bo‘g‘inni qaysi tovushlar hosil qiladi?",
           ["unlilar", "undoshlar", "tutuq belgisi", "tinish belgilari"],
           ["Unlilar."],
           27, "Unli tovushlar bo‘g‘in hosil qiladi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["umr", "umir", "umur", "umar"],
           ["Qisqa i yozilmaydi."],
           32, "qisqa i tovushi eshitilsa ham yozuvda i harfi yozilmaydi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["turp", "turup", "turip", "tirp"],
           ["Qisqa u yozilmaydi."],
           32, "Turp so‘zida r tovushidan keyin qisqa u eshitilsa ham"),
    ],
)

# 5 ─ Undoshlar; ng; tutuq belgisi
lesson(
    "Undosh tovushlar, ng va tutuq belgisi",
    cards=[
        rule("Undosh tovush",
             "Undosh — **ovoz va shovqindan** iborat; aytilganda havo **til, lab, tish**ga to‘siqqa uchraydi. O‘zbek tilida "
             "**24 ta undosh tovush**, ular **23 ta harf** bilan yoziladi.",
             39, "Undosh tovushlar ovoz va shovqindan iborat"),
        rule("ng — bitta tovush",
             "**ng** bitta undosh, bitta bo‘g‘inda keladi: *si-ngil, de-ngiz*. Alohida **n** va **g** boshqa-boshqa "
             "bo‘g‘inda: *sen-ga, to-mon-ga*.",
             49, "ng harflar birikmasi bitta undoshni ifodalaydi"),
        rule("Tutuq belgisi (‘)",
             "**Unlidan keyin** — unli **cho‘ziqroq** aytiladi: *ma’no, e’lon, a’lo*. **Undoshdan keyin** — unli undoshdan "
             "**ajratib** aytiladi: *san’at, qal’a, in’om*.",
             51, "unli tovushning cho‘ziqroq talaffuz qilinishini ifodalaydi"),
    ],
    examples=[
        ex("ng mi yoki n+g mi?",
           "«dengiz» so‘zini bo‘g‘inlarga ajrating.",
           ["ng — bitta tovush.", "Bitta bo‘g‘inda qoladi."],
           "de-ngiz", 49, "Si-ngil, de-ngiz"),
    ],
    qs=[
        ch("Undosh tovush nimadan iborat?",
           ["ovoz va shovqindan", "faqat ovozdan", "faqat havodan", "harfdan"],
           ["Ovoz va shovqin."],
           39, "Undosh tovushlar ovoz va shovqindan iborat"),
        ch("O‘zbek tilida nechta undosh tovush bor?",
           ["24 ta", "6 ta", "30 ta", "23 ta"],
           ["24 ta tovush, 23 ta harf."],
           39, "tilida 24 ta undosh tovush bor"),
        ch("Qaysi biri undosh?",
           ["b", "a", "u", "e"],
           ["b — undosh."],
           39, "Undosh tovushlar ovoz va shovqindan iborat"),
        ch("«singil» so‘zida ng nechta tovush?",
           ["bitta", "ikkita", "uchta", "tovush emas"],
           ["ng — bitta undosh."],
           49, "ng harflar birikmasi bitta undoshni ifodalaydi"),
        ch("Qaysi so‘zda n va g alohida bo‘g‘inda keladi?",
           ["senga", "dengiz", "singil", "ko‘ngil"],
           ["sen-ga."],
           49, "Sen-ga, to-mon-ga"),
        ch("«ma’no» so‘zida tutuq belgisi nimani bildiradi?",
           ["unlini cho‘ziqroq aytishni", "so‘z oxirini", "katta harfni", "savolni"],
           ["Unlidan keyin — cho‘ziq."],
           51, "unli tovushning cho‘ziqroq talaffuz qilinishini ifodalaydi"),
        ch("«san’at» so‘zida tutuq belgisi nimani bildiradi?",
           ["unlini undoshdan ajratib aytishni", "unlini cho‘zishni", "so‘z tugashini", "hech narsani"],
           ["Undoshdan keyin — ajratish."],
           51, "unlini undoshdan ajratib talaffuz etilishini ifodalaydi"),
    ],
)

# 6 ─ So‘z oxiridagi undoshni tekshirish
lesson(
    "So‘z oxiridagi undoshni to‘g‘ri yozish",
    cards=[
        rule("Tekshirish usuli",
             "So‘z oxirida qaysi harf yozilishini bilish uchun so‘z oxiriga **unli qo‘shib** aytib ko‘ring: "
             "*kitop?* → *kitobi* → **kitob**; *tarvus?* → *tarvuzi* → **tarvuz**.",
             53, "so‘z oxiridagi tovushga unli tovush qo‘shib talaffuz qilish kerak"),
        card("Misollar",
             "Eshitilishi: *maktap, aftobus, farzant, bark*. Yozilishi: **maktab, avtobus, farzand, barg**.",
             53, "maktab avtobus tarvuz farzand kitob barg"),
    ],
    examples=[
        ex("Tekshirib yozish",
           "[farzant] — oxirida t mi, d mi?",
           ["Unli qo‘shamiz: farzandi.", "d eshitildi."],
           "farzand", 53, "maktabi avtobusi tarvuzi farzandi kitobi bargi"),
    ],
    qs=[
        ch("So‘z oxiridagi harfni qanday tekshiramiz?",
           ["oxiriga unli qo‘shib aytib", "so‘zni teskari o‘qib", "harfni o‘chirib", "tekshirib bo‘lmaydi"],
           ["Unli qo‘shamiz."],
           53, "so‘z oxiridagi tovushga unli tovush qo‘shib talaffuz qilish kerak"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["maktab", "maktap", "makdab", "maktob"],
           ["maktabi → maktab."],
           53, "maktab avtobus tarvuz farzand kitob barg"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["kitob", "kitop", "kitab", "ketob"],
           ["kitobi → kitob."],
           53, "maktab avtobus tarvuz farzand kitob barg"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["barg", "bark", "barq", "barh"],
           ["bargi → barg."],
           53, "maktabi avtobusi tarvuzi farzandi kitobi bargi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["tarvuz", "tarvus", "tarbuz", "tarfuz"],
           ["tarvuzi → tarvuz."],
           53, "maktabi avtobusi tarvuzi farzandi kitobi bargi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["avtobus", "aftobus", "avtabus", "aftabus"],
           ["avtobusi → avtobus."],
           53, "maktab avtobus tarvuz farzand kitob barg"),
    ],
)

sys.exit(finish())
