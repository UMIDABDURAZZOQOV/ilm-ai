"""9-sinf, 1-qism. Kirish va nutq odobi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 9, "Kirish va nutq odobi",
      "grade9/g9-ch09-kirish-nutq.json", first=17)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Til bo‘limlari va she’riy murojaat",
    ("Tahlil sathlari", "Fonetika tovushni, leksikologiya so‘z ma’nosini, morfologiya so‘z shakli va turkumini, sintaksis so‘zlarning bog‘lanishi hamda gapni o‘rganadi.", 3, "fonetika, leksikologiya, morfologiya"),
    ("She’rni kuzating", "«Aytgil, do‘stim, nima qildik Vatan uchun?» misrasida so‘roqni, murojaatni va harakatni toping. Savolga o‘zingiz qilgan foydali ish bilan javob yozing.", 4, "Aytgil, do‘stim, nima qildik"),
    ("Bir so‘z, ikki tahlil", "Do‘stim so‘zini turkum va gapdagi vazifasi bo‘yicha tekshiring.", ["Shaxs nomini aniqlang.","Kimga gapirilganiga qarang."], "Do‘stim — ot, misrada undalma.", 4, "Aytgil, do‘stim, nima qildik"),
    [
        ("Tovushni nima o‘rganadi?", ["fonetika","sintaksis","morfologiya"], "Fonetika nutq tovushlarini tekshiradi.", 3, "tovush va harf"),
        ("So‘z ma’nosi qaysi bo‘limda?", ["leksikologiya","fonetika","sintaksis"], "Leksik ma’no o‘rganiladi.", 3, "fonetika, leksikologiya, morfologiya"),
        ("So‘z turkumini qaysi bo‘lim tekshiradi?", ["morfologiya","fonetika","punktuatsiya"], "Turkum morfologik belgi.", 3, "fonetika, leksikologiya, morfologiya"),
        ("Misradagi undalmani yozing.", "do‘stim", "So‘z suhbatdoshga qaratilgan.", 4, "Aytgil, do‘stim, nima qildik"),
        ("Misra oxirida qaysi belgi qo‘yilgan?", ["so‘roq","nuqta","tire"], "Nima qildik degan savol bor.", 4, "Aytgil, do‘stim, nima qildik"),
    ])

practice(
    "So‘zlash odobi va tafakkur",
    ("Lug‘at bilan o‘qish", "Raqamlangan izohlar turli ma’no yoki ma’no qirralarini ajratadi. Tafakkur fikrlash qobiliyatini ham, fikr yuritish jarayonini ham anglatadi.", 8, "insonning fikrlash qobiliyati"),
    ("Kitob va nutq", "O‘qigan ertagingizdan o‘rgangan iborani ayting. Uning o‘rinli qo‘llanishiga misol tuzing. Mutolaa va vaqtni qadrlash orasidagi aloqani tushuntiring.", 7, "So‘zlash odobi oila, maktabdan"),
    ("Savolga dalil", "«Vaqtimni foydali sarfladim»ni qanday isbotlaysiz?", ["O‘qilgan asarni eslang.","Nima o‘rganganingizni ayting."], "Bugun hikoya o‘qib, ikkita yangi iborani suhbatda qo‘lladim.", 8, "Umringiz haqida o‘ylab ko‘rganmisiz"),
    [
        ("So‘zlash odobi qayerda boshlanadi?", ["oila va maktabda","faqat sahnada","faqat safarda"], "Matnda dastlabki muhit ko‘rsatiladi.", 7, "So‘zlash odobi oila, maktabdan"),
        ("Fikrlash qobiliyatini bildiruvchi t bilan boshlangan so‘zni yozing.", "tafakkur", "Lug‘atda fikrlash deb izohlangan.", 8, "insonning fikrlash qobiliyati"),
        ("Izoh raqami nimani ajratadi?", ["ma’no qirrasini","harfni","urg‘uni"], "Izohlar alohida beriladi.", 8, "insonning fikrlash qobiliyati"),
        ("Asqad Muxtor savoli nimaga undaydi?", ["vaqtni qadrlashga","vaqtni unutishga","gapni cho‘zishga"], "Foydali ishlar so‘ralgan.", 8, "Umringiz haqida o‘ylab ko‘rganmisiz"),
        ("Kitob o‘qishning nutqqa foydasi qaysi?", ["iboralar boyiydi","harflar kamayadi","so‘zlar yo‘qoladi"], "Mutolaa yangi birliklarni tanishtiradi.", 7, "So‘zlash odobi oila, maktabdan"),
    ])

practice(
    "Tobe so‘zdan gap bo‘lagiga",
    ("Ikki xil aloqa", "So‘z birikmasida hokim so‘zdan tobe so‘zga savol beriladi. Ega bilan kesim esa gapning asosini hosil qiladi.", 9, "so‘z birikmalari va gap bo‘laklarini"),
    ("Til me’yori", "Qahhorning til qoidasiga e’tibor haqidagi savoliga javob yozing. Bir gapingizdan ega va kesimni, keyin ikkita tobe birikmani ajrating.", 9, "tilni buzayotgan odamlarga"),
    ("Qoidani saqlash", "«O‘quvchi yo‘l qoidasini biladi» gapini tahlil qiling.", ["Kim biladi? O‘quvchi.","Nimani biladi? Yo‘l qoidasini."], "O‘quvchi biladi — asos. Qoidasini biladi — tobe birikma.", 9, "ko‘cha harakati qoidasini"),
    [
        ("«Yo‘l qoidasini biladi»da hokim fe’lni yozing.", "biladi", "Nimani so‘rog‘i undan beriladi.", 9, "ko‘cha harakati qoidasini"),
        ("«O‘quvchi biladi» qanday aloqa?", ["ega va kesim","uyushish","izoh"], "Fikr asosi hosil bo‘lgan.", 9, "so‘z birikmalari va gap bo‘laklarini"),
        ("«Qoidasini» qaysi so‘roqqa javob?", ["nimani","qachon","qanday"], "Tushum kelishigi qo‘llangan.", 9, "ko‘cha harakati qoidasini"),
        ("«Tilni buzmoq»da tobe so‘zni yozing.", "tilni", "Fe’ldan nimani deb so‘raladi.", 9, "tilni buzayotgan odamlarga"),
        ("«To‘g‘ri nutq»da aniqlovchini yozing.", "to‘g‘ri", "Qanday nutq so‘raladi.", 9, "so‘z birikmalari va gap bo‘laklarini"),
    ])

practice(
    "Ham takrori va g‘urur ma’nolari",
    ("Takroriy ham", "Ham uyushgan har bir bo‘lakdan keyin takrorlansa, teng qismlar orasiga vergul qo‘yiladi. Ikkala bo‘lak bir so‘roqqa javob beradi.", 15, "buloq suviga ham, mag‘zavaga ham"),
    ("Bayram taassuroti", "Mustaqillik bayrami haqida uch gap yozing. Birida ham takrorlansin. Boshqasida g‘urur so‘zini iftixor ma’nosida qo‘llang.", 16, "Shon-sharaf hissi, faxr"),
    ("Ikki ma’no", "«G‘ururi sabab hech kimni mensimadi»da iftixor deyish mumkinmi?", ["Mensimadi fe’lini kuzating.","Salbiy bahoga mos izoh tanlang."], "Bu gapda g‘urur kibr ma’nosida kelgan.", 16, "Kibrlanish tuyg‘usi"),
    [
        ("«Suvga ham, tuproqqa ham» qismlarini nima ajratadi?", ["vergul","tire","nuqta"], "Takroriy ham bor.", 15, "buloq suviga ham, mag‘zavaga ham"),
        ("Ikkala so‘z qanday so‘roqqa javob?", ["nimaga","kimdan","qachon"], "Jo‘nalish kelishigi bor.", 15, "buloq suviga ham, mag‘zavaga ham"),
        ("Iftixorga yaqin to‘rt harfli so‘zni yozing.", "faxr", "Shon-sharaf hissi nazarda tutiladi.", 16, "Shon-sharaf hissi, faxr"),
        ("Mensimaslikka yaqin ma’no qaysi?", ["kibr","faxr","havas"], "Kibrlanish salbiy bo‘yoqli.", 16, "Kibrlanish tuyg‘usi"),
        ("«Vatanim bilan faxrlanaman»da qanday baho bor?", ["ijobiy","salbiy","inkor"], "Faxrlanish ijobiy his.", 16, "Shon-sharaf hissi, faxr"),
    ])

sys.exit(finish())
