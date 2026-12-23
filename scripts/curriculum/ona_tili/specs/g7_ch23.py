"""7-sinf, 1-qism. Grafik, nutq va hikoya ustaxonasi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 23, "Grafik, nutq va hikoya ustaxonasi",
      "grade7/g7-ch23-grafik-nutq-hikoya.json", first=52)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Kuzatuvdan ilmiy-ommabop izohga",
    ("Kuzatuv va izoh", "Kuzatuvda nima bo‘lganini ayting. Izohda buning sababini tushuntiring. “Deformatsiya” atamasini buyum shakli o‘zgarishi orqali tushuntirish mumkin.", 111, "fizika faniga xos"),
    ("Besh gapli qayd", "Matnlardagi hodisalar haqida beshta qoida yozing. Bir gapda uyushiq bo‘laklar, boshqasida izoh ishlating. Tog‘ safari tasviridagi buyum tanlovini dalillab yozing.", 111, "5 ta qoida yozing"),
    ("Tanlovga asos", "Nima uchun kundalik hodisani misolga olish qulay?", ["O‘quvchi biladigan buyumni tanlang.","Hodisani kuzatiladigan belgi bilan tushuntiring."], "Rezina cho‘zilganda shakli o‘zgaradi. Shu misol deformatsiyani tushuntiradi.", 112, "O‘z tanlovingizni"),
    [
        ("Ilmiy atamani toping.", ["Deformatsiya","Taassurot","Quvonch"], "Atama shakl o‘zgarishini anglatadi.", 111, "fizika faniga xos"),
        ("Uyushiq otlar orasida qaysi yozuv mos?", ["Qog‘oz, rezina va mato","Qog‘oz rezina va mato","Qog‘oz rezina, va mato"], "Dastlabki ikki ot vergul bilan ajratilgan.", 111, "5 ta qoida yozing"),
        ("Sababni qaysi birlik bilan izohlaysiz?", ["chunki","yoki","ammo"], "Chunki asosni kiritadi.", 112, "O‘z tanlovingizni"),
        ("Kuzatuv jumlasini toping.", ["Rezina cho‘zildi.","Ajab!","Qani edi!"], "Hodisa aytilgan.", 111, "fizika faniga xos"),
        ("“Deformatsiya – shakl o‘zgarishi”da qanday belgi qo‘llangan?", ["Tire","Vergul","Qavs"], "Ot bilan ifodalangan ega va kesim ajratilgan.", 111, "5 ta qoida yozing"),
    ])

practice(
    "Orzudagi avtomobil va grafik sharhi",
    ("Chiziqni o‘qing", "Darslik grafigida 2020-yildan 2021-yilgacha Tesla chizig‘i 20 dan 5 ga, TOK 35 dan 30 ga tushadi, Megavatt 45 dan 50 ga chiqadi. Ikki davrni bir chiziq bo‘yicha taqqoslang.", 122, "savdosida kompaniyalarning"),
    ("Og‘zaki sharh", "Tanlagan mavzuyingizda davr va qiymatlari aniq grafik tuzing. Uni tushuntiring, sherigingiz savollari asosida tuzating. “Kelajakdagi avtomobilim” matnida nom, xususiyat va sababni yozing.", 122, "Grafikni og‘zaki"),
    ("Tavsifni asoslang", "“Avtomobilimning nomi Nihol” gapini kengaytiring.", ["Bir belgi tanlang.","Nega shu nomni berganingizni izohlang."], "Avtomobilim kichik va yashil. Rangi yosh daraxtni eslatgani uchun uni Nihol deb atadim.", 116, "avtomobilning xususiyatlari"),
    [
        ("Qaysi chiziq 45 dan 50 ga ko‘tarilgan?", ["Megavatt","TOK","Tesla"], "Qiymat besh birlikka ortgan.", 122, "savdosida kompaniyalarning"),
        ("Tesla chizig‘i 2021-yilda qaysi qiymatda? Raqam yozing.", "5", "Chiziqning oxirgi qiymati 5.", 122, "savdosida kompaniyalarning"),
        ("TOK chizig‘ida qanday o‘zgarish bo‘lgan?", ["Pasayish","O‘sish","O‘zgarish yo‘q"], "35 dan 30 ga tushgan.", 122, "savdosida kompaniyalarning"),
        ("“Nega aynan shu avtomobil?” savoli nimani talab qiladi?", ["Sababni","Faqat nomni","Faqat rangni"], "Tanlovni asoslash kerak.", 116, "avtomobilning xususiyatlari"),
        ("Grafik sharhida nimani birga aytish zarur?", ["Davr va qiymatni","Daftar va qalamni","Faqat ranglarni"], "Raqam qaysi vaqtga tegishli ekani bilinadi.", 122, "Grafikni og‘zaki"),
    ])

practice(
    "Bozorda kimni ko‘rdik?",
    ("Tushum belgisi", "Aniq shaxs nomiga tushum qo‘shimchasi qo‘shiladi. “Salimani ko‘rdik”da -ni zarur. “Handalak ko‘rdik”da noaniq meva nazarda tutilsa, -ni tushishi mumkin.", 123, "Bozorda Salima... ko‘rdik"),
    ("Kichik matn", "“Karim maktabga otlandi” sarlavhasida uch gap yozing. Bir gapda uch o‘quv qurolini sanang. Vergullar va kelishik shakllarini tekshiring.", 123, "Vergul uyushiq bo‘laklar"),
    ("Olmoshni turlash", "“Biz u... ko‘rishga bordik”ni tugating.", ["Kimni degan savol bering.","U olmoshiga -ni qo‘shing."], "Biz uni ko‘rishga bordik.", 123, "Bozorda Salima... ko‘rdik"),
    [
        ("“Bozorda ... ko‘rdik”ka Salima ismini moslab yozing.", "Salimani", "Aniq shaxsga -ni qo‘shiladi.", 123, "Bozorda Salima... ko‘rdik"),
        ("Tushum belgisiz kelgan gapni toping.", ["Kitob o‘qidim.","Kitobni o‘qidim.","Uni o‘qidim."], "Birinchi gapda ot -ni olmagan.", 123, "Bozorda Salima... ko‘rdik"),
        ("Sanashni to‘g‘ri yozing.", ["Ruchka, daftar va kitob","Ruchka daftar va kitob","Ruchka daftar, va kitob"], "Bog‘lovchisiz kelgan ikki ot vergul bilan ajratiladi.", 123, "Vergul uyushiq bo‘laklar"),
        ("“Lison ut-tayr” nomida tayr nimani anglatadi?", "qush", "Darslik nomni “Qush tili” deb izohlaydi.", 124, "qush” ma‘nosini anglatgan"),
        ("“Akmalning kitobi”da -ning qaysi kelishik?", ["Qaratqich","Tushum","Chiqish"], "Kitob kimga qarashli ekanini bildiradi.", 123, "Bozorda Salima... ko‘rdik"),
    ])

practice(
    "Hasan hikoyasini ovozli ijro qilish",
    ("Ifodali o‘qish", "Qahramon gapirgan joyda ovoz va ohangni vaziyatga moslang. Gap urg‘usi tinglovchiga muhim bo‘lgan bo‘lakka tushadi.", 130, "audiomatn tayyorlang"),
    ("Rollarga bo‘ling", "Hasan haqidagi matndan muallif va qahramonlar so‘zlarini ajrating. Bir marta rollarni o‘zingiz ijro eting. So‘ng sherigingiz bilan o‘qib, bittadan yutuq va tavsiya yozing.", 130, "kamchilik va yutuqlarni"),
    ("Urg‘u tanlash", "“Hasan she’r aytdi” gapida kim aytganini ta’kidlang.", ["Kim degan savol bering.","Javobdagi ismni kuchliroq ayting."], "Urg‘u Hasan so‘ziga tushadi.", 130, "Bosh harflar imlosiga"),
    [
        ("“Mening oyim”da egalik qo‘shimchasi qaysi?", ["-m","-ning","-lar"], "Oyi so‘ziga birinchi shaxs -m qo‘shilgan.", 130, "Bosh harflar imlosiga"),
        ("“Hasan nima aytdi?” javobida qaysi so‘z ta’kidlanadi?", "she’r", "Nima so‘rog‘i aytilgan narsani so‘raydi.", 130, "audiomatn tayyorlang"),
        ("Kishi ismi qanday yoziladi?", ["Bosh harf bilan","Kichik harf bilan","Chiziqcha bilan"], "Ism atoqli ot.", 130, "Bosh harflar imlosiga"),
        ("Qaysi tavsiya tekshirilishi mumkin?", ["Savoldan so‘ng pauza qiling.","Yaxshi o‘qing.","Qiziqroq bo‘lsin."], "Pauza aniq eshitiladi.", 130, "kamchilik va yutuqlarni"),
        ("Rol almashganini ovozda nima bildiradi?", ["Ohangning o‘zgarishi","Sahifa soni","Matn rangi"], "Tinglovchi personajni ohangdan farqlaydi.", 130, "audiomatn tayyorlang"),
    ])

practice(
    "Besh bosqichda kichik hikoya",
    ("Hikoya qurilishi", "Kirishda qahramon va joy tanishtiriladi. Muammo harakatga turtki beradi. Voqealar rivoji eng ta’sirli nuqta bo‘lgan kulminatsiyaga olib keladi. Yechim voqeani yakunlaydi.", 141, "Muammoning tug‘ilishi"),
    ("Muallif bo‘ling", "“Mening o‘g‘rigina bolam”dan undalma toping. So‘ng boshqa qahramon va muammo tanlab, besh bandli reja yozing. Hikoyangizni sherigingizga o‘qib berib, qoralamani tuzating.", 141, "hikoyaning rejasi va"),
    ("Yo‘qolgan daftar", "Qahramon tanlov oldidan daftarini topolmay qoldi. Yechim tuzing.", ["Izlash jarayonini ayting.","Muammo qanday hal bo‘lganini ko‘rsating."], "Qo‘ng‘iroq chalinganda Malika daftarni olib kirdi. U kutubxonada qolgan ekan.", 141, "voqealarning yakuni"),
    [
        ("Voqeaga nima turtki beradi?", ["Muammo","Yakun","Muallif imzosi"], "Muammo qahramonni harakatga undaydi.", 141, "Muammoning tug‘ilishi"),
        ("Eng ta’sirli nuqta nima deyiladi?", "kulminatsiya", "Voqea shu yerda cho‘qqiga chiqadi.", 141, "voqealarning yakuni"),
        ("“Malika, daftarimni ko‘rdingmi?”dagi undalmani yozing.", "Malika", "Gap Malikaga qaratilgan.", 141, "undalmalar ishtirok etgan"),
        ("Qoralamadan avval nima tuziladi?", ["Reja","Imzo","Taqriz"], "Reja voqealarni tartiblaydi.", 141, "hikoyaning rejasi va"),
        ("Yechimga mos gap qaysi?", ["Daftar topildi.","Daftar yo‘qoldi.","Kim oldi ekan?"], "Muammo bartaraf bo‘lgan.", 141, "voqealarning yakuni"),
    ])

practice(
    "Muzey so‘rovnomasini taqdim etish",
    ("Savollar farqi", "“Qaysi muzeyni bilasiz?” tanish nomni, “Qaysi muzeyga borgansiz?” shaxsiy tashrifni so‘raydi. Natijalarni alohida sanang.", 150, "qaysi muzeylarni bilasiz"),
    ("Taqdimot", "Sinfdoshlaringizdan ikki savolga javob oling. Avval maqsadni, keyin har savolning natijasini, oxirida farqni ayting. Xiva haqida yana bir savol tuzing.", 150, "Natijalarni yozib"),
    ("Ko‘rsatma", "“Suratga olish taqiqlanadi!”ni tashrifchiga bevosita ayting.", ["Amalni toping.","Fe’lni bo‘lishsiz buyruq shakliga o‘tkazing."], "Suratga olmang!", 145, "Suratga olish taqiqlanadi"),
    [
        ("Muzeyni bilish nimani isbotlamaydi?", ["Unga borganlikni","Nomini eshitganlikni","Muzeydan xabardorlikni"], "Bilish va tashrif ikki tushunchadir.", 150, "qaysi muzeylarni bilasiz"),
        ("Taqdimot avvalida nima aytiladi?", ["So‘rov maqsadi","Yakuniy rahmat","Xayrlashuv"], "Maqsad natijalarni tushunishga yordam beradi.", 150, "Natijalarni yozib"),
        ("“Olmang” qaysi shaklda?", ["Bo‘lishsiz buyruq","Darak","So‘roq"], "Taqiq bildirilgan.", 145, "Suratga olish taqiqlanadi"),
        ("“Muzeyga” qaysi kelishikda?", ["Jo‘nalish","Chiqish","Tushum"], "-ga jo‘nalishni bildiradi.", 150, "qaysi muzeylarni bilasiz"),
        ("8 o‘quvchi muzeyni biladi, 3 nafari borgan. Qaysi xulosa to‘g‘ri?", ["Bilganlar ko‘proq.","Hamma borgan.","Hech kim bilmaydi."], "Sakkiz uchdan katta.", 150, "Natijalarni yozib"),
    ])

sys.exit(finish())
