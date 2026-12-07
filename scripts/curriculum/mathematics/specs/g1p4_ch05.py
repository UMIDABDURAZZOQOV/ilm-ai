"""Matematika 1-sinf, 4-qism: kitobdagi 137-141-mavzular (tenglamalar, tenglamaning ildizi, masalalarni tenglama bilan
yechish, o'zaro teskari masalalar), qism ichida 26-30-darslar. PDF 55-64."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 4)
one = B.one

start("math-uz-g1-p4", 5, "Tenglamalar",
      "grade1/g1p4-ch05-tenglamalar.json", first=26)

# 137-mavzu -------------------------------------------------------------
lesson(
    "Tenglama va noma’lum son",
    figures=B.figs(55, 56),
    cards=[
        card("Tenglama nima", "**Tenglama** — sonlardan biri noma’lum bo‘lgan tenglik.\n\n"
             "Noma’lum son harf bilan belgilanadi: $63 + x = 78$.",
             55, "Tenglama bu — sonlardan biri noma’lum", figs=[one(55, 1), one(55, 2)]),
        card("Komponentlarni harf bilan yozamiz", "Tenglikdagi bitta sonni harf bilan almashtirsak, tenglama hosil bo‘ladi.\n\n"
             "$14 + 12 = 26$ da 1-qo‘shiluvchini almashtiramiz: $a + 12 = 26$. "
             "$18 - 8 = 10$ da ayriluvchini almashtiramiz: $18 - b = 10$.",
             55, "Tengliklarda ko‘rsatilgan komponentlarni lotin harflari bilan", figs=[one(55, 4), one(55, 5)]),
    ],
    examples=[
        ex("Bo‘tqa tanlagan o‘quvchilar",
           "78 nafar o‘quvchi bo‘tqa tanladi. Ulardan 63 nafari guruch bo‘tqasini tanladi. Necha nafar bola bug‘doy bo‘tqasini yedi?",
           ["Tenglama: $63 + x = 78$.", "Noma’lum qo‘shiluvchi: $x = 78 - 63$.", "$x = 15$."],
           "15 nafar", 55, "Nonushtaga birinchi sinflarning 78 nafar", fig=one(55, 3)),
    ],
    qs=[
        num("Rasmda: $4 + x = 14$. $x$ nechaga teng?", "10",
            ["$x = 14 - 4 = 10$."], 55, "Rasmga qarab tenglamalar tuzing", fig=one(55, 5)),
        num("Rasmda: $x + 8 + 4 = 23$. $x$ nechaga teng?", "11",
            ["$8 + 4 = 12$.", "$x = 23 - 12 = 11$."], 55, "Rasmga qarab tenglamalar tuzing", fig=one(55, 5)),
        num("$41 + \\square = 55$. Katakka qaysi son yoziladi?", "14",
            ["$55 - 41 = 14$."], 56, "Bo‘sh kataklarga tushirib qoldirilgan sonlarni yozing", fig=one(56, 1)),
        num("$84 - \\square = 52$. Katakka qaysi son yoziladi?", "32",
            ["$84 - 52 = 32$."], 56, "Bo‘sh kataklarga tushirib qoldirilgan sonlarni yozing", fig=one(56, 1)),
        num("$\\square - 12 = 10$. Katakka qaysi son yoziladi?", "22",
            ["Kamayuvchi = ayirma + ayriluvchi: $10 + 12 = 22$."], 56,
            "Bo‘sh kataklarga tushirib qoldirilgan sonlarni yozing", fig=one(56, 1)),
        num("Oshxonaga 28 litr qatiq keltirildi, tushlikka 16 litr qoldi. Nonushtada necha litr ishlatilgan? ($28 - x = 16$)", "12",
            ["Noma’lum ayriluvchi: $x = 28 - 16 = 12$."], 56, "Maktab oshxonasiga 28 litr", fig=one(56, 2)),
        num("Oshxonada 18 litr sharbat tayyorlandi, 12 litri olma sharbati. Necha litr nok sharbati?", "6",
            ["$12 + x = 18$.", "$x = 18 - 12 = 6$."], 56, "Oshxonada 18 litr sharbat", fig=one(56, 3)),
        num("Tarozida: $x$ kg pomidor va 2 kg tosh bir pallada, ikkita 5 kg tosh ikkinchisida. $x$ nechaga teng?", "8",
            ["$x + 2 = 5 + 5 = 10$.", "$x = 10 - 2 = 8$."], 56, "Rasmga qarab tenglama tuzing va uni yeching",
            fig=one(56, 4)),
    ])

# 138-mavzu -------------------------------------------------------------
lesson(
    "Tenglamani yechish algoritmi",
    figures=B.figs(57, 58),
    cards=[
        card("Algoritm", "1. Tenglamani yozing.\n2. Butun yoki uning qismi noma’lum ekanligini aniqlang.\n"
             "3. Noma’lum komponentni topish qoidasini eslang.\n4. Hisoblang.\n"
             "5. Noma’lum son nimaga teng ekanini yozing.\n6. Tekshiring.",
             57, "Noma’lum komponentni topish qoidasini eslang", figs=[one(57, 2)]),
        card("Butun va qismlar", "Noma’lum **qism** (qo‘shiluvchi) bo‘lsa — butundan ma’lum qismni ayiramiz: $8 + x = 12$, $x = 12 - 8 = 4$.\n\n"
             "Noma’lum **butun** (kamayuvchi) bo‘lsa — qismlarni qo‘shamiz: $x - 3 = 4$, $x = 4 + 3 = 7$.",
             58, "Sxemalarga qarab tenglamalar tuzing", figs=[one(58, 1)]),
    ],
    examples=[
        ex("Ko‘katlar",
           "Oshpaz 10 bog‘lam shivit, 10 bog‘lam selder va 20 bog‘lam kashnich ishlatdi. Sovutgichda 30 bog‘lam qoldi. Hammasi bo‘lib nechta bog‘lam bo‘lgan?",
           ["Ishlatildi: $10 + 10 + 20 = 40$.", "Tenglama: $x - 40 = 30$.", "Noma’lum kamayuvchi: $x = 30 + 40 = 70$."],
           "70 bog‘lam", 58, "Sovutgichda shivit, kashnich, selder"),
    ],
    qs=[
        ch("Qaysi yozuv **tenglama**?", ["$70 + x = 75$", "$18 + x$", "$56 + x > 70$"],
           ["Tenglama — noma’lum son qatnashgan **tenglik**.", "$18 + x$ — ifoda, $56 + x > 70$ — tengsizlik."],
           57, "Tenglamalarni toping va ularni yeching", fig=one(57, 3)),
        num("$70 + x = 75$. $x = ?$", "5",
            ["$x = 75 - 70 = 5$.", "Tekshiruv: $70 + 5 = 75$."], 57, "Tenglamalarni toping va ularni yeching", fig=one(57, 3)),
        num("Sabina likopchadagi mevalardan 3 tasini oldi, 4 ta qoldi. Likopchada nechta meva bo‘lgan?", "7",
            ["$x - 3 = 4$.", "$x = 4 + 3 = 7$."], 57, "mevalardan 3 tasini olgandan so"),
        num("Likopchada 6 ta nokli va bir nechta malinali kulcha bor, hammasi 11 ta. Malinali kulcha nechta?", "5",
            ["$6 + x = 11$.", "$x = 11 - 6 = 5$."], 57, "Likopchada 6 ta nokli hamda bir nechta malinali"),
        num("Songa 7 qo‘shildi, natijada 49 hosil bo‘ldi. Bu qaysi son?", "42",
            ["$x + 7 = 49$.", "$x = 49 - 7 = 42$."], 57, "Songa 7 qo'shildi, natijada 49 hosil"),
        num("Sxema: butun 25, qismlar $x$ va 11. $x = ?$", "14",
            ["$x + 11 = 25$.", "$x = 25 - 11 = 14$."], 58, "Sxemalarga qarab tenglamalar tuzing", fig=one(58, 1)),
        num("$AC = 3$ cm, $AB = 7$ cm, $C$ nuqta $A$ va $B$ orasida. $CB$ necha sm?", "4",
            ["$AC + CB = AB$: $3 + x = 7$.", "$x = 7 - 3 = 4$."], 58, "Rasmga qarab bo'shliqlarni to‘ldiring", fig=one(58, 2)),
    ])

# 139-mavzu -------------------------------------------------------------
lesson(
    "O‘zgaruvchi va tenglamaning ildizi",
    figures=B.figs(59, 60),
    cards=[
        card("O‘zgaruvchi", "Harf bilan belgilangan noma’lum son **o‘zgaruvchi** deyiladi.\n\nMasalan, $25 + x = 48$ da $x$ — o‘zgaruvchi.",
             59, "Harf bilan belgilangan noma’lum songa", figs=[one(59, 1), one(59, 2)]),
        card("Tenglamaning ildizi", "To‘g‘ri tenglik hosil bo‘lishi uchun noma’lum son o‘rniga qo‘yilgan son tenglamaning **ildizi** deyiladi.\n\n"
             "$25 + x = 48$ ning ildizi $x = 23$, chunki $25 + 23 = 48$.",
             59, "son tenglamaning ildizi deyiladi", figs=[one(59, 2), one(60, 2)]),
    ],
    examples=[
        ex("Bog‘dagi qarag‘aylar",
           "Bog‘da 23 ta chinor, 21 ta zarang, 5 ta eman va bir nechta qarag‘ay o‘sadi. Hammasi 79 tup. Qarag‘aylar nechta?",
           ["Tenglama: $23 + 21 + 5 + x = 79$.", "$23 + 21 + 5 = 49$, demak $49 + x = 79$.", "$x = 79 - 49 = 30$."],
           "30 ta qarag‘ay", 59, "Agar bog‘da 79 tup daraxt bo'lsa", fig=one(59, 3)),
    ],
    qs=[
        num("$25 + x = 48$ tenglamaning ildizi nechaga teng?", "23",
            ["$x = 48 - 25 = 23$."], 59, "son tenglamaning ildizi deyiladi", fig=one(59, 1)),
        num("Sxema: qismlar 3 va 7, butun $x$. $x = ?$", "10",
            ["$x = 3 + 7 = 10$."], 59, "Tenglamalardan foydalanib sxemalarni", fig=one(59, 4)),
        num("$12 + x = 32$ ning ildizini toping.", "20",
            ["$x = 32 - 12 = 20$."], 59, "Ildizini topishga urinib ko'ring", fig=one(59, 4)),
        num("$45 - x = 22$ ning ildizini toping.", "23",
            ["Noma’lum ayriluvchi: $x = 45 - 22 = 23$."], 59, "Ildizini topishga urinib ko'ring", fig=one(59, 4)),
        num("$49 - x = 35$. $x = ?$", "14",
            ["$x = 49 - 35 = 14$.", "Tekshiruv: $49 - 14 = 35$."], 60, "Namunaga qarab tenglamalarni yeching", fig=one(60, 2)),
        num("$x - 57 = 21$. $x = ?$", "78",
            ["Noma’lum kamayuvchi: $x = 21 + 57 = 78$."], 60, "Namunaga qarab tenglamalarni yeching", fig=one(60, 2)),
        num("Raqamli kvadrat: 2-qatorda 6, 1 va bo‘sh katak, qator yig‘indisi 11. Bo‘sh katakda qaysi son?", "4",
            ["$6 + 1 + x = 11$.", "$x = 11 - 7 = 4$."], 59, "o'zgaruvchi ildiz", fig=one(59, 1)),
    ])

# 140-mavzu -------------------------------------------------------------
lesson(
    "Masalalarni tenglamalar yordamida yechish",
    figures=B.figs(61, 62),
    cards=[
        card("Bitta rasm — to‘rtta tenglik", "Futbolchilar $F$, atletikachilar $A$, hammasi sportchilar $S$ bo‘lsin:\n\n"
             "$F + A = S$, $A + F = S$, $A = S - F$, $F = S - A$.\n\nMasalan: $6 + 10 = 16$, $10 = 16 - 6$, $6 = 16 - 10$.",
             61, "4 ta tenglik tuzing", figs=[one(61, 1), one(61, 2)]),
        card("Masaladan tenglamaga", "Noma’lumni $x$ bilan belgilaymiz, masaladagi bog‘lanishni tenglik qilib yozamiz va yechamiz.\n\n"
             "Sxemada butun 7, qismlar 3 va $x$: $3 + x = 7$, $x = 4$.",
             62, "Sxema bo‘yicha masala tuzing va uni yeching", figs=[one(62, 1)]),
    ],
    examples=[
        ex("Sport belgilari",
           "Feruz 15 ta sport belgisini tasvirladi. Feruz va Komil birgalikda 37 ta belgi tasvirlagan. Komil nechta belgi tasvirlagan?",
           ["Tenglama: $15 + x = 37$.", "$x = 37 - 15 = 22$."],
           "22 ta", 61, "Feruz 15 ta belgi tasvirlagan", fig=one(61, 3)),
    ],
    qs=[
        num("Ommaviy kurashda 10 nafar, milliy kurashda 6 nafar kurashchi qatnashdi. Jami necha nafar?", "16",
            ["$10 + 6 = 16$."], 62, "Musobaqada ommaviy kurash bo'yicha 10 nafar"),
        num("Musobaqada 16 nafar sportchi, milliy kurashda 6 nafar. Ommaviy kurashda necha nafar?", "10",
            ["$x + 6 = 16$.", "$x = 16 - 6 = 10$."], 62, "Musobaqada 16 nafar sportchi qatnashdi"),
        num("Ommaviy kurashda 10 nafar, jami 16 nafar. Milliy kurashda necha nafar?", "6",
            ["$10 + x = 16$.", "$x = 16 - 10 = 6$."], 62, "Ommaviy kurashda 10 nafar sportchi qatnashdi"),
        num("Sxema: butun 7, qismlar 3 va $x$. $x = ?$", "4",
            ["$3 + x = 7$, $x = 7 - 3 = 4$."], 62, "Sxema bo‘yicha masala tuzing va uni yeching", fig=one(62, 1)),
        num("Soddalashtirib yeching: $3 + 5 + x = 18$", "10",
            ["$3 + 5 = 8$, $8 + x = 18$.", "$x = 18 - 8 = 10$."], 62, "Tenglamalarni soddalashtiring va ularni yeching",
            fig=one(62, 2)),
        num("Soddalashtirib yeching: $x + 4 + 8 = 20$", "8",
            ["$4 + 8 = 12$, $x + 12 = 20$.", "$x = 20 - 12 = 8$."], 62, "Tenglamalarni soddalashtiring va ularni yeching",
            fig=one(62, 2)),
        num("Soddalashtirib yeching: $2 + x + 10 = 17$", "5",
            ["$2 + 10 = 12$, $x + 12 = 17$.", "$x = 17 - 12 = 5$."], 62, "Tenglamalarni soddalashtiring va ularni yeching",
            fig=one(62, 2)),
        num("Rasmda 6 ta futbolchi va 10 ta atletikachi bor. $F = S - A$ bo‘yicha: $16 - 10 = ?$", "6",
            ["$16 - 10 = 6$ — futbolchilar soni."], 61, "4 ta tenglik tuzing", fig=one(61, 2)),
    ])

# 141-mavzu -------------------------------------------------------------
lesson(
    "O‘zaro teskari masalalar",
    figures=B.figs(63, 64),
    cards=[
        card("Teskari masalalar", "Bir masalaning javobi ikkinchisida berilgan, berilgan son esa noma’lum bo‘lsa, ular **o‘zaro teskari masalalar**.\n\n"
             "10 ta keglidan 3 tasi urildi — 7 ta qoldi. 7 tasi qolgan bo‘lsa, $10 - 7 = 3$ tasi urilgan. "
             "3 tasi urilib, 7 tasi qolgan bo‘lsa, dastlab $3 + 7 = 10$ ta bo‘lgan.",
             63, "Nozim klubda bouling o'ynadi", figs=[one(63, 1)]),
        card("Bor edi — ketdi — qoldi", "“Bor edi”, “olindi (ishlatildi)”, “qoldi” masalalarida:\n\n"
             "bor edi − olindi = qoldi; olindi = bor edi − qoldi; bor edi = olindi + qoldi.",
             63, "Qancha kitob olindi? Tenglama tuzing", figs=[one(63, 2), one(64, 2)]),
    ],
    examples=[
        ex("Buzilgan o‘yinchoqlar",
           "Bor edi 18 ta o‘yinchoq, bir nechtasi buzildi, 16 tasi qoldi. Nechta o‘yinchoq buzildi?",
           ["Tenglama: $18 - x = 16$.", "Noma’lum ayriluvchi: $x = 18 - 16 = 2$."],
           "2 ta", 63, "Bor edi — 18 ta o‘yinchoq", fig=one(63, 3)),
    ],
    qs=[
        num("10 ta keglidan 3 tasi urildi. Yo‘lakchada nechta kegli qoldi?", "7",
            ["$10 - 3 = 7$."], 63, "Nozim klubda bouling o'ynadi"),
        num("Keglilar 10 ta, urilmaganlari 7 ta. Nozim nechta keglini urgan?", "3",
            ["$10 - 7 = 3$."], 63, "urilmagan keglilar"),
        num("Nozim 3 ta keglini urdi, 7 tasi qoldi. Dastlab nechta kegli bo‘lgan?", "10",
            ["$3 + 7 = 10$."], 63, "Dastlab nechta kegli bo’lgan"),
        num("$18 - x = 11$. $x = ?$", "7",
            ["Noma’lum ayriluvchi: $x = 18 - 11 = 7$."], 64, "Ularda qaysi komponentlar", fig=one(64, 1)),
        num("$26 + x = 79$. $x = ?$", "53",
            ["Noma’lum qo‘shiluvchi: $x = 79 - 26 = 53$."], 64, "Ularda qaysi komponentlar", fig=one(64, 1)),
        num("$x - 54 = 21$. $x = ?$", "75",
            ["Noma’lum kamayuvchi: $x = 21 + 54 = 75$."], 64, "Ularda qaysi komponentlar", fig=one(64, 1)),
        ch("$x - 54 = 21$ tenglamada qaysi komponent noma’lum?", ["Kamayuvchi", "Ayriluvchi", "Ayirma"],
           ["$x$ ayirishda birinchi turibdi — u kamayuvchi."], 64, "Ularda qaysi komponentlar", fig=one(64, 1)),
        num("Uchta raketka birgalikda 30 ga teng. Bitta raketka nechaga teng?", "10",
            ["$10 + 10 + 10 = 30$."], 64, "Noma’lum narsani toping", fig=one(64, 4)),
    ])

finish()
