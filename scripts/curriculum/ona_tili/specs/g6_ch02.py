"""Ona tili 6-sinf, 6–12-mavzular: Qo‘shma so‘zlar, o‘zlashma so‘zlar, qisqartmalar, ko‘makchi fe’l (PDF 78–141)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 2, "So‘z tuzilishi va imlosi", "grade6/g6-ch02-soz-imlosi.json", first=4)

# 4 ─ Qo‘shma otlar va qo‘shma sifatlar imlosi
lesson(
    "Qo‘shma otlar va qo‘shma sifatlar imlosi",
    cards=[
        rule("Asos va qo‘shma ot",
             "**Asos** — so‘zning asosiy ma’nosini beruvchi, mustaqil qo‘llana oladigan qism (*gul+don*). Birdan ortiq "
             "asosdan tuzilgan ot — **qo‘shma ot**: *tuyaqush, o‘rdakburun*.",
             83, "Birdan ortiq asosdan tarkib topgan otlar qo‘shma otlar sanaladi"),
        rule("Qo‘shma otlar imlosi",
             "Turdosh qo‘shma otlar **qo‘shib**: *qorbo‘ron, ko‘ksulton*. Ikkinchi qismi **turdosh ot** bo‘lgan atoqli otlar "
             "**qo‘shib**: *Beshariq, Qashqadaryo*. Ikkinchi qismi **atoqli ot** bo‘lsa — **ajratib**: *Janubiy Amerika, "
             "Quyi Chirchiq*.",
             84, "Ikkinchi qismi atoqli otdan iborat bo‘lgan qo‘shma otlar esa ajratib yoziladi"),
        rule("Qo‘shma va juft sifatlar",
             "Qo‘shma sifat **qo‘shib**: *quyonyurak, devqomat, mehnatsevar*. Juft va takror sifat **chiziqcha** bilan: "
             "*baxtli-taxtli, yo‘l-yo‘l*. **-u/-yu** bilan bog‘lansa — **ajratib**: *yakka-yu yagona*.",
             92, "Qo‘shma sifatlar asosan qo‘shib yoziladi: quyonyurak, devqomat, mehnatsevar"),
    ],
    examples=[
        ex("Qo‘shib yoki ajratib",
           "«Janubiy Amerika» nega ajratib yoziladi?",
           ["Ikkinchi qism — Amerika — atoqli ot.", "Shuning uchun ajratib."],
           "ikkinchi qismi atoqli ot", 84, "Janubiy Amerika, Quyi Chirchiq"),
    ],
    qs=[
        ch("Qo‘shma ot nima?",
           ["birdan ortiq asosdan tuzilgan ot", "ko‘plikdagi ot", "qisqartma", "juft so‘z"],
           ["Ikki asos."],
           83, "Birdan ortiq asosdan tarkib topgan otlar qo‘shma otlar sanaladi"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["qorbo‘ron", "qor bo‘ron", "qor-bo‘ron", "qorbo‘-ron"],
           ["Turdosh qo‘shma ot — qo‘shib."],
           83, "qorbo‘ron, qizilishton, ko‘ksulton"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["Quyi Chirchiq", "Quyichirchiq", "Quyi-Chirchiq", "quyi Chirchiq"],
           ["Ikkinchi qism atoqli — ajratib."],
           84, "Janubiy Amerika, Quyi Chirchiq"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["Beshariq", "Besh ariq", "Besh-ariq", "Besh Ariq"],
           ["Ikkinchi qism turdosh — qo‘shib."],
           84, "Ikkinchi qismi turdosh otdan iborat bo‘lgan atoqli otlar qo‘shib yoziladi"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["mehnatsevar", "mehnat sevar", "mehnat-sevar", "mehnatsevvar"],
           ["Qo‘shma sifat — qo‘shib."],
           92, "Qo‘shma sifatlar asosan qo‘shib yoziladi: quyonyurak, devqomat, mehnatsevar"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["yakka-yu yagona", "yakka-yu-yagona", "yakkayu yagona", "yakka yu yagona"],
           ["-yu bilan — ajratib."],
           92, "ular ajratib yoziladi: yakka-yu yagona"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["baxtli-taxtli", "baxtli taxtli", "baxtlitaxtli", "baxtli-yu taxtli"],
           ["Juft sifat — chiziqcha."],
           92, "Juft va takror sifat qismlari chiziqcha bilan yoziladi: baxtli-taxtli"),
    ],
)

# 5 ─ O‘z va o‘zlashma so‘zlar; ya’ni; hisbelgi
lesson(
    "O‘z va o‘zlashma so‘zlar; «ya’ni»; hisbelgi",
    cards=[
        rule("O‘z qatlam",
             "Qadimdan qo‘llanib kelinayotgan **umumturkiy va o‘zbekcha** so‘zlar: *quvonch, oyoq, ko‘klam, ikki, bugun*.",
             117, "O‘z qatlamdagi so‘zlar tilimizda qadimdan qo‘llab kelinayotgan so‘zlardir"),
        rule("O‘zlashma qatlam",
             "**Arab, fors, Yevropa** tillaridan kirgan so‘zlar: *kitob, she’r, bahor, non, pul, brifing, dizayn*.",
             117, "o‘zlashgan so‘zlar esa o‘zlashma qatlamni tashkil etadi"),
        rule("«Ya’ni»",
             "Aniqlik kiritish, izohlash uchun; **oldidan vergul**: *Sarvar, ya’ni kenja ukam endi uchga kirdi.*",
             121, "so‘zidan oldin vergul qo‘yiladi"),
        card("Hisbelgi (emoji)",
             "Faqat **norasmiy** matn va shaxsiy yozishmalarda qo‘llanadi; tinish belgisi vazifasini bajarmaydi.",
             123, "Hisbelgi rasmiy bo‘lmagan matnlarda, shaxsiy yozishmalarda qo‘llanadi"),
    ],
    examples=[
        ex("Vergul",
           "«Men aytgandek bo‘ldi ya’ni kubok qo‘shni mahallaga nasib qildi» — vergul qayerda?",
           ["«ya’ni» dan oldin.", "Bitta vergul."],
           "bo‘ldi, ya’ni", 121, "so‘zidan oldin vergul qo‘yiladi"),
    ],
    qs=[
        ch("Qaysi so‘z o‘z qatlamga oid?",
           ["ko‘klam", "kitob", "dizayn", "brifing"],
           ["Umumturkiy."],
           117, "quvonch, oyoq, ko‘klam, ikki, bugun"),
        ch("Qaysi so‘z o‘zlashma?",
           ["kitob", "oyoq", "quvonch", "bugun"],
           ["Arabchadan."],
           117, "o‘zlashgan so‘zlar esa o‘zlashma qatlamni tashkil etadi"),
        ch("«ya’ni» dan oldin qanday belgi qo‘yiladi?",
           ["vergul", "nuqta", "tire", "hech narsa"],
           ["Vergul."],
           121, "so‘zidan oldin vergul qo‘yiladi"),
        ch("«Ya’ni» nima uchun qo‘llanadi?",
           ["aniqlik kiritish, izohlash uchun", "inkor uchun", "so‘roq uchun", "hayajon uchun"],
           ["Izohlash."],
           121, "bog‘lovchisi gap bo‘laklari va gaplarga aniqlik kiritish, ularni izohlash uchun qo‘llanadi"),
        ch("Hisbelgi qayerda qo‘llanadi?",
           ["norasmiy, shaxsiy yozishmalarda", "rasmiy arizada", "qonun matnida", "ilmiy maqolada"],
           ["Norasmiy."],
           123, "Hisbelgi rasmiy bo‘lmagan matnlarda, shaxsiy yozishmalarda qo‘llanadi"),
    ],
)

# 6 ─ Qisqartmalar
lesson(
    "Qisqartmalar va hisob-o‘lchov so‘zlari imlosi",
    cards=[
        rule("Qisqartma + qo‘shimcha",
             "Qisqartmalar va ularga qo‘shiladigan qo‘shimchalar **qo‘shib** yoziladi: *BMT, YUNESKO, SamDUning, O‘zMUga*.",
             125, "Qisqartmalarning barcha turlari va ularga qo‘shiladigan qo‘shimchalar qo‘shib yoziladi"),
        rule("Bosh harflar",
             "Ilk harflardan iborat qisqartma — **bosh harflar** bilan: *AQSH, BMT, AES*. Bo‘g‘inga teng qism bo‘lsa — "
             "faqat **birinchi harfi** bosh: *ToshDTU*.",
             205, "Tarkibli nomlarning ilk harfidan iborat qisqartmalar bosh harf bilan yoziladi"),
        rule("O‘lchov birligi + qo‘shimcha",
             "Qisqartma shaklidagi **o‘lchov birligi**ga qo‘shimcha **ajratib** yoziladi: *10 kg dan ko‘p, 51 ga teng*.",
             127, "Qisqartma shaklidagi hisob-o‘lchov birligiga qo‘shilgan qo‘shimcha ajratib yoziladi"),
    ],
    examples=[
        ex("Qo‘shimcha qo‘shish",
           "O‘zMU + -ga = ?",
           ["Qisqartma.", "Qo‘shimcha qo‘shib yoziladi."],
           "O‘zMUga", 125, "BMT, YUNESKO, SamDUning, O‘zMUga"),
    ],
    qs=[
        ch("Qaysi to‘g‘ri yozilgan?",
           ["SamDUning", "SamDU ning", "SamDU-ning", "Samduning"],
           ["Qo‘shib."],
           125, "BMT, YUNESKO, SamDUning, O‘zMUga"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["10 kg dan ko‘p", "10 kgdan ko‘p", "10 kg-dan ko‘p", "10kgdan ko‘p"],
           ["O‘lchov birligi — ajratib."],
           127, "10 kg dan ko‘p, 51 ga teng"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["AQSH", "Aqsh", "aqsh", "AQSh."],
           ["Ilk harflar — bosh harf."],
           205, "Tarkibli nomlarning ilk harfidan iborat qisqartmalar bosh harf bilan yoziladi"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["ToshDTU", "TOSHDTU", "Toshdtu", "TDTU-Tosh"],
           ["Bo‘g‘inga teng qism — faqat birinchi harfi bosh."],
           205, "Qisqartma tarkibida bo‘g‘inga teng qism bo‘lsa, uning birinchi harfigina"),
        ch("Qisqartmaga qo‘shimcha qanday yoziladi?",
           ["qo‘shib", "ajratib", "chiziqcha bilan", "qavsda"],
           ["Qo‘shib."],
           125, "Qisqartmalarning barcha turlari va ularga qo‘shiladigan qo‘shimchalar qo‘shib yoziladi"),
    ],
)

# 7 ─ Ko‘makchi fe’l
lesson(
    "Yetakchi va ko‘makchi fe’llar",
    cards=[
        rule("Ko‘makchi fe’l",
             "**-a/-y, -(i)b** bilan tugagan fe’ldan keyin kelib, **mustaqil ma’nosini yo‘qotgan** fe’l — **ko‘makchi fe’l**: "
             "*ayta olmoq, ko‘rib qolmoq*.",
             138, "ayta olmoq, ko‘rib qolmoq"),
        rule("Yordamchi ma’nolar",
             "Ko‘makchi fe’l boshlanish, davomiylik, tugallanish, **to‘satdan** yuz berish, **imkoniyat**, birov uchun bajarish "
             "kabi ma’no qo‘shadi: *aytib yubormoq* — kutilmaganda.",
             138, "Yetakchi va ko‘makchi fe‘llar birikuvidan hosil bo‘lgan birlik bitta so‘z sanaladi"),
    ],
    examples=[
        ex("Ma’noni aniqlash",
           "«ayta olmoq» da «olmoq» qanday ma’no beradi?",
           ["«olmoq» mustaqil ma’noda emas.", "Imkoniyat."],
           "imkoniyat", 138, "ayta olmoq, ko‘rib qolmoq"),
    ],
    qs=[
        ch("Ko‘makchi fe’l qanday fe’l?",
           ["mustaqil ma’nosini yo‘qotgan fe’l", "eng uzun fe’l", "bo‘lishsiz fe’l", "ot"],
           ["Ma’nosini yo‘qotgan."],
           138, "o‘zining mustaqil ma‘nolarini"),
        ch("«aytib yubormoq» da «yubormoq» nimani bildiradi?",
           ["harakat kutilmaganda ro‘y berganini", "biror narsani jo‘natishni", "inkorni", "ko‘plikni"],
           ["To‘satdan."],
           138, "Yetakchi va ko‘makchi fe‘llar birikuvidan hosil bo‘lgan birlik bitta so‘z sanaladi"),
        ch("Yetakchi va ko‘makchi fe’l birikmasi nechta so‘z sanaladi?",
           ["bitta", "ikkita", "uchta", "so‘z emas"],
           ["Bitta."],
           138, "Yetakchi va ko‘makchi fe‘llar birikuvidan hosil bo‘lgan birlik bitta so‘z sanaladi"),
        ch("«ko‘rib qolmoq» da ko‘makchi fe’l qaysi?",
           ["qolmoq", "ko‘rmoq", "ikkalasi", "hech qaysi"],
           ["qolmoq."],
           138, "ayta olmoq, ko‘rib qolmoq"),
        ch("Ko‘makchi fe’l qaysi qo‘shimchali fe’ldan keyin keladi?",
           ["-a/-y, -(i)b bilan tugagan fe’ldan", "-lar bilan tugagan otdan", "-li bilan tugagan sifatdan",
            "-inchi bilan tugagan sondan"],
           ["ayt-a olmoq, ko‘r-ib qolmoq."],
           138, "ayta olmoq, ko‘rib qolmoq"),
    ],
)

sys.exit(finish())
