"""Ona tili 7-sinf, 2-mavzu: Zamonamiz qahramonlari (PDF 14–23)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 2, "Zamonamiz qahramonlari", "grade7/g7-ch02-qahramonlar.json", first=2)

D = "ona-tili-7/"
kasblar = pic(D + "p014-kasblar.webp", 14, "88,238,500,755", raw=True)
shifokorlar = pic(D + "p016-shifokorlar.webp", 16, "70,214,550,591", raw=True)
mayoq = pic(D + "p017-yolboshchi.webp", 17, "0,542,595,842", raw=True)
manolar = pic(D + "p019-soz-manolari.webp", 19, "42,108,521,408", raw=True)
shakldosh = pic(D + "p020-shakldosh-sozlar.webp", 20, "69,100,550,133", raw=True)
fonetik = pic(D + "p020-fonetik-hodisalar.webp", 20, "70,600,548,760", raw=True)
olima = pic(D + "p021-dilfuza-egamberdiyeva.webp", 21, "1")
bokschi = pic(D + "p021-bahodir-jalolov.webp", 21, "2")
tadbirkor = pic(D + "p021-akmaljon-usvaliyev.webp", 21, "3")
gholib = pic(D + "p022-qahramon.webp", 22, "1")
muza = pic(D + "p023-muza.webp", 23, "1")
opoqi = pic(D + "p023-opoqi.webp", 23, "2")

# 2 ─ Fe’lning munosabat shakllari
lesson(
    "Fe’lning munosabat shakllari",
    figures=[kasblar, shifokorlar, mayoq, olima, bokschi, tadbirkor, gholib],
    cards=[
        rule("Munosabat shakllari",
             "Fe’lning **munosabat shakllari** uning boshqa so‘zlar bilan bog‘lanishiga va so‘zlovchining maqsadini "
             "ifodalashga xizmat qiladi. **Zamon**, **shaxs-son** va **-sa** qo‘shimchalari munosabat shakllari "
             "sanaladi. Bu shakllarni olgan fe’l odatda gap oxirida — **kesim** vazifasida keladi.",
             15, "Zamon, shaxs-son va -sa qo‘shimchalari munosabat shakllari sanaladi", fig="p014-kasblar"),
        rule("Maqsad, buyruq, istak",
             "Asqar yana o‘z ishiga qayt**moqchi** (-moqchi — maqsad). Ukangga ayt: tezroq kel**sin** (-sin — buyruq). "
             "Qani edi, qizim ham baxtini top**sa** (-sa — istak-xohish; «qani edi» ma’noni kuchaytiradi). Shakllar "
             "ketma-ket kelishi (chaqir/di/m) yoki ko‘rsatkichsiz bo‘lishi (yugur, tanla) mumkin.",
             15, "3-gapda -sa shakli so‘zlovchining istak-xohishini ifodalayapti"),
        card("«Qahramonlar nega kerak?» (Ibrohim Aziz)",
             "Inson qahramonsiz, oldinga undab turuvchi **mayoq**siz yashashi mushkul. Amir Temur, Jaloliddin "
             "Manguberdi — barcha davrlar qahramonlari, lekin ular bilan oramizda katta vaqt masofasi bor. Biz o‘z "
             "zamonamiz qahramonlarini ham izlaymiz.",
             17, "Inson qahramonsiz, oldinga undab turuvchi mayoqsiz yashashi mushkul",
             figs=["p017-yolboshchi", "p022-qahramon"]),
        card("Zamonamiz qahramonlari",
             "**Bahodir Jalolov** — bokschi, 2019-yil jahon, 2020-yil Olimpiada chempioni. **Dilfuza Egamberdiyeva** — "
             "mikrobiolog olima, UNESCO va L’OREAL «Olima ayol» mukofoti sohibi. **Akmaljon Usvaliyev** — fidoyi "
             "tadbirkor, 40 ga yaqin shogird yetishtirgan.",
             21, "2020-yili Olimpiada chempioni",
             figs=["p021-bahodir-jalolov", "p021-dilfuza-egamberdiyeva", "p021-akmaljon-usvaliyev"]),
        card("Shifokorlar — qahramonlar",
             "Shifokorlar salomatligimiz posbonlaridir. Vazifasini sidqidildan bajarib, kezi kelganda jonini ayamay "
             "kasallikka qarshi kurashgan shifokorni zamonamiz qahramoni deyish mumkin.",
             16, "Shifokorlar salomatligimiz posbonlaridir", fig="p016-shifokorlar"),
    ],
    examples=[
        ex("Shaklni aniqlaymiz",
           "«yoysin» fe’lining munosabat shaklini aniqlang.",
           ["-sin — buyruq ma’nosi.", "Kim yoysin? — u: III shaxs, birlik."],
           "buyruq, III shaxs, birlikda", 15, "yoysin (buyruq, III shaxs, birlikda)"),
    ],
    qs=[
        ch("«Asqar yana o‘z ishiga qaytmoqchi.» -moqchi nimani ifodalaydi?",
           ["maqsadni", "buyruqni", "istak-xohishni", "o‘tgan zamonni"],
           ["-moqchi Asqarning qaytish maqsadida ekanini bildiradi."],
           15, "1-gapda -moqchi munosabat qo‘shimchasi"),
        ch("«Ukangga ayt: tezroq kelsin.» -sin nimani ifodalaydi?",
           ["buyruqni", "maqsadni", "istak-xohishni", "inkorni"],
           ["-sin so‘zlovchining buyrug‘ini ifodalaydi."],
           15, "2-gapda -sin munosabat qo‘shimchasi so‘zlovchining buyrug‘ini ifodalashga xizmat qilgan"),
        ch("«Qani edi, qizim ham baxtini topsa.» -sa nimani ifodalaydi?",
           ["istak-xohishni", "buyruqni", "maqsadni", "kelasi zamonni"],
           ["-sa so‘zlovchining istak-xohishini ifodalaydi."],
           15, "3-gapda -sa shakli so‘zlovchining istak-xohishini ifodalayapti"),
        ch("Qaysilar munosabat shakllari sanaladi?",
           ["zamon, shaxs-son va -sa qo‘shimchalari", "kelishik qo‘shimchalari", "egalik qo‘shimchalari",
            "so‘z yasovchi qo‘shimchalar"],
           ["Zamon, shaxs-son va -sa qo‘shimchalari munosabat shakllari."],
           15, "Zamon, shaxs-son va -sa qo‘shimchalari munosabat shakllari sanaladi"),
        ch("Munosabat shakllarini olgan fe’l gapda odatda qaysi vazifada keladi?",
           ["kesim", "ega", "to‘ldiruvchi", "aniqlovchi"],
           ["Bunday fe’l odatda gap oxirida, kesim vazifasida keladi."],
           15, "odatda gap oxirida (kesim vazifasida) keladi"),
        ch("Qaysi fe’l munosabat shakli ko‘rsatkichsiz?",
           ["tanla", "chaqirdim", "istasam", "yoysin"],
           ["tanla, yugur — ko‘rsatkichsiz shakl."],
           15, "bo‘lishi ham (yugur, tanla) mumkin"),
        ch("«yoyadi» fe’li qanday shaklda?",
           ["doimiy ish-harakat, III shaxs, birlikda", "buyruq, III shaxs, birlikda", "istak, I shaxs, birlikda",
            "o‘tgan zamon, II shaxs"],
           ["yoyadi — doimiy ish-harakat, III shaxs, birlik."],
           15, "yoyadi (doimiy ish-harakat, III shaxs, birlikda)"),
        ch("«Inson qahramonsiz, oldinga undab turuvchi mayoqsiz yashashi mushkul.» «mayoq» bu yerda qanday ma’noda?",
           ["yo‘lboshchi — qahramon", "kemalarga yo‘l ko‘rsatuvchi inshoot", "mash’ala ko‘targan odam", "chiroq"],
           ["Mayoq — ko‘chma ma’noda yo‘lboshchi, qahramon."],
           17, "oldinga undab turuvchi mayoqsiz"),
        ch("Muallif tarixiy qahramonlarni nega «yonimizda his qilolmaymiz» deydi?",
           ["hayot tarzimiz va fikrlashimiz o‘rtasida katta vaqt masofasi bor", "ular haqida ma’lumot yo‘q",
            "ular qahramon emas", "ularni hech kim bilmaydi"],
           ["Hayot tarzimiz, fikrlash yo‘sinimiz o‘rtasida katta vaqt masofasi bor."],
           17, "shunchalik katta vaqt masofasi borki"),
        ch("Bahodir Jalolov 2020-yili qanday g‘alabaga erishgan?",
           ["Olimpiada chempioni bo‘lgan", "jahon chempioni bo‘lgan", "Osiyo chempioni bo‘lgan",
            "«Jasorat» medalini olgan"],
           ["2019-yil jahon, 2020-yil Olimpiada chempioni."],
           21, "2020-yili Olimpiada chempioni"),
    ],
)

# 3 ─ Fonetik hodisalar va shakldosh so‘zlar
lesson(
    "Fonetik hodisalar va shakldosh so‘zlar",
    figures=[fonetik, shakldosh, manolar, muza, opoqi],
    cards=[
        rule("Fonetik hodisalar",
             "So‘zga qo‘shimcha qo‘shilganda yoki so‘zlar qo‘shilganda tovushlar o‘zgaradi: "
             "**tovush almashishi** — yosh + a = yasha; **tovush ortishi** — o‘sha + day = o‘shanday; "
             "**tovush tushishi** — qila olmaymiz = qilolmaymiz.",
             20, "yasha (tovush almashishi)", fig="p020-fonetik-hodisalar"),
        rule("Shakldosh so‘zlar",
             "Shakli bir xil, ma’nosi har xil so‘zlar **shakldosh so‘zlar** deyiladi. Masalan: **dunyo** — 1) olam, "
             "koinot; 2) boylik, davlat. Shakldosh o‘zaklar: yosh, til, yon, dunyo, o‘ch, ort, bor.",
             19, "Ushbu so‘zlarning o‘zaklari shakldosh so‘zlar sanaladi", fig="p020-shakldosh-sozlar"),
        card("Bir so‘z — bir necha ma’no",
             "**kundalik** — odatdagi holat; kuzatishlar yoziladigan daftar. **qahramon** — botir shaxs; voqeaga "
             "sababchi inson. **yulduz** — nur sochuvchi osmon jismi; elga tanilgan shaxs. **davr** — sulola bilan "
             "bog‘liq vaqt; avlod yashagan zamon.",
             19, "elga tanilgan, shuhrat qozongan shaxs", fig="p019-soz-manolari"),
        card("«Muzey»dagi muzika",
             "**Musiqa** yunoncha «muzika» so‘zidan olingan, «muzalar san’ati» degani. **Muzey** so‘zining ildizi ham "
             "shunga borib taqaladi — «muzalar ibodatxonasi». Muzalar — she’riyat, san’at va fan homiylari bo‘lgan "
             "9 ma’bud (Eshqobil Shukur).",
             23, "ham tub ildizi shunga borib taqaladi", fig="p023-muza"),
        card("Opoqi kim: buvimi yoki bobo?",
             "«Opoqi» Toshkent shevasida yoshi katta ayollarga, asosan buvilarga hurmat bilan murojaat. Farg‘ona "
             "vodiysining ba’zi joylarida esa boboga nisbatan ishlatiladi. Sheva so‘zining adabiy tildagi ma’nosini "
             "bilish kerak (Orif Tolib).",
             23, "Toshkent shevasida yoshi katta ayollarga hurmat bilan murojaatda", fig="p023-opoqi"),
    ],
    examples=[
        ex("Hodisani aniqlaymiz",
           "«qayril» so‘zida qanday fonetik hodisa bor?",
           ["qayir + il.", "Ikkinchi bo‘g‘indagi i tushib qoldi."],
           "tovush tushishi", 20, "achchiq qayril angla"),
    ],
    qs=[
        ch("«yosh + a = yasha» qanday fonetik hodisa?",
           ["tovush almashishi", "tovush ortishi", "tovush tushishi"],
           ["o tovushi a ga almashgan."],
           20, "yasha (tovush almashishi)"),
        ch("«o‘sha + day = o‘shanday» qanday fonetik hodisa?",
           ["tovush ortishi", "tovush tushishi", "tovush almashishi"],
           ["n tovushi ortgan."],
           20, "o‘shanday (tovush ortishi)"),
        ch("«qila olmaymiz → qilolmaymiz» qanday fonetik hodisa?",
           ["tovush tushishi", "tovush ortishi", "tovush almashishi"],
           ["a tovushi tushib qolgan."],
           20, "qilolmaymiz (tovush tushishi)"),
        ch("«ikkala» so‘zida qanday fonetik hodisa bor?",
           ["tovush tushishi", "tovush ortishi", "tovush almashishi"],
           ["ikki + ala: i tovushi tushgan."],
           20, "unda ikkala qaynoq"),
        ch("«achchiq» so‘zida qanday fonetik hodisa bor?",
           ["tovush ortishi", "tovush tushishi", "tovush almashishi"],
           ["Talaffuzda ch tovushi ortgan."],
           20, "achchiq qayril angla"),
        ch("Shakldosh so‘zlar qanday so‘zlar?",
           ["shakli bir xil, ma’nosi har xil so‘zlar", "ma’nosi bir xil, shakli har xil so‘zlar",
            "ma’nosi qarama-qarshi so‘zlar", "boshqa tildan kirgan so‘zlar"],
           ["dunyo (olam) va dunyo (boylik) — shakldosh."],
           19, "Ushbu so‘zlarning o‘zaklari shakldosh so‘zlar sanaladi"),
        ch("«dunyo» so‘zining «olam, koinot» ma’nosidan boshqa ma’nosi qaysi?",
           ["boylik, davlat", "zamon, davr", "xalq, el", "shahar"],
           ["Dunyo — 2) boylik, davlat."],
           19, "Dunyo (ot so‘z turkumi) – olam, koinot"),
        ch("«yulduz» so‘zining osmon jismidan boshqa ma’nosi qaysi?",
           ["elga tanilgan, shuhrat qozongan shaxs", "botir, dovyurak shaxs", "kunda bo‘ladigan holat",
            "avlod yashagan vaqt"],
           ["yulduz — elga tanilgan, shuhrat qozongan shaxs."],
           19, "elga tanilgan, shuhrat qozongan shaxs"),
        ch("«Opoqi» so‘zi Toshkent shevasida kimga nisbatan ishlatiladi?",
           ["yoshi katta ayollarga, asosan buvilarga", "faqat bobolarga", "opa-singillarga", "o‘qituvchilarga"],
           ["Toshkent shevasida yoshi katta ayollarga hurmat bilan murojaat."],
           23, "Toshkent shevasida yoshi katta ayollarga hurmat bilan murojaatda"),
        ch("«Musiqa» so‘zi qaysi tildan olingan?",
           ["yunon tilidan", "arab tilidan", "fors tilidan", "rus tilidan"],
           ["Musiqa yunoncha «muzika» so‘zidan olingan."],
           23, "so‘zidan olingan bo‘lib, uning tub ildizi"),
    ],
)

sys.exit(finish())
