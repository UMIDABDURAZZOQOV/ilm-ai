"""Ona tili 1-sinf, 2-qism, 33–45-mavzular: Shaxs va narsa nomi, bosh harf (PDF 5–52)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g1-p2", 1, "Shaxs va narsa nomi, bosh harf", "grade1/g1p2-ch01-nom-bosh-harf.json", first=1)

# 1 ─ Kim? Nima? -lar
lesson(
    "Kim? Nima? Kimlar? Nimalar?",
    cards=[
        rule("Kim? Nima?",
             "**Shaxs** nomi — **Kim?** so‘rog‘iga javob bo‘ladi (*ona, o‘quvchi*). **Narsa** nomi — **Nima?** "
             "(*qalam, daraxt*).",
             6, "Shaxs nomini bildirgan so‘zlar Kim?"),
        rule("Kimlar? Nimalar?",
             "Bittadan **ortiq** shaxs — **Kimlar?** (*quruvchilar*), narsa — **Nimalar?** (*yulduzlar*).",
             14, "bittadan ortiq shaxs nomini bildirgan so‘zlar Kimlar?"),
        rule("-lar qo‘shimchasi",
             "**-lar** — ko‘plik qo‘shimchasi: *qalam — qalamlar*, *bino — binolar*, *daraxt — daraxtlar*.",
             10, "qalam - qalamlar, bino - binolar"),
    ],
    examples=[
        ex("So‘roq berish",
           "«quruvchilar» so‘zi qaysi so‘roqqa javob bo‘ladi?",
           ["Quruvchi — shaxs.", "-lar — bittadan ortiq."],
           "Kimlar?", 14, "bittadan ortiq shaxs nomini bildirgan so‘zlar Kimlar?"),
    ],
    qs=[
        ch("«o‘qituvchi» so‘zi qaysi so‘roqqa javob bo‘ladi?",
           ["Kim?", "Nima?", "Qanday?", "Nechta?"],
           ["Shaxs — Kim?"],
           6, "Shaxs nomini bildirgan so‘zlar Kim?"),
        ch("«qalam» so‘zi qaysi so‘roqqa javob bo‘ladi?",
           ["Nima?", "Kim?", "Kimlar?", "Nima qildi?"],
           ["Narsa — Nima?"],
           6, "Shaxs nomini bildirgan so‘zlar Kim?"),
        ch("«yulduzlar» so‘zi qaysi so‘roqqa javob bo‘ladi?",
           ["Nimalar?", "Kimlar?", "Kim?", "Nima?"],
           ["Ko‘p narsa — Nimalar?"],
           14, "bittadan ortiq shaxs nomini bildirgan so‘zlar Kimlar?"),
        ch("«bolalar» so‘zi qaysi so‘roqqa javob bo‘ladi?",
           ["Kimlar?", "Nimalar?", "Kim?", "Qanday?"],
           ["Ko‘p shaxs — Kimlar?"],
           14, "bittadan ortiq shaxs nomini bildirgan so‘zlar Kimlar?"),
        ch("-lar qo‘shimchasi qanday ma’no beradi?",
           ["ko‘plik", "birlik", "belgi", "harakat"],
           ["Ko‘plik."],
           10, "-lar qo‘shimcha hisoblanadi"),
        ch("«daraxt» so‘zining ko‘pligi qaysi?",
           ["daraxtlar", "daraxtta", "daraxtchi", "daraxtli"],
           ["-lar qo‘shiladi."],
           10, "qalam - qalamlar, bino - binolar"),
    ],
)

# 2 ─ Bosh harf
lesson(
    "Bosh harf bilan yoziladigan so‘zlar",
    cards=[
        rule("Ism va familiya",
             "Kishilarning **ism va familiyalari** doim **bosh harf** bilan yoziladi. Qizlar familiyasi **-ova, -yeva**, "
             "o‘g‘il bolalarniki **-ov, -yev** bilan tugaydi: *Qodirova, Aliyeva, Qodirov, Aliyev*.",
             29, "Kishilarga atab qo‘yilgan ism va familiyalar har doim bosh harf bilan yoziladi"),
        rule("Joy nomlari",
             "**Ko‘cha, qishloq, shahar, mamlakat, daryo, ko‘l, dengiz, tog‘** nomlari gapning qayerida bo‘lmasin "
             "**bosh harf** bilan yoziladi: *Toshkent, Chirchiq daryosi*.",
             34, "orol nomlari har doim gap boshida, o‘rtasida va oxirida bosh harf bilan yoziladi"),
        rule("Hayvon laqabi",
             "Hayvonga qo‘yilgan **laqab** bosh harf bilan: *Malla*. Hayvon nomi esa **kichik** harf bilan: *mushuk*.",
             40, "Hayvon nomi kichik harf bilan yoziladi"),
        card("Qo‘shnilarimiz",
             "O‘zbekiston **beshta** davlat bilan chegaradosh: *Qozog‘iston, Qirg‘iziston, Tojikiston, Turkmaniston, "
             "Afg‘oniston*.",
             38, "Qozog‘iston, Qirg‘iziston, Tojikiston, Turkmaniston, Afg‘oniston"),
    ],
    examples=[
        ex("Bosh harfni qo‘yish",
           "«mushugimning ismi malla» — qaysi so‘z bosh harf bilan yoziladi?",
           ["mushuk — hayvon nomi, kichik harf.", "Malla — laqab."],
           "Malla", 40, "hayvon nomi - mushuk, laqabi - Malla"),
    ],
    qs=[
        ch("Kishining ismi qanday yoziladi?",
           ["bosh harf bilan", "kichik harf bilan", "faqat gap boshida bosh harf bilan", "qo‘shtirnoqda"],
           ["Har doim bosh harf."],
           29, "Kishilarga atab qo‘yilgan ism va familiyalar har doim bosh harf bilan yoziladi"),
        ch("Qaysi familiya qiz bolaniki?",
           ["Aliyeva", "Aliyev", "Qodirov", "Karimov"],
           ["-yeva, -ova — qizlar."],
           32, "Qodirova, Aliyeva, Qodirov, Aliyev"),
        ch("Qaysi familiya o‘g‘il bolaniki?",
           ["Qodirov", "Qodirova", "Aliyeva", "Karimova"],
           ["-ov, -yev — o‘g‘il bolalar."],
           32, "o‘g‘il bolalar familiyasi -yev, -ov bilan yakunlanadi"),
        ch("Qaysi gap to‘g‘ri yozilgan?",
           ["Biz Toshkentda yashaymiz.", "Biz toshkentda yashaymiz.", "biz Toshkentda yashaymiz.",
            "Biz toshkentda Yashaymiz."],
           ["Shahar nomi — bosh harf."],
           34, "orol nomlari har doim gap boshida, o‘rtasida va oxirida bosh harf bilan yoziladi"),
        ch("Qaysi so‘z bosh harf bilan yoziladi?",
           ["Malla (mushukning laqabi)", "mushuk", "it", "sigir"],
           ["Laqab — bosh harf."],
           40, "Hayvon nomi kichik harf bilan yoziladi"),
        ch("O‘zbekiston nechta davlat bilan chegaradosh?",
           ["beshta", "uchta", "ikkita", "o‘nta"],
           ["Beshta."],
           38, "beshta davlat bilan chegaradosh"),
        ch("Qaysi biri O‘zbekiston bilan chegaradosh davlat?",
           ["Tojikiston", "Turkiya", "Xitoy", "Rossiya"],
           ["Tojikiston."],
           38, "Qozog‘iston, Qirg‘iziston, Tojikiston, Turkmaniston, Afg‘oniston"),
    ],
)

sys.exit(finish())
