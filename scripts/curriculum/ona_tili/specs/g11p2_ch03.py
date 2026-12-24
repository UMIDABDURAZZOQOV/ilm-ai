"""Ona tili 11-sinf, 2-qism, III fasl: Barqaror birikmalar — nutqimiz ko‘rki (PDF 48–58)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p2", 3, "Barqaror birikmalar — nutqimiz ko‘rki", "grade11/g11p2-ch03-barqaror-birikmalar.json",
      first=5)

# 5 ─ So‘z va ibora teng emas
lesson(
    "So‘z va ibora teng emas",
    cards=[
        rule("Ibora doim bo‘yoqdor",
             "So‘z bo‘yoqli yoki bo‘yoqsiz bo‘ladi, **ibora esa doim bo‘yoqdor**. Ma’nosi so‘zga teng, lekin "
             "bo‘yoqdorligi sababli bu tenglik buziladi — iborani so‘z bilan **har doim almashtirib bo‘lmaydi**.",
             49, "Shuning uchun iborani"),
        rule("Iboraning xususiyatlari",
             "Ibora boshqa tilda **aynan muqobilga ega emas**; **o‘zlashma ibora bo‘lmaydi**. Iboralarni ko‘p qo‘llash — "
             "til bilimi va **nutqiy salohiyat** yuqoriligi belgisi.",
             49, "Ibora boshqa tilda aynan muqobilga ega emas"),
        card("Misollar",
             "*xursand bo‘lmoq* → *bahri dili ochilmoq*, *ko‘ngli ko‘tarilmoq*; *tez* → *ko‘z ochib yumguncha*, "
             "*hash-pash deguncha*.",
             49, "ko‘z ochib yumguncha"),
    ],
    examples=[
        ex("So‘zni ibora bilan almashtirish",
           "«Juda tez qaytdi» gapidagi «juda tez» o‘rniga ibora qo‘ying.",
           ["Tezlikni bildiruvchi ibora.", "ko‘z ochib yumguncha."],
           "ko‘z ochib yumguncha qaytdi", 49, "ko‘z ochib yumguncha"),
    ],
    qs=[
        ch("Iboralar uslubiy jihatdan qanday?",
           ["har doim bo‘yoqdor", "har doim bo‘yoqsiz", "faqat rasmiy", "faqat ilmiy"],
           ["Doim bo‘yoqdor."],
           49, "Shuning uchun iborani"),
        ch("Nega iborani so‘z bilan har doim almashtirib bo‘lmaydi?",
           ["bo‘yoqdorligi sababli tenglik buziladi", "ibora uzun", "ibora eskirgan", "ibora chet tildan"],
           ["Bo‘yoqdorlik."],
           49, "Shuning uchun iborani"),
        ch("Ibora boshqa tilda aynan muqobilga egami?",
           ["yo‘q", "ha, doim", "faqat rus tilida", "faqat ingliz tilida"],
           ["Ega emas."],
           49, "Ibora boshqa tilda aynan muqobilga ega emas"),
        ch("O‘zlashma ibora bo‘ladimi?",
           ["yo‘q", "ha", "faqat arabcha", "faqat forscha"],
           ["Bo‘lmaydi."],
           49, "Ibora boshqa tilda aynan muqobilga ega emas"),
        ch("Iboralarni ko‘p qo‘llash nimadan dalolat beradi?",
           ["til bilimi va nutqiy salohiyat yuqoriligidan", "savodsizlikdan", "shoshqaloqlikdan", "hech nimadan"],
           ["Salohiyat."],
           49, "nutqiy salohiyat yuqoriligidan dalolat beradi"),
        ch("«xursand bo‘lmoq» ma’nosidagi ibora qaysi?",
           ["bahri dili ochilmoq", "ko‘z ochib yumguncha", "hash-pash deguncha", "qulog‘i ding"],
           ["bahri dili ochilmoq."],
           49, "ko‘nglingiz ko‘tariladi"),
    ],
)

# 6 ─ Maqol va tasviriy ifoda
lesson(
    "Maqolni o‘rinli qo‘llash; tasviriy ifoda",
    cards=[
        rule("Maqol",
             "Maqol — **xalq og‘zaki ijodi janri** va **til birligi**; ixcham, mazmunli, ta’sirchan ifoda. "
             "Biror **nutq vaziyatiga xos**, shuning uchun ba’zan bir-birini **inkor etadi**: *Yaxshilik qil, umidvor bo‘l* "
             "— *Yaxshilik qil — unut*. Maqol **evfemizm** vazifasini ham bajaradi.",
             52, "ixcham, mazmuniy va ta‘sirchanlik"),
        rule("Tasviriy ifoda",
             "Narsa nomining **bo‘yoqdor muqobili** bo‘lgan birikma: *oltin qanot qushlar* (samolyot), *aql gimnastikasi* "
             "(shaxmat). Ko‘proq **publitsistikaga** xos. Ma’nosi so‘zga teng, lekin bo‘yoqdorligi bilan farqlanadi.",
             56, "narsalar nomining bo‘yoqdor muqobili"),
        card("Bitta va ikki narsa",
             "Bir narsaga bir necha tasviriy ifoda: *maqol — so‘z ko‘rki, otalar so‘zi, fikr qaymog‘i*. Ikki narsaga "
             "bitta ifoda (**omonimlik**): *bahor elchisi — qaldirg‘och, boychechak*.",
             56, "Tasviriy ifodaga ham omonimlik xos"),
    ],
    examples=[
        ex("Tasviriy ifoda",
           "«bahor elchisi» qaysi narsalarni bildirishi mumkin?",
           ["Ikki narsaga bitta ifoda — omonimlik.", "Qaldirg‘och va boychechak."],
           "qaldirg‘och, boychechak", 56, "Bahor elchisi"),
    ],
    qs=[
        ch("Maqol nima?",
           ["xalq og‘zaki ijodi janri va til birligi", "faqat she’r", "faqat ilmiy atama", "chet so‘z"],
           ["Janr va til birligi."],
           52, "ixcham, mazmuniy va ta‘sirchanlik"),
        ch("Nega maqollar ba’zan bir-birini inkor etadi?",
           ["har biri biror nutq vaziyatiga xos", "xato tuzilgan", "turli tillardan", "eskirgan"],
           ["Vaziyatga xos."],
           52, "bir-birini inkor etadi"),
        ch("Maqollar qaysi vazifani ham bajaradi?",
           ["evfemizm", "disfemizm", "atama", "qisqartma"],
           ["Evfemizm."],
           52, "Maqollar evfemizm vazifasini ham bajaradi"),
        ch("Tasviriy ifoda nima?",
           ["narsa nomining bo‘yoqdor muqobili bo‘lgan birikma", "qo‘shma so‘z", "maqol", "olmosh"],
           ["Bo‘yoqdor muqobil."],
           56, "narsalar nomining bo‘yoqdor muqobili"),
        ch("Tasviriy ifoda ko‘proq qaysi uslubga xos?",
           ["publitsistik", "rasmiy", "ilmiy", "so‘zlashuv"],
           ["Publitsistika."],
           56, "ko‘proq publitsistikaga xos"),
        ch("«Oltin qanot qushlar uchsin» gapidagi tasviriy ifoda nimani bildiradi?",
           ["samolyotlarni", "burgutlarni", "kapalaklarni", "bulutlarni"],
           ["Samolyot."],
           56, "Oltin qanot qushlar uchsin"),
        ch("«fikr qaymog‘i» nimaning tasviriy ifodasi?",
           ["maqolning", "kitobning", "qalamning", "maktabning"],
           ["Maqol."],
           56, "fikr qaymog‘i"),
        ch("Tasviriy ifodaga omonimlik xosmi?",
           ["ha", "yo‘q", "faqat she’rda", "faqat ilmiy matnda"],
           ["Xos."],
           56, "Tasviriy ifodaga ham omonimlik xos"),
    ],
)

sys.exit(finish())
