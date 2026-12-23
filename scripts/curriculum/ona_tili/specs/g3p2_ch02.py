"""3-sinf, 2-qism: bosh bo‘laklarni mustahkamlash va kuzgi loyiha."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g3-p2", 2, "Gapning bosh bo‘laklari va kuzgi loyiha",
      "grade3/g3p2-ch02-bosh-bolaklar-va-kuzgi-loyiha.json", first=3)

lesson(
    "Gapning bosh bo‘laklari: yetishmagan bo‘lakni topish",
    cards=[
        rule("Ega va kesim", "Ega gap kim yoki nima haqida ekanini bildiradi. Kesim ega haqida nima deyilganini bildiradi.",
             7, "Gapning egasi yoki kesimini toping"),
        card("Gapni to‘ldirish", "Ega tushgan bo‘lsa, kim? yoki nima? deb so‘rang. Kesim yetishmasa, ega nima qilishi yoki qanday ekanini ayting.",
             7, "Ikkinchi darajali bo‘laklarni qo‘shib"),
    ],
    examples=[
        ex("Andaza gap", "«Binolarni quradi» gapiga mos ega qo‘shing.",
           ["Kim quradi? deb so‘raymiz.", "Bu ishni bajaruvchi quruvchi bo‘lishi mumkin."],
           "Quruvchi binolarni quradi.", 7, "Quruvchi baland binolarni quradi"),
    ],
    qs=[
        ch("«… o‘quvchilarni o‘qitadi.» Qaysi ega mos?", ["O‘qituvchi", "Darslikni", "Maktabda"], ["Kim o‘qitadi? O‘qituvchi."], 7, "Gapning egasi yoki kesimini toping"),
        ch("«Shifokor bemorni …» gapiga qaysi kesim mos?", ["davolaydi", "kasalxonada", "tajribali"], ["Nima qiladi? Davolaydi."], 7, "Gapning egasi yoki kesimini toping"),
        ch("«Quruvchi baland binolarni quradi» gapining bosh bo‘laklari qaysi?", ["quruvchi, quradi", "baland, binolarni", "quruvchi, binolarni"], ["Quruvchi ega, quradi kesim."], 7, "Quruvchi baland binolarni quradi"),
        ch("«Quruvchi binolarni quradi» gapiga binolarning belgisini bildirgan so‘zni qo‘shing.", ["baland", "ertaga", "quruvchi"], ["Qanday binolar? Baland binolar."], 7, "Quruvchi baland binolarni quradi"),
        ch("«Kuzda yaproqlar sarg‘aydi» gapida bosh bo‘laklar qaysi?", ["yaproqlar, sarg‘aydi", "kuzda, yaproqlar", "kuzda, sarg‘aydi"], ["Nimalar? Yaproqlar. Nima qildi? Sarg‘aydi."], 8, "Tuzgan hikoyangizdan bosh bo‘laklarni topib"),
    ],
)

lesson(
    "Gapning bosh bo‘laklari: aralash so‘zlardan gap tuzish",
    cards=[
        rule("Gapning asosini tuzish", "Aralash so‘zlardan gap tuzishda avval ega va kesimni toping. Qolgan so‘zlarni ma’nosi bo‘yicha ularga bog‘lang.",
             9, "Aralash berilgan so‘zlarni bir-biriga bog‘lab, gaplar tuzing"),
        card("So‘roq bilan tekshirish", "Ega uchun kim? yoki nima?, kesim uchun nima qildi? kabi savollarni qo‘llang.",
             11, "Ega va kesimni bildiruvchi so‘zlar yoniga so‘rog‘ini qo‘ying"),
    ],
    examples=[
        ex("Kutubxona haqida gap", "«O‘qishdi, bolalar, kitob» so‘zlarini bog‘lang.",
           ["Kimlar? Bolalar. Nima qilishdi? O‘qishdi.", "Nimani o‘qishdi? Kitob."],
           "Bolalar kitob o‘qishdi.", 9, "Bolalar, borib, kutubxonaga, qiziqarli, o‘qishdi, kitoblar"),
    ],
    qs=[
        ch("Qaysi gapda aralash so‘zlar mazmunan bog‘langan?", ["Bolalar kutubxonada kitob o‘qishdi.", "Bolalar kitob kutubxonani o‘qishdi.", "Kitob bolalarni kutubxonada o‘qidi."], ["Bolalar ega, o‘qishdi kesim. Kitob nimani o‘qiganlarini bildiradi."], 9, "Aralash berilgan so‘zlarni bir-biriga bog‘lab"),
        ch("«Ona tovuq sayrga chiqdi.» Ega qaysi?", ["ona tovuq", "sayrga", "chiqdi"], ["Nima sayrga chiqdi? Ona tovuq."], 11, "Ona tovuq (Nima?)"),
        ch("«Bolalar kitob o‘qishdi.» Kesimga qanday savol beriladi?", ["nima qilishdi?", "kimlar?", "nimani?"], ["Nima qilishdi? O‘qishdi."], 11, "Ega va kesimni bildiruvchi so‘zlar yoniga so‘rog‘ini qo‘ying"),
        ch("«Jo‘jalar ona tovuqqa ergashdi» gapining egasi qaysi?", ["jo‘jalar", "ona tovuqqa", "ergashdi"], ["Nimalar ergashdi? Jo‘jalar."], 10, "jo‘jalari esa unga ergashardi"),
        ch("«Ra’no gullarni parvarish qiladi.» Qaysi so‘zlar birgalikda kesim?", ["parvarish qiladi", "Ra’no gullarni", "gullarni parvarish"], ["Nima qiladi? Parvarish qiladi."], 9, "Ra‘no, parvarish, sevadi"),
    ],
)

lesson(
    "She’rdan gap tuzish va bosh bo‘laklarni belgilash",
    cards=[
        rule("Bosh bo‘laklarni belgilash", "Gap tahlilida eganing tagiga bitta, kesimning tagiga ikkita chiziq chiziladi.",
             13, "Oyijonim so‘zining tagiga bir chiziq"),
        card("She’rdan nasriy matnga", "She’r satrlaridagi fikrni odatdagi gap tarzida yozing. Ish-harakatni va uni bajargan shaxsni aniqlang.",
             12, "She‘rni matn ko‘rinishida yozing"),
    ],
    examples=[
        ex("Satrlardan gap", "«Oyijonim har kuni / Xonamni poklaydilar» satrlarini gap qilib yozing va tahlil qiling.",
           ["Satrlardagi fikrni bitta gapda yozamiz.", "Kim? Oyijonim. Nima qiladilar? Poklaydilar."],
           "Oyijonim har kuni xonamni poklaydilar. Ega — oyijonim, kesim — poklaydilar.",
           13, "oyijonim, kesim - poklaydilar"),
    ],
    qs=[
        ch("«Oyijonim xonamni poklaydilar» gapida egani toping.", ["oyijonim", "xonamni", "poklaydilar"], ["Ishni bajarayotgan shaxs — oyijonim."], 13, "Oyijonim so‘zining tagiga bir chiziq"),
        ch("Qaysi so‘zning tagiga ikkita chiziq chiziladi?", ["poklaydilar", "oyijonim", "har kuni"], ["Poklaydilar — kesim."], 13, "poklaydilar so‘zining tagiga ikki chiziq"),
        ch("«Mushugim Mosh sutni ichdi» gapida kesim qaysi?", ["ichdi", "sutni", "Mosh"], ["Nima qildi? Ichdi."], 14, "Sutni mushugim (mosh) ichib ketdi"),
        ch("«Oyijonim xonamni poklaydilar» gapidagi kesimga yaqin ma’noli so‘zni toping.", ["tozalaydilar", "bezaydilar", "ko‘radilar"], ["Poklash — tozalash."], 13, "so‘zi o‘rniga yana qanday so‘zlardan foydalansa bo‘ladi?"),
        ch("She’rni nasriy matn shaklida yozganingizdan keyin nima qilasiz?", ["gaplardagi bosh bo‘laklarni topaman", "barcha kesimlarni o‘chiraman", "gaplarni teskari tartibda yozaman"], ["Mashq matndagi bosh bo‘laklarni aniqlashni so‘raydi."], 12, "Tuzgan matningizdagi bosh bo‘laklarni aniqlang"),
    ],
)

lesson(
    "Gapda kesimning qo‘llanilishi",
    cards=[
        rule("Kesimni savol bilan topish", "Kesim ega haqida xabar beradi. Harakatni bildirgan kesimga nima qildi? yoki nima qiladi? kabi savol beriladi.",
             18, "Kesimlarni topib, ularga so‘roq bering"),
        card("Gapni kengaytirish", "Ega bilan kesimni bog‘lab, keyin qachon, qayerda yoki qanday bo‘lganini bildiruvchi so‘zlarni qo‘shish mumkin.",
             20, "Tuzilgan gaplarni qanday so‘zlar bilan to‘ldirish mumkin?"),
    ],
    examples=[
        ex("Ega bilan kesimni bog‘lash", "«Mevalar» va «pishadi» so‘zlaridan kengaytirilgan gap tuzing.",
           ["Mevalar nima qiladi? Pishadi.", "Qachon pishadi? Yozda."],
           "Yozda mevalar pishadi.", 20, "Yozda mevalar g‘arq pishadi"),
    ],
    qs=[
        ch("«Yozda mevalar g‘arq pishadi» gapining kesimi qaysi?", ["pishadi", "mevalar", "yozda"], ["Mevalar nima qiladi? Pishadi."], 20, "Yozda mevalar g‘arq pishadi"),
        ch("«Ayiq biroz charchadi» gapida kesimni toping.", ["charchadi", "biroz", "ayiq"], ["Ayiq nima qildi? Charchadi."], 18, "U biroz charchadi"),
        ch("«Binolar …» gapiga qaysi kesim mos?", ["qurildi", "pishdi", "charchadi"], ["Binolar quriladi. Bu gap ish bajarilganini bildiradi."], 20, "binolar Та‘til Maktablar Oygul qurildi"),
        ch("Qaysi savol «pishadi» kesimiga mos?", ["nima qiladi?", "qachon?", "qanday meva?"], ["Pishadi harakatni bildiradi."], 20, "Yozda mevalar g‘arq pishadi"),
        ch("«Mevalar pishadi» gapini vaqt bilan kengaytiring.", ["Kuzda mevalar pishadi.", "Shirin mevalar pishadi.", "Mevalar dalada pishadi."], ["Kuzda so‘zi harakat qachon bo‘lishini bildiradi."], 20, "Tuzilgan gaplarni qanday so‘zlar bilan to‘ldirish mumkin?"),
    ],
)

lesson(
    "Ijodkorlik soati: kuzgi mahsulot reklamasini yozish",
    cards=[
        rule("Rejaga ko‘ra yozing", "Avval kuz ne’matini tanlang. Undan qanday mahsulot tayyorlaganingizni yozing. Oxirida mahsulotni tanishtiradigan reklama tuzing.",
             21, "Meva va sabzavotlardan ... mahsulot yaratdim"),
        card("Yozma loyiha", "O‘zingiz xohlagan meva yoki sabzavotni tanlang. Mahsulotingizga nom bering. Reklamaga mahsulot nimadan tayyorlangani va bitta aniq xususiyatini kiriting.",
             21, "Reklama uchun sizga nimalar kerak boladi?"),
    ],
    examples=[
        ex("Namunaviy reklama", "Olmadan tayyorlangan mahsulotni ikki gapda tanishtiring.",
           ["Mahsulotni tanlaymiz: olma qoqi.", "Uning bir xususiyatini aytamiz: yupqa va qarsildoq."],
           "«Kuz qoqisi» — olmadan tayyorlangan yegulik. Yupqa, qarsildoq olma qoqisini tatib ko‘ring!",
           21, "mahsulotingizni namoyish qiling"),
    ],
    qs=[
        ch("Reja bo‘yicha avval nimani tanlaysiz?", ["meva yoki sabzavotni", "reklamadagi oxirgi belgini", "ism va familiyani"], ["Avval qaysi ne’matdan mahsulot tayyorlanishini tanlaymiz."], 21, "Kuzgi meva va sabzavotlardan mahsulot ishlab chiqardingiz"),
        ch("Qaysi gap mahsulot nimadan tayyorlanganini aniq aytadi?", ["Bu pyure qovoqdan tayyorlangan.", "Bu mahsulotimiz.", "Biz kuzni yaxshi ko‘ramiz."], ["Qovoqdan so‘zi mahsulotning nimadan tayyorlanganini bildiradi."], 21, "Meva va sabzavotlardan ... mahsulot yaratdim"),
        ch("Qaysi jumla mahsulotni ta’riflab, tatib ko‘rishga taklif qiladi?", ["Yupqa va qarsildoq olma qoqisini tatib ko‘ring!", "Men daftar yozdim.", "Bugun qaysi kun?"], ["Reklama mahsulotning xususiyatini aytib, murojaat qiladi."], 21, "mahsulotingizni namoyish qiling"),
        ch("Loyiha uchun tuzgan reklamangizni qanday taqdim qilasiz?", ["yozib, mahsulotni tanishtiraman", "faqat mevaning nomini o‘qiyman", "mavzuga aloqasiz gap aytaman"], ["Topshiriq fikrni yozma bayon qilishni so‘raydi."], 21, "Fikringizni yozma bayon qiling"),
        ch("«Sabzavot» so‘zidagi bo‘g‘inlarni toping.", ["sab-za-vot", "sa-bzav-ot", "sabz-avot"], ["Uchta unli uch bo‘g‘in hosil qiladi: sab, za, vot."], 22, "Bo‘g‘in turi (ochiq bo‘g‘in, yopiq bo‘g‘in)"),
    ],
)

sys.exit(finish())
