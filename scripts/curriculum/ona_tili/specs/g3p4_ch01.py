"""Ona tili 3-sinf, 4-qism: Son va fe’l (PDF 5–90)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g3-p4", 1, "Son va fe’l", "grade3/g3p4-ch01-son-fel.json", first=1)

# 1 ─ Son
lesson(
    "Son: sanoq va tartib sonlar, imlosi",
    cards=[
        rule("Son",
             "Shaxs va narsaning **sanog‘ini** bildirgan so‘z — **son**. **Nechta? Qancha?**: *o‘nta daftar, bir piyola suv*.",
             10, "Shaxs va narsaning sanog‘ini bildirgan so‘zlar son deyiladi"),
        rule("Tartib son",
             "**Nechanchi?** — tartib son. Sanoq songa **-inchi (-nchi)** qo‘shiladi: *yetmish + inchi — yetmishinchi*, "
             "*ikki + nchi — ikkinchi*.",
             16, "To‘rtinchi, to‘qqizinchi sonlari tartib sonlardir"),
        rule("Sonlarning yozilishi",
             "Uch xil: **harf** bilan — *to‘rtinchi qavat*; **arab raqami** — *2003-yil 1-sentabr*; **rim raqami** — "
             "*VI sinf, XXI asr*.",
             23, "Sonlar yozuvda uch xil ifodalanadi"),
    ],
    examples=[
        ex("Tartib son yasash",
           "«yetti» sanoq sonidan tartib son yasang.",
           ["Unli bilan tugaydi.", "-nchi qo‘shiladi."],
           "yettinchi", 16, "yetti + nchi - yettinchi"),
    ],
    qs=[
        ch("Son nimani bildiradi?",
           ["sanoqni", "belgini", "harakatni", "nomni"],
           ["Sanoq."],
           10, "Shaxs va narsaning sanog‘ini bildirgan so‘zlar son deyiladi"),
        ch("«to‘qqizinchi» qanday son?",
           ["tartib son", "sanoq son", "sifat", "ot"],
           ["Nechanchi?"],
           16, "To‘rtinchi, to‘qqizinchi sonlari tartib sonlardir"),
        ch("«ikki» sonidan tartib son qanday yasaladi?",
           ["ikkinchi", "ikkiinchi", "ikkita", "ikkilar"],
           ["-nchi."],
           16, "ikki + nchi - ikkinchi"),
        ch("«yuz» sonidan tartib son qanday yasaladi?",
           ["yuzinchi", "yuznchi", "yuzta", "yuzlab"],
           ["Undoshdan keyin -inchi."],
           16, "yuz + inchi - yuzinchi"),
        ch("«XXI asr» da son qanday yozilgan?",
           ["rim raqami bilan", "arab raqami bilan", "harf bilan", "rasm bilan"],
           ["Rim raqami."],
           23, "Rim raqamlari bilan: VI sinf, XXI asr"),
        ch("Sonlar yozuvda necha xil ifodalanadi?",
           ["uch xil", "bir xil", "ikki xil", "besh xil"],
           ["Harf, arab, rim."],
           23, "Sonlar yozuvda uch xil ifodalanadi"),
    ],
)

# 2 ─ Fe’l
lesson(
    "Fe’l: bo‘lishli va bo‘lishsiz",
    cards=[
        rule("Fe’l",
             "Shaxs va narsaning **harakatini** bildirgan so‘z — **fe’l**: Nima qildi? Nima qilyapti? Nima qiladi?",
             30, "Shaxs va narsaning harakatini bildirgan so‘zlar fe‘ deyiladi"),
        rule("Bo‘lishli va bo‘lishsiz",
             "*Keldi, bordi* — harakat **bajarilgan** (**bo‘lishli**). *Kelmadi, bormadi* — **bajarilmagan** "
             "(**bo‘lishsiz**). Bo‘lishsiz fe’l **-ma** bilan yasaladi.",
             55, "Kelmadi, bormadi, aytmadi kabi fe‘llar esa harakatning bajarilmaganini bildiradi"),
        rule("-may deb yoziladi",
             "So‘zlashuvda [bormiyman] deyilsa ham, doim **-may** yoziladi: **bormayman, so‘zlayman, yozmayman**.",
             49, "bormiyman - bormayman"),
    ],
    examples=[
        ex("Bo‘lishsiz shakl",
           "«aytdi» fe’lining bo‘lishsiz shakli?",
           ["-ma qo‘shiladi.", "Harakat bajarilmagan."],
           "aytmadi", 55, "Kelmadi, bormadi, aytmadi kabi fe‘llar esa harakatning bajarilmaganini bildiradi"),
    ],
    qs=[
        ch("Fe’l nimani bildiradi?",
           ["harakatni", "belgini", "sanoqni", "nomni"],
           ["Harakat."],
           30, "Shaxs va narsaning harakatini bildirgan so‘zlar fe‘ deyiladi"),
        ch("«bordi» qanday fe’l?",
           ["bo‘lishli", "bo‘lishsiz", "fe’l emas", "son"],
           ["Bajarilgan."],
           55, "Keldi, bordi, aytdi kabi fe‘llar harakatning bajarilganini bildiradi"),
        ch("«kelmadi» qanday fe’l?",
           ["bo‘lishsiz", "bo‘lishli", "sifat", "ot"],
           ["Bajarilmagan."],
           55, "Kelmadi, bormadi, aytmadi kabi fe‘llar esa harakatning bajarilmaganini bildiradi"),
        ch("Bo‘lishsiz fe’l qaysi qo‘shimcha bilan yasaladi?",
           ["-ma", "-lar", "-chi", "-li"],
           ["-ma."],
           55, "Kelmadi, bormadi, aytmadi kabi fe‘llar esa harakatning bajarilmaganini bildiradi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["yozmayman", "yozmiyman", "yozmeyman", "yozmayiman"],
           ["Doim -may."],
           49, "yozmiyman - yozmayman"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["bormayman", "bormiyman", "bormaymen", "bormeyman"],
           ["Doim -may."],
           49, "bormiyman - bormayman"),
    ],
)

sys.exit(finish())
