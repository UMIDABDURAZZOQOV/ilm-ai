"""8-sinf, 1-qism. So‘z turkumlari bo‘yicha nazorat."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 8, "So‘z turkumlari bo‘yicha nazorat",
      "grade8/g8-ch08-turkum-nazorat.json", first=26)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "So‘zning gapdagi vazifasini aniqlash",
    ("Ma’no va vazifa", "Mustaqil so‘zga so‘roq berish mumkin. Yordamchi so‘zlar birliklarni bog‘laydi yoki ularga qo‘shimcha ma’no yuklaydi. Modal so‘z esa so‘zlovchining munosabatini bildiradi.", 10, "Yordamchi so‘z turkumlari"),
    ("Kichik nazorat", "«Ehtimol, ular ertaga kelar va bizga yordam berar» gapini yozing. Gumonni, shaxsni va paytni bildirgan so‘zlarni tagiga chizing. Bog‘lovchini doiraga oling.", 14, "NAZORAT ISHI VA TAHLILI"),
    ("Uch belgi", "«Chamasi, u kecha ketgan» gapini tahlil qiling.", ["Gumonni ifodalovchi so‘zni ajrating.","Kim va qachon so‘roqlarini bering."], "Chamasi — modal so‘z, u — kishilik olmoshi, kecha — payt ravishi.", 11, "So‘zlovchining o‘z fikriga munosabati"),
    [
        ("Qaysi so‘z gumonni bildiradi?", ["ehtimol","kecha","ular"], "Ehtimol so‘zlovchi fikrining qat’iy emasligini ko‘rsatadi.", 11, "So‘zlovchining o‘z fikriga munosabati"),
        ("«Ular keldi» gapida kishilik olmoshini yozing.", "ular", "Ular shaxslar nomi o‘rnida kelgan.", 12, "tegishli olmoshlarni qo‘yib"),
        ("«Biz ertaga uchrashamiz» gapidagi payt ravishini yozing.", "ertaga", "Qachon uchrashamiz? Ertaga.", 13, "tegishli ravishlarni qo‘yib"),
        ("«Oldi va o‘qidi»da va qanday so‘z?", ["bog‘lovchi","yuklama","ko‘makchi"], "Va ikki fe’lni teng bog‘laydi.", 10, "Yordamchi so‘z turkumlari"),
        ("«Sen ham borasanmi?» gapida so‘roqni nima ifodalagan?", ["-mi","ham","sen"], "-mi so‘roq yuklamasidir.", 10, "Yordamchi so‘z turkumlari"),
    ])

practice(
    "Adashgan turkumni dalil bilan tuzatish",
    ("Tovushmi yoki hismi?", "Taqlid so‘z tovush yoki holatni aks ettiradi. Undov his-hayajonni bildirishi mumkin. So‘zning takrorlanishi uning turkumini aniqlash uchun yetarli emas.", 11, "Undov, taqlid va modallar"),
    ("Xatolar daftari", "Nazorat ishidan ikkita xatoni ko‘chiring. Har biri yoniga oldingi javobni, tuzatilgan javobni va uni isbotlovchi so‘roq yoki ma’no belgisini yozing.", 14, "NAZORAT ISHI VA TAHLILI"),
    ("Taqillagan eshik", "«Voy, eshik taq-taq etdi!» gapida ikkala ajratiladigan birlik ham undovmi?", ["So‘zlovchining hissini toping.","Eshitilgan tovushni ajrating."], "Voy — undov. Taq-taq — tovushga taqlid.", 11, "Undov, taqlid va modallar"),
    [
        ("«Eh, afsus!» gapidagi eh qaysi turkumga kiradi?", ["undov","taqlid","olmosh"], "Eh afsuslanishni ifodalaydi.", 11, "Undov, taqlid va modallar"),
        ("«Qo‘ng‘iroq jiring-jiring etdi»da nimaga taqlid bor?", ["tovushga","harakat tezligiga","rangga"], "Jiringlash quloq bilan eshitiladi.", 11, "Undov, taqlid va modallar"),
        ("«Kim keldi?»dagi kim kishilik olmoshi deb belgilandi. To‘g‘ri turini tanlang.", ["so‘roq","ko‘rsatish","bo‘lishsizlik"], "Kim so‘zi shaxsni so‘rashga xizmat qiladi.", 12, "qaysi ma‘no turiga mansubligini"),
        ("«U sekin yurdi»dagi sekin paytni bildiradimi?", ["yo‘q, holatni","ha, paytni","yo‘q, o‘rinni"], "Qanday yurdi? Sekin.", 13, "qanday vazifada kelganini ayting"),
        ("«Chamasi»ni undov degan javobni tuzating. Qaysi turkum?", ["modal so‘z","taqlid","bog‘lovchi"], "Chamasi taxmin bildiradi.", 11, "Undov, taqlid va modallar"),
    ])

sys.exit(finish())
