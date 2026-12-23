"""6-sinf, 1-qism. Dehqon mehnatidan teleefirgacha."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 7, "Dehqon mehnatidan teleefirgacha",
      "grade6/g6-ch07-dehqon-va-teleefir.json", first=27)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Infografikadan publitsistik matnga",
    ("Grafik axborot", "Infografika matn, tasvir va raqamni birlashtiradi. Bir mahsulotning ikki davrdagi ko‘rsatkichini bir xil birlikda solishtiring.", 69, "uzatishning grafik usuli"),
    ("Ommaga murojaat", "Darslikda yanvar–sentabr bo‘yicha sut miqdori 2020-yilda 7,9, 2021-yilda 8,1 million tonna. O‘quvchilar gazetasi uchun raqamlar bilan boshlanadigan xabar yozib, dehqon mehnatini qadrlashga chaqiring.", 68, "dehqonchilikning ijtimoiy"),
    ("Dalil bilan asoslash", "Nega dehqonga sabr kerak?", ["Ob-havo yildan yilga o‘zgaradi.","Hosil ham har safar bir xil bo‘lmaydi."], "Dehqon o‘zgaruvchan sharoitda mehnat qilgani uchun sabrli bo‘lishi kerak.", 70, "dehqonchilik har yili"),
    [
        ("Matn va grafikni birlashtiradigan axborot shakli nima?", "infografika", "Ma’lumot tasvir bilan birga taqdim etiladi.", 69, "uzatishning grafik usuli"),
        ("7,9 va 8,1 million tonna qatorida qanday o‘zgarish bor?", ["O‘sish","Kamayish","O‘zgarish yo‘q"], "8,1 avvalgi 7,9 dan katta.", 68, "dehqonchilikning ijtimoiy"),
        ("Sut miqdorini taqqoslashda nima bir xil bo‘lishi kerak?", ["O‘lchov birligi","Yil raqami","Har bir qiymat"], "Ikkala qiymat million tonnada berilgan.", 68, "dehqonchilikning ijtimoiy"),
        ("Sabr zaruratini qaysi dalil ochadi?", ["Ob-havo turlicha keladi.","Matn uzun.","Sarlavha qisqa."], "Sharoit hosilga ta’sir qiladi.", 70, "dehqonchilik har yili"),
        ("Gazetadagi da’vatni tanlang.", ["Yerimizni asraylik!","Yer so‘zida uch harf bor.","Yer nam edi."], "Birinchi gap o‘quvchini harakatga chaqiradi.", 71, "yerga, tuproqqa muhabbat"),
    ])

practice(
    "Bobodehqon tasviri va Beruniyning dam olishi",
    ("Badiiy tasvir", "“Yer yugurib tinmaydi” misrasida yerga jonli mavjudot harakati berilgan. “Oydek”dagi -dek esa o‘xshatishni bildiradi.", 72, "Yer yugurib tinmaydi"),
    ("Manzara yarating", "Zilol suv, unumdor tuproq va nihol so‘zlari bilan dalangizni tasvirlang. Bir jonlantirish va bir undov ishlating. So‘ng bir gapni xolis xabar shakliga keltiring.", 77, "unumdor tuproq"),
    ("Ohangni eshiting", "Beruniy dam olish lazzati haqida gapirganda “oh” nimani anglatadi?", ["U mehnat jarayonidan zavqlanganini eslang.","Undovni gap mazmuniga qarab izohlang."], "Oh bu o‘rinda mamnunlikni bildiradi.", 75, "hayot lazzatini"),
    [
        ("Beruniy dam olgan kunlardan biri qaysi?", ["Navro‘z kuni","Har juma","Oyning oxiri"], "Matnda Navro‘z va ilk o‘rim eslanadi.", 73, "bug‘doyga birinchi"),
        ("“Oydek yuz”da nima bor?", ["O‘xshatish","Sanash","So‘roq"], "-dek qiyosni bildiradi.", 72, "Yer yugurib tinmaydi"),
        ("“Yer yugurdi”da qaysi usul bor?", ["Jonlantirish","Izohlash","Hisoblash"], "Yerga yugurish harakati berilgan.", 72, "Yer yugurib tinmaydi"),
        ("“Oh, naqadar go‘zal!”da undovni yozing.", "oh", "Oh hayajonni bildiradi.", 75, "hayot lazzatini"),
        ("“Unumdor tuproq”da belgi bildirgan so‘zni yozing.", "unumdor", "Tuproqning xususiyati ifodalangan.", 77, "unumdor tuproq"),
    ])

practice(
    "Dasturda yaratilgan tasvirni izohlash",
    ("Atamani sodda ayting", "Kompyuter grafikasi dastur vositasida tasvir yaratish bilan bog‘liq. Animatsiyada tasvir harakatlanayotgandek ko‘rinadi. Uch o‘lchamli modelda balandlik, kenglik va chuqurlik ifodalanadi.", 80, "maxsus dasturlar ko‘magida"),
    ("Kasbni tanlang", "Grafika jamoasida dasturchi, ijodkor yoki rejissyor vazifasini tanlang. Ta’lim uchun qanday model taklif qilishingizni ikki sabab bilan bayon qiling.", 82, "Animatsiya deganda"),
    ("Hayvon tasviri", "Nega noyob hayvonni ekranda ko‘rsatish uchun grafikadan foydalanishadi?", ["Uni suratga olish qiyin bo‘lishi mumkin.","Dasturda uning modeli yaratiladi."], "Grafika hayvonni joyiga olib kelmay tasvirlash imkonini beradi.", 81, "qiyin sahnalarni suratga"),
    [
        ("Kompyuter grafikasida tasvir nima yordamida yaratiladi?", ["Maxsus dastur","Oddiy daftar","Faqat ovoz"], "Darslik ta’rifida dastur asosiy vositadir.", 80, "maxsus dasturlar ko‘magida"),
        ("Olinma atamani belgilang.", ["kompyuter","ko‘z","qo‘l"], "Kompyuter boshqa tildan kirgan atama.", 78, "olinma so‘zlar"),
        ("Tasvirga harakat berish qanday ataladi?", "animatsiya", "Ketma-ket tasvir harakat taassurotini beradi.", 82, "Animatsiya deganda"),
        ("3D modeldagi uchinchi o‘lchamni toping. Kenglik, balandlik va ...", "chuqurlik", "Uch o‘lcham hajmni ifodalaydi.", 82, "Animatsiya deganda"),
        ("Grafika foydasini asoslovchi fikr qaysi?", ["Qiyin lavhani model orqali ko‘rsatish mumkin.","Kompyuter stol ustida.","Dastur nomi qisqa."], "Birinchi gap foydalanish sababini ochadi.", 81, "qiyin sahnalarni suratga"),
    ])

practice(
    "Animator uchun e’lon",
    ("Qo‘shma ot", "Tuya va qush ikki mustaqil asos bo‘lib, tuyaqush nomini hosil qiladi. Markaziy Osiyo kabi ikkinchi qismi atoqli ot bo‘lgan joy nomlari ajratib yoziladi.", 83, "Birdan ortiq asosdan"),
    ("Studiya vazifasi", "Animator kerakligi haqida e’lon yozing. Ish vazifasi, kerakli ko‘nikma va murojaat usulini kiriting. E’loningizdagi qo‘shma otni toping.", 85, "yaxshi animatorga ehtiyojingiz"),
    ("Umumiy gapni aniqlashtirish", "“Yaxshi mutaxassis kerak”ni tahrirlang.", ["Kasbni aniq ayting.","Vazifa va murojaat usulini qo‘shing."], "Studiyamizga multfilm qahramonlariga harakat beradigan animator kerak. Ish namunangizni studiyaga taqdim eting.", 85, "yaxshi animatorga ehtiyojingiz"),
    [
        ("Tuya va qushdan hosil bo‘lgan nomni yozing.", "tuyaqush", "Ikki asos qo‘shib yozilgan.", 83, "Birdan ortiq asosdan"),
        ("“Qo‘lqop” nechta asosdan tuzilgan? Raqam yozing.", "2", "Qo‘l va qop ikki asosdir.", 83, "Birdan ortiq asosdan"),
        ("To‘g‘ri joy nomini tanlang.", ["Janubiy Amerika","Janubiyamerika","Janubiy amerika"], "Ikkinchi qism atoqli ot.", 84, "ikkinchi qismi atoqli"),
        ("Qaysi sarlavha aniq?", ["Studiyaga animator kerak","Yangilik","Diqqat"], "Kasb va ish joyi bildirilgan.", 85, "yaxshi animatorga ehtiyojingiz"),
        ("Animator mahoratini nima ko‘rsatadi?", ["Ish namunasi","Stol o‘lchami","Qog‘oz soni"], "Ijodiy ish kasbiy ko‘nikmani ko‘rsatadi.", 85, "yaxshi animatorga ehtiyojingiz"),
    ])

practice(
    "Efir uchun ikki xil kirish",
    ("Tinglovchini hisobga oling", "“Xayrli kech, azizlar!” samimiy murojaatdir. Rasmiy xabarda voqea, joy va vaqt aniq beriladi. Tasdiqlanmagan xabarni taxmin sifatida ajrating.", 87, "Xayrli kech, azizlar"),
    ("Ko‘rsatuv sharhi", "Bir ko‘rsatuvni tanlang. Mavzusi, boshlovchining nutqi va sizga ta’sir qilgan lavhani yozing. Bahoyingizni aniq misol bilan himoya qiling.", 88, "shaxsiy qarashlaringiz"),
    ("Bir xabar ikki uslubda", "Maktabda kitobxonlar uchrashuvini e’lon qiling.", ["Rasmiy variantda vaqt va joyni ayting.","Do‘stona variantda bevosita murojaat qiling."], "Bugun soat uchda kutubxonada uchrashuv bo‘ladi. Do‘stlar, bugun uchda kutubxonada ko‘rishamiz!", 90, "Telekanal, efir, intervyu"),
    [
        ("“Xayrli kech, azizlar!”dagi undalma qaysi?", "azizlar", "Boshlovchi tinglovchilarga murojaat qilgan.", 87, "Xayrli kech, azizlar"),
        ("Muxbirning savol-javob shaklidagi suhbati nima?", "intervyu", "Intervyuda suhbatdosh savollarga javob beradi.", 90, "Telekanal, efir, intervyu"),
        ("Qaysi baho asoslangan?", ["Nutq tushunarli, chunki atamalar izohlandi.","Zo‘r.","Menga yoqmadi."], "Baho sababi aytilgan.", 86, "o‘z fikrini himoya"),
        ("Qaysi birlik xabar boshqalardan eshitilganini anglatadi?", ["Aytishlaricha","Albatta","Shubhasiz"], "Eshitilgan axborot manbasi bilvosita ko‘rsatiladi.", 87, "Xayrli kech, azizlar"),
        ("Shaxsiy munosabatni belgilang.", ["Menga suhbat yoqdi.","Suhbat tugadi.","Ikki kishi qatnashdi."], "Birinchi gap baho beradi.", 88, "shaxsiy qarashlaringiz"),
    ])

practice(
    "Sport xabari va boshlovchi fazilatlari",
    ("Kasbiy belgi", "Topqir, so‘zamol, uddaburon so‘zlari qanday boshlovchi degan savolga javob bo‘ladi. Tez javob topish uchun topqirlik zarur.", 91, "topqir, so‘zamol, uddaburon"),
    ("Xabarni mashq qiling", "Darslikdagi Nodirbek Abdusattorov haqidagi ma’lumotlardan foydalaning. Uning 2021-yil 29-dekabrdagi rapid g‘alabasi haqida xabar yozing. Juftingiz bilan ikki savolli intervyu tuzing.", 93, "rapid (tezkor shaxmat)"),
    ("Yo‘nalish tanlash", "Shaxmat musobaqasini kim sharhlashi ma’qul?", ["Musobaqa sportga kiradi.","Boshlovchining ixtisosini tanlang."], "Sport sharhlovchisi o‘yin tafsilotlarini tushuntiradi.", 92, "yangiliklar va sport"),
    [
        ("Tez yechim topa oladigan kishini qaysi sifat bildiradi?", ["Topqir","Baland","Sariq"], "Topqir vaziyatga mos yo‘l topadi.", 91, "topqir, so‘zamol, uddaburon"),
        ("“So‘zamol boshlovchi”da sifatning so‘rog‘i nima?", ["Qanday?","Qachon?","Nechta?"], "Boshlovchining belgisi so‘ralmoqda.", 91, "topqir, so‘zamol, uddaburon"),
        ("Rapidning darslikdagi izohi nima?", ["Tezkor shaxmat","Oddiy suhbat","Jamoaviy yugurish"], "Atama qavs ichida izohlangan.", 93, "rapid (tezkor shaxmat)"),
        ("Qaysi savol sportchining tayyorgarligini ochadi?", ["Musobaqaga qanday tayyorlandingiz?","Zal kattami?","Bugun dushanbami?"], "Savol mashq jarayonini so‘raydi.", 93, "rapid (tezkor shaxmat)"),
        ("Sport sharhlovchisiga mos mavzu qaysi?", ["Turnir yakuni","Ob-havo ma’lumoti","Kuy tarixi"], "Turnir sport voqeasidir.", 92, "yangiliklar va sport"),
    ])

practice(
    "Kasblar va tasviriy ifodalar",
    ("Tasviriy ifoda", "Kasb nomi o‘rnida uning muhim xususiyatini obrazli aytish mumkin. “Salomatligimiz posbonlari” shifokorlarni, “samo lochinlari” uchuvchilarni bildiradi.", 95, "Salomatligimiz posbonlari"),
    ("Kasb tanlash", "Bir sohadagi uch kasbni yozing. O‘zingiz tanlagan kasb uchun zarur sifatlarni ayting. “Hunarli yigit mevali daraxt” maqolini tanlovingizga bog‘lang.", 94, "Hunarli yigit"),
    ("So‘roq va vazifa", "“Shifokorning vazifasi”da birinchi so‘zni tekshiring.", ["Kimning vazifasi deb so‘rang.","-ning qo‘shimchasini ajrating."], "Shifokorning so‘zi vazifa kimga tegishli ekanini aniqlaydi.", 95, "So‘zning gapdagi vazifasini"),
    [
        ("“Samo lochinlari” kimlar?", ["Uchuvchilar","Dehqonlar","Bog‘bonlar"], "Parvoz belgisi o‘xshatishga asos bo‘lgan.", 95, "Salomatligimiz posbonlari"),
        ("“Qalam ahli”ga mos kasb egasini toping.", ["Yozuvchi","Quruvchi","Haydovchi"], "Yozuvchi so‘z bilan ijod qiladi.", 95, "Salomatligimiz posbonlari"),
        ("“Mevali daraxt”dagi sifatni yozing.", "mevali", "Meva so‘ziga -li qo‘shilgan.", 94, "Hunarli yigit"),
        ("“Dehqonning” qaysi savolga javob bo‘ladi?", ["Kimning?","Kimni?","Kimdan?"], "-ning egalik munosabatini ko‘rsatadi.", 95, "So‘zning gapdagi vazifasini"),
        ("Bir sohaga yaqin kasblarni belgilang.", ["Fermer va agronom","Uchuvchi va bog‘bon","Me’mor va yozuvchi"], "Fermer va agronom qishloq xo‘jaligi bilan bog‘liq.", 94, "Hunarli yigit"),
    ])

sys.exit(finish())
