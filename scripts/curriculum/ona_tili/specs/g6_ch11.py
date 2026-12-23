"""6-sinf, 1-qism. Minorayi Kalondan Oqsaroygacha."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 11, "Minorayi Kalondan Oqsaroygacha",
      "grade6/g6-ch11-minora-oqsaroy.json", first=52)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Mundarija va ko‘rsatkich bilan izlanish",
    ("Ikki qidiruv usuli", "Mundarija bob va mavzularni kitobdagi tartibida ko‘rsatadi. Ko‘rsatkich esa nom yoki atama uchraydigan sahifalarni topishga yordam beradi.", 163, "Kitob mundarijasi haqida"),
    ("Topilmani yozing", "Ikki ommabop kitob mundarijasini qiyoslang. Bir atamani tanlab, ko‘rsatkichdan tekshiring. Topilgan ma’lumot, asar nomi va sahifani yozing.", 165, "Ommabop kitoblardan"),
    ("Ko‘rsatkichni o‘qish", "Namunada “Abu Ali ibn Sino 17” deb yozilgan. Raqam nimani anglatadi?", ["Birinchi qism shaxs nomi.","Keyingi son manzilni bildiradi."], "Namunadagi kitobning 17-betiga qaraladi.", 164, "Abu Ali ibn Sino 17"),
    [
        ("Boblar tartibini qayerdan bilasiz?", ["Mundarijadan","Muqova rangidan","Nashr yilidan"], "Mundarija bo‘limlarni ketma-ket beradi.", 163, "Kitob mundarijasi haqida"),
        ("Bir ism tilga olingan betlarni nima ko‘rsatadi?", ["Ko‘rsatkich","Sarlavha","Epigraf"], "Kalit so‘z yonida betlar yoziladi.", 164, "Abu Ali ibn Sino 17"),
        ("Namunada Ibn Sino uchun qaysi bet berilgan? Raqam yozing.", "17", "Nom yonida 17 turibdi.", 164, "Abu Ali ibn Sino 17"),
        ("Bitta nomdan keyin uchta bet raqami bo‘lsa, nima anglashiladi?", ["Nom bir necha betda uchraydi.","Uch muallif bor.","Kitob uch betli."], "Har raqam alohida manzil.", 164, "Abu Ali ibn Sino 17"),
        ("Ma’lumotni qayta topish uchun nima yoziladi?", ["Kitob nomi va beti","Faqat rang","Kitob narxi"], "Manba va sahifa izlashni osonlashtiradi.", 165, "Ommabop kitoblardan"),
    ])

practice(
    "Minora haqida guruh nutqi",
    ("Ravish nimani bildiradi?", "Ravish harakatning tarzi, payti, o‘rni, daraja-miqdori, sababi yoki maqsadini ko‘rsatadi. “Hozir yuramiz”da hozir paytni bildiradi.", 167, "Harakat-holatning bajarilish"),
    ("Guruh tadqiqoti", "Joylashuv, tarix, ko‘rinish va hozirgi vazifani bo‘lib oling. Darslik jadvalida Buxoro, Arslonxon Qoraxoniy va 47,5 metr ma’lumotlari berilgan. Ularni mos bo‘limlarga joylab, nutqni mashq qiling.", 169, "nutqning har bir qismini"),
    ("Nomni izohlang", "“Minorayi Kalon”ga kichik izoh bering.", ["Matndagi qavs ichini o‘qing.","Kalon so‘zining ma’nosini aniqlang."], "Minorayi Kalon katta minora degani.", 166, "Minorayi Kalon (Katta minora)"),
    [
        ("“Kalon”ga mos ma’noni belgilang.", ["Katta","Yangi","Past"], "Darslikda katta minora deb izohlangan.", 166, "Minorayi Kalon (Katta minora)"),
        ("“Tez yurdi”dagi ravish qaysi?", "tez", "Qanday yurdi degan savol beriladi.", 167, "Harakat-holatning bajarilish"),
        ("“Yaqinda bordik”da ravish nimani bildiradi?", ["Paytni","Miqdorni","Maqsadni"], "Qachon bordik deb so‘raladi.", 167, "Harakat-holatning bajarilish"),
        ("47,5 metr qaysi bo‘limga mos?", ["Balandligi","Joylashgan shahar","Hukmdor nomi"], "Metr uzunlik o‘lchovi.", 169, "nutqning har bir qismini"),
        ("Tarixni bayon etishga qaysi fe’l mos?", ["Qurdirgan","Qurdirmoqchi","Qurdiradi"], "O‘tmishdagi ish hikoya qilinadi.", 169, "nutqning har bir qismini"),
    ])

practice(
    "Xaritadan savdo yo‘li haqidagi matnga",
    ("Asosiy fikr va tafsilot", "Buyuk ipak yo‘li hududlar orasidagi savdo va madaniy aloqalarga xizmat qilgan. Karvonlarning suv topishi yo‘l hayotini ochuvchi tafsilotdir.", 172, "savdo va madaniyat"),
    ("Xarita asosida", "Darslikdagi xaritada yo‘nalishlarni kuzating. Xitoy va Farg‘ona vodiysini tilga olib, yo‘l haqida ikki gap yozing. “Dastlab” va “keyinroq” bilan vaqtni ko‘rsating.", 170, "Xaritadan foydalanib"),
    ("Tafsilotdan xulosa", "Cho‘ldagi suv nega karvonlar uchun muhim?", ["Sayohatchilar va tuyalarni ajrating.","Har ikki ehtiyojni ayting."], "Odamlar suv ichgan, tuyalarini ham sug‘organ.", 173, "Odamlar ichish va"),
    [
        ("Darslikda O‘zbekiston hududiga nechta kirish yo‘nalishi aytilgan? Raqam yozing.", "3", "Topshiriq uch yo‘nalishni ajratadi.", 171, "3 ta yo‘nalish orqali"),
        ("Savdo bilan birga qanday almashinuv tilga olingan?", ["Madaniy","Haroratga oid","Rangga oid"], "Madaniyatlar aloqasi ham ta’kidlangan.", 172, "savdo va madaniyat"),
        ("“Yo‘l ko‘prik bo‘ldi”da ko‘prik qanday ma’noda?", ["Ko‘chma","O‘z ma’nosida","Sanoq ma’nosida"], "Hududlar bog‘lanishi nazarda tutiladi.", 172, "savdo va madaniyat"),
        ("Yo‘nalishni aniqlashga nima yordam beradi?", ["Xarita","Lug‘atdagi urg‘u","She’r qofiyasi"], "Xarita hududiy bog‘lanishni ko‘rsatadi.", 170, "Xaritadan foydalanib"),
        ("Suv haqidagi gap matnda nima vazifani bajaradi?", ["Safar tafsilotini ochadi.","Yo‘l nomini o‘zgartiradi.","Yilni belgilaydi."], "Safardagi ehtiyoj tasvirlangan.", 173, "Odamlar ichish va"),
    ])

practice(
    "Karvon tasvirini tahrirlash",
    ("Tahrirning ikki tomoni", "Mazmunni tekshirganda mavzu va dalilga, yozilishni tekshirganda so‘z imlosi va tinish belgilariga qarang. Sherigingizga aniq tavsiya yozing.", 174, "imloviy xatolarni belgilang"),
    ("Ikki uslub", "Karvon haqida avval xolis axborot, so‘ng badiiy tasvir yozing. Har ikki matnga sarlavha qo‘ying. Ravishlarni chizing va tahrirdan so‘ng matnni qayta yozing.", 175, "matnlarning tahlili va tahriri"),
    ("Bir gapni boyiting", "“Karvon yurdi” gapiga tarz va payt qo‘shing.", ["Qachon? Ertalab.","Qanday? Sekin."], "Karvon ertalab sekin yurdi.", 174, "ravishlarning ostiga"),
    [
        ("“Karvon sekin yurdi”dagi ravishni yozing.", "sekin", "Yurish tarzi bildirilgan.", 174, "ravishlarning ostiga"),
        ("“Karvon yurdI”da nima tuzatiladi?", ["Oxirgi harf kichik yoziladi.","Karvon olib tashlanadi.","Fe’l kerak emas."], "So‘z oxirida bosh harf noo‘rin.", 174, "imloviy xatolarni belgilang"),
        ("Qaysi ifoda badiiyroq?", ["Sahro oltin rangga burkandi.","Karvon yo‘lga tushdi.","Ular suv ichdi."], "Rangli tasvir manzarani jonlantiradi.", 175, "matnlarning tahlili va tahriri"),
        ("Mazmunni boyitish taklifini toping.", ["Suv manbai haqida bir dalil kiriting.","Hamma so‘zni katta yozing.","Bo‘sh joyni kengaytiring."], "Yangi dalil mazmun qo‘shadi.", 174, "imloviy xatolarni belgilang"),
        ("Sarlavhani qaysi mezon bilan baholaymiz?", ["Mavzuga mosligi","Harf sonining juftligi","Qog‘oz turi"], "Sarlavha asosiy fikrga mos keladi.", 175, "matnlarning tahlili va tahriri"),
    ])

practice(
    "Ravishni topish o‘yini",
    ("Ravish uchun o‘rin", "Harakatga so‘roq bering. “U ... gapirdi”ga qanday so‘rog‘i bilan sekin, qachon so‘rog‘i bilan hozir mos tushadi.", 175, "ravishlarni yozib qo‘ymang"),
    ("Juftlik o‘yini", "Bo‘limdan eslagan uch ma’lumotingizni ayting. Ikkita gapda ravish joyini ochiq qoldiring. Sherigingiz javob bersin, keyin har bir ravishni guruhlang.", 175, "qo‘qqisdan, bir qancha"),
    ("Ikki so‘roq", "“U hozir yayov ketdi”dagi ravishlarni ajrating.", ["Qachon ketdi? Hozir.","Qanday ketdi? Yayov."], "Hozir payt, yayov tarz ravishi.", 175, "bir tarafdan, jim, u yerda"),
    [
        ("Paytni bildirgan so‘zni toping.", ["endi","yayov","ataylab"], "Endi qachon so‘rog‘iga javob.", 175, "bir tarafdan, jim, u yerda"),
        ("“To‘satdan”ga yaqin so‘z qaysi?", ["qo‘qqisdan","doimo","dastlab"], "Ikkalasi kutilmaganlikni bildiradi.", 175, "qo‘qqisdan, bir qancha"),
        ("“U atayin keldi”da atayin nimani bildiradi?", ["Maqsadni","O‘rinni","Miqdorni"], "Ish qasddan bajarilgan.", 175, "bir tarafdan, jim, u yerda"),
        ("“U oz gapirdi”da qancha so‘rog‘iga javobni yozing.", "oz", "Gapirish miqdori aytilgan.", 175, "qo‘qqisdan, bir qancha"),
        ("“U yerda turdi”da o‘rin ifodasiga qaysi so‘roq mos?", ["Qayerda?","Qancha?","Nega?"], "Joy so‘ralmoqda.", 175, "bir tarafdan, jim, u yerda"),
    ])

practice(
    "Darslikning yaratilishi va fe’l tuzilishi",
    ("Juft va takroriy fe’l", "Yelib-yugurib ikki yaqin harakatdan tuzilgan juft fe’l. Kuta-kuta bir fe’lning takroridir. Har ikki shaklda chiziqcha ishlatiladi.", 179, "yelib-yugurib xizmat qildi"),
    ("Mo‘jaz tasvir", "Darslikdagi miniatyuradan birini tanlang. Qahramon, joy va harakatni tasvirlang. Kompyuter grafikasi bilan bir o‘xshashlik va bir farq yozing.", 177, "miniatyura namunalaridan"),
    ("Kitob qanday yaratiladi?", "Muallif, muharrir va sahifalovchi ishini tushuntiring.", ["Matn yozish va tahrirni ajrating.","Matnning sahifaga joylanishini ayting."], "Muallif yozadi, muharrir tahrir qiladi, sahifalovchi sahifalarni tartiblaydi.", 178, "darslikning yaralish jarayoni"),
    [
        ("Takroriy fe’lni toping.", ["kuta-kuta","yelib-yugurib","xizmat qildi"], "Ayni fe’l takrorlangan.", 179, "yelib-yugurib xizmat qildi"),
        ("“Yelib-yugurib” qanday fe’l?", ["Juft","Takroriy","Sodda"], "Ikki xil asos birikkan.", 179, "yelib-yugurib xizmat qildi"),
        ("Matnni kim tahrir qiladi?", ["Muharrir","O‘quvchi","Sotuvchi"], "Nashr jarayonida muharrir matn bilan ishlaydi.", 178, "darslikning yaralish jarayoni"),
        ("Miniatyurani tavsiflashda nima kerak?", ["Ko‘rinadigan tafsilot","Asossiz sana","Faqat bet soni"], "Tasvir tafsilot bilan ochiladi.", 177, "miniatyura namunalaridan"),
        ("To‘g‘ri yozuvni tanlang.", ["o‘yladi-o‘yladi","o‘yladio‘yladi","o‘yladi o‘yladi"], "Takroriy shakl chiziqcha bilan yoziladi.", 179, "yelib-yugurib xizmat qildi"),
    ])

practice(
    "Kitobat san’ati va kichik kitobim",
    ("Hunar va so‘z", "“Qo‘li gul” mohir degani. Xattot matnni go‘zal yozuvda ko‘chirgan, musavvir asarni tasvir bilan boyitgan. Hozir kitob tayyorlashda kompyuter ham ishlatiladi.", 180, "qo‘li gul hunarmandlar"),
    ("Ijodiy loyiha", "Kichik kitobcha tuzing. Sarlavha, ikki xatboshi va mazmunga mos chizma kiriting. Bir sodda va bir qo‘shma fe’lni belgilang. Oilangizga kitob mavzusi va shaklini tushuntiring.", 184, "o‘z kitobingizni yasang"),
    ("Ramziy tasvir", "Navoiy asarlari quyoshga qiyoslansa, qanday ma’no chiqadi?", ["Quyosh nur taratadi.","Asar insonni bilim bilan yoritadi."], "Nur bilim va ma’rifat timsoli bo‘lgan.", 181, "xattot Navoiy asarlari"),
    [
        ("“Qo‘li gul” qanday kishiga aytiladi?", ["Mohir","Parishon","Sust"], "Ibora hunarini puxta egallagan kishini bildiradi.", 180, "qo‘li gul hunarmandlar"),
        ("Qo‘lyozmani go‘zal yozuv bilan ko‘chiruvchi kim?", "xattot", "Xattot husnixat ustasi.", 181, "xattot Navoiy asarlari"),
        ("Qo‘shma fe’lni toping.", ["ijod qildi","yozdi","chizdi"], "Ot va fe’l bir harakatni ifodalagan.", 184, "o‘z kitobingizni yasang"),
        ("Kitobcha tasvirini nimaga ko‘ra tanlaysiz?", ["Matn mazmuniga","Bo‘sh joy ko‘pligiga","Satr soniga"], "Tasvir voqeani tushuntirishi kerak.", 184, "o‘z kitobingizni yasang"),
        ("Asar nuri nimaga qiyoslangan?", ["Quyoshga","Toshga","Devorga"], "Matnda quyoshdek nur sochish tasviri bor.", 181, "xattot Navoiy asarlari"),
    ])

practice(
    "Klavixo kundaligi va taqlid so‘zlar",
    ("Quloq va ko‘z", "Shildir suv ovozini, milt yorug‘likning ko‘rinishini bildiradi. Ovozga va holatga taqlid so‘zlarni qaysi sezgi orqali anglashimizga qarab ajratamiz.", 185, "tovushi va holatiga"),
    ("Elchi kuzatuvi", "Klavixo kundaligida safar taassurotlari aks etgan. Saroyga kelgan sayyoh nomidan ikki gap yozing. Favvora ovozini va suvning yaltirashini tasvirlang.", 187, "sayohat kundaligi"),
    ("So‘zlarni ajrating", "“Suv shildir etdi, chiroq milt etdi”dagi taqlidlarni ajrating.", ["Shildir eshitiladi.","Milt ko‘rinadi."], "Shildir tovushga, milt holatga taqlid.", 186, "Holatga taqlid so‘zlar"),
    [
        ("Tovushga taqlidni toping.", ["shildir","yalt","milt"], "Shildir ovozni ifodalaydi.", 185, "tovushi va holatiga"),
        ("“Chiroq milt etdi”da taqlid so‘zni yozing.", "milt", "Yorug‘lik holati tasvirlangan.", 186, "Holatga taqlid so‘zlar"),
        ("Safar kuzatuvlarini yozib borgan elchi kim?", "Klavixo", "Matnda Klavixoning kundaligi tilga olinadi.", 187, "sayohat kundaligi"),
        ("Kundalikka qaysi gap mos?", ["Bugun saroyni ko‘rdim.","Sahifa raqamini yozing.","Ariza ilova qilinsin."], "Shaxsiy kuzatuv bayon qilingan.", 187, "sayohat kundaligi"),
        ("“Qah-qah” nimaga taqlid?", ["Kulgi ovoziga","Yorug‘likka","Rangga"], "Kulish tovushi ifodalangan.", 186, "Holatga taqlid so‘zlar"),
    ])

practice(
    "Favvoralar tasviri va peshtoqdagi so‘zlar",
    ("Hikmat va voqea", "Klavixo favvora jilvasini ko‘rib, peshtoqdagi binolar qudratdan darak berishi haqidagi so‘zlarni eslaydi. Tasvir uning fikrini qanday o‘zgartirganini dalil bilan ayting.", 189, "favvoralarning betakror"),
    ("Qoida yarating", "Taqlidlardan shildira, jiringla, yarqira kabi fe’llar yasaladi. Guruhda takroriy taqlidlar imlosi haqida qoida yozing va ikkita misol bilan himoya qiling.", 190, "shildira, jiringla"),
    ("Holatni kuchaytirish", "“Toshlar yonardi”ni jonliroq ayting.", ["Yorug‘likni bildirgan taqlidni tanlang.","Takroriy qismlarni chiziqcha bilan yozing."], "Ko‘ylakdagi toshlar yal-yal yonardi.", 188, "milt-milt, yal-yal"),
    [
        ("Hikmat qayerga bitilgan?", ["Oqsaroy peshtoqiga","Hovuz tubiga","Olmaga"], "Klavixo darvoza peshtoqidagi so‘zlarni eslagan.", 189, "favvoralarning betakror"),
        ("Elchiga hikmatni nima eslatdi?", ["Favvoralar jilvasi","Maktab qo‘ng‘irog‘i","Qog‘oz narxi"], "Me’moriy mahorat uning e’tiborini tortgan.", 189, "favvoralarning betakror"),
        ("“Jiring”ga -la qo‘shib yozing.", "jiringla", "Taqliddan fe’l hosil bo‘ladi.", 190, "shildira, jiringla"),
        ("To‘g‘ri yozuvni toping.", ["milt-milt","miltmilt","milt milt"], "Takroriy taqlid chiziqcha bilan yoziladi.", 188, "milt-milt, yal-yal"),
        ("Qaysi so‘z fe’l?", ["yarqira","yalt","milt"], "Yarqira harakat-holatni ifodalovchi fe’l.", 190, "shildira, jiringla"),
    ])

sys.exit(finish())
