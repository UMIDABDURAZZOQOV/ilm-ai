"""Matematika 2-sinf, 4-qism: takrorlash, yakuniy dars va mantiqiy topshiriqlar — kitobdagi 147-149-mavzular, yakuniy dars va mantiqiy topshiriqlar, 33-darsdan boshlab. PDF 69-82."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 4)
one = B.one

start("math-uz-g2-p4", 2, "Takrorlash va mantiqiy topshiriqlar",
      "grade2/g2p4-ch03-takrorlash-mantiqiy.json", first=33)


# 147-mavzu ------------------------------------------------------------
lesson(
    "Takrorlash: kasblar va masalalar",
    figures=B.figs(69, 70),
    cards=[
        card("Sxema bo‘yicha masala",
             "Sxema masaladagi miqdorlarni kesmalar bilan ko‘rsatadi. “Ko‘p” bo‘lsa — qo‘shamiz, “kam” bo‘lsa — ayiramiz, “marta ko‘p” bo‘lsa — ko‘paytiramiz.\n\n"
             "Masalan, pirojniylar 46 ta, kruassanlar 25 ta ko‘p: $46 + 25 = 71$; hammasi $46 + 71 = 117$.",
             69, "Sxema bo‘yicha masala tuzing.", figs=[one(69, 2)]),
        card("Tenglamalarni takrorlaymiz",
             "Noma’lum bo‘linuvchi = bo‘linma · bo‘luvchi; noma’lum ko‘paytuvchi = ko‘paytma : ma’lum ko‘paytuvchi.\n\n"
             "$x : 5 = 100 \\Rightarrow x = 500$; $x \\cdot 40 = 400 \\Rightarrow x = 10$.",
             70, "Tenglamalarni yeching. x : 5 = 100"),
    ],
    examples=[
        ex("To‘garaklar",
           "75 nafar o‘quvchi ijodiy to‘garakda: 48 nafari tasviriy san’at, 15 nafari teatr, qolganlari kulolchilik to‘garagida. Kulolchilik to‘garagida necha nafar o‘quvchi bor?",
           ["$48 + 15 = 63$.", "$75 - 63 = 12$."],
           "12 nafar", 69, "Ikkinchi sinflarning 75 nafar o‘quvchisi ijodiy to‘garakda"),
    ],
    qs=[
        num("Rasmdagi a) sxema: pirojniylar 46 ta, kruassanlar 25 ta ko‘p. Hammasi bo‘lib nechta pishiriq?", "117",
            ["Kruassanlar: $46 + 25 = 71$.", "Hammasi: $46 + 71 = 117$."], 69,
            "Sxema bo‘yicha masala tuzing.", fig=one(69, 2)),
        num("Rasmdagi b) sxema: jami 27 kg. Un 5 kg, shakar undan 4 marta ko‘p. Yong‘oq necha kilogramm?", "2",
            ["Shakar: $5 \\cdot 4 = 20$ kg.", "Yong‘oq: $27 - 5 - 20 = 2$ kg."], 69,
            "Sxema bo‘yicha masala tuzing.", fig=one(69, 2)),
        ch("Ekskursiyalar sonini o‘sish tartibida joylashtiring: 214, 241, 201, 211, 125, 152.",
           ["125, 152, 201, 211, 214, 241", "125, 152, 211, 201, 214, 241", "152, 125, 201, 211, 241, 214", "241, 214, 211, 201, 152, 125"],
           ["Avval yuzliklar: 1 yuzlikli — 125, 152; 2 yuzlikli — qolganlari.", "So‘ng o‘nliklar va birliklar: 201, 211, 214, 241."], 69,
           "Bu barcha sonlarni o‘sish tartibida joylashtiring."),
        num("Rasmdagi uylar: birinchisida 140 ta xonadon, ikkinchisida 70 ta kam, uchinchisida ikkinchisidan 3 marta ko‘p. Uchinchi uyda nechta xonadon bor?", "210",
            ["Ikkinchi uy: $140 - 70 = 70$.", "Uchinchi uy: $70 \\cdot 3 = 210$."], 70,
            "Rasm bo‘yicha masala tuzing.", fig=one(70, 1)),
        num("Tenglamani yeching: $600 : x = 60$.", "10",
            ["$x = 600 : 60 = 10$."], 70, "Tenglamalarni yeching. x : 5 = 100"),
        num("Tenglamani yeching: $10 \\cdot x = 1000$.", "100",
            ["$x = 1000 : 10 = 100$."], 70, "Tenglamalarni yeching. x : 5 = 100"),
        num("Tikuvchida 38 m yashil va 26 m sariq mato bor. Barchasidan 8 ta choyshab tikdi. Har bir choyshabga necha metr mato ketgan?", "8",
            ["$38 + 26 = 64$ m.", "$64 : 8 = 8$ m."], 70, "Har bir choyshabga necha metr mato ketgan?"),
    ])

# 148-mavzu ------------------------------------------------------------
lesson(
    "Takrorlash: miyani mashq qildiramiz",
    figures=B.figs(71, 72),
    cards=[
        card("Sonli nurdagi qonuniyat",
             "Sonli nurda belgilangan sonlar: 0, 10, 30, 60, 100. Ularning orasidagi farqlar 10, 20, 30, 40 — har safar 10 ga ortadi. Keyingi farq 50, demak navbatdagi son $100 + 50 = 150$.",
             71, "Qonuniyatni aniqlang va sonli nurda qanday son oxirgi", figs=[one(71, 2)]),
        card("Harfli ifodalar",
             "Sotilgan $a$ ta va qolgan $b$ ta tovar — dastlab $a + b$ ta bo‘lgan. Narxi ikki marta arzon — $k : 2$. Bitta koptok $f$ so‘m bo‘lsa, 6 tasi — $f \\cdot 6$.",
             72, "Shunday 6 ta koptok uchun qancha pul"),
    ],
    examples=[
        ex("Velosipedchilar",
           "Birinchi velosipedchi 12 km yurdi, ikkinchisi 6 km ko‘p yurdi. Ikkalasi birgalikda necha kilometr yurgan?",
           ["Ikkinchisi: $12 + 6 = 18$ km.", "Birgalikda: $12 + 18 = 30$ km."],
           "30 km", 72, "Sxema bo‘yicha masala tuzing."),
    ],
    qs=[
        num("Rasmdagi jadval: 1-jamoa 3 ta daraxtning har biridan 23 tadan narsa topdi. Jamoa jami nechta narsa topgan?", "69",
            ["$23 \\cdot 3 = 69$."], 71, "Har bir jamoa bog‘dagi daraxtlardan nechta narsa topgan?", fig=one(71, 1)),
        num("Rasmdagi jadval: 1-jamoa 23 tadan 3 daraxtdan, 2-jamoa 41 tadan 2 daraxtdan, 3-jamoa 33 tadan 2 daraxtdan narsa topdi. Hammasi bo‘lib nechta narsa?", "217",
            ["$23 \\cdot 3 = 69$, $41 \\cdot 2 = 82$, $33 \\cdot 2 = 66$.", "$69 + 82 + 66 = 217$."], 71,
            "Jamoalar hammasi bo‘lib nechta narsa topganlar?", fig=one(71, 1)),
        num("Rasmdagi sonli nur: 0, 10, 30, 60, 100, ?. Oxirgi bo‘linmaga qaysi son mos keladi?", "150",
            ["Farqlar: 10, 20, 30, 40.", "Keyingi farq 50: $100 + 50 = 150$."], 71,
            "Qonuniyatni aniqlang va sonli nurda qanday son oxirgi", fig=one(71, 2)),
        ch("Hisoblamasdan eng katta qiymatli ifodani toping.",
           ["$100 \\cdot (40 + 40)$", "$30 \\cdot 100$", "$140 \\cdot 5$", "$290 - 12$"],
           ["$100 \\cdot 80 = 8000$.", "$30 \\cdot 100 = 3000$, $140 \\cdot 5 = 700$, $290 - 12 = 278$."], 71,
           "Hisoblamasdan eng katta qiymatga ega bo‘lgan ifodani toping."),
        ch("Sport kostyumi $k$ so‘m, krossovka undan ikki marta arzon. Krossovka narxi qaysi ifoda?",
           ["$k : 2$", "$k \\cdot 2$", "$k - 2$", "$k + 2$"],
           ["Ikki marta arzon — 2 ga bo‘lamiz."], 72, "Krossovkalar narxi sport kastumlari narxidan ikki marta"),
        num("Rasmdagi sxema: birinchi velosipedchi 12 km, ikkinchisi 6 km ko‘p yurdi. Jami necha kilometr?", "30",
            ["$12 + 6 = 18$.", "$12 + 18 = 30$ km."], 72, "Sxema bo‘yicha masala tuzing.", fig=one(72, 1)),
        num("Rasmdagi topishmoq: ikki g‘ildirak 16 ga teng, uchta ikki g‘ildirakli velosiped 66 ga teng. Uch g‘ildirakli velosiped nechaga teng?", "30",
            ["Bitta g‘ildirak: $16 : 2 = 8$.", "Bitta velosiped: $66 : 3 = 22$, ramasi $22 - 16 = 6$.",
             "Uch g‘ildirakli: $8 \\cdot 3 + 6 = 30$."], 72, "O‘yiab ko‘ring. O + O = 16", fig=one(72, 2)),
        num("Hisoblang: $7 \\cdot 45$.", "315",
            ["$7 \\cdot 40 + 7 \\cdot 5 = 280 + 35 = 315$."], 72, "7. Hisoblang. 42 - 5"),
        num("Hisoblang: $34 \\cdot 7$.", "238",
            ["$30 \\cdot 7 + 4 \\cdot 7 = 210 + 28 = 238$."], 72, "7. Hisoblang. 42 - 5"),
    ])

# 149-mavzu ------------------------------------------------------------
lesson(
    "Takrorlash: o‘lchov birliklari",
    figures=B.figs(73, 74),
    cards=[
        card("Kattaliklar va birliklar",
             "Uzunlik — metr (m), massa — kilogramm (kg), yuz — kvadrat metr (m²), hajm — kub metr (m³) va litr (l).",
             73, "Nimani nima bilan tutashtirish kerakligini toping.", figs=[one(73, 1)]),
        card("Bir xil birlikka keltirib taqqoslash",
             "Taqqoslashdan oldin kattaliklarni bir xil birlikka keltiramiz: $25$ m $= 250$ dm $> 240$ dm; $500$ m $\\cdot 2 = 1000$ m $= 1$ km.",
             73, "Taqqoslang. 25 m 240 dm"),
    ],
    examples=[
        ex("Ikki xil masala",
           "a) 20 kishi beshta chodirga baravar joylashdi. Bitta chodirda necha kishi? b) 20 kishi 5 kishidan chodirlarga joylashdi. Nechta chodir kerak?",
           ["a) Teng bo‘lish: $20 : 5 = 4$ kishi.", "b) Sig‘diruv bo‘yicha bo‘lish: $20 : 5 = 4$ ta chodir.",
            "Ifoda bir xil, lekin javob birligi har xil: kishilar va chodirlar."],
           "a) 4 kishi; b) 4 ta chodir", 74, "Masalalarni yeching. Ularning farqiarini toping."),
    ],
    qs=[
        ch("Rasmdagi jadvalda “kvadrat metr” qaysi kattalikning birligi?",
           ["Yuz", "Hajm", "Massa", "Uzunlik"],
           ["Kvadrat metr (m²) — yuz birligi."], 73, "Nimani nima bilan tutashtirish kerakligini toping.", fig=one(73, 1)),
        ch("Rasmdagi jadvalda “kilogramm” qaysi belgi bilan yoziladi?",
           ["kg", "m", "m³", "l"],
           ["Kilogramm — massa birligi, belgisi kg."], 73, "Nimani nima bilan tutashtirish kerakligini toping.", fig=one(73, 1)),
        num("Rasmdagi jadval: bitta kostyumga 3 m mato, kostyumlar 32 ta. Jami necha metr mato kerak?", "96",
            ["$3 \\cdot 32 = 90 + 6 = 96$ m."], 73, "Jadval bo‘yicha masala tuzing.", fig=one(73, 2)),
        num("Rasmdagi jadval: bitta kostyumga 5 m, jami 500 m mato. Nechta kostyum?", "100",
            ["$500 : 5 = 100$."], 73, "Jadval bo‘yicha masala tuzing.", fig=one(73, 2)),
        num("Rasmdagi jadval: 7 ta kostyumga jami 420 m mato. Bitta kostyumga necha metr?", "60",
            ["$420 : 7 = 60$ m."], 73, "Jadval bo‘yicha masala tuzing.", fig=one(73, 2)),
        ch("Taqqoslang: $34$ kg va $8$ kg $\\cdot 4$.",
           ["$34$ kg $> 8$ kg $\\cdot 4$", "$34$ kg $< 8$ kg $\\cdot 4$", "$34$ kg $= 8$ kg $\\cdot 4$", "Taqqoslab bo‘lmaydi"],
           ["$8 \\cdot 4 = 32$ kg.", "$34 > 32$."], 73, "Taqqoslang. 25 m 240 dm"),
        num("Hisoblang: $(974 - 445 + 71) : 100 \\cdot 4$.", "24",
            ["$974 - 445 = 529$, $529 + 71 = 600$.", "$600 : 100 = 6$, $6 \\cdot 4 = 24$."], 74, "8. Hisoblang."),
        num("Hisoblang: $(7 \\cdot 48 + 64) : 4 \\cdot 5$.", "500",
            ["$7 \\cdot 48 = 336$, $336 + 64 = 400$.", "$400 : 4 = 100$, $100 \\cdot 5 = 500$."], 74, "8. Hisoblang."),
    ])

# Yakuniy dars ---------------------------------------------------------
lesson(
    "Yakuniy dars: men va olam",
    figures=B.figs(75, 76),
    cards=[
        card("Yil davomida nimalarni o‘rgandik",
             "Ko‘paytirish va bo‘lish, amallar tartibi, tenglamalar, yuz va hajm, aylana va doira — matematika hayotimizning ko‘p sohalari bilan bog‘liq.",
             75, "Keling, biz nimalar haqida gaplashganimizni va nimalarni o‘rganganimizni yodga olaylik."),
        card("Amallar algoritmi",
             "$a \\cdot (b - c) : d + (e - f) - m + k$ ifodada avval qavslar: $b - c$, keyin $e - f$; so‘ng chapdan o‘ngga ko‘paytirish va bo‘lish; oxirida qo‘shish va ayirish.",
             76, "Harflarni amallarning bajarilish tartibida qo‘ying.", figs=[one(76, 1)]),
    ],
    examples=[
        ex("Shakllar yuzi",
           "Tomonlari 4 cm va 2 cm bo‘lgan to‘g‘ri to‘rtburchakning yuzini toping.",
           ["Yuz = bo‘yi · eni.", "$4 \\cdot 2 = 8$ cm²."],
           "8 cm²", 76, "Shakllarning yuzini toping."),
    ],
    qs=[
        ch("Rasmdagi misollarni hisoblang: I $= 48 + 43$, A $= 81 - 54$, T $= 57 - 28$, B $= 39 + 58$. Javoblar 29, 27, 97, 91, 27, 29 tartibida qaysi so‘zni beradi?",
           ["TABIAT", "TABIBA", "BATIAT", "TIBIAT"],
           ["I $= 91$, A $= 27$, T $= 29$, B $= 97$.", "29 — T, 27 — A, 97 — B, 91 — I, 27 — A, 29 — T: TABIAT."], 75,
           "Hisoblang. 29 27 97 91 27 29", fig=one(75, 1)),
        ch("$a \\cdot b \\cdot c$ formulasi bilan nima topiladi?",
           ["Hajm", "Perimetr", "Yuz", "Radius"],
           ["Uchta o‘lchamning ko‘paytmasi — hajm."], 75, "Hajm o‘lchov birligi"),
        ch("Hajmning o‘lchov birligini tanlang.",
           ["cm³", "cm²", "cm¹", "cm"],
           ["Hajm kub birliklarda o‘lchanadi: cm³."], 75, "Hajm o‘lchov birligi"),
        num("Kubning nechta yog‘i bor?", "6",
            ["Kubning 6 ta teng kvadrat yog‘i bor."], 75, "Kubning nechta yog‘i bor?"),
        num("Hisoblang: $76 \\cdot 3$.", "228",
            ["$70 \\cdot 3 + 6 \\cdot 3 = 210 + 18 = 228$."], 75, "Kubning nechta yog‘i bor?"),
        ch("908 sonida qaysi xona ishtirok etmayapti?",
           ["O‘nliklar", "Yuzliklar", "Birliklar", "Hamma xonalar bor"],
           ["908 = 9 yuzl. 0 o‘nl. 8 birl.", "O‘nliklar xonasida 0."], 75, "xonasi ishtirok etmayapti"),
        ch("Rasmdagi harflarni amallarning bajarilish tartibida qo‘ysak, qaysi so‘z hosil bo‘ladi?",
           ["kasblar", "skablar", "kablars", "baklars"],
           ["1) $b - c$ — k; 2) $e - f$ — a; 3) $a \\cdot$ — s; 4) $: d$ — b.", "5) $+$ — l; 6) $- m$ — a; 7) $+ k$ — r.", "So‘z: kasblar."], 76,
           "Harflarni amallarning bajarilish tartibida qo‘ying.", fig=one(76, 1)),
        ch("Rasmdagi shakllar yuzini kamayish tartibida joylashtirsak, harflardan qaysi so‘z hosil bo‘ladi?",
           ["MADANIYAT", "MADINAYAT", "ADAMNIYAT", "MANDAIYAT"],
           ["M $= 4 \\cdot 4 = 16$, A $= 5 \\cdot 2 = 10$, D $= 3 \\cdot 3 = 9$, A $= 4 \\cdot 2 = 8$, N $= 3 \\cdot 2 = 6$.",
            "I $= 5 \\cdot 1 = 5$, Y $= 2 \\cdot 2 = 4$, A $= 3 \\cdot 1 = 3$, T $= 1 \\cdot 1 = 1$.", "MADANIYAT."], 76,
           "Natijalarni kamayish tartibida joylashtiring.", fig=one(76, 2)),
        num("Rasmdagi eng katta shakl M — tomoni 4 cm bo‘lgan kvadrat. Uning yuzi necha kvadrat santimetr?", "16",
            ["$4 \\cdot 4 = 16$ cm²."], 76, "Shakllarning yuzini toping.", fig=one(76, 2)),
    ])

# Yakuniy dars (davomi) ------------------------------------------------
lesson(
    "Yakuniy dars: hajm, yuz va mantiq",
    figures=B.figs(77),
    cards=[
        card("Hajmlarni taqqoslash",
             "Hajm = bo‘yi · eni · balandligi. Hajmlarni taqqoslash uchun har birini hisoblaymiz: $5 \\cdot 3 \\cdot 4 = 60$, $4 \\cdot 4 \\cdot 4 = 64$, $7 \\cdot 3 \\cdot 3 = 63$ cm³.",
             77, "Eng katta hajmga ega bo‘lgan shaklni toping.", figs=[one(77, 1)]),
        card("Yuzdan tomonni topish",
             "To‘g‘ri to‘rtburchak yuzi = bo‘yi · eni. Yuz va bir tomon ma’lum bo‘lsa, ikkinchi tomon = yuz : ma’lum tomon.\n\n"
             "Yuzi 310 cm², bo‘yi 31 cm: eni $310 : 31 = 10$ cm.",
             77, "uning enini toping"),
    ],
    examples=[
        ex("Anvarning soni",
           "Anvar ikki xonali sonni bir xonali songa ko‘paytirib, 77 ni hosil qildi. Bular qaysi sonlar?",
           ["$77 = 7 \\cdot 11$.", "Ikki xonali son — 11, bir xonali son — 7."],
           "$11 \\cdot 7 = 77$", 77, "77 sonini hosil qilish uchun Anvar ikki xonali sonni bir xonali"),
    ],
    qs=[
        ch("Rasmdagi uchta shakldan qaysi birining hajmi eng katta?",
           ["Tomoni 4 cm bo‘lgan kub (64 cm³)", "5 cm, 3 cm, 4 cm li kuboid (60 cm³)", "7 cm, 3 cm, 3 cm li kuboid (63 cm³)", "Hajmlari teng"],
           ["$5 \\cdot 3 \\cdot 4 = 60$.", "$4 \\cdot 4 \\cdot 4 = 64$.", "$7 \\cdot 3 \\cdot 3 = 63$.", "Eng kattasi — kub."], 77,
           "Eng katta hajmga ega bo‘lgan shaklni toping.", fig=one(77, 1)),
        num("To‘g‘ri to‘rtburchakning tomonlari 25 cm va 5 cm. Yuzi necha kvadrat santimetr?", "125",
            ["$25 \\cdot 5 = 125$ cm²."], 77, "uning yuzini toping"),
        num("To‘g‘ri to‘rtburchakning yuzi 310 cm², bo‘yi 31 cm. Eni necha santimetr?", "10",
            ["$310 : 31 = 10$ cm."], 77, "uning enini toping"),
        num("To‘g‘ri to‘rtburchakning yuzi 400 cm², eni 10 cm. Bo‘yi necha santimetr?", "40",
            ["$400 : 10 = 40$ cm."], 77, "uning bo‘yini toping"),
        num("Rasmdagi sharbatlar: sariq qadoq 4 ming so‘m. Sariq + ko‘k = 10. Ko‘k qadoq necha ming so‘m?", "6",
            ["$10 - 4 = 6$ ming so‘m."], 77, "O‘ylab ko‘ring.", fig=one(77, 2)),
        num("Rasmdagi sharbatlar: sariq 4, ko‘k 6 ming so‘m, sariq + qizil + ko‘k = 15. Qizil qadoq necha ming so‘m?", "5",
            ["$15 - 4 - 6 = 5$ ming so‘m.", "Tekshiramiz: $4 + 5 - 6 = 3$ — to‘g‘ri."], 77,
            "O‘ylab ko‘ring.", fig=one(77, 2)),
        ch("Ikki xonali sonni bir xonali songa ko‘paytirib 77 hosil qilindi. Bular qaysi sonlar?",
           ["11 va 7", "17 va 7", "70 va 7", "77 va 1"],
           ["$11 \\cdot 7 = 77$; 11 — ikki xonali, 7 — bir xonali."], 77,
           "77 sonini hosil qilish uchun Anvar ikki xonali sonni bir xonali"),
    ])

# Mantiqiy topshiriqlar -------------------------------------------------
lesson(
    "Mantiqiy topshiriqlar (1)",
    figures=B.figs(78, 79),
    cards=[
        card("Mantiqiy fikrlash",
             "Mantiqiy masalada avval nima ma’lumligini va nima so‘ralganini ajratamiz, keyin shartlarni birma-bir tekshiramiz. Ba’zan barcha variantlarni sanab chiqish kerak bo‘ladi.",
             78, "O‘yiab ko‘ring."),
        card("Variantlarni sanash",
             "Pomidorli yashik 6 kg, bodringli 5 kg, jami 56 kg: $6 \\cdot 1 + 5 \\cdot 10 = 56$ va $6 \\cdot 6 + 5 \\cdot 4 = 56$ — ikki variant.",
             79, "Pomidorli va bodringli yashiklar soni nechta bo‘lishi"),
    ],
    examples=[
        ex("Chigit qadash",
           "Ikki kishi ikki soatda ikkita qatorga chigit qadaydi. Necha kishi to‘rt soatda to‘rtta qatorga chigit qadaydi?",
           ["Bir kishi 2 soatda 1 qatorga qadaydi.", "4 soatda bir kishi 2 qatorga qadaydi.", "4 qator uchun 2 kishi kerak."],
           "2 kishi", 78, "Necha kishi to‘rt soatda to‘rtta qatorga chigit qadaydi?"),
    ],
    qs=[
        ch("Yulduzchalar o‘rniga qaysi belgilarni qo‘ysak, $((2 + 3) * (4 + 5) * (6 + 7) * (8 + 9)) : 10 = 1$ to‘g‘ri bo‘ladi?",
           ["$+$, $+$, $-$", "$+$, $-$, $+$", "$-$, $+$, $+$", "$+$, $+$, $+$"],
           ["Qavslar: 5, 9, 13, 17.", "Natija 1 bo‘lishi uchun ichki qiymat 10 bo‘lishi kerak.", "$5 + 9 + 13 - 17 = 10$."], 78,
           "Yulduzchalar o‘rniga kerakli amal belgilarini"),
        ch("Zanjirni davom ettiring: 6, 9, 8, 12, 10, 15, ...",
           ["12, 18", "14, 18", "12, 20", "11, 16"],
           ["Toq o‘rinlardagi sonlar: 6, 8, 10 — 2 ga ortadi, keyingisi 12.", "Juft o‘rinlardagi sonlar: 9, 12, 15 — 3 ga ortadi, keyingisi 18."], 78,
           "Qonuniyatni aniqiang va zanjirni davom ettiring"),
        num("Ikki kishi ikki soatda ikkita qatorga chigit qadaydi. Necha kishi to‘rt soatda to‘rtta qatorga chigit qadaydi?", "2",
            ["Bir kishi 2 soatda 1 qator, 4 soatda 2 qator qadaydi.", "4 qator uchun $4 : 2 = 2$ kishi."], 78,
            "Necha kishi to‘rt soatda to‘rtta qatorga chigit qadaydi?"),
        num("Kitob 200 betdan iborat. 50 varaq 9 mm qalinlikda. Kitobning qalinligi necha millimetr?", "18",
            ["Bir varaqda 2 bet: $200 : 2 = 100$ varaq.", "100 varaq — 50 varaqdan 2 marta ko‘p: $9 \\cdot 2 = 18$ mm."], 78,
            "Sport haqidagi kitob 200 betdan iborat."),
        num("Yashikda 10 kg behi bor edi. Ona 10 kg behidan murabbo qaynatdi, qolganidan 3 banka sharbat qilmoqchi. Har bir bankaga necha kilogramm behi ketadi?", "0",
            ["$10 - 10 = 0$ kg behi qoldi.", "$0 : 3 = 0$ — sharbatga behi qolmagan."], 78,
            "Har bir bankaga qanchadan behi ketadi?"),
        num("56 kg sabzavot: pomidorli yashikka 6 kg, bodringli yashikka 5 kg joylanadi. Yashiklar sonining nechta varianti bor?", "2",
            ["$56 - 6 = 50$, $50 : 5 = 10$ — 1 ta pomidorli, 10 ta bodringli.", "$56 - 36 = 20$, $20 : 5 = 4$ — 6 ta pomidorli, 4 ta bodringli.",
             "Boshqa sonlarda qoldiq 5 ga bo‘linmaydi: 2 ta variant."], 79,
            "Sizda nechta variant hosil bo ldi?"),
        num("Mantiqasqonning bir listiga 8 ta manti sig‘adi, har birida 4 ta list. Ikkita mantiqasqonda bir vaqtda nechta manti pishadi?", "64",
            ["Bitta mantiqasqonda: $8 \\cdot 4 = 32$.", "Ikkitasida: $32 \\cdot 2 = 64$."], 79,
            "ikkita mantiqasqonda bir vaqtda nechta manti pishirish"),
        ch("Rasmdagi chiziq: gunafshalar eng kam, chinnigullar eng ko‘p. Jami 7 ta gul, har bir tur soni turlicha. Nechtadan o‘smoqda?",
           ["1 gunafsha, 2 gulsapsar, 4 chinnigul", "2 gunafsha, 2 gulsapsar, 3 chinnigul", "1 gunafsha, 3 gulsapsar, 3 chinnigul", "3 gunafsha, 2 gulsapsar, 2 chinnigul"],
           ["Uchta turli son, yig‘indisi 7, eng kichigi gunafsha.", "$1 + 2 + 4 = 7$ — yagona variant."], 79,
           "nechta gunafsha, gulsapsar va chinnigul", fig=one(79, 1)),
        num("Do‘konda qizil, ko‘k va kulrang gilam bor. Xaridor turli rangdagi ikkita gilam oldi. Nechta variant bo‘lishi mumkin?", "3",
            ["Qizil va ko‘k, qizil va kulrang, ko‘k va kulrang.", "Jami 3 ta variant."], 79, "Gilamlar qanday ranglarda bo‘lishi mumkin."),
    ])

lesson(
    "Mantiqiy topshiriqlar (2)",
    figures=B.figs(80, 81, 82),
    cards=[
        card("Noma’lumni tanlab topish",
             "Bir xil belgilar bir xil sonni bildiradi. Sonni tanlab, tenglikka qo‘yib tekshiramiz.\n\n"
             "$t \\cdot 3 + (t + t) - 24 : t = 26$ da $t = 6$: $18 + 12 - 4 = 26$.",
             80, "Tuyalar ortiga qanday son yashirilgan?", figs=[one(80, 1)]),
        card("Juftliklarni sanash",
             "3 xil bo‘tqa va 3 xil ichimlikdan har bir bo‘tqani har bir ichimlik bilan juftlaymiz: $3 \\cdot 3 = 9$ juftlik.",
             82, "Ertalabki nonushta uchun mumkin bolgan barcha taomlar juftligini yozing.", figs=[one(82, 1)]),
    ],
    examples=[
        ex("Bannerni kesish",
           "8 m li banner 2 metrdan teng qismlarga kesiladi. Bir kesish 1 minut. Necha minut ketadi?",
           ["Qismlar: $8 : 2 = 4$ ta.", "4 qism uchun 3 marta kesish kifoya.", "3 minut."],
           "3 minut", 81, "Butun bannerni teng qismlarga bo‘lish uchun necha minut"),
    ],
    qs=[
        num("Rasmdagi tenglikda har bir tuya bir xil sonni bildiradi: tuya $\\cdot 3 +$ (tuya $+$ tuya) $- 24 :$ tuya $= 26$. Tuya ortida qaysi son?", "6",
            ["6 ni sinab ko‘ramiz: $6 \\cdot 3 = 18$, $6 + 6 = 12$, $24 : 6 = 4$.", "$18 + 12 - 4 = 26$ — to‘g‘ri."], 80,
            "Tuyalar ortiga qanday son yashirilgan?", fig=one(80, 1)),
        ch("Rasmdagi tanlov: Malika va Komila lagan yasamagan, ko‘zani Malika yasagan. Komila nima yasagan?",
           ["Choynak", "Lagan", "Ko‘za", "Hech narsa"],
           ["Ko‘za — Malikaniki.", "Komila lagan yasamagan, demak choynak.", "Lagan — Vaziraniki."], 80,
           "Qizlarning har biri nima yasagan?", fig=one(80, 2)),
        ch("Rasmdagi tanlovda Vazira nima yasagan?",
           ["Lagan", "Choynak", "Ko‘za", "Piyola"],
           ["Malika — ko‘za, Komila — choynak.", "Qolgani — lagan, uni Vazira yasagan."], 80,
           "Qizlarning har biri nima yasagan?", fig=one(80, 2)),
        ch("20 m arqonni chizg‘ichsiz 5 metrdan teng 4 qismga qanday bo‘lish mumkin?",
           ["Ikki marta teng buklab, buklangan joylardan kesish", "Uch marta buklash", "Ko‘z bilan chamalab kesish", "Arqonni 5 marta buklash"],
           ["Bir marta buklasak — 10 m dan 2 qism.", "Yana buklasak — 5 m dan 4 qism."], 81,
           "Arqonni qanday bo‘lish kerak?"),
        num("8 m li bannerdan har minutda 2 m kesib olinadi. Butun bannerni teng qismlarga bo‘lish uchun necha minut ketadi?", "3",
            ["$8 : 2 = 4$ qism.", "Oxirgi qism o‘zi qoladi: 3 marta kesish — 3 minut."], 81,
            "Butun bannerni teng qismlarga bo‘lish uchun necha minut"),
        num("Rasmdagi nonushta: 3 xil bo‘tqa (qora bug‘doy, manniy, suli) va 3 xil ichimlik (choy, qatiq, sharbat). Nechta juftlik tuzish mumkin?", "9",
            ["Har bir bo‘tqa 3 ta ichimlik bilan juftlanadi.", "$3 \\cdot 3 = 9$."], 82,
            "Ertalabki nonushta uchun mumkin bolgan barcha taomlar juftligini yozing.", fig=one(82, 1)),
    ])
finish()
