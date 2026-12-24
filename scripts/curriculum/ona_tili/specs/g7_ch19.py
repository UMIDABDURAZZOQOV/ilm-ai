"""Ona tili 7-sinf, 19-mavzu: Oliy Majlis (PDF 179–189).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 19, "Oliy Majlis", "grade7/g7-ch19-oliy-majlis.json", first=36)

# 36 ─ Parlament, atamalar va nuqtali vergul
lesson(
    "Parlament, huquqiy atamalar va nuqtali vergul",
    cards=[
        card("Parlament nima?",
             "O‘zbekiston — demokratik davlat: davlatni **xalq** boshqaradi, saylovda ishongan odamiga ovoz beradi. "
             "O‘zbekistonda parlament **Oliy Majlis** deb ataladi. Unda 250 kishi ishlaydi: **100 senator** va "
             "**150 deputat**.",
             180, "100 nafari senator, 150 nafari esa deputat deb ataladi"),
        card("Qonunchilik atamalari",
             "**Deputat** — vakolatli davlat organiga saylangan kishi, vakil. **Qonun** — hamma uchun majburiy "
             "rasmiy qoida. **Saylov** — ovoz berish orqali davlat organlarini tashkil etish vositasi. "
             "**Parlament** — saylov asosida tuziladigan oliy vakillik va qonunchilik organi.",
             181, "Vakolatli davlat organiga saylangan kishi, vakil"),
        card("Konstitutsiyaning 7-moddasi",
             "«Xalq davlat hokimiyatining **birdan bir manbaidir**». Hokimiyat xalq manfaatlarini ko‘zlab, "
             "Konstitutsiya va qonunlar vakolat bergan idoralar tomonidan amalga oshiriladi.",
             182, "Xalq davlat hokimiyatining birdan bir manbaidir"),
        card("Takrordan qochamiz",
             "«Ko‘pchilik bolalar davlatni prezident boshqaradi deb o‘ylaydi. Ammo **bu** unchalik to‘g‘ri emas». "
             "Butun gapni takrorlash o‘rniga **bu** olmoshi ishlatildi — matn ixcham bo‘ldi.",
             182, "Ammo bu unchalik to‘g‘ri emas"),
        rule("Nuqtali vergul",
             "Reja, qaror, farmon, buyruq, qonun kabi **rasmiy hujjatlardagi** tasniflovchi xatboshilarda bandlar "
             "oxirida **nuqtali vergul** qo‘yiladi. **Oxirgi bandda esa nuqta** qo‘yiladi.",
             184, "bandlar oxirida nuqtali vergul qo‘llanadi"),
    ],
    examples=[
        ex("Atamani topamiz",
           "«Ovoz berish orqali davlat organlarini tashkil etish vositasi» — bu qaysi atama?",
           ["Ovoz berish — saylovning asosi.", "Saylov orqali deputat va senatorlar tanlanadi."],
           "saylov", 181, "Ovoz berish orqali davlat organlari"),
        ex("Bandlarni yozamiz",
           "Uch bandli tasnifni rasmiy hujjat qoidasiga ko‘ra yozing: 1) qaror qabul qilish 2) saylash "
           "3) masalalarni hal etish.",
           ["Har bir band oxirida nuqtali vergul.", "Oxirgi band oxirida nuqta."],
           "1) qaror qabul qilish; 2) saylash; 3) masalalarni hal etish.", 184, "Oxirgi bandda esa nuqta"),
    ],
    qs=[
        ch("O‘zbekistonda parlament qanday ataladi?",
           ["Oliy Majlis", "Vazirlar Mahkamasi", "Oliy sud", "Hokimiyat"],
           ["Parlament — Oliy Majlis."],
           180, "O‘zbekistonda Parlament"),
        ch("Oliy Majlisda nechta senator bor?",
           ["100", "150", "250", "35"],
           ["100 nafari senator."],
           180, "100 nafari senator, 150 nafari esa deputat"),
        ch("Oliy Majlisda jami necha kishi faoliyat yuritadi?",
           ["250", "100", "150", "350"],
           ["250 nafar: 100 senator va 150 deputat."],
           180, "xalq saylagan 250 nafar odam faoliyat yuritadi"),
        ch("«Vakolatli davlat organiga saylangan kishi, vakil» — bu qaysi atama?",
           ["deputat", "senator", "saylov", "qonun"],
           ["Bu — deputat."],
           181, "Vakolatli davlat organiga saylangan kishi, vakil"),
        ch("Hamma uchun majburiy bo‘lgan rasmiy qoida qanday ataladi?",
           ["qonun", "saylov", "parlament", "e’lon"],
           ["Qonun."],
           181, "hamma uchun majburiy bo‘lgan"),
        ch("Konstitutsiyaning 7-moddasiga ko‘ra davlat hokimiyatining birdan bir manbai kim?",
           ["xalq", "prezident", "hukumat", "sud"],
           ["Xalq."],
           182, "Xalq davlat hokimiyatining birdan bir manbaidir"),
        ch("Rasmiy hujjatlardagi tasniflovchi bandlar oxirida qaysi belgi qo‘yiladi?",
           ["nuqtali vergul", "ikki nuqta", "undov", "ko‘p nuqta"],
           ["Nuqtali vergul."],
           184, "bandlar oxirida nuqtali vergul qo‘llanadi"),
        ch("Tasniflovchi bandlarning oxirgisida qaysi belgi qo‘yiladi?",
           ["nuqta", "nuqtali vergul", "vergul", "tire"],
           ["Oxirgi bandda nuqta."],
           184, "Oxirgi bandda esa nuqta"),
        ch("«Ammo bu unchalik to‘g‘ri emas» gapida takrorni qaysi so‘z yo‘qotgan?",
           ["bu", "ammo", "unchalik", "emas"],
           ["«bu» olmoshi oldingi gapning o‘rnini bosgan."],
           182, "Ammo bu unchalik to‘g‘ri emas"),
        txt("Muvoziy so‘zining ma’nodoshini yozing (bir so‘z).",
            "barobar", ["Muvoziy — barobar, teng, parallel."],
            182, "barobar, teng, parallel", accept=["teng", "parallel"]),
    ],
)

# 37 ─ Rasmiy va publitsistik uslub, e’lon matni
lesson(
    "Rasmiy uslub va e’lon matni",
    cards=[
        rule("Rasmiy uslub belgilari",
             "Gaplar **qisqa, aniq** va hamma uchun tushunarli. Gap bo‘laklari odatdagi tartibda. So‘zlar **o‘z "
             "ma’nosida**, sohaning **atamalari** ishlatiladi. Asosan **darak** gaplar, qaror va buyruqlarda — "
             "buyruq gaplar. Kesim xabar mazmunida, bajaruvchi ko‘pincha **noma’lum**: bajariladi, belgilanadi.",
             183, "Gaplar qisqa, aniq va barcha uchun tushunarli"),
        card("Publitsistik uslub",
             "Publitsistik matnda **ta’sirchan** so‘z va birikmalar, maqol va hikmatli so‘zlar, his-hayajon va "
             "**ritorik so‘roq** gaplar, yoyiq undalmalar, takroriy so‘zlar ko‘p: «Keling, ... o‘ylab "
             "ko‘raylik-chi».",
             183, "Ta‘sirchan so‘z va birikmalar, maqol va hikmatli"),
        rule("E’lon talablari",
             "E’londa bo‘lishi kerak: 1) tadbir yoki tanlovning **vaqti va joyi**; 2) **mavzusi**; 3) qatnashish "
             "**shartlari**; 4) o‘tkazuvchi tashkilotning **nomi yoki manzili**.",
             185, "tanlovning vaqti, o‘tkazilish joyi"),
        card("Fe’llar va uslub",
             "Rasmiy uslubga xos fe’llar: **bajariladi, belgilanadi, asoslanadi, tashkil etiladi, "
             "kafolatlanadi**. Publitsistik uslubga xos: **so‘zlashmoqda, bormoqdamiz, namoyish etilyapti**.",
             184, "Bajariladi, aytdi, ko‘rsatiladi, belgilanadi"),
        card("So‘zlar tarixi",
             "**Tovar** — asli turkiy so‘z: «Devonu lug‘atit turk»da **tavar** — mol, mato. U rus tiliga turkiy "
             "tillardan o‘tgan. **Kechqurun**dagi **qurun** qadimda «vaqt» ma’nosini bergan: kechqurun — kechki "
             "vaqt.",
             189, "Tovar g‘irt o‘zbekcha so‘z"),
    ],
    examples=[
        ex("Uslubni aniqlaymiz",
           "«Arizalar, takliflar va shikoyatlar qonunda belgilangan tartibda ko‘rib chiqilishi shart.» "
           "Bu qaysi uslub?",
           ["So‘zlar o‘z ma’nosida, atamalar bor.", "Bajaruvchi noma’lum: ko‘rib chiqilishi."],
           "rasmiy uslub", 184, "qonunda belgilangan tartibda va muddatlarda"),
        ex("E’londa nima yetishmaydi?",
           "3-e’londa (abituriyentlar uchun kurs) o‘quv markazining manzili yo‘q. Bu talabga zidmi?",
           ["Talab: o‘tkazuvchi tashkilot nomi yoki manzili ko‘rsatilishi.", "Manzil berilmagan."],
           "Ha, manzil berilishi kerak edi.", 185, "nomi yoki manzili keltirilishi"),
    ],
    qs=[
        ch("Rasmiy uslubda so‘zlar qanday ma’noda qo‘llanadi?",
           ["o‘z ma’nosida", "ko‘chma ma’noda", "kinoyali", "majoziy"],
           ["So‘zlar o‘z ma’nosida."],
           183, "So‘zlar o‘z ma‘nosida qo‘llanadi"),
        ch("Rasmiy uslubda harakatning bajaruvchisi ko‘pincha qanday bo‘ladi?",
           ["noma’lum", "birinchi shaxs", "undalma bilan", "takrorlanadi"],
           ["Kesim xabar mazmunida, bajaruvchi noma’lum."],
           183, "harakatning bajaruvchisi noma‘lum bo‘ladi"),
        ch("Ritorik so‘roq gaplar va maqollar qaysi uslubga xos?",
           ["publitsistik", "rasmiy", "ilmiy", "faqat rasmiy hujjat"],
           ["Publitsistik uslubga."],
           183, "ritorik so‘roq gaplardan"),
        ch("«kafolatlanadi» fe’li qaysi uslubga xos?",
           ["rasmiy", "publitsistik", "badiiy", "so‘zlashuv"],
           ["Bajaruvchisi noma’lum, rasmiy hujjat fe’li."],
           184, "kafolatlanadi, nishonlangan, bormoqdamiz"),
        ch("«bormoqdamiz» fe’li qaysi uslubga xos?",
           ["publitsistik", "rasmiy", "ilmiy", "qonun matni"],
           ["Xabar ruhidagi, «biz» tilidan — publitsistik."],
           184, "kafolatlanadi, nishonlangan, bormoqdamiz"),
        ch("E’londa nima albatta ko‘rsatilishi kerak?",
           ["tadbirning vaqti va joyi", "e’lon yozuvchining yoshi", "ob-havo", "maqol"],
           ["Vaqti va o‘tkazilish joyi."],
           185, "tanlovning vaqti, o‘tkazilish joyi"),
        ch("2-e’londa videorolik hajmi qancha bo‘lishi kerak?",
           ["20 megabaytdan oshmasligi", "21 megabayt", "100 megabayt", "cheklanmagan"],
           ["20 megabaytdan oshmasligi lozim."],
           186, "Videorolik hajmi 20 megabaytdan oshmasligi lozim"),
        ch("«Tovar» so‘zi asli qaysi tildan?",
           ["turkiy", "rus", "ingliz", "fors"],
           ["Tovar — turkiy so‘z, rus tiliga turkiy tillardan o‘tgan."],
           189, "Tovar rus tiliga turkiy tillardan o‘tgan"),
        ch("«Kechqurun» so‘zidagi «qurun» qadimda qanday ma’noni bildirgan?",
           ["vaqt", "oqshom", "qorakuya", "kun"],
           ["qurun — vaqt; kechqurun — kechki vaqt."],
           189, "qadimgi tilimizda vaqt ma‘nosini bildirgan"),
        txt("Rasmiy hujjatlar uslubi qanday ataladi? (bir so‘z: ... uslub)",
            "rasmiy", ["Rasmiy uslub."],
            183, "qaysilari rasmiy yoki publitsistik uslubga"),
    ],
)

sys.exit(finish())
