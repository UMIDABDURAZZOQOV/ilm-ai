"""10-sinf, 1-qism. Boylik va muvaffaqiyat haqidagi fikrlar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 16, "Boylik va muvaffaqiyat haqidagi fikrlar",
      "grade10/g10-ch16-boylik-fikr.json", first=50)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Asl boylik va inson munosabati",
    ("Asosiy ma’lumot", "Hikoya g‘oyasini anglash uchun qahramon qarorini o‘zgartirgan yoki uning xarakterini ochgan faktni toping. Joy va vaqt tafsilotlari yordamchi bo‘lishi mumkin.", 133, "asosiy va yordamchi"),
    ("Asl boylik haqida yozing", "Karvon haqidagi ikki xabarni ikki ustunga yozing. Hoji Ahror Valiyning javoblarini qiyoslang. Siz uchun asl boylik nima ekanini bir dalil bilan tushuntiring.", 131, "Siz boylik deganda"),
    ("Bir xil javob", "Zarar va foyda xabarining qaysi jihati muhim?", ["Xabarlar zidligini aniqlang.","Ustozning munosabatini solishtiring."], "Xabarlar farqli, ammo ustozning ichki xotirjamligi o‘zgarmaydi.", 133, "qalbimga qa- radim"),
    [
        ("Avval qanday xabar keladi?", ["zarar","foyda","bayram"], "Avval karvon zarar ko‘rgani aytiladi.", 133, "asosiy va yordamchi"),
        ("Zararning zidini yozing.", "foyda", "Ikkinchi xabar foyda haqida.", 133, "qalbimga qa- radim"),
        ("Ustozning qaysi jihati ochiladi?", ["xotirjamlik","maqtanchoqlik","shoshqaloqlik"], "Ikki xabarga munosabati bir xil.", 133, "qalbimga qa- radim"),
        ("Jadvalda nimalar qiyoslanadi?", ["xabar va javob","harf va tovush","ikki sana"], "Voqea va munosabat ajratiladi.", 133, "asosiy va yordamchi"),
        ("Mustaqil hukmga nima qo‘shiladi?", ["dalil","takror","tasodifiy ism"], "Qarash asoslanadi.", 131, "Siz boylik deganda")
    ])

practice(
    "Qashshoqlik haqidagi matnning maqsadi",
    ("Muallif maqsadi", "Savollar, sabablar ro‘yxati va o‘quvchiga murojaat matnning nima uchun yozilganini ko‘rsatadi. Muallif sanagan sabablarni uning qarashi sifatida bayon qiling.", 137, "Muallif nazarda tutgan"),
    ("Savolni o‘zgartiring", "Yo‘qsillik haqidagi matndan bitta sabab va bitta tavsiyani ajrating. Birini xabar, ikkinchisini savol ko‘rinishida qayta yozing.", 135, "Yo‘qsillikni nima keltirib"),
    ("O‘quvchiga yuzlanish", "«Xaridlar zarurat yuzasidan amalga oshirilganmi?» savoli nimaga undaydi?", ["Savol kimga qaratilganini belgilang.","Kutilayotgan fikrlash jarayonini ayting."], "O‘quvchi o‘z tanlovini qayta ko‘rib chiqadi.", 135, "xaridlar zarurat yuzasidan"),
    [
        ("Qashshoqlikka yaqin so‘zni yozing. U y bilan boshlanadi.", "yo‘qsillik", "Matnda ikki birlik ma’nodosh.", 135, "Yo‘qsillikni nima keltirib"),
        ("«Zarurat»ga mos izoh qaysi?", ["ehtiyoj","tasodif","beparvolik"], "Zarur narsa kerak bo‘ladi.", 135, "xaridlar zarurat yuzasidan"),
        ("Savolda qaysi yuklama bor?", ["-mi","-ku","-da"], "Amalga oshirilganmi so‘roq shakli.", 135, "xaridlar zarurat yuzasidan"),
        ("Maqsadni topishda nimaga qaraladi?", ["butun matnga","faqat raqamga","faqat ismga"], "Qismlar umumiy g‘oyani ochadi.", 137, "Muallif nazarda tutgan"),
        ("«Muallif fikricha» nimani ko‘rsatadi?", ["fikr manbasini","joyni","sonni"], "Da’vo egasi ko‘rsatilgan.", 135, "Yo‘qsillikni nima keltirib")
    ])

practice(
    "Boylar kecha va bugun. Qiyosiy nutq",
    ("Bir xil mezon", "Ikki davrni qiyoslaganda har bir ustunda bir xil yo‘nalishlarni tekshiring. Jadvaldagi bo‘sh katak taxminni haqiqat sifatida yozishga asos bo‘lmaydi.", 139, "Jadid bobolarimiz qanday"),
    ("Nutq mashqi", "Jadidlar va bugungi homiylar haqida ta’lim va madaniyat bo‘yicha jadval tuzing. Faqat bilgan misolingizni yozing. O‘zingiz qaysi ishni tanlashingizni ayting.", 140, "mustaqil nutq tuzish"),
    ("Mezon tanlash", "Kutubxona qurish bilan qaysi hozirgi ishni qiyoslash mumkin?", ["Foydalanuvchini aniqlang.","Xuddi shu ehtiyojni qondiradigan faoliyatni tanlang."], "Masalan, maktabga kitob hadya etish ham kitobxonlikka xizmat qiladi.", 139, "Kutubxonalar qurishdi"),
    [
        ("Jadidlar qaysi muassasani qurgan?", ["kutubxona","aeroport","stadion"], "Jadvalda kutubxona berilgan.", 139, "Kutubxonalar qurishdi"),
        ("«Kecha va bugun» nimani qiyoslaydi?", ["davrlarni","ranglarni","sonlarni"], "O‘tmish va hozirgi zamon.", 139, "Jadid bobolarimiz qanday"),
        ("Ma’lumot yetishmasa nima qilasiz?", ["tekshiraman","to‘qib yozaman","inkor qilaman"], "Tekshirilgan dalil zarur.", 139, "Jadid bobolarimiz qanday"),
        ("Teatr qaysi yo‘nalishga mos?", ["madaniyat","transport","sport"], "Teatr san’at bilan bog‘liq.", 139, "Kutubxonalar qurishdi"),
        ("Mustaqil nutqda shaxsiy qarashni qaysi birlik bildiradi?", ["menimcha","kecha","to‘rtta"], "Fikr egasi ko‘rsatiladi.", 140, "mustaqil nutq tuzish")
    ])

practice(
    "Murojaatdagi maslahat va shaxsiy baho",
    ("Bahoni aniqlang", "Maslahat va «eng muhimi» kabi birliklar so‘zlovchi nimani qadrlashini ko‘rsatadi. Ularni tekshiriladigan voqeadan ajrating.", 145, "subyektiv munosabat ifodalangan"),
    ("Kirish yozing", "«Boy bo‘lsam!» mavzusini savol bilan boshlang. Keyin asosiy niyatingizni bildiring. Murojaat matni bo‘yicha beshta mazmuniy savol tuzing.", 145, "kirish qismini shakllantiring"),
    ("Maslahatni bayon qilish", "Xatodan qo‘rqmaslik haqidagi gapni xolis yetkazing.", ["Maslahat kimga qaratilganini toping.","Muallifga nisbat bering."], "Jek Ma yoshlarga xato qilishdan qo‘rqmaslikni tavsiya qiladi.", 142, "yoshlarga yo‘llagan murojaatidan"),
    [
        ("Murojaat kimlarga qaratilgan?", ["yoshlarga","hakamlarga","sayyohlarga"], "Parchada yoshlar ko‘rsatilgan.", 142, "yoshlarga yo‘llagan murojaatidan"),
        ("«Eng muhimi» nimani ko‘rsatadi?", ["baho","payt","joy"], "Muhimlikka munosabat bor.", 145, "subyektiv munosabat ifodalangan"),
        ("Kirish vazifasi qaysi?", ["mavzuga olib kirish","barcha misolni tugatish","manbani yashirish"], "O‘quvchi mavzuga tayyorlanadi.", 145, "kirish qismini shakllantiring"),
        ("Maslahatga mos fe’l qaysi?", ["tavsiya qiladi","o‘lchaydi","sanaydi"], "Maslahat tavsiya tarzida beriladi.", 142, "yoshlarga yo‘llagan murojaatidan"),
        ("Nechta savol tuziladi? Raqam yozing.", "5", "Topshiriqda beshta savol bor.", 145, "kirish qismini shakllantiring")
    ])

practice(
    "Poygada muvaffaqiyat va halollik",
    ("Fakt va xulosa", "Qahramon o‘ylagan narsa bilan haqiqatni tekshiring. «Deb o‘yladi» iborasini tashlab yuborish matn ma’nosini o‘zgartirishi mumkin.", 147, "marra chizig‘ini kesib"),
    ("Asosiy qism", "Sport voqeasi haqida avval bir savol yozing. Keyin muvaffaqiyatga o‘z ta’rifingizni berib, uni voqea bilan asoslang. Tinish belgilarini tekshiring.", 146, "Sizningcha, muvaffaqiyat"),
    ("Yanglish fikr", "«Atlet marradan o‘tdi» gapini voqeaga moslang.", ["Hali masofa qolganini eslang.","Taxminni sportchiga nisbat bering."], "Atlet marradan o‘tdim deb o‘yladi.", 147, "o‘n metrcha qolganda"),
    [
        ("Qancha masofa qolgan edi?", ["o‘n metrcha","yuz metrcha","bir qadam"], "Matnda taxminiy masofa berilgan.", 147, "o‘n metrcha qolganda"),
        ("Xatoga nima sabab bo‘lgan?", ["yanglish xulosa","yomg‘ir","poyga tugashi"], "Atlet o‘zini marradan o‘tdim deb o‘ylagan.", 147, "marra chizig‘ini kesib"),
        ("«Muvaffaqiyat nima»dan keyin qaysi belgi qo‘yiladi?", "so‘roq", "Ta’rif so‘ralmoqda.", 146, "Sizningcha, muvaffaqiyat"),
        ("Qahramon fikrini ko‘rsatadigan birlik qaysi?", ["deb o‘yladi","yugurdi","to‘xtadi"], "Ichki qarash ifodalangan.", 147, "marra chizig‘ini kesib"),
        ("«O‘n metrcha»da taxminni nima bildiradi?", ["-cha","-ni","-lar"], "Masofa taxminiy.", 147, "o‘n metrcha qolganda")
    ])

sys.exit(finish())
