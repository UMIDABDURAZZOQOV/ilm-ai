"""2-sinf, 2-qism: Jonli burchak va Ona tabiatni asraylik."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g2-p2", 2, "Jonli burchak va ona tabiat",
      "grade2/g2p2-ch02-jonli-burchak-va-ona-tabiat.json", first=4)

DOUBLE = "yonma-yon kelgan bir xil undoshlarning bittasi oldingi bo‘g‘inda qoldiriladi"
MOVE = "ikkinchisi keyingi bo‘g‘inga ko‘chiriladi"
WORDS = "So‘zlar shaxs va narsa nomini, uning harakatini, belgisini, sanog‘ini bildiradi"

lesson(
    "Jonli burchak: yonma-yon bir xil undoshlarni ko‘chirish",
    cards=[
        rule("Bir xil undoshlar", "So‘zni ko‘chirganda yonma-yon kelgan bir xil undoshlarning bittasi oldingi qatorda qoladi, ikkinchisi keyingi qatorga o‘tadi.",
             53, DOUBLE),
        card("Ko‘chirish namunalari", "Chaq-qon, ar-ra va say-yora so‘zlarida bir xil undoshlar ikki tomonga ajratilgan.",
             53, "chaq-qon, ar-ra, say-yora"),
    ],
    examples=[
        ex("Maqoldagi so‘zni ko‘chirish", "«O‘rdakka» so‘zini yonma-yon undoshlar orasidan ajrating.",
           ["So‘zda ikki k yonma-yon turibdi.", "Birinchi k oldingi qatorda qoladi."], "o‘rdak-ka",
           50, "Dunyoni suv bossa, o‘rdakka ne g‘am"),
    ],
    qs=[
        ch("«Chaqqon» so‘zi qanday ko‘chiriladi?", ["chaq-qon", "cha-qqon", "chaqq-on"], ["Ikki q ning bittasi oldingi qatorda qoladi."], 53, DOUBLE),
        ch("«Ar-ra» shaklida ikkinchi r qayerda yoziladi?", ["keyingi qatorda", "oldingi qatorda", "ikkala qatorda"], ["Ikkinchi r keyingi qator boshida yoziladi."], 53, MOVE),
        ch("«Sayyora» so‘zi qanday ko‘chiriladi?", ["say-yora", "sa-yyora", "sayy-ora"], ["Ikki y ajratiladi."], 53, "chaq-qon, ar-ra, say-yora"),
        ch("«Bossa» so‘zini ikki s orasidan ajrating.", ["bos-sa", "bo-ssa", "boss-a"], ["Bir s oldingi qatorda qoladi."], 50, "Dunyoni suv bossa, o‘rdakka ne g‘am"),
        ch("Hikoyadagi qaysi so‘zda ikki bir xil undosh yonma-yon?", ["katta", "ot", "ferma"], ["Katta so‘zida ikkita t yonma-yon."], 55, "ikkitta bir xil undosh yonma-yon kelgan so‘zlar"),
    ],
)

lesson(
    "Ona tabiatni asraylik: so‘zlarni ma’nosiga ko‘ra ajratish",
    cards=[
        rule("So‘z nimani bildiradi?", "So‘z shaxs yoki narsa nomini, harakatini, belgisini yoki sanog‘ini bildirishi mumkin.",
             64, WORDS),
        card("Savollar bilan ajratamiz", "Nom uchun kim? yoki nima? deb so‘rang. Harakat uchun nima qildi?, belgi uchun qanday?, sanoq uchun nechta? deb so‘rang.",
             64, "qalam daftar kitob"),
    ],
    examples=[
        ex("Gapdagi so‘zlarni ajratish", "«Akmal chiroyli gul topdi.» Har bir so‘z nimani bildiradi?",
           ["Akmal — shaxs nomi, gul — narsa nomi.", "Chiroyli — belgi, topdi — harakat."],
           "Akmal — nom, chiroyli — belgi, gul — nom, topdi — harakat.",
           60, "juda ham chiroyli gul topdim"),
    ],
    qs=[
        ch("«Noyob lola» birikmasida qaysi so‘z belgini bildiradi?", ["noyob", "lola", "ikkalasi"], ["Qanday lola? Noyob lola."], 60, "bu Nurota lolasi. U juda noyob hisoblanadi"),
        ch("Qaysi so‘z narsa nomini bildiradi?", ["daftar", "chiroyli", "yozdi"], ["Daftar — nima? savoliga javob."], 64, "qalam daftar kitob"),
        ch("Qaysi so‘z harakatni bildiradi?", ["yugurdi", "sariq", "beshta"], ["Nima qildi? Yugurdi."], 64, "yugurdi kuldi yozdi"),
        ch("«Uchta lola» birikmasida qaysi so‘z sanoqni bildiradi?", ["uchta", "lola", "ikkalasi"], ["Nechta lola? Uchta."], 64, "beshta uchta o‘nta"),
        txt("«Chiroyli gul» birikmasidagi narsa nomini yozing.", "gul", ["Nima? Gul."], 60, "juda ham chiroyli gul topdim"),
    ],
)

sys.exit(finish())
