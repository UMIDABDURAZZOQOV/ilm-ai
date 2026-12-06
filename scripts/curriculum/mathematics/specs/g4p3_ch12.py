"""Matematika 4-sinf, 3-qism. 96-mavzu, PDF 79–81."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p3", 12, "Butundan aralash kasrni ayirish",
      "grade4/g4p3-ch12-butundan-aralash-kasrni-ayirish.json", first=26)

road = picture(79, "yol-belgilari", (502, 111, 827, 296))
grey = picture(79, "kulrang-plitalar", (631, 409, 763, 538))
colour = picture(79, "rangli-plitalar", (631, 542, 765, 674))
subtraction = picture(79, "butundan-ayirish-shakllari", (150, 807, 800, 1101))
line = picture(80, "oltidan-ulushlar-nuri", (111, 1044, 783, 1147))
machines = picture(81, "asfalt-mashinalari", (110, 293, 803, 406))
hammer = picture(81, "yogoch-kodi", (166, 865, 751, 967))
tile_quote = "Yo‘l ishchisi yo‘lkaga plita teryapti."
lesson(
    "Butundan aralash kasrni ayirish",
    figures=[road, grey, colour, subtraction, line, machines, hammer],
    cards=[
        card("Bir butunni bo‘laklarga ajrating",
             r"$7-\frac38$ ni hisoblash uchun $7$ ni $6\frac88$ qilib yozing. Keyin sakkizdan uch ulushni ayiring.",
             80, "kamayuvchining bitta birini ayriluvchining ulush qismiga teng bo‘laklarga bo‘lish mumkin.",
             figs=[subtraction["id"], line["id"]]),
        card("Butun qismni ham ayiring", r"$9-2\frac57$ ifodasida $9$ ni $8\frac77$ ga almashtiring. Butun va kasr qismlarni alohida ayiring.",
             80, "Agar kamayuvchining kasr qismi mavjud bo‘lmay, ayriluvchining kasr qismi mavjud bo‘lsa",
             fig=road["id"]),
    ],
    examples=[
        ex("Asfaltlangan yo‘l", "Chizmaga qarang. Ikki mashina 9 soatdan keyin uchrashadi. Chizmadagi tezliklarga ko‘ra, yo‘l necha metr?",
           [r"Har soatda jami $120+180=300$ m yo‘l asfaltlanadi.",
            r"9 soatda $300\times9=2700$ m yo‘l asfaltlanadi."], "2 700 m", 81,
           "Asfalt qilinayotgan yo‘lning uzunligini toping.", fig=machines["id"]),
    ],
    qs=[
        ch(r"Rangli plitalar rasmini ko‘ring. Maydonning $\frac3{25}$ va $\frac9{25}$ qismlariga qaysi ranglar mos keladi?",
           ["Yashil va sariq", "Sariq va yashil", "Yashil va to‘q jigarrang"],
           ["Jami 25 ta plita bor. Yashillari 3 ta, sariqlari 9 ta."],
           79, "Qaysi rangni mana shu kasr bilan ko‘rsatish", fig=colour["id"]),
        ch(r"16 ta plitali to‘plam uchun taqqoslang. $\frac4{16}\;\square\;\frac{12}{16}$.",
           ["<", ">", "="], ["Maxrajlar bir xil. 4 ta plita 12 ta plitadan kam."],
           79, tile_quote, fig=grey["id"]),
        num(r"$1-\frac{10}{25}=?$", "15/25", [r"Butun $\frac{25}{25}$ ga teng.", r"$\frac{25-10}{25}=\frac{15}{25}$."],
            79, tile_quote),
        num(r"$2-\frac15=?$", "1 4/5", [r"$2=1\frac55$.", r"$1\frac55-\frac15=1\frac45$."],
            80, "3. Hisoblang."),
        num(r"$12-2\frac15=?$", "9 4/5",
            [r"$12=11\frac55$.", r"$11\frac55-2\frac15=(11-2)+\frac{5-1}{5}=9\frac45$."],
            80, "3. Hisoblang."),
        num(r"$17-5\frac{13}{29}=?$", "11 16/29",
            [r"$17=16\frac{29}{29}$.", r"$16\frac{29}{29}-5\frac{13}{29}=11\frac{16}{29}$."],
            80, "3. Hisoblang."),
        ch("Qaysi tengsizlik to‘g‘ri?",
           [r"$82\frac13+17\frac13<100$", r"$3-\frac16+2\frac56>6$", r"$5-\frac46<4$"],
           [r"Birinchi yig‘indi $99\frac23$, bu 100 dan kichik.",
            r"Qolgan chap tomonlar $5\frac46$ va $4\frac26$."], 80, "To‘g‘ri tengsizliklarni toping."),
        ch("Kodni hisoblang. Natijalarni kichigidan kattasiga tartiblang. Oxirgi ortiqcha harfni tashlab, material nomini o‘qing.",
           ["YOG‘OCH", "YOG‘CHA", "OG‘YOCH"],
           [r"$1\frac34$ Y, $3\frac12$ O, $5\frac12$ G‘, $6\frac24$ O, $6\frac34$ CH, $7\frac14$ A.",
            "Oxirgi A ni tashlang. Material nomi YOG‘OCH."],
           81, "Hisoblang va javoblarni o‘sish tartibida joylashtiring.",
           fig=hammer["id"], hint="Avval har bir ayirmani hisoblang. Eng kichik ayirmadan boshlang."),
        num("Yo‘l ustalari ertalab 4 soat 18 daqiqa, tushdan keyin 3 soat 26 daqiqa ishladi. Ish kuni 8 soat. Necha daqiqa qoldi?",
            "16", ["Ular jami 7 soat 44 daqiqa ishladi.", "$60-44=16$ daqiqa qoldi."],
            81, "Agar ish kuni 8 h bo‘lsa"),
    ],
)

raise SystemExit(finish())
