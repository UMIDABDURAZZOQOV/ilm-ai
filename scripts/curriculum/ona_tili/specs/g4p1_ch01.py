"""Ona tili 4-sinf, 1-qism: Nutq, tovushlar, so‘z ma’nosi, ot va egalik (PDF 5–90)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p1", 1, "Tovushlar, so‘z ma’nosi va ot", "grade4/g4p1-ch01-tovush-soz-ot.json", first=1)

# 1 ─ Nutq, tovushlar, tutuq belgisi
lesson(
    "Nutq, undoshlar va tutuq belgisi",
    cards=[
        rule("Nutq tarkibi",
             "Nutq — gaplar orqali bildirilgan fikr. Nutq **gaplardan**, gap **so‘zlardan**, so‘zlar **harflardan** "
             "tashkil topadi.",
             12, "Nutq gaplardan, gap so‘zlardan, so‘zlar esa harflardan tashkil topadi"),
        rule("Undoshlar",
             "O‘zbek tilida **24 ta undosh tovush**, ular **23 ta harf** bilan yoziladi: **3 tasi harf birikmasi** "
             "(sh, ch, ng), 21 tasi yakka harf.",
             19, "shulardan 3 tasi harf birikmasi, 21 tasi yakka harf bilan belgilanadi"),
        rule("Tutuq belgisi",
             "**Unlidan keyin** — unli **cho‘ziqroq**: *ma’no, ba’zan*. **Undoshdan keyin** — keyingi unlidan **ajratib**: "
             "*san’at, jur’at*.",
             32, "Tutuq belgisi unlidan keyin kelganda shu unlining cho‘ziqroq talaffuz qilinishini bildiradi"),
    ],
    examples=[
        ex("Tutuq vazifasi",
           "«ba’zan» so‘zida tutuq belgisi nimani bildiradi?",
           ["Tutuq a unlisidan keyin.", "Unli cho‘ziqroq aytiladi."],
           "unli cho‘ziq aytiladi", 32, "unlining cho‘ziqroq talaffuz qilinishini bildiradi: ma‘no, ba‘zan"),
    ],
    qs=[
        ch("So‘zlar nimadan tashkil topadi?",
           ["harflardan", "gaplardan", "matnlardan", "nutqdan"],
           ["Harflardan."],
           12, "Nutq gaplardan, gap so‘zlardan, so‘zlar esa harflardan tashkil topadi"),
        ch("O‘zbek tilida nechta undosh tovush bor?",
           ["24 ta", "23 ta", "6 ta", "29 ta"],
           ["24 ta."],
           19, "tilida 24 ta undosh tovush bor"),
        ch("Undoshlar nechta harf bilan yoziladi?",
           ["23 ta", "24 ta", "21 ta", "26 ta"],
           ["23 ta."],
           19, "Yozuvda ular 23 ta harf bilan ifodalanadi"),
        ch("«jur’at» so‘zida tutuq belgisi nimani bildiradi?",
           ["undoshni keyingi unlidan ajratib aytishni", "unlini cho‘zishni", "so‘z tugashini", "bosh harfni"],
           ["Undoshdan keyin."],
           32, "Tutuq belgisi undoshdan keyin kelganda uning keyingi unlidan ajratib talaffuz qilinishini anglatadi"),
        ch("Qaysi undosh harf birikmasi bilan yoziladi?",
           ["ng", "n", "g", "k"],
           ["sh, ch, ng."],
           19, "shulardan 3 tasi harf birikmasi, 21 tasi yakka harf bilan belgilanadi"),
    ],
)

# 2 ─ Zid ma’noli va shakldosh so‘zlar
lesson(
    "Ma’nodosh, zid ma’noli va shakldosh so‘zlar",
    cards=[
        rule("Ma’nodosh so‘zlar",
             "Ma’nosi **yaqin** so‘zlar: *osmon, ko‘k, samo*.",
             40, "Masalan: osmon, ko‘k, samo"),
        rule("Zid ma’noli so‘zlar",
             "Bir-biriga **qarama-qarshi** ma’noli so‘zlar: *baland — past*, *novcha — pakana*.",
             44, "Bir-biriga qarama- qarshi ma‘noli so‘zlar zid ma‘noli so‘zlar deyiladi"),
        rule("Shakldosh so‘zlar",
             "**Aytilishi va yozilishi bir xil**, ma’nosi **har xil**: *tut* — meva; *tut* — harakat (ushla).",
             48, "Aytilishi va yozilishi bir xil, ma‘nosi esa har xil bo‘lgan so‘zlarga shakldosh so‘zlar deyiladi"),
    ],
    examples=[
        ex("So‘z turini aniqlash",
           "«Tut tut» — qanday so‘zlar?",
           ["Biri meva, biri «ushla».", "Yozilishi bir xil, ma’nosi har xil."],
           "shakldosh so‘zlar", 48, "Masalan: tut - meva, tut - harakat nomi"),
    ],
    qs=[
        ch("«osmon» so‘zining ma’nodoshi qaysi?",
           ["samo", "yer", "dengiz", "tog‘"],
           ["osmon, ko‘k, samo."],
           40, "Masalan: osmon, ko‘k, samo"),
        ch("«baland» so‘zining zid ma’nolisi qaysi?",
           ["past", "uzun", "katta", "novcha"],
           ["baland — past."],
           44, "Masalan: baland-past, novcha-pakana"),
        ch("«novcha» so‘zining zid ma’nolisi qaysi?",
           ["pakana", "baland", "ozg‘in", "chaqqon"],
           ["novcha — pakana."],
           44, "Masalan: baland-past, novcha-pakana"),
        ch("Aytilishi bir xil, ma’nosi har xil so‘zlar qanday ataladi?",
           ["shakldosh", "zid ma’noli", "ma’nodosh", "asosdosh"],
           ["Shakldosh."],
           48, "Aytilishi va yozilishi bir xil, ma‘nosi esa har xil bo‘lgan so‘zlarga shakldosh so‘zlar deyiladi"),
        ch("Qarama-qarshi ma’noli so‘zlar qanday ataladi?",
           ["zid ma’noli", "shakldosh", "ma’nodosh", "yasama"],
           ["Zid ma’noli."],
           44, "Bir-biriga qarama- qarshi ma‘noli so‘zlar zid ma‘noli so‘zlar deyiladi"),
    ],
)

# 3 ─ Ot va egalik qo‘shimchalari
lesson(
    "Ot va egalik qo‘shimchalari",
    cards=[
        rule("Ot",
             "Shaxs va narsa nomini bildirib, **Kim? Kimlar? Nima? Nimalar? Qayer?** so‘roqlariga javob bo‘ladigan so‘z — "
             "**ot**. Birlik va ko‘plikda keladi.",
             70, "Qayer? so‘roqlariga javob bo‘ladigan so‘zlar ot deyiladi"),
        rule("Egalik qo‘shimchalari",
             "Narsa **kimga qarashli** ekanini bildiradi. Birlik: **-m, -im, -ng, -ing, -i, -si** (*yurtim, yurting, yurti*). "
             "Ko‘plik: **-miz, -imiz, -ngiz, -ingiz, -lari** (*yurtimiz, yurtingiz, yurtlari*).",
             80, "-m, -im, -ng, -ing, -i, -si egalik qo‘shimchalari birlik ma‘nosini bildiradi"),
        rule("k → g, q → g‘",
             "*terak, qishloq* ga egalik qo‘shilsa, oxirgi **k, q** — **g, g‘** bo‘ladi va shunday yoziladi: **teragi, "
             "qishlog‘i**.",
             83, "teragi, qishlog‘i"),
    ],
    examples=[
        ex("Egalik qo‘shish",
           "«qishloq» + III shaxs egalik qo‘shimchasi?",
           ["Undoshdan keyin -i.", "q → g‘."],
           "qishlog‘i", 83, "teragi, qishlog‘i"),
    ],
    qs=[
        ch("Ot qaysi so‘roqlarga javob bo‘ladi?",
           ["Kim? Nima? Qayer?", "Qanday?", "Nechta?", "Nima qildi?"],
           ["Kim? Nima? Qayer?"],
           70, "Qayer? so‘roqlariga javob bo‘ladigan so‘zlar ot deyiladi"),
        ch("Egalik qo‘shimchasi nimani bildiradi?",
           ["narsa kimga qarashli ekanini", "harakatni", "belgini", "sanoqni"],
           ["Qarashlilik."],
           74, "Egalik qo‘shimchalari shaxs va narsa- buyumlarning qaysi shaxsga qarashli ekanini bildiradi"),
        ch("«yurtimiz» dagi egalik qo‘shimchasi qanday ma’noda?",
           ["ko‘plik", "birlik", "inkor", "tartib"],
           ["-imiz — ko‘plik."],
           80, "-miz, -imiz, -ngiz, -ingiz, -lari egalik qo‘shimchalari ko‘plik ma‘nosini bildiradi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["teragi", "teraki", "terakki", "terakgi"],
           ["k → g."],
           83, "teragi, qishlog‘i"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["qishlog‘i", "qishloqi", "qishlog‘gi", "qishloki"],
           ["q → g‘."],
           83, "teragi, qishlog‘i"),
        ch("Unli bilan tugagan so‘zga I shaxs birlik egaligi qaysi shaklda qo‘shiladi?",
           ["-m", "-im", "-imiz", "-lari"],
           ["Unlidan keyin -m."],
           83, "unli tovushdan so‘ng: -m, -ng, -si, -miz, -ngiz, -lari"),
    ],
)

sys.exit(finish())
