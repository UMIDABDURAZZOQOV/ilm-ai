"""Matematika 4-sinf, 4-qism. 124–125-mavzular, PDF 50–55."""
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


start("math-uz-g4-p4", 9, "Doira va konus", "grade4/g4p4-ch09-konus.json", first=16)
figures = pictures(
    (50, "taqvim-va-qumsoat", (455, 108, 778, 293)),
    (50, "soatlar-diagrammasi", (119, 441, 750, 814)),
    (51, "ipdagi-uchburchak", (751, 137, 823, 413)),
    (51, "konus", (169, 688, 294, 839)),
    (52, "klepsidra-kodi", (119, 232, 692, 450)),
    (52, "klepsidra-kodining-sonlari", (93, 460, 813, 510)),
    (52, "suvsoat", (696, 141, 821, 332)),
)
photo, chart, thread, cone, cipher, cipher_numbers, water_clock = [f["id"] for f in figures]
cone_rule = "aylanishidan hosil bo‘lgan geometrik shakl konus deb ataladi."
equations = "Tenglamalarni yeching. x ■ 5"
lesson(
    "Doira va konus",
    figures=figures,
    cards=[
        card("Konus qanday hosil bo‘ladi?",
             "To‘g‘ri burchakli uchburchakni to‘g‘ri burchakka tutash tomoni atrofida aylantiring. Konus hosil bo‘ladi.",
             51, cone_rule, figs=[thread, cone]),
        card("So‘rovnoma diagrammasi",
             "Har bir ustun bitta soat turiga tegishli. Ustunning balandligidan nechta kishi shu soatdan foydalana olishini bilasiz.",
             50, "U 30 kishidan javoblar olib, natijalar asosida diagramma tuzdi.",
             figs=[chart, photo, water_clock, cipher_numbers]),
    ],
    examples=[
        ex("Kubdan konusgacha", "Kubning qirrasi 7 cm. Silindr kubdan 17 cm³ katta. Konus hajmi silindr hajmining uchdan biri. Konusning hajmi qancha?",
           [r"Kub $7\times7\times7=343$ cm³.", r"Silindr $343+17=360$ cm³.",
            r"Konus $360\div3=120$ cm³."],
           "120 cm³", 51, "Konusning hajmi silindr hajmining uchdan biriga teng."),
    ],
    qs=[
        ch("Diagrammaga qarang. 30 kishining barchasi qaysi soatdan foydalana oladi?",
           ["Elektron soat", "Mexanik soat", "Quyosh soati"], "Elektron soat ustuni 30 gacha yetgan.",
           50, "So‘rovnomaning barcha ishtirokchilari qanday soatlardan foydalana oladi?", fig=chart),
        num("Diagrammada suvsoatdan foydalana oladiganlar qumsoatdan foydalana oladiganlardan necha nafar ko‘p?", 6,
            [r"Suvsoat 18 kishiga, qumsoat 12 kishiga tanish.", r"$18-12=6$."],
            50, "Qumsoatdan ko‘ra suvsoatdan foydalana oladiganlar soni ko‘proq ekani to‘g‘rimi?", fig=chart),
        num(r"$x\times5-232=288$. Vaqtlar minutlarda berilgan. $x$ necha minut?", 104,
            [r"$x\times5=288+232=520$.", r"$x=520\div5=104$."], 50, equations),
        num(r"$x\div3+155=420$. Vaqtlar minutlarda berilgan. $x$ necha minut?", 795,
            [r"$x\div3=420-155=265$.", r"$x=265\times3=795$."], 50, equations),
        ch("Har bir sonning berilgan qismini toping. 1 575, 3 120, 4 300, 6 228, 7 910, 4 768, 1 008, 9 720, 3 867 tartibida harflarni o‘qing. Qanday so‘z chiqadi?",
           ["KLEPSIDRA", "KLEPSIRDA", "KLESIPDRA"],
           ["1575 K, 3120 L, 4300 E, 6228 P, 7910 S, 4768 I, 1008 D, 9720 R, 3867 A."],
           52, "Ifodalar qiymatini qulay usul bilan toping.", fig=cipher),
        num("Birinchi quvur soatiga 170 litr, ikkinchisi 190 litr suv beradi. Ular birga 18 m³ li hovuzni necha soatda to‘ldiradi?", 50,
            [r"Bir soatda $170+190=360$ litr suv keladi.", r"$18000\div360=50$ soat."],
            52, "Birinchi quvurdan soatiga 170 litr"),
        ch("3 minutlik va 2 minutlik qumsoatni birga ishga tushiring. 1 minutni qanday o‘lchaysiz?",
           ["Ikki soatning tugashi orasidagi vaqtni oling.", "Ikkalasi tugaguncha boshidan kuting.", "Avval 3 minutlikni, keyin 2 minutlikni ishlating."],
           r"Birinchisi 2 minutda, ikkinchisi 3 minutda tugaydi. Farq $3-2=1$ minut.",
           52, "biri 3 minutlik, yana biri 2 minutlik ikkita qumsoat bor."),
        num("Ikki piyoda orasida 104 km bor. Ular bir-biriga qarab soatiga 3 km va 5 km yuradi. Necha soatda uchrashishadi?", 13,
            [r"Har soatda $3+5=8$ km yaqinlashishadi.", r"$104\div8=13$ soat."],
            52, "Ikki piyoda bir-biriga tomon yo‘lga chiqdi."),
    ],
)

figures = pictures(
    (53, "qaragay-guddalari", (504, 116, 832, 334)),
    (53, "aziza-guruhlari", (128, 428, 814, 522)),
    (53, "madina-guruhlari", (126, 566, 815, 656)),
    (53, "katakli-yarimdoira", (608, 746, 820, 880)),
    (53, "konus-yoyilmasi", (197, 984, 813, 1134)),
    (54, "konus-atamasi-jadvali", (76, 201, 770, 351)),
    (54, "konus-shaklidagi-daraxtlar", (479, 424, 786, 634)),
    (54, "on-besh-ulush", (240, 741, 663, 870)),
    (55, "ifodalarni-taqqoslash", (155, 168, 768, 229)),
    (55, "chopli-tenglik", (207, 338, 727, 460)),
    (55, "konus-kodi", (147, 572, 804, 813)),
    (55, "katakli-yon-sirt", (197, 931, 718, 1126)),
)
pine, aziza, madina, semicircle, net, names, trees, parts, relations, sticks, key, sector = [f["id"] for f in figures]
net_quote = "Konusning yoyilmasi yon sirt va asosdan iborat."
split_quote = "Sxema bo‘yicha masala tuzing va uni yeching."
match_quote = "Bitta cho‘pning o‘rnini shunday almashtiringki"
lesson(
    "Konus va uning yoyilmasi",
    figures=figures,
    cards=[
        card("Yoyilmaning qismlari", "Konusning yoyilmasida bitta doira va bitta sektor bor. Doira asos, sektor yon sirt bo‘ladi.",
             53, net_quote, figs=[net, sector, pine]),
        card("Hajmli shakllarni guruhlash", "Shakllarni umumiy belgiga qarab guruhlang. Masalan, yon sirti egri bo‘lgan shakllarni ajrating.",
             53, "Madina esa boshqacharoq ajratdi", figs=[aziza, madina]),
    ],
    examples=[
        ex("Oval daraxtlar", "108 daraxtning uchdan biri konus shaklida, choragi shar shaklida. Qolganlari oval. Oval shakldagilari nechta?",
           [r"Konus shaklida $108\div3=36$ ta. Shar shaklida $108\div4=27$ ta.",
            r"Oval shaklida $108-36-27=45$ ta."],
           "45 ta", 54, "Oval shaklidagi daraxtlar nechta?", fig=trees),
    ],
    qs=[
        ch("Madinaning o‘ng guruhiga qaysi ikki shakl kirgan?",
           ["Silindr va konus", "Konus va piramida", "Silindr va prizma"],
           "Silindr bilan konusning yon sirti egri.", 53, "Madina esa boshqacharoq ajratdi", fig=madina),
        ch("Yarimdoirani o‘rab qalpoqcha yasadingiz. Konus hosil qilish uchun nima yetishmaydi?",
           ["Doira asos", "Uchburchak asos", "Yana bitta yon sirt"], "Qalpoqcha yon sirt bo‘ladi. Pastiga doira asos kerak.",
           53, "Bu shaklga konus bo‘lishi uchun nima yetishmayapti?", fig=semicircle),
        ch("Jadvaldagi ifodalarni hisoblang. Eng kichik natijaga qaysi buyum mos keladi?",
           ["Qarag‘ay g‘uddasi", "Pildiroq", "Qalpoq"],
           ["Chapdan o‘ngga 3 495, 4 362, 6 857 va 4 359 chiqadi.", "Eng kichigi 3 495. U qarag‘ay g‘uddasiga mos."],
           54, "Qiymatlar orasidan eng kichik qiymatni toping.", fig=names),
        num("Sxemada chap qavs ostida nechta buyum bor?", 56,
            [r"Bir ulush $120\div15=8$ ta.", r"Yetti ulush $7\times8=56$ ta."], 54, split_quote, fig=parts),
        num("Sxemada o‘ng qavs ostida nechta buyum qolgan?", 64,
            [r"$15-7=8$ ta ulush qoldi.", r"$120\div15\times8=64$ ta."], 54, split_quote, fig=parts),
        num(r"$\frac{31}{100}$ necha foiz? Faqat sonni yozing.", 31,
            "Yuzta teng ulushdan 31 tasi 31 foiz bo‘ladi.", 54, "Foiz ko‘rinishida yozing."),
        ch(r"Qaysi belgi mos? $b-15$ va $b-64$.",
           ["$>$", "$<$", "$=$"], "Bir xil sondan kichikroq son ayirilsa, natija kattaroq bo‘ladi.",
           55, "Ifodalarni taqqoslang.", fig=relations),
        ch("O‘ngdagi 8 ning o‘rtasidagi cho‘pni ko‘chiring. Qaysi tenglik hosil bo‘ladi?",
           ["$5+8-3=10$", "$5-8+3=10$", "$5-8-3=10$"],
           ["O‘rtadagi cho‘p olinsa, o‘ngdagi 8 raqami 0 ga aylanadi.",
            "O‘sha cho‘pni birinchi ayirish belgisi ustiga tik qo‘ying. Endi $5+8-3=10$."],
           55, match_quote, fig=sticks),
        ch("Misollarni yeching. Pastdagi sonlarga mos harflarni o‘qing. Shilliqqurtning nomi qanday?",
           ["KONUS", "KOSUN", "KONSU"], "2 680 K, 1 170 O, 1 470 N, 4 802 U, 5 017 S.",
           55, "Eng zaharli shilliqqurtlardan biri qanday ataladi?", fig=key),
    ],
)
raise SystemExit(finish())
