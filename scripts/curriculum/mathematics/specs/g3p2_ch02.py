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

# 49-mavzu ------------------------------------------------------------
lesson(
    "O‘rtasida 0 raqami bor sonlarni bo‘lish",
    figures=B.figs(32, 33, 34),
    cards=[
        card("Bo‘linmada 0 paydo bo‘lishi",
             "$416 : 4$: yuzliklar $4 : 4 = 1$ (qoldiq 0). O‘nliklar: $1 : 4 = 0$ — bo‘linmaga 0 yoziladi.\n\n"
             "So‘ng 1 o‘nlik va 6 birlik birga olinadi: $16 : 4 = 4$. Javob: $416 : 4 = 104$.",
             32, "Madina bo‘lishni qanday bajarganini ko‘rib chiqing.", figs=[one(32, 2)]),
        card("Qachon 0 yoziladi",
             "Raqamni pastga tushirganda to‘liqsiz bo‘linuvchi hali ham bo‘luvchidan kichik bo‘lsa:\n\n"
             "1) bo‘linmaga 0 raqamini qo‘shib yozamiz;\n\n2) bo‘linuvchining yana bitta raqamini pastga tushiramiz.",
             33, "bo‘linmaga 0 raqamini qo‘shib qo‘yish kerak", figs=[one(33, 1)]),
        card("Raqamni qachon tushirish mumkin",
             "Bo‘linuvchining raqami faqat ikki holatda pastga tushiriladi: shu xonadagi sonni bo‘lib, qoldiq topilgandan keyin "
             "yoki to‘liqsiz bo‘linmaga 0 raqami yozilgandan keyin.",
             33, "shu xonadagi sonni bo‘lgandan keyingi qoldiq topilgandan keyin"),
    ],
    examples=[
        ex("Tarjimon",
           "Tarjimon bir kunda 4 sahifa tarjima qiladi. 416 sahifani tarjima qilishga necha kun ketadi? Sonni qulay qo‘shiluvchilarga yoyib hisoblang.",
           ["$416 = 400 + 16$.", "$400 : 4 = 100$, $16 : 4 = 4$.", "$100 + 4 = 104$ kun."],
           "104 kun", 32, "416 sahifani tarjima qilishga necha kun ketadi?"),
        ex("9027 : 3",
           "$9027 : 3$ ni bajaring.",
           ["$9 : 3 = 3$. Keyingi raqam 0: $0 : 3 = 0$ — bo‘linmaga 0 yozamiz.",
            "2 ni tushiramiz: $2 < 3$ — yana 0 yozamiz va 7 ni tushiramiz: $27 : 3 = 9$.",
            "Javob: $3009$. Tekshirish: $3009 \\cdot 3 = 9027$."],
           "3009", 33, "to‘liqsiz bo‘linmaga 0 raqamini qo‘shib"),
    ],
    qs=[
        num("$608 : 2$ ni hisoblang.", "304",
            ["$6 : 2 = 3$; $0 : 2 = 0$ — bo‘linmaga 0; $8 : 2 = 4$.", "$608 : 2 = 304$."],
            32, "Misollarni yeching. Javoblarni o‘sish tartibida joylashtiring."),
        ch("$804 : 4$, $412 : 4$, $749 : 7$, $909 : 3$ bo‘linmalaridan eng kichigi qaysi?",
           ["$412 : 4 = 103$", "$749 : 7 = 107$", "$804 : 4 = 201$", "$909 : 3 = 303$"],
           ["$804 : 4 = 201$, $412 : 4 = 103$, $749 : 7 = 107$, $909 : 3 = 303$.", "Eng kichigi 103."],
           32, "Misollarni yeching. Javoblarni o‘sish tartibida joylashtiring."),
        num("$4072 : 4$ ni bajaring.", "1018",
            ["$4 : 4 = 1$; $0 : 4 = 0$ — bo‘linmaga 0.", "$7 : 4 = 1$ (q. 3); $32 : 4 = 8$.", "$4072 : 4 = 1018$."],
            33, "Bo‘lishni bajaring."),
        num("$282828 : 7$ ni bajaring.", "40404",
            ["$28 : 7 = 4$; $2 < 7$ — 0 yozamiz; $28 : 7 = 4$; $2 < 7$ — 0; $28 : 7 = 4$.", "$282828 : 7 = 40404$."],
            33, "Bo‘lishni bajaring."),
        ch("A4 varaq $210 \\times 297$ mm. A3 varaq uzun tomoni bilan birlashtirilgan ikkita A4 ga teng. A3 ning o‘lchamlari qanday?",
           ["$297 \\times 420$ mm", "$420 \\times 594$ mm", "$210 \\times 594$ mm", "$148 \\times 210$ mm"],
           ["Ikkita A4 uzun tomoni (297 mm) bo‘ylab birlashadi.", "Qisqa tomonlar qo‘shiladi: $210 + 210 = 420$ mm. A3: $297 \\times 420$ mm."],
            33, "A3 varaqning o‘lchamlari qanday bo‘ladi?"),
        ch("A4 qog‘ozning uzun tomonini ($297$ mm) teng ikkiga buklasak, A5 hosil bo‘ladi. A5 ning o‘lchami qanday?",
           ["$148,5 \\times 210$ mm", "$105 \\times 297$ mm", "$210 \\times 297$ mm", "$148 \\times 105$ mm"],
           ["Uzun tomon ikkiga bo‘linadi: $297 : 2 = 148,5$ mm.", "Qisqa tomon 210 mm qoladi."],
           33, "A5 qog‘ozning o‘lchami qanday?"),
        num("$2$ m $12$ dm $35$ cm ni santimetrda yozing.", "355",
            ["$2$ m $= 200$ cm, $12$ dm $= 120$ cm.", "$200 + 120 + 35 = 355$ cm."],
            33, "Santimetrda yozing:"),
        num("Harf teruvchi 47 bet matn yozdi. Bir betda 1800 ta belgi bo‘lsa, hammasi bo‘lib nechta belgi yozilgan?", "84600",
            ["$47 \\cdot 1800 = 84600$."],
            34, "Harf teruvchi 47 bet matn yozdi."),
        num("Hisoblang va javobni santimetrda yozing: $9$ m $+ 3$ m $2$ dm $- (4$ m $57$ cm $+ 34$ dm $3$ cm$)$.", "420",
            ["$9$ m $+ 3$ m $2$ dm $= 1220$ cm.", "Qavs ichida: $457 + 343 = 800$ cm.", "$1220 - 800 = 420$ cm $= 4$ m $20$ cm."],
            34, "9 m + 3 m 2 dm - (4 m 57 cm + 34 dm 3 cm)"),
        num("$500072 : 8$ ni bajaring.", "62509",
            ["$50 : 8 = 6$ (q. 2); $20 : 8 = 2$ (q. 4); $40 : 8 = 5$.", "7 ni tushiramiz: $7 < 8$ — bo‘linmaga 0; 2 ni tushiramiz: $72 : 8 = 9$.", "$500072 : 8 = 62509$."],
            34, "Bo‘lishni bajaring."),
    ],
)
finish()
