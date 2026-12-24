"""Ona tili 3-sinf, 3-qism: Ot va sifat (PDF 5–96)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g3-p3", 1, "Ot va sifat", "grade3/g3p3-ch01-ot-sifat.json", first=1)

# 1 ─ Ot
lesson(
    "Ot: birlik, ko‘plik va yasalishi",
    cards=[
        rule("Ot",
             "**Kim? Nima?** so‘rog‘iga javob bo‘lgan so‘zlar — **ot**: *tikuvchi, qalam, ota, randa, maktab*. Hayvonlarga "
             "qo‘yilgan **nomlar** bosh harf bilan yoziladi.",
             16, "Tikuvchi, qalam, ota, randa, maktab kabi so‘zlar ot hisoblanadi"),
        rule("Birlik va ko‘plik",
             "Otlar **birlik** (*o‘quvchi* — Kim?) va **ko‘plik** (*o‘quvchilar* — Kimlar?) shaklida keladi. **-lar** "
             "birlikdan ko‘plik hosil qiladi.",
             47, "-lar qo‘shimchasi birlikdagi otdan ko‘plikdagi otni hosil qiladi"),
        rule("Ot yasovchi qo‘shimchalar",
             "**-chi, -kor, -dosh, -zor, -loq** va boshqalar ot yasaydi: *baliqchi, paxtakor, sinfdosh, olmazor, o‘tloq*.",
             57, "-chi, -kor, -dosh, -zor, -loq qo‘shimchalaridan mosini qo‘shib"),
    ],
    examples=[
        ex("Ot yasash",
           "«olma» so‘ziga -zor qo‘shing. Qanday so‘z hosil bo‘ladi?",
           ["olma + -zor.", "Olma daraxtlari ko‘p joy."],
           "olmazor", 58, "-chi, -zor, -dosh, -kor, -k, -q"),
    ],
    qs=[
        ch("Ot qaysi so‘roqlarga javob bo‘ladi?",
           ["Kim? Nima?", "Qanday?", "Nima qildi?", "Nechta?"],
           ["Kim? Nima?"],
           16, "Tikuvchi, qalam, ota, randa, maktab kabi so‘zlar ot hisoblanadi"),
        ch("Qaysi so‘z ot?",
           ["randa", "chiroyli", "yugurdi", "beshta"],
           ["Nima? — randa."],
           16, "Tikuvchi, qalam, ota, randa, maktab kabi so‘zlar ot hisoblanadi"),
        ch("Ko‘plikdagi shaxs oti qaysi so‘roqqa javob?",
           ["Kimlar?", "Kim?", "Nima?", "Qanday?"],
           ["Kimlar?"],
           47, "-lar qo‘shimchasi birlikdagi otdan ko‘plikdagi otni hosil qiladi"),
        ch("Birlikdan ko‘plik qaysi qo‘shimcha bilan hosil bo‘ladi?",
           ["-lar", "-chi", "-li", "-siz"],
           ["-lar."],
           47, "-lar qo‘shimchasi birlikdagi otdan ko‘plikdagi otni hosil qiladi"),
        ch("Qaysi qo‘shimcha ot yasaydi?",
           ["-dosh", "-lar", "-ning", "-ga"],
           ["sinf — sinfdosh."],
           58, "-chi, -zor, -dosh, -kor, -k, -q"),
        ch("Itning laqabi qanday yoziladi?",
           ["bosh harf bilan", "kichik harf bilan", "qo‘shtirnoqda", "qavsda"],
           ["Hayvon nomi — bosh harf."],
           33, "Hayvon va parrandalarga qo‘yilgan nomlar bosh harf bilan yoziladi"),
    ],
)

# 2 ─ Sifat
lesson(
    "Sifat: ma’nosi, yasalishi va yozilishi",
    cards=[
        rule("Sifat",
             "Shaxs-narsa **belgisini** bildirgan so‘z — **sifat** (Qanday? Qanaqa?). Otga bog‘lanadi: *oq kema, katta "
             "ko‘cha, yashil bog‘lar*. **Rang, maza, shakl, hajm**, xususiyatni bildiradi.",
             63, "Shaxs-narsa belgisini bildirgan so‘zlar sifat deyiladi"),
        rule("-li, -dor, -siz",
             "**-li, -dor** — belgiga **ega**: *mevali, guldor*. **-siz** — belgiga **ega emas**: *nursiz*.",
             80, "-li, -dor qo‘shimchalari yordamida hosil qilingan sifatlar belgiga egalik ma‘nosini"),
        rule("Sifatlarning yozilishi",
             "Uch xil: **chiziqcha** bilan — *to‘ppa-to‘g‘ri, kap-katta*; **qo‘shib** — *oppoq*; **ajratib** — *to‘q qizil, "
             "tim qora*.",
             94, "Sifatlar uch xil yoziladi"),
    ],
    examples=[
        ex("Sifat yasash",
           "«gul» otidan belgiga ega ekanini bildiruvchi sifat yasang.",
           ["-dor qo‘shamiz.", "Gulli, gul bor."],
           "guldor", 80, "-li, -dor qo‘shimchalari yordamida hosil qilingan sifatlar belgiga egalik ma‘nosini"),
    ],
    qs=[
        ch("Sifat nimani bildiradi?",
           ["shaxs-narsa belgisini", "harakatni", "sanoqni", "nomni"],
           ["Belgi."],
           63, "Shaxs-narsa belgisini bildirgan so‘zlar sifat deyiladi"),
        ch("«katta ko‘cha» birikmasida sifat qaysi?",
           ["katta", "ko‘cha", "ikkalasi", "hech qaysi"],
           ["Qanday ko‘cha?"],
           63, "oq kema, katta ko‘cha, yashil bog‘lar"),
        ch("-siz qo‘shimchali sifat qanday ma’no beradi?",
           ["belgiga ega emaslik", "belgiga egalik", "ko‘plik", "harakat"],
           ["Ega emas."],
           80, "-siz qo‘shimchasi yordamida yasalgan sifatlar esa belgiga ega emaslik ma‘nosini bildiradi"),
        ch("Qaysi sifat to‘g‘ri yozilgan?",
           ["oppoq", "op-poq", "op poq", "opoq"],
           ["Qo‘shib yoziladi."],
           94, "Qo‘shib yoziladi: oppoq"),
        ch("Qaysi sifat to‘g‘ri yozilgan?",
           ["kap-katta", "kapkatta", "kap katta", "kapatta"],
           ["Chiziqcha bilan."],
           94, "Chiziqcha bilan yoziladi: to‘ppa-to‘g‘ri, kap-katta"),
        ch("Qaysi sifat to‘g‘ri yozilgan?",
           ["to‘q qizil", "to‘qqizil", "to‘q-qizil", "toq qizil"],
           ["Ajratib yoziladi."],
           94, "Ajratib yoziladi: to‘q qizil, tim qora, to‘q yashil"),
        ch("Sifat nimalarni bildirishi mumkin?",
           ["rang, maza, shakl, hajm", "faqat harakat", "faqat ism", "faqat son"],
           ["Belgilar."],
           74, "Sifatlar shaxs va narsaning rangini, mazasini, shaklini, hajmini"),
    ],
)

sys.exit(finish())
