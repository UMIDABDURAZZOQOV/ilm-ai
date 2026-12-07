"""Matematika 2-sinf, 1-qism: kitobdagi 9-18-mavzular va yakuniy dars, 9-19-darslar. PDF 21-42 (bosma 20-41)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 1)
one = B.one

start("math-uz-g2-p1", 2, "100 gacha qo‘shish va ayirish",
      "grade2/g2p1-ch02-qoshish-ayirish.json", first=9)

# 9-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni qo‘shish va ayirish: xona birliklari",
    figures=B.figs(21, 22),
    cards=[
        card("Xona birliklari bo‘yicha amal", "Ikki xonali sonlarni qo‘shishda **o‘nliklar o‘nliklarga, birliklar birliklarga** qo‘shiladi.\n\n"
             "$24 + 14$: o‘nliklar $2 + 1 = 3$, birliklar $4 + 4 = 8$, demak $38$.\n\n"
             "Ayirishda ham shunday: $76 - 15$ — o‘nliklar $7 - 1 = 6$, birliklar $6 - 5 = 1$, demak $61$.",
             21, "Xona birliklari asosida amallar bajarish", figs=[one(21, 1), one(21, 2)]),
        card("Tengsizlikni tekshiramiz", "Tengsizlikning ikkala tomonini alohida hisoblaymiz, keyin taqqoslaymiz.\n\n"
             "$26 + 23 > 13 + 34$: chapda $49$, o‘ngda $47$; $49 > 47$ — to‘g‘ri.",
             22, "To‘g‘ri tengsizliklardan foydalanib", figs=[one(22, 1)]),
    ],
    examples=[
        ex("Tuya juni",
           "Xo‘jalikda 25 kg jigarrang, 11 kg oq va 21 kg och jigarrang tuya juni yig‘ildi. Jigarrang jun oq jundan qancha ko‘p?",
           ["Ko‘p ekanini ayirish bilan topamiz: $25 - 11 = 14$."],
           "14 kg", 21, "Xo'jalikda 25 kilogramm jigarrang tuya juni"),
    ],
    qs=[
        num("$24 + 14 = ?$", "38",
            ["O‘nliklar: $2 + 1 = 3$.", "Birliklar: $4 + 4 = 8$.", "Javob: $38$."],
            21, "Quyidagi ifodalar uchun grafik modellar yarating", fig=one(21, 2)),
        num("$99 - 25 = ?$", "74",
            ["O‘nliklar: $9 - 2 = 7$.", "Birliklar: $9 - 5 = 4$."], 21, "Quyidagi ifodalar uchun grafik modellar yarating"),
        ch("Karvon: har misol javobi keyingi misolning boshi. B $12+11$, I $23-3$, Y $20-8$, O $12+10$, B $22+4$, O $26-15$, N $11-6$. Qanday so‘z chiqadi?",
           ["BIYOBON", "BOYIBON", "BIYONOB"],
           ["$12 + 11 = 23$ → $23 - 3 = 20$ → $20 - 8 = 12$ → $12 + 10 = 22$.", "$22 + 4 = 26$ → $26 - 15 = 11$ → $11 - 6 = 5$.",
            "Harflar ketma-ket: B-I-Y-O-B-O-N."],
           21, "Karvon boshida jigarrang tuya ketyapti", fig=one(21, 3)),
        num("Oq jun 11 kg, och jigarrang jun 21 kg. Oq jun och jigarrang jundan necha kilogramm kam?", "10",
            ["$21 - 11 = 10$."], 21, "Oq rangli jun och jigarrang jundan qancha kam", unit="kg"),
        num("25 kg, 11 kg va 21 kg jun yig‘ildi. Hammasi bo‘lib necha kilogramm?", "57",
            ["$25 + 11 = 36$.", "$36 + 21 = 57$."], 21, "Hammasi bo'lib qancha jun yig'ib olingan", unit="kg"),
        ch("Qaysi tengsizlik to‘g‘ri?", ["$26 + 23 > 13 + 34$", "$43 - 22 > 56 - 13$", "$69 - 15 > 75 - 14$"],
           ["$49 > 47$ — to‘g‘ri.", "$21 > 43$ va $54 > 61$ — noto‘g‘ri."], 22, "To‘g‘ri tengsizliklardan foydalanib", fig=one(22, 1)),
        ch("Faqat to‘g‘ri tengsizliklarning harflarini olsak, qaysi so‘z hosil bo‘ladi?", ["KARVON", "KARMON", "BARVON"],
           ["To‘g‘ri tengsizliklar oltita: $26+23>13+34$, $55-15<14+31$, $82-12>71-10$, $41-10<15+32$, $97-14>10+63$, $23+32>56-22$.",
            "Ularning harflari: K-A-R-V-O-N."], 22, "To‘g‘ri tengsizliklardan foydalanib", fig=one(22, 1)),
        num("Chizmada asalarilar 33 ta, sariq arilar ulardan 12 ta ko‘p. Sariq arilar nechta?", "45",
            ["$33 + 12 = 45$."], 22, "Chizmalardan foydalanib, masalalar tuzing", fig=one(22, 2)),
        ch("Ikki o‘rkachli tuya yana qanday ataladi? (Kod: A 46, B 47, Q 40, T 50, R 31, I 41, N 43)",
           ["BAQTRIAN", "BAQRIAN", "TARBIAN"],
           ["Misollar javoblarini harflarga almashtiramiz: 47 B, 46 A, 40 Q, 50 T, 31 R, 41 I, 46 A, 43 N."],
           22, "Ikki o‘rkachli tuya yana qanday atalishini toping", fig=one(22, 3)),
        num("Birinchi to‘dadagi tuyalardan 45 l, ikkinchisidan 12 l kam sut sog‘ildi. Jami necha litr?", "78",
            ["Ikkinchi to‘da: $45 - 12 = 33$.", "Jami: $45 + 33 = 78$."], 22, "Jami necha litr sut sog'ib olingan", unit="l"),
    ])

# 10-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni qo‘shish va ayirish: tenglamalar va xaritalar",
    figures=B.figs(23, 24),
    cards=[
        card("Uch qo‘shiluvchili tenglama", "Avval ma’lum qo‘shiluvchilarni qo‘shamiz, keyin noma’lumni topamiz.\n\n"
             "$x + 10 + 12 = 35$ → $x + 22 = 35$ → $x = 35 - 22 = 13$.",
             23, "Tenglamani yeching", figs=[one(23, 1)]),
        card("Sonlar nuri bilan o‘lchaymiz", "2 dm = 20 cm. 7 ta belgi, har biri 2 cm: $2+2+2+2+2+2+2 = 14$ cm.\n\n"
             "Belgilar orasida 6 ta oraliq, har biri 1 cm: $6$ cm. Jami $14 + 6 = 20$ cm — xuddi 2 dm.",
             24, "Sonlar nuridan foydalanib, savolga javob bering", figs=[one(24, 2)]),
    ],
    examples=[
        ex("Xarita perimetri",
           "Xarita to‘g‘ri to‘rtburchak qog‘ozga chizilgan. Bo‘yi 14 dm, eni undan 4 dm qisqa. Perimetrini toping.",
           ["Eni: $14 - 4 = 10$ dm.", "Perimetr: $14 + 10 + 14 + 10 = 48$ dm."],
           "48 dm", 24, "Uning bo‘yi 14 dm, eni undan 4 dm qisqa"),
    ],
    qs=[
        num("O‘zbekiston xaritasi 41 dona, bu Dunyo xaritasidan 11 ta ko‘p. Dunyo xaritasi nechta?", "30",
            ["$41 - 11 = 30$."], 23, "bu Dunyo xaritasidan 11 ta ko‘p"),
        ch("$41 - (41 - 11)$ ifoda nimani ko‘rsatadi?", ["O‘zbekiston xaritasi Dunyo xaritasidan nechta ko‘pligini", "Jami xaritalar sonini", "Dunyo xaritalari sonini"],
           ["$41 - 30 = 11$ — bu farq."], 23, "Quyidagi ifoda nimani ko‘rsatadi"),
        num("$x + 10 + 12 = 35$. $x = ?$", "13",
            ["$10 + 12 = 22$.", "$x = 35 - 22 = 13$."], 23, "Tenglamani yeching. x+ 10 + 12 = 35"),
        num("$12 + 35 + n = 98$. $n = ?$", "51",
            ["$12 + 35 = 47$.", "$n = 98 - 47 = 51$."], 23, "10 + 23 + p = 57 12 + 35 + n = 98"),
        ch("Azizda $s$ ta xarita, Anvarda undan $d$ ta kam. Anvarda nechta?", ["$s - d$", "$s + d$", "$d - s$"],
           ["«Kam» — ayirish: $s - d$."], 23, "Anvarda esa undan d ta kam xarita"),
        ch("Muzeyda O‘zbekistonning $t$ ta, dunyoning $p$ ta xaritasi bor. Dunyo xaritasi nechta ko‘p?", ["$p - t$", "$p + t$", "$t - p$"],
           ["Kattasidan kichigini ayiramiz: $p - t$."], 23, "Dunyo xaritasi nechta ko‘p"),
        num("AB kesma 10 cm. Uning uzunligi necha detsimetr?", "1",
            ["$10\\text{ cm} = 1\\text{ dm}$."], 23, "Uzunligi 10 cm bo'lgan AB kesma chizing", unit="dm"),
        ch("2 dm ga 7 ta belgi (har biri 2 cm, orasi 1 cm) sig‘adimi?", ["Ha, roppa-rosa sig‘adi", "Yo‘q, sig‘maydi", "Ha, 5 cm ortib qoladi"],
           ["Belgilar: $14$ cm, oraliqlar: $6$ cm.", "$14 + 6 = 20$ cm = 2 dm."], 24, "joylashtirish mumkinmi", fig=one(24, 2)),
        num("Sxemada butun 58, bir qismi 23. Ikkinchi qism nechaga teng?", "35",
            ["$58 - 23 = 35$."], 24, "teskari bo'igan uchta masala", fig=one(24, 1)),
        ch("Kodni yeching (A 92, B 55, H 15, I 37, K 28, L 19, M 34, N 45, O 95, Q 76, T 84, D 26). Qaysi maqol chiqadi?",
           ["Bilim bilan hikmat oltindan qimmat", "Bilim oltindan qimmat", "Hikmat bilimdan qimmat"],
           ["Har bir misol javobini harfga almashtiramiz.", "So‘zlar: BILIM, BILAN, HIKMAT, OLTINDAN, QIMMAT."],
           24, "Topib o‘qing. A 41 + 51", fig=one(24, 3)),
    ])

# 11-mavzu -------------------------------------------------------------
lesson(
    "Yaxlit songacha qo‘shish (31 + 9)",
    figures=B.figs(25, 26),
    cards=[
        card("Birliklar o‘nlikni to‘ldiradi", "$31 + 9$: 3 o‘nlik 1 birlik + 9 birlik = 3 o‘nlik 10 birlik = **4 o‘nlik**.\n\n"
             "10 birlik — bu 1 o‘nlik. Shuning uchun $31 + 9 = 40$ — yaxlit son.",
             25, "3 o‘nl. 1 birl. + 9 birl. = 3 o‘nl. 10 birl. = 4 o‘nl.", figs=[one(25, 2)]),
        card("Sxema bo‘yicha masala", "Sxemada qismlar va butun ko‘rsatiladi. Butun noma’lum bo‘lsa — qismlarni qo‘shamiz; "
             "qism noma’lum bo‘lsa — butundan ma’lum qismlarni ayiramiz.",
             25, "Laylaklar haqidagi masala asosida ifodalar tuzing", figs=[one(25, 3)]),
    ],
    examples=[
        ex("Laylaklar",
           "Anvar 7 ta laylak, Said Anvardan 2 ta ko‘p chizdi. Umar Anvar va Said birgalikda chizganidan 4 ta ko‘p chizdi. Umar nechta chizdi?",
           ["Said: $7 + 2 = 9$.", "Anvar va Said: $7 + 9 = 16$.", "Umar: $16 + 4 = 20$."],
           "20 ta", 25, "Umar qancha laylak chizdi"),
    ],
    qs=[
        num("$62 + 8 = ?$", "70",
            ["$2 + 8 = 10$ — bitta o‘nlik.", "$60 + 10 = 70$."], 25, "Misollarni yuqorida keltirilgan namuna bo'yicha hisoblang"),
        num("Ikki futbol to‘pi = 12, basketbol to‘pi + apelsin = 17, basketbol to‘pi + futbol to‘pi = 13. Basketbol + futbol + apelsin = ?", "23",
            ["Futbol to‘pi: $12 = 6 + 6$, demak 6.", "Basketbol: $13 - 6 = 7$.", "Apelsin: $17 - 7 = 10$.", "$7 + 6 + 10 = 23$."],
            25, "Yaxlit songacha qo‘shish (31 + 9)", fig=one(25, 1)),
        num("Sxemada qora laylaklar 31 ta, oq laylaklar $31 + 9$ ta. Jami nechta?", "71",
            ["Oq: $31 + 9 = 40$.", "Jami: $31 + 40 = 71$."], 25, "Laylaklar haqidagi masala asosida ifodalar tuzing", fig=one(25, 3)),
        num("Jami 38 ta laylak: urg‘ochisi 9 ta, bolasi 21 ta. Erkagi nechta?", "8",
            ["$9 + 21 = 30$.", "$38 - 30 = 8$."], 25, "Laylaklar haqidagi masala asosida ifodalar tuzing", fig=one(25, 3)),
        ch("Faqat yaxlit javoblarni kamayish tartibida qo‘ying va Afrika laylagini toping: A $75+5$, I $38+1$, A $43+7$, U $27+3$, B $34+6$, K $92+5$, M $81+9$, R $56+4$.",
           ["MARABU", "KMARABU", "MARBAU"],
           ["Yaxlit javoblar: M 90, A 80, R 60, A 50, B 40, U 30.", "39 va 97 yaxlit emas — olinmaydi."],
           26, "Afrika laylagi nomini toping", fig=one(26, 1)),
        num("$x - 4 = 36$. $x = ?$", "40",
            ["Noma’lum kamayuvchi: $x = 36 + 4 = 40$."], 26, "Tenglamalarni yeching. x - 4 = 36"),
        num("To‘g‘ri to‘rtburchakning eni 13 cm, bo‘yi undan 7 cm uzun. Perimetri necha santimetr?", "66",
            ["Bo‘yi: $13 + 7 = 20$.", "$P = 13 + 20 + 13 + 20 = 66$."], 26, "To‘g‘ri to‘rtburchakning eni 13 santimetr", unit="cm"),
        num("18 va 9 sonlari ayirmasiga 31 ni qo‘shing.", "40",
            ["$(18 - 9) + 31 = 9 + 31 = 40$."], 26, "18 va 9 sonlari ayirmasiga 31 sonini qo'shing"),
        num("8 soniga 45 va 23 sonlari ayirmasini qo‘shing.", "30",
            ["$8 + (45 - 23) = 8 + 22 = 30$."], 26, "8 soniga 45 va 23 sonlari ayirmasini qo'shing"),
        num("Qalin shoxlar 46 ta, ingichka shoxlar 4 ta ko‘p. Laylaklar jami nechta shox keltirdi?", "96",
            ["Ingichka: $46 + 4 = 50$.", "Jami: $46 + 50 = 96$."], 26, "U qalin shoxlar 46 ta"),
    ])

# 12-mavzu -------------------------------------------------------------
lesson(
    "Yaxlit songacha qo‘shish: qulay usul",
    figures=B.figs(27, 28),
    cards=[
        card("Qulay usul", "Birliklarni yaxlit o‘nlikka to‘ldiramiz:\n\n$72 + 8 = 70 + (2 + 8) = 70 + 10 = 80$.\n\n"
             "Ko‘p qo‘shiluvchida ham yaxlit o‘nlik beradigan juftlarni topamiz.",
             28, "72 + 8 = 70 + (2 + 8) = 70 + 10 = 80", figs=[one(28, 1)]),
        card("Ustunli diagramma", "Ustunning uchi shkaladagi qaysi songa yetsa, qiymat shu.\n\n"
             "Diagrammada jonivorlar qancha chuqurlikda yashashi metrlarda ko‘rsatilgan.",
             27, "Ushbu jonivorlar qanday chuqurlikda yashaydi", figs=[one(27, 3)]),
    ],
    examples=[
        ex("Qulay yig‘indi",
           "$21 + 34 + 15 + 6 + 5 + 9$ ni qulay usulda hisoblang.",
           ["Juftlaymiz: $(21 + 9) + (34 + 6) + (15 + 5)$.", "$30 + 40 + 20 = 90$."],
           "90", 27, "Hisoblashning qulay usulini toping"),
    ],
    qs=[
        ch("Kodni yeching: A $12+8$, D $26+4$, L $57+3$, O‘ $64+6$, Y $32+8$, K $49+1$, R $71+9$, E $85+5$. Javoblar: 20, 40, 30, 20, 80, 50, 70, 60.",
           ["AYDARKO‘L", "AYDARKEL", "DAYARKO‘L"],
           ["A 20, Y 40, D 30, A 20, R 80, K 50, O‘ 70, L 60."], 27, "eng yirik sun’iy suv ombori", fig=one(27, 2)),
        num("$32 + 13 + 26 + 8 + 4 + 7 = ?$", "90",
            ["$(32 + 8) + (13 + 7) + (26 + 4) = 40 + 20 + 30 = 90$."], 27, "32 + 13 + 26 + 8 + 4 + 7"),
        num("Diagramma bo‘yicha qisqichbaqalar necha metr chuqurlikda yashaydi?", "80",
            ["Qisqichbaqalar ustuni 80 belgisiga yetadi."], 27, "Ushbu jonivorlar qanday chuqurlikda yashaydi", fig=one(27, 3), unit="m"),
        num("$46 + 4 = ?$", "50",
            ["$40 + (6 + 4) = 40 + 10 = 50$."], 28, "Namunaga qarab misollarni yeching"),
        num("$76 + 4 = ?$", "80",
            ["$70 + (6 + 4) = 80$."], 28, "Namunaga qarab misollarni yeching"),
        num("Birinchi o‘quvchi 4 minut, ikkinchisi 3 minut ko‘proq, uchinchisi ikkinchisidan 2 minut kamroq gapirdi. Jami necha minut?", "16",
            ["Ikkinchi: $4 + 3 = 7$.", "Uchinchi: $7 - 2 = 5$.", "Jami: $4 + 7 + 5 = 16$."],
            28, "Orol dengizi haqida axborot tayyorlashdi", unit="min"),
        num("Ikki quduq 12 tadan, uchinchisi 6 ta ekin maydonini sug‘oradi. Jami nechta?", "30",
            ["$12 + 12 + 6 = 30$."], 28, "Dala maydonida uchta quduq qazildi"),
        num("$21\\text{ dm} + 9\\text{ dm} = ?$", "30",
            ["$1 + 9 = 10$; $20 + 10 = 30$."], 28, "Hisoblang. 21 dm + 9 dm", unit="dm"),
        num("$64\\text{ cm} + 6\\text{ cm} = ?$", "70",
            ["$4 + 6 = 10$; $60 + 10 = 70$."], 28, "77 kg + 3 kg 32 dm + 8 dm 64 cm + 6 cm", unit="cm"),
        ch("Rasmdagi baliqda $M$ va $E$ nuqtalarni tutashtirgan chiziq qanday?", ["Kesma", "Egri chiziq", "Siniq chiziq"],
           ["$M$ va $E$ to‘g‘ri chiziq bilan tutashgan, ikkala uchi bor — bu kesma."], 28,
           "Rasm qanday kesmalardan, to‘g‘ri va egri chiziqlardan", fig=one(28, 2)),
    ])

# 13-mavzu -------------------------------------------------------------
lesson(
    "Yaxlit sondan ayirish",
    figures=B.figs(29, 30),
    cards=[
        card("Bir o‘nlikni maydalaymiz", "$40 - 4$: 4 o‘nlik — 4 birlik = 3 o‘nlik 10 birlik — 4 birlik = **3 o‘nlik 6 birlik**.\n\n"
             "Demak $40 - 4 = 36$.",
             29, "4 o‘nl. - 4 birl. = 3 o‘nl. 10 birl. - 4 birl.", figs=[one(29, 2)]),
        card("Doiraviy diagramma", "Butun doira — hamma o‘quvchilar (90). Har bir bo‘lak — bitta sport turi.\n\n"
             "Noma’lum bo‘lakni topish uchun butundan ma’lum bo‘laklarni ayiramiz.",
             29, "Diagrammani o‘rganib chiqing", figs=[one(29, 3)]),
    ],
    examples=[
        ex("Xokkey",
           "90 o‘quvchidan chang‘i bilan 30, konki bilan 30, kyorling bilan 13, biatlon bilan 7 nafari shug‘ullanadi. Xokkey bilan nechta?",
           ["Ma’lumlar: $30 + 30 + 13 + 7 = 80$.", "Xokkey: $90 - 80 = 10$."],
           "10 nafar", 29, "qancha o'quvchi xokkey", fig=one(29, 3)),
    ],
    qs=[
        num("$50 - 6 = ?$", "44",
            ["$50 = 40 + 10$.", "$10 - 6 = 4$; $40 + 4 = 44$."], 29, "Misollarni grafik ko‘rinishda yozing"),
        num("$70 - 8 = ?$", "62",
            ["$10 - 8 = 2$; $60 + 2 = 62$."], 29, "Misollarni grafik ko‘rinishda yozing"),
        num("$90 - 1 = ?$", "89",
            ["$10 - 1 = 9$; $80 + 9 = 89$."], 29, "Misollarni grafik ko‘rinishda yozing"),
        num("Ikkinchi sinfdan 40 nafar, uchinchi sinfdan 6 nafar kam o‘quvchi bordi. Uchinchi sinfdan nechta?", "34",
            ["$40 - 6 = 34$."], 29, "Qishki shaharcha bo‘ylab sayohatga"),
        num("Muz maydonining bo‘yi 20 m, eni 6 m kam. Perimetri necha metr?", "68",
            ["Eni: $20 - 6 = 14$.", "$P = 20 + 14 + 20 + 14 = 68$."], 30, "muz maydonining bo‘yi 20 m", unit="m"),
        num("$80 - 1 = ?$ (o‘nlik va birliklarga ajratib)", "79",
            ["$80 = 70 + 10$; $10 - 1 = 9$; $79$."], 30, "o nlik va birliklarga ajratib"),
        num("Jadvalning 1-qatori: archa 20, binafsha o‘yinchoq ?, sariq 5, qizil 1, jami 30. Binafsha o‘yinchoq nechta?", "4",
            ["$20 + 5 + 1 = 26$.", "$30 - 26 = 4$."], 30, "Jadvalni qanday to'ldirish mumkinligini", fig=one(30, 1)),
        num("Jadvalning 2-qatori: archa ?, binafsha 3, sariq 4, qizil 3, jami 40. Archa nechta?", "30",
            ["$3 + 4 + 3 = 10$.", "$40 - 10 = 30$."], 30, "Jadvalni qanday to'ldirish mumkinligini", fig=one(30, 1)),
        num("$97 - 14 = ?$", "83",
            ["$90 - 10 = 80$, $7 - 4 = 3$; $83$."], 30, "Yeching. 23 + 34 12 + 45 9 7 -1 4"),
        num("Rustam 20 ta to‘p, Asad undan 3 ta kam kiritdi. O‘yinda nechta to‘p kiritilgan?", "37",
            ["Asad: $20 - 3 = 17$.", "Jami: $20 + 17 = 37$."], 30, "Rustam va Asad xokkey"),
    ])

# 14-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni ayirish (30 − 7)",
    figures=B.figs(31, 32),
    cards=[
        card("O‘nlikdan ayiramiz", "$30 - 7$: 30 ni $20 + 10$ ga ajratamiz.\n\n$30 - 7 = 20 + (10 - 7) = 20 + 3 = 23$.",
             31, "30 - 7 = 20 + (10 - 7) = 20 + 3 = 23", figs=[one(31, 3)]),
        card("Taqvim", "Bir haftada **7 kun** bor. Bir hafta oldingi sana 7 kun oldin bo‘ladi.\n\n"
             "Oylar: mart — 31, aprel — 30, may — 31, iyun — 30 kun.",
             31, "Bir haftada necha kun bor", figs=[one(31, 2), one(32, 1)]),
    ],
    examples=[
        ex("Tengkunlikdan eng uzun kungacha",
           "Bahorgi tengkunlik 21-mart, eng uzun kun 22-iyun. Ular orasida necha kun bor?",
           ["Martning qolgani: $31 - 21 = 10$.", "Aprel 30, may 31, iyunda 22 kun.", "$10 + 30 + 31 + 22 = 93$."],
           "93 kun", 32, "Bahorgi tengkunlikdan yilning eng uzun kunigacha", fig=one(32, 1)),
    ],
    qs=[
        num("$20 - 7 = ?$", "13",
            ["$10 + (10 - 7) = 10 + 3 = 13$."], 31, "Misollarni namunaga qarab yeching"),
        num("$40 - 2 = ?$", "38",
            ["$30 + (10 - 2) = 38$."], 31, "Misollarni namunaga qarab yeching"),
        num("Uchburchaklarda: burchaklardagi ikki son yig‘indisidan pastdagi son ayirilsa, o‘rtadagi son chiqadi ($30 + 40 - 50 = 20$). 41, 58 va 67 bo‘lsa, o‘rtada qaysi son?", "32",
            ["$41 + 58 = 99$.", "$99 - 67 = 32$."], 31, "o'nlikdan ayirish", fig=one(31, 1)),
        ch("Faqat yaxlit sondan birlik ayiriladigan misollarni yeching, javoblarni o‘sish tartibida qo‘ying: G‘ $70-8$, S $34-4$, N $50-6$, A $40-3$, Ch $30-3$, I $90-5$.",
           ["CHANG‘I", "CHANG‘IS", "NACHG‘I"],
           ["$34 - 4$ — 34 yaxlit emas, olinmaydi.", "Ch 27, A 37, N 44, G‘ 62, I 85."],
           31, "Yashiringan so'zni toping", fig=one(31, 4)),
        num("Bor edi $(40 + 50)$ kg, sotildi 8 kg. Necha kilogramm qoldi?", "82",
            ["$40 + 50 = 90$.", "$90 - 8 = 82$."], 31, "Jadval yordamida masala tuzing", fig=one(31, 5), unit="kg"),
        num("8 sonining o‘ng tomoniga nol yozildi. 8 soni qanchaga ortdi?", "72",
            ["80 hosil bo‘ldi.", "$80 - 8 = 72$."], 32, "8 sonining o‘ng tomoniga nol soni"),
        num("70 sonidagi nol o‘chirildi. 70 soni qanchaga kamaydi?", "63",
            ["7 qoldi.", "$70 - 7 = 63$."], 32, "70 sonidagi nol o‘chirib"),
        ch("Taqqoslang: $40 - 6 \\;\\square\\; 37 + 1$", ["<", ">", "="],
           ["$34 < 38$."], 32, "18 + 2 □ 2 0 -2 4 0 -6 □ 37 + 1"),
        num("Qishning 90 kunidan 5 kuni quyoshli. Quyoshli kunlar bulutli kunlardan qancha kam?", "80",
            ["Bulutli: $90 - 5 = 85$.", "$85 - 5 = 80$."], 32, "Qishning 90 kunidan faqat 5 kuni"),
        num("$m + 4 = 37 + 3$. $m = ?$", "36",
            ["$37 + 3 = 40$.", "$m = 40 - 4 = 36$."], 32, "Tenglamalarni yeching. m + 4 = 37 + 3"),
    ])

# 15-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni qo‘shish (21 + 39)",
    figures=B.figs(33, 34),
    cards=[
        card("O‘nliklar va birliklarni alohida qo‘shamiz", "$32 + 28$ = (3 o‘nl. + 2 o‘nl.) + (2 birl. + 8 birl.) = 5 o‘nl. 10 birl. = **6 o‘nl.**\n\n"
             "Birliklar yig‘indisi 10 bo‘lsa, javob yaxlit son: $32 + 28 = 60$.",
             33, "= 5 o‘nl. 10 birl. = 6 o‘nl.", figs=[one(33, 2)]),
        card("Teskari misol bilan tekshiramiz", "$23 + 27 = 50$ bo‘lsa, $27 - 23 = 4$ — qo‘shiluvchilar farqi.\n\n"
             "Bir juft sondan yig‘indi va ayirma tuzish mumkin: $56 + 14 = 70$, $56 - 14 = 42$.",
             34, "Namunaga qarab misollar tuzing", figs=[one(34, 3)]),
    ],
    examples=[
        ex("Olmalar",
           "Birinchi daraxtdan 39 kg, ikkinchisidan undan 21 kg ko‘p olma terildi. Jami necha kilogramm?",
           ["Ikkinchi: $39 + 21 = 60$.", "Jami: $39 + 60 = 99$."],
           "99 kg", 33, "Birinchi olma daraxtidan 39 kg olma"),
    ],
    qs=[
        num("$22 + 18 = ?$", "40",
            ["$20 + 10 = 30$, $2 + 8 = 10$; $40$."], 33, "Misollarni grafik ko‘rinishda yeching"),
        num("Olxo‘ri 14, shaftoli 12, o‘rik 24 ta. Jami nechta daraxt?", "50",
            ["$14 + 12 + 24 = 50$."], 33, "Jadval yordamida masala tuzing", fig=one(33, 3)),
        num("$m - 42 = 18$. $m = ?$", "60",
            ["$m = 18 + 42 = 60$."], 33, "Tenglamalarni og'zaki yeching. m - 42 = 18"),
        num("$80 - n = 4$. $n = ?$", "76",
            ["Noma’lum ayriluvchi: $n = 80 - 4 = 76$."], 33, "f - 27 = 53 80 - n = 4"),
        num("Qushlar uchun 13 ta in maktab bog‘iga, 27 tasi ko‘chalarga osildi. Jami nechta in?", "40",
            ["$13 + 27 = 40$."], 34, "13 tasini maktab bog'iga"),
        num("Qo‘shish jadvalida $23 + ? = 70$. So‘roq o‘rnidagi son?", "47",
            ["$70 - 23 = 47$."], 34, "Jadvallarini to ldiring", fig=one(34, 2)),
        num("Ayirish jadvalida $? - 5 = 65$. So‘roq o‘rnidagi son?", "70",
            ["Noma’lum kamayuvchi: $65 + 5 = 70$."], 34, "Jadvallarini to ldiring", fig=one(34, 2)),
        num("To‘g‘ri to‘rtburchakning eni 14 katak, bo‘yi 2 katak ko‘p. Perimetri nechta katak?", "60",
            ["Bo‘yi: $14 + 2 = 16$.", "$P = 14 + 16 + 14 + 16 = 60$."], 34, "eni 14 daftar katagiga teng"),
        num("Namuna bo‘yicha: $34 + 46 = 80$. Endi $46 - 34 = ?$", "12",
            ["$46 - 34 = 12$."], 34, "Namunaga qarab misollar tuzing", fig=one(34, 3)),
        num("Birinchi nok daraxtidan 24 kg, ikkinchisidan 16 kg ko‘p terildi. Jami necha kilogramm?", "64",
            ["Ikkinchi: $24 + 16 = 40$.", "Jami: $24 + 40 = 64$."], 34, "Birinchi nok daraxtidan 24 kilogramm", unit="kg"),
    ])

# 16-mavzu -------------------------------------------------------------
lesson(
    "Sonlarni qo‘shish: foydali qazilmalar",
    figures=B.figs(35, 36),
    cards=[
        card("Xona birliklarini ajratib qo‘shamiz", "$21 + 39 = (20 + 30) + (1 + 9) = 50 + 10 = 60$.\n\n"
             "Avval o‘nliklar, keyin birliklar qo‘shiladi, so‘ng natijalar birlashtiriladi.",
             35, "21 + 39 = (20 + 30) + (1 + 9) = 50 + 10 = 60", figs=[one(35, 2)]),
        card("Gorizontal diagramma", "Har bir chiziq — bitta qazilma namunalari soni. Chiziq uchi pastdagi shkalaga qarab o‘qiladi.\n\n"
             "Temir rudalari — 90, granit — 80, kvars — 70, ohaktosh — 50.",
             35, "Ko‘rgazma uchun foydali qazilmalar", figs=[one(35, 3)]),
    ],
    examples=[
        ex("Qazilma konlari",
           "Birinchi jamoa 32 ta, ikkinchi jamoa 18 ta kon topdi, uchinchi jamoa ikkalasi birgalikda qancha topgan bo‘lsa, shuncha topdi. Jami nechta?",
           ["Birinchi va ikkinchi: $32 + 18 = 50$.", "Uchinchi ham 50.", "Jami: $50 + 50 = 100$."],
           "100 ta", 35, "Birinchi jamoa 32 ta"),
    ],
    qs=[
        num("$49 + 11 = ?$", "60",
            ["$(40 + 10) + (9 + 1) = 50 + 10 = 60$."], 35, "Misollarni namunaga qarab yeching."),
        num("$72 + 18 = ?$", "90",
            ["$(70 + 10) + (2 + 8) = 80 + 10 = 90$."], 35, "Misollarni namunaga qarab yeching."),
        num("Ikki uchburchak = 16, ikki doira = 24. Uchburchak + doira = ?", "20",
            ["Uchburchak: 8, doira: 12.", "$8 + 12 = 20$."], 35, "Foydali qazilmalar", fig=one(35, 1)),
        ch("Diagrammaga ko‘ra $90 - 50$ ifoda nimani bildiradi?",
           ["Temir rudalari ohaktoshdan nechta ko‘pligini", "Granit va ohaktosh yig‘indisini", "Kvars namunalari sonini"],
           ["Temir rudalari — 90, ohaktosh — 50.", "Farq: $90 - 50 = 40$."], 35, "Bu ifodalar nimani bildiradi", fig=one(35, 3)),
        num("Diagramma bo‘yicha kvars namunalari nechta?", "70",
            ["Kvars chizig‘i 70 belgisigacha boradi."], 35, "Ko‘rgazma uchun foydali qazilmalar", fig=one(35, 3)),
        num("Chizmada: toshko‘mir 13, neft 14, tabiiy gaz 10, oltin 13 xil namuna. Jami necha xil?", "50",
            ["$13 + 14 = 27$.", "$10 + 13 = 23$.", "$27 + 23 = 50$."], 36, "Chizma yordamida masala o‘ylab toping", fig=one(36, 2)),
        num("$t + 8 = 58$. $t = ?$", "50",
            ["$t = 58 - 8 = 50$."], 36, "t+ 8 = 58 60 - p = 6"),
        num("$60 - p = 6$. $p = ?$", "54",
            ["$p = 60 - 6 = 54$."], 36, "t+ 8 = 58 60 - p = 6"),
        num("$b - 54 = 16$. $b = ?$", "70",
            ["$b = 16 + 54 = 70$."], 36, "60 - p = 6 b - 54 = 16"),
        num("Saida 12 ta, Komila 8 ta belgi esladi. Saida nechta ko‘p esladi?", "4",
            ["$12 - 8 = 4$."], 36, "Saida 12 ta, Komila 8 ta"),
    ])

# 17-mavzu -------------------------------------------------------------
lesson(
    "Ayirish (50 − 22)",
    figures=B.figs(37, 38),
    cards=[
        card("Yaxlit sondan ikki xonali sonni ayirish", "$50 - 22$: 5 o‘nlik = 4 o‘nlik 10 birlik.\n\n"
             "4 o‘nl. 10 birl. − 2 o‘nl. 2 birl. = **2 o‘nl. 8 birl.**, ya’ni $50 - 22 = 28$.",
             37, "= 4 o'nl. 10 birl. - 2 o'nl. 2 birl.", figs=[one(37, 2)]),
        card("Teskari misollar", "$50 - 23 = 27$ bo‘lsa: $50 - 27 = 23$, $23 + 27 = 50$, $27 + 23 = 50$.\n\n"
             "Ayirishni qo‘shish bilan tekshirish mumkin.",
             38, "Namuna bo'yicha teskari misollar tuzing", figs=[one(38, 2)]),
        card("Kompas", "Dunyo tomonlari: **Sh** — shimol, **Shq** — sharq, **J** — janub, **G‘** — g‘arb.\n\n"
             "Oraliq tomonlar: ShG‘ — shimoli-g‘arb, ShShq — shimoli-sharq, JG‘ — janubi-g‘arb, JShq — janubi-sharq.",
             38, "Kompasda dunyo tomonlari", figs=[one(38, 1)]),
    ],
    examples=[
        ex("Kompaslar",
           "Sinfga 30 ta kompas olindi. 8 tasi 1-qatorga, 9 tasi 2-qatorga berildi. Uchinchi qatorga nechta qoldi?",
           ["Berilgan: $8 + 9 = 17$.", "Qoldi: $30 - 17 = 13$."],
           "13 ta", 37, "Sinfga 30 ta kompas sotib olindi"),
    ],
    qs=[
        num("$60 - 27 = ?$", "33",
            ["$60 = 50 + 10$.", "$50 - 20 = 30$, $10 - 7 = 3$; $33$."], 37, "Misollarni grafik ko‘rinishda yeching"),
        num("$70 - 39 = ?$", "31",
            ["$60 - 30 = 30$, $10 - 9 = 1$; $31$."], 37, "Misollarni grafik ko‘rinishda yeching"),
        num("$80 - 46 = ?$", "34",
            ["$70 - 40 = 30$, $10 - 6 = 4$; $34$."], 37, "Misollarni grafik ko‘rinishda yeching"),
        num("Bor edi $(21 + 29)$ ta kompas, 14 tasi sotildi. Nechta qoldi?", "36",
            ["$21 + 29 = 50$.", "$50 - 14 = 36$."], 37, "Jadval yordamida masala tuzing", fig=one(37, 3)),
        ch("Kompasdagi ShG‘ nimani bildiradi?", ["Shimoli-g‘arb", "Shimoli-sharq", "Janubi-g‘arb"],
           ["Sh — shimol, G‘ — g‘arb."], 38, "qisqartmalari nimani bildiradi", fig=one(38, 1)),
        ch("Taqqoslang: $60 - 45 \\;\\square\\; 14 + 5$", ["<", ">", "="],
           ["$15 < 19$."], 38, "Ko'chirib yozing va taqqoslang"),
        ch("Taqqoslang: $50 - 16 \\;\\square\\; 22 + 12$", ["=", ">", "<"],
           ["$34 = 34$."], 38, "Ko'chirib yozing va taqqoslang"),
        num("Kitob 90 sahifa, Karim 57 sahifa o‘qidi. Yana necha sahifa o‘qishi kerak?", "33",
            ["$90 - 57 = 33$."], 38, "Karim kitobning 57 ta sahifasini"),
        num("$80 - 27 = ?$ (keyin teskari misol bilan tekshiring)", "53",
            ["$80 - 27 = 53$.", "Tekshirish: $53 + 27 = 80$."], 38, "Namuna bo'yicha teskari misollar tuzing", fig=one(38, 2)),
    ])

# 18-mavzu -------------------------------------------------------------
lesson(
    "Ayirish: sondan yig‘indini ayirish",
    figures=B.figs(39, 40),
    cards=[
        card("Bo‘lib-bo‘lib ayiramiz", "Ayriluvchini o‘nlik va birlikka ajratib, ketma-ket ayiramiz:\n\n"
             "$50 - 26 = 50 - 20 - 6 = 30 - 6 = 24$.",
             39, "50 - 26 = 50 - 20 - 6 = 30 - 6 = 24", figs=[one(39, 2)]),
        card("Butundan bir necha qismni ayirish", "Butundan ma’lum qismlarni ayirsak, qolgan qism chiqadi.\n\n"
             "60 ta daraxtdan 26 va 12 tasi yumshatildi: $60 - 26 - 12 = 22$ ta qoldi.",
             40, "Masalaga doir ifoda tuzing", figs=[one(40, 1), one(40, 2)]),
    ],
    examples=[
        ex("Terak ko‘chatlari",
           "40 ta terak ko‘chati ekish kerak. Oldin 20 ta, keyin yana 7 ta ekildi. Yana nechta ekish kerak?",
           ["Ekildi: $20 + 7 = 27$.", "Qoldi: $40 - 27 = 13$."],
           "13 ta", 39, "Hasharda katta sinf o'quvchilari 40 ta terak"),
    ],
    qs=[
        num("$90 - 64 = ?$", "26",
            ["$90 - 60 = 30$.", "$30 - 4 = 26$."], 39, "Misollarni namuna bo'yicha yeching"),
        ch("Shakllar jadvali: har qatorda va har ustunda tashqi shakl ham, ichki shakl ham takrorlanmaydi. So‘roq o‘rnida qaysi shakl?",
           ["Ichida kvadrati bor uchburchak", "Ichida doirasi bor kvadrat", "Ichida uchburchagi bor doira"],
           ["Uchinchi qatorda kvadrat va doira bor — uchburchak yetishmaydi.", "Ichki shakllarda doira va uchburchak bor — kvadrat yetishmaydi."],
           39, "Sondan yig'indini ayirish", fig=one(39, 1)),
        ch("Diagrammaning eng katta bo‘lagi qaysi ishga mos? (Oshxona 25, sumalak 12, supurish 3, daraxt 25, gul 35)",
           ["Gul ekdi", "Oshxonada yordamlashdi", "Sumalak pishirdi"],
           ["Eng katta son — 35, gul ekkanlar."], 39, "Ishlarning qaysi turi diagrammaning qaysi bo'lagiga", fig=one(39, 3)),
        num("Hasharda jami nechta qo‘shni qatnashdi? (25, 12, 3, 25, 35)", "100",
            ["$(25 + 25) + (12 + 3) + 35 = 50 + 15 + 35 = 100$."], 39, "Ishlarning qaysi turi diagrammaning qaysi bo'lagiga", fig=one(39, 3)),
        num("$70 - n = 35$. $n = ?$", "35",
            ["$n = 70 - 35 = 35$."], 39, "m - 58 = 12 70 - n = 35"),
        num("60 ta gul ko‘chati: 14 tasi rayhon, 12 tasi binafsha, qolgani atirgul. Atirgul nechta?", "34",
            ["$14 + 12 = 26$.", "$60 - 26 = 34$."], 40, "Hasharda 60 ta gul ko'chati ekildi"),
        num("60 ta daraxtdan 26 va 12 tasi yumshatildi. Nechta qoldi?", "22",
            ["$60 - 26 = 34$.", "$34 - 12 = 22$."], 40, "Masalaga doir ifoda tuzing", fig=one(40, 1)),
        num("$60\\text{ kg} - 29\\text{ kg} = ?$", "31",
            ["$60 - 20 = 40$, $40 - 9 = 31$."], 40, "Misollarni yeching. 60 kg - 29 kg", unit="kg"),
        num("Jami 60 ta daraxt: olxo‘ri 12 ta, o‘rik 21 ta, qolgani terak. Terak nechta?", "27",
            ["$12 + 21 = 33$.", "$60 - 33 = 27$."], 40, "Chizma yordamida masala o‘ylab toping va uni yeching", fig=one(40, 2)),
        num("Jadvalda $a = 28$. $90 - a = ?$", "62",
            ["$90 - 28 = 90 - 20 - 8 = 62$."], 40, "Jadvaldan foydalanib misollar tuzing", fig=one(40, 3)),
    ])

# Yakuniy dars ----------------------------------------------------------
lesson(
    "Mavzu bo‘yicha yakuniy dars: Men va tabiat",
    figures=B.figs(41, 42),
    cards=[
        card("Tenglamaning ildizi", "Tenglamani to‘g‘ri tenglikka aylantiradigan son — uning **ildizi**.\n\n"
             "$(5 + 5 + 1 + 1) + x = 60$ → $12 + x = 60$ → $x = 48$.",
             41, "(5 + 5 + 1 + 1) + x = 60", figs=[one(41, 2)]),
        card("Perimetr — tomonlar yig‘indisi", "To‘g‘ri to‘rtburchak: $P = 6 + 2 + 6 + 2 = 16$ cm.\n\n"
             "Uchburchak: $4 + 4 + 3 = 11$ cm. Kvadrat (tomoni 2 cm): $2 + 2 + 2 + 2 = 8$ cm.",
             42, "Ushbu shakllarning perimetrlarini toping", figs=[one(42, 1)]),
    ],
    examples=[
        ex("Tabiat boyligi",
           "Tenglamalarning ildizlarini topib, harflarni o‘qing (S 48, U 53, V 68): $(5+5+1+1) + x = 60$, $a + (5+1+5+6) = 70$, $80 - k = 6+3+2+1$.",
           ["$x = 60 - 12 = 48$ — S.", "$a = 70 - 17 = 53$ — U.", "$k = 80 - 12 = 68$ — V."],
           "SUV", 41, "Tenglamaning ildizini toping", fig=one(41, 2)),
    ],
    qs=[
        num("$a + (5 + 1 + 5 + 6) = 70$. $a = ?$", "53",
            ["$5 + 1 + 5 + 6 = 17$.", "$a = 70 - 17 = 53$."], 41, "a + (5+ 1 + 5 + 6) = 70", fig=one(41, 2)),
        num("$80 - k = 6 + 3 + 2 + 1$. $k = ?$", "68",
            ["$6 + 3 + 2 + 1 = 12$.", "$k = 80 - 12 = 68$."], 41, "Tenglamaning ildizini toping", fig=one(41, 2)),
        num("Bo‘yi 6 cm, eni 2 cm bo‘lgan to‘g‘ri to‘rtburchak perimetri necha santimetr?", "16",
            ["$6 + 2 + 6 + 2 = 16$."], 42, "Ushbu shakllarning perimetrlarini toping", fig=one(42, 1), unit="cm"),
        num("Tomonlari 4 cm, 4 cm va 3 cm bo‘lgan uchburchak perimetri necha santimetr?", "11",
            ["$4 + 4 + 3 = 11$."], 42, "Ushbu shakllarning perimetrlarini toping", fig=one(42, 1), unit="cm"),
        num("Bo‘yi 5 cm, eni 1 cm bo‘lgan to‘g‘ri to‘rtburchak perimetri necha santimetr?", "12",
            ["$5 + 1 + 5 + 1 = 12$."], 42, "Ushbu shakllarning perimetrlarini toping", fig=one(42, 1), unit="cm"),
        ch("Juft perimetrli shakllarda Hasharot, Hayvon, Baliq, Odam; toq perimetrlilarda Tog‘, Daryo yozilgan. Ular qanday bog‘langan?",
           ["Juftlari — jonli, toqlari — jonsiz tabiat", "Juftlari — jonsiz, toqlari — jonli", "Hammasi suvda yashaydi"],
           ["Hasharot, hayvon, baliq, odam — jonli mavjudotlar.", "Tog‘ va daryo — jonsiz tabiat."], 42,
           "Ikki ustundagi so'zlar qanday boglangan", fig=one(42, 1)),
        num("$42 + 18 = ?$", "60",
            ["$40 + 10 = 50$, $2 + 8 = 10$; $60$."], 42, "Ifodalarning qiymatini toping", fig=one(42, 2)),
        ch("Kod: K $35+15$, A $70-43$, P $60-27$, T $55+24$, R $43+15$. a) 50, 27, 33, 79, 27, 58 qaysi so‘z?",
           ["KAPTAR", "KAPTRA", "PAKTAR"],
           ["K 50, A 27, P 33, T 79, A 27, R 58."], 42, "Yashiringan so‘zlarni toping", fig=one(42, 2)),
        ch("Kod: Ch $23+17$, U $93-21$, M $68-42$, Q $20-15$. e) 40, 72, 26, 40, 72, 5 qaysi so‘z?",
           ["CHUMCHUQ", "CHUMCHUM", "MUCHCHUQ"],
           ["Ch 40, U 72, M 26, Ch 40, U 72, Q 5."], 42, "Yashiringan so‘zlarni toping", fig=one(42, 2)),
        ch("KAPTAR, OQQUSH, MAYNA, CHUMCHUQ so‘zlarini qanday umumiy so‘z birlashtiradi?",
           ["Qushlar", "Hasharotlar", "Baliqlar"],
           ["Kaptar, oqqush, mayna, chumchuq — qushlar."], 42, "Ularni qanday umumiy so‘z bilan birlashtirish mumkin", fig=one(42, 2)),
    ])

finish()
