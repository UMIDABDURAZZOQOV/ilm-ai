"""5-sinf, 1-qism. Fan atamalari va soat tarixini o‘qish."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 8, "Fan atamalari va soat tarixini o‘qish",
      "grade5/g5p1-ch08-fan-atamalari-soat.json", first=38)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Olimlar haqidagi matndan atama topamiz",
    ("Atama nimani bildiradi?", "Atama muayyan sohadagi tushunchani aniq nomlaydi. Masalan, algebra matematika bilan bog‘liq. Matndan atama topgach, uning qaysi fanga oidligini yonidagi so‘zlar yordamida izohlang.", 44, "matematika, tabiiy fanlar va tibbiyotga doir"),
    ("Mening ixtirom", "Sizni qiziqtirgan fanni va unga oid ikkita atamani yozing. Shu fan yordamida qaysi ishni yengillashtirish mumkin? Uch gapda qiziqish sababini, ixtiro g‘oyasini va uning foydasini ayting.", 44, "Qiziqadigan faningiz qaysi"),
    ("Olim va uning ishi", "«Ulug‘bek rasadxonada yulduzlarni kuzatdi» jumlasidagi rasadxona so‘zini tushuntiring.", ["Kuzatilgan narsa yulduzlar ekanini topaman.","Rasadxonada so‘zi qayerda? so‘rog‘iga javob beradi."], "Rasadxona osmon jismlarini kuzatadigan joy. Bu so‘z astronomiyaga oid.", 43, "yulduzlar harakatini aniqlagan"),
    [
        ("Matnda al-Xorazmiyning taxallusiga bog‘langan atamani yozing.", "algoritm", "Matnda algoritm atamasining kelib chiqishi olim taxallusi bilan izohlangan.", 42, "algoritm” atamasi esa olimning taxallusidan"),
        ("Yulduzlarning harakati haqidagi matn qaysi sohaga oid?", ["Astronomiyaga","Tilshunoslikka","Musiqaga"], "Astronomiya osmon jismlarini o‘rganadi.", 43, "yulduzlar harakatini aniqlagan"),
        ("Qaysi juftlikda ikkala so‘z ham matematika atamasi?", ["tenglama, kasr","bulut, kasr","yulduz, she’r"], "Tenglama va kasr matematik tushunchalarni nomlaydi.", 44, "matematika, tabiiy fanlar va tibbiyotga doir"),
        ("«Ulug‘bek osmonni kuzatdi» gapida olimning ishini bildirgan so‘zni yozing.", "kuzatdi", "Olim nima qildi? Kuzatdi.", 43, "yulduzlar harakatini aniqlagan"),
        ("Qaysi gap ixtironing foydasini izohlaydi?", ["Moslama suv sarfini kamaytiradi.","Men moslama chizdim.","Moslamaga nom berdim."], "Suv sarfining kamayishi kutilgan natijadir.", 44, "Qiziqadigan faningiz qaysi"),
    ])

practice(
    "Gnomon, klepsidra va mil. Izohni matndan topish",
    ("Bir so‘zning mos ma’nosi", "Lug‘atda mil so‘zining bir necha izohi bor. «Soat mili» birikmasida mil vaqtni ko‘rsatadigan qismni anglatadi. Izohni tanlashda so‘z qaysi buyumga tegishli ekanini tekshiring.", 47, "o‘lchov asboblarining ko‘rsatkichi"),
    ("Taqqoslash jadvali", "Quyosh, suv va qum soatlari uchun uchta qator oching. Har birida vaqt o‘tganini nimadan bilish mumkinligini yozing. Matndan gnomon va klepsidra atamalarini topib, mos qatorga qo‘ying.", 45, "Gnomonning soyasi quyoshning harakatiga"),
    ("Jarayonni tartib bilan ayting", "Qum soatining ishlashini «avval», «keyin», «oxirida» so‘zlari bilan tushuntiring.", ["Qum tepadagi idishdan kichik teshik orqali tushadi.","Qum tugagach, soat aylantiriladi."], "Avval qum yuqorida turadi. Keyin pastga oqadi. Oxirida soatni ag‘daramiz.", 45, "kichik tuynuk orqali o‘tadi"),
    [
        ("Quyosh soatida soyasi vaqtni bildirgan tik o‘qning nomi nima?", "gnomon", "Gnomonning soyasi ko‘rsatkich vazifasini bajargan.", 45, "Gnomonning soyasi quyoshning harakatiga"),
        ("Matnda klepsidra qaysi soatning nomi?", ["Suv soati","Qum soati","Cho‘ntak soati"], "Klepsidra suv yordamida vaqtni o‘lchagan.", 45, "suv soatlarini “klepsidra”"),
        ("«Toshlar soatning millarini aylantirgan» gapidagi fe’lni yozing.", "aylantirgan", "Toshlar nima qilgan? Aylantirgan.", 46, "soatning millarini aylantirgan"),
        ("Soat mili nima vazifa bajaradi?", ["Vaqtni ko‘rsatadi.","Qumni saqlaydi.","Suvni isitadi."], "Mil bu yerda asbobning ko‘rsatkichi.", 47, "o‘lchov asboblarining ko‘rsatkichi"),
        ("Qum soati haqidagi izohda «keyin» qanday vazifa bajaradi?", ["Bosqichlar tartibini bildiradi.","Buyum rangini bildiradi.","Miqdorni bildiradi."], "Keyin navbatdagi ishni ajratadi.", 45, "kichik tuynuk orqali o‘tadi"),
    ])

practice(
    "Soat haqida xulosa va faraz",
    ("Muhim ma’lumot", "Bir buyum uchun bitta asosiy fikr tanlang. Qum soati haqida qisqa izohda idishning rangidan ko‘ra qum oqishi orqali vaqt o‘lchanishi muhimroq.", 48, "eng muhim bittadan ma‘lumotni"),
    ("Faraz yozing", "Bir uy buyumini tanlang. Uning paydo bo‘lishiga qanday ehtiyoj sabab bo‘lgan bo‘lishi mumkin? «Menimcha» yoki «ehtimol» so‘zidan boshlab farazingizni yozing. Keyin taxminingizni tekshirish uchun savol tuzing.", 48, "O‘z farazlaringizni yozib keling"),
    ("Xulosani tekshirish", "«Quyosh soati har qanday havoda ishlaydi» fikrini tekshiring.", ["Bu soatga ko‘rinadigan soya kerak.","Bulut quyosh nurini to‘ssa, aniq soya hosil bo‘lmasligi mumkin."], "Fikr noto‘g‘ri. Bulutli havo matnda keltirilgan qarshi misoldir.", 49, "Quyosh soati bulutli havoda ishlamagan"),
    [
        ("Qum soatining asosiy ishiga oid ma’lumot qaysi?", ["Qum tor teshikdan pastga tushadi.","Idishi bezakli.","U javonda turibdi."], "Qumning oqishi vaqtni o‘lchashga xizmat qiladi.", 48, "eng muhim bittadan ma‘lumotni"),
        ("Qaysi so‘z taxminni bildiradi?", ["ehtimol","albatta","shubhasiz"], "Ehtimol so‘zlovchining farazini bildiradi.", 48, "O‘z farazlaringizni yozib keling"),
        ("Quyosh soatining bulutli havoda ishlamasligi nimaga bog‘liq?", ["Soya aniq ko‘rinmasligiga","Qum tugashiga","Suv sovishiga"], "Bu soat quyosh nuri va soyaga tayanadi.", 49, "Quyosh soati bulutli havoda ishlamagan"),
        ("«Qum va suv soatlari deyarli bir vaqtda yaratilgan» jumlasidan qanday xulosa kelib chiqadi?", ["Yaratilish davrlari yaqin.","Ular bir kunda yaratilgan.","Ikkalasi ham faqat suvda ishlagan."], "Deyarli so‘zi aynan bir kunni anglatmaydi.", 49, "Qum va suv soatlarining yaratilish"),
        ("Javobni asoslash uchun nima qilasiz?", ["Matndan sabab keltiraman.","Javobni uch marta yozaman.","Savolni ko‘chiraman."], "Sabab tanlangan javobni tushuntiradi.", 49, "Javoblaringizni asoslang"),
    ])

practice(
    "Soatlarni qiyoslaymiz va imloni tekshiramiz",
    ("Qiyoslash mezoni", "Avval umumiy vazifani ayting. Keyin bir xil belgi bo‘yicha farqni ko‘rsating. Masalan, ikkala soat ham vaqtni bildiradi. Biri vaqtni millar bilan, boshqasi ekrandagi raqamlar bilan ko‘rsatishi mumkin.", 50, "Zamonaviy qo‘l soatlarining imkoniyatlari"),
    ("Savoldan matnga", "Mexanik va aqlli soat haqida ikkita savol tuzing. Biri umumiy vazifa, biri qo‘shimcha imkoniyat haqida bo‘lsin. Javoblarni «ikkalasi ham» va «esa» bilan bog‘lang. So‘ng a va o yozilishini tekshiring.", 50, "yana ikkita qo‘shimcha savol tuzing"),
    ("Tahrir mashqi", "«Sovdo markazida yangi kampyuter ko‘rdim» gapini tuzating.", ["Birinchi so‘z savdo deb yoziladi.","Ikkinchi xato so‘zda birinchi unli o bo‘ladi."], "Savdo markazida yangi kompyuter ko‘rdim.", 51, "imlo qoidalari asosida"),
    [
        ("«Biri vaqtni millar bilan, ikkinchisi esa raqamlar bilan ko‘rsatadi» gapida nima qiyoslangan?", ["Vaqtni ko‘rsatish usuli","Narx","Og‘irlik"], "Millar va raqamlar vaqtni ifodalash usullaridir.", 50, "Zamonaviy qo‘l soatlarining imkoniyatlari"),
        ("Qaysi savol ikki soatning umumiy vazifasini aniqlaydi?", ["Ikkala soat nima uchun kerak?","Bu soat kimniki?","Qutining rangi qanday?"], "Savol har ikkala buyumning vazifasiga qaratilgan.", 50, "yana ikkita qo‘shimcha savol tuzing"),
        ("«Sovdo» so‘zini to‘g‘rilab yozing.", "savdo", "Birinchi bo‘g‘inda a yoziladi.", 51, "imlo qoidalari asosida"),
        ("Qaysi yozuv imlo qoidasiga mos?", ["direktor","direktir","direktar"], "Oxirgi bo‘g‘inda o saqlanadi.", 51, "Talaffuzi va imlosi mos"),
        ("«Fanetika» so‘zini to‘g‘rilab yozing.", "fonetika", "Birinchi bo‘g‘inda o yoziladi.", 51, "imlo qoidalari asosida"),
    ])

practice(
    "Sinonimlar va «Agar soat bo‘lmasa…» matni",
    ("Qismga mos sarlavha", "Umumiy sarlavha butun matnni, kichik sarlavha bir qismni ifodalaydi. Qumning idishdan idishga oqishi tasvirlangan qismga «Qum soati» nomi mos.", 52, "kichik sarlavhalarni moslab"),
    ("Ma’nodoshni sinang", "Odam va inson, vaqt va fursat juftliklaridan foydalanib to‘rtta gap yozing. Har gapda ikki juftlikdan bittadan so‘z qatnashsin. So‘zlarni almashtirib o‘qing. Qaysi gapda ma’no yoki ohang o‘zgardi?", 53, "Har bir gapda o‘sha so‘zlardan"),
    ("Ijodiy matn", "«Agar soat bo‘lmasa…» fikrini dalil bilan davom ettiring.", ["Muayyan vaziyatni tanlayman. Bu avtobus kutish bo‘lsin.","Vaqtni o‘lchash qiyin bo‘lsa, ikki odam kelishilgan paytda uchrasha olmasligi mumkin."], "Agar soat bo‘lmasa, uchrashish qiyinlashardi. Masalan, do‘stim bilan bekatga aynan bir paytda borolmasligimiz mumkin edi.", 53, "Fikrlaringizni dalillashga urining"),
    [
        ("«Odam»ga ma’nodosh so‘zni tanlang.", ["inson","vaqt","buyum"], "Inson va odam shaxsni bildiradi.", 52, "odam kishi, inson, kimsa"),
        ("«Qulay fursat» birikmasiga yaqin ma’noli birikma qaysi?", ["qulay payt","qulay joy","qulay kiyim"], "Fursat vaqt ma’nosida ishlatilgan.", 52, "odam kishi, inson, kimsa"),
        ("Faqat quyosh va soya bilan ishlaydigan soat haqidagi qismga qaysi nom mos?", ["Quyosh soati","Barcha ixtirolar","Suvning harakati"], "Kichik sarlavha aynan shu qismga mos bo‘lishi kerak.", 52, "kichik sarlavhalarni moslab"),
        ("Farazni dalillashda misolni qaysi so‘z bilan boshlash mumkin?", ["masalan","lekin","nihoyat"], "Masalan so‘zi aniq vaziyatga o‘tishni bildiradi.", 53, "Fikrlaringizni dalillashga urining"),
        ("«Har bir inson vaqtni qadrlaydi» gapida inson o‘rniga matndagi o harfidan boshlanuvchi sinonimni yozing.", "odam", "Har bir odam vaqtni qadrlaydi. Asosiy mazmun saqlanadi.", 53, "Har bir gapda o‘sha so‘zlardan"),
    ])

sys.exit(finish())
