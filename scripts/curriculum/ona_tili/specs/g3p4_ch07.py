"""3-sinf, 4-qism: matn yozish, bayon va yakuniy takrorlash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g3-p4", 7, "Matn yozish, nazorat va yakuniy takrorlash",
      "grade3/g3p4-ch07-matn-va-yakuniy-takrorlash.json", first=25)

HIKOYA = "Rasm asosida reja tuzib, qisqa hikoya yozing"
XOTIRA = "Xotira va qadrlash kunini qanday o‘tkazishingiz haqida matn yozing"
REJA = "Matnga mos reja tuzing. Quloqchinni qachon ishlatasiz"
XAZINA = "Asalari nega xazina"
BOLAK = "Sarg‘aygan barglar yerga to‘kildi"
DIKTANT = "Nazorat shakli: Diktant. Erta bahor tongi"
BAYON = "Muniraning iltimosi. 2.. Muniraning otasiga javobi"
TARKIB = "Asosdosh so‘zlar qatorini toping"


def practice(title, definition, activity, example, questions, figure=None):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        art = figure["id"] if figure and "Rasm" in prompt else None
        if isinstance(answer, str):
            assessments.append(txt(prompt, answer, [feedback], page, quote, fig=art))
        else:
            assessments.append(ch(prompt, answer, [feedback], page, quote, fig=art))
    figures = [figure] if figure else []
    lesson(title, figures=figures, cards=[rule(*definition), card(*activity)],
           examples=[ex(*example, fig=figure["id"] if figure else None)], qs=assessments)


practice(
    "Reja asosida hikoya: obodonlashtirish va xotira",
    ("Voqeani rejalash", "Rejaga ishning boshlanishi, asosiy voqea va natijani kiriting. Har band uchun bir yoki ikki gap yozing.", 73, HIKOYA),
    ("Xotira haqida yozish", "Xotira va qadrlash kunini kuzatgan yoki tasavvur qilgan voqea orqali tasvirlang. Qayerda bo‘lganingizni, nima qilganingizni va kimni yodga olganingizni yozing.", 71, XOTIRA),
    ("Ko‘chat ekish", "Tasvirdagi voqeaga uch bandli reja va qisqa hikoya tuzing.",
     ["Bolalar qayerda ekanini aniqlang.", "Qilayotgan ishlarini, keyin ishning natijasini ayting."],
     "Reja: maktab hovlisi, ko‘chat ekish, niholga g‘amxo‘rlik. Bolalar hovlida nihol ekishdi. Ular niholga suv quyishdi.",
     73, HIKOYA),
    [
        ("Rasmda bolalar qaysi ishni bajarishyapti?", ["nihol ekishyapti va sug‘orishyapti", "sinfda diktant yozishyapti", "hovlida koptok tepishyapti"], "Ko‘chat, kurak va suv idishi ekish ishlarini ko‘rsatadi.", 73, HIKOYA),
        ("Rasm uchun qaysi sarlavha mos?", ["Hovlidagi nihollar", "Kutubxonadagi daftarlar", "Tog‘ga sayr"], "Sarlavha tasvirdagi asosiy voqeaga mos.", 73, HIKOYA),
        ("Xotira kuniga bag‘ishlangan yozuvda joyni qaysi gap aniq aytadi?", ["Biz Xotira xiyoboniga bordik.", "Men o‘sha kuni ko‘p o‘yladim.", "U yer juda chiroyli edi."], "Xotira xiyoboni voqea joyini aniq ko‘rsatadi.", 72, "Xotira xiyobonini borib ko‘rganmisiz"),
        ("Qaysi reja voqeani boshidan oxirigacha tartibli bayon qiladi?", ["nihollarni olib kelish, ekish, sug‘orish", "sug‘orish, nihollarni olib kelish, ekish", "ekilgan daraxt, kechagi telefon, nonushta"], "Reja bajarilgan amallarni tartib bilan beradi.", 73, HIKOYA),
        ("«Biz ajdodlarimizni yodga oldik» gapida ega qaysi?", "biz", "Kim yodga oldi? Biz.", 71, "Vatan ozodligi va mustaqilligi uchun jonini fido etgan ajdodlar"),
    ],
    figure=pic("ona-tili/3-sinf-4-qism/p073-kochat-ekish.webp", 73, "12,325,403,546", raw=True),
)

practice(
    "Matn ustida ishlash: reja va dalil",
    ("Bo‘limlarga ajrating", "Har bo‘limda nima haqida gap ketayotganini ayting. Rejaga shu fikrlarni qisqa bandlar qilib yozing.", 74, REJA),
    ("Fikrni sabab bilan asoslang", "«Nega?» savoliga javob beradigan misol keltiring. «Xazina» so‘zi bu mavzuda juda qadrli yoki foydali narsani anglatadi.", 76, "Asalari nega xazina?"),
    ("Bitta fikr va sabab", "«Asalari xazina» fikrini asoslang.",
     ["Asalarining foydasi nimada ekanini o‘ylang.", "Fikrni aniq misol bilan to‘ldiring."],
     "Asalari qadrli, chunki u asal tayyorlaydi va o‘simliklarning changlanishiga yordam beradi.", 76, XAZINA),
    [
        ("Quloqchin ishlatish haqidagi matnning boshlanishiga qaysi reja bandi mos?", ["Quloqchin nima uchun ishlatiladi?", "Bolalar nechta nihol ekdi?", "Qishki qushlar qayerda yashaydi?"], "Matn quloqchindan foydalanish sabablarini aytib boshlaydi.", 74, "Quloqchinlar nimaga kerak"),
        ("«Tovuq xazina» fikrini matn qanday asoslaydi?", ["Uning go‘shti va tuxumi foydali.", "U har doim daraxtda yashaydi.", "U asal tayyorlaydi."], "Matn tovuqning ikki foydasini keltiradi.", 75, "Uning go‘shti ham, tuxumi ham foydali"),
        ("«O‘rmon ham xazina» fikrini qaysi sabab asoslaydi?", ["U ko‘plab jonivorlar uchun yashash joyi.", "O‘rmon so‘zi oltita harfdan iborat.", "O‘rmon so‘zini eshitganman."], "Birinchi sabab o‘rmonning jonivorlarga foydasini tushuntiradi.", 76, "xazinami? Nega?"),
        ("Dalil keltirishda qaysi savol yordam beradi?", ["Nega bu fikrga keldingiz?", "Gapni qaysi qalam bilan yozdingiz?", "Sarlavha nechta harfdan iborat?"], "Nega? savoli sababni aniq aytishga yordam beradi.", 76, "Sizningcha, sigir nima uchun xazina deyiladi"),
        ("Qaysi band matn tuzishda rejaning ishini bajaradi?", ["Asalarining tabiatga foydasi", "Bir nechta aloqasiz gap", "Barcha so‘zlarning alifbo bo‘yicha ro‘yxati"], "Reja bandi matndagi bitta asosiy fikrga nom beradi.", 74, REJA),
    ],
)

practice(
    "Yil takrori: so‘z turkumlari, gap bo‘laklari va qo‘shimchalar",
    ("Savol va ma’no", "So‘roq orqali fe’lni, otni, sifatni va sonni ajrating. So‘zning gapda nimani bildirayotganiga ham qarang.", 80, "ot, sifat, fe‘l, son"),
    ("Gapni tahlil qilish", "Avval ega bilan kesimni toping. Keyin ularga savol berib, bog‘langan ikkinchi darajali bo‘laklarni aniqlang.", 78, BOLAK),
    ("Ega, kesim va tafsilot", "«Sarg‘aygan barglar yerga to‘kildi» gapini tahlil qiling.",
     ["Nimalar? Barglar. Nima qildi? To‘kildi.", "Qanday barglar? Sarg‘aygan. Qayerga to‘kildi? Yerga."],
     "ega: barglar; kesim: to‘kildi; ikkinchi darajali bo‘laklar: sarg‘aygan, yerga.", 78, BOLAK),
    [
        ("Faqat harakatni bildirgan so‘zlardan tuzilgan qatorni toping.", ["o‘qidi, yozdi", "pushti, oq", "bog‘bon, duradgor"], "O‘qidi va yozdi ish-harakatni bildiradi.", 77, "Harakatni bildirgan so‘zlarni toping"),
        ("Qaysi sifatlar maza-ta’mni bildiradi?", ["shirin, nordon", "oq, pushti", "baland, katta"], "Shirin va nordon ta’mni ifodalaydi.", 78, "shirin, nordon"),
        ("«Sarg‘aygan barglar yerga to‘kildi» gapida yo‘nalishni bildirgan so‘z qaysi?", ["yerga", "to‘kildi", "sarg‘aygan"], "Qayerga to‘kildi? Yerga.", 78, BOLAK),
        ("«Qog‘oz… turi» birikmasiga qaysi qo‘shimcha mos?", ["-ning", "-dan", "-li"], "Nimaning turi? Qog‘ozning turi.", 79, "Hozirgi kunda qog‘oz"),
        ("«Vatandosh»dagi so‘z yasovchini yozing.", "-dosh", "Vatan + -dosh shaxsni bildiruvchi yangi ot yasaydi.", 79, "vatandosh, rejali"),
    ],
)

practice(
    "Yozma nazoratga tayyorgarlik: diktant va bayon",
    ("Diktantni tekshiring", "Biror kishi gapni o‘qib bersin. Eshitganingizni yozib, bosh harflar, tutuq belgisi va gap oxiridagi belgilarni tekshiring.", 81, DIKTANT),
    ("Bayon rejasi", "Matndan voqeaning uch muhim qadamini tanlang. Har bandni o‘z so‘zlaringiz bilan kengaytiring.", 84, BAYON),
    ("Tasvirni gapga aylantirish", "Oila uyda nima bilan bandligini ikki gapda tasvirlang va bosh bo‘laklarni tahlil qiling.",
     ["Kim nima qilayotganini aniqlang.", "Har gapdagi egani bitta, kesimni ikkita chiziq bilan belgilang."],
     "Bola gilamni supurdi. Qiz o‘yinchoqlarni yig‘di. Egalar: bola, qiz. Kesimlar: supurdi, yig‘di.",
     82, "Rasm asosida matn tuzing. Gaplardagi bosh bolaklarning tagiga chizing"),
    [
        ("Rasmda o‘g‘il bola nima qilyapti?", ["supuryapti", "ko‘chat ekyapti", "kitob o‘qiyapti"], "Bolaning qo‘lida supurgi bor va u gilamni supuryapti.", 82, "Rasm asosida matn tuzing"),
        ("«Bola gilamni supurdi» gapining egasini yozing.", "bola", "Kim supurdi? Bola.", 82, "Gaplardagi bosh bolaklarning tagiga chizing"),
        ("«Osmonda bulut ko‘rinmaydi» gapida diktantda qaysi tinish belgisi kerak?", [".", "?", ","], "Gap xabar bildiradi va nuqta bilan tugaydi.", 81, "Osmonda bulut ko‘rinmaydi"),
        ("Munira otasidan nimani so‘ragan?", ["bir tup pushti atirgul ko‘chatini", "yangi daftarni", "maktab kalitini"], "Birinchi bandda Muniraning ko‘chat so‘rab qilgan iltimosi bayon qilinadi.", 84, "bir tup pushti atirgul ko‘chatini berishini iltimos qildi"),
        ("Qaysi usul bayon uchun mos?", ["Voqeani reja bo‘yicha o‘z so‘zlaringiz bilan yozing.", "Matndan faqat birinchi so‘zni oling.", "Voqealarni aloqasiz tartibda yozing."], "Bayonda asosiy voqea tartibi saqlanadi.", 84, BAYON),
    ],
    figure=pic("ona-tili/3-sinf-4-qism/p082-oila-hamkorligi.webp", 82, "63,125,313,248", raw=True),
)

practice(
    "Yil takrori: birlik va ko‘plik, yasama ot va asosdosh so‘zlar",
    ("Asosdosh so‘zlar", "Asosdosh so‘zlarning ma’nosi umumiy asos orqali bog‘lanadi: do‘st, do‘stlik, do‘stona.", 86, "do‘st, do‘stlik, do‘stona"),
    ("Otning shaklini tekshiring", "-lar ko‘plikni bildiradi. -chi kabi yasovchi qo‘shimcha yangi ot yasaydi. Gulchi bitta kasb egasini, gulchilar uning ko‘plik shaklini bildiradi.", 85, "oftob B) o‘qituvchilar D) bulbul E) gulchi"),
    ("Bir so‘zda ikkita vazifa", "«Gulchilar» so‘zini tarkibiga ajrating.",
     ["Gul + -chi — kasb nomi.", "-lar uni ko‘plikka aylantiradi."],
     "gul + -chi + -lar", 85, "oftob B) o‘qituvchilar D) bulbul E) gulchi"),
    [
        ("Qaysi ot ko‘plikda?", ["o‘qituvchilar", "oftob", "bulbul"], "-lar o‘qituvchi otini ko‘plikka aylantirgan.", 85, "Qaysi so‘z ko‘plikda berilgan"),
        ("«Yettinchi» qaysi turga kiradi?", ["tartib son", "sanoq son", "ot"], "Yettinchi nechanchi? so‘rog‘iga javob beradi.", 85, "Tartib sonni toping"),
        ("«Do‘stlik» va «do‘stona» uchun umumiy asos qaysi?", "do‘st", "Ikkala so‘z ham do‘st asosidan yasalgan.", 86, "do‘st, do‘stlik, do‘stona"),
        ("Qaysi qatorda har ikki so‘z asosdosh?", ["gul, gulchi", "sirli, mazali", "doktor, shifokor"], "Gul ikkala so‘zga shakl va ma’no jihatdan umumiy qism.", 86, TARKIB),
        ("Gapning bosh bo‘laklari qaysilar?", ["ega va kesim", "barcha ikkinchi darajali bo‘laklar", "so‘z yasovchi qo‘shimchalar"], "Ega va kesim gapning asosini tashkil qiladi.", 86, "Gapning bosh bo‘laklari qaysilar"),
    ],
)

sys.exit(finish())
