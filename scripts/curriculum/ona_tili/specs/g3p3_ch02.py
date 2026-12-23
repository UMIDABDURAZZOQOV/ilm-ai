"""3-sinf, 3-qism: 1–10-mavzulardagi so‘z tarkibi, ot va loyihalar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g3-p3", 2, "Takrorlash, so‘z turkumlari va otlarning ma’no turlari",
      "grade3/g3p3-ch02-takrorlash-va-ot-mazmuni.json", first=3)


def practice(title, definition, activity, example, questions):
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=[ch(prompt, options, [solution], page, quote)
               for prompt, options, solution, page, quote in questions])


YASASH = "Jadvalni so‘z yasovchi qo‘shimchalarga mos so‘zlar topib to‘ldiring"
ZARAR = "zararsiz, zararli - asosdosh so‘zlar"
TURKUM = "Ot, sifat, son, fe‘l - so‘z turkumlaridir"
TASNIF = "Shaxs-narsaning belgi, sanog‘i va harakatini bildirgan so‘zlarni"
SO_ROQ = "So‘roqlar yordamida ot, sifat, son, fe‘llarni aniqlab"
NAMUNA = "Shaxs: Kim? Chegarachi, ... Narsa: Nima? Qo‘shiq"
YUTUQ = "Men shaxmat o‘ynay olaman. Bu - mening yutug‘im"
GURUH = "So‘zlarni quyidagi guruhlarga ajratib yozing"
TABIAT = "hayvonlar va yashil tabiatga qanday mehribonlik va yaxshilik qilishingiz mumkin"

practice(
    "Chorakni takrorlash: asos, yasovchi va bog‘lovchi qo‘shimcha",
    ("So‘zni qismlarga ajratish", "Asos so‘zning ma’nosini olib yuradi. Yasovchi qo‘shimcha yangi so‘z yasaydi. Bog‘lovchi qo‘shimcha so‘zlarni gapda bog‘laydi.", 8, ZARAR),
    ("Tahlil jadvali", "Har bir so‘z uchun asos va qo‘shimchalarni yozing. Har qo‘shimchaning vazifasini tekshiring.", 7, YASASH),
    ("Bir so‘zda ikki qo‘shimcha", "«Sirdoshga» so‘zini tahlil qiling.",
     ["Sir — asos, -dosh yangi ma’noli sirdosh so‘zini yasaydi.", "-ga sirdosh so‘zini gapdagi boshqa so‘zga bog‘laydi."],
     "sir + -dosh + -ga", 8, "ijodkorning, sirdoshga, odobsizdan"),
    [
        ("«Zararli» so‘zining asosi qaysi?", ["zarar", "-li", "zararl"], "Zararli va zararsiz so‘zlarida zarar umumiy.", 8, ZARAR),
        ("«Zararsiz» so‘zida yangi ma’no yasagan qo‘shimcha qaysi?", ["-siz", "-da", "-ning"], "Zararsiz so‘zi zarar yo‘qligini bildiradi.", 8, ZARAR),
        ("«Derazadan qaradi» birikmasida bog‘lovchi qo‘shimcha qaysi?", ["-dan", "-chi", "-dosh"], "-dan qayerdan qaraganini ifodalaydi.", 8, "odobsizdan, sholikordan, derazadan"),
        ("Qaysi juftlikda -chi yangi shaxs nomini yasagan?", ["gul — gulchi", "gul — gulga", "gul — guldan"], "Gulchi gul bilan shug‘ullanadigan kishini bildiradi.", 7, YASASH),
        ("«Ijodkorning asari» birikmasidagi -ning qanday vazifada?", ["ijodkorni asar so‘ziga bog‘laydi", "ijod so‘zidan yangi kasb nomini yasaydi", "asarning rangini bildiradi"], "-ning asar kimga tegishli ekanini bildiradi.", 8, "ijodkorning, sirdoshga, odobsizdan"),
    ],
)

practice(
    "So‘z turkumlari: ma’no va so‘roq orqali ajratish",
    ("To‘rt turkum", "Ot shaxs yoki narsani, sifat belgini, son sanoq yoki tartibni, fe’l harakatni bildiradi.", 10, TURKUM),
    ("Matnda sinang", "So‘zga gap ichida savol bering. Kim? va nima? otga, qanday? sifatga, nechta? songa, nima qildi? fe’lga yordam beradi.", 9, TASNIF),
    ("To‘rt so‘zni tahlil qilish", "«To‘rtta chaqqon bola yugurdi» gapidagi so‘zlarni turkumga ajrating.",
     ["Kim? Bola. Qanday? Chaqqon.", "Nechta? To‘rtta. Nima qildi? Yugurdi."],
     "to‘rtta — son, chaqqon — sifat, bola — ot, yugurdi — fe’l", 9, "Cholning to‘rtta o‘g‘li ham otalari kabi saxiy"),
    [
        ("«Tog‘ga qalin qor yog‘di» gapida sifat qaysi?", ["qalin", "qor", "yog‘di"], "Qanday qor? Qalin qor.", 10, "Tog‘ga qalin qor yog‘gan"),
        ("«Javlon va Salim qorbobo yasashdi» gapidagi harakatni toping.", ["yasashdi", "Salim", "qorbobo"], "Nima qilishdi? Yasashdi.", 11, "Javlon va Salim qorbobo yasashdi"),
        ("«Yettita echki bolasi» iborasidagi «yettita» qaysi turkumga kiradi?", ["son", "ot", "sifat"], "Yettita nechta? savoliga javob beradi.", 9, "Echki bolalari yettita bo‘lib"),
        ("Qaysi so‘z shaxs nomini bildiradi?", ["Imron", "orasta", "to‘rtta"], "Imron kishining ismi, ya’ni ot.", 12, "Belgini bildirgan so‘zlar: orasta"),
        ("«Orasta bola» birikmasida «orasta»ga qaysi savol beriladi?", ["qanday?", "kim?", "nechta?"], "Orasta bolaning belgisini bildiradi.", 11, "orasta va tartibli bola"),
    ],
)

practice(
    "So‘z turkumlari: to‘rt turkumni hikoyada ishlatish",
    ("So‘z tanlash", "Kichik hikoyada kim yoki nima qatnashganini ot bilan ifodalang. Belgisini sifat, sonini son, ishini fe’l bilan tasvirlang.", 13, "belgisini, sanog‘ini va harakatini bildirgan so‘zlar ishtirok etsin"),
    ("Qisqa yozma mashq", "Tasavvur qiling: maktab hovlisiga ikki qush qo‘ndi. Sarlavha va ikki gap yozing. Matningizdan ot, sifat, son va fe’lga bittadan misol toping.", 14, SO_ROQ),
    ("Hikoya uchun namuna", "Ikki qush va hovli haqida gaplar tuzing.",
     ["Qush — ot, ikkita — son.", "Kichkina — sifat, qo‘ndi — fe’l."],
     "Hovlidagi qushlar. Ikkita kichkina qush hovliga qo‘ndi. Ular don cho‘qidi.", 13, "hikoya tuzing va unga sarlavha toping"),
    [
        ("Qaysi gapda ot, sifat, son va fe’lning barchasi bor?", ["Ikkita kichkina qush qo‘ndi.", "Qush hovliga qo‘ndi.", "Kichkina qush qo‘ndi."], "Ikkita — son, kichkina — sifat, qush — ot, qo‘ndi — fe’l.", 13, "belgisini, sanog‘ini va harakatini bildirgan so‘zlar ishtirok etsin"),
        ("«Sakkizta»ni jadvalning qaysi ustuniga yozasiz?", ["son", "sifat", "fe’l"], "Nechta? Sakkizta.", 14, "qo‘lqop, sakkizta, o‘n, qora"),
        ("«Qora qo‘lqop» birikmasida qaysi so‘z ot?", ["qo‘lqop", "qora", "ikkalasi"], "Qo‘lqop narsa nomi, qora uning belgisi.", 14, "qo‘lqop, sakkizta, o‘n, qora"),
        ("«Bola qo‘lqop kiydi» gapidagi fe’l qaysi?", ["kiydi", "bola", "qo‘lqop"], "Kiydi nima qildi? savoliga javob beradi.", 14, "o‘qituvchi, kiydi, qo‘lqop"),
        ("Ikki qush hovliga qo‘ngani haqida yozilgan matnga qaysi sarlavha mos?", ["Hovlidagi qushlar", "Mening daftarim", "Maktab musobaqasi"], "Sarlavha matnning kim yoki nima haqida ekanini ko‘rsatadi.", 13, "hikoya tuzing va unga sarlavha toping"),
    ],
)

practice(
    "Otlarning ma’no turlari: shaxs, narsa va tabiat",
    ("Otga so‘roq berish", "Shaxs nomlari kim? yoki kimlar? so‘rog‘iga javob beradi. Buyum, o‘simlik, hayvon va tabiat hodisalariga nima? yoki nimalar? so‘raladi.", 17, NAMUNA),
    ("Otlarni guruhga yig‘ish", "Otlarni ma’nosiga qarab guruhlarga yozing: shaxslar, hayvonlar, buyumlar yoki tabiat hodisalari.", 18, "Har bir so‘z guruhiga o‘zingiz yana uchtadan so‘z yozing"),
    ("Bir gapdagi ikki ot", "«Shifokor bemorni davolaydi» gapida shaxslarni bildiruvchi otlarni toping.",
     ["Kim davolaydi? Shifokor.", "Kimni davolaydi? Bemorni."],
     "shifokor, bemor", 20, "el xizmatida, bemorlarni davolaydi"),
    [
        ("Qaysi otga kim? deb so‘raladi?", ["chegarachi", "qo‘shiq", "yomg‘ir"], "Chegarachi kishi nomini bildiradi.", 17, NAMUNA),
        ("«Qor» va «muz» qaysi guruhga mos?", ["tabiatga oid narsalar", "kasb egalari", "o‘quv qurollari"], "Qor va muz tabiatda uchraydi.", 19, "Yaralganman qor, muzdan"),
        ("«Rubob chaldi Ravshanjon» gapida narsa nomi qaysi?", ["rubob", "Ravshanjon", "chaldi"], "Rubob — cholg‘u asbobi.", 15, "Rubob chaldi Ravshanjon"),
        ("Qaysi qatorda faqat kishi nomini bildirgan otlar bor?", ["yozuvchi, ona, bobo", "yozuvchi, stul, bobo", "ona, quyosh, kuchuk"], "Yozuvchi, ona va bobo shaxsni bildiradi.", 16, "bo‘yoq, bobo, gul, globus, uchuvchi"),
        ("«… qattiq esib hamma yoqni to‘zitdi.» Gapga qaysi tabiat hodisasi mos?", ["Shamol", "Shifokor", "Stul"], "Shamol esadi; u tabiat hodisasidir.", 20, "qattiq esib hamma yoqni to‘zitdi"),
    ],
)

practice(
    "Ijodkorlik soati: «Mening yutuqlarim»",
    ("Kategoriyaga nom bering", "Bir guruhdagi narsalarning umumiy nomini toping. Masalan, sabzi, karam va qovoq — sabzavotlar.", 21, "Har bir qatordagi rasmlarga umumiy nom bering"),
    ("O‘zingiz haqida yozing", "Qaysi ishni bajara olishingizni yozing. Uni qachon yoki qanday mashq bilan o‘rganganingizni ayting. Uch gaplik matnga sarlavha qo‘ying.", 22, "mavzusida kichik matn yozing"),
    ("Yutuqni aniq tasvirlash", "Shaxmat o‘rganish haqidagi ikki gapni yozing.",
     ["Nimani bajara olishingizni ayting.", "Natijaga qanday erishganingizni yozing."],
     "Men shaxmat o‘ynay olaman. Bir oy davomida har kuni bir mashq bajardim.", 22, YUTUQ),
    [
        ("Sabzi, karam va qovoqqa qanday umumiy nom berish mumkin?", ["sabzavotlar", "mevalar", "o‘quv qurollari"], "Uchovlon sabzavotlar guruhiga kiradi.", 21, "ro‘zg‘or uchun sabzavotlar sotib oldilar"),
        ("Qaysi jumla yutuqni aniq ko‘rsatadi?", ["Men shaxmatda ot qanday yurishini o‘rgandim.", "Men ish qildim.", "Menga ko‘p narsa yoqadi."], "Birinchi gap aynan qaysi ko‘nikma o‘zlashtirilganini aytadi.", 22, YUTUQ),
        ("Yutuqqa yetish usulini qaysi gap ifodalaydi?", ["Har kuni bitta shaxmat mashqini bajardim.", "Shaxmat donalari oq va qora.", "Mening ismim Kamol."], "Bu gap natija uchun nima qilinganini tushuntiradi.", 22, "mavzusida kichik matn yozing"),
        ("«Men bir haftada o‘rgandim» gapida vaqtni qaysi so‘zlar bildiradi?", ["bir haftada", "o‘rgandim", "men"], "Bir haftada qachon yoki qancha vaqtda? savoliga javob beradi.", 22, "bir haftada erishganman"),
        ("Yutuqlar haqida yozilgan matnga nima mos sarlavha bo‘ladi?", ["Mening yutuqlarim", "Oshxonadagi buyumlar", "Yil fasllari"], "Sarlavha matnning mavzusini bildiradi.", 22, "mavzusida kichik matn yozing"),
    ],
)

practice(
    "Otlarni guruhlash: o‘simliklar, buyumlar va tabiat hodisalari",
    ("Ma’no guruhlari", "Hamma otga bir xil kichik guruh mos kelmaydi. Jo‘xori don, olma meva, lola gul bo‘lsa ham, barchasi o‘simlikka oid.", 24, GURUH),
    ("So‘roq va guruh", "Avval otga savol bering. Keyin nima turga mansub ekanini aniqlang: o‘simlikmi, o‘quv qurolimi yoki tabiat hodisasimi?", 26, "Kim? Nima? so‘roqlariga javob bo‘lgan so‘zlarni yozing"),
    ("Jadval namunasi", "«Jo‘xori, behi, lola, shaftoli»ni uch guruhga ayiring.",
     ["Jo‘xori — don, lola — gul.", "Behi va shaftoli — mevalar."],
     "Don: jo‘xori. Meva: behi va shaftoli. Gul: lola.", 24, "jo‘xori, olma, behi, boychechak, lola, shaftoli"),
    [
        ("Qaysi qatorda faqat mevalar bor?", ["olma, uzum, banan", "jo‘xori, olma, lola", "mosh, atirgul, uzum"], "Olma, uzum va banan meva nomlari.", 24, "uzum, banan, mosh, atirgul"),
        ("«Atirgul» qaysi guruhga kiradi?", ["gullar", "mevalar", "donlar"], "Atirgul — gul nomi.", 24, GURUH),
        ("«Chaqmoq chaqib, yomg‘ir sharros quydi» gapida hodisa nomlarini toping.", ["chaqmoq va yomg‘ir", "chaqib va quydi", "sharros va quydi"], "Chaqmoq va yomg‘ir tabiat hodisalarini bildirgan otlar.", 26, "Chaqmoq chaqib, yomg‘ir sharros quydi"),
        ("«Archa» so‘ziga qaysi savol beriladi?", ["nima?", "kim?", "qanday?"], "Archa daraxt nomini bildiradi.", 26, "Archa qishning qahratoniga bardosh beradi"),
        ("Qaysi ot maktabda foydalaniladigan buyum nomi?", ["daftar", "laylak", "kamalak"], "Daftar o‘quv quroli.", 25, "o‘quv qurollari nomlari"),
    ],
)

practice(
    "Ertakni yakunlash: kim? va nima? so‘roqlari",
    ("Qahramon va narsa nomi", "Odamni bildirgan otga kim? deb so‘raymiz. Hayvon, buyum va joy nomini bildirgan otga nima? deb so‘raladi.", 29, "Kim? Nima? so‘roqlariga javob bo‘lgan so‘zlarni yozing"),
    ("Ertakka yangi yakun", "Qahramonlar oldidagi muammoni toping. Ular nima qilganini va voqea qanday tugaganini ikki gapda yozing.", 27, "siz o‘z talqiningizda yakunlang"),
    ("Do‘stlik g‘olib bo‘ldi", "Quyonlar bayramga tayyorlanmoqda. Tulki va bo‘ri ularga xalal bermoqchi. Ertakni o‘zingizcha yakunlang.",
     ["Muammodan keyin qahramonlarning hamkorligini tasvirlang.", "Oxirgi gap voqea qanday tugaganini aytsin."],
     "Hayvonlar quyonlarga yordamga keldi. Ular birgalikda bayramni tinch kutib oldilar.", 28, "o‘rmondagi hayvonlar o‘zaro maslahatlashdilar"),
    [
        ("«Tulki chuqurga tushdi» gapida qaysi so‘z hayvon nomi?", ["tulki", "chuqurga", "tushdi"], "Tulki hayvonni bildirgan ot.", 28, "Bo‘ri bilan tulki yo‘lda kelayotib chuqurga tushib ketishdi"),
        ("Qaysi ot kim? so‘rog‘iga javob beradi?", ["o‘rmonchi", "quyon", "o‘rmon"], "O‘rmonchi kishi nomini bildiradi.", 29, "Kim? Nima? so‘roqlariga javob bo‘lgan so‘zlarni yozing"),
        ("«Chumoli topilmani olib ketdi» gapida nimani? savoliga qaysi so‘z javob?", ["topilmani", "chumoli", "ketdi"], "Chumoli nimani olib ketdi? Topilmani.", 29, "zil-zambil topilmani bir amallab yelkasiga"),
        ("Ertakni davom ettirishda qaysi gap avvalgi voqeaga mos?", ["Hayvonlar quyonlarga yordam berishga kelishdilar.", "Ustoz daftarlarni tekshirdi.", "Poyezd bekatdan jo‘nadi."], "Birinchi gap o‘rmondagi qahramonlarning ishini davom ettiradi.", 28, "o‘rmondagi hayvonlar o‘zaro maslahatlashdilar"),
        ("Ertak yakunida qaysi savolga javob berish kerak?", ["Muammo qanday hal bo‘ldi?", "Matnda nechta undosh bor?", "Muallifning ruchkasi qanday rangda?"], "Yakun voqeaning natijasini ko‘rsatadi.", 27, "siz o‘z talqiningizda yakunlang"),
    ],
)

practice(
    "Ijodkorlik soati: «Men tabiatni asrashga mas’ulman»",
    ("Gapda otlardan foydalaning", "Shaxs va narsa nomlarini tanlang. Ularni bir-biriga mazmunan bog‘lab gap tuzing.", 30, "mazmun jihatidan bog‘lab, bitta gap tuzing"),
    ("Ikki ustunli reja", "Hayvonlarga qanday yordam berishingizni va yashil tabiatga qanday g‘amxo‘rlik qilishingizni alohida yozing. Rejadan kichik matn tuzing, otlarni belgilang.", 31, TABIAT),
    ("Rejadan matnga", "Qushlar va daraxtlarga ikki xil g‘amxo‘rlik haqida yozing.",
     ["Hayvonlar ustuniga qushlarga don berishni yozing.", "Yashil tabiat ustuniga nihollarni sug‘orishni yozing."],
     "Men qushlar uchun don qo‘yaman. Sinfdoshlarim bilan nihollarni sug‘oraman.", 31, TABIAT),
    [
        ("Qaysi ish hayvonlarga yordam ustuniga yoziladi?", ["Qushlarga suv qo‘yaman.", "Niholni sug‘oraman.", "Gulzorni yumshataman."], "Suv qushlarga g‘amxo‘rlik misoli.", 31, TABIAT),
        ("Qaysi gap yashil tabiatga g‘amxo‘rlikni bildiradi?", ["Nihol yonidagi chiqindini yig‘aman.", "Qushlarga don beraman.", "Mushukka suv quyaman."], "Nihol yashil tabiatga kiradi.", 31, TABIAT),
        ("«Bolalar qushlarga don sepdi» gapida kimlar? so‘rog‘iga qaysi so‘z javob?", ["bolalar", "qushlarga", "don"], "Bolalar — shaxslarni bildirgan ot.", 30, "Namuna: Kim? Bola"),
        ("«Bola nihol ekdi» gapida nima? so‘rog‘iga javob bo‘ladigan so‘z qaysi?", ["nihol", "bola", "ekdi"], "Nihol — o‘simlik nomi.", 30, "Nima? Qorparcha"),
        ("Reja asosida matn yozganingizdan keyin nimani aniqlaysiz?", ["Kim? va nima? so‘rog‘iga javob bo‘lgan so‘zlarni.", "Faqat gaplardagi vergullarni.", "Har bir so‘zning birinchi harfini."], "Topshiriqda otlarni so‘roqlar orqali topish so‘ralgan.", 31, "so‘roqlariga javob bo‘ladigan so‘zlarni aniqlang"),
    ],
)

sys.exit(finish())
