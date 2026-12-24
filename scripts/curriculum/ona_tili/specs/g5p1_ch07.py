"""5-sinf, 1-qism. Vatan haqida hikoya, tasvir va taqdimot."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 7, "Vatan haqida hikoya, tasvir va taqdimot",
      "grade5/g5p1-ch07-vatan-hikoya-tasvir-taqdimot.json", first=31)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Kabutar hikoyasida fe’l tanlash",
    ("Bajaruvchini aniqlang", "Fe’lni tanlash uchun kim yoki nima haqida gap ketayotganini toping. «Kabutar uchdi» gapida qush harakat qiladi. «Kabutar xafa bo‘ldi» gapida uning holati ifodalanadi.", 27, "Harakat yoki holatni shaxs yoki narsa bajaradi"),
    ("Hikoyani tugating", "Tezuchar kabutar uzoqlarga uchardi. Bir kuni u qafasga tushib qoldi. Qush erkin paytlarini esladi. Hikoyaga uch gap qo‘shing. Har bir gapda fe’lni va bajaruvchini ajrating.", 27, "Bir tezuchar kabutar bor ekan"),
    ("Sababga mos fe’l", "«Kabutar juda xafa edi. Shuning uchun u donni …» gapini davom ettiring.", ["Qush oldida don borligini tasavvur qilaman.","Xafa qushning holatiga yemadi fe’li mos."], "Kabutar donni yemadi.", 27, "Chunki u juda xafa ekan"),
    [
        ("«Kabutar uzoqlarga …» jumlasiga mos fe’lni tanlang.", ["uchardi","ekardi","yozardi"], "Qush qanotlari bilan uchadi.", 27, "Bir tezuchar kabutar bor ekan"),
        ("«Podsho qafasni ochdi» gapida kim ish bajardi?", "podsho", "Kim ochdi? Podsho.", 27, "Harakat yoki holatni shaxs yoki narsa bajaradi"),
        ("Qaysi birikma qushning ichki holatini bildiradi?", ["xafa bo‘ldi","qanot qoqdi","don cho‘qidi"], "Xafalik ichki kechinmadir.", 27, "Chunki u juda xafa ekan"),
        ("«Kabutar qanot qoqdi» gapida bajaruvchini yozing.", "kabutar", "Qanot qoqayotgan jonivor kabutardir.", 27, "Harakat yoki holatni shaxs yoki narsa bajaradi"),
        ("Qaysi gap hikoyaga erkinlik qaytganini bildiruvchi yakun bo‘la oladi?", ["Kabutar ochiq eshikdan osmonga uchdi.","Qafas qulflandi.","Deraza yopildi."], "Ochiq eshikdan uchib chiqish qushning ozod bo‘lganini bildiradi.", 27, "Bir tezuchar kabutar bor ekan"),
    ])

practice(
    "Ilk maktab kunim va ma’lumotdan matn tuzish",
    ("Voqea va kechinma", "Xotira yozganda voqeani tartib bilan bayon qiling. Qayerga bordingiz? Nima qildingiz? Nimalarni his qildingiz? «Sinfga kirdim va hayajonlandim» jumlasida harakat va kechinma birga berilgan.", 28, "Maktabga kelgan ilk kunim"),
    ("Sonlarni gapga aylantiring", "Darslikning 2023-yilga oid jadvalida 50 teatr, 134 muzey, 1167 mehmonxona ko‘rsatilgan. Manbani ayting. Eng ko‘p va eng kam guruhni ikki gapda qiyoslang. Keyingi gapni «ular» bilan boshlaganda qaysi guruh tushunilishini tekshiring.", 29, "Teatr 50 Muzey 134 Mehmonxona 1167"),
    ("Ulushni izohlash", "Jadvaldagi muzeylar uch guruh jami sonining taxminan qancha qismini tashkil qiladi?", ["50 + 134 + 1167 = 1351. Jami 1351 ta.","134 ni 1351 ga bo‘lib, 100 ga ko‘paytirsak, taxminan 9,9 foiz chiqadi."], "Uch guruh jami sonining qariyb o‘ndan biri muzeylardir.", 30, "Ularning foiz bo‘yicha ulushi"),
    [
        ("Uyini sog‘ingan qush haqidagi hikoyaga qaysi maqol mos?", ["Har qush o‘z uyasiga qarab uchar.","Yetti o‘lchab, bir kes.","Til bilgan el biladi."], "Uya qushning o‘z makonini bildiradi.", 28, "Hikoyatga mos maqollarni tanlang"),
        ("«Sinfga kirdim va quvondim» gapidan holat fe’lini yozing.", "quvondim", "Quvondim ichki kechinmani bildiradi.", 28, "Maktabga kelgan ilk kunim"),
        ("Jadvaldagi qaysi guruh son jihatidan eng kichik?", ["Teatrlar","Muzeylar","Mehmonxonalar"], "50 soni 134 va 1167 dan kichik.", 29, "Teatr 50 Muzey 134 Mehmonxona 1167"),
        ("«134 ta muzey bor. Ular teatrlardan ko‘p» gaplarida ular qaysi guruhga ishora qiladi?", ["Muzeylarga","Teatrlarga","Mehmonxonalarga"], "Avvalgi gapda muzeylar tilga olingan.", 29, "Teatr 50 Muzey 134 Mehmonxona 1167"),
        ("Muzeylar ulushini hisoblashda qaysi sonni jami deb olamiz?", ["1351","134","1167"], "Uchala guruh sonini qo‘shamiz.", 30, "Ularning foiz bo‘yicha ulushi"),
    ])

practice(
    "She’rni sharhlaymiz va loyiha shaklini tanlaymiz",
    ("Taxmin va tekshiruv", "She’rda notanish so‘z uchrasa, avval misraga qarab ma’nosini taxmin qiling. So‘ng izohli lug‘at bilan solishtiring. Masalan, muddao so‘zi maqsad, istak ma’nosini bildiradi.", 31, "So‘zlar Taxminim Lug‘atda"),
    ("Jonajon Vatanim. Birinchi bosqich", "Hikoya, she’r, surat yoki qo‘shiqdan birini tanlang. Unda tug‘ilgan joyingizning qaysi xususiyatini ko‘rsatasiz? Tanlagan shaklingiz bu maqsadga nega mosligini ikki gapda yozing.", 32, "Qobiliyatingizga mos ifoda usuli"),
    ("O‘xshatish ma’nosi", "«Tuprog‘ini tilloday suyib» misrasidagi tilloday so‘zini sharhlang.", ["Tilla qimmatli narsa. Tuproq unga qiyoslangan.","Suyib so‘zi gap mehr va qadrlash haqida ekanini ko‘rsatadi."], "Shoir yurt tuprog‘ini juda aziz bilishni ifodalaydi.", 32, "Tuprog‘ini tilloday suyib"),
    [
        ("«Mening muddaom» birikmasida muddao o‘rniga qaysi so‘z mos?", ["maqsadim","hovlim","daraxtim"], "Muddao ko‘zlangan maqsadni bildiradi.", 31, "So‘zlar Taxminim Lug‘atda"),
        ("Misrada tuproq nimaga qiyoslangan?", ["Tillaga","Suvga","Ko‘zguga"], "Tilloday so‘zidagi -day o‘xshatishni bildiradi.", 32, "Tuprog‘ini tilloday suyib"),
        ("Qaysi fe’l ichki kechinmani anglatadi?", ["suymoq","yozmoq","olmoq"], "Suymoq sevgi tuyg‘usini bildiradi.", 32, "anglamoq, suymoq, ranglamoq"),
        ("«Yozmoq, suymoq, o‘ylamoq» qatoridan jismoniy harakatni yozing.", "yozmoq", "Yozishda qo‘l harakati bajariladi.", 32, "anglamoq, suymoq, ranglamoq"),
        ("Loyiha tanlovini qaysi gap asoslaydi?", ["Mahallam ranglarini ko‘rsatish uchun surat tanladim.","Men hikoya tanladim.","Loyiham tayyor."], "Tanlov nima maqsadda qilingani aytilgan.", 32, "Qobiliyatingizga mos ifoda usuli"),
    ])

practice(
    "Qishloq va daraxt tasvirida belgilar",
    ("Tasvirda aniq belgi", "«Kenglik bor» gapiga rang va joyni qo‘shsak, o‘quvchi manzarani aniqroq ko‘z oldiga keltiradi. Masalan, «Qishloqning shimoli-g‘arbida qizil tuproqli kenglik yastangan».", 33, "qizil tuproqli kenglik"),
    ("Ikki tasvir", "Bir matnda qishloq atrofidagi tog‘ va kengliklar, ikkinchisida tom bo‘yi daraxt tasvirlanadi. Har biri uchun ikki belgi ajrating. Sarlavhada tasvir markazidagi narsani va uning qiziq jihatini ifodalang.", 34, "Daraxtning bo‘yi uyimiz tomi bilan teng edi"),
    ("Sarlavha tanlash", "Daraxt bahor va kuz boshida gullaydi, ammo meva bermaydi. Uning o‘ziga xosligini sarlavhada ko‘rsating.", ["Asosiy narsa daraxt.","Uning yiliga ikki bor gullashi kishini hayratga soladi."], "Ikki marta gullaydigan daraxt.", 34, "bahor va kuz boshlarida"),
    [
        ("Qaysi birikmada kishiga xos belgi tabiiy qo‘llangan?", ["oqil bobo","oqil qish","oqil bino"], "Oqil so‘zi aql bilan ish tutadigan odamga mos.", 33, "Chap ustundagi so‘zlarni"),
        ("«Qizil tuproqli kenglik» birikmasida rang bildirgan so‘zni yozing.", "qizil", "Qizil tuproq rangini ko‘rsatadi.", 33, "qizil tuproqli kenglik"),
        ("Daraxtning bo‘yi nima bilan qiyoslangan?", ["Uy tomi bilan","Ariq eni bilan","Tog‘ balandligi bilan"], "Daraxt uyning tomi bilan teng bo‘lgan.", 34, "Daraxtning bo‘yi uyimiz tomi bilan teng edi"),
        ("Daraxt qachon gullagan?", ["Bahor va kuz boshlarida","Faqat yozda","Qishning oxirida"], "Ikki fasl boshida gullashi g‘ayrioddiy belgi.", 34, "bahor va kuz boshlarida"),
        ("Qaysi gap tashqi ko‘rinishni tasvirlaydi?", ["Daraxtning tanasi sip-silliq edi.","Biz daraxtni ko‘rdik.","Daraxt oldiga bordik."], "Sip-silliq so‘zi tananing belgisini ifodalaydi.", 34, "Daraxtning bo‘yi uyimiz tomi bilan teng edi"),
    ])

practice(
    "Milliy libos tasviri va ijodiy ish",
    ("Portretni so‘z bilan chizing", "Avval kiyimning umumiy ko‘rinishini ayting. Keyin rang va mayda bezaklarni tasvirlang. «Alvon ko‘ylak ustidan tillarang kamzul kiygan bola kitob ushlab turibdi» gapida ikki kiyim rangi bilan ajralgan.", 35, "alvon ko‘ylak, tillarang kamzul"),
    ("Jonajon Vatanim. Ikkinchi bosqich", "Tanlagan usulingizda ijodiy ish tayyorlang. Milliy libos yoki do‘ppi tasviridan foydalansangiz, uning shakli, rangi va bezagini aniq ifodalang. Ishingizga nom bering.", 35, "Vatanga muhabbatingizni ifodalovchi"),
    ("Belgidan turini aniqlash", "To‘q rangli do‘ppidagi naqshlar oq ipda tikilgan. Atrofida o‘n oltita qubba tasviri bor. Qaysi do‘ppi tasvirlangan?", ["Avval asos va naqsh rangini ajrataman.","So‘ng qubbalar sonini tavsif bilan solishtiraman."], "Bu Chust do‘ppisi.", 36, "timsollar oq iplarda tikilgan"),
    [
        ("«Tillarang kamzul» birikmasidagi otni yozing.", "kamzul", "Tillarang kiyim rangini bildiradi.", 35, "alvon ko‘ylak, tillarang kamzul"),
        ("«Alvon ko‘ylak» birikmasida alvon nimani bildiradi?", ["Rangni","Narxni","Sanoqni"], "Alvon yorqin qizil tusni ifodalaydi.", 35, "alvon ko‘ylak, tillarang kamzul"),
        ("Do‘ppining gardish shaklidagi qismi nima deb ataladi?", "kizak", "Do‘ppi tepa, kizak va jiyakdan tuzilgan.", 35, "kizak (gardish shaklida)"),
        ("Chust do‘ppisidagi timsollar qanday rangdagi ip bilan tikilgan?", ["Oq","Qora","Yashil"], "Oq ip to‘q asosda ko‘zga tashlanadi.", 36, "timsollar oq iplarda tikilgan"),
        ("Ikkinchi bosqichda qanday natija bo‘lishi kerak?", ["Tayyor ijodiy ish","Faqat usul nomi","Faqat baholash varag‘i"], "Tanlangan usulda mustaqil asar tayyorlanadi.", 35, "Vatanga muhabbatingizni ifodalovchi"),
    ])

practice(
    "Taqdimot, taqqoslash va qasida mutolaasi",
    ("Taqdimot rejasi", "Avval ish nomi va tanlagan usulingizni ayting. Keyin ishni ko‘rsating yoki o‘qib bering. Yakunda bir muhim fikrni ayting. Oldindan mashq qilib, taqdimotni ikki-uch daqiqaga sig‘diring.", 37, "taqdimotingiz 2-3 daqiqadan"),
    ("Mustaqil mutolaa", "«O‘zbekiston» qasidasidan parchani o‘qing. Bandlar oxirida qaytadigan «O‘zbekiston — Vatanim manim!» misrasiga e’tibor bering. Takror qanday tuyg‘uni kuchaytiradi? Javobingizni loyiha taqdimotiga qo‘shing.", 38, "Mustaqil o‘qish uchun"),
    ("Bir mavzu, ikki usul", "Mahalla haqidagi hikoya bilan shu mahalla tasvirlangan suratni qanday taqqoslaymiz?", ["Umumiy mavzu mahalla ekanini aytaman.","Hikoyada voqealar so‘z bilan ketma-ket beriladi. Suratda manzara ranglar orqali ko‘rinadi."], "Mavzu bir xil. Hikoya voqeani, surat esa manzarani yetkazishga qulay.", 37, "Ularning farqli jihatlari"),
    [
        ("Taqdimot uchun qaysi muddat tavsiya etilgan?", ["Ikki-uch daqiqa","O‘n daqiqa","Bir soat"], "Oldindan mashq qilish belgilangan vaqtga sig‘ishga yordam beradi.", 37, "taqdimotingiz 2-3 daqiqadan"),
        ("Taqqoslashda qaysi gap farqni ko‘rsatadi?", ["Biri ohang, ikkinchisi rang orqali ta’sir qiladi.","Ikkalasi ham Vatan haqida.","Ikkalasi ham menga yoqdi."], "Ohang va rang turli ifoda vositalari.", 37, "Ularning farqli jihatlari"),
        ("«O‘zbekiston — Vatanim manim!» satrida shoir kimning Vatani haqida so‘zlaydi?", ["O‘z Vatani haqida","Begona yurtdan kelgan mehmon haqida","Faqat bir shahar haqida"], "Vatanim so‘zidagi egalik qo‘shimchasi shoirning o‘ziga ishora qiladi.", 38, "O‘zbekiston - Vatanim manim"),
        ("Qasidadagi asosiy satrning takrorlanishi nimaga xizmat qiladi?", ["Yurtga mehrni ta’kidlashga","Sana sanashga","So‘zlarni alifbo bo‘yicha terishga"], "Takror asosiy tuyg‘uni esda qoldiradi.", 38, "Mustaqil o‘qish uchun"),
        ("Taqdimot boshida qaysi gap tanlovni tushuntiradi?", ["Vatanimning ranglarini ko‘rsatish uchun surat chizdim.","Mana, tugatdim.","Menga savol bormi?"], "Maqsad va unga mos shakl birga aytilgan.", 37, "taqdimotingiz 2-3 daqiqadan"),
    ])

practice(
    "Bob takrori. Ijodiy ishni mezon bilan baholaymiz",
    ("Bilimlarni birlashtiring", "Avval sifatlarni alifbo tartibida yozing. Keyin she’rdagi ko‘chma ifodani o‘z ma’nosida ishlating. Maqoldagi fe’llarni jismoniy harakat va ichki holatga ajrating.", 39, "Insonga xos sifatlarni alifbo tartibida"),
    ("Beshta mezon", "Har biriga bir balldan bering. Muallif shakl tanlovini tushuntirdimi? Ishini to‘liq ko‘rsatdimi? Nutq qoidalariga rioya qildimi? Vaqtga sig‘dimi? Taqdimot tushunarli bo‘ldimi? Bir yutuq va bitta aniq taklif yozing.", 40, "Ijodiy ishni to‘liq taqdim etsa"),
    ("Bahoni izohlaymiz", "Muallif ishini to‘liq, ravon va tushunarli namoyish qildi. Vaqtga sig‘di, ammo nega hikoya tanlaganini aytmadi. Necha ball berasiz?", ["To‘liqlik, nutq, vaqt va sifatga bittadan ball beraman.","Shakl tanlovi izohlanmagan. Shu bandga ball bermayman."], "5 balldan 4 ball. Keyingi safar hikoya tanlash sababini tushuntiring.", 40, "Ijodiy ishni to‘liq taqdim etsa"),
    [
        ("Qaysi qator alifbo tartibida?", ["Aqlli, bilimdon, dono, epchil","Dono, aqlli, bilimdon, epchil","Epchil, dono, aqlli, bilimdon"], "Dastlabki harflar A, B, D, E tartibida.", 39, "Insonga xos sifatlarni alifbo tartibida"),
        ("«Quyosh kulib qaraydi»dagi kulish qaysi gapda o‘z ma’nosida?", ["Singlim kuldi.","Bahor kuldi.","Gul kuldi."], "Singlim haqiqatan kula oladi.", 39, "Quyosh kulib qaraydi"),
        ("«Qush keladi, o‘z elini sevadi» gapidan ichki holat fe’lini yozing.", "sevadi", "Keladi harakatni, sevadi tuyg‘uni ifodalaydi.", 39, "Maqollardagi harakat va holat"),
        ("Beshta mezonning har biriga bir balldan berilsa, eng yuqori baho qancha?", ["5 ball","4 ball","10 ball"], "Beshta bir ball yig‘indisi besh ball.", 40, "Ijodiy ishni to‘liq taqdim etsa"),
        ("Qaysi gap buyum haqida xabar beradi?", ["Kitob javonda turibdi.","Kitob qayerda?","Kitobni olib kel!"], "Darak gapda kitobning joyi ma’lum qilingan.", 40, "ta darak gap tuzib"),
    ])

sys.exit(finish())
