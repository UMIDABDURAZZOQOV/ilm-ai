"""9-sinf, 1-qism. Bog‘lovchisiz gap va ko‘chirma."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 12, "Bog‘lovchisiz gap va ko‘chirma",
      "grade9/g9-ch12-ohang-kochirma.json", first=28)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Uch xil bog‘lanishni ajratish",
    ("Ohang va munosabat", "Bog‘lovchisiz qo‘shma gapda qismlar mazmun va ohang orqali birikadi. Ketma-ket voqealarda vergul, ikkinchi qism birinchining sababini ochganda ikki nuqta qo‘yilishi mumkin.", 73, "Bog‘lovchisiz qo‘shma gaplarga to‘rtta"),
    ("Belgini himoya qiling", "Ketma-ketlik va sababga ikkitadan misol yozing. Sabab bildirgan gaplarga chunki qo‘yib, tanlagan belgingizni tekshiring.", 73, "tinish belgilarining qo‘yilishini"),
    ("Sababni sinash", "«Sayr bekor bo‘ldi ... yomg‘ir yog‘di»da ikkinchi qism sabab. Belgini qo‘ying.", ["Nega bekor bo‘lganini so‘rang.","Chunki bilan sinang."], "Sayr bekor bo‘ldi: yomg‘ir yog‘di.", 72, "Qo‘shma gaplarni topib"),
    [
        ("Bog‘lovchisiz gapni tanlang.", ["Tun ketdi, kun chiqdi","Tun ketdi va kun chiqdi","Tun ketsa, kun chiqadi"], "Qismlar faqat ohang bilan bog‘langan.", 73, "Bog‘lovchisiz qo‘shma gaplarga to‘rtta"),
        ("«Yo‘l berk: ko‘prik buzilgan»da ikkinchi qism nima beradi?", ["sabab","maqsad","sanoq"], "Berk bo‘lish sababi ochilgan.", 73, "tinish belgilarining qo‘yilishini"),
        ("«Qor yog‘di va dala oqardi» qanday gap?", ["bog‘langan","ergashgan","bog‘lovchisiz"], "Va teng bog‘lovchi.", 73, "Bog‘lovchisiz qo‘shma gaplarga to‘rtta"),
        ("«U gapirsa, men tinglayman»da nima bor?", ["shart mayli","ayiruv","inkor"], "Gapirsa -sa bilan shakllangan.", 72, "Qo‘shma gaplarni topib"),
        ("Sababni tekshirish uchun qaysi bog‘lovchi mos?", ["chunki","yoki","va"], "Chunki sababni aniq bildiradi.", 73, "tinish belgilarining qo‘yilishini"),
    ])

practice(
    "Maqolni bog‘lovchi bilan qayta aytish",
    ("Ma’noni saqlash", "Avval qismlardagi munosabatni aniqlang. Qiyosda esa, qarshilantirishda lekin, shart munosabatida -sa mos kelishi mumkin. Natijani asl fikr bilan qiyoslang.", 74, "Gaplarni bog‘langan va ergashgan"),
    ("Maqolni tahrirlang", "Yaxshi va yomon so‘z haqidagi maqolni avval esa yordamida qiyoslang. So‘ng yaxshi gapirishni shart qilib yangi gap yarating.", 74, "Yomon til boshga balo"),
    ("Tushgan kesim", "«Donning achchig‘i yaxshi, so‘zning — shirini»ni to‘ldiring.", ["Ikkinchi qismda tushgan kesimni tiklang.","Qiyos vositasini kiriting."], "Donning achchig‘i yaxshi, so‘zning esa shirini yaxshi.", 74, "Donning achchig‘i yaxshi"),
    [
        ("Tushgan kesimni yozing.", "yaxshi", "Ikkinchi qismga ham shu hukm tegishli.", 74, "Donning achchig‘i yaxshi"),
        ("Qiyos uchun qaysi vosita mos?", ["esa","chunki","deb"], "Esa ikki belgini qiyoslaydi.", 74, "Donning achchig‘i yaxshi"),
        ("Yaxshi tilga qarshi qo‘yilgan sifatni yozing.", "yomon", "Antonimlar zidlikni ochadi.", 74, "Yomon til boshga balo"),
        ("«Yaxshi so‘zlasang, hurmat topasan»da birinchi qism nima?", ["shart","sabab","izoh"], "Hurmat topish sharti berilgan.", 74, "Gaplarni bog‘langan va ergashgan"),
        ("O‘zgartirishni tekshirish mezoni qaysi?", ["mazmuniy aloqa","harflar soni","qator uzunligi"], "Bog‘lovchi munosabatni saqlashi kerak.", 74, "Gaplarni bog‘langan va ergashgan"),
    ])

practice(
    "Oripov she’ridan bog‘lovchisiz bayonga",
    ("She’r va nasr", "She’riy misralardagi qismlarni avval oddiy tartibda o‘qing. Ular orasiga mazmunga mos bog‘lovchi qo‘shing. Ohang o‘zgarsa ham fikrni saqlang.", 76, "Vatan bag‘rin go‘zal bo‘ston"),
    ("Lug‘atli mashq", "Muruvvatga mehr-shafqat, ma’rifatga bilim va ong izohini qo‘ying. Shu so‘zlar bilan yurtga foyda keltirish haqida ikki asosli gap yozing.", 75, "Muruvvat-u ma‘rifatdir"),
    ("Sababni ixchamlash", "«Suhbatga to‘ymayman, chunki so‘zlaringiz samimiy»ni bog‘lovchisiz ayting.", ["Sababni ikkinchi qismda saqlang.","Chunki o‘rnida ikki nuqta ishlating."], "Suhbatga to‘ymayman: so‘zlaringiz samimiy.", 76, "Suhbatingizga sira to‘ymayman"),
    [
        ("Muruvvatga mos izoh qaysi?", ["mehr-shafqat","befarqlik","shoshilish"], "Muruvvat yaxshilik qilishga moyillikdir.", 75, "Muruvvat-u ma‘rifatdir"),
        ("Bo‘ston qanday joy?", ["obod bog‘","quruq dasht","tog‘ cho‘qqisi"], "Yurt obodligi tasvirlanadi.", 76, "Vatan bag‘rin go‘zal bo‘ston"),
        ("Misolda olib tashlangan bog‘lovchini yozing.", "chunki", "U sababni bildiradi.", 76, "Suhbatingizga sira to‘ymayman"),
        ("Sababni ajratgan belgi qaysi?", ["ikki nuqta","so‘roq","qavs"], "Keyingi qism sababni ochadi.", 76, "Suhbatingizga sira to‘ymayman"),
        ("«Zamon keldi, biz yurtni obod qilaylik»da ikkinchi qism qanday maqsadda?", ["undash","xabarni inkor qilish","so‘rash"], "Qilaylik birgalikdagi ishga chorlaydi.", 76, "Vatan bag‘rin go‘zal bo‘ston"),
    ])

practice(
    "Guliston suhbatida muallif va qahramon",
    ("Ko‘chirma savol", "Muallif gapi so‘zlovchini ko‘rsatadi. U avval kelsa, undan keyin ikki nuqta qo‘yiladi. Ko‘chirma savolning so‘roq belgisi yopuvchi qo‘shtirnoqdan oldin yoziladi.", 87, "Muallif gapi va ko‘chirma gaplarni"),
    ("Dialogdan bayonga", "Do‘stning savoli va yozuvchining kitob haqidagi javobini ajrating. Ularni ikki ko‘chirma gap shaklida yozing. Keyin do‘st nima so‘raganini o‘z so‘zingiz bilan ayting.", 87, "Guliston» nomli kitob"),
    ("Savol chegarasi", "«Do‘stim so‘radi» va «Qanday tadbir ko‘riladi?»ni birlashtiring.", ["Muallif gapini oldin yozing.","Savolni qo‘shtirnoqqa oling."], "Do‘stim so‘radi: «Qanday tadbir ko‘riladi?»", 87, "Xo‘sh, u holda qanday tadbir"),
    [
        ("Kim gapirganini qaysi qism bildiradi?", ["muallif gapi","epigraf","sarlavha"], "Nutq egasi shu qismda.", 87, "Muallif gapi va ko‘chirma gaplarni"),
        ("Savol oxiridagi belgi qayerda?", ["yopuvchi qo‘shtirnoqdan oldin","qo‘shtirnoqdan keyin","gap boshida"], "Belgi savolning o‘ziga tegishli.", 87, "Xo‘sh, u holda qanday tadbir"),
        ("«Do‘stim so‘radi»dan keyin nima qo‘yiladi?", ["ikki nuqta","nuqta","qavs"], "Keyin aynan nutq keladi.", 87, "Muallif gapi va ko‘chirma gaplarni"),
        ("Kitob nomini yozing.", "Guliston", "Javobda kitob nomi aytilgan.", 87, "Guliston» nomli kitob"),
        ("«Do‘stim qanday tadbir ko‘rilishini so‘radi» qanday bayon?", ["o‘zlashtirma","ko‘chirma","undalma"], "Nutq mazmuni qayta berilgan.", 87, "Xo‘sh, u holda qanday tadbir"),
    ])

sys.exit(finish())
