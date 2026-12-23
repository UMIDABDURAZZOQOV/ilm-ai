"""5-sinf, 2-qism. Bolalik matni va bob takrorlashi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 14, "Bolalik matni va bob takrorlashi",
      "grade5/g5p2-ch14-bolalik-tahrir.json", first=66)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "“Bolalik dunyosi”ni yozish va baholash",
    ("Dalilni bog‘lash", "Maqolni matnda nima uchun keltirganingiz tushunarli bo‘lsin. Bilim haqidagi maqoldan keyin o‘qish sizga qanday imkon berishini ko‘rsating.", 122, "Quyidagi maqollarning"),
    ("To‘rtinchi va beshinchi qadam", "Maqol tanlang, reja bo‘yicha matnni tugating. Juftingiz bilan almashing. Reja, maqsad, she’riy parcha, imlo va tinish belgilarini tekshiring.", 122, "Uni qayta o‘qib"),
    ("Baholash", "Besh mezondan faqat she’riy parcha mezoni bajarilmadi. Natija qanday?", ["Har bajarilgan mezon bir ball.","Qaysi qism yetishmasligini yozing."], "To‘rt ball. Mazmunga mos she’riy parcha tanlab, fikrga bog‘lash kerak.", 122, "Matnga mos reja"),
    [
        ("Hunar haqida yozganda qaysi maqol mos?", ["Aql ko‘pga yetkazar, hunar ko‘kka.","Vataning tinch, sen tinch.","Ko‘pdan quyon qochib qutulmas."], "Birinchi maqolda hunarning foydasi aytilgan.", 122, "Quyidagi maqollarning"),
        ("Qoralama tugagach nima qilasiz?", ["Qayta o‘qib tahrirlayman.","Rejani tashlayman.","Gaplarni aralashtiraman."], "Tahrir xatolarni topishga yordam beradi.", 122, "Uni qayta o‘qib"),
        ("Matn maqsadi qaysi ikki tushunchani bog‘laydi?", ["Orzu va imkoniyat","Sana va manzil","Narx va miqdor"], "Istakka yetishish yo‘li yoritiladi.", 122, "Matnga mos reja"),
        ("Vergul tushganini qaysi mezonda belgilaysiz?", ["Tinish belgilari","Reja","Maqsad"], "Vergul tinish belgisi hisoblanadi.", 122, "Matnga mos reja"),
        ("Barcha mezon bajarilsa, necha ball beriladi? Raqam yozing.", "5", "Har bir mezonga bir balldan beriladi.", 122, "Matnga mos reja"),
    ])

practice(
    "Uch fikr, tarixiy matn va olmoshlar",
    ("Olmosh ishorasi", "“U” kimligini aniqlash uchun yaqin gaplardan ishtirokchini toping. “Uning boshida taqya” jumlasida bola Alisher nazarda tutilgan.", 125, "kishilik olmoshlarini"),
    ("Uch fikr", "Sherigingizning matnidan bir yutuq, bir kamchilik va bir aniq tavsiya yozing. Vaqt, Vatan va bilim haqida maqollarni yondaftarga kiriting.", 123, "uning matni haqida 3 ta"),
    ("Ko‘chirishni tekshirish", "“Ta-’lim” yozuvini tuzating.", ["Tutuq belgisi oldingi bo‘g‘in bilan qoladi.","Keyingi satr lim bilan boshlanadi."], "Ta’-lim.", 124, "ko‘chirish qoidalariga"),
    [
        ("“Avlodlar dovoni”dagi otliq qizlar qanday o‘yin o‘ynagan?", "chavgon", "Chavgon otda o‘ynalgan qadimiy o‘yin.", 123, "chavgon o‘ynamoqda"),
        ("“Uning boshida taqya”da kim haqida gap ketadi?", ["Alisher","Nusratjon","Ravshan aka"], "Taqya Alisher portretida tasvirlangan.", 125, "kishilik olmoshlarini"),
        ("“Men mashinamda bo‘laman”da kim so‘zlamoqda?", ["Ravshan aka","Nusratjon","Alisher"], "Ustoz o‘quvchisini tanlovga olib bormoqchi.", 125, "kishilik olmoshlarini"),
        ("Qaysi ko‘chirish to‘g‘ri?", ["oli-ma","o-lima","olim-a"], "Bitta unli yolg‘iz qoldirilmaydi yoki ko‘chirilmaydi.", 124, "ko‘chirish qoidalariga"),
        ("Qaysi fikr amaliy tavsiya beradi?", ["Ikkinchi xatboshiga orzungni asoslovchi misol qo‘sh.","Yomon emas.","Menga yoqdi."], "Tavsiyada joy ham, bajariladigan ish ham aniq.", 123, "uning matni haqida 3 ta"),
    ])

sys.exit(finish())
