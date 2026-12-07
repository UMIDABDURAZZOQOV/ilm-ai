"""Matematika 3-sinf, 4-qism. 128–131-mavzular, PDF 58–69."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def pictures(*regions):
    result = []
    for page, name, pixels in regions:
        box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
        result.append(pic(f"matematika-3-p4/p{page:03d}-{name}.webp", page, box, raw=True))
    return result


start("math-uz-g3-p4", 6, "To‘plamlar va diagrammalar", "grade3/g3p4-ch06-toplamlar.json", first=19)
figures = pictures(
    (58, "soglom-turmush", (461, 110, 796, 299)),
    (58, "uchta-turdagi-buyum", (82, 365, 771, 785)),
    (59, "hajmli-shakllar-toplami", (554, 404, 820, 589)),
    (59, "harfli-kub", (658, 811, 790, 944)),
    (59, "ulushlar-toplami", (159, 1019, 780, 1128)),
    (60, "ekipaj-kodi", (119, 921, 695, 1017)),
)
photo, groups, solids, cube, fractions, crew = [f["id"] for f in figures]
list_quote = "To‘plamlarni ularning elementlarini sanab o‘tish bilan yozing"
lesson("To‘plam va uning elementlari", figures=figures,
       cards=[
           card("Narsalar guruhi", "Narsalar guruhini to‘plam deb ataymiz. Guruhdagi har bir narsa to‘plamning elementi.",
                59, "To‘plamdagi har bir obyekt to‘plamning element deb", figs=[groups, photo]),
           card("To‘plamni ko‘rsatish", "To‘plamga bosh harf bilan nom bering. Uning elementlarini yozish yoki chizish mumkin.",
                59, "To‘plamni turli usullar bilan yozish mumkin:", fig=solids),
       ],
       examples=[
           ex("Mashq vaqti", "Umida avval 30 minut mashq qildi. Keyingi oy 15 minut, so‘ng yana 7 minut qo‘shdi. Uchinchi oyda mashqi qancha davom etdi?",
              [r"Ikkinchi oy $30+15=45$ minut.", r"Uchinchi oy $45+7=52$ minut."],
              "52 minut", 60, "Uchinchi oyda uning ertalabki mashqlari necha minut davom etgan?"),
       ],
       qs=[
           ch("Rasmdagi o‘rta qatorga qanday umumiy nom mos keladi?", ["Sabzavotlar", "Nonlar", "Sport anjomlari"],
              "Bulg‘or qalampiri, lavlagi va sabzi sabzavotlardir.", 58,
              "Har bir qatordagi obyektlarga umumiy nom bering.", fig=groups),
           num("Ikki xonali yaxlit sonlar to‘plamida nechta son bor?", 9,
               "10 dan 90 gacha o‘ntadan sanang. 9 ta son chiqadi.", 59, list_quote),
           ch("Kub chizmasida oldingi pastki qirraning uchlari qaysi nuqtalar?",
              ["A va B", "C va K", "B va D"], "AB qirrasi oldingi kvadratning pastida turibdi.",
              59, "ushbu kubning qirralari to‘plami", fig=cube),
           num("Eng chapdagi doiraning bo‘yalgan ulushini yozing.", "1/7",
               r"Doira 7 bo‘lakka bo‘lingan. Bitta bo‘lak bo‘yalgan. $\frac17$.",
               59, "Quyida tasvirlangan ulushlar to‘plamini yozing.", fig=fractions),
           num("Madina 22:00 da uxlaydi va ertalab 07:00 da uyg‘onadi. Necha soat uxlaydi?", 9,
               r"Yarim tungacha 2 soat, keyin 7 soat. $2+7=9$.", 60, "Madina 1 sutkada necha soat uxlaydi?"),
           num("Nechta ikki xonali sonda 1 raqami bor?", 18,
               "10 dan 19 gacha 10 ta son bor. Yana 21, 31, 41, 51, 61, 71, 81 va 91 bor. Jami 18.",
               60, "Nechta Ikki xonali son 1 raqamini o‘z ichiga oladi?"),
           ch("Kodda avval qavs ichini hisoblang. Natijalarni harflarga almashtiring. Qaysi so‘z chiqadi?",
              ["EKIPAJ", "EKIJAP", "EKIPJA"], "96 E, 4 K, 840 I, 12 P, 28 A, 40 J.",
              60, "Ushbu to‘plam qanday elementlardan iborat?", fig=crew),
       ])

figures = pictures(
    (61, "ikkita-koptok-toplami", (132, 364, 817, 540)),
    (62, "uch-sport-maydoni", (124, 197, 824, 306)),
    (63, "sport-anjomlari-sxemasi", (196, 228, 753, 391)),
)
balls, courts, equipment = [f["id"] for f in figures]
lesson("Teng to‘plamlar va elementlar soni", figures=figures,
       cards=[
           card("Teng to‘plamlar", "Ikki to‘plamning elementlari bir xil bo‘lsa, to‘plamlar teng. Elementlarning tartibi o‘zgarishi mumkin.",
                61, "bunday to‘plamlar teng deb hisoblanadi.", fig=balls),
           card("Bo‘sh to‘plam", "Elementi yo‘q to‘plam bo‘sh to‘plam deyiladi.",
                62, "Agar to‘plamda hech qanday element bo‘lmasa"),
       ],
       examples=[
           ex("Shashka o‘yinlari", "7 ishtirokchining har biri qolganlarning har biri bilan bir martadan o‘ynadi. Nechta o‘yin bo‘ldi?",
              [r"Har o‘yinchini sanasak $7\times6=42$ chiqadi.", r"Har o‘yin ikki marta sanaldi. $42\div2=21$."],
              "21 o‘yin", 63, "Hammasi bo‘lib nechta o‘yin o‘ynalgan?"),
       ],
       qs=[
           ch("Chap va o‘ngdagi koptok to‘plamlari haqida qaysi fikr to‘g‘ri?",
              ["Ikkalasida aynan bir xil koptoklar bor", "Chapda koptok turi ko‘proq", "Faqat futbol koptoklari bir xil"],
              "Har bir koptok turi ikkala to‘plamda ham bor.", 61, "Ulardagi elementlar bir xilmi?", fig=balls),
           num("Ikki xonali sonlar to‘plamida nechta element bor?", 90,
               r"10 dan 99 gacha. $99-10+1=90$.", 61, "Quyidagi to‘plamlar nechta elementni o‘z ichiga oladi"),
           ch("O‘rtadagi maydonda qaysi sport bilan shug‘ullaniladi?",
              ["Tennis", "Basketbol", "Futbol"], "Maydon o‘rtasida tennis to‘ri bor.",
              62, "Ushbu maydonlarda qanday sport turlari o‘tkazilishini eslay olasizmi?", fig=courts),
           num("Hafta kunlari to‘plamida nechta element bor?", 7, "Haftada yetti kun bor.", 62, "Hafta kunlari to‘plamida nechta element bor?"),
           num(r"$5<b<10$ shartga mos butun sonlar nechta?", 4, "6, 7, 8 va 9 mos keladi.", 62, "shart bajarilgandagi qiymatlari to‘plami."),
           num("Maktabga jami nechta sport anjomi keltirilgan?", 65,
               [r"Chapda 14 ta. O‘rtada $14\times2=28$ ta. O‘ngda $28-5=23$ ta.", r"$14+28+23=65$."],
               63, "Jami nechta anjom olib kelingan?", fig=equipment),
           ch("5, 6, 8, 10, 13 va 15 dan bir xonali sonlarni tanlang.",
              ["5, 6, 8", "5, 6, 8, 10", "6, 8, 10"], "5, 6 va 8 bittadan raqam bilan yoziladi.",
              63, "bir xonali sonlardan iborat qismto‘plam."),
       ])

figures = pictures(
    (64, "oziq-ovqat-toplamlari", (86, 397, 770, 729)),
    (64, "tegishlilik-kataklari", (104, 1048, 688, 1114)),
    (65, "olcha-bezakli-pirojniy", (683, 668, 814, 805)),
    (65, "pirojniy-qutisi", (650, 906, 824, 1047)),
    (66, "vitamin-kodi", (110, 343, 681, 542)),
)
foods, blanks, cake, cake_box, vitamin = [f["id"] for f in figures]
membership = "M ikki xonali sonlar to‘plami bo‘lsin."
lesson("To‘plamga tegishlilik", figures=figures,
       cards=[
           card("To‘plamga tegishli", "Agar narsa guruh ichida bo‘lsa, shu to‘plamga tegishli. Buni ∈ belgisi bilan yozamiz.",
                64, "To‘plamning elementlari shu to‘plamga tegishli deyiladi.", fig=foods),
           card("To‘plamga kirmagan element", "Element to‘plam ichida bo‘lmasa, ∉ belgisi qo‘yiladi.",
                64, "0 soni A to‘plamga tegishli emas.", fig=blanks),
       ],
       examples=[
           ex("Pirojniydagi olchalar", "Bitta pirojniyning pastiga 12 ta, tepasiga 5 ta olcha qo‘yildi. Hammasi nechta olcha?",
              [r"Pastki va yuqoridagi sonni qo‘shing. $12+5=17$."],
              "17 ta", 65, "Jami qancha olcha mevasi kerak bo‘lgan?", fig=cake),
       ],
       qs=[
           ch("Rasmdagi yuqori qatorga yana qaysi mahsulot mos tushadi?", ["Kartoshka", "Banan", "Pishloq"],
              "Yuqori qatorda sabzavotlar bor. Kartoshka ham sabzavot.",
              64, "Bu to‘plamlarda yana qanday elementlar bo‘lishi mumkin?", fig=foods),
           ch("Ikki xonali sonlar to‘plamiga qaysi son kiradi?", ["73", "307", "940"],
              "73 ikkita raqam bilan yoziladi. 307 va 940 uch xonali.",
              64, membership, fig=blanks),
           num("9 ga karrali ikki xonali sonlar to‘plamidagi eng kichik sonni yozing.", 18,
               r"9 bir xonali. Keyingi karrali $9\times2=18$.", 65, "9 ga karrali ikki xonali sonlar to‘plami."),
           num("Pirojniy qutisida har bir kvadratning tomoni 12 cm. Quti tagining yuzi necha kvadrat santimetr?", 2880,
               [r"Rasmda $5\times4=20$ ta kvadrat bor.", r"Bir kvadrat $12\times12=144$ cm². $20\times144=2880$."],
               65, "Bu pirojniylar joylangan quti tagining yuzi qanday?", fig=cake_box),
           num("45 litr va 30 litr kompot bor. Har litrdan 5 stakan chiqadi. 327 stakan ichilsa, necha stakan qoladi?", 48,
               [r"Jami $(45+30)\times5=375$ stakan.", r"$375-327=48$."], 66, "necha stakan kompot ortib qoladi?"),
           ch("Ifodalarni yeching. Jadvaldagi sonlarga mos harflardan qaysi so‘z chiqadi?",
              ["VITAMIN", "VITANIM", "VITMIAN"], "47 165 V, 61 600 I, 33 887 T, 62 596 A, 80 756 M, 61 600 I va 68 642 N.",
              66, "Bu yerda qanday so‘z yashiringan?", fig=vitamin),
           num("Patnisda jami 12 ta somsa bor. Kartoshkalisi go‘shtlisidan uch marta ko‘p va hammasidan ko‘p. Go‘shtlisi qovoqlisidan kam. Qovoqlisi nechta?", 4,
               ["Go‘shtli 2 ta bo‘lsa, kartoshkali 6 ta bo‘ladi. 4 ta qovoqli qoladi.",
                "Go‘shtli 1 ta bo‘lsa, qovoqli ko‘payib ketadi. Go‘shtli 3 ta bo‘lsa, qovoqli qolmaydi."],
               66, "Patnisda nechta qovoqli somsa bor?"),
       ])

figures = pictures(
    (67, "shaxmat-taxtasi-va-donalari", (506, 318, 802, 532)),
    (67, "sonlar-diagrammasi", (184, 706, 723, 896)),
    (67, "ikkita-stol-oyini-toplami", (96, 997, 829, 1133)),
    (68, "sonlar-va-harflar-diagrammalari", (102, 189, 770, 378)),
    (68, "eyler-va-venn-kodi", (65, 659, 787, 1131)),
    (69, "kubik-toplamlari-jadvali", (128, 952, 824, 1123)),
)
chess, sample, games, diagrams, scientists, blocks = [f["id"] for f in figures]
lesson("Eyler-Venn diagrammasi", figures=figures,
       cards=[
           card("Chegara ichidagi elementlar", "To‘plamni yopiq shakl bilan tasvirlang. To‘plamning elementlarini shakl ichiga joylashtiring.",
                67, "ichida elementlari belgilangan shakllar ko‘rinishida tasvirlanadi.", fig=sample),
           card("Chegara tashqarisidagi elementlar", "Shakl tashqarisida turgan narsa shu to‘plamga kirmaydi.",
                67, "bu to‘plamlar chegarasidan tashqarida joylashgan?", fig=games),
       ],
       examples=[
           ex("Sinflarga shaxmat tarqatish", "45 ta to‘plamdan 15 tasi to‘garakda qoldi. Qolgani 10 ta sinfga teng tarqatildi. Har sinf nechta oldi?",
              [r"$45-15=30$ ta qoldi.", r"$30\div10=3$ ta."],
              "3 ta", 69, "Har bir sinf nechtadan shaxmat to‘plami olgan?"),
       ],
       qs=[
           num("Taxta ustida o‘yinda qolgan nechta dona bor?", 7, "Faqat taxtaning kataklaridagi donalarni sanang. Jami 7 ta.",
               67, "0‘yinda qanday shaxmat donalari ishtirok etmoqda?", fig=chess),
           ch("Chapdagi to‘plam nega ikki yassi donani o‘z ichiga olmaydi?",
              ["Ular shashka donalari", "Ular shaxmat piyodalari", "Ular kubiklar"],
              "Chap chegaraning ichida shaxmat donalari bor. Yassi donalar shashka uchun.",
              67, "bu to‘plamlar chegarasidan tashqarida joylashgan?", fig=games),
           num("Chap diagrammada A to‘plamiga nechta son kiradi?", 9,
               "Ichkarida 8, 16, 24, 32, 40, 48, 56, 64 va 72 bor.", 68,
               "To‘plamlarni ularning elementlarini sanab o‘tish bilan yozing.", fig=diagrams),
           ch("Har ikki qatorning sonlariga mos harflarni o‘qing. Chap va o‘ng portretlardagi familiyalar qaysilar?",
              ["EYLER va VENN", "VENN va EYLER", "EYREL va VENN"],
              ["4 212 E, 24 048 Y, 78 100 L, 4 212 E, 48 288 R.", "85 437 V, 4 212 E, 4 535 N, 4 535 N."],
              68, "Quyida surati berilgan shaxslarning familiyalarini toping", fig=scientists),
           num("Kvadrat perimetri 12 cm. Uning tomoni bilan teng tomonli yigirmaburchakning bir tomoni bir xil. Yigirmaburchak perimetri necha santimetr?", 60,
               r"Tomon $12\div4=3$ cm. $20\times3=60$ cm.", 69, "Yigirmaburchakning perimetrini toping."),
           num("Domino, lotto, shashka va shaxmatdan ikkitasini necha xil usulda tanlash mumkin?", 6,
               r"Birinchisini 4 xil, ikkinchisini 3 xil tanlaymiz. Har juftlik ikki marta sanalgan. $4\times3\div2=6$.",
               69, "Madina ikkita o‘yinni necha usulda tanlashi mumkin?"),
           num("Ikki to‘plamda jami nechta kubik bor?", 168,
               [r"Har to‘plamda 6 ta quti. $12\times6=72$ va $16\times6=96$.", r"$72+96=168$."],
               69, "Jadval bo‘yicha masala tuzing va uni yeching.", fig=blocks),
       ])
raise SystemExit(finish())
