"""4-sinf, 4-qism. Fe’l, uning ma’nosi va gapdagi bog‘lanishi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p4", 4, "Fe’l, uning ma’nosi va gapdagi bog‘lanishi",
      "grade4/g4p4-ch04-fel-mano-boglanish.json", first=11)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Fe’lni topamiz. Vaqt haqida beshlik",
    ("Ish va holat", "Fe’l ish-harakat yoki holatni bildiradi. «Bola yugurdi» gapida yugurdi harakatni, «Bola uxladi» gapida uxladi holatni bildiradi. Ikkalasiga ham nima qildi? deb so‘raymiz.", 32, "Matnni o‘qing. Fe‘llarni toping"),
    ("Besh qatorli she’r", "Vaqt haqida sinkveyn tuzing. Birinchi qatorga mavzuni, ikkinchisiga ikkita sifatni, uchinchisiga uchta fe’lni yozing. To‘rtinchisiga bir gap, beshinchisiga mavzuga ma’nodosh so‘z yozing.", 33, "Vaqt so‘ziga sinkveyn tuzing"),
    ("Topishmoqda ikki ish", "«Tilla sandiq ochildi, ichidan zar sochildi» topishmog‘ida nimalar yuz berdi?", ["Sandiq nima qildi? Ochildi.","Zar nima qildi? Sochildi."], "Ochildi va sochildi fe’llaridir.", 33, "Tilla sandiq ochildi, Ichidan zar sochildi"),
    [
        ("«Barglar sarg‘aydi» gapida fe’lni yozing.", "sarg‘aydi", "Barglar nima qildi? Sarg‘aydi.", 32, "Matnni o‘qing. Fe‘llarni toping"),
        ("Qaysi so‘z holatni bildirgan fe’l?", ["uxladi","uyqu","uyquchan"], "Uyqu ot, uyquchan sifat, uxladi fe’l.", 32, "Matnni o‘qing. Fe‘llarni toping"),
        ("Vaqt haqidagi beshlikning uchinchi qatoriga qaysi so‘zlar mos?", ["o‘tadi, shoshadi, uchadi","qisqa, qadrli, aziz","soat, daqiqa, kun"], "Uchinchi qatorda uchta fe’l bo‘ladi.", 33, "Vaqt so‘ziga sinkveyn tuzing"),
        ("«Ichidan zar sochildi» misrasida sochildi qaysi so‘roqqa javob beradi?", ["Nima qildi?","Nima?","Qanday?"], "Sochildi yuz bergan harakatni ifodalaydi.", 33, "Tilla sandiq ochildi, Ichidan zar sochildi"),
        ("«Biz hovlimizga daraxt ekdik» gapida ishni bildirgan so‘zni yozing.", "ekdik", "Biz nima qildik? Ekdik.", 32, "havo toza bo‘lishi uchun"),
    ])

practice(
    "Iboradan gapga, bo‘g‘indan fe’lga",
    ("Ibora nimani anglatadi?", "Ba’zan bir necha so‘z birgalikda bitta ma’noni ifodalaydi. «Tomoshani ko‘rib og‘zi ochilib qoldi» gapida tomoshabin juda hayron bo‘lganini tushunamiz.", 34, "Og‘zi ochilib qoldi"),
    ("So‘z futboli", "«Chiz, yoz, o‘, qi, di» bo‘g‘inlarini kartochkalarga yozing. Har safar kartochkalarni qayta ishlatib fe’l tuzing. Har bir to‘g‘ri fe’lga bir ochko oling. Keyin shu fe’llarni o‘quv qurollari bilan gapda ishlating.", 35, "birlashtirib, fe‘llar hosil qiling"),
    ("Buyumning vazifasi", "«Chizg‘ich» va «o‘chirg‘ich» uchun mos harakatni toping.", ["Chizg‘ich bilan to‘g‘ri chiziq chizaman.","O‘chirg‘ich bilan keraksiz chiziqni o‘chiraman."], "Men chizg‘ich bilan chizdim, o‘chirg‘ich bilan o‘chirdim.", 36, "o‘quv qurollari nomlariga mos keladigan"),
    [
        ("«Sehrli tomoshani ko‘rib og‘zi ochilib qoldi» gapida qahramon nima qildi?", ["hayron bo‘ldi","uxlab qoldi","ovqatlandi"], "Ibora bu yerda hayratni bildiradi.", 34, "Og‘zi ochilib qoldi"),
        ("«O‘ + qi + di» bo‘g‘inlaridan fe’l yasab yozing.", "o‘qidi", "Uch bo‘g‘in birga yoziladi.", 35, "birlashtirib, fe‘llar hosil qiling"),
        ("«Chiz» va «di» bo‘g‘inlarini birlashtirib yozing.", "chizdi", "Chizdi o‘tgan harakatni bildiradi.", 35, "birlashtirib, fe‘llar hosil qiling"),
        ("«Nodira o‘chirg‘ich bilan xatoni …» gapiga qaysi fe’l mos?", ["o‘chirdi","o‘lchadi","kesdi"], "O‘chirg‘ich izni ketkazishga xizmat qiladi.", 36, "o‘quv qurollari nomlariga mos keladigan"),
        ("Qalam bilan poyabzalga qaysi ta’rif birdek mos?", ["Ishlatilganda ikkalasi ham yeyiladi.","Ikkalasi bilan ham yozamiz.","Ikkalasini ham oyoqqa kiyamiz."], "Yozganda qalam uchi, yurganda poyabzal tagi yeyiladi.", 34, "Poyabzal va qalam o‘rtasida"),
    ])

practice(
    "Fe’llarni harakat turi va zamoniga ko‘ra guruhlaymiz",
    ("Uch zamon", "Kuldik avval bajarilgan ishni, yozyapman hozir davom etayotgan ishni, chopmoqchi keyin bajarish niyatini bildiradi. Ularni o‘tgan, hozirgi va kelasi zamon ustunlariga joylaymiz.", 37, "kuldik yozyapman chopmoqchi"),
    ("Bir necha usulda guruhlang", "Yuguryapti, sakrayapti, o‘qiyapti va yozyapti fe’llarini jismoniy harakat va o‘quv ishlari guruhlariga ajrating. Harakat bajarilmayotganini ham ayting. Masalan, yuguryapti — yugurmayapti.", 39, "yuguryapti, o‘qiyapti, kelyapti"),
    ("Ishni kim bajardi?", "«Kuldim, kulding, kuldik» so‘zlarining zamoni va bajaruvchisini solishtiring.", ["Uchalasida ham -di bor. Harakat o‘tgan zamonda.","-m so‘zlovchini, -ng tinglovchini, -k so‘zlovchi va boshqalarni bildiradi."], "Men kuldim, sen kulding, biz kuldik.", 38, "Shaxs-son qo‘shimchalarini tuslovchi"),
    [
        ("Qaysi fe’l kelasi zamondagi niyatni bildiradi?", ["yozmoqchi","yozdi","yozyapti"], "-moqchi rejalangan ishni bildiradi.", 37, "kuldik yozyapman chopmoqchi"),
        ("«Kuldik, yozyapman, chopmoqchi» qatoridan hozirgi zamon fe’lini yozing.", "yozyapman", "Ish ayni paytda davom etyapti.", 37, "kuldik yozyapman chopmoqchi"),
        ("«Biz …» gapiga mos shakl qaysi?", ["kuldik","kuldim","kulding"], "Biz birinchi shaxs ko‘plikda.", 38, "Shaxs-son qo‘shimchalarini tuslovchi"),
        ("«O‘qiyapti»ni harakat bajarilmayotganini bildiradigan qilib yozing.", "o‘qimayapti", "O‘qi asosidan keyin -ma keladi.", 39, "yuguryapti, o‘qiyapti, kelyapti"),
        ("«Men mo‘yqalam bilan …» gapini hozirgi zamonda tugating.", ["bo‘yayapman","bo‘yadim","bo‘yamoqchiman"], "Bo‘yayapman hozir bajarilayotgan ishni bildiradi.", 38, "Men mo‘yqalam bilan"),
    ])

practice(
    "Fe’lga savol berib bog‘langan so‘zni topamiz",
    ("Ma’nodosh fe’llar", "Gapirmoq va so‘zlamoq yaqin ma’noli. «U ravon gapirdi» o‘rniga «U ravon so‘zladi» deyish mumkin. Almashtirganda fe’lga bog‘langan so‘z ham mos bo‘lishini tekshiring.", 40, "yaqin ma‘noli fe‘llarni toping"),
    ("Rivoyatdagi bog‘lanish", "Bolalar bog‘langan cho‘plarni sindira olishmadi. Yakka cho‘plarni esa osongina sindirishdi. Nimani sindirishdi? Qanday sindirishdi? Shu savollar bilan ikki birikma ajrating. Ahillik haqida xulosa yozing.", 41, "Bolalari yakka cho‘plarni osongina sindirishibdi"),
    ("She’rda tartib o‘zgarsa", "«Sanayman men tomchingni» misrasida sanayman fe’liga bog‘langan narsani toping.", ["Misrani odatdagi tartibga keltiraman. Men tomchingni sanayman.","Nimani sanayman? Tomchingni."], "Tomchingni sanayman.", 42, "Sanayman men tomchingni"),
    [
        ("«Yanglishmoq»qa yaqin ma’noli fe’lni tanlang.", ["adashmoq","shoshmoq","kulmoq"], "Ikkala fe’l xato qilish ma’nosida kela oladi.", 40, "yaqin ma‘noli fe‘llarni toping"),
        ("«Ukamga yordam berdim» gapida yordam berdim o‘rniga nima mos?", ["ko‘maklashdim","gaplashdim","keldim"], "Ukamga ko‘maklashdim gapida yordam ma’nosi saqlanadi.", 40, "Yordam bermoq, qarashmoq, ko‘maklashmoq"),
        ("«Bolalar cho‘plarni sindirishdi» gapida nimani? so‘rog‘iga javob yozing.", "cho‘plarni", "Nimani sindirishdi? Cho‘plarni.", 41, "Bolalari yakka cho‘plarni osongina sindirishibdi"),
        ("«Bolalar yakka cho‘plarni osongina sindirishdi» gapida harakat qanday bajarilgan?", "osongina", "Qanday sindirishdi? Osongina.", 41, "Bolalari yakka cho‘plarni osongina sindirishibdi"),
        ("«Sanayman men tomchingni» misrasidagi fe’lni yozing.", "sanayman", "Men nima qilaman? Sanayman.", 42, "Sanayman men tomchingni"),
    ])

sys.exit(finish())
