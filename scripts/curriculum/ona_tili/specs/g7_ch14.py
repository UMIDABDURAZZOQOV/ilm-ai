"""Ona tili 7-sinf, 14-mavzu: Yozuvchi bo‘lish osonmi? (PDF 133–142)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 14, "Yozuvchi bo‘lish osonmi?", "grade7/g7-ch14-yozuvchi.json", first=26)

D = "ona-tili-7/"
adiblar = pic(D + "p133-adiblar-fikrlari.webp", 133, "38,272,523,760", raw=True)
surat1 = pic(D + "p134-adiblar-1.webp", 134, "71,520,302,757", raw=True)
surat2 = pic(D + "p134-adiblar-2.webp", 134, "316,520,547,757", raw=True)
sariq_dev = pic(D + "p135-sariq-devni-minib.webp", 135, "331,501,499,753", raw=True)
kecha = pic(D + "p136-kecha-va-kunduz.webp", 136, "115,113,253,325", raw=True)
ijodxona = pic(D + "p136-ijodxona.webp", 136, "0,475,595,842", raw=True)
sichqon = pic(D + "p139-dalasichqon.webp", 139, "370,580,497,756", raw=True)
kabob = pic(D + "p142-kabob.webp", 142, "71,606,294,755", raw=True)

# 26 ─ Badiiy uslub, ko‘chma ma’no va ma’nodoshlar
lesson(
    "Badiiy uslub va ko‘chma ma’noli so‘zlar",
    figures=[adiblar, surat1, surat2, sariq_dev, kecha],
    cards=[
        rule("Badiiy uslub",
             "Badiiy asar matni **badiiy uslubda** yoziladi. Unda so‘zning tasvir imkoniyatlaridan keng "
             "foydalaniladi, matn chiroyli **o‘xshatish** va **ramzlarga** boy bo‘ladi. Badiiy uslubning asosiy "
             "belgisi — **obrazlilik**: ijodkor o‘quvchiga estetik ta’sir o‘tkazishni maqsad qiladi.",
             135, "Badiiy asar matni badiiy uslubda yoziladi"),
        rule("Ko‘chma ma’no",
             "«Bahor sevinchi yana ko‘ngillarni **qitiqlay** boshladi. Yana tabiatning **dildiragan tanlariga iliq "
             "qon yugurdi**» (Cho‘lpon). Yozuvchi so‘zlarni **ko‘chma ma’noda** qo‘llab, o‘quvchiga bahorni "
             "o‘zgacha ko‘rish imkonini beradi.",
             135, "yozuvchi so‘zlarni ko‘chma ma‘noda qo‘llab", figs=["p136-kecha-va-kunduz"]),
        card("Adiblar adabiyot haqida",
             "Cho‘lpon: adabiyoti bo‘lmagan millat inqirozga yuz tutadi. Qahhor: adabiyot atomdan kuchli. "
             "Asqad Muxtor: yozuvchi sayoz joyda cho‘kadi. Erkin A’zam: nimani yozsang yoz, ammo **toza va "
             "haqqoniy** yoz!",
             133, "ammo toza va haqqoniy yoz", figs=["p133-adiblar-fikrlari", "p134-adiblar-1", "p134-adiblar-2"]),
        card("Ma’nodosh so‘zlar qatori",
             "**rivoj** — taraqqiyot, taraqqiy, ravnaq; **kuch** — quvvat, darmon, mador, majol; **ammo** — biroq, "
             "illo; **nihoya** — pirovard, intiho; **xarajat qilmoq** — chiqim qilmoq. Yozuvchi fikrga eng mos "
             "so‘zni tanlaydi.",
             134, "taraqqiyot, ravnaq, darmon"),
        card("O‘xshatishlar",
             "Cho‘lpon Zebining ko‘zlarini «**hovur bosgan oynakning betiga**», Saltining yuzlarini "
             "«**charaqlagan yulduzday**» deb tasvirlaydi. O‘xshatish qahramon holatini yaqqol ko‘rsatadi.",
             136, "hovur bosgan oynakning betiga o‘xshardi"),
        card("«Sariq devni minib»",
             "Xudoyberdi To‘xtaboyev romanida ko‘chma ma’noli birikmalar ko‘p: «**o‘z yog‘imda o‘zim "
             "qovurilib**», «qoshi **mushukning dumiga** o‘xshaydigan», «pora olishda **ustasi farang**».",
             135, "O‘z yog‘imda o‘zim qovurilib", figs=["p135-sariq-devni-minib"]),
    ],
    examples=[
        ex("Ko‘chma ma’noni topamiz",
           "«Yana tabiatning dildiragan tanlariga iliq qon yugurdi» gapida qaysi so‘zlar ko‘chma ma’noda?",
           ["Tabiatning tani bo‘lmaydi, unga qon yugurmaydi.", "Tabiat tirik jonzotdek tasvirlangan."],
           "dildiragan tanlariga iliq qon yugurdi — tabiat jonlantirilgan", 135,
           "tabiatning dildiragan tanlariga iliq qon yugurdi"),
        ex("Ma’nodosh qatorini tuzamiz",
           "«ammo» so‘zining ma’nodoshlarini toping.",
           ["Ro‘yxatda zidlov ma’nosidagi so‘zlarni ajratamiz."],
           "ammo — biroq — illo", 134, "intiho, biroq, illo"),
    ],
    qs=[
        ch("Badiiy asar matni qaysi uslubda yoziladi?",
           ["badiiy", "ilmiy", "rasmiy", "publitsistik"],
           ["Badiiy uslubda."],
           135, "Badiiy asar matni badiiy uslubda yoziladi"),
        ch("Badiiy uslub haqida gap borganda, avvalo uning nimasi e’tiborga olinadi?",
           ["obrazliligi", "qisqaligi", "rasmiyligi", "aniq raqamlari"],
           ["Avvalo obrazliligi."],
           135, "avvalo, uning obrazliligi e‘tiborga olinadi"),
        ch("«Bahor sevinchi ko‘ngillarni qitiqlay boshladi» — «qitiqlay» qanday ma’noda?",
           ["ko‘chma", "o‘z", "terminologik", "eskirgan"],
           ["Yozuvchi so‘zni ko‘chma ma’noda qo‘llagan."],
           135, "yozuvchi so‘zlarni ko‘chma ma‘noda qo‘llab"),
        ch("«rivoj» so‘zining ma’nodoshi qaysi?",
           ["ravnaq", "illo", "mador", "intiho"],
           ["rivoj — taraqqiyot — ravnaq."],
           134, "taraqqiyot, ravnaq, darmon"),
        ch("«biroq» so‘zining ma’nodoshi qaysi?",
           ["ammo", "darmon", "pirovard", "chiqim"],
           ["ammo — biroq — illo."],
           134, "intiho, biroq, illo"),
        ch("«Adabiyot atomdan kuchli...» fikri kimga tegishli?",
           ["Abdulla Qahhor", "Abdulhamid Cho‘lpon", "Asqad Muxtor", "Odil Yoqubov"],
           ["Bu — Abdulla Qahhorning fikri."],
           133, "Adabiyot atomdan kuchli, lekin uning kuchini"),
        ch("Erkin A’zam fikricha, ijod ahliga qo‘yiladigan yagona talab qaysi?",
           ["toza va haqqoniy yozish", "faqat roman yozish", "tez yozish", "ko‘p yozish"],
           ["Nimani yozsang yoz, ammo toza va haqqoniy yoz!"],
           133, "ammo toza va haqqoniy yoz"),
        ch("Zebining ko‘zlari nimaga o‘xshatilgan?",
           ["hovur bosgan oynakka", "charaqlagan yulduzga", "quyoshga", "dengizga"],
           ["Hovur bosgan oynakning betiga."],
           136, "hovur bosgan oynakning betiga o‘xshardi"),
        ch("Saltining yuzlari nimaga o‘xshatilgan?",
           ["charaqlagan yulduzga", "hovur bosgan oynakka", "oyga", "gulga"],
           ["Charaqlagan yulduzday."],
           136, "Saltining yuzlari charaqlagan yulduzday"),
        txt("«quvvat» so‘zining bitta ma’nodoshini yozing.",
            "kuch", ["kuch, darmon, mador, majol."],
            134, "kuch, mador, majol", accept=["darmon", "mador", "majol"]),
    ],
)

# 27 ─ Shakldosh so‘zlar, iboralar va hikoya qurilishi
lesson(
    "Shakldosh so‘zlar, iboralar va hikoya qurilishi",
    figures=[ijodxona, sichqon, kabob],
    cards=[
        rule("Hikoyaning qurilishi",
             "Kichik hikoya odatda shunday ketma-ketlikda yoziladi: 1) **kirish** — qahramonlar, joy, ob-havo; "
             "2) **muammoning tug‘ilishi**; 3) **voqealarning rivoji**; 4) **kulminatsiya** — eng ta’sirli, eng "
             "muhim qism; 5) **yechim** — xulosa, voqealar yakuni.",
             141, "Odatda kichik hikoyalar quyidagi ketma-ketlikda yoziladi"),
        rule("Shakldosh so‘zlar",
             "Shakli bir xil, ma’nosi har xil so‘zlar **shakldosh** (omonim) bo‘ladi: **yoz** (yozmoq / yil "
             "fasli), **uy** (uy-joy / uymoq — to‘plamoq), **och** (ochmoq / qorni och).",
             139, "o‘zaklari shakldosh so‘zlar hisoblanadi"),
        card("«O‘tkan kunlar» yozilgan xona",
             "Habibulla Qodiriy otasining ijodxonasini tasvirlaydi: kungay, tinch uy, sandal, siyohqalamlar. "
             "Abdulla Qodiriy shu qadar tez yozardiki, «yozish sur’ati **stenograf** tezligida» edi.",
             137, "shu qadar tez va shaxt bilan yozardilarki", figs=["p136-ijodxona"]),
        card("So‘zlar izohi",
             "**Kungay** — quyoshga qaragan. **Taqsimcha** — yassi, yuza idish. **Taxmon** — ko‘rpa yig‘iladigan "
             "tokchasimon joy. **Bo‘yra** — qamish to‘shama. **Sandal** — ko‘rpa yopilgan isinish joyi. "
             "**Mubolag‘a** — sifatni bo‘rttirib ko‘rsatish.",
             140, "isinish uchun maxsus joy"),
        card("Iboralar",
             "Normurod Norqobilov dalasichqon Do‘ngkallani tasvirlaydi: u g‘animlarini «**dog‘da qoldira**» "
             "olardi — ya’ni chaqqonlik bilan ularni ortda qoldirardi. Ibora fikrni ta’sirli ifodalaydi.",
             139, "boplab dog‘da qoldira olganidan", figs=["p139-dalasichqon"]),
        card("So‘zlar tarixi",
             "**El** so‘zi «qo‘l» ma’nosidagi «il» so‘zidan kelib chiqqan deyiladi. **Kabob** forschadan kirgan, "
             "uning o‘zbekchasi — **shashlik**: «shish/six» so‘zidan, «sixga terib pishirilgan taom».",
             142, "sixga terib pishirilgan taom demakdir", figs=["p142-kabob"]),
    ],
    examples=[
        ex("Shakldoshni farqlaymiz",
           "«O‘tgan yozda, uzumzorga har kecha bir odam o‘g‘rilikka tushib...» gapidagi «yoz» qaysi ma’noda?",
           ["«O‘tgan yozda» — vaqtni bildiradi.", "Bu yil fasli, «yozmoq» fe’li emas."],
           "yil fasli", 139, "O‘tgan yozda, uzumzorga har kecha"),
        ex("Hikoya rejasi",
           "Hikoyaning beshta qismini tartib bilan yozing.",
           ["Boshida qahramonlar bilan tanishamiz.", "Eng ta’sirli joy — kulminatsiya, oxiri — yechim."],
           "kirish → muammoning tug‘ilishi → voqealar rivoji → kulminatsiya → yechim", 141,
           "Kulminatsiya: hikoyaning eng ta‘sirli"),
    ],
    qs=[
        ch("Kichik hikoyaning birinchi qismi qaysi?",
           ["kirish", "kulminatsiya", "yechim", "voqealar rivoji"],
           ["Kirish: qahramonlar bilan tanishuv."],
           141, "Kirish: bosh qahramonlar bilan tanishuv"),
        ch("Hikoyaning eng ta’sirli, eng muhim qismi qanday ataladi?",
           ["kulminatsiya", "kirish", "yechim", "muammo"],
           ["Kulminatsiya."],
           141, "Kulminatsiya: hikoyaning eng ta‘sirli"),
        ch("Hikoyaning xulosasi, voqealar yakuni qaysi qism?",
           ["yechim", "kirish", "kulminatsiya", "voqealar rivoji"],
           ["Yechim."],
           141, "Yechim: hikoyaning xulosasi"),
        ch("Asardagi voqealarni harakatga keltirgan narsa-hodisa qaysi qismda beriladi?",
           ["muammoning tug‘ilishi", "yechim", "kirish", "kulminatsiya"],
           ["Muammoning tug‘ilishi."],
           141, "Muammoning tug‘ilishi: asardagi voqealarni"),
        ch("«Bo‘yra» so‘zining izohi qaysi?",
           ["qamish cho‘pidan to‘qilgan to‘shama", "yassi, yuza idish", "quyoshga qaragan",
            "tokchasimon joy"],
           ["Bo‘yra — qamish to‘shama."],
           138, "tozalangan qamish cho‘pidan to‘qilgan to‘shama"),
        ch("«Kungay» so‘zining ma’nosi qaysi?",
           ["quyoshga qaragan", "qamish to‘shama", "yassi idish", "isinish joyi"],
           ["Kungay — quyoshga qaragan, quyosh tik tushadigan."],
           138, "quyoshga qaragan, quyosh tik tushadigan"),
        ch("Og‘zaki nutqni qog‘ozga so‘zma-so‘z yozib oluvchi mutaxassis kim?",
           ["stenograf", "muharrir", "tarjimon", "suxandon"],
           ["Stenograf."],
           140, "so‘zma-so‘z yozib oluvchi mutaxassis"),
        ch("«Vatan mavzusida yozilgan she’rlar» gapidagi «yoz» qaysi ma’noda?",
           ["yozmoq fe’li", "yil fasli", "yoyib qo‘ymoq", "ism"],
           ["Bu — yozmoq fe’lidan."],
           139, "Vatan mavzusida yozilgan she‘rlar ko‘p"),
        ch("«Kabob» so‘zining o‘zbekchasi qaysi?",
           ["shashlik", "somsa", "palov", "tandir"],
           ["Aynan shashlik."],
           142, "aynan shashlik"),
        ch("«El» so‘zi qaysi so‘zdan kelib chiqqan deyiladi?",
           ["«qo‘l» ma’nosidagi «il»", "«yer» ma’nosidagi «yel»", "«uy» ma’nosidagi «ev»",
            "«yo‘l» ma’nosidagi «yol»"],
           ["Turkiy tillar etimologik lug‘atida «qo‘l» ma’nosidagi «il» so‘zidan deyiladi."],
           142, "so‘zidan kelib chiqqan deyiladi"),
    ],
)

sys.exit(finish())
