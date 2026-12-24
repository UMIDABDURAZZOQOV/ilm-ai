"""5-sinf, 1-qism. Vatan tuyg‘usi va changqovuz xotiralari."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 5, "Vatan tuyg‘usi va changqovuz xotiralari",
      "grade5/g5p1-ch05-vatan-tuygusi-changqovuz.json", first=24)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Yagonadir Vataning sening! Rivoyat nimani anglatadi?",
    ("Sarlavhadan asosiy fikrga", "Sarlavhadagi muhim so‘zni toping. «Yagonadir Vataning sening!» sarlavhasidagi yagona so‘zi muallifning Vatan haqidagi fikrini anglatadi. Uni matndagi qiyos yordamida tushuntiring.", 9, "Sarlavhani izohlay oladigan"),
    ("Rivoyatni o‘qing", "Rivoyatda O‘g‘uzxondan qarovsiz yer so‘rashadi. U ajdodlar va kelajak avlodlar ham shu tuproqqa haqli ekanini aytadi. Nega muallif bu voqeani keltirgan? Javobingizni rivoyatdagi bir fikr bilan asoslang.", 8, "tug‘ilajak avlodlarimizning haqqi bor"),
    ("Ona Vatan", "«Nega Vatan onaga qiyoslangan?» savoliga matnga tayanib javob bering.", ["Qiyoslangan ikki tushunchani topaman. Ular Vatan va ona.","Ikkalasiga xos belgi yagonalik. Bu belgi sarlavhada ham bor."], "Muallif Vatanni onaga qiyoslaydi, chunki inson uchun ikkalasi ham yagona va aziz.", 8, "Vatan ona kabi yagonadir"),
    [
        ("Matnda Vatan nimadan boshlanishi aytiladi?", ["Ona tuproqdan","Uzoq safardan","Shahar darvozasidan"], "Muallif tug‘ilib o‘sgan yerga e’tibor qaratadi.", 7, "Vatan ona tuproqdan boshlanadi"),
        ("Nega rivoyatda qarovsiz yer ham qadrlanadi?", ["Unga kelajak avlodlar ham haqli.","Undan oltin topilgan.","U yerda yangi shahar bor."], "Xoqon ajdodlar va avlodlar haqqini eslatadi.", 8, "tug‘ilajak avlodlarimizning haqqi bor"),
        ("Muallif Vatan bilan onaning qaysi umumiy belgisini ta’kidlaydi?", ["Yagonaligini","Balandligini","Kattaligini"], "Yagona so‘zi qiyosni ham, sarlavhani ham tushuntiradi.", 8, "Vatan ona kabi yagonadir"),
        ("«Vatanga mehrimiz uyimizdan boshlanadi, chunki …» fikrini qanday asoslash mumkin?", ["shu yerda yaqinlarimiz bilan ulg‘ayamiz.","bugun yomg‘ir yog‘di.","uyimizning eshigi ko‘k."], "Yaqinlarga mehr va ulg‘aygan joyimiz o‘rtasida bog‘lanish bor.", 9, "Vatanga muhabbat nimadan boshlanadi"),
        ("Matnning asosiy fikriga mos yangi sarlavhani tanlang.", ["Yagona va aziz yurt","Dashtda o‘sadigan o‘simliklar","Yangi uy qurish"], "Birinchi sarlavha butun matn mazmunini qamrab oladi.", 9, "Sarlavhani izohlay oladigan"),
    ])

practice(
    "Vatan haqida beshlik va hayotiy misol",
    ("Hikoya nima uchun keltirilgan?", "Matnda boshqa yurtga ko‘chirilgan daraxtlar haqida hikoya qilinadi. Muallif ularni o‘z yurtini sog‘ingan insonga o‘xshatib, Vatan tuyg‘usini obrazli ifodalaydi. Bu qiyosni muallifning tasavvuri sifatida izohlang.", 10, "asosiy maqsadini toping"),
    ("Uch vaziyat, ikki beshlik", "Vatan tuyg‘usini his qilgan uch vaziyatni yozing. Har birida nega shunday his qilganingizni ayting. Keyin Vatan va do‘st haqida alohida beshlik tuzing. Ot, ikki sifat, uchta harakat, to‘rt so‘zli gap va ma’nodosh so‘z tartibiga rioya qiling.", 11, "uchta hayotiy vaziyatni yozing"),
    ("Do‘st haqida sinkveyn", "Do‘st so‘zidan boshlab besh qator tuzing.", ["Ikki sifat va uchta fe’l tanlayman.","To‘rt so‘zli gap tuzaman. Oxirida do‘stga ma’nodosh so‘z topaman."], "Do‘st. Sodiq, samimiy. Tinglaydi, tushunadi, yordamlashadi. Men do‘stimni juda qadrlayman. O‘rtoq.", 11, "to‘rtta so‘zdan iborat gap"),
    [
        ("Daraxtlar haqidagi hikoya matnda qaysi fikrni obrazli ifodalaydi?", ["O‘z yurtiga bog‘liqlikni","Daraxt ekish tartibini","Meva terish usulini"], "Muallif daraxtlarni ham tug‘ilgan yeriga intiluvchi qilib tasvirlaydi.", 10, "asosiy maqsadini toping"),
        ("Qaysi jumlada tuyg‘uning sababi tushuntirilgan?", ["Yurtimiz bayrog‘ini ko‘rib quvondim, chunki sportchimiz g‘olib bo‘ldi.","Bayroq hilpiradi.","Musobaqa tugadi."], "Chunki so‘zidan keyin quvonch sababi bor.", 11, "uchta hayotiy vaziyatni yozing"),
        ("Vatan haqidagi beshlikning ikkinchi qatoriga qaysi juftlik mos?", ["aziz, go‘zal","yurt, diyor","asrayman, sevaman"], "Ikkinchi qatorda ikkita sifat kerak.", 11, "kalit so‘zga mos ikkita sifat"),
        ("Qaysi gap to‘rtta so‘zdan iborat?", ["Biz Vatanimizni doim asraymiz.","Vatanimni sevaman.","Men o‘z go‘zal yurtimni sevaman."], "Biz, Vatanimizni, doim, asraymiz — to‘rtta so‘z.", 11, "to‘rtta so‘zdan iborat gap"),
        ("Vatan haqidagi beshlikning yakuniga mos ma’nodoshni tanlang.", ["yurt","bayroq","aziz"], "Yurt Vatan ma’nosini ifodalaydi.", 11, "kalit so‘zning ma‘nodoshi"),
    ])

practice(
    "Changqovuz. Qahramon nega sirini ochdi?",
    ("Sabab va oqibat", "Bola buvisining changqovuzini so‘ramay olib, dalada oldirib qo‘ydi. Dastlab rostini aytolmadi. Kechqurun esa sir saqlashga chiday olmay, bo‘lgan voqeani aytdi. Qahramonning qarorini tushuntirishda voqeadan dalil keltiring.", 15, "kechki ovqatdan so‘ng hammasini aytib berdim"),
    ("Muharrir bo‘ling", "«men samarqand yaqinida yashayman qishlog‘imning nomi chordara» matnini to‘g‘rilang. Gaplarni ajrating. Joy nomlarini bosh harf bilan yozing. So‘ng el, xizmat, oliy, himmat so‘zlaridan maqol tuzing va turini ayting.", 14, "qaysi so‘zlar bosh harfda yozilishini"),
    ("Hikoyadagi sabab", "Bola changqovuzni nega olgan? Uni sotish uchun olgan deb aytish mumkinmi?", ["Bola cholg‘uni chalishga juda qiziqqanini aytadi.","Sotish niyati haqida dalil yo‘q."], "U changqovuz chalib ko‘rishni istagani uchun uni olgan.", 15, "Uni chalishga juda ishtiyoqmand edim"),
    [
        ("Qaysi maqol darak gap ko‘rinishida tuzilgan?", ["Elga xizmat — oliy himmat.","Elga xizmat qiling!","Elga kim xizmat qildi?"], "Maqolda xizmatga baho berilgan.", 14, "maqollar hosil qiling"),
        ("Joy nomlari to‘g‘ri yozilgan qatorni tanlang.", ["Samarqand, Chordara","samarqand, Chordara","Samarqand, chordara"], "Shahar va qishloq nomlari bosh harfda yoziladi.", 14, "qaysi so‘zlar bosh harfda yozilishini"),
        ("Hikoyada changqovuz baxmalga o‘ralgan. Baxmal nima?", ["Tukli mato","Cholg‘u nomi","Yog‘och javon"], "Baxmal duxoba deb ham ataladi.", 16, "ipak tuklar bilan qoplangan mato"),
        ("Bola avval sirini yashirdi. Keyin nima qildi?", ["Buvisiga rostini aytdi.","Cholg‘uni sotdi.","Uyidan ketdi."], "Kechki ovqatdan keyin hammasini tushuntirdi.", 15, "kechki ovqatdan so‘ng hammasini aytib berdim"),
        ("Boshqa bolaning otasi changqovuzni qaytarib, uzr so‘radi. Bu ish nimani ko‘rsatadi?", ["Xatoni tuzatishga intilishni","Musiqaga qiziqmaslikni","Sovg‘a olish istagini"], "Buyumni egasiga qaytarish va uzr so‘rash zararni tuzatishga qaratilgan.", 16, "Bolaning otasi to‘g‘ri ish tutdimi"),
    ])

practice(
    "Buvi obrazi. Dalil bilan taxminni ajratamiz",
    ("Aniq xabar va taxmin", "Hikoyachi buvisi bolaligida yaqinlarini yo‘qotganini aytadi. Kuyda o‘sha xotiralar aks etgan bo‘lishi mumkinligini esa taxmin qiladi. Ehtimol so‘zi shu farqni sezdiradi.", 19, "Ehtimol, bizga chalib beradigan"),
    ("Qahramon portreti", "Buvi kitob o‘qiydi, kuy chaladi va nabirasiga cholg‘u chalishni o‘rgatadi. Uchta xislat tanlab, har birini bir ish bilan asoslang. Tinchlik haqidagi tasavvuringizni chizing va unga nom bering.", 19, "kitobxon san‘atsevar mehribon"),
    ("Ma’nodoshni matnda tekshirish", "«Mo‘jazgina kutubxona» birikmasidagi sifatni kichik yoki mo‘jizali so‘zi bilan almashtiring.", ["Mo‘jazgina kutubxonaning hajmiga ishora qiladi.","Mo‘jizali so‘zi g‘aroyiblikni bildiradi, mazmun o‘zgaradi."], "Kichik kutubxona.", 17, "mo‘jazgina kutubxonamga"),
    [
        ("«Cholg‘uning sehrli navosi» birikmasidagi navo so‘ziga qaysi ma’nodosh mos?", ["ohang","javon","mato"], "Navo kuy yoki ohang ma’nosida kelgan.", 17, "uning sehrli navosi"),
        ("Mo‘jazgina so‘zining matndagi ma’nosini tanlang.", ["kichik","baland","g‘aroyib"], "Hikoyachi kutubxonasi hajmini tasvirlagan.", 17, "mo‘jazgina kutubxonamga"),
        ("Buvi bolaning qiziqishini sezgach, qanday yo‘l tutdi?", ["Chalishni o‘rgata boshladi.","Kitoblarini sotdi.","Musiqani taqiqladi."], "Buvi nabirasining qiziqishini qo‘llab-quvvatladi.", 18, "qiziqish borligini sezib qolishi"),
        ("Qaysi dalil buvining kitobxonligini bevosita ko‘rsatadi?", ["U kitob o‘qirdi.","U kuy chalardi.","U nabirasini tinglardi."], "Kitobxonlikni mutolaa qilishi orqali bilamiz.", 19, "kitobxon san‘atsevar mehribon"),
        ("«Ehtimol, kuyda eski xotiralar aks etgandir» jumlasida taxminni bildirgan kirish so‘zini yozing.", "ehtimol", "Ehtimol fikrning taxmin ekanini ko‘rsatadi.", 19, "Ehtimol, bizga chalib beradigan"),
    ])

sys.exit(finish())
