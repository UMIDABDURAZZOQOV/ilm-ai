"""4-sinf, 4-qism. Chorak takrori, kishilik olmoshlari va do‘stlik."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p4", 2, "Chorak takrori, kishilik olmoshlari va do‘stlik",
      "grade4/g4p4-ch02-takrorlash-olmosh-dostlik.json", first=3)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Uchinchi chorak takrori. Sonlarni o‘qiymiz va yozamiz",
    ("Sanash va tartiblash", "Son narsalarning sanog‘ini yoki tartibini bildiradi. «Ikki sinf»da sinflar miqdori aytilgan. «2-sinf» ikkinchi sinf deb o‘qiladi.", 3, "Qaysi javobda tartib son berilgan"),
    ("Sonli ma’lumotlar", "Bolalar ensiklopediyasidan hayvonlar haqida son qatnashgan ikki ma’lumot tanlang. Sonlarni so‘z bilan yozing. Son qaysi otga bog‘langanini ko‘rsating.", 7, "qo‘shimcha tarzda 2 ta ma‘lumot"),
    ("Raqamdan so‘zga", "«4-sinf o‘quvchilari 12 ta ko‘chat ekdi» gapini raqamsiz yozing.", ["Nechanchi sinf? To‘rtinchi sinf.","Nechta ko‘chat? O‘n ikkita ko‘chat."], "To‘rtinchi sinf o‘quvchilari o‘n ikkita ko‘chat ekdi.", 6, "sonlarni harfiy ifodaga aylantirib yozing"),
    [
        ("Qaysi gapda tartib son bor?", ["Men 2-sinfda o‘qiyman.","Menda ikki daftar bor.","Bizda ikkita qalam bor."], "2-sinfda ikkinchi sinfda deb o‘qiladi.", 3, "Qaysi javobda tartib son berilgan"),
        ("«Biz … sinfda o‘qiymiz» gapiga mos tartib sonni tanlang.", ["to‘rtinchi","to‘rt","to‘rtta"], "Nechanchi sinfda? To‘rtinchi sinfda.", 4, "Biz ... sinfda o‘qiymiz"),
        ("«29 kun»dagi sonni harflar bilan yozing.", "yigirma to‘qqiz", "Yigirma va to‘qqiz alohida yoziladi.", 6, "sonlarni harfiy ifodaga aylantirib yozing"),
        ("«Uchta yong‘oq»dagi son qaysi so‘zga bog‘langan?", "yong‘oq", "Nechta yong‘oq? Uchta.", 6, "sonlarni harfiy ifodaga aylantirib yozing"),
        ("«Sakkizinchi» so‘ziga mos savol qaysi?", ["Nechanchi?","Qancha?","Qanday?"], "Sakkizinchi tartibni bildiradi.", 3, "Qaysi javobda tartib son berilgan"),
    ])

practice(
    "Kim gapiryapti, kim tinglayapti?",
    ("Ism o‘rnidagi so‘zlar", "Men so‘zlovchini, sen tinglovchini, u esa suhbatda tilga olingan kishini ko‘rsatadi. Biz, siz, ular ham kishilik olmoshlaridir. Siz bir kishiga hurmat bilan murojaat qilishda ham ishlatiladi.", 8, "Kishilik olmoshlarini aniqlab, tagiga chizing"),
    ("Tengdoshimga murojaat", "Do‘stingizni bir gapda tanishtiring. Keyingi gapda ismini takrorlamay, uning yaxshi xulqini ayting. So‘ng unga sen yoki siz bilan murojaat qiling.", 9, "Tengdosh so‘zi ishtirokida"),
    ("Maqoldagi murojaat", "«Vataning tinch — sen tinch» maqolidagi kishilik olmoshini toping.", ["Maqol tinglayotgan odamga qaratilgan.","Tinglovchiga ishora qilgan so‘zni topaman."], "Sen tinglovchini bildiradi. Yurt tinchligi har birimizga ta’sir qiladi.", 8, "Vataning tinch - sen tinch"),
    [
        ("«Vataning tinch — sen tinch» maqolidan kishilik olmoshini yozing.", "sen", "Sen bevosita tinglovchiga ishora qiladi.", 8, "Vataning tinch - sen tinch"),
        ("«Tengdoshim Dilnoza kitob o‘qiydi. … menga ham kitob berdi» gapini to‘ldiring.", "u", "Dilnoza ismini u bilan almashtiramiz.", 9, "Tengdosh so‘zi ishtirokida"),
        ("So‘zlovchi o‘zini va do‘stlarini birga nazarda tutsa, qaysi olmoshni ishlatadi?", ["biz","sen","ular"], "Biz so‘zlovchini ham o‘z ichiga oladi.", 10, "Biz bugun bobomiz"),
        ("Bir kishiga hurmat bilan murojaat qilish uchun qaysi olmosh mos?", ["siz","u","ular"], "Siz hurmatni ifodalashi mumkin.", 10, "Siz o‘zbek tilining"),
        ("«Men do‘stimni kutdim» gapida so‘zlovchini bildirgan so‘zni yozing.", "men", "Men so‘zlovchining o‘ziga ishora qiladi.", 8, "Kishilik olmoshlarini aniqlab, tagiga chizing"),
    ])

practice(
    "Kesimdan olmoshni topamiz",
    ("Olmosh va kesim mosligi", "Men bordim, sen bording, u bordi. Biz bordik, siz bordingiz, ular bordilar. Fe’lning oxiriga qarab, gap kim haqida ekanini tekshiring.", 11, "men, sen, u, biz, siz, ular"),
    ("She’rda so‘roq bering", "«Sen borsan, men bor» misrasida kimga murojaat qilinayotganini va kim gapirayotganini toping. Olmoshlarni ajratib, har biri bilan yangi gap yozing.", 11, "Kishilik olmoshlariga so‘roq bering"),
    ("Bo‘sh o‘rinni to‘ldiring", "«… bugun kutubxonaga bordik». Qaysi olmosh mos?", ["Bordik so‘zidagi -k so‘zlovchi boshqalar bilan birga borganini ko‘rsatadi.","Birinchi shaxs ko‘plikdagi olmoshni tanlayman."], "Biz bugun kutubxonaga bordik.", 12, "Nuqtalar o‘rniga kishilik olmoshlaridan"),
    [
        ("«Sen borsan, men bor» misrasida tinglovchi qaysi olmosh bilan ifodalangan?", "sen", "Sen tinglovchini, men so‘zlovchini bildiradi.", 11, "Sen borsan, men bor"),
        ("«… doimo olg‘a intil» gapida nuqta o‘rniga mos olmoshni yozing.", "sen", "Intil deb bir kishiga murojaat qilinyapti.", 12, "Nuqtalar o‘rniga kishilik olmoshlaridan"),
        ("Qaysi gapda olmosh va kesim mos?", ["Biz yozdik.","Men yozding.","Sen yozdim."], "Yozdik birinchi shaxs ko‘plikda.", 11, "men, sen, u, biz, siz, ular"),
        ("«… kitob o‘qidingiz» gapiga mos olmoshni yozing.", "siz", "O‘qidingiz siz olmoshiga mos.", 12, "Nuqtalar o‘rniga kishilik olmoshlaridan"),
        ("Qaysi qatorda faqat kishilik olmoshlari bor?", ["men, biz, ular","men, maktab, u","bola, sen, siz"], "Maktab va bola otlardir.", 11, "men, sen, u, biz, siz, ular"),
    ])

practice(
    "Mening, meni, sening, seni. Bitta n bilan yozamiz",
    ("Olmosh imlosi", "Men va sen olmoshlariga -ning yoki -ni qo‘shilganda yonma-yon ikkita n yozilmaydi. Kimning? Mening, sening. Kimni? Meni, seni.", 13, "mening, meni, sening, seni"),
    ("Ishorani kuzating", "«Akobir suzishga qatnaydi. U musobaqada yutdi». U o‘rniga Akobirni qo‘yib o‘qing. Endi bir necha do‘st haqida ikki gap yozing. Ikkinchi gapda ular olmoshini ishlating.", 14, "U, ular olmoshlari qaysi so‘zlarning o‘rnida"),
    ("Bir olmosh, ikki kelishik", "«… kitobimni … kutib turgan do‘stim oldi» gapidagi ikkala bo‘sh joyga men olmoshining mos shaklini qo‘ying.", ["Kimning kitobi? Mening kitobim.","Kimni kutib turgan? Meni kutib turgan."], "Mening kitobimni meni kutib turgan do‘stim oldi.", 13, "bitta n tushib qoladi"),
    [
        ("«Sen» olmoshini kimning? so‘rog‘iga moslab yozing.", "sening", "Sen va -ning qo‘shilganda bir n tushadi.", 13, "mening, meni, sening, seni"),
        ("Qaysi shakl to‘g‘ri yozilgan?", ["meni","menni","men-ni"], "Men va -ni birikkanda bitta n yoziladi.", 13, "bitta n tushib qoladi"),
        ("«Men … kutdim» gapida sen olmoshini kimni? so‘rog‘iga moslang.", "seni", "Kimni kutdim? Seni.", 13, "mening, meni, sening, seni"),
        ("«Akobir mashq qildi. U g‘olib bo‘ldi» matnida u kimni ko‘rsatgan?", "Akobir", "Avvalgi gapdagi shaxs nomi olmosh bilan almashtirilgan.", 14, "Akobir suzish bo‘yicha"),
        ("«Bolalar qaytdi. … xursand edi» gapida bolalar o‘rniga qanday olmosh mos?", ["ular","u","sen"], "Bir necha bola nazarda tutilgan.", 14, "U, ular olmoshlari qaysi so‘zlarning o‘rnida"),
    ])

practice(
    "Avtobusda. Do‘stga maslahat va to‘rtlik",
    ("Fikrni voqea bilan asoslang", "Avtobusga yoshi katta yo‘lovchilar chiqdi. Bolalar joy bo‘shatdi, Toshpo‘lat esa yuzini oynaga burdi. Maslahat berishda uning qilgan ishini eslang va keyingi safar nima qilishi mumkinligini muloyim ayting.", 16, "Jamoat transportida yurish odobi"),
    ("Do‘stlik haqida to‘rtlik", "Chin do‘stga xos besh xislat yozing. Ulardan birini tanlab, men va sen olmoshlari qatnashgan to‘rt misra she’r tuzing. Misralar oxiridagi ohangdosh so‘zlarni belgilang.", 16, "Do‘stlik haqida to‘rt qator she‘r"),
    ("Toshpo‘latga murojaat", "Toshpo‘latga joy taklif etishni qanday aytasiz?", ["Unga sen deb murojaat qilaman.","Buyruq o‘rniga birga yordam berishni taklif qilaman."], "Toshpo‘lat, sen ham menga qo‘shil. Keling, otaxonlarga joy beraylik.", 15, "Oyna tomon yuzin burib"),
    [
        ("«Toshpo‘lat yuzini burdi. U derazaga qaradi» gaplarida u kimni bildiradi?", "Toshpo‘lat", "U avval tilga olingan bolaning o‘rnida kelgan.", 15, "Oyna tomon yuzin burib"),
        ("Qaysi murojaat yo‘lovchiga hurmatni bildiradi?", ["Marhamat, siz o‘tiring.","Sen nari tur.","Men qarab turaman."], "Siz va marhamat so‘zlari hurmatli taklifda ishlatilgan.", 16, "Jamoat transportida yurish odobi"),
        ("Qaysi so‘z chin do‘stning ijobiy xislatini bildiradi?", ["samimiy","hasadgo‘y","yolg‘onchi"], "Samimiy do‘st ochiqko‘ngil bo‘ladi.", 16, "Chin do‘st qanday bo‘lishi kerak"),
        ("«Men va sen doim birga» misrasida nechta kishilik olmoshi bor?", ["Ikkita","Bitta","Uchta"], "Men va sen kishilik olmoshlari.", 16, "Do‘stlik haqida to‘rt qator she‘r"),
        ("Qaysi juftlik misralar oxirida qofiya bo‘la oladi?", ["yo‘lda, qo‘lda","kitob, quyosh","bolam, do‘st"], "Yo‘lda va qo‘lda so‘zlarining oxiri ohangdosh.", 16, "Do‘stlik haqida to‘rt qator she‘r"),
    ])

sys.exit(finish())
