"""Ona tili 11-sinf, 1-qism: Nutqning mantiqiyligi va sofligi (PDF 36–56)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p1", 3, "Nutqning mantiqiyligi va sofligi", "grade11/g11p1-ch03-mantiqiylik-soflik.json", first=5)

# 5 ─ Nutqning mantiqiyligi
lesson(
    "Nutqning mantiqiyligi",
    cards=[
        rule("Mantiqiylik",
             "Til vositalari **mantiq va to‘g‘ri tafakkur** qonuniyatlariga mos birikkanda nutq mantiqiy bo‘ladi. "
             "Forobiy: grammatika — **til o‘lchovi**, mantiq — **aql o‘lchovi**.",
             37, "Nutqda til vositalarining mantiq va to‘g‘ri tafakkur qonuniyatlariga mos tarzda mazmuniy birikishi nutq mantiqiyligini yuzaga keltiradi"),
        rule("So‘z ma’nosi va mantiq",
             "So‘zlar **mazmuniy ziddiyatsiz** birikishi kerak: ~~traktorlar va mashinalar yelday uchadi~~ — traktor "
             "yelday ucholmaydi.",
             38, "mashinalar yelday uchadi gapini mantiqiy deb bo‘lmaydi"),
        rule("So‘z tartibi va mantiq",
             "Mantiqiylik **morfologik va sintaktik** sathga bog‘liq. Noto‘g‘ri tartib fikrni **ikkiyoqlama** qiladi: "
             "~~Loqaydlik tufayli ko‘rsak ham, indamaymiz~~ → **Ko‘rsak ham, loqaydlik tufayli indamaymiz**.",
             40, "So‘z tartibidagi nuqson jumlada ifodalangan fikrning mantiqan yanglish yoki ikkiyoqlama anglanishiga olib keladi"),
        rule("Matn mantiqi va kompozitsiya",
             "Gaplar **bog‘lovchi vositalar** bilan ulanadi: leksik takror, olmosh; *demak, shunday qilib, xullas*; *va, "
             "ammo, lekin*. Matnda aniq **kompozitsiya** bo‘ladi: kirish, asosiy qism, xulosa — fikrlar «bo‘tqa»si emas.",
             43, "demak, shunday ekan, shunday qilib, bundan tashqari, xullas kabi kirish so‘zlar"),
        rule("Badiiy nutqda mantiq",
             "Badiiy nutqda **alogizm** (mantiqsizlik), g‘ayriodatiy birikma — **tasvir vositasi**: *Ko‘plar og‘izlari "
             "bilan ham tinglardilar* oddiy nutqda mantiqsiz, badiiy matnda obrazli.",
             44, "Mantiqiylikning buzilishi badiiy nutqda o‘ziga xos tasvir usuli"),
    ],
    examples=[
        ex("So‘z tartibini tuzatish",
           "«Loqaydlik tufayli ko‘rsak ham, indamaymiz» — nega noto‘g‘ri va qanday tuzatiladi?",
           ["«Loqaydlik tufayli ko‘rish» — mantiqqa zid.", "Loqaydlik indamaslikka tegishli."],
           "Ko‘rsak ham, loqaydlik tufayli indamaymiz", 40, "Ko‘rsak ham, loqaydlik tufayli indamaymiz"),
        ex("Mazmuniy ziddiyat",
           "«Traktorlar va mashinalar yelday uchadi» gapida nima xato?",
           ["Mashina tez yurishi mumkin.", "Traktor bu xususiyatga ega emas."],
           "mazmuniy ziddiyat: traktor yelday uchmaydi", 38, "ammo traktor bu xususiyatga ega emas"),
    ],
    qs=[
        ch("Nutq mantiqiyligi qachon yuzaga keladi?",
           ["til vositalari mantiq qonuniyatlariga mos birikkanda", "nutq tez bo‘lganda", "chet so‘z ko‘p bo‘lganda",
            "faqat she’rda"],
           ["Mantiqqa moslik."],
           37, "Nutqda til vositalarining mantiq va to‘g‘ri tafakkur qonuniyatlariga mos tarzda mazmuniy birikishi"),
        ch("Forobiy fikricha, mantiq nimaning o‘lchovi?",
           ["aqlning", "tilning", "ovozning", "vaqtning"],
           ["Aql o‘lchovi."],
           37, "mantiq ham har doim aqliy tushunchalarda xato kelib chiqishi mumkin bo‘lganda, aql o‘lchovidir"),
        ch("Har qanday nutqning tayanchi nima?",
           ["mantiq va grammatika", "ovoz va ohang", "imo-ishora", "qog‘oz"],
           ["Mantiq va grammatika."],
           37, "Mantiq va grammatika har qanday nutqning tayanchi"),
        ch("«Traktorlar va mashinalar yelday uchadi» gapi nega mantiqsiz?",
           ["mazmuniy ziddiyat bor", "imlo xatosi bor", "gap juda qisqa", "kesim yo‘q"],
           ["Traktor yelday uchmaydi."],
           38, "mashinalar yelday uchadi gapini mantiqiy deb bo‘lmaydi"),
        ch("Nutq mantiqiyligi ko‘proq tilning qaysi sathi bilan bog‘liq?",
           ["morfologik va sintaktik", "fonetik", "grafik", "faqat leksik"],
           ["Morfologik va sintaktik."],
           40, "Nutqning mantiqiyligi ifoda nuqtayi nazaridan ko‘proq tilning morfologik va sintaktik sathi bilan bog‘liqdir"),
        ch("So‘z tartibidagi nuqson nimaga olib keladi?",
           ["fikrning ikkiyoqlama anglanishiga", "nutq boyishiga", "aniqlik oshishiga", "hech narsaga"],
           ["Ikkiyoqlama anglanish."],
           40, "So‘z tartibidagi nuqson jumlada ifodalangan fikrning mantiqan yanglish yoki ikkiyoqlama anglanishiga olib keladi"),
        ch("Qaysi gap mantiqan to‘g‘ri?",
           ["Ko‘rsak ham, loqaydlik tufayli indamaymiz.", "Loqaydlik tufayli ko‘rsak ham, indamaymiz.",
            "Indamaymiz loqaydlik ko‘rsak ham tufayli.", "Loqaydlik ko‘rsak tufayli ham indamaymiz."],
           ["Loqaydlik indamaslikka tegishli."],
           40, "Jumladagi so‘z tartibi Ko‘rsak ham, loqaydlik tufayli indamaymiz"),
        ch("Matnda gaplarni mantiqan bog‘laydigan kirish so‘zlar qaysilar?",
           ["demak, shunday qilib, xullas", "uy, kitob, qalam", "yugurmoq, chopmoq", "qizil, ko‘k"],
           ["Kirish so‘zlar."],
           43, "demak, shunday ekan, shunday qilib, bundan tashqari, xullas kabi kirish so‘zlar"),
        ch("Inshoning kompozitsiyasi necha qismdan iborat?",
           ["uch: kirish, asosiy qism, xulosa", "ikki", "to‘rt", "besh"],
           ["Uch qism."],
           44, "inshoning kompozitsion tuzilishi uch qismdan iborat bo‘ladi"),
        ch("Alogizm nima?",
           ["mantiqsizlik (badiiy vosita sifatida)", "eskirgan so‘z", "chet so‘z", "atama"],
           ["Mantiqsizlik."],
           44, "alogizmlar (mantiqsizlik)"),
    ],
)

# 6 ─ Nutqning sofligi
lesson(
    "Nutqning sofligi",
    cards=[
        rule("Soflik",
             "Nutq **adabiy til** va **ma’naviy-axloq** qoidalariga yot unsurlardan **xoli** bo‘lsa — sof. Soflik kishining "
             "ma’naviy va lisoniy **saviyasini** ko‘rsatadi.",
             48, "Nutqning sofligi nutqning adabiy til va jamiyatdagi"),
        rule("Soflikni buzuvchi unsurlar",
             "1) **sheva** so‘z, shakl, talaffuzi; 2) o‘rinsiz chet so‘z — **varvarizm**; 3) dag‘al, haqorat so‘z — "
             "**vulgarizm**; 4) «ishlamaydigan» — **parazit so‘zlar**; 5) idoraviy so‘z — **kanselyarizm**.",
             48, "4) «ishlamaydigan» yoki parazit so‘zlar"),
        rule("Parazit so‘zlar",
             "Ma’no bermaydigan so‘z — nutqqa **ortiqcha yuk**: *haligi, innaykeyin, ya’ni, bildingizmi, gap shundaki*. "
             "Ko‘proq **og‘zaki** nutqda uchraydi, tinglovchini **chalg‘itadi**.",
             49, "Tilshunoslikda parazit so‘zlar deb ataladigan bunday birliklar ko‘proq og‘zaki nutqda kuzatiladi"),
        rule("Badiiy nutqda",
             "Yozuvchi qahramon **xarakteri**, tarbiyasi, hissiy holatini ko‘rsatish uchun sheva, vulgarizm, parazit "
             "so‘zlardan **ataylab** foydalanadi.",
             52, "haligi, masalan, innaykeyin, ya‘ni, aytaylik, bildingizmi"),
    ],
    examples=[
        ex("Parazit so‘zni topish",
           "«Haligi, men, innaykeyin, kitobni olib keldim» — qaysi so‘zlar ortiqcha?",
           ["haligi, innaykeyin hech ma’no bermaydi.", "Ular parazit so‘zlar."],
           "haligi, innaykeyin", 52, "haligi, masalan, innaykeyin, ya‘ni, aytaylik, bildingizmi"),
        ex("Kim ehtiyot bo‘lishi kerak",
           "Parazit so‘zlardan ayniqsa kimlar saqlanishi lozim?",
           ["Asosiy quroli so‘z bo‘lgan kasblar.", "Masalan, o‘qituvchi."],
           "o‘qituvchi va so‘z bilan ishlovchilar", 50,
           "o‘qituvchi va asosiy quroli so‘z bo‘lgan boshqa mutaxassislar parazit so‘zlarning"),
    ],
    qs=[
        ch("Nutqning sofligi nima bilan belgilanadi?",
           ["adabiy til va axloq qoidalariga yot unsurlardan xoliligi", "uzunligi", "tezligi", "ovoz balandligi"],
           ["Yot unsurlardan xolilik."],
           48, "Nutqning sofligi nutqning adabiy til va jamiyatdagi"),
        ch("Nutq sofligi kishining nimasini ko‘rsatadi?",
           ["ma’naviy-ma’rifiy, lisoniy-madaniy saviyasini", "yoshini", "bo‘yini", "boyligini"],
           ["Saviyasini."],
           48, "Kishi nutqining sofligi uning ma‘naviy-ma‘rifiy, lisoniy-madaniy saviyasini namoyon etadigan"),
        ch("O‘rinsiz qo‘llangan chet so‘z qanday ataladi?",
           ["varvarizm", "vulgarizm", "kanselyarizm", "dialektizm"],
           ["Varvarizm."],
           48, "2) o‘rinsiz qo‘llangan chet so‘z va so‘z birikmalari (varvarizmlar)"),
        ch("Idoraviy so‘z va iboralar qanday ataladi?",
           ["kanselyarizm", "varvarizm", "arxaizm", "neologizm"],
           ["Kanselyarizm."],
           48, "5) idoraviy so‘z va iboralar (kanselyarizmlar)"),
        ch("Dag‘al, haqorat so‘zlar qaysi guruhga kiradi?",
           ["vulgarizm", "varvarizm", "kanselyarizm", "atama"],
           ["Vulgarizm."],
           48, "3) dag‘al, haqorat so‘z va iboralar"),
        ch("Sheva unsurlari nutq sofligiga qanday ta’sir qiladi?",
           ["adabiy nutq sofligiga putur yetkazadi", "soflikni oshiradi", "ta’sir qilmaydi", "nutqni rasmiy qiladi"],
           ["Putur yetkazadi."],
           48, "1) shevaga xos so‘z, ibora, grammatik shakllar, urg‘u va talaffuz"),
        ch("Parazit so‘zlar ko‘proq qayerda kuzatiladi?",
           ["og‘zaki nutqda", "qonunlarda", "lug‘atlarda", "ilmiy maqolalarda"],
           ["Og‘zaki nutqda."],
           49, "Tilshunoslikda parazit so‘zlar deb ataladigan bunday birliklar ko‘proq og‘zaki nutqda kuzatiladi"),
        ch("Ma’no bermaydigan so‘z nutq uchun nima?",
           ["ortiqcha yuk", "bezak", "zarur unsur", "atama"],
           ["Ortiqcha yuk."],
           49, "u nutq uchun ortiqcha yuk"),
        ch("Qaysi so‘z parazit so‘z bo‘lib kelishi mumkin?",
           ["haligi", "kitob", "maktab", "o‘qimoq"],
           ["Haligi."],
           52, "haligi, masalan, innaykeyin, ya‘ni, aytaylik, bildingizmi"),
        ch("Yozuvchi parazit so‘zlarni nima uchun ishlatadi?",
           ["qahramon nutqiy malakasi, hissiy holatini ko‘rsatish uchun", "xato qilib", "matnni uzaytirish uchun",
            "rasmiylik uchun"],
           ["Qahramon tasviri."],
           52, "haligi, masalan, innaykeyin, ya‘ni, aytaylik, bildingizmi"),
    ],
)

sys.exit(finish())
