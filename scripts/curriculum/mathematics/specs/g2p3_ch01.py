"""Matematika 2-sinf, 3-qism: geometriya — kitobdagi 73-84-mavzular va yakuniy dars, 1-13-darslar. PDF 5-30."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 3)
one = B.one

start("math-uz-g2-p3", 1, "Geometriya: chiziqlar, burchaklar, to‘rtburchaklar va yuz",
      "grade2/g2p3-ch01-geometriya.json", first=1)

# 73-mavzu -------------------------------------------------------------
lesson(
    "To‘g‘ri chiziq, nur, kesma",
    figures=B.figs(5, 6),
    cards=[
        card("To‘g‘ri chiziq, nur va kesma",
             "To‘g‘ri chiziq ikkala tomonidan ham chegaralanmagan.\n\n"
             "Nur bir tomondan nuqta bilan chegaralangan.\n\n"
             "Kesma ikkala tomonidan nuqta bilan chegaralangan.",
             5, "To‘g‘ri chiziq ikkala tomonidan ham chegaralanmagan.", figs=[one(5, 2)]),
        card("Nuqtalar orqali to‘g‘ri chiziq",
             "Bitta nuqta orqali cheksiz ko‘p to‘g‘ri chiziq o‘tkazish mumkin.\n\n"
             "Ikki nuqta orqali faqat bitta to‘g‘ri chiziq o‘tadi.",
             6, "Bu nuqta orqali nechta to‘g‘ri chiziq o‘tkazish mumkin?"),
        card("Kesishmaydigan chiziqlar",
             "Bir xil harflarni to‘g‘ri chiziqlar bilan tutashtiring, bunda chiziqlar bir-biri bilan kesishmasin.",
             5, "Bir xil harflarni to‘g‘ri chiziqlar yordamida", figs=[one(5, 1), one(5, 3)]),
    ],
    examples=[
        ex("Rassom qancha ishladi?",
           "Rassom birinchi kun 2 h 40 min, ikkinchi kun 2 h 25 min, uchinchi kun 2 h 20 min ishladi. Jami qancha ishladi?",
           ["Soatlar: $2 + 2 + 2 = 6$ h.", "Minutlar: $40 + 25 + 20 = 85$ min $= 1$ h $25$ min.", "$6$ h $+ 1$ h $25$ min $= 7$ h $25$ min."],
           "7 h 25 min", 5, "Peyzajning xomaki nusxasini tayyorlash uchun rassom 3 kun"),
    ],
    qs=[
        ch("Rasmdagi AB chiziq qanday chiziq?", ["To‘g‘ri chiziq", "Nur", "Kesma"],
           ["Chiziq $A$ dan ham, $B$ dan ham davom etadi.", "Ikkala tomondan chegaralanmagan — to‘g‘ri chiziq."],
           6, "Rasmda qanday chiziqlar keltirilgan?", fig=one(6, 1)),
        ch("Rasmdagi CD chiziq qanday chiziq?", ["Nur", "To‘g‘ri chiziq", "Kesma"],
           ["$C$ nuqtada tugaydi, $D$ dan keyin davom etadi.", "Bir tomondan chegaralangan — nur."],
           6, "Rasmda qanday chiziqlar keltirilgan?", fig=one(6, 1)),
        ch("Rasmdagi EF chiziq qanday chiziq?", ["Kesma", "Nur", "To‘g‘ri chiziq"],
           ["$E$ va $F$ nuqtalarda tugaydi.", "Ikkala tomondan chegaralangan — kesma."],
           6, "Rasmda qanday chiziqlar keltirilgan?", fig=one(6, 1)),
        ch("Ikki nuqta orqali nechta to‘g‘ri chiziq o‘tkazish mumkin?", ["Faqat bitta", "Ikkita", "Cheksiz ko‘p"],
           ["Ikki nuqta to‘g‘ri chiziqni aniq belgilaydi.", "Faqat bitta."], 6, "Bu ikki nuqta orqali nechta to‘g‘ri chiziq"),
        ch("Rasmdagi nuqtalar orqali AB to‘g‘ri chiziq va CD kesma o‘tkazilsa, ular kesishadimi?", ["Yo‘q", "Ha", "Ikki marta kesishadi"],
           ["$AB$ to‘g‘ri chiziq yuqoriga ko‘tariladi.", "$C$ va $D$ ikkalasi ham bu chiziqdan pastda.", "Kesma chiziqqa yetmaydi — kesishmaydi."],
           5, "To‘g‘ri chiziq bilan kesma kesishadimi?", fig=one(5, 4)),
        ch("Ifodalarni hisoblang, uch xonali qiymatlarni o‘sish tartibida joylang: E $(620 + 150) - 480$, S $(150 + 350) - 140$, "
           "K $900 - (140 + 250)$, I $(900 - 300) + 200$, Z $850 + (900 - 840)$. Qaysi so‘z chiqadi?",
           ["ESKIZ", "SKIZE", "ZIKSE"],
           ["E $290$, S $360$, K $510$, I $800$, Z $910$.", "O‘sish tartibida: E S K I Z."],
           6, "Uch xonali sonlarni o‘sib borish tartibida joylashtiring"),
        num("Hisoblang: $(650 - 370) - 250$", "30",
            ["$650 - 370 = 280$.", "$280 - 250 = 30$ — bu ikki xonali son."], 6, "Uch xonali sonlarni o‘sib borish tartibida joylashtiring"),
        num("Bir suratga 28 quti, ikkinchisiga 12 quti ko‘p bo‘yoq kerak. Ikkinchi suratga necha quti kerak?", "40",
            ["$28 + 12 = 40$."], 6, "Bir suratni chizish uchun 28 quti"),
    ])

# 74-mavzu -------------------------------------------------------------
lesson(
    "Yassi sirtlar. Tekislik",
    figures=B.figs(7, 8),
    cards=[
        card("Yassi sirt va tekislik",
             "Yassi sirt — bu bukilmagan sirt.\n\nTekislik — bu turli tomonlarga cheksiz davom etuvchi yassi sirt. "
             "Rasmlarda tekislik ko‘pincha qog‘oz varag‘i ko‘rinishida chiziladi.",
             7, "Yassi sirt - bu bukilmagan sirt.", figs=[one(7, 4)]),
        card("Hajmli jismlar",
             "Konus, silindr, kub va prizma — hajmli jismlar. Ularning yoqlari esa yassi sirtlar.",
             7, "Bu yerda qanday hajmli jismlar tasvirlangan?", figs=[one(7, 2)]),
        card("Naturmort",
             "Naturmort — narsalar, gullar, mevalar tasvirlangan rasm. Rassomlar uni bo‘yoq yoki rangli bo‘rlar bilan chizadi.",
             8, "Naturmortli rasmning bo‘yi 3 dm 5 cm", figs=[one(8, 1), one(8, 2)]),
    ],
    examples=[
        ex("Ramka uchun reyka",
           "Naturmortning bo‘yi 3 dm 5 cm, eni undan 1 dm qisqa. Ramka uchun 1 m reyka yetadimi?",
           ["Bo‘yi $35$ cm, eni $35 - 10 = 25$ cm.", "Perimetr: $35 + 25 + 35 + 25 = 120$ cm.", "$120$ cm $> 100$ cm — reyka yetmaydi."],
           "Yetmaydi, 20 cm kam", 8, "Naturmortli rasmning bo‘yi 3 dm 5 cm"),
    ],
    qs=[
        num("Rasmdagi sudokuda har bir qator, ustun va $2 \\times 2$ kvadratda 1, 2, 3, 4 bir martadan bo‘ladi. "
            "Birinchi qatordagi bo‘sh katakka qaysi son yoziladi?", "1",
            ["Birinchi qatorda $4, 2, 3$ bor.", "Yetishmaydi: $1$."], 7, "Yassi shakl, perimetr.", fig=one(7, 1)),
        num("Shu sudokuda ikkinchi qatorning birinchi katagiga qaysi son yoziladi?", "2",
            ["Ikkinchi qatorda $3$ va $1$ bor — $2$ yoki $4$ kerak.", "Birinchi ustunda $4$ bor.", "Demak $2$."],
            7, "Yassi shakl, perimetr.", fig=one(7, 1)),
        ch("Rasmdagi jismlardan qaysi biri yo‘q?", ["Shar", "Konus", "Silindr"],
           ["Rasmda konus, silindr, kub va prizma bor.", "Shar yo‘q."], 7, "Bu yerda qanday hajmli jismlar tasvirlangan?", fig=one(7, 2)),
        num("Rasmdagi yassi sirt hammasi bo‘lib nechta uchburchakdan hosil qilingan?", "16",
            ["$4$ ta kichik kvadrat.", "Har birida $4$ ta uchburchak: $4 + 4 + 4 + 4 = 16$."],
            7, "Turli rangdagi uchburchaklardan nechtadan kerak", fig=one(7, 3)),
        num("Rasmda och qizil uchburchaklar sariq uchburchaklardan nechta ko‘p?", "4",
            ["Och qizil: $8$ ta.", "Sariq: $4$ ta.", "$8 - 4 = 4$."],
            7, "Och qizil uchburchak sariq rangdagi uchburchaklardan nechta ko‘p?", fig=one(7, 3)),
        num("Kichik qutichada 36 rangli bo‘r, o‘rtachasida 12 ta ko‘p. Katta qutichada ikkalasidagicha bo‘r bor. Katta qutichada nechta?", "84",
            ["O‘rtacha: $36 + 12 = 48$.", "Katta: $36 + 48 = 84$."], 8, "kichkina qutichada 36 rangdagi"),
        ch("Qiymatlarni kamayish tartibida joylang: A $250 + 350$, L $120 + 190$, S $690 - 120$, E $900 - 550$, P $800 - 70$, T $240 + 180$. "
           "Rangli bo‘rlar bilan chizish usuli qanday ataladi?",
           ["PASTEL", "PALTES", "SPATEL"],
           ["P $730$, A $600$, S $570$, T $420$, E $350$, L $310$.", "P A S T E L."],
           8, "rangli bo‘rlarda rasm chizish usuli qanday atalishini"),
        num("Hisoblang: 5 yuzl. 4 o‘nl. 2 birl. + 3 yuzl. 9 o‘nl. 8 birl.", "940",
            ["$542 + 398 = 940$."], 8, "Hisoblang. 5 yuzl. 4 o‘nl. 2 birl."),
        num("Aziza 7 ta lolaqizg‘aldoq, 3 ta kam moychechak va 8 ta ko‘p atirgul chizdi. Jami nechta gul?", "26",
            ["Moychechak: $7 - 3 = 4$.", "Atirgul: $7 + 8 = 15$.", "$7 + 4 + 15 = 26$."], 8, "Aziza gullar aks etgan naturmort chizdi."),
    ])

# 75-mavzu -------------------------------------------------------------
lesson(
    "Burchak. Burchak turlari",
    figures=B.figs(9, 10),
    cards=[
        card("Burchak",
             "Burchak — bu tekislikning bir nuqtadan chiquvchi ikki nur orasidagi qismi.\n\n"
             "$AB$ va $AC$ nurlar — burchak tomonlari, $A$ nuqta — burchakning uchi. Belgilanishi: $\\angle BAC$ yoki $\\angle A$.",
             9, "Burchak - bu tekislikning bir nuqtadan chiquvchi ikki nur orasidagi qismi.", figs=[one(9, 3)]),
        card("To‘g‘ri burchak",
             "Qog‘ozni teng ikki buklab, yana teng ikki buklasak, to‘g‘ri burchak hosil bo‘ladi. "
             "To‘g‘ri burchakni goniya (to‘g‘ri burchakli chizg‘ich) bilan tekshiramiz.",
             9, "Hosil bo‘lgan burchak to‘g‘ri burchak deb ataladi.", figs=[one(9, 4), one(9, 5)]),
        card("O‘tkir va o‘tmas burchak",
             "To‘g‘ri burchakdan kengroq burchak — o‘tmas burchak.\n\nTo‘g‘ri burchakdan torroq burchak — o‘tkir burchak.",
             10, "u o‘tmas burchak deb ataladi.", figs=[one(10, 1), one(10, 2)]),
    ],
    examples=[
        ex("Malikaning qalamlari",
           "Malikada x ta qalam bor edi. U 8 tasini yo‘qotdi, keyin 12 ta sotib oldi. Endi unda 26 ta qalam. x ni toping.",
           ["$x - 8 + 12 = 26$.", "$x + 4 = 26$.", "$x = 22$."],
           "x = 22", 10, "Malikada x ta rangli qalam bor edi."),
    ],
    qs=[
        num("Rasmdagi piramidada har bir son ostidagi ikki sonning yig‘indisi. Eng yuqoridagi son nechaga teng?", "667",
            ["Pastki qatordagi noma’lum: $55 - 3 = 52$; $236 - 74 = 162$, $162 - 71 = 91$.",
             "Uchinchi qator: $236$, $129$, $55 + 118 = 173$.", "To‘rtinchi qator: $236 + 129 = 365$, $129 + 173 = 302$.",
             "Eng yuqori: $365 + 302 = 667$."],
            9, "Yondosh mavzu: grafika.", fig=one(9, 1)),
        ch("Rasmdagi $\\angle BAC$ qanday burchak?", ["O‘tkir", "To‘g‘ri", "O‘tmas"],
           ["$AB$ va $AC$ orasidagi burchak to‘g‘ri burchakdan tor.", "O‘tkir burchak."], 10, "u o‘tmas burchak deb ataladi.", fig=one(10, 1)),
        ch("Rasmdagi $\\angle DOS$ qanday burchak?", ["O‘tmas", "O‘tkir", "To‘g‘ri"],
           ["$OD$ nur chapga-yuqoriga, $OS$ o‘ngga ketadi.", "Burchak to‘g‘ri burchakdan keng — o‘tmas."], 10, "u o‘tmas burchak deb ataladi.", fig=one(10, 1)),
        ch("To‘g‘ri burchakdan torroq burchak qanday ataladi?", ["O‘tkir burchak", "O‘tmas burchak", "To‘g‘ri burchak"],
           ["Tor burchak — o‘tkir."], 10, "u o‘tkir burchak deb ataladi."),
        num("Ko‘rgazmada 118 ta asar bor. 48 tasi rangli qalamda, 14 ta kami oddiy qalamda, qolgani rangli bo‘rlarda. Nechtasi rangli bo‘rlarda?", "36",
            ["Oddiy qalamda: $48 - 14 = 34$.", "$48 + 34 = 82$.", "$118 - 82 = 36$."], 9, "Ko‘rgazmada 118 ta rasm namoyish etildi."),
        num("Ko‘rgazmada x kishi bor edi. 58 kishi keldi, 47 kishi ketdi. Endi 117 kishi. x ni toping.", "106",
            ["$x + 58 - 47 = 117$.", "$x + 11 = 117$.", "$x = 106$."], 10, "Ko‘rgazmada x kishi bor edi."),
        num("Tenglamani yeching: $x + 245 = 854$", "609",
            ["$x = 854 - 245 = 609$."], 10, "Tenglamalarni yeching. x + 245 = 854"),
        num("Tenglamani yeching: $670 - y = 267$", "403",
            ["$y = 670 - 267 = 403$."], 10, "Tenglamalarni yeching. x + 245 = 854"),
        num("Tenglamani yeching: $z - 563 = 179$", "742",
            ["$z = 179 + 563 = 742$."], 10, "Tenglamalarni yeching. x + 245 = 854"),
    ])

# 76-mavzu -------------------------------------------------------------
lesson(
    "To‘g‘ri to‘rtburchak va kvadrat",
    figures=B.figs(11, 12),
    cards=[
        card("To‘g‘ri to‘rtburchak va kvadrat",
             "To‘g‘ri to‘rtburchak — bu barcha burchaklari to‘g‘ri burchak bo‘lgan to‘rtburchak.\n\n"
             "Kvadrat — bu barcha tomonlari teng bo‘lgan to‘g‘ri to‘rtburchak.",
             11, "barcha burchaklari to‘g‘ri burchak bo‘lgan to‘rtburchak", figs=[one(11, 3)]),
        card("Burchak turlari plakatda",
             "Plakatda to‘g‘ri, o‘tkir va o‘tmas burchaklar ko‘rsatilgan. Paletka bilan har bir ko‘pburchakning burchaklarini tekshiring.",
             11, "Plakatda qanday shakllarni", figs=[one(11, 2)]),
        card("Maydonni to‘ldiring",
             "Rangli shakllarni katakli maydonga bo‘sh joy qoldirmasdan joylang.",
             11, "Maydonni shakllar bilan to‘ldiring.", figs=[one(11, 1)]),
    ],
    examples=[
        ex("Plakat ramkasi",
           "Plakat uzunligi 65 cm, kengligi undan 20 cm qisqa. Ramkaning perimetri qancha?",
           ["Kengligi: $65 - 20 = 45$ cm.", "$65 + 45 + 65 + 45 = 220$ cm."],
           "220 cm", 12, "Devorga osilgan plakat uzunligi 65 cm"),
    ],
    qs=[
        ch("Rasmda nechta to‘g‘ri to‘rtburchak bor va ulardan nechtasi kvadrat?",
           ["9 ta, ulardan 5 tasi kvadrat", "11 ta, ulardan 5 tasi kvadrat", "9 ta, ulardan 4 tasi kvadrat"],
           ["Yashil va sariq yassi “to‘rtburchaklar”ning bir tomoni qiya — ular to‘g‘ri to‘rtburchak emas.",
            "To‘g‘ri to‘rtburchaklar: $9$ ta.", "Kvadratlar: qizil (ikkita), binafsha, kichik sariq, to‘q sariq — $5$ ta."],
           11, "Rasmda nechta to‘g‘ri to‘rtburchak bor?", fig=one(11, 4)),
        ch("Qaysi gap to‘g‘ri?", ["Har bir kvadrat — to‘g‘ri to‘rtburchak", "Har bir to‘g‘ri to‘rtburchak — kvadrat",
                                  "Kvadratning burchaklari o‘tkir"],
           ["Kvadratning barcha burchaklari to‘g‘ri.", "Demak kvadrat — tomonlari teng to‘g‘ri to‘rtburchak."],
           11, "Kvadrat - bu barcha tomonlari teng"),
        ch("Ifodalarni hisoblang va qiymatlarni o‘sish tartibida joylang: P $534 - (179 + 345)$, O $17 + (819 - 796)$, "
           "S $655 - (456 + 139)$, T $218 + 237 - 375$, E $(765 - 583) - 62$, R $706 - 478 - 98$. Plakat yana qanday ataladi?",
           ["POSTER", "PORTES", "SPORTE"],
           ["P $10$, O $40$, S $60$, T $80$, E $120$, R $130$.", "P O S T E R."], 12, "Plakat boshqacha yana qanday ataladi?"),
        num("Qulay usulda hisoblang: $45 + 296 + 55 + 4$", "400",
            ["$45 + 55 = 100$.", "$296 + 4 = 300$.", "$100 + 300 = 400$."], 12, "qulay usul bilan hisoblang. 45 + 296 + 55 + 4"),
        num("Qulay usulda hisoblang: $207 + 169 + 31 + 93$", "500",
            ["$207 + 93 = 300$.", "$169 + 31 = 200$.", "$300 + 200 = 500$."], 12, "qulay usul bilan hisoblang. 45 + 296 + 55 + 4"),
        num("Qulay usulda hisoblang: $1 + 3 + 5 + 7 + 9$", "25",
            ["$1 + 9 = 10$, $3 + 7 = 10$.", "$10 + 10 + 5 = 25$."], 12, "qulay usul bilan hisoblang. 45 + 296 + 55 + 4"),
        num("x ga 120 ni qo‘shib, natijadan 540 ni ayirdik va 170 bilan 250 ning yig‘indisini oldik. x ni toping.", "840",
            ["$170 + 250 = 420$.", "$x + 120 - 540 = 420$.", "$x + 120 = 960$, $x = 840$."], 12, "x soniga 120 ni qo‘shib, natijadan 540 ni ayirib"),
        num("Tomoni 5 cm bo‘lgan AMNK kvadratning perimetri necha santimetr?", "20",
            ["Kvadratning $4$ ta tomoni teng.", "$5 + 5 + 5 + 5 = 20$ cm."], 12, "Tomoni 5 cm bo‘lgan AMNK kvadrat chizing."),
    ])

# 77-mavzu -------------------------------------------------------------
lesson(
    "To‘g‘ri to‘rtburchak va kvadratning burchaklari xossalari",
    figures=B.figs(13, 14),
    cards=[
        card("Teng burchaklar",
             "Bir burchakni ikkinchisining ustiga qo‘yganda uchlari va tomonlari to‘liq ustma-ust tushsa, burchaklar teng deb ataladi.\n\n"
             "To‘g‘ri to‘rtburchak va kvadratning barcha burchaklari teng.",
             13, "kvadratning barcha burchaklari teng", figs=[one(13, 3), one(13, 4)]),
        card("Teng shakllar",
             "Teng shakllar ustma-ust qo‘yilganda to‘liq mos tushadi. Rasmdagi shakllarni aylantirib solishtiring.",
             13, "Teng shakllarni toping.", figs=[one(13, 1), one(13, 2)]),
        card("Kitob supermuqovasi",
             "Supermuqova klapan, muqova, kitob qirrasi, ikkinchi muqova va klapandan iborat.",
             14, "Rassom kitob uchun rangli supermuqova qilishi kerak.", figs=[one(14, 1), one(14, 2)]),
    ],
    examples=[
        ex("Supermuqovaning eni",
           "Klapan 5 cm. Muqova klapandan 17 cm 5 mm katta, kitob qirrasi klapandan 2 cm 3 mm kichik. Qog‘ozning eni qancha bo‘lishi kerak?",
           ["Muqova: $5$ cm $+ 17$ cm $5$ mm $= 22$ cm $5$ mm.", "Qirra: $5$ cm $- 2$ cm $3$ mm $= 2$ cm $7$ mm.",
            "Klapan, muqova, qirra, muqova, klapan: $5 + 22$ cm $5$ mm $+ 2$ cm $7$ mm $+ 22$ cm $5$ mm $+ 5 = 57$ cm $7$ mm."],
           "57 cm 7 mm", 14, "Rassom kitob uchun rangli supermuqova qilishi kerak.", fig=one(14, 1)),
    ],
    qs=[
        ch("Qiymatlarni o‘sish tartibida joylang: A $752 + 197$, Y $134 + 378$, I $871 - 479$, E $604 - 108$, V $913 - 868$, K $354 + 499$, "
           "N $970 - 565$, T $267 + 376$. Kitobdagi naqsh qanday ataladi?",
           ["VINYETKA", "VINETKAY", "KAVINYET"],
           ["V $45$, I $392$, N $405$, E $496$, Y $512$, T $643$, K $853$, A $949$.", "V I N Y E T K A."],
           14, "kitobda matnning boshini yoki oxirini ajratib turuvchi naqsh", fig=one(14, 2)),
        num("Hisoblang: $780 - (350 - 198) + 217$", "845",
            ["Avval qavs: $350 - 198 = 152$.", "$780 - 152 = 628$.", "$628 + 217 = 845$."], 14, "Amallar tatibini ko‘rsating"),
        num("Hisoblang: $658 - 497 + (331 + 109)$", "601",
            ["Qavs: $331 + 109 = 440$.", "$658 - 497 = 161$.", "$161 + 440 = 601$."], 14, "Amallar tatibini ko‘rsating"),
        ch("43 dm 8 cm + □ = 8 m 2 dm 1 cm. Tushirib qoldirilgan qiymatni toping.", ["3 m 8 dm 3 cm", "4 m 8 dm 3 cm", "3 m 9 dm 3 cm"],
           ["$43$ dm $8$ cm $= 438$ cm, $8$ m $2$ dm $1$ cm $= 821$ cm.", "$821 - 438 = 383$ cm $= 3$ m $8$ dm $3$ cm."],
           14, "Tushirib qoldirilgan qiymatlarni"),
        ch("8 m 73 cm − □ = 2 m 8 cm. Tushirib qoldirilgan qiymatni toping.", ["6 m 65 cm", "6 m 81 cm", "10 m 81 cm"],
           ["$873 - 208 = 665$ cm.", "$665$ cm $= 6$ m $65$ cm."], 14, "Tushirib qoldirilgan qiymatlarni"),
        num("Ertaklar kitobiga 23 ta katta bezak, 37 ta ko‘p kichik bezak ishlangan. Jami nechta bezak?", "83",
            ["Kichik: $23 + 37 = 60$.", "$23 + 60 = 83$."], 14, "Ertaklar kitobiga 23 ta katta bezak"),
        num("Hisoblang: $(643 - 256) + (843 - 458)$", "772",
            ["$643 - 256 = 387$.", "$843 - 458 = 385$.", "$387 + 385 = 772$."], 14, "(643 - 256) + (843 - 458)"),
        ch("Tomonlari 14 cm va 6 cm bo‘lgan to‘g‘ri to‘rtburchakni teng ikki buklasak, burchaklari qanday tushadi?",
           ["Ustma-ust tushadi — burchaklar teng", "Ustma-ust tushmaydi", "Faqat ikkitasi ustma-ust tushadi"],
           ["To‘g‘ri to‘rtburchakning barcha burchaklari to‘g‘ri.", "Ular ustma-ust tushadi — teng."],
           13, "burchaklar teng deb ataladi"),
    ])

# 78-mavzu -------------------------------------------------------------
lesson(
    "To‘g‘ri burchak yasash: origami",
    figures=B.figs(15, 16),
    cards=[
        card("Goniya bilan to‘g‘ri burchak",
             "To‘g‘ri burchak yasash uchun goniyadan foydalanamiz: goniyaning to‘g‘ri burchagini tashkil etuvchi ikki tomoni bo‘ylab "
             "to‘g‘ri chiziqlar o‘tkazamiz. $\\angle AOB$ — to‘g‘ri burchak.",
             15, "To‘g‘ri burchak yasash uchun goniyadan foydalanish mumkin.", figs=[one(15, 3)]),
        card("To‘g‘ri burchakli uchburchak",
             "Agar uchburchakning burchaklaridan biri to‘g‘ri burchak bo‘lsa, u to‘g‘ri burchakli uchburchak deb ataladi.",
             15, "bunday uchburchak to‘g‘ri burchakli uchburchak deb ataladi", figs=[one(15, 5)]),
        card("Origami va uchburchaklar",
             "Kvadrat qog‘ozni buklab kuchukcha yasaymiz. Uchburchak maydonini rangli bo‘laklar bilan to‘ldirib ko‘ring.",
             15, "Yondosh mavzu: origamalar.", figs=[one(15, 1), one(15, 2)]),
    ],
    examples=[
        ex("Perimetrni topamiz",
           "To‘g‘ri burchakli uchburchakning tomonlari 6 cm va 8 cm, o‘lchanganda uchinchi tomoni 10 cm chiqdi. Perimetri qancha?",
           ["$6 + 8 + 10 = 24$ cm."], "24 cm", 15, "To‘g‘ri burchakli uchburchakning bir tomoni 6 cm", fig=one(15, 5)),
    ],
    qs=[
        ch("Rasmdagi origamida kvadratni ikki marta buklaganda (ikkinchi bosqich) qanday burchak hosil bo‘ladi?",
           ["To‘g‘ri burchak", "O‘tkir burchak", "O‘tmas burchak"],
           ["Kvadratning burchagi to‘g‘ri.", "Ikkinchi bosqichda uchburchakning pastki burchagi — to‘g‘ri burchak."],
           15, "Ikkinchi bosqichda qanday burchak hosil bo‘ladi?", fig=one(15, 2)),
        ch("Rasmdagi uchburchaklardan qaysi biri to‘g‘ri burchakli?", ["Yashil", "Qizil", "Ko‘k"],
           ["Qizilning hamma burchaklari o‘tkir.", "Ko‘kda bitta o‘tmas burchak bor.", "Yashilning yuqori burchagi — to‘g‘ri burchak."],
           15, "bunday uchburchak to‘g‘ri burchakli uchburchak deb ataladi", fig=one(15, 4)),
        num("519 va 134 yig‘indisidan 379 ni ayiring.", "274",
            ["$519 + 134 = 653$.", "$653 - 379 = 274$."], 16, "519 va 134 sonlari yig‘indisidan 379 sonini ayirish"),
        num("920 dan 251 va 198 ayirmasini ayiring.", "867",
            ["$251 - 198 = 53$.", "$920 - 53 = 867$."], 16, "920 sonidan 251 va 198 sonlari ayirmasini ayirish"),
        num("Bolalar 18 ta baqa, 16 ta qarg‘a va 11 ta oqqush shaklini yig‘ishdi. Qush shakllari baqalardan nechta ko‘p?", "9",
            ["Qushlar: $16 + 11 = 27$.", "$27 - 18 = 9$."], 16, "bolalar 18 ta baqa"),
        num("$a = 37$ bo‘lsa, $a + 29$ ni toping.", "66",
            ["$37 + 29 = 66$."], 16, "a 14 26 37 42 a + 29"),
        num("$b = 41$ bo‘lsa, $b - 37$ ni toping.", "4",
            ["$41 - 37 = 4$."], 16, "a 14 26 37 42 a + 29"),
        num("Davron son o‘yladi, uni 245 ga orttirib, keyin 99 ga kamaytirdi va 485 hosil bo‘ldi. U qaysi sonni o‘ylagan?", "339",
            ["Teskari amallar: $485 + 99 = 584$.", "$584 - 245 = 339$."], 16, "Davron bir son o‘yladi"),
        num("To‘g‘ri burchakli uchburchakning tomonlari 5 cm va 12 cm, uchinchi tomoni 13 cm. Perimetri necha santimetr?", "30",
            ["$5 + 12 + 13 = 30$ cm."], 16, "Daftaringizga tomonlari 5 cm va 12"),
    ])

# 79-mavzu -------------------------------------------------------------
lesson(
    "To‘g‘ri to‘rtburchak va kvadratning tomonlari xossalari",
    figures=B.figs(17, 18),
    cards=[
        card("Qarama-qarshi tomonlar teng",
             "To‘g‘ri to‘rtburchak va kvadratning qarama-qarshi tomonlari uzunliklari teng: $AB = CD$, $BC = AD$.\n\n"
             "Shuning uchun perimetr: $P = a + b + a + b$.",
             17, "qarama-qarshi tomonlari uzunliklari teng", figs=[one(17, 3)]),
        card("Maydonni to‘ldiring",
             "Kubiklardan yasalgan bo‘laklardan qaysilari maydonni to‘ldirishini o‘ylab ko‘ring.",
             17, "Yondosh mavzu: arxitektura.", figs=[one(17, 1)]),
    ],
    examples=[
        ex("Ulug‘bek madrasasi",
           "Madrasa rejasi 80 m ga 60 m, ichki hovlisi 33 m ga 33 m. Madrasa va hovlining perimetrlarini toping.",
           ["Madrasa: $80 + 60 + 80 + 60 = 280$ m.", "Hovli (kvadrat): $33 + 33 + 33 + 33 = 132$ m."],
           "280 m va 132 m", 17, "Madrasa perimetri va ichki hovli perimetrini toping.", fig=one(17, 2)),
    ],
    qs=[
        num("Daftarda tomonlari 12 va 6 katak bo‘lgan to‘g‘ri to‘rtburchak chizildi (1 katak = 5 mm). Perimetri necha santimetr?", "18",
            ["$12$ katak $= 6$ cm, $6$ katak $= 3$ cm.", "$6 + 3 + 6 + 3 = 18$ cm."], 17, "Tomonlari 12 va 6 katakdan iborat"),
        num("Qulay usulda hisoblang: $(67 + 55) + 33$", "155",
            ["$67 + 33 = 100$.", "$100 + 55 = 155$."], 18, "Qulay usul bilan hisoblang. (67 + 55) + 33"),
        num("Qulay usulda hisoblang: $163 - (63 + 12)$", "88",
            ["$163 - 63 = 100$.", "$100 - 12 = 88$."], 18, "Qulay usul bilan hisoblang. (67 + 55) + 33"),
        ch("Hisoblang: 60 dm 2 cm − 4 m 27 cm + 1 m 6 cm", ["2 m 81 cm", "3 m 81 cm", "2 m 71 cm"],
           ["$602 - 427 = 175$ cm.", "$175 + 106 = 281$ cm $= 2$ m $81$ cm."], 18, "Kichikroq o‘lchov birligiga keltiring va hisoblang."),
        num("Birinchi kun 285 dona, ikkinchi kun 165 dona ko‘p g‘isht keltirildi. 3 kunda 950 dona keltirildi. Uchinchi kun nechta?", "215",
            ["Ikkinchi kun: $285 + 165 = 450$.", "$285 + 450 = 735$.", "$950 - 735 = 215$."], 18, "Uy qurish uchun birinchi kun 285 dona"),
        ch("Taqqoslang: $258 - z$ … $300 - z$", ["<", ">", "="],
           ["$z$ bir xil.", "$258 < 300$, demak $258 - z < 300 - z$."], 18, "Taqqoslang. x + 535"),
        ch("Taqqoslang: $543 + b$ … $b + 543$", ["=", "<", ">"],
           ["Qo‘shiluvchilar o‘rni almashsa, yig‘indi o‘zgarmaydi."], 18, "Taqqoslang. x + 535"),
        num("To‘g‘ri to‘rtburchak tomonlari 8 cm va 4 cm. Tomoni 4 cm bo‘lgan kvadratning perimetri undan necha santimetr kichik?", "8",
            ["To‘rtburchak: $8 + 4 + 8 + 4 = 24$ cm.", "Kvadrat: $4 + 4 + 4 + 4 = 16$ cm.", "$24 - 16 = 8$ cm."],
            18, "Tomonlari 8 cm va 4 cm bo‘lgan to‘g‘ri to‘rtburchak yasang."),
        num("Qulay usulda hisoblang: $(234 + 187) + 166$", "587",
            ["$234 + 166 = 400$.", "$400 + 187 = 587$."], 18, "(234 + 187) + 166"),
    ])

# 80-mavzu -------------------------------------------------------------
lesson(
    "Katak qog‘ozga shakl yasash: haykaltaroshlik",
    figures=B.figs(19, 20),
    cards=[
        card("Katakli qog‘ozda chizamiz",
             "Katakli qog‘ozda to‘g‘ri to‘rtburchak va kvadratni kataklar bo‘yicha oson chizamiz: chiziqlar katak chiziqlari ustidan o‘tadi.",
             19, "Bu xomaki nusxa qanday qismlardan tashkil topgan?", figs=[one(19, 2)]),
        card("Qiyshiq to‘r",
             "Haykaltarosh qiyshiq to‘rga shakl chizdi. Daftarga ko‘chirib, qanday shakl ekanini aniqlang.",
             19, "Haykaltarosh qiyshiq to‘rga shakl chizdi.", figs=[one(19, 3)]),
        card("Kubiklar minorasi",
             "Kubiklar minorasiga yuqoridan qarab, har bir katakda nechta kubik borligini aniqlang.",
             19, "Yondosh mavzu: haykaltaroshlik.", figs=[one(19, 1)]),
    ],
    examples=[
        ex("Haykal karkasi",
           "Haykalning qo‘llariga 3 m 2 dm 8 cm, tanasiga 2 m 3 dm, oyoqlariga 1 m 1 dm 6 cm sim ketdi. Jami qancha sim ketgan?",
           ["Santimetrga: $328 + 230 + 116$.", "$328 + 230 = 558$, $558 + 116 = 674$ cm.", "$674$ cm $= 6$ m $7$ dm $4$ cm."],
           "6 m 7 dm 4 cm", 19, "Haykalning qo‘llariga 3 m 2 dm 8 cm"),
    ],
    qs=[
        num("Kvadratning nechta simmetriya o‘qi bor?", "4",
            ["Ikkita o‘q — qarama-qarshi tomonlar o‘rtalaridan.", "Ikkita o‘q — diagonallar bo‘ylab.", "Jami $4$ ta."],
            19, "Uning nechta simmetriya o‘qi bor?"),
        num("Rasmdagi jadval: loydan $x + 245$ ta haykal bor edi, 132 tasi sotildi, 280 tasi qoldi. $x$ ni toping.", "167",
            ["$x + 245 - 132 = 280$.", "$x + 245 = 412$.", "$x = 167$."], 20, "Jadval bo‘yicha uchta tenglama tuzing", fig=one(20, 1)),
        num("Rasmdagi jadval: gipsdan 603 ta bor edi, $y + 18$ tasi sotildi, 415 tasi qoldi. $y$ ni toping.", "170",
            ["$603 - 415 = 188$ sotilgan.", "$y + 18 = 188$, $y = 170$."], 20, "Jadval bo‘yicha uchta tenglama tuzing", fig=one(20, 1)),
        num("Rasmdagi jadval: yog‘ochdan 841 ta bor edi, $501 - z$ tasi sotildi, 433 tasi qoldi. $z$ ni toping.", "93",
            ["$841 - 433 = 408$ sotilgan.", "$501 - z = 408$, $z = 93$."], 20, "Jadval bo‘yicha uchta tenglama tuzing", fig=one(20, 1)),
        ch("465 ta haykalchadan 132 tasi yong‘oqdan, 87 tasi qayrag‘ochdan, qolgani emandan. Emandanmi yoki yong‘oqdanmi ko‘p va qancha?",
           ["Emandan, 114 taga ko‘p", "Yong‘oqdan, 114 taga ko‘p", "Emandan, 246 taga ko‘p"],
           ["Emandan: $465 - 132 - 87 = 246$.", "$246 - 132 = 114$."], 20, "Suvenir do‘konida 465 ta yog‘och haykalcha"),
        num("$275 + 359 = 634$ ekanini bilib, $634 - 357$ ni toping.", "277",
            ["$634 - 359 = 275$.", "Ayriluvchi $2$ ga kam — ayirma $2$ ga ko‘p: $277$."], 20, "275 + 359 = 634 ekanini bilgan holda"),
        num("$275 + 359 = 634$ ekanini bilib, $624 - 275$ ni toping.", "349",
            ["$634 - 275 = 359$.", "Kamayuvchi $10$ ga kam — ayirma $10$ ga kam: $349$."], 20, "275 + 359 = 634 ekanini bilgan holda"),
        num("Tenglamani yeching: $(254 + x) + 165 = 665$", "246",
            ["$254 + x = 665 - 165 = 500$.", "$x = 500 - 254 = 246$."], 20, "(254 + x) + 165 = 665"),
        num("Tenglamani yeching: $800 - (123 + y) = 209$", "468",
            ["$123 + y = 800 - 209 = 591$.", "$y = 591 - 123 = 468$."], 20, "(254 + x) + 165 = 665"),
    ])

# 81-mavzu -------------------------------------------------------------
lesson(
    "Yuz tushunchasi: mozaika",
    figures=B.figs(21, 22),
    cards=[
        card("Yuz",
             "Yuz — bu shakl tekislikda qancha joyni egallashini ko‘rsatuvchi kattalik.\n\n"
             "Qaysi shakl ko‘proq joy egallashini bilish uchun ikkala shaklni bir xil o‘lchov bilan o‘lchaymiz. "
             "Masalan, $e$ katakcha bilan: yuz $= 8e$.",
             21, "Yuz - bu shakl tekslikda qancha joyni egalashini", figs=[one(21, 3)]),
        card("Kubiklar va mozaika",
             "Kubiklar minorasiga yuqoridan qarab har bir katakdagi kubiklarni sanang.",
             21, "Yondosh mavzu: mozaika.", figs=[one(21, 1)]),
    ],
    examples=[
        ex("Mozaikadagi plitkalar",
           "Devordagi mozaika 10 qator, har qatorda 10 ta plitka. Necha xil rangdagi va jami nechta plitka bor?",
           ["Ranglar: qizil, sariq, havorang — $3$ xil.", "$10$ qatorda $10$ tadan: $10 + 10 + … + 10 = 100$."],
           "3 xil rang, 100 ta plitka", 21, "Nechta turli rangdagi plitkalardan va jami nechta plitkadan", fig=one(21, 2)),
    ],
    qs=[
        num("Rasmdagi katta shaklda nechta $a$ to‘rtburchak bor?", "8",
            ["Shakl $4$ ustun va $2$ qatordan iborat.", "$4 + 4 = 8$ ta $a$."], 21, "Shaklda necha a, b va", fig=one(21, 4)),
        num("Shu shaklda nechta $b$ uchburchak bor?", "16",
            ["Har bir $a$ to‘rtburchak $2$ ta $b$ uchburchakka bo‘lingan.", "$8$ ta $a$ — $16$ ta $b$."], 21, "Shaklda necha a, b va", fig=one(21, 4)),
        num("Shu shaklda nechta $c$ to‘rtburchak bor?", "4",
            ["$c$ — ikkita $a$ ning ustma-ust qo‘yilgani.", "$8 : 2$ — $4$ ta $c$ (har ustunda bittadan)."],
            21, "Shaklda necha a, b va", fig=one(21, 4)),
        ch("Rasmdagi shakllarning yuzini $e$ bilan o‘lchang. Qaysi shaklning yuzi katta?", ["Pushti — 9e", "Binafsha — 8e", "Ko‘k — 8e"],
           ["Pushti: $2 + 5 + 2 = 9$ katak.", "Binafsha: $3 + 2 + 3 = 8$ katak.", "Ko‘k: $4 + 4 = 8$ katak."],
           21, "Ushbu shakllarning yuzlarini e o‘lchov bilan o‘lchang.", fig=one(21, 5)),
        num("Bo‘yi 5 katak, eni 4 katak bo‘lgan to‘g‘ri to‘rtburchakning yuzi necha katak?", "20",
            ["$4$ qator, har birida $5$ katak.", "$5 + 5 + 5 + 5 = 20$."], 22, "Bo‘yi 5 katak va eni 4 katak"),
        num("Tenglamani yeching: $(x + 760) - 334 = 615$", "189",
            ["$x + 760 = 615 + 334 = 949$.", "$x = 949 - 760 = 189$."], 22, "Tenglamalarni yeching. (x + 760)"),
        ch("$540 + 376 - (560 + (834 - 659))$ ni hisoblang; natijalarni hosil bo‘lish tartibida qo‘ying: SH 175, I 735, A 181, SH 916. "
           "Mozaika ko‘proq nimadan yasaladi?", ["SHISHA", "SHASHI", "ASHISH"],
           ["$834 - 659 = 175$ (SH).", "$560 + 175 = 735$ (I).", "$540 + 376 = 916$ (SH).", "$916 - 735 = 181$ (A)."],
           22, "Mozaika elementlari ko‘proq nimalardan hosil qilinishini aniqlang."),
        num("Ustaga 218 ta ko‘k detal kerak, bu yashildan 97 ta ko‘p va oqdan 35 ta kam. Jami nechta detal?", "592",
            ["Yashil: $218 - 97 = 121$.", "Oq: $218 + 35 = 253$.", "$218 + 121 + 253 = 592$."], 22, "ustaga 218 ta ko‘k detal kerak bo‘ldi"),
        ch("Tomonlari 10 cm va 4 cm bo‘lgan to‘g‘ri to‘rtburchak va tomoni 6 cm bo‘lgan kvadrat. Qaysisining yuzi katta?",
           ["To‘g‘ri to‘rtburchakniki", "Kvadratniki", "Teng"],
           ["Daftar katagi $5$ mm: to‘rtburchak $20$ ga $8$ katak — $160$ katak.", "Kvadrat $12$ ga $12$ katak — $144$ katak.",
            "$160 > 144$."], 22, "Daftaringizga tomonlari 10 cm va 4 cm"),
        num("Bir devorga 236 ta plitka ishlatildi, bu ikkinchisidan 128 ta kam. 720 ta plitka olingan bo‘lsa, nechtasi qoldi?", "120",
            ["Ikkinchi devor: $236 + 128 = 364$.", "$236 + 364 = 600$.", "$720 - 600 = 120$."], 22, "bir devorga 236 ta plitka ishlatildi"),
    ])

# 82-mavzu -------------------------------------------------------------
lesson(
    "Katak qog‘ozdagi yuzni hisoblash: devoriy rasm",
    figures=B.figs(23, 24),
    cards=[
        card("Paletka",
             "Shaklning yuzi ko‘pincha paletka yordamida hisoblanadi. Paletka — kvadratlarga bo‘lingan shaffof plyonka. "
             "Har bir kvadrat birlik o‘lchov $e$ ni bildiradi.",
             23, "Shaklning yuzi ko‘pincha paletka yordamida hisoblanadi.", figs=[one(23, 4)]),
        card("Butun va yarim kataklar",
             "Shakl ichidagi butun kataklarni sanaymiz. Ikki yarim katak — bitta butun katak. "
             "Yuz $=$ butun kataklar $+$ yarim kataklar soni $: 2$.",
             23, "Shakl ichiga tushgan butun kataklarni bo‘yang."),
    ],
    examples=[
        ex("Uycha shaklining yuzi",
           "Rasmdagi uycha: pastki qismi 4 ga 4 katak, tomi uchburchak. Tomda 12 ta butun va 8 ta yarim katak bor. Shaklning yuzi necha katak?",
           ["Pastki qism: $4 + 4 + 4 + 4 = 16$ katak.", "Tom: $12$ butun va $8$ yarim $= 12 + 4 = 16$ katak.", "$16 + 16 = 32$ katak."],
           "32 katak", 23, "Shakl ichiga tushgan butun kataklarni bo‘yang.", fig=one(23, 3)),
    ],
    qs=[
        ch("Rasmdagi cho‘plardan bittasini olib, to‘g‘ri tenglik hosil qiling.", ["2 + 3 = 5", "2 + 8 = 10", "2 + 9 = 11"],
           ["$9$ dan yuqori chap cho‘pni olsak, $3$ hosil bo‘ladi.", "$2 + 3 = 5$ — to‘g‘ri."],
           23, "Bitta cho‘pni shunday olingki", fig=one(23, 1)),
        num("Rasmdagi gulning havorang gulbarglari uchun nechta plitka kerak?", "20",
            ["Qatorlar bo‘yicha: $3 + 5 + 4 + 5 + 3 = 20$ (o‘rtadagi sariq katak hisobga olinmaydi)."],
            23, "Unga har bir gul uchun nechta plitka kerak bo‘ladi?", fig=one(23, 2)),
        num("Shu gulning yashil poyasi va barglari uchun nechta plitka kerak?", "15",
            ["Qatorlar bo‘yicha: $1 + 1 + 3 + 5 + 3 + 1 + 1 = 15$."],
            23, "Unga har bir gul uchun nechta plitka kerak bo‘ladi?", fig=one(23, 2)),
        num("Butun gulning yuzi necha katak?", "36",
            ["Havorang $20$, sariq $1$, yashil $15$.", "$20 + 1 + 15 = 36$."],
            23, "Unga har bir gul uchun nechta plitka kerak bo‘ladi?", fig=one(23, 2)),
        ch("Faqat sonli ifodalarni hisoblang va qiymatlarni kamayish tartibida joylang: A $108 + 107$, K $727 - 439$, S $282 + 251$, "
           "E $800 - 176$, R $702 + 182$, F $277 + 684$. Devorga chizish usulining nomi qanday?",
           ["FRESKA", "FRESAK", "SKARFE"],
           ["F $961$, R $884$, E $624$, S $533$, K $288$, A $215$.", "F R E S K A."], 24, "devor rasmi turlaridan birining nomini bilib oling"),
        num("Aziz 45 ta fotosurat oldi, bu Loladan 28 ta kam. Ikkalasi jami nechta surat olgan?", "118",
            ["Lola: $45 + 28 = 73$.", "$45 + 73 = 118$."], 24, "Aziz 45 ta fotosurat oldi"),
        num("$x = 657$, $y = 298$, $t = 357$ bo‘lsa, $(x + y) - t$ ni toping.", "598",
            ["$657 + 298 = 955$.", "$955 - 357 = 598$."], 24, "ifodaning qiymatini toping."),
        num("$t - (235 + x) + 189$ ni hisoblang, bunda $t = 800$, $x = 127$.", "627",
            ["$235 + 127 = 362$.", "$800 - 362 = 438$.", "$438 + 189 = 627$."], 24, "bunda t = 800, x = 127"),
        num("$m + (n - 220) - 48$ ni hisoblang, bunda $m = 198$, $n = 419$.", "349",
            ["$419 - 220 = 199$.", "$198 + 199 = 397$.", "$397 - 48 = 349$."], 24, "bunda m = 198, n = 419"),
    ])

# 83-mavzu -------------------------------------------------------------
lesson(
    "Yuz o‘lchov birliklari: applikatsiya",
    figures=B.figs(25, 26),
    cards=[
        card("Kvadrat santimetr, detsimetr, metr",
             "Kvadrat santimetr — tomoni $1$ cm bo‘lgan kvadrat: $1\\ \\text{cm}^2$.\n\n"
             "Kvadrat detsimetr — tomoni $1$ dm bo‘lgan kvadrat: $1\\ \\text{dm}^2$.\n\n"
             "Kvadrat metr — tomoni $1$ m bo‘lgan kvadrat: $1\\ \\text{m}^2$.",
             25, "Kvadrat santimetr - tomoni 1 cm bo‘lgan kvadrat.", figs=[one(25, 2)]),
        card("Birliklar orasidagi bog‘lanish",
             "$1\\ \\text{dm}^2 = 100\\ \\text{cm}^2$ (tomoni $10$ cm, $10$ qator $10$ tadan).\n\n"
             "$1\\ \\text{m}^2 = 100\\ \\text{dm}^2$.",
             25, "Tomoni 1 dm bo‘lgan kvadrat yasang."),
        card("Harflar va qo‘llar",
             "Katakli qog‘ozdagi harflarning yuzini kataklarda sanang. Qo‘l rasmlari ortidagi sonlarni toping.",
             25, "Harflarning yuzlarini kvadrat santimetrlarda o‘lchang.", figs=[one(25, 3), one(25, 1)]),
    ],
    examples=[
        ex("1 dm² da nechta cm²?",
           "Tomoni 1 dm bo‘lgan kvadratni tomoni 1 cm bo‘lgan kvadratchalarga bo‘ldik. Nechta kvadratcha hosil bo‘ldi?",
           ["$1$ dm $= 10$ cm: $10$ qator, har birida $10$ ta.", "$10 + 10 + … + 10 = 100$ kvadratcha."],
           "100 ta", 25, "Tomoni 1 dm bo‘lgan kvadrat yasang."),
    ],
    qs=[
        num("$8\\ \\text{m}^2$ necha $\\text{dm}^2$?", "800",
            ["$1\\ \\text{m}^2 = 100\\ \\text{dm}^2$.", "$8$ ta $100$ — $800$."], 26, "Amallarni bajaring. 454 cm2"),
        num("$7\\ \\text{m}^2\\ 63\\ \\text{dm}^2$ necha $\\text{dm}^2$?", "763",
            ["$7\\ \\text{m}^2 = 700\\ \\text{dm}^2$.", "$700 + 63 = 763$."], 26, "Amallarni bajaring. 454 cm2"),
        num("$5\\ \\text{dm}^2\\ 17\\ \\text{cm}^2$ necha $\\text{cm}^2$?", "517",
            ["$5\\ \\text{dm}^2 = 500\\ \\text{cm}^2$.", "$500 + 17 = 517$."], 26, "Amallarni bajaring. 454 cm2"),
        num("Hisoblang: $920\\ \\text{dm}^2 - 475\\ \\text{dm}^2$ (javob $\\text{dm}^2$ da)", "445",
            ["$920 - 475 = 445$."], 26, "Amallarni bajaring. 454 cm2 + 218 cm2"),
        ch("Ishchi qism $40\\ \\text{dm}^2$, Dilnoza $18\\ \\text{dm}^2$ ni to‘ldirdi. Ishning yarmini bajardim deyishi mumkinmi?",
           ["Yo‘q, yarmi 20 dm², u 18 dm² bajardi", "Ha, yarmidan ko‘pini bajardi", "Ha, aynan yarmini bajardi"],
           ["Yarmi: $20 + 20 = 40$, ya’ni $20\\ \\text{dm}^2$.", "$18 < 20$ — hali yarmi emas.", "Yana $40 - 18 = 22\\ \\text{dm}^2$ qoldi."],
           26, "Ishchi qismning yuzi 40 dm2."),
        num("Sxema: bo‘yaldi $367\\ \\text{m}^2$, qolgani undan $32\\ \\text{m}^2$ kam. Hammasi necha $\\text{m}^2$?", "702",
            ["Qoldi: $367 - 32 = 335$.", "$367 + 335 = 702\\ \\text{m}^2$."], 26, "Masalani sxema bo‘yicha yeching.", fig=one(26, 1)),
        num("Hisoblang: $2\\ \\text{m}^2 + 65\\ \\text{dm}^2$ (javob $\\text{dm}^2$ da)", "265",
            ["$2\\ \\text{m}^2 = 200\\ \\text{dm}^2$.", "$200 + 65 = 265$."], 26, "Amallarni bajaring. 725 m2"),
        num("Hisoblang: $6\\ \\text{dm}^2 - 41\\ \\text{cm}^2$ (javob $\\text{cm}^2$ da)", "559",
            ["$6\\ \\text{dm}^2 = 600\\ \\text{cm}^2$.", "$600 - 41 = 559$."], 26, "Amallarni bajaring. 725 m2"),
    ])

# 84-mavzu -------------------------------------------------------------
lesson(
    "Masalalar yechish: ganch o‘ymakorligi",
    figures=B.figs(27, 28),
    cards=[
        card("Ganch naqshlari",
             "Ganchkor ustalar o‘simlik va geometrik naqshlardan foydalanadilar: kvadrat, romb, doira, oltiburchak, sakkiz qirrali yulduz.",
             27, "Ganchkorlar qanday geometrik shakllardan foydalanishlarini ayting.", figs=[one(27, 3)]),
        card("Shakllar yuzini o‘lchaymiz",
             "Har bir shaklning yuzini o‘zining $e$ o‘lchovi bilan o‘lchaymiz: kvadratcha, oltiburchakcha yoki uchburchakcha.",
             27, "Shaklarning yuzlarini berilgan o‘lchov bilan o‘lchang.", figs=[one(27, 4)]),
    ],
    examples=[
        ex("Devor perimetri va yuzi",
           "Devorning eni 6 m, balandligi 4 m. Perimetri va yuzini toping.",
           ["Perimetr: $6 + 4 + 6 + 4 = 20$ m.", "Yuz: $4$ qator, har birida $6$ ta $1\\ \\text{m}^2$: $6 + 6 + 6 + 6 = 24\\ \\text{m}^2$."],
           "20 m va 24 m²", 27, "Bu devorning perimetri qanchaga teng?", fig=one(27, 2)),
    ],
    qs=[
        ch("Rasmdagi cho‘plardan bittasini olib, to‘g‘ri tenglik hosil qiling.", ["6 − 5 = 1", "9 − 5 = 4", "8 − 7 = 1"],
           ["$8$ dan yuqori o‘ng cho‘pni olsak, $6$ hosil bo‘ladi.", "$6 - 5 = 1$ — to‘g‘ri."],
           27, "Bitta cho‘pni shunday olingki", fig=one(27, 1)),
        num("Rasmdagi ko‘k shaklning yuzi nechta $e$?", "11",
            ["O‘rta ustun: $5$ ta.", "O‘rta qatorda yana $2$ ta.", "Burchaklarda $4$ ta.", "$5 + 2 + 4 = 11$."],
            27, "Shaklarning yuzlarini berilgan o‘lchov bilan o‘lchang.", fig=one(27, 4)),
        ch("Hisoblang: 56 dm 7 cm + 1 m 28 cm", ["6 m 95 cm", "5 m 95 cm", "6 m 85 cm"],
           ["$567 + 128 = 695$ cm.", "$695$ cm $= 6$ m $95$ cm."], 27, "Hisoblang. 56 dm 7 cm + 1 m 28 cm"),
        num("Hisoblang: $9\\ \\text{m}^2 - 165\\ \\text{dm}^2$ (javob $\\text{dm}^2$ da)", "735",
            ["$9\\ \\text{m}^2 = 900\\ \\text{dm}^2$.", "$900 - 165 = 735$."], 27, "Hisoblang. 56 dm 7 cm + 1 m 28 cm"),
        num("Bir guruhda 42 o‘ymakor, ikkinchisida 16 nafar kam. Jami nechta o‘ymakor?", "68",
            ["Ikkinchi: $42 - 16 = 26$.", "$42 + 26 = 68$."], 28, "bir guruhida 42 o‘ymakor"),
        ch("Rasmdagi jadval bo‘yicha qaysi usta uzoqroq ishlagan?", ["Ikkinchi usta, 10 minut ko‘p", "Birinchi usta, 10 minut ko‘p", "Teng"],
           ["Birinchi: $9$ h $30$ min $+ 11$ h $20$ min $+ 10$ h $40$ min $= 31$ h $30$ min.",
            "Ikkinchi: $9$ h $50$ min $+ 10$ h $40$ min $+ 11$ h $10$ min $= 31$ h $40$ min."],
           28, "Qaysi usta uzoqroq ishlaganini aniqlang.", fig=one(28, 1)),
        num("Qulay usulda: 87 va 19 yig‘indisiga 13 ni qo‘shing.", "119",
            ["$87 + 13 = 100$.", "$100 + 19 = 119$."], 28, "87 va 19 sonlari yig‘indisiga 13 ni qo‘shish"),
        num("Qulay usulda: 165 dan 82 va 65 yig‘indisini ayiring.", "18",
            ["$165 - 65 = 100$.", "$100 - 82 = 18$."], 28, "165 sonidan 82 va 65 sonlari yig‘indisini ayirish"),
        ch("Yetishmayotgan raqamlarni qo‘ying: 8□ − □9 = 68", ["87 − 19 = 68", "86 − 18 = 68", "88 − 20 = 68"],
           ["Birliklar: $□ - 9$ oxiri $8$ — kamayuvchida $7$ ($17 - 9 = 8$).", "O‘nliklar: $7 - □ = 6$ — ayriluvchida $1$.", "$87 - 19 = 68$."],
           28, "Yetishmayotgan raqamlarni"),
        num("Amir 248 ta oltiburchak va undan 119 ta kam kvadrat sanadi, yana 186 ta doira ko‘rdi. Nechta ko‘pburchak sanagan?", "377",
            ["Kvadratlar: $248 - 119 = 129$.", "Doira ko‘pburchak emas.", "$248 + 129 = 377$."], 28, "248 ta oltiburchakni sanadi"),
    ])

# Mavzu bo'yicha yakuniy dars -----------------------------------------
lesson(
    "Mavzu bo‘yicha yakuniy dars: men va san’at",
    figures=B.figs(29, 30),
    cards=[
        card("Festival",
             "Festival — bu musiqa, teatr, estrada, sirk yoki kino san’ati yutuqlarini namoyish etuvchi bayram. "
             "Festivalda ko‘rgazmalar, konsertlar va taniqli odamlar bilan uchrashuvlar bo‘ladi.",
             29, "Festival - bu musiqa, teatr, estrada, sirk yoki kino"),
        card("O‘tkir burchaklar",
             "Bo‘lim bo‘yicha takrorlash: o‘tkir, to‘g‘ri va o‘tmas burchaklarni ajrating.",
             30, "13 m va 9 m bo‘lgan to‘g‘ri to‘rtburchak", figs=[one(30, 1)]),
    ],
    examples=[
        ex("Chipta yuzi",
           "Festival chiptasi tomonlari 9 cm va 6 cm bo‘lgan to‘g‘ri to‘rtburchak. Uning yuzi necha kvadrat santimetr?",
           ["$6$ qator, har birida $9$ ta $1\\ \\text{cm}^2$.", "$9 + 9 + 9 + 9 + 9 + 9 = 54\\ \\text{cm}^2$."],
           "54 cm²", 29, "Festivalga kirish chiptasining tomonlari 9 cm va 6 cm"),
    ],
    qs=[
        ch("Qaysi ifodaning qiymati uch xonali son: Raqs $267 - 178$, Grafika $905 - 237$, Kino $36 + 19$?", ["Grafika", "Raqs", "Kino"],
           ["Raqs: $89$, Kino: $55$ — ikki xonali.", "Grafika: $668$ — uch xonali."], 29, "Chap ustunga barcha ikki xonali sonlarni"),
        ch("Uch xonali sonlar ustuniga Haykaltaroshlik, Grafika va Rassomlik tushdi. Ularda qanday umumiylik bor?",
           ["Tasviriy san’at turlari", "Sahna san’ati turlari", "Musiqa turlari"],
           ["$317 + 184 = 501$, $905 - 237 = 668$, $120 + 189 = 309$.", "Bular ko‘z bilan ko‘riladigan tasviriy san’at."],
           29, "Chap ustunga barcha ikki xonali sonlarni"),
        ch("Rasmdagi shakllarni yuzi kichigidan kattasiga qarab joylang. Qaysi maydon nomi chiqadi?", ["REGISTON", "SIGNORET", "ROSTING"],
           ["Har bir shaklning kataklarini sanaymiz.", "Kichigidan kattasiga: R, E, G, I, S, T, O, N.", "REGISTON — “Sharq taronalari” o‘tadigan maydon."],
           29, "Eng kichik yuzga ega bo‘lgan shakldagi harfdan", fig=one(29, 1)),
        num("Ko‘cha sahnasi tomonlari 13 m va 9 m bo‘lgan to‘g‘ri to‘rtburchak. Perimetri necha metr?", "44",
            ["$13 + 9 + 13 + 9 = 44$ m."], 30, "13 m va 9 m bo‘lgan to‘g‘ri to‘rtburchak"),
        ch("Qaysi shahar uchun qiymat $714\\ \\text{dm}^2$ dan katta, $832\\ \\text{dm}^2$ dan kichik? "
           "Namangan $4\\ \\text{m}^2\\ 63\\ \\text{dm}^2 + 3\\ \\text{m}^2\\ 72\\ \\text{dm}^2$, Buxoro $9\\ \\text{m}^2\\ 24\\ \\text{dm}^2 - 1\\ \\text{m}^2\\ 68\\ \\text{dm}^2$, "
           "Samarqand $3\\ \\text{m}^2\\ 27\\ \\text{dm}^2 + 3\\ \\text{m}^2\\ 69\\ \\text{dm}^2$.",
           ["Buxoro", "Namangan", "Samarqand"],
           ["Namangan: $463 + 372 = 835$ — katta.", "Buxoro: $924 - 168 = 756$ — mos.", "Samarqand: $327 + 369 = 696$ — kichik."],
           30, "714 dm2 dan katta, biroq 832 dm2 dan kichik"),
        num("Xiva: $8\\ \\text{m}^2\\ 35\\ \\text{dm}^2 - 4\\ \\text{m}^2\\ 56\\ \\text{dm}^2$. Natija necha $\\text{dm}^2$?", "379",
            ["$835 - 456 = 379\\ \\text{dm}^2$."], 30, "714 dm2 dan katta, biroq 832 dm2 dan kichik"),
    ])

finish()
