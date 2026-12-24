"""6-sinf, 1-qism. Shifoxona va tabiat haqidagi matnlar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 5, "Shifoxona va tabiat haqidagi matnlar",
      "grade6/g6-ch05-shifoxona-tabiat.json", first=15)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Shifoxona atamalari va diagramma",
    ("Atama va suhbat", "Pediatr bolalar shifokoridir. Suhbatda murojaatni salomlashishdan boshlab, savolga aniq va muloyim javob bering.", 26, "bolalar shifokori"),
    ("Diagrammani o‘qing", "Darslikda ko‘k ustun qon aylanishi, to‘q sariq nafas olish, kulrang ovqat hazm qilish guruhini bildiradi. Toshkent, Jizzax va Sirdaryo guruhida ustunlar mos ravishda 40%, 40%, 50%. Ikki gapda qiyoslang.", 26, "Quyidagi diagrammada"),
    ("Teng ustunlar", "40%, 40%, 50% qatorida nimani kuzatamiz?", ["Avval teng qiymatlarni ajrating.","Uchinchisini ular bilan solishtiring."], "Ko‘k va to‘q sariq teng. Kulrang ulardan 10 foiz bandi yuqori.", 25, "grafik ko‘rinishdagi axborotlarni"),
    [
        ("Bolalar shifokori qanday ataladi?", "pediatr", "Atama bolalar shifokorini bildiradi.", 26, "bolalar shifokori"),
        ("Suhbatga mos muloyim savol qaysi?", ["Sizni nima bezovta qilyapti?","Nega jim turibsan?","Tez gapir!"], "Sizlab berilgan savol hurmat ifodalaydi.", 26, "bolalar shifokori"),
        ("Berilgan uchlikda eng baland ustun qaysi?", ["Kulrang","Ko‘k","To‘q sariq"], "50 soni 40 dan katta.", 26, "Quyidagi diagrammada"),
        ("To‘q sariq qaysi guruhga tegishli?", ["Nafas olish","Qon aylanishi","Ovqat hazm qilish"], "Diagramma izohida ranglar guruhlarga biriktirilgan.", 26, "Quyidagi diagrammada"),
        ("Ko‘k ustun qiymatini foiz belgisi bilan yozing.", "40%", "Birinchi qiymat 40 foiz.", 26, "Quyidagi diagrammada"),
    ])

practice(
    "“Amir” hikoyati va ko‘chma ma’no",
    ("Qiyos", "Hikoyatda amir xalqni boshqaradi, tabib esa bemorga yo‘l ko‘rsatadi. “Tan amiri” birikmasida amir so‘zi ko‘chma ma’noda ishlatilgan.", 27, "tabib tan amiridir"),
    ("Yozma munosabat", "Dangasalikni ko‘chma ma’noda “kasallik” deb olib, uni yengish haqida kichik matn yozing. Sherigingiz tavsiyasining foydali tomonini sabab bilan tushuntiring.", 32, "dangasalik, yolg‘onchilik"),
    ("Murojaatni ajrating", "“Do‘stim ishni bugun boshla”ni tahrirlang.", ["So‘z kimga qaratilganini toping.","Boshdagi undalmadan keyin vergul qo‘ying."], "Do‘stim, ishni bugun boshla.", 31, "Undalma so‘zlovchining"),
    [
        ("“Tan amiri” bilan kim nazarda tutilgan?", ["Tabib","Bog‘bon","Shoir"], "Ibn Sino tabib vazifasini amir ishiga qiyoslaydi.", 27, "tabib tan amiridir"),
        ("“Ranjimoq”ning ma’nodoshi qaysi?", ["Xafa bo‘lmoq","Quvonmoq","Dam olmoq"], "Ranjish ko‘ngil og‘rishini anglatadi.", 29, "kasal ranjimoq sog‘aymoq"),
        ("“Kasal”ning ma’nodoshini belgilang.", ["Bemor","Tabib","Amir"], "Bemor va kasal holatni bir xil bildirishi mumkin.", 29, "kasal ranjimoq sog‘aymoq"),
        ("“Bolalar, navbatni saqlang”dagi undalmani yozing.", "bolalar", "So‘z bolalarga qaratilgan.", 31, "Undalma so‘zlovchining"),
        ("Dangasalik haqida qaysi gap tavsiya beradi?", ["Avval bir kichik vazifani bajaring.","Kun tugadi.","Daftar ochiq edi."], "Gapda bajarish mumkin bo‘lgan ish taklif etilgan.", 32, "dangasalik, yolg‘onchilik"),
    ])

practice(
    "Iqlim matnida atama va ishora",
    ("Ishora nimaga qaratilgan?", "Bu, shu, o‘sha kabi so‘zlar shaxs, narsa yoki avvalgi fikrni ko‘rsatadi. “Havo isidi. Bu holat kuzatildi”da bu so‘zi oldingi xabarga ishora qiladi.", 33, "ko‘rsatish olmoshlari"),
    ("Atamalar daftari", "Ixtilof kelishmovchilikni, migratsiya aholining ko‘chishini bildiradi. Har biri bilan gap tuzing. Keyingi gapda oldingi fikrga “shu” bilan ishora qiling.", 37, "ziddiyat, kelishmovchilik"),
    ("Fikrni kuzating", "“Bir nazariya ilgari surildi. Olimlar bu nazariyani tekshirdi.” Takrorni kamaytiring.", ["Nazariya avval tilga olingan.","Ikkinchi gapda uni olmosh bilan almashtiring."], "Olimlar buni tekshirdi.", 35, "bu nazariyaning"),
    [
        ("Ko‘rsatish olmoshini tanlang.", ["o‘sha","kim","men"], "O‘sha ma’lum narsa yoki fikrga ishora qiladi.", 33, "ko‘rsatish olmoshlari"),
        ("Ixtilofning ma’nodoshi qaysi?", ["Ziddiyat","Hamkorlik","Osudalik"], "Ixtilof kelishmovchilikdir.", 37, "ziddiyat, kelishmovchilik"),
        ("Aholi ko‘chishini ifodalovchi atamani yozing.", "migratsiya", "Matnda ko‘chish jarayoni shunday nomlangan.", 37, "ziddiyat, kelishmovchilik"),
        ("“Nam havo”dagi sifatni yozing.", "nam", "Qanday havo degan so‘roqqa javob.", 34, "zaharli gaz nam havo"),
        ("“Bu nazariya”da bu qanday vazifada?", ["Oldingi fikrni ko‘rsatadi.","Son bildiradi.","Harakat bildiradi."], "Olmosh ilgari aytilgan nazariyaga ishora qilmoqda.", 35, "bu nazariyaning"),
    ])

practice(
    "Sabab va oqibatdan axborot matniga",
    ("Sifat darajalari", "Yashil oddiy, yashilroq qiyosiy, yam-yashil orttirma, yashiltob ozaytirma darajadir. Belgi kuchiga qarab shakl tanlang.", 39, "sifatlarni 4 xil daraja"),
    ("Juftlikda taqdimot", "Darslikdagi suv tanqisligi haqidagi fikrni sabab va oqibatga ajrating. Bir tavsiya yozib, sherigingiz bilan navbatma-navbat taqdim eting. Orol dengizi nomi imlosini tekshiring.", 39, "Tavsiyalaringizni og‘zaki"),
    ("Axborot yozish", "“Tuproq namligi kamaydi. Qurg‘oqchilik xavfi ortdi”ni bog‘lang.", ["Birinchi hodisa sabab ekanini ko‘rsating.","Ikkinchisini oqibat sifatida yozing."], "Tuproq namligi kamaygani uchun qurg‘oqchilik xavfi ortdi.", 38, "SABABLAR OQIBATLAR"),
    [
        ("Qiyosiy darajani toping.", ["pastroq","past","eng past"], "-roq qiyoslashni bildiradi.", 39, "sifatlarni 4 xil daraja"),
        ("Ozaytirma darajani tanlang.", ["yashiltob","yam-yashil","yashilroq"], "Yashiltob biroz yashil tusni bildiradi.", 39, "sifatlarni 4 xil daraja"),
        ("“Namlik kamaygani uchun xavf ortdi”da oqibat qaysi?", ["Xavf ortdi.","Namlik kamaydi.","Yomg‘ir yog‘di."], "Oqibat sababdan keyingi natijadir.", 38, "SABABLAR OQIBATLAR"),
        ("Geografik nom qanday yoziladi?", ["Orol dengizi","orol dengizi","Orol Dengizi"], "Atoqli qism bosh harf bilan yoziladi.", 39, "Tavsiyalaringizni og‘zaki"),
        ("“Yam-yashil” qaysi daraja?", ["Orttirma","Oddiy","Ozaytirma"], "Belgining kuchli ekani ta’kidlangan.", 39, "sifatlarni 4 xil daraja"),
    ])

practice(
    "Resikling haqidagi maqola va fe’l shakllari",
    ("Atamani tanitish", "Resikling maishiy chiqindilarni qayta ishlashdir. Maqola kirishida muammoni, asosiy qismida Xosening ekologik tashabbusi kabi misolni, yakunda xulosani bering.", 41, "maishiy chiqindilarni qayta"),
    ("Harakat va bajaruvchi", "“Men saraladim” o‘tgan zamon, birinchi shaxs birlik. “Biz saralayapmiz” hozirgi zamon, birinchi shaxs ko‘plik. O‘z loyihangiz haqida uch zamonda yozing.", 44, "shaxs-son shakllari"),
    ("Sarlavhadan rejaga", "“Qog‘ozning ikkinchi hayoti” maqolasini rejalang.", ["Avval ishlatilgan qog‘oz muammosini ayting.","Keyin jarayon va natijani ko‘rsating."], "Chiqindi qog‘oz, uni qayta ishlash, yangi mahsulot.", 42, "sarlavhalardan birini tanlang"),
    [
        ("Maishiy chiqindilarni qayta ishlash atamasi qaysi?", ["Resikling","Migratsiya","Intervyu"], "Resikling qayta ishlash jarayonidir.", 41, "maishiy chiqindilarni qayta"),
        ("“Biz gapirdik”dagi fe’l qaysi shaxsda?", ["Birinchi shaxs ko‘plik","Ikkinchi shaxs birlik","Uchinchi shaxs birlik"], "Biz so‘zlovchi va boshqalarni bildiradi.", 44, "shaxs-son shakllari"),
        ("“Saralayapmiz” qaysi zamonda?", ["Hozirgi","O‘tgan","Kelasi"], "Ish hozir davom etmoqda.", 44, "shaxs-son shakllari"),
        ("“Men o‘rgatdim”ni biz bilan ayting. Faqat fe’lni yozing.", "o‘rgatdik", "Birinchi shaxs ko‘plikda -k keladi.", 44, "shaxs-son shakllari"),
        ("Maqola asosiy qismiga nima mos?", ["Muammoni ochuvchi misol","Faqat muallif ismi","Faqat sarlavha"], "Misol mavzuni rivojlantiradi.", 42, "sarlavhalardan birini tanlang"),
    ])

practice(
    "Qog‘ozdan mahsulotgacha loyiha rejasi",
    ("Ketma-ketlik", "Jarayonni tushuntirishda avval, shundan so‘ng, nihoyat birliklarini ishlating. Matnda qog‘oz tozalanadi, aralashma filtrlanadi va yangi mahsulot olinadi.", 46, "elak orqali filtrlanadi"),
    ("Loyiha taqdimoti", "Sinfda qog‘ozni alohida yig‘ish rejasini tuzing. Maqsad, zarur buyumlar, xarajat, ish tartibi va kutilgan foydani ajrating. Sherigingizga bir taklif bering.", 47, "Zarur resurslar"),
    ("Kichik g‘oyani asoslash", "Bitta quti qanday foyda beradi?", ["Keraksiz qog‘ozni boshqa chiqindidan ajrating.","Natijani ayting."], "Belgilangan quti qog‘ozni qayta ishlash uchun alohida yig‘ishga yordam beradi.", 45, "kichik g‘oyalari bilan"),
    [
        ("Matnda aralashma nimadan o‘tkaziladi?", ["Elakdan","Daftardan","Qalamdan"], "Elak orqali filtrlash tilga olingan.", 46, "elak orqali filtrlanadi"),
        ("Qayta ishlangan qog‘ozdan nima olinadi?", ["Karton","Shisha","Temir"], "Karton ro‘yxatdagi mahsulotlardan biri.", 46, "elak orqali filtrlanadi"),
        ("Qog‘oz yig‘ish qutisi rejaning qaysi bandiga kiradi?", ["Zarur resurslar","Xulosa","Maqol"], "Quti ish uchun kerakli buyum.", 47, "Zarur resurslar"),
        ("“Har juma qutini bo‘shatamiz” qaysi bandga mos?", ["Ish jarayoniga","Loyiha nomiga","Atama izohiga"], "Ishning vaqti va tartibi aytilgan.", 47, "Zarur resurslar"),
        ("G‘oyaga munosabatni qaysi gap asoslaydi?", ["Qo‘shilaman, chunki qog‘oz alohida yig‘iladi.","Ha.","Balki."], "Sabab fikrni dalillaydi.", 45, "kichik g‘oyalari bilan"),
    ])

practice(
    "Tabiatni asrash haqidagi nutq",
    ("Maqolni sharhlash", "“Birni kessang, o‘nni ek” tabiatdan olingan boylikni tiklashga undaydi. “Rejasiz ish qolipsiz g‘isht” esa oldindan o‘ylashni ta’kidlaydi.", 48, "Birni kessang, o‘nni ek"),
    ("Munosabat yozing", "Ko‘chada qog‘oz tashlab ketilganini tasavvur qiling. Kuzatuv, munosabat va taklifdan iborat uch gap yozing. Mos maqolni tanlang.", 47, "tasvirlangan holatlarga munosabat"),
    ("Ikki munosabat", "Film tugagach, so‘zlovchi va sinfdoshlari o‘rtasida qanday farq bor?", ["Sinfdoshlar boshqa ishlarga kirishgan.","So‘zlovchi lavhani unutolmagan."], "Bir voqea bolalarga turlicha davom etgan ta’sir ko‘rsatgan.", 48, "O‘sha lavha xayolimdan"),
    [
        ("Daraxt ekish fikriga mos maqolni tanlang.", ["Birni kessang, o‘nni ek.","Rejasiz ish qolipsiz g‘isht.","Til bilgan el biladi."], "Ekish orqali o‘rnini to‘ldirish aytiladi.", 48, "Birni kessang, o‘nni ek"),
        ("“Rejasiz ish” maqolida nima muhim?", ["Oldindan rejalash","Tezroq unutish","Ko‘proq gapirish"], "Qolip va reja o‘xshatilgan.", 48, "Birni kessang, o‘nni ek"),
        ("“Lavha xayolimdan ketmaydi...” oxirida qanday belgi bor?", "ko‘pnuqta", "His va o‘y davom etishi anglashiladi.", 48, "O‘sha lavha xayolimdan"),
        ("Nutqdagi “lekin” nimani bog‘laydi?", ["Zid fikrlarni","Bir xil sonlarni","Ismlarni"], "Muallif o‘z munosabatini boshqalarnikiga qarshi qo‘yadi.", 48, "O‘sha lavha xayolimdan"),
        ("Qaysi jumla taklif bildiradi?", ["Qog‘oz uchun quti qo‘yaylik.","Qog‘oz yerda edi.","Ko‘cha keng."], "-aylik birgalikdagi ishga undaydi.", 47, "tasvirlangan holatlarga munosabat"),
    ])

sys.exit(finish())
