"""Matematika 4-sinf, 4-qism. 132–133-mavzular, PDF 76–80."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start
import mathsrc
import pictures as picture_tools
import pymupdf
from PIL import ImageDraw


def pictures(*regions):
    result = []
    for page, name, pixels in regions:
        box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
        src = f"matematika-4-p4/p{page:03d}-{name}.webp"
        if name == "hayvonlar-toplamlari" and not (picture_tools.MEDIA / src).exists():
            book = mathsrc.book("math-uz-g4-p4")
            pdf = mathsrc.sources_dir() / book["file_name"]
            image = picture_tools.render_clean(str(pdf), page, pymupdf.Rect(*map(float, box.split(","))))
            # The last word of the exercise sits at the same height as the antelope's horn.
            ImageDraw.Draw(image).rectangle((0, 0, 248, 16), fill=image.getpixel((265, 10)))
            picture_tools._save(image, src)
        result.append(pic(src, page, box, raw=True))
    return result


start("math-uz-g4-p4", 13, "Berilgan burchakni yasash", "grade4/g4p4-ch13-burchak-yasash.json", first=25)
figures = pictures(
    (76, "yonalish-korsatkichlari", (467, 108, 793, 293)),
    (76, "kasrlar-zanjirlari", (92, 382, 742, 578)),
    (76, "taqqoslash-kataklari", (102, 715, 640, 798)),
    (76, "boyalgan-katakli-shakllar", (82, 953, 722, 1113)),
    (77, "burchak-yasash-qadamlari", (115, 480, 800, 924)),
    (78, "mukofotlar-sxemasi", (117, 409, 731, 626)),
    (78, "algoritm-kodi", (123, 904, 705, 998)),
)
photo, chains, comparisons, grids, steps, prizes, code = [f["id"] for f in figures]
chain_quote = "Amallarni zanjir bo‘ylab bajaring."
lesson(
    "Berilgan gradus bo‘yicha burchak yasash",
    figures=figures,
    cards=[
        card("Nur va nolinchi belgi", r"Avval $OA$ nurini chizing. Transportirning markazini $O$ nuqtaga qo‘ying. $OA$ nuri shkaladagi nolga qarasin.",
             77, "uning markazi О nuqtada tursin", figs=[steps, photo]),
        card("Ikkinchi nur", r"Kerakli gradus belgisining yoniga $B$ nuqtasini qo‘ying. $O$ va $B$ orqali ikkinchi nurni o‘tkazing.",
             77, "Bu nur OA nur bilan birga ZAOB burchakni hosil qiladi."),
    ],
    examples=[
        ex("Yoyiq burchakning qismi", r"Burchak yoyiq burchakning $\frac59$ qismiga teng. O‘lchovi qancha?",
           [r"Yoyiq burchak $180^\circ$.", r"$180\div9\times5=100$."],
           r"$100^\circ$", 78, "Gradus o‘lchovi quyidagicha bo‘lgan burchaklarni yasang:"),
    ],
    qs=[
        num("Yuqori zanjirni chapdan o‘ngga bajaring. Oxirgi katakka qanday son yoziladi?", "7/3",
            [r"$\frac47+\frac17-\frac27+\frac47=1$.", r"$1+\frac23+\frac23=2\frac13$."],
            76, chain_quote, fig=chains),
        num("Pastki zanjirning oxiridagi katakka qanday son yoziladi?", 9,
            [r"Birinchi uch natija $6\frac26$, $4\frac16$ va 3.", r"$3+3\frac12+2\frac12=9$."],
            76, chain_quote, fig=chains),
        ch("68 m va 680 cm orasiga qaysi belgi tushadi?", ["$>$", "$<$", "$=$"],
           r"68 m = 6 800 cm. $6800>680$.", 76, "Kattaliklarni taqqoslang.", fig=comparisons),
        num("O‘rtadagi katakli shaklning qanday qismi bo‘yalgan? Kasrni yozing.", "1/2",
            r"Har qatorda 2 ta bo‘yalgan katak bor. Jami 20 katakdan 10 tasi bo‘yalgan. $\frac{10}{20}=\frac12$.",
            76, "Rasmning qanday qismi bo‘yalgan?", fig=grids),
        num(r"To‘g‘ri burchakning $\frac76$ qismi necha gradus?", 105,
            r"$90\div6\times7=105$.", 78, "Gradus o‘lchovi quyidagicha bo‘lgan burchaklarni yasang:"),
        num("Mukofotlar sxemasida jami nechta buyum bor?", 140,
            [r"Telefon $80\div2=40$ ta. Planshet $80\div4=20$ ta.",
             r"Jami $40+80+20=140$."], 78, "Dasturlash tanlovining barcha ishtirokchilariga mukofotlar topshirildi.", fig=prizes),
        ch("1 dan boshlab, 2 ga ko‘paytirish va raqamlar o‘rnini almashtirish bilan 29 hosil qilish mumkinmi?",
           ["Ha, 92 ning raqamlarini almashtiramiz.", "Yo‘q, har bir natija juft qoladi.", "Yo‘q, faqat raqamlar soni o‘zgaradi."],
           ["1, 2, 4, 8, 16, 32 ketma-ketligini tuzing. 32 ni 23 ga aylantiring.",
            "23 ni ikki marta ikkiga ko‘paytiring. 92 chiqadi. Raqamlarini almashtirsangiz, 29 bo‘ladi."],
           78, "1 sonidan shunday amallar yordamida 29 sonini hosil qilish mumkinmi?"),
        ch("Ifodani hisoblang. Kalitda 21 o‘rniga 20 ni I deb o‘qing. Natijalardan qaysi so‘z chiqadi?",
           ["ALGORITM", "ALGORIMT", "ALOGRTIM"],
           ["Qavslarda 72 A, 168 L va 41 G.", "Keyingi natijalar 672 O, 224 R, 20 I, 204 T va 1776 M."],
           78, "Bu yerda qanday so‘z yashiringan?", fig=code),
    ],
)

figures = pictures(
    (79, "yelkanli-kema", (515, 109, 842, 297)),
    (79, "hayvonlar-toplamlari", (140, 403, 797, 623)),
    (79, "doira-ulushlari", (144, 744, 815, 846)),
)
sail, animals, sectors = [f["id"] for f in figures]
fraction_quote = "Doiraning qanday ulushi bo‘yalganini aniqlang."
lesson(
    "To‘liq aylanishning ulushlari",
    figures=figures,
    cards=[
        card("Markazdagi burchak", "Aylana markazidan ikkita radius o‘tkazing. Radiuslar orasidagi burchakni transportir bilan o‘lchash mumkin.",
             79, "Markazdan ikkita: OA va OB radiuslar o‘tkazing.", figs=[sectors, sail]),
        card("To‘plamlar kesishmasi", "Ikki to‘plamning ustma-ust tushgan qismida ikkalasiga ham kiradigan hayvonlar turadi.",
             79, "A n В to‘plam elementlari-chi?", fig=animals),
    ],
    examples=[
        ex("Kema qachon yetib boradi?", "Kema 28-aprel, yakshanba kuni 16:00 da yo‘lga chiqadi. Yo‘l 294 soat. Bir xil soat bo‘yicha qachon yetib boradi?",
           [r"$294=12\times24+6$. Bu 12 sutka 6 soat.", "12 sutkadan keyin 10-may, juma bo‘ladi.",
            "16:00 ga 6 soat qo‘shing. 22:00 bo‘ladi."],
           "10-may, juma, 22:00", 80, "Kema 294 soat yo‘lda bo‘ladi."),
    ],
    qs=[
        ch("Ikki to‘plamning umumiy qismida qaysi hayvonlar bor?",
           ["Delfin va kit", "Akula va skat", "Fil va kiyik"], "Delfin bilan kit ikki oval kesishgan joyda turibdi.",
           79, "A n В to‘plam elementlari-chi?", fig=animals),
        num("Chapdan uchinchi doiraning qancha qismi bo‘yalgan? Kasrni yozing.", "1/6",
            r"Doira 6 ta teng bo‘lakka ajratilgan. Ulardan bittasi bo‘yalgan. $\frac16$.", 79, fraction_quote, fig=sectors),
        num("Eng o‘ngdagi doiraning qancha qismi bo‘yalgan? Kasrni yozing.", "1/9",
            r"Doira 9 ta teng bo‘lakka ajratilgan. Ulardan bittasi bo‘yalgan. $\frac19$.", 79, fraction_quote, fig=sectors),
        num("2 520 sekund necha minut?", 42, r"$2520\div60=42$.", 80, "2520 sekundda, 660 sekundda, 5 soatda necha minut bor?"),
        num("Kabisa yilining fevral oyida necha soat bor?", 696,
            [r"Fevralda 29 kun bor.", r"$29\times24=696$ soat."], 80, "Kabisa yilining fevral oyida necha soat bor?"),
        num("Kemada 420 yo‘lovchi va 42 ekipaj a’zosi bor. Har qayiqqa 30 kishi sig‘adi. Eng kamida nechta qayiq kerak?", 16,
            [r"Jami $420+42=462$ kishi.", r"15 qayiq 450 kishiga yetadi. Qolgan 12 kishi uchun yana bitta qayiq kerak."],
            80, "Qutqaruv qayig‘iga 30 kishi sig‘adi."),
        num(r"$\left(7\frac15-x\right)-2\frac35=2\frac15$. $x$ ni toping.", "12/5",
            [r"$7\frac15-x=2\frac15+2\frac35=4\frac45$.", r"$x=7\frac15-4\frac45=2\frac25$."],
            80, "Tenglamalarni yeching."),
    ],
)
raise SystemExit(finish())
