"""Matematika 4-sinf, 3-qism. 107-mavzu, PDF 113–114."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p3", 19, "Massaning o‘nli ulushlar ko‘rinishida yozilishi",
      "grade4/g4p3-ch19-massaning-onli-ulushlari.json", first=38)

farm = picture(113, "uy-xojaligi", (505, 105, 827, 293))
produce = picture(113, "mahsulot-massalari", (211, 364, 729, 529))
greenhouse = picture(114, "issiqxona-rejasi", (488, 367, 802, 599))
unit_quote = "1 t = 1000 kg 1 q = 100 kg 1 kg = 1000 g"
lesson(
    "Massani o‘nli ulushlarda yozish",
    figures=[farm, produce, greenhouse],
    cards=[
        card("Grammdan kilogrammga", "1 kg 1 000 g ga teng. 1 g mingdan bir kilogramm, ya’ni 0,001 kg.",
             113, unit_quote, fig=produce["id"]),
        card("Kilogrammdan tonna va sentnerga", "1 kg tonnaning mingdan bir qismi va sentnerning yuzdan bir qismi.",
             113, unit_quote, fig=farm["id"]),
    ],
    examples=[
        ex("Piyoz qoplari", "40 ta qopga 12 kg dan piyoz solindi. Har qopga 15 kg dan solinsa, nechta qop tejaladi?",
           [r"Jami piyoz $40\times12=480$ kg.", r"Yangi qoplar soni $480\div15=32$ ta.",
            "$40-32=8$ ta qop tejaladi."], "8 ta qop", 114, "nechta qopni tejash mumkin"),
    ],
    qs=[
        ch("Rasmdagi mahsulotlarning massasini chapdan o‘ngga so‘z bilan o‘qing.",
           ["Besh butun o‘ndan olti, bir butun o‘ndan ikki, to‘rt butun o‘ndan yetti",
            "Besh butun o‘ndan olti, bir butun o‘ndan ikki, to‘rt butun o‘ndan olti",
            "Olti butun o‘ndan besh, bir butun o‘ndan ikki, to‘rt butun o‘ndan yetti"],
           ["Verguldan oldingi qism butun kilogrammni, keyingi raqam kilogrammning o‘ndan bir ulushlarini bildiradi.",
            "Chapdan 5,6 kg, 1,2 kg va 4,7 kg yozilgan."], 113,
           "Har bir mahsulotning massasini o‘qing.", fig=produce["id"]),
        num("278 g ni kilogrammda yozing.", "0,278",
            [r"$278$ g $=\frac{278}{1000}$ kg $=0{,}278$ kg."], 113, "kilogrammlarda: 278 g, 305 g"),
        num("7 sentner 43 kg ni sentnerda yozing.", "7,43",
            [r"43 kg $\frac{43}{100}$ sentner.", "$7+0{,}43=7{,}43$ sentner."],
            113, "sentnerlarda: 7 q 43 kg, 2 q 39 kg"),
        num("4 t 259 kg ni tonnada yozing.", "4,259",
            [r"259 kg $\frac{259}{1000}$ tonna.", "$4+0{,}259=4{,}259$ t."], 113, "tonnalarda: 553 kg, 4 t 259 kg."),
        num("8,1 sentnerdan 3,5 sentner ayirildi. Qancha sentner qoldi?", "4,6",
            [r"$8{,}1=7\frac{11}{10}$.", r"$7\frac{11}{10}-3\frac5{10}=4\frac6{10}=4{,}6$."],
            113, "Oddiy kasrga o‘tkazib, hisoblang."),
        ch("245 kg bodringni joylash uchun har biri 25 kg sig‘diradigan olti yashik yetadimi?",
           ["Yo‘q, 95 kg joylashmay qoladi.", "Ha, hammasi olti yashikka sig‘adi.", "Yo‘q, faqat 25 kg joylashmay qoladi."],
           [r"Olti yashikka $6\times25=150$ kg sig‘adi.", "$245-150=95$ kg bodring ortib qoladi."],
           114, "25 kg bodring sig‘adigan 6 ta yashik yetadimi?"),
        num("Chizmadagi issiqxonaning yuzi nechta katakka teng?", "48",
            [r"Chap to‘rtburchak $4\times8=32$ katak. O‘rta to‘rtburchak $2\times4=8$ katak.",
             r"O‘ng uchburchak $4\times4\div2=8$ katak. $32+8+8=48$."],
            114, "Uning yuzini katakchalarda va kvadrat santimetrlarda hisoblang.",
            fig=greenhouse["id"]),
        ch("Soat 17:13 ni ko‘rsatmoqda. Soat va daqiqaning yig‘indisi yana 30 bo‘ladigan eng yaqin vaqtni toping.",
           ["18:12", "18:13", "19:11"],
           ["17 soatda yig‘indi 30 bo‘lgan payt 17:13 edi. Keyingi soat 18.",
            "$30-18=12$. Keyingi mos vaqt 18:12."],
           114, "Soat va minutlar yig‘indisi yana xuddi shunday"),
        num("5 t 445 kg ni tonnada yozing.", "5,445",
            ["445 kg 0,445 t. $5+0{,}445=5{,}445$ t."], 114, "tonnalarda: 124 kg, 5 t 445 kg."),
    ],
)

raise SystemExit(finish())
