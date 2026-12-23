"""10-sinf, 1-qism. Yakuniy o‘qish, yozish va nutq."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 20, "Yakuniy o‘qish, yozish va nutq",
      "grade10/g10-ch20-yakuniy.json", first=71)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "O‘qish sinovi. Hikoya, izoh va modda",
    ("Matn turini taning", "Birinchi shaxsda eslangan voqea hikoyaga, hodisaning sababini tushuntirish ilmiy izohga xos. Moddalarga bo‘lingan matnda tartib raqami kerakli qismni topishga xizmat qiladi.", 206, "O‘shanda sakkiz yoshlarda"),
    ("To‘rt manba", "Bolalik xotirasi, chaqmoq, oila haqidagi modda va bosh miya matnlariga bitta savoldan tuzing. Har javobni faqat tegishli parchadan toping.", 210, "Bolaning oilada yashash"),
    ("Tartib", "Chaqmoq matnidagi ikki hodisani tartiblang.", ["Yarq etish ko‘rish bilan bog‘liq.","Gumburlash keyin eshitiladi."], "Avval chaqmoq, so‘ng momaqaldiroq.", 209, "CHAQMOQ VA MOMAQALDIROQ"),
    [
        ("Hikoyachi taxminan necha yoshda edi? Raqam yozing.", "8", "Sakkiz yoshlarda deyilgan.", 206, "O‘shanda sakkiz yoshlarda"),
        ("Gumburlash qaysi hodisaga tegishli?", "momaqaldiroq", "Ovoz shu so‘z bilan berilgan.", 209, "CHAQMOQ VA MOMAQALDIROQ"),
        ("Modda raqami nima uchun kerak?", ["qismni topish uchun","hisni ifodalash uchun","qofiya uchun"], "Raqam matnni tartiblaydi.", 210, "Bolaning oilada yashash"),
        ("Bosh miya matnining vazifasi qaysi?", ["tushuntirish","ertak aytish","tabriklash"], "Tushunchalar izohlanadi.", 212, "Inson miyasi tabiatning"),
        ("«Edim» qaysi shaxsga ishora qiladi?", ["birinchi","ikkinchi","uchinchi"], "Hikoyachi o‘zini aytadi.", 206, "O‘shanda sakkiz yoshlarda")
    ])

practice(
    "Grammatik sinov. Imlo, tinish va ma’nodoshlik",
    ("Ma’no qatorini tekshirish", "Har so‘zni bitta gapda ikkinchisiga almashtirib ko‘ring. Asosiy ma’no saqlansa, yaqinlik bor. Eplamoq va uddalamoq yaqin, sarflamoq esa boshqa harakat.", 219, "yalqov, ishyoqmas, tanbal"),
    ("Tahrir", "Variantlardan ikki imlo xatosini tuzating. Takroriy na bilan gap tuzib, uyushgan bo‘laklarni umumlashtiring. Uchta ma’nodoshdan iborat qator yozing.", 218, "tinish belgisi bilan bog‘liq"),
    ("Yozuv", "«Tabiyat» va «uzur»ni tuzating.", ["Tabiatda i dan keyin y yozilmaydi.","Uzrda z va r orasida unli yo‘q."], "Tabiat, uzr.", 215, "kompyuter, tabiyat"),
    [
        ("«Tabiyat»ni tuzating.", "tabiat", "Ortiqcha y tushadi.", 215, "kompyuter, tabiyat"),
        ("«Hukum»ni hukm ma’nosida to‘g‘ri yozing.", "hukm", "K va m yonma-yon keladi.", 215, "kompyuter, tabiyat"),
        ("Eplamoqqa ma’nodosh fe’l qaysi?", ["uddalamoq","sarflamoq","sanamoq"], "Ishni bajara olish nazarda tutiladi.", 219, "yalqov, ishyoqmas, tanbal"),
        ("«Yalqov, ishyoqmas» qatorini t bilan boshlanuvchi so‘z bilan to‘ldiring.", "tanbal", "Mehnatdan qochish belgisi umumiy.", 219, "yalqov, ishyoqmas, tanbal"),
        ("«Na qor, na yomg‘ir — hech narsa»da umumlashtirish oldidagi belgi nima?", "tire", "Umumlashtiruvchi birlik sanashdan so‘ng kelgan.", 218, "tinish belgisi bilan bog‘liq")
    ])

practice(
    "Qiyosiy esse. Zamonaviylik va an’analarga sodiqlik",
    ("Ikki tushuncha", "Qiyos ham farqni, ham umumiy maqsadni ko‘rsatishi mumkin. Zamonaviy vosita orqali qadimiy odat qanday davom etishini misol bilan izohlang.", 220, "har ikki tushunchani to‘liq"),
    ("Imtihon mashqi", "200–250 so‘zli esse yozing. Ikkala tushunchani ta’riflang, misol va muqobil qarash keltiring. Hozirgi hayotga tegishli xulosa bilan tugating.", 220, "Esse 200-250 ta so‘zdan"),
    ("Bitta misol", "Oilaviy ertak aytish odatiga yangi vositani bog‘lang.", ["An’anani aniqlang.","Uni saqlashning yangi yo‘lini ko‘rsating."], "Buvi ertak aytadi, nabira uning roziligi bilan ovozini yozib, oilaviy xotirani saqlaydi.", 220, "ZAMONAVIYLIK VA AN‘ANALARGA"),
    [
        ("Misolda an’ana nima?", ["ertak aytish","ovoz yozish","fayl saqlash"], "Og‘zaki hikoya davom etadi.", 220, "ZAMONAVIYLIK VA AN‘ANALARGA"),
        ("Yangi vosita nima?", ["ovoz yozuvi","ertak","qahramon"], "Yozuv hikoyani saqlaydi.", 220, "ZAMONAVIYLIK VA AN‘ANALARGA"),
        ("Nechta asosiy tushuncha izohlanadi? Raqam yozing.", "2", "Zamonaviylik va sodiqlik.", 220, "har ikki tushunchani to‘liq"),
        ("Yuqori hajmni raqamda yozing.", "250", "200–250 so‘z belgilangan.", 220, "Esse 200-250 ta so‘zdan"),
        ("Dalilga mos yakun qaysi?", ["Yangi vosita an’anani saqlashi mumkin","An’ana yo‘qoldi","Hikoya aytilmadi"], "Misol ikki jihatni birlashtiradi.", 220, "har ikki tushunchani to‘liq")
    ])

practice(
    "Mustaqil nutq. Uch bilet",
    ("Og‘zaki javob", "Qisqa tanishuvdan so‘ng tushunchani izohlang. Nega savoliga sabab va hayotiy misol bilan javob bering. Yodlangan umumiy gaplar o‘rniga o‘z kuzatuvingizni ayting.", 221, "Farzandlik burchi deganda"),
    ("Uch vaziyat", "Farzandlik burchi, adolat va ijtimoiy tarmoqlar uchun uchtadan tayanch so‘z yozing. Bittasini tanlang. 30 soniyada tayyorlanib, ikki xil xatti-harakatni qiyoslang.", 221, "Ijtimoiy tarmoqlar deganda"),
    ("Adolatga misol", "Guruhda so‘zlash navbatini qanday taqsimlaysiz?", ["Hamma uchun bir xil mezon toping.","Uni amalda tushuntiring."], "Har kimga bir daqiqa beramiz. Shu tariqa barcha o‘z fikrini ayta oladi.", 221, "Adolat va teng huquqlilik"),
    [
        ("Chiqish nimadan boshlanadi?", ["tanishuvdan","xulosadan","e’tirozdan"], "O‘zingizni tanishtirasiz.", 221, "Farzandlik burchi deganda"),
        ("Burchga mos misol qaysi?", ["uy yumushiga ko‘maklashish","va’dani unutish","ishni boshqaga surish"], "Ko‘mak mas’uliyatni ko‘rsatadi.", 221, "Farzandlik burchi deganda"),
        ("Adolat misolida nima teng?", ["so‘zlash vaqti","ism","ovoz"], "Har kim bir daqiqa oladi.", 221, "Adolat va teng huquqlilik"),
        ("Uchinchi biletda qaysi mavzu bor?", ["ijtimoiy tarmoqlar","transport","teatr"], "Tarmoqlardan foydalanish qiyoslanadi.", 221, "Ijtimoiy tarmoqlar deganda"),
        ("Tayyorlanish vaqtini soniyada yozing.", "30", "Har biletga yarim daqiqa.", 221, "Ijtimoiy tarmoqlar deganda")
    ])

sys.exit(finish())
