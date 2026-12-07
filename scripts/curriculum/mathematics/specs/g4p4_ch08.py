"""Matematika 4-sinf, 4-qism. 122–123-mavzular, PDF 44–49."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


start("math-uz-g4-p4", 8, "Doira va silindr", "grade4/g4p4-ch08-silindr.json", first=14)


def pictures(*regions):
    result = []
    for page, name, pixels in regions:
        box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
        result.append(pic(f"matematika-4-p4/p{page:03d}-{name}.webp", page, box, raw=True))
    return result


figures = pictures(
    (44, "suv-quvurlari", (473, 114, 792, 326)),
    (44, "quvurdan-oqayotgan-suv", (646, 354, 804, 473)),
    (44, "quvur-shakllari", (511, 528, 751, 662)),
    (44, "ipdagi-togri-tortburchak", (711, 727, 782, 999)),
    (45, "silindr", (154, 141, 253, 251)),
    (45, "silindrga-oxshash-buyumlar", (144, 376, 823, 511)),
    (45, "silindrning-katakli-asosi", (692, 563, 820, 695)),
    (45, "ayirmalar-jadvali", (114, 951, 813, 1140)),
    (46, "uch-hovuzga-quvurlar", (485, 405, 807, 590)),
    (46, "kilindros-kodi", (139, 726, 622, 805)),
    (46, "ikki-quvur-jadvali", (139, 1035, 746, 1132)),
)
photo, water, pipes, thread, cylinder, objects, grid, differences, pools, code, table = [f["id"] for f in figures]

pipe_quote = "Quvurdan 7 minutda 42 litr suv oqib tushadi."
pool_quote = "Uchala hovuzga jami 2700 I suv kelgan bo‘lsa"
table_quote = "5 soatdan keyin hovuzga qancha suv oqib tushadi?"
lesson(
    "Doira va silindr",
    figures=figures,
    cards=[
        card("Silindr qanday hosil bo‘ladi?",
             "To‘g‘ri to‘rtburchakni bir tomoni atrofida aylantirsangiz, silindr hosil bo‘ladi.",
             45, "aylanishidan hosil bo‘lgan geometrik shakl silindr deb ataladi.",
             figs=[thread, cylinder, photo]),
        card("Silindr asosi",
             "Silindrni asosi bilan qog‘ozga qo‘ying. Asos atrofiga chizilgan chiziq aylana bo‘ladi.",
             45, "silindr asosining atrofi bo‘ylab qalam bilan", figs=[objects, grid]),
    ],
    examples=[
        ex("Hovuzni to‘ldirish", "Quvur 4 soatda 288 litr suv beradi. Shu tezlikda 18 m³ li hovuz necha soatda to‘ladi?",
           [r"Bir soatda $288\div4=72$ litr oqadi.", r"$18$ m³ = 18 000 litr. $18000\div72=250$ soat."],
           "250 soat", 45, "4 soatda quvurdan 288 I suv oqib tushadi."),
    ],
    qs=[
        ch("Rasmdagi qaysi quvur silindrga o‘xshaydi?",
           ["O‘ng chetdagi", "Chap chetdagi", "Chapdan ikkinchisi"],
           "O‘ng chetdagi quvurning kesimi dumaloq.", 44,
           "Bu quvurlardan qaysi biri silindrga o‘xshaydi?", fig=pipes),
        num("Quvurdan 7 minutda 42 litr suv oqadi. 20 minutda necha litr oqadi?", 120,
            [r"Bir minutda $42\div7=6$ litr.", r"$6\times20=120$ litr."], 44, pipe_quote, fig=water),
        num("O‘ng ustunning pastki ayirmasini hisoblang.", 529339,
            [r"Boshlang‘ich ayirma 529 337. Kamayuvchi 1 taga ortgan, ayiriluvchi 1 taga kamaygan.",
             r"Ayirma $529337+2=529339$ bo‘ladi."],
            45, "529337 ekanini bilgan holda, quyidagilarni toping", fig=differences),
        num("Hovuzga 420 litr suv quyildi. So‘ng 760 litr olindi. 1 190 litr suv qoldi. Dastlab necha litr suv bor edi?", 1530,
            [r"Ortga qarab hisoblang. Avval $1190+760=1950$ litr.", r"So‘ng $1950-420=1530$ litr."],
            46, "Dastlab hovuzda qancha suv bo‘lgan?"),
        num(r"Ingichka tarmoqdan suvning $\frac{1}{3}$ qismi, yo‘g‘on tarmoqdan $\frac{2}{3}$ qismi oqadi. Jami 2 700 litr suvdan A hovuziga necha litr tushadi?", 300,
            [r"Chapdagi tarmoqqa $2700\div3=900$ litr keladi.", r"A ga shuning uchdan biri, $900\div3=300$ litr tushadi."],
            46, pool_quote, fig=pools),
        num(r"Ingichka tarmoqdan suvning $\frac{1}{3}$ qismi, yo‘g‘on tarmoqdan $\frac{2}{3}$ qismi oqadi. 2 700 litr suvdan B hovuziga necha litr tushadi?", 1200,
            [r"Chap tarmoqdan $900\div3\times2=600$ litr keladi.", r"O‘ng tarmoqdan $1800\div3=600$ litr keladi. Jami 1 200 litr."],
            46, pool_quote, fig=pools),
        ch("Har bir amal natijasiga mos harfni jadvaldan oling. Qanday so‘z chiqadi?",
           ["O‘Q", "QO‘L", "EL"],
           [r"$5234\times945=4946130$. Bu O‘.", r"$375011+4946130=5321141$. Bu Q."],
           46, "qadimgi yunon tilidagi “kilindros” so‘zidan", fig=code),
        num("I quvur soatiga 100 litr suv beradi. II quvur soatiga undan 10 litr ko‘proq suv beradi. Jadvalning II quvur qatoriga 5 soatlik miqdorni yozing. Necha litr?", 550,
            [r"II quvur bir soatda $100+10=110$ litr suv beradi.", r"$110\times5=550$ litr."],
            46, table_quote, fig=table),
        num("Bir soatda I quvurdan 100 litr, II quvurdan 110 litr suv oqadi. Ikkalasi 5 soatda jami necha litr suv beradi?", 1050,
            [r"Bir soatda $100+110=210$ litr.", r"$210\times5=1050$ litr."], 46, table_quote),
    ],
)

figures = pictures(
    (47, "memor-maketi", (511, 115, 836, 330)),
    (47, "sayyohlar-jadvali", (132, 432, 805, 638)),
    (48, "silindr-yoyilmasi", (150, 208, 684, 381)),
    (48, "ovozlar-sxemasi", (126, 914, 744, 1126)),
    (49, "besh-soat", (145, 152, 813, 275)),
    (49, "rotonda", (601, 613, 831, 806)),
    (49, "rotonda-avvalgi-amallar", (140, 702, 527, 805)),
    (49, "rotonda-sonlar-jadvali", (134, 812, 805, 863)),
    (49, "registon", (560, 915, 830, 1089)),
)
model, tourists, net, votes, clocks, building, operations, numbers, registan = [f["id"] for f in figures]
net_quote = "Silindrning yoyilmasi yon sirt - to‘g‘ri to‘rtburchak va ikki asos - bir xil doiradan iborat."
area_quote = "Bu to‘g‘ri to‘rtburchakning bo‘yi 18 cm, perimetri 60 cm."
lesson(
    "Silindr va uning yoyilmasi",
    figures=figures,
    cards=[
        card("Yoyilmaning qismlari",
             "Silindr yoyilmasida ikkita bir xil doira va bitta to‘g‘ri to‘rtburchak bor. Doiralar asoslar bo‘ladi.",
             48, net_quote, figs=[net, model, building, operations]),
        card("Ip bilan o‘lchash",
             "Ipni aylana ustiga yotqizing. Ortib qolganini kesing. Ip uzunligi aylana uzunligiga teng bo‘ladi.",
             48, "Ipni aylana chizig‘i ustiga ustma-ust joylashtirib chiqib"),
    ],
    examples=[
        ex("Yon sirt yuzi", "Silindr yon sirtining yoyilmasi 18 cm uzunlikdagi to‘g‘ri to‘rtburchak. Perimetri 60 cm. Yon sirtning yuzi qancha?",
           [r"Ikki qo‘shni tomonning yig‘indisi $60\div2=30$ cm.", r"Eni $30-18=12$ cm. Yuzi $18\times12=216$ cm²."],
           "216 cm²", 48, area_quote, fig=net),
    ],
    qs=[
        num("7-sentabr kuni Piza minorasiga necha nafar sayyoh kelgan?", 295,
            "Minora qatoridan 7.09 ustunini toping. Unda 295 yozilgan.",
            47, "7-sentabr kuni Piza minorasiga necha nafar sayyoh kelgan?", fig=tourists),
        num("Avgustning ikki kunida Kolizeyga jami necha nafar sayyoh kelgan?", 29730,
            r"$16510+13220=29730$.", 47, "Avgustning ikki kunida Kolizeyga necha nafar sayyoh kelgan?", fig=tourists),
        num("Jadvaldagi to‘rt kunda Piza minorasiga kuniga o‘rtacha nechta sayyoh kelgan? Qoldiqni tashlab yuboring.", 311,
            [r"$320+315+317+295=1247$.", "1 247 ni 4 ga bo‘lganda 311 chiqadi va 3 ortadi."],
            47, "Qoldiqni tashlab yuborish mumkin.", fig=tourists),
        ch("Qog‘oz o‘rami, ochiq stakan va plastilin modelidan qaysi biri to‘liq silindrga mos keladi?",
           ["Plastilin modeli", "Ochiq stakan", "Qog‘oz o‘rami"],
           "Plastilin modelida ikkita doira asos ham, yon sirt ham bor.",
           47, "Aziza esa silindrni plastilindan yasadi."),
        num("Sxemadagi uchta taomga jami nechta ovoz berilgan?", 13523,
            [r"Spagetti 2 389 ta. Pitsa $2389\times3=7167$ ta.",
             r"Muzqaymoq $2389+1578=3967$ ta.",
             r"Jami $2389+7167+3967=13523$ ta."],
            48, "Masalani sxema bo‘yicha yeching.", fig=votes),
        ch("Chap chetdagi soat nechani ko‘rsatmoqda?",
           ["12:15", "03:00", "12:30"], "Uzun mil 3 da. Bu 15 minut. Kalta mil 12 dan sal o‘tgan.",
           49, "Bu soatlar qaysi vaqtni ko‘rsatmoqda?", fig=clocks),
        num("1 dan keyin 30 ta nol yozilgan sondan 27 ni ayiring. Natijadagi raqamlar yig‘indisi nechaga teng?", 262,
            [r"Natija 28 ta 9 dan va oxirida 73 dan iborat.", r"$28\times9+7+3=262$."],
            49, "100 ... 0 (30 ta nol) sonidan 27 soni ayirildi."),
        ch(r"$623+347$ (A), $700-187$ (O), $903-335$ (D), $78\times9$ (R), $2784\div3$ (N), $832\div4$ (T). Jadval bo‘yicha qanday so‘z chiqadi?",
           ["ROTONDA", "ROTODNA", "ROTONAD"],
           ["702 R, 513 O, 208 T, 513 O, 928 N, 568 D, 970 A."],
           49, "gumbaz ishlangan me‘moriy inshoot qanday ataladi?", fig=numbers),
        num("Sayyohlar Ulug‘bek madrasasida 105 minut bo‘ldilar. Sherdorda 15 minut ko‘proq, Tillakorida Sherdordan 20 minut ko‘proq bo‘ldilar. Jami necha minut?", 365,
            [r"Sherdorda $105+15=120$ minut. Tillakorida $120+20=140$ minut.", r"$105+120+140=365$ minut."],
            49, "Sayyohlar Registon maydonida qancha vaqt bo‘lishgan?", fig=registan),
    ],
)
raise SystemExit(finish())
