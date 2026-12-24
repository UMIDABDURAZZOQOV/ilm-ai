"""7-sinf, 1-qism. Maktub, tabdil va muallif nutqi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 24, "Maktub, tabdil va muallif nutqi",
      "grade7/g7-ch24-maktub-tabdil.json", first=58)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Yo‘l taassurotlari haqida maktub",
    ("So‘roq va hayajon", "Javob kutgan odatiy savol so‘roq belgisi bilan tugaydi. Savolda kuchli hayrat ham ifodalansa, so‘roq va undov belgilari ketma-ket kelishi mumkin.", 159, "so‘roq va undov"),
    ("Do‘stga maktub", "Tasavvurdagi poyezd safarini tasvirlang. Yo‘l, tabiat va kutilmagan hodisani uch qismga ajrating. Maktubni qayta o‘qib, do‘stingizga bir savol qo‘shing.", 160, "Yo‘lning tabiati"),
    ("Manzarani jonlantirish", "“Yo‘l chiroyli edi”ni aniqroq yozing.", ["Derazadan ko‘rinadigan ikki belgini tanlang.","Harakatni tasvirlang."], "Deraza ortida yashil adirlar almashar, pastda kumushrang soy yaltirardi.", 160, "Yozgan xatingizni"),
    [
        ("Oddiy savolda qanday belgi kerak?", ["So‘roq belgisi","Vergul","Qavs"], "Javob kutiladi.", 159, "so‘roq va undov"),
        ("Hayrat aralash savolga mos yakunni tanlang.", ["Nahot yetib keldik?!","Nahot yetib keldik,","Nahot yetib keldik:"], "Savol va hayajon qo‘shilgan.", 159, "so‘roq va undov"),
        ("Yo‘l manzarasiga qaysi birikma mos?", ["Yashil adirlar","Xat yakuni","Imzo satri"], "Adirlar yo‘l bo‘yida ko‘rinishi mumkin.", 160, "Yo‘lning tabiati"),
        ("Maktubni tahrirlash nimadan boshlanadi?", ["Qayta o‘qishdan","Yuborishdan","Ismni almashtirishdan"], "Xatolarni topish uchun qayta o‘qiladi.", 160, "Yozgan xatingizni"),
        ("“Derazadan soy ko‘rindi”da egani yozing.", "soy", "Nima ko‘rindi degan savolga javob.", 160, "Yo‘lning tabiati"),
    ])

practice(
    "Operator xabari va eslatma",
    ("Tire qaysi ma’noda?", "Toshkent – Andijon yozuvida tire yo‘nalishni, ikki jamoa nomi orasida esa raqiblikni bildiradi. Darslik namunasida ikki tomonda bo‘sh joy bor.", 160, "Toshkentdan Andijongacha"),
    ("Eslatma", "Yo‘lovchilar uchun “Har bir” va “hamma” bilan ikkita eslatma yozing. Operator kabi aniq o‘qing. Juftingiz manzil va vaqtni anglaganini tekshiring.", 161, "Har kim, har qancha"),
    ("Og‘zaki xabar", "“Diqqat! Toshkent – Andijon poyezdi haqida xabar beramiz”ni qanday o‘qiysiz?", ["Murojaatdan so‘ng pauza qiling.","Yo‘nalish nomlarini aniq ayting."], "Diqqat so‘zi ajratib, manzillar shoshilmay o‘qiladi.", 160, "operatorlarga xos ohang"),
    [
        ("Toshkent – Andijon orasidagi tire nimani bildiradi?", ["Yo‘nalishni","Raqiblikni","Sanani"], "Bir shahardan boshqasiga yo‘l anglashiladi.", 160, "Toshkentdan Andijongacha"),
        ("Qaysi shakl to‘g‘ri?", ["har bir","harbir","har-bir"], "Har so‘zi ajratib yoziladi.", 161, "Har kim, har qancha"),
        ("“Hamma tinglasin”dagi olmosh qaysi?", "hamma", "Barcha tinglovchi nazarda tutilgan.", 161, "Har kim, har qancha"),
        ("Operator nutqiga qaysi belgi mos?", ["Aniqlik","Noaniq talaffuz","Shoshilish"], "Xabar tinglovchilarga tushunarli bo‘lishi kerak.", 160, "operatorlarga xos ohang"),
        ("Darslikdagi qaysi juftlikda yaqin ma’nolar farqlanadi?", ["Yonilg‘i va yoqilg‘i","Kitob va kitob","Olma va daraxt"], "Matn yaqin ikki atamaning ma’no chegarasini ajratadi.", 162, "ma‘no qirralari"),
    ])

practice(
    "Eski so‘zlar lug‘ati va tabdil",
    ("Tabdil usuli", "Eski matnni hozirgi tilga moslaganda avval notanish so‘zlarni izohlang. Shaxs, joy, miqdor va voqeani saqlang. “Yovuq” so‘zini “yaqin” deb berish mumkin.", 168, "Notanish so‘zlarning izohini"),
    ("Ikki xil bayon", "Samarqand haqidagi parchadan uch so‘zga lug‘at tuzing. Abdulla Qodiriy haqidagi matnlardan bir voqeani tanlang. Uni hujjat uslubida, keyin obrazli tarzda yozing.", 168, "ikki xil uslubdagi"),
    ("Eski shaklni yangilash", "“To‘rt oshyonliq” birikmasining tabdilini yozing.", ["To‘rt soni saqlanadi.","Oshyonliq o‘rniga qavatli keladi."], "To‘rt qavatli.", 168, "to‘rt oshyonliq"),
    [
        ("“Yovuq”ning ma’nosi nima?", "yaqin", "Masofa yaqinligi ifodalangan.", 168, "Notanish so‘zlarning izohini"),
        ("“Bisyor” so‘ziga mos muqobil qaysi?", ["Juda","Ozgina","Kecha"], "Bisyor ko‘plik yoki kuchaytirish ma’nosini bildiradi.", 168, "to‘rt oshyonliq"),
        ("“To‘rt oshyonliq”da nechta qavat bor? Raqam yozing.", "4", "Miqdor o‘zgarmaydi.", 168, "to‘rt oshyonliq"),
        ("Tarjimayi holning qaysi uslubida sana va dalil ustuvor?", ["Rasmiy","Badiiy","So‘zlashuv"], "Hujjatda aniqlik zarur.", 168, "ikki xil uslubdagi"),
        ("Tabdilda nimani saqlash shart?", ["Asl mazmunni","Har bir eski shaklni","Matn rangini"], "Ifoda yangilanadi, xabar saqlanadi.", 168, "Notanish so‘zlarning izohini"),
    ])

practice(
    "Festival nutqi va tinglovchi taassuroti",
    ("Voqea tartibi", "Ochilish haqidagi bayonda avval joy va qatnashchilar, keyin chiqishlar, yakunda taassurot beriladi. “So‘ng” va “shundan keyin” ketma-ketlikni bildiradi.", 175, "matn qismlari aralash"),
    ("Sahna sharhi", "Registondagi orkestr tasvirini o‘qing. O‘zingiz qatnashgan bayram haqida joy, vaqt, chiqishlar va shaxsiy bahodan iborat nutq tayyorlang.", 175, "Registon maydonini"),
    ("Kuzatuv va his", "“Kuy tezlashdi. Men zavqlandim.” Farqni tushuntiring.", ["Birinchi gap ohangdagi o‘zgarish haqida.","Ikkinchi gap tinglovchiga tegishli."], "Birinchi gap kuzatuv, ikkinchisi taassurot.", 175, "Ohanglarning dam"),
    [
        ("Parchada orkestr qaysi maydonda edi?", ["Registon","Mustaqillik","Amir Temur"], "Registon maydoni tilga olingan.", 175, "Registon maydonini"),
        ("“Dam sokinlashib, dam tezlashib” nimani ko‘rsatadi?", ["Ohang almashishini","Manzilni","Kun sanasini"], "Ikki holat navbatlashgan.", 175, "Ohanglarning dam"),
        ("Vaqt ketma-ketligini qaysi birlik bildiradi?", ["Shundan keyin","Negaki","Ammo"], "Navbatdagi voqea boshlanadi.", 175, "matn qismlari aralash"),
        ("Qaysi jumla shaxsiy taassurot?", ["Kuyni yana eshitgim keldi.","Orkestr joy oldi.","Marosim boshlandi."], "Muallif istagini bildirgan.", 175, "Ohanglarning dam"),
        ("Maydon nomi qanday yoziladi?", ["Registon maydoni","registon maydoni","Registonmaydoni"], "Atoqli qism bosh harf bilan yoziladi.", 175, "Registon maydonini"),
    ])

practice(
    "Ko‘chirma gap va marosim essesi",
    ("Gap qolipi", "Ko‘chirma gap muallif so‘zidan oldin yoki keyin keladi. Gapni o‘zgartirganda so‘zlovchi, shaxs va mazmun mosligini saqlang.", 178, "ikki xil shaklda"),
    ("Yozma ish", "Rasmiy va badiiy tarjimayi hol xususiyatlarini qiyoslang. Bir marosimga 120–180 so‘zli tavsif yozing. Sinfdoshingiz bergan savollar asosida tahrirlang.", 178, "biror marosimga tavsif"),
    ("Tugallanmagan gap", "“Men sizga aytmoqchi edim...”da fikr nega ochiq qoldi?", ["So‘zlovchi nimani aytishini bildirmadi.","Gap yakunidagi belgini aniqlang."], "Ko‘pnuqta fikr uzilganini bildiradi.", 178, "Ko‘pnuqtaning ishlatilishiga"),
    [
        ("“Emma ... kelayotganini aytdi”ni uning tilidan boshlang.", ["Men ...","U ...","Bizlar ..."], "Emma o‘z nomidan gapiradi.", 178, "ikki xil shaklda"),
        ("“Keldim”, dedi Emma. Muallif gapini toping.", ["dedi Emma","Keldim","Men"], "So‘z egasini ko‘rsatadi.", 178, "ikki xil shaklda"),
        ("Tugallanmagan fikrga mos belgi qaysi?", ["Ko‘pnuqta","Vergul","Qavs"], "Gap uzilgan.", 178, "Ko‘pnuqtaning ishlatilishiga"),
        ("Qaysi hajm talabga mos?", ["150 so‘z","90 so‘z","210 so‘z"], "150 belgilangan oraliqda.", 178, "biror marosimga tavsif"),
        ("Tahrir uchun qaysi savol foydali?", ["Marosim qayerda o‘tganini qo‘shasizmi?","Daftaringiz necha gramm?","Ruchka uzunmi?"], "Joy voqeani aniqlashtiradi.", 178, "biror marosimga tavsif"),
    ])

practice(
    "Majlis tavsifi va tanlov e’loni",
    ("Ixcham tavsif", "Bino nomini birinchi gapda ayting. Keyingi gapda ma’no aniq bo‘lsa, uni olmosh bilan almashtiring. Majlis tasvirida ishtirokchilar va qilgan ishlarini ajrating.", 182, "matn ixchamlashganini"),
    ("E’lon ustaxonasi", "“Konstitutsiyamiz bilimdoni” uchun nom, maqsad, vaqt, joy, shartlar va tashkilotchini jadvalga yozing. So‘ng e’lon tuzing. Murakkab ro‘yxat bandlarini nuqtali vergul bilan ajrating.", 188, "Tanlov yoki tadbir nomi"),
    ("Bandlarni ajrating", "Birinchi bosqichda matn o‘qish va savol tuzish, ikkinchisida javob berish talab etiladi. Shartlarni yozing.", ["Har bosqichni alohida nomlang.","Ichki vergul bor bandlarni aniq ajrating."], "Birinchi bosqichda matnni o‘qing, savol tuzing; ikkinchi bosqichda savolga javob bering.", 188, "nuqtali verguldan"),
    [
        ("E’londagi “qayerda?” nimani so‘raydi?", ["Joyni","Vaqtni","Shartni"], "Tadbir manzili kerak.", 188, "Tanlov yoki tadbir nomi"),
        ("Ichida vergul bor yoyiq bandlarni qaysi belgi ajratadi?", ["Nuqtali vergul","Qavs","Tutuq belgisi"], "Bandlar orasidagi chegara aniq ko‘rinadi.", 188, "nuqtali verguldan"),
        ("“Bino keng. Bino yorug‘”da ikkinchi bino o‘rniga nima mos?", ["u","kim","men"], "U oldingi otga ishora qiladi.", 182, "matn ixchamlashganini"),
        ("“Tanlovga chorlaymiz!” nima vazifada?", ["Taklif","Hisobot","Imzo"], "O‘quvchi ishtirokka undalgan.", 188, "Tanlov yoki tadbir nomi"),
        ("E’lonni kim tayyorlaganini qaysi band ko‘rsatadi?", ["Tashkilotchi","Manzil","Sana"], "Mas’ul tomon nomlanadi.", 188, "Tanlov yoki tadbir nomi"),
    ])

practice(
    "Asar egasini ko‘rsatish va plagiatni tushuntirish",
    ("Vaziyat bayoni", "Avval asar turi, muallifi va nomini ayting. Keyin qanday holat yuz berganini izohlang. Birov yozgan matnni o‘ziniki deb ko‘rsatish plagiat deyiladi.", 194, "asar qanday yo‘nalishda"),
    ("Tahrir", "O‘quvchi begona hikoyani o‘z nomidan taqdim etgan vaziyat haqida yozing. Inson, odam, kishi, shaxs va kimsa so‘zlaridan vaziyatga mosini tanlang. Bahoni dalildan ajrating.", 199, "nozik ma‘no farqlari"),
    ("Asarni atash", "“Oqbo‘yin”ni muallifi va turi bilan taniting.", ["Matndan ijodkor nomini toping.","Asar janrini qo‘shing."], "Normurod Norqobilovning “Oqbo‘yin” qissasi.", 194, "Oqbo‘yin” qissasi"),
    [
        ("“Oqbo‘yin”ning janri qaysi?", ["Qissa","Maqola","Doston"], "Darslikda qissa deb berilgan.", 194, "Oqbo‘yin” qissasi"),
        ("Vaziyat bayonida avval nimalar aniqlanadi?", ["Asar va muallif","Havo va vaqt","Faqat harflar soni"], "Asar kimniki ekani aniqlanadi.", 194, "asar qanday yo‘nalishda"),
        ("Begona matnni o‘ziniki deb ko‘rsatish nima?", "plagiat", "Bu ko‘chirmachilikdir.", 194, "asar qanday yo‘nalishda"),
        ("Qaysi ma’nodosh salbiy bo‘yoq olishi mumkin?", ["Kimsa","Kitob","Asar"], "Kimsa ayrim vaziyatlarda salbiy munosabat bildiradi.", 199, "nozik ma‘no farqlari"),
        ("Ma’nodosh tanlashda nimaga qaraymiz?", ["Kontekstga","Harf uzunligiga","Qator raqamiga"], "Ma’no nozikligi gapda bilinadi.", 199, "nozik ma‘no farqlari"),
    ])

sys.exit(finish())
