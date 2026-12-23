"""11-sinf, 2-qism. Matn tahlili va ish qog‘ozlari."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p2", 6, "Matn tahlili va ish qog‘ozlari",
      "grade11/g11p2-ch06-matn-hujjat.json", first=13)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Hikoya, tasvir, muhokama va kundalik",
    ("Matn tahlili", "Mavzuga mos sarlavha tanlang. Asosiy fikr va turini belgilang. Yozuvchi tanlagan so‘z va usulga dalil toping. Yakunda xulosani bitta jumlada ayting.", 74, "Mos sarlavha qo‘yish"),
    ("Kundalik sinovi", "Bir kuningizdan bitta voqeani izchil hikoya qiling. Joyni ikki sifat bilan tasvirlang. So‘ng voqea sizga nega ta’sir etganini asoslang.", 78, "Siz ham kundalik tuting"),
    ("Matn maqsadi", "«Kundalik foydali, chunki kechagi xatoni anglashga yordam beradi» qanday matnga asos bo‘ladi?", ["Hukmni ajrating.","Sababni toping."], "Muhokama matniga. Foyda sababi bilan izohlangan.", 76, "Muhokama matni va uning tahlili"),
    [
        ("Sarlavha nimaga mos keladi?", ["mazmunga","shriftga","varaq soniga"], "Matn mavzusi aks etadi.", 74, "Mos sarlavha qo‘yish"),
        ("Joy belgilari qaysi matnda yetakchi?", ["tasviriy matnda","hikoyada","bayonnomada"], "Belgilar tasvir yaratadi.", 75, "Tasviriy matn va uning tahlili"),
        ("Sabab bog‘lovchisini misoldan yozing.", "chunki", "U dalilni kiritgan.", 76, "Muhokama matni va uning tahlili"),
        ("«Avval keldim, so‘ng yozdim»da nima bor?", ["izchil voqea","belgi ro‘yxati","izoh"], "Harakatlar ketma-ket.", 78, "Siz ham kundalik tuting"),
        ("Yakuniy xulosa uchun nechta jumla tavsiya qilinadi? Raqam yozing.", "1", "Bir jumlada mazmun jamlanadi.", 74, "Mos sarlavha qo‘yish")
    ])

practice(
    "Mustahkamlash. Nobel matni va qo‘shimcha tanlovi",
    ("Shakl ma’noni o‘zgartiradi", "«Anhor suvi oy nurida jilvalanadi» gapining egasi suv, «Anhor suvida oy nuri jilvalanadi» gapining egasi nur. -da o‘rin yoki sharoitni belgilab, so‘zlarning vazifasini o‘zgartiradi.", 81, "Anhor suvida oy nuri"),
    ("Tinglab tekshiring", "Nobel haqidagi matndan vasiyat va mukofot berish boshlanishiga tegishli sanalarni yozing. Oraga mavzudan tashqari bir gap kiriting. Sherigingiz undan voz kechish sababini tushuntirsin.", 78, "Taniqli shved ixtirochisi"),
    ("Fikrlar zanjiri", "«Nobel vasiyat qildi. Bugun shamol esdi. Mukofot berila boshlandi»ni tahrirlang.", ["Mavzuga begona xabarni toping.","Qolgan ikki gapni bog‘lang."], "Nobel vasiyat qildi. Keyinchalik mukofot berila boshlandi.", 80, "fikrlar zanjiridan uzilib"),
    [
        ("Vasiyat yili qaysi?", ["1895","1901","1968"], "Vasiyat birinchi sanaga tegishli.", 78, "Taniqli shved ixtirochisi"),
        ("Mukofot berila boshlagan yilni yozing.", "1901", "Parchada boshlanish yili ko‘rsatilgan.", 78, "Taniqli shved ixtirochisi"),
        ("Misolda begona xabar nima haqida?", ["shamol","mukofot","vasiyat"], "U matn zanjirini uzadi.", 80, "fikrlar zanjiridan uzilib"),
        ("«Anhor suvida oy nuri jilvalanadi»da ega qaysi so‘z?", "nuri", "Nima jilvalanadi? Oy nuri.", 81, "Anhor suvida oy nuri"),
        ("Suvida so‘zidagi kelishik qo‘shimchasini yozing.", "-da", "O‘rin-payt kelishigi.", 81, "Anhor suvida oy nuri")
    ])

practice(
    "Sinf majlisidan bayonnoma va ko‘chirma",
    ("Tanlab ko‘chirish", "Bayonnoma majlis masalalarini qayd etadi. Ko‘chirmada zarur masala va unga tegishli qaror beriladi. Sana, raqam, tashkilot va tasdiqlash ma’lumotlarini tekshiring.", 85, "kerakli masala bo‘yicha"),
    ("Amaliy hujjat", "Insho tanlovi va internet madaniyati haqidagi ikki bandli majlis loyihasini tuzing. Faqat ikkinchi masala uchun ko‘chirma tayyorlang. O‘quv namunasida imzo joyini bo‘sh qoldiring.", 82, "Internetdan foydalanish madaniyati"),
    ("Qaror matni", "«Kitobxonlik haftasini muhokama qildik»ni qarorga aylantiring.", ["Aniq ishni belgilang.","Qaror shaklini tanlang."], "Kitobxonlik haftasi o‘tkazilsin.", 84, "Bayonnoma matnining tarkibiy"),
    [
        ("Ikkinchi masala qaysi?", ["internet madaniyati","insho tanlovi","sport"], "Kun tartibida ikkinchi o‘rinda.", 82, "Internetdan foydalanish madaniyati"),
        ("Ko‘chirmaga qaysi qaror olinadi?", ["kerakli masalaniki","barcha tashkilotlarniki","istalgan yig‘ilishniki"], "Maqsadga mos band tanlanadi.", 85, "kerakli masala bo‘yicha"),
        ("Majlis vaqti qaysi qismdan bilinadi?", ["sanadan","imzodan","ismdan"], "Sana yig‘ilish kunini ko‘rsatadi.", 84, "Bayonnoma matnining tarkibiy"),
        ("Nusxa bilan bog‘liq nima tekshiriladi?", ["tasdiq belgisi","qofiya","rang"], "Ko‘chirma tasdiqlanishi ko‘rsatilgan.", 86, "Nusxa tasdiqlanganligi"),
        ("Qarorga mos shakl qaysi?", ["bajarilsin","bajardimmi","bajarardim"], "Topshiriq mazmuni beriladi.", 84, "Bayonnoma matnining tarkibiy")
    ])

practice(
    "Shaxsiy xat, so‘rovnoma va tavsiyanoma",
    ("Xatning maqsadi", "Shaxsiy xatda yaqinlik, idoraga yo‘llangan so‘rovda aniq ma’lumot olish, tavsiyanomada esa kishining muayyan ishga munosibligini asoslash ustun.", 86, "xat namunalari bilan"),
    ("Uch namuna", "Do‘stga xat va tashkilotga so‘rovning umumiy hamda farqli qismlarini yozing. Sinfdoshingizni kitobxonlik klubi yetakchiligiga tavsiya qilib, bitta tekshiriladigan dalil keltiring.", 88, "Tavsiyanoma namunalari"),
    ("Dalilli tavsiya", "«U faol» jumlasini kuchaytiring.", ["Qanday ish qilganini ayting.","Ishni vazifaga bog‘lang."], "U uch marta kitob muhokamasini boshqardi. Uni klub yetakchiligiga tavsiya qilaman.", 89, "kasbiy salohiyatini"),
    [
        ("«Sevimli farzandimiz» qaysi xatga xos?", ["shaxsiy xatga","bayonnomaga","hisobotga"], "Oilaviy yaqinlik bildirilgan.", 87, "Sevimli farzandimiz"),
        ("Hujjatga oid ma’lumot so‘rash uchun qaysi namuna mos?", ["so‘rovnoma","tabriknoma","masal"], "Aniq javob kutiladi.", 86, "xat namunalari bilan"),
        ("Nomzodni asoslab taklif etuvchi hujjatni yozing.", "tavsiyanoma", "Shaxs tavsiya etiladi.", 88, "Tavsiyanoma namunalari"),
        ("Qaysi dalil kuchli?", ["U uch yig‘ilishni boshqardi","U zo‘r","U ajoyib"], "Vazifa va son aniq.", 89, "kasbiy salohiyatini"),
        ("Ikki xatning umumiy jihati qaysi?", ["murojaat qilinuvchi bor","ikkalasi she’r","ikkalasi qaror"], "Xat kimgadir yo‘llanadi.", 86, "xat namunalari bilan")
    ])

practice(
    "Masaldagi arzi hol",
    ("Murojaatning uch tomoni", "Arzi holda kim yozgani, kimga murojaat qilingani va qanday muammo ko‘tarilgani ajratiladi. Masalda hayvonlar insoniy munosabatlarni ifodalaydi.", 89, "Sher nomiga Quyon yozdi"),
    ("Tahlil va yozuv", "Quyonning muammosi kimga topshirilganini kuzating. Shikoyatni undan manfaatdor tomonga berish oqibatini izohlang. O‘quv vaziyatiga oid xolis murojaat yozing.", 90, "Masalda ko‘tarilgan mavzu"),
    ("Masalni qisqartirish", "«Sher arizani o‘zi ko‘rib chiqdi» to‘g‘rimi?", ["Sher kimga topshirganini toping.","Keyingi topshiriqni kuzating."], "Yo‘q. Sher ishni Ayiqqa yuklagan, Ayiq esa Bo‘riga topshirgan.", 90, "Ayiqqa yukladi hal"),
    [
        ("Arzi holni kim yozdi?", "Quyon", "Masalda murojaat qiluvchi Quyon.", 89, "Sher nomiga Quyon yozdi"),
        ("Xat kimga yozilgan?", "Sherga", "Sher nomiga yuborilgan.", 89, "Sher nomiga Quyon yozdi"),
        ("Sher ishni kimga topshirdi?", "Ayiqqa", "Masala Ayiqqa yuklangan.", 90, "Ayiqqa yukladi hal"),
        ("Shikoyat kim haqida?", ["Bo‘ri","Quyon","Sher"], "Quyon Bo‘ridan zarar ko‘rgan.", 90, "Ayiqqa yukladi hal"),
        ("Murojaatda nima aniq bo‘lishi zarur?", ["muammo va iltimos","qofiya va vazn","rang va hajm"], "Masala tushunarli bayon etiladi.", 90, "Masalda ko‘tarilgan mavzu")
    ])

sys.exit(finish())
