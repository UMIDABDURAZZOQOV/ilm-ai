"""Matematika 3-sinf, 2-qism: kesma, perimetr va yuz — kitobdagi 62-68-mavzular, yakuniy dars va mantiqiy masalalar. PDF 73-98."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 2)
one = B.one

start("math-uz-g3-p2", 4, "Kesma, perimetr va yuz",
      "grade3/g3p2-ch04-kesma-perimetr-yuz.json", first=24)


# 62-mavzu ------------------------------------------------------------
lesson(
    "Kesmani teng bo‘laklarga bo‘lish",
    figures=B.figs(73, 74, 75),
    cards=[
        card("Kesmaning o‘rtasi",
             "Kesmaning o‘rtasini topish uchun uning uzunligini o‘lchab, teng ikkiga bo‘lamiz. Shu masofani kesmaning bir uchidan o‘lchab, nuqta qo‘yamiz — bu kesmaning o‘rtasi.\n\n"
             "Uzunlik teng ikkiga bo‘linmasa, kichikroq birlikka o‘tamiz: 7 cm $= 70$ mm, $70 : 2 = 35$ mm.",
             74, "Mana shu nuqta kesmaning", figs=[one(73, 1)]),
        card("Uzunlik birliklari",
             "1 km $= 1000$ m, 1 m $= 10$ dm $= 100$ cm.\n\n"
             "1 dm $= 10$ cm, 1 cm $= 10$ mm. Masalan, 456 cm $= 4$ m 5 dm 6 cm.",
             74, "Berilgan uzunliklarni"),
        card("Siniq chiziq uzunligi",
             "Siniq chiziqning uzunligi uning barcha bo‘g‘inlari uzunliklarining yig‘indisiga teng.\n\n"
             "Avval har bir bo‘g‘inni o‘lchaymiz, so‘ng ularni qo‘shamiz.",
             74, "siniq chiziqlarning uzunligini toping.", figs=[one(74, 1)]),
    ],
    examples=[
        ex("Hovuzni kengaytirish",
           "Kvadrat shaklidagi hovuzning har bir burchagida daraxt bor. Hovuzni kattalashtirish kerak: u kvadrat bo‘lib qolsin, daraxtlar esa kesilmasin. Nima qilish kerak?",
           ["Yangi kvadratni eski kvadratga nisbatan burib quramiz.", "Daraxtlar yangi kvadrat tomonlarining o‘rtasida, hovuz qirg‘og‘ida qoladi.",
            "Yangi hovuz eski hovuzdan 2 marta katta bo‘ladi."],
           "Yangi kvadratni burib quramiz — daraxtlar tomonlarining o‘rtasida qoladi", 75, "Bog‘da kvadrat shaklida hovuz", fig=one(75, 1)),
        ex("Uzunliklarni qo‘shish va ayirish",
           "Hisoblang: 4 m 17 cm + 7 m 21 cm − 12 dm 3 cm.",
           ["Hammasini santimetrga o‘tkazamiz: $417 + 721 - 123$.", "$417 + 721 = 1138$, $1138 - 123 = 1015$ cm.", "1015 cm $= 10$ m 15 cm."],
           "10 m 15 cm", 75, "Hisoblang. 4 m 17 cm"),
    ],
    qs=[
        num("Chuqurlik uchun ifodani hisoblang: $90 - 81 : 3$.", "63",
            ["Avval bo‘lish: $81 : 3 = 27$.", "$90 - 27 = 63$."],
            73, "Joyning nomini uning rasmi bilan"),
        ch("Tekislik $60 : 3 + 14$, Chuqurlik $90 - 81 : 3$, Tog‘ $13 \\cdot 5$, Tepalik $80 : 2 : 4$, Jarlik $(45 - 11) : 2$. Qaysi joyning ifodasi eng katta qiymatga ega?",
           ["Tog‘ (65)", "Chuqurlik (63)", "Tekislik (34)", "Jarlik (17)"],
           ["Qiymatlar: Tekislik 34, Chuqurlik 63, Tog‘ 65, Tepalik 10, Jarlik 17.", "Eng kattasi — 65, bu Tog‘."],
           73, "Joyning nomini uning rasmi bilan", fig=one(73, 2)),
        ch("456 cm ni metr, detsimetr va santimetrlarda ifodalang.",
           ["4 m 5 dm 6 cm", "45 m 6 dm", "4 m 56 dm", "4 m 6 dm 5 cm"],
           ["400 cm $= 4$ m, 50 cm $= 5$ dm.", "$456 = 400 + 50 + 6$: 4 m 5 dm 6 cm."],
           74, "Berilgan uzunliklarni"),
        num("7 km 342 m necha metr bo‘ladi?", "7342",
            ["7 km $= 7000$ m.", "$7000 + 342 = 7342$ m."],
            74, "Berilgan uzunliklarni"),
        num("6 dm 3 cm 2 mm necha millimetr bo‘ladi?", "632",
            ["6 dm $= 600$ mm, 3 cm $= 30$ mm.", "$600 + 30 + 2 = 632$ mm."],
            74, "Berilgan uzunliklarni"),
        num("Hazrati Sulton tog‘ining balandligi 4 643 m, u Katta Chimyondan 1 334 m baland. Katta Chimyon Beshtor tog‘idan 990 m past. Beshtor tog‘ining balandligi necha metr?", "4299",
            ["Katta Chimyon: $4643 - 1334 = 3309$ m.", "Beshtor: $3309 + 990 = 4299$ m."],
            75, "Beshtor tog‘ining balandligi necha metr?"),
        ch("To‘g‘ri to‘rtburchak har bir tomonining o‘rtasini belgilab, nuqtalarni birlashtirsak, qanday shakl hosil bo‘ladi?",
           ["Romb", "Uchburchak", "Doira", "Beshburchak"],
           ["To‘rtta o‘rta nuqta — to‘rtta uch, demak to‘rtburchak hosil bo‘ladi.", "Uning to‘rt tomoni ham teng: bu romb."],
           75, "Qanday shakl hosil"),
        num("Hisoblang: $(89$ dm 3 cm $-$ 2 m 7 dm 5 cm$) : 6$. Javobni santimetrda yozing.", "103",
            ["89 dm 3 cm $= 893$ cm, 2 m 7 dm 5 cm $= 275$ cm.", "$893 - 275 = 618$ cm, $618 : 6 = 103$ cm."],
            75, "Hisoblang. 4 m 17 cm"),
        num("ABCD siniq chiziqning bo‘g‘inlari: AB 4 cm 7 mm, BC 6 cm 3 mm, CD 3 cm 5 mm. Siniq chiziqning uzunligi necha millimetr?", "145",
            ["$47 + 63 + 35$ mm.", "$47 + 63 = 110$, $110 + 35 = 145$ mm, ya’ni 14 cm 5 mm."],
            75, "siniq chiziq yasang"),
        num("Hisoblang: $203 \\cdot 7 + (10186 + 12956) : 3 - 642 \\cdot 8$.", "3999",
            ["$203 \\cdot 7 = 1421$; $10186 + 12956 = 23142$, $23142 : 3 = 7714$.", "$642 \\cdot 8 = 5136$.", "$1421 + 7714 - 5136 = 3999$."],
            75, "Amallar tartibiga rioya"),
    ],
)

# 63-mavzu ------------------------------------------------------------
lesson(
    "To‘g‘ri to‘rtburchakning perimetri",
    figures=B.figs(76, 77, 78),
    cards=[
        card("Perimetr",
             "Shaklning barcha tomonlari uzunliklarining yig‘indisi uning perimetri deyiladi va $P$ harfi bilan belgilanadi.\n\n"
             "To‘g‘ri to‘rtburchakning qarama-qarshi tomonlari teng, shuning uchun $P = (a + b) \\cdot 2 = 2 \\cdot a + 2 \\cdot b$.",
             76, "barcha tomonlari uzunliklari yig‘indisini toping", figs=[one(76, 1)]),
        card("Noma’lum tomonni topish",
             "Perimetrni 2 ga bo‘lsak, ikki qo‘shni tomon yig‘indisi chiqadi: $a + b = P : 2$.\n\n"
             "Masalan, $P = 60$ cm, bir tomoni 22 cm: $60 : 2 = 30$, $30 - 22 = 8$ cm.",
             76, "kattaliklarni toping", figs=[one(76, 3)]),
    ],
    examples=[
        ex("To‘g‘ri to‘rtburchak perimetri",
           "Tomonlari 4 cm va 8 cm bo‘lgan to‘g‘ri to‘rtburchakning perimetrini toping. Uni detsimetr va santimetrlarda ifodalang.",
           ["$P = (4 + 8) \\cdot 2$.", "$12 \\cdot 2 = 24$ cm.", "24 cm $= 2$ dm 4 cm."],
           "24 cm = 2 dm 4 cm", 76, "barcha tomonlari uzunliklari yig‘indisini toping"),
        ex("Tenglama",
           "Tenglamani yeching: $40 + x = 600 - 150$.",
           ["O‘ng tomonni hisoblaymiz: $600 - 150 = 450$.", "$40 + x = 450$, $x = 450 - 40 = 410$.", "Tekshirish: $40 + 410 = 450$."],
           "$x = 410$", 78, "Tenglamalarni yeching."),
    ],
    qs=[
        ch("Tomonlari $a$ va $b$ bo‘lgan to‘g‘ri to‘rtburchak perimetrini qaysi formula to‘g‘ri hisoblaydi?",
           ["$P = 2 \\cdot (a + b)$", "$P = a + b$", "$P = a \\cdot b$", "$P = a + 2 \\cdot b$"],
           ["To‘g‘ri to‘rtburchakda ikkita $a$ va ikkita $b$ tomon bor.", "$P = a + b + a + b = 2 \\cdot (a + b)$."],
           76, "perimetrini hisoblash uchun", fig=one(76, 2)),
        num("To‘g‘ri to‘rtburchakning tomonlari 20 cm va 8 cm. Uning perimetri necha santimetr?", "56",
            ["$20 + 8 = 28$ cm.", "$P = 28 \\cdot 2 = 56$ cm."],
            76, "kattaliklarni toping"),
        num("To‘g‘ri to‘rtburchakning perimetri 60 cm, bir tomoni 22 cm. Ikkinchi tomoni necha santimetr?", "8",
            ["$60 : 2 = 30$ cm — ikki tomon yig‘indisi.", "$30 - 22 = 8$ cm."],
            76, "kattaliklarni toping"),
        num("To‘g‘ri to‘rtburchakning perimetri 40 cm, bir tomoni 6 cm. Ikkinchi tomoni necha santimetr?", "14",
            ["$40 : 2 = 20$ cm.", "$20 - 6 = 14$ cm."],
            76, "kattaliklarni toping"),
        num("Uy rejasida hammomning o‘lchamlari 3 m va 2 m 20 cm. Hammomning perimetri necha santimetr?", "1040",
            ["3 m $= 300$ cm, 2 m 20 cm $= 220$ cm.", "$P = (300 + 220) \\cdot 2 = 1040$ cm, ya’ni 10 m 40 cm."],
            77, "Har bir xonaning perimetrini toping.", fig=one(77, 1)),
        ch("Qaysi termometr yozgi issiq havoni ko‘rsatmoqda?",
           ["4-termometr", "1-termometr", "2-termometr", "3-termometr"],
           ["1- va 2-termometrlar 0 dan past — sovuq, qish.", "4-termometr 40 °C ga yaqin issiqni ko‘rsatadi — bu yoz."],
           77, "Tashqaridagi havo haroratini aniqlang.", fig=one(77, 2)),
        num("Bir shisha sutning massasi 800 g, yarim shisha sut bilan esa 450 g. Bo‘sh shishaning massasi necha gramm?", "100",
            ["Yarim shisha sut: $800 - 450 = 350$ g.", "Butun shisha sut: $350 \\cdot 2 = 700$ g.", "Bo‘sh shisha: $800 - 700 = 100$ g."],
            78, "Bo‘sh shishaning massasini toping"),
        ch("A $503 + 11 \\cdot 2$, V $217 \\cdot 4 - 422 \\cdot 2$, E $102 : 6 + 570$, I $432 : 9 + 117$, Y $800 - 23 \\cdot 6$, L $1890 : 10 + 175$, N $471 : 3 - 98$, T $(650 - 86) : 4$, S $(771 + 389) : 8$. "
           "24, 587, 59, 141, 165, 364, 525, 141, 145, 165, 662, 525 kataklariga harflarni qo‘ysak, xonani shamollatish nima deb ataladi?",
           ["VENTILATSIYA", "VENTILYATSIA", "VENTALITSIYA", "VENTILATSAYI"],
           ["V 24, E 587, N 59, T 141, I 165, L 364, A 525, S 145, Y 662.", "24-587-59-141-165-364-525-141-145-165-662-525: V-E-N-T-I-L-A-T-S-I-Y-A."],
           78, "nima deb atalishini topish uchun", fig=one(78, 1)),
        num("Konditsioner 1 soatda 1 kilovatt energiya sarflaydi. U har kuni soat 9:00 dan 18:00 gacha ishlasa, 5 ish kunida necha kilovatt sarflaydi?", "45",
            ["9:00 dan 18:00 gacha $18 - 9 = 9$ soat.", "Bir kunda 9 kilovatt, 5 kunda $9 \\cdot 5 = 45$ kilovatt."],
            78, "5 ish kunida necha kilovatt"),
    ],
)

# 64-mavzu ------------------------------------------------------------
lesson(
    "Muntazam shakllarning perimetri",
    figures=B.figs(79, 80, 81),
    cards=[
        card("Simmetriya",
             "Simmetriya o‘qi shaklni ikkita bir xil, bir-birining ko‘zgudagi aksi bo‘lgan qismga ajratadi.\n\n"
             "Tabiatda simmetrik jismlar ko‘p: kapalak, olma, beda bargi, dengiz yulduzi, qor parchasi.",
             79, "Simmetrik jismlarni toping.", figs=[one(79, 1), one(79, 2)]),
        card("Muntazam ko‘pburchak",
             "Barcha tomonlari (va barcha burchaklari) teng bo‘lgan ko‘pburchak muntazam ko‘pburchak deyiladi.\n\n"
             "Teng tomonli uchburchak, kvadrat va muntazam oltiburchak — muntazam shakllar. Trapetsiyaning tomonlari teng emas.",
             79, "Muntazam shakllar teng tomonli shakllardir.", figs=[one(79, 3)]),
        card("Perimetr formulasi",
             "Muntazam ko‘pburchakning perimetri uning tomoni uzunligining tomonlari soniga ko‘paytmasiga teng: $P = a \\cdot n$.\n\n"
             "Shundan: $a = P : n$ va $n = P : a$.",
             80, "Muntazam ko‘pburchakning perimetri", figs=[one(80, 1)]),
        card("Sim bilan shakl yasash",
             "Shaklni simdan yasash uchun uning perimetricha sim kerak bo‘ladi.\n\n"
             "Yetti uchli yulduzning 14 ta tomoni, xochsimon shaklning 12 ta tomoni bor — har bir tomonni qo‘shib chiqamiz.",
             80, "Bu shakllarni yasash uchun qancha sim", figs=[one(80, 2)]),
        card("Mashhur binolar",
             "Pentagon binosi — muntazam beshburchak, tomoni 281 m.\n\n"
             "Temuriylar tarixi davlat muzeyi — muntazam o‘nburchak, tomoni 18 m.",
             81, "binolarning perimetrini topishga", figs=[one(81, 1)]),
    ],
    examples=[
        ex("Muntazam beshburchak",
           "Tomoni 3 cm bo‘lgan muntazam beshburchakning perimetrini toping.",
           ["Beshburchakning 5 ta teng tomoni bor.", "$P = 3 + 3 + 3 + 3 + 3 = 3 \\cdot 5 = 15$ cm."],
           "15 cm", 79, "muntazam beshburchakning perimetri"),
        ex("O‘n sakkiz burchak",
           "Tomoni 2 dm bo‘lgan muntazam o‘n sakkiz burchakning perimetrini toping.",
           ["$P = a \\cdot n$.", "$P = 2 \\cdot 18 = 36$ dm."],
           "36 dm", 81, "Masalalarning savoliga javob berish uchun"),
    ],
    qs=[
        num("Tomoni 3 cm bo‘lgan kvadratning (muntazam to‘rtburchakning) perimetri necha santimetr?", "12",
            ["To‘rtta bir xil tomon: $3 + 3 + 3 + 3$.", "$3 \\cdot 4 = 12$ cm."],
            79, "muntazam to‘rtburchakning perimetri"),
        num("Tomoni 42 cm bo‘lgan muntazam yigirmaburchakning perimetri necha santimetr?", "840",
            ["$P = a \\cdot n = 42 \\cdot 20$.", "$42 \\cdot 2 = 84$, $84 \\cdot 10 = 840$ cm."],
            80, "muntazam yigirmaburchakning perimetrini"),
        num("Perimetri 1320 cm bo‘lgan muntazam oltiburchakning tomoni necha santimetr?", "220",
            ["$a = P : n = 1320 : 6$.", "$1320 : 6 = 220$ cm."],
            80, "muntazam oltiburchakning tomoni"),
        num("Muntazam ko‘pburchakning perimetri 1890 cm, tomoni 9 cm. Uning nechta tomoni bor?", "210",
            ["$n = P : a = 1890 : 9$.", "$18 : 9 = 2$, $9 : 9 = 1$, $0 : 9 = 0$ — 210 ta tomon."],
            80, "tomoni 9 cm bo‘lgan"),
        num("Muntazam ko‘pburchakning perimetri 80 cm, bir tomoni 16 cm. Uning nechta tomoni bor?", "5",
            ["$n = 80 : 16 = 5$.", "Bu muntazam beshburchak."],
            81, "Masalalarning savoliga javob berish uchun"),
        num("Tenglamani yeching: $x + 808 = 33 \\cdot 80$.", "1832",
            ["$33 \\cdot 80 = 2640$.", "$x = 2640 - 808 = 1832$."],
            80, "Tenglamalarni yeching."),
        num("Tenglamani yeching: $(96 - c) \\cdot 4 = 164$.", "55",
            ["$96 - c = 164 : 4 = 41$.", "$c = 96 - 41 = 55$."],
            80, "Tenglamalarni yeching."),
        num("Ko‘rgazmada 18 ta qishki va yana shuncha yozgi manzara bor. Bahorgi manzaralar qishki va yozgi manzaralar birgalikda qancha bo‘lsa, shundan 3 marta kam. Jami nechta fotosurat?", "48",
            ["Qishki va yozgi: $18 + 18 = 36$.", "Bahorgi: $36 : 3 = 12$.", "Jami: $36 + 12 = 48$."],
            80, "Fotosuratlar"),
        num("Uchburchakning kichik tomoni 278 cm, o‘rtacha tomoni 354 cm, perimetri esa o‘rtacha tomondan 3 marta uzun. Uchinchi tomoni necha santimetr?", "430",
            ["$P = 354 \\cdot 3 = 1062$ cm.", "Uchinchi tomon: $1062 - 278 - 354 = 430$ cm."],
            81, "uchburchakning uchinchi tomonini toping"),
        ch("Pentagon — muntazam beshburchak, tomoni 281 m. Temuriylar tarixi davlat muzeyi — muntazam o‘nburchak, tomoni 18 m. Perimetrlarni taqqoslang.",
           ["Pentagonniki katta: 1405 m > 180 m", "Muzeyniki katta: 180 m > 1405 m", "Teng: 1405 m", "Pentagonniki katta: 1405 m > 280 m"],
           ["Pentagon: $281 \\cdot 5 = 1405$ m.", "Muzey: $18 \\cdot 10 = 180$ m. $1405 > 180$."],
           81, "binolarning perimetrini topishga", fig=one(81, 1)),
    ],
)
finish()
