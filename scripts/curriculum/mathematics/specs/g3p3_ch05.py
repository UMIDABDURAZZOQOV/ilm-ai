"""Matematika 3-sinf, 3-qism: parallel va perpendikular to‘g‘ri chiziqlar, sonli nur, tenglama va tengsizliklar — kitobdagi 96-104-mavzular. PDF 87-112."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 3)
one = B.one

start("math-uz-g3-p3", 5, "To‘g‘ri chiziqlar va sonli nur",
      "grade3/g3p3-ch05-sonli-nur.json", first=30)




# 96-mavzu ------------------------------------------------------------
lesson(
    "Parallel to‘g‘ri chiziqlar",
    figures=B.figs(87, 88),
    cards=[
        card("Parallel to‘g‘ri chiziqlar",
             "Agar ikki to‘g‘ri chiziq har qancha davom ettirilsa ham kesishmasa, ular parallel to‘g‘ri chiziqlar deyiladi.\n\n"
             "Parallel to‘g‘ri chiziqlar orasidagi masofa hamma joyda bir xil. Arfa va kifaraning torlari ham bir-biriga parallel joylashgan.",
             87, "ikki to‘g‘ri chiziq har qancha davom ettirilsa", figs=[one(87, 3), one(87, 2), one(87, 1)]),
        card("Parallel chiziq chizish",
             "To‘g‘ri chiziqda yotmaydigan A nuqta orqali birinchi to‘g‘ri chiziqqa parallel chiziq chizish mumkin: u chiziqdan hamma joyda bir xil masofada o‘tadi.\n\n"
             "Nota chiziqlari — beshta parallel gorizontal chiziq.",
             88, "nuqtadan o‘tadigan va birinchi to‘g‘ri chiziqqa parallel", figs=[one(88, 2), one(88, 1)]),
    ],
    examples=[
        ex("Torli cholg‘u",
           "Hisoblang: $806504 - (369022 - 167338) + 2 \\cdot (3228 + 557)$. Javoblar: A 135129, N 612390, M 132975, N 7570, Q 201684, U 604820, Z 61507, O 3785. Harflarni amallar tartibida yozing.",
           ["Qavslar: $369022 - 167338 = 201684$ (Q), $3228 + 557 = 3785$ (O).",
            "$2 \\cdot 3785 = 7570$ (N).",
            "$806504 - 201684 = 604820$ (U), $604820 + 7570 = 612390$ (N). So‘z: Q-O-N-U-N."],
           "QONUN, qiymati 612 390", 89, "torli musiqa cholg‘u asbobining nomini"),
        ex("Konservatoriyaga",
           "6 ta avtobusda 35 nafardan uchinchi sinf va 5 ta avtobusda 42 nafardan to‘rtinchi sinf o‘quvchilari ketyapti. Jami necha o‘quvchi?",
           ["$6 \\cdot 35 = 210$.", "$5 \\cdot 42 = 210$.", "$210 + 210 = 420$."],
           "420 nafar", 89, "6 ta avtobusda 35 nafardan"),
    ],
    qs=[
        ch("Rasmda qaysi rangdagi to‘g‘ri chiziqlar juftligi parallel?",
           ["Qizil", "Yashil", "Ko‘k", "Hech biri"],
           ["Yashil chiziqlar kesishadi.", "Ko‘k chiziqlar pastga qarab yaqinlashadi — davom ettirilsa kesishadi.", "Qizil chiziqlar orasidagi masofa hamma joyda bir xil."],
           87, "bir xil rangdagi parallel to‘g‘ri chiziqlar", fig=one(87, 4)),
        ch("Parallel to‘g‘ri chiziqlar orasidagi masofa qanday?",
           ["Hamma joyda bir xil", "O‘ngga qarab ortadi", "Chapga qarab kamayadi", "Har xil bo‘lishi mumkin"],
           ["Ikki katak tashlab chizilgan gorizontal chiziqlar orasi hamma joyda 2 katak.", "Masofa o‘zgarsa, chiziqlar qayerdadir kesishardi."],
           88, "parallel to‘g‘ri chiziqlar orasidagi masofa"),
        ch("12 cm li MC kesmada: S — M dan 6 cm, I — C dan chapga 3 cm, U — M dan 30 mm. Kesmada chapdan o‘ngga qaysi so‘z hosil bo‘ladi?",
           ["MUSIC", "MSUIC", "MISUC", "MUISC"],
           ["M dan masofalar: U — 3 cm, S — 6 cm, I — $12 - 3 = 9$ cm, C — 12 cm.", "Tartib: M, U, S, I, C."],
           88, "Kesmada qaysi so‘z hosil bo‘ldi?"),
        num("Santimetrga o‘tkazib hisoblang: 8 m 23 cm $+$ 5 m 86 cm $-$ 245 cm.", "1164",
            ["$823 + 586 = 1409$ cm.", "$1409 - 245 = 1164$ cm."],
            88, "Eng kichik o‘lchov birligiga o‘tkazib"),
        num("Metrga o‘tkazib hisoblang: (12 km $+$ 15 000 m $-$ 4 km) : 2.", "11500",
            ["$12000 + 15000 - 4000 = 23000$ m.", "$23000 : 2 = 11500$ m."],
            88, "Eng kichik o‘lchov birligiga o‘tkazib"),
        num("Santimetrga o‘tkazib hisoblang: (700 cm $-$ 1 m 2 dm 9 cm $+$ 6 m 29 cm) : 3.", "400",
            ["1 m 2 dm 9 cm $= 129$ cm, 6 m 29 cm $= 629$ cm.", "$700 - 129 + 629 = 1200$ cm; $1200 : 3 = 400$ cm."],
            88, "Eng kichik o‘lchov birligiga o‘tkazib"),
        num("Tanlovda 7 ta kvartet (4 kishilik) va bir nechta trio (3 kishilik) qatnashdi, jami 76 ishtirokchi. Nechta trio qatnashgan?", "16",
            ["Kvartetlarda: $7 \\cdot 4 = 28$ kishi.", "Triolarda: $76 - 28 = 48$ kishi.", "$48 : 3 = 16$ ta trio."],
            89, "nechta trio qatnashgan"),
        num("Tenglamani yeching: $x \\cdot 3 = 3470 + 1780$. $x$ = ?", "1750",
            ["$3470 + 1780 = 5250$.", "$x = 5250 : 3 = 1750$."],
            89, "Tenglamalami tekshirishlar bilan yeching"),
        num("Tenglamani yeching: $y : 6 = 278 + 424$. $y$ = ?", "4212",
            ["$278 + 424 = 702$.", "$y = 702 \\cdot 6 = 4212$."],
            89, "Tenglamalami tekshirishlar bilan yeching"),
        ch("Qatorni davom ettiring: 4, 5, 9, 14, 23, 37, 60, …",
           ["97", "83", "74", "120"],
           ["Har bir son oldingi ikki sonning yig‘indisi: $4 + 5 = 9$, $5 + 9 = 14$, …", "$37 + 60 = 97$."],
           89, "Qonuniyatlarni aniqlab, qatorlarni"),
    ],
)
# 97-mavzu ------------------------------------------------------------
lesson(
    "Perpendikular to‘g‘ri chiziqlar",
    figures=B.figs(90, 91),
    cards=[
        card("Perpendikular to‘g‘ri chiziqlar",
             "Agar to‘g‘ri chiziqlar to‘g‘ri burchak ostida kesishsa, ular perpendikular to‘g‘ri chiziqlar deb ataladi.\n\n"
             "Qog‘ozni o‘rtasidan ikki marta buklab yoysak, bukish chiziqlari to‘g‘ri burchak ostida kesishadi — ular perpendikular.",
             90, "to‘g‘ri burchak ostida kesishsa", figs=[one(90, 2), one(90, 1)]),
        card("To‘g‘ri to‘rtburchakda",
             "To‘g‘ri to‘rtburchakning qarama-qarshi tomonlari parallel, qo‘shni tomonlari esa perpendikular: barcha burchaklari to‘g‘ri.\n\n"
             "ABCD da: AB va CD, BC va AD — parallel; AB va BC — perpendikular.",
             91, "Rasmdan parallel va perpendikular chiziqlarni toping", figs=[one(91, 1)]),
    ],
    examples=[
        ex("Musiqiy atama",
           "Hisoblang: $532 - (1092 - 336) : 4 + 26 \\cdot 41$. Javoblar: A 1066, I 189, O 1409, P 756, V 1036, L 1257, N 343, R 1136. Harflarni amallar tartibida yozing.",
           ["Qavs: $1092 - 336 = 756$ (P).", "$756 : 4 = 189$ (I), $26 \\cdot 41 = 1066$ (A).", "$532 - 189 = 343$ (N), $343 + 1066 = 1409$ (O). So‘z: P-I-A-N-O."],
           "PIANO — musiqada sekin, past ovozda ijro etish", 92, "musiqiy atama yashiringan"),
        ex("Ifodani tiklash",
           "O‘quvchilar ifodani hisoblab, quyidagi amallarni bajarishdi: $229 - 152$, $687 : 3$, $879 - 192$. Ular qanday tartibda bajarilgan? Ifodani tiklang.",
           ["$879 - 192 = 687$ — birinchi amal (687 keyingi amalda bor).", "$687 : 3 = 229$ — ikkinchi, $229 - 152 = 77$ — uchinchi.", "Ifoda: $(879 - 192) : 3 - 152 = 77$."],
           "$(879 - 192) : 3 - 152 = 77$", 91, "Ular bu amallarni qanday tartibda bajarishgan?"),
    ],
    qs=[
        ch("Hech qachon kesishmaydigan to‘g‘ri chiziqlar qanday ataladi?",
           ["Parallel", "Perpendikular", "Kesishuvchi", "Siniq"],
           ["Har qancha davom ettirilsa ham kesishmaydigan to‘g‘ri chiziqlar — parallel."],
           90, "Hech qachon kesishmaydigan"),
        ch("Qog‘oz o‘rtasidan ikki marta buklanib yoyildi. Bukish chiziqlari qanday burchak ostida kesishadi?",
           ["To‘g‘ri burchak ostida", "O‘tkir burchak ostida", "O‘tmas burchak ostida", "Kesishmaydi"],
           ["Ikkinchi buklash birinchi bukish chizig‘ini ustma-ust tushiradi.", "Shuning uchun ular to‘g‘ri burchak ostida kesishadi — perpendikular."],
           90, "Ular qanday burchak ostida kesishdi?", fig=one(90, 1)),
        ch("ABCD to‘g‘ri to‘rtburchakda AB tomonga qaysi tomon parallel?",
           ["CD", "BC", "AD", "Hech qaysi"],
           ["AB va CD — qarama-qarshi tomonlar.", "To‘g‘ri to‘rtburchakning qarama-qarshi tomonlari parallel."],
           91, "Rasmdan parallel va perpendikular chiziqlarni toping", fig=one(91, 1)),
        ch("ABCD to‘g‘ri to‘rtburchakda qaysi tomonlar perpendikular?",
           ["AB va BC", "AB va CD", "BC va AD", "Hech qaysi"],
           ["Qo‘shni tomonlar to‘g‘ri burchak hosil qiladi.", "AB va BC B uchida to‘g‘ri burchak ostida kesishadi."],
           91, "Rasmdan parallel va perpendikular chiziqlarni toping", fig=one(91, 1)),
        num("To‘g‘ri to‘rtburchak ichiga radiusi 2 cm bo‘lgan 6 ta doira (3 ta 2 qatorda) zich joylashtirilgan. To‘g‘ri to‘rtburchakning perimetri necha santimetr?", "40",
            ["Diametr $2 \\cdot 2 = 4$ cm.", "Bo‘yi $3 \\cdot 4 = 12$ cm, eni $2 \\cdot 4 = 8$ cm.", "$P = (12 + 8) \\cdot 2 = 40$ cm."],
            91, "tomonlari va perimetrini toping", fig=one(91, 2)),
        num("Tanlovda 75 kishi: uchdan bir qismi musiqa maktabida o‘qiydi, qolganlari havaskor. Havaskorlar professionallardan necha marta ko‘p?", "2",
            ["Professional: $75 : 3 = 25$ kishi.", "Havaskor: $75 - 25 = 50$ kishi.", "$50 : 25 = 2$ marta."],
            91, "havaskorlar professional qo‘shiqchilardan necha marta"),
        num("$a = 567$, $b = 198$ bo‘lsa, $2 \\cdot a + 3 \\cdot b$ ni toping.", "1728",
            ["$2 \\cdot 567 = 1134$, $3 \\cdot 198 = 594$.", "$1134 + 594 = 1728$."],
            92, "ifodalarning qiymatini toping"),
        num("$a = 567$, $b = 198$, $c = 738$ bo‘lsa, $(a + b + c) : 9$ ni toping.", "167",
            ["$567 + 198 + 738 = 1503$.", "$1503 : 9 = 167$."],
            92, "ifodalarning qiymatini toping"),
        num("Tenglamani yeching: $2 \\cdot x + 234478 = 618324$. $x$ = ?", "191923",
            ["$2 \\cdot x = 618324 - 234478 = 383846$.", "$x = 383846 : 2 = 191923$."],
            92, "Tenglamalarni yeching"),
        num("Tenglamani yeching: $300000 - y \\cdot 7 = 28687$. $y$ = ?", "38759",
            ["$y \\cdot 7 = 300000 - 28687 = 271313$.", "$y = 271313 : 7 = 38759$."],
            92, "Tenglamalarni yeching"),
    ],
)
# 98-mavzu ------------------------------------------------------------
lesson(
    "Koordinata nuri",
    figures=B.figs(93, 94),
    cards=[
        card("Koordinata nuri",
             "Koordinata nuri — sanoq boshi berilgan, sanoq yo‘nalishi ko‘rsatilgan va bir xil kesmalar (shtrixlar) bilan bo‘lingan nur. U chizg‘ichga o‘xshaydi.\n\n"
             "Boshlanish nuqtasi — 0. Qo‘shni shtrixlar orasidagi kesma — birlik kesma. Strelka sonlarning o‘sib borish yo‘nalishini ko‘rsatadi.",
             93, "sanoq boshi berilgan, sanoq", figs=[one(93, 3), one(93, 2)]),
        card("Nuqtaning koordinatasi",
             "Sonli nurda nuqtalarni ham belgilash mumkin. Nuqta tagidagi son uning noldan qanday masofada turganini bildiradi — bu nuqtaning koordinatasi.\n\n"
             "Belgilanishi: A(5) — A nuqta noldan 5 birlik uzoqlikda. Ikki nuqta orasidagi masofa koordinatalar ayirmasiga teng.",
             94, "nuqtaning koordinatasi deb ataladi", figs=[one(94, 2)]),
    ],
    examples=[
        ex("Tushirib qoldirilgan sonlar",
           "Koordinata nurida faqat 0, 2, 3, 6, 12, 15 yozilgan. Qaysi sonlar tushirib qoldirilgan?",
           ["Shtrixlar bir xil oraliqda: har bir shtrix 1 birlik.", "0 dan 15 gacha yozilmaganlari: 1, 4, 5, 7, 8, 9, 10, 11, 13, 14."],
           "1, 4, 5, 7, 8, 9, 10, 11, 13, 14", 94, "tushirib qoldirilgan sonlarni", fig=one(94, 1)),
        ex("Fotoalbomlar",
           "Kichik fotoalbomga 32 ta, kattasiga undan 3 marta ko‘p fotosurat sig‘adi. Bitta katta va 4 ta kichik albom to‘la. Jami nechta fotosurat?",
           ["Katta albom: $32 \\cdot 3 = 96$ ta.", "Kichiklar: $4 \\cdot 32 = 128$ ta.", "$96 + 128 = 224$ ta."],
           "224 ta", 95, "Kichik fotoalbomga 32 ta"),
    ],
    qs=[
        ch("Ilgaklar 1, 2, 3, … deb nomerlangan. Fotosuratlar qaysi nomerdagi ilgaklarga ilingan?",
           ["2 va 5", "1 va 4", "3 va 6", "2 va 4"],
           ["Nur bo‘ylab ilgaklarni 0 dan sanaymiz.", "Suratlar 2- va 5-ilgak tagida."],
           93, "qaysi nomerdagi ilgaklarga", fig=one(93, 1)),
        ch("Koordinata nurida A(3), T(8), R(5) nuqtalar belgilandi. Chapdan o‘ngga qanday so‘z hosil bo‘ladi?",
           ["ART", "RAT", "TAR", "ATR"],
           ["Koordinatalar o‘sish tartibida: A(3), R(5), T(8).", "Harflar: A-R-T."],
           94, "koordinatali nuqtalarni belgilang"),
        num("A(3) va T(8) nuqtalar orasidagi masofa necha birlik?", "5",
            ["Masofa — koordinatalar ayirmasi.", "$8 - 3 = 5$ birlik."],
            94, "nuqtalar orasidagi masofalarni toping"),
        ch("Fotosuratlar sanalari: 2022-yil 25-yanvar, 13.05.23, 2021-yil 14-mart, 20.11.20, 2022-yil 3-dekabr, 12.12.19. Eng eskisi qaysi?",
           ["12.12.19", "20.11.20", "2021-yil 14-mart", "13.05.23"],
           ["Avval yillarni solishtiramiz: 2019, 2020, 2021, 2022, 2022, 2023.", "Eng kichik yil — 2019: 12.12.19 (2019-yil 12-dekabr)."],
           95, "eng eskisidan eng yangisiga"),
        num("Hisoblang: 12 km 350 m $-$ 2789 m. Javobni metrda yozing.", "9561",
            ["12 km 350 m $= 12350$ m.", "$12350 - 2789 = 9561$ m."],
            95, "Amallarni bajaring"),
        num("Hisoblang: 5 t 620 kg $-$ 8 q 76 kg $+$ 4 t 13 kg. Javobni kilogrammda yozing.", "8757",
            ["$5620 - 876 = 4744$ kg.", "$4744 + 4013 = 8757$ kg."],
            95, "Amallarni bajaring"),
        num("Hisoblang: 2 kg 102 g $-$ 769 g $+$ 1 kg 475 g. Javobni grammda yozing.", "2808",
            ["$2102 - 769 = 1333$ g.", "$1333 + 1475 = 2808$ g."],
            95, "Amallarni bajaring"),
        num("336 ta fotosuratning chorak qismi tog‘larda, uchdan biri dengizda, qolganlari shaharda olingan. Shaharda nechta?", "140",
            ["Tog‘larda: $336 : 4 = 84$; dengizda: $336 : 3 = 112$.", "Shaharda: $336 - 84 - 112 = 140$."],
            95, "shaharda olingan nechta"),
        ch("Birligi 2 katak bo‘lgan nurda A(153 : 51), I(203 − 199), N(729 : 81), P(331 : 331), T(143 : 13) belgilandi. Qanday so‘z hosil bo‘ladi?",
           ["PAINT", "PATIN", "TAPIN", "NIPAT"],
           ["A(3), I(4), N(9), P(1), T(11).", "O‘sish tartibida: P(1), A(3), I(4), N(9), T(11)."],
           95, "Qanday so‘z hosil bo‘ldi?"),
        num("Hisoblang: 4378 l $+$ 2 m³ 478 dm³. Javobni litrda yozing (1 dm³ $= 1$ l).", "6856",
            ["2 m³ 478 dm³ $= 2478$ dm³ $= 2478$ l.", "$4378 + 2478 = 6856$ l."],
            95, "Amallarni bajaring"),
    ],
)
finish()
