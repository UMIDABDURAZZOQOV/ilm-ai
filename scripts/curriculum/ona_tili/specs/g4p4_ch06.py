"""4-sinf, 4-qism. Fe’l yasash, imlo va gap chegarasi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p4", 6, "Fe’l yasash, imlo va gap chegarasi",
      "grade4/g4p4-ch06-fel-yasash-imlo-gap.json", first=19)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Yangi fe’l va o‘tgan zamon shakli",
    ("Yangi so‘zmi yoki yangi shaklmi?", "Faxr otidan -lan yordamida faxrlan fe’li yasaladi. Faxrlangan so‘zidagi -gan esa fe’lning o‘tgan zamon shaklini hosil qiladi.", 55, "ulug‘vor ishlari bilan faxrlan"),
    ("Oxirgi tovushga qarang", "Fe’l asosi k bilan tugasa -kan, q bilan tugasa -qan, boshqa hollarda -gan yozing. Ekkan, boqqan, borgan so‘zlarining asoslarini ovoz chiqarib ayting.", 55, "tarzida yoziladi: kechikkan, boqqan"),
    ("Bir jadvalda uch shakl", "Bor, tik, chiq fe’llarini o‘tgan zamonning -gan shaklida yozing.", ["Bor oxirida r bor. Bor + gan.","Tik so‘zi k, chiq so‘zi q bilan tugaydi. Tik + kan, chiq + qan."], "Borgan, tikkan, chiqqan.", 54, "o‘tgan zamon qo‘shimchasi yordamida"),
    [
        ("K bilan boshlanadigan fe’lni tanlang.", ["keldi","kitob","keng"], "Keldi harakatni bildiradi.", 53, "G‘olib guruh topgan"),
        ("«Faxrlan»dagi fe’l yasovchini chiziqchasiz yozing.", "lan", "Faxr + lan fe’l hosil qiladi.", 55, "ulug‘vor ishlari bilan faxrlan"),
        ("«Kechik»ka -gan ning mos shaklini qo‘shib yozing.", "kechikkan", "Kechik + kan shaklida ikki k bor.", 55, "tarzida yoziladi: kechikkan, boqqan"),
        ("«Boq»dan qaysi shakl yasaladi?", ["boqqan","boqgan","boqkan"], "Q dan keyin -qan yoziladi.", 55, "tarzida yoziladi: kechikkan, boqqan"),
        ("«Yur»ga -gan qo‘shib yozing.", "yurgan", "Yur so‘zi r bilan tugaydi.", 54, "o‘tgan zamon qo‘shimchasi yordamida"),
    ])

practice(
    "Sport, pantomima va kun tartibim",
    ("Reja qanday yoziladi?", "Kun tartibida vaqt va bajariladigan ishni juftlang. O‘zingiz haqingizda yozganda fe’lni birinchi shaxsda qo‘llang. Masalan, soat yettida turaman.", 57, "Kun tartibingizni tuzing"),
    ("Sport va men", "Jadvalga sevimli sportingiz, shu sport bilan shug‘ullanuvchi kishining nomi va mashq vaqtini yozing. Koptok va shaxmat so‘zlarini bir gapda ishlating. Sherigingizga bir ishni ovozsiz ko‘rsating, u fe’lni topsin.", 56, "Koptok va shaxmat so‘zlari qatnashgan gap tuzing"),
    ("Olti juftlik", "Kitobdagi oltita qizil qo‘ziqorinning har biri uchun bitta bo‘lishli va bitta bo‘lishsiz fe’l ayting.", ["Oltita ish tanlayman. Turdim, yurdim, yugurdim, o‘ynadim, o‘qidim, uxladim.","Birinchi shaxs va o‘tgan zamonni saqlab, har biriga -ma qo‘shaman."], "Turdim — turmadim, yurdim — yurmadim, yugurdim — yugurmadim, o‘ynadim — o‘ynamadim, o‘qidim — o‘qimadim, uxladim — uxlamadim.", 58, "Qizil qo‘ziqorinlar soni qancha"),
    [
        ("Shaxmat bilan shug‘ullanuvchi sportchini -chi bilan nomlang.", "shaxmatchi", "Shaxmat + chi shaxs nomini hosil qiladi.", 56, "Koptok va shaxmat so‘zlari qatnashgan gap tuzing"),
        ("«Men soat yettida …» gapini kundalik odat sifatida yakunlang.", ["turaman","turasiz","turadi"], "Men olmoshiga turaman mos.", 57, "Kun tartibingizni tuzing"),
        ("Sherigingiz ikki kaftini kitobdek ochib, satrlarni ko‘zi bilan kuzatmoqda. Qaysi fe’l mos?", ["o‘qiyapti","suzyapti","sakrayapti"], "Kitobga qarab satrlarni kuzatish o‘qishni eslatadi.", 57, "harakatlari yordamida biror-bir holatni"),
        ("«Yugurdim»ga mos bo‘lishsiz fe’lni yozing.", "yugurmadim", "Yugur + ma + di + m.", 58, "Qizil qo‘ziqorinlar soni qancha"),
        ("Qaysi juftlikda bir ish ham tasdiqlangan, ham inkor qilingan?", ["o‘ynadim, o‘ynamadim","o‘ynadim, sakradim","keldim, ketmadim"], "Asos ikkala shaklda ham o‘yna.", 58, "Qizil qo‘ziqorinlar soni qancha"),
    ])

practice(
    "Ot, sifat va tovushdan fe’l yasash",
    ("Asosdan harakatga", "So‘z + la = so‘zla. Ko‘mak + lash = ko‘maklash. Shod + lan = shodlan. Yangi so‘zni gapda sinab ko‘ring. Masalan, do‘stingga ko‘maklash.", 59, "So‘zlaganda mazmunni ko‘zla"),
    ("Tovushni eshiting", "Guv va shov kabi tovushga taqlid so‘zlaridan guvulla, shovulla fe’llari yasaladi. -ulla qo‘shimchasidagi ikkala l ni yozing. Shamol va soy haqida ikki gap tuzing.", 61, "Ko‘piraman, guvullayman"),
    ("Rangdan ishga", "Oq so‘zidan devorni oq rangga bo‘yashni bildiradigan fe’l yasang.", ["Oq sifatiga -la qo‘shaman. Oqla.","Bajarilgan ishni aytish uchun -di va -k qo‘shaman."], "Biz devorni oqladik.", 60, "Namuna: oq + la = oqla"),
    [
        ("«So‘zla» fe’lining asosini yozing.", "so‘z", "So‘z otiga -la qo‘shilgan.", 59, "So‘zlaganda mazmunni ko‘zla"),
        ("«Ko‘maklash»dagi fe’l yasovchini chiziqchasiz yozing.", "lash", "Ko‘mak + lash. Yangi fe’l yordam berishni bildiradi.", 59, "Ko‘maklashgan ish bitar"),
        ("«Toza» so‘zidan -la bilan fe’l yasang.", "tozala", "Toza + la birga yoziladi.", 60, "Namuna: oq + la = oqla"),
        ("Shamol tovushini ifodalagan fe’l qanday yoziladi?", ["guvulladi","guvuladi","guvul ladi"], "-ulla qo‘shimchasida ikkita l bor.", 61, "Ko‘piraman, guvullayman"),
        ("«Guvullayman»ga ohangdosh fe’lni tanlang.", ["shovullayman","aytdim","yozasan"], "Ikkala so‘z oxiridagi -ullayman tovushlari takrorlangan.", 61, "Sho‘x soyday shovullayman"),
    ])

practice(
    "Qo‘shimchaning sherigini topamiz",
    ("Qo‘shimcha ma’noga mos bo‘lsin", "Suvga ehtiyoj sezishni suvsira fe’li bilan aytamiz. Taq etgan tovushni taqilla bilan ifodalaymiz. Suv + sira, taq + illa. Ikkinchi fe’lda ikkita l yoziladi.", 64, "mos so‘zlar toping"),
    ("Sherigini toping", "Bir kartaga soz, shod, bir, viz asoslarini yozing. Ikkinchisiga -lan, -la, -illa, -lash qo‘shimchalarini yozing. Moslarini birlashtirib, hosil bo‘lgan fe’llar bilan gaplar tuzing.", 63, "Sherigini top!"),
    ("Ikki qo‘shimchani ajratamiz", "«Sozlagan» va «ekkan» so‘zlarida qaysi qo‘shimcha yangi fe’l yasagan?", ["Soz + la + gan. Sozla yangi fe’l, -gan zamon shakli.","Ek + kan. Ekning o‘zi fe’l."], "Sozlagan so‘zidagi -la fe’l yasaydi. -gan va -kan zamon shakllaridir.", 62, "ek+kan - ekkan"),
    [
        ("«Suv»ga -sira qo‘shib yozing.", "suvsira", "Suvsira suv ichishga ehtiyojni bildiradi.", 64, "mos so‘zlar toping"),
        ("Eshik tovushi qaysi qatorda to‘g‘ri yozilgan?", ["taqilladi","taqiladi","taqil ladi"], "Taq + illa + di shaklida ikkita l bor.", 64, "mos so‘zlar toping"),
        ("«Shod»ga -lan qo‘shib fe’l yasang.", "shodlan", "Shodlan quvonishni bildiradi.", 63, "Sherigini top!"),
        ("«Bir»ga qaysi qo‘shimcha qo‘shilsa, birga harakat qilish ma’nosidagi fe’l hosil bo‘ladi?", ["-lash","-ning","-lar"], "Bir + lash = birlash.", 63, "yangi so‘z hosil qiling"),
        ("«Ekkan» so‘zida -kan nimani bildiradi?", ["O‘tgan zamon shaklini","Yangi kasb nomini","Ko‘plikni"], "Ek fe’li k bilan tugagani uchun -kan yoziladi.", 62, "ek+kan - ekkan"),
    ])

practice(
    "Nimani, qayerga, qayerdan? Fe’lga mos ot shakli",
    ("Savolni fe’ldan bering", "Kiyimlarni javonga qo‘ydik. Nimani qo‘ydik? Kiyimlarni. Qayerga qo‘ydik? Javonga. Kelishik qo‘shimchalari otlarga qo‘shilib, ularni fe’l bilan bog‘laydi.", 66, "Biz javonga toza kiyimlarni"),
    ("Topishmoq va tahlil", "Tuxum haqidagi topishmoqda pishirsang va pishirmasang so‘zlari yonma-yon keladi. Fe’llarni taqqoslang. «Tuxumni pishirdim» gapida nimani? so‘rog‘iga javob toping.", 65, "Pishirsang osh bo‘lur"),
    ("Kiyimni kiyamiz", "«Ukam oyog‘iga yangi paypoqni …» gapini tugating. Kelishikdagi so‘zlarni fe’l bilan ko‘chiring.", ["Kiyimga mos fe’l kiydi.","Nimani kiydi? Paypoqni. Nimasiga kiydi? Oyog‘iga."], "Paypoqni kiydi, oyog‘iga kiydi.", 66, "Ukam oyog‘iga yangi paypoqni"),
    [
        ("«Kiyimlarni javonga qo‘ydik» gapida nimani? so‘rog‘iga javob yozing.", "kiyimlarni", "Kiyimlar + ni tushum kelishigida.", 66, "Biz javonga toza kiyimlarni"),
        ("«Javonga qo‘ydim»da javonga qaysi kelishikda?", ["Jo‘nalish","Tushum","Chiqish"], "Qayerga? Javonga.", 66, "Biz javonga toza kiyimlarni"),
        ("«Javon… kurtkamni oldim» gapida qayerdan? so‘rog‘iga mos so‘zni yozing.", "javondan", "Qayerdan oldim? Javondan.", 66, "gaplarni davom ettiring"),
        ("«Ukam paypoqni kiydi» gapida paypoqni qaysi so‘zga bog‘langan?", "kiydi", "Nimani kiydi? Paypoqni.", 66, "Ukam oyog‘iga yangi paypoqni"),
        ("Qaysi shakl bo‘lishsiz?", ["pishirmasang","pishirsang","pishirdim"], "Pishir + ma + sa + ng. -ma inkorni bildiradi.", 65, "Pishirsang osh bo‘lur"),
    ])

practice(
    "Gap chegarasini belgilaymiz",
    ("Bir fikr qayerda tugaydi?", "Tugallangan xabardan keyin nuqta, savoldan keyin so‘roq belgisi qo‘ying. Kuchli hayajon undov belgisi bilan ifodalanadi. Yangi gapni bosh harf bilan boshlang.", 67, "Matnda nechta gap bor"),
    ("Eski va yangi telefon", "Eski va yangi telefonni taqqoslang. Bir gapda avval nimalar bo‘lmaganini ayting, keyingi gapda hozirgi imkoniyatni so‘rang. Fe’llar va tinish belgilarini tekshiring.", 70, "qanday farqi bor"),
    ("Ikki gapni ajratish", "«Avval telefon navbatchisi raqamni ulagan hozir raqamni kim teradi» matnini tahrir qiling.", ["Ulagan bilan birinchi xabar tugaydi. Nuqta qo‘yaman.","Hozir so‘zini bosh harfda boshlayman. Kim? deb so‘ralgani uchun oxiriga so‘roq belgisi qo‘yaman."], "Avval telefon navbatchisi raqamni ulagan. Hozir raqamni kim teradi?", 69, "telefon navbatchisidan kerakli"),
    [
        ("«Kartoshkani yuvdik Uni qozonga soldik» matnida nechta gap bor?", ["Ikkita","Bitta","Uchta"], "Yuvdik va soldik bilan ikkita alohida xabar tugaydi.", 67, "Matnda nechta gap bor"),
        ("«Akam o‘rik … oladi» gapiga mos so‘zni tanlang.", ["sharbatini","nonni","palovni"], "O‘rik sharbati mazmunan mos birikma.", 68, "Qavs ichidagi so‘zlardan mosini"),
        ("«Telefonlar qanday farq qiladi» oxiriga qaysi belgi kerak?", ["So‘roq belgisi","Nuqta","Vergul"], "Qanday farq qiladi deb javob so‘ralgan.", 70, "qanday farqi bor"),
        ("Qaysi jumlada kuchli quvonch ifodalangan?", ["Ura, bobom qo‘ng‘iroq qildilar!","Bobom qo‘ng‘iroq qildilarmi?","Bobom telefon oldilar."], "Ura so‘zi va undov belgisi quvonchni bildiradi.", 70, "Fikringizni batafsil ayting"),
        ("Ikki gap qaysi qatorda to‘g‘ri ajratilgan?", ["Un oldik. Non yopdik.","Un oldik. non yopdik.","Un oldik Non yopdik."], "Xabar tugagach nuqta qo‘yiladi va yangi gap bosh harf bilan boshlanadi.", 67, "Matnda nechta gap bor"),
    ])

sys.exit(finish())
