"""4-sinf, 4-qism. Tuslanish, gap turlari va yakuniy mashqlar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p4", 7, "Tuslanish, gap turlari va yakuniy mashqlar",
      "grade4/g4p4-ch07-tuslanish-gap-yakun.json", first=25)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Bajaruvchini o‘zgartirib fe’lni tuslaymiz",
    ("Tuslanish nima?", "Fe’lning shaxs va songa mos o‘zgarishi tuslanish deyiladi. Men asradim, sen asrading, u asradi. Biz asradik, siz asradingiz, ular asradilar.", 71, "fe‘llarni aniqlab, jadval asosida tuslang"),
    ("Zamonni saqlang", "«Men aytdim. Men yozmoqchiman» gaplarini sen va u bilan qayta tuzing. Bajaruvchi o‘zgarsin, lekin birinchi gapda bajarilgan ish, ikkinchisida niyat ifodalansin.", 73, "Men aytdim. Men yozmoqchiman"),
    ("To‘garakka birga bordik", "«Men shaxmat to‘garagiga bordim» gapini biz bilan boshlang.", ["Men o‘rniga biz olmoshini qo‘yaman.","Bor + di + m shaklidagi -m o‘rniga -k qo‘shaman."], "Biz shaxmat to‘garagiga bordik.", 72, "Men shaxmat to‘garagiga bordim"),
    [
        ("«Bordim» fe’lida birinchi shaxs birlikni bildirgan oxirgi harfni yozing.", "m", "Bor + di + m. Oxirgi -m so‘zlovchini bildiradi.", 72, "Men shaxmat to‘garagiga bordim"),
        ("«Men aytdim» gapidagi fe’lni sen olmoshiga moslab yozing.", "aytding", "Aytding ikkinchi shaxs birlikda.", 73, "Men aytdim. Men yozmoqchiman"),
        ("«Men yozmoqchiman» gapining uchinchi shaxs birlik shakli qaysi?", ["U yozmoqchi.","U yozdi.","U yozyapti."], "Yozmoqchi niyatni saqlaydi.", 73, "Men aytdim. Men yozmoqchiman"),
        ("«Biz yozmoqchimiz»ni siz olmoshiga moslang.", ["Siz yozmoqchisiz.","Siz yozmoqchiman.","Siz yozdingiz."], "-siz ikkinchi shaxs shaklini beradi.", 73, "Biz aytdik. Biz yozmoqchimiz"),
        ("«Biz tabiatni asraymiz» gapida fe’l qaysi shaxs va sonda?", ["Birinchi shaxs ko‘plik","Ikkinchi shaxs birlik","Uchinchi shaxs ko‘plik"], "Biz va -miz birinchi shaxs ko‘plikka mos.", 71, "fe‘llarni aniqlab, jadval asosida tuslang"),
    ])

practice(
    "Xabar, savol va hayajonni ohang bilan ifodalaymiz",
    ("Gap nima uchun aytilgan?", "Darak gap xabar beradi. So‘roq gap javob kutadi. Buyruq gap ishga undaydi. Gap kuchli his-hayajon bilan aytilsa, oxirida undov belgisi kelishi mumkin. «Qanday ajoyib bog‘!» hayratni ifodalaydi.", 74, "Darak gap So‘roq gap"),
    ("Ohang bilan ajrating", "«Yong‘oq pishdi bolalar hasharga kelishdi ular yong‘oq terishdi» matnini ovoz chiqarib o‘qing. Har tugallangan fikrdan keyin to‘xtang. Tinish belgilarini qo‘ying va bir gapni savolga aylantiring.", 76, "O‘qiganingizda gapning boshlanishi"),
    ("Bozordagi suhbat", "«Savatdagi qulupnay qayerda» va «Men uni yedim» jumlalarini suhbatga aylantiring.", ["Birinchi kishi joy haqida so‘radi. So‘roq belgisi kerak.","Ikkinchi kishi xabar berdi. Xabar oxiriga nuqta qo‘yiladi."], "Savatdagi qulupnay qayerda? Men uni yedim.", 74, "Savatdagi qulupnay"),
    [
        ("«Bog‘imizda olma pishdi» qanday gap?", ["Darak gap","So‘roq gap","Buyruq gap"], "Gap meva pishganini xabar qiladi.", 75, "Bizning o‘lkamizda yetishtirilgan mevalar"),
        ("«Qulupnay qayerda?» gapidan so‘roq bildirgan so‘zni yozing.", "qayerda", "Gapda joy so‘ralgan.", 74, "Savatdagi qulupnay"),
        ("Qaysi gapda hayrat ifodalangan?", ["Qanday go‘zal bog‘!","Bog‘ qayerda?","Biz bog‘ga bordik."], "So‘zlovchi bog‘ning go‘zalligidan hayratlangan.", 74, "Darak gap So‘roq gap"),
        ("«Bolalar yong‘oqlarni terishdi» gapidan kesimni yozing.", "terishdi", "Bolalar nima qilishdi? Terishdi.", 76, "bolalar yong‘oqlarni terishdi"),
        ("«Yong‘oq pishdi» xabarini savolga aylantiring.", ["Yong‘oq pishdimi?","Yong‘oq pishdi.","Yong‘oqni tering."], "-mi yordamida xabar savolga aylangan.", 76, "O‘qiganingizda gapning boshlanishi"),
    ])

practice(
    "Yangi sayyora va Oyga xayoliy safar",
    ("Tavsifni tartiblang", "Xayoliy sayyorangiz nomini bosh harf bilan yozing. Jadvalda rangi, hajmi, undagi jonzotlar va ularning yashashi uchun zarur sharoitni alohida ko‘rsating. Shu belgilar asosida sayyorani chizing.", 77, "Yangi sayyora kashf eting"),
    ("Fakt va xayol", "Tabiiy fanlar kitobidan koinotga oid bir ma’lumotni manbasi bilan yozing. So‘ng Oyga uchganingizni tasavvur qilib, uch gap tuzing. Qaysi jumlalarni o‘zingiz to‘qiganingizni sinfdoshlaringizga ayting.", 80, "sayyoralar va koinot haqida"),
    ("Safar kundaligi", "Oyga xayoliy safar haqida xabar, savol va hayajonli gap yozing.", ["Avval voqeani aytaman, keyin ko‘rgan narsam haqida so‘rayman.","Oxirida taassurotimni ifodalayman."], "Men Oyga yetib keldim. Uzoqda nima ko‘rinyapti? Yer naqadar go‘zal!", 78, "Oyga parvoz qilganingizda nimalar qilar edingiz"),
    [
        ("«Zilol» yangi sayyoraning nomi bo‘lsa, qaysi yozuv to‘g‘ri?", ["Zilol sayyorasi","zilol sayyorasi","zilol Sayyorasi"], "Atoqli nom bosh harf bilan boshlanadi.", 77, "Yangi sayyora kashf eting"),
        ("«Sayyoram moviy» gapidagi belgi jadvalning qaysi ustuniga mos?", ["Rangi","Hajmi","Nomi"], "Moviy rang bildiradi.", 77, "Yangi sayyora kashf eting"),
        ("«Oyga uchish insoniyatning qadimiy orzusi edi» gapidagi Oyga so‘ziga mos savolni tanlang.", ["Qayerga?","Qayerda?","Qayerdan?"], "Oyga jo‘nalish kelishigida.", 79, "Oyga uchish insoniyatning qadimiy orzusi"),
        ("«Men Oyga uchsam, yulduzlarni kuzatardim» gapida nimani kuzatardim? Gapdagi so‘zni yozing.", "yulduzlarni", "Kuzatardim fe’liga tushumdagi ot bog‘langan.", 78, "Oyga parvoz qilganingizda nimalar qilar edingiz"),
        ("Hikoyada burgut tortishishga kuch sarflamay, balandroq uchdi. Qaysi xulosa mos?", ["Maqsad sari harakatni davom ettirish kerak.","Har bir bahsda g‘olib bo‘lish shart.","To‘siq chiqsa maqsaddan voz kechish kerak."], "Qahramon diqqatini o‘z yo‘lida saqlagan.", 80, "Matndan qanday xulosa qildingiz"),
    ])

practice(
    "Fe’lni jadval asosida tahlil qilamiz",
    ("Tahlilning to‘rt savoli", "Harakat tasdiqlanganmi yoki inkor qilinganmi? Qachon bajarilgan? Kim bajargan? Fe’l qaysi asos va yasovchidan hosil bo‘lgan? Har bir javobni alohida ustunga yozing.", 81, "Fe‘llarni jadval asosida tahlil qiling"),
    ("Bumerang o‘yini", "Sherigingiz iz, toza yoki yaxshi so‘zini aytsin. Siz unga mos yasovchi bilan fe’l hosil qiling. Keyin rollarni almashtiring. Har bir fe’lni gapda ishlating.", 81, "iz-izla, toza-tozala"),
    ("Tozalamadik", "«Biz hovlini tozalamadik» gapidagi fe’lni tahlil qiling.", ["Toza + la fe’lni hosil qilgan. -ma harakatni inkor qilgan.","-di o‘tgan zamonni, -k birinchi shaxs ko‘plikni bildiradi."], "Tozalamadik bo‘lishsiz fe’l, o‘tgan zamon, birinchi shaxs ko‘plik. Yasovchisi -la.", 81, "Fe‘llarni jadval asosida tahlil qiling"),
    [
        ("«Iz» so‘ziga -la qo‘shib yozing.", "izla", "Iz + la yangi fe’l hosil qiladi.", 81, "iz-izla, toza-tozala"),
        ("«Tozaladim» fe’lining zamoni qaysi?", ["O‘tgan zamon","Hozirgi zamon","Kelasi zamon"], "-di o‘tgan zamonni bildiradi.", 81, "Fe‘llarni jadval asosida tahlil qiling"),
        ("«Biz izladik» gapida fe’lning shaxs-soni qaysi?", ["Birinchi shaxs ko‘plik","Birinchi shaxs birlik","Ikkinchi shaxs ko‘plik"], "-k biz olmoshiga mos keladi.", 81, "Fe‘llarni jadval asosida tahlil qiling"),
        ("«So‘zladim» fe’lining ot bo‘lgan asosini yozing.", "so‘z", "So‘z + la + di + m.", 81, "Berilgan so‘zlardan fe‘llar hosil qiling"),
        ("«Izlamadim»dagi bo‘lishsizlik qo‘shimchasini chiziqchasiz yozing.", "ma", "Iz + la + ma + di + m shaklida -ma harakatni inkor qiladi.", 81, "Fe‘llarni jadval asosida tahlil qiling"),
    ])

practice(
    "Yakuniy tekshiruv. Fe’l imlosi va o‘zakdosh so‘zlar",
    ("Imlo tekshiruvi", "Avval fe’l asosining oxirgi harfini toping. Tik + kan = tikkan, chiq + qan = chiqqan, yog‘ + gan = yog‘gan. O‘tgan zamonning -di qo‘shimchasi esa talaffuzda t eshitilsa ham d bilan yoziladi.", 82, "-gan qo‘shimchasi"),
    ("O‘zakdoshlarni tekshiring", "Gulchi, gulzor, gulla va gulsiz so‘zlarining asosi gul. O‘zakdosh so‘zlar har xil turkumga kirishi mumkin. Qaysi biri harakatni bildiradi? Shu fe’lni o‘tgan zamonga qo‘yib, bog‘dagi daraxt haqida gap tuzing.", 82, "Gul so‘ziga o‘zakdosh"),
    ("Xatoni izohlang", "«Giloslar g‘arq pishti» jumlasidagi fe’lni tuzating.", ["Fe’lning asosi pish.","O‘tgan zamonning -di qo‘shimchasini yozaman."], "Giloslar g‘arq pishdi.", 82, "Giloslar g‘arq pishti"),
    [
        ("Qaysi juftlikdagi ikkala fe’l ham bo‘lishsiz?", ["shoshma, unutma","yoz, unutma","o‘qidi, yozdi"], "Shoshma va unutma shakllarida -ma inkorni bildiradi.", 82, "faqat bo‘lishsiz fe‘llar"),
        ("Qaysi fe’l to‘g‘ri yozilgan?", ["yog‘gan","chiqgan","tikgan"], "Yog‘ g‘ bilan tugaydi. Qolgan shakllar chiqqan va tikkan bo‘ladi.", 82, "-gan qo‘shimchasi"),
        ("«Pish»ga -di qo‘shib yozing.", "pishdi", "Talaffuzda t eshitilsa ham -di yoziladi.", 82, "Giloslar g‘arq pishti"),
        ("Hozirgi zamon fe’lini tanlang.", ["tanlamoqdasan","aytmading","sinamoqchiman"], "-moqda harakat ayni paytda davom etayotganini ko‘rsatadi.", 82, "hozirgi zamon shaklida"),
        ("«Gulchi, gulzor, gulsiz» so‘zlarining umumiy asosini yozing.", "gul", "Uchala so‘z gul asosidan yasalgan.", 82, "Gul so‘ziga o‘zakdosh"),
        ("«Gulchi, gulla, gulli» qatoridan fe’lni yozing.", "gulla", "Gul + la harakatni bildiradi.", 82, "Gul so‘ziga o‘zakdosh"),
    ])

sys.exit(finish())
