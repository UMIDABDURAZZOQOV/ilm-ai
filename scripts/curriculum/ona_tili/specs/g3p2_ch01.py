"""Ona tili 3-sinf, 2-qism: Gap bo‘laklari, so‘z tarkibi (PDF 5–88)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g3-p2", 1, "Gap bo‘laklari va so‘z tarkibi", "grade3/g3p2-ch01-gap-bolaklari-soz-tarkibi.json",
      first=1)

# 1 ─ Ega va ikkinchi darajali bo‘laklar
lesson(
    "Ega, kesim va ikkinchi darajali bo‘laklar",
    cards=[
        rule("Ega",
             "Kesimga bog‘lanib, ish-harakat **kim yoki nima** tomonidan bajarilganini bildiradigan bosh bo‘lak — **ega**. "
             "So‘roqlari: **Kim? Nima? Qayer?**",
             15, "ish-harakatning kim yoki nima tomonidan bajarilishini bildiradigan bosh bo‘lak ega deyiladi"),
        rule("Ikkinchi darajali bo‘laklar",
             "Asosiy mazmun **bosh bo‘laklar**da. Ikkinchi darajali bo‘laklar ularga bog‘lanib, **mazmunni to‘ldiradi**: "
             "*Yosh sportchilar musobaqaga puxta tayyorlandilar* → bosh: **sportchilar tayyorlandilar**; ikkinchi "
             "darajali: *yosh, musobaqaga, puxta*.",
             25, "Ikkinchi darajali bo‘laklar bosh bo‘laklar bilan bog‘lanib, gapning mazmunini to‘ldiradi"),
    ],
    examples=[
        ex("Bo‘laklarni ajratish",
           "«Yosh sportchilar musobaqaga puxta tayyorlandilar» — «puxta» qaysi so‘roqqa javob?",
           ["Qanday tayyorlandilar?", "puxta — ikkinchi darajali bo‘lak."],
           "Qanday?", 25, "Yosh sportchilar musobaqaga puxta tayyorlandilar"),
    ],
    qs=[
        ch("Ega qaysi so‘roqlarga javob bo‘ladi?",
           ["Kim? Nima? Qayer?", "Nima qildi?", "Qanday?", "Nechta?"],
           ["Kim? Nima? Qayer?"],
           15, "ish-harakatning kim yoki nima tomonidan bajarilishini bildiradigan bosh bo‘lak ega deyiladi"),
        ch("«Onasi qiyqim matolar berdi» — ega qaysi?",
           ["onasi", "matolar", "berdi", "qiyqim"],
           ["Kim berdi? — onasi."],
           15, "Onasi qiyqim matolar berdi"),
        ch("Gapning asosiy mazmuni qaysi bo‘laklar orqali anglanadi?",
           ["bosh bo‘laklar", "ikkinchi darajali bo‘laklar", "tinish belgilari", "qo‘shimchalar"],
           ["Bosh bo‘laklar."],
           25, "Gapning asosiy mazmunini bosh bo‘laklar orqali anglaymiz"),
        ch("Ikkinchi darajali bo‘laklar nima qiladi?",
           ["gap mazmunini to‘ldiradi", "gapni tugatadi", "gapni so‘roqqa aylantiradi", "hech narsa"],
           ["To‘ldiradi."],
           25, "Ikkinchi darajali bo‘laklar bosh bo‘laklar bilan bog‘lanib, gapning mazmunini to‘ldiradi"),
        ch("«Yosh sportchilar musobaqaga puxta tayyorlandilar» — kesim qaysi?",
           ["tayyorlandilar", "sportchilar", "yosh", "musobaqaga"],
           ["Nima qildilar?"],
           25, "Yosh sportchilar musobaqaga puxta tayyorlandilar"),
        ch("Ikkinchi darajali bo‘laklar so‘roqqa javob bo‘ladimi?",
           ["ha", "yo‘q", "faqat ega bo‘lsa", "faqat she’rda"],
           ["Ha."],
           25, "Ikkinchi darajali bo‘laklar ham gapda ma‘lum bir so‘roqqa javob bo‘ladi"),
    ],
)

# 2 ─ So‘z tarkibi
lesson(
    "So‘z tarkibi: asos, asosdosh so‘zlar, qo‘shimchalar",
    cards=[
        rule("Asos va asosdosh so‘zlar",
             "Ma’no va shakl jihatdan **umumiy qismi** bor so‘zlar — **asosdosh**: *gul, gulchi, gulsiz*. Umumiy qism — "
             "**asos**: *zina — zinali — zinasiz*. *ko‘p* va *ko‘prik* asosdosh **emas** (ma’nosi boshqa).",
             44, "Ma‘no va shakl jihatdan umumiy qismga ega bo‘lgan so‘zlar asosdosh so‘zlar deyiladi"),
        rule("So‘z yasovchi qo‘shimchalar",
             "**Yangi ma’noli so‘z** hosil qiladi: **-chi, -kor** (Kim?): *temirchi, g‘allakor*; **-dosh**: *sinfdosh*; "
             "**-li, -siz**: *mevali, nursiz*; **-zor**: *mevazor*.",
             62, "Yangi ma‘noli so‘z hosil qiladigan so‘z yasovchi qo‘shimchalar"),
        rule("Bog‘lovchi qo‘shimchalar",
             "**-ning, -ni, -ga, -da, -dan** so‘zlarni gapda **bir-biriga bog‘laydi**: *Malika to‘garagiga boradi.*",
             66, "-ning, -ni, -ga, -da, -dan qo‘shimchalari gapda so‘zlarni bir-biriga bog‘laydi"),
    ],
    examples=[
        ex("Asosni topish",
           "«millatdosh» so‘zining asosi va qo‘shimchasi?",
           ["Umumiy qism: millat.", "Qo‘shimcha: -dosh."],
           "millat + -dosh", 44, "Meva - mevazor, kuch - kuchli, xatar - xatarsiz"),
    ],
    qs=[
        ch("Asosdosh so‘zlar qanday so‘zlar?",
           ["ma’no va shakl jihatdan umumiy qismi bor", "faqat bir xil eshitiladigan", "qarama-qarshi ma’noli",
            "bir harfli"],
           ["Umumiy qism."],
           44, "Ma‘no va shakl jihatdan umumiy qismga ega bo‘lgan so‘zlar asosdosh so‘zlar deyiladi"),
        ch("«zinali» so‘zining asosi qaysi?",
           ["zina", "zinal", "-li", "zi"],
           ["Umumiy qism — zina."],
           44, "Asosdosh so‘zlar uchun umumiy bo‘lgan qism asos deb nomlanadi"),
        ch("«ko‘p» va «ko‘prik» asosdosh so‘zlarmi?",
           ["yo‘q", "ha", "faqat yozuvda", "faqat og‘zaki"],
           ["Ma’nosi umumiy emas."],
           62, "ko‘prik so‘zi asosdosh so‘z emas"),
        ch("Qaysi qo‘shimcha Kim? so‘rog‘iga javob bo‘ladigan so‘z yasaydi?",
           ["-chi", "-li", "-siz", "-ga"],
           ["temir — temirchi."],
           52, "temir - temirchi g‘alla - g‘allakor"),
        ch("«nursiz» so‘zidagi yasovchi qo‘shimcha qaysi?",
           ["-siz", "-li", "-chi", "-dosh"],
           ["-siz."],
           52, "sinf - sinfdosh meva - mevali nur - nursiz"),
        ch("So‘zlarni gapda bir-biriga bog‘laydigan qo‘shimchalar qaysi?",
           ["-ning, -ni, -ga, -da, -dan", "-chi, -kor", "-li, -siz", "-dosh, -zor"],
           ["Bog‘lovchi qo‘shimchalar."],
           66, "-ning, -ni, -ga, -da, -dan qo‘shimchalari gapda so‘zlarni bir-biriga bog‘laydi"),
    ],
)

sys.exit(finish())
