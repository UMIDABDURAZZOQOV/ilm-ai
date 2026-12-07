"""Matematika 4-sinf, 4-qism. Uchta takrorlash darsi, PDF 85–90."""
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


start("math-uz-g4-p4", 15, "Takrorlash", "grade4/g4p4-ch15-takrorlash.json", first=29)
figures = pictures(
    (85, "aeroportdagi-samolyotlar", (498, 114, 827, 305)),
    (85, "aeroportlar-jadvali", (104, 401, 811, 586)),
    (85, "introskop-kodi", (88, 729, 815, 943)),
)
planes, airports, cipher = [f["id"] for f in figures]
traffic_quote = "imkoniyati 1000 kishi/soat."
lesson(
    "Takrorlash: aeroportlar",
    figures=figures,
    cards=[
        card("Amallar tartibi", "Qavs ichini avval hisoblang. Keyin ko‘paytirish yoki bo‘lishni, so‘ng qo‘shish yoki ayirishni bajaring.",
             85, "Maydoni bo‘yicha dunyodagi eng katta aeroport qaysi?", fig=airports),
        card("Soatlik miqdor", "Aeroportda bir soatda 1 000 kishi tekshiruvdan o‘tishi mumkin. Bir necha soat uchun 1 000 ni soatlar soniga ko‘paytiring.",
             85, traffic_quote, fig=planes),
    ],
    examples=[
        ex("Uchish-qo‘nish yo‘lagi", "Yo‘lakning bo‘yi 3 905 m, eni 60 m. Har kvadrat metriga 25 kg asfalt ketadi. Jami qancha asfalt kerak?",
           [r"Yo‘lak yuzi $3905\times60=234300$ m².", r"Asfalt $234300\times25=5857500$ kg."],
           "5 857 500 kg", 86, "Yo‘lakning har bir kvadrat metriga 25 kg asfalt sarflandi."),
    ],
    qs=[
        ch("Aeroportlar ostidagi ifodalarni hisoblang. Eng katta natija qaysi aeroportniki?",
           ["Qirol Fahd aeroporti", "Denver aeroporti", "Istanbul aeroporti"],
           ["Chapdan o‘ngga 776, 136 va 77 chiqadi. Eng kattasi 776."],
           85, "Maydoni bo‘yicha dunyodagi eng katta aeroport qaysi?", fig=airports),
        ch("Ifodalarni hisoblang. Pastdagi sonlarga mos harflarni o‘qing. Asbobning nomi qanday?",
           ["INTROSKOP", "INTORSKOP", "INTROKSOP"],
           "2 497 I, 5 747 N, 8 427 T, 4 215 R, 28 O, 602 S, 15 296 K, 28 O, 49 140 P.",
           85, "U yo‘lovchilarning yukidagi xavfli moddalarni topishga yordam beradi.", fig=cipher),
        num("Aeroport soatiga 1 000 kishini tekshira oladi. Bir haftada necha kishini tekshira oladi?", 168000,
            [r"Bir hafta $7\times24=168$ soat.", r"$168\times1000=168000$."], 85,
            "Aeroport bir sutkada, bir haftada, bir oyda"),
        num(r"Aeroportda 11 512 xodim bor. Ularning $\frac18$ qismi yozda, yarmi qishda, 25 foizi kuzda tug‘ilgan. Bahorda tug‘ilganlar nechta?", 1439,
            [r"Qish $\frac48$, kuz $\frac28$, yoz $\frac18$.", r"Bahorga $\frac18$ qoldi. $11512\div8=1439$."],
            86, "Bahorda aeroport xodimlarining necha nafariga tabriknoma yoziladi?"),
        num(r"$(1042+x)\div12=95$. $x$ ni toping.", 98,
            [r"$1042+x=95\times12=1140$.", r"$x=1140-1042=98$."], 86, "Tenglamalarni yeching."),
        num("32 ta samolyotning har biri 3 kunda 2 marta uchadi. 30 kunlik aprelda barcha samolyotlar jami necha marta uchadi?", 640,
            [r"Bitta samolyot $30\div3\times2=20$ marta uchadi.", r"Jami $32\times20=640$ marta."],
            86, "aprel oyida jami necha marta parvoz qiladi?"),
        num("Aeroport to‘rt oyda 2 419 700 yo‘lovchiga xizmat ko‘rsatdi. O‘rtacha bir oyda nechta yo‘lovchi bo‘lgan?", 604925,
            r"$2419700\div4=604925$.", 86, "Aeroport bu yil har oyda o‘rtacha necha nafar yo‘lovchiga"),
    ],
)

figures = pictures(
    (87, "bolalar-bilan-sayohat", (501, 108, 832, 296)),
    (87, "qol-yuki-jadvali", (117, 418, 792, 636)),
    (88, "aravacha-va-orindiq-olchamlari", (57, 262, 780, 477)),
    (88, "boyalgan-kasrlar", (95, 551, 563, 687)),
    (88, "boyalgan-uchburchak", (563, 526, 784, 700)),
)
photo, luggage, dimensions, fractions, triangle_fraction = [f["id"] for f in figures]
choice_quote = "Ularning massasi qancha bo‘ladi?"
frac_quote = "Noto‘g‘ri kasrni aralash kasr ko‘rinishida yozing"
lesson(
    "Takrorlash: qo‘l yuki va chiptalar",
    figures=figures,
    cards=[
        card("Yuk massasini topish", "Buyumlar massasini bir xil birlikda yozing. Massalarni qo‘shing va 5 kg bilan taqqoslang.",
             87, "11 yoshgacha bo‘lgan bolalar uchun qo‘l yuki 5 kg deb belgilangan.", figs=[photo, luggage]),
        card("Noto‘g‘ri kasrdan aralash kasrga", "Suratni maxrajga bo‘ling. Bo‘linma butun qism, qoldiq esa kasrning surati bo‘ladi.",
             88, frac_quote, fig=triangle_fraction),
    ],
    examples=[
        ex("Ona va bola chiptasi", "Onaning chiptasi 1 178 000 so‘m. Besh yoshli bolaning chiptasi shuning yarmi. Jami qancha to‘lashadi?",
           [r"Bolaga $1178000\div2=589000$ so‘m.", r"Jami $1178000+589000=1767000$ so‘m."],
           "1 767 000 so‘m", 87, "Bolalar chiptasining narxi kattalar chiptasi narxining yarmiga teng"),
    ],
    qs=[
        ch("Jadvalga qarang. Qaysi uchta buyum birga 5 kg dan oshmaydi?",
           ["Termos, kitob, planshet", "Kurtka, adyol, kitob", "Kurtka, chambarak, planshet"],
           r"Termos, kitob va planshet $1280+560+1980=3820$ g. Bu 5 kg dan kam.",
           87, choice_quote, fig=luggage),
        num("Kurtka va termos birga necha gramm?", 4930, r"$3650+1280=4930$ g.", 87, choice_quote, fig=luggage),
        ch("22 ning barcha bo‘luvchilarini tanlang.",
           ["1, 2, 11, 22", "1, 2, 4, 11, 22", "1, 11, 22"],
           r"$1\times22=22$ va $2\times11=22$. Barcha bo‘luvchilar shu juftliklarda.",
           87, "12, 59, 60 sonlarining barcha bo‘luvchilarini toping."),
        ch("Uchta o‘lchami yig‘indisi 115 cm dan oshmaydigan buyumni tanlang.",
           ["Bolalar aravachasi", "Avtoo‘rindiq", "Yo‘lbeshik"],
           ["O‘lchamlarni qo‘shing. Aravacha 114 cm, avtoo‘rindiq 165 cm va yo‘lbeshik 154 cm."],
           88, "yig‘indisi 115 cm dan oshmasligi kerak.", fig=dimensions),
        num("Qizil shaklning bo‘yalgan qismini kasrda yozing.", "3/7",
            r"7 ta olti burchakdan 3 tasi bo‘yalgan. $\frac37$.", 88, "Kasr ko‘rinishida yozing.", fig=fractions),
        num(r"$\frac{67}{13}$ ni aralash kasrda yozing.", "5 2/13",
            r"$67=13\times5+2$. Aralash kasr $5\frac2{13}$.", 88, frac_quote),
        num(r"Kattalar chiptasi 976 000 so‘m. 11 yoshli bolaniki shu narxning $\frac{75}{100}$ qismi, 18 oylik bolaniki $\frac1{10}$ qismi. Ikki katta va ikki bola uchun jami necha so‘m kerak?", 2781600,
            [r"Kattalar uchun $976000\times2=1952000$ so‘m.",
             "Bolalar uchun 732 000 va 97 600 so‘m.", r"$1952000+732000+97600=2781600$."],
            88, "11 yoshli o‘g‘li va 18 oylik qizchasi bo‘lgan ota va ona"),
    ],
)

figures = pictures(
    (89, "oilaviy-sayohat", (505, 108, 835, 296)),
    (89, "valutalar-jadvali", (170, 463, 720, 739)),
    (89, "teatr-uchun-pul", (198, 869, 734, 960)),
    (89, "kiyim-tikish-xarajatlari-jadvali", (119, 959, 795, 1136)),
    (90, "gulqogoz-yopishtiriladigan-xona", (487, 619, 785, 879)),
)
photo, rates, money, supplies, room = [f["id"] for f in figures]
lesson(
    "Takrorlash: sayohat va xarajat",
    figures=figures,
    cards=[
        card("Jadval bo‘yicha valuta hisoblash", "Har bir pul birligini jadvaldagi qiymatiga ko‘paytiring. Keyin natijalarni qo‘shing.",
             89, "Valuta ayirboshlash shoxobchasida", figs=[rates, photo]),
        card("Xaridning narxi", "Har bir narxni miqdoriga ko‘paytiring. Natijalarni qo‘shib, jami xarajatni toping.",
             89, "Teatr to‘garagida spektakl uchun 8 ta kiyim tikish kerak.", figs=[supplies, money]),
    ],
    examples=[
        ex("Dam olish uyida bo‘sh joy", "Uchta binoning har biri ikki qavatli. Har qavatda oltita ikki kishilik xona bor. 50 sayyohdan keyin nechta bo‘sh joy qoladi?",
           [r"Jami $3\times2\times6\times2=72$ joy.", r"$72-50=22$ joy qoladi."],
           "22 joy", 90, "Dam olish uyiga avtobusda 50 nafar sayyoh keldi."),
    ],
    qs=[
        num("Jadval bo‘yicha 130 dollar va 60 yevroga jami necha mahalliy pul birligi beriladi?", 29740,
            [r"$130\times154=20020$.", r"$60\times162=9720$. Jami $20020+9720=29740$."],
            89, "130 dollar va 60 yevro pulingiz bor.", fig=rates),
        num("Kiyim tikish uchun kerakli to‘rtta xarid jadvalda berilgan. Jami necha so‘m kerak?", 65500,
            ["Gazlama 48 000 so‘m, ip 4 000 so‘m, tugma 3 000 so‘m, tasma 10 500 so‘m.",
             r"$48000+4000+3000+10500=65500$."],
            89, "Teatr to‘garagida spektakl uchun 8 ta kiyim tikish kerak.", fig=supplies),
        ch("Avtobus va metro uchun yo‘l haqi har birida 1 600 so‘m. Muzqaymoq 7 000 so‘m. Faqat bog‘ga borish va muzqaymoq uchun qancha pul kerak?",
           ["10 200 so‘m", "8 600 so‘m", "13 400 so‘m"],
           r"Ikki yo‘l haqi $1600\times2=3200$ so‘m. $3200+7000=10200$ so‘m.",
           90, "Agar yo‘l haqi 1 600 so‘m, muzqaymoq narxi 7000 so‘m"),
        num(r"$16+48\div x=40$. $x$ ni toping.", 2,
            [r"$48\div x=40-16=24$.", r"$x=48\div24=2$."], 90, "Tenglamalarni tekshirishlar bilan yeching."),
        num(r"$320\div(52-y)=8$. $y$ ni toping.", 12,
            [r"$52-y=320\div8=40$.", r"$y=52-40=12$."], 90, "Tenglamalarni tekshirishlar bilan yeching."),
        num("Xona devorlaridan 2 m² li deraza va 3 m² li eshik yuzini ayiring. Necha kvadrat metrga gulqog‘oz yopishtiriladi?", 37,
            [r"Devorlar yuzi $2\times(4+3)\times3=42$ m².", r"$42-2-3=37$ m²."],
            90, "Xonada yuzi 2 m2 bo‘lgan deraza va yuzi 3 m2 bo‘lgan eshik bor.", fig=room),
        num("Devorga 37 m² gulqog‘oz kerak. Bir o‘ram 10 m² va 80 000 so‘m turadi. Usta har kvadrat metr uchun 30 000 so‘m oladi. Jami necha so‘m sarflanadi?", 1430000,
            [r"4 ta o‘ram kerak. $4\times80000=320000$ so‘m.",
             r"Usta haqi $37\times30000=1110000$ so‘m. Jami $320000+1110000=1430000$."],
            90, "ota-onangiz jami qancha pul sarflashini hisoblab toping."),
    ],
)
raise SystemExit(finish())
