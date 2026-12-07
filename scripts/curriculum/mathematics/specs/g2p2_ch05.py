"""Matematika 2-sinf, 2-qism: kitobdagi 69-72-mavzular va yakuniy dars, 29-33-darslar. PDF 61-70."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 2)
one = B.one

start("math-uz-g2-p2", 5, "Vaqt: soat va minut",
      "grade2/g2p2-ch05-soat-minut.json", first=29)

# 69-mavzu -------------------------------------------------------------
lesson(
    "Soat va minut: milli soatlar",
    figures=B.figs(61, 62),
    cards=[
        card("Soat mili va minut mili",
             "Qisqa mil — soat mili, uning sonlari doira ichida.\n\n"
             "Uzun mil — minut mili, uning sonlari doira tashqarisida: 5, 10, 15, … 60.",
             61, "Unga tegishli sonlar doira ichida ko‘rsatilgan", figs=[one(61, 2)]),
        card("1 soat = 60 minut",
             "Minut mili 60 minutda to‘liq aylanadi. Bu vaqtda soat mili 1 bo‘linmaga siljiydi.\n\n"
             "$1$ soat $= 60$ minut, $1$ h $= 60$ min.",
             61, "Minut mili 60 minutda to‘liq aylanadi."),
        card("Vaqtni qanday aytamiz",
             "Avval soat mili bo‘yicha necha to‘liq soat o‘tganini, keyin minut mili bo‘yicha necha minut o‘tganini aniqlaymiz.\n\n"
             "“Soat 6 dan 20 minut o‘tdi” — $6$ h $20$ min yoki $6{:}20$ deb yoziladi.",
             62, "Soat 6 dan 20 minut o‘tdi deyiladi.", figs=[one(62, 1)]),
    ],
    examples=[
        ex("Soat necha?",
           "Rasmdagi soatda qisqa mil 2 da, uzun mil 12 da. Soat necha?",
           ["Qisqa mil — soat mili, u $2$ ni ko‘rsatyapti.", "Uzun mil $12$ da — $0$ minut.", "Soat $2{:}00$."],
           "Soat 2", 61, "Hozir soat necha?", fig=one(61, 2)),
    ],
    qs=[
        num("Rasmda: uchta soatning yig‘indisi 9, bitta soat va ikkita ryukzak yig‘indisi 11. Bitta ryukzak nechaga teng?", "4",
            ["$3$ ta soat $= 9$, demak bitta soat $= 3$.", "$3 + 2$ ta ryukzak $= 11$, ikkita ryukzak $= 8$.",
             "Bitta ryukzak $= 4$. Tekshirish: $4 + 1 = 3 + 2$."],
            61, "Mil (strelka)li soatlar", fig=one(61, 1)),
        ch("Rasmdagi uchinchi soat soat nechani ko‘rsatyapti?", ["3:00", "9:00", "12:15"],
           ["Soat mili $3$ da, minut mili $12$ da.", "Soat $3{:}00$."], 61, "Bu soatlarda soat nechani ko‘rsatyapti?", fig=one(61, 3)),
        num("Rasmdagi birinchi soatda minut mili necha minutni ko‘rsatyapti?", "15",
            ["Uzun qizil mil $3$ da.", "Beshtalab sanaymiz: $5, 10, 15$."], 61, "Minut mili necha minutni ko‘rsatyapti?", fig=one(61, 4)),
        num("Rasmdagi to‘rtinchi soatda minut mili necha minutni ko‘rsatyapti?", "25",
            ["Uzun qizil mil $5$ da.", "Beshtalab: $5, 10, 15, 20, 25$."], 61, "Minut mili necha minutni ko‘rsatyapti?", fig=one(61, 4)),
        ch("Rasmdagi ikkinchi soat qanday vaqtni ko‘rsatyapti?", ["7:50", "10:35", "8:50"],
           ["Minut mili $10$ da — $50$ minut.", "Soat mili $7$ dan o‘tib, $8$ ga yaqinlashgan.", "$7{:}50$."],
           62, "Soatlar qanday vaqtni ko‘rsatyapti?", fig=one(62, 2)),
        ch("Rasmdagi beshinchi soat qanday vaqtni ko‘rsatyapti?", ["2:55", "11:15", "3:55"],
           ["Minut mili $11$ da — $55$ minut.", "Soat mili hali $3$ ga yetmagan.", "$2{:}55$."],
           62, "Soatlar qanday vaqtni ko‘rsatyapti?", fig=one(62, 2)),
        num("Rasmdagi sonli nurda Lola maktabda bo‘lgan vaqt belgilangan. Lola maktabda necha soat bo‘ladi?", "5",
            ["Belgi $9$ dan boshlanadi — soat $9$ da keladi.", "$14$ da tugaydi — soat $14$ da qaytadi.", "$14 - 9 = 5$ soat."],
            62, "Lola sonli nurni chizdi", fig=one(62, 3)),
        ch("Rasmdagi uchinchi soat qaysi vaqtni ko‘rsatyapti?", ["11:40", "8:55", "12:40"],
           ["Minut mili $8$ da — $40$ minut.", "Soat mili $12$ ga yetmagan.", "$11{:}40$."],
           62, "Soatlar qaysi vaqtni ko‘rsatayotganini yozing.", fig=one(62, 4)),
        num("Momaqaymoq soat 6 da ochilib, 17 da yopiladi. Namatak soat 5 da ochilib, 19 da yopiladi. "
            "Namatak necha soat uzoqroq ochiq turadi?", "3",
            ["Momaqaymoq: $17 - 6 = 11$ soat.", "Namatak: $19 - 5 = 14$ soat.", "$14 - 11 = 3$ soat."],
            62, "Momaqaymoq soat 6 da ochiladi"),
        num("Minut mili to‘liq bir marta aylansa, necha minut o‘tadi?", "60",
            ["Minut mili $60$ minutda to‘liq aylanadi."], 61, "Minut mili 60 minutda to‘liq aylanadi."),
    ])

# 70-mavzu -------------------------------------------------------------
lesson(
    "Soatlar va minutlar ishtirok etgan ifodalar: soat turlari",
    figures=B.figs(63, 64),
    cards=[
        card("Vaqtlarni qo‘shamiz va ayiramiz",
             "Soatni soatga, minutni minutga qo‘shamiz yoki ayiramiz.\n\n"
             "$1$ h $40$ min $+ 2$ h $10$ min $= 3$ h $50$ min.\n\n"
             "$8$ h $55$ min $- 3$ h $45$ min $= 5$ h $10$ min.",
             63, "Vaqlartni qo‘shish va ayirish mumkin."),
        card("Suv soati",
             "Suv soati vaqtni suv bilan o‘lchaydi: katta idishdan suv sekin to‘kilib, navbatdagi bo‘linmani ochadi.",
             64, "Suv soati vaqtni suv bilan o‘lchaydi.", figs=[one(64, 1)]),
    ],
    examples=[
        ex("Olimpiada qancha davom etdi?",
           "Olimpiada soat 9:00 da boshlanib, 11:00 da tugadi. U qancha davom etdi?",
           ["Sonli nurda $9$ dan $11$ gacha sanaymiz.", "$11 - 9 = 2$."],
           "2 soat", 63, "Olimpiada qancha vaqt davom etdi?", fig=one(63, 2)),
    ],
    qs=[
        ch("Rasmdagi kubga yuqoridan qarasak, qaysi kvadrat ko‘rinadi?",
           ["Pushti kvadrat, burchagida sariq kvadrat", "Ko‘k kvadrat, burchagida sariq kvadrat",
            "Yashil kvadrat, burchagida pushti kvadrat"],
           ["Kubning ustki yuzi pushti.", "Kesilgan burchakning tagi sariq.", "Yuqoridan: pushti kvadrat, burchagida sariq."],
           63, "Yuqoridan ko‘rinishi toping.", fig=one(63, 1)),
        ch("Hisoblang: 4 h 20 min + 3 h 30 min", ["7 h 50 min", "7 h 10 min", "8 h 50 min"],
           ["Soatlar: $4 + 3 = 7$.", "Minutlar: $20 + 30 = 50$."], 63, "4 h 20 min + 3 h 30 min"),
        ch("Hisoblang: 6 h 43 min − 2 h 28 min", ["4 h 15 min", "4 h 25 min", "3 h 15 min"],
           ["Soatlar: $6 - 2 = 4$.", "Minutlar: $43 - 28 = 15$."], 63, "6 h 43 min - 2 h 28 min"),
        ch("45 min + 25 min ni soat va minutlarga aylantiring.", ["1 h 10 min", "1 h 20 min", "70 h"],
           ["$45 + 25 = 70$ minut.", "$70 = 60 + 10$, ya’ni $1$ h $10$ min."], 63, "Hisoblang, soat va minutlarga aylantiring."),
        ch("Rasmdagi soat Karimning uydan chiqqan vaqtini ko‘rsatadi. Yo‘lga 25 minut ketadi, darslar 8:00 da boshlanadi. "
           "Karim ulguradimi?",
           ["Ha, 7:55 da yetib keladi", "Yo‘q, 8:05 da yetib keladi", "Yo‘q, 8:25 da yetib keladi"],
           ["Soat $7{:}30$ ni ko‘rsatyapti.", "$7{:}30 + 25$ min $= 7{:}55$.", "$7{:}55$ — darsdan oldin."],
           63, "Maktabga yetib borish uchun 25 minut vaqt ketadi.", fig=one(63, 3)),
        num("Suv soatidagi suv 12 soatda to‘liq to‘kiladi. Hozir 3 soat o‘tdi. Qolgan vaqt o‘tgan vaqtdan necha soat ko‘p?", "6",
            ["Qolgan vaqt: $12 - 3 = 9$ soat.", "$9 - 3 = 6$ soat."], 64, "Hozir 3 soat o‘tganligini ko‘rsatmoqda."),
        ch("Birinchi smena 8:30 dan 14:45 gacha, ikkinchi smena 15:20 dan 21:50 gacha ishlaydi. Qaysi smena uzoqroq ishlaydi?",
           ["Ikkinchi smena, 15 minut ko‘proq", "Birinchi smena, 15 minut ko‘proq", "Ikkalasi teng"],
           ["Birinchi: $14{:}45 - 8{:}30 = 6$ h $15$ min.", "Ikkinchi: $21{:}50 - 15{:}20 = 6$ h $30$ min.",
            "Ikkinchisi $15$ minut uzoqroq."],
           64, "Birinchi smena soat 8:30 dan 14:45 gacha ishlaydi."),
        ch("Rasmdagi misollarni yeching. 655, 900, 204, 717, 58 sonlari qaysi so‘zni beradi?", ["HAYOT", "HOYAT", "TAYOH"],
           ["H: $655 + 0 = 655$, A: $200 + 300 + 400 = 900$.", "Y: $345 - 141 = 204$, O: $817 - 100 = 717$.",
            "T: $35 + (12 + 11) = 58$.", "H A Y O T."],
           64, "suv soati tufayli qanday mashhur ibora", fig=one(64, 2)),
        num("Rasmdagi misol: $370 + (520 - 170)$ ni hisoblang.", "720",
            ["$520 - 170 = 350$.", "$370 + 350 = 720$."], 64, "suv soati tufayli qanday mashhur ibora", fig=one(64, 2)),
        ch("Hozir soat 11:40. Rasmdagi milli soat qanday yuryapti?", ["5 minut oldinda", "5 minut orqada", "To‘g‘ri"],
           ["Milli soat $11{:}45$ ni ko‘rsatyapti.", "$11{:}45 - 11{:}40 = 5$ minut — oldinda."],
           64, "elektron soat va milli soat to‘g‘ri yurayotganmi", fig=one(64, 3)),
    ])

# 71-mavzu -------------------------------------------------------------
lesson(
    "Vaqtlarni qo‘shish va ayirish: vaqtni his qilish",
    figures=B.figs(65, 66),
    cards=[
        card("1 soat = 60 minut ni unutmang",
             "Minutlar $60$ dan oshsa, $60$ minutni $1$ soatga aylantiramiz:\n\n"
             "$1$ h $50$ min $+ 2$ h $40$ min $= 3$ h $90$ min $= 4$ h $30$ min.\n\n"
             "Minut yetmasa, $1$ soatni $60$ minutga aylantiramiz:\n\n"
             "$7$ h $20$ min $- 3$ h $50$ min $= 6$ h $80$ min $- 3$ h $50$ min $= 3$ h $30$ min.",
             65, "Vaqtlarni qo‘shish va ayirishda 1 soat = 60 minut"),
        card("Maydonni qismlar bilan to‘ldiring",
             "Rangli qismlarni maydonga joylab ko‘ring.",
             65, "aqtni his qilish", figs=[one(65, 1)]),
    ],
    examples=[
        ex("Aziz qancha uxlaydi?",
           "Aziz kechqurun soat 9 da yotib, ertalab soat 7 da turadi. U qancha uxlaydi?",
           ["Soat $9$ dan $12$ gacha — $3$ soat.", "Soat $12$ dan $7$ gacha — $7$ soat.", "$3 + 7 = 10$ soat."],
           "10 soat", 65, "Aziz har kuni kechqurun soat 9 da", fig=one(65, 2)),
    ],
    qs=[
        ch("Aziz 10 soat uxlaydi. 2-sinf o‘quvchisi 10–11 soat uxlashi kerak. Uyqu yetarlimi?",
           ["Ha, yetarli", "Yo‘q, 1 soat kam", "Yo‘q, 2 soat kam"],
           ["$10$ soat — kerakli $10$–$11$ soat ichida."], 65, "uxlash uchun vaqt yetarlimi?"),
        ch("Nonushta 7:30 da, tushlik 13:00 da. Orada qancha vaqt o‘tadi?", ["5 h 30 min", "6 h 30 min", "5 h"],
           ["$7{:}30$ dan $12{:}30$ gacha — $5$ soat.", "$12{:}30$ dan $13{:}00$ gacha — $30$ minut."],
           65, "Azizning ertalabki nonushtasi 7:30 da"),
        ch("Hisoblang: 2 h 30 min + 2 h 40 min", ["5 h 10 min", "4 h 10 min", "5 h 70 min"],
           ["$2 + 2 = 4$ soat, $30 + 40 = 70$ minut.", "$70$ min $= 1$ h $10$ min.", "$5$ h $10$ min."],
           65, "2 h 30 min + 2 h 40 min"),
        ch("Hisoblang: 9 h 23 min − 3 h 47 min", ["5 h 36 min", "6 h 24 min", "6 h 36 min"],
           ["$23$ dan $47$ ayirib bo‘lmaydi: $9$ h $23$ min $= 8$ h $83$ min.", "$83 - 47 = 36$, $8 - 3 = 5$."],
           65, "9 h 23 min - 3 h 47 min"),
        num("Hozir soat 15:45. Lola mashg‘ulotga 17:20 da borishi kerak. U necha minut kitob o‘qiy oladi?", "95",
            ["$15{:}45$ dan $16{:}45$ gacha — $60$ minut.", "$16{:}45$ dan $17{:}20$ gacha — $35$ minut.", "$60 + 35 = 95$ minut."],
            65, "hozir soat 15:45 bo‘lsa"),
        ch("Baxtiyorning soati 15 minut orqada. Maktabga kirganda soati 8:20 ni ko‘rsatdi. Darslar 8:30 da. Kechikdimi?",
           ["Ha, 5 minut kechikdi", "Yo‘q, 10 minut oldin keldi", "Yo‘q, aynan vaqtida keldi"],
           ["Haqiqiy vaqt: $8{:}20 + 15$ min $= 8{:}35$.", "$8{:}35$ — darsdan $5$ minut keyin."],
           66, "Baxtiyorning soati 15 minut orqada."),
        ch("Hozir 9:15. Rasmdagi soatlardan qaysi biri to‘g‘ri ko‘rsatyapti?", ["Birinchisi", "Ikkinchisi", "To‘rtinchisi"],
           ["Birinchi: $9{:}15$.", "Ikkinchi: $9{:}25$, uchinchi: $9{:}10$, to‘rtinchi: $8{:}15$.", "To‘g‘risi — birinchisi."],
           66, "soatlardan qaysi biri to‘g‘ri ko‘rsatyapti?", fig=one(66, 1)),
        num("Elektron soat to‘g‘ri to‘rtburchak shaklida: uzunligi 32 cm, kengligi 17 cm kam. Perimetri necha santimetr?", "94",
            ["Kengligi: $32 - 17 = 15$ cm.", "$32 + 15 + 32 + 15 = 94$ cm."], 66, "Ularning uzunligi 32 cm"),
        num("Jasur poyezdda 12:43 dan 14:18 gacha yurdi. Metroda 48 minut kam, piyoda metrodagidan 32 minut kam yurdi. "
            "Hammasi bo‘lib necha minut ketdi?", "157",
            ["Poyezd: $12{:}43$ dan $14{:}18$ gacha $= 95$ minut.", "Metro: $95 - 48 = 47$ minut.",
             "Piyoda: $47 - 32 = 15$ minut.", "$95 + 47 + 15 = 157$ minut ($2$ h $37$ min)."],
            66, "Jasur uyiga yetib borguncha qancha vaqt ketdi?"),
        num("To‘garak mashg‘uloti 45 minutlik ikkita darsdan va ular orasidagi 10 minutlik tanaffusdan iborat. "
            "Mashg‘ulot necha minut davom etadi?", "100",
            ["$45 + 10 + 45 = 100$ minut ($1$ h $40$ min)."], 66, "To‘garakda mashg‘ulot qancha vaqt davom etadi?"),
    ])

# 72-mavzu -------------------------------------------------------------
lesson(
    "Masalalar yechish: astronomiya",
    figures=B.figs(67, 68),
    cards=[
        card("Yulduzlar turkumlari",
             "Astronomlar osmonni 88 ta yulduzlar turkumiga ajratadilar. Yulduz xaritasida Kassiopeya va Uchburchak turkumlari "
             "siniq chiziq bilan tasvirlangan.",
             67, "Yulduzlar xaritasida Kassiopeya", figs=[one(67, 3), one(68, 2)]),
        card("Uzunlikni taqqoslaymiz",
             "Taqqoslashdan oldin bir xil birlikka o‘tamiz: $1$ m $= 10$ dm $= 100$ cm, $1$ dm $= 10$ cm, $1$ cm $= 10$ mm.\n\n"
             "$4$ m $3$ dm $5$ cm $= 435$ cm $< 4$ m $5$ dm $3$ cm $= 453$ cm.",
             68, "Taqqoslang. 4 m 3 dm 5 cm"),
        card("Quyosh chiqishi",
             "Toshkentda Quyosh turli oylarda turli vaqtda chiqadi: yanvarda kechroq, yozda ertaroq.",
             68, "Quyoshning chiqishi nechada boshlanishini aniqlang", figs=[one(68, 1)]),
    ],
    examples=[
        ex("Yorug‘lik Yupitergacha",
           "Yorug‘lik Quyoshdan Yergacha 8 minutda yetadi, bu Yerdan Yupitergacha ketadigan vaqtdan 35 minut kam. "
           "Yorug‘lik Quyoshdan Yupitergacha necha minutda yetadi?",
           ["Yerdan Yupitergacha: $8 + 35 = 43$ minut.", "Quyoshdan Yupitergacha: $8 + 43 = 51$ minut."],
           "51 minut", 67, "Quyoshdan Yergacha bo‘lgan masofani yorug‘lik 8 minutda"),
    ],
    qs=[
        ch("Rasmdagi tenglamalarni yeching, javoblarni kamayish tartibida joylashtiring. Astronomlarga qaysi asbob yordam beradi?",
           ["TELESKOP", "TELESPOK", "KOSMOS"],
           ["T $618$, E $507$, L $501$, E $425$, S $413$, K $377$, O $289$, P $195$.", "TELESKOP."],
           67, "Qaynday asbob astronomlarga", fig=one(67, 2)),
        num("Noma’lum sonni toping: $934 - \\square = 427$", "507",
            ["$934 - 427 = 507$."], 67, "Ustun ko‘rinishida yeching"),
        num("Noma’lum sonni toping: $\\square - 228 = 149$", "377",
            ["$149 + 228 = 377$."], 67, "Ustun ko‘rinishida yeching"),
        num("Venera yuzasida harorat 467 darajaga yetadi, bu Yerdagi eng yuqori haroratdan 410 daraja ko‘p. "
            "Yerdagi eng yuqori harorat necha daraja?", "57",
            ["$467 - 410 = 57$ daraja."], 67, "Venera yuzasida harorat kunduzi 467 darajaga"),
        ch("88 ta yulduzlar turkumidan 39 tasi qadimgi olimlar asarlarida bayon etilgan. Qaysilari ko‘p: yangilarimi yoki eskilarimi?",
           ["Yangilari, 10 taga ko‘p", "Eskilari, 10 taga ko‘p", "Ikkalasi teng"],
           ["Yangilari: $88 - 39 = 49$.", "$49 - 39 = 10$."], 67, "Astronomlar osmonni 88 ta yulduzlar turkumiga"),
        num("Yuriy Gagarin kosmosda 1 soat 48 minut bo‘lgan. Buni minutlarda ifodalang.", "108",
            ["$1$ soat $= 60$ minut.", "$60 + 48 = 108$ minut."], 68, "Yuriy Gagarin kosmosda 1 soat 48 minut"),
        num("Quyoshdan Urangacha yorug‘lik 2 soat 40 minutda yetadi. Buni minutlarda ifodalang.", "160",
            ["$2$ soat $= 120$ minut.", "$120 + 40 = 160$ minut."], 68, "Quyoshdan Uran sayyorasigacha yorug‘lik 2 soat 40 minutda"),
        ch("Taqqoslang: 34 cm 2 mm … 3 dm 59 mm", ["<", ">", "="],
           ["$34$ cm $2$ mm $= 342$ mm.", "$3$ dm $59$ mm $= 300 + 59 = 359$ mm.", "$342 < 359$."], 68, "Taqqoslang. 4 m 3 dm 5 cm"),
        ch("Rasmga qarang: yanvarda Quyosh soat nechada chiqadi?", ["7:50", "10:40", "8:50"],
           ["Minut mili $10$ da — $50$ minut.", "Soat mili $8$ ga yetmagan.", "$7{:}50$."],
           68, "Quyoshning chiqishi nechada boshlanishini aniqlang", fig=one(68, 1)),
        ch("Hisoblang: 7 m 2 dm 3 cm − 4 m 6 dm 7 cm", ["2 m 5 dm 6 cm", "3 m 4 dm 4 cm", "2 m 6 dm 6 cm"],
           ["$723 - 467 = 256$ cm.", "$256$ cm $= 2$ m $5$ dm $6$ cm."], 68, "7 m 2 dm 3 cm - 4 m 6 dm 7 cm"),
    ])

# Mavzu bo'yicha yakuniy dars -----------------------------------------
lesson(
    "Mavzu bo‘yicha yakuniy dars: men va texnologiyalar",
    figures=B.figs(69, 70),
    cards=[
        card("Butunjahon fan kuni",
             "Butunjahon fan kuni 10 noyabrda nishonlanadi. Shu kuni olimlar va ilm-fan xodimlari tabriklanadi.\n\n"
             "Bu bo‘limda arxitektura, meteorologiya, paleontologiya, biologiya, mexanika, entomologiya, kartografiya, kimyo, "
             "tabiatshunoslik, astronomiya, tibbiyot va geologiya haqida o‘qidik.",
             69, "Butunjahon fan kuni 10 noyabrda nishonlanadi.", figs=[one(69, 1)]),
        card("Uchburchak va olim",
             "Uchburchak tomonlarini o‘lchab, jadvaldan topamiz. Ortiqcha qiymat zamonaviy texnologiyalarga yo‘l ochgan olimning ismini ko‘rsatadi.",
             70, "Ortiqcha qiymatni toping.", figs=[one(70, 1), one(70, 2)]),
    ],
    examples=[
        ex("So‘zlar muallifi",
           "Tenglamalarni yeching, ildizlarni o‘sish tartibida joylashtiring: "
           "A $(k + 78) + 26 = 171$, I $(333 - f) - 225 = 29$, O $b + 228 = 303$, "
           "Y $m - 32 = 307 - 239$, V $358 - y = 288$, N $n + 43 = 766 - 685$.",
           ["A $67$, I $79$, O $75$, Y $100$, V $70$, N $38$.", "O‘sish tartibida: $38, 67, 70, 75, 79, 100$.", "N A V O I Y."],
           "NAVOIY", 69, "Tenglamalarni yeching. Ularning ildizlarini o‘sish tartibida"),
    ],
    qs=[
        num("Tenglamani yeching: $(k + 78) + 26 = 171$", "67",
            ["$k + 78 = 171 - 26 = 145$.", "$k = 145 - 78 = 67$."], 69, "(k + 78) + 26 = 171"),
        num("Tenglamani yeching: $m - 32 = 307 - 239$", "100",
            ["$307 - 239 = 68$.", "$m = 68 + 32 = 100$."], 69, "m - 32 = 307 - 239"),
        ch("Rasmdagi uchburchak tomonlari 2 cm 9 mm, 4 cm 6 mm va 5 cm 6 mm. Jadvaldagi ortiqcha qiymat kimning ismini ko‘rsatadi?",
           ["Al Xorazmiy", "Al Beruniy", "Abu Ali Ibn Sino"],
           ["Uchta qiymat uchburchak tomonlari.", "Ortiqcha qiymat — $7$ cm $3$ mm.", "Uning ostida — Al Xorazmiy."],
           70, "Ortiqcha qiymatni toping.", fig=one(70, 2)),
        ch("Filmlar 11:40, 12:25 va 13:10 da boshlanadi. Rasmdagi soat 12:10 ni ko‘rsatyapti. Hozir qaysi film ketyapti?",
           ["Xavfli hasharotlar haqidagi film", "Dinozavrlar haqidagi film", "Koinot haqidagi film"],
           ["Hasharotlar filmi $11{:}40$ da boshlangan.", "Dinozavrlar filmi hali boshlanmagan ($12{:}25$)."],
           70, "Xavfli hasharotlar haqidagi ilmiy film", fig=one(70, 3)),
        num("$356 + x = 725$. $x$ ni toping.", "369",
            ["$x = 725 - 356 = 369$."], 70, "O‘zingini tekshirib ko‘ring.", fig=one(70, 4)),
        num("$x = 46$ bo‘lsa, $872 - x$ ni toping.", "826",
            ["$872 - 46 = 826$."], 70, "O‘zingini tekshirib ko‘ring.", fig=one(70, 4)),
        num("Uchburchak tomonlari $a = 3$, $b = 4$, $c = 5$. Perimetri $P$ ni toping.", "12",
            ["$P = 3 + 4 + 5 = 12$."], 70, "O‘zingini tekshirib ko‘ring.", fig=one(70, 4)),
        ch("Qaysi biri kattalik emas?", ["Rang", "O‘lcham", "Massa"],
           ["O‘lcham va massani o‘lchash mumkin.", "Rangni son bilan o‘lchab bo‘lmaydi."], 70, "O‘zingini tekshirib ko‘ring.", fig=one(70, 4)),
        ch("Massa birligi qaysi?", ["kg", "h", "l"],
           ["h — vaqt (soat), l — hajm (litr).", "kg — massa."], 70, "O‘zingini tekshirib ko‘ring.", fig=one(70, 4)),
        ch("Rasmdagi jadvalning 8-qatorida shakllar qatori berilgan. Keyingi shakl qanday?", ["Sariq romb", "Yashil doira", "Qizil kvadrat"],
           ["Ranglar navbati: qizil, yashil, sariq.", "Shakllar navbati: romb, kvadrat, doira, oltiburchak.",
            "To‘qqizinchi shakl: sariq romb."],
           70, "O‘zingini tekshirib ko‘ring.", fig=one(70, 4)),
    ])

finish()
