"""Matematika 4-sinf, 4-qism. 126-mavzu va yakuniy dars, PDF 56–60."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def pictures(*regions):
    result = []
    for page, name, pixels in regions:
        box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
        result.append(pic(f"matematika-4-p4/p{page:03d}-{name}.webp", page, box, raw=True))
    return result


start("math-uz-g4-p4", 10, "Masalalar yechish va yakuniy dars", "grade4/g4p4-ch10-hajmli-shakllar-takrorlash.json", first=18)
figures = pictures(
    (56, "toglar", (484, 111, 811, 297)),
    (56, "yoyilmalar-va-hajmli-shakllar", (108, 358, 795, 628)),
    (56, "uch-shakl-massasi", (103, 718, 780, 891)),
    (57, "toglar-balandligi-diagrammasi", (137, 156, 798, 443)),
    (57, "toglar-va-materiklar-kodi", (169, 750, 593, 924)),
    (58, "piramida-yoqlari", (101, 384, 781, 529)),
    (58, "bir-chiziqda-chizish", (182, 641, 699, 732)),
    (58, "adelunga-kodi", (147, 867, 729, 959)),
)
photo, sets, masses, chart, regions, faces, trace, cipher = [f["id"] for f in figures]
tops = "Diagramma yordamida savollarga javob bering."
lesson(
    "Hajmli shakllarga doir masalalar",
    figures=figures,
    cards=[
        card("Shakl va yoyilma", "Bir guruhda hajmli shakllar bor. Boshqa guruhda ularni yasash uchun yoyilmalar bor.",
             56, "Har bir guruhdagi predmetlarni umumiy nom bilan atang.", fig=sets),
        card("Cho‘qqilar balandligi", "Cho‘qqilar balandligini diagrammadan o‘qing. Farqni topish uchun kichik balandlikni kattasidan ayiring.",
             57, tops, figs=[photo, chart]),
    ],
    examples=[
        ex("Oltiburchakli prizmalar", "240 shaklning choragi kub, oltidan biri to‘rtburchakli piramida, beshdan biri silindr. Qolganlari teng miqdorda konus va oltiburchakli prizma. Prizma nechta?",
           [r"Kub $240\div4=60$ ta. Piramida $240\div6=40$ ta. Silindr $240\div5=48$ ta.",
            r"$240-60-40-48=92$ ta shakl qolgan.", r"$92\div2=46$ ta prizma."],
           "46 ta", 56, "oltiburchakli prizmalar nechta?"),
    ],
    qs=[
        num("Sariq silindrning massasi necha gramm?", 1570,
            [r"Avval $24\times60=1440$.", r"So‘ng $1440+130=1570$ g."],
            56, "Har bir shaklning massasini toping.", fig=masses),
        num("Diagrammaga qarang. Jomolungma Akonkaguadan necha metr baland?", 1887,
            r"$8848-6961=1887$ metr.", 57, tops, fig=chart),
        ch("Kilimanjaro balandligi 5 895 metr. Ifodalarni hisoblang. Shu balandlik qaysi qit’aga mos keladi?",
           ["Afrika", "Osiyo", "Yevropa"],
           r"Afrika ifodasi $789\times12-3573=9468-3573=5895$.",
           57, "ularni har bir cho‘qqining balandligi bilan taqqoslang.", fig=regions),
        num("Sayyoh 2 km yo‘lni 40 minutda chiqdi. Tushishda 400 metr ko‘proq yurdi va 30 minut sarfladi. Tushishda tezligi minutiga necha metrga ortdi?", 30,
            [r"Chiqishda $2000\div40=50$ metr/minut.", r"Tushishda $2400\div30=80$ metr/minut. Farq $80-50=30$."],
            57, "Sayyohning tezligi qanchaga o‘zgargan?"),
        num("Katakli chizmadan foydalaning. Bitta kvadrat va to‘rtta uchburchakning umumiy yuzi necha katak?", 180,
            [r"Kvadrat yuzi $6\times6=36$ katak.", r"Bitta uchburchak $6\times12\div2=36$ katak.",
             r"Jami $36+4\times36=180$ katak."], 58, "piramidalar sirtining umumiy yuzini toping.", fig=faces),
        ch("Qaysi shaklning chiziqlarini qalamni uzmasdan, biror chiziqdan ikki marta o‘tmay chizish mumkin?",
           ["Konus", "Silindr", "Kub"],
           ["Asosning chap chetidagi nuqtadan boshlang: chap yon chiziq bo‘ylab uchiga chiqing, o‘ng yon chiziq bo‘ylab pastga tushing.", "So‘ng ovalning old yarmidan chap nuqtaga qayting va orqa yarmidan o‘ng nuqtagacha yuring. Har bir chiziqdan bir marta o‘tdingiz."],
           58, "qalamning uchini qog‘ozdan uzmagan holda chizish mumkin.", fig=trace),
        ch("Avval qavs ichidagi amallarni chapdan o‘ngga bajaring. So‘ng tashqaridagi amallarni bajaring. Har bir natijaning harfini o‘qing. Qaysi tog‘ nomi chiqadi?",
           ["ADELUNGA", "ADELUNAG", "ADLEUNGA"],
           ["Qavslarda 70 A, 45 D, 51 E, 49 L.", "Qavsdan tashqarida 18 U, 810 N, 7 G, 817 A."],
           58, "O‘zbekistonda ikkinchi o‘rinda turuvchi tog‘ nomini toping.", fig=cipher),
        num("24 sayyohning uchdan birida 500 ml lik termos, qolganlarida 750 ml lik termos bor. Termoslar to‘la. Jami necha litr suv bor?", 16,
            [r"$24\div3=8$ ta kichik termos va 16 ta katta termos.",
             r"$8\times500+16\times750=16000$ ml. Bu 16 litr."],
            58, "Guruhlarning umumiy suv zaxirasi qancha?"),
    ],
)

figures = pictures(
    (59, "hajmli-shakllar-nomlari", (119, 265, 793, 487)),
    (59, "toqqiz-hajmli-shakl", (104, 495, 767, 753)),
    (60, "bayramdagi-tort", (62, 405, 302, 679)),
)
labels, shapes, party = [f["id"] for f in figures]
dimensions = "Bo‘yi 6 cm, eni 8 cm, balandligi esa 9 cm"
match = "Har bir shaklni uning nomi bilan tutashtiring."
lesson(
    "Yakuniy dars: hajmli shakllar va yuz",
    figures=figures,
    cards=[
        card("Hajmli shakllarni tanish", "Shaklning yoqlariga va asosiga qarang. Shakllarning nomlarini eslang.",
             59, match, figs=[labels, shapes]),
        card("Yoqlar yuzi", "To‘g‘ri burchakli parallelepipedning qarama-qarshi yoqlari teng. Umumiy sirtni topish uchun hamma yoqning yuzini qo‘shing.",
             59, "parallelepiped umumiy sirtining yuzini toping."),
    ],
    examples=[
        ex("Parallelepipedning sirti", "Bo‘yi 6 cm, eni 8 cm, balandligi 9 cm. Sirtining yuzi qancha?",
           [r"Uch xil yoqning yuzlari $6\times8=48$, $6\times9=54$ va $8\times9=72$ cm².",
            r"Har biridan ikkitadan bor. $2\times(48+54+72)=348$ cm²."],
           "348 cm²", 59, dimensions),
    ],
    qs=[
        ch("Yuqori qatordagi havorang shakl qanday nomlanadi?", ["Kub", "Silindr", "Shar"],
           "Havorang shaklning har bir yog‘i kvadrat.", 59, match, fig=shapes),
        ch("Pastki qatordagi qizil shakl qanday nomlanadi?",
           ["To‘rtburchakli piramida", "Uchburchakli prizma", "Konus"],
           "Yon yoqlari bitta uchda tutashadi. Asosi to‘rtburchak.", 59, match, fig=shapes),
        num("Bo‘yi 6 cm, eni 8 cm, balandligi 9 cm bo‘lgan yashikning hajmi necha kub santimetr?", 432,
            r"$6\times8\times9=432$ cm³.", 59, "parallelepipedning hajmini toping."),
        ch("Bayram rasmidagi tortning har bir qavati qaysi shaklga o‘xshaydi?",
           ["Silindr", "Konus", "Kub"], "Har bir qavatning ustki va pastki asosi doira. Yon sirti tik va egri.",
           60, "Rasmdan shakli o‘zingiz bilgan hajmli shakllarga o‘xshash predmetlarni toping.", fig=party),
        num("17 m² 65 dm² ga 24 m² 10 dm² ni qo‘shing. 13 m² 63 dm² ni ayiring. Javob necha kvadrat detsimetr?", 2812,
            [r"Kvadrat detsimetrlarda 1 765, 2 410 va 1 363.", r"$1765+2410-1363=2812$ dm²."],
            60, "17 m2 65 dm2 + 24 m2 10 dm2"),
        num("15 dm² 3 cm² ni 3 ga ko‘paytiring. 16 dm² 72 cm² ni 8 ga bo‘ling. Birinchi natijadan ikkinchisini ayiring. Javob necha kvadrat santimetr?", 4300,
            [r"$1503\times3=4509$ cm². $1672\div8=209$ cm².", r"$4509-209=4300$ cm²."],
            60, "15 dm2 3 cm2 ■ 3 - 16 dm2 72 cm2 : 8"),
        num("7 ha 5 a ni 4 ga ko‘paytiring. 2 ha 34 a ni 2 ga bo‘ling. Birinchi natijadan ikkinchisini ayiring. Javob necha ar?", 2703,
            [r"$705\times4=2820$ ar. $234\div2=117$ ar.", r"$2820-117=2703$ ar."],
            60, "7 ha 5 a ■ 4 - 2 ha 34 a : 2"),
    ],
)
raise SystemExit(finish())
