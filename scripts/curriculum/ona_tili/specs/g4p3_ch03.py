"""4-sinf, 3-qism. Sifatlarning ma’nosi va qo‘llanishi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p3", 3, "Sifatlarning ma’nosi va qo‘llanishi",
      "grade4/g4p3-ch03-sifatlarning-manosi.json", first=8)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, source in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], *source))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


M = (21, "Sifatlarning ma‘nodoshlarini topib")
G = (20, "ikkitasini bitta gapda qatnashtirib")
practice(
    "Sifatlarning ma’no munosabati. Yaqin ma’noli so‘zlar",
    ("Ma’nodosh sifatlar", "Bir-biriga yaqin belgini bildirgan sifatlar ma’nodosh bo‘la oladi. «Jasur bola» o‘rniga «botir bola» desak, uning qo‘rqmasligini ifodalaymiz.", *M),
    ("Ikki birikma, bir gap", "Ikkita sifatli birikmani tanlang va bitta gapda ishlating. So‘ng sifatni ma’nodoshi bilan almashtirib, gap mazmuni saqlanganini tekshiring.", *G),
    ("Takrorni kamaytirish", "«Katta maydon yonida katta bog‘ bor» gapida takrorlangan sifatning birini almashtiring.",
     ["Katta so‘ziga yaqin ma’noli so‘z tanlayman.", "Ulkan so‘zi ham bog‘ning hajmini bildiradi."],
     "Katta maydon yonida ulkan bog‘ bor.", 21, "Namuna: katta - ulkan"),
    [
        ("«Go‘zal»ga ma’nodosh sifatni toping.", ["chiroyli", "sezgir", "kuchli"], "Go‘zal va chiroyli bir-biriga yaqin belgini bildiradi.", M),
        ("«Mard, botir, shirin» qatorida qaysi so‘z boshqalariga ma’nodosh emas?", "shirin", "Mard va botir jasoratni bildiradi.", M),
        ("«Ziyrak bola»dagi sifatni almashtiring.", ["sezgir bola", "katta bola", "quvnoq bola"], "Ziyrak bola narsalarni tez payqaydi.", M),
        ("«Mazali taom»ga yaqin birikmani toping.", ["xushta’m taom", "sovuq taom", "suyuq taom"], "Xushta’m taomning mazasi yoqimli.", M),
        ("«Mehribon ona chiroyli gul ekdi» gapida gulga bog‘langan sifatni yozing.", "chiroyli", "Mehribon onaga, chiroyli gulga bog‘langan.", G),
    ])

T = (22, "So‘z birikmalaridagi sifatlarning ma‘nosini taqqoslang")
Q = (22, "shirin olma - shirin so‘z")
practice(
    "Sifatning o‘z va ko‘chma ma’nosi. Shirin olma, shirin so‘z",
    ("Otga qarab ma’noni toping", "Shirin olma deganda ta’mni sezamiz. Shirin so‘z deganda yoqimli gapni tushunamiz. Ta’m belgisi gapga ko‘chirilgan.", *Q),
    ("Juft misollar", "Bitta sifatni avval haqiqiy belgi, keyin boshqa narsaga ko‘chgan belgi sifatida ishlating. Ikki gap tuzing. Ko‘chma ma’noni o‘z so‘zingiz bilan ayting.", *T),
    ("Masofa yoki do‘stlik", "«Yaqin yo‘l» va «yaqin dugona» birikmalarini taqqoslang.",
     ["Yo‘l haqida gapirsak, masofani o‘lchash mumkin.", "Dugonam uzoqda yashasa ham menga qadrdon bo‘lishi mumkin."],
     "Yaqin yo‘l masofani, yaqin dugona qadrdonlikni bildiradi.", 22, "yaqin yo‘l - yaqin dugona"),
    [
        ("«Shirin so‘z»dagi sifat nimani bildiradi?", ["Yoqimli muomalani", "Shakar miqdorini", "Ovoz balandligini"], "So‘zning ta’mi bo‘lmaydi. U kishiga yoqadi.", Q),
        ("Qaysi birikmada sifat o‘z ma’nosida?", ["achchiq qalampir", "achchiq gap", "achchiq xotira"], "Qalampirning ta’mini sezish mumkin.", T),
        ("«Yaqin dugona» birikmasida yaqin o‘rniga nima qo‘yamiz?", ["qadrdon", "qisqa", "past"], "Do‘stlik nazarda tutilgan.", T),
        ("«Qattiq tosh» va «qattiq gap» birikmalaridan ko‘chma ma’noni yuzaga keltirgan otni yozing.", "gap", "Gapga nisbatan qattiq so‘zi keskin degan ma’noni bildiradi.", T),
        ("«Uning shirin so‘zi kayfiyatimni ko‘tardi» gapidan ko‘chma ma’noli sifatni yozing.", "shirin", "Shirin so‘z yoqimli gapdir.", Q),
    ])

D = (23, "Moviy osmonda oppoq bulutlar")
B = (23, "Ko‘zi qora bola, so‘zi shirin qiz")
X = (24, "ijobiy va salbiy xislatlarni ikkiga ajratib yozing")
practice(
    "Saylanma diktant. Tashqi belgi va inson xislati",
    ("Tasvirni qanday tushunamiz?", "Ko‘zi qora deganda ko‘zning rangini ko‘ramiz. Ichi qora deganda esa birovga yaxshilikni ravo ko‘rmaydigan odamni tushunamiz. Ikkinchi ifodada qora ko‘chma ma’noda.", *B),
    ("Ikki guruhga ajrating", "Qahramonning qilgan ishiga qarab uning xislatini toping. Yordam bergan va do‘stini aldagan ikki qahramon haqida gap yozing. Ijobiy va salbiy sifatlarni ajrating.", *X),
    ("Faqat sifatlarni yozamiz", "«Moviy osmonda oppoq bulutlar suzdi» gapidan sifatlarni ajrating.",
     ["Osmon qanday? Moviy.", "Bulutlar qanday? Oppoq. Ikkala sifat ham ko‘rinib turgan rangni bildiradi."],
     "Moviy, oppoq.", *D),
    [
        ("«So‘zi shirin qiz» ifodasida shirin qanday ma’noda?", ["Ko‘chma ma’noda", "Ta’m ma’nosida", "Rang ma’nosida"], "So‘zning yoqimliligi nazarda tutilgan.", B),
        ("«Ko‘zi qora bola» birikmasidan rangni yozing.", "qora", "Qora ko‘zning bevosita rangidir.", B),
        ("«Osmonda oppoq bulut suzdi» gapidan sifatni yozing.", "oppoq", "Qanday bulut? Oppoq.", D),
        ("Topilgan buyumni egasiga qaytargan bolaga qaysi sifat mos?", ["halol", "yolg‘onchi", "hasadgo‘y"], "O‘zganing buyumini qaytarish halollikdan.", X),
        ("«Mehribon, hasadgo‘y, odobli» qatoridan salbiy xislatni yozing.", "hasadgo‘y", "Boshqalarning yutug‘ini ko‘ra olmaslik salbiy xislat.", X),
    ])

R = (26, "rang-tus - oq, sariq, nimrang")
H = (26, "xil-xususiyat - mehribon, ishchan, dangasa")
L = (26, "shakl-hajm - yassi, keng, tor")
practice(
    "Sifatlarning ma’no turlari. To‘rt guruh",
    ("Belgi nimani bildiradi?", "Rang-tus narsaning rangini, maza-ta’m ta’mini, shakl-hajm ko‘rinishi yoki kattaligini, xil-xususiyat esa odam yoki narsaga xos belgini bildiradi.", *R),
    ("Sinfimizdagi voqea", "Sinfingizdagi qiziq voqeani ayting. Unga sarlavha qo‘ying. Ishlatgan sifatlaringizni topib, har biri qaysi guruhga kirishini izohlang.", 28, "sinfingizda bo‘lgan eng qiziq voqeani"),
    ("Bir gapda to‘rt belgi", "«Mehribon do‘stim katta, qizil, shirin olma berdi» gapini tahlil qiling.",
     ["Mehribon do‘stimning xususiyatini bildiradi.", "Katta olmaning hajmini, qizil rangini, shirin mazasini bildiradi."],
     "Xususiyat — mehribon, hajm — katta, rang — qizil, ta’m — shirin.", *H),
    [
        ("«Yassi tosh» birikmasidagi sifatning guruhi qaysi?", ["Shakl-hajm", "Maza-ta’m", "Rang-tus"], "Yassi toshning shaklini bildiradi.", L),
        ("«Ishchan, oq, shirin» qatoridan xil-xususiyatni bildirgan so‘zni yozing.", "ishchan", "Ishchan mehnat qilishga moyillikni bildiradi.", H),
        ("«Sariq, tor, dangasa» qatoridan rangni yozing.", "sariq", "Tor hajmga, dangasa xususiyatga oid.", R),
        ("«Nordon olcha»da qanday belgi bor?", ["Maza-ta’m", "Rang-tus", "Shakl-hajm"], "Nordon olchaning ta’mini bildiradi.", (26, "shirin, nordon, bemaza")),
        ("«Mitti qo‘llar»da mitti qanday belgini bildiradi?", ["Hajmni", "Rangni", "Ta’mni"], "Mitti juda kichik degani.", (27, "mitti qo‘llari bilan")),
    ])

U = (29, "Ma‘nodosh va qarama-qarshi ma‘noli sifatlarni")
F = (30, "rangi qizil, shakli dumaloq")
V = (32, "Berilgan sabzavotlarni rangi mos kelgan")
practice(
    "Rang-tus va maza-ta’m. Meva va sabzavotlar jadvali",
    ("Rang va ta’m", "Rangni ko‘z bilan ajratamiz, ta’mni totib bilamiz. Qizil so‘zi mevaning rangini bildiradi. Bir xil rangdagi mevalarning ta’mi har xil bo‘lishi mumkin.", *F),
    ("Kuzatish jadvali", "Uch ustun oching. Birinchisiga sabzavot nomini, ikkinchisiga rangini, uchinchisiga siz bilgan ta’mini yozing. Qaysi ikki qatorda rang bir xil bo‘lib, ta’m farqlanishini ayting.", *V),
    ("Qizil rangning ikki xil ta’mi", "«Qizil olma shirin. Qizil anor nordon» gaplaridagi o‘xshashlik va farqni toping.",
     ["Har ikkala meva uchun qizil so‘zi ishlatilgan.", "Biri shirin, ikkinchisi nordon deb tasvirlangan."],
     "Bu mevalarning rangi bir xil, mazasi har xil.", *F),
    [
        ("«Yashil, nordon, dumaloq» qatoridan rangni yozing.", "yashil", "Nordon ta’mni, dumaloq shaklni bildiradi.", V),
        ("«Qizil, taxir, mayda» qatoridan maza bildirgan sifatni yozing.", "taxir", "Taxir ta’m bildiradi.", F),
        ("«Qizil qalampir, qizil pomidor» juftligida qaysi belgi umumiy?", ["Rang", "Shakl", "Ta’m"], "Berilgan ikkala birikmada qizil sifati bor.", (31, "Qalampir, pomidor, rediska")),
        ("Qaysi juftlik ma’nodosh?", ["mazali va xushta’m", "mazali va bemaza", "shirin va qizil"], "Mazali va xushta’m yoqimli ta’mni bildiradi.", U),
        ("«Mazali» so‘ziga qarama-qarshi sifatni tanlang.", ["bemaza", "xushta’m", "yashil"], "Bemaza so‘zi mazali so‘ziga zid.", U),
    ])

sys.exit(finish())
