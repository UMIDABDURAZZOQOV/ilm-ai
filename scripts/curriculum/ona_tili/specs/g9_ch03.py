"""Ona tili 9-sinf, 3-bo‘lim: Bog‘langan qo‘shma gaplar (PDF 26–40).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 3, "Bog‘langan qo‘shma gaplar", "grade9/g9-ch03-boglangan.json", first=5)

# 5 ─ Bog‘langan qo‘shma gap: biriktiruv va zidlov
lesson(
    "Bog‘langan qo‘shma gap: biriktiruv va zidlov bog‘lovchilari",
    cards=[
        rule("Bog‘langan qo‘shma gap",
             "Qismlari **teng bog‘lovchilar**, **bo‘lsa, esa** so‘zlari, **-u (-yu), -da** yuklamalari yordamida "
             "bog‘langan gap — **bog‘langan qo‘shma gap**.",
             26, "Qismlari teng bog‘lovchilar, bo‘lsa, esa so‘zlari"),
        rule("Biriktiruv bog‘lovchisi",
             "**Va, hamda** qismlar o‘rtasidagi **payt** yoki **sabab-natija** munosabatini bildiradi. Sabab-natijada "
             "ikkinchi qism oldiga **«natijada»** so‘zini qo‘yish mumkin. Ba’zan **-u (-yu), -da** ham shu vazifani "
             "bajaradi.",
             28, "Biriktiruv bog‘lovchisi qo‘shma gapning payt, sabab-natija"),
        rule("Zidlov bog‘lovchilari",
             "**Ammo, lekin, biroq** qismlar o‘rtasidagi **zidlikni** bildiradi. Ular **ikkinchi qism boshida** "
             "keladi, qismlar **vergul** bilan ajratiladi. **-u (-yu), -da** ham zidlash, ketma-ketlikni bildiradi.",
             30, "Zidlov bog‘lovchilari qo‘shma gapning ikkinchi qismi boshida qo‘llanadi"),
    ],
    examples=[
        ex("Sabab-natija",
           "«Anor so‘zlar va Zaynab qalbi Tol bargiday dir-dir qaltirar.»",
           ["Ikkinchi qism oldiga «natijada» qo‘yib ko‘ramiz: «Anor so‘zlar, natijada Zaynab qalbi qaltirar».",
            "Ma’no saqlandi — sabab-natija munosabati."],
           "va — biriktiruv, sabab-natija", 28, "Anor so‘zlar va Zaynab qalbi Tol bargiday"),
        ex("Zidlik",
           "«Oy yoritadi, lekin isitmaydi.»",
           ["Birinchi qism: yoritadi. Ikkinchi qism: isitmaydi.", "«lekin» zidlikni bildiradi, oldidan vergul."],
           "lekin — zidlov bog‘lovchisi", 30, "Oy yoritadi, lekin isitmaydi"),
    ],
    qs=[
        ch("Bog‘langan qo‘shma gap qismlari nima yordamida bog‘lanadi?",
           ["teng bog‘lovchilar, bo‘lsa, esa, -u (-yu), -da", "ergashtiruvchi bog‘lovchilar", "faqat ohang",
            "nisbiy so‘zlar"],
           ["Teng bog‘lovchilar va ularga teng vositalar."],
           26, "Qismlari teng bog‘lovchilar, bo‘lsa, esa so‘zlari"),
        ch("Biriktiruv bog‘lovchisi qismlar o‘rtasida qanday munosabatni bildiradi?",
           ["payt, sabab-natija", "zidlik", "inkor", "galma-gallik"],
           ["Payt va sabab-natija."],
           28, "Biriktiruv bog‘lovchisi qo‘shma gapning payt, sabab-natija"),
        ch("Sabab-natija munosabatida ikkinchi qism oldiga qaysi so‘zni qo‘yish mumkin?",
           ["natijada", "lekin", "yoki", "na"],
           ["«natijada»."],
           28, "ikkinchi qism oldidan natijada so‘zini qo‘yish mumkin"),
        ch("«Shu onda chiroq o‘chdi va birdaniga o‘q uzildi.» Qismlarni qaysi bog‘lovchi bog‘lagan?",
           ["va", "shu", "birdaniga", "onda"],
           ["«va» — biriktiruv bog‘lovchisi."],
           26, "Shu onda chiroq o‘chdi va birdaniga o‘q uzildi"),
        ch("«Yo‘lovchining o‘zi ichkariga kirdi-yu, ikki ko‘zi tashqarida qoldi.» Qismlarni nima bog‘lagan?",
           ["-yu yuklamasi", "va bog‘lovchisi", "faqat ohang", "chunki"],
           ["«kirdi-yu» — -yu yuklamasi."],
           26, "ichkariga kirdi-yu, ikki ko‘zi tashqarida qoldi"),
        ch("«Kechasi yana qor yog‘gan, biroq havo unchalik sovuq emas edi.» «Biroq» qanday bog‘lovchi?",
           ["zidlov", "biriktiruv", "ayiruv", "inkor"],
           ["Zidlikni bildiradi."],
           29, "Kechasi yana qor yog‘gan, biroq havo unchalik sovuq emas edi"),
        ch("Zidlov bog‘lovchisi qo‘shma gapning qayerida qo‘llanadi?",
           ["ikkinchi qism boshida", "birinchi qism boshida", "gap oxirida", "birinchi qism oxirida"],
           ["Ikkinchi qism boshida."],
           30, "Zidlov bog‘lovchilari qo‘shma gapning ikkinchi qismi boshida qo‘llanadi"),
        ch("Zidlov bog‘lovchili qo‘shma gap qismlari qanday ajratiladi?",
           ["vergul bilan", "nuqta bilan", "ikki nuqta bilan", "ajratilmaydi"],
           ["Vergul bilan."],
           30, "qo‘shma gap qismlari vergul bilan ajratiladi"),
        ch("-u (-yu), -da yuklamalari qismlar o‘rtasida qanday munosabatni ham bildiradi?",
           ["zidlash, ketma-ketlik", "faqat inkor", "faqat shart", "faqat so‘roq"],
           ["Zidlash va ketma-ketlik."],
           30, "ular o‘rtasida zidlash, ketma"),
        txt("«Oy yoritadi, ... isitmaydi.» Bo‘shliqqa mos zidlov bog‘lovchisini yozing («l» bilan boshlanadi).",
            "lekin", ["«Oy yoritadi, lekin isitmaydi»."],
            30, "Oy yoritadi, lekin isitmaydi"),
    ],
)

# 6 ─ Ayiruv, inkor bog‘lovchilari; bo‘lsa, esa
lesson(
    "Ayiruv va inkor bog‘lovchilari; bo‘lsa, esa",
    cards=[
        rule("Ayiruv bog‘lovchilari",
             "**Yo (yoki), goh...goh, dam...dam, ba’zan...ba’zan** voqealarning **galma-gal** ro‘y berishini yoki "
             "**faqat bittasi** yuzaga chiqishini bildiradi. **Yo (yoki)** yolg‘iz ham, takror ham keladi; qolganlari "
             "takror keladi. Takror bog‘lovchidan oldin **vergul** qo‘yiladi.",
             32, "Ayiruv bog‘lovchilari qo‘shma gap qismlarini bog‘lash bilan birga"),
        rule("Inkor bog‘lovchisi",
             "**Na..., na...** qismlarni bog‘lab, harakat yoki belgining **inkorini** bildiradi. Kesim bo‘lishli "
             "shaklda (*bor, mavjud*) bo‘lsa ham, **mazmun inkor** anglashiladi. Takror bog‘lovchidan oldin vergul.",
             34, "Inkor bog‘lovchisi bog‘langan qo‘shma gap qismlarini bog‘lash"),
        rule("Bo‘lsa, esa",
             "**Bo‘lsa, esa** qismlar o‘rtasidagi **qiyoslash va zidlash** munosabatini bildiradi va "
             "**qiyoslanuvchi bo‘lakdan so‘ng** keladi: «Oy tunda kerak, **aql esa** kunda kerak».",
             36, "qiyoslash va zidlash munosabati mavjudligini ifodalaydi"),
    ],
    examples=[
        ex("Galma-gallik",
           "«Dam jahlim chiqadi, dam kulgim qistaydi.»",
           ["Ikki holat navbatma-navbat ro‘y beradi.", "«dam..., dam...» — takror ayiruv bog‘lovchisi, ikkinchisidan "
            "oldin vergul."],
           "dam..., dam... — ayiruv", 32, "Dam jahlim chiqadi, dam kulgim qistaydi"),
        ex("Qiyoslash",
           "«Oy tunda kerak, aql esa kunda kerak.»",
           ["Oy va aql qiyoslanmoqda.", "«esa» qiyoslanuvchi «aql» so‘zidan keyin kelgan."],
           "esa — qiyoslash", 36, "Oy tunda kerak, aql esa kunda kerak"),
    ],
    qs=[
        ch("Ayiruv bog‘lovchilari qanday ma’noni ta’kidlaydi?",
           ["voqealarning galma-gal yoki bittasining ro‘y berishini", "zidlikni", "inkorni", "sabab-natijani"],
           ["Galma-gallik yoki bittasining yuzaga chiqishi."],
           32, "galma-gal ro‘y berishini yoki ulardan faqat bittasining"),
        ch("Qaysi ayiruv bog‘lovchisi yolg‘iz holda ham qo‘llanadi?",
           ["yo (yoki)", "goh", "dam", "ba’zan"],
           ["Yo (yoki)."],
           32, "Yo (yoki) bog‘lovchisi yolg‘iz holda ham"),
        ch("Takror qo‘llangan ayiruv bog‘lovchisidan oldin qanday belgi qo‘yiladi?",
           ["vergul", "tire", "nuqta", "ikki nuqta"],
           ["Vergul."],
           32, "takror qo‘llanayotgan bog‘lovchidan oldin vergul qo‘yiladi"),
        ch("«Yo siz keling, yo men boray.» Qismlar qanday bog‘lovchi bilan bog‘langan?",
           ["ayiruv", "zidlov", "inkor", "biriktiruv"],
           ["Yo..., yo... — ayiruv."],
           32, "Yo siz keling, yo men boray"),
        ch("Inkor bog‘lovchisi qaysi?",
           ["na..., na...", "yo..., yo...", "goh..., goh...", "ammo"],
           ["Na..., na..."],
           34, "Mahmuda na birovga biron ish aytdi, na murod"),
        ch("Inkor bog‘lovchili gapda kesim bo‘lishli shaklda bo‘lsa, mazmun qanday anglashiladi?",
           ["inkor tarzida", "tasdiq tarzida", "so‘roq tarzida", "buyruq tarzida"],
           ["Inkor tarzida."],
           34, "mazmun inkor tarzida anglashiladi"),
        ch("«Na so‘zlarida ma’no bor, na ishlarida hayo bor.» Bu qanday qo‘shma gap?",
           ["inkor bog‘lovchili bog‘langan qo‘shma gap", "ayiruv bog‘lovchili qo‘shma gap",
            "ergashgan qo‘shma gap", "bog‘lovchisiz qo‘shma gap"],
           ["Na..., na... — inkor."],
           35, "Na so‘zlarida ma‘no bor, na ishlarida hayo bor"),
        ch("Bo‘lsa, esa so‘zlari qanday munosabatni bildiradi?",
           ["qiyoslash va zidlash", "payt", "inkor", "galma-gallik"],
           ["Qiyoslash va zidlash."],
           36, "qiyoslash va zidlash munosabati mavjudligini ifodalaydi"),
        ch("Bo‘lsa, esa so‘zlari qayerda keladi?",
           ["qiyoslanuvchi bo‘lakdan so‘ng", "gap boshida", "gap oxirida", "birinchi qism boshida"],
           ["Qiyoslanuvchi bo‘lakdan so‘ng."],
           36, "Bo‘lsa, esa so‘zlari qiyoslanuvchi bo‘lakdan so‘ng keladi"),
        txt("«To‘g‘ri til tosh yoradi, egri til ... bosh yoradi.» Bo‘shliqqa mos so‘zni yozing («e» bilan "
            "boshlanadi).",
            "esa", ["«egri til esa bosh yoradi»."],
            36, "To‘g‘ri til tosh yoradi, egri til esa bosh yoradi"),
    ],
)

sys.exit(finish())
