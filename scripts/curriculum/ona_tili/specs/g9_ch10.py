"""9-sinf, 1-qism. Qo‘shma gapni matnda sinash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 10, "Qo‘shma gapni matnda sinash",
      "grade9/g9-ch10-qoshma-matn.json", first=21)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Pahlavon Mahmud rivoyatidan qo‘shma gapga",
    ("Tahlil qadamlari", "Har bir qismning grammatik asosini toping. Qismlar teng bog‘langanmi yoki biri ikkinchisiga shart, sabab kabi ma’no bilan bog‘langanmi, tekshiring.", 23, "tuzilishiga ko‘ra turlarini"),
    ("Rivoyatni bayon qiling", "Ona iltijosi va polvonning qarorini ayting. Avval ikki sodda gap tuzing. Keyin biri sababni bildiradigan qo‘shma gapga aylantiring.", 24, "Pahlavon Mahmud onaizorning"),
    ("Shartni topish", "«Hayot bo‘lmasa, boshqa biror narsa bo‘lmaydi»ni tahlil qiling.", ["Bo‘lmasa va bo‘lmaydi kesimlarini ajrating.","Birinchi qismning vazifasini tekshiring."], "-sa shartni bildirgan. Bu ergashgan qo‘shma gap.", 24, "Hayot bo‘lmasa, boshqa"),
    [
        ("Shart vositasini toping.", ["-sa","-ki","va"], "Bo‘lmasa shart maylida.", 24, "Hayot bo‘lmasa, boshqa"),
        ("Asosiy xabar qaysi kesimda?", "bo‘lmaydi", "Bo‘lmasa shart qismida.", 24, "Hayot bo‘lmasa, boshqa"),
        ("«Javob keldi, lekin u eshitmadi»da bog‘lovchini yozing.", "lekin", "Zidlik ifodalangan.", 23, "tuzilishiga ko‘ra turlarini"),
        ("Onaning iltijosi kimga ta’sir etdi?", ["Pahlavon Mahmudga","tomoshabinga","hakamga"], "Polvon ayolning so‘zini eshitdi.", 24, "Pahlavon Mahmud onaizorning"),
        ("«U yutqazdi, chunki ona iltijosi unga ta’sir etdi»da ikkinchi qism nima bildiradi?", ["sababni","paytni","joyni"], "Chunki sababga ishora qiladi.", 24, "Pahlavon Mahmud onaizorning"),
    ])

practice(
    "Va so‘zining ikki vazifasi",
    ("Va nimani bog‘laydi?", "Bir kesimga teng bog‘langan ikki egani ham, har biri o‘z asosiga ega ikki gapni ham va biriktiradi. Chegarani topish uchun egalar bilan kesimlarni juftlang.", 37, "Va bog‘lovchisi ishtirokida"),
    ("To‘rt gap", "Ikkita gapda va bilan otlarni, ikkitasida sodda gaplarni biriktiring. So‘ng qiyoslash uchun esa yoki bo‘lsa bilan yangi gap tuzing.", 37, "Bo‘lsa, esa so‘zlari"),
    ("Juftlik", "«Ona va bola keldi» hamda «Ona keldi va bola quvondi»ni solishtiring.", ["Birinchisida bitta kesim bor.","Ikkinchisida ikki alohida asos bor."], "Birinchisida egalar, ikkinchisida gap qismlari bog‘langan.", 38, "biriktiruv bog‘lovchisi yordamida"),
    [
        ("«Ali va Vali o‘qidi»da nima uyushgan?", ["egalar","kesimlar","hollar"], "Bitta kesimga ikki ega tegishli.", 37, "Va bog‘lovchisi ishtirokida"),
        ("«Ali yozdi va Vali o‘qidi»da nechta asos bor? Raqam yozing.", "2", "Har bir ismning o‘z kesimi bor.", 37, "Va bog‘lovchisi ishtirokida"),
        ("«Men o‘qidim, sen ... yozding»ga qiyos bildiruvchi uch harfli so‘zni yozing.", "esa", "Esa ikki ishni qiyoslaydi.", 37, "Bo‘lsa, esa so‘zlari"),
        ("Biriktiruv vositasi qaysi?", ["va","lekin","yoki"], "Va qo‘shib sanaydi.", 38, "biriktiruv bog‘lovchisi yordamida"),
        ("Ayiruv bog‘lovchisini toping.", ["yoki","va","biroq"], "Muqobil imkoniyatlar beriladi.", 38, "biriktiruv bog‘lovchisi yordamida"),
    ])

practice(
    "Shuhrat tasvirida uyg‘ongan qishloq",
    ("Manzarada zidlik", "Ammo va biroq kutilgan holatga qarshi xabarni bog‘laydi. Yulduzlarning mudrashi bilan qishloqning uyg‘onishi zid manzara yaratadi.", 39, "ammo qishloq allaqachon"),
    ("Tong kuzatuvi", "Ko‘changizda tong otishini uch gap bilan yozing. Bir jonsiz narsaga inson harakatini bering. Bir gapda zidlov vositasini ishlating.", 39, "unda-munda yulduzlar mudraydi"),
    ("Qiyos va zidlik", "«Kitob quyoshdek, biroq hamma ham uning kuchini sezmaydi»ni sharhlang.", ["Quyoshdek qiyosini toping.","Qarshi fikrni kirita boshlagan so‘zni belgilang."], "Quyosh o‘xshatish uchun, biroq zidlik uchun xizmat qiladi.", 40, "Kitobning qudratini quyoshning"),
    [
        ("Yulduzlar mudraydi ifodasida nima bor?", ["jonlantirish","sanoq","so‘roq"], "Mudrash insonga xos holat.", 39, "unda-munda yulduzlar mudraydi"),
        ("Qishloq uyg‘onishidan oldingi zidlov bog‘lovchisini yozing.", "ammo", "Ammo ikki holatni qarshilantiradi.", 39, "ammo qishloq allaqachon"),
        ("Ammo o‘rniga qaysi so‘z mos?", ["biroq","va","yoki"], "Zidlik saqlanadi.", 39, "ammo qishloq allaqachon"),
        ("Kitob qudrati nimaga qiyoslanadi?", ["quyosh qudratiga","shamolga","toshga"], "Ikkisi ham yoritish timsoli.", 40, "Kitobning qudratini quyoshning"),
        ("«Unda-munda»ga mos ma’no qaysi?", ["ayrim joylarda","har kuni","juda tez"], "Tarqoq o‘rin bildirilgan.", 39, "unda-munda yulduzlar mudraydi"),
    ])

sys.exit(finish())
