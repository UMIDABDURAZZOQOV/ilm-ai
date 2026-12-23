"""Ona tili 5-sinf, 2-qism, 5-bob: Kitob – bilim bulog‘i (PDF 126–158)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 5, "Kitob – bilim bulog‘i", "grade5/g5p2-ch05-kitob.json", first=24)

D = "ona-tili-5-p2/"
holatlar = pic(D + "p127-mutolaa-holatlari.webp", 127, "1")
muqova1 = pic(D + "p130-qaytardasan-bolaligim.webp", 130, "106,434,164,547", raw=True)
muqova2 = pic(D + "p130-peshonasiga-televizor.webp", 130, "286,446,342,552", raw=True)
muqova3 = pic(D + "p131-alamazon.webp", 131, "124,100,196,228", raw=True)
muqova4 = pic(D + "p131-gulliver.webp", 131, "304,112,392,228", raw=True)
chordoq = pic(D + "p132-chordoqda-mutolaa.webp", 132, "0,40,400,215", raw=True)
izoh6 = pic(D + "p133-soz-izohlari.webp", 133, "44,100,397,207", raw=True)
yangi_rasm = pic(D + "p136-yangi-buyumlar.webp", 136, "28,97,362,183", raw=True)
yangi12 = pic(D + "p136-yangi-sozlar.webp", 136, "20,224,373,401", raw=True)
sozlar14 = pic(D + "p137-mustaqil-yordamchi.webp", 137, "54,96,377,182", raw=True)
gaplar15 = pic(D + "p137-bosh-orinlar.webp", 137, "73,421,361,551", raw=True)
eski_kitob = pic(D + "p139-kitob.webp", 139, "1")
saylanma = pic(D + "p140-soz-manolari.webp", 140, "20,99,373,221", raw=True)
tovush20 = pic(D + "p142-tovush-tushishi.webp", 142, "52,97,351,151", raw=True)
namuna21 = pic(D + "p142-tahlil-namunasi.webp", 142, "22,423,366,483", raw=True)
nutq23 = pic(D + "p144-qahramonlar-nutqi.webp", 144, "15,100,369,205", raw=True)
qolip25 = pic(D + "p145-kochirma-qoliplar.webp", 145, "56,254,346,363", raw=True)
qolyozma = pic(D + "p146-qolyozma.webp", 146, "1")
tamir = pic(D + "p146-tamirlash.webp", 146, "2")
taqlid32 = pic(D + "p150-taqlid-rasmlar.webp", 150, "29,301,385,554", raw=True)
taqlid33 = pic(D + "p151-taqlid-jadval.webp", 151, "45,100,398,223", raw=True)
taqlid34 = pic(D + "p151-taqlid-gaplar.webp", 151, "60,378,396,549", raw=True)
taqlid35 = pic(D + "p152-taqlid-imlo.webp", 152, "26,99,383,233", raw=True)
video = pic(D + "p152-videolavha.webp", 152, "29,453,385,540", raw=True)
korrektor = pic(D + "p157-korrektor.webp", 157, "2")

# 24 ─ So‘zlashuv uslubi va dialog
lesson(
    "So‘zlashuv uslubi va dialog",
    figures=[holatlar],
    cards=[
        rule("So‘zlashuv uslubi",
             "**So‘zlashuv uslubi**dan oilada, ko‘cha-ko‘yda fikr almashishda foydalanamiz. U ikki turga bo‘linadi: "
             "**adabiy** va **oddiy so‘zlashuv**. Adabiy so‘zlashuvda adabiy til me’yorlariga qat’iy amal qilinadi, "
             "oddiy so‘zlashuvda esa bunday xususiyat bo‘lmaydi. Ikki shaxsning o‘zaro so‘zlashuvi **dialog** deyiladi.",
             128, "So‘zlashuv uslubi ikki turga bo‘linadi: adabiy va oddiy so‘zlashuv"),
        card("Kitob haqida ikki suhbat",
             "1-suhbatda kitob o‘qishni yoqtirmaydigan bola kitobxonni masxara qiladi: «Shoirmisan? Unda nega "
             "qo‘lingda kitob?» 2-suhbatda ikki kitobxon «Mening o‘g‘rigina bolam» asari va uning muallifi haqida "
             "qiziqib gaplashadi.",
             127, "Unda nega qo‘lingda kitob?", fig="p127-mutolaa-holatlari"),
        card("«Tong yulduzi» bilan suhbat",
             "— Bolalikni nimaga qiyoslaysiz? — Go‘zal ertakka. Mehrini qozongan birinchi kitob — Tog‘ay Murodning "
             "«Otamdan qolgan dalalar» asari. Bu — adabiy so‘zlashuvga misol: gaplar adabiy til me’yorida.",
             128, "Bolalikni go‘zal ertakka qiyoslagim keladi"),
        card("Shevadagi dialog",
             "— Joduni topolmay qiynalib ketdim... — Ibi, man o‘lay, sanginaga jodu nega kerak, bacham? Bobo "
             "makkapoyani **jodi** (o‘roq) bilan qirqishni tayinlagan, nabira esa uni **jodu** deb tushungan. "
             "Bunday sheva so‘zli suhbat — oddiy so‘zlashuv.",
             129, "Joduni topolmay qiynalib ketdim"),
    ],
    examples=[
        ex("Dialog qanday yoziladi?",
           "Dialogda har bir suhbatdoshning gapi qanday boshlanadi?",
           ["Har bir replika yangi qatordan yoziladi.", "Replika oldidan tire qo‘yiladi."],
           "yangi qatordan, tire bilan", 128, "Ikki shaxsning o‘zaro so‘zlashuvi dialog deyiladi"),
    ],
    qs=[
        ch("Dialog nima?",
           ["ikki shaxsning o‘zaro so‘zlashuvi", "bir kishining hikoyasi", "she’riy asar", "gazeta xabari"],
           ["Ikki shaxsning o‘zaro so‘zlashuvi dialog deyiladi."],
           128, "Ikki shaxsning o‘zaro so‘zlashuvi dialog deyiladi"),
        ch("So‘zlashuv uslubi necha turga bo‘linadi?",
           ["ikki: adabiy va oddiy", "uch: adabiy, oddiy, rasmiy", "bitta", "to‘rt"],
           ["So‘zlashuv uslubi adabiy va oddiy so‘zlashuvga bo‘linadi."],
           128, "So‘zlashuv uslubi ikki turga bo‘linadi"),
        ch("Qaysi turida adabiy til me’yorlariga qat’iy amal qilinadi?",
           ["adabiy so‘zlashuvda", "oddiy so‘zlashuvda", "ikkalasida ham emas"],
           ["Adabiy so‘zlashuv uslubida adabiy til me’yorlariga qat’iy amal qilinadi."],
           128, "Adabiy so‘zlashuv uslubida adabiy til me‘yorlariga qat‘iy amal qilinadi"),
        ch("So‘zlashuv uslubidan qayerda foydalanamiz?",
           ["oilada, ko‘cha-ko‘yda fikr almashishda", "faqat ilmiy maqolada", "faqat rasmiy hujjatda",
            "faqat qonunlarda"],
           ["So‘zlashuv uslubidan oilada, ko‘cha-ko‘yda foydalanamiz."],
           128, "So‘zlashuv uslubidan oilada, ko‘cha-ko‘yda fikr almashish jarayonida foydalanamiz"),
        ch("Shevadagi dialog («sanginaga jodu nega kerak, bacham?») qaysi turga kiradi?",
           ["oddiy so‘zlashuv", "adabiy so‘zlashuv", "ilmiy uslub", "rasmiy uslub"],
           ["Sheva so‘zlari adabiy me’yorga bo‘ysunmaydi — bu oddiy so‘zlashuv."],
           128, "Oddiy so‘zlashuv uslubi esa bunday xususiyatga ega bo‘lmaydi"),
        ch("Bobo nabirasiga nimani qilishni tayinlagan edi?",
           ["makkapoyani jodi bilan qirqishni", "jodu qilishni", "kitob o‘qishni", "shaharga borishni"],
           ["Bobo «jodi» degan, nabira «jodu» deb adashgan."],
           129, "makkapoyani joduda qirqib qo‘y"),
        ch("Momo nabirasini nima uchun «qip-qizil shaharlik» dedi?",
           ["u «jodu» bilan «jodi»ni adashtirgani uchun", "u kitob o‘qigani uchun", "u qishloqqa kech kelgani uchun",
            "u kiyimi qizil bo‘lgani uchun"],
           ["Shaharlik bola sheva so‘zi «jodi»ni bilmagan."],
           129, "qip-qizil shaharlik bo‘libsan-ku san"),
        ch("2-suhbatda qaysi asar haqida gap boradi?",
           ["«Mening o‘g‘rigina bolam»", "«Otamdan qolgan dalalar»", "«Gulliverning sayohatlari»",
            "«Alamazon va uning piyodalari»"],
           ["— Qaysi asar? — «Mening o‘g‘rigina bolam»."],
           127, "Bir paytlar qayta-qayta o‘qiganman"),
        ch("Suhbatdoshning mehrini qozongan eng birinchi kitob qaysi?",
           ["Tog‘ay Murodning «Otamdan qolgan dalalar» asari", "«Tom Soyerning boshidan kechirganlari»",
            "«Gulliverning sayohatlari»", "«Ulug‘imsan, Vatanim»"],
           ["O‘qigan kitoblarim ichida mehrimni qozongan eng birinchisi — «Otamdan qolgan dalalar»."],
           128, "mehrimni qozongan eng birinchisi Tog‘ay Murodning"),
        txt("«Ikki shaxsning o‘zaro so‘zlashuvi ... deyiladi.» Nuqtalar o‘rniga mos atamani yozing.",
            "dialog", ["Ikki shaxsning o‘zaro so‘zlashuvi dialog deyiladi."],
            128, "Ikki shaxsning o‘zaro so‘zlashuvi dialog deyiladi"),
    ],
)

# 25 ─ Yangi so‘zlar
lesson(
    "Yangi so‘zlar",
    figures=[yangi_rasm, yangi12, muqova1, muqova2, muqova3, muqova4, chordoq, izoh6],
    cards=[
        rule("Yangi so‘zlar",
             "**Yangi so‘zlar** tilimizga yaqinda kirib kelgan so‘zlardir: kaver, podkast, akkaunt, dasturchi. "
             "Ular ma’lum vaqt o‘tgach yangilik xususiyatini yo‘qotib, **umumiste’moldagi so‘zlar** qatoriga o‘tadi; "
             "ularning o‘rnini zamonga mos boshqa so‘zlar egallaydi.",
             136, "Yangi so‘zlar tilimizga yaqinda kirib kelgan so‘zlardir", fig="p136-yangi-buyumlar"),
        card("Yangi so‘zlar izohi",
             "**logotip** — firma ramzini ifodalovchi yozuv yoki surat; **smartvoch** — aqlli soat; **akkaunt** — "
             "internetdagi shaxsiy «xona»; **elektromobil** — mustaqil energiya bilan ishlaydigan avtoulov; "
             "**chellenj** — videodagi harakatni takrorlashga da’vat; **kaver** — qo‘shiqni boshqa uslubda kuylash; "
             "**bloger** — internetda sahifa yurituvchi shaxs.",
             136, "internetda sahifa yurituvchi shaxs", fig="p136-yangi-sozlar"),
        card("«Zukko kitobxon» loyihasi kitoblari",
             "Xudoyberdi To‘xtaboyev: «Qaytardasan, bolaligim», «Peshonasiga televizor yopishgan bolaning "
             "sarguzashtlari». Anvar Obidjon: «Alamazon va uning piyodalari». Jonatan Svift: «Gulliverning "
             "sayohatlari».",
             130, "tanlagan kitobingizni o‘qishni boshlang",
             figs=["p130-qaytardasan-bolaligim", "p130-peshonasiga-televizor", "p131-alamazon", "p131-gulliver"]),
        card("«Kitob haqida» (intervyu)",
             "Asqad Muxtor: «Kitob — boylik. Lekin sotib olingani emas, o‘qilgani». Suhbatdosh uchun har bir kitob "
             "bamisoli bir odam — uni qadrlash kerak. Ilk zavq olgan kitobi — Mark Tvenning «Tom Soyerning boshidan "
             "kechirganlari».",
             131, "Lekin sotib olingani emas, o‘qilgani", fig="p132-chordoqda-mutolaa"),
        card("Matndagi so‘zlar",
             "**behuda** — foydasi yo‘q; **chordoq** — tom bilan ship oralig‘idagi bo‘sh joy; **ardoq** — "
             "izzat-hurmat; **javon** — narsalar qo‘yiladigan mebel; **sarguzasht** — boshdan o‘tgan voqea; "
             "**hayiqmoq** — cho‘chimoq, qo‘rqmoq; **saodatli** — baxtli.",
             133, "tom bilan ship oralig‘idagi bo‘sh joy", fig="p133-soz-izohlari"),
    ],
    examples=[
        ex("Yangi so‘zni topamiz",
           "«podkast» va «chordoq» so‘zlaridan qaysi biri yangi so‘z?",
           ["podkast — tilimizga yaqinda kirgan.", "chordoq — azaldan bor so‘z."],
           "podkast", 136, "kaver, podkast, akkaunt, dasturchi"),
    ],
    qs=[
        ch("Yangi so‘zlar qanday so‘zlar?",
           ["tilimizga yaqinda kirib kelgan so‘zlar", "hozir ishlatilmaydigan so‘zlar", "sheva so‘zlari",
            "taqlid so‘zlar"],
           ["Yangi so‘zlar tilimizga yaqinda kirib kelgan."],
           136, "Yangi so‘zlar tilimizga yaqinda kirib kelgan so‘zlardir"),
        ch("Qaysi so‘z yangi so‘z?",
           ["akkaunt", "mingboshi", "cherik", "ardoq"],
           ["akkaunt — yangi so‘z; mingboshi, cherik — eskirgan."],
           136, "kaver, podkast, akkaunt, dasturchi"),
        ch("Vaqt o‘tib yangi so‘zlar nima bo‘ladi?",
           ["umumiste’moldagi so‘zlar qatoriga o‘tadi", "butunlay yo‘qoladi", "sheva so‘ziga aylanadi",
            "tarixiy so‘zga aylanadi"],
           ["Yangilik xususiyatini yo‘qotib, umumiste’moldagi so‘zga aylanadi."],
           136, "yangilik xususiyatini yo‘qotib"),
        ch("«smartvoch» qanday narsa?",
           ["ko‘p vazifali elektron soat — aqlli soat", "elektr avtomobil", "internetdagi shaxsiy sahifa",
            "firma ramzi"],
           ["smartvoch — vaqtdan tashqari ko‘p vazifa bajaruvchi elektron soat."],
           136, "vaqtni ko‘rsatishdan tashqari ko‘plab vazifalarni bajaruvchi elektron soat"),
        ch("«bloger» kim?",
           ["internetda sahifa yurituvchi shaxs", "qo‘shiqni boshqa uslubda kuylovchi", "avtoulov haydovchisi",
            "kitob muqovalovchi"],
           ["bloger — internetda sahifa yurituvchi shaxs."],
           136, "internetda sahifa yurituvchi shaxs"),
        ch("«akkaunt» nima?",
           ["internet tarmog‘idagi shaxsiy «xona»", "elektron soat", "firma ramzi", "musiqa janri"],
           ["akkaunt — internet tarmog‘idagi shaxsiy «xona»."],
           136, "internet tarmog‘idagi shaxsiy"),
        ch("«chordoq» so‘zining ma’nosi qaysi?",
           ["tom bilan ship oralig‘idagi bo‘sh joy", "narsalar qo‘yiladigan shkaf", "izzat-hurmat",
            "boshdan o‘tgan voqea"],
           ["chordoq — tom bilan ship oralig‘idagi bo‘sh joy."],
           133, "tom bilan ship oralig‘idagi bo‘sh joy"),
        ch("«hayiqmoq» so‘zining ma’nosi qaysi?",
           ["cho‘chimoq, qo‘rqmoq", "baxtli bo‘lmoq", "befoyda bo‘lmoq", "qadrlamoq"],
           ["hayiqmoq — biror ish qilishga cho‘chimoq, qo‘rqmoq."],
           133, "biror ish-harakat qilishga cho‘chimoq"),
        ch("Asqad Muxtorning fikricha, qanday kitob boylik?",
           ["o‘qilgan kitob", "sotib olingan kitob", "qimmat kitob", "eski kitob"],
           ["«Kitob — boylik. Lekin sotib olingani emas, o‘qilgani»."],
           131, "Lekin sotib olingani emas, o‘qilgani"),
        ch("«Gulliverning sayohatlari» asarining muallifi kim?",
           ["Jonatan Svift", "Mark Tven", "Xudoyberdi To‘xtaboyev", "Anvar Obidjon"],
           ["Muallif: Jonatan Svift."],
           131, "Muallif: Jonatan Svift"),
    ],
)

# 26 ─ Mustaqil va yordamchi so‘zlar
lesson(
    "Mustaqil va yordamchi so‘zlar",
    figures=[sozlar14, gaplar15, eski_kitob, saylanma],
    cards=[
        rule("Mustaqil so‘zlar",
             "**Mustaqil so‘zlar** atash ma’nosiga ega, biror so‘roqqa javob bo‘ladi: gul — o‘simlik (nima?), "
             "yurmoq — harakat (nima qilmoq?), qizil — rang (qanday?), uchinchi (nechanchi?), sen (kim?).",
             137, "Mustaqil so‘zlar atash ma‘nosiga ega, biror so‘roqqa javob bo‘ladigan so‘zlardir",
             fig="p137-mustaqil-yordamchi"),
        rule("Yordamchi so‘zlar",
             "**Yordamchi so‘zlar** atash ma’nosiga ega emas, so‘roqqa javob bo‘lmaydi: va, uchun, ammo, ham. "
             "Vazifasi: 1) so‘zlarni bog‘laydi (she’r **va** hikoya); 2) gaplarni bog‘laydi (Kutubxona kichik, "
             "**ammo** kitoblar juda ko‘p); 3) qo‘shimcha ma’no yuklaydi (Bu ertakni men **ham** o‘qiganman).",
             137, "Yordamchi so‘zlar atash ma‘nosiga ega bo‘lmagan va so‘roqqa javob bo‘lmaydigan",
             fig="p137-bosh-orinlar"),
        card("«Yangi kitob» (Ulug‘bek Mustafo)",
             "Nilufar tanlov uchun kutubxonadan Muhammad Yusufning «Ulug‘imsan, Vatanim» kitobini oldi. Kitobdan "
             "uch varaq yirtilgan edi. Ertasi Sevinch yangi saylanma kitob olib keldi va iqror bo‘ldi: varaqlarni "
             "u yirtgan. Nilufar uni kechirdi, birga kutubxonachidan uzr so‘rashga kelishdi.",
             139, "Nilufar, meni kechir, kecha seni xafa qilgan men edim", fig="p139-kitob"),
        card("So‘zning matndagi ma’nosi",
             "Ko‘p ma’noli so‘zning ma’nosi matnga qarab aniqlanadi: «saylanma kitob» — tanlab olingan asarlar; "
             "«oqibatini o‘ylamasdan» — oxirgi natijasini o‘ylamasdan.",
             140, "Quyidagi so‘zlarning matndagi ma‘nosini aniqlab, yozing", fig="p140-soz-manolari"),
    ],
    examples=[
        ex("Turini aniqlaymiz",
           "«kitobxon» va «chunki» so‘zlarining turini aniqlang.",
           ["kitobxon — kim? so‘rog‘iga javob bo‘ladi.", "chunki — so‘roqqa javob bo‘lmaydi, gaplarni bog‘laydi."],
           "kitobxon — mustaqil, chunki — yordamchi", 137, "Masalan: va, uchun, ammo, ham"),
    ],
    qs=[
        ch("Qaysi so‘z mustaqil so‘z?",
           ["kitobxon", "chunki", "va", "bilan"],
           ["kitobxon — kim? so‘rog‘iga javob bo‘ladi."],
           137, "Mustaqil so‘zlar atash ma‘nosiga ega"),
        ch("Qaysi so‘z yordamchi so‘z?",
           ["ammo", "qiziqarli", "o‘qimoq", "olti"],
           ["ammo — yordamchi so‘z."],
           137, "Masalan: va, uchun, ammo, ham"),
        ch("Yordamchi so‘zlar so‘roqqa javob bo‘ladimi?",
           ["yo‘q, bo‘lmaydi", "ha, doim", "faqat kim? so‘rog‘iga"],
           ["Yordamchi so‘zlar so‘roqqa javob bo‘lmaydi."],
           137, "so‘roqqa javob bo‘lmaydigan so‘zlardir"),
        ch("«Kutubxona kichik, ammo kitoblar juda ko‘p.» «ammo» qanday vazifa bajargan?",
           ["gaplarni bog‘lagan", "so‘zlarni bog‘lagan", "qo‘shimcha ma’no yuklagan"],
           ["«ammo» ikki gapni bog‘lagan."],
           137, "Gaplarni bir-biriga bog‘laydi"),
        ch("«Bu ertakni men ham o‘qiganman.» «ham» qanday vazifa bajargan?",
           ["qo‘shimcha ma’no yuklagan", "gaplarni bog‘lagan", "so‘zlarni bog‘lagan"],
           ["«ham» gapga qo‘shimcha ma’no yuklagan."],
           137, "So‘z va gaplarga qo‘shimcha ma‘no yuklaydi"),
        ch("«uchinchi» so‘zi qaysi so‘roqqa javob bo‘ladi?",
           ["nechanchi?", "qanday?", "kim?", "nima qilmoq?"],
           ["uchinchi — tartib, nechanchi?"],
           137, "uchinchi (tartib; nechanchi?)"),
        ch("Nilufar kutubxonadan Muhammad Yusuf kitobini nima uchun oldi?",
           ["tanlovda Vatan haqidagi she’rlar bilan qatnashish uchun", "uyda o‘qish uchun kitobi yo‘qligi uchun",
            "Sevinchga sovg‘a qilish uchun", "kutubxonachi majbur qilgani uchun"],
           ["U tanlovda Vatan haqidagi she’rlar bilan qatnashishni xohlagan."],
           138, "U tanlovda Vatan haqidagi she‘rlar bilan qatnashishni xohlagan"),
        ch("Kitob varaqlarini kim yirtgan edi?",
           ["Sevinch", "Nilufar", "kutubxonachi", "sinfdoshlar"],
           ["Sevinch iqror bo‘ldi: «kecha seni xafa qilgan men edim»."],
           139, "kecha seni xafa qilgan men edim"),
        ch("Sevinch nimadan hayron bo‘ldi?",
           ["Nilufar bo‘lgan voqeani oyisiga aytmaganidan", "kitobni hech kim sezmaganidan",
            "sinfdoshlarining munosabati o‘zgarganidan", "Nilufar uni tez kechirganidan"],
           ["«Nahot Nilufar oyisiga hech narsa demagan bo‘lsa?»"],
           139, "Nahot Nilufar oyisiga hech narsa demagan"),
        ch("Muallifning hikoya yozishdan maqsadi nima?",
           ["yoshlarni kitobni asrab-avaylashga undash", "kitobxonlik tanlovi haqida ma’lumot berish",
            "maktab xotiralarini yodga olish", "do‘stlar orasidagi illatlarni qoralash"],
           ["Hikoya kitobni asrab-avaylashga chaqiradi."],
           141, "yoshlarni kitobni asrab-avaylashga undash"),
    ],
)

# 27 ─ Tovush tushishi
lesson(
    "Tovush tushishi",
    figures=[tovush20, namuna21],
    cards=[
        rule("Qo‘shimcha qo‘shilganda tovush tushishi",
             "1. Shahar, singil, burun + -im, -ing, -i: ikkinchi bo‘g‘in unlisi tushadi — shahrim, singling, burni. "
             "2. Qayir, ayir + -il: i tushadi — qayril, ayril. 3. Ikki, olti, yetti + -ov, -ala, -ovlon: i tushadi — "
             "ikkalasi, oltovi, yettovlon. 4. Men, sen + -ni, -ning, -niki: n tushadi — meni, seniki. 5. Past, sust "
             "+ -ay: t tushadi — pasay, susay.",
             142, "Ayrim so‘zlarga qo‘shimcha qo‘shilganda tovush tushishi yuz beradi", fig="p142-tovush-tushishi"),
        rule("Faqat talaffuzda tushadigan tovush",
             "Ba’zan qo‘shimcha qo‘shilmasa ham talaffuzda tovush tushib qoladi, lekin bu **yozuvda aks etmaydi**: "
             "go‘sht, sust, Toshkent, baland.",
             142, "Lekin bu o‘zgarish yozuvda aks etmaydi"),
        card("Tahlil namunasi",
             "**o‘ynadi** = o‘yin + a + di — tushgan tovush **i**. Xuddi shunday: ko‘ngli (ko‘ngil + i), o‘rni "
             "(o‘rin + i), bag‘ri (bag‘ir + i).",
             142, "yig‘lab, ko‘ngli, o‘rni, bag‘ri", fig="p142-tahlil-namunasi"),
    ],
    examples=[
        ex("Tahlil qilamiz",
           "«burni» so‘zini tahlil qiling.",
           ["burun + i.", "Ikkinchi bo‘g‘indagi u tushdi."],
           "burun + i, u tushgan", 142, "shahrim, singling, burni"),
    ],
    qs=[
        ch("«shahar + im» qanday yoziladi?",
           ["shahrim", "shaharim", "shahirim", "shahram"],
           ["Ikkinchi bo‘g‘indagi unli tushadi: shahrim."],
           142, "shahrim, singling, burni"),
        ch("«singil + ing» qanday yoziladi?",
           ["singling", "singiling", "singilng", "singlinig"],
           ["i tushadi: singling."],
           142, "shahrim, singling, burni"),
        ch("«qayir + il» qanday yoziladi?",
           ["qayril", "qayiril", "qayirl", "qaril"],
           ["i tovushi tushadi: qayril."],
           142, "qo‘shilganda i tovushi tushadi: qayril, ayril"),
        ch("«olti + ov» qanday yoziladi?",
           ["oltov", "oltiov", "olitov", "oltow"],
           ["i tushadi: oltovi."],
           142, "ikkalasi, oltovi, yettovlon"),
        ch("«men + ni» qanday yoziladi?",
           ["meni", "menni", "meneni", "mnni"],
           ["n tovushi tushadi: meni."],
           142, "qo‘shilganda n tovushi tushadi: meni, seniki"),
        ch("«past + ay» qanday yoziladi?",
           ["pasay", "pastay", "pastoy", "pasta"],
           ["t tovushi tushadi: pasay."],
           142, "qo‘shilsa, t tovushi tushadi"),
        ch("Qaysi so‘zda tovush faqat talaffuzda tushadi, yozuvda saqlanadi?",
           ["Toshkent", "shahrim", "qayril", "burni"],
           ["Toshkent — talaffuzda t tushadi, lekin yoziladi."],
           142, "go‘sht, sust, Toshkent, baland"),
        ch("«o‘ynadi» so‘zida qaysi tovush tushgan?",
           ["i", "a", "d", "y"],
           ["o‘yin + a + di — i tushgan."],
           142, "Tushgan tovush o‘ynadi o‘yin"),
        ch("«ko‘ngli» so‘zi qanday tahlil qilinadi?",
           ["ko‘ngil + i", "ko‘ng + li", "ko‘ngli + i", "ko‘n + gli"],
           ["ko‘ngil + i — ikkinchi bo‘g‘indagi i tushgan."],
           142, "yig‘lab, ko‘ngli, o‘rni, bag‘ri"),
        txt("«o‘rin» so‘ziga «-i» qo‘shilsa, qanday yoziladi?",
            "o‘rni", ["o‘rin + i = o‘rni: ikkinchi bo‘g‘indagi i tushadi."],
            142, "yig‘lab, ko‘ngli, o‘rni, bag‘ri"),
    ],
)

# 28 ─ Ko‘chirma gap
lesson(
    "Ko‘chirma gap",
    figures=[nutq23, qolip25],
    cards=[
        rule("Ko‘chirma gap",
             "**Ko‘chirma gap** o‘zgalarning aynan keltirilgan gapidir. U **muallif gapi** bilan birga qo‘llanadi va "
             "qo‘shtirnoq ichida yoziladi: «Kitob — beminnat ustoz...», — deb yozgan edi Alisher Navoiy. Dialog "
             "shaklida berilsa, qo‘shtirnoqqa olinmaydi, oldidan **tire** qo‘yiladi.",
             144, "Ko‘chirma gap o‘zgalarning aynan keltirilgan gapidir", fig="p144-qahramonlar-nutqi"),
        rule("Ko‘chirma gapning o‘rni",
             "Ko‘chirma gap muallif gapidan **oldin**, **keyin** yoki uning **ichida** kelishi mumkin: "
             "1) «Yaqinda maktabda kitobxonlik tanlovi o‘tkaziladi», — dedi Marhabo opa. 2) Marhabo opa: «Yaqinda "
             "maktabda kitobxonlik tanlovi o‘tkaziladi», — dedi. 3) «Yaqinda, — dedi Marhabo opa, — maktabda "
             "kitobxonlik tanlovi o‘tkaziladi».",
             145, "Ko‘chirma gap muallif gapidan oldin, keyin yoki uning ichida kelishi mumkin",
             fig="p145-kochirma-qoliplar"),
        card("Kitob haqida hikmatlar",
             "«Oz-oz o‘rganib, dono bo‘lur, Qatra-qatra yig‘ilib, daryo bo‘lur», — deb yozgan edi Alisher Navoiy. "
             "Mark Tven: «Kitob o‘qimaydigan kishining o‘qishni bilmaydigan kishidan ustunligi yo‘q». Qozoqboy "
             "Yo‘ldoshev: kitob o‘qimagan odamning ko‘ngli suvga tashna dalaga o‘xshaydi.",
             145, "Kitob o‘qimaydigan kishining o‘qishni bilmaydigan kishidan ustunligi yo‘q"),
    ],
    examples=[
        ex("Tinish belgilari",
           "Ko‘chirma gap muallif gapidan oldin kelganda, ular orasiga qanday belgilar qo‘yiladi?",
           ["Ko‘chirma gap qo‘shtirnoqda.", "Qo‘shtirnoqdan keyin vergul va tire, so‘ng muallif gapi."],
           "vergul va tire: «...», — dedi Marhabo opa.", 144, "dedi Marhabo opa"),
    ],
    qs=[
        ch("Ko‘chirma gap nima?",
           ["o‘zgalarning aynan keltirilgan gapi", "muallifning o‘z fikri", "gapning bosh bo‘lagi",
            "savol gap"],
           ["Ko‘chirma gap o‘zgalarning aynan keltirilgan gapidir."],
           144, "Ko‘chirma gap o‘zgalarning aynan keltirilgan gapidir"),
        ch("Ko‘chirma gap odatda qanday yoziladi?",
           ["qo‘shtirnoq ichida", "qavs ichida", "katta harflar bilan", "ajratilmasdan"],
           ["Ko‘chirma gap qo‘shtirnoq ichida yoziladi."],
           144, "qo‘shtirnoq ichida yoziladi"),
        ch("Ko‘chirma gaplar dialog shaklida berilsa, qanday yoziladi?",
           ["qo‘shtirnoqsiz, oldidan tire qo‘yiladi", "qo‘shtirnoq ichida", "qavs ichida", "vergul bilan"],
           ["Dialogda qo‘shtirnoq yo‘q, oldidan tire qo‘yiladi."],
           144, "qo‘shtirnoqqa olinmaydi va oldidan tire qo‘yiladi"),
        ch("Ko‘chirma gap muallif gapiga nisbatan qayerda kela oladi?",
           ["oldin, keyin yoki ichida", "faqat oldin", "faqat keyin", "faqat ichida"],
           ["Ko‘chirma gap muallif gapidan oldin, keyin yoki ichida keladi."],
           145, "muallif gapidan oldin, keyin yoki uning ichida"),
        ch("Qaysi gap to‘g‘ri yozilgan?",
           ["«Yaqinda maktabda kitobxonlik tanlovi o‘tkaziladi», — dedi Marhabo opa.",
            "«Yaqinda maktabda kitobxonlik tanlovi o‘tkaziladi» dedi Marhabo opa.",
            "Yaqinda maktabda kitobxonlik tanlovi o‘tkaziladi, — dedi Marhabo opa.",
            "«Yaqinda maktabda kitobxonlik tanlovi o‘tkaziladi». — Dedi Marhabo opa."],
           ["Qo‘shtirnoqdan keyin vergul va tire, muallif gapi kichik harf bilan."],
           144, "dedi Marhabo opa"),
        ch("Qaysi gapda ko‘chirma gap muallif gapining ichida kelgan?",
           ["«Yaqinda, — dedi Marhabo opa, — maktabda kitobxonlik tanlovi o‘tkaziladi».",
            "Marhabo opa: «Yaqinda maktabda kitobxonlik tanlovi o‘tkaziladi», — dedi.",
            "«Yaqinda maktabda kitobxonlik tanlovi o‘tkaziladi», — dedi Marhabo opa."],
           ["Muallif gapi ko‘chirma gapni ikkiga bo‘lgan."],
           144, "Yaqinda, - dedi Marhabo opa, - maktabda kitobxonlik tanlovi"),
        ch("«Oz-oz o‘rganib, dono bo‘lur, Qatra-qatra yig‘ilib, daryo bo‘lur.» Bu kimning so‘zi?",
           ["Alisher Navoiy", "Mark Tven", "Qozoqboy Yo‘ldoshev", "Asqad Muxtor"],
           ["«...daryo bo‘lur», — deb yozgan edi Alisher Navoiy."],
           145, "Qatra-qatra yig‘ilib, daryo bo‘lur"),
        ch("«Kitob o‘qimaydigan kishining o‘qishni bilmaydigan kishidan ustunligi yo‘q.» Bu kimning so‘zi?",
           ["Mark Tven", "Alisher Navoiy", "Qozoqboy Yo‘ldoshev", "Jonatan Svift"],
           ["Mark Tven shunday yozadi."],
           145, "Mark Tven shunday yozadi"),
        ch("Qozoqboy Yo‘ldoshev kitob o‘qimagan odamning ko‘nglini nimaga o‘xshatadi?",
           ["suvga tashna dalaga", "bo‘sh javonga", "qorong‘i xonaga", "qurigan daraxtga"],
           ["«...suvga tashna bo‘lib yotgan dalaga o‘xshaydi»."],
           145, "suvga tashna bo‘lib yotgan dalaga o‘xshaydi"),
        ch("Alisher Navoiy kitobni nimaga qiyoslagan?",
           ["beminnat ustozga", "sodiq do‘stga", "afsonaviy chiroqqa", "bebaho xazinaga"],
           ["«Kitob — beminnat ustoz»."],
           144, "beminnat ustoz"),
    ],
)

# 29 ─ Taqlid so‘zlar
lesson(
    "Taqlid so‘zlar",
    figures=[taqlid32, taqlid33, taqlid34, taqlid35, qolyozma, tamir, video, korrektor],
    cards=[
        rule("Taqlid so‘zlar",
             "Atrofdagi ovoz va holatlarni tilimiz bilan o‘xshatamiz: ilon ovozi — «vish», yaltirash — «yalt-yult». "
             "Bunday so‘zlar **taqlid so‘zlar** deyiladi. Ular **tovushga taqlid** (chars-churs, taraq-turuq, gurs, "
             "tap, miyov, qult-qult) va **holatga taqlid** (yal-yal, yilt, milt, lip) so‘zlarga bo‘linadi.",
             151, "Bunday so‘zlar taqlid so‘zlar deyiladi", figs=["p150-taqlid-rasmlar", "p151-taqlid-jadval"]),
        card("Taqlid so‘zlar imlosi",
             "To‘g‘ri yozilishi: **miyov** (miyav emas), **g‘iyq**, **shuv**, **taraq-turuq**. Gapda: Olmalar "
             "duv-duv to‘kildi. Shamol g‘ir-g‘ir esmoqda.",
             152, "To‘g‘ri yozilgan taqlid so‘zlarni topib ko‘chiring",
             figs=["p151-taqlid-gaplar", "p152-taqlid-imlo"]),
        card("Kitob «tabib»lari — restavratorlar",
             "Qo‘lyozmalarni «davolovchi» restavratorlar o‘tmish va kelajak o‘rtasida ko‘prik. Qo‘lyozma yaratishda "
             "qog‘oz tayyorlovchi, muallif, xattot, kotib, tikuvchi va muqovalovchi **sahhof** ishtirok etgan.",
             146, "bilan shug‘ullanadigan restavratorlardir", figs=["p146-qolyozma", "p146-tamirlash"]),
        card("Ta’mirlashning uch usuli",
             "1) **Mexanik** — daraxt po‘stlog‘i kukunli eritma bilan, toshbosma kitoblar uchun. 2) **Issiqlik** — "
             "yelimli qog‘oz va pech bilan. 3) **Qo‘l mehnati** — eng qadimiy va bezarar usul, nodir qo‘lyozmalar "
             "uchun.",
             147, "Uchinchi usul qo‘l mehnati orqali ta‘mirlashdir"),
        card("«Korrektor so‘zi» (Po‘lat Mo‘min)",
             "Korrektor kitobdagi xatolarni tuzatadi: «O‘z o‘rnida turmasa vergul, Gap ma’nosi bo‘ladi kul-kul». "
             "Videolavhada esa kutubxonadan ko‘chaga chiqqan kitobning sarguzashti ko‘rsatiladi.",
             158, "Gap ma‘nosi bo‘ladi kul-kul", figs=["p157-korrektor", "p152-videolavha"]),
    ],
    examples=[
        ex("Turini aniqlaymiz",
           "«yilt» qanday taqlid so‘z?",
           ["yilt — ovoz emas, ko‘rinish (yaltirash).", "Demak, holatga taqlid."],
           "holatga taqlid", 151, "holatga taqlid (yal-yal, yilt, milt, lip"),
    ],
    qs=[
        ch("Taqlid so‘zlar nima?",
           ["ovoz va holatlarga o‘xshatib aytiladigan so‘zlar", "yangi kirib kelgan so‘zlar",
            "eskirgan so‘zlar", "yordamchi so‘zlar"],
           ["Ovoz va holatlarni o‘xshatuvchi so‘zlar — taqlid so‘zlar."],
           151, "Bunday so‘zlar taqlid so‘zlar deyiladi"),
        ch("Qaysi so‘z tovushga taqlid?",
           ["taraq-turuq", "yal-yal", "yilt", "lip"],
           ["taraq-turuq — tovushga taqlid."],
           151, "tovushga taqlid (chars-churs, taraq-turuq"),
        ch("Qaysi so‘z holatga taqlid?",
           ["milt", "gurs", "tap", "miyov"],
           ["milt — holatga taqlid."],
           151, "holatga taqlid (yal-yal, yilt, milt, lip"),
        ch("Ilonning ovozini qaysi so‘z bilan ifodalaymiz?",
           ["vish", "miyov", "qult", "gurs"],
           ["Ilonning ovozini «vish» deymiz."],
           151, "ilonning ovozini"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["miyov", "miyav", "miyiv"],
           ["To‘g‘ri yozilishi: miyov."],
           151, "gurs, tap, miyov"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["g‘iyq", "g‘iyiq", "g‘iyyq"],
           ["To‘g‘ri yozilishi: g‘iyq."],
           151, "dag‘-dag‘, g‘ij-g‘ij, yal-yal, qiy-chuv, g‘iyq"),
        ch("Kitob «tabib»lari kimlar?",
           ["restavratorlar", "kutubxonachilar", "shifokorlar", "noshirlar"],
           ["Qo‘lyozmalarni «davolash» bilan restavratorlar shug‘ullanadi."],
           146, "bilan shug‘ullanadigan restavratorlardir"),
        ch("Nodir qo‘lyozmalar qaysi usulda ta’mirlanadi?",
           ["qo‘l mehnati orqali", "mexanik usulda", "issiqlik energiyasi bilan"],
           ["Eng qadimiy usul — qo‘l mehnati, nodir qo‘lyozmalar uchun."],
           147, "Ushbu eng qadimiy usulda nodir qo‘lyozma kitoblar"),
        ch("Mexanik usulda qanday ashyodan foydalaniladi?",
           ["daraxt po‘stlog‘idan olingan kukun", "yelimli qog‘oz va pech", "maxsus pichoqcha va qumqog‘oz",
            "rangli siyoh"],
           ["Daraxt po‘stlog‘i kabi tabiiy ashyodan olingan kukunlar ishlatiladi."],
           146, "daraxt po‘stlog‘i kabi tabiiy ashyodan olingan"),
        ch("Qo‘lyozma kitobni muqovalovchi usta kim deyiladi?",
           ["sahhof", "xattot", "kotib", "restavrator"],
           ["muqovalovchi sahhoflar."],
           146, "muqovalovchi sahhoflar"),
    ],
)

sys.exit(finish())
