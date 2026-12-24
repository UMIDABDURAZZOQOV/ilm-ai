"""Ona tili 10-sinf, IX bob: Kino sanoati (PDF 149–169)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 9, "Kino sanoati", "grade10/g10-ch09-kino-sanoati.json", first=19)

# 19 ─ Qo‘shtirnoq, tire; xulosa qismi
lesson(
    "Qo‘shtirnoq, tire va matn xulosasi",
    cards=[
        rule("Qo‘shtirnoq",
             "1) **Ko‘chirma gap**; 2) **ko‘chma ma’no, kesatiq, piching** (qamoq bilan «taqdirlandi»); "
             "3) **asar, gazeta, jurnal, spektakl, kartina nomlari** («Ma’rifat» gazetasi); 4) **qonun, farmon** "
             "nomlari.",
             162, "Ko‘chma ma‘noda qo‘llangan so‘zlar, kesatiq, piching va shu kabi ma‘nolarni bildiruvchi leksik birliklar"),
        rule("Tire",
             "**Dialogdagi** har bir gap boshida; **muallif gapi bilan ko‘chirma** orasida; bog‘lovchisiz qo‘shma "
             "gapda **kesim tushganda** (*Mard bir o‘lar, nomard — ming*); sanalgan gaplar boshida.",
             153, "Bog‘lovchisiz qo‘shma gaplarda ikkinchi gapning kesimi tushirilgani uchun ishlatilgan"),
        rule("Matn xulosasi",
             "Matnning **eng muhim** qismi — xulosa. U kirish va asosiy qismdagi dalillarga tayanadi va "
             "**umumlashma, taklif, tavsiya, yechim** shaklida yoziladi.",
             162, "Matnning xulosa qismi, odatda, umumlashma, taklif, tavsiya, yechim sifatida bayon etiladi"),
        card("Til sandig‘i: So‘zlar etimologiyasi",
             "*adoq → ayaq → oyoq*; *ko‘n* (teri) + *-lak* → **ko‘ylak**; *ti-* (demoq) + *-l* → **til**; "
             "*qo‘sh + -ug‘* → **qo‘shiq**.",
             161, "ko‘n (teri) +lak"),
    ],
    examples=[
        ex("Kesatiqni belgilash",
           "«Botirovning jinoyati o‘n bir yillik qamoq bilan taqdirlandi» — qaysi so‘z qo‘shtirnoqqa olinadi va nega?",
           ["Jazo «taqdirlash» emas.", "So‘z kesatiq ma’nosida."],
           "«taqdirlandi» — kesatiq", 162, "Bu safar Botirovning jinoyati o‘n bir yillik qamoq bilan"),
        ex("Tire o‘rni",
           "«Mard bir o‘lar, nomard ming» — qayerga tire qo‘yiladi?",
           ["Ikkinchi gapda kesim (o‘lar) tushgan.", "Uning o‘rniga tire."],
           "nomard — ming", 153, "Bog‘lovchisiz qo‘shma gaplarda ikkinchi gapning kesimi tushirilgani"),
    ],
    qs=[
        ch("Ko‘chirma gap qanday yoziladi?",
           ["qo‘shtirnoqqa olinadi", "qavsga olinadi", "kursivda", "belgisiz"],
           ["Qo‘shtirnoqda."],
           162, "Ko‘chirma gap qo‘shtirnoqqa olinadi"),
        ch("Gazeta, jurnal, spektakl nomlari qanday yoziladi?",
           ["qo‘shtirnoq ichida", "qavs ichida", "tire bilan", "kichik harf bilan, belgisiz"],
           ["Qo‘shtirnoqda."],
           162, "spektakl va kartina nomlari qo‘shtirnoq ichida beriladi"),
        ch("Kesatiq, piching ma’nosidagi so‘z qanday yoziladi?",
           ["qo‘shtirnoq ichida", "qavs ichida", "bosh harf bilan", "chiziqcha bilan"],
           ["Qo‘shtirnoqda."],
           162, "kesatiq, piching va shu kabi ma‘nolarni bildiruvchi leksik birliklar qo‘shtirnoq ichida yoziladi"),
        ch("Qonun nomi qanday yoziladi?",
           ["qo‘shtirnoq ichida", "qavs ichida", "faqat katta harflar bilan", "belgisiz"],
           ["Qo‘shtirnoqda."],
           162, "Qonun, farmon, buyruqlarning nomi, ayrim bandlari qo‘shtirnoq ichida beriladi"),
        ch("Dialogda har bir gap boshida qaysi belgi qo‘yiladi?",
           ["tire", "qo‘shtirnoq", "ikki nuqta", "nuqtali vergul"],
           ["Tire."],
           153, "Dialoglardagi har bir gapning boshi"),
        ch("Muallif gapi bilan ko‘chirma gap orasida qaysi belgi?",
           ["tire", "nuqtali vergul", "qavs", "ko‘p nuqta"],
           ["Tire."],
           153, "Muallif gapi bilan ko‘chirma gap orasida qo‘llanilgan"),
        ch("«Mard bir o‘lar, nomard — ming» gapida tire nima uchun?",
           ["ikkinchi gapning kesimi tushirilgan", "ko‘chirma bor", "dialog", "sanash"],
           ["Kesim tushgan."],
           153, "Bog‘lovchisiz qo‘shma gaplarda ikkinchi gapning kesimi tushirilgani uchun ishlatilgan"),
        ch("Matnning eng muhim qismi qaysi?",
           ["xulosa", "sarlavha", "kirish", "epigraf"],
           ["Xulosa."],
           162, "Matnning eng muhim qismi xulosasidir"),
        ch("Xulosa qismi odatda qanday shaklda bayon etiladi?",
           ["umumlashma, taklif, tavsiya, yechim", "faqat savol", "faqat iqtibos", "yangi mavzu"],
           ["Umumlashma, taklif…"],
           162, "umumlashma, taklif, tavsiya, yechim sifatida bayon etiladi"),
        ch("«Ko‘ylak» so‘zi qaysi so‘zdan yasalgan?",
           ["ko‘n (teri)", "ko‘k", "ko‘z", "ko‘l"],
           ["ko‘n + -lak."],
           161, "ko‘n (teri) +lak"),
    ],
)

# 20 ─ Nuqtali vergul, ikki nuqta
lesson(
    "Nuqtali vergul va ikki nuqta",
    cards=[
        rule("Nuqtali vergul",
             "1) Reja, qaror, qonun **bandlari oxirida** (oxirgisidan tashqari); 2) **guruhlangan** uyushiq bo‘laklar "
             "orasida: *olma, gilos, anor; kartoshka, piyoz*; 3) bog‘lovchisiz qo‘shma gapda voqealar "
             "**qiyoslanganda**: *Yaxshini yomon dema…; Yomonni yaxshi dema…*",
             165, "Bog‘lovchisiz qo‘shma gap tarkibiga kirgan sodda gaplardagi voqealar bir-biriga qiyoslanganda"),
        rule("Ikki nuqta",
             "1) **Reja, mavzu, qaror qilindi** so‘zlaridan keyin (*Mavzu: Inson va tabiat*); 2) **ko‘chirmadan "
             "oldingi** muallif gapidan keyin; 3) rasmiy ma’lumotda ixchamlik uchun; 4) **sport hisobi** (*2 : 2*); "
             "5) **izoh** munosabatidagi bog‘lovchisiz qo‘shma gapda.",
             167, "Reja, mavzu, qaror qilindi kabi so‘zlardan so‘ng qo‘llaniladi"),
    ],
    examples=[
        ex("Guruhlangan uyushiqlar",
           "«Bog‘imizda qovun, handalaklar, olma, o‘rik, shaftolilar pishib yotibdi» — qayerga nuqtali vergul?",
           ["Ikki guruh: poliz va meva.", "Guruhlar orasiga ;"],
           "qovun, handalaklar; olma, o‘rik, shaftolilar", 165, "Bog‘imizda qovun, handalaklar; olma, o‘rik, shaftolilar pishib yotibdi"),
        ex("Izoh munosabati",
           "«Mening bir jaydari falsafamdir shu ___ Hargiz iltimosga kuning qolmasin» — qaysi belgi?",
           ["Ikkinchi gap «shu»ni izohlaydi.", "Izohdan oldin ikki nuqta."],
           "ikki nuqta", 167, "Mening bir jaydari falsafamdir shu"),
    ],
    qs=[
        ch("Qonun bandlari oxirida (oxirgisidan tashqari) qaysi belgi qo‘yiladi?",
           ["nuqtali vergul", "ikki nuqta", "tire", "undov"],
           ["Nuqtali vergul."],
           165, "oxirgi bandidan tashqari har bir bandi oxirida qo‘llanilgan"),
        ch("Guruhlangan uyushiq bo‘laklar orasida qaysi belgi?",
           ["nuqtali vergul", "ikki nuqta", "tire", "qo‘shtirnoq"],
           ["Guruhlar orasida ;"],
           165, "Uyushiq bo‘laklar guruhlanib, o‘zaro vergullar yordamida bir-biridan ajratilganda"),
        ch("Bog‘lovchisiz qo‘shma gapda voqealar qiyoslansa, qaysi belgi?",
           ["nuqtali vergul", "ikki nuqta", "qo‘shtirnoq", "ko‘p nuqta"],
           ["Nuqtali vergul."],
           165, "voqealar bir-biriga qiyoslanganda qo‘llanilgan"),
        ch("«Yaxshini yomon dema, olishing bo‘lsa ham; Yomonni yaxshi dema» — nuqtali vergul nega?",
           ["ikki gap qiyoslangan", "band oxiri", "ko‘chirma", "izoh"],
           ["Qiyoslash."],
           165, "Yaxshini yomon dema, olishing bo‘lsa ham; Yomonni yaxshi dema"),
        ch("«Mavzu» so‘zidan keyin qaysi belgi qo‘yiladi?",
           ["ikki nuqta", "nuqtali vergul", "tire", "vergul"],
           ["Mavzu: Inson va tabiat."],
           167, "Reja, mavzu, qaror qilindi kabi so‘zlardan so‘ng qo‘llaniladi"),
        ch("Ko‘chirmadan oldin kelgan muallif gapidan keyin qaysi belgi?",
           ["ikki nuqta", "tire", "nuqta", "nuqtali vergul"],
           ["Ikki nuqta."],
           167, "Ko‘chirma gapdan oldin kelgan muallif gapidan so‘ng qo‘llaniladi"),
        ch("Sport hisobi qaysi belgi bilan yoziladi?",
           ["ikki nuqta", "tire", "chiziqcha", "nuqtali vergul"],
           ["2 : 2."],
           167, "Sport musobaqalarida raqiblar o‘rtasidagi hisobni ifodalash uchun qo‘llaniladi"),
        ch("Izoh munosabatidagi bog‘lovchisiz qo‘shma gapda qaysi belgi?",
           ["ikki nuqta", "nuqtali vergul", "tire", "qavs"],
           ["Ikki nuqta."],
           167, "Izoh munosabatidagi bog‘lovchisiz qo‘shma gapda sodda gaplar orasida qo‘llaniladi"),
        ch("Rasmiy ma’lumotlarda ikki nuqta nima uchun ishlatiladi?",
           ["uslubiy ravonlik va muxtasarlik uchun", "kesatiq uchun", "hayajon uchun", "so‘roq uchun"],
           ["Ixchamlik."],
           167, "Uslubiy ravonlikni, muxtasarlikni ta‘minlash maqsadida"),
        ch("Qaysi qatorda nuqtali vergul to‘g‘ri qo‘yilgan?",
           ["Bozordan olma, gilos, anor; kartoshka, piyoz oldik.", "Bozordan olma; gilos; anor oldik.",
            "Bozordan; olma, gilos oldik.", "Bozordan olma, gilos, anor oldik;"],
           ["Guruhlar orasida."],
           165, "Bozordan olma, gilos, anor; kartoshka, piyoz, sabzi"),
    ],
)

sys.exit(finish())
