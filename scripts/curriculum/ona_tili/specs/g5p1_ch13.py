"""5-sinf, 1-qism. O‘rtog‘imga yondaftarcha va bob takrori."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 13, "O‘rtog‘imga yondaftarcha va bob takrori",
      "grade5/g5p1-ch13-ortogimga-yondaftarcha.json", first=60)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Sheva, hikoya va suhbat odobi",
    ("Mahalliy so‘zni izohlang", "Shevaga xos so‘z yoniga uning adabiy muqobili va tushuntirishini yozing. Masalan, shoti — narvon, yuqoriga chiqish uchun pog‘onali moslama. Oila a’zolaringizdan so‘rab, o‘nta shunday misol yig‘ing.", 98, "adabiy tildagi muqobili"),
    ("O‘rtog‘imga yondaftarcha. 1-bosqich", "Yondaftarcha tayyorlang. Birinchi sahifaga besh tavsiya yozing. Salomlashish, tinglash, savol berish, minnatdorlik va xayrlashishni qamrab oling. Har bir tavsiyani bajarish mumkin bo‘lgan aniq ish bilan ifodalang.", 100, "kundalik muloqotda amal qilish"),
    ("Ikki qahramonni qiyoslash", "Bahromboy va maymuncha kattalardan nimani o‘rgandi?", ["Ikkalasiga ham katta kishi muomala sabog‘ini beradi.","Bahromboy va’dani bajarishni, maymuncha iborani tushunishni o‘rganadi."], "Umumiy mavzu tarbiya. Farqi birida gap va ish, ikkinchisida so‘z va ma’no qiyoslangan.", 99, "hikoyalarining o‘xshash"),
    [
        ("Shoti so‘zining darslikda keltirilgan adabiy muqobilini yozing.", "narvon", "Pog‘onali moslama narvon deyiladi.", 98, "adabiy tildagi muqobili"),
        ("«Sen yordam berding» gapini -mi yordamida savolga aylantiring.", ["Sen yordam berdingmi?","Sen yordam berding.","Sen yordam ber!"], "-mi fe’lga qo‘shib yoziladi. Oxiriga so‘roq belgisi qo‘yiladi.", 100, "Darak gaptarni so‘roq gaplarga"),
        ("Maymunchaning xatosi nimada edi?", ["Iborani so‘zma-so‘z tushundi.","Va’dasini bajarmadi.","Boshqani kuttirdi."], "U qo‘li rostdan ham gul bo‘lib qolishini o‘yladi.", 99, "hikoyalarining o‘xshash"),
        ("«U nima dedi?» gapidagi so‘roq so‘zini yozing.", "nima", "Nima mazmunni bilish uchun ishlatilgan.", 100, "Darak gaptarni so‘roq gaplarga"),
        ("Qaysi tavsiya tinglash odobini o‘rgatadi?", ["Suhbatdoshingiz gapini tugatguncha kuting.","Faqat o‘zingiz gapiring.","Suhbat mavzusini darhol almashtiring."], "Kutish boshqalarga fikrini aytish imkonini beradi.", 100, "kundalik muloqotda amal qilish"),
    ])

practice(
    "Bola yig‘isi. Kalit so‘zlar bilan qayta hikoyalash",
    ("Uch qismli reja", "Yo‘lda ketayotgan ona va o‘g‘il yig‘layotgan bolani uchratadi. Ona unga yordam bermoqchi bo‘ladi. Voqeani qayta aytganda kirish uchun joyni, asosiy qism uchun hodisani, xulosa uchun olgan sabog‘ingizni kalit so‘zlarda belgilang.", 102, "Matnni kirish, asosiy va xulosa"),
    ("Yondaftarcha. 2-bosqich", "Suhbatlarda muomalaga xalaqit beradigan ikki holatni kuzating. Ismlarni yozmasdan «Holat» va «Tavsiya» ustunlarini to‘ldiring. Masalan, gapni bo‘lish — suhbatdosh tugatguncha kutish.", 102, "muomala odobidan chetga chiqish"),
    ("Kayfiyatni anglash", "«Qovog‘imdan qor yog‘ayotganini sezdim» jumlasini oddiy ifodalang.", ["Qovoq so‘zi yuz ifodasiga ishora qiladi.","Qor yog‘ishi bu o‘rinda sovuq, norozi ko‘rinishni bildiradi."], "Yuzimdan jahlim chiqqani bilinib turardi.", 102, "Qovog‘imdan qor yog‘ayotganini"),
    [
        ("«Qattiq» so‘zining «qattiq yostiq»dagi zidini yozing.", "yumshoq", "Yumshoq va qattiq bu yerda bir belgining zid tomonlari.", 101, "so‘zlarning zid ma‘nosini toping"),
        ("«Qovog‘idan qor yog‘di» birikmasi nimani bildiradi?", ["Jahli chiqqanini","Yo‘lni qor bosganini","Quvonganini"], "Ibora kishining kayfiyatini anglatadi.", 102, "Qovog‘imdan qor yog‘ayotganini"),
        ("Hikoyadagi «yo‘lda, mashinada» kalit so‘zlari voqea joyini tanishtirish uchun qaysi qismga mos?", ["Kirishga","Xulosaga","Sarlavha ostidagi epigrafga"], "Kirishda voqea sharoiti tanishtiriladi.", 102, "Matnni kirish, asosiy va xulosa"),
        ("«Baland ovozda gapirish» holatiga mos tavsiyani toping.", ["Suhbatda ovozingizni pasaytiring.","Hamma gapni takrorlang.","Odamlarning ismini yozing."], "Maslahat kuzatilgan holatga mos.", 102, "muomala odobidan chetga chiqish"),
        ("«Yig‘lamoq» fe’lining antonimini tanlang.", ["kulmoq","ko‘rmoq","tinglamoq"], "Kulmoq va yig‘lamoq qarama-qarshi kechinmalarni ifodalashi mumkin.", 101, "so‘zlarning zid ma‘nosini toping"),
    ])

practice(
    "Fe’l zamoni va savolning vaqti",
    ("Nutq vaqti", "Voqea gapirishdan oldin yuz bersa o‘tgan, ayni paytda davom etsa hozirgi, keyin yuz bersa kelasi zamon ma’nosi anglashiladi. Vaqt bildiruvchi so‘zlarni ham tekshiring.", 103, "nutq so‘zlanayotgan paytda"),
    ("Yondaftarcha. 3-bosqich", "Do‘stingizga boshqa tilni o‘rganish uchun beshta tavsiya yozing. Talaffuz, yangi so‘z, tinglash, gap tuzish va takrorlashga bittadan maslahat ajrating. Har tavsiyada mashqni qachon bajarish mumkinligini ko‘rsating.", 104, "o‘zga tilni o‘rganish uchun"),
    ("Shakl va ma’no", "«Ertaga buvimnikiga ketyapman» jumlasida safar boshlandimi?", ["Ketyapman odatda hozirgi zamon shakli.","Ertaga so‘zi bu safar keyin bo‘lishini ko‘rsatmoqda."], "Safar kelasi zamonga rejalashtirilgan.", 103, "Ertaga buvimnikiga ketyapman"),
    [
        ("«Kecha xat yozdim» gapidagi fe’l qaysi zamonda?", ["O‘tgan","Hozirgi","Kelasi"], "Kecha va -di o‘tgan ishga ishora qiladi.", 103, "nutq so‘zlanayotgan paytda"),
        ("«Ertaga yo‘lga chiqyapmiz» gapida kelasi vaqtni aniqlashtirgan so‘zni yozing.", "ertaga", "Ertaga so‘zi voqea nutq paytidan keyin bo‘lishini ko‘rsatadi.", 103, "Ertaga buvimnikiga ketyapman"),
        ("Bo‘lib o‘tgan voqeani so‘rang.", ["Bola qachon yig‘ladi?","Bola hozir nima qilyapti?","Ertaga kim keladi?"], "Yig‘ladi shakli avvalgi voqeaga tegishli.", 104, "Ulardagi fe‘l zamonlariga"),
        ("«Yig‘lab turgan bolaning begonasi bo‘ladimi?» gapiga qaysi xulosa mos?", ["Har qanday bolaga mehr ko‘rsatish mumkin.","Faqat tanish bolalar gapiradi.","Bolalar yig‘lamaydi."], "Ona yordamga muhtoj bolaga befarq bo‘lmaslikni anglatadi.", 103, "bolaning begonasi"),
        ("Qaysi tavsiya aniq mashq va vaqtni bildiradi?", ["Har tong uch so‘zni ovoz chiqarib ayt.","Til juda qiziq.","Kitobim bor."], "Har tong vaqtni, ovoz chiqarib aytish mashqni bildiradi.", 104, "o‘zga tilni o‘rganish uchun"),
    ])

practice(
    "Oyim bilan arazlashdim. Oddiy va badiiy ifoda",
    ("Bir fikrning ikki ko‘rinishi", "Oddiy ifodada vazifa yoki belgi bevosita aytiladi. Badiiy ifodada obraz orqali tasavvur uyg‘otiladi. «Kitob bilim beradi» va «Kitob — bilim eshigi» jumlalarini solishtiring.", 106, "Oddiy ifoda Badiiy ifoda"),
    ("Yondaftarcha. 4-bosqich", "Do‘stingiz ifodali o‘qishi uchun uchta she’r tanlang. Har birining nomi, muallifi va qanday ohangda o‘qishni tavsiya qilishingizni yozing. Bir bandda ohang o‘zgaradigan joyni ko‘rsating.", 106, "Ifodali o‘qish uchun 3 ta she‘r"),
    ("Yarashishga shoshilish", "«Oyim tomon uchib bordim» misrasini oddiy gap bilan almashtiring.", ["Bola oyisiga tez yetib borishni xohlaydi.","Uchib so‘zi bu yerda katta tezlikni tasvirlaydi."], "Oyimning yoniga juda tez bordim.", 105, "Oyim tomon uchib bordim"),
    [
        ("«O‘pkam to‘lib ketdi» iborasi nimani bildiradi?", ["Yig‘lagim keldi.","Uyqum keldi.","Kulib yubordim."], "Bolaning ko‘ziga yosh kelgani bu talqinni tasdiqlaydi.", 105, "Birdan o‘pkam to‘lib ketdi"),
        ("«Oyim tomon uchib bordim» misrasida bordim qaysi zamonda?", ["O‘tgan zamonda","Hozirgi zamonda","Kelasi zamonda"], "-di bajarilgan ishni bildiradi.", 105, "Oyim tomon uchib bordim"),
        ("Badiiy ifodani toping.", ["Kitob — bilim eshigi.","Kitobda yuz bet bor.","Kitob javonda turibdi."], "Bilimga kirish yo‘li eshikka qiyoslangan.", 106, "Oddiy ifoda Badiiy ifoda"),
        ("Yondaftarchada tavsiya qilinadigan she’rlar soni nechta?", ["Uchta","Ikkita","Beshta"], "To‘rtinchi bosqichda uchta she’r so‘ralgan.", 106, "Ifodali o‘qish uchun 3 ta she‘r"),
        ("«Uchib bordim»dagi tezlikni bildirgan ko‘chma ma’noli so‘zni yozing.", "uchib", "Insonning shoshilgan harakati uchishga qiyoslangan.", 105, "Oyim tomon uchib bordim"),
    ])

practice(
    "Yondaftarcha taqdimoti va «Ona tilim o‘lmaydi»",
    ("Yondaftarcha. 5-bosqich", "Do‘stingizga murojaat qilib, yondaftarchangizning vazifasini ayting. Har bo‘limdan bir namuna o‘qing. Bir tavsiyani qanday bajarishni ko‘rsating. Oxirida yondaftarchani do‘stingizga bering.", 107, "tavsiyalaringizdan namunalar"),
    ("Ovozlarni farqlang", "«Ona tilim o‘lmaydi» she’rida notiq dunyoda bitta til qolishini aytadi. Turli xalqlarning shoirlari bunga e’tiroz bildiradi. Notiq bilan shoirlar fikrini ikki ustunda taqqoslang va takrorlangan satrni izohlang.", 108, "Bir til qolur dunyoda"),
    ("Kamalak nimani anglatadi?", "Shoir tillarni nega kamalakka qiyoslaydi?", ["Kamalak turli ranglar bilan go‘zal.","Tillar ham turfa ovoz va ifodalar bilan madaniyatni boyitadi."], "Qiyos tillarning xilma-xilligini qadrlashga undaydi.", 109, "Kamalakdek rango-rang"),
    [
        ("Yondaftarcha taqdimotida qaysi namuna aniq foyda beradi?", ["Yangi so‘zni gapda ishlatib ko‘rsatish","Faqat sahifalarni sanash","Muqova rangini aytish"], "Bajarib ko‘rsatish tavsiyani tushuntiradi.", 107, "tavsiyalaringizdan namunalar"),
        ("Yonma-yon unli qatnashgan so‘zni toping.", ["muallim","maktab","kitob"], "Muallim so‘zida u va a yonma-yon kelgan.", 107, "yonma-yon kelgan unlilar"),
        ("Dunyoda bitta til qolishi haqidagi fikrni kim aytgan?", ["Notiq","Barcha shoirlar","Tinglovchilar birgalikda"], "Notiqning gapi she’rdagi bahsni boshlaydi.", 108, "Bir til qolur dunyoda"),
        ("Kamalakdagi ranglar she’rda nimaga o‘xshatilgan?", ["Turli tillarga","Bir xil ovozga","Sukutga"], "Rang-baranglik tillarning xilma-xilligini ifodalaydi.", 109, "Kamalakdek rango-rang"),
        ("Yondaftarcha kimga atab tayyorlangan?", ["O‘rtoqqa","Muzeyga","Notiqqa"], "Tavsiyalar o‘rtoqqa yordam berish uchun yozilgan.", 107, "tavsiyalaringizdan namunalar"),
    ])

practice(
    "Bob takrori. Belgidan kayfiyatga, fe’ldan zamonga",
    ("Zidlikni guruhlang", "Katta va kichik belgini, sotmoq va xarid qilmoq esa qarama-qarshi tomondan bajariladigan harakatlarni bildiradi. Antonimlarni belgi va harakat ustunlariga ajrating.", 110, "Antonim so‘ztar juftligini"),
    ("Og‘zaki hikoya", "Qovog‘ini uygan, so‘ng tabassum qilgan bolani tasavvur qiling. Uning kayfiyati nima sababdan o‘zgarganini hikoya qiling. Uchala zamondagi fe’llarga uchtadan misol yozib, har birini gapda ishlating.", 110, "Qiyofalarda qanday kayfiyat"),
    ("Uch zamon", "Bormoq fe’lini uch zamonda qo‘llang.", ["Avval kecha va hozir so‘zlariga mos shaklni tanlayman.","Ertaga so‘zi bilan kelasi ishni bildiraman."], "Kecha bordim. Hozir boryapman. Ertaga yana boraman.", 110, "fe‘llarga 3 tadan misol"),
    [
        ("«Katta»ning antonimini yozing.", "kichik", "Ikkalasi hajm belgisini bildiradi.", 110, "Antonim so‘ztar juftligini"),
        ("Qaysi juftlik harakat bildiradi?", ["sotmoq, xarid qilmoq","uzun, qisqa","oq, qora"], "Savdodagi ikki tomonning ishi ifodalangan.", 110, "Antonim so‘ztar juftligini"),
        ("«Bordim, boryapman, boraman» qatoridan hozirgi zamon fe’lini yozing.", "boryapman", "-yap davom etayotgan ishga ishora qiladi.", 110, "fe‘llarga 3 tadan misol"),
        ("«Kecha» bilan qaysi fe’l mos?", ["o‘qidim","o‘qiyapman","o‘qimoqchiman"], "Kecha o‘tgan vaqtni bildiradi.", 110, "fe‘llarga 3 tadan misol"),
        ("«Bola tabassum qildi» gapidan qanday kayfiyatni taxmin qilish mumkin?", ["Xursandlikni","G‘azabni","Qo‘rquvni"], "Tabassum ko‘pincha quvonchni ifodalaydi.", 110, "Qiyofalarda qanday kayfiyat"),
    ])

sys.exit(finish())
