"""3-sinf, 4-qism: fe’lning so‘roqlari, ma’nosi va ustozga xat."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g3-p4", 4, "Fe’lning so‘roqlari va ma’nosi",
      "grade3/g3p4-ch04-fel-soroqlari-va-manosi.json", first=10)


def practice(title, definition, activity, example, questions):
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=[ch(prompt, options, [solution], page, quote)
               for prompt, options, solution, page, quote in questions])


FEL = "Shaxs va narsaning harakatini bildirgan so‘zlar"
SOROQ = "Nima qildi? Nima qilyapti? Nima qiladi?"
MATN = "Matnni o‘qing va husnixat asosida ko‘chirib"
YAQIN = "Tuzgan gaplaringizdagi fe‘llarga yaqin ma‘noli fe‘llar toping"
XAT = "ustozingizni xursand qilish uchun xat yoki tabriknoma yoza olasizmi"
MOS = "qaysi fe‘llar gap mazmuniga mos kelishini aniqlab"
JONIVOR = "qaysi fe‘llar jonivorlar harakatiga mos kelishini aniqlab"

practice(
    "Fe’lni harakat va so‘roq orqali topish",
    ("Harakatni ifodalovchi so‘z", "Fe’l shaxs yoki narsaning harakatini bildiradi. Topish uchun nima qildi?, nima qilyapti? yoki nima qiladi? deb so‘rang.", 30, FEL),
    ("Matnda fe’lni aniqlash", "Gap kim yoki nima haqida ekanini toping. Shu shaxs yoki narsaning harakati aytilgan joyga savol bering.", 29, "ularga so‘roq bering. Bahodir biroz turgach"),
    ("Gapni tahlil qilish", "«Bahodir so‘z boshladi.» Harakatni toping.",
     ["Bahodir — gapda tilga olingan shaxs.", "Bahodir nima qildi? So‘z boshladi."],
     "boshladi — fe’l", 29, "Bahodir biroz turgach, so‘z boshladi"),
    [
        ("«Bolaning oyog‘i sinibdi» gapida fe’l qaysi?", ["sinibdi", "oyog‘i", "bolaning"], "Nima qildi? Sinibdi.", 29, "Yiqilib tushib, oyog‘i sinibdi"),
        ("Qaysi so‘z harakatni bildirdi?", ["yozdi", "daftar", "chiroyli"], "Yozdi fe’l, u nima qildi? so‘rog‘iga javob.", 30, FEL),
        ("«Bolalar o‘ynayapti» gapidagi fe’lga qaysi so‘roq mos?", ["nima qilyapti?", "nima qildi?", "nechta?"], "O‘ynayapti ayni paytdagi harakat.", 30, SOROQ),
        ("«U har kuni kitob o‘qiydi» gapidagi fe’l qaysi?", ["o‘qiydi", "kitob", "har kuni"], "O‘qiydi harakatni ifodalaydi.", 30, SOROQ),
        ("«Bola sog‘aydi» gapida «sog‘aydi»ning ma’nosiga qaysi fe’l yaqin?", ["tuzaldi", "zoriqdi", "yiqildi"], "Sog‘aydi va tuzaldi salomatlik yaxshilanganini bildiradi.", 31, "sog‘aymoq so‘ziga yaqin ma‘noli fe‘l berilgan"),
    ],
)

practice(
    "Fe’lning so‘roqlari: bo‘lib o‘tgan, davom etayotgan va odatiy ish",
    ("Mos so‘roqni tanlash", "Nima qildi? tugallangan ishga, nima qilyapti? davom etayotgan ishga, nima qiladi? esa odatiy yoki keyingi ishga mos kelishi mumkin.", 34, SOROQ),
    ("Matndan namuna oling", "Har fe’l uchun shu gapga mos so‘roq yozing. Bir xil ish boshqa shaklda yozilsa, so‘roq ham o‘zgaradi.", 33, MATN),
    ("Bir harakat, uch shakl", "«Kuyladi», «kuylayapti», «kuylaydi»ga mos so‘roqlarni toping.",
     ["Kuyladi — harakat bajarilgan.", "Kuylayapti — hozir davom etmoqda. Kuylaydi — odatiy yoki keyingi ish."],
     "nima qildi? — kuyladi; nima qilyapti? — kuylayapti; nima qiladi? — kuylaydi",
     34, "yog‘di kuylayapti o‘ylaydi"),
    [
        ("«Jasurbek nonushtasini yo‘qotib qo‘ydi» gapida kesimning so‘rog‘i qaysi?", ["nima qildi?", "nima qilyapti?", "nima qiladi?"], "Yo‘qotib qo‘ydi — bo‘lib o‘tgan ish.", 32, "Jasurbek maktabda nonushtasini yo‘qotib qo‘ydi"),
        ("Qaysi so‘z nima qilyapti? so‘rog‘iga javob?", ["kuylayapti", "yog‘di", "o‘ylaydi"], "Kuylayapti — hozirgi ish.", 34, "yog‘di kuylayapti o‘ylaydi"),
        ("«O‘ylaydi» fe’liga qaysi so‘roq mos?", ["nima qiladi?", "nima qildi?", "kim?"], "O‘ylaydi nima qiladi? so‘rog‘iga javob beradi.", 34, "yog‘di kuylayapti o‘ylaydi"),
        ("«Hozir she’r o‘qiyapman» gapida fe’lga qanday savol berasiz?", ["nima qilyapman?", "nima qildim?", "nima qilaman?"], "Hozir va o‘qiyapman davom etayotgan harakatni bildiradi.", 34, SOROQ),
        ("«Sport zalida musobaqalar o‘tkaziladi» gapida fe’l qaysi?", ["o‘tkaziladi", "musobaqalar", "sport"], "Musobaqalar nima qilinadi? O‘tkaziladi.", 33, "sport zalida musobaqalar o‘tkaziladi"),
    ],
)

practice(
    "Yaqin ma’noli fe’llarni ma’noni saqlab almashtirish",
    ("Ma’nodosh yoki yaqin fe’llar", "Bir-biriga yaqin ishni bildirgan fe’llar gapda o‘rin almashishi mumkin. Almashtirgandan keyin asosiy fikr o‘zgarmaganini tekshiring.", 35, YAQIN),
    ("Boshqa turkumlardan ajrating", "Avval harakat bildirgan so‘zlarni toping. So‘ng ularga yaqin harakatni bildiradigan fe’l tanlang.", 36, "bildirgan sozlarni ajratib, yaqin ma‘noii fe‘llar bilan birga yozing"),
    ("Bitta gapning ikki shakli", "«Odiljon gullarni yoqtiradi» gapini asosiy ma’noni saqlab o‘zgartiring.",
     ["Yoqtiradi ishning qandayligini emas, munosabatni ifodalaydi.", "Yaxshi ko‘radi yaqin ma’no beradi."],
     "Odiljon gullarni yaxshi ko‘radi.", 35, "Odiljon gullarni yoqtiradi (yaxshi ko‘radi"),
    [
        ("«Yoqtiradi»ga yaqin fe’l qaysi?", ["yaxshi ko‘radi", "yo‘qotadi", "hisoblaydi"], "Yoqtiradi va yaxshi ko‘radi yaqin munosabatni bildiradi.", 35, "Odiljon gullarni yoqtiradi (yaxshi ko‘radi"),
        ("«Gullarni parvarishlaydi»ga qaysi ifoda yaqin?", ["gullarga qaraydi", "gullarni uzadi", "gullarni sanaydi"], "Gullarga qarash ularni parvarish qilish ma’nosida.", 35, "parvarishlaydi (qaraydi, o‘stiradi)"),
        ("Qaysi so‘z fe’l?", ["uxladi", "qizil", "daftar"], "Uxladi harakat yoki holatni bildiradi.", 36, "Yugurdi, o‘qidi, uxladi, dam oldi"),
        ("«Quvondi»ga yaqin ma’noli fe’l qaysi?", ["xursand bo‘ldi", "xafa bo‘ldi", "o‘qib chiqdi"], "Quvondi va xursand bo‘ldi yaqin hisni ifodalaydi.", 36, "ellik, quvondi, ko‘rdi"),
        ("Yaqin fe’l tanlagach, nimani tekshirasiz?", ["gapning asosiy fikri saqlanganini", "fe’lning harflari soni o‘zgarmaganini", "fe’l otga aylanganini"], "Yaqin fe’l gapning ma’nosiga mos bo‘lishi kerak.", 35, YAQIN),
    ],
)

practice(
    "Ijodkorlik soati: qadrli ustozga xat",
    ("Xat tuzilishi", "Ustozga hurmat bilan murojaat qiling. Nega xat yozayotganingizni va nimadan minnatdor ekaningizni ayting.", 37, XAT),
    ("Yozing va tekshiring", "Ustozingiz ko‘rsatgan bitta yordam haqida ikki gap yozing. Ustozni tasvirlagan sifatni va uning ishini bildirgan fe’lni belgilang.", 38, "5 ta fe‘l so‘z turkumiga oid so‘z"),
    ("Minnatdorlik bildirish", "Ustozingizga darsda yordam bergani uchun qisqa xat yozing.",
     ["Murojaat bilan boshlang.", "Aniq yordamni ayting va rahmat bildiring."],
     "Hurmatli ustozim! Bugun qiyin topshiriqni misol bilan tushuntirdingiz. Yordamingiz uchun rahmat. Hurmat bilan, Kamol.",
     37, "Hurmatli ustozim! Sizni tez-tez eslab turaman"),
    [
        ("Ustozga yozilgan xatni nima bilan boshlash mumkin?", ["Hurmatli ustozim!", "Ha, kitob stolda.", "Masala javobi yetti."], "Murojaat xat kimga yozilganini ko‘rsatadi.", 37, "Hurmatli ustozim! Sizni tez-tez eslab turaman"),
        ("Qaysi gap minnatdorlik sababini aniq aytadi?", ["Topshiriqni tushuntirganingiz uchun rahmat.", "Havo bugun salqin.", "Yangi daftar oldim."], "Yordamning qaysi turi uchun rahmat aytilgani ma’lum.", 37, XAT),
        ("«Mehribon ustoz masalani tushuntirdi» gapidagi fe’lni toping.", ["tushuntirdi", "mehribon", "ustoz"], "Nima qildi? Tushuntirdi.", 38, "5 ta fe‘l so‘z turkumiga oid so‘z"),
        ("«Mehribon ustoz» birikmasida sifat qaysi?", ["mehribon", "ustoz", "ikkalasi"], "Mehribon ustozning xislatini bildiradi.", 38, "5 ta sifat so‘z turkumiga oid so‘z"),
        ("Xatga qaysi yakun mos?", ["Hurmat bilan, Dilnoza.", "Kitob stol ustida.", "Nima qilyapti?"], "Xat oxirida yozuvchi o‘z ismini qo‘yadi.", 37, XAT),
    ],
)

practice(
    "Gapga mos fe’l tanlash: odam, jonivor va narsa harakati",
    ("Gapdagi ishga e’tibor bering", "Fe’lni tanlashdan oldin ishni kim yoki nima bajarishini va qanday vaziyat tasvirlanganini o‘qing.", 39, MOS),
    ("Aniq fe’l ishlating", "Jonivor harakatiga mos fe’l tanlang. Qush shoxga qo‘nadi, tovuq don cho‘qiydi.", 40, JONIVOR),
    ("Qushning harakati", "«Qush shoxga …» gapini qo‘ndi, kuyladi, cho‘qidi so‘zlaridan biri bilan to‘ldiring.",
     ["Shoxga yo‘nalishni bildiradi.", "Qo‘ndi qush uchishdan to‘xtab shoxga tushganini aytadi."],
     "Qush shoxga qo‘ndi.", 40, "Qushlar simyog‘ochga (qo‘ndi, o‘tirdi)"),
    [
        ("«Tovuq donni …» gapini qaysi fe’l to‘ldiradi?", ["cho‘qidi", "chopdi", "qo‘ndi"], "Cho‘qidi donni tumshug‘i bilan olganini bildiradi.", 40, JONIVOR),
        ("Qaysi fe’l poyezdning bekatdan jo‘nashini bildiradi?", ["ketdi", "mo‘raladi", "uyg‘ondi"], "Poyezd ketdi — bekatdan jo‘nab chiqdi.", 41, "Poyezd soat 10 da"),
        ("«Munira barvaqt … va yuzini yuvdi» gapida nima qilgani aytilishi mumkin?", ["uyg‘ondi", "qo‘ndi", "cho‘qidi"], "Uyg‘ondi ertalab uyqudan turganini anglatadi.", 39, "Munira barvaqt"),
        ("«Men onamga uy ishlarida …» gapiga qaysi fe’l mos?", ["yordamlashaman", "quvlayman", "yashiraman"], "Yordamlashaman uy ishlarini birga bajarishni anglatadi.", 41, "Men uy ishlarida onamga"),
        ("Qaysi juftlikda fe’l ega bildirgan narsaga mos?", ["Olapar mo‘raladi.", "Daftar don cho‘qidi.", "Qalam uyg‘ondi."], "Olapar jonivor bo‘lib, uychasidan mo‘ralashi mumkin.", 40, "Olapar uychasidan (qarayapti, mo‘ralayapti)"),
    ],
)

sys.exit(finish())
