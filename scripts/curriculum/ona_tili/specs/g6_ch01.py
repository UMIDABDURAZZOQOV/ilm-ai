"""Ona tili 6-sinf, 1–5-mavzular: Undalma, iboralar, nutq uslubi, yordamchi so‘zlar (PDF 5–77)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 1, "Til — muloqot vositasi", "grade6/g6-ch01-muloqot.json", first=1)

# 1 ─ Undalma va ko‘pnuqta
lesson(
    "Undalma va ko‘pnuqta",
    cards=[
        rule("Undalma",
             "Undalma — so‘zlovchining nutqi **qaratilgan shaxs yoki narsa**: *Bolalar, salomatligingiz o‘z qo‘lingizda!* "
             "Bir so‘z yoki birikma bo‘lishi mumkin: *Aziz yurtdoshlar, …*",
             31, "Undalma so‘zlovchining nutqi qaratilgan shaxs yoki narsani bildiradi"),
        rule("Undalmada vergul",
             "Gap **boshida** — undalmadan **keyin** vergul; **o‘rtasida** — **ikki yonidan**; **oxirida** — undan **oldin**: "
             "*O‘sha kuni, qizim, sendan hech kim ranjimagan edi.*",
             31, "Undalma gap boshida kelsa, undalmadan keyin; o‘rtasida kelsa, ikki yonidan"),
        card("Ko‘pnuqta (…)",
             "Fikr tugallanmay qolganda, so‘z tashlab ketilganda, dialogda suhbatdosh gapi **javobsiz qolganda** ko‘pnuqta "
             "qo‘yiladi.",
             19, "dialoglarda suhbatdoshning gapi javobsiz qolganda ham"),
    ],
    examples=[
        ex("Vergulni qo‘yish",
           "«Sen ham bor do‘stim» — undalma gap oxirida. Vergul qayerda?",
           ["Undalma — do‘stim.", "Oxirida — undan oldin vergul."],
           "Sen ham bor, do‘stim.", 31, "Undalma gap boshida kelsa, undalmadan keyin; o‘rtasida kelsa, ikki yonidan"),
    ],
    qs=[
        ch("Undalma nimani bildiradi?",
           ["nutq qaratilgan shaxs yoki narsani", "harakatni", "belgini", "sanoqni"],
           ["Murojaat."],
           31, "Undalma so‘zlovchining nutqi qaratilgan shaxs yoki narsani bildiradi"),
        ch("«Bolalar, salomatligingiz o‘z qo‘lingizda» — undalma qaysi?",
           ["Bolalar", "salomatligingiz", "qo‘lingizda", "o‘z"],
           ["Murojaat — bolalar."],
           31, "Bolalar, salomatligingiz o‘z qo‘lingizda ekanini unutmang"),
        ch("Undalma gap o‘rtasida kelsa, vergul qayerga qo‘yiladi?",
           ["ikki yonidan", "faqat oldidan", "faqat keyin", "qo‘yilmaydi"],
           ["Ikki yonidan."],
           31, "Undalma gap boshida kelsa, undalmadan keyin; o‘rtasida kelsa, ikki yonidan"),
        ch("Qaysi gapda vergul to‘g‘ri?",
           ["O‘sha kuni, qizim, sendan hech kim ranjimagan edi.", "O‘sha kuni qizim, sendan hech kim ranjimagan edi.",
            "O‘sha kuni, qizim sendan hech kim ranjimagan edi.", "O‘sha kuni qizim sendan, hech kim ranjimagan edi."],
           ["Ikki yonidan."],
           31, "O‘sha kuni, qizim, sendan hech kim ranjimagan edi"),
        ch("Dialogda suhbatdosh gapi javobsiz qolsa qanday belgi qo‘yiladi?",
           ["ko‘pnuqta", "undov", "qo‘shtirnoq", "qavs"],
           ["Ko‘pnuqta."],
           19, "dialoglarda suhbatdoshning gapi javobsiz qolganda ham"),
    ],
)

# 2 ─ Iboralar va nutq uslubi
lesson(
    "Iboralar va nutq uslublari",
    cards=[
        rule("Iboralar",
             "Iboralar **belgi, holat** yoki **harakat-holat**ni ifodalaydi: *qulog‘idan kun ko‘rinadi* (juda ozg‘in), "
             "*ko‘zi to‘rt bo‘ldi* (intizor), *quloqqa lag‘mon ilma* (aldama).",
             55, "Iboralar odatda belgini, holatni yoki harakat-holatni ifodalaydi"),
        rule("Iboralar va madaniy nutq",
             "*O‘ldi* o‘rniga **ko‘z yumdi, dunyodan o‘tdi** — iboralar hurmatsizlikning oldini oladi.",
             55, "ko‘z yumdi, dunyodan o‘tdi iboralarini qo‘llash"),
        rule("Nutq uslubi",
             "Adabiy tilning biror soha yoki vaziyatda qo‘llanadigan shakli — **nutq uslubi** (ilmiy, rasmiy, badiiy…). "
             "**Badiiy uslub** belgisi — **obrazlilik** va estetik ta’sir.",
             74, "Badiiy uslubning eng muhim belgisi obrazlilik va estetik jihatdan ta‘sir etishdir"),
    ],
    examples=[
        ex("Ibora ma’nosi",
           "«Akamni ko‘zim to‘rt bo‘lib kutdim» — ibora nimani bildiradi?",
           ["ko‘zim to‘rt bo‘ldi.", "Intizor bo‘lib — holat."],
           "intizor bo‘lib kutdim (holat)", 55, "Akamni ko‘zim to‘rt bo‘lib kutdim"),
    ],
    qs=[
        ch("Iboralar odatda nimani ifodalaydi?",
           ["belgi, holat yoki harakat-holatni", "faqat sanoqni", "faqat nomni", "tinish belgisini"],
           ["Belgi, holat, harakat."],
           55, "Iboralar odatda belgini, holatni yoki harakat-holatni ifodalaydi"),
        ch("«quloqqa lag‘mon ilma» qanday ma’noda?",
           ["aldama", "ovqat ber", "eshit", "tez gapir"],
           ["Harakat — aldama."],
           55, "quloqqa lag‘mon ilma"),
        ch("«qulog‘idan kun ko‘rinadi» kimga aytiladi?",
           ["juda ozg‘in odamga", "baxtli odamga", "aqlli odamga", "kar odamga"],
           ["Belgi — juda ozg‘in."],
           55, "Iboralar odatda belgini, holatni yoki harakat-holatni ifodalaydi"),
        ch("Madaniy nutqda «o‘ldi» o‘rniga qaysi ibora qo‘llanadi?",
           ["ko‘z yumdi", "qulog‘i ding", "boshi osmonda", "og‘zi qulog‘ida"],
           ["Hurmat bilan."],
           55, "ko‘z yumdi, dunyodan o‘tdi iboralarini qo‘llash"),
        ch("Adabiy tilning biror sohada qo‘llanadigan shakli nima?",
           ["nutq uslubi", "sheva", "ibora", "lug‘at"],
           ["Uslub."],
           74, "biror nutqiy vaziyatda qo‘llanadigan shakli nutq uslubi hisoblanadi"),
        ch("Badiiy uslubning eng muhim belgisi?",
           ["obrazlilik va estetik ta’sir", "faqat raqamlar", "qisqa buyruqlar", "atamalar ko‘pligi"],
           ["Obrazlilik."],
           74, "Badiiy uslubning eng muhim belgisi obrazlilik va estetik jihatdan ta‘sir etishdir"),
    ],
)

# 3 ─ Yordamchi so‘zlar
lesson(
    "Yordamchi so‘zlar: bog‘lovchi, yuklama, ko‘makchi",
    cards=[
        rule("Bog‘lovchi",
             "So‘z yoki gaplarni **bog‘lovchi** yordamchi so‘z: *va, ammo, lekin, chunki, yoki, goh…goh*.",
             60, "yordamchi so‘zlar bog‘lovchi deyiladi"),
        rule("Yuklama",
             "Gapga **so‘roq, ta’kid, gumon, o‘xshatish, inkor** kabi ma’no yuklaydi. So‘z-yuklamalar: *axir, hatto, faqat, "
             "go‘yo*; qo‘shimcha-yuklamalar: *-mi, -chi, -gina, -ku, -da*. **-ku, -da, -u(-yu), -a(-ya), -chi** "
             "chiziqcha bilan yoziladi: *sen-ku*.",
             62, "o‘zi qo‘shilgan so‘zdan chiziqcha bilan ajratib yoziladi"),
        rule("Ko‘makchi",
             "Turli ma’no beradi: *bilan, orqali* — vosita; *sababli, tufayli* — sabab; *uchun* — maqsad; *tomon, sari* — "
             "yo‘nalish; *kabi, singari* — o‘xshatish; *haqida, to‘g‘risida* — mavzu.",
             63, "Ko‘makchilar turli ma‘nolarni ifodalashga ham xizmat qiladi"),
    ],
    examples=[
        ex("Yuklama imlosi",
           "«sen + -ku» qanday yoziladi?",
           ["-ku — qo‘shimcha-yuklama.", "Chiziqcha bilan ajratiladi."],
           "sen-ku", 62, "o‘zi qo‘shilgan so‘zdan chiziqcha bilan ajratib yoziladi"),
    ],
    qs=[
        ch("So‘z yoki gaplarni bog‘laydigan yordamchi so‘z?",
           ["bog‘lovchi", "yuklama", "undalma", "ibora"],
           ["Bog‘lovchi."],
           60, "yordamchi so‘zlar bog‘lovchi deyiladi"),
        ch("Qaysi biri bog‘lovchi?",
           ["chunki", "hatto", "bilan", "-mi"],
           ["chunki."],
           60, "Bog‘lovchilardan so‘zlarni yoki sodda gaplarni o‘zaro bog‘lashda foydalaniladi"),
        ch("Gapga so‘roq, ta’kid, inkor kabi ma’no yuklovchi birlik?",
           ["yuklama", "ko‘makchi", "bog‘lovchi", "olmosh"],
           ["Yuklama."],
           62, "kabi ma‘nolarni yuklovchi so‘z va qo‘shimchalarga yuklamalar deyiladi"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["men-chi", "menchi", "men chi", "mench"],
           ["-chi chiziqcha bilan."],
           62, "o‘zi qo‘shilgan so‘zdan chiziqcha bilan ajratib yoziladi"),
        ch("«haqida» ko‘makchisi qanday ma’no beradi?",
           ["mavzu", "sabab", "yo‘nalish", "vosita"],
           ["Mavzu."],
           63, "haqida, to‘g‘risida"),
        ch("Yuklamalar qanday ikki guruhga bo‘linadi?",
           ["so‘z-yuklama va qo‘shimcha-yuklama", "sodda va qo‘shma", "ochiq va yopiq", "birlik va ko‘plik"],
           ["Ikki guruh."],
           62, "Ularning birinchi guruhi so‘z-yuklamalar, ikkinchi guruhi esa qo‘shimcha-yuklamalar sanaladi"),
    ],
)

sys.exit(finish())
