"""5-sinf, 2-qism. Radionutq va Bizning teatr loyihasi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 9, "Radionutq va Bizning teatr loyihasi",
      "grade5/g5p2-ch09-bizning-teatr.json", first=44)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "“Bastakor”dan radionutqqacha",
    ("Ko‘chma ma’no", "She’rning mag‘zini chaqish uning mazmunini chuqur anglashdir. Bastakor so‘zlarni tushungach, ularga mos kuy izlaydi.", 51, "Mag‘zini chaqmoq"),
    ("Radio uchun", "Bir san’at turi haqida ma’lumot to‘plang. Qisqa matn tuzing, ovoz chiqarib mashq qiling va ovozingizni yozib, ravonligini tekshiring.", 52, "radionutq tayyorlang"),
    ("Kuy qanday tug‘iladi?", "Bastakor ishini ikki gapda tinglovchiga ayting.", ["Avval she’r bilan nima qilishini ayting.","So‘ng kuy ustidagi ishini tasvirlang."], "Bastakor she’r mazmunini o‘rganadi. Unga mos kuy topib, notaga yozadi.", 50, "Izlayman yoqimli kuy"),
    [
        ("“Mag‘zini chaqmoq” she’r haqida aytilsa, qanday ma’no beradi?", ["Mohiyatini tushunmoq","Yong‘oq sindirmoq","Satrlarni sanamoq"], "Ibora fikrni anglashga tegishli.", 51, "Mag‘zini chaqmoq"),
        ("She’rga kuy yaratuvchi kim?", "bastakor", "Bastakor kuy izlab, uni notaga tushiradi.", 50, "Izlayman yoqimli kuy"),
        ("Matn tuzishdan avval nima qilinadi?", ["Ma’lumot to‘planadi","Ovoz yoziladi","Yakun o‘qiladi"], "Nutq uchun avval material kerak.", 52, "radionutq tayyorlang"),
        ("Ovoz chiqarib mashq qilish nimaga yordam beradi?", ["Talaffuzni tekshirishga","Qog‘oz tanlashga","Harf rangini topishga"], "Eshitib, tutilgan joyingizni topasiz.", 52, "radionutq tayyorlang"),
        ("“Cho‘qqiga intilmoq” ijodda nimani bildiradi?", ["Yuksak natijaga intilishni","Tog‘ xaritasini chizishni","Tanaffus qilishni"], "Cho‘qqi bu yerda yuksak yutuq timsolidir.", 51, "Mag‘zini chaqmoq"),
    ])

practice(
    "Kulolchilik va “Bizning teatr”ning birinchi bosqichi",
    ("Jarayonni bayon qilish", "Sopol buyum qanday yaratilishini ketma-ket yozing. Avval loy qoriladi, keyin shakl beriladi, quritilgan buyum olovda pishiriladi.", 55, "maxsus loydan yasab"),
    ("Birinchi bosqich", "Guruhda ertak yoki hikoya tanlang. Ssenariy muallifi, rejissyor, bezakchi, bastakor va aktyorlarni belgilang. Har kimning vazifasini yozing.", 56, "vazifalarni taqsimlab"),
    ("Kulol haqida matn", "Hunarmand mehnati haqidagi matnga nom va epigraf toping.", ["Sarlavhada jarayonni bildiring.","Epigrafda mehnat g‘oyasini oching."], "“Loydan kosagacha”. Epigraf uchun “Hunarli kishi xor bo‘lmas” maqoli mos.", 56, "Mavzuga mos epigraf"),
    [
        ("Naqsh bilan bezatilgan idish qanday ataladi?", ["Naqshinkor","Sersuv","Tezoqar"], "Naqshinkor so‘zi buyum bezagini bildiradi.", 55, "maxsus loydan yasab"),
        ("Loyga shakl berilgach, sopol olish uchun nima qilinadi?", ["Quritib pishiriladi","Yana qoriladi","Suvda eritiladi"], "Olovda qizdirilgan loy sopolga aylanadi.", 55, "maxsus loydan yasab"),
        ("Epigraf tanlashda nima muhim?", ["Mavzuga moslik","Satrlarning uzunligi","Harflar soni"], "Epigraf asosiy g‘oyani yoritadi.", 56, "Mavzuga mos epigraf"),
        ("Pyesa matnini tayyorlash kimga topshiriladi?", ["Ssenariy muallifiga","Bezakchiga","Tomoshabinga"], "Muallif voqea va replikalarni yozadi.", 56, "vazifalarni taqsimlab"),
        ("Dastlabki bosqich natijasi qaysi?", ["Asar tanlanib, vazifalar bo‘lindi.","Tomosha tugadi.","Taassurot yozildi."], "Namoyishdan avval jamoa tuziladi.", 56, "vazifalarni taqsimlab"),
    ])

practice(
    "Matn tahriri va sahna mashqi",
    ("Sifatni tanlash", "“Qizil” tub sifat, “mevali” esa meva so‘ziga -li qo‘shilib yasalgan. Sahnani tasvirlashda ikkala turdan foydalaning.", 58, "Tub sifat Yasama sifat"),
    ("Ikkinchi bosqich", "Spektaklga nom qo‘ying. Replikalarni yodlab, sherik bilan mashq qiling. Ijro vaqtini o‘lchab, ajratilgan muddatga moslang.", 58, "spektakl uchun nom"),
    ("O‘zaro tahrir", "Kulolchilik matnida sarlavha bor, ammo epigraf sport haqida. Nima qilasiz?", ["Sarlavha va matn qismlarini tekshiring.","Epigrafni hunar haqidagi maqolga almashtirib, imlo va tinish belgilarini ko‘ring."], "Epigraf ham kulol mehnatini yoritishi kerak.", 57, "Tanlangan epigraf"),
    [
        ("“Hunarmant” so‘zini to‘g‘rilang.", "hunarmand", "So‘z oxiriga d yoziladi.", 57, "Tanlangan epigraf"),
        ("“Mevali daraxt”dagi sifatni yasagan qo‘shimcha qaysi?", ["-li","-siz","-chi"], "Mevaga -li qo‘shilgan.", 58, "Tub sifat Yasama sifat"),
        ("Tub sifatni toping.", ["qizil","mevali","mevasiz"], "Qizil yasovchi qo‘shimchasiz belgi bildiradi.", 58, "Tub sifat Yasama sifat"),
        ("Ikkinchi bosqichda nimani yodlaysiz?", ["Rol matnini","Tomoshabinlar ro‘yxatini","Taqrizni"], "Aktyor o‘z replikalarini bilishi kerak.", 58, "spektakl uchun nom"),
        ("Mashq vaqtini nega o‘lchaysiz?", ["Ajratilgan muddatga sig‘ish uchun","Asar muallifini topish uchun","Bezak rangini tanlash uchun"], "Namoyish vaqtiga rioya qilinadi.", 58, "spektakl uchun nom"),
    ])

practice(
    "“Bizning teatr” namoyishi va taassurot",
    ("Taassurotni asoslash", "Avval yodingizda qolgan sahnani ayting. Keyin qaysi harakat, ovoz yoki so‘z sizda qanday his uyg‘otganini tushuntiring.", 59, "olgan taassurotingizni"),
    ("Uchinchi bosqich", "Spektaklni sinfga namoyish qiling. Boshqa guruh ijrosini kuzatib, eng esda qolarli lahzani yozib oling.", 59, "Spektaklni namoyish qiling"),
    ("Fikrga dalil", "“Ijro menga yoqdi”ni kengaytiring.", ["Bir sahnani tanlang.","Ovozning ta’sirini ayting."], "Qahramon pichirlab gapirganda uning qo‘rquvini his qildim. Shu lahza yodimda qoldi.", 59, "sinfda o‘qib bering"),
    [
        ("Uchinchi bosqichning asosiy ishi qaysi?", ["Spektakl namoyishi","Asar qidirish","Rol taqsimlash"], "Jamoa tayyor ijroni ko‘rsatadi.", 59, "Spektaklni namoyish qiling"),
        ("Qaysi gap taassurot bildiradi?", ["Yakun meni hayajonlantirdi.","Parda ochildi.","Sahnada ikki stul bor."], "Hayajon tomoshabinning hissidir.", 59, "olgan taassurotingizni"),
        ("“Aktyor ishonarli o‘ynadi”ga qaysi dalil mos?", ["Xavotirlanganida ovozi titradi.","Zalda o‘n qator bor.","Chipta ko‘k edi."], "Ovozdagi o‘zgarish ijroga tegishli.", 59, "olgan taassurotingizni"),
        ("Taassurotni aniq qilish uchun nima tanlanadi?", ["Muayyan sahna","Zal o‘lchami","Barcha ismlar"], "Aniq voqea fikrni asoslaydi.", 59, "olgan taassurotingizni"),
        ("Yozilgan fikr keyin qanday ulashiladi?", ["Sinfda o‘qib beriladi.","Faqat sarlavha qoladi.","Yangi rolga aylantiriladi."], "Vazifada sinfdoshlar bilan fikr almashish ko‘zda tutilgan.", 59, "sinfda o‘qib bering"),
    ])

practice(
    "Bir obraz, turli san’atlar",
    ("Ifoda vositasi", "Bir fil obrazini shoir so‘z bilan, musavvir chiziq va rang bilan, haykaltarosh hajmli shakl bilan tasvirlaydi.", 60, "Haykaltaroshlik Adabiyot"),
    ("Sifatlarni saralang", "Ko‘k, aqlli, havorang, ishchan so‘zlarini tub, qo‘shimcha bilan yasalgan va ikki asosdan tuzilgan sifatlarga ajrating. Har biri bilan gap yozing.", 61, "sofdil, aqlli, shifobaxsh"),
    ("Paronimni tanlash", "“Adl terak”mi yoki “adil terak”mi?", ["Terakning tik o‘sishi tasvirlangan.","Adl adolatni, adil tiklikni bildiradi."], "Adil terak.", 60, "adl / adil Mahallamizga"),
    [
        ("Tik o‘sgan daraxtga qaysi sifat mos?", ["adil","adl","adib"], "Adil tik va to‘g‘ri degani.", 60, "adl / adil Mahallamizga"),
        ("Fil haqida she’r qaysi san’atga kiradi?", ["Adabiyot","Haykaltaroshlik","Kulolchilik"], "She’r so‘z bilan obraz yaratadi.", 60, "Haykaltaroshlik Adabiyot"),
        ("Haykaltaroshning o‘ziga xos vositasi qaysi?", ["Hajmli shakl","She’riy misra","Kuy"], "Haykalni turli tomondan ko‘rish mumkin.", 60, "Haykaltaroshlik Adabiyot"),
        ("Ikki asosdan tuzilgan sifatni toping.", ["havorang","ishchan","ko‘k"], "Havo va rang qo‘shilgan.", 61, "sofdil, aqlli, shifobaxsh"),
        ("“Ishchan”dagi yasovchini toping.", ["-chan","-li","-siz"], "Ish asosiga -chan qo‘shilib sifat yasalgan.", 61, "sofdil, aqlli, shifobaxsh"),
    ])

sys.exit(finish())
