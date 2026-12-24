"""3-sinf, 3-qism: 21–32-mavzulardagi sifatlar, imlo va yozma loyihalar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g3-p3", 4, "Sifatlar, ularning yasalishi va imlosi",
      "grade3/g3p3-ch04-sifatlar-va-imlo.json", first=17)


def practice(title, definition, activity, example, questions):
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=[ch(prompt, options, [feedback], page, quote)
               for prompt, options, feedback, page, quote in questions])


SIFAT = "Shaxs-narsa belgisini bildirgan so‘zlar sifat deyiladi"
ANOR = "Anorning donalari qanday"
MAQSAD = "Nima uchun shu kalitlar sizga muvaffaqiyat olib keladi"
BELGI = "Sifatlar shaxs va narsaning rangini, mazasini, shaklini, hajmini"
TANLASH = "Otlarga xos belgini bildirgan sifatlarni tanlab"
YASASH = "-li, -dor qo‘shimchalari yordamida hosil qilingan sifatlar belgiga egalik"
SUVDAN = "Suvni tejash uchun uyingizda, maktabda qanday choralar ko‘rgansiz"
QARAMA_QARSHI = "Bir-biriga qarama-qarshi ma‘noli sifatlarga misollar yozing"

practice(
    "Sifatni topish va meva yoki hayvonni tavsiflash",
    ("Narsaning belgisi", "Shaxs yoki narsaning belgisini bildirgan so‘z sifatdir. Qanday? yoki qanaqa? savoli bilan uni topamiz.", 63, SIFAT),
    ("Bir nechta belgi", "Bitta narsani rang, shakl, maza yoki boshqa xususiyat bilan ta’riflang. Har bir belgini o‘sha narsaga bog‘lang.", 65, "Siz ham mevalardan biriga ta‘rif bering"),
    ("Anorni tasvirlash", "Anor donalarining rangi va o‘lchamini ta’riflang.",
     ["Qanday donalar? Qizil donalar.", "Qanday donalar? Mayda donalar."],
     "Anorning donalari mayda va qizil.", 65, ANOR),
    [
        ("«Yashil bog‘lar»dagi sifat qaysi?", ["yashil", "bog‘lar", "ikkalasi"], "Yashil bog‘larning rangini bildiradi.", 63, "oq kema, katta ko‘cha, yashil bog‘lar"),
        ("«Anorning shakli dumaloq» gapidagi belgi qaysi?", ["dumaloq", "anorning", "shakli"], "Dumaloq anorning shaklini bildiradi.", 65, "shakli dumaloq"),
        ("«Qalin po‘st» birikmasidagi sifatga qaysi savol mos?", ["qanday?", "nima?", "nechta?"], "Qalin — po‘stning belgisi.", 65, "Anorning po‘sti qanday"),
        ("Qaysi ta’rifda rang ham, maza ham ifodalangan?", ["qizil va shirin olma", "ikkita kichik olma", "katta va dumaloq olma"], "Qizil rang, shirin maza bildiradi.", 65, "Anorning mazasi qanday"),
        ("Qaysi ta’rif filga mos?", ["uzun xartumli va kuchli", "yo‘l-yo‘l va go‘shtxo‘r", "qo‘sh o‘rkachli va suvsizlikka chidamli"], "Filning xartumi uzun.", 67, "Uzun xartumli va kuchli"),
    ],
)

practice(
    "Ijodkorlik soati: muvaffaqiyat kalitlari",
    ("Maqsad va odat", "Nimaga erishmoqchi ekaningizni yozing. Unga yordam beradigan odatlarni tanlang va har birining foydasini tushuntiring.", 68, MAQSAD),
    ("Ikki yozma mashq", "Ro‘yxatga o‘zingizdan to‘rtta odat qo‘shing. Keyin ikki hayvon yoki hasharotni tanlang, ularga mos sifatlar yozib, bir farqini ayting.", 69, "Hasharot va hayvonlarning sifatlarini yozing"),
    ("Odatni asoslash", "Ravon o‘qishni o‘rganishga yordam beradigan bir odatni izohlang.",
     ["Maqsad — ravon o‘qish.", "Odat — har kuni bir necha daqiqa ovoz chiqarib o‘qish."],
     "Har kuni ovoz chiqarib o‘qiyman. Takrorlash ravonroq o‘qishimga yordam beradi.", 68, "Takrorlash Bilganini boshqalarga o‘rgatish"),
    [
        ("Qaysi gap maqsad va odatni bog‘laydi?", ["Ravon o‘qish uchun har kuni mashq qilaman.", "Menda ko‘k ruchka bor.", "Biz ertalab non sotib oldik."], "Birinchi gapda odatning maqsadi aniq.", 68, MAQSAD),
        ("«Nima uchun?» savoliga qaysi izoh mos?", ["Mavzuni takrorlasam, uni yaxshiroq eslab qolaman.", "Darslikning muqovasi ko‘k.", "Bugun juma."], "Izoh odatning foydasini aytadi.", 68, MAQSAD),
        ("Qaysi odat tushunilmagan mavzuni o‘rganishga yordam beradi?", ["Ustozdan savol so‘rash", "Tushunmagan joyni tashlab ketish", "Daftarni yopib qo‘yish"], "Savol mavzuni aniqlashtirishga yordam beradi.", 68, "Tushunmaganni so‘rash Takrorlash"),
        ("«Qanotli kapalak» birikmasida qaysi so‘z hasharotni ta’riflaydi?", ["qanotli", "kapalak", "ikkalasi"], "Qanday kapalak? Qanotli kapalak.", 69, "Hasharot va hayvonlarning sifatlarini yozing"),
        ("Ikki hasharotning farqini qaysi gap aniq tasvirlaydi?", ["Bu kapalak sariq, yonidagi chumoli esa qora.", "Kapalak va chumoli.", "Ikkalasi shu yerda."], "Sariq va qora belgilari ularning rangidagi farqni ko‘rsatadi.", 69, "Hasharot va hayvonlarning sifatlarini yozing"),
    ],
)

practice(
    "Sifatning otga bog‘lanishi: birikmadan matnga",
    ("Qaysi otga tegishli?", "Sifat narsaning o‘ziga xos belgisini bildiradi. Qanday? savolini otdan sifatga bering: qanday asal? — shirin asal.", 71, "shirin asal juda mazali"),
    ("Ta’rifni birikmada yozing", "Bitta ot uchun mos keladigan ikki sifat toping. Har bir sifatning qaysi narsaga tegishli ekanini ayting.", 72, "Ularni so‘z birikmasi shaklida daftaringizga yozing"),
    ("Asal ta’rifi", "«Asal» so‘ziga rang va maza bildiruvchi sifatlar qo‘shing.",
     ["Qanday rang? Sarg‘ish.", "Qanday maza? Shirin."],
     "sarg‘ish asal, shirin asal", 72, "asalning xususiyatlarini aniqlang"),
    [
        ("«Shirin asal»da sifat qaysi otga bog‘langan?", ["asal", "shirin", "ari"], "Qanday asal? Shirin asal.", 71, "shirin asal juda mazali"),
        ("Asalning mazasini qaysi so‘z bildiradi?", ["shirin", "qimmat", "quyuq"], "Shirin ta’mni anglatadi.", 71, "shirin asal juda mazali"),
        ("Qaysi javob sifat va otdan tuzilgan birikma?", ["xushbo‘y asal", "asal tayyorladi", "asalni oldi"], "Xushbo‘y asalning belgisini aytadi.", 72, "Ularni so‘z birikmasi shaklida daftaringizga yozing"),
        ("«Bahorda daraxtlar gullaydi» gapiga qanday daraxtlar ekanini ko‘rsatadigan so‘z qo‘shing.", ["yosh", "qiyg‘os", "ertalab"], "Yosh bevosita daraxtlarni ta’riflaydi.", 71, "Bahorda daraxtlar qiyg‘os gullaydi"),
        ("«Qalin po‘stli anor» birikmasida qalin po‘stli belgisi nimaga tegishli?", ["anorga", "asalga", "gulkosaga"], "Qanday anor? Qalin po‘stli anor.", 63, "Sifatlar gapda otlarga bog‘lanib keladi"),
    ],
)

practice(
    "Sifatning ma’no turlari: rang, maza, shakl va hajm",
    ("Belgilarni guruhlash", "Sifat rang, maza, shakl, hajm yoki boshqa xususiyatni bildirishi mumkin.", 74, BELGI),
    ("So‘zni mazmunga qarab tanlang", "Bitta sifat har xil birikmalarda boshqa ma’noda kelishi mumkin. Qalin kitob qalinlikni, qalin o‘rtoq yaqinlikni bildiradi.", 74, "Qalin kitob - qalin o‘rtoq"),
    ("Mos sifatni tanlash", "Kran ko‘targan yukni tasvirlashda «og‘ir» va «vazmin» so‘zlaridan birini tanlang.",
     ["Gapda yukning vazni tasvirlanmoqda.", "Bu yerda og‘ir yuk tabiiy birikma."],
     "Qudratli kran og‘ir yukni ko‘tardi.", 76, "Qudratli kran og‘ir yuklarni bemalol ko‘taradi"),
    [
        ("«Qizil gul»dagi sifat nimani bildiradi?", ["rangni", "mazani", "shaklni"], "Qizil — rang nomi.", 73, "oq, ochilgan, sariq, qizil, gullar"),
        ("«Shirin qovun»dagi sifat nimani bildiradi?", ["mazani", "hajmni", "rangni"], "Shirin qovunning ta’mini bildiradi.", 74, "shirin qovun - shirin uyqu"),
        ("Qaysi sifat shaklni ifodalaydi?", ["yumaloq", "baland", "mazali"], "Yumaloq narsaning shaklini aytadi.", 74, "yumaloq, to‘rtburchak, past"),
        ("Qaysi sifat binoning balandligini bildiradi?", ["baland", "sariq", "toza"], "Baland so‘zi o‘lchamga oid.", 74, BELGI),
        ("Qaysi birikma hidni ifodalashga mos?", ["xushbo‘y hid", "totli hid", "dumaloq hid"], "Xushbo‘y yoqimli hidni bildiradi.", 76, TANLASH),
    ],
)

practice(
    "Sifat yasovchi qo‘shimchalar: borlik va yo‘qlik",
    ("-li, -dor, -siz", "-li va -dor narsada belgi borligini, -siz esa o‘sha belgi yo‘qligini bildiradi: bilimli, jarangdor, tuzsiz.", 80, YASASH),
    ("Matndagi ikki xil qo‘shimcha", "Yasovchi qo‘shimcha yangi sifat yasaydi. Keyin shu so‘zga bog‘lovchi qo‘shimcha ham qo‘shilishi mumkin: hunar + -li + -ni.", 82, "Hunarlini Hamma sevar"),
    ("So‘zning ma’nosini solishtirish", "«Hunarli» va «hunarsiz» so‘zlarini tahlil qiling.",
     ["Hunar ikkala so‘zga asos.", "-li hunari borligini, -siz hunari yo‘qligini bildiradi."],
     "hunar + -li, hunar + -siz", 82, "Hunarlini Hamma sevar"),
    [
        ("Qaysi so‘z «bilimga ega» ma’nosini bildiradi?", ["bilimli", "bilimsiz", "bilimdan"], "-li belgi borligini bildiradi.", 80, "Bilimli (bilimga ega bo‘lgan) bola"),
        ("«Tuzsiz taom»dagi -siz nimani bildiradi?", ["taomga tuz solinmaganini", "taomga ko‘p tuz solinganini", "taomning rangini"], "-siz belgining yo‘qligini bildiradi.", 80, "tuzsiz (tuz solinmagan) taom"),
        ("«Jarangdor» so‘zining yasovchisini toping.", ["-dor", "-dan", "-li"], "Jarang asosiga -dor qo‘shilgan.", 80, "jarangdor (yoqimli, baland, jarangli) ovoz"),
        ("«Hunarlini» so‘zida qaysi qo‘shimcha sifat yasaydi?", ["-li", "-ni", "-lar"], "Hunar + -li sifat yasaydi, -ni uni gapga bog‘laydi.", 82, "Hunarlini Hamma sevar"),
        ("Qaysi so‘z yaprog‘i bor narsani ta’riflaydi?", ["yaproqli", "yaproqsiz", "yaproqdan"], "-li yaprog‘i borligini anglatadi.", 84, "Daraxt emas, yaproqli"),
    ],
)

practice(
    "Ijodkorlik soati: shakllar va suvni tejash",
    ("Shaklni belgi bilan ayting", "Atrofingizdagi buyumni tanlang va shaklini sifat bilan ifodalang: yumaloq likopcha, to‘rtburchak daftar.", 85, "Jadvalda berilgan geometrik shakllarga ega narsalarni toping"),
    ("Suv haqidagi loyiha", "Uy yoki maktabda suvni tejash uchun ikki ish yozing. Yomg‘irda yordamga muhtoj odamga qanday yordam bera olishingizni bitta gap bilan izohlang.", 86, SUVDAN),
    ("Taklifni aniq yozish", "Suv bekorga oqib ketmasligi uchun nima qilasiz?",
     ["Vaziyatni tasvirlang: jo‘mrak ochiq qolgan.", "Qiladigan ishingizni aniq ayting."],
     "Ochilib qolgan jo‘mrakni yopaman. U buzilgan bo‘lsa, kattalarga xabar beraman.", 86, SUVDAN),
    [
        ("Likopcha shaklini qaysi sifat bilan ta’riflash mumkin?", ["yumaloq", "achchiq", "nordon"], "Yumaloq shaklni bildiradi.", 85, "Jadvalda berilgan geometrik shakllarga ega narsalarni toping"),
        ("Qaysi birikmada shakl bildirilgan?", ["to‘rtburchak daftar", "yashil daftar", "yangi daftar"], "To‘rtburchak daftarning shakli.", 85, "shu shakllarga o‘xshash bo‘ladi"),
        ("Uyda suvni tejashga qaysi ish yordam beradi?", ["tish yuvayotganda jo‘mrakni yopish", "jo‘mrakni ochiq qoldirish", "ichimlik suvini yerga to‘kish"], "Jo‘mrakni yopish keraksiz oqimni kamaytiradi.", 86, SUVDAN),
        ("Nega suvni «obihayot» deb ataymiz?", ["tirik mavjudotlar suvga muhtoj", "suv faqat o‘yinda ishlatiladi", "suv faqat yomg‘irda uchraydi"], "Suv hayot uchun zarur.", 86, "Suvni nima uchun obihayot deymiz"),
        ("Onaxon yomg‘ir ostida turganda qaysi gap odobli yordam taklifi?", ["Yaqindagi ayvonga birga o‘tamizmi?", "Bu yerda turavering.", "Yomg‘irni men to‘xtataman."], "Yordam taklifi muloyim va vaziyatga mos.", 85, "Shunday vaziyatda siz nima qilasiz"),
    ],
)

practice(
    "Qarama-qarshi ma’noli sifatlar: birikma va maqol",
    ("Bir belgining ikki tomoni", "Qarama-qarshi sifatlar bir xil xususiyatning zid tomonlarini ifodalaydi: katta — kichik, yumshoq — qattiq.", 88, QARAMA_QARSHI),
    ("Bir ot bilan sinab ko‘ring", "Bir ot tanlang va unga zid ma’noli sifatlarni alohida bog‘lang. Masalan, odobli bola, odobsiz bola.", 91, "Ularni so‘z birikmasi shaklida yozing"),
    ("Maqoldagi zid sifatlar", "«Yaxshi bola nom keltirar, yomon bola g‘am keltirar» maqolidagi zid sifatlarni toping.",
     ["Har ikki sifat bola so‘ziga bog‘langan.", "Yaxshi va yomon bitta belgining ikki tomonini ifodalaydi."],
     "yaxshi bola — yomon bola", 90, "Yaxshi bola nom keltirar, Yomon bola"),
    [
        ("«Katta»ning qarama-qarshi ma’nolisi qaysi?", ["kichik", "ulkan", "baland"], "Kichik hajmning qarama-qarshi tomonini bildiradi.", 88, QARAMA_QARSHI),
        ("«Yumshoq yung»ga zid belgi qaysi?", ["qattiq", "mayin", "oq"], "Yumshoq va qattiq zid sifatlar.", 88, "Quyon yungi yumshoq, Toshbaqaning toshi qattiq"),
        ("Qaysi juftlikda sifatlar zid, ot esa bir xil?", ["baland daraxt — past daraxt", "baland daraxt — uzun yo‘l", "baland daraxt — ko‘k daraxt"], "Baland va past daraxtning balandligini qarama-qarshi tarzda bildiradi.", 91, "Ularni so‘z birikmasi shaklida yozing"),
        ("Maqolda «yaxshi»ga zid qaysi sifat ishlatilgan?", ["yomon", "nom", "g‘am"], "Yaxshi va yomon sifatlari bir-biriga zid.", 90, "Yaxshi bola nom keltirar, Yomon bola"),
        ("«Suvli»ga qaysi yasama sifat qarama-qarshi?", ["suvsiz", "suvdan", "suvga"], "-siz suv yo‘qligini bildirgan sifatni yasaydi.", 91, "Suvsiz hayot bo‘lmas"),
    ],
)

practice(
    "Sifatlarning imlosi: chiziqcha, qo‘shib va ajratib yozish",
    ("Uch xil yozilish", "Ayrim kuchaytirma sifatlar chiziqcha bilan yoziladi: qip-qizil. Oppoq qo‘shib, to‘q qizil kabi birikma ajratib yoziladi.", 94, "Sifatlar uch xil yoziladi"),
    ("Ma’noni solishtiring", "Oq oddiy rangni, oppoq belgining kuchliligini bildiradi. Och pushti pushti rangning och tusini bildiradi.", 94, "Oq ko‘ylak - oppoq ko‘ylak"),
    ("Rangni to‘g‘ri yozing", "Qizil rangni kuchaytiruvchi «qip» bilan ifodalang.",
     ["Rangning asosiy so‘zi qizil.", "Kuchaytiruvchi qip qismi qizildan chiziqcha bilan ajratiladi."],
     "qip-qizil lola", 94, "Qizil lola - qip-qizil lola"),
    [
        ("Qaysi sifat to‘g‘ri qo‘shib yozilgan?", ["oppoq", "op-oq", "op oq"], "Oppoq qo‘shib yoziladi.", 94, "Qo‘shib yoziladi: oppoq"),
        ("Qaysi sifat chiziqcha bilan yoziladi?", ["kap-katta", "kapkatta", "kap katta"], "Kap-katta chiziqcha bilan yoziladi.", 94, "to‘ppa-to‘g‘ri, kap-katta"),
        ("Rangning to‘q tusini qanday yozamiz?", ["to‘q yashil", "to‘qyashil", "to‘q-yashil"], "To‘q yashil ajratib yoziladi.", 94, "Ajratib yoziladi: to‘q qizil, tim qora, to‘q yashil"),
        ("Qaysi variant tiniqlikni kuchaytirib, to‘g‘ri yozilgan?", ["tip-tiniq buloq", "tiptiniq buloq", "tip tiniq buloq"], "Tip-tiniq chiziqcha bilan yoziladi.", 94, "Tiniq buloq - tip-tiniq buloq"),
        ("«Pushti ko‘ylak» va «och pushti ko‘ylak»ning farqi nimada?", ["ikkinchisida rangning och tusi aniq ko‘rsatilgan", "ikkinchisida ko‘ylakning kattaligi aytilgan", "ikkalasida boshqa-boshqa kiyim nomi ishlatilgan"], "Och sifatning rang tusini aniqlashtiradi.", 94, "Pushti ko‘ylak - och pushti ko‘ylak"),
    ],
)

sys.exit(finish())
