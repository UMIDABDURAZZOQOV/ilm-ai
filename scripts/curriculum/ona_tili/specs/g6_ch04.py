"""6-sinf, 1-qism. Til, nutq va tarjimayi hol."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 4, "Til, nutq va tarjimayi hol",
      "grade6/g6-ch04-til-va-tarjimayi-hol.json", first=10)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "So‘zsiz ishoradan ta’sirchan nutqqacha",
    ("Til va nutq", "Til fikr almashishga xizmat qiladi. Til vositasida muloqot qilish nutqdir. Suhbat og‘zaki, maktub yozma nutqqa misol.", 6, "fikr almashishning muhim"),
    ("Imkoniyatni solishtiring", "“Ertaga kutubxonada uchrashamiz” fikrini avval ishora bilan, keyin og‘zaki va yozma yetkazing. Vaqt va joy qachon aniq tushunildi? Do‘stga aytilgan gapni e’lon uslubiga o‘tkazing.", 5, "so‘zsiz tushuntirishga"),
    ("Iborani qo‘llang", "“Do‘stimga yomon xabarni aytolmadim”ni ta’sirchanroq ifodalang.", ["Gapirishga ko‘ngil bo‘lmayotganini anglang.","“Tilim bormadi” iborasini ishlating."], "Do‘stimga yomon xabarni aytishga tilim bormadi.", 7, "til biriktirmoq"),
    [
        ("Kishilar til yordamida nima almashadilar?", ["Fikr","Libos","Manzil"], "Til o‘zaro fikr almashish vositasidir.", 6, "fikr almashishning muhim"),
        ("Yozma nutq namunasi qaysi?", ["Xat","Og‘zaki suhbat","Imo"], "Xat yozuv bilan ifodalanadi.", 6, "fikr almashishning muhim"),
        ("Do‘stona suhbatga qaysi jumla mos?", ["Ertaga birga boramizmi?","Yig‘ilish soat o‘nda boshlanadi.","Ariza ilova qilinadi."], "Savolda do‘st bevosita suhbatga chorlangan.", 5, "so‘zsiz tushuntirishga"),
        ("“Uning nomi el orasida tilga tushdi” degani nima?", ["Tanildi","Unutildi","Uyaldi"], "Tilga tushish ko‘pchilikka tanilishni bildiradi.", 7, "til biriktirmoq"),
        ("“Til biriktirishdi”ga mos izohni tanlang.", ["Yashirin kelishishdi","Afsuslanishdi","Jim qolishdi"], "Ibora o‘zaro kelishishni anglatadi.", 7, "til biriktirmoq"),
    ])

practice(
    "Ona tilim haqida kelajak avlodga maktub",
    ("Til va meros", "Birinchi matn til orqali bilim olishni, ikkinchisi tajriba avlodlarga yetishini tushuntiradi. She’rda esa ona tili milliy libosdagi inson kabi tasvirlanadi.", 9, "ajdod va avlod orasidagi"),
    ("Maktub", "Kelajak avlodga murojaat qiling. Tilimizdagi bir go‘zal ifodani, sizni tashvishlantirgan imlo xatosini va uni tuzatish yo‘lini yozing. O‘qishga bir asar tavsiya eting.", 12, "tilni asrashga oid qanday tavsiyalar"),
    ("So‘z tuzilishi", "“Asalchoy” va “kitoblar” qanday farqlanadi?", ["Asal va choy mustaqil so‘zlardir.","Kitob asosiga -lar qo‘shilgan."], "Asalchoy ikki asosli qo‘shma so‘z, kitoblar esa ko‘plik shakli.", 11, "asalchoy — asal+choy"),
    [
        ("Birinchi matnda til orqali bilim olishning ikki yo‘li qaysi?", ["Eshitish va o‘qish","Yugurish va sakrash","Chizish va bo‘yash"], "Bola tinglab va o‘qib o‘rganadi.", 8, "Eshitib va o‘qib"),
        ("Til ajdod bilan avlodni qanday bog‘laydi?", ["Tajribani yetkazadi.","Vaqtni o‘lchaydi.","Yo‘l quradi."], "Bilim keyingi avlodga o‘tadi.", 9, "ajdod va avlod orasidagi"),
        ("“Do‘ppi kiygan So‘z”da qaysi usul ko‘rinadi?", ["Jonlantirish","Sanash","Ta’rifni raqamlash"], "So‘zga insonga xos belgi berilgan.", 10, "do‘ppi kiygan So‘z"),
        ("Asal va choy asoslarini qo‘shib yozing.", "asalchoy", "Ikki asos bir so‘zga aylangan.", 11, "asalchoy — asal+choy"),
        ("Tilni asrashga oid aniq tavsiya qaysi?", ["Peshlavha imlosini lug‘atdan tekshiring.","Daftaringizni yoping.","Maktubni qisqartiring."], "Imloni tekshirish savodli yozishga yordam beradi.", 12, "tilni asrashga oid qanday tavsiyalar"),
    ])

practice(
    "Tanlov shartlari, so‘rovnoma va esse",
    ("Kerakli ma’lumot", "E’londa kim, qachon va nima topshirishi kerakligini belgilang. So‘rovnomada ishtirokchi haqidagi ma’lumot, esseda g‘oya va uning asosi beriladi.", 13, "muhim ma‘lumotlarni ajratish"),
    ("Ijodiy sinov", "Darslikdagi tanlov uchun to‘qima qatnashchining ismi, yoshi va guruhini yozing. Maktab hayotini yaxshilaydigan g‘oya haqida muammo, taklif va foydani bog‘lab kichik esse yozing.", 17, "G‘oyalaringizni esa esse"),
    ("Shartni tekshirish", "12 yoshli bola 10-aprelda ish tayyorladi. Yosh va muddat mosmi?", ["12 yosh 11–14 guruhiga kiradi.","10-aprel 15-martdan 15-aprelgacha bo‘lgan davrda."], "Ikkala shartga ham mos.", 15, "15-martdan 15-aprelgacha"),
    [
        ("15 yoshli qatnashchi nima uchun mos kelmaydi?", ["Yuqori chegara 14 yosh.","Quyi chegara 16 yosh.","Faqat 8 yosh qatnashadi."], "E’londa katta guruh 14 yoshgacha.", 16, "Ijodiy ishni 15 yoshli"),
        ("Ariza muddati qachon tugaydi?", ["15-aprelda","15-martda","1-mayda"], "Martda qabul boshlanadi.", 15, "15-martdan 15-aprelgacha"),
        ("G‘oya qaysi matnda tushuntiriladi?", ["Esseda","Ism katagida","Imzo satrida"], "Esseda fikr asoslanadi.", 17, "G‘oyalaringizni esa esse"),
        ("9 yoshli bola qaysi guruhga mos?", ["8–10 yosh","11–14 yosh","15–16 yosh"], "9 birinchi oraliqqa tushadi.", 15, "15-martdan 15-aprelgacha"),
        ("Qaysi izchil gaplar bitta matn hosil qiladi?", ["Kitoblar aralashdi. Ularni mavzuga ajratdik.","Kitoblar aralashdi. Olma shirin.","Kitoblar aralashdi. Qush uchdi."], "Ikkinchi gap birinchi vaziyatni davom ettiradi.", 13, "muhim ma‘lumotlarni ajratish"),
    ])

practice(
    "Bolalik xotirasidan tarjimayi holgacha",
    ("Hayotni bayon qilish", "Tarjimayi hol birinchi shaxs tilida vaqt tartibida yoziladi. Sarlavhadan so‘ng tug‘ilish, oila, ta’lim, jamoat ishlaridagi ishtirok va qiziqishlar beriladi. Oxirida imzo va sana qo‘yiladi.", 22, "Matni birinchi"),
    ("Uch xil matn", "Maktabdagi voqeani hikoya qiling, tanaffusdagi hovlini tasvirlang, kitob o‘qish foydasini dalillab muhokama qiling. So‘ng o‘zingiz haqingizda qisqa matn tuzing.", 20, "tasvirlash yoki muhokama"),
    ("Tinish belgisini tanlash", "“Men o‘sha kuni...” degan bola jim qoldi. Ko‘pnuqta nega qo‘yilgan?", ["Gapda voqea hali aytilmagan.","So‘zlovchi davom etmagan."], "Ko‘pnuqta fikr tugallanmay qolganini ko‘rsatadi.", 19, "Gap mazmunan tugallanmay"),
    [
        ("Tarjimayi hol uchun mos gap qaysi?", ["Men maktabga kirdim.","Sen maktabga kirding.","U maktabga kirdi."], "Muallif o‘zi haqida yozadi.", 22, "Matni birinchi"),
        ("Tanaffusda nimalar bo‘lganini ketma-ket aytish qaysi turga kiradi?", ["Hikoya","Tasvir","Muhokama"], "Voqealar tartibi asosiy o‘rinda.", 18, "Tanaffus bo‘ldi deguncha"),
        ("Hovlining ko‘rinishini yoritadigan matn qaysi?", ["Tasviriy matn","Muhokama matni","Ariza"], "Tasvirda belgilar ochiladi.", 20, "tasvirlash yoki muhokama"),
        ("Fikr tugallanmay qolsa, qanday belgi mos?", ["Ko‘pnuqta","Vergul","Qavs"], "Uzilgan fikr ko‘pnuqta bilan ko‘rsatiladi.", 19, "Gap mazmunan tugallanmay"),
        ("Hujjat yakunida nima yoziladi?", ["Imzo va sana","Ikkinchi sarlavha","Asar mundarijasi"], "Imzo va sana matnni yakunlaydi.", 22, "Matni birinchi"),
    ])

practice(
    "Shoir xotiralari va hujjat tahriri",
    ("Xatboshi", "Yangi kichik mavzu boshlanganda yangi xatboshi oching. Shoir xotiralarida urushdan keyingi bolalik, oila va kitobxonlikka alohida e’tibor bering.", 23, "Xatboshilarni aniqlab"),
    ("Fikrga dalil", "Akalarining kitoblari va boshqa tomoshalar kamligi bolaga qanday ta’sir etganini yozing. Matnga sarlavha tanlang va ikki dalil bilan asoslang.", 23, "ermagim kitob edi"),
    ("Xatoni toping", "“Tarjimai xol. 2016 yilda 177 maktabga kirdim”ni tuzating.", ["Sarlavhada “tarjimayi hol” yozing.","Raqam bilan ifodalangan tartibni chiziqcha bilan belgilang."], "Tarjimayi hol. 2016-yilda 177-maktabga kirdim.", 24, "Tarjimayi hol matnidagi"),
    [
        ("Yangi xatboshi qachon kerak?", ["Fikr boshqa kichik mavzuga o‘tganda","Har bir so‘zdan keyin","Har verguldan keyin"], "Xatboshi mazmuniy qismni ajratadi.", 23, "Xatboshilarni aniqlab"),
        ("Muallif uchun nima asosiy ermak bo‘lgan?", ["Kitob","Televizor","Radio"], "Boshqa tomoshalar kam bo‘lgan.", 23, "ermagim kitob edi"),
        ("Atoqli otni tanlang.", ["Buxoro","kitob","shahar"], "Buxoro muayyan joy nomi.", 24, "Matn tarkibidagi atoqli"),
        ("“Guliston shaharida”ni tuzating.", ["Guliston shahrida","Guliston shaharida","guliston shaxrida"], "Shahar so‘ziga -i qo‘shilganda ikkinchi a tushadi.", 24, "Tarjimayi hol matnidagi"),
        ("Sanashda vergul qayerda kerak?", ["Adabiyot, ona tili va tarbiya","Adabiyot ona tili va tarbiya","Adabiyot ona, tili va tarbiya"], "Bog‘lovchisiz sanalgan dastlabki fanlar ajratiladi.", 24, "Matn tarkibidagi atoqli"),
    ])

sys.exit(finish())
