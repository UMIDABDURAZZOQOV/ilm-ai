"""Matematika 1-sinf, 3-qism: 18-21-mavzular (taqqoslashga doir masalalar). PDF 36-43."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 3)
one = B.one

start("math-uz-g1-p3", 4, "Taqqoslashga doir masalalar",
      "grade1/g1p3-ch04-taqqoslash-masalalari.json", first=18)

# 18-mavzu --------------------------------------------------------------
lesson(
    "Qancha ko‘p? Qancha kam?",
    figures=B.figs(36, 37),
    cards=[
        card("Taqqoslash qoidasi", "Bir son boshqasidan **qancha katta** ekanligini bilish uchun **katta sondan kichik sonni ayiramiz**.\n\n"
             "Xuddi shu ayirma kichik son kattasidan **qancha kam** ekanini ham ko‘rsatadi.",
             36, "bilish uchun katta sondan kichik sonni ayirish kerak", figs=[one(36, 1)]),
        card("Namuna", "1-«A» sinf 8 ta, 1-«B» sinf 6 ta rasm chizdi.\n\n$8 > 6$ — 1-«A» ko‘p. $8 - 6 = 2$ — 2 ta rasm ko‘p.",
             36, "sinf o'quvchilari esa 6 ta rasm chizishdi", figs=[one(36, 2)]),
    ],
    examples=[
        ex("Tasmalar",
           "Aziza 7 ta, Madina 9 ta tasma qirqdi. Kim ko‘p va qancha ko‘p qirqdi?",
           ["$9 > 7$ — Madina ko‘p.", "$9 - 7 = 2$."], "Madina, 2 ta ko‘p", 36,
           "Aziza 7 ta tasma, Madina esa 9 ta tasma", fig=one(36, 3)),
    ],
    qs=[
        num("Namoyishda 7 ta tank va 10 ta harbiy mashina. Mashinalar tanklardan nechta ko‘p?", "3",
            ["$10 - 7 = 3$."], 36, "harbiy namoyishda 7 ta tank va 10 ta"),
        num("Lola 8 satr, Komila 12 satr she’r yodlaydi. Komilaniki necha satr ko‘p?", "4",
            ["$12 - 8 = 4$."], 37, "Lola bayram uchun 8 satr, Komila esa 12 satr"),
        num("$6 + 12 + 2 - 7 = ?$", "13", ["$6 + 12 = 18$, $18 + 2 = 20$.", "$20 - 7 = 13$."], 37, "7. Hisoblang."),
        num("$40 + 20 + 30 - 50 = ?$", "40", ["$40 + 20 + 30 = 90$.", "$90 - 50 = 40$."], 37, "7. Hisoblang."),
        ch("Namuna: «10 gacha: 3 + 7». «20 gacha» qatorida 17 ni qanday to‘ldiramiz?", ["$17 + 3$", "$17 + 13$", "$17 - 3$", "$17 + 7$"],
           ["20 gacha yetishi kerak.", "$20 - 17 = 3$ → $17 + 3$."], 37, "Jadvaldagi sonlarni ikkinchi ustundagi namuna", fig=one(37, 1)),
        ch("«12 gacha» qatorida 8 ni qanday to‘ldiramiz?", ["$8 + 4$", "$8 + 2$", "$8 + 12$", "$8 + 3$"],
           ["$12 - 8 = 4$."], 37, "Jadvaldagi sonlarni ikkinchi ustundagi namuna", fig=one(37, 1)),
        ch("Harbiy texnika rasmida avval nima qilish kerak?", ["Har bir texnika turini sanash", "Rasmni bo‘yash", "Faqat tanklarni sanash"],
           ["Har bir turdagi vositalar sanaladi, keyin sonlar kattasidan kichigiga tartiblanadi."], 37,
           "Rasmda harbiy texnika vositalarining har biri nechtadan", fig=one(37, 2)),
    ])

# 19-mavzu --------------------------------------------------------------
lesson(
    "Taqqoslash: sayyoralar",
    figures=B.figs(38, 39),
    cards=[
        card("Qancha katta? Qancha kichik?", "Ikki sonni taqqoslab, **kattasidan kichigini ayiramiz**.\n\n"
             "Uranning yo‘ldoshlari 27 ta, Neptunniki 14 ta: $27 - 14 = 13$ ta ko‘p.",
             38, "Uranning yo'ldoshi ko‘pmi yoki Neptunnikimi", figs=[one(38, 1), one(38, 3)]),
        card("Quyosh tizimi", "Quyosh atrofida 8 ta sayyora aylanadi: Merkuriy, Venera, Yer, Mars, Yupiter, Saturn, Uran, Neptun.\n\n"
             "Eng kattasi — Yupiter, eng kichigi — Merkuriy.",
             38, "Quyosh atrofida aylanuvchi sayyoralar", figs=[one(38, 2)]),
    ],
    examples=[
        ex("Yulduzchalar",
           "Birinchi qator 14 ta, ikkinchi qator 19 ta yulduzcha oldi. Ikkinchi qator qancha ko‘p oldi?",
           ["$19 > 14$.", "$19 - 14 = 5$."], "5 ta ko‘p", 39, "birinchi qator 14 ta yulduzcha"),
    ],
    qs=[
        num("Yupiterning yo‘ldoshlari 79 ta, Marsniki 2 ta. Yupiterniki nechta ko‘p?", "77",
            ["$79 - 2 = 77$."], 38, "Sayyoralarning yo'ldoshlari soni", fig=one(38, 3)),
        num("17 nafar o‘quvchi Yer, 8 nafari Yupiter maketini yasadi. Yer maketini yasaganlar necha nafar ko‘p?", "9",
            ["$17 - 8 = 9$."], 39, "17 nafar o‘quvchi Yerning maketini"),
        num("$(53 + 45)$ ifodaning qiymati 67 dan qancha ko‘p?", "31",
            ["$53 + 45 = 98$.", "$98 - 67 = 31$."], 39, "ifodaning qiymati 67 sonidan qancha ko‘p"),
        num("28 va 30 sonlari yig‘indisi nechaga teng?", "58", ["$28 + 30 = 58$."], 39, "28 va 30 sonlari yig'indisi"),
        ch("Qaysi sayyoraning yo‘ldoshi eng ko‘p?", ["Saturn (82)", "Yupiter (79)", "Uran (27)", "Neptun (14)"],
           ["Jadvaldagi eng katta son — 82.", "Saturn."], 38, "Qaysi sayyoraning yo'ldoshi eng ko'p", fig=one(38, 3)),
        ch("Yashiringan so‘zlar: a1 d2 a4 e1 e3, b1 a3 d3 a3 d1 b2, b3 d2 a2 e4 e2 a3 d1, a4 a3 d1. Qaysi so‘z «ortiqcha»?",
           ["QUYOSH", "VENERA", "YUPITER", "YER"],
           ["So‘zlar: QUYOSH, VENERA, YUPITER, YER.", "Venera, Yupiter, Yer — sayyoralar, Quyosh — yulduz."], 39,
           "Yashiringan so'zlarni aniqlab yozing", fig=one(39, 1)),
        ch("Uchburchak qonuniyati: 9, 3, 3 → 15; 10, 5, 5 → 20. ?, 4, 4 → 13 bo‘lsa, ? qaysi son?", ["5", "4", "9", "13"],
           ["Uchala son yig‘indisi o‘rtadagi songa teng.", "$13 - 4 - 4 = 5$."], 38, "Qonuniyatni aniqlang.", fig=one(38, 1)),
    ])

# 20-mavzu --------------------------------------------------------------
lesson(
    "Taqqoslash: yulduzlar turkumi",
    figures=B.figs(40, 41),
    cards=[
        card("? ta ko‘p (kam)", "Qisqa yozuv: I — □, II — □, «? ta ko‘p (kam)».\n\n"
             "Bo‘ri turkumida 70 ta, Kaptar turkumida 40 ta yulduz: $70 - 40 = 30$ ta ko‘p.",
             41, "Bo‘ri yulduzlar turkumida 70 ta", figs=[one(40, 1), one(41, 1)]),
        card("Yulduzlar turkumi", "Har bir turkumdagi yulduzlarni sanaymiz va taqqoslaymiz.\n\n"
             "Katta Ayiq va Kichik Ayiqda 7 tadan, Jirafa va Kassiopeyada 5 tadan yulduz bor.",
             40, "Har bir yulduzlar turkumida nechtadan yulduz bor", figs=[one(40, 3)]),
    ],
    examples=[
        ex("Topamiz",
           "70 soni 85 sonidan qancha kam?",
           ["Kattasidan kichigini ayiramiz.", "$85 - 70 = 15$."], "15 ta kam", 40, "70 soni 85 sonidan qancha kam"),
    ],
    qs=[
        num("7 sonidan 8 ta ortiq sonni toping.", "15", ["$7 + 8 = 15$."], 40, "7 sonidan 8 ta ortiq sonni"),
        num("16 sonidan 9 ta kam sonni toping.", "7", ["$16 - 9 = 7$."], 40, "16 sonidan 9 ta kam sonni"),
        num("85 soni 71 dan nechta ortiq?", "14", ["$85 - 71 = 14$."], 41, "85 soni 71 sonidan nechta ortiq"),
        num("Raketa 43 dan boshlab: $+22$, $-15$, $-40$, $+18$, $-15$, $-6$. Oxirgi yulduzchada qaysi son?", "7",
            ["65, 50, 10, 28, 13.", "$13 - 6 = 7$."], 41, "Sinfdoshingiz bilan musobaqalashing", fig=one(41, 2)),
        ch("Katta Ayiq turkumida nechta yulduz bor?", ["7", "5", "6", "8"],
           ["Rasmda yulduzlarni sanaymiz: 7 ta."], 40, "Har bir yulduzlar turkumida nechtadan yulduz bor", fig=one(40, 3)),
        ch("Qandil, lampa, gugurt, sham va Quyosh orasida eng yorqini qaysi?", ["Quyosh", "Lampa", "Qandil", "Sham"],
           ["Quyosh — eng yorqin yorug‘lik manbai."], 40, "Quyidagi predmetlar nomini ular yorqinligining ortib borishi",
           fig=one(40, 2)),
        ch("Me, Ve, …, Ma, …, Sa, …, Ne — tushirib qoldirilgan sayyoralar qaysilar?",
           ["Yer, Yupiter, Uran", "Oy, Yupiter, Uran", "Yer, Pluton, Uran"],
           ["Tartib: Merkuriy, Venera, Yer, Mars, Yupiter, Saturn, Uran, Neptun."], 41,
           "tushirib qoldirilgan sayyoralar nomini", fig=one(41, 3)),
    ])

# 21-mavzu --------------------------------------------------------------
lesson(
    "Taqqoslash: masalalar yechish",
    figures=B.figs(42, 43),
    cards=[
        card("Qisqa shart", "Teleskoplar — 45 ta, xaritalar — 12 ta. «? ta ko‘p».\n\nYechim: $45 - 12 = 33$ ta ko‘p.",
             42, "Tayanch so‘zlar:", figs=[one(42, 1), one(42, 3)]),
        card("Teskari masala", "Sxema: 12 va 7. Masala: «12 dan 7 qancha kam?» — $12 - 7 = 5$.\n\n"
             "Teskari masala: «7 ga qancha qo‘shsak 12 bo‘ladi?» — yana 5.",
             43, "Sxema bo‘yicha masala tuzing", figs=[one(43, 1)]),
    ],
    examples=[
        ex("Kosmonavtlar",
           "Yuriy Gagarin 27 yoshida, Vladimir Janibekov 37 yoshida koinotga ilk bor uchgan. Kimning yoshi katta va necha yosh?",
           ["$37 > 27$ — Janibekov katta.", "$37 - 27 = 10$."], "Janibekov, 10 yosh katta", 43,
           "Yuriy Gagarin 27 yoshida koinotga uchgan", fig=one(43, 4)),
    ],
    qs=[
        num("76 soni 88 sonidan qancha kichik?", "12", ["$88 - 76 = 12$."], 42, "76 soni 88 sonidan qancha kichik"),
        num("77 va 12 sonlari ayirmasi nechaga teng?", "65", ["$77 - 12 = 65$."], 42, "77 va 12 sonlari ayirmasini"),
        num("$78 - (45 - 12) = ?$", "45", ["$45 - 12 = 33$.", "$78 - 33 = 45$."], 43, "7. Misollarni yeching."),
        num("$54 + (13 + 21) = ?$", "88", ["$13 + 21 = 34$.", "$54 + 34 = 88$."], 43, "7. Misollarni yeching."),
        ch("Natijalarni o‘sish tartibida joylang: E 35 − 5, E 24 − 10, K 65 − 22, L 42 − 21, O 76 − 15, P 97 − 12, S 57 − 17, T 30 − 20. Qaysi so‘z?",
           ["TELESKOP", "TELEFON", "SKELET", "POLKES"],
           ["T 10, E 14, L 21, E 30, S 40, K 43, O 61, P 85.", "TELESKOP."], 42,
           "Hisoblash natijalarini o‘sish tartibida", fig=one(42, 2)),
        ch("Sariq yulduzlar qizildan, qizil ko‘kdan, ko‘k yashildan ko‘p bo‘lishi kerak. 10 ta yulduz bo‘lsa, qaysi bo‘yash to‘g‘ri?",
           ["4 sariq, 3 qizil, 2 ko‘k, 1 yashil", "1 sariq, 2 qizil, 3 ko‘k, 4 yashil", "3 sariq, 3 qizil, 2 ko‘k, 2 yashil"],
           ["$4 > 3 > 2 > 1$.", "$4 + 3 + 2 + 1 = 10$."], 43, "Yulduzlarni shunday bo‘yangki", fig=one(43, 3)),
    ])

finish()
