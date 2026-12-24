"""2-sinf, 3-qism. Fan va kasblar haqida suhbat."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g2-p3", 3, "Fan va kasblar haqida suhbat",
      "grade2/g2p3-ch03-fan-kasb.json", first=9)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Futbol maydonida kim va nima?",
    ("Kim yoki nima?", "Odam nomi kim, narsa nomi nima so‘rog‘iga javob bo‘ladi. Futbolchi — kim? To‘p — nima?", 25, "so‘roqlarini bering"),
    ("Savoldan hikoyaga", "Darslikdagi suhbat kabi o‘yin haqida savol bering. O‘yinchi va buyum nomini ishlatib, ikkita gap yozing.", 24, "Matematikaning futbolga"),
    ("O‘yin", "«Futbolchi to‘pni tepdi»dan ikkita nom toping.", ["Kim tepdi? Futbolchi.","Nimani tepdi? To‘pni."], "Futbolchi shaxsni, to‘p narsani bildiradi.", 25, "Insonlarning kasb-hunarin"),
    [
        ("Matnda qaysi o‘yin aytilgan?", "futbol", "Bola futbol o‘ynashni so‘raydi.", 24, "Matematikaning futbolga"),
        ("«Futbolchi»ga qanday so‘roq beramiz?", "kim", "Bu odam.", 25, "so‘roqlarini bering"),
        ("«To‘p»ga so‘roq bering.", "nima", "Bu buyum.", 25, "so‘roqlarini bering"),
        ("Kasb egasini toping.", ["murabbiy","maydon","darvoza"], "Murabbiy odam.", 25, "Insonlarning kasb-hunarin"),
        ("Bir nechta futbolchiga qaysi savol mos?", ["kimlar","nimalar","qachon"], "Shaxslar ko‘p.", 25, "so‘roqlarini bering")
    ])

practice(
    "Kelajakdagi kasbim va harakat",
    ("Harakat va vaqt", "Yozdi — avval bajardi. Yozyapti — hozir bajaryapti. Yozadi — odatda bajaradi yoki keyin bajaradi. Gapdagi vaqt so‘ziga qarang.", 67, "Nima qildi? - Yozdi, uchdi"),
    ("Kelajaging o‘z qo‘lingda", "Bir kasb tanlang. Usta kecha nima qildi, hozir nima qilyapti, ertaga nima qiladi? Uch gap yozing.", 65, "kasb tanlashda bir qarorga"),
    ("Dasturchi", "«Dasturchi hozir dastur ...» gapini tugating.", ["Hozir so‘ziga qarang.","Nima qilyapti deb so‘rang."], "Dasturchi hozir dastur yozyapti.", 65, "Dasturchi bo‘lsang-chi"),
    [
        ("Ota qaysi kasbni taklif qildi?", "dasturchi", "Akmalga shu kasb aytilgan.", 65, "Dasturchi bo‘lsang-chi"),
        ("Kecha qaysi shaklga mos?", ["yozdi","yozyapti","yozadi"], "Ish tugagan.", 67, "Nima qildi? - Yozdi, uchdi"),
        ("«Hozir bola ...»ga yozmoqni moslang.", ["yozyapti","yozdi","yozar edi"], "Ish davom etmoqda.", 67, "Nima qildi? - Yozdi, uchdi"),
        ("«Ertaga u ...»ni tugating.", ["ishlaydi","ishladi","ishlagan edi"], "Ertaga keyingi vaqt.", 65, "kasb tanlashda bir qarorga"),
        ("«Qush uchdi»da harakatni yozing.", "uchdi", "Nima qildi deb so‘raymiz.", 67, "Nima qildi? - Yozdi, uchdi")
    ])

sys.exit(finish())
