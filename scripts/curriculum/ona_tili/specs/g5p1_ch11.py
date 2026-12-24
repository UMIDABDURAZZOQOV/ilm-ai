"""5-sinf, 1-qism. Tavsiyadan yo‘riqnomaga, matndan taqdimotga."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 11, "Tavsiyadan yo‘riqnomaga, matndan taqdimotga",
      "grade5/g5p1-ch11-tavsiya-matn-taqdimot.json", first=50)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Ota nasihati va maket yasash yo‘riqnomasi",
    ("Tavsiya qanday ifodalanadi?", "«To‘g‘ri bo‘ling» yaxshi fazilatga undaydi. «Maqtanchoq bo‘lmang» nomaqbul ishni qaytaradi. Ikkalasi ham buyruq gap shaklida berilgan nasihat.", 71, "Otaning o‘g‘illariga bergan uch tavsiyasiga"),
    ("Ketma-ket ko‘rsatma", "Matndagi ishni bajaruvchiga bevosita murojaat qiling. «Yasaladi» o‘rniga «yasang» deb yozing. Har bosqichda qaysi material va qaysi shakl kerakligini ko‘rsating.", 72, "buyruq gaplardan foydalaning"),
    ("Yer maketi", "Plastilindan Yer maketini tayyorlash jarayonini uch bosqichga ajrating.", ["Avval qatlamlarni tartibga solaman. Tashqi qobiq, mantiya, yadro.","Yasash jarayonini aniq fe’llar bilan aytaman."], "Avval jigarrang plastilindan Yer po‘stini yasang. Keyin qizil mantiyani joylang. Oxirida sariq dumaloq yadroni o‘rtaga qo‘ying.", 72, "Keyingi bosqichda sariq"),
    [
        ("Ertakdagi ota farzandlariga «To‘g‘ri bo‘ling» deb qanday maqsadda murojaat qiladi?", ["Nasihat qilish uchun","Xabar berish uchun","Javob olish uchun"], "Ota o‘g‘illarini halollikka undaydi.", 70, "Uch og‘a-ini botirlar"),
        ("«Maqtanchoq bo‘lmang» gapidan bo‘lishsiz fe’lni yozing.", "bo‘lmang", "Bo‘l + ma + ng shaklida inkor bor.", 71, "Otaning o‘g‘illariga bergan uch tavsiyasiga"),
        ("«Shakllar birlashtiriladi» gapini buyruq shakliga o‘tkazing.", ["Shakllarni birlashtiring.","Shakllar birlashdi.","Shakllar birlashadimi?"], "Birlashtiring so‘zi bajaruvchiga ko‘rsatma beradi.", 72, "buyruq gaplardan foydalaning"),
        ("«Avval, keyin, oxirida» so‘zlari yo‘riqnomada nimani bildiradi?", ["Amallar ketma-ketligini","Ranglarni","Qatlamlarning sonini"], "Har biri ishning navbatini bildiradi.", 72, "Keyingi bosqichda sariq"),
        ("Qaysi gap iltimosni ifodalaydi?", ["Iltimos, plastilinni uzating.","Plastilin qayerda?","Plastilin sariq."], "Iltimos so‘zi va uzating shakli muloyim murojaat hosil qiladi.", 71, "Otaning o‘g‘illariga bergan uch tavsiyasiga"),
    ])

practice(
    "Aqlli uy haqida kim uchun yozyapmiz?",
    ("O‘quvchiga mos uslub", "Ensiklopediya uchun tushunchani sodda va xolis tushuntiring. Shaxsiy loyihada esa men yoki biz nomidan istak va rejangizni bayon qilishingiz mumkin.", 73, "bolalar ensiklopediyasi uchun"),
    ("Ikki guruhga ajrating", "Bir guruh aqlli uy qanday ishlashini bolalar uchun tushuntirsin. Ikkinchisi o‘zi orzu qilgan uyni tasvirlasin. Yorug‘lik, xona harorati va tejamkorlik haqida har ikki matn uchun mos gap yozing.", 73, "o‘zi qurmoqchi bo‘lgan"),
    ("Bir imkoniyat, ikki bayon", "Chiroqni avtomatik boshqarish haqida ikki xil gap tuzing.", ["Umumiy bayonda qurilmaning vazifasini aytaman.","Shaxsiy bayonda uni qayerda ishlatmoqchi ekanimni aytaman."], "Moslama yorug‘likni avtomatik boshqaradi. Men xonamga shunday chiroq o‘rnatmoqchiman.", 74, "resurslarni tejash imkoniyati"),
    [
        ("«Biz moslama o‘rnatishni rejalashtiryapmiz» gapi qaysi matnga mos?", ["Shaxsiy loyiha bayoniga","Lug‘atdagi ta’rifga","Atamalar ro‘yxatiga"], "Rejalashtiryapmiz so‘zi guruhning niyatini bildiradi.", 74, "maxsus moslama o‘rnatishni rejalashtiryapmiz"),
        ("Ensiklopediya uchun mos jumla qaysi?", ["Aqlli uyda ayrim qurilmalar avtomatik ishlaydi.","Mening uyim hammadan chiroyli bo‘ladi.","Men bu uyni orzu qilaman."], "Umumiy tushuncha shaxsiy bahosiz berilgan.", 73, "bolalar ensiklopediyasi uchun"),
        ("«Tizim energiyani tejaydi» gapida nimani? so‘rog‘iga javobni yozing.", "energiyani", "Nimani tejaydi? Energiyani.", 74, "resurslarni tejash imkoniyati"),
        ("«Men xonamni yoritmoqchiman» gapidan niyatni bildirgan fe’lni yozing.", "yoritmoqchiman", "-moqchi maqsadni bildiradi.", 73, "o‘zi qurmoqchi bo‘lgan"),
        ("«Moslama xonani yoritadi. U energiyani tejaydi» matnida u qaysi otga ishora qiladi?", "moslama", "Ikkala gapda bitta qurilma haqida so‘z bormoqda.", 74, "resurslarni tejash imkoniyati"),
    ])

practice(
    "Aqlli uy matnini yozamiz va tahrir qilamiz",
    ("Sarlavha va asosiy fikr", "Sarlavha matningizning asosiy savoliga mos bo‘lsin. Matnni o‘qib, shu savolga aloqasi yo‘q jumlani toping. Uni almashtiring yoki olib tashlang.", 75, "matnga mos sarlavhani tanlang"),
    ("Loyihani yakunlang", "Orzuingizdagi uyni chizing. Yoniga undan foydalanishning beshta qoidasini yozing. Masalan, «Chiqishda chiroqni o‘chiring». Matnni sherigingizga o‘qib bering. Uning tavsiyasiga ko‘ra bir gapni qayta yozing.", 76, "foydalanishning 5 muhim qoidasini"),
    ("Tanqidni tavsiyaga aylantiring", "«Sarlavhangiz juda umumiy» degan fikrni amaliy ko‘rsatma qiling.", ["Matnning aniq mavzusini topaman. Gap energiya tejash haqida.","Nimani o‘zgartirish kerakligini buyruq shaklida aytaman."], "Sarlavhada uyning energiyani qanday tejashini ko‘rsating.", 76, "Ularni buyruq gap shaklida ifodalang"),
    [
        ("Tejamkor yoritish haqidagi matnga qaysi nom aniq mos?", ["Aqlli chiroq energiyani qanday tejaydi?","Hamma narsa haqida","Mening ta’tilim"], "Savol aynan matn mavzusini qamraydi.", 75, "matnga mos sarlavhani tanlang"),
        ("Sherigingizga tahrir uchun qaysi taklif foydali?", ["Oxirgi fikringizga misol qo‘shing.","Gaplaringiz yoqmadi.","Matn ekan."], "Tavsiya qayerga nima qo‘shishni bildiradi.", 76, "Ularni buyruq gap shaklida ifodalang"),
        ("Foydalanish qoidasi qaysi gapda berilgan?", ["Keraksiz chiroqlarni o‘chiring.","Chiroqlar qancha?","Chiroq yondi."], "O‘chiring bajariladigan ishga undaydi.", 76, "foydalanishning 5 muhim qoidasini"),
        ("«Maktab» she’rida o‘quvchilarni bilim olishga undagan takroriy fe’lni toping.", ["O‘qing","Dam oling","Kuting"], "O‘qing da’vatni ifodalovchi buyruq shaklidir.", 77, "O‘qing, ongli qiz-u o‘g‘lon"),
        ("«Matningizni tekshiring» gapidagi fe’lni yozing.", "tekshiring", "Tekshiring tinglovchiga tavsiya beradi.", 76, "Ularni buyruq gap shaklida ifodalang"),
    ])

practice(
    "Bob takrori. Loyihani himoya qilish va xulosa yozish",
    ("Inkorni uch usulda aytamiz", "O‘qimagan, o‘qigan emas, o‘qigani yo‘q shakllari harakat bajarilmaganini bildiradi. «U xatni o‘qimagan» jumlasini qolgan ikki shaklda ham ayting.", 78, "Bo‘lishsiz fe‘l shakllaridan"),
    ("Taqdimot va xulosa", "Aqlli uy loyihasini namoyish etib, besh qoidasini o‘qing. Keyin «Maktab» she’rini qayta o‘qing. O‘qish, hunar, izlanish, yurtga xizmat va ma’rifat haqida bittadan xulosa yozing. Har birini she’rdagi da’vatga bog‘lang.", 78, "Undan foydalanish qoidalarini"),
    ("Fe’ldan topshiriq tuzing", "«Tahlil qilmoq» va «ko‘rib chiqmoq» fe’llari bilan sherigingizga ikki vazifa bering.", ["Fe’llarni tahlil qiling va ko‘rib chiqing shakliga keltiraman.","Har bir fe’l oldidan tekshiriladigan narsani aytaman."], "Matndagi fe’llarni tahlil qiling. Tinish belgilarini ko‘rib chiqing.", 79, "fe‘llardan buyruq gaplar"),
    [
        ("Loyiha namoyishida qaysi so‘z imlo jihatidan to‘g‘ri yozilgan?", ["kompyuter","kampyuter","kompyutir"], "Kompyuter so‘zida birinchi bo‘g‘in o bilan yoziladi.", 78, "Undan foydalanish qoidalarini"),
        ("«U xatni ochgan emas»ga mazmunan teng gapni toping.", ["U xatni ochmagan.","U xatni ochgan.","U xatni ochmoqda."], "Ochmagan shakli inkorni saqlaydi.", 78, "Bo‘lishsiz fe‘l shakllaridan"),
        ("«Hozirlamoq, shaylamoq» qatori uchun bosh so‘zni tanlang.", ["tayyorlamoq","tushunmoq","so‘ramoq"], "Tayyorlamoq bu qatordagi umumiy ma’noni beradi.", 79, "Ma‘nodosh so‘zlar qatori uchun"),
        ("«So‘zlab bermoq»ni hurmat bilan buyruq shaklida yozing.", "so‘zlab bering", "Ber fe’liga -ing qo‘shiladi.", 79, "fe‘llardan buyruq gaplar"),
        ("«Maktab» she’ridagi o‘qishga da’vatdan qaysi xulosa kelib chiqadi?", ["Bilim bilan yurtga foyda keltirish mumkin.","O‘qish uchun maktabga borish shart emas.","Hunar o‘rganish kerak emas."], "She’r bilim va hunarni yurt ravnaqi bilan bog‘laydi.", 79, "she‘ridan chiqargan xulosalaringizni"),
    ])

sys.exit(finish())
