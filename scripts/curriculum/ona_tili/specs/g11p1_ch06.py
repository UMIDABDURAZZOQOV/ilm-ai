"""Ona tili 11-sinf, 1-qism: Nutq texnikasi va bayonnoma (PDF 93–103)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p1", 6, "Nutq texnikasi va bayonnoma", "grade11/g11p1-ch06-nutq-texnikasi.json", first=11)

# 11 ─ Nutq texnikasi; urg‘u va to‘xtam
lesson(
    "Nutq texnikasi, urg‘u va to‘xtam",
    cards=[
        rule("Nutq texnikasi",
             "Jonli, tovushli nutqni **to‘g‘ri voqelantirish** ko‘nikmalari: **ovoz sifati**, to‘g‘ri **nafas**, aniq "
             "**diksiya**, nutq **tezligi**. Nutq madaniyatining eng muhim qismi.",
             94, "Talab darajasida shakllangan nutq texnikasi kishi umumiy nutqiy madaniyatining eng muhim qismi hisoblanadi"),
        rule("Nafas va ovoz",
             "Nafas olish **zo‘riqishsiz, jadalroq**; nafas chiqarish **tekis, davomli** — chunki nutq **nafas "
             "chiqarishda** hosil bo‘ladi. Xirqiroq, chiyildoq, shang‘iroq ovoz tinglovchini qiynaydi.",
             94, "Zotan, tovush, nutq ayni shu nafas chiqarish jarayonida hosil bo‘ladi"),
        rule("Urg‘u",
             "Ohang unsurlari: **urg‘u, to‘xtam (pauza), intonatsiya**. Urg‘u ikki xil: **so‘z urg‘usi** va **gap "
             "urg‘usi**; gap urg‘usi **mantiqan muhim** bo‘lakni ta’kidlaydi.",
             97, "urg‘u ikki xil bo‘ladi, ya‘ni: so‘z urg‘usi va gap urg‘usi"),
        rule("To‘xtam (pauza)",
             "O‘rinsiz to‘xtam fikrni **yanglish** anglatadi: *Hovliga ikki / bolali ayol kirib keldi* — ikki ayol; "
             "*Hovliga ikki bolali / ayol kirib keldi* — bitta ayol.",
             97, "Nutq oqimidagi noto‘g‘ri yoki o‘rinsiz to‘xtam (pauza) hatto"),
        card("Demosfen",
             "Yunon notig‘i Demosfenning ovozi past, nafasi qisqa bo‘lgan; u **mashq** bilan — tepalikka yugurib, she’r "
             "aytib — mashhur notiqqa aylangan.",
             95, "Demosfenning dastlab ovozi past, talaffuzi yomon, nafasi qisqa bo‘lganligidan"),
    ],
    examples=[
        ex("Pauza ma’noni o‘zgartiradi",
           "«Hovliga ikki bolali ayol kirib keldi» — «ikki / bolali ayol» deb o‘qilsa, ma’no?",
           ["Pauza «ikki»dan keyin.", "«ikki» ayolga tegishli bo‘lib qoladi."],
           "bolasi bor ikkita ayol", 97, "«Hovliga bolasi bor ikkita ayol kirib keldi»"),
        ex("Diksiya mashqi",
           "Diksiyani charxlash uchun qanday mashq qilinadi?",
           ["Tez aytish (tez aytar) tanlanadi.", "Tovushlarni aniq talaffuz qilib takrorlanadi."],
           "Turg‘un to‘rtta to‘rg‘ayni to‘rga tushirdi", 96, "Turg‘un to‘rtta to‘rg‘ayni to‘rga tushirdi"),
    ],
    qs=[
        ch("Nutq texnikasi nimaning eng muhim qismi?",
           ["umumiy nutqiy madaniyatning", "imloning", "grammatikaning", "lug‘atning"],
           ["Nutq madaniyati."],
           94, "nutq texnikasi kishi umumiy nutqiy madaniyatining eng muhim qismi hisoblanadi"),
        ch("Nutq texnikasiga nimalar kiradi?",
           ["ovoz sifati, nafas, diksiya, tezlik", "faqat imlo", "faqat lug‘at", "qo‘l yozuvi"],
           ["Ovoz, nafas, diksiya, tezlik."],
           94, "tovush qo‘shilmalarini aniq talaffuz qilish"),
        ch("Nutq qaysi jarayonda hosil bo‘ladi?",
           ["nafas chiqarishda", "nafas olishda", "nafasni to‘xtatganda", "yutinganda"],
           ["Nafas chiqarishda."],
           94, "Zotan, tovush, nutq ayni shu nafas chiqarish jarayonida hosil bo‘ladi"),
        ch("Nafas chiqarish qanday bo‘lishi kerak?",
           ["tekis, bir me’yorda va davomli", "tez va keskin", "to‘xtab-to‘xtab", "baland ovoz bilan"],
           ["Tekis, davomli."],
           94, "nafas chiqarish esa tekis, bir me‘yorda va davomliroq kechishi lozim"),
        ch("Qaysi ovozlar tinglovchini qiynaydi?",
           ["xirqiroq, chiyildoq, shang‘iroq", "yoqimli, mayin", "aniq, tiniq", "o‘rtacha"],
           ["Yoqimsiz ovozlar."],
           94, "xirqiroq, chiyildoq, shang‘iroq kabi ovozlar"),
        ch("Urg‘u necha xil?",
           ["ikki: so‘z va gap urg‘usi", "bir", "uch", "to‘rt"],
           ["So‘z va gap urg‘usi."],
           97, "urg‘u ikki xil bo‘ladi, ya‘ni: so‘z urg‘usi va gap urg‘usi"),
        ch("Gap urg‘usi nimani ta’kidlaydi?",
           ["mantiqan muhim bo‘lakni", "birinchi so‘zni", "oxirgi so‘zni", "bog‘lovchini"],
           ["Mantiqan muhim bo‘lak."],
           97, "Gap tarkibidagi mantiqan muhim bo‘lak gap urg‘usi bilan ta‘kidlanadi"),
        ch("O‘rinsiz pauza nimaga olib kelishi mumkin?",
           ["fikrning yanglish anglanishiga", "nutq boyishiga", "aniqlik oshishiga", "hech narsaga"],
           ["Yanglish anglanish."],
           97, "Nutq oqimidagi noto‘g‘ri yoki o‘rinsiz to‘xtam (pauza) hatto"),
        ch("«Hovliga ikki bolali / ayol kirib keldi» qanday tushuniladi?",
           ["ikki bolasi bor bitta ayol", "bolasi bor ikki ayol", "ikki bola", "ikki ayol va bola"],
           ["Bitta ayol."],
           97, "«Hovliga ikkita bolasi bor bitta ayol kirib keldi»"),
        ch("Yaxlit ohang qaysi unsurlardan shakllanadi?",
           ["urg‘u, to‘xtam, intonatsiya", "harf, bo‘g‘in", "vergul, nuqta", "ot, sifat"],
           ["Urg‘u, pauza, intonatsiya."],
           97, "Nutqda yaxlit ohangning shakllanishida urg‘u, to‘xtam (pauza), mazmuniy-hissiy intonatsiya"),
    ],
)

# 12 ─ Bayonnoma va undan ko‘chirma
lesson(
    "Bayonnoma va bayonnomadan ko‘chirma",
    cards=[
        rule("Hujjat tili",
             "Hujjat matni **xolis, aniq, ixcham, lo‘nda**, mazmunan **to‘liq** bo‘ladi.",
             100, "xolislik, aniqlik, ixchamlik, lo‘ndalik, mazmuniy to‘liqlikdan iborat zaruriy sifatlari"),
        rule("Bayonnoma",
             "Majlis, kengash, konferensiyada yoziladi; ham **axborot** («Eshitildi»), ham **buyurish** («Qaror "
             "qilindi») bor. Uni **kotib** yozadi; aniqligi uchun **rais va kotib** javobgar.",
             101, "bayonnomada esa ham axborot («Eshitildi»), ham buyurish («Qaror qilindi») o‘z ifodasini topadi"),
        rule("Bayonnoma tuzilishi",
             "**Kirish** va **asosiy qism**; kirish **KUN TARTIBI** bilan tugaydi (bosh kelishikda, katta harflar bilan). "
             "Har bo‘lim uch qism: **ESHITILDI, SO‘ZGA CHIQDILAR, QAROR QILINDI**. Savollar ham yoziladi.",
             103, "Majlis bayonnomasida KUN TARTIBIni bosh kelishikda ifodalash va katta harflar bilan yozish kerak"),
        rule("Bayonnomadan ko‘chirma",
             "Zarurat bo‘lsa qabul qilingan **qarorlardan** ko‘chirma rasmiylashtiriladi; u ham **imzo** bilan "
             "tasdiqlanadi.",
             103, "Bayonnomadan ko‘chirma ham imzo bilan tasdiqlanadi"),
    ],
    examples=[
        ex("Bo‘lim tartibi",
           "Bayonnomaning har bir bo‘limi qanday ketma-ketlikda yoziladi?",
           ["Avval ma’ruza tinglanadi.", "So‘ng chiqishlar, oxirida qaror."],
           "ESHITILDI → SO‘ZGA CHIQDILAR → QAROR QILINDI", 103, "Har bir bo‘lim uch qismdan iborat bo‘ladi: ESHITILDI"),
        ex("Javobgarlik",
           "Bayonnomadagi ma’lumot noto‘g‘ri chiqsa, kim javob beradi?",
           ["Bayonnomani kotib yozadi.", "Majlisni rais boshqaradi."],
           "majlis raisi va kotibi", 102, "javobgarlik majlis raisi va kotibi zimmasiga yuklatiladi"),
    ],
    qs=[
        ch("Hujjat matnining zaruriy sifatlari qaysilar?",
           ["xolislik, aniqlik, ixchamlik, lo‘ndalik", "obrazlilik, kinoya", "ko‘p takror", "badiiy bo‘yoq"],
           ["Xolis, aniq, ixcham."],
           100, "xolislik, aniqlik, ixchamlik, lo‘ndalik, mazmuniy to‘liqlikdan iborat"),
        ch("Bayonnomada qaysi ikki narsa ifodalanadi?",
           ["axborot va buyurish", "faqat axborot", "faqat buyurish", "faqat tabrik"],
           ["Eshitildi va Qaror qilindi."],
           101, "bayonnomada esa ham axborot («Eshitildi»), ham buyurish («Qaror qilindi»)"),
        ch("Bayonnomani kim yozadi?",
           ["kotib", "rais", "har bir ishtirokchi", "mehmon"],
           ["Kotib."],
           101, "Bayonnomani yozishni tashkil qilish kotibning asosiy vazifalaridan biridir"),
        ch("Bayonnoma aniqligi uchun kim javobgar?",
           ["majlis raisi va kotibi", "faqat ma’ruzachi", "hech kim", "faqat mehmonlar"],
           ["Rais va kotib."],
           102, "javobgarlik majlis raisi va kotibi zimmasiga yuklatiladi"),
        ch("Majlis bayonnomasi qanday qismlardan iborat?",
           ["kirish va asosiy qism", "faqat xulosa", "uch bob", "faqat ro‘yxat"],
           ["Kirish va asosiy qism."],
           103, "Majlis bayonnomasi kirish va asosiy qismdan iborat bo‘lib"),
        ch("KUN TARTIBI qanday yoziladi?",
           ["bosh kelishikda, katta harflar bilan", "kichik harflar bilan", "qavs ichida", "qo‘shtirnoqda"],
           ["Bosh kelishik, katta harf."],
           103, "KUN TARTIBIni bosh kelishikda ifodalash va katta harflar bilan yozish kerak"),
        ch("Bayonnomaning har bo‘limi necha qismdan iborat?",
           ["uch", "ikki", "to‘rt", "bir"],
           ["Eshitildi, So‘zga chiqdilar, Qaror qilindi."],
           103, "Har bir bo‘lim uch qismdan iborat bo‘ladi"),
        ch("Majlisda berilgan savollar bayonnomaga yoziladimi?",
           ["ha", "yo‘q", "faqat raisniki", "faqat og‘zaki aytiladi"],
           ["Ha, yoziladi."],
           103, "Majlisda berilgan savollar ham bayonnomada yoziladi"),
        ch("Bayonnomadan ko‘chirma nimadan olinadi?",
           ["qabul qilingan qarorlardan", "ishtirokchilar ro‘yxatidan", "kirish qismidan", "savollardan"],
           ["Qarorlardan."],
           103, "Zaruriyat tufayli majlisda qabul qilingan qarorlardan ko‘chirmalar"),
        ch("Bayonnomadan ko‘chirma qanday tasdiqlanadi?",
           ["imzo bilan", "tasdiqlanmaydi", "og‘zaki", "faqat muhr bilan, imzosiz"],
           ["Imzo bilan."],
           103, "Bayonnomadan ko‘chirma ham imzo bilan tasdiqlanadi"),
    ],
)

sys.exit(finish())
