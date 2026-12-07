"""Matematika 1-sinf, 3-qism: 22-26-mavzular (murakkab, to'liqsiz shartli va nostandart masalalar). PDF 44-53.
27-28-mavzular (2-nazorat ishi) va 29-mavzu (o'yin-dars) kitobda alohida sahifaga ega emas."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 3)
one = B.one

start("math-uz-g1-p3", 5, "Murakkab va nostandart masalalar",
      "grade1/g1p3-ch05-murakkab-nostandart-masalalar.json", first=22)

GT = [">", "<", "="]
EQ = ["=", "<", ">"]
LT = ["<", ">", "="]

# 22-mavzu --------------------------------------------------------------
lesson(
    "Murakkab masalalar yechish",
    figures=B.figs(44, 45),
    cards=[
        card("Qulay usul", "Bir nechta sonni qo‘shganda, avval **o‘nlik hosil qiladiganlarini** qo‘shamiz:\n\n"
             "$3 + 4 + 6 = 3 + (4 + 6) = 13$, $69 + 4 + 6 = 69 + 10 = 79$.",
             44, "Qulay usul bilan hisoblang", figs=[one(44, 1), one(44, 2)]),
        card("Amallar tartibi", "Qavs bo‘lsa, avval **qavs ichidagi** amal bajariladi.\n\n$54 - (28 - 27) = 54 - 1 = 53$.",
             44, "amallar tartibi", figs=[one(45, 1)]),
    ],
    examples=[
        ex("She’r o‘qish",
           "Uch o‘quvchi 3 minut, 2 minut va 4 minut she’r o‘qidi. Jami necha minut?",
           ["Uchta qismni qo‘shamiz.", "$3 + 2 + 4 = 9$."], "9 minut", 44,
           "Birinchi o'quvchi 3 minut, ikkinchi o'quvchi 2 minut", fig=one(44, 3)),
    ],
    qs=[
        num("Akmal 16 ta, Jasur 11 ta yulduz nomini yodladi. Akmal nechta ko‘p biladi?", "5",
            ["$16 - 11 = 5$."], 45, "Akmal 16 ta, Jasur esa 11 ta"),
        num("16 soni 18 dan qancha kichik bo‘lsa, 7 dan shuncha kichik sonni toping.", "5",
            ["$18 - 16 = 2$.", "$7 - 2 = 5$."], 45, "16 soni 18 sonidan qancha kichik", fig=one(45, 2)),
        num("$5 + 18 + 5 = ?$", "28", ["$5 + 5 = 10$.", "$10 + 18 = 28$."], 44, "Qulay usul bilan hisoblang", fig=one(44, 2)),
        num("Uchburchaklar 5 ta. Doiralar uchburchaklardan 1 ta kam, kvadratlar doiralardan 2 ta ortiq. Nechta kvadrat bo‘ladi?", "6",
            ["Doiralar: $5 - 1 = 4$.", "Kvadratlar: $4 + 2 = 6$."], 44, "kvadratlar doiralardan 2 ta ortiq", fig=one(44, 4)),
        ch("Misollarni yeching: A 16 + 23, E 69 − 25, I 18 + 81, Y 40 − 20, L 17 + 30, N 61 − 40, P 37 − 13, R 14 + 45, T 28 − 14. Jadval: 24 47 39 21 44 14 39 59 99 20. Qaysi so‘z?",
           ["PLANETARIY", "PLANETA", "TELESKOP", "PLANTERIY"],
           ["P 24, L 47, A 39, N 21, E 44, T 14, A 39, R 59, I 99, Y 20.", "PLANETARIY."], 45,
           "Misollarni yeching va so‘zni toping", fig=one(45, 4)),
        ch("PAXTA, SODDA va DASTA so‘zlarida bir xil harflar bir xil shakl bilan almashtirildi. Uchala so‘zda ham qaysi harf bor?",
           ["A", "S", "D", "T"], ["PAXTA, SODDA, DASTA — hammasida A bor."], 45,
           "va DASTA so'zlaridagi bir xil harflar", fig=one(45, 3)),
    ])

# 23-mavzu --------------------------------------------------------------
lesson(
    "Shartni yetishmayotgan ma’lumotlar bilan to‘ldirish",
    figures=B.figs(46, 47),
    cards=[
        card("To‘liqsiz shart", "Masalada **shart** va **savol** bo‘lishi kerak. Matnda savol bo‘lmasa, u masala emas.\n\n"
             "«Albomda 12 ta oq-qora va 45 ta rangli fotosurat bor.» — savol qo‘shamiz: «Jami nechta fotosurat bor?»",
             46, "Matnlarni shunday to‘ldiringki, ulardan masala hosil bo'lsin", figs=[one(46, 1), one(46, 2)]),
        card("Vaqt birliklari", "1 sutka — 24 soat, 1 soat — 60 minut, 1 hafta — 7 kun, 1 yil — 12 oy, yanvar — 31 kun.",
             46, "Juftliklarni chiziqlar yordamida tutashtiring", figs=[one(46, 4)]),
    ],
    examples=[
        ex("Kameralar",
           "Maktab binosi ichida 9 ta, hovlida 4 ta kamera bor. Maktabda jami nechta kamera bor?",
           ["Rasmdan: ichkarida 9 ta, hovlida 4 ta.", "$9 + 4 = 13$."], "13 ta", 46,
           "Maktabda jami nechta kamera bor?", fig=one(46, 3)),
    ],
    qs=[
        num("Oilaviy albomda 12 ta oq-qora va 45 ta rangli fotosurat bor. Jami nechta?", "57",
            ["$12 + 45 = 57$."], 46, "Matnlarni shunday to‘ldiringki, ulardan masala hosil bo'lsin", fig=one(46, 2)),
        num("Kecha Aziza 23 ta, bugun 12 ta fotosurat oldi. Jami nechta?", "35",
            ["$23 + 12 = 35$."], 47, "Kecha Aziza 23 ta, bugun esa 12 ta fotosurat oldi"),
        num("Xuddi shu masalada: kecha bugundan nechta ko‘p surat oldi?", "11",
            ["$23 - 12 = 11$."], 47, "Kecha Aziza 23 ta, bugun esa 12 ta fotosurat oldi"),
        num("Zanjir: $26 - 16 + 21 + 47 - 13 + 22 - 36 = ?$", "51",
            ["10, 31, 78, 65, 87.", "$87 - 36 = 51$."], 47, "Sonli zanjirni kim tezroq", fig=one(47, 2)),
        ch("1 sutka necha soatga teng?", ["24 soat", "12 soat", "60 soat", "7 soat"],
           ["1 sutka — 24 soat."], 46, "Juftliklarni chiziqlar yordamida tutashtiring", fig=one(46, 4)),
        ch("Qaysi matn masala bo‘ladi?",
           ["Hurmat taxtasida 15 o‘quvchi va 12 o‘qituvchining surati bor. Jami nechta surat bor?",
            "Hurmat taxtasida 15 o‘quvchi va 12 o‘qituvchining surati bor.",
            "Jami nechta surat bor?"],
           ["Masalada ham shart, ham savol bo‘ladi."], 46, "to'liqsiz shart"),
        ch("Kubchalar shakliga yonidan, yuqoridan va pastdan qaraganda ko‘rinishlar bir xil bo‘ladimi?",
           ["Har xil bo‘lishi mumkin", "Doim bir xil", "Hech narsa ko‘rinmaydi"],
           ["Har bir tomondan kubchalarning boshqa joylashuvi ko‘rinadi."], 47,
           "Agar shaklga yonidan, yuqoridan, pastdan qaralsa", fig=one(47, 3)),
    ])

# 24-mavzu --------------------------------------------------------------
lesson(
    "Nostandart masalalar",
    figures=B.figs(48, 49),
    cards=[
        card("Barcha variantlar", "Nostandart masalalarda **mumkin bo‘lgan barcha variantlarni** tartib bilan ko‘rib chiqamiz, birortasini ham tashlab ketmaymiz.",
             48, "mantiqiy masalalar", figs=[one(48, 1)]),
        card("Kombinatorika", "Variantlarni tanlashga doir masalalarni matematikaning **kombinatorika** bo‘limi o‘rganadi.\n\n"
             "2 xil sharbat va 2 xil somsa: O-G, O-K, A-G, A-K — 4 ta variant.",
             49, "variantlarni tanlashga doir masalalarni", figs=[one(49, 3)]),
    ],
    examples=[
        ex("Finjonlar",
           "Stolda 4 ta finjon: ko‘k, qizil, sariq, yashil. Aziz istalgan 2 tasini tanlaydi. Nechta variant bor?",
           ["Ko‘k bilan: qizil, sariq, yashil — 3 ta.", "Qizil bilan: sariq, yashil — 2 ta.", "Sariq bilan yashil — 1 ta.", "$3 + 2 + 1 = 6$."],
           "6 ta variant", 48, "Aziz 4 ta finjon qo'yilgan stolga o‘tirdi", fig=one(48, 3)),
    ],
    qs=[
        num("7 ta stolning 6 tasi band, 1 tasi bo‘sh. Bo‘sh stol necha xil bo‘lishi mumkin?", "7",
            ["Istalgan stol bo‘sh qolishi mumkin: 1 dan 7 gacha.", "7 ta usul."], 48,
            "Ular 6 ta stolni egallashdi, 1 ta stol esa bo‘sh qoldi", fig=one(48, 2)),
        num("Sharbat (olmali yoki apelsinli) va somsa (go‘shtli yoki kartoshkali). Necha xil variant?", "4",
            ["O-G, O-K, A-G, A-K.", "4 ta."], 48, "Sharbat va somsalardan ovqatlanishning necha xil"),
        num("6 ta avtobusdan biri sariq. Rahbar sariqdan boshqa istalganiga chiqadi. Nechta variant?", "5",
            ["$6 - 1 = 5$."], 49, "sariqdan boshqa istalgan rangdagi avtobusda", fig=one(49, 1)),
        num("Toshkent haqidagi videorolik 25 minut, Xiva haqidagisi 5 minut kam. Xiva haqidagi necha minut?", "20",
            ["$25 - 5 = 20$."], 49, "Toshkent haqidagi videorolik 25 minut"),
        num("Ko‘k + qizil finjon = 45, ko‘k + yashil + qizil = 67. Yashil + yashil = ?", "44",
            ["Yashil: $67 - 45 = 22$.", "$22 + 22 = 44$."], 48, "Yig‘indini toping.", fig=one(48, 1)),
        ch("Misollarni yeching va so‘zni toping: K 34 + 15, O 78 + 11, M 72 − 12, B 59 − 36, I 67 − 32, N 81 − 70, A 13 + 31, T 13 + 7, R 21 + 20. Jadval: 49 89 60 23 35 11 44 20 89 41 35 49 44.",
           ["KOMBINATORIKA", "MATEMATIKA", "KOMBINAT", "INFORMATIKA"],
           ["K 49, O 89, M 60, B 23, I 35, N 11, A 44, T 20, O 89, R 41, I 35, K 49, A 44."], 49,
           "variantlarni tanlashga doir masalalarni", fig=one(49, 3)),
        ch("A yalanglikdan B ga o‘tish yo‘llarini topishda nima muhim?", ["Hamma mumkin bo‘lgan yo‘llarni tartib bilan yozish", "Faqat bitta yo‘lni topish", "Eng uzun yo‘lni tanlash"],
           ["Nostandart masalada barcha variantlar ko‘rib chiqiladi."], 49, "Barcha mumkin bo'lgan", fig=one(49, 2)),
    ])

# 25-mavzu --------------------------------------------------------------
lesson(
    "Ikki amalli masalalar yechish",
    figures=B.figs(50, 51),
    cards=[
        card("Tarkibli masala", "**Ikki amalli** masalada avval yordamchi sonni topamiz, keyin savolga javob beramiz.\n\n"
             "Yashil tugma — 14 ta, ko‘k — 6 ta ko‘p: ko‘k $14 + 6 = 20$, jami $14 + 20 = 34$.",
             50, "tarkibli masalalar", figs=[one(50, 1), one(50, 3)]),
        card("Qavsli ifodalar", "$4 + (15 - 10) = 4 + 5 = 9$.\n\n$17 - (6 + 4) = 17 - 10 = 7$.",
             50, "murakkab ifodalar", figs=[one(50, 2)]),
    ],
    examples=[
        ex("Qo‘g‘irchoq ko‘ylaklari",
           "Lola qo‘g‘irchog‘iga 12 ta, Komila undan 2 ta ko‘p ko‘ylak tikdi. Jami nechta ko‘ylak?",
           ["Komila: $12 + 2 = 14$.", "Jami: $12 + 14 = 26$."], "26 ta", 50,
           "Lola qo‘g‘irchog‘iga 12 ta, Komila esa undan 2 ta ko‘p"),
    ],
    qs=[
        num("Qizlar 14 ta shakl yasadi, o‘g‘il bolalar 2 ta ko‘p. Jami nechta shakl?", "30",
            ["O‘g‘il bolalar: $14 + 2 = 16$.", "Jami: $14 + 16 = 30$."], 51, "Agar qizlar 14 ta shakl yasagan"),
        num("$40 + (65 - 25) = ?$", "80", ["$65 - 25 = 40$.", "$40 + 40 = 80$."], 50, "murakkab ifodalar", fig=one(50, 2)),
        num("Ipga qiymati 13 va 15 bo‘lgan tugmalar tiziladi: 14 − 2, 6 + 7, 9 + 6, 66 − 53, 88 − 73, 8 + 7, 47 − 34, 45 − 30, 8 + 5, 13 + 3. Nechta tugma ipga tizilmaydi?", "2",
            ["$14 - 2 = 12$ va $13 + 3 = 16$ — 13 ham, 15 ham emas.", "2 ta tugma qoladi."], 51,
            "Nechta tugma ipga tizilmagan", fig=one(51, 1)),
        num("Malikaning 3 xil lentasi bor. Ikkitasini necha usulda tanlaydi?", "3",
            ["1-2, 1-3, 2-3.", "3 ta usul."], 51, "Malikaning har xil rangdagi 3 ta lentasi bor", fig=one(51, 2)),
        ch("$24 + 5 \\;?\\; 23 + 6$", EQ, ["$24 + 5 = 29$.", "$23 + 6 = 29$."], 51, "7. Taqqoslang.", fig=one(51, 3)),
        ch("$16 - 4 \\;?\\; 16 + 4$", LT, ["$12 < 20$."], 51, "7. Taqqoslang.", fig=one(51, 3)),
    ])

# 26-mavzu --------------------------------------------------------------
lesson(
    "Murakkab masalalar: ketma-ketliklar",
    figures=B.figs(52, 53),
    cards=[
        card("Hafta kunlari", "Hafta kunlari tartibi: dushanba, seshanba, chorshanba, payshanba, juma, shanba, yakshanba.",
             52, "To‘g‘ri ketma-ketlik tuzing", figs=[one(52, 2), one(52, 3)]),
        card("Ketma-ketlik qonuniyati", "Ketma-ketlikda sonlar qanday o‘zgarishini topamiz.\n\n"
             "2, 4, 3, 5, 4, 6, … — navbat bilan $+2$ va $-1$: keyingilari 5 va 7.",
             52, "Har bir qatorga keyingi keladigan ikkita sonni", figs=[one(52, 1)]),
    ],
    examples=[
        ex("Lolaning tug‘ilgan kuni",
           "Kecha Lolaning tug‘ilgan kuni bo‘ldi. Ertaga juma. Tug‘ilgan kuni haftaning qaysi kuni bo‘lgan?",
           ["Ertaga juma — bugun payshanba.", "Kecha — chorshanba."], "Chorshanba", 52,
           "Kecha Lolaning tug‘ilgan kuni bo‘ldi. Ertaga juma", fig=one(52, 3)),
    ],
    qs=[
        num("Madinada 24 ta, Azizada 2 ta kam kitob bor. Ikkalasida jami nechta?", "46",
            ["Azizada: $24 - 2 = 22$.", "Jami: $24 + 22 = 46$."], 53, "Madinada 24 ta, Azizada esa undan 2 ta kam"),
        num("Aziza 11 ta, Sardor 3 ta ko‘p topishmoq topdi. Jami nechta?", "25",
            ["Sardor: $11 + 3 = 14$.", "Jami: $11 + 14 = 25$."], 53, "Aziza 11 ta, Sardor esa undan 3 ta ko‘p"),
        num("20, 21, 31, 32, 42, … Keyingi son qaysi?", "43",
            ["Navbat bilan $+1$ va $+10$.", "$42 + 1 = 43$."], 53, "Ketma-ketliklarni daftaringizga"),
        ch("Muzqaymoq, somsa, shokolad: 5, 10, 12 ming so‘m. Shokolad muzqaymoqdan qimmat, somsadan arzon. Shokolad necha pul?",
           ["10 ming", "5 ming", "12 ming"],
           ["Shokolad o‘rtadagi narx bo‘ladi.", "Muzqaymoq 5, shokolad 10, somsa 12 ming."], 52,
           "Agar shokolad muzqaymoqdan qimmat, biroq somsadan arzon"),
        ch("$10 \\;\\square\\; 5 \\;\\square\\; 3 = 8$ — kataklarga qaysi belgilar?", ["$-$ va $+$", "$+$ va $-$", "$-$ va $-$", "$+$ va $+$"],
           ["$10 - 5 = 5$, $5 + 3 = 8$."], 53, "To‘g‘ri tenglik hosil bo‘lishi uchun kataklarga", fig=one(53, 1)),
        ch("50, 90, 40, 80, 30, … Keyingi son qaysi?", ["70", "20", "60", "40"],
           ["Navbat bilan $+40$ va $-50$.", "$30 + 40 = 70$."], 53, "Ketma-ketliklarni daftaringizga"),
    ])

finish()
