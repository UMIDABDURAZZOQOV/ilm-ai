"""Matematika 1-sinf, 2-qism: 50-58-mavzular (qavslar, o‘nlikdan o‘tib qo‘shish va ayirish, yaxlit sonlar). PDF 21-38."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 2)
one = B.one

start("math-uz-g1-p2", 2, "Qavslar, o‘nlikdan o‘tib qo‘shish va ayirish, yaxlit sonlar",
      "grade1/g1p2-ch02-qavslar-onlikdan-otish.json", first=50)

# 50-mavzu --------------------------------------------------------------
lesson(
    "Qavslar",
    figures=B.figs(21, 22),
    cards=[
        card("Qavssiz ifoda", "Qavs bo‘lmasa, amallar **chapdan o‘ngga** bajariladi.\n\n$6 + 3 + 7$: avval $6 + 3 = 9$, keyin $9 + 7 = 16$.",
             21, "Qavssiz ifodalarda amallar chapdan o'ngga", figs=[one(21, 1)]),
        card("Qavs nima uchun kerak?", "Qaysi amal **birinchi** bajarilishini ko‘rsatish uchun u qavsga olinadi.\n\n$6 + (3 + 7)$: avval $3 + 7 = 10$, keyin $6 + 10 = 16$.",
             21, "Qaysi amal birinchi bajarilishini ko'rsatish", figs=[one(21, 2)]),
    ],
    examples=[
        ex("Namuna",
           "$3 + (5 + 5)$ ni hisoblang.",
           ["Avval qavs ichini: $5 + 5 = 10$.", "Keyin: $3 + 10 = 13$."], "13", 21,
           "Namuna: 3 + ( 5 + 5) = 3 + 10 = 13", fig=one(21, 4)),
    ],
    qs=[
        num("Katakda 5 ta kaklik va 4 ta tustovuq bor. Yana 10 ta bedana qo‘shishdi. Hammasi nechta qush?", "19",
            ["$(5 + 4) + 10$.", "$9 + 10 = 19$."], 21, "Endi katakda hammasi bo‘lib qancha qush yashaydi?", fig=one(21, 3)),
        num("$5 + (7 + 3) = ?$", "15", ["Qavs ichi: $7 + 3 = 10$.", "$5 + 10 = 15$."], 21,
            "Amallarni tartibga rioya qilgan holda bajaring", fig=one(21, 4)),
        num("$18 + (6 - 5) = ?$", "19", ["Qavs ichi: $6 - 5 = 1$.", "$18 + 1 = 19$."], 21,
            "Amallarni tartibga rioya qilgan holda bajaring", fig=one(21, 4)),
        num("Omborda 7 qop don bor edi. Ertalab 3 qop olindi, kechqurun 10 qop keltirildi. Necha qop bo‘ldi?", "14",
            ["$(7 - 3) + 10$.", "$4 + 10 = 14$."], 22, "Hayvonot bog‘ining omborida qushlar uchun 7 qop don"),
        num("Lulu maymun 3 yoshida keltirildi va bog‘da 10 yil yashadi. Lulu necha yoshda?", "13",
            ["$3 + 10 = 13$."], 22, "Maymun Luluning yoshi"),
        ch("$10\\,(15)\\,5$ namunasidagi kabi: $6\\,(\\;)\\,8$ — qavsga qaysi son yoziladi?", ["14", "2", "12"],
           ["Namunada $10 + 5 = 15$.", "$6 + 8 = 14$."], 22, "Qavslar ichidagi sonlarni namuna bo‘yicha yozing.", fig=one(22, 4)),
    ])

# 51-mavzu --------------------------------------------------------------
lesson(
    "Qavslar: amallar tartibi",
    figures=B.figs(23, 24),
    cards=[
        card("Amallarni bajarish tartibi", "1. Avval **qavs ichidagi** amallar bajariladi.\n2. Qavslar bir nechta bo‘lsa, har birini navbat bilan hisoblaymiz.\n3. Keyin qolgan amallar chapdan o‘ngga bajariladi.",
             23, "Birinchi navbatda qavslar ichidagi amallar", figs=[one(23, 2)]),
        card("Ikki qavsli ifoda", "$(18 - 8) + (17 - 10)$: avval $18 - 8 = 10$, keyin $17 - 10 = 7$, oxirida $10 + 7 = 17$.",
             24, "Topshiriqni mallar tartibiga rioya qiligan holda bajaring.", figs=[one(24, 1)]),
    ],
    examples=[
        ex("Chizma bo‘yicha ifoda",
           "Chizmada $5 + 3$ va $8 - 4$ natijalari ayiriladi. Ifodani yozing va hisoblang.",
           ["Ifoda: $(5 + 3) - (8 - 4)$.", "$5 + 3 = 8$, $8 - 4 = 4$.", "$8 - 4 = 4$."], "4", 23,
           "Ifodalarda qavslarni shunday qo'yingki, natijada chizma va", fig=one(23, 4)),
    ],
    qs=[
        num("Xaltada 2 ta qalampir, 3 ta olma, 2 ta bodring va 3 ta sabzi bor. Hammasi nechta?", "10",
            ["$(2 + 3) + (2 + 3)$.", "$5 + 5 = 10$."], 23, "Xaltada jami nechta meva va sabzavotlar bor?", fig=one(23, 3)),
        num("$(12 - 2) + (10 - 2) = ?$", "18", ["$12 - 2 = 10$.", "$10 - 2 = 8$.", "$10 + 8 = 18$."], 23,
            "Ifodalarda qavslarni shunday qo'yingki, natijada chizma va", fig=one(23, 4)),
        num("$(18 - 8) + (17 - 10) = ?$", "17", ["$18 - 8 = 10$.", "$17 - 10 = 7$.", "$10 + 7 = 17$."], 24,
            "Topshiriqni mallar tartibiga rioya qiligan holda bajaring.", fig=one(24, 1)),
        num("Bog‘ga avval 3 katta kishi va 7 bola, keyin 2 katta kishi va 4 bola kirdi. Hammasi necha kishi?", "16",
            ["Kattalar: $3 + 2 = 5$.", "Bolalar: $7 + 4 = 11$.", "$5 + 11 = 16$."], 24, "Dastlab hayvonot bog'iga"),
        num("Rasmda 3 ta sher, 1 ta timsoh, 2 ta begemot va 4 ta zebra. Jami nechta hayvon?", "10",
            ["$(3 + 1) + (2 + 4)$.", "$4 + 6 = 10$."], 24, "nechta hayvon bor?", fig=one(24, 3)),
        ch("$(5 + 3) - (8 - 4)$ ifodada qaysi amal birinchi bajariladi?", ["$5 + 3$", "ikki natijani ayirish", "$3 - 8$"],
           ["Avval qavslar ichidagi amallar.", "Chapdagi qavs birinchi: $5 + 3$."], 23,
           "Birinchi navbatda qavslar ichidagi amallar", fig=one(23, 4)),
    ])

# 52-mavzu --------------------------------------------------------------
lesson(
    "Bir xonali sonlarni o‘nlikdan o‘tib qo‘shish",
    figures=B.figs(25, 26),
    cards=[
        card("10 gacha to‘ldirish", "Qo‘shiluvchilardan birini **10 gacha to‘ldiramiz**.\n\n$8 + 5$: 5 ni $2 + 3$ ga ajratamiz. $8 + 2 = 10$, $10 + 3 = 13$.",
             25, "Qo'shishda qo'shiluvchilardan birini 10 gacha", figs=[one(25, 2)]),
        card("To‘liq o‘nlik", "Har bir rasmda avval 10 tasini sanaymiz, keyin qolganini qo‘shamiz.",
             25, "Toliq o'nlikni ajratgan holda qo‘shing.", figs=[one(25, 4)]),
    ],
    examples=[
        ex("Sayohatga",
           "Avtobus yonida 8 o‘quvchi turibdi. Yana 2 o‘quvchi va 3 ota-ona qo‘shildi. Hammasi necha kishi?",
           ["$8 + 2 = 10$.", "$10 + 3 = 13$."], "13 kishi", 25, "qancha odam yig'ildi?", fig=one(25, 3)),
    ],
    qs=[
        num("Rasmda nechta tarvuz bor (7 ta va 8 ta)?", "15", ["$7 + 3 = 10$.", "8 dan 3 ni oldik, 5 qoldi: $10 + 5 = 15$."], 25,
            "Toliq o'nlikni ajratgan holda qo‘shing.", fig=one(25, 4)),
        num("Rasmda nechta gul bor (7 ta va 7 ta)?", "14", ["$7 + 3 = 10$.", "$10 + 4 = 14$."], 25,
            "Toliq o'nlikni ajratgan holda qo‘shing.", fig=one(25, 4)),
        num("Soat uchun 6 ta chinor bargi va 8 ta yashil barg kerak. Hammasi nechta barg?", "14",
            ["$8 + 2 = 10$.", "$10 + 4 = 14$."], 26, "Hammasi bo'lib nechta barg yig'ish kerak?", fig=one(26, 3)),
        num("$9 + 4 = ?$", "13", ["$9 + 1 = 10$.", "$10 + 3 = 13$."], 25, "Qo'shishda qo'shiluvchilardan birini 10 gacha"),
        ch("Sumka 11 kg ko‘taradi. Buyumlar: 1 kg, 1 kg, 2 kg, 6 kg. Hammasini olib ketsa bo‘ladimi?", ["Ha, 10 kg bo‘ladi", "Yo‘q, 12 kg bo‘ladi", "Yo‘q, 13 kg bo‘ladi"],
           ["$1 + 1 + 2 + 6 = 10$.", "10 kg < 11 kg — sig‘adi."], 26, "Sumka 11 kg yukni ko'tara oladi.", fig=one(26, 2)),
        ch("Soatda qaysi narsa ko‘proq: eman yong‘og‘imi yoki kashtan?", ["kashtan", "eman yong‘og‘i", "teng"],
           ["Eman yong‘og‘i faqat 4 ta.", "Kashtanlar soat atrofini to‘liq o‘rab turibdi."], 26,
           "Nimani ko‘proq yig'ish kerak: eman yong‘og‘inimi yoki", fig=one(26, 4)),
    ])

# 53-mavzu --------------------------------------------------------------
lesson(
    "O‘nlikdan o‘tib qo‘shish: mashq",
    figures=B.figs(27, 28),
    cards=[
        card("To‘liq o‘nlikni ajrating", "6 ta palma va 7 ta palma: $6 + 4 = 10$, qoldi 3: $10 + 3 = 13$.",
             27, "ajrating va qo'shing.", figs=[one(27, 2)]),
        card("Qo‘shish va ayirish bog‘liq", "Agar $z + k = s$ bo‘lsa, unda $k + z = s$, $s - z = k$, $s - k = z$.",
             28, "Namunaga qarab 4 ta misol tuzing.", figs=[one(28, 2)]),
    ],
    examples=[
        ex("Sayyohlar yo‘li",
           "Sayyohlar avval 6 soat avtobusda, keyin 5 soat velosipedda yurishdi. Necha soat sarflashdi?",
           ["$6 + 4 = 10$.", "5 dan 4 ni oldik, 1 qoldi: $10 + 1 = 11$."], "11 soat", 27,
           "Sayyohlar mehmonxonagacha avval 6 soat avtobusda,"),
    ],
    qs=[
        num("Rasmda nechta qayiq bor (8 ta va 3 ta)?", "11", ["$8 + 2 = 10$.", "$10 + 1 = 11$."], 27,
            "ajrating va qo'shing.", fig=one(27, 3)),
        num("$9 + 7 = ?$", "16", ["$9 + 1 = 10$.", "$10 + 6 = 16$."], 27, "ajrating va qo'shing.", fig=one(27, 4)),
        num("$8 + 7 = ?$", "15", ["$8 + 2 = 10$.", "$10 + 5 = 15$."], 27, "ajrating va qo'shing.", fig=one(27, 4)),
        num("Tog‘ga chiqish 7 soat, tushish 4 soat. Sayyohlar necha soatdan keyin qaytadi?", "11",
            ["$7 + 3 = 10$.", "$10 + 1 = 11$."], 27, "Sayyohlarga Katta Chimyon tog‘iga chiqish uchun 7 soat,"),
        num("Yo‘l qismlari: 6, 7 va 5 soat. Hammasi necha soat?", "18", ["$6 + 7 = 13$.", "$13 + 5 = 18$."], 28,
            "Sayyohlar yo'lning har bir qismiga necha soat", fig=one(28, 1)),
        ch("O = 9+3, B = 8+5, G‘ = 6+9, T = 7+7. Sonlar: 13 12 13 12 14 12 15. Qaysi tog‘?",
           ["BOBOTOG‘", "TOG‘BOBO", "BOTOBOG‘"],
           ["O = 12, B = 13, G‘ = 15, T = 14.", "13 12 13 12 14 12 15 → B O B O T O G‘."], 28,
           "O'zbekistonning tog'li hududlaridan birining nomini toping.", fig=one(28, 3)),
    ])

# 54-mavzu --------------------------------------------------------------
lesson(
    "O‘nlikdan o‘tib qo‘shish: sonli qator",
    figures=B.figs(29, 30),
    cards=[
        card("Yashirin sonlar", "Toshlar: 10 kg, to‘rtta 1 kg va yana ikkita 1 kg. $14 + 2 = 16$.",
             29, "Qanday sonlar yashiringanligini toping", figs=[one(29, 2)]),
        card("Sonli qator", "$16 + 4$: 16 dan o‘ngga 4 qadam — 17, 18, 19, **20**.",
             30, "Qo'shishni sonli qator yordamida tasvirlang.", figs=[one(30, 2)]),
    ],
    examples=[
        ex("Yo‘l bo‘yidagi daraxtlar",
           "Salim 6 ta terak, 7 ta zarang va 5 ta archani ko‘rdi. Hammasi nechta daraxt?",
           ["$6 + 7 = 13$ ($6 + 4 = 10$, $10 + 3 = 13$).", "$13 + 5 = 18$."], "18 ta", 29,
           "Salim uydan maktabga ketayotganida bargsiz 6 ta terakni,", fig=one(29, 3)),
    ],
    qs=[
        num("To‘dada 8 ta oq va 9 ta kulrang kaptar bor. Hammasi nechta?", "17", ["$8 + 2 = 10$.", "$10 + 7 = 17$."], 29,
            "To‘dada u 8 ta oq va 9 ta kulrang kaptar"),
        num("$9 + 8 = ?$", "17", ["Sonli qatorda 9 dan 8 qadam o‘ngga.", "17."], 30,
            "Qo'shishni sonli qator yordamida tasvirlang.", fig=one(30, 2)),
        num("$8 + 3 = ?$", "11", ["$8 + 2 = 10$.", "$10 + 1 = 11$."], 30, "Yig'indilarni toping.", fig=one(30, 1)),
        num("$5 + 6 = ?$", "11", ["$5 + 5 = 10$.", "$10 + 1 = 11$."], 30, "Yig'indilarni toping.", fig=one(30, 1)),
        num("Rasmda nechta archa bor?", "14", ["Katta archalar 7 ta, kichiklari 7 ta.", "$7 + 7 = 14$."], 30,
            "Umid chapdan boshlab har ikkinchi, Zulfiya esa o'ngdan", fig=one(30, 4)),
        ch("Qaysi biri to‘g‘ri?", ["$3 + 7 = 10$", "$3 + 7 = 11$", "$3 + 7 = 9$"], ["3 dan 7 qadam: 10."], 30,
           "Yig'indilarni toping.", fig=one(30, 1)),
    ])

# 55-mavzu --------------------------------------------------------------
lesson(
    "Sonlarni ayirish",
    figures=B.figs(31, 32),
    cards=[
        card("Ayirish komponentlari", "$18 - 2 = 16$: 18 — **kamayuvchi**, 2 — **ayriluvchi**, 16 — **ayirma**.",
             31, "Agar kamayuvchining birliklari soni ayriluvchidan", figs=[one(31, 1)]),
        card("Birliklardan ayirish", "Kamayuvchining birliklari ayriluvchidan katta bo‘lsa, birliklardan ayiramiz.\n\n$18 - 2 = 10 + (8 - 2) = 10 + 6 = 16$.",
             31, "18 - 2 = 10 + (8 - 2) = 10 + 6 = 16", figs=[one(31, 2)]),
    ],
    examples=[
        ex("Qor to‘plari",
           "Bolalar 16 ta qor to‘pi yasashdi va 4 tasini otishdi. Nechta qoldi?",
           ["$16 = 10 + 6$.", "$6 - 4 = 2$.", "$10 + 2 = 12$."], "12 ta", 31, "Ular 16 ta qor to‘pi yasashdi", fig=one(31, 3)),
    ],
    qs=[
        num("$17 - 4 = ?$", "13", ["$10 + (7 - 4)$.", "$10 + 3 = 13$."], 31, "Namunaga qarab hisoblang.", fig=one(31, 4)),
        num("$15 - 2 = ?$", "13", ["$10 + (5 - 2)$.", "$10 + 3 = 13$."], 31, "Namunaga qarab hisoblang.", fig=one(31, 4)),
        num("Tepalikda 18 bola uchardi. 6 tasini uyga chaqirishdi. Nechta qoldi?", "12",
            ["$10 + (8 - 6)$.", "$10 + 2 = 12$."], 32, "18 nafar bola qorli tepalikda uchishardi."),
        num("Bolalar 14 ta donxo‘rak yasashdi, 3 tasini osishdi. Yana nechtasini osish kerak?", "11",
            ["$10 + (4 - 3)$.", "$10 + 1 = 11$."], 32, "taxtadan 14 ta donxo'rak yasashdi."),
        num("Akmal 2-dekabrda bildi, chiqish 11-dekabrda. Tayyorlanishga necha kun bor?", "9",
            ["$11 - 2 = 9$."], 32, "Agar u bu chiqish haqida 2- dekabrda bilgan bo‘lsa,"),
        ch("Jadvaldan so‘z: 9 11 16 14 13 12 15 18. Qanday so‘z chiqadi?", ["QORBO‘RON", "BORONQOR", "QORBOBO"],
           ["Q = 5+4 = 9, O = 8+3 = 11, R = 9+7 = 16, B = 5+9 = 14 ...", "So‘z: QORBO‘RON."], 32,
           "bo‘lgan so‘z nimani", fig=one(32, 1)),
    ])

# 56-mavzu --------------------------------------------------------------
lesson(
    "Sonlarni bo‘laklab ayirish",
    figures=B.figs(33, 34),
    cards=[
        card("Bo‘laklab ayirish", "Ayriluvchining birliklari katta bo‘lsa:\n1) ayriluvchini ikki songa ajratamiz;\n2) avval birliklarni ayirib, 10 ga tushamiz;\n3) qolganini 10 dan ayiramiz.",
             33, "Agar ayriluvchining birliklari soni kamayuvchining", figs=[one(33, 2)]),
        card("Namuna", "$13 - 9$: 9 ni $3 + 6$ ga ajratamiz. $13 - 3 = 10$, $10 - 6 = 4$.",
             33, "13 - 9 = (13 - 3) - 6 = 10 - 6 = 4", figs=[one(33, 1)]),
    ],
    examples=[
        ex("Ko‘lmaklar",
           "Hovlida 15 ta ko‘lmak bor edi. 5 tasi va yana 4 tasi qurib qoldi. Nechta ko‘lmak qoldi?",
           ["Quridi: $5 + 4 = 9$.", "$15 - 5 = 10$, $10 - 4 = 6$."], "6 ta", 33,
           "Yomg‘irdan so‘ng hovlida 15 ta katta ko‘lmak paydo"),
    ],
    qs=[
        num("$16 - 7 = ?$", "9", ["$16 - 6 = 10$.", "$10 - 1 = 9$."], 33, "13 - 9 = (13 - 3) - 6 = 10 - 6 = 4", fig=one(33, 3)),
        num("$12 - 6 = ?$", "6", ["$12 - 2 = 10$.", "$10 - 4 = 6$."], 33, "13 - 9 = (13 - 3) - 6 = 10 - 6 = 4", fig=one(33, 3)),
        num("15 kunning bir haftasi (7 kun) qor yog‘di. Necha kun havo iliq bo‘ldi?", "8",
            ["$15 - 5 = 10$.", "$10 - 2 = 8$."], 34, "Ahmad so‘nggi 15 kun davomida faqat bir hafta qor"),
        num("18 ulush muzqaymoqdan 9 tasi olchali. Nechtasi shaftolili?", "9",
            ["$18 - 8 = 10$.", "$10 - 1 = 9$."], 34, "Hammasi bo'lib 18 ta ulush chiqdi.", fig=one(34, 1)),
        num("Tun 15 soat, kun 9 soat. Tun necha soat uzun?", "6", ["$15 - 5 = 10$.", "$10 - 4 = 6$."], 34,
            "19-dekabrda tun 15 soat, kun esa 9 soat davom etdi."),
        ch("$14 - 6$ ni bo‘laklab ayirishda 6 qanday ajratiladi?", ["$4 + 2$", "$3 + 3$", "$5 + 1$"],
           ["14 da 4 birlik bor — avval 4 ni ayiramiz.", "$14 - 4 = 10$, $10 - 2 = 8$."], 33,
           "Agar ayriluvchining birliklari soni kamayuvchining"),
    ])

# 57-mavzu --------------------------------------------------------------
lesson(
    "O‘nlikdan ayirish usuli",
    figures=B.figs(35, 36),
    cards=[
        card("O‘nlikdan ayirish", "Ayriluvchini o‘nlikdan ayiramiz va birliklarni qo‘shamiz.\n\n$12 - 8 = 2 + (10 - 8) = 2 + 2 = 4$.",
             35, "1 2 - 8 = 2 + (10 - 8) = 2 + 2 = 4", figs=[one(35, 2)]),
        card("Ikki usul", "$14 - 8$: o‘nlikdan — $4 + (10 - 8) = 6$; bo‘laklab — $14 - 4 - 4 = 6$. Javob bir xil.",
             36, "10 gacha kamaytirish bilan. Nimani sezdingiz?", figs=[one(36, 3)]),
    ],
    examples=[
        ex("Muz bo‘lakchalari",
           "Likopchada 11 ta muz bo‘lakchasi bor edi. 6 tasi qoldi. Nechtasi suvda erib ketdi?",
           ["$11 - 6$.", "$1 + (10 - 6) = 1 + 4 = 5$."], "5 ta", 35,
           "Likopchada 11 ta muz bo'lakchasi bor edi.", fig=one(35, 3)),
    ],
    qs=[
        num("$16 - 9 = ?$", "7", ["$6 + (10 - 9)$.", "$6 + 1 = 7$."], 35, "Namunaga qarab hisoblang.", fig=one(35, 4)),
        num("$17 - 8 = ?$", "9", ["$7 + (10 - 8)$.", "$7 + 2 = 9$."], 35, "Namunaga qarab hisoblang.", fig=one(35, 4)),
        num("15 ta muz bo‘lakchasidan 8 tasi sharbatga solindi. Nechtasi qoldi?", "7",
            ["$5 + (10 - 8)$.", "$5 + 2 = 7$."], 36, "uchun unga 8 ta muz bo'lakchasini solsa,", fig=one(36, 1)),
        num("$14 - 8 = ?$", "6", ["$4 + (10 - 8) = 4 + 2 = 6$."], 36, "10 gacha kamaytirish bilan. Nimani sezdingiz?", fig=one(36, 3)),
        num("$13 - 7 = ?$", "6", ["$3 + (10 - 7)$.", "$3 + 3 = 6$."], 35, "1 2 - 8 = 2 + (10 - 8) = 2 + 2 = 4"),
        ch("$12 - 8$ o‘nlikdan ayirish usulida qanday yoziladi?", ["$2 + (10 - 8)$", "$8 + (10 - 2)$", "$12 + (10 - 8)$"],
           ["12 = 10 + 2.", "8 ni o‘nlikdan ayiramiz va 2 ni qo‘shamiz."], 35, "1 2 - 8 = 2 + (10 - 8) = 2 + 2 = 4", fig=one(35, 2)),
    ])

# 58-mavzu --------------------------------------------------------------
lesson(
    "Yaxlit sonlar",
    figures=B.figs(37, 38),
    cards=[
        card("Yaxlit sonlar", "**Yaxlit sonlar** — nol bilan tugaydigan sonlar: 10, 20, 30, ..., 100.",
             37, "nol bilan tugaydigan sonlar", figs=[one(37, 1)]),
        card("O‘nliklar", "Yigirma — 2 o‘nlik, qirq — 4 o‘nlik, oltmish — 6 o‘nlik, yuz — 10 o‘nlik.",
             37, "Sonlarni o‘qing. Ularda necha o‘nlik bor?", figs=[one(37, 2)]),
        card("O‘nlab qo‘shish", "$2$ o‘nlik $+ 3$ o‘nlik $= 5$ o‘nlik $= 50$.",
             37, "Namuna: 2 o'nlik + 3 o'nlik = 50", figs=[one(37, 4)]),
    ],
    examples=[
        ex("Ruchkalar",
           "Sharikli ruchka 80 yildan beri bor. 40 yildan keyin «yozing-o‘chiring» ruchkasi chiqdi. U necha yildan beri bor?",
           ["8 o‘nlik − 4 o‘nlik = 4 o‘nlik.", "$80 - 40 = 40$."], "40 yil", 38, "80 yildan buyon odamlar uchi sharikli ruchkadan"),
    ],
    qs=[
        num("$30 + 30 = ?$", "60", ["3 o‘nlik + 3 o‘nlik = 6 o‘nlik.", "60."], 38,
            "Chizg'ichdan foydalanib amallarni bajaring.", fig=one(38, 1)),
        num("$80 - 70 = ?$", "10", ["8 o‘nlik − 7 o‘nlik = 1 o‘nlik.", "10."], 38,
            "Chizg'ichdan foydalanib amallarni bajaring.", fig=one(38, 1)),
        num("3 o‘nlik + 5 o‘nlik = ?", "80", ["8 o‘nlik.", "80."], 37, "Namuna: 2 o'nlik + 3 o'nlik = 50", fig=one(37, 4)),
        num("Ellik — necha o‘nlik?", "5", ["$50 = 5$ o‘nlik."], 38,
            "Jadvalni birinchi qatordagi namuna bo‘yicha to'ldiring.", fig=one(38, 2)),
        ch("10, 20, ?, 40 — qaysi son tushib qolgan?", ["30", "25", "50"], ["Har safar 10 qo‘shiladi.", "$20 + 10 = 30$."], 37,
           "Tushirib qoldirilgan sonlarni yozing.", fig=one(37, 3)),
        ch("Qaysi son yaxlit?", ["70", "57", "75"], ["Yaxlit son nol bilan tugaydi.", "70."], 37, "nol bilan tugaydigan sonlar"),
    ])

finish()
