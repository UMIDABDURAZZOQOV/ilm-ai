"""Matematika 1-sinf, 4-qism: kitobdagi 142-144-mavzular (takrorlash), qism ichida 31-33-darslar. PDF 65-70."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 4)
one = B.one

start("math-uz-g1-p4", 6, "Takrorlash",
      "grade1/g1p4-ch06-takrorlash.json", first=31)

# 142-mavzu -------------------------------------------------------------
lesson(
    "Takrorlash: murakkab masalalar va kattaliklar",
    figures=B.figs(65, 66),
    cards=[
        card("Murakkab masala", "Murakkab masala bir necha amal bilan yechiladi.\n\n"
             "Uchta tokchada 78 quti bor, birinchisida 23, ikkinchisida 34 quti. Avval ma’lum qismlarni qo‘shamiz: $23 + 34 = 57$, "
             "keyin butundan ayiramiz: $78 - 57 = 21$.",
             65, "Masalani sxema bo‘yicha yeching", figs=[one(65, 1), one(65, 2)]),
        card("Kattaliklar va atamalar", "1 detsimetr = 10 cm. Uzunlikni chizg‘ich yoki ruletka bilan, massani tarozi bilan o‘lchaymiz.\n\n"
             "Yig‘indining komponentlari — **qo‘shiluvchilar**. Ayirma **ayirish** amali bilan topiladi.",
             66, "Juftliklarni toping", figs=[one(66, 2)]),
    ],
    examples=[
        ex("Tish pastasi",
           "Birinchi tokchada 23 quti, ikkinchisida 34 quti tish pastasi bor. Uchta tokchada 78 quti bo‘lsa, uchinchisida nechta?",
           ["Ikki tokchada: $23 + 34 = 57$.", "Uchinchisida: $78 - 57 = 21$."],
           "21 quti", 65, "Supermarket rastasining birinchi tokchasida 23 quti", fig=one(65, 2)),
    ],
    qs=[
        num("$75 - 14 = ?$", "61",
            ["$75 - 14 = 61$."], 65, "Hisoblang va javoblarni o'sish tartibida joylashtiring", fig=one(65, 3)),
        num("$35 + 41 = ?$", "76",
            ["$35 + 41 = 76$."], 65, "Hisoblang va javoblarni o'sish tartibida joylashtiring", fig=one(65, 3)),
        ch("Javoblarni o‘sish tartibida joylashtirsak, qaysi so‘z hosil bo‘ladi? (I 65−40, G 10+11, G 68−34, N 75−14, I 59−13, A 35+41, E 24+34, Y 87−34)",
           ["GIGIYENA", "GIYGIENA", "IGIGYENA"],
           ["Javoblar: G 21, I 25, G 34, I 46, Y 53, E 58, N 61, A 76.", "Tartib bo‘yicha: G-I-G-I-Y-E-N-A."],
           65, "Hisoblang va javoblarni o'sish tartibida joylashtiring", fig=one(65, 3)),
        num("Tokchada 19 ta sochiq bor, 8 tasi hammom uchun. Qo‘l artadiganlari nechta?", "11",
            ["$19 - 8 = 11$."], 65, "Tokchada 19 ta sochiq bor"),
        ch("1 detsimetr nechaga teng?", ["10 cm", "1 cm", "100 cm"],
           ["$1\\text{ dm} = 10\\text{ cm}$."], 66, "Juftliklarni toping", fig=one(66, 2)),
        ch("Massa nima bilan o‘lchanadi?", ["Tarozi bilan", "Chizg‘ich bilan", "Ruletka bilan"],
           ["Massani tarozi o‘lchaydi."], 66, "Juftliklarni toping", fig=one(66, 2)),
        ch("Qator: taroq, tish cho‘tkalari, tish pastasi, taroq, … Keyingi narsa nima?",
           ["Tish cho‘tkalari", "Tish pastasi", "Taroq"],
           ["Narsalar shu tartibda takrorlanadi: taroq → cho‘tkalar → pasta."], 66,
           "Narsalarning qatorini o‘ng va chap tomon", fig=one(66, 1)),
    ])

# 143-mavzu -------------------------------------------------------------
lesson(
    "Takrorlash: qismlar, butun va harfiy ifodalar",
    figures=B.figs(67, 68),
    cards=[
        card("Qism va butun", "Butun noma’lum bo‘lsa — qismlarni qo‘shamiz. Qism noma’lum bo‘lsa — butundan ma’lum qismni ayiramiz.\n\n"
             "27 o‘quvchidan 16 tasi somsa yedi: $16 + x = 27$, $x = 27 - 16 = 11$.",
             67, "Masalaga tenglama", figs=[one(67, 1)]),
        card("Ifodalarni o‘qiymiz", "$a - (d + c)$ — sondan yig‘indini ayirish.\n\n$b + (r + s)$ — songa yig‘indini qo‘shish.\n\n"
             "$(k - m) - l$ — sonni ayirmadan ayirish. $(f + l) + t$ — sonni yig‘indiga qo‘shish. $k - (v - x)$ — sondan ayirmani ayirish.",
             68, "Ifoda bilan uning yozuvni tutashtiring", figs=[one(68, 3)]),
    ],
    examples=[
        ex("Yashiringan so‘z",
           "T 32+23, L 89−38, O 22+73, R 58−21, A 34+30, A 22+24, D 89−13. Javoblarni kamayish tartibida qo‘ying va so‘zni toping.",
           ["Javoblar: T 55, L 51, O 95, R 37, A 64, A 46, D 76.",
            "Kamayish tartibida: 95, 76, 64, 55, 51, 46, 37.", "Harflar: O-D-A-T-L-A-R."],
           "ODATLAR", 67, "Javoblarni kamayish", fig=one(67, 2)),
    ],
    qs=[
        num("Sinfda 27 nafar o‘quvchi, 16 nafari somsa yedi. Necha nafari somsa yemagan?", "11",
            ["$16 + x = 27$.", "$x = 27 - 16 = 11$."], 67, "Sinfda 27 nafar"),
        num("$89 - 38 = ?$", "51",
            ["$89 - 38 = 51$."], 67, "Javoblarni kamayish", fig=one(67, 2)),
        num("$22 + 73 = ?$", "95",
            ["$22 + 73 = 95$."], 67, "Javoblarni kamayish", fig=one(67, 2)),
        num("$(28 + 10) + 20 = ?$ (litr)", "58",
            ["$28 + 10 = 38$.", "$38 + 20 = 58$."], 68, "Sonni yig'indiga qo'shish", fig=one(68, 2)),
        num("$99 - (45 + 32) = ?$", "22",
            ["$45 + 32 = 77$.", "$99 - 77 = 22$."], 68, "Ifoda bilan uning yozuvni tutashtiring", fig=one(68, 2)),
        num("$54 + (24 - 12) = ?$", "66",
            ["$24 - 12 = 12$.", "$54 + 12 = 66$."], 68, "Ifoda bilan uning yozuvni tutashtiring", fig=one(68, 2)),
        ch("$a - (d + c)$ qanday o‘qiladi?", ["Sondan yig‘indini ayirish", "Songa yig‘indini qo‘shish", "Sondan ayirmani ayirish"],
           ["$a$ sonidan $(d + c)$ yig‘indi ayirilyapti."], 68, "Ifoda bilan uning yozuvni tutashtiring", fig=one(68, 3)),
        ch("Zanjirni davom ettiring: A D F H J L N …", ["P", "O", "Q"],
           ["D dan boshlab har safar bitta harf tashlab ketiladi: N dan keyin O tashlanadi — P."], 68,
           "Qonuniyatni toping va zanjirni davom ettiring"),
    ])

# 144-mavzu -------------------------------------------------------------
lesson(
    "Takrorlash: kesma qismlari va tenglamalar",
    figures=B.figs(69, 70),
    cards=[
        card("Kesma va uning qismlari", "$AB$ kesmada $C$ va $D$ nuqtalar bo‘lsa, kesmalar: $AC, AD, AB, CD, CB, DB$ — jami 6 ta.\n\n"
             "$AB$ ni qismlar yig‘indisi qilib yozamiz: $AB = AC + CB = AD + DB = AC + CD + DB$.",
             69, "AB kesma С va D nuqtalar bilan qismlarga", figs=[one(69, 1), one(69, 3)]),
        card("O‘zingizni tekshiring", "Qo‘shish bilan **butunni** topishga doir masalalar yechiladi. "
             "Ayirish komponenti — **kamayuvchi**. Hajm **litr** bilan o‘lchanadi.\n\n"
             "$x + 5 = 20$ ning yechimi: $x = 20 - 5$. $x - 5 = 10$ da $x$ **qo‘shish** bilan topiladi.",
             70, "tenglamaning yechimi", figs=[one(70, 1)]),
    ],
    examples=[
        ex("Yashiringan so‘z",
           "Jadvaldagi ifodalarni hisoblang, faqat juft javoblarni o‘sish tartibida joylashtiring.",
           ["Juft javoblar: S 22, A 48, Y 54, O 60, H 76, A 88, T 98.", "Toq javoblar (D 21, K 19, Q 63, J 17, B 11) olinmaydi.",
            "So‘z: S-A-Y-O-H-A-T."],
           "SAYOHAT", 69, "Juft sonlarni o'sish tartibida joylashtiring", fig=one(69, 2)),
    ],
    qs=[
        num("$(12 + 57) - 21 = ?$", "48",
            ["$12 + 57 = 69$.", "$69 - 21 = 48$."], 69, "Juft sonlarni o'sish tartibida joylashtiring", fig=one(69, 2)),
        num("$54 + (99 - 77) = ?$", "76",
            ["$99 - 77 = 22$.", "$54 + 22 = 76$."], 69, "Juft sonlarni o'sish tartibida joylashtiring", fig=one(69, 2)),
        num("Dam olish maskaniga 20 kishi keldi, hozir 56 kishi. Dastlab necha kishi bo‘lgan?", "36",
            ["$x + 20 = 56$.", "$x = 56 - 20 = 36$."], 69, "Dam olish maskaniga 20 kishi keldi"),
        num("$AB$ kesma $C$ va $D$ nuqtalar bilan qismlarga bo‘lingan. Nechta kesma hosil bo‘ldi?", "6",
            ["$AC, AD, AB, CD, CB, DB$ — 6 ta."], 69, "Nechta kesma hosil bo'ldi", fig=one(69, 3)),
        ch("Ayirish komponenti qaysi?", ["Kamayuvchi", "Yig‘indi", "Qo‘shiluvchi"],
           ["Ayirish komponentlari: kamayuvchi va ayriluvchi."], 70, "Ayirish komponenti"),
        ch("$x + 5 = 20$ tenglamaning yechimi:", ["$x = 20 - 5$", "$x = 20 + 5$", "$20 = x - 5$"],
           ["Noma’lum qo‘shiluvchi: yig‘indidan ma’lum qo‘shiluvchi ayiriladi."], 70, "tenglamaning yechimi"),
        ch("$x - 5 = 10$ tenglamada $x$ qanday amal bilan topiladi?", ["Qo‘shish bilan", "Ayirish bilan", "Taqqoslash bilan"],
           ["Noma’lum kamayuvchi: $x = 10 + 5$."], 70, "tenglamada x qanday amal bilan topiladi"),
        ch("Zanjir: to‘q sariq doira, ko‘k uchburchak, yashil doira, to‘q sariq uchburchak, ko‘k doira, … Keyingisi?",
           ["Yashil uchburchak", "Yashil doira", "Ko‘k uchburchak"],
           ["Shakllar navbatma-navbat: doira, uchburchak.", "Ranglar takrorlanadi: to‘q sariq, ko‘k, yashil."], 70,
           "Qonuniyatni aniqlang va zanjirni davom ettiring", fig=one(70, 2)),
    ])

finish()
