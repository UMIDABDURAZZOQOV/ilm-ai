import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-5/"
start("geo-uz-g5-p1", 2, "Yer — Quyosh sistemasidagi sayyora", "grade5/g5p1-ch02-yer-sayyora.json", first=3)

lesson("Quyosh, Oy va yulduzlar",
    figures=[pic(B + "p011-qutb-yulduzi.webp", 11, "1"), pic(B + "p012-quyosh-sistemasi.webp", 12, "1"),
             pic(B + "p013-oy-fazalari.webp", 13, "1"), pic(B + "p014-ufq-tomonlari.webp", 14, "1")],
    cards=[
        card("Yulduzlar", "Yulduzlar — Yerdan juda uzoqda joylashgan, nihoyatda qizigan osmon yoritgichlari. Odamlar ularni guruhlarga bo‘lib, yulduz turkumlari deb atagan: Katta Ayiq, Kichik Ayiq. Oltin Qoziq (Qutb) yulduzi doim Shimoliy qutb ustida turadi.", 12, "Shimoliy qutb ustida turadi", fig="p011-qutb-yulduzi"),
        card("Quyosh va sayyoralar", "Quyosh — Yerga eng yaqin yulduz, yorug‘lik va issiqlik manbayi. Uning diametri Yernikidan 109 marta uzun. Atrofida 8 ta sayyora aylanadi: Merkuriy, Venera, Yer, Mars, Yupiter, Saturn, Uran, Neptun.", [12, 12], ["Yer diametridan 109 marta uzun", "Uning atrofida 8 ta sayyora aylanib turadi"], fig="p012-quyosh-sistemasi"),
        card("Yulduz va sayyora farqi", "Yulduz o‘zidan nur sochadi. Sayyora nur sochmaydi, faqat Quyoshdan tushgan nurni qaytaradi.", 12, "Quyoshdan tushgan nurni qaytaradi"),
        card("Oy", "Oy — Yerning tabiiy yo‘ldoshi. U Yer atrofini deyarli bir oyda aylanib chiqadi. Bizga faqat Quyosh yoritgan qismi ko‘rinadi, shuning uchun Oy goh o‘roqqa, goh to‘liq doiraga o‘xshaydi.", 13, "Yerning tabiiy yo‘ldoshi", fig="p013-oy-fazalari"),
        card("Oriyentirlash", "Turgan joyni ufq tomonlariga nisbatan aniqlash oriyentirlash deyiladi. Shimolga qarab tursangiz, o‘ngda sharq, chapda g‘arb, orqada janub bo‘ladi.", 14, "o‘ng tomoningiz sharq, chap tomoningiz g‘arb, orqa tomoningiz janub", fig="p014-ufq-tomonlari"),
    ],
    examples=[
        ex("Uyga yo‘l", "Uyingiz g‘arbda. Siz shimolga qarab turibsiz. Uyga borish uchun qaysi tomonga yurasiz?", ["Shimolga qarasak, chap tomon — g‘arb.", "Uy g‘arbda, demak chapga yuramiz."], "Chapga", [14, 15], ["o‘ng tomoningiz sharq, chap tomoningiz g‘arb", "Uyingiz g‘arbda ekanligini bilasiz"], fig="p014-ufq-tomonlari"),
        ex("Oltin Qoziqni topamiz", "Osmonda Katta Ayiqni ko‘ryapsiz. Oltin Qoziq yulduzini qanday topasiz?", ["Cho‘mich chekkasidagi ikki yulduz oralig‘ini olamiz.", "Shu masofani besh marta qo‘yib chiqamiz."], "Oltin Qoziq shu chiziq uchida turadi", 12, "besh marta qo‘yib chiqilsa, Oltin Qoziq yulduziga boradi", fig="p011-qutb-yulduzi"),
    ],
    qs=[
        num("Quyosh atrofida nechta sayyora aylanadi?", "8", ["Merkuriydan Neptungacha sanaymiz.", "Jami 8 ta sayyora bor."], 12, "Uning atrofida 8 ta sayyora aylanib turadi"),
        ch("Sayyora yulduzdan nimasi bilan farq qiladi?", ["O‘zidan nur sochmaydi", "Doim bir joyda turadi", "Yerga juda yaqin turadi"], ["Yulduz o‘zi yonib, nur sochadi.", "Sayyora esa faqat Quyosh nurini qaytaradi."], 12, "Quyoshdan tushgan nurni qaytaradi"),
        ch("Oltin Qoziq yulduzi qaysi tomonni ko‘rsatadi?", ["Shimolni", "Janubni", "Sharqni", "G‘arbni"], ["Bu yulduz doim Shimoliy qutb ustida turadi.", "Demak, u shimolni ko‘rsatadi."], 14, "Oltin Qoziq yulduziga qarab shimolga", fig="p011-qutb-yulduzi"),
        ch("Quyoshga eng yaqin sayyora qaysi?", ["Merkuriy", "Yer", "Neptun", "Yupiter"], ["Sayyoralar qatorini Quyoshdan boshlab sanaymiz.", "Birinchisi — Merkuriy."], 12, "Uning atrofida 8 ta sayyora aylanib turadi", fig="p012-quyosh-sistemasi"),
        ch("Yangi oy qachon va qayerda ko‘rinadi?", ["Kechqurun, g‘arb tomonda", "Erta tongda, sharq tomonda", "Tushda, janub tomonda"], ["Yangi oy Quyosh botayotganda chiqadi.", "U kechqurun g‘arbda ko‘rinadi."], 13, "yangi oy kechqurun Quyosh botganda g‘arb tomonda ko‘rinadi"),
        ch("Siz sharqqa qarab turibsiz. Orqangizda qaysi tomon bo‘ladi?", ["G‘arb", "Shimol", "Janub", "Sharq"], ["Sharqning qarama-qarshi tomoni orqada qoladi.", "Sharqqa qarama-qarshi tomon — g‘arb."], 14, "Shimol, janub, sharq, g‘arb ufqning asosiy tomonlari", fig="p014-ufq-tomonlari"),
        ch("Tush vaqtida tayoqning eng qisqa soyasi bizda qaysi tomonga yo‘naladi?", ["Shimolga", "Janubga", "G‘arbga"], ["Tushda Quyosh janub tomonda turadi.", "Soya esa teskari tomonga — shimolga tushadi."], 15, "eng kalta bo‘lib, shimol tomonga yo‘nalgan bo‘ladi"),
        ch("Turgan joyni ufq tomonlariga nisbatan aniqlash nima deyiladi?", ["Oriyentirlash", "Masshtablash", "Tasvirlash", "Sayohat qilish"], ["Bu so‘z dunyo tomonlarini topishni bildiradi.", "Javob: oriyentirlash."], 14, "ufq tomonlariga nisbatan aniqlash oriyentirlash deyiladi"),
    ])

lesson("Yerning shakli va o‘lchamlari",
    figures=[pic(B + "p018-qadimgi-tasavvurlar.webp", 18, "127,415,436,513", raw=True), pic(B + "p017-toshkent-globusi.webp", 17, "252,53,410,257", raw=True), pic(B + "p017-meridian-parallel.webp", 17, "2")],
    cards=[
        card("Qadimgi tasavvurlar", "Qadimda hindistonliklar Yerni fillar ko‘tarib turadi, fillar esa ulkan toshbaqa ustida turadi deb o‘ylagan. Yunonlar esa Yerni atrofi okean bilan o‘ralgan yassi gumbaz deb bilgan.", 16, "fillar esa ulkan toshbaqa usti da turadi", fig="p018-qadimgi-tasavvurlar"),
        card("Sharsimonlik dalillari", "Miloddan avvalgi 4-asrda Aristotel dalillar keltirgan: qirg‘oqqa kelayotgan kemaning avval machtasi ko‘rinadi; Oy tutilganda Yer soyasi doira shaklida tushadi; baland ko‘tarilsak, ufq kengayadi.", 16, "miloddan avvalgi 4-asrda qadimgi yunon olimi Aristotel isbotlagan"),
        card("Globus — Yerning modeli", "Globus — Yerning juda kichraytirilgan modeli. «Toshkent globusi» O‘zbekiston Milliy universitetida saqlanadi. Uning balandligi 2,5 metr, og‘irligi 490 kilogramm.", [16, 17], ["Yerning juda kichraytirilgan shakli", "490 kilogramm(kg)ni tashkil etadi"], fig="p017-toshkent-globusi"),
        card("Qutblar va ekvator", "Yer aylanganda ikki nuqta o‘z joyida qoladi — bular shimoliy va janubiy qutb. Qutblardan baravar uzoqlikdagi katta aylana — ekvator. U 40 000 km dan uzun va Yerni ikki yarimsharga bo‘ladi.", 17, "Ekvator Yerni ikkita yarim sharga", fig="p017-meridian-parallel"),
        card("Parallel va meridian", "Ekvatordan bir xil uzoqlikda o‘tgan aylanalar — parallellar. Qutblarni tutashtirgan yarim aylanalar — meridianlar. Grinvich rasadxonasidan o‘tgani — Bosh meridian. Yer biroz siqiq, shuning uchun uning shakli geoid deyiladi.", [17, 18], ["Bosh meridian deb qabul qilingan", "geoid deyilsa, to‘g‘ri bo‘ladi"], fig="p017-meridian-parallel"),
    ],
    examples=[
        ex("Kema va ufq", "Dengizda kema yaqinlashyapti. Nega avval uning machtasi, keyin korpusi ko‘rinadi?", ["Yer yuzasi qabariq, u kemaning pastini to‘sib turadi.", "Kema yaqinlashgan sari qolgan qismi ham ko‘rinadi."], "Chunki Yer sharsimon", 16, "keyin korpusining suvdan ko‘tarilib chiqishi"),
        ex("Yer qanchalik siqiq?", "Yer markazidan yuzagacha ekvatorda 6378 km, qutblarda 6357 km. Farqi qancha?", ["6378 − 6357 = 21."], "21 km", 18, "6357 km ga teng bo‘lsa, ekvatorda 6378 km ga teng"),
    ],
    qs=[
        ch("Yerning sharsimonligini miloddan avvalgi 4-asrda kim isbotlagan?", ["Aristotel", "Martin Bexaym", "Kolumb", "Ptolemey"], ["U kema machtasi va Oy tutilishini dalil qilgan.", "Bu — yunon olimi Aristotel."], 16, "miloddan avvalgi 4-asrda qadimgi yunon olimi Aristotel isbotlagan"),
        ch("Oy tutilganda unga tushgan Yer soyasi qanday shaklda bo‘ladi?", ["Doira", "Kvadrat", "Uchburchak"], ["Sharning soyasi har doim bir xil shaklda.", "Yer soyasi — doira, bu sharsimonlik dalili."], 16, "Yer soyasining doira shaklda ekanligi"),
        ch("Yerni Shimoliy va Janubiy yarimsharga ajratadigan chiziq qaysi?", ["Ekvator", "Bosh meridian", "Yer o‘qi", "Shimoliy tropik"], ["U qutblardan baravar uzoqlikda o‘tadi.", "Bu katta aylana — ekvator."], 17, "Ekvator Yerni ikkita yarim sharga", fig="p017-meridian-parallel"),
        ch("Shimoliy va Janubiy qutblarni tutashtiruvchi yarim aylanalar nima deyiladi?", ["Meridianlar", "Parallellar", "Ekvator", "Ufq"], ["Parallellar ekvator bo‘ylab yo‘naladi.", "Qutblarni tutashtirgan chiziqlar — meridianlar."], 17, "yarim aylana chiziqlar me ri dianlar deb ataladi", fig="p017-meridian-parallel"),
        ch("Ekvatordan qutbga tomon parallellarning uzunligi qanday o‘zgaradi?", ["Qisqarib boradi", "Uzayib boradi", "O‘zgarmaydi"], ["Eng uzun parallel — ekvator.", "Qutbga yaqinlashgan sari aylanalar kichrayadi."], 17, "larga tomon qis qarib bo radi", fig="p017-meridian-parallel"),
        ch("Yerning haqiqiy shaklini qaysi so‘z eng to‘g‘ri ifodalaydi?", ["Geoid", "Silindr", "Kub", "Aniq shar"], ["Yer qutblarda biroz siqiq, yuzasi ham notekis.", "Bunday shakl geoid deyiladi."], 18, "geoid deyilsa, to‘g‘ri bo‘ladi"),
        ch("Bosh meridian qayerdan o‘tadi?", ["Grinvich rasadxonasidan", "Toshkentdan", "Shimoliy qutb atrofidan aylanib", "Mariana botig‘idan"], ["U Londondagi mashhur rasadxona bilan bog‘liq.", "Bosh meridian Grinvich rasadxonasidan o‘tadi."], 17, "Bosh meridian deb qabul qilingan"),
        num("Quruqlikdagi eng baland cho‘qqi — Jomolungmaning balandligi necha metr?", "8848", ["Bu dunyodagi eng baland tog‘ cho‘qqisi.", "Balandligi 8848 metr."], 18, "ning balandligi 8848 metr", unit="m"),
    ])

lesson("Yerning o‘z o‘qi va Quyosh atrofida aylanishi",
    figures=[pic(B + "p020-yillik-aylanish.webp", 20, "1"), pic(B + "p021-issiqlik-mintaqalari.webp", 21, "1"),
             table("kunlar", ["Sana", "Nomi", "Shimoliy yarimsharda"], [["22-iyun", "Quyoshning yozgi turish kuni", "Kunduz eng uzun, tun eng qisqa"], ["23-sentabr", "Kuzgi tengkunlik", "Kun va tun teng"], ["22-dekabr", "Quyoshning qishki turish kuni", "Kunduz eng qisqa, tun eng uzun"], ["21-mart", "Bahorgi tengkunlik", "Kun va tun teng"]])],
    cards=[
        card("Kecha va kunduz", "Yer o‘z o‘qi atrofida g‘arbdan sharqqa 24 soatda bir marta aylanadi. Bu vaqt sutka deyiladi. Quyosh nuri tushgan tomonda kunduz, qolgan tomonda kecha bo‘ladi.", 19, "Bir sutka 24 soatga teng"),
        card("Bir yil va kabisa yili", "Yer Quyosh atrofini 365 kun va 6 soatda aylanib chiqadi. Qolib ketgan 6 soatlar 4 yilda bir sutka bo‘ladi, shuning uchun har to‘rtinchi yil 366 kun — kabisa yili. Unda fevral 29 kun.", 19, "Yer Quyosh atrofini 365 kun (sutka) va 6 soatda", fig="p020-yillik-aylanish"),
        card("To‘rtta muhim kun", "Yil davomida Quyosh yarimsharlarni turlicha yoritadi. Shimoliy yarimsharda yoz bo‘lganda, Janubiy yarimsharda qish bo‘ladi.", [19, 20], ["Shimoliy yarimsharda yoz, Janubiy yarimsharda esa qish bo‘ladi", "Bu kunlarni bahorgi va kuzgi tengkunlik deyiladi"], fig="kunlar"),
        card("Tropiklar va qutbiy doiralar", "Quyosh 22-iyunda 23,5° shimoliy kenglikda tik tepaga keladi — bu shimoliy tropik. Janubiy tropik ham 23,5° da. 66,5° kengliklardan esa qutbiy doiralar o‘tadi: u yerda yilda kamida bir marta Quyosh bir sutka botmaydi.", [20, 21], ["Quyosh 23,5° shimoliy kenglikda tik tepaga keladi", "parallel chiziqlar qutbiy doiralar deyiladi"]),
        card("Issiqlik mintaqalari", "Yer yuzida bitta issiq, ikkita mo‘tadil va ikkita sovuq mintaqa bor. O‘zbekiston Shimoliy yarimsharning mo‘tadil mintaqasida joylashgan, shuning uchun bizda to‘rt fasl aniq almashadi.", 21, "Shimoliy yarimsharning o‘rtacha issiq (mo‘tadil) mintaqasida joylashgan", fig="p021-issiqlik-mintaqalari"),
    ],
    examples=[
        ex("Kabisa kuni qayerdan keladi?", "Har yili 6 soat ortib qoladi. 4 yilda qancha vaqt yig‘iladi?", ["6 soat × 4 = 24 soat.", "24 soat — bir sutka, u fevralga qo‘shiladi."], "Bir sutka", 19, "4 yilda 24 soat, ya‘ni bir sutka bo‘ladi"),
        ex("Avstraliyada qaysi fasl?", "Avstraliya Janubiy yarimsharda. O‘zbekistonda yoz bo‘lganda u yerda qaysi fasl bo‘ladi?", ["O‘zbekiston — Shimoliy yarimsharda.", "Shimolda yoz bo‘lsa, janubda qish bo‘ladi."], "Qish", 19, "Shimoliy yarimsharda yoz, Janubiy yarimsharda esa qish bo‘ladi"),
    ],
    qs=[
        ch("Kecha bilan kunduz nima uchun almashinadi?", ["Yer o‘z o‘qi atrofida aylangani uchun", "Oy Yer atrofida aylangani uchun", "Quyosh o‘chib-yongani uchun"], ["Quyosh Yerning faqat bir tomonini yoritadi.", "Yer aylangani sari yorug‘ va qorong‘i tomonlar almashadi."], 19, "faqat Quyoshga qaragan qismini yoritadi"),
        num("Kabisa yilida necha kun bor?", "366", ["Oddiy yil — 365 kun.", "Kabisa yiliga yana bir kun qo‘shiladi: 366."], 19, "to‘rtinchi yil 366 kun bo‘ladi"),
        ch("Shimoliy yarimsharda kunduz eng uzun bo‘ladigan kun qaysi?", ["22-iyun", "22-dekabr", "21-mart", "23-sentabr"], ["Bu Quyoshning yozgi turish kuni.", "U 22-iyunga to‘g‘ri keladi."], 19, "Quyoshning yozgi turish kuni deyiladi", fig="p020-yillik-aylanish"),
        ch("Quyosh ikkala yarimsharni bir xil yoritadigan kunlar qanday ataladi?", ["Tengkunlik", "Kabisa kuni", "Qutb kuni"], ["Bu kunlarda kun va tun teng bo‘ladi.", "Ular bahorgi va kuzgi tengkunlik deyiladi."], 20, "Bu kunlarni bahorgi va kuzgi tengkunlik deyiladi"),
        ch("O‘zbekiston qaysi issiqlik mintaqasida joylashgan?", ["Shimoliy mo‘tadil", "Issiq (tropik)", "Shimoliy sovuq", "Janubiy mo‘tadil"], ["Bizda to‘rt fasl aniq almashadi.", "Bu Shimoliy yarimsharning mo‘tadil mintaqasi."], 21, "Shimoliy yarimsharning o‘rtacha issiq (mo‘tadil) mintaqasida joylashgan", fig="p021-issiqlik-mintaqalari"),
        num("Yer yuzida jami nechta issiqlik mintaqasi bor?", "5", ["1 ta issiq, 2 ta mo‘tadil, 2 ta sovuq.", "1 + 2 + 2 = 5."], 21, "Yer yuzida bitta issiq, ikkita o‘rtacha issiq"),
        ch("Shimoliy tropik chizig‘i qaysi kenglikdan o‘tadi?", ["23,5° shimoliy kenglik", "66,5° shimoliy kenglik", "0° kenglik", "90° shimoliy kenglik"], ["22-iyunda Quyosh aynan shu kenglikda tik tepada bo‘ladi.", "Bu 23,5° shimoliy kenglik."], 20, "Quyosh 23,5° shimoliy kenglikda tik tepaga keladi"),
        ch("22-dekabrda Janubiy yarimsharda qaysi fasl bo‘ladi?", ["Yoz", "Qish", "Bahor", "Kuz"], ["Shu kuni Quyosh Janubiy yarimsharni eng ko‘p isitadi.", "Demak, u yerda yoz."], 19, "22-dekabr kuni Quyosh Janubiy yarimsharda ufqdan eng baland ko‘tariladi"),
    ])
sys.exit(finish())
