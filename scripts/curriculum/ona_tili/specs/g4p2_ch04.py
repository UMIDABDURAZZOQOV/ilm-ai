"""4-sinf, 2-qism. Yo‘nalish, o‘rin va chiqish ma’nolari."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p2", 4, "Yo‘nalish, o‘rin va chiqish ma’nolari",
      "grade4/g4p2-ch04-jonalish-orin-payt-chiqish.json", first=12)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, source in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], *source))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


J = (36, "Kimga? Nimaga? Qayerga?")
I = (37, "shaklida qo‘shilishi sababini ayting")
B = (38, "Berilgan fe‘llarga mos ot tanlab")
G = (39, "Shu so‘zlarni qatnashtirib, uchta gap tuzing")

practice(
    "Jo‘nalish kelishigi. Qachon -ga, -ka, -qa yozamiz?",
    ("Yo‘nalishni toping", "Kimga?, nimaga?, qayerga? so‘roqlariga javob bo‘lgan ot jo‘nalish kelishigida keladi. Xatni kimga yubordim? Bobomga.", *J),
    ("Oxirgi harfni tekshiring", "Ot k bilan tugasa -ka, q bilan tugasa -qa, boshqa hollarda -ga yozing. Tog‘ so‘zining oxirida g‘ bor, shuning uchun tog‘ga yoziladi.", *I),
    ("Ko‘chatga suv berdik", "«Terak» va «butoq» so‘zlariga jo‘nalish qo‘shimchasini qo‘shing.",
     ["Terak oxiridagi k dan so‘ng -ka yozamiz.", "Butoq oxiridagi q dan so‘ng -qa yozamiz."],
     "terakka, butoqqa", *I),
    [
        ("«Gullarga suv quydim» gapida gullarga qanday so‘roq berasiz?", ["Nimalarga?", "Nimalarni?", "Nimalardan?"], "Suv nimalarga quyildi? Gullarga.", (35, "Chaman-chaman gullarga")),
        ("«Tilak»ni jo‘nalish kelishigida yozing.", "tilakka", "Tilak + ka. Ikkala k ham yoziladi.", I),
        ("«Qarmoq»ni jo‘nalish kelishigida yozing.", "qarmoqqa", "Qarmoq + qa shaklida q takrorlanadi.", I),
        ("Qaysi shakl to‘g‘ri yozilgan?", ["bog‘ga", "boqqa", "bog‘ka"], "Bog‘ so‘zi q bilan tugamaydi. Unga -ga qo‘shiladi.", I),
        ("«Hamshira bemorga yordam berdi» gapida kimga yordam berildi?", "bemorga", "Yordam olgan shaxs jo‘nalish kelishigida.", J),
    ])

practice(
    "Jo‘nalishdagi otni fe’lga bog‘lab gap tuzamiz",
    ("Fe’ldan so‘roq bering", "«Quyosh osmonga ko‘tarildi» gapida ko‘tarildi fe’lidan qayerga? deb so‘raymiz. Osmonga so‘zi ikkinchi darajali bo‘lakdir.", 38, "otlar gapda qaysi bo‘lak vazifasida keladi"),
    ("Topishmoq to‘qing", "Bir buyumni boshqa narsaga o‘xshating. Nimaga o‘xshaydi? Javobingizda jo‘nalishdagi otni ishlating. Do‘stingiz buyumni topsin.", 38, "Topishmoqlarning javobini toping"),
    ("Gapni kengaytirish", "«Bordi» fe’liga joy va vaqt qo‘shing.",
     ["Qayerga bordi? Qishloqqa.", "Qachon bordi? Bugun. Boruvchini ham aytamiz."],
     "Saida bugun qishloqqa bordi.", 39, "bugun buvisinikiga bordi"),
    [
        ("«Hilol o‘roqqa o‘xshaydi» gapida o‘roqqa qaysi so‘zga bog‘langan?", ["o‘xshaydi", "hilol", "o‘roq"], "Nimaga o‘xshaydi? O‘roqqa.", B),
        ("«Aziza qo‘shniga salom berdi» gapida jo‘nalishdagi otning vazifasi nima?", ["Ikkinchi darajali bo‘lak", "Ega", "Kesim"], "Ega Aziza, kesim salom berdi. Qo‘shniga kimga? so‘rog‘iga javob beradi.", B),
        ("«Olmani savat… soldi» gapidagi otni to‘liq yozing.", "savatga", "Nimaga soldi? Savatga.", G),
        ("Qaysi birikmada yo‘nalish bor?", ["saroyga kirdi", "saroydan chiqdi", "saroyni ko‘rdi"], "Kirdi fe’liga qayerga? so‘rog‘i bilan saroyga bog‘lanadi.", B),
        ("«Manzil… yetdi» birikmasida manzil so‘zini qayerga? so‘rog‘iga moslang.", "manzilga", "Qayerga yetdi? Manzilga.", G),
    ])

O = (41, "Kimda? Nimada? Qayerda?")
D = (42, "Osmonda, parranda, sanatoriyada")
M = (43, "Mergan ovda bilinar")
practice(
    "O‘rin-payt kelishigi. So‘z oxiridagi har bir da qo‘shimchami?",
    ("O‘rin va payt", "O‘rin-payt kelishigidagi ot -da oladi. Qayerda? Hovlida. Kimda? Akamda. Nimada? Qutida. Vaqtni ham bildirishi mumkin. Qachon? Bahorda.", *O),
    ("Asosni ajrating", "Parranda so‘zidan da ni olib tashlasak, shu qush nomi qolmaydi. Osmonda so‘zida esa osmon asosiga -da qo‘shilgan.", *D),
    ("Ertakni davom ettiring", "Inoq hayvonlar haqidagi ertakka voqea joyini bildirgan gap qo‘shing.",
     ["Joy sifatida o‘rmonni tanlaymiz.", "Qayerda? O‘rmonda. Hayvonlarning birgalikdagi ishini aytamiz."],
     "O‘rmonda quyon bilan tulki ko‘chat ekishdi.", 40, "Ertakni ijodiy davom ettiring"),
    [
        ("Qaysi so‘zda -da kelishik qo‘shimchasi?", ["sahnada", "parranda", "zararkunanda"], "Sahna + da. Qolgan ikki so‘zda da asos tarkibida.", D),
        ("«Kalit opamda» gapida opamda qanday so‘roqqa javob beradi?", ["Kimda?", "Kimga?", "Kimdan?"], "Kalit kimda? Opamda.", O),
        ("«Ovda bilinar» birikmasida -da ni olib, asosni yozing.", "ov", "Ov so‘ziga -da qo‘shilgan.", M),
        ("«Jalada qolgan bola» birikmasida jalada qaysi so‘zga bog‘langan?", "qolgan", "Nimada qolgan? Jalada.", (43, "Jalada qolgan yomg‘irdan")),
        ("«Qishda hovlida qor ko‘p» gapida paytni bildirgan so‘zni yozing.", "qishda", "Qachon? Qishda. Hovlida esa joyni bildiradi.", O),
    ])

K = (44, "Siz kelajakda qanday kasb egasi")
S = (45, "otlarni o‘zi bog‘langan so‘z bilan birga ko‘chiring")
Q = (46, "qanday kuch va qobiliyat borligini")
practice(
    "O‘rin-payt kelishigida orzu va qobiliyat haqida yozamiz",
    ("Gapdagi bog‘lanish", "Ish qayerda bajarilganini topish uchun fe’ldan savol bering. «Bog‘da ishladik» birikmasida joy bildirgan ot ishladik fe’liga bog‘langan.", *S),
    ("Mening orzum", "Kelajakdagi kasbingizni ayting. Qanday qobiliyatingiz borligini va uni qayerda rivojlantirishingizni yozing. O‘rin-payt shakllarini belgilang.", *K),
    ("Qiziqishdan kasbga", "«Men me’mor bo‘lmoqchiman» fikrini ikki gap bilan davom ettiring.",
     ["Qanday qobiliyatim bor? Chizishga qiziqaman.", "Qayerda mashq qilaman? To‘garakda."],
     "Men uylar chizishni yoqtiraman. To‘garakda maket yasayman.", *Q),
    [
        ("«Maktabimizda shanbalik o‘tdi» gapidan joyni bildirgan so‘zni yozing.", "maktabimizda", "Maktab + imiz + da joyni bildiradi.", (45, "maktabingizda shanbaliklar qilasizmi")),
        ("«Hovlida daraxt ekdik» gapidan bog‘langan juftni toping. Qayerda ekdik?", ["hovlida ekdik", "daraxt ekdik", "hovlida daraxt"], "Joy bildirgan otni kesim bilan birga ajratamiz.", S),
        ("«Bolada iste’dod bor» gapidagi bolada so‘zining so‘rog‘i qaysi?", ["Kimda?", "Nimada?", "Kimni?"], "Bola shaxsni bildiradi.", Q),
        ("«Akmal kutubxonada o‘qiydi» gapidagi joy nomini bosh kelishikda yozing.", "kutubxona", "O‘rin-payt qo‘shimchasi -da ni olib tashlaymiz.", S),
        ("«Men oshpaz bo‘lmoqchiman» fikrini o‘rin-payt shakli bilan davom ettiring.", ["Oshxonada taom tayyorlashni o‘rganaman.", "Bozorga yo‘l oldim.", "Mevani yuvaman."], "Oshxonada so‘zi mashq joyini ko‘rsatadi.", K),
    ])

C = (47, "Kimdan?, Nimadan?, Qayerdan?")
F = (49, "Ularni chiqish kelishigida qo‘llab")
practice(
    "Chiqish kelishigi. Manba va qiyosni topamiz",
    ("Chiqish so‘roqlari", "Otga -dan qo‘shilsa, kimdan?, nimadan? yoki qayerdan? so‘rog‘iga javob bo‘ladi. «Qo‘shnimdan so‘radim» birikmasida kimdan so‘raganim ma’lum.", *C),
    ("Maqolda qiyos", "«Haqiqat oltindan qimmat» maqolida haqiqat oltin bilan qiyoslangan. Nimadan qimmat? Oltindan.", 47, "Haqiqat oltindan qimmat"),
    ("Xatoni tuzatamiz", "«Lug‘atni foydalandim» gapini tuzating.",
     ["Foydalandim so‘zidan nimadan? deb so‘raymiz.", "Lug‘atga -dan qo‘shamiz."],
     "Lug‘atdan foydalandim.", *F),
    [
        ("«Bobomdan ertak eshitdim» gapida bobomdan so‘zining so‘rog‘i qaysi?", ["Kimdan?", "Kimni?", "Kimda?"], "Ertakni aytgan shaxsdan eshitdim.", C),
        ("«Haqiqat oltindan qimmat» maqolida oltindan qaysi so‘zga bog‘langan?", "qimmat", "Nimadan qimmat? Oltindan.", (47, "Haqiqat oltindan qimmat")),
        ("«Dilimdan» so‘zidagi chiqish qo‘shimchasini chiziqchasiz yozing.", "dan", "Dil + im + dan. -im egalikni bildiradi.", (48, "Qaynab chiqqan dilimdan")),
        ("Qaysi birikma to‘g‘ri tuzilgan?", ["manbadan foydalandi", "manbani foydalandi", "manbaga foydalandi"], "Foydalandi fe’li nimadan? so‘rog‘ini talab qiladi.", F),
        ("«Bozor… keldi» birikmasida qayerdan? so‘rog‘iga javob bo‘lgan so‘zni yozing.", "bozordan", "Harakat boshlangan joyga -dan qo‘shiladi.", F),
    ])

T = (50, "Qadimiy shaharlar haqida bilgan")
W = (51, "Matndagi o‘rin-payt va chiqish kelishigi")
H = (51, "maktabdan keldi, teatrdan zavq oldi")
practice(
    "Sayohat va qishki o‘yinlar. Qayerda yoki qayerdan?",
    ("Joylarni farqlang", "Voqea yuz bergan joyga -da, yo‘l boshlangan joyga -dan qo‘shing. Shaharda turdik. Shahardan qaytdik.", *W),
    ("Safar kundaligi", "Bir qadimiy shaharni tanlang. Unda nimalarni ko‘rganingizni va qayerdan qaytganingizni yozing. Chiqish kelishigidagi otni belgilang.", *T),
    ("Qishki o‘yinlar", "Tepalik va chana haqida ikki gap tuzing. Birida joyni, birida harakat boshlangan nuqtani bildiring.",
     ["Qayerda o‘ynadik? Tepalikda.", "Qayerdan tushdik? Tepalikdan."],
     "Tepalikda o‘ynadik. Tepalikdan chanada sirg‘alib tushdik.", *W),
    [
        ("«Xivada sayr qildik» gapida Xivada so‘zi nimani bildiradi?", ["Sayr joyini", "Yo‘lning boshlanishini", "Yo‘lning manzilini"], "Qayerda sayr qildik? Xivada.", T),
        ("«Buxoro… qaytdik» gapida qayerdan? so‘rog‘iga mos otni yozing.", "Buxorodan", "Qaytish boshlangan joyga -dan qo‘shiladi.", T),
        ("«Muzeydan chiqdi» birikmasida otning kelishigi qaysi?", ["Chiqish", "Jo‘nalish", "O‘rin-payt"], "Muzeydan so‘zi qayerdan? so‘rog‘iga javob beradi.", H),
        ("«Bolalar maydonda qorbo‘ron o‘ynashdi» gapida o‘rin-payt shaklidagi otni yozing.", "maydonda", "O‘yin o‘tgan joy maydon.", W),
        ("Qaysi gapda avval chiqish, keyin o‘rin-payt shakli bor?", ["Uydan chiqib, bog‘da o‘ynadik.", "Bog‘da o‘ynab, uydan suv oldik.", "Uydan bog‘ga bordik."], "Uydan so‘zida -dan, bog‘da so‘zida -da bor.", W),
    ])

sys.exit(finish())
