import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-10/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
C = lambda n: ours(B + f"c-{n}.webp")
M = lambda n: ours(B + f"m-{n}.webp")
E8 = lambda n: ours(f"geografiya-8b/{n}.webp")
start("geo-uz-g10-p1", 1, "Jahonning siyosiy xaritasi", "grade10/g10p1-ch01-siyosiy-xarita.json", first=1)
may, yir, son, ich, gur, yim, bos, tuz = C("davlat-maydoni"), C("eng-yirik"), C("davlatlar-soni"), M("ichki"), M("guruhlar"), C("yim-jon"), C("boshqaruv"), C("tuzilish")
fed = M("federativ")

lesson("Dunyoda nechta davlat bor?",
    figures=[may, yir, ich],
    cards=[
        card("194 ta davlat", "2022-yil boshida dunyoda 194 ta mustaqil davlat bor edi. 193 tasi BMT a‘zosi, Vatikan esa kuzatuvchi.", 6, "194 ta suveren davlat mavjud", rule=True),
        card("Katta va kichik", "Eng kattasi — Rossiya. Eng kichigi — Vatikan: 0,44 kv. km.", 7, "maydoni 1 ming km‘ ga yetmaydigan", fig="c-eng-yirik"),
        card("Dengizga chiqadigan davlatlar", "150 ta davlatning dengizga yo‘li bor. Ular orol, yarimorol yoki dengiz bo‘yida bo‘ladi.", 7, "bor davlatlar (jami 150 ta)", rule=True),
        card("Ichki davlatlar", "44 ta davlat dengizga chiqa olmaydi. O‘zbekiston ham shunday.", 7, "O‘zbekiston Respublikasi ham ichki kontinental davlat", fig="m-ichki", rule=True),
    ],
    examples=[
        ex("Ulushni topamiz", "44 ta ichki davlat 194 tadan necha foiz?", ["44 : 194 ≈ 0,227.", "0,227 · 100 ≈ 23."], "≈ 23 foiz", 7, "davlatlar jahon siyosiy xaritasida 44 ta", fig="m-ichki"),
        ex("Dengiz nega kerak?", "Ichki davlat yukini dengizga qanday olib chiqadi?", ["Avval qo‘shni davlatdan o‘tadi.", "Keyin portga yetadi.", "Yo‘l uzayadi, narx oshadi."], "Tashish qimmatroq", 7, "bevosita tutash bo‘lmagan davlatlar"),
    ],
    qs=[
        ch("Qaysi davlatlar eng ko‘p?", ["100–500 ming kv. km", "5 mln kv. km dan katta", "50–100 ming kv. km"], ["Eng uzun ustun — 56 ta."], 6, "100-500 ming km?; 56; 29%", fig="c-davlat-maydoni"),
        ch("Qaysi biri orol davlat?", ["Yaponiya", "Italiya", "Fransiya", "Mongoliya"], ["Italiya — yarimorol.", "Yaponiya to‘liq orollarda."], 7, "Orol davlatlar Yarimorol davlatlar"),
        ch("Qaysi biri dengizga chiqa olmaydi?", ["Mongoliya", "Misr", "Vetnam", "Kuba"], ["Mongoliya quruqlik ichida."], 7, "Efiopiya, Uganda, Boliviya", fig="m-ichki"),
        num("Rossiya 17,1, Hindiston 3,3 mln kv. km. Rossiya necha marta katta? (o‘ndan birgacha)", "5.2", ["17,1 : 3,3 ≈ 5,2."], 7, "1 Rossiya 17,1 185 Malta", fig="c-eng-yirik"),
        ch("Vatikan BMTda kim?", ["Kuzatuvchi", "A‘zo", "Rais"], ["193 ta davlat — a‘zo.", "Vatikan — kuzatuvchi."], 6, "kuzatuvchi davlat bo‘lib ishtirok"),
    ])

lesson("Yangi davlatlar qanday paydo bo‘ldi?",
    figures=[son],
    cards=[
        card("Davlatlar ko‘paydi", "1900-yilda 57 ta edi, 2022-yilda 194 ta. Mustamlakalar ozod bo‘ldi, yirik davlatlar parchalandi.", 8, "mustaqil davlatlar soni muntazam o‘sib keldi", fig="c-davlatlar-soni", rule=True),
        card("1991-yil", "Sovet Ittifoqi parchalandi. 15 ta yangi davlat paydo bo‘ldi. Biri — O‘zbekiston.", 8, "Buning natijasida 15 ta yangi mustaqil davlat", rule=True),
        card("Ajralganlar", "Yugoslaviya bo‘linib ketdi. 1993-yilda Chexoslovakiya o‘rnida Chexiya va Slovakiya qoldi.", 8, "o‘rnida Chexiya va Slovakiya"),
        card("Birlashganlar", "1990-yilda ikki Germaniya birlashdi. O‘sha yili ikki Yaman ham birlashdi.", 8, "yagona Germaniya Federativ Respublikasi"),
        card("Eng yoshi", "Janubiy Sudan. 2011-yil 9-iyulda Sudandan ajraldi.", 8, "hozirgi paytda dunyodagi eng yosh mustaqil davlat", rule=True),
    ],
    examples=[
        ex("Afrika 45 yilda", "Mustaqil davlatlar 1945-yilda 3 ta, 1990-yilda 52 ta edi. Nega?", ["Oldin Afrika mustamlaka edi.", "Urushdan keyin mustamlakalar ozod bo‘la boshladi."], "Mustamlaka tizimi yemirildi", 7, "mustamlaka tizimining yemirilishi"),
        ex("Tartiblaymiz", "Eritreya, O‘zbekiston, Janubiy Sudan. Qaysi biri oldin mustaqil bo‘ldi?", ["O‘zbekiston — 1991.", "Eritreya — 1993.", "Janubiy Sudan — 2011."], "O‘zbekiston, Eritreya, Janubiy Sudan", 8, "Afrikada 1993-yil ko‘p yillik urush natijasida"),
    ],
    qs=[
        num("1900-yilda 57 ta, 2022-yilda 194 ta davlat bor edi. Nechtaga ko‘paydi?", "137", ["194 − 57 = 137."], 8, "mustaqil davlatlar soni muntazam o‘sib keldi", unit="ta", fig="c-davlatlar-soni"),
        ch("Qaysi davrda davlatlar eng tez ko‘paydi?", ["1945–1990", "1900–1945", "2000–2022"], ["76 dan 172 ga chiqdi.", "Bu davrda mustamlakalar ozod bo‘ldi."], 7, "mustamlaka tizimining yemirilishi", fig="c-davlatlar-soni"),
        ch("Sovet Ittifoqi o‘rnida nechta davlat paydo bo‘ldi?", ["15", "10", "27"], ["O‘zbekiston ham shu 15 tadan biri."], 8, "Buning natijasida 15 ta yangi mustaqil davlat"),
        ch("1990-yilda qaysi davlat birlashdi?", ["Germaniya", "Yugoslaviya", "Chexoslovakiya", "Sudan"], ["Qolganlari parchalangan."], 8, "yagona Germaniya Federativ Respublikasi"),
        ch("Eritreya qaysi davlatdan ajralgan?", ["Efiopiya", "Sudan", "Indoneziya"], ["1993-yil, urushdan keyin."], 8, "Eritreya Efiopiya tarkibidan ajralib"),
        ch("Dunyodagi eng yosh davlat?", ["Janubiy Sudan", "Sharqiy Timor", "Chernogoriya", "Palau"], ["Timor — 2002.", "Chernogoriya — 2006.", "Janubiy Sudan — 2011."], 8, "hozirgi paytda dunyodagi eng yosh mustaqil davlat"),
    ])

lesson("Boy va rivojlanayotgan davlatlar",
    figures=[gur, yim],
    cards=[
        card("Yalpi ichki mahsulot", "Mamlakatda bir yilda yaratilgan hamma mahsulot va xizmat narxi. Qisqasi — YIM.", 10, "bozor narxidagi qiymatini ifodalaydi", rule=True),
        card("Uch guruh", "BMT davlatlarni uchga bo‘ladi: rivojlangan, rivojlanayotgan, o‘tish iqtisodiyotidagi.", 10, "rivojlangan, rivojlanayotgan va o‘tish iqtisodiyotidagi", rule=True),
        card("Katta yettilik", "AQSH, Kanada, Yaponiya, Germaniya, Fransiya, Buyuk Britaniya, Italiya.", 10, "Ushbu guruhga AQSH, Kanada, Yaponiya, Germaniya", fig="m-guruhlar", rule=True),
        card("Tayanch davlatlar", "Xitoy, Hindiston, Braziliya, Meksika. Aholisi va boyligi juda ko‘p.", 10, "tayanch rivojlanayotgan mamlakatlar guruhini", rule=True),
        card("Qatar nega «rivojlangan» emas?", "Puli ko‘p, lekin u faqat neft-gazdan keladi. Zavod va texnologiyasi kam.", 11, "iqtisodiyoti xomashyo resurslariga asoslanganligi"),
        card("O‘zbekiston", "O‘tish iqtisodiyotidagi davlat: rejali xo‘jalikdan bozorga o‘tgan.", 11, "O‘zbekiston ham o‘tish iqtisodiyotidagi", rule=True),
    ],
    examples=[
        ex("Jami va kishi boshiga", "Xitoy YIMi dunyoda 1-o‘rinda. Nega kishi boshiga hisobda 78-o‘rinda?", ["YIM juda katta.", "Lekin u 1,4 mlrd kishiga bo‘linadi.", "Bir kishiga kam tegadi."], "Aholisi juda ko‘p", 10, "aholi jon boshiga nisbatan hajmi"),
        ex("Kishi boshiga YIM", "Yaponiya: YIM 5305 mlrd dollar, aholi 126 mln. Bir kishiga qancha?", ["5305 mlrd = 5 305 000 mln.", "5 305 000 : 126 ≈ 42 100."], "≈ 42 100 dollar", 11, "Yaponiya 377,9 126 5305"),
    ],
    qs=[
        ch("Qaysi davlat Katta yettilikda yo‘q?", ["Xitoy", "Italiya", "Kanada", "Yaponiya"], ["Xitoy — tayanch rivojlanayotgan davlat."], 10, "Ushbu guruhga AQSH, Kanada, Yaponiya, Germaniya", fig="m-guruhlar"),
        ch("Kishi boshiga YIM eng ko‘p davlat?", ["AQSH", "Germaniya", "Yaponiya"], ["63 078 dollar."], 10, "aholi jon boshiga nisbatan hajmi", fig="c-yim-jon"),
        ch("Rivojlangan davlat nimani ko‘p sotadi?", ["Tayyor mahsulot", "Xom neft", "Paxta"], ["Zavodda ishlangan mahsulot qimmat turadi."], 10, "tayyor mahsulotlar tarkibi yetakchilik qiladi"),
        ch("Neft sotuvchi davlatlar guruhi?", ["Qatar, Kuvayt, BAA", "Turkiya, Eron, Pokiston", "Fransiya, Italiya, Kanada"], ["Qatar, Kuvayt, BAA neft-gaz hisobiga yashaydi."], 11, "neft eksport qiluvchi mamlakatlar guruhi sifatida", fig="m-guruhlar"),
        ch("O‘zbekiston qaysi guruhda?", ["O‘tish iqtisodiyotidagi", "Katta yettilik", "Neft eksport qiluvchi"], ["Sobiq Ittifoq davlatlari shu guruhda."], 11, "O‘zbekiston ham o‘tish iqtisodiyotidagi"),
        num("Kishi boshiga YIM AQSHda 63 078, Hindistonda 6 532 dollar. AQSHda necha marta ko‘p? (butun son)", "10", ["63 078 : 6 532 ≈ 9,7.", "Yaxlitlasak 10."], 10, "aholi jon boshiga nisbatan hajmi", fig="c-yim-jon"),
    ])

lesson("Respublika va monarxiya",
    figures=[bos],
    cards=[
        card("Ikki xil boshqaruv", "Respublikada rahbarni saylashadi. Monarxiyada taxt meros bo‘lib o‘tadi.", 13, "respublika va monarxiyaga ajratiladi", rule=True),
        card("151 va 43", "Respublika — 151 ta, monarxiya — 43 ta.", 13, "respublika bo‘lgan 151 ta davlat", fig="c-boshqaruv", rule=True),
        card("Prezidentlik respublikasi", "Asosiy hokimiyat prezidentda. AQSH, Braziliya, O‘zbekiston.", 13, "Prezidentlik respublikalariga AQSH, Meksika", rule=True),
        card("Parlamentar respublika", "Asosiy hokimiyat parlamentda. Germaniya, Italiya, Hindiston.", 13, "lari parlamentga tegishli bo‘lib", rule=True),
        card("Konstitutsion monarxiya", "Qirol bor, lekin davlatni parlament va hukumat boshqaradi. Buyuk Britaniya, Yaponiya. Bunday davlat 38 ta.", 13, "davlat boshqaruvida parlament va hukumatning", rule=True),
        card("Mutlaq monarxiya", "Hamma hokimiyat monarxda. 5 ta: Saudiya Arabistoni, Ummon, Qatar, Bruney, Vatikan.", 13, "monarxning vakolatlari cheklanmagan", rule=True),
    ],
    examples=[
        ex("Kanada qiroli kim?", "Kanadada davlat rahbari — Buyuk Britaniya monarxi. Davlatni kim boshqaradi?", ["Kanada — Hamdo‘stlik qirolligi.", "Amalda bosh vazir boshqaradi."], "Bosh vazir", 13, "asosiy rol bosh vazirga tegishli"),
        ex("Teokratik monarxiya", "Vatikan va Saudiya Arabistoni nimasi bilan ajralib turadi?", ["Monarx davlatni boshqaradi.", "U diniy rahbar ham."], "Monarx — diniy rahbar ham", 14, "monarx diniy rahbar vazifasini ham bajaradi"),
    ],
    qs=[
        ch("O‘zbekiston qanday davlat?", ["Prezidentlik respublikasi", "Parlamentar respublika", "Konstitutsion monarxiya"], ["Asosiy vakolat prezidentda."], 13, "Afg‘oniston, Belarus, Qozog‘iston, O‘zbekiston kabi"),
        ch("Qaysi biri mutlaq monarxiya?", ["Ummon", "Yaponiya", "Buyuk Britaniya", "Kanada"], ["Mutlaq monarxiya 5 ta.", "Ummon — shulardan biri."], 13, "(Saudiya Arabistoni, Ummon, Qatar, Bruney)"),
        ch("Qaysi biri parlamentar respublika?", ["Germaniya", "AQSH", "Braziliya", "Meksika"], ["Qolgan uchtasida hokimiyat prezidentda."], 13, "Germaniya, Avstriya, Italiya, Bolgariya"),
        num("Monarxiya 43 ta. Konstitutsion — 38 ta. Mutlaq nechta?", "5", ["43 − 38 = 5."], 13, "Mutlaq monarxiyalarning umumiy soni 5 ta", unit="ta", fig="c-boshqaruv"),
        ch("Barbados 2021-yilda nima qildi?", ["Respublika bo‘ldi", "Monarxiya bo‘ldi", "Ikkiga bo‘lindi"], ["Hamdo‘stlik qirolligidan voz kechdi."], 14, "voz kechilib, respublika boshqaruv shakli joriy etildi"),
        ch("Aralash respublikada hukumatni kim tuzadi?", ["Prezident va parlament birga", "Faqat prezident", "Qirol"], ["Vakolat ikkisiga bo‘lingan."], 13, "Prezident va parlament birgalikda hukumat"),
    ])

lesson("Unitar va federativ davlatlar",
    figures=[tuz, fed],
    cards=[
        card("Unitar davlat", "Hamma joyda bitta qonun. Boshqaruv markazdan. O‘zbekiston, Fransiya.", 14, "yagona qonunchilik tizimi amal qiladi", rule=True),
        card("Federativ davlat", "Hududlarning o‘z qonuni va parlamenti ham bor. AQSH, Rossiya, Germaniya.", 14, "Bunday davlatlarda qonunchilik, ijro va sud hokimiyati", fig="m-federativ", rule=True),
        card("167 va 27", "Unitar davlat — 167 ta, federativ — 27 ta.", 14, "aksariyat qismi (167 tasi) unitar", fig="c-tuzilish", rule=True),
        card("Federatsiyalar ko‘paymoqda", "2010-yildan keyin Iroq, Nepal, Sudan va Janubiy Sudan qo‘shildi.", 14, "Iroq, Nepal, Sudan, Janubiy Sudan hisobiga"),
    ],
    examples=[
        ex("Nega ko‘pincha katta davlat?", "Rossiya, Kanada, AQSH, Braziliya, Avstraliya — federatsiya. Nega?", ["Hududi juda katta.", "Har joyning sharoiti har xil.", "Ba‘zi ishni joyida hal qilish oson."], "Katta hududni bo‘lib boshqarish oson", 14, "hududiy (shtatlar, provinsiyalar, respublikalar"),
        ex("Davlat pasporti", "AQSHni tavsiflang.", ["Dengiz bo‘yida.", "Prezidentlik respublikasi.", "Federativ.", "Katta yettilikda."], "Prezidentlik respublikasi, federatsiya", 13, "Prezidentlik respublikalariga AQSH, Meksika"),
    ],
    qs=[
        ch("Xaritada qaysi davlat ko‘k rangda?", ["Rossiya", "Fransiya", "Mongoliya"], ["Ko‘k rang — federativ davlat."], 14, "4-rasm. Unitar va federativ davlatlar", fig="m-federativ"),
        ch("Unitar davlatda qonun qanday?", ["Hamma joyda bitta", "Har viloyatda har xil", "Qonun yo‘q"], ["Boshqaruv markazlashgan."], 14, "yagona qonunchilik tizimi amal qiladi"),
        num("194 davlatdan 27 tasi federativ. Bu necha foiz? (butun son)", "14", ["27 : 194 ≈ 0,139.", "≈ 14 foiz."], 14, "Federativ davlatlarning soni", unit="%", fig="c-tuzilish"),
        ch("Federatsiyalar qaysi qit‘ada eng ko‘p?", ["Amerika", "Osiyo", "Afrika"], ["Amerikada — 7 ta.", "Osiyo va Afrikada — 6 tadan."], 14, "Amerikada 7 ta hamda Avstraliya"),
        ch("Nepalda 2008-yilda nima bo‘ldi?", ["Monarxiya o‘rniga respublika keldi", "Qirol taxtga chiqdi", "Hindistonga qo‘shildi"], ["Keyin federatsiya ham bo‘ldi."], 14, "2008-yili Nepalda monarxiyadan voz kechilib"),
    ])
sys.exit(finish())
