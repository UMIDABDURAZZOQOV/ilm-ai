"""Matematika 4-sinf, 4-qism. 129–131-mavzular, PDF 67–75."""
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


start("math-uz-g4-p4", 12, "Burchakni transportir bilan o‘lchash", "grade4/g4p4-ch12-transportir.json", first=22)
figures = pictures(
    (67, "qadimgi-olim-haykali", (507, 103, 833, 291)),
    (67, "beshta-nur", (530, 308, 825, 501)),
    (67, "burchak-tasdiqlari", (131, 615, 806, 788)),
    (67, "ikkita-transportir", (159, 998, 778, 1126)),
    (68, "ikki-shkaladan-oqish", (135, 393, 763, 550)),
    (68, "pifagor-va-arximed-kodi", (89, 657, 770, 1124)),
    (69, "burchak-sozi-kodi", (142, 156, 826, 291)),
    (69, "olchash-uchun-burchaklar", (138, 753, 753, 884)),
    (69, "shakllar-va-qutilar-jadvali", (131, 959, 823, 1114)),
)
statue, rays, claims, scales, reading, scientists, letters, angles, boxes = [f["id"] for f in figures]
rays_quote = "Rasmda quyidagi burchaklardan nechta bor"
boxes_quote = "Jadval bo‘yicha masala tuzing va uni yeching."
lesson(
    "Transportir shkalasidan o‘qish",
    figures=figures,
    cards=[
        card("Transportir nima qiladi?", r"Transportir bilan $0^\circ$ dan $180^\circ$ gacha bo‘lgan burchaklarni o‘lchash mumkin.",
             67, "Bu asbob transportir deb ataladi.", figs=[scales, statue]),
        card("Shkalani tanlang", r"Transportir markazini burchak uchiga qo‘ying. Bir tomonni $0^\circ$ bilan ustma-ust tushiring. Shu noldan boshlangan shkalani o‘qing.",
             68, "Burchakning tomonlaridan biri 0° belgi bilan ustma-ust tushsin.", figs=[reading, angles]),
    ],
    examples=[
        ex("Kvadrat perimetri", "Muntazam 18 burchakning perimetri 576 cm. Kvadrat tomoni uning tomonidan ikki marta kichik. Kvadrat perimetri qancha?",
           [r"18 burchakning bir tomoni $576\div18=32$ cm.", r"Kvadrat tomoni $32\div2=16$ cm. Perimetri $16\times4=64$ cm."],
           "64 cm", 69, "18 burchakning perimetri 576 cm."),
    ],
    qs=[
        num(r"Beshta nur orasida $90^\circ$ ga teng nechta burchak bor?", 1,
            r"Faqat $OC$ va $OE$ nurlari orasida to‘g‘ri burchak bor.", 67, rays_quote, fig=rays),
        num(r"Shu nurlar orasida $90^\circ$ dan kichik nechta burchak bor?", 5,
            r"$AOC$, $COD$, $DOE$, $DOB$ va $EOB$ o‘tkir. Hammasi 5 ta.",
            67, rays_quote, fig=rays),
        ch("To‘g‘ri tasdiqlarga mos harflardan davlat nomini tuzing. Nomni A harfi bilan yakunlang.",
           ["GRETSIYA", "GESTRIYA", "GRETISYA"],
           ["To‘g‘ri tasdiqlar G, R, E, T, S, I va Y harflariga mos keladi.",
            "Ularni shu tartibda yozib, oxiriga A qo‘shing. GRETSIYA hosil bo‘ladi."],
           67, "To‘g‘ri tasdiqlarni toping. Mos harflardan so‘z tuzing.", fig=claims),
        ch("Misollarni yeching. Ikki portret tagidagi sonlarga mos harflarni o‘qing. Chapdan o‘ngga qaysi nomlar chiqadi?",
           ["PIFAGOR, ARXIMED", "ARXIMED, PIFAGOR", "PIFAGOR, ARXIDEM"],
           ["Chapda 35 400 P, 2 097 I, 504 F, 3 515 A, 48 152 G, 14 100 O, 1 770 R.",
            "O‘ngda 3 515 A, 1 770 R, 603 X, 2 097 I, 9 392 M, 11 267 E, 6 258 D."],
           68, "Rasmda tasvirlangan buyuk olimlar nomini toping.", fig=scientists),
        ch("Burchaklarning qismlarini hisoblang. Natijalarni kattasidan kichigiga yozing. Qanday so‘z chiqadi?",
           ["BURCHAK", "BUCHRAK", "BURCHKA"], "Kamayish tartibida 112 B, 60 U, 20 R, 12 CH, 6 A va 5 K.",
           69, "Qiymatlarni kamayish tartibida joylashtiring.", fig=letters),
        num("Ikkinchi to‘plamda jami nechta silindr bor?", 432,
            [r"Ikkinchi to‘plamda $12\times2=24$ quti.", r"Har qutida 18 ta silindr. $24\times18=432$."],
            69, boxes_quote, fig=boxes),
        num("Ikkala to‘plamdagi konus va silindrlarni qo‘shing. Jami nechta shakl bor?", 576,
            [r"$12\times12=144$ ta konus. $24\times18=432$ ta silindr.", r"$144+432=576$."],
            69, boxes_quote, fig=boxes),
    ],
)

figures = pictures(
    (70, "yer-olchov-asboblari", (472, 114, 799, 302)),
    (70, "transportirdagi-nurlar", (440, 336, 761, 537)),
    (70, "katakli-yoyiq-burchak", (486, 645, 782, 790)),
    (71, "ikki-maydon-sxemasi", (115, 653, 770, 801)),
    (72, "milya-kodi", (136, 187, 746, 278)),
    (72, "teodolit-kodi", (110, 940, 743, 1109)),
)
photo, protractor, straight, areas, mile, theodolite = [f["id"] for f in figures]
angles_quote = "Barcha burchaklarning gradus o‘lchovlarini aniqlang."
area_quote = "Masalani sxema bo‘yicha yeching."
lesson(
    "Yonma-yon burchaklar yig‘indisi",
    figures=figures,
    cards=[
        card("Yoyiq burchakning ikki qismi", r"Ikki burchak birgalikda yoyiq burchak hosil qilsa, yig‘indisi $180^\circ$ bo‘ladi.",
             70, "Birgalikda yoyiq burchak hosil qiluvchi ikkita burchakning", figs=[straight, photo]),
        card("Transportirda nurlar", r"O‘lchayotgan burchakning bir tomonini toping. O‘sha tomondagi $0^\circ$ dan boshlab o‘qing.",
             70, angles_quote, fig=protractor),
    ],
    examples=[
        ex("Yugurish yo‘lakchasi", "Sport maydoni 106 m uzun, eni 24 m qisqa. Atrofidagi yo‘lakcha 2 m kenglikda. Yo‘lakcha yuzi qancha?",
           [r"Maydon eni $106-24=82$ m.",
            r"Yo‘lak bilan o‘lchamlar $106+4=110$ m va $82+4=86$ m.",
            r"Yo‘lak yuzi $110\times86-106\times82=768$ m²."],
           "768 m²", 71, "Maydon atrofida eni 2 m bo‘lgan yugurish yo‘lakchasi bor."),
    ],
    qs=[
        num(r"Transportirdan o‘qing. $\angle DOF$ necha gradus?", 80,
            r"$OF$ tomondagi noldan o‘qing. $OD$ tomoni $80^\circ$ belgisiga to‘g‘ri keladi.",
            70, angles_quote, fig=protractor),
        ch("Qaysi nurlar yoyiq burchak hosil qiladi?",
           [r"$OA$ va $OF$", r"$OA$ va $OC$", r"$OC$ va $OD$"],
           r"$OA$ va $OF$ bir to‘g‘ri chiziqda qarama-qarshi tomonga yo‘nalgan.",
           70, "Bu rasmda yoyiq burchak bormi?", fig=protractor),
        num(r"Katakli chizmada $\angle CAB$ va $\angle DAB$ ning yig‘indisi necha gradus?", 180,
            r"Ikki burchak birga yoyiq $\angle CAD$ ni hosil qiladi.",
            70, "Bu burchaklarning yig‘indisini toping", fig=straight),
        num("I maydon II maydondan necha kvadrat metr katta? Javobni kasrda yozing.", "1/4",
            [r"I maydon $14\frac34+8\frac14=23$ m².", r"II maydon $12\frac14+10\frac24=22\frac34$ m².",
             r"Farq $23-22\frac34=\frac14$ m²."], 71, area_quote, fig=areas),
        ch("Amallar natijalariga mos harflarni tartib bilan o‘qing. Qaysi uzunlik birligi chiqadi?",
           ["MILYA", "MIYLA", "MAYLI"], ["Bo‘linmalar 1 008 M va 10 005 I.",
                                        "Keyin 191 508 L, 181 503 Y va 70 407 A."],
           72, "qanday uzunlik o‘lchov birligining nomi yashiringan?", fig=mile),
        num("Kema 90 dengiz milyasi yo‘l bosdi. Bir dengiz milyasi 1 852 metr. Kema necha metr yurgan?", 166680,
            r"$90\times1852=166680$ metr.", 72, "Kema bir sutkada 90 milya yo‘l bosdi."),
        num("1 m³ dengiz suvida 35 kg tuz bor. Orol suvining har litrida dengiz suvidagidan 4 marta ko‘p tuz bor. Orol suvining 1 litrida necha gramm tuz bor?", 140,
            [r"Dengiz suvining har litrida $35000\div1000=35$ g tuz bor.", r"$35\times4=140$ g."],
            72, "Orol suvining 1 litrida qancha tuz bor?"),
        ch("Ifodalarni hisoblang. Jadvaldagi sonlarga mos harflardan qanday asbob nomi chiqadi?",
           ["TEODOLIT", "TEODOTIL", "TEODILOT"], "2 000 T, 200 E, 600 O, 300 D, 600 O, 80 L, 20 I, 2 000 T.",
           72, "Yer sirtidagi burchaklar o‘lchanadigan asbob qanday atalishini aniqlang.", fig=theodolite),
    ],
)

figures = pictures(
    (73, "yer-globusi", (507, 108, 833, 295)),
    (73, "materiklar-yuzi-jadvali", (190, 367, 710, 561)),
    (73, "kattaliklarni-taqqoslash-jadvali", (154, 694, 816, 778)),
    (73, "abcd-tortburchak", (486, 864, 824, 1072)),
    (74, "toshkent-va-london-soatlari", (476, 430, 781, 590)),
    (74, "nil-kodi", (119, 940, 670, 1098)),
    (75, "ikki-avtomobil-uchrashuvi", (102, 278, 812, 441)),
    (75, "tort-burchak-yigindisi", (540, 880, 822, 1097)),
)
globe, continents, comparisons, quad, clocks, nile, cars, crossing = [f["id"] for f in figures]
lesson(
    "Burchaklar yig‘indisi va kattaliklar",
    figures=figures,
    cards=[
        card("To‘rtburchak burchaklari", r"To‘rtburchakning to‘rtta ichki burchagini qo‘shing. Yig‘indi $360^\circ$ bo‘ladi.",
             73, "Bu burchaklarning yig‘indisini toping.", fig=quad),
        card("Kattaliklarni taqqoslash", "Avval ikkala kattalikni bir xil birlikka o‘tkazing. Keyin sonlarni taqqoslang.",
             73, "Kattaliklarni taqqoslang.", figs=[comparisons, globe]),
    ],
    examples=[
        ex("Londonga parvoz", "Toshkentdan Londongacha 5 400 km. Samolyot soatiga 600 km uchadi. Toshkentdan 08:40 da uchsa, London vaqti bilan qachon qo‘nadi?",
           [r"Parvoz $5400\div600=9$ soat davom etadi.", "Soatlar bo‘yicha London Toshkentdan 5 soat orqada.",
            "Toshkentdagi 08:40 Londonda 03:40. Yana 9 soat qo‘shilsa, 12:40 bo‘ladi."],
           "12:40", 74, "Samolyot London vaqti bilan soat nechada qo‘nadi?", fig=clocks),
    ],
    qs=[
        ch("Materiklar jadvalida 13 975 000 soni qanday o‘qiladi?",
           ["O‘n uch million to‘qqiz yuz yetmish besh ming", "O‘n uch million to‘qqiz yuz ellik yetti ming",
            "O‘n uch million yetti yuz to‘qson besh ming"],
           "13 millionlar guruhida, 975 esa minglar guruhida.",
           73, "Materiklarning taxminiy yuziga mos keladigan sonlarni o‘qing.", fig=continents),
        ch("739 kg va 10 sentner orasiga qaysi belgini qo‘yasiz?",
           ["$<$", "$>$", "$=$"], r"10 sentner = 1 000 kg. $739<1000$.",
           73, "Kattaliklarni taqqoslang.", fig=comparisons),
        ch("Faqat 1 dan katta natijalarning harflarini oling. Kichigidan kattasiga o‘qing. Qaysi daryo nomi chiqadi?",
           ["NIL", "LIN", "INL"],
           [r"$N=1\frac3{13}$, $I=2$, $L=3\frac17$. Qolgan qiymatlar 1 dan kichik.",
            "Kichigidan kattasiga N, I, L."],
           74, "1 dan katta qiymatlarni o‘sish tartibida joylashtiring.", fig=nile),
        num("Ikki mashina bir-biriga tomon yo‘lga chiqdi. Sxemaga qarang. Necha soatdan keyin uchrashadi?", 5,
            [r"Ikkinchi mashina tezligi $90\div9\times8=80$ km/h.",
             r"Bir soatda $90+80=170$ km yaqinlashadilar. $850\div170=5$ soat."],
            75, "bu avtomobillar necha soatdan keyin uchrashadi?", fig=cars),
        num("Aziz buvisinikiga piyoda borib, velosipedda qaytishga 50 minut sarfladi. Velosipedda borib-kelish 30 minut. Piyoda borib-kelish necha minut?", 70,
            [r"Velosipedda bir tomonga $30\div2=15$ minut.", r"Piyoda bir tomonga $50-15=35$ minut.",
             r"Piyoda borib-kelish $35\times2=70$ minut."],
            75, "Agar Aziz shu yo‘lni piyoda bosib o‘tsa"),
        ch("Poyezd 14:45 da keyingi bekatga keldi. U yerda 25 minut turdi. Keyin yana 3 soat 40 minut yurdi. Oxirgi bekatga qachon keldi?",
           ["18:50", "18:25", "18:10"], ["Poyezd 15:10 da yana yo‘lga chiqdi.", "15:10 ga 3 soat 40 minut qo‘shing. 18:50 bo‘ladi."],
           75, "Poyezd oxirgi bekatga soat nechada yetib kelgan?"),
        num(r"Chizmada $\angle AOD$, $\angle BOD$, $\angle BOC$ va $\angle AOC$ yig‘indisi necha gradus?", 360,
            r"To‘rtta burchak $O$ nuqtasi atrofida butun aylanishni hosil qiladi. $180+180=360$.",
            75, "burchaklarning yig‘indisini toping.", fig=crossing),
    ],
)
raise SystemExit(finish())
