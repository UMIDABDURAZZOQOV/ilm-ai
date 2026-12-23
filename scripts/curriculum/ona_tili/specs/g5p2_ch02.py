"""Ona tili 5-sinf, 2-qism, 2-bob: San’at (PDF 35–61)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 2, "San’at", "grade5/g5p2-ch02-sanat.json", first=7)

D = "ona-tili-5-p2/"
sanat_turlari = pic(D + "p036-sanat-turlari.webp", 36, "1")
vakillar = pic(D + "p037-sanat-rasmlari.webp", 37, "36,296,398,505", raw=True)
dorboz = pic(D + "p038-dorboz.webp", 38, "1")
quyon = pic(D + "p038-kozboyloqchi.webp", 38, "2")
pufak = pic(D + "p038-pufak-hayvon.webp", 38, "281,435,368,518", raw=True)
qogirchoq1 = pic(D + "p039-qogirchoq-teatri.webp", 39, "1")
qogirchoq2 = pic(D + "p039-qolqop-qogirchoq.webp", 39, "2")
soz_qidirish = pic(D + "p040-soz-qidirish.webp", 40, "115,205,300,383", raw=True)
sahna = pic(D + "p040-sahnalashtirish.webp", 40, "25,432,385,555", raw=True)
ketma = pic(D + "p042-ketma-ketlik.webp", 42, "1")
xh_juft = pic(D + "p042-x-h-juftlar.webp", 42, "40,390,390,475", raw=True)
xh_jadval = pic(D + "p043-x-h-jadval.webp", 43, "77,210,343,370", raw=True)
umr = pic(D + "p046-umr-qismlari.webp", 46, "118,222,290,330", raw=True)
paronimlar = pic(D + "p047-paronimlar.webp", 47, "42,448,400,553", raw=True)
paronim_izoh = pic(D + "p048-paronim-izoh.webp", 48, "55,195,360,314", raw=True)
paronim_juft = pic(D + "p048-paronim-juftlar.webp", 48, "55,370,360,400", raw=True)
z_s = pic(D + "p048-z-yoki-s.webp", 48, "1")
soz_gap = pic(D + "p049-soz-gap.webp", 49, "42,218,400,292", raw=True)
harf = pic(D + "p049-harf-toldiring.webp", 49, "50,345,395,392", raw=True)
bastakor_sif = pic(D + "p053-bastakor-sifatlari.webp", 53, "40,95,400,312", raw=True)
bulutcha = pic(D + "p053-bulutcha.webp", 53, "42,445,405,558", raw=True)
olma = pic(D + "p054-olma.webp", 54, "1")
soz_chip = pic(D + "p054-berilgan-sozlar.webp", 54, "2")
sher = pic(D + "p054-sher-sichqon.webp", 54, "32,428,420,562", raw=True)
birikmalar = pic(D + "p055-birikmalar.webp", 55, "52,55,408,112", raw=True)
kulol = pic(D + "p055-kulolchilik-sozlari.webp", 55, "52,302,408,433", raw=True)
video = pic(D + "p056-videolavha.webp", 56, "2")
imlo = pic(D + "p057-imlo.webp", 57, "48,245,410,292", raw=True)
yasama_rasm = pic(D + "p057-yasama-soz.webp", 57, "1")
tuz = pic(D + "p058-yasama-soz-2.webp", 58, "42,52,380,142", raw=True)
tub_yasama = pic(D + "p058-tub-yasama.webp", 58, "118,248,282,286", raw=True)
cholgu = pic(D + "p058-cholgular.webp", 58, "48,325,350,400", raw=True)
fil = pic(D + "p060-fil.webp", 60, "1")
rasm = pic(D + "p060-rasm.webp", 60, "2")
doira = pic(D + "p061-doira.webp", 61, "1")

# 7 ─ X va H
lesson(
    "X va H harflarining imlosi",
    figures=[xh_jadval, xh_juft, sanat_turlari, vakillar, dorboz, quyon, pufak, ketma, qogirchoq1, qogirchoq2,
             sahna, soz_qidirish],
    cards=[
        rule("X va H",
             "**X** tovushi og‘izda (kichik tilda), **h** esa bo‘g‘izda hosil bo‘ladi. Bir bo‘g‘inda **e** unlisidan "
             "keyin ko‘pincha **h** keladi: meh-mon, deh-qon, eh-tirom, sehr, cheh-ra. Bir bo‘g‘inda **i** unlisidan "
             "keyin ko‘pincha **x** keladi: ixtiyor, ixlos, ixtiro, ixcham, mix.",
             43, "X tovushi og‘izda (kichik tilda), h esa bo‘g‘izda hosil bo‘ladi", figs=["p043-x-h-jadval", "p042-x-h-juftlar"]),
        card("San’at va san’atkorlar",
             "Baxshi dostonlar kuylaydi, kulol loydan buyumlar yasaydi, adib badiiy asar yozadi, gilamdo‘z gilam "
             "to‘qiydi, bastakor musiqa bastalaydi, musavvir rasm chizadi, aktyor rol ijro etadi, dirijyor musiqiy "
             "asar ijrosi uyg‘unligini ta’minlaydi. Cholg‘ular to‘g‘ri yoziladi: **rubob, pianino, do‘mbira**.",
             37, "musiqiy asar ijrosi uyg‘unligini ta‘minlaydi", figs=["p036-sanat-turlari", "p037-sanat-rasmlari"]),
        card("«Qiziqarli tomoshalar»: sirk",
             "Sirk ko‘pincha yumaloq arena va baland gumbazli binoda joylashadi. Akrobatlar ingichka sim ustida "
             "yuradi, jonglyorlar shar, gurzi va halqalarni uloqtirib tutadi, masxarabozlar hammani kuldiradi va "
             "pufaklardan hayvon shakllarini yasaydi.",
             38, "Sirk ko‘p hollarda yumaloq arena va baland gumbazli binoda joylashadi",
             figs=["p038-dorboz", "p038-kozboyloqchi", "p038-pufak-hayvon", "p042-ketma-ketlik"]),
        card("«Qiziqarli tomoshalar»: teatr",
             "Ilgari teatr aktyorlari niqob taqqan: niqob qahramonning rahmdil yoki jahldor ekanini bildirgan. "
             "Qo‘g‘irchoq teatrida qo‘g‘irchoqlar bosh qahramon. **Soyalar teatri**da faqat chiroq, parda va qo‘llar "
             "kerak bo‘ladi.",
             39, "Bunday teatrlar soyalar teatri deyiladi", figs=["p039-qogirchoq-teatri", "p039-qolqop-qogirchoq"]),
        card("Sahna ortidagilar",
             "Teatrda rejissyor rollarni taqsimlab, repetitsiya o‘tkazadi; rassom sahna bezaklari va liboslarni "
             "chizadi; liboschi kiyim tikadi; grimchi aktyor qiyofasini o‘zgartiradi. Asarni sahnalashtirishda "
             "yozuvchi, chiroqchi va bastakor ham ishtirok etadi.",
             38, "Rejissyor rollarni taqsimlab, repetitsiya o‘tkazadi",
             figs=["p040-sahnalashtirish", "p040-soz-qidirish"]),
    ],
    examples=[
        ex("E dan keyin h",
           "«me...mon» so‘zida nuqtalar o‘rniga qaysi harf yoziladi?",
           ["Bo‘g‘inlarga ajratamiz: meh-mon.", "Bir bo‘g‘inda e unlisidan keyin ko‘pincha h keladi."],
           "mehmon", 43, "meh-mon, deh-qon"),
        ex("I dan keyin x",
           "«i...tiro» so‘zida nuqtalar o‘rniga qaysi harf yoziladi?",
           ["Birinchi bo‘g‘in: ix-.", "Bir bo‘g‘inda i unlisidan keyin ko‘pincha x keladi."],
           "ixtiro", 43, "ixtiyor, ixlos, ixtiro, ixcham"),
    ],
    qs=[
        ch("X tovushi qayerda hosil bo‘ladi?",
           ["og‘izda (kichik tilda)", "bo‘g‘izda", "lablarda", "burunda"],
           ["X og‘izda, kichik tilda hosil bo‘ladi; h esa bo‘g‘izda."],
           43, "X tovushi og‘izda (kichik tilda)"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["hodisa", "xodisa", "hodiza"],
           ["To‘g‘ri yozilishi: hodisa."],
           43, "xodisa hodisa", fig="p043-x-h-jadval"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["harakat", "xarakat", "harakad"],
           ["To‘g‘ri yozilishi: harakat."],
           43, "harakat xarakat"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["maxsus", "mahsus", "maxsuz"],
           ["To‘g‘ri yozilishi: maxsus."],
           43, "mahsus maxsus"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["xilma-xil", "hilma-hil", "xilma-hil"],
           ["To‘g‘ri yozilishi: xilma-xil."],
           43, "hilma-hil xilma-xil"),
        txt("Nuqtalar o‘rniga x yoki h qo‘yib, so‘zni to‘liq yozing: «me...nat».",
            "mehnat", ["Bir bo‘g‘inda e dan keyin h keladi: meh-nat."],
            43, "mehnat mexnat", variant=True),
        txt("Nuqtalar o‘rniga x yoki h qo‘yib, so‘zni to‘liq yozing: «sha...s».",
            "shaxs", ["To‘g‘ri yozilishi: shaxs."],
            43, "San‘at asarida sha", variant=True),
        ch("Sirkda shar, gurzi va halqalarni uloqtirib tutadigan artist kim?",
           ["jonglyor", "grimchi", "liboschi", "rejissyor"],
           ["Jonglyorlar epchillik bilan turli buyumlarni uloqtirib, tutishadi."],
           38, "Jonglyorlar epchillik bilan turli buyumlar"),
        ch("Teatrda rollarni taqsimlab, repetitsiya o‘tkazadigan kim?",
           ["rejissyor", "rassom", "liboschi", "grimchi"],
           ["Rejissyor rollarni taqsimlab, repetitsiya o‘tkazadi."],
           38, "Rejissyor rollarni taqsimlab, repetitsiya o‘tkazadi"),
        ch("Faqat chiroq, parda va qo‘llar kerak bo‘ladigan teatr qaysi?",
           ["soyalar teatri", "qo‘g‘irchoq teatri", "sirk", "opera"],
           ["Soyalar teatrida faqat chiroq, parda va qo‘llar kerak."],
           39, "Bunda faqat chiroq, parda va qo‘llar kerak bo‘ladi"),
    ],
)

# 8 ─ Paronimlar
lesson(
    "Paronimlar",
    figures=[paronimlar, paronim_izoh, paronim_juft, umr],
    cards=[
        rule("Paronimlar",
             "**Paronimlar** — talaffuzi bir xil yoki bir-biriga yaqin, ammo har xil ma’no anglatadigan so‘zlar. "
             "Masalan: **asir** (tutqun) — **asr** (yuz yil); **yonilg‘i** (benzin, neft kabi yonadigan suyuqlik) — "
             "**yoqilg‘i** (ko‘mir, o‘tin kabi yoqiladigan ashyo).",
             48, "talaffuzi bir xil yoki bir-biriga yaqin, ammo har xil ma‘no anglatadigan so‘zlar"),
        card("Paronim juftlar",
             "**amr** — buyruq, **amir** — hukmdor; **adib** — yozuvchi, **adip** — to‘n mag‘zi; **burj** — 12 ta "
             "yulduz turkumi, **burch** — mas’uliyat; **ganch** — qurilish materiali, **ganj** — boylik; **azim** — "
             "ulkan, **azm** — qaror qilmoq; **tanbur** — cholg‘u asbobi, **tambur** — vagon bo‘lmasi.",
             47, "ganch - ganj qurilish materiali boylik", fig="p047-paronimlar"),
        card("Shoh yoki shox?",
             "**shoh** — hukmdor, **shox** — daraxt qismi; **sher** — yirtqich hayvon, **she’r** — qofiyali asar; "
             "**yod** — es, xotira, **yot** — begona. Bunday so‘zlarni aniq talaffuz qilish kerak.",
             48, "shoh daraxt qismi shox", fig="p048-paronim-izoh"),
        card("surat — sur’at",
             "**surat** — rasm, **sur’at** — tezlik; **qars** — qarsak ovozi, **qarz** — qaytarib berilishi kerak "
             "bo‘lgan narsa. Har ikki ma’no asosida alohida gap tuzib ko‘ring.",
             48, "surat - sur‘at sava - sa‘va qars - qarz", fig="p048-paronim-juftlar"),
        card("«Sehrli qalpoqcham bo‘lsaydi…» (intervyu)",
             "Suhbatdosh bolalikni inson umrining eng qiziq, qaynoq voqealarga boy, **eng katta baxt yashiringan "
             "davri** deydi. Bolaligida «Sehrli qalpoqcha» asarini yoqtirgan, keyin uning filmida rol ijro etgan. "
             "Avval aktyor bo‘lishni orzu qilgan, so‘ng rejissyorlik fakultetida o‘qigan.",
             44, "eng katta baxt yashiringan davri bu bolalik davri ekan", fig="p046-umr-qismlari"),
        card("Intervyudagi so‘zlar",
             "**palla** — muayyan vaqt; **ravona bo‘lmoq** — biror tomonga yo‘l olmoq, jo‘namoq; **hamon** — anchadan "
             "beri, hozirgacha; **havas** — rag‘bat, qiziqish; **tahsil olmoq** — o‘qish, bilim olish; **xulq** — "
             "kishining fe’l-atvori.",
             45, "biror tomonga yo‘l olmoq, jo‘namoq"),
    ],
    examples=[
        ex("Burj yoki burch?",
           "«Har bir farzandning ota-onasi oldida ... bor» gapiga qaysi so‘z mos: burj yoki burch?",
           ["burj — 12 ta yulduz turkumi.", "burch — mas’uliyat.", "Gapda mas’uliyat haqida gap boryapti."],
           "burch", 47, "burj - burch 12 ta yulduz turkumi mas‘uliyat"),
    ],
    qs=[
        ch("Paronimlar qanday so‘zlar?",
           ["talaffuzi bir xil yoki yaqin, ammo ma’nosi har xil so‘zlar", "ma’nosi bir xil, talaffuzi har xil so‘zlar",
            "qarama-qarshi ma’noli so‘zlar", "faqat bir ma’noli so‘zlar"],
           ["Paronimlar — talaffuzi yaqin, ma’nosi har xil so‘zlar."],
           48, "talaffuzi bir xil yoki bir-biriga yaqin, ammo har xil ma‘no"),
        ch("«asr» so‘zi nimani bildiradi?",
           ["yuz yil", "tutqun", "buyruq", "boylik"],
           ["asir — tutqun, asr — yuz yil."],
           48, "asir (tutqun) - asr (yuz yil)"),
        ch("Ko‘mir, o‘tin kabi yoqiladigan ashyo qanday ataladi?",
           ["yoqilg‘i", "yonilg‘i", "yorug‘lik"],
           ["yoqilg‘i — ko‘mir, o‘tin kabi yoqiladigan ashyo."],
           48, "ko‘mir, o‘tin kabi yoqiladigan ashyo"),
        ch("«ganj» so‘zining ma’nosi qaysi?",
           ["boylik", "qurilish materiali", "ulkan", "cholg‘u asbobi"],
           ["ganch — qurilish materiali, ganj — boylik."],
           47, "ganch - ganj qurilish materiali boylik"),
        ch("«Daraxt qismi» ma’nosi qaysi so‘zga tegishli?",
           ["shox", "shoh", "shon"],
           ["shox — daraxt qismi, shoh — hukmdor."],
           48, "shoh daraxt qismi shox", fig="p048-paronim-izoh"),
        ch("«Qofiyali asar» ma’nosi qaysi so‘zga tegishli?",
           ["she’r", "sher", "shar"],
           ["she’r — qofiyali asar, sher — yirtqich hayvon."],
           48, "sher qofiyali asar she‘r"),
        ch("«tambur» so‘zi nimani bildiradi?",
           ["vagon bo‘lmasi", "cholg‘u asbobi", "yozuvchi", "hukmdor"],
           ["tanbur — cholg‘u asbobi, tambur — vagon bo‘lmasi."],
           47, "tanbur-tambur cholg‘u asbobi vagon bo‘lmasi"),
        ch("Intervyuga ko‘ra, suhbatdosh rejissyor bo‘lishdan oldin kim bo‘lishni orzu qilgan?",
           ["aktyor", "bastakor", "rassom", "jurnalist"],
           ["«Rejissyor bo‘lishdan oldin aktyor bo‘lishni orzu qilganman.»"],
           45, "Rejissyor bo‘lishdan oldin aktyor bo‘lishni orzu qilganman"),
        ch("Suhbatdosh maktabda qaysi fanga ko‘proq qiziqqan?",
           ["tarix", "matematika", "musiqa", "adabiyot"],
           ["«Tarix faniga qiziqishim kuchli edi.»"],
           44, "tarix faniga qiziqishim kuchli edi"),
        ch("«hamon» so‘zining ma’nosi qaysi?",
           ["anchadan beri, hozirgacha", "muayyan vaqt", "o‘qish, bilim olish", "kishining fe’l-atvori"],
           ["hamon — anchadan beri, hozirgacha."],
           45, "anchadan beri, hozirgacha"),
    ],
)

# 9 ─ Z va S, tutuq belgisi
lesson(
    "Z va S harflari, tutuq belgisi",
    figures=[z_s, soz_gap, harf],
    cards=[
        rule("Z yoki S?",
             "**Z** tovushi ayrim so‘zlarda **s** deb aytilsa ham, **z** yoziladi. Masalan: ischil emas, **izchil**; "
             "yussiz emas, **yuzsiz**.",
             49, "Z tovushi ayrim so‘zlarda s deb aytilsa ham, z yoziladi", figs=["p048-z-yoki-s", "p049-soz-gap"]),
        rule("Tutuq belgisi",
             "**Sh, ch** va **ng** — harflar birikmasi. **S** va **h** harflari yonma-yon kelib, alohida tovushlarni "
             "ifodalaganda ular orasiga **tutuq belgisi (’)** qo‘yiladi: **Is’hoq** (ism), **as’hob** (suhbatdoshlar).",
             49, "Sh, ch va ng harflar birikmasidir", fig="p049-harf-toldiring"),
        card("Maqollar",
             "Zehn qo‘ysang bilimga, ilm tomar dilingga. Chechanning tili — chevarning qo‘li. Ota kasbi — davlat "
             "kasbi. Uchishga qanot kerak, o‘qishga — toqat. Maqollarda z, s, sh, ch tovushlarining aytilishi va "
             "yozilishiga e’tibor bering.",
             50, "Chechanning tili - Chevarning qo‘li"),
        card("«Bastakor» (Po‘lat Mo‘min)",
             "Bastakor she’rni o‘qib, mag‘zini chaqadi, ilhom bilan yoqimli kuy izlaydi, uni notaga ko‘chiradi. "
             "«O‘qish, o‘rganish kerak, Charchash, o‘rtanish kerak». Ustozlar: «Qo‘shiq — ko‘ngil uchun zo‘r oziq».",
             50, "Izlayman yoqimli kuy"),
        card("She’rdagi iboralar",
             "**mag‘zini chaqmoq** — mazmunini chuqur tushunmoq; **ijod gashtini surmoq** — ijoddan zavqlanmoq; "
             "**cho‘qqiga intilmoq** — yuksak maqsad sari harakat qilmoq; **ko‘ngilga oziq bo‘lmoq** — ko‘ngilni "
             "quvontirmoq.",
             51, "Ijod gashtini surmoq Cho‘qqiga intilmoq"),
        card("Paronimlar lug‘ati",
             "**qism** — butunning tarkibi, bo‘lagi; **qisim** — kaft orasiga olingan narsa miqdori. Shu namunada "
             "o‘zingiz ham paronimlar lug‘atini tuzing.",
             50, "qism - butunning tarkibi, bo‘lagi"),
    ],
    examples=[
        ex("Izchil",
           "«i...chil» so‘zida z yoki s yoziladimi?",
           ["Talaffuzda s eshitiladi: ischil.", "Qoida: z ayrim so‘zlarda s deb aytilsa ham z yoziladi."],
           "izchil", 49, "ischil emas, izchil"),
        ex("Is’hoq",
           "«Is-hoq» ismi qanday yoziladi?",
           ["s va h bu yerda alohida tovushlar: Is-hoq.", "Ular orasiga tutuq belgisi qo‘yiladi."],
           "Is’hoq", 49, "Masalan: Is‘hoq (ism)"),
    ],
    qs=[
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["izchil", "ischil", "izchill"],
           ["ischil emas, izchil."],
           49, "ischil emas, izchil"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["yuzsiz", "yussiz", "yuzziz"],
           ["yussiz emas, yuzsiz."],
           49, "yussiz emas, yuzsiz"),
        ch("«Tuz solinmagan» ma’nosidagi so‘z qanday yoziladi?",
           ["tuzsiz", "tussiz", "tuzziz"],
           ["tuz + siz = tuzsiz: z s deb aytilsa ham z yoziladi."],
           49, "izsiz faraz tuzsiz"),
        ch("Qaysi so‘zda s va h orasiga tutuq belgisi qo‘yiladi?",
           ["as’hob (suhbatdoshlar)", "shahar", "ishchi", "kitob"],
           ["as’hob — s va h alohida tovushlar, orasiga tutuq belgisi qo‘yiladi."],
           49, "as‘hob (suhbatdoshlar)"),
        ch("Sh, ch va ng nima?",
           ["harflar birikmasi", "bitta unli harf", "tutuq belgisi", "bo‘g‘in"],
           ["Sh, ch va ng — harflar birikmasi."],
           49, "Sh, ch va ng harflar birikmasidir"),
        ch("Maqolni to‘ldiring: «Uchishga qanot kerak, o‘qishga — ...»",
           ["toqat", "qanot", "quvvat", "ovoz"],
           ["Uchishga qanot kerak, o‘qishga — toqat."],
           50, "Uchishga qanot kerak"),
        ch("Maqolni to‘ldiring: «Ota kasbi — ... kasbi»",
           ["davlat", "oltin", "el", "hunar"],
           ["Ota kasbi — davlat kasbi."],
           50, "Ota kasbi - davlat kasbi"),
        ch("«qisim» so‘zining ma’nosi qaysi?",
           ["kaft orasiga olingan narsa miqdori", "butunning tarkibi, bo‘lagi", "qisqa vaqt", "kichik xona"],
           ["qisim — kaft orasiga olingan narsa miqdori."],
           50, "qisim - kaft orasiga olingan narsa miqdori"),
        ch("«Bastakor» she’rining muallifi kim?",
           ["Po‘lat Mo‘min", "Oybek", "Shukur Xolmirzayev", "Dilshod Rajab"],
           ["She’r oxirida muallif: Po‘lat Mo‘min."],
           51, "Yana kuylar bitarman. Po‘lat Mo‘min"),
        ch("She’rga ko‘ra, ustozlar qo‘shiqni nima deganlar?",
           ["Ko‘ngil uchun zo‘r oziq", "Bir kunlik ermak", "Faqat bolalar o‘yini", "Og‘ir yuk"],
           ["«Qo‘shiq — Ko‘ngil uchun zo‘r oziq»."],
           51, "Ko‘ngil uchun zo‘r oziq"),
    ],
)

# 10 ─ Sifat
lesson(
    "Sifat va uning ma’no guruhlari",
    figures=[bastakor_sif, bulutcha, olma, soz_chip, sher, birikmalar],
    cards=[
        rule("Sifat",
             "**Sifat** turkumidagi so‘zlar shaxs, narsa va joyning **belgisini** bildiradi. **Qanday?**, **qaysi?** "
             "so‘roqlaridan biriga javob bo‘ladi. Masalan: mohir rassom, yoqimli musiqa, qadimiy Buxoro.",
             53, "Sifat turkumidagi so‘zlar shaxs, narsa va joyning belgisini bildiradi",
             fig="p053-bastakor-sifatlari"),
        card("Sifatlarning ma’no guruhlari",
             "**Rang:** sariq, oq, jigarrang, bug‘doyrang, malla. **Ta’m:** sho‘r, nordon, shirin, taxir. "
             "**Xususiyat:** aqlli, ziyrak, nodon, kamtar. **Hajm-o‘lchov:** baland, uzun, past, kichik.",
             53, "sariq, sho‘r, baland, nordon, aqlli", fig="p053-bulutcha"),
        card("Bir narsa — ko‘p belgi",
             "Bitta narsaning turli belgilarini sifatlar bilan aytamiz: shirin olma, qizil olma, yumaloq olma, "
             "katta olma.",
             54, "Rasmga qarang va belgi bildiruvchi so‘zlar", fig="p054-olma"),
        card("Sifatlar matnni jonlantiradi",
             "Oybek cho‘l, kuz, bulutlar va tog‘larni tasvirlaganda sifatlardan foydalanadi. Berilgan so‘zlardan "
             "mosini qo‘yib, matnni to‘ldiring.",
             54, "xayol qanotida go‘yo sahrolar, tog‘lar kezaman", fig="p054-berilgan-sozlar"),
        card("Rasmli hikoya",
             "Rasmlar asosida matn tuzing: ko‘m-ko‘k o‘rmon, azim chinor, o‘rmon qiroli, o‘tkir tishli bahaybat sher, "
             "kichkina sichqon, iltijoli qarash, yashirin tuzoq. Birikmalarning birinchi qismi belgini bildiradi.",
             55, "o‘tkir tishli bahaybat sher", figs=["p054-sher-sichqon", "p055-birikmalar"]),
    ],
    examples=[
        ex("Sifatni topamiz",
           "«yoqimli musiqa» birikmasida sifatni toping.",
           ["So‘roq beramiz: qanday musiqa?", "Javob: yoqimli — bu belgi."],
           "yoqimli", 53, "yoqimli musiqa, qadimiy Buxoro"),
    ],
    qs=[
        ch("Sifat qanday so‘roqlarga javob bo‘ladi?",
           ["qanday?, qaysi?", "kim?, nima?", "nima qildi?", "qayerda?, qachon?"],
           ["Sifat qanday?, qaysi? so‘roqlariga javob bo‘ladi."],
           53, "Qanday?, qaysi? kabi so‘roqlardan biriga javob bo‘ladi"),
        ch("«mohir rassom» birikmasida sifat qaysi?",
           ["mohir", "rassom", "ikkalasi ham"],
           ["Qanday rassom? — mohir."],
           53, "mohir rassom, yoqimli musiqa"),
        ch("Qaysi birikmada sifat joyning belgisini bildiradi?",
           ["qadimiy Buxoro", "yoqimli musiqa", "mohir rassom"],
           ["Buxoro — joy nomi, qadimiy — uning belgisi."],
           53, "yoqimli musiqa, qadimiy Buxoro"),
        ch("Qaysi so‘z ta’m bildiradi?",
           ["nordon", "malla", "ziyrak", "uzun"],
           ["nordon — ta’m bildiradi."],
           53, "nordon, aqlli, uzun, jigarrang"),
        ch("Qaysi so‘z rang bildiradi?",
           ["bug‘doyrang", "taxir", "kamtar", "past"],
           ["bug‘doyrang — rang bildiradi."],
           53, "bug‘doyrang, taxir, malla, kamtar"),
        ch("Qaysi so‘z xususiyat bildiradi?",
           ["ziyrak", "sho‘r", "sariq", "baland"],
           ["ziyrak — insonning xususiyati."],
           53, "ziyrak, shirin, past, oq, nodon"),
        ch("Qaysi so‘z hajm-o‘lchov bildiradi?",
           ["uzun", "shirin", "oq", "aqlli"],
           ["uzun — hajm-o‘lchov bildiradi."],
           53, "Hajm- o‘lchov bildiruvchi"),
        ch("«o‘tkir tishli bahaybat sher» birikmasida «bahaybat» so‘zi nimani bildiradi?",
           ["sherning belgisini", "sherning harakatini", "sherlar sonini", "joyni"],
           ["Qanday sher? — bahaybat: bu belgi."],
           55, "o‘tkir tishli bahaybat sher"),
        ch("«O‘qish, o‘rganish kerak, Charchash, o‘rtanish kerak» parchasi bastakorning qaysi sifatini ko‘rsatadi?",
           ["izlanuvchan", "xushovoz", "dangasa", "sho‘x"],
           ["Kitobdagi namunada bu parcha «izlanuvchan» sifatiga misol."],
           53, "izlanuvchan O‘qish, o‘rganish kerak"),
    ],
)

# 11 ─ Tub va yasama sifatlar
lesson(
    "Tub va yasama sifatlar",
    figures=[yasama_rasm, tuz, tub_yasama, kulol, video, imlo, cholgu, fil, rasm, doira],
    cards=[
        rule("Tub va yasama sifatlar",
             "Sifatlar **tub** (yasalmagan) va **yasama** turlarga bo‘linadi. Masalan: **yashil** (tub), "
             "**iqtidorli** (yasama).",
             57, "Sifatlar tub (yasalmagan) va yasama kabi turlarga bo‘linadi",
             figs=["p057-yasama-soz", "p058-yasama-soz-2"]),
        rule("Yasama sifat qanday hosil bo‘ladi?",
             "1. **So‘zga qo‘shimcha qo‘shib:** oz + g‘in = ozg‘in; ser + suv = sersuv. 2. **So‘zga so‘z qo‘shib:** "
             "ko‘ngil + ochar = ko‘ngilochar; bug‘doy + rang = bug‘doyrang. Yasama sifatlar asosan **qo‘shib** "
             "yoziladi.",
             57, "Yasama sifatlar asosan qo‘shib yoziladi", fig="p058-tub-yasama"),
        card("Kulolchilik",
             "Kulol loydan buyumlar yasaydi. **qormoq** — suyuq, mayda narsalarni bir-biriga aralashtirish; **sopol** — "
             "maxsus loydan yasab, olovda qizdirib tayyorlanadigan mahsulot; **naqshinkor** — naqsh bilan bezatilgan; "
             "**sulola** — bir avloddan tarqalganlar; **meros** — vorisga qoladigan mulk.",
             55, "maxsus loydan yasab, olovda qizdirib tayyorlanadigan",
             figs=["p055-kulolchilik-sozlari", "p056-videolavha"]),
        card("To‘g‘ri yozamiz",
             "**hunarmand** (hunarmant emas), **shakl** (shakil emas), **ustoz** (ustos emas), **naqsh** (naqish emas), "
             "**muhim** (muhum emas), **sopol** (sapol emas), **Samarqand** — bosh harf bilan.",
             57, "hunarmant shakil xos", fig="p057-imlo"),
        card("Matnda tub va yasama sifatlar",
             "Shukur Xolmirzayev matnida: **qizil, sariq, mayin** — tub sifatlar; **mevali** (meva + li), **mevasiz** "
             "(meva + siz), **jozibali** (joziba + li) — yasama sifatlar.",
             58, "Oldimizda mevali va mevasiz daraxtlari"),
        card("Bob yuzasidan takrorlash",
             "Paronimlardan mosini qo‘ying (adl / adil), san’at turlarini (haykaltaroshlik, adabiyot, rassomchilik) "
             "rasmlar bilan moslang, cholg‘u nomlariga sifat qo‘shib birikma tuzing, sifatlarni tub va yasamaga "
             "ajrating.",
             60, "Haykaltaroshlik Adabiyot Rassomchilik",
             figs=["p058-cholgular", "p060-fil", "p060-rasm", "p061-doira"]),
    ],
    examples=[
        ex("Sersuv",
           "«sersuv» sifati qanday yasalgan?",
           ["sersuv = ser + suv.", "So‘zga qo‘shimcha qo‘shilgan."],
           "so‘zga qo‘shimcha qo‘shib (ser + suv)", 57, "ser + suv = sersuv"),
        ex("Ko‘ngilochar",
           "«ko‘ngilochar» sifati qanday yasalgan?",
           ["ko‘ngilochar = ko‘ngil + ochar.", "So‘zga so‘z qo‘shilgan, qo‘shib yoziladi."],
           "so‘zga so‘z qo‘shib (ko‘ngil + ochar)", 57, "ko‘ngil + ochar = ko‘ngilochar"),
    ],
    qs=[
        ch("«yashil» qanday sifat?",
           ["tub", "yasama", "sifat emas"],
           ["yashil — tub (yasalmagan) sifat."],
           57, "yashil (tub), iqtidorli (yasama)"),
        ch("Qaysi sifat so‘zga so‘z qo‘shib yasalgan?",
           ["havorang", "aqlli", "ko‘k", "foydali"],
           ["havorang = havo + rang."],
           61, "ertapishar, tezoqar, havorang"),
        ch("«ozg‘in» sifati qanday hosil bo‘lgan?",
           ["so‘zga qo‘shimcha qo‘shib", "so‘zga so‘z qo‘shib", "yasalmagan"],
           ["oz + g‘in = ozg‘in."],
           57, "oz + g‘in = ozg‘in"),
        ch("«bug‘doyrang» sifati qanday hosil bo‘lgan?",
           ["so‘zga so‘z qo‘shib", "so‘zga qo‘shimcha qo‘shib", "yasalmagan"],
           ["bug‘doy + rang = bug‘doyrang."],
           57, "bug‘doy + rang = bug‘doyrang"),
        ch("Yasama sifatlar asosan qanday yoziladi?",
           ["qo‘shib", "ajratib", "chiziqcha bilan"],
           ["Yasama sifatlar asosan qo‘shib yoziladi."],
           57, "Yasama sifatlar asosan qo‘shib yoziladi"),
        txt("«meva» so‘ziga «-li» qo‘shimchasini qo‘shib yasama sifat hosil qiling.",
            "mevali", ["meva + li = mevali."],
            58, "Oldimizda mevali va mevasiz", variant=True),
        ch("Matndagi «mevasiz» so‘zi qanday sifat?",
           ["yasama (meva + siz)", "tub", "yasama (so‘z + so‘z)"],
           ["mevasiz = meva + siz: qo‘shimcha bilan yasalgan."],
           58, "mevali va mevasiz daraxtlari"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["hunarmand", "hunarmant", "xunarmand"],
           ["To‘g‘ri yozilishi: hunarmand."],
           57, "hunarmant shakil xos"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["ustoz", "ustos", "uztoz"],
           ["To‘g‘ri yozilishi: ustoz."],
           57, "shogird ustos naqish ishlav"),
        ch("«sopol» so‘zining ma’nosi qaysi?",
           ["maxsus loydan yasab, olovda qizdirib tayyorlanadigan mahsulot", "vorisga qoladigan mulk",
            "naqsh bilan bezatilgan", "bir avloddan tarqalganlar"],
           ["sopol — maxsus loydan yasab, olovda qizdirib tayyorlanadigan mahsulot."],
           55, "maxsus loydan yasab, olovda qizdirib tayyorlanadigan"),
    ],
)

sys.exit(finish())
