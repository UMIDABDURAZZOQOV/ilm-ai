"""Ona tili 11-sinf, 1-qism: Nutqning to‘g‘riligi va aniqligi (PDF 19–35)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p1", 2, "Nutqning to‘g‘riligi va aniqligi", "grade11/g11p1-ch02-togrilik-aniqlik.json", first=3)

# 3 ─ Nutqning to‘g‘riligi va adabiy me’yor
lesson(
    "Nutqning to‘g‘riligi va adabiy me’yorlar",
    cards=[
        rule("To‘g‘rilik — poydevor",
             "To‘g‘rilik — nutq madaniyatining **markaziy** masalasi: boshqa sifatlar faqat **to‘g‘rilik bor bo‘lsa** "
             "yuzaga keladi. U nutqning **adabiy til me’yorlariga** to‘la mosligidan hosil bo‘ladi.",
             19, "To‘g‘rilik sifati nutq tarkibi va qurilishining amaldagi adabiy til me‘yorlariga to‘la mosligi asosida yuzaga keladi"),
        rule("Adabiy me’yor turlari",
             "1) **leksik** (so‘z qo‘llash); 2) **talaffuz**; 3) **so‘z yasalishi**; 4) **morfologik**; 5) **sintaktik**; "
             "6) **uslubiy** me’yorlar.",
             20, "1) leksik (so‘z qo‘llash) me‘yorlar; 2) talaffuz me‘yorlari; 3) so‘z yasalishi me‘yorlari"),
        rule("Badiiy chekinish",
             "Badiiy asarda **estetik maqsad** bilan me’yordan chekinish mumkin: ega shaxs bo‘lmasa kesim -lar olmaydi, "
             "lekin Qodiriy erkalash uchun *kipriklari yosh bilan belandilar* deydi.",
             20, "ega shaxs bo‘lmasa, u ko‘plik sonda bo‘lsa-da, kesim ko‘plik qo‘shimchasini olmaydi"),
        rule("Yozma nutq me’yorlari",
             "Yozma nutqda yana ikki me’yor: **imlo** (orfografik) va **tinish belgilari** (punktuatsion). Imlo "
             "qoidalarini **davlat organi** tasdiqlaydi; ular **savodxonlik** asosi.",
             23, "Bu me‘yorlar quyidagilardan iborat: 1) imlo (orfografik)"),
        card("Shamol nomlari",
             "**Sabo** — sharqdan esadigan yel; **bo‘ron** — o‘zbekchada umuman shiddatli shamol; yer yuzini suv bossa — "
             "**to‘fon**.",
             27, "Sharqdan esadigan yel sabo deb ataladi"),
    ],
    examples=[
        ex("Me’yorni qo‘llash",
           "«Daraxtlar gulladilar» — odatdagi nutq uchun to‘g‘rimi?",
           ["Ega (daraxtlar) shaxs emas.", "Kesim ko‘plik olmaydi."],
           "Daraxtlar gulladi", 20, "ega shaxs bo‘lmasa, u ko‘plik sonda bo‘lsa-da, kesim ko‘plik qo‘shimchasini olmaydi"),
        ex("Badiiy chekinish",
           "Qodiriy nega «kipriklari belandilar» deb yozgan?",
           ["Me’yor bo‘yicha -lar ortiqcha.", "Tasvirga erka ohang berish uchun ataylab."],
           "estetik maqsadda chekinish", 20, "kipriklari yosh bilan belandilar"),
    ],
    qs=[
        ch("Nutqning boshqa sifatlari qachon yuzaga kela oladi?",
           ["to‘g‘rilik mavjud bo‘lgandagina", "har doim", "faqat she’rda", "hech qachon"],
           ["To‘g‘rilik — poydevor."],
           19, "Madaniy nutqning boshqa barcha kommunikativ sifatlari ayni shu to‘g‘rilik mavjud bo‘lgandagina yuzaga kela oladi"),
        ch("To‘g‘rilik sifati nimaga asoslanadi?",
           ["adabiy til me’yorlariga to‘la moslikka", "nutq tezligiga", "ovoz balandligiga", "so‘zlar soniga"],
           ["Me’yorga moslik."],
           19, "amaldagi adabiy til me‘yorlariga to‘la mosligi asosida yuzaga keladi"),
        ch("Qaysi biri adabiy me’yor turi emas?",
           ["ovoz me’yori", "leksik me’yor", "morfologik me’yor", "uslubiy me’yor"],
           ["Leksik, talaffuz, so‘z yasalishi, morfologik, sintaktik, uslubiy."],
           20, "4) morfologik me‘yorlar; 5) sintaktik me‘yorlar; 6) uslubiy me‘yorlar"),
        ch("Adabiy me’yordan chekinish qayerda mumkin?",
           ["badiiy adabiyotda estetik maqsadda", "rasmiy hujjatda", "ilmiy maqolada", "hech qayerda"],
           ["Badiiy adabiyotda."],
           20, "adabiy til me‘yorlaridan chekinish holatlari ham kuzatiladi va ular badiiylik uchun xizmat qiladi"),
        ch("Ega shaxs bo‘lmasa, ko‘plikdagi egaga kesim qanday moslashadi?",
           ["ko‘plik qo‘shimchasini olmaydi", "albatta -lar oladi", "-miz oladi", "kesim tushadi"],
           ["Kesim -lar olmaydi."],
           20, "kesim ko‘plik qo‘shimchasini olmaydi"),
        ch("Yozma nutqda qo‘shimcha qaysi ikki me’yorga amal qilinadi?",
           ["imlo va tinish belgilari", "talaffuz va urg‘u", "ohang va pauza", "leksik va uslubiy"],
           ["Orfografik va punktuatsion."],
           23, "Bu me‘yorlar quyidagilardan iborat: 1) imlo (orfografik)"),
        ch("Imlo qoidalarini kim tasdiqlaydi?",
           ["tegishli davlat organi", "har bir maktab", "gazeta tahririyati", "hech kim"],
           ["Davlat organi."],
           23, "tegishli davlat organi tomonidan tasdiqlanadi"),
        ch("Imlo qoidalari nimaning asosi?",
           ["savodxonlikning", "talaffuzning", "ohangning", "she’riyatning"],
           ["Savodxonlik."],
           23, "Imlo qoidalari savodxonlikni ta‘minlashning asosi hisoblanadi"),
        ch("Sharqdan esadigan yel qanday ataladi?",
           ["sabo", "shurta", "bo‘ron", "to‘fon"],
           ["Sabo."],
           27, "Sharqdan esadigan yel sabo deb ataladi"),
        ch("O‘zbek tilida «bo‘ron» deganda nima tushuniladi?",
           ["umuman shiddatli shamol", "faqat qishki qor bo‘roni", "sel", "jala"],
           ["Shiddatli shamol."],
           27, "O‘zbek tilida bo‘ron deganda, umuman, shiddatli shamol tushuniladi"),
    ],
)

# 4 ─ Nutqning aniqligi
lesson(
    "Nutqning aniqligi",
    cards=[
        rule("Aniqlik",
             "So‘z **tildagi ma’nosiga** to‘liq mos va ifodalayotgan **narsa-hodisaga** qat’iy mos qo‘llanganda nutq "
             "aniq bo‘ladi. Buning uchun voqelikni va so‘z ma’nolarini yaxshi bilish kerak.",
             29, "Nutqning aniqligi so‘zning tildagi ma‘nosiga tamomila muvofiq tarzda qo‘llanishi"),
        rule("Aniqlik xatosi",
             "*Avlodlar merosini o‘rganamiz* — xato: **avlod** — keyingi nasl, **ajdod** — ota-bobolar. To‘g‘risi: "
             "**ajdodlar merosi**. Shakldosh, ma’nodosh, paronim va **uslubiy bo‘yoq**qa e’tibor zarur.",
             30, "Gap meros haqida ketar ekan, ajdod so‘zi qo‘llanishi lozim edi"),
        rule("Ma’nodoshlar farqi",
             "*Chopmoq — yugurmoq*: bola o‘zini ot mingandek his qilib yugursa — **chopib ketdi**, aks holda — "
             "**yugurib ketdi**. *Vatanga moyil bo‘lmoq* emas — **Vatanni sevmoq**.",
             31, "aks holda yugurib ketdi deyiladi"),
        rule("Badiiy nutqda aniqlik",
             "Badiiy nutqda so‘z va predmet aloqasi **to‘g‘ridan to‘g‘ri bo‘lmaydi**: so‘z yangi ma’no qirralari bilan "
             "tasvirni **aniqroq** qiladi. Oddiy nutqda *Qor yonadi* — xato, she’rda — badiiy tasvir.",
             34, "Oddiy nutqda Qor yonadi deyilsa, nutqning aniqligi buzilgan bo‘ladi"),
    ],
    examples=[
        ex("Tuzatish",
           "«Avlodlar merosini o‘rganamiz» gapini tuzating.",
           ["Meros o‘tganlardan qoladi.", "O‘tgan nasl — ajdod."],
           "Ajdodlar merosini o‘rganamiz", 29, "Avlodlar merosini o‘rganamiz jumlasida"),
        ex("Chopmoq yoki yugurmoq",
           "Bola maktabga shoshib ketdi (ot o‘ynamayapti). Qaysi fe’l aniq?",
           ["Ot minish tasavvuri yo‘q.", "Demak — yugurmoq."],
           "yugurib ketdi", 31, "aks holda yugurib ketdi deyiladi"),
    ],
    qs=[
        ch("Nutqning aniqligi nimaga asoslanadi?",
           ["so‘zning tildagi ma’nosiga muvofiq qo‘llanishiga", "nutq tezligiga", "so‘zlar ko‘pligiga",
            "chet so‘zlarga"],
           ["Ma’noga moslik."],
           29, "Nutqning aniqligi so‘zning tildagi ma‘nosiga tamomila muvofiq tarzda qo‘llanishi"),
        ch("Aniq nutq tuzish uchun nima shart?",
           ["so‘z ma’nosi va nozikliklarini yaxshi bilish", "ko‘p gapirish", "baland ovoz", "qisqa gaplar"],
           ["So‘z ma’nosini bilish."],
           29, "So‘z ma‘nosi, uning nozikliklarini yaxshi o‘zlashtirmasdan turib, aniq nutq tuzib bo‘lmaydi"),
        ch("«Avlodlar merosini o‘rganamiz» gapida qaysi so‘z noaniq?",
           ["avlod (ajdod bo‘lishi kerak)", "meros", "o‘rganamiz", "xato yo‘q"],
           ["Ajdod kerak."],
           30, "Gap meros haqida ketar ekan, ajdod so‘zi qo‘llanishi lozim edi"),
        ch("«Ajdod» so‘zi nimani bildiradi?",
           ["ilgari o‘tgan nasl, ota-bobolar", "keyingi nasl", "qo‘shni", "do‘st"],
           ["Ota-bobolar."],
           30, "uning ma‘nosi «ilgari o‘tgan nasl-nasab, ota-bobolar» demakdir"),
        ch("Aniq nutqda qaysi so‘zlarning ma’no xususiyatiga e’tibor berish kerak?",
           ["shakldosh, ma’nodosh, paronim", "faqat qisqartmalar", "faqat sonlar", "faqat undovlar"],
           ["Shakldosh, ma’nodosh, paronim."],
           30, "shakldosh, ma‘nodosh, ko‘p ma‘noli so‘zlar, paronimlar, so‘zlarning uslubiy bo‘yog‘i"),
        ch("Bola o‘zini ot mingandek his qilib yugursa, qanday deyiladi?",
           ["chopib ketdi", "yugurib ketdi", "yurib ketdi", "uchib ketdi"],
           ["Chopib ketdi."],
           31, "qamchilagandek harakat bilan yugurib ketsa, bola chopib ketdi"),
        ch("Qaysi birikma to‘g‘ri?",
           ["Vatanni sevmoq", "Vatanga moyil bo‘lmoq", "Vatanga oshiq bo‘lmoq", "Vatanni yoqtirib qolmoq"],
           ["Vatanni sevmoq."],
           32, "Vatanni sevmoq deyiladi"),
        ch("Badiiy nutqda so‘z va predmet aloqasi qanday?",
           ["ko‘pincha to‘g‘ridan to‘g‘ri bo‘lmaydi", "doim to‘g‘ridan to‘g‘ri", "aloqa yo‘q", "faqat ilmiy"],
           ["Ko‘chma, ko‘p qirrali."],
           34, "So‘z va u ifodalagan predmet o‘rtasidagi mutanosiblik badiiy nutqda ko‘pincha ochiq va to‘g‘ridan to‘g‘ri bo‘lmaydi"),
        ch("Oddiy nutqda «Qor yonadi» deyilsa nima bo‘ladi?",
           ["aniqlik buziladi", "nutq boyiydi", "mantiqiylik oshadi", "hech narsa"],
           ["Aniqlik buziladi."],
           34, "Oddiy nutqda Qor yonadi deyilsa, nutqning aniqligi buzilgan bo‘ladi"),
        ch("Badiiy nutqning asosiy vazifasi nima?",
           ["estetik ta’sir etish", "faqat axborot berish", "hujjat tuzish", "ta’rif berish"],
           ["Estetik ta’sir."],
           34, "Badiiy nutqning asosiy vazifasi estetik ta‘sir etishdan iboratligi uchun"),
    ],
)

sys.exit(finish())
