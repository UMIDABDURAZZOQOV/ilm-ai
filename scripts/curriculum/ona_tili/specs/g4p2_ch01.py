"""Ona tili 4-sinf, 2-qism: Otlarning kelishiklar bilan qo‘llanilishi (PDF 5–88)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p2", 1, "Kelishiklar", "grade4/g4p2-ch01-kelishiklar.json", first=1)

# 1 ─ Kelishiklar tizimi; bosh, qaratqich, tushum
lesson(
    "Oltita kelishik. Bosh, qaratqich, tushum kelishigi",
    cards=[
        rule("Kelishik qo‘shimchalari",
             "Otlarga qo‘shiladigan **-ning, -ni, -ga (-ka, -qa), -da, -dan** — kelishik qo‘shimchalari. Otlarda "
             "**oltita kelishik** bor.",
             12, "Otlarda oltita kelishik bor"),
        rule("Bosh kelishik",
             "**Kim? Nima? Qayer?** — qo‘shimchasiz: *bola, kitob, maktab*.",
             15, "Bosh kelishikdagi otlar Kim? Nima? Qayer? so‘roqlariga javob bo‘ladi"),
        rule("Qaratqich kelishigi",
             "**Kimning? Nimaning? Qayerning?** — **-ning**. **Otni otga** bog‘laydi: *bolaning kitobi*.",
             31, "Qaratqich kelishigi otni otga bog‘laydi"),
        rule("Tushum kelishigi",
             "**Kimni? Nimani? Qayerni?** — **-ni**. **Otni fe’lga** bog‘laydi: *kitobni o‘qidi*.",
             31, "Tushum kelishigi otni fe‘lga boglaydi"),
    ],
    examples=[
        ex("Kelishikni aniqlash",
           "«Vatanni sevmoq» — «Vatanni» qaysi kelishikda?",
           ["So‘rog‘i: nimani?", "-ni — tushum kelishigi."],
           "tushum kelishigi", 31, "Tushum kelishigi otni fe‘lga boglaydi"),
    ],
    qs=[
        ch("Otlarda nechta kelishik bor?",
           ["oltita", "beshta", "to‘rtta", "yettita"],
           ["Oltita."],
           12, "Otlarda oltita kelishik bor"),
        ch("Bosh kelishik qaysi so‘roqlarga javob bo‘ladi?",
           ["Kim? Nima? Qayer?", "Kimning?", "Kimni?", "Kimdan?"],
           ["Kim? Nima? Qayer?"],
           15, "Bosh kelishikdagi otlar Kim? Nima? Qayer? so‘roqlariga javob bo‘ladi"),
        ch("Qaratqich kelishigi qo‘shimchasi qaysi?",
           ["-ning", "-ni", "-ga", "-dan"],
           ["-ning."],
           13, "Qaratqich kelishigi Kimning? Nimaning? Qayerning? -ning"),
        ch("Qaratqich kelishigi otni nimaga bog‘laydi?",
           ["otga", "fe’lga", "songa", "hech nimaga"],
           ["Otga."],
           31, "Qaratqich kelishigi otni otga bog‘laydi"),
        ch("Tushum kelishigi otni nimaga bog‘laydi?",
           ["fe’lga", "otga", "sifatga", "songa"],
           ["Fe’lga."],
           31, "Tushum kelishigi otni fe‘lga boglaydi"),
        ch("«Nimani?» so‘rog‘i qaysi kelishikka xos?",
           ["tushum", "qaratqich", "chiqish", "bosh"],
           ["Tushum — -ni."],
           13, "Tushum kelishigi Kimni? Nimani? Qayerni? -ni"),
        ch("«bolaning kitobi» — «bolaning» qaysi kelishikda?",
           ["qaratqich", "tushum", "jo‘nalish", "bosh"],
           ["-ning."],
           22, "Qaratqich kelishigidagi otlar"),
    ],
)

# 2 ─ Jo‘nalish, o‘rin-payt, chiqish
lesson(
    "Jo‘nalish, o‘rin-payt va chiqish kelishigi",
    cards=[
        rule("Jo‘nalish kelishigi",
             "**Kimga? Nimaga? Qayerga?** — **-ga (-ka, -qa)**: *maktabga, ko‘chaga, bekka, qishloqqa*.",
             36, "Otlarga -ga (-ka, -qa) qo‘shimchalarini qo‘shish bilan hosil boladi"),
        rule("O‘rin-payt kelishigi",
             "**Kimda? Nimada? Qayerda?** — **-da**: *bog‘da, maktabda*. Asosan **fe’lga** bog‘lanadi.",
             41, "asosan, fe‘l so‘z turkumidagi so‘zlarga boglanib keladi"),
        rule("Chiqish kelishigi",
             "**Kimdan? Nimadan? Qayerdan?** — **-dan**: *uydan, kitobdan*. Otni **fe’lga** bog‘laydi.",
             47, "Chiqish kelishigi qo‘shimchasi otni fe‘l turkumidagi so‘zga bog‘laydi"),
    ],
    examples=[
        ex("Kelishikni aniqlash",
           "«Bolalar bog‘da o‘ynadi» — «bog‘da» qaysi kelishikda?",
           ["So‘rog‘i: qayerda?", "-da — o‘rin-payt."],
           "o‘rin-payt kelishigi", 41, "asosan, fe‘l so‘z turkumidagi so‘zlarga boglanib keladi"),
    ],
    qs=[
        ch("Jo‘nalish kelishigi qaysi so‘roqlarga javob bo‘ladi?",
           ["Kimga? Nimaga? Qayerga?", "Kimda?", "Kimdan?", "Kimni?"],
           ["-ga."],
           36, "Otlarga -ga (-ka, -qa) qo‘shimchalarini qo‘shish bilan hosil boladi"),
        ch("Jo‘nalish kelishigi qo‘shimchasining shakllari qaysilar?",
           ["-ga, -ka, -qa", "-da, -ta", "-dan, -tan", "-ni, -ning"],
           ["-ga (-ka, -qa)."],
           36, "Otlarga -ga (-ka, -qa) qo‘shimchalarini qo‘shish bilan hosil boladi"),
        ch("«Qayerda?» so‘rog‘i qaysi kelishikka xos?",
           ["o‘rin-payt", "chiqish", "jo‘nalish", "qaratqich"],
           ["-da."],
           13, "Kimda? Nimada? Qayerda? -da"),
        ch("Chiqish kelishigi qo‘shimchasi qaysi?",
           ["-dan", "-da", "-ga", "-ni"],
           ["-dan."],
           13, "Chiqish kelishigi Kimdan? Nimadan? Qayerdan? -dan"),
        ch("«Kitobdan bilim olaman» — «kitobdan» qaysi kelishikda?",
           ["chiqish", "o‘rin-payt", "tushum", "bosh"],
           ["Nimadan?"],
           47, "Chiqish kelishigidagi otlar Kimdan?, Nimadan?, Qayerdan? so‘roqlariga javob bo‘ladi"),
        ch("«Qishloqqa bordik» — «qishloqqa» qaysi kelishikda?",
           ["jo‘nalish", "chiqish", "o‘rin-payt", "qaratqich"],
           ["Qayerga? -qa."],
           36, "Otlarga -ga (-ka, -qa) qo‘shimchalarini qo‘shish bilan hosil boladi"),
    ],
)

sys.exit(finish())
