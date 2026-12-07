"""Matematika 2-sinf, 1-qism: kitobdagi 40-41-mavzular va «Amaliy topshiriqlar» (1-26-boshqotirmalar), 41-45-darslar. PDF 85-95."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 1)
one = B.one

start("math-uz-g2-p1", 5, "Amaliy topshiriqlar",
      "grade2/g2p1-ch05-amaliy.json", first=41)

# 40-mavzu -------------------------------------------------------------
lesson(
    "Amaliy topshiriqlar: tenglama va ifoda",
    figures=B.figs(85, 86),
    cards=[
        card("Intellektual marafon", "Bu darsda o‘tilgan mavzularni takrorlaymiz: tenglama, ifoda va masalalar.\n\n"
             "Rasmdagi boshqotirmada uchburchak va doira — noma’lum sonlar.",
             85, "Yondosh mavzu: Intellektual marafon", figs=[one(85, 1)]),
        card("Tenglamani yechish", "Noma’lum kamayuvchini topish uchun ayirmaga ayriluvchini qo‘shamiz.\n\n"
             "$x - 25 = 25$, demak $x = 25 + 25 = 50$.",
             85, "Tenglamalarni yeching. x - 25 = 25"),
        card("Sondan yig‘indini ayirish", "Sondan ikki sonni ketma-ket ayirish o‘rniga ularning yig‘indisini ayirish mumkin:\n\n"
             "$a - b - c = a - (b + c)$.\n\n$31 - 12 - 15 = 31 - (12 + 15) = 31 - 27 = 4$.",
             85, "formula yordamida yeching"),
    ],
    examples=[
        ex("Texnologiyalar muzeyi",
           "Muzeyda 67 ta eksponat bor. 28 tasi birinchi qavatda, 21 tasi ikkinchi qavatda, qolganlari uchinchi qavatda. Uchinchi qavatda nechta eksponat bor?",
           ["1-usul: $67 - 28 - 21 = 39 - 21 = 18$.", "2-usul: $67 - (28 + 21) = 67 - 49 = 18$."],
           "18 ta eksponat", 85, "Texnologiyalar muzeyida 67 ta eksponat bor."),
    ],
    qs=[
        num("Rasmdagi boshqotirma: uchburchak + doira = 13, uchburchak - doira = 3. Uchburchak nechaga teng?", "8",
            ["Uchburchak doiradan 3 ta ko‘p.", "$8 + 5 = 13$ va $8 - 5 = 3$.", "Uchburchak = 8."],
            85, "Yondosh mavzu: Intellektual marafon", fig=one(85, 1)),
        num("Rasmdagi boshqotirma: uchburchak + doira = 13, uchburchak - doira = 3. Doira nechaga teng?", "5",
            ["Uchburchak = 8.", "$13 - 8 = 5$.", "Doira = 5."],
            85, "Yondosh mavzu: Intellektual marafon", fig=one(85, 1)),
        num("Tenglamani yeching: $x - 25 = 25$. $x = ?$", "50",
            ["Noma’lum kamayuvchi = ayirma + ayriluvchi.", "$x = 25 + 25 = 50$."],
            85, "Tenglamalarni yeching. x - 25 = 25"),
        num("Formula yordamida hisoblang: $31 - 12 - 15 = ?$", "4",
            ["$12 + 15 = 27$.", "$31 - 27 = 4$."], 85, "formula yordamida yeching"),
        num("Formula yordamida hisoblang: $64 - 18 - 21 = ?$", "25",
            ["$18 + 21 = 39$.", "$64 - 39 = 25$."], 85, "formula yordamida yeching"),
        ch("«a va b sonlar yig‘indisidan c sonni ayiring» — qaysi ifoda?",
           ["$(a + b) - c$", "$c - (a + b)$", "$a + (b - c)$"],
           ["Avval a va b ni qo‘shamiz: $(a + b)$.", "Keyin c ni ayiramiz: $(a + b) - c$."],
           85, "a va b sonlar yig‘indisidan"),
        num("Jadvalda 2-“A” da 21, 2-“B” da 25, 2-“D” da 24, 2-“E” da 23 ta o‘quvchi. Jami nechta o‘quvchi?", "93",
            ["$21 + 25 = 46$.", "$46 + 24 = 70$.", "$70 + 23 = 93$."],
            86, "Jadval bo‘yicha masala o‘ylab toping.", fig=one(86, 1)),
        num("Chizmada o‘quvchilar: 12, 13 va 11. Ota-onalar o‘quvchilardan 6 ta kam. Nechta ota-ona bor?", "30",
            ["O‘quvchilar: $12 + 13 + 11 = 36$.", "Ota-onalar: $36 - 6 = 30$."],
            86, "Chizma bo‘yicha bir nechta amalli masala tuzib", fig=one(86, 2)),
        num("Har bir sinfga 3 ta noutbuk va 1 ta proyektor berildi. Texnika 5 ta sinfga tarqatildi. Maktabga jami nechta texnika keldi?", "20",
            ["Bir sinfga: $3 + 1 = 4$ ta.", "Sonlar nurida 4 tadan 5 marta: 4, 8, 12, 16, 20."],
            86, "maktabga qancha texnika kelganini sonlar nuri yordamida hisoblang", fig=one(86, 3)),
        num("Muzeyga uchta avtobusda 30, 32 va 35 o‘quvchi bordi. Qaytishda 3 o‘quvchini ota-onasi olib ketdi. Avtobusda nechta o‘quvchi qaytdi?", "94",
            ["$30 + 32 + 35 = 97$.", "$97 - 3 = 94$."],
            86, "Qaytishda uch o‘quvchini muzeydan ota-onasi olib ketdi."),
    ])

# 41-mavzu -------------------------------------------------------------
lesson(
    "Amaliy topshiriqlar: shifrlangan so‘zlar",
    figures=B.figs(87, 88),
    cards=[
        card("Intellektual marafon", "Rasmdagi boshqotirmada qoziqchalar ma’lum qonuniyat bilan joylashgan. "
             "Qonuniyatni topib, bo‘sh katakni o‘ylab ko‘ring.",
             87, "41. Amaliy topshiriqlar Yondosh mavzu:", figs=[one(87, 1)]),
        card("Javoblardan so‘z yasash", "Ustundagi misollarni yechamiz. Javoblarni o‘sish tartibida qo‘yamiz va har bir javob yonidagi harfni o‘qiymiz.",
             87, "Javoblarni o‘sish tartibida qo‘ying.", figs=[one(87, 2)]),
        card("Ifodalarni taqqoslash", "Ikkala ifodaning qiymatini hisoblaymiz, keyin sonlarni taqqoslaymiz.\n\n"
             "$45 + 12 = 57$, $66 - 11 = 55$. $57 > 55$.",
             87, "Taqqoslang. 45 + 12"),
    ],
    examples=[
        ex("Telefonlar",
           "Do‘konga ertalab 18 ta, tushlikda 16 ta telefon olib kelindi. Kechgacha 17 ta telefon sotildi. Do‘konda nechta telefon qoldi?",
           ["Olib kelindi: $18 + 16 = 34$.", "Qoldi: $34 - 17 = 17$."],
           "17 ta telefon", 88, "Do‘konga ertalab 18 ta, tushlikda 16 ta telefon"),
    ],
    qs=[
        ch("Chap ustundagi misollarni yeching va javoblarni o‘sish tartibida qo‘ying. Qaysi so‘z hosil bo‘ladi?",
           ["INTILISH", "TINCHLIK", "ISHTILIN"],
           ["Javoblar: 54 I, 16 I, 45 T, 20 N, 59 L, 82 SH, 80 I.",
            "O‘sish tartibida: 16 I, 20 N, 45 T, 54 I, 59 L, 80 I, 82 SH.", "So‘z: INTILISH."],
           87, "Qaysi so‘z hosil bo‘ldi?", fig=one(87, 2)),
        ch("O‘ng ustundagi misollarni yeching va javoblarni o‘sish tartibida qo‘ying. Qaysi so‘z hosil bo‘ladi?",
           ["TASHABBUS", "TABASSUM", "BASHARAT"],
           ["Javoblar: 17 T, 28 A, 83 B, 33 SH, 59 A, 77 B, 90 S, 89 U.",
            "O‘sish tartibida: 17 T, 28 A, 33 SH, 59 A, 77 B, 83 B, 89 U, 90 S.", "So‘z: TASHABBUS."],
           87, "Qaysi so‘z hosil bo‘ldi?", fig=one(87, 2)),
        ch("Taqqoslang: $45 + 12$ … $66 - 11$", [">", "<", "="],
           ["$45 + 12 = 57$.", "$66 - 11 = 55$.", "$57 > 55$."], 87, "Taqqoslang. 45 + 12"),
        ch("Taqqoslang: $74 - 56$ … $18 + 12$", ["<", ">", "="],
           ["$74 - 56 = 18$.", "$18 + 12 = 30$.", "$18 < 30$."], 87, "Taqqoslang. 45 + 12"),
        ch("Taqqoslang: $35 - 17$ … $46 - 28$", ["=", ">", "<"],
           ["$35 - 17 = 18$.", "$46 - 28 = 18$.", "$18 = 18$."], 87, "Taqqoslang. 45 + 12"),
        num("Do‘konda 49 ta televizor bor edi. Birinchi haftada 16 ta, ikkinchi haftada 15 ta sotildi. Nechta televizor qoldi?", "18",
            ["Sotildi: $16 + 15 = 31$.", "Qoldi: $49 - 31 = 18$."], 88, "Do‘konda 49 ta televizor bor edi."),
        num("Jadvalda: bor edi 91, ishlatildi 47. Nechta qoldi?", "44",
            ["$91 - 47 = 44$."], 88, "Bor edi Ishlatildi Qoldi 91 47 ?", fig=one(88, 1)),
        num("Jadvalda: uchib ketdi 38, qoldi 44. Nechta bor edi?", "82",
            ["Bor edi = uchib ketdi + qoldi.", "$38 + 44 = 82$."], 88, "Bor edi Ishlatildi Qoldi 91 47 ?", fig=one(88, 1)),
        ch("Qonuniyatni toping: $91 - 19$, $82 - 28$, $73 - 37$. Keyingi misol qaysi?",
           ["$64 - 46$", "$64 - 36$", "$63 - 46$"],
           ["Kamayuvchi har safar 9 ga kamayadi: 91, 82, 73, 64.",
            "Ayriluvchi — kamayuvchining raqamlari teskari yozilgani: 64 → 46.", "Keyingi misol: $64 - 46$."],
           88, "Qonuniyatni toping va bu qoida bo‘yicha yana bitta misol yozing."),
        num("Do‘konda 52 ta texnika bor: 18 tasi planshet, 19 tasi noutbuk, qolgani printer. Nechta printer bor?", "15",
            ["$18 + 19 = 37$.", "$52 - 37 = 15$."], 88, "Do‘konda sotilayotgan 52 ta texnika vositasidan"),
    ])

# Amaliy topshiriqlar, 1-8 ---------------------------------------------
lesson(
    "Amaliy topshiriqlar: amal ishoralari va qonuniyatlar",
    figures=B.figs(89, 90),
    cards=[
        card("Amal ishorasini tanlash", "Katakchalarga «+» yoki «−» qo‘yib ko‘ramiz va natijani tekshiramiz.\n\n"
             "$4 + 6 - 3 - 2 = 5$.",
             89, "Kerakli amal ishoralarini qo‘ying."),
        card("Ikkitasini tanlash", "To‘rtta to‘tiqushdan ikkitasini tanlashning hamma usullarini tartib bilan yozamiz: "
             "1–2, 1–3, 1–4, 2–3, 2–4, 3–4.",
             89, "Katakka solish uchun ikkita to‘tiqushni tanlab oling.", figs=[one(89, 3)]),
        card("Qonuniyat", "Rasmlar qatori ma’lum tartibda takrorlanadi. Takrorlanayotgan bo‘lakni topsak, davomini ayta olamiz.",
             90, "Qonuniyatni toping. Zanjirni davom ettiring.", figs=[one(90, 4)]),
    ],
    examples=[
        ex("Amal ishoralari",
           "$8 □ 3 □ 2 □ 4 = 11$. Katakchalarga qanday ishoralar qo‘yiladi?",
           ["$8 + 3 + 2 - 4 = 9$ — mos emas.", "$8 - 3 + 2 + 4 = 11$ — to‘g‘ri."],
           "$8 - 3 + 2 + 4 = 11$", 89, "Kerakli amal ishoralarini qo‘ying."),
    ],
    qs=[
        ch("$12 □ 2 □ 8 □ 4 = 10$. Qaysi ishoralar to‘g‘ri?",
           ["$12 + 2 - 8 + 4$", "$12 - 2 + 8 - 4$", "$12 + 2 + 8 - 4$"],
           ["$12 + 2 - 8 + 4 = 10$.", "$12 - 2 + 8 - 4 = 14$, $12 + 2 + 8 - 4 = 18$."],
           89, "Kerakli amal ishoralarini qo‘ying."),
        ch("$8 □ 7 □ 5 □ 3 = 3$. Qaysi ishoralar to‘g‘ri?",
           ["$8 - 7 + 5 - 3$", "$8 + 7 - 5 - 3$", "$8 + 7 - 5 + 3$"],
           ["$8 - 7 + 5 - 3 = 3$.", "$8 + 7 - 5 - 3 = 7$, $8 + 7 - 5 + 3 = 13$."],
           89, "Kerakli amal ishoralarini qo‘ying."),
        ch("Strelka pomidorni ko‘rsatyapti. Sabzavotlarni soat miliga teskari yo‘nalishda olsak, pomidordan keyin qaysi sabzavot keladi?",
           ["Sabzi", "Bodring", "Turp"],
           ["Soat miliga teskari — pomidordan yuqoriga va chapga yuramiz.", "Likopcha tepasida sabzilar yotibdi."],
           89, "soat mili yo‘nalishiga teskari yo‘nalishda olinsa", fig=one(89, 1)),
        num("To‘rtta to‘tiqushdan ikkitasini necha usulda tanlash mumkin?", "6",
            ["Juftlar: 1–2, 1–3, 1–4, 2–3, 2–4, 3–4.", "Jami 6 usul."],
            89, "Buni necha usulda amalga oshira olasiz?", fig=one(89, 3)),
        num("1, 2, 3, 4, 5 sonlarini doiralarga yozamiz. Kesishish nuqtasidagi son har bir to‘g‘ri chiziq chetidagi ikki sonning yig‘indisiga teng. Markazdagi doirada qaysi son turadi?", "5",
            ["Markazdagi son eng katta bo‘lishi kerak.", "$5 = 1 + 4 = 2 + 3$.", "Markazda 5."],
            89, "kesishish nuqtasida yoziladigan son", fig=one(89, 4)),
        ch("Toshlar: yashil, to‘q sariq, havorang, havorang, to‘q qizil, yashil, to‘q sariq. Navbatdagi ikkita tosh qanday rangda?",
           ["Ikkalasi ham havorang", "Ikkalasi ham yashil", "To‘q qizil va yashil"],
           ["Takrorlanayotgan bo‘lak: yashil, to‘q sariq, havorang, havorang, to‘q qizil.",
            "Yashil va to‘q sariqdan keyin ikkita havorang tosh keladi."],
           90, "Navbatdagi ikkita tosh qanday rangda bo‘ladi?", fig=one(90, 1)),
        ch("Har bir misolning javobi keyingi misolning birinchi soni bo‘lishi kerak. Qaysi barg birinchi turadi?",
           ["$11 + 4$", "$9 - 4$", "$12 + 6$"],
           ["Javoblar: 15, 9, 18, 17, 5, 9, 12, 9.", "11 hech bir misolning javobi emas — demak $11 + 4$ birinchi."],
           90, "keyingi misolning birinchi soni bo‘lishi uchun barglarni", fig=one(90, 2)),
        ch("Barglar zanjirida $12 + 6$ dan keyin qaysi barg turadi?",
           ["$18 - 9$", "$17 - 8$", "$9 + 3$"],
           ["$12 + 6 = 18$.", "18 dan boshlanadigan barg: $18 - 9$."],
           90, "keyingi misolning birinchi soni bo‘lishi uchun barglarni", fig=one(90, 2)),
        ch("O‘rgimchakning 8 ta, xonqizining 6 ta oyog‘i bor. $8 □ 6 □ 8 □ 6 = 4$. Qaysi ishoralar to‘g‘ri?",
           ["$8 - 6 + 8 - 6$", "$8 + 6 - 8 - 6$", "$8 - 6 - 8 + 6$"],
           ["$8 - 6 = 2$, $2 + 8 = 10$, $10 - 6 = 4$.", "Qolgan ikkitasining javobi 0."],
           90, "qanday matematik amallarni qo‘yib chiqish kerak?", fig=one(90, 3)),
        ch("Mevalarning birinchi qatorida qonuniyatni toping. Oxirgi mevadan keyin qaysi meva keladi?",
           ["Olxo‘ri", "Apelsin", "Nok"],
           ["Qator: apelsin, 1 ta olxo‘ri, apelsin, 2 ta olxo‘ri, apelsin, 3 ta olxo‘ri, apelsin, …",
            "Har safar olxo‘rilar bittaga ko‘payadi: keyingi guruhda 4 ta olxo‘ri.",
            "Oxirgi apelsindan keyin hozircha 1 ta olxo‘ri bor — yana olxo‘ri keladi."],
           90, "Qonuniyatni toping. Zanjirni davom ettiring.", fig=one(90, 4)),
    ])

# Amaliy topshiriqlar, 9-20 --------------------------------------------
lesson(
    "Amaliy topshiriqlar: boshqotirmalar",
    figures=B.figs(91, 92, 93),
    cards=[
        card("Juftlarni sanash", "To‘rtta hasharotdan har bir kartochkaga ikkitasi chiziladi. Juftlarni tartib bilan yozamiz, hech birini takrorlamaymiz.",
             91, "Har bir kartochkada 2 ta hasharot tasvirlangan.", figs=[one(91, 1)]),
        card("Qadimiy shahar xaritasi", "Xaritada hududlar raqamlangan. Bir-biriga tutashgan hududlarni turli rangga bo‘yash kerak.",
             91, "Bu qadimiy shahar xaritasi.", figs=[one(91, 2)]),
        card("Shakl o‘rnidagi son", "Bir xil shakllar bir xil sonni bildiradi. Avval bitta shakl bilan yozilgan tenglikdan sonni topamiz, keyin boshqalariga o‘tamiz.",
             93, "Boshqotirmani yeching.", figs=[one(93, 2)]),
    ],
    examples=[
        ex("Laylak inlari",
           "Laylaklar simyog‘ochlarga, daraxtlarga va uy tomlariga 6 ta in qurdi. Uy tomlariga kam, simyog‘ochlarga eng kam in qurdi. Eng ko‘p in qayerda?",
           ["6 ni uchta har xil songa ajratamiz: $1 + 2 + 3 = 6$.", "Simyog‘ochlarda 1, uy tomlarida 2, daraxtlarda 3."],
           "Daraxtlarda", 92, "eng ko‘p inni qayerga qurgan?"),
    ],
    qs=[
        num("4 ta hasharot: qo‘ng‘iz, kapalak, xonqizi, pashsha. Har bir kartochkada 2 ta hasharot. Nechta har xil kartochka bo‘lishi mumkin?", "6",
            ["Qo‘ng‘iz bilan: kapalak, xonqizi, pashsha — 3 ta.", "Kapalak bilan: xonqizi, pashsha — 2 ta.", "Xonqizi va pashsha — 1 ta.", "$3 + 2 + 1 = 6$."],
            91, "To‘plamda nechta har xil kartochka bo‘lishi mumkin?", fig=one(91, 1)),
        num("Qadimiy shahar xaritasida nechta hudud bor?", "11",
            ["Hududlar 1 dan 11 gacha raqamlangan.", "Jami 11 ta hudud."],
            91, "Bu qadimiy shahar xaritasi.", fig=one(91, 2)),
        num("Qonuniyatni toping: 2, 5, 9, 14, 20, … Keyingi son qaysi?", "27",
            ["Farqlar: 3, 4, 5, 6 — har safar bittaga ortadi.", "Keyingi farq 7: $20 + 7 = 27$."],
            92, "Qonuniyatni toping va qatorni davom ettiring. 2, 5, 9, 14, 20"),
        num("Rasmdagi baliqlar: yashil 2 ta, sariq 5 ta, qizil 9 ta, ko‘k 14 ta. Davomiga tilla baliqchalar chizilsa, ular nechta bo‘ladi?", "20",
            ["Baliqlar soni 2, 5, 9, 14 — bu berilgan sonlar qatori.", "Qatorda 14 dan keyin 20 turadi."],
            92, "baliqchalar chizilsa, ular nechta bo‘ladi?", fig=one(92, 1)),
        num("Markazda 7. Atrofdagi oltita katakka 1, 2, 3, 4, 5, 6 yoziladi: har bir to‘g‘ri chiziqda markazdagi 7 va ikkita qarama-qarshi katak. Hamma chiziqlar yig‘indisi bir xil. 6 bilan bir chiziqda qaysi son turadi?", "1",
            ["Qarama-qarshi juftlar yig‘indisi bir xil bo‘lishi kerak.", "$1 + 2 + 3 + 4 + 5 + 6 = 21$, uchta juft: har biri 7.", "$6 + 1 = 7$."],
            92, "istalgan to‘g‘ri chiziq bo‘ylab yozilgan sonlar yig‘indisi bir xil"),
        ch("Olmalar: qizil, sariq, yashil, yarmi yashil-yarmi sariq, yarmi sariq-yarmi qizil, qizil, sariq, yashil. Keyingi olma qanday?",
           ["Yarmi yashil, yarmi sariq", "Qizil", "Yarmi sariq, yarmi qizil"],
           ["Takrorlanayotgan bo‘lak: qizil, sariq, yashil, yashil-sariq, sariq-qizil.", "Yashildan keyin yashil-sariq olma keladi."],
           92, "Olmalar qanday tartibda joylashganini toping.", fig=one(92, 2)),
        num("Rasmdagi boshqotirma: ikki qorbobo tanasi = 14, uchta shlyapa = 3, to‘rtta sabzi = 12. Shlyapali, sabzi burunli qorbobo nechaga teng?", "11",
            ["Qorbobo tanasi: $14 = 7 + 7$, demak 7.", "Shlyapa: $3 = 1 + 1 + 1$, demak 1.", "Sabzi: $12 = 3 + 3 + 3 + 3$, demak 3.", "$7 + 1 + 3 = 11$."],
            93, "Boshqotirmani yeching.", fig=one(93, 1)),
        num("Shakllar boshqotirmasida quyoshcha nechaga teng?", "3",
            ["Yarim to‘lgan doira + yarim to‘lgan doira = 2, demak bittasi 1.", "Quyoshcha + quyoshcha + 1 = 7.", "Quyoshcha + quyoshcha = 6, demak quyoshcha = 3."],
            93, "Boshqotirmani yeching.", fig=one(93, 2)),
        ch("Qaysi tomonga qaragan strelka yetishmayapti?",
           ["Chapga-yuqoriga qaragan sariq strelka", "O‘ngga-pastga qaragan qizil strelka", "Pastga qaragan sariq strelka"],
           ["Kompaslar juft-juft: qizil strelka, keyin unga teskari qaragan sariq strelka.",
            "Birinchi qizil strelka o‘ngga-pastga qaragan.", "Bo‘sh kompasda chapga-yuqoriga qaragan sariq strelka bo‘lishi kerak."],
           93, "Qaysi tomonga qaragan strelka yetishmayapti?", fig=one(93, 3)),
        ch("Toshlar naqshi: har bir yangi naqshda toshlar soat mili bo‘yicha bir joyga suriladi. To‘rtinchi naqshning tepasida qaysi tosh bo‘ladi?",
           ["Havorang naqshli tosh", "Yashil tosh", "To‘q qizil tosh"],
           ["Uchinchi naqsh: tepada to‘q sariq, o‘ngda yashil, pastda to‘q qizil, chapda havorang.",
            "Soat mili bo‘yicha surilganda chapdagi tosh tepaga chiqadi.", "Tepada havorang naqshli tosh bo‘ladi."],
           93, "Bolalar maydonchasini manzarali toshlar yotqizildi.", fig=one(93, 4)),
    ])

# Amaliy topshiriqlar, 21-26 -------------------------------------------
lesson(
    "Amaliy topshiriqlar: diagramma va shifr",
    figures=B.figs(94, 95),
    cards=[
        card("Venn diagrammasi", "Doiralarning umumiy qismidagi son ikkala guruhga ham tegishli.\n\n"
             "Kompyuter doirasida 23 o‘quvchi, planshet doirasida 18 o‘quvchi, umumiy qismda 6 o‘quvchi.",
             94, "Venn diagrammasidagi 6 raqami nimani anglatadi?", figs=[one(94, 1)]),
        card("Shakllar va raqamlar", "Har bir shakl uchlari soniga teng raqamni bildiradi: nuqta — 1, kesma — 2, uchburchak — 3, "
             "kvadrat va romb — 4, beshburchak — 5, oltiburchak — 6.\n\n"
             "Q: $(64 + 5) - 14 = 55$.",
             95, "Birinchi misoldagi raqamlar va shakllar orasidagi bog‘lanishni toping.", figs=[one(95, 3)]),
    ],
    examples=[
        ex("Raketalar",
           "Birinchi raketada 25, 15, 30, 10 sonlari yozilgan. Ular qanday qonuniyat bilan yozilgan?",
           ["$25 + 15 = 40$.", "$30 + 10 = 40$.", "Ikki juftning yig‘indisi bir xil."],
           "$25 + 15 = 30 + 10 = 40$", 95, "Raketalarga sonlar qanday qonuniyat asosida", fig=one(95, 2)),
    ],
    qs=[
        ch("Venn diagrammasidagi 6 raqami nimani anglatadi?",
           ["6 o‘quvchi ham kompyuterdan, ham planshetdan foydalanadi", "6 o‘quvchi faqat kompyuterdan foydalanadi",
            "6 o‘quvchi hech biridan foydalanmaydi"],
           ["6 soni ikkala doiraning umumiy qismida turibdi.", "Demak, bu o‘quvchilar ikkalasidan ham foydalanadi."],
           94, "Venn diagrammasidagi 6 raqami nimani anglatadi?", fig=one(94, 1)),
        num("Qancha o‘quvchi faqat planshetdan foydalanadi?", "12",
            ["Planshet doirasida 18 o‘quvchi.", "Ulardan 6 tasi kompyuterdan ham foydalanadi.", "$18 - 6 = 12$."],
            94, "Qancha o‘quvchi faqat planshetdan foydalanadi?", fig=one(94, 1)),
        num("Jami qancha o‘quvchi orasida so‘rov o‘tkazildi?", "35",
            ["Faqat kompyuter: $23 - 6 = 17$.", "Faqat planshet: $18 - 6 = 12$.", "$17 + 12 + 6 = 35$."],
            94, "Jami qancha o‘quvchi orasida so‘rov o‘tkazildi?", fig=one(94, 1)),
        num("Qonuniyatni toping: 1, 6, 5, 10, 9, 14, 13, 18, … Keyingi son qaysi?", "17",
            ["Qonuniyat: 5 ni qo‘shamiz, 1 ni ayiramiz.", "$18 - 1 = 17$."],
            94, "1, 6, 5, 10, 9, 14, 13, 18"),
        num("Qonuniyatni toping: 2, 6, 4, 8, 6, 10, 8, 12, … Keyingi son qaysi?", "10",
            ["Qonuniyat: 4 ni qo‘shamiz, 2 ni ayiramiz.", "$12 - 2 = 10$."],
            94, "2, 6, 4, 8, 6, 10, 8, 12"),
        num("Jadval bo‘yicha: mexanik qahva maydalagichdan necha kishi foydalanadi?", "12",
            ["«Qahva maydalagich» qatori, «Mexanik» ustuni: 12."],
            94, "mexanik qahva maydalagichdan necha kishi foydalanishini aniqlang", fig=one(94, 2)),
        num("Jadvalning bir ustunida: tank = 6, samolyot + samolyot = 60, samolyot + samolyot + tank = 66. Bitta samolyot nechaga teng?", "30",
            ["$30 + 30 = 60$.", "Tekshiramiz: $60 + 6 = 66$."],
            95, "Tushirib qoldirilgan sonlarni topish uchun", fig=one(95, 1)),
        num("Jadvalning boshqa ustunida: samolyot = 21, tank + tank = 16, samolyot + samolyot + tank = 50. Bitta tank nechaga teng?", "8",
            ["$8 + 8 = 16$.", "Tekshiramiz: $21 + 21 + 8 = 50$."],
            95, "Tushirib qoldirilgan sonlarni topish uchun", fig=one(95, 1)),
        num("Birinchi raketada $25 + 15 = 30 + 10$. Ikkinchi raketada $14 + 14 = 2 + □$. Katakda qaysi son?", "26",
            ["$14 + 14 = 28$.", "$28 - 2 = 26$."],
            95, "Raketalarga sonlar qanday qonuniyat asosida"),
        ch("Shakllarni raqamlarga almashtirib misollarni yeching va jadvaldagi sonlar ostiga harflarni yozing. Qaysi so‘z hosil bo‘ladi?",
           ["YILQICHILIK", "QILICHBOZLIK", "ILIQLIKCHI"],
           ["I: $(35 + 14) - 15 = 34$, Y: $(35 + 23) - 21 = 37$, L: $(14 + 13) - 4 = 23$.",
            "CH: $(23 + 5) - 15 = 13$, K: $(34 + 53) - 33 = 54$, Q = 55.",
            "37 34 23 55 34 13 34 23 34 54 → Y I L Q I CH I L I K."],
           95, "Shu qoida asosida qolgan misollarni yeching.", fig=one(95, 3)),
    ])

finish()
