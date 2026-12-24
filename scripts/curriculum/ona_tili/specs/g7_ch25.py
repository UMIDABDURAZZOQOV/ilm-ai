"""7-sinf, 1-qism. Yil yakuni. Mutolaa va matn sharhi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 25, "Yil yakuni. Mutolaa va matn sharhi",
      "grade7/g7-ch25-yil-mutolaa.json", first=65)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Tengdoshlar uchun jurnal sahifasi",
    ("Nashrlarni tanish", "Gazeta va jurnal davriy nashrlardir. Ensiklopediya tushunchalar haqida ma’lumot beradi. Badiiy kitobda obraz va voqealar orqali fikr ifodalanadi.", 200, "jurnal, gazeta, kitoblar"),
    ("Tahririyat", "Tengdoshlaringiz uchun jurnal nomi va shior tanlang. Mundarijaga uch rukn kiriting. Bitta sahifa tayyorlab, sherigingiz tavsiyasiga ko‘ra tahrirlang.", 201, "mundarijasi, ruknlari"),
    ("Ruknni tanlang", "O‘quvchilar sevgan hikoyasi haqidagi fikrlarini yuborishdi. Sahifani qanday nomlaysiz?", ["Materiallar umumiy mavzusini toping.","O‘quvchi ishtirokini ko‘rsating."], "“Kitobxon minbari” rukni mos keladi.", 201, "gazeta yoki jurnal sahifasini"),
    [
        ("Davriy nashrni tanlang.", ["Jurnal","Qissa","She’r"], "Jurnal sonlari ma’lum davrda chiqadi.", 200, "jurnal, gazeta, kitoblar"),
        ("Muntazam mavzuli bo‘lim nima deyiladi?", "rukn", "Rukn ostida yaqin mavzular jamlanadi.", 201, "mundarijasi, ruknlari"),
        ("“Jajji akademik” namunada qaysi nashr?", ["Jurnal","Gazeta","Ensiklopediya"], "U jadvalda jurnal sifatida keltirilgan.", 201, "gazeta yoki jurnal sahifasini"),
        ("Shior uchun qaysi gap mos?", ["O‘qi, izlan, kashf et!","Sahifa soni o‘n.","Navbatdagi raqam ikki."], "Qisqa da’vat nashr g‘oyasini ochadi.", 201, "mundarijasi, ruknlari"),
        ("Jurnal sahifasiga fikr bildirganda nima foydali?", ["Aniq tahrir taklifi","Faqat bosh irg‘ash","Satr sanash"], "Taklif keyingi nusxani yaxshilaydi.", 201, "gazeta yoki jurnal sahifasini"),
    ])

practice(
    "Qalamkashning so‘z tanlovi",
    ("Aniq so‘z", "So‘z boyligi tanlash imkonini beradi. Ijodkor vaziyatga eng mos so‘zni ishlatadi. “Yurdi”, “sudraldi”, “shoshildi” harakatni turlicha ko‘rsatadi.", 202, "Ijodkorning so‘z boyligi"),
    ("Dalilni sharhlang", "Matndagi kapitan yordamchisi va xokkeychi misollarini ajrating. Kasbiy mahorat bilan yozuvchining so‘z tanlovi orasidagi o‘xshashlikni ikki gapda izohlang.", 204, "kapitan yordamchisi"),
    ("Uslubni qiyoslang", "“Handalak isi dimog‘imga urildi” va “So‘z tanlash mas’uliyat talab etadi” farqi nimada?", ["Birinchisida hid tasvirlangan.","Ikkinchisida umumiy fikr aytilgan."], "Birinchisi manzarani his qildiradi, ikkinchisi mulohazaga undaydi.", 203, "Publitsistik asar"),
    [
        ("Yozuvchi mahorati nimada ko‘rinadi?", ["Mos so‘zni tanlashda","Barcha so‘zni birga ishlatishda","Satrni to‘ldirishda"], "O‘rinda qo‘llash muhim.", 205, "eng keraklisini tanlab"),
        ("Shoshilinch harakatga mos fe’lni tanlang.", ["Shoshildi","Mizg‘idi","To‘xtadi"], "Shoshilish tezlik va vaqt bilan bog‘liq.", 202, "Ijodkorning so‘z boyligi"),
        ("Publitsistik matn nimaga undaydi?", ["Fikr yuritishga","Faqat so‘z sanashga","Harf ko‘chirishga"], "U muhim masalani muhokamaga olib chiqadi.", 203, "Publitsistik asar"),
        ("Personaj so‘zining izohi qaysi?", ["Asar qahramoni","Nashriyot","Matn sarlavhasi"], "Personaj asardagi obraz.", 204, "kapitan yordamchisi"),
        ("Qaysi xulosa asosli?", ["Boy lug‘at tanlovni kengaytiradi.","Har bir so‘z hamma joyga mos.","Ko‘p yozishning o‘zi yetarli."], "Tanlash uchun muqobillar zarur.", 205, "eng keraklisini tanlab"),
    ])

practice(
    "Ibora, o‘xshatish va shakldosh",
    ("O‘xshatish vositasi", "Xira bulutning kirlangan dokaga o‘xshatilishida -dek vosita bo‘lgan. Ikki tasvirdagi umumiy belgi xiralikdir.", 207, "Kirlangan dokadek"),
    ("Lug‘at yarating", "Yoz so‘zini fasl va buyruq ma’nosida gapda ishlating. Sherigingiz bilan yana ikki shakldosh toping. Matndan ibora, ko‘makchi fe’l va qo‘shtirnoqli birlikni ajrating.", 207, "omonim so‘zlarni"),
    ("Iborani oching", "“U javob ustida bosh qotirdi” degani nima?", ["Gapda muammoni yechish haqida so‘z ketmoqda.","Iborani oddiy fe’lga almashtiring."], "U javobni topish uchun astoydil o‘yladi.", 206, "Namuna bosh qotirmoq"),
    [
        ("“Bosh qotirmoq”ning ma’nosi nima?", ["Chuqur o‘ylamoq","Dam olmoq","Shoshmoq"], "Ibora fikriy izlanishga oid.", 206, "Namuna bosh qotirmoq"),
        ("Badiiy matnda portret nima?", ["Qahramon qiyofasi tasviri","Mundarija","Asar sanasi"], "Personaj ko‘rinishi tavsiflanadi.", 206, "personajlar qiyofasining"),
        ("“Dokadek”da o‘xshatish vositasi qaysi?", ["-dek","-dan","-ga"], "-dek o‘xshashlikni bildiradi.", 207, "Kirlangan dokadek"),
        ("Qaysi gapda yoz fe’l?", ["Xat yoz.","Yoz keldi.","Yoz issiq."], "Birinchi gapda buyruq berilgan.", 207, "omonim so‘zlarni"),
        ("Shakldosh so‘zlarda nima bir xil?", ["Shakl","Ma’no har doim","Vazifa har doim"], "Bir shakl turli ma’no bildiradi.", 207, "omonim so‘zlarni"),
    ])

practice(
    "Matndagi vaqt va foizlarni o‘qish",
    ("Matn ko‘rsatkichlari", "“Unutish yoyi” parchasida 30 kun uchun 90 foiz, bir soat uchun 50 foiz unutilishi misol qilinadi. Bu raqamlarni matn muallifining bayoni sifatida keltiring. Har bir o‘quvchining natijasi bir xil deb xulosa qilmang.", 208, "90 foizini 30 kun"),
    ("Ikki tadqiqot", "Ebbinhaus va Kerfut bilan bog‘liq qismlarni qiyoslang. Jadvalga olim nomi, kuzatilgan hodisa va takrorlashning o‘rnini yozing.", 211, "Kris Kerfutning tajribasi"),
    ("Sonlarni moslang", "O‘ndan to‘qqiz ulush qaysi foizga teng?", ["O‘ndan bir ulush o‘n foiz.","To‘qqizta shunday ulushni oling."], "O‘ndan to‘qqiz 90 foizdir.", 210, "10 dan 9 qismini"),
    [
        ("Matndagi 90 foiz uchun necha kun berilgan? Raqam yozing.", "30", "Matnda 30 kun misoli keltiriladi.", 208, "90 foizini 30 kun"),
        ("Bir soatga oid ko‘rsatkich qaysi?", ["50 foiz","90 foiz","5 foiz"], "Parchada bir soatga 50 foiz moslangan.", 209, "bir soatdan so‘ng"),
        ("Matn boshida qaysi olim tilga olinadi?", ["Herman Ebbinhaus","Kris Kerfut","Abu Ali ibn Sino"], "Kirish Ebbinhaus faoliyatidan boshlanadi.", 208, "90 foizini 30 kun"),
        ("“Qancha vaqt?”ga mos javob qaysi?", ["30 kun","90 foiz","9 qism"], "Kun vaqt birligidir.", 210, "10 dan 9 qismini"),
        ("Tajriba haqida javobni nimaga tayab tanlaysiz?", ["Matndagi tavsifga","Ism uzunligiga","Javob tartibiga"], "Tadqiqot usuli matndan aniqlanadi.", 211, "Kris Kerfutning tajribasi"),
    ])

practice(
    "Oraliq takrorlash bo‘yicha yo‘riqnoma",
    ("Matndagi ibora", "“Dog‘da qoldirmoq” bu yerda yengmoq ma’nosida. Muallif unutishga qarshi oraliq bilan takrorlashni shunday obrazli ataydi.", 212, "dog‘da qoldirish"),
    ("Tartibni tiklang", "Bir so‘zni tanlang. Matnda berilgan vaqtlarni jadvalga qo‘ying. Har safar eslagan ma’noni yozing, keyin lug‘at bilan tekshiring.", 212, "Bir haftadan keyin"),
    ("Yo‘riqnomaga aylantirish", "Parchadagi vaqtlarni qisqa buyruq gapda ifodalang.", ["Birinchi muddatni belgilang.","Keyingi ikki vaqtni tartiblang."], "O‘n daqiqadan so‘ng, ertasi kuni va bir haftadan keyin takrorlang.", 212, "10 daqiqadan so‘ng"),
    [
        ("“Dog‘da qoldirish”ga mos fe’lni belgilang.", ["Yengish","Bo‘yash","Unutish"], "Sarlavha ma’nosiga mos izoh yengishdir.", 213, "sarlavhadagi “yengish”"),
        ("Birinchi oraliq necha daqiqa? Raqam yozing.", "10", "Matnda o‘n daqiqa berilgan.", 212, "10 daqiqadan so‘ng"),
        ("Ertasi kundan keyingi navbatdagi oraliq qaysi?", ["Bir hafta","Bir yil","Bir soniya"], "Keyingi qadam bir haftadan keyin.", 212, "Bir haftadan keyin"),
        ("Yo‘riqnomaga mos shaklni tanlang.", ["Takrorlang","Takrorlandi","Takrorlagan"], "Buyruq mayli amalni ko‘rsatadi.", 212, "10 daqiqadan so‘ng"),
        ("“Oraliq tashlab” qanday tartibni bildiradi?", ["Vaqt o‘tkazib qaytishni","Hammasini bir paytda bajarishni","Hech qaytmaslikni"], "Mashqlar orasida vaqt bor.", 212, "dog‘da qoldirish"),
    ])

sys.exit(finish())
