"""4-sinf, 2-qism. Bilimingizni mustahkamlang."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p2", 7, "Bilimingizni mustahkamlang",
      "grade4/g4p2-ch07-bilimingizni-mustahkamlang.json", first=25)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, source in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], *source))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


I = (73, "Nuqtalar o‘rniga a harfi yoziladigan")
K = (74, "Ko‘plik sonda, qaratqich kelishigida")
T = (75, "so‘z turkumlari boyicha tahlil qiling")
J = (76, "Adashgan kelishiklarni joyiga qo‘ying")
practice(
    "Bilimingizni mustahkamlang. Imlo, so‘z turkumlari va kelishiklar",
    ("So‘roq bilan tekshirish", "Avval so‘zning nimani bildirishini toping. Nima? Handalak. Qanday? Shirin. Nechanchi? Birinchi. Nima qildi? Pishdi. Otning gapdagi shaklini esa kelishik so‘rog‘i bilan tekshiring.", *T),
    ("Jadvaldagi xatoni toping", "Oltita kelishik nomini yozing. Har birining yoniga so‘rog‘i va mos qo‘shimchasini yozing. Masalan, tushum uchun kimni?, nimani?, qayerni? va -ni ni bir qatorga joylang.", *J),
    ("Ko‘plik va kelishik", "«Bolalarning kitoblari» birikmasidagi birinchi so‘zni tahlil qiling.",
     ["Bola asosiga -lar qo‘shilsa, ko‘p bola anglashiladi.", "Kimlarning kitoblari? Bolalarning. -ning qarashlilikni ko‘rsatadi."],
     "Bola + lar + ning. Ko‘plikdagi ot qaratqich kelishigida.", *K),
    [
        ("«…vtomobil» so‘zida tushib qolgan harfni yozing.", "a", "So‘z avtomobil deb yoziladi.", I),
        ("Qaysi ot ko‘plikda va qaratqich kelishigida?", ["otalarning", "otalarni", "otaning"], "Ota + lar + ning shaklida ikkala qo‘shimcha bor.", K),
        ("«Qizil xonqizi uchdi» gapidan sifatni yozing.", "qizil", "Qanday xonqizi? Qizil.", T),
        ("Qaysi son tartibni bildiradi?", ["beshinchi", "besh", "beshta"], "Nechanchi? Beshinchi.", (75, "Narsaning tartibini bildiradigan sonlarni")),
        ("Qaysi qator to‘g‘ri?", ["Chiqish, kimdan?, -dan", "Bosh, kimni?, -ni", "Tushum, kimda?, -da"], "Chiqish so‘rog‘ining oxirida ham -dan bor.", J),
        ("«Gulning …» birikmasini egalik shaklidagi so‘z bilan yakunlang.", ["bargi", "bargni", "bargdan"], "Gulning bargi birikmasida barg egalik qo‘shimchasini oladi.", (76, "Qaratqich kelishigidagi otga mos so‘zlar")),
    ])

M = (77, "Matndan talaffuzi va imlosi farq qiladigan undoshlarni")
V = (78, "Teskari test savolini tuzing")
B = (80, "Ikkita gap bilan ta‘riflang")
R = (83, "Sifatning so‘roqlarini aniqlang")
O = (84, "Kitoblarni yaratish uchun ko‘plab insonlar")
practice(
    "Bilimingizni mustahkamlang. Teskari test va kitob haqida matn",
    ("Javobdan savolga", "Teskari testda oldin javoblar beriladi. Savolni shunday tuzingki, faqat bitta javob to‘g‘ri bo‘lsin. Masalan, -ning, -ni, -dan orasidan -ni ni tanlatish uchun tushum qo‘shimchasini so‘rang.", *V),
    ("Kitobni asrang", "Kitob sizga nima o‘rgatganini va uni qanday asrashingizni yozing. Talaffuzda boshqacha eshitilgan oxirgi undoshni aniqlang. Kitob so‘zida oxirgi tovush p kabi eshitilishi mumkin. Kitobi shakli b yozilishini ko‘rsatadi.", *M),
    ("Ikki gapda taqqoslash", "Choynak va bug‘ bilan yuradigan kemaning umumiy tomonini toping.",
     ["Choynakda suv qaynasa, bug‘ chiqadi.", "Bug‘ kemasining qozonida ham suv qaynaydi."],
     "Ikkalasida ham suv qiziydi. Ikkalasida ham bug‘ hosil bo‘ladi.", *B),
    [
        ("Javoblar «-ning, -ni, -dan». To‘g‘ri javob -dan bo‘lsa, qaysi savol mos?", ["Chiqish qo‘shimchasi qaysi?", "Qaratqich qo‘shimchasi qaysi?", "Tushum qo‘shimchasi qaysi?"], "Kimdan? so‘rog‘idagi -dan chiqishni bildiradi.", V),
        ("«Tabiatni asrash kerak» gapida birinchi so‘zning kelishigini yozing. Faqat nomini kiriting.", "tushum", "Nimani asrash kerak? Tabiatni.", (79, "Tabiatni asrash kerak")),
        ("«Kito…» so‘zining oxiriga qaysi harf yoziladi?", "b", "Kitobi shaklida b aniq eshitiladi.", M),
        ("«Qiziqarli kitob o‘qidim» gapidagi sifatning so‘rog‘i qaysi?", ["Qanday?", "Nima?", "Nima qildim?"], "Qiziqarli kitobning belgisini bildiradi.", R),
        ("«Kitobni avayla» gapidagi fe’lni yozing.", "avayla", "Avayla so‘zi harakatni bildiradi.", (83, "Fe‘lga oid so‘zlarni toping")),
        ("«Kitob yaratishda ko‘p kishi mehnat qiladi» fikridan qaysi xulosa kelib chiqadi?", ["Kitobni avaylab, boshqalarga ham o‘qishga beraylik.", "Kitob varaqlarini yirtib olaylik.", "Kitobga suv to‘kaylik."], "Kitobni asrasak, odamlar mehnati uzoq vaqt foyda beradi.", O),
    ])

sys.exit(finish())
