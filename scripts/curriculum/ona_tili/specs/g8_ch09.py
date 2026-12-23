"""8-sinf, 1-qism. Insho yaratish va tahrir."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 9, "Insho yaratish va tahrir",
      "grade8/g8-ch09-insho-tahrir.json", first=28)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Qahramon xarakterini ochadigan dalil",
    ("Adabiy insho", "Asar yoki qahramon haqidagi fikrni matndagi voqea, so‘z yoki xatti-harakat bilan asoslang. Voqealarni sanab chiqish tahlilning o‘rnini bosa olmaydi.", 24, "Muayyan badiiy asar, undagi qahramonlar"),
    ("Rejadan xatboshiga", "Sevimli asaringizdan bir qahramonni tanlang. Kirishda tanlovingizni ayting. Asosiy qismni ikki voqeaga ajrating. Xulosada ular ochgan umumiy fazilatni baholang.", 24, "mufassal rejasini shakllantiring"),
    ("Dalil tanlash", "«Qahramon saxiy» degan fikrni qanday asoslash mumkin?", ["Uning nimadan voz kechganini toping.","Bu ish kimga foyda berganini ayting."], "Masalan, oxirgi nonini yo‘lovchi bilan bo‘lishgani uning saxiyligini ko‘rsatadi.", 24, "Muayyan badiiy asar, undagi qahramonlar"),
    [
        ("Adabiy mavzuni toping.", ["Alpomishning sadoqati","Suvning aylanishi","Mening mahallam"], "Birinchi mavzu doston qahramoniga qaratilgan.", 24, "Muayyan badiiy asar, undagi qahramonlar"),
        ("Jasoratga dalil qaysi?", ["Xavfda do‘stini qutqardi","U baland bo‘yli","U tez gapirdi"], "Xavfni yengish mardlikdan dalolat beradi.", 24, "Muayyan badiiy asar, undagi qahramonlar"),
        ("Ikki voqea qaysi qismda tahlil qilinadi?", ["asosiy qismda","kirishda","sarlavhada"], "Asosiy qismda dalillar ochiladi.", 24, "mufassal rejasini shakllantiring"),
        ("«U yaxshi» jumlasiga nima yetishmaydi?", ["aniq dalil","asar hajmi","sahifa raqami"], "Baho voqeaga tayanishi kerak.", 24, "Muayyan badiiy asar, undagi qahramonlar"),
        ("Xulosa qanday vazifa bajaradi?", ["fikrlarni umumlashtiradi","yangi voqeani boshlaydi","muallifni sanaydi"], "Xulosada dalillardan natija chiqariladi.", 24, "mufassal rejasini shakllantiring"),
    ])

practice(
    "Kuzatishdan shaxsiy xulosaga",
    ("Erkin mavzu", "Muallif mavzuni o‘z bilimi, kuzatishi va dunyoqarashi asosida ochadi. Erkinlik mavzudan chekinish huquqini bermaydi.", 24, "ERKIN MAVZUDAGI INSHOLAR"),
    ("Kitobdan nima oldim?", "Sizga bir muammoni hal qilishda yordam bergan kitobni eslang. Muammo, o‘qigan fikringiz va natijani uch xatboshida yozing.", 25, "Kitob – bilim manbayi"),
    ("Shaxsiy tajriba", "«Kitob bilim beradi» fikrini jonlantiring.", ["Aniq savol tanlang.","Kitobdan topilgan javobni ishga bog‘lang."], "Niholim so‘liy boshladi. Bog‘dorchilik kitobidan suv me’yorini bilib, uni parvarishlashni o‘rgandim.", 25, "Kitob – bilim manbayi"),
    [
        ("Erkin insho uchun mos mavzu qaysi?", ["Mahallamizdagi mehr","Alpomish obrazi","Fe’lning nisbatlari"], "Mahalla hayotini shaxsiy kuzatuvdan yozish mumkin.", 24, "ERKIN MAVZUDAGI INSHOLAR"),
        ("Kitobning foydasini qaysi dalil ochadi?", ["Xaritadan yo‘l topishni o‘rgandim","Muqova ko‘k","Kitob qalin"], "Olingan bilim ko‘rsatilgan.", 25, "Kitob – bilim manbayi"),
        ("Erkin inshoda qaysi manba ayniqsa muhim?", ["shaxsiy tajriba","faqat bob raqami","faqat lug‘at"], "Muallif o‘z qarashini bayon etadi.", 24, "ERKIN MAVZUDAGI INSHOLAR"),
        ("Nihol misolida muammo nima?", ["so‘lish","gullash","hosil"], "O‘simlik holati izlanishga sabab bo‘ldi.", 25, "Kitob – bilim manbayi"),
        ("Rejadagi begona bandni nima qilish kerak?", ["chiqarish","kengaytirish","takrorlash"], "Har band bosh fikrga xizmat qiladi.", 24, "ERKIN MAVZUDAGI INSHOLAR"),
    ])

practice(
    "Quyosh haqida ikki xil matn",
    ("Ikki xil bayon", "Ilmiy bayonda atama va aniq dalil, badiiy bayonda obraz va hissiy ifoda yetakchilik qiladi. Har ikkala matnda hodisa bir xil qolishi mumkin.", 28, "terminlar, ilmiy dalil va tushunchalardan"),
    ("Tong manzarasi", "Quyosh chiqqanda yorug‘likning o‘zgarishini kuzating. Kuzatuvingizni ikki jumlada xolis bayon qiling. So‘ng nurni jonlantirib qayta yozing.", 29, "«Quyosh» mavzusida badiiy va ilmiy matn"),
    ("Hodisa va obraz", "«Quyosh nuri hovliga tushdi» gapini badiiylashtiring.", ["Hodisani saqlang.","Nurga inson harakatini bering."], "Tong nuri hovlimizga sekingina qadam qo‘ydi.", 29, "AYNI BIR AXBOROTNI BADIIY VA ILMIY BAYON QILISH"),
    [
        ("Ilmiy jumlani tanlang.", ["Quyosh yulduzdir","Quyosh kuldi","Quyosh uyqudan turdi"], "Yulduz ilmiy tushuncha.", 28, "terminlar, ilmiy dalil va tushunchalardan"),
        ("«Nur erkaladi»da qanday vosita bor?", ["jonlantirish","sanoq","ta’rif"], "Nurga insonga xos harakat berilgan.", 29, "«Quyosh» mavzusida badiiy va ilmiy matn"),
        ("Uslub almashganda nima saqlanadi?", ["asosiy axborot","har bir sifat","so‘zlar soni"], "Bir hodisa ikki usulda beriladi.", 29, "AYNI BIR AXBOROTNI BADIIY VA ILMIY BAYON QILISH"),
        ("«Osmon chirog‘i»ni xolis nomlang. Gap kunduzgi yoritqich haqida.", "Quyosh", "Obraz o‘rniga aniq nom ishlatildi.", 28, "terminlar, ilmiy dalil va tushunchalardan"),
        ("Badiiy bayonga mos birikma qaysi?", ["oltin kokilli tong","yorug‘lik tezligi","nur yo‘nalishi"], "Kokil tongning obrazli tasvirini yaratadi.", 29, "«Quyosh» mavzusida badiiy va ilmiy matn"),
    ])

practice(
    "Bir mavzuga reja va ilmiy insho",
    ("Bir xatboshi, bir fikr", "Avval yoritiladigan savolni belgilang. Har bir xatboshida bitta asosiy fikrni oching. Dalilni xulosa bilan bog‘lang.", 28, "Har bir xatboshidagi asosiy fikrni"),
    ("Mustaqil ish", "«So‘z turkumlari» mavzusida reja tuzing. Ot va fe’lni alohida xatboshilarda misollar bilan tushuntiring. Oxirida ularni farqlash yo‘lini yozing.", 32, "YOZMA NAZORAT ISHI VA UNING TAHLILI"),
    ("Dalil keltirish", "«Gul» va «o‘sdi» so‘zlarini ilmiy izohlang.", ["Har biriga so‘roq bering.","Nom bilan harakatni ajrating."], "Gul nima so‘rog‘iga javob bo‘lgan ot, o‘sdi nima qildi so‘rog‘iga javob bo‘lgan fe’l.", 28, "aniq va lo‘nda ifodalanishi"),
    [
        ("Ot haqidagi bandga mos misol qaysi?", ["daraxt","yugurdi","tez"], "Daraxt predmetni nomlaydi.", 28, "Har bir xatboshidagi asosiy fikrni"),
        ("Ilmiy inshoga mos ifoda qaysi?", ["Fe’l harakatni bildiradi","So‘zlar raqsga tushdi","So‘z sehrdir"], "Ta’rif aniq berilgan.", 28, "aniq va lo‘nda ifodalanishi"),
        ("Yangi asosiy fikrni qayerdan boshlaysiz?", ["yangi xatboshidan","so‘z o‘rtasidan","sarlavha ichidan"], "Fikrlar chegarasi ajratiladi.", 28, "Har bir xatboshidagi asosiy fikrni"),
        ("«Yozdi» qaysi turkum?", "fe’l", "Nima qildi so‘rog‘iga javob beradi.", 28, "aniq va lo‘nda ifodalanishi"),
        ("Ikki turkumni qiyoslovchi yakun qaysi?", ["Ot nomlaydi, fe’l harakatni bildiradi","Kitobim qalin","Bahor keldi"], "Xulosa ikkala bandni birlashtiradi.", 28, "Har bir xatboshidagi asosiy fikrni"),
    ])

practice(
    "Inshoni mazmun va uslub jihatidan tekshirish",
    ("Teskari reja", "Tayyor inshoning har xatboshisini bir jumlaga qisqartiring. Natijani dastlabki reja bilan solishtirib, chekinish va takrorni toping.", 28, "bir jumlada ifodalashga harakat qiling"),
    ("Tahrir varag‘i", "Nazorat ishingizda atamalar tagiga chizing. Har biri uchun keltirilgan misolni belgilang. Mavzuga aloqasiz gapni o‘chirib, yetishmagan izohni kiriting.", 32, "YOZMA NAZORAT ISHI VA UNING TAHLILI"),
    ("Obrazni almashtirish", "«Fe’l gapga jon bag‘ishlaydi»ni ilmiy uslubda aniqlashtiring.", ["Ko‘chma ifodani toping.","Vazifani aniq ayting."], "Fe’l harakat yoki holatni bildiradi.", 28, "Ilmiy inshoda nutqning tasviriy vositalaridan"),
    [
        ("Qaysi ifoda ilmiy matnda tahrir talab qiladi?", ["so‘zlar jilmaydi","ot nomlaydi","fe’l tuslanadi"], "Jilmayish ko‘chma ma’noda kelgan.", 28, "Ilmiy inshoda nutqning tasviriy vositalaridan"),
        ("Ikki xatboshi mazmuni aynan bir xil. Muammo nima?", ["takror","imlo","urg‘u"], "Bir fikr qayta berilgan.", 28, "bir jumlada ifodalashga harakat qiling"),
        ("Teskari reja nimadan tuziladi?", ["xatboshilar mazmunidan","har bir harfdan","faqat sanadan"], "Har bo‘lim qisqa ifodalanadi.", 28, "bir jumlada ifodalashga harakat qiling"),
        ("«Gulladi»ni otga misol qilish qanday xato?", ["mazmuniy","tinish belgisi","talaffuz"], "Gulladi fe’lga misol bo‘ladi.", 28, "Ilmiy inshoda nutqning tasviriy vositalaridan"),
        ("Rejada bor fikr matnda yo‘q. Nima qilasiz?", ["dalilli xatboshi qo‘shaman","sarlavhani takrorlayman","vergul qo‘yaman"], "Yetishmayotgan mazmun tiklanadi.", 28, "bir jumlada ifodalashga harakat qiling"),
    ])

sys.exit(finish())
