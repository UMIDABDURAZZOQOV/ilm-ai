"""10-sinf, 1-qism. Kino sanoati va ijodiy loyiha."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 17, "Kino sanoati va ijodiy loyiha",
      "grade10/g10-ch17-kino-ijod.json", first=55)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Kino haqida ta’rif va ssenariy",
    ("Dialog yozuvi", "Ssenariyda suhbatdoshning navbatdagi gapini yangi satrdan tire bilan boshlash mumkin. Qahramonlarning ovozini so‘z tanlovi ham farqlaydi.", 153, "Quyidagi jadvalda TIRE"),
    ("Ta’rifdan sahnaga", "Kino haqidagi ikki fikrni qiyoslab, o‘z ta’rifingizni yozing. Yo‘qolgan daftar topilishi haqida ikki qahramonli suhbat tuzing.", 150, "Kino tuyg‘ularni, orzular"),
    ("Qisqa dialog", "Savol va javobni ikki replikaga ajrating.", ["Birinchi qahramon so‘rasin.","Ikkinchisi joyni aytsin."], "— Daftarimni ko‘rdingmi?\n— Ha, tokchada.", 153, "dialog shaklda ssenariy"),
    [
        ("Dialogda yangi replika qaysi belgi bilan boshlanadi?", "tire", "So‘zlovchi almashgani ko‘rinadi.", 153, "Quyidagi jadvalda TIRE"),
        ("Ikki qahramon suhbati nima deyiladi?", "dialog", "Nutq navbatlashadi.", 153, "dialog shaklda ssenariy"),
        ("Parchada kino nimani ifodalaydi?", ["tuyg‘u va fikrni","faqat narxni","faqat sanani"], "Muallif ifoda imkonini ko‘rsatadi.", 150, "Kino tuyg‘ularni, orzular"),
        ("«Qayerda?»ga mos replika qaysi?", ["Tokchada","Kecha","Ikkita"], "Joy so‘ralgan.", 153, "dialog shaklda ssenariy"),
        ("Savol oxirida qaysi belgi kerak?", "so‘roq", "So‘rash maqsadi bor.", 153, "Quyidagi jadvalda TIRE")
    ])

practice(
    "25-kadr haqidagi da’voni tekshirish",
    ("Xabarni to‘liq o‘qish", "Matnning boshida bayon qilingan da’vo keyin rad etilishi mumkin. Xulosada keyingi dalilni ham hisobga oling. Rad etilgan fikrni tasdiqlangan xabar qilib bermang.", 156, "tijorat maqsadida shunchaki"),
    ("Atamalar va vaqt", "Kadr va proyektor so‘zlariga izoh bering. Matnda 1957 va 1962 sanalariga tegishli xabarlarni ikkita ustunga yozing.", 154, "PROYEKTOR – ONGOSTI"),
    ("Xulosa tahriri", "«Tajriba albatta isbotlangan» degan fikrni tekshiring.", ["Muallifning keyingi bayonini toping.","Dastlabki da’voni qayta baholang."], "Parchaga ko‘ra tajriba haqidagi xabar o‘ylab topilgan.", 156, "o‘ylab topilganini tan oldi"),
    [
        ("Filmning alohida tasvir birligi qaysi?", ["kadr","sahifa","bob"], "Kadr tasvir birligidir.", 154, "PROYEKTOR – ONGOSTI"),
        ("Tasvirni ekranga tushiruvchi uskuna nima?", "proyektor", "Atama namoyish qurilmasini bildiradi.", 154, "PROYEKTOR – ONGOSTI"),
        ("Matnda dastlabki tajriba qaysi yilga nisbat berilgan?", "1957", "Keyingi izoh 1962-yilga tegishli.", 156, "tijorat maqsadida shunchaki"),
        ("Keyingi bayon dastlabki da’voni nima qiladi?", ["rad etadi","isbotlaydi","takrorlaydi"], "Xabar to‘qima ekani bildirilgan.", 156, "o‘ylab topilganini tan oldi"),
        ("Matnda qaysi maqsad tilga olingan?", ["tijorat","sport","sayohat"], "Da’voning sababiga izoh berilgan.", 156, "tijorat maqsadida shunchaki")
    ])

practice(
    "Seriallar haqidagi maqolaga xulosa",
    ("Muallif ovozi", "Maqoladagi gapni aynan olsangiz, uni qo‘shtirnoq bilan chegaralang. Qayta bayonda muallif fikrini o‘z so‘zingiz bilan yetkazing va unga nisbat bering.", 162, "Ko‘chirma gap qo‘shtirnoqqa"),
    ("O‘quvchi munosabati", "Otabek Tillayev maqolasining asosiy fikrini yozing. Bir jumlani aynan ko‘chiring, ikkinchisini o‘z so‘zlaringizda ayting. Shaxsiy xulosa qo‘shing.", 159, "SERIALLAR VA BIZ"),
    ("Ehtiyotkor bayon", "«Hamma tomoshabin vazifasini unutadi»ni tahrirlang.", ["Umumlashtirishni kamaytiring.","Fikrni muallifga bog‘lang."], "Muallif fikricha, ortiqcha tomosha boshqa vazifalarga xalaqit berishi mumkin.", 161, "kundalik hayotdagi boshqa"),
    [
        ("Parcha qaysi janrdan?", ["maqola","ertak","doston"], "Manba maqola deb ko‘rsatilgan.", 159, "SERIALLAR VA BIZ"),
        ("Aynan nutq nimaga olinadi?", ["qo‘shtirnoqqa","qavsga","chiziqchaga"], "So‘z chegarasi belgilanadi.", 162, "Ko‘chirma gap qo‘shtirnoqqa"),
        ("Boshqa vazifalarga oid fikrni kimga bog‘lash kerak?", ["muallifga","tasodifiy kishiga","hamma o‘quvchiga"], "Bu maqoladagi fikr.", 161, "kundalik hayotdagi boshqa"),
        ("Ehtimolni qaysi so‘z ko‘rsatadi?", ["mumkin","albatta","muqarrar"], "Qat’iy hukm yumshaydi.", 161, "kundalik hayotdagi boshqa"),
        ("Shaxsiy xulosani qaysi so‘z bilan boshlash mumkin?", ["menimcha","kecha","uchta"], "Fikr egasi ko‘rsatiladi.", 159, "SERIALLAR VA BIZ")
    ])

practice(
    "Seriallar bahsi va yozma reja",
    ("Reja bandlari", "Bitta umumiy gapni davom ettiradigan keng ro‘yxat bandlarini nuqtali vergul bilan ajratish mumkin. Yakuniy banddan so‘ng gap tugaydi.", 165, "Nuqtali vergul quyidagi"),
    ("Bahs rejasi", "Serial tomoshasiga qiziqish sababini, oqibatini va o‘z taklifingizni uch bandda yozing. Har biriga bir misol keltirib gapiring.", 163, "Fikrlaringizni argumentlar"),
    ("Dalil", "«Bitta qismdan so‘ng to‘xtash qiyin»ga misol keltiring.", ["Qiziqish sababini tanlang.","Natijani ayting."], "Voqea yechimi keyinga qoldi, shuning uchun tomoshabin davomini kutdi.", 163, "qanday oqibatlarga olib"),
    [
        ("Argument nimaga xizmat qiladi?", ["fikrni asoslashga","ism tanlashga","satr sanashga"], "Dalil hukmni quvvatlaydi.", 163, "Fikrlaringizni argumentlar"),
        ("Misolda sabab qaysi?", ["yechimning kechikishi","davomini kutish","sarlavha"], "Kutilish sababdan keyin keladi.", 163, "qanday oqibatlarga olib"),
        ("Keng ro‘yxatdagi oraliq band uchun mos belgi qaysi?", ["nuqtali vergul","so‘roq","qavs"], "Keng bandlar ajraladi.", 165, "Nuqtali vergul quyidagi"),
        ("Tugallangan darak gapning oxirgi bandiga nima qo‘yiladi?", "nuqta", "Gap tugagan.", 165, "Nuqtali vergul quyidagi"),
        ("Bahsda qaysi usul foydali?", ["misol keltirish","gapni bo‘lish","mavzuni unutish"], "Fikr tekshiriladi.", 163, "Fikrlaringizni argumentlar")
    ])

practice(
    "Film va badiiy asar haqida qiyosiy esse",
    ("Qiyos", "Bitta mezon tanlang. Film va asarda shu mezon qanday namoyon bo‘lishini dalillar bilan ko‘rsating. Xulosada farqning ta’sirini ayting.", 166, "har ikki tushunchani to‘liq"),
    ("Ijodiy matn", "«Film va badiiy asar» mavzusida 120–150 so‘z yozing. Qahramon kayfiyatini kitobda va ekranda berish yo‘llarini qiyoslang.", 166, "Esse 120-150 ta so‘zdan"),
    ("Sanashdan oldin", "«Ikki vositani tanladim» gapiga izoh qo‘shing.", ["Umumiy nomdan keyin ikki nuqta qo‘ying.","Ikki vositani sanang."], "Ikki vositani tanladim: ichki monolog va musiqa.", 167, "Ikki nuqta quyidagi"),
    [
        ("Qiyosda qanday mezon kerak?", ["umumiy","tasodifiy","aloqasiz"], "Ikkala asar shu jihatdan ochiladi.", 166, "har ikki tushunchani to‘liq"),
        ("Yuqori so‘z chegarasi nechta?", "150", "Hajm 120–150 so‘z.", 166, "Esse 120-150 ta so‘zdan"),
        ("Sanash oldidagi belgi nima?", "ikki nuqta", "Oldingi umumiy nom ochiladi.", 167, "Ikki nuqta quyidagi"),
        ("Filmda kayfiyatni nima bera oladi?", ["musiqa","sahifa raqami","mundarija"], "Musiqa ohang yaratadi.", 166, "har ikki tushunchani to‘liq"),
        ("Yakun nimani ochadi?", ["qiyos natijasini","yangi mavzuni","imzoni"], "Dalillar umumlashtiriladi.", 166, "Esse 120-150 ta so‘zdan")
    ])

practice(
    "Film savdosi diagrammalaridan tavsiya yozish",
    ("Ma’lumot chegarasi", "Yillik diagrammada komediya 5602, fantastika 4868 dona. Oylik diagrammada barcha janrlar birga sanalgan. Undan sentabrda aynan qaysi janr yetakchiligini bilib bo‘lmaydi.", 168, "Xorij filmlari disklarining"),
    ("Tavsiya", "Sanjarbekka uch gap yozing. Yillik yetakchi janrni ayting, sentabr jami bilan avgust jamini qiyoslang. Yangi yil natijasi kafolatlanmasligini ko‘rsating.", 168, "avvalgi yildagi sotuvlarning"),
    ("Ikki oy", "Avgustda 484, sentabrda 1608 disk sotilgan. Farq qancha?", ["Katta sondan kichigini ayiring.","1608 dan 484 ni ayiring."], "Sentabrda 1124 dona ko‘proq sotilgan.", 168, "savdosining oylardagi"),
    [
        ("Yillik ko‘rsatkichda qaysi biri yuqori?", ["komediya","fantastika","ikkalasi teng"], "5602 soni 4868 dan katta.", 168, "Xorij filmlari disklarining"),
        ("Sentabr jami nechta? Raqam yozing.", "1608", "Oylik ko‘rsatkich shu.", 168, "savdosining oylardagi"),
        ("Ikki oy farqini yozing.", "1124", "1608 dan 484 ayiriladi.", 168, "savdosining oylardagi"),
        ("Sentabrdagi komediyalar soni aniqmi?", ["yo‘q","ha","5602"], "Janr kesimida oylik son yo‘q.", 168, "Xorij filmlari disklarining"),
        ("Ehtiyotkor xulosa qaysi?", ["Avvalgi yilda komediya yetakchi edi","Har oy bir xil","Keyingi yil aniq shunday"], "Fakt o‘z davri bilan berilgan.", 168, "avvalgi yildagi sotuvlarning")
    ])

practice(
    "Loyiha. Qisqa film uchun ifodali nutq",
    ("Qisqa sahna", "Qahramonning kayfiyatini qisqa replika, pauza va ohang bilan ko‘rsatish mumkin. Har bir gap voqeaga yangi ma’lumot qo‘shsin.", 169, "til birliklarining ifoda"),
    ("Ta’til loyihasi", "«Yo‘qolgan kalit» syujetiga uch lavha yozing. Telefon yordamida buyumlar va ovoz bilan qisqa film tayyorlang. Sinfdoshlaringizga ko‘rsatib, qayerda hayajon sezilganini so‘rang.", 169, "qisqa metrajli film"),
    ("Qisqa yakun", "Kalit topilganini qanday bildirasiz?", ["Qidiruvni savol bilan oching.","Javobni qisqa va hissiy qiling."], "«Kalitim qani?» Pauza. «Topdim!»", 169, "Filmingizni sinfdoshlaringizga"),
    [
        ("Birinchi replikada nima bor?", ["savol","xulosa","ta’rif"], "Qani so‘zi so‘rashni bildiradi.", 169, "til birliklarining ifoda"),
        ("«Topdim!»dagi belgi qaysi?", "undov", "Quvonch ifodalangan.", 169, "til birliklarining ifoda"),
        ("Qidiruv va javob orasidagi sukut nima?", "pauza", "To‘xtam kutish hissini beradi.", 169, "qisqa metrajli film"),
        ("Tomoshabindan nimani so‘rash foydali?", ["qaysi joy ta’sir qilganini","telefon narxini","fayl nomini"], "Nutq ta’siri tekshiriladi.", 169, "Filmingizni sinfdoshlaringizga"),
        ("Qaysi gap voqeani yakunlaydi?", ["Topdim!","Qani?","Qayerga ketdi?"], "Muammo yechimga kelgan.", 169, "til birliklarining ifoda")
    ])

sys.exit(finish())
