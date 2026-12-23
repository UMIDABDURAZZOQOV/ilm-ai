"""Ona tili 8-sinf, 2-bo‘lim: Ijodiy matn. Insho va uning turlari (PDF 14–32).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 2, "Ijodiy matn. Insho va uning turlari", "grade8/g8-ch02-insho.json", first=4)

# 4 ─ Ma’lumotnoma va ijodiy-tavsifiy matn; insho
lesson(
    "Ma’lumotnoma matni, ijodiy-tavsifiy matn va insho",
    cards=[
        rule("Ma’lumotnoma matni",
             "Ma’lumotnoma matnida voqea yoki holat haqida **oddiy axborot** beriladi. U obrazlilik va "
             "bo‘yoqdorlikdan, badiiy-tasviriy vositalardan **xoli**; axborot **xolis** bayon qilinadi. Rasmiy "
             "matnlar — misol.",
             15, "voqea-hodisa yoki holat haqida oddiy axborot beriladi"),
        rule("Ijodiy-tavsifiy matn",
             "Ijodiy-tavsifiy matnda dalillar so‘zlovchining **shaxsiy munosabati, nuqtayi nazari** asosida "
             "ifodalanadi, badiiy-tasviriy vositalar qo‘llanishi mumkin. Ilmiy, publitsistik, badiiy matnlar va "
             "**insho** — uning ko‘rinishlari.",
             15, "badiiy-tasviriy vositalar qo‘llanishi mumkin"),
        rule("Insho",
             "Insho — o‘quvchi ijodiy mehnatining **oliy ko‘rinishi**. U **puxta reja** bo‘yicha yoziladi, "
             "mantiqan izchil, imloviy va punktuatsion jihatdan to‘g‘ri, **dalillarga** tayangan bo‘ladi. "
             "«Insho» arabcha: «yaratish, bino qilish».",
             17, "Insho puxta reja bo‘yicha yozilishi"),
        card("Ta’limiy va sinov inshosi",
             "**Ta’limiy (joriy)** insho sinfda yoki uyda yoziladi, izlanishga asoslanadi. **Sinov** inshosi chorak "
             "yoki yil oxirida, sinfda, o‘qituvchi nazoratida yoziladi; manbalardan izlanishga **ruxsat yo‘q**.",
             18, "Sinov inshosida manbalardan izlanishga ruxsat berilmaydi"),
        card("Ko‘chirmakashlik",
             "Inshoda o‘quvchining o‘z fikri va boshqa manbalardan olingan ma’lumot **ajralib turishi** kerak. "
             "Boshqalarning fikrini o‘zinikiday berish ko‘chirmakashlik sifatida salbiy baholanadi.",
             17, "ko‘chirmakashlik sifatida sal"),
    ],
    examples=[
        ex("Matn turini aniqlaymiz",
           "«Alisher Navoiy 1441-yilning 9-fevralida tug‘ildi.» Bu qaysi matn turiga xos?",
           ["Oddiy, xolis axborot.", "Obrazli ifoda yo‘q."],
           "ma’lumotnoma matni", 14, "Alisher Navoiy 1441-yilning 9-fevralida"),
        ex("Inshoning hajmi",
           "8-sinf o‘quvchisi necha sahifali insho yozishi mumkin?",
           ["Hajm yoshga qarab turlicha.", "Darslik misoli: 8-sinf."],
           "5–6 sahifa", 18, "8-sinf o‘quvchisi 5"),
    ],
    qs=[
        ch("Badiiy-tasviriy vositalardan xoli, axborot xolis beriladigan matn qaysi?",
           ["ma’lumotnoma matni", "ijodiy-tavsifiy matn", "badiiy matn", "insho"],
           ["Ma’lumotnoma matni."],
           15, "badiiy-tasviriy vositalardan xoli bo‘ladi"),
        ch("Insho qaysi matn turining ko‘rinishi?",
           ["ijodiy-tavsifiy matn", "ma’lumotnoma matni", "rasmiy hujjat", "e’lon"],
           ["Insho — ijodiy-tavsifiy matn ko‘rinishi."],
           15, "shuningdek, in- sho ham ijodiy-tavsifiy matnning"),
        ch("«Insho» so‘zi qaysi tildan?",
           ["arabcha", "forscha", "ruscha", "turkiy"],
           ["Insho arabcha so‘z."],
           16, "Insho arabcha so‘z bo‘lib"),
        ch("«Insho» so‘zining asl ma’nosi qaysi?",
           ["yaratish, bino qilish", "o‘qish", "yozuv", "sinov"],
           ["«yaratish», «bino qilish», «qurish»."],
           16, "«yaratish», «bino qilish», «qurish» ma‘nosini beradi"),
        ch("Sinov inshosida nimaga ruxsat berilmaydi?",
           ["manbalardan izlanishga", "reja tuzishga", "epigraf qo‘yishga", "o‘z fikrini yozishga"],
           ["Manbalardan izlanishga ruxsat yo‘q."],
           18, "Sinov inshosida manbalardan izlanishga ruxsat berilmaydi"),
        ch("Sinov insholari qachon olinadi?",
           ["chorak yoki o‘quv yili oxirida", "har kuni", "faqat uyda", "ta’tilda"],
           ["Chorak yoki o‘quv yili oxirida."],
           18, "chorak yoki o‘quv yili oxirida olinadi"),
        ch("Bilimlarni boyitish yoki namoyish qilish maqsadiga ko‘ra insho necha xil?",
           ["ikki", "uch", "to‘rt", "bir"],
           ["Ta’limiy (joriy) va sinov inshosi."],
           18, "insho ikki xil bo‘ladi"),
        ch("Boshqalarning fikrini o‘zinikiday berish qanday baholanadi?",
           ["ko‘chirmakashlik sifatida salbiy", "mahorat sifatida", "epigraf sifatida", "ijobiy"],
           ["Ko‘chirmakashlik — salbiy."],
           17, "Boshqalarning fik- rini o‘zinikiday qilib berish"),
        ch("«Buyuk donishmand» qaysi so‘zning ma’nosi?",
           ["mutafakkir", "devon", "nazm", "tig‘"],
           ["Mutafakkir — buyuk donishmand."],
           16, "buyuk donishmand"),
        txt("Nazmiy asarlar to‘plami qanday ataladi? (bir so‘z)",
            "devon", ["Devon — nazmiy asarlar to‘plami."],
            16, "nazmiy asarlar to‘plami"),
    ],
)

# 5 ─ Insho turlari, reja, epigraf
lesson(
    "Insho turlari, reja va epigraf",
    cards=[
        rule("Mazmuniga ko‘ra uch tur",
             "Insho mazmun-mohiyatiga ko‘ra 3 xil: **adabiy** (badiiy asar, qahramonlar haqida), **erkin mavzudagi** "
             "(adabiyot dasturida yo‘q mavzu, ommabop uslub), **ilmiy** (biror fan mavzusi, ilmiy dalillar; tasviriy "
             "vositalar deyarli yo‘q).",
             19, "Insho mazmun-mohiyatiga ko‘ra 3 turli bo‘ladi"),
        rule("Insho rejasi",
             "Insho rejasi uch qismdan iborat: **1. Kirish** (mavzu haqida umumiy fikr) **2. Asosiy qism** (bir "
             "nechta ichki qism) **3. Xulosa** (o‘z fikri lo‘nda). «Rejasiz ish — qolipsiz g‘isht».",
             21, "Har qanday ijodiy ish kabi insho rejasi ham uch"),
        rule("Oddiy va murakkab reja",
             "**Oddiy reja** mavzuni bir bosqichda qismlarga ajratadi; **murakkab reja** esa ajratilgan qismlarni "
             "yana ichki qismlarga bo‘ladi.",
             22, "Oddiy reja insho mavzusini bir bosqichda"),
        rule("Epigraf",
             "Inshoning mazmuniga mos hikmatli so‘z, maqol, ibora yoki badiiy parcha — **epigraf**. U rejadan "
             "keyin, matndan oldin, sahifaning **o‘ng chekkasida** yoziladi; muallif nomi **qavs ichida**. Epigraf "
             "**ixtiyoriy**.",
             27, "Epigraf, odatda, rejadan keyin"),
        card("Ilmiy insho tili",
             "Ilmiy inshoda **terminlar**, ilmiy dalillar ko‘p; ko‘chma ma’noli so‘z, obrazli ibora, maqollar deyarli "
             "ishlatilmaydi. Tili **bo‘yoqdorlik va ta’sirchanlikdan xoli**.",
             28, "Ilmiy insho tili bo‘yoqdorlik va ta‘sirchanlikdan xoli"),
    ],
    examples=[
        ex("Insho turini aniqlaymiz",
           "«Alpomish» dostonida qahramonlik tasviri» — bu qaysi turdagi insho mavzusi?",
           ["Mavzu muayyan badiiy asar haqida.", "Badiiy asar va qahramonlar — adabiy insho."],
           "adabiy insho", 24, "dostonida qahramonlik tasviri"),
        ex("Rejadagi ortiqcha qism",
           "«Hamid Olimjon — baxt va shodlik kuychisi» rejasida «Shoir ijodida shaxs fojiasi tasviri» bandi "
           "qo‘yilgan. Nima uchun u ortiqcha?",
           ["Mavzu — baxt va shodlik.", "Fojia mavzuga zid."],
           "Mavzuga mos emas", 23, "Shoir ijodida shaxs fojiasi tasviri"),
    ],
    qs=[
        ch("Insho mazmun-mohiyatiga ko‘ra necha turli bo‘ladi?",
           ["3", "2", "4", "5"],
           ["Adabiy, erkin mavzudagi, ilmiy."],
           19, "Insho mazmun-mohiyatiga ko‘ra 3 turli bo‘ladi"),
        ch("Adabiyot fani dasturida yo‘q mavzuda yoziladigan insho qaysi?",
           ["erkin mavzudagi", "adabiy", "ilmiy", "sinov"],
           ["Erkin mavzudagi insho."],
           20, "adabiyot fani dasturida mavjud bo‘lmagan mavzuda"),
        ch("Erkin mavzudagi insho qaysi uslubda yoziladi?",
           ["ommabop", "rasmiy-idoraviy", "ilmiy", "so‘zlashuv"],
           ["Ommabop uslubda."],
           25, "Erkin mavzudagi insho ommabop uslubda yoziladi"),
        ch("Tasviriy vositalar deyarli qo‘llanmaydigan insho qaysi?",
           ["ilmiy", "adabiy", "erkin", "badiiy"],
           ["Ilmiy inshoda."],
           20, "Ilmiy inshoda tasviriy vositalar deyarli"),
        ch("Insho rejasi qaysi qismlardan iborat?",
           ["kirish, asosiy qism, xulosa", "sarlavha va xulosa", "faqat asosiy qism", "epigraf va kirish"],
           ["Kirish, asosiy qism, xulosa."],
           21, "Kirish. 2. Asosiy qism. 3. Xulosa"),
        ch("Asosiy qismning ichki qismlari soni qancha bo‘ladi?",
           ["birdan ortiq", "faqat bitta", "aniq uchta", "qismi bo‘lmaydi"],
           ["Ularning miqdori birdan ortiq bo‘ladi."],
           21, "Ularning miqdori birdan ortiq bo‘ladi"),
        ch("Ajratilgan qismlarni yana ichki qismlarga bo‘lish qanday reja?",
           ["murakkab reja", "oddiy reja", "epigraf", "xulosa"],
           ["Murakkab reja."],
           22, "murakkab reja ajratilgan qismlarni yana ichki"),
        ch("Epigraf qayerda yoziladi?",
           ["rejadan keyin, matndan oldin, o‘ng chekkada", "inshoning oxirida", "sarlavhadan oldin", "chap chekkada"],
           ["Rejadan keyin, matndan oldin, o‘ng chekkada."],
           27, "sahifaning o‘ng chekkasida yoziladi"),
        ch("Epigrafda muallif nomi qanday beriladi?",
           ["qavs ichida", "qo‘shtirnoqda", "tire bilan", "yozilmaydi"],
           ["Muallif nomi qavs ichida."],
           27, "muallif nomi qavs ichida beriladi"),
        ch("Inshoda epigraf bo‘lishi shartmi?",
           ["yo‘q, ixtiyoriy", "ha, majburiy", "faqat ilmiy inshoda", "faqat sinov inshosida"],
           ["Epigraf tamoman ixtiyoriy."],
           27, "u tamoman ixtiyoriy"),
    ],
)

sys.exit(finish())
