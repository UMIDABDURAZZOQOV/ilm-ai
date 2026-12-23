import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-9/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
start("geo-uz-g9-p1", 7, "Inson va tabiat", "grade9/g9p1-ch07-inson-va-tabiat.json", first=42)
C = lambda n: ours(B + f"c-{n}.webp")
E8 = lambda n: ours(f"geografiya-8b/{n}.webp")
sho = P("shorlanish", 127, "39,444,538,668"); orol = P("orol-qurishi", 131, "76,364,524,518"); xiva = P("ichan-qala", 133, "56,478,312,680")
shu = C("shorlangan"); om = C("orol-maydoni"); osh = C("orol-shorligi"); say = C("sayyohlar"); dun = C("dunyo-turizm")
eko = E8("p067-sanoat-ekologiya"); tur = E8("p100-turizm"); zom = E8("p126-zomin")

lesson("Yer nega sho‘rlanadi?",
    figures=[sho, shu],
    cards=[
        card("Nima bo‘ladi?", "Yozda yerosti suvi bug‘lanadi. Suv ketadi, tuzi tuproqda qoladi.", 127, "Yozda yerosti suvlari bug‘lanib", fig="p127-shorlanish", rule=True),
        card("Oqibati", "Tuz ko‘paysa, yer unumi va hosil kamayadi.", 127, "ning unumdorligi va ekinlarning", rule=True),
        card("Qayerda ko‘p?", "Xorazm va Sirdaryoda deyarli hamma sug‘oriladigan yer sho‘rlangan.", 128, "yuqori darajada tarqalgan", fig="c-shorlangan", rule=True),
        card("Melioratsiya", "Yerni yaxshilash ishlari. Qish-bahorda sho‘r yuviladi.", 128, "yerlarning sifatini yaxshilashga", rule=True),
        card("Zovur", "Chuqur ariq. Ortiqcha sho‘r suvni daladan olib ketadi.", 128, "yerosti suvlari sathini pasaytirish", rule=True),
    ],
    examples=[
        ex("Xorazm", "267,6 ming ga sug‘oriladigan yerning 264,3 minggasi sho‘rlangan. Necha foiz?", ["264,3 : 267,6 ≈ 0,99."], "≈ 99 foiz", 129, "X orazm viloyati 267, 6", fig="c-shorlangan"),
        ex("Choynak", "Choynak ichida oq qatlam qoladi. Bu yer sho‘rlanishiga nimasi bilan o‘xshaydi?", ["Suv bug‘lanadi.", "Tuzi qoladi."], "Tuz bug‘lanmaydi", 127, "Yozda yerosti suvlari bug‘lanib", fig="p127-shorlanish"),
    ],
    qs=[
        ch("Yer sho‘rlanishining sababi nima?", ["Yerosti suvi bug‘lanib, tuz qoladi", "Yomg‘ir tuz olib keladi", "O‘simlik tuz chiqaradi"], ["Suv ko‘tariladi, bug‘lanadi.", "Tuz qoladi."], 127, "Yozda yerosti suvlari bug‘lanib", fig="p127-shorlanish"),
        ch("Zovur nima uchun qaziladi?", ["Sho‘r suvni olib ketish uchun", "Baliq boqish uchun", "Chegara uchun"], ["Yerosti suvi pasayadi.", "Sho‘r kamayadi."], 129, "Zovurlar orqali dalalardagi"),
        ch("Qaysi viloyatda sho‘rlanish eng kam?", ["Samarqand", "Buxoro", "Sirdaryo"], ["Yeri qiya, suv oqib ketadi.", "Samarqand."], 128, "kent, Samarqand, Andijon", fig="c-shorlangan"),
        num("Jizzaxda 303,4 ming ga yerning 225,3 minggasi sho‘rlangan. Sho‘rlanmagani necha ming ga?", "78.1", ["303,4 − 225,3.", "78,1."], 129, "Jizzax viloyati 303,4", unit="ming ga"),
        ch("Sho‘r qachon yuviladi?", ["Kuz-qish yoki erta bahorda", "Yozda, issiqda", "Hosil paytida"], ["Dala bo‘sh, bug‘lanish kam.", "Qish oldi yoki bahor."], 129, "kuz-qish davrida yoki erta bahorda"),
        ch("Tekis yerda sho‘rlanish nega ko‘proq?", ["Suv turib qoladi", "Shamol kuchli", "Yer qattiq"], ["Nishab yo‘q.", "Suv oqib ketmaydi."], 128, "chi yerlarning nishabligi"),
    ])

lesson("Orol nega quridi?",
    figures=[eko, orol, om, osh],
    cards=[
        card("Inson va tabiat", "Zavod havoni, suvni, yerni ifloslashi mumkin. Shuning uchun filtr qo‘yiladi.", 130, "oqava suvlarni tozalab", fig="p067-sanoat-ekologiya", rule=True),
        card("Orol edi", "1960-yilda dunyoda to‘rtinchi ko‘l edi.", 131, "bo‘yicha dunyoda to‘rtinchi", fig="p131-orol-qurishi", rule=True),
        card("Sabab", "Paxta ko‘paydi, Amudaryo va Sirdaryo suvi dalaga ketdi. Orolga yetmay qoldi.", 131, "Paxta ekin maydonlarining kengaytirilishi", rule=True),
        card("Natija", "Maydon 68,9 dan 7,7 ming km² ga tushdi.", 132, "Maydoni, ming km2 68,9", fig="c-orol-maydoni", rule=True),
        card("Suv sho‘rlandi", "10 dan 150 promillega. Baliqlar yo‘qoldi.", 131, "o‘ndan ortiq turdagi baliqlarning", fig="c-orol-shorligi", rule=True),
        card("Orolqum", "Dengiz tubi cho‘l bo‘ldi. Shamol tuz ko‘taradi. Uni to‘xtatish uchun saksovul ekiladi.", 131, "qurigan qismida Orolqum", rule=True),
    ],
    examples=[
        ex("Necha marta kichraydi?", "1960: 68,9 ming km². 2014: 7,7.", ["68,9 : 7,7 ≈ 8,9."], "≈ 9 marta", 132, "Maydoni, ming km2 68,9", fig="c-orol-maydoni"),
        ex("Kichik Orol", "Qozog‘istonda Kichik Orol tiklanyapti. Nima qilingan?", ["To‘g‘on qurilgan.", "Suv oqib ketmaydi."], "To‘g‘on", 131, "Orol dengizida maxsus to‘g‘on"),
    ],
    qs=[
        ch("Orol qurishining asosiy sababi?", ["Daryo suvi dalalarga olindi", "Zilzila bo‘ldi", "Suv yer ostiga tushdi"], ["Amudaryo va Sirdaryo kamaydi.", "Sug‘orish."], 131, "Paxta ekin maydonlarining kengaytirilishi"),
        num("1960-yilda hajm 1089, 2014-yilda 23 km³. Necha km³ kamaydi?", "1066", ["1089 − 23.", "1066."], 132, "Suv hajmi, km3 1089 941", unit="km³"),
        ch("Suv kamaysa, sho‘rlik nima bo‘ladi?", ["Oshadi", "Kamayadi", "O‘zgarmaydi"], ["Tuz o‘sha-o‘sha, suv kam.", "Oshadi."], 132, "Ushbu ikki ko‘rsatkich", fig="c-orol-shorligi"),
        ch("Saksovul nega ekiladi?", ["Qum va tuzni ushlaydi", "Meva beradi", "Suv chiqaradi"], ["Ildizi qumni bog‘laydi.", "Shamol ko‘tara olmaydi."], 132, "lashtirish uchun saksovullar ekish"),
        ch("Orolbo‘yi iqlimi qanday o‘zgardi?", ["Qishi sovuqroq, yozi issiqroq", "Yil bo‘yi iliq", "Yomg‘ir ko‘paydi"], ["Dengiz yumshatib turardi.", "Endi farq katta."], 131, "ya‘ni o‘rtacha havo harorati qishda"),
        ch("Zavodni qayerga qurgan ma’qul?", ["Uylardan uzoqroqqa", "Maktab yoniga", "Shahar markaziga"], ["Havo ifloslanadi.", "Uzoqroqqa."], 130, "aholi yashash hududlaridan uzoqroq", fig="p067-sanoat-ekologiya"),
    ])

lesson("Dam olish va turizm",
    figures=[xiva, say, dun, tur, zom],
    cards=[
        card("Rekreatsiya va turizm", "Rekreatsiya — dam olib, kuch tiklash. Turizm — boshqa joyga vaqtincha sayohat.", 133, "kuchi hamda sog‘ligini qayta tiklash", rule=True),
        card("Sayyohlar ko‘paymoqda", "2022-yilda 5,2 mln, 2024-yilda 8,2 mln.", 133, "bu ko‘rsatkich 2024-yilda 8,2", fig="c-sayyohlar", rule=True),
        card("Nima foyda?", "Valyuta, soliq, ish o‘rni. Taksi, oshxona, hunarmand ham ishlaydi.", 134, "Xalqaro turizm orqali mamlakatga", rule=True),
        card("Tarixiy turizm", "Samarqand, Buxoro, Xiva, Shahrisabz.", 134, "Samarqand, Buxoro, Xiva, Shahrisabz", figs=["p133-ichan-qala", "p100-turizm"], rule=True),
        card("Ekoturizm", "Tabiatga zarar yetkazmay sayohat. Zomin, Ugom-Chotqol bog‘lari.", 134, "atrof-muhitni muhofaza qilish tamoyillariga", fig="p126-zomin", rule=True),
        card("Turistik zona", "«Chorvoq», «Zomin», «Samarqand siti». Quruvchiga soliq yengil.", 135, "turizmni rivojlantirish uchun maxsus", rule=True),
    ],
    examples=[
        ex("Necha foiz oshdi?", "5,2 → 8,2 mln.", ["8,2 − 5,2 = 3.", "3 : 5,2 ≈ 0,58."], "≈ 58 foiz", 133, "bu ko‘rsatkich 2024-yilda 8,2", fig="c-sayyohlar"),
        ex("Ekoturizmmi?", "Guruh Zominda qush kuzatdi, chiqindisini olib ketdi.", ["Tabiat uchun bordi.", "Zarar yetkazmadi."], "Ha, ekoturizm", 134, "atrof-muhitni muhofaza qilish tamoyillariga"),
    ],
    qs=[
        ch("2024-yilda eng ko‘p sayyoh qaysi davlatga bordi?", ["Fransiya", "Turkiya", "AQSH"], ["102 mln.", "Fransiya."], 134, "2024-yilda Fransiya", fig="c-dunyo-turizm"),
        num("Fransiyaga 102, Ispaniyaga 94 mln sayyoh kelgan. Farq necha mln?", "8", ["102 − 94.", "8."], 134, "2024-yilda Fransiya", unit="mln", fig="c-dunyo-turizm"),
        ch("Bizga eng ko‘p sayyoh qayerdan keladi?", ["Qo‘shni davlatlardan", "Amerikadan", "Avstraliyadan"], ["Qirg‘iziston, Qozog‘iston, Tojikiston.", "Yaqin, arzon."], 133, "Qozog‘iston va Tojikistondan"),
        ch("Qaysi joy tarixiy turizm uchun?", ["Ichan qal’a", "Chorvoq ko‘li", "Zomin archazori"], ["Qadimgi shahar.", "Xivada."], 134, "Samarqand, Buxoro, Xiva, Shahrisabz", fig="p133-ichan-qala"),
        ch("Bir yildan ortiq, ish haqi uchun borsa — turistmi?", ["Yo‘q", "Ha", "Faqat yozda"], ["Turist — bir yilgacha va ishlamaydi.", "Yo‘q."], 133, "shash joyidan boshqa hududlarga"),
        ch("Turizm qishloqqa nima beradi?", ["Yangi ish o‘rni", "Ko‘proq yomg‘ir", "Yangi daryo"], ["Mehmon uyi ochiladi.", "Odamlar ishlaydi."], 134, "mahalliy aholi uchun yangi"),
    ])

sys.exit(finish())
