"""11-sinf, 1-qism. Til vazifalari va mustahkamlash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p1", 7, "Til vazifalari va mustahkamlash",
      "grade11/g11p1-ch07-til-vazifalari.json", first=13)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Til orqali tajribani saqlash",
    ("Til vazifalari", "Til fikr bildirish, bilimni saqlash, avlodlarga yetkazish va go‘zallikni ifodalashga xizmat qiladi. Bitta matnda bir necha vazifa uyg‘unlashishi mumkin.", 5, "keyingi avlodlarga yetkazish"),
    ("Oilaviy hikoya", "Kattalardan eshitgan bir maqolni yozing. Uni kimdan o‘rganganingiz va qanday vaziyatda qo‘llashingizni ayting. Undagi ohangdorlikni kuzating.", 4, "tovushlar rang-barangligi"),
    ("Maqol vazifasi", "«Yetti o‘lchab, bir kes» nimani yetkazadi?", ["Sonlarning qarama-qarshiligini toping.","Maslahatni oddiy gapga aylantiring."], "Maqol ishni puxta o‘ylash tajribasini obrazli yetkazadi.", 5, "milliy-ruhiy munosabatlarni"),
    [
        ("Avlodlar orasida nima uzatiladi?", ["bilim va tajriba","faqat tovush","faqat sana"], "Til bilimni saqlaydi.", 5, "keyingi avlodlarga yetkazish"),
        ("Go‘zallikni ifodalash qanday vazifa?", ["estetik","hisoblash","o‘lchash"], "So‘z orqali zavq uyg‘otiladi.", 5, "milliy-ruhiy munosabatlarni"),
        ("Maqol nimaga undaydi?", ["puxta o‘ylashga","shoshishga","unutishga"], "Kesishdan avval o‘lchash kerak.", 5, "keyingi avlodlarga yetkazish"),
        ("«So‘z xazinasi» qaysi boylikni bildiradi?", ["lug‘at","joy","vaqt"], "Tilning so‘zlari nazarda tutiladi.", 4, "tovushlar rang-barangligi"),
        ("Bir matn bir necha vazifa bajara oladimi?", ["ha","yo‘q","faqat she’rda"], "Maslahat obrazli ham bo‘lishi mumkin.", 5, "keyingi avlodlarga yetkazish")
    ])

practice(
    "Mustahkamlash. Me’yor va shamol nomlari",
    ("Ma’nodoshlarni tekshirish", "Yaqin ma’noli so‘zlar kuchi va uslubi bilan farqlanadi. Shabada yengil, dovul kuchli havo harakatini bildiradi. Har birini vaziyatga moslang.", 27, "Havo harakatini bildiruvchi"),
    ("Muallif va kitobxon", "Havo haqida ikki gap yozing. Kitobxon sifatida qayta o‘qib, shamol nomi, imlo va tinish belgisini tekshiring. Tahriringizni izohlang.", 28, "kitobxon sifatida ko‘zdan"),
    ("Xabar aniqligi", "«Mayin dovul esdi»ni xolis ob-havo tasviriga aylantiring.", ["Mayin belgisini saqlang.","Unga mos shamol nomini oling."], "Mayin shabada esdi.", 26, "Nutq odobi va nutq madaniyati"),
    [
        ("Yengil shamol qaysi?", ["shabada","dovul","bo‘ron"], "Mayin harakat nazarda tutiladi.", 27, "Havo harakatini bildiruvchi"),
        ("Kuchli shamol uchun d bilan boshlanadigan so‘zni yozing.", "dovul", "Dovul kuchli shamoldir.", 27, "Havo harakatini bildiruvchi"),
        ("So‘zning yozilishini qaysi me’yor tartibga soladi?", ["imlo","talaffuz","ohang"], "Imlo yozuvga tegishli.", 26, "Nutq odobi va nutq madaniyati"),
        ("Og‘zaki aytish qaysi me’yor bilan bog‘liq?", ["talaffuz","yozuv","satr"], "Tovushlar aytilishi tekshiriladi.", 26, "Nutq odobi va nutq madaniyati"),
        ("Qayta o‘qishdan maqsad nima?", ["xatoni topish","so‘zlarni cho‘zish","hammasini takrorlash"], "Kitobxon nuqtayi nazari yordam beradi.", 28, "kitobxon sifatida ko‘zdan")
    ])

practice(
    "Mustahkamlash. Aniqlik, mantiq va soflik",
    ("Uch savol", "So‘z nazarda tutilgan ma’noni beradimi? Fikrlar o‘zaro mosmi? Tanlangan birlik nutq vaziyatiga yarashadimi? Shu tartibda aniqlik, mantiq va soflikni tekshiring.", 54, "Nutqning aniqlik sifatini"),
    ("Ikki xil bayon", "Qahramonning «man» shaklini adabiy bayonda «men»ga aylantiring. Asl dialogda muallif nima uchun mahalliy talaffuzni saqlaganini tushuntiring.", 56, "Man yurtning haqiga"),
    ("Qish tasviri", "«Qor yo‘q, lekin tomlarda qirov bor» mantiqan xatomi?", ["Qor va qirovni ajrating.","Lekin vazifasini izohlang."], "Xato yo‘q. Qor yog‘masa ham qirov tushishi mumkin.", 55, "Qor yo‘q, lekin"),
    [
        ("Qor va qirov ayni hodisami?", ["yo‘q","ha","doim"], "Ikki xil hodisa nomlangan.", 55, "Qor yo‘q, lekin"),
        ("Qarshilantirgan bog‘lovchini yozing.", "lekin", "Kutilmagan holat ulanadi.", 55, "Qor yo‘q, lekin"),
        ("Man shaklining adabiy muqobilini yozing.", "men", "Kishilik olmoshi me’yorlashtirildi.", 56, "Man yurtning haqiga"),
        ("Sheva dialogda nimani ochishi mumkin?", ["qahramon nutqini","bet raqamini","kitob hajmini"], "O‘ziga xos ovoz yaratiladi.", 56, "Man yurtning haqiga"),
        ("So‘zning ma’noga mosligi qaysi sifat?", ["aniqlik","balandlik","tezlik"], "Ifoda tushunchaga mos bo‘ladi.", 54, "Nutqning aniqlik sifatini")
    ])

practice(
    "Mustahkamlash. Nutq boyligi va jo‘yalilik",
    ("Maqsadli takror", "Bir xil savol boshlanishi fikrlarni bog‘lab, ta’kid berishi mumkin. Maqsadsiz takrorni qisqartiring. So‘z va gap qurilishini tinglovchiga moslang.", 71, "Takrorning badiiy nutqdagi"),
    ("Ikki usul", "Odamzod haqidagi ikki savolni ketma-ket o‘qing. «Chinor» parchasidagi qisqa gap bilan uzun tasvirni qiyoslang. Ertalab haqida ikki xil qurilishdagi gap tuzing.", 72, "Odamzod nima uchun"),
    ("Ritm", "«Tong otdi. Tong yorishdi. Tong chiroyli»ni boyiting.", ["Ortiqcha takrorni belgilang.","Bir gapni qisqa, keyingisini keng qiling."], "Oppoq tong. Chinorning yuqori shoxlariga nur tushdi.", 72, "Hali oppoq tong"),
    [
        ("Takrorlangan savol boshlanishi qaysi?", ["Odamzod nima uchun","Hali tong","Gap shundaki"], "Savollar bir xil boshlanadi.", 72, "Odamzod nima uchun"),
        ("Badiiy takrorning mumkin bo‘lgan vazifasi nima?", ["ta’kid","imlo xatosi","raqamlash"], "Takror e’tiborni tortadi.", 71, "Takrorning badiiy nutqdagi"),
        ("Tongni tasvirlagan rang belgisini yozing.", "oppoq", "Tongning yorug‘ligi tasvirlangan.", 72, "Hali oppoq tong"),
        ("Tinglovchiga mos ifoda qanday sifat?", ["jo‘yalilik","tezlik","uzunlik"], "Vaziyat inobatga olinadi.", 71, "Takrorning badiiy nutqdagi"),
        ("Qurilishni nima boyitadi?", ["turli gap qoliplari","faqat takror","faqat bir so‘z"], "Ritm va tuzilish almashadi.", 72, "Hali oppoq tong")
    ])

practice(
    "Mustahkamlash. Iboradan ko‘chimga",
    ("Ifoda kuchi", "«Og‘zi qulog‘ida» kuchli quvonchni obrazli bildiradi. «Quyoshdek»da qiyos ochiq ifodalanadi. Kinoyada esa aytilgan bahoning aksini vaziyatdan anglaymiz.", 92, "xursand – og‘zi qulog‘ida"),
    ("Ijodiy tahrir", "Quvonch haqida sodda gap tuzing. Uni ibora va o‘xshatish bilan alohida qayta yozing. Kechikkan odamga «Vaqtida keldingiz!» deyishdagi kinoyani tushuntiring.", 92, "Ko‘chimlarning turini aniqlang"),
    ("Qiyos belgisi", "«Uning yuzi quyoshdek yorishdi»ni tahlil qiling.", ["Yuz va quyoshni ajrating.","-dek ni belgilang."], "Yuz quyoshga o‘xshatilgan, umumiy belgi yorqinlik.", 91, "Turg‘un o‘xshatishlar"),
    [
        ("Og‘zi qulog‘ida qanday holat?", ["xursand","xafa","loqayd"], "Quvonch kuchli ifodalangan.", 92, "xursand – og‘zi qulog‘ida"),
        ("«Quyoshdek»da qiyos qo‘shimchasini yozing.", "-dek", "O‘xshatish vositasi shu.", 91, "Turg‘un o‘xshatishlar"),
        ("«Qo‘y og‘zidan cho‘p olmagan» kimga aytiladi?", ["yuvosh","sho‘x","hovliqma"], "Beozorlik anglashiladi.", 92, "xursand – og‘zi qulog‘ida"),
        ("Kechikkan kishiga «Vaqtida keldingiz!» deyish qanday usul?", ["kinoya","sanoq","ta’rif"], "Vaziyat aytilgan bahoga zid.", 92, "Ko‘chimlarning turini aniqlang"),
        ("«Yuzi quyoshdek»da nimaga o‘xshatilgan?", ["quyoshga","oyga","yulduzga"], "Quyosh qiyos timsolidir.", 91, "Turg‘un o‘xshatishlar")
    ])

practice(
    "Yil takrori. Dialogni tahrir qilish",
    ("Me’yor va badiiy niyat", "Adabiy me’yor nutq to‘g‘riligining asosidir. Asar qahramonining so‘zini tahlil qilganda ataylab ishlatilgan takror yoki chet so‘zning vazifasini ham izohlang.", 105, "Til birliklari va adabiy"),
    ("Ikki parcha", "Ona va bolaning laylak haqidagi suhbatini pauzalar bilan o‘qing. Keyingi parchadagi aralash salomlashuvni adabiy shaklga keltiring. Qahramon ovozi qanday o‘zgarganini ayting.", 107, "chet so‘z va birikmalar"),
    ("Undalma va takror", "«Laylak, o‘g‘lim, laylak!»da qaysi birlik murojaat?", ["Kimga aytilganini aniqlang.","Qush nomi bilan qiyoslang."], "O‘g‘lim — undalma. Laylak takrori javobni ta’kidlaydi.", 106, "Laylak, o‘g‘lim, laylak"),
    [
        ("Qaysi qush nomi takrorlandi?", "laylak", "Ona bola savoliga javob bergan.", 106, "Laylak, o‘g‘lim, laylak"),
        ("Undalmani yozing.", "o‘g‘lim", "Ona bolaga murojaat qilgan.", 106, "Laylak, o‘g‘lim, laylak"),
        ("O‘rtadagi undalma qanday ajratilgan?", ["ikki vergul","bitta nuqta","qavs"], "Har ikki chegara belgilangan.", 106, "Laylak, o‘g‘lim, laylak"),
        ("Aralash salomlashuvga adabiy muqobil qaysi?", ["Xayrli tong","Xayrli ish","Ko‘rishguncha"], "Tonggi salom ma’nosi saqlanadi.", 107, "chet so‘z va birikmalar"),
        ("Badiiy chekinishda nimani tekshirasiz?", ["muallif maqsadini","satr uzunligini","qog‘oz turini"], "Chekinish qahramon yaratishi mumkin.", 105, "Til birliklari va adabiy")
    ])

sys.exit(finish())
