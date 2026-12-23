"""8-sinf, 1-qism. Gap tahlili va vaqt haqida insho."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 11, "Gap tahlili va vaqt haqida insho",
      "grade8/g8-ch11-gap-va-vaqt.json", first=37)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Hilm haqidagi suhbat gaplari",
    ("Ikki mezon", "Avval gapning so‘rash, xabar berish, buyurish yoki istak bildirish maqsadini aniqlang. So‘ng shakllangan kesimlar asosida sodda yoki qo‘shma ekanini tekshiring.", 47, "Hilmning belgilari qanday bo‘ladi"),
    ("Hilm haqida", "Hilmni muloyimlik deb izohlang. Bir sodda so‘roq gap tuzing. Javobda ikki egali qo‘shma darak gap ishlating.", 47, "muloyimliksiz kamol topolmaydi"),
    ("Savol tahlili", "«Hilmning belgilari qanday bo‘ladi?» gapini ikki jihatdan tavsiflang.", ["Savolga javob kutilmoqda.","Qanday bo‘ladi bitta kesim vazifasida."], "Bu sodda so‘roq gap.", 47, "Hilmning belgilari qanday bo‘ladi"),
    [
        ("«Hilm nima?» qanday maqsadda aytilgan?", ["so‘rash","xabar","buyurish"], "Ta’rif so‘ralmoqda.", 47, "Hilmning belgilari qanday bo‘ladi"),
        ("Hilmning matndagi ma’nodoshi nima?", "muloyimlik", "Xulq yumshoqligi nazarda tutilgan.", 47, "muloyimliksiz kamol topolmaydi"),
        ("«Sen muloyim bo‘l» maqsadiga ko‘ra qanday gap?", ["buyruq","darak","so‘roq"], "Undash bor.", 47, "muloyimliksiz kamol topolmaydi"),
        ("«Men so‘radim, u javob berdi» tuzilishiga ko‘ra qanday?", ["qo‘shma","sodda","atov"], "Ikki asos bor.", 47, "Hilmning belgilari qanday bo‘ladi"),
        ("«Hilm foydali»da nechta kesim bor? Raqam yozing.", "1", "Foydali yagona kesimdir.", 47, "Hilmning belgilari qanday bo‘ladi"),
    ])

practice(
    "Vaqtni qadrlash haqida insho",
    ("Epigraf va dalil", "Epigraf butun inshoning yo‘nalishini anglatadi. Dalil esa muayyan fikrni asoslaydi. Maqolga mos hayotiy voqeani sharhlang.", 48, "Maqol va hikmatlarni o‘qing"),
    ("Vaqt va natija", "«Qolgan ishga qor yog‘ar» mavzusida reja tuzing. Kechiktirilgan vazifa oqibatini tasvirlang. Yakunda keyingi safar nimani o‘zgartirishingizni yozing.", 48, "Qolgan ishga qor yog‘ar"),
    ("Maqolni ochish", "«Kech boshlagan kechikar»ga dalil keltiring.", ["Bajarilishi kerak bo‘lgan ishni ayting.","Kechikish oqibatini ko‘rsating."], "Kitobni oxirgi kuni o‘qiy boshladim. Muhokamagacha tugata olmadim.", 49, "Kech boshlagan kechikar"),
    [
        ("Maqol nimadan ogohlantiradi?", ["ishni ortga surishdan","qor yog‘ishidan","kitob o‘qishdan"], "Ko‘chma ma’no muhim.", 48, "Qolgan ishga qor yog‘ar"),
        ("Insho boshidagi mos hikmat qanday ataladi?", "epigraf", "U asosiy fikrga ishora qiladi.", 48, "Maqol va hikmatlarni o‘qing"),
        ("Kechikish sababini toping.", ["Kech boshladim","Tugata olmadim","Muhokama o‘tdi"], "Kech boshlash oqibatni tug‘dirdi.", 49, "Kech boshlagan kechikar"),
        ("Qaysi reja izchil?", ["Vazifa, kechikish, saboq","Saboq, ob-havo, sana","Ism, rang, vaqt"], "Muammo va natija bog‘langan.", 48, "Qolgan ishga qor yog‘ar"),
        ("Mos yakun qaysi?", ["Ishni vaqtida boshlayman","Kitob muqovasi qalin","Qor oq"], "Bu voqeadan chiqarilgan amaliy saboq.", 49, "Kech boshlagan kechikar"),
    ])

practice(
    "Inshodagi uch xil xato",
    ("Xato turi", "So‘zning yozilishidagi xato imloviy, tinish belgisidagi xato ishoraviy, so‘zning o‘rinsiz tanlanishi uslubiy xatodir.", 49, "Xatolaringizni quyidagi turlarga ajrating"),
    ("Qayta yozish", "Inshodan xato yozilgan so‘zni topib, imlo lug‘atidan tekshiring. Keyin g‘aliz gapni mazmunini saqlagan holda qayta yozing.", 49, "imlo lug‘atidan yana bir marta tekshiring"),
    ("So‘z tanlash", "«Men vaqtni tejashni amalga oshirdim»ni ixchamlang.", ["Asosiy harakatni toping.","Ortiqcha birikmani fe’l bilan almashtiring."], "Men vaqtni tejadim.", 49, "uslubiy g‘aliz fikrlarni"),
    [
        ("«Vaqt» so‘zining oxirgi harfini tushirib yozish qanday xato?", ["imloviy","ishoraviy","uslubiy"], "Harf tushib qolgan.", 49, "Xatolaringizni quyidagi turlarga ajrating"),
        ("Savol oxiridagi nuqta qanday xato?", ["ishoraviy","imloviy","uslubiy"], "So‘roq belgisi talab qilinadi.", 49, "Xatolaringizni quyidagi turlarga ajrating"),
        ("«Vaqit»ni to‘g‘ri yozing.", "vaqt", "Q va t orasiga unli qo‘shilmaydi.", 49, "imlo lug‘atidan yana bir marta tekshiring"),
        ("«Vaqtdan unumli foydalandim»ga teng ixcham ifodani tanlang.", ["Vaqtni unumli ishlatdim","Vaqt o‘tdi","Vaqtni unutdim"], "Maqsadli foydalanish mazmuni saqlandi.", 49, "uslubiy g‘aliz fikrlarni"),
        ("Yozilishni qaysi lug‘atdan tekshirasiz?", ["imlo","ma’nodoshlar","tarjima"], "Imlo lug‘ati me’yoriy shaklni beradi.", 49, "imlo lug‘atidan yana bir marta tekshiring"),
    ])

sys.exit(finish())
