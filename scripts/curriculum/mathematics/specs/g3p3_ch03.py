"""Matematika 3-sinf, 3-qism: paletka, parallelepiped va kub — kitobdagi 82-88-mavzular. PDF 46-64."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 3)
one = B.one

start("math-uz-g3-p3", 3, "Paletka, parallelepiped va kub",
      "grade3/g3p3-ch03-paletka-parallelepiped.json", first=15)




# 82-mavzu ------------------------------------------------------------
lesson(
    "Yuzni paletka yordamida hisoblash",
    figures=B.figs(46, 47, 48),
    cards=[
        card("Paletka",
             "Paletka — har qanday shaklning yuzini o‘lchash asbobi. U birlik o‘lchov sifatida olingan kvadratchalarga bo‘lingan shaffof plastinka.\n\n"
             "Paletka o‘rniga daftar kataklaridan ham foydalanish mumkin.",
             47, "Paletka - har qanday shaklning", figs=[one(46, 1), one(46, 3), one(46, 4)]),
        card("Taxminiy hisoblash algoritmi",
             "1) Shaklni paletka bilan to‘liq yopamiz. 2) Shakl ichida to‘liq yotgan kvadratlarni sanaymiz. 3) Shaklni qisman qoplaydigan kvadratlarni sanaymiz. "
             "4) To‘liq kvadratlar soniga qisman kvadratlar sonining yarmini qo‘shamiz.\n\n"
             "Rasmdagi doira: 16 ta to‘liq, 20 ta qisman kvadrat: $16 + 20 : 2 = 26$ katak.",
             47, "To‘liq kvadratlar soniga to‘liq", figs=[one(47, 1), one(47, 2)]),
    ],
    examples=[
        ex("Mozaika yuzi",
           "Mozaika 11 qator, har birida 11 tadan plitkadan iborat. Bitta plitkaning yuzi 10 cm². Naqshda nechta plitka bor va butun naqshning yuzi qancha?",
           ["Plitkalar: $11 \\cdot 11 = 121$ ta.", "Yuzi: $121 \\cdot 10 = 1210$ cm²."],
           "121 ta plitka, 1210 cm²", 46, "Agar bitta plitkaning yuzi", fig=one(46, 2)),
        ex("Toshlar zanjiri",
           "129 ta toshdan iborat zanjir «oq, kulrang, qora» tartibida takrorlanadi. Oxiridan sanaganda 18-tosh qanday rangda?",
           ["$129 = 43 \\cdot 3$, demak zanjir qora tosh bilan tugaydi.", "Oxiridan: qora, kulrang, oq, qora, kulrang, oq, ... — har 3-tosh oq.", "18 soni 3 ga bo‘linadi, demak 18-tosh oq."],
           "Oq", 48, "Oxiridan boshlab sanaganda"),
    ],
    qs=[
        num("Sxemada $x$ 4 ta teng bo‘lakdan biri, butun kesma $5691 - 2115$. $x$ ni toping.", "894",
            ["$5691 - 2115 = 3576$.", "$x = 3576 : 4 = 894$; tekshirish: $894 \\cdot 4 = 3576$."],
            48, "Sxemalar bo‘yicha masalalar tuzing", fig=one(48, 1)),
        num("Sxemada $y$ 7 ta teng bo‘lakdan biri, butun kesma $7526 + 1938$. $y$ ni toping.", "1352",
            ["$7526 + 1938 = 9464$.", "$y = 9464 : 7 = 1352$; tekshirish: $1352 \\cdot 7 = 9464$."],
            48, "Sxemalar bo‘yicha masalalar tuzing"),
        num("Mozaikaga 354 ta feruza plitka kerak — bu ko‘k plitkadan 127 ta ko‘p. Ko‘k plitka nechta?", "227",
            ["Feruza ko‘kdan 127 ta ko‘p.", "Ko‘k: $354 - 127 = 227$ ta."],
            48, "Mozaika uchun unga 354ta feruza"),
        num("Feruza plitka 354 ta, bu ko‘kdan 127 ta ko‘p va oqdan 207 ta kam. Mozaikaga jami nechta plitka kerak?", "1142",
            ["Ko‘k: $354 - 127 = 227$; oq: $354 + 207 = 561$.", "Jami: $354 + 227 + 561 = 1142$ ta."],
            48, "Mozaika uchun unga qancha plitka"),
        num("Hisoblang: $261783 + 193740$.", "455523",
            ["Yuzlar va minglar bo‘yicha qo‘shamiz.", "$261783 + 193740 = 455523$."],
            48, "Ifodalarni hisoblang va mos harflar"),
        num("Hisoblang: $543100 - 291928$.", "251172",
            ["Xonalab ayiramiz.", "$543100 - 291928 = 251172$."],
            48, "Ifodalarni hisoblang va mos harflar"),
        num("Hisoblang: $308 \\cdot 71$.", "21868",
            ["$308 \\cdot 70 = 21560$, $308 \\cdot 1 = 308$.", "$21560 + 308 = 21868$."],
            48, "Ifodalarni hisoblang va mos harflar"),
        num("Hisoblang: $98956 : 11$.", "8996",
            ["$11 \\cdot 9000 = 99000$ — bu 44 ga ko‘p.", "$44 : 11 = 4$, demak $9000 - 4 = 8996$."],
            48, "Ifodalarni hisoblang va mos harflar"),
        num("Hisoblang: $471000 : 6$.", "78500",
            ["$471000 : 6 = 78500$.", "Tekshirish: $78500 \\cdot 6 = 471000$."],
            48, "Ifodalarni hisoblang va mos harflar"),
        ch("Umida dekabr va yanvar oylarida har kuni olmosli mozaika tikdi: dekabrda kuniga 40 minut, yanvarda 50 minut. Jami qancha vaqt sarfladi?",
           ["46 soat 30 minut", "45 soat", "90 soat", "31 soat 30 minut"],
           ["Ikkala oyda 31 kundan: $31 \\cdot 40 = 1240$ min, $31 \\cdot 50 = 1550$ min.", "Jami $2790$ min; $2790 : 60 = 46$ (qoldiq 30) — 46 soat 30 minut."],
           48, "Umida necha soat vaqt sarflagan"),
    ],
)

# 83-mavzu ------------------------------------------------------------
lesson(
    "Paletka: rangtasvir va xaritalar",
    figures=B.figs(49, 50, 51),
    cards=[
        card("Paletka bilan yuz",
             "Paletkadagi har bir kvadrat 1 cm² bo‘lsa, shaklning yuzi taxminan: to‘liq kvadratlar soni $+$ qisman kvadratlar sonining yarmi.\n\n"
             "Rassomlar ham xomaki nusxani kataklar bo‘yicha katta devorga ko‘chiradi.",
             49, "Paletkadagi kvadratning", figs=[one(49, 1), one(49, 2), one(49, 3), one(49, 4)]),
        card("O‘lchov birligini tanlash",
             "Yuz o‘lchovi shaklni bo‘sh joy qoldirmay qoplashi kerak.\n\n"
             "Doiralar orasida bo‘sh joylar qoladi, kvadrat yoki uchburchaklar esa shaklni zich qoplaydi — ular bilan yuz aniqroq o‘lchanadi.",
             50, "Tomning yuzini o‘lchash uchun", figs=[one(51, 2), one(51, 3)]),
    ],
    examples=[
        ex("Eni va perimetr",
           "To‘g‘ri to‘rtburchakning yuzi 820 cm², bo‘yi 41 cm. Uning eni va perimetrini toping.",
           ["Eni: $820 : 41 = 20$ cm.", "Perimetr: $(41 + 20) \\cdot 2 = 122$ cm."],
           "Eni 20 cm, perimetri 122 cm", 50, "To‘g‘ri to‘rtburchakning yuzi 820"),
        ex("Natyurmortlar",
           "Jadvalda: natyurmort rasmlari $x - 118$ ta bor edi, 215 tasi sotildi, 256 tasi qoldi. $x$ ni toping.",
           ["Tenglama: $(x - 118) - 215 = 256$.", "$x - 118 = 256 + 215 = 471$.", "$x = 471 + 118 = 589$."],
           "$x = 589$", 50, "Jadval bo‘yicha uchta tenglama", fig=one(50, 2)),
    ],
    qs=[
        ch("Tomning yuzini Madina doiralar bilan, Aziza uchburchaklar bilan o‘lchadi. Kim aniqroq o‘lchagan?",
           ["Aziza — uchburchaklar tomni bo‘sh joysiz qoplaydi", "Madina — doiralar chiroyliroq", "Ikkalasi bir xil aniq", "Hech biri — faqat kvadrat bilan o‘lchash mumkin"],
           ["Doiralar orasida bo‘sh joylar qolib ketadi.", "Uchburchaklar tomni zich qoplaydi, demak Azizaning o‘lchovi aniqroq."],
           50, "Qizlarning qaysi biri o‘z", fig=one(50, 1)),
        num("Peyzajlar: 719 ta bor edi, $y + 112$ tasi sotildi, 234 tasi qoldi. $y$ ni toping.", "373",
            ["$719 - (y + 112) = 234$, demak $y + 112 = 719 - 234 = 485$.", "$y = 485 - 112 = 373$."],
            50, "Jadval bo‘yicha uchta tenglama", fig=one(50, 2)),
        num("Portretlar: 162 ta bor edi, $501 - z$ tasi sotildi, 123 tasi qoldi. $z$ ni toping.", "462",
            ["$162 - (501 - z) = 123$, demak $501 - z = 162 - 123 = 39$.", "$z = 501 - 39 = 462$."],
            50, "Jadval bo‘yicha uchta tenglama"),
        ch("Taqqoslang: 7 m 26 cm va 72 dm 5 cm.",
           ["$>$", "$<$", "$=$", "Taqqoslab bo‘lmaydi"],
           ["Santimetrlarda: 726 va 725.", "$726 > 725$."],
           50, "Taqqoslang. 750"),
        ch("Taqqoslang: 3 dm 4 cm 5 mm va 354 cm.",
           ["$<$", "$>$", "$=$", "Taqqoslab bo‘lmaydi"],
           ["Millimetrlarda: 345 va 3540.", "$345 < 3540$."],
           50, "Taqqoslang. 750"),
        ch("Taqqoslang: 700 dm³ va 70 l.",
           ["$>$", "$<$", "$=$", "Taqqoslab bo‘lmaydi"],
           ["1 l $= 1$ dm³, demak 700 dm³ $= 700$ l.", "$700 > 70$."],
           50, "Taqqoslang. 750"),
        ch("Rassom ikki davlat xaritasini bir xil masshtabda chizdi. Qaysi davlatning maydoni katta?",
           ["O‘zbekiston", "Germaniya", "Teng", "Aniqlab bo‘lmaydi"],
           ["Bir xil masshtabda kataklar sonini solishtiramiz.", "O‘zbekiston xaritasi ko‘proq katakni egallaydi, demak uning maydoni katta."],
           51, "qaysi davlat maydonining yuzi katta", fig=one(51, 1)),
        ch("Rasmda qaysi davlatlarning xaritasi tasvirlangan?",
           ["Germaniya va O‘zbekiston", "Fransiya va Qozog‘iston", "Germaniya va Turkmaniston", "Italiya va O‘zbekiston"],
           ["Chapdagi xarita qora, qizil va sariq ranglarda — Germaniya bayrog‘i.", "O‘ngdagisi ko‘k, oq va yashil ranglarda — O‘zbekiston bayrog‘i."],
           51, "Rasmda qaysi davlatlar tasvirlangan", fig=one(51, 1)),
        num("Qulay usulda hisoblang (cm² larda): 76 dm² 14 cm² + 2 dm² 29 cm² + 3 dm² 86 cm².", "8229",
            ["$7614 + 386 = 8000$ (14 va 86 qulay juftlik).", "$8000 + 229 = 8229$ cm²."],
            51, "Qulay usulda hisoblang."),
        num("Qulay usulda hisoblang (mm² larda): 57 cm² 32 mm² + 53 cm² 96 mm² + 47 cm² 4 mm².", "15832",
            ["$5396 + 4704 = 10100$ (96 va 4 qulay juftlik).", "$10100 + 5732 = 15832$ mm²."],
            51, "Qulay usulda hisoblang."),
    ],
)

# 84-mavzu ------------------------------------------------------------
lesson(
    "Parallelepiped va kub",
    figures=B.figs(52, 53, 54),
    cards=[
        card("Kuboid va kub",
             "To‘g‘ri burchakli parallelepiped (kuboid) va kub — hajmli shakllar. Har birining 6 ta yog‘i, 12 ta qirrasi va 8 ta uchi bor.\n\n"
             "Kuboidning qarama-qarshi yoqlari teng to‘g‘ri to‘rtburchaklar, kubning barcha yoqlari teng kvadratlar.",
             53, "kuboid va kubning xususiyatlarini", figs=[one(53, 1), one(52, 3)]),
        card("Kub — kuboidning bir turi",
             "Kuboidda teng qirralar 4 tadan bo‘lib, uch xil uzunlikdagi qirralar bor. Kubning esa barcha 12 ta qirrasi teng.\n\n"
             "Demak, kub — barcha qirralari teng bo‘lgan to‘g‘ri burchakli parallelepiped.",
             53, "Kubning nechta bir xil qirrasi bor?", figs=[one(52, 1), one(52, 2)]),
    ],
    examples=[
        ex("Sirk artisti",
           "Hisoblang: B $45 \\cdot 5 + 6599$, V $6000 - 340 : 17$, I $72000 : (63000 : 70)$, K $10087 - 50000 : 25$, L $(180 + 330) - 14 \\cdot 20$, R $6200 + 812 : 4 \\cdot 3$, S $8400 : (7 \\cdot 4) \\cdot 2$, T $2500 : (5 \\cdot 4 \\cdot 5)$, E $240 + (18 \\cdot 3) \\cdot 5$. Jadval: 510, 8087, 5980, 80, 230, 80, 6824, 6809, 80, 600, 25.",
           ["E 510, K 8087, V 5980, I 80, L 230.", "B 6824, R 6809, S 600, T 25.", "Jadval bo‘yicha: E-K-V-I-L-I-B-R-I-S-T."],
           "EKVILIBRIST — ingichka sim ustida yuradigan artist", 54, "sirk artisti qanday ataladi", fig=one(54, 1)),
        ex("Tasmalar",
           "Yashil, qizil va ko‘k tasmalar bog‘langach, uzunligi 21 m bo‘ldi. Yashil tasmaning o‘rtasidan ko‘k tasmaning o‘rtasigacha kesilgan qism 12 m. Qizil tasma necha metr?",
           ["Kesilgan qism: yashilning yarmi $+$ qizil $+$ ko‘kning yarmi $= 12$ m.", "Ikki marta olsak: yashil $+$ ko‘k $+ 2 \\cdot$ qizil $= 24$ m, ya’ni $21 +$ qizil $= 24$.", "Qizil: $24 - 21 = 3$ m."],
           "3 m", 54, "Qizil tasmaning uzunligi qancha", fig=one(54, 2)),
    ],
    qs=[
        num("To‘g‘ri burchakli parallelepipedning nechta yog‘i bor?", "6",
            ["Ustki va ostki, old va orqa, chap va o‘ng yoqlar.", "$2 + 2 + 2 = 6$ ta yoq."],
            53, "Ularning yoqlari, qirralari va uchlarini sanang"),
        num("To‘g‘ri burchakli parallelepipedning nechta qirrasi bor?", "12",
            ["Ustki yoqda 4, ostki yoqda 4, tik qirralar 4 ta.", "$4 + 4 + 4 = 12$ ta qirra."],
            53, "Ularning yoqlari, qirralari va uchlarini sanang"),
        num("Kubning nechta uchi bor?", "8",
            ["Ustki yoqda 4 ta, ostki yoqda 4 ta uch.", "$4 + 4 = 8$ ta uch."],
            53, "Ularning yoqlari, qirralari va uchlarini sanang"),
        ch("To‘g‘ri burchakli parallelepipedda bir xil uzunlikdagi qirralar qanday guruhlanadi?",
           ["4 tadan, uch xil uzunlik", "6 tadan, ikki xil uzunlik", "Hammasi teng", "2 tadan, olti xil uzunlik"],
           ["Bo‘yi, eni va balandligi bo‘yicha qirralar 4 tadan.", "$3 \\cdot 4 = 12$ qirra."],
           53, "Uning nechta bir xil qirralari bor?"),
        ch("Kubni to‘g‘ri burchakli parallelepipedning bir turi deyish mumkinmi?",
           ["Ha — kub barcha qirralari teng bo‘lgan parallelepiped", "Yo‘q — kubning yoqlari kvadrat", "Yo‘q — kubning uchlari ko‘p", "Faqat katta kub"],
           ["Kubda ham 6 yoq, 12 qirra, 8 uch bor va barcha burchaklari to‘g‘ri.", "Uning farqi faqat barcha qirralari tengligida."],
           53, "kubni to‘g‘ri burchakli parallelepipedning"),
        ch("Uchlari A, B, C, D, K, L, M, N bo‘lgan shakl qanday ataladi?",
           ["To‘g‘ri burchakli parallelepiped", "Kub", "Piramida", "To‘g‘ri to‘rtburchak"],
           ["Shaklning 6 yog‘i to‘g‘ri to‘rtburchaklar, qirralari teng emas.", "Bu — to‘g‘ri burchakli parallelepiped."],
           53, "Bu shakl qanday ataladi?", fig=one(53, 2)),
        num("Kub shaklidagi simli karkasning har bir qirrasi 130 cm. Unga necha santimetr sim ketgan?", "1560",
            ["Kubning 12 ta qirrasi bor.", "$12 \\cdot 130 = 1560$ cm $= 15$ m 60 cm."],
            54, "kub shaklidagi simli karkas"),
        num("Sirkda 8 ta sektor bor: uchtasida 75 tadan, ikkitasida 63 tadan tomoshabin. Jami 573 ta chipta sotilgan. Qolgan uchta sektorda necha tomoshabin bor?", "222",
            ["$3 \\cdot 75 = 225$, $2 \\cdot 63 = 126$.", "$573 - 225 - 126 = 222$ ta."],
            54, "qolgan uchta sektorda nechta"),
        num("Amallar tartibida hisoblang: $81000 : 27 + 37 \\cdot (456 - 398) - 216 : 6$.", "5110",
            ["$456 - 398 = 58$; $81000 : 27 = 3000$; $37 \\cdot 58 = 2146$; $216 : 6 = 36$.", "$3000 + 2146 - 36 = 5110$."],
            54, "Amallar tartibiga rioya qilgan holda"),
        num("Qirrasi 8 cm bo‘lgan 25 ta bir xil kubdan minora yasaldi. Minoraning balandligi necha santimetr?", "200",
            ["Kublar ustma-ust turadi.", "$25 \\cdot 8 = 200$ cm $= 2$ m."],
            54, "Qirrasining uzunligi 8 cm bo‘lgan 25"),
    ],
)
# 85-mavzu ------------------------------------------------------------
lesson(
    "Kub qirralari uzunliklari yig‘indisi",
    figures=B.figs(55, 56),
    cards=[
        card("Kub qirralari yig‘indisi",
             "Kub 12 ta bir xil qirradan iborat. Qirra uzunligi $a$ bo‘lsa, barcha qirralari uzunliklari yig‘indisi:\n\n"
             "$$L = a \\cdot 12$$\n\nMasalan, qirrasi 15 cm bo‘lgan kubga $15 \\cdot 12 = 180$ cm sim ketadi.",
             55, "Kub 12 ta bir xil qirradan iborat", figs=[one(55, 3), one(55, 1)]),
        card("Qirrani topish",
             "Qirralar yig‘indisi ma’lum bo‘lsa, qirra uzunligi bo‘lish bilan topiladi:\n\n$$a = L : 12$$\n\n"
             "Qirralari bir xil kubga ko‘proq sim ketishi uchun uning qirrasi uzunroq bo‘lishi kerak.",
             55, "qaysi kubga ko‘proq sim ketganini", figs=[one(55, 2)]),
    ],
    examples=[
        ex("Haykal nomi",
           "Hisoblang: $5593 + 638 - 4 \\cdot (378 - 296) \\cdot 13$. Harflar amallar ustida: M ($+$), O (birinchi $-$), L (birinchi $\\cdot$), A (qavs ichidagi $-$), A (ikkinchi $\\cdot$). Harflarni amallar tartibida yozing.",
           ["1) qavs: $378 - 296 = 82$ (A); 2) $4 \\cdot 82 = 328$ (L); 3) $328 \\cdot 13 = 4264$ (A).",
            "4) $5593 + 638 = 6231$ (M); 5) $6231 - 4264 = 1967$ (O).", "Harflar: A-L-A-M-O."],
           "ALAMO haykali, 1967-yilda o‘rnatilgan", 56, "haykalning nomini bilib olasiz"),
        ex("Amallar tartibi",
           "Hisoblang: $1321 + (1600 - 500 \\cdot 255 : 100) \\cdot 809$.",
           ["Qavs ichida: $500 \\cdot 255 = 127500$, $127500 : 100 = 1275$, $1600 - 1275 = 325$.",
            "$325 \\cdot 809 = 262925$.", "$1321 + 262925 = 264246$."],
           "264 246", 56, "Amallar tartibiga rioya qilgan holda hisoblang"),
    ],
    qs=[
        num("Simdan qirrasi 15 cm bo‘lgan kub yasash kerak. Necha santimetr sim kerak?", "180",
            ["Kubning 12 ta qirrasi bor.", "$15 \\cdot 12 = 180$ cm."],
            55, "Simdan tomoni 15 cm bo‘lgan kub yasash kerak"),
        num("Kub yasash uchun 540 dm sim ketdi. Kub qirrasi necha detsimetr?", "45",
            ["$a = L : 12$.", "$540 : 12 = 45$ dm."],
            55, "Kub yasash uchun 540 dm sim ketdi"),
        num("Uzunligi 180 cm simdan qirrasi 12 cm bo‘lgan kub yasaldi. Necha santimetr sim ortib qoldi?", "36",
            ["Kubga ketgan sim: $12 \\cdot 12 = 144$ cm.", "$180 - 144 = 36$ cm."],
            55, "Qancha sim ortib qoldi?"),
        num("Kub qirrasi 16 cm. Uning qirralari uzunliklari yig‘indisi necha santimetr?", "192",
            ["$L = a \\cdot 12$.", "$16 \\cdot 12 = 192$ cm."],
            55, "Kub qirrasining uzunligi 16 cm"),
        num("Qirrasi 16 cm bo‘lgan kubning har bir qirrasi 3 cm ga uzaytirildi. Qirralar yig‘indisi necha santimetrga ortadi?", "36",
            ["12 ta qirraning har biri 3 cm ga uzaydi: $3 \\cdot 12 = 36$ cm.",
             "Tekshirish: $19 \\cdot 12 = 228$, $228 - 192 = 36$ cm."],
            55, "har bir qirrasini 3 cm ga uzaytirsak"),
        num("Chizmadagi kubning barcha qirralari uzunliklari yig‘indisi 144 cm. AB qirrasi necha santimetr?", "12",
            ["Kubning 12 ta teng qirrasi bor (AB, BD, DL, LA, PT, TK, KC, CP, AP, BT, DK, LC).", "$144 : 12 = 12$ cm."],
            56, "yig‘indisi 144 cm bo‘lsa", fig=one(56, 1)),
        num("Tenglamani yeching: $12 \\cdot x = 34 \\cdot 42$. $x$ = ?", "119",
            ["$34 \\cdot 42 = 1428$.", "$x = 1428 : 12 = 119$. Tekshirish: $12 \\cdot 119 = 1428$."],
            56, "Tenglamalarni tekshirishlar bilan yeching"),
        num("Tenglamani yeching: $t \\cdot 12 = 72000 : 60$. $t$ = ?", "100",
            ["$72000 : 60 = 1200$.", "$t = 1200 : 12 = 100$. Tekshirish: $100 \\cdot 12 = 1200$."],
            56, "Tenglamalarni tekshirishlar bilan yeching"),
        num("Ko‘rgazmada 63 ta rassomning asarlari bor. Rassomlarning uchdan bir qismi 5 tadan, qolganlari 2 tadan asar olib keldi. Jami nechta asar?", "189",
            ["$63 : 3 = 21$ rassom, $21 \\cdot 5 = 105$ asar.", "$63 - 21 = 42$ rassom, $42 \\cdot 2 = 84$ asar.", "$105 + 84 = 189$ ta."],
            56, "63 ta mashhur rassomning asarlari"),
        ch("Taqqoslang: 14 cm 3 mm ... 143 cm",
           ["<", ">", "="],
           ["14 cm 3 mm $= 143$ mm.", "143 cm $= 1430$ mm, demak $143$ mm $< 1430$ mm."],
           56, "14 cm 3 mm □ 143 cm"),
    ],
)
finish()
