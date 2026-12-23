"""Ona tili 10-sinf, IV bob: Men va boshqalar (PDF 66–75)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 4, "Men va boshqalar", "grade10/g10-ch04-men-va-boshqalar.json", first=9)

# 9 ─ Nutq sofligi; kirishlar va kiritmalar
lesson(
    "Nutq sofligi, kirishlar va kiritmalar",
    cards=[
        rule("Nutq sofligini buzuvchi birliklar",
             "1) **sheva so‘zlari**: *Man amaqimni…*; 2) **jargon** (ko‘cha so‘zlari): *«shapka»siz*; "
             "3) **varvarizm** (keraksiz chet so‘z): *uje kech qoldik*; 4) **vulgarizm** (qo‘pol so‘z): *megajin*.",
             67, "Endi foydasi yo‘q, uje kech qoldik. (varvarizm)"),
        card("Ular qayerda o‘rinli",
             "**Badiiy asarda** qahramonning hududi, xulqi, saviyasini ko‘rsatish uchun; **ommabop matnda** "
             "varvarizm ta’sirchanlik uchun — **qo‘shtirnoq ichida**.",
             67, "ommabop matnlarda varvarizmlar ta‘sirchanlikni oshirish uchun qo‘llanadi"),
        rule("Kirishlar",
             "Kirish so‘z muallifning fikrga **munosabatini** ko‘rsatadi: taxmin, ishonch, tasdiq, inkor, hayrat; "
             "fikr **tartibi**, **xulosasi** (*xullas*). Doim **vergul** bilan ajratiladi.",
             70, "Kirishlar gapda muallifning fikrga munosabatini ko‘rsatadi"),
        rule("Kiritmalar",
             "Kiritma asosiy fikrni **qo‘shimcha ma’lumot** bilan boyitadi; ko‘pincha **qavs ichida**, ba’zan "
             "**ikki tire** orasida yoziladi.",
             71, "Kiritmalar gapda ko‘pincha qavs ichida, ba‘zan ikki tire orasida beriladi"),
        rule("Kirishdagi xato",
             "Ma’noga zid kirish — uslubiy xato: ~~Aytishimiz mumkinki, Quyosh sharqdan chiqadi~~ (bu taxmin emas, "
             "fakt); ~~Menimcha, e’tirozim yo‘q~~.",
             71, "Aytishimiz mumkinki, Quyosh sharqdan chiqadi"),
    ],
    examples=[
        ex("Birlik turi",
           "«Endi foydasi yo‘q, uje kech qoldik» gapidagi «uje» qanday birlik?",
           ["Ruscha so‘z o‘zbek gapida keraksiz qo‘llangan.", "Bu — varvarizm."],
           "varvarizm", 67, "Endi foydasi yo‘q, uje kech qoldik. (varvarizm)"),
        ex("Kiritma",
           "«1992-yilning 30-oktyabrida (oyim o‘sha payt meni shifoxonada olib yotgan edilar) dadamning ishlari ko‘chdi.» "
           "Qavsdagi qism nima?",
           ["Qo‘shimcha ma’lumot beradi.", "Qavs ichida — kiritma."],
           "kiritma", 71, "oyim o‘sha payt meni shifoxonada olib yotgan edilar"),
    ],
    qs=[
        ch("«Man amaqimni himoya qimimanmi?» gapida qanday birliklar bor?",
           ["sheva so‘zlari", "varvarizm", "vulgarizm", "atama"],
           ["Sheva so‘zlari."],
           67, "Man amaqimni himoya qimimanmi? (sheva so‘zlari)"),
        ch("Ko‘cha so‘zlari qanday ataladi?",
           ["jargon", "atama", "arxaizm", "neologizm"],
           ["Jargon."],
           67, "(ko‘cha so‘zlari, jargon)"),
        ch("Qo‘pol, haqoratli so‘z qanday ataladi?",
           ["vulgarizm", "varvarizm", "jargon", "sheva"],
           ["Vulgarizm: megajin."],
           67, "Menga qara, megajin, bu yerga hiding ham kelmasin. (vulgarizm)"),
        ch("Adiblar nutq sofligini buzuvchi birliklardan nima uchun foydalanadi?",
           ["qahramon xulqi va saviyasini haqqoniy ko‘rsatish uchun", "xato qilib", "matnni qisqartirish uchun",
            "rasmiylik uchun"],
           ["Haqqoniylik uchun."],
           67, "adiblar badiiy asar qahramonining hududiy tegishliligini"),
        ch("Ommabop matnda varvarizm qanday yoziladi?",
           ["qo‘shtirnoq ichida", "qavs ichida", "katta harf bilan", "kursivsiz va belgisiz"],
           ["Qo‘shtirnoqda."],
           67, "Bunda ular qo‘shtirnoq ichida beriladi"),
        ch("Kirish so‘zlar gapda qanday ajratiladi?",
           ["vergul bilan", "qavs bilan", "tire bilan", "ajratilmaydi"],
           ["Doim vergul."],
           70, "Doim vergul bilan ajratiluvchi bu birliklardan"),
        ch("«Xullas, bizga yana ikki qop un kerak ekan» gapida «xullas» nimani bildiradi?",
           ["xulosa", "taxmin", "hayrat", "inkor"],
           ["Fikr xulosasi."],
           70, "Xullas, bizga yana ikki qop un kerak ekan"),
        ch("Kiritma ko‘pincha qanday beriladi?",
           ["qavs ichida", "vergul bilan", "undov bilan", "nuqtali vergul bilan"],
           ["Qavs ichida, ba’zan ikki tire orasida."],
           71, "Kiritmalar gapda ko‘pincha qavs ichida"),
        ch("Qaysi gapda kirish noto‘g‘ri qo‘llangan?",
           ["Aytishimiz mumkinki, Quyosh sharqdan chiqadi.", "Xullas, bizga yana un kerak ekan.",
            "Tabiiyki, hammasini rad etdik.", "Xususan, Anvarga rahmat aytaman."],
           ["Fakt taxmin qilib aytilgan."],
           71, "Aytishimiz mumkinki, Quyosh sharqdan chiqadi"),
        ch("«Chappar urmoq» iborasi qanday ma’no beradi?",
           ["qalin, zich, yoppasiga ochilmoq", "qochib ketmoq", "uxlab qolmoq", "baqirmoq"],
           ["Gullar yoppasiga ochildi."],
           71, "Chappar so‘ziga urmoq kalimasi qo‘shilib, qalin, zich, tig‘iz, yoppasiga ochilmoq"),
    ],
)

# 10 ─ Ko‘plik qo‘shimchasi uslubiyati
lesson(
    "Ko‘plik qo‘shimchasining qo‘llanishi",
    cards=[
        rule("-lar ma’nolari",
             "Ko‘plik qo‘shimchasi o‘nga yaqin ma’no beradi: **sof ko‘plik** (*Odamlar*), **hurmat** (*Tog‘amlar keldilar*), "
             "**kinoya** (*oqsuyaklar*), **jamlash** (*Jamshidlarnikida*), **o‘xshatish** (*Nodiralar*), "
             "**kuchaytirish** (*Boshlarim og‘rib ketdi*), **tur** (*suvlardan olib kel*).",
             75, "Ko‘plik qo‘shimchasi (-lar) o‘nga yaqin ma‘noni ifodalay oladi"),
        rule("Son bilan -lar yo‘q",
             "Ko‘plik **son** bilan berilganda **-lar qo‘shilmaydi**: *12 ta bola, o‘ntacha bola*.",
             75, "Sof ko‘plik ma‘nosi son vositasida ifodalanganda -lar yozilmaydi"),
        card("Egoizm va altruizm",
             "**Egoizm** — birinchi o‘ringa o‘z manfaatini qo‘yish; **altruizm** — o‘zgalar manfaatini. "
             "Altruizm egoizmning **antonimi**. **Gedonizm** — lazzatni hayot mazmuni deb bilish.",
             73, "altruizm egoizmning antonimidir"),
    ],
    examples=[
        ex("Ma’noni aniqlash",
           "«Ma’ruzani eshitib uyqularim kelib ketdi» — -lar qanday ma’noda?",
           ["Uyqu bitta — sof ko‘plik emas.", "Holatning kuchliligini bildiradi."],
           "kuchaytirish", 75, "Ma‘ruzani eshitib uyqularim kelib ketdi"),
        ex("Xatoni tuzatish",
           "«12 ta bolalar keldi» gapini tuzating.",
           ["Son ko‘plikni bildirib turibdi.", "-lar ortiqcha."],
           "12 ta bola keldi", 75, "12 ta bola, 5-6 ta bola, o‘ntacha bola"),
    ],
    qs=[
        ch("«Tog‘amlar keldilar» gapida -lar qanday ma’noda?",
           ["hurmat", "sof ko‘plik", "kinoya", "tur"],
           ["Hurmat."],
           75, "Tog‘amlar keldilar. (hurmat)"),
        ch("«Bolangiz Jamshidlarnikida ekan» gapida -lar qanday ma’noda?",
           ["jamlash", "hurmat", "kuchaytirish", "sof ko‘plik"],
           ["Jamshid va uning oilasi."],
           75, "Bolangiz Jamshidlarnikida ekan. (jamlash)"),
        ch("«Bu qizlardan Nodiralar, Zulfiyalar chiqadi» gapida -lar qanday ma’noda?",
           ["ko‘plik va o‘xshatish", "hurmat", "kinoya", "jamlash"],
           ["Nodiraga o‘xshaganlar."],
           75, "Nodiralar, Zulfiyalar chiqadi. (ko‘plik+o‘xshatish)"),
        ch("«Boshlarim og‘rib ketdi» gapida -lar qanday ma’noda?",
           ["kuchaytirish", "sof ko‘plik", "tur", "hurmat"],
           ["Kuchaytirish."],
           75, "Boshlarim og‘rib ketdi. (kuchaytirish)"),
        ch("«Do‘konga borib, suvlardan olib kel» gapida -lar qanday ma’noda?",
           ["ko‘plik va tur", "hurmat", "kinoya", "jamlash"],
           ["Suv turlaridan."],
           75, "Do‘konga borib, suvlardan olib kel. (ko‘plik+tur)"),
        ch("«Bu kishi oqsuyaklar: biz gapirsak, boshlari og‘rib qoladi» — -lar ma’nosi?",
           ["kinoya", "hurmat", "sof ko‘plik", "tur"],
           ["Kinoya."],
           75, "biz gapirsak, boshlari og‘rib qoladi. (kinoya)"),
        ch("«Bugun iftorlikka Anvarlar kelishar ekan» — -lar ma’nosi?",
           ["jamlash", "kuchaytirish", "o‘xshatish", "tur"],
           ["Anvar va oilasi."],
           75, "Bugun iftorlikka Anvarlar kelishar ekan"),
        ch("Qaysi birikma to‘g‘ri?",
           ["o‘ntacha bola", "o‘ntacha bolalar", "12 ta bolalar", "5-6 ta bolalar"],
           ["Son bilan -lar yo‘q."],
           75, "Sof ko‘plik ma‘nosi son vositasida ifodalanganda -lar yozilmaydi"),
        ch("Ko‘plik qo‘shimchasi taxminan nechta ma’no ifodalay oladi?",
           ["o‘nga yaqin", "faqat bitta", "ikkita", "yuzdan ortiq"],
           ["O‘nga yaqin."],
           75, "Ko‘plik qo‘shimchasi (-lar) o‘nga yaqin ma‘noni ifodalay oladi"),
        ch("Egoizmning antonimi qaysi?",
           ["altruizm", "gedonizm", "egosentrizm", "individualizm"],
           ["Altruizm."],
           73, "altruizm egoizmning antonimidir"),
    ],
)

sys.exit(finish())
