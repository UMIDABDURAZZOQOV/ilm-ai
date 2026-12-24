"""Ona tili 5-sinf, 1-qism, 4-bob: So‘zlar tilsimi (PDF 112–145)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 4, "So‘zlar tilsimi", "grade5/g5p1-ch04-sozlar.json", first=16)

D = "ona-tili-5-p1/"
ismlar = pic(D + "p112-ismlar-jadvali.webp", 112, "32,255,382,435", raw=True)
juftlar = pic(D + "p113-ism-imlosi.webp", 113, "1")
familiyalar = pic(D + "p113-familiyalar.webp", 113, "2")
fam_jadval = pic(D + "p114-familiya-qoshimchasi.webp", 114, "28,95,390,200", raw=True)
statistika = pic(D + "p114-ismlar-statistikasi.webp", 114, "26,262,388,438", raw=True)
mushuk = pic(D + "p115-mushuk.webp", 115, "45,198,152,299", raw=True)
tuya = pic(D + "p115-tuya.webp", 115, "1")
qozi = pic(D + "p116-qozichoq.webp", 116, "1")
qulun = pic(D + "p116-qulun.webp", 116, "2")
buzoq = pic(D + "p116-buzoq.webp", 116, "3")
uloq = pic(D + "p116-uloq.webp", 116, "4")
xotik = pic(D + "p116-xotik.webp", 116, "5")
ismlar_kitob = pic(D + "p118-ismlar-manosi.webp", 118, "1")
galiz = pic(D + "p118-galiz-ravon.webp", 118, "28,405,384,552", raw=True)
ortiqcha = pic(D + "p119-ortiqcha-soz.webp", 119, "50,205,400,280", raw=True)
qoshimcha = pic(D + "p119-ga-qoshimchasi.webp", 119, "50,512,400,548", raw=True)
im_ga = pic(D + "p120-im-ga.webp", 120, "28,280,385,350", raw=True)
qarindosh = pic(D + "p122-qarindoshlar.webp", 122, "22,102,376,190", raw=True)
d_t = pic(D + "p122-d-t-talaffuz.webp", 122, "60,240,400,338", raw=True)
d_t_imlo = pic(D + "p122-d-yoki-t.webp", 122, "20,468,378,550", raw=True)
lugat = pic(D + "p124-imlo-lugati.webp", 124, "1")
tarjima = pic(D + "p124-tarjima.webp", 124, "2")
askiya = pic(D + "p125-askiya.webp", 125, "30,338,395,540", raw=True)
lugat_turlari = pic(D + "p126-lugat-turlari.webp", 126, "26,92,388,315", raw=True)
omonimlar = pic(D + "p126-omonimlar.webp", 126, "26,372,388,414", raw=True)
bosh_kochma = pic(D + "p127-bosh-kochma.webp", 127, "34,95,398,170", raw=True)
botmoq = pic(D + "p127-botmoq.webp", 127, "34,225,398,330", raw=True)
imlo_xato = pic(D + "p129-imlo-xatolar.webp", 129, "45,465,395,530", raw=True)
sariosiyo = pic(D + "p132-sariosiyo.webp", 132, "1")
xarita = pic(D + "p133-xarita.webp", 133, "1")
xatjild = pic(D + "p135-xatjild.webp", 135, "1")
joy_xato = pic(D + "p136-joy-nomlari.webp", 136, "28,285,388,370", raw=True)
hikoya = pic(D + "p137-rasmli-hikoya.webp", 137, "1")
nomlang = pic(D + "p137-rasmlarni-nomlang.webp", 137, "2")
osh = pic(D + "p138-osh.webp", 138, "1")
mastava = pic(D + "p138-mastava.webp", 138, "2")
dolma = pic(D + "p138-dolma.webp", 138, "3")
shashlik = pic(D + "p141-shashlik.webp", 141, "1")
manti = pic(D + "p141-manti.webp", 141, "268,182,387,298", raw=True)
takror1 = pic(D + "p142-galiz-jumlalar.webp", 142, "26,125,382,215", raw=True)
takror2 = pic(D + "p142-ortiqcha-sozlar.webp", 142, "26,270,382,358", raw=True)
takror3 = pic(D + "p142-d-t-g-k.webp", 142, "26,410,382,482", raw=True)
krossvord = pic(D + "p145-krossvord.webp", 145, "78,84,338,334", raw=True)

# 16 ─ Atoqli otlar: kishi nomlari
lesson(
    "Atoqli otlar: kishi nomlari imlosi",
    figures=[ismlar, statistika, juftlar, familiyalar, fam_jadval, hikoya, nomlang],
    cards=[
        rule("Atoqli otlar",
             "**Atoqli otlar** kishi nomlari, joy nomlari, korxona-tashkilot nomlari, mahsulot nomlari, bayram "
             "nomlari kabi bir necha turga bo‘linadi. Ular **doim bosh harf bilan** yoziladi.",
             113, "kishi nomlari, joy nomlari, korxona-tashkilot nomlari, mahsulot nomlari, bayram nomlari"),
        rule("Familiya, ism, otaism",
             "**Kishi nomlari** deganda familiya, ism, otaism tushuniladi. Hujjatlarda ular qisqartirib F. I. O. "
             "deb beriladi. Familiyalarda odatda **-ov(a), -ev(a) / -yev(a)** qo‘shimchalari bo‘ladi: Alisherov(a), "
             "Ergashev(a), Aliyev(a). Familiya bu qo‘shimchalarsiz ham bo‘lishi mumkin: Sevinch Omonova — Sevinch Omon.",
             113, "Kishi nomlari deganda familiya, ism, otaism tushuniladi"),
        rule("Otaism qanday yoziladi?",
             "Otaismlar tarkibidagi qo‘shimchalar **asosga qo‘shib** yoziladi: Ulug‘bekovich, Ulug‘bekovna. "
             "**o‘g‘li, qizi** so‘zlari esa **ajratib, kichik harf bilan** yoziladi: Ulug‘bek o‘g‘li, Ulug‘bek qizi.",
             113, "Otaismlar tarkibidagi qo‘shimchalar asosga qo‘shib"),
        card("Ismlarning ma’nosi",
             "Ismlar niyat bilan qo‘yiladi: Botir, Jasur — kuchli, qo‘rqmas; Oqila, Olima — aql-zakovatli; "
             "Sevinch, Baxtiyor, Dilshod — baxtli, shod; Sobir, Iroda — chidamli. Jadvalda 2023-yilda eng ko‘p "
             "qo‘yilgan ismlar ham berilgan.",
             112, "Kuchli, qo‘rqmas Botir, Jasur", figs=["p112-ismlar-jadvali", "p114-ismlar-statistikasi"]),
        card("Familiya qo‘shimchasini tanlaymiz",
             "Sheraliyeva, Ro‘ziyev, Hamroyeva — ism unli bilan tugagan, -yev(a) qo‘shilgan. Hasanov, Sobirov, "
             "Sultonova — ism undosh bilan tugagan, -ov(a) qo‘shilgan.",
             113, "Sheraliyeva, Ro‘ziyev, Hamroyeva Hasanov, Sobirov, Sultonova",
             figs=["p113-familiyalar", "p114-familiya-qoshimchasi"]),
        card("Rasmlar asosida hikoya",
             "Rasmlar asosida og‘zaki hikoya tuzing. Qahramonga ism tanlang: ism uning fe’l-atvoriga mos bo‘lsin. "
             "Hikoya voqeasi lavhalar ketma-ketligi bo‘yicha rivojlansin.",
             137, "Qahramonga ism tanlang, barcha jihatlariga ahamiyat bering",
             figs=["p137-rasmli-hikoya", "p137-rasmlarni-nomlang"]),
    ],
    examples=[
        ex("Otaism hosil qilamiz",
           "Otasining ismi Ulug‘bek bo‘lgan o‘g‘il bolaning otaismini ikki xil yozing.",
           ["-ovich qo‘shimchasi asosga qo‘shib yoziladi: Ulug‘bekovich.",
            "o‘g‘li so‘zi ajratib, kichik harf bilan yoziladi: Ulug‘bek o‘g‘li."],
           "Ulug‘bekovich / Ulug‘bek o‘g‘li", 113, "Otaismlar tarkibidagi qo‘shimchalar asosga qo‘shib"),
    ],
    qs=[
        ch("Atoqli otlar qanday yoziladi?",
           ["doim bosh harf bilan", "doim kichik harf bilan", "faqat gap boshida bosh harf bilan",
            "faqat qisqartirib"],
           ["Atoqli otlar doim bosh harf bilan yoziladi."],
           113, "Ular doim bosh harf bilan yoziladi"),
        ch("Kishi nomlari deganda nimalar tushuniladi?",
           ["familiya, ism, otaism", "faqat ism", "ism va laqab", "joy va bayram nomlari"],
           ["Kishi nomlari — familiya, ism va otaism (F. I. O.)."],
           113, "Kishi nomlari deganda familiya, ism, otaism tushuniladi"),
        ch("Otaismdagi «o‘g‘li», «qizi» so‘zlari qanday yoziladi?",
           ["ajratib, kichik harf bilan", "qo‘shib, kichik harf bilan", "ajratib, bosh harf bilan",
            "qo‘shib, bosh harf bilan"],
           ["o‘g‘li, qizi so‘zlari ajratib, kichik harf bilan yoziladi."],
           113, "so‘zlari esa ajratib (kichik harf bilan) yoziladi"),
        ch("Qaysi otaism to‘g‘ri yozilgan?",
           ["Ulug‘bek o‘g‘li", "Ulug‘bek O‘g‘li", "Ulug‘beko‘g‘li", "ulug‘bek o‘g‘li"],
           ["Ism bosh harf bilan, o‘g‘li esa ajratib, kichik harf bilan yoziladi."],
           113, "so‘zlari esa ajratib (kichik harf bilan) yoziladi", variant=True),
        ch("Qaysi ism imlosi to‘g‘ri?",
           ["Bekzod", "Bekzot", "Bekzad"],
           ["To‘g‘ri yozilishi: Bekzod."],
           113, "Quyidagi ismlar imlosiga e‘tibor qarating", fig="p113-ism-imlosi"),
        ch("Qaysi ism imlosi to‘g‘ri?",
           ["Hilola", "Xilola", "Hilolla"],
           ["To‘g‘ri yozilishi: Hilola (h harfi bilan)."],
           113, "Juftliklardan imlosi to‘g‘rilarini tanlang", fig="p113-ism-imlosi"),
        txt("«Oybek» ismidan -ov qo‘shimchasi bilan familiya hosil qiling.",
            "Oybekov",
            ["Ism undosh bilan tugagan, -ov qo‘shiladi: Oybekov."],
            114, "Familiya hosil qilishda qaysi qo‘shimchadan foydalanish kerakligini", fig="p114-familiya-qoshimchasi"),
        txt("«Egamberdi» ismidan familiya hosil qiling (ism unli bilan tugagan).",
            "Egamberdiyev",
            ["Unli bilan tugagan ismga -yev qo‘shiladi: Egamberdiyev (Ro‘ziyev kabi)."],
            113, "Sheraliyeva, Ro‘ziyev, Hamroyeva", fig="p114-familiya-qoshimchasi"),
        txt("«Sevinch Omonova» familiyasini -ov(a) qo‘shimchasisiz yozing: Sevinch …",
            "Omon",
            ["Familiya qo‘shimchasiz ham bo‘lishi mumkin: Sevinch Omon."],
            113, "Sevinch Omonova - Sevinch Omon"),
        ch("Jadvalga ko‘ra «Oqila», «Zakiyya», «Olima» ismlari qanday ma’noga ega?",
           ["aql-zakovatli", "kuchli, qo‘rqmas", "chiroyli", "chidamli"],
           ["Oqil(a), Zakiy(ya), Olim(a) — aql-zakovatli."],
           112, "Aql-zakovatli Oqil(a), Zakiy(ya), Olim(a)"),
    ],
)

# 17 ─ G‘aliz va ravon jumla
lesson(
    "G‘aliz va ravon jumla",
    figures=[galiz, ortiqcha, takror1, takror2],
    cards=[
        rule("G‘aliz jumla nima?",
             "**G‘aliz jumla** — tushunilishi qiyin, noqulay jumla: unda ortiqcha so‘z bor, so‘z o‘rinsiz "
             "ishlatilgan yoki noto‘g‘ri tartibda turadi. **Ravon jumla** esa aniq, silliq, ortiqchasiz bo‘ladi. "
             "Jadvaldagi juftliklarni solishtiring.",
             118, "nimani anglatadi? Buni quyidagi jadval asosida tushunishga harakat qiling", fig="p118-galiz-ravon"),
        card("Jadvaldan saboqlar",
             "So‘z tartibi: «eski barcha jihozlar» → «barcha eski jihozlar». Ortiqcha qo‘shimcha: «uchib ketdilar» → "
             "«uchib ketdi». O‘rinsiz so‘z: «semiz kitob» → «qalin kitob». Takror: «mangu va abadiy» → «mangu».",
             118, "Ikkita semiz kitob sotib oldim. Ikkita qalin kitob sotib oldim"),
        card("Ortiqcha so‘zni topamiz",
             "«Ishlab topgan pulimizning teng yarmi seniki» — yarmi doim teng bo‘ladi, «teng» ortiqcha. "
             "«Tekin sovg‘a» — sovg‘a o‘zi tekin bo‘ladi.",
             119, "Gaplardagi qaysi so‘z ortiqcha, o‘rinsiz ekanini aniqlang",
             figs=["p119-ortiqcha-soz", "p142-ortiqcha-sozlar"]),
        card("Takrorlash",
             "Bob yakunida g‘aliz jumlalarni tuzatib ko‘chiring: «Senga bir so‘m tugul, ming so‘m ham bermayman», "
             "«U asta va sekin harakat qilardi» kabi.",
             142, "G‘aliz jumlalarni tuzatib ko‘chiring", fig="p142-galiz-jumlalar"),
    ],
    examples=[
        ex("Jumlani ravon qilamiz",
           "«Do‘stligimiz mangu va abadiy bo‘lsin» jumlasini ravon qiling.",
           ["«mangu» va «abadiy» bir xil ma’noni bildiradi — biri ortiqcha.", "Bittasini qoldiramiz."],
           "Do‘stligimiz mangu bo‘lsin.", 118, "Do‘stligimiz mangu va abadiy bo‘lsin"),
    ],
    qs=[
        ch("Qaysi jumla ravon?",
           ["Qushlar issiq o‘lkalarga uchib ketdi.", "Qushlar issiq o‘lkalarga uchib ketdilar.",
            "Qushlar issiq o‘lkalarga uchib ketishdilar."],
           ["Qushlar so‘zida -lar bor; fe’lga yana -lar qo‘shish ortiqcha."],
           118, "uchib ketdilar. Qushlar issiq o‘lkalarga uchib ketdi"),
        ch("Qaysi jumla ravon?",
           ["Ikkita qalin kitob sotib oldim.", "Ikkita semiz kitob sotib oldim.", "Ikkita semiz kitoblar sotib oldim."],
           ["Kitob haqida «semiz» emas, «qalin» deyiladi."],
           118, "Ikkita semiz kitob sotib oldim. Ikkita qalin kitob sotib oldim"),
        ch("Qaysi jumla ravon?",
           ["Xonadagi barcha eski jihozlarni chiqarib tashlang.", "Xonadagi eski barcha jihozlarni chiqarib tashlang.",
            "Xonadagi eski jihozlarni barchasini barcha chiqarib tashlang."],
           ["To‘g‘ri tartib: barcha eski jihozlar."],
           118, "Xonadagi eski barcha jihozlarni chiqarib tashlang"),
        ch("Qaysi jumla ravon?",
           ["Sen haqingda o‘zingdan yaxshiroq biladigan kishi yo‘q.",
            "Sen haqingda sendan yaxshiroq biladigan kishi yo‘q.",
            "Sen haqingda seni sendan yaxshiroq biladigan kishi yo‘q."],
           ["«sendan» o‘rniga «o‘zingdan» ishlatilsa, jumla ravon bo‘ladi."],
           118, "Sen haqingda o‘zingdan yaxshiroq biladigan kishi yo‘q"),
        ch("«Yelkamga qo‘li bilan asta turtdi.» jumlasida qaysi qism ortiqcha?",
           ["qo‘li bilan", "yelkamga", "asta", "turtdi"],
           ["Turtish qo‘l bilan bo‘ladi, shuning uchun «qo‘li bilan» ortiqcha: Yelkamga asta turtdi."],
           118, "Yelkamga qo‘li bilan asta turtdi. Yelkamga asta turtdi"),
        ch("«G‘olibga o‘nta kitoblar topshirildi.» jumlasining ravon shakli qaysi?",
           ["G‘olibga o‘nta kitob topshirildi.", "G‘olibga kitoblar o‘nta topshirildi.",
            "G‘olibga o‘nta kitoblarni topshirildi."],
           ["Son bilan kelgan otga -lar qo‘shilmaydi: o‘nta kitob."],
           119, "G‘olibga o‘nta kitoblar topshirildi"),
        ch("«To‘pni oyog‘im bilan qattiq tepdim.» jumlasida qaysi qism ortiqcha?",
           ["oyog‘im bilan", "to‘pni", "qattiq", "tepdim"],
           ["Tepish oyoq bilan bo‘ladi: To‘pni qattiq tepdim."],
           119, "To‘pni oyog‘im bilan qattiq tepdim"),
        ch("«Har bir Navoiyning g‘azalida olam-olam ma’no yashirin.» jumlasining ravon shakli qaysi?",
           ["Navoiyning har bir g‘azalida olam-olam ma’no yashirin.",
            "Har bir Navoiy g‘azalida olam-olam ma’no yashirin.",
            "Navoiyning g‘azalida har bir olam-olam ma’no yashirin."],
           ["«har bir» so‘zi g‘azalga tegishli: Navoiyning har bir g‘azalida."],
           119, "Har bir Navoiyning g‘azalida olam-olam ma‘no yashirin"),
        ch("«Ishlab topgan pulimizning teng yarmi seniki.» gapida qaysi so‘z ortiqcha?",
           ["teng", "ishlab", "pulimizning", "seniki"],
           ["Yarim — teng ikki bo‘lakdan biri, «teng» ortiqcha."],
           119, "Ishlab topgan pulimizning teng yarmi seniki", fig="p119-ortiqcha-soz"),
        ch("«U asta va sekin harakat qilardi.» jumlasini qanday tuzatish kerak?",
           ["U sekin harakat qilardi.", "U asta va sekin va harakat qilardi.", "U asta-sekin va harakat qilardi."],
           ["«asta» va «sekin» bir ma’noni bildiradi, biri ortiqcha."],
           142, "U asta va sekin harakat qilardi", fig="p142-galiz-jumlalar"),
    ],
)

# 18 ─ K va g undoshlarining imlosi
lesson(
    "K va g undoshlari bilan tugagan so‘zlar imlosi",
    figures=[qoshimcha, im_ga, takror3],
    cards=[
        rule("k + -ga = -ka",
             "**k** bilan tugagan so‘zga **-ga** qo‘shilsa, bu qo‘shimcha **-ka** tarzida aytiladi va shunday "
             "yoziladi. Masalan: etikka, ko‘zoynakka.",
             119, "tarzida aytiladi va shunday yoziladi. Masalan: etikka, ko‘zoynakka"),
        rule("Egalik qo‘shimchasi qo‘shilsa",
             "Agar egalik qo‘shimchasi (**-im, -ing, -i, -imiz, -ingiz**) qo‘shilsa, **k** undoshi **g** deb aytiladi "
             "va shunday yoziladi: varragim, ermagi. Lekin ayrim so‘zlarda talaffuzda ham, yozuvda ham k saqlanadi: "
             "idroking, ishtirokimiz.",
             119, "Agar egalik qo‘shimchasi (-im, -ing, -i, -imiz, -ingiz) qo‘shilsa"),
        rule("g (ng) bilan tugagan so‘zlar",
             "**g (ng)** undoshi bilan tugagan so‘zlarga **-ga** qo‘shilsa, asos va qo‘shimcha qanday aytilishidan "
             "qat’i nazar, **o‘zgarmaydi**: bargga, ohangga.",
             119, "asos va qo‘shimchalar qanday aytilishidan qat‘i nazar, o‘zgarmaydi"),
        card("Mashq qilamiz",
             "ertak + ga, hotdog + ga, barg + ga, kichik + ga, piching + ga, ish + ga — qaysi birida -ga qo‘shimchasi "
             "-ka tarzida yoziladi? Ismlarga -im va -ga qo‘shib ham ko‘ring.",
             119, "qo‘shimchasi -ka tarzida yozilishini aniqlang", figs=["p119-ga-qoshimchasi", "p120-im-ga", "p142-d-t-g-k"]),
    ],
    examples=[
        ex("Qo‘shimchani qo‘shamiz",
           "«ko‘zoynak» so‘ziga -ga qo‘shimchasini qo‘shing.",
           ["So‘z k bilan tugagan.", "-ga qo‘shimchasi -ka tarzida yoziladi."],
           "ko‘zoynakka", 119, "Masalan: etikka, ko‘zoynakka"),
    ],
    qs=[
        ch("etik + ga = ?",
           ["etikka", "etikga", "etigga", "etika"],
           ["k bilan tugagan so‘zga -ga qo‘shilsa, -ka yoziladi: etikka."],
           119, "Masalan: etikka, ko‘zoynakka"),
        ch("varrak + im = ?",
           ["varragim", "varrakim", "varrakkim", "varragkim"],
           ["Egalik qo‘shimchasi qo‘shilganda k → g: varragim."],
           119, "va shunday yoziladi. Masalan: varragim, ermagi"),
        ch("ermak + i = ?",
           ["ermagi", "ermaki", "ermakki", "ermaggi"],
           ["Egalik qo‘shimchasi -i qo‘shilganda k → g: ermagi."],
           119, "Masalan: varragim, ermagi"),
        ch("idrok + ing = ?",
           ["idroking", "idroging", "idrokking", "idrogking"],
           ["Bu so‘zda k talaffuzda ham, yozuvda ham saqlanadi: idroking."],
           119, "saqlanadi. Masalan: idroking, ishtirokimiz"),
        ch("ishtirok + imiz = ?",
           ["ishtirokimiz", "ishtirogimiz", "ishtirokkimiz"],
           ["Bu so‘zda k saqlanadi: ishtirokimiz."],
           119, "Masalan: idroking, ishtirokimiz"),
        ch("barg + ga = ?",
           ["bargga", "barka", "bargka", "barga"],
           ["g bilan tugagan so‘zga -ga qo‘shilsa, asos ham, qo‘shimcha ham o‘zgarmaydi: bargga."],
           119, "Masalan: bargga, ohangga", fig="p119-ga-qoshimchasi"),
        ch("piching + ga = ?",
           ["pichingga", "pichinka", "pichingka", "pichinga"],
           ["ng bilan tugagan so‘zga -ga qo‘shilsa, hech narsa o‘zgarmaydi: pichingga."],
           119, "asos va qo‘shimchalar qanday aytilishidan qat‘i nazar, o‘zgarmaydi", fig="p119-ga-qoshimchasi"),
        ch("Qaysi holatda -ga qo‘shimchasi -ka tarzida yoziladi?",
           ["kichik + ga", "hotdog + ga", "barg + ga", "ish + ga"],
           ["Faqat k bilan tugagan so‘zda: kichikka. Hotdog va barg g bilan tugaydi — o‘zgarmaydi."],
           119, "qo‘shimchasi -ka tarzida yozilishini aniqlang", fig="p119-ga-qoshimchasi"),
        txt("«Oybek» ismiga -ga qo‘shimchasini qo‘shib yozing.",
            "Oybekka",
            ["k bilan tugagan so‘zga -ga qo‘shilsa, -ka yoziladi: Oybekka."],
            120, "Jadvalda berilgan ismlarga ikkinchi va uchinchi ustundagi", fig="p120-im-ga"),
        txt("«tilak» so‘ziga -im qo‘shimchasini qo‘shib yozing (Sizga …: hech qachon kasal bo‘lmang).",
            "tilagim",
            ["Egalik qo‘shimchasi qo‘shilganda k → g: tilagim."],
            120, "hech qachon kasal bo‘lmang"),
    ],
)

# 19 ─ D tovushining imlosi; adash
lesson(
    "D tovushining talaffuzi va imlosi",
    figures=[d_t, d_t_imlo, qarindosh, takror3],
    cards=[
        rule("D doim d yoziladi",
             "**D tovushi** ba’zan **d**, ba’zan **t** tarzida talaffuz qilinsa ham, **doim d yoziladi**. "
             "d tarzida: bordi, boradi, kuldir, odam, davom. t tarzida: ketdi, yurtdan, mard, ozod, odamzod.",
             122, "D tovushi ba‘zan d, ba‘zan t tarzida talaffuz qilinsa ham, doim d yoziladi"),
        card("Tinglab ko‘ring",
             "Do‘stmurod, uylandi, niyatdir, qo‘ygandim — d tarzida; yetkazdi, chiqdi, qotdi — t tarzida "
             "aytiladi. Ammo hammasida d yoziladi.",
             122, "Berilgan so‘zlardagi d tovushiga e‘tibor qiling", figs=["p122-d-t-talaffuz", "p122-d-yoki-t"]),
        card("Adash",
             "**Adash** — ismi bir xil ekanligini bildiruvchi so‘z. Aslida «otdosh» (oti, ismi bir xil) shaklida "
             "bo‘lgan, keyinchalik o‘zgarib, «adash» ko‘rinishini olgan.",
             121, "Adash - ismi bir xil ekanligini bildiruvchi so‘z"),
        card("«Ismlar niyatdir»",
             "«Dard» hikoyasida Do‘stmurod ota to‘ng‘ichiga baxtli bo‘lsin deb Komron ismini qo‘ygan edi. "
             "Uch muchal yoshini qarshilayotgan o‘g‘liga qarab: «Komronim ismi jismiga monand bo‘ldi», — deydi.",
             121, "Ismlar niyatdir", fig="p122-qarindoshlar"),
    ],
    examples=[
        ex("Talaffuz va imlo",
           "[yurttan] deb talaffuz qilinadigan so‘z qanday yoziladi?",
           ["So‘z yurt va -dan qo‘shimchasidan iborat.", "d tovushi t tarzida aytilsa ham, d yoziladi."],
           "yurtdan", 122, "t tarzida: ketdi, yurtdan, mard, ozod, odamzod"),
    ],
    qs=[
        ch("D tovushi t tarzida talaffuz qilinsa, qanday yoziladi?",
           ["doim d yoziladi", "t yoziladi", "ba’zan d, ba’zan t yoziladi", "dt yoziladi"],
           ["D tovushi qanday aytilishidan qat’i nazar doim d yoziladi."],
           122, "doim d yoziladi"),
        ch("«ketdi» so‘zidagi d qanday talaffuz qilinadi?",
           ["[t] tarzida", "[d] tarzida", "umuman aytilmaydi"],
           ["ketdi — t tarzida aytiladigan so‘zlar qatorida."],
           122, "t tarzida: ketdi, yurtdan, mard"),
        ch("«bordi» so‘zidagi d qanday talaffuz qilinadi?",
           ["[d] tarzida", "[t] tarzida", "umuman aytilmaydi"],
           ["bordi — d tarzida aytiladigan so‘zlar qatorida."],
           122, "d tarzida: bordi, boradi, kuldir, odam"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["ozod", "ozot", "ozat"],
           ["t tarzida aytilsa ham d yoziladi: ozod."],
           122, "ketdi, yurtdan, mard, ozod, odamzod"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["odamzod", "odamzot", "odamsot"],
           ["Oxirida d yoziladi: odamzod."],
           122, "mard, ozod, odamzod"),
        txt("Bo‘sh o‘ringa d yoki t qo‘yib, ismni to‘liq yozing: Abdusama…",
            "Abdusamad",
            ["Bu ism d bilan tugaydi: Abdusamad."],
            122, "Bo‘sh o‘rinlarga d yoki t harflaridan mosini qo‘yib", fig="p122-d-yoki-t"),
        txt("Bo‘sh o‘ringa d yoki t qo‘yib, ismni to‘liq yozing: Farho…",
            "Farhod",
            ["Bu ism d bilan tugaydi: Farhod."],
            122, "Bo‘sh o‘rinlarga d yoki t harflaridan mosini qo‘yib", fig="p122-d-yoki-t"),
        ch("«Adash» so‘zi nimani bildiradi?",
           ["ismi bir xil ekanligini", "yo‘lni adashganini", "qarindoshlikni", "do‘stlikni"],
           ["Adash — ismi bir xil ekanligini bildiruvchi so‘z."],
           121, "Adash - ismi bir xil ekanligini bildiruvchi so‘z"),
        ch("Hikoyaga ko‘ra Komron necha yoshda? (Bir muchal — 12 yil.)",
           ["36", "30", "27", "40"],
           ["Komron uch muchal yoshini qarshilayapti: 3 × 12 = 36."],
           121, "bugun uch muchal yoshini qarshilayotgan"),
        ch("Qaysi ism «Komron» ismiga ma’nosi bilan o‘xshash?",
           ["Baxtiyor", "Sodiq", "Nasim", "Kamol"],
           ["Ota «Baxtli bo‘lsin» deb Komron ismini qo‘ygan; Baxtiyor ham baxtli degani."],
           121, "Baxtli bo‘lsin, hamma baxtiga havas qilsin deb shu ismni qo‘ygandim"),
    ],
)

# 20 ─ Lug‘at va uning turlari
lesson(
    "Lug‘at va uning turlari",
    figures=[lugat, tarjima, ismlar_kitob, lugat_turlari, askiya, bosh_kochma, botmoq, omonimlar, imlo_xato],
    cards=[
        rule("Lug‘atlar nima uchun kerak?",
             "Lug‘atlar turli maqsadlarda tuziladi. **Izohli lug‘atlardan** so‘zning bosh va ko‘chma ma’nolarini, "
             "**imlo lug‘atlaridan** so‘zning imlosi (to‘g‘ri yozilishi)ni, **tarjima lug‘atlardan** esa so‘zning "
             "boshqa tilda qanday ifodalanishini bilamiz.",
             123, "izohli lug‘atlardan so‘zning bosh va ko‘chma ma‘nolarini", figs=["p124-imlo-lugati", "p124-tarjima"]),
        rule("Alifbo tartibi",
             "**Lug‘atlarda so‘zlar alifbo tartibida beriladi.** Izohli va ko‘p tilli lug‘atlardan farqli ravishda "
             "imlo lug‘atlarida asosiy so‘zdan keyin hech qanday sharh keltirilmaydi.",
             124, "Lug‘atlarda so‘zlar alifbo tartibida beriladi"),
        card("Boshqa lug‘atlar",
             "So‘zlarning kelib chiqishi ko‘rsatiladigan **etimologik**, iboralar izohlanadigan **frazeologik** "
             "lug‘atlar, omonim, sinonim, antonim lug‘atlari ham bor. Qirq yil oldin o‘zbek tili lug‘atlarida "
             "70 000 ga yaqin so‘z bo‘lgan, hozir 100 000 atrofida.",
             124, "kelib chiqishi ko‘rsatiladigan etimologik", figs=["p126-lugat-turlari", "p118-ismlar-manosi"]),
        card("Izohli lug‘atdagi maqola",
             "«ASKIYA» maqolasida asosiy so‘z, uning etimologiyasi, izohi, misol va manba beriladi. Izohli lug‘atda "
             "so‘zning bosh va ko‘chma ma’nolari ham ko‘rsatiladi: uyga kirmoq, qo‘liga tikan kirmoq, ishga kirmoq.",
             127, "Izohli lug‘atda so‘zning bosh va ko‘chma ma‘nolari beriladi", figs=["p125-askiya", "p127-bosh-kochma"]),
        card("«Botmoq» so‘zining ma’nolari",
             "Dushman kemasi suvga botdi — cho‘kmoq. Mushukning tirnog‘i bilagimga botmoqda — sanchilmoq. "
             "Ali akaning gapi menga botdi — xafa qilmoq. Omonimlar ham lug‘atda alohida beriladi: karam I, karam II.",
             127, "Quyida berilgan gaplarda", figs=["p127-botmoq", "p126-omonimlar"]),
        card("Elektron lug‘atlar",
             "XXI asrga kelib lug‘at kitoblar o‘rnini elektron lug‘atlar, dastur va ilovalar egallay boshladi. "
             "Ularni doimiy boyitib borish imkoni bor.",
             123, "XXI asrga kelib lug‘at kitoblar o‘rnini elektron lug‘atlar"),
    ],
    examples=[
        ex("Qaysi lug‘at kerak?",
           "«qovirilgan» yoki «qovurilgan» — qaysi biri to‘g‘ri ekanini qaysi lug‘atdan bilamiz?",
           ["Savol so‘zning to‘g‘ri yozilishi haqida.", "To‘g‘ri yozilish imlo lug‘atidan qaraladi."],
           "imlo lug‘atidan: qovurilgan", 123, "imlo lug‘atlaridan so‘zning imlosi"),
    ],
    qs=[
        ch("So‘zning bosh va ko‘chma ma’nolarini qaysi lug‘atdan bilamiz?",
           ["izohli lug‘at", "imlo lug‘ati", "tarjima lug‘at", "etimologik lug‘at"],
           ["Izohli lug‘atlardan so‘zning bosh va ko‘chma ma’nolari bilinadi."],
           123, "izohli lug‘atlardan so‘zning bosh va ko‘chma ma‘nolarini"),
        ch("So‘zning to‘g‘ri yozilishini qaysi lug‘atdan bilamiz?",
           ["imlo lug‘ati", "izohli lug‘at", "frazeologik lug‘at", "antonimlar lug‘ati"],
           ["Imlo lug‘atlaridan so‘zning to‘g‘ri yozilishi bilinadi."],
           123, "imlo lug‘atlaridan so‘zning imlosi"),
        ch("Qaysi lug‘atda asosiy so‘zdan keyin hech qanday sharh berilmaydi?",
           ["imlo lug‘atida", "izohli lug‘atda", "ko‘p tilli lug‘atda", "etimologik lug‘atda"],
           ["Imlo lug‘atlarida asosiy so‘zdan keyin sharh keltirilmaydi."],
           123, "imlo lug‘atlarida asosiy so‘zdan keyin hech qanday sharh keltirilmaydi"),
        ch("Lug‘atlarda so‘zlar qanday tartibda beriladi?",
           ["alifbo tartibida", "uzunligi bo‘yicha", "paydo bo‘lgan yili bo‘yicha", "tasodifiy"],
           ["Lug‘atlarda so‘zlar alifbo tartibida beriladi."],
           124, "Lug‘atlarda so‘zlar alifbo tartibida beriladi"),
        ch("«OYDIN – lunar, moon» namunasi qaysi lug‘atdan olingan?",
           ["ko‘p tilli lug‘at", "imlo lug‘ati", "etimologik lug‘at", "sinonimlar lug‘ati"],
           ["So‘zning ingliz tilida ifodalanishi berilgan — ko‘p tilli (tarjima) lug‘at."],
           126, "OYDIN - lunar, moon", fig="p126-lugat-turlari"),
        ch("«OYDIN – “oy” so‘ziga “tun” qo‘shilib, dastlab “oytun” bo‘lgan…» namunasi qaysi lug‘atdan?",
           ["etimologik lug‘at", "imlo lug‘ati", "frazeologik lug‘at", "ko‘p tilli lug‘at"],
           ["So‘zning kelib chiqishi ko‘rsatilgan — etimologik lug‘at."],
           126, "Keyinchalik tovush o‘zgarishiga uchrab, hozirgi ko‘rinishga kelgan", fig="p126-lugat-turlari"),
        ch("«Dushman kemasi suvga botdi.» gapida «botmoq» qanday ma’noda?",
           ["cho‘kmoq", "sanchilmoq", "xafa qilmoq", "belanmoq"],
           ["Kema suvga botdi — cho‘kdi."],
           127, "Dushman kemasi suvga botdi", fig="p127-botmoq"),
        ch("«Mushukning tirnog‘i bilagimga qattiq botmoqda.» gapida «botmoq» qanday ma’noda?",
           ["sanchilmoq", "cho‘kmoq", "hazm bo‘lmoq", "yurolmay qolmoq"],
           ["Tirnoq bilakka sanchilyapti."],
           127, "Mushukning tirnog‘i bilagimga qattiq botmoqda", fig="p127-botmoq"),
        txt("Imlosini to‘g‘rilab yozing: «paskash».",
            "pastkash",
            ["To‘g‘ri yozilishi: pastkash."],
            129, "Quyidagi so‘zlar imlosini to‘g‘rilang", fig="p129-imlo-xatolar"),
        txt("Imlosini to‘g‘rilab yozing: «tushinavering».",
            "tushunavering",
            ["To‘g‘ri yozilishi: tushunavering (tushunmoq fe’lidan)."],
            129, "Quyidagi so‘zlar imlosini to‘g‘rilang", fig="p129-imlo-xatolar"),
    ],
)

# 21 ─ So‘zlarning kelib chiqishi
lesson(
    "So‘zlarning kelib chiqishi",
    figures=[mushuk, tuya, qozi, qulun, buzoq, uloq, xotik, osh, mastava, dolma, shashlik, manti,
             sariosiyo, xarita, krossvord],
    cards=[
        rule("Etimologiya",
             "So‘zlarning kelib chiqishi **etimologik lug‘atlarda** ko‘rsatiladi. Ko‘p so‘zlar vaqt o‘tishi bilan "
             "tovush o‘zgarishiga uchrab, hozirgi ko‘rinishga kelgan.",
             124, "kelib chiqishi ko‘rsatiladigan etimologik"),
        card("Hayvonlarning bolalari",
             "Mushukning bolasi — **xumpar**. Tuyaning yangi tug‘ilgan bolasi — **bo‘taloq**, kattaroq bo‘lgach — "
             "**bo‘ta**. Qo‘yning yangi tug‘ilgan bolasi — **qo‘zichoq** (-choq «kichkina» degani), keyin — **qo‘zi**.",
             115, "Tuyaning yangi tug‘ilgan bolasi shunday ataladi",
             figs=["p115-mushuk", "p115-tuya", "p116-qozichoq"]),
        card("Qulun, buzoq, uloq, xo‘tik",
             "Otning bir yoshgacha bolasi — **qulun**, kattaroq bo‘lgach — **toychoq**. Sigirning bolasi — **buzoq**, "
             "bir yoshdan keyin — **tana**. Echkining bolasi — **uloq** (qadimda «ulag‘»). Eshakning bolasi — **xo‘tik**.",
             116, "Otning bir yoshgacha bo‘lgan bolasi qulun deyiladi",
             figs=["p116-qulun", "p116-buzoq", "p116-uloq", "p116-xotik"]),
        card("Milliy taomlar nomi",
             "**Osh** avval har qanday pishirilgan yegulik edi, hozir palovni anglatadi. **Mastava** — suyuq ovqat. "
             "**Do‘lma** so‘zi to‘lmoq, to‘ldirmoq so‘zlaridan kelib chiqqan.",
             138, "Do‘lma so‘zi asli to‘lmoq, to‘ldirmoq so‘zlaridan kelib chiqqan",
             figs=["p138-osh", "p138-mastava", "p138-dolma"]),
        card("Shashlik, kabob, manti",
             "Hozirgi **shashlik** so‘zi avval **shishlik** shaklida bo‘lgan. **Kabob** — forscha, «qovurilgan go‘sht». "
             "**Manti** o‘zbek oshxonasiga xitoy oshxonasidan o‘tgan.",
             141, "Hozirgi shashlik so‘zi avval shishlik shaklida bo‘lgan", figs=["p141-shashlik", "p141-manti"]),
        card("Joy nomlari siri",
             "G‘azalkent — hazar qabilasi nomidan (Hazarkent). Sariosiyo — «tegirmon yuqorisidagi qishloq». "
             "Ulug‘nor — «katta anhor». Chiroqchi — qadimgi urug‘ nomidan. Bob so‘zlari asosida krossvord ham yeching.",
             132, "Sariosiyo tegirmonboshi, tegirmon yuqorisidagi qishloq demakdir",
             figs=["p132-sariosiyo", "p133-xarita", "p145-krossvord"]),
    ],
    examples=[
        ex("So‘z qanday o‘zgargan?",
           "Qadimgi turkiy tildagi «ulag‘» so‘zi bugun qanday aytiladi?",
           ["Keyinchalik a tovushi o, g‘ tovushi q tovushiga o‘zgargan.", "ulag‘ → uloq."],
           "uloq", 116, "qadimgi turkiy tilda ulag‘ shaklida bo‘lgan"),
    ],
    qs=[
        ch("So‘zlarning kelib chiqishi qaysi lug‘atda ko‘rsatiladi?",
           ["etimologik lug‘atda", "imlo lug‘atida", "tarjima lug‘atda", "antonimlar lug‘atida"],
           ["Etimologik lug‘at so‘zlarning kelib chiqishini ko‘rsatadi."],
           124, "kelib chiqishi ko‘rsatiladigan etimologik"),
        ch("«Xumpar» qaysi hayvonning bolasi?",
           ["mushukning", "tuyaning", "otning", "eshakning"],
           ["O‘zbek xalqi mushukning bolasini xumpar deb atagan."],
           115, "xalqi mushukning bolasini xumpar deb atagan"),
        ch("«Bo‘taloq» qaysi hayvonning bolasi?",
           ["tuyaning", "qo‘yning", "sigirning", "echkining"],
           ["Tuyaning yangi tug‘ilgan bolasi bo‘taloq deyiladi."],
           115, "Tuyaning yangi tug‘ilgan bolasi shunday ataladi"),
        ch("Qulun biroz katta bo‘lgach nima deyiladi?",
           ["toychoq", "tana", "bo‘ta", "qo‘zi"],
           ["Qulun biroz katta bo‘lgach, toychoq bo‘ladi."],
           116, "Qulun biroz katta bo‘lgach, toychoq bo‘ladi"),
        ch("«Qo‘zichoq» so‘zidagi -choq qo‘shimchasi qanday ma’noni bildiradi?",
           ["kichkina", "katta", "ko‘p", "chiroyli"],
           ["-choq qo‘shimchasi «kichkina» degan ma’noni bildiradi."],
           115, "Qo‘yning yangi tug‘ilgan bolasi. Bu so‘zdagi -choq qo‘shimchasi"),
        ch("«Sabr qilsang, tuyaning yukini … ko‘tarar.» Maqoldagi bo‘sh o‘ringa qaysi so‘z mos?",
           ["bo‘ta", "qulun", "uloq", "xumpar"],
           ["Tuyaning bolasi — bo‘ta."],
           118, "Sabr qilsang, tuyaning yukini"),
        ch("«Do‘lma» so‘zi qaysi so‘zlardan kelib chiqqan?",
           ["to‘lmoq, to‘ldirmoq", "do‘l, do‘lga", "dumaloq", "dimlamoq"],
           ["Do‘lma — to‘l so‘ziga -ma qo‘shilib yasalgan."],
           138, "Do‘lma so‘zi asli to‘lmoq, to‘ldirmoq so‘zlaridan kelib chiqqan", fig="p138-dolma"),
        ch("«Shashlik» so‘zi avval qanday shaklda bo‘lgan?",
           ["shishlik", "shashqa", "kabob", "shashka"],
           ["Hozirgi shashlik so‘zi avval shishlik shaklida bo‘lgan."],
           141, "Hozirgi shashlik so‘zi avval shishlik shaklida bo‘lgan", fig="p141-shashlik"),
        ch("Manti o‘zbek oshxonasiga qaysi oshxonadan o‘tgan?",
           ["xitoy oshxonasidan", "fors oshxonasidan", "arab oshxonasidan", "rus oshxonasidan"],
           ["Manti o‘zbek oshxonasiga xitoy oshxonasidan o‘tgan."],
           141, "O‘zbek oshxonasiga xitoy oshxonasidan o‘tgan", fig="p141-manti"),
        ch("«Ulug‘nor» nomi nimani anglatadi?",
           ["katta anhor", "katta anor", "ulug‘ shahar", "tegirmon boshi"],
           ["nor — arabcha nahr (daryo, anhor) so‘zining o‘zgargan shakli: Ulug‘nor — katta anhor."],
           132, "Ulug‘nor ulug‘ nahr, ya‘ni katta anhor demakdir"),
    ],
)

# 22 ─ Istak gap
lesson(
    "Istak gap",
    cards=[
        rule("Istak gapning ikki belgisi",
             "**Istak gaplar** ikki muhim belgiga ega: 1) **istak-xohishni** bildiradi; 2) gap kesimi **-sa** "
             "qo‘shimchasini oladi. Masalan: Qani edi katta kutubxonam bo‘lsa.",
             130, "Istak gaplar ikki muhim belgiga ega"),
        rule("Ikkala talab shart",
             "Istak gap bo‘lishi uchun **ikki talab ham bajarilishi shart**. «Uyga qaytishni istayman» gapida -sa yo‘q, "
             "«Kelsa, meni chaqiringlar» gapida istak mazmuni yo‘q — ular istak gap emas. Istak gaplar oxiriga "
             "**nuqta** qo‘yiladi.",
             130, "Istak gap bo‘lishi uchun yuqoridagi ikki talab bajarilishi shart"),
        card("Istak gaplarga misollar",
             "Koshki shu kunlarni ko‘rmasam edi. Qaniydi hozir bir lagan osh bo‘lsa. Zora biz tomonlarga ham qor "
             "yog‘ib qolsa. Bu gaplarda qani edi, qaniydi, koshki, zora so‘zlari ham istakni kuchaytiradi.",
             131, "Qaniydi hozir bir lagan osh bo‘lsa"),
        card("Istak gapga aylantiramiz",
             "«Bugun jamoamiz yutarmikan?» — «Qani edi bugun jamoamiz yutsa.» Fe’lga -sa qo‘shiladi, gap oxiriga "
             "nuqta qo‘yiladi.",
             131, "Berilgan gaplarni istak gapga aylantirib yozing"),
    ],
    examples=[
        ex("So‘roq gapdan istak gapga",
           "«Bugun jamoamiz yutarmikan?» gapini istak gapga aylantiring.",
           ["Istak-xohishni bildiramiz: qani edi.", "Kesimga -sa qo‘shamiz: yutsa. Oxiriga nuqta qo‘yamiz."],
           "Qani edi bugun jamoamiz yutsa.", 131, "Qani edi bugun jamoamiz yutsa"),
    ],
    qs=[
        ch("Istak gapning belgilari qaysilar?",
           ["istak-xohishni bildiradi va kesimi -sa qo‘shimchasini oladi", "so‘roq so‘zi va so‘roq belgisi bor",
            "buyruq-iltimosni bildiradi", "faqat undov belgisi bilan tugaydi"],
           ["Istak gap istak-xohishni bildiradi, kesimi -sa qo‘shimchasini oladi."],
           130, "Gap kesimi -sa qo‘shimchasini oladi"),
        ch("Istak gaplar oxiriga qaysi belgi qo‘yiladi?",
           ["nuqta", "so‘roq belgisi", "vergul", "ikki nuqta"],
           ["Istak gaplar oxiriga nuqta qo‘yiladi."],
           130, "Istak gaplar oxiriga nuqta qo‘yiladi"),
        ch("Qaysi gap istak gap?",
           ["Qaniydi hozir bir lagan osh bo‘lsa.", "Kelasi yili Qatarga sayohat qilmoqchimiz.",
            "Nahotki sen meni sotgan bo‘lsang?", "Istagim shu: doim kulib, xursand bo‘lib yuring."],
           ["Istak bor va kesimda -sa bor: bo‘lsa."],
           131, "Qaniydi hozir bir lagan osh bo‘lsa"),
        ch("Qaysi gap istak gap?",
           ["Zora biz tomonlarga ham qor yog‘ib qolsa.", "Kelsa, meni chaqiringlar.",
            "Uyga qaytishni istayman.", "Havo sovishini kutamiz-da endi."],
           ["Istak-xohish bor va kesim -sa oladi: qolsa."],
           131, "Zora biz tomonlarga ham qor yog‘ib qolsa"),
        ch("«Uyga qaytishni istayman.» nega istak gap hisoblanmaydi?",
           ["kesimida -sa yo‘q", "istak mazmuni yo‘q", "oxirida nuqta bor", "gapda ega yo‘q"],
           ["Istak bor, lekin kesimda -sa qo‘shimchasi yo‘q."],
           130, "gapining kesimida -sa yo‘qligi uchun"),
        ch("«Kelsa, meni chaqiringlar.» nega istak gap hisoblanmaydi?",
           ["istak mazmuni yo‘q", "kesimida -sa yo‘q", "so‘roq belgisi yo‘q", "u juda qisqa"],
           ["-sa bor, ammo gap istak-xohishni bildirmaydi."],
           130, "gapida esa istak mazmuni bo‘lmagani uchun"),
        ch("«Nahotki sen meni sotgan bo‘lsang?» gapi istak gapmi?",
           ["yo‘q, bu so‘roq gap", "ha, bu istak gap", "ha, chunki -sa bor"],
           ["-sa bo‘lsa ham, gap istakni emas, ajablanib so‘rashni bildiradi va so‘roq belgisi bilan tugaydi."],
           131, "Nahotki sen meni sotgan bo‘lsang"),
        ch("«Koshki shu kunlarni ko‘rmasam edi.» gapi qanday gap?",
           ["istak gap", "so‘roq gap", "buyruq gap"],
           ["Istak-xohish bor, kesim -sa oladi: ko‘rmasam edi."],
           131, "Koshki shu kunlarni ko‘rmasam edi"),
        txt("«Havo sovishini kutamiz-da endi.» gapini «Qani edi» so‘zlari bilan istak gapga aylantiring.",
            "Qani edi havo sovisa.",
            ["Kesimga -sa qo‘shamiz: Qani edi havo sovisa."],
            131, "Havo sovishini kutamiz-da endi", accept=["Qaniydi havo sovisa."], variant=True),
        ch("Istak gap bo‘lishi uchun nima shart?",
           ["ikkala belgi ham bo‘lishi", "faqat -sa qo‘shimchasi", "faqat istak mazmuni", "faqat «qani edi» so‘zi"],
           ["Istak gap bo‘lishi uchun ikki talab ham bajarilishi shart."],
           130, "Istak gap bo‘lishi uchun yuqoridagi ikki talab bajarilishi shart"),
    ],
)

# 23 ─ Joy nomlari imlosi va manzil
lesson(
    "Joy nomlari imlosi va manzil yozish",
    figures=[xatjild, joy_xato],
    cards=[
        rule("Joy nomlarida bosh va kichik harf",
             "**Joy nomlari** imlosida viloyati, shahri, tumani, qishlog‘i, okeani, daryosi kabi so‘zlar **kichik "
             "harfda**, davlat nomi yonida kelgan Respublikasi, Qirolligi kabi so‘zlar esa **bosh harfda** yoziladi. "
             "Masalan: Navoiy viloyati, Navbahor tumani, O‘zbekiston Respublikasi, Ispaniya Qirolligi.",
             136, "kabi so‘zlar kichik harfda, davlat nomi yonida kelgan respublikasi, qirolligi"),
        rule("Bir necha so‘zli joy nomlari",
             "1) Ikkinchi qismi **atoqli ot** bo‘lsa — ajratib, har bir qismi bosh harf bilan: Katta Farg‘ona, Quyi "
             "Chirchiq. 2) Ikkinchi qismi **turdosh ot** bo‘lsa — qo‘shib: Surxondaryo, Yangiyo‘l. 3) **Materik, "
             "davlat, mintaqa** nomi bo‘lsa — ajratib, har bir qism bosh harf bilan: Janubiy Amerika, Markaziy Osiyo.",
             136, "Agar ikkinchi qismi atoqli ot bo‘lsa, ajratib, har bir qismi bosh harf bilan boshlanadi"),
        rule("Manzil yozish",
             "**Manzil** yozishda hududlar **kichrayib borish tartibida** ko‘rsatiladi: Toshkent shahri, Olmazor "
             "tumani, Sag‘bon ko‘chasi, 21-uy. Ko‘p qavatli uyda xonadon ham ko‘rsatiladi: 220-uy, 31-xonadon.",
             135, "Manzil yozishda hududlar kichrayib borish tartibida"),
        card("Xatjild",
             "Xatjild ustiga jo‘natuvchining ism-familiyasi, manzili va indeksi hamda qabul qiluvchining "
             "ism-familiyasi, manzili va indeksi yoziladi. Pochta markasi yopishtiriladi.",
             135, "Xatjildning tuzilishiga diqqat qiling", fig="p135-xatjild"),
        card("Xatolarni topamiz",
             "Zomin Shahri, Yaqin sharq, Turkiya respublikasi, Hind Okeani — bu yozuvlarda xato bor. "
             "Qoidaga qarab to‘g‘rilang.",
             136, "Joy nomlaridagi xatolarni to‘g‘rilab yozing", fig="p136-joy-nomlari"),
    ],
    examples=[
        ex("Xatoni tuzatamiz",
           "«Norin Daryosi» yozuvini to‘g‘rilang.",
           ["Norin — atoqli ot, bosh harf bilan.", "daryosi so‘zi kichik harf bilan yoziladi."],
           "Norin daryosi", 136, "okeani, daryosi kabi so‘zlar kichik harfda"),
    ],
    qs=[
        ch("Joy nomlaridagi viloyati, shahri, tumani kabi so‘zlar qanday yoziladi?",
           ["kichik harfda", "bosh harfda", "qo‘shtirnoqda", "qisqartirib"],
           ["viloyati, shahri, tumani kabi so‘zlar kichik harfda yoziladi."],
           136, "imlosida viloyati, shahri, tumani, qishlog‘i, okeani, daryosi"),
        ch("Davlat nomi yonidagi «Respublikasi», «Qirolligi» so‘zlari qanday yoziladi?",
           ["bosh harfda", "kichik harfda", "qo‘shtirnoqda"],
           ["Davlat nomi yonidagi Respublikasi, Qirolligi bosh harfda yoziladi."],
           136, "davlat nomi yonida kelgan respublikasi, qirolligi kabi so‘zlar esa bosh harfda yoziladi"),
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["Turkiya Respublikasi", "Turkiya respublikasi", "turkiya Respublikasi"],
           ["Davlat nomi yonidagi Respublikasi bosh harf bilan yoziladi."],
           136, "O‘zbekiston Respublikasi, Ispaniya Qirolligi", fig="p136-joy-nomlari"),
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["Zomin shahri", "Zomin Shahri", "zomin shahri"],
           ["shahri so‘zi kichik harf bilan yoziladi."],
           136, "Masalan: Navoiy viloyati, Navbahor tumani", fig="p136-joy-nomlari"),
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["Hind okeani", "Hind Okeani", "hind okeani"],
           ["okeani so‘zi kichik harf bilan yoziladi."],
           136, "okeani, daryosi kabi so‘zlar kichik harfda", fig="p136-joy-nomlari"),
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["Yaqin Sharq", "Yaqin sharq", "yaqin Sharq"],
           ["Mintaqa nomi — ajratib, har bir qism bosh harf bilan."],
           136, "Agar materik, davlat, mintaqa kabilar nomi bo‘lsa", fig="p136-joy-nomlari"),
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["Quyi Chirchiq tumani", "Quyichirchiq tumani", "quyi Chirchiq tumani"],
           ["Ikkinchi qismi atoqli ot (Chirchiq) — ajratib, har biri bosh harf bilan."],
           136, "Katta Farg‘ona (kanal), Quyi Chirchiq (tuman)"),
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["Yangiyo‘l tumani", "Yangi Yo‘l tumani", "Yangi yo‘l tumani"],
           ["Ikkinchi qismi turdosh ot (yo‘l) — qismlar qo‘shib yoziladi."],
           136, "Surxondaryo (viloyat), Yangiyo‘l (tuman)"),
        ch("Manzil yozishda hududlar qanday tartibda ko‘rsatiladi?",
           ["kichrayib borish tartibida", "kattalashib borish tartibida", "alifbo tartibida", "ixtiyoriy"],
           ["Manzil yozishda hududlar kichrayib borish tartibida ko‘rsatiladi."],
           135, "Manzil yozishda hududlar kichrayib borish tartibida"),
        ch("Qaysi manzil to‘g‘ri tartibda yozilgan?",
           ["Toshkent shahri, Olmazor tumani, Sag‘bon ko‘chasi, 21-uy",
            "21-uy, Sag‘bon ko‘chasi, Olmazor tumani, Toshkent shahri",
            "Olmazor tumani, 21-uy, Toshkent shahri, Sag‘bon ko‘chasi"],
           ["Kattadan kichikka: shahar → tuman → ko‘cha → uy."],
           135, "Masalan: Toshkent shahri Olmazortumani"),
    ],
)

sys.exit(finish())
