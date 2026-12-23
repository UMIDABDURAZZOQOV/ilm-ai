"""5-sinf, 2-qism. E’londan shaxsiy xatgacha."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 7, "E’londan shaxsiy xatgacha",
      "grade5/g5p2-ch07-elon-va-xat.json", first=34)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Sayil e’lonini yakunlaymiz",
    ("E’londa aniqlik", "Tadbir nomi, vaqti va joyini ko‘rsating. “Sayil o‘tkaziladi” voqeani xabar qiladi, “Sizni taklif etamiz” esa o‘quvchiga yuzlanadi.", 23, "Navro‘z bayramiga bag‘ishlangan"),
    ("Asosni tekshiring", "Bayroq + im shaklida asos oxiri o‘zgaradi, bayroq + ga shaklida qo‘shimcha o‘zgaradi. “Tuproq” bilan ikkala shaklni tuzing.", 22, "So‘z asosida o‘zgarish"),
    ("Ikki bo‘sh o‘rin", "“18-mart soat 10 da maktab hovlisida sayil ... . Barchani sayilga ... .”", ["Birinchi gapni xabar bilan tugating.","Ikkinchisiga taklif qo‘shing."], "Sayil o‘tkaziladi. Barchani sayilga taklif etamiz.", 23, "Navro‘z bayramiga bag‘ishlangan"),
    [
        ("Bayroq + im shaklini yozing.", "bayrog‘im", "Asosdagi q tovushi g‘ ga almashadi.", 22, "So‘z asosida o‘zgarish"),
        ("“Tarmoqqa”da qaysi qism o‘zgargan?", ["Qo‘shimcha","Asos","Ikkala qism"], "Tarmoq saqlangan, -ga o‘rnida -qa kelgan.", 22, "So‘z asosida o‘zgarish"),
        ("“Barcha o‘quvchilarni sayilga ...”ni tugating.", ["taklif etamiz","o‘tkaziladi","bo‘lib o‘tadi"], "“O‘quvchilarni” so‘zi taklif qilish bilan bog‘lanadi.", 23, "Navro‘z bayramiga bag‘ishlangan"),
        ("“18-mart soat 10 da sayil bo‘ladi”da nima yetishmaydi?", ["Joy","Kun","Soat"], "Qayerga borish aytilmagan.", 23, "Navro‘z bayramiga bag‘ishlangan"),
        ("“Juda”dagi kabi j tovushi qaysi so‘zda bor?", ["javob","garaj","tiraj"], "Javob va juda so‘zlari bir xil qorishiq j bilan boshlanadi.", 23, "ajdar javob garaj"),
    ])

practice(
    "Suyunchi va beshik marosimi",
    ("Xushxabar va suyunchi", "Suyunchi xushxabar keltirgan kishiga beriladigan sovg‘a. Hikoyada bola ukali bo‘lganini aytib, suyunchi so‘raydi.", 24, "Suyunchi nima"),
    ("Beshik yonida", "Gavrapo‘sh beshik ustiga yopiladi, qovuz esa chaqaloq tagiga yoziladi. Shu buyumlarni tilga olib, beshik marosimi haqida suhbat tuzing.", 25, "beshik ustiga yopiladigan mato"),
    ("Og‘zaki shakldan yozuvga", "“Obkeling!”ni adabiy shaklda yozing.", ["Qisqargan ikki fe’lni tiklang.","Murojaat ohangini saqlang."], "Olib keling!", 26, "Ushbu so‘zlarni yozma nutqqa"),
    [
        ("Xushxabar yetkazgan kishiga nima beriladi?", "suyunchi", "Quvonchli xabar uchun berilgan sovg‘a shunday ataladi.", 24, "Suyunchi nima"),
        ("Bolakayning xushxabari nima?", ["Ukasi tug‘ildi.","Sayil boshlandi.","Mehmon keldi."], "Bola onasi o‘g‘il farzand ko‘rganini aytadi.", 26, "Ushbu so‘zlarni yozma nutqqa"),
        ("Beshikning ustiga nima yopiladi?", ["Gavrapo‘sh","Qovuz","Taxmon"], "Gavrapo‘sh beshik yopqichidir.", 25, "beshik ustiga yopiladigan mato"),
        ("Ichiga tariq po‘sti solingan to‘shakcha nima?", "qovuz", "Qovuz chaqaloq tagiga yoziladi.", 25, "beshik ustiga yopiladigan mato"),
        ("“Mani ko‘rsa”ni adabiy shaklga keltiring.", ["Meni ko‘rsa","Menga ko‘rsa","Men ko‘rsa"], "Kimni ko‘rsa degan so‘roqqa “meni” javob beradi.", 26, "Ushbu so‘zlarni yozma nutqqa"),
    ])

practice(
    "Uch savoldan tanishtiruv nutqigacha",
    ("Savoldan rejaga", "Ism, mashg‘ulot va orzu haqida bittadan savol tuzing. Javoblarni kirish, asosiy qism va yakunga joylang.", 29, "Savollar asosida partadoshingiz"),
    ("Qobiliyatni ko‘rsating", "“Sportni yoqtiraman” qiziqishni bildiradi. “Tennis o‘ynay olaman” qobiliyatni ko‘rsatadi. O‘z nutqingizda ikkalasini bog‘lang.", 30, "Sevimli mashg‘ulotingiz"),
    ("Uch fikrni tartiblash", "“Murabbiy bo‘lmoqchiman. Men Oydinman. Tennis o‘ynayman.”", ["Avval ismni ayting.","Hozirgi mashg‘ulotdan kelajak rejasiga o‘ting."], "Men Oydinman. Tennis o‘ynayman. Murabbiy bo‘lmoqchiman.", 30, "rejalaringiz va orzularingiz"),
    [
        ("Suhbatdoshning qiziqishini qaysi savol ochadi?", ["Bo‘sh vaqtingizda nima qilasiz?","Ismingiz nima?","Necha yoshdasiz?"], "Bo‘sh vaqt mashg‘uloti qiziqishga bog‘liq.", 29, "Savollar asosida partadoshingiz"),
        ("Qaysi jumla qobiliyatni bildiradi?", ["Kuy chala olaman.","Kuy yoqadi.","Kuy tingladim."], "“Olaman” bajara bilishni bildiradi.", 30, "Sevimli mashg‘ulotingiz"),
        ("Taqdimot yakuniga nima mos?", ["Kelajakdagi orzu","Salomlashish","Ismni ilk bor aytish"], "Reja haqida gapirib nutqni tugatish mumkin.", 30, "rejalaringiz va orzularingiz"),
        ("“Men Dilshodman” qaysi qismga mos?", ["Kirish","Yakun","Xayrlashuv"], "So‘zlovchi avval o‘zini tanishtiradi.", 29, "Savollar asosida partadoshingiz"),
        ("“Mutolaani sevaman”ni qaysi dalil ochadi?", ["Har hafta hikoya o‘qiyman.","Maktabim yaqin.","Sinfimiz yorug‘."], "Hikoya o‘qish mutolaaga misol.", 30, "Sevimli mashg‘ulotingiz"),
    ])

practice(
    "Nutqqa tavsiya berish va tarjimayi hol tahriri",
    ("Hujjat tili", "Tarjimayi holda aniq ma’lumotlar tartib bilan beriladi. Yaqinlar haqida yozganda “opacham” o‘rniga “opam” kabi betaraf shakl tanlanadi.", 31, "Namunadan foydalanib"),
    ("Besh mezon", "To‘qima qahramon haqida tarjimayi hol yozing. Tartib, oila a’zolarining nomlanishi, uslub, imlo va tinish belgilarini alohida tekshiring.", 32, "Matn qismlari to‘g‘ri"),
    ("Aniq tavsiya", "O‘quvchi so‘zlarni shoshilib aytdi. Unga qanday yordam berasiz?", ["Tushunish qiyin bo‘lgan joyni ayting.","Bajarish mumkin bo‘lgan taklif bering."], "Yutuqlaringizni sanaganda har gapdan keyin ozgina to‘xtang.", 31, "nutq tezligingiz"),
    [
        ("Hujjatga mos birlikni tanlang.", ["onam","ayajonim","oyijonim"], "Onam betaraf shakldir.", 31, "Namunadan foydalanib"),
        ("“Men tanlovda ikkinchi o‘rinni oldim” nimani bildiradi?", ["Yutuqni","Manzilni","Tug‘ilgan joyni"], "Tanlov natijasi erishilgan yutuqdir.", 32, "Matn qismlari to‘g‘ri"),
        ("Juda tez aytilgan nutqqa qaysi tavsiya foydali?", ["Gaplar orasida pauza qiling.","Orzularingizni olib tashlang.","Faqat ismingizni ayting."], "Pauza tinglovchiga fikrni anglashga yordam beradi.", 31, "nutq tezligingiz"),
        ("Gap oxirida nuqta tushsa, qaysi mezon buziladi?", ["Tinish belgisi","So‘z tanlash","Voqealar ketma-ketligi"], "Nuqta gap oxiridagi belgidir.", 32, "Matn qismlari to‘g‘ri"),
        ("Namunada hujjat oxirida nimalar bor?", ["Sana va imzo","Salom va tilak","Ism va tug‘ilgan joy"], "Sana va imzo hujjatni yakunlaydi.", 32, "Matn qismlari to‘g‘ri"),
    ])

practice(
    "Ayron yo‘riqnomasi va bayramdan xat",
    ("Maqsadga mos matn", "Yo‘riqnoma amalni ketma-ket tushuntiradi. Do‘stga xatda voqea joyi va vaqti, qatnashchilar hamda shaxsiy taassurot beriladi.", 34, "do‘stingizga xat yozing"),
    ("Masalliqdan yo‘riqnomaga", "Ikki piyola qatiqni aralashtiring. Ikki piyola ichimlik suvi qo‘shing. Tuz, rayhon va ko‘kat soling. Har qadamdagi fe’lni ajrating.", 33, "ayron tayyorlash uchun"),
    ("Xatga tafsilot qo‘shing", "“Sayil yaxshi o‘tdi”ni aniqroq yozing.", ["Vaqt va joyni ayting.","Sizga yoqqan holatni tasvirlang."], "Kecha maktab hovlisida sayil bo‘ldi. Sinfdoshlarim bilan lapar aytganimiz menga juda yoqdi.", 34, "do‘stingizga xat yozing"),
    [
        ("Ikki piyola qatiqqa namunada qancha suv olinadi?", ["Ikki piyola","Bir qoshiq","To‘rt piyola"], "Qatiq va suv teng miqdorda.", 33, "ayron tayyorlash uchun"),
        ("Yo‘riqnomaga mos fe’l qaysi?", ["Aralashtiring","Aralashtirdim","Aralashtirgandim"], "Buyruq shakli bajariladigan ishni ko‘rsatadi.", 33, "ayron tayyorlash uchun"),
        ("Tarjimayi holni qayerdan izlash o‘rinli?", ["Shaxsiy hujjatlar ichidan","Ertaklar to‘plamidan","Taomnomadan"], "U shaxs to‘g‘risidagi hujjatdir.", 33, "Shaxsiy hujjatlar yig‘majildi"),
        ("Qaysi gap shaxsiy taassurot beradi?", ["Lapar menga yoqdi.","Sayil soat o‘nda boshlandi.","Hovliga stullar qo‘yildi."], "“Menga yoqdi” muallif bahosidir.", 34, "do‘stingizga xat yozing"),
        ("“Qishloq”ka -ga qo‘shib yozing.", "qishloqqa", "Q dan keyin -ga qo‘shimchasi -qa shaklini oladi.", 34, "do‘stingizga xat yozing"),
    ])

sys.exit(finish())
