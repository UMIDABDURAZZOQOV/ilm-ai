"""Ona tili 7-sinf, 12-mavzu: Elektromobil (PDF 114–124)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 12, "Elektromobil", "grade7/g7-ch12-elektromobil.json", first=22)

D = "ona-tili-7/"
chizma = pic(D + "p114-avtomobil-elektromobil.webp", 114, "130,350,492,470", raw=True)
qismlar = pic(D + "p114-avtomobil-qismlari.webp", 114, "61,536,556,753", raw=True)
korinishlar = pic(D + "p115-avtomobil-korinishi.webp", 115, "47,71,518,237", raw=True)
import_soni = pic(D + "p117-import-diagrammasi.webp", 117, "53,71,508,325", raw=True)
elektromobil = pic(D + "p117-elektromobil.webp", 117, "0,533,595,842", raw=True)
quyosh_uy = pic(D + "p118-quvvatlash.webp", 118, "94,378,523,545", raw=True)
grafik = pic(D + "p120-grafik.webp", 120, "61,211,547,557", raw=True)
kompaniyalar = pic(D + "p122-kompaniyalar-grafigi.webp", 122, "52,111,541,364", raw=True)
shakllar = pic(D + "p122-grafik-shakllari.webp", 122, "140,415,475,668", raw=True)
chumchuq = pic(D + "p124-qush.webp", 124, "71,172,312,359", raw=True)
sur = pic(D + "p124-sur-gosht.webp", 124, "286,459,547,681", raw=True)

# 22 ─ Qaratqich va tushum kelishigining belgili va belgisiz qo‘llanishi
lesson(
    "Kelishiklarning belgili va belgisiz qo‘llanishi",
    figures=[elektromobil, quyosh_uy, chumchuq, sur],
    cards=[
        rule("Belgili va belgisiz qo‘llanish",
             "Qaratqich va tushum kelishiklari qo‘shimchasi ba’zan yozuvda tushib qoladi, lekin ma’no saqlanadi. "
             "Kelishik qo‘shimchasi ko‘rinib tursa — **belgili**, ko‘rinmasa — **belgisiz** qo‘llangan bo‘ladi.",
             119, "Kelishik qo‘shimchasi matnda ko‘rinib turgan bo‘lsa, belgili, ko‘rinmayotgan bo‘lsa"),
        rule("Qachon tushib qoladi?",
             "Kelishikdagi so‘z o‘zi bog‘langan so‘z bilan **ketma-ket** kelsa, qo‘shimcha tushishi mumkin: "
             "sinfning jurnali → sinf jurnali; ovqatni yemoq → ovqat yemoq. Ular orasida **boshqa so‘z** kelsa, "
             "kelishik albatta belgili bo‘ladi: sinf**ning** yangi jurnali; ovqat**ni** tez yemoq.",
             119, "kelishiklar albatta belgili qo‘llanadi"),
        card("Shaxs nomlari va olmoshlar",
             "Kishi ismi va olmoshlar bilan tushum kelishigi belgili qo‘llanadi: Men kecha Asila**ni** ko‘rdim; "
             "Asila u**ni** yetaklab ketdi. Qaratqich ham: Akmal**ning** kitobi uyda qolgan ekan.",
             119, "Men kecha Asilani ko‘rdim"),
        card("So‘zlar tarixi",
             "**Tayr** — qadimda «qush» (Navoiyning «Lison ut-tayr» — «Qush tili» dostoni); «tayyor» so‘zining tub "
             "ildizi «uchadigan, uchuvchan». **Surbet** — «sur» go‘shtdan: quyoshda qurib, qotib qolgan go‘sht kabi "
             "yuzi qattiq, uyatsiz kishi (Eshqobil Shukur).",
             124, "so‘zi tilimiz tarixida", figs=["p124-qush", "p124-sur-gosht"]),
        card("Elektromobil o‘zi nima?",
             "Elektromobil — ichki yonuv dvigateli emas, mustaqil energiya manbai va elektr dvigatellari bilan "
             "ishlaydigan avtomobil. U kamxarj, deyarli ovozsiz yuradi, motor moyi sarflamaydi, zaharli gaz "
             "chiqarmaydi; yurgan paytda o‘zini o‘zi quvvatlaydi.",
             116, "mustaqil energiya manbai bilan ishlaydigan",
             figs=["p117-elektromobil", "p118-quvvatlash"]),
    ],
    examples=[
        ex("Kelishikni tiklaymiz",
           "«O‘qituvchi hovlida o‘ynab yurgan Sobir chaqirdi.» Gapni to‘g‘rilang.",
           ["«Sobir» — kishi ismi, «chaqirdi» kimni? so‘rog‘ini talab qiladi.", "Orada boshqa so‘zlar ham bor — "
            "tushum kelishigi belgili bo‘lishi shart."],
           "O‘qituvchi hovlida o‘ynab yurgan Sobirni chaqirdi.", 119,
           "O‘qituvchi hovlida o‘ynab yurgan Sobirni chaqirdi"),
        ex("Belgisiz qo‘llaymiz",
           "«maktabimizning hovlisi» birikmasini qaratqich kelishigini belgisiz qo‘llab yozing.",
           ["So‘zlar ketma-ket kelgan.", "-ning qo‘shimchasi tushib qolishi mumkin."],
           "maktabimiz hovlisi", 119, "maktabimizning hovlisi"),
    ],
    qs=[
        ch("Kelishik qo‘shimchasi matnda ko‘rinmasa, u qanday qo‘llangan bo‘ladi?",
           ["belgisiz", "belgili", "noto‘g‘ri", "qo‘shma"],
           ["Ko‘rinmasa — belgisiz."],
           119, "ko‘rinmayotgan bo‘lsa, belgisiz qo‘llangan bo‘ladi"),
        ch("Qaysi kelishiklar belgisiz qo‘llanishi mumkin?",
           ["qaratqich va tushum", "jo‘nalish va o‘rin-payt", "chiqish va o‘rin-payt", "faqat bosh kelishik"],
           ["Qaratqich va tushum kelishiklari qo‘shimchasi tushib qolishi mumkin."],
           119, "Ba‘zan qaratqich va tushum kelishiklari qo‘shimchasi yozuvda tushib qoladi"),
        ch("Qaysi birikmada tushum kelishigi belgisiz?",
           ["uy buzmoq", "uyni buzmoq", "ovqatni tez yemoq", "sinfning yangi jurnali"],
           ["uy buzmoq — -ni tushib qolgan."],
           119, "ovqat yemoq; uyni buzmoq"),
        ch("«sinf ... jurnali» orasiga «yangi» qo‘shilsa, qanday yoziladi?",
           ["sinfning yangi jurnali", "sinf yangi jurnali", "sinfni yangi jurnali", "sinfda yangi jurnali"],
           ["Orada boshqa so‘z kelsa, kelishik albatta belgili."],
           119, "sinfning yangi jurnali"),
        ch("«ovqat yemoq» orasiga «tez» qo‘shilsa, qanday yoziladi?",
           ["ovqatni tez yemoq", "ovqat tez yemoq", "ovqatning tez yemoq", "ovqatda tez yemoq"],
           ["Orada so‘z bor — tushum kelishigi belgili."],
           119, "ovqatni tez yemoq"),
        ch("Qaysi gap to‘g‘ri?",
           ["Men kecha Asilani ko‘rdim.", "Men kecha Asila ko‘rdim.", "Men kecha Asilaning ko‘rdim.",
            "Men kecha Asilada ko‘rdim."],
           ["Kishi ismi bilan tushum kelishigi belgili qo‘llanadi."],
           119, "Men kecha Asilani ko‘rdim"),
        txt("«Biz u... ko‘rishga bordik.» Nuqtalar o‘rniga olmoshni to‘g‘ri shaklda yozing (faqat olmoshni).",
            "uni", ["Olmosh bilan tushum kelishigi belgili: uni."],
            123, "Biz u... ko‘rishga bordik"),
        ch("«Tayr» so‘zi qadimda qanday ma’noni bildirgan?",
           ["qush", "tayyor", "go‘sht", "yo‘l"],
           ["Lison ut-tayr — Qush tili."],
           124, "so‘zi tilimiz tarixida"),
        ch("«Surbet» so‘zining o‘zagi «sur» nimani bildiradi?",
           ["quritilgan, qoqlangan go‘sht", "qush", "sovuq havo", "baland tovush"],
           ["Sur go‘sht — quyoshda qurib, qotib qolgan go‘sht."],
           124, "osib quritib qo‘yilgan, qoqlangan go‘sht"),
    ],
)

# 23 ─ Elektromobil: matn, avtomobil qismlari va grafik
lesson(
    "Elektromobil: matn va grafik",
    figures=[chizma, qismlar, korinishlar, import_soni, grafik, kompaniyalar, shakllar],
    cards=[
        rule("Grafik qismlari",
             "Grafikning qismlari: **nom** (sarlavha), **kalit** (shartli belgilar), **vertikal o‘q** va "
             "**gorizontal o‘q**, **vertikal** va **gorizontal o‘zgaruvchilar**. «Elektromobil sotib olish "
             "statistikasi» grafigida gorizontal o‘q yillarni, vertikal o‘q foizlarni ko‘rsatadi.",
             120, "nom kalit vertikal o‘q gorizontal o‘q gorizontal o‘zgaruvchi vertikal o‘zgaruvchi",
             figs=["p120-grafik", "p122-kompaniyalar-grafigi", "p122-grafik-shakllari"]),
        card("Avtomobil qismlari",
             "bamper, fara, shina, g‘ildirak, rul, kapot, eshik, yukxona, oyna artkich, tormoz chirog‘i, tutun "
             "trubinasi, davlat raqami. Qo‘shma otlar qo‘shib yoziladi: **yonko‘zgu, oldoyna, yonoyna**.",
             115, "yonko‘zgu oldoyna yonoyna",
             figs=["p114-avtomobil-elektromobil", "p114-avtomobil-qismlari", "p115-avtomobil-korinishi"]),
        card("Elektromobilning kamxarjligi",
             "To‘liq quvvatlangan elektromobil 250 km yuradi va 47 kW quvvat sarflaydi — uyda quvvatlansa o‘rtacha "
             "14 000 so‘m. Shu masofaga 35 litr benzin — 240 000 so‘m ketadi. O‘zbekistonga import qilingan "
             "elektromobillar: 2018-yil — 13, 2019 — 39, 2020 — 131, 2021 — 809 ta.",
             117, "Elektromobillar odatda to‘liq quvvatlangandan so‘ng 250 km yo‘l bosadi",
             fig="p117-import-diagrammasi"),
        card("Muammolar",
             "Quvvatlash ko‘p vaqt oladi: 220 voltli uy stansiyasida 0 dan 100 foizgacha 8–10 soat. Quvvatlash "
             "stansiyalari hali yetarli emas, ehtiyot qismlar ham muammoli — bu vaqtinchalik muammo "
             "(Muqaddas Musayeva).",
             118, "Quvvatlash stansiyalari ham hali yetarli emas"),
    ],
    examples=[
        ex("Grafikni o‘qiymiz",
           "«Gorizontal o‘q sotilgan avtomobillar sonini ko‘rsatadi.» Bu hukm to‘g‘rimi?",
           ["Grafikning gorizontal o‘qida 2018–2021 yillar yozilgan.", "Demak, u yillarni ko‘rsatadi."],
           "noto‘g‘ri — gorizontal o‘q yillarni ko‘rsatadi", 120,
           "Gorizontal o‘q sotilgan avtomobillar sonini ko‘rsatadi"),
    ],
    qs=[
        ch("Elektromobil nima bilan ishlaydi?",
           ["mustaqil energiya manbai va elektr dvigateli bilan", "ichki yonuv dvigateli bilan",
            "faqat benzin bilan", "bug‘ bilan"],
           ["Elektromobil ichki yonuv dvigateli bilan emas, mustaqil energiya manbai bilan ishlaydi."],
           116, "ichki yonuv dvigateli bilan emas, mustaqil energiya manbai bilan ishlaydigan"),
        ch("Qaysi biri elektromobilning ustunligi emas?",
           ["ko‘p motor moyi sarflaydi", "kamxarj", "deyarli ovozsiz yuradi", "zaharli gaz chiqarmaydi"],
           ["Elektromobil motor moyi sarflamaydi."],
           116, "motor moyi sarflamaydi"),
        ch("To‘liq quvvatlangan elektromobil o‘rtacha qancha yo‘l bosadi?",
           ["250 km", "47 km", "100 km", "500 km"],
           ["To‘liq quvvatlangandan so‘ng 250 km yo‘l bosadi."],
           117, "to‘liq quvvatlangandan so‘ng 250 km"),
        ch("2021-yilda O‘zbekistonga nechta elektromobil import qilingan?",
           ["809 ta", "131 ta", "39 ta", "13 ta"],
           ["Diagrammada 2021-yil — 809."],
           117, "O‘zbekistonga import qilingan elektromobillar soni"),
        ch("220 voltli stansiyada mashina 0 dan 100 foizgacha qancha vaqtda quvvatlanadi?",
           ["8 soatdan 10 soatgacha", "1 soatda", "30 daqiqada", "2 kunda"],
           ["Mashina 8 soatdan 10 soatgacha to‘liq quvvatlanadi."],
           118, "Chunki mashina 8 soatdan 10 soatgacha 0 dan 100 foizgacha to‘liq quvvatlanadi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["yonko‘zgu", "yon ko‘zgu", "yon-ko‘zgu", "yonko‘zgi"],
           ["Avtomobil qismi nomi qo‘shib yoziladi."],
           115, "yonko‘zgu oldoyna yonoyna"),
        ch("Grafikning qaysi qismi shartli belgilarni (qaysi rang nimani bildirishini) ko‘rsatadi?",
           ["kalit", "nom", "vertikal o‘q", "gorizontal o‘q"],
           ["Kalit — grafikdagi belgilarning izohi."],
           120, "nom kalit vertikal o‘q"),
        ch("«Vertikal o‘q foizlarni ko‘rsatadi va har darajada 10% ga o‘sadi.» Bu hukm qanday?",
           ["to‘g‘ri", "noto‘g‘ri", "grafikda bunday ma’lumot yo‘q", "faqat 2021-yil uchun to‘g‘ri"],
           ["Vertikal o‘qda 0% dan 100% gacha, 10% qadam bilan."],
           120, "Vertikal o‘q foizlarni ko‘rsatadi va har darajada 10% ga o‘sadi"),
        ch("Elektromobil muammolaridan biri qaysi?",
           ["quvvatlash stansiyalari hali yetarli emas", "juda shovqinli", "ko‘p benzin yeydi",
            "zaharli gaz chiqaradi"],
           ["Quvvatlash stansiyalari ham hali yetarli emas."],
           118, "Quvvatlash stansiyalari ham hali yetarli emas"),
    ],
)

sys.exit(finish())
