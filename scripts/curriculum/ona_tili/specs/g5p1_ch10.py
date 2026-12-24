"""5-sinf, 1-qism. Lug‘atni bezash, tahrirlash va taqdim etish."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 10, "Lug‘atni bezash, tahrirlash va taqdim etish",
      "grade5/g5p1-ch10-lugat-va-sarlavha.json", first=47)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "G‘oyadan sarlavhagacha. Lug‘at muqovasi",
    ("Mavzuni qisqartiring", "Uzun mavzudan asosiy tushunchani ajrating. Oddiy sarlavhani satr o‘rtasiga bosh harf bilan yozing. Oxirida nuqta kerak emas. So‘roq shakli esa so‘roq belgisini saqlaydi.", 66, "Sarlavhadan keyin nuqta qo‘yilmaydi"),
    ("Lug‘at loyihasi. 3-bosqich", "Muqovaga lug‘at nomini joylang. Bezagi mavzuni tushunishga yordam bersin. Sahifalarda so‘z va uning izohini farqlash uchun yagona usul tanlang. Sherigingizdan bir so‘zni topib ko‘rsatishini so‘rang.", 65, "muqovasi va sahifalarini"),
    ("Taklifni tartiblang", "Sovuqda o‘simliklarni asrash haqidagi g‘oyangizni qanday taqdim etasiz?", ["Avval qanday muammoni hal qilmoqchi ekanimni aytaman.","Keyin taklifim uchun nimalar kerakligini va ish tartibini tushuntiraman."], "Rejam uch qismli. Muammo, kerakli vositalar, ish bosqichlari.", 65, "G‘oyangizni amalga oshirish tartibi"),
    [
        ("«Til o‘rgatuvchi robot ixtiro qilmoqchiman» mavzusini qisqartiring.", ["Til o‘rgatuvchi robot","Til","Ixtiro qilmoqchiman"], "Robot va uning vazifasi saqlangan.", 66, "Til o‘rgatuvchi robot"),
        ("Oddiy sarlavhaning oxiriga nuqta qo‘yiladimi?", ["Yo‘q, qo‘yilmaydi.","Ha, doim qo‘yiladi.","Faqat bir so‘zli nomlarga qo‘yiladi."], "Sarlavha xabar shaklida bo‘lsa, oxirida nuqta kerak emas.", 66, "Sarlavhadan keyin nuqta qo‘yilmaydi"),
        ("Taomlar lug‘ati muqovasiga qaysi nom mos?", ["Milliy taomlar lug‘ati","Yangi texnologiyalar","Qarindoshlarimiz"], "Nom ichidagi so‘zlar mavzusini bildiradi.", 65, "muqovasi va sahifalarini"),
        ("Nega bosh so‘zlar bir xil usulda ajratiladi?", ["Kerakli so‘zni tez topish uchun","Izohni yashirish uchun","Sahifani bo‘sh qoldirish uchun"], "Bir xil ko‘rinish o‘quvchiga yo‘l ko‘rsatadi.", 65, "muqovasi va sahifalarini"),
        ("Taklifdagi «Avval, keyin, oxirida» birliklari nimani ko‘rsatadi?", ["Ish tartibini","Muammoning nomini","Matn muallifini"], "Bu so‘zlar amallar ketma-ketligini bildiradi.", 65, "G‘oyangizni amalga oshirish tartibi"),
    ])

practice(
    "Bir mavzuga turli sarlavhalar. Lug‘atni to‘ldiramiz",
    ("O‘quvchini hisobga oling", "Ensiklopediya sarlavhasida mavzuni aniq ayting. Jurnalda o‘xshatish bilan qiziqish uyg‘otishingiz mumkin. Ikkala sarlavha ham matn mazmuniga mos bo‘lsin.", 69, "Bolalar ensiklopediyasi Gazeta"),
    ("Lug‘at loyihasi. 4-bosqich", "Mavzuga mos so‘zlarni yig‘ing. Takrorlarini olib tashlang. Avval birinchi, zarur bo‘lsa keyingi harflariga qarab alifbo tartibiga keltiring. Har biriga qisqa izoh yozing. Taqdimot uchun nom, maqsad va namunalarni ajrating.", 67, "alifbo tartibida, izohlari bilan"),
    ("Quyosh tizimi", "Bir mavzuni bolalar ensiklopediyasi va jurnal uchun nomlang.", ["Ensiklopediyada qaysi jismlar haqida gap ketishini bildiraman.","Jurnalda sayyoralarni bir oila a’zolariga qiyoslayman."], "Ensiklopediya uchun «Quyosh tizimidagi sayyoralar», jurnal uchun «Quyoshning katta oilasi».", 69, "Bolalar ensiklopediyasi Gazeta"),
    [
        ("Alifbo tartibidagi qatorni toping.", ["aka, amma, tog‘a","amma, aka, tog‘a","tog‘a, aka, amma"], "Aka va amma ikkinchi harfi bilan farqlanadi. K harfi m dan oldin keladi.", 67, "alifbo tartibida, izohlari bilan"),
        ("«Amma»ga qaysi izoh mos?", ["Otaning opasi yoki singlisi","Onaning akasi yoki ukasi","Otaning otasi"], "Izoh qarindoshlik aloqasini aniq ko‘rsatadi.", 67, "alifbo tartibida, izohlari bilan"),
        ("«Vaqtni tejay desangiz…» sarlavhasi nima uchun ko‘p nuqta bilan tugagan?", ["Fikr davomi matnda beriladi.","Savol berilgan.","Muallif xayrlashgan."], "Sarlavha tugallanmagan fikrni bildiradi.", 68, "Vaqtni tejay desangiz"),
        ("Qaysi nom sayyoralar haqidagi ensiklopediya maqolasi mavzusini aniq bildiradi?", ["Quyosh tizimidagi sayyoralar","Sirli do‘stlarimiz","Bir kuni osmonda"], "Quyosh tizimi va sayyoralar bevosita tilga olingan.", 69, "Bolalar ensiklopediyasi Gazeta"),
        ("Taqdimotda lug‘atning vazifasini qaysi jumla tushuntiradi?", ["Lug‘at qarindoshlik nomlarini farqlashga yordam beradi.","Muqovamiz sariq.","Kitobcha kecha tayyor bo‘ldi."], "Vazifa lug‘atdan qanday foyda olishni ko‘rsatadi.", 69, "lug‘atingizni taqdim etishga tayyorlaning"),
    ])

practice(
    "Lug‘at taqdimoti. Besh daqiqada nima aytamiz?",
    ("5-bosqich. Taqdimot", "Lug‘atingiz nomini ayting, undan kim foydalanishini tushuntiring. Ikki so‘z va ularning izohini o‘qib bering. Taqdimotni mashq qilib, besh daqiqadan oshirmang.", 70, "Taqdimotingiz 5 daqiqadan oshmasin"),
    ("Tinglovchining vazifasi", "So‘zlar tanlangan mavzuga mosmi? Izohlarni topish osonmi? So‘zlar to‘g‘ri yozilganmi? Taqdimotchi adabiy tilga rioya qildimi? Har bir mezon uchun misol qayd eting.", 70, "Lug‘at kitobining shakli, dizayni"),
    ("Taklifni aniqlashtiring", "«Lug‘atingizni yaxshilang» degan fikrni foydali taklifga aylantiring.", ["Nima yaxshi chiqqanini aytaman.","Qaysi so‘z yetishmayotganini va uni qayerga qo‘shishni ko‘rsataman."], "Izohlar qisqa va tushunarli. Amma so‘zidan oldin amaki so‘zini ham kiriting. Uni otaning akasi yoki ukasi deb izohlang.", 70, "lug‘atni boyitish bo‘yicha"),
    [
        ("Taqdimot qancha vaqtdan oshmasligi kerak?", ["Besh daqiqadan","O‘n daqiqadan","Bir soatdan"], "Chegara besh daqiqa.", 70, "Taqdimotingiz 5 daqiqadan oshmasin"),
        ("Sahifadagi harflar juda mayda bo‘lsa, qaysi jihatni tuzatish kerak?", ["Dizaynni","So‘z turkumini","Mavzuni"], "Harflar kattaligi matnni o‘qishga ta’sir qiladi.", 70, "Lug‘at kitobining shakli, dizayni"),
        ("«Kompyuter» so‘zining yozilishini tekshirish qaysi mezonga kiradi?", ["Imlo","Muqova rangi","Vaqt"], "Imlo so‘zni to‘g‘ri yozishga tegishli.", 70, "Tanlangan so‘zlarning imlosi"),
        ("Uy buyumlari lug‘atini boyitishga qaysi taklif mos?", ["Choynak so‘ziga izoh qo‘shing.","Uchta shahar nomini kiriting.","Barcha izohlarni o‘chiring."], "Choynak uy buyumi bo‘lib, lug‘at mavzusiga mos keladi.", 70, "lug‘atni boyitish bo‘yicha"),
        ("«Taom nomlari» lug‘atiga qaysi so‘z mos kelmaydi?", ["parta","palov","manti"], "Parta mebel nomi.", 70, "Lug‘at kitobining shakli, dizayni"),
    ])

sys.exit(finish())
