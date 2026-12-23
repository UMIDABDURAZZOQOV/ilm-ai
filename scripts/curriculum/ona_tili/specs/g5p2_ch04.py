"""Ona tili 5-sinf, 2-qism, 4-bob: Orzu va imkon (PDF 91–125)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 4, "Orzu va imkon", "grade5/g5p2-ch04-orzu.json", first=19)

D = "ona-tili-5-p2/"
orzu = pic(D + "p092-orzular.webp", 92, "1")
yondaftar = pic(D + "p094-yondaftar.webp", 94, "250,175,379,302", raw=True)
yozuvlar = pic(D + "p094-yondaftar-sahifasi.webp", 94, "20,428,180,548", raw=True)
ibora = pic(D + "p093-iboralar.webp", 93, "40,105,393,226", raw=True)
jadval10 = pic(D + "p098-soroqlar.webp", 98, "20,268,375,452", raw=True)
jadval11 = pic(D + "p099-soroqqa-javob.webp", 99, "35,98,392,278", raw=True)
alisher = pic(D + "p100-bola-alisher.webp", 100, "1")
lugat13 = pic(D + "p101-soz-izohlari.webp", 101, "29,374,384,551", raw=True)
jadval14 = pic(D + "p102-eski-shakllar.webp", 102, "24,232,382,346", raw=True)
fel = pic(D + "p102-fel-atvor.webp", 102, "26,398,384,558", raw=True)
eskirgan21 = pic(D + "p106-eskirgan-sozlar.webp", 106, "42,268,364,346", raw=True)
eskirgan22 = pic(D + "p106-tarixiy-arxaik.webp", 106, "27,393,378,550", raw=True)
lugat23 = pic(D + "p107-eskirgan-lugat.webp", 107, "32,245,388,450", raw=True)
nusratjon = pic(D + "p108-nusratjon.webp", 108, "1")
lugat24 = pic(D + "p109-soz-izohlari.webp", 109, "43,379,397,503", raw=True)
maqsad = pic(D + "p111-maqsad.webp", 111, "40,229,393,440", raw=True)
bosqich = pic(D + "p113-kulolchilik-bosqichlari.webp", 113, "40,205,394,287", raw=True)
ustun = pic(D + "p114-bogin-kochirish.webp", 114, "62,421,317,466", raw=True)
gaplar33 = pic(D + "p115-gaplar.webp", 115, "60,95,394,132", raw=True)
jadval34 = pic(D + "p115-olmosh-tahlili.webp", 115, "42,377,393,528", raw=True)
qurbaqa = pic(D + "p117-qurbaqa.webp", 117, "1")
maqol42 = pic(D + "p120-maqollar.webp", 120, "43,99,349,174", raw=True)
maqol43 = pic(D + "p120-qoyish-uchun-maqollar.webp", 120, "33,446,346,524", raw=True)
maqol44 = pic(D + "p122-maqollar.webp", 122, "35,98,347,174", raw=True)
chavgon = pic(D + "p124-eskirgan-izohlar.webp", 124, "48,157,373,269", raw=True)
bogin50 = pic(D + "p124-bogin-kochirish.webp", 124, "36,321,360,456", raw=True)

# 19 ─ Ikkinchi darajali bo‘laklar
lesson(
    "Ikkinchi darajali bo‘laklar",
    figures=[orzu, yondaftar, yozuvlar, ibora, jadval10, jadval11, maqsad],
    cards=[
        rule("Ikkinchi darajali bo‘laklar",
             "**Ikkinchi darajali bo‘laklar** bosh bo‘laklar ifodalagan fikrni to‘ldiradi, aniqlaydi va izohlaydi. "
             "Kutubxonamizda **qiziqarli** kitoblar ko‘p (qanday kitoblar?). **Akamning** rejalari ish bera boshladi "
             "(kimning rejalari?). **Kitobingizni** o‘qib chiqdim (nimani?). Orzusi **bugun** amalga oshdi (qachon?).",
             98, "Ikkinchi darajali bo‘laklar bosh bo‘laklar ifodalagan fikrni to‘ldiradi",
             figs=["p098-soroqlar", "p099-soroqqa-javob"]),
        card("Iboralar",
             "**temirni qizig‘ida bosmoq** — biror ishni ayni vaqtida qilmoq; **uddasidan chiqmoq** — eplamoq; "
             "**yulduzni benarvon urmoq** — har ishni abjirlik bilan bajarmoq; **ishi o‘ngidan kelmoq** — "
             "muvaffaqiyatli bo‘lmoq; **bel bog‘lamoq** — biror ishni bajarishga kirishmoq.",
             93, "temirni qizig‘ida bosmoq", fig="p093-iboralar"),
        card("Hikmatli so‘zlar",
             "«Hayotda muvaffaqiyatga erishish uchun uch narsa kerak: diqqat, intizom va harakat» (Jaloliddin "
             "Rumiy). «Orzu qila oldingizmi, demak, qo‘lingizdan keladi» (Uolt Disney).",
             92, "diqqat, intizom va harakat", fig="p092-orzular"),
        card("«Yondaftarning yordami»",
             "Muallif har kecha ertangi ishlarini yozadi, kechqurun bajarganlarini belgilaydi. Yondaftar xotirani "
             "mustahkamlaydi; vazifalarni muhimligiga qarab ketma-ket yozish, muhimlarini qizil rangda ajratish "
             "kerak. Natijada uning baholari a’lo, ishi unumli bo‘ldi (Muhammadali Po‘latov).",
             94, "Muhimi, yondaftar xotirani mustahkamlaydi", figs=["p094-yondaftar", "p094-yondaftar-sahifasi", "p111-maqsad"]),
    ],
    examples=[
        ex("So‘roq beramiz",
           "«Har kecha uyqudan oldin ertaga nimalar qilishimni yozib boraman.» «Har kecha» qaysi so‘roqqa javob "
           "beradi?",
           ["«Har kecha» «yozib boraman» so‘zi bilan bog‘langan.", "Qachon yozib boraman? — har kecha."],
           "qachon?", 98, "qachon? har kecha yozib boraman"),
    ],
    qs=[
        ch("Ikkinchi darajali bo‘laklar nima vazifa bajaradi?",
           ["bosh bo‘laklar fikrini to‘ldiradi, aniqlaydi, izohlaydi", "gapning asosiy ma’lumotini beradi",
            "faqat gap boshida keladi", "gapda hech qachon qatnashmaydi"],
           ["Ikkinchi darajali bo‘laklar bosh bo‘laklar fikrini to‘ldiradi, aniqlaydi va izohlaydi."],
           98, "bosh bo‘laklar ifodalagan fikrni to‘ldiradi, aniqlaydi va izohlaydi"),
        ch("«Kutubxonamizda qiziqarli kitoblar ko‘p.» «qiziqarli» qaysi so‘roqqa javob beradi?",
           ["qanday?", "kimning?", "qachon?", "nimani?"],
           ["Qanday kitoblar? — qiziqarli kitoblar."],
           98, "qanday kitoblar? - qiziqarli kitoblar"),
        ch("«Akamning rejalari birma-bir ish bera boshladi.» «akamning» qaysi so‘roqqa javob beradi?",
           ["kimning?", "qanday?", "qayerda?", "nima?"],
           ["Kimning rejalari? — akamning rejalari."],
           98, "kimning rejalari? - akamning rejalari"),
        ch("«Oybarchinning eng katta orzusi bugun amalga oshdi.» «bugun» qaysi so‘roqqa javob beradi?",
           ["qachon?", "qanday?", "kimning?", "nimani?"],
           ["Qachon amalga oshdi? — bugun."],
           98, "qachon amalga oshdi? - bugun amalga oshdi"),
        ch("«Men hozir sizga ... tushuntirib beraman.» «sizga» qaysi so‘roqqa javob beradi?",
           ["kimga?", "kimning?", "qachon?", "nimani?"],
           ["Kimga tushuntirib beraman? — sizga."],
           99, "sizga sizga tushuntirib beraman"),
        ch("«Orzu qilish — ... (nimani?) tasavvur qilish demakdir.» Mos so‘zni tanlang.",
           ["kelajakni", "taqdirni", "olamni"],
           ["Orzu qilish — kelajakni tasavvur qilish."],
           99, "tasavvur qilish demakdir"),
        ch("«temirni qizig‘ida bosmoq» iborasining ma’nosi qaysi?",
           ["biror ishni ayni vaqtida qilmoq", "eplamoq, eplab bajarmoq", "muvaffaqiyatli bo‘lmoq",
            "biror ishni bajarishga kirishmoq"],
           ["Temir qizig‘ida bosiladi — ishni ayni vaqtida qilish kerak."],
           93, "biror ishni ayni vaqtida qilmoq"),
        ch("«bel bog‘lamoq» iborasining ma’nosi qaysi?",
           ["biror ishni bajarishga kirishmoq", "eplamoq, eplab bajarmoq", "har ishni abjirlik bilan bajarmoq",
            "muvaffaqiyatli bo‘lmoq"],
           ["bel bog‘lamoq — biror ishni bajarishga kirishmoq."],
           93, "biror ishni bajarishga kirishmoq"),
        ch("Muallif yondaftarga vazifalarni qanday tartibda yozishni tavsiya qiladi?",
           ["muhimligiga qarab ketma-ketlikda", "alifbo tartibida", "tasodifiy tartibda", "faqat dam olish kunlari"],
           ["Vazifalarni aniq vaqti, muhimligiga qarab ketma-ketlikda yozing."],
           94, "muhimligiga qarab ketma-ketlikda biting"),
        ch("Qaysi gap tavsiya mazmunida?",
           ["Kundalikdagi ishlarni darajalab, muhimlarini qizil rangda ajratib yozing.",
            "Mabodo chala ishlarim qolib ketsa, ularni keyingi kungi rejalarimga qo‘shaman.",
            "Men ancha yillardan beri yondaftar tutaman."],
           ["Tavsiya — maslahat beruvchi gap: «...ajratib yozing»."],
           96, "Kundalikdagi ishlarni darajalab, muhimlarini qizil rangda ajratib yozing"),
    ],
)

# 20 ─ Eskirgan so‘zlar
lesson(
    "Eskirgan so‘zlar",
    figures=[eskirgan21, eskirgan22, alisher, lugat13, jadval14, fel, lugat23, chavgon],
    cards=[
        rule("Eskirgan so‘zlar",
             "**Eskirgan so‘zlar** hozirgi kunda faol foydalanilmaydigan so‘zlar. Ular 2 turga bo‘linadi: "
             "1. **Tarixiy so‘zlar** — tushunchasi bilan birga eskirgan: mingboshi, sovut, botmon. "
             "2. **Arxaik so‘zlar** — o‘rnini boshqa so‘zga bo‘shatib bergan: cherik (askar), oraz (yuz), "
             "tilmoch (tarjimon).",
             106, "Eskirgan so‘zlar hozirgi kunda faol foydalanilmaydigan so‘zlardir",
             figs=["p106-eskirgan-sozlar", "p106-tarixiy-arxaik"]),
        card("«Bola Alisher» (Oybek)",
             "To‘rt yoshli Alisher majlisda odob bilan o‘tiradi va «ot choptirishdan fikr yugurtirish yaxshiroqdir» "
             "deydi. Keksa barlos «O‘qiting o‘g‘lonni!» deydi, savdogar oltin qadrini, sipoh bahodirlikni maslahat "
             "beradi. Alisher Mavlono Lutfiyning g‘azalini o‘qib, hammani hayratga soladi.",
             100, "ot choptirishdan fikr yugurtirish yaxshiroqdir", fig="p100-bola-alisher"),
        card("Matndagi so‘zlar",
             "**xipcha** — ingichka, nozikkina; **taqya** — gulsiz do‘ppi; **tuyg‘un** — sezgir; **sipoh** — jangchi, "
             "askar; **barlos** — urug‘ nomi; **ifrot** — haddan ziyod; **hassos** — o‘tkir bilimli, sezgir; "
             "**andalib** — bulbul; **sukut** — jimlik.",
             101, "sidirg‘a matodan tayyorlangan gulsiz do‘ppi", fig="p101-soz-izohlari"),
        card("So‘zlarning eskirgan shakli",
             "Oybek davr manzarasini yaqqol ko‘rsatish uchun eskirgan shakllarni qo‘llagan: **ko‘rarmisen** — "
             "ko‘rasanmi; **yoqtiramen** — yoqtiraman; **solurdi** — solardi; **ne** — nima. Qahramonlar "
             "fe’l-atvori: Alisher — odobli, G‘iyosiddin Kichkina — mamnun.",
             102, "Otniyaxshi ko‘rasanmi, Alisherbek?", figs=["p102-eski-shakllar", "p102-fel-atvor"]),
        card("Eskirgan so‘zlar lug‘ati",
             "**ulus** — el, xalq; **qozi** — sudya; **o‘lpon** — soliq turi; **mudarris** — madrasa o‘qituvchisi; "
             "**sovut** — jangchining temir kiyimi; **dubulg‘a** — temir bosh kiyim; **ziroat** — dehqonchilik; "
             "**suvoriy** — otliq askar; **chavgon** — ot minib o‘ynaladigan qadimiy o‘yin.",
             106, "mudarris madrasada dars beruvchi kishi", figs=["p107-eskirgan-lugat", "p124-eskirgan-izohlar"]),
    ],
    examples=[
        ex("Arxaik so‘z",
           "«cherik» so‘zi qaysi turdagi eskirgan so‘z?",
           ["cherik — askar.", "Tushuncha bor, faqat uning nomi boshqa so‘z bilan almashgan — arxaik."],
           "arxaik so‘z", 106, "cherik (askar), oraz (yuz), tilmoch (tarjimon)"),
        ex("Tarixiy so‘z",
           "«sovut» so‘zi qaysi turdagi eskirgan so‘z?",
           ["sovut — jangda kiyiladigan temir kiyim.", "Bugun bunday kiyim yo‘q — tushunchasi bilan eskirgan."],
           "tarixiy so‘z", 106, "mingboshi, sovut, botmon"),
    ],
    qs=[
        ch("Eskirgan so‘zlar qanday so‘zlar?",
           ["hozir faol ishlatilmaydigan so‘zlar", "yangi paydo bo‘lgan so‘zlar", "sheva so‘zlari",
            "chet tildan kirgan so‘zlar"],
           ["Eskirgan so‘zlar hozir faol foydalanilmaydi."],
           106, "Eskirgan so‘zlar hozirgi kunda faol foydalanilmaydigan"),
        ch("Tushunchasi bilan birga eskirgan so‘zlar qanday ataladi?",
           ["tarixiy so‘zlar", "arxaik so‘zlar", "sheva so‘zlari", "paronimlar"],
           ["Tarixiy so‘zlar tushunchasi bilan birga eskirgan."],
           106, "o‘zi ifodalagan tushuncha bilan birgalikda eskirgan so‘zlar"),
        ch("«tilmoch» so‘zi hozir qaysi so‘z bilan almashgan?",
           ["tarjimon", "askar", "yuz", "hokim"],
           ["tilmoch — tarjimon."],
           106, "tilmoch (tarjimon)"),
        ch("«oraz» so‘zining hozirgi ma’nosi qaysi?",
           ["yuz", "askar", "tarjimon", "soliq"],
           ["oraz — yuz."],
           106, "cherik (askar), oraz (yuz)"),
        ch("Qaysi so‘z tarixiy so‘z?",
           ["mingboshi", "cherik", "oraz", "tilmoch"],
           ["mingboshi — tushunchasi bilan eskirgan; qolganlari arxaik."],
           106, "mingboshi, sovut, botmon"),
        ch("«sipoh» so‘zining ma’nosi qaysi?",
           ["jangchi, askar", "bulbul", "jimlik", "haddan ziyod"],
           ["sipoh — jangchi, askar."],
           101, "sipoh jangchi, askar"),
        ch("«andalib» so‘zining ma’nosi qaysi?",
           ["bulbul", "jangchi", "do‘ppi", "olim"],
           ["andalib — bulbul."],
           101, "andalib bulbul 10 sukut"),
        ch("Alisher ot choptirishdan nimani afzal deydi?",
           ["fikr yugurtirishni", "savdo qilishni", "o‘q-yoy bilimini", "g‘azal yozishni"],
           ["«Ot choptirishdan fikr yugurtirish yaxshiroqdir»."],
           100, "ot choptirishdan fikr yugurtirish yaxshiroqdir"),
        ch("«ko‘rarmisen» so‘zining hozirgi shakli qaysi?",
           ["ko‘rasanmi", "ko‘rdingmi", "ko‘rasizmi", "ko‘rarmi"],
           ["Otni yaxshi ko‘rarmisen? — Otni yaxshi ko‘rasanmi?"],
           102, "Otni yaxshi ko‘rarmisen, Alisherbek?"),
        ch("«mudarris» kim?",
           ["madrasada dars beruvchi kishi", "sudya", "otliq askar", "daha oqsoqoli"],
           ["mudarris — madrasa o‘qituvchisi."],
           106, "mudarris madrasada dars beruvchi kishi"),
    ],
)

# 21 ─ Bo‘g‘in ko‘chirish
lesson(
    "Bo‘g‘in ko‘chirish qoidalari",
    figures=[ustun, bogin50, nusratjon, lugat24, bosqich],
    cards=[
        rule("Bo‘g‘in ko‘chirish (1)",
             "So‘z **bo‘g‘inga ajraladigan qismidan** ko‘chiriladi: ta-sav-vur (ta-savvur yoki tasav-vur). So‘z "
             "boshidagi yoki oxiridagi **yolg‘iz unli** yuqori satrda ham qoldirilmaydi, quyiga ham ko‘chirilmaydi: "
             "o-lima emas, oli-ma; mutola-a emas, muto-laa.",
             114, "So‘z bo‘g‘inga ajraladigan qismidan ko‘chiriladi", fig="p114-bogin-kochirish"),
        rule("Bo‘g‘in ko‘chirish (2)",
             "**Tutuq belgisi** doim yuqori satrda qoladi: ma’-lum, ta’-lim. **Sh, ch, ng** birga ko‘chiriladi: "
             "ko-shona, pi-choq, de-ngiz, ko‘-ngil. 5-«A» sinf, 15-xonadon, 250 g, 12 cm, 18-yanvar kabilar "
             "ajratilmaydi. A. J. Jabborov kabilarda qisqartma ism familiyadan ajratilmaydi.",
             114, "Tutuq belgisi ko‘chirish chegarasida doim yuqori satrda qoladi", fig="p124-bogin-kochirish"),
        card("«Qanot qoqqan orzular» (Hilola Hamdamova)",
             "Kulol Sobir otaning nabirasi Nusratjon «Yosh hunarmand» tanloviga hushtaklar yasadi. Nig‘mat bezori "
             "uni yiqitib, hushtaklar sindi. Nusratjon hech kimga shikoyat qilmay, uch kecha qaytadan yasadi; ustozi "
             "Ravshan aka uni tanlovga olib bordi va u birinchi o‘rinni oldi.",
             108, "Bobosi ikkovi loy pishitishdi, hushtaklar yasab, olovda quritishdi", fig="p108-nusratjon"),
        card("Matndagi so‘zlar",
             "**pishitmoq** — ishlov bermoq, me’yoriga yetkazmoq; **shudgor** — haydalgan, chopilgan yer; "
             "**taroshlamoq** — silliq, tekis qilmoq; **shohsupa** — g‘oliblar chiqadigan balandlik; **zambil** — "
             "yuk tashish vositasi; **halovatini yo‘qotmoq** — tinchligini yo‘qotmoq.",
             109, "silliq, tekis qilmoq", fig="p109-soz-izohlari"),
        card("Kulolchilik bosqichlari",
             "Hikoyaga ko‘ra: loyni pishitish → buyumni yasash → olovda quritish → taroshlash → rang berish.",
             113, "yasalgan buyumlarni olovda quritish", fig="p113-kulolchilik-bosqichlari"),
    ],
    examples=[
        ex("Tasavvur",
           "«tasavvur» so‘zini qatordan qatorga qanday ko‘chirish mumkin?",
           ["Bo‘g‘inlar: ta-sav-vur.", "Bo‘g‘in chegarasidan ko‘chiriladi."],
           "ta-savvur yoki tasav-vur", 114, "ta-sav-vur (ta-savvur yoki tasav-vur)"),
    ],
    qs=[
        ch("Qaysi ko‘chirish to‘g‘ri?",
           ["oli-ma", "o-lima", "olim-a"],
           ["Yolg‘iz unli satrda qoldirilmaydi: oli-ma."],
           114, "o-lima emas, oli-ma"),
        ch("Qaysi ko‘chirish to‘g‘ri?",
           ["muto-laa", "mutola-a", "mutol-aa"],
           ["Oxirgi yolg‘iz unli ko‘chirilmaydi: muto-laa."],
           114, "mutola-a emas, muto-laa"),
        ch("Tutuq belgisi ko‘chirishda qayerda qoladi?",
           ["doim yuqori satrda", "doim quyi satrda", "ixtiyoriy"],
           ["Tutuq belgisi doim yuqori satrda qoladi: ma’-lum."],
           114, "Tutuq belgisi ko‘chirish chegarasida doim yuqori satrda qoladi"),
        ch("Qaysi ko‘chirish to‘g‘ri?",
           ["ta’-lim", "ta-’lim", "t-a’lim"],
           ["Tutuq belgisi yuqori satrda qoladi: ta’-lim."],
           124, "ta‘-lim ta-‘lim"),
        ch("Qaysi ko‘chirish to‘g‘ri?",
           ["de-ngiz", "den-giz", "deng-iz"],
           ["ng birga ko‘chiriladi: de-ngiz."],
           114, "ko-shona, pi-choq, de-ngiz"),
        ch("Qaysi so‘zni bo‘g‘in ko‘chirib bo‘lmaydi?",
           ["omad", "jur’at", "peshona", "hunarmand"],
           ["omad: o-mad bo‘lsa, yolg‘iz unli qoladi — ko‘chirilmaydi."],
           114, "Bo‘g‘in ko‘chiriladi omad jur‘-at"),
        ch("Qaysi birikma qatordan qatorga ajratib ko‘chirilmaydi?",
           ["18-yanvar", "katta uy", "yangi kitob"],
           ["18-yanvar kabi birikmalar ajratilmaydi."],
           114, "18-yanvar kabi birikmalar bir-biridan ajratilmaydi"),
        ch("Nusratjon kimning nabirasi edi?",
           ["mashhur kulol Sobir otaning", "Ravshan akaning", "Nig‘matning", "rassomning"],
           ["U mashhur kulol Sobir otaning nabirasi."],
           108, "mashhur kulol Sobir otaning nabirasi"),
        ch("Hushtaklari singach, Nusratjon nima qildi?",
           ["hech kimga aytmay, uch kecha qaytadan yasadi", "Nig‘mat ustidan shikoyat qildi",
            "tanlovdan voz kechdi", "bobosiga yig‘lab aytdi"],
           ["«Uch kecha shu ish bilan ovora bo‘ldi.»"],
           108, "Uch kecha shu ish bilan ovora bo‘ldi"),
        ch("«taroshlamoq» so‘zining ma’nosi qaysi?",
           ["silliq, tekis qilmoq", "haydalgan, chopilgan yer", "yuk tashish vositasi", "ishlov bermoq"],
           ["taroshlamoq — silliq, tekis qilmoq."],
           109, "silliq, tekis qilmoq"),
    ],
)

# 22 ─ Olmoshlar
lesson(
    "Kishilik va so‘roq olmoshlari",
    figures=[gaplar33, jadval34, qurbaqa],
    cards=[
        rule("Olmosh",
             "**Olmoshlar** boshqa so‘z yoki gap o‘rnida keladi, unga ishora qiladi. Alisherning orzulari ko‘p. **U** "
             "kelajakda fazogir bo‘lmoqchi (u — Alisher o‘rnida). Bolalarning niyatlari **shu**: dunyoda tinchlik "
             "bo‘lsin (shu — butun gapga ishora).",
             115, "Olmoshlar boshqa so‘z yoki gap o‘rnida almashib keladi", fig="p115-gaplar"),
        rule("Kishilik va so‘roq olmoshlari",
             "**Kishilik olmoshlari** (men, sen, u, biz, siz, ular) shaxslarga ishora qiladi: Men shu yili 12 yoshga "
             "to‘laman. **So‘roq olmoshlari** so‘roqni bildiradi: kim?, nima?, qachon?, qayer?, qaysi?, qanday?, "
             "nega?, qancha? Masalan: Kimlar sayohatga chiqishni xohlaydi?",
             115, "So‘roq olmoshlari so‘roqni bildiradigan barcha so‘zlardir", fig="p115-olmosh-tahlili"),
        card("Qurbaqalar musobaqasi (audiomatn)",
             "Baland minoraga birinchi chiqqan g‘olib bo‘ladi. Tomoshabinlar «hech kim chiqolmaydi» deyishdi, "
             "ishtirokchilar birin-ketin tark etdi. Faqat bitta qurbaqa chiqdi — u kar ekan. Hissa: badgumon "
             "kimsalar umidingizni sindirishiga yo‘l qo‘ymang.",
             118, "G‘olibning bu holatidan bilibdilarki, u kar ekan", fig="p117-qurbaqa"),
        card("Darak gapdan so‘roq gapga",
             "So‘roq olmoshi bilan darak gapni so‘roq gapga aylantiramiz: Nusratjon tanlov haqida ustozidan "
             "eshitdi. — Nusratjon tanlov haqida **kimdan** eshitdi?",
             116, "Darak gaplarni so‘roq gaplarga aylantirib yozing"),
    ],
    examples=[
        ex("Kimga ishora qiladi?",
           "«U ko‘zini ochganida yuqori sinfda o‘qiydigan Nig‘mat bezori tepasida turardi.» «U» kimga ishora qiladi?",
           ["Ko‘zini ochgan — yiqilgan bola.", "Yiqilgan bola — Nusratjon."],
           "Nusratjonga", 115, "U ko‘zini ochganida yuqori sinfda o‘qiydigan"),
    ],
    qs=[
        ch("Qaysi so‘z kishilik olmoshi?",
           ["biz", "kim", "qachon", "qayer"],
           ["men, sen, u, biz, siz, ular — kishilik olmoshlari."],
           115, "Kishilik olmoshlari (men, sen, u, biz, siz"),
        ch("Qaysi so‘z so‘roq olmoshi?",
           ["qancha", "men", "ular", "siz"],
           ["qancha? — so‘roq olmoshi."],
           115, "qayer?, qaysi?, qanday?, nega?, qancha?"),
        ch("«Bolalarning niyatlari shu: dunyoda tinchlik bo‘lsin.» «shu» nimaga ishora qiladi?",
           ["butun bir gapga", "bitta so‘zga", "bolalarga", "dunyoga"],
           ["Shu olmoshi butun bir gapga ishora qilmoqda."],
           115, "Shu olmoshi butun bir gapga ishora qilmoqda"),
        ch("Kishilik olmoshlarining vazifasi nima?",
           ["shaxslarga ishora qilish", "so‘roqni bildirish", "belgini bildirish", "sanoqni bildirish"],
           ["Kishilik olmoshlari shaxslarga ishora qiladi."],
           115, "vazifasi shaxslarga ishora qilishdir"),
        ch("«Men “O‘quvchim betob bo‘lib qoldi” degan xabar jo‘natdim.» «Men» kim?",
           ["Ravshan aka", "Nusratjon", "Nig‘mat", "Nusratjonning bobosi"],
           ["Buni ustoz Ravshan aka aytgan."],
           115, "degan xabar jo‘natdim"),
        ch("«Ular maktabga kelganida darvoza oldida “Tez yordam” mashinasi turardi.» «Ular» kimlar?",
           ["Nusratjon va ustozi", "Nig‘mat va do‘stlari", "bobosi va shogirdi", "tanlov ishtirokchilari"],
           ["Tanlovdan Nusratjon va ustozi qaytishgan."],
           115, "Ular maktabga kelganida darvoza oldida"),
        ch("Qurbaqalar musobaqasining sharti nima edi?",
           ["baland minoraga birinchi chiqqan g‘olib bo‘ladi", "eng uzoqqa sakragan g‘olib bo‘ladi",
            "eng tez suzgan g‘olib bo‘ladi", "eng baland ovozli g‘olib bo‘ladi"],
           ["Minoraga birinchi chiqqan ishtirokchi g‘olib bo‘ladi."],
           118, "baland minoraga birinchi bo‘lib chiqqan ishtirokchi g‘olib bo‘lishi aytilibdi"),
        ch("G‘olib qurbaqa nega tomoshabinlar gapiga e’tibor bermadi?",
           ["u kar edi", "u eng kuchli edi", "u hakam edi", "u tomoshabinlarni ko‘rmadi"],
           ["G‘olib kar ekan — gaplarni eshitmagan."],
           118, "G‘olibning bu holatidan bilibdilarki, u kar ekan"),
        ch("Audiomatndan qanday xulosa chiqadi?",
           ["O‘zingga ishon — maqsadingga yet.", "Ko‘pchilikning gapiga kir.", "Musobaqaga qatnashma.",
            "Kuchlilar doim yutadi."],
           ["Xulosa: o‘zingga ishon — maqsadingga yet."],
           118, "O‘zingga ishon - maqsadingga yet"),
        txt("«Nusratjon xaltasini olib hovliga chiqdi.» Shu gapdan (qayerga?) so‘rog‘i bilan so‘roq gap tuzilsa, "
            "qaysi so‘roq olmoshi ishlatiladi? Faqat olmoshni yozing.",
            "qayerga", ["Nusratjon xaltasini olib qayerga chiqdi?"],
            116, "Nusratjon xaltasini olib hovliga chiqdi"),
    ],
)

# 23 ─ Maqollar matnda
lesson(
    "Maqollar matnda",
    figures=[maqol42, maqol43, maqol44],
    cards=[
        rule("Maqollar matnda",
             "Maqollar fikrni boyitish, dalillash hamda uning ta’sirchanligini oshirishga yordam beradi. Ular matnga "
             "asosan **ko‘chirma gap** shaklida kiritiladi: Ota-bobolarimiz bejiz: «Qari bilganni pari bilmas», — "
             "deyishmaydi. «Vaqting ketdi — naqding ketdi», — degan dono xalqimiz.",
             120, "Maqollar fikrni boyitish, dalillash hamda uning ta‘sirchanligini oshirishga yordam beradi",
             fig="p120-maqollar"),
        card("Qaysi maqol qayerga?",
             "Do‘stlik — «Do‘st so‘zini tashlama, Tashlab, boshing qashlama». Yaxshi nom — «Yaxshidan bog‘ qolar, "
             "Yomondan — dog‘». Mehnat — «Mehnat — rohatning poydevori». So‘z va odob — «Til — aql tarozisi».",
             120, "Mehnat - rohatning poydevori", fig="p120-qoyish-uchun-maqollar"),
        card("«Bolalik dunyosi — beg‘ubor dunyo»",
             "Matn bosqichlari: reja (Bolalik — hayotning eng quvnoq pallasi; Biz baxtli bolalarmiz; Kelajagim "
             "tasavvurimda), boshlanma tanlash, maqol qo‘shish (Aql ko‘pga yetkazar, Hunar — ko‘kka), tahrir.",
             121, "Bolalik - hayotning eng quvnoq pallasi", fig="p122-maqollar"),
        card("Hikoya va maqollar",
             "Nig‘matga: «Birovga choh qazima, o‘zing tushasan». Nusratjonga: «Ahdi borning baxti bor», «Jon "
             "koyitmay, ish bitmas».",
             112, "Birovga choh qazima, o‘zing tushasan"),
    ],
    examples=[
        ex("Maqolni gapga kiritamiz",
           "«Vaqting ketdi — naqding ketdi» maqolini «degan dono xalqimiz» so‘zlari bilan gapga kiriting.",
           ["Maqol qo‘shtirnoqqa olinadi.", "Undan keyin vergul, tire va muallif gapi keladi."],
           "«Vaqting ketdi — naqding ketdi», — degan dono xalqimiz.", 120, "degan dono xalqimiz"),
    ],
    qs=[
        ch("Maqollar matnga asosan qanday shaklda kiritiladi?",
           ["ko‘chirma gap shaklida", "sarlavha shaklida", "izoh shaklida", "jadval shaklida"],
           ["Maqollar asosan ko‘chirma gap shaklida kiritiladi."],
           120, "Ular matnga asosan ko‘chirma gap shaklida kiritiladi"),
        ch("Do‘stlik haqidagi maqol qaysi?",
           ["Do‘st so‘zini tashlama, Tashlab, boshing qashlama.", "Til — aql tarozisi.",
            "Mehnat — rohatning poydevori.", "Yaxshidan bog‘ qolar, Yomondan — dog‘."],
           ["Do‘st so‘zini tashlama — do‘stlik haqida."],
           120, "Do‘st so‘zini tashlama"),
        ch("«Insonning so‘zi uning xulq-atvori va odobidan darak beradi.» Qaysi maqol mos?",
           ["Til — aql tarozisi.", "Ko‘pdan quyon qochib qutulmas.", "Vataning tinch — sen tinch.",
            "Mehnat — rohatning poydevori."],
           ["So‘z haqida: Til — aql tarozisi."],
           120, "Til - aql tarozisi"),
        ch("Yaxshi nom qoldirish haqida qaysi maqol?",
           ["Yaxshidan bog‘ qolar, Yomondan — dog‘.", "Til — aql tarozisi.",
            "Tikansiz gul bo‘lmas, Mashaqqatsiz — hunar.", "Ko‘pdan quyon qochib qutulmas."],
           ["Yaxshidan bog‘ qolar — yaxshi nom haqida."],
           120, "Yaxshidan bog‘ qolar, Yomondan - dog‘"),
        ch("Maqolni to‘ldiring: «Tikansiz gul bo‘lmas, Mashaqqatsiz — ...»",
           ["hunar", "baxt", "do‘st", "oltin"],
           ["Tikansiz gul bo‘lmas, Mashaqqatsiz — hunar."],
           120, "Mashaqqatsiz - hunar"),
        ch("Maqolni to‘ldiring: «Daraxt yaprog‘i bilan ko‘rkam, Odam — ...»",
           ["mehnati bilan", "kiyimi bilan", "boyligi bilan", "so‘zi bilan"],
           ["Odam mehnati bilan ko‘rkam."],
           120, "Odam mehnati bilan"),
        ch("Maqolni to‘ldiring: «Aql ko‘pga yetkazar, Hunar — ...»",
           ["ko‘kka", "yerga", "uyga", "elga"],
           ["Aql ko‘pga yetkazar, Hunar — ko‘kka."],
           122, "Aql ko‘pga yetkazar"),
        ch("Maqolni to‘ldiring: «Bilagi zo‘r birni yiqar, Bilimi zo‘r — ...»",
           ["mingni", "o‘nni", "yuzni", "hammani"],
           ["Bilagi zo‘r birni yiqar, Bilimi zo‘r — mingni."],
           122, "Bilagi zo‘r birni yiqar"),
        ch("Nig‘matning xatti-harakatiga qaysi maqol mos?",
           ["Birovga choh qazima, o‘zing tushasan.", "Ahdi borning baxti bor.", "Jon koyitmay, ish bitmas.",
            "Intilgan elga yoqar."],
           ["Nig‘mat boshqani yiqitdi, keyin o‘zi yiqildi."],
           112, "Birovga choh qazima, o‘zing tushasan"),
        ch("Nusratjonning qat’iyatiga qaysi maqol mos?",
           ["Ahdi borning baxti bor.", "Bezoridan hamma bezor.", "Birovga choh qazima, o‘zing tushasan.",
            "Beqo‘nimga qo‘nim yo‘q."],
           ["Nusratjon ahdidan qaytmadi va g‘olib bo‘ldi."],
           112, "Ahdi borning baxti bor"),
    ],
)

sys.exit(finish())
