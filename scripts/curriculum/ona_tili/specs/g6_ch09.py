"""6-sinf, 1-qism. Raqamli muloqot va muhokama matni."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 9, "Raqamli muloqot va muhokama matni",
      "grade6/g6-ch09-raqamli-muloqot.json", first=39)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Raqamli atamalarni izohlash",
    ("Izohlovchi bog‘lovchi", "Ya’ni oldin aytilgan fikrni aniqlashtiradi. Undan avval vergul qo‘yiladi. Masalan, “U hisbelgi, ya’ni tuyg‘uni bildiruvchi belgi yubordi”.", 121, "aniqlik kiritish"),
    ("Ikki qarash", "Onlayn ta’limning bir qulayligi va bir qiyinligini yozing. Notanish atamaga o‘zbekcha izoh toping. Izohni ya’ni yordamida bog‘lang.", 117, "Onlayn ta‘limning afzalliklari"),
    ("Ta’rif tuzing", "Smartfonni qanday qurilma deb atash mumkin?", ["U qanday ma’lumot bilan ishlashini ayting.","Turini bildiruvchi so‘zni qo‘shing."], "Smartfon raqamli axborot bilan ishlaydigan qurilma.", 119, "Raqamlashtirilgan axborot"),
    [
        ("Ya’ni qanday vazifani bajaradi?", ["Izohlaydi","Zidlaydi","Sanaydi"], "U fikrni aniqlashtiradi.", 121, "aniqlik kiritish"),
        ("Ya’ni oldidan qanday belgi qo‘yiladi?", "vergul", "Izoh asosiy bo‘lakdan vergul bilan ajratiladi.", 121, "aniqlik kiritish"),
        ("“Onlayn ta’lim”ni qanday sodda ifodalash mumkin?", ["Internet orqali o‘qish","Daftar sotib olish","Yo‘lga chiqish"], "Mashg‘ulot tarmoq orqali o‘tadi.", 117, "Onlayn ta‘limning afzalliklari"),
        ("Raqamli qurilmani toping.", ["Smartfon","Chizg‘ich","Daftar"], "Smartfon raqamli axborot bilan ishlaydi.", 119, "Raqamlashtirilgan axborot"),
        ("Fikrni asoslaydigan gapni tanlang.", ["Masofadan o‘qish qulay, chunki yo‘lga vaqt ketmaydi.","Qulay.","Menimcha, yaxshi."], "Sabab fikrga dalil bo‘ladi.", 117, "Onlayn ta‘limning afzalliklari"),
    ])

practice(
    "Xabarni adabiy shaklga keltirish",
    ("Hisbelgi va tinish belgisi", "Hisbelgi shaxsiy yozishmada hissiy holatni yetkazishi mumkin. Gap oxiriga uning maqsadiga mos tinish belgisi baribir qo‘yiladi.", 123, "shaxsiy yozishmalarda"),
    ("Sababni yozing", "Darslikdagi parolni boshqalarga ko‘rsatmaslik tavsiyasini o‘qing. “Chunki” bilan sabab, “shuning uchun” bilan natija qatnashgan gap yozing. Haqiqiy yozishma o‘rniga o‘zingiz tuzgan xabarni tahrirlang.", 124, "parolni hech kimga"),
    ("Shoshilib yozilgan xabar", "“Asalomalekum yahwimisan”ni tahrirlang.", ["Salomlashish imlosini tiklang.","Savolni alohida gap qiling."], "Assalomu alaykum! Yaxshimisan?", 122, "Assalomu alaykum"),
    [
        ("“Nma”ni to‘g‘rilang.", "nima", "Birinchi bo‘g‘inda i yoziladi.", 122, "Assalomu alaykum"),
        ("Hisbelgi qayerda mos?", ["Shaxsiy yozishmada","Ariza sarlavhasida","Hujjat imzosida"], "Hisbelgi norasmiy muloqotga xos.", 123, "shaxsiy yozishmalarda"),
        ("Savolga hisbelgi qo‘shilsa ham qaysi belgi kerak?", ["So‘roq belgisi","Vergul","Qavs"], "Hisbelgi tinish belgisi vazifasini o‘zgartirmaydi.", 123, "shaxsiy yozishmalarda"),
        ("Qisqa matnli xabarlar xizmatining qisqartmasi qaysi?", ["SMS","MMS","IG"], "SMS qisqa xabarlar xizmatini anglatadi.", 125, "Qisqa xabarlar"),
        ("Tavsiya sababini qaysi so‘z bilan boshlash mumkin?", ["chunki","lekin","hamda"], "Chunki sababni tushuntiradi.", 124, "parolni hech kimga"),
    ])

practice(
    "O‘lchov qisqartmalari va hisob so‘zlari",
    ("Birlikni tanlash", "Darslik jadvalida soat h, minut min, kilogramm kg bilan ifodalanadi. Son bilan birlik orasida bo‘sh joy qoldiriladi.", 127, "To‘g‘risi 1 h bo‘ladi"),
    ("Lug‘at bilan ishlash", "Misqol va botmon kabi tarixiy o‘lchov nomlarini lug‘atdan toping. Ular qatnashgan matnni bugungi o‘lchov birliklari berilgan jadval bilan qiyoslang.", 128, "tarixiy o‘lchov so‘zlarining"),
    ("Hisob so‘zini topish", "“Uch piyola sut”ni tahlil qiling.", ["Uch miqdorni, sut mahsulotni bildiradi.","Ular orasida idish nomi bor."], "Piyola ot bo‘lib, hisob so‘zi vazifasini bajargan.", 128, "uch piyola sut"),
    [
        ("Bir soatni qisqartirib yozing.", "1 h", "Soat uchun h ishlatiladi.", 127, "To‘g‘risi 1 h bo‘ladi"),
        ("Kilogramm belgisi qaysi?", ["kg","km","min"], "kg vazn o‘lchovini bildiradi.", 127, "To‘g‘risi 1 h bo‘ladi"),
        ("“Ikki qop kartoshka”da hisob so‘zini yozing.", "qop", "Qop mahsulot miqdorini ifodalashga xizmat qiladi.", 128, "uch piyola sut"),
        ("“Bir hovuch suv”dagi hovuch qaysi turkum?", ["Ot","Fe’l","Sifat"], "Hovuch hisob so‘zi vazifasidagi ot.", 128, "uch piyola sut"),
        ("Tarixiy birlikni toping.", ["Misqol","Kilogramm","Metr"], "Misqol qadimiy o‘lchov nomi.", 128, "tarixiy o‘lchov so‘zlarining"),
    ])

practice(
    "“Falsafa toshini qidirib” matni va kuzatuv bayoni",
    ("O‘z va ko‘chma ma’no", "“Oltin uzuk”da material, “oltin kuz”da rang va go‘zallik ifodalangan. “Temir iroda”dagi temir ham mustahkamlikni bildiradi.", 130, "Oltin Kumush Mis Temir"),
    ("Kuzatuv bayoni", "Darslikdagi tasvirlar asosida kerakli narsalar, jarayon, kuzatilgan natija va xulosani alohida yozing. Miqdor bilan hisob so‘zini ishlating. Juftingiz yozgan matnda ketma-ketlikni tekshiring.", 132, "Erishiladigan natija"),
    ("Kutilmagan natija", "Izlangan narsa boshqa, topilma boshqa bo‘lsa, buni qanday aytamiz?", ["Dastlabki maqsadni aniqlang.","Kutilmagan natijani undan ajrating."], "Izlanishda tasodifiy kashfiyot yuz berdi.", 129, "tasodifiy kashfiyotlar"),
    [
        ("Ko‘chma ma’noni tanlang.", ["oltin qo‘llar","oltin uzuk","oltin tanga"], "Mohirlik nazarda tutilgan.", 130, "Oltin Kumush Mis Temir"),
        ("“Temir iroda” nimani bildiradi?", ["Mustahkam iroda","Metall buyum","Og‘ir yuk"], "Temirning mustahkamlik belgisi ko‘chgan.", 130, "Oltin Kumush Mis Temir"),
        ("“G‘alati”ning matnga mos ma’nodoshi qaysi?", ["G‘ayrioddiy","Doimiy","Oddiy"], "Toshning noodatiy ko‘rinishi aytilgan.", 131, "ko‘rinishi g‘alati"),
        ("“Nima kuzatildi?” savoli qaysi qismga tegishli?", ["Natijaga","Sarlavhaga","Jihozlar ro‘yxatiga"], "Natija kuzatilgan holatni bildiradi.", 132, "Erishiladigan natija"),
        ("“Nimani bilib oldik?” qaysi qismga mos?", ["Xulosa","Jarayon boshi","Buyumlar nomi"], "Xulosa kuzatuvdan kelib chiqadi.", 132, "Erishiladigan natija"),
    ])

practice(
    "Belgini izohlash va muhokama savoli",
    ("Belgidan gapga", "Yo‘naltiruvchi belgi qayerga borishni bildiradi. Taqiqlovchi belgi mumkin bo‘lmagan harakatni anglatadi. Izohni qisqa va tushunarli yozing.", 134, "Belgilarga mos izohni"),
    ("Muhokama", "“Kim ko‘proq aybdor?” savolining o‘zi xulosa bo‘la olmaydi. Matndan ikki holatni ajrating. Qaysi fikr dalilga tayanganini izohlab yozing.", 135, "KIM KO‘PROQ AYBDOR"),
    ("Taqiq shakli", "“Olov yoqmang!” gapidagi fe’lni tahlil qiling.", ["Yoq asosini toping.","-ma bo‘lishsizlik, -ng murojaat shaklini bildiradi."], "Fe’l buyruq orqali taqiqni anglatgan.", 135, "Sayrga chiqqanda olov"),
    [
        ("“Qayerga?” savoliga qaysi belgi javob beradi?", ["Yo‘naltiruvchi","Taqiqlovchi","Baho belgisi"], "Yo‘nalish joyni ko‘rsatadi.", 134, "Belgilarga mos izohni"),
        ("“Yoqmang”dagi bo‘lishsizlik qo‘shimchasi qaysi?", ["-ma","-ng","-di"], "-ma ishni bajarmaslikni bildiradi.", 135, "Sayrga chiqqanda olov"),
        ("Matn sarlavhasi qanday gap?", ["So‘roq","Darak","Buyruq"], "Kim so‘roq olmoshi qatnashgan.", 135, "KIM KO‘PROQ AYBDOR"),
        ("Bosh g‘oyani tanlashda nimaga tayanamiz?", ["Butun matn mazmuniga","Faqat so‘nggi harfga","Satrlar soniga"], "Bosh fikr matndagi dalillarni umumlashtiradi.", 137, "matnning bosh g‘oyasiga"),
        ("Bahsni davom ettiruvchi savolni tanlang.", ["Fikringizga qanday dalil bor?","Soat necha?","Kitob qaysi rangda?"], "Dalil so‘ralganda qarash tekshiriladi.", 135, "KIM KO‘PROQ AYBDOR"),
    ])

practice(
    "Muhokama essesi va ko‘makchi fe’l",
    ("Fe’lning ikki vazifasi", "“U kitobni oldi”da oldi mustaqil harakatni bildiradi. “U matnni o‘qiy boshladi”da o‘qiy yetakchi, boshladi harakat boshlanishini bildiruvchi ko‘makchi fe’l.", 139, "Harakatning bajarilish"),
    ("Esse va baholash", "Darslikdagi munozara uchun qarashingizni yozing. Bir dalil, unga qarshi fikr va xulosa keltiring. Sherigingizning so‘z tanlovi va gaplar bog‘lanishini tekshiring.", 140, "fikrlarning asoslangani"),
    ("Xabarni muhokamaga aylantiring", "“Bu fikrga dalil zarur”ni savolga aylantiring.", ["Dalilning turini so‘rang.","Tinglovchini javobga chorlang."], "Siz bu fikrni qanday dalil bilan asoslar edingiz?", 138, "muhokamaga undovchi"),
    [
        ("“O‘qiy boshladi”dagi yetakchi fe’lni yozing.", "o‘qiy", "Asosiy harakat o‘qish.", 139, "Harakatning bajarilish"),
        ("“Yoza boshladi”da ko‘makchi fe’l nimani bildiradi?", ["Boshlanishni","Tugashni","Vaqt miqdorini"], "Yozish boshlangan.", 139, "Harakatning bajarilish"),
        ("“U xat yubordi”dagi yubordi qanday fe’l?", ["Mustaqil","Ko‘makchi","To‘liqsiz"], "Xat jo‘natish asosiy harakat.", 139, "Harakatning bajarilish"),
        ("“Siz nima deb o‘ylaysiz?” gapining maqsadi nima?", ["Fikr so‘rash","Buyurish","Xabar berish"], "Suhbatdosh mulohazaga chorlangan.", 138, "muhokamaga undovchi"),
        ("Esseda fikr asosini nima ko‘rsatadi?", ["Dalil","Bet soni","Qog‘oz o‘lchami"], "Dalil qarash nima uchun tanlanganini ochadi.", 140, "fikrlarning asoslangani"),
    ])

practice(
    "Azizaning xabarnomasini tahrir qilish",
    ("Muqobil tanlash", "Azizaning xabarida “sotsial set” o‘rnida ijtimoiy tarmoq, “programma” o‘rnida dastur, “informatsiya” o‘rnida axborot ishlatish mumkin.", 141, "o‘zbekcha tarjimasi"),
    ("Jarayonni yozing", "Olmali pirog haqidagi lavha uchun reja yozing. Masalliqlar, tayyorlash bosqichlari va natijani ketma-ket joylang. “Avval”, “so‘ng”, “oxirida” birliklaridan foydalaning.", 141, "barcha jarayonlarni"),
    ("Ikki ma’no", "“O‘qib chiqdim” va “o‘qib berdim”ni farqlang.", ["Chiqdim ish yakunini bildiradi.","Berdim boshqa kishi uchun o‘qilganini anglatadi."], "Birinchisida tugallanish, ikkinchisida birovga o‘qish ta’kidlangan.", 141, "o‘qib chiqmoq o‘qib bermoq"),
    [
        ("“Programma”ning o‘zbekcha muqobilini yozing.", "dastur", "Dastur shu ma’noni beradi.", 141, "o‘zbekcha tarjimasi"),
        ("“Sotsial set” o‘rniga qaysi birlik mos?", ["Ijtimoiy tarmoq","Shaxsiy daftar","Kitob javoni"], "Gap onlayn muloqot vositasi haqida.", 141, "o‘zbekcha tarjimasi"),
        ("Qaysi birikma tugallanishni bildiradi?", ["o‘qib chiqdi","o‘qiy boshladi","o‘qib turibdi"], "Chiqdi harakat yakunini ko‘rsatadi.", 141, "o‘qib chiqmoq o‘qib bermoq"),
        ("“Ukamga ertak o‘qib berdim”dagi ko‘makchi fe’lni yozing.", "berdim", "Yetakchi fe’l o‘qib.", 141, "o‘qib chiqmoq o‘qib bermoq"),
        ("Yakuniy qadamni qaysi so‘z bilan boshlaysiz?", ["Oxirida","Avval","Dastlab"], "Oxirida so‘zi yakunni bildiradi.", 141, "barcha jarayonlarni"),
    ])

sys.exit(finish())
