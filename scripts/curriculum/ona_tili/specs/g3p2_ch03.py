"""3-sinf, 2-qism: 8–12-mavzular bo‘yicha gap tahlili."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g3-p2", 3, "Ikkinchi darajali bo‘laklar va gapda so‘zlarning bog‘lanishi",
      "grade3/g3p2-ch03-gapda-sozlarning-boglanishi.json", first=8)


def topic(title, cards, example, questions):
    rule_card, practice_card = cards
    lesson(title, cards=[rule(*rule_card), card(*practice_card)], examples=[ex(*example)],
           qs=[ch(prompt, options, [feedback], page, quote)
               for prompt, options, feedback, page, quote in questions])


topic(
    "Ikkinchi darajali bo‘laklar: gapni kengaytirish",
    [
        ("Bo‘laklarning vazifasi", "Ega va kesim gapning asosini hosil qiladi. Ikkinchi darajali bo‘laklar bu asosga tafsilot qo‘shadi.",
         30, "Ikkinchi darajali bo‘iaklarning tagiga"),
        ("Tafsilot qo‘shish", "Gapni davom ettirishda qachon?, nima bilan?, qanday? kabi so‘roqlarga javob bo‘ladigan so‘zlarni tanlang.",
         30, "Oila a‘zolari birgalikda issiq non bilan tushlik qilishdi"),
    ],
    ("Oddiy gapni kengaytirish", "«Onasi non yopdi.» gapiga nonning belgisini qo‘shing.",
     ["Nima yopdi? Non.", "Qanday non? Issiq non."], "Onasi issiq non yopdi.", 30, "Onasi non yopdi"),
    [
        ("«Onasi non yopdi» gapining asosini toping.", ["onasi — yopdi", "onasi — non", "non — yopdi"], "Kim? Onasi. Nima qildi? Yopdi.", 30, "Onasi non yopdi"),
        ("«Onasi issiq non yopdi» gapida «issiq» qaysi so‘zga bog‘langan?", ["non", "onasi", "yopdi"], "Qanday non? Issiq non.", 30, "issiq non bilan tushlik qilishdi"),
        ("«Onasi ertalab non yopdi» gapida vaqtni nima bildirgan?", ["ertalab", "non", "onasi"], "Ertalab — qachon? so‘rog‘iga javob.", 30, "Matnni davom ettirib yozing"),
        ("«Peshonadan to‘kamiz dur» jumlasida qaysi so‘z qayerdan? savoliga javob beradi?", ["peshonadan", "dur", "to‘kamiz"], "Qayerdan to‘kamiz? Peshonadan.", 31, "Peshonadan to‘kamiz dur"),
        ("«Bolalar issiq non yedilar» gapidagi tafsilot bildirgan juftlik qaysi?", ["issiq non", "bolalar yedilar", "bolalar issiq"], "Nimani yedilar? Issiq non. Bolalar yedilar — gapning asosi.", 30, "issiq non bilan tushlik qilishdi"),
    ],
)

topic(
    "Ikkinchi darajali bo‘laklarni so‘roqlar yordamida aniqlash",
    [
        ("Avval ega va kesim", "Gapning asosini topgach, unga bog‘langan so‘zlarga savol bering. Bir tafsilot boshqa tafsilotga ham bog‘lanishi mumkin.",
         32, "Savollar yordamida gap bo‘laklarini namunadagidek tahlil"),
        ("Bo‘lakni to‘ldirish", "So‘roq bilan kerakli tafsilotni aniqlang. Qayerga? harakatning yo‘nalishini, qachon? vaqtini so‘raydi.",
         33, "Gaplarni mazmuniga mos so‘zlar bilan to‘ldirib"),
    ],
    ("Ikki xil bog‘lanish", "«Osmonda chiroyli kamalak paydo bo‘ldi» gapini tahlil qiling.",
     ["Kamalak paydo bo‘ldi — gapning asosi.", "Qayerda paydo bo‘ldi? Osmonda. Qanday kamalak? Chiroyli."],
     "Osmonda kesimga, chiroyli egaga bog‘langan.", 32, "Osmonda chiroyli kamalak paydo bo‘ldi"),
    [
        ("«Bugun yomg‘ir yog‘di» gapida «bugun»ga qaysi savol mos?", ["qachon?", "nima?", "nima qildi?"], "Bugun yog‘ish vaqtini bildiradi.", 32, "Bugun yomg‘ir yog‘di"),
        ("«Osmonda chiroyli kamalak paydo bo‘ldi» gapida «osmonda» nimaga bog‘langan?", ["paydo bo‘ldi", "chiroyli", "kamalak"], "Qayerda paydo bo‘ldi? Osmonda.", 32, "Osmonda chiroyli kamalak paydo bo‘ldi"),
        ("«Chiroyli kamalak» birikmasida so‘roq qaysi so‘zdan beriladi?", ["kamalakdan", "chiroylidan", "har ikkisidan"], "Qanday kamalak? Chiroyli.", 32, "Osmonda chiroyli kamalak paydo bo‘ldi"),
        ("«Ko‘chatlarni maktab gulzoriga o‘tqazadilar.» Qayerga? savoliga javobni toping.", ["maktab gulzoriga", "ko‘chatlarni", "o‘tqazadilar"], "Maktab gulzoriga birikmasi yo‘nalishni bildiradi.", 34, "ko‘chatlarni maktab gulzoriga o‘tqazadilar"),
        ("«Urug‘ni tuproqli qutilarda undiradilar» gapida «tuproqli» nimani ta’riflaydi?", ["qutilarni", "urug‘ni", "harakatni"], "Qanday qutilar? Tuproqli qutilar.", 34, "urug‘ni tuproqli qutilarda undiradilar"),
    ],
)

topic(
    "Ijodkorlik soati: tejamkorlik haqida bayon",
    [
        ("Bayon yozish", "Matnni o‘qing, asosiy fikrga mos sarlavha tanlang va voqealarni reja tartibida o‘z so‘zlaringiz bilan ayting.",
         35, "shu reja asosida bayon yozing"),
        ("Yozganingizni tekshiring", "Matndagi ikki gapdan ega va kesimni toping. Vaqt, joy yoki usulni bildirgan so‘zlar fikrni aniqroq qilganini tekshiring.",
         35, "Ikkinchi va uchinchi gapdagi bosh bo‘laklarni aniqlab"),
    ],
    ("Bayon uchun namuna", "Oilangiz suvni qanday tejashi haqida uchta gap yozing.",
     ["Sarlavha tanlang: «Suvni tejaymiz».", "Reja: nima uchun tejaymiz, qanday tejaymiz, natija nima."],
     "Biz suvni asraymiz. Buvim jo‘mrakni vaqtida yopadilar. Men ham suvni bekorga oqizmayman.",
     35, "Biz isrofgarchilikka yo‘l qo‘ymaslikka harakat qilamiz"),
    [
        ("Suvni tejash haqidagi bayonga qaysi sarlavha mos?", ["Suvni asraymiz", "Yangi qalamlar", "Qushlarning parvozi"], "Sarlavha matnning asosiy fikriga mos.", 35, "Matnga sarlavha qo‘ying"),
        ("Qaysi ketma-ketlik bayon yozishga yordam beradi?", ["matnni o‘qish, asosiy fikrni topish, reja asosida yozish", "oxirgi gapni tanlash, sarlavhani takrorlash", "sarlavha yozish, matnni o‘qimasdan yakunlash"], "Reja voqealar tartibini saqlashga yordam beradi.", 35, "shu reja asosida bayon yozing"),
        ("«Biz suvni asraymiz» gapining asosi qaysi?", ["biz — asraymiz", "suvni — asraymiz", "biz — suvni"], "Biz ega, asraymiz kesim.", 35, "Ikkinchi va uchinchi gapdagi bosh bo‘laklarni aniqlab"),
        ("«Buvim jo‘mrakni vaqtida yopadilar» gapidagi vaqtni bildiruvchi so‘zni toping.", ["vaqtida", "jo‘mrakni", "buvim"], "Qachon yopadilar? Vaqtida.", 35, "Biz isrofgarchilikka yo‘l qo‘ymaslikka harakat qilamiz"),
        ("Suvni tejash haqida qaysi gap bayonga mos keladi?", ["Keraksiz paytda jo‘mrakni yopamiz.", "Ko‘k daftarni stolga qo‘ydim.", "Qishda chang‘i uchdik."], "Birinchi gap tejash usulini ifodalaydi.", 35, "Biz isrofgarchilikka yo‘l qo‘ymaslikka harakat qilamiz"),
    ],
)

topic(
    "Gapda so‘zlarning bog‘lanishi: savolni bir so‘zdan boshqasiga berish",
    [
        ("So‘z juftligini topish", "Bog‘langan ikki so‘zni topish uchun savolni biridan ikkinchisiga bering. Masalan, tez sezadi birikmasida qanday sezadi? deb so‘raladi.",
         37, "Tulki hidni tez sezadi"),
        ("Gaplarni avval ajrating", "Matnni tahlil qilishdan oldin gap chegaralarini aniqlang. Belgilarni qo‘ying, so‘ng har gapdagi bog‘langan so‘z juftlarini toping.",
         41, "Matnda nechta gap bor? Tinish belgilarini qo‘yib"),
    ],
    ("Bir kesimga ikki savol", "«Tulki hidni tez sezadi» gapida «sezadi» so‘ziga bog‘langan ikki tafsilotni toping.",
     ["Nimani sezadi? Hidni.", "Qanday sezadi? Tez."],
     "hidni sezadi, tez sezadi", 37, "Tulki hidni tez sezadi"),
    [
        ("«Tulki hidni tez sezadi» gapida nimani? savoliga qaysi so‘z javob?", ["hidni", "tez", "tulki"], "Nimani sezadi? Hidni.", 37, "Tulki hidni tez sezadi"),
        ("«Gulzorda chiroyli gullar ochildi» gapida «chiroyli» qaysi so‘zga bog‘langan?", ["gullar", "ochildi", "gulzorda"], "Qanday gullar? Chiroyli gullar.", 40, "Gulzorda chiroyli gullar ochildi"),
        ("«U qishda sichqon ovlaydi» gapida qachon? savolini qaysi so‘zdan berasiz?", ["ovlaydi", "sichqon", "u"], "Qachon ovlaydi? Qishda.", 37, "U qishda sichqon ovlaydi"),
        ("«Havo aynidi men uyga chopdim». Ikki gapni to‘g‘ri ajratgan yozuv qaysi?", ["Havo aynidi. Men uyga chopdim.", "Havo. Aynidi men uyga chopdim.", "Havo aynidi men. Uyga chopdim."], "Har bir gap tugallangan fikrni ifodalaydi.", 41, "Tinish belgilarini qo‘yib, gaplarni ko‘chiring"),
        ("«Men uyga chopdim» gapida «uyga» bilan nima bog‘langan?", ["chopdim", "men", "ikkalasi"], "Qayerga chopdim? Uyga.", 41, "Savollar yordamida gaplardagi so‘zlarning o‘zaro boglanganini aniqlang"),
    ],
)

sys.exit(finish())
