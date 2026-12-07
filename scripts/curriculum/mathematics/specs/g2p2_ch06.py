"""Matematika 2-sinf, 2-qism: Mantiqiy masalalar (1-32-topshiriqlar), 34-36-darslar. PDF 71-77."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 2)
one = B.one

start("math-uz-g2-p2", 6, "Mantiqiy masalalar",
      "grade2/g2p2-ch06-mantiqiy-masalalar.json", first=34)

# 1-11-topshiriqlar ----------------------------------------------------
lesson(
    "Mantiqiy masalalar: sonlar va raqamlar",
    figures=B.figs(71, 72),
    cards=[
        card("Diqqat bilan qarang",
             "Mantiqiy masalada shoshilmaymiz: shartni oxirigacha o‘qiymiz, rasmga diqqat bilan qaraymiz va javobni tekshiramiz.\n\n"
             "Rasmda 1 dan 15 gacha sonlarni tartib bilan toping.",
             71, "Rasmda 1 dan 15 gacha bo‘lgan sonlarni tartib bilan toping.", figs=[one(71, 1)]),
        card("So‘zana va kiyim",
             "Kiyim yaratishda avval matodan alohida qismlar kesiladi, so‘ngra ular bir-biriga tikiladi.",
             72, "Kiyim yaratishda avval", figs=[one(72, 1), one(72, 2)]),
    ],
    examples=[
        ex("Ikki yil necha kun?",
           "So‘zana uslubidagi bitta choyshab ikki yil ishlashni talab etadi. Bu necha kun? (Yilda 365 kun.)",
           ["Bir yil — $365$ kun.", "$365 + 365 = 730$."],
           "730 kun", 72, "bitta choyshab ikki yil ishlashni talab etadi"),
    ],
    qs=[
        num("Rasmdagi avtomobil raqamlarida 0 dan 9 gacha qaysi raqam ishlatilmagan?", "6",
            ["Uchraydi: $0, 1, 2, 3, 4, 5, 7, 8, 9$.", "Faqat $6$ yo‘q."], 71, "Ushbu nomerlarda qaysi raqam ishlatilmaydi?", fig=one(71, 2)),
        ch("Haydovchi oynada rasmdagi raqamni ko‘rdi. Mashinaning raqami aslida qanday?",
           ["10 F 880 VA", "01 AV 088 F", "10 A 088 VF"],
           ["Oynada o‘ng va chap almashadi.", "O‘ngdan chapga o‘qiymiz: $10$, F, $880$, VA."],
           71, "Ushbu mashinaning raqami aslida qanday?", fig=one(71, 3)),
        ch("Ikki xil raqamli son, ikkinchi raqami birinchisidan katta. Son o‘qilganda ikkala so‘z bir xil harf bilan boshlanadi. Bu qaysi son?",
           ["27", "25", "38"],
           ["$27$ — “yigirma yetti”: ikkalasi Y bilan.", "$25$ — “yigirma besh”, $38$ — “o‘ttiz sakkiz”."],
           71, "ikkala so‘z bir xil harf bilan boshlanadi"),
        num("Qatorni davom ettiring: 1, 2, 4, 7, 11, 16, 22, 29, …", "37",
            ["Farqlar: $1, 2, 3, 4, 5, 6, 7$.", "Keyingi farq $8$: $29 + 8 = 37$."], 71, "1, 2, 4, 7, 11, 16, 22, 29"),
        num("3 o‘nlik 3 birlikdan qanchaga katta?", "27",
            ["$3$ o‘nlik $= 30$.", "$30 - 3 = 27$."], 72, "3 o‘nlik 3 birlikdan qanchaga katta?"),
        num("5 birlik 7 o‘nlikdan nechta birlik kichik?", "65",
            ["$7$ o‘nlik $= 70$.", "$70 - 5 = 65$."], 72, "5 birlik 7 o‘nlikdan nechta birlik kichik?"),
        num("3 yuzlik 10 o‘nlikdan qanchaga katta?", "200",
            ["$3$ yuzlik $= 300$, $10$ o‘nlik $= 100$.", "$300 - 100 = 200$."], 72, "3 yuzlik 10 o‘nlikdan qanchaga katta?"),
        ch("Otasi onasidan keyin, qizi onasidan oldin, o‘g‘li esa singlisidan oldin keladi. Ular qanday tartibda kelishadi?",
           ["O‘g‘li, qizi, onasi, otasi", "Qizi, o‘g‘li, onasi, otasi", "Onasi, otasi, qizi, o‘g‘li"],
           ["Qizi onasidan oldin, otasi onasidan keyin: qizi, onasi, otasi.", "O‘g‘li singlisidan oldin — eng birinchi."],
           72, "Otasi ishdan onasidan keyin"),
        num("Menyuda kotlet, sosiska va qovurilgan tuxum bor. Garnir: sabzavot, makaron yoki pyure. Nechta turli taom tuzish mumkin?", "9",
            ["Har bir asosiy taomga $3$ xil garnir.", "$3 + 3 + 3 = 9$."], 72, "Maktab o‘quvchisi ushbu to‘plamdan qancha turli xil taomlar"),
        ch("Jamoa uch o‘yinda 3 ta gol urdi va 1 ta gol o‘tkazdi: bitta g‘alaba, bitta durang, bitta mag‘lubiyat. Hisoblar qanday?",
           ["3:0, 0:0, 0:1", "2:0, 1:1, 0:1", "3:1, 0:0, 0:0"],
           ["Mag‘lubiyatda kamida $1$ gol o‘tkazilgan — bu yagona gol: $0:1$.", "Durangda gol o‘tkazilmagan: $0:0$.",
            "Hamma $3$ gol g‘alabada: $3:0$."],
           72, "Futbol jamoasi uchta o‘yin o‘tkazdi."),
    ])

# 12-21-topshiriqlar ---------------------------------------------------
lesson(
    "Mantiqiy masalalar: tarozi, saf va xarita",
    figures=B.figs(73, 74),
    cards=[
        card("Kitoblar va bog‘ maketi",
             "Kitoblar qanday ketma-ketlikda qo‘yilganini toping. Bog‘ maketining detallarini rejaga moslab joylang.",
             73, "Kitoblar qanday ketma-ketlikda joylashtirilgan?", figs=[one(73, 3), one(74, 1)]),
        card("Kapalak qurti",
             "Lola qurtni boshidan dumigacha o‘lchab 6 cm 5 mm, Aziza dumidan boshigacha o‘lchab 9 cm 7 mm oldi. "
             "Tirik qurt harakatlanib cho‘ziladi va qisqaradi — shuning uchun natijalar har xil chiqdi.",
             74, "Lola kapalak qurtining uzunligini boshidan", figs=[one(74, 3)]),
        card("Algoritm bo‘yicha chizamiz",
             "Daftarga kesmalarni chizing (1 qadam — 1 katak): 7 →, 4 ↓, 2 ←, 2 ↑, 3 ←, 2 ↓, 2 ←, 4 ↑. "
             "Xaritalarda maktab shu belgi bilan ko‘rsatiladi.",
             74, "Daftaringizga algoritm bo‘yicha kesmalarni chizing"),
    ],
    examples=[
        ex("Safda nechta o‘quvchi?",
           "Safda Axrorning chap tomonida 18 nafar, o‘ng tomonida 8 nafar o‘quvchi bor. Sinfda necha o‘quvchi bor?",
           ["Chapdagilar va o‘ngdagilar: $18 + 8 = 26$.", "Axrorning o‘zini ham qo‘shamiz: $26 + 1 = 27$."],
           "27 nafar", 73, "Axrorning chap tomonida 18 nafar o‘quvchi"),
    ],
    qs=[
        ch("Rasmdagi sofitlar ma’lum tartibda yonadi. Keyingi qaysi sofit yonadi?", ["To‘q ko‘k", "Yashil", "Och binafsha"],
           ["Tartib: to‘q ko‘k, och binafsha, yashil, och binafsha — keyin yana takrorlanadi.",
            "Sakkizinchisi och binafsha, keyingisi to‘q ko‘k."],
           73, "Keyin qaysi sofit yonishini o‘ylab toping", fig=one(73, 1)),
        num("Fermerda 15 ta qo‘y bor edi. U to‘qqiztadan tashqari barchasini sotdi. Nechta qo‘y qoldi?", "9",
            ["“To‘qqiztadan tashqari” — $9$ tasini sotmadi.", "$9$ ta qo‘y qoldi."], 73, "U to‘qqiztadan tashqari barchasini sotdi."),
        ch("Pallali tarozi va 2 kg, 3 kg, 5 kg toshlar bor. 1 kg shakarni qanday tortish mumkin?",
           ["Bir pallaga 3 kg tosh, ikkinchisiga 2 kg tosh va shakar", "Bir pallaga 5 kg tosh, ikkinchisiga shakar",
            "Bir pallaga 2 kg tosh, ikkinchisiga shakar"],
           ["$3 = 2 + 1$.", "Shakar $1$ kg bo‘lsa, pallalar teng."], 73, "massasi 2 kg, 3 kg va 5 kg bo‘lgan tarozi toshlari bor", fig=one(73, 2)),
        ch("Shu toshlar bilan 4 kg shakarni qanday tortish mumkin?",
           ["Bir pallaga 5 kg va 2 kg tosh, ikkinchisiga 3 kg tosh va shakar", "Bir pallaga 5 kg tosh, ikkinchisiga shakar",
            "Bir pallaga 3 kg va 2 kg tosh, ikkinchisiga shakar"],
           ["$5 + 2 = 7$.", "$7 = 3 + 4$ — shakar $4$ kg."], 73, "massasi 2 kg, 3 kg va 5 kg bo‘lgan tarozi toshlari bor", fig=one(73, 2)),
        ch("Shu toshlar bilan 6 kg shakarni qanday tortish mumkin?",
           ["Bir pallaga 5 kg va 3 kg tosh, ikkinchisiga 2 kg tosh va shakar", "Bir pallaga 5 kg va 2 kg tosh, ikkinchisiga shakar",
            "Bir pallaga 3 kg va 2 kg tosh, ikkinchisiga shakar"],
           ["$5 + 3 = 8$.", "$8 = 2 + 6$ — shakar $6$ kg."], 73, "massasi 2 kg, 3 kg va 5 kg bo‘lgan tarozi toshlari bor", fig=one(73, 2)),
        num("Rasmdagi sxema bo‘yicha Utaraptorning uzunligi necha metr?", "7",
            ["Butun chiziq $7$ m, unda $7$ ta katak — har biri $1$ m.", "Qizil Utaraptor butun chiziq bo‘ylab: $7$ m."],
            74, "Sxema bo‘yicha dinozavrlarning uzunligini aniqlang.", fig=one(74, 2)),
        num("Rasmdagi sxema bo‘yicha Velotsiraptorning uzunligi necha metr?", "2",
            ["Har bir katak $1$ m.", "Ko‘k Velotsiraptor $2$ ta katakni egallaydi: $2$ m."],
            74, "Sxema bo‘yicha dinozavrlarning uzunligini aniqlang.", fig=one(74, 2)),
        ch("1, 7 va 9 raqamlari toshga, daraxtga va kulbaga yashirilgan. 1 toshda emas, 9 toshda ham, kulbada ham emas. 9 qayerda?",
           ["Daraxtda", "Toshda", "Kulbada"],
           ["$9$ toshda ham, kulbada ham emas.", "Demak $9$ — daraxtda."], 74, "1 raqami toshga yashirilmagan"),
        num("Rasmdagi xaritada strelkalar toshdan daraxtga, keyin kulbaga boradi. Raqamlarni shu tartibda yozing: qaroqchilar nechta tanga yashirgan?", "791",
            ["Daraxtda $9$, $1$ toshda emas — demak kulbada $1$, toshda $7$.", "Tosh, daraxt, kulba: $7, 9, 1$.", "$791$ ta tanga."],
            74, "Qaroqchilar nechta tanga yashirganlar?", fig=one(74, 4)),
    ])

# 22-32-topshiriqlar ---------------------------------------------------
lesson(
    "Mantiqiy masalalar: boshqotirmalar va soatlar",
    figures=B.figs(75, 76, 77),
    cards=[
        card("Tarozi va kubiklar",
             "Kubiklarning massalari bir xil. Tarozi muvozanatda bo‘lishi uchun ikkinchi pallaga shuncha kubikli shakl qo‘yiladi.",
             75, "Kubiklarning massalari bir xil.", figs=[one(75, 1)]),
        card("Lampa yonadimi?",
             "Simlarni barmoq bilan kuzatib boring: lampa vilkasi rozetkaga, rozetka esa tarmoqqa ulanganmi?",
             75, "Agar lampa yoqilsa, u yonadimi, aniqlang.", figs=[one(75, 2)]),
        card("Qonuniyatni toping",
             "Notalar, shakllar va yulduzchalarda qonuniyat yashiringan. Diqqat bilan qarang va davom ettiring.",
             76, "Ushbu yozuvdagi qonuniyatni aniqlang", figs=[one(76, 3), one(76, 4), one(77, 3)]),
    ],
    examples=[
        ex("Qum soatlari bilan 4 minut",
           "3 minutlik va 7 minutlik qum soatlari bor. Roppa-rosa 4 minutni qanday o‘lchash mumkin?",
           ["Ikkala soatni bir vaqtda ag‘daramiz.", "3 minutlik soat tugaganda, 7 minutlikda $7 - 3 = 4$ minut qoladi.",
            "Shu paytdan 7 minutlik tugaguncha — roppa-rosa $4$ minut."],
           "7 − 3 = 4 minut", 77, "roppa-rosa 4 minutni qanday hisoblash mumkin?", fig=one(77, 1)),
    ],
    qs=[
        ch("Uchta ko‘zada suv, sut va sharbat bor. Suvli ko‘za markazda emas, sutli ko‘za suvli ko‘zaning chap tomonida. Suvli ko‘za qayerda?",
           ["O‘ng chetda", "Markazda", "Chap chetda"],
           ["Suv markazda emas.", "Suv chap chetda bo‘lsa, sut undan chapda turolmaydi.", "Demak suv — o‘ng chetda."],
           75, "suvli ko‘za stol markazida bo‘lmasa"),
        num("Rasmdagi 1, 2, 3, 4, 5, 6, 7 kg namunalarni 4 ta ryukzakka teng qilib joylashtiring. Har bir ryukzak necha kg bo‘ladi?", "7",
            ["Jami: $1 + 2 + 3 + 4 + 5 + 6 + 7 = 28$ kg.", "$28 = 7 + 7 + 7 + 7$.", "Har biri $7$ kg: $7$; $6 + 1$; $5 + 2$; $4 + 3$."],
            75, "ryukzaklar vazni teng bo‘ladigan qilib", fig=one(75, 3)),
        ch("6 kg namuna qaysi namuna bilan bitta ryukzakka tushadi?", ["1 kg", "2 kg", "3 kg"],
           ["Har bir ryukzak $7$ kg.", "$7 - 6 = 1$ kg."], 75, "ryukzaklar vazni teng bo‘ladigan qilib", fig=one(75, 3)),
        num("Rasmda: ikkita raketa − 2 = 8. Bitta raketa nechaga teng?", "5",
            ["Ikkita raketa $= 8 + 2 = 10$.", "Bitta raketa $= 5$."], 76, "Rasmlar ortiga qanday sonlar yashiringan?", fig=one(76, 1)),
        num("Rasmda: raketa 5 ga, bitta doiracha 4 ga teng. Uchta doirachali raketa nechaga teng?", "17",
            ["Uchta doiracha: $4 + 4 + 4 = 12$.", "$5 + 12 = 17$."], 76, "Rasmlar ortiga qanday sonlar yashiringan?", fig=one(76, 1)),
        num("Rasmda: ikkita ekran = 24. Bitta ekran nechaga teng?", "12",
            ["$24 = 12 + 12$."], 76, "Rasmlar ortiga qanday sonlar yashiringan?", fig=one(76, 2)),
        num("Rasmda: sichqoncha + 5 = 7, klaviatura + sichqoncha = 11. Klaviatura nechaga teng?", "9",
            ["Sichqoncha $= 7 - 5 = 2$.", "Klaviatura $= 11 - 2 = 9$."], 76, "Rasmlar ortiga qanday sonlar yashiringan?", fig=one(76, 2)),
        ch("Poyezd Toshkentdan Samarqandga 2 soat 8 minut, qaytishda 128 minut yuradi. Nima uchun?",
           ["Vaqt bir xil: 2 soat 8 minut = 128 minut", "Qaytishda poyezd tezroq yuradi", "Borishda poyezd tezroq yuradi"],
           ["$2$ soat $= 120$ minut.", "$120 + 8 = 128$ minut — vaqt bir xil."], 77, "Samarqanddan Toshkentga esa 128 minut"),
        ch("Rasmda soat oynada aks etgan. Soat aslida nechani ko‘rsatyapti?", ["9:25", "2:35", "3:25"],
           ["Oynada o‘ng va chap almashadi: o‘ngda $9$, chapda $3$ ko‘rinyapti.", "Uzun mil aslida $5$ da — $25$ minut.",
            "Qisqa mil aslida $9$ dan o‘tgan: $9{:}25$."],
           77, "Oynada aks etgan soat nechani ko‘rsatayapti?", fig=one(77, 2)),
    ])

finish()
