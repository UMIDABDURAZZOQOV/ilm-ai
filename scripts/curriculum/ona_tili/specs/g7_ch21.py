"""7-sinf, 1-qism. Diagramma, esse va ijodiy matn."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 21, "Diagramma, esse va ijodiy matn",
      "grade7/g7-ch21-ijodiy-matn.json", first=40)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Yangiliklar diagrammasi va yozishma tahriri",
    ("Ko‘rsatkichni sharhlash", "Darslikda yangiliklarni muntazam kuzatuvchilar 87%, do‘stdan kelgan xabarni ochuvchilar 66%, muayyan mavzuni izlovchilar 52% deb berilgan. Har raqamga tegishli harakatni ayting. Bir odam bir necha ishni bajarishi mumkin.", 6, "diagramma bilan tanishing"),
    ("Qisqa matn", "“Muloqot imkoniyati bizga berilgan ne’matlardan biri, chunki...” fikrini davom ettiring. Bir qulaylik va bir qiyinchilikni “ammo” bilan bog‘lang.", 9, "Muloqot imkoniyati"),
    ("Yozishmani tuzating", "“Kitob zakas qmoqchiydim”ni adabiy yozing.", ["Zakas o‘rniga buyurtma so‘zini tanlang.","Fe’lni to‘liq yozing."], "Kitobga buyurtma bermoqchi edim.", 6, "Qaysi kitoblarga buyurtma"),
    [
        ("Muntazam kuzatuvchilar ulushi qancha?", ["87%","66%","52%"], "Darslik diagrammasida birinchi ko‘rsatkich 87%.", 6, "diagramma bilan tanishing"),
        ("52% nimani bildiradi?", ["Mavzuga doir yangilik izlovchilarni","Do‘stlar xabarini ochuvchilarni","Barcha o‘quvchilarni"], "Oxirgi ustun izlashga tegishli.", 6, "diagramma bilan tanishing"),
        ("“Qachon opkelasila”ning adabiy shakli qaysi?", ["Qachon olib kelasizlar?","Qachon opkelasila.","Qachon obkelasizla!"], "Fe’l to‘liq yozildi va savol belgisi qo‘yildi.", 6, "Qaysi kitoblarga buyurtma"),
        ("“Raxmat”ni tahrirlang.", "rahmat", "H harfi yoziladi.", 6, "Qaysi kitoblarga buyurtma"),
        ("Sababni kiritadigan so‘zni toping.", ["chunki","hamda","yoki"], "Chunki fikr sababini ochadi.", 9, "Muloqot imkoniyati"),
    ])

practice(
    "Bugungi qahramon haqida esse",
    ("Fazilat va amal", "Qahramonni faqat maqtash bilan cheklanmay, bir ishini tasvirlang. Bu ish kimga qanday yordam berganini ayting. Dalildan xulosa chiqaring.", 22, "qanday sifatlari bo‘lishi"),
    ("Esse ustaxonasi", "“Zamonamiz qahramoni kim?” savoliga o‘z javobingizni yozing. Misol qo‘shing. Olinma so‘zlar imlosi va fe’l zamonini tekshirib, qoralamani oqqa ko‘chiring.", 22, "Essening qoralama"),
    ("Og‘zaki taqdimot", "“U fidoyi” fikrini qanday ochasiz?", ["Bir vaziyatni tanlang.","Ish va natijani bog‘lang."], "Ustozim darsdan keyin qolib, qiynalgan bolalarga yordam berdi. Men uning fidoyiligini shunda ko‘rdim.", 22, "taqdimot qilishga"),
    [
        ("Qaysi gap fazilatga dalil?", ["U qo‘shnisiga har kuni ko‘maklashdi.","U yaxshi.","U juda yaxshi."], "Aniq ish tilga olingan.", 22, "qanday sifatlari bo‘lishi"),
        ("Qoralamadan keyin nima qilinadi?", ["Tahrir","Tasodifiy nusxalash","Savolni o‘chirish"], "Xatolar tuzatilib, fikr aniqlashtiriladi.", 22, "Essening qoralama"),
        ("“Fidoyi inson”da sifatni yozing.", "fidoyi", "Insonning xususiyati ifodalangan.", 22, "qanday sifatlari bo‘lishi"),
        ("“Yordam berdi” qaysi zamonda?", ["O‘tgan","Hozirgi","Kelasi"], "Harakat avval bajarilgan.", 22, "Essening qoralama"),
        ("Nutqni yakunlashga qaysi fikr mos?", ["Shu sabab uni qahramon deb bilaman.","Avval mavzuni tanlayman.","Ismini keyin aniqlayman."], "Dalil asosida xulosa aytilgan.", 22, "taqdimot qilishga"),
    ])

practice(
    "Tabiat muammosiga ikki taklif",
    ("Sababdan yechimga", "Muammoni nomlang. Nega yuz berganini va qanday oqibatga olib kelganini ajrating. Har taklif qaysi sababni kamaytirishini tushuntiring.", 34, "muammoning sababi"),
    ("Guruh ishi", "Hayvonlar yashaydigan joylar qisqarishi haqida matn yozing. Ikki taklif bering. Har birining mumkin bo‘lgan natijasini taxmin sifatida yozing.", 34, "yechimning natijasi"),
    ("Takrorni tahrirlash", "“O‘rmon qisqardi. O‘rmonning qisqarishi jonivorlarga ta’sir etdi”ni ixchamlang.", ["Birinchi gapdagi butun fikrni ajrating.","Ikkinchi gapda unga bu bilan ishora qiling."], "O‘rmon qisqardi. Bu jonivorlarga ta’sir etdi.", 26, "o‘rinsiz takrorlarning"),
    [
        ("“Bu jonivorlarga ta’sir etdi”da oldingi vaziyatga qaysi olmosh ishora qilgan?", "bu", "Bu oldingi gap mazmunini ko‘rsatadi.", 26, "o‘rinsiz takrorlarning"),
        ("“Nega?” so‘rog‘i nimani aniqlaydi?", ["Sababni","Natijani","Sarlavhani"], "Sabab hodisani tushuntiradi.", 34, "muammoning sababi"),
        ("“Jonivorlar boshpanasiz qoldi” nima bo‘lishi mumkin?", ["Oqibat","Taklif","Murojaat"], "Yashash joyi qisqarishi natijasi aytilgan.", 34, "muammoning sababi"),
        ("Darslikda kamida nechta taklif so‘ralgan? Raqam yozing.", "2", "Guruh ikki yoki undan ko‘p yechim beradi.", 34, "yechimning natijasi"),
        ("Qaysi jumla taxminni bildiradi?", ["Boshpanalar ko‘payishi mumkin.","Biz yozdik.","Jadvalni oching."], "Mumkin ehtimolni ifodalaydi.", 34, "yechimning natijasi"),
    ])

practice(
    "“Mening yo‘lchi yulduzim” ijodiy matni",
    ("Obraz yarating", "Yo‘lchi yulduz ko‘chma ma’noda sizga yo‘l ko‘rsatadigan inson yoki maqsad bo‘lishi mumkin. Kimni tanlaganingizni bitta voqea bilan asoslang.", 42, "Mening yo‘lchi yulduzim"),
    ("Uch qismli matn", "Kirishda ustozingizni taniting. Asosiy qismda maslahatini va natijani yozing. Xulosada olgan sabog‘ingizni ayting. Bir atoqli ot, bir belgilash olmoshi va uyushiq bo‘laklar ishlating.", 42, "uyushiq bo‘laklar"),
    ("Jumlani boyiting", "“Malika opa bizga yordam berdi”ni kengaytiring.", ["Kimga yordam berganini aniqlashtiring.","Ikki harakatni sanang."], "Malika opa har birimizni tingladi va qo‘lladi.", 42, "atoqli otlar (kishilar"),
    [
        ("Ustozga nisbatan “yo‘lchi yulduz” nimani bildiradi?", ["Yo‘l ko‘rsatuvchi insonni","Osmon jismini","Manzilni"], "Ustoz maslahat bilan yo‘naltiradi.", 42, "Mening yo‘lchi yulduzim"),
        ("Atoqli otni tanlang.", ["Malika","ustoz","yulduz"], "Malika kishi ismi.", 42, "atoqli otlar (kishilar"),
        ("“Tingladi va qo‘lladi”da qaysi bo‘laklar uyushgan?", ["Kesimlar","Egalar","Undalmalar"], "Bir egaga tegishli ikki harakat aytilgan.", 42, "uyushiq bo‘laklar"),
        ("“Har birimiz” qaysi olmosh turiga kiradi?", ["Belgilash","So‘roq","Bo‘lishsizlik"], "Guruhdagi har bir kishi ajratilgan.", 42, "uyushiq bo‘laklar"),
        ("Asosiy qismga nima mos?", ["Ustoz ko‘maklashgan voqea","Faqat sarlavha","Faqat imzo"], "Voqea tanlov sababini ochadi.", 42, "Mening yo‘lchi yulduzim"),
    ])

practice(
    "Yo‘riqnoma va eslatmani farqlash",
    ("Vazifa va shakl", "Yo‘riqnomada amallar tartib bilan tushuntiriladi. Eslatma muhim fikrni qisqa eslatadi. Darslikdagi limon haqidagi matnda maishiy foydalanishga oid vazifani ajrating.", 52, "eslatma sifatida"),
    ("Tahlil kartasi", "Yo‘riqnomadan son qatnashgan gapni ko‘chiring. Sanoq va tartibni ajrating. Oila a’zolaridan limonning ro‘zg‘ordagi o‘rni haqida so‘rab, javobini bir gapli eslatmaga aylantiring.", 51, "miqdor yoki tartibni"),
    ("Sifatlarni guruhlash", "Katta-kichik va katta-katta qanday farqlanadi?", ["Birinchida ikki qarama-qarshi belgi bor.","Ikkinchisida bir so‘z takrorlangan."], "Katta-kichik juft, katta-katta takroriy sifat.", 51, "Juft sifatlar Takroriy"),
    [
        ("“Uchta limon”dagi son nimani bildiradi?", ["Miqdor","Tartib","Belgi"], "Nechta degan savol beriladi.", 51, "miqdor yoki tartibni"),
        ("“Ikkinchi band”dagi tartib sonni yozing.", "ikkinchi", "Nechanchi degan savolga javob.", 51, "miqdor yoki tartibni"),
        ("Juft sifatni tanlang.", ["katta-kichik","katta-katta","achchiq-achchiq"], "Ikki xil asos qatnashgan.", 51, "Juft sifatlar Takroriy"),
        ("“Ta’msiz”da sifat yasovchi qo‘shimcha qaysi?", ["-siz","-lar","-ni"], "Ta’m yo‘qligi ifodalangan.", 51, "Juft sifatlar Takroriy"),
        ("Qisqa qayd uchun qaysi shakl mos?", ["Eslatma","Roman","To‘liq suhbat bayoni"], "Eslatma asosiy fikrni saqlaydi.", 52, "eslatma sifatida"),
    ])

sys.exit(finish())
