"""Matematika 1-sinf, 2-qism: 66-73-mavzular (ikki xonali sonlarni ayirish, ko‘p komponentli qo‘shish, tarkibli ifodalar). PDF 53-68."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 2)
one = B.one

start("math-uz-g1-p2", 4, "Ikki xonali sonlarni ayirish va tarkibli ifodalar",
      "grade1/g1p2-ch04-ayirish-tarkibli-ifodalar.json", first=66)

LT = ["<", ">", "="]
GT = [">", "<", "="]

# 66-mavzu --------------------------------------------------------------
lesson(
    "Ikki xonali sonlarni ayirish",
    figures=B.figs(53, 54),
    cards=[
        card("Ayirish qoidasi", "Ikki xonali sondan ikki xonali sonni ayirishda **birliklardan birliklarni**, **o‘nliklardan o‘nliklarni** ayiramiz.\n\n$46 - 23$: $6 - 3 = 3$, $40 - 20 = 20$ → 23.",
             53, "ayirishda birliklardan birliklarni, o‘nliklardan", figs=[one(53, 2)]),
        card("O‘nlik va birlik bilan", "4 o‘nl. 5 birl. − 2 o‘nl. 3 birl. = 2 o‘nl. 2 birl. = 22.",
             54, "3.Hisoblang.", figs=[one(54, 1)]),
    ],
    examples=[
        ex("Jasurning tangalari",
           "Jasur bozorga 7 ta o‘n so‘mlik tanga olib ketdi va 2 tasini sarfladi. Unda qancha pul qoldi?",
           ["7 ta o‘nlik — 70 so‘m, 2 ta o‘nlik — 20 so‘m.", "$70 - 20 = 50$."], "50 so‘m", 53,
           "7 ta o‘n so'mlik tanga", fig=one(53, 3)),
    ],
    qs=[
        num("Jasurda 5 ta o‘n so‘mlik tanga bor edi, yana 3 tasini sovg‘a qilishdi. Necha so‘m bo‘ldi?", "80",
            ["$5 + 3 = 8$ ta o‘nlik.", "80 so‘m."], 53, "Jasurning 5 ta o‘n so'mlik", fig=one(53, 3)),
        num("$87 - 36 = ?$", "51", ["$7 - 6 = 1$.", "$80 - 30 = 50$.", "51."], 54, "Ayirmani toping.", fig=one(54, 2)),
        num("$79 - 21 = ?$", "58", ["$9 - 1 = 8$.", "$70 - 20 = 50$.", "58."], 54, "Ayirmani toping.", fig=one(54, 2)),
        num("Do‘konga 31 katta kishi, 24 bola va 2 ta kuchuk kirdi. Necha odam kirdi?", "55",
            ["Kuchuklar odam emas.", "$31 + 24 = 55$."], 54, "Do'konga xarid qilish uchun kattalardan 31 nafar kishi,"),
        ch("Pishloq 22 so‘m, tuxum 14 so‘m. Ikkalasiga 40 so‘m yetadimi?", ["Ha, 36 so‘m kerak", "Yo‘q, 46 so‘m kerak", "Yo‘q, 42 so‘m kerak"],
           ["$22 + 14 = 36$.", "$36 < 40$ — yetadi."], 53, "Pishloq va bir quti tuxum sotib olish ichun", fig=one(53, 4)),
        ch("$27 - 12 \\;?\\; 19$", LT, ["$27 - 12 = 15$.", "$15 < 19$."], 54, "5.Taqqoslang.", fig=one(54, 3)),
    ])

# 67-mavzu --------------------------------------------------------------
lesson(
    "Ikki xonali sonlarni ayirish: xona birliklari",
    figures=B.figs(55, 56),
    cards=[
        card("Xona birliklari bo‘yicha", "Ikkita son bir-biridan **xona birliklari** bo‘yicha ayiriladi: o‘nliklar — o‘nliklardan, birliklar — birliklardan.",
             55, "Ikkita son bir-biridan xona birliklari bo‘yicha ayiriladi.", figs=[one(55, 2)]),
        card("Doirachalar", "Katta doira — 1 o‘nlik, kichik doira — 1 birlik. 2 ta katta va 4 ta kichik doira — 24.",
             56, "Doirachalarni xona birliklari yozuvi bilan almashtiring.", figs=[one(56, 1)]),
        card("Nomerlash", "Nomerlash — sonlarni yozish usuli. Zamonaviy nomerlash: 1, 2, 3, 4, ...",
             55, "Zamonaviy nomerlash: 1, 2, 3, 4, ...", figs=[one(55, 4)]),
    ],
    examples=[
        ex("Minora devori",
           "Ustalarga 97 ta g‘isht kerak. 46 tasi keltirildi. Yana nechta g‘isht yetmayapti?",
           ["$7 - 6 = 1$.", "$90 - 40 = 50$.", "$97 - 46 = 51$."], "51 ta", 55,
           "keltirishyapti. Buning uchun ularga 97 dona bezakli"),
    ],
    qs=[
        num("Maydonda 48 ta dinozavr. 24 tasi o‘txo‘r. Yirtqichlar nechta?", "24", ["$8 - 4 = 4$.", "$40 - 20 = 20$.", "24."], 56,
            "soni 24 ta bo'lsa, yirtqichlar soni qancha bo'lgan?"),
        num("6 o‘nl. 5 birl. − 5 o‘nl. 3 birl. = ?", "12", ["$6 - 5 = 1$ o‘nlik.", "$5 - 3 = 2$ birlik.", "12."], 56,
            "6 o‘nl. 5 birl. - 5 o‘nl. 3 birl."),
        num("$95 - 45 = ?$", "50", ["$5 - 5 = 0$.", "$90 - 40 = 50$.", "50."], 56, "6.Hisoblang.", fig=one(56, 2)),
        num("3 ta katta va 5 ta kichik doira qaysi sonni bildiradi?", "35", ["3 o‘nlik va 5 birlik.", "35."], 56,
            "Doirachalarni xona birliklari yozuvi bilan almashtiring.", fig=one(56, 1)),
        ch("$48 = ? + 8$", ["40", "4", "48"], ["48 da 4 o‘nlik — 40.", "$48 = 40 + 8$."], 55, "Bo‘sh katakchalarni to'ldiring.", fig=one(55, 5)),
        ch("$66 - 13 \\;?\\; 16 + 23$", GT, ["$66 - 13 = 53$.", "$16 + 23 = 39$.", "$53 > 39$."], 56, "7.Taqqoslang.", fig=one(56, 3)),
    ])

# 68-mavzu --------------------------------------------------------------
lesson(
    "Ikki xonali sonlarni ayirish: mashq",
    figures=B.figs(57, 58),
    cards=[
        card("Ayirish komponentlari", "$35 - 21 = 14$: 35 — **kamayuvchi**, 21 — **ayriluvchi**, 14 — **ayirma**.",
             57, "kamayuvchi ayriluvchi ayirma", figs=[one(57, 2)]),
        card("To‘rtta misol", "$24 + 43 = 67$ bo‘lsa: $43 + 24 = 67$, $67 - 24 = 43$, $67 - 43 = 24$.",
             58, "Birinchi qatordagi namuna bo‘yicha misollar tuzing.", figs=[one(58, 1)]),
    ],
    examples=[
        ex("Eman yong‘og‘i",
           "1-maktab 43 qop, 2-maktab 12 qop kam eman yong‘og‘i terdi. 2-maktab necha qop terdi?",
           ["«12 qop kam» — ayiramiz.", "$43 - 12 = 31$."], "31 qop", 57, "ulardan 12 qop kam eman yong‘og‘i terishdi."),
    ],
    qs=[
        num("$56 + 12 = ?$", "68", ["$6 + 2 = 8$, $50 + 10 = 60$.", "68."], 58,
            "Birinchi qatordagi namuna bo‘yicha misollar tuzing.", fig=one(58, 1)),
        num("$76 - 42 = ?$", "34", ["$34 + 42 = 76$ bo‘lgani uchun.", "$76 - 42 = 34$."], 58,
            "Birinchi qatordagi namuna bo‘yicha misollar tuzing.", fig=one(58, 1)),
        num("Akvariumda nechta to‘q sariq baliq bor?", "5", ["Sanaymiz: 1, 2, 3, 4, 5."], 57,
            "Rasmga qarab ifoda tuzing va uning qiymatini toping.", fig=one(57, 3)),
        num("Zanjir: 2, 13, 24, ... Har bir son oldingisidan 11 ta ko‘p. Keyingi son?", "35",
            ["$24 + 11 = 35$."], 58, "oldingisidan 11 ta ko‘p;", fig=one(58, 4)),
        num("Zanjir: 48, 36, ... Har bir son oldingisidan 12 ta kam. Keyingi son?", "24",
            ["$36 - 12 = 24$."], 58, "oldingisidan 12 ta kam.", fig=one(58, 4)),
        ch("Qo‘ng‘iroqchadagi 76 xona birliklari yig‘indisi shaklida:", ["$70 + 6$", "$7 + 6$", "$60 + 7$"],
           ["76 — 7 o‘nlik va 6 birlik.", "$76 = 70 + 6$."], 58, "Qo‘ng‘iroqchalarning", fig=one(58, 3)),
    ])

# 69-mavzu --------------------------------------------------------------
lesson(
    "Qo‘shish bilan ayirish orasidagi bog‘lanish",
    figures=B.figs(59, 60),
    cards=[
        card("Teskari amallar", "Qo‘shish va ayirish bir-biriga **teskari amallar**.\n\n$30 + 4 = 34$ bo‘lsa, $34 - 4 = 30$ va $34 - 30 = 4$.",
             59, "Qo'shish va ayirish bir-biriga teskari amallar", figs=[one(59, 2)]),
        card("Tekshirish", "Ayirishni qo‘shish bilan tekshiramiz: $56 - 34 = 22$, chunki $22 + 34 = 56$.",
             59, "Javobingizni tekshiring.", figs=[one(59, 4)]),
    ],
    examples=[
        ex("Undosh harflar",
           "O‘zbek alifbosida 29 ta harf, ulardan 6 tasi unli. Nechta undosh harf bor?",
           ["Undoshlar = hammasi − unlilar.", "$29 - 6 = 23$."], "23 ta", 59,
           "alifbosida 29 ta harf bor, ulardan 6 tasi unli harflar."),
    ],
    qs=[
        num("$98 - 43 = ?$", "55", ["$8 - 3 = 5$, $90 - 40 = 50$.", "55. Tekshirish: $55 + 43 = 98$."], 59,
            "Javobingizni tekshiring.", fig=one(59, 4)),
        num("$34 + 62 = ?$", "96", ["$4 + 2 = 6$, $30 + 60 = 90$.", "96."], 59, "Javobingizni tekshiring.", fig=one(59, 4)),
        num("$34 - 30 = ?$", "4", ["$30 + 4 = 34$ bo‘lgani uchun.", "4."], 59, "Rasmga qarang va misollarni yeching", fig=one(59, 3)),
        num("Bo‘g‘irsoq 10 m, 20 m, 30 m va 40 m yumaladi. Hammasi necha metr?", "100",
            ["$10 + 20 = 30$, $30 + 30 = 60$.", "$60 + 40 = 100$."], 60, "tulkigacha 40 metr"),
        ch("Shakl: uchburchak ham, oltiburchak ham emas, uchlari 5 tadan kam, nomeri tomonlari soniga teng emas. Qaysi?",
           ["2", "4", "5"], ["1 — uchburchak, 3 — oltiburchak, 5 — beshburchak.", "4-shaklning 4 ta tomoni bor — nomeriga teng.", "Javob: 2."], 60,
           "nomeri uning tomonlari soniga teng emas.", fig=one(60, 1)),
        ch("Sonlarni o‘sish tartibida joylashtirsak qanday maqol chiqadi?",
           ["Tilga e’tibor — elga e’tibor", "Elga tilak — tilga e’tibor", "Til — elning ko‘zgusi"],
           ["14 T, 15 I, 17 L, 20 G, 25 A → TILGA.", "26 E’, 29 T, 31 I, 35 B, 36 O, 38 R → E’TIBOR.", "42 E, 45 L, 48 G, 50 A → ELGA."], 60,
           "haqidagi maqolni toping.", fig=one(60, 3)),
    ])

# 70-mavzu --------------------------------------------------------------
lesson(
    "Ko‘p komponentli qo‘shish",
    figures=B.figs(61, 62),
    cards=[
        card("Ko‘p komponentli qo‘shish", "Uch va undan ko‘p qo‘shiluvchilar yig‘indisini topish.\n\n$22 + 5 + 12$: $22 + 5 = 27$, $27 + 12 = 39$.",
             61, "bu uch va undan ko‘p", figs=[one(61, 2)]),
        card("Jadval", "$a + b + c = 99$, $a = 24$, $b = 21$ bo‘lsa: $24 + 21 = 45$, $c = 99 - 45 = 54$.",
             62, "Jadvalni toldiring", figs=[one(62, 1)]),
    ],
    examples=[
        ex("Suv havzalari",
           "O‘quvchilar 24 ta ko‘l, 13 ta dengiz va 22 ta daryo bilan tanishdilar. Jami nechta?",
           ["$24 + 13 = 37$.", "$37 + 22 = 59$."], "59 ta", 61, "Geografiya darsida o'quvchilar 24 ta ko‘l, 13 ta dengiz va"),
    ],
    qs=[
        num("$11 + 13 + 15 = ?$", "39", ["$11 + 13 = 24$.", "$24 + 15 = 39$."], 61, "11, 13 va 15 sonlari yig'indisi"),
        num("$22 + 5 + 12 = ?$", "39", ["$22 + 5 = 27$.", "$27 + 12 = 39$."], 61, "22, 5 va 12 sonlari yig'indisi."),
        num("Yevropada 43 ta, Osiyoda 42 ta davlat. Hammasi nechta?", "85", ["$3 + 2 = 5$, $40 + 40 = 80$.", "85."], 62,
            "Osiyoda — 42 ta davlat", fig=one(62, 2)),
        num("$a = 45$, $c = 31$, $a + b + c = 87$. $b = ?$", "11", ["$45 + 31 = 76$.", "$87 - 76 = 11$."], 62,
            "Jadvalni toldiring", fig=one(62, 1)),
        ch("$10 + 4 + 2 \\;?\\; 14 + 2 + 4$", LT, ["$10 + 4 + 2 = 16$.", "$14 + 2 + 4 = 20$.", "$16 < 20$."], 61,
           "Hisoblang va taqqoslang.", fig=one(61, 3)),
        ch("$7 + 8 + 5 \\;?\\; 13 + 7 + 10$", LT, ["$7 + 8 + 5 = 20$.", "$13 + 7 + 10 = 30$.", "$20 < 30$."], 61,
           "Hisoblang va taqqoslang.", fig=one(61, 3)),
    ])

# 71-mavzu --------------------------------------------------------------
lesson(
    "Qo‘shishning guruhlash xossasi",
    figures=B.figs(63, 64),
    cards=[
        card("Guruhlash xossasi", "Qo‘shiluvchilarni istalgancha guruhlash mumkin — yig‘indi o‘zgarmaydi:\n\n$(a + b) + c = a + (b + c)$.",
             63, "Qo‘shishning guruhlash xossasi", figs=[one(63, 2)]),
        card("Qulay guruhlash", "$3 + (7 + 5)$: avval $3 + 7 = 10$, keyin $10 + 5 = 15$ — qulayroq.",
             63, "almashtirish xossalarini qo'llang.", figs=[one(63, 4)]),
    ],
    examples=[
        ex("Mevali nonushta",
           "Kecha: 1-likopchada 1 olma, 2 banan; 2-sida 3 shaftoli. Bugun: 1-sida 1 olma, 3 shaftoli; 2-sida 2 banan. Mevalar soni o‘zgardimi?",
           ["Kecha: $(1 + 2) + 3 = 6$.", "Bugun: $(1 + 3) + 2 = 6$.", "Faqat guruhlash o‘zgardi."], "O‘zgarmadi, 6 ta", 63,
           "Bu bilan bizning mevali nonushtamiz shakli o'zgardimi?", fig=one(63, 3)),
    ],
    qs=[
        num("$(8 + 4) + 2 = ?$", "14", ["$8 + (4 + 2)$ ham bo‘ladi.", "$12 + 2 = 14$."], 63, "almashtirish xossalarini qo'llang.", fig=one(63, 4)),
        num("$(16 + 3) + 4 = ?$", "23", ["$16 + (3 + 4) = 16 + 7$.", "23."], 63, "almashtirish xossalarini qo'llang.", fig=one(63, 4)),
        num("Qator: 1, 4, 7, 10, ... Keyingi son?", "13", ["Har safar 3 qo‘shiladi.", "$10 + 3 = 13$."], 63,
            "Qonuniyatni toping va qatorni uchinchi o'nlikkacha davom", fig=one(63, 5)),
        num("$24 + 12 + 11 = ?$", "47", ["$24 + 12 = 36$.", "$36 + 11 = 47$."], 64,
            "Qavslarni har xil usullarda qo‘ying va natijalarni hisoblang", fig=one(64, 2)),
        ch("«39 soni 3 ta birlik va 9 ta o‘nlikdan iborat» — chinmi?", ["Yolg‘on", "Chin", "Bilib bo‘lmaydi"],
           ["39 da 3 o‘nlik va 9 birlik bor.", "Demak, mulohaza yolg‘on."], 64, "39 soni 3 ta birlik va 9 ta o‘nlikdan iborat.", fig=one(64, 1)),
        ch("Kumush aluminiydan og‘ir, oltindan yengil. Eng og‘iri qaysi?", ["oltin", "kumush", "aluminiy"],
           ["Aluminiy < kumush < oltin.", "Eng og‘iri — oltin."], 64, "Kumush aluminiydan og‘ir, ammo oltindan yengil."),
    ])

# 72-mavzu --------------------------------------------------------------
lesson(
    "Tarkibli ifodalar",
    figures=B.figs(65, 66),
    cards=[
        card("Tarkibli ifoda", "Bir nechta amalli ifoda — **tarkibli ifoda**. Masalan: $4 + 12 + 21$.",
             65, "xarita va 21 ta sayyoralar haqida", figs=[one(65, 1)]),
        card("«Ko‘p» va «kam»", "7 ta samolyot, raketa 5 ta ko‘p: $7 + 5 = 12$.\n16 ta raketa, 7 ta kam: $16 - 7 = 9$.",
             66, "Hosil bolgan ifodalarni yozing.", figs=[one(66, 1)]),
    ],
    examples=[
        ex("Planetariy",
           "Planetariyga 4 ta teleskop, 12 ta xarita va 21 ta disk keltirildi. Hammasi nechta?",
           ["$4 + 12 = 16$.", "$16 + 21 = 37$."], "37 ta", 65, "Ular ichida 4 ta teleskop, 12 ta", fig=one(65, 2)),
    ],
    qs=[
        num("28 ta yulduzcha va 11 ta ko‘p. Nechta bo‘ldi?", "39", ["$28 + 11 = 39$."], 66, "Hosil bolgan ifodalarni yozing.", fig=one(66, 1)),
        num("14 ta yo‘ldosh va 2 ta kam. Nechta?", "12", ["$14 - 2 = 12$."], 66, "Hosil bolgan ifodalarni yozing.", fig=one(66, 1)),
        num("Jadvalda: $12 + ? + 16 = 98$. Bo‘sh katakda qaysi son?", "70", ["$12 + 16 = 28$.", "$98 - 28 = 70$."], 65,
            "Jadvalni to'ldiring.", fig=one(65, 4)),
        ch("Fazoga parvoz paytida kimning yoshi eng kichik edi?", ["Yu. A. Gagarin", "Alan Shepard", "Yan Livey"],
           ["Gagarin — 27 yosh.", "Shepard va Livey — 38 yosh."], 66,
           "Fazoga parvoz qilgan paytda kimning yoshi kichik bo'lgan?", fig=one(66, 2)),
        ch("Kim birinchi bo‘lib parvoz qilgan?", ["Yu. A. Gagarin", "Alan Shepard", "Yan Livey"],
           ["Gagarin — 1961-yil 12-aprel.", "Shepard — 1961-yil 5-may, Livey — 2003-yil."], 66,
           "Kim birinchi bo'lib parvoz qilgan?", fig=one(66, 2)),
        ch("Fazoda kim ko‘p vaqt bo‘lgan?", ["Yan Livey", "Yu. A. Gagarin", "Alan Shepard"],
           ["Livey — 21 soat.", "Gagarin — 1 soat 48 minut, Shepard — 15 minut."], 66,
           "Jadvaldan foydalanib savollarga javob bering.", fig=one(66, 2)),
    ])

# 73-mavzu --------------------------------------------------------------
lesson(
    "Qavsli tarkibli ifodalar",
    figures=B.figs(67, 68),
    cards=[
        card("Qavs bo‘lsa", "Ifodada qavs bo‘lsa, avval **qavs ichidagi** amal bajariladi, keyin qolganlari chapdan o‘ngga.\n\n$8 - (5 + 1)$: $5 + 1 = 6$, $8 - 6 = 2$.",
             67, "Agar ifodada qavslar bo‘lsa, avval qavslar", figs=[one(67, 3)]),
        card("Qavs bo‘lmasa", "Qavs bo‘lmasa, amallar **chapdan o‘ngga**: $8 - 5 + 1$: $8 - 5 = 3$, $3 + 1 = 4$.",
             67, "ichidagi amal bajariladi, keyin qolgan amallar", figs=[one(67, 3)]),
    ],
    examples=[
        ex("Yirtqich hayvonlar",
           "Bog‘da 2 ta yo‘lbars, 5 ta arslon va 8 ta qoplon bor. Hammasi nechta?",
           ["$2 + 5 = 7$.", "$7 + 8 = 15$."], "15 ta", 67, "2 ta yo‘lbars, 5 ta arslon va 8 ta qoplon yashaydi."),
    ],
    qs=[
        num("Sherzod 12 ta, Aziza 11 ta, Ulug‘bek 6 ta chigirtka sanadi. Hammasi nechta?", "29",
            ["$12 + 11 = 23$.", "$23 + 6 = 29$."], 67, "bor. Sherzod 12 ta qo‘ng‘ir, Aziza 11 ta", fig=one(67, 2)),
        num("$25 + (13 + 11) = ?$", "49", ["Qavs ichi: $13 + 11 = 24$.", "$25 + 24 = 49$."], 67, "Qoidadan foydalanib hisoblang.", fig=one(67, 4)),
        num("$37 - (12 + 12) = ?$", "13", ["Qavs ichi: $12 + 12 = 24$.", "$37 - 24 = 13$."], 67, "Qoidadan foydalanib hisoblang.", fig=one(67, 4)),
        num("Odam minutiga 20 marta, kaptar 30 marta nafas oladi. Kaptar nechta ko‘p?", "10",
            ["$30 - 20 = 10$."], 68, "Odam bir minutda taxminan 20 marta, kaptar 30 marta"),
        ch("Zanjir: 80 −20→ 60 +10→ 70 −70→ 0 +50→ 60 −10→ 40. Qaysi sonni almashtirish kerak?", ["60 ni 50 ga", "70 ni 80 ga", "40 ni 50 ga"],
           ["$0 + 50 = 50$, lekin 60 yozilgan.", "$50 - 10 = 40$ — to‘g‘ri."], 68,
           "Yozuv to‘g‘ri chiqishi uchun qaysi sonni almashtirish kerak?", fig=one(68, 1)),
        ch("It bilan sigir kulrang emas. Kulrangdan chapdagi hayvon malla. Qaysi hayvon kulrang?", ["mushuk", "it", "sigir"],
           ["It ham, sigir ham kulrang emas — demak, mushuk kulrang.", "Mushukdan chapdagi it — malla, sigir — qo‘ng‘ir."], 68,
           "kulrang emas. Kulrangdan", fig=one(68, 2)),
    ])

finish()
