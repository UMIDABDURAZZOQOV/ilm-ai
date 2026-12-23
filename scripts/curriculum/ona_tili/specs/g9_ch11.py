"""9-sinf, 1-qism. Ergashgan gap tahlili."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 11, "Ergashgan gap tahlili",
      "grade9/g9-ch11-ergash-tahlil.json", first=24)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Avloniy hikmatidagi nur",
    ("Hikmatni ochish", "Avloniy hayoni nurga o‘xshatadi. Nurdirki so‘zidagi -ki keyingi izohni bog‘laydi. Ikkinchi qism insonning shu nurga ehtiyojini ochadi.", 60, "Hayo dilni ravshan"),
    ("Og‘zaki davom", "Hayo haqidagi fikrni bugungi tilda ayting. Odobli muomala ko‘ringan bitta hayotiy misol bilan kengaytiring.", 60, "Gapni kengaytirib, og‘zaki"),
    ("Eski shakl", "«Ziyosiga muhtojdur»ni zamonaviy shaklga o‘tkazing.", ["Ziyoni yorug‘lik bilan almashtiring.","Bog‘lamani yangilang."], "Yorug‘ligiga muhtojdir.", 60, "ma‘naviy nurning ziyosiga"),
    [
        ("Hayo nimaga qiyoslangan?", ["nurga","toshga","daryoga"], "Dilni ravshan qilish haqida so‘z boradi.", 60, "Hayo dilni ravshan"),
        ("Nurdirki so‘zida qismlarni nima bog‘laydi?", ["-ki","-sa","-mi"], "Izoh -ki orqali bog‘langan.", 60, "Hayo dilni ravshan"),
        ("Ziyoga ma’nodosh so‘zni tanlang.", ["yorug‘lik","qorong‘ilik","tovush"], "Ziyo nur ma’nosida.", 60, "ma‘naviy nurning ziyosiga"),
        ("Muhtojdur shaklini yangilang.", "muhtojdir", "Hozirgi bog‘lama -dir.", 60, "ma‘naviy nurning ziyosiga"),
        ("Hikmatga mos misol qaysi?", ["Suhbatdoshimga muloyim javob berdim","Eshik ochildi","Havo sovidi"], "Muomala odobi hayotiy dalildir.", 60, "Gapni kengaytirib, og‘zaki"),
    ])

practice(
    "Kimki bilan boshlangan fikrni tugatish",
    ("Nisbiy juftlik", "Kimki shaxsni umumiy tarzda bildiradi. Bosh gapdagi u yoki o‘sha shu shaxsga ishora qiladi. Bo‘lsa shakli ergash qismni bosh gapga bog‘laydi.", 61, "Kimki mehnatsevar va g‘ayratli"),
    ("Qolipdan matnga", "Mehnatsevarlik haqidagi gapni tugating. Shu mazmunga bir misol keltiring. So‘ng «Maqsadim shuki» deb boshlangan gap bilan yakunlang.", 61, "Ergash gapni bosh gapga"),
    ("Ikki yo‘l", "«Kimki izlansa, u topadi» bilan «Gap shuki, vaqt oz»da bog‘lanishni aniqlang.", ["Birinchisida kimki va u ni juftlang.","Ikkinchisida shuni izohlovchi qismni toping."], "Birinchisida nisbiy so‘zlar va -sa, ikkinchisida -ki ishlatilgan.", 61, "Masalaning mohiyati shu ekanki"),
    [
        ("«Kimki izlansa, ... topadi»ga bir harfli olmosh yozing.", "u", "U kimki bilan bog‘lanadi.", 61, "Kimki mehnatsevar va g‘ayratli"),
        ("Izlansa qaysi maylda?", ["shart","buyruq","istak"], "-sa shartni bildiradi.", 61, "Kimki mehnatsevar va g‘ayratli"),
        ("«Kimki izlansa, u topadi»da bosh gap qaysi?", ["u topadi","kimki izlansa","kimki"], "Asosiy xabar shu yerda.", 61, "Kimki mehnatsevar va g‘ayratli"),
        ("«Gap shuki, vaqt oz»da nima izohlangan?", ["shu","vaqt","oz"], "Ko‘rsatish olmoshi mazmuni ochilgan.", 61, "Masalaning mohiyati shu ekanki"),
        ("Ergash qism oldin kelsa, qismlar chegarasida odatda nima kerak?", "vergul", "Misolda izlansa dan keyin vergul bor.", 61, "Ergash gapni bosh gapga"),
    ])

practice(
    "Qanchalik va shunchalik, maqsad va shart",
    ("Daraja qiyosi", "Qanchalik va shunchalik o‘zaro nisbatdagi darajani ko‘rsatadi. -sa qatnashgan har bir gapni faqat shart deb baholashdan oldin nisbiy so‘zlarni tekshiring.", 63, "Soy qanchalik tez oqsa"),
    ("Izohli tahlil", "Soy haqidagi jumlada bosh va ergash qismlarni ajrating. Keyin marosim vaqti haqidagi gapni tahlil qiling. Har biriga qismlar orasidagi munosabatni yozing.", 62, "ular o‘rtasidagi bog‘lanishni"),
    ("Maqsad", "«Hamma ulgursin deb, uchrashuvni kechroq belgiladik»ni tahlil qiling.", ["Nima maqsadda belgiladik deb so‘rang.","Deb oldidagi istakni ajrating."], "Hamma ulgursin deb — maqsadni bildirgan ergash qism.", 63, "Odamlar ishdan qolmasin deb"),
    [
        ("Qanchalik bilan juft keladigan so‘zni yozing.", "shunchalik", "Ikki daraja qiyoslanadi.", 63, "Soy qanchalik tez oqsa"),
        ("Oqsa fe’lidagi vosita qaysi?", ["-sa","-ki","-mi"], "Fe’l shart maylida.", 63, "Soy qanchalik tez oqsa"),
        ("«Qolmasin deb» nimani bildiradi?", ["maqsadni","o‘rinni","sonni"], "Ishdan qolmaslik ko‘zlangan.", 63, "Odamlar ishdan qolmasin deb"),
        ("«Ulgursin deb»da qismlarni bog‘lovchi so‘zni yozing.", "deb", "Istak bosh gapga deb bilan bog‘lanadi.", 63, "Odamlar ishdan qolmasin deb"),
        ("Tahlilda avval nimani ajratish kerak?", ["qismlar va kesimlarni","harflar sonini","muallif yoshini"], "Kesimlar grammatik asosni ko‘rsatadi.", 62, "ular o‘rtasidagi bog‘lanishni"),
    ])

practice(
    "Sanoqdan keyin ot va sabab izohi",
    ("Son va ot", "Aniq sanoq son bilan kelgan ot odatda birlik shaklida ishlatiladi. «Beshta daftar»da miqdor sonning o‘zidan anglashiladi.", 64, "sanog‘i aytilgan narsalarni"),
    ("Asosli tahrir", "Xonangizdagi uch turdagi buyumni sanab yozing. Har bir birikmada otning shaklini tekshiring. Qaroringizni chunki bilan boshlanadigan sabab orqali tushuntiring.", 65, "chunki sanoqning o‘zi"),
    ("Ortiqcha qo‘shimcha", "«O‘nta kitoblar oldim»ni tuzating.", ["Sanoqni toping.","Takroriy ko‘plik belgisini tushiring."], "O‘nta kitob oldim, chunki son miqdorni bildirib turibdi.", 65, "o‘nta kitoblar"),
    [
        ("Me’yoriy birikma qaysi?", ["o‘nta kitob","o‘nta kitoblar","o‘ntalar kitoblar"], "Sanoq yetarli.", 65, "o‘nta kitoblar"),
        ("«Uchta qalamlar»da qaysi qo‘shimcha ortiqcha?", ["-lar","-ta","-da"], "Ot birlikda qoladi.", 64, "sanog‘i aytilgan narsalarni"),
        ("Sababni boshlovchi bog‘lovchini yozing.", "chunki", "Sabab keyingi qismda ochiladi.", 65, "chunki sanoqning o‘zi"),
        ("«O‘n ikkita ...»ni kursi so‘zi bilan tugating.", "kursi", "Sanoqdan keyin ko‘plik qo‘shilmaydi.", 65, "o‘nta kitoblar"),
        ("«Kitoblar keldi»da -lar nega o‘rinli?", ["aniq son yo‘q","son ikki marta bor","fe’l yo‘q"], "Ko‘plikni ot bildiradi.", 64, "sanog‘i aytilgan narsalarni"),
    ])

sys.exit(finish())
