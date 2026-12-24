"""Ona tili 2-sinf, 1-qism: Tovush va harf, unli va undoshlar (PDF 5–88)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g2-p1", 1, "Tovush va harf, unli va undoshlar", "grade2/g2p1-ch01-tovush-harf.json", first=1)

# 1 ─ Nutq tovushlari va harf
lesson(
    "Nutq tovushlari va harflar",
    cards=[
        rule("Nutq tovushlari",
             "Odamlar gapirganda aytadigan tovushlar — **nutq tovushlari**. Tovushlar yozuvda **harflar** bilan "
             "ifodalanadi.",
             9, "Odamlar so‘zlashganda talaffuz qiladigan tovushlar nutq tovushlari deyiladi"),
        rule("Aytilishi va yozilishi",
             "Ba’zi so‘z **boshqacha aytiladi, boshqacha yoziladi**: [darax] deyiladi, **daraxt** yoziladi. So‘z oxiridagi "
             "**d, t** ba’zan aytilmasa ham **yoziladi**: *Samarqand, to‘rt, daraxt*.",
             11, "daraxt deb yoziladi, darax deyiladi"),
        rule("Bitta tovush farqi",
             "So‘zlar **bitta tovush** bilan farqlanishi mumkin: *gul — kul*, *asal — kasal*.",
             13, "Ayrim so‘zlar bitta tovush bilan farqlanishi mumkin"),
    ],
    examples=[
        ex("To‘g‘ri yozish",
           "[to‘r] deb eshitiladigan son qanday yoziladi?",
           ["Oxirida t aytilmaydi.", "Lekin yoziladi."],
           "to‘rt", 40, "Samarqand, to‘rt, daraxt"),
    ],
    qs=[
        ch("Gapirganda aytiladigan tovushlar nima deyiladi?",
           ["nutq tovushlari", "harflar", "bo‘g‘inlar", "gaplar"],
           ["Nutq tovushlari."],
           9, "Odamlar so‘zlashganda talaffuz qiladigan tovushlar nutq tovushlari deyiladi"),
        ch("Tovushlar yozuvda nima bilan ifodalanadi?",
           ["harflar bilan", "raqamlar bilan", "rasmlar bilan", "ifodalanmaydi"],
           ["Harflar."],
           10, "Tovushlar yozuvda harflar bilan ifodalanadi"),
        ch("[darax] deb aytiladigan so‘z qanday yoziladi?",
           ["daraxt", "darax", "darahx", "daraxd"],
           ["t yoziladi."],
           11, "daraxt deb yoziladi, darax deyiladi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["Samarqand", "Samarqan", "Samarqant", "Samarkand"],
           ["Oxiridagi d yoziladi."],
           40, "Samarqand, to‘rt, daraxt"),
        ch("«gul» so‘zidagi birinchi tovushni «k» ga almashtirsak nima chiqadi?",
           ["kul", "gul", "kol", "qul"],
           ["Bitta tovush — yangi so‘z."],
           13, "Ayrim so‘zlar bitta tovush bilan farqlanishi mumkin"),
        ch("«asal» va «kasal» so‘zlari nechta tovush bilan farq qiladi?",
           ["bitta", "ikkita", "uchta", "farq qilmaydi"],
           ["k tovushi."],
           13, "Ayrim so‘zlar bitta tovush bilan farqlanishi mumkin"),
    ],
)

# 2 ─ Unlilar
lesson(
    "Unli tovushlar va bo‘g‘in",
    cards=[
        rule("Unli tovush",
             "Unli aytilganda havo **erkin** o‘tadi, faqat **ovoz** eshitiladi. O‘zbek tilida **oltita unli**: "
             "**a, e, i, o, u, o‘** — harflari ham oltita.",
             20, "tilida oltita unli tovush bor: a, e, i, o, u, o‘"),
        rule("Unli va bo‘g‘in",
             "Har bir unli **bitta bo‘g‘in** hosil qiladi: *o-ta, o-na, a-ka*.",
             24, "Har bir unli tovush bitta bo‘g‘in hosil qiladi"),
        card("Musiqiy tovushlar",
             "Unlilarni **cho‘zib** aytish mumkin — ular **musiqiy** xususiyatga ega.",
             25, "Unli tovushlar cho‘zib talaffuz qilinadi va ular musiqiy xususiyatga ega"),
    ],
    examples=[
        ex("Bo‘g‘inni sanash",
           "«aka» so‘zida nechta bo‘g‘in bor?",
           ["Unlilar: a, a.", "a-ka."],
           "2 ta", 24, "Har bir unli tovush bitta bo‘g‘in hosil qiladi"),
    ],
    qs=[
        ch("O‘zbek tilida nechta unli tovush bor?",
           ["oltita", "beshta", "yigirma to‘rtta", "o‘nta"],
           ["a, e, i, o, u, o‘."],
           20, "tilida oltita unli tovush bor: a, e, i, o, u, o‘"),
        ch("Unli aytilganda nima eshitiladi?",
           ["faqat ovoz", "faqat shovqin", "ovoz va shovqin", "hech narsa"],
           ["Faqat ovoz."],
           20, "havo og‘izda to‘siqqa uchramay, erkin o‘tadi"),
        ch("Qaysi qatorda faqat unlilar?",
           ["a, e, o‘", "a, b, d", "sh, ch, ng", "k, l, m"],
           ["a, e, o‘."],
           20, "tilida oltita unli tovush bor: a, e, i, o, u, o‘"),
        ch("Bitta unli nechta bo‘g‘in hosil qiladi?",
           ["bitta", "ikkita", "uchta", "hosil qilmaydi"],
           ["Bitta."],
           24, "Har bir unli tovush bitta bo‘g‘in hosil qiladi"),
        ch("Qaysi tovushlarni cho‘zib aytish mumkin?",
           ["unlilarni", "faqat b, p ni", "hech qaysini", "faqat sh ni"],
           ["Unlilar musiqiy."],
           25, "Unli tovushlar cho‘zib talaffuz qilinadi va ular musiqiy xususiyatga ega"),
    ],
)

# 3 ─ Undoshlar: jarangli va jarangsiz
lesson(
    "Undoshlar: jarangli va jarangsiz",
    cards=[
        rule("Undosh tovush",
             "Undosh aytilganda havo og‘izda **to‘siqqa uchraydi**. O‘zbek tilida **24 ta undosh**. "
             "**sh, ch, ng** — harf birikmasi bilan yoziladi.",
             34, "Undosh tovushni talaffuz qilayotganimizda havo og‘izda to‘siqqa uchraydi"),
        rule("Jarangli va jarangsiz",
             "**Jarangli** undoshda **ovoz va shovqin** eshitiladi (*b, d, g, z*). **Jarangsiz**da **faqat shovqin** "
             "(*p, t, k, s*).",
             50, "Jarangli undosh tovushlar talaffuz qilinganda shovqin va ovoz eshitiladi"),
        rule("Tekshiruvchi so‘z",
             "So‘z oxiridagi jarangli undosh jarangsiz aytilishi mumkin: [kitop] — **kitob**. Tekshirish uchun **unli "
             "qo‘shamiz**: *umid — umidi*, *kitob — kitobi*.",
             55, "undoshdan so‘ng unli tovush qo‘shib aytamiz"),
    ],
    examples=[
        ex("Tekshirish",
           "[odop] — oxirida b mi, p mi?",
           ["Unli qo‘shamiz: odobi.", "b eshitiladi."],
           "odob", 53, "kitop deb aytilsa ham, kitob deb yoziladi"),
    ],
    qs=[
        ch("Undosh aytilganda havo qanday o‘tadi?",
           ["to‘siqqa uchraydi", "erkin o‘tadi", "o‘tmaydi", "faqat burundan"],
           ["To‘siq."],
           34, "Undosh tovushni talaffuz qilayotganimizda havo og‘izda to‘siqqa uchraydi"),
        ch("Jarangli undoshda nima eshitiladi?",
           ["ovoz va shovqin", "faqat shovqin", "faqat ovoz", "hech narsa"],
           ["Ovoz va shovqin."],
           50, "Jarangli undosh tovushlar talaffuz qilinganda shovqin va ovoz eshitiladi"),
        ch("Jarangsiz undoshda nima eshitiladi?",
           ["faqat shovqin", "ovoz va shovqin", "faqat ovoz", "musiqa"],
           ["Faqat shovqin."],
           50, "jarangsiz undosh tovushlarda faqat shovqin eshitiladi"),
        ch("[kitop] deb aytiladigan so‘z qanday yoziladi?",
           ["kitob", "kitop", "kitab", "kitobb"],
           ["kitobi → kitob."],
           53, "kitop deb aytilsa ham, kitob deb yoziladi"),
        ch("So‘z oxiridagi undoshni qanday tekshiramiz?",
           ["oxiriga unli qo‘shib aytamiz", "so‘zni qisqartiramiz", "boshiga harf qo‘shamiz", "tekshirib bo‘lmaydi"],
           ["Tekshiruvchi so‘z."],
           55, "Tekshiruvchi so‘z deb so‘z oxirida undoshdan keyin unli tovush qo‘shilgan so‘zga aytiladi"),
        ch("Qaysi undosh harf birikmasi bilan yoziladi?",
           ["ch", "b", "d", "z"],
           ["sh, ch, ng."],
           79, "sh, ch, ng undosh tovushlari harf birikmasi bilan ifodalanadi"),
    ],
)

# 4 ─ j, x va h
lesson(
    "J harfi; x va h tovushlari",
    cards=[
        rule("J harfi — ikki tovush",
             "**J** ikki xil tovushni bildiradi: *jo‘ja, jasur* — **qattiq j**; *jirafa, jurnal* — **dj** kabi aytiladi.",
             64, "J harfi ikki xil tovushni ifodalaydi"),
        rule("x va h",
             "**x** — **qattiq** aytiladi: *daraxt, taxta, paxta*. **h** — bo‘g‘izda **yumshoq**: *mehmon, halol, havo*.",
             71, "Talaffuz vaqtida x tovushi qattiq, h esa bo‘g‘izda yumshoqroq aytiladi"),
        rule("Ma’no farqi",
             "x va h so‘z ma’nosini **o‘zgartiradi**: **xol** — yuzdagi xol; **hol** — holat, ahvol.",
             74, "x va h tovushlari so‘zning ma‘nolarini ham o‘zgartiradi"),
    ],
    examples=[
        ex("x mi, h mi?",
           "«pa__ta» — qaysi harf?",
           ["Qattiq aytiladi.", "x."],
           "paxta", 71, "daraxt, taxta, paxta so‘zlarida x tovushi qattiq aytiladi"),
    ],
    qs=[
        ch("J harfi nechta tovushni bildiradi?",
           ["ikkita", "bitta", "uchta", "hech qaysi"],
           ["j va dj."],
           64, "J harfi ikki xil tovushni ifodalaydi"),
        ch("Qaysi so‘zda j «dj» kabi aytiladi?",
           ["jurnal", "jo‘ja", "jasur", "ajoyib"],
           ["jirafa, jurnal."],
           64, "jirafa, jurnal kabi so‘zlarda esa dj tarzida talaffuz qilinadi"),
        ch("Qaysi tovush qattiq aytiladi?",
           ["x", "h", "a", "o"],
           ["x — qattiq."],
           71, "Talaffuz vaqtida x tovushi qattiq, h esa bo‘g‘izda yumshoqroq aytiladi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["havo", "xavo", "hafo", "xafo"],
           ["h — yumshoq."],
           71, "Mehmon, halol, havo kabi so‘zlarda h tovushi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["daraxt", "darahx", "darajt", "darah"],
           ["x — qattiq."],
           71, "daraxt, taxta, paxta so‘zlarida x tovushi qattiq aytiladi"),
        ch("«hol» so‘zi nimani bildiradi?",
           ["holat, ahvol", "yuzdagi xol", "meva", "rang"],
           ["hol — ahvol."],
           74, "x va h tovushlari so‘zning ma‘nolarini ham o‘zgartiradi"),
    ],
)

sys.exit(finish())
