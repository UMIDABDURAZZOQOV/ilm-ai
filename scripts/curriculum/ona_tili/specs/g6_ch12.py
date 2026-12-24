"""6-sinf, 1-qism. Hujjat tili va yozma murojaat."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 12, "Hujjat tili va yozma murojaat",
      "grade6/g6-ch12-hujjat-tili.json", first=61)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Huquqiy matnda tayanch so‘zlar",
    ("Mazmunni ajrating", "Huquqni tushuntirganda “nimaga haqli?”, burchni tushuntirganda “nima qilishi kerak?” deb so‘rang. Darslik parchasida “huquqiga ega” birikmasi imkoniyatni bildiradi.", 191, "insonning huquq va burchlari"),
    ("Matnni sharhlang", "Berilgan parchadan ikki tayanch so‘zni ajrating. Bir gapni o‘z so‘zingiz bilan ayting. “Men o‘qiyman” gapini birinchi shaxs ko‘plikka aylantiring.", 194, "Qanday xulosalar"),
    ("So‘zlarni bog‘lash", "“Erkinlik va shaxsiy daxlsizlik”ni tahlil qiling.", ["Va ikki tushunchani bog‘laydi.","Shaxsiy so‘zi ikkinchi tushunchani aniqlaydi."], "Erkinlik va daxlsizlik ot, shaxsiy sifat, va bog‘lovchi.", 193, "erkinlik va shaxsiy"),
    [
        ("Burchga mos savol qaysi?", ["Nima qilishi kerak?","Qayerda?","Nechta?"], "Burch bajarilishi lozim bo‘lgan vazifaga tegishli.", 191, "insonning huquq va burchlari"),
        ("“Shaxsiy daxlsizlik”da sifatni yozing.", "shaxsiy", "Qanday daxlsizlik deb so‘raladi.", 193, "erkinlik va shaxsiy"),
        ("“Erkinlik va daxlsizlik”dagi bog‘lovchini yozing.", "va", "Ikki otni bog‘lagan.", 193, "erkinlik va shaxsiy"),
        ("“O‘qiyman”ni biz shakliga o‘tkazing.", "o‘qiymiz", "Birinchi shaxs ko‘plikda -miz ishlatiladi.", 191, "insonning huquq va burchlari"),
        ("Matndan xulosa chiqarish uchun nima kerak?", ["Asosiy fikrni ajratish","Faqat so‘zlarni sanash","Satrni uzaytirish"], "Xulosa mazmunni umumlashtiradi.", 194, "Qanday xulosalar"),
    ])

practice(
    "Qoida yaratish va izohli lug‘at",
    ("Qisqa ta’rif", "Izohli lug‘atda atama mazmuni tushunarli ifodalanadi. “Ehtiyojni o‘rganish” nima uchun qoida kerakligini aniqlashdir. Qoida matnida bajariladigan ish ravshan bo‘lsin.", 196, "Ehtiyojni o‘rganish"),
    ("Oiladagi qoidalar", "Oilada umumiy vazifani tanlang. Qoida loyihasini yozing, muhokama qiling, takrorlarni birlashtiring. Kitobchada hayotiy vaziyat, imkoniyat va vazifalarni ajrating.", 197, "Oiladagi qoidalar"),
    ("Qoida loyihasi", "Kitoblar javonga qaytmayapti. Qanday qoida kerak?", ["Muammoni aniqlang.","Aniq harakatni tavsiya qiling va oilada muhokama qiling."], "Kitobni o‘qib bo‘lgach, o‘z joyiga qaytaramiz.", 195, "qonun loyihasini muhokama"),
    [
        ("Birinchi qadam qaysi?", ["Zaruratni aniqlash","Muqovani bezash","Yakuniy nusxani ko‘chirish"], "Avval qoida nima uchun kerakligi aniqlanadi.", 196, "Ehtiyojni o‘rganish"),
        ("Loyiha qabul qilinishidan oldin nima qilinadi?", ["Muhokama qilinadi.","Unutiladi.","Yashiriladi."], "Takliflar muhokamada bildiriladi.", 195, "qonun loyihasini muhokama"),
        ("“Atrof-muhitni asrash”da nimani so‘rog‘iga nima javob beradi?", ["Atrof-muhitni","Asrash","Muhitda"], "-ni tushum kelishigi.", 198, "Atrof-muhitni asrash"),
        ("Aniq qoida qaysi?", ["Navbat bilan gullarni sug‘oramiz.","Gullar chiroyli.","Bog‘ keng."], "Ish va uning tartibi aytilgan.", 197, "Oiladagi qoidalar"),
        ("Atama izohi qanday bo‘lishi kerak?", ["Tushunarli va aniq","Faqat bitta harf","Atamaning takrori"], "Izoh yangi ma’noni ochadi.", 196, "Ehtiyojni o‘rganish"),
    ])

practice(
    "Tashkilot nomlari va qisqartmalar",
    ("Qisqartmani o‘qing", "Birlashgan Millatlar Tashkiloti nomidagi so‘zlarning birinchi harflari BMT shaklini beradi. ToshDTU misolida birinchi bo‘g‘in va keyingi bosh harflar birlashgan.", 205, "Birlashgan Millatlar Tashkiloti"),
    ("Kichik lug‘at", "Parlament, deputat va hukumat so‘zlarini matndan toping. Atama, izoh va matndagi misol uchun jadval chizing. Oltita tashkilot nomi va qisqartmasini yig‘ing.", 200, "atamalar yordamida lug‘at"),
    ("Bosh harfni tekshirish", "“oliy majlis”ni darslikdagi tashkilot nomiga mos yozing.", ["Ikki so‘z alohida qoladi.","Har ikkisini bosh harf bilan boshlang."], "Oliy Majlis.", 202, "Oliy Majlis Prezident"),
    [
        ("Birlashgan Millatlar Tashkilotining qisqartmasi qaysi?", ["BMT","Bmt","bmt"], "Uch so‘zning bosh harflari olingan.", 205, "Birlashgan Millatlar Tashkiloti"),
        ("Qaysi yozuv bo‘g‘in va harflardan tuzilgan?", ["ToshDTU","BMT","AES"], "Tosh qismi to‘liq saqlangan.", 205, "Birlashgan Millatlar Tashkiloti"),
        ("Tashkilot nomini tanlang.", ["Oliy Majlis","oliy majlis","Oliy majlis"], "Darslik namunasida ikkala so‘z bosh harfda.", 202, "Oliy Majlis Prezident"),
        ("Lug‘atga atama bilan birga nima kiritiladi?", ["Izohi","Harf rangi","Satr eni"], "Izoh mazmunni tushuntiradi.", 200, "atamalar yordamida lug‘at"),
        ("“Ijrosini ta’minlaydi” birikmasi qanday axborot beradi?", ["Vazifa haqida","Ism haqida","Rang haqida"], "Fe’l bajariladigan ishni bildiradi.", 204, "jadvalning mos ustuniga"),
    ])

practice(
    "Savol va taklif bilan murojaat qilish",
    ("Murojaat tuzilishi", "Hurmat ifodasi bilan boshlang. Vaziyatni qisqa ayting, savol yoki taklifingizni yozing va minnatdorlik bilan yakunlang. Murojaat aniq masalaga tegishli bo‘lsin.", 207, "Gapni nimadan boshlaysiz"),
    ("Sinfxona mashqi", "Maktabga mehmon kelganini tasavvur qiling. Kutubxona haqida bitta savol va bitta taklif yozing. Matningizni sherigingizga o‘qib, takrorlarni tuzating.", 207, "Qanday takliflaringiz bor"),
    ("Matndan savolga", "“Xalq vakillar orqali qatnashadi” gapida vositani so‘rang.", ["Vakillar orqali birikmasini ajrating.","Shaxsni so‘raydigan olmosh ishlating."], "Xalq kimlar orqali qatnashadi?", 206, "vakillar orqali"),
    [
        ("Murojaat boshiga nima mos?", ["Hurmatli mehmon!","Xayr!","Tamom."], "Tinglovchiga hurmat ko‘rsatiladi.", 207, "Gapni nimadan boshlaysiz"),
        ("Taklifni toping.", ["Kitob almashish kunini tashkil etaylik.","Kitoblar nechta?","Kutubxona ochiq."], "Birinchi gap yangi ishni taklif qiladi.", 207, "Qanday takliflaringiz bor"),
        ("“Zal qachon ochiladi?” nima so‘raydi?", ["Vaqtni","Miqdorni","Sababni"], "Qachon vaqt so‘rog‘idir.", 207, "Qanday takliflaringiz bor"),
        ("“Vakillar orqali”da ko‘makchini yozing.", "orqali", "Orqali vositani bildiradi.", 206, "vakillar orqali"),
        ("Yakun uchun nima mos?", ["E’tiboringiz uchun rahmat.","Murojaatimni boshlayman.","Assalomu alaykum."], "Tinglovchiga tashakkur aytiladi.", 207, "Gapni nimadan boshlaysiz"),
    ])

practice(
    "Muqobil va maqbul so‘zlarining farqi",
    ("Yaqin shakl, boshqa ma’no", "Muqobil tanlash mumkin bo‘lgan boshqa yo‘l, maqbul esa ma’qul deb topilgan yo‘ldir. Fikrni asoslash uchun tanlov mezonini ayting.", 211, "muqobillar ichidan"),
    ("Savol tuzing", "Maktab kutubxonasi uchun yangi kitob yoki qo‘shimcha javon kerakligini bilish uchun ikki savol tuzing. Javoblardan ot, sifat va fe’l toping.", 209, "sifat hamda fe‘lga"),
    ("Tanlovni asoslash", "Javonlarda joy bor, lekin ertak kitoblari kam. Qaysi taklif maqbul?", ["Ikkala variantni yozing.","Ehtiyojga mosini tanlang."], "Yangi ertak kitoblari olish maqbul, chunki bo‘sh javonlar bor.", 211, "muqobillar ichidan"),
    [
        ("Tanlash mumkin bo‘lgan boshqa variant qaysi so‘z bilan ifodalanadi?", "muqobil", "Muqobil boshqa imkoniyatdir.", 211, "muqobillar ichidan"),
        ("Ma’qul deb topilgan yo‘l qanday ataladi?", "maqbul", "Maqbul tanlov mezoniga mos.", 211, "muqobillar ichidan"),
        ("“Faol deputat tingladi”da sifatni yozing.", "faol", "Qanday deputat deb so‘raladi.", 209, "sifat hamda fe‘lga"),
        ("“Faol deputat tingladi”da fe’lni yozing.", "tingladi", "Nima qildi degan so‘roqqa javob.", 209, "sifat hamda fe‘lga"),
        ("“Saylov kuni” birikmasi nimani bildiradi?", ["Vaqtni","Miqdorni","Belgining darajasini"], "Kun qachon degan savolga bog‘liq.", 210, "Saylov kuni va maqsadi"),
    ])

practice(
    "“Men deputat bo‘lsam” muhokama matni",
    ("Shart va natija", "“Men deputat bo‘lsam, murojaatlarni tinglayman” gapida bo‘lsam shartni bildiradi. Fikringizda qiladigan va yo‘l qo‘ymaydigan ishingizni sabab bilan tushuntiring.", 212, "yo‘l qo‘ymaydigan ishlaringiz"),
    ("O‘quv mashqi", "Sinf loyihasi uchun 15 daqiqada dastur tayyorlang. Ikki daqiqada sinfga taklifingizni tushuntiring. Tinglovchilar savol berib, loyiha variantlari bo‘yicha ovozlarni sanasin.", 213, "15 daqiqa vaqt"),
    ("Jarayonni bayon qiling", "Ovozlarni sanash va takliflarni tinglashni tartiblang.", ["Avval takliflarni tinglang.","Ovoz berishdan keyin natijani hisoblang."], "Taqdimot, ovoz berish, sanash, xulosa.", 213, "Ovozlarni sanang"),
    [
        ("“Bo‘lsam”dagi shart qo‘shimchasi qaysi?", ["-sa","-di","-lar"], "-sa shartni ifodalaydi.", 212, "yo‘l qo‘ymaydigan ishlaringiz"),
        ("“Tinglamay qo‘ymayman”ning sodda ijobiy muqobili qaysi?", ["Tinglayman.","Ketaman.","Unutaman."], "Inkorlar o‘rniga aniq ijobiy shakl ishlatiladi.", 212, "yo‘l qo‘ymaydigan ishlaringiz"),
        ("Dastur tayyorlashga necha daqiqa beriladi? Raqam yozing.", "15", "Tayyorlanish va taqdimot vaqti farq qiladi.", 213, "15 daqiqa vaqt"),
        ("Taqdimotga necha daqiqa beriladi? Raqam yozing.", "2", "Har chiqish ikki daqiqa.", 213, "15 daqiqa vaqt"),
        ("Ovoz berishdan keyin qaysi ish bajariladi?", ["Ovozlar sanaladi.","Dastur endi yoziladi.","Mavzu tanlanadi."], "Sanash natijani aniqlaydi.", 213, "Ovozlarni sanang"),
    ])

sys.exit(finish())
