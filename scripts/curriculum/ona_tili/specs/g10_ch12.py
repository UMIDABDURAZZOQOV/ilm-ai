"""10-sinf, 1-qism. Jamiyat va shaxs mas’uliyati."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 12, "Jamiyat va shaxs mas’uliyati",
      "grade10/g10-ch12-shaxs-masuliyati.json", first=27)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Behbudiy maqolasida eskirgan shakl va tanqid",
    ("Davr tili", "Eski shaklni zamonaviylashtirganda muallif fikri va bahosini saqlang. «Kemirguvchi» bugungi «kemiruvchi»ga mos. Sarlavhada u asta-sekin zarar yetkazishni anglatadi.", 31, "Eskirgan so‘zlar va qo‘shimchalarga"),
    ("Maqola tahlili", "Muallif marosimga ortiqcha vaqt sarflashni qanday baholaydi? Dalil sifatida vaqt ifodasini keltiring. Bir jumlani hozirgi imloga moslab yozing.", 31, "hatto oylar ila ishdan"),
    ("Sarlavhani sharhlash", "Illat qanday qilib kemiradi?", ["So‘zning odatdagi harakat ma’nosini eslang.","Jamiyatga zarar bilan bog‘lang."], "Illat insonning vaqti va imkoniyatini sekin kamaytiradi.", 31, "BIZNI KEMIRGUVCHI ILLATLAR"),
    [
        ("Kemirguvchi so‘zining bugungi shaklini yozing.", "kemiruvchi", "Sifatdosh shakli yangilandi.", 31, "Eskirgan so‘zlar va qo‘shimchalarga"),
        ("«Ila»ga mos ko‘makchini yozing.", "bilan", "Birgalik ma’nosini beradi.", 31, "hatto oylar ila ishdan"),
        ("Illatga yaqin ma’no qaysi?", ["yomon odat","foydali ish","g‘alaba"], "Salbiy baho bor.", 31, "BIZNI KEMIRGUVCHI ILLATLAR"),
        ("Muallif nimani dalil qiladi?", ["ishdan uzoq qolishni","kitob o‘qishni","yo‘l uzunligini"], "Hafta va oylar sanaladi.", 31, "hatto oylar ila ishdan"),
        ("Kemirish sarlavhada qanday ma’noda?", ["ko‘chma","asl","son"], "Jamiyatdagi zarar obrazli berilgan.", 31, "BIZNI KEMIRGUVCHI ILLATLAR")
    ])

practice(
    "Ism tanlash odati va bosh harf",
    ("Jadvaldan gapga", "Jadvalda ism va unga bog‘langan odatni bir qatordan o‘qing. Kishi ismi gap o‘rtasida ham bosh harf bilan yoziladi. Jadvaldagi odatni barcha oilalar uchun umumiy qoida qilib ko‘rsatmang.", 35, "ism qo‘yish bilan bog‘liq odatlar"),
    ("Qiyoslang", "Muqaddam, Soniya va Panji ismlarini jadvaldagi tug‘ilish tartibiga ko‘ra yozing. Bitta ismning tanlanishini ikki gapda izohlang.", 35, "Oiladagi ikkinchi farzandga"),
    ("Tahrir", "«Unga panji deb ism qo‘yishgan»ni tuzating.", ["Ismni toping.","Birinchi harfni katta yozing."], "Unga Panji deb ism qo‘yishgan.", 35, "Panji Oiladagi beshinchi"),
    [
        ("Jadvalda birinchi farzandga qaysi ism mos?", ["Muqaddam","Robiya","Panji"], "To‘ng‘ich farzand nazarda tutilgan.", 35, "ism qo‘yish bilan bog‘liq odatlar"),
        ("Ikkinchi farzandga jadvalda qaysi ism berilgan?", "Soniya", "Shu qator ikkinchi farzandga tegishli.", 35, "Oiladagi ikkinchi farzandga"),
        ("Panji nechanchi farzandga mos?", ["beshinchi","to‘rtinchi","ikkinchi"], "Jadval Panji ismini beshinchi farzandga bog‘laydi.", 35, "Panji Oiladagi beshinchi"),
        ("Qaysi yozuv to‘g‘ri?", ["Ismi Chori.","Ismi chori.","ismi Chori."], "Ism bosh harfda yoziladi.", 35, "ism qo‘yish bilan bog‘liq odatlar"),
        ("Ehtiyotkor xulosa qaysi?", ["Jadvalda shu odat qayd etilgan","Barcha oila shunday qiladi","Boshqa ism yo‘q"], "Dalil doirasi saqlangan.", 35, "ism qo‘yish bilan bog‘liq odatlar")
    ])

practice(
    "Jamiyatdagi vazifam haqida esse",
    ("Sabablar zanjiri", "She’rda natijadan oldingi voqeaga savol bilan qaytiladi. Muallif aytgan sababni o‘z taxminingizdan ajrating. Esse dalili sifatida aniq voqeani tanlang.", 40, "Javobingizni she‘rning tegishli"),
    ("Mustaqil yozing", "«Mening hayotdagi vazifam» mavzusida 120–140 so‘z yozing. Kirishda maqsadni, asosiy qismda ikki aniq misolni, yakunda kelajak rejangizni bering.", 43, "Kelajak haqidagi tasavvurlaringizni"),
    ("Kichik ishning ahamiyati", "Bitta mix haqidagi satrni sinf ishiga bog‘lang.", ["Yetishmagan narsani toping.","Shunga o‘xshash kichik vazifani o‘ylang."], "Guruh taqdimotida manbani tekshirish menga topshirildi. Bu butun guruh javobining aniqligiga ta’sir qiladi.", 40, "Taqachiga bir dona mix"),
    [
        ("Taqachiga nima yetmay qolgan?", "mix", "She’rda bir dona mix aytilgan.", 40, "Taqachiga bir dona mix"),
        ("Talqinni nima mustahkamlaydi?", ["she’rdagi satr","tasodifiy sana","varaq rangi"], "Satr bevosita dalil.", 40, "Javobingizni she‘rning tegishli"),
        ("Esse uchun eng kam so‘z sonini raqamda yozing.", "120", "120–140 so‘z belgilangan.", 43, "Kelajak haqidagi tasavvurlaringizni"),
        ("Misollar qayerda ochiladi?", ["asosiy qismda","sarlavhada","imzoda"], "Ular bosh fikrni asoslaydi.", 43, "Kelajak haqidagi tasavvurlaringizni"),
        ("Aniq reja qaysi?", ["Har juma kichiklarga kitob o‘qiyman","Yaxshi bo‘laman","Balki biror ish qilarman"], "Vaqt va ish ko‘rsatilgan.", 43, "Kelajak haqidagi tasavvurlaringizni")
    ])

practice(
    "Bir kosa suv va umumiy burch",
    ("Voqeadan xulosa", "Rivoyatning asosiy fikrini topish uchun qahramon kutgan natijani haqiqiy oqibat bilan qiyoslang. Burch shaxs bajarishi lozim bo‘lgan vazifani bildiradi.", 44, "mas‘uliyatni zimmasiga olib"),
    ("Jamoa fikri", "Bir kishi nega suv olib kelganini yozing. Shu qarorni hamma qilganda nima yuz berganini tushuntiring. Oxirida sinfdagi umumiy vazifaga misol keltiring.", 44, "hovuz to‘la suv ekan"),
    ("Olmoshning ta’siri", "Nega muallif «siz va men» deydi?", ["Siz kimga qaratilganini toping.","Men bilan muallifni qo‘shing."], "Muallif o‘quvchi bilan o‘zini ham javobgarlik haqida o‘ylashga chaqiradi.", 44, "Siz-u bizning o‘zgarishimiz"),
    [
        ("Hovuzda nima yig‘ilgan?", "suv", "Hamma bir xil qaror qilgan.", 44, "hovuz to‘la suv ekan"),
        ("Aslida nima olib kelish kerak edi?", "sut", "Topshiriq bir kosa sut edi.", 44, "hovuz to‘la suv ekan"),
        ("Men qaysi shaxs?", ["birinchi","ikkinchi","uchinchi"], "Gapiruvchi o‘zini ko‘rsatadi.", 44, "Siz-u bizning o‘zgarishimiz"),
        ("Siz bilan kimga yuzlanilgan?", ["o‘quvchiga","hovuzga","sutga"], "Muallif o‘quvchini jalb etadi.", 44, "Siz-u bizning o‘zgarishimiz"),
        ("Burchga mos harakat qaysi?", ["o‘z ulushini bajarish","boshqaga tashlash","kutib turish"], "Mas’uliyat o‘z vazifasidan boshlanadi.", 44, "mas‘uliyatni zimmasiga olib")
    ])

practice(
    "Teng ishtirok haqida matnni qisqa bayon qilish",
    ("Tayanch birlik", "Qisqa bayonda fikr kim haqida ekani, nima qilishi va qanday shart muhimligi saqlanadi. «Tengma-teng»ni tushirish matndagi asosiy talabni yo‘qotadi.", 53, "qarorlar qabul qilish jarayonida"),
    ("Guruh muhokamasi", "Matndagi ro‘yxatni bir gapga jamlang. Sinfdagi muhokamada turli o‘quvchilarga teng so‘z berish misolini keltiring.", 53, "tinchlik va ijtimoiy hamkorlik"),
    ("Sarlavha", "Qaror va ishtirok haqidagi fikrga sarlavha toping.", ["Jarayonni belgilang.","Tenglik belgisini saqlang."], "Qaror qabul qilishda teng ishtirok.", 53, "Gender tengligi – bu"),
    [
        ("Matnning markaziy tushunchasi qaysi?", ["gender tengligi","tabiat tasviri","vaqt hisobi"], "Ro‘yxat tenglikni izohlaydi.", 53, "Gender tengligi – bu"),
        ("«Tengma-teng» qanday yoziladi?", ["chiziqcha bilan","ajratib","qo‘shib"], "Ikki qism chiziqcha bilan bog‘langan.", 53, "qarorlar qabul qilish jarayonida"),
        ("Qaror bilan kelgan fe’lni toping.", ["qabul qilmoq","sayr etmoq","yo‘l olmoq"], "Qaror qabul qilinadi.", 53, "qarorlar qabul qilish jarayonida"),
        ("Matnda hamkorlik qanday sifat bilan kelgan?", "ijtimoiy", "Jamiyat doirasidagi aloqa bildirilgan.", 53, "tinchlik va ijtimoiy hamkorlik"),
        ("Teng ishtirokni nima ko‘rsatadi?", ["Har kimga so‘z berildi","Faqat sardor gapirdi","Hech kim tinglamadi"], "Imkon hamma uchun berilgan.", 53, "qarorlar qabul qilish jarayonida")
    ])

practice(
    "Mas’uliyatni bildiradigan so‘zlar",
    ("Asos va yasama", "Mas’uliyat otiga -li qo‘shilsa belgining borligi, -siz qo‘shilsa yo‘qligi anglashiladi. Mas’uliyatsizlik esa xususiyat nomidir. Asosdagi tutuq belgisi saqlanadi.", 58, "mas‘uliyatsizlik nima ekanligiga"),
    ("Sarlavha va dalil", "Matnga sarlavha qo‘ying. Ishonib topshirilgan ishni yakunlagan o‘quvchini ikki gapda tasvirlang. Sifatni voqea bilan isbotlang.", 58, "Bu juda mas‘uliyatli topshiriq"),
    ("So‘z tanlang", "«U vazifani o‘z vaqtida bajardi»ni bitta sifat bilan baholang.", ["Yumushga munosabatni toping.","Belgining mavjudligini ifodalang."], "U mas’uliyatli.", 58, "topshiriq yoki yumushni"),
    [
        ("Belgi borligini bildiruvchi qo‘shimcha qaysi?", ["-li","-siz","-dan"], "Mas’uliyatli shakli hosil bo‘ladi.", 58, "Bu juda mas‘uliyatli topshiriq"),
        ("Mas’uliyatli so‘zining zidini yozing.", "mas’uliyatsiz", "-siz yo‘qlik bildiradi.", 58, "mas‘uliyatsizlik nima ekanligiga"),
        ("Xususiyatni otga aylantirgan qo‘shimcha qaysi?", ["-lik","-ni","-ga"], "Mas’uliyatsizlik ot.", 58, "mas‘uliyatsizlik nima ekanligiga"),
        ("Yumushga yaqin so‘z qaysi?", ["ish","tanaffus","ta’til"], "Bajariladigan vazifa nazarda tutilgan.", 58, "topshiriq yoki yumushni"),
        ("To‘g‘ri yozuvni tanlang.", ["mas’uliyat","ma’suliyat","masuliyat"], "Tutuq belgisi s dan keyin.", 58, "Bu juda mas‘uliyatli topshiriq")
    ])

practice(
    "Ixtirochi haqidagi matnni tekshirish",
    ("Fakt va baho", "Matndagi sana yoki voqeani tekshirib bo‘ladi. «Shunday qilishga arziydimi?» degan savol esa o‘quvchi bahosini talab qiladi. Baho uchun matndan dalil keltiring.", 64, "Matn mazmuniga zid fikrni"),
    ("Mustahkamlash", "Noqulaylik, kuzatuv va ixtironi uch gapda bog‘lang. So‘ng ixtirochining qaroriga munosabat bildiring. Oynaartkich so‘zining imlosini tekshiring.", 63, "oynaartkichlar inson kipriklari"),
    ("Yilni tekshiring", "«1962-yilda patent oldi» degan xabarni tekshiring.", ["Kuzatish va patent olish sanasini ajrating.","Patent haqidagi gapni qayta o‘qing."], "Matnga ko‘ra patent 1964-yilda olingan.", 63, "yangicha oynaartkichga patent"),
    [
        ("Qaysi harakat andaza bo‘lgan?", ["kiprik qoqish","yurish","nafas olish"], "Uzilish bilan takrorlanadi.", 63, "oynaartkichlar inson kipriklari"),
        ("Patent yilini raqamda yozing.", "1964", "Sana matnda aniq berilgan.", 63, "yangicha oynaartkichga patent"),
        ("Yangi cho‘tka qanday ishlashi kerak edi?", ["to‘xtab-to‘xtab","uzluksiz","faqat bir marta"], "Kiprik harakatiga qiyoslangan.", 63, "oynaartkichlar inson kipriklari"),
        ("Qaysi savol baho talab qiladi?", ["Qaror to‘g‘rimi?","Qaysi yil?","Ismi nima?"], "Qarorga munosabat so‘ralmoqda.", 64, "Matn mazmuniga zid fikrni"),
        ("To‘g‘ri yozilgan birlikni toping.", ["oynaartkich","oyna artkich","oyna-artkich"], "Matnda qo‘shib yozilgan.", 63, "oynaartkichlar inson kipriklari")
    ])

sys.exit(finish())
