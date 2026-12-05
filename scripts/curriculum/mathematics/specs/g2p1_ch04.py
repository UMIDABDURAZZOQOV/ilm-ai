"""Matematika 2-sinf, 1-qism: kitobdagi 30-39-mavzular va yakuniy dars, 30-40-darslar. PDF 63-84."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 1)
one = B.one

start("math-uz-g2-p1", 4, "Ustun ko‘rinishida hisoblash va xossalar",
      "grade2/g2p1-ch04-ustun-xossalar.json", first=30)

# 30-mavzu -------------------------------------------------------------
lesson(
    "Ustun ko‘rinishida qo‘shish",
    figures=B.figs(63, 64),
    cards=[
        card("Ustunda xonadan o‘tib qo‘shish", "Birliklarni birliklar ostiga, o‘nliklarni o‘nliklar ostiga yozamiz.\n\n"
             "$28 + 36$: birliklar $8 + 6 = 14$. 4 ni birliklar ostiga yozamiz, 1 o‘nlikni o‘nliklar ustiga. "
             "O‘nliklar: $2 + 3 + 1 = 6$. Javob: $64$.",
             63, "Birliklarni birliklar ostiga, o‘nliklarni o‘nliklar ostiga yozaman.", figs=[one(63, 2)]),
        card("Qulay usulda qo‘shish", "Avval yaxlit o‘nlik beradigan sonlarni qo‘shamiz:\n\n"
             "$35 + 5 + 19 = (35 + 5) + 19 = 40 + 19 = 59$.",
             63, "Qulay usulda hisoblang. 35 + 5 + 19"),
    ],
    examples=[
        ex("So‘z yodlash",
           "Kecha Madina ingliz tilida 15 ta so‘z, bugun 18 ta so‘z yod oldi. Ikki kunda nechta so‘z yod oldi?",
           ["Birliklar: $5 + 8 = 13$ — 3 ni yozamiz, 1 o‘nlik o‘tadi.", "O‘nliklar: $1 + 1 + 1 = 3$.", "$15 + 18 = 33$."],
           "33 ta so‘z", 63, "Kecha Madina ingliz tilida 15 ta so‘z"),
    ],
    qs=[
        num("Ustun ko‘rinishida hisoblang: $48 + 29 = ?$", "77",
            ["Birliklar: $8 + 9 = 17$ — 7 ni yozamiz, 1 o‘nlik o‘tadi.", "O‘nliklar: $4 + 2 + 1 = 7$.", "Javob: $77$."],
            63, "Misolni daftaringizda ustun ko‘rinishida yeching."),
        num("Ustun ko‘rinishida hisoblang: $37 + 18 = ?$", "55",
            ["Birliklar: $7 + 8 = 15$ — 5 ni yozamiz, 1 o‘nlik o‘tadi.", "O‘nliklar: $3 + 1 + 1 = 5$.", "Javob: $55$."],
            63, "Misolni daftaringizda ustun ko‘rinishida yeching."),
        num("Qulay usulda hisoblang: $63 + 18 + 7 = ?$", "88",
            ["$63 + 7 = 70$.", "$70 + 18 = 88$."], 63, "Qulay usulda hisoblang. 35 + 5 + 19"),
        num("Qulay usulda hisoblang: $19 + 35 + 1 = ?$", "55",
            ["$19 + 1 = 20$.", "$20 + 35 = 55$."], 63, "Qulay usulda hisoblang. 35 + 5 + 19"),
        ch("Sakkizburchakdagi sonlar: 6, 10, 14, 18, 22, 26, 30, … Bo‘sh katakda qaysi son?",
           ["34", "32", "38"],
           ["Har bir son oldingisidan 4 ta ko‘p.", "$30 + 4 = 34$."], 63, "Yondosh mavzu: Til o‘rganish", fig=one(63, 1)),
        ch("Taqqoslang: 4 dm 5 cm … 45 dm", ["<", ">", "="],
           ["4 dm 5 cm = 45 cm.", "45 cm kichik 45 dm dan."], 64, "Taqqoslang. 4 dm 5 cm"),
        ch("Taqqoslang: 7 dm 8 cm … 78 cm", ["=", "<", ">"],
           ["7 dm = 70 cm.", "70 cm + 8 cm = 78 cm."], 64, "Taqqoslang. 4 dm 5 cm"),
        num("Diagrammada 2-“B” sinfda nechta o‘quvchi o‘qiydi?", "35",
            ["Ingliz tili: 20, nemis tili: 15.", "$20 + 15 = 35$."], 64,
            "Diagrammada sinfda qancha o‘quvchi ingliz tilini", fig=one(64, 1)),
        num("Diagramma bo‘yicha: jami nechta ikkinchi sinf o‘quvchisi ingliz tilini o‘rganadi?", "60",
            ["Qizil ustunlar: 15, 20, 20, 5.", "$15 + 20 + 20 + 5 = 60$."], 64,
            "Necha nafar ikkinchi sinf o‘quvchisi ingliz tilini o‘rganadi", fig=one(64, 1)),
        num("Guruhlash xossasidan foydalanib hisoblang: $21 + 14 + 39 = ?$", "74",
            ["$21 + 39 = 60$.", "$60 + 14 = 74$."], 64, "Qo‘shishning guruhlash xossasidan foydalanib"),
    ])

# 31-mavzu -------------------------------------------------------------
lesson(
    "Qo‘shishning xossalari",
    figures=B.figs(65, 66),
    cards=[
        card("O‘rin almashtirish xossasi", "Qo‘shiluvchilarning o‘rni almashsa, yig‘indi o‘zgarmaydi: $9 + 22 = 22 + 9 = 31$.\n\n"
             "Ustun shaklida qo‘shishda katta songa kichik son qo‘shiladi.",
             65, "Ustun shaklida qo‘shishda katta songa kichik son qo‘shiladi.", figs=[one(65, 2)]),
        card("Guruhlash xossasi", "Qulay juftlikni avval qo‘shamiz:\n\n"
             "$25 + 29 + 31 = 25 + (29 + 31) = 25 + 60 = 85$.",
             65, "Qo‘shishning guruhlash xossasidan foydalaning.", figs=[one(65, 3)]),
    ],
    examples=[
        ex("Olma hosili",
           "O‘tgan yili olma daraxtidan 9 kg, bu yil 22 kg olma terildi. Ikki yilda jami qancha?",
           ["O‘rin almashtiramiz: $22 + 9$.", "$22 + 9 = 31$."],
           "31 kg", 65, "bitta olma daraxtidan 9 kilogramm"),
    ],
    qs=[
        num("O‘rin almashtirish xossasidan foydalaning: $7 + 25 = ?$", "32",
            ["$7 + 25 = 25 + 7$.", "$25 + 7 = 32$."], 65, "Qo‘shishning o‘rin almashtirish xossasidan foydalanib"),
        num("O‘rin almashtirish xossasidan foydalaning: $8 + 85 = ?$", "93",
            ["$8 + 85 = 85 + 8$.", "$85 + 8 = 93$."], 65, "Qo‘shishning o‘rin almashtirish xossasidan foydalanib"),
        ch("Qoida bo‘yicha $9 + 64$ ni ustunda qanday yozish kerak?",
           ["$64 + 9$", "$9 + 64$", "$46 + 9$"],
           ["Ustun shaklida katta songa kichik son qo‘shiladi.", "Katta son — 64, uni tepaga yozamiz: $64 + 9 = 73$."],
           66, "Misollarni qoida asosida yozing va yeching.", fig=one(66, 2)),
        num("Xiyobonga 25 ta kvadrat, 29 ta oval va 31 ta aylana shaklida gultuvak o‘rnatildi. Jami nechta?", "85",
            ["$29 + 31 = 60$.", "$25 + 60 = 85$."], 65, "Xiyobonga 25 ta kvadrat, 29 ta oval", fig=one(65, 3)),
        ch("$25 + 54 + 16$ yozilgan daraxtdan qaysi raqamli meva tushgan?", ["95", "84", "82"],
           ["$54 + 16 = 70$.", "$70 + 25 = 95$."], 66, "Qaysi meva qaysi daraxtdan tushganligini toping.", fig=one(66, 1)),
        num("Qulay usulda hisoblang: $9 + 37 + 13 = ?$", "59",
            ["$37 + 13 = 50$.", "$50 + 9 = 59$."], 66, "Qaysi meva qaysi daraxtdan tushganligini toping.", fig=one(66, 1)),
        num("Qulay usulda hisoblang: $46 + 12 + 24 = ?$", "82",
            ["$46 + 24 = 70$.", "$70 + 12 = 82$."], 66, "Qaysi meva qaysi daraxtdan tushganligini toping.", fig=one(66, 1)),
        num("Chelaklab bir soatda 8 ta, avtomatik tarzda 55 ta daraxt sug‘oriladi. Avtomatik tarzda nechta ko‘p?", "47",
            ["$55 - 8 = 47$."], 66, "Chelaklab sug‘organda bir soatda 8 ta daraxtni"),
        num("Qulay usulda yeching: $11 + 8 + 14 + 7 + 9 + 6 + 12 + 23 = ?$", "90",
            ["$(11 + 9) + (8 + 12) + (14 + 6) + (7 + 23)$.", "$20 + 20 + 20 + 30 = 90$."],
            66, "Qulay usulda yeching. 11+8 + 14"),
        num("Xiyobonga 34, 25 va 16 ta yangi o‘rindiq qo‘yildi. Jami nechta?", "75",
            ["$34 + 16 = 50$.", "$50 + 25 = 75$."], 66, "Ulardan 34 tasi dam olish hududiga"),
    ])

# 32-mavzu -------------------------------------------------------------
lesson(
    "Ustun ko‘rinishida ayirish",
    figures=B.figs(67, 68),
    cards=[
        card("Ustunda xonadan o‘tib ayirish", "Kamayuvchining birliklari kichik bo‘lsa, bitta o‘nlik qarz olamiz va o‘nliklar ustiga nuqta qo‘yamiz.\n\n"
             "$32 - 7$: $12 - 7 = 5$. O‘nliklar: $3 - 1 = 2$. Javob: $25$.",
             67, "bitta o‘nlik qarz olaman", figs=[one(67, 3)]),
        card("Noma’lum kamayuvchi", "Avval o‘ng tomonni hisoblaymiz, keyin kamayuvchini topamiz.\n\n"
             "$q - 15 = 19 + 11$, $q - 15 = 30$, $q = 30 + 15 = 45$.",
             68, "Tenglamalarni yeching."),
    ],
    examples=[
        ex("Shifokor qabuli",
           "Shifokor qabuliga 42 nafar bemor yozildi. Shifokor 15 nafarini qabul qildi. Yana nechtasini qabul qilishi kerak? "
           "Qabul qilinganlar qolganlaridan nechta kam?",
           ["$42 - 15 = 27$ — yana 27 nafar.", "$27 - 15 = 12$ — 12 taga kam."],
           "27 nafar; 12 taga kam", 68, "Shifokor qabuliga 42 nafar bemor yozilgan edi"),
    ],
    qs=[
        num("Ustun ko‘rinishida hisoblang: $41 - 29 = ?$", "12",
            ["Birliklar: 1 dan 9 ayrilmaydi — 1 o‘nlik qarz: $11 - 9 = 2$.", "O‘nliklar: $3 - 2 = 1$.", "Javob: $12$."],
            68, "Misollarni daftaringizda ustun ko‘rinishda yeching."),
        num("Ustun ko‘rinishida hisoblang: $84 - 57 = ?$", "27",
            ["$14 - 7 = 7$.", "O‘nliklar: $7 - 5 = 2$.", "Javob: $27$."],
            68, "Misollarni daftaringizda ustun ko‘rinishda yeching."),
        num("Ustun ko‘rinishida hisoblang: $63 - 48 = ?$", "15",
            ["$13 - 8 = 5$.", "O‘nliklar: $5 - 4 = 1$.", "Javob: $15$."],
            68, "Misollarni daftaringizda ustun ko‘rinishda yeching."),
        num("Jadvalda kamayuvchi 91, 82, 73, 64; ayriluvchi 11, 22, 33, 44. To‘rtinchi ustunning ayirmasi nechaga teng?", "20",
            ["Qonuniyat: kamayuvchi 9 taga kamayadi, ayriluvchi 11 taga ortadi.", "$64 - 44 = 20$."],
            67, "Har bir qatordagi sonlar qanday qonuniyat", fig=one(67, 2)),
        ch("Jadvaldagi misollarni yechib, sonlarni harflarga almashtiring. Qanday texnologiya yashiringan?",
           ["INTERNET", "INTENRET", "TERNINET"],
           ["$51 - 7 = 44$ (T), $62 - 9 = 53$ (R), $56 - 4 = 52$ (I), $12 + 18 = 30$ (E), $99 - 27 = 72$ (N).",
            "52, 72, 44, 30, 53 → I N T E R; qolganlari 72, 30, 44 → N E T."],
           68, "Jadvalda qanday muhim texnologiya yashiringanini toping.", fig=one(68, 1)),
        num("$b - 19 = 64 + 3$. $b = ?$", "86",
            ["$64 + 3 = 67$.", "$b = 67 + 19 = 86$."], 68, "Tenglamalarni yeching."),
        num("$69 - z = 25 + 18$. $z = ?$", "26",
            ["$25 + 18 = 43$.", "$z = 69 - 43 = 26$."], 68, "Tenglamalarni yeching."),
        num("Qulay usulda hisoblang: $12 + 24 + 9 + 11 + 16 + 28 = ?$", "100",
            ["$(12 + 28) + (24 + 16) + (9 + 11)$.", "$40 + 40 + 20 = 100$."], 68, "usul bilan hisoblab, yig‘indini toping"),
        num("Qulay usulda hisoblang: $28 + (12 + 19) = ?$", "59",
            ["$28 + 12 = 40$.", "$40 + 19 = 59$."], 68, "usul bilan hisoblab, yig‘indini toping"),
        num("Iyunda 36 ta ariza, iyulda undan 18 ta ortiq ariza qabul qilindi. Ikki oyda nechta ariza?", "90",
            ["Iyul: $36 + 18 = 54$.", "Jami: $36 + 54 = 90$."], 68, "joylash uchun iyun oyida 36 ta"),
    ])

# 33-mavzu -------------------------------------------------------------
lesson(
    "Og‘zaki hisoblash usullari",
    figures=B.figs(69, 70),
    cards=[
        card("Qonuniyatni ko‘ring", "$18 - 2$, $19 - 3$, $20 - 4$, $21 - 5$: kamayuvchi ham, ayriluvchi ham 1 taga ortadi. "
             "Ayirma o‘zgarmaydi — hammasi $16$.\n\nKeyingi misol: $22 - 6 = 16$.",
             69, "Har bir qatorda qanday qonuniyat qo‘llanganini"),
        card("Qulay usulda qo‘shish", "Yaxlit o‘nlik beradigan sonlarni birga qo‘shamiz:\n\n"
             "$26 + 12 + 14 = (26 + 14) + 12 = 40 + 12 = 52$.",
             69, "Misollarni qulay usulda yeching. 26+ 12 + 14"),
    ],
    examples=[
        ex("Yetkazib berish",
           "Bugun haydovchi 28 nafar mijozga mahsulot yetkazdi. Bu kechagidan 9 ta ko‘p. Ikki kunda nechta mijozga?",
           ["Kecha: $28 - 9 = 19$.", "Jami: $28 + 19 = 47$."],
           "47 nafar", 69, "Bugun haydovchi 28 nafar mijozga"),
    ],
    qs=[
        num("$18 - 6$, $28 - 16$, $38 - 26$, $48 - 36$ qatoriga keyingi misol $58 - 46$. Uning natijasi?", "12",
            ["Kamayuvchi ham, ayriluvchi ham 10 taga ortadi.", "Ayirma o‘zgarmaydi: $58 - 46 = 12$."],
            69, "Har bir qatorga yana bittadan misol toping"),
        ch("Jadvaldagi qonuniyat bo‘yicha «?» o‘rnida qaysi shakl turadi?",
           ["Yarmi bo‘yalgan kvadrat", "To‘liq bo‘yalgan kvadrat", "Yarmi bo‘yalgan doira"],
           ["Har qatorda bitta shakl: romb, doira, kvadrat.", "Ustunlar: bo‘yalmagan, to‘liq bo‘yalgan, yarmi bo‘yalgan.",
            "Oxirgi qator, oxirgi ustun — yarmi bo‘yalgan kvadrat."],
           69, "Yondosh mavzu: Transport Qo‘shishning xossalari", fig=one(69, 1)),
        num("Qulay usulda hisoblang: $18 + 15 + 12 = ?$", "45",
            ["$18 + 12 = 30$.", "$30 + 15 = 45$."], 69, "Misollarni qulay usulda yeching. 26+ 12 + 14"),
        num("Qulay usulda hisoblang: $33 + 27 + 11 = ?$", "71",
            ["$33 + 27 = 60$.", "$60 + 11 = 71$."], 69, "Misollarni qulay usulda yeching. 26+ 12 + 14"),
        num("Diagramma bo‘yicha: sentabrda ikkala taksiga jami nechta ariza tushgan?", "55",
            ["«Yandex» taksi: 30, «Tezkor taksi»: 25.", "$30 + 25 = 55$."], 69, "Diagrammaga qarab savollar o‘ylab toping.",
            fig=one(69, 2)),
        num("Diagramma bo‘yicha: oktabrda «Yandex» taksiga «Tezkor taksi»dan nechta ko‘p ariza tushgan?", "5",
            ["«Yandex»: 25, «Tezkor»: 20.", "$25 - 20 = 5$."], 69, "Diagrammaga qarab savollar o‘ylab toping.",
            fig=one(69, 2)),
        num("Tomoni 2 cm kvadratning perimetri 8 cm, tomoni 3 cm — 12 cm, tomoni 4 cm — 16 cm. Keyingi kvadratning perimetri necha santimetr?", "20",
            ["Tomon 1 cm ga ortsa, perimetr 4 cm ga ortadi.", "$16 + 4 = 20$."],
            70, "Kvadrat tomonini 1 santimetrga orttirib chizing."),
        ch("Rim raqamli misollarni yechib, jadvalga harflarni qo‘ying. Kitob yoki jurnallardan iborat kichik jo‘natma qanday ataladi?",
           ["BANDEROL", "BADNEROL", "BENDAROL"],
           ["VII + VII + VII = 21 (B), XXXIII − XIV = 19 (A), XVIII + XVIII = 36 (N), IX + XXIV = 33 (D).",
            "XXVII − XIV = 13 (E), XI + V = 16 (R), V + V + V + V = 20 (O), XVI − IX = 7 (L).", "21 19 36 33 13 16 20 7 → BANDEROL."],
           70, "Kitoblar yoki jurnallardan iborat hajmi katta", fig=one(70, 1)),
        num("XXXIII − XIV ni hisoblang (arab raqamida yozing).", "19",
            ["XXXIII = 33, XIV = 14.", "$33 - 14 = 19$."], 70, "XXXIII - XIV A IX + XXIV D"),
        num("Bor edi 27 va 39 ta mashina. 13 va 18 ta mashina ketdi. Nechta mashina qoldi?", "35",
            ["Bor edi: $27 + 39 = 66$.", "Ketdi: $13 + 18 = 31$.", "Qoldi: $66 - 31 = 35$."],
            70, "Bor edi - ? ta mashina, 27 va 39 ta."),
    ])

# 34-mavzu -------------------------------------------------------------
lesson(
    "Yig‘indidan sonni ayirish",
    figures=B.figs(71, 72),
    cards=[
        card("Yig‘indidan sonni ayirish", "Yig‘indidan sonni ayirish uchun uni istalgan qo‘shiluvchidan ayirib, natijaga ikkinchi qo‘shiluvchini qo‘shish mumkin.\n\n"
             "$(a + b) - c = (a - c) + b$\n\n$(a + b) - c = a + (b - c)$",
             71, "Yig‘indidan sonni ayirish uchun uni istalgan", figs=[one(71, 3)]),
        card("Masala shartining qisqa yozuvi", "I — 37 ta kulrang va 28 ta oq, II — 25 ta kulrang.\n\n"
             "I: $37 + 28 = 65$. Farq: $65 - 25 = 40$ ta ko‘p.",
             72, "Masala shartini yozishning yangi usuli", figs=[one(72, 1)]),
    ],
    examples=[
        ex("Dronlar shousi",
           "Ko‘k dronlar 45 ta, yashil dronlar 40 ta. 5 ta dron zaxiraga olib qo‘yildi. Osmonga nechta dron uchdi?",
           ["1-usul: $(40 + 45) - 5 = 85 - 5 = 80$.", "2-usul: $40 + (45 - 5) = 40 + 40 = 80$.",
            "3-usul: $(40 - 5) + 45 = 35 + 45 = 80$."],
           "80 ta dron", 71, "Ko‘k rangli dronlar 45 ta", fig=one(71, 2)),
    ],
    qs=[
        num("Xossadan foydalaning: $(20 + 37) - 7 = ?$", "50",
            ["$37 - 7 = 30$.", "$20 + 30 = 50$."], 71, "Misollarni yig‘indidan sonni ayirish xossasi"),
        num("Xossadan foydalaning: $(12 + 24) - 14 = ?$", "22",
            ["$24 - 14 = 10$.", "$12 + 10 = 22$."], 71, "Misollarni yig‘indidan sonni ayirish xossasi"),
        num("Xossadan foydalaning: $(35 + 47) - 5 = ?$", "77",
            ["$35 - 5 = 30$.", "$30 + 47 = 77$."], 71, "Misollarni yig‘indidan sonni ayirish xossasi"),
        num("Jumboq: □ − □ = 6, □ − 2 = 6; chap ustun yig‘indisi 40. O‘ng ustun yig‘indisi «?» nechaga teng?", "28",
            ["$□ - 2 = 6$ → pastki son $8$.", "Chap ustun: $□ + 8 = 40$ → yuqoridagi son $32$.",
             "$32 - □ = 6$ → o‘ng yuqori son $26$.", "O‘ng ustun: $26 + 2 = 28$."],
            71, "Yondosh mavzu: Uchuvchi vositalar", fig=one(71, 1)),
        num("$(x + 25) - 15 = 49$. $x = ?$", "39",
            ["$x + 25 = 49 + 15 = 64$.", "$x = 64 - 25 = 39$."], 71, "Tenglamalarni yeching. (x + 25)-15 = 49"),
        num("$(22 + y) + 28 = 90$. $y = ?$", "40",
            ["$22 + y = 90 - 28 = 62$.", "$y = 62 - 22 = 40$."], 71, "Tenglamalarni yeching. (x + 25)-15 = 49"),
        ch("Hisoblamay taqqoslang: $a - 7$ … $a + 8$", ["<", ">", "="],
           ["Bir xil sondan 7 ni ayirsak kichrayadi, 8 ni qo‘shsak kattalashadi."], 72, "Hisoblashni bajarmay taqqoslang."),
        ch("Hisoblamay taqqoslang: $23 - n$ … $32 - n$", ["<", ">", "="],
           ["Bir xil $n$ ayrilmoqda.", "23 kichik 32 dan, demak $23 - n < 32 - n$."], 72, "Hisoblashni bajarmay taqqoslang."),
        num("Jadval: kamayuvchi $(47 + x)$, ayriluvchi 25, ayirma 41. $x = ?$", "19",
            ["$(47 + x) - 25 = 41$.", "$47 + x = 41 + 25 = 66$.", "$x = 66 - 47 = 19$."],
            72, "Jadval bo‘yicha tenglama tuzing va yeching.", fig=one(72, 2)),
        num("Raketa modellari: katta sinflar 27 ta, o‘rta sinflar 24 ta. 17 tasi keyingi turga o‘ta olmadi. Keyingi turda nechta model?", "34",
            ["$27 - 17 = 10$.", "$10 + 24 = 34$."], 72, "katta sinf o‘quvchilari yasagan 27 ta model"),
    ])

# 35-mavzu -------------------------------------------------------------
lesson(
    "Yig‘indidan sonni ayirish: uy hayvonlari",
    figures=B.figs(73, 74),
    cards=[
        card("Masalaga ifoda tuzish", "Bor edi $a$ kg, $b$ kg sotildi: qoldi $a - b$.\n\n"
             "Bor edi $a$ ta, yana $b$ ta keltirildi: bo‘ldi $a + b$.\n\n"
             "$m$ kg va $n$ kg tayyorlandi, $t$ kg ishlatildi: qoldi $(m + n) - t$.",
             73, "Har bir masalaga mos ifoda tuzing."),
        card("Qulay usul", "Yig‘indidan sonni qaysi qo‘shiluvchidan ayirish qulay bo‘lsa, o‘shandan ayiramiz:\n\n"
             "$(25 + 24) - 14 = 25 + (24 - 14) = 25 + 10 = 35$.",
             73, "Qulay usulda hisoblang. (25 + 24)- 14"),
    ],
    examples=[
        ex("Ferma",
           "O‘tgan yili fermada 30 ta sigir bor edi. Bu yil 40 ta sigir va 40 ta buzoqcha. Hayvonlar soni necha boshga ortdi?",
           ["Bu yil: $40 + 40 = 80$.", "$80 - 30 = 50$."],
           "50 boshga", 73, "Fermerda o‘tgan yili 30 ta sigir bor edi.", fig=one(73, 2)),
    ],
    qs=[
        num("Qulay usulda hisoblang: $(19 + 18) - 8 = ?$", "29",
            ["$19 - 8 = 11$.", "$11 + 18 = 29$."], 73, "Qulay usulda hisoblang. (25 + 24)- 14"),
        num("Qulay usulda hisoblang: $(45 + 46) - 25 = ?$", "66",
            ["$45 - 25 = 20$.", "$20 + 46 = 66$."], 73, "Qulay usulda hisoblang. (25 + 24)- 14"),
        ch("Sigirlar uchun $m$ kg, otlar uchun $n$ kg pichan tayyorlandi. Birinchi kuni $t$ kg ishlatildi. Qolgan pichan:",
           ["$(m + n) - t$", "$m + n + t$", "$m - (n + t)$"],
           ["Avval jami pichan: $m + n$.", "Ishlatilganini ayiramiz: $(m + n) - t$."],
           73, "Sigirlar uchun m kg, otlar uchun n kg pichan"),
        ch("Taqqoslang: $97 - 78$ … $84 - 65$", ["=", ">", "<"],
           ["$97 - 78 = 19$.", "$84 - 65 = 19$."], 74, "Hisoblang va taqqoslang. 97-78"),
        ch("Taqqoslang: $54 - 25$ … $64 - 37$", [">", "<", "="],
           ["$54 - 25 = 29$.", "$64 - 37 = 27$.", "$29 > 27$."], 74, "Hisoblang va taqqoslang. 97-78"),
        num("Ertalab 50 ta, kechqurun 45 ta tuxum yig‘ildi. 15 tasi olib qolindi, qolgani do‘konga jo‘natildi. Do‘konga nechta?", "80",
            ["$50 - 15 = 35$.", "$35 + 45 = 80$."], 74, "Fermada ertalab 50 ta, kechqurun 45 ta tuxum"),
        num("Jadval bo‘yicha: fermada nechta qo‘y bor?", "40",
            ["Jami 60, echkilar 20.", "$60 - 20 = 40$."], 74, "fermada qancha qo‘y bor ekanini ayting", fig=one(74, 1)),
        num("Jadval bo‘yicha: fermada nechta oq echki bor?", "7",
            ["Qo‘ylar 40, qora qo‘ylar 37 → oq qo‘ylar $40 - 37 = 3$.", "Oqlar jami 10 → oq echkilar $10 - 3 = 7$."],
            74, "Fermada qancha oq echki bor?", fig=one(74, 1)),
        num("Qulay usulda hisoblang: $(52 + 39) - 29 = ?$", "62",
            ["$39 - 29 = 10$.", "$52 + 10 = 62$."], 74, "Qulay usulda hisoblang. (56+ 14)-26"),
        num("Bor edi 37 kg va 25 kg yem. Hayvonlarga 17 kg berildi. Necha kilogramm qoldi?", "45",
            ["$37 - 17 = 20$.", "$20 + 25 = 45$."], 74, "Jadval bo‘yicha masala tuzing va uni yeching.", fig=one(74, 2)),
    ])

# 36-mavzu -------------------------------------------------------------
lesson(
    "Sondan yig‘indini ayirish",
    figures=B.figs(75, 76),
    cards=[
        card("Sondan yig‘indini ayirish", "Sondan yig‘indini ayirish uchun kamayuvchidan istalgan qo‘shiluvchini ayirib, keyin boshqa qo‘shiluvchini ayirish mumkin.\n\n"
             "$a - (b + c) = (a - b) - c = (a - c) - b$",
             75, "Sondan yig‘indini ayirish uchun kamayuvchidan", figs=[one(75, 3)]),
        card("Uch xil yo‘l", "$20 - (5 + 7) = 20 - 12 = 8$\n\n$20 - (5 + 7) = (20 - 5) - 7 = 15 - 7 = 8$\n\n"
             "$20 - (5 + 7) = (20 - 7) - 5 = 13 - 5 = 8$",
             75, "20 - (5 + 7) = 20 - 12 = 8", figs=[one(75, 4)]),
    ],
    examples=[
        ex("Disklar",
           "Sinfda 30 ta disk bor: 10 tasi matematika, 15 tasi o‘qish fanidan, qolgani ona tilidan. Ona tilidan nechta?",
           ["$30 - (10 + 15) = (30 - 10) - 15$.", "$20 - 15 = 5$."],
           "5 ta disk", 75, "Sinfda 30 ta o‘quv dasturli disk bor.", fig=one(75, 2)),
    ],
    qs=[
        num("Qulay usulda yeching: $36 - (16 + 11) = ?$", "9",
            ["$36 - 16 = 20$.", "$20 - 11 = 9$."], 75, "Misollarni namuna bo‘yicha qulay usulda yeching."),
        num("Qulay usulda yeching: $97 - (12 + 27) = ?$", "58",
            ["$97 - 27 = 70$.", "$70 - 12 = 58$."], 75, "Misollarni namuna bo‘yicha qulay usulda yeching."),
        num("Qulay usulda yeching: $58 - (29 + 8) = ?$", "21",
            ["$58 - 8 = 50$.", "$50 - 29 = 21$."], 75, "Misollarni namuna bo‘yicha qulay usulda yeching."),
        num("Sinfda 35 nafar o‘quvchi. Birinchi qatorda 15, ikkinchisida 12 nafar. Uchinchi qatorda nechta?", "8",
            ["$35 - (15 + 12) = (35 - 15) - 12$.", "$20 - 12 = 8$."], 76,
            "Sinfda 35 nafar o‘quvchi bor. Birinchi qatorda 15 nafar"),
        ch("Maktabda $m$ ta sinf xonasi bor. $n$ tasida televizor, $k$ tasida proyektor, qolganlarida monoblok. Monoblokli sinflar soni:",
           ["$m - (n + k)$", "$(m + n) - k$", "$m + n + k$"],
           ["Hamma sinflardan televizorli va proyektorli sinflarni ayiramiz.", "$m - (n + k)$."],
           76, "Qancha sinfda monoblok o‘rnatilgan?", fig=one(76, 1)),
        ch("Kecha $m$ ta proyektor va $n$ ta televizor keltirildi, $k$ tasi o‘rnatildi. Yana nechtasini o‘rnatish kerak?",
           ["$(m + n) - k$", "$m - (n + k)$", "$m + n + k$"],
           ["Keltirilgan texnika: $m + n$.", "O‘rnatilganini ayiramiz: $(m + n) - k$."],
           76, "Maktabga kecha m ta yangi proyektor"),
        num("Rasmda: monoblok 45, planshet 17, noutbuk «?»; jami 97. «?» nechaga teng?", "35",
            ["$97 - (45 + 17) = (97 - 17) - 45$.", "$80 - 45 = 35$."], 76, "Rasm bo‘yicha masala o‘ylab toping.",
            fig=one(76, 2)),
        num("Sinfda 34 nafar o‘quvchi: 12 nafari sportga, 14 nafari kompyuter o‘yinlariga qiziqadi, qolganlari to‘garakka qatnaydi. To‘garakka nechta?", "8",
            ["$34 - (12 + 14) = (34 - 14) - 12$.", "$20 - 12 = 8$."], 76, "Agar sinfda 34 nafar o‘quvchi bo‘lsa"),
        num("Hisoblang: $93 - (23 + 27) = ?$", "43",
            ["$93 - 23 = 70$.", "$70 - 27 = 43$."], 76, "Misollarni yeching. 93 - (23 + 27)"),
        num("Hisoblang: $89 - (18 + 39) = ?$", "32",
            ["$89 - 39 = 50$.", "$50 - 18 = 32$."], 76, "Misollarni yeching. 93 - (23 + 27)"),
    ])

# 37-mavzu -------------------------------------------------------------
lesson(
    "Sondan yig‘indini ayirish: ta’lim",
    figures=B.figs(77, 78),
    cards=[
        card("Qulay qo‘shiluvchini tanlang", "Kamayuvchidan yaxlit o‘nlik qoldiradigan qo‘shiluvchini avval ayiramiz:\n\n"
             "$57 - (25 + 17) = (57 - 17) - 25 = 40 - 25 = 15$.",
             77, "Qulay usulda hisoblang. 57 -(25 + 17)"),
        card("Harflar bilan taqqoslash", "Qo‘shiluvchilarning o‘rni almashsa, yig‘indi o‘zgarmaydi: $b + a = a + b$.\n\n"
             "Songa qo‘shsak kattalashadi, ayirsak kichrayadi: $15 + a > 15 - a$.",
             77, "Taqqoslang. 15 + a"),
    ],
    examples=[
        ex("Matematik o‘yinlar",
           "Sinf uch guruhga bo‘lindi: birinchida 8, ikkinchida 7 nafar. Sinfda 28 nafar o‘quvchi bo‘lsa, uchinchi guruhda nechta?",
           ["$28 - (8 + 7) = (28 - 8) - 7$.", "$20 - 7 = 13$."],
           "13 nafar", 77, "Matematik o‘yinlar uchun sinf uch guruhga"),
    ],
    qs=[
        num("Qulay usulda hisoblang: $77 - (37 + 15) = ?$", "25",
            ["$77 - 37 = 40$.", "$40 - 15 = 25$."], 77, "Qulay usulda hisoblang. 57 -(25 + 17)"),
        num("Qulay usulda hisoblang: $84 - (9 + 64) = ?$", "11",
            ["$84 - 64 = 20$.", "$20 - 9 = 11$."], 77, "Qulay usulda hisoblang. 57 -(25 + 17)"),
        num("Qulay usulda hisoblang: $98 - (7 + 28) = ?$", "63",
            ["$98 - 28 = 70$.", "$70 - 7 = 63$."], 77, "Qulay usulda hisoblang. 57 -(25 + 17)"),
        num("Doirachalar jumbog‘i: ko‘k + yashil + yashil = 14, uchta yashil = 9, ko‘k + ko‘k + yashil = 19. Ko‘k doiracha nechaga teng?", "8",
            ["Uchta yashil = 9 → bitta yashil 3.", "Ko‘k $+ 3 + 3 = 14$ → ko‘k $= 8$.", "Tekshirish: $8 + 8 + 3 = 19$."],
            77, "37. Sondan yig‘indini ayirish", fig=one(77, 1)),
        num("Uchburchakning ikkita teng tomoni 5 cm dan, perimetri 14 cm. Uchinchi tomoni necha santimetr?", "4",
            ["$14 - (5 + 5) = 14 - 10 = 4$."], 77, "Uchburchak perimetri 14 cm.", fig=one(77, 2)),
        num("$x + 17 = 47 + 36$. $x = ?$", "66",
            ["$47 + 36 = 83$.", "$x = 83 - 17 = 66$."], 77, "Tenglamalarni yeching. x + 17 = 47 + 36"),
        num("Rasmda: pianino chalayotganlar 35, futbol o‘ynayotganlar 47, uchinchi to‘garakdagilar «?»; jami 97. «?» nechaga teng?", "15",
            ["$97 - (35 + 47)$.", "$97 - 47 = 50$, $50 - 35 = 15$."], 78,
            "Rasm bo‘yicha masala o‘ylab toping. Daftaringizga", fig=one(78, 3)),
        num("100 o‘quvchidan yarmi sport bilan shug‘ullanadi. Qolganlari teng ikki qismga — ijodkorlik va kompyuterga bo‘lingan. Necha nafari kompyuterga qiziqadi?", "25",
            ["Sport — yarmi: 50 nafar.", "Qolgani: $100 - 50 = 50$.", "Teng ikki qism: 25 va 25."],
            78, "kompyuterga qiziqar ekan", fig=one(78, 1)),
        num("Loyiha 35 minut: mavzu tanlash 5, amaliy ish 15, g‘oliblarni tanlash 5 minut. Himoya necha minut?", "10",
            ["$5 + 15 + 5 = 25$.", "$35 - 25 = 10$."], 78, "Loyihaning himoyasi qancha vaqt davom etishi kerak?",
            fig=one(78, 2)),
        num("Qulay usulda yeching: $41 - (19 + 11) = ?$", "11",
            ["$19 + 11 = 30$.", "$41 - 30 = 11$."], 78, "Misollarni qulay usulda yeching. 41 - (19 + 11)"),
    ])

# 38-mavzu -------------------------------------------------------------
lesson(
    "Masalalar yechish va o‘tilgan mavzularni mustahkamlash",
    figures=B.figs(79, 80),
    cards=[
        card("O‘zaro teskari masalalar", "Bor edi 45, qo‘shib qo‘yildi 5: bo‘ldi $45 + 5 = 50$.\n\n"
             "Teskari masalalar: $50 - 45 = 5$ (qancha qo‘shildi?), $50 - 5 = 45$ (qancha bor edi?).",
             79, "Berilgan jadval asosida o‘zaro teskari uchta masala", figs=[one(79, 2)]),
        card("Ifodani so‘zdan yozish", "«25 va 14 sonlari yig‘indisiga 5 sonini qo‘shing»:\n\n$(25 + 14) + 5 = 39 + 5 = 44$.",
             80, "25 va 14 sonlari yig‘indisiga 5 sonini qo‘shing."),
    ],
    examples=[
        ex("Robotlar va odamlar",
           "Robot bir kunda 45 ta qutini, inson 4 ta qutini qadoqlaydi. Kim ko‘p qadoqlaydi: 2 ta robotmi yoki 5 kishimi va qancha ko‘p?",
           ["2 ta robot: $45 + 45 = 90$.", "5 kishi: $4 + 4 + 4 + 4 + 4 = 20$.", "$90 - 20 = 70$."],
           "2 ta robot, 70 ta ko‘p", 80, "Dori-darmon zavodida robot bir kunda 45 ta", fig=one(80, 1)),
    ],
    qs=[
        num("Hisoblang: $(45 + 12) - 17 = ?$", "40",
            ["$45 + 12 = 57$.", "$57 - 17 = 40$."], 79, "Misollarni yeching. Orasidan boshqalaridan farq"),
        num("Hisoblang: $(53 + 34) - 3 = ?$", "84",
            ["$53 - 3 = 50$.", "$50 + 34 = 84$."], 79, "Misollarni yeching. Orasidan boshqalaridan farq"),
        num("O‘tgan yili 15 ta jarrohlik amaliyoti o‘tkazildi, bu yil 8 taga ko‘p. Ikki yilda jami nechta?", "38",
            ["Bu yil: $15 + 8 = 23$.", "Jami: $15 + 23 = 38$."], 79, "kasalxonada 15 ta murakkab jarrohlik"),
        num("Doiradagi sonlar: 2, 3, 5, 8, 13, … Keyingi son nechaga teng?", "21",
            ["Har bir son oldingi ikkitasining yig‘indisi: $2 + 3 = 5$, $3 + 5 = 8$, $5 + 8 = 13$.", "$8 + 13 = 21$."],
            79, "Yondosh mavzu: Tibbiyot", fig=one(79, 1)),
        num("$52 + x = 67 + 14$. $x = ?$", "29",
            ["$67 + 14 = 81$.", "$x = 81 - 52 = 29$."], 79, "Tenglamalarni yeching. 52 + x = 67 + 14"),
        num("$b - 15 = 28 + 13$. $b = ?$", "56",
            ["$28 + 13 = 41$.", "$b = 41 + 15 = 56$."], 79, "Tenglamalarni yeching. 52 + x = 67 + 14"),
        num("Konsertga 27 musiqachi, 15 qo‘shiqchi va bir necha bastakor taklif qilindi. Jami 55 nafar. Nechta bastakor?", "13",
            ["$27 + 15 = 42$.", "$55 - 42 = 13$."], 80, "Konsertga 27 nafar musiqachi, 15 nafar"),
        num("Uchburchak tomonlari $a = 12$, $b = 15$, $c = 18$. Perimetri nechaga teng?", "45",
            ["$12 + 15 + 18 = 45$."], 80, "Tushirib qoldirilgan sonlarni yozing.", fig=one(80, 2)),
        num("Uchburchakda $a = 22$, $b = 34$, perimetr 80. $c = ?$", "24",
            ["$22 + 34 = 56$.", "$80 - 56 = 24$."], 80, "Tushirib qoldirilgan sonlarni yozing.", fig=one(80, 2)),
        num("Uchburchakning ikki tomoni 6 cm dan, perimetri 16 cm. Uchinchi tomoni necha santimetr?", "4",
            ["$6 + 6 = 12$.", "$16 - 12 = 4$."], 80, "Agar uchburchakning har ikki tomoni 6 santimetrga"),
    ])

# 39-mavzu -------------------------------------------------------------
lesson(
    "Masalalar yechish",
    figures=B.figs(81, 82),
    cards=[
        card("Chizma bo‘yicha ifoda", "Chizmani ketma-ket o‘qiymiz:\n\n"
             "$(23 + 49) - 12 + 16 = 72 - 12 + 16 = 60 + 16 = 76$.",
             81, "Chizma bo‘yicha ifoda tuzing. Qulay usul bilan hisoblang.", figs=[one(81, 2)]),
        card("Rim raqamlari", "I — 1, V — 5, X — 10. Masalan: VII = 7, XIV = 14, XVI = 16, XXX = 30.\n\n"
             "Taqqoslashdan oldin sonlarni arab raqamlarida yozamiz.",
             82, "sonlarni arab raqamlarida ifodalab, taqqoslang"),
    ],
    examples=[
        ex("Plastik karta",
           "Oy boshida kartaga 57 ming so‘m, oy oxirida 12 ming so‘m tushdi. Onam 23 ming so‘m ishlatdi. Kartada qancha qoldi?",
           ["$57 + 12 = 69$.", "$69 - 23 = 46$."],
           "46 ming so‘m", 81, "Oy boshida plastik kartaga 57 ming so‘m"),
    ],
    qs=[
        num("Chizma: $89 - 55$ ning natijasi bo‘sh katakka yoziladi, keyin $21 + □ + 32$. Natijani toping.", "87",
            ["$89 - 55 = 34$.", "$21 + 34 + 32 = 87$."], 81,
            "Chizma bo‘yicha ifoda tuzing. Qulay usul bilan hisoblang.", fig=one(81, 2)),
        num("Doirachalarda: yuqorida ikki son, pastda ularning yig‘indisi va ayirmasi (7 va 2 → 9 va 5). 11 va 7 uchun «?» nechaga teng?", "4",
            ["Chapda yig‘indi: $11 + 7 = 18$.", "O‘ngda ayirma: $11 - 7 = 4$."], 81, "Yondosh mavzu: Plastik kartalar",
            fig=one(81, 1)),
        ch("Kartada 65 ming so‘m bor. Rasmdagi aravachadagi mahsulotlarga kartadagi pul yetadimi?",
           ["Ha, pul ortib ham qoladi", "Yo‘q, pul yetmaydi", "Pul aynan yetadi, ortmaydi"],
           ["Mahsulot narxlarini qo‘shamiz: $14 + 9 + 25$ va yana bitta arzon mahsulot.", "Yig‘indi 65 dan kam — pul yetadi va ortadi."],
           81, "kartadagi pul yetadimi?", fig=one(81, 3)),
        num("Transport kartasiga kecha 12 marta, bugun 6 marta borib-kelish puli tushdi. Akmal 8 marta qatnadi. Yana necha marta qatnay oladi?", "10",
            ["$12 + 6 = 18$.", "$18 - 8 = 10$."], 81, "Akmalning transport kartasiga otasi"),
        ch("$n$ — bir transportda yurish haqi. Komil buvisinikiga ikkita transportda boradi. Borib-kelish uchun qancha sarflaydi?",
           ["$n + n + n + n$", "$m + n + m + n$", "$n - m$"],
           ["Borishga 2 ta transport: $n + n$.", "Qaytishga yana $n + n$.", "Jami: $n + n + n + n$."],
           82, "transportda yurish haqi. Komil buvisinikiga"),
        ch("$m$ — to‘g‘ri to‘rtburchakning bo‘yi, $n$ — eni. Perimetri:",
           ["$m + n + m + n$", "$n + n + n + n$", "$m + n$"],
           ["To‘g‘ri to‘rtburchakning ikki bo‘yi va ikki eni bor.", "$P = m + n + m + n$."],
           82, "to‘g‘ri to‘rtburchakning bo‘yi, n - uning eni"),
        ch("Taqqoslang: VII + XIV … XVI + VII", ["<", ">", "="],
           ["VII + XIV = 7 + 14 = 21.", "XVI + VII = 16 + 7 = 23.", "21 < 23."], 82, "sonlarni arab raqamlarida ifodalab, taqqoslang"),
        ch("Taqqoslang: XXX − IV … XXVI", ["=", ">", "<"],
           ["XXX − IV = 30 − 4 = 26.", "XXVI = 26."], 82, "sonlarni arab raqamlarida ifodalab, taqqoslang"),
        num("Birinchi qavatda 25 ta eshik, ikkinchida 5 ta kam, uchinchida ikkinchidan 3 ta kam. Jami nechta eshik?", "62",
            ["Ikkinchi: $25 - 5 = 20$.", "Uchinchi: $20 - 3 = 17$.", "Jami: $25 + 20 + 17 = 62$."],
            82, "Birinchi qavatda 25 ta shunday eshik"),
        num("Ustun ko‘rinishida hisoblang: $81 - 65 = ?$", "16",
            ["$11 - 5 = 6$.", "O‘nliklar: $7 - 6 = 1$.", "Javob: $16$."], 82, "Ustun ko‘rinishda hisoblang. 52-14"),
    ])

# Yakuniy dars ----------------------------------------------------------
lesson(
    "Mavzu bo‘yicha yakuniy dars: Men va texnologiyalar",
    figures=B.figs(83, 84),
    cards=[
        card("Texnologiyalar", "Texnologiyalar — inson yaratgan kashfiyotlar: asbob-uskunalar va ularni kundalik hayotda qo‘llash yo‘llari.\n\n"
             "Bu bo‘limda qurilish, tibbiyot, transport, robotlar va boshqa texnologiyalar bilan tanishdik.",
             83, "Texnologiyalar inson tomonidan yaratilgan", figs=[one(83, 2)]),
        card("Venn diagrammasi", "Ikki doira: «Men» va «Ota-onam». Ikkalasiga tegishli narsalar doiralarning umumiy qismiga yoziladi.",
             83, "Daftaringizga Venn diagrammasini chizing", figs=[one(83, 1)]),
    ],
    examples=[
        ex("Akmalning diagrammasi",
           "Akmalning diagrammasida umumiy qismda 2, 3, 4, 5, 10, 12 raqamli texnologiyalar. Akmal va ota-onasining umumiy texnologiyalari nechta?",
           ["Umumiy qismdagi raqamlarni sanaymiz: 2, 3, 4, 5, 10, 12.", "Jami 6 ta."],
           "6 ta", 83, "Akmal va ota-onasi o‘rtasidagi umumiy", fig=one(83, 3)),
    ],
    qs=[
        num("Akmalning Venn diagrammasida faqat Akmalga tegishli nechta texnologiya bor?", "2",
            ["Faqat Akmal doirasida: 9 va 11.", "Jami 2 ta."], 83, "Akmal va ota-onasi o‘rtasidagi umumiy", fig=one(83, 3)),
        num("Akmalning Venn diagrammasida faqat ota-onaga tegishli nechta texnologiya bor?", "4",
            ["Faqat ota-ona doirasida: 1, 6, 7, 8.", "Jami 4 ta."], 83, "Akmal va ota-onasi o‘rtasidagi umumiy", fig=one(83, 3)),
        num("Karim diagrammadagi texnologiyalar sonini $(2 + 6) + (6 + 4) = 18$ deb hisobladi. Aslida diagrammada jami nechta texnologiya bor?", "12",
            ["Karim umumiy 6 tani ikki marta qo‘shib yubordi.", "To‘g‘risi: $2 + 6 + 4 = 12$."],
            84, "Karim qayerda xatoga yo‘l qo‘ydi?", fig=one(83, 3)),
        ch("Jadvalda 8-raqam bilan qaysi texnologiya belgilangan?", ["Robotlar", "Transport", "Onlayn xizmatlar"],
           ["Jadval: 4 — Transport, 8 — Robotlar, 12 — Onlayn xizmatlar."], 83,
           "4 Transport 8 Robotlar 12 Onlayn xizmatlar", fig=one(83, 2)),
        ch("Jadvalda P = 11, L = 7, A = 16, S = 8, T = 14, I = 20, K = 10, R = 15. «11 7 16 8 14 20 10 — 10 16 15 14 16» qaysi ixtiro?",
           ["PLASTIK KARTA", "PLASTIK PAKET", "SMART KARTA"],
           ["11 7 16 8 14 20 10 → P L A S T I K.", "10 16 15 14 16 → K A R T A."],
           84, "zamonaviy foydali ixtirolardan birini bilib olasiz", fig=one(84, 1)),
    ])

finish()
