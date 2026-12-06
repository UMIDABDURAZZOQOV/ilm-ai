"""Matematika 3-sinf, 2-qism: ko‘p xonali sonlarni bo‘lish — kitobdagi 48-53-mavzular va yakuniy dars. PDF 29-48."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 2)
one = B.one

start("math-uz-g3-p2", 3, "Ko‘p xonali sonlarni bo‘lish",
      "grade3/g3p2-ch02-kop-xonali-bolish.json", first=9)


# 48-mavzu ------------------------------------------------------------
lesson(
    "Ko‘p xonali sonlarni qoldiqli bo‘lish",
    figures=B.figs(29, 30, 31),
    cards=[
        card("Qoldiq 0 bo‘lsa va bo‘lmasa",
             "$21 : 7 = 3$ — qoldiq 0 ga teng: 21 soni 7 ga butun (qoldiqsiz) bo‘linadi.\n\n"
             "$20 : 7 = 2$ (qoldiq 6) — qoldiq 0 ga teng emas: 20 soni 7 ga qoldiqli bo‘linadi.",
             29, "Qoldiq 0 ga teng emas.", figs=[one(29, 4)]),
        card("Qanday qoldiqlar bo‘lishi mumkin",
             "Qoldiq bo‘luvchidan kichik bo‘ladi. 10 ga bo‘lganda qoldiq 0 dan 9 gacha, 5 ga bo‘lganda 0 dan 4 gacha bo‘lishi mumkin. "
             "1 ga bo‘lganda qoldiq faqat 0 bo‘ladi.",
             30, "Sonni 10 ga bo‘lganda qanday qoldiq qolishi mumkin?"),
        card("Kvartal",
             "Kvartal — yilning uch oylik davri.\n\n1 yil $=$ 4 kvartal, 1 kvartal $=$ 3 oy.",
             30, "Kvartal - yilning uch oylik davri.", figs=[one(30, 1)]),
    ],
    examples=[
        ex("Sochiqlar",
           "27 ta sochiqni 6 tadan taxlasak, nechta to‘liq taxlam chiqadi va nechta sochiq ortadi?",
           ["$6 \\cdot 4 = 24$, $6 \\cdot 5 = 30$ — 30 dan 27 kichik.", "$27 - 24 = 3$: $27 : 6 = 4$ (qoldiq 3)."],
           "4 ta taxlam, 3 ta sochiq ortadi", 29, "27 ta sochiqni shunday qilib taxlasak", fig=one(29, 3)),
        ex("899566 : 5",
           "$899566 : 5$ ni qoldiqli bo‘ling.",
           ["$8 : 5 = 1$ (q. 3); $39 : 5 = 7$ (q. 4); $49 : 5 = 9$ (q. 4).",
            "$45 : 5 = 9$; $6 : 5 = 1$ (q. 1); $16 : 5 = 3$ (q. 1).",
            "Javob: $179913$ (qoldiq 1). Tekshirish: $179913 \\cdot 5 + 1 = 899566$."],
           "179913 (qoldiq 1)", 31, "Qoldiqli bo‘lishni bajaring."),
    ],
    qs=[
        ch("Rasmdagi ko‘k katakchalardagi 27, 25, 35, 9, 55 sonlarini 2 ga bo‘lganda qanday qoldiq qoladi va bu sonlar qanday ataladi?",
           ["Qoldiq 1; toq sonlar", "Qoldiq 0; juft sonlar", "Qoldiq 1; juft sonlar", "Qoldiq 2; toq sonlar"],
           ["$27 = 2 \\cdot 13 + 1$, $25 = 2 \\cdot 12 + 1$ — har birida qoldiq 1.", "2 ga bo‘lganda qoldiq 1 qoladigan sonlar toq sonlardir."],
           29, "Ko‘k rangli katakchadagi sonlarni 2 ga bo‘lganda qanday qoldiq", fig=one(29, 2)),
        num("Sartarosh 6 soatda 8 kishini qabul qildi. U har bir mijozga necha minut sarflagan?", "45",
            ["6 soat $= 6 \\cdot 60 = 360$ minut.", "$360 : 8 = 45$ minut."],
            29, "Sartarosh 6 soatda 8 kishini qabul qildi."),
        ch("Sonni 8 ga bo‘lganda qanday qoldiqlar qolishi mumkin?",
           ["0, 1, 2, 3, 4, 5, 6, 7", "1, 2, 3, 4, 5, 6, 7, 8", "faqat 0", "0 dan 9 gacha"],
           ["Qoldiq bo‘luvchi 8 dan kichik bo‘ladi.", "Demak, qoldiq 0 dan 7 gacha bo‘lishi mumkin."],
           30, "8 ga bo‘lganda-chi?"),
        num("$53478$ ni 3 ga bo‘lgandagi qoldiqni toping.", "0",
            ["$5 : 3 = 1$ (q. 2); $23 : 3 = 7$ (q. 2); $24 : 3 = 8$; $7 : 3 = 2$ (q. 1); $18 : 3 = 6$.",
             "$53478 : 3 = 17826$, qoldiq 0."],
            30, "Sonni bo‘lishdagi qoldiqni toping."),
        num("$12987$ ni 7 ga bo‘lgandagi qoldiqni toping.", "2",
            ["$12 : 7 = 1$ (q. 5); $59 : 7 = 8$ (q. 3); $38 : 7 = 5$ (q. 3); $37 : 7 = 5$ (q. 2).",
             "$12987 : 7 = 1855$ (qoldiq 2)."],
            30, "Sonni bo‘lishdagi qoldiqni toping."),
        num("Birinchi usta noyabrda 282 kishining sochini oldi, ikkinchisi undan 3 marta kam. Uchinchi usta birinchi va ikkinchisi birgalikda olganidan 2 baravar kam kishining sochini oldi. Uchinchi usta necha kishining sochini olgan?", "188",
            ["Ikkinchi usta: $282 : 3 = 94$.", "Birgalikda: $282 + 94 = 376$.", "Uchinchi usta: $376 : 2 = 188$."],
            31, "Noyabr oyida birinchi usta 282 ta kishining sochini oldi."),
        ch("Hisoblang: I $(234 + 163) \\cdot 6$, S $(5890 - 4895) \\cdot 3$, L $(22167 - 4058) : 7$, T $4344 : 8 + 2039$. Javoblarni 2985, 2582, 2382, 2587, 2382, 2985, 2582 tartibida tering. Qaysi kasb chiqadi?",
           ["STILIST", "STLIIST", "SILTIST", "TISLIST"],
           ["I $= 2382$, S $= 2985$, L $= 2587$, T $= 2582$.", "2985 S, 2582 T, 2382 I, 2587 L, 2382 I, 2985 S, 2582 T."],
           31, "eng mos kiyimni tanlab beradigan"),
        num("Elektron soat faqat soat va minutni ko‘rsatadi. Ertalab 9:00 dan kechqurun 20:00 gacha soatda necha marta to‘rtta bir xil raqam ko‘rinadi?", "1",
            ["To‘rtta bir xil raqam: 00:00, 11:11, 22:22.", "9:00 bilan 20:00 orasida faqat 11:11 bor."],
            31, "necha marta to‘rtta bir xil sonni ko‘rish", fig=one(31, 1)),
        num("$334116 : 8$ ni bajaring. Qoldiq nechaga teng?", "4",
            ["$33 : 8 = 4$ (q. 1); $14 : 8 = 1$ (q. 6); $61 : 8 = 7$ (q. 5); $51 : 8 = 6$ (q. 3); $36 : 8 = 4$ (q. 4).",
             "$334116 : 8 = 41764$ (qoldiq 4). Tekshirish: $41764 \\cdot 8 + 4 = 334116$."],
            31, "Qoldiqli bo‘lishni bajaring."),
        ch("Uchta taroqli to‘plam 18 600 so‘m, beshtaligi undan 7 200 so‘m qimmat. Qaysi to‘plamda bitta taroq arzonroq?",
           ["Beshtalik to‘plamda: bittasi 5160 so‘m", "Uchtalik to‘plamda: bittasi 6200 so‘m", "Ikkalasida bir xil", "Beshtalik to‘plamda: bittasi 5200 so‘m"],
           ["Uchtalik: $18600 : 3 = 6200$ so‘m.", "Beshtalik: $18600 + 7200 = 25800$, $25800 : 5 = 5160$ so‘m.", "$5160 < 6200$."],
           31, "Uchta taroqdan iborat to‘plamning narxi 18 600 so‘m"),
    ],
)
finish()
