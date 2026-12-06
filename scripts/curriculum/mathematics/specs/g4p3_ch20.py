"""Matematika 4-sinf, 3-qism. 108-mavzu va yakuniy dars, PDF 115–118."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p3", 20, "Foiz va yakuniy dars",
      "grade4/g4p3-ch20-foiz-va-yakuniy-dars.json", first=39)

statistics = picture(115, "statistika", (489, 97, 817, 287))
clubs = picture(115, "togaraklar-diagrammasi", (596, 314, 804, 521))
percent_quote = "Sonning yuzdan bir qismi foiz deb ataladi."
lesson(
    "Foiz",
    figures=[statistics, clubs],
    cards=[
        card("Yuzdan bir ulush", r"Bir foiz — yuzdan bir ulush. $\frac1{100}=1\%$.", 115, percent_quote,
             fig=statistics["id"]),
        card("Yarmi va choragi",
             r"Butunning hammasi $100\%$. Uning yarmi $50\%$, choragi $25\%$.",
             116, "400 ning 50 foizini. Bu ifodani sonning yarmi bilan solishtiring.", fig=clubs["id"]),
    ],
    examples=[
        ex("Sport guruhidagi farq", r"Guruhda 100 kishi bor. $20\%$ futbolchi va $25\%$ voleybolchi. Voleybolchilar nechta ko‘p?",
           [r"$100\div100=1$. Demak, $20\%$ 20 kishi, $25\%$ 25 kishi.", "$25-20=5$."],
           "5 kishi", 116, "Voleybolchilar futbolchilardan qancha ko‘p?"),
    ],
    qs=[
        ch("Diagrammada qizil — musiqa, ko‘k — texnika, sariq — sport. Sinfda 24 o‘quvchi bor. Har to‘garakdagi o‘quvchilar sonini shu tartibda tanlang.",
           ["6, 6, 12", "12, 6, 6", "8, 8, 8"],
           [r"Qizil va ko‘k qismlarning har biri chorak. $24\div4=6$.",
            r"Sariq qism yarim. $24\div2=12$."],
           115, "Har bir to‘garakka sinfdan necha nafar o‘quvchi qatnashadi?", fig=clubs["id"]),
        ch("Diagrammada sariq qism sport to‘garagini bildiradi. Bu butun doiraning qanday qismi?",
           [r"$\frac12$", r"$\frac14$", r"$\frac34$"],
           ["Sariq qism doiraning teng ikki bo‘lagidan bittasini egallagan."],
           115, "Bu butun sinfga nisbatan qanday ulushni tashkil etadi?", fig=clubs["id"]),
        num(r"$67\%$ ni maxraji 100 bo‘lgan kasr shaklida yozing.", "67/100",
            [r"$67\%$ — yuzdan 67 ulush. Javob $\frac{67}{100}$."],
            115, "Yuzdan bir ulushlar ko‘rinishida yozing."),
        num(r"$\frac{74}{100}$ necha foiz? Faqat sonni yozing.", "74",
            [r"Yuzdan 74 ulush $74\%$ ga teng."], 115, "Foizlar ko‘rinishida yozing."),
        num(r"400 ning $50\%$ ini toping.", "200",
            [r"$50\%$ — yarim. $400\div2=200$."], 116, "400 ning 50 foizini."),
        num(r"300 kishining $50\%$ i uyida it yoki mushuk boqadi. Bunday odamlar nechta?", "150",
            [r"Odamlarning yarmi it yoki mushuk boqadi. $300\div2=150$."],
            116, "Necha nafar odam uyida it yoki mushuk boqadi?"),
        num(r"2 000 o‘quvchining $25\%$ i boshlang‘ich sinflarda o‘qiydi. Boshlang‘ich sinf o‘quvchilari nechta?",
            "500", [r"$25\%$ — chorak. $2000\div4=500$."],
            116, "Boshlang‘ich sinflarda necha nafar bola o‘qiydi?"),
        num(r"500 cm ning $25\%$ i necha santimetr?", "125",
            [r"$500\div4=125$ cm."], 116, "500 santimetrning 25% ini"),
        ch(r"2 200 o‘quvchi savolga javob berdi. $25\%$ i erta turishni yoqtirmaydi, $25\%$ i juda erta turadi, $50\%$ iga farqi yo‘q. Har guruhda nechtadan o‘quvchi bor?",
           ["550, 550, 1 100", "500, 500, 1 200", "550, 1 100, 550"],
           [r"Chorak $2200\div4=550$. Yarim $2200\div2=1100$.",
            "Birinchi ikki guruhda 550 tadan, uchinchisida 1 100 o‘quvchi bor."],
           116, "javob berganlarning har bir guruhida necha nafardan o‘quvchi bo‘lgan?"),
    ],
)

decimals = picture(117, "onli-kasrlar-kartochkalari", (188, 300, 733, 436))
fractions = picture(117, "aralash-kasrlar-kartochkalari", (188, 494, 734, 630))
careers = picture(118, "kasblar-va-foizlar", (49, 240, 803, 1126))
as_decimal_quote = "O‘nli kasrga aylantiring."
as_fraction_quote = "Aralash kasrga aylantiring."
lesson(
    "Yakuniy dars: o‘nli kasrlar va foizlar",
    figures=[decimals, fractions, careers],
    cards=[
        card("O‘nli kasrni oddiy kasrga aylantiring",
             "Verguldan keyingi raqamlarni suratga yozing. Bitta raqam uchun maxraj 10, ikkita raqam uchun 100.",
             117, as_fraction_quote, figs=[decimals["id"], fractions["id"]]),
        card("Foizni kasrga aylantiring", r"Foiz soni kasrning suratiga yoziladi. Masalan, $70\%=\frac{70}{100}$.",
             118, "Biz foizlar bilan tanishdik.", fig=careers["id"]),
    ],
    examples=[
        ex("Avtomobil yo‘lda", r"Avtomobil tuproq yo‘lda $1\frac23$ soat, shosseda $1\frac13$ soat va shahar ko‘chalarida $1\frac23$ soat yurdi. Jami qancha vaqt yurdi?",
           [r"Dastlabki ikki vaqt $1\frac23+1\frac13=3$ soat.",
            r"Shahardagi vaqtni qo‘shamiz. $3+1\frac23=4\frac23$ soat."],
           r"$4\frac23$ soat", 117, "Avtomobil jami qancha vaqt yurgan?"),
    ],
    qs=[
        ch("Yuqori qatordagi birinchi ikki sonning kasr ko‘rinishini tanlang.",
           [r"$\frac{25}{100}$ va $3\frac4{10}$", r"$\frac{25}{10}$ va $3\frac4{100}$",
            r"$\frac{25}{100}$ va $4\frac3{10}$"],
           [r"$0{,}25$ yuzdan 25. $3{,}4$ uch butun o‘ndan 4."],
           117, as_fraction_quote, fig=decimals["id"]),
        ch("Yuqori qatordagi oxirgi ikki sonning kasr ko‘rinishini tanlang.",
           [r"$4\frac6{10}$ va $\frac1{10}$", r"$4\frac6{100}$ va $\frac1{10}$",
            r"$4\frac6{10}$ va $\frac1{100}$"],
           [r"$4{,}6=4\frac6{10}$. $0{,}1=\frac1{10}$."],
           117, as_fraction_quote, fig=decimals["id"]),
        num("Pastki qatordagi birinchi kasrni o‘nli kasrga aylantiring.", "1,1",
            [r"$1\frac1{10}=1{,}1$."], 117, as_decimal_quote, fig=fractions["id"]),
        num("Pastki qatordagi ikkinchi kasrni o‘nli kasrga aylantiring.", "3,05",
            [r"$3\frac5{100}=3{,}05$."], 117, as_decimal_quote, fig=fractions["id"]),
        num("Pastki qatordagi uchinchi kasrni o‘nli kasrga aylantiring.", "0,82",
            [r"$\frac{82}{100}=0{,}82$."], 117, as_decimal_quote, fig=fractions["id"]),
        num("Pastki qatordagi oxirgi kasrni o‘nli kasrga aylantiring.", "0,04",
            [r"$\frac4{100}=0{,}04$."], 117, as_decimal_quote, fig=fractions["id"]),
        num(r"Viktorinada 60 savol bor. Qizlar savollarning $\frac13$ qismiga, o‘g‘il bolalar $\frac14$ qismiga javob berdi. Nechtasiga javob berilmadi?",
            "25", [r"Qizlar $60\div3=20$ savolga javob berdi. O‘g‘il bolalar $60\div4=15$ savolga javob berdi.",
                   "$60-20-15=25$."], 117, "Qancha savolga javob berilmagan?"),
        ch("Rasmdagi oshpaz va shifokorga mos foizlarni yuzdan ulushlar shaklida yozing. Avval oshpaznikini yozing.",
           [r"$\frac{10}{100}$ va $\frac{60}{100}$", r"$\frac{10}{100}$ va $\frac{70}{100}$",
            r"$\frac1{100}$ va $\frac6{100}$"],
           [r"Oshpazga $10\%$ mos. Bu $\frac{10}{100}$.",
            r"Shifokorga $60\%$ mos. Bu $\frac{60}{100}$."],
           118, "Biz foizlar bilan tanishdik.", fig=careers["id"]),
        num("Kasblar rasmini ko‘ring. Sportchi va o‘qituvchi uchun berilgan foizlarni kasrga aylantirib, ayirmasini yozing.",
            "40/100", [r"Sportchi uchun $\frac{70}{100}$, o‘qituvchi uchun $\frac{30}{100}$.", r"Ayirma $\frac{70-30}{100}=\frac{40}{100}$."],
            118, "Biz foizlar bilan tanishdik.", fig=careers["id"]),
    ],
)

raise SystemExit(finish())
