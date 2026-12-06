"""Matematika 4-sinf, 3-qism. 94–95-mavzular, PDF 73–78."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p3", 11, "Birdan ayirish",
      "grade4/g4p3-ch11-birdan-ayirish.json", first=24)

pottery = picture(73, "kulol", (512, 94, 827, 273))
clay = picture(73, "loy-bolaklari", (611, 365, 768, 432))
plates = picture(73, "laganlar", (576, 437, 802, 537))
six_tiles = picture(73, "oltita-ulush", (177, 650, 380, 753))
eight_tiles = picture(73, "sakkizta-ulush", (551, 635, 702, 753))
pots = picture(74, "idishlar-sxemasi", (226, 339, 625, 459))
terracotta = picture(74, "terrakota-son-kodi", (227, 695, 614, 739))
porcelain = picture(74, "farfor-kaliti", (127, 782, 693, 894))
net = picture(75, "lagan-qutisi-yoyilmasi", (676, 214, 799, 423))
subtract_quote = "Birdan kasrni ayirish uchun birni maxraji ayriluvchining maxraji bilan bir xil"
code_quote = "Hisoblang. Yashirilgan so‘zlarni toping."
lesson(
    "Birdan ayirish: kulol",
    figures=[pottery, clay, plates, six_tiles, eight_tiles, pots, terracotta, porcelain, net],
    cards=[
        card("Bir butun", r"Bir butunni teng ulushlarga bo‘ling. Masalan, 7 ta yettidan bir ulush $\frac77=1$ bo‘ladi.",
             73, "Birni maxraji va surati bir xil bo‘lgan kasr ko‘rinishida", fig=pottery["id"]),
        card("Butundan kasrni ayiring",
             r"Bir butunni ayriluvchi bilan bir xil maxrajda yozing. Masalan, $1-\frac26=\frac66-\frac26=\frac46$.",
             73, subtract_quote, figs=[six_tiles["id"], eight_tiles["id"]]),
    ],
    examples=[
        ex("Qutining qog‘ozi", "36 cm tomonli lagan qutisining balandligi 5 cm. Yoyilmaga qarang. Qutiga necha kvadrat santimetr qog‘oz kerak?",
           [r"Ikki kvadratning yuzi $2\times36\times36=2592$ cm².",
            r"To‘rtta yon yoqning yuzi $4\times36\times5=720$ cm².", "$2592+720=3312$ cm²."],
           "3 312 cm²", 75, "Yoyilma yordamida bu quti tayyorlanadigan", fig=net["id"]),
    ],
    qs=[
        num("Loy 7 ta teng bo‘lakka bo‘lindi. Kulol bitta bo‘lakni oldi. Loyning qanday qismi qoldi?",
            "6/7", [r"Bir butun $\frac77$. Kulol $\frac17$ qismini oldi.", r"$\frac77-\frac17=\frac67$."],
            73, "Loyning qanday qismi qoldi?", fig=clay["id"]),
        num(r"Laganlarning $\frac38$ qismi sotildi. Laganlarning qanday qismi qoldi?",
            "5/8", [r"Barcha laganlar $\frac88$.", r"$\frac88-\frac38=\frac58$."],
            73, "Javonning tokchalarida laganlar turibdi.", fig=plates["id"]),
        num(r"$1-\frac{61}{95}=?$", "34/95",
            [r"Birni $\frac{95}{95}$ ko‘rinishida yozing.", r"$\frac{95-61}{95}=\frac{34}{95}$."],
            73, "3. Hisoblang."),
        num("Sxemadagi ko‘zalar barcha idishlarning qanday qismini tashkil qiladi?", "6/15",
            [r"Lagan va choynaklar $\frac4{15}+\frac5{15}=\frac9{15}$.",
             r"Ko‘zalar $\frac{15}{15}-\frac9{15}=\frac6{15}$."],
            74, "Sxema bo‘yicha masala tuzing va uni yeching.", fig=pots["id"]),
        ch(r"Kodni toping. A — 56 ning $\frac78$ qismi, O — 60 ning $\frac5{12}$ qismi, E — 81 ning $\frac39$ qismi. R — 126 ning $\frac4{18}$ qismi, K — 36 ning $\frac46$ qismi, T — 33 ning $\frac3{11}$ qismi. Jadvaldagi sonlarga mos harflarni o‘qing.",
           ["TERRAKOTA", "TERRATOKA", "TERAKROTA"],
           ["A = 49, O = 25, E = 27, R = 28, K = 24, T = 9.",
            "Jadval tartibida T, E, R, R, A, K, O, T, A chiqadi."],
           74, code_quote, fig=terracotta["id"]),
        ch("Ifodani hisoblang. Har bir amal natijasiga mos harfni oling. Qanday so‘z chiqadi?",
           ["FARFOR", "FARROF", "FORFAR"],
           [r"$25200\div7=3600$ → F, $3600+42400=46000$ → A, $46000\div8=5750$ → R.",
            r"$20475\div9=2275$ → F, $5750-2275=3475$ → O, $3475+4=3479$ → R."],
           74, code_quote, fig=porcelain["id"]),
        ch("Kulol ko‘zalarni shu tartibda belgilaydi. Qizil, ko‘k, qora, yashil va yana qizil. 60- va 150-ko‘zalar qanday rangda?",
           ["Yashil va ko‘k", "Ko‘k va yashil", "Yashil va qora"],
           [r"Ranglar har 4 ta ko‘zadan keyin takrorlanadi. $60\div4=15$, shuning uchun 60-ko‘za yashil.",
            "150 soni 4 ga bo‘linganda qoldiq 2. Ikkinchi rang ko‘k."],
           75, "Oltmishinchi ko‘zaning tagiga qaysi rangda belgi qo‘yiladi?"),
        num(r"Kulolga 40 kg loy keldi. Birinchi kuni $\frac7{20}$ qismini, ikkinchi kuni bundan $\frac1{20}$ qism ko‘p ishlatdi. Necha kilogramm loy qoldi?",
            "10", [r"Ikkinchi kuni $\frac8{20}$ qism ishlatildi. Qolgan qism $\frac{20-7-8}{20}=\frac5{20}$.",
                   r"$40\div20\times5=10$ kg."], 75, "necha kilogramm loy qolgan?"),
        num(r"$1-t=\frac{170}{180}-\frac{65}{180}$. $t$ ni toping.", "75/180",
            [r"O‘ng tomon $\frac{105}{180}$.", r"$t=\frac{180-105}{180}=\frac{75}{180}$."],
            75, "Tenglamalarni tekshirishlar bilan yeching."),
    ],
)

carpenter = picture(76, "duradgor", (499, 104, 825, 289))
chains = picture(76, "ayirish-zanjirlari", (128, 391, 778, 592))
wood = picture(77, "taxta-sxemasi", (248, 310, 661, 458))
barrels = picture(77, "bochka-sxemasi", (253, 932, 666, 1081))
work = picture(78, "ish-jadvali", (218, 201, 622, 329))
chain_quote = "Amallarni zanjir bo‘ylab bajaring."
work_quote = "Ifoda tuzing va noma‘lum kattalikni toping."
lesson(
    "Birdan ayirish: duradgor",
    figures=[carpenter, chains, wood, barrels, work],
    cards=[
        card("Butun ichidagi ulushlar",
             r"Duradgor 14 ta stul yasadi. 3 ta qizil stul jami stullarning $\frac3{14}$ qismini tashkil qiladi.",
             76, "Duradgor shakli va kattaligi bir xil bo‘lgan 14 ta stul yasadi.", fig=carpenter["id"]),
        card("Ulushdan butunni toping", r"Ishlatilgan 8 m² taxta zaxiraning $\frac15$ qismi. Butun zaxira shunday 5 ta ulushdan iborat.",
             77, "Duradgor buyurtmani yasash uchun 8 m2 taxta ishlatgan.", fig=wood["id"]),
    ],
    examples=[
        ex("Omborda qolgan taxta", r"8 m² taxta butun zaxiraning $\frac15$ qismi edi. Qancha taxta qoldi?",
           [r"Dastlab $8\times5=40$ m² taxta bor edi.", "$40-8=32$ m² qoldi."], "32 m²",
           77, "Omborda necha kvadrat metr yog‘och qoldi?", fig=wood["id"]),
    ],
    qs=[
        ch("Yuqoridagi zanjirning bo‘sh shakllariga qaysi sonlar ketma-ket yoziladi?",
           [r"$1$, $\frac37$, $0$, $\frac59$, $1\frac49$",
            r"$1$, $\frac47$, $\frac17$, $\frac59$, $1\frac49$",
            r"$1$, $\frac37$, $0$, $\frac59$, $\frac89$"],
           [r"$\frac36+\frac36=1$. $1-\frac47=\frac37$. $\frac37-\frac37=0$.",
            r"$0+\frac59=\frac59$. $\frac59+\frac89=\frac{13}9=1\frac49$."],
           76, chain_quote, fig=chains["id"]),
        ch("Pastdagi zanjirning bo‘sh shakllariga qaysi sonlar ketma-ket yoziladi?",
           [r"$3\frac57$, $1\frac47$, $6$, $7\frac12$, $13$",
            r"$3\frac57$, $1\frac67$, $6\frac27$, $7\frac12$, $13$",
            r"$3\frac57$, $1\frac47$, $6$, $7\frac12$, $12$"],
           [r"$3\frac27+\frac37=3\frac57$. $3\frac57-2\frac17=1\frac47$.",
            r"$1\frac47+4\frac37=6$. $6+1\frac12=7\frac12$. $7\frac12+5\frac12=13$."],
           76, chain_quote, fig=chains["id"]),
        num("14 ta stulning 3 tasi qizil, 4 tasi kulrang. Qolgan oq stullar hammasining qanday qismi?",
            "1/2", ["Oq stullar $14-3-4=7$ ta.", r"$\frac7{14}=\frac12$."],
            76, "oq stullar jami stullarning qanday qismini tashkil qiladi"),
        num(r"Duradgor 6 ta o‘rindiq yasadi. Bu buyurtmaning $\frac17$ qismi. Jami nechta o‘rindiq buyurtma qilingan?",
            "42", [r"Har bir ulushda 6 tadan o‘rindiq bor.", r"$6\times7=42$."],
            77, "Duradgor jami nechta o‘rindiq yasashga buyurtma olgan?"),
        num("Sxemaga qarang. Usta buyurtma bo‘yicha jami nechta bochka yasashi kerak?",
            "72", [r"Ikki ulush 48 ta. Bir ulush $48\div2=24$ ta.", r"Uch ulush $24\times3=72$ ta."],
            77, "yasashga buyurtma olgan?", fig=barrels["id"]),
        ch("Jadvaldagi bo‘sh kataklarni yuqoridan pastga to‘ldiring.",
           ["8 soat, soatiga 40 dona, 154 ta stul", "8 soat, soatiga 40 dona, 147 ta stul",
            "6 soat, soatiga 40 dona, 154 ta stul"],
           [r"Vaqt $48\div6=8$ soat. Bir soatlik ish $520\div13=40$ dona.",
            r"22 kundagi ish $7\times22=154$ ta stul."], 78, work_quote, fig=work["id"]),
        num("6 kunda duradgor 36 ta partani tuzatdi. Shogirdi undan 24 ta kam tuzatdi. Duradgor bir kunda shogirdidan nechta ko‘p parta tuzatdi?",
            "4", [r"Duradgor bir kunda $36\div6=6$ ta. Shogird bir kunda $(36-24)\div6=2$ ta.",
                  "$6-2=4$ ta ko‘p."], 78, "Duradgor bir kunda shogirdidan nechta ko‘p"),
        num("6 duradgor 20 tangadan oldi. Temirchi yetti kishining o‘rtacha haqidan 3 tanga ko‘p oldi. Temirchi necha tanga oldi?",
            "23 1/2", [r"Temirchi $x$ tanga olgan bo‘lsa, o‘rtacha haq $\frac{120+x}{7}$ tanga.",
                       "$7x=120+x+21$, demak $6x=141$.", r"$x=23\frac12$."],
            78, "Temirchi qancha ish haqi olgan?"),
        num(r"Usta 18 ta eshikni bo‘yadi. Bu barcha eshiklarning $\frac1{12}$ qismi. Nechta eshik bo‘yalmagan?",
            "198", [r"Bo‘yalmagan eshiklar 11 ta ulushni tashkil qiladi.", r"$18\times11=198$."],
            78, "Usta yana nechta eshikni bo‘yashi kerak?"),
    ],
)

raise SystemExit(finish())
