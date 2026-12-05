"""Matematika 2-sinf, 2-qism: kitobdagi 58-63-mavzular, 18-23-darslar. PDF 39-50."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(2, 2)
one = B.one

start("math-uz-g2-p2", 3, "Uzunlik o‘lchovlari va siniq chiziq",
      "grade2/g2p2-ch03-uzunlik.json", first=18)

# 58-mavzu -------------------------------------------------------------
lesson(
    "Metr, detsimetr, santimetr: arxitektura",
    figures=B.figs(39, 40),
    cards=[
        card("Metr",
             "Katta narsalarni o‘lchashda metrdan foydalanamiz. Belgilanishi: $1$ m.\n\n"
             "$1$ m $= 10$ dm $= 100$ cm.",
             39, "standart uzunlik birligi", figs=[one(39, 2)]),
        card("Minoralar",
             "Binolar va minoralarning balandligi metrlarda o‘lchanadi. Xivadagi Kaltaminor 29 m baland, "
             "Italiyadagi Piza minorasi esa qiyshayib turibdi.",
             39, "Xivadagi Kaltaminor minorasining balandligi", figs=[one(39, 3), one(40, 2)]),
    ],
    examples=[
        ex("Metrni detsimetr va santimetrga aylantiramiz",
           "$3$ m necha detsimetr va necha santimetr?",
           ["$1$ m $= 10$ dm, demak $3$ m $= 30$ dm.", "$1$ m $= 100$ cm, demak $3$ m $= 300$ cm."],
           "30 dm = 300 cm", 39, "Detsimetrlarda, santimetrlarda, metrlarda ifodalang."),
    ],
    qs=[
        num("Rasmdagi uchburchaklarda o‘rtadagi son burchaklardagi uchta sonning yig‘indisiga teng. So‘roq o‘rnida qaysi son turadi?", "22",
            ["$7 + 9 + 3 = 19$, $4 + 7 + 7 = 18$ — qoida to‘g‘ri.", "$7 + 6 + 9 = 22$."],
            39, "58. Metr, detsimetr, santimetr Yondosh mavzu: arxitektura", fig=one(39, 1)),
        num("$8$ m $= ?$ dm", "80",
            ["$1$ m $= 10$ dm.", "$8 \\cdot 10 = 80$ dm."], 39, "Detsimetrlarda, santimetrlarda, metrlarda ifodalang."),
        num("$700$ cm $= ?$ m", "7",
            ["$100$ cm $= 1$ m.", "$700$ cm $= 7$ m."], 39, "Detsimetrlarda, santimetrlarda, metrlarda ifodalang."),
        ch("Taqqoslang: $70$ cm … $70$ dm", ["<", ">", "="],
           ["$70$ dm $= 700$ cm.", "$70 < 700$."], 39, "Taqqoslang. 70 cm"),
        num("Kaltaminorning balandligi 29 m, rejaga ko‘ra esa 70 m bo‘lishi kerak edi. Minoraning necha metri qurilmagan?", "41",
            ["$70 - 29 = 41$ m."], 39, "Xivadagi Kaltaminor minorasining balandligi 29 m"),
        num("To‘g‘ri to‘rtburchak shaklidagi favvoraning uzunligi 88 m, kengligi undan 34 m qisqa. Atrofiga necha metr nurli tasma kerak?", "284",
            ["Kengligi: $88 - 34 = 54$ m.", "Perimetr: $88 + 54 + 88 + 54 = 284$ m."],
            40, "Ulardan birining uzunligi 88 m"),
        num("Toshkent teleminorasining balandligini toping: $900 - (x + 518) = 7$", "375",
            ["$x + 518 = 900 - 7 = 893$.", "$x = 893 - 518 = 375$ m."],
            40, "Tenglamalarni yeching va ushbu minoralarning balandligini", fig=one(40, 1)),
        num("Piza minorasining tepasi 4 m 80 cm ga og‘gan. Bu necha detsimetr?", "48",
            ["$4$ m $= 40$ dm, $80$ cm $= 8$ dm.", "$40 + 8 = 48$ dm."], 40, "Piza minorasining tepasi", fig=one(40, 2)),
        ch("Rasmdagi ifodalar qiymatini o‘sish tartibida qo‘ying. Arxitektorni qadimda qanday atashgan?",
           ["ME’MOR", "MOMER", "REMOM"],
           ["M: $975 - 867 = 108$, E: $854 - 658 = 196$, ’: $876 - 549 = 327$.",
            "M: $415 + 115 = 530$, O: $356 + 328 = 684$, R: $612 + 158 = 770$.",
            "$108, 196, 327, 530, 684, 770$ → ME’MOR."],
           40, "arxitektorni qadimda qanday atashganini", fig=one(40, 3)),
        ch("Taqqoslang: $30$ dm … $300$ cm", ["=", ">", "<"],
           ["$30$ dm $= 3$ m.", "$300$ cm $= 3$ m.", "Teng."], 39, "Taqqoslang. 70 cm"),
    ])

# 59-mavzu -------------------------------------------------------------
lesson(
    "Metr, detsimetr, santimetr: tibbiyot",
    figures=B.figs(41, 42),
    cards=[
        card("Bo‘yni o‘lchaymiz",
             "Uch xonali son kabi: $178 = 1$ yuzl. $7$ o‘nl. $8$ birl., xuddi shunday $178$ cm $= 1$ m $7$ dm $8$ cm.\n\n"
             "$208$ cm $= 2$ m $8$ cm, $450$ cm $= 4$ m $5$ dm.",
             41, "178 cm = 1 m 7 dm 8 cm", figs=[one(41, 2)]),
        card("Karusel o‘lchagichi",
             "Saylgohdagi karusel yonida bo‘y o‘lchagich bor: unda 95 cm va 140 cm belgilari ko‘rsatilgan.",
             42, "Saylgohdagi karuselda", figs=[one(42, 1)]),
    ],
    examples=[
        ex("Santimetrga aylantiramiz",
           "Akmalning bo‘yi 1 m 25 cm. Bu necha santimetr?",
           ["$1$ m $= 100$ cm.", "$100 + 25 = 125$ cm."],
           "125 cm", 41, "Akmalning bo‘yi 1 m 25 cm."),
    ],
    qs=[
        ch("Rasmdagi har bir qatorda uchinchi kvadrat birinchi ikki kvadratning bo‘yalgan kataklarini birlashtiradi. "
           "So‘roq o‘rniga qaysi kvadrat mos keladi?", ["B", "A", "E", "G"],
           ["Uchinchi qator: birinchi kvadratda yuqori o‘ng, markaz va o‘rta o‘ng kataklar.",
            "Ikkinchisida yuqori chap va pastki o‘ng kataklar.",
            "Birlashsa: yuqori chap, yuqori o‘ng, markaz, o‘rta o‘ng, pastki o‘ng — bu B."],
           41, "59. Metr, detsimetr, santimetr Yondosh mavzu: tibbiyot", fig=one(41, 1)),
        ch("Madinaning bo‘yi 123 cm. Bu qanday yoziladi?", ["1 m 2 dm 3 cm", "12 m 3 cm", "1 m 23 dm"],
           ["$123 = 1$ yuzl. $2$ o‘nl. $3$ birl.", "$123$ cm $= 1$ m $2$ dm $3$ cm."], 41, "Madinaning bo‘yi 123 cm."),
        ch("Taqqoslang: 5 m 6 dm 3 cm … 5 m 4 dm 2 cm", [">", "<", "="],
           ["$563$ cm va $542$ cm.", "$563 > 542$."], 41, "Santimetrlarda ifodalang va taqqoslang."),
        num("Santimetrlarda hisoblang: 4 m 5 dm 1 cm + 2 m 3 dm 8 cm", "689",
            ["$451 + 238 = 689$ cm."], 41, "Santimetrlarda ifodalang va hisoblang."),
        num("Santimetrlarda hisoblang: 8 m 3 dm − 3 m 5 cm", "525",
            ["$8$ m $3$ dm $= 830$ cm, $3$ m $5$ cm $= 305$ cm.", "$830 - 305 = 525$ cm."],
            41, "Santimetrlarda ifodalang va hisoblang."),
        num("Eng baland odamning bo‘yi 2 m 7 dm 2 cm, eng past odamniki 55 cm. Birinchisi necha santimetr baland?", "217",
            ["$2$ m $7$ dm $2$ cm $= 272$ cm.", "$272 - 55 = 217$ cm."], 41, "Uning bo‘yi 2 m 7 dm 2 cm."),
        num("Karuselga bo‘yi 95 cm dan baland, lekin 1 m 40 cm dan past bolalar chiqadi. Murod 1 m 3 dm 1 cm, Abror 94 cm, "
            "Alisher 1 m 4 dm 5 cm, Malika 1 m 8 cm, Dono 1 m 28 cm, Madina 127 cm. Nechta bolaga ruxsat beriladi?", "4",
            ["Santimetrda: Murod $131$, Abror $94$, Alisher $145$, Malika $108$, Dono $128$, Madina $127$.",
             "Abror past, Alisher baland.", "Murod, Malika, Dono, Madina — $4$ ta."],
            42, "Ushbu karuselga bolalardan qaysi biriga ruxsat beriladi?"),
        ch("Ona 65 kg, ota onadan 17 kg og‘ir, Akmal onadan 38 kg, Madina otadan 58 kg yengil. Lift 300 kg ko‘taradi. Ular birga kira oladimi?",
           ["Ha, ular birga 198 kg", "Yo‘q, ular 300 kg dan og‘ir", "Ha, ular aynan 300 kg"],
           ["Ota: $65 + 17 = 82$, Akmal: $65 - 38 = 27$, Madina: $82 - 58 = 24$.", "$65 + 82 + 27 + 24 = 198$ kg.",
            "$198 < 300$ — kira oladi."],
           42, "Liftning ko‘tara oladigan massasi 300 kg"),
        num("Diagrammaga qarang: o‘g‘il otasidan necha santimetr past?", "65",
            ["Ota $185$ cm, o‘g‘il $120$ cm.", "$185 - 120 = 65$ cm."], 42, "Jadval bo‘yicha kim eng balandligini aniqlang.",
            fig=one(42, 2)),
        num("Diagrammaga qarang: ona qizidan necha santimetr baland?", "67",
            ["Ona $162$ cm, qiz $95$ cm.", "$162 - 95 = 67$ cm."], 42, "Jadval bo‘yicha kim eng balandligini aniqlang.",
            fig=one(42, 2)),
    ])

# 60-mavzu -------------------------------------------------------------
lesson(
    "Metr, detsimetr, santimetr: paleontologiya",
    figures=B.figs(43, 44),
    cards=[
        card("Bitta uzunlik — uch xil yozuv",
             "$5$ m $4$ dm $2$ cm $= 54$ dm $2$ cm $= 5$ m $42$ cm $= 542$ cm.",
             43, "5 m 4 dm 2 cm = 54 dm 2 cm = 5 m 42 cm = 542 cm", figs=[one(43, 3)]),
        card("Uzunliklarni qo‘shish va ayirish",
             "Ustun qilib yozamiz: metr ostiga metr, detsimetr ostiga detsimetr, santimetr ostiga santimetr. "
             "$10$ cm $= 1$ dm, $10$ dm $= 1$ m — ortiqchasi keyingi xonaga o‘tadi.",
             43, "Uzunlik birliklarini qo‘shishni o‘rganing.", figs=[one(43, 4), one(44, 1)]),
        card("Dinozavrlar",
             "Velotsiraptor: balandligi 7 dm, uzunligi 1 m 8 dm. Tritseratops: 3 m va 7 m 6 dm. "
             "Tirannozavr: 4 m 3 dm va 12 m 8 dm.",
             43, "Eng mashhur dinozavrlarning o‘lchamlari haqida ayting.", figs=[one(43, 2)]),
    ],
    examples=[
        ex("Namunadagidek yozamiz",
           "$6$ m $2$ dm $1$ cm ni boshqa ko‘rinishlarda yozing.",
           ["$6$ m $= 60$ dm, demak $62$ dm $1$ cm.", "$2$ dm $1$ cm $= 21$ cm: $6$ m $21$ cm.", "Hammasi santimetrda: $621$ cm."],
           "62 dm 1 cm = 6 m 21 cm = 621 cm", 43, "namunadagidek yozing"),
    ],
    qs=[
        num("Tirannozavrning uzunligi 12 m 8 dm. Bu necha detsimetr?", "128",
            ["$12$ m $= 120$ dm.", "$120 + 8 = 128$ dm."], 43, "Eng mashhur dinozavrlarning o‘lchamlari haqida ayting.", fig=one(43, 2)),
        num("7 m 5 dm 3 cm necha santimetr?", "753",
            ["$7$ m $= 700$ cm, $5$ dm $= 50$ cm.", "$700 + 50 + 3 = 753$ cm."], 43, "namunadagidek yozing"),
        num("8 m 0 dm 7 cm necha santimetr?", "807",
            ["$800 + 0 + 7 = 807$ cm."], 43, "namunadagidek yozing"),
        ch("Hisoblang: 5 m 4 dm 8 cm + 3 m 7 dm 2 cm", ["9 m 2 dm 0 cm", "8 m 11 dm 10 cm", "9 m 1 dm 0 cm"],
           ["$8 + 2 = 10$ cm $= 1$ dm, $0$ cm qoladi.", "$4 + 7 + 1 = 12$ dm $= 1$ m $2$ dm.", "$5 + 3 + 1 = 9$ m."],
           43, "Qo‘shishni namuna bo‘yicha bajaring."),
        ch("Hisoblang: 6 m 4 dm 8 cm − 2 m 5 dm 1 cm", ["3 m 9 dm 7 cm", "4 m 1 dm 7 cm", "3 m 8 dm 7 cm"],
           ["$8 - 1 = 7$ cm.", "$4 - 5$ bo‘lmaydi: 1 m olamiz, $14 - 5 = 9$ dm.", "$5 - 2 = 3$ m."],
           44, "Ayirishni namuna bo‘yicha bajaring."),
        num("Allozavrning uzunligi 8 m 5 dm, braxiozavrniki 23 m. Braxiozavr necha detsimetr uzun?", "145",
            ["$23$ m $= 230$ dm, $8$ m $5$ dm $= 85$ dm.", "$230 - 85 = 145$ dm, ya’ni $14$ m $5$ dm."],
            44, "Allozavr tanasining uzunligi 8 m 5 dm", fig=one(44, 2)),
        num("Tenglamani yeching: $x + 234 = 609 + 128$", "503",
            ["$609 + 128 = 737$.", "$x = 737 - 234 = 503$."], 44, "x + 234 = 609 +128"),
        num("Tenglamani yeching: $808 - y = 367 - 99$", "540",
            ["$367 - 99 = 268$.", "$y = 808 - 268 = 540$."], 44, "Tenglamalarni yeching."),
        num("Amirda 135 ta o‘txo‘r, ulardan 17 ta kam yirtqich va yirtqichlardan 72 ta ko‘p uchuvchi kaltakesak figurasi bor. Jami nechta?", "443",
            ["Yirtqich: $135 - 17 = 118$.", "Uchuvchi: $118 + 72 = 190$.", "$135 + 118 + 190 = 443$."],
            44, "Amir dinozavr figuralarini"),
        num("8 m 9 cm necha santimetr?", "809",
            ["$8$ m $= 800$ cm.", "$800 + 9 = 809$ cm."], 44, "santimetrlarda: 4 m 2 dm 9 cm"),
    ])

# 61-mavzu -------------------------------------------------------------
lesson(
    "Detsimetr, santimetr, millimetr: hasharotlar",
    figures=B.figs(45, 46),
    cards=[
        card("Millimetr",
             "Juda kichik narsalar uchun millimetrdan foydalanamiz. Belgilanishi: $1$ mm.\n\n"
             "$1$ cm $= 10$ mm, $1$ dm $= 100$ mm.",
             45, "kichik o‘lchov birligi", figs=[one(45, 3)]),
        card("Hasharotlar o‘lchami",
             "Chizg‘ich yordamida hasharotlarning uzunligini aniqlaymiz. Kitobda hasharotlar haqiqiy kattalikda chizilishi kerak.",
             45, "Chizg‘ich yordamida hasharotlarning o‘lchamlari", figs=[one(45, 2), one(46, 1)]),
        card("Kesmani o‘lchash",
             "Kesmaning bir uchini chizg‘ichning $0$ belgisiga qo‘yamiz va ikkinchi uchi qaysi belgiga to‘g‘ri kelishini qaraymiz.",
             45, "Kesmalar uzunligini aniqlang.", figs=[one(45, 4), one(46, 2)]),
    ],
    examples=[
        ex("Millimetrga aylantiramiz",
           "$6$ dm $5$ cm $2$ mm necha millimetr?",
           ["Uch xonali son kabi: $6$ yuzl. $5$ o‘nl. $2$ birl. $= 652$.", "$6$ dm $= 600$ mm, $5$ cm $= 50$ mm.", "$652$ mm."],
           "652 mm", 45, "6 dm 5 cm 2 mm = 652 mm"),
    ],
    qs=[
        num("3 dm 4 cm 1 mm = ? mm", "341",
            ["$300 + 40 + 1 = 341$ mm."], 45, "Katakchalarni to‘ldiring."),
        num("9 dm 1 mm = ? mm", "901",
            ["$9$ dm $= 900$ mm.", "$900 + 1 = 901$ mm."], 45, "Katakchalarni to‘ldiring."),
        ch("7 yuzl. 5 o‘nl. = ?", ["750", "75", "705"],
           ["$700 + 50 = 750$."], 45, "Katakchalarni to‘ldiring."),
        ch("Taqqoslang: 5 dm 7 cm 2 mm … 5 dm 8 cm 8 mm", ["<", ">", "="],
           ["$572$ mm va $588$ mm.", "$572 < 588$."], 46, "57 cm 3 mm 529 mm"),
        ch("Taqqoslang: 42 cm 9 mm … 4 dm 27 mm", [">", "<", "="],
           ["$42$ cm $9$ mm $= 429$ mm.", "$4$ dm $27$ mm $= 427$ mm.", "$429 > 427$."], 46, "57 cm 3 mm 529 mm"),
        ch("Taqqoslang: 7 dm 6 mm … 7 dm 6 cm", ["<", ">", "="],
           ["$706$ mm va $760$ mm.", "$706 < 760$."], 46, "57 cm 3 mm 529 mm"),
        ch("Taqqoslang: 57 cm 3 mm … 529 mm", [">", "<", "="],
           ["$57$ cm $3$ mm $= 573$ mm.", "$573 > 529$."], 46, "57 cm 3 mm 529 mm"),
        num("Qizil kitobga kapalaklarning 21 turi, pashshalarning 6 turi, ninachilarning 1 turi kiritilgan. Jami 54 tur bo‘lsa, "
            "yana nechta tur kiritilgan?", "26",
            ["$21 + 6 + 1 = 28$.", "$54 - 28 = 26$."], 46, "kapalaklarning 21 turi"),
        num("7 dm 2 cm 5 mm necha millimetr?", "725",
            ["$700 + 20 + 5 = 725$ mm."], 46, "Ifodalang: a) birliklarda:"),
    ])

# 62-mavzu -------------------------------------------------------------
lesson(
    "Detsimetr, santimetr, millimetr: kartografiya",
    figures=B.figs(47, 48),
    cards=[
        card("Xaritada masofa",
             "Xaritada shaharlar orasidagi masofani chizg‘ich bilan santimetr va millimetrlarda o‘lchash mumkin.",
             47, "Savollarga xarita bo‘yicha javob bering.", figs=[one(47, 2)]),
        card("Millimetrlar bilan qo‘shish va ayirish",
             "$6$ dm $7$ cm $3$ mm $+ 2$ dm $8$ cm $4$ mm $= 9$ dm $5$ cm $7$ mm.\n\n"
             "$7$ dm $5$ cm $3$ mm $- 2$ dm $6$ cm $8$ mm $= 4$ dm $8$ cm $5$ mm.",
             48, "Qo‘shish amalini namuna bo‘yicha bajaring.", figs=[one(48, 1), one(48, 2)]),
    ],
    examples=[
        ex("Millimetrlarda hisoblaymiz",
           "$35$ cm $6$ mm $+ 4$ dm $28$ mm ni hisoblang.",
           ["$35$ cm $6$ mm $= 356$ mm.", "$4$ dm $28$ mm $= 428$ mm.", "$356 + 428 = 784$ mm."],
           "784 mm", 47, "Komponentlarni millimetrlarda ifodalang va hisoblang."),
    ],
    qs=[
        ch("Rasmdagi xaritada qaysi shaharlar bir-biridan uzoqroq?", ["Guliston va Navoiy", "Toshkent va Farg‘ona", "Ikkala juftlik bir xil masofada"],
           ["Xaritada Toshkent bilan Farg‘ona yaqin turibdi.", "Guliston bilan Navoiy orasidagi masofa kattaroq."],
           47, "Qaysi biri bir-biridan uzoqroqda joylashgan", fig=one(47, 2)),
        ch("Rasmdagi xaritada qaysi shahar Nukusga yaqinroq?", ["Mo‘ynoq", "Xiva", "Ikkalasi bir xil masofada"],
           ["Mo‘ynoq Nukusdan biroz yuqorida.", "Xiva Nukusdan uzoqroq pastda."],
           47, "Shaharlarning qaysi biri Nukusga yaqinroq", fig=one(47, 2)),
        num("Millimetrlarda hisoblang: 7 dm 43 mm − 21 cm 7 mm", "526",
            ["$7$ dm $43$ mm $= 743$ mm, $21$ cm $7$ mm $= 217$ mm.", "$743 - 217 = 526$ mm."],
            47, "Komponentlarni millimetrlarda ifodalang va hisoblang."),
        num("Millimetrlarda hisoblang: 8 dm 3 mm − 5 cm 6 mm", "747",
            ["$803 - 56 = 747$ mm."], 47, "Komponentlarni millimetrlarda ifodalang va hisoblang."),
        num("5 dm 6 cm 4 mm + 1 dm 7 cm 9 mm — natijani millimetrlarda yozing.", "743",
            ["$564 + 179 = 743$ mm, ya’ni $7$ dm $4$ cm $3$ mm."], 48, "Qo‘shish amalini namuna bo‘yicha bajaring."),
        num("7 dm 2 cm 1 mm − 2 dm 5 cm 4 mm — natijani millimetrlarda yozing.", "467",
            ["$721 - 254 = 467$ mm, ya’ni $4$ dm $6$ cm $7$ mm."], 48, "Ayirish amalini namuna"),
        ch("Lola 22 ta, Malika 31 ta mamlakat poytaxtini biladi. Kim ko‘proq va nechta ko‘p biladi?",
           ["Malika, 9 ta ko‘p", "Lola, 9 ta ko‘p", "Malika, 53 ta ko‘p"],
           ["$31 > 22$.", "$31 - 22 = 9$."], 48, "Lola 22 mamlakatning poytaxtlarini"),
        num("Atlasda O‘zbekistonning 22 ta xaritasi va dunyoning 7 ta kam xaritasi bor. Jami nechta xarita?", "37",
            ["Dunyo xaritalari: $22 - 7 = 15$.", "$22 + 15 = 37$."], 48, "Yangi atlasda"),
        num("6 dm 5 cm 3 mm + 2 dm 9 cm 1 mm — natijani millimetrlarda yozing.", "944",
            ["$653 + 291 = 944$ mm."], 48, "Uzunliklarni millimetrlarda ifodalang"),
        num("9 dm − 23 cm 8 mm — natijani millimetrlarda yozing.", "662",
            ["$900 - 238 = 662$ mm."], 48, "Uzunliklarni millimetrlarda ifodalang"),
    ])

# 63-mavzu -------------------------------------------------------------
lesson(
    "Siniq chiziqning uzunligi, ko‘pburchakning perimetri",
    figures=B.figs(49, 50),
    cards=[
        card("Siniq chiziq",
             "Siniq chiziq lotin harflari bilan belgilanadi. ABCDE siniq chizig‘i AB, BC, CD, DE bo‘g‘inlardan iborat.\n\n"
             "Siniq chiziqning uzunligi — uning bo‘g‘inlari uzunliklari yig‘indisi.",
             49, "uning bo‘g‘inlari uzunligi yig‘indisi", figs=[one(49, 3)]),
        card("Ko‘pburchak va perimetr",
             "Yopiq siniq chiziq ichki sohasi bilan birga ko‘pburchak deyiladi. "
             "Ko‘pburchak barcha tomonlari uzunliklarining yig‘indisi — perimetr.",
             50, "Ko‘pburchakning barcha tomonlari uzunliklari yig‘indisi perimetr deb ataladi.", figs=[one(50, 1)]),
        card("O‘lchab ko‘ring",
             "Daftarga siniq chiziqni chizing, har bir bo‘g‘inni chizg‘ich bilan o‘lchab, uzunliklarni qo‘shing.",
             49, "Ushbu siniq chiziqlar nimasi bilan farqlanadi?", figs=[one(49, 4), one(50, 4)]),
    ],
    examples=[
        ex("Yugurish yo‘lagi",
           "Yo‘lakning uzunligi 900 m. Ma’lum qismlari 168 m, 93 m, 84 m va 197 m. Noma’lum qism necha metr?",
           ["Ma’lum qismlar: $168 + 93 + 84 + 197 = 542$ m.", "$900 - 542 = 358$ m."],
           "358 m", 50, "Agar butun yo‘nalishning uzunligi 900 m", fig=one(50, 2)),
    ],
    qs=[
        ch("Rasmda mixlarga ilingan ipga ikki yuk osilgan. Tortilgan ip qanday chiziqqa o‘xshaydi?",
           ["Siniq chiziqqa", "To‘g‘ri chiziqqa", "Doiraga"],
           ["Ip mixlar va yuklar joyida sinadi.", "Bir nechta kesmadan iborat — siniq chiziq."],
           49, "Tortilgan ip qanday shaklga", fig=one(49, 2)),
        ch("Rasmdagi ikkinchi siniq chiziq MNP birinchisi ABCD dan nimasi bilan farq qiladi?",
           ["U yopiq: oxiri boshiga tutashgan", "U to‘g‘ri chiziq", "Uning bo‘g‘inlari yo‘q"],
           ["ABCD ning uchlari A va D tutashmagan.", "MNP da P nuqtadan M ga yana bo‘g‘in bor — u yopiq."],
           49, "Ushbu siniq chiziqlar nimasi bilan farqlanadi?", fig=one(49, 4)),
        ch("Yugurishda $x$ o‘g‘il bola, $y$ qiz bola va $t$ o‘qituvchi qatnashdi. $x + y + t$ nimani bildiradi?",
           ["Barcha ishtirokchilar sonini", "Faqat bolalar sonini", "O‘g‘il bolalar qizlardan qancha ko‘pligini"],
           ["Uchala guruh qo‘shilgan.", "Demak, hamma ishtirokchilar soni."], 49, "Ushbu ifodalar nimani bildiradi?"),
        ch("Yugurishda $x$ o‘g‘il bola, $y$ qiz bola qatnashdi. $x - y$ nimani bildiradi?",
           ["O‘g‘il bolalar qizlardan qancha ko‘pligini", "Barcha bolalar sonini", "O‘qituvchilar sonini"],
           ["Ayirma — biri ikkinchisidan qanchaga ko‘pligi."], 49, "Ushbu ifodalar nimani bildiradi?"),
        num("Uchburchakning bir tomoni 34 dm, ikkinchisi undan 5 dm katta, uchinchisi ikkinchisidan 7 dm kichik. Perimetrini toping (dm).", "105",
            ["Ikkinchi: $34 + 5 = 39$ dm.", "Uchinchi: $39 - 7 = 32$ dm.", "$34 + 39 + 32 = 105$ dm."],
            50, "Uchburchak bir tomonining uzunligi 34 dm", fig=one(50, 3)),
        num("$a + b + c$ ni hisoblang, bunda $a = 620$, $b = 117$, $c = 139$.", "876",
            ["$620 + 117 = 737$.", "$737 + 139 = 876$."], 50, "Ifodalarning qiymatlarini hisoblang."),
        num("$d - k + c$ ni hisoblang, bunda $d = 783$, $k = 226$, $c = 313$.", "870",
            ["$783 - 226 = 557$.", "$557 + 313 = 870$."], 50, "Ifodalarning qiymatlarini hisoblang."),
    ])

finish()
