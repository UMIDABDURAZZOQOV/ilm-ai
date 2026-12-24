"""10-sinf, 1-qism. Tabiat va inson."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 18, "Tabiat va inson",
      "grade10/g10-ch18-tabiat-inson.json", first=62)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Ekoolam haqidagi matnni qisqartirish",
    ("Qisqartirish mezoni", "Asosiy hukmni yozib oling. Ko‘p misoldan birini qoldiring yoki ularni umumiy nom bilan almashtiring. Asl matndagi cheklov va inkorni saqlang.", 172, "Matn ustida ishlash"),
    ("Kuzatuv", "Ekoolam tasviridagi keng manzara va kundalik misollarni ajrating. Matnni avval ikki, keyin bir gapga qisqartiring. Ma’no toraymaganini tekshiring.", 170, "Ekoolam faqatgina"),
    ("Umumlashtirish", "«O‘rmon ham, non yuzidagi zamburug‘ ham ekoolamga kiradi»ni ixchamlang.", ["Ikki misolning farqini toping.","Manzara bilan kichik organizmni saqlang."], "Ekoolam katta muhitni ham, mayda organizmlarni ham qamraydi.", 170, "tirik mavjudotlarning"),
    [
        ("Matn faqat o‘rmon haqidami?", ["yo‘q","ha","faqat daraxtlar haqida"], "Boshqa misollar ham bor.", 170, "Ekoolam faqatgina"),
        ("Kundalik misol qaysi?", ["non yuzidagi zamburug‘","sayyora","temiryo‘l"], "Parchada non tilga olingan.", 170, "tirik mavjudotlarning"),
        ("Avval nimani saqlaysiz?", ["asosiy hukmni","barcha takrorni","satr sonini"], "Markaziy fikr qoladi.", 172, "Matn ustida ishlash"),
        ("«Faqat»ni noo‘rin qo‘shish nima qiladi?", ["ma’noni toraytiradi","ohangni saqlaydi","sonni oshiradi"], "Boshqa misollar chetga chiqadi.", 170, "Ekoolam faqatgina"),
        ("Ixchamlashtirish usuli qaysi?", ["umumlashtirish","takrorlash","mavzuni almashtirish"], "Bir nom bir necha misolni jamlaydi.", 172, "Matn ustida ishlash")
    ])

practice(
    "Orol va qayta tiklangan o‘rmon",
    ("She’riy murojaat", "Jonli mavjudotdek murojaat qilingan Orol dardi orqali muallif munosabati ochiladi. Undalma gap oxirida kelsa, undan oldin vergul qo‘yiladi.", 176, "Ketib qolma, Orolim"),
    ("Ikki matnni solishtiring", "Orol fojiasiga bag‘ishlangan parchaga sarlavha tanlang. Salgadolar oilasi haqidagi matndan inson tabiatga ijobiy ta’sir ko‘rsatgan dalil toping. Ikkalasini bitta xulosaga bog‘lang.", 179, "o‘rmonni qayta tiklashi"),
    ("Qarama-qarshi misollar", "«Inson faqat zarar yetkazadi» hukmini tekshiring.", ["Orol haqida bildirilgan xavotirni toping.","O‘rmon tiklanishi misolini qo‘shing."], "Inson tabiatni asrashga ham hissa qo‘sha oladi.", 178, "butun ekotizim qayta"),
    [
        ("«Ketib qolma, Orolim!»da undalmani yozing.", "Orolim", "Shoir Orolga yuzlanadi.", 176, "Ketib qolma, Orolim"),
        ("Undalmadan oldin nima bor?", "vergul", "Undalma oxirda.", 176, "Ketib qolma, Orolim"),
        ("«Xasta» so‘zi qanday kayfiyat beradi?", ["tashvish","quvonch","masxara"], "Orol holatidan xavotir seziladi.", 176, "Ketib qolma, Orolim"),
        ("Ijobiy o‘zgarish qaysi?", ["o‘rmon tiklanishi","ko‘chat qurishi","suv kamayishi"], "Ekotizim qayta tiklangan.", 178, "butun ekotizim qayta"),
        ("Ikki matnning umumiy mavzusi nima?", ["inson va tabiat","sport va vaqt","kino va adabiyot"], "Inson ta’siri qiyoslanadi.", 179, "o‘rmonni qayta tiklashi")
    ])

practice(
    "Qizil kitob haqida tinglovchiga mos izoh",
    ("Ikki tushuncha", "Xavf turlar kamayishi bilan bog‘liq. Umid esa ularni asrash yo‘llari mavjudligini anglatadi. Sarlavha mazmunini ochishda ikkala jihatni ham izohlang.", 181, "Bu xavf va umid kitobidir"),
    ("Vaziyatni almashtiring", "Qizil kitobni avval kichik yoshdagi o‘quvchiga, keyin sinfdagi muhokamada tushuntiring. Ikkinchi bayonda «noyob tur» atamasini ishlating.", 183, "paydo bo‘lish sababini"),
    ("Sodda ta’rif", "«Noyob tur»ni bolaga qanday izohlaysiz?", ["Noyob so‘ziga sodda muqobil toping.","Kitob vazifasini ayting."], "Kitobda kam uchraydigan jonivor va o‘simliklarni qanday asrash haqida yoziladi.", 181, "noyob o‘simlik va hayvon"),
    [
        ("Noyobga yaqin ifoda qaysi?", ["kam uchraydigan","har joyda bor","oddiy"], "Siyrak uchrash anglashiladi.", 181, "noyob o‘simlik va hayvon"),
        ("Xavf sababi nima?", ["turlar kamayishi","kitob qalinligi","sahifa rangi"], "Yo‘qolish ehtimoli bor.", 181, "Bu xavf va umid kitobidir"),
        ("Umidni qaysi ma’lumot uyg‘otadi?", ["asrash tavsiyalari","bet raqami","harf kattaligi"], "Saqlash yo‘li beriladi.", 181, "Bu xavf va umid kitobidir"),
        ("Kitob faqat hayvonlarga bag‘ishlanganmi?", ["yo‘q","ha","faqat qushlarga"], "O‘simliklar ham kiritilgan.", 181, "noyob o‘simlik va hayvon"),
        ("Bayonni kimga moslaysiz?", ["tinglovchiga","muqovaga","sahifaga"], "So‘z tanlovi vaziyatga bog‘liq.", 183, "paydo bo‘lish sababini")
    ])

practice(
    "Greta Tunberg nutqini kengaytirish",
    ("Muallif va sharh", "Matnni kengaytirishda asosiy fikrni saqlang. O‘zingiz keltirgan misolni nutq sohibiga nisbat bermang. Qayta bayonda shaxs shakllarini moslang.", 188, "asosiy mazmunini saqlagan"),
    ("Murojaatni davom ettiring", "Iqlim haqidagi savol kimga qaratilganini ayting. Bir fikrni o‘z so‘zingiz bilan yozing. So‘ng mahallangizdagi tabiat kuzatuvini alohida sharh sifatida qo‘shing.", 185, "mening hikoyam sizni"),
    ("Shaxs almashuvi", "«Men to‘qqizinchi sinfda o‘qiyman»ni qayta bayon qiling.", ["Men o‘rniga ismni keltiring.","Kesimni aytdi fe’liga moslang."], "Greta to‘qqizinchi sinfda o‘qishini aytdi.", 188, "o‘zlashtirma gaplarni"),
    [
        ("«Sizni» kimga ishora qiladi?", ["tinglovchiga","faqat muallifga","joyga"], "Savol auditoriyaga qaratilgan.", 185, "mening hikoyam sizni"),
        ("Kengaytirishda nima saqlanadi?", ["asosiy fikr","harflar soni","gap soni"], "Dalil qo‘shiladi.", 188, "asosiy mazmunini saqlagan"),
        ("«O‘qiyman» o‘rnida misolda qaysi shakl kelgan?", "o‘qishini", "Kesim o‘zlashtirma bayonga moslangan.", 188, "o‘zlashtirma gaplarni"),
        ("O‘z misolingizni qanday berasiz?", ["alohida sharh sifatida","muallif iqtibosi sifatida","manbasiz iqtibosda"], "Muallif ovozi ajratiladi.", 188, "asosiy mazmunini saqlagan"),
        ("«Greta aytdi»dan keyin aynan nutq kelsa, qanday belgi kerak?", "ikki nuqta", "Muallif gapi oldin kelmoqda.", 188, "o‘zlashtirma gaplarni")
    ])

practice(
    "Inson va tabiat haqida mustaqil esse",
    ("Ikki tomon", "Insonning tabiatga ta’siri va tabiatning inson hayotidagi o‘rnini bitta umumiy fikr bilan bog‘lang. Har bir mulohaza aniq misolga tayansin.", 190, "misollar bilan dalillang"),
    ("Mustahkamlash", "200–250 so‘zli esse yozing. Kirishda savol qo‘ying, ikki xatboshida ta’sirning ikki yo‘nalishini oching. Hozirgi sharoitga mos xulosa yozing.", 190, "Esse 200–250 ta so‘zdan"),
    ("Dalil qurish", "Maktab hovlisidagi daraxtni ikki yo‘nalishda izohlang.", ["Inson nima qilganini ayting.","Natija kimga qaytganini ko‘rsating."], "O‘quvchilar daraxt ekib parvarishladi. Endi uning soyasida dam olishadi.", 190, "ijodiy matn tuzing"),
    [
        ("Eng kam hajm qancha? Raqam yozing.", "200", "Quyi chegara 200 so‘z.", 190, "Esse 200–250 ta so‘zdan"),
        ("Eng ko‘p hajm qancha? Raqam yozing.", "250", "Yuqori chegara 250 so‘z.", 190, "Esse 200–250 ta so‘zdan"),
        ("Insonning ta’siri qaysi?", ["ko‘chat ekish","soyada dam olish","quyosh chiqishi"], "Ko‘chatni odam ekadi.", 190, "misollar bilan dalillang"),
        ("Tabiatning inson uchun foydasi qaysi?", ["daraxt soyasi","yangi yo‘l","qog‘ozdagi sana"], "Soya dam olishga yordam beradi.", 190, "misollar bilan dalillang"),
        ("Yakun qanday bo‘lsin?", ["dalildan kelib chiqqan","mavzudan tashqari","tasodifiy"], "Xulosa fikrni jamlaydi.", 190, "ijodiy matn tuzing")
    ])

sys.exit(finish())
