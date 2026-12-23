"""Ona tili 9-sinf, 6-bo‘lim: Ko‘chirma gapli qo‘shma gaplar (PDF 78–89).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 6, "Ko‘chirma gapli qo‘shma gaplar", "grade9/g9-ch06-kochirma.json", first=11)

# 11 ─ Ko‘chirma gapli qo‘shma gap va tinish belgilari
lesson(
    "Ko‘chirma gapli qo‘shma gap va tinish belgilari",
    cards=[
        rule("Ko‘chirma va muallif gapi",
             "Birovning **aynan keltirilgan** gapi — **ko‘chirma gap**, so‘zlovchining gapi — **muallif gapi**. "
             "Ikkalasidan tuzilgan gap — **ko‘chirma gapli qo‘shma gap**. U doimo **ikki qismdan** iborat.",
             78, "Birovning aynan keltirilgan gapi ko‘chirma gap"),
        rule("Joylashuv va tinish belgilari",
             "1) Muallif gapi oldin: **M: «K».** (ikki nuqta, qo‘shtirnoq).\n"
             "2) Ko‘chirma oldin: **«K», — m.** (qo‘shtirnoqdan keyin vergul va tire).\n"
             "3) Muallif gapi o‘rtada: **«K, — m, — k».**\n"
             "Ko‘chirma so‘roq yoki undov bo‘lsa, vergul o‘rniga **?** yoki **!** qo‘yiladi.",
             83, "Abu Rayhon Beruniy aytadi"),
        rule("Qo‘shtirnoq yoki tire",
             "Ko‘chirma gap muallif gapi bilan **bir qatorda** bo‘lsa — **qo‘shtirnoqqa** olinadi. **Yangi qatordan "
             "(abzas)** berilsa — qo‘shtirnoqsiz, boshlanishi oldidan **tire** qo‘yiladi.",
             82, "qo‘shtirnoqqa olinmaydi va uning boshlanishi oldidan tire qo‘yiladi"),
    ],
    examples=[
        ex("Ko‘chirma oldin",
           "«Shoshmang, Ahmadjon», — dedi yigit. Tinish belgilarini tushuntiring.",
           ["Ko‘chirma qo‘shtirnoqda.", "Keyin muallif gapi: vergul va tire, so‘ng kichik harf."],
           "«K», — m.", 80, "Shoshmang, Ahmadjon"),
        ex("Muallif gapi o‘rtada",
           "«Hunari va odobi bo‘lmagan kishidan, — deydi Mahmud Koshg‘ariy, — baxt va davlat ketadi».",
           ["Muallif gapi ko‘chirmani ikkiga bo‘lgan.", "U ikki tomondan vergul va tire bilan ajratilgan."],
           "«K, — m, — k».", 83, "Hunari va odobi bo‘lmagan kishidan"),
    ],
    qs=[
        ch("Birovning aynan keltirilgan gapi nima deyiladi?",
           ["ko‘chirma gap", "muallif gapi", "o‘zlashtirma gap", "kiritma"],
           ["Ko‘chirma gap."],
           78, "Birovning aynan keltirilgan gapi ko‘chirma gap"),
        ch("So‘zlovchining o‘z gapi nima deyiladi?",
           ["muallif gapi", "ko‘chirma gap", "undalma", "ergash gap"],
           ["Muallif gapi."],
           78, "so‘zlovchining gapi esa muallif gapi deyiladi"),
        ch("Ko‘chirma gapli qo‘shma gap necha qismdan iborat?",
           ["ikki", "uch", "bir", "to‘rt"],
           ["Muallif gapi va ko‘chirma gap."],
           79, "Ko‘chirma gapli qo‘shma gaplar doimo ikki qismdan"),
        ch("Muallif gapi ko‘chirma gapdan oldin kelsa, muallif gapidan keyin qaysi belgi qo‘yiladi?",
           ["ikki nuqta", "tire", "vergul", "nuqta"],
           ["«Abu Rayhon Beruniy aytadi: «...»»."],
           83, "Abu Rayhon Beruniy aytadi"),
        ch("Ko‘chirma gap oldin, muallif gapi keyin kelsa, ular orasiga nima qo‘yiladi?",
           ["vergul va tire", "ikki nuqta", "faqat nuqta", "qavs"],
           ["«...», — dedi yigit."],
           80, "Shoshmang, Ahmadjon"),
        ch("Muallif gapi ko‘chirma gap o‘rtasida kelsa, u qanday ajratiladi?",
           ["ikki tomondan vergul va tire bilan", "qavs bilan", "ikki nuqta bilan", "ajratilmaydi"],
           ["«K, — m, — k»."],
           83, "Hunari va odobi bo‘lmagan kishidan"),
        ch("Muallif gapi bilan bir qatorda berilgan ko‘chirma gap qanday yoziladi?",
           ["qo‘shtirnoqqa olinadi", "qavsga olinadi", "oldidan tire qo‘yiladi", "katta harflar bilan"],
           ["Qo‘shtirnoqqa olinadi."],
           82, "muallif gapi bilan ketma-ket bir qatorda berilgan bo‘lsa, qo‘shtirnoqqa olinadi"),
        ch("Yangi qatordan (abzas) berilgan ko‘chirma gap qanday yoziladi?",
           ["qo‘shtirnoqsiz, oldidan tire qo‘yiladi", "qo‘shtirnoqda", "qavsda", "ikki nuqta bilan boshlanadi"],
           ["Oldidan tire."],
           82, "qo‘shtirnoqqa olinmaydi va uning boshlanishi oldidan tire qo‘yiladi"),
        ch("«Intilganga tole yor», — deydi xalqimiz. Muallif gapi qaysi?",
           ["deydi xalqimiz", "Intilganga tole yor", "tole yor", "butun gap"],
           ["«deydi xalqimiz»."],
           79, "Intilganga tole yor"),
        ch("«Rahmat, ona qizim», — dedi muharrir. Ko‘chirma gap qaysi belgi ichida?",
           ["qo‘shtirnoq", "qavs", "tire", "vergul"],
           ["Qo‘shtirnoq ichida."],
           80, "Rahmat, ona qizim"),
    ],
)

# 12 ─ Ko‘chirma va o‘zlashtirma gaplar
lesson(
    "Ko‘chirma va o‘zlashtirma gaplar",
    cards=[
        rule("O‘zlashtirma gap",
             "Hech o‘zgarishsiz keltirilgan o‘zga gapi — **ko‘chirma gap**. **Mazmuni saqlanib, shakli o‘zgartirilgan** "
             "o‘zga gapi — **o‘zlashtirma gap**.",
             83, "mazmuni saqlanib, shakli o‘zgartirilgan o‘zganing gapi esa o‘zlashtirma gap"),
        rule("O‘zlashtirmaga aylantirish",
             "Ko‘chirma o‘zlashtirmaga aylanganda qo‘shma gap **sodda gap** shaklini oladi. Ko‘chirma kesimi "
             "*-ganligini, -ishini, ekanligini* shakliga o‘tadi, undalma esa **to‘ldiruvchiga** aylanadi: «Qizim, "
             "umring uzoq bo‘lsin» → «qizga umri uzoq bo‘lishini tiladi».",
             85, "ko‘chirma gapli qo‘shma gap sodda gap shaklini oladi"),
        card("Tilning kuchi",
             "Bahromshoh o‘g‘illaridan eng shirin narsani, so‘ng eng achchiq narsani so‘radi. Kenja o‘g‘il ikkala safar "
             "ham **til** keltirdi va taxtga loyiq topildi: dunyoda **tildan kuchli** narsa yo‘q.",
             88, "Kenjasi yana til keltiribdi"),
    ],
    examples=[
        ex("Ko‘chirmadan o‘zlashtirmaga",
           "«Tabiat — bizning onamizdir», — dedi muallim.",
           ["Mazmunni saqlaymiz, shaklni o‘zgartiramiz.", "«Muallim tabiat onamiz ekanligini aytdi»."],
           "Muallim tabiat onamiz ekanligini aytdi.", 83, "Muallim tabiat onamiz ekanligini aytdi"),
        ex("Undalma nima bo‘ladi?",
           "— Qizim, umring uzoq bo‘lsin, — dedi yo‘lovchi.",
           ["Undalma «Qizim» → to‘ldiruvchi «qizga».", "Kesim: «bo‘lsin» → «bo‘lishini tiladi»."],
           "Yo‘lovchi qizga umri uzoq bo‘lishini tiladi.", 86, "Yo‘lovchi qizga umri uzoq bo‘lishini tiladi"),
    ],
    qs=[
        ch("Hech o‘zgarishsiz nutqqa olib kirilgan o‘zga gapi nima?",
           ["ko‘chirma gap", "o‘zlashtirma gap", "muallif gapi", "ergash gap"],
           ["Ko‘chirma gap."],
           83, "Hech bir o‘zgarishsiz nutqqa olib kirilgan o‘zganing gapi"),
        ch("Mazmuni saqlanib, shakli o‘zgartirilgan o‘zga gapi nima?",
           ["o‘zlashtirma gap", "ko‘chirma gap", "kiritma", "undalma"],
           ["O‘zlashtirma gap."],
           83, "mazmuni saqlanib, shakli o‘zgartirilgan o‘zganing gapi esa o‘zlashtirma gap"),
        ch("Ko‘chirma gap o‘zlashtirmaga aylantirilganda gap qanday shaklni oladi?",
           ["sodda gap", "bog‘lovchisiz qo‘shma gap", "ergashgan qo‘shma gap", "atov gap"],
           ["Sodda gap."],
           85, "ko‘chirma gapli qo‘shma gap sodda gap shaklini oladi"),
        ch("«Bobom shirinso‘zlik va muloyimlik har qanday baloni qaytarishga qodirligini aytdi.» Bu qanday gap?",
           ["o‘zlashtirma gap", "ko‘chirma gapli qo‘shma gap", "bog‘lovchisiz qo‘shma gap", "undov gap"],
           ["Mazmun saqlangan, shakl o‘zgargan."],
           84, "Bobom shirinso‘zlik va muloyimlik har qanday baloni"),
        ch("Xurramiy deydi: «Chiroyli xulq bilan inson insondir». Bu qanday gap?",
           ["ko‘chirma gapli qo‘shma gap", "o‘zlashtirma gap", "sodda gap", "atov gap"],
           ["Gap aynan keltirilgan."],
           84, "Chiroyli xulq bilan inson insondir"),
        ch("«— Qizim, umring uzoq bo‘lsin, — dedi yo‘lovchi.» O‘zlashtirma ko‘rinishi qaysi?",
           ["Yo‘lovchi qizga umri uzoq bo‘lishini tiladi.", "Qizim, umring uzoq bo‘lsin.", "Yo‘lovchi dedi.",
            "Qiz uzoq yashadi."],
           ["Mazmun saqlandi, shakl o‘zgardi."],
           86, "Yo‘lovchi qizga umri uzoq bo‘lishini tiladi"),
        ch("«Tabiat — bizning onamizdir», — dedi muallim. O‘zlashtirma ko‘rinishi qaysi?",
           ["Muallim tabiat onamiz ekanligini aytdi.", "Muallim: «Tabiat onamiz».", "Tabiat — onamiz.",
            "Muallim tabiatni aytdi."],
           ["«...ekanligini aytdi»."],
           83, "Muallim tabiat onamiz ekanligini aytdi"),
        ch("O‘zlashtirma gapda ko‘chirmadagi «Qizim» undalmasi nimaga aylanadi?",
           ["to‘ldiruvchiga (qizga)", "o‘zgarmaydi", "egaga", "kesimga"],
           ["«qizga» — to‘ldiruvchi."],
           86, "Yo‘lovchi qizga umri uzoq"),
        ch("Bahromshoh rivoyatida kenja o‘g‘il ikkala safar nima keltirdi?",
           ["til", "asal", "may", "qilich"],
           ["Til — eng shirin ham, eng achchiq ham."],
           88, "Kenjasi yana til keltiribdi"),
        ch("«Ibrat» so‘zining ma’nosi qaysi?",
           ["namuna, o‘rnak bo‘ladigan ish", "donolik", "nafislik, go‘zallik", "foyda olmoq"],
           ["Ibrat — namuna, o‘rnak."],
           89, "Namuna, o‘rnak bo‘ladigan ish"),
    ],
)

sys.exit(finish())
