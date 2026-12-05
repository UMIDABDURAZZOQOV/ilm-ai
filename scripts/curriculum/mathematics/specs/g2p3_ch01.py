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

finish()
