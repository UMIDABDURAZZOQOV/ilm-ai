"""Matematika 3-sinf, 3-qism: koordinata burchagi, o‘qli simmetriya, tarkibli tenglamalar — kitobdagi 105-110-mavzular va yakuniy dars. PDF 113-129."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 3)
one = B.one

start("math-uz-g3-p3", 6, "Koordinata burchagi, simmetriya va tenglamalar",
      "grade3/g3p3-ch06-koordinata-tenglamalar.json", first=39)


# 105-mavzu -----------------------------------------------------------
lesson(
    "Koordinata burchagi",
    figures=B.figs(113, 114, 115),
    cards=[
        card("Koordinata burchagi",
             "Obyektning tekislikdagi joyini aniq bilish uchun ikkita koordinata nuridan iborat koordinata burchagi chiziladi: biri gorizontal ($OX$), ikkinchisi vertikal ($OY$).",
             114, "ikkita koordinata nuridan iborat koordinata"),
        card("Nuqtaning koordinatalari",
             "Obyektning joyi ikkita son bilan yoziladi: oldin gorizontal $OX$ o‘qi bo‘yicha qadamlar soni, keyin vertikal $OY$ o‘qi bo‘yicha qadamlar soni. Masalan, $(4; 3)$ — o‘ngga 4 qadam, yuqoriga 3 qadam.\n\n"
             "Bu sonlar juftligi nuqtaning koordinata burchagidagi koordinatalari deb ataladi.",
             114, "nuqtaning koordinata burchagidagi koordinatalari deb ataladi"),
    ],
    examples=[
        ex("Xaritadagi obyektlar",
           "Xaritadagi $B$, $C$, $D$, $E$ obyektlarining koordinatalarini toping.",
           ["Har bir nuqtadan pastga — $OX$ o‘qiga, chapga — $OY$ o‘qiga qaraymiz.",
            "$B(2; 1)$, $C(2; 5)$, $D(4; 3)$, $E(8; 2)$."],
           "$B(2; 1)$, $C(2; 5)$, $D(4; 3)$, $E(8; 2)$", 113, "Xaritadagi har bir obyektning o‘rnini aniqlang", fig=one(113, 2)),
        ex("To‘g‘ri to‘rtburchak uchlari",
           "Chizmadagi $ABCD$ to‘g‘ri to‘rtburchak uchlarining koordinatalarini toping.",
           ["$A$ va $B$ 4-gorizontalda, $D$ va $C$ 1-gorizontalda yotadi.", "$A$ va $D$ 1-vertikalda, $B$ va $C$ 6-vertikalda."],
           "$A(1; 4)$, $B(6; 4)$, $C(6; 1)$, $D(1; 1)$", 115, "uchlari koordinatalarini toping", fig=one(115, 1)),
    ],
    qs=[
        ch("Rasmdagi burchaklardan qaysi biri to‘g‘ri burchak?",
           ["$C$", "$A$", "$B$", "$E$"],
           ["$B$ va $D$ — o‘tkir burchaklar, $A$ va $E$ — o‘tmas burchaklar.", "$C$ burchakning tomonlari vertikal va gorizontal — u to‘g‘ri burchak."],
           113, "Burchak o‘lchagich yordamida o‘tkir, o‘tmas va to‘g‘ri burchaklarni", fig=one(113, 1)),
        ch("Xaritadagi $M$ obyektining koordinatalari qanday?",
           ["$(10; 5)$", "$(5; 10)$", "$(10; 6)$", "$(9; 5)$"],
           ["$M$ dan pastga tushsak, $OX$ o‘qida 10 ni ko‘ramiz.", "Chapga qarasak, $OY$ o‘qida 5. Oldin gorizontal son yoziladi: $(10; 5)$."],
           113, "Xaritadagi har bir obyektning o‘rnini aniqlang", fig=one(113, 2)),
        ch("Xaritadagi $K$ obyektiga yetish uchun gorizontal va vertikal yo‘nalishda necha qadam yurish kerak?",
           ["gorizontal 12, vertikal 3", "gorizontal 3, vertikal 12", "gorizontal 12, vertikal 4", "gorizontal 11, vertikal 3"],
           ["$K$ nuqta $OX$ o‘qida 12 ning, $OY$ o‘qida 3 ning ro‘parasida.", "Demak, $K(12; 3)$."],
           113, "Xaritadagi har bir obyektning o‘rnini aniqlang", fig=one(113, 2)),
        ch("Chizmadagi qaysi nuqtaning koordinatalari $(6; 3)$?",
           ["$E$", "$D$", "$F$", "$C$"],
           ["$OX$ o‘qida 6, $OY$ o‘qida 3 ga mos nuqtani qidiramiz.", "Bu — $E$ nuqta."],
           114, "nuqtalarning koordinatalarini yozing", fig=one(114, 1)),
        ch("Chizmadagi $F$ nuqtaning koordinatalari qanday?",
           ["$(8; 4)$", "$(4; 8)$", "$(8; 3)$", "$(7; 4)$"],
           ["$F$ dan pastga — 8, chapga — 4.", "Oldin gorizontal son: $F(8; 4)$."],
           114, "nuqtalarning koordinatalarini yozing", fig=one(114, 1)),
        num("Ikki sonning ko‘paytmasi 360 ga teng. Ulardan biri 90 bo‘lsa, bu ikki sonning ayirmasi nimaga teng?", "86",
            ["Tenglama: $90 \\cdot x = 360$, $x = 360 : 90 = 4$.", "Tekshirish: $90 \\cdot 4 = 360$.", "Ayirma: $90 - 4 = 86$."],
            115, "Ikki sonning ko‘paytmasi 360 ga teng"),
        num("Ikki sonning bo‘linmasi 600 ga teng. Ulardan biri (bo‘luvchi) 30 bo‘lsa, bu ikki sonning yig‘indisi nimaga teng?", "18030",
            ["Tenglama: $x : 30 = 600$, $x = 600 \\cdot 30 = 18000$.", "Tekshirish: $18000 : 30 = 600$.", "Yig‘indi: $18000 + 30 = 18030$."],
            115, "Ikki sonning bo‘linmasi 600 ga teng"),
        ch("Yuzi 12 cm², perimetri 26 cm bo‘lgan to‘g‘ri to‘rtburchakning tomonlari qanday?",
           ["1 cm va 12 cm", "3 cm va 4 cm", "2 cm va 6 cm", "2 cm va 11 cm"],
           ["Yarim perimetr: $26 : 2 = 13$ cm — bo‘yi va eni yig‘indisi.", "Ko‘paytmasi 12, yig‘indisi 13 bo‘lgan sonlar: 1 va 12."],
           115, "perimetri esa 26 cm bo‘lgan to‘g‘ri to‘rtburchak"),
        num("Xaritada $x$ ta shahar va 48 ta qishloq, jami 60 ta aholi punkti belgilangan. Xaritada nechta shahar belgilangan?", "12",
            ["Tenglama: $x + 48 = 60$.", "$x = 60 - 48 = 12$."],
            115, "Xaritada nechta shahar belgilangan"),
        num("Chizmadagi $ABCD$ to‘g‘ri to‘rtburchakning yuzi necha birlik kvadrat?", "15",
            ["Bo‘yi: $A(1; 4)$ dan $B(6; 4)$ gacha $6 - 1 = 5$ birlik.", "Eni: $B(6; 4)$ dan $C(6; 1)$ gacha $4 - 1 = 3$ birlik.", "Yuzi: $5 \\cdot 3 = 15$ birlik kvadrat."],
            115, "to‘rtburchakning yuzini toping", fig=one(115, 1)),
    ],
)

# 106-mavzu -----------------------------------------------------------
lesson(
    "Koordinata burchagida nuqtalar yasash",
    figures=B.figs(116),
    cards=[
        card("Nuqtani yasash",
             "$(x; y)$ nuqtani yasash uchun sanoq boshidan $OX$ o‘qi bo‘ylab $x$ qadam o‘ngga, keyin $y$ qadam yuqoriga yuramiz.\n\n"
             "Nuqtalarni berilgan tartibda ketma-ket tutashtirsak, siniq chiziq — rasm hosil bo‘ladi.",
             116, "nuqtalarni ketma-ket tutashtiring"),
        card("O‘qlardagi nuqtalar",
             "$(0; 0)$, $(3; 0)$, $(4; 0)$, $(7; 0)$ — ikkinchi koordinatasi 0: bu nuqtalar $OX$ o‘qida yotadi.\n\n"
             "$(0; 0)$, $(0; 2)$, $(0; 3)$, $(0; 6)$ — birinchi koordinatasi 0: bu nuqtalar $OY$ o‘qida yotadi. $(0; 0)$ — sanoq boshi.",
             116, "nuqtalarda qanday umumiylik bor"),
    ],
    examples=[
        ex("Radist vaqti",
           "1350 sekundni minut va sekundlarda yozing.",
           ["1 min = 60 s. $1350 : 60 = 22$ (qoldiq 30).", "$1350$ s $= 22$ min $30$ s."],
           "22 min 30 s", 117, "Bu vaqtni minut va sekundlarda yozing"),
    ],
    qs=[
        ch("Harflarni $(3; 1)$, $(1; 1)$, $(1; 3)$, $(5; 2)$, $(10; 2)$, $(6; 5)$, $(9; 4)$ tartibida yig‘ing. Qanday so‘z hosil bo‘ldi?",
           ["PLAYING", "PLAYGIN", "PAYLING", "PLEYING"],
           ["$(3; 1)$ — P, $(1; 1)$ — L, $(1; 3)$ — A, $(5; 2)$ — Y.", "$(10; 2)$ — I, $(6; 5)$ — N, $(9; 4)$ — G."],
           116, "Harflarni ko‘rsatilgan tartibda yig‘ing", fig=one(116, 1)),
        ch("Chizmada $(6; 5)$ nuqtada qaysi harf turibdi?",
           ["N", "E", "C", "G"],
           ["$OX$ bo‘yicha 6 qadam o‘ngga, $OY$ bo‘yicha 5 qadam yuqoriga.", "U yerda N harfi."],
           116, "Harflarni ko‘rsatilgan tartibda yig‘ing", fig=one(116, 1)),
        ch("Nuqtalarni ketma-ket tutashtiring: $(3;2) \\to (1;4) \\to (3;6) \\to (8;4) \\to (9;6) \\to (9;2) \\to (8;4) \\to (3;2) \\to (4;4) \\to (3;6)$. Nima hosil bo‘ladi?",
           ["baliq", "uy", "kema", "qush"],
           ["$(3;2)$, $(1;4)$, $(3;6)$, $(8;4)$ — romb ko‘rinishidagi tana.", "$(8;4)$, $(9;6)$, $(9;2)$ — uchburchak dum. Bu — baliq."],
           116, "nuqtalarni ketma-ket tutashtiring"),
        ch("$(0;0)$, $(3;0)$, $(4;0)$, $(7;0)$ nuqtalar qayerda joylashgan?",
           ["$OX$ o‘qida", "$OY$ o‘qida", "koordinata burchagining ichida", "bitta nuqtada"],
           ["Hammasining ikkinchi koordinatasi 0 — yuqoriga qadam yo‘q.", "Demak, ular gorizontal $OX$ o‘qida yotadi."],
           116, "nuqtalarda qanday umumiylik bor"),
        ch("$(0;0)$, $(0;2)$, $(0;3)$, $(0;6)$ nuqtalar qayerda joylashgan?",
           ["$OY$ o‘qida", "$OX$ o‘qida", "koordinata burchagining ichida", "bitta nuqtada"],
           ["Hammasining birinchi koordinatasi 0 — o‘ngga qadam yo‘q.", "Demak, ular vertikal $OY$ o‘qida yotadi."],
           116, "nuqtalarda qanday umumiylik bor"),
        num("Radist 5 min 40 s ichida 340 ta harfli matnni shifrladi. 5 min 40 s necha sekund?", "340",
            ["$5$ min $= 5 \\cdot 60 = 300$ s.", "$300 + 40 = 340$ s."],
            117, "Radist 5 min 40 s ichida 340 ta harfli"),
        num("Radist 5 min 40 s ichida 340 ta harfli matnni shifrlab uzatdi. U 1350 ta harfli matnni necha sekundda shifrlay oladi?", "1350",
            ["5 min 40 s $= 340$ s — demak, har sekundda $340 : 340 = 1$ ta harf.", "1350 ta harfga $1350$ s kerak ($= 22$ min $30$ s)."],
            117, "U 1350 ta harfli matnni qancha vaqtda"),
    ],
)

# 107-mavzu -----------------------------------------------------------
lesson(
    "O‘qli simmetriya",
    figures=B.figs(118, 119, 120),
    cards=[
        card("Simmetrik shakl",
             "Shaklning yarmi biror o‘qqa nisbatan uning ikkinchi yarmi bilan to‘liq ustma-ust tushsa, bunday shakl simmetrik shakl deb ataladi.\n\n"
             "Bu o‘q esa simmetriya o‘qi deb ataladi. Masalan, barg o‘rtasidagi tomir — simmetriya o‘qi.",
             118, "simmetriya o‘qi deb ataladi", figs=[one(118, 2)]),
        card("Tabiatdagi simmetriya",
             "Kapalak, ko‘za, meduza, qor parchasi — simmetrik shakllar: har birini bir o‘q bo‘ylab buklasak, yarmlari ustma-ust tushadi.\n\n"
             "Chapdan o‘ngga ham, o‘ngdan chapga ham bir xil o‘qiladigan son ham “simmetrik” son deyiladi: 16761, 252, 1771.",
             118, "shakllarni simmetrik deyish mumkin", figs=[one(118, 1)]),
    ],
    examples=[
        ex("Vitraj shishalari",
           "Vitraj uchun 256 bo‘lak qizil, 126 bo‘lak yashil, yashildan 3 marta ko‘p ko‘k va yashildan 6 marta ko‘p oq shisha tayyorlandi. Jami nechta bo‘lak?",
           ["Ko‘k: $126 \\cdot 3 = 378$; oq: $126 \\cdot 6 = 756$.", "Jami: $256 + 126 + 378 + 756 = 1516$."],
           "1516 bo‘lak", 119, "Vitraj uchun jami necha bo‘lak shisha"),
        ex("Simmetrik misollar",
           "Hisoblang: $380 \\cdot 830$; $308 \\cdot 803$; $538880 : 40$; $925 \\cdot 63 + 63 \\cdot 925$.",
           ["$380 \\cdot 830 = 315400$; $308 \\cdot 803 = 247324$.", "$538880 : 40 = 13472$; $925 \\cdot 63 = 58275$, $58275 + 58275 = 116550$."],
           "315 400; 247 324; 13 472; 116 550", 119, "Bu misollarning qaysilarini simmetrik"),
    ],
    qs=[
        num("Rasmdagi kvadratning nechta simmetriya o‘qi bor?", "4",
            ["Ikkita o‘q qarama-qarshi tomonlar o‘rtalaridan o‘tadi.", "Yana ikkitasi — diagonallar. Jami 4 ta."],
            119, "nechtadan simmetriya o‘qi bor", fig=one(119, 1)),
        num("Rasmdagi muntazam oltiburchakning nechta simmetriya o‘qi bor?", "6",
            ["3 ta o‘q qarama-qarshi uchlardan o‘tadi.", "3 ta o‘q qarama-qarshi tomonlar o‘rtalaridan o‘tadi. Jami 6 ta."],
            119, "nechtadan simmetriya o‘qi bor", fig=one(119, 1)),
        ch("Doiraning nechta simmetriya o‘qi bor?",
           ["cheksiz ko‘p", "1 ta", "2 ta", "4 ta"],
           ["Markazdan o‘tgan har qanday to‘g‘ri chiziq doirani ikkita teng yarimga bo‘ladi.", "Bunday chiziqlar cheksiz ko‘p."],
           119, "nechtadan simmetriya o‘qi bor", fig=one(119, 1)),
        num("Hisoblang: $575757 : 57$.", "10101",
            ["$57 \\cdot 10101 = 575757$.", "Natija 10101 — chapdan ham, o‘ngdan ham bir xil o‘qiladi."],
            119, "Bu misollarning qaysilarini simmetrik"),
        num("Hisoblang: $437900 - 252819 : 9$.", "409809",
            ["Avval bo‘lish: $252819 : 9 = 28091$.", "$437900 - 28091 = 409809$."],
            119, "Bu misollarning qaysilarini simmetrik"),
        num("Rasmdagi a) shaklning bo‘yalgan qismi yuzi necha cm²?", "27",
            ["To‘g‘ri to‘rtburchak: $9 \\cdot 6 = 54$ cm².", "Diagonal uni ikkita teng uchburchakka bo‘ladi: $54 : 2 = 27$ cm²."],
            119, "Shaklning bo‘yalgan qismi yuzini toping", fig=one(119, 2)),
        num("Rasmdagi b) shaklning bo‘yalgan qismi yuzi necha cm²?", "18",
            ["Kvadrat: $6 \\cdot 6 = 36$ cm², u 4 ta teng kvadratchaga bo‘lingan.", "Ikkitasi bo‘yalgan: $36 : 2 = 18$ cm²."],
            119, "Shaklning bo‘yalgan qismi yuzini toping", fig=one(119, 2)),
        num("Jadval bo‘yicha: 1 ta stol 1 630 000 so‘m, 4 ta stul bilan birga hammasi 3 090 000 so‘m. Bitta stul necha so‘m?", "365000",
            ["4 ta stul: $3090000 - 1630000 = 1460000$ so‘m.", "Bitta stul: $1460000 : 4 = 365000$ so‘m."],
            120, "Masala tuzing va uni yeching", fig=one(120, 1)),
        ch("2023 sonini ikkita simmetrik (chapdan ham, o‘ngdan ham bir xil o‘qiladigan) sonlar yig‘indisi shaklida yozing.",
           ["$1771 + 252$", "$2002 + 21$", "$1991 + 32$", "$1001 + 1022$"],
           ["21, 32, 1022 — simmetrik emas.", "$1771 + 252 = 2023$, ikkalasi ham simmetrik."],
           120, "ikki simmetrik sonlar yig‘indisi"),
        ch("Hisoblang va javoblar qatoridan so‘z tuzing. Chapdan o‘ngga ham, o‘ngdan chapga ham bir xil o‘qiladigan so‘zlar, jumlalar va sonlar nima deb ataladi?",
           ["PALINDROM", "PANDORIL", "LIMPADRON", "PALIDRON"],
           ["P $= 76$, A $= 374$, L $= 712$, I $= 1188$, N $= 228$.", "D $= 1736$, R $= 30$, O $= 27$, M $= 151$.",
            "Qator: 76, 374, 712, 1188, 228, 1736, 30, 27, 151 → PALINDROM."],
           120, "o‘qiladigan so‘zlar, jumlalar va sonlar nima deb ataladi", fig=one(120, 2)),
    ],
)

# 108-mavzu -----------------------------------------------------------
lesson(
    "Simmetrik shakllar",
    figures=B.figs(121, 122, 123),
    cards=[
        card("Simmetriya o‘qlari soni",
             "Kvadratning 4 ta, teng tomonli uchburchakning 3 ta, muntazam beshburchak va besh uchli yulduzning 5 tadan, muntazam oltiburchakning 6 ta simmetriya o‘qi bor.\n\n"
             "Doiraning simmetriya o‘qlari cheksiz ko‘p: markazdan o‘tgan har bir to‘g‘ri chiziq — simmetriya o‘qi.",
             121, "Bu shakllardan qaysi birida simmetriya o‘qi eng ko‘p"),
        card("Simmetrik akslantirish",
             "Shaklni to‘g‘ri chiziqqa nisbatan simmetrik akslantirish uchun har bir uchidan chiziqqacha bo‘lgan masofani o‘lchab, chiziqning narigi tomoniga xuddi shuncha masofada nuqta qo‘yamiz.\n\n"
             "Akslantirilgan shaklning burchaklari va tomonlari dastlabki shaklnikiga teng bo‘ladi.",
             121, "Uni qizil chiziqqa nisbatan simmetrik akslantiring"),
    ],
    examples=[
        ex("Tenglamalar nurda",
           "Rasmlar bo‘yicha tenglamalar tuzing va yeching: $y$ dan chapga 681 siljib 156 ga; 89 dan o‘ngga $n$ siljib 445 ga; 783 dan chapga $z$ siljib 56 ga kelindi.",
           ["$y - 681 = 156$, $y = 156 + 681 = 837$.", "$89 + n = 445$, $n = 445 - 89 = 356$.", "$783 - z = 56$, $z = 783 - 56 = 727$."],
           "$y = 837$, $n = 356$, $z = 727$", 123, "Rasmlar bo‘yicha tenglamalar tuzing", fig=one(123, 2)),
        ex("Ifodalar",
           "a) 56 872 va 45 291 yig‘indisidan 13 993 ni ayiring. b) 67 900 va 12 387 ayirmasiga 12 344 ni qo‘shing. d) 35 va 678 ko‘paytmasini 14 ga bo‘ling. e) 3 500 va 50 bo‘linmasini 46 ga ko‘paytiring.",
           ["a) $56872 + 45291 - 13993 = 102163 - 13993 = 88170$.", "b) $67900 - 12387 + 12344 = 55513 + 12344 = 67857$.",
            "d) $35 \\cdot 678 : 14 = 23730 : 14 = 1695$.", "e) $3500 : 50 \\cdot 46 = 70 \\cdot 46 = 3220$."],
           "88 170; 67 857; 1695; 3220", 123, "Ifodalar yozing va ularning qiymatini hisoblang"),
    ],
    qs=[
        ch("Rasmdagi shakllardan qaysi birida simmetriya o‘qi eng ko‘p?",
           ["doirada", "oltiburchakda", "yulduzda", "kvadratda"],
           ["Kvadrat — 4, uchburchak — 3, oltiburchak — 6, beshburchak va yulduz — 5 tadan.", "Doirada simmetriya o‘qlari cheksiz ko‘p."],
           121, "Bu shakllardan qaysi birida simmetriya o‘qi eng ko‘p", fig=one(121, 1)),
        ch("$AB = 5$ cm. Markazi $A$ va $B$ nuqtalarda bo‘lgan 3 cm radiusli ikkita aylana yasaldi. Bu aylanalar kesishadimi?",
           ["Ha, kesishadi", "Yo‘q, kesishmaydi", "Faqat bitta nuqtada tegib turadi", "Biri ikkinchisining ichida yotadi"],
           ["Ikki radius yig‘indisi: $3 + 3 = 6$ cm.", "$6 > 5$ — markazlar orasidagi masofadan katta, shuning uchun aylanalar kesishadi."],
           121, "Bu aylanalar kesishadimi"),
        ch("To‘g‘ri to‘rtburchakning yuzi 36 cm², tomonlari butun santimetr. Qaysi son uning perimetri bo‘la olmaydi?",
           ["36 cm", "40 cm", "30 cm", "24 cm"],
           ["Tomonlar: 1 va 36, 2 va 18, 3 va 12, 4 va 9, 6 va 6.", "Perimetrlar: 74, 40, 30, 26, 24 cm. 36 cm — ular orasida yo‘q."],
           121, "Uning perimetri qanday bo‘lishi"),
        num("Rasmdagi ko‘k shaklning bo‘yalgan qismi necha katak?", "52",
            ["Ko‘k kvadrat 9 × 9 katak; chetidagi ramka — $9 + 9 + 7 + 7 = 32$ katak.", "Ichidagi bo‘yalgan kataklar qatorma-qator: 2, 4, 4, 7, 4, 4, 2 — jami 20.", "$32 + 20 = 52$ katak."],
            122, "Bo‘yalgan qismning yuzi kataklarda qanday", fig=one(122, 1)),
        num("Rasmdagi qizil shaklning bo‘yalgan qismi necha katak?", "53",
            ["Qatorma-qator sanaymiz: 8, 4, 5, 7, 5, 7, 5, 4, 8.", "$8 + 4 + 5 + 7 + 5 + 7 + 5 + 4 + 8 = 53$ katak."],
            122, "Bo‘yalgan qismning yuzi kataklarda qanday", fig=one(122, 1)),
        ch("Rasmdagi qaysi to‘g‘ri chiziqlar o‘zaro parallel?",
           ["$a$, $c$ va $f$", "$a$ va $b$", "$b$ va $g$", "$c$ va $g$"],
           ["$a$, $c$, $f$ bir xil qiyalikda — ular kesishmaydi.", "$b$ va $g$ turli qiyalikda; $d$, $e$, $h$ — egri chiziqlar."],
           122, "Rasmda parallel va perpendikular", fig=one(122, 2)),
        ch("Rasmdagi qaysi to‘g‘ri chiziq $f$ ga perpendikular?",
           ["$g$", "$b$", "$c$", "$d$"],
           ["$g$ chiziq $f$ ni to‘g‘ri burchak ostida kesib o‘tadi.", "$c$ — $f$ ga parallel, $b$ esa to‘g‘ri burchak hosil qilmaydi, $d$ — egri chiziq."],
           122, "Rasmda parallel va perpendikular", fig=one(122, 2)),
        num("Rasm bo‘yicha tenglama tuzing va yeching. $x$ = ?", "625",
            ["$x$ dan o‘ngga 345 siljib, 970 ga keldik: $x + 345 = 970$.", "$x = 970 - 345 = 625$.", "Tekshirish: $625 + 345 = 970$."],
            123, "Tenglamalardan birini tekshirish bilan", fig=one(123, 1)),
        num("Raqamlari yig‘indisi bir xil bo‘lgan ikkita uch xonali sonning ayirmasi eng ko‘pi bilan nechaga teng bo‘lishi mumkin?", "801",
            ["Katta son iloji boricha katta, kichigi iloji boricha kichik bo‘lsin, raqamlar yig‘indisi esa bir xil.",
             "Masalan, 990 va 189: ikkalasida ham $9 + 9 + 0 = 1 + 8 + 9 = 18$.", "$990 - 189 = 801$ — bundan katta ayirma bo‘lmaydi."],
            123, "Akmalda eng katta ayirma qanday"),
    ],
)
finish()
