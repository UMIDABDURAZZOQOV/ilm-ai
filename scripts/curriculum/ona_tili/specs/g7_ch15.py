"""Ona tili 7-sinf, 15-mavzu: Ochiq osmon ostidagi muzey (PDF 143–150)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 15, "Ochiq osmon ostidagi muzey", "grade7/g7-ch15-muzey.json", first=28)

D = "ona-tili-7/"
muzeylar1 = pic(D + "p143-muzeylar.webp", 143, "40,415,522,760", raw=True)
muzeylar2 = pic(D + "p144-muzeylar.webp", 144, "64,68,550,760", raw=True)
belgilar = pic(D + "p145-taqiq-belgilari.webp", 145, "116,107,446,301", raw=True)
xiva = pic(D + "p146-xiva.webp", 146, "0,655,595,842", raw=True)

# 28 ─ Xiva: muzey shahar; muzeyga oid so‘zlar; so‘rovnoma matni
lesson(
    "Xiva — ochiq osmon ostidagi muzey",
    figures=[muzeylar1, muzeylar2, xiva, belgilar],
    cards=[
        card("Muzey shahar",
             "Xiva xalqaro miqyosda «Ochiq osmon ostidagi muzey shahar» deb e’tirof etilgan va YUNESKOning "
             "Butunjahon madaniy merosi ro‘yxatiga kiritilgan. Sayohat odatda **Ichan qal’adan** boshlanadi. "
             "Xiva muzeyi fondida 39 mingga yaqin eksponat saqlanadi.",
             145, "Butunjahon madaniy merosi ro‘yxatiga kiritilishi", figs=["p146-xiva"]),
        card("Xorazmning madaniy merosi",
             "Xorazmda neolit davridan XIX asrgacha bo‘lgan **254** ta madaniy meros yodgorligi bor: 18 tasi "
             "arxeologiya, **132 tasi me’morchilik**, 66 tasi haykaltaroshlik, 6 tasi diqqatga sazovor joy, "
             "32 tasi muqaddas qadamjo.",
             146, "254 ta madaniy meros yodgorligi bo‘lib"),
        card("Muzeyga oid so‘zlar",
             "**Eksponat** — muzeyda namoyish qilinadigan buyum. **Muzey fondi** — muzeydagi buyumlar to‘plami. "
             "**Restavratsiya** — eski yodgorlikni asl holiga keltirish. **Rekonstruksiya** — qayta qurish. "
             "**Arxeologiya** — tuproq ostidan topilgan qadimiy buyumlarni o‘rganadigan fan.",
             147, "muzey fondi yodgorlik arxeologiya galereya amfiteatr"),
        card("O‘zbekiston muzeylari",
             "Temuriylar tarixi davlat muzeyi, O‘zbekiston davlat tabiat muzeyi, Termiz davlat arxeologiya "
             "muzeyi, O‘zbekiston tarixi davlat muzeyi, O‘zbekiston amaliy san’at muzeyi, Alisher Navoiy "
             "nomidagi davlat adabiyot muzeyi. Muzey nomi undagi eksponatlar haqida darak beradi.",
             144, "Termiz davlat arxeologiya muzeyi",
             figs=["p143-muzeylar", "p144-muzeylar", "p145-taqiq-belgilari"]),
        rule("So‘rovnoma natijasini bayon qilish",
             "Matn uch qismdan iborat bo‘ladi: 1) **Kirish** — so‘rovnomaning maqsadi, kimlar orasida "
             "o‘tkazilgani, qanday savol berilgani; 2) **Asosiy qism** — har bir savol natijasi alohida "
             "xatboshida; 3) **Xulosa** — siz chiqargan xulosa va taklif.",
             150, "So‘rovnoma natijasini bayon qilishda quyidagi matn tuzilmasiga"),
    ],
    examples=[
        ex("Bo‘sh o‘rinni to‘ldiramiz",
           "«Tuproq ostidan topilgan buyumlarni avaylab-asrab ... muzeyiga topshirdik.» Mos so‘zni qo‘ying.",
           ["Tuproq ostidan topilgan buyumlar — qadimiy topilmalar.", "Ularni arxeologiya o‘rganadi."],
           "arxeologiya", 147, "Tuproq ostidan topilgan buyumlarni avaylab"),
        ex("Eng ko‘p yodgorlik turi",
           "Xorazmdagi madaniy meros yodgorliklarining eng ko‘pi qaysi turga tegishli?",
           ["Sonlarni solishtiramiz: 18, 132, 66, 6, 32.", "Eng kattasi — 132."],
           "me’morchilik (132 ta)", 146, "132 tasi me‘morchilik"),
    ],
    qs=[
        ch("Xiva xalqaro miqyosda qanday e’tirof etilgan?",
           ["Ochiq osmon ostidagi muzey shahar", "Sharqning poytaxti", "Ipak yo‘li darvozasi",
            "Ko‘hna qal’alar shahri"],
           ["Ochiq osmon ostidagi muzey shahar."],
           145, "Ochiq osmon ostidagi muzey shahar"),
        ch("Xivaga sayohat odatda qayerdan boshlanadi?",
           ["Ichan qal’adan", "Nurillaboy majmuasidan", "bozordan", "vokzaldan"],
           ["Sayohatingizni albatta Ichan qal’adan boshlaysiz."],
           146, "sayohatingizni albatta Ichan qal‘adan boshlaysiz"),
        ch("Xiva muzeyi fondida nechta eksponat saqlanmoqda?",
           ["39 mingga yaqin", "254 ta", "515 ming", "32 ming"],
           ["39 mingga yaqin eksponat."],
           146, "Xiva muzeyi fondida 39 mingga yaqin eksponatlar"),
        ch("Xorazmda nechta madaniy meros yodgorligi bor?",
           ["254", "132", "39 000", "35"],
           ["254 ta."],
           146, "254 ta madaniy meros yodgorligi bo‘lib"),
        ch("Muzeyda namoyish qilinadigan buyum qanday ataladi?",
           ["eksponat", "amfiteatr", "galereya", "qadamjo"],
           ["Eksponat."],
           147, "ochiq osmon ostidagi eksponat bo‘lib qoladi"),
        ch("Eski yodgorlikni asl holiga keltirish ishi qanday ataladi?",
           ["restavratsiya", "arxeologiya", "eksponat", "galereya"],
           ["Restavratsiya."],
           146, "restavratsiya hamda ta‘mirlash ishlarini olib boryapti"),
        ch("«The Telegraph» maqolasiga ko‘ra Xiva qaysi ro‘yxatga kirgan?",
           ["har bir inson ko‘rishi kerak bo‘lgan 35 shahar", "eng katta 10 poytaxt",
            "eng yosh shaharlar", "dengiz bo‘yidagi shaharlar"],
           ["35 shahar ro‘yxatida Parij, Sankt-Peterburg qatorida Xiva ham bor."],
           146, "Har bir inson hayoti davomida ko‘rishi kerak bo‘lgan 35 shahar"),
        ch("So‘rovnoma natijasi matnining birinchi qismi qaysi?",
           ["kirish", "xulosa", "asosiy qism", "taklif"],
           ["Kirish: maqsad, kimlar orasida, qanday savol."],
           150, "So‘rovnomaning maqsadi, kimlar orasida o‘tkazilgani"),
        ch("So‘rovnoma matnida har bir savolning natijasi qanday yoziladi?",
           ["alohida xatboshida", "bitta gapda", "jadvalsiz, xulosada", "sarlavhada"],
           ["Har bir savolning natijasini alohida xatboshida yozgan ma’qul."],
           150, "Har bir savolning natijasini alohida xatboshida yozgan"),
        txt("Muzey ichida buyumlar to‘plami nima deb ataladi? (ikki so‘z: muzey ...)",
            "muzey fondi", ["Muzey fondi."],
            146, "Xiva muzeyi fondida 39 mingga", accept=["fondi", "fond"]),
    ],
)

# 29 ─ -lar qo‘shimchasining vazifalari va omonim iboralar
lesson(
    "-lar qo‘shimchasi vazifalari va omonim iboralar",
    figures=[],
    cards=[
        rule("-lar qo‘shimchasining vazifalari",
             "Birlamchi vazifasi — **ko‘plik**: olmalar. Boshqa vazifalari: 1) **hurmat** — akamlar; "
             "2) **ma’no kuchaytirish** — boshlarim og‘rib ketdi; 3) **kesatish** — o‘zlari kelibdilar-da; "
             "4) **birgalik** — Sobirlar bilan (Sobir va sheriklari); 5) **taxmin** — soat beshlarda; "
             "6) **umumlashtirish, jamlash** — Shirinlarning fojiasi; suvlar sotilmoqda (turli xil suvlar).",
             149, "Bu -lar qo‘shimchasining birlamchi vazifasi bo‘lib"),
        card("Hurmat va kesatish",
             "Qarindoshlik so‘zlariga qo‘shilsa — **hurmat**: akalarim (bir nechta aka), akamlar (hurmat). "
             "O‘zlik olmoshiga qo‘shilsa — **kesatish, mazax**: o‘zi kelibdi (oddiy), o‘zlari kelibdilar-da "
             "(kesatish).",
             149, "Qarindoshlik munosabatini bildiruvchi so‘zlarga qo‘shilib"),
        card("Taxmin va birgalik",
             "Payt va masofa so‘zlariga qo‘shilsa — **taxmin**: soat beshda (aniq), soat beshlarda (taxminan). "
             "Atoqli otga qo‘shilsa — **birgalik**: Sobirlar bilan = Sobir va uning sheriklari bilan.",
             149, "Payt va masofani bildiruvchi so‘zlarga qo‘shilib"),
        rule("Omonim iboralar",
             "Shakldoshlik iboralarda ham bo‘ladi: onani **boshga ko‘tarmoq** (e’zozlamoq) va xonani **boshga "
             "ko‘tarmoq** (to‘polon qilmoq). **Yukni boshga ko‘tarmoq** esa ibora emas — so‘zlar o‘z ma’nosida. "
             "Ibora bo‘lishi uchun **ko‘chma ma’no** kerak.",
             150, "Ibora hosil bo‘lishi uchun ko‘chim"),
    ],
    examples=[
        ex("Vazifani aniqlaymiz",
           "«Shaharga kiraverishda ajoyib do‘kon bor ekan, do‘ppilar sotilarkan.» -lar qanday vazifada?",
           ["Mahsulot nomiga qo‘shilgan.", "Har xil turdagi do‘ppilar nazarda tutilgan."],
           "umumlashtirish, jamlash", 149, "Mahsulot nomiga qo‘shilganda -lar har xil"),
        ex("Ibora yoki birikma?",
           "«Yukni boshga ko‘tarmoq» ibora bo‘ladimi?",
           ["So‘zlar o‘z ma’nosida qo‘llangan.", "Ko‘chma ma’no yo‘q."],
           "Yo‘q, bu ibora emas — oddiy so‘z birikmasi.", 150,
           "Yukni boshga ko‘tarmoq birikmasi esa ibora emas"),
    ],
    qs=[
        ch("-lar qo‘shimchasining birlamchi vazifasi qaysi?",
           ["ko‘plik", "hurmat", "taxmin", "kesatish"],
           ["Birlamchi vazifasi — ko‘plik."],
           149, "qo‘shimchasi ko‘plikni anglatishini bilamiz"),
        ch("«Akamlar keldilar» gapida -lar qanday ma’no bildiradi?",
           ["hurmat", "ko‘plik", "taxmin", "kesatish"],
           ["Qarindoshlik so‘ziga qo‘shilib hurmat bildiradi."],
           149, "akalarim – bir nechta aka; akamlar – hurmat"),
        ch("«Soat beshlarda keldi» gapida -lar qanday ma’no bildiradi?",
           ["taxmin", "ko‘plik", "hurmat", "birgalik"],
           ["Payt so‘ziga qo‘shilib taxmin bildiradi."],
           149, "soat beshlarda – taxmin"),
        ch("«O‘zlari kelibdilar-da» gapida -lar qanday ma’no bildiradi?",
           ["kesatish", "hurmat", "ko‘plik", "taxmin"],
           ["O‘zlik olmoshiga qo‘shilib kesatish ma’nosini beradi."],
           149, "o‘zlari kelibdilar-da – kesatish ma‘nosi"),
        ch("«Sobirlar bilan o‘ynadik» — bu nimani bildiradi?",
           ["Sobir va uning sheriklari bilan", "Sobir ismli bir nechta bola bilan", "faqat Sobir bilan",
            "Sobirga hurmat"],
           ["Atoqli otga qo‘shilib birgalikni bildiradi."],
           149, "Sobir va uning sheriklari bilan"),
        ch("«Boshlarim og‘rib ketdi» gapida -lar qanday vazifada?",
           ["ma’no kuchaytirish", "ko‘plik", "taxmin", "birgalik"],
           ["Bosh bitta, lekin og‘riq kuchli ekani anglashiladi."],
           149, "bosh og‘rig‘ining kuchli ekani anglashilmoqda"),
        ch("«Xonani boshga ko‘tarmoq» iborasi qanday ma’noda?",
           ["to‘polon qilmoq", "e’zozlamoq", "yuk ko‘tarmoq", "tozalamoq"],
           ["Xonani boshga ko‘tarmoq — to‘polon qilmoq."],
           150, "xonani boshga ko‘tarmoq (to‘polon qilmoq)"),
        ch("«Onani boshga ko‘tarmoq» iborasi qanday ma’noda?",
           ["e’zozlamoq", "to‘polon qilmoq", "yuk ko‘tarmoq", "xafa qilmoq"],
           ["Onani boshga ko‘tarmoq — e’zozlamoq."],
           150, "onani boshga ko‘tarmoq (e‘zozlamoq)"),
        ch("Ibora hosil bo‘lishi uchun nima zarur?",
           ["ko‘chma ma’no", "uchta so‘z", "fe’l bo‘lmasligi", "qo‘shimcha bo‘lmasligi"],
           ["Ko‘chim — ko‘chma ma’no ifodalanishi zarur."],
           150, "Ibora hosil bo‘lishi uchun ko‘chim"),
        txt("«suvlar sotilmoqda» birikmasida -lar qanday ma’no beradi? (bir so‘z: ...lash)",
            "jamlash", ["Turli xil suvlar — umumlashtirish, jamlash."],
            149, "suvlar sotilmoqda – turli xil suvlar", accept=["umumlashtirish"]),
    ],
)

sys.exit(finish())
