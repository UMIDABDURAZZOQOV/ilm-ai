"""5-sinf, 2-qism. Kitobxonlar taqdimoti va yil yakuni."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 17, "Kitobxonlar taqdimoti va yil yakuni",
      "grade5/g5p2-ch17-kitobxonlar-taqdimoti.json", first=78)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Taqdimot mashqi va tanlov xabari",
    ("Xabar tarkibi", "Xabarda voqea nomi, vaqti, joyi, ishtirokchilari va natijasi aniq beriladi. Sarlavhada asosiy yangilikni ayting.", 156, "Matnga sarlavha qo‘ying"),
    ("Sakkizinchi va to‘qqizinchi qadam", "Asar ma’lumotlarini jamlang, qahramonga maktubni tahrirlang. Sharh qismlarini guruhda bo‘ling. Har kim o‘z nutqini mashq qilsin, so‘ng birga taqdim qilib ko‘ring.", 154, "qismni kim taqdimot"),
    ("Dalilni tanlash", "“Zakovatli kitobxon” xabaridan joy va ishtirokchilarni toping.", ["Maktab raqamiga qarang.","Jamoalar qaysi sinflardan tuzilganini aniqlang."], "Toshkentdagi 227-maktabda 9–11-sinf jamoalari bellashgan.", 155, "Zakovatli kitobxon"),
    [
        ("Xabarda qaysi yo‘nalish tilga olingan?", ["Asarlar tahlili","Tez yugurish","Musiqa ijrosi"], "Jamoalar asarlarni tahlil qilgan.", 155, "Zakovatli kitobxon"),
        ("“Kitob va daftar”da va nimani bog‘laydi?", ["Ikki so‘zni","Ikki matnni","Ikki bo‘g‘inni"], "Ikkita ot bog‘langan.", 154, "qismni kim taqdimot"),
        ("Maktubni tahrirlashda nima qilinadi?", ["Xatolar tuzatiladi.","Qahramon ismi doim o‘chiriladi.","Barcha gaplar takrorlanadi."], "Tahrir mazmun va yozuvni yaxshilaydi.", 154, "qismni kim taqdimot"),
        ("“Maktabda tanlov o‘tdi”da vaqtni qaysi so‘roq bilan aniqlaysiz?", ["Qachon?","Kimga?","Qanday?"], "Tadbir sanasi zarur.", 156, "Matnga sarlavha qo‘ying"),
        ("Taqdimotda takrorni kamaytirish uchun nima qilasiz?", ["Qismlarni oldindan taqsimlaymiz.","Hamma bir matnni o‘qiydi.","Faqat nomni aytamiz."], "Har bir ishtirokchi o‘z bo‘limiga tayyorlanadi.", 154, "qismni kim taqdimot"),
    ])

practice(
    "“Zukko kitobxon” taqdimoti va gazeta uchun xabar",
    ("Tadbir xabari", "Loyiha nomi va maqsadidan boshlang. Qachon, qayerda va kimlar qatnashganini ayting. Rahbar, tanlangan kitoblar, har jamoaning o‘ziga xos ishi va xulosani kiriting.", 157, "xabar matni sarlavhasi"),
    ("O‘ninchi bosqich", "Asarni jadval yordamida qisqa taniting. Mutolaa sharhini taqdim eting, chizgan lavhalaringizni ko‘rsating. Sinf tadbiri haqida mahalliy gazeta uchun xabar yozing.", 157, "ijodiy ishingizni taqdim"),
    ("Korrektor kabi o‘qing", "“Kitbo tanishtirildi” gapidagi xatoni toping.", ["Birinchi so‘z harflarining tartibiga qarang.","Oxirgi ikki harfni almashtiring."], "Kitob tanishtirildi.", 157, "Korrektor so‘zi"),
    [
        ("Taqdimot boshida nima beriladi?", ["Asar haqida qisqa ma’lumot","Faqat xayrlashuv","Boshqa sinf jadvali"], "Tinglovchi avval asarni bilishi kerak.", 157, "ijodiy ishingizni taqdim"),
        ("Kirishda qaysi ma’lumot zarur?", ["Loyiha nomi va maqsadi","Qog‘oz qalinligi","Partalar soni"], "Kirish tadbirni tanishtiradi.", 157, "xabar matni sarlavhasi"),
        ("Guruhning o‘ziga xos ishini qaysi gap ko‘rsatadi?", ["Jamoa voqeani sahnalashtirdi.","Hamma qatnashdi.","Tadbir bo‘ldi."], "Sahnalashtirish aniq ijodiy ish.", 157, "xabar matni sarlavhasi"),
        ("Nashr matnidagi xatolarni kim tekshiradi?", "korrektor", "She’rda harf va imloni tekshirish tasvirlangan.", 157, "Korrektor so‘zi"),
        ("Lavha chizmasini ko‘rsatganda qanday izoh mos?", ["Qaysi voqea tasvirlangani","Faqat qalam narxi","Sinf xonasi o‘lchami"], "Chizma asar bilan bog‘lanadi.", 157, "ijodiy ishingizni taqdim"),
    ])

practice(
    "Sinfdosh xabarini tahrir qilish",
    ("Tahrir tartibi", "Avval sarlavha mazmunga mosligini, so‘ng kirish, voqea tafsilotlari va xulosani tekshiring. Keyin imlo va tinish belgilariga qayting.", 158, "xabar matni sarlavhasi"),
    ("O‘zaro tahlil", "Xabarlarni almashtiring. Yetishmagan sana, joy yoki natijani belgilang. Izohlarni olgach, faqat aniqlangan ma’lumot bilan matningizni qayta yozing.", 158, "matn ustida ishlang"),
    ("Ikki tuzatish", "“Sinfimiz kitop taqdim etdi” gapini tekshiring.", ["Kitob so‘zida b yozing.","Darak gap oxiriga nuqta qo‘ying."], "Sinfimiz kitob taqdim etdi.", 158, "imloviy, ishoraviy va mazmuniy"),
    [
        ("Kitobxonlik tadbiriga qaysi sarlavha mos?", ["Sinfimizda kitoblar taqdimoti","Sport maydonida","Ob-havo xabari"], "Tadbir mazmuni sarlavhada aks etgan.", 158, "xabar matni sarlavhasi"),
        ("“Kitop” qanday xato?", ["Imloviy","Mazmuniy","Hisoblashga oid"], "So‘zning yozilishi buzilgan.", 158, "imloviy, ishoraviy va mazmuniy"),
        ("Darak gapdagi nuqta tushib qolsa, qanday xato yuz beradi?", ["Ishoraviy","Lug‘aviy","Hisobga oid"], "Nuqta tinish belgisidir.", 158, "imloviy, ishoraviy va mazmuniy"),
        ("Ikki jamoa qatnashib, xabarda uchta deyilsa, nima buziladi?", ["Mazmun aniqligi","Harf shakli","Gap ohangi"], "Son haqiqiy ma’lumotga mos kelmaydi.", 158, "xabar matni sarlavhasi"),
        ("Sinfdosh fikrini olgach nima qilasiz?", ["Xabarni tuzatib qayta yozaman.","Fikrni o‘qimayman.","Sarlavhani olib tashlayman."], "Tahlil matnni yaxshilash uchun kerak.", 158, "matn ustida ishlang"),
    ])

practice(
    "Yil yakuni. Bir xabarda besh ko‘nikma",
    ("Yakuniy tahlil", "“Oyimlar ikki qiziqarli kitob tanladilar. Men kitoblarni o‘qidim.” Birinchi gapda hurmat, miqdor va belgini, ikkinchisida so‘zlovchini toping.", 158, "Yil davomida o‘tilganlarni"),
    ("Ijodiy takrorlash", "Sevimli kitobingiz haqida uch gapli xabar tuzing. Son, sifat va kishilik olmoshi ishlating. Sinfdoshingiz bilan matnni almashtirib, imlo va gap oxirlarini tekshiring.", 158, "sinfdoshingiz yozgan matn"),
    ("Gap maqsadini o‘zgartiring", "“Sen ikki kitob o‘qiding”ni savolga aylantiring.", ["Kesimga -mi qo‘shing.","Oxiriga so‘roq belgisini qo‘ying."], "Sen ikki kitob o‘qidingmi?", 158, "Har bir undov, savol"),
    [
        ("Bitta ona nazarda tutilgan “oyimlar”da -lar nimani bildiradi?", ["Hurmatni","Taxminni","Turli navni"], "So‘zlovchi onasini e’zozlagan.", 158, "Yil davomida o‘tilganlarni"),
        ("“Ikki qiziqarli kitob”dagi miqdor sonni yozing.", "ikki", "Nechta kitob degan savol beriladi.", 158, "Yil davomida o‘tilganlarni"),
        ("“Ikki qiziqarli kitob”dagi sifatni yozing.", "qiziqarli", "Qanday kitob degan so‘roqqa javob.", 158, "Yil davomida o‘tilganlarni"),
        ("“Men kitoblarni o‘qidim”dagi kishilik olmoshini yozing.", "men", "So‘zlovchini bildiradi.", 158, "Yil davomida o‘tilganlarni"),
        ("“Nechta kitob o‘qiding” oxiriga nima qo‘yiladi?", ["So‘roq belgisi","Vergul","Nuqta"], "Javob talab qilinmoqda.", 158, "Har bir undov, savol"),
    ])

sys.exit(finish())
