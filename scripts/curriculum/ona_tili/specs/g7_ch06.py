"""Ona tili 7-sinf, 6-mavzu: Kurash – milliy sport turi (PDF 54–63)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start  # noqa: E402

start("ona-uz-g7-p1", 6, "Kurash – milliy sport turi", "grade7/g7-ch06-kurash.json", first=10)

D = "ona-tili-7/"
chizma = pic(D + "p054-monolog-dialog.webp", 54, "145,335,475,455", raw=True)
kurash = pic(D + "p056-kurash.webp", 56, "383,71,547,258", raw=True)
polvonlar = pic(D + "p057-polvonlar.webp", 57, "20,206,520,543", raw=True)
davra = pic(D + "p058-davra.webp", 58, "5,440,580,840", raw=True)
qandil = pic(D + "p063-qandil.webp", 63, "341,176,519,306", raw=True)

# 10 ─ Dialog va sifatlarning yasalishi
lesson(
    "Dialog va sifatlarning yasalishi",
    figures=[chizma, kurash, polvonlar, davra],
    cards=[
        rule("Dialog",
             "Ikki yoki undan ortiq shaxs o‘rtasidagi suhbat **dialog** deyiladi. Bir kishining nutqi esa "
             "**monolog**dir. Dialogda har bir shaxsning gapi yangi satrdan **tire** bilan boshlanadi: "
             "– Karimboy, yoshlarga nima bo‘lyapti? – Tushuntiribroq gapir, nimani aytyapsan?",
             55, "Ikki yoki undan ortiq shaxs o‘rtasidagi suhbat dialog deyiladi", fig="p054-monolog-dialog"),
        rule("Sifatlarning yasalishi",
             "Sifatlar ikki xil usulda yasaladi: 1) so‘zga **qo‘shimcha** qo‘shib: aql + li, ser + harakat; "
             "2) so‘zga **so‘zni** qo‘shib: quyon + yurak, jigar + rang.",
             56, "Sifatlar ikki xil usulda yasaladi"),
        rule("«Bor» va «yo‘q» ma’nolari",
             "**-li, -dor, -mand, ser-, ba-** bilan yasalgan sifatlar narsa **mavjud yoki ko‘p** ekanini bildiradi: "
             "farzandli — farzandi bor, serfarzand — farzandi ko‘p. **-siz, be-, no-** bilan yasalganlari narsa "
             "**yo‘q yoki kam** ekanini bildiradi: suvsiz hovuz — suvi yo‘q, suvsiz olma — suvi kam.",
             56, "qo‘shimchalari bilan yasalgan sifatlar o‘sha narsa mavjud yoki ko‘p ekanini anglatadi"),
        card("Kurashning qayta tug‘ilishi",
             "Kurash 5 ming yildan ortiq vaqtdan beri mavjud. Amir Temur davrida milliy kurashning 400 ga yaqin "
             "usuli ma’lum bo‘lgan. 1980-yillarda Komil Yusupov kurashning xalqaro me’yorlarga mos yangi "
             "qoidalarini ishlab chiqdi. 1998-yil 6-sentyabrda 28 mamlakat vakillari Xalqaro kurash uyushmasiga "
             "asos soldi (Asror Mo‘minov).",
             57, "U 5 ming yildan ortiq vaqtdan beri mavjud",
             figs=["p056-kurash", "p057-polvonlar", "p058-davra"]),
        card("Kurash baholari",
             "Usullarga «chala», «yonbosh», «halol» baholari, qoidaga zid harakatlarga «tanbeh», «dakki», "
             "«g‘irrom» jazolari beriladi. «Halol» bahosi g‘alabani bildiradi, ikki bor «yonbosh» ham g‘alaba. "
             "Yangi qoidalar yotgan holda kurashni va belbog‘dan pastni ushlashni taqiqlaydi.",
             59, "ko‘p baho olgan kurashchiga g‘alaba beriladi"),
    ],
    examples=[
        ex("Sifatni tahlil qilamiz",
           "«serharakat» sifati qanday yasalgan va qanday ma’noni bildiradi?",
           ["ser- + harakat — so‘zga qo‘shimcha qo‘shilgan.", "ser- narsa ko‘p ekanini bildiradi."],
           "qo‘shimcha bilan yasalgan; harakati ko‘p", 56, "aql + li, ser + harakat"),
        ex("So‘zga so‘z qo‘shib",
           "«quyonyurak» sifati qanday yasalgan?",
           ["quyon + yurak — ikki so‘z qo‘shilgan.", "Bu — so‘zga so‘zni qo‘shib yasash usuli."],
           "so‘zga so‘zni qo‘shib", 56, "quyon + yurak, jigar + rang"),
    ],
    qs=[
        ch("Dialog nima?",
           ["ikki yoki undan ortiq shaxs o‘rtasidagi suhbat", "bir kishining nutqi", "she’riy asar",
            "gapning bo‘lagi"],
           ["Ikki yoki undan ortiq shaxs suhbati — dialog."],
           55, "Ikki yoki undan ortiq shaxs o‘rtasidagi suhbat dialog deyiladi"),
        ch("Dialogda har bir shaxsning gapi qaysi belgi bilan boshlanadi?",
           ["tire", "vergul", "qo‘shtirnoq", "ikki nuqta"],
           ["Dialog parchalarida har bir nutq tire bilan boshlangan."],
           55, "Yuqoridagi dialog parchalarida qo‘llangan tire belgisiga diqqat qiling"),
        ch("Sifatlar necha xil usulda yasaladi?",
           ["ikki xil", "bir xil", "uch xil", "to‘rt xil"],
           ["Qo‘shimcha qo‘shib va so‘zga so‘z qo‘shib."],
           56, "Sifatlar ikki xil usulda yasaladi"),
        ch("«jigarrang» sifati qanday yasalgan?",
           ["so‘zga so‘zni qo‘shib", "so‘zga qo‘shimcha qo‘shib", "so‘zni takrorlab", "yasalmagan"],
           ["jigar + rang — ikki so‘z."],
           56, "quyon + yurak, jigar + rang"),
        ch("«aqlli» sifati qanday yasalgan?",
           ["so‘zga qo‘shimcha qo‘shib", "so‘zga so‘zni qo‘shib", "so‘zni takrorlab", "yasalmagan"],
           ["aql + li — qo‘shimcha qo‘shilgan."],
           56, "aql + li, ser + harakat"),
        ch("-siz, be-, no- bilan yasalgan sifatlar qanday ma’noni bildiradi?",
           ["narsa yo‘q yoki kam ekanini", "narsa ko‘p ekanini", "narsaning rangini", "narsaning tartibini"],
           ["-siz, be-, no- — yo‘qlik yoki kamlik."],
           56, "qo‘shimchalari bilan yasalgan sifatlar o‘sha narsa yo‘q yoki kam"),
        ch("«serfarzand» so‘zining ma’nosi qaysi?",
           ["farzandi ko‘p", "farzandi yo‘q", "farzandi bitta", "farzandi kam"],
           ["ser- narsa ko‘p ekanini bildiradi."],
           56, "farzandi bor, serfarzand"),
        ch("«suvsiz olma» birikmasida «suvsiz» qanday ma’noda?",
           ["suvi kam", "suvi ko‘p", "suvi bor", "suvli"],
           ["Darslikda: suvsiz olma — suvi kam."],
           56, "suvi yo‘q, suvsiz olma"),
        ch("Amir Temur davrida milliy kurashning nechta usuli ma’lum bo‘lgan?",
           ["400 ga yaqin", "40 ga yaqin", "100 ga yaqin", "1000 dan ortiq"],
           ["Tarixiy ma’lumotlarga ko‘ra 400 ga yaqin usul."],
           57, "400 ga yaqin usuli ma‘lum bo‘lgan"),
        ch("Xalqaro kurash uyushmasi qachon tashkil topgan?",
           ["1998-yil 6-sentyabrda", "1992-yil 1-sentyabrda", "1999-yilda", "2005-yilda"],
           ["1998-yilning 6-sentyabrida 28 mamlakat vakillari asos soldi."],
           59, "1998-yilning 6-sentyabrida"),
    ],
)

# 11 ─ Bog‘lovchilar va ko‘makchilar
lesson(
    "Bog‘lovchilar va ko‘makchilar",
    figures=[qandil],
    cards=[
        rule("Bog‘lovchilar",
             "So‘zlarni bir-biriga bog‘lash uchun xizmat qiladigan birliklar **bog‘lovchilar** deyiladi. "
             "medal **va** kubok (har ikkisi); **yo** medal, **yo** kubok (ikkisidan faqat bittasi); **na** medal, "
             "**na** kubok (hech biri); ishyoqmas, **ammo / lekin / biroq** aqlli (ikki jihatning zidlanishi).",
             61, "So‘zlarni bir-biriga bog‘lash uchun xizmat qiladigan birliklar bog‘lovchilar deyiladi"),
        rule("Gaplarni bog‘lash",
             "Bog‘lovchilar gaplarni ham bog‘lay oladi: Eshik ochildi **va** ichkariga Karima kirib keldi. O‘yin "
             "ertaroq tugadi, **chunki** to‘pimiz teshilib qoldi. Hozir kelishib olaylik, **toki** keyin "
             "tushunmovchilik bo‘lmasin.",
             61, "Bog‘lovchilar gaplarni ham bog‘lay oladi"),
        card("Ko‘makchilar",
             "Ko‘makchilar ma’nosiga ko‘ra guruhlanadi: **yo‘nalish** (tomon, sari, qarab), **sabab** (sababli, "
             "tufayli), **maqsad** (uchun), **o‘rin** (bo‘ylab, uzra), **chegara** (qadar), **mavzuga tegishlilik** "
             "(haqida, to‘g‘risida, doir). Qiyoslang: maydon **tomon** yurdi — maydon **bo‘ylab** yurdi; ukasi "
             "**uchun** kurashdi — ukasi **tufayli** kurashdi.",
             62, "ukasi uchun kurashdi ukasi tufayli kurashdi"),
        card("Kurash chempionatlari",
             "Kurash bo‘yicha jahon chempionati birinchi marta 1999-yili Toshkentda o‘tgan. O‘zbekiston terma "
             "jamoasi 2013-yili Istanbulda 15 ta, 2009-yili Alushtada va 2011-yili Termizda 14 tadan medal olgan.",
             60, "2013 Istanbul Turkiya 15"),
        card("So‘zlar tarixi",
             "Inglizcha **candle** va o‘zbekcha **qandil** bir o‘zakka — lotincha candere («yiltillab turish») "
             "fe’liga borib taqaladi; so‘z arab, fors tillari orqali o‘zbek tiliga o‘tgan. Qadimda **jo‘ra** — "
             "mahalladagi tanishlar, **o‘rtoq** — qarindosh tengdoshlar va sinfdoshlar, **oshna** — boshqa qishloq "
             "va shaharlardagi do‘stlar bo‘lgan (Eldor Asanov).",
             63, "fe‘liga borib taqaladi", fig="p063-qandil"),
    ],
    examples=[
        ex("Mos bog‘lovchini qo‘yamiz",
           "«Uning devday kelbati bor, ... yuragi yo‘q, qo‘rqoq.» Nuqtalar o‘rniga qaysi bog‘lovchi mos?",
           ["Gap qismlari bir-biriga zid: kelbati bor — yuragi yo‘q.", "Zidlanishni ammo, lekin, biroq bildiradi."],
           "lekin (ammo, biroq)", 61, "Uning devday kelbati bor"),
    ],
    qs=[
        ch("Bog‘lovchilar nima?",
           ["so‘zlar va gaplarni bir-biriga bog‘lovchi birliklar", "harakat bildiruvchi so‘zlar",
            "belgi bildiruvchi so‘zlar", "his-hayajon bildiruvchi so‘zlar"],
           ["So‘zlarni bog‘lash uchun xizmat qiladigan birliklar — bog‘lovchilar."],
           61, "So‘zlarni bir-biriga bog‘lash uchun xizmat qiladigan birliklar"),
        ch("«na medal, na kubok» qanday ma’noni bildiradi?",
           ["ikkisi ham emas, hech biri", "har ikkisi", "ikkisidan faqat bittasi", "goh biri, goh ikkinchisi"],
           ["na ... na — hech biri."],
           61, "na medal, na kubok (ikkisi ham emas, hech biri)"),
        ch("«yo medal, yo kubok» qanday ma’noni bildiradi?",
           ["ikkisidan faqat bittasi", "har ikkisi", "hech biri", "ikki jihatning zidlanishi"],
           ["yo ... yo — ikkisidan biri."],
           61, "yo medal, yo kubok (ikkisidan faqat bittasi)"),
        ch("«medal va kubok» qanday ma’noni bildiradi?",
           ["har ikkisi", "ikkisidan faqat bittasi", "hech biri", "zidlanish"],
           ["va — har ikkisi."],
           61, "medal va kubok (har ikkisi)"),
        ch("«ishyoqmas, biroq aqlli» birikmasida «biroq» nimani bildiradi?",
           ["ikki jihatning zidlanishini", "sababni", "maqsadni", "ikkisidan birini"],
           ["ammo, lekin, biroq — zidlanish."],
           61, "ishyoqmas, biroq aqlli (ikki jihatning zidlanishi)"),
        ch("«O‘yin ertaroq tugadi, chunki to‘pimiz teshilib qoldi.» «chunki» nimani bildiradi?",
           ["sababni", "zidlanishni", "maqsadni", "ayiruvni"],
           ["chunki — ikkinchi gap birinchisining sababini bildiradi."],
           61, "O‘yin ertaroq tugadi, chunki to‘pimiz teshilib qoldi"),
        ch("«medal hamda kubok» qaysi birikma bilan bir xil ma’noli?",
           ["medal va kubok", "yo medal, yo kubok", "na medal, na kubok", "goh medal, goh kubok"],
           ["hamda, bilan, va — har ikkisi."],
           61, "medal hamda kubok, medal bilan kubok"),
        ch("«bakovul haqida o‘yladi» birikmasidagi «haqida» ko‘makchisi qaysi ma’noda?",
           ["mavzuga tegishlilik", "yo‘nalish", "sabab", "chegara"],
           ["haqida — nima to‘g‘risida o‘ylaganini bildiradi."],
           62, "bakovul haqida o‘yladi"),
        ch("«maydon tomon yurdi» birikmasidagi «tomon» ko‘makchisi qaysi ma’noda?",
           ["yo‘nalish", "sabab", "maqsad", "mavzuga tegishlilik"],
           ["tomon — harakat yo‘nalishi."],
           62, "maydon tomon yurdi"),
        ch("«qandil» so‘zi qaysi tildagi fe’lga borib taqaladi?",
           ["lotin tili", "ingliz tili", "fransuz tili", "rus tili"],
           ["Lotincha candere — «yiltillab turish»."],
           63, "ular lotincha candere"),
    ],
)

sys.exit(finish())
