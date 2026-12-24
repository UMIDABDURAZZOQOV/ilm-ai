"""Ona tili 7-sinf, 13-mavzu: Tutilmay gapiraman (PDF 125–132)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 13, "Tutilmay gapiraman", "grade7/g7-ch13-nutq.json", first=24)

D = "ona-tili-7/"
vaziyatlar = pic(D + "p125-nutq-vaziyatlari.webp", 125, "35,335,490,760", raw=True)
doska = pic(D + "p126-doska-oldida.webp", 126, "71,535,281,732", raw=True)
nesin = pic(D + "p128-aziz-nesin.webp", 128, "352,122,508,316", raw=True)
ifodali = pic(D + "p130-ifodali-oqish.webp", 130, "54,215,550,415", raw=True)
kitobxon = pic(D + "p132-yosh-kitobxon.webp", 132, "70,475,549,618", raw=True)

# 24 ─ Gap urg‘usi va ravon nutq
lesson(
    "Gap urg‘usi va ravon nutq",
    figures=[vaziyatlar, doska, ifodali, kitobxon],
    cards=[
        rule("Gap urg‘usi",
             "Gapdagi bir bo‘lakning boshqalariga nisbatan **kuchliroq, ta’kidlab** talaffuz qilinishi "
             "**gap urg‘usi** yoki **mantiqiy urg‘u** deyiladi. U gapda e’tibor qaratilgan asosiy jihatni "
             "ko‘rsatadi: **Sojida** birinchi o‘rinni oldi (boshqa kishi emas, aynan Sojida).",
             127, "kuchliroq, ta‘kidlab talaffuz qilinishiga gap urg‘usi"),
        rule("Yozuvda urg‘uli bo‘lakning o‘rni",
             "Og‘zaki nutqda gap urg‘usining o‘rni erkin. Yozuvda esa urg‘u olgan bo‘lak **kesimdan bitta oldin** "
             "turgani ma’qul: Sojida teatrga **kecha** borgan edi (qachon?); Sojida kecha **teatrga** borgan edi "
             "(qayerga?). Notiqlik (ritorika)da gap urg‘usi muhim vosita.",
             127, "kesimdan bitta oldin joylashgani ma‘qul"),
        card("Gapirishdan qo‘rqish",
             "Ko‘pchilik oldida so‘zlashdan, izza bo‘lishdan cho‘chish ilmiy tilda **peyrofobiya** deyiladi. "
             "Xatolar uchun koyish, tanqid va kulgidan hadiksirash — **atixifobiya**. Maslahat: kundalik tuting, "
             "fikringizni yozib, do‘stingizdan mulohaza so‘rang.",
             126, "Bu holat ilmiy tilda peyrofobiya deb ataladi", figs=["p126-doska-oldida"]),
        card("Omma oldida so‘zlash",
             "Jamoat joylarida va omma oldida so‘zlash yaqinlar bilan suhbatdan farq qiladi: nutq aniq, "
             "ishonchli va ta’sirli bo‘lishi kerak. Juda tez gapirish, tutilish — keng tarqalgan kamchiliklar.",
             126, "Jamoat joylarida va omma oldida so‘zlashning", figs=["p125-nutq-vaziyatlari"]),
        card("Hasan she’r aytdi",
             "Tortinchoq Hasan ko‘zini yumib bo‘lsa ham she’rni to‘xtamasdan aytdi. Ustozi: «Ko‘pchilikning "
             "oldida she’r aytishning hech qanday qo‘rqinchli joyi yo‘q ekan». Nutqiy ravonlikka tinimsiz mashq "
             "orqali erishiladi.",
             129, "she‘r aytishning hech qanday qo‘rqinchli joyi yo‘q ekan",
             figs=["p130-ifodali-oqish", "p132-yosh-kitobxon"]),
    ],
    examples=[
        ex("Urg‘u ma’noni o‘zgartiradi",
           "«Sojida birinchi o‘rinni oldi» gapida «birinchi» so‘zi urg‘u bilan aytilsa, nima ta’kidlanadi?",
           ["Urg‘u olgan bo‘lak asosiy jihatni ko‘rsatadi.", "«birinchi» — o‘rin tartibi."],
           "boshqa o‘rinni emas, aynan birinchi o‘rinni olgani", 127,
           "boshqa o‘rinni emas, aynan birinchi o‘rinni"),
        ex("Urg‘uli bo‘lakni joylashtiramiz",
           "«Sojida kecha teatrga borgan edi» gapida «qachon borgani»ni ta’kidlash uchun so‘z tartibini o‘zgartiring.",
           ["Yozuvda urg‘uli bo‘lak kesimdan bitta oldin turadi.", "«kecha» so‘zini «borgan edi» oldiga qo‘yamiz."],
           "Sojida teatrga kecha borgan edi.", 127, "Sojida teatrga kecha borgan edi"),
    ],
    qs=[
        ch("Gapdagi bir bo‘lakning kuchliroq, ta’kidlab talaffuz qilinishi nima deyiladi?",
           ["gap urg‘usi", "so‘z urg‘usi", "bo‘g‘in", "pauza"],
           ["Bu — gap urg‘usi."],
           127, "kuchliroq, ta‘kidlab talaffuz qilinishiga gap urg‘usi"),
        ch("Gap urg‘usining ikkinchi nomi qaysi?",
           ["mantiqiy urg‘u", "so‘z urg‘usi", "bosh urg‘u", "ohang urg‘usi"],
           ["Gap urg‘usi yoki mantiqiy urg‘u."],
           127, "gap urg‘usi yoki mantiqiy urg‘u deyiladi"),
        ch("Yozuvda gap urg‘usini olgan bo‘lak qayerda turgani ma’qul?",
           ["kesimdan bitta oldin", "gap boshida", "kesimdan keyin", "gap oxirida"],
           ["Kesimdan bitta oldin."],
           127, "kesimdan bitta oldin joylashgani ma‘qul"),
        ch("«Sojida kecha teatrga borgan edi» gapida nima ta’kidlangan?",
           ["qayerga borgani", "qachon borgani", "kim borgani", "nima qilgani"],
           ["Kesimdan oldin «teatrga» turibdi — qayerga borgani."],
           127, "Sojida kecha teatrga borgan edi. (qayerga borgani)"),
        ch("Og‘zaki nutqda gap urg‘usining o‘rni qanday?",
           ["erkin", "doim gap boshida", "doim kesimda", "doim gap oxirida"],
           ["Og‘zaki nutqda o‘rni erkin."],
           127, "Og‘zaki nutqda gap urg‘usining o‘rni erkin"),
        ch("Ko‘pchilik orasida so‘zlashdan, izza bo‘lishdan cho‘chish ilmiy tilda nima deyiladi?",
           ["peyrofobiya", "atixifobiya", "ritorika", "kompleks"],
           ["Bu — peyrofobiya."],
           126, "Bu holat ilmiy tilda peyrofobiya deb ataladi"),
        ch("Xatolar uchun koyish, tanqid va kulgidan hadiksirash nima deyiladi?",
           ["atixifobiya", "peyrofobiya", "ritorika", "notiqlik"],
           ["Bu — atixifobiya."],
           126, "hadiksirash esa atixifobiya deyiladi"),
        ch("Notiqlik boshqacha qanday ataladi?",
           ["ritorika", "stilistika", "fonetika", "leksika"],
           ["Notiqlik — ritorika."],
           127, "Notiqlik (ritorika)da gap urg‘usi"),
        ch("Notiqning eng katta quroli nima?",
           ["so‘z va ohang", "qog‘oz va qalam", "mikrofon", "kitob"],
           ["So‘z va ohang."],
           127, "Notiqning eng katta quroli bu"),
        txt("Qo‘rquv alomatlarini payqagan bolaga muallif darhol nima tutishni maslahat beradi? (bir so‘z)",
            "kundalik", ["Darhol kundalik tuting."],
            126, "darhol kundalik tuting"),
    ],
)

# 25 ─ Egalik shakllari va imlosi
lesson(
    "Egalik shakllari va ularning imlosi",
    figures=[nesin],
    cards=[
        rule("Egalik shakli",
             "Egalik shakli shaxs, narsa, voqea-hodisa, o‘rin-joyning **qaysi shaxs va songa** tegishli ekanini "
             "bildiradi: mening nutq**im**, sening ovoz**ing**, sizning muvaffaqiyatlar**ingiz**. Fe’l shakllariga "
             "qo‘shilsa, bajaruvchining shaxsi va sonini bildiradi: o‘qigan**im** o‘zimga foyda.",
             131, "Egalik shakli shaxs, narsa, voqea-hodisa"),
        card("Egalik qo‘shimchalari jadvali",
             "**I shaxs:** ona+m, nutq+im — ona+miz, nutq+imiz. **II shaxs:** ona+ng, nutq+ing — ona+ngiz, "
             "nutq+ingiz. **III shaxs:** ona+si, nutq+i — ona+si, nutq+(lar)i. Unli bilan tugagan so‘zga -m, -ng, "
             "-si; undosh bilan tugaganga -im, -ing, -i qo‘shiladi.",
             130, "ular egalik shakllari hisoblanadi"),
        rule("k, q → g, g‘",
             "Tilak, so‘roq, yoshlik kabi so‘zlarga egalik qo‘shilganda asosning oxirgi **k, q** tovushi ko‘p "
             "hollarda **g, g‘** bo‘lib talaffuz qilinadi va shunday yoziladi: tilagi, so‘rog‘i, yoshligi; "
             "yutug‘i (yutuqi emas!).",
             131, "asosning oxirgi k, q tovushi g va g‘ tarzida"),
        rule("Unli tushishi va o‘zgarmaydigan asoslar",
             "Bo‘g‘iz, o‘g‘il kabi ikkinchi bo‘g‘inida **i** bor so‘zlarda egalik qo‘shilganda shu unli tushadi: "
             "bo‘g‘zi, o‘g‘li. **Nutq, erk, axloq, huquq, idrok, ishtirok** kabi so‘zlarda esa asos o‘zgarmaydi: "
             "nutqim, idrokim.",
             131, "o‘sha i unlisi tushib qoladi"),
        rule("Xoslik ma’nosi",
             "Ba’zan III shaxs egalik qo‘shimchasi qarashlilikni emas, **xoslik** ma’nosini bildiradi. Bunda "
             "oldingi so‘z bosh kelishikda bo‘ladi, -ning qo‘yib bo‘lmaydi: Navoiy viloyati (Navoiy nomli "
             "viloyat), futbol o‘yini, Toshkent shahri.",
             131, "xoslik ma‘nosini ifodalab keladi"),
        card("Zaynabning maktubi",
             "Aziz Nesinning «G‘aroyib bolalar» asaridagi maktubda egalik shakllari ko‘p: **Do‘stim** Ahmad! "
             "Mana, **so‘zimning** ustidan chiqyapman. **Ukam** Metin yangi maktabdan yotsirab yuribdi.",
             128, "Mana, so‘zimning ustidan chiqyapman", figs=["p128-aziz-nesin"]),
    ],
    examples=[
        ex("k → g",
           "«tilak» so‘ziga III shaxs egalik qo‘shimchasini qo‘shing.",
           ["Asos k bilan tugagan.", "Egalik qo‘shilganda k → g bo‘ladi."],
           "tilagi", 131, "tilagi, so‘rog‘i, yoshligi"),
        ex("Unli tushadi",
           "«o‘g‘il» so‘ziga III shaxs egalik qo‘shimchasini qo‘shing.",
           ["Ikkinchi bo‘g‘inda i unlisi bor.", "Egalik qo‘shilganda u tushib qoladi."],
           "o‘g‘li", 131, "bo‘g‘zi, o‘g‘li kabi"),
    ],
    qs=[
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["o‘rtog‘im", "o‘rtoqim", "o‘rtoqqim", "o‘rtog‘um"],
           ["q → g‘: o‘rtog‘im."],
           131, "asosning oxirgi k, q tovushi g va g‘ tarzida"),
        ch("«og‘iz» so‘ziga -im qo‘shilsa, qanday yoziladi?",
           ["og‘zim", "og‘izim", "og‘izm", "og‘zum"],
           ["Ikkinchi bo‘g‘indagi i tushadi: og‘zim."],
           131, "o‘sha i unlisi tushib qoladi"),
        ch("Qaysi so‘zga egalik qo‘shilganda asos o‘zgarmaydi?",
           ["idrok", "tilak", "istak", "yurak"],
           ["Idrok — idrokim; qolganlarida k → g."],
           131, "Nutq, erk, axloq, huquq, idrok, ishtirok"),
        ch("«Navoiy viloyati» birikmasidagi -i qanday ma’no bildiradi?",
           ["xoslik", "qarashlilik", "ko‘plik", "kelishik"],
           ["Navoiy nomli viloyat — xoslik."],
           131, "Navoiy viloyati (Navoiyning viloyati emas"),
        ch("II shaxs ko‘plikdagi egalik shakli qaysi?",
           ["nutqingiz", "nutqimiz", "nutqing", "nutqi"],
           ["II shaxs ko‘plik: -ingiz."],
           130, "ona+ngiz, nutq+ingiz"),
        ch("Fe’l shakllariga qo‘shilgan egalik qo‘shimchalari nimani bildiradi?",
           ["bajaruvchining shaxsi va sonini", "harakat vaqtini", "kelishikni", "gap turini"],
           ["Bajaruvchining shaxsi va soni."],
           131, "bajaruvchining shaxsi va soni"),
        ch("«shahar» so‘ziga -im qo‘shilganda to‘g‘ri shakl qaysi?",
           ["shahrim", "shaharim", "shahirim", "shaharm"],
           ["Talaffuzdagidek ikkinchi bo‘g‘in unlisi tushadi: shahrim."],
           132, "shaharim shahrim"),
        ch("Xoslik ma’nosidagi birikmada oldingi so‘z qaysi kelishikda bo‘ladi?",
           ["bosh kelishikda", "qaratqich kelishigida", "tushum kelishigida", "o‘rin-payt kelishigida"],
           ["Bosh kelishikda, -ning qo‘yib bo‘lmaydi."],
           131, "oldingi so‘z bosh kelishikda qo‘llanadi"),
        txt("«yutuq» so‘ziga III shaxs egalik qo‘shimchasini qo‘shib yozing.",
            "yutug‘i", ["q → g‘: yutug‘i."],
            131, "yutug‘i (yutuqi emas!)"),
    ],
)

sys.exit(finish())
