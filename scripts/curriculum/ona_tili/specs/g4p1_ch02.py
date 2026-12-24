"""4-sinf, 1-qism: matn takrori, unlilar va yonma-yon harflar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p1", 2, "Takrorlash va harflar imlosi",
      "grade4/g4p1-ch02-takrorlash-va-harflar-imlosi.json", first=4)

DAVOM = "Matnni o‘z nutqingizda davom ettirishga harakat qiling"
UNLI = "o‘, o, i, e, u, a"
GURUH = "Berilgan so‘zlarning birinchi harfiga qarab, guruhlarga ajrating"
YONMA_YON = "So‘zlarning yozilishini yodda saqlang. Achchiq, balli, barakalla"

lesson(
    "3-sinfni takrorlash: gap ohangi va matnni davom ettirish",
    cards=[
        rule("Ohang va belgi", "Gap oxiridagi undov belgisi kuchli his, tilak yoki undashni ifodalashi mumkin. Uch nuqta fikr to‘xtaganini yoki davom etishi mumkinligini ko‘rsatadi.", 8, "Matndagi uch nuqta"),
        card("Matnni davom ettiring", "Matnning asosiy fikrini aniqlang. Unga bog‘langan yangi gap yozing va ohangga mos tinish belgisini tanlang.", 8, DAVOM),
    ],
    examples=[
        ex("Tilakning ohangi", "«Yo‘ling ravon bo‘lsin» gapini kuchli tilak ohangida yozing.",
           ["Gap tilak bildiradi.", "Kuchli ohangni yozuvda undov belgisi bilan ko‘rsatamiz."],
           "Yo‘ling ravon bo‘lsin!", 8, "Yo‘ling ravon bo‘lsin"),
    ],
    qs=[
        ch("«Yo‘ling ravon bo‘lsin!» gapi nimani bildiradi?", ["tilakni", "joy haqidagi savolni", "sanashni"], ["Gapda kishi o‘zining yaxshi istagini aytgan."], 8, "Yo‘ling ravon bo‘lsin"),
        ch("Matnda fikr ataylab davom ettirilmay qolsa, qaysi belgi ishlatilishi mumkin?", ["uch nuqta", "vergul", "nuqtali vergul"], ["Uch nuqta fikrning uzilishi yoki davom etishi mumkinligini bildiradi."], 8, "Matndagi uch nuqta"),
        ch("«Ona tilim — jon-u dilim» misrasi nimani ifodalaydi?", ["ona tiliga mehrni", "yo‘lning uzunligini", "kun tartibini"], ["Misrada ona tili aziz ekani aytilgan."], 7, "Ona tilim - jon-u dilim"),
        ch("Ona tili haqidagi matnga qaysi gap mos davom bo‘ladi?", ["Men o‘z fikrimni ona tilimda ravon aytishni o‘rganaman.", "Soyabon yo‘lakda turibdi.", "Poyezd soat uchda jo‘nadi."], ["Birinchi gap ona tili mavzusini davom ettiradi."], 8, DAVOM),
        ch("«Chumolilar chiroqsiz qanday yashar ekan» gapining oxiriga nima qo‘yiladi?", ["so‘roq belgisi", "chiziqcha", "vergul"], ["Qanday? bilan savol berilgan."], 9, "Qanday yashar ekan chiroqsiz"),
    ],
)

lesson(
    "Unli tovush va harflar: yozuv, talaffuz va so‘zlarni guruhlash",
    cards=[
        rule("Oltita unli harf", "O‘zbek yozuvida a, e, i, o, u va o‘ unli harflardir. Talaffuzda unli tovush havo oqimi to‘siqqa uchramay chiqqanda hosil bo‘ladi.", 16, UNLI),
        card("Lug‘atdan tekshirish", "Unlining talaffuzi sizga yozilishidan boshqacha eshitilsa, imloni lug‘atdan tekshiring. So‘zlarni birinchi unli harfiga qarab guruhlang.", 17, GURUH),
    ],
    examples=[
        ex("U va o‘ni ajratish", "«Uzum, o‘yin, ukki» so‘zlarini bosh harfiga qarab ajrating.",
           ["Uzum va ukki u bilan boshlanadi.", "O‘yin o‘ bilan boshlanadi."],
           "u: uzum, ukki; o‘: o‘yin.", 17, "uzum, olcha, Eldor, o‘rim, o‘yin"),
    ],
    qs=[
        ch("Qaysi qatorda faqat unli harflar bor?", ["a, e, i, o, u, o‘", "a, e, i, m, u, o‘", "a, e, i, o, g‘, o‘"], ["O‘zbek yozuvida oltita unli harf bor."], 16, UNLI),
        ch("Qaysi juftlik o harfi bilan boshlanadi?", ["olcha va olam", "o‘rim va o‘yin", "uzum va ulkan"], ["O va o‘ alohida unli harflardir."], 17, "iz, olam, ulkan"),
        txt("«Tinchlik» so‘zidagi unli harflar sonini raqam bilan yozing.", "2", ["So‘zda i unlisi ikki marta kelgan."], 16, "Tinchlik so‘zida nechta tovush bor"),
        ch("«O‘qituvchi» so‘zining to‘g‘ri yozilishini tanlang.", ["o‘qituvchi", "o‘qutuvchi", "o‘qtuvchi"], ["So‘zning ikkinchi bo‘g‘inida i yoziladi."], 16, "o‘qish, o‘qituvchi"),
        ch("So‘zning unli harfi talaffuzda noaniq eshitilsa, yozuvini qayerdan tekshirasiz?", ["imlo lug‘atidan", "faqat ovoz balandligidan", "harflarni sanab"], ["Imlo lug‘ati so‘zning yozilishini ko‘rsatadi."], 14, "Yozganlaringizni lug‘atdan tekshiring"),
    ],
)

lesson(
    "Yonma-yon unli va undosh harflar imlosi",
    cards=[
        rule("Bir xil undoshlar", "Mahalla, jizza va muddat kabi so‘zlarda bir xil undosh harflar yonma-yon yoziladi. Ikkisini ham yozing.", 23, YONMA_YON),
        card("Yonma-yon ikki unli", "Ayrim so‘zlarda ikki unli ketma-ket keladi: soat so‘zida o va a. Bunday so‘zlarni yozganingizdan keyin harflarni tekshiring.", 22, "Josh bilan soatlab suhbatlashib"),
    ],
    examples=[
        ex("Tushgan harflarni qaytarish", "«Maha…a» so‘ziga tushirib qoldirilgan harflarni qo‘ying.",
           ["So‘z mahalla deb yoziladi.", "Ikki l yonma-yon turadi."], "mahalla", 23, "mi..ioner, maha..a, qu..at"),
    ],
    qs=[
        ch("Qaysi so‘zda ikkita m yonma-yon yoziladi?", ["gramm", "yalla", "jizza"], ["Gramm so‘zi ikki m bilan tugaydi."], 23, "metallurgiya, gramm, tabassum"),
        txt("«Mudat» so‘zini darslikdagi imloga mos yozing.", "muddat", ["Muddat ikki d bilan yoziladi."], 23, "muddat, minnatdor, mahalla"),
        ch("«Soat» so‘zida qaysi unlilar yonma-yon?", ["o va a", "a va i", "o‘ va u"], ["Soat so‘zida o dan keyin a yoziladi."], 22, "Josh bilan soatlab suhbatlashib"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?", ["tabassum", "tabasum", "tabasssum"], ["Tabassum so‘zida ikki s bor."], 23, "gramm, tabassum, yalla"),
        ch("Qaysi gapda biri yonma-yon unlili, ikkinchisi yonma-yon undoshli so‘z bor?", ["Soat sakkizda uchrashamiz.", "Dars bugun boshlanadi.", "Men kitob o‘qidim."], ["Soatda o va a, sakkizda ikki k yonma-yon."], 24, "yonma-yon kelgan unli va undosh harflar ishtirok etgan so‘zlar"),
    ],
)

sys.exit(finish())
