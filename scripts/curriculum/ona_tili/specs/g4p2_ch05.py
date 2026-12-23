"""4-sinf, 2-qism. Loyiha va kelishiklarni mustahkamlash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p2", 5, "Loyiha va kelishiklarni mustahkamlash",
      "grade4/g4p2-ch05-loyiha-va-kelishiklar.json", first=18)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, source in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], *source))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


P = (52, "Fikringizni yozma bayon qiling")
A = (53, "ikki ustunga ajratib yozing")
G = (53, "ega, kesim va ikkinchi darajali")
practice(
    "Ijodkorlik soati. Oshxonamiz uchun menyu",
    ("Fikr va sabab", "Tanlovingizni ayting, keyin sababini tushuntiring. «Chunki» so‘zi sababni fikrga bog‘lashga yordam beradi.", *P),
    ("Ikki ustunli loyiha", "Taom va ichimliklarni «Tez-tez tanlayman» va «Kamdan kam tanlayman» ustunlariga ajrating. Maktab oshxonasi uchun bir kunlik menyu tuzing. Tanlovingiz haqida ikki gap yozib, ega va kesimni belgilang.", *A),
    ("So‘zlarni tartiblash", "«Tayyorlaydi, oshpaz, oshxonada, sho‘rva» so‘zlaridan gap tuzing.",
     ["Kim tayyorlaydi? Oshpaz. Nima qiladi? Tayyorlaydi.", "Qayerda? Oshxonada. Nima tayyorlaydi? Sho‘rva."],
     "Oshpaz oshxonada sho‘rva tayyorlaydi.", *G),
    [
        ("Qaysi gapda tanlovga sabab keltirilgan?", ["Men olmani tanladim, chunki uning ta’mi menga yoqadi.", "Men olmani tanladim.", "Olma va nok bor."], "Chunki so‘zidan keyin tanlov sababi aytilgan.", P),
        ("«Oshpazlarimiz ovqat pishirdilar» gapidan egani yozing.", "oshpazlarimiz", "Kimlar pishirdilar? Oshpazlarimiz.", G),
        ("«Bolalar kompot ichishdi» gapining kesimini yozing.", "ichishdi", "Bolalar nima qilishdi? Ichishdi.", G),
        ("«Maktab oshxonasida» birikmasidagi ikkinchi so‘z qanday ajratiladi?", ["oshxona + si + da", "oshxona + dan", "oshxona + ni"], "Oshxona so‘ziga egalik va o‘rin-payt qo‘shimchalari qo‘shilgan.", (53, "Oshxonasida so‘zini tahlil qiling")),
        ("«Men har kuni suv ichaman, ba’zan kompot ichaman». Tez-tez tanlangan ichimlikni yozing.", "suv", "Har kuni degan ifoda birinchi ustunni tanlashga yordam beradi.", A),
    ])

H = (54, "Jaloyir qishlog‘idan Ozodbek mehmon")
B = (55, "Bu taklif aka-ukalarga ma‘qul bo‘ldi")
K = (57, "kelishik qo‘shimchalarini qo‘shing va yozing")
practice(
    "Kelishiklarni mustahkamlash. Kichik ustoz",
    ("Bir otning olti shakli", "Usta, ustaning, ustani, ustaga, ustada, ustadan. Bosh kelishikda maxsus qo‘shimcha yo‘q. Boshqa shakllarni ajratish uchun so‘roq bering.", *K),
    ("Hikoya mazmunini tekshiring", "Ozodbek Jaloyir qishlog‘idan keldi. U Anvar bilan Akbarga shaxmat o‘rgatdi. «Anvar Ozodbekka tennis o‘rgatdi» gapida kim, kimga va nimani o‘rgatgani o‘zgargan. Gapni tuzating.", 55, "berilgan gaplarning xatosini toping"),
    ("Tahlil jadvali", "«Ozodbek qishlog‘idan keldi» gapida joy nomining kelishigini toping.",
     ["Keldi fe’lidan qayerdan? deb so‘rang.", "Qishlog‘i so‘zidan keyin -dan kelgan."],
     "Qishlog‘idan keldi. Ot chiqish kelishigida.", *H),
    [
        ("«Ozodbek Akbarga shaxmat o‘rgatdi» gapida kimga? so‘rog‘iga javobni yozing.", "Akbarga", "O‘rgangan bola Akbar, uning ismiga -ga qo‘shilgan.", B),
        ("«Qishlog‘idan» so‘zining kelishigini toping.", ["Chiqish", "Qaratqich", "Jo‘nalish"], "Qayerdan? Qishlog‘idan.", H),
        ("«Ustaning asbobi» birikmasida birinchi ot qaysi kelishikda?", ["Qaratqich", "Tushum", "Bosh"], "Kimning asbobi? Ustaning.", K),
        ("«Matoni kesdik» gapidagi otni bosh kelishikda yozing.", "mato", "Tushum qo‘shimchasi -ni olib tashlanadi.", K),
        ("«Qorbobo bolalarga sovg‘alar ulashdi» gapida kimlar sovg‘a oldi?", ["Bolalar", "Qorbobo", "Ustalar"], "Kimlarga ulashdi? Bolalarga.", (56, "Bizga har xil sovg‘alar")),
        ("«Shifokor»ni kimda? so‘rog‘iga moslab yozing.", "shifokorda", "Shifokor + da o‘rin-payt shaklidir.", K),
    ])

Z = (58, "Har bir gap bir-biriga bog‘langan")
L = (59, "Ularni o‘zi bog‘langan so‘z bilan birga ko‘chiring")
Y = (60, "Jo‘nalish kelishigidagi otlarning aytilishi")
practice(
    "So‘z zanjiri. Gaplarni mazmunan bog‘laymiz",
    ("So‘z takrorlansa, shakli o‘zgarishi mumkin", "«Men piyolani oldim. Piyolaga choy quydim». Avval nimani? deb so‘raymiz, keyin nimaga? deb so‘raymiz. Har ikki gap bir piyola haqida.", *Z),
    ("Zanjirni uzmang", "Idish, sho‘rva, qoshiq so‘zlari bilan uchta bog‘langan gap tuzing. Har gapda kelishikdagi otni unga bog‘langan so‘z bilan ko‘chiring.", *L),
    ("Ketma-ket ikki ish", "«Onam choy… damladi. Men choy… limon soldim» gaplarini to‘ldiring.",
     ["Nimani damladi? Choyni.", "Nimaga soldi? Choyga."],
     "Onam choyni damladi. Men choyga limon soldim.", *Z),
    [
        ("«Men idishni yuvdim» gapini qaysi gap mazmunan davom ettiradi?", ["Toza idishga meva soldim.", "Tog‘da qor yog‘di.", "Maktabimiz ikki qavatli."], "Yuvilgan idish keyingi gapda ham ishtirok etgan.", Z),
        ("«Sho‘rva… tatib ko‘rdim» gapida nimani? so‘rog‘iga mos so‘zni yozing.", "sho‘rvani", "Aniq taom nomiga tushum qo‘shimchasi qo‘shiladi.", L),
        ("«Oshpaz qozonga suv quydi» gapida qozonga qaysi so‘zga bog‘langan?", "quydi", "Nimaga quydi? Qozonga.", L),
        ("«Qoshiq» so‘ziga jo‘nalish qo‘shimchasini qo‘shing.", ["qoshiqqa", "qoshiqga", "qoshiqka"], "Oxirgi harf q bo‘lgani uchun -qa yoziladi.", Y),
        ("«Archamiz ko‘k… yetdi» gapida to‘g‘ri yozuvni toping.", ["ko‘kka", "ko‘kga", "ko‘kqa"], "Ko‘k so‘ziga -ka qo‘shiladi.", Y),
    ])

sys.exit(finish())
