"""Matematika 1-sinf, 4-qism: kitobdagi 129-136-mavzular (tenglik va tengsizliklar, ifodalar, amallar xossalari,
rim raqamlari), qism ichida 18-25-darslar. PDF 39-54."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 4)
one = B.one

start("math-uz-g1-p4", 4, "Ifodalar, tengsizliklar va rim raqamlari",
      "grade1/g1p4-ch04-ifodalar-tengsizliklar.json", first=18)

# 129-mavzu -------------------------------------------------------------
lesson(
    "Tenglik va tengsizliklar",
    figures=B.figs(39, 40),
    cards=[
        card("Tenglik va tengsizlik", "“=” belgili ifodalar **tenglik** deyiladi: $12 + 23 = 35$.\n\n"
             "“>” yoki “<” belgili ifodalar **tengsizlik** deyiladi: $16 < 18$, $25 > 13$.",
             39, "belgili ifodalar tenglik deyiladi", figs=[one(39, 1), one(39, 3)]),
        card("Taqqoslab yozamiz", "Ikki son yoki ikki miqdorni taqqoslab, ular orasiga “>”, “<” yoki “=” qo‘yamiz.\n\n"
             "Masalan, 1 minutda o‘g‘il bolalar 40 marta, qizlar 50 marta sakradi: $40 < 50$.",
             40, "Jadvalga qarab tenglik va tengsizliklar", figs=[one(40, 1), one(40, 2)]),
    ],
    examples=[
        ex("Basketbol o‘yini",
           "Basketbolda «B» jamoa 58 ochko, «A» jamoa 44 ochko to‘pladi. Qaysi jamoa g‘alaba qozondi va necha ochko ko‘p?",
           ["$58 > 44$ — «B» jamoa g‘olib.", "$58 - 44 = 14$."],
           "«B» jamoa, 14 ochko ko‘p", 39, "Biz qanday o'yin haqida gapirayapmiz", fig=one(39, 4)),
    ],
    qs=[
        ch("Taqqoslang: $16 \\;\\square\\; 18$", ["<", ">", "="],
           ["16 soni 18 dan kichik."], 39, "Sonlarni taqqoslang", fig=one(39, 2)),
        ch("Taqqoslang: $92 \\;\\square\\; 29$", [">", "<", "="],
           ["92 da 9 ta o‘nlik, 29 da 2 ta o‘nlik — 92 katta."], 39, "Sonlarni taqqoslang", fig=one(39, 2)),
        num("Kitobda $46 = 34 - 12$ deb yozilgan — bu xato. $34 - 12$ aslida nechaga teng?", "22",
            ["$34 - 12 = 22$.", "Demak to‘g‘risi: $46 > 34 - 12$."], 39, "Belgilarni qo'yishdagi xatolarni toping", fig=one(39, 3)),
        num("1 minutda o‘g‘il bolalar 40 marta, qizlar 50 marta sakradi. Qizlar necha marta ko‘p sakradi?", "10",
            ["$50 - 40 = 10$."], 40, "Jadvalga qarab tenglik va tengsizliklar", fig=one(40, 1)),
        num("Gavdani yerdan ko‘tarish: o‘g‘il bolalar 17 marta, qizlar 11 marta. Farqi nechta?", "6",
            ["$17 - 11 = 6$."], 40, "Jadvalga qarab tenglik va tengsizliklar", fig=one(40, 1)),
        ch("Darvozadan maktab eshigigacha Aziz 50 qadam, Sarvar 60 qadam bosdi. Kimning qadami kengroq?",
           ["Aziz", "Sarvar", "Ikkalasiniki teng"],
           ["Bir xil yo‘lni kamroq qadamda bosgan bolaning qadami kengroq.", "$50 < 60$ — Aziz."],
           40, "Darvozadan maktab eshigigacha Aziz 50 qadam"),
    ])

# 130-mavzu -------------------------------------------------------------
lesson(
    "Sonli va harfiy ifodalar",
    figures=B.figs(41, 42),
    cards=[
        card("Sonli ifoda", "Sonlar va matematik belgilardan tuzilgan ifoda **sonli ifoda** deyiladi.\n\n"
             "Masalan: $9 + 16$, $15 - 8$. Sonli ifodaning qiymatini darhol hisoblash mumkin.",
             41, "matematik ifodalar sonli ifodalar deyiladi", figs=[one(41, 1), one(41, 3)]),
        card("Harfiy ifoda va o‘zgaruvchi", "Ifodada sonlar va belgilardan tashqari **harflar** ham bo‘lsa, u **harfiy ifoda** deyiladi: $72 + a$, $81 - b$.\n\n"
             "Harf bilan berilgan noma’lum qiymat **o‘zgaruvchi** deyiladi.",
             41, "Harf bilan berilgan noma’lum qiymatga", figs=[one(41, 2), one(42, 1)]),
    ],
    examples=[
        ex("Olcha masalasi",
           "Daraxtdan 20 kg olcha terildi. Ona $d$ kg olchadan murabbo qaynatdi. Qancha olcha qoldi?",
           ["Bor edi 20 kg, ishlatildi $d$ kg.", "Qolgani — ayirma: $20 - d$."],
           "$20 - d$ kg", 42, "Daraxtdan 20 kg olcha terildi", fig=one(42, 2)),
    ],
    qs=[
        num("Sonli ifodani hisoblang: $9 + 16 = ?$", "25",
            ["$9 + 16 = 25$."], 41, "Sonli ifodalarni sariq qalam bilan", fig=one(41, 3)),
        num("Sonli ifodani hisoblang: $15 - 8 = ?$", "7",
            ["$15 - 8 = 7$."], 41, "Sonli ifodalarni sariq qalam bilan", fig=one(41, 3)),
        ch("Qaysi ifoda **harfiy**?", ["$72 + a$", "$9 + 16$", "$15 - 8$"],
           ["Harfiy ifodada harf qatnashadi — bu $72 + a$."], 41, "harfiy ifodalar deyiladi", fig=one(41, 3)),
        ch("Harf bilan berilgan noma’lum qiymat nima deyiladi?", ["O‘zgaruvchi", "Tenglik", "Yig‘indi"],
           ["Bunday harf o‘zgaruvchi deyiladi."], 41, "Harf bilan berilgan noma’lum qiymatga"),
        num("Sxema bo‘yicha $a + b = c$. Agar $a = 30$ va $b = 12$ bo‘lsa, $c$ nechaga teng?", "42",
            ["$30 + 12 = 42$."], 42, "Tenglikni sxemaga qarab yozing", fig=one(42, 1)),
        ch("Ona $a$ kg apelsin va $b$ kg olma sotib oldi. Hammasi bo‘lib qancha meva oldi?",
           ["$a + b$", "$a - b$", "$b - a$"],
           ["Hammasini topish uchun qo‘shamiz: $a + b$."], 42, "Ona a kg apelsin va b kg olma"),
        ch("Ona kuvachaga $k$ litr sharbat quydi, qolgan 3 litrini idishda qoldirdi. Ona necha litr sharbat tayyorlagan?",
           ["$k + 3$", "$k - 3$", "$3 - k$"],
           ["Kuvachadagi va idishdagi sharbatni qo‘shamiz: $k + 3$."], 42, "Ona necha litr sharbat tayyorlagan"),
    ])

# 131-mavzu -------------------------------------------------------------
lesson(
    "Ifoda",
    figures=B.figs(43, 44),
    cards=[
        card("Ifoda nimadan tuziladi", "Ifoda **raqamlar**, **harflar** va **belgilardan** tuziladi.\n\n"
             "Harfiy ifodalarda lotin alifbosidagi harflardan foydalaniladi: $a, b, c, d, \\dots$",
             43, "Harfiy ifodalarda lotin alifbosidagi harflardan", figs=[one(43, 1), one(43, 3)]),
        card("Ifodani o‘qiymiz", "$3 + y$ — 3 bilan $y$ ning **yig‘indisi**.\n\n$d - 15$ — $d$ bilan 15 ning **ayirmasi**.",
             44, "d bilan 15 ning ayirmasi", figs=[one(44, 1)]),
    ],
    examples=[
        ex("Bayramga ichimliklar",
           "Bolalar bayramiga $m$ shisha sharbat va $b$ shisha limonad keltirildi. Hammasi bo‘lib nechta shisha keltirilgan?",
           ["Sharbat va limonadni qo‘shamiz.", "Ifoda: $m + b$."],
           "$m + b$ shisha", 44, "Bolalar bayramiga m shisha sharbat"),
    ],
    qs=[
        num("$67 - 35 = ?$", "32",
            ["$60 - 30 = 30$, $7 - 5 = 2$.", "$30 + 2 = 32$."], 44, "Ifodalarni o'qing", fig=one(44, 1)),
        num("$45 + 14 - 33 + 61 = ?$", "87",
            ["$45 + 14 = 59$.", "$59 - 33 = 26$.", "$26 + 61 = 87$."], 44, "Sinfdoshingiz bilan musobaqalashing", fig=one(44, 3)),
        num("$37 + 32 - 28 + 14 = ?$", "55",
            ["$37 + 32 = 69$.", "$69 - 28 = 41$.", "$41 + 14 = 55$."], 44, "Sinfdoshingiz bilan musobaqalashing", fig=one(44, 3)),
        ch("Limonadda $p$ qoshiq, pecheniyda $t$ qoshiq shakar bor. Amir ikkalasini yedi. U necha qoshiq shakar yedi?",
           ["$p + t$", "$p - t$", "$t - p$"],
           ["Ikkala shakarni qo‘shamiz: $p + t$."], 44, "Kichik shishadagi gazli limonadda p qoshiq shakar"),
        ch("Harfiy ifodalarda qaysi alifbo harflaridan foydalaniladi?", ["Lotin", "Kirill", "Arab"],
           ["Ifodalarda lotin harflari ishlatiladi: $a, b, c, x, y$."], 43, "Harfiy ifodalarda lotin alifbosidagi harflardan",
           fig=one(43, 3)),
        ch("$d - 15$ qanday o‘qiladi?", ["$d$ bilan 15 ning ayirmasi", "$d$ bilan 15 ning yig‘indisi", "15 bilan $d$ ning yig‘indisi"],
           ["“−” belgisi ayirmani bildiradi."], 44, "d bilan 15 ning ayirmasi"),
    ])

# 132-mavzu -------------------------------------------------------------
lesson(
    "Ifodalarning qiymatlarini taqqoslash",
    figures=B.figs(45, 46),
    cards=[
        card("Qo‘shsak — ortadi, ayirsak — kamayadi", "Songa biror son qo‘shilsa, natija katta bo‘ladi: $x + 5 > x$.\n\n"
             "Sondan biror son ayirilsa, natija kichik bo‘ladi: $y - 2 < y$.",
             45, "Tengsizlik belgilari yordamida yozing", figs=[one(45, 2), one(45, 3)]),
        card("Xato yozuvni topamiz", "$82 - 22 > 82$ — **noto‘g‘ri**: ayirsak, son kamayadi.\n\n"
             "$h - 6 < h$ — **to‘g‘ri**. $t + 18 = t - 18$ — **noto‘g‘ri**: qo‘shilgan va ayirilgan son teng bo‘lmaydi.",
             45, "Noto‘g‘ri tenglik va tengsizliklarni o'chiring", figs=[one(45, 4)]),
    ],
    examples=[
        ex("$x$ ni taxmin qilamiz",
           "$x$ va 6 sonlari yig‘indisi 10 va $x$ sonlari ayirmasiga teng: $x + 6 = 10 - x$. $x$ nechaga teng?",
           ["$x = 1$ bo‘lsa: $7$ va $9$ — teng emas.", "$x = 2$ bo‘lsa: $2 + 6 = 8$, $10 - 2 = 8$ — teng."],
           "$x = 2$", 46, "x va 6 sonlari yig'indisi 10 va x sonlari ayirmasiga teng"),
    ],
    qs=[
        num("$82 - 22 = ?$ (shundan $82 - 22 > 82$ yozuvi to‘g‘rimi, bilib olamiz)", "60",
            ["$82 - 22 = 60$.", "$60 < 82$, demak yozuv noto‘g‘ri."], 45, "Noto‘g‘ri tenglik va tengsizliklarni o'chiring",
            fig=one(45, 4)),
        ch("Qaysi yozuv **to‘g‘ri**?", ["$h - 6 < h$", "$37 + 21 < 21$", "$82 - 22 > 82$"],
           ["Ayirsak, son kamayadi — $h - 6 < h$ to‘g‘ri."], 45, "Noto‘g‘ri tenglik va tengsizliklarni o'chiring",
           fig=one(45, 4)),
        ch("Taqqoslang: $x + 5 \\;\\square\\; x$", [">", "<", "="],
           ["Songa 5 qo‘shilsa, u ortadi."], 45, "Tengsizlik belgilari yordamida yozing", fig=one(45, 2)),
        ch("Aziz kuniga 6 km yurishi kerak. Bugun $x$ km yurdi. U yana necha km yurishi kerak?",
           ["$6 - x$", "$6 + x$", "$x - 6$"],
           ["Kerakli yo‘ldan yurilganini ayiramiz: $6 - x$."], 46, "Aziz kuniga 6 km piyoda yurishi kerak"),
        num("Aziz kuniga 6 km yurishi kerak. Bugun 4 km yurdi. Yana necha km yurishi kerak?", "2",
            ["$6 - 4 = 2$."], 46, "Aziz kuniga 6 km piyoda yurishi kerak"),
        ch("Toshkentdan Qibraygacha $t$ km, Qibraydan Chirchiqqacha $m$ km. Toshkentdan Chirchiqqacha necha km?",
           ["$t + m$", "$t - m$", "$m - t$"],
           ["Ikki bo‘lak yo‘lni qo‘shamiz: $t + m$."], 46, "Toshkentdan Qibraygacha t km", fig=one(46, 2)),
        num("Sayyoh yo‘lga kunning yarmida (tushda) chiqdi va tunning yarmida qaytdi. U necha soat yo‘lda bo‘lgan?", "12",
            ["Kun yarmi — soat 12, tun yarmi — soat 24.", "$24 - 12 = 12$."], 46, "Sayyoh yo'lga kunning yarmida chiqdi"),
    ])

# 133-mavzu -------------------------------------------------------------
lesson(
    "Ifodaning qiymatini hisoblash",
    figures=B.figs(47, 48),
    cards=[
        card("Ifodaning qiymati", "Harfiy ifodaning qiymatini topish uchun harf o‘rniga uning sonini qo‘yib hisoblaymiz.\n\n"
             "Masalan, $x + 11$ da $x = 17$ bo‘lsa: $17 + 11 = 28$.",
             47, "x = 17 bolganda hisoblang", figs=[one(47, 4), one(47, 2)]),
        card("Hisoblamasdan taqqoslash", "Bir xil songa katta son qo‘shilsa, natija katta bo‘ladi: $67 + h > h$, $t - 14 < t + 15$.\n\n"
             "Harfning qiymatini bilmasak, ifodani hisoblab bo‘lmaydi: $20 + (d - 11)$.",
             48, "Hisoblamasdan taqqoslang", figs=[one(47, 3)]),
    ],
    examples=[
        ex("Chiniqish guruhi",
           "Chiniqish guruhiga yil boshida $x$ kishi qatnashgan. Hozir ularning soni 11 nafarga ortgan. $x = 17$ bo‘lsa, guruhda necha kishi bor?",
           ["Ifoda: $x + 11$.", "$x = 17$: $17 + 11 = 28$."],
           "28 kishi", 47, "Chiniqish guruhiga yilning boshida x kishi", fig=one(47, 4)),
    ],
    qs=[
        num("Yashil doira + uchburchak + qizil doira = 38; yashil doira + uchburchak = 26. Ikkita qizil doira nechaga teng?", "24",
            ["Bitta qizil doira: $38 - 26 = 12$.", "Ikkitasi: $12 + 12 = 24$."], 47, "sonlar, harflar va belgilar",
            fig=one(47, 1)),
        num("$36 + 21 + (50 - 40) = ?$", "67",
            ["$50 - 40 = 10$.", "$36 + 21 = 57$.", "$57 + 10 = 67$."], 47, "Qaysi ifodani hisoblash mumkin emas"),
        num("$45 + (11 + 21) = ?$", "77",
            ["$11 + 21 = 32$.", "$45 + 32 = 77$."], 47, "Qaysi ifodani hisoblash mumkin emas"),
        ch("Qaysi ifodani hisoblash **mumkin emas**?",
           ["$20 + (d - 11)$", "$45 + (11 + 21)$", "$42 - 11 + (34 + 30)$"],
           ["$d$ ning qiymati berilmagan — bu ifodani hisoblab bo‘lmaydi."], 47, "Qaysi ifodani hisoblash mumkin emas"),
        num("Lola dush ostida 10 sekunddan, Kamola 20 sekunddan turdi. Kamolaning vaqti necha sekund ko‘p?", "10",
            ["$20 - 10 = 10$."], 48, "Kamolaning chiniqish vaqti Lolanikidan", fig=one(48, 1)),
        num("O‘tloqda 12 ta oyoq kiyimi turibdi. Necha nafar bola yalang oyoq yuribdi?", "6",
            ["Har bir bolada 2 ta oyoq kiyimi bor.", "$2 + 2 + 2 + 2 + 2 + 2 = 12$ — 6 ta bola."], 48,
            "o'tloqda 12 ta oyoq kiyimi"),
        ch("Hisoblamasdan taqqoslang: $67 + h \\;\\square\\; h$", [">", "<", "="],
           ["$h$ ga 67 qo‘shilgan — natija katta."], 48, "Hisoblamasdan taqqoslang"),
    ])

# 134-mavzu -------------------------------------------------------------
lesson(
    "Matematik amallarning xossalari",
    figures=B.figs(49, 50),
    cards=[
        card("O‘rin almashtirish xossasi", "Qo‘shiluvchilarning o‘rni almashsa, yig‘indi o‘zgarmaydi:\n\n$a + b = b + a$.\n\n"
             "Masalan, $56 + 14 = 14 + 56$.",
             49, "almashtirish xossasini eslang", figs=[one(49, 1)]),
        card("Guruhlash xossasi", "Uchta sonni qo‘shganda ularni istalgancha guruhlash mumkin:\n\n$(a + b) + c = a + (b + c)$.\n\n"
             "Qulay sonlarni avval qo‘shamiz: $(18 + 5) + 5 = 18 + (5 + 5)$.",
             50, "Guruhlash xossasi eslang", figs=[one(49, 2)]),
    ],
    examples=[
        ex("Qulay usul bilan hisoblaymiz",
           "$(67 + 4) + 6$ ni qulay usul bilan hisoblang.",
           ["Guruhlaymiz: $67 + (4 + 6)$.", "$4 + 6 = 10$.", "$67 + 10 = 77$."],
           "77", 50, "qulay usul bilan hisoblang"),
    ],
    qs=[
        num("$56 + 14 = 14 + \\square$. Katakka qaysi son yoziladi?", "56",
            ["O‘rin almashtirish xossasi: $56 + 14 = 14 + 56$."], 49, "tushirib qoldirilgan qismini yozing"),
        num("$48 + 20 = \\square + 48$. Katakka qaysi son yoziladi?", "20",
            ["$48 + 20 = 20 + 48$."], 49, "tushirib qoldirilgan qismini yozing"),
        num("$a = 6$, $b = 7$ bo‘lsa, $a + b = ?$ (u $b + a$ ga ham teng)", "13",
            ["$6 + 7 = 13$ va $7 + 6 = 13$."], 49, "bo‘lganda tekshirishni bajaring"),
        num("$(38 + 8) + 12 = ?$", "58",
            ["$38 + 8 = 46$.", "$46 + 12 = 58$.", "Tekshiruv: $38 + (8 + 12) = 38 + 20 = 58$."], 50,
            "bo'lganda tekshirishni bajaring"),
        num("$2 + (43 + 18) = ?$", "63",
            ["$(2 + 18) + 43 = 20 + 43 = 63$."], 50, "qulay usul bilan hisoblang"),
        ch("$(x + 3) + 12$ ni qisqartirib yozing.", ["$x + 15$", "$x + 36$", "$x + 9$"],
           ["Guruhlaymiz: $x + (3 + 12) = x + 15$."], 50, "ifodani qisqartirib"),
        ch("Qaysi band sog‘lom turmush tarziga **mos emas**?", ["Kompyuter o‘yinlari", "Sayr", "Chiniqish"],
           ["Ko‘p kompyuter o‘yini sog‘liqqa zarar."], 50, "Hayotning sog'lom turmush tarziga", fig=one(50, 1)),
        num("«10–12 soat uyqu» bandidagi misol: $83 + 13 = ?$", "96",
            ["$83 + 13 = 96$."], 50, "Hayotning sog'lom turmush tarziga", fig=one(50, 1)),
    ])

# 135-mavzu -------------------------------------------------------------
lesson(
    "Sonli va harfiy tengsizliklar",
    figures=B.figs(51, 52),
    cards=[
        card("Tengsizlikning xossalari", "Agar $3 < 4$ bo‘lsa, unda $4 > 3$.\n\n"
             "Agar $45 > 40$ va $40 > 35$ bo‘lsa, unda $45 > 35$.",
             51, "Bu xossalar to‘g‘riligini tekshiring", figs=[one(52, 1)]),
        card("Harfiy tengsizlik", "Harfli tengsizlikda harf o‘rniga bir nechta son qo‘yish mumkin.\n\n"
             "$18 < x < 22$ bo‘lsa, $x$ — 19, 20 yoki 21.",
             51, "x ning o'rniga qo‘yish mumkin bo'lgan", figs=[one(51, 2)]),
    ],
    examples=[
        ex("Kim ko‘p kasal bo‘lgan?",
           "Malika Nigoradan ko‘p, Nigora esa Amiradan ko‘p kun kasal bo‘ldi. Kim ko‘p kasal bo‘lgan: Malikami yoki Nigorami?",
           ["Malika > Nigora > Amira.", "Eng ko‘p — Malika."],
           "Malika", 52, "Malika Nigoradan ko‘p", fig=one(52, 2)),
    ],
    qs=[
        num("Qonuniyatni toping: 12 (5162) 56; 47 (8437) 83; 92 (?) 18. Qavsda qaysi son?", "1982",
            ["Qavsdagi raqamlar: o‘ngdagi sonning 1-raqami, chapdagi sonning 1-raqami, o‘ngdagining 2-raqami, chapdagining 2-raqami.",
             "18 va 92 dan: 1, 9, 8, 2 → 1982."], 51, "harfiy ifoda sonli ifoda", fig=one(51, 1)),
        num("$59 < x < 64$. $x$ o‘rniga nechta son qo‘yish mumkin?", "4",
            ["60, 61, 62, 63 — 4 ta son."], 51, "x ning o'rniga qo‘yish mumkin bo'lgan", fig=one(51, 2)),
        num("$x < 15$. $x$ o‘rniga nechta **ikki xonali** son qo‘yish mumkin?", "5",
            ["10, 11, 12, 13, 14 — 5 ta son."], 51, "x ning o'rniga qo‘yish mumkin bo'lgan", fig=one(51, 2)),
        num("$x > 95$. $x$ bo‘la oladigan eng katta ikki xonali son qaysi?", "99",
            ["96, 97, 98, 99 — eng kattasi 99."], 51, "x ning o'rniga qo‘yish mumkin bo'lgan", fig=one(51, 2)),
        ch("«7 va $x$ sonlari yig‘indisi 13 dan kichik» — tengsizlikni tanlang.",
           ["$7 + x < 13$", "$7 + x > 13$", "$7 - x < 13$"],
           ["Yig‘indi — qo‘shish, kichik — “<”."], 51, "7 va x sonlari yig'indisi 13 dan kichik"),
        ch("«81 va $y$ sonlari ayirmasi 40 dan katta» — tengsizlikni tanlang.",
           ["$81 - y > 40$", "$81 + y > 40$", "$81 - y < 40$"],
           ["Ayirma — ayirish, katta — “>”."], 51, "sonlari ayirmasi 40 dan katta"),
        ch("Qaysi tengsizlik **noto‘g‘ri**?", ["$20 + 30 + 40 < 90$", "$13 + 5 < 20$", "$65 > 62$"],
           ["$20 + 30 + 40 = 90$, $90 < 90$ — noto‘g‘ri (ular teng)."], 52,
           "Kim tezroq hamma to'g'ri tengsizliklarni topadi", fig=one(52, 1)),
    ])

# 136-mavzu -------------------------------------------------------------
lesson(
    "Rim raqamlari",
    figures=B.figs(53, 54),
    cards=[
        card("Arab va rim raqamlari", "Hozir raqamlarning ikki turi ishlatiladi: arab raqamlari (0–9) va rim raqamlari.\n\n"
             "Rim raqamlari: I = 1, V = 5, X = 10, L = 50, C = 100. "
             "Kichik raqam katta raqamdan **oldin** kelsa, ayiriladi: IV = 4, IX = 9; **keyin** kelsa, qo‘shiladi: VI = 6, XI = 11.",
             53, "Hozirgi kunda raqamlarning ikki turidan foydalaniladi", figs=[one(53, 1), one(53, 2)]),
        card("O‘nliklar rim raqamlarida", "X = 10, XX = 20, XXX = 30, XL = 40, L = 50, LX = 60, LXX = 70, LXXX = 80, XC = 90, C = 100.\n\n"
             "Rim raqamlari bilan soat, asr va sanalar yoziladi: biz XXI asrda yashaymiz.",
             53, "yuzliklarni belgilash uchun", figs=[one(53, 3), one(54, 1)]),
    ],
    examples=[
        ex("Cho‘plar bilan tenglik",
           "Cho‘plardan $X - II = IX$ yozilgan. Tenglik to‘g‘ri bo‘lishi uchun bitta cho‘pni oling.",
           ["$X - II = 10 - 2 = 8$, IX esa 9 — noto‘g‘ri.", "II dan bitta cho‘pni olamiz: $X - I = 10 - 1 = 9 = IX$."],
           "$X - I = IX$", 54, "uchun bitta cho'pni oling", fig=one(54, 2)),
    ],
    qs=[
        num("$I + IV = ?$ (javobni arab raqamida yozing)", "5",
            ["$I = 1$, $IV = 4$.", "$1 + 4 = 5$."], 53, "Amallarni bajaring", fig=one(53, 2)),
        num("$X + IX = ?$ (arab raqamida)", "19",
            ["$10 + 9 = 19$."], 53, "Amallarni bajaring", fig=one(53, 2)),
        num("$XX + XL = ?$ (arab raqamida)", "60",
            ["$20 + 40 = 60$ (bu LX)."], 53, "Hisoblashlarni bajaring", fig=one(53, 3)),
        num("$XC - XXX = ?$ (arab raqamida)", "60",
            ["$90 - 30 = 60$."], 53, "Hisoblashlarni bajaring", fig=one(53, 3)),
        ch("Taqqoslang: $VIII \\;\\square\\; X$", ["<", ">", "="],
           ["$VIII = 8$, $X = 10$; $8 < 10$."], 53, "arab va rim raqamlari"),
        num("Abu Ali ibn Sino XI asrda yashagan. XI — nechanchi asr?", "11",
            ["$X + I = 10 + 1 = 11$."], 54, "Asrlar rim raqamlari bilan belgilanadi"),
        ch("Uchinchi soatda ikkala mil ham XII ga qaragan. Soat necha?", ["12:00", "6:00", "11:00"],
           ["Ikkala mil XII da — soat 12."], 54, "Rasmda berilgan 3 ta soat qaysi vaqtlarni", fig=one(54, 1)),
    ])

finish()
