"""4-sinf, 1-qism: 14–18-darslardagi so‘z tarkibi va ot."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p1", 5, "Qo‘shimchalar, so‘z turkumlari va ot",
      "grade4/g4p1-ch05-qoshimchalar-va-ot.json", first=17)

DARS = "Yangi ma‘noli so‘z hosil qiladigan so‘z yasovchi qo‘shimchalar"
BOGLASH = "qo‘shimchalari so‘zlarni o‘zaro bog‘lovchi qo‘shimchalardir"
TARKIB = "so‘z yasovchi va so‘zlarni o‘zaro bog‘lovchi qo‘shimchalar ishtirok etgan so‘zlarni aniqlang"
TURKUM = "Quyidagi to‘rtlikni so‘roqlar yordamida tahlil qiling"
OT = "Otlar birlik va ko‘plikda qo‘llaniladi"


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
    "So‘z yasovchi qo‘shimchalar: yangi ma’noni izohlash",
    ("Asosdan yangi so‘z", "Yasovchi asosga yangi ma’no qo‘shadi: temir + -chi kasb nomini, meva + -li belgini, ish + -la harakatni bildiradi.", 57, DARS),
    ("Yasovchini ma’noga moslang", "Asosni ayting va qanday so‘z yasamoqchi ekaningizni belgilang. Masalan, bir yurtga mansub odamni ifodalash uchun vatan asosiga -dosh qo‘shiladi.", 53, "g‘azalxon qiziqchi vatandosh ishla"),
    ("Mevali so‘zining tarkibi", "«Mevali daraxt» birikmasida yasama so‘zni tahlil qiling.",
     ["Meva — asos.", "-li meva borligini bildiradigan sifat yasaydi."], "meva + -li", 57, "mevali - meva (asos)"),
    [
        ("«Temirchi» so‘zining asosini yozing.", "temir", "Temirga -chi qo‘shilib shaxs oti hosil bo‘lgan.", 57, "Temirchi - temir (asos)"),
        ("«Nursiz» so‘zi qanday ma’noni bildiradi?", ["nuri yo‘q", "nuri ko‘p", "nur taratdi"], "-siz belgining yo‘qligini bildiradi.", 57, "nursiz - nur (asos)"),
        ("Qaysi yasovchi «ish»dan harakat bildiruvchi so‘z yasaydi?", ["-la", "-chi", "-da"], "Ish + -la — ishla.", 57, "ishla - ish (asos), -la"),
        ("«G‘azalxon» qanday so‘z?", ["g‘azal o‘qiydigan kishi nomi", "g‘azal yozilgan makon", "g‘azallarning soni"], "-xon g‘azal o‘quvchi kishini bildiradigan so‘z yasagan.", 53, "jimjimador g‘azalxon qiziqchi"),
        ("«Vatan» asosidan «bir yurtdan bo‘lgan kishi» ma’nosidagi so‘zni yozing.", "vatandosh", "Vatan + -dosh — vatandosh.", 57, "vatandosh - vatan (asos)"),
    ],
)

practice(
    "So‘zlarni bog‘lovchi qo‘shimchalarni gapga mos qo‘llash",
    ("Bog‘lovchilar", "-ni, -ning, -ga, -da va -dan qo‘shimchalari so‘zlarni gapda bir-biriga bog‘laydi.", 59, BOGLASH),
    ("So‘roqqa mos qo‘shimcha", "Nimani? — -ni, nimaning? — -ning. Yo‘nalish, o‘rin va chiqish uchun qayerga?, qayerda?, qayerdan? so‘roqlaridan foydalaning.", 59, "Matndagi so‘z yasovchi va so‘zlarni o‘zaro bog‘lovchi"),
    ("O‘rin va yo‘nalish", "«Fazo… suzdi» va «Fazo… uchdi» shakllarini o‘rin hamda yo‘nalishga mos to‘ldiring.",
     ["Qayerda suzdi? Fazoda.", "Qayerga uchdi? Fazoga."], "fazoda suzdi; fazoga uchdi", 59, "Fazoda esa fazogirlar vaznsizlik holatini"),
    [
        ("«Havoda suzdi» birikmasidagi -da nimani bildiradi?", ["o‘rinni", "chiqish joyini", "miqdorni"], "Qayerda suzdi? Havoda.", 59, "havoda suzib yurishlariga"),
        ("«Kitob… o‘qidim» birikmasiga qaysi qo‘shimcha mos?", ["-ni", "-ning", "-da"], "Nimani o‘qidim? Kitobni.", 59, BOGLASH),
        ("«Maktab… hovlisi»ga qaysi qo‘shimcha kerak?", ["-ning", "-ni", "-dan"], "Nimaning hovlisi? Maktabning hovlisi.", 59, BOGLASH),
        ("«Xonadan keldi»da chiqish joyini qaysi qo‘shimcha ifodalagan?", "-dan", "Qayerdan keldi? Xonadan.", 59, BOGLASH),
        ("«Yerda» va «yerga» shakllarining farqi qaysi?", ["birinchisi o‘rin, ikkinchisi yo‘nalish bildiradi", "birinchisi yo‘nalish, ikkinchisi o‘rin bildiradi", "ikkalasi son bildiradi"], "Qayerda? Yerda. Qayerga? Yerga.", 59, "Yerda mavjud bolgan tortishish kuchi"),
    ],
)

practice(
    "Asos, yasovchi va bog‘lovchini bitta so‘zda aniqlash",
    ("Qo‘shimchaning vazifasi", "Asosni ajrating. Yasovchi yangi ma’no yasaydi, bog‘lovchi esa so‘zni gapdagi boshqa so‘zga bog‘laydi.", 63, TARKIB),
    ("Tartib bilan tahlil qiling", "So‘zni qismlarga ajratgach, har qism qanday ma’no berishini ayting. Keyin shu so‘z qatnashgan bittadan gap yozing.", 65, "So‘z yasovchi qo‘shimchalar yordamida yangi so‘zlar hosil qiling va yozing"),
    ("Kamtarlikdan misoli", "«Kamtarlikdan» so‘zini uch qismga ajrating.",
     ["Kamtar — asos, -lik xislat nomini yasaydi.", "-dan so‘zni gapdagi boshqa so‘zga bog‘laydi."],
     "kamtar + -lik + -dan", 63, "mehnatsevarlik, kamtarlik, halollik"),
    [
        ("«Halollik» so‘zining asosini yozing.", "halol", "-lik halol asosidan xislat nomi yasagan.", 63, "kamtarlik, halollik, saxiylik kabi xislatlar"),
        ("«Halollikdan» tarkibida qaysi qism yasovchi?", ["-lik", "-dan", "halol"], "-lik yangi so‘z yasaydi.", 63, "kamtarlik, halollik, saxiylik kabi xislatlar"),
        ("«Gulsiz» so‘zidagi yasovchi qaysi?", "-siz", "-siz gul yo‘qligi ma’nosini qo‘shgan.", 65, "o‘quvchi ishla gulsiz"),
        ("Qaysi shaklda bitta yasovchi va bitta bog‘lovchi bor?", ["gulchiga", "gulchi", "gulga"], "Gul + -chi shaxs oti, -ga bog‘lovchi.", 63, TARKIB),
        ("«Kuchli shamol» birikmasidagi kuchli qanday yasalgan?", ["kuch + -li", "kuchl + -i", "ku + -chli"], "-li kuch asosiga qo‘shilgan.", 65, "Kuch... shamol, daraxtlarni qattiq silkitdi"),
    ],
)

practice(
    "So‘z turkumlari: she’r va matnda so‘roq bilan tahlil qilish",
    ("So‘zning vazifasini toping", "Ot nomni, sifat belgini, son miqdor yoki tartibni, fe’l harakatni bildiradi. So‘zga gap ichida so‘roq bering.", 66, TURKUM),
    ("Yozma tahlil", "O‘zingiz yozgan ikki gapdagi ot, fe’l va sifatlarni belgilang. Son ishlatilsa, uning nimaning sanog‘ini yoki tartibini anglatishini yozing.", 66, "Tuzgan hikoyangizda qanday so‘z turkumlari ishtirok etgan"),
    ("Bitta gapda to‘rt turkum", "«Ikkita egri mix bukildi» gapidagi so‘zlarni tahlil qiling.",
     ["Nechta? Ikkita. Qanday? Egri.", "Nima? Mix. Nima qildi? Bukildi."],
     "ikkita — son; egri — sifat; mix — ot; bukildi — fe’l", 66, "Bolg‘ani bir urgandim, Mixning beli egildi"),
    [
        ("«Mixning beli egildi» gapida fe’l qaysi?", "egildi", "Egildi nima qildi? so‘rog‘iga javob.", 66, "Mixning beli egildi"),
        ("«Katta sinfxona» birikmasida qaysi so‘z sifat?", "katta", "Katta sinfxonaning hajmini bildiradi.", 68, "Shunday katta sinfxona"),
        ("«Bir urgandim»da miqdorga oid so‘z qaysi?", ["bir", "urgandim", "ikkalasi"], "Bir son bo‘lib, urish miqdorini bildiradi.", 66, "Bolg‘ani bir urgandim"),
        ("«Bolg‘ani bir urgandim» misrasida buyum nomi qaysi?", ["bolg‘ani", "bir", "urgandim"], "Bolg‘a ot turkumidagi buyum nomi.", 66, TURKUM),
        ("Qaysi gapda sifat va son bir otga bog‘langan?", ["Ikkita kichik daftar oldim.", "Daftarimni oldim.", "Sinfda o‘qiyapman."], "Ikkita va kichik daftarni miqdor hamda belgi bilan tavsiflaydi.", 66, "Tuzgan hikoyangizda qanday so‘z turkumlari ishtirok etgan"),
    ],
)

practice(
    "Ot so‘z turkumi: ma’no guruhlari, birlik va ko‘plik",
    ("Otning so‘roqlari", "Ot shaxs, narsa yoki joy nomini bildiradi. Kim?, kimlar?, nima?, nimalar? va qayer? so‘roqlariga javob bo‘lishi mumkin.", 70, "so‘roqlariga javob bo‘ladigan so‘zlar ot deyiladi"),
    ("Guruhlash", "Otlarni ma’nosi bo‘yicha guruhlang. Matnda alohida birlik va ko‘plik shakllarini toping.", 72, "Avval birlikdagi otlarni, so‘ng ko‘plikdagi otlarni ajrating"),
    ("Hayvon nomlarini taqqoslash", "«Javonda quyonlar, shkafda olmaxon yashardi» gapidagi hayvon nomlarini ajrating.",
     ["Quyonlar — nimalar? Ko‘plik.", "Olmaxon — nima? Birlik."],
     "birlik: olmaxon; ko‘plik: quyonlar", 72, "javonida quyonlar, shkafida olmaxon"),
    [
        ("Qaysi ot kasb egasini bildiradi?", ["baliqchi", "quyon", "javon"], "Baliqchi — kim? so‘rog‘iga javob.", 72, "bemor cho‘ponlar, baliqchilar, o‘tin kesuvchilar"),
        ("«Tipratikan» va «sichqonlar»dan qaysi biri birlikda?", "tipratikan", "Tipratikanda ko‘plik qo‘shimchasi yo‘q.", 72, "divanida tipratikan, sandig‘ida oq sichqonlar"),
        ("«Kompyuter» qaysi ma’no guruhiga kiradi?", ["buyum nomi", "osmon jismi nomi", "shaxs nomi"], "Kompyuter nima? so‘rog‘iga javob.", 70, "Kompyuter, televizorga Kitobdan keyin navbat"),
        ("Qaysi juftlikda ikkala ot ham ko‘plikda?", ["quyonlar, sichqonlar", "quyon, olmaxon", "quyonlar, olmaxon"], "-lar har ikkala otning ko‘plik shaklini bildiradi.", 72, "Avval birlikdagi otlarni, so‘ng ko‘plikdagi otlarni ajrating"),
        ("«Dehqonlar» so‘zining birlik shaklini yozing.", "dehqon", "-lar olib tashlansa, dehqon shakli qoladi.", 72, "o‘tin kesuvchilar, dehqonlar kelishardi"),
    ],
)

sys.exit(finish())
