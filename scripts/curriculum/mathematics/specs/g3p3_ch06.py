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
finish()
