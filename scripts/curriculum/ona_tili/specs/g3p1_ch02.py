"""3-sinf, 1-qism: nutq va gap turlari bo‘yicha amaliy mashqlar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g3-p1", 2, "Nutq, gap turlari va tinish belgilari",
      "grade3/g3p1-ch02-nutq-va-gap-mashqlari.json", first=5)

FIKR = "Har bir gap biror tugallangan fikrni ifodalaydi"
BOGLANISH = "Gapdagi so‘zlar ma‘no jihatdan bir-biriga bog‘liq bo‘ladi"
BOSH_HARF = "Yozuvda har bir gapning birinchi so‘zi bosh harf bilan boshlanadi"

lesson(
    "Nutq: tugallangan fikr va bog‘langan gaplar",
    cards=[
        rule("Tugallangan fikr", "Gap tugallangan fikrni bildiradi. So‘zlar ma’no jihatdan bog‘lanib, gap tuzadi.", 11, FIKR),
        card("Hikoya tuzish", "Bir mavzuni tanlang. Har bir fikrni alohida gapda ayting. Gaplarni bir-biriga mazmunan bog‘lang.", 11, "mavzusida kichik hikoya tuzing va yozing"),
    ],
    examples=[
        ex("So‘zlardan gap", "«Bizning», «sport maydonchasi», «mahallamizda», «bor» so‘zlaridan gap tuzing.",
           ["Gap kimning mahallasi haqida ekanini aniqlaymiz.", "Qayerda nima borligini ifodalaymiz."],
           "Bizning mahallamizda sport maydonchasi bor.", 12, "Mahallamizda sport maydonchasi bor"),
    ],
    qs=[
        ch("Qaysi qatorda tugallangan fikr bor?", ["Bolalar futbol o‘ynaydi.", "Futbol maydonida", "Mahallamizdagi katta"], ["Birinchi qatorda bolalar nima qilayotgani to‘liq aytilgan."], 11, FIKR),
        ch("«Mahallamizda sport maydonchasi bor.» gapidan keyin qaysi gap mos keladi?", ["U yerda futbol o‘ynaymiz.", "Daraxt kuzda barg to‘kadi.", "Choynak oshxonada turibdi."], ["U yerda so‘zlari oldingi gapdagi maydonchaga ishora qiladi."], 12, "U yerda o‘rtoqlarim bilan maza qilib futbol o‘ynaymiz"),
        ch("«Bizning oilamiz» mavzusiga qaysi gap mos?", ["Dam olish kuni oilamiz bilan sayr qilamiz.", "Yer Quyosh atrofida aylanadi.", "Do‘konda qalamlar sotiladi."], ["Bu gap oilaning birgalikdagi mashg‘ulotini tasvirlaydi."], 11, "mavzusida kichik hikoya tuzing va yozing"),
        ch("Qaysi gapdagi so‘zlar mazmunan bog‘langan?", ["Men sport maydonida yugurdim.", "Men sport maydonida qalam.", "Men maydonida va sport."], ["Kim, qayerda va nima qilgani o‘zaro mos."], 11, BOGLANISH),
        ch("Matnga sarlavha tanlashda nimaga qaraysiz?", ["Matnning asosiy mavzusiga", "Faqat birinchi so‘ziga", "Gaplarning uzunligiga"], ["Sarlavha matnda nima haqida gap borishini bildiradi."], 12, "Matnga sarlavha qo‘yib, ko‘chiring"),
    ],
)

lesson(
    "Gap va uning turlari: maqsad va tinish belgisi",
    cards=[
        rule("Gap qanday boshlanadi?", "Yozuvda gapning birinchi so‘zi bosh harfdan boshlanadi.", 46, BOSH_HARF),
        card("Gap nima maqsadda aytiladi?", "Darak gap xabar beradi. So‘roq gap savol beradi. Buyruq gap biror ishni bajarishni so‘raydi yoki buyuradi.", 47, "darak, so‘roq va buyruq gaplardan foydalaning"),
    ],
    examples=[
        ex("Bir mavzudagi uch gap", "Kutubxona haqida xabar, savol va iltimos ayting.",
           ["Xabar bering, so‘ng savol tuzing.", "Iltimos orqali bajariladigan ishni ayting."],
           "Kutubxona ochiq. Kutubxona qachon yopiladi? Iltimos, kitobni qaytaring.", 47, "darak, so‘roq va buyruq gaplardan foydalaning"),
    ],
    qs=[
        ch("Qaysi gap xabar bildiradi?", ["Bugun kutubxona ochiq.", "Kutubxona ochiqmi?", "Kitobni olib keling."], ["Darak gap kutubxonaning holati haqida xabar beradi."], 47, "darak, so‘roq va buyruq gaplardan foydalaning"),
        ch("«Uy vazifasini bajardingizmi» oxiriga qaysi belgi qo‘yiladi?", ["?", ".", "!"], ["Gap savol berayotgani uchun so‘roq belgisi kerak."], 46, "nechta gapga so‘roq belgisi"),
        ch("Qaysi gap biror ishni bajarishni so‘raydi?", ["Daftaringizni oching.", "Daftarim shu yerda.", "Daftar qayerda?"], ["Oching — bajarish so‘ralgan ish."], 47, "darak, so‘roq va buyruq gaplardan foydalaning"),
        ch("Qaysi gap to‘g‘ri boshlangan?", ["Gulrux kitob o‘qidi.", "gulrux Kitob o‘qidi.", "gulrux kitob o‘qidi."], ["Gap bosh harf bilan boshlanadi."], 46, BOSH_HARF),
        ch("«Hikoya juda qiziq edi.» gapining oxirida nima bor?", ["nuqta", "undov belgisi", "so‘roq belgisi"], ["Xabar mazmunidagi gap nuqta bilan tugagan."], 46, "Matnda nechta gapga nuqta"),
    ],
)

lesson(
    "So‘roq gapni mustahkamlash: savol tuzish",
    cards=[
        rule("Ma’lumot so‘rash", "So‘roq gap javob kutadigan gapdir. Yozuvda uning oxiriga so‘roq belgisi qo‘yiladi.", 61, "Sizning kun tartibingiz qanday?"),
        card("Savolning maqsadi", "Nimani bilmoqchi bo‘lsangiz, o‘sha joyga mos so‘roq so‘zini qo‘ying. Vaqt uchun qachon?, narsa uchun nima?, belgi yoki usul uchun qanday? so‘raladi.", 62, "foydali jihatlarini bilasiz?"),
    ],
    examples=[
        ex("Tavsiyadan savol tuzish", "«Kattalarga salom ber.» gapini so‘roq gapga aylantiring.",
           ["Kimga salom berishni so‘ramoqchimiz.", "Kattalarga o‘rniga kimga so‘zini ishlatamiz."],
           "Kimga salom berish kerak?", 63, "Ularni so‘roq gaplarga aylantiring"),
    ],
    qs=[
        ch("Qaysi gap kun tartibi haqida savol beradi?", ["Kun tartibingiz qanday?", "Men vaqtida uyg‘onaman.", "Vaqtida uyg‘oning."], ["Qanday so‘zi kun tartibi haqida ma’lumot so‘raydi."], 61, "Sizning kun tartibingiz qanday?"),
        ch("Badantarbiya vaqtini bilish uchun qaysi savolni berasiz?", ["Qachon badantarbiya qilasiz?", "Kim badantarbiya qiladi?", "Nega badantarbiya qilasiz?"], ["Qachon savoli vaqtni so‘raydi."], 63, "Tongda jismoniy mashqlar uchun 10 daqiqa vaqt ajrating"),
        ch("«Kitobni qanday tanlaysiz» gapiga qaysi belgini qo‘yasiz?", ["?", ".", "!"], ["Gap kitob tanlash usulini so‘raydi."], 65, "kitobni qanday qilib to‘g‘ri tanlash mumkin?"),
        ch("«Kitobni o‘qi.» gapini ma’nosiga mos savolga aylantiring.", ["Qaysi kitobni o‘qish kerak?", "Kitob o‘qildi.", "Kitobni tez o‘qi!"], ["Savol qaysi kitobni tanlashni aniqlaydi."], 65, "Avval qaysi kitobni o‘qish kerakligini-chi?"),
        ch("Qaysi gapga «Ha, bilaman» deb javob bersa bo‘ladi?", ["Badantarbiyaning foydasini bilasizmi?", "Badantarbiya qachon boshlanadi?", "Badantarbiya qilishni boshlang."], ["Bilasizmi? savoliga ha yoki yo‘q deb javob berish mumkin."], 63, "juda zarur ekanini bilasizmi?"),
    ],
)

lesson(
    "His-hayajon gaplar: matnda undov belgisini tanlash",
    cards=[
        rule("Kuchli his", "Gap quvonch, hayrat yoki xavotir kabi kuchli his bilan aytilsa, oxiriga undov belgisi qo‘yiladi.", 69, "Buni men qilaman! Men boraman!"),
        card("Matndagi belgilar", "Belgini gapning maqsadi va ohangiga qarab tanlang. Tinch xabar nuqta, savol so‘roq, kuchli his bilan aytilgan gap undov bilan tugashi mumkin.", 71, "Nima uchun oxirgi gapda undov belgisi qo‘yilganini tushuntiring"),
    ],
    examples=[
        ex("Bir voqea, ikki ohang", "«Bu Sharlotta» gapi hayrat bilan aytilgan bo‘lsa, qanday yoziladi?",
           ["Gapiruvchi Sharlottani ko‘rib hayron bo‘ldi.", "Hayratni yozuvda undov bilan ko‘rsatamiz."],
           "Bu Sharlotta!", 69, "Bu Sharlotta!"),
    ],
    qs=[
        ch("«Voy, qanday ajoyib sovg‘a» gapiga qaysi belgi mos?", ["!", "?", ","], ["Kuchli quvonch undov belgisi bilan beriladi."], 69, "Buni men qilaman! Men boraman!"),
        ch("«Nodira, kutubxonada shug‘ullanamizmi» gapining oxiriga nima qo‘yiladi?", ["?", "!", ","], ["Gapda birga shug‘ullanish haqida savol berilgan."], 71, "darsdan keyin kutubxonada shug‘ullanamizmi?"),
        ch("Qaysi gap kuchli hayajon bilan aytilgan?", ["Qarang, kitobimiz topildi!", "Kitob stol ustida.", "Kitob qayerda?"], ["Qarang va undov belgisi hayajonli ohangni ko‘rsatadi."], 69, "Qandaydir ko‘ngilsiz hodisa ro‘y bergan!"),
        ch("«Sharlotta yolg‘iz keldi» gapi tinch xabar bo‘lsa, qaysi belgi mos?", [".", "?", "!"], ["Sokin xabar nuqta bilan tugaydi."], 69, "U yolg‘iz kelgani aniq."),
        ch("«Buni men qilaman!» gapidagi undov nimani ko‘rsatadi?", ["so‘zlovchi fikrini kuchli ohangda aytganini", "so‘zlovchi savol berganini", "gap hali tugamaganini"], ["Undov belgi gapning kuchli ohangini ifodalaydi."], 69, "Buni men qilaman! Men boraman!"),
    ],
)

sys.exit(finish())
