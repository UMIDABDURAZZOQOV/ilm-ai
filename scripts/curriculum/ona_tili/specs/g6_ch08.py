"""6-sinf, 1-qism. Diagramma, maqola va hisobot."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 8, "Diagramma, maqola va hisobot",
      "grade6/g6-ch08-diagramma-hisobot.json", first=34)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Savdo diagrammasini o‘qish",
    ("Ikki yo‘nalish", "Davlat o‘z mahsulotini boshqa davlatga sotsa, bu eksport. Chet eldan sotib olish import deyiladi. Qaysi davlat haqida gap ketayotganini belgilang.", 100, "boshqa davlatga sotsa"),
    ("Ustunlarni qiyoslang", "Darslikning 2021-yil diagrammasida ko‘k eksportni, to‘q sariq importni ko‘rsatadi. Mashina va uskunalar qatorida to‘q sariq, xizmatlarda ko‘k ustun baland. Ikki xulosa yozing.", 97, "tashqi savdo aylanmasi"),
    ("Maqola rejasi", "Meva savdosi haqida qanday yozasiz?", ["Mahsulot va unga ehtiyojni ayting.","Qayerga sotilishini tushuntiring."], "Kirishda meva turi, asosiy qismda yetishtirish va eksport, yakunda xulosa beriladi.", 98, "Mahsulot turlarining nomi"),
    [
        ("Yurtimizda yetishtirilgan meva chetga sotilsa, bu nima?", "eksport", "Mahsulot mamlakatdan chiqadi.", 100, "boshqa davlatga sotsa"),
        ("Chet eldan uskuna sotib olish nima?", "import", "Mahsulot mamlakatga kiradi.", 100, "boshqa davlatga sotsa"),
        ("Mashina va uskunalarda qaysi ko‘rsatkich baland?", ["Import","Eksport","Ikkisi teng"], "To‘q sariq ustun balandroq.", 97, "tashqi savdo aylanmasi"),
        ("Xizmatlarda balandroq ustun rangi qaysi?", ["Ko‘k","To‘q sariq","Kulrang"], "Xizmat eksporti ustuni balandroq.", 97, "tashqi savdo aylanmasi"),
        ("Maqolada mahsulotning ahamiyatini nima ochadi?", ["Uning kimga nima uchun kerakligi","Faqat harflar soni","Sarlavha rangi"], "Ehtiyoj mahsulot vazifasini ko‘rsatadi.", 98, "Mahsulot turlarining nomi"),
    ])

practice(
    "Kelishiklar va uch daqiqalik hisobot",
    ("So‘zlarni bog‘lash", "“Mahsulotni sotdi”da -ni tushum, “bozorga chiqdi”da -ga jo‘nalish kelishigi. “Eksportbop”da esa -bop yangi sifat yasaydi.", 102, "Kelishik qo‘shimchalarini"),
    ("2035-yilni tasavvur qiling", "Uch daqiqalik taqdimot uchun kirish, muammo tahlili va xulosa yozing. Darslik diagrammasidagi eski ma’lumot bilan kelajak taxminini ajrating. Sinfdoshingiz nutqining ravonligiga baho bering.", 103, "qanday bo‘lishini tasavvur"),
    ("Atamani qo‘llang", "Eksport uchun mos mahsulotni qanday ataysiz?", ["Eksport asosiga -bop qo‘shing.","Hosil bo‘lgan sifatni otga bog‘lang."], "Eksportbop mahsulot.", 101, "sifatlar hosil qiling"),
    [
        ("Eksport + bop shaklini yozing.", "eksportbop", "Asos va qo‘shimcha qo‘shib yoziladi.", 101, "sifatlar hosil qiling"),
        ("“Mahsulotni” qaysi kelishikda?", ["Tushum","Chiqish","Qaratqich"], "-ni tushum shaklidir.", 102, "Kelishik qo‘shimchalarini"),
        ("“Bozorga” qaysi so‘roqqa javob beradi?", ["Qayerga?","Qayerdan?","Qachon?"], "Yo‘nalish bildirilgan.", 102, "Kelishik qo‘shimchalarini"),
        ("Qaysi gap taxminni bildiradi?", ["Eksport ortishi mumkin.","Jadvalda ikki rang bor.","Matnni o‘qidim."], "Mumkin so‘zi ehtimolni bildiradi.", 103, "qanday bo‘lishini tasavvur"),
        ("Hisobotga necha daqiqa ajratilgan? Raqam yozing.", "3", "Taqdimot uch daqiqaga mo‘ljallangan.", 104, "sizga 3 daqiqa"),
    ])

practice(
    "“Soliqlar” matni va gaplar bog‘lanishi",
    ("Matnning bog‘lanishi", "Bir ot takrorlansa, keyingi gapda uni olmosh bilan almashtirish mumkin. “Shuningdek” fikrni davom ettiradi, “demak” xulosani boshlaydi.", 106, "takrorning oldini olish"),
    ("Ta’rif va izoh", "Darslikda soliqlar davlat byudjetiga yo‘naltiriladigan majburiy pul to‘lovlari sifatida ta’riflangan. Ta’rifdan asosiy so‘zlarni ajrating va mazmunini o‘z so‘zingiz bilan yozing.", 107, "majburiy pul to‘lovlari"),
    ("Bosh bo‘laklar", "“Soliqlar majburiy tarzda undirib olinadi”ni tahlil qiling.", ["Nimalar degan savolga javobni toping.","Nima qilinadi degan savolga javobni ajrating."], "Ega soliqlar, kesim undirib olinadi.", 109, "Soliqlar majburiy tarzda"),
    [
        ("“Soliqlar” takrorini qaysi olmosh almashtiradi?", ["ular","u","men"], "Ko‘plikdagi otga ular mos.", 106, "takrorning oldini olish"),
        ("Xulosani boshlovchi so‘zni tanlang.", ["Demak","Shuningdek","Yana"], "Demak natijani bildiradi.", 106, "takrorning oldini olish"),
        ("“Soliqlar undirib olinadi”da egani yozing.", "soliqlar", "Nimalar undirib olinadi deb so‘raymiz.", 109, "Soliqlar majburiy tarzda"),
        ("“Baland”ning qiyosiy shaklini yozing.", "balandroq", "-roq darajani qiyoslaydi.", 110, "baland — balandroq"),
        ("“Majburiy pul to‘lovlari”da belgini bildirgan so‘z qaysi?", "majburiy", "Qanday to‘lovlar deb so‘raladi.", 107, "majburiy pul to‘lovlari"),
    ])

practice(
    "Xabarnoma, suhbat va eslatma",
    ("Xabarnomani o‘qish", "Kimga yuborilgani, to‘lov turi, miqdori va muddati turli ma’lumotlardir. “Qancha?” miqdorni, “qachongacha?” muddatni so‘raydi.", 111, "To‘lov xabarnomasida"),
    ("Ikki uslub", "Darslik namunasidagi hujjatni og‘zaki taniting. Keyin muddatni eslatuvchi ikki gap yozing. Suhbatdagi “qizalog‘im” kabi murojaatni betaraf shaklga almashtiring.", 114, "eslatma mazmunida"),
    ("Qo‘shimcha ma’nosi", "“Kitobcha” va “bobojon”dagi qo‘shimchalarni ajrating.", ["-cha hajmni kichraytiradi.","-jon mehrni ifodalaydi."], "Kitobcha kichraytirish, bobojon erkalash ma’nosida.", 113, "Kitobcha — kichraytirish"),
    [
        ("“Qancha?” qaysi ma’lumotni so‘raydi?", ["Miqdor","Muddat","Qabul qiluvchi"], "Son bilan ifodalangan qiymat so‘raladi.", 111, "To‘lov xabarnomasida"),
        ("“Chegarada nega boj to‘lashadi?”da nega qanday ma’no bildiradi?", ["Sabab","Vaqt","O‘rin"], "Savol sababni aniqlaydi.", 112, "Chegarada nega boj"),
        ("“Bobojon”da -jon nimani bildiradi?", ["Erkalashni","Ko‘plikni","Taxminni"], "So‘zlovchi mehr bilan murojaat qilmoqda.", 113, "Kitobcha — kichraytirish"),
        ("Kitobga -cha qo‘shib yozing.", "kitobcha", "Kichraytirish qo‘shimchasi asosga qo‘shiladi.", 113, "Kitobcha — kichraytirish"),
        ("Eslatmaga mos jumla qaysi?", ["Iltimos, ko‘rsatilgan muddatni unutmang.","Kecha yomg‘ir yog‘di.","Bir bor ekan, bir yo‘q ekan."], "Gap o‘quvchiga vazifani eslatadi.", 114, "eslatma mazmunida"),
    ])

practice(
    "Tejamkorlik maqollari va sifat tuzilishi",
    ("Asoslarni toping", "Tejamkor so‘zida tejam asosiga -kor qo‘shilgan. Shirinso‘z esa shirin va so‘z asoslaridan tuzilgan qo‘shma sifatdir.", 115, "sodda va qo‘shma"),
    ("Jadvalni sharhlang", "To‘qima oila misolida daromad, xarajat va qoldiq uchun uch ustun chizing. Jadvaldagi bir holatni tejamkorlik maqoli bilan izohlang.", 115, "Ikkinchi ustun"),
    ("Maqolni tahlil qiling", "“Puxtaning ishi besh”da puxtaning qaysi so‘roqqa javob?", ["Ish kimga qarashli ekanini aniqlang.","-ning shaklini belgilang."], "Kimning? Puxtaning. Bu qaratqich kelishigi.", 115, "Puxtaning ishi besh"),
    [
        ("“Puxtaning” so‘zidagi kelishikni toping.", ["Qaratqich","Tushum","Chiqish"], "-ning qaratqichni ko‘rsatadi.", 115, "Puxtaning ishi besh"),
        ("Ikki asosdan tuzilgan sifatni toping.", ["shirinso‘z","halol","tejamkor"], "Shirin va so‘z birikkan.", 115, "sodda va qo‘shma"),
        ("“Tejamkor”dagi qo‘shimcha qaysi?", ["-kor","-li","-chan"], "Tejam asosiga -kor qo‘shilgan.", 115, "sodda va qo‘shma"),
        ("Ikkinchi ustun nimaga atalgan?", ["Xarajatga","Daromadga","Sarlavhaga"], "U yerga sarflar turi yoziladi.", 115, "Ikkinchi ustun"),
        ("Puxta ishga qarama-qarshi holat qaysi?", ["Shoshma-shosharlik","Rejalash","E’tibor"], "Maqolda puxta va shoshma kishilar qiyoslangan.", 115, "Puxtaning ishi besh"),
    ])

sys.exit(finish())
