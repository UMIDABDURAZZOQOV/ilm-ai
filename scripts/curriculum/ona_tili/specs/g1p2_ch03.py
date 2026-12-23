"""Ona tili 1-sinf, 2-qism: qolgan mavzular — nom, ism, harakat, belgi va takrorlash (33–56-mavzular)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g1-p2", 3, "Nom, ism, harakat va belgi: mashqlar", "grade1/g1p2-ch03-mashqlar.json", first=5)

# 5 ─ 33, 36, 37-mavzu
lesson(
    "Shaxs va narsa nomini aniqlash",
    cards=[
        rule("Kim? Nima?",
             "Shaxs nomi — **Kim?** (*Gulsevar, buvi*), narsa nomi — **Nima?** (*gul, suv*). *Uning ismi Gulsevar. U barcha "
             "gullarni parvarishlaydi.*",
             8, "U ko‘chamizda ekilgan barcha gullarni parvarishlaydi"),
        rule("Birlik va ko‘plik",
             "*bino — binolar*, *olma — olmalar*: **-lar** ko‘plik bildiradi.",
             17, "bino - binolar, olma - olmalar"),
        card("Yangi so‘z: doshqozon",
             "**Doshqozon** — to‘y va marosimlarda taom pishiriladigan katta qozon.",
             17, "Doshqozon - to‘y va marosimlarda taom tayyorlanadigan katta qozon"),
    ],
    examples=[
        ex("So‘roq berish",
           "«Sherzod qalamning sehrli ekanini bilib qoldi» — «Sherzod» qaysi so‘roqqa javob?",
           ["Sherzod — bola, shaxs.", "Kim?"],
           "Kim?", 19, "Sherzod qalamning sehrli ekanini bilib qoldi"),
    ],
    qs=[
        ch("«Gulsevar» so‘zi qaysi so‘roqqa javob?",
           ["Kim?", "Nima?", "Qanday?", "Nima qildi?"],
           ["Shaxs."],
           8, "Uning ismi Gulsevar"),
        ch("«suv» so‘zi qaysi so‘roqqa javob?",
           ["Nima?", "Kim?", "Kimlar?", "Qanday?"],
           ["Narsa."],
           8, "Hatto suv quyganda ham suvni isrof qilmaydi"),
        ch("«olma» so‘zining ko‘pligi?",
           ["olmalar", "olmachi", "olmali", "olmazor"],
           ["-lar."],
           17, "bino - binolar, olma - olmalar"),
        ch("Doshqozon nima?",
           ["to‘yda taom pishiriladigan katta qozon", "kichik choynak", "non yopiladigan joy", "suv idishi"],
           ["Katta qozon."],
           17, "Doshqozon - to‘y va marosimlarda taom tayyorlanadigan katta qozon"),
        ch("Sherzod daftariga nimani chizdi?",
           ["baliqni", "qushni", "uyni", "gulni"],
           ["Baliq — keyin uchib ketdi."],
           19, "rasm daftariga baliq suratini chizgandi"),
    ],
)

# 6 ─ 39, 44, 45-mavzu
lesson(
    "Ism, familiya va laqablar: mashqlar",
    cards=[
        rule("Ismlar bosh harf bilan",
             "Tez aytishdagi xato: *ali, vali, g‘ani* — ismlar **bosh harf** bilan yoziladi: **Ali, Vali, G‘ani**.",
             30, "Tez aytishlarda siz qanday xatolarni ko‘rdingiz"),
        rule("Laqablar",
             "Hayvon laqablari bosh harf bilan: *iti **Bim**, mushugi **Malla**, toychog‘i **Qashqa***.",
             43, "Qiziqchi sahnaga iti Bim, mushugi Malla va toychog‘i Qashqa bilan chiqdi"),
        card("Joy nomlari",
             "*Olmazor* — Toshkentdagi tuman; *Bo‘rijar* — Toshkentdagi kanal. Joy nomlari bosh harf bilan yoziladi.",
             48, "Olmazor - Toshkent shahridagi tuman nomi"),
    ],
    examples=[
        ex("Bosh harfni topish",
           "«Singlim lola tog‘dan lola terdi» — qaysi «lola» bosh harf bilan yoziladi?",
           ["Birinchisi — singlimning ismi.", "Ikkinchisi — gul."],
           "birinchisi: Lola", 47, "Singlim lola tog‘dan lola terdi"),
    ],
    qs=[
        ch("Joy nomlari qanday harf bilan yoziladi?",
           ["bosh harf bilan", "kichik harf bilan", "faqat gap boshida bosh harf bilan", "faqat gap oxirida"],
           ["Bosh harf."],
           47, "Joy nomlari qanday harf bilan yoziladi"),
        ch("Faqat joy nomlari berilgan qator?",
           ["Buxoro, Andijon, Xiva, Qo‘qon", "Namangan, Bahrom, Ziyrak", "Toshkent, Gulasal, Momiq", "Shahnoza, Jamila"],
           ["Shaharlar."],
           47, "Buxoro, Andijon, Xiva, Qo‘qon"),
        ch("«Alimov, Rahimov, Sattorova, Mahmudov, Saidov» — qaysi biri ortiqcha?",
           ["Sattorova", "Alimov", "Rahimov", "Saidov"],
           ["Qiz familiyasi."],
           47, "Alimov, Rahimov, Sattorova, Mahmudov, Saidov"),
        ch("«Qirda … laqabli ot kishnadi» — mos so‘z?",
           ["Boychibor", "Momiq", "Polvon", "Malla"],
           ["Ot laqabi."],
           44, "Foydalanish uchun so‘zlar: Polvon, Momiq, Boychibor"),
        ch("Bo‘rijar nima?",
           ["Toshkentdagi kanal", "Toshkentdagi tuman", "qishloq", "stansiya"],
           ["Kanal."],
           48, "Bo‘rijar - Toshkent shahridagi kanal nomi"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["Ali, Vali, G‘ani", "ali, vali, g‘ani", "Ali, vali, g‘ani", "ALI, VALI, G‘ANI"],
           ["Ismlar bosh harf bilan."],
           30, "ali, vali, g‘ani, sayfi, said qani"),
    ],
)

# 7 ─ 47, 48, 52-mavzu
lesson(
    "Harakat so‘zlari: kim nima qiladi?",
    cards=[
        rule("Harakatdan egasini topish",
             "Harakat so‘zidan uning egasini bilish mumkin: *chirqilladi* — qush, *vizillaydi* — ari, *gumburladi* — "
             "momaqaldiroq.",
             55, "Chirilladi, vizillaydi, gumburladi, chirqilladi"),
        rule("Harakat kuchayishi",
             "*pichirlaydi → gapiradi → qichqiradi*; *jilmayadi → kuladi → xaxolaydi* — harakat **kuchayib** boradi.",
             56, "So‘zlarning harakatini kuchayib borish tartibida yozing"),
        card("Hayvonlar ovozi",
             "It — *vovullaydi*, mushuk — *miyovlaydi*, qo‘y — *ma’raydi*, sher — *o‘kiradi*.",
             58, "Har bir kasb egasi nimani bajarishini yozing"),
    ],
    examples=[
        ex("Tartiblash",
           "«kuladi, jilmayadi, xaxolaydi» — kuchayish tartibida yozing.",
           ["Eng kuchsizi — jilmayadi.", "Eng kuchlisi — xaxolaydi."],
           "jilmayadi, kuladi, xaxolaydi", 56, "pichirlaydi, qichqiradi, gapiradi kuladi, jilmayadi, xaxolaydi"),
    ],
    qs=[
        ch("«vizillaydi» kim yoki nima haqida?",
           ["ari", "it", "sigir", "baliq"],
           ["Ari vizillaydi."],
           55, "Chirilladi, vizillaydi, gumburladi, chirqilladi"),
        ch("Eng kuchli harakat qaysi?",
           ["qichqiradi", "pichirlaydi", "gapiradi", "jim turadi"],
           ["Kuchayish: pichirlaydi → gapiradi → qichqiradi."],
           56, "pichirlaydi, qichqiradi, gapiradi kuladi, jilmayadi, xaxolaydi"),
        ch("Chumchuqning harakatini bildiradigan so‘z?",
           ["chirqillaydi", "o‘kiradi", "suzadi", "irillaydi"],
           ["Chumchuq chirqillaydi."],
           57, "Faqat chumchuqning harakatlarini anglatuvchi so‘zlarni toping"),
        ch("It nima qiladi?",
           ["vovullaydi", "miyovlaydi", "ma’raydi", "kishnaydi"],
           ["vovullaydi."],
           57, "Faqat chumchuqning harakatlarini anglatuvchi so‘zlarni toping"),
        ch("Qaysi so‘z harakatni bildiradi?",
           ["kuylamoq", "baland", "olma", "qizil"],
           ["Nima qilmoq?"],
           69, "Narsalarning harakatini anglatuvchi so‘zlarni ko‘chiring"),
        ch("Ertakda tarvuz ichidan nima chiqdi?",
           ["qovog‘arilar", "oltin", "qushlar", "suv"],
           ["Qovog‘arilar boyni chaqdi."],
           69, "Tarvuz pishishi bilan boy hamma qarindosh-urug‘ini mehmonga chaqiribdi"),
    ],
)

# 8 ─ 50, 52, 56-mavzu
lesson(
    "Belgi so‘zlari va umumiy takrorlash",
    cards=[
        rule("Belgini topish",
             "Belgi so‘zi narsaga mos bo‘ladi: *havorang osmon, mehribon ona, kichkina kuchukcha, baland bino, yashil barg*.",
             70, "Foydalanish uchun so‘zlar: osmon, bola, barg, ona, qiz, olma, bino, quyon, kuchukcha"),
        rule("Ortiqchasini topish",
             "*mehribon, qudratli, quvnoq* — belgi; **favvora** — narsa nomi. *Mushuk, it, toychoq* — hayvon; **tarvuz** — "
             "poliz mevasi.",
             84, "mehribon qudratli quvnoq favvora"),
        card("Tejamkor oila",
             "*Alijonning to‘nchasin Valijonga beramiz…* — kiyim kichiklarga o‘tadi: «Bu oila tejamkor».",
             85, "Alijonning to‘nchasin Valijonga beramiz"),
    ],
    examples=[
        ex("Mos belgi",
           "«…osmon» — qaysi belgi mos: havorang yoki qo‘rqoq?",
           ["Osmon rangi.", "havorang."],
           "havorang osmon", 70, "Foydalanish uchun so‘zlar: osmon, bola, barg, ona, qiz, olma, bino, quyon, kuchukcha"),
    ],
    qs=[
        ch("Qaysi so‘z narsaning belgisini bildiradi?",
           ["shirin", "olma", "yugurdi", "beshta"],
           ["Qanday? — shirin."],
           65, "Narsalarning belgisini anglatuvchi so‘zlarni ko‘chiring"),
        ch("«qo‘rqoq» belgisi kimga mos?",
           ["quyon", "bino", "osmon", "barg"],
           ["qo‘rqoq quyon."],
           70, "Foydalanish uchun so‘zlar: osmon, bola, barg, ona, qiz, olma, bino, quyon, kuchukcha"),
        ch("«mehribon, qudratli, quvnoq, favvora» — qaysi biri belgi emas?",
           ["favvora", "mehribon", "qudratli", "quvnoq"],
           ["favvora — narsa."],
           84, "mehribon qudratli quvnoq favvora"),
        ch("«Mushuk, it, tarvuz, toychoq» — ortiqcha so‘z?",
           ["tarvuz", "mushuk", "it", "toychoq"],
           ["Hayvon emas."],
           83, "Oilada nechanchi farzandsiz"),
        ch("«o‘qituvchi, daftar, musiqachi, haydovchi» — ortiqcha so‘z?",
           ["daftar", "o‘qituvchi", "musiqachi", "haydovchi"],
           ["Nima? — daftar."],
           83, "daftar, musiqachi, haydovchi"),
        ch("«Oilada nechanchi farzandsiz?» savoliga qanday so‘z bilan javob beriladi?",
           ["tartib so‘zi (ikkinchi)", "belgi so‘zi (shirin)", "harakat so‘zi (yurdi)", "ism (Ali)"],
           ["Nechanchi? — tartib."],
           83, "Oilada nechanchi farzandsiz"),
        ch("She’rdagi oila qanday oila?",
           ["tejamkor", "isrofgar", "dangasa", "kichik"],
           ["Kiyimlar ortmaydi."],
           85, "Bu oila tejamkor, deb"),
    ],
)

sys.exit(finish())
