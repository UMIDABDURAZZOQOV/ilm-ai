"""Ona tili 4-sinf, 4-qism: Kishilik olmoshlari va fe’l (PDF 5–86)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p4", 1, "Olmosh va fe’l", "grade4/g4p4-ch01-olmosh-fel.json", first=1)

# 1 ─ Kishilik olmoshlari
lesson(
    "Kishilik olmoshlari",
    cards=[
        rule("Kishilik olmoshlari",
             "**men, sen, u, biz, siz, ular** — kishilik olmoshlari. Ular **uch shaxsdan** biriga ishora qiladi: I — *men, "
             "biz*; II — *sen, siz*; III — *u, ular*.",
             12, "Kishilik olmoshlari uch shaxsdan biriga ishora qiladi"),
        rule("men, sen + kelishik",
             "*men, sen* ga **-ning, -ni** qo‘shilsa, bitta **n tushadi**: **mening, meni, sening, seni**.",
             13, "kishilik olmoshlaridagi bitta n tushib qoladi"),
        rule("u + kelishik",
             "*u* ga **-ga, -da, -dan** qo‘shilsa, **n** qo‘shiladi: **unga, unda, undan**.",
             18, "unga, unda, undan shaklida yoziladi"),
    ],
    examples=[
        ex("To‘g‘ri yozish",
           "men + -ni = ?",
           ["Bitta n tushadi.", "meni."],
           "meni", 13, "mening, meni, sening, seni shaklida yoziladi"),
    ],
    qs=[
        ch("Qaysi qatorda faqat kishilik olmoshlari?",
           ["men, sen, ular", "kitob, qalam, men", "yaxshi, siz, bu", "biz, bordik, u"],
           ["men, sen, u, biz, siz, ular."],
           11, "Kishilik olmoshlari: men, sen, u, biz, siz, ular"),
        ch("Kishilik olmoshlari nechta shaxsga ishora qiladi?",
           ["uchta", "ikkita", "oltita", "bitta"],
           ["Uch shaxs."],
           12, "Kishilik olmoshlari uch shaxsdan biriga ishora qiladi"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["mening", "menning", "meninig", "menig"],
           ["Bitta n tushadi."],
           13, "mening, meni, sening, seni shaklida yoziladi"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["seni", "senni", "sen-ni", "sene"],
           ["Bitta n tushadi."],
           13, "mening, meni, sening, seni shaklida yoziladi"),
        ch("u + -ga = ?",
           ["unga", "uga", "uyga", "u-ga"],
           ["n qo‘shiladi."],
           18, "unga, unda, undan shaklida yoziladi"),
        ch("u + -dan = ?",
           ["undan", "udan", "uddan", "uydan"],
           ["undan."],
           18, "unga, unda, undan shaklida yoziladi"),
    ],
)

# 2 ─ Fe’l: tuslanish va imlo
lesson(
    "Fe’l: tuslanish, yasalish va imlo",
    cards=[
        rule("Tuslanish",
             "Fe’lning **tuslovchi qo‘shimchalar** bilan qo‘llanishi — **tuslanish**: *bordim, bording, bordi*.",
             38, "Fe‘llarning tuslovchi qo‘shimchalar bilan qo‘llanishi tuslanish deyiladi"),
        rule("Fe’l yasovchi qo‘shimchalar",
             "So‘z asosiga **-la, -lan, -sira, -lash** va boshqalar qo‘shilib fe’l yasaladi: *ish — ishla*, *suv — suvsira*.",
             59, "So‘z asosiga -la, -lan, -sira"),
        rule("-gan, -kan, -qan",
             "**-gan, -kan, -qan** — o‘tgan zamon qo‘shimchasi. **-k, -q** bilan tugagan fe’lga **-kan, -qan** qo‘shiladi: "
             "**kechikkan, boqqan**.",
             55, "-kan, -qan tarzida yoziladi: kechikkan, boqqan"),
    ],
    examples=[
        ex("To‘g‘ri yozish",
           "ek + o‘tgan zamon qo‘shimchasi = ?",
           ["k bilan tugaydi.", "-kan qo‘shiladi."],
           "ekkan", 62, "-gan, -kan, qan o‘tgan zamon qo‘shimchalari bo‘lib"),
    ],
    qs=[
        ch("Fe’lning tuslovchi qo‘shimchalar bilan qo‘llanishi nima deyiladi?",
           ["tuslanish", "kelishik", "yasalish", "egalik"],
           ["Tuslanish."],
           38, "Fe‘llarning tuslovchi qo‘shimchalar bilan qo‘llanishi tuslanish deyiladi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["kechikkan", "kechikgan", "kechikan", "kechiggan"],
           ["k → -kan."],
           55, "-kan, -qan tarzida yoziladi: kechikkan, boqqan"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["boqqan", "boqgan", "boqan", "bog‘gan"],
           ["q → -qan."],
           55, "-kan, -qan tarzida yoziladi: kechikkan, boqqan"),
        ch("-gan, -kan, -qan qanday qo‘shimcha?",
           ["o‘tgan zamon", "ko‘plik", "kelishik", "egalik"],
           ["O‘tgan zamon."],
           62, "-gan, -kan, qan o‘tgan zamon qo‘shimchalari bo‘lib"),
        ch("Qaysi qo‘shimcha fe’l yasaydi?",
           ["-la", "-li", "-chi", "-ning"],
           ["ish — ishla."],
           59, "So‘z asosiga -la, -lan, -sira"),
    ],
)

sys.exit(finish())
