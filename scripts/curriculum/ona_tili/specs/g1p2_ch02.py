"""Ona tili 1-sinf, 2-qism, 46–56-mavzular: Harakat, belgi, sanoq va tartib (PDF 53–90)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g1-p2", 2, "Harakat, belgi va sanoq so‘zlari", "grade1/g1p2-ch02-harakat-belgi-sanoq.json", first=3)

# 3 ─ Harakat va belgi
lesson(
    "Harakat va belgini bildirgan so‘zlar",
    cards=[
        rule("Harakat so‘zlari",
             "Shaxs va narsaning **harakatini** bildirgan so‘z — **Nima qildi? Nima qiladi? Nima qilyapti?** "
             "so‘roqlariga javob: *yugurdi, o‘qiydi, yozyapti*.",
             53, "Nima qildi? Nima qiladi? Nima qilyapti?"),
        rule("Belgi so‘zlari",
             "Shaxs va narsaning **belgisini** bildirgan so‘z — **Qanday? Qanaqa?** so‘roqlariga javob: *shirin gilos, "
             "baland bino, uzun yo‘l, xushbo‘y gul*. Ular **rang, ta’m, hajm** va xususiyatni bildiradi.",
             60, "shirin gilos, baland bino, uzun yo‘l, xushbo‘y gul"),
        rule("Qarama-qarshi belgilar",
             "Belgi so‘zlari orasida **qarama-qarshi** ma’nolilari bor: *shirin — achchiq, uzun — qisqa, oq — qora*.",
             61, "shirin-achchiq, uzun-qisqa oq-qora"),
    ],
    examples=[
        ex("So‘roq berish",
           "«Bola tez yugurdi» — «yugurdi» qaysi so‘roqqa javob?",
           ["Bu — harakat.", "O‘tgan ish."],
           "Nima qildi?", 53, "Nima qildi? Nima qiladi? Nima qilyapti?"),
    ],
    qs=[
        ch("«o‘qiyapti» so‘zi qaysi so‘roqqa javob bo‘ladi?",
           ["Nima qilyapti?", "Qanday?", "Kim?", "Nechta?"],
           ["Harakat."],
           53, "Nima qildi? Nima qiladi? Nima qilyapti?"),
        ch("«baland» so‘zi qaysi so‘roqqa javob bo‘ladi?",
           ["Qanday?", "Nima qildi?", "Kim?", "Nechanchi?"],
           ["Belgi."],
           60, "Qanday? Qanaqa so‘roqlariga javob boladi"),
        ch("Qaysi so‘z harakatni bildiradi?",
           ["yugurdi", "shirin", "uzun", "olma"],
           ["Nima qildi? — yugurdi."],
           53, "Shaxs va narsaning harakatini bildirgan so‘zlar"),
        ch("Qaysi so‘z belgini bildiradi?",
           ["xushbo‘y", "gul", "o‘sdi", "bog‘"],
           ["Qanday gul? — xushbo‘y."],
           60, "shirin gilos, baland bino, uzun yo‘l, xushbo‘y gul"),
        ch("«shirin» so‘zining qarama-qarshisi qaysi?",
           ["achchiq", "mazali", "katta", "oq"],
           ["shirin — achchiq."],
           61, "shirin-achchiq, uzun-qisqa oq-qora"),
        ch("«uzun» so‘zining qarama-qarshisi qaysi?",
           ["qisqa", "baland", "keng", "yangi"],
           ["uzun — qisqa."],
           61, "shirin-achchiq, uzun-qisqa oq-qora"),
        ch("Belgi so‘zlari nimani bildirishi mumkin?",
           ["rang, ta’m, hajmni", "faqat harakatni", "faqat ismni", "faqat sonni"],
           ["Rang-tus, ta’m, hajm."],
           67, "rang-tusini, ta‘m-mazasini, hajm va xil-xususiyatini ifodalaydi"),
    ],
)

# 4 ─ Sanoq, miqdor, tartib
lesson(
    "Sanoq, miqdor va tartib",
    cards=[
        rule("Uch xil so‘roq",
             "**Sanoq** — **Necha?** (*besh baho*); **miqdor** — **Nechta? Qancha?** (*sakkizta kitob*); "
             "**tartib** — **Nechanchi?** (*oltinchi qavat*).",
             74, "besh (Necha?) baho, sakkizta (Nechta?) kitob, oltinchi (Nechanchi?) qavat"),
        rule("-ta qo‘shimchasi",
             "Sanoq so‘zga **-ta** qo‘shilsa, **miqdor** bildiradi: *to‘rt — to‘rtta*, *o‘n — o‘nta*.",
             77, "Sanoqni bildirgan so‘zlarga -ta qo‘shimchasini qo‘shish orqali"),
        rule("Odamlar uchun — nafar",
             "Odamlarni sanaganda **-ta** emas, **nafar** ishlatiladi: *sakkizta bola* emas, **sakkiz nafar bola**.",
             78, "Shaxsga nisbatan nafar so‘zi ishlatiladi"),
        rule("Tartib: -inchi, -nchi",
             "Tartib bildiruvchi so‘z **-inchi, -nchi** bilan yasaladi: *beshinchi qator, uchinchi sinf*.",
             81, "sanoq so‘zlarga -inchi, -nchi qo‘shimchalarini qo‘shish orqali yasaladi"),
    ],
    examples=[
        ex("Odamlarni sanash",
           "«Sinfda o‘ttizta o‘quvchi bor» — to‘g‘rilang.",
           ["O‘quvchi — shaxs.", "-ta emas, nafar."],
           "o‘ttiz nafar o‘quvchi", 78, "besh nafar bola, o‘ttiz nafar o‘quvchi"),
    ],
    qs=[
        ch("«sakkizta» so‘zi qaysi so‘roqqa javob?",
           ["Nechta?", "Nechanchi?", "Qanday?", "Kim?"],
           ["Miqdor."],
           74, "besh (Necha?) baho, sakkizta (Nechta?) kitob, oltinchi (Nechanchi?) qavat"),
        ch("«oltinchi» so‘zi qaysi so‘roqqa javob?",
           ["Nechanchi?", "Nechta?", "Necha?", "Qancha?"],
           ["Tartib."],
           74, "besh (Necha?) baho, sakkizta (Nechta?) kitob, oltinchi (Nechanchi?) qavat"),
        ch("«to‘rt» so‘ziga -ta qo‘shilsa nima hosil bo‘ladi?",
           ["to‘rtta", "to‘rtinchi", "to‘rtlar", "to‘rtli"],
           ["Miqdor."],
           77, "to‘rt - to‘rtta, o‘n - o‘nta"),
        ch("Qaysi to‘g‘ri?",
           ["besh nafar bola", "beshta bola", "beshinchi bolalar", "besh bolalar"],
           ["Odamlar uchun — nafar."],
           78, "besh nafar bola, o‘ttiz nafar o‘quvchi"),
        ch("Qaysi to‘g‘ri?",
           ["uchta olma", "uch nafar olma", "uchinchi olmalar", "uch olmalar"],
           ["Narsa uchun -ta."],
           77, "Sanoqni bildirgan so‘zlarga -ta qo‘shimchasini qo‘shish orqali"),
        ch("«besh» so‘zidan tartib so‘zi qanday yasaladi?",
           ["beshinchi", "beshta", "beshlar", "besh nafar"],
           ["-inchi."],
           81, "beshinchi qator, uchinchi sinf"),
        ch("Tartib bildiruvchi qo‘shimcha qaysi?",
           ["-inchi, -nchi", "-ta", "-lar", "-chi"],
           ["-inchi, -nchi."],
           81, "sanoq so‘zlarga -inchi, -nchi qo‘shimchalarini qo‘shish orqali yasaladi"),
    ],
)

sys.exit(finish())
