"""Ona tili 7-sinf, 9-mavzu: Maqsadli xarajatlar (PDF 85–93)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 9, "Maqsadli xarajatlar", "grade7/g7-ch09-xarajatlar.json", first=16)

D = "ona-tili-7/"
xarajatlar = pic(D + "p085-xarajatlar.webp", 85, "349,380,513,752", raw=True)
infografika = pic(D + "p089-xarajatlar-infografikasi.webp", 89, "261,497,519,762", raw=True)
restoran = pic(D + "p090-restoran.webp", 90, "226,240,550,505", raw=True)
noutbuk = pic(D + "p091-noutbuk.webp", 91, "43,554,519,757", raw=True)
esse = pic(D + "p093-esse.webp", 93, "43,509,518,756", raw=True)

# 16 ─ Hisob so‘zlari
lesson(
    "Hisob so‘zlari va xarajat turlari",
    figures=[xarajatlar, infografika, restoran],
    cards=[
        rule("Hisob so‘zlari",
             "Narsalarni o‘lchash, sanash uchun ishlatiladigan so‘zlar **hisob (o‘lchov) so‘zlari** — "
             "**numerativlar** deyiladi. Ular ikki xil: **sof** hisob so‘zlari faqat o‘lchov birligini bildiradi "
             "(kilogramm, sentner, daqiqa); **vazifadosh** hisob so‘zlari — predmet nomi o‘lchov ma’nosida keladi: "
             "bir **uy** bug‘doy, o‘n **qadam**.",
             88, "Hisob so‘zlari ikki xil bo‘ladi: sof va"),
        rule("Eskirgan o‘lchov birliklari",
             "Hozir ishlatilmaydigan **eskirgan (arxaik)** o‘lchov birliklari maqollarda saqlanib qolgan: "
             "**misqol, botmon** (og‘irlik), **chaksa** (don o‘lchovi), **tosh** (masofa). «Obro‘ misqollab keladi, "
             "botmonlab ketadi.» «Tentakka Quva bir tosh.»",
             88, "Obro‘ misqollab keladi, botmonlab ketadi"),
        card("Xarajat turlari",
             "**Zaruriy** xarajat — yashash uchun juda muhim narsalarga: oziq-ovqat (un, yog‘, kartoshka). "
             "**Majburiy** xarajat — to‘lanmasa ko‘ngilsizlik bo‘ladi: yo‘l haqi, kommunal to‘lovlar. **Ixtiyoriy** "
             "xarajat — ularsiz ham yashasa bo‘ladi, lekin zavq beradi: bodroq, restoranda ovqatlanish, konsert.",
             85, "Masalan, oziq-ovqat sotib olishga ketadigan xarajat",
             figs=["p085-xarajatlar", "p090-restoran"]),
        card("Byudjet",
             "**Byudjet** — bir oy davomida topadigan va sarflaydigan barcha pullarimiz miqdori. Byudjet hisobini "
             "yuritish sarf-xarajatni nazorat qilishga, u daromaddan ko‘payib ketmasligiga yordam beradi.",
             89, "Byudjet bu bir oy davomida biz topadigan va sarflaydigan barcha pullarning miqdoridir",
             fig="p089-xarajatlar-infografikasi"),
    ],
    examples=[
        ex("Hisob so‘zining turini aniqlaymiz",
           "«Narimon eshikni ochdi-yu bir uy bug‘doyni ko‘rib, qotib qoldi.» «uy» bu yerda qanday hisob so‘zi?",
           ["«uy» asli predmet nomi.", "Bu gapda bug‘doyning miqdorini o‘lchab kelyapti."],
           "vazifadosh hisob so‘zi", 88, "Narimon eshikni ochdi-yu bir uy bug‘doyni ko‘rib, qotib qoldi"),
    ],
    qs=[
        ch("«Numerativlar» qaysi atama bilan ma’nodosh emas?",
           ["son", "hisob so‘zlari", "o‘lchov so‘zlari", "barchasi ma’nodosh"],
           ["Numerativlar — hisob so‘zlari, o‘lchov so‘zlari; son boshqa so‘z turkumi."],
           87, "qaysi atama bilan ma‘nodosh emas"),
        ch("«1 kilo shakar» birikmasida «kilo» qaysi so‘z o‘rnida ishlatilgan?",
           ["kilogramm", "kilometr", "gramm", "litr"],
           ["Shakar og‘irlik bilan o‘lchanadi — kilogramm."],
           87, "qaysi so‘z o‘rnida ishlatilgan"),
        ch("Sof hisob so‘zlari haqida qaysi ma’lumot to‘g‘ri?",
           ["faqat o‘lchov birligini bildiradi, boshqa ma’nosi yo‘q", "boshqa ma’nolari ham bo‘ladi",
            "faqat uzunlik va hajmni bildiradi", "faqat pul birligini bildiradi"],
           ["Sof hisob so‘zi faqat o‘lchov birligi."],
           87, "Faqatgina o‘lchov birligini bildiradi, boshqa ma‘nolari mavjud emas"),
        ch("Qaysi so‘z orqali og‘irlikni ifodalash mumkin?",
           ["sentner", "kilometr", "sotix", "litr"],
           ["Sentner — og‘irlik o‘lchovi; kilometr — uzunlik, sotix — yer maydoni."],
           87, "orqali og‘irlikni ifodalash mumkin"),
        ch("Qaysi biri arxaik (eskirgan) o‘lchov birligi?",
           ["chaksa", "tiyin", "sotix", "metr"],
           ["Chaksa — eskirgan o‘lchov birligi."],
           88, "Quyidagilardan qaysi bir arxaik o‘lchov birligi hisoblanadi"),
        ch("«Eskirgan», «arxaik» atamalari qanday so‘zlarga nisbatan ishlatiladi?",
           ["hozirda ishlatilmaydigan so‘zlarga", "maqollarda qo‘llanadigan so‘zlarga",
            "qadimda ishlatilmagan so‘zlarga", "yangi so‘zlarga"],
           ["Arxaik — hozirda ishlatilmaydigan."],
           88, "atamalari qanday so‘zlarga nisbatan ishlatiladi"),
        ch("Qaysi gapda sof hisob so‘zi qo‘llangan?",
           ["Naima tushundiki, bir daqiqa ham kutish mumkin emas.", "Narimon bir uy bug‘doyni ko‘rdi.",
            "O‘n qadam sanab, chegara chizdi.", "Bir savat olma keltirdi."],
           ["daqiqa — faqat o‘lchov birligi, sof hisob so‘zi."],
           88, "Naima tushundiki, bir daqiqa ham kutish mumkin emas"),
        ch("Yo‘l haqi qaysi turdagi xarajat?",
           ["majburiy", "ixtiyoriy", "zaruriy emas", "keraksiz"],
           ["Transport xizmatidan foydalansangiz, haqini to‘lashingiz kerak."],
           85, "Masalan, yo‘l haqi"),
        ch("Bodroq sotib olish qaysi turdagi xarajat?",
           ["ixtiyoriy", "majburiy", "zaruriy", "soliq"],
           ["Bodroqsiz ham yashash mumkin, lekin u rohat beradi."],
           85, "Masalan, bodroq sotib olishga ketadigan xarajat"),
        ch("Byudjet nima?",
           ["bir oyda topadigan va sarflaydigan barcha pullar miqdori", "faqat oylik maosh", "faqat xarajatlar ro‘yxati",
            "bank krediti"],
           ["Byudjet — topadigan va sarflaydigan pullar miqdori."],
           89, "Byudjet bu bir oy davomida biz topadigan va sarflaydigan barcha pullarning miqdoridir"),
    ],
)

# 17 ─ Sonlar imlosi va munozara matni
lesson(
    "Sonlar imlosi va munozara matni",
    figures=[noutbuk, esse],
    cards=[
        rule("Munozara matni",
             "Munozara matnining masalaning **ijobiy va salbiy** jihatlarini qiyoslovchi turi bor: masala "
             "qarama-qarshi fikrlar asosida ko‘rib chiqiladi. **Kirish** — mavzu bayoni, shaxsiy fikr "
             "bildirilmaydi. **Asosiy qism** — kamida ikki xatboshi: ijobiy jihatlar va dalillar, salbiy jihatlar "
             "va dalillar. **Xulosa** — muallif o‘z fikrini bildiradi.",
             92, "Bunday matnda masala qarama-qarshi fikrlar asosida ko‘rib chiqiladi"),
        rule("Esse tavsiyalari",
             "Avval masalaning ijobiy va salbiy jihatlari ro‘yxatini tuzing; har bir fikrni hayotiy dalil bilan "
             "asoslang; adabiy til me’yorida, so‘zlashuv uslubini qo‘shmay yozing; har bir xatboshini uning "
             "mazmuniga ishora qiluvchi jumla bilan boshlang.",
             93, "Adabiy til me‘yorlariga amal qilgan holda, so‘zlashuv uslubini qo‘shmasdan yozing",
             fig="p093-esse"),
        card("Sonlarning yozilishi",
             "Arab raqami bilan yozilgan tartib son chiziqcha bilan beriladi: **7-sinf** («7-inchi sinf», «7 sinf» "
             "emas), **2019-yil 13-may**. Sonlarni so‘z bilan yozganda: 63 — oltmish uch. Katta sonlar xonalarga "
             "ajratib yoziladi: 5 500 000 so‘m.",
             92, "7-sinf № 16-maktab"),
        card("Xarajatlarni farqlash",
             "Iqtisodchi bir oy hamma xarajatini yozib bordi: taksi o‘rniga avtobusda borsa — 14 600 so‘m, «Coca-Cola» "
             "o‘rniga oddiy suv olsa — 3000 so‘m tejaladi. 5 500 000 so‘mlik noutbuk — kutilmagan, lekin zaruriy "
             "xarajat; bunday xarajatlar uchun oldindan pul to‘plash kerak (Hoshimjon Ayoziy).",
             91, "14 600 so‘m tejar ekanman", fig="p091-noutbuk"),
    ],
    examples=[
        ex("Tartib sonni to‘g‘ri yozamiz",
           "«7-sinf», «7-inchi sinf», «7 sinf» — qaysi biri to‘g‘ri yozilgan?",
           ["Raqam bilan yozilgan tartib sonda -inchi qo‘shimchasi o‘rniga chiziqcha qo‘yiladi.",
            "Chiziqchasiz «7 sinf» miqdor son bo‘lib qoladi."],
           "7-sinf", 92, "7-sinf № 16-maktab 7-inchi sinf"),
    ],
    qs=[
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["7-sinf", "7-inchi sinf", "7 sinf", "7chi sinf"],
           ["Tartib son raqam bilan yozilganda chiziqcha qo‘yiladi."],
           92, "7-sinf № 16-maktab 7-inchi sinf 16-maktab 7 sinf"),
        txt("«63» sonini so‘z bilan yozing.",
            "oltmish uch", ["Namuna: 63 — oltmish uch."],
            101, "63 – oltmish uch"),
        ch("Ijobiy va salbiy jihatlarni qiyoslovchi munozara matnida masala qanday ko‘rib chiqiladi?",
           ["qarama-qarshi fikrlar asosida", "faqat ijobiy tomondan", "faqat salbiy tomondan", "hikoya qilib"],
           ["Masala qarama-qarshi fikrlar asosida ko‘rib chiqiladi."],
           92, "Bunday matnda masala qarama-qarshi fikrlar asosida ko‘rib chiqiladi"),
        ch("Munozara matnining qaysi qismida muallif shaxsiy fikr bildirmaydi?",
           ["kirishda", "xulosada", "asosiy qismning oxirida", "hamma qismida"],
           ["Kirishda faqat mavzu va umumiy fikrlar yoziladi."],
           92, "Unda muallif hech qanday shaxsiy fikr bildirmaydi"),
        ch("Asosiy qism kamida nechta xatboshidan iborat bo‘ladi?",
           ["ikkita", "bitta", "to‘rtta", "beshta"],
           ["1-xatboshi — ijobiy, 2-xatboshi — salbiy jihatlar."],
           92, "Bu qism kamida ikkita xatboshidan iborat bo‘ladi"),
        ch("Muallif o‘z fikrini va yakuniy mulohazasini qaysi qismda yozadi?",
           ["xulosada", "kirishda", "sarlavhada", "asosiy qismning boshida"],
           ["Xulosada muallif masalaga o‘z fikrini bildiradi."],
           92, "Bu xatboshida muallif masalaga o‘z fikrini bildiradi"),
        ch("Esse yozishda qaysi tavsiya berilgan?",
           ["so‘zlashuv uslubini qo‘shmasdan yozish", "faqat so‘zlashuv uslubida yozish",
            "dalil keltirmaslik", "xatboshilarsiz yozish"],
           ["Adabiy til me’yorlariga amal qilgan holda yozish kerak."],
           93, "so‘zlashuv uslubini qo‘shmasdan yozing"),
        ch("Muallif taksi o‘rniga avtobusda borsa qancha tejaydi?",
           ["14 600 so‘m", "3000 so‘m", "16 000 so‘m", "5000 so‘m"],
           ["Avtobusda ketsa, 14 600 so‘m tejar ekan."],
           91, "14 600 so‘m tejar ekanman"),
        ch("Muallif noutbuk xaridini qanday xarajat deb biladi?",
           ["kutilmagan, lekin zaruriy", "ixtiyoriy va keraksiz", "har oy takrorlanadigan", "majburiy soliq"],
           ["Noutbuk ishi uchun kerak edi — kutilmagan, lekin zaruriy."],
           91, "kutilmagan, lekin zaruriy xarajatlarni ham ko‘zdan qochirmaslik lozim"),
    ],
)

sys.exit(finish())
