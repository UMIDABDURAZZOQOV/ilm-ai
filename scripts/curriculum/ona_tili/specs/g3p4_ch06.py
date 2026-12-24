"""3-sinf, 4-qism: bo‘lishsizlik, fe’l yasalishi va loyiha."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g3-p4", 6, "Fe’l shakllari, yasalishi va ijodiy dialog",
      "grade3/g3p4-ch06-fel-shakllari-va-loyiha.json", first=21)

INKOR = "Kelmadi, bormadi, aytmadi kabi fe‘llar esa harakatning bajarilmaganini bildiradi"
USTUN = "ikki ustun shaklida alohida ko‘chiring"
ASOS = "Asos va so‘z yasovchi qo‘shimchalarni namunadagidek belgilang"
LA = "muz+la=muzla fikr+la=fikrla tayyor+la=tayyorla"
STOL = "U insonlar uchun qanday qulayliklar keltirishini xohlaysiz"
DIALOG = "Tuzgan dialogingizni daftaringizga ko‘chiring"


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
    "Matndagi bo‘lishli va bo‘lishsiz fe’llarni ikki guruhga ajratish",
    ("Bajarilgan yoki bajarilmagan ish", "Fe’l ish bajarilganini yoki bajarilmaganini bildirishi mumkin. Keldi — bo‘lishli, kelmadi — bo‘lishsiz.", 55, INKOR),
    ("Ikki ustun", "Harakat bajarilganini aytgan fe’lni birinchi ustunga, bajarilmaganini aytgan fe’lni ikkinchi ustunga yozing.", 58, USTUN),
    ("Bir voqeada ikki shakl", "«Bahodir qushchaga yem berdi. Qushcha qutidan chiqmadi.» gaplaridagi fe’llarni ikki guruhga ajrating.",
     ["Yem berdi — ish bajarilgan.", "Chiqmadi — ish bajarilmagan."], "bo‘lishli: berdi; bo‘lishsiz: chiqmadi",
     61, "Bahodir pashsha tutib berdi"),
    [
        ("«Kelmadi» qaysi shaklda?", ["bo‘lishsiz", "bo‘lishli", "sanoq son"], "Kelish harakati bajarilmagan.", 55, INKOR),
        ("Qaysi fe’lni bajarilgan ishlar ustuniga yozamiz?", ["yuvdi", "baholamadi", "bormadi"], "Yuvdi bajarilgan ishni bildiradi.", 56, "BAHOLAMADI QUVLADI YUVDI"),
        ("«Suvdan aslo chiqmaydi» gapidagi bo‘lishsiz fe’lni yozing.", "chiqmaydi", "Chiqish amalga oshmasligi aytilgan.", 57, "Suvdan aslo chiqmaydi"),
        ("«Ayt» fe’lining «qilma» ma’nosidagi shakli qaysi?", ["aytma", "aytdi", "aytgan"], "Ayt + -ma harakatni bajarmaslikni buyuradi.", 59, "ishla+ma=ishlama bor+ma=borma"),
        ("«Qushcha qutidan chiqdi» gapini bo‘lishsiz shaklga aylantiring.", ["Qushcha qutidan chiqmadi.", "Qushcha qutidan chiqdi.", "Qushcha qutidan chiqarildi."], "Chiqmadi ishlatilganda chiqish sodir bo‘lmagan.", 61, "qutichadan chiqib, uyni aylanadigan"),
    ],
)

practice(
    "Fe’l yasovchi qo‘shimchalar: asosdan harakat so‘zi yasash",
    ("Yangi fe’l", "-la qo‘shimchasi asosdan fe’l yasay oladi. Gul + -la — gulla. Fe’l ish yoki harakatni anglatadi.", 63, "soz, sozlaydi; gul, gulladi"),
    ("Tovushdan yasalgan fe’l", "Shivir kabi tovushni bildirgan asosdan shivirla yasaladi. Taq asosiga -illa qo‘shilib taqilla fe’li yasaladi.", 64, "taq(tuq), shivir(shivir)"),
    ("Asos va yasovchini ajratish", "«Tozala» so‘zining asosi va yasovchisini toping.",
     ["Toza — belgini bildiruvchi so‘z.", "-la qo‘shilgach toza qilish ma’nosidagi fe’l hosil bo‘ladi."],
     "toza + -la", 64, "Namuna: tozala, ta‘rifla"),
    [
        ("«Gulla» so‘zining asosi qaysi?", ["gul", "gull", "-la"], "Gul + -la — gulla.", 63, ASOS),
        ("«Arra» asosidan qanday fe’l yasaladi?", "arrala", "Arra + -la — arrala.", 63, "arra, arrala; soz, sozlaydi"),
        ("Qaysi qo‘shimcha «taqilla» fe’lini yasagan?", ["-illa", "-chi", "-ga"], "Taq + -illa — taqilla.", 64, "taq(tuq), shivir(shivir)"),
        ("«Sozlaydi»da qaysi qism yangi fe’l yasagan?", ["-la", "-ydi", "-da"], "Avval soz + -la — sozla yasalgan.", 63, "arra, arrala; soz, sozlaydi"),
        ("Qaysi qatorda yasama fe’l bor?", ["tozala", "toza", "tozalik"], "Tozala nima qil? so‘rog‘iga javob.", 64, "Namuna: tozala, ta‘rifla"),
    ],
)

practice(
    "Fe’l yasovchilarni ot, sifat va bog‘lovchi qo‘shimchalardan farqlash",
    ("Ma’no o‘zgarishini ko‘ring", "Muz so‘ziga -la qo‘shilsa, muzla fe’li yasaladi. Muzga shaklidagi -ga esa muz otini gapda boshqa so‘zga bog‘laydi.", 65, LA),
    ("Qo‘shimchani guruhlang", "Hosil bo‘lgan so‘zga savol bering. -chi ot, -li sifat, -la fe’l yasashi mumkin. -da va -dan kabi qo‘shimchalar so‘zlarni bog‘laydi.", 66, "3. Fe‘l yasovchi"),
    ("Bir asos, ikki qo‘shimcha", "«Fikrla» va «fikrdan»da qaysi qo‘shimcha fe’l yasaydi?",
     ["Fikr + -la harakat ma’nosini beradi.", "-dan yangi fe’l yasamaydi."],
     "fikrla — yasama fe’l", 65, LA),
    [
        ("Qaysi juftlikda -la fe’l yasagan?", ["muz — muzla", "ish — ishchi", "gul — gulli"], "Muzla fe’l, ishchi ot, gulli sifat.", 65, LA),
        ("«Tayyor» asosidan yasalgan fe’lni yozing.", "tayyorla", "Tayyor + -la — tayyorla.", 65, LA),
        ("Qaysi qator fe’l yasovchilarini ko‘rsatadi?", ["-la, -illa", "-dor, -li", "-chi, -kor"], "-la va -illa fe’l hosil qila oladi.", 66, "9 - la 10 - zor 11 - ilia"),
        ("«Qadrla» so‘zida nima qil? so‘rog‘iga javob beradigan yangi ma’no nimani bildiradi?", ["qadriga yetishni", "harakat yo‘nalishini", "narsa sanog‘ini"], "Qadrla fe’li hurmat va e’tibor bilan munosabatda bo‘lishni bildiradi.", 65, "qadr+la=qadrla"),
        ("«Bog‘la» va «bog‘da»dan qaysi biri fe’l?", ["bog‘la", "bog‘da", "ikkalasi"], "Bog‘la — harakat; bog‘da joyni bildiruvchi shakl.", 65, "Bog‘+la=bog‘la"),
    ],
)

practice(
    "Ijodkorlik soati: qulay buyum g‘oyasi va juftlikdagi suhbat",
    ("Taklifni asoslash", "Bir buyumni qanday o‘zgartirishni va bu o‘zgarish kimga qanday qulaylik berishini ayting.", 67, STOL),
    ("Dialog tuzish", "Sherigingiz bilan ikki savol va ikki javobdan iborat suhbat yozing. Savol bilan javobning ma’nosi bir-biriga mos kelsin.", 68, DIALOG),
    ("G‘oyani suhbatda aytish", "Buklanadigan stol g‘oyasini sherigingizga tushuntiring.",
     ["Birinchi qahramon qulaylik haqida savol beradi.", "Ikkinchi qahramon aniq o‘zgarish va foydani aytadi."],
     "— Yangi stolning qulayligi nimada? — U buklanadi, shuning uchun ishlatilmaganda kam joy egallaydi.",
     67, STOL),
    [
        ("Qaysi gap g‘oyaning foydasini aniq aytadi?", ["Buklanadigan stol yig‘ilganda kam joy egallaydi.", "Stol mavjud.", "Menda bir fikr bor."], "Birinchi gap qulaylik nimada ekanini tushuntiradi.", 67, STOL),
        ("«Stol buklanadi» gapidagi fe’l qaysi?", ["buklanadi", "stol", "ikkalasi"], "Buklanadi stol bilan nima qilish mumkinligini bildiradi.", 67, "sizga innovatsion ovqatlanish stoli"),
        ("«Do‘kondan nima olding?» savoliga qaysi javob mos?", ["Non oldim.", "Soat yettida.", "Ha, qalam ko‘k."], "Nima? so‘rog‘iga buyum yoki mahsulot nomi bilan javob beriladi.", 68, "oziq-ovqatlar do‘koniga borganmisan"),
        ("Qaysi gap bajarilmagan harakatni bildiradi?", ["Men kitobni o‘qimadim.", "Men kitobni o‘qidim.", "Men kitob sotib oldim."], "-ma qo‘shimchasi ish bajarilmaganini bildiradi.", 68, "Kinoga bordim”, “Kitob o‘qidim"),
        ("Dialog yozgach, nimani tekshirish kerak?", ["Har bir javob undan oldingi savolga mos tushishini.", "Savollar ham, javoblar ham bir xil bo‘lishini.", "Hamma gap bitta so‘zdan iborat bo‘lishini."], "Suhbatdoshlar bir-birining fikriga javob qaytaradi.", 68, DIALOG),
    ],
)

sys.exit(finish())
