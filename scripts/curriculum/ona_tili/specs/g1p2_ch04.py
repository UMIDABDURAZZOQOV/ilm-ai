"""1-sinf, 2-qism. Shaxs va narsani takrorlash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g1-p2", 4, "Shaxs va narsani takrorlash",
      "grade1/g1p2-ch04-odob-takror.json", first=9)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Kim va nima? To‘rt sehrli so‘z",
    ("Savol ber", "Odamga kim, narsaga nima deb savol beramiz. Bola — kim? Piyola — nima? Bir necha odamni kimlar deb so‘raymiz.", 23, "piyola, uzum, gul"),
    ("Odobli so‘z", "Assalom, marhamat, rahmat, sog‘ bo‘ling so‘zlarini ayt. Ertalab salomlashish va nonushtadan so‘ng rahmat aytishni mashq qil.", 25, "To‘rttovi - to‘rt sehrgar"),
    ("Nonushtada", "«Umar onasiga rahmat aytdi» gapini o‘qi.", ["Kim rahmat aytdi? Umar.","Kimga aytdi? Onasiga."], "Umar va ona shaxsni bildiradi.", 26, "xushmuomalalikni ifodalovchi"),
    [
        ("Nutq nimalardan tuziladi?", ["gaplardan","sonlardan","ranglardan"], "Gaplar bilan fikr bildiramiz.", 23, "Nutq nimalardan tuziladi"),
        ("«Kim?» so‘rog‘iga javobni tanla.", ["tikuvchi","piyola","uzum"], "Tikuvchi odam.", 23, "piyola, uzum, gul"),
        ("Gul so‘ziga qaysi savol mos?", ["nima","kim","kimlar"], "Gul shaxs emas.", 23, "piyola, uzum, gul"),
        ("Yordam uchun nima deysan?", ["Rahmat","Kecha","Kitob"], "Rahmat minnatdorlikni bildiradi.", 26, "xushmuomalalikni ifodalovchi"),
        ("«To‘rt sehrgar»da nechta odobli so‘z va ifoda bor? Raqam yoz.", "4", "She’rda to‘rtta ifoda sanaladi.", 25, "To‘rttovi - to‘rt sehrgar")
    ])

sys.exit(finish())
