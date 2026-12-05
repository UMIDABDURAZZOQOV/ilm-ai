"""Matematika 1-sinf, 4-qism: kitobdagi 112-115-mavzular (kesma va siniq chiziq), qism ichida 1-4-darslar. PDF 5-12."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 4)
one = B.one

start("math-uz-g1-p4", 1, "Kesma va siniq chiziq",
      "grade1/g1p4-ch01-kesma-siniq-chiziq.json", first=1)

GT = [">", "<", "="]
LT = ["<", ">", "="]

# 112-mavzu -------------------------------------------------------------
lesson(
    "Kesma va uning uzunligi",
    figures=B.figs(5, 6),
    cards=[
        card("Kesma uzunligi", "Kesmaning uzunligi **santimetr** (cm) va **detsimetr** (dm)larda o‘lchanadi.\n\n"
             "Masalan, $AB = 5$ cm.",
             5, "Kesma uzunligi santimetr va", figs=[one(5, 1), one(5, 2)]),
        card("Chizg‘ich bilan o‘lchash", "Kesmaning boshi va oxiri chizg‘ichning qaysi sonlariga to‘g‘ri kelishini ko‘ramiz. "
             "Kattasidan kichigini ayiramiz.\n\n$E$ nuqta 0 da, $F$ nuqta 11 da turibdi: $EF = 11$ cm.",
             6, "Kesmalarning uzunliklarini taqqoslang", figs=[one(6, 1), one(5, 4)]),
    ],
    examples=[
        ex("Qadimiy shahar",
           "Har bir harf yonidagi bo‘sh katakni toping: D: $10 + \\square = 19$, A: $17 - \\square = 11$, "
           "S: $21 + \\square = 35$, Q: $45 - \\square = 12$, R: $15 + \\square = 25$, N: $36 - \\square = 10$, "
           "M: $40 + \\square = 56$. Javoblarni 14, 6, 16, 6, 10, 33, 6, 26, 9 qatoriga qo‘ying.",
           ["D = 9, A = 6, S = 14, Q = 33, R = 10, N = 26, M = 16.",
            "14 — S, 6 — A, 16 — M, 6 — A, 10 — R, 33 — Q, 6 — A, 26 — N, 9 — D."],
           "SAMARQAND", 5, "qadimiy shaharlaridan birini bilib oling", fig=one(5, 3)),
    ],
    qs=[
        num("D harfi: $10\\text{ cm} + \\square\\text{ cm} = 19\\text{ cm}$. Bo‘sh katakdagi son nechaga teng?", "9",
            ["$19 - 10 = 9$."], 5, "qadimiy shaharlaridan birini bilib oling", fig=one(5, 3)),
        num("Q harfi: $45\\text{ cm} - \\square\\text{ cm} = 12\\text{ cm}$. Bo‘sh katakdagi son nechaga teng?", "33",
            ["$45 - 12 = 33$."], 5, "qadimiy shaharlaridan birini bilib oling", fig=one(5, 3)),
        num("$AB$ kesmaning boshi chizg‘ichning 4 belgisida, oxiri 16 belgisida. $AB$ necha santimetr?", "12",
            ["$16 - 4 = 12$."], 6, "Kesmalarning uzunliklarini taqqoslang", fig=one(6, 1)),
        ch("$AB = 12$ cm, $EF = 11$ cm. Taqqoslang: $AB \\;\\square\\; EF$", GT,
           ["12 > 11, demak $AB > EF$."], 6, "Kesmalarning uzunliklarini taqqoslang", fig=one(6, 1)),
        num("Bibixonim maqbarasi 19-asrda vayron qilingan va 20-asr oxirida ta’mirlangan. Maqbara necha asrdan so‘ng ta’mirlangan?", "1",
            ["$20 - 19 = 1$ — bir asrdan so‘ng."], 6, "Samarqanddagi Bibixonim maqbarasi", fig=one(6, 2)),
        num("Samarqandga ekskursiyaga 1-sinfdan 21, 2-sinfdan 30, 3-sinfdan 12, 4-sinfdan 23 o‘quvchi bordi. Jami nechta o‘quvchi?", "86",
            ["$21 + 30 = 51$.", "$51 + 12 = 63$.", "$63 + 23 = 86$."], 6, "Samarqandda qancha o'quvchi ekskursiyada", fig=one(6, 3)),
    ])

# 113-mavzu -------------------------------------------------------------
lesson(
    "Berilgan uzunlikda kesma chizish",
    figures=B.figs(7, 8),
    cards=[
        card("Kesma chizish tartibi", "1) nuqta qo‘yamiz;\n2) chizg‘ichning **0** belgisini shu nuqtaga qo‘yamiz;\n"
             "3) kerakli uzunlikni ikkinchi nuqta bilan belgilaymiz;\n4) ikki nuqtani to‘g‘ri chiziq bilan tutashtiramiz.",
             7, "Berilgan uzunlikda kesma chizish uchun", figs=[one(7, 1), one(7, 3)]),
        card("0 dan boshlaymiz", "Kesmani o‘lchashni chizg‘ichning **0** belgisidan boshlash kerak.\n\nRasmda $AB = 15$ cm.",
             8, "Kesmani olchashni 0 dan boshlash kerak", figs=[one(8, 2)]),
    ],
    examples=[
        ex("Uch nuqta",
           "$AB$ kesmaning uzunligi 27 cm, $BC$ kesma undan 6 cm kichik. $AC$ kesmaning uzunligi nimaga teng?",
           ["$BC = 27 - 6 = 21$ cm.", "$AC = AB + BC = 27 + 21 = 48$ cm."],
           "48 cm", 8, "kesmaning uzunligi 27 cm", fig=one(8, 3)),
    ],
    qs=[
        num("Kvadratda qatorlar yig‘indisi 16, 13, 16; ustunlar yig‘indisi 12, 16, 17. Birinchi qatorda 3 va 9 bor. Ularning o‘rtasidagi son nechaga teng?", "4",
            ["$16 - 3 - 9 = 4$."], 7, "santimetr chizg'ich 3 9 16", fig=one(7, 1)),
        num("Shu kvadratda ikkinchi qator: $\\square$, $\\square$, 7, yig‘indisi 13. Birinchi ustun yig‘indisi 12 (3 va 8 bor). Ikkinchi qatorning o‘rtasidagi son?", "5",
            ["Birinchi ustun: $12 - 3 - 8 = 1$.", "Ikkinchi qator: $13 - 1 - 7 = 5$."], 7, "santimetr chizg'ich 3 9 16", fig=one(7, 1)),
        num("Namunaga qarab: $54\\text{ cm} = \\square\\text{ cm} + 4\\text{ cm}$", "50",
            ["54 — 5 o‘nlik va 4 birlik: $50 + 4$."], 8, "Namunaga qarab yozing", fig=one(8, 1)),
        num("$63\\text{ dm} = 60\\text{ dm} + \\square\\text{ dm}$", "3",
            ["$63 = 60 + 3$."], 8, "Namunaga qarab yozing", fig=one(8, 1)),
        ch("8 cm li $AB$ kesmada $A$ dan 4 cm o‘lchab $C$ nuqta qo‘yildi. $C$ nuqta nimani bildiradi?",
           ["$AB$ kesmaning o‘rtasini", "$AB$ kesmaning oxirini", "$AB$ kesmaning boshini"],
           ["$AC = 4$ cm, $CB = 8 - 4 = 4$ cm — teng bo‘laklar."], 7, "Uzunligi 8 cm ga teng bo'lgan", fig=one(7, 3)),
        ch("Anvar Kamoladan oldin, Lola Kamoladan keyin keldi. Qodir Loladan kech, Malikadan oldin keldi. "
           "Ulug‘bek Anvardan oldin keldi, Botir Kamola bilan birga keldi. Kim hammadan **oldin** kelgan?",
           ["Ulug‘bek", "Anvar", "Botir", "Kamola"],
           ["Tartib: Ulug‘bek, Anvar, Kamola va Botir, Lola, Qodir, Malika."], 8, "Bolalar muzeyga borishdi", fig=one(8, 4)),
        ch("Shu masalada kim hammadan **keyin** kelgan?", ["Malika", "Qodir", "Lola", "Botir"],
           ["Qodir Malikadan oldin keldi, demak eng oxirida Malika."], 8, "Bolalar muzeyga borishdi", fig=one(8, 4)),
    ])

# 114-mavzu -------------------------------------------------------------
lesson(
    "Kesma xossalari",
    figures=B.figs(9, 10),
    cards=[
        card("Taqqoslash usullari", "Kesmalarni uch usulda taqqoslash mumkin:\n1) chamalab;\n2) o‘lchovlarni ustiga qo‘yib;\n3) chizg‘ich yordamida.",
             9, "Kesmalarni quyidagicha taqqoslash mumkin", figs=[one(9, 1), one(9, 2), one(9, 3)]),
        card("Kesma bo‘laklari", "$C$ nuqta $AB$ kesmada yotsa: $AC + CB = AB$.\n\nShundan teskari misollar: $AB - AC = CB$, $AB - CB = AC$.",
             9, "kesmalarning uzunligini", figs=[one(9, 4), one(10, 1)]),
    ],
    examples=[
        ex("Gilam popugi",
           "Chevar gilamning hamma tomonlarini popuk bilan bezamoqchi. Gilamning tomonlari 23 dm, 20 dm, 23 dm va 20 dm. Qancha popuk kerak?",
           ["$23 + 20 = 43$.", "$43 + 23 = 66$.", "$66 + 20 = 86$."],
           "86 dm", 10, "Chevar gilamning hamma tomonlarini", fig=one(10, 3)),
    ],
    qs=[
        num("$NT = 3$ cm, $TM = 7$ cm. $NM = NT + TM$ necha santimetr?", "10",
            ["$3 + 7 = 10$."], 10, "Kesmalarning uzunliklarini o'lchang", fig=one(10, 1)),
        num("$NM = 10$ cm, $NT = 3$ cm. $TM = NM - NT$ necha santimetr?", "7",
            ["$10 - 3 = 7$."], 10, "Kesmalarning uzunliklarini o'lchang", fig=one(10, 1)),
        num("$2\\text{ dm }3\\text{ cm} = \\square\\text{ cm}$", "23",
            ["$2\\text{ dm} = 20\\text{ cm}$.", "$20 + 3 = 23$."], 10, "Bo'sh katakchalarni to'ldiring", fig=one(10, 2)),
        num("$47\\text{ cm} = 4\\text{ dm }\\square\\text{ cm}$", "7",
            ["$47 = 40 + 7$, $40\\text{ cm} = 4\\text{ dm}$."], 10, "Bo'sh katakchalarni to'ldiring", fig=one(10, 2)),
        ch("Uzunligi 5 cm, 1 cm va 3 cm bo‘lgan kesmalardan uchburchak yasash mumkinmi?",
           ["Yo‘q: $1 + 3 = 4$, bu 5 dan kichik", "Ha, har doim mumkin", "Ha, chunki $5 > 3$"],
           ["Ikki qisqa kesma birga 4 cm, uzuni esa 5 cm.", "Ular uchlari bilan tutasha olmaydi."],
           10, "Buning imkoni bormi", fig=one(10, 4)),
        ch("Chizg‘ichsiz, ko‘z bilan taqqoslash qanday ataladi?", ["Chamalab", "Ustiga qo‘yib", "Chizg‘ich yordamida"],
           ["Ko‘z bilan taxminan baholash — chamalash."], 9, "Kesmalarni quyidagicha taqqoslash mumkin", fig=one(9, 2)),
    ])

# 115-mavzu -------------------------------------------------------------
lesson(
    "Siniq chiziqning uzunligi",
    figures=B.figs(11, 12),
    cards=[
        card("Siniq chiziq", "Siniq chiziq bir nechta **bo‘g‘in**dan iborat. Bo‘g‘inlar — uchlari bilan ketma-ket tutashgan kesmalar.",
             11, "siniq chiziq bo‘g‘inlari", figs=[one(11, 2), one(11, 5)]),
        card("Siniq chiziqning uzunligi", "Siniq chiziqning uzunligi uning bo‘g‘inlari uzunliklari **yig‘indisiga** teng.\n\n"
             "Masalan, bo‘g‘inlari 3 cm, 2 cm va 4 cm bo‘lsa: $3 + 2 + 4 = 9$ cm.",
             11, "Siniq chiziqning uzunligi uning", figs=[one(11, 4), one(12, 1)]),
    ],
    examples=[
        ex("Yashirin so‘z",
           "X, A, D, A, T, R harflari ostida 5, 2, 1, 4, 6, 3 sonlari yozilgan. Harflarni sonlar tartibida (1 dan 6 gacha) yozing.",
           ["1 — D, 2 — A, 3 — R, 4 — A, 5 — X, 6 — T."],
           "DARAXT", 11, "siniq chiziq bo‘g‘inlari uzunligi", fig=one(11, 1)),
    ],
    qs=[
        ch("U, A, T, B harflari ostida 2, 4, 3, 1 sonlari. Harflarni 1 dan 4 gacha tartibda yozing.", ["BUTA", "TUBA", "UTAB", "BATU"],
           ["1 — B, 2 — U, 3 — T, 4 — A."], 11, "siniq chiziq bo‘g‘inlari uzunligi", fig=one(11, 1)),
        num("Vagon derazalarida: 5, 6, 8, 11, 15, 20, 26, 33, 41, 50, … Keyingi son qaysi?", "60",
            ["Farqlar: 1, 2, 3, 4, 5, 6, 7, 8, 9.", "Keyingisi 10 ga ortadi: $50 + 10 = 60$."], 12, "Vagonlarning bo‘sh derazalarini", fig=one(12, 3)),
        num("Shu qatorda 60 dan keyingi son qaysi?", "71",
            ["Endi 11 ga ortadi: $60 + 11 = 71$."], 12, "Vagonlarning bo‘sh derazalarini", fig=one(12, 3)),
        num("Siniq chiziqning bo‘g‘inlari 3 cm, 2 cm va 4 cm. Siniq chiziqning uzunligi necha santimetr?", "9",
            ["$3 + 2 + 4 = 9$."], 12, "Siniq chiziqning uzunligini toping", fig=one(12, 1)),
        ch("Toshkent metropoliteni xaritasida yo‘llar qanday chiziqlar bilan tasvirlangan?",
           ["Siniq chiziqlar", "Egri chiziqlar", "Bitta to‘g‘ri chiziq"],
           ["Har bir yo‘l bir nechta to‘g‘ri bo‘lakdan iborat — bu siniq chiziq."], 11, "Toshkent metropoliteni", fig=one(11, 3)),
        ch("Siniq chiziqning har bir to‘g‘ri bo‘lagi nima deyiladi?", ["Bo‘g‘in", "Burchak", "Nuqta"],
           ["Siniq chiziq bo‘g‘inlardan tuzilgan."], 11, "siniq chiziq bo‘g‘inlari", fig=one(11, 2)),
    ])

finish()
