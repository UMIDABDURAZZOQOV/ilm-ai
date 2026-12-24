"""1-sinf, 1-qism. Bo‘g‘in va kichik hikoya."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g1-p1", 6, "Bo‘g‘in va kichik hikoya",
      "grade1/g1p1-ch06-bogin-hikoya.json", first=16)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Ikki yoki uch bo‘g‘in?",
    ("Unlilarni sana", "Har bir bo‘g‘inda bitta unli tovush bo‘ladi. So‘zni sekin ayt. Unlilarni sana. Ov-qat ikki bo‘g‘in.", 63, "So‘zlarni bo‘g‘inlarga"),
    ("Ikki savat", "Ovqat, piyola, pichoq, o‘quvchi so‘zlarini ayt. Ikki bo‘g‘inlilarni birinchi, uch bo‘g‘inlilarni ikkinchi savatga yoz.", 63, "ovqat, sinfdosh, koinot"),
    ("Bo‘g‘inlardan so‘z", "Pi, yo, la ni birlashtir.", ["Avval pi-yo ni ayt.","Oxiriga la ni qo‘sh."], "Piyola. Uch bo‘g‘in bor.", 64, "Bo‘g‘inlarni to‘g‘ri"),
    [
        ("Ovqat nechta bo‘g‘in? Raqam yoz.", "2", "Ov-qat.", 63, "ovqat, sinfdosh, koinot"),
        ("Uch bo‘g‘inli so‘zni top.", ["piyola","ovqat","pichoq"], "Pi-yo-la.", 63, "ovqat, sinfdosh, koinot"),
        ("Pichoqni bo‘g‘inlarga ajrat.", ["pi-choq","pich-oq","p-i-choq"], "Ch bir tovushni bildiradi.", 63, "So‘zlarni bo‘g‘inlarga"),
        ("O‘, quv, chi bo‘g‘inlaridan so‘z yoz.", "o‘quvchi", "Bo‘g‘inlar ketma-ket qo‘shildi.", 64, "Bo‘g‘inlarni to‘g‘ri"),
        ("Har bo‘g‘inda nechta unli tovush bor? Raqam yoz.", "1", "Bitta unli bo‘ladi.", 63, "So‘zlarni bo‘g‘inlarga")
    ])

practice(
    "Yosh bog‘bon haqida matn",
    ("Gaplarni bog‘la", "Matnda gaplar bir mavzu haqida bo‘ladi. Avval nima bo‘lganini ayt. Keyin nima bo‘lganini yoz. Oxirida natijani ayt.", 86, "Matnni mazmuniga ko‘ra"),
    ("Yosh bog‘bon", "Anvar nima ekdi? Uni qanday parvarish qildi? Natija qanday bo‘ldi? Har bir savolga bitta gap yoz. Matnga nom qo‘y.", 87, "Mehnatsevar Anvar"),
    ("Uch gap", "Ko‘chat haqida kichik matn tuz.", ["Avval ekish va sug‘orishni ayt.","Oxirida natijani yoz."], "Anvar ko‘chat ekdi. U ko‘chatni sug‘ordi. Ko‘chat barg yozdi.", 87, "Ko‘chat parvarishi"),
    [
        ("Kim ko‘chat ekdi?", "Anvar", "Rejada Anvar aytilgan.", 87, "Mehnatsevar Anvar"),
        ("Ko‘chatga nima berdi?", ["suv","qalam","kitob"], "U ko‘chatni sug‘ordi.", 87, "Ko‘chat parvarishi"),
        ("Qaysi ish avval bo‘ldi?", ["ekdi","barg yozdi","meva terdi"], "Ko‘chat avval ekiladi.", 86, "Matnni mazmuniga ko‘ra"),
        ("Matnga mos nom qaysi?", ["Yosh bog‘bon","Qishki o‘yin","Avtobus"], "Bola ko‘chat o‘stirdi.", 87, "Mehnatsevar Anvar"),
        ("«U ko‘chatni sug‘ordi» oxiriga qaysi belgi mos?", ["nuqta","so‘roq","vergul"], "Bu xabar gap.", 86, "Matnni mazmuniga ko‘ra")
    ])

sys.exit(finish())
