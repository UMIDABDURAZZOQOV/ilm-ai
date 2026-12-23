"""8-sinf, 1-qism. Yil takrori va yozgi ijod."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 19, "Yil takrori va yozgi ijod",
      "grade8/g8-ch19-yil-takrori.json", first=72)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Atamani ta’rif va misol bilan tekshirish",
    ("Ta’rif sinovi", "Ta’rif barcha mos misollarni qamrashi kerak. Teng bog‘lanishni faqat qo‘shma gap bilan cheklab bo‘lmaydi. «Kitob va daftar»da ham so‘zlar teng bog‘langan.", 139, "Atamalar ta‘rifidagi mantiqiy"),
    ("Yillik tekshiruv", "Undalma, to‘liqsiz gap va murakkab kesimga misol tuzing. Har birida muhim belgini ajrating. Ta’rifni ortiqcha cheklagan bo‘lsangiz, uni tuzating.", 139, "101-dars. TAKRORLASH"),
    ("Kesimni tiklash", "«Kim keldi? — Ukam» javobida nima tushgan?", ["Savoldan harakatni oling.","Javobni kengaytiring."], "Ukam keldi. Javobda keldi kesimi tushgan.", 139, "Birdan ortiq so‘z bilan ifodalangan"),
    [
        ("«Olma va anor»da bog‘lanish qaysi?", ["teng","tobe","qaratqichli"], "Ikkala nom teng huquqli.", 139, "Atamalar ta‘rifidagi mantiqiy"),
        ("«Bolalar, boshlaymiz»da undalmani yozing.", "bolalar", "Nutq bolalarga qaratilgan.", 139, "Atamalar ta‘rifidagi mantiqiy"),
        ("«Qachon ketasan? — Ertaga» javobi qanday?", ["to‘liqsiz","atov","qo‘shma"], "Ketaman vaziyatdan tiklanadi.", 139, "Atamalar ta‘rifidagi mantiqiy"),
        ("«U o‘qib chiqdi»da kesim tuzilishiga ko‘ra qanday?", ["murakkab","sodda","egasiz"], "O‘qib chiqdi yaxlit harakatni ifodalaydi.", 139, "Birdan ortiq so‘z bilan ifodalangan"),
        ("«Eman egilmadi, qamish egildi»da nechta grammatik asos bor? Raqam yozing.", "2", "Har bir qismning o‘z ega va kesimi bor.", 139, "Atamalar ta‘rifidagi mantiqiy"),
    ])

practice(
    "Eman va qamishdan yozgi kuzatuv daftariga",
    ("Masaldan hayotga", "Qahramonlarning bir hodisaga ikki xil munosabatini solishtiring. Xulosa ikkalasining oqibatini tushuntirsin. Uni yangi voqea bilan asoslang.", 139, "EMAN DARAXTI VA QAMISH"),
    ("Yozgi daftar", "Yozda uchta kuzatuv yozing. Har safar vaziyat, tanlov va natijani qayd eting. Bittasidan kichik hikoya tuzing. Undalma va uyushiq bo‘lak ishlating, yoz oxirida belgilarni tekshiring.", 139, "YAKUNIY DARS VA YOZGI"),
    ("Hayotiy dalil", "Moslashish foydasini yangi vaziyatda ko‘rsating.", ["Reja buzilgan holatni toping.","Maqsadga boshqa yo‘l bilan erishing."], "Yomg‘ir sabab bog‘dagi kitobxonlikni kutubxonaga ko‘chirdik. Suhbat baribir bo‘lib o‘tdi.", 139, "Fikringizni hayotiy dalillar bilan asoslang"),
    [
        ("Masalda kim shamolga egildi?", "qamish", "Qamish shamolga bosh egdi.", 139, "EMAN DARAXTI VA QAMISH"),
        ("Eman bilan nima yuz berdi?", ["ildizi bilan qo‘porildi","gulladi","yashirindi"], "U shamolga qattiq qarshilik qildi.", 139, "EMAN DARAXTI VA QAMISH"),
        ("Qaysi hikmat mos?", ["Behuda zo‘riqish belni sindirar","Avval o‘yla, keyin so‘yla","Kitob bilim manbayi"], "Emanning qarshiligi uning qulashiga olib keldi.", 139, "EMAN DARAXTI VA QAMISH"),
        ("Kuzatuvni nima dalilga aylantiradi?", ["aniq voqea va natija","faqat sana","uzun sarlavha"], "Natija xulosani asoslaydi.", 139, "Fikringizni hayotiy dalillar bilan asoslang"),
        ("«Do‘stlar, kitob va daftar oling»da undalmani yozing.", "do‘stlar", "Murojaat vergul bilan ajratilgan.", 139, "YAKUNIY DARS VA YOZGI"),
    ])

sys.exit(finish())
