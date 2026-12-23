"""Ona tili 5-sinf, 2-qism, 1-bob: Milliy qadriyatlar (PDF 4–34)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 1, "Milliy qadriyatlar", "grade5/g5p2-ch01-qadriyatlar.json", first=1)

D = "ona-tili-5-p2/"
vaziyatlar = pic(D + "p005-vaziyatlar.webp", 5, "1")
odob = pic(D + "p006-odob-sozlari.webp", 6, "30,410,385,500", raw=True)
gap_turlari = pic(D + "p010-gap-turlari.webp", 10, "22,295,382,436", raw=True)
kun = pic(D + "p010-shakldosh-kun.webp", 10, "22,485,382,555", raw=True)
quyma = pic(D + "p011-shakldosh.webp", 11, "50,110,388,183", raw=True)
lar = pic(D + "p014-lar-manolari.webp", 14, "20,160,380,296", raw=True)
aziz = pic(D + "p014-taqqoslang.webp", 14, "78,350,310,380", raw=True)
qoshimchalar = pic(D + "p015-qoshimchalar.webp", 15, "40,100,390,190", raw=True)
erkalash = pic(D + "p015-erkalash.webp", 15, "30,255,390,308", raw=True)
elon_xos = pic(D + "p019-elon-xususiyatlari.webp", 19, "33,95,388,205", raw=True)
elon_xato = pic(D + "p019-elon-xatolar.webp", 19, "33,248,388,358", raw=True)
f_harf = pic(D + "p020-f-v-p.webp", 20, "15,215,385,258", raw=True)
f_imlo = pic(D + "p020-imlo-juftlar.webp", 20, "50,312,358,422", raw=True)
ga_im = pic(D + "p020-ga-im.webp", 20, "15,475,365,548", raw=True)
narsalar = pic(D + "p021-narsalar.webp", 21, "95,278,345,548", raw=True)
ustunlar = pic(D + "p022-ikki-ustun.webp", 22, "40,92,390,172", raw=True)
j_sozlar = pic(D + "p023-j-tovushi.webp", 23, "46,98,402,148", raw=True)
jalb = pic(D + "p023-jalb-qiluvchi.webp", 23, "1")
elon_tuzilish = pic(D + "p024-elon-tuzilishi.webp", 24, "1")
dialog = pic(D + "p026-vaziyatlar.webp", 26, "1")
tinish = pic(D + "p028-tinish-belgilari.webp", 28, "30,100,390,190", raw=True)
darak_soroq = pic(D + "p028-darak-soroq.webp", 28, "30,248,390,365", raw=True)
rasmiy = pic(D + "p031-rasmiy-uslub.webp", 31, "50,285,396,345", raw=True)
tarjimayi = pic(D + "p031-tarjimayi-hol.webp", 31, "42,376,398,555", raw=True)
ayron = pic(D + "p033-ayron.webp", 33, "1")
manbalar = pic(D + "p033-manbalar.webp", 33, "40,300,400,430", raw=True)
ch_j = pic(D + "p033-ch-j.webp", 33, "40,483,400,555", raw=True)
ga_sxema = pic(D + "p034-ga-qoshimchasi.webp", 34, "1")

# 1 ─ Ko‘plik qo‘shimchasi -lar
lesson(
    "-lar qo‘shimchasi va uning ma’nolari",
    figures=[lar, aziz, gap_turlari, kun, quyma],
    cards=[
        rule("-lar qo‘shimchasi",
             "**-lar** qo‘shimchasi asosan **ko‘plik** ma’nosini, ba’zan **hurmat**, **kuchaytirish** va boshqa "
             "ma’nolarni ifodalaydi. Masalan: E’lonlar yozildi (ko‘plik). Dadamlarni sog‘indim (hurmat). "
             "Boshlarim og‘rib ketdi (kuchaytirish).",
             13, "-lar qo‘shimchasi asosan ko‘plik ma‘nosini, ba‘zan hurmat, kuchaytirish va boshqa"),
        card("-lar yana nimalarni bildiradi?",
             "bolalar, olmalar — ko‘plik; oyimlar — hurmat; zavqlarim, boshlarim — kuchaytirish; yog‘lar — turli "
             "navdagi; Anvarlar kelishdi — Anvar va uning oila a’zolari; fevrallarda — taxmin-gumon.",
             14, "yog‘lar (turli navdagi) oyimlar (hurmat)", figs=["p014-lar-manolari", "p014-taqqoslang"]),
        card("«Hayitlik» hikoyasi",
             "Hayit kuni qo‘shni qiz Komila yangi ko‘ylagi yo‘qligidan barmog‘iga qizil ip bog‘lab olgan edi. "
             "Hikoya qahramonining dadasi Komilaga ko‘ylakcha olib keldi. Hikoya qo‘ni-qo‘shnichilikning go‘zal "
             "shakli haqida.",
             8, "tengdoshim Komila kichkina barmog‘iga qizil ip bog‘lab olgandi", fig="p010-gap-turlari"),
        card("Matndagi so‘zlar",
             "**hayitlik** — Hayit bayrami munosabati bilan beriladigan sovg‘a; **ohorli** — tutilmagan, yangi, "
             "kiyilmagan; **juvon** — turmush qurgan yosh ayol; **ko‘zko‘zlamoq** — maqtanmoq, namoyish etmoq.",
             9, "Hayit bayrami munosabati bilan beriladigan sovg‘a"),
        card("Shakldosh so‘zlar",
             "Shakldosh so‘zlar bir xil yoziladi, ammo ma’nosi boshqa: **quyma** — quyib tayyorlangan; **quyma** — "
             "«quyma!» buyrug‘i. **kun** — quyosh; **kun** — sutkaning yorug‘ qismi.",
             11, "Quyma - quyish yo‘li bilan tayyorlangan, quyilgan", figs=["p011-shakldosh", "p010-shakldosh-kun"]),
    ],
    examples=[
        ex("Ma’noni aniqlaymiz",
           "«Dadamlarni sog‘indim» gapida -lar qanday ma’no beradi?",
           ["Dada bitta — demak, ko‘plik emas.", "-lar otaga hurmatni bildiradi."],
           "hurmat", 13, "Dadamlarni sog‘indim (hurmat)"),
    ],
    qs=[
        ch("-lar qo‘shimchasi asosan qanday ma’noni ifodalaydi?",
           ["ko‘plik", "kichraytirish", "erkalash", "inkor"],
           ["-lar asosan ko‘plik ma’nosini ifodalaydi."],
           13, "-lar qo‘shimchasi asosan ko‘plik ma‘nosini"),
        ch("«Dadamlarni sog‘indim.» gapida -lar qanday ma’noda?",
           ["hurmat", "ko‘plik", "kuchaytirish", "taxmin-gumon"],
           ["Dadamlar — hurmat ma’nosi."],
           13, "Dadamlarni sog‘indim (hurmat)"),
        ch("«Boshlarim og‘rib ketdi.» gapida -lar qanday ma’noda?",
           ["kuchaytirish", "ko‘plik", "hurmat", "turli navdagi"],
           ["Bosh bitta, -lar og‘riq kuchini bildiradi: kuchaytirish."],
           13, "Boshlarim og‘rib ketdi (kuchaytirish)"),
        ch("«E’lonlar yozildi.» gapida -lar qanday ma’noda?",
           ["ko‘plik", "hurmat", "kuchaytirish", "taxmin-gumon"],
           ["Bir nechta e’lon — ko‘plik."],
           13, "E‘lonlar yozildi (ko‘plik)"),
        ch("«yog‘lar» so‘zida -lar qanday ma’noni beradi?",
           ["turli navdagi", "hurmat", "kuchaytirish", "erkalash"],
           ["yog‘lar — turli navdagi yog‘."],
           14, "yog‘lar (turli navdagi)", fig="p014-lar-manolari"),
        ch("«Anvarlar kelishdi.» gapi nimani bildiradi?",
           ["Anvar va uning oila a’zolari keldi", "bir nechta Anvar ismli bola keldi", "Anvar juda tez keldi",
            "Anvar kelmadi"],
           ["Anvarlar — Anvar va uning oila a’zolari."],
           14, "Anvarlar kelishdi"),
        ch("«hayitlik» so‘zining ma’nosi qaysi?",
           ["Hayit bayrami munosabati bilan beriladigan sovg‘a", "turmush qurgan yosh ayol",
            "tutilmagan, yangi, kiyilmagan", "shu paytda, shu vaqtda"],
           ["hayitlik — Hayit bayrami munosabati bilan beriladigan sovg‘a."],
           9, "Hayit bayrami munosabati bilan beriladigan sovg‘a"),
        ch("«ohorli libos» birikmasidagi «ohorli» so‘zi nimani bildiradi?",
           ["tutilmagan, yangi, kiyilmagan", "eski, yamalgan", "g‘amgin, tushkun", "hojat, ehtiyoj"],
           ["ohorli — tutilmagan, yangi, kiyilmagan."],
           9, "tutilmagan, yangi, kiyilmagan"),
        ch("Komila nega barmog‘iga qizil ip bog‘lab olgan edi?",
           ["Onasi ko‘ylak olib berolmagani uchun, yangi ko‘ylak kiygandek bo‘lsin deb",
            "Barmog‘i jarohatlangani uchun", "O‘yinda shunday shart bo‘lgani uchun", "Ip unga sovg‘a qilingani uchun"],
           ["Onasi: «Ko‘ylak olib berolmadim, hech bo‘lmasa, barmog‘ingga yangi ip boylab olgin», — degan."],
           8, "hech bo‘lmasa, barmog‘ingga yangi ip boylab olgin"),
        ch("«Kattalar hayitlik berib quvontiradigan kunni zoriqib kutardik.» «Zoriqib kutmoq» nimani bildiradi?",
           ["sabrsizlik bilan kutmoq, intizor bo‘lmoq", "diqqat bilan qaramoq", "biror narsaga muhtoj bo‘lmoq",
            "maqsadni mo‘ljallamoq"],
           ["zoriqib kutmoq — sabrsizlik bilan kutmoq, intizor bo‘lmoq."],
           11, "Sabrsizlik bilan kutmoq, intizor bo‘lmoq"),
    ],
)

# 2 ─ Kichraytirish va erkalash
lesson(
    "Kichraytirish va erkalash qo‘shimchalari",
    figures=[qoshimchalar, erkalash, vaziyatlar, odob],
    cards=[
        rule("Kichraytirish",
             "**Kichraytirish** ma’nosi **-cha, -choq, -loq** kabi qo‘shimchalar orqali ifodalanadi. "
             "Masalan: uy — uycha, toy — toychoq, qiz — qizaloq.",
             14, "Kichraytirish ma‘nosi -cha, -choq, -loq kabi qo‘shimchalar orqali ifodalanadi"),
        rule("Erkalash",
             "**Erkalash (iliqlik)** ma’nosi **-gina (-kina, -qina), -jon, -xon, -oy, -bek** kabi qo‘shimchalar orqali "
             "ifodalanadi. Masalan: bola — bolaginam, Bobur — Boburjon, Go‘zal — Go‘zalxon.",
             14, "Erkalash (iliqlik) ma‘nosi esa -gina (-kina, -qina), -jon, -xon, -oy, -bek kabi"),
        card("Alla",
             "Ona allada bolasini erkalaydi: Ko‘rar ko‘zim, Shirin jonim, Do‘mboqqinam, Jigarimning porasi, "
             "Ko‘zginamning qorasi. «Do‘mboqqinam» so‘zida -qina erkalash qo‘shimchasi bor.",
             7, "Do‘mboqqinam, alla-yo"),
        card("Odob so‘zlari",
             "Hashar, bemor holidan xabar olish, qo‘shniga taom ulashishda odob so‘zlari ishlatiladi. "
             "«Baxtli bo‘ling!» o‘rnida: «Toleyingiz baland bo‘lsin! Iqbolingiz ziyoda bo‘lsin!»",
             6, "Baxtli bo‘ling! - Toleyingiz baland bo‘lsin! Iqbolingiz ziyoda bo‘lsin!",
             figs=["p005-vaziyatlar", "p006-odob-sozlari"]),
        card("Mashq qilamiz",
             "uka, Mohira, qo‘zi, Rahim, Kumush… so‘zlariga -jon, -xon, -chak, -boy, -bibi, -ginam, -oy, -cha, -niso, "
             "-kay, -bek, -choq qo‘shimchalaridan mosini qo‘shing. Jadvaldagi so‘zlarning ma’nosini aniqlang.",
             15, "So‘zlarga berilgan qo‘shimchalardan mosini qo‘shib yozing",
             figs=["p015-qoshimchalar", "p015-erkalash"]),
    ],
    examples=[
        ex("Kichraytiramiz",
           "«qiz» so‘ziga kichraytirish qo‘shimchasini qo‘shing.",
           ["Kichraytirish qo‘shimchalari: -cha, -choq, -loq.", "Kitobdagi misol: qiz — qizaloq."],
           "qizaloq", 14, "toy - toychoq, qiz- qizaloq"),
    ],
    qs=[
        ch("Kichraytirish ma’nosi qaysi qo‘shimchalar orqali ifodalanadi?",
           ["-cha, -choq, -loq", "-jon, -xon, -oy", "-lar, -ning, -ga", "-mi, -chi, -a"],
           ["Kichraytirish: -cha, -choq, -loq."],
           14, "Kichraytirish ma‘nosi -cha, -choq, -loq"),
        ch("Erkalash ma’nosi qaysi qo‘shimchalar orqali ifodalanadi?",
           ["-gina, -jon, -xon, -oy, -bek", "-cha, -choq, -loq", "-dan, -da, -ni", "-sa, -mi, -chi"],
           ["Erkalash: -gina (-kina, -qina), -jon, -xon, -oy, -bek."],
           14, "-gina (-kina, -qina), -jon, -xon, -oy, -bek"),
        ch("«uycha» so‘zida qanday ma’no ifodalangan?",
           ["kichraytirish", "erkalash", "hurmat", "ko‘plik"],
           ["uy — uycha: -cha kichraytirish qo‘shimchasi."],
           14, "Masalan: uy- uycha"),
        ch("«Boburjon» so‘zida qanday ma’no ifodalangan?",
           ["erkalash", "kichraytirish", "ko‘plik", "kuchaytirish"],
           ["-jon — erkalash (iliqlik) qo‘shimchasi."],
           14, "Bobur- Boburjon"),
        ch("«toy» so‘ziga kichraytirish qo‘shimchasi qo‘shilsa qaysi so‘z hosil bo‘ladi?",
           ["toychoq", "toyjon", "toylar", "toyxon"],
           ["toy — toychoq (-choq)."],
           14, "uy- uycha, toy - toychoq"),
        ch("«Go‘zal» ismiga erkalash qo‘shimchasi qo‘shilgan shakl qaysi?",
           ["Go‘zalxon", "Go‘zalcha", "Go‘zallar", "Go‘zalloq"],
           ["Go‘zal — Go‘zalxon (-xon erkalash)."],
           14, "Go‘zal- Go‘zalxon"),
        ch("Allada «Do‘mboqqinam» so‘zida qaysi qo‘shimcha erkalash ma’nosini beradi?",
           ["-qina", "-loq", "-cha", "-lar"],
           ["-gina (-kina, -qina) — erkalash qo‘shimchasi: do‘mboq + qina + m."],
           7, "Do‘mboqqinam, alla-yo"),
        ch("«Baxtli bo‘ling!» jumlasi o‘rnida qaysi jumlani qo‘llash mumkin?",
           ["Toleyingiz baland bo‘lsin!", "Hormang!", "Tuzukmisiz?", "Rahmat!"],
           ["Baxtli bo‘ling! — Toleyingiz baland bo‘lsin!"],
           6, "Baxtli bo‘ling! - Toleyingiz baland bo‘lsin", fig="p006-odob-sozlari"),
        ch("«Rahmat!» so‘zi o‘rnida qaysi so‘zni qo‘llash mumkin?",
           ["Tashakkur!", "Hormang!", "Tuzukmisiz?", "Salomatmisiz?"],
           ["Rahmat! — Tashakkur! Minnatdorman!"],
           6, "Minnatdorman! Tashakkur! Barakalla!", fig="p006-odob-sozlari"),
        ch("«Yaxshimisiz?» o‘rnida qaysi so‘zni qo‘llash mumkin?",
           ["Tuzukmisiz?", "Tashakkur!", "Barakalla!", "Omon bo‘ling!"],
           ["Yaxshimisiz? — Tuzukmisiz? Salomatmisiz?"],
           6, "Iqbolingiz ziyoda bo‘lsin! Tuzukmisiz?", fig="p006-odob-sozlari"),
    ],
)

# 3 ─ E’lon
lesson(
    "E’lon",
    figures=[elon_tuzilish, elon_xos, jalb, elon_xato],
    cards=[
        rule("E’lon va uning qismlari",
             "**E’lonlar** kishilarni biror tadbir, ish taklifi va boshqalar haqida **xabardor qilish** uchun yoziladi. "
             "E’lon zaruriy qismlardan iborat: 1) e’lon **sarlavhasi**; 2) e’lon **matni** (maqsadi, o‘tkazilish vaqti, "
             "joyi); 3) **e’lon beruvchi**.",
             18, "E‘lonlar kishilarni biror tadbir, ish taklifi va boshqalar haqida xabardor qilish uchun yoziladi",
             fig="p024-elon-tuzilishi"),
        card("Uch e’lon",
             "1-e’lon: 17-dekabrda ochiladigan futbol guruhi, Farg‘ona shahri. 2-e’lon: Bo‘stonliq tumanidagi oromgohda "
             "yozgi dam olish mavsumi. 3-e’lon: «Gulxan» jurnali tanlovi, g‘oliblar yil so‘ngida aniqlanadi.",
             16, "17-dekabrda ochilishi kutilayotgan yangi guruhimizga taklif etamiz"),
        card("E’tiborni tortamiz",
             "E’londa «Diqqat, diqqat!», «Shoshiling!» kabi jalb qiluvchi so‘zlar, bog‘lanish uchun raqam, muhim "
             "ma’lumotni ajratib ko‘rsatish va chiroyli dizayn ishlatiladi.",
             19, "Quyidagi xususiyatlar qaysi e‘lonlarga tegishli ekanini aniqlang",
             figs=["p019-elon-xususiyatlari", "p023-jalb-qiluvchi"]),
        card("E’londa imlo",
             "E’lonlarda ko‘p uchraydigan xatolar: tanlov o‘tqaziladi → o‘tkaziladi; murojat → murojaat; batavsil → "
             "batafsil; na’muna → namuna; xurmatli → hurmatli; mudati → muddati; taqtirlash → taqdirlash.",
             19, "Jumlalardagi xatolarni to‘g‘rilab, daftaringizga yozing", fig="p019-elon-xatolar"),
    ],
    examples=[
        ex("E’lon qismlari",
           "«Diqqat, tanlov!» e’lonining qaysi qismi «Gulxan» jurnali ekanini aytadi?",
           ["Sarlavha — «Diqqat, tanlov!».", "Matnda tanlov shartlari.", "Tanlovni e’lon qilgan — e’lon beruvchi."],
           "e’lon beruvchi", 17, "Gulxan” jurnali ajoyib imkoniyat yaratdi"),
    ],
    qs=[
        ch("E’lonlar nima maqsadda yoziladi?",
           ["kishilarni biror tadbir yoki taklif haqida xabardor qilish uchun", "she’r yodlash uchun",
            "kundalik yozish uchun", "faqat tabriklash uchun"],
           ["E’lonlar kishilarni xabardor qilish uchun yoziladi."],
           18, "haqida xabardor qilish uchun yoziladi"),
        ch("E’lonning zaruriy qismlari qaysilar?",
           ["sarlavha, matn, e’lon beruvchi", "kirish, xulosa, epigraf", "savol, javob, misol", "muallif, sana, imzo"],
           ["E’lon: sarlavha, e’lon matni va e’lon beruvchi."],
           18, "E‘lon quyidagi zaruriy qismlardan iborat bo‘ladi"),
        ch("1-e’londagi futbol guruhi qachon ochiladi?",
           ["17-dekabrda", "1-iyunda", "18-martda", "noyabrda"],
           ["«17-dekabrda ochilishi kutilayotgan yangi guruhimiz…»"],
           16, "17-dekabrda ochilishi kutilayotgan yangi guruhimizga"),
        ch("2-e’londagi oromgoh qayerda joylashgan?",
           ["Toshkent viloyati Bo‘stonliq tumanida", "Farg‘ona shahrida", "Samarqand shahrida", "Rishton tumanida"],
           ["Oromgoh Toshkent viloyati Bo‘stonliq tumanida."],
           16, "Toshkent viloyati Bo‘stonliq tumanida joylashgan fayzli oromgohda"),
        ch("3-e’londagi tanlov g‘oliblari qachon aniqlanadi?",
           ["yil so‘ngida", "17-dekabrda", "yozgi mavsumda", "har oyda"],
           ["«G‘oliblar yil so‘ngida aniqlanadi.»"],
           17, "G‘oliblar yil so‘ngida aniqlanadi"),
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["murojaat qiling", "murojat qiling", "murojaad qiling"],
           ["To‘g‘ri: murojaat (ikki a)."],
           19, "murojat qiling batavsil", fig="p019-elon-xatolar"),
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["batafsil ma’lumot", "batavsil ma’lumot", "bataffsil ma’lumot"],
           ["To‘g‘ri: batafsil."],
           19, "batavsil ma‘lumotlar bilan tanishing", fig="p019-elon-xatolar"),
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["hurmatli tengdoshlar", "xurmatli tengdoshlar", "hurmatlli tengdoshlar"],
           ["To‘g‘ri: hurmatli (h bilan)."],
           19, "xurmatli tengdoshlar", fig="p019-elon-xatolar"),
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["g‘oliblarni taqdirlash", "g‘oliblarni taqtirlash", "g‘oliblarni taqdirlsh"],
           ["To‘g‘ri: taqdirlash."],
           19, "g‘oliblarni taqtirlash", fig="p019-elon-xatolar"),
        ch("E’londa kishi e’tiborini tortish uchun qaysi jumla mos?",
           ["Diqqat, diqqat!", "Tanlov o‘tqaziladi.", "Rahmat.", "Xayr, ko‘rishguncha."],
           ["«Diqqat, diqqat!» kabi so‘zlar e’tiborni tortadi."],
           19, "kabi kishi e‘tiborini tortuvchi so‘zlarni qo‘shish", fig="p023-jalb-qiluvchi"),
    ],
)

# 4 ─ F, V va J
lesson(
    "F, V va J undoshlarining imlosi",
    figures=[f_harf, f_imlo, j_sozlar, ch_j],
    cards=[
        rule("F undoshi",
             "**F** undoshi Sharofat, faner kabi so‘zlarda ba’zan **p** tarzida talaffuz qilinsa ham, **f** yoziladi. "
             "Afzal, afg‘on kabi so‘zlarda f undoshi ba’zan **v** tarzida talaffuz qilinsa ham, **f** yoziladi.",
             20, "Sharofat, faner kabi so‘zlarda ba‘zan p tarzida talaffuz qilinsa ham, f yoziladi"),
        rule("V undoshi",
             "**V** undoshi avtomat, avtomobil kabi so‘zlarda **f** tarzida talaffuz qilinsa ham, **v** yoziladi.",
             20, "avtomat, avtomobil kabi so‘zlarda f tarzida talaffuz qilinsa ham, v yoziladi"),
        card("To‘g‘ri yozilishini tanlaymiz",
             "shafqat, tafovut, fotografiya, farmon, avtobus, avtoturargoh, detektiv, fokus, isrofgarchilik, faylasuf — "
             "imlo qoidalariga ko‘ra to‘g‘ri shakllar.",
             20, "Imlo qoidalariga ko‘ra to‘g‘ri yozilgan so‘zlarni aniqlang",
             figs=["p020-f-v-p", "p020-imlo-juftlar"]),
        card("J tovushi",
             "ajdar, javob, juda, jahon, vijdon so‘zlarida va garaj, tiraj, jurnal so‘zlarida j tovushi turlicha "
             "talaffuz qilinadi, lekin hammasida j yoziladi. So‘z oxiridagi j ba’zan ch kabi eshitiladi: mavj, muhtoj, "
             "kamxarj — j yoziladi.",
             23, "ajdar javob garaj juda tiraj", figs=["p023-j-tovushi", "p033-ch-j"]),
    ],
    examples=[
        ex("Talaffuz va imlo",
           "[aptobus] deb talaffuz qilinadigan so‘z qanday yoziladi?",
           ["Bu so‘zda v undoshi f (p) kabi eshitiladi.", "Qoidaga ko‘ra v yoziladi."],
           "avtobus", 20, "kabi so‘zlarda f tarzida talaffuz qilinsa ham, v yoziladi"),
    ],
    qs=[
        ch("«Sharofat» so‘zidagi f ba’zan qanday talaffuz qilinadi?",
           ["p tarzida", "v tarzida", "b tarzida", "umuman aytilmaydi"],
           ["Sharofat, faner so‘zlarida f ba’zan p tarzida aytiladi, ammo f yoziladi."],
           20, "Sharofat, faner kabi so‘zlarda ba‘zan p tarzida"),
        ch("«Afzal» so‘zidagi f ba’zan qanday talaffuz qilinadi?",
           ["v tarzida", "p tarzida", "b tarzida", "umuman aytilmaydi"],
           ["Afzal, afg‘on so‘zlarida f ba’zan v tarzida aytiladi, ammo f yoziladi."],
           20, "Afzal, afg‘on kabi so‘zlarda f undoshi ba‘zan v tarzida"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["shafqat", "shavqat", "shapqat"],
           ["f yoziladi: shafqat."],
           20, "Imlo qoidalariga ko‘ra to‘g‘ri yozilgan so‘zlarni aniqlang", fig="p020-imlo-juftlar"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["avtobus", "aftobus", "afttobus"],
           ["f kabi eshitilsa ham v yoziladi: avtobus."],
           20, "avtomat, avtomobil kabi so‘zlarda f tarzida", fig="p020-imlo-juftlar"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["faylasuf", "faylasup", "faylasuv"],
           ["To‘g‘ri: faylasuf."],
           20, "Imlo qoidalariga ko‘ra to‘g‘ri yozilgan so‘zlarni aniqlang", fig="p020-imlo-juftlar"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["tafovut", "tavofut", "tafofut"],
           ["To‘g‘ri: tafovut."],
           20, "Imlo qoidalariga ko‘ra to‘g‘ri yozilgan so‘zlarni aniqlang", fig="p020-imlo-juftlar"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["isrofgarchilik", "isropgarchilik", "isrovgarchilik"],
           ["To‘g‘ri: isrofgarchilik."],
           20, "Imlo qoidalariga ko‘ra to‘g‘ri yozilgan so‘zlarni aniqlang", fig="p020-imlo-juftlar"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["avtoturargoh", "aftoturargoh", "avtoturarg‘oh"],
           ["v yoziladi: avtoturargoh."],
           20, "Imlo qoidalariga ko‘ra to‘g‘ri yozilgan so‘zlarni aniqlang", fig="p020-imlo-juftlar"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["mavj", "mavch", "mafj"],
           ["To‘g‘ri: mavj."],
           33, "To‘g‘ri yozilgan so‘zlarni daftaringizga ko‘chiring", fig="p033-ch-j"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["muhtoj", "muhtoch", "muxtoj"],
           ["To‘g‘ri: muhtoj."],
           33, "To‘g‘ri yozilgan so‘zlarni daftaringizga ko‘chiring", fig="p033-ch-j"),
    ],
)

# 5 ─ Q va G‘
lesson(
    "Q va G‘ undoshlari bilan tugagan so‘zlar imlosi",
    figures=[narsalar, ustunlar, ga_im, ga_sxema],
    cards=[
        rule("q + -ga = -qa",
             "**Q** undoshi bilan tugagan so‘zlarga **-ga** qo‘shimchasi qo‘shilsa, bu qo‘shimcha **-qa** tarzida "
             "aytiladi va shunday yoziladi. Masalan: quduqqa, toshloqqa.",
             21, "tugagan so‘zlarga -ga qo‘shimchasi qo‘shilsa, bu qo‘shimcha -qa tarzida aytiladi"),
        rule("Egalik qo‘shimchasi qo‘shilsa",
             "Bunday so‘zlarga **-im, -ing, -i, -imiz, -ingiz** (egalik qo‘shimchalari) qo‘shilsa, so‘z oxiridagi "
             "**q** undoshi aksariyat hollarda **g‘** ga aylanadi va shunday yoziladi. Masalan: bulog‘i, qishlog‘i.",
             21, "so‘z oxiridagi q undoshi aksariyat hollarda g‘ ga aylanadi"),
        rule("g‘ bilan tugagan so‘zlar",
             "**G‘** undoshi bilan tugagan so‘zlarga **-ga** qo‘shilsa, asos va qo‘shimcha qanday aytilishidan qat’i "
             "nazar, **o‘zgarmaydi**. Masalan: tog‘ga, Yakkabog‘ga.",
             21, "Masalan: tog‘ga, Yakkabog‘ga"),
        card("Mashq qilamiz",
             "qarmoq — qarmog‘im, qarmoqqa. Rasmlardagi narsalarni nomlang va qo‘shimchalarni qo‘shing. bayroq + im — "
             "bayrog‘im (so‘z asosida o‘zgarish), borliq + ga — borliqqa (qo‘shimchada o‘zgarish).",
             22, "bayrog‘im, borliqqa, sovuqqa, tarmoqqa",
             figs=["p021-narsalar", "p022-ikki-ustun", "p020-ga-im", "p034-ga-qoshimchasi"]),
    ],
    examples=[
        ex("g‘ bilan tugagan so‘z",
           "«Yakkabog‘» so‘ziga -ga qo‘shimchasini qo‘shing.",
           ["So‘z g‘ bilan tugagan.", "Asos ham, qo‘shimcha ham o‘zgarmaydi."],
           "Yakkabog‘ga", 21, "Masalan: tog‘ga, Yakkabog‘ga"),
    ],
    qs=[
        ch("quduq + ga = ?",
           ["quduqqa", "quduqga", "qudug‘ga", "quduqa"],
           ["q bilan tugagan so‘zga -ga qo‘shilsa, -qa yoziladi: quduqqa."],
           21, "Masalan: quduqqa, toshloqqa"),
        ch("buloq + i = ?",
           ["bulog‘i", "buloqi", "bulogi", "buloqqi"],
           ["Egalik qo‘shimchasi qo‘shilganda q → g‘: bulog‘i."],
           21, "Masalan: bulog‘i, qishlog‘i"),
        ch("tog‘ + ga = ?",
           ["tog‘ga", "toqqa", "tog‘qa", "toqga"],
           ["g‘ bilan tugagan so‘zga -ga qo‘shilsa, hech narsa o‘zgarmaydi: tog‘ga."],
           21, "Masalan: tog‘ga, Yakkabog‘ga"),
        ch("qishloq + i = ?",
           ["qishlog‘i", "qishloqi", "qishlogi", "qishloqqi"],
           ["q → g‘: qishlog‘i."],
           21, "Masalan: bulog‘i, qishlog‘i"),
        ch("qarmoq + im = ?",
           ["qarmog‘im", "qarmoqim", "qarmoqqim", "qarmogim"],
           ["Namunadagi kabi: qarmoq — qarmog‘im."],
           21, "Rasmlarga qarab q va g‘ undoshi biLan tugaydigan narsa nomlarini", fig="p021-narsalar"),
        ch("Qaysi so‘zda o‘zgarish qo‘shimchada bo‘lgan?",
           ["borliqqa", "bayrog‘im", "barmog‘ing", "tuprog‘i"],
           ["borliq + ga — borliqqa: qo‘shimcha -qa bo‘ldi. Qolganlarida asos o‘zgargan (q → g‘)."],
           22, "bayrog‘im, borliqqa, sovuqqa", fig="p022-ikki-ustun"),
        txt("«sovuq» so‘ziga -ga qo‘shimchasini qo‘shib yozing.",
            "sovuqqa",
            ["q bilan tugagan so‘zga -ga qo‘shilsa, -qa yoziladi: sovuqqa."],
            22, "borliqqa, sovuqqa, tarmoqqa"),
        txt("«Bo‘stonliq» so‘ziga -ga qo‘shimchasini qo‘shib yozing.",
            "Bo‘stonliqqa",
            ["q bilan tugagan so‘zga -qa qo‘shiladi: Bo‘stonliqqa."],
            20, "2-e‘londan olingan so‘zlarga berilgan qo‘shimchalarni qo‘shib yozing", fig="p020-ga-im"),
        txt("q harfi bilan boshlanib, q bilan tugaydigan so‘zni yozing: «To‘rtta o‘nlik».",
            "qirq",
            ["To‘rtta o‘nlik — qirq."],
            22, "To‘rtta o‘nlik"),
        txt("q harfi bilan boshlanib, q bilan tugaydigan so‘zni yozing: «Suv olish maqsadida qazilgan chuqurlik».",
            "quduq",
            ["Suv olish uchun qazilgan chuqurlik — quduq."],
            22, "Suv olish maqsadida qazilgan chuqurlik"),
    ],
)

# 6 ─ O‘zini tanishtirish va tarjimayi hol
lesson(
    "O‘zini tanishtirish va tarjimayi hol",
    figures=[tinish, darak_soroq, rasmiy, tarjimayi, dialog, ayron, manbalar],
    cards=[
        rule("O‘zini tanishtirish tartibi",
             "**Kirish**da ism, yosh, tug‘ilgan joy aytiladi. **Asosiy qism**da hozir nima bilan shug‘ullanishingiz, "
             "qiziqishlaringiz haqida gapirasiz. **Yakuniy qism**ni kelajakdagi rejalar va orzular haqidagi jumlalar "
             "bilan yakunlab, tinglaganlarga minnatdorlik bildirasiz.",
             30, "O‘zingizni tanishtirishni kelajakdagi rejalaringiz va orzularingiz haqidagi bir nechta jumla"),
        card("Tinish belgilari va gap turlari",
             "«Xayrli kun!» — undov; «Ismingiz nima?» — so‘roq; «Eng sevimli mashg‘ulotim — kitob mutolaasi.» — nuqta. "
             "Darak gapni so‘roq gapga aylantirish mumkin: «…murojaat qilsam maylimi?»",
             28, "Gaplar oxirida qo‘llangan tinish belgilariga e‘tibor bering",
             figs=["p028-tinish-belgilari", "p028-darak-soroq"]),
        card("Tarjimayi hol",
             "Tarjimayi hol rasmiy uslubda yoziladi: ism, familiya, otaism, tug‘ilgan sana va joy, ota-ona haqida "
             "qisqacha ma’lumot, o‘qish joyi, yutuqlar, yashash manzili, sana va imzo. Rasmiy uslubda «dadam» emas, "
             "«otam»; «ayam» emas, «onam» deyiladi.",
             31, "Men, Karim Salimov Olim o‘g‘li, 2013-yil 15-sentyabrda Toshkent shahrida",
             figs=["p031-tarjimayi-hol", "p031-rasmiy-uslub"]),
        card("Og‘zaki va yozma nutq",
             "«Pahlavonning beshigi» hikoyasida «tug‘dila», «Obkeling» kabi og‘zaki nutqqa xos so‘zlar bor. "
             "Yozma nutqda: tug‘dilar, olib keling. Rasmlardagi vaziyatlar asosida dialog tuzing.",
             26, "tug‘dila - tug‘dilar", fig="p026-vaziyatlar"),
        card("Takrorlash",
             "Ayron tayyorlash uchun: 2 piyola qatiq, 2 piyola ichimlik suvi, ta’bga ko‘ra tuz, rayhon barglari, "
             "ko‘katlar. Matnlar qaysi manbadan olinganini sarlavhasiga qarab taxmin qiling.",
             33, "2 piyola qatiq; 2 piyola ichimlik suvi", figs=["p033-ayron", "p033-manbalar"]),
    ],
    examples=[
        ex("Darak gapdan so‘roq gapga",
           "«Siz bilan yaqindan tanishish uchun ba’zi savollar bilan murojaat qilmoqchiman.» gapini so‘roq gapga "
           "aylantiring.",
           ["Ruxsat so‘raymiz: «qilsam maylimi».", "Oxiriga so‘roq belgisi qo‘yamiz."],
           "Siz bilan yaqindan tanishish uchun ba’zi savollar bilan murojaat qilsam maylimi?",
           28, "murojaat qilsam maylimi"),
    ],
    qs=[
        ch("O‘zini tanishtirish nutqi qanday qismlardan iborat?",
           ["kirish, asosiy qism, yakuniy qism", "sarlavha, epigraf, imzo", "savol, javob, misol", "faqat kirish"],
           ["Nutq kirish, asosiy qism va yakuniy qismdan iborat."],
           30, "Asosiy qism Hozir nima bilan shug‘ullanishingiz haqida gapiring"),
        ch("O‘zini tanishtirishning yakuniy qismida nima aytiladi?",
           ["kelajakdagi rejalar, orzular va minnatdorlik", "ism va familiya", "tug‘ilgan joy", "sevimli taom"],
           ["Yakuniy qism rejalar va orzular bilan yakunlanadi, tinglovchiga minnatdorlik bildiriladi."],
           30, "Suhbatdoshingizga sizni tinglagani uchun minnatdorlik bildiring"),
        ch("Rasmiy uslubga xos so‘z qaysi?",
           ["otam", "dadam", "dadajonim"],
           ["Rasmiy uslubda «otam» deyiladi."],
           31, "Rasmiy uslubga xos so‘zlarni ko‘chiring", fig="p031-rasmiy-uslub"),
        ch("Rasmiy uslubga xos so‘z qaysi?",
           ["onam", "ayam", "oyijonim"],
           ["Rasmiy uslubda «onam» deyiladi."],
           31, "Rasmiy uslubga xos so‘zlarni ko‘chiring", fig="p031-rasmiy-uslub"),
        ch("«Xayrli kun!» gapining oxirida qaysi tinish belgisi qo‘yilgan?",
           ["undov belgisi", "so‘roq belgisi", "nuqta", "vergul"],
           ["Xayrli kun! — undov gap."],
           28, "Xayrli kun! undov"),
        ch("«Ismingiz nima?» gapining oxirida qaysi tinish belgisi qo‘yilgan?",
           ["so‘roq belgisi", "undov belgisi", "nuqta", "ko‘p nuqta"],
           ["Ismingiz nima? — so‘roq gap."],
           28, "Ismingiz nima? so‘roq"),
        ch("Tarjimayi hol nimadan boshlanadi?",
           ["ism, familiya, otaism, tug‘ilgan sana va joydan", "sevimli taomdan", "imzo va sanadan",
            "yashash manzilidan"],
           ["Namunada: «Men, Karim Salimov Olim o‘g‘li, 2013-yil 15-sentyabrda Toshkent shahrida… tug‘ildim.»"],
           31, "Men, Karim Salimov Olim o‘g‘li, 2013-yil 15-sentyabrda", fig="p031-tarjimayi-hol"),
        ch("«Oyim o‘g‘il tug‘dila!» gapidagi «tug‘dila» so‘zining yozma nutqdagi shakli qaysi?",
           ["tug‘dilar", "tug‘dila", "tug‘dilla", "tug‘ila"],
           ["Yozma nutqqa moslab: tug‘dila — tug‘dilar."],
           26, "tug‘dila - tug‘dilar"),
        ch("«Azizjon» so‘zidagi -jon qo‘shimchasi qanday vazifani bajaradi?",
           ["erkalash ma’nosi", "ko‘plik ma’nosi", "kichraytirish ma’nosi", "so‘roq ma’nosi"],
           ["Namunada: Azizjon — -jon — erkalash ma’nosi."],
           28, "Azizjon -jon erkalash ma‘nosi"),
        ch("Dialogda Azizjon qachon tug‘ilgan?",
           ["2000-yil 18-martda", "2013-yil 15-sentyabrda", "2015-yilda", "2024-yil 3-dekabrda"],
           ["«Men 2000-yil 18-martda tug‘ilganman. Yoshim 24 da.»"],
           27, "Men 2000-yil 18-martda tug‘ilganman"),
    ],
)

sys.exit(finish())
