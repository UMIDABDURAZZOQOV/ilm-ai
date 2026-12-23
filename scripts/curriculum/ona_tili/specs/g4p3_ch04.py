"""4-sinf, 3-qism. Intervyu, shakl va xususiyat, sifatli birikmalar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p3", 4, "Intervyu, shakl va xususiyat, sifatli birikmalar",
      "grade4/g4p3-ch04-intervyu-shakl-xususiyat.json", first=13)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Men Vatanimni sevaman. Intervyu va xat",
    ("Suhbatning tartibi", "Suhbatdoshingizni tanishtiring. Vatan haqida fikrini so‘rang. Javobini tinglab, shu fikrga bog‘liq ikkinchi savolni bering. Oxirida minnatdorlik bildiring.", 33, "intervyu tayyorlang va taqdim eting"),
    ("Uyimizdan xabar", "Uzoqdagi akangizga xat yozing. Salomlashing, holini so‘rang, uydagi yangilikni ikki sifat bilan tasvirlang va xayrlashing. So‘ng o‘tmishga sayohatni tasavvur qilib, jasur ajdodingizga beradigan savolingiz haqida uch gap yozing.", 34, "Xatingizda sifatlardan o‘rinli foydalaning"),
    ("Keyingi savol", "Suhbatdoshingiz «Yurtimning qadimiy shaharlarini sevaman» dedi. Suhbatni davom ettiring.", ["Javobdagi qadimiy shaharlar birikmasini ajrataman.","Qaysi shahar yoqqani va sababini so‘rayman."], "Qaysi qadimiy shahar sizga ko‘proq yoqadi? Nima uchun?", 33, "intervyu tayyorlang va taqdim eting"),
    [
        ("Intervyu boshida qaysi gap o‘rinli?", ["Bugungi suhbatdoshimiz sinfdoshim Madina.","Suhbat uchun rahmat.","Xayr, sog‘ bo‘ling!"], "Dastlab suhbatdosh tinglovchilarga tanishtiriladi.", 33, "intervyu tayyorlang va taqdim eting"),
        ("Qaysi savol batafsil javobga undaydi?", ["Mahallangizni qanday obod qilardingiz?","Mahallangiz bormi?","Siz o‘quvchimisiz?"], "Qanday? so‘rog‘i ish rejasini tushuntirishga undaydi.", 33, "intervyu tayyorlang va taqdim eting"),
        ("«Aziz akajon, sog‘lig‘ingiz yaxshimi?» jumlasida akajon so‘ziga bog‘langan sifatni yozing.", "aziz", "Aziz so‘zi murojaatdagi mehrni ifodalaydi.", 34, "Xatingizda sifatlardan o‘rinli foydalaning"),
        ("Xatning uy yangiliklari qismiga qaysi gap mos?", ["Bog‘imizda oq gullar ochildi.","Assalomu alaykum!","Xayr, akajon!"], "Birinchi yangilik gullarning ochilganidir.", 34, "Xatingizda sifatlardan o‘rinli foydalaning"),
        ("«Mard ajdodlar» birikmasida mard o‘rniga yaqin ma’noli sifat tanlang.", ["jasur","baland","qadimiy"], "Jasur va mard botirlikni bildiradi.", 35, "mard va jasur ajdodlarimizdan"),
    ])

practice(
    "Buyumning shakli va hajmini tasvirlaymiz",
    ("Shakl va hajm", "Uzunchoq, dumaloq, yassi kabi sifatlar narsaning shaklini bildiradi. Mayda va yirik uning hajmini bildiradi. Kichik va katta koptokning shakli bir xil bo‘lishi mumkin.", 36, "Pista uzunchoq va mayda"),
    ("Yaqinlarimga yordam", "Sizga g‘amxo‘rlik qilgan kishiga qanday yordam bera olishingizni uch gapda yozing. Biror buyumni tasvirlasangiz, uning shakli yoki hajmini bildirgan sifatni belgilang.", 38, "Fikringizni 3-4 ta gap bilan yozing"),
    ("Pistani ta’riflaymiz", "«Pista uzunchoq va mayda» gapidagi ikki belgi bir xilmi?", ["Pista qanday ko‘rinishda? Uzunchoq.","Hajmi qanday? Mayda."], "Uzunchoq shaklni, mayda hajmni bildiradi.", 36, "Pista uzunchoq va mayda"),
    [
        ("«Dumaloq, shirin, oq tort» birikmasidan shakl belgisini yozing.", "dumaloq", "Shirin ta’mni, oq rangni bildiradi.", 36, "Pista uzunchoq va mayda"),
        ("«Uzunchoq, mayda pista» birikmasida hajmni bildirgan sifatni yozing.", "mayda", "Mayda so‘zi donaning kichikligini anglatadi.", 36, "Pista uzunchoq va mayda"),
        ("Qaysi ikki sifat faqat shaklni bildiradi?", ["yassi, dumaloq","qizil, oq","shirin, taxir"], "Ikkala so‘z ham buyumning ko‘rinishini tasvirlaydi.", 36, "Pista uzunchoq va mayda"),
        ("«Ko‘rkam Vatan» birikmasida qaysi so‘z sifat?", "ko‘rkam", "Qanday Vatan? Ko‘rkam Vatan.", 37, "Ko‘rkam Vatan qo‘ynida"),
        ("Yordam haqida qaysi gapda shakl bildiruvchi sifat bor?", ["Dumaloq stolni artdim.","Idishlarni yuvdim.","Gullarga suv quydim."], "Dumaloq so‘zi stolning shaklini bildiradi.", 38, "Fikringizni 3-4 ta gap bilan yozing"),
    ])

practice(
    "Xususiyatdan qahramonni topamiz",
    ("Xislatni ifodalash", "Rostgo‘y, saxiy, jasur sifatlari kishining qanday yo‘l tutishini bildiradi. Xususiyatni bilish uchun uning qilgan ishiga e’tibor bering.", 42, "Sifatlarni ma‘nosiga ko‘ra guruhlarga ajratib yozing"),
    ("Topishmoq ayting", "Bir hayvonni nomlamay tasvirlang. Bo‘yi, rangi va unga xos odatni ayting. Do‘stingiz qaysi belgi orqali javob topganini tushuntirsin.", 39, "topishmoq qilib ayting"),
    ("Qaysi jonivor?", "«Juda kichkinaman. Mehnatkashman. Donni saf bo‘lib inimizga tashiymiz». Bu nima?", ["Kichkina so‘zi hajmni bildiradi.","Mehnatkashligi va saf bo‘lib yurishi jonivorni tanishga yordam beradi."], "Bu chumoli. Uning xususiyati mehnatkashlik.", 41, "Topishmoqlarning javobini toping"),
    [
        ("«Ertakdagi ayyor tulki» birikmasidan xususiyatni yozing.", "ayyor", "Ayyor tulkining ertakdagi fe’l-atvorini bildiradi.", 39, "topishmoq qilib ayting"),
        ("«Fil katta, quyon kichkina» gapida qaysi belgi qiyoslangan?", ["Hajm","Rang","Xulq"], "Katta va kichkina o‘lchamni bildiradi.", 40, "fil katta - quyon kichkina"),
        ("Doimo haqiqatni aytadigan odamga mos sifat qaysi?", ["rostgo‘y","qaysar","chaqqon"], "Rostgo‘y odam rost gapiradi.", 42, "Sifatlarni ma‘nosiga ko‘ra guruhlarga ajratib yozing"),
        ("«Sariq, dumaloq, saxiy» ichidan xislatni yozing.", "saxiy", "Saxiy odam borini boshqalar bilan baham ko‘radi.", 42, "Sifatlarni ma‘nosiga ko‘ra guruhlarga ajratib yozing"),
        ("«Oppoq, uzun quloqli, hurkak quyon» birikmasida xulqni bildirgan so‘zni yozing.", "hurkak", "Hurkak deganda tez cho‘chiydigan jonivorni tushunamiz.", 41, "Topishmoqlarning javobini toping"),
    ])

practice(
    "Matndan sifat va otni juftlab ko‘chiramiz",
    ("Sifatning jufti", "Sifat, odatda, otga bog‘lanadi. Matndan birikmani ajratganda ikkalasini yonma-yon, alohida so‘z qilib yozamiz. Qanday qaymoq? Sovuq qaymoq.", 43, "Sovuq qaymoq, sutli asal, shirin muz"),
    ("Bir otga bir nechta belgi", "Sifatlarni sanaganda har birini o‘zi bog‘langan ot bilan tekshirib chiqing. «Oppoq, nafis bulutlar» birikmasida ikkala sifat ham bulutlarni tasvirlaydi.", 44, "Tiniq, ko‘m-ko‘k osmonda oppoq, nafis bulutlar"),
    ("Ikki guruh", "«Tiniq, ko‘m-ko‘k osmonda oppoq, nafis bulutlar suzadi» gapidagi sifatlarni guruhlang.", ["Osmon qanday? Tiniq, ko‘m-ko‘k.","Bulutlar qanday? Oppoq, nafis."], "Osmonga ikki, bulutlarga ikki sifat bog‘langan. Jami to‘rtta sifat bor.", 44, "Tiniq, ko‘m-ko‘k osmonda oppoq, nafis bulutlar"),
    [
        ("«Sovuq qaymoq» birikmasidagi otni yozing.", "qaymoq", "Sovuq belgisi qaymoqqa tegishli.", 43, "Sovuq qaymoq, sutli asal, shirin muz"),
        ("«Sutli asal» birikmasida qanday? so‘rog‘iga javobni yozing.", "sutli", "Asalning belgisi sutli so‘zi bilan berilgan.", 43, "Sovuq qaymoq, sutli asal, shirin muz"),
        ("«Shirin muz eridi» gapidan sifat va otni tanlang.", ["shirin muz","muz eridi","shirin eridi"], "Shirin so‘zi muzning mazasini bildiradi.", 43, "Sovuq qaymoq, sutli asal, shirin muz"),
        ("«Tiniq osmonda nafis bulutlar suzdi» gapida nafis qaysi so‘zga bog‘langan? Gapdagi shaklini yozing.", "bulutlar", "Qanday bulutlar? Nafis bulutlar.", 44, "Tiniq, ko‘m-ko‘k osmonda oppoq, nafis bulutlar"),
        ("«Tiniq, ko‘m-ko‘k osmon» birikmasida nechta sifat bor?", ["Ikkita","Uchta","Bitta"], "Ko‘m-ko‘k bitta kuchaytirilgan sifatdir.", 44, "Tiniq, ko‘m-ko‘k osmonda oppoq, nafis bulutlar"),
    ])

practice(
    "Azamatning guli. Sifatning gapdagi vazifasi",
    ("Qaysi bo‘lak?", "«Kichkina g‘uncha ochildi» gapida g‘uncha ega, ochildi kesim. Kichkina so‘zi g‘unchaning belgisini aniqlab, ikkinchi darajali bo‘lak vazifasida kelgan.", 46, "Gapdagi vazifasini tegishlicha belgilang"),
    ("Qahramonga baho bering", "Azamat gulning g‘unchasini uzmoqchi bo‘ldi, lekin uni uzmadi. Nega bunday qilganini ikki gapda tushuntiring. Bolaga mos sifat tanlab, uni ot bilan birga yozing.", 46, "Azamat esa yaxshi bola"),
    ("Fikrni tekshiring", "«Sersuv, shirin, tukli shaftoli oldik» gapida bitta sifat bor deyish to‘g‘rimi?", ["Qanday shaftoli? Sersuv, shirin, tukli.","Uchala so‘z bitta otga bog‘lansa ham, har biri alohida belgini bildiradi."], "Fikr noto‘g‘ri. Uchta sifat bor.", 45, "Sersuv, shirin, tukli shaftoli"),
    [
        ("«Shirin, tukli shaftoli» birikmasida sifatlar qaysi otga bog‘langan?", "shaftoli", "Har ikki belgi mevaga tegishli.", 45, "Sersuv, shirin, tukli shaftoli"),
        ("«Kichkina g‘uncha ochildi» gapida kichkina qanday bo‘lak?", ["Ikkinchi darajali bo‘lak","Ega","Kesim"], "U g‘uncha so‘zini aniqlaydi.", 46, "Gapdagi vazifasini tegishlicha belgilang"),
        ("«Azamat yaxshi bola» gapidan sifatni yozing.", "yaxshi", "Qanday bola? Yaxshi bola.", 46, "Azamat esa yaxshi bola"),
        ("«Tikansiz gul ochildi» gapidan sifatni o‘z oti bilan tanlang.", ["tikansiz gul","gul ochildi","tikansiz ochildi"], "Tikansiz gulning belgisini bildiradi.", 46, "Gapdagi vazifasini tegishlicha belgilang"),
        ("Azamat g‘unchani asraganini qaysi gap tushuntiradi?", ["U gulning ochilishini kutdi.","U hamma gullarni uzdi.","U g‘unchani sindirdi."], "G‘unchani uzmay kutsa, gul ochilishi mumkin.", 46, "Azamat esa yaxshi bola"),
    ])

sys.exit(finish())
