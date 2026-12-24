"""Ona tili 2-sinf, 3-qism: So‘z yasalishi, nom, harakat, belgi, sanoq (PDF 5–96)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g2-p3", 1, "So‘z turlari va bosh harf", "grade2/g2p3-ch01-soz-turlari.json", first=1)

# 1 ─ So‘z yasalishi; Kim? Nima?; bosh harf
lesson(
    "So‘z yasalishi. Kim? Nima? Bosh harf",
    cards=[
        rule("So‘z yasalishi",
             "Mustaqil so‘zlardan **yangi so‘z** yasash mumkin: *atir + gul = atirgul*. Bu — **so‘z yasalishi**.",
             10, "Bir nechta mustaqil so‘zlardan yangi so‘z yasash mumkin"),
        rule("Kim? Nima?",
             "**Kasb-hunar** bildirgan so‘zlar ham **Kim?** so‘rog‘iga javob: *haydovchi, dehqon*. Narsa nomi — "
             "**Nima?**: *ayiq, tosh, daftar*. Ko‘pligi — **Kimlar? Nimalar?**",
             25, "Insonlarning kasb-hunarini bildirgan so‘zlar ham Kim? so‘rog‘iga javob boladi"),
        rule("Bosh harf",
             "**Ism, familiya**, **shahar, qishloq, ko‘cha, daryo** nomlari va hayvon **laqablari** (*Boychibor, Olapar, "
             "Momiq*) bosh harf bilan yoziladi.",
             59, "Shahar, qishloq, ko‘cha va daryo nomlari bosh harf bilan yoziladi"),
    ],
    examples=[
        ex("Yangi so‘z",
           "«atir» va «gul» so‘zlaridan qanday yangi so‘z yasaladi?",
           ["Ikki so‘z qo‘shiladi.", "Bitta yangi so‘z."],
           "atirgul", 10, "Buni so‘z yasalishi deb ataymiz"),
    ],
    qs=[
        ch("«atirgul» so‘zi qanday hosil bo‘lgan?",
           ["atir + gul", "atirg + ul", "a + tirgul", "atirgu + l"],
           ["So‘z yasalishi."],
           10, "Bir nechta mustaqil so‘zlardan yangi so‘z yasash mumkin"),
        ch("«dehqon» so‘zi qaysi so‘roqqa javob bo‘ladi?",
           ["Kim?", "Nima?", "Qanday?", "Nechta?"],
           ["Kasb — Kim?"],
           25, "Insonlarning kasb-hunarini bildirgan so‘zlar ham Kim? so‘rog‘iga javob boladi"),
        ch("«daftar» so‘zi qaysi so‘roqqa javob bo‘ladi?",
           ["Nima?", "Kim?", "Kimlar?", "Nima qildi?"],
           ["Narsa — Nima?"],
           25, "Narsalarning nomini bildirgan so‘zlar Nima?"),
        ch("«toshlar» so‘zi qaysi so‘roqqa javob bo‘ladi?",
           ["Nimalar?", "Kimlar?", "Kim?", "Nima?"],
           ["Ko‘p narsa."],
           29, "Birdan ortiq narsani bildirgan so‘zlar Nimalar? so‘rog‘iga javob bo‘ladi"),
        ch("Qaysi so‘z bosh harf bilan yoziladi?",
           ["Olapar (itning laqabi)", "it", "mushuk", "ot"],
           ["Laqab — bosh harf."],
           47, "Boychibor G‘irko‘k Momiq Mosh Qoplon Olapar"),
        ch("Qaysi gap to‘g‘ri yozilgan?",
           ["Biz Amudaryo bo‘yida yashaymiz.", "Biz amudaryo bo‘yida yashaymiz.",
            "biz Amudaryo bo‘yida yashaymiz.", "Biz Amudaryo Bo‘yida yashaymiz."],
           ["Daryo nomi — bosh harf."],
           59, "Shahar, qishloq, ko‘cha va daryo nomlari bosh harf bilan yoziladi"),
        ch("Kishining familiyasi qanday yoziladi?",
           ["bosh harf bilan", "kichik harf bilan", "qavs ichida", "qo‘shtirnoqda"],
           ["Bosh harf."],
           37, "Kishilarning ismi va familiyasi bosh harf bilan yoziladi"),
    ],
)

# 2 ─ Harakat, belgi, sanoq, tartib
lesson(
    "Harakat, belgi, sanoq va tartib",
    cards=[
        rule("Harakat — uch zamon",
             "**Nima qildi?** — *yozdi, uchdi*; **Nima qilyapti?** — *yozyapti, uchyapti*; **Nima qiladi?** — "
             "*yozadi, uchadi*.",
             67, "Nima qildi? - Yozdi, uchdi"),
        rule("Qarama-qarshi belgilar",
             "Belgi so‘zlari orasida **qarama-qarshi** ma’nolilari bor: *novvot — shirin*, *garmdori — achchiq*.",
             77, "novvot - shirin, garmdori esa achchiq"),
        rule("Sanoq va tartib",
             "**Nechta? Qancha?** — sanoq: *o‘nta nok, bir qop un*. **Nechanchi?** — tartib: *to‘qqizinchi may*.",
             82, "Shaxs va narsaning tartibini bildirgan so‘zlar Nechanchi?"),
    ],
    examples=[
        ex("So‘roq berish",
           "«Qush uchyapti» — «uchyapti» qaysi so‘roqqa javob?",
           ["Harakat hozir bo‘lyapti.", "Nima qilyapti?"],
           "Nima qilyapti?", 67, "Nima qilyapti? - Yozyapti, uchyapti"),
    ],
    qs=[
        ch("«yozdi» qaysi so‘roqqa javob?",
           ["Nima qildi?", "Nima qilyapti?", "Nima qiladi?", "Qanday?"],
           ["O‘tgan ish."],
           67, "Nima qildi? - Yozdi, uchdi"),
        ch("«uchadi» qaysi so‘roqqa javob?",
           ["Nima qiladi?", "Nima qildi?", "Nima qilyapti?", "Kim?"],
           ["Nima qiladi?"],
           67, "Nima qiladi? - Yozadi, uchadi"),
        ch("«yozyapti» qaysi so‘roqqa javob?",
           ["Nima qilyapti?", "Nima qildi?", "Nima?", "Nechanchi?"],
           ["Hozir bo‘layotgan ish."],
           67, "Nima qilyapti? - Yozyapti, uchyapti"),
        ch("«shirin» so‘zining qarama-qarshisi qaysi?",
           ["achchiq", "novvot", "mazali", "issiq"],
           ["shirin — achchiq."],
           77, "novvot - shirin, garmdori esa achchiq"),
        ch("«o‘nta» so‘zi qaysi so‘roqqa javob?",
           ["Nechta?", "Nechanchi?", "Qanday?", "Kim?"],
           ["Sanoq."],
           82, "Shaxs va narsaning sanog‘ini bildirgan so‘zlar Nechta? Qancha? so‘roqlariga javob bo‘ladi"),
        ch("«to‘qqizinchi» so‘zi qaysi so‘roqqa javob?",
           ["Nechanchi?", "Nechta?", "Qancha?", "Nima?"],
           ["Tartib."],
           82, "Shaxs va narsaning tartibini bildirgan so‘zlar Nechanchi?"),
    ],
)

sys.exit(finish())
