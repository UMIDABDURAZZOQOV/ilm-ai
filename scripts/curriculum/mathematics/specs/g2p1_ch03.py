"""Matematika 2-sinf, 1-qism: kitobdagi 19-29-mavzular, 20-29-darslar. PDF 43-62.

Skanerlangan PDF'da «Sonlarni qo‘shish (28 + 14)» bitta juft sahifa (PDF 55-56, sarlavhada «26.»);
mundarijada 25 va 26-mavzular alohida. Shu sabab 25-mavzu bu PDF'da yo‘q — PROGRESS'da qayd etilgan.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 1)
one = B.one

start("math-uz-g2-p1", 3, "Xonadan o‘tib qo‘shish va ayirish",
      "grade2/g2p1-ch03-xonadan-otib.json", first=20)

# 19-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni qo‘shish (25 + 6)",
    figures=B.figs(43, 44),
    cards=[
        card("Xonadan o‘tib qo‘shish", "$25 + 6$: 2 o‘nl. 5 birl. + 6 birl. = 2 o‘nl. 11 birl.\n\n"
             "11 birlik = 1 o‘nlik va 1 birlik, demak **3 o‘nl. 1 birl.** = $31$.",
             43, "2 o‘nl. 5 birl. + 6 birl. = 2 o‘nl. 11 birl. = 3 o‘nl. 1 birl.", figs=[one(43, 2), one(43, 3)]),
        card("Qo‘shiluvchilar o‘zgarsa", "$m = a + b$. Agar $a$ bittaga ortsa va $b$ bittaga kamaysa, yig‘indi o‘zgarmaydi:\n\n"
             "$23 + 7 = 24 + 6 = 25 + 5 = 30$.",
             44, "sonlari bir birlikka o'zgarganda", figs=[one(44, 1)]),
    ],
    examples=[
        ex("Beton",
           "Birinchi uyga 19 mashina, ikkinchisiga 4 mashina ko‘p beton sarflandi. Ikkala uyga jami nechta mashina?",
           ["Ikkinchi uy: $19 + 4 = 23$.", "Jami: $19 + 23 = 42$."],
           "42 mashina", 43, "Birinchi uyning qurilishi uchun 19 mashina beton"),
    ],
    qs=[
        num("$47 + 8 = ?$", "55",
            ["$47 + 3 = 50$.", "$50 + 5 = 55$."], 43, "Qolgan misollarni namuna bo'yicha yeching", fig=one(43, 3)),
        num("$26 + 5 = ?$", "31",
            ["$6 + 5 = 11$ — 1 o‘nlik 1 birlik.", "$20 + 11 = 31$."], 43, "Qolgan misollarni namuna bo'yicha yeching", fig=one(43, 3)),
        num("Ko‘k + qizil = 16, yashil − sariq = 12, ko‘k + yashil = 26, qizil + sariq = 16. Qizil to‘rtburchak nechaga teng?", "9",
            ["Qizil = $x$ bo‘lsa, ko‘k $16 - x$, yashil $26 - (16 - x) = 10 + x$, sariq $10 + x - 12 = x - 2$.",
             "$x + (x - 2) = 16$ → $x = 9$.", "Tekshirish: ko‘k 7, yashil 19, sariq 7: $19 - 7 = 12$."],
            43, "Xonadan o'tib qo'shish", fig=one(43, 1)),
        num("$80 - y = 56$. $y = ?$", "24",
            ["$y = 80 - 56 = 24$."], 43, "Tenglamalarni yeching"),
        num("$m - 58 = 8$. $m = ?$", "66",
            ["$m = 8 + 58 = 66$."], 43, "Tenglamalarni yeching"),
        ch("Jadvalda $a$ bittaga ortib, $b$ bittaga kamayadi ($23+7$, $24+6$, $25+5$, …). $m = a + b$ qanday o‘zgaradi?",
           ["O‘zgarmaydi, har doim 30", "Bittaga ortadi", "Bittaga kamayadi"],
           ["$23 + 7 = 30$, $24 + 6 = 30$, $25 + 5 = 30$, $26 + 4 = 30$, $27 + 3 = 30$."], 44,
           "sonlari bir birlikka o'zgarganda", fig=one(44, 1)),
        num("27 ta bir xonali xonadon, ikki xonali 8 ta ko‘p, uch xonali ikki xonalidan 12 ta ko‘p. Uch xonali xonadon nechta?", "47",
            ["Ikki xonali: $27 + 8 = 35$.", "Uch xonali: $35 + 12 = 47$."], 44, "Yangi qurilayotgan uylarda 27 ta bir xonali"),
        num("Mehmonxona 7 ga 7 katak. Uning bitta tomoni necha katak?", "7",
            ["«7 ga 7» — har tomoni 7 katakli kvadrat."], 44, "Mehmonxona 7 ga 7 katak", fig=one(44, 2)),
        num("$29 + 5 = ?$", "34",
            ["$29 + 1 = 30$.", "$30 + 4 = 34$."], 44, "Hisoblang. 6 + 18"),
        num("$64 + 8 = ?$", "72",
            ["$64 + 6 = 70$.", "$70 + 2 = 72$."], 44, "Hisoblang. 6 + 18"),
    ])

# 20-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni qo‘shish (25 + 6): yaxlit o‘nlikka to‘ldirish",
    figures=B.figs(45, 46),
    cards=[
        card("Avval yaxlit o‘nlikkacha", "Ikkinchi qo‘shiluvchini ikkiga ajratamiz: biri o‘nlikni to‘ldiradi.\n\n"
             "$25 + 6 = (25 + 5) + 1 = 30 + 1 = 31$.",
             45, "25 + 6 = (25 + 5) + 1 = 30 + 1 = 31", figs=[one(45, 2)]),
        card("Chizma bo‘yicha masala", "Chizmada avtobuslar 29 ta. Metro 5 ta ko‘p: $29 + 5 = 34$. "
             "Taksilar 6 ta kam: $29 - 6 = 23$.",
             45, "Chizma bo'yicha masala o'ylab toping", figs=[one(45, 3)]),
    ],
    examples=[
        ex("Jasurning yo‘llari",
           "Jasur sentabrda 7 marta metroda, 28 marta avtobusda yurdi. Jami necha marta transportda yurdi?",
           ["$28 + 7 = 28 + 2 + 5 = 30 + 5 = 35$."],
           "35 marta", 45, "Jasur sentabr oyida 7 marta metroda"),
    ],
    qs=[
        num("$38 + 5 = ?$", "43",
            ["$(38 + 2) + 3 = 40 + 3 = 43$."], 45, "Misollarni namuna bo'yicha yeching"),
        num("$56 + 9 = ?$", "65",
            ["$(56 + 4) + 5 = 60 + 5 = 65$."], 45, "Misollarni namuna bo'yicha yeching"),
        num("$83 + 8 = ?$", "91",
            ["$(83 + 7) + 1 = 90 + 1 = 91$."], 45, "Misollarni namuna bo'yicha yeching"),
        num("Chizma: avtobuslar 29, metro 5 ta ko‘p, taksilar 6 ta kam. Jami nechta?", "86",
            ["Metro: $29 + 5 = 34$.", "Taksi: $29 - 6 = 23$.", "Jami: $34 + 29 + 23 = 86$."],
            45, "Chizma bo'yicha masala o'ylab toping", fig=one(45, 3)),
        num("Avtobusda 27 yo‘lovchi bor edi. 3 tasi tushdi, 8 tasi chiqdi. Endi nechta?", "32",
            ["$27 - 3 = 24$.", "$24 + 8 = 32$."], 45, "Avtobusda 27 nafar yo'lovchi"),
        ch("Javoblarni harflarga almashtiring (K $30-2$, A $60-1$, S $9+45$, L $38+7$, I $48+5$, O $59+6$, G $45+7$, T $90-4$). Avtobusdagi sonlar: 45, 65, 52, 53, 54, 86, 53, 28, 59.",
           ["LOGISTIKA", "LOGIKA", "GLOSTIKA"],
           ["L 45, O 65, G 52, I 53, S 54, T 86, I 53, K 28, A 59."], 46,
           "Yo'nalishlarni rejalashtiradigan sohaning nomini toping", fig=one(46, 1)),
        num("Tomonlari 9 cm va 5 cm bo‘lgan to‘g‘ri to‘rtburchak perimetri?", "28",
            ["$9 + 5 + 9 + 5 = 28$."], 46, "Tomonlari 9 cm va 5 cm", unit="cm"),
        num("O‘tgan yili 29 ta elektromobil sotildi, bu yil 9 ta ko‘p. Ikki yilda jami nechta?", "67",
            ["Bu yil: $29 + 9 = 38$.", "Jami: $29 + 38 = 67$."], 46, "29 ta elektr batareyali avtomobil"),
        num("$8 + 73 = ?$", "81",
            ["O‘rin almashtiramiz: $73 + 8 = 73 + 7 + 1 = 81$."], 46, "Misollarni yeching va ularga teskari misollar tuzing"),
        num("Birinchi ko‘chada 34 ta kamera, ikkinchisida 7 ta ko‘p. Jami nechta?", "75",
            ["Ikkinchi: $34 + 7 = 41$.", "Jami: $34 + 41 = 75$."], 46, "Birinchi ko'chaga 34 ta kuzatuv kamerasi"),
    ])

# 21-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni qo‘shish (6 + 25)",
    figures=B.figs(47, 48),
    cards=[
        card("O‘rin almashtirish", "Qo‘shiluvchilarning o‘rni almashsa, yig‘indi o‘zgarmaydi.\n\n"
             "$7 + 25 = 25 + 7 = 32$. Kichik sonni kattasiga qo‘shish qulayroq.",
             47, "Qo‘shiluvchilarning o'rinlarini almashtiring", figs=[]),
        card("Jadvaldan masala", "Bor edi 90 ta. Uch kunda sotildi: $35 + 22 + 7 = 64$.\n\nQoldi: $90 - 64 = 26$.",
             47, "Jadval yordamida masala tuzing", figs=[one(47, 2)]),
    ],
    examples=[
        ex("Choynaklar",
           "Elektr choynak 3 minutda, gaz chovgum 5 minutda qaynaydi. 4 ta choynak suvni qaynatishda elektr choynak necha minut tejaydi?",
           ["Elektr: $3 + 3 + 3 + 3 = 12$ minut.", "Gaz: $5 + 5 + 5 + 5 = 20$ minut.", "Tejash: $20 - 12 = 8$ minut."],
           "8 minut", 48, "Elektr choynak 3 minutda", fig=one(48, 1)),
    ],
    qs=[
        num("$7 + 25 = ?$", "32",
            ["$25 + 7 = 25 + 5 + 2 = 32$."], 47, "Qo‘shiluvchilarning o'rinlarini almashtiring"),
        num("$6 + 36 = ?$", "42",
            ["$36 + 6 = 36 + 4 + 2 = 42$."], 47, "Qo‘shiluvchilarning o'rinlarini almashtiring"),
        ch("Qaysi so‘z ortiqcha: televizor, planshet, kitob, kompyuter?", ["Kitob", "Planshet", "Televizor"],
           ["Qolganlari — elektron qurilmalar."], 47, "Televizor, planshet, kitob, kompyuter"),
        ch("Qaysi so‘z ortiqcha: kamayuvchi, yig‘indi, ayirma, ayriluvchi?", ["Yig‘indi", "Ayirma", "Kamayuvchi"],
           ["Kamayuvchi, ayriluvchi, ayirma — ayirish atamalari; yig‘indi — qo‘shish natijasi."], 47,
           "Kamayuvchi, yig‘indi, ayirma, ayriluvchi"),
        num("Bor edi 90 ta. Sotildi: 35, 22 va 7 ta. Nechta qoldi?", "26",
            ["$35 + 22 + 7 = 64$.", "$90 - 64 = 26$."], 47, "Jadval yordamida masala tuzing", fig=one(47, 2)),
        num("$41 + 9 + 17 = ?$", "67",
            ["$41 + 9 = 50$.", "$50 + 17 = 67$."], 47, "16+ 14 + 10 60 -15 -3 41 +9+ 17"),
        num("Birinchi kesma 50 cm, ikkinchisi 23 cm qisqa, uchinchisi ikkinchisidan 2 dm qisqa. Uchinchi kesma necha cm?", "7",
            ["Ikkinchi: $50 - 23 = 27$ cm.", "2 dm = 20 cm.", "Uchinchi: $27 - 20 = 7$ cm."],
            48, "Birinchi kesmaning uzunligi 50 santimetr", unit="cm"),
        num("30 buxanka nondan 22 tasi yeyildi. Nechta qoldi?", "8",
            ["$30 - 22 = 8$."], 48, "Maktab oshxonasiga 30 buxanka", fig=one(48, 2)),
        num("22 buxanka yeyildi, 8 tasi qoldi. Yeyilgani qolganidan nechta ko‘p?", "14",
            ["$22 - 8 = 14$."], 48, "Maktab oshxonasiga 30 buxanka", fig=one(48, 2)),
        num("Yashikdan 4 kg, keyin 2 kg pomidor olindi, 15 kg qoldi. Yashikda necha kg bo‘lgan?", "21",
            ["Olingan: $4 + 2 = 6$.", "Bor edi: $15 + 6 = 21$."], 48, "Yashikda 15 kilogramm pomidor qoldi", unit="kg"),
    ])

# 22-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni ayirish (33 − 7)",
    figures=B.figs(49, 50),
    cards=[
        card("Xonadan o‘tib ayirish", "$33 - 7$: 3 birlikdan 7 ni ayirib bo‘lmaydi. Bir o‘nlikni maydalaymiz:\n\n"
             "3 o‘nl. 3 birl. = 2 o‘nl. 13 birl. $13 - 7 = 6$, demak **2 o‘nl. 6 birl.** = $26$.",
             49, "= 2 o‘nl. 13 birl. - 7 birl. = 2 o‘nl. 6 birl.", figs=[one(49, 2)]),
        card("Ustunli diagramma", "Har bir rang — bitta fan. Ustun balandligi — a’lochilar soni.\n\n"
             "I chorakda: ona tili 25, o‘qish 28, matematika 20, tabiiy fan 30.",
             50, "Diagramma asosida savollar", figs=[one(50, 1)]),
    ],
    examples=[
        ex("Elektron kundalik",
           "33 o‘quvchi topshiriq jo‘natdi. O‘qituvchi 7 tasini tekshirdi. Yana nechta qoldi?",
           ["$33 - 7 = (33 - 3) - 4 = 30 - 4 = 26$."],
           "26 ta", 49, "Elektron kundalikka 33 nafar"),
    ],
    qs=[
        num("$65 - 8 = ?$", "57",
            ["$15 - 8 = 7$; $50 + 7 = 57$."], 49, "Misollarni grafik ko'rinishda yeching"),
        num("$51 - 3 = ?$", "48",
            ["$11 - 3 = 8$; $40 + 8 = 48$."], 49, "Misollarni grafik ko'rinishda yeching"),
        num("Uch apelsin = 60, apelsin + ikki olma = 30, olma − ikki qulupnay = 3. Bitta qulupnay + apelsin + olma = ?", "26",
            ["Apelsin: 20 ($20 + 20 + 20 = 60$).", "Ikki olma: $30 - 20 = 10$, olma 5.", "Ikki qulupnay: $5 - 3 = 2$, bittasi 1.",
             "$1 + 20 + 5 = 26$."], 49, "Xonadan o'tib ayirish", fig=one(49, 1)),
        num("$42 - y = 7$. $y = ?$", "35",
            ["$y = 42 - 7 = 35$."], 49, "Tenglamalarni yeching"),
        num("$a - 6 = 34$. $a = ?$", "40",
            ["$a = 34 + 6 = 40$."], 49, "Tenglamalarni yeching"),
        ch("Taqqoslang: $63 - 7 \\;\\square\\; 48 + 8$", ["=", ">", "<"],
           ["$56 = 56$."], 49, "Taqqoslang. 63 - 7"),
        num("I chorakda tabiiy fandan a’lochilar matematikadan nechta ko‘p?", "10",
            ["Tabiiy fan 30, matematika 20.", "$30 - 20 = 10$."], 50, "Diagramma asosida savollar", fig=one(50, 1)),
        num("I chorakda musiqadan a’lochilar ona tilidan (25) 6 nafar ko‘p. Musiqadan nechta?", "31",
            ["$25 + 6 = 31$."], 50, "musiqa fanidan a’lochilar ona tili faniga", fig=one(50, 1)),
        num("Musiqadan 31 a’lochi, bu ingliz tilidan 9 nafar kam. Ingliz tilidan nechta?", "40",
            ["$31 + 9 = 40$."], 50, "ingliz tili fanidan 9 nafar kam"),
        num("Sinfda 31 o‘quvchi: 7 tasi «a’lo», 2 tasi «qoniqarli», qolgani «yaxshi». «Yaxshi» olganlar nechta?", "22",
            ["$7 + 2 = 9$.", "$31 - 9 = 22$."], 50, "Nazorat ishidan 7 nafar"),
    ])

# 23-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni ayirish (43 − 7)",
    figures=B.figs(51, 52),
    cards=[
        card("Bo‘lib ayiramiz", "Ayriluvchini ikkiga ajratamiz: avval yaxlit o‘nlikkacha ayiramiz.\n\n"
             "$43 - 7 = (43 - 3) - 4 = 40 - 4 = 36$.",
             51, "43 - 7 = (43 - 3) - 4 = 40 - 4 = 36", figs=[one(51, 2)]),
        card("Ayirish jadvali", "Kamayuvchi − ayriluvchi = ayirma.\n\n"
             "Noma’lum ayriluvchi: kamayuvchidan ayirmani ayiramiz. Noma’lum kamayuvchi: ayirma + ayriluvchi.",
             52, "Jadvaldan foydalanib misollarni yeching", figs=[one(52, 2)]),
    ],
    examples=[
        ex("Qo‘g‘irchoqlar",
           "Do‘konda 45 ta qo‘g‘irchoq, 8 tasi gapiradi, qolgani oddiy. Oddiy qo‘g‘irchoq nechta?",
           ["$45 - 8 = (45 - 5) - 3 = 40 - 3 = 37$."],
           "37 ta", 51, "Do'konda 45 ta turli qo‘g‘irchoq"),
    ],
    qs=[
        num("$77 - 8 = ?$", "69",
            ["$(77 - 7) - 1 = 70 - 1 = 69$."], 51, "Misollarni namuna bo'yicha yeching"),
        num("$93 - 8 = ?$", "85",
            ["$(93 - 3) - 5 = 90 - 5 = 85$."], 51, "Misollarni namuna bo'yicha yeching"),
        num("Ikki qo‘g‘irchoq = 14, uch kamon = 6. Qo‘g‘irchoq − kamon − kamon = ?", "3",
            ["Qo‘g‘irchoq: 7, kamon: 2.", "$7 - 2 - 2 = 3$."], 51, "Xonadan o'tib ayirish", fig=one(51, 1)),
        num("Gapiradigan qo‘g‘irchoqlar (8) oddiylaridan (37) nechta kam?", "29",
            ["$37 - 8 = 29$."], 51, "Gapira oladigan qo‘g‘irchoqlar oddiy"),
        num("12 quti samolyot, 18 quti vertolyot, 14 quti tank yasaldi. 7 qutisi jo‘natildi. Nechta quti qoldi?", "37",
            ["$12 + 18 + 14 = 44$.", "$44 - 7 = 37$."], 51, "12 quti samolyot, 18 quti vertolyot"),
        num("Jadvalda kamayuvchi 52, ayirma 4. Ayriluvchi nechaga teng?", "48",
            ["$52 - 4 = 48$."], 52, "Jadvaldan foydalanib misollarni yeching", fig=one(52, 2)),
        num("Jadvalda ayriluvchi 45, ayirma 6. Kamayuvchi nechaga teng?", "51",
            ["$6 + 45 = 51$."], 52, "Jadvaldan foydalanib misollarni yeching", fig=one(52, 2)),
        num("$(52 - 6) + 8 = ?$", "54",
            ["$52 - 6 = 46$.", "$46 + 8 = 54$."], 52, "Berilgan ifodalarga mos masalalar tuzing"),
        num("$64 - 7 = ?$", "57",
            ["$(64 - 4) - 3 = 57$."], 52, "Hisoblang. 23 + 27 12 + 9"),
        num("Jami 47 o‘yinchoq: elektron 9, intellektual 25. Sport o‘yinchoqlari nechta?", "13",
            ["$9 + 25 = 34$.", "$47 - 34 = 13$."], 52, "Jadval bo‘yicha masalani yeching", fig=one(52, 3)),
    ])

# 24-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni ayirish (43 − 7): o‘yinlar",
    figures=B.figs(53, 54),
    cards=[
        card("Chizma bo‘yicha taqqoslash", "Umid uch o‘yinda $16 + 4 + 8 = 28$ ta, Karim $14 + 9 + 7 = 30$ ta gol urdi.\n\n"
             "Kim ko‘p urganini bilish uchun ayiramiz: $30 - 28 = 2$.",
             53, "Ushbu chizma yordamida qanday masalalar", figs=[one(53, 4)]),
        card("Ketma-ket amallar", "Qo‘shish va ayirish aralash bo‘lsa, chapdan o‘ngga bajaramiz:\n\n"
             "$45 - 9 + 4 = 36 + 4 = 40$.",
             54, "Hisoblang. 45-9 + 4 56-8 + 2", figs=[]),
    ],
    examples=[
        ex("Stol o‘yini",
           "Said 25 ball, Nigora 7 ball kam, Avaz Saiddan 6 ball ko‘p to‘pladi. Kim g‘olib va jami necha ball?",
           ["Nigora: $25 - 7 = 18$.", "Avaz: $25 + 6 = 31$ — g‘olib.", "Jami: $25 + 18 + 31 = 74$."],
           "Avaz; 74 ball", 53, "Nigora, Said va Avaz stol", fig=one(53, 2)),
    ],
    qs=[
        num("Uch cho‘chqa-xazina = 30, uch tanga = 24. Bitta tanga nechaga teng?", "8",
            ["$8 + 8 + 8 = 24$."], 53, "Xonadan o'tib ayirish", fig=one(53, 1)),
        ch("Taqqoslang: $41 - 5 \\;\\square\\; 25 + 10$", [">", "<", "="],
           ["$36 > 35$."], 53, "Taqqoslang. 41 - 5"),
        ch("Taqqoslang: $43 - 6 \\;\\square\\; 18 + 20$", ["<", ">", "="],
           ["$37 < 38$."], 53, "Taqqoslang. 41 - 5"),
        num("65 ta Rubik kubigidan ertalab 3 ta, kunduzi yana shuncha sotildi. Nechta qoldi?", "59",
            ["$65 - 3 = 62$.", "$62 - 3 = 59$."], 53, "Do‘konda 65 ta Rubik kubigi", fig=one(53, 3)),
        num("Karim (14, 9, 7) Umiddan (16, 4, 8) nechta ko‘p gol urdi?", "2",
            ["Umid: 28, Karim: 30.", "$30 - 28 = 2$."], 53, "Ushbu chizma yordamida qanday masalalar", fig=one(53, 4)),
        ch("Javoblarni o‘sish tartibida qo‘ying va stol o‘yinini toping (O $41-1$, Y $50-6$, P $42-3$, I $48-5$, O $46-21$, L $50-9$, M $23-6$, A $51-6$, O $24-5$, N $31-8$).",
           ["MONOPOLIYA", "MONOPOLIA", "POLIMONOYA"],
           ["M 17, O 19, N 23, O 25, P 39, O 40, L 41, I 43, Y 44, A 45."], 54,
           "24. Sonlarni ayirish (43 - 7)", fig=one(54, 2)),
        num("Jadvalda qo‘shiluvchi 3, yig‘indi 62. Ikkinchi qo‘shiluvchi?", "59",
            ["$62 - 3 = 59$."], 54, "Jadvalni to'ldiring", fig=one(54, 3)),
        num("$72 - 6 + 4 = ?$", "70",
            ["$72 - 6 = 66$.", "$66 + 4 = 70$."], 54, "Hisoblang. 45-9 + 4 56-8 + 2 72-6 + 4"),
        num("Bor edi 12 va 18 ta o‘yinchoq, 15 tasi sotildi. Nechta qoldi?", "15",
            ["$12 + 18 = 30$.", "$30 - 15 = 15$."], 54, "Masalalar tuzing va ularni yeching", fig=one(54, 4)),
        num("Bor edi 55 ta o‘yinchoq, 4 va 5 tasi sotildi. Nechta qoldi?", "46",
            ["$4 + 5 = 9$.", "$55 - 9 = 46$."], 54, "Masalalar tuzing va ularni yeching", fig=one(54, 4)),
    ])

# 26-mavzu (PDF'da sarlavha «26.») ------------------------------------------------
lesson(
    "Sonlarni qo‘shish (28 + 14)",
    figures=B.figs(55, 56),
    cards=[
        card("O‘nliklar va birliklar alohida", "$34 + 58 = (30 + 50) + (4 + 8) = 80 + 12 = 92$.\n\n"
             "Birliklar yig‘indisi 10 dan oshsa, o‘nlik keyingi xonaga o‘tadi.",
             55, "34 + 58 = (30 + 50) + (4 + 8) = 80 + 12 = 92", figs=[one(55, 2)]),
        card("Qonuniyatni topamiz", "Zanjirda: 12, 15, 19, 24, 30, 37 — har safar qo‘shiladigan son bittaga ortadi: $+3, +4, +5, +6, +7$.\n\n"
             "Keyingilari: $37 + 8 = 45$, $45 + 9 = 54$.",
             56, "Qonuniyatni toping va zanjirning chap", figs=[one(56, 2)]),
    ],
    examples=[
        ex("Gadjetlar",
           "Sinfda 15 ta «kompyuter», 16 ta «planshet» va 5 ta «mikrofon» bor. Jami necha o‘quvchi?",
           ["$15 + 16 = 31$.", "$31 + 5 = 36$."],
           "36 nafar", 55, "15 ta “kompyuter”"),
    ],
    qs=[
        num("$37 + 24 = ?$", "61",
            ["$(30 + 20) + (7 + 4) = 50 + 11 = 61$."], 55, "Misollarni namuna bo‘yicha yeching"),
        num("$67 + 25 = ?$", "92",
            ["$(60 + 20) + (7 + 5) = 80 + 12 = 92$."], 55, "Misollarni namuna bo‘yicha yeching"),
        num("50 ta quloqchindan 35 tasi ko‘k, qolgani qizil. Qizil nechta?", "15",
            ["$35 + x = 50$.", "$x = 50 - 35 = 15$."], 55, "Qutida 50 ta elektr quloqchin"),
        num("Zanjir: $19 + 19$, $28 + 28$, $37 + 37$, … Keyingi yig‘indi nechaga teng?", "92",
            ["$38, 56, 74$ — har safar 18 ga ortadi.", "Keyingisi: $46 + 46 = 92$."], 55, "Qonuniyatni toping va zanjirni davom ettiring"),
        num("Chizmada: 15, 12 va 28. Jami nechta?", "55",
            ["$15 + 12 = 27$.", "$27 + 28 = 55$."], 56, "Chizma yordamida masala o'ylab toping", fig=one(56, 1)),
        num("Zanjir 12, 15, 19, 24, 30, 37 dan keyin qaysi son keladi?", "45",
            ["Farqlar: 3, 4, 5, 6, 7 — keyingisi 8.", "$37 + 8 = 45$."], 56, "Qonuniyatni toping va zanjirning chap", fig=one(56, 2)),
        num("Uchburchak perimetri 12 dm, ikki tomoni 4 dm va 3 dm. Uchinchi tomoni necha dm?", "5",
            ["$4 + 3 = 7$.", "$12 - 7 = 5$."], 56, "Agar uchburchakning perimetri", fig=one(56, 3), unit="dm"),
        num("25 va 18 ta telefondan 12 tasi sotildi. Nechta qoldi?", "31",
            ["$25 + 18 = 43$.", "$43 - 12 = 31$."], 56, "birinchi tokchada 25 ta telefon"),
        num("Jadval: $58 + 27 = ?$", "85",
            ["$(50 + 20) + (8 + 7) = 70 + 15 = 85$."], 56, "Jadval bo‘yicha misollar tuzing", fig=one(56, 4)),
        num("Jadval: $18 + 47 = ?$", "65",
            ["$(10 + 40) + (8 + 7) = 50 + 15 = 65$."], 56, "Jadval bo‘yicha misollar tuzing", fig=one(56, 4)),
    ])

# 27-mavzu -------------------------------------------------------------
lesson(
    "Ustun ko‘rinishida qo‘shish va ayirish",
    figures=B.figs(57, 58),
    cards=[
        card("Ustun algoritmi", "1. Birliklarni birliklar tagiga, o‘nliklarni o‘nliklar tagiga yozing.\n\n"
             "2. Birliklar qo‘shiladi (ayriladi), natija birliklar tagiga yoziladi.\n\n"
             "3. O‘nliklar qo‘shiladi (ayriladi), natija o‘nliklar tagiga yoziladi.\n\n4. Javobni o‘qing.",
             57, "Ikki xonali sonlarni qo'shish va ayirish algoritmi", figs=[one(57, 4)]),
        card("Ikki xil yozuv", "$46 + 22 = 68$ ni qatorga ham, ustunga ham yozish mumkin. Ustunda $6 + 2 = 8$, $4 + 2 = 6$ — 68.",
             57, "Misollarni yozishning ikkita usulini", figs=[one(57, 3)]),
    ],
    examples=[
        ex("Robotlar",
           "Zavodda 46 ta ulovchi va 22 ta yig‘uvchi robot bor. Jami nechta? Ulovchilar nechta ko‘p?",
           ["Ustunda: $46 + 22 = 68$.", "Ustunda: $46 - 22 = 24$."],
           "68 ta; 24 ta ko‘p", 57, "Avtomobil zavodida 46 ta robot", fig=one(57, 2)),
    ],
    qs=[
        num("Ustunda: $12 + 46 = ?$", "58",
            ["Birliklar: $2 + 6 = 8$.", "O‘nliklar: $1 + 4 = 5$."], 58, "Misollarni ustun ko'rinishida yeching"),
        num("Ustunda: $49 - 23 = ?$", "26",
            ["Birliklar: $9 - 3 = 6$.", "O‘nliklar: $4 - 2 = 2$."], 58, "Misollarni ustun ko'rinishida yeching"),
        num("Ustunda: $97 - 6 = ?$", "91",
            ["Birliklar: $7 - 6 = 1$.", "O‘nliklar: 9 o‘zgarmaydi."], 58, "Misollarni ustun ko'rinishida yeching"),
        num("O‘tgan yili 31 ta amaliyot, bu yil 12 ta ko‘p. Ikki yilda jami nechta?", "74",
            ["Bu yil: $31 + 12 = 43$.", "Jami: $31 + 43 = 74$."], 58, "robotlar yordamida 31 ta tibbiy amaliyot"),
        num("Bo‘yi 2 dm 3 cm, eni 2 dm 1 cm. Perimetri necha santimetr?", "88",
            ["23 cm va 21 cm.", "$23 + 21 + 23 + 21 = 88$."], 58, "Ularning perimetrlarini taqqoslang", fig=one(58, 1), unit="cm"),
        num("Bo‘yi 3 dm 8 cm, eni 1 dm 1 cm. Perimetri necha santimetr?", "98",
            ["38 cm va 11 cm.", "$38 + 11 + 38 + 11 = 98$."], 58, "Ularning perimetrlarini taqqoslang", fig=one(58, 1), unit="cm"),
        num("Ustunda: $98 - 13 = ?$", "85",
            ["$8 - 3 = 5$, $9 - 1 = 8$."], 58, "Ustun ko‘rinishida hisoblang"),
        num("Ustunda: $96 - 64 = ?$", "32",
            ["$6 - 4 = 2$, $9 - 6 = 3$."], 58, "Ustun ko‘rinishida hisoblang"),
        num("Robot 23, 24 va 21 ta xonani tozaladi. Jami nechta?", "68",
            ["$23 + 24 = 47$.", "$47 + 21 = 68$."], 58, "Robot birinchi qavatda 23 ta xonani", fig=one(58, 2)),
    ])

# 28-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni ayirish (43 − 16)",
    figures=B.figs(59, 60),
    cards=[
        card("O‘nlikni maydalab ayiramiz", "$43 - 16$: 4 o‘nl. 3 birl. = 3 o‘nl. 13 birl.\n\n"
             "3 o‘nl. 13 birl. − 1 o‘nl. 6 birl. = **2 o‘nl. 7 birl.** = $27$.",
             59, "= 3 o‘nl. 13 birl. - 1 o‘nl. 6 birl. = 2 o‘nl. 7 birl.", figs=[one(59, 2)]),
        card("Doiraviy misollar", "Har misolning javobi keyingi misolning boshi bo‘ladi va zanjir boshiga qaytadi:\n\n"
             "$33 + 59 = 92$ → $92 - 67 = 25$ → $25 + 37 = 62$ → $62 - 35 = 27$ → $27 + 64 = 91$ → $91 - 58 = 33$.",
             60, "Doiraviy misollardagi tartibni tiklang", figs=[one(60, 3)]),
    ],
    examples=[
        ex("Rassom",
           "Birinchi kun 20 ta rangli va 17 ta oq-qora, ikkinchi kun 18 ta surat chizildi. Ikkinchi kun nechta kam?",
           ["Birinchi kun: $20 + 17 = 37$.", "$37 - 18 = 19$."],
           "19 ta kam", 59, "Birinchi kun rassom kitob uchun"),
    ],
    qs=[
        num("$31 - 16 = ?$", "15",
            ["$31 - 10 = 21$.", "$21 - 6 = 15$."], 59, "Misollarni grafik usulda yeching"),
        num("$44 - 25 = ?$", "19",
            ["$44 - 20 = 24$.", "$24 - 5 = 19$."], 59, "Misollarni grafik usulda yeching"),
        num("14 katta va 9 kichik zal ta’mirlanishi kerak; 8 katta va 7 kichik ta’mirlandi. Yana nechta?", "8",
            ["Hammasi: $14 + 9 = 23$.", "Ta’mirlandi: $8 + 7 = 15$.", "$23 - 15 = 8$."], 59, "san’at muzeyining 14 ta katta"),
        num("Jadvalda kamayuvchi noma’lum, ayriluvchi 48, ayirma 46. Kamayuvchi?", "94",
            ["$46 + 48 = 94$."], 60, "Jadvalda berilgan ma’lumotlardan", fig=one(60, 1)),
        num("Jadvalda kamayuvchi 36, ayirma 28. Ayriluvchi?", "8",
            ["$36 - 28 = 8$."], 60, "Jadvalda berilgan ma’lumotlardan", fig=one(60, 1)),
        num("Chizma: arxitektura 45, rassomchilik 28. Arxitektura nechta ko‘p?", "17",
            ["$45 - 28 = 17$."], 60, "Chizma bo'yicha masala tuzing", fig=one(60, 2)),
        num("Doiraviy misollar: $92 - 67 = ?$", "25",
            ["$92 - 60 = 32$.", "$32 - 7 = 25$."], 60, "Doiraviy misollardagi tartibni tiklang", fig=one(60, 3)),
        num("16 va 27 ta kameradan 15 tasi har kuni ishlaydi. Nechtasi faqat konsertda yoqiladi?", "28",
            ["$16 + 27 = 43$.", "$43 - 15 = 28$."], 60, "Konsert zalining birinchi qavatiga 16 ta"),
        num("$91 - 17 = ?$", "74",
            ["$91 - 10 = 81$.", "$81 - 7 = 74$."], 60, "Misollarni yeching"),
        num("$53 - 48 = ?$", "5",
            ["$53 - 40 = 13$.", "$13 - 8 = 5$."], 60, "Misollarni yeching"),
    ])

# 29-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni ayirish (43 − 16): qandolatchilik",
    figures=B.figs(61, 62),
    cards=[
        card("Bosqichma-bosqich ayirish", "$33 - 18 = (33 - 10) - 8 = 23 - 8$.\n\n"
             "$23 - 8 = (23 - 3) - 5 = 20 - 5 = 15$.",
             61, "Misollarni namuna bo'yicha yeching", figs=[one(61, 3)]),
        card("Ustunda xonalar tekis bo‘lsin", "Ustunda birliklar birliklar tagiga yozilmasa, javob xato chiqadi.\n\n"
             "$43 + 2$: 2 — birlik, uni 3 ning tagiga yozamiz: $43 + 2 = 45$ (63 emas).",
             61, "Misollardagi xatolarni toping", figs=[one(61, 2)]),
    ],
    examples=[
        ex("Krem",
           "Mikserga 12 kg qorishma, 6 kg shakar, 2 kg tuxum kukuni va 7 kg sariyog‘ solindi. 18 kg tortga ishlatildi. Pirojniyga necha kg qoldi?",
           ["Jami krem: $12 + 6 + 2 + 7 = 27$ kg.", "Qoldi: $27 - 18 = 9$ kg."],
           "9 kg", 61, "Krem uchun mikserga 12 kg"),
    ],
    qs=[
        num("$56 - 28 = ?$", "28",
            ["$(56 - 20) - 8 = 36 - 8 = 28$."], 61, "Misollarni namuna bo'yicha yeching"),
        num("$71 - 25 = ?$", "46",
            ["$(71 - 20) - 5 = 51 - 5 = 46$."], 61, "Misollarni namuna bo'yicha yeching"),
        num("$82 - 44 = ?$", "38",
            ["$(82 - 40) - 4 = 42 - 4 = 38$."], 61, "Misollarni namuna bo'yicha yeching"),
        num("Ustunda to‘g‘ri yeching: $43 + 2 = ?$", "45",
            ["2 ni birliklar tagiga yozamiz: $3 + 2 = 5$.", "O‘nliklar 4 o‘zgarmaydi: 45."], 61, "Misollardagi xatolarni toping", fig=one(61, 2)),
        num("Tortning bo‘yi 20 cm, eni 2 cm qisqa. Patnis perimetri eng kamida necha santimetr?", "76",
            ["Eni: $20 - 2 = 18$.", "$20 + 18 + 20 + 18 = 76$."], 61, "bo'yi 20 santimetr", fig=one(61, 4), unit="cm"),
        num("Bor edi 42 l, ishlatildi $(15 + 12)$ l. Necha litr qoldi?", "15",
            ["$15 + 12 = 27$.", "$42 - 27 = 15$."], 62, "Jadval asosida masala tuzing", fig=one(62, 1), unit="l"),
        num("$26 - x = 18$. $x = ?$", "8",
            ["$x = 26 - 18 = 8$."], 62, "Tenglamalarni yeching"),
        num("9 mikser, 12 blender, 12 qahvamaydalagichdan 18 tasi ta’mirga berildi. Nechta qoldi?", "15",
            ["$9 + 12 + 12 = 33$.", "$33 - 18 = 15$."], 62, "Qandolatchilik sexida 9 ta", fig=one(62, 2)),
        num("90 koptokchadan 45 tasi birinchi, 28 tasi ikkinchi qavatga. Uchinchi qavatga nechta?", "17",
            ["$45 + 28 = 73$.", "$90 - 73 = 17$."], 62, "Tug'ilgan kun tortini bezash uchun 90 ta"),
        num("$61 - 19 = ?$", "42",
            ["$61 - 20 = 41$.", "$41 + 1 = 42$."], 62, "Hisoblang. 52-18 61 -19"),
    ])

finish()
