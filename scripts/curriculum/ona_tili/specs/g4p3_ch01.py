"""Ona tili 4-sinf, 3-qism: Sifat va son (PDF 5–98)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p3", 1, "Sifat va son", "grade4/g4p3-ch01-sifat-son.json", first=1)

# 1 ─ Sifat
lesson(
    "Sifat: yasalishi va imlosi",
    cards=[
        rule("Sifat",
             "Shaxs-narsa **belgisini** bildirgan so‘z — **sifat** (Qanday? Qanaqa?).",
             11, "Shaxs-narsa belgisini bildirgan so‘z sifat deyiladi"),
        rule("Sifat yasovchi qo‘shimchalar",
             "**-li, -siz, -dor**: *bilim — bilimli o‘quvchi*, *shakar — shakarsiz qahva*, *pul — puldor inson*.",
             48, "bilim - bilimli o‘quvchi, shakar - shakarsiz qahva, pul - puldor inson"),
        rule("Imlosi",
             "Belgini kuchaytiruvchi/ozaytiruvchi sifatlar: **chiziqcha** bilan — *to‘ppa-to‘g‘ri, sap-sariq*; **qo‘shib** — "
             "*oppoq, ko‘kimtir*; **ajratib** — *to‘q qizil, och pushti*.",
             54, "Belgini kuchaytirib yoki ozaytirib ko‘rsatuvchi sifatlar"),
    ],
    examples=[
        ex("Sifat yasash",
           "«shakar» otidan «shakari yo‘q» ma’nosidagi sifat yasang.",
           ["Belgiga ega emaslik.", "-siz qo‘shiladi."],
           "shakarsiz", 48, "bilim - bilimli o‘quvchi, shakar - shakarsiz qahva, pul - puldor inson"),
    ],
    qs=[
        ch("Sifat nimani bildiradi?",
           ["belgini", "harakatni", "sanoqni", "shaxsni"],
           ["Belgi."],
           11, "Shaxs-narsa belgisini bildirgan so‘z sifat deyiladi"),
        ch("«bilimli» so‘zidagi yasovchi qo‘shimcha qaysi?",
           ["-li", "-im", "-lim", "-bil"],
           ["bilim + -li."],
           48, "bilim - bilimli o‘quvchi, shakar - shakarsiz qahva, pul - puldor inson"),
        ch("«puldor» so‘zi qanday hosil bo‘lgan?",
           ["pul + -dor", "pu + ldor", "puld + or", "pul + -or"],
           ["-dor."],
           48, "bilim - bilimli o‘quvchi, shakar - shakarsiz qahva, pul - puldor inson"),
        ch("Qaysi sifat to‘g‘ri yozilgan?",
           ["sap-sariq", "sapsariq", "sap sariq", "sab-sariq"],
           ["Chiziqcha bilan."],
           54, "to‘ppa-to‘g‘ri, sap-sariq"),
        ch("Qaysi sifat qo‘shib yoziladi?",
           ["ko‘kimtir", "to‘q qizil", "och pushti", "sap-sariq"],
           ["oppoq, ko‘kimtir."],
           54, "Qo‘shib yoziladi: oppoq, ko‘kimtir"),
        ch("Qaysi sifat ajratib yoziladi?",
           ["och pushti", "oppoq", "ko‘kimtir", "to‘ppa-to‘g‘ri"],
           ["to‘q qizil, och pushti."],
           54, "Belgini kuchaytirib yoki ozaytirib ko‘rsatuvchi sifatlar"),
    ],
)

# 2 ─ Son
lesson(
    "Son: tartib sonlar va ularning yozilishi",
    cards=[
        rule("Son",
             "Shaxs va narsaning **sanog‘ini** bildirgan so‘z — **son**.",
             66, "Shaxs va narsaning sanog‘ini bildirgan so‘zlar son deyiladi"),
        rule("Tartib son",
             "Sanoq songa **-inchi (-nchi)** qo‘shilsa — **tartib son**: *oltmish — oltmishinchi*, *yetti — yettinchi*.",
             73, "Sanoq sonlarga -inchi (-nchi) qo‘shimchasini qo‘shish bilan tartib son hosil qilinadi"),
        rule("Raqam bilan yozish",
             "Tartib son **raqam** bilan yozilsa — **chiziqcha (-)**: *5-sinf*. **So‘z** bilan yozilsa — chiziqcha o‘rniga "
             "**-inchi**: *beshinchi sinf*.",
             76, "Tartib sonlar raqam bilan yozilganda (-) bilan yoziladi"),
    ],
    examples=[
        ex("Raqam bilan yozish",
           "«to‘rtinchi sinf» ni raqam bilan yozing.",
           ["Tartib son.", "Raqamdan keyin chiziqcha."],
           "4-sinf", 76, "Tartib sonlar raqam bilan yozilganda (-) bilan yoziladi"),
    ],
    qs=[
        ch("Son nimani bildiradi?",
           ["sanoqni", "belgini", "harakatni", "nomni"],
           ["Sanoq."],
           66, "Shaxs va narsaning sanog‘ini bildirgan so‘zlar son deyiladi"),
        ch("Tartib son qaysi qo‘shimcha bilan yasaladi?",
           ["-inchi (-nchi)", "-ta", "-lar", "-li"],
           ["-inchi."],
           73, "Sanoq sonlarga -inchi (-nchi) qo‘shimchasini qo‘shish bilan tartib son hosil qilinadi"),
        ch("«oltmish» dan tartib son qaysi?",
           ["oltmishinchi", "oltmishnchi", "oltmishta", "oltmishlab"],
           ["-inchi."],
           73, "Sanoq sonlarga -inchi (-nchi) qo‘shimchasini qo‘shish bilan tartib son hosil qilinadi"),
        ch("Tartib son raqam bilan qanday yoziladi?",
           ["5-sinf", "5 sinf", "5inchi sinf", "5-inchi sinf"],
           ["Chiziqcha bilan."],
           76, "Tartib sonlar raqam bilan yozilganda (-) bilan yoziladi"),
        ch("Tartib son so‘z bilan yozilganda chiziqcha o‘rniga nima qo‘shiladi?",
           ["-inchi", "-ta", "nuqta", "hech narsa"],
           ["-inchi."],
           76, "chiziqcha o‘rniga -inchi qo‘shimchasi qo‘shiladi"),
    ],
)

sys.exit(finish())
