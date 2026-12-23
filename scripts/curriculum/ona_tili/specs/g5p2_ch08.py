"""5-sinf, 2-qism. San’atkor bilan suhbat va radionutq."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 8, "San’atkor bilan suhbat va radionutq",
      "grade5/g5p2-ch08-sanatkor.json", first=39)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "San’at atamalari lug‘ati",
    ("Atamani izohlash", "Lug‘atda atamani to‘g‘ri yozib, uning asosiy belgisini tushuntiring. Kasb egasini nima ish qilishi orqali taniting.", 37, "qisqa atamalar lug‘atini"),
    ("Cholg‘ular", "Rubob, do‘mbira, pianino nomlarini yozing. Musiqa sohasidan yana uch atama tanlab, lug‘at tuzing.", 36, "rubop rubob pianino"),
    ("Kasblarni ajrating", "Bastakor va dirijyorning vazifasi bir xilmi?", ["Kuy yaratishni ijroni boshqarishdan ajrating.","Har vazifaga mos nomni toping."], "Bastakor kuy yaratadi, dirijyor ijro uyg‘unligini ta’minlaydi.", 37, "musiqa bastalaydi"),
    [
        ("Cholg‘u nomini tanlang.", ["rubob","rubop","ro‘bop"], "Oxirida b yoziladi.", 36, "rubop rubob pianino"),
        ("Qaysi yozuv to‘g‘ri?", ["do‘mbira","do‘mbara","do‘nbira"], "Ikkinchi bo‘g‘inda i yoziladi.", 36, "rubop rubob pianino"),
        ("Doston kuylovchi kim?", "baxshi", "Baxshi doston ijrochisidir.", 37, "musiqa bastalaydi"),
        ("Orkestr ijrosini kim boshqaradi?", ["Dirijyor","Adib","Kulol"], "Dirijyor ijrochilarni uyg‘unlashtiradi.", 37, "musiqa bastalaydi"),
        ("“Adib”ga mos lug‘at izohi qaysi?", ["Badiiy asar yozuvchi","Sopol buyum yasovchi","Kuy ijrosini boshqaruvchi"], "Adib so‘z san’ati bilan shug‘ullanadi.", 37, "qisqa atamalar lug‘atini"),
    ])

practice(
    "Sirk va teatr tomoshasi",
    ("Qiyoslash", "Ikki tomoshani bir belgi asosida qiyoslang. Dorboz muvozanat saqlash mahoratini, teatr aktyori esa qahramon xarakterini ko‘rsatadi.", 40, "Sirkda qanday tomoshalar"),
    ("Uch tayanch so‘z", "Bir oilaning bir necha avlodi dorboz ekanini tasavvur qiling. Sulola, mashq va muvozanat so‘zlarini bog‘lab ikki gap tuzing.", 38, "mashq sulola muvozanat"),
    ("Niqob vazifasi", "Qadimgi sahnada quvnoq va g‘amgin qahramon qanday ajratilgan?", ["Niqobning yuz ifodasini kuzating.","Uni qahramon holatiga bog‘lang."], "Niqob tomoshabinga obrazning kayfiyatini anglatgan.", 39, "Ilgari teatr aktyorlari"),
    [
        ("Dorda yurishda nima saqlanadi?", "muvozanat", "Dorboz ikki tomonga og‘ib ketmaslikka intiladi.", 38, "mashq sulola muvozanat"),
        ("Bir avloddan tarqalgan dorbozlar oilasini qaysi so‘z ifodalaydi?", ["Sulola","Tomoshabin","Sahna"], "Sulola avlodlar bog‘liqligini bildiradi.", 38, "mashq sulola muvozanat"),
        ("Niqobning matndagi vazifasi nima?", ["Obrazni anglatish","Chiroqni berkitish","Musiqani kuchaytirish"], "Niqob qahramon xususiyatini ko‘rsatgan.", 39, "Ilgari teatr aktyorlari"),
        ("Qaysi juftlikda tomoshalar ijrochi bo‘yicha qiyoslangan?", ["Dorboz va aktyor","Dor va zal","Aktyor va chipta"], "Ikkalasi ham tomosha ko‘rsatadi.", 40, "Sirkda qanday tomoshalar"),
        ("“U har kuni ... qiladi” gapiga mahoratni oshiruvchi amalni qo‘ying.", "mashq", "Takroriy mashq mahoratni oshiradi.", 38, "mashq sulola muvozanat"),
    ])

practice(
    "Sahna ortidagi vazifalar",
    ("Hukmni tekshirish", "Kim nima qilganini ajrating. Rejissyor rollarni taqsimlaydi, aktyor rol o‘ynaydi, sahna bezaklari va liboslar chizmasini musavvir tayyorlaydi.", 41, "rollarni taqsimlab"),
    ("Tahrir", "“Saxnada qaxramon ko‘rindi” gapini tuzating. Teatrga borishning to‘rtta foydasini yozib, x va h qatnashgan so‘zlarni tekshiring.", 43, "sahna saxna mehnat"),
    ("Ikki xato", "“Xavo ochildi, qaxramon keldi”ni tuzating.", ["Havo so‘zi h bilan boshlanadi.","Qahramon so‘zida ham h bor."], "Havo ochildi, qahramon keldi.", 42, "xavo - havo qaxramon"),
    [
        ("Rollarni kim taqsimlaydi?", ["Rejissyor","Tomoshabin","Chiroq ustasi"], "Spektakl tayyorgarligini rejissyor boshqaradi.", 41, "rollarni taqsimlab"),
        ("Libos chizmasini kim yaratadi?", ["Musavvir","Nazoratchi","Jonglyor"], "Chizma yaratish tasviriy san’atga oid.", 41, "rollarni taqsimlab"),
        ("“Saxna”ni to‘g‘rilang.", "sahna", "Bu so‘zda h yoziladi.", 43, "sahna saxna mehnat"),
        ("Qaysi qatorda ikki so‘z ham to‘g‘ri?", ["xizmat, mehnat","hizmat, mehnat","xizmat, mexnat"], "Xizmat x bilan, mehnat h bilan yoziladi.", 43, "sahna saxna mehnat"),
        ("“Qa...ramon”ni to‘liq yozing.", "qahramon", "Birinchi bo‘g‘in h bilan tugaydi.", 42, "xavo - havo qaxramon"),
    ])

practice(
    "“Sehrli qalpoqcha” haqida intervyu",
    ("Ochiq savol", "“Qanday?” yoki “Nega?” bilan tuzilgan savol suhbatdoshni fikrini tushuntirishga undaydi. Bir savolda bitta mavzuga e’tibor bering.", 46, "Intervyuga mos savollar"),
    ("Ijod yo‘li", "Suhbatdosh yoshligida hikoya va ssenariy yozgan, aktyorlikni orzu qilgan. Keyin rejissyorlikni o‘rgangan. Har davrga bittadan savol tuzing.", 45, "kichik-kichik ssenariylar"),
    ("Xabarni tekshiring", "“Kitobdagi hamma voqea filmga kirgan” deyish mumkinmi?", ["Suhbatdosh filmda yoritilmagan joylar ko‘pligini aytadi.","“Hamma” so‘zini o‘zgartiring."], "Asardagi ayrim voqealar filmga kirmagan.", 44, "Asarning filmda yoritilmagan"),
    [
        ("Filmga nima asos bo‘lgan?", ["Xudoyberdi To‘xtaboyev asari","Sirk dasturi","Xalq maqoli"], "Suhbatda yozuvchining asari tilga olinadi.", 44, "Asarning filmda yoritilmagan"),
        ("Suhbatdosh avval qaysi kasbni orzu qilgan?", ["Aktyorlik","Dirijyorlik","Kulolchilik"], "Rejissyorlikka qiziqish keyin paydo bo‘lgan.", 45, "kichik-kichik ssenariylar"),
        ("Yoshlikdagi ijodiga nima dalil?", ["Hikoya yozgani","Imtihon topshirgani","Kino ko‘rgani"], "Hikoya yozish ijodiy ish.", 45, "kichik-kichik ssenariylar"),
        ("Qaysi savol batafsil izoh so‘raydi?", ["Rolga qanday tayyorlandingiz?","Rol o‘ynadingizmi?","Film tugadimi?"], "“Qanday” jarayonni bayon qilishga undaydi.", 46, "Intervyuga mos savollar"),
        ("“Hamma voqea aks etgan” degan fikrni nima rad etadi?", ["Ayrim joylar yoritilmagani","Filmning nomi","Aktyorning bolaligi"], "Dalil aynan voqealar qamroviga tegishli.", 44, "Asarning filmda yoritilmagan"),
    ])

practice(
    "Rejissyor bo‘lsam va paronimlar",
    ("Yaqin talaffuz", "Amr buyruqni, amir hukmdorni bildiradi. Birgina i tovushi so‘z ma’nosini o‘zgartiradi.", 47, "amr- amir buyruq"),
    ("Ijodiy javob", "Sehrli qalpoqchangiz bo‘lsa, undan kimga yordam berish uchun foydalanardingiz? Film nomini tanlab, tanlov sababini yozing.", 47, "Qanday mavzularda kino"),
    ("Ikki so‘zni qo‘llash", "“... yangi ko‘prik qurishga ... berdi”ni to‘ldiring.", ["Birinchi o‘rin kishini bildiradi.","Ikkinchi o‘rin buyruqni anglatadi."], "Amir yangi ko‘prik qurishga amr berdi.", 47, "amr- amir buyruq"),
    [
        ("Buyruq ma’nosidagi so‘zni yozing.", "amr", "Bu so‘zda i harfi yo‘q.", 47, "amr- amir buyruq"),
        ("Hukmdorni bildiruvchi so‘zni yozing.", "amir", "Amir so‘zida i bor.", 47, "amr- amir buyruq"),
        ("Yozuvchini bildirgan so‘zni tanlang.", ["adib","adip","amir"], "Adib badiiy asar yaratadi.", 47, "amr- amir buyruq"),
        ("Film mavzusini asoslash uchun qaysi savolga javob beriladi?", ["Nega shu mavzuni tanladim?","Film necha daqiqa?","Bugun qaysi kun?"], "Sabab tanlovni tushuntiradi.", 47, "Qanday mavzularda kino"),
        ("“El koriga yaramoq” nimani anglatadi?", ["Xalqqa naf keltirmoq","Yolg‘iz qolmoq","Sayr qilmoq"], "Elga foydali ish qilish nazarda tutiladi.", 47, "Sizningcha, el koriga"),
    ])

sys.exit(finish())
