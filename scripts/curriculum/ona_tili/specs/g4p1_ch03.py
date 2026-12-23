"""4-sinf, 1-qism: tovushlarni tahlil qilish va undoshlar imlosi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p1", 3, "Tovush va harf, undoshlar hamda tutuq",
      "grade4/g4p1-ch03-tovush-va-undoshlar-imlosi.json", first=7)

HARF = "Har bir so‘zda nechta tovush va nechta harf borligini aniqlang"
UNDOSH = "Berilgan misralardagi undosh harflarni sanang"
BIRIKMA = "3 tasi harf birikmasi, 21 tasi yakka harf bilan belgilanadi"
JUFT = "Maktab - maktabi, odob - odobi, rubob - rubobi, maqsad - maqsadi"
X_H = "xalq havo xona hurmat xaridor harakat xulosa havas"
TUTUQ = "Tutuq belgisi tovush bildirmaydi"
TALAFFUZ = "so‘z oxiridagi tovush tushib qoladi"
USTUN = "ikkinchi ustunga yonma-yon kelgan har xil undoshli so‘zlarni yozing"


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        if isinstance(answer, str):
            assessments.append(txt(prompt, answer, [feedback], page, quote))
        else:
            assessments.append(ch(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Tovush va harf: so‘zni ikki usulda tahlil qilish",
    ("Tovush va yozuv", "Tovushni eshitamiz va aytamiz. Harfni yozamiz va ko‘ramiz. Sh, ch, ng kabi harf birikmalari ikki yozuv belgisi bilan bitta undosh tovushni ifodalashi mumkin.", 12, HARF),
    ("Tahlil tartibi", "So‘zni avval yozuv belgilariga, keyin eshitiladigan tovushlarga ajrating. Harf birikmasini tovush sifatida bitta deb sanang.", 10, "Har bir so‘zda nechta harf va nechta tovush borligini aniqlang"),
    ("Qo‘l va cho‘zsa", "«Cho‘zsa» so‘zida nechta tovush bor?",
     ["Ch birikmasi bitta tovushni bildiradi.", "Ch, o‘, z, s, a — beshta tovush."],
     "5 ta tovush", 10, "Eling senga cho‘zsa qo‘l"),
    [
        ("So‘zni talaffuz qilganda nimani eshitamiz?", ["tovushni", "sahifani", "yozuv belgisi shaklini"], "Tovush eshitiladi, harf yoziladi.", 12, HARF),
        ("«Hayot» so‘zida nechta tovush bor?", "5", "H, a, y, o, t — beshta tovush.", 12, "Bulbul, hayot so‘zlarini tovushlar va harflari jihatidan tahlil qiling"),
        ("«Bulbul» so‘zidagi tovushlar soni nechta?", "6", "B, u, l, b, u, l — oltita tovush.", 12, "Bulbul, hayot so‘zlarini tovushlar va harflari jihatidan tahlil qiling"),
        ("«Cho‘zsa» so‘zining boshidagi tovush qaysi birikma bilan yoziladi?", ["ch", "sh", "ng"], "Ch bitta undosh tovushni ifodalaydi.", 10, "Eling senga cho‘zsa qo‘l"),
        ("Qaysi so‘zda ikki yozuv belgisi bitta sh tovushini bildiradi?", ["shaftoli", "sodiq", "bulbul"], "Sh birikmasi sh tovushini ifodalaydi.", 12, "Ularni namunadagidek yozing. Namuna: Shaftoli"),
    ],
)

practice(
    "Undoshlarni aniqlash: harf birikmasi va talaffuz",
    ("Havoning to‘siqqa uchrashi", "Undosh talaffuzida havo oqimi nutq a’zolarida to‘siqqa uchraydi. B tovushida lablar tutashishi bunga misol.", 18, "Undosh harflarni sanang. Ularni talaffuz qilayotganingizda"),
    ("Harf birikmasi", "Sh, ch va ng bir undosh tovushni ifodalaganda, ularni alohida undoshlar deb sanamang. J harfi esa jo‘ja va jurnal so‘zlarida turlicha eshitiladi.", 19, BIRIKMA),
    ("Tez aytishdagi sh", "«Shamol shovullab shovqin soldi» gapida sh tovushi bilan boshlanadigan so‘zlarni toping.",
     ["Har bir so‘zning boshini tekshiring.", "Shamol, shovullab va shovqin boshida sh birikmasi bor."],
     "shamol, shovullab, shovqin", 21, "Shamol shovullab shovqin soldi"),
    [
        ("Qaysi tovush undosh?", ["b", "a", "o‘"], "B tovushini aytganda lablar tutashadi.", 18, UNDOSH),
        ("Qaysi qatorda undosh harf birikmalari bor?", ["sh, ch, ng", "b, d, g", "a, i, u"], "Bu birikmalar alohida undosh tovushlarni ifodalaydi.", 19, BIRIKMA),
        ("«Dengiz» so‘zida ng nimani bildiradi?", ["bitta undosh tovushni", "ikkita unli tovushni", "bitta unli tovushni"], "Dengizda ng ajralmas bitta tovush.", 21, "Tubsiz dengiz dedingizmi"),
        ("Tez aytishda «Shamol» qaysi tovush bilan boshlanadi?", "sh", "So‘zning dastlabki tovushi sh.", 21, "Shamol shovullab shovqin soldi"),
        ("Jo‘ja va jurnal so‘zlarining boshidagi tovushlar yozuvda qaysi harf bilan beriladi?", "j", "Talaffuzdagi farq ikkala so‘zda ham bir xil j harfi bilan yoziladi.", 19, "j Go‘ja), j (jurnal)"),
    ],
)

practice(
    "So‘z oxiridagi b va d: talaffuz hamda imloni solishtirish",
    ("Yozuvda undoshni saqlash", "So‘z oxiridagi b yoki d talaffuzda p yoki t ga yaqin eshitilishi mumkin. Maktab va maqsad yozuvda b va d bilan tugaydi.", 26, JUFT),
    ("Tekshiruvchi shakl", "Oxiriga unli bilan boshlanadigan qo‘shimcha qo‘shib ko‘ring: maktabi, maqsadi. Undosh aniqroq eshitiladi.", 26, "Talaffuzi va imlosi farq qiladigan undoshlarni aniqlab"),
    ("Maqsad so‘zini tekshirish", "«Maqsat» deb eshitilgan so‘z qanday yoziladi?",
     ["Maqsadi shaklini ayting.", "Unli oldida d aniq eshitiladi."],
     "maqsad", 26, "maqsad - maqsadi"),
    [
        ("Qaysi yozuv to‘g‘ri?", ["maktab", "maktap", "maktad"], "Maktabi shakli b yozilishini ko‘rsatadi.", 26, JUFT),
        ("«Rubop» deb eshitilgan cholg‘u nomini to‘g‘ri yozing.", "rubob", "Rubobi shaklida b aniq eshitiladi.", 26, "rubob - rubobi"),
        ("«Maqsad»ning oxirgi harfi qaysi?", "d", "Maqsadi shaklida d saqlanadi.", 26, "maqsad - maqsadi"),
        ("«Odop» imlosini tekshirish uchun qaysi shakl yordam beradi?", ["odobi", "odopga", "otlar"], "Odobi shaklida oxirgi undoshdan keyin unli keladi.", 26, JUFT),
        ("«Javob» bilan «javobi»da yozuvda qaysi undosh saqlangan?", ["b", "p", "d"], "Ikkala shaklda ham b yoziladi.", 26, "maqsad - maqsadi, javob - javobi"),
    ],
)

practice(
    "X va h undoshlari: so‘zni to‘g‘ri yozish",
    ("Ikki alohida undosh", "X va h yozuvda turli harflardir. Xalq, xona, xulosa x bilan; havo, hurmat, havas h bilan yoziladi.", 30, X_H),
    ("Juft so‘zlarni farqlash", "So‘zning ma’nosiga qarab imloni tanlang. Xol teridagi dog‘ni, hol ahvolni anglatishi mumkin.", 28, "Matnda X va H undoshlari qatnashgan so‘zlarni toping"),
    ("Mos harfni tanlash", "«…urmat» va «…ona» so‘zlarining bosh harfini qo‘ying.",
     ["Hurmat h bilan boshlanadi.", "Xona x bilan boshlanadi."],
     "hurmat, xona", 30, X_H),
    [
        ("«…avo» so‘zining bosh harfini yozing.", "h", "Havo h bilan boshlanadi.", 30, X_H),
        ("Qaysi qatorda ikkala so‘z ham x bilan boshlanadi?", ["xaridor, xulosa", "hurmat, xona", "havas, harakat"], "Xaridor va xulosa x bilan yoziladi.", 30, X_H),
        ("«Uning ahvoli yaxshi» ma’nosiga qaysi so‘z mos?", ["holi", "xoli", "hali"], "Hol — ahvol ma’nosida.", 28, "paxta holiga keltiradi"),
        ("«…unarli kishi xor bo‘lmas» maqolida birinchi so‘zni yozing.", "hunarli", "Hunarli h bilan, xor x bilan yoziladi.", 29, "Hunarli kishi xor bo‘lmas"),
        ("«Xona», «xulosa», «harakat»dan qaysi biri h bilan boshlanadi?", ["harakat", "xona", "xulosa"], "Harakatning birinchi harfi h.", 30, X_H),
    ],
)

practice(
    "Tutuq belgisi: imlo va talaffuzni tahlil qilish",
    ("Belgi tovush emas", "Tutuq belgisi alohida tovush bildirmaydi. Ma’no so‘zida unlini cho‘ziqroq, san’at so‘zida n ni keyingi unlidan ajratib aytishga yordam beradi.", 32, TUTUQ),
    ("O‘rnini toping", "Avval tutuqdan oldin kelgan tovushga qarang. Unli va undoshdan keyingi vazifalarni ajrating. Belgini o‘rnida yozing.", 32, "Tutuq belgisi undoshdan keyin kelganda"),
    ("Ikki so‘zni solishtirish", "«Ma’no» va «san’at» so‘zlarida tutuqdan oldingi tovushni toping.",
     ["Ma’no so‘zida tutuqdan oldin a unlisi bor.", "San’at so‘zida tutuqdan oldin n undoshi bor."],
     "ma’no — unlidan keyin; san’at — undoshdan keyin", 32, "unlining cho‘ziqroq talaffuz qilinishini bildiradi: ma‘no, ba‘zan"),
    [
        ("Tutuq belgisi alohida tovushni bildiradimi?", ["yo‘q", "ha, unli tovushni bildiradi", "ha, undosh tovushni bildiradi"], "Tutuq belgisi tovush emas.", 32, TUTUQ),
        ("«Ba’zan»da tutuq qaysi harfdan keyin?", "a", "Tutuq a unlisidan keyin yozilgan.", 32, "unlining cho‘ziqroq talaffuz qilinishini bildiradi: ma‘no, ba‘zan"),
        ("She’rdagi «sanat» so‘zini to‘g‘ri yozing.", "san’at", "Tutuq n undoshidan keyin qo‘yiladi.", 31, "Menga berding san‘at, bilim"),
        ("Qaysi so‘zda tutuq undoshdan keyin?", ["jur’at", "ma’no", "ba’zan"], "Jur’atda tutuq r undoshidan keyin keladi.", 32, "Tutuq belgisi undoshdan keyin kelganda"),
        ("«Ma’no» so‘zidagi a qanday aytiladi?", ["biroz cho‘ziqroq", "butunlay tushirib qoldiriladi", "d tovushiga aylanadi"], "Tutuq a unlisini cho‘ziqroq talaffuz qilishni bildiradi.", 32, "Tutuq belgisi unlidan keyin kelganda"),
    ],
)

practice(
    "Yonma-yon undoshlar: aytilishi va yozuvdagi to‘liq shakl",
    ("So‘z oxirini tekshiring", "Ba’zi so‘zlarda yonma-yon undoshlardan biri tez talaffuzda aniq eshitilmasligi mumkin. Yozuvda so‘zning barcha harflarini saqlang.", 34, TALAFFUZ),
    ("Bir xil va har xil", "Ikki bir xil undosh bo‘lsa, ikkisini ham yozing: rassom. Har xil undoshlar ham to‘liq yoziladi: do‘st.", 35, USTUN),
    ("Oxirgi harfni tiklash", "«Balan» deb eshitilgan so‘zni yozuvda qanday yozamiz?",
     ["Balandi shaklida d aniq ko‘rinadi.", "Mustaqil shaklda ham d yoziladi."],
     "baland", 34, "Toshkent, poytaxt, baland"),
    [
        ("«Do‘s» deb eshitilgan so‘zni imloga mos yozing.", "do‘st", "So‘z oxirida s va t yoziladi.", 34, "ism, koinot, do‘st"),
        ("Qaysi so‘zda ikkita bir xil undosh yonma-yon?", ["rassom", "yulduz", "poytaxt"], "Rassomda ikki s ketma-ket yoziladi.", 35, "ikki, topishmoq, rassom, bodring"),
        ("Qaysi so‘z oxirida har xil ikki undosh bor?", ["poytaxt", "dengiz", "tillo"], "Poytaxt x va t bilan tugaydi.", 34, "Toshkent, poytaxt, baland"),
        ("«Toshkent»ning oxiridagi qo‘sh undoshlar qaysi?", ["n va t", "s va h", "k va n"], "So‘z oxirida n dan keyin t yoziladi.", 34, "Toshkent, poytaxt, baland"),
        ("«Yulduz» so‘zida har xil undoshlar yonma-yon kelgan joyni toping.", ["l va d", "d va z", "y va l"], "Yulduz so‘zida l dan keyin d yozilgan.", 35, USTUN),
    ],
)

sys.exit(finish())
