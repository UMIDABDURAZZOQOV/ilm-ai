"""4-sinf, 2-qism. Ot yasash va qo‘shimchalarni taqqoslash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p2", 6, "Ot yasash va qo‘shimchalarni taqqoslash",
      "grade4/g4p2-ch06-ot-yasash-va-taqqoslash.json", first=21)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, source in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], *source))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


Y = (62, "-chi, -zor, -dosh, -kor, -k, -q, -loq")
A = (61, "asos va qo‘shimchalarga ajrating")
N = (64, "ot yasovchi qo‘shimchalar yordamida yangi so‘zlar")
practice(
    "Ot yasovchi qo‘shimchalar. Asosdan yangi nomga",
    ("Yangi ma’no", "Asosga -chi, -dosh, -kor, -zor yoki -loq qo‘shib yangi ot yasash mumkin. Gulchi gul bilan shug‘ullanuvchi kishi, gulzor esa gul ko‘p o‘sadigan joy.", *Y),
    ("Asosni solishtiring", "«Chegarachi» so‘zidan -chi ni ajrating. Chegara joy chegarasini bildiradi, chegarachi esa uni qo‘riqlaydigan shaxsni bildiradi.", 61, "Mijja qoqmas chegarachi"),
    ("Bitta asosdan ikki nom", "«Paxta»dan ekin ekilgan joy va uni yetishtiruvchi shaxs nomini yasang.",
     ["Joy uchun -zor qo‘shaman.", "Yetishtiruvchi uchun -kor qo‘shaman."],
     "Paxtazor, paxtakor. Paxtakor paxtazorda ishlaydi.", *N),
    [
        ("«Chegarachi» so‘zining asosini yozing.", "chegara", "Chegara so‘ziga -chi qo‘shilgan.", A),
        ("Bir sinfda o‘qiydigan o‘rtoqni «sinf»dan yasang.", "sinfdosh", "Birgalik ma’nosini -dosh bildiradi.", (63, "Qaysi so‘zdan -dosh qo‘shimchasi")),
        ("Qaysi so‘z joyni bildiradi?", ["toshloq", "ishchi", "sinfdosh"], "Toshloq tosh ko‘p joyni anglatadi.", Y),
        ("Qaysi so‘zda yangi shaxs nomi yasalgan?", ["paxtakor", "paxtani", "paxtalar"], "-kor yangi ot yasaydi. -ni kelishikni, -lar ko‘plikni bildiradi.", Y),
        ("«Gul»ga -zor qo‘shib, yangi otni yozing.", "gulzor", "Gulzor gul o‘sadigan joydir.", N),
    ])

F = (65, "Berilgan so‘zlarga ot yasovchi qo‘shimchalarni")
T = (66, "Qoidalarni o‘qib to‘g‘ri yoki noto‘g‘ri")
practice(
    "Harakatdan ot yasash. Tilak, so‘roq va bo‘yoq",
    ("Fe’ldan ot", "Tila va ista harakat bildiradi. Ularga -k qo‘shsak, tilak va istak otlari hosil bo‘ladi. Bu so‘zlar nima? so‘rog‘iga javob beradi.", *F),
    ("Yozuvdagi o‘zgarish", "So‘ra, tara, bo‘ya fe’llariga -q qo‘shilganda oxirgi a o ga almashadi. So‘roq, taroq, bo‘yoq so‘zlarini shunday yozing.", *F),
    ("Fikrni sinab ko‘ring", "«Taroq harakat bildiradi» degan fikrni tekshiring.",
     ["Tara deganda bajariladigan ishni tushunaman.", "Taroq deganda esa soch taraydigan buyumni tushunaman."],
     "Fikr noto‘g‘ri. Taroq buyum nomi, ya’ni ot.", *T),
    [
        ("«Ista»ga -k qo‘shib ot yasang.", "istak", "Ista + k so‘zi istak bo‘ladi.", F),
        ("«Tila»dan yasalgan otni yozing.", "tilak", "Tila fe’liga -k qo‘shiladi.", F),
        ("Qaysi so‘z to‘g‘ri yozilgan?", ["bo‘yoq", "bo‘yaq", "bo‘yak"], "Bo‘ya fe’liga -q qo‘shilganda a o ga almashadi.", F),
        ("«So‘roq» so‘zining dastlabki fe’l shaklini toping.", ["so‘ra", "so‘ro", "so‘r"], "So‘ra + q birikishida oxirgi unli o‘zgaradi.", F),
        ("Qaysi fikr to‘g‘ri?", ["Kurak buyumni bildiradi.", "Kurak sifatdir.", "Kurak kim? so‘rog‘iga javob beradi."], "Kurak nima? so‘rog‘iga javob bo‘lgan ot.", T),
    ])

S = (67, "Aralash berilgan so‘zlarning ma‘nodoshlarini toping")
U = (68, "uch ustunga ajratib yozing")
O = (69, "mustaqil hikoya tuzing")
practice(
    "Yasama otlarni guruhlaymiz va oilamiz haqida yozamiz",
    ("Uch guruh", "Yasama otning ma’nosiga qarang. Hisobchi shaxsni, taroq narsani, daraxtzor joyni bildiradi. Qo‘shimchani ajratib, asosini ham ayting.", *U),
    ("Oilamiz haqida hikoya", "Oilangizdagi biror kishining kasbini ayting. Qayerda va qanday asbob bilan ishlashini yozing. Yasama otlarni belgilang. Kasb nomining ma’nodoshini bilsangiz, uni ham qo‘llang.", *O),
    ("Ma’nodosh bilan almashtirish", "«Onam o‘qituvchi. U bolalarga saboq beradi» matnida kasb nomini almashtiring.",
     ["Saboq beradigan kishini muallim ham deymiz.", "Yangi so‘z bilan gapning ma’nosini tekshiramiz."],
     "Onam muallim. U bolalarga saboq beradi.", *S),
    [
        ("«Suvchi»ning darslikda berilgan ma’nodoshi qaysi?", ["mirob", "binokor", "fidokor"], "Ekinlarga suv taqsimlovchi kishini mirob ham deymiz.", (67, "Namuna: suvchi - mirob")),
        ("«Taroq, ishchi, gulzor» qatoridan shaxs otini yozing.", "ishchi", "Ishchi kim? so‘rog‘iga javob beradi.", U),
        ("«Kurak, bodomzor, paxtakor» qatoridan narsa otini yozing.", "kurak", "Kurak yer qazish asbobi.", U),
        ("«Guruhdosh, mevazor, hisobchi» qatoridan joy otini yozing.", "mevazor", "Mevazor mevali daraxtlar ko‘p joy.", U),
        ("«Opam gulchi» fikriga qaysi gap mos tushadi?", ["U gulzorda atirgullarni parvarishlaydi.", "Meva savatda turibdi.", "Poyezd keldi."], "Gulchi qiladigan ish va uning ish joyi aytilgan.", O),
    ])

D = (70, "Hayvonlarning muloqotini mustaqil davom ettiring")
B = (71, "Ot yasovchi hamda kelishik qo‘shimchalarini taqqoslang")
G = (72, "oltita kelishikda yozing")
practice(
    "Ijodkorlik soati. Suhbat va taqqoslash loyihasi",
    ("Vazifasiga qarab taqqoslang", "Gulchi so‘zida -chi yangi shaxs nomini yasadi. Gulchiga so‘zida -ga shu nomni boshqa so‘zga bog‘laydi. Ikkalasi ham qo‘shimcha, vazifasi har xil.", *B),
    ("Ikki qahramon suhbati", "Quyon tulkidan qushlar haqida so‘rasin. Tulki javob berib, o‘zi ham savol bersin. Suhbatda yasama ot va kelishik shaklini ishlating. Keyin ikki xil sport to‘pining bitta umumiy va bitta farqli belgisini ayting.", *D),
    ("So‘zlar jadvali", "«Gul»ni turlang. So‘ng shu asosdan joy nomini yasab, suhbatga qo‘shing.",
     ["Gul, gulning, gulni, gulga, gulda, guldan.", "Gul + zor joy nomi. Gulzor + da joyni harakatga bog‘laydi."],
     "Quyon so‘radi. «Qushlarni qayerda ko‘rding?» Tulki javob berdi. «Gulzorda. Sen-chi?»", *G),
    [
        ("«Kutubxonachiga» so‘zida shaxs otini yasagan qism qaysi?", ["-chi", "-ga", "-da"], "Kutubxona + chi yangi kasb nomini bildiradi.", B),
        ("«Podachidan» so‘zidagi kelishik qo‘shimchasini chiziqchasiz yozing.", "dan", "Podachi kimdan? so‘rog‘iga moslashgan.", B),
        ("«Gap» so‘zini nimaning? so‘rog‘iga moslang.", "gapning", "Qaratqich shakli -ning bilan yoziladi.", G),
        ("«Qushlarni qayerda ko‘rding?» savoliga qaysi javob bevosita mos?", ["Daraxtzorda ko‘rdim.", "Kecha ko‘rdim.", "Ikkita qush ko‘rdim."], "Qayerda? so‘rog‘i joy haqida.", D),
        ("Futbol va basketbol to‘pining umumiy belgisi qaysi?", ["Ikkalasi ham dumaloq.", "Ikkalasi ham faqat oyoqda o‘ynaladi.", "Ikkalasi ham faqat savatga tashlanadi."], "Dumaloq shakl ikkala to‘pga ham xos.", (71, "farq va umumiylikni ko‘rsating")),
    ])

sys.exit(finish())
