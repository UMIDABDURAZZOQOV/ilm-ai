"""4-sinf, 2-qism: qaratqich, tushum va ijodkorlik mashqlari."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p2", 3, "Qaratqich, tushum va so‘z tahlili",
      "grade4/g4p2-ch03-qaratqich-tushum-va-tahlil.json", first=8)

QARATQICH = "Nimaning? Qayerning? so‘roqlariga javob bo‘ladi"
FARQ = "Qaratqich kelishigi otni otga bog‘laydi"
TUSHUM = "Tushum kelishigi otni fe‘lga boglaydi"
TAHLIL = "harf tahlilini bajaring"


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        if isinstance(answer, str):
            assessments.append(txt(prompt, answer, [feedback], page, quote))
        else:
            assessments.append(ch(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Qaratqich kelishigi: kimning yoki nimaning ekanini aytish",
    ("Qaratqich so‘roqlari", "Qaratqichdagi ot kimning?, nimaning? yoki qayerning? so‘rog‘iga javob beradi. Belgili shakli -ning bilan yoziladi.", 22, QARATQICH),
    ("Ikkinchi otni tekshiring", "Qaratqichdagi ot bog‘langan ot odatda egalik shaklida keladi: daryoning qirg‘og‘i.", 23, "Suv to‘lqinlari daryo... qirg‘og‘iga urildi"),
    ("Bog‘langan juftlik", "«Eshik … kaliti»ni to‘ldiring va savol bering.",
     ["Nimaning kaliti? Eshikning.", "Kaliti otida III shaxs egalik qo‘shimchasi bor."],
     "eshikning kaliti", 23, "kalitini dadamga berdim"),
    [
        ("«Vali… velosipedi»dagi birinchi otni to‘liq yozing.", "Valining", "Kimning velosipedi? Valining.", 23, "Vali... velosipedi bor"),
        ("«Chumolining vaqti»da -ning olgan ot qaysi?", "chumolining", "-ning chumoli bilan vaqtni bog‘lagan.", 22, "Chumolining vaqti ziqroq"),
        ("Ikki qaratqichli birikmadan tuzilgan qatorni tanlang.", ["Lolaning singlisi, sinfning tozaligi", "asalni yemoq, sinfning tozaligi", "dalada ishlamoq, Lolaning singlisi"], "Birinchi qatorda ikki ot -ning olgan va boshqa otga bog‘langan.", 26, "Lolaning singlisi, sinfning tozaligi"),
        ("«Tovuqning ovozi»da -ning nimani bildiryapti?", ["ovozning tovuqqa tegishliligini", "tovuqning qayerga borganini", "ovozning nechtaligini"], "Nimaning ovozi? Tovuqning.", 24, "tovuqning4ovushi butun"),
        ("Qaysi test savoliga «Farruxning mashinasi» javob bo‘la oladi?", ["Qaratqich kelishigidagi ot qatnashgan birikma qaysi?", "Tushum kelishigidagi ot qatnashgan birikma qaysi?", "Qaysi birikmada hech qanday ot yo‘q?"], "Farruxning — -ning qo‘shimchali qaratqich shakli.", 26, "Teskari test savolini tuzing"),
    ],
)

practice(
    "Tushum kelishigi: harakat qaysi narsaga qaratilgan?",
    ("Fe’lga bog‘lanish", "Tushum kelishigidagi ot kimni?, nimani? yoki qayerni? so‘rog‘iga javob beradi. -ni otni fe’lga bog‘laydi.", 31, TUSHUM),
    ("Ikki qo‘shimchani ajrating", "Tuflisini so‘zidagi -si egalikni, -ni tushumni bildiradi. Ikkalasi bir so‘zda kelishi mumkin.", 28, "Dilshod yangi tuflisini Nimagadir kiymaydi"),
    ("Fe’ldan savol berish", "«Ilk televizorlar tasvirni oq va qora ranglarda ko‘rsatgan» gapida tushumdagi otni toping.",
     ["Ko‘rsatgan — fe’l.", "Nimani ko‘rsatgan? Tasvirni."], "tasvirni", 29, "Ilk televizorlar tasvirni oq va qora ranglarda ko‘rsatgan"),
    [
        ("«Dilshod yangi tuflisini kiymaydi» gapidagi tushum shaklini yozing.", "tuflisini", "Nimani kiymaydi? Tuflisini.", 28, "Dilshod yangi tuflisini Nimagadir kiymaydi"),
        ("«Qurt jamolini tomosha qildi» gapida «jamolini» qaysi fe’lga bog‘langan?", ["tomosha qildi", "qurt", "jamol"], "Nimani tomosha qildi? Jamolini.", 27, "jamolini tomosha qilishni"),
        ("«Gapni oz so‘zla» maqolida -ni olgan so‘zni yozing.", "gapni", "Nimani so‘zla? Gapni.", 29, "Gapni oz so‘zla"),
        ("«Dehqonlarni boy qilar» jumlasidagi otga qanday savol beriladi?", ["kimlarni?", "kimlarga?", "kimlarning?"], "Kimlarni boy qilar? Dehqonlarni.", 30, "Dehqonlarni boy qilar"),
        ("«Qo‘lini ko‘tarsin» birikmasida qaysi qo‘shimcha otni fe’lga bog‘laydi?", "-ni", "Qo‘l + -i + -ni. -i egalik, -ni tushum.", 32, "qo‘lini ko‘tarsin"),
    ],
)

practice(
    "Qaratqich va tushumni bir gapda farqlash",
    ("-ning otga bog‘laydi", "Qaratqich shaklida bir ot boshqasiga bog‘lanadi: bolaning daftari.", 31, FARQ),
    ("-ni fe’lga bog‘laydi", "Tushum shakli harakat ta’sir qilgan otni bildiradi: daftarni ochdi.", 31, TUSHUM),
    ("Ikkala shaklni qo‘llash", "«Akamning kitobini o‘qidim» gapini tahlil qiling.",
     ["Kimning kitobi? Akamning: -ning kitobga bog‘laydi.", "Nimani o‘qidim? Kitobini: -ni o‘qidim fe’liga bog‘laydi."],
     "akamning — qaratqich; kitobini — tushum", 31, FARQ),
    [
        ("«Sinfning tozaligi»da «sinfning» qaysi so‘zga bog‘langan?", ["tozaligi", "sinf", "tozaladi"], "Nimaning tozaligi? Sinfning.", 26, "Lolaning singlisi, sinfning tozaligi"),
        ("Qaysi birikmada tushumdagi ot fe’lga bog‘langan?", ["asalni yemoq", "Farruxning mashinasi", "sinfning tozaligi"], "Nimani yemoq? Asalni.", 26, "Farruxning mashinasi, asalni yemoq"),
        ("«Qo‘li… ko‘tarsin» birikmasi uchun to‘g‘ri shaklni yozing.", "qo‘lini", "Ko‘tarmoq fe’liga nimani? so‘rog‘i mos.", 32, "qo‘lini ko‘tarsin"),
        ("«Kitob… mundarijasi»ni to‘ldiring.", "kitobning", "Nimaning mundarijasi? Kitobning.", 26, "Kitob... mundarijasi"),
        ("Qaysi gapda qaratqich ham, tushum ham qatnashgan?", ["Opamning xatini o‘qidim.", "Xatni o‘qidim.", "Opamning xati keldi."], "Opamning xatiga bog‘langan, xatini o‘qidim fe’liga bog‘langan.", 31, FARQ),
    ],
)

practice(
    "Ijodkorlik soati: buyumdan foydalanishni tasvirlash va tovush tahlili",
    ("Buyumning vazifasini ayting", "Buyumni tanlang, undan qayerda yoki qanday foydalanishingizni gap bilan tushuntiring.", 33, "Chizg‘ich va qalam haqida bilgan ma‘lumotlaringizni yozing"),
    ("So‘zni tahlil qiling", "Tovush bilan yozuvni ajrating. Unlilar soniga qarab bo‘g‘inlarni aniqlang. Bir guruh buyum nomini ko‘plikda yozib, gap tuzing.", 33, "Unli Undosh tovushlar Bo‘g‘inlar soni"),
    ("Qalam so‘zini tahlil qilish", "«Qalam» so‘zida nechta tovush va bo‘g‘in bor?",
     ["Q, a, l, a, m — beshta tovush.", "Ikkita a unlisi ikki bo‘g‘in hosil qiladi."],
     "5 tovush, 2 bo‘g‘in: qa-lam", 33, "Chizg‘ich va qalam haqida"),
    [
        ("Chizg‘ichdan chizishdan tashqari nima uchun foydalanish mumkin?", ["buyum uzunligini o‘lchash uchun", "tovushni balandlatish uchun", "kitobni ovoz chiqarib o‘qish uchun"], "Chizg‘ichdagi o‘lchov belgilari uzunlikni o‘lchashga yordam beradi.", 33, "chizishdan boshqa yana qayerda foydalansa bo‘ladi"),
        ("«Qalam» so‘zida nechta unli bor? Raqam bilan yozing.", "2", "A unlisi ikki marta qatnashgan.", 33, TAHLIL),
        ("«Qalam» so‘zining ko‘plik shaklini yozing.", "qalamlar", "Otga -lar qo‘shildi.", 34, "so‘zlar topib, daftaringizga yozing"),
        ("Qalam va chizg‘ichga qanday umumiy nom berish mumkin?", ["o‘quv qurollari", "mevalar", "tabiat hodisalari"], "Ikkalasi darsda ishlatiladigan buyum.", 34, "Ularni bir so‘z bilan atash mumkinmi"),
        ("Qaysi gap ikkala buyumdan foydalanish usulini bildiradi?", ["Chizg‘ich bilan o‘lchadim, qalam bilan belgi qo‘ydim.", "Chizg‘ich javonda turibdi.", "Qalamlar uchta ekan."], "Birinchi gapda har bir buyum bilan bajarilgan ish aytilgan.", 33, "Foydalanish mumkin bo‘lgan holatlarni yozing"),
    ],
)

sys.exit(finish())
