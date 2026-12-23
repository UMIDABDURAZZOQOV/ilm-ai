"""4-sinf, 4-qism. Bo‘lishli va bo‘lishsiz fe’llar, qo‘shimchalar va loyiha."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p4", 5, "Bo‘lishli va bo‘lishsiz fe’llar, qo‘shimchalar va loyiha",
      "grade4/g4p4-ch05-bolishli-bolishsiz-fellar.json", first=15)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Harakat bajarildimi?",
    ("Harakatni tasdiqlash va inkor qilish", "«Hasan yozdi» gapida ish bajarilgan. Yozdi bo‘lishli fe’l. «Hasan yozmadi» gapida ish bajarilmagan. Yozmadi bo‘lishsiz fe’l. Undagi -ma inkorni bildiradi.", 43, "Kelmadi, o‘tirdi, yozmadi"),
    ("Ikki ustunli hikoya", "Keldi, kelmadi, o‘ynadi va o‘ynamadi fe’llarini ikki ustunga ajrating. Bir bola o‘yinga kelib, ikkinchisi kelmaganini to‘rt gapda tasvirlang. Har gapning fe’lini belgilang.", 44, "To‘rtta yoki beshta gapdan iborat matn tuzing"),
    ("Topishmoqdagi ishora", "«Bu yoqqa qarasangiz, ko‘rinmaydi. Soyangizga qarasangiz, ko‘rinadi». Qaysi so‘zlar bir ishni tasdiqlab va inkor qilib kelgan?", ["Nima qiladi? Ko‘rinadi.","Nima qilmaydi? Ko‘rinmaydi."], "Ko‘rinadi bo‘lishli, ko‘rinmaydi bo‘lishsiz.", 45, "Soyangizga qarasangiz, ko‘rinadi"),
    [
        ("«Kelmadi, o‘tirdi, yozmadi» qatoridan bo‘lishli fe’lni yozing.", "o‘tirdi", "O‘tirish bajarilgan, qolgan ikkita ish inkor qilingan.", 43, "Kelmadi, o‘tirdi, yozmadi"),
        ("«Yozmadi»dagi inkor qo‘shimchasini chiziqchasiz yozing.", "ma", "Yoz + ma + di. -di zamonni bildiradi.", 43, "Kelmadi, o‘tirdi, yozmadi"),
        ("Qaysi fe’l harakatning bajarilmasligini bildiradi?", ["ko‘rinmaydi","ko‘rinadi","ko‘rindi"], "Ko‘rinmaydi so‘zida -ma bor.", 45, "Soyangizga qarasangiz, ko‘rinadi"),
        ("«Chopsa, chopilmaydi» parchasidagi bo‘lishsiz fe’lni yozing.", "chopilmaydi", "Chopilmaydi fe’li inkorni bildiradi.", 45, "Chopsa, chopilmaydi"),
        ("Qaysi gapda avval bo‘lishli, so‘ng bo‘lishsiz fe’l bor?", ["Ali keldi, Vali kelmadi.","Ali kelmadi, Vali keldi.","Ikkisi keldi va o‘ynadi."], "Keldi tasdiqni, kelmadi inkorni bildiradi.", 44, "To‘rtta yoki beshta gapdan iborat matn tuzing"),
    ])

practice(
    "Fe’lning zamonini saqlab, bo‘lishsiz shakl yasaymiz",
    ("-ma qayerga qo‘shiladi?", "Harakatni inkor qilishda -ma odatda fe’l asosidan keyin, zamon qo‘shimchasidan oldin keladi. Yozdi — yozmadi. Yozayapti — yozmayapti. Bajaruvchi va zamonni saqlang.", 47, "Bo‘lishli fe‘llarni bo‘lishsiz fe‘llarga aylantiring"),
    ("She’rdagi inkor", "«Charchamayman sira ham» misrasidagi fe’lni bo‘lishli shaklga aylantiring. Sira ham so‘zlarini olib tashlab, yangi gapning ma’nosini tushuntiring.", 46, "Charchamayman sira ham"),
    ("Bajaruvchini saqlang", "«Men chizdim. U uxlayapti» gaplarini bo‘lishsiz qiling.", ["Chiz + ma + di + m shaklida -m saqlanadi.","Uxla + ma + yapti shaklida hozirgi zamon saqlanadi."], "Men chizmadim. U uxlamayapti.", 47, "Bo‘lishli fe‘llarni bo‘lishsiz fe‘llarga aylantiring"),
    [
        ("«Bordi»ning bo‘lishsiz shaklini yozing.", "bormadi", "Bor + ma + di.", 47, "Bo‘lishli fe‘llarni bo‘lishsiz fe‘llarga aylantiring"),
        ("«Kelyapti»ni hozirgi zamonda inkor qiling.", "kelmayapti", "Kel asosiga -ma, keyin -yapti qo‘shiladi.", 47, "Bo‘lishli fe‘llarni bo‘lishsiz fe‘llarga aylantiring"),
        ("«Ishlaydi»ga vaqt ma’nosi mos bo‘lishsiz shaklni toping.", ["ishlamaydi","ishlamadi","ishlamayapti"], "Ishlamaydi odatdagi harakatni inkor qiladi.", 47, "Bo‘lishli fe‘llarni bo‘lishsiz fe‘llarga aylantiring"),
        ("«Charchamayman»ning bo‘lishli shaklini yozing.", "charchayman", "Charcha + y + man. Birinchi shaxs saqlanadi.", 46, "Charchamayman sira ham"),
        ("«Mehnatdan qo‘rqma» gapida qaysi ishni qilmaslik aytilgan?", ["qo‘rqish","mehnat qilish","ishlash"], "Qo‘rqma fe’li qo‘rqishni inkor qiladi.", 47, "Mehnatdan qo‘rqma"),
    ])

practice(
    "Chalkash so‘zlardan mazmunli gap va matn",
    ("Fe’l atrofida gap tuzamiz", "Avval gapdagi ishni toping. So‘ng kim bajarganini, ish nimaga qaratilganini so‘rang. «Aholi uni ardoqlagan» gapida kim ardoqlagan? Aholi. Nimani ardoqlagan? Uni.", 48, "Uni qadimgi Misr aholisi juda ardoqlagan"),
    ("Bahor manzarasi", "«Ko‘chat, ekdik, bahorda» va «suv, quydik, ko‘chatga» guruhlaridan ketma-ket ikki gap tuzing. Birinchi gapdagi ish tugagach, ikkinchisi qanday boshlanganini ayting.", 50, "Chalkash berilgan so‘zlardan gaplar tuzing"),
    ("Sumalak haqida", "«Katta, bahorda, qozonda, pishirildi, sumalak» so‘zlaridan gap tuzing.", ["Nima pishirildi? Sumalak.","Qachon? Bahorda. Qayerda? Katta qozonda."], "Bahorda katta qozonda sumalak pishirildi.", 50, "katta, bahorda, qozonda, pishirildi, sumalak"),
    [
        ("«Aholi uni ardoqlagan» gapidan fe’lni yozing.", "ardoqlagan", "Aholi nima qilgan? Ardoqlagan.", 48, "Uni qadimgi Misr aholisi juda ardoqlagan"),
        ("«O‘z tilimda gapirmadim» so‘zlaridagi fe’l qanday shaklda?", ["Bo‘lishsiz","Bo‘lishli","Ko‘plikdagi bo‘lishli"], "Gapir + ma + di + m. -ma inkorni bildiradi.", 49, "o‘z tilimda gapirmadim"),
        ("«Katta qozonda sumalak pishirildi» gapida qozonda qaysi fe’lga bog‘langan?", "pishirildi", "Qayerda pishirildi? Qozonda.", 50, "katta, bahorda, qozonda, pishirildi, sumalak"),
        ("«Biz bog‘imizga ko‘chat …» gapini o‘tgan zamonda to‘ldiring.", ["ekdik","ekaman","ekding"], "Biz shakliga ekdik mos keladi.", 50, "Chalkash berilgan so‘zlardan gaplar tuzing"),
        ("«Gul ekdik» gapini mazmunan davom ettiring.", ["So‘ng unga suv quydik.","Qalamim yangi edi.","Kecha kitob tugadi."], "Unga so‘zi gulga ishora qiladi. Sug‘orish ekishdan keyingi ish.", 50, "Chalkash berilgan so‘zlardan gaplar tuzing"),
    ])

practice(
    "Fasl haqidagi matnni o‘zgartiramiz",
    ("Matnni qayta o‘qish", "Fe’lni inkor qilganda gapning ma’nosi o‘zgaradi. «Kecha qor yog‘di» va «Kecha qor yog‘madi» turli kunlarga mos xabarlar bo‘lishi mumkin. Matndagi boshqa gaplar yangi fikrga mosligini tekshiring.", 51, "qayta matn tuzing"),
    ("Zid so‘z va inkor", "Kelmoq va ketmoq qarama-qarshi yo‘nalishlarni ifodalaydi. Ikkalasi ham bo‘lishli fe’l. Kelmadi esa kelish yuz bermaganini bildiradi. Bu odam ketganini anglatishi shart emas.", 52, "Siz antonim topinglar"),
    ("Kamalak ko‘rindimi?", "«Yomg‘ir yog‘di. Osmonda kamalak paydo bo‘ldi» matnida faqat ikkinchi xabarni inkor qiling.", ["Birinchi gapni saqlayman.","Paydo bo‘ldi birikmasida bo‘ldi fe’lini bo‘lmadi qilaman."], "Yomg‘ir yog‘di. Osmonda kamalak paydo bo‘lmadi.", 51, "Yomg‘irdan so‘ng osmonda kamalak"),
    [
        ("«Yomg‘ir yog‘adi» gapidagi fe’lning bo‘lishsiz shaklini yozing.", "yog‘maydi", "Yog‘ asosiga -ma qo‘shamiz.", 51, "Bahorda havo iliq bo‘ladi va yomg‘ir yog‘adi"),
        ("«Havo sovuq bo‘ldi» gapini inkor qiling.", ["Havo sovuq bo‘lmadi.","Havo issiq bo‘ldi.","Havo juda sovuq bo‘ldi."], "Sovuq bo‘lmagan havo iliq ham bo‘lishi mumkin.", 51, "qayta matn tuzing"),
        ("«Keldi» so‘zining bo‘lishsiz shakli qaysi?", ["kelmadi","ketdi","qaytdi"], "Kelmadi inkor, ketdi esa boshqa harakat.", 52, "Siz antonim topinglar"),
        ("Qaysi juftlikda ikkita bo‘lishli fe’l bor?", ["ochdi, yopdi","ochdi, ochmadi","yopmadi, ochmadi"], "Qarama-qarshi ishlar bajarilgan.", 52, "Siz antonim topinglar"),
        ("«Kamalak paydo bo‘lmadi» gapidagi bo‘lmadi so‘zini bo‘lishli qilib yozing.", "bo‘ldi", "-ma olib tashlansa, bo‘ldi qoladi.", 51, "Yomg‘irdan so‘ng osmonda kamalak"),
    ])

sys.exit(finish())
