"""9-sinf, 1-qism. Bog‘lovchisiz gapda belgi tanlash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 14, "Bog‘lovchisiz gapda belgi tanlash",
      "grade9/g9-ch14-belgi-tanlash.json", first=36)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Ohang, izoh va natijaga mos tinish belgisi",
    ("Izohni ajrating", "Keyingi qism oldingi gapdagi umumiy so‘zning ma’nosini ochsa, ikki nuqta qo‘yiladi. Bir voqeadan ikkinchisi tez kelib chiqsa, natijani tire bilan ta’kidlash mumkin.", 69, "Orzum shul: o‘chmasin"),
    ("Maqolni tinglang", "Yaxshi va yomon so‘z haqidagi maqolni o‘qing. Ikki kesimni toping. Qismlar orasidagi vergulni saqlab o‘qing, keyin zidlikni tire bilan ta’kidlab qayta o‘qing.", 70, "Yaxshi so‘z qand yedirar"),
    ("Natijani ta’kidlash", "«Suv keldi ... nur keldi»da natijani keskin ta’kidlang.", ["Birinchi voqeani ajrating.","Ikkinchi voqeaga o‘tishda pauza qiling."], "Suv keldi — nur keldi.", 69, "Suv keldi – nur keldi"),
    [
        ("«Orzum shul: yurtim obod bo‘lsin»da qaysi so‘z izohlanadi?", "shul", "Olmosh orzuning mazmuniga ishora qiladi.", 69, "Orzum shul: o‘chmasin"),
        ("«Tilagim bitta ... do‘stlarim sog‘ bo‘lsin»da izoh oldidan qaysi belgi kerak?", ["ikki nuqta","so‘roq","nuqta"], "Keyingi qism tilakni ochadi.", 69, "Orzum shul: o‘chmasin"),
        ("Suv va nur haqidagi maqolda qaysi belgi natijani kuchaytirgan?", "tire", "Ikki voqea orasidagi tez bog‘lanish ta’kidlangan.", 69, "Suv keldi – nur keldi"),
        ("«Yaxshi so‘z qand yedirar, yomon so‘z pand yedirar»da nechta asos bor? Raqam yozing.", "2", "Har qism o‘z ega va kesimiga ega.", 70, "Yaxshi so‘z qand yedirar"),
        ("Qand va pand haqidagi maqol qismlarini nima bog‘laydi?", ["ohang","va","lekin"], "Bog‘lovchi ishlatilmagan.", 70, "Yaxshi so‘z qand yedirar")
    ])

sys.exit(finish())
