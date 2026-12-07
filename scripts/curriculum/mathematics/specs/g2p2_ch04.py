"""Matematika 2-sinf, 2-qism: kitobdagi 64-68-mavzular, 24-28-darslar. PDF 51-60."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 2)
one = B.one

start("math-uz-g2-p2", 4, "Operatsiyalar, ifodalar va tenglamalar",
      "grade2/g2p2-ch04-operatsiyalar.json", first=24)

# 64-mavzu -------------------------------------------------------------
lesson(
    "Qo‘shish va ayirish operatsiyalari: ob-havo",
    figures=B.figs(51, 52),
    cards=[
        card("Operatsiya",
             "Obyektni o‘zgartiruvchi amal operatsiya deb ataladi: rangini o‘zgartirish, o‘lchamini o‘zgartirish, "
             "sonni 2 ta orttirish ($7 \\to 9$).\n\nQo‘shish operatsiyasi: $2 + 3$. Ayirish operatsiyasi: $5 - 2$.",
             51, "Obyektni o‘zgartiruvchi amal operatsiya deb ataladi", figs=[one(51, 4)]),
        card("Ob-havo belgilari",
             "Aziz ob-havo jadvalidagi belgilarning rangini, o‘lchamini va sonini o‘zgartirdi. Ikki qatorni solishtiring.",
             51, "Ob-havoni kuzatish jadvalida Aziz", figs=[one(51, 2)]),
        card("Qo‘shish va ayirish bog‘liq",
             "$278 + 395 = 673$ bo‘lsa: $395 + 278 = 673$, $673 - 278 = 395$, $673 - 395 = 278$.",
             52, "278 + 395 = 673 ekanini bilgan holda"),
    ],
    examples=[
        ex("Yog‘ingarchiliksiz kunlar",
           "Toshkentda yiliga o‘rtacha 139 kun yog‘ingarchilik bo‘ladi. Yilda 365 kun. Necha kun yog‘ingarchilik bo‘lmaydi?",
           ["$365 - 139 = 226$.", "Tekshirish: $226 + 139 = 365$."],
           "226 kun", 52, "Toshkentda yiliga o‘rtacha 139 kun"),
    ],
    qs=[
        ch("Rasmdagi jadvaldagi 278, 756, 109, 500 sonlarini kamayish tartibida joylashtiring.",
           ["756, 500, 278, 109", "109, 278, 500, 756", "756, 278, 500, 109"],
           ["Eng kattasi $756$, keyin $500$, $278$, eng kichigi $109$."],
           51, "Kamayish tartibida joylashtiring", fig=one(51, 3)),
        num("Rasmdagi jadvalda: 789 sonini teskari tartibda yozing.", "987",
            ["Raqamlar oxiridan boshlab: 9, 8, 7.", "$987$."], 51, "Sonlarni teskari tartibda yozing", fig=one(51, 3)),
        num("124 ni 80 ta kamaytiring.", "44",
            ["$124 - 80 = 44$."], 52, "80 ta kamaytirish"),
        num("509 sonidan 124 ni ayiring.", "385",
            ["$509 - 124 = 385$."], 52, "509 sonidan ayirish"),
        num("$278 + 395 = 673$ ekanini bilib, $279 + 396$ ni toping.", "675",
            ["Ikkala qo‘shiluvchi 1 tadan ko‘p.", "Yig‘indi 2 ga ko‘p: $673 + 2 = 675$."], 52, "278 + 395 = 673 ekanini bilgan holda"),
        ch("$278 + 395 = 673$ ekanini bilib, $673 - 279$ ni toping.", ["394", "395", "396"],
           ["$673 - 278 = 395$.", "Ayriluvchi 1 ga ko‘p — ayirma 1 ga kam: $394$."], 52, "278 + 395 = 673 ekanini bilgan holda"),
        num("Yanvarda 14 kun bulutli, undan 6 kun kam quyoshli, qolgan kunlarda qor yog‘di. Yanvarda 31 kun. Necha kun qor yog‘di?", "9",
            ["Quyoshli: $14 - 6 = 8$ kun.", "$14 + 8 = 22$.", "Qorli: $31 - 22 = 9$ kun."], 52, "Yanvar oyida 14 kun bulutli"),
        num("Do‘kon 375 ta rangli va undan 36 ta ko‘p oddiy soyabon sotdi. Jami nechta soyabon sotilgan?", "786",
            ["Oddiy: $375 + 36 = 411$.", "$375 + 411 = 786$."], 52, "Dekabr oyida do‘kon 375 ta rangli soyabon"),
        num("Hisoblang: $(365 - 148) + (435 - 326)$", "326",
            ["$365 - 148 = 217$.", "$435 - 326 = 109$.", "$217 + 109 = 326$."], 52, "Ifodalarning qiymatini toping."),
        num("246 bola soyabon bilan keldi, plash kiygan bolalar ulardan 98 ta kam. Jami necha bola kelgan?", "394",
            ["Plashli: $246 - 98 = 148$.", "$246 + 148 = 394$."], 52, "Yomg‘irli kunlarda maktabga 246 nafar bola"),
    ])

# 65-mavzu -------------------------------------------------------------
lesson(
    "Ifodalar va ularning qiymatlari: tabiatshunoslik",
    figures=B.figs(53, 54),
    cards=[
        card("Ifoda va uning qiymati",
             "Amallar kerakli belgilar bilan yozilsa, ifoda hosil bo‘ladi.\n\n"
             "Qavssiz ifoda: $34 + 25 - 17$. Qavsli ifoda: $78 - (26 - 17)$.\n\n"
             "Ifodani hisoblashdan hosil bo‘lgan natija ifodaning qiymati deyiladi.",
             53, "Ifodani hisoblashdan hosil bo‘lgan natija ifodaning qiymati deyiladi."),
        card("Sxema bo‘yicha ifoda",
             "Sxemada ikki amalning natijalari pastdagi katakchada yana amal bilan birlashadi: $(469 + 238) - (570 - 375)$.",
             53, "Amallarni bajaring va sxema bo‘yicha ifoda yozing", figs=[one(53, 3), one(54, 3)]),
    ],
    examples=[
        ex("Sxema bo‘yicha hisoblaymiz",
           "$(469 + 238) - (570 - 375)$ ni hisoblang.",
           ["$469 + 238 = 707$.", "$570 - 375 = 195$.", "$707 - 195 = 512$."],
           "512", 53, "Amallarni bajaring va sxema bo‘yicha ifoda yozing", fig=one(53, 3)),
    ],
    qs=[
        ch("Rasmdagi ifodalarni hisoblang va javoblar qatoriga harflarni qo‘ying. Qaysi so‘z hosil bo‘ladi?",
           ["MASSA", "SAMAS", "MAMAS"],
           ["A: $82 - 57 = 25$.", "M: $31 + 44 = 75$.", "S: $46 - 37 = 9$.", "$75, 25, 9, 9, 25$ → M A S S A."],
           53, "Nima uchun penoplast kubik suvga", fig=one(53, 2)),
        ch("Birinchi taxta 45 dm ga 12 dm, ikkinchisi 34 dm ga 27 dm. Qaysi taxtaning perimetri katta va qancha?",
           ["Ikkinchisiniki, 8 dm ga", "Birinchisiniki, 8 dm ga", "Ikkalasi teng"],
           ["Birinchi: $45 + 12 + 45 + 12 = 114$ dm.", "Ikkinchi: $34 + 27 + 34 + 27 = 122$ dm.", "$122 - 114 = 8$ dm."],
           53, "Bitta taxtaning uzunligi 45 dm"),
        num("Tarozining bir pallasida qop va 270 kg yuk, ikkinchisida ikkita 100 kg, bitta 50 kg va uchta 10 kg tosh. "
            "Tarozi muvozanatda. Qop necha kg?", "10",
            ["Toshlar: $100 + 100 + 50 + 10 + 10 + 10 = 280$ kg.", "$x + 270 = 280$.", "$x = 10$ kg."],
            54, "Tarozining bir pallasiga qumli qop"),
        num("Qulay usulda hisoblang: $(36 + 27) + 24$", "87",
            ["$36 + 24 = 60$.", "$60 + 27 = 87$."], 54, "Qulay usulda hisoblang:"),
        num("Qulay usulda hisoblang: $220 + 34 + 80 + 66$", "400",
            ["$220 + 80 = 300$.", "$34 + 66 = 100$.", "$300 + 100 = 400$."], 54, "Qulay usulda hisoblang:"),
        num("Rasmdagi ifodalardan nechtasining qiymati 100 ga teng?", "5",
            ["$228 - 128$, $11 + 89$, $187 - 87$, $24 + 76$, $64 + 36$ — hammasi $100$.",
             "Qolganlari: $91$, $110$, $90$, $109$, $115$.", "$5$ ta ifoda."],
            54, "Qaysi ifodalar teng qiymatlar hosil qiladi?", fig=one(54, 1)),
        num("Bochkaga 600 l suv quyildi. Birinchi kun 235 l, ikkinchi kun 17 l ko‘proq olindi. Qancha suv qoldi?", "113",
            ["Ikkinchi kun: $235 + 17 = 252$ l.", "$600 - 235 - 252 = 113$ l."], 54, "bochkaga 600 litr suv quyildi"),
        num("Rasmdagi chap sxema: $(287 + 447) - 338$ ni hisoblang.", "396",
            ["$287 + 447 = 734$.", "$734 - 338 = 396$."], 54, "Sxema bo‘yicha ifoda yozing", fig=one(54, 3)),
        num("Rasmdagi o‘ng sxema: $849 - (463 + 219)$ ni hisoblang.", "167",
            ["$463 + 219 = 682$.", "$849 - 682 = 167$."], 54, "Sxema bo‘yicha ifoda yozing", fig=one(54, 3)),
    ])

# 66-mavzu -------------------------------------------------------------
lesson(
    "Harfiy ifodalar, o‘zgaruvchilar",
    figures=B.figs(55, 56),
    cards=[
        card("Harfiy ifoda",
             "Harflarni o‘z ichiga olgan ifoda harfiy ifoda deyiladi. Harflar “o‘zgaruvchilar” deb ataladi.\n\n"
             "$x - t + y$ ifodada uchta o‘zgaruvchi bor: $x$, $y$ va $t$.",
             55, "Harflarni o‘z ichiga olgan ifoda, harfli ifoda deb ataladi."),
        card("Harfga son qo‘yamiz",
             "Harfiy ifodaning qiymatini topish uchun harf o‘rniga uning sonini qo‘yamiz.\n\n"
             "$287 - t + 36$, $t = 119$ bo‘lsa: $287 - 119 + 36 = 204$.",
             55, "Ifodalarning qiymatini hisoblang:"),
        card("Gulxan va kolbalar",
             "Gulxanga yirik va kichik g‘o‘lalar qo‘yiladi. Kimyo darsida probirka va kolbalar ishlatiladi.",
             55, "Gulxanga x ta yirik va t ta kichik", figs=[one(55, 2), one(56, 1)]),
    ],
    examples=[
        ex("Harfiy ifodaning qiymati",
           "$635 + y - 220$ ni hisoblang, bunda $y = 340$.",
           ["$635 + 340 = 975$.", "$975 - 220 = 755$."],
           "755", 55, "Ifodalarning qiymatini hisoblang:"),
    ],
    qs=[
        ch("$x$ kg o‘tin yoqilgandan keyin $y$ kg kul hosil bo‘ldi. Kul o‘tindan qancha yengil?", ["$x - y$", "$x + y$", "$y - x$"],
           ["O‘tin og‘irroq, kul yengilroq.", "Farq: $x - y$."], 55, "x kg o‘tin yoqilganidan keyin"),
        ch("Gulxanga $x$ ta yirik va $t$ ta kichik g‘o‘la qo‘yildi. Jami nechta g‘o‘la?", ["$x + t$", "$x - t$", "$t - x$"],
           ["Jami — qo‘shamiz.", "$x + t$."], 55, "Gulxanga x ta yirik va t ta kichik"),
        ch("“$d$ va 480 sonlari ayirmasi” qanday yoziladi?", ["$d - 480$", "$480 - d$", "$d + 480$"],
           ["Ayirma — ayirish.", "Birinchi $d$, keyin $480$: $d - 480$."], 55, "d va 480 sonlari ayirmasi"),
        num("$t - (a + b + c)$ ni hisoblang, bunda $a = 150$, $b = 130$, $c = 180$, $t = 600$.", "140",
            ["$150 + 130 + 180 = 460$.", "$600 - 460 = 140$."], 55, "Ifodalarning qiymatini hisoblang:"),
        ch("Taqqoslang: $m + 331$ … $m + 229$", [">", "<", "="],
           ["$m$ bir xil.", "$331 > 229$, demak $m + 331 > m + 229$."], 55, "Taqqoslang. d + 229"),
        ch("Taqqoslang: $h - 300$ … $h - 100$", ["<", ">", "="],
           ["Bir xil sondan ko‘proq ayirilsa, natija kichik.", "$h - 300 < h - 100$."], 55, "Taqqoslang. d + 229"),
        ch("Boshlang‘ich sinfga $m$ ta probirka va 12 ta kolba, yuqori sinfga $m$ ta probirka va 23 ta kolba berildi. "
           "Qaysi sinfda idishlar ko‘p?", ["Yuqori sinfda", "Boshlang‘ich sinfda", "Teng"],
           ["$m + 23 > m + 12$.", "Yuqori sinfda ko‘p."], 56, "Masalaning savoliga javob berish uchun tengsizlik yozing."),
        ch("Rasmda 8 ta qizil va 7 ta yashil kolba bor. $8 - 7$ ifoda nimani bildiradi?",
           ["Qizil kolbalar yashildan nechta ko‘pligini", "Jami kolbalar sonini", "Yashil kolbalar sonini"],
           ["$8 + 7 = 15$ — jami kolbalar.", "$8 - 7 = 1$ — qizillar yashildan 1 ta ko‘p."],
           56, "Rasm yordamida ifodaning", fig=one(56, 2)),
        num("Dorixonaga 340 shisha yod va 240 shisha ko‘kdori keltirildi. 127 shisha yod va 72 shisha ko‘kdori sotildi. "
            "Jami qancha qoldi?", "381",
            ["Yod: $340 - 127 = 213$.", "Ko‘kdori: $240 - 72 = 168$.", "$213 + 168 = 381$."], 56, "Dorixonaga 340 shisha yod"),
        num("750 kg kartoshka va 280 kg makkajo‘xori olindi. 476 kg va 123 kg qoldiq qoldi. Qancha kraxmal olingan?", "431",
            ["Kartoshkadan: $750 - 476 = 274$ kg.", "Makkajo‘xoridan: $280 - 123 = 157$ kg.", "$274 + 157 = 431$ kg."],
            56, "Kraxmal olish uchun biz 750 kg kartoshka"),
    ])

# 67-mavzu -------------------------------------------------------------
lesson(
    "Tenglamalar: elektr energiyasi",
    figures=B.figs(57, 58),
    cards=[
        card("Tenglama va uning ildizi",
             "Noma’lum kattalik qatnashgan tenglik tenglama deyiladi. Misol: $x + 120 = 200$.\n\n"
             "Tenglamani to‘g‘ri tenglikka aylantiradigan son — tenglamaning ildizi. Bu yerda $x = 80$.",
             57, "Noma‘lum kattalik qatnashgan tenglik tenglama deyiladi."),
        card("Rozetkalar",
             "Maktab 120 ta rozetka oldi: 36 tasi ikkitalik, qolgani bittalik. Sxemada $36 + x = 120$.",
             57, "Ta‘mirlash uchun maktab 120 ta elektr rozetkasini", figs=[one(57, 2)]),
    ],
    examples=[
        ex("Qavsli tenglama",
           "$223 + (y + 178) = 742$ ni yeching.",
           ["Qavsni bitta noma’lum qo‘shiluvchi deb qaraymiz: $y + 178 = 742 - 223 = 519$.", "$y = 519 - 178 = 341$."],
           "y = 341", 57, "Tenglamalarni yeching."),
    ],
    qs=[
        num("Rasmdagi uyachalarda pastki son yuqoridagi uchta sonning yig‘indisi. So‘roq o‘rnida qaysi son?", "18",
            ["$9 + 7 + 5 = 21$, $5 + 4 + 7 = 16$.", "$5 + 4 + 9 = 18$."],
            57, "67. Tenglamaiar Yondosh mavzu: elektr energiyasi", fig=one(57, 1)),
        num("120 ta rozetkadan 36 tasi ikkitalik. Nechta bittalik rozetka bor?", "84",
            ["$36 + x = 120$.", "$x = 120 - 36 = 84$."], 57, "Ta‘mirlash uchun maktab 120 ta elektr rozetkasini", fig=one(57, 2)),
        ch("Qaysi tenglik tenglama bo‘ladi?", ["$320 + x = 480$", "$700 - 280 = 420$", "$450 - 250 = 250$"],
           ["Tenglamada noma’lum harf bo‘ladi.", "Faqat $320 + x = 480$ da noma’lum $x$ bor."], 57, "Ushbu tengliklardan qaysilari tenglama bo‘ladi?"),
        num("Tenglamani yeching: $480 - (n - 345) = 255$", "570",
            ["$n - 345 = 480 - 255 = 225$.", "$n = 225 + 345 = 570$."], 57, "Tenglamalarni yeching."),
        num("Tenglamani yeching: $561 - (t + 154) = 137$", "270",
            ["$t + 154 = 561 - 137 = 424$.", "$t = 424 - 154 = 270$."], 57, "Tenglamalarni yeching."),
        num("Tumanda 276 ta ko‘p qavatli va 508 ta bir qavatli uy bor. 128 ta va 223 tasiga quyosh batareyasi o‘rnatildi. "
            "Nechta uyga batareya o‘rnatilgan?", "351",
            ["$128 + 223 = 351$."], 58, "Tumanda 276 ta ko‘p qavatli"),
        num("Rasmdagi rozetkalar orasidagi masofalar bir xil: birinchisi 120 da, ikkinchisi 240 da. Jami 6 ta rozetka. "
            "Chetki rozetkalar orasidagi masofa qancha?", "600",
            ["Har oraliq: $240 - 120 = 120$.", "6 ta rozetka orasida 5 ta oraliq.", "$120 + 120 + 120 + 120 + 120 = 600$."],
            58, "Rozetkalar orasidagi masofalar bir xil.", fig=one(58, 2)),
        num("Rasmdagi uchburchakning perimetri 418 cm, ikki tomoni 173 cm va 156 cm. Noma’lum tomoni necha santimetr?", "89",
            ["$173 + 156 = 329$.", "$418 - 329 = 89$ cm."], 58, "Rasmdan uchburchakning noma‘lum tomonini", fig=one(58, 3)),
        num("Telefon 340 minutda, planshet 50 minut ko‘proq vaqtda quvvat oladi. Bitta sim bilan ikkalasi necha minutda zaryad oladi?", "730",
            ["Planshet: $340 + 50 = 390$ minut.", "Navbat bilan: $340 + 390 = 730$ minut."], 58, "Telefon 340 minutda"),
        num("Tenglamani yeching: $760 - (800 - t) = 221$", "261",
            ["$800 - t = 760 - 221 = 539$.", "$t = 800 - 539 = 261$."], 58, "Tenglamalarni yeching."),
    ])

# 68-mavzu -------------------------------------------------------------
lesson(
    "Teskari operatsiyalar: geologiya",
    figures=B.figs(59, 60),
    cards=[
        card("Teskari operatsiya",
             "Obyektni dastlabki holatga qaytaradigan amal teskari operatsiya deb ataladi.\n\n"
             "$+80$ ning teskarisi $-80$: $400 + 80 = 480$, $480 - 80 = 400$.",
             59, "teskari operatsiya deb ataladi.", figs=[one(59, 3)]),
        card("Qo‘shib, keyin ayirsak",
             "Songa qo‘shib, keyin xuddi shu sonni ayirsak, boshlang‘ich son qoladi: $789 - 300 + 300 = 789$, $a + 11 - 11 = a$.",
             60, "Hisoblang. Nimani sezdingiz?"),
    ],
    examples=[
        ex("Jasurning soni",
           "Jasur son o‘yladi, unga 57 ni qo‘shib 78 ni hosil qildi. U qaysi sonni o‘ylagan?",
           ["Teskari operatsiya: $78 - 57$.", "$78 - 57 = 21$."],
           "21", 59, "Jasur son o‘yladi, unga 57 ni qo‘shib", fig=one(59, 2)),
    ],
    qs=[
        num("Hisoblang: $457 - 223 + 223$", "457",
            ["$223$ ni ayirib, yana qo‘shdik.", "Son o‘zgarmaydi: $457$."], 60, "Hisoblang. Nimani sezdingiz?"),
        ch("$x + y - y$ nimaga teng?", ["$x$", "$y$", "$x + 2y$"],
           ["$y$ ni qo‘shib, keyin ayirdik.", "$x$ qoladi."], 60, "Amallarni bajaring."),
        num("700 kg ko‘mir keltirildi. Birinchi kun 26 kg sarflandi, bu ikkinchi kundagidan 7 kg kam. Necha kg qoldi?", "641",
            ["Ikkinchi kun: $26 + 7 = 33$ kg.", "$700 - 26 - 33 = 641$ kg."], 60, "Uyni isitish uchun 700 kg"),
        num("Dushanba muzeyga 280 kishi keldi, bu seshanbadagidan 10 ta, chorshanbadagidan 40 ta kam. 3 kunda necha kishi keldi?", "890",
            ["Seshanba: $280 + 10 = 290$.", "Chorshanba: $280 + 40 = 320$.", "$280 + 290 + 320 = 890$."],
            60, "Geologiya muzeyiga dushanba kuni 280"),
        num("Rasmdagi jadval: 276 sonida yuzliklar va birliklar raqamining o‘rnini almashtiring.", "672",
            ["Yuzliklar $2$, birliklar $6$.", "Almashtirsak: $672$."], 60, "Berilgan operatsiyalarni bajaring.", fig=one(60, 2)),
        ch("Rasmdagi jadval: AYIQ so‘zini teskari yozing.", ["QIYA", "QAYI", "YIQA"],
           ["Oxiridan: Q, I, Y, A.", "QIYA."], 60, "Berilgan operatsiyalarni bajaring.", fig=one(60, 2)),
        num("Tenglamani yeching: $(561 - x) - 98 = 132$", "331",
            ["$561 - x = 132 + 98 = 230$.", "$x = 561 - 230 = 331$."], 60, "(561 - x ) - 98 = 132"),
        num("Tenglamani yeching: $(y - 211) + 117 = 658$", "752",
            ["$y - 211 = 658 - 117 = 541$.", "$y = 541 + 211 = 752$."], 60, "(561 - x ) - 98 = 132"),
        num("Karyerda 156 ta buldozer bor, ular ekskavatorlardan 78 ta kam. Hammasi bo‘lib nechta mashina?", "390",
            ["Ekskavatorlar: $156 + 78 = 234$.", "$156 + 234 = 390$."], 60, "Karyerda 156 ta buldozer ishlaydi."),
    ])

finish()
