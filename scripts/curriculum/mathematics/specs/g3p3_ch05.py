"""Matematika 3-sinf, 3-qism: parallel va perpendikular to‘g‘ri chiziqlar, sonli nur, tenglama va tengsizliklar — kitobdagi 96-104-mavzular. PDF 87-112."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 3)
one = B.one

start("math-uz-g3-p3", 5, "To‘g‘ri chiziqlar va sonli nur",
      "grade3/g3p3-ch05-sonli-nur.json", first=30)




# 96-mavzu ------------------------------------------------------------
lesson(
    "Parallel to‘g‘ri chiziqlar",
    figures=B.figs(87, 88),
    cards=[
        card("Parallel to‘g‘ri chiziqlar",
             "Agar ikki to‘g‘ri chiziq har qancha davom ettirilsa ham kesishmasa, ular parallel to‘g‘ri chiziqlar deyiladi.\n\n"
             "Parallel to‘g‘ri chiziqlar orasidagi masofa hamma joyda bir xil. Arfa va kifaraning torlari ham bir-biriga parallel joylashgan.",
             87, "ikki to‘g‘ri chiziq har qancha davom ettirilsa", figs=[one(87, 3), one(87, 2), one(87, 1)]),
        card("Parallel chiziq chizish",
             "To‘g‘ri chiziqda yotmaydigan A nuqta orqali birinchi to‘g‘ri chiziqqa parallel chiziq chizish mumkin: u chiziqdan hamma joyda bir xil masofada o‘tadi.\n\n"
             "Nota chiziqlari — beshta parallel gorizontal chiziq.",
             88, "nuqtadan o‘tadigan va birinchi to‘g‘ri chiziqqa parallel", figs=[one(88, 2), one(88, 1)]),
    ],
    examples=[
        ex("Torli cholg‘u",
           "Hisoblang: $806504 - (369022 - 167338) + 2 \\cdot (3228 + 557)$. Javoblar: A 135129, N 612390, M 132975, N 7570, Q 201684, U 604820, Z 61507, O 3785. Harflarni amallar tartibida yozing.",
           ["Qavslar: $369022 - 167338 = 201684$ (Q), $3228 + 557 = 3785$ (O).",
            "$2 \\cdot 3785 = 7570$ (N).",
            "$806504 - 201684 = 604820$ (U), $604820 + 7570 = 612390$ (N). So‘z: Q-O-N-U-N."],
           "QONUN, qiymati 612 390", 89, "torli musiqa cholg‘u asbobining nomini"),
        ex("Konservatoriyaga",
           "6 ta avtobusda 35 nafardan uchinchi sinf va 5 ta avtobusda 42 nafardan to‘rtinchi sinf o‘quvchilari ketyapti. Jami necha o‘quvchi?",
           ["$6 \\cdot 35 = 210$.", "$5 \\cdot 42 = 210$.", "$210 + 210 = 420$."],
           "420 nafar", 89, "6 ta avtobusda 35 nafardan"),
    ],
    qs=[
        ch("Rasmda qaysi rangdagi to‘g‘ri chiziqlar juftligi parallel?",
           ["Qizil", "Yashil", "Ko‘k", "Hech biri"],
           ["Yashil chiziqlar kesishadi.", "Ko‘k chiziqlar pastga qarab yaqinlashadi — davom ettirilsa kesishadi.", "Qizil chiziqlar orasidagi masofa hamma joyda bir xil."],
           87, "bir xil rangdagi parallel to‘g‘ri chiziqlar", fig=one(87, 4)),
        ch("Parallel to‘g‘ri chiziqlar orasidagi masofa qanday?",
           ["Hamma joyda bir xil", "O‘ngga qarab ortadi", "Chapga qarab kamayadi", "Har xil bo‘lishi mumkin"],
           ["Ikki katak tashlab chizilgan gorizontal chiziqlar orasi hamma joyda 2 katak.", "Masofa o‘zgarsa, chiziqlar qayerdadir kesishardi."],
           88, "parallel to‘g‘ri chiziqlar orasidagi masofa"),
        ch("12 cm li MC kesmada: S — M dan 6 cm, I — C dan chapga 3 cm, U — M dan 30 mm. Kesmada chapdan o‘ngga qaysi so‘z hosil bo‘ladi?",
           ["MUSIC", "MSUIC", "MISUC", "MUISC"],
           ["M dan masofalar: U — 3 cm, S — 6 cm, I — $12 - 3 = 9$ cm, C — 12 cm.", "Tartib: M, U, S, I, C."],
           88, "Kesmada qaysi so‘z hosil bo‘ldi?"),
        num("Santimetrga o‘tkazib hisoblang: 8 m 23 cm $+$ 5 m 86 cm $-$ 245 cm.", "1164",
            ["$823 + 586 = 1409$ cm.", "$1409 - 245 = 1164$ cm."],
            88, "Eng kichik o‘lchov birligiga o‘tkazib"),
        num("Metrga o‘tkazib hisoblang: (12 km $+$ 15 000 m $-$ 4 km) : 2.", "11500",
            ["$12000 + 15000 - 4000 = 23000$ m.", "$23000 : 2 = 11500$ m."],
            88, "Eng kichik o‘lchov birligiga o‘tkazib"),
        num("Santimetrga o‘tkazib hisoblang: (700 cm $-$ 1 m 2 dm 9 cm $+$ 6 m 29 cm) : 3.", "400",
            ["1 m 2 dm 9 cm $= 129$ cm, 6 m 29 cm $= 629$ cm.", "$700 - 129 + 629 = 1200$ cm; $1200 : 3 = 400$ cm."],
            88, "Eng kichik o‘lchov birligiga o‘tkazib"),
        num("Tanlovda 7 ta kvartet (4 kishilik) va bir nechta trio (3 kishilik) qatnashdi, jami 76 ishtirokchi. Nechta trio qatnashgan?", "16",
            ["Kvartetlarda: $7 \\cdot 4 = 28$ kishi.", "Triolarda: $76 - 28 = 48$ kishi.", "$48 : 3 = 16$ ta trio."],
            89, "nechta trio qatnashgan"),
        num("Tenglamani yeching: $x \\cdot 3 = 3470 + 1780$. $x$ = ?", "1750",
            ["$3470 + 1780 = 5250$.", "$x = 5250 : 3 = 1750$."],
            89, "Tenglamalami tekshirishlar bilan yeching"),
        num("Tenglamani yeching: $y : 6 = 278 + 424$. $y$ = ?", "4212",
            ["$278 + 424 = 702$.", "$y = 702 \\cdot 6 = 4212$."],
            89, "Tenglamalami tekshirishlar bilan yeching"),
        ch("Qatorni davom ettiring: 4, 5, 9, 14, 23, 37, 60, …",
           ["97", "83", "74", "120"],
           ["Har bir son oldingi ikki sonning yig‘indisi: $4 + 5 = 9$, $5 + 9 = 14$, …", "$37 + 60 = 97$."],
           89, "Qonuniyatlarni aniqlab, qatorlarni"),
    ],
)
finish()
