"""2-sinf, 4-qism. Ixtirodan devoriy gazetagacha."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g2-p4", 4, "Ixtirodan devoriy gazetagacha",
      "grade2/g2p4-ch04-ixtiro-gazeta.json", first=8)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Eng yaxshi ixtiro haqida gap",
    ("Gap tuzish", "Gapda so‘zlar bir-biriga bog‘lanadi va tugallangan fikr bildiradi. Gapni bosh harf bilan boshlang.", 8, "Gap nimalardan tuziladi"),
    ("Fikringizni ayting", "Sizga foydasi tekkan buyumni tanlang. Nega uni yaxshi ixtiro deb bilasiz? Ikki gap ayting.", 6, "eng yaxshi ixtiro"),
    ("So‘zlarni ulang", "«Taqdi, buvim, ko‘zoynak»dan gap tuzing.", ["Kim? Buvim.","Nima qildi? Taqdi."], "Buvim ko‘zoynak taqdi.", 6, "Ko‘zoynakni ixtiro"),
    [
        ("Buvi nimani qadrladi?", ["ko‘zoynakni","qalamni","to‘pni"], "Buvi ko‘zoynakni aytgan.", 6, "Ko‘zoynakni ixtiro"),
        ("Gap nimadan tuziladi?", ["so‘zlardan","raqamdan","faqat belgidan"], "So‘zlar bog‘lanadi.", 8, "Gap nimalardan tuziladi"),
        ("Gap boshida qanday harf yoziladi?", ["bosh","kichik","faqat unli"], "Birinchi so‘z bosh harfda.", 8, "Gap nimalardan tuziladi"),
        ("Fikrni qaysi so‘z bilan asoslaysiz?", ["chunki","lekin","yoki"], "Chunki sababni bildiradi.", 6, "eng yaxshi ixtiro"),
        ("«Buvim ko‘zoynak taqdi»dagi harakatni yozing.", "taqdi", "Buvim nima qildi?", 6, "Ko‘zoynakni ixtiro")
    ])

practice(
    "Quyosh batareyasi va gap asosi",
    ("Gap asosi", "Kim yoki nima haqida aytilganini va u haqida nima deyilganini toping. «Chiroq yondi» gapida chiroq va yondi asosni hosil qiladi.", 20, "shu gapning asosi"),
    ("Texnologiya haqida", "Temur so‘ragan buyum nomini ayting. Uy jihozlaridan biri nima qilishini gap bilan ifodalang. Gap asosini toping.", 18, "Bu - quyosh batareyasi"),
    ("Kerakli ikki so‘z", "«Xonada chiroq yondi» gapining asosini toping.", ["Nima? Chiroq.","Nima qildi? Yondi."], "Chiroq yondi.", 18, "chiroqlar, televizor va muzlatkich"),
    [
        ("Temur nima haqida so‘radi?", ["quyosh batareyasi","kitob","to‘p"], "Dadasi buyumni nomladi.", 18, "Bu - quyosh batareyasi"),
        ("«Televizor ishladi»da nima ishladi?", "televizor", "Gap televizor haqida.", 18, "chiroqlar, televizor va muzlatkich"),
        ("«Chiroq yondi»da nima qildi?", "yondi", "Harakatni topdik.", 20, "shu gapning asosi"),
        ("«Xonada chiroq yondi»da qaysi so‘z asosga kirmaydi?", "xonada", "U joyni ko‘rsatadi.", 20, "shu gapning asosi"),
        ("Gap asosini toping. «Oshxonada muzlatkich turibdi.»", ["Muzlatkich turibdi","Oshxonada muzlatkich","Oshxonada turibdi"], "Nima turibdi? Muzlatkich.", 18, "chiroqlar, televizor va muzlatkich")
    ])

practice(
    "Devoriy gazeta uchun xabar",
    ("Matn va sarlavha", "Bir mavzuga bog‘langan gaplar matn hosil qiladi. Sarlavha matn nima haqida ekanini bildiradi. Xabarda kim, qachon va nima qilganini yozing.", 52, "Matnga sarlavha qo‘yish"),
    ("Gazetaga yozing", "Sherzod va bobosi suhbatini eslang. Sinfingizdagi bir yangilikni ikkita bog‘langan gap bilan ayting. Xabaringizga sarlavha qo‘ying.", 50, "Sherzod: Bobo, nima"),
    ("Xabar yoki e’lon?", "«Ertaga kutubxonada kitob bayrami bo‘ladi. Barchangizni kutamiz!»ga nom bering.", ["Tadbir nomini toping.","O‘quvchi taklif etilganini belgilang."], "«Kitob bayrami» — tadbirga chorlovchi e’lon.", 50, "turli e‘lonlar chop"),
    [
        ("Bobo nima o‘qiyapti?", "gazeta", "Javob suhbatda bor.", 50, "Sherzod: Bobo, nima"),
        ("Tadbir qachon bo‘ladi?", "ertaga", "E’londa vaqt berilgan.", 50, "turli e‘lonlar chop"),
        ("Tadbir qayerda?", "kutubxonada", "Joy ko‘rsatilgan.", 50, "turli e‘lonlar chop"),
        ("Matnga mos nom nima deyiladi?", "sarlavha", "U mavzuni bildiradi.", 52, "Matnga sarlavha qo‘yish"),
        ("Kitob bayrami matniga mos keyingi gap qaysi?", ["Yangi kitoblar namoyish etiladi","Daryo muzladi","Ot yugurdi"], "Gap shu mavzuni davom ettiradi.", 52, "Matnga sarlavha qo‘yish")
    ])

sys.exit(finish())
